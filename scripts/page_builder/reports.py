from __future__ import annotations

import html
import re
import shutil
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from sql_scripts.build_slim_db import build_slim_db, verify_slim_db

from .articles import render_markdown_with_article_cards
from .core import DEFAULT_TITLE, report_date_from_name, slugify
from .markdown_render import require_markdown
from .page import render_page
from .resources import render_resources_page, update_notice
from .search_index import build_search_index, render_search_page
from .dashboard import render_dashboard_page
from .sources import report_article_url_maps_by_order
from .styles import CSS
from .institution_map import replace_tables, render_geography
from .issue_explorer import explorer_payload, render_issue_explorer


@dataclass(frozen=True)
class ReportLink:
    title: str
    page_name: str
    source_name: str
    cover_src: str | None


def is_special_issue(path: Path) -> bool:
    return path.stem.endswith("_specialissue")


def first_markdown_heading(markdown_text: str) -> str:
    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return ""


def report_asset_dates(report_path: Path) -> list[datetime]:
    report_date = datetime.strptime(report_date_from_name(report_path), "%Y-%m-%d")
    if is_special_issue(report_path):
        return [report_date, report_date - timedelta(days=1)]
    return [report_date - timedelta(days=1), report_date]


def copy_asset(source_path: Path, output_dir: Path, asset_subdir: str) -> str:
    asset_dir = output_dir / "assets" / asset_subdir
    asset_dir.mkdir(parents=True, exist_ok=True)
    target_path = asset_dir / source_path.name
    shutil.copy2(source_path, target_path)
    return f"assets/{asset_subdir}/{html.escape(target_path.name)}"


def localize_chart_html(chart_path: Path) -> None:
    text = chart_path.read_text(encoding="utf-8")
    # Historical charts used absolute file:// scripts, which cannot load on GitHub Pages.
    text = re.sub(r'(?:file:///[^"\s]+/|https://assets\.pyecharts\.org/assets/v\d+/)echarts\.min\.js',
                  '../vendor/echarts.min.js', text)
    text = re.sub(r'(?:file:///[^"\s]+/|https://assets\.pyecharts\.org/assets/v\d+/maps/)world\.js',
                  '../vendor/world.js', text)
    text = text.replace(
        "https://assets.pyecharts.org/assets/v6/echarts.min.js",
        "../vendor/echarts.min.js",
    )
    text = text.replace(
        "https://assets.pyecharts.org/assets/v6/maps/world.js",
        "../vendor/world.js",
    )
    chart_path.write_text(text, encoding="utf-8")


def first_existing(paths: list[Path]) -> Path | None:
    return next((path for path in paths if path.exists()), None)


def assign_covers(reports: list[Path]) -> dict[Path, Path]:
    """Match covers by report date, with a previous-day fallback for legacy issues."""
    assigned = {}
    for report in reports:
        date = datetime.strptime(report_date_from_name(report), '%Y-%m-%d')
        cover_names = [f"{candidate:%Y%m%d}.png" for candidate in (date, date - timedelta(days=1))]
        candidates = [Path("Imgs") / name for name in cover_names]
        if is_special_issue(report):
            candidates.insert(0, Path("Imgs/specialissue") / cover_names[0])
        cover = first_existing(candidates)
        if cover:
            assigned[report] = cover
    return assigned


def render_report_media(report_path: Path, output_dir: Path, include_stats: bool = True) -> str:
    candidate_dates = report_asset_dates(report_path)
    iso_dates = [date.strftime("%Y-%m-%d") for date in candidate_dates]
    stats_dates = [date.strftime("%Y-%m-%d") for date in reversed(candidate_dates)]

    heatmap_path = first_existing([
        Path("Imgs") / "visulize_img" / "globalHeatmap" / f"{date}_heatmap.html"
        for date in iso_dates
    ])
    pie_path = first_existing([
        Path("Imgs") / "visulize_img" / "countryPie" / f"{date}_pie.html"
        for date in iso_dates
    ])
    stats_path = first_existing([
        Path("Imgs") / "visulize_img" / "statistics" / f"{date}_score_histogram.png"
        for date in stats_dates
    ])

    media_parts = []
    chart_frames = []
    if heatmap_path:
        heatmap_src = copy_asset(heatmap_path, output_dir, "charts")
        localize_chart_html(output_dir / heatmap_src)
        chart_frames.append(f'<iframe class="chart-frame" title="Country heatmap" src="{heatmap_src}" loading="lazy"></iframe>')
    if pie_path:
        pie_src = copy_asset(pie_path, output_dir, "charts")
        localize_chart_html(output_dir / pie_src)
        chart_frames.append(f'<iframe class="chart-frame" title="Country publication distribution" src="{pie_src}" loading="lazy"></iframe>')
    if chart_frames:
        media_parts.append(f'<div class="chart-grid">\n{"".join(chart_frames)}\n</div>')
    if stats_path and include_stats:
        stats_src = copy_asset(stats_path, output_dir, "statistics")
        media_parts.append(
            '<figure class="stats-figure">'
            f'<img src="{stats_src}" alt="Score distribution histogram" loading="lazy">'
            '</figure>'
        )

    if not media_parts:
        return ""
    return '<section class="report-media">\n<h2>🌏 环球视野</h2>\n' + "\n".join(media_parts) + "\n</section>\n"


