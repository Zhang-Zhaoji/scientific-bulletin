"""Rank a collection locally and prepare a Chinese digest from verified editorial records."""
import argparse
import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

if __package__:
    from .page_builder.resource_topics import grouped
else:
    from page_builder.resource_topics import grouped

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "resources"
RULES = [
    ("多中心数据整合", r"harmoni[sz]ation|batch effects"),
    ("神经网络模型", r"neuro.ai|recurrent neural networks|representational geometry"),
    ("聚焦超声", r"transcranial (focused )?ultrasound|\btfus\b"),
    ("经颅磁刺激", r"\br?tms\b|transcranial magnetic"),
    ("经颅电刺激", r"\btdcs\b|transcranial electric"),
    ("神经调控", r"brain stimulation|neuromodulat"),
    ("多回波 fMRI", r"multi[ -]?echo|\btedana\b"),
    ("大语言模型与科研", r"\bllms?\b|large language models"),
    ("脑图谱与细胞类型", r"basal ganglia|cell atlas|brain atlas|cell types of the brain"),
    ("睡眠与环路", r"\bsleep\b|circadian"),
    ("显微成像", r"\bmicroscop(?:y|es?)\b|fluorescence imaging|single.molecule imaging|super.resolution"),
    ("内感受与情绪", r"interoception|insula\b"),
    ("数据方法", r"neurodata|neurophysiology data|\bdandi\b|\bnwb\b"),
    ("脑成像与分析", r"neuroimag|brain stimulation|\bfmri\b|tractograph|brain mapping"),
    ("脑连接与解剖", r"connectivity|thalamus|neuroanatomy|callosal|spatially.embedded brain"),
    ("神经发育", r"brain development|neurodevelopment|interneuron"),
    ("神经系统疾病", r"multiple sclerosis|alzheimer|parkinson|epilep|myelin"),
    ("认知与计算", r"mindfulness|cogniti|consciousness|sentience|neuro.ai|computational neuroscience"),
    ("视觉科学", r"retina|vision research"),
    ("神经科学", r"\bneurons?\b|neuronal|synap|\bbrain\b|neurosci|neuroanatom|neural circuit"),
    ("脑成像与分析", r"\bohbm\b"),
    ("微生物学", r"microb|micro.organism|microorganism|mgnify|metagenom"),
    ("免疫学", r"immun|fibroti|fibrosis"),
    ("生物物理", r"energy balance|contraintes énergétiques|bioenergetic|biophysic|metaboli|protein folding|single.molecule|kleiber"),
    ("细胞与分子生物学", r"\brna\b|\bdna\b|genom|biolog|bioinformatics|prion|drosophila|fruit flies"),
]
BIO = {"微生物学", "免疫学", "生物物理", "细胞与分子生物学"}
METHODS = {"显微成像", "数据方法"}
EXCLUDE = r"internship|welcome event|trailer|teaser|meet the .*facility|call for applications|fundraising"
FORMATS = [("工作坊", r"workshop|hands.on|tutorial|mgnify"), ("课程", r"educational course|course|lecture series"),
           ("访谈", r"conversation with|interview|podcast|today on the show|today.s guest")]


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def seconds(duration):
    return sum(int(n) * {"H": 3600, "M": 60, "S": 1}[unit]
               for n, unit in re.findall(r"(\d+)([HMS])", duration))


