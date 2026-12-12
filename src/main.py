"""
Neuroscience Bulletin - Main Entry Point (BETA with Integrated Enrichment)

This script coordinates all journal crawlers to fetch recent neuroscience articles
from multiple sources including arXiv, bioRxiv, and Springer Nature journals.
INTEGRATED: Automatic author enrichment + ROR institution name normalization
"""

import argparse
import datetime
import sys
import time
from pathlib import Path
from typing import List, Dict, Optional, Set

# This file remains runnable as a script and importable by older weekly helpers.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from src.weekly_io import write_json, write_jsonl
from src.paper_identity import normalize_title
from src.weekly_collection import (
    History, filter_date_range, has_meaningful_abstract, is_junk_title,
    load_historical_identifiers, merge_groups, paper_date,
)
from crawler_arxiv import fetch_recent_arxiv_papers
from crawler_biorxiv import fetch_recent_biorxiv_papers
from crawler_nature import process_nature_article_infos
from crawler_science import fetch_science_papers
from crawler_cell import fetch_cell_papers
from crawler_jneurophys import fetch_jneurophys_papers
from crawler_jneurosci import fetch_jneurosci_papers
from crawler_jcogn import fetch_jcogn_papers
from crawler_jvis import fetch_jvis_papers
from crawler_pnas import fetch_pnas_papers
from crawler_plos import fetch_plos_papers
from crawler_natcomm import fetch_natcomm_papers
from crawler_brain import fetch_brain_papers
from crawler_sciadv import fetch_sciadv_papers
from crawler_elife import fetch_elife_papers

# Import for enrichment
from enrich_authors import enrich_papers_concurrent, get_database
from supp_func import ROR_Search

# Default configuration
DEFAULT_DAYS = 8 # more than 1 week to ensure not losing one week of data
DEFAULT_OUTPUT_DIR = "getfiles"
DEFAULT_WORKERS = 2
DEFAULT_ROR_THRESHOLD = 90
DEFAULT_FUZZY_THRESHOLD = 90
DEFAULT_HISTORY_WEEKS = 1
OUTPUT_DATE = None


# Nature journal URLs to crawl
NATURE_JOURNALS = [
    'https://www.nature.com/nature/research-articles',
    'https://www.nature.com/nature/reviews-and-analysis',
    'https://www.nature.com/natbiomedeng/research-articles',
    'https://www.nature.com/natbiomedeng/reviews-and-analysis',
    'https://www.nature.com/nmeth/research-articles',
    'https://www.nature.com/nmeth/reviews-and-analysis',
    'https://www.nature.com/neuro/research-articles',
    'https://www.nature.com/neuro/reviews-and-analysis',
    'https://www.nature.com/nathumbehav/research-articles',
    'https://www.nature.com/nathumbehav/reviews-and-analysis',
]


def fetch_all_arxiv_papers(days: int = DEFAULT_DAYS, max_results: int = 99, use_extended: bool = False) -> List[Dict]:
    """Fetch papers from arXiv."""
    from crawler_arxiv import NEUROSCIENCE_CATEGORIES, EXTENDED_CATEGORIES

    categories = EXTENDED_CATEGORIES if use_extended else NEUROSCIENCE_CATEGORIES

    print("\n" + "=" * 80)
    print("Fetching from arXiv...")
    print(f"Categories: {', '.join(categories)}")
    print(f"Date range: last {days} days only (strict)")
    print("=" * 80)

    papers = fetch_recent_arxiv_papers(
        days=days,
        categories=categories,
        max_results_per_category=max_results,
        use_extended=use_extended,
        fallback_if_empty=False
    )

    print(f"Total arXiv papers: {len(papers)}")
    return papers


def fetch_all_biorxiv_papers(days: int = DEFAULT_DAYS, max_results: int = 200) -> List[Dict]:
    """
    Fetch papers from bioRxiv.

    By default, only fetches from neuroscience category using server-side filtering.
    """
    print("\n" + "=" * 80)
    print("Fetching from bioRxiv (neuroscience category)...")
    print("=" * 80)
    # print('We do not do it here, for speed and articles on bioRxiv are of great amount.')
    # return []
    papers = fetch_recent_biorxiv_papers(
        days=days,
        category='neuroscience',
        max_results=max_results
    )

    print(f"Total bioRxiv papers: {len(papers)}")
    return papers


