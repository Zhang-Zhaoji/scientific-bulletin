"""Render the reviewed recordings offline, separately from the paper corpus."""
import json
import re
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from .page import render_page

DATA = Path(__file__).resolve().parents[2] / "resources"
PLATFORMS = {"www.youtube.com": "YouTube", "archive.org": "Internet Archive",
             "videocast.nih.gov": "NIH VideoCast"}


def link(url):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError(f"Expected HTTPS URL: {url}")
    return escape(url)


def row(talk):
    host = PLATFORMS[urlsplit(talk["watch"]).hostname]
    t = {key: escape(value) for key, value in talk.items()}
    extra = ""
    if talk["url"] != talk["watch"]:
        extra = f'<a href="{link(talk["url"])}">讲座详情 ↗</a>'
    length = ""
    if "duration" in talk:
        match = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", talk["duration"])
        hours, minutes, seconds = (int(v or 0) for v in match.groups())
        length = f" · {(hours + minutes // 60):d}:{minutes % 60:02d}:{seconds:02d}"
    date_note = f'{t["kind"]}日'
    if "published" in t:
        date_note += f' · {t["published"]} 发布'
    return f"""
<li data-format="{t['format']}" data-host="{host}" data-topic="{t['topic']}">
  <div class="when"><time datetime="{t['date']}">{t['date']}</time> {date_note}</div>
  <div class="talk">
    <div class="byline"><b>{t['topic']} · {t['format']}</b> {t['speaker']} · {t['source']}</div>
    <h3><a href="{link(talk['watch'])}">{t['zh']}</a></h3>
    <div class="original" lang="en">{t['title']}</div>
    <p>{t['note']}</p>
    <p class="bio"><a href="{link(talk['profile'])}">讲者介绍 ↗</a>　{t['bio']}</p>
  </div>
  <div class="watch">
    <a class="play" href="{link(talk['watch'])}" aria-label="观看{t['zh']}">▶　观看录像</a>
    <span>{host}{length}</span>{extra}
  </div>
</li>"""


def directory(groups):
    sections = []
    for heading, sources in groups:
        links = "".join(
            f'<dt><a href="{link(url)}">{escape(name)} ↗</a></dt><dd>{escape(note)}</dd>'
            for name, url, note in sources
        )
        sections.append(f'<section><h3>{escape(heading)}</h3><dl>{links}</dl></section>')
    return "".join(sections)


def digest_pages(output_dir):
    from markdown import markdown

    links = []
    for path in sorted((DATA / "digests").glob("*.md"), reverse=True):
        day = date.fromisoformat(path.stem)
        source = path.read_text(encoding="utf8")
        title = source.splitlines()[0].removeprefix("# ")
        name = f"resources_{day}.html"
        body = '<a href="resources.html">← 全部报告录像</a>\n' + markdown(source)
        (output_dir / name).write_text(render_page(title, body), encoding="utf8")
        links.append(f'<a href="{name}">{day}　{escape(title)} →</a>')
    return "".join(f"<p>{entry}</p>" for entry in links)


def render_resources_page(output_dir):
    data = json.loads((DATA / "recordings.json").read_text(encoding="utf-8"))
    groups = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    config = json.loads((DATA / "seeds.json").read_text(encoding="utf8"))
    channels = [(name, "https://www.youtube.com/channel/" + key, config["focus"][key])
                for name, key in config["channels"].items()]
    checked = date.fromisoformat(data["checked"])
    talks = sorted(data["talks"], key=lambda t: t["date"], reverse=True)
    seen = set()
    for talk in talks:
        if (talk["watch"] in seen or date.fromisoformat(talk["date"]) > checked
                or talk["kind"] not in {"报告", "发布"}):
            raise ValueError(f"Duplicate recording or invalid date: {talk['watch']}")
        seen.add(talk["watch"])
    topics = "".join(f"<option>{escape(topic)}</option>" for topic in sorted({t["topic"] for t in talks}))
    style = Path(__file__).with_suffix(".css").read_text(encoding="utf-8")
    script = Path(__file__).with_suffix(".js").read_text(encoding="utf-8")
    body = f"""
<div class="resources">
  <div class="intro">
    <div class="eyebrow">RESOURCES　 /　 {checked} 更新</div>
    <h1>神经科学与生物学报告录像</h1>
    <p>按报告日或视频发布日排序。导读依据主办方介绍和视频说明撰写。</p>
    {digest_pages(output_dir)}
    <a href="#sources">浏览 {len(channels)} 个 YouTube 频道和 {sum(len(entries) for _, entries in groups)} 个机构与专题入口 ↓</a>
  </div>
  <form id="filters" hidden>
    <input type="search" aria-label="搜索录像" placeholder="搜标题、讲者或机构">
    <select aria-label="研究主题"><option value="">全部主题</option>{topics}</select>
    <select aria-label="播放平台"><option value="">全部播放平台</option>
      <option value="other">无需 YouTube</option>
      {''.join(f'<option>{host}</option>' for host in PLATFORMS.values())}
    </select>
    <select aria-label="内容类型"><option value="">全部类型</option>
      {''.join(f'<option>{escape(name)}</option>' for name in sorted({t['format'] for t in talks}))}
    </select>
    <button type="reset">重置</button>
  </form>
  <div class="count" role="status">共 {len(talks)} 场</div>
  <ul class="recordings">{''.join(map(row, talks))}</ul>
  <h2 id="sources">来源目录</h2>
  <p>从这些入口继续找报告。部分目录需手动浏览，主办方网站也可能使用 YouTube 播放器。</p>
  <div class="directory">{directory(groups)}</div>
  <details open><summary>YouTube 频道 · {len(channels)}</summary>
    <div class="directory">{directory([("神经科学与生命科学", channels[:10]), ("技术与交叉研究", channels[10:20]), ("研究机构与学术社群", channels[20:])])}</div>
  </details>
  <a href="#top">返回顶部 ↑</a>
</div>
<script>{script}</script>
"""
    page = render_page("Resources · 报告录像", body)
    page = page.replace("</head>", f"<style>{style}</style>\n</head>", 1)
    (output_dir / "resources.html").write_text(page, encoding="utf-8")
