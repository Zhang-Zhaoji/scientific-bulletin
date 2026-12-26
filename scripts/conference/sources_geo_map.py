"""Render an HTML country map from normalized papers with verified affiliations."""

import argparse
from collections import Counter
import html
import json
from pathlib import Path

from sources import read_jsonl


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("papers", type=Path, help="Normalized conference paper JSONL")
    parser.add_argument("output", type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--accepted-only", action="store_true")
    args = parser.parse_args()
    papers = {
        row["id"]: row for row in read_jsonl(args.papers)
        if not args.accepted_only or row["decision"].casefold().startswith(("accept", "conditional accept"))
    }
    counts = Counter(country for paper in papers.values() for country in set(paper["countries"]))
    if not counts:
        parser.error("No verified paper–country records are available")
    coverage = sum(bool(paper["countries"]) for paper in papers.values())
    assets = Path(__file__).resolve().parents[2] / "visualize" / "assets"
    world = (assets / "maps" / "world.js").read_text(encoding="utf-8")
    chart = (assets / "echarts.min.js").read_text(encoding="utf-8")
    name_map = {"United States of America": "United States", "England": "United Kingdom"}
    options = {
        "title": {"text": args.title, "subtext": f"Coverage: {coverage:,}/{len(papers):,} papers"},
        "tooltip": {"trigger": "item"},
        "visualMap": {"min": 1, "max": max(counts.values()), "inRange": {"color": ["#f4c078", "#a73024"]}},
        "series": [{
            "name": "Papers",
            "type": "map",
            "map": "world",
            "roam": True,
            "nameMap": name_map,
            "data": [{"name": name, "value": count} for name, count in counts.most_common()],
            "itemStyle": {"areaColor": "#e8e7e2"},
        }],
    }
    payload = json.dumps(options, ensure_ascii=False).replace("<", "\\u003c")
    title = html.escape(args.title)
    rows = "\n".join(f"<tr><th scope='row'>{html.escape(name)}</th><td>{n:,}</td></tr>"
                     for name, n in counts.most_common())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(f"""<!DOCTYPE html>
<html lang="en"><meta charset="utf-8"><title>{title}</title>
<div id="map" style="height:70vh"></div>
<p>Each paper is counted once per country or region. Gray regions have no matched records.</p>
<table><thead><tr><th>Country or region</th><th>Papers</th></tr></thead><tbody>{rows}</tbody></table>
<script>{chart}</script><script>{world}</script>
<script>const chart = echarts.init(document.getElementById('map'));
chart.setOption({payload});
window.addEventListener('resize', () => chart.resize());</script></html>
""", encoding="utf-8")


if __name__ == "__main__":
    main()