def fetch_all_nature_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from Nature journals.

    Args:
        days: Only fetch articles from last N days
    """
    print("\n" + "=" * 80)
    print(f"Fetching from Nature journals (last {days} days)...")
    print("=" * 80)

    all_papers = []
    for idx, base_url in enumerate(NATURE_JOURNALS):
        print(f"\n[{idx + 1}/{len(NATURE_JOURNALS)}] Processing: {base_url}")
        try:
            papers = process_nature_article_infos(base_url, days_back=days, fetch_abstracts=True)
            all_papers.extend(papers)
            print(f"  -> Found {len(papers)} papers")
        except Exception as e:
            print(f"  -> Error: {e}")

    print(f"\nTotal Nature papers: {len(all_papers)}")
    return all_papers


def fetch_all_science_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from Science journal.

    Uses list pages + Europe PMC enrichment to avoid captcha issues.
    """
    print("\n" + "=" * 80)
    print("Fetching from Science journal...")
    print("=" * 80)

    try:
        papers = fetch_science_papers(enrich=True, delay=0.5, days=days)
        print(f"\nTotal Science papers: {len(papers)}")

        status_counts = {}
        for p in papers:
            status = p.get('enrichment_status', 'unknown')
            status_counts[status] = status_counts.get(status, 0) + 1

        if status_counts:
            print("\nEnrichment breakdown:")
            for status, count in sorted(status_counts.items()):
                print(f"  {status}: {count}")

        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Science papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_jneurosci_papers(days: int = DEFAULT_DAYS, include_journal_club: bool = False) -> List[Dict]:
    """
    Fetch papers from Journal of Neuroscience.

    Uses PubMed API to search for recent articles.
    By default, filters out Journal Club articles (Vol 46, Issue 11, no abstract).

    Args:
        days: Number of days to look back
        include_journal_club: Whether to include Journal Club articles
    """
    print("\n" + "=" * 80)
    print("Fetching from Journal of Neuroscience...")
    if not include_journal_club:
        print("(Journal Club articles will be filtered)")
    print("=" * 80)

    try:
        papers = fetch_jneurosci_papers(days=days, max_results=999, include_journal_club=include_journal_club, fetch_abstracts=True)
        print(f"\nTotal Journal of Neuroscience papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Journal of Neuroscience papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_jneurophys_papers(days: int = DEFAULT_DAYS, use_both_sources: bool = True) -> List[Dict]:
    """
    Fetch papers from Journal of Neurophysiology.

    Uses PubMed API (primary) and Europe PMC (supplementary) for faster updates.
    Automatically deduplicates based on PMID.

    Args:
        days: Number of days to look back
        use_both_sources: Whether to also query Europe PMC for missing articles
    """
    print("\n" + "=" * 80)
    print("Fetching from Journal of Neurophysiology...")
    if use_both_sources:
        print("Using PubMed (primary) + Europe PMC (supplementary)")
    else:
        print("Using PubMed only")
    print("=" * 80)

    try:
        papers = fetch_jneurophys_papers(days=days, max_results=999, use_both_sources=use_both_sources)
        print(f"\nTotal Journal of Neurophysiology papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Journal of Neurophysiology papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_jcogn_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from Journal of Cognitive Neuroscience.

    Uses PubMed API to search for recent articles.
    """
    print("\n" + "=" * 80)
    print("Fetching from Journal of Cognitive Neuroscience...")
    print("=" * 80)

    try:
        papers = fetch_jcogn_papers(days=days, max_results=999, fetch_abstracts=True)
        print(f"\nTotal Journal of Cognitive Neuroscience papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Journal of Cognitive Neuroscience papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_jvis_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from Journal of Vision.

    Uses PubMed API to search for recent articles.
    """
    print("\n" + "=" * 80)
    print("Fetching from Journal of Vision...")
    print("=" * 80)

    try:
        papers = fetch_jvis_papers(days=days, max_results=999, fetch_abstracts=True)
        print(f"\nTotal Journal of Vision papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Journal of Vision papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_pnas_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from PNAS.

    Uses PubMed API to search for recent articles.
    """
    print("\n" + "=" * 80)
    print("Fetching from PNAS...")
    print("=" * 80)

    try:
        papers = fetch_pnas_papers(days=days, max_results=999, fetch_abstracts=True)
        print(f"\nTotal PNAS papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch PNAS papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_plos_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from PLOS journals.

    Uses PubMed API to search for recent articles.
    """
    print("\n" + "=" * 80)
    print("Fetching from PLOS...")
    print("=" * 80)

    try:
        papers = fetch_plos_papers(days=days, max_results=999, fetch_abstracts=True)
        print(f"\nTotal PLOS papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch PLOS papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_natcomm_papers(days: int = DEFAULT_DAYS, enrich: bool = True) -> List[Dict]:
    """
    Fetch papers from Nature Communications.

    Uses subject pages (Biological Sciences, Health Sciences) to filter
    for biology/health-related articles only, avoiding physics/chemistry/materials.
    """
    print("\n" + "=" * 80)
    print("Fetching from Nature Communications...")
    print("Sources: Biological Sciences, Health Sciences")
    print("=" * 80)

    try:
        papers = fetch_natcomm_papers(days=days, max_results=200, enrich=enrich)
        print(f"\nTotal Nature Communications papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Nature Communications papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_brain_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from Brain.

    Uses PubMed API to search for recent articles.
    """
    print("\n" + "=" * 80)
    print("Fetching from Brain...")
    print("=" * 80)

    try:
        papers = fetch_brain_papers(days=days, max_results=999, fetch_abstracts=True)
        print(f"\nTotal Brain papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Brain papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_sciadv_papers(days: int = DEFAULT_DAYS, enrich: bool = True, headless: bool = True) -> List[Dict]:
    """
    Fetch papers from Science Advances.

    Uses TOC page with Selenium to bypass anti-bot protection.
    Note: Science Advances website doesn't have working section filters,
    so we fetch from TOC and filter by date.
    """
    print("\n" + "=" * 80)
    print("Fetching from Science Advances...")
    print("=" * 80)

    try:
        papers = fetch_sciadv_papers(days=days, max_results=100, enrich=enrich, headless=headless)
        print(f"\nTotal Science Advances papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Science Advances papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_elife_papers(days: int = DEFAULT_DAYS) -> List[Dict]:
    """
    Fetch papers from eLife.

    Uses PubMed API to search for recent articles.
    """
    print("\n" + "=" * 80)
    print("Fetching from eLife...")
    print("=" * 80)

    try:
        papers = fetch_elife_papers(days=days, max_results=999, fetch_abstracts=True)
        print(f"\nTotal eLife papers: {len(papers)}")
        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch eLife papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def fetch_all_cell_papers() -> List[Dict]:
    """
    Fetch papers from Cell Press journals.

    Fetches from Neuron, Current Biology, and Trends in Neurosciences.
    Uses list pages + Europe PMC enrichment.
    """
    print("\n" + "=" * 80)
    print("Fetching from Cell Press journals...")
    print("=" * 80)

    journals = ['cell', 'neuron', 'current-biology', 'trends-neurosciences','cell-reports','iscience','cell-systems']

    try:
        papers = fetch_cell_papers(
            journals=journals,
            days=None,
            enrich=True,
            delay=0.5,
            headless=True
        )
        print(f"\nTotal Cell Press papers: {len(papers)}")

        status_counts = {}
        for p in papers:
            status = p.get('enrichment_status', 'unknown')
            status_counts[status] = status_counts.get(status, 0) + 1

        if status_counts:
            print("\nEnrichment breakdown:")
            for status, count in sorted(status_counts.items()):
                print(f"  {status}: {count}")

        return papers
    except Exception as e:
        print(f"[ERROR] Failed to fetch Cell Press papers: {e}")
        import traceback
        traceback.print_exc()
        return []


def merge_papers(
    arxiv_papers: List[Dict], biorxiv_papers: List[Dict],
    nature_papers: List[Dict], science_papers: List[Dict],
    cell_papers: List[Dict], jneurophys_papers: List[Dict],
    jneurosci_papers: List[Dict], jcogn_papers: List[Dict],
    jvis_papers: List[Dict], pnas_papers: List[Dict],
    natcomm_papers: List[Dict], brain_papers: List[Dict],
    sciadv_papers: List[Dict], elife_papers: List[Dict],
    plos_papers: List[Dict],
    historical_dois: Optional[Set[str]] = None,
    historical_pmids: Optional[Set[str]] = None,
    historical_titles: Optional[Set[str]] = None,
    recheck_dois: Optional[Set[str]] = None,
    recheck_pmids: Optional[Set[str]] = None,
    recheck_titles: Optional[Set[str]] = None,
    fuzzy_threshold: int = DEFAULT_FUZZY_THRESHOLD
) -> List[Dict]:
    """Compatibility adapter for existing callers using the original 15 arguments."""
    groups = (arxiv_papers, biorxiv_papers, nature_papers, science_papers, cell_papers,
              jneurophys_papers, jneurosci_papers, jcogn_papers, jvis_papers, pnas_papers,
              natcomm_papers, brain_papers, sciadv_papers, elife_papers, plos_papers)
    history = History(*(keys or set() for keys in (
        historical_dois, historical_pmids, historical_titles, recheck_dois, recheck_pmids, recheck_titles
    )))
    return merge_groups(groups, history, fuzzy_threshold=fuzzy_threshold)


def _save_corpus(papers, output_dir, suffix):
    timestamp = OUTPUT_DATE or datetime.date.today().isoformat()
    path = Path(output_dir) / f"all_papers_{timestamp}{suffix}.jsonl"
    write_jsonl(path, papers)
    print(f"Saved {len(papers)} papers to {path}")
    return str(path)


def save_merged_papers(papers, output_dir=DEFAULT_OUTPUT_DIR):
    return _save_corpus(papers, output_dir, "")


def save_enriched_papers(papers, output_dir=DEFAULT_OUTPUT_DIR):
    return _save_corpus(papers, output_dir, "_enriched")


def source_summary(groups):
    summary = {}
    for name, papers in groups.items():
        dated = [(paper_date(paper), paper["date"]) for paper in papers if paper.get("date")]
        dated = [pair for pair in dated if pair[0] != datetime.date.min]
        summary[name] = {
            "count": len(papers),
            "date_range": {"min": min(dated)[1], "max": max(dated)[1]} if dated else None,
        }
    return summary


def normalize_affiliations_with_ror(enriched_papers: List[Dict], ror_search: ROR_Search) -> List[Dict]:
    """Use ROR local matching to normalize institution names in enriched papers."""
    print("\n" + "=" * 80)
    print("ROR Institution Name Normalization")
    print("=" * 80)

    total_affiliations = 0
    matched_affiliations = 0

    from ror_refine_batch import ror_refine_paper
    for paper in enriched_papers:
        ror_refine_paper(paper, ror_search)
        for author in paper.get('author_details', []):
            total_affiliations += bool(author.get('affiliation'))
            matched_affiliations += bool(author.get('ror_normalized_affiliation'))

    print(f"Total affiliations: {total_affiliations}")
    print(f"Matched with ROR: {matched_affiliations} ({matched_affiliations/max(1, total_affiliations)*100:.1f}%)")

    return enriched_papers


def print_enrichment_statistics(enriched_papers: List[Dict]):
    """Print enrichment statistics."""
    print("\n" + "=" * 80)
    print("ENRICHMENT STATISTICS")
    print("=" * 80)

    total_papers = len(enriched_papers)
    success_count = sum(1 for p in enriched_papers if p.get('author_enrichment_status') == 'enriched')
    senior_count = sum(p.get('senior_author_count', 0) for p in enriched_papers)
    papers_with_senior = sum(1 for p in enriched_papers if p.get('has_senior_researcher'))

    print(f"Total papers:     {total_papers}")
    print(f"Successfully enriched: {success_count} ({success_count/max(1,total_papers)*100:.1f}%)")
    print(f"Papers with seniors:   {papers_with_senior} ({papers_with_senior/max(1,total_papers)*100:.1f}%)")
    print(f"Total senior authors:  {senior_count}")

    db = get_database()
    print("\n" + "=" * 80)
    print("DATABASE STATISTICS")
    print("=" * 80)
    # 从数据库获取作者数量
    cursor = db.conn.execute('SELECT COUNT(*) FROM authors')
    total_authors = cursor.fetchone()[0]
    print(f"Cached authors: {total_authors}")
    
    # 显示缓存命中率
    print("\n" + "=" * 80)
    print("CACHE PERFORMANCE")
    print("=" * 80)
    hits = db.cache_stats.get('hits', 0)
    misses = db.cache_stats.get('misses', 0)
    total = hits + misses
    if total > 0:
        hit_rate = hits / total * 100
        print(f"Cache hits: {hits}")
        print(f"Cache misses: {misses}")
        print(f"Cache hit rate: {hit_rate:.2f}%")
        print(f"API calls saved: {hits} ({hit_rate:.1f}%)")
    else:
        print("No cache queries performed")


# Ordered as in the historical summaries and merge priority.
SOURCES = {
    "arxiv": ("arXiv", fetch_all_arxiv_papers),
    "biorxiv": ("bioRxiv", fetch_all_biorxiv_papers),
    "nature": ("Nature journals", fetch_all_nature_papers),
    "science": ("Science", fetch_all_science_papers),
    "cell": ("Cell Press", fetch_all_cell_papers),
    "jneurophys": ("Journal of Neurophysiology", fetch_all_jneurophys_papers),
    "jneurosci": ("Journal of Neuroscience", fetch_all_jneurosci_papers),
    "jcogn": ("Journal of Cognitive Neuroscience", fetch_all_jcogn_papers),
    "jvis": ("Journal of Vision", fetch_all_jvis_papers),
    "pnas": ("PNAS", fetch_all_pnas_papers),
    "natcomm": ("Nature Communications", fetch_all_natcomm_papers),
    "brain": ("Brain", fetch_all_brain_papers),
    "sciadv": ("Science Advances", fetch_all_sciadv_papers),
    "elife": ("eLife", fetch_all_elife_papers),
    "plos": ("PLOS journals", fetch_all_plos_papers),
}


def collect_sources(args):
    selected = {name for name in SOURCES if getattr(args, f"{name}_only")}
    options = {
        "arxiv": dict(max_results=999 if args.start_date else 99, use_extended=args.use_extended_arxiv),
        "biorxiv": dict(max_results=999 if args.start_date else (500 if selected else 200)),
        "jneurophys": dict(use_both_sources=not args.jneurophys_pubmed_only),
        "jneurosci": dict(include_journal_club=args.include_journal_club),
        "sciadv": dict(headless=args.headless.lower() != "false"),
    }
    groups = {}
    for name, (_, fetch) in SOURCES.items():
        if selected and name not in selected:
            groups[name] = []
            continue
        params = {} if name == "cell" else {"days": args.days}
        papers = fetch(**params, **options.get(name, {}))
        if args.start_date:
            papers = filter_date_range(papers, args.start_date, args.end_date)
        groups[name] = papers
    return groups


def main():
    parser = argparse.ArgumentParser(
        description='Neuroscience Bulletin - Main Entry Point (BETA with Integrated Enrichment)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python src/main.py                                    # Crawl all + auto-enrich (one-step)
  python src/main.py --days 14 --workers 10             # 14 days, 10 concurrent workers
  python src/main.py --arxiv-only --biorxiv-only        # Only preprints
  python src/main.py --no-auto-enrich                   # Crawl only, skip enrichment
  python src/main.py --ror-threshold 85                 # Lower ROR matching threshold
        """
    )

    parser.add_argument('--days', type=int, default=DEFAULT_DAYS,
                        help=f'Number of days to look back (default: {DEFAULT_DAYS})')
    parser.add_argument('--start-date', type=datetime.date.fromisoformat,
                        help='Inclusive publication start date (YYYY-MM-DD)')
    parser.add_argument('--end-date', type=datetime.date.fromisoformat,
                        help='Inclusive publication end date (YYYY-MM-DD)')
    parser.add_argument('--output-dir', default=DEFAULT_OUTPUT_DIR,
                        help=f'Output directory (default: {DEFAULT_OUTPUT_DIR})')
    parser.add_argument('--workers', type=int, default=DEFAULT_WORKERS,
                        help=f'Max concurrent workers for enrichment (default: {DEFAULT_WORKERS})')
    parser.add_argument('--ror-threshold', type=int, default=DEFAULT_ROR_THRESHOLD,
                        help=f'ROR matching score threshold (default: {DEFAULT_ROR_THRESHOLD})')
    parser.add_argument('--no-auto-enrich', action='store_true',
                        help='Skip automatic author enrichment (output raw only)')
    parser.add_argument('--no-merge', action='store_true',
                        help='Save separate files per source, do not merge')
    parser.add_argument('--skip-dedup', action='store_true',
                        help='Skip deduplication when merging')
    parser.add_argument('--no-historical-dedup', action='store_true',
                        help='Skip deduplication against previous issues (default: historical dedup is ON)')
    parser.add_argument('--history-weeks', type=int, default=DEFAULT_HISTORY_WEEKS,
                        help=f'How many previous issues to check for historical dedup (default: {DEFAULT_HISTORY_WEEKS})')
    for name, (label, _) in SOURCES.items():
        parser.add_argument(f"--{name}-only", action="store_true", help=f"Only fetch from {label}")
    parser.add_argument('--include-journal-club', action='store_true',
                        help='Include Journal Club articles in Journal of Neuroscience')
    parser.add_argument('--jneurophys-pubmed-only', action='store_true',
                        help='Only use PubMed for Journal of Neurophysiology (faster, no Europe PMC)')
    parser.add_argument('--use-extended-arxiv', action='store_true',
                        help='Use extended arXiv categories (more categories)')
    parser.add_argument('--headless', default='true',
                        help='Run Selenium in headless mode (true/false, default: true)')

    args = parser.parse_args()
    if bool(args.start_date) != bool(args.end_date):
        parser.error('--start-date and --end-date must be supplied together')
    if args.start_date:
        if args.start_date > args.end_date or args.end_date > datetime.date.today():
            parser.error('Dates must be ordered and cannot be in the future')
        args.days = (datetime.date.today() - args.start_date).days + 1
    global OUTPUT_DATE
    OUTPUT_DATE = (args.end_date or datetime.date.today()).isoformat()

    print("\n" + "=" * 80)
    print("Neuroscience Bulletin - BETA with Integrated Enrichment")
    print("=" * 80)
    print(f"Date range: last {args.days} days")
    if args.start_date:
        print(f"Publication filter (inclusive): {args.start_date} to {args.end_date}")
    print(f"Output directory: {args.output_dir}")
    if not args.no_auto_enrich:
        print(f"Auto-enrichment: ENABLED (workers: {args.workers})")
        print(f"ROR normalization: ENABLED (threshold: {args.ror_threshold})")
    else:
        print(f"Auto-enrichment: DISABLED")
    print()

    try:
        groups = collect_sources(args)
        output = Path(args.output_dir)
        if args.no_merge:
            for name, papers in groups.items():
                if papers:
                    write_jsonl(output / f"{name}_{OUTPUT_DATE}.jsonl", papers)
            print("\n[OK] Done!")
            return

        if args.skip_dedup:
            merged_papers = sorted((row for rows in groups.values() for row in rows),
                                   key=paper_date, reverse=True)
        else:
            history = None if args.no_historical_dedup else load_historical_identifiers(
                output, max_weeks=args.history_weeks, before=args.start_date
            )
            merged_papers = merge_groups(groups.values(), history)
        save_merged_papers(merged_papers, output)
        summary = source_summary(groups)
        write_json(output / f"summary_{OUTPUT_DATE}.json", {"date": OUTPUT_DATE, "sources": summary})
        for name, item in summary.items():
            print(f"{SOURCES[name][0]}: {item['count']} papers")
        print(f"Total merged: {len(merged_papers)} papers")

        if not args.no_auto_enrich and merged_papers:
            start_time = time.monotonic()
            enriched = enrich_papers_concurrent(merged_papers, max_workers=args.workers)
            enriched = normalize_affiliations_with_ror(enriched, ROR_Search(threshold=args.ror_threshold))
            save_enriched_papers(enriched, output)
            print_enrichment_statistics(enriched)
            print(f"Total enrichment time: {time.monotonic() - start_time:.1f}s")

        print("\n[OK] Done!")

    except KeyboardInterrupt:
        print("\n\n[WARN] Interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
