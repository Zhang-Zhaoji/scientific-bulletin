"""Shared ordering for the permanent catalogue and weekly additions."""
import json
import re
from pathlib import Path

TOPICS = json.loads((Path(__file__).resolve().parents[2] / "resources/topics.json").read_text("utf8"))
PARENT = {topic: group for group, topics in TOPICS.items() for topic in topics}
if len(PARENT) != sum(map(len, TOPICS.values())):
    raise ValueError("Each topic must belong to one group")


def grouped(talks):
    buckets = {name: [] for name in TOPICS}
    for talk in talks:
        # A new, unmapped topic stays visible under its own heading.
        topic = talk["topic"]
        buckets.setdefault(PARENT.get(topic, topic), []).append(talk)
    for name, items in buckets.items():
        if not items:
            continue
        # Recent series first, with the organizer's lecture order inside each series.
        items.sort(key=lambda t: t["date"], reverse=True)
        dates = {}
        for item in items:
            if item.get("series"):
                dates.setdefault(item["series"], item["date"])

        def order(item):
            series = item.get("series", "")
            part = tuple(map(int, re.findall(r"\d+", item.get("part", ""))))
            return (-int(dates.get(series, item["date"]).replace("-", "")), series, part)

        yield name, sorted(items, key=order)
