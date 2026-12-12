"""Publication identities shared by weekly merging, evaluation and import."""
from __future__ import annotations

import re
from datetime import date


def identifier(value) -> str:
    text = str(value or "").strip().casefold()
    return "" if text in {"none", "null", "n/a", "unknown"} else text


def canonical_doi(value) -> str:
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", identifier(value))


def normalize_title(title: str) -> str:
    return " ".join(re.sub(r"[^\w\s]", "", title.lower().strip()).split())


def preprint_key(paper: dict) -> str:
    """Keep journal DOIs attached to arXiv metadata out of the identity."""
    source = identifier(paper.get("source"))
    arxiv = identifier(paper.get("arxiv_id"))
    if source == "arxiv" or arxiv:
        raw = arxiv or identifier(paper.get("url"))
        raw = re.sub(r"^(?:arxiv:|https?://(?:www\.)?arxiv\.org/(?:abs|pdf)/)", "", raw)
        raw = raw.removesuffix(".pdf").rstrip("/")
        if not raw:
            return ""
        base = "arxiv:" + raw
    elif source == "biorxiv" and canonical_doi(paper.get("doi")):
        base = "biorxiv:" + canonical_doi(paper["doi"])
    else:
        return ""

    suffix = re.search(r"v([1-9]\d*)$", base)
    evidence = paper.get("date_evidence") or {}
    versions = {identifier(v).removeprefix("v") for v in (
        paper.get("version"), evidence.get("version"), suffix[1] if suffix else None
    ) if identifier(v)}
    if len(versions) > 1 or any(not re.fullmatch(r"[1-9]\d*", v) for v in versions):
        raise ValueError(f"Invalid or conflicting versions for {base}: {sorted(versions)}")
    if suffix:
        base = base[:suffix.start()]
    # Do not silently equate undated/unversioned legacy records with v1.
    return base + ("v" + versions.pop() if versions else "@" + identifier(paper.get("date")))


def stable_ids(paper: dict) -> tuple[str, str]:
    version = preprint_key(paper)
    if version:
        return version, ""
    return canonical_doi(paper.get("doi")), identifier(paper.get("pmid"))


def paper_key(paper: dict) -> tuple[str, str]:
    """Use the source record when passed a serialized LLM Paper."""
    data = paper.get("raw_data") or paper
    primary, pmid = stable_ids(data)
    if primary:
        return "publication", primary
    if pmid:
        return "pmid", pmid
    title = normalize_title(data.get("title") or "")
    if not title:
        raise ValueError("No publication ID or usable title")
    return "metadata", "\n".join((title, identifier(data.get("date")),
                                  identifier(data.get("journal") or data.get("source"))))


def select_biorxiv_versions(papers: list[dict]) -> list[dict]:
    """Within an already bounded week, publish the latest verified bioRxiv posting."""
    postings = {}
    for index, paper in enumerate(papers):
        if identifier(paper.get("source")) != "biorxiv":
            continue
        doi = canonical_doi(paper.get("doi"))
        if not doi or not paper.get("version"):
            continue
        evidence = paper.get("date_evidence") or {}
        if (evidence.get("field") != "bioRxiv API record date"
                or evidence.get("value") != paper.get("date")):
            continue
        version = int(paper["version"])
        posted = date.fromisoformat(paper["date"])
        postings.setdefault(doi, []).append((version, posted, index))
    superseded = set()
    for doi, group in postings.items():
        group.sort()
        for (version, posted, index), (next_version, next_date, _) in zip(group, group[1:]):
            if posted > next_date or version == next_version:
                raise ValueError(f"Conflicting bioRxiv version order for {doi}")
            superseded.add(index)
    return [row for index, row in enumerate(papers) if index not in superseded]
