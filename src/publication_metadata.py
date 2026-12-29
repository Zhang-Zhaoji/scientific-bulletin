from functools import lru_cache
import json
from pathlib import Path
import re
import unicodedata


def key(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text).casefold() if c.isalnum())


def unique(values):
    seen = set()
    result = []
    for value in values:
        label = ' '.join((value or '').split()).strip(' ;；')
        token = re.sub(r'\s*([,;])\s*', r'\1', label.casefold().rstrip('.。'))
        if token and token not in seen:
            seen.add(token)
            result.append(label)
    return result


@lru_cache(maxsize=1)
def supplements():
    return json.loads(Path(__file__).with_name('publication_roles.json').read_text(encoding='utf8'))


def supplement(paper):
    row = supplements().get((paper.get('doi') or '').lower())
    if row and key(row['title']) == key(paper.get('title') or '') and (
        [key(n) for n in row['authors']] == [key(n) for n in paper.get('authors') or []]
    ):
        return row
    return {}


def corresponding(paper, names):
    contact = paper.get('author_corresponding')
    if contact and not paper.get('source_author_list_warning'):
        linked = [d['name'] for d in paper.get('author_details') or []
                  if d.get('source') == 'bioRxiv corresponding author metadata' and not d.get('author_list_status')]
        candidates = [n for n in names if n in linked or key(n) == key(contact)]
        if len(candidates) == 1:
            return {candidates[0]: 'bioRxiv'}
    row = supplement(paper)
    return {names[i]: 'OpenAlex' for i in row.get('positions', []) if names.count(names[i]) == 1}


def location_lines(paper):
    extra = supplement(paper)
    details = paper.get('author_details') or []
    institutions = {}
    countries = list(paper.get('countries') or [])
    for detail in details:
        regions = detail.get('ror_country') or []
        if not paper.get('countries'):
            countries.extend([regions] if isinstance(regions, str) else regions)
        for resolution in detail.get('affiliation_resolution') or []:
            for row in resolution.get('institutions') or []:
                label = row['name']
                if row.get('ambiguous_display_name_resolved') and row.get('country'):
                    label += ' (' + row['country'] + ')'
                institutions.setdefault(row.get('ror_id') or label, label)
    labels = unique(institutions.values()) or unique(extra.get('units', []))
    if not labels:
        labels = unique(part for address in paper.get('affiliations') or []
                        for part in re.split('[;；]', address or ''))
    regions = unique(countries) or extra.get('countries', [])
    lines = []
    if labels:
        lines.append('**单位**: ' + '；'.join(labels[:3]) + (' 等' if len(labels) > 3 else ''))
    lines.append('**国家/地区**: ' + ('、'.join(regions) or '暂未定位'))
    if extra and not countries:
        lines[-1] += '（OpenAlex 补充，未计入原统计）'
    return '\n\n'.join(lines)