def insert_report_media_after_overview(report_body: str, media_html: str) -> str:
    if not media_html:
        return report_body
    lines = report_body.splitlines()
    for idx, line in enumerate(lines):
        if line.strip() in {"---", "***", "___"}:
            return "\n".join(lines[:idx + 1]) + "\n\n" + media_html + "\n" + "\n".join(lines[idx + 1:])
    return media_html + "\n" + report_body


def render_report_link(title: str, page_name: str, source_name: str, cover_src: str | None) -> str:
    cover_html = ""
    if cover_src:
        cover_html = f'<img class="report-thumb" src="{html.escape(cover_src)}" alt="">'
    return (
        f'<li><a href="{html.escape(page_name)}"><span><strong>{html.escape(title)}</strong>'
        f'<br><span class="meta">{html.escape(source_name)}</span></span>'
        f'{cover_html}</a></li>'
    )


def copy_special_issue_assets(input_dir: Path, output_dir: Path, special_issue_idx: int) -> None:
    source_dir = input_dir / "specialissue" / str(special_issue_idx)
    if not source_dir.exists():
        return
    target_dir = output_dir / "assets" / "specialissue" / str(special_issue_idx)
    target_dir.mkdir(parents=True, exist_ok=True)
    for source_path in source_dir.iterdir():
        if source_path.is_file():
            shutil.copy2(source_path, target_dir / source_path.name)


def rewrite_special_issue_asset_paths(markdown_text: str, special_issue_idx: int) -> str:
    source_prefix = rf"specialissue[\\/]{special_issue_idx}[\\/]"
    target_prefix = f"assets/specialissue/{special_issue_idx}/"
    return re.sub(rf"(?<!assets[\\/]){source_prefix}", target_prefix, markdown_text)


def copy_conf_visualization_assets(markdown_text: str, output_dir: Path) -> None:
    """Copy conference visualization images referenced in the markdown to the output directory."""
    for match in re.finditer(r"conf_visualization[\\/]([^)\s]+\.\w+)", markdown_text):
        rel_path = match.group(1).replace("\\", "/")
        src = Path("Imgs") / "conf_visualization" / rel_path
        if src.is_file():
            target = output_dir / "assets" / "conf_visualization" / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, target)


def rewrite_conf_visualization_paths(markdown_text: str) -> str:
    """Rewrite conf_visualization/ paths to assets/conf_visualization/ for HTML output."""
    return re.sub(
        r"(?:\.\.[\\/]Imgs[\\/]|(?<!assets[\\/]))conf_visualization[\\/]",
        "assets/conf_visualization/",
        markdown_text,
    )


def strip_first_markdown_heading(markdown_text: str) -> str:
    lines = markdown_text.splitlines()
    for idx, line in enumerate(lines):
        if line.strip().startswith("# "):
            return "\n".join(lines[:idx] + lines[idx + 1:]).strip()
    return markdown_text.strip()


def pre_overview_text(markdown_text: str) -> str:
    lines = markdown_text.splitlines()
    overview_idx = next(
        (idx for idx, line in enumerate(lines) if "📊 本周概览" in line),
        None
    )
    if overview_idx is None:
        return markdown_text
    return "\n".join(lines[:overview_idx])


def first_bracket_title(markdown_text: str) -> str:
    intro_text = pre_overview_text(markdown_text)
    match = re.search(r"《([^》]+)》", intro_text)
    if not match:
        match = re.search(r"\*\*((?:(?!\d[\d\.]*\+?\s*分)[^*\n])+?)\*\*", intro_text)
        
    return match.group(1).strip() if match else ""


