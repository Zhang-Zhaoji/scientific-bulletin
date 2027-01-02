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
    sections = page.select(".subject")
    assert len(sections) == len(page.select(".subject-links a")) >= 2
    for section, jump in zip(sections, page.select(".subject-links a")):
        assert jump["href"] == "#" + section["id"]
        assert len(section.select(".play")) == int(jump.span.text)
        assert len(section.select(".speaker")) == len(section.select(".play"))
    assert len(dates) == len(data["talks"])
    with pytest.raises(ValueError):
        resources.link("javascript:bad")


def test_channel_ids_and_description():
    seeds = json.loads((resources.DATA / "seeds.json").read_text(encoding="utf8"))
    assert len(seeds["channels"]) == len(set(seeds["channels"].values()))
    assert set(seeds["focus"]) == set(seeds["channels"].values())
    page = soup('<script>const x={"shortDescription":"Speaker: Alice","url":"unrelated"};</script>')
    assert collect.video_description(page) == "Speaker: Alice"


def test_resource_score_filters_and_joint_credit():
    from scripts import resource_digest as digest

    end = date(2026, 12, 23)
    talk = dict(watch="one", source="University", date="2026-12-23", title="Neuroimaging workshop",
                description="Speaker: A. Example", duration="PT1H2M3S")
    row = digest.score(talk, end)
    assert row["speaker"] == "A. Example" and row["format"] == "工作坊"
    assert row["score"] == sum(row["breakdown"].values()) and not row["reviewed"]
    assert digest.seconds(talk["duration"]) == 3723
    both = dict(talk, description="Speaker: A. ExamplePart 2\nTitle: More\nSpeaker: B. Example")
    assert digest.score(both, end)["speaker"] == "A. Example、B. Example"
    assert digest.score(dict(talk, duration="PT4M59S"), end)["score"] == 0
    assert digest.score(dict(talk, title="Brain atlas internship webinar"), end)["excluded"]
    assert digest.score(dict(talk, title="Models of microscopic interactions in physics"), end)["excluded"]


def test_digest_replay_and_previous_issue(tmp_path):
    from scripts import resource_digest as digest

    record = digest.load(resources.DATA / "recordings.json")["talks"][0]
    digest.save(tmp_path / "audit.json", dict(start=record["date"], end=record["added"]))
    digest.save(tmp_path / "candidates.json", [record, record])
    digest.save(tmp_path / "recordings.json", dict(talks=[record]))
    stats = digest.prepare(tmp_path, catalog=tmp_path)
    draft = (tmp_path / "digest.md").read_text(encoding="utf8")
    assert stats["total"] == 1 and stats["selected"] == [record["watch"]]
    assert record["bio"] in draft and record["profile"] in draft
    (tmp_path / "digests").mkdir()
    (tmp_path / "digests/2020-01-01.md").write_text(draft, encoding="utf8")
    assert digest.prepare(tmp_path, catalog=tmp_path)["selected"] == []


def test_no_source_topic_or_review_quota(tmp_path):
    from scripts import resource_digest as digest
    record = digest.load(resources.DATA / "recordings.json")["talks"][0]
    talks = [dict(record, watch=f"https://example.org/{i}", part=f"第 {i} 讲",
                  series="One series", zh=f"Lecture {i}.") for i in range(31, 0, -1)]
    digest.save(tmp_path / "audit.json", dict(start=record["date"], end=record["added"]))
    digest.save(tmp_path / "candidates.json", talks)
    digest.save(tmp_path / "recordings.json", dict(talks=talks[:14]))
    stats = digest.prepare(tmp_path, catalog=tmp_path)
    assert len(stats["selected"]) == 14 and stats["review_queue"] == 17
    draft = (tmp_path / "digest.md").read_text(encoding="utf8")
    assert draft.index("Lecture 19.") < draft.index("Lecture 20.")
    assert draft.count("\n### ") == 14 and draft.count("\n## ") == 1


