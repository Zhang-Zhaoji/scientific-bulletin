"""Link public arXiv versions as evidence, never as conference author IDs."""
import csv
import json
import re
import sqlite3
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict, Counter
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "tmps/iclr2027/identity"
SCHEMA = """CREATE TABLE IF NOT EXISTS preprint_evidence(
    edition TEXT, forum TEXT, version TEXT, published TEXT, updated TEXT,
    title TEXT, abstract_similarity REAL, status TEXT, authors_json TEXT, source TEXT,
    PRIMARY KEY(edition,forum,version))"""


def norm(text):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD",text).casefold())


def build():
    data=ROOT/"getfiles/iclr2027"
    chosen={r["id"] for r in map(json.loads,(data/"selection.jsonl").open(encoding="utf8"))}
    papers={r["id"]:r for r in map(json.loads,(data/"screen.jsonl").open(encoding="utf8")) if r["id"] in chosen}
    assert len(chosen)==len(papers)==len({norm(p["title"]) for p in papers.values()})
    titles={norm(r["title"]):k for k,r in papers.items()}
    matches=defaultdict(dict)
    paths=sorted(RUN.glob("*.xml"))
    partial=[]
    for path in paths:
        root=ET.parse(path)
        entries=root.findall("{*}entry")
        total=int(root.findtext("{*}totalResults"))
        if len(entries)!=total:
            partial.append((path.name,len(entries),total))
        for e in entries:
            title=" ".join(e.findtext("{*}title").split())
            forum=titles.get(norm(title))
            if not forum:
                continue
            version=e.findtext("{*}id").split("/abs/")[-1]
            assert re.fullmatch(r"\d{4}\.\d+v\d+",version)
            a,b=norm(papers[forum]["abstract"]),norm(e.findtext("{*}summary"))
            ratio=SequenceMatcher(None,a,b,autojunk=False).ratio()
            names=[" ".join(t.findtext("{*}name").split()) for t in e.findall("{*}author")]
            assert names and all(names)
            matches[forum][version]=dict(forum=forum,version=version,title=title,
                published=e.findtext("{*}published"),updated=e.findtext("{*}updated"),
                similarity=ratio,authors=names,source="https://arxiv.org/abs/"+version)
    records=[]
    for forum,versions in matches.items():
        for row in versions.values():
            row["status"]="check" if len(versions)>1 or row["similarity"]<.9 else ("exact" if row["similarity"]==1 else "close")
            records.append(row)
    return papers,records,len(paths),partial


def main():
    papers,records,count,partial=build()
    db=sqlite3.connect(ROOT/"data/researchers.db")
    with db:
        db.execute(SCHEMA)
        for x in records:
            db.execute("INSERT OR REPLACE INTO preprint_evidence VALUES(?,?,?,?,?,?,?,?,?,?)",
                ("ICLR2027",x["forum"],x["version"],x["published"],x["updated"],x["title"],x["similarity"],
                 x["status"],json.dumps(x["authors"],ensure_ascii=False),x["source"]))
        assert not db.execute("PRAGMA foreign_key_check").fetchall()
        assert db.execute("PRAGMA integrity_check").fetchone()==("ok",)
    db.close()
    grouped=defaultdict(list)
    for x in records:
        grouped[x["forum"]].append(x)
    with (RUN/"preprint_evidence.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f)
        w.writerow(["论文","OpenReview","会议身份核验","预印本匹配","摘要相似度","公开预印本署名（不等同于会议作者）","arXiv版本","版本更新日期"])
        for k,p in papers.items():
            for x in grouped.get(k,[{}]):
                label={"exact":"规范化摘要一致","close":"摘要高度相似","check":"待核","none":"未匹配"}[x.get("status","none")]
                w.writerow([p["title"],p["forum_url"],"未核实",label,round(x["similarity"],4) if x else "",
                            "；".join(x.get("authors",[])),x.get("source",""),x.get("updated","")])
    stats=dict(papers=len(papers),queries=count,partial=partial,matched=len(grouped),states=Counter(x["status"] for x in records),
               authors=sum(len(x["authors"]) for x in records if x["status"]!="check"))
    print(stats)
    (RUN/"summary.json").write_text(json.dumps(stats,indent=2))
    print([(x["title"][:28],x["authors"][0]) for x in records if x["status"]!="check"][:5])


if __name__=="__main__":
    main()
