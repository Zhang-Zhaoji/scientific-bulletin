"""Assemble one inclusive week from source files, a live collection or an offline archive."""
import argparse
from collections import Counter
from datetime import date
from html import unescape
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.paper_identity import canonical_doi, identifier, normalize_title, paper_key, stable_ids
from src.weekly_collection import (
    filter_date_range, is_junk_title, load_historical_identifiers, merge_groups, paper_date,
)
from src.weekly_io import read_json, read_jsonl, write_json, write_jsonl
from scripts.audit_bulletin_abstracts import substantive

NON_RESEARCH = {"published erratum", "expression of concern", "comment", "news",
                "retraction notice", "editorial", "letter", "discussion"}
WITHDRAWN = re.compile(r"\b(?:this (?:paper|preprint|manuscript) (?:has been|is|was) withdrawn"
                       r"|the authors (?:have )?withdrawn (?:this|their)|^withdrawn[:.])", re.I | re.M)


def collect_sources(start, end, run, replay, audit):
    """Reuse publisher/bioRxiv snapshots. Reparse PubMed and arXiv from original responses."""
    from scripts.fetch_bulletin_arxiv import collect_week as arxiv, page_loader
    from scripts.fetch_bulletin_pubmed import collect_week as pubmed

    live = run / "network_live"
    if not replay:
        for script, folder in (("supplement_bulletin_sources", "indexes"),
                               ("supplement_biorxiv_week", "biorxiv")):
            subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / (script + ".py")),
                            "--start-date", str(start), "--end-date", str(end),
                            "--output-dir", str(run / folder)], check=True)
        (live / "pubmed_cache").mkdir(parents=True, exist_ok=True)

    groups = {}
    for key, base, count in (("publisher_and_index", run / "indexes/supplement", "count"),
                             ("bioRxiv", run / "biorxiv/biorxiv_supplement", "unique_papers")):
        evidence = read_json(base.with_name(base.name + "_audit.json"))
        audit[key] = evidence
        rows = read_jsonl(base.with_suffix(".jsonl"))
        if evidence["date_range"] != audit["date_range"] or len(rows) != evidence[count]:
            raise ValueError(f"{key} snapshot interval or count does not match audit")
        if key == "bioRxiv" and not evidence.get("complete_pagination"):
            raise ValueError("Incomplete bioRxiv snapshot")
        groups[key] = rows
    groups["pubmed"], audit["pubmed"] = pubmed(start, end, live / "pubmed_cache", replay)
    if any(query["status"] != "ok" for query in audit["pubmed"]):
        raise ValueError("Incomplete PubMed queries. See source audit.")
    audit["arXiv"] = {}
    groups["arXiv"] = arxiv(start, end, page_loader(live, replay), audit["arXiv"])
    # Preserve source priority when supplementing an existing publication.
    return {k: groups[k] for k in ("publisher_and_index", "pubmed", "bioRxiv", "arXiv")}


def evidence_title(text):
    # Europe PMC uses inline markup for indices rendered in parentheses by PubMed.
    return normalize_title(re.sub(r"</?(?:sub|sup|i|b|em)>", "", unescape(text or ""), flags=re.I))


def screened_groups(groups, decisions, audit):
    """Propagate documented exclusions across duplicate sources, scoped to the same version."""
    blocked = set()
    for rows in groups.values():
        for row in rows:
            types = row.get("pub_types") or []
            if isinstance(types, str):
                types = [types]
            reasons = sorted(NON_RESEARCH.intersection(identifier(t) for t in types))
            if row.get("source") == "Science" and normalize_title(row.get("title") or "") in {
                    "in science journals", "in other journals"}:
                reasons.append("Science journal digest")
            if is_junk_title(row.get("title")):
                reasons.append("non-article title")
            if row.get("source") in ("arXiv", "bioRxiv") and WITHDRAWN.search(
                    str(row.get("abstract") or "") + "\n" + str(row.get("comment") or "")):
                reasons.append("withdrawn")
            primary, pmid = stable_ids(row)
            decision = decisions.get(primary)
            if decision:
                if (not decision.get("reason") or not decision.get("source_url")
                        or not evidence_title(row.get("title"))
                        or evidence_title(decision.get("title")) != evidence_title(row["title"])
                        or (pmid and decision.get("pmid") and identifier(decision["pmid"]) != pmid)):
                    raise ValueError(f"Unverified or conflicting exclusion for {primary}")
                reasons.append(decision["reason"])
            if reasons:
                blocked.add(paper_key(row))
                if pmid:
                    blocked.add(("pmid", pmid))
                audit["exclusions"].append({"source": row.get("source"), "title": row.get("title"),
                                            "id": primary, "pmid": pmid, "reason": reasons})
    return [[row for row in rows if paper_key(row) not in blocked
             and ("pmid", stable_ids(row)[1]) not in blocked] for rows in groups.values()]


