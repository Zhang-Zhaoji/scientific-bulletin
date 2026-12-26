import sqlite3
import unittest
from scripts.conference import researchers as reg


class Response:
    def __init__(self, status, payload=None, retry=None):
        self.status_code = status
        self.payload = payload
        self.headers = {"Retry-After":retry}

    def json(self):
        return self.payload


class ResearcherTests(unittest.TestCase):
    def setUp(self):
        self.c = sqlite3.connect(":memory:")
        self.c.executescript(reg.SCHEMA)
        self.addCleanup(self.c.close)
        self.c.execute("INSERT INTO queue(kind,key,title) VALUES('note','a','Paper')")
        self.c.commit()

    def test_page_cooldown(self):
        from scripts.conference.audit_iclr_bylines import cooldown
        self.assertEqual(cooldown({},5),5)
        self.assertEqual(cooldown({"RateLimit-Remaining":"1499","RateLimit-Reset":"3600"},5),5)
        self.assertEqual(cooldown({"ratelimit-remaining":"2","ratelimit-reset":"61"},5),31)
        self.assertEqual(cooldown({"ratelimit-remaining":"0","ratelimit-reset":"60"},5),61)

    def test_server_delay_and_global_backoff(self):
        self.assertFalse(reg.step(self.c,lambda *a,**k: Response(429,retry="360"),lambda:100))
        self.assertFalse(reg.step(self.c,lambda *a,**k:self.fail("unexpected request"),lambda:450))
        self.assertEqual(self.c.execute("SELECT due FROM throttle").fetchone()[0],460)
        self.assertEqual(reg.delay(None,460,1),120)

    def test_reuse_and_history(self):
        for key in ("a","b"):
            if key=="b":
                self.c.execute("INSERT INTO queue(kind,key,title) VALUES('note','b','Paper')")
            data={"notes":[{"id":key,"readers":["everyone"],"content":{
                "title":{"value":"Paper"},"authors":{"value":["Example"]},"authorids":{"value":["~Example1"]}}}]}
            with self.c:
                self.assertEqual(reg.ingest(self.c,"note",key,"Paper",data,100),"ok")
        self.assertEqual(self.c.execute("SELECT count(*) FROM people").fetchone()[0],1)
        self.assertEqual(self.c.execute("SELECT count(*) FROM queue WHERE kind='profile'").fetchone()[0],1)
        self.assertEqual(self.c.execute("SELECT count(*) FROM bylines").fetchone()[0],2)
        history={"profiles":[{"id":"~Example1","content":{"history":[{"institution":{"name":"Test"},"start":2022}]}}]}
        self.assertEqual(reg.ingest(self.c,"profile","~Example1",None,history,200),"ok")
        self.assertEqual(self.c.execute("SELECT institution FROM careers").fetchone()[0],"Test")
        self.assertEqual(self.c.execute("SELECT count(*) FROM evidence").fetchone()[0],0)

    def test_hidden_authors_are_not_ingested(self):
        payload={"notes":[{"id":"a","readers":["everyone"],"content":{"title":{"value":"Paper"}}}]}
        self.assertTrue(reg.step(self.c,lambda *a,**k: Response(200,payload),lambda:100))
        self.assertEqual(self.c.execute("SELECT status FROM queue").fetchone()[0],"unavailable")
        self.assertEqual(self.c.execute("SELECT due FROM throttle").fetchone()[0],160)
        self.assertFalse(self.c.execute("SELECT * FROM bylines").fetchall())

    def test_private_fields_not_imported(self):
        obj={"notes":[{"id":"a","readers":["everyone"],"content":{"authors":{"readers":["private"]}}}]}
        self.assertEqual(reg.ingest(self.c,"note","a","Paper",obj,100),"unavailable")
        self.assertFalse(self.c.execute("SELECT * FROM people").fetchall())
