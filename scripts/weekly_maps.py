"""Stage weekly charts, or check staged/published charts without writing files."""
import argparse
from datetime import date
import html
import json
from pathlib import Path
import re
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'visualize')]
from global_heatmap import COUNTRY_ALIASES, WorldHeatmap, geography_summary
from scripts.generate_score_histograms import render_histogram, score_distribution
from src.weekly_io import read_json, write_json, write_jsonl

EXCLUDED = '域外局限'
ASSETS = Path('Imgs/visulize_img')
LABELS = {'Faroe Islands': '法罗群岛', 'Hong Kong': '中国香港', 'Kosovo': '科索沃',
          'Macao': '中国澳门', 'Monaco': '摩纳哥', 'Taiwan': '中国台湾'}


def check_report(markdown, metadata, bins):
    counts, total = metadata['counts'], metadata['total']
    text = markdown.replace(',', '')
    coverage = re.search(r'地区计次合计\*\*[:：]\s*(\d+)\s*次[；;]\s*取得地区信息\s*(\d+)/(\d+)\s*篇', text)
    if not coverage or tuple(map(int, coverage.groups())) != (sum(counts.values()), metadata['located'], total):
        raise ValueError('Markdown geography coverage differs from the evaluated papers')
    regions = text.partition('### 🌍 国家/地区分布')[2].partition('\n###')[0]
    table = [(COUNTRY_ALIASES.get(name, name), int(n)) for name, n in
             re.findall(r'(?m)^\|\s*\d+\s*\|\s*([^|\n]+?)\s*\|\s*(\d+)\s*\|$', regions)]
    if (len(dict(table)) != len(table) or [n for _, n in table] != sorted(counts.values(), reverse=True)[:10]
            or any(counts.get(name) != n for name, n in table)):
        raise ValueError('Markdown top regions differ from map data')
    scores = text.partition('### 📊 评分分布')[2].partition('\n##')[0]
    reported = [(key, int(n)) for key, n in re.findall(r'(?m)^\|\s*(\d+-\d+)\s*\|\s*(\d+)\s*\|$', scores)]
    score_total = re.search(r'总计\*\*[:：]\s*(\d+)\s*篇评分文章', scores)
    if reported != bins or not score_total or int(score_total[1]) != total or sum(dict(bins).values()) != total:
        raise ValueError('Markdown score distribution differs from the chart cohort')


def check_chart(path, counts, metadata, note=''):
    text = path.read_text(encoding='utf-8')
    refs = re.findall(r'<script[^>]+src="([^"]+)"', text)
    coverage = f"{metadata['date']} · 取得地区信息 {metadata['located']}/{metadata['total']} 篇"
    if not refs or not all((path.parent / ref).is_file() for ref in refs):
        raise ValueError(f'Missing local scripts in {path}')
    option = re.search(r'var option_\w+\s*=\s*', text)
    if not option or coverage not in text or html.escape(note) not in text:
        raise ValueError(f'Missing chart data, coverage or unmapped regions in {path}')
    series = json.JSONDecoder().raw_decode(text[option.end():])[0]['series'][0]['data']
    if len(series) != len(counts) or {row['name']: row['value'] for row in series} != counts:
        raise ValueError(f'Incorrect chart series in {path}')


def weekly_maps(day: date, run_dir: Path, *, validate_only=False, root=ROOT):
    stamp, iso = day.strftime('%Y%m%d'), day.isoformat()
    source = root / 'LLM_Results' / f'LLM_results_{stamp}.json'
    results = read_json(source)
    if not results or not isinstance(results, list):
        raise ValueError('Weekly evaluations must be a nonempty list')
    cohort = [r['paper']['raw_data'] for r in results if r['domain'] != EXCLUDED]
    metadata = dict(geography_summary(cohort), excluded_domain=EXCLUDED, full_corpus=len(results),
                    cohort_records=len(cohort), date=iso)
    counts, bins = metadata['counts'], score_distribution(results)
    report = root / 'LLM_Results' / f'report_{stamp}.md'
    check_report(report.read_text(encoding='utf-8-sig'), metadata, bins)
    unmapped = {name: counts[name] for name in metadata['unmapped_countries']}
    note = ' · '.join(f'{LABELS.get(name, name)} {n}' for name, n in unmapped.items())
    if note:
        note = '底图缺少独立图形的地区及论文数 · ' + note

    assets = run_dir / 'staged' / ASSETS
    if validate_only and not any(assets.glob(f'*/{iso}_*')):
        assets = root / ASSETS
    heatmap = assets / 'globalHeatmap' / f'{iso}_heatmap.html'
    histogram = assets / 'statistics' / f'{iso}_score_histogram.png'
    if not validate_only:
        write_jsonl(run_dir / 'geography_cohort.jsonl', cohort)
        chart = WorldHeatmap(None, output_dir=assets)
        chart.skip_screenshots = True
        chart.metadata = dict(metadata, source=source.name)
        chart.render_heatmap(list(counts.items()), iso, note=note)
        chart.render_pie_chart(list(counts.items()), output_date=iso)
        render_histogram(bins, histogram)

    stored = read_json(heatmap.with_suffix('.data.json'))
    if any(stored.get(key) != value for key, value in metadata.items()):
        raise ValueError('Map metadata differs from the evaluated papers')
    check_chart(heatmap, counts, metadata, note)
    ranking = sorted(stored['counts'].items(), key=lambda pair: -pair[1])
    pie = dict(ranking[:10])
    if len(ranking) > 10:
        pie['其他'] = sum(n for _, n in ranking[10:])
    check_chart(assets / 'countryPie' / f'{iso}_pie.html', pie, metadata)
    with Image.open(histogram, formats=['PNG']) as image:
        image.verify()
    audit = dict(stored, score_bins=dict(bins), markdown_tables_verified=True,
                 map_and_pie_series_verified=True, unmapped_counts=unmapped)
    if not validate_only:
        write_json(run_dir / 'geography_validation.json', stored)
        write_json(run_dir / f'map_validation_{stamp}.json', audit)
    return audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--date', required=True, type=date.fromisoformat, metavar='YYYY-MM-DD')
    parser.add_argument('--run-dir', required=True, type=Path)
    parser.add_argument('--validate-only', action='store_true',
                        help='Check staged files if present, otherwise published files. Write nothing.')
    args = parser.parse_args()
    audit = weekly_maps(args.date, args.run_dir, validate_only=args.validate_only)
    print(f"{args.date} · {audit['full_corpus']} evaluated · {audit['total']} scored · "
          f"{audit['located']} located · {sum(audit['counts'].values())} region incidences")


if __name__ == '__main__':
    main()
