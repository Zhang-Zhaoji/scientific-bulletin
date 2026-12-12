"""Journal metadata shared by retrieval, evaluation and database import."""
import re
from collections.abc import Mapping


def _key(value: str) -> str:
    return re.sub(r'[\W_]+', '', value.casefold())


# Complete names and MEDLINE abbreviations. Never split on a colon or period:
# e.g. "Cell reports. Medicine" and "Cell reports" are different journals.
_ALIASES = {
    'Science': ('Science (New York, N.Y.)',),
    'Science Advances': ('Sci Adv',),
    'Cell': (),
    'Cell Reports': ('Cell Rep',),
    'Cell Reports Medicine': ('Cell Rep Med',),
    'Cell Reports Physical Science': ('Cell Rep Phys Sci',),
    'Cell Systems': ('Cell Syst',),
    'Neuron': (),
    'Current Biology': ('Current biology : CB', 'Curr Biol'),
    'Trends in Neurosciences': ('Trends Neurosci',),
    'iScience': (),
    'eLife': (),
    'Brain': ('Brain : a journal of neurology',),
    'Journal of Neuroscience': ('J Neurosci', 'The Journal of neuroscience',
                                'The Journal of neuroscience : the official journal of the Society for Neuroscience'),
    'Journal of Cognitive Neuroscience': ('J Cogn Neurosci',),
    'Journal of Neurophysiology': ('J Neurophysiol',),
    'Journal of Vision': ('J Vis',),
    'PNAS': ('Proc Natl Acad Sci U S A',
             'Proceedings of the National Academy of Sciences of the United States of America'),
    'PLOS Biology': ('PLoS Biol',),
    'PLOS Computational Biology': ('PLoS Comput Biol',),
    'PLOS ONE': (),
}
_CANONICAL = {_key(name): title for title, aliases in _ALIASES.items() for name in (title, *aliases)}
_PLOS_JOURNALS = {'PLOS Biology', 'PLOS Computational Biology', 'PLOS ONE'}


def _text(value) -> str:
    text = str(value or '').strip()
    return '' if text.casefold() in {'n/a', 'na', 'unknown', 'none', 'null'} else text


def _source_label(paper: Mapping) -> str:
    label = _text(paper.get('source')) or _text(paper.get('original_source'))
    return label.split(' + ', 1)[0].strip()


def publication_journal(paper: Mapping) -> str:
    """Prefer the indexed journal to a potentially broader query/source label."""
    name = (_text(paper.get('journal')) or _text(paper.get('journal_abbreviation'))
            or _source_label(paper))
    return _CANONICAL.get(_key(name), name)


def journal_matches(expected: str, paper: Mapping) -> bool:
    """Check actual journal evidence only. A query/source label cannot prove a match."""
    target = _key(_text(expected))
    title = _key(_text(paper.get('journal')))
    abbrev = _key(_text(paper.get('journal_abbreviation')))
    if not target or not (title or abbrev):
        return False
    actual = _CANONICAL.get(title)
    short = _CANONICAL.get(abbrev)
    if actual and short and actual != short:
        return False
    if target == 'plos':
        return (actual or short) in _PLOS_JOURNALS
    if target in _CANONICAL:
        return (actual or short) == _CANONICAL[target]
    # Support journals outside the weekly list, including exact MEDLINE abbreviations.
    return target in (title, abbrev)


def journal_mismatch(paper: Mapping) -> bool:
    """Flag conflicts in legacy checkpoints, leaving unverified sources alone."""
    query = _text(paper.get('query_journal'))
    expected = query or _source_label(paper)
    if not query and _key(expected) not in _CANONICAL and _key(expected) != 'plos':
        return False
    if not (_text(paper.get('journal')) or _text(paper.get('journal_abbreviation'))):
        return False
    return not journal_matches(expected, paper)
