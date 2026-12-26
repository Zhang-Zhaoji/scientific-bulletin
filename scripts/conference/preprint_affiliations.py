"""Verify curated, version-specific PDF bylines and summarize without inferring profile IDs."""
import csv
import hashlib
import json
from pathlib import Path
from collections import Counter,defaultdict
import argparse

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'getfiles/iclr2027'
OUT=DATA/'preprint_affiliations'


def write(name,fields,rows):
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(fields)
        w.writerows(rows)


def build(pdf_dir=None):
    with (DATA/'accepted.csv').open(encoding='utf-8-sig') as f:
        papers={x['forum']:x for x in csv.DictReader(f)}
    with (DATA/'selection.jsonl').open(encoding='utf8') as f:
        neuro={json.loads(line)['id'] for line in f}
    with (OUT/'evidence.jsonl').open(encoding='utf8') as f:
        records=[json.loads(line) for line in f]
    byforum={x['forum']:x for x in records}
    assert len(byforum)==len(records)==len({x['version'] for x in records})
    assert byforum.keys()<=papers.keys() and neuro<=papers.keys()
    counts=Counter()
    details=[]
    scope=[]
    buckets=defaultdict(lambda:defaultdict(lambda:(set(),set())))
    for k,paper in papers.items():
        x=byforum.get(k)
        scope.append([k,paper['title'],int(k in neuro),x['match'] if x else 'not_assessed',
                      x['pdf'] if x else '',x['iclr_header'] if x else ''])
        if not x:
            continue
        if pdf_dir:
            assert hashlib.sha256((pdf_dir/(x['version']+'.pdf')).read_bytes()).hexdigest()==x['sha256']
        assert x['abstract_similarity']>=.9 and x['match'] in ('exact','close')
        assert x['pdf']=='https://arxiv.org/pdf/'+x['version']
        counts[x['match']]+=1
        counts['iclr_header']+=bool(x['iclr_header'])
        located=[]
        for pos,author in enumerate(x['authors'],1):
            if author['group']:
                counts['group']+=1
            else:
                counts['author_positions']+=1
                counts['with_unit']+=bool(author['units'])
                located.append(any(u['region'] for u in author['units']))
                counts['with_region']+=located[-1]
            for u in author['units'] or [{}]:
                details.append([k,paper['title'],x['pdf']+'#page=1',x['match'],x['iclr_header'],
                    pos,author['name'],author['arxiv_name'],int(author['group']),
                    *[u.get(label,'') for label in ('label','canonical','ror','region','basis')]])
                for dimension in ('canonical','region'):
                    if u.get(dimension):
                        ids,pairs=buckets[dimension][u[dimension]]
                        ids.add(k)
                        pairs.add((k,pos))
        counts['fully_located' if located and all(located) else 'partly_located' if any(located) else 'unlocated']+=1
    write('authors.csv',['forum','论文','预印本首页','摘要匹配','首页会议声明','署名序号','PDF署名','arXiv元数据姓名','团体署名','机构标记','规范机构','ROR','地区代码','定位依据'],details)
    write('coverage.csv',['forum','论文','专题','核验状态','预印本','首页会议声明'],scope)
    for dimension,name in [('canonical','institutions'),('region','regions')]:
        rows=sorted(([k,len(a),len(b)] for k,(a,b) in buckets[dimension].items()),key=lambda v:(-v[1],-v[2],v[0]))
        write(name+'.csv',[dimension,'预印本数','作者论文人次'],rows)
        counts[name]=len(rows)
    counts.update(accepted=len(papers),neuroscience=len(neuro),reviewed=len(records),
                  reviewed_neuroscience=len(neuro & byforum.keys()))
    (OUT/'summary.json').write_text(json.dumps(counts,indent=2)+'\n',encoding='utf8')
    print(counts)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--pdf-dir',type=Path)
    build(parser.parse_args().pdf_dir)
