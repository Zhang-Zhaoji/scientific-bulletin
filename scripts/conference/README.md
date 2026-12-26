# 会议专题工作流

## 发布基准

以 2026-12-05 NeurIPS 终稿（提交 93a5d7c）为基准。该期三轨 8,999 篇，短标签和疑难摘要复核后 378 篇进入专题，241 篇直接相关，137 篇脑启发或方法迁移。相关性 A/B/C/X 与周报科学评分独立。311 篇获分，分类后未评分的论文仍有卡片。8 篇导读和 12 篇分方向选读属于编辑选择，不设固定比例。

1. 各会议独立采集。保存快照、时间、查询参数、分页、HTTP 错误和总数。会议事件按论坛 ID 去重，缺 ID 时核对规范标题和作者。核对轨道、决定、条件录用、撤稿、重复展示及未覆盖记录。工作坊单列。不得把空接口当零篇。
2. 全量标题做短标签，关键词只辅助。复核含糊标题及候选摘要，保存未选原因、原 ID 和标签。方法迁移必须给出神经科学对象、可迁移步骤和限制，纯通用视觉、机器人、医学或仅借用神经术语的论文剔除。复核初筛之外的漏检和原入选中的误收。
3. 按主要问题归一到八个方向，交叉标签可多选。动物行为、姿态与形态；神经记录、解码与动力学；脑电、脑磁与脑机接口；脑影像、连接组与神经病学；神经回路与计算模型；认知、感知与行为实验；脑启发计算与神经形态；影像、姿态与实验方法迁移。二级领域复用周报分类，按实际出现的方向展示，避免空章和重复计数。
4. 核对来源、标题、摘要、模型和量表版本，复用匹配的评估，新增或输入变化才运行周报分域评分及详评。缺摘要保留提示。单独展示会议原始评分、分歧、可用时的置信度和决定。先测小样本成本，再决定是否摘要综合评议。不得将审稿意见输入独立周报评分，不能跨会议直接换算分数。
5. 分别统计全会议和神经科学子集。标明作者机构证据、覆盖分母、无法定位数和跨国重复口径。拒绝用个人现职猜测论文署名。无法核实时给出缺口和可复查的替代统计。校验评分分布与已评分卡片数。
6. 生成独立特刊封面、概览、方向统计、专题导读、完整论文卡、分方向选读、工作坊线索、覆盖说明和按方向可折叠索引。导读说明实验、可复用之处、关键限制与来源。校验卡片与索引 ID 一一对应、锚点、图片、数据链接、网页和知乎分稿。保留原始数据与评估，临时文件放 tmps，未经授权不推送。

## 双范围统计

1. 先建立每届正式录用清单，保留会议、年份、轨道、稳定论文 ID、题名、摘要、决定、来源 URL、版本和时间。报告官方总数、已取得数和差额。去重重复展示。条件录用单列，决定转正后再按新快照纳入。全会作者任务独立于专题筛选和模型评估。
2. 对全量录用论文逐篇保存有序署名、官方作者 ID、论文署名单位、机构规范名与 ROR ID、地区、来源和核验状态。先查批量官方快照，补查缺项时按 ID 复用档案。作者现职、预印本署名和档案履历分别标注，不代填正式署名。跨平台 ID 带来源，不能仅按姓名合并。
3. 专题集合必须是录用集合的子集。按会议和论文 ID 从同一全量表筛出，保留全部专题卡片。全会、专题均列论文总数、全部/部分/不可定位论文、缺署名论文、至少一位可定位论文、地区数、作者档案数、规范化姓名数、作者—论文人次及其中可定位、单位空缺、单位无法定位的人次。身份未知不按零人处理。
4. 同一地区分别按论文 ID、作者档案 ID、二者组合去重。多地区署名在各地各计一次。两组各生成地图、论文与作者双榜、全地区 CSV，报告机构标准化版本和歧义。无证据时标为未完成，不生成零值排名。检查全会与子集 ID、地区计数、地图和表格一致。
5. 回归基准为 NeurIPS 2026 三轨 8,999 篇、专题 378 篇，至少一人可定位 8,483 / 357 篇，地区 86 / 41，作者档案 36,838 / 2,019，作者—论文人次 49,379 / 2,143。以上数字只用于该届验收。

