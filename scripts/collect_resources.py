"""Discover public talks for editorial review. No video downloads or site writes."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event
from urllib.parse import unquote, urljoin

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
COLLEGE = "https://www.college-de-france.fr/en/audio-video-rss.xml"
REDWOOD = "https://redwood.berkeley.edu/seminars/"
NIH = "https://videocast.nih.gov/watch/"
WATCH = "https://www.youtube.com/watch?v="
MONTHS = "January February March April May June July August September October November December".split()


def event_date(text):
    m = re.search(r"\b(" + "|".join(MONTHS) + r") (\d{1,2}), (\d{4})\b", text)
    if not m:
        raise ValueError("Missing event date")
    return date(int(m[3]), MONTHS.index(m[1]) + 1, int(m[2])).isoformat()


def nih_talk(page, url):
    if page.select_one('meta[property="og:url"]')["content"] != url:
        raise ValueError("Mismatched NIH identifier")
    heading = page.h1
    text = heading.parent.get_text(" ", strip=True)
    if "Video Unavailable" in text or re.search(r"(NIH|HHS)[- ]only", text, re.I):
        return None
    if "EMBED" not in text or "On-demand" not in text:
        raise ValueError("Cannot confirm on-demand recording")
    speaker = heading.find_next_sibling().get_text(" ", strip=True).split(" SHARE")[0]
    return dict(title=heading.get_text(strip=True), speaker=speaker, source="NIH VideoCast",
                date=event_date(text.split("EMBED", 1)[1]), kind="报告", url=url, watch=url)


def redwood_talk(row):
    link = row.select_one("a.rec[href]")
    if not link:
        return None
    recording = link["href"]
    if recording.startswith("https://archive.org/embed/"):
        recording = recording.replace("/embed/", "/details/", 1)
    else:
        recording = re.sub(r"^https://(?:www\.)?youtube\.com/embed/", WATCH, recording)
    return dict(title=row.select_one(".title").get_text(strip=True),
                speaker=row.select_one(".who").get_text(strip=True),
                date=row.time["datetime"], kind="报告", source="Berkeley Redwood",
                url=urljoin(REDWOOD, row.select_one(".title")["href"]), watch=recording)


def simons_link(row):
    link = row.select_one(".event-tease__link")
    if re.search(r"brain|neur|autism|protein|bio|immune|cell|gene|infection|hormone|life science",
                 link.text, re.I):
        return row, event_date(row.select_one(".event-tease__date").text), link["href"]


def simons_talk(row, page):
    for script in page.select('script[type="application/ld+json"]'):
        data = json.loads(script.string)
        for video in data.get("@graph", [data]):
            if video.get("@type") == "VideoObject" and video.get("url", "").startswith(WATCH):
                return dict(title=row.select_one(".event-tease__link").get_text(strip=True),
                            speaker=row.select_one(".event-tease__speakers").get_text(strip=True),
                            date=event_date(row.select_one(".event-tease__date").text),
                            kind="报告", source="Simons Foundation",
                            url=row.select_one(".event-tease__link")["href"], watch=video["url"])
    return None


def video_description(page):
    # Public description only. Do not retain the player response or signed URLs.
    for script in page.find_all("script"):
        text = script.string or ""
        match = re.search(r'"shortDescription"\s*:\s*"', text)
        if match:
            try:
                description, _ = json.JSONDecoder().raw_decode(text[match.end() - 1:])
                return description[:4500]
            except ValueError:
                continue
    return ""


def youtube_public_details(page, url, channel=None, seconds=None):
    """Read dated public watch-page labels when schema.org metadata is absent."""
    script = next((s.string for s in page.find_all("script")
                   if s.string and '"currentVideoEndpoint":' in s.string), "")

    def field(name):
        marker = f'"{name}":'
        at = script.index(marker) + len(marker)
        return json.JSONDecoder().raw_decode(script, at)[0]

    key = field("currentVideoEndpoint")["watchEndpoint"]["videoId"]
    if not re.fullmatch(r"[\w-]{11}", key) or WATCH + key != url:
        raise ValueError("Mismatched public video ID")
    primary = field("videoPrimaryInfoRenderer")
    secondary = field("videoSecondaryInfoRenderer")
    owner = secondary["owner"]["videoOwnerRenderer"]
    if channel and owner["navigationEndpoint"]["browseEndpoint"]["browseId"] != channel:
        raise ValueError("Mismatched public channel")
    label = primary["dateText"]["simpleText"]
    match = re.fullmatch(r"(?:Premiered |Streamed live on )?([A-Za-z]{3}) (\d{1,2}), (\d{4})", label)
    if not match or primary.get("viewCount", {}).get("videoViewCountRenderer", {}).get("isLive"):
        raise ValueError("Missing absolute date or still live")
    month = [m[:3] for m in MONTHS].index(match[1]) + 1
    day = date(int(match[3]), month, int(match[2]))
    talk = dict(title="".join(x["text"] for x in primary["title"]["runs"]),
                source=owner["title"]["runs"][0]["text"], date=day.isoformat(),
                kind="发布", url=url, watch=url,
                description=secondary.get("attributedDescription", {}).get("content", "")[:4500])
    if seconds:
        talk["duration"] = f"PT{int(seconds)}S"
    return talk


def youtube_talk(page, url, channel=None, seconds=None):
    canonical = page.select_one("link[rel=canonical]")
    href = canonical.get("href") if canonical else None
    if href in (None, "", "undefined") or (href == url and not page.select_one('meta[itemprop="duration"]')):
        return youtube_public_details(page, url, channel, seconds)
    if href != url:
        raise ValueError("Missing or mismatched YouTube video")
    duration = page.select_one('meta[itemprop="duration"]')["content"]
    if not re.search(r"[1-9]", duration) or page.select_one('[itemprop="isLiveBroadcast"][content="True" i]'):
        raise ValueError("Live or missing duration")
    return dict(title=page.select_one('meta[itemprop="name"]')["content"],
                source=page.select_one('[itemprop="author"] [itemprop="name"]')["content"],
                date=page.select_one('meta[itemprop="datePublished"]')["content"][:10],
                kind="发布", url=url, watch=url, duration=duration, description=video_description(page))


def college_entry(item):
    url = item.findtext("link")
    if not url.startswith("https://www.college-de-france.fr/en/agenda/"):
        return None
    if not re.search(r"neuro|brain|cognit|biolog|bioenerg|cellular|genetic|metaboli|evolution|immun", url, re.I):
        return None
    description = BeautifulSoup(item.findtext("description"), "html.parser")
    fields = [p.get_text(strip=True) for p in description.select("p")]
    if not any("Available in" in line and "Video" in line for line in fields):
        return None
    # RSS pubDate refers to the feed item. Use the advertised lecture date.
    day, month, year = re.search(r"(\d{1,2}) (\w+) (\d{4})", fields[0]).groups()
    return dict(title=item.findtext("title"), speaker=fields[1].removeprefix("By "),
                date=date(int(year), MONTHS.index(month) + 1, int(day)).isoformat(),
                kind="报告", source="Collège de France", url=url)


def college_video(page, talk):
    for frame in page.select("main iframe[src]"):
        match = re.search(r"https://youtu\.be/([\w-]{11})(?=[?&]|$)", unquote(frame["src"]))
        if match:
            return dict(talk, watch=WATCH + match[1])
    return None


def feed_entries(raw, channel):
    feed = ET.fromstring(raw)
    # YouTube sometimes drops the UC prefix in the feed header, but not the entries.
    if feed.findtext("{*}channelId") not in (channel, channel.removeprefix("UC")):
        raise ValueError("Unexpected YouTube feed")
    results = []
    for item in feed.findall("{*}entry"):
        if item.findtext("{*}channelId") != channel:
            raise ValueError("Unexpected YouTube channel")
        url = item.find("{*}link").get("href", "")
        published = date.fromisoformat(item.findtext("{*}published")[:10])
        key = item.findtext("{*}videoId")
        if not re.fullmatch(r"[\w-]{11}", key):
            raise ValueError("Invalid YouTube video ID")
        results.append((published.isoformat(), key, url))
    return results


PARSE_ERRORS = (ValueError, AttributeError, TypeError, KeyError, IndexError, ET.ParseError)
FETCH_ERRORS = (requests.RequestException, *PARSE_ERRORS)


class Collector:
    def __init__(self, start, end):
        self.start, self.end = start, end
        self.log = []
        self.items = {}
        self.durations = {}
        self.watch_limited = Event()
        self.session = requests.Session()

    def in_range(self, value):
        return self.start <= date.fromisoformat(value) <= self.end

    def read(self, url, parse, *, xml=False):
        entry = {"url": url}
        self.log.append(entry)
        try:
            response = self.session.get(url, timeout=(6, 18))
            entry["http"] = response.status_code
            if response.status_code == 429 and url.startswith(WATCH):
                self.watch_limited.set()
            response.raise_for_status()
            data = response.content if xml else BeautifulSoup(response.content.decode("utf-8"), "html.parser")
            result = parse(data)
            if isinstance(result, dict):
                date.fromisoformat(result['date'])
            if isinstance(result, list):
                entry["returned"] = len(result)
                if not result:
                    raise ValueError("Empty index, check source structure")
            elif result is None:
                entry["status"] = "no confirmed recording"
            return result
        except FETCH_ERRORS as exc:
            entry["error"] = str(exc)[:180]
            return None

    def rows(self, url, entries, parse):
        """Keep malformed index entries from blocking unrelated talks or sources."""
        for index, item in enumerate(entries):
            try:
                result = parse(item)
                if result:
                    if isinstance(result, dict):
                        date.fromisoformat(result['date'])
                    yield result
            except PARSE_ERRORS as exc:
                self.log.append({"url": url, "row": index, "error": str(exc)[:180]})

    def add(self, talk):
        if talk and self.in_range(talk["date"]):
            self.items.setdefault(talk["watch"], talk)

    def channel(self, channel):
        # An Atom feed is a recent snapshot, never a complete history.
        url = "https://www.youtube.com/feeds/videos.xml?channel_id=" + channel
        entries = self.read(url, lambda data: feed_entries(data, channel), xml=True) or []
        ids = {key for published, key, link in entries
               if self.in_range(published) and "/shorts/" not in link}
        if entries and min(d for d, _, _ in entries) < self.start.isoformat():
            return ids
        # Public uploads listing only. Approximate dates are used for prefiltering,
        # never as publication dates. Each selected video needs an exact watch page.
        url = f"https://www.youtube.com/channel/{channel}/videos"
        log = dict(url=url, limit=150, method="public video list")
        self.log.append(log)
        try:
            from yt_dlp import YoutubeDL
            options = dict(quiet=True, no_warnings=True, cachedir=False, extract_flat=True,
                           playlistend=log["limit"], socket_timeout=12, retries=1, extractor_retries=1,
                           extractor_args={"youtubetab": {"approximate_date": ["true"]}})
            with YoutubeDL(options) as reader:
                result = reader.extract_info(url, download=False)
            if result.get("channel_id") != channel:
                raise ValueError("Mismatched public channel")
            videos = list(result["entries"])
            log.update(returned=len(videos), at_limit=len(videos) >= log["limit"], channel=result.get("channel"))
            if videos:
                stamps = [v["timestamp"] for v in videos if v.get("timestamp")]
                log["possibly_truncated"] = bool(log["at_limit"] and (not stamps or
                    datetime.fromtimestamp(min(stamps), timezone.utc).date() >= self.start))
            if not videos:
                raise ValueError("Empty video listing")
            for video in videos:
                if video.get("live_status") in {"is_upcoming", "is_live"}:
                    continue
                stamp = video.get("timestamp")
                if stamp and datetime.fromtimestamp(stamp, timezone.utc).date() < self.start - timedelta(days=7):
                    continue
                if (video.get("duration") or 600) >= 300 and re.fullmatch(r"[\w-]{11}", video["id"]):
                    ids.add(video["id"])
                    self.durations[video["id"]] = video.get("duration")
        except Exception as exc:
            # yt-dlp has its own error hierarchy and is an optional dependency.
            log["error"] = f"{type(exc).__name__}: {str(exc)[:180]}"
        return ids

    def collect(self, config):
        rows = self.read(REDWOOD, lambda p: p.select("li[data-speaker]")) or []
        for talk in self.rows(REDWOOD, rows, redwood_talk):
            self.add(talk)

        for year in range(self.end.year, self.start.year - 1, -1):
            series = f"https://www.simonsfoundation.org/event-series/presidential-lectures-{year}/"
            rows = self.read(series, lambda p: p.select(".event-tease")) or []
            for row, day, url in self.rows(series, rows, simons_link):
                if self.in_range(day) and url.startswith("https://www.simonsfoundation.org/events/"):
                    self.add(self.read(url, lambda p: simons_talk(row, p)))

        entries = self.read(COLLEGE, lambda raw: ET.fromstring(raw).findall("./channel/item"), xml=True)
        for talk in self.rows(COLLEGE, entries or [], college_entry):
            if self.in_range(talk["date"]):
                self.add(self.read(talk["url"], lambda p: college_video(p, talk)))

        for key in config["nih"]:
            url = NIH + key
            self.add(self.read(url, lambda p: nih_talk(p, url)))

        videos = dict.fromkeys(config["youtube"])
        channels = list(config["channels"].values())
        with ThreadPoolExecutor(max_workers=3) as pool:
            for channel, ids in zip(channels, pool.map(self.channel, channels)):
                for key in sorted(ids):
                    videos[key] = channel

            def check(key):
                url = WATCH + key
                if self.watch_limited.is_set():
                    self.log.append(dict(url=url, error="Skipped after YouTube 429; retry later"))
                    return None
                talk = self.read(url + "&hl=en", lambda p: youtube_talk(p, url, videos[key], self.durations.get(key)))
                if talk and videos[key]:
                    talk["channel_id"] = videos[key]
                return talk

            pending = [key for key in videos if WATCH + key not in self.items]
            for talk in pool.map(check, pending):
                self.add(talk)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=date.fromisoformat, required=True)
    parser.add_argument("--end", type=date.fromisoformat, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    args = parser.parse_args()
    if args.start > args.end or args.end > date.today():
        parser.error("Use an ordered interval through today at latest.")
    fetch(args.start, args.end, args.run_dir)


def fetch(start, end, run_dir):
    run_dir.mkdir(parents=True, exist_ok=False)
    collection = Collector(start, end)
    config = json.loads((ROOT / "resources/seeds.json").read_text(encoding="utf8"))
    try:
        collection.collect(config)
    finally:
        audit = dict(start=str(start), end=str(end), checked=datetime.now(timezone.utc).isoformat(),
                     requests=collection.log, candidates=len(collection.items))
        talks = sorted(collection.items.values(), key=lambda t: t["date"], reverse=True)
        for name, data in [("audit", audit), ("candidates", talks)]:
            (run_dir / f"{name}.json").write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
        errors = sum("error" in entry for entry in collection.log)
        print(f"{len(talks)} candidates, {errors} failures. Review {run_dir}/audit.json")
    if not collection.items:
        raise SystemExit("No candidates. Inspect audit before interpreting this result.")


if __name__ == "__main__":
    main()
