# 神经科学快讯

[English](README.md) · **中文** · [在线阅读](https://zhang-zhaoji.github.io/scientific-bulletin/) · [常规周报与专题](LLM_Results/) · [报告录像与来源](resources/README.md) · [知乎专栏](https://www.zhihu.com/column/c_2016331747525157941)

《神经科学快讯》每周从期刊和预印本中筛选神经科学相关研究。读者可以按领域浏览中文解读、打开原文、收藏论文，或用交互图表比较不同地区和期刊的研究分布。仓库同时保存了文献元数据、模型评估、来源审计和生成工具。

**截至 2026-12-12，本地首页收录 40 期常规周报和 8 期专题。** 专题不占常规期号。以下数据来自第 040 期成稿，覆盖 12 月 6 日至 12 日，包含首尾两天。

| 阅读第 040 期 | 本期概况 |
| --- | --- |
| [多年多任务脑成像绘制同一个体的脑活动](LLM_Results/report_20261212.md) | 1,131 篇完成评估 |
| [推荐与资料完整性](getfiles/quality_2026-12-12.json) | 268 篇深度解读，259 篇简要提及 |
| [地区分布数据](Imgs/visulize_img/globalHeatmap/2026-12-12_heatmap.data.json) | 575 篇进入评分统计，其中 481 篇可定位 |
| [来源记录与访问限制](getfiles/source_audit_2026-12-12.json) | 5 篇摘要不足，其中 3 篇入选周报，相关评价仅供初筛 |

## 阅读与搜索

直接打开上面的 Markdown 周报即可阅读。要使用搜索、收藏和统计看板，在仓库根目录启动本地服务。预览已有网页只需 Python，无需配置模型或下载完整数据库。

```powershell
python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

打开 [首页](http://127.0.0.1:8765/)、[搜索](http://127.0.0.1:8765/search.html) 或 [统计看板](http://127.0.0.1:8765/dashboard.html)。按 `Ctrl+C` 停止服务。

- 搜索索引包括中英文标题、摘要前 160 个字符、期刊和分类，也包含会议记录及未入选正文的论文。部分中文词可能漏检，建议同时尝试英文关键词。
- 收藏保存在当前浏览器，可导出为 Markdown。看板通过 HTTP 加载精简数据库。遇到旧统计时，可单独清除本站 IndexedDB 中的 `slim_db_cache`，保留收藏所在的 `localStorage`。
- 模型分数用于编辑筛选。核对研究结论时请查阅原文，尤其留意预印本版本和“输入资料不足”提示。

## 维护环境

以下命令在仓库根目录执行。建议使用 Python 3.11 或更高版本及独立虚拟环境。运行测试还需安装 pytest。

```powershell
python -m pip install -r requirements.txt
python -m pip install pytest
```

完整数据库 [data/literature.db](data/literature.db) 由 Git LFS 管理。已有克隆需要完整库时，先安装 Git LFS，再运行以下命令。网页使用的 [精简数据库](docs/assets/data/literature_slim.db) 随 Git 保存。

```powershell
git lfs install
git lfs pull
```

## 离线核验与回放

**核验已有图表**。以下命令只读，优先检查运行目录中的暂存图，找不到该期暂存图时检查正式图。它会核对已有评估、周报中的统计表、地图与饼图数据，并检查评分图文件能否正常解码。

```powershell
python -B scripts/weekly_maps.py --date 2026-12-12 --run-dir tmps/check_040 --validate-only
```

**重放来源筛选**。以下命令需要当期 `tmps/pipeline_20261212/` 中的本地缓存。`tmps/` 不随 Git 分发，只有仓库文件时可使用上面的只读核验。

```powershell
python -B scripts/assemble_bulletin_week.py --start-date 2026-12-06 --end-date 2026-12-12 --replay-dir tmps/pipeline_20261212 --decisions getfiles/quality_2026-12-12.json --output-dir tmps/replay_040
```

回放从 `network_live/` 重新解析 PubMed 和 arXiv 响应，读取 `indexes/` 和 `biorxiv/` 的来源快照与审计，复用当期已核验的排除决定。输出目录中会生成候选 JSONL、来源审计和数量汇总。再次实验时使用新目录。回放不会调用模型、入库或重写成稿。

第 040 期迁移回放得到 **1,137 条候选**。与成稿共有 1,126 条，题名和日期一致。其余差异为新增 8 个 arXiv 修订版本和 3 条与其他发表形式同名的候选，剔除 5 条误归入 Cell Reports 的记录。这些新增候选仍需审核和评估。

## 生成新一期

示例使用第 041 期的日期窗口。实际运行时先核对上一期截止日、本期起止日和常规期号。来源日期、报告生成时间和预印本版本日期分别记录。完整工作约定见 [AGENTS.md](AGENTS.md)。

### 1. 组装候选文献

```powershell
python -B scripts/assemble_bulletin_week.py --start-date 2026-12-13 --end-date 2026-12-19 --fetch
```

[组装入口](scripts/assemble_bulletin_week.py) 有三种互斥模式。

| 参数 | 输入 | 默认查重范围 |
| --- | --- | --- |
| `--fetch` | 联网抓取期刊官网、Europe PMC、PubMed、bioRxiv、arXiv | 本期开始前的所有常规语料 |
| `--replay-dir` | 读取已有运行目录，离线回放 | 同上 |
| `--inputs` | 按优先级传入一个或多个 JSONL 文件 | 上一期 |

使用 `--history-weeks` 调整查重范围。联网抓取默认把候选写入 `getfiles/`，缓存写入 `tmps/pipeline_YYYYMMDD/`。试跑可指定 `--output-dir`。后续评估固定读取 `getfiles/` 中对应日期的语料。

在评估前检查 `source_audit_YYYY-MM-DD.json` 的查询范围、返回总数、分页、访问错误和日期证据。超时、拒绝访问和索引延迟都可能造成遗漏。复核首次在线日期、出版栏目、`same_title_candidates` 和 `historical_abstract_rechecks`。已有决策可通过 `--decisions` 传入，格式参考[第 040 期质量记录](getfiles/quality_2026-12-12.json)中的 `date_range` 和 `verified_date_and_type_exclusions`。

### 2. 富集、评分与断点续跑

**这一步会调用模型，可能产生费用。** 在本地 `.env` 中设置 `DEEPSEEK_API_KEY`，切勿提交密钥。周报入口使用 DeepSeek，可通过 `--model` 和 `--workers` 调整模型和并发数。单独调用模型时的提供商配置见 [LLM_eval/config.py](LLM_eval/config.py)。

```powershell
python -B scripts/process_bulletin_week.py --start-date 2026-12-13 --date 2026-12-19
```

[处理入口](scripts/process_bulletin_week.py) 依次执行来源富集、ROR 机构规范化和模型评估。中断后可重复运行同一命令。只有论文身份、评估输入、模型和评估代码签名都匹配的记录才会复用。旧版无签名记录再次运行时可能触发整期重评。未完成的批次不会替换上次完整评估。

### 3. 生成报告并暂存图表

阅读本期精选文献后，将示例中的两个主题占位词替换为研究对象和主要发现。第一条命令写入正式 Markdown 和评分直方图，第二条命令把核验后的地图、饼图和评分图放在运行目录的 `staged/Imgs/visulize_img/` 下。

```powershell
python -B scripts/finalize_bulletin_report.py --start-date 2026-12-13 --date 2026-12-19 --issue 41 --theme-line1 "研究对象或方法" --theme-line2 "主要发现" --run-dir tmps/pipeline_20261219
python -B scripts/weekly_maps.py --date 2026-12-19 --run-dir tmps/pipeline_20261219
```

发布前检查推荐计数与正文、摘要缺失清单、地区表及图表口径。核验后将暂存产物同步至 `Imgs/` 对应位置。封面按 [封面合成脚本](scripts/compose_bulletin_covers.py) 与项目约定单独制作。

### 4. 检查数据库与网站

以下命令只打印入库计划。确认后移除 `--dry-run` 才会备份并更新完整库与精简库。

```powershell
python -B scripts/update_bulletin_database.py --through-date 2026-12-19 --dry-run
```

在独立目录构建网站预览。若完整库存在，构建过程会为输出目录生成精简库。预览时把本地服务的 `--directory docs` 改为 `--directory tmps/site_preview`。

```powershell
python -B scripts/build_pages.py --input-dir LLM_Results --output-dir tmps/site_preview
```

正式站点使用 `docs/`。[GitHub Pages 工作流](.github/workflows/pages.yml) 在推送到 `main` 或手动触发时构建并部署网站。抓取、评估和本地预览均不会自动推送。

## 会议专题与作者统计

以[NeurIPS 2026 终稿](LLM_Results/report_20261205_specialissue.md)为基准，先采集各正式轨道的**全部录用论文**和署名信息，再按最终入选论文 ID 从同一数据集提取神经科学子集。两组并列报告论文、作者档案、作者—论文人次、机构和地区覆盖率、地图与排名。条件录用另列。详见[双范围统计与验收](scripts/conference/README.md#双范围统计)。

## 数据来源与统计口径

- **期刊**　[来源清单](scripts/supplement_bulletin_sources.py) 包含 Nature 系列、Science、Science Advances、Cell Press、PNAS、Brain、eLife、PLOS 等。Nature Communications 官网覆盖生物与健康栏目。PubMed 和 Europe PMC 按实际刊名与别名核验，检索词与发表刊名分别保存。
- **预印本**　[arXiv](scripts/fetch_bulletin_arxiv.py) 检索 `q-bio.NC`、`q-bio.TO`、`q-bio.MN`、`q-bio.BM`、`q-bio.QM` 的首次提交及可见修订。Atom 仅提供查询时最新可见版本。[bioRxiv](scripts/supplement_biorxiv_week.py) 按神经科学分类分页，周内同一 DOI 保留可核验的最新版本。
- **论文身份**　期刊论文优先核对 DOI 和 PMID，预印本保留版本。相似标题作为复核线索。规则见 [paper_identity.py](src/paper_identity.py) 和 [weekly_collection.py](src/weekly_collection.py)。
- **推荐等级**　[评分规则](LLM_eval/StructuredPrompt.py) 区分原创研究和综述。评估记录保存 `scoring_rubric` 和 `rubric_source`。单期评分图与地区表排除“域外局限”。同篇文章在同一地区计一次，跨地区合作分别计入各地，因此地区计次之和可能大于可定位论文数。

## 数据维护与开发

| 任务 | 从这里开始 |
| --- | --- |
| 补查缺失摘要 | [审计](scripts/audit_bulletin_abstracts.py) · [来源补查](scripts/recover_bulletin_abstracts.py) · [复评](scripts/reevaluate_recovered_abstracts.py) |
| 查阅历史作者与机构证据 | [匹配规则](src/affiliation_matcher.py) · [人工覆盖](data/affiliation_overrides.json) · [ROR 来源](data/RORIndexManifest.json) · [城市数据来源](data/world_cities.manifest.json) |
| 调整抓取与缓存 | [独立爬虫入口](src/main.py) · [期刊别名](src/journal_identity.py) · [断点签名](src/evaluation_cache.py) · [文件读写](src/weekly_io.py) |
| 核对网页与入库 | [网页构建](scripts/build_pages.py) · [数据库更新](scripts/update_bulletin_database.py) · [历史数据校验](scripts/validate_historical_abstracts.py) |

<details>
<summary>历史作者、机构与城市索引维护记录（2026-10-08）</summary>

以下记录对应当时的 30 期基线。部分命令依赖历史缓存或会更改数据库及网页，复现前请核对输入路径、备份和写入范围。

单位识别使用原始作者单位文本；缺失单位不会按姓名、邮箱域名或共同作者推断。`src/affiliation_matcher.py` 保留完整名称、多个单位和各自的地区证据，拒绝地区冲突、歧义缩写及关键地名不同的模糊匹配。匹配分数表示字符串相似度，不表示正确概率。

人工补充统一写入 `data/affiliation_overrides.json`，每个条目包含官方 ROR ID、名称、别名、位置、来源和核验日期。学院或校区映射到上级组织时，额外填写 `parent_aliases` 和 `parent_mapping_source`；原始单位名称仍保留在 `affiliation_resolution` 中。这样更新 ROR 快照时可以保留独立的人工核验记录。

```bash
# 统计来源缺失、单位/地区覆盖和未解决的原始文本
python scripts/audit_affiliation_matching.py --input getfiles/all_papers_2026-10-04_enriched.jsonl --output tmps/affiliation_audit.json

# 明确选定已重新识别的语料，备份后更新完整及网页数据库中的单位/地区链接
python scripts/refresh_bulletin_affiliations.py --input getfiles/all_papers_2026-10-04_enriched_ror_refined.jsonl --run-dir tmps/affiliation_refresh
```

回填保留文章 ID、日期、评分及未选中文章的链接。`institutions.ror_id` 区分同名机构，`article_author_institutions` 保存每篇论文的作者与单位关系及来源证据。只回填部分论文时，跨期共享作者的旧全局单位链接会保留；论文级关系以新表为准。统计识别率时需区分“作者是否有单位文本”和“已有文本的匹配覆盖率”，并单独检查误匹配。

2026-10-08 已按原始发表记录回填 30 期常规周报。完整作者名单优先使用 PubMed/Europe PMC；预印本保留原始版本名单，只为唯一对应的作者补入明确单位或 ORCID。arXiv HTML 仅接受显式作者单位标记。旧作者档案、未经核验的 ORCID 和计量指标存入 `legacy_*` 字段；缺失或歧义不填猜测值。逐期覆盖率及未解决项见 `getfiles/historical_author_audit_2026-10-08.json` 和 `getfiles/affiliation_review_queue_2026-10-08.jsonl`。

官方 ROR 数据包的来源、校验值和版本记在 `data/RORIndexManifest.json`，转换入口为 `scripts/rebuild_ror_index.py`。同名及同别名的多个实体分别保留，历史机构保留 inactive 记录，排除 withdrawn 记录。人工校验仍独立保存在覆盖文件中。

城市证据使用独立的 `data/world_cities.db`，由 GeoNames `cities500`、州省字典及美国/德国邮编表构建。出处、SHA-256、覆盖范围及 CC BY 4.0 授权记录在 `data/world_cities.manifest.json`。`AffiliationMatcher` 会从独立地址片段提取城市，以国家和州省约束同名候选；机构名称中的地名不会直接当作地址。城市、机构识别状态分别保存，邮编冲突和异常格式写入 `geography_warnings`，原始地址保持不变。城市坐标不表示机构建筑地址，较小村镇可能不在该城市集合中。

城市别名也包含机场代码及旧地名，因此不能把所有短词当作城市。无独立国家/州省证据的三字母短词、公司后缀、电话/邮箱片段、街道名和组织名称的逗号片段会排除。完整州名后的邮编用于约束城市；作者 ORCID、通讯说明等尾注不会吞掉前面的国家信息。`NYU` 不会因城市别名被定位到缅甸，`17 Queen Square` 不会被定位到加拿大居民点。

索引有 252 个国家/地区代码，其中 246 个有城市记录，共 236,014 个居民点；代码表包含属地和历史代码。邮编一致性检查目前仅覆盖美国和德国。实际文献覆盖按 30 期的数据库论文身份去重，再按非空单位/地址片段去重；统计入口为 `scripts/audit_city_rewrite.py`，结果和待核验地址分别写入 `getfiles/city_rule_rewrite_audit_2026-10-08.json` 与 `getfiles/geography_review_queue_2026-10-08.jsonl`。识别覆盖率不等于正确率，也不等于门牌地址的验证率。

2026-10-08 已将城市规则写回全部 30 期、完整/网页数据库及历史图表。14,121 篇去重论文中 11,926 篇取得国家/地区信息（84.456%），覆盖 175 个国家/地区；66,150 条不同单位/地址文本中 65,370 条取得国家信息（98.821%，较城市规则应用前净增 83 条），53,493 条取得城市信息（80.866%）。458 条地址保留地理冲突或邮编警告，歧义不强行选择，未调用 LLM。

```bash
# 从下载的官方数据包重建离线索引
python scripts/build_city_index.py --source-dir tmps/city_lookup_20261008

# 启动本机可搜索地图：http://127.0.0.1:8786/
python scripts/serve_city_lookup.py --port 8786

# 为未解决单位地址核验城市，并生成去重后的 LLM 待复核输入（不会调用模型）
python scripts/audit_city_enrichment.py
```

LLM 适合从复杂地址提取候选城市或单位片段，并复核歧义与冲突。`tmps/city_lookup_20261008/llm_review_inputs.jsonl` 保存原文、来源、城市候选和约束提示词。模型建议必须再次经过本地城市库/ROR 或原始来源验证，不直接写库；没有原始单位信息时保留缺失值。

```bash
# 使用已缓存的原始来源生成历史补全阶段文件
python scripts/backfill_historical_authors.py --run-dir tmps/affiliation_history_20261008

# 仅按更新后的 ROR/城市规则重跑已有阶段文件，保留作者来源及原评分
python scripts/backfill_historical_authors.py --run-dir tmps/affiliation_history_20261008 --refine-only

# 核对阶段结果后应用；再次核验来源时可用 --from-backups 保留原始基线
python scripts/backfill_historical_authors.py --run-dir tmps/affiliation_history_20261008 --apply
python scripts/refresh_bulletin_affiliations.py --input tmps/affiliation_history_20261008/all_refined.jsonl --run-dir tmps/affiliation_history_20261008/database_refresh
python scripts/refresh_historical_reports.py --run-dir tmps/affiliation_history_20261008
python scripts/audit_historical_authors.py --run-dir tmps/affiliation_history_20261008
python scripts/build_pages.py --input-dir LLM_Results --output-dir docs
```

</details>

查看独立组件的参数并运行离线回归测试。

```powershell
python -B src/main.py --help
python -B LLM_eval/main.py --help
```

```powershell
python -B -m pytest -q -p no:cacheprovider tests
```

项目开发使用了 AI 辅助工具。欢迎在 Issue 中提供复现步骤、相关期号和不含密钥的样例。提交修改前请核对数据来源和测试结果。代码许可见 [GNU GPL v3](LICENSE)。