ICLR 2027 快照中 10,876 篇 Accept，另 19 篇 Conditional Accept，专题 237 篇。使用 `python -B scripts/conference/researchers.py --seed-iclr` 独立建立全会待查队列，不需要先导入 NeurIPS 或运行专题筛选。使用 `python -B scripts/conference/coverage.py` 检查全会和子集覆盖。

## ICLR 2027 复跑

[会议独立采集与统一格式](FETCH.md)。ICLR 用 tmps/iclr2027 作运行目录，NeurIPS 的原始解析包含非三轨记录，须再按终稿口径限定三轨。原始 Parquet 不随仓库提交。ICLR 2027 的首版 screen.jsonl 保存 10,895 篇含条件录用记录和关键词标记，evaluations.jsonl 保存 467 篇历史评估。勿用旧候选数替代终稿。采集换版时重新核对源 ID、摘要和决定，并换用空的运行目录，避免沿用旧快照缓存。

从已提交的筛选、评估和图表重建文章及网页，无需模型或临时目录原始响应。需要 Python 环境中的 matplotlib、Pillow、markdown、beautifulsoup4 和中文字体。

```powershell
python -B scripts/conference/build_iclr.py
python -B scripts/build_pages.py --input-dir LLM_Results --output-dir tmps/iclr2027/site
python -B scripts/conference/validate_iclr.py
python -B scripts/conference/validate_iclr.py --apply
```

重新分析固定快照时依序执行下列入口，模型阶段产生费用。先复核 2027 专用的排除项、编辑选读和数据版本。更新快照或换届后需相应更新原始筛查文件、人工复核表、来源说明、统计断言及本期编辑稿。

```powershell
python -B scripts/conference/fetch_iclr.py --run-dir tmps/iclr2027 --output tmps/iclr2027/papers.jsonl
python -B scripts/conference/screen_iclr.py
python -B scripts/conference/curate_iclr.py
python -B scripts/conference/evaluate.py --apply
python -B scripts/conference/review_scores.py
python -B scripts/conference/review_meta.py
python -B scripts/conference/sources_iclr_coverage.py
```

核对 tmps/iclr2027/review 下的 section.md 和 cost.md 后，分别同步到 getfiles/iclr2027/review_section.md 与 review_cost.md。geo_section.md 为编辑核对的地理覆盖说明。render.py 提供会议共用的卡片、图表和索引，build_iclr.py 维护本期导读、统计及来源说明。selection.jsonl 和 selected_evaluations.jsonl 是最终论文集，screening_audit.jsonl 保存每篇明确录用论文的短标签、候选摘要复核与编辑去留依据。审稿资料永不送入周报评分。

### 完整正式评审分析

当前发布卡片读取 full_reviews.jsonl。使用固定快照的 notes.parquet，先运行 review_scores.py，再用 python -B scripts/conference/review_full.py 读取每篇的全部正式评审字段及综合评议，按 ID、评审份数和原始评分逐项核对后生成模型分析。调用按模型、提示和全文哈希复用。review_meta.py 与 meta.jsonl 保留作早期成本对照，不覆盖独立的周报分。换快照后重新核对样本量、成本和署名状态。

## 研究者缓存和评审精简

在仓库根目录运行。data/researchers.db 是本地可重建缓存，独立于周报库，不提交个人档案。NeurIPS 站内编号限定在当届，OpenReview 只接收公开的 ~ 标识，不按姓名合并。bylines 保留每篇署名，evidence 保留论文级机构证据，careers 仅作按时间核验的线索。

```powershell
python -B scripts/conference/researchers.py --seed tmps/neurips2026_initial/all_tracks_geo/paper_author_geography.jsonl
python -B scripts/conference/researchers.py --requests 10
```

单进程、按需启动，第二条命令最多查询 10 次。成功记录复用，作者档案 180 天后可刷新。每次请求至少间隔 5 秒，429 退出本轮并持久化源级退避（60 秒起，优先更长的 Retry-After）。缺失一周后复查。不会自动创建后台计划。

固定版本快照只需 sha、subs.parquet、reviews.parquet 和 decisions_meta.parquet。后者保留决定、综合评议和无法从正式评审表恢复的原始评审。联网时临时下载完整 notes.parquet，逐条核对后仅保留精简结果及来源记录。旧目录里的完整文件不会自动删除。joined.parquet 是可重建的中间结果。完整论坛讨论若另做作者回复分析，需要重新取得同一版本。用 python -B scripts/conference/review_full.py --verify-only 核对已有模型输入签名，无需调用模型。
