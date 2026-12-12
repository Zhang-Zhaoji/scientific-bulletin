"""Validate weekly model checkpoints against the inputs actually evaluated."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

from .journal_identity import publication_journal
from .paper_identity import paper_key, stable_ids
from .weekly_io import read_json


def evaluation_revision() -> str:
    # Fingerprint the scoring rules, prompts and orchestration once per run.
    folder = Path(__file__).resolve().parents[1] / "LLM_eval"
    digest = hashlib.sha256()
    for name in ("StructuredPrompt.py", "call_API.py", "util.py"):
        digest.update((folder / name).read_text(encoding="utf-8").encode("utf-8"))
    return digest.hexdigest()


def evaluation_signature(paper: dict, model: str, revision: str, provider="DeepSeek") -> str:
    raw = paper.get("raw_data") or paper
    fields = {name: raw.get(name) for name in (
        "date", "authors", "abstract", "senior_authors", "type", "pub_types",
        "pubtype", "publication_types",
    )}
    fields.update(
        title=" ".join(raw["title"].split()), journal=publication_journal(raw) or "NA",
        ids=stable_ids(raw), model=model, provider=provider.casefold(), revision=revision,
    )
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def reusable(row: dict, expected: dict, model: str, revision: str) -> bool:
    """Never silently assign new metadata to a result from an older prompt."""
    paper = row["paper"]
    return _matches(row, expected.get(paper_key(paper)), model, revision)


def _matches(row, signature, model, revision):
    if not signature or row.get("model_used") != model or row.get("evaluation_signature") != signature:
        return False
    paper = row["paper"]
    raw = paper.get("raw_data") or {}
    return (bool(raw) and evaluation_signature(raw, model, revision) == signature
            and paper.get("title") == raw.get("title")
            and paper.get("date") == raw.get("date")
            and paper.get("authors", []) == raw.get("authors", [])
            and paper.get("abstract", "") == raw.get("abstract", "")
            and paper.get("journal") == (publication_journal(raw) or "NA"))


def load_evaluations(paths, expected, model, revision, excluded=(), *, strict=False):
    """Prefer later valid checkpoints. Require fresh output to match its exact batch."""
    evaluated, skipped = {}, Counter()
    for path in paths:
        try:
            rows = read_json(path)
        except json.JSONDecodeError:
            if strict:
                raise
            print(f"Ignoring incomplete JSON checkpoint: {path}", flush=True)
            skipped["incomplete_files"] += 1
            continue
        seen = set()
        for row in rows:
            key = paper_key(row["paper"])
            if key in excluded or key not in expected:
                if strict:
                    raise ValueError(f"Evaluation returned an unexpected paper: {key}")
                skipped["outside_corpus"] += 1
                continue
            if not _matches(row, expected[key], model, revision):
                if strict:
                    raise ValueError(f"Stale evaluation from {path}: {key}")
                skipped["stale_or_unsigned"] += 1
                continue
            if key in seen:
                raise ValueError(f"Duplicate evaluation in {path}: {key}")
            seen.add(key)
            evaluated[key] = row
    return evaluated, dict(skipped)
