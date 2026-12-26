"""Convert cached conference source data to one paper record per line."""

import argparse
import csv
import json
from pathlib import Path


def read_jsonl(path):
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def write_jsonl(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in records:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def neurips(papers, geography=None):
    affiliations = {}
    if geography:
        for row in read_jsonl(geography):
            affiliations[str(row["id"])] = {
                "institutions": sorted({name for author in row["authors"] for name in author["raw"]}),
                "countries": row["countries"],
            }
    for row in read_jsonl(papers):
        paper_id = str(row["id"])
        yield {
            "id": paper_id,
            "title": row["title"],
            "abstract": row.get("abstract") or "",
            "primary_area": row.get("topic") or "",
            "track": row.get("track") or "",
            "status": "",
            "decision": row.get("decision") or "",
            "url": f"https://neurips.cc/virtual/2026/poster/{paper_id}",
            "authors": row.get("authors") or [],
            "institutions": [],
            "countries": [],
            **affiliations.get(paper_id, {}),
        }


def iclr(snapshot, authors_file=None):
    import duckdb

    metadata = {
        str(row["id"]): {key: row.get(key) or [] for key in ("authors", "institutions", "countries")}
        for row in read_jsonl(authors_file)
    } if authors_file else {}
    with duckdb.connect() as connection:
        cursor = connection.execute(
            """SELECT id, title, abstract, primary_area, status, decision, forum_url
               FROM read_parquet(?) ORDER BY number, id""",
            [str(snapshot)],
        )
        seen = set()
        while batch := cursor.fetchmany(1000):
            for paper_id, title, abstract, area, status, decision, url in batch:
                if paper_id in seen:
                    raise ValueError(f"Duplicate forum ID: {paper_id}")
                seen.add(paper_id)
                yield {
                    "id": paper_id,
                    "title": title,
                    "abstract": abstract or "",
                    "primary_area": area or "",
                    "track": "Main",
                    "status": status or "",
                    "decision": decision or "",
                    "url": url,
                    "authors": [],
                    "institutions": [],
                    "countries": [],
                    **metadata.get(paper_id, {}),
                }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("conference", choices=("neurips2026", "iclr2027"))
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--affiliations", type=Path)
    options = parser.parse_args()
    load = neurips if options.conference == "neurips2026" else iclr
    write_jsonl(options.output, load(options.input, options.affiliations))


if __name__ == "__main__":
    main()
