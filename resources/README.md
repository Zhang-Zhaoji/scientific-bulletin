# Resources · 神经科学与生物学报告录像

[本地网页](../docs/resources.html)收录已有录像入口的学术报告、课程和方法工作坊。只链接原站，支持按播放平台筛选。主办机构、发现来源和视频托管平台分开记录。例如，法兰西公学院通过 RSS 发布条目，讲座页提供独立音频，首批入选的法兰西公学院视频由 YouTube 托管。

## 每周选编

[首期短文](digests/2026-12-23.md)使用 2026-11-24 至 2026-12-23 的 30 天窗口。常规更新按周采集，建议保留几天重叠，补录延迟发布的录像。

```powershell
python -m pip install yt-dlp
python -B scripts/resource_digest.py --fetch --days 7 --end 2026-12-23 --run-dir tmps/resources_week_example
```

- 将 `--days` 改成 30 即可做滚动月选。运行目录必须为新目录。抓取结果与审计各存一份，`ranked.json` 保留逐条分数、分项、分类与排除原因，`review.json` 附候选介绍，`summary.json` 记录统计和入选链接。原始说明供内部核对，不随网页发布。
- 脚本先按标题和说明判断主题。排除预告、短于五分钟和缺乏生命科学依据的条目，保留待复核记录。优先分由主题相关性（35）、类型（15）、主题资料（20）、讲者资料（20）与近期性（10）相加。80 分起优先，60 分起备选。该分数只用于安排编辑次序，资料多的报告通常更占优势，不能反映科学结论或讲者水平。
- Codex 每周任务负责查证新讲者和写中文导读。单独执行 Python 时，脚本只从已核验的正式目录组稿，新记录先进入复核清单。核对主办方和讲者机构网页，加入 `bio`（一两句身份与研究方向）、`profile`（对应来源 URL）、`format`（研究报告、课程、工作坊或访谈）。不能把频道名当讲者。新机构可直接加入 `seeds.json` 的 `channels` 和 `focus`。
- 不加 `--fetch` 在原目录重跑可离线更新排名和短文。例如 `python -B scripts/resource_digest.py --run-dir tmps/resources_week_example --headline "本周学术录像精选" --lead "导语" --limit 6`。默认每个来源和每个主题最多两场，优先覆盖不同机构，按录像链接排除以往短文已选内容。核对 `digest.md` 后将定稿存为 `resources/digests/YYYY-MM-DD.md`，再按下方命令构建页面。正文中的“观看录像”链接用于跨期去重。
- 本地任务不向任何平台发文。网站构建离线读取正式目录和短文，无需请求 YouTube 或调用付费模型。

## 来源怎么用

