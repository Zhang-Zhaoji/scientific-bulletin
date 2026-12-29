# ICLR 2027 公开预印本检索（2026-12-29）

本文件夹仅用于候选核验。请勿将公开预印本的署名当作匿名会议作者身份、正式署名或个人国籍。

基准为 12 月 20 日的 10,876 篇明确录用记录，含专题 237 篇。12 月 29 日撤稿标记 9 篇单列，不匹配。arXiv 元数据镜像 https://huggingface.co/datasets/labofsahil/arXiv-metadata-Dataset/tree/4a6b099c27e55ae2bdf4e1bc92398412c5cde59d 按重叠字节段读取，覆盖约 2503.05063 至 2612.41400 的现代编号，未搜索全部历史版本或改题论文。

coverage.csv 记录全会清单。neuro=1 为专题。标题和摘要经 NFKD、小写和去除非 ASCII 字母数字规范化，题名一致、摘要至少 200 个规范字符，RapidFuzz ratio 至少 92%，双向唯一且有作者才列为候选。exact 指规范摘要相同，close 指近似。explicit_iclr 仅指 comments 或 journal-ref 提及会议，不能证明录用。previous_pdf 为此前已人工核验版本。无匹配不表示未发布。
authors.csv 每个版本按署名位置一行，省略可能含邮箱的原始单位文字，保留规范机构、ROR 和地区。OpenAlex 以 arXiv DOI 查询，Semantic Scholar 用 arXiv ID。仅在标识符、标题、摘要相似度和整组署名顺序核对通过时附加各来源 ID。版本号来自镜像，第三方索引不保证对应同一版本。只采用与原始单位文字关联且有 ROR 的机构地区。Semantic Scholar 因 HTTP 429 未完成，缺少 ID 不代表无作者。
candidate_regions_all.csv 和 candidate_regions_neuro.csv 仅用于查看自动样本。各地区按论文和署名位置去重，多地区重复计入。不得作为全会或专题正式分布。validation.csv 是新增五篇前的版本一致样本，同一位置对比地区集合，空缺与不一致均保留。
[人工核验表](../preprint_affiliations/) 是独立的人工核验样本，优先于自动表，包含较早预印本版本，不能直接相加。两种表格均不用于推断 OpenReview 身份。

12 月 29 日按论坛 ID 复查 OpenReview，10,876 个标题均匹配，9 篇标为撤稿，均不在专题内，其余 10,867 篇未返回公开作者字段。全会自动匹配 4,002 篇，其中 3,628 篇至少有一个署名可定位。专题自动匹配 64 篇，其中 57 篇至少有一个署名可定位。
