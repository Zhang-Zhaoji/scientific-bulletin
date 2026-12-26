# 会议原始数据采集

从仓库根目录运行。需要 Python 3.11 或更新版本。ICLR 入口另外需要 `duckdb`。

## NeurIPS 2026

```powershell
python -B scripts/conference/fetch_neurips.py --run-dir tmps/neurips2026_fetch --output tmps/neurips2026_fetch/papers.jsonl
```

入口从 [NeurIPS 官方日程](https://neurips.cc/static/virtual/data/neurips-2026-orals-posters.json)和[官方摘要列表](https://neurips.cc/static/virtual/data/neurips-2026-abstracts.json)各取一份快照，保存原始响应及 SHA-256。日程报告后续页或总条数不一致时停止。按 OpenReview 论坛 ID 合并同篇论文的不同展示场次，缺失论坛 ID 时使用规范化题名及有序作者名单，无法唯一关联到论坛时保留独立记录。ID 采用首选官方事件 ID，作者和机构取其官方日程记录。机构字段保留来源名称，国家及地区留待机构核验后填入。

现有缓存位于 `tmps/neurips2026_initial`，传入该目录并加 `--offline` 即可复跑。该缓存给出 9,275 条活动记录和 9,108 篇去重后的日程论文。此数量由日程来源决定。

## ICLR 2027

```powershell
python -B scripts/conference/fetch_iclr.py --run-dir tmps/iclr2027_fetch --output tmps/iclr2027_fetch/papers.jsonl
```

入口从 [Hugging Face 公开 OpenReview 快照](https://huggingface.co/datasets/nielsr/iclr-2027-reviews/tree/8d94772af773e1a3ec1ab4736a8192954e797f4c)下载投稿与论坛记录两个 Parquet 文件。默认固定在 `8d94772af773e1a3ec1ab4736a8192954e797f4c`，允许使用 `--revision` 指定完整 SHA。投稿按 ID 去重，决定从 `kind=decision` 的公开记录提取。一个论坛存在多条非空决定时，优先用最近修改、其次最近创建的决定，仍同一时间时用记录 ID 和内容稳定排序。未匹配到公开决定的投稿保留，状态和决定单独存放。作者、机构和国家及地区字段为空。

传入现有缓存 `tmps/iclr2027` 并加 `--offline` 即可复跑。离线读取同目录的 `sha` 核对版本。该缓存给出 42,762 篇唯一投稿，其中 10,876 篇 Accept，19 篇 Conditional Accept。

## 统一输出

每行一篇，包含 `id`、`title`、`abstract`、`primary_area`、`track`、`status`、`decision`、`url`、`authors`、`institutions`、`countries`。前三个署名和地理字段均为字符串数组，即 `authors`、`institutions` 和 `countries`。历史中间数据可继续用 `sources.py` 转成同一格式。

联网采集在运行目录保存响应状态及哈希。离线运行计算同样的文件哈希并另存为 `*.offline.json`。保留运行目录即可从相同字节复跑解析。
