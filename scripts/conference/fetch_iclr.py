"""Collect the immutable ICLR 2027 public OpenReview mirror on Hugging Face."""

import argparse
import json
from compact_reviews import compact
import re
from pathlib import Path
from tempfile import TemporaryDirectory

from fetch_common import download
from sources import iclr, write_jsonl

REVISION = "8d94772af773e1a3ec1ab4736a8192954e797f4c"
REPO = "https://huggingface.co/datasets/nielsr/iclr-2027-reviews/resolve"
JOIN = """
WITH submissions AS (
    SELECT *
    FROM read_parquet(?)
    QUALIFY row_number() OVER (
        PARTITION BY id ORDER BY modified_at DESC NULLS LAST, created_at DESC NULLS LAST,
        title, abstract, primary_area, status, forum_url
    ) = 1
), decision_notes AS (
    SELECT forum_id, id AS note_id, content->>'decision' AS decision
    FROM read_parquet(?)
    WHERE kind = 'decision' AND nullif(trim(content->>'decision'), '') IS NOT NULL
    QUALIFY row_number() OVER (
        PARTITION BY forum_id ORDER BY modified_at DESC NULLS LAST, created_at DESC NULLS LAST, id DESC, content
    ) = 1
)
SELECT submissions.*, decision_notes.decision, decision_notes.note_id
FROM submissions LEFT JOIN decision_notes ON submissions.id = decision_notes.forum_id
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--revision", default=REVISION)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.revision):
        parser.error("--revision must be a full commit SHA")
    revision_path = args.run_dir / "sha"
    if args.offline and (not revision_path.is_file() or revision_path.read_text().strip() != args.revision):
        parser.error(f"Offline cache must identify revision {args.revision} in {revision_path}")
    if not args.offline:
        revision_path.unlink(missing_ok=True)
    base = f"{REPO}/{args.revision}/data"
    submissions = download(f"{base}/submissions.parquet", args.run_dir / "subs.parquet", args.offline)
    reviews = download(f"{base}/reviews.parquet", args.run_dir / "reviews.parquet", args.offline)
    import duckdb

    with TemporaryDirectory(dir=args.run_dir) as scratch:
        notes = args.run_dir / "decisions_meta.parquet"
        raw = args.run_dir / "notes.parquet"
        if not args.offline or not notes.exists():
            source = download(f"{base}/notes.parquet", raw if args.offline else Path(scratch)/"notes.parquet", args.offline)
            if not args.offline:
                source.with_suffix(".parquet.source.json").replace(args.run_dir/"notes.parquet.source.json")
            with duckdb.connect() as db:
                audit=compact(db,source,reviews,notes)
            (args.run_dir/"compression.json").write_text(json.dumps(audit,indent=2),encoding="utf8")
        joined = Path(scratch) / "joined.parquet"
        with duckdb.connect() as connection:
            query = connection.sql(JOIN, params=[str(submissions), str(notes)])
            query.write_parquet(str(joined))
        papers = list(iclr(joined))
        joined.replace(args.run_dir / "joined.parquet")
    write_jsonl(args.output, papers)
    if not args.offline:
        revision_path.write_text(args.revision + "\n", encoding="ascii")
    print(f"ICLR 2027: {len(papers)} unique submissions at {args.revision}")


if __name__ == "__main__":
    main()
