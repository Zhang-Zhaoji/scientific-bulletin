# Neuroscience Bulletin

**English** · [中文](README_zh.md) · [Read online](https://zhang-zhaoji.github.io/scientific-bulletin/) · [Weekly reports and special issues](LLM_Results/) · [Recorded talks and sources](resources/README.md) · [Zhihu column](https://www.zhihu.com/column/c_2016331747525157941)

Neuroscience Bulletin curates journal articles and preprints for a weekly Chinese-language digest. Browse research by topic, follow links to the original papers, save a reading list, or compare publication patterns across regions and journals. The repository includes the source metadata, model evaluations, retrieval audits and tools used to produce the digest.

**The local archive lists 40 regular issues and 8 special issues as of 12 December 2026.** Special issues do not advance the weekly issue number. Issue 040 covers 6–12 December, inclusive.

| Explore issue 040 | What the report covers |
| --- | --- |
| [Longitudinal brain imaging across tasks](LLM_Results/report_20261212.md) | 1,131 papers evaluated |
| [Recommendations and input quality](getfiles/quality_2026-12-12.json) | 268 in-depth reviews and 259 brief mentions |
| [Regional data](Imgs/visulize_img/globalHeatmap/2026-12-12_heatmap.data.json) | 575 scored papers, 481 with identifiable regions |
| [Retrieval evidence and limitations](getfiles/source_audit_2026-12-12.json) | 5 papers had insufficient abstracts, including 3 selected for the digest. Treat these assessments as preliminary. |

## Read and search

Open the Markdown report above to start reading. To use the interactive site, run this command from the repository root. The existing site needs only Python, with no API key or full database download.

```powershell
python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Visit the [archive](http://127.0.0.1:8765/), [search page](http://127.0.0.1:8765/search.html) or [dashboard](http://127.0.0.1:8765/dashboard.html). Press `Ctrl+C` to stop the server.

- Search covers English and Chinese titles, the first 160 characters of abstracts, journals and categories. The index also contains conference records and papers without a card in the digest. Try English keywords if a Chinese query misses results.
- Favorites are local to the browser and can be exported as Markdown. The dashboard loads its slim database over HTTP. If statistics appear stale, clear only the site's `slim_db_cache` in IndexedDB to preserve favorites in `localStorage`.
- Scores guide editorial selection. Check the original publication for scientific claims, especially when a record has a limited-input warning or a newer preprint version.

## Set up a working environment

Run the examples from the repository root. Python 3.11 or later in a virtual environment is recommended. Install pytest to run the regression suite.

```powershell
python -m pip install -r requirements.txt
python -m pip install pytest
```

Git LFS manages the [full database](data/literature.db). For an existing clone, install Git LFS and run the following commands if you need that database. Git tracks the [slim website database](docs/assets/data/literature_slim.db) directly.

```powershell
git lfs install
git lfs pull
```

## Verify or replay an issue offline

**Check existing charts.** This read-only command checks staged charts first and falls back to the archived charts. It compares the evaluations with report statistics, map and pie chart data, and checks the score histogram PNG for file integrity.

```powershell
python -B scripts/weekly_maps.py --date 2026-12-12 --run-dir tmps/check_040 --validate-only
```

**Replay source selection.** This example requires the original `tmps/pipeline_20261212/` archive. Git excludes `tmps/`. With a fresh clone, use the chart check above instead.

```powershell
python -B scripts/assemble_bulletin_week.py --start-date 2026-12-06 --end-date 2026-12-12 --replay-dir tmps/pipeline_20261212 --decisions getfiles/quality_2026-12-12.json --output-dir tmps/replay_040
```

Replay parses PubMed and arXiv responses from `network_live/` and reads the publisher, Europe PMC and bioRxiv snapshots and audits from `indexes/` and `biorxiv/`. It applies the issue's verified exclusions and writes a candidate JSONL file, a source audit and a summary. Choose a fresh output directory for each experiment. Replay makes no model calls and leaves the report and database untouched.

The migration replay for issue 040 produced **1,137 candidates**. The 1,126 records shared with the original issue kept their titles and dates. The replay added eight arXiv revisions and three candidates with matching titles across publication types, and excluded five records incorrectly attributed to Cell Reports. The additional candidates still need review and evaluation.

## Produce a weekly issue

The examples use the dates for issue 041. Check the previous cutoff and regular issue number before choosing the next inclusive interval. Keep the publication window, generation timestamp and preprint version dates separate. See [AGENTS.md](AGENTS.md) for the editorial workflow.

### 1. Assemble candidates

```powershell
python -B scripts/assemble_bulletin_week.py --start-date 2026-12-13 --end-date 2026-12-19 --fetch
```

The [assembly command](scripts/assemble_bulletin_week.py) accepts one input mode at a time.

| Mode | Input | Default deduplication history |
| --- | --- | --- |
| `--fetch` | Publisher sites, Europe PMC, PubMed, bioRxiv and arXiv | All regular corpora before the start date |
| `--replay-dir` | An existing local run archive, offline | All regular corpora before the start date |
| `--inputs` | One or more JSONL files in priority order | Previous issue |

Use `--history-weeks` to change the lookback. Live collection writes candidates to `getfiles/` and caches responses in `tmps/pipeline_YYYYMMDD/` by default. Use `--output-dir` for a separate trial. The evaluation command reads the dated corpus in `getfiles/`.

Review query intervals, page counts, errors and date evidence in `source_audit_YYYY-MM-DD.json`. Timeouts, access restrictions and indexing delays can leave gaps. Check first online dates, article types, `same_title_candidates` and `historical_abstract_rechecks` before evaluation. Pass prior decisions for the same interval via `--decisions`. See `date_range` and `verified_date_and_type_exclusions` in the [issue 040 quality record](getfiles/quality_2026-12-12.json).

### 2. Enrich, evaluate and resume

**This command calls a model and may incur charges.** Set `DEEPSEEK_API_KEY` in a local `.env` file and keep credentials out of Git. The weekly runner uses DeepSeek and accepts `--model` and `--workers`. See [LLM_eval/config.py](LLM_eval/config.py) for standalone provider settings.

```powershell
python -B scripts/process_bulletin_week.py --start-date 2026-12-13 --date 2026-12-19
```

The [weekly runner](scripts/process_bulletin_week.py) enriches source metadata, normalizes affiliations against ROR, then evaluates the papers. Repeat the command after an interruption. Reuse requires matching publication identity, model inputs, model and evaluation code signature. Older unsigned records may trigger a full reevaluation. An incomplete batch leaves the last complete result intact.

### 3. Generate the report and stage charts

Replace the two Chinese placeholders with the subject or method and the main finding. The first command writes the dated Markdown report and histogram. The second stages and checks the map, pie chart and histogram under `staged/Imgs/visulize_img/` in the run directory.

```powershell
python -B scripts/finalize_bulletin_report.py --start-date 2026-12-13 --date 2026-12-19 --issue 41 --theme-line1 "研究对象或方法" --theme-line2 "主要发现" --run-dir tmps/pipeline_20261219
python -B scripts/weekly_maps.py --date 2026-12-19 --run-dir tmps/pipeline_20261219
```

Before publication, verify the recommendation counts against the article cards, review missing abstracts, and reconcile chart and table populations. Copy approved chart assets to the corresponding paths in `Imgs/`. Prepare the [dated cover](scripts/compose_bulletin_covers.py) separately following the project instructions.

### 4. Check the database and preview the site

This command prints the import plan. Removing `--dry-run` backs up and updates the full and slim databases.

```powershell
python -B scripts/update_bulletin_database.py --through-date 2026-12-19 --dry-run
```

Build a separate preview. When the full database is available, the builder generates a slim copy for the output directory. Change `--directory docs` in the local server command to `--directory tmps/site_preview` to inspect it.

```powershell
python -B scripts/build_pages.py --input-dir LLM_Results --output-dir tmps/site_preview
```

The published site uses `docs/`. The [GitHub Pages workflow](.github/workflows/pages.yml) builds and deploys on pushes to `main` or manual dispatch. Collection, evaluation and local previews do not push changes.

## Conference coverage

Start from **all accepted papers** across the official tracks. Collect author IDs, bylines and affiliations once for the full conference. Derive the neuroscience subset by joining final selection IDs to that same snapshot. Report both populations side by side, including missing data, distinct profiles, author–paper pairs, country maps and rankings. Keep conditional decisions separate. See the [conference workflow](scripts/conference/README.md#双范围统计) and [NeurIPS 2026](LLM_Results/report_20261205_specialissue.md).

## Sources and counting rules

- **Journals.** The [source list](scripts/supplement_bulletin_sources.py) includes Nature journals, Science, Science Advances, Cell Press titles, PNAS, Brain, eLife and PLOS. Nature Communications coverage uses biological and health science subject pages. PubMed and Europe PMC matches are checked against journal names and aliases.
- **Preprints.** [arXiv](scripts/fetch_bulletin_arxiv.py) covers initial submissions and visible revisions in `q-bio.NC`, `q-bio.TO`, `q-bio.MN`, `q-bio.BM` and `q-bio.QM`. Atom exposes the latest visible version at query time. [bioRxiv](scripts/supplement_biorxiv_week.py) paginates the neuroscience category and selects the latest verified posting per DOI within the interval.
- **Identity.** Journal matches use DOI and PMID. Preprint identities include versions. Similar titles are flagged for review. See [paper_identity.py](src/paper_identity.py) and [weekly_collection.py](src/weekly_collection.py).
- **Scoring.** [Scoring rules](LLM_eval/StructuredPrompt.py) distinguish original research and reviews. Results record `scoring_rubric` and `rubric_source`. Weekly score and geography charts exclude `域外局限`. Each paper counts once per region, so international collaborations can make the regional total exceed the number of located papers.

## Maintenance and development

| Task | Entry points |
| --- | --- |
| Recover missing abstracts | [Audit](scripts/audit_bulletin_abstracts.py) · [Source recovery](scripts/recover_bulletin_abstracts.py) · [Reevaluation](scripts/reevaluate_recovered_abstracts.py) |
| Inspect affiliation evidence | [Matcher](src/affiliation_matcher.py) · [Manual overrides](data/affiliation_overrides.json) · [ROR manifest](data/RORIndexManifest.json) · [City data manifest](data/world_cities.manifest.json) |
| Adjust collection and caching | [Standalone crawler](src/main.py) · [Journal aliases](src/journal_identity.py) · [Evaluation signatures](src/evaluation_cache.py) · [File I/O](src/weekly_io.py) |
| Verify publication outputs | [Site builder](scripts/build_pages.py) · [Database importer](scripts/update_bulletin_database.py) · [Historical validation](scripts/validate_historical_abstracts.py) |

Inspect standalone options and run the offline regression suite.

```powershell
python -B src/main.py --help
python -B LLM_eval/main.py --help
```

```powershell
python -B -m pytest -q -p no:cacheprovider tests
```

Development uses AI-assisted tools. Issue reports are welcome with reproduction steps, affected issue dates and examples free of credentials. Check source evidence and regression tests before contributing changes. See [GNU GPL v3](LICENSE) for the code license.