| 来源 | 采集方式和适用范围 | 局限 |
| --- | --- | --- |
| [Berkeley Redwood](https://redwood.berkeley.edu/seminars/) | 读取研讨会列表的日期、讲者和 Recording 链接，适合理论神经科学 | 仅收有录像标记的条目。近期部分录像在 Internet Archive |
| [Simons Foundation](https://www.simonsfoundation.org/event-series/presidential-lectures-2026/) | 按年份读取 Presidential Lectures，标题关键词初筛后核对详情页的 VideoObject | 涵盖多个学科，关键词会漏检。年份和讲者须复核 |
| [Collège de France](https://www.college-de-france.fr/en/audio-video) | [英文 RSS](https://www.college-de-france.fr/en/audio-video-rss.xml) 选生物相关路径，确认有 Video 和讲座页的视频嵌入 | 只覆盖最新一批。英文网页可能是机器翻译，不能据此判断语音语言 |
| [NIH VideoCast](https://videocast.nih.gov/past-events) | 人工发现单场链接，将 watch/ 后的标识符加入 `seeds.json`，脚本核对标题、活动日期和点播标记 | 归档列表依赖动态加载。需排除待上线和内部场次，不使用播放器临时地址 |
| [Allen Institute](https://www.youtube.com/channel/UCGkP8eCPut_4mW-KEKKnzqw)、[Neuromatch](https://www.youtube.com/channel/UC4LoD4yNBuLKQwDOV6t-KPw)、[iBiology Science Stories](https://www.youtube.com/channel/UCIWTT30C_MXMgz1A_S81t2g) | 共配置 30 个频道。优先订阅频道 Atom，跳过 Shorts 并查视频页。也可在 `youtube` 列表添加具体视频 ID | 订阅仅覆盖近期上传，可能返回 503。缺失或未覆盖起点时，尝试通过 yt-dlp 读取公开 Videos 页前 30 条。自动取得的是视频发布日期，需另查报告日 |

[来源目录](sources.json)还包括人工选题入口。[World Wide](https://world-wide.org/comp-neuro/seminars) 适合跨实验室发现新讲者，[NWB](https://nwb.org/events/hck26-2026-janelia-ndrh/) 适合按议程挑选实操报告，[iBiology](https://www.ibiology.org/biology-topics/) 和 [EMBL](https://www.embl.org/ells/insight-lecture/) 适合补专题背景。中文方向保留了 [NeuReport 样例](https://www.bilibili.com/video/BV1ftFhzeEVP/)。首轮本机访问 World Wide 与 iBiology 官网时 TLS 连接失败，哔哩哔哩返回 412，未纳入自动采集。

## 单独运行采集器

建议每周采集，时间窗口重叠以补录迟到的回放。首次示例在仓库根目录运行，后续换用新目录。日期含首尾。

```powershell
python -B scripts/collect_resources.py --start 2026-09-25 --end 2026-12-23 --run-dir tmps/resources_example
```

1. 从 `audit.json` 检查请求、返回条数、错误和未确认录像。订阅源的返回数仅代表当前快照。抓取器不写站点，不保存视频或带临时凭证的播放器页面。
2. 从 `candidates.json` 查看候选，按 `watch` 和已发布记录对照，再按讲者、题名和报告日期查重。排除预告、欢迎会、主题无关和日期冲突的条目。核查讲座介绍、时长和播放入口。不同场次单独核验。
3. 将选中记录复制到 [recordings.json](recordings.json) 的 `talks`，保留原站 `url` 与录像 `watch`，填写 `zh`、`topic`、`speaker`、`note` 及本轮 `checked`。若查明报告日，将原发布日期保存在 `published`，把 `date` 改为报告日，`kind` 改为“报告”。导读标明问题与方法，避免从标题推断研究结果。
4. 离线构建和测试。常规 `scripts/build_pages.py` 也会构建本页。资料不进入论文库、评分、期号或周报计数。

```powershell
python -B -c "from pathlib import Path; from scripts.page_builder.resources import render_resources_page; render_resources_page(Path('docs'))"
python -B -m pytest -q tests/test_resources.py
```

## 首次选编记录

2026-12-23 选编批次覆盖 9 月 25 日至 12 月 23 日。Redwood 列表返回 315 行，Simons 年度列表 27 行，法兰西公学院 RSS 20 条，Neuromatch 15 条。Allen Institute 和 iBiology Science Stories 的订阅源在该批次返回 503。另检查 NIH 6 个活动页及 2 个指定 YouTube 视频。2 场 NIH 活动仍在等待回放，1 场 Simons 活动缺少可确认的录像元数据。合计 26 条候选，选入 14 场。首批中 4 场由 NIH 托管，1 场在 Internet Archive，9 场在 YouTube。

[Li Ye 的主办方活动页](https://www.simonsfoundation.org/events/energetics-of-integrating-the-brain-and-body/)标注 2026 年 10 月 7 日，[视频标题](https://www.youtube.com/watch?v=tonRKbC4_f4)写的是 2027 年，暂缓收录。以上是一次选编快照，重复运行时订阅内容、访问状态和回放可用性都可能改变。

## 扩展到 30 个频道后的复核

2026-12-23 的 30 天选编批次有 6 个 Atom 入口成功，24 个返回 503，后者均取得公开视频列表。13 个配置频道提供了 112 条日期符合的候选，另有两个单独指定的 YouTube 视频、6 条法兰西公学院课程和 2 场 NIH 报告。共 122 条，按本版规则初筛后保留 61 条，选出 7 场写成短文。不同采集路径可能对应相同播放平台。

公开列表有上限，OHBM 的 30 条结果全部集中在 12 月 20–21 日，不能声称完整覆盖全月。近似日期只用于粗筛，详细日期取自视频页。未遍历每个频道的直播归档或会员内容，也未下载、收听全部录像。