def assemble(groups, start, end, history, audit, decisions=None, prior_titles=None):
    audit.update(input_counts={key: len(rows) for key, rows in groups.items()}, exclusions=[])
    for label, rows in groups.items():
        if len(filter_date_range(rows, start, end)) != len(rows):
            raise ValueError(f"Unknown or out-of-range dates in {label}")
    inputs = screened_groups(groups, decisions or {}, audit)
    papers = merge_groups(inputs, history, audit=audit)
    if prior_titles is not None:
        audit["historical_abstract_rechecks"] = [
            {"key": paper_key(p), "title": p["title"], "date": p["date"]}
            for p in papers if p.get("_abstract_recheck")
        ]
        papers = [p for p in papers if not p.get("_abstract_recheck")]
        audit["same_title_candidates"] = [
            {"key": paper_key(p), "title": p["title"], "prior": prior}
            for p in papers if (prior := prior_titles.get(normalize_title(p["title"])))
            and prior["key"] != paper_key(p) and prior["source"] != p.get("source")
        ]
    if not papers or len({paper_key(p) for p in papers}) != len(papers):
        raise ValueError("Empty corpus or repeated publication identity")
    for paper in papers:
        paper["date"] = paper_date(paper).isoformat()
    counts = dict(Counter(p["source"] for p in papers))
    missing = sum(not substantive(p.get("abstract")) for p in papers)
    audit.update(papers=len(papers), source_counts=counts, missing_abstract_count=missing)
    summary = dict(date=str(end), date_range=[str(start), str(end)], merged_count=len(papers),
                   source_counts_after_merge=counts, input_counts=audit["input_counts"],
                   sources={name: {"count": n} for name, n in counts.items()}, missing_abstract_count=missing)
    return papers, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-date", type=date.fromisoformat, required=True)
    parser.add_argument("--end-date", type=date.fromisoformat, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--inputs", type=Path, nargs="+", help="Pre-fetched JSONL files, highest priority first")
    mode.add_argument("--replay-dir", type=Path, help="Read an existing pipeline directory without network access")
    mode.add_argument("--fetch", action="store_true", help="Fetch and archive sources before merging")
    parser.add_argument("--output-dir", type=Path, help="Defaults to getfiles, or a staging directory for replay")
    parser.add_argument("--source-audit", type=Path)
    parser.add_argument("--decisions", type=Path, help="Quality JSON with verified_date_and_type_exclusions")
    parser.add_argument("--history-weeks", type=int, help="Default: 1 for --inputs, all prior issues for fetch/replay")
    args = parser.parse_args(argv)
    start, end = args.start_date, args.end_date
    if start > end or (args.history_weeks is not None and args.history_weeks < 0):
        parser.error("Invalid date interval or history length")
    run = ROOT / "tmps" / f"pipeline_{end:%Y%m%d}"
    if args.fetch and args.output_dir:
        run = args.output_dir / f"pipeline_{end:%Y%m%d}"
    output = args.output_dir or (ROOT / "tmps" / f"replay_{end:%Y%m%d}" if args.replay_dir else ROOT / "getfiles")
    target = output / f"all_papers_{end}.jsonl"
    report = output / f"source_audit_{end}.json"
    summary_path = output / f"summary_{end}.json"
    if any(p.exists() for p in (target, report, summary_path)):
        raise FileExistsError(f"Existing results in {output}. Use a new --output-dir for a separate run.")
    dates = [str(start), str(end)]
    audit = read_json(args.source_audit) if args.source_audit else {}
    if audit.get("date_range", dates) != dates:
        raise ValueError("Source audit belongs to another interval")
    audit.update(date_range=dates, mode="inputs" if args.inputs else "replay" if args.replay_dir else "fetch")
    decisions = {}
    if args.decisions:
        rules = read_json(args.decisions)
        if rules["date_range"] != dates:
            raise ValueError("Decisions belong to another interval")
        decisions = {canonical_doi(k): v for k, v in rules["verified_date_and_type_exclusions"].items()}
        audit["verified_date_and_type_exclusions"] = decisions
    weeks = args.history_weeks if args.history_weeks is not None or not args.inputs else 1
    audit["history_weeks"] = weeks
    try:
        groups = ({str(path): read_jsonl(path) for path in args.inputs} if args.inputs else
                  collect_sources(start, end, args.replay_dir or run, bool(args.replay_dir), audit))
        prior_titles = None if args.inputs else {}
        history = load_historical_identifiers(ROOT / "getfiles", max_weeks=weeks, before=start,
                                              prior_titles=prior_titles)
        papers, summary = assemble(groups, start, end, history, audit, decisions, prior_titles)
    except Exception as exc:
        audit.update(assembly_status="failed", error=str(exc))
        write_json(output / f"source_audit_{end}.failed.json", audit)
        raise
    audit["assembly_status"] = "complete"
    summary["source_audit"] = str(report)
    write_json(report, audit)
    write_json(summary_path, summary)
    write_jsonl(target, papers)
    print(f"Saved {len(papers)} papers to {target}")


if __name__ == "__main__":
    main()
