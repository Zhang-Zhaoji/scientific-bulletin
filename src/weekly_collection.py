"""Weekly selection shared by the direct crawler, source assembly and resumable evaluation."""
from __future__ import annotations

from datetime import date, datetime
from itertools import chain
from pathlib import Path
import re
from typing import NamedTuple

try:
    from thefuzz import fuzz
except ImportError:
    from fuzzywuzzy import fuzz

from .journal_identity import journal_mismatch
from .paper_identity import normalize_title, paper_key, select_biorxiv_versions, stable_ids
from .weekly_io import iter_jsonl


class History(NamedTuple):
    dois: set
    pmids: set
    fallback: set
    recheck_dois: set
    recheck_pmids: set
    recheck_fallback: set


def paper_date(paper: dict) -> date:
    """date.min sorts missing or partial dates last and excludes them from weekly ranges."""
    value = re.sub(r'\bSept\b', 'Sep', str(paper.get('date') or '').strip())
    for fmt in ('%Y-%m-%d', '%d %b %Y', '%d %B %Y', '%b %d %Y'):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return date.min


def filter_date_range(papers, start_date, end_date):
    return [row for row in papers if start_date <= paper_date(row) <= end_date]


# Known non-article titles to filter out
JUNK_TITLE_PATTERNS = [
    re.compile(r'^subscription\s+(and|&)\s+copyright\s+information', re.IGNORECASE),
    re.compile(r'^in\s+this\s+issue', re.IGNORECASE),
    re.compile(r'^table\s+of\s+contents', re.IGNORECASE),
]


def is_junk_title(title: str) -> bool:
    """Return True if title is a known non-article entry (TOC, subscription info, etc.)."""
    if not title or not title.strip():
        return True
    t = title.strip()
    for pat in JUNK_TITLE_PATTERNS:
        if pat.search(t):
            return True
    return False


def has_meaningful_abstract(paper: dict) -> bool:
    """Return True if paper has a non-empty, non-placeholder abstract."""
    ab = paper.get('abstract')
    if not ab or not str(ab).strip():
        return False
    ab = str(ab).strip().lower()
    if ab in ('', 'none', 'null', 'n/a', 'not available'):
        return False
    return True


def load_historical_identifiers(
    output_dir="getfiles",
    max_weeks: int | None = 1,
    before: date | None = None,
    *, prior_titles=None,
) -> History:
    """
    Load DOI/version keys, PMIDs and fallback metadata from previous issues.

    Returns 6 sets:
        (seen_dois, seen_pmids, seen_titles,
         recheck_dois, recheck_pmids, recheck_titles)
    The "recheck" sets contain identifiers of papers that LACK an abstract,
    so they should be re-fetched in the current run.
    """
    cutoff = (before or date.today()).isoformat()
    files = sorted(path for path in Path(output_dir).glob("all_papers_????-??-??_enriched_ror_refined.jsonl")
                   if path.name[11:21] < cutoff)
    if max_weeks is not None:
        files = files[-max_weeks:] if max_weeks > 0 else []

    keys = History(*(set() for _ in range(6)))
    seen_dois, seen_pmids, seen_titles, recheck_dois, recheck_pmids, recheck_titles = keys

    print(f"[DEDUP] Loading historical identifiers from {len(files)} previous issue(s)...")

    for path in files:
        for obj in iter_jsonl(path):
            primary, pmid = stable_ids(obj)
            if prior_titles is not None and obj.get("title"):
                prior_titles[normalize_title(obj["title"])] = {
                    "key": paper_key(obj), "date": obj.get("date"), "source": obj.get("source"),
                }
            fallback = "" if primary or pmid else paper_key(obj)[1]
            for key, seen, recheck in (
                (primary, seen_dois, recheck_dois),
                (pmid, seen_pmids, recheck_pmids),
                (fallback, seen_titles, recheck_titles),
            ):
                if key:
                    seen.add(key)
                    if has_meaningful_abstract(obj):
                        recheck.discard(key)
                    else:
                        recheck.add(key)
    return keys


def merge_groups(groups, history=None, *, audit=None, fuzzy_threshold=90):
    """Merge any number of sources in priority order, using identifiers before weak metadata."""
    history = history or History(*(set() for _ in range(6)))
    rechecks = history[3:]
    positions = {}
    weak_titles = {}
    unique_papers = []
    duplicates = historical_duplicates = recheck_kept = 0

    for paper in chain.from_iterable(groups):
        if is_junk_title(paper.get("title")):
            continue
        if journal_mismatch(paper):
            print(f"[EXCLUDED] Journal mismatch: {paper.get('source')} / {paper.get('journal')} "
                  f"(PMID {paper.get('pmid')})")
            continue
        primary, pmid = stable_ids(paper)
        fallback = "" if primary or pmid else paper_key(paper)[1]
        keys = [(i, key) for i, key in enumerate((primary, pmid, fallback)) if key]
        matched = [(i, key) for i, key in keys if key in history[i]]
        if matched and not any(key in rechecks[i] for i, key in matched):
            historical_duplicates += 1
            duplicates += 1
            continue

        candidates = {positions[key] for key in keys if key in positions}
        if candidates:
            if len(candidates) != 1:
                raise ValueError(f"DOI and PMID point to different records: {keys}")
            pos = candidates.pop()
            previous = unique_papers[pos]
            if any(a and b and a != b for a, b in zip(stable_ids(previous), (primary, pmid))):
                raise ValueError(f"Conflicting DOI/PMID: {keys}")
            if primary.startswith(("arxiv:", "biorxiv:")) and previous.get("date") != paper.get("date"):
                raise ValueError(f"Conflicting dates for {primary}")
            for field in ("doi", "pmid", "pub_types", "doi_url", "pubmed_url", "date_evidence"):
                if not previous.get(field) and paper.get(field):
                    previous[field] = paper[field]
            if (not has_meaningful_abstract(previous) and has_meaningful_abstract(paper)
                    and normalize_title(paper["title"]) == normalize_title(previous["title"])):
                previous["abstract"] = paper["abstract"]
                previous["abstract_source"] = paper.get("abstract_source") or paper.get("retrieval_source")
            for key in keys:
                positions[key] = pos
            duplicates += 1
            continue

        if fallback:
            title, scope = fallback.split("\n", 1)
            bucket = weak_titles.setdefault(scope, [])
            if any(fuzz.ratio(title, other) >= fuzzy_threshold for other in bucket):
                print(f"[REVIEW] Similar title without identifiers: {paper.get('title')}")
            bucket.append(title)
        if matched:
            paper = dict(paper, _abstract_recheck=True)
            recheck_kept += 1
        for key in keys:
            positions[key] = len(unique_papers)
        unique_papers.append(paper.copy())

    selected = select_biorxiv_versions(unique_papers)
    if audit is not None:
        audit.update(within_week_duplicates=duplicates - historical_duplicates,
                     historical_duplicates=historical_duplicates, rechecks=recheck_kept,
                     superseded_biorxiv=len(unique_papers) - len(selected))
    print(f"[DEDUP] Removed {duplicates} duplicates ({historical_duplicates} historical), kept {len(selected)}")
    return sorted(selected, key=paper_date, reverse=True)
