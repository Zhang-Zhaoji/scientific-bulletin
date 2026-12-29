"""Resolve publication-specific author annotations against an exact local byline."""
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import re
import unicodedata


def compact(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', value or '').casefold() if c.isalnum())


def paper_id(paper):
    doi = (paper.get('doi') or '').lower().strip().removeprefix('https://doi.org/')
    if doi.startswith('10.'):
        return 'DOI:' + doi
    url = paper.get('url') or ''
    match = re.search(r'arxiv.org/abs/([\d.]+)', url)
    if match:
        return 'ARXIV:' + match[1]
    match = re.search(r'nature.com/articles/([\w-]+)', url)
    if match:
        return 'DOI:10.1038/' + match[1].lower()
    if paper.get('pmid'):
        return 'PMID:' + str(paper['pmid'])


def signature(paper):
    record = [paper_id(paper), paper.get('version'), paper.get('title'), paper.get('authors')]
    return hashlib.sha256(json.dumps(record, ensure_ascii=False).encode()).hexdigest()


@lru_cache(maxsize=1)
def annotations():
    return json.loads(Path(__file__).with_name('author_annotations.json').read_text(encoding='utf8'))


def evidence(paper, names):
    row = annotations().get(signature(paper), {})
    if names != paper.get('authors'):
        return {}, {}, {}
    contacts = {names[i]: 'PMC JATS' for i in row.get('contacts', [])}
    contacts.update({names[i]: 'OpenAlex' for i in row.get('oa_contacts', [])})
    oa_metrics = {names[i]: h for i,h,_ in row.get('oa_metrics', [])}
    metrics = {names[i]: h for i, h, aid in row.get('metrics', [])}
    return contacts, metrics, oa_metrics
