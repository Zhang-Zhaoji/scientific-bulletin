"""Local paper/author cache. Import previous results and fetch only unanswered identifiers."""
import argparse
import gzip
import json
import os
from pathlib import Path
import sqlite3
import sys
import re
import time

import requests
from dotenv import dotenv_values

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.role_evidence import compact
from build_author_annotations import ROOT, paper_id, signature, semantic_metrics, jats_contacts

URL = 'https://api.semanticscholar.org/graph/v1/paper/batch'
FIELDS = 'title,externalIds,authors.name,authors.hIndex'


def weekly_papers(directory):
    """Use the same unambiguous issue alignment as the website, newest issue first."""
    from page_builder.issue_explorer import aligned_results, report_titles, result_title
    from page_builder.sources import normalize_title_key
    for report in sorted(directory.glob('report_*.md'), reverse=True):
        if not re.fullmatch(r'report_\d{8}(?:_\d+)?\.md', report.name):
            continue
        markdown = report.read_text(encoding='utf8')
        selected = report_titles(markdown)
        aligned = aligned_results(directory, report, markdown)
        if not aligned:
            raise ValueError(f'Unaligned report: {report}')
        for result in aligned[1]:
            if normalize_title_key(result_title(result)) in selected:
                raw = result['paper']['raw_data']
                yield {k: raw.get(k) for k in ('title','doi','url','pmid','pmcid','version','source','author_corresponding')} | {
                    'authors': raw.get('authors') or result['paper'].get('authors') or []}


def connect(path):
    db = sqlite3.connect(path)
    db.executescript("""
    CREATE TABLE IF NOT EXISTS oa_works(
        doi TEXT PRIMARY KEY, fetched INTEGER, work_id TEXT, payload BLOB);
    CREATE TABLE IF NOT EXISTS responses(
        provider TEXT, identifier TEXT, fetched INTEGER, status INTEGER, payload TEXT,
        PRIMARY KEY(provider,identifier,fetched));
    CREATE INDEX IF NOT EXISTS latest ON responses(provider,identifier,fetched DESC);
    CREATE TABLE IF NOT EXISTS requests(
        fetched INTEGER, provider TEXT, status INTEGER, ids TEXT, retry_after INTEGER DEFAULT 0);
    CREATE TABLE IF NOT EXISTS profiles(
        provider TEXT, author_id TEXT, fetched INTEGER, name TEXT, h_index INTEGER,
        PRIMARY KEY(provider,author_id,fetched));
    CREATE TABLE IF NOT EXISTS roles(
        signature TEXT PRIMARY KEY, identifier TEXT, pmcid TEXT, contacts TEXT, source_file TEXT);
    """)
    return db


def store(db, ids, items, stamp):
    for identifier,item in zip(ids,items,strict=True):
        db.execute("INSERT OR IGNORE INTO responses VALUES('S2',?,?,200,?)",
                   (identifier,stamp,json.dumps(item,ensure_ascii=False)))
        if item:
            for a in item.get('authors') or []:
                if a.get('authorId') and a.get('hIndex') is not None:
                    db.execute("INSERT OR IGNORE INTO profiles VALUES('S2',?,?,?,?)",
                               (a['authorId'],stamp,a.get('name'),a['hIndex']))


def import_cache(db, base, papers):
    with db:
        for line in (base/'requests.jsonl').read_text().splitlines():
            r = json.loads(line)
            if r['status']==200 and r['ids']:
                store(db,r['ids'],json.loads(gzip.decompress((base/r['file']).read_bytes())),int(r['time']))
        pairs=json.loads((base/'pairs.json').read_text())
        for p in papers:
            pmc=p.get('pmcid') or pairs.get(str(p.get('pmid')))
            if not pmc:continue
            path=base/(pmc+'.xml.gz')
            if not path.exists() or db.execute('SELECT 1 FROM roles WHERE signature=?',(signature(p),)).fetchone():continue
            contacts=jats_contacts(dict(p,pmcid=pmc),gzip.decompress(path.read_bytes()))
            db.execute('INSERT INTO roles VALUES(?,?,?,?,?)',(signature(p),paper_id(p),pmc,json.dumps(contacts),path.name))


def research_key(*names):
    """Read only the requested provider credential; never propagate unrelated settings."""
    project = dotenv_values(ROOT / '.env', interpolate=False)
    shared = os.environ.get('BULLETIN_RESEARCH_ENV') or project.get('BULLETIN_RESEARCH_ENV')
    for settings in (os.environ, project):
        for name in names:
            value = (settings.get(name) or '').strip()
            if value:
                return value
    if shared:
        settings = dotenv_values(ROOT / shared, interpolate=False)
        for name in names:
            value = (settings.get(name) or '').strip()
            if value:
                return value
    return ''


