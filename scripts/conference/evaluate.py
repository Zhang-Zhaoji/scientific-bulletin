import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sys
import threading
from urllib.parse import urlparse

REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "getfiles/iclr2027"
RUN = REPO / "tmps/iclr2027/new_evaluations"
RUN.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(REPO / "LLM_eval"))
from call_API import ArticleProcess, LLM_process
from StructuredPrompt import PromptGenerator, Response1, Response2General, Response2Neuro, Response3
from util import load_api_url

from openai.types.chat import ChatCompletion

LIMIT = 9.75
MODEL = "deepseek-flash"
BEIJING = timezone(timedelta(hours=8))


def write_json(path, data):
    target = path.with_suffix(".pending")
    target.write_text(json.dumps(data, ensure_ascii=False) + "\n", encoding="utf-8")
    target.replace(path)


def rows(name):
    with (DATA / name).open(encoding="utf8") as f:
        yield from map(json.loads, f)


def paper_inputs():
    selected = {x["id"] for x in rows("selection.jsonl")}
    papers = {x["id"]:x for x in rows("screen.jsonl") if x["id"] in selected}
    assert selected == papers.keys()
    existing = {x["event_id"]:x for x in rows("evaluations.jsonl")}
    todo = []
    reusable = {}
    for key, x in papers.items():
        assert x["decision"] == "Accept"
        paper = dict(event_id=key, title=x["title"], abstract=x["abstract"], authors=[],
                     date="2027", source="ICLR 2027 · Conference", track="Conference",
                     url=x["forum_url"], official_url=x["forum_url"], tags=x["areas"])
        if key in existing and existing[key]["paper"]["raw_data"] == paper and existing[key]["model_used"] == MODEL:
            reusable[key] = existing[key]
        else:
            todo.append(paper)
    return todo, reusable


def estimate(papers, generator):
    request_counts = {}
    for row in papers:
        paper = ArticleProcess(row).paper
        messages = [
            (generator._stage1_domain_classification(paper), Response1, 230),
            (generator._stage2_strict_scoring(paper, {"domain": "核心域","scoring_rubric":"original"}), Response2Neuro, 425),
            (generator._stage3_detailed_analysis(paper, 8.0, "核心域", "方法学"), Response3, 490),
        ]
        for prompt, response_format, output_tokens in messages:
            full = generator.SYSTEM_PROMPT + LLM_process._json_schema_hint(response_format) + prompt
            tokens = int(sum(0.30 if ord(ch) <= 127 else 0.60 for ch in full)) + 65
            previous = request_counts.get(response_format.__name__, (0, 0))
            request_counts[response_format.__name__] = (previous[0] + tokens, previous[1] + output_tokens)
    incoming, outgoing = [sum(x) for x in zip(*request_counts.values())]
    return {"papers":len(papers), "estimated_input_tokens":incoming,
            "estimated_output_tokens":outgoing,
            "estimated_off_peak_cny":round((incoming+4*outgoing)/1e6,4),
            "estimated_peak_cny":round((2*incoming+8*outgoing)/1e6,4),
            "new_run_cap_cny":LIMIT,
            "assumption":"All papers run all three stages, no cache hit, typical output length."}


