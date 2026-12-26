"""Build the special issue from the reviewed snapshot, without network calls."""
from pathlib import Path
from collections import Counter
import json
import re
from render import keyed, build_cards, sections, plot

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"getfiles/iclr2027"
RUN=ROOT/"tmps/iclr2027"
ART=ROOT/"Imgs/conf_visualization/iclr_2027"


def main():
    papers=keyed(DATA/"screen.jsonl")
    authors=keyed(DATA/"authors.jsonl")
    for key,row in papers.items():
        row.update(authors[key],url=row["forum_url"])
    selected=keyed(DATA/"selection.jsonl")
    assert all(papers[k]["decision"]=="Accept" for k in selected)
    rows=build_cards(DATA,papers,"ICLR 2027")
    n=len(rows)
    scores=sum(x["weekly"] is not None for x in rows)
    assert n==237 and scores==232
    plot(rows,ART/"score_distribution.png")
    overview,cards,index=sections(rows,DATA/"reading.csv")
    grades=Counter(x["grade"] for x in rows)
    guides=Path(__file__).with_name("iclr2027_guides.md").read_text(encoding="utf-8-sig")
    featured,guide=guides.split("## 分方向选读\n")
    links=re.findall(r"#paper-([A-Za-z0-9_-]+)",guides)
    assert len(links)==len(set(links))==20 and set(links)<=selected.keys()
    geo=(DATA/"geo_section.md").read_text(encoding="utf-8-sig")
    coverage=json.loads((DATA/"coverage.json").read_text(encoding="utf8"))
    a,b=coverage["accepted"],coverage["neuroscience"]
    assert a["papers"]==sum(p["decision"]=="Accept" for p in papers.values()) and b["papers"]==n
    labels={"papers":"正式录用论文","no_byline":"尚缺可核验署名的论文","located":"至少一位作者可定位的论文",
            "complete":"全部署名可定位的论文","partial":"部分署名可定位的论文",
            "regions":"国家与地区数","pairs":"作者—论文人次","located_pairs":"可定位人次",
            "unresolved":"单位无法定位人次","no_institution":"单位空缺人次","profiles":"官方作者档案数","names":"规范化姓名数"}
    fmt=lambda val: "待核" if val is None else f"{val:,}"
    table=["| 覆盖指标 | 全会正式录用 | 神经科学专题 |","|---|---:|---:|"]
    table.extend(f"| {v} | {fmt(a[k])} | {fmt(b[k])} |" for k,v in labels.items())
    geo=geo.replace("<!-- COVERAGE -->","\n".join(table))
    geo=geo.replace("](conf_visualization/","](../Imgs/conf_visualization/")
    review=(DATA/"review_section.md").read_text(encoding="utf-8-sig")
    cost=(DATA/"review_cost.md").read_text(encoding="utf-8-sig")
    md=f"""# 从动物行为到神经解码｜ICLR 2027 神经科学专题

初版 2026-12-20　修订 2026-12-24　主会 2027 年 4 月 26–28 日

## 📊 本期概览 {{#overview}}

当训练集里没有出现过一只动物、一个物种，甚至一种记录设备时，模型还能认出什么？本期从两种跨对象测试读起。VastMAT 把动物类别分开，衡量追踪器遇到未见类别时损失多少精度。BrainWideBench 把神经记录按动物分开，检验跨个体迁移。两项任务都值得追问训练和测试之间究竟共享了哪些信息。

[八篇导读](#featured) · [按方向找论文](#field-distribution) · [实验与数据选读](#reading-guide) · [逐篇索引](#contents) · [筛选依据](#coverage)

- **全会筛查**　10,876 篇明确录用，559 篇进入摘要复核，最终保留 {n} 篇。
- **专题相关性**　A 级 {grades['A']} 篇，B 级 {grades['B']} 篇，C 级 {grades['C']} 篇。
- **周报评估**　136 篇深度解读、79 篇简要提及、22 篇不推送。为方便核查，全部入选条目均列于下文。
- **分域评分**　187 篇核心域、45 篇域外高影响，共 {scores} 篇有分。另 5 篇域外局限只分类。

![周报分布与同行评审散点图](../Imgs/conf_visualization/iclr_2027/score_distribution.png)

左图按未舍入周报总分分箱，左闭右开。右图每点对应同一篇论文，横轴是周报分，纵轴是该文正式评审均分。两种评价的线性相关很弱。样本经过会议录用和专题筛选，不能用这个结果判断审稿质量。

## 会议全景 {{#conference-geography}}

{geo.strip()}

{review.strip()}

同行评审的分布按每篇论文等权统计。每篇卡片的「综合评审与复现建议」由 deepseek-flash 结合标题、摘要、全部公开正式评审及领域主席综合意见独立撰写。237 篇共覆盖 734 份正式评审、237 份综合意见。复现建议属于编辑分析。未单独纳入完整讨论串，作者回应以评审材料明确提及的内容为限。原周报评分保持独立，未使用审稿信息。

本次再次查询 OpenReview 时，公开论文和账号登录接口均返回 HTTP 429。专题 237 篇尚未核实正式署名单位，暂不绘制地区地图。作者档案中的任职记录只可作为机构核验线索。

## 📈 各领域文章分布 {{#field-distribution}}

{overview}

每篇按主要贡献归入一个方向。论文卡的研究领域和关键词沿用周报评估中实际出现的分类。A 表示有直接证据的神经科学贡献，B 表示关联明确且实验、数据或方法值得关注，C 表示证据有限但有具体应用或机制。评审均分先在论文内平均，再在方向内平均。

{featured.replace("## 专题导读","## 🔥 专题导读（8 篇） {#featured}").strip()}

## 📚 精选文献（按领域分类，{n} 篇） {{#all-papers}}

{cards}

## 📚 分方向选读（12 篇） {{#reading-guide}}

{guide.strip()}

## 工作坊阅读线索 {{#workshops}}

[官方征集页](https://iclr.cc/Conferences/2027/CallForWorkshops)列出 2027 年 4 月 29–30 日的工作坊和 2 月 26 日的论文通知节点。本次未核实独立工作坊论文清单，未计入主会。后续可优先查找跨动物神经解码、行为视频评测和脑机接口的开放数据与基准。

## 语料范围与筛选依据 {{#coverage}}

[会议日程](https://iclr.cc/Conferences/2027/Dates) · [OpenReview](https://openreview.net/group?id=ICLR.cc/2027/Conference) · [nielsr 整理的公开快照，CC BY 4.0](https://huggingface.co/datasets/nielsr/iclr-2027-reviews/tree/8d94772af773e1a3ec1ab4736a8192954e797f4c)

12 月 20 日快照中，42,762 个不同论坛包含 7,561 篇撤稿、2,250 篇直接拒稿。余下 32,951 篇按论坛 ID 匹配决定，10,876 篇录用、19 篇有条件录用、22,056 篇拒稿。全会录用统计与神经科学筛选均限明确录用，有条件录用另列。会议展示类型与署名待官方资料核实。

对全部明确录用论文做标题语义标注，再将命中和含糊标题与初版关键词候选、已知漏检合并。559 篇经摘要复核，305 篇判为不相关。编辑复查再剔除 17 篇，包括机器人布料展开和纯文本幻觉检测等。标题未显露具体应用的研究仍可能漏检。迁移类保留有神经实验、标本或数据依据的研究，应用前仍需另验数据分布与实验条件。

最终保留初版 467 篇候选中的 230 篇，新增 7 篇。周报评估采用 deepseek-flash，按论坛 ID、模型和原始输入核对复用。独立评审短评不参与周报打分。

{cost.split("加入全部正式评审")[0].strip()}

上述为早期 8 篇短评试验。本次正式分析增加了论文摘要和复现建议，共使用 723,717 个输入 token、48,172 个输出 token。按每百万输入 2 元、输出 8 元的假设估算，约 1.83 元，实际费用以账单为准。

## 逐篇索引 {{#contents}}

{index}
"""
    report=ROOT/"LLM_Results/report_20261220_specialissue.md"
    assert len(re.findall(r"\{#paper-",md))==n
    report.write_text(md,encoding="utf8")
    for part,body in enumerate((featured, "## 分方向选读\n\n"+guide),1):
        draft=re.sub(r"\[查看本篇评估\]\(#paper-[^)]+\) · ","",body)
        (ROOT/f"zhihu/drafts/ICLR_2027_part{part:02}.md").write_text(
            f"# ICLR 2027 神经科学专题（{part}/2）\n\n"+draft+"\n\n[专题全文与全部评估](https://zhang-zhaoji.github.io/scientific-bulletin/report_20261220_specialissue.html)\n",encoding="utf8")
    print(n,grades,len(md))


if __name__=="__main__":
    main()