def score(raw, end, reviewed=None):
    """Suitability for this digest. No citation, popularity or speaker prestige metrics."""
    info = reviewed or raw
    title = raw["title"]
    desc = raw.get("description", "")
    text = title + "\n" + re.split(r"\n(?:About the MRC|--|Problem with this video)", desc)[0][:1200]
    speaker = info.get("speaker", "")
    if not speaker:
        names = re.findall(r"(?im)^speaker:[ \t]*(.+?)(?=Part \d+|\r?$)", desc)
        speaker = "、".join(" ".join(name.split()) for name in names if name.strip())
    topic = info.get("topic") or next(
        (name for field in (title, text) for name, rx in RULES
         if re.search(rx, field, re.I) and
         (name != "大语言模型与科研" or re.search(r"neuro|ohbm|brain|biolog|genom", text, re.I))), "待判定")
    form = info.get("format") or next((name for name, rx in FORMATS if re.search(rx, text, re.I)), "研究报告")
    if not reviewed and "Collège de France" == raw["source"]:
        form = "课程"
    reason = ""
    if re.search(EXCLUDE, title, re.I):
        reason = "活动宣传"
    elif raw.get("duration") and seconds(raw["duration"]) < 300:
        reason = "不足五分钟"
    elif topic == "待判定" and not reviewed:
        reason = "缺少神经科学或生命科学主题证据"
    age = (end - date.fromisoformat(raw["date"])).days
    parts = {
        "主题相关": 0 if topic == "待判定" else 26 if topic in BIO else 32 if topic in METHODS else 35,
        "内容类型": {"工作坊": 15, "研究报告": 15, "课程": 13, "访谈": 9}.get(form, 5),
        "主题资料": 20 if info.get("note") or len(text) >= 550 else 12 if len(text) >= 180 else 5,
        "讲者资料": 20 if speaker and info.get("profile") and info.get("bio") else 10 if speaker else 0,
        "近期性": 10 if age < 7 else 7 if age < 15 else 4 if age < 31 else 1,
    }
    if reason:
        parts = {"初筛未通过": 0}
    points = sum(parts.values())
    return dict(watch=raw["watch"], title=title, source=raw["source"], date=raw["date"], topic=topic,
                format=form, speaker=speaker, score=points, breakdown=parts, excluded=reason,
                priority="优先" if points >= 80 else "备选" if points >= 60 else "暂缓",
                reviewed=bool(reviewed and all(info.get(k) for k in ("bio", "profile", "speaker", "zh", "note", "format"))))


def is_backfill(talk, end):
    # Fetch windows may overlap; keep the calendar week independent of lookback.
    stamp = talk.get("published") or talk["date"]
    return date.fromisoformat(stamp) < end - timedelta(days=6)


def article(talks, end, headline, lead, previous, cumulative):
    backfills = sum(is_backfill(t, end) for t in talks)
    since = f"自 {previous} 以来" if previous else "本期"
    recent = [t for t in talks if not is_backfill(t, end)]
    kind = "本周上线" if all(t.get("published") or t["kind"] == "发布" for t in recent) else "本周发布或举行"
    overview = (f"{since}新增 {len(talks)} 条录像，其中{kind} {len(recent)} 条，"
                f"往期补录 {backfills} 条。资料库累计 {cumulative} 条。")
    lines = [f"# {headline}", "", f"神经科学快讯 · Resources　{end}", "", overview, ""]
    if lead:
        lines += [lead, ""]
    sections = list(grouped(talks))
    if not sections:
        return "\n".join(lines)
    for name, items in sections:
        lines += [f"## {name}（{len(items)} 场）", ""]
        for t in items:
            when = f"{t['date']} {t['kind']}"
            if is_backfill(t, end):
                when = "往期补录 · " + when
            if t.get("published") and t["published"] != t["date"]:
                when += f" · {t['published']} 发布"
            if t.get("duration"):
                length = seconds(t["duration"])
                when += f" · {length // 60} 分 {length % 60:02} 秒"
            if t.get("series"):
                when += " · " + t["series"] + " " + t.get("part", "")
            speaker = t["speaker"] if t["profile"] == t["watch"] else f"[{t['speaker']}]({t['profile']})"
            lines += [f"### {t['zh']}", "", f"{t['topic']} · {t['format']} · {when}", "",
                      t["note"], "", f"**讲者**　{speaker}　{t['bio']}", ""]
            links = f"[观看录像]({t['watch']}) · {t['source']}"
            if t["url"] not in (t["profile"], t["watch"]):
                links += f" · [主办方介绍]({t['url']})"
            lines += [links, ""]
    lines += ["导读依据主办方介绍和视频说明整理。新增按首次入库日统计，补录优先按录像发布日期判断，缺少发布日期时使用报告日。", ""]
    return "\n".join(lines)