class Meter:
    def __init__(self, api):
        self.origin = api.client.chat.completions.create
        api.client.chat.completions.create = self.create
        self.local = threading.local()
        self.lock = threading.Lock()
        self.path = RUN / "usage.jsonl"
        self.cache = RUN / "api_cache"
        self.cache.mkdir(exist_ok=True)
        self.pending = {}
        self.paid = 0.0
        self.tokens = {"input":0, "cached":0, "output":0}
        self.calls = 0
        if self.path.is_file():
            for line in self.path.read_text("utf-8").splitlines():
                self.observe(json.loads(line))

    def observe(self, event):
        if event["event"] == "start":
            self.pending[event["attempt"]] = event["reserve"]
        elif event["event"] == "complete":
            self.pending.pop(event["attempt"], None)
            self.paid += event["cny"]
            self.calls += 1
            for key in self.tokens:
                self.tokens[key] += event[key]
        elif event["event"] == "rejected":
            self.pending.pop(event["attempt"], None)

    def log(self, event):
        with self.path.open("a",encoding="utf-8") as target:
            target.write(json.dumps(event,ensure_ascii=False) + "\n")
        self.observe(event)

    def create(self, **kwargs):
        paper = self.local.event_id
        key = hashlib.sha256(json.dumps(kwargs,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
        cached = self.cache / f"{paper}-{key}.json"
        if cached.is_file():
            return ChatCompletion.model_validate_json(cached.read_text("utf-8"))
        when = datetime.now(BEIJING)
        peak = when.weekday()<5 and (9<=when.hour<12 or 14<=when.hour<18)
        factor = 2 if peak else 1
        input_bound = sum(len(msg["content"].encode("utf-8")) for msg in kwargs["messages"]) + 128
        output_bound = kwargs.get("max_tokens",4096)
        reserve = factor*(input_bound + 4*output_bound)/1e6
        attempt = f"{paper}-{key[:12]}-{when.timestamp():.6f}"
        with self.lock:
            if self.paid + sum(self.pending.values()) + reserve >= LIMIT:
                raise RuntimeError("DeepSeek budget guard reached")
            self.log({"event":"start","attempt":attempt,"id":paper,"reserve":reserve,"beijing":when.isoformat()})
        try:
            response = self.origin(**kwargs)
        except Exception as exc:
            code = getattr(exc,"status_code",None)
            if code in (400,401,402,403,404,422,429):
                with self.lock:
                    self.log({"event":"rejected","attempt":attempt,"status":code})
            raise
        usage = response.usage
        incoming = usage.prompt_tokens
        hit = min(incoming, getattr(usage,"prompt_cache_hit_tokens",0) or 0)
        outgoing = usage.completion_tokens
        cost = factor*(incoming-hit+0.02*hit+4*outgoing)/1e6
        write_json(cached, response.model_dump(mode="json"))
        with self.lock:
            self.log({"event":"complete","attempt":attempt,"id":paper,"input":incoming,"cached":hit,"output":outgoing,"cny":cost,"beijing":when.isoformat()})
        return response


def run(papers, workers, limit):
    api_key, url = load_api_url(PLATFORM="DeepSeek")
    assert urlparse(url).scheme=="https" and urlparse(url).hostname=="api.deepseek.com"
    assert api_key
    api=LLM_process(api_key=api_key,base_url=url,model=MODEL,provider="deepseek",thinking=False)
    api.client=api.client.with_options(max_retries=0,timeout=65.0)
    meter=Meter(api)
    generator=PromptGenerator()
    directory=RUN/"results"
    directory.mkdir(exist_ok=True)
    remaining=[row for row in papers if not (directory / f'{row["event_id"]}.json').exists()]
    if limit:
        remaining=remaining[:limit]
    stop=threading.Event()

    def worker(row):
        meter.local.event_id=row["event_id"]
        if stop.is_set():
            return "paused-by-guard"
        try:
            result=asdict(ArticleProcess(row).process(generator,api))
            write_json(directory/f'{row["event_id"]}.json', {"event_id":row["event_id"], **result})
            return None
        except Exception as exc:
            status=getattr(exc,"status_code",None)
            if status in (401,402,403) or "budget guard" in str(exc):
                stop.set()
            return f"{type(exc).__name__}, HTTP {status}" if status else type(exc).__name__

    failures={}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures={pool.submit(worker,row):row["event_id"] for row in remaining}
        for index,future in enumerate(as_completed(futures),1):
            err=future.result()
            if err:
                failures[futures[future]]=err
            if index % 20==0 or index==len(remaining):
                print(f"{index}/{len(remaining)} attempts, {len(failures)} unavailable, metered CNY {meter.paid:.4f}",flush=True)
    results=[json.loads(path.read_text("utf-8")) for path in sorted(directory.glob("*.json"))]
    assert len(results)==len({row["event_id"] for row in results})
    with (RUN/"results.jsonl").open("w",encoding="utf-8") as output:
        for result in results:
            output.write(json.dumps(result,ensure_ascii=False)+"\n")
    summary={"complete":len(results),"expected":len(papers),"charges_cny":round(meter.paid,6),
             "unsettled_reserve_cny":round(sum(meter.pending.values()),6),"api_calls":meter.calls,
             "tokens":meter.tokens,"failures_this_pass":failures,"model":MODEL}
    write_json(RUN/"usage_summary.json",summary)
    print(json.dumps(summary,ensure_ascii=False),flush=True)
    if failures:
        raise SystemExit(2)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--apply",action="store_true")
    parser.add_argument("--workers",type=int,default=16)
    parser.add_argument("--limit",type=int)
    options=parser.parse_args()
    papers, saved = paper_inputs()
    print("Matched",len(saved),"new",len(papers))
    if papers:
        print(estimate(papers, PromptGenerator()))
        if not options.apply:
            sys.exit(0)
        run(papers,options.workers,options.limit)
        for paper in papers:
            key = paper["event_id"]
            row = json.loads((RUN/"results"/f"{key}.json").read_text("utf8"))
            assert row["paper"]["raw_data"] == paper and row["model_used"] == MODEL
            saved[key] = row
    temp = RUN/"selected.tmp"
    temp.write_text("".join(json.dumps(saved[k], ensure_ascii=False)+"\n" for k in sorted(saved)),encoding="utf8")
    temp.replace(DATA/"selected_evaluations.jsonl")
