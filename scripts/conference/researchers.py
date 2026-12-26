"""Local author registry. Scope conference IDs separately from OpenReview profiles."""
import argparse
import json
import sqlite3
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import requests

ROOT=Path(__file__).resolve().parents[2]
DEFAULT=ROOT/"data/researchers.db"
API="https://api2.openreview.net/"
DAY=86400
SCHEMA="""
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS people(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS identifiers(provider TEXT,external_id TEXT,person INTEGER REFERENCES people,
 PRIMARY KEY(provider,external_id)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS bylines(edition TEXT,paper TEXT,position INTEGER,person INTEGER REFERENCES people,
 name TEXT,source TEXT,PRIMARY KEY(edition,paper,position)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS evidence(edition TEXT,paper TEXT,position INTEGER,affiliations TEXT,countries TEXT,
 PRIMARY KEY(edition,paper,position),FOREIGN KEY(edition,paper,position) REFERENCES bylines) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS careers(person INTEGER REFERENCES people,start_year INTEGER,end_year INTEGER,
 institution TEXT,country TEXT,source TEXT,checked INTEGER);
CREATE TABLE IF NOT EXISTS queue(kind TEXT,key TEXT,title TEXT,status TEXT DEFAULT 'new',
 attempts INTEGER DEFAULT 0,due INTEGER DEFAULT 0,PRIMARY KEY(kind,key)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS calls(ts INTEGER,kind TEXT,key TEXT,http INTEGER,status TEXT,next_try INTEGER);
CREATE TABLE IF NOT EXISTS throttle(id INTEGER PRIMARY KEY,due INTEGER,strikes INTEGER);
INSERT OR IGNORE INTO throttle VALUES(1,0,0);
"""


def person(c,provider,key,name):
    row=c.execute("SELECT person FROM identifiers WHERE provider=? AND external_id=?",(provider,key)).fetchone()
    if row:
        return row[0]
    pid=c.execute("INSERT INTO people(name) VALUES(?)",(name,)).lastrowid
    c.execute("INSERT INTO identifiers VALUES(?,?,?)",(provider,key,pid))
    return pid


def seed(c,path):
    with path.open(encoding="utf8") as f:
        for line in f:
            paper=json.loads(line)
            for pos,a in enumerate(paper["authors"],1):
                if not a.get("id"):
                    raise ValueError("Missing venue ID")
                pid=person(c,"neurips.cc/2026",str(a["id"]),a["name"])
                key=("NeurIPS2026",str(paper["id"]),pos)
                c.execute("INSERT OR IGNORE INTO bylines VALUES(?,?,?,?,?,?)",(*key,pid,a["name"],paper["official_url"]))
                c.execute("INSERT OR IGNORE INTO evidence VALUES(?,?,?,?,?)",(*key,json.dumps(a["raw"]),json.dumps(a["countries"])))


def seed_iclr(c):
    import csv
    with (ROOT/"getfiles/iclr2027/decisions.csv").open(encoding="utf-8-sig",newline="") as f:
        accepted=[(r["id"],r["title"]) for r in csv.DictReader(f) if r["decision"]=="Accept"]
    if not accepted or len(accepted)!=len(dict(accepted)):
        raise ValueError("Invalid accepted paper IDs")
    c.executemany("INSERT OR IGNORE INTO queue(kind,key,title) VALUES('note',?,?)",accepted)


def delay(header,now,strikes):
    backoff=min(3600,60*2**min(strikes,6))
    if header:
        try:
            return max(backoff,int(header))
        except ValueError:
            try:
                return max(backoff,int(parsedate_to_datetime(header).timestamp()-now))
            except (ValueError,TypeError,OverflowError):
                pass
    return backoff


def ingest(c,kind,key,title,data,now):
    if kind=="note":
        notes=data.get("notes",[])
        if len(notes)!=1 or notes[0].get("id")!=key:
            return "missing"
        note=notes[0]
        fields=note["content"]
        if "everyone" not in note.get("readers",[]) or any("everyone" not in fields.get(k,{}).get("readers",["everyone"]) for k in ("authors","authorids")):
            return "unavailable"
        if fields["title"]["value"].strip()!=title.strip():
            return "conflict"
        names=fields.get("authors",{}).get("value",[])
        ids=fields.get("authorids",{}).get("value",[])
        if not names or len(names)!=len(ids) or any(not k.startswith("~") or "@" in k or not n or "@" in n or n.lower()=="anonymous" for k,n in zip(ids,names)):
            return "unavailable"
        for pos,(k,n) in enumerate(zip(ids,names),1):
            pid=person(c,"openreview",k,n)
            c.execute("INSERT INTO bylines VALUES('ICLR2027',?,?,?,?,?)",(key,pos,pid,n,"https://openreview.net/forum?id="+key))
            c.execute("INSERT OR IGNORE INTO queue(kind,key) VALUES('profile',?)",(k,))
    else:
        profiles=data.get("profiles",[])
        if len(profiles)!=1 or profiles[0].get("id")!=key:
            return "missing"
        history=profiles[0]["content"].get("history",[])
        if isinstance(history,dict):
            if "everyone" not in history.get("readers",["everyone"]):
                return "unavailable"
            history=history.get("value",[])
        pid=c.execute("SELECT person FROM identifiers WHERE provider='openreview' AND external_id=?",(key,)).fetchone()[0]
        if not history:
            return "missing"
        for item in history:
            org=item.get("institution") or {}
            if org.get("name"):
                c.execute("INSERT INTO careers VALUES(?,?,?,?,?,?,?)",(pid,item.get("start"),item.get("end"),org["name"],org.get("country"),"openreview",now))
    return "ok"


