"""Rebuild the display-only ORCID index from archived weekly source records."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from enrich_source_metadata import normalize_orcid


def build_index():
    profiles = {}
    for path in sorted((ROOT / "LLM_Results").glob("LLM_results_*.json")):
        if not re.fullmatch(r"LLM_results_\d{8}(_\d+)?\.json", path.name):
            continue
        for result in json.loads(path.read_text(encoding="utf-8-sig")):
            paper = result["paper"]["raw_data"]
            for author in paper.get("author_details") or []:
                legacy = author.get("legacy_profile") or {}
                oid = normalize_orcid(author.get("orcid"))
                if not oid or oid != normalize_orcid(legacy.get("orcid")):
                    continue
                if legacy.get("source") != "OpenAlex" or legacy.get("name") != author.get("name"):
                    continue
                if (legacy.get("h_index") or 0) >= 25:
                    profiles[oid.split("/")[-1]] = [author["name"], legacy["h_index"], path.name]
    return profiles


if __name__ == "__main__":
    rows = [f'  "{oid}": {json.dumps(record, ensure_ascii=False)}'
            for oid, record in sorted(build_index().items())]
    (ROOT / "src/author_profiles.json").write_text(
        "{\n" + ",\n".join(rows) + "\n}\n", encoding="utf-8")
