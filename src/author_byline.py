"""Shared Markdown bylines for weekly reports and historical refreshes."""
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import re

if __package__:
    from .role_evidence import evidence
    from .publication_metadata import corresponding
else:
    from role_evidence import evidence
    from publication_metadata import corresponding


@lru_cache(maxsize=1)
def profiles():
    return json.loads(Path(__file__).with_name("author_profiles.json").read_text(encoding="utf-8"))


def author_line(paper, fallback=()):
    details = paper.get("author_details") or []
    authors = paper.get("authors") or fallback or [d["name"] for d in details if d.get("name")]
    names = [" ".join(name.split()) for name in authors if name and name.strip()]
    name_counts = Counter(names)
    detail_counts = Counter(d.get("name") for d in details)
    ids = [re.sub(r"^https?://orcid\.org/", "", d.get("orcid") or "").upper() for d in details]
    id_counts = Counter(ids)
    highlighted = {}
    for detail, oid in zip(details, ids):
        name = detail.get("name")
        if not oid or id_counts[oid] != 1 or detail_counts[name] != 1 or name_counts[name] != 1:
            continue
        record = profiles().get(oid)
        if record and record[0] == name and record[1] >= 25:
            highlighted[name] = record[1]
    contacts = corresponding(paper, names)

    verified, metrics, oa_metrics = evidence(paper, names)
    contacts.update(verified)

    def render(name):
        titles = []
        marks = ''
        if name in contacts:
            titles.append(f'通讯作者 · {contacts[name]}')
            marks += f'<sup title="通讯作者 · {contacts[name]}">✉</sup>'
        if name in highlighted or name in metrics or name in oa_metrics:
            if name in oa_metrics:
                titles.append(f'OpenAlex 作者档案 h 指数 {oa_metrics[name]}')
            elif name in highlighted:
                titles.append(f'ORCID 匹配 · OpenAlex 历史 h 指数 {highlighted[name]}')
            if name in metrics:
                titles.append(f'Semantic Scholar h 指数 {metrics[name]}')
            marks += '<sup title="影响力标注 · h 指数 ≥ 25">★</sup>'
        if not titles:
            return name
        return f'<strong title="{" / ".join(titles)}">{name}</strong>{marks}'

    return "**作者**: " + (", ".join(map(render, names)) or "来源未提供署名")
