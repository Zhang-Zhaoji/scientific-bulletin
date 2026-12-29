# Single-issue reading explorer

Regular report pages include an interactive reading navigator when the Markdown article titles can be matched unambiguously to one local evaluation corpus. Special issues retain their existing presentation. An unmatched or ambiguous corpus retains the existing PNG fallback.

- Both charts exclude `域外局限` and count each evaluation once by `primary_category`. Missing categories and scores are explicit groups.
- The default population includes all non-excluded evaluations; the alternate population includes only articles actually expanded in the Markdown body. The article index identifies entries available only at their source URL.
- Score histogram bins are `[0,1)` through `[9,10]`. Field-chart score bands are `<=7`, `>7 and <=9`, `>9`, and missing. These are score bands, not recommendation tiers.
- Cross-tags count once per article. The Chinese and English brain clouds share up to 80 tags from the 140 most frequent translated candidates. Both languages share a logarithmic teal-to-indigo scale based on the article counts of visible tags within the current scope. Only words appear in the SVG. The offscreen guide is used for placement only. Maintain the local dictionary in topic_terms.js. Both labels must fit and be unique. For repeated translations, the first fitting tag by frequency retains its own article count. Enter or Space selects the same source tag in either language. Charts and tags follow the selected population; clicks and dropdowns filter the article index while leaving the charts visible as reference.
- All script assets are local. The payload contains only public reading metadata; author/affiliation records and model internals are not embedded. The source filename and exact count tables are inspectable under “统计明细与来源”.

Normal `scripts/build_pages.py` builds use this feature automatically. To preview regular issues without rebuilding special issues or the database:

```powershell
python -B scripts/preview_issue_explorer.py --report report_20261107.md
# Omit --report to render all identity-aligned regular issues.
python -B -m unittest discover -s tests -p test_issue_explorer.py -v
python -B scripts/check_issue_explorer_browser.py --driver <local-chromedriver.exe>
```

Preview HTML, the per-issue audit, browser checks and screenshots are written to `tmps/issue_explorer_preview/`. Browser verification uses the actual local evaluation corpus to independently reconcile both charts, exercises filtering, pagination and body navigation, and checks a 390px viewport. It never writes to input Markdown, evaluation JSON or the database.

## 阅读导航整图和数据导出

“保存整图 PNG”和“复制整图”按当前阅读范围导出标题、全期指标、评分分布、领域分布及主题词。导出时先移除操作按钮、文章分页及统计明细，再重新测量高度。双语词云也可单独复制或保存为一张 PNG。文件名使用报告日期。单图保留独立复制功能。浏览器禁止剪贴板写入时回退为 PNG 下载。

文章明细、评分和领域 CSV 跟随阅读范围，机构 CSV 跟随地图选区。国家分布按全期的地区计次合计归一化，跨国合作在每个地区各计一次。CSV 使用带 BOM 的 UTF-8 编码。导出在浏览器内完成，无需上传数据。

## 作者证据缓存

在本地环境或项目的 .env 中设置 SEMANTIC_SCHOLAR_API_KEY 和 OPENALEX_API_KEY，也可用 BULLETIN_RESEARCH_ENV 指向共享的科研配置文件。相对路径以项目根目录为基准。环境变量优先，项目配置其次，共享配置最后。仅向对应来源发送该来源的密钥。不要提交 .env、SQLite 缓存或原始响应。

按需运行 python -B scripts/cache_author_metrics.py --fetch 400 --require-key --openalex-works 50 --openalex-profiles --export tmps/annotations.review.json 即可补查并暂存证据。--fetch 和 --openalex-works 分别限制本次待查标识符数，--openalex-profiles 补查已匹配通讯作者的档案。省略这些联网参数可以离线导出。默认数据库为 data/author_metrics.sqlite3。限流状态不计作零结果。检查导出的论文签名、来源与署名顺序后再更新 src/author_annotations.json 并刷新周报。此命令不会自动改写历史报告或推送网站。