def step(c,get,clock=time.time,interval=60):
    now=int(clock())
    due,strikes=c.execute("SELECT due,strikes FROM throttle WHERE id=1").fetchone()
    if due>now:
        print("Cooling down until",datetime.fromtimestamp(due,timezone.utc))
        return False
    job=c.execute("""SELECT kind,key,title,attempts FROM queue WHERE due<=? AND attempts<6
        AND status NOT IN ('done','conflict') ORDER BY due,kind DESC,key LIMIT 1""",(now,)).fetchone()
    if not job:
        return False
    kind,key,title,attempts=job
    status,code,header="network",0,None
    try:
        resp=get(API+kind+"s",params={"id" if kind=="note" else "ids":key},timeout=25,allow_redirects=False)
        code=resp.status_code
        header=resp.headers.get("Retry-After")
        status="http"
        if code==200:
            with c:
                status=ingest(c,kind,key,title,resp.json(),now)
    except (requests.RequestException,KeyError,ValueError,TypeError,AttributeError):
        status="invalid_response"
    now=int(clock())
    limited=code in (401,403,429) or code>=500 or code==0 or status=="invalid_response"
    wait=delay(header,now,strikes) if limited else interval
    if code in (401,403):
        wait=max(wait,DAY)
    if status=="ok" and kind=="note":
        status="done"
    retry=now+(wait if limited else (180*DAY if status=="ok" else 7*DAY))
    with c:
        c.execute("UPDATE throttle SET due=?,strikes=? WHERE id=1",(now+wait,strikes+1 if limited else 0))
        c.execute("UPDATE queue SET status=?,attempts=?,due=? WHERE kind=? AND key=?",
                  (status,attempts+1 if limited else 0,retry,kind,key))
        c.execute("INSERT INTO calls VALUES(?,?,?,?,?,?)",(now,kind,key,code,status,retry))
    print(kind,key,code,status,"wait",wait)
    return not limited


def authenticated_client():
    """Sign in once. Never redirect credentials or fall back to anonymous reads."""
    import os
    import openreview
    from dotenv import dotenv_values
    cfg=dotenv_values(ROOT/".env",interpolate=False)
    username=cfg.get("OPEN_REVIEW_USER_NAME")
    password=cfg.get("OPEN_REVIEW_USER_PASSWORD")
    if not username or not password:
        raise SystemExit("OpenReview credentials missing")
    if os.getenv("OPENREVIEW_USERNAME") or os.getenv("OPENREVIEW_PASSWORD"):
        raise SystemExit("Conflicting SDK auto-login environment variables")
    client=openreview.api.OpenReviewClient(baseurl=API.rstrip("/"))
    client.session.mount("https://",requests.adapters.HTTPAdapter(max_retries=0))
    post=client.session.post
    def login_post(url,**kwargs):
        if url!=API+"login":
            raise SystemExit("Unexpected authentication endpoint")
        resp=post(url,timeout=30,allow_redirects=False,**kwargs)
        print("OpenReview login HTTP",resp.status_code)
        if resp.status_code!=200:
            retry=resp.headers.get("Retry-After","")
            print("Retry-After seconds",retry if retry.isdigit() else "unspecified")
            print("response format","JSON" if "json" in resp.headers.get("Content-Type","") else "other")
            raise SystemExit("Login failed. No paper requests sent.")
        if resp.json().get("mfaPending"):
            raise SystemExit("OpenReview requires MFA. No paper requests sent.")
        return resp
    client.session.post=login_post
    try:
        client.login_user(username,password)
        if not client.headers.get("Authorization"):
            raise SystemExit("Missing authorization after login")
    except Exception as exc:
        raise SystemExit("Login failed: "+type(exc).__name__) from None
    finally:
        client.session.post=post
    return client


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--db",type=Path,default=DEFAULT)
    p.add_argument("--seed",type=Path)
    p.add_argument("--seed-iclr",action="store_true")
    p.add_argument("--requests",type=int,default=0)
    p.add_argument("--check-login",action="store_true",help="Test login only")
    p.add_argument("--interval",type=int,default=60)
    args=p.parse_args()
    if args.check_login:
        authenticated_client().session.close()
        print("Authenticated. No paper requests sent.")
        return
    if args.interval<5:
        p.error("--interval must be at least 5 seconds")
    c=sqlite3.connect(args.db)
    c.executescript(SCHEMA)
    if args.seed_iclr:
        with c:
            seed_iclr(c)
    if args.seed:
        with c:
            seed(c,args.seed)
    if args.requests and c.execute("SELECT due FROM throttle").fetchone()[0]>time.time():
        print("Cooling down. No login or data request sent.")
        args.requests=0
    if args.requests:
        client=authenticated_client()
        def get(url,**kwargs):
            return client.session.get(url,headers=client.headers,**kwargs)
    for i in range(args.requests):
        if i:
            time.sleep(args.interval)
        if not step(c,get=get,interval=args.interval):
            break
    if args.requests:
        client.session.close()
    print({t:c.execute("SELECT count(*) FROM "+t).fetchone()[0] for t in ("people","bylines","evidence","careers","queue","calls")})
    print(c.execute("PRAGMA integrity_check").fetchone(),c.execute("PRAGMA foreign_key_check").fetchall())
    c.close()


if __name__=="__main__":
    main()
