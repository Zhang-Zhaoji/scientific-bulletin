"""Summarize ICLR 2027 snapshot coverage and accepted papers by primary area."""

import csv
from collections import Counter
from pathlib import Path

from sources import iclr, write_jsonl


def main():
    run = Path("tmps/iclr2027/geo")
    output = Path("getfiles/iclr2027/authors.jsonl")
    images = Path("Imgs/conf_visualization/iclr_2027")
    images.mkdir(parents=True, exist_ok=True)
    run.mkdir(parents=True, exist_ok=True)
    papers = list(iclr(run.parent / "joined.parquet", output if output.exists() else None))
    fields = ("authors", "institutions", "countries")
    write_jsonl(output, ({"id": p["id"], **{field: p[field] for field in fields}} for p in papers))
    accepted = [p for p in papers if p["decision"] == "Accept"]
    totals = Counter(p["primary_area"] for p in papers)
    counts = Counter(p["primary_area"] for p in accepted)
    decisions = Counter(p["decision"] for p in papers)
    with (run / "areas.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["primary_area", "snapshot_submissions", "accepted"])
        for area in sorted(totals, key=lambda area: (-counts[area], area)):
            writer.writerow([area, totals[area], counts[area]])

    import matplotlib.pyplot as plt
    from textwrap import fill

    top = list(reversed(counts.most_common(12)))
    fig, ax = plt.subplots(figsize=(12, 7), layout="constrained")
    bars = ax.barh([fill(name or "Unspecified", 44) for name, _ in top],
                   [n for _, n in top], color="#b6362d")
    ax.bar_label(bars, fmt="{:,.0f}", padding=5)
    ax.margins(x=0.12)
    ax.set_xlabel("Papers with Accept decisions")
    ax.set_title("ICLR 2027 | Accepted papers by submission primary area")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(images / "geo_primary_areas.png", dpi=160)
    plt.close(fig)
    for group in (papers, accepted):
        print("Coverage:", len(group), {field: sum(bool(p[field]) for p in group) for field in fields})
    print("Decisions:", decisions)


if __name__ == "__main__":
    main()
