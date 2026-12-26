## 专题导读

### 动物行为、姿态与形态

- **VastMAT｜多动物追踪进入跨类别评测。** 数据集包含 2,947 段视频、约 100 万个标注帧、337 个动物类别及 22,895 条身份轨迹。八种追踪基线中，已见类别和未见类别的最高 HOTA 分别为 66.37% 和 52.90%。可用这种类别互斥的划分测试追踪器是否依赖训练对象的外形。若用于小鼠群体行为，需要另外测量同色个体接触和遮挡后的身份恢复。摘要承诺公开基准和代码。 [查看本篇评估](#paper-Z4dlVT9XRr) · [原文](https://openreview.net/forum?id=Z4dlVT9XRr)

### 神经记录、解码与动力学

- **BrainWideBench｜跨鼠迁移需要同时看行为、活动和解剖。** 基准使用 IBL 数据中的 139 只小鼠和 276 个脑区，分别测试行为解码、遮盖或未来神经活动预测，以及解剖组织恢复。论文比较下游微调与未见动物上的零样本迁移，发现预训练收益取决于训练目标与任务的匹配程度，各任务组的领先方法并不相同。适合用来设置跨鼠对照，尤其是避免用一个行为解码指标代替对动力学和解剖结构的检验。主要数据来自感觉引导决策范式。 [查看本篇评估](#paper-n4jJegAcQz) · [原文](https://openreview.net/forum?id=n4jJegAcQz) · [IBL 数据入口](https://www.internationalbrainlab.com/brainwide-map)

### 脑电、脑磁与脑机接口

- **Removing Timing Shortcuts｜先用合成信号排查词时长捷径。** 一起编码整句中相互重叠的词窗，会暴露词间隔。原方法在无脑信息的合成信号上获得 22.0% 平衡准确率，真实神经记录为 22.3%。作者改用逐窗编码，并结合重复观测和语言模型先验，在感知语音基准上以每词五次观测达到 36.6% 词错误率。复现实验时可把合成信号和单次观测都列为对照，尤其要区分听到语音与自发产出语音的场景。 [查看本篇评估](#paper-Gz6H1YZtjC) · [原文](https://openreview.net/forum?id=Gz6H1YZtjC)

### 脑影像、连接组与神经病学

- **SABER｜把跨婴儿一致性和皮层边界放进同一个分区目标。** 方法在皮层顶点上融合结构和功能特征，用空间加权同质性损失抑制分区碎片，再用局部梯度约束边界。作者在 Baby Connectome Project 数据上比较既有分区与下游任务，并使用空间零模型检查组织结构能否由随机空间模式解释。阅读时可重点看消融是否分别支持两个损失的作用，以及换年龄段或成像协议后分区稳定性如何。 [查看本篇评估](#paper-nH30NJqLzs) · [原文](https://openreview.net/forum?id=nH30NJqLzs) · [BCP 数据说明](https://cmn.nimh.nih.gov/dsst/datasets/bcp/)

### 神经回路与计算模型

- **A Group-Theoretic Perspective on Neural Path Integration｜从运动组合推导航向和网格编码。** 作者将离散空间中的路径积分写成连续应用的群运算，构造能够精确实现该运算的循环网络。角度模型产生类似果蝇 EPG 至 Δ7 连接的正弦权重，二维模型重现六边形网格调谐、不同空间尺度及环面群体几何。三维模型进一步预测局部有组织但整体不规则的调谐，可作为记录分析的假设。论文的精确性结论依赖设定的有限离散空间，生物部分主要比较编码特征。 [查看本篇评估](#paper-XADFmfQ4xU) · [原文](https://openreview.net/forum?id=XADFmfQ4xU)

### 认知、感知与行为实验

- **RF-DiVE / RF-GO｜在体素感受野内设计视觉刺激。** 两种方法使用受群体感受野约束的编码模型，分别以潜空间扩散和正则化梯度优化生成刺激。作者使用 Natural Scenes Dataset 的人类 fMRI，在 V1 至 hV4 比较模型合成刺激与天然图像。用独立编码模型验证时，合成刺激的预测反应更强，且生成框架与编码骨干会改变纹理和结构解释。应用上可把两种模型生成的刺激配成对照，下一步需要以受试者实测反应检验选择性。 [查看本篇评估](#paper-TEk0otWLkb) · [原文](https://openreview.net/forum?id=TEk0otWLkb) · [NSD 数据入口](https://naturalscenesdataset.org/)

### 脑启发计算与神经形态

- **Neuro-Dist｜用猕猴运动皮层活动蒸馏控制器。** 方法使用三套猕猴数据对齐 GRU 和 Transformer 控制器内态与皮层群体几何，部署时只需控制器。模拟机械臂实验中，18 项比较有 10 项达到最低中位误差，并观察到轨迹缠绕程度下降及更接近教师的旋转平面。复用时可保留用运动学蒸馏的对照，检验收益是否来自皮层群体结构。现有证据来自模拟机械臂。 [查看本篇评估](#paper-XrSLdoaBAk) · [原文](https://openreview.net/forum?id=XrSLdoaBAk)

### 影像、姿态与实验方法迁移

- **Neurodata Without Boredom｜把复用神经数据的细小错误变成评测对象。** 作者取八篇大规模小鼠神经群体记录论文，让编程代理依据原数据、代码与正文构建统一解码输入。两名人工评估者独立按参考实现评分，发现代理多能完成单项操作，但处理全流程时常留下足以影响科学解释的错误。可借鉴其参考实现和过程评分来检查试次、信号和行为变量是否正确对齐。结论限于所选数据和统一解码任务。 [查看本篇评估](#paper-nMfoOlJcm6) · [原文](https://openreview.net/forum?id=nMfoOlJcm6)

## 分方向选读

### 自由行为与姿态

- **FreeCAB｜连续自由活动中的三维姿态与 CA1 钙活动。** 58 个整理后的会话同步采集背侧 CA1 微型显微镜钙成像和多视角行为。在五种基线中，三维姿态作为编码输入都比二维位置取得更高的 Pearson 相关，但解释方差未一致改善，三维姿态也更难从神经活动解码。运动时位置解码更强，因此复用时适合按速度分层再比较模型。公开的审稿数据包包含对齐信号及处理后的姿态，原始多相机视频的覆盖范围见数据卡。 [查看本篇评估](#paper-X5SIoxj5CC) · [原文](https://openreview.net/forum?id=X5SIoxj5CC) · [FreeCAB 数据卡](https://huggingface.co/datasets/anonymousfreecab/FreeCAB-Review)

- **sRP-SSM｜从小鼠神经记录和三维姿态提取共享动力学。** 球面潜状态结合跨模态证据，在自由活动小鼠的同步记录上改善跨模态检索、未来预测与关键点解码。作者还用起立片段检验神经到行为及姿态到神经频谱的预测。实数据摘要描述一只小鼠，复用时适合另做跨鼠划分并检查结果是否主要由起立等高信号动作驱动。 [查看本篇评估](#paper-HVz5y26OP3) · [原文](https://openreview.net/forum?id=HVz5y26OP3)

- **Modeling Fly Social Behavior｜从个体坐标系预测果蝇群体运动。** 模型为每只果蝇分别输入以自身为中心的感知线索，预测其相对运动，使交互由个体之间的反复响应产生。在 MABe22 果蝇轨迹上优于世界坐标系的表示，并用删减实验检查输入表征的贡献。准备迁移到小鼠时，可沿用两套坐标系对照，另测个体遮挡下视野和姿态估计误差。 [查看本篇评估](#paper-qoFdybfMUk) · [原文](https://openreview.net/forum?id=qoFdybfMUk) · [MABe22 数据](https://data.caltech.edu/records/rdsa8-rde65)

### 群体记录与跨动物迁移

- **Zenith｜把未见动物的神经元表示送入同一个解码器。** 预训练编码器把每次 spike sorting 得到的无序神经元群体表示为可迁移的输入，Time-Patch 在 Transformer 内保留单元级 token。IBL 和 Allen 的奖励解码零样本平衡准确率分别约为 83% 和 85%。使用 IBL 目标动物 25% 的试次微调时，轮速和奖励解码超过文中全量微调基线。复用时应把奖励与连续行为任务分别报告，留出动物后再核对各任务的适配收益。 [查看本篇评估](#paper-JzDxBbSw8L) · [原文](https://openreview.net/forum?id=JzDxBbSw8L) · [IBL 数据](https://www.internationalbrainlab.com/brainwide-map) · [Allen 数据](https://allensdk.readthedocs.io/en/latest/visual_behavior_neuropixels.html)

- **SCRYER｜预测单元活动时检索同录群体。** 对每个目标神经元，模型检索有帮助的同录单元，再结合目标本身的历史活动生成预测。评测覆盖 IBL 小鼠多脑区电生理和小鼠、线虫、斑马鱼的钙成像，学习到的表示还反映脑区来源。适合和按会话平均群体输入的模型比较，尤其要核对目标神经元可访问哪些同录信号、训练和测试的动物是否重合。 [查看本篇评估](#paper-GPDuKKavPF) · [原文](https://openreview.net/forum?id=GPDuKKavPF) · [IBL 数据](https://www.internationalbrainlab.com/brainwide-map)

- **CAPT｜用冻结骨干测试跨实验室、跨物种的钙活动迁移。** 作者先用小鼠钙活动预训练连续自回归 Transformer，再在独立小鼠、斑马鱼幼体和线虫数据上测试预测及行为解码。迁移时冻结骨干，更新神经元、会话嵌入或任务头。在线虫数据中又用 NeuroPAL 标注检查细胞身份相关结构。复现时应把各数据集的适配参数与监督量列清楚，才能判断跨物种收益所需的成本。 [查看本篇评估](#paper-SpaUF4wO1r) · [原文](https://openreview.net/forum?id=SpaUF4wO1r)

- **pSCA｜解析单试次 spike 中的稀疏成分。** 泊松稀疏成分分析通过掩码训练的卷积自编码器，对小鼠和猴皮层的群体放电做去噪及分解，所得成分与任务事件、行为变量相对应。读时可参照作者在不同数据中的可解释成分，检验自己的信号是否满足时间稀疏和子空间正交假设。成分与行为对齐主要提供关联证据。 [查看本篇评估](#paper-L0aAEhQKo6) · [原文](https://openreview.net/forum?id=L0aAEhQKo6)

- **NeuroLens｜跨日单元变化时追踪学习表征。** 自监督编码器将不断变化的记录群体映射进共享潜空间，再预测未来潜状态。作者在小鼠视觉决策记录上观察到随训练逐步分离的选择表征，并在人类皮层内记录及 FALCON 任务中评估解码。用于学习研究时，可把同一学习阶段的跨日解码稳定性作为对照，将记录群体漂移与任务相关表征变化分别检查。 [查看本篇评估](#paper-lEfFuKX6oA) · [原文](https://openreview.net/forum?id=lEfFuKX6oA) · [FALCON 数据入口](https://snel-repo.github.io/falcon/datasets)

- **FILM｜用最长 277 天的记录比较固定解码器。** 数据来自两只非人灵长类，含 512 通道柔性电极记录与二维光标运动学，共 178 个会话、三个动物与任务子集。与既有 Utah 阵列数据相比，任务相关通道中位数为 167 比 16，匹配通道数后运动调谐漂移更慢。现有解码器仍在长时间间隔下明显退化。复用时可按天数间隔比较冻结模型和少量目标日重校准，同时留意两套硬件数据来自不同采集条件。 [查看本篇评估](#paper-6NOzuabYdr) · [原文](https://openreview.net/forum?id=6NOzuabYdr)

- **BREM-NET｜分别拟合行为相关动力学和神经残差。** 模型对 spike counts、LFP 和行为信号使用各自的统计形式与时间分辨率，在两套独立公开数据上得到可用于行为解码的低维子空间，同时保留能改善神经预测的残差动力学。适合多种信号采样不同步时比较联合推断与单模态建模。复现时可按时间差分层检查不同步处理是否有收益，并核对训练行为标签和解码测试的切分。 [查看本篇评估](#paper-RJjgy3e1fh) · [原文](https://openreview.net/forum?id=RJjgy3e1fh)

### 连接组图像处理

- **GED｜修复褶皱和撕裂附近的连续切片配准。** 方法用携带局部运动的各向异性高斯表示电子显微切片形变，减轻损伤边界两侧的运动混合。相对 GPO，合成基准上的有效区域端点误差由 2.09 降至 0.215 像素，近损伤误差由 6.66 降至 1.10 像素。适合把近损伤误差单列为指标，再用真实损伤切片检验细长神经突起是否保持连续。 [查看本篇评估](#paper-Z8PGaZfqXS) · [原文](https://openreview.net/forum?id=Z8PGaZfqXS)

- **SNAP｜用超体素及其配对亲和度分割神经元。** 方法联合预测超体素与亲和度，以亲和度驱动聚合。论文在 AC3/AC4 和 FIB-25 基准上报告领先成绩，推理时间接近常规亲和度方法，并指出不同工作采用的切分和评估设置存在差异。实作时值得先对齐评测体积与数据切分，再比较错误合并、断裂和后处理成本。 [查看本篇评估](#paper-Tp6EgV7NEH) · [原文](https://openreview.net/forum?id=Tp6EgV7NEH)
