# 从认知实验到神经形态计算｜NeurIPS 2026 神经科学专题（下）

研究者怎样区分模型和人采用的感知策略？一个为计算机视觉设计的姿态估计方法，迁移到动物实验时又要验证什么？本篇从这两个问题出发，收录认知与行为实验 55 篇、脑启发与神经形态计算 50 篇、影像和姿态等方法迁移 87 篇。与上篇合计 378 篇，筛自截至 12 月 5 日的 NeurIPS 2026 三轨日程。

[完整专题、逐篇评分与会议议程](https://zhang-zhaoji.github.io/scientific-bulletin/report_20261205_specialissue.html)

## 认知、感知与行为实验（55 篇）

### 用于自适应学习中计算表型分析的分类型贝叶斯滤波

[Categorical Bayes filtering for computational phenotyping in adaptive learning](https://openreview.net/forum?id=N0qn9jBOCR)

主会 · 海报 · 深度解读 · 7.6/10

用确定性可微分类贝叶斯滤波替代粒子滤波，使波动性-随机性联合计算表型分析在个体差异研究中实用化。

**核心优势**　方法学设计巧妙：以Beta分位数参数化的分位数网格分类分布替代随机粒子外层，获得精确、确定性、可微的边缘似然，从根本上消除估计噪声对个体差异相关分析的衰减。

**研究局限**　证据主要来自单一波动性-随机性任务的行为拟合与症状相关，缺乏外部验证、仿真恢复的系统性检验及跨范式泛化证据；对读者数学门槛较高。

### PULSE：用于长时程日常活动中感觉运动协调的同步五模态数据集

[PULSE: A Synchronized Five-Modality Dataset for Sensorimotor Coordination in Long-Horizon Daily Activities](https://openreview.net/forum?id=AoU576r9O2)

数据与评估轨 · Spotlight · 简要提及 · 7.2/10

首个五模态（动作捕捉、表面肌电、眼动、IMU、指尖压力）100 Hz 长时程同步数据集，为跨模态感觉运动时序学习建立多任务基准。

**核心优势**　在生态效度高的长时程日常活动中，将生理、运动、注视与触觉信号严格时间对齐，并配套多个预测与鲁棒性基准任务，超越单纯动作标签目录。

**研究局限**　作为 NeurIPS 数据集与基准论文，主要贡献在资源与评测而非神经机制发现；40 名被试与 8 个场景的规模对跨被试泛化仍有限，表型与人群多样性未详述。

**跨界价值**　神经科学日益关注自然行为下的多模态神经动力学，但缺乏长时程、多模态同步的行为与生理基准数据集。PULSE 为研究真实场景中的感觉运动整合、动作意图预测和跨模态信号重建提供了宝贵资源，可推动计算神经科学与可穿戴技术、人机交互的交叉。

### 两步智能体：贝叶斯决策者如何从AI决策支持中学习

[2-Step Agent: How a Bayesian Decision Maker Learns from AI-Decision Support](https://openreview.net/forum?id=i0SU4iqgah)

主会 · 海报 · 不推送 · 6.7/10

贝叶斯代理证明：即便预测模型完美、用户完全理性，单一错位的先验也可能让AI决策支持比不用更糟

**核心优势**　用可处理的线性-高斯贝叶斯框架形式化了决策者如何从ML预测中反推训练数据与因果机制，并给出AI决策支持在理想条件下仍可能有害的严格条件。

**研究局限**　理论分析局限于多变量线性-高斯设定，实验为半合成/受控设置，向真实临床与司法高风险场景的外推性未验证。

### 通过行为衍生的语义维度将多模态大语言模型与人类认知的潜在结构对齐

[Aligning MLLMs with the Latent Structure of Human Cognition via Behavior-Derived Semantic Dimensions](https://openreview.net/forum?id=QPV6HxIK35)

主会 · 海报 · 深度解读 · 7.3/10

用470万次人类Odd-One-Out判断导出的66维语义空间来对齐多模态大模型，并用fMRI RSA验证模型—人脑表征趋同。

**核心优势**　把大规模人类行为判断转化为可解释的维度化理据，同时用于训练对齐与跨模态（fMRI NSD）表征验证，行为—模型—大脑三线闭环设计较为完整。

**研究局限**　对齐效果仅在相似性判断与NSD表征相似性上验证，缺乏下游认知任务与跨数据集泛化证据；66维行为空间的完备性与O1O范式偏差未充分讨论，且模型—脑对齐提升的因果解释有限。

### 受损语言模型中的失语症模拟

[Artificial Aphasias in Lesioned Language Models](https://openreview.net/forum?id=Xt1WIN9XQN)

主会 · 海报 · 不推送 · 6.3/10

用失语症评估框架系统剖析受损语言模型的错误谱，为模型故障诊断与神经-语言跨域类比提供可操作的分析范式

**核心优势**　将临床失语症评测框架（TAB）系统迁移到约10亿参数模型的大规模权重损伤扫描（超11万条记录），提出以&#x27;错误类型与共现组织&#x27;而非单一准确率刻画模型故障，并明确区分&#x27;共享错误标签&#x27;与&#x27;共享错误组织&#x27;这一可实证检验的命题。

**研究局限**　效应量偏小（池化标签谱位移仅约3.7个百分点），损伤成分类别在留出模型上的预测力弱且方向依赖评分器；与AphasiaBank人类数据的重叠仅为部分且依赖解码器，模型规模限于约1B，结论外推至大模型与真实神经机制需谨慎。

### 人类与视觉-语言模型之间的注意力对齐

[Attention Alignment Between Humans and Vision-Language Models](https://openreview.net/forum?id=6839tYClgV)

主会 · 海报 · 深度解读 · 7.5/10

通过2×2因子设计解耦视觉语言模型的编码器与解码器架构，发现人类注视对齐主要受解码器驱动而神经对齐主要受编码器驱动，揭示行为与神经注意对齐的可分离机制。

**核心优势**　严格的因子化模型设计（CNN/ViT×LSTM/Transformer，共享训练分布与超参数）结合人类眼动与NSD fMRI双重验证，以η²量化架构贡献，方法学清晰有力。

**研究局限**　模型仅有四种架构组合且训练分布单一，人类被试49人规模有限；LSTM对齐高但注意力图弥散提示对齐指标可能混淆空间弥散度与真实功能对应，因果推断仍受限于相关性证据。

### BAL：潜在空间中的双向自回归用于学习人体运动表征

[BAL: Bidirectional Autoregression in Latent Space for Learning Human Movement Representations](https://openreview.net/forum?id=SC5WzkPwB6)

主会 · 海报 · 不推送 · 6.5/10

用人类行为的自然时序结构作为自监督信号，在语义隐空间做双向自回归预测，免去人工数据增强的启发式假设

**核心优势**　提出双向自回归隐空间预测框架，以全局+局部目标分解并通过理论证明局部目标保持非平凡角度多样性来抑制表征坍缩，方法设计干净且有理论支撑，在动作描述、预测和插值任务上多数指标超越基线

**研究局限**　仅为NeurIPS会议论文，尚缺乏与神经科学或行为科学实证数据的对接验证；运动学表征对神经机制的迁移性未经验证，且与大规模视觉-语言基础模型的互补性未讨论，长期影响力仍待观察

### 语词之前，言语之外：评估幼儿期的非言语社会推理

[Before Words, Beyond Speech: Evaluating Nonverbal Social Reasoning in Early Childhood](https://openreview.net/forum?id=7C5CgIiHcA)

数据与评估轨 · Spotlight · 不推送 · 6.3/10

首个以幼儿非言语社会互动为核心的基准，系统揭示当前视觉语言模型在社会推理上的结构性崩塌

**核心优势**　构建了1,208个跨文化、跨发展阶段的自然幼儿互动视频片段，并设计从感知线索到高阶社会推理的层级化评估框架，同时定位了后果推理薄弱和时间敏感性等具体失败模式。

**研究局限**　属于基准/数据集类工作而非机制性发现，对神经科学或发展心理学的理论推进有限；样本规模与标注者一致性、文化多样性的实际覆盖度需进一步验证，模型评测结论可能随VLM快速迭代而过时。

### 行为几何监督使视频基础模型与人类社会感知对齐

[Behavioral Geometric Supervision Aligns Video Foundation Models with Human Social Perception](https://openreview.net/forum?id=rVX7LF9vry)

主会 · 口头报告 · 深度解读 · 7.9/10

少量人类行为几何监督即可将视频基础模型对齐到人类社会知觉，并涌现可解释的社会-情感维度

**核心优势**　用49,484次odd-one-out判断构建的行为几何监督，在四个ViT骨干上系统验证，并以语言蒸馏对照排除字幕迁移机制，证据链完整

**研究局限**　核心证据基于单一自建社会视频数据集与相似性判断范式，跨文化、跨任务及真实下游社会认知应用的泛化性尚未验证

### CausalAffect：因果引导学习心理学对齐的面部情感关系

[CausalAffect: Causally Guided Learning of Psychology-Aligned Facial Affect Relations](https://openreview.net/forum?id=zrt8lyUHkP)

主会 · 海报 · 不推送 · 6.3/10

在语义化AU空间中做弱监督因果干预，把FACS-Component Process Model等心理学先验转化为可学习的面部情感因果结构，并在六个基准上同时提升AU检测与表情识别。

**核心优势**　将心理学因果先验（AU间促进/抑制）以干预式因果学习落地到视觉表征，学习到的关系能复现文献中的经典通路并经盲评专家验证，同时带来一致的性能提升。

**研究局限**　因果结构仍是从观察图像中以弱监督方式“恢复”，缺乏真正的生物干预验证；评估主要停留在AU/表情基准与主观专家评分，对神经科学机制的贡献是间接的，且方法依赖AU标注语义空间的质量。

### CogArena：在交互式行为实验中基准测试多模态智能体

[CogArena: Benchmarking Multimodal Agents on Interactive Behavioral Experiments](https://openreview.net/forum?id=1hg4by8JA2)

数据与评估轨 · 海报 · 简要提及 · 7.3/10

通过真实浏览器交互的行为学基准揭示多模态智能体再现人类认知特征的能力远低于完成实验任务本身

**核心优势**　首次将社会与行为科学实验范式以视觉和交互界面形式标准化为智能体基准，三层评分区分任务完成、准确性与行为特征再现，更贴合认知真实。

**研究局限**　作为基准数据集论文，未提供新机制或理论见解；实验范式仅覆盖十项，模型版本与时间敏感性可能影响长期可比性，且行为特征的定义依赖原研究在人类中的稳健性假设。

**跨界价值**　神经科学日益依赖在线行为实验和计算模型，CogArena为评估AI智能体的认知能力提供了标准化平台，同时警示数据污染风险，对认知神经科学、计算精神病学及数据方法学具有重要参考价值。

### 余弦距离近乎人类水平：知觉相似性复现的天花板

[Cosine is Nearly Human: The Reproducibility Ceiling of Perceptual Similarity](https://openreview.net/forum?id=ZQ6YtLisva)

数据与评估轨 · 海报 · 简要提及 · 7.0/10

感知相似性基准存在可重复性上限：冻结DINO特征在无训练下即达71–74%，人类投票本身噪声大，模型比较需在分歧样本上重估。

**核心优势**　用全量64,420个多数票三元组系统重评十二个模型，并首次量化投票噪声（2-1多数仅74%可重复）与单图同一性判断不一致，揭示基准天花板与评价方法学缺陷。

**研究局限**　结论主要针对NIGHTS合成三元组与颜色/模糊等扰动，向真实自然图像和神经科学行为范式的外推有限；方法学修正为主，理论贡献偏弱。

**跨界价值**　神经科学中表征相似性分析（RSA）广泛使用余弦距离等度量，该研究证明简单度量在人类感知相似性预测上接近上限，提示神经科学应重新审视复杂模型与简单度量的权衡，并关注人类判断中的个体差异。

### 面向噪声眼动信号中鲁棒性扫视分类的延迟嵌入表征

[Delay-Embedded Representations for Robust Saccade Classification in Noisy Oculographic Signals](https://openreview.net/forum?id=hpVPOORw3w)

主会 · 海报 · 简要提及 · 6.8/10

延迟嵌入聚类加生理参数约束的两阶段流程，在强噪声眼动信号中稳住扫视检测性能。

**核心优势**　将延迟嵌入的两簇聚类与基于扫视主序列先验的参数化波形校验相结合，在中等至高噪声区间对九种基线（含深度学习检测器）取得一致的F1提升，并输出振幅、时长、峰速等物理可解释的逐事件指标。

**研究局限**　本质上是已有信号处理组件（延迟嵌入、聚类、参数化拟合）的工程化集成，范式突破有限；评估仅局限于扫视检测基准，缺乏真实临床或BCI场景的外部验证与跨数据集泛化证据。

### 方向性混淆揭示人类与机器视觉中通过率失真几何呈现的迥异归纳偏置

[Directional Confusions Reveal Divergent Inductive Biases Through Rate-Distortion Geometry in Human and Machine Vision](https://openreview.net/forum?id=Rg5nL1oYDA)

主会 · 海报 · 深度解读 · 8.3/10

利用有向混淆矩阵的率失真几何，揭示人类与机器视觉在相同准确率下截然不同的归纳偏置结构。

**核心优势**　把方向性混淆的不对称结构（人类广泛弱不对称 vs 模型稀疏强坍缩）与率失真权衡几何联系起来，提供了准确率无法捕捉的可解释归纳偏置签名。

**研究局限**　证据主要依赖自然图像分类任务与12种扰动范式，人类样本与模型覆盖范围有限；生成模拟结论与真实神经机制之间的桥接仍较弱。

### 利用大语言模型发现结构合理且可解释的认知模型

[Discovering Structurally Plausible and Interpretable Cognitive Models with Large Language Models](https://openreview.net/forum?id=l2Zr7y18C6)

主会 · 海报 · 简要提及 · 6.9/10

LLM驱动的进化搜索首次系统性地将结构合理性与参数可识别性纳入认知模型自动发现，超越纯预测拟合的范式

**核心优势**　引入Validator和Cleaner两个结构约束组件，使LLM生成的认知模型不仅预测性能可比基线，还保持心理学可解释性和参数可识别性，消融实验直接证明结构约束对恢复有意义结构的因果作用

**研究局限**　仅在三项行为任务上验证，任务规模和模型空间有限；结构合理性的评估依赖于预设的领域约束，跨领域泛化到更复杂的认知现象（如多模态、多脑区交互）尚未证明；与NeurIPS顶会认知建模方向的强基线（如贝叶斯程序归纳）缺少直接对比

### 区分类人抽象推理评估中的表现与能力

[Distinguishing Performance From Competence in Evaluations of Humanlike Abstract Reasoning](https://openreview.net/forum?id=Uc9b3QYaQN)

数据与评估轨 · 海报 · 简要提及 · 7.6/10

以规则级分析区分AI表现的准确率与抽象能力，揭示文本与视觉模态下性能指标的系统性误导

**核心优势**　把评估从准确率推进到模型生成的自然语言规则层面，并通过文本与视觉模态对比，反驳单纯依赖ARC准确率判断抽象推理能力这一做法

**研究局限**　概念基准较ARC简化，规则级评判依赖人工标注与主观判断，结论主要停留在行为评估层面，缺少机制性解释

**跨界价值**　神经科学常通过行为表现推断认知能力，本文对AI表现与能力的区分框架可帮助研究者反思行为学范式的解释边界，并为计算认知模型提供严格评估标准。

### 分类训练主动视觉中的注视策略是否像人类一样观察？一项行为审计揭示分离的观看先验

[Do Glimpse Policies See Like Humans? A Behavioral Audit Reveals Dissociated Viewing Priors in Classification-Trained Active Vision](https://openreview.net/forum?id=GBLeJAfMvA)

主会 · 海报 · 简要提及 · 7.0/10

行为审计揭示分类训练的主动视觉策略仅保留了目标级采样，却系统性地偏离了人类凝视的空间、时间与语义先验

**核心优势**　提出五维行为审计框架（空间先验、面孔优先、局部返回、扫视幅度结构、语义引导），将生物启发计算模型与人类自由观看的先验进行逐项对照，识别出分类奖励本身无法复现的行为先验，为认知对齐的glimpse策略设计提供可操作靶点。

**研究局限**　仅审计单一模型架构AdaptiveNN且依赖已有的三个自由观看数据集，缺少对策略训练变量（奖励设计、架构、训练规模）的系统消融以及多模型对比，因而‘分类奖励不能复现行为先验’的因果结论仍具局限。

### 早期视觉退化搭建层级表征的脚手架

[Early Visual Degradation Scaffolds Hierarchical Representations](https://openreview.net/forum?id=uA7IWRdKRA)

主会 · 海报 · 简要提及 · 6.6/10

用婴儿早期视觉退化（低锐度、灰度）作为隐式课程，驱动视觉表征从粗到细的层级组织，并与人类语义判断对齐。

**核心优势**　提出无需显式课程设计的发育约束机制，并在多架构、多数据集及多模态设置中验证粗到细学习与语义层级对齐的泛化性。

**研究局限**　核心证据来自计算模型模拟，缺乏直接发育神经科学或人类婴儿行为/神经数据的实证支撑；&#x27;生物启发&#x27;的模糊到清晰过渡与真实婴儿视觉成熟轨迹的对应关系未经验证，消融显示增益依赖特定时序与灰度起始条件，机制普适性存疑。

### EgoBabyVLM：基于自然第一人称视频数据的跨模态学习基准评测

[EgoBabyVLM: Benchmarking cross-modal learning from naturalistic egocentric video data](https://openreview.net/forum?id=SWuTTE5dX2)

数据与评估轨 · 海报 · 不推送 · 6.4/10

以婴儿自然头戴视频为训练语料，系统揭示当前视觉语言模型依赖强语义对齐、无法利用弱对齐自我中心信号的跨模态学习短板，并提供新基准与挑战赛。

**核心优势**　构建了面向弱对齐自然自我中心视频的可复现评测管线（含词频分层自动生成的语言能力基准Machine-DevBench），并进行跨数据对齐程度的系统性模型训练与评测对比。

**研究局限**　作为NeurIPS Evaluations &amp; Datasets的基准/挑战类论文，核心贡献是评测框架与负面结果，而非提出可解释弱对齐学习的计算机制或神经科学实证发现；对神经科学读者的直接启发性有限，且自然婴儿数据规模与伦理限制可能影响结论外推。

### EmoPhone：面向真实场景移动与可穿戴情感感知的多波次数据集

[EmoPhone: A Multi-Wave Dataset for In-the-Wild Mobile and Wearable Affect Sensing](https://openreview.net/forum?id=4xXw8qgOwz)

数据与评估轨 · 海报 · 不推送 · 5.0/10

三年三波真实场景手机与可穿戴情感感知数据集，揭示跨年度域偏移下情感计算基准的脆弱性。

**核心优势**　稀缺的纵向多波次野外情感感知资源，包含手机/可穿戴多模态传感与密集ESM标签，并系统量化了时间漂移、设备与协议变化对泛化的影响。

**研究局限**　样本规模有限（仅14名重复参与者），第三波独占标签破坏跨波标签一致性，且预测信号本身较弱，基准结果难以支撑强结论。

### 关注VLM：视觉语言模型中注视跟随与社会注视预测的基准评测

[Eyes on VLM: Benchmarking Gaze Following and Social Gaze Prediction in Vision Language Models](https://openreview.net/forum?id=BAw8E27N8g)

数据与评估轨 · 海报 · 不推送 · 6.1/10

首个系统评估视觉语言模型在视线跟随与社会性注视预测上的能力，揭示了通用多模态模型与专用视觉模型之间仍存在显著差距。

**核心优势**　构建了统一的视线理解基准（EyeVLM），同时覆盖几何定位与社会关系推理两类任务，并在零样本与微调两种设置下系统比较开源与闭源VLM及专用视觉模型，提供了清晰的领域能力画像。

**研究局限**　属于基准评测类工作，方法创新有限；数据集基于已有数据整理，社会性注视子集规模与标注质量对结论稳健性的影响未充分阐明；与神经科学或认知机制的关联较弱。

### 不完美的完美：评估大语言模型人格模拟中的分级认知多样性

[Imperfectly Imperfect: Evaluating Graded Cognitive Diversity in LLM Persona Simulations](https://openreview.net/forum?id=tY7NV2RNkm)

数据与评估轨 · 海报 · 不推送 · 6.8/10

LLM智能体可复现人格问卷的群体分布，却系统性丢失认知任务表现与行为层面的个体差异，为合成被试的效度划出红线。

**核心优势**　用473人真实队列对照四种模型七次全量程模拟，首次同时检验特质自评、认知反思任务与下游行为的一致性，并给出错误类型与逐题模式的精细诊断。

**研究局限**　仅评估三种构念与少量行为编码，模型版本快速迭代使结论时效受限；作为NeurIPS评测类论文，缺乏对失败机制的理论解释与可推广的校正方法。

### 语言模型利用领域通用机制进行分歧检测以解决经典心理理论任务

[Language Models Solve a Classic Theory-of-Mind Task Using Domain-General Mechanisms for Divergence Detection](https://openreview.net/forum?id=z3sn6b2Hk3)

主会 · Spotlight · 深度解读 · 8.0/10

大语言模型解决错误信念任务靠的是领域通用的“表征-世界分歧检测”注意力头回路，而非心智化专用机制

**核心优势**　用因果中介分析与表征相似性分析在匹配提示集上分离出中层的分歧检测头群与后层的答案检索头群，并在真/假照片、Python变量别名/拷贝等跨内容任务中复现同一签名，为“领域通用计算贡献经典错误信念表现”提供了机制级证据

**研究局限**　核心分析集中于Qwen2.5-14B-Instruct单一模型，Gemma-2-27B-it仅作选择性验证，跨模型与跨规模泛化有限；研究为观察性机制刻画，未训练干预回路以检验因果充分性，也未排除信念特异性计算的残余贡献，行为准确率与人类儿童发展轨迹的可比性未讨论

### 建模想象自然场景的生动性揭示了视觉模型中的模型通用图像级成分

[Modeling the Vividness of Imagined Natural Scenes Reveals a Model-Common Image-Level Component in Vision Models](https://openreview.net/forum?id=XB3iY2q9Vb)

主会 · Spotlight · 简要提及 · 6.6/10

73,000张自然场景、22.9万次生动性评分揭示视觉模型预测的心理意象生动性主要编码于跨模型共享的图像级通用属性而非模型特有表征。

**核心优势**　大规模在线行为数据（1,991名被试、22.9万评分）与NSD图像集配对，并引入图像级信度上限对预测性能进行校准，方法学严谨、数据规模突出。

**研究局限**　本质为冻结表征上的线性读出相关性分析，未检验因果机制；r=0.378仍属中等相关，且作者明确承认无法解释主观意象体验，突破性与理论贡献有限。

### 多维观察者模型与人类图像质量评估的感知维度

[Multidimensional Observer Model and Perceptual Dimensions of Human Image Quality Assessment](https://openreview.net/forum?id=IyJWTZzLb3)

主会 · 海报 · 深度解读 · 7.6/10

将人类图像质量判断建模为灵长类腹侧视觉通路约束下的低维含噪采样感知空间，并揭示感知维度随任务选择性重构。

**核心优势**　用神经约束的多维观察者模型连接行为数据与灵长类腹侧通路表征，发现图像质量判断所需的感知空间远低于图像空间维度，且低层与高层质量判断使用不同任务依赖的感知结构。

**研究局限**　行为数据虽大规模但缺乏直接神经生理记录验证；模型维度与信息的解释依赖建模假设，跨任务与跨个体泛化证据有限，证据强度尚不足以支撑强神经机制结论。

### 并非所有不确定性都相同：波动性、随机性与探索

[Not all uncertainty is alike: volatility, stochasticity, and exploration](https://openreview.net/forum?id=VSnGy8znmQ)

主会 · 海报 · 深度解读 · 8.2/10

波动性与随机性虽同增后验不确定性，却对最优探索产生相反作用——为不确定性驱动的探索行为提供首个形式化的轴特异性理论。

**核心优势**　将Gittins指数框架扩展至含潜动态的高斯状态空间bandit，理论推导与CAUSE闭式探索奖励在数学上优雅自洽，并直接对接精神疾病的噪声推断异常。

**研究局限**　以理论推导和模拟验证为主，缺乏人类或动物行为/神经数据实证；结论依赖线性高斯状态空间与已知生成模型的假设，向真实复杂环境的泛化尚待检验。

### 不过度生成，不过度判别：人类对齐的最佳平衡点

[Not Too Generative, Not Too Discriminative: The Human Alignment Sweet Spot](https://openreview.net/forum?id=XYmvp2YQdC)

主会 · 海报 · 深度解读 · 8.0/10

通过Joint Energy-Based Models在固定架构下连续插值生成与判别目标，揭示人类视觉对齐在两者平衡处达到最优，挑战生成—判别二分法。

**核心优势**　巧妙的实验设计：用JEMs单一混合系数隔离学习目标与架构/规模/数据的混淆，并在六个异质人类对齐基准上系统验证。

**研究局限**　结论主要基于计算模型与行为基准的对齐，缺乏神经生理数据直接验证；JEMs训练稳定性与规模扩展性可能限制外推。

### 感知而非推理限制视觉心理理论

[Perception, Not Reasoning, Limits Visual Theory of Mind](https://openreview.net/forum?id=wcIvtqkhgL)

数据与评估轨 · 海报 · 简要提及 · 8.0/10

视觉心智理论的核心瓶颈在于感知前端而非信念推理——模型只是没有真正看见场景中谁在场。

**核心优势**　五条件分离协议与感知贡献比的量化设计，配合约15.9万次API调用、7个VLM、抽象面板与自然场景的双重验证，将‘感知还是推理’的争论转化为可操作的实验对比，并指出真实场景中60%的错误源于现实偏差。

**研究局限**　结论依赖ground-truth脚手架作为参照，尚不能说明模型如何从头学习结构化的场景状态提取；自动解析器（包括前沿VLM）的失败也提示感知瓶颈的根因尚未定位；NeurIPS数据集与评测轨道相对于认知科学理论深度仍有距离。

**跨界价值**　神经科学中心智理论研究常聚焦于推理模块，而该研究强调知觉输入质量对心智归因的关键限制，提示应重新审视生物系统中知觉与推理的分离与整合，为实验设计提供新思路。

### 像素优于符号：感觉现实主义提升认知模型的行为对齐

[Pixels over Symbols: Sensory Realism Improves Behavioral Alignment in Models of Cognition](https://openreview.net/forum?id=KPqWTVFc4d)

主会 · 海报 · 深度解读 · 7.6/10

感觉真实性而非循环架构本身，是决定认知模型与人类行为对齐的关键因素

**核心优势**　大规模训练与冻结权重交换实验设计精巧，将感觉真实性与架构/编码器选择的贡献直接解耦，并对抽象任务模型的解释边界提出实证警告。

**研究局限**　结论主要限于视觉工作记忆决策任务与特定模型族；人类内部一致性差距仍大，且未在真实神经活动层面验证感觉真实性假设。

### 心智原型：探测视觉大脑的统一框架

[Prototypes of the Mind: A Unified Framework for Probing the Visual Brain](https://openreview.net/forum?id=J3DGy43GZZ)

主会 · 海报 · 深度解读 · 8.2/10

用稀疏视觉原型将视觉基础模型与fMRI体素线性连接，实现可解释的编码-解码-因果探查统一框架。

**核心优势**　原型表示同时提供刺激层面的视觉概念可解释性和体素层面的选择性权重，使编码、组织映射与靶向刺激合成在同一透明界面下完成。

**研究局限**　证据主要基于fMRI相关性与线性读出，因果干预依赖合成刺激的间接推断；跨数据集、跨受试者及跨脑区的泛化性尚未充分验证，且与现有编码模型的定量比较有限。

### 游戏的理由：前沿大型推理模型与人类游戏学习者之间的行为与大脑对齐

[Reason to Play: Behavioral and Brain Alignment Between Frontier LRMs and Human Game Learners](https://openreview.net/forum?id=Y1oX1yuaWM)

主会 · 海报 · 深度解读 · 8.5/10

前沿大型推理模型在自然游戏学习任务中同时匹配人类行为并大幅优于强化学习模型预测全脑fMRI活动，且对齐源于上下文状态表征而非推理过程。

**核心优势**　将人类fMRI游戏学习数据集与多类计算代理（前沿LRM、无模型/有模型RL、贝叶斯理论代理）进行行为与全脑活动三重联合基准测试，并通过置换控制和靶向操纵将脑对齐归因于LRM的上下文状态表征。

**研究局限**　单数据集与特定游戏范式限制泛化性；脑对齐的因果/机制解释仍属推断性，且LRM内部表征的可解释性未深入拆解。

### 人类与语言模型在不确定性下的推理

[Reasoning under uncertainty in humans and language models](https://openreview.net/forum?id=p8XR2JNWfi)

主会 · 海报 · 深度解读 · 8.1/10

用主动概率推理任务将采样与推理分离，在共享低维认知空间中同时定位人类与大模型，并把行为拟合的潜在动力学与开源推理模型的残差流表征几何对应起来。

**核心优势**　实验设计干净地区分主动采样与证据整合，结合人类行为、多类LLM基准、可解释的行为建模与机制性激活探测，形成从行为到表征的跨层次证据链。

**研究局限**　作为NeurIPS主会论文，机制性证据限于一个开源推理模型的残差流相关性分析，神经元层面因果验证缺失；人类样本规模与LLM版本覆盖范围未在摘要中说明，行为模型参数族的可辨识性也需检验。

### 人类概率表征中概率权重函数的贝叶斯起源

[The Bayesian Origin of the Probability Weighting Function in Human Representation of Probabilities](https://openreview.net/forum?id=k6mQAMfc2e)

主会 · 海报 · 深度解读 · 7.8/10

用贝叶斯编码–解码框架统一解释人类概率权重函数，并首次从数据中无参数化地恢复出U形编码精度。

**核心优势**　将经典反S形权重函数分解为边界回归、似然排斥与先验吸引三个可解释成分，并在多个任务中一致恢复U形编码，同时对多种竞争模型进行严格的留出数据比较。

**研究局限**　证据主要来自行为数据与计算建模，缺乏神经层面的直接测量；模型比较依赖于特定实验范式，跨文化及临床群体的泛化性尚未验证。

### 动作分块的缺失拼图：来自人类运动控制的启示

[The Missing Pieces of Action Chunking: Insights from Human Motor Control](https://openreview.net/forum?id=5qqjBkZMmL)

立场论文轨 · 录用 · 不推送 · 6.6/10

用人类运动控制的视角指出动作分块（action chunking）在策略架构、时序动作表征和块间协调上的三大缺口，为机器人策略设计提出脑启发式改进方向。

**核心优势**　选题切中当前机器人策略（如扩散策略、VLA）中动作分块的核心矛盾——一致性-反应性权衡，并以人类运动控制文献为参照提出系统性缺口分析。

**研究局限**　作为Position论文缺乏新实验或定量基准，对人脑运动控制机制的引用较为宏观、未落到可操作的算法层面，三缺口的整合框架仍偏概念性。

### VIPBench：语音克隆时代人类对齐的声纹身份感知基准

[VIPBench: A Human-Aligned Benchmark for Voice Identity Perception in the Age of Voice Cloning](https://openreview.net/forum?id=cHQRKyboN9)

数据与评估轨 · 海报 · 简要提及 · 7.6/10

人类听者对克隆语音的身份感知与机器说话人识别存在系统性错位，为语音身份模型对齐人类感知提供了首个大规模基准

**核心优势**　构建了124,876条人类同/异判断的大规模行为基准，并揭示克隆语音下41%的标签与感知分歧，以及说话人标签训练模型优于自监督模型的实证洞见，直接指向以人类判断为训练目标的新范式。

**研究局限**　属于数据集与评测类工作而非机制性原创发现；人类感知数据来自众包听者，缺乏神经科学层面的验证；模型对齐上限仅解释61%可解释方差，基准本身尚未触及听觉身份表征的神经机制。

**跨界价值**　神经科学日益关注自然声景中身份信息的编码，而语音克隆技术对身份感知的挑战直接关系到社会认知与听觉神经科学。VIPBench 提供的人类判断数据可用来约束计算模型，并启发对声纹身份神经表征的研究。

### 兴趣问题：理解人类与语言模型对数学问题有趣性的判断

[A Matter of Interest: Understanding Interestingness Judgments of Math Problems in Humans and Language Models](https://openreview.net/forum?id=MdhVFMmtwx)

主会 · 海报 · 不推送 · 6.2/10

LLM对数学问题趣味性的判断与人类仅粗略吻合、分布与理由层面系统性偏离，揭示AI作为数学发现伙伴的认知边界

**核心优势**　同时对比众包大学生与国际数学奥林匹克选手两类人群，并联合评估趣味性评分、理由相关性与有趣问题生成，构成较完整的行为学评测框架。

**研究局限**　本质为LLM行为评测而非机制性发现，趣味性判断缺乏神经科学或认知计算的建模支撑，样本与数学领域局限使结论外推有限

### AI行为评估应植根于贯穿Marr层次的心里物理学

[AI Behavioral Evaluation Should Be Grounded in Psychophysics Across Marr’s Levels](https://openreview.net/forum?id=oBYTzTkjHI)

立场论文轨 · 录用 · 简要提及 · 7.3/10

用心理物理学与Marr三层次为AI行为评估建立统一语法，将对抗鲁棒性、注意力探查、偏见分析等分散范式收编为同一心理测量函数的不同粒度实例。

**核心优势**　形式化地揭示21种评估范式共享ψ(S)=p(J|S)结构，并系统诊断跨层次误用度量的范畴错误，为AI评估提供可操作的元框架。

**研究局限**　作为立场论文缺乏实证验证与标准化度量原型；对Marr层次的映射在部分范式（如机制可解释性）上可能过度简化，且未充分处理跨层次因果推断的可行性问题。

**跨界价值**　神经科学长期依赖心理物理学量化行为，而AI评估正面临方法碎片化困境。该论文将Marr三层次与心理测量函数结合，为神经科学中模型评估（如计算模型、脑机接口解码器）提供了统一的行为基准框架，有助于跨领域方法学借鉴和理论整合。

### Behaviour4All：面向野外面部行为分析的依赖感知工具包

[Behaviour4All: A Dependency-Aware Toolkit for in-the-wild Facial Behaviour Analysis](https://openreview.net/forum?id=f4bSbN3cg8)

主会 · 海报 · 不推送 · 6.5/10

首个依赖感知的面部行为分析工具箱，通过显式关系先验与协调损失族统一VA、表情与AU任务，缓解负迁移并提升跨数据集泛化与公平性。

**核心优势**　在13个真实场景数据集上系统验证了显式建模任务依赖优于朴素多任务学习与师生基线，且工具箱开源可复现，工程价值明确。

**研究局限**　本质为多任务学习工程整合与基准改进，方法学创新度有限；对神经科学核心问题（如情感神经环路、社会认知机制）的直接启示较弱，综述专用评分标准不适用因其为原创研究。

### 认知偏差基准应纳入生态理性视角

[Cognitive bias benchmarks should incorporate insights from ecological rationality](https://openreview.net/forum?id=0xGmHXiwbV)

立场论文轨 · 录用 · 不推送 · 6.4/10

用生态理性视角重新校准大语言模型认知偏倚评测，呼吁基准设计区分&#x27;真偏倚&#x27;与&#x27;语境不匹配&#x27;

**核心优势**　将认知科学的生态理性范式系统迁移到LLM评测方法学，提出三条可操作的反驳策略并转化为具体基准改进建议，视角新颖且具方法论批判力。

**研究局限**　作为NeurIPS立场文章缺乏实证验证与新基准的定量结果，论证主要停留在概念与建议层面，对神经科学或系统生物学的直接可迁移性有限。

### 增强视觉基础模型中的注视推理以实现注视跟随

[Enhancing Gaze Reasoning in Vision Foundation Models for Gaze Following](https://openreview.net/forum?id=7qK9e9Gt6l)

主会 · 海报 · 不推送 · 4.7/10

用头部条件化LoRA与out-of-cone惩罚为视觉基础模型补上“注视推理”短板，破解非显著目标失效难题

**核心优势**　精准诊断了VFM在gaze following中“场景理解强、注视推理弱”的结构性缺陷，并提出轻量、可插拔的训练机制，在非显著目标场景下带来显著提升。

**研究局限**　属于任务层面的工程改进，方法创新以LoRA适配和损失惩罚为主，理论深度与跨领域外溢有限；仅在GazeFollow和VAT两个基准上验证，缺乏神经科学或真实人机交互场景的实证。

### 视觉处理的评估应以人为中心，而非以指标为中心

[Evaluation of Visual Processing Should Be Human-Centered, Not Metric-Centered](https://openreview.net/forum?id=uTpdwVSSKl)

立场论文轨 · 录用 · 不推送 · 5.8/10

呼吁视觉处理评估从单一指标转向以人为中心的多维评价，直指生成式视觉模型评估失真的核心痛点

**核心优势**　以图像复原为例，清晰揭示了客观IQA指标与人类感知/偏好的系统性脱节，并提出了可操作的评估范式再平衡方向。

**研究局限**　作为立场论文，缺乏系统性的实证数据或新评估框架的定量验证，覆盖范围主要局限于图像质量评估，对更广泛视觉任务的论证略显单薄。

### GaitLingo：基于语言先验的自监督步态表征学习

[GaitLingo: Self-Supervised Gait Representation Learning with Language Priors](https://openreview.net/forum?id=iGvBtSYHHN)

主会 · 海报 · 不推送

该研究属于计算机视觉与表征学习领域，聚焦步态识别与语言引导预训练，与神经科学问题无直接关联。

### GazeFlow：从人类注视行为到生成式自我中心注视预测

[GazeFlow: From Human Gaze Behavior to Generative Egocentric Gaze Prediction](https://openreview.net/forum?id=agLR3seGuO)

主会 · 海报 · 简要提及 · 6.6/10

以条件流匹配直接建模人类眼动轨迹的联合分布，将自中心注视预测从逐帧分类推进到随机轨迹生成。

**核心优势**　用条件流匹配将自上而下任务信息与自下而上视觉特征统一为条件速度场，生成在时间动态上更接近人类的注视轨迹，思路清晰且工程可实现。

**研究局限**　本质是生成建模在眼动预测上的方法迁移，神经科学机制洞见有限；证据主要来自标准数据集上的逐帧指标与轨迹统计对齐，缺乏与真实人类扫视策略的因果检验和跨数据集泛化验证。

### GRASP：学习基于多人非语言互动的社会推理

[GRASP: Learning to Ground Social Reasoning in Multi-Person Non-Verbal Interactions](https://openreview.net/forum?id=OCToX2DQjz)

主会 · 海报 · 不推送 · 6.5/10

将多人视频中的非语言线索（注视轨迹与指示手势）结构化建模为社交事件，并用奖励信号让MLLM学会回答“谁在与谁互动”

**核心优势**　构建了290K问答对、46K视频、749小时的社交推理数据集，将高层社交QA与细粒度注视/手势事件身份一致地关联，并配套基准与Social Grounding Reward训练信号

**研究局限**　属于面向多模态大模型社交推理的基准与数据集工作，理论新颖性有限；摘要未给出定量增益幅度，且未明确说明该方法对神经科学或认知机制的可迁移价值

### HuPER：一种受人类启发的语音感知框架

[HuPER: A Human-Inspired Framework for Phonetic Perception](https://openreview.net/forum?id=Gq0mSArmWx)

主会 · 海报 · 简要提及 · 7.5/10

把语音感知建模为多路径自适应推理，仅用100小时数据就在五个英语基准上刷新音素特征错误率并零样本迁移到94种未见语言

**核心优势**　以人类感知为蓝本统一了自下而上声学证据、自上而下预期与词汇约束三条推理路径，并在极低数据条件下实现SOTA和强零样本跨语言泛化，同时全部开源。

**研究局限**　自训练依赖G2P转写生成伪标签，在弱证据与病理语音上的收益可能被标注噪声混淆；评测集中于音素/音素特征层面，缺少与神经生理数据或下游语言任务的系统性对齐验证。

**跨界价值**　语音感知是研究大脑预测处理和信息整合的经典模型系统。HuPER提供的自适应推理框架不仅与预测编码理论直接对话，其自训练策略也为神经科学中数据有限条件下的计算建模提供了方法学参考。

### 语言模型在自主导向学习任务中的目标选择与人类不同

[Language Model Goal Selection Differs from Humans&#x27; in a Self-Directed Learning Task](https://openreview.net/forum?id=VXGZ2512rF)

主会 · 海报 · 简要提及 · 7.4/10

大语言模型在自我导向学习中的目标选择系统性偏离人类，揭示其作为人类目标代理的根本性局限

**核心优势**　将认知科学的自我导向学习范式转化为评估LLM目标选择有效性的受控实验，跨五个前沿模型的系统比较提供了清晰的实证证据

**研究局限**　任务范式较为单一且源自特定认知科学实验，生态效度有限；未深入探讨偏离背后的机制性原因（如训练目标、表征差异），对神经科学直接方法学迁移价值有限

**跨界价值**　神经科学日益依赖大语言模型作为行为代理和实验助手，但本研究证明LLM在目标选择上与人类存在系统性差异。这警示领域内需谨慎使用LLM模拟人类行为，同时为研究目标导向学习的神经机制提供了计算层面的对照，有望推动更生物可信的AI模型发展。

### 利用心理物理注意分布进行眼动增强的奖励建模

[Leveraging Psychophysical Attentional Distribution for Gaze-Augmented Reward Modeling](https://openreview.net/forum?id=FYcuG9h4hx)

主会 · 海报 · 不推送 · 5.5/10

将阅读中的空间分级注意分布引入眼动增强奖励建模，为语言模型偏好对齐提供认知启发的监督信号

**核心优势**　把认知心理学关于字母识别与注意分配的成熟结论转化为可计算的注视分布先验，思路清晰且与人类阅读行为定性一致，为RLHF奖励建模提供了低成本、可解释的额外信号。

**研究局限**　方法增量偏小（在既有注视中心模型上加入空间分级分布），仅报告偏好预测准确率提升，缺少与强基线的大规模对比、跨数据集/跨模型泛化验证及下游对齐效果评估；&#x27;认知一致性&#x27;主要为定性观察，因果解释力有限。

### MixScentNet：基于多尺度图的香气混合物感知预测框架

[MixScentNet: A Multiscale Graph-based Framework for Predicting Scent Mixture Perception](https://openreview.net/forum?id=DXdKmHl3vd)

主会 · 海报 · 简要提及 · 6.5/10

混合气味图结构的自监督分子预训练，让嗅觉预测不再依赖稀缺的标注数据

**核心优势**　提出“混合气味即图”的建模范式与基于Mordred描述符的自监督预训练策略，并展示模型能复现嗅觉白现象，兼具方法原创性与心理物理学可解释性。

**研究局限**　综述摘要未披露具体数据集规模、基线设置与统计检验细节，混合层面标签稀缺导致证据强度有限，且嗅觉白复现仅属定性验证，缺乏与人类心理物理数据的严格定量对比。

### 古生物启发的视觉：从探索色彩视觉演化到启发相机设计

[Paleoinspired Vision: From Exploring Colour Vision Evolution to Inspiring Camera Design](https://openreview.net/forum?id=cB3qLL381r)

主会 · 海报 · 深度解读 · 7.0/10

用演化守恒优化在GPU上秒级重演视蛋白光谱敏感性演化，把古生物学假说变成可计算的机器视觉实验。

**核心优势**　提出视蛋白层与演化保守优化算法，将色彩视觉演化假说（早期哺乳类视觉、灵长类三色视觉、鱼类视杆蓝移等）统一到一个可快速验证的计算框架，并延伸至火星适应眼与相机滤光片设计，跨学科想象力强。

**研究局限**　&#x27;演化压力&#x27;以机器视觉识别准确率代理，与真实生态适应度差距较大；模型为高度简化视网膜模型，缺乏神经生理与行为生态数据验证；对演化生物学假说的检验多为定性复现，证据链偏弱。

### ST-DiffEye：基于联合扫描路径-轨迹建模的扩散式连续注视生成

[ST-DiffEye: Diffusion-based Continuous Gaze Generation via Joint Scanpath-Trajectory Modeling](https://openreview.net/forum?id=5MZl4W68FP)

主会 · 海报 · 简要提及 · 6.9/10

联合扫描路径与连续轨迹的扩散模型，把眼动的随机变异性当作需要建模的核心性质，并引入CRPS实现兼顾准确性与多样性的分布级评估。

**核心优势**　通过简单的输入输出通道扩展到扩散框架中联合建模两种眼动表征，并首次系统性地把proper scoring rule（CRPS）引入眼动生成评估。

**研究局限**　属于对已有扩散生成范式的增量式组合创新，通道拼接的耦合方式较为朴素；实验集中于视觉搜索与自由观看基准，缺乏神经机制层面的验证与跨数据集泛化分析。

### grounding gap：大语言模型如何以不同于人类的方式锚定抽象概念的意义

[The Grounding Gap: How LLMs Anchor the Meaning of Abstract Concepts Differently from Humans](https://openreview.net/forum?id=2A5nwxbEz2)

主会 · 海报 · 简要提及 · 8.1/10

用属性生成与评分实验揭示LLM抽象概念“接地鸿沟”：模型可显式恢复接地维度，但自由生成时不像人脑那样调用情感与内部状态

**核心优势**　以认知科学经典范式系统复制21个前沿/开源LLM，给出可量化的人类天花板对比（r&gt;0.9 vs r&lt;0.38），并用稀疏自编码器把行为层面鸿沟定位到模型内部特征层面，架起认知神经科学与可解释AI的桥梁。

**研究局限**　本质为行为与表征相关性分析，缺乏因果干预与神经机制对照；属性生成范式对抽象概念覆盖有限，SAE特征解释性存疑，且未直接回答接地差异是否影响下游推理或安全性。

**跨界价值**　神经科学致力于理解大脑如何表征抽象概念，而该研究通过对比LLM与人类在概念属性生成上的差异，凸显了情感和社会体验在概念接地中的关键作用。这为研究概念表征的神经机制提供了可检验的计算假设，并启发了对语义记忆、情感加工和社会认知交互作用的思考。

### The Prestige：利用魔术表演基准测试认知视觉推理

[The Prestige: Benchmarking Cognitive Visual Reasoning using Magic Tricks](https://openreview.net/forum?id=NukyOvsfZy)

数据与评估轨 · 海报 · 不推送 · 6.3/10

用专业魔术表演构建视频理解基准，揭示视觉语言模型在认知推理上与人类的巨大差距

**核心优势**　巧妙的基准设计：魔术表演中的误导天然要求时序追踪与反事实因果推理，为VLM视频理解提供了生态效度高的压力测试，并系统刻画了人机评分分歧与失败模式。

**研究局限**　作为NeurIPS数据集与评测类论文，主要贡献是基准与经验发现而非理论或方法突破；任务局限在魔术场景，规模与泛化证据有限，对神经科学的直接迁移较弱。

### 迈向真实世界人类行为模拟：在长时程、跨场景、异质行为轨迹上基准测试大语言模型

[Towards Real-world Human Behavior Simulation: Benchmarking Large Language Models on Long-horizon, Cross-scenario, Heterogeneous Behavior Traces](https://openreview.net/forum?id=vRhFNoAPNv)

数据与评估轨 · 海报 · 简要提及 · 7.7/10

首个完全基于真实数据的长时程跨场景用户行为模拟基准，揭示LLM存在“正面平均人”、超活跃、人格同质化与乌托邦偏差的结构性失真

**核心优势**　用真实跨场景长时程行为轨迹构建基准，并系统比较模拟与真实行为，量化了LLM用户模拟器的结构性偏差（乐观偏差、个体差异与长尾行为丢失），对高保真模拟研究有明确诊断价值

**研究局限**　属于基准与评估类工作，未提出缓解偏差的新方法；真实行为数据的场景覆盖与隐私伦理边界、跨人群泛化性仍待检验；与神经科学决策建模的直接关联较弱

**跨界价值**　神经科学日益关注自然情境下的长时程行为，但缺乏统一基准来评估行为预测模型。OmniBehavior提供了真实世界行为轨迹的标准化评测框架，有助于神经科学家检验行为模型的外在效度，并启发跨场景行为泛化的神经计算机制研究。

### 人类与机器因果认知的两种时间架构

[Two Temporal Architectures of Human and Machine Causal Cognition](https://openreview.net/forum?id=duHo1qPNcq)

立场论文轨 · 录用 · 简要提及 · 6.2/10

以柏格森式“绵延”与“空间化时间”的区分，论证人机因果认知存在范畴性不同的时间架构，并提出“拟人化能力膨胀”和膨胀分数来重新校准多模态AI因果评测的假设。

**核心优势**　用人文学与现象学资源（休谟、柏格森、塞尚的知觉实践）提出一个可操作的概念区分（时间作为基底 vs 时间作为维度），并把该区分落成可量化的膨胀分数，为批评现行多模态因果基准提供了统一抓手。

**研究局限**　作为立场论文，核心经验证据仅为五个视觉语言模型的初步观察，缺乏预注册、统计检验与消融，膨胀分数的构念效度与外部效度尚未验证；哲学论证与量化指标之间的桥接偏思辨，对神经科学读者的直接实证贡献有限。

### SR-Prominence：用于感知加权超分辨率伪影评估的众包协议与数据集套件

[SR-Prominence: A Crowdsourced Protocol and Dataset Suite for Perceptually-Weighted Super-Resolution Artifact Evaluation](https://openreview.net/forum?id=GJzL4oNx1s)

数据与评估轨 · 海报 · 不推送

该研究聚焦于图像超分辨率伪影的感知评估与数据集构建，属于计算机视觉领域，与神经科学无直接关联或明确迁移价值。

## 脑启发计算与神经形态（50 篇）

### 当演化作弊：冻结权重基线揭示演化脉冲神经网络中静态求解器的干扰

[When evolution cheats: Frozen-weights Baselines reveal static-solvers interference in evolved plastic spiking neural networks](https://openreview.net/forum?id=eM1YG0hXNB)

主会 · 海报 · 深度解读 · 7.3/10

冻结权重双相评估揭示进化脉冲网络中静态解题者干扰，将灭绝机制重新定位为区分先天结构与终生适应的诊断工具。

**核心优势**　提出简洁可复用的冻结/可塑双相评估协议与2×2因子设计，在三个任务上系统分离遗传结构与STDP在线学习的贡献。

**研究局限**　主要结论基于NEAT+STDP与mutable cart-pole等相对受限的基准，缺乏与更大规模网络、其他可塑性规则及真实神经数据的对照验证。

### 预测编码动力学的控制论近似

[A Control-Theoretic Approximation to Predictive Coding Dynamics](https://openreview.net/forum?id=F4cKpRSPTz)

主会 · 海报 · 深度解读 · 7.5/10

用控制论视角统一预测编码与深度反馈控制，证明DFC是PC在不动点附近的局部近似，为生物合理学习算法搭建理论桥梁。

**核心优势**　给出PC与DFC之间的解析近似关系，并刻画深度、非线性与偏离平衡时的系统偏差，理论贡献清晰且可操作。

**研究局限**　实验仅在MNIST/FashionMNIST浅层网络上验证，缺乏大规模、深层或真实神经数据支撑，近似误差的定量边界仍不明确。

### 一种自动发现符号局部学习规则的方法

[A method to automatically discover symbolic local learning rules](https://openreview.net/forum?id=k34hp1xwIt)

主会 · 海报 · 简要提及 · 7.5/10

通过符号回归自动发现可替代反向传播的稀疏、可解释的局部学习规则，为连接AI能效与生物可塑性机制提供方法论桥梁

**核心优势**　用Penrose图记法构造单项式字典、以逐层多项式损失回归的方式，把&#x27;局部学习规则发现&#x27;从手工设计变为可自动化的符号搜索问题，并在多任务上验证了层间非平凡交互带来的全局损失下降，方法框架本身具有较强通用性和可扩展性

**研究局限**　实验仅在小型多层网络和极小数据集上验证，尚无大规模架构或真实基准上的可扩展性证据；&#x27;生物合理性&#x27;更多是类比式论述而非由神经生理数据约束或检验；稀疏性带来的可解释性主张缺乏定量评估标准，且与MLP基线的公平性比较需更严格对照

**跨界价值**　神经科学长期关注生物神经系统如何利用局部突触可塑性实现全局学习，而反向传播因缺乏生物学可行性而备受争议。该方法自动搜索可解释的局部学习规则，为连接生物可塑性与机器学习架起桥梁，对计算神经科学和类脑智能研究具有重要启发。

### AuGhostmentation：眼睛从未静止——为何CNN应当静止？

[AuGhostmentation: The Eyes Never Stand Still—$\\textit{Why Should CNNs?}$](https://openreview.net/forum?id=UrYjjK6We7)

主会 · 海报 · 简要提及 · 6.0/10

将灵长类眼动产生的视网膜拖影（intra-saccadic ghosting）转化为前端数据增强，提升CNN对图像腐蚀的鲁棒性并诱发形状偏置。

**核心优势**　以可量化的眼动统计为生物先验，将视网膜持续性/微扫视拖影作为即插即用的数据增强前端，在ResNet-18、VOneNet和ResNet-50上均观察到腐蚀鲁棒性的一致提升，且与VOneNet等生物启发架构兼容。

**研究局限**　机制层面仍停留在现象学模拟（叠加淡化鬼影），缺乏对LGN/V1时空滤波的显式建模与神经生理验证；鲁棒性证据主要依赖Tiny ImageNet-C/ImageNet-100-C等合成腐蚀基准，真实世界分布偏移与跨架构、跨数据集的泛化性尚不充分；作为NeurIPS方法论文，其神经科学解释（形状偏置、人类对齐）证据偏弱。

### 增广拉格朗日预测编码

[Augmented Lagrangian Predictive Coding](https://openreview.net/forum?id=CBiJrxWtct)

主会 · 海报 · 深度解读 · 7.4/10

用增强拉格朗日乘子把误差约束注入预测编码，使纯局部权重更新逼近反向传播梯度，并在深窄网络中显著缩小性能差距。

**核心优势**　将约束优化中的增强拉格朗日方法引入预测编码，在保持推理预算的前提下让逐层局部更新对齐 BP 梯度；线性网络有精确均衡的理论论证，并首次系统刻画了“弹道式”信用传播与扩散式信用传播的动力学差异。

**研究局限**　证据主要是仿真基准（深度至 128 的 MLP 类网络），缺少真实神经数据和生物可塑性约束下的验证；理论保证仅限线性情形，非线性部分的收敛与最优性缺乏严格证明，对“更接近生物实现”的宣称也缺乏实证支持。

### 超越低通动力学：具有共振神经元的频率选择性脉冲储层

[Beyond Low-Pass Dynamics: Frequency-Selective Spiking Reservoirs with Resonant Neurons](https://openreview.net/forum?id=w4gGQ1ybW6)

主会 · 海报 · 深度解读 · 7.2/10

用异构谐振-发放神经元替代LIF，构建频率选择性脉冲储备池，在保持事件驱动能效的同时提升时序分类精度。

**核心优势**　将谐振神经元引入液态状态机，在十个跨模态基准（时间序列、序列图像、音频脉冲、神经形态视觉）上系统验证频率选择性动力学对表征质量的提升，并给出与无脉冲振荡储备池的能耗对比。

**研究局限**　核心思路是已有谐振神经元与储备池计算的组合式改进而非全新范式；基准多为中小规模分类任务，缺乏大规模真实神经形态硬件部署与生物合理性验证，能效比较的基线也较有限。

### 因果片段：逐片分析与改进脉冲神经网络

[Causal pieces: analysing and improving spiking neural networks piece by piece](https://openreview.net/forum?id=vmQvISAYfP)

主会 · 海报 · 深度解读 · 7.5/10

用可解释的“因果片段”结构将脉冲网络的表达能力、可训练性与初始化质量联系起来，为SNN分析提供ANN式理论工具

**核心优势**　概念原创性强，在单脉冲LIF网络的解析框架下将局部Lipschitz连续性、逼近误差下界与训练成功率的经验相关性统一在同一理论工具中，兼具理论深度与实用指导价值。

**研究局限**　核心理论依赖大膜时间常数等理想化假设，经验部分仅显示相关而非因果，缺乏多随机种子、多种初始化策略的系统消融及对更复杂脉冲编码和深层网络的验证。

### 回声学习实现生物学上合理的时间信用分配

[Echo learning enables biologically plausible temporal credit assignment](https://openreview.net/forum?id=3ew4yPTGyN)

主会 · 海报 · 深度解读 · 7.6/10

用可逆回声相位替代BPTT，实现时空局部且恒内存的生物合理时间信用分配

**核心优势**　从哈密顿量时空和可分离性推导出精确等于BPTT梯度的局部学习规则，并在振荡RNN上与e-prop和截断BPTT做了实证对比。

**研究局限**　核心精确性依赖可逆性与自伴性等强约束，放宽后仅靠稳态损失近似恢复梯度质量；基准限于时间序列分类/回归，尚未在真实神经数据或大规模任务中验证。

### 基于输入驱动无导数更新的深度脉冲神经网络高效训练

[Efficient Training of Deep Spiking Neural Networks with Input-Driven Derivative-Free Updates](https://openreview.net/forum?id=Q8vwmOQdzh)

主会 · 海报 · 简要提及 · 6.5/10

用输入驱动的无导数更新替代替代梯度，让SNN训练摆脱膜电位读取并提升对抗鲁棒性

**核心优势**　提出IDDFT框架，在不访问内部膜电位、不进行时间反向传播的条件下构建误差信号，显著降低计算与内存开销，并提升神经形态硬件兼容性与对抗攻击下的鲁棒性。

**研究局限**　性能仅与BPTT/现有方法&#x27;相当&#x27;而非超越，评测集中于CIFAR/Tiny-ImageNet等视觉分类基准，缺少神经形态硬件实测与更多任务/架构的泛化证据，理论分析偏局部。

### 概率脉冲神经网络的滤波迹在线变分训练

[Filtered-Trace Online Variational Training for Probabilistic Spiking Neural Networks](https://openreview.net/forum?id=LRJMHwjMmy)

主会 · 海报 · 简要提及 · 6.6/10

用有限维马尔可夫迹将概率脉冲网络的变分训练变为在线更新，摆脱BPTT随序列长度增长的存储开销。

**核心优势**　在离散时间SRM动力学下给出了截断偏差随horizon R指数衰减的理论保证，并设计了一族在线估计器，将内存占用从O(T)降为与时间跨度无关。

**研究局限**　实验证据明显偏弱：仅用合成数据和N-MNIST小规模数据集验证，缺乏更大规模基准（如SHD、DVS-Gesture）或真实神经数据的对比；偏差衰减仅在高斯核等特定核衰减条件下成立，通用性受限；与现有BPTT方法的精度差距和计算开销对比不充分。

### GramStatTexNet：高效、可解释、受神经启发的纹理合成分析

[GramStatTexNet: Efficient, Interpretable, and Neuro-Inspired Texture Analysis-by-Synthesis](https://openreview.net/forum?id=2wrNMRgCc2)

主会 · Spotlight · 不推送 · 6.7/10

将经典Gabor金字塔与Gramian相关统计结合，构建可命名的结构化纹理表示，实现可解释、可分解的纹理分析与合成。

**核心优势**　每个统计量带有明确的滤波器家族身份，使合成保真度可按家族分解，并提供低维可解释嵌入，兼顾神经科学启发与深度生成灵活性。

**研究局限**　主要面向纹理合成这一受限任务，与生物视觉的直接验证（如神经响应预测）尚不充分，合成质量仅&#x27;有竞争力&#x27;而非超越主流深度模型。

### 稠密联想记忆的超参数迁移

[Hyperparameter Transfer for Dense Associative Memories](https://openreview.net/forum?id=f9niZbxnAU)

主会 · 海报 · 不推送

该研究聚焦于AI架构DenseAM的超参数迁移工程问题，与神经科学问题无直接关联或明确迁移价值。

### 学习用脉冲玩转：表征、预测与工程化脉冲储备池计算中的无监督可塑性规则

[Learning to play with spikes. Characterizing, predicting, and engineering unsupervised plasticity rules for spiking reservoir computing](https://openreview.net/forum?id=tgSNcsvbz9)

主会 · 海报 · 深度解读 · 7.7/10

用脉冲储层网络打Pong，揭示无监督可塑性规则的机制特征，并用模拟推断直接设计高性能规则

**核心优势**　将元学习得到的可塑性规则族系统刻画为可解释、可迁移的机制特征，并用基于模拟的推断在高分区域采样，超越原分布性能

**研究局限**　任务范围较窄，主要限于Pong和延迟匹配识别，机制特征的普适性和与生物可塑性的对应仍需更广泛验证

### 环路对齐：预测编码中通过独立赫布可塑性实现自组织的权重转置

[Loop alignment: Self-organized Weight Transpose in Predictive Coding through Independent Hebbian Plasticity.](https://openreview.net/forum?id=yyy2M0dK0r)

主会 · 海报 · 深度解读 · 7.6/10

随机反馈权重下预测编码环路可自发对齐为前馈权重的转置，为权重传输问题提供自组织解

**核心优势**　以Loop Alignment现象将随机反馈与预测编码推理动力学耦合，给出精确权重更新与收敛条件，并在共享多任务环路中验证其鲁棒性

**研究局限**　证据主要停留在MNIST/Fashion-MNIST小型网络与简化循环结构，缺乏真实多核团回路的解剖约束、规模扩展与非线性深度网络的严格验证

### 脉冲神经网络中可学习时间常数的膜敏感性与部署脆弱性

[Membrane Sensitivity and Deployment Fragility of Learnable Time Constants in Spiking Neural Networks](https://openreview.net/forum?id=wa6O4eAtIZ)

主会 · 海报 · 深度解读 · 7.7/10

揭示可学习膜时间常数在脉冲神经网络中的部署脆弱性，并提出零推理开销的膜敏感性正则化（MARS）来恢复鲁棒性。

**核心优势**　将硬件失配下的精度崩溃归因于一阶灵敏度Ψ=∂V/∂β，给出可在线递推的每层单状态实现，并在前馈/循环/卷积/残差SNN、20%变异系数及量化/阈值扰动下系统验证，将损失从最高27.3个百分点压到0.8以下。

**研究局限**　理论保证仅覆盖前馈网络的最坏情况界，典型情况诊断依赖代理线性化近似；实验以仿真硬件失配为主，缺乏真实神经形态芯片部署验证，且任务集中于时序依赖基准，跨模态泛化证据有限。

### 神经启发的逆向学习用于规划与控制

[Neuro-Inspired Inverse Learning for Planning and Control](https://openreview.net/forum?id=FF1dzX9agi)

主会 · 海报 · 深度解读 · 7.1/10

神经启发的逆向学习框架，用一次前向传播生成完整动作序列，在D4RL迷宫与蚂蚁迷宫任务上超越离线强化学习和扩散规划器，且推理算力低1-2个数量级。

**核心优势**　将分层配对的前向/逆向内部模型、开环多步运动指令和序列化动作组织三条神经科学原理形式化为可端到端训练的Inverter框架，并在多个D4RL基准上以显著更低的推理成本取得一致提升。

**研究局限**　神经科学启发的合理性主要停留在类比层面，缺乏与生物运动控制数据的直接对照；基准局限于maze2d和antmaze两类导航任务，向高维连续控制、真实机器人及更广泛具身场景的泛化尚未验证；前向模型被利用（forward-model hacking）的失败模式提示训练数据覆盖仍是关键瓶颈。

### 神经元自适应提升脉冲神经网络表征容量与鲁棒性

[Neuronal Self-Adaptation Enhances Capacity and Robustness of Representation in Spiking Neural Networks](https://openreview.net/forum?id=zcRb4le7TY)

主会 · 海报 · 简要提及 · 6.4/10

借鉴生物钾通道自调节机制设计KvLIF神经元，以极低计算开销同时提升脉冲神经网络的信息容量与抗噪鲁棒性

**核心优势**　将生物钾通道的自适应电导机制凝练为可微分、可部署的辅助电导状态，在静态图像与神经形态数据集上统一验证了精度与鲁棒性的双重增益，兼具生物合理性与硬件友好性

**研究局限**　属于对LIF神经元的功能性增量改进而非范式级突破，增益幅度与消融的充分性需与更复杂的自适应神经元模型及更强基线对比，且摘要未体现神经科学层面的可检验预测或大规模神经形态硬件实测

### 基于局部可塑性和树突计算的源分离规范网络

[Normative Networks for Source Separation via Local Plasticity and Dendritic Computation](https://openreview.net/forum?id=umx56IGgGL)

主会 · Spotlight · 深度解读 · 7.5/10

从正则化二阶熵最大化推导出仅依赖局部突触可塑性与树突误差计算的在线盲源分离网络，为规范计算与生物可塑性之间架起桥梁

**核心优势**　提出预测熵最大化框架，将树突实现的误差驱动前馈学习、Hebbian侧抑制与输出非线性统一在同一目标函数下，并给出替代误差的显式谱界以刻画近似何时成立。

**研究局限**　证据几乎全部来自数值仿真与合成数据基准，缺乏与真实神经活动（如皮层群体记录）的对照，对生物真实性的论证止步于机制可行性层面；谱界依赖对源分布的具体假设，真实结构化源上的在线性能与收敛保证仍不明确。

### 并行定点脉冲神经元：用于脉冲神经网络的高效训练

[Parallel Fixed-Point Spiking Neurons for Efficient Training of Spiking Neural Networks](https://openreview.net/forum?id=aUNVuXFPLe)

主会 · 海报 · 深度解读 · 7.1/10

将LIF脉冲神经元动力学重构为不动点映射，实现全时间步并行训练，兼顾效率与性能

**核心优势**　不动点重表述配合可学习时间传播算子，在消除时间递归串行依赖的同时保留任务自适应的时间建模能力，并在事件识别、语音、时间序列等多域任务上验证了效率与精度的平衡。

**研究局限**　缺乏与最新并行SNN方法（如并行脉冲 Transformer/状态空间模型）的系统对比及理论收敛保证，可学习算子的生物可解释性与大规模硬件实测效率尚不明确。

### 稳健推理需要内部时间，而非仅靠规模

[Robust Reasoning Requires Internal Time, Not Scale Alone](https://openreview.net/forum?id=vMxjno89df)

立场论文轨 · 录用 · 简要提及 · 7.3/10

观点文章主张稳健推理需要架构内在的时间结构，而不仅是模型规模，并提出双层架构：具私有时间动态的专家处理器群加共享当下的短时工作空间。

**核心优势**　将心理测量学、全局工作空间理论与神经绑定理论整合为可检验的架构假设，并提出关于内部时间轨迹、同步模式与自适应计算的明确可证伪预测，对AI与计算神经科学交叉对话具有启发性。

**研究局限**　作为立场文章缺乏原创实验证据；内部时间、共享当下等核心概念操作化不足，与现有连续思维机、自适应计算等工作的边界和增量贡献界定不够清晰；对神经科学读者而言，其严谨性与可迁移性仍待实证支撑。

**跨界价值**　该文虽非神经科学实验研究，但它提出的“内部时间”概念直接关联神经科学中长期关注的时序编码、序列生成与内在动力学问题。对计算与系统神经科学家而言，它提供了一个反向检验机会：生物神经系统如何以内在时间支撑推理，或可成为改进人工推理架构的原理来源，具有跨领域理论借鉴价值。

### 感觉运动世界模型：通过逆动力学实现行动感知

[Sensorimotor World Models: Perception for Action via Inverse Dynamics](https://openreview.net/forum?id=InDOasTozM)

主会 · 海报 · 深度解读 · 7.2/10

逆动力学正则化一举解决JEPA式世界模型的表征坍缩与动作对齐问题，实现无冻结编码器的端到端离线世界模型训练

**核心优势**　用单一逆动力学正则项同时防止表征坍缩并诱导动作对齐的可控表征，摆脱了EMA、冻结编码器和复杂潜变量正则化等工程技巧，方法简洁且概念自洽

**研究局限**　实验仅限简单2D/3D控制任务，缺乏高维视觉输入、真实机器人或复杂具身场景的验证，与主流世界模型基线的对比规模和深度有限，证据强度不足以支撑顶刊级主张

### SICAF：面向脉冲神经网络自监督事件光流的时变聚焦瓶颈

[SICAF: Time-Varying Focus Bottleneck for Self-Supervised Event-Based Optical Flow with Spiking Neural Network](https://openreview.net/forum?id=SNh0Hj5bcG)

主会 · 海报 · 简要提及 · 6.9/10

将脉冲神经网络中的时序聚焦瓶颈与自监督事件光流结合，在无标签条件下实现紧凑时空表征学习

**核心优势**　把信息压缩与时间显著性保持建模为带时间调制的约束优化，配合可学习时间注意力估计器，在MVSEC上AEE提升8.14%，白盒对抗鲁棒性提升12.80%

**研究局限**　属于在事件光流这一细分任务上的架构与训练策略改进，缺乏与更广泛神经科学理论或跨任务泛化的验证；对比基线主要限于自监督SNN方法，且依赖作者自选数据集与攻击设置

### Spike-SFT：面向高效脉冲神经网络的选择性参数增强与融合

[Spike-SFT: Selective Parameter Enhancement and Fusion for Efficient Spiking Neural Networks](https://openreview.net/forum?id=3Td9h2rVyH)

主会 · 海报 · 不推送 · 6.2/10

利用预训练脉冲神经网络权重近零集中的特性，实现低成本的参数高效微调与权重空间模型融合

**核心优势**　将参数高效微调与基于脉冲统计校准的模型融合结合，在保持SNN能效优势的同时降低了适配成本

**研究局限**　仍属工程组合式改进，缺乏理论保证与神经科学洞见；权重近零即低影响的假设在阈值动态下未必普遍成立，基准与基线范围有限

### 脉冲作为检测器：面向时间序列异常检测的相位条件化脉冲动力学

[Spikes as Detectors: Phase-Conditioned Spiking Dynamics for Time-Series Anomaly Detection](https://openreview.net/forum?id=U8hMwVUl0r)

主会 · 海报 · 不推送

该研究将LIF脉冲神经元用于时间序列异常检测，属于机器学习方法学应用，未直接探索神经科学问题或脑机制。

### 休眠脉冲神经元：一种面向高效脉冲神经网络的状态驱动机制

[The Dormant Spiking Neuron: A State-Driven Mechanism for Efficient Spiking Neural Networks](https://openreview.net/forum?id=fmUnrAKlSL)

主会 · 海报 · 不推送 · 6.5/10

用可训练的休眠门控剪掉脉冲神经元持续阈下动态的隐性算力开销，在ImageNet上以更低能耗反超基线精度

**核心优势**　首次把突触后神经元的持续阈下计算作为独立于输入稀疏性的能耗来源系统量化，并给出端到端可训练、与输入驱动稀疏性正交的状态驱动稀疏范式，能耗降低40%-70%且精度不降反升

**研究局限**　仍属脉冲神经网络能效工程层面的增量创新，生物合理性与神经科学解释有限；增益主要在ResNet类视觉骨干与分类任务上验证，向其他架构、时序任务与真实神经形态硬件的泛化尚不清楚，且依赖代理梯度训练

### 突触强度在RNN学习与结构鲁棒性中的作用

[The Role of Synaptic Strength in Learning and Structural Robustness in RNNs](https://openreview.net/forum?id=bz6Q9nPl9F)

主会 · 海报 · 深度解读 · 7.3/10

突触强度与低秩结构共同决定RNN的学习速度与抗损伤鲁棒性，为神经科学任务训练网络提供“强初始、弱学习”的设计原则。

**核心优势**　系统对比强/弱突触初始化在多种RNN（vanilla与gated）和多个任务上的学习动力学与结构鲁棒性，并给出随网络规模变化的标度趋势，概念框架清晰。

**研究局限**　以计算模拟和理论论证为主，缺乏与真实神经数据或生物实验的对照；任务和网络规模有限，结论的生物学外推需谨慎。

### 以感知换结构：基于神经启发的结构化建模的稀疏IMU-EMG指尖力估计

[Trading Sensing for Structure: Sparse IMU-EMG Fingertip Force Estimation via Neuro-inspired Structured Modeling](https://openreview.net/forum?id=37ByakECcQ)

主会 · 海报 · 不推送 · 6.3/10

用神经启发的结构先验，从稀疏IMU-EMG信号中恢复手指力，探索“感知密度与结构归纳偏置”的权衡

**核心优势**　将感觉运动控制的分层通路（情境条件前馈与肌电条件调制）显式编码为网络结构，在极少传感器下逼近密集传感性能，为可穿戴力估计提供可解释的结构化范式。

**研究局限**　神经启发主要停留在架构类比层面，缺乏对神经机制的定量验证或可检验预测；实验限于多用户抓取数据集，跨任务、跨设备及长期泛化性未验证，对神经科学读者的直接理论贡献有限。

### 用于学习稳定二值表示的复合激活函数

[A Composite Activation Function for Learning Stable Binary Representations](https://openreview.net/forum?id=w5Om6MXAow)

主会 · 海报 · 不推送 · 6.0/10

一种重尾复合激活函数HTAF，让脉冲网络、二值网络和Heaviside深度网络能用标准梯度法稳定训练离散表征

**核心优势**　理论刻画了零附近的大梯度质量与尾部缓慢衰减，并在SNN、BNN、深层Heaviside网络及可解释ICBM中给出跨架构验证，兼具理论分析与工程落地

**研究局限**　属于平滑替代激活函数的渐进式改进，核心思想与直通估计、退火sigmoid等路线高度重叠，缺少与主流二值训练方法的系统性对比和大规模基准；ICBM的解释性验证偏弱，神经科学相关性停留在方法学层面

### AdderDiff：具有注意力增强的全加法脉冲扩散模型

[AdderDiff: All-Addition Spiking Diffusion Models with Attention Enhancement](https://openreview.net/forum?id=9bpunbjC2G)

主会 · Spotlight · 不推送 · 6.7/10

全加法脉冲扩散模型通过三元脉冲神经元与膜电位注意力，在推理阶段仅用加法运算实现高能效生成，为低功耗神经形态计算与生成式AI的交叉提供可行路径。

**核心优势**　严格贯彻全加法推理约束，结合非负三元脉冲神经元与重参数化技巧，在减少时间步的同时超越同类SNN生成模型，能效导向明确。

**研究局限**　仅在常规基准上验证，缺乏与主流ANN扩散模型在同等生成质量下的直接能效对比；全加法约束可能限制表达能力和大规模扩展性，神经科学相关性较弱。

### BitShift-RoPE：面向脉冲神经网络Transformer的零FLOP相对位置编码

[BitShift-RoPE: Zero-FLOP Relative Positional Encoding for Spiking Neural Network Transformers](https://openreview.net/forum?id=hlVtSHax4T)

主会 · 海报 · 不推送 · 5.4/10

用离散循环移位替代浮点三角旋转，为脉冲神经网络Transformer实现零FLOP且保二值性的相对位置编码

**核心优势**　精准击中SNN-Transformer部署的关键痛点——浮点位置编码破坏二值稀疏性；方法简洁优雅，将多尺度指数衰减频率解析映射为整数移位步，并扩展到2D正交空间，理论上闭环且工程可行。

**研究局限**　评测均为中小规模基准（时间序列、文本、图像分类），缺乏大规模预训练、长序列外推与真实神经形态硬件上的能效实测；与主流浮点/混合精度Transformer的精度差距及神经科学相关性未讨论，影响力受限于SNN社区内部。

### BLANP：通过对偶节点扰动实现内存高效的无反向传播局部训练

[BLANP: Memory-Efficient Backpropagation-Free Local Training via Antithetic Node Perturbation](https://openreview.net/forum?id=446EXQoY2A)

主会 · 海报 · 不推送 · 6.6/10

无需反向传播的逐层局部训练框架，用对偶扰动估计器在两次前向传播内实现近反向传播性能，显著降低深度网络训练的内存与流水线约束。

**核心优势**　对偶扰动公式抵消偶数阶偏差项，仅用两次前向传播获得一阶精确梯度估计；BLANP-Exact在CIFAR-10上超越此前最佳局部学习方法2.40%，与反向传播基线仅差3.90%，且内存不随深度增长。

**研究局限**　实验仅限MNIST、Fashion-MNIST、CIFAR-10等小规模基准与MLP/浅层卷积架构，未在ImageNet级任务、Transformer或深度残差网络上验证；与反向传播仍有可感知的性能差距，理论收敛保证有限。

### CTM-AI：受意识模型启发的多智能体智能演化

[CTM-AI: Evolving Multi-Agent Intelligence Inspired by a Model of Consciousness](https://openreview.net/forum?id=zC3DNpexKf)

主会 · 海报 · 不推送 · 7.0/10

受意识理论启发的多智能体架构：CTM-AI将全局工作空间竞争机制工程化，实现可迭代进化的AI系统。

**核心优势**　将意识模型（CTM）转化为可运行的多智能体系统，在工具使用与多模态任务上取得可观性能提升，并提供了理论到工程的可测试闭环。

**研究局限**　&#x27;意识启发&#x27;的表述易被过度解读，缺乏对意识相关机制的直接神经科学验证；性能提升的归因（究竟来自CTM结构还是集成规模/工程调优）不够清晰，基准测试范围仍偏窄。

**跨界价值**　意识理论长期缺乏可检验的计算实现，CTM-AI将全局工作空间等概念转化为多智能体系统，为神经科学提供可模拟、可实验的框架，并可能推动对意识神经相关物的新假设。

### 分布式阶分数阶脉冲神经网络

[Distributed-Order Fractional Spiking Neural Network](https://openreview.net/forum?id=SDhAA8uvvX)

主会 · 海报 · 简要提及 · 7.0/10

用可学习的分布式分数阶导数让脉冲神经元在统一框架内获得多时间尺度记忆，性能提升几乎零额外开销。

**核心优势**　将分布式阶分数阶ODE引入SNN神经元动力学，用Grünwald–Letnikov离散实现可训练，并在神经形态分类、事件相机检测、静态图像分类和图学习四类任务上与多种时序神经元（P-LIF、TC-LIF、TS-LIF）严格对比，增益一致且开销可忽略。

**研究局限**　本质是已有分数阶SNN的阶数加权推广，理论新颖性有限；对多尺度记忆优势缺乏可解释的机理分析（如阶数分布学到了什么、与任务时间常数关系），且主要在中小规模基准上验证，未与大规模Transformer/SSM类时序模型或神经科学实验数据对接。

### 语言模型需要睡眠吗？用于改进在线推理的离线循环机制

[Do Language Models Need Sleep? Offline Recurrence for Improved Online Inference](https://openreview.net/forum?id=9iKWH7TwxX)

主会 · 海报 · 简要提及 · 7.9/10

借鉴睡眠巩固机制，让大语言模型在离线“睡眠”阶段将上下文压缩进快权重，从而在不增加在线延迟的前提下提升长程推理能力。

**核心优势**　睡眠式离线递归巩固的思路兼具生物学隐喻与工程可行性；在SSM-注意力混合模型失效的数学推理任务上展示增益，且性能随睡眠时长N单调提升，机制证据较清晰。

**研究局限**　仅在受控合成任务与单一数学推理任务上验证，缺乏大规模真实场景与基线公平对比；快权重局部学习规则的泛化性、睡眠计算开销与稳定性尚未充分评估，生物学对应也偏隐喻。

**跨界价值**　神经科学关注睡眠在记忆巩固中的作用，而该研究将这一生物学概念转化为计算模型中的离线优化策略，为理解睡眠的计算功能提供了可测试的框架，并可能启发受生物学启发的AI架构设计。

### 别让脉冲翻转：面向鲁棒脉冲神经网络的边界重塑学习

[Do Not Let Spikes Flip: Margin-Resculpted Learning for Robust Spiking Neural Networks](https://openreview.net/forum?id=R7E5DE5F3A)

主会 · 海报 · 不推送 · 6.3/10

从脉冲翻转率与阈值裕度占用这一SNN特有视角重构对抗鲁棒性训练目标，而非照搬ANN范式

**核心优势**　提出可训练的脉冲翻转率代理指标与活动自适应边界正则，在静态与事件数据集、不同架构与代理梯度函数下验证一致性提升，问题刻画贴合SNN的离散脉冲本质。

**研究局限**　仍是针对对抗扰动的经验性正则化改进，缺乏形式化鲁棒性保证；评估限于中小规模数据集与主流攻击，对神经形态硬件部署、大规模脉冲Transformer及与ANN鲁棒性基线的公平比较不足，理论贡献有限。

### FiTS：通过频率选择性与时间塑形实现可解释脉冲神经元

[FiTS: Interpretable Spiking Neurons via Frequency Selectivity and Temporal Shaping](https://openreview.net/forum?id=xukoeVXJJ9)

主会 · Spotlight · 简要提及 · 6.6/10

将单个脉冲神经元的时域计算分解为可解释的频率选择性与群延迟调制，让LIF神经元自带频率-时间组织。

**核心优势**　把频率选择性和群延迟这两类信号处理概念内嵌到神经元动力学中，使网络无需循环连接或延迟机制即可改善听觉时序任务，并输出神经元级可解释摘要。

**研究局限**　验证局限于简单前馈SNN和听觉基准，与强时序SNN基线仅持平；缺乏大规模任务、多模态及神经生物学数据对照，内部机制（如目标频率参数化的因果作用）消融不足。

### 遗忘并非总是坏事：一种受神经启发的记忆修复机制用于修复被投毒的LLM智能体

[Forgetting is Not Always Bad: A Neuro-Inspired Memory Repair Mechanism for Poisoned LLM Agents](https://openreview.net/forum?id=8IiBySCaAn)

主会 · 海报 · 不推送 · 6.4/10

借鉴神经科学的弱激活引发记忆消退机制，提出免训练的内存修复框架DREAM，实现对LLM智能体被投毒记忆的选择性遗忘

**核心优势**　将神经科学中记忆再巩固与消退的理论转化为可操作的LLM智能体内存修复流程，在多种攻击场景下将后门攻击成功率降低95%以上，并显著提升运行效率

**研究局限**　神经科学灵感停留在类比层面，缺乏对生物记忆机制的定量建模与验证；实验主要基于特定攻击模式和基准任务，跨领域泛化性和真实部署中的鲁棒性仍需检验

### FreshMem：受大脑启发的频率-空间混合记忆用于流式视频理解

[FreshMem: Brain-Inspired Frequency-Space Hybrid Memory for Streaming Video Understanding](https://openreview.net/forum?id=KQx04YvcFT)

主会 · 海报 · 不推送 · 6.2/10

受大脑对数感知与记忆巩固启发的频率空间混合记忆，实现高效流式视频理解

**核心优势**　将多尺度频率记忆与空间缩略图记忆结合以兼顾短期保真与长期连贯，在StreamingBench等基准上显著超越Qwen2-VL基线并达到SOTA，且具备即插即用和低成本分量微调优势。

**研究局限**　脑启发仅停留在类比层面，缺乏与神经科学机制的实证对应；增益主要来自工程集成与基准调优，理论新颖性和跨领域可迁移性有限。

### 神经结构推理器：一种用于结构化知识推理的类脑架构

[Neural Structural Reasoner: A Brain-inspired Architecture for Reasoning over Structured Knowledge](https://openreview.net/forum?id=t8iDmsYS6X)

主会 · 海报 · 不推送 · 5.9/10

将关系拓扑直接嵌入耦合神经元群体的连接与动力学，用可读的神经元激活序列实现原生可解释的结构推理

**核心优势**　以生物启发（层级编码、稳定实体表征、路径积分）构建保持关系结构的神经架构，推理过程可逐神经元追踪，具备原生可解释性

**研究局限**　摘要自述在标准知识图谱基准上仅达到竞争性精度而并非全面领先，缺少与图神经网络/符号推理方法的关键对照与消融细节，生物机制与任务收益之间的因果归因不明确

### NeuroInk：面向手写文本识别的类视网膜脉冲序列建模

[NeuroInk: Retinomorphic Spiking Sequence Modeling for Handwritten Text Recognition](https://openreview.net/forum?id=uKMBVkBuxL)

主会 · 海报 · 不推送 · 6.0/10

把静态手写图像转成类视网膜脉冲时序，用两个时间步实现无语言模型的高精度文本识别

**核心优势**　感觉时序化、脉冲视觉抽象与CTC单调关联的协同设计，在LAM基准上仅用2个时间步和贪心解码达到2.4%/2.6% CER，验证了低时间步静态输入SNN序列识别的可行性

**研究局限**　应用场景局限于手写文本识别这一较窄任务，LAM基准规模和影响力有限；与主流Transformer/CNN-CTC及大型视觉语言模型缺乏全面对比，神经科学启发性停留在工程类比层面

### 神经调制约束自编码器用于情境依赖的流形学习

[Neuromodulated Constrained Autoencoders for Context-Dependent Manifold Learning](https://openreview.net/forum?id=krhi01CVlP)

主会 · 海报 · 不推送 · 6.4/10

用上下文驱动超网络调制激活斜率与偏置，首次在上下文变化下严格保持约束自编码器的幂等投影与流形拓扑不变性

**核心优势**　给出了对训练未见上下文仍成立的幂等投影、拓扑不变性和平滑形变的理论保证，并在16自由度摆与Lorenz96分岔系统上以六个基线验证，是唯一按构造保证几何一致性的架构

**研究局限**　验证局限于低维力学与混沌动力系统，尚未接触真实神经科学数据；且属方法学增量改进，约束自编码器本身影响面有限，对神经科学读者的直接迁移证据不足

### PhGPO：信息素引导的策略优化用于长时程工具规划

[PhGPO: Pheromone-Guided Policy Optimization for Long-Horizon Tool Planning](https://openreview.net/forum?id=sAUmVeY7RI)

主会 · 海报 · 不推送 · 4.9/10

借鉴蚁群信息素机制，将历史成功工具使用轨迹转化为可复用的转移先验，缓解LLM智能体长程工具规划的组合爆炸问题

**核心优势**　将轨迹级转移模式（信息素）作为显式、可复用的探索引导信号，避免了稀疏成功路径仅作为即时奖励而被浪费的问题，在概念上简洁且与长程规划痛点直接对应

**研究局限**　实验仅在工具规划基准上评估，缺乏与神经科学或系统生物学任务的交叉验证；&#x27;信息素&#x27;本质是启发式先验，存在过早收敛与负迁移风险，且未与过程奖励模型、树搜索等主流方案做充分对比；作为会议论文，理论保证与消融深度有限

### 用嵌套神经元相干性表征部分-整体层级结构

[Representing Part-Whole Hierarchy with Nested Neuronal Coherence](https://openreview.net/forum?id=iPNj9AYpKu)

主会 · 海报 · 简要提及 · 6.8/10

以神经语法假说为灵感的嵌套神经相干框架，让混合模型从图像中自组织出部件—整体层级结构。

**核心优势**　将神经科学中的神经语法假说转化为可计算、可评估的表示框架，并配套提出四个合成数据集与三项定量指标，形成从表征、实现到评测的闭环。

**研究局限**　核心证据几乎全部来自作者自建的合成数据集与自定指标，缺乏真实视觉场景和神经生理数据的验证，与现有层级表征模型的严谨对比不足，NeurIPS 会议定位也使神经科学实证深度受限。

### 用于循环脉冲神经网络无梯度优化的信号自适应信赖域方法

[Signal-Adaptive Trust Regions for Gradient-Free Optimization of Recurrent Spiking Neural Networks](https://openreview.net/forum?id=ewv4YcAxRj)

主会 · 海报 · 简要提及 · 6.5/10

用信号自适应信任域约束有限种群梯度估计的方差，使无梯度强化学习能稳定训练循环脉冲网络；并借助bitset实现显著加速。

**核心优势**　将信任域思想（KL约束按估计信号能量归一化）引入无梯度RSNN优化，针对有限种群高方差更新这一具体失效机制提出可操作的自适应扩展和收缩规则，方法动机清晰、实现完整并开源。

**研究局限**　本质上是已有信任域思想和KL约束更新在RSNN无梯度训练场景中的迁移与工程化改进，并非范式级突破；仅在Bernoulli连通性分布上实例化，实验限于强化学习基准且缺乏对脉冲动力学、能耗和神经生物学合理性的系统分析，证据主要来自与PPO-LSTM等基线的回报比较。

### Spik-NeRF v2：利用±I-LIF突破脉冲神经辐射场的极限

[Spik-NeRF v2: Pushing the Limit of Spiking Neural Radiance Fields with $ \\pm $I-LIF](https://openreview.net/forum?id=TgMxtkRB75)

主会 · 海报 · 不推送

该研究属于计算机视觉与脉冲神经网络工程，聚焦神经渲染任务，并非神经科学问题，但SNN方法学对计算神经科学有间接参考价值。

### SpikeSTAG：用于多变量时间序列预测的树突状房室脉冲图网络

[SpikeSTAG: A Dendritic Compartmental Spiking Graph Network for Multivariate Time-Series Forecasting](https://openreview.net/forum?id=L0HRufAy5B)

主会 · 海报 · 不推送 · 6.5/10

将谱图卷积重新诠释为树突整合，在脉冲神经网络内统一时空建模，为神经形态多变量预测提供一条节能的新路径。

**核心优势**　用生物树突整合类比光谱图卷积，把空间聚合与脉冲神经元膜电位动力学耦合在同一计算单元，概念优雅且面向神经形态硬件节能。

**研究局限**　本质是工程架构的类比包装，树突隐喻缺乏神经生物学实证约束；仅与SNN及代表ANN基线在特定预测任务上比较，缺少与强图神经网络基线的系统对照与硬件实测能耗验证。

### 时机即一切：SpikeCore、可学习延迟与增益控制用于神经形态分类

[Timing Is All You Need: SpikeCore, Learnable Delays, and Gain Control for Neuromorphic Classification](https://openreview.net/forum?id=a0D5EMqlKF)

主会 · 海报 · 深度解读 · 7.3/10

SpikeCore 令脉冲神经网络原生兼容 ANN 训练框架，并以可学习时延层级与无参数增益控制实现更快收敛与更少时间步。

**核心优势**　以可学习膜衰减、脉冲历史依赖的阈值适应和两级可学习时延层级，系统性提升 SNN 的训练稳定性和时序建模效率，并在五个基准上展示 5–6 倍收敛加速。

**研究局限**　核心组件（可学习时延、阈值适应、增益控制）多为已有思想的组合与工程化整合，缺乏与强 SNN 基线在同等能耗和硬件部署条件下的严格对比，生物合理性验证亦较薄弱。

### 多模态大语言模型中的认知超级感知

[Toward Cognitive Supersensing in Multimodal Large Language Models](https://openreview.net/forum?id=tFbXG1BkAG)

主会 · 海报 · 不推送 · 6.8/10

让多模态大模型具备类人的视觉心像与潜在视觉推理链，从感知识别迈向认知理解

**核心优势**　提出Latent Visual Imagery Prediction头与视觉潜在嵌入对齐答案，并结合强化学习优化文本推理路径；同时发布CogSense-Bench五维认知评测，为MLLM视觉推理提供可复现的训练与评估框架。

**研究局限**　本质是AI方法学贡献而非神经科学发现；视觉心像的神经机制映射较为松散，基准规模和跨域泛化证据仍有限，认知维度划分缺乏与人类行为/神经数据的直接对照验证。

### V1启发的动态视觉系统：具有解耦形状-颜色通路和长程时空感知的生物合理视频嵌入框架

[V1-Inspired Dynamic Vision System: A Bio-Plausible Video Embedding Framework with Decoupled Shape–Color Pathways and Long-Range Spatiotemporal Perception](https://openreview.net/forum?id=1Ha4ZBx0cZ)

主会 · 海报 · 简要提及 · 6.0/10

以V1层级与双通路解剖为蓝本的生物可信视频嵌入前端，尝试替代ViT线性patch嵌入。

**核心优势**　将V1的4C/4B方向与运动加工、Blob颜色拮抗流、Adelson-Bergen运动能量模型和跨通路反馈注意力整合为端到端可训练的视频前端，生物约束与工程实现结合较完整。

**研究局限**　证据仅限自监督检索指标和嵌入几何，缺乏与生物V1响应的直接对照、消融不充分、基线有限，且NeurIPS 2026预印本尚未经同行评审，宣称的‘bio-plausible’程度需更强神经数据验证。

### 基于上下文调制的卷积神经网络Cannistraci-Hebb通道级动态稀疏训练

[Cannistraci-Hebb Channel-wise Dynamic Sparse Training of Convolutional Neural Networks with Contextual Modulation](https://openreview.net/forum?id=nGqulMkhab)

主会 · 海报 · 不推送 · 5.8/10

将网络科学中的表位拓扑学习从全连接网络推广到CNN的通道级动态稀疏训练，以30%参数逼近稠密训练性能并提升噪声鲁棒性

**核心优势**　通道级图建模将Cannistraci-Hebb链路再生规则的复杂度降低数个数量级，使梯度无关的拓扑预测首次可实用地扩展到卷积架构，并解耦了图构建与稀疏更新规则

**研究局限**　相比稠密训练仅达到可比而非超越的性能，实验限于CIFAR与Tiny-ImageNet等中小规模基准，缺乏ImageNet级验证与对现代架构（如ViT、大模型）的扩展性证据，神经科学相关性停留在抽象隐喻层面

## 影像、姿态与实验方法迁移（87 篇）

### 通过多视图对比学习从潜在动力学中提取控制方程

[Extracting Governing Equations from Latent Dynamics via Multi-View Contrastive Learning](https://openreview.net/forum?id=1NoGYV3xUP)

主会 · 海报 · 简要提及 · 8.0/10

多视角对比学习从高噪声观测中同时还原潜在轨迹与控制方程，并首次给出噪声非线性观测下的可辨识性保证，为神经数据提供了泊松噪声适配的方程发现路径。

**核心优势**　将可辨识性理论从无噪声/线性观测推广到噪声非线性观测，给出仿射规范内的强辨识保证，并在混沌、振荡、亚稳态及泊松噪声（含运动皮层旋转结构）上验证，理论与神经数据适配性结合紧密。

**研究局限**　符号方程恢复仅在仿射规范内成立且依赖结构化函数基的选取；神经科学演示仅为初步案例，缺乏大规模、多脑区与行为任务的系统验证；与SINDy等基线在真实神经数据上的定量比较不足。

**跨界价值**　神经科学常需从噪声大、高维的神经活动中提取低维动力学并推断控制方程，DYSCO的多视图对比学习与结构化基函数参数化为这一难题提供了可迁移的新工具，可能推动神经群体动力学与计算模型的可解释性研究。

### AnyMo：几何感知的、与设置无关的真实场景人体运动建模

[AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild](https://openreview.net/forum?id=G4z36ToJi1)

主会 · 海报 · 不推送 · 6.0/10

用几何感知的IMU仿真生成跨佩戴配置不变的人体运动表征，并与LLM对齐实现零样本运动理解

**核心优势**　系统性地解决可穿戴IMU的setup-dependence难题，通过物理仿真与多位置token化在多任务上取得一致的零样本提升。

**研究局限**　本质是工程集成创新而非理论突破；对神经科学机制解释有限，且真实世界长尾噪声与临床场景验证不足。

### AVI-HT：自适应视觉-惯性融合用于3D手套手部追踪

[AVI-HT: Adaptive Vision-IMU Fusion for 3D Gloved Hand Tracking](https://openreview.net/forum?id=CzwKVs3kov)

主会 · 海报 · 不推送 · 7.0/10

自适应视觉-IMU融合让重度遮挡下的手套手部3D追踪依然稳健，为具身交互与行为神经科学提供实用工具。

**核心优势**　提出跨传感器深度注意力机制动态调节视觉与各IMU传感器的信任权重，并配套10万+同步多模态标注数据集DexGloveHOI，在HOI遮挡场景下显著降低关键点误差与接触丢失。

**研究局限**　属于应用/系统类贡献，理论新意有限；评测限定于自建数据集与两个手部模型，跨数据集、跨设备泛化及对神经科学实验范式的直接验证尚缺。

### COMPOSE：面向多视角3D人体姿态估计的超图覆盖优化

[COMPOSE: Hypergraph Cover Optimization for Multi-view 3D Human Pose Estimation](https://openreview.net/forum?id=e20UHiy3l3)

主会 · 海报 · 不推送

该研究属于计算机视觉中的3D人体姿态估计方法学，与神经科学问题无直接关联，其多视角几何优化技术对神经科学研究的迁移价值有限。

### ComPose：何时信任手部进行物体姿态跟踪

[ComPose: When to Trust Hands for Object Pose Tracking](https://openreview.net/forum?id=YSQd5SPRwo)

主会 · 海报 · 不推送

该研究属于计算机视觉与机器人学的6DoF物体姿态跟踪，核心是手-物交互建模，与神经科学问题缺乏直接联系。

### DexHLM：面向人形机器人的第一视角灵巧人体移动操作数据集与触觉预测

[DexHLM: An Egocentric Dexterous Human Loco-Manipulation Dataset for Humanoids with Tactile Prediction](https://openreview.net/forum?id=0UDyFy4rIa)

主会 · 海报 · 不推送 · 6.2/10

带触觉监督的第一人称灵巧全身操作数据集，为类人机器人提供物理一致的多模态示范数据

**核心优势**　同步触觉、自我中心RGB-D、身体与手部运动、物体轨迹的多模态数据集，配合触觉引导的交互修正流程，直接针对现有HOI数据缺乏接触监督和物理一致性的痛点。

**研究局限**　数据集规模、任务多样性和触觉预测/重建方法的定量基准结果在摘要中未披露，难以判断其相对Ego4D、HoloAssist等现有基准的实际增益；触觉传感器在真实采集中的标定与泛化问题仍是瓶颈。

### Ego-HMB：通过运动桥扩散模型从第一人称图像桥接人体运动

[Ego-HMB: Human Motion Bridging from Egocentric Images via A Motion Bridge Diffusion Model](https://openreview.net/forum?id=6VSvsiTqB8)

主会 · 海报 · 不推送

该研究聚焦于计算机视觉与图形学中的运动生成任务，虽涉及第一人称视觉，但未直接探讨神经科学机制或认知过程。

### EgoForce：基于扩散强制力的鲁棒在线自我中心运动重建

[EgoForce: Robust Online Egocentric Motion Reconstruction via Diffusion Forcing](https://openreview.net/forum?id=fS4wDYJZpa)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学领域，聚焦于从第一人称视角重建全身运动，虽与具身智能相关，但未直接涉及神经科学问题或机制。

### EgoMo3R：联合自我中心运动与场景重建

[EgoMo3R: Joint Egocentric Motion and Scene Reconstruction](https://openreview.net/forum?id=CRnKeP6gZr)

主会 · 海报 · 不推送 · 6.6/10

无需惯性传感器，从单目自我中心视频联合优化人体运动与场景几何，并用扩散运动先验锚定度量重力对齐世界系

**核心优势**　以交替优化构建场景重建与运动先验的互促闭环，用低层视觉几何基元桥接自我中心域差距，在EgoExo4D/Nymeria高动态序列上超越专用基线。

**研究局限**　属于工程集成型系统贡献而非理论突破；依赖多个预训练低层模型与扩散先验，端到端性与实时性未验证，评测仍限于两个数据集，对神经科学问题的直接迁移有限。

### EgoSurgHands：用于开放手术训练的第一人称3D手部姿态数据集与基准

[EgoSurgHands: An Egocentric 3D Hand Pose Dataset &amp; Benchmark for Open-Surgery Training](https://openreview.net/forum?id=JzZtdS0p1e)

数据与评估轨 · 海报 · 不推送

该数据集聚焦于手术训练场景中的手部姿态估计，属于计算机视觉与医学教育交叉领域，与神经科学问题无直接关联，但手部运动追踪方法可迁移至运动神经科学研究。

### ForceBody：带力矩不确定性的力配对参数化人体运动数据集

[ForceBody: Force-Paired Parametric Body Motion with Torque Uncertainty](https://openreview.net/forum?id=u95B9zb2bH)

数据与评估轨 · 海报 · 不推送

该研究属于生物力学与计算机视觉数据集构建，聚焦人体运动重建与力/力矩估计，与脑科学、神经科学或认知科学无直接关联。

### 高阶细胞追踪Transformer

[Higher-Order Cell Tracking Transformer](https://openreview.net/forum?id=hvvdcmMum3)

主会 · 海报 · 简要提及 · 8.2/10

边中心高阶Transformer在候选图拓扑近随机标签一致性的结构瓶颈下重建细胞谱系，实现无预训练图像编码器的SOTA跟踪与高效人类在环微调。

**核心优势**　精准识别候选跟踪图中细胞分裂纠缠节点嵌入与共享节点边标签近随机两大结构障碍，并以3D几何先验下的边间注意力机制提供可迁移到其他高阶图关联问题的解决方案。

**研究局限**　仅在细胞追踪基准上验证，向神经科学连接组重建、行为图谱或跨模态多重图关联的泛化仍待实证；与神经科学核心问题的直接关联较弱。

**跨界价值**　神经科学大量使用活细胞成像追踪细胞分裂与分化，如神经前体细胞谱系、小胶质细胞动态等。该工作提升复杂分裂事件下的追踪准确性，可推动发育与细胞动态研究的数据分析可靠性。

### 基于语义与结构先验的EM图像超分辨率与分割联合方法

[Joint EM Image Super-Resolution and Segmentation with Semantic and Structural Priors](https://openreview.net/forum?id=86N6qX7ddm)

主会 · 海报 · 简要提及 · 6.0/10

面向连接组重建的EM图像联合超分与分割框架，用语义先验和部分扩散结构先验互相增强

**核心优势**　将分割作为SR的辅助任务、并用部分扩散模型初始化分割去噪，形成SR与分割的双向耦合，思路对EM连接组流程有实用价值。

**研究局限**　属于已有组件（共享编码器多任务、扩散先验）在EM超分-分割特定问题上的组合式改进，突破性有限；摘要未给出定量增益、跨数据集泛化边界及对下游连接组精度的影响评估。

### 磁共振无配对图像翻译：伪度量薛定谔桥方法

[Magnetic Resonance Unpaired Image Translation with Pseudometric Schrödinger Bridges](https://openreview.net/forum?id=ROSqb47snS)

主会 · 海报 · 不推送 · 7.0/10

用伪度量薛定谔桥在解耦解剖与对比度的潜空间中做无配对MRI翻译，显著抑制结构幻觉，为医学图像翻译提供解剖保真的新范式。

**核心优势**　将体积保持、等距正则化的微分同胚与DSBM结合，在潜解剖伪度量空间中显式最小化传输差距，概念清晰且在OASIS-3多对比度数据上取得结构一致性SOTA（PSNR 26.70dB、SSIM 0.86、LNCC 0.24）。

**研究局限**　仅在OASIS-3单一数据集上验证，缺乏多中心、多模态（如PET、fMRI）与下游临床任务评估；伪度量空间的理论保证与超参敏感性尚未充分讨论，方法对神经科学读者的可迁移性仍受限于医学影像领域。

### MotorSense：用于动作理解的运动表征视频-EMG数据集

[MotorSense: A Video-EMG Dataset of Motoric Representations for Action Understanding](https://openreview.net/forum?id=AcKmwyvIYm)

主会 · 海报 · 深度解读 · 7.7/10

首个大规模自我中心视频与双通道EMG配对数据集，以肌电信号作为无遮挡、可扩展的具身运动监督，实现跨模态感觉运动对齐。

**核心优势**　构建100小时无脚本双人EMG-视频-IMU-音频同步数据集，并在四个动作中心视觉任务、八个数据集上一致超越自监督基线，实证感觉运动对齐对视觉表征学习的增益。

**研究局限**　属于数据集与基准类工作，理论机制阐释有限；EMG信号受佩戴方式、个体差异与手势泛化影响，跨受试者与跨场景的稳健性验证仍不充分，且缺乏与侵入式神经信号的直接对照。

### MyoChallenge 2025：基准设计、竞赛结果及对人类运动智能的启示

[MyoChallenge 2025: Benchmark Design, Competition Results, and Lessons for Human Athletic Intelligence](https://openreview.net/forum?id=y6tEsjJnyb)

数据与评估轨 · 海报 · 简要提及 · 7.0/10

NeurIPS MyoChallenge 2025 用高保真肌骨模型与物理仿真构建乒乓球与足球点球基准，为运动神经控制与机器学习交叉提供可复现、可复用的竞技智能测试平台。

**核心优势**　将生理真实的肌骨模型与标准化运动任务结合，吸引跨学科团队开发并比较运动敏捷控制算法，直接为肌肉协同与神经运动控制研究提供开放测试床。

**研究局限**　作为竞赛与数据集论文，核心贡献是基准和结果汇总而非机制性神经科学发现；仿真模型与真实神经肌肉控制的对应关系仍需实验验证，且任务仅限上肢乒乓与下肢点球两类运动。

**跨界价值**　神经科学关注运动控制的神经机制，但直接测量肌肉激活模式困难。该挑战赛构建的肌肉骨骼模型和强化学习框架，为模拟神经肌肉协调提供了可测试的计算平台，有助于理解运动学习、冗余自由度利用和生物力学约束，并可能启发新的实验假设。

### 关于恢复潜在Hawkes网络的最小观测时间

[On Minimal Observation Time for Recovering Latent Hawkes Networks](https://openreview.net/forum?id=tZwHSbbaof)

主会 · 海报 · 简要提及 · 7.4/10

首次给出潜在Hawkes网络精确恢复的最小观测时长理论下界与上界（Θ(log d)），为神经脉冲网络推断提供样本复杂度标尺

**核心优势**　将Fano不等式与Jacod-Girsanov公式结合，建立点过程网络推断的极小极大下界，并配以基于Poisson簇表示的两阶段可实现估计器，理论闭合度高

**研究局限**　仅适用于稀疏、弱交互的平稳Hawkes过程；神经科学真实数据常为非平稳、强耦合、含未观测混淆，理论假设与实验场景存在明显落差

**跨界价值**　神经科学中基于脉冲序列的因果网络推断日益重要，但缺乏理论保证。该研究为从事件数据中恢复潜在相互作用网络提供了最小观测时间的理论下界，直接指导实验设计和数据分析的可靠性评估。

### REFORM-3D：面向三维医学视觉基础模型的以表征为中心的评估框架

[REFORM-3D: A Representation-Centric Evaluation Framework for 3D Medical Vision Foundation Models](https://openreview.net/forum?id=G0jVZhQ2NL)

数据与评估轨 · 海报 · 简要提及 · 7.2/10

以表征为中心的评测框架揭示3D医学基础模型是否真正学到解剖结构，而非采集几何与模态捷径

**核心优势**　将采集几何（层厚/各向异性）作为预训练与评测的核心变量，系统比较三种几何假设下的冻结编码器表征稳定性，弥补了仅依赖下游任务分数的评测盲区

**研究局限**　属于评测基准类工作而非新科学发现，结论高度依赖所选的62K多模态数据与三个几何假设，跨器官、跨厂商扫描仪的泛化性及对神经科学等域外场景的直接迁移证据有限

**跨界价值**　神经科学正快速采用大规模基础模型处理MRI、PET等三维影像，但缺乏独立于下游任务的表征质量基准。REFORM-3D强调采集不变性和解剖一致性，可指导神经影像基础模型的鲁棒性评估与跨中心泛化研究，降低临床转化风险。

### RoMo Hands：大规模结构丰富的文本到手部动作数据集

[RoMo Hands: A Large Scale Richly Organized Text to Hand Motion Dataset](https://openreview.net/forum?id=eGVue7g2tp)

主会 · 海报 · 不推送 · 6.5/10

首个十万小时级、带分层文本标注的纯手部运动数据集，系统揭示“身体中心”运动生成范式在灵巧手上的失效

**核心优势**　数据规模与标注粒度（542K序列、884小时、五级分层描述）构成灵巧手文本驱动生成的可复用公共基础设施，且基准测试暴露了语义对齐与运动学合理性之间的结构性矛盾，对运动生成社区有直接诊断价值。

**研究局限**　本质是数据集+基准贡献，理论创新有限；与神经科学的直接关联薄弱，手部运动学表征与神经控制回路之间缺乏桥接；数据质量与去噪流程的透明度需正文检验，且NeurIPS 2026的同行评审质量尚不可知。

### 3DABSeg：基于多尺度特征融合专家混合的自适应3D踝骨分割

[3DABSeg: Adaptive 3D Ankle Bone Segmentation with Multiscale Feature Fusion Mixture-of-Experts](https://openreview.net/forum?id=Y6FKyEEmc5)

主会 · 海报 · 不推送

该研究聚焦踝骨CT图像分割与数据集构建，属医学影像分析领域，与脑科学、神经科学或认知科学缺乏直接关联，方法学价值也局限于骨骼影像分割。

### 将视觉Transformer适配于类器官成像

[Adapting Vision Transformers to Organoid Imaging](https://openreview.net/forum?id=gtWsD9XmKl)

主会 · 海报 · 不推送 · 6.8/10

首个跨任务、跨主干的类器官影像基准，表明参数高效适配器可在冻结的通用ViT上稀疏补充形态敏感特征，从而提升下游表现

**核心优势**　OrgBench系统性对比12个主干与12个数据集，揭示任务间存在结构化领域鸿沟、参数量无法预测迁移效果，为类器官影像表征学习提供了少见的严格实证；OrgFM的瓶颈适配器设计与层级干预分析定位了增益来源

**研究局限**　方法层面为现有适配器与冻结ViT的组合，缺乏架构或理论突破；类器官影像与神经科学读者关注的核心问题距离较远，结论的跨领域外推证据有限；基准的长期价值依赖数据集与任务覆盖的持续维护

### 通过共享潜在锚定实现保留解剖结构的非配对医学图像翻译

[Anatomy-Preserving Unpaired Medical Image Translation via Shared Latent Anchoring](https://openreview.net/forum?id=AC5Xd25rUC)

主会 · 海报 · 不推送 · 7.0/10

将解剖结构保留与外观生成彻底解耦，用共享潜空间锚定实现无配对医学图像翻译，并在无配对监督下反超配对基线。

**核心优势**　两阶段解耦框架设计清晰：结构空间由掩码重建锚定，条件流模型仅负责外观渲染，从而在OCT-to-OCTA与MR-to-CT上取得显著且一致的指标提升，方法论可迁移性强。

**研究局限**　本质为医学图像翻译的工程方法改进，缺乏神经科学机制层面的新见解；仅在两个成像模态任务上验证，跨中心、跨设备泛化与临床可用性证据有限，且流模型推理成本未充分讨论。

**跨界价值**　神经科学日益依赖多模态影像数据，但跨模态转换常引入解剖失真。该解耦框架能确保结构保真，对脑图谱构建、跨模态配准和深度学习模型的可解释性具有直接价值。

### 增强等变网格网络用于解剖分割

[Augmented Equivariant Mesh Networks for Anatomical Segmentation](https://openreview.net/forum?id=NHNCBuH2mF)

主会 · 海报 · 不推送 · 6.9/10

轻量级等变网格网络（&lt;2M参数）在多类解剖网格分割中实现姿态与分辨率鲁棒性，且无需任务专用架构

**核心优势**　将等变神经网络系统迁移至三类监督层级（边/顶点/面）的临床解剖网格分割，并用几何扰动实验量化了非等变基线的脆弱性（40度倾斜下IoU下降25-26点）

**研究局限**　基于NeurIPS会议论文（非正式期刊）且评测局限于三个解剖部位与自建扰动范式，缺乏跨中心外部验证；&#x27;竞争性&#x27;表述含糊，未显示在无扰动基准上超越专用基线；全局上下文增强的具体机制与消融不足

### 医学图像采集引发的风格偏移作为混合偏移:风格感知的混合专家多模态提示学习

[Biomedical Acquisition-induced Style Shifts as Mixture Shifts: Style-aware Mixture-of-Experts Multimodal Prompt Learning](https://openreview.net/forum?id=TRuGgl9w1X)

主会 · 海报 · 不推送

该研究聚焦于医学影像视觉-语言模型的提示微调方法,属于医学AI/计算机视觉领域,与神经科学问题无直接关联或明确迁移价值。

### BioMicroAgents：用于高保真生物显微成像的协同进化多智能体框架

[BioMicroAgents: A Co-evolutionary Multi-Agent Framework for High-Fidelity Biomicroscopy Imaging](https://openreview.net/forum?id=2IBxEPvy2X)

主会 · 海报 · 简要提及 · 7.1/10

共演化多智能体框架把生物显微成像从单次处理变为可记忆、可自校正的迭代流程，兼顾感知质量与亚细胞保真

**核心优势**　将多智能体共演化与强化学习系统性引入完整生物显微成像链路（去噪、去模糊、超分辨、虚拟染色），并配套提出三条保真度指标与验证智能体，直击生成式增强产生伪影、误染色的核心痛点

**研究局限**　作为NeurIPS方法论文尚缺乏湿实验或跨模态外部数据验证，三项保真指标的定义与权重合理性未充分论证；12项任务多为作者自设基准，与神经科学真实下游任务（如钙成像、突触定量）的对接证据有限，且多智能体推理开销与可复现性存疑

**跨界价值**　神经科学依赖高保真显微成像，但传统方法在动态环境下易产生伪影且需大量人工干预。该多智能体框架通过迭代协作与历史学习，能显著提升成像质量与效率，对需要长期、大规模成像的神经环路研究具有直接应用价值。

### CLAMP：面向闭环运动学位姿估计与装配推理的仿真到真实基准

[CLAMP: A Sim-to-Real Benchmark for Closed-Loop Kinematic Pose Estimation and Assembly Reasoning](https://openreview.net/forum?id=Y7MzZuaIWr)

数据与评估轨 · 海报 · 不推送

该基准面向工业机械闭环运动链的位姿估计与装配推理，与神经科学问题无直接关联，仅其位姿估计方法可间接迁移至运动追踪任务。

### 可组合因果性：用于系统时间序列因果发现和治疗效果基准测试的工具包

[Composable Causality: A Toolkit for Systematic Time-Series Causal Discovery and Treatment-Effect Benchmarking](https://openreview.net/forum?id=FtoixLI4AT)

数据与评估轨 · 海报 · 不推送 · 7.0/10

一个可组合配置的时间序列因果发现与个体处理效应基准工具包，以配对反事实双胞胎实现数值精度级别的ITE评估

**核心优势**　通过缓存随机实现并重注入的配对反事实孪生设计，使个体处理效应可精确恢复，且拓扑、机制、噪声、缺失与干预策略可独立组合，支持单变量受控实验；参考基准还揭示了聚合指标掩盖的失效模式（如发现算法无法处理缺失值、varsortability捷径）。

**研究局限**　属于NeurIPS Evaluations &amp; Datasets赛道的数据/工具贡献而非新的因果发现理论或神经科学实证发现；基准仅覆盖8种发现算法和4种效应估计器，干预策略与真实世界复杂机制（如非线性混杂、非平稳性）的覆盖有限，对神经科学数据的直接迁移尚未验证。

### 数据集集合：3D医学图像数据集大规模数据聚合的挑战

[Dataset Collections: Challenges of Large-Scale Data Aggregation in 3D Medical Image Datasets](https://openreview.net/forum?id=pv8FxEsBFY)

数据与评估轨 · 海报 · 简要提及 · 8.0/10

首次系统揭示大规模医学影像数据集聚合中的重复使用与溯源碎片化问题，并提供可复用的感知哈希与元数据标准工具

**核心优势**　在565k张3D影像、1034个公开数据集上完成大规模实证，量化了至少118k对重复样本，并开源感知哈希与MAP元数据规范，直接可操作

**研究局限**　聚焦医学影像领域的数据治理问题，方法学创新有限；重复检测依赖感知哈希与人工追踪，对语义级近重复和标签泄漏的覆盖不足；未验证MAP在真实模型训练中的去偏效果

**跨界价值**　神经科学日益依赖大规模多中心数据（如fMRI、结构MRI）的聚合来训练深度学习模型，但数据溯源不清、泄漏和偏见放大等问题可能严重损害模型泛化性与科学结论的可靠性。本文对数据聚合风险的系统分析及提出的应对策略，可直接迁移至神经影像大数据研究，帮助神经科学家避免类似陷阱，提升研究的可重复性与公平性。

### DeformMaster：一种从视频中学习可变形物体的交互式物理-神经世界模型

[DeformMaster: An Interactive Physics-Neural World Model for Deformable Objects from Videos](https://openreview.net/forum?id=RFz2SWN1Gj)

主会 · 海报 · 简要提及 · 7.2/10

从真实视频学习可形变物体的交互式物理-神经世界模型，统一动力学滚动与高保真4D外观渲染

**核心优势**　将结构化物理rollout与神经残差补偿、稀疏手部动作接地为分布式柔顺驱动器、空间变化本构专家统一在一个框架内，支持新动作滚动与材料参数变化，方法学设计有迁移价值

**研究局限**　以工程/视觉计算为主，缺少与神经科学或生物运动控制的直接联系；真实世界评测范围有限，物理保真度与泛化性仍需更严格验证；作为NeurIPS会议论文，理论深度与生物学启发性有限

**跨界价值**　神经科学日益关注大脑如何从感觉数据中构建用于预测和交互的世界模型。该工作展示了一种可学习、可滚动预测并渲染复杂可变形物体的计算框架，为理解物理常识的神经表征、感知-行动循环的建模以及发展机器人/具身智能的神经接口提供了方法论启示。

### DiffeoMorph：利用旋转不变谱形状匹配学习分布式三维形态发生

[DiffeoMorph: Learning Distributed 3D Morphogenesis with Rotation-Invariant Spectral Shape Matching](https://openreview.net/forum?id=6WbQEdAa2e)

主会 · 海报 · 简要提及 · 7.4/10

用可微的SE(3)等变图神经网络学习分布式形态发生协议，并以旋转不变的3D Zernike谱匹配损失实现点云无关的形状比对

**核心优势**　提出基于3D Zernike多项式谱的形状匹配损失，对智能体顺序、数量与全局朝向不变，且保留反射敏感性，配合最优旋转对齐，为群体形态发生提供了端到端可微训练框架

**研究局限**　抽象层面的仿真框架，未与真实发育生物学数据或机制（如基因调控、细胞力学）对接；可扩展性与复杂形状的收敛性缺乏严格分析；期刊为机器学习会议而非神经科学或发育生物学顶刊

**跨界价值**　发育神经科学的核心问题之一是局部细胞互动如何产生精确的脑区三维形态。DiffeoMorph 提供的可微多智能体框架，使这类“局部规则-全局形态”的映射变得可学习、可优化，为神经发育的计算建模开辟了新路径，尤其适用于研究神经管闭合、皮层折叠等形态发生过程。

### DIGS：分布感知高斯泼溅用于免训练开放词汇3D分割

[DIGS: Distribution-Informed Gaussian Splatting for Training-Free Open-Vocabulary 3D Segmentation](https://openreview.net/forum?id=5pWANdn0Cl)

主会 · 海报 · 不推送

该研究属于计算机视觉与3D场景理解的机器学习方法，与神经科学问题无直接关联或明确迁移价值。

### EIHMR：面向全局人体网格恢复的人-相机协同估计

[EIHMR: Collaborative Human-Camera Estimation for Global Human Mesh Recovery](https://openreview.net/forum?id=IrOkEc6m95)

主会 · 海报 · 不推送

该研究属于计算机视觉中的人体运动捕捉与三维重建，与神经科学问题无直接关联，主要服务于图形学与视觉应用。

### F2G-Pose：面向直接RGB-D类别级物体位姿估计的几何感知基础特征提升

[F2G-Pose: Geometry-Aware Foundation Feature Lifting for Direct RGB-D Category-Level Object Pose Estimation](https://openreview.net/forum?id=hJJz7BT9Hr)

主会 · 海报 · 不推送

该研究属于计算机视觉中的物体位姿估计，与神经科学无直接关联，且方法迁移至神经科学问题的潜力有限。

### 时空注意力链实现快速4D网格生成

[Fast 4D Mesh Generation by Spatio-Temporal Attention Chains](https://openreview.net/forum?id=bwPja6GtAE)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学中的4D网格生成，与神经科学问题无直接联系，但其时空注意力方法对神经影像动态建模有间接参考价值。

### InstantHand：基于单图像的前馈3D高斯泼溅可动画手部虚拟形象重建

[InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image](https://openreview.net/forum?id=hlvxGsP8zJ)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学的手部虚拟形象重建，不涉及神经科学问题，其方法对神经科学研究的直接推动作用有限。

### 三维医学影像的知识迁移缩放定律

[Knowledge Transfer Scaling Laws for 3D Medical Imaging](https://openreview.net/forum?id=mLgd1pC49X)

主会 · 海报 · 不推送

该研究聚焦于3D医学影像基础模型的预训练与跨模态迁移缩放，属医学影像AI领域，与神经科学问题无直接关联或明确迁移价值。

### 从大规模人类演示中学习人类意图先验用于机器人操作

[Learning Human-Intention Priors from Large-Scale Human Demonstrations for Robotic Manipulation](https://openreview.net/forum?id=nOihANWetr)

主会 · 海报 · 简要提及 · 7.6/10

从220万段人类视频中学习意图先验，并以分层VLA框架解耦视觉、意图与动作，缓解机器人操作中的分布偏移问题

**核心优势**　构建了大规模动作-语言数据集HA-2.2M，并采用共享注意力与只读KV迁移的解耦专家架构，使人类运动先验能稳定用于下游机器人控制。

**研究局限**　真实机器人实验规模有限，对神经科学直接启发较弱，且与现有VLA方法相比的性能提升幅度和泛化边界尚不清晰。

**跨界价值**　神经科学中动作意图理解、运动规划和模仿学习是核心问题。该研究将大规模人类视频转化为可计算的行为先验，并构建分层模型，为揭示大脑如何从观察中提取意图并指导动作提供了可检验的计算假设，也对脑机接口和神经康复中的意图解码有潜在启发。

### 长期人-物交互的组成建模

[Long-Term Composition of Human-Object Interactions](https://openreview.net/forum?id=aSgJgrbgM5)

主会 · 海报 · 不推送 · 5.9/10

扩散模型联合过去与未来上下文，首次实现3D场景中长时序人-物交互的平滑动作组合

**核心优势**　提出首个长时程HOI动作组合任务与ParaHome基准，过去/未来双上下文条件与手-物位移损失设计有针对性，动画与具身智能应用明确。

**研究局限**　属NeurIPS方法学改进而非生物学发现；仅在单一ParaHome数据集验证，缺乏真实机器人或神经科学行为数据的交叉证据，碰撞规避与接触质量提升幅度需对照更强基线确认。

### M-plicits：基于嵌套多尺度残差的神经隐式曲面

[M-plicits: Neural Implicit Surfaces via Nested Multiscale Residuals](https://openreview.net/forum?id=mE2QFHxNEV)

主会 · 海报 · 不推送 · 6.5/10

嵌套多尺度残差MLP隐式表面以粗网络作低通先验、杜绝噪声过拟合，并用免自动微分解析法线实现实时渲染

**核心优势**　将多尺度残差学习与窄带局部监督结合，天然抗噪且参数量比网格基线少一个数量级，工程完整（球追踪+GEMM解析法线）。

**研究局限**　纯图形学/神经隐式表示论文，与神经科学读者关切距离远；实验局限于Stanford/Thingi32，未见跨域泛化与理论收敛分析。

### 流形引导的内窥镜立体视差估计中立体-单目精炼方法

[Manifold-Guided Stereo-Monocular Refinement for Endoscopic Stereo Disparity Estimation](https://openreview.net/forum?id=iGyOrOrioU)

主会 · 海报 · 不推送

该研究属于内窥镜计算机视觉与三维感知方法，与神经科学问题无直接关联，缺乏明确的跨领域迁移价值。

### MonoPhysics：从单目视频估计几何、外观与物理参数的框架

[MonoPhysics: Estimating Geometry, Appearance, and Physical Parameters from Monocular Videos](https://openreview.net/forum?id=aqxU8UE5f1)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学领域，聚焦单目视频的可变形物体逆物理估计，与神经科学问题无直接关联或明确迁移价值。

### MorphoHELM：用于评估显微形态学检测表征的综合基准

[MorphoHELM: A Comprehensive Benchmark for Evaluating Representations for Microscopy-Based Morphology Assays](https://openreview.net/forum?id=Lw6zDn55qc)

数据与评估轨 · 海报 · 不推送

该研究聚焦于细胞显微形态学检测的表征评估基准，主要用于药物筛选等应用，与神经科学的核心问题缺乏直接联系，但方法学上对神经科学中的图像分析有潜在参考价值。

### 融合语言、视觉与物体的多模态上下文感知人体运动生成

[Multimodal Context-Aware Human Motion Generation with Language, Vision, and Object](https://openreview.net/forum?id=b6H08StHtE)

主会 · 海报 · 不推送

该研究属于计算机视觉与多模态生成领域，聚焦人体运动合成，未涉及脑机制或神经计算问题，仅与运动神经科学有间接概念关联。

### MySign：用于马来西亚手语三维手语生成的高保真动作捕捉数据集

[MySign: A High-Fidelity Motion-Capture Dataset for 3D Sign Generation in Bahasa Isyarat Malaysia](https://openreview.net/forum?id=FMCB6LFtcc)

数据与评估轨 · 海报 · 不推送

该研究构建手语动作捕捉数据集，属于计算机视觉与语言学交叉，不直接探究神经科学问题，但高保真运动数据或可间接用于感觉运动研究。

### 并非所有棘突都生而平等：CT分割器如何在腰骶过渡椎上失效

[Not All Spines Are Created Equal: How CT Segmenters Fail on Lumbosacral Transitional Vertebrae](https://openreview.net/forum?id=D8yRWDAGQF)

数据与评估轨 · 海报 · 不推送

该研究属于脊柱CT图像分割与手术规划的方法学评估，与脑科学、神经科学、认知科学及系统生物学无直接关联，仅涉及影像算法可靠性。

### OmniEgoCap：设备无关的序列级自我中心运动重建

[OmniEgoCap: Device-Agnostic Sequence-Level Egocentric Motion Reconstruction](https://openreview.net/forum?id=XBhKJqEr4E)

主会 · 海报 · 不推送

该研究聚焦于计算机视觉中的自我中心全身运动重建，不属于神经科学本体，且缺乏对神经科学问题的直接推动或明确迁移价值。

### PhyMotion：面向物理落地人体视频生成的结构化三维运动奖励

[PhyMotion: Structured 3D Motion Reward for Physics-Grounded Human Video Generation](https://openreview.net/forum?id=szjzOlLpZL)

主会 · 海报 · 不推送

该研究属于计算机视觉与生成式视频的物理合理性奖励建模，虽涉及人体运动但并非神经科学问题，对神经科学缺乏直接联系。

### PointZero：用于学习可迁移3D动力学的3D点轨迹补全

[PointZero: 3D Point Track Completion for Learning Transferable 3D Dynamics](https://openreview.net/forum?id=qPN2noamDW)

主会 · 海报 · 简要提及 · 7.5/10

以3D点轨迹补全作为自监督预训练目标，摆脱机器人动作标签依赖，从异构视频中学习可迁移的3D动力学先验

**核心优势**　提出无需机器人动作标签的3D点轨迹补全预训练目标，并配套2.9M帧多类型合成数据集；在下游动作条件动力学预测与模仿学习任务上验证了预训练收益，且通过与从零训练对比解耦了架构、目标与数据三者的贡献

**研究局限**　主要基于合成数据训练，sim-to-real与真实世界开放场景的泛化证据仍有限；作为NeurIPS主会论文而非神经科学顶刊，其对神经科学核心问题的直接启发偏弱，且与神经科学读者关注点的相关性有限

**跨界价值**　神经科学日益关注大脑如何构建世界模型以预测未来。PointZero展示了一种无需动作标签、从视频中自监督学习3D动力学的方法，为理解视觉预测的神经计算提供了可借鉴的计算框架，并有望推动基于视频的脑机接口与神经解码研究。

### PoseBridge：弥合零样本骨架动作识别中的骨架化鸿沟

[PoseBridge: Bridging the Skeletonization Gap for Zero-Shot Skeleton-Based Action Recognition](https://openreview.net/forum?id=GqheFyyPQn)

主会 · 海报 · 不推送

该研究属于计算机视觉中的动作识别方法学，虽涉及姿态估计，但不直接探究神经机制或认知过程，与神经科学本体关联有限。

### PosePlaner：基于成对平面几何的去噪任意前馈位姿预测器

[PosePlaner: Denoising Any Feedforward Pose Predictor from Pairwise Planar Geometry](https://openreview.net/forum?id=z6VEPNL9Hx)

主会 · 海报 · 不推送

该研究聚焦计算机视觉中的多视图3D重建与位姿估计，与神经科学问题无直接关联或明确迁移价值。

### 非光滑贝叶斯成像的预处理隐式中点Langevin采样

[Preconditioned Implicit Midpoint Langevin Sampling for Non-Smooth Bayesian Imaging](https://openreview.net/forum?id=6vWdtoSoVB)

主会 · 海报 · 不推送 · 5.6/10

用预条件隐式中点Langevin采样实现任意步长下高斯精确的非光滑贝叶斯成像采样

**核心优势**　通过Cayley变换恒等式消除预条件Euler-Maruyama的稳态方差膨胀，理论上给出仅漂移偏差而非Euler型扩散偏差的误差分析，并扩展到TV正则化成像。

**研究局限**　纯方法学论文，实验限于受控高斯与TV正则化成像，缺乏真实大规模神经影像或跨领域实证；对神经科学读者的直接相关性有限，理论假设（显式光滑性、log-concave）限制适用范围。

### PRISM：基于毫米波雷达骨架引导扩散的人体点云重建

[PRISM: Human Point Cloud Reconstruction via Skeleton-Guided Diffusion from MmWave Radar](https://openreview.net/forum?id=EIpwaV5AqN)

主会 · 海报 · 不推送 · 6.5/10

首个穿障毫米波人体点云数据集与骨架引导扩散重建框架，将极端稀疏雷达信号恢复为结构连贯的稠密人体点云

**核心优势**　MIST数据集提供同步清晰/穿障观测与LiDAR真值及三级遮挡控制变量，PRISM以骨架、粗几何与动作嵌入三路条件引导潜空间扩散，在约50点/帧的严重衰减下仍保持结构连贯而基线全部崩溃。

**研究局限**　属NeurIPS应用/数据集类工作而非神经科学机制发现，对神经科学读者的直接迁移性有限；摘要中COV-CD数值表述（0.362优于0.113）方向易生歧义，且缺乏与神经科学感知或运动解码任务的衔接验证。

### 医学图像分割中训练信号的渐进校准：诊断并校正训练信号中的结构错位

[Progressive Signal Calibration for Medical Image Segmentation: Diagnosing and Correcting Structural Misalignment in Training Signals](https://openreview.net/forum?id=lClsEZgoUW)

主会 · 海报 · 不推送

该研究聚焦医学图像分割的训练信号校准问题，属于计算机视觉与医学影像方法学，与神经科学问题无直接关联或明确迁移价值。

### 用于医学图像分割的区域归一化DPO

[Region-Normalized DPO for Medical Image Segmentation](https://openreview.net/forum?id=L4rTdhTV8w)

主会 · 海报 · 不推送

该研究聚焦医学图像分割的偏好优化方法，属计算机视觉与医学影像领域，与神经科学问题无直接联系。

### 通过语义-结构对齐重新思考CT合成

[Rethinking CT Synthesis through Semantics-Structure Alignment](https://openreview.net/forum?id=8cb59z0dK9)

主会 · 海报 · 不推送

该研究聚焦于医学CT图像合成与分割掩码引导的生成建模，与脑科学、认知科学或系统生物学无直接关联。

### 透过任意视角看世界：从第三人称视频生成第一人称视频

[Seeing the World through Any Eyes](https://openreview.net/forum?id=GEPHFHPezV)

主会 · 海报 · 不推送

该研究属于计算机视觉与生成式AI，聚焦跨视角视频合成，未直接探究大脑或认知机制，对神经科学推动有限。

### 体育是人工智能的下一个宏大挑战：迈向人类身体技能的科学

[Sport Is The Next Grand Challenge For Artificial Intelligence: Toward A Science Of Human Physical Skill](https://openreview.net/forum?id=0Cbx3dqagk)

立场论文轨 · 录用 · 不推送 · 6.1/10

提出“运动技能”作为AI的下一个宏大挑战，并倡议建立建模人类身体技能的科学议程

**核心优势**　将体育确立为AI的基准领域，把运动学习、运动控制和机器人操作联系起来，兼具科学批判意识

**研究局限**　目前仅是立场/议程文章，缺乏新模型、实验验证或系统性文献整合，具体的研究路线尚停留在方向层面

### SUGAR：可扩展的、由人类视频驱动的可泛化人形机器人全身协调操作学习框架

[SUGAR: A Scalable Human-Video-Driven Generalizable Humanoid Loco-Manipulation Learning Framework](https://openreview.net/forum?id=pgPiH1SLrT)

主会 · 海报 · 简要提及 · 7.6/10

从RGB-D人体视频到可部署人形机器人全身移动操作技能的端到端数据驱动流水线，摆脱推理期参考动作依赖

**核心优势**　三阶段流水线（自动化运动学先验提取→特权物理精炼→可部署策略蒸馏）巧妙解决了人体视频先验不完美且不可直接用于策略学习的核心难题，并在真实硬件上实现零样本迁移、自主故障恢复与长时程抗扰动闭环执行

**研究局限**　依赖仿真特权精炼阶段，sim-to-real差距与接触伪影/遮挡下的先验质量仍是瓶颈；仅在六类任务上评估，缺乏与其他大规模视频预训练方法的系统对比；NeurIPS 2026论文的长期影响力尚待验证

**跨界价值**　神经科学研究常面临从 noisy 行为数据中提取控制策略的挑战，该框架展示了如何融合不完美先验与强化学习实现可泛化控制，为运动控制、技能学习和脑机接口提供算法启示。

### 用于活细胞动态三维虚拟染色的DynaCell评估套件

[The DynaCell Evaluation Suite for Dynamic 3D Virtual Staining of Live Cells](https://openreview.net/forum?id=Uc0kjRCFXo)

数据与评估轨 · 海报 · 简要提及 · 7.1/10

首个面向活细胞3D延时虚拟染色的系统评测套件，揭示回归与生成模型在结构保真与表型保真之间的权衡

**核心优势**　构建了配对3D延时活细胞图像数据集与三层级指标体系（像素保真、细胞器分割、单细胞表型相似度），系统揭示单一指标掩盖的模型权衡，并开源数据与基线模型

**研究局限**　作为NeurIPS评测与数据集类论文，方法学原创性有限，未提出新虚拟染色模型；数据规模仅覆盖3种细胞类型和4种细胞器，泛化性验证不足；对下游任务（追踪、表型分析）的实际收益缺乏端到端验证

**跨界价值**　神经科学严重依赖荧光成像，但光毒性和标记负担限制了长时程活体观测。DynaCell为虚拟染色在3D时延数据上的性能提供了严格评估框架，其标准化基准将推动无标记成像在神经科学中的可靠应用，尤其有利于需要长期追踪细胞动态的研究。

### UltraVoxelGS：面向3D超声重建的体素优先前馈高斯泼溅

[UltraVoxelGS: Voxel-First Feed-Forward Gaussian Splatting for 3D Ultrasound Reconstruction](https://openreview.net/forum?id=Jo1hZK6YQ8)

主会 · 海报 · 不推送

该研究属于医学超声成像与计算机视觉重建方法，虽涉及三维重建技术，但与脑科学、神经科学或认知科学无直接关联。

### 基于变换等变性的预训练医学图像配准模型不确定性估计

[Uncertainty Estimation for Pretrained Medical Image Registration Models via Transformation Equivariance](https://openreview.net/forum?id=vcFcWZeEEC)

主会 · 海报 · 不推送

该研究聚焦医学图像配准模型的不确定性估计，虽与神经影像分析工具有一定关联，但并非神经科学本体问题，方法学贡献局限于医学影像领域。

### UniCon3R：从单目视频进行统一接触感知的4D人体-场景重建

[UniCon3R: Unified Contact-aware 4D Human-Scene Reconstruction from Monocular Video](https://openreview.net/forum?id=D63wCULfGW)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学的人体-场景重建，与神经科学问题无直接关联或明确迁移价值。

### VideoMDM：面向从二维监督生成三维人体运动

[VideoMDM: Towards 3D Human Motion Generation From 2D Supervision](https://openreview.net/forum?id=EYB8rootIX)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学的人体运动生成方法，与脑科学、神经科学或认知科学无直接关系，主要服务于动画与运动分析。

### ViDiHand：视频扩散模型在手部运动重建中的惊人有效性

[ViDiHand: The Surprising Effectiveness of Video Diffusion Models for Hand Motion Reconstruction](https://openreview.net/forum?id=rbIH0DXMsW)

主会 · Spotlight · 简要提及 · 7.4/10

预训练视频扩散模型的表征可直接迁移为无需检测器的4D手部运动重建底座

**核心优势**　证明视频生成模型隐含习得的手-物交互与世界先验可被专门化复用，在多个第一视角基准上大幅超越既有方法，打通生成式视频与具身数据采集。

**研究局限**　任务仍聚焦手部姿态这一较窄领域，缺少与神经科学或系统生物学的直接交叉验证；性能依赖大规模视频扩散模型，泛化到遮挡极端和跨域场景的稳健性有待检验。

**跨界价值**　神经科学日益依赖从自然视频中解析复杂行为（如手部动作），ViDiHand 证明视频扩散模型能突破标注瓶颈，提供鲁棒的运动重建，为行为神经科学、脑机接口和运动解码研究提供了新的方法学基础。

### 看哪里很重要：重新思考3D医学自监督学习中的子体积采样

[Where to Look Matters: Rethinking Sub-Volume Sampling in 3D Medical Self-supervised Learning](https://openreview.net/forum?id=gPf82LsVMO)

主会 · 海报 · 不推送 · 6.0/10

把3D医学自监督学习中的随机子体积裁剪重新表述为“往哪里看”的观测策略问题，用解剖感知的探针采样库替代随机裁剪

**核心优势**　以受控裁剪质量实验揭示采样策略是3D医学SSL中被忽视的瓶颈，并提出即插即用的VolumeProbe框架，在多骨干、多下游任务上一致提升迁移性能。

**研究局限**　属于方法学增量改进而非概念突破；采样库依赖离线构建与解剖先验，跨模态/跨器官泛化性未充分验证；机制分析偏描述性，且与神经科学读者关联较弱。

### 跨骨架重定向为何不可辨识：生成式运动模型的结构性局限

[Why Cross-Skeleton Retargeting Is Non-Identifiable: Structural Limits of Generative Motion Models](https://openreview.net/forum?id=4KPh2cXttv)

主会 · 海报 · 不推送

该文研究跨骨架运动生成的生成模型可辨识性理论问题，属计算机视觉/图形学领域，与神经科学、认知科学无直接关联或明确迁移价值。

### π²：一个简单的二维到三维配准框架

[$\\pi^2$: A Simple Framework for 2D-to-3D Registration](https://openreview.net/forum?id=vm3afPOLqE)

主会 · 海报 · 不推送

该研究属于计算机视觉与三维配准的方法学工作，与神经科学问题无直接关联或明确迁移价值。

### Camera3R：基于异构相机模型的前馈三维重建

[Camera3R: Feed-Forward 3D Reconstruction from Heterogeneous Camera Models](https://openreview.net/forum?id=0K6xev69k8)

主会 · 海报 · 不推送

该研究属于计算机视觉中的三维重建方法，与神经科学问题无直接关联，且未展示对神经科学研究的明确迁移价值。

### FoundSurface：基于无位姿图像的面向前馈光线式三维场景表面重建

[FoundSurface: Feedforward Ray-Based 3D Scene Surface Reconstruction from Unposed Images](https://openreview.net/forum?id=mwnXqnBf8n)

主会 · 海报 · 不推送

该研究属于计算机视觉与三维重建领域，与神经科学问题无直接关联，其方法也不具备明确的神经科学迁移价值。

### G2Fusion：通过配准-复原演化实现几何到生成的图像融合

[G2Fusion: Geometric-to-Generative Image Fusion via Registration-Restoration Evolution](https://openreview.net/forum?id=roBp7fgTLy)

主会 · 海报 · 不推送

该研究聚焦于多模态图像融合的配准与复原，属计算机视觉领域，与神经科学问题无直接关联或明确迁移价值。

### GeoCurv-TTT：用于3D测试时训练的几何感知变形修复

[GeoCurv-TTT: Geometry-Aware Deformation Restoration for 3D Test-Time Training](https://openreview.net/forum?id=FnOlkLApNW)

主会 · 海报 · 不推送

该研究是3D点云分类的测试时训练与几何变形方法，属于计算机视觉与机器学习领域，与神经科学问题无直接关联或明确迁移价值。

### GMOS：在三维空间与时间中锚定运动目标分割

[GMOS: Grounding Moving Object Segmentation in 3D Space and Time](https://openreview.net/forum?id=2frdhyNQkV)

主会 · 海报 · 不推送

该研究属于计算机视觉中的运动目标分割方法，虽涉及运动处理但面向视频感知工程任务，与神经科学问题无直接关联或明确迁移价值。

### HOGWARTS：通过虚拟相机空间缓解透视畸变以实现6DoF头部姿态估计

[HOGWARTS: Mitigating Perspective Distortion for 6DoF Head Pose Estimation via Virtual Camera Space](https://openreview.net/forum?id=eBZJLTaCK2)

主会 · 海报 · 不推送

该研究属于计算机视觉中的头部姿态估计方法学，聚焦几何畸变校正，与神经科学问题无直接联系或明确迁移价值。

### HoloGene：学习将切片空间转录组提升为整体三维基因场

[HoloGene: Learning to Lift Sliced Spatial Transcriptomics to Holistic 3D Gene Fields](https://openreview.net/forum?id=UPzmDuUKQ3)

主会 · 海报 · 不推送 · 5.3/10

面向切片式空间转录组数据的各向异性隐式神经表示框架，将稀疏轴向上的连续三维基因表达场重建从通用INR推进到采集感知建模。

**核心优势**　明确针对序列切片ST在平面内密集、轴向稀疏的采集特性设计各向异性条件INR，并将表征学习、伪标签条件与切片间协方差对齐整合为统一的三维基因场估计流程，问题定位和建模直觉清晰。

**研究局限**　方法组件（GAE、FiLM、伪标签监督、CORAL、INR）均为已有技术的组合，缺少全新学习范式或理论贡献；摘要仅报告在留出切片上的重建与生物学保真度指标提升，未给出跨平台/跨组织泛化、切片间距敏感性或下游生物学发现的外部验证，难以支撑顶刊级影响力。

### 参考标准应有多完整？荧光斑点检测的基准审计

[How Complete Should a Reference Be? A Benchmark Audit for Fluorescence Spot Detection](https://openreview.net/forum?id=eBkHgucGKp)

数据与评估轨 · 海报 · 不推送 · 5.7/10

基准评测的“参考答案”本身不唯一：更换标注参考即可改变荧光斑点检测器的F1与排名，呼吁将参考审核纳入模型选择流程

**核心优势**　将评测参考作为可审计变量而非固定真值，通过Raw/Lenient/Strict三套参考与标注保留压力测试，定量展示参考定义对F1和top-1排名的影响

**研究局限**　限于单一公开FISH\_spots数据集与斑点检测这一较窄任务，缺少跨数据集、跨模态验证；方法学贡献偏向评测规范建议，未提出新的检测算法或理论框架

### JODA：用于铰接物体的可组合关节动力学

[JODA: Composable Joint Dynamics for Articulated Objects](https://openreview.net/forum?id=y49DW1RjHQ)

主会 · 海报 · 不推送

该研究面向仿真与具身AI的铰接物体关节动力学建模，与神经科学问题无直接关联，但具身AI的物理仿真环境或可间接用于感觉运动研究。

### 大语言模型增强的协变量调整响应自适应随机化设计

[Large Language Models Enhanced Covariate-adjusted Response-adaptive Randomization Design](https://openreview.net/forum?id=cvfLpD9htA)

主会 · 海报 · 简要提及 · 7.5/10

将少样本LLM预测作为数据依赖型辅助信号，通过重采样聚合与校准嵌入CARA自适应随机化，提升统计功效与受试者福利

**核心优势**　首次系统处理LLM少样本预测在自适应试验中引入的数据依赖随机性与预测间相关性，给出理论保证并说明校准后的LLM信号何时真正提升功效

**研究局限**　以方法学与模拟为主，缺乏真实临床试验实证；LLM信号质量与校准误差对理论增益的敏感性未被充分刻画，可迁移性受限于统计设计领域

**跨界价值**　神经科学试验常面临样本有限和协变量复杂的问题，该研究展示了如何利用LLM处理非结构化数据来改进自适应设计，可能提升神经科学临床研究的效率和伦理水平，值得关注。

### PIS：用于蒙皮权重细化的姿态插值平滑性方法

[PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement](https://openreview.net/forum?id=bfpbtJ168y)

主会 · 海报 · 不推送

该文属于计算机图形学中的三维角色绑定与蒙皮权重优化，与神经科学问题无直接关联，迁移价值有限。

### 通用可泛化鲁棒点云配准的任意配准模型

[Register Anything Model for Generalizable and Robust Point Cloud Registration](https://openreview.net/forum?id=qZ0AeP1jSv)

主会 · 海报 · 不推送

该研究属于三维计算机视觉与几何配准方法，与脑科学、神经科学或系统生物学无直接理论或实验关联。

### RSPReg：面向点云配准的可靠性感知结构原型学习

[RSPReg: Reliability-aware Structural Prototype Learning for Point Cloud Registration](https://openreview.net/forum?id=OjR3vaQ1iv)

主会 · 海报 · 不推送

该研究为计算机视觉中的3D点云配准方法，与神经科学、认知科学无直接理论或实验关联。

### S2MDF：一种即插即用的无交叉多物体符号距离场层

[S2MDF: A Plug-And-Play Layer for Intersection-Free Multi-Object Signed Distance Fields](https://openreview.net/forum?id=teTTi6AXHC)

主会 · 海报 · 不推送

该工作属于3D计算机视觉与图形学的隐式曲面表示方法，与脑科学或神经科学无直接关联，其多物体符号距离场约束对神经科学建模的迁移价值有限。

### SAMoR：任意骨架与拓扑的关节物体运动建模

[SAMoR: Motion Modelling for Articulated Objects of Any Skeleton and Topology](https://openreview.net/forum?id=p5UNbKdSNp)

主会 · 海报 · 不推送

该研究属于计算机视觉与图形学的运动表征学习，与脑科学问题无直接关联，对神经科学方法学的迁移价值有限。

### SchemaPose：基于RGB的类别级姿态估计与参数化类别模式

[SchemaPose: RGB-Based Category-Level Pose Estimation with Parametric Category Schema](https://openreview.net/forum?id=93hpW8Bvpx)

主会 · 海报 · 不推送

该研究属于计算机视觉中的物体姿态估计，与神经科学问题无直接关联或明确迁移价值。

### Seg3DParts：基于分割的可控部件级三维生成

[Seg3DParts: Segmentation-Grounded Controllable Part-Level 3D Generation](https://openreview.net/forum?id=l2ZdxpKi1O)

主会 · 海报 · 不推送

该研究属于计算机视觉与三维生成领域，与神经科学问题无直接关联，也缺乏明确的迁移价值。

### SemGeo-Gen：无监督生成近似跨实例语义-几何对应关系

[SemGeo-Gen: Unsupervised Generation of Approximate Cross-Instance Semantic-Geometric Correspondences](https://openreview.net/forum?id=ytcyAkt461)

主会 · 海报 · 不推送

该研究聚焦于3D计算机视觉中的跨实例语义-几何对应生成，与神经科学无直接关联，且方法学迁移价值有限。

### TrackCraft3R：重新利用视频扩散Transformer进行稠密3D追踪

[TrackCraft3R: Repurposing Video Diffusion Transformers for Dense 3D Tracking](https://openreview.net/forum?id=46qtUc033H)

主会 · 海报 · 不推送 · 6.8/10

将视频扩散Transformer从逐帧生成范式改造为参考锚定的前馈稠密3D追踪器，兼顾精度与效率

**核心优势**　用双潜变量表示与时间RoPE对齐把视频DiT的生成先验转化为稠密3D追踪能力，只需LoRA微调即达SOTA，且速度快1.3倍、峰值显存低4.6倍

**研究局限**　纯计算机视觉方法，与神经科学问题无直接关联；依赖已有逐帧重建点图，误差会级联传播，且NeurIPS论文的长期影响力尚待检验

### VLS：面向开放词汇部件级三维重建的视觉-语言-形状模型

[VLS: A Vision-Language-Shape Model for Open-Vocabulary Partonomic 3D Reconstruction](https://openreview.net/forum?id=6LlHvYynTV)

主会 · 海报 · 不推送

该研究属于计算机视觉与三维重建领域，聚焦开放词汇部件级物体重建，与神经科学问题无直接关联，也缺乏明确的方法迁移价值。

## 工作坊阅读线索

- **Shaped by What’s Missing** 在 NeurReps Proceedings 报告大鼠运动的转换结构，比较关键点、关节角和仿真控制表示。[论文](https://arxiv.org/abs/2611.00688) · [NeurReps 议程](https://neurreps.org/)
- **Learning Behaviorally Relevant Dynamics in Multimodal Neural Recordings** 讨论如何从多模态神经记录中提取与行为有关的动力学。[论文](https://arxiv.org/abs/2611.05167) · [Brain & Body 工作坊](https://brainbodyfm-workshop.github.io/)
- Brain & Body 议程还列有 **The Platonic Brain**、**CorticAll** 和 **Mighty Mouse**，分别涉及 EEG 模型表征、皮层解码和动物姿态。[工作坊议程](https://brainbodyfm-workshop.github.io/)

## 语料范围与筛选依据

目录截点为 2026 年 12 月 5 日。官方日程 JSON 返回 9,275 条事件，无下一页。按 OpenReview 论文 ID 去重，缺少 ID 时核对规范化标题与作者。三条录用轨道的结果如下。[官方日程数据](https://neurips.cc/static/virtual/data/neurips-2026-orals-posters.json) · [官方摘要数据](https://neurips.cc/static/virtual/data/neurips-2026-abstracts.json)

| 轨道 | 官方公布录用数 | 本地覆盖 |
| --- | ---: | ---: |
| 主会 | 7,899 | 7,892 |
| Evaluations & Datasets | 970 | 970 |
| Position Paper | 137 | 137 |
| 合计 | 9,006 | 8,999 |

主会还有 7 篇差额待核。匿名 OpenReview 接口返回 HTTP 403，官网 Downloads 页面中另有 4 条日程，所属轨道尚未核实。工作坊只列已找到的阅读线索。[主会录用公告](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-main-track-review-process/) · [数据与评估轨公告](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-evaluations-datasets-track/) · [立场论文轨公告](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-position-paper-track/) · [官网 Downloads](https://neurips.cc/Downloads/2026)

本地三轨 8,999 篇均有官方摘要。模型辅助给全量语料打短标签，结合摘要复核含糊条目，最终将 378 篇入选论文的标题和官方摘要送入 deepseek-flash。正式评估沿用周报的领域分类、分域评分和详细分析。核心域和域外高影响采用对应量表计算加权总分，域外局限只完成领域分类。达到 7.0 分的条目另生成推荐理由和交叉标签。导读优先考虑实验设计、数据复用和方法验证价值，使用官方摘要及所列论文或项目页面。
