"""Audit public bylines against the frozen acceptance list. Use a fresh directory per snapshot."""
import argparse, csv, json, sqlite3, time
from collections import Counter
from pathlib import Path
if __package__:
    from . import researchers as r
else:
    import researchers as r


def cooldown(headers, interval):
    """Only slow down relative to the configured interval. Reset is seconds, X-Reset is epoch."""
    lower={k.lower():v for k,v in headers.items()}
    try:
        remaining=int(lower['ratelimit-remaining'])
        reset=int(lower['ratelimit-reset'])
    except (KeyError,ValueError):
        return interval
    if remaining<=0:
        return max(interval,reset+1)
    return max(interval,(reset+remaining-1)//remaining)


def summarize(out):
    data=r.ROOT/'getfiles/iclr2027'
    with (data/'decisions.csv').open(encoding='utf-8-sig') as f:
        expected={x['id'] for x in csv.DictReader(f) if x['decision']=='Accept'}
    with (data/'selection.jsonl').open(encoding='utf8') as f:
        neuro={json.loads(line)['id'] for line in f}
    assert len(expected)==10876 and len(neuro)==237 and neuro<=expected
    seen=set()
    rows={}
    after=None
    total=None
    for i,path in enumerate(sorted(out.glob('page-*.json'))):
        page=json.loads(path.read_text())
        ids=page['ids']
        assert path.stem==f'page-{i:03}' and page['after']==after
        assert total in (None,page['total'])
        total=page['total']
        assert ids and len(ids)==len(set(ids)) and not seen.intersection(ids)
        assert set(page['results'])==expected.intersection(ids)
        seen.update(ids)
        after=ids[-1]
        for k,status in page['results'].items():
            rows[k]=(int(k in neuro),status,i+1,page['ts'])
    if not seen or len(seen)!=total:
        raise ValueError(f'Incomplete scan {len(seen)}/{total}')
    calls=[json.loads(line) for line in (out/'requests.jsonl').read_text().splitlines()]
    gaps=[b['start']-a['end'] for a,b in zip(calls,calls[1:])]
    report=dict(submissions=len(seen),requests=Counter(x['code'] for x in calls),
                policies=sorted({x['headers'].get('ratelimit-policy','unknown') for x in calls}),
                elapsed_seconds=round(calls[-1]['end']-calls[0]['start'],2),
                min_pause_seconds=round(min(gaps),3) if gaps else None,
                first_request=calls[0]['start'],last_response=calls[-1]['end'])
    for scope,ids in [('accepted',expected),('neuroscience',neuro)]:
        report[scope]=dict(papers=len(ids),matched=len(ids & rows.keys()),
                           statuses=Counter(rows[k][1] if k in rows else 'missing' for k in ids))
    with (out/'audit.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['forum','neuroscience','status','page','checked_unix'])
        for k in sorted(expected):
            w.writerow([k,*rows.get(k,(int(k in neuro),'missing','',''))])
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report,indent=2))
    return report


def collect(out, interval):
    out.mkdir(parents=True,exist_ok=True)
    with (r.ROOT/'getfiles/iclr2027/accepted.csv').open(encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    accepted={x['forum']:x for x in rows}
    assert len(accepted)==len(rows)==10876
    db=sqlite3.connect(r.DEFAULT)
    db.executescript(r.SCHEMA)
    pages=sorted(out.glob('page-*.json'))
    seen=set()
    results={}
    after=None
    total=None
    for path in pages:
        page=json.loads(path.read_text())
        assert page['after']==after
        seen.update(page['ids'])
        results.update(page['results'])
        after=page['ids'][-1]
        total=page['total']
    if total is not None and len(seen)==total:
        return
    with db:
        r.seed_iclr(db)
    due=db.execute('SELECT due FROM throttle').fetchone()[0]
    if due>time.time():
        raise SystemExit('Cooling down until '+str(due))
    client=r.authenticated_client()
    pause=interval
    for index in range(len(pages),100):
        time.sleep(pause)
        params={'invitation':'ICLR.cc/2027/Conference/-/Submission','limit':1000,'sort':'id'}
        if after:
            params['after']=after
        else:
            params['count']='true'
        start=time.time()
        resp=client.session.get(r.API+'notes',params=params,headers=client.headers,timeout=100,allow_redirects=False)
        now=int(time.time())
        headers={k:v for k,v in resp.headers.items() if 'ratelimit' in k.lower().replace('-','') or k.lower()=='retry-after'}
        with (out/'requests.jsonl').open('a') as f:
            print(json.dumps(dict(start=start,end=time.time(),code=resp.status_code,headers=headers,params=params)),file=f)
        if resp.status_code!=200:
            wait=r.delay(resp.headers.get('Retry-After'),now,db.execute('SELECT strikes FROM throttle').fetchone()[0])
            with db:
                db.execute('UPDATE throttle SET due=?,strikes=strikes+1',(now+wait,))
            raise SystemExit(f'HTTP {resp.status_code}, {headers}, wait {wait}')
        pause=cooldown(headers,interval)
        data=resp.json()
        notes=data['notes']
        if total is None:
            total=data['count']
        ids=[n['id'] for n in notes]
        if not ids or len(set(ids))!=len(ids) or seen.intersection(ids):
            raise ValueError(('Unexpected page',index,len(seen),total))
        seen.update(ids)
        statuses={}
        with db:
            db.execute('UPDATE throttle SET due=?,strikes=0',(now+pause,))
            for n in notes:
                k=n['id']
                if k not in accepted:
                    continue
                if db.execute("SELECT 1 FROM bylines WHERE edition='ICLR2027' AND paper=?",(k,)).fetchone():
                    status='cached'
                else:
                    status=r.ingest(db,'note',k,accepted[k]['title'],{'notes':[n]},now)
                statuses[k]=status
                if status!='cached':
                    db.execute("UPDATE queue SET status=?,due=? WHERE kind='note' AND key=?",('done' if status=='ok' else status,now+7*r.DAY,k))
        results.update(statuses)
        page=dict(after=after,total=total,ids=ids,results=statuses,ts=now)
        path=out/f'page-{index:03}.json'
        temp=path.with_suffix('.tmp')
        temp.write_text(json.dumps(page))
        temp.replace(path)
        after=ids[-1]
        print(index,len(seen),total,len(results),Counter(results.values()),headers,flush=True)
        if len(seen)>=total:
            break
    client.session.close()
    assert len(seen)==total
    print('Missing',len(accepted.keys()-results.keys()))
    print('Neuroscience',Counter(results.get(k,'missing') for k,x in accepted.items() if x['neuroscience']=='1'))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--interval',type=int,default=5)
    a=p.parse_args()
    if a.interval<5:
        p.error('Minimum interval is 5 seconds')
    collect(a.out,a.interval)
    summarize(a.out)