def fetch(db, identifiers, limit, require_key=False):
    now=int(time.time())
    if db.execute('SELECT coalesce(max(retry_after),0) FROM requests').fetchone()[0]>now:
        print('Backoff in effect');return
    done={r[0] for r in db.execute("SELECT identifier FROM responses WHERE provider='S2' AND status=200 AND (payload!='null' OR fetched>?)",(now-604800,))}
    pending=[i for i in identifiers if i and i not in done]
    print('pending',len(pending),flush=True)
    key=research_key('SEMANTIC_SCHOLAR_API_KEY', 'S2_API_KEY')
    if require_key and not key:
        raise ValueError('Semantic Scholar API key is missing')
    print('Semantic Scholar mode:', 'keyed' if key else 'anonymous', flush=True)
    headers={'x-api-key':key} if key else {}
    for i in range(0,min(limit,len(pending)),400):
        batch=pending[i:min(i+400,limit)]
        for pause in (0,60,120):
            if pause:time.sleep(pause)
            stamp=int(time.time())
            try:
                r=requests.post(URL,params={'fields':FIELDS},headers=headers,json={'ids':batch},timeout=40,allow_redirects=False)
                status=r.status_code
                retry=int(r.headers.get('Retry-After','0') or 0) if status==429 else 0
            except (requests.RequestException,ValueError):
                status,retry=0,0
            with db:
                db.execute("INSERT INTO requests VALUES(?, 'S2', ?, ?, ?)",(stamp,status,json.dumps(batch),stamp+max(60,retry) if status==429 else 0))
                if status==200:store(db,batch,r.json(),stamp)
            print(i,len(batch),status,flush=True)
            if status==200:break
            if status!=429 or retry>60:return
        if status!=200:return
        time.sleep(1.1 if key else 12)


def openalex_contacts(paper, work):
    """Only link a unique raw name at its original position in the same publication."""
    if not work or paper.get('version') or paper.get('author_corresponding'):
        return []
    doi = (work.get('doi') or '').lower().removeprefix('https://doi.org/')
    if not doi or paper_id(paper) != 'DOI:' + doi or compact(paper['title']) != compact(work.get('title')):
        return []
    names = [compact(n) for n in paper['authors']]
    authors = work.get('authorships') or []
    external = [compact(a.get('raw_author_name')) for a in authors]
    if len(names) != len(authors):
        return []
    return [[i, (a.get('author') or {}).get('id')] for i, a in enumerate(authors)
            if a.get('is_corresponding') is True and names[i] and names[i] == external[i]
            and names.count(names[i]) == external.count(names[i]) == 1]


def fetch_openalex_works(db, papers, limit):
    """Check unannotated journal bylines by DOI, excluding preprints."""
    from src.publication_metadata import supplements
    key = research_key('OPENALEX_API_KEY')
    if not key:
        raise ValueError('OpenAlex key is missing')
    done = {r[0] for r in db.execute('SELECT doi FROM oa_works')}
    assigned = {r[0] for r in db.execute("SELECT signature FROM roles WHERE contacts!='[]'")}
    pending = {}
    for p in papers:
        pid = paper_id(p) or ''
        if (not pid.startswith('DOI:') or p.get('version') or p.get('source') in ('bioRxiv','arXiv')
                or p.get('author_corresponding') or signature(p) in assigned):
            continue
        doi = pid[4:]
        if doi not in done and doi not in supplements() and '|' not in doi:
            pending[doi] = None
    identifiers = list(pending)[:limit]
    for i in range(0,len(identifiers),50):
        batch = identifiers[i:i+50]
        stamp = int(time.time())
        response = requests.get('https://api.openalex.org/works',
            params={'filter':'doi:'+'|'.join(batch),'per_page':len(batch),'select':'id,doi,title,authorships'},
            headers={'Authorization':'Bearer '+key},timeout=35,allow_redirects=False)
        with db:
            db.execute("INSERT INTO requests VALUES(?, 'OpenAlex', ?, ?, 0)",
                       (stamp,response.status_code,json.dumps(batch)))
            if response.status_code==200:
                for work in response.json()['results']:
                    doi = (work.get('doi') or '').lower().removeprefix('https://doi.org/')
                    if doi in batch:
                        packed = gzip.compress(json.dumps(work,ensure_ascii=False).encode())
                        db.execute('INSERT OR IGNORE INTO oa_works VALUES(?,?,?,?)',(doi,stamp,work['id'],packed))
        if response.status_code!=200:
            break
        time.sleep(.5)


