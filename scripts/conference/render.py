"""Render conference paper cards, score comparison and direction index."""
from collections import Counter
from html import escape
from pathlib import Path
import csv
import json
import re

TOPICS = dict(enumerate(("动物行为、姿态与形态", "神经记录、解码与动力学", "脑电、脑磁与脑机接口",
    "脑影像、连接组与神经病学", "神经回路与计算模型", "认知、感知与行为实验",
    "脑启发计算与神经形态", "影像、姿态与实验方法迁移"), 1))


def keyed(path, key="id"):
    data = {}
    with path.open(encoding="utf-8-sig") as f:
        for line in f:
            row = json.loads(line)
            k = row[key]
            if k in data:
                raise ValueError(f"Duplicate {k} in {path}")
            data[k] = row
    return data


def clean(value):
    return escape(" ".join(str(value).split()), quote=False).replace("[", "&#91;").replace("]", "&#93;")


def plot(rows, dest):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "Microsoft YaHei", "font.size": 12})
    fig,(left,right) = plt.subplots(1,2,figsize=(13,5), layout="constrained")
    pairs = [(x["weekly"], x["peer"]) for x in rows if x["weekly"] is not None]
    scores, peer = zip(*pairs)
    counts = Counter(min(int(x),9) for x in scores)
    groups = range(min(counts),max(counts)+1)
    bars = left.bar(list(groups),[counts[i] for i in groups],color="#b73124",width=.82)
    left.bar_label(bars,padding=4)
    left.set(xticks=list(groups),xticklabels=[f"{i}–{i+1}" for i in groups],
             xlabel="周报评分区间",ylabel="篇数",ylim=(0,max(counts.values())*1.18))
    left.set_title(f"周报评分分布  ·  {len(scores)} 篇",loc="left",weight="bold")
    right.scatter(scores,peer,c="#075762",s=35,alpha=.48,edgecolors="none")
    right.set(xlabel="周报评分（满分 10）",ylabel="公开评审均分（1–4）",ylim=(.9,4.1))
    right.set_title("同一篇论文的两种评价",loc="left",weight="bold")
    for ax in (left,right):
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y",alpha=.18)
    fig.savefig(dest,dpi=160)
    plt.close(fig)


def build_cards(data, papers, conference):
    sel = keyed(data/"selection.jsonl")
    ev = keyed(data/"selected_evaluations.jsonl","event_id")
    ratings = keyed(data/"ratings.jsonl")
    reviews = keyed(data/"full_reviews.jsonl")
    assert set(ev)==set(sel)==set(reviews) and set(sel)<=ratings.keys()
    records = []
    for k, tag in sel.items():
        x,r,p = ev[k],ratings[k],papers[k]
        assert p["title"]==x["paper"]["title"] and p["abstract"]==x["paper"]["abstract"]
        assert k and re.fullmatch(r"[a-zA-Z0-9_-]+",k)
        sub = [x["primary_category"], *x["secondary_category"]]
        sub = " / ".join(dict.fromkeys(v for v in sub if v and v!=x["domain"]))
        weekly = None if x["domain"]=="域外局限" else x["total_score"]
        score = "仅分类" if weekly is None else f"{weekly:.2f}/10"
        assert len(reviews[k]["review_ids"]) == len(r["ratings"]) and len(reviews[k]["meta_ids"]) == 1
        votes = "、".join(map(str,r["ratings"]))
        assert abs(sum(r["ratings"])/len(r["ratings"])-r["mean"])<1e-6
        title = p["title"]
        url = p["url"]
        topic = tag["topic"]
        fields = [
            ("中文标题", x["title_zh"] or title),
            ("期刊",conference+" · 主会录用"),
            ("作者","、".join(p.get("authors") or [])),
            ("单位","；".join(dict.fromkeys(p.get("institutions") or []))),
            ("国家/地区","、".join(dict.fromkeys(p.get("countries") or []))),
            ("研究领域",sub or x["domain"]),
            ("专题方向",TOPICS[topic]),
            ("相关性",tag["grade"]+" · "+tag["reason"]),
            ("推荐等级",x["recommendation_tier"]),
            ("关键词","、".join(x["cross_tags"])),
            ("评分",score),
            ("同行评审",f'{votes} 分 · 均分 {r["mean"]:.2f}/4 · 平均置信度 {r["confidence"]:.2f}'),
            ("亮点",x["feature_angle"]),("核心优势",x["key_strength"]),
            ("研究局限",x["key_limitation"]),("目标读者",x["target_audience"]),
            ("推荐理由" if x["recommendation_tier"]!="不推送" else "分类依据",x["recommendation_text"] or x["reasoning"]),
            ("综合评审与复现建议",reviews[k]["summary"])]
        body = [f"### [{clean(title)}](<{url}>) {{#paper-{k}}}"]
        body.extend(f"**{key}**: {clean(v)}" for key,v in fields if v)
        body.append(f"[论文与公开讨论]({url}) · [PDF](https://openreview.net/pdf?id={k}) · [返回索引](#contents)")
        records.append(dict(id=k,topic=topic,title=title,weekly=weekly,peer=r["mean"],grade=tag["grade"],
                            sub=sub,card="\n\n".join(body),votes=votes,url=url,zh=x["title_zh"],tier=x["recommendation_tier"]))
    records.sort(key=lambda x:(x["topic"],x["grade"],-(x["weekly"] or 0),x["id"]))
    return records


def sections(rows, dest):
    groups = {i:[x for x in rows if x["topic"]==i] for i in TOPICS}
    cards, index = [], ['<nav aria-label="逐篇索引">']
    overview = ["| 方向 | 篇数 | A / B / C | 有周报评分 | 同行评审均分 |", "|---|---:|---:|---:|---:|"]
    with dest.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f)
        w.writerow("专题方向 周报领域 相关性 中文标题 英文标题 推荐等级 周报分 评审原分 评审均分 论坛 PDF".split())
        for i,group in groups.items():
            if not group:
                continue
            name=TOPICS[i]
            counts=Counter(x["grade"] for x in group)
            levels=" / ".join(str(counts[g]) for g in "ABC")
            n=sum(x["weekly"] is not None for x in group)
            avg=sum(x["peer"] for x in group)/len(group)
            overview.append(f"| [{name}](#topic-{i}) | {len(group)} | {levels} | {n} | {avg:.2f} |")
            cards.append(f"### {name}（{len(group)} 篇） {{#topic-{i}}}")
            index.append(f"<details><summary>{name}（{len(group)} 篇）</summary><ul>")
            for x in group:
                k=x["id"]
                cards.append(x["card"])
                index.append(f'<li><a href="#paper-{k}">{escape(x["title"])}</a> · {x["tier"]}</li>')
                w.writerow([name,x["sub"],x["grade"],x["zh"],x["title"],x["tier"],x["weekly"],x["votes"],round(x["peer"],3),x["url"],"https://openreview.net/pdf?id="+k])
            index.append("</ul></details>")
    return "\n".join(overview),"\n\n".join(cards),"\n".join(index+["</nav>"])