def prepare(run, headline="本周录像更新", lead="", catalog=DATA):
    audit = load(run / "audit.json")
    start, end = (date.fromisoformat(audit[k]) for k in ("start", "end"))
    library = load(catalog / "recordings.json")["talks"]
    records = {v["watch"]: v for v in library}
    if len(records) != len(library):
        raise ValueError("Duplicate recording in catalog")
    if any(not t.get("added") for t in library):
        raise ValueError("Missing first catalogue date (added)")
    raw = {}
    for t in load(run / "candidates.json"):
        if start <= date.fromisoformat(t["date"]) <= end:
            raw.setdefault(t["watch"], t)
    ranked = [score(t, end, records.get(key)) for key, t in raw.items()]
    ranked.sort(key=lambda t: (t["score"], t["date"]), reverse=True)
    seen = set()
    previous_days = []
    for previous in (catalog / "digests").glob("*.md"):
        if previous.stem < end.isoformat():
            previous_days.append(date.fromisoformat(previous.stem))
            seen.update(re.findall(r"\[观看录像\]\((https://[^)]+)\)", previous.read_text(encoding="utf8")))
    # A historical recording may be added without appearing in this week's feed.
    # An existing recording can reappear in a feed without being a new addition.
    previous_day = max(previous_days, default=None)
    cutoff = previous_day or start - timedelta(days=1)
    available = [t for t in library if date.fromisoformat(t["added"]) <= end]
    chosen = [t for t in available if date.fromisoformat(t["added"]) > cutoff and t["watch"] not in seen]
    if any(not all(t.get(k) for k in ("speaker", "bio", "profile", "note", "format", "zh", "topic")) for t in chosen):
        raise ValueError("Verify each new catalogue entry before writing the update")
    pending = [r for r in ranked if r["watch"] not in records and not r["excluded"] and r["watch"] not in seen]
    save(run / "ranked.json", ranked)
    save(run / "review.json", [dict(r, evidence=raw[r["watch"]]) for r in pending])
    stats = dict(start=str(start), end=str(end), total=len(ranked),
                 previous_update=previous_day.isoformat() if previous_day else None,
                 catalog_total=len(available), added=len(chosen),
                 backfilled=sum(is_backfill(t, end) for t in chosen),
                 excluded=sum(bool(r["excluded"]) for r in ranked),
                 topics=dict(Counter(r["topic"] for r in ranked if not r["excluded"])),
                 previously_featured=sum(r["watch"] in seen for r in ranked),
                 sections={name: len(items) for name, items in grouped(chosen)},
                 review_queue=len(pending), selected=[r["watch"] for r in chosen])
    save(run / "summary.json", stats)
    draft = article(chosen, end, headline, lead, previous_day, len(available))
    (run / "digest.md").write_text(draft, encoding="utf8")
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--fetch", action="store_true", help="Collect into a new directory before ranking")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--end", type=date.fromisoformat, default=date.today())
    parser.add_argument("--headline", default="本周录像更新")
    parser.add_argument("--lead", default="")
    args = parser.parse_args()
    if args.days <= 0 or args.end > date.today():
        parser.error("Use positive days and an end date no later than today")
    if args.fetch:
        if __package__:
            from .collect_resources import fetch
        else:
            from collect_resources import fetch
        fetch(args.end - timedelta(days=args.days - 1), args.end, args.run_dir)
    print(json.dumps(prepare(args.run_dir, args.headline, args.lead), ensure_ascii=False))


if __name__ == "__main__":
    main()
