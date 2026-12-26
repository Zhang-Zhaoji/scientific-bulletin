import json
import xml.etree.ElementTree as ET
from datetime import date

import pytest
import requests
from bs4 import BeautifulSoup

from scripts import collect_resources as collect
from scripts.page_builder import resources


def soup(html):
    return BeautifulSoup(html, "html.parser")


def test_pending_and_restricted_nih_are_not_recordings():
    for message in ("Video Unavailable", "NIH-only", "HHS-only"):
        page = soup(f'<meta property="og:url" content="test"><div><h1>Talk</h1>{message} EMBED On-demand</div>')
        assert collect.nih_talk(page, "test") is None


def test_index_errors_do_not_suppress_other_recordings():
    c = collect.Collector(date(2026, 9, 25), date(2026, 12, 23))
    rows = soup("""
    <li><a class="rec" href="broken">Recording</a></li>
    <li><a class="title">Upcoming</a></li>
    <li><time datetime="2026-09-25"></time><a class="title" href="/seminars/1">Brain</a>
    <p class="who">Speaker</p><a class="rec" href="https://archive.org/embed/1">Recording</a></li>
    """).select("li")
    for talk in c.rows("test", rows, collect.redwood_talk):
        c.add(talk)
        c.add(dict(talk, date="2026-12-23"))
        c.add(dict(talk, date="2026-12-24", watch="future"))
    assert c.in_range("2026-12-23")
    assert list(c.items) == ["https://archive.org/details/1"]
    assert "error" in c.log[0]


def test_college_uses_lecture_date_and_requires_video():
    item = ET.fromstring("""<item><title>Lecture</title>
    <link>https://www.college-de-france.fr/en/agenda/lecture/biology/1</link>
    <pubDate>Wed, 23 Dec 2026 00:11:10 +0100</pubDate>
    <description><![CDATA[<p>Lecture of Thursday 17 December 2026</p>
    <p>By A</p><p>Available in : Audio Video</p>]]></description></item>""")
    talk = collect.college_entry(item)
    assert talk["date"] == "2026-12-17"
    assert collect.college_video(soup("<main></main>"), talk) is None
    page = soup('<main><iframe src="oembed?url=https%3A//youtu.be/1234567890a&amp;x=1"></iframe></main>')
    assert collect.college_video(page, talk)["watch"] == collect.WATCH + "1234567890a"
    item.find("description").text = item.findtext("description").replace("Video", "")
    assert collect.college_entry(item) is None


def test_youtube_variants_and_wrong_channel():
    xml = b"""<feed xmlns:yt="urn:yt"><yt:channelId>test</yt:channelId>
      <entry><yt:channelId>UCtest</yt:channelId><yt:videoId>1234567890a</yt:videoId>
      <published>2026-10-01T12:00:00Z</published><link href="url"/></entry></feed>"""
    assert collect.feed_entries(xml, "UCtest") == [("2026-10-01", "1234567890a", "url")]
    with pytest.raises(ValueError):
        collect.feed_entries(xml.replace(b"UCtest", b"UCother"), "UCtest")


def test_http_error_logged(monkeypatch):
    c = collect.Collector(date.today(), date.today())
    response = requests.Response()
    response.status_code = 503
    monkeypatch.setattr(c.session, "get", lambda *args, **kwargs: response)
    assert c.read("test", lambda x: []) is None
    assert c.log[0]["http"] == 503 and "error" in c.log[0]


def test_resources_page_offline(tmp_path):
    resources.render_resources_page(tmp_path)
    page = soup((tmp_path / "resources.html").read_text(encoding="utf8"))
    data = json.loads((resources.DATA / "recordings.json").read_text(encoding="utf8"))
    assert page.select_one('nav a[href="resources.html"]')
    assert {a["href"] for a in page.select(".recordings .play")} == {t["watch"] for t in data["talks"]}
    dates = [t["datetime"] for t in page.select(".recordings time")]
    assert dates == sorted(dates, reverse=True)
    assert len(dates) == len(data["talks"])
    with pytest.raises(ValueError):
        resources.link("javascript:bad")


def test_channel_ids_and_description():
    seeds = json.loads((resources.DATA / "seeds.json").read_text(encoding="utf8"))
    assert len(seeds["channels"]) == len(set(seeds["channels"].values()))
    assert set(seeds["focus"]) == set(seeds["channels"].values())
    page = soup('<script>const x={"shortDescription":"Speaker: Alice","url":"unrelated"};</script>')
    assert collect.video_description(page) == "Speaker: Alice"


def test_resource_score_filters_and_limits():
    from scripts import resource_digest as digest

    end = date(2026, 12, 23)
    talk = dict(watch="one", source="University", date="2026-12-23", title="Neuroimaging workshop",
                description="Speaker: A. Example", duration="PT1H2M3S")
    row = digest.score(talk, end)
    assert row["speaker"] == "A. Example" and row["format"] == "工作坊"
    assert row["score"] == sum(row["breakdown"].values()) and not row["reviewed"]
    assert digest.seconds(talk["duration"]) == 3723
    assert len(digest.pick([row] * 4, 4)) == 2
    assert digest.score(dict(talk, duration="PT4M59S"), end)["score"] == 0
    assert digest.score(dict(talk, title="Brain atlas internship webinar"), end)["excluded"]
    assert digest.score(dict(talk, title="Models of microscopic interactions in physics"), end)["excluded"]


def test_digest_replay_and_previous_issue(tmp_path):
    from scripts import resource_digest as digest

    record = digest.load(resources.DATA / "recordings.json")["talks"][0]
    digest.save(tmp_path / "audit.json", dict(start=record["date"], end=record["date"]))
    digest.save(tmp_path / "candidates.json", [record, record])
    digest.save(tmp_path / "recordings.json", dict(talks=[record]))
    stats = digest.prepare(tmp_path, catalog=tmp_path)
    draft = (tmp_path / "digest.md").read_text(encoding="utf8")
    assert stats["total"] == 1 and stats["selected"] == [record["watch"]]
    assert record["bio"] in draft and record["profile"] in draft
    (tmp_path / "digests").mkdir()
    (tmp_path / "digests/2020-01-01.md").write_text(draft, encoding="utf8")
    assert digest.prepare(tmp_path, catalog=tmp_path)["selected"] == []
