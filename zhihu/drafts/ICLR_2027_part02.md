# ICLR 2027 神经科学专题（2/2）

## 分方向选读


### 自由行为与姿态

- **FreeCAB｜连续自由活动中的三维姿态与 CA1 钙活动。** 58 个整理后的会话同步采集背侧 CA1 微型显微镜钙成像和多视角行为。在五种基线中，三维姿态作为编码输入都比二维位置取得更高的 Pearson 相关，但解释方差未一致改善，三维姿态也更难从神经活动解码。运动时位置解码更强，因此复用时适合按速度分层再比较模型。公开的审稿数据包包含对齐信号及处理后的姿态，原始多相机视频的覆盖范围见数据卡。 [原文](https://openreview.net/forum?id=X5SIoxj5CC) · [FreeCAB 数据卡](https://huggingface.co/datasets/anonymousfreecab/FreeCAB-Review)

- **sRP-SSM｜从小鼠神经记录和三维姿态提取共享动力学。** 球面潜状态结合跨模态证据，在自由活动小鼠的同步记录上改善跨模态检索、未来预测与关键点解码。作者还用起立片段检验神经到行为及姿态到神经频谱的预测。实数据摘要描述一只小鼠，复用时适合另做跨鼠划分并检查结果是否主要由起立等高信号动作驱动。 [原文](https://openreview.net/forum?id=HVz5y26OP3)

- **Modeling Fly Social Behavior｜从个体坐标系预测果蝇群体运动。** 模型为每只果蝇分别输入以自身为中心的感知线索，预测其相对运动，使交互由个体之间的反复响应产生。在 MABe22 果蝇轨迹上优于世界坐标系的表示，并用删减实验检查输入表征的贡献。准备迁移到小鼠时，可沿用两套坐标系对照，另测个体遮挡下视野和姿态估计误差。 [原文](https://openreview.net/forum?id=qoFdybfMUk) · [MABe22 数据](https://data.caltech.edu/records/rdsa8-rde65)

### 群体记录与跨动物迁移

- **Zenith｜把未见动物的神经元表示送入同一个解码器。** 预训练编码器把每次 spike sorting 得到的无序神经元群体表示为可迁移的输入，Time-Patch 在 Transformer 内保留单元级 token。IBL 和 Allen 的奖励解码零样本平衡准确率分别约为 83% 和 85%。使用 IBL 目标动物 25% 的试次微调时，轮速和奖励解码超过文中全量微调基线。复用时应把奖励与连续行为任务分别报告，留出动物后再核对各任务的适配收益。 [原文](https://openreview.net/forum?id=JzDxBbSw8L) · [IBL 数据](https://www.internationalbrainlab.com/brainwide-map) · [Allen 数据](https://allensdk.readthedocs.io/en/latest/visual_behavior_neuropixels.html)

- **SCRYER｜预测单元活动时检索同录群体。** 对每个目标神经元，模型检索有帮助的同录单元，再结合目标本身的历史活动生成预测。评测覆盖 IBL 小鼠多脑区电生理和小鼠、线虫、斑马鱼的钙成像，学习到的表示还反映脑区来源。适合和按会话平均群体输入的模型比较，尤其要核对目标神经元可访问哪些同录信号、训练和测试的动物是否重合。 [原文](https://openreview.net/forum?id=GPDuKKavPF) · [IBL 数据](https://www.internationalbrainlab.com/brainwide-map)

- **CAPT｜用冻结骨干测试跨实验室、跨物种的钙活动迁移。** 作者先用小鼠钙活动预训练连续自回归 Transformer，再在独立小鼠、斑马鱼幼体和线虫数据上测试预测及行为解码。迁移时冻结骨干，更新神经元、会话嵌入或任务头。在线虫数据中又用 NeuroPAL 标注检查细胞身份相关结构。复现时应把各数据集的适配参数与监督量列清楚，才能判断跨物种收益所需的成本。 [原文](https://openreview.net/forum?id=SpaUF4wO1r)

- **pSCA｜解析单试次 spike 中的稀疏成分。** 泊松稀疏成分分析通过掩码训练的卷积自编码器，对小鼠和猴皮层的群体放电做去噪及分解，所得成分与任务事件、行为变量相对应。读时可参照作者在不同数据中的可解释成分，检验自己的信号是否满足时间稀疏和子空间正交假设。成分与行为对齐主要提供关联证据。 [原文](https://openreview.net/forum?id=L0aAEhQKo6)

- **NeuroLens｜跨日单元变化时追踪学习表征。** 自监督编码器将不断变化的记录群体映射进共享潜空间，再预测未来潜状态。作者在小鼠视觉决策记录上观察到随训练逐步分离的选择表征，并在人类皮层内记录及 FALCON 任务中评估解码。用于学习研究时，可把同一学习阶段的跨日解码稳定性作为对照，将记录群体漂移与任务相关表征变化分别检查。 [原文](https://openreview.net/forum?id=lEfFuKX6oA) · [FALCON 数据入口](https://snel-repo.github.io/falcon/datasets)

- **FILM｜用最长 277 天的记录比较固定解码器。** 数据来自两只非人灵长类，含 512 通道柔性电极记录与二维光标运动学，共 178 个会话、三个动物与任务子集。与既有 Utah 阵列数据相比，任务相关通道中位数为 167 比 16，匹配通道数后运动调谐漂移更慢。现有解码器仍在长时间间隔下明显退化。复用时可按天数间隔比较冻结模型和少量目标日重校准，同时留意两套硬件数据来自不同采集条件。 [原文](https://openreview.net/forum?id=6NOzuabYdr)

- **BREM-NET｜分别拟合行为相关动力学和神经残差。** 模型对 spike counts、LFP 和行为信号使用各自的统计形式与时间分辨率，在两套独立公开数据上得到可用于行为解码的低维子空间，同时保留能改善神经预测的残差动力学。适合多种信号采样不同步时比较联合推断与单模态建模。复现时可按时间差分层检查不同步处理是否有收益，并核对训练行为标签和解码测试的切分。 [原文](https://openreview.net/forum?id=RJjgy3e1fh)

### 连接组图像处理

- **GED｜修复褶皱和撕裂附近的连续切片配准。** 方法用携带局部运动的各向异性高斯表示电子显微切片形变，减轻损伤边界两侧的运动混合。相对 GPO，合成基准上的有效区域端点误差由 2.09 降至 0.215 像素，近损伤误差由 6.66 降至 1.10 像素。适合把近损伤误差单列为指标，再用真实损伤切片检验细长神经突起是否保持连续。 [原文](https://openreview.net/forum?id=Z8PGaZfqXS)

- **SNAP｜用超体素及其配对亲和度分割神经元。** 方法联合预测超体素与亲和度，以亲和度驱动聚合。论文在 AC3/AC4 和 FIB-25 基准上报告领先成绩，推理时间接近常规亲和度方法，并指出不同工作采用的切分和评估设置存在差异。实作时值得先对齐评测体积与数据切分，再比较错误合并、断裂和后处理成本。 [原文](https://openreview.net/forum?id=Tp6EgV7NEH)



[专题全文与全部评估](https://zhang-zhaoji.github.io/scientific-bulletin/report_20261220_specialissue.html)
