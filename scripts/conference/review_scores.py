import argparse
import json
import re
from collections import Counter
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "tmps/iclr2027"
OUT = ROOT / "getfiles/iclr2027"
WORK = RUN / "review"


def rows(path):
    with path.open(encoding="utf-8-sig") as file:
        return [json.loads(line) for line in file if line.strip()]


def write_rows(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    scratch = path.with_suffix(".pending")
    with scratch.open("w", encoding="utf-8") as file:
        for row in data:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")
    scratch.replace(path)


def selection(path):
    return {row["id"] for row in rows(path)}


def main():
    import duckdb

    parser = argparse.ArgumentParser()
    parser.add_argument("--selection", type=Path, default=OUT / "selection.jsonl")
    args = parser.parse_args()
    chosen = selection(args.selection)
    db = duckdb.connect()
    data = db.execute(
        """
        SELECT s.id, list(r.rating ORDER BY r.id) FILTER (WHERE r.rating IS NOT NULL),
               avg(r.rating), avg(r.confidence)
        FROM (SELECT DISTINCT id FROM read_parquet(?)) s
        LEFT JOIN read_parquet(?) r ON s.id = r.forum_id
        GROUP BY s.id ORDER BY s.id
        """, [str(RUN / "joined.parquet"), str(RUN / "reviews.parquet")]
    ).fetchall()
    ratings = {
        key: dict(id=key, ratings=values or [], mean=score, confidence=confidence)
        for key, values, score, confidence in data
    }
    write_rows(OUT / "ratings.jsonl", ratings.values())
    accepted = {key for (key,) in db.execute("SELECT DISTINCT id FROM read_parquet(?) WHERE decision = 'Accept'", [str(RUN / "joined.parquet")]).fetchall()}
    groups = {
        "全会议公开投稿": set(ratings),
        "全会议正式录用": accepted,
        "神经科学专题筛选": chosen,
    }
    lines = [
        "## 公开同行评审评分",
        "",
        "以 OpenReview 快照中的投稿论坛 ID 为单位，涵盖公开记录中的撤稿和桌拒。每篇论文的评审均分由公开正式评审的 overall rating 等权平均。置信度是同一论文公开正式评审的 confidence 平均值。缺少公开评审的投稿计入覆盖率分母。",
        "",
        "| 范围 | 投稿 | 有分 | 公开评审份数 | 论文均分的平均值 | 中位数 | 平均置信度 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    distribution = []
    for label, ids in groups.items():
        rated = [ratings[key] for key in ids & ratings.keys() if ratings[key]["ratings"]]
        scores = [row["mean"] for row in rated]
        confidence = [row["confidence"] for row in rated if row["confidence"] is not None]
        counts = Counter(value for row in rated for value in row["ratings"])
        def number(value):
            return f"{value:.2f}" if value is not None else "—"

        lines.append(
            f"| {label} | {len(ids):,} | {len(rated):,} | {sum(counts.values()):,} | "
            f"{number(mean(scores) if scores else None)} | {number(median(scores) if scores else None)} | "
            f"{number(mean(confidence) if confidence else None)} |"
        )
        bins = [sum(low <= value < high for value in scores) for low, high in [(1, 2), (2, 3), (3, 4), (4, 5)]]
        distribution.append(
            f"| {label} | " + " | ".join(
                f"{count:,}（{count / len(scores):.1%}）" if scores else "0"
                for count in bins
            ) + " |"
        )
    lines += [
        "",
        "| 论文评审均分 | [1, 2) | [2, 3) | [3, 4) | 4 |",
        "| --- | ---: | ---: | ---: | ---: |",
        *distribution,
        "",
        "同行评审总体分在该快照中取 1–4。周报分取 0–10，来自面向神经科学读者的编辑评估，两种分数分别解释。全会议录用组供对照筛选条件，组间差异只描述这批记录。",
    ]
    evaluations = OUT / "selected_evaluations.jsonl"
    if not evaluations.exists():
        evaluations = OUT / "evaluations.jsonl"
    if evaluations.exists():
        pairs = [
            (ratings[row["event_id"]]["mean"], row["total_score"])
            for row in rows(evaluations)
            if row["event_id"] in chosen & ratings.keys()
            and ratings[row["event_id"]]["mean"] is not None
            and isinstance(row.get("total_score"), (int, float))
            and row.get("domain") != "域外局限"
        ]
        if pairs:
            from statistics import correlation

            peer, weekly = zip(*pairs)
            lines += [
                "",
                f"按论坛 ID 配对并排除周报判定为「域外局限」的记录后，共 {len(pairs)} 篇。"
                f"这些论文的同行评审均分平均为 {mean(peer):.2f}，周报分平均为 {mean(weekly):.2f}。"
                + (f" Pearson r = {correlation(peer, weekly):.3f}。" if len(set(peer)) > 1 and len(set(weekly)) > 1 else ""),
            ]
    weekly_paths = sorted(p for p in (ROOT / "LLM_Results").glob("LLM_results_*.json")
                          if re.fullmatch(r"LLM_results_\d{8}", p.stem))
    if weekly_paths:
        latest = weekly_paths[-1]
        weekly = [row["total_score"] for row in json.loads(latest.read_text(encoding="utf-8-sig"))
                  if row.get("domain") != "域外局限" and isinstance(row.get("total_score"), (int, float))]
        if weekly:
            lines += ["", f"同期参照采用最近一期常规周报（{latest.stem[-8:]}），排除「域外局限」后有 "
                      f"{len(weekly)} 条数值评分，均值 {mean(weekly):.2f}，中位数 {median(weekly):.2f}。"
                      "这一参照的文献来源与会议专题不同。"]
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "section.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"ratings={len(ratings)} selected={len(chosen)} unmatched={len(chosen - ratings.keys())}")


if __name__ == "__main__":
    main()
