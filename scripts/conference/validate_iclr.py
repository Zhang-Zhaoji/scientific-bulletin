"""Validate staged links and cards, then optionally publish only the special issue."""
import argparse
import shutil
from pathlib import Path
from collections import Counter
from bs4 import BeautifulSoup
from PIL import Image
from render import keyed

ROOT=Path(__file__).resolve().parents[2]
RUN=ROOT/"tmps/iclr2027"
REPORT="report_20261220_specialissue.html"
DATA=ROOT/"getfiles/iclr2027"


def validate(site):
    ids={"paper-"+k for k in keyed(DATA/"selection.jsonl")}
    dom=BeautifulSoup((site/REPORT).read_text(encoding="utf8"),"html.parser")
    targets=Counter(x["id"] for x in dom.select("[id]"))
    assert {k for k in targets if k.startswith("paper-")}==ids
    assert all(targets[k]==1 for k in ids)
    assert all(targets[a["href"][1:]] for a in dom.select('a[href^="#"]'))
    assert Counter(a["href"][1:] for a in dom.select('nav[aria-label="逐篇索引"] a'))==Counter(ids)
    page=BeautifulSoup((site/"index.html").read_text(encoding="utf8"),"html.parser")
    cover=page.find("a",href=REPORT).img["src"]
    assert cover=="assets/covers/specialissue/20261220.png"
    assets={cover,"assets/conf_visualization/iclr_2027/score_distribution.png",
            "assets/conf_visualization/iclr_2027/geo_primary_areas.png"}
    assert assets <= {x["src"] for x in dom.select("img[src]")}
    for src in assets:
        with Image.open(site/src) as im:
            if src==cover:
                assert im.size==(1448,1086)
            im.verify()
    print(site,len(ids),"cards, unique index, internal links and images OK")
    return assets


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--apply",action="store_true")
    args=parser.parse_args()
    assets=validate(RUN/"site")
    if args.apply:
        for name in [*sorted(assets), REPORT, "index.html"]:
            target=ROOT/"docs"/name
            target.parent.mkdir(exist_ok=True,parents=True)
            tmp=target.with_suffix(".pending")
            shutil.copyfile(RUN/"site"/name,tmp)
            tmp.replace(target)
        validate(ROOT/"docs")
