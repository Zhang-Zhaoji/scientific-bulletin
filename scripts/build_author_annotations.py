"""Build per-publication annotations from cached PMC JATS and Semantic Scholar responses."""
from collections import Counter
import argparse
import gzip
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from role_evidence import compact, paper_id, signature
from enrich_source_metadata import author_name_matches


def text(node):
    return ''.join(node.itertext()).strip() if node is not None else ''


def jats_contacts(paper, xml):
    root = ET.fromstring(xml)
    for node in root.iter():
        node.tag = node.tag.split('}')[-1]
    meta = root.find('./front/article-meta')
    if meta is None:
        return []
    ids = {x.get('pub-id-type'): text(x) for x in meta.findall('article-id')}
    if not paper.get('pmcid') or ids.get('pmcid') != paper['pmcid']:
        return []
    if paper.get('doi') and ids.get('doi', '').lower() != paper['doi'].lower():
        return []
    if paper.get('pmid') and ids.get('pmid') and str(paper['pmid']) != ids['pmid']:
        return []
    if compact(text(meta.find('title-group/article-title'))) != compact(paper['title']):
        return []
    notes = {n.get('id') for n in meta.findall('.//corresp') if n.get('id')}
    names = [compact(n) for n in paper['authors']]
    result = set()
    for author in meta.findall('./contrib-group/contrib[@contrib-type="author"]'):
        linked = any(x.get('ref-type') == 'corresp' and notes.intersection((x.get('rid') or '').split())
                     for x in author.findall('xref'))
        if not linked and author.get('corresp') != 'yes':
            continue
        given = text(author.find('.//name/given-names'))
        surname = text(author.find('.//name/surname'))
        name = compact(given + ' ' + surname)
        if given and surname and names.count(name) == 1:
            result.add(names.index(name))
    return sorted(result)


def semantic_metrics(paper, item):
    if not item or not paper_id(paper) or compact(item.get('title')) != compact(paper['title']):
        return []
    kind, identifier = paper_id(paper).split(':', 1)
    ids = item.get('externalIds') or {}
    field = {'DOI':'DOI', 'ARXIV':'ArXiv', 'PMID':'PubMed'}[kind]
    if str(ids.get(field, '')).lower() != identifier.lower():
        return []
    if kind == 'ARXIV' and ids.get('DOI'):
        return []
    authors = item.get('authors') or []
    names = [compact(n) for n in paper['authors']]
    if len(authors) != len(names):
        return []
    external = [a.get('name') or '' for a in authors]
    def matches(left, right):
        return bool(left and right) and (compact(left) == compact(right) or author_name_matches(left, right))

    def unique_match(i):
        local = paper['authors']
        return (matches(local[i], external[i])
                and sum(matches(n, external[i]) for n in local) == 1
                and sum(matches(local[i], n) for n in external) == 1)

    return [[i, a['hIndex'], a['authorId']] for i, a in enumerate(authors)
            if a.get('authorId') and (a.get('hIndex') or 0) >= 25
            and unique_match(i)]


def build(base):
    groups = json.loads((base/'papers.json').read_text(encoding='utf8'))
    pairs = json.loads((base/'pairs.json').read_text()) if (base/'pairs.json').exists() else {}
    records = {}
    for line in (base/'requests.jsonl').read_text().splitlines():
        info = json.loads(line)
        if info['status'] == 200 and info['ids']:
            rows = json.loads(gzip.decompress((base/info['file']).read_bytes()))
            records.update(zip(info['ids'], rows, strict=True))
    output = {}
    total = Counter()
    for issue, papers in groups.items():
        count = Counter()
        for p in papers:
            if not p.get('pmcid') and p.get('pmid'):
                p = dict(p, pmcid=pairs.get(str(p['pmid'])))
            row = {}
            path = base / (str(p['pmcid'])+'.xml.gz')
            if p['pmcid'] and path.exists():
                count['xml'] += 1
                positions = jats_contacts(p, gzip.decompress(path.read_bytes()))
                if positions:
                    row.update(pmcid=p['pmcid'], contacts=positions)
                    count.update(pmc=1, contacts=len(positions))
            item = records.get(paper_id(p))
            metrics = semantic_metrics(p, item)
            if metrics:
                row.update(semantic=item['paperId'], metrics=metrics)
                count.update(semantic=1, highlighted=len(metrics))
            if row:
                output[signature(p)] = row
        total.update(count)
        if '202612' in issue:
            print(issue, count)
    print(total)
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    data = build(args.cache)
    args.output.write_text(json.dumps(data, sort_keys=True, indent=2)+'\n', encoding='utf8')
