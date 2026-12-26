"""Rank a collection locally and prepare a Chinese digest from verified editorial records."""
import argparse
import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "resources"
RULES = [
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
        match = re.search(r"(?im)^speaker:\s*([^\r\n]+)", desc)
        speaker = match[1].strip() if match else ""
    topic = info.get("topic") or next(
        (name for field in (title, text) for name, rx in RULES if re.search(rx, field, re.I)), "待判定")
    form = info.get("format") or next((name for name, rx in FORMATS if re.search(rx, text, re.I)), "研究报告")
    if not reviewed and "Collège de France" == raw["source"]:
        form = "课程"
    reason = ""
    if re.search(EXCLUDE, title, re.I):
        reason = "活动宣传"
    elif raw.get("duration") and seconds(raw["duration"]) < 300:
        reason = "不足五分钟"
    elif topic == "待判定":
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


def pick(rows, limit):
    chosen, sources, topics = [], Counter(), Counter()
    for row in rows:
        if row["score"] < 60 or sources[row["source"]] >= 2 or topics[row["topic"]] >= 2:
            continue
        chosen.append(row)
        sources[row["source"]] += 1
        topics[row["topic"]] += 1
        if len(chosen) >= limit:
            break
    return chosen


def article(talks, start, end, headline, lead):
    lines = [f"# {headline}", "", f"神经科学快讯 · Resources　{start} 至 {end}　共 {len(talks)} 场", ""]
    if lead:
        lines += [lead, ""]
    for t in talks:
        when = f"{t['date']} {t['kind']}"
        if t.get("published") and t["published"] != t["date"]:
            when += f" · {t['published']} 发布"
        if t.get("duration"):
            length = seconds(t["duration"])
            when += f" · {length // 60} 分 {length % 60:02} 秒"
        lines += [f"## {t['zh']}", "", f"{t['topic']} · {t['format']} · {when}", "",
                  t["note"], "", f"**讲者**　[{t['speaker']}]({t['profile']})　{t['bio']}", ""]
        links = f"[观看录像]({t['watch']}) · {t['source']}"
        if t["url"] not in (t["profile"], t["watch"]):
            links += f" · [主办方介绍]({t['url']})"
        lines += [links, ""]
    lines += ["导读依据主办方介绍和视频说明整理。日期优先标注报告日，只有上传时间可查时标注发布日期。", ""]
    return "\n".join(lines)


def prepare(run, limit=6, headline="本期值得看的学术报告", lead="", catalog=DATA):
    audit = load(run / "audit.json")
    start, end = (date.fromisoformat(audit[k]) for k in ("start", "end"))
    records = {v["watch"]: v for v in load(catalog / "recordings.json")["talks"]}
    raw = {}
    for t in load(run / "candidates.json"):
        if start <= date.fromisoformat(t["date"]) <= end:
            raw.setdefault(t["watch"], t)
    ranked = [score(t, end, records.get(key)) for key, t in raw.items()]
    ranked.sort(key=lambda t: (t["score"], t["date"]), reverse=True)
    seen = set()
    for previous in (catalog / "digests").glob("*.md"):
        if previous.stem < end.isoformat():
            seen.update(re.findall(r"\[观看录像\]\((https://[^)]+)\)", previous.read_text(encoding="utf8")))
    eligible = [r for r in ranked if r["watch"] not in seen]
    # Round one gives each source one slot before any second selections.
    first = {}
    for row in eligible:
        first.setdefault((row["source"], row["reviewed"]), row["watch"])
    initial = set(first.values())
    eligible.sort(key=lambda row: row["watch"] not in initial)
    selected = pick([r for r in eligible if r["reviewed"]], limit)
    pending = pick([r for r in eligible if not r["reviewed"]], limit * 2)
    save(run / "ranked.json", ranked)
    save(run / "review.json", [dict(r, evidence=raw[r["watch"]]) for r in pending])
    chosen = [records[r["watch"]] for r in selected]
    stats = dict(start=str(start), end=str(end), total=len(ranked),
                 excluded=sum(bool(r["excluded"]) for r in ranked),
                 topics=dict(Counter(r["topic"] for r in ranked if not r["excluded"])),
                 previously_featured=sum(r["watch"] in seen for r in ranked),
                 review_queue=len(pending), selected=[r["watch"] for r in selected])
    save(run / "summary.json", stats)
    draft = article(chosen, start, end, headline, lead) if chosen else "本期尚无核验完整的条目，请查阅 review.json。\n"
    (run / "digest.md").write_text(draft, encoding="utf8")
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--fetch", action="store_true", help="Collect into a new directory before ranking")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--end", type=date.fromisoformat, default=date.today())
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--headline", default="本期值得看的学术报告")
    parser.add_argument("--lead", default="")
    args = parser.parse_args()
    if min(args.days, args.limit) <= 0 or args.end > date.today():
        parser.error("Use positive days/limit and an end date no later than today")
    if args.fetch:
        if __package__:
            from .collect_resources import fetch
        else:
            from collect_resources import fetch
        fetch(args.end - timedelta(days=args.days - 1), args.end, args.run_dir)
    print(json.dumps(prepare(args.run_dir, args.limit, args.headline, args.lead), ensure_ascii=False))


if __name__ == "__main__":
    main()