def test_update_uses_catalogue_additions_including_backfills(tmp_path, monkeypatch):
    from scripts import resource_digest as digest

    # Use fixed dates independent of the live catalogue's first recording.
    item = dict(title="Brain imaging", source="University", url="https://example.org/course",
                kind="发布", speaker="A. Example", topic="脑成像与分析", format="课程",
                zh="脑成像", note="成像课程导读", bio="课程讲者", profile="https://example.org/speaker")
    old = dict(item, watch="https://example.org/old", added="2026-12-23", date="2026-12-20")
    added = dict(item, watch="https://example.org/new", added="2026-12-26", date="2026-12-25")
    backfill = dict(item, watch="https://example.org/earlier", added="2026-12-26", date="2026-11-02")
    assert not digest.is_backfill(dict(backfill, kind="报告", published="2026-12-25"), date(2026, 12, 26))
    future = dict(item, watch="https://example.org/later", added="2027-01-02")
    history = tmp_path / "digests"
    history.mkdir()
    (history / "2026-12-23.md").write_text("# Earlier issue without the old item", encoding="utf8")
    digest.save(tmp_path / "audit.json", dict(start="2026-11-01", end="2026-12-26"))
    digest.save(tmp_path / "candidates.json", [old, added])
    digest.save(tmp_path / "recordings.json", dict(talks=[old, added, backfill, future]))
    stats = digest.prepare(tmp_path, lead="课程与访谈", catalog=tmp_path)
    assert stats["selected"] == [added["watch"], backfill["watch"]]
    assert (stats["catalog_total"], stats["added"], stats["backfilled"]) == (3, 2, 1)
    draft = (tmp_path / "digest.md").read_text(encoding="utf8")
    assert "往期补录 · 2026-11-02" in draft
    (history / "2026-12-26.md").write_text(draft, encoding="utf8")
    assert digest.prepare(tmp_path, lead="课程与访谈", catalog=tmp_path) == stats
    monkeypatch.setattr(resources, "DATA", tmp_path)
    notice = resources.update_notice("2026-12-26")
    assert "新增 2 条" in notice and "课程与访谈" in notice and "resources_2026-12-26.html" in notice
    assert not resources.update_notice("2026-12-19")
    digest.save(tmp_path / "audit.json", dict(start="2026-12-20", end="2027-01-01"))
    assert digest.prepare(tmp_path, catalog=tmp_path)["added"] == 0


def test_watch_page_without_canonical_requires_matching_owner_id_and_date():
    key = "1234567890a"
    info = dict(currentVideoEndpoint={"watchEndpoint": {"videoId": key}},
                videoPrimaryInfoRenderer={"dateText": {"simpleText": "Dec 21, 2026"},
                                          "title": {"runs": [{"text": "Brain imaging"}]}},
                videoSecondaryInfoRenderer={"owner": {"videoOwnerRenderer": {
                    "navigationEndpoint": {"browseEndpoint": {"browseId": "UCtest"}},
                    "title": {"runs": [{"text": "Organizer"}]}}},
                    "attributedDescription": {"content": "Speaker: A"}})
    def page():
        return soup('<link rel="canonical" href="undefined"><script>' +
                    json.dumps(info, separators=(",", ":")) + '</script>')
    talk = collect.youtube_talk(page(), collect.WATCH + key, "UCtest", 615)
    assert (talk["date"], talk["duration"], talk["description"]) == ("2026-12-21", "PT615S", "Speaker: A")
    with pytest.raises(ValueError):
        collect.youtube_talk(page(), collect.WATCH + key, "UCwrong")
    with pytest.raises(ValueError):
        collect.youtube_talk(page(), collect.WATCH + "1234567890b")
    info["videoPrimaryInfoRenderer"]["dateText"]["simpleText"] = "5 days ago"
    with pytest.raises(ValueError):
        collect.youtube_talk(page(), collect.WATCH + key)