def fetch_openalex_profiles(db, papers):
    key = research_key('OPENALEX_API_KEY')
    if not key:
        raise ValueError('OpenAlex key is missing')
    ids = set()
    for p in papers:
        pid = paper_id(p) or ''
        if not pid.startswith('DOI:'):
            continue
        record = db.execute('SELECT payload FROM oa_works WHERE doi=?',(pid[4:],)).fetchone()
        if record:
            for _, aid in openalex_contacts(p, json.loads(gzip.decompress(record[0]))):
                if aid and re.fullmatch(r'https://openalex.org/A[0-9]+',aid):
                    ids.add(aid)
    ids = sorted(ids - {r[0] for r in db.execute("SELECT author_id FROM profiles WHERE provider='OpenAlex'")})
    print('OpenAlex contacts to check',len(ids),flush=True)
    for i in range(0,len(ids),50):
        batch=ids[i:i+50]
        params={'filter':'openalex_id:'+'|'.join(a.split('/')[-1] for a in batch),
                'per_page':50,'select':'id,display_name,orcid,summary_stats'}
        stamp=int(time.time())
        r=requests.get('https://api.openalex.org/authors',params=params,
                       headers={'Authorization':'Bearer '+key},timeout=35,allow_redirects=False)
        with db:
            db.execute("INSERT INTO requests VALUES(?, 'OpenAlex profiles', ?, ?, 0)",
                       (stamp,r.status_code,json.dumps(batch)))
            if r.status_code==200:
                for author in r.json()['results']:
                    h=(author.get('summary_stats') or {}).get('h_index')
                    if author['id'] in batch and isinstance(h,int):
                        db.execute("INSERT OR IGNORE INTO profiles VALUES('OpenAlex',?,?,?,?)",
                                   (author['id'],stamp,author['display_name'],h))
        print(i,r.status_code,flush=True)
        if r.status_code!=200:
            break
        time.sleep(.5)


def export(db,papers,target):
    data={}
    for p in papers:
        row={}
        cache=db.execute('SELECT pmcid,contacts FROM roles WHERE signature=?',(signature(p),)).fetchone()
        if cache and json.loads(cache[1]):row.update(pmcid=cache[0],contacts=json.loads(cache[1]))
        s=db.execute("SELECT payload FROM responses WHERE provider='S2' AND identifier=? ORDER BY fetched DESC LIMIT 1",(paper_id(p),)).fetchone()
        if s:
            item=json.loads(s[0])
            metrics=semantic_metrics(p,item)
            if metrics:row.update(semantic=item['paperId'],metrics=metrics)
        pid = paper_id(p) or ''
        if 'contacts' not in row and pid.startswith('DOI:'):
            record = db.execute('SELECT payload FROM oa_works WHERE doi=?',(pid[4:],)).fetchone()
            if record:
                work = json.loads(gzip.decompress(record[0]))
                contacts = openalex_contacts(p, work)
                if contacts:
                    row.update(openalex=work['id'], oa_contacts=[i for i,_ in contacts])
                    for i, aid in contacts:
                        profile = db.execute("SELECT name,h_index FROM profiles WHERE provider='OpenAlex' AND author_id=? ORDER BY fetched DESC LIMIT 1",(aid,)).fetchone()
                        if profile and profile[1]>=25 and compact(profile[0])==compact(p['authors'][i]):
                            row.setdefault('oa_metrics',[]).append([i,profile[1],aid])
        if row:data[signature(p)]=row
    target.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',type=Path,nargs='?',help='Optional previous evidence directory')
    parser.add_argument('--input-dir',type=Path,default=ROOT/'LLM_Results')
    parser.add_argument('--db',type=Path,default=ROOT/'data/author_metrics.sqlite3')
    parser.add_argument('--import-cache',action='store_true')
    parser.add_argument('--require-key',action='store_true')
    parser.add_argument('--fetch',type=int,default=0)
    parser.add_argument('--openalex-works',type=int,default=0)
    parser.add_argument('--openalex-profiles',action='store_true')
    parser.add_argument('--export',type=Path)
    args=parser.parse_args()
    if args.base:
        groups=json.loads((args.base/'papers.json').read_text(encoding='utf8'))
        papers=[p for rows in reversed(groups.values()) for p in rows]
    else:
        if args.import_cache:parser.error('--import-cache needs a previous evidence directory')
        papers=list(weekly_papers(args.input_dir))
    db=connect(args.db)
    if args.import_cache:import_cache(db,args.base,papers)
    if args.fetch:fetch(db,list(dict.fromkeys(map(paper_id,papers))),args.fetch,args.require_key)
    if args.openalex_works:fetch_openalex_works(db,papers,args.openalex_works)
    if args.openalex_profiles:fetch_openalex_profiles(db,papers)
    if args.export:export(db,papers,args.export)
    print('integrity',db.execute('PRAGMA integrity_check').fetchone())
    db.close()
