"""Collect and deduplicate the NeurIPS 2026 official virtual-site paper feeds."""

import argparse
import html
import json
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from fetch_common import download
from sources import write_jsonl

BASE = "https://neurips.cc/static/virtual/data/neurips-2026-"
TRACKS = (
    ("NeurIPS.cc/2026/Conference", "Main"),
    ("Evaluations_and_Datasets_Track", "Evaluations & Datasets"),
    ("Position_Paper_Track", "Position"),
)


def clean(value):
    return " ".join(html.unescape(str(value or "")).split())


def normalized(value):
    value = unicodedata.normalize("NFKC", clean(value)).casefold()
    return "".join(ch for ch in value if ch.isalnum())


def forum_id(url):
    url = urlparse(url or "")
    if url.hostname != "openreview.net" or url.path not in ("/forum", "/pdf"):
        return ""
    return parse_qs(url.query).get("id", [""])[0]


def track(row):
    source = row.get("sourceurl") or ""
    for key, label in TRACKS:
        if key in source:
            return label
    if source.startswith("journal-track/"):
        return "Journal"
    return source or "Unknown"


def read_abstracts(path):
    with path.open(encoding="utf-8-sig") as handle:
        document = json.load(handle)
    if isinstance(document, dict) and isinstance(document.get("results"), list):
        document = document["results"]
    if isinstance(document, dict):
        rows = document.items()
    else:
        rows = ((str(row["id"]), row) for row in document)
    return {
        key: text for key, value in rows
        if (text := clean(value.get("abstract") or value.get("description") or value.get("text")
                         if isinstance(value, dict) else value))
        and len(text) >= 50
    }


def deduplicate(events, abstracts):
    def identity(event):
        names = tuple(normalized(author.get("fullname")) for author in event.get("authors") or [])
        title = normalized(event.get("name"))
        return (title, names) if title and names and all(names) else ("event", event["id"])

    forums = defaultdict(set)
    for event in events:
        if forum := forum_id(event.get("paper_url")):
            forums[identity(event)].add(forum)
    grouped = defaultdict(list)
    for event in events:
        fallback = identity(event)
        forum = forum_id(event.get("paper_url"))
        candidates = forums[fallback]
        if not forum and len(candidates) == 1:
            forum = next(iter(candidates))
        grouped[("forum", forum) if forum else fallback].append(event)

    for group in grouped.values():
        group.sort(key=lambda event: (
            event.get("eventtype") != "Poster", -len(abstracts.get(str(event["id"]), "")), event["id"]
        ))
        event = group[0]
        authors = event.get("authors") or []
        yield {
            "id": str(event["id"]),
            "title": clean(event["name"]),
            "abstract": next((abstracts[str(row["id"])] for row in group if str(row["id"]) in abstracts), ""),
            "primary_area": event.get("topic") or "",
            "track": track(event),
            "status": "",
            "decision": event.get("decision") or "",
            "url": "https://neurips.cc" + event["virtualsite_url"],
            "authors": [author["fullname"] for author in authors if author.get("fullname")],
            "institutions": sorted({clean(author["institution"]) for author in authors if author.get("institution")} - {""}),
            "countries": [],
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    events_path = download(BASE + "orals-posters.json", args.run_dir / "official-orals-posters.json", args.offline)
    abstracts_path = download(BASE + "abstracts.json", args.run_dir / "official-abstracts.json", args.offline)
    with events_path.open(encoding="utf-8-sig") as handle:
        source = json.load(handle)
    events = source["results"] if isinstance(source, dict) else source
    if isinstance(source, dict) and (source.get("next") or source.get("count", len(events)) != len(events)):
        raise ValueError("Official event snapshot was incomplete")
    papers = list(deduplicate(events, read_abstracts(abstracts_path)))
    if len({paper["id"] for paper in papers}) != len(papers):
        raise ValueError("Conflicting official event IDs across paper identities")
    write_jsonl(args.output, papers)
    print(f"NeurIPS 2026: {len(events)} source events, {len(papers)} deduplicated papers")


if __name__ == "__main__":
    main()