def generated_report_title(path: Path, markdown_text: str, issue_idx: int) -> str:
    bracket_title = first_bracket_title(markdown_text)
    subtitle = f"{bracket_title} " if bracket_title else ""
    return f"神经科学快讯·第{issue_idx:03d}期 {subtitle}({report_date_from_name(path)})"


def trim_report_body(markdown_text: str) -> str:
    lines = markdown_text.splitlines()

    overview_idx = next(
        (idx for idx, line in enumerate(lines) if "📊 本周概览" in line),
        None
    )
    if overview_idx is not None:
        return "\n".join(lines[overview_idx:]).strip()

    quote_idx = next(
        (idx for idx, line in enumerate(lines) if line.lstrip().startswith(">")),
        None
    )
    if quote_idx is not None:
        return "\n".join(lines[quote_idx:]).strip()

    return markdown_text.strip()


def discover_reports(input_dir: Path) -> list[Path]:
    return sorted(
        (path for path in input_dir.glob("report_*.md") if "_wechat" not in path.stem),
        key=lambda path: path.name,
    )


def write_site_assets(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = output_dir / "assets"
    assets_dir.mkdir(exist_ok=True)
    (assets_dir / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    icon_dir = assets_dir / "icons"
    icon_dir.mkdir(exist_ok=True)
    folder_icon = Path("Imgs") / "web_asset" / "folder.svg"
    if folder_icon.exists():
        shutil.copy2(folder_icon, icon_dir / folder_icon.name)
    for name in ('topic_terms.js', 'brain_topics.js', 'issue_explorer.js', 'issue_explorer.css', 'institution_map.js', 'chart_export.js'):
        shutil.copy2(Path(__file__).with_name(name), assets_dir / name)
    vendor_dir = assets_dir / 'vendor'
    vendor_dir.mkdir(exist_ok=True)
    world = Path('docs/assets/vendor/world.js')
    if not world.exists():
        world = Path('visualize/assets/maps/world.js')
    if world.resolve() != (vendor_dir / 'world.js').resolve():
        shutil.copy2(world, vendor_dir / 'world.js')
    shutil.copy2(Path('visualize/assets/echarts.min.js'), vendor_dir / 'echarts.min.js')


def regular_report_body(report_path: Path, markdown_text: str, issue_idx: int, output_dir: Path, has_explorer: bool = False) -> tuple[str, str]:
    title = generated_report_title(report_path, markdown_text, issue_idx)
    report_body = trim_report_body(markdown_text)
    if has_explorer:
        report_body = replace_tables(report_body)
        media_html = '<!-- ISSUE_EXPLORER -->'
    else:
        media_html = render_report_media(report_path, output_dir)
    report_body = insert_report_media_after_overview(report_body, media_html)
    notice = update_notice(report_date_from_name(report_path))
    if notice:
        report_body = notice + "\n\n" + report_body
    return title, report_body


def special_issue_body(input_dir: Path, output_dir: Path, report_path: Path, markdown_text: str, issue_idx: int) -> tuple[str, str]:
    copy_special_issue_assets(input_dir, output_dir, issue_idx)
    copy_conf_visualization_assets(markdown_text, output_dir)
    heading = first_markdown_heading(markdown_text)
    title = "神经科学快讯·special issue"
    if heading:
        title = f"{title}｜{heading}"
    report_body = strip_first_markdown_heading(markdown_text)
    report_body = rewrite_special_issue_asset_paths(report_body, issue_idx)
    report_body = rewrite_conf_visualization_paths(report_body)
    return title, report_body


def render_report_page(
    input_dir: Path,
    output_dir: Path,
    report_path: Path,
    issue_numbers: dict[Path, int],
    special_issue_numbers: dict[Path, int],
    article_url_maps: dict[Path, dict[str, str]],
    cover_path: Path | None = None,
) -> ReportLink:
    markdown_text = report_path.read_text(encoding="utf-8")
    is_special = is_special_issue(report_path)
    explorer = None if is_special else explorer_payload(input_dir, report_path, markdown_text)

    if is_special:
        title, report_body = special_issue_body(
            input_dir,
            output_dir,
            report_path,
            markdown_text,
            special_issue_numbers[report_path],
        )
        article_urls = {}
    else:
        title, report_body = regular_report_body(report_path, markdown_text, issue_numbers[report_path], output_dir, has_explorer=explorer is not None)
        article_urls = article_url_maps.get(report_path, {})

    cover_src = None
    if cover_path and cover_path.exists():
        cover_dir = "covers/specialissue" if cover_path.parent.name == "specialissue" else "covers"
        cover_src = copy_asset(cover_path, output_dir, cover_dir)
    body = render_markdown_with_article_cards(f"# {title}\n\n{report_body}", article_urls)
    if '✉</sup>' in body or '★</sup>' in body:
        note = (
            '<p class="meta"><strong>✉ 通讯作者</strong> 依据 PMC 全文、bioRxiv 或 OpenAlex 的明确记录。'
            '<strong>★ 影响力标注</strong> 依据 OpenAlex 或 Semantic Scholar 的 h 指数（≥ 25）。'
            '两类姓名均加粗，可同时标注。数据覆盖有限，标注不参与论文评分。</p>'
        )
        body = body.replace("</h1>", "</h1>\n" + note, 1)
    if explorer is not None:
        body = body.replace('<!-- ISSUE_EXPLORER -->', render_issue_explorer(explorer) + render_geography(explorer['geography']), 1)
        body += '\n<script defer src="assets/vendor/echarts.min.js"></script>\n<script defer src="assets/topic_terms.js"></script>\n<script defer src="assets/brain_topics.js"></script>\n<script defer src="assets/issue_explorer.js"></script>\n<script defer src="assets/vendor/world.js"></script>\n<script defer src="assets/institution_map.js"></script>\n<script defer src="assets/chart_export.js"></script>\n'
    page_name = slugify(report_path)
    (output_dir / page_name).write_text(render_page(title, body, cover_src=cover_src), encoding="utf-8")
    return ReportLink(title, page_name, report_path.name, cover_src)


def render_index_page(input_dir: Path, output_dir: Path, report_links: list[ReportLink]) -> None:
    items = "\n".join(
        render_report_link(report_link.title, report_link.page_name, report_link.source_name, report_link.cover_src)
        for report_link in report_links
    )
    if not items:
        items = '<li class="meta">No reports found.</li>'

    index_body = f"""
<h1>{DEFAULT_TITLE}</h1>
<p class="meta">Static archive generated from Markdown reports in <code>{html.escape(str(input_dir))}</code>.</p>
<ul class="report-list">
{items}
</ul>
"""
    (output_dir / "index.html").write_text(render_page(DEFAULT_TITLE, index_body), encoding="utf-8")


def build_site(input_dir: Path, output_dir: Path) -> None:
    require_markdown()

    reports = discover_reports(input_dir)
    regular_reports = [path for path in reports if not is_special_issue(path)]
    special_reports = [path for path in reports if is_special_issue(path)]
    issue_numbers = {path: idx for idx, path in enumerate(regular_reports, 1)}
    special_issue_numbers = {path: idx for idx, path in enumerate(special_reports, 1)}
    article_url_maps = report_article_url_maps_by_order(input_dir, regular_reports)
    cover_assignment = assign_covers(reports)

    write_site_assets(output_dir)
    report_links = [
        render_report_page(input_dir, output_dir, report_path, issue_numbers, special_issue_numbers, article_url_maps, cover_assignment.get(report_path))
        for report_path in reversed(reports)
    ]
    render_index_page(input_dir, output_dir, report_links)
    build_search_index(input_dir, output_dir, regular_reports)
    render_search_page(output_dir)
    render_dashboard_page(output_dir)
    render_resources_page(output_dir)

    # 构建精简数据库（用于 Dashboard 可视化）
    try:
        _src = output_dir.parent / "data" / "literature.db"
        _dst = output_dir / "assets" / "data" / "literature_slim.db"
        if _src.exists():
            _dst.parent.mkdir(parents=True, exist_ok=True)
            build_slim_db(_src, _dst)
            if not verify_slim_db(_src, _dst):
                raise RuntimeError('Full/slim publication affiliation reconciliation failed')
            print(f"[OK] 精简数据库已生成: {_dst.name} ({_dst.stat().st_size/1024/1024:.1f} MB)")
        else:
            print(f"[WARN] 源数据库不存在，跳过精简数据库构建: {_src}")
    except Exception as e:
        raise RuntimeError(f"精简数据库构建失败: {e}") from e
