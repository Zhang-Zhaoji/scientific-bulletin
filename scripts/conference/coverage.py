"""Aggregate the same paper-level evidence twice, for a whole venue and a subset."""
from pathlib import Path
from collections import defaultdict,Counter
import argparse,csv,json,sqlite3,unicodedata
ROOT=Path(__file__).resolve().parents[2]


def summarize(papers,ids):
    if not ids or not ids<=papers.keys():
        raise ValueError("Invalid cohort IDs")
    people=set()
    names=set()
    pairs=set()
    regions=defaultdict(lambda:[set(),set(),set()])
    counts=Counter()
    for k in ids:
        authors=papers[k]
        if not authors:
            counts["no_byline"]+=1
            continue
        located=0
        for a in authors:
            pid=a["id"]
            if not pid or (k,pid) in pairs:
                raise ValueError(f"Missing or duplicate ID on {k}")
            pairs.add((k,pid))
            people.add(pid)
            names.add(" ".join(unicodedata.normalize("NFKC",a["name"]).casefold().split()))
            if a["countries"]:
                located+=1
                counts["located_pairs"]+=1
            else:
                counts["unresolved" if a["raw"] else "no_institution"]+=1
            for region in set(a["countries"]):
                p,u,b=regions[region]
                p.add(k);u.add(pid);b.add((k,pid))
        counts["complete" if located==len(authors) else "partial" if located else "unlocated"]+=1
    assert counts["located_pairs"]+counts["unresolved"]+counts["no_institution"]==len(pairs)
    known=bool(pairs)
    stats=dict(papers=len(ids),no_byline=counts["no_byline"],located=counts["complete"]+counts["partial"],
               complete=counts["complete"],partial=counts["partial"],unlocated_with_byline=counts["unlocated"],
               regions=len(regions) if known else None,profiles=len(people) if known else None,
               names=len(names) if known else None,pairs=len(pairs) if known else None)
    for field in ("located_pairs","unresolved","no_institution"):
        stats[field]=counts[field] if known else None
    return stats,{r:tuple(map(len,v)) for r,v in regions.items()}


def both(papers,selected,dest):
    output={}
    with (dest/"country_counts.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f)
        w.writerow(["cohort","region","papers","profile_ids","author_paper_pairs"])
        for name,ids in [("accepted",set(papers)),("neuroscience",selected)]:
            stats,regions=summarize(papers,ids)
            output[name]=stats
            for region,values in sorted(regions.items(),key=lambda x:(-x[1][0],x[0])):
                w.writerow([name,region,*values])
    (dest/"coverage.json").write_text(json.dumps(output,indent=2)+"\n",encoding="utf8")
    print(output)
    return output


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--check-neurips",action="store_true")
    args=p.parse_args()
    if args.check_neurips:
        src=ROOT/"tmps/neurips2026_initial"
        papers={x["id"]:x["authors"] for x in map(json.loads,(src/"all_tracks_geo/paper_author_geography.jsonl").open(encoding="utf8"))}
        selected={x["id"] for x in map(json.loads,(src/"deepseek_selection.jsonl").open(encoding="utf8"))}
        result=both(papers,selected,ROOT/"tmps/iclr2027/full_scope")
        fields="papers located regions pairs located_pairs unresolved no_institution profiles complete partial".split()
        assert [[x[k] for k in fields] for x in result.values()]==[[8999,8483,86,49379,35989,12648,742,36838,3979,4504],[378,357,41,2143,1700,413,30,2019,180,177]]
        return
    data=ROOT/"getfiles/iclr2027"
    rows=list(csv.DictReader((data/"decisions.csv").open(encoding="utf8")))
    accepted={r["id"]:r for r in rows if r["decision"]=="Accept"}
    assert len(accepted)==sum(r["decision"]=="Accept" for r in rows)
    selected={x["id"] for x in map(json.loads,(data/"selection.jsonl").open(encoding="utf8"))}
    db=sqlite3.connect((ROOT/"data/researchers.db").as_uri()+"?mode=ro",uri=True)
    queue=dict(db.execute("SELECT key,status FROM queue WHERE kind='note'"))
    assert accepted.keys()<=queue.keys()
    papers={k:[] for k in accepted}
    for k,pid,name,raw,geo in db.execute("""SELECT b.paper,b.person,b.name,e.affiliations,e.countries
         FROM bylines b LEFT JOIN evidence e USING(edition,paper,position)
         WHERE b.edition='ICLR2027' ORDER BY b.paper,b.position"""):
        papers[k].append(dict(id=pid,name=name,raw=json.loads(raw or '[]'),countries=json.loads(geo or '[]')))
    db.close()
    with (data/"accepted.csv").open("w",encoding="utf-8-sig",newline="") as out:
        w=csv.writer(out)
        w.writerow(["forum","title","url","neuroscience","byline_verified","located"])
        for k,r in accepted.items():
            w.writerow([k,r["title"],r["forum_url"],int(k in selected),int(bool(papers[k])),int(any(a["countries"] for a in papers[k]))])
    both(papers,selected,data)


if __name__=="__main__":
    main()
