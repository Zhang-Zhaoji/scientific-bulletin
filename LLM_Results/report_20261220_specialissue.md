# 从脑电到视觉解码｜ICLR 2027 神经科学专题

生成日期　2026-12-20

## 📊 本期概览 {#overview}

把人看到的东西从脑活动中还原出来时，模型究竟读到了多少脑信号？本期可以从两篇论文读起。BiSURE 尝试让图像到脑活动、脑活动到图像两个方向共享表征。Bit Budget 反过来追问，在语言模型已经能猜出下一个词的情况下，脑电还提供多少额外信息？这两个问题也适合用来读后面的跨被试迁移和神经解码研究。

[会议日程](https://iclr.cc/Conferences/2027/Dates) · [OpenReview](https://openreview.net/group?id=ICLR.cc/2027/Conference) · [数据快照](https://huggingface.co/datasets/nielsr/iclr-2027-reviews/tree/8d94772af773e1a3ec1ab4736a8192954e797f4c)

主会定于 2027 年 4 月 26–28 日举行，研讨会为 4 月 29–30 日。官方日程论文接口返回空列表，OpenReview API 返回 429。本次依据 nielsr 整理的公开论坛快照（CC BY 4.0），按论坛 ID 对齐决定和评审。42,762 条投稿中有 7,561 条撤稿、2,250 条直接拒稿。其余 32,951 条各有一项决定，明确录用 10,876 篇、有条件录用 19 篇、拒稿 22,056 篇。未核实最终日程、展示类型和作者单位，暂不统计地区。

沿用 NeurIPS 2026 的标题与摘要规则，明确录用中有 169 篇核心候选、298 篇扩展候选。19 篇有条件录用均未命中。关键词筛选可能漏检，ICLR 的领域标签也无法直接套用 NeurIPS 专题标签。467 篇均由 deepseek-flash 按周报流程评估，深度解读 135 篇，简要提及 163 篇，不推送 169 篇。以下按领域和等级排列。周报分与匿名评审均分独立，解读依据摘要。

## 核心域 · 深度解读（135 篇）

### BiSURE：迈向视觉编码与解码的统一神经表征

[BiSURE: Toward a Unified Neural Representation for Visual Encoding and Decoding](https://openreview.net/forum?id=UFhrCgyAS1) · 周报 8.64 分 · [决定](https://openreview.net/forum?id=UFhrCgyAS1&noteId=2DWRdP6tHF)

该研究提出BiSURE框架，将图像与EEG、MEG、fMRI响应映射到统一潜在空间，实现双向编码与解码，并保留各模态与被试的私有接口。其核心创新在于通过一致性约束连接图像与脑衍生表征，使一个被试的神经响应可经潜在空间预测另一被试的响应。这为视觉表征的跨模态、跨被试可交换性提供了可检验的计算范式，对脑机接口与群体神经编码建模具有方法学意义。

**局限**　依赖预训练CLIP特征和特定模型架构，在更复杂自然任务、更多被试及临床群体上的泛化性有待验证；翻译精度虽高但仍低于直接图像编码。

### 比特预算：脑电信号在冻结语言先验之外能提供多少信息？

[BIT BUDGET: HOW MUCH INFORMATION DOES EEG ADD BEYOND A FROZEN LANGUAGE PRIOR?](https://openreview.net/forum?id=AvTHamK9hj) · 周报 8.52 分 · [决定](https://openreview.net/forum?id=AvTHamK9hj&noteId=5Ee77fOhjK)

该研究提出Bit Budget框架，将EEG到文本的解码视为通信信道问题，量化了神经信号超越冻结语言先验的文本特异性信息。在ZuCo数据集上，眼动提供了显著的信息下界（0.271比特/词元），而EEG的增量信息有限。这项工作对脑机接口和语言解码领域具有重要方法学意义，警示了语言模型先验可能掩盖神经信号的真实贡献，并提供了评估解码器性能的校准工具。

**局限**　结论基于特定EEG特征（带功率）和数据集（ZuCo、COFETT），可能不适用于其他神经信号或解码范式；未探索其他特征表示或更高密度EEG的潜在信息。

### 从成对不可约交互中学习脑超图

[Learning Brain Hypergraphs from Pairwise-Irreducible Interactions](https://openreview.net/forum?id=43WxhCxz0w) · 周报 8.50 分 · [决定](https://openreview.net/forum?id=43WxhCxz0w&noteId=v009ICbCvU)

该研究提出HyPI框架，从数据中实证定义而非预先构造脑区间的更高阶交互，解决了当前脑超图模型无法证明其捕捉了超越 pairwise 统计的信息这一根本问题。方法对三/四脑区组合量化其偏离 pairwise 可解释性的程度，为功能连接分析提供了更严格的高阶交互检测工具，有望提升对多脑区协同编码的理解，并推动脑网络建模从结构定义转向证据驱动。

**局限**　计算复杂度随组规模增长可能限制全脑应用，且当前最高仅验证到四阶交互；主要基于静息态功能连接，未涉及任务态或跨模态验证。

### 基于分层高斯滤波器的闭式预测编码

[Closed-form predictive coding via hierarchical Gaussian filters](https://openreview.net/forum?id=bI5Ipzccvt) · 周报 8.46 分 · [决定](https://openreview.net/forum?id=bI5Ipzccvt&noteId=OO3HIG2OPD)

该研究将预测编码网络重新表述为深度层级高斯滤波器，恢复了变分推导所要求的精度加权预测误差，从而解决了预测编码在训练深度网络时速度慢、性能随深度增加而急剧下降的痛点。它不仅在理论上统一了预测编码与贝叶斯滤波框架，还提供了局部、快速且生物学合理的训练算法，为理解皮层层次推断和开发类脑计算模型提供了新路径。

**局限**　核心实证以FashionMNIST为主，虽扩展至卷积和注意力架构，但缺少ImageNet、大规模语言或多模态任务验证；所谓神经网络可扩展性证据仍受基准规模限制，与反向传播的最终性能差距在更深网络上的稳健性也需检验。

### 过程比输出更能区分人类与机器

[Process Matters more than Output for Distinguishing Humans from Machines](https://openreview.net/forum?id=5rpUaMPD3a) · 周报 8.44 分 · [决定](https://openreview.net/forum?id=5rpUaMPD3a&noteId=sM8lpt48oQ)

该研究挑战了以输出论英雄的图灵测试范式，转而从认知过程视角区分人类与机器。通过设计行为实验并建模决策 dynamics，作者证明过程特征比最终输出更能稳健地鉴别人类与AI系统。这一工作为认知神经科学提供了新的理论框架和实验范式，对理解人类认知独特性及评估AI的类人程度具有重要启示，并为人机交互与神经伦理学开辟了新方向。

**局限**　过程特征的定义与任务选择仍依赖特定认知范式，对神经机制的直接解释有限；P-SFT的跨任务优势消失也提示结论受任务绑定效应影响。

### 自主智能体的内在目标：分层探索捕获果蝇未来意志行动

[Intrinsic Goals for Autonomous Agents: Hierarchical Exploration Captures Future Volitional Action in Drosophila](https://openreview.net/forum?id=ImKOctG8Ly) · 周报 8.38 分 · [决定](https://openreview.net/forum?id=ImKOctG8Ly&noteId=KOWxtJHAVK)

该研究将果蝇全脑记录与神经力学数字孪生相结合，首次在计算层面揭示了内在目标如何驱动无外部线索的自发探索行为。作者通过分层强化学习框架，成功预测了10秒后的自主决策，为理解生物自主性的涌现机制提供了可检验的理论模型。这项工作不仅 bridging 了强化学习与系统神经科学，也为构建具有内在动机的自主智能体提供了生物学启示，对计算神经科学和机器人学均有重要参考价值。

**局限**　依赖虚拟拴系球范式与固定运动基元库，未在自由行为或更复杂生态任务中验证；果蝇全脑记录的因果性及模型泛化到其他物种仍需检验。

### 重新评估反向传播的生物学合理性

[Reassessing the Biological Plausiblity of Backpropagation](https://openreview.net/forum?id=vB03LB7mFv) · 周报 8.35 分 · [决定](https://openreview.net/forum?id=vB03LB7mFv&noteId=JhLEprsqYx)

本文重新审视了反向传播的生物合理性争议，指出传统批评基于对BP的狭隘定义（前馈/DAG架构）。作者引入拉格朗日乘子方法，将BP推广到更一般的循环网络和约束优化框架，表明生物合理性的评估需区分算法与网络拓扑。这一工作为理解大脑学习机制提供了更灵活的理论视角，并弥合了神经科学与机器学习在信用分配问题上的分歧，对计算神经科学和神经形态工程具有重要启示。

**局限**　作为会议论文，文献整合的广度和深度可能受篇幅限制，对最新替代算法（如预测编码、反馈对齐）的覆盖不够全面，实验仅限特定网络拓扑。

### 环形预测编码模型释放测试时计算能力

[Circular Predictive Coding Models Unlock Test-Time Computation](https://openreview.net/forum?id=l8cRwOCaUt) · 周报 8.28 分 · [决定](https://openreview.net/forum?id=l8cRwOCaUt&noteId=9WvG4KFc1g)

该研究将预测编码与平衡传播从训练工具拓展为测试时推理引擎，通过闭环前馈网络实现迭代算法推理。其核心创新在于利用能量最小化的连续松弛产生有效循环计算，使模型在测试时具备自适应计算能力。这为理解皮层循环计算的能量基础提供了新视角，也为构建高效神经形态计算模型开辟了新路径。

**局限**　实验规模限于中等复杂度任务（如图像分类和NLP），缺乏与大规模预训练模型的直接比较；环形结构的训练稳定性和收敛性未充分探讨。

### EEG基础模型的承诺与风险：论预训练的作用

[Promises and Perils of EEG Foundation Models: On the Role of  Pretraining](https://openreview.net/forum?id=1BgLPiFs5i) · 周报 8.27 分 · [决定](https://openreview.net/forum?id=1BgLPiFs5i&noteId=Ag7gJI3U9t)

该研究系统评估了EEG基础模型中预训练的实际贡献，通过跨23个编码器配置的严格实验，区分了预训练表征与编码器架构及适配协议的影响。研究发现预训练收益具有任务依赖性，且预训练任务与下游任务的对齐程度决定了迁移效果。这项工作为EEG基础模型的评估建立了方法学基准，对神经科学中自监督学习的应用具有重要指导意义。

**局限**　研究局限于EEG模态和特定预训练范式（掩码预测），未探索其他自监督目标（如对比学习）或跨模态（如EEG-fMRI）的泛化性；且未提供改进目标的具体设计方案。

### 感官几何结构决定了多模态空间编码的参考系

[Sensory Geometry Sets the Reference Frame of Multimodal Spatial Codes](https://openreview.net/forum?id=JduaNIDbtl) · 周报 8.25 分 · [决定](https://openreview.net/forum?id=JduaNIDbtl&noteId=eRnuNFFuQy)

该研究通过训练循环神经网络预测多感官输入（视觉与双耳听觉），揭示了感觉信号的几何特性如何决定空间表征的参考系。模型自发形成了类似海马体的世界中心（异我中心）地图，且听觉线索的方位依赖性促进了这一过程。这项工作将多感官整合、预测学习与空间认知联系起来，为理解海马空间编码的起源提供了计算原则，并强调了感觉环境在塑造认知地图中的关键作用。

**局限**　基于循环网络的虚拟仿真，与真实海马生理尚有距离；allocentricity指标仅基于朝向一致性，未覆盖完整位置野特性；且未考察多感官整合随训练时程的动态变化。

### 预训练神经元级表征实现跨被试神经解码器的零样本迁移

[Pretrained Neuron-Level Representations Enable Across-Subject Zero-Shot Transfer of Neural Decoders](https://openreview.net/forum?id=JzDxBbSw8L) · 周报 8.18 分 · [决定](https://openreview.net/forum?id=JzDxBbSw8L&noteId=4EyLCxeTDe)

该研究提出Zen框架，通过预训练的神经元级编码器为每个神经元生成可迁移的表示，从而将解码器参数与具体记录解耦。这解决了电生理记录中神经元群体无序且无共享输入空间的难题，实现了跨被试零样本解码。方法学创新显著，为脑机接口和神经群体编码研究提供了可泛化的新范式。

**局限**　零样本解码的评估局限于特定任务（奖励、视觉行为），跨脑区及更复杂行为范式的泛化性尚待验证；对神经元表示的可解释性分析不足。

### 扰动传播：无需权重传输的可扩展局部学习

[Perturbation Propagation: Scalable Local Learning without Weight Transport](https://openreview.net/forum?id=5T4cPwU3Nh) · 周报 8.17 分 · [决定](https://openreview.net/forum?id=5T4cPwU3Nh&noteId=RwUgsCzAaB)

该研究提出“扰动传播”学习算法，旨在解决反向传播的两个核心生物不可行性：精确导数与权重传输。通过局部扰动信号传播误差，算法在保持可扩展性的同时，仅需前向权重和局部可塑性，为模拟神经形态硬件上的低能耗学习提供了新路径。其理论框架连接了计算神经科学与机器学习，对理解大脑学习规则及设计节能AI硬件具有重要启示。

**局限**　模拟硬件的能效优势主要基于组件级估计而非全系统实测，且与反向传播的性能差距在复杂任务上仍需进一步评估。

### BOLDFlow：基于条件流匹配从脑电重建网络水平fMRI功能连接

[BOLDFlow: Network-Level Recovery of fMRI Connectivity from EEG via Conditional Flow Matching](https://openreview.net/forum?id=JdSRS0BDoS) · 周报 8.17 分 · [决定](https://openreview.net/forum?id=JdSRS0BDoS&noteId=Pd7VZFfeRZ)

该研究提出BOLDFlow，利用条件流匹配从EEG推断全脑BOLD功能连接，克服了传统回归方法因坍缩至条件均值而丢失跨区域协方差的局限。其核心创新在于对分区BOLD活动的条件分布进行生成式建模，而非仅做逐点预测，从而更忠实地恢复网络级连接模式。这一方法为在缺乏fMRI的场景下大规模获取类fMRI连接组提供了新途径，对脑网络研究和临床转化具有重要价值。

**局限**　仅在静息和睡眠数据上验证，缺乏任务态数据；计算成本较高；EEG-fMRI映射的神经生物学可解释性有限。

### 用语言模型中的稀疏特征解释大脑对语言的反应

[Interpreting Brain Responses to Language with Sparse Features from Language Models](https://openreview.net/forum?id=ocT8JYyJ19) · 周报 8.17 分 · [决定](https://openreview.net/forum?id=ocT8JYyJ19&noteId=8EA81l6VFA)

该研究提出增强稀疏编码模型，用层次化稀疏自编码器特征替代语言模型的稠密隐藏状态，并显式纳入 surprisal 作为预测变量，从而在人类语言皮层反应与语言模型表征之间建立更可解释的映射。它回应了“黑箱对黑箱”的批评，为认知神经科学提供了一种可解释的建模框架，有望揭示语言加工中层次化特征的表征机制。

**局限**　样本量较小（8名被试），且仅使用200个句子，特征可解释性和泛化性有待更大数据集验证；稀疏自编码器的解释仍依赖人工标注。

### 用语言教学神经解码器

[Teaching Neural Decoders with Language](https://openreview.net/forum?id=lwPX4Nyq8J) · 周报 8.10 分 · [决定](https://openreview.net/forum?id=lwPX4Nyq8J&noteId=0ez5FMAwAE)

该研究提出语言监督（LaS）框架，利用自然语言类描述作为监督信号，取代传统的类标签监督，通过学习的投影将神经特征与文本原型对齐，从而进行解码。在视觉、运动和语音解码任务上，LaS在七种编码器架构上均优于基线，语音解码准确率最高提升9.33个百分点。该方法增强了类间关系的可解释性，为脑机接口解码提供了新范式，并展示了语言模型与神经数据结合的潜力。

**局限**　语言描述的质量和覆盖面可能影响性能，且未与大规模预训练语言模型进行端到端微调对比；理论分析基于简化假设，实际场景中的配对成本问题仍需更广泛的实证检验。

### 用与人类对齐的视觉-语言模型闭合感知-行动环路

[Closing the Perception-Action Loop with Human-Aligned Vision-Language Models](https://openreview.net/forum?id=HhzviI53Cr) · 周报 8.08 分 · [决定](https://openreview.net/forum?id=HhzviI53Cr&noteId=c4NNowwVAx)

该研究将视觉语言模型置于类似人类的注视约束下，迫使模型通过选择注视点来主动采样视觉信息，从而在部分观察条件下完成感知-行动闭环。这为理解人类主动视觉的算法基础提供了可计算模型，并揭示了注视策略与信息整合之间的权衡。研究不仅连接了认知神经科学与人工智能，也为探索视觉注意、眼动控制及感知决策的神经机制提供了新范式。

**局限**　微调依赖特定人类注视数据集，跨任务、跨物种的泛化性未充分验证；神经对齐分析主要基于相关性，因果机制探索有限。

### TRIM：基于矩的时间子空间重建用于脉冲神经网络的训练后结构化剪枝

[TRIM: Temporal-subspace Reconstruction Induced by Moments for Post-Training Structured Pruning of Spiking Neural Networks](https://openreview.net/forum?id=meVGXdnvk6) · 周报 8.07 分 · [决定](https://openreview.net/forum?id=meVGXdnvk6&noteId=BB3Kmb41uk)

该研究提出了首个无需重训练或微调的脉冲神经网络（SNN）训练后结构化剪枝框架TRIM。通过基于少量校准集的膜电位重建代理基线，并利用矩诱导的时间子空间重建，TRIM在保持模型性能的同时显著压缩SNN规模。这项工作为神经形态计算和脑启发模型的高效部署提供了新思路，对计算神经科学中大规模脉冲网络的分析与模拟具有重要方法学意义。

**局限**　仅使用均值和线性趋势作为时间子空间可能无法捕捉SNN中更复杂的高阶时间动态；实验主要基于视觉SNN和脉冲语言模型，跨任务和跨模态的泛化性有待验证；与需要微调的方法相比，在极端压缩比下的性能优势可能有限。

### BrainPFN：基于先验数据拟合网络的摊销脑-行为预测

[BrainPFN: Amortized Brain-Behaviour Prediction via Prior-Data Fitted Networks](https://openreview.net/forum?id=NXCIy3ulhn) · 周报 8.05 分 · [决定](https://openreview.net/forum?id=NXCIy3ulhn&noteId=t5Sny6UApv)

该研究提出BrainPFN，利用先验数据拟合网络实现摊销式脑-行为预测，克服了传统KRR需逐数据集调参、难以迁移且小样本性能骤降的局限。其核心创新在于将大量模拟或已有队列的先验知识编码进Transformer，从而对新队列仅需少量受试者即可快速适配，为临床与认知神经科学中常见的小样本研究提供了高效、可迁移的预测框架，有望推动脑基础模型在行为表型预测中的实际落地。

**局限**　仍需依赖标注上下文进行推理，且主要针对连续行为分数；对更高维或跨模态行为表型的泛化能力及可解释性尚未充分验证。

### DANCE：在脑电图中检测并分类事件

[DANCE: Detect and Classify Events in EEG](https://openreview.net/forum?id=falM6GwzJq) · 周报 8.03 分 · [决定](https://openreview.net/forum?id=falM6GwzJq&noteId=KsQoSXzVpu)

DANCE将神经解码重构为集合预测问题，直接从连续、未对齐的EEG信号中联合检测并分类事件，突破了传统方法依赖已知事件起始点的限制。在十个跨领域数据集上的评估表明，该方法对毫秒至秒级事件均具有稳健性能，为真实世界连续脑电监测（如癫痫发作检测、睡眠分期、脑机接口）提供了通用且可扩展的解决方案。其核心创新在于将事件检测与分类统一到端到端深度学习框架，显著提升了临床与自然场景下神经信号解码的实用性。

**局限**　仅在EEG模态上验证，未涉及其他神经记录（如钙成像、电生理）；计算复杂度与实时性未充分讨论；跨数据集泛化依赖大规模训练，小样本场景性能未知。

### NeuroLens：从慢性记录中学习神经语义的潜在嵌入

[NeuroLens: Learning Latent Embeddings of Neural Semantics from Chronic Recordings](https://openreview.net/forum?id=lEfFuKX6oA) · 周报 8.03 分 · [决定](https://openreview.net/forum?id=lEfFuKX6oA&noteId=h1Ix7VUuZ3)

NeuroLens针对慢性神经记录中群体变化导致表征难以追踪的痛点，基于LeJEPA自监督架构，将跨天变化的神经群体映射到统一潜在空间，并用时间预测器捕捉潜在状态动态。该模型为研究学习与认知过程中神经表征的长期演变提供了稳健的计算工具，有望推动跨会话解码与表征漂移机制的研究。

**局限**　模型依赖于大规模多天预训练数据，在数据稀缺或行为范式快速变化的场景下泛化能力未充分验证；且当前证据主要基于解码性能与表征几何分析，对潜在空间的因果解释仍有限。

### CAPT：一种多任务连续自回归Transformer，实现钙群体动态的跨数据集与跨物种迁移

[CAPT: A Multi-task Continuous Autoregressive Transformer enabling Cross-dataset and Cross-species Transfer for Calcium Population Dynamics](https://openreview.net/forum?id=SpaUF4wO1r) · 周报 8.03 分 · [决定](https://openreview.net/forum?id=SpaUF4wO1r&noteId=k1ANgpBJfo)

CAPT提出了一种连续自回归Transformer，直接建模钙成像的连续迹线，并通过多任务学习实现跨数据集、跨物种的群体动态迁移。该工作解决了钙成像数据碎片化、模型难以复用的问题，为大规模神经群体分析提供了可扩展的通用表征框架，有望推动系统神经科学中跨实验室、跨物种的比较研究。

**局限**　预训练仅基于小鼠数据，跨物种迁移性能虽优于基线但绝对精度未报告；且仅评估了预测和解码任务，未涉及神经科学机制发现或闭环干预验证。

### 神经数据不再枯燥：面向数据复用的智能体AI基准测试

[Neurodata Without Boredom: Benchmarking Agentic AI for Data Reuse](https://openreview.net/forum?id=nMfoOlJcm6) · 周报 8.02 分 · [决定](https://openreview.net/forum?id=nMfoOlJcm6&noteId=XhGYBQLVco)

该研究针对神经科学数据高度碎片化、复用成本高的痛点，构建了首个评估智能体AI（Agentic AI）自动化数据复用能力的基准测试。作者选取八篇大规模小鼠神经群体记录论文，涵盖多样记录模态与实验范式，系统量化了LLM在解析代码、文档与数据格式上的表现。这项工作为神经科学数据生态的自动化与标准化提供了关键方法学工具，有望显著降低数据复用的门槛，推动跨实验室协作与可重复研究。

**局限**　基准仅涵盖八篇近期小鼠神经群体记录论文，数据模态和任务类型有限，结论的普适性仍需在更广泛的数据集和物种中验证。

### fMRI编码模型是否保持跨被试迁移？诊断并弥合脑-模型迁移差距

[Do fMRI Encoding Models Preserve Cross-Subject Transfer? Diagnosing and Reducing the Brain--Model Transfer Gap](https://openreview.net/forum?id=RX2UGTRAKz) · 周报 8.00 分 · [决定](https://openreview.net/forum?id=RX2UGTRAKz&noteId=v5X1lyyJ5e)

该研究首次系统评估了fMRI编码模型预测的跨被试迁移能力，揭示了模型预测与实测脑响应之间的“迁移鸿沟”：训练模型预测源被试响应并不能保证其预测能像实测响应一样迁移到新被试。作者在NSD数据集上比较了4种骨干网络与3种预测器，并进一步诊断了该鸿沟的来源，提出了减少鸿沟的策略。这项工作对基于编码模型的脑机接口、跨被试解码以及认知神经科学中的模型泛化性评估具有重要方法学意义，提醒研究者不能简单将模型预测等同于脑响应。

**局限**　主要基于NSD和BOLD5000数据集，跨数据集和跨任务泛化性仍需验证；PSS仅关注源群体子空间，可能忽略其他重要表征维度。

### MindLoop：面向fMRI到图像重建的闭环大脑监督

[MindLoop: Closed-Loop Brain Supervision for fMRI-to-Image Reconstruction](https://openreview.net/forum?id=cokrboeKon) · 周报 7.98 分 · [决定](https://openreview.net/forum?id=cokrboeKon&noteId=j3C71A3DfO)

该研究针对fMRI-to-image重建中的监督不对称问题，提出MindLoop闭环脑监督框架，将试次特异的脑响应直接作为监督信号，而不仅作为输入。这种方法学创新使解码表征更受脑活动约束，有望提升重建的神经保真度，并为理解视觉表征提供更可靠的脑-机接口工具。对计算神经科学家和神经影像研究者具有重要参考价值。

**局限**　仅在 Natural Scenes Dataset 上验证，跨数据集、跨物种及跨脑区泛化性未知；计算开销与实时闭环可行性未充分讨论；缺乏与侵入式电生理数据的直接对照。

### PHASE：一种用于颅内脑电的生理学引导分层基础模型

[PHASE: A Physiology-Guided Hierarchical Foundation Model for Intracranial EEG](https://openreview.net/forum?id=mALVTjwHBq) · 周报 7.98 分 · [决定](https://openreview.net/forum?id=mALVTjwHBq&noteId=XrX5iKfP9k)

该研究提出PHASE，一种生理引导的分层基础模型，用于颅内脑电（iEEG）分析。针对现有基础模型依赖重建/预测任务、生理特征保留隐式且在下游任务（如认知解码和癫痫检测）中表现不及专用模型的问题，PHASE通过显式融入可测量的生理特征（如频带功率、相位同步等）构建分层表示，在Omni-iEEG等临床相关基准上超越了任务特异性模型。这项工作的核心创新在于将神经生理学先验与自监督学习相结合，为iEEG提供了一种可解释、可迁移的表征框架，对癫痫灶定位、脑机接口和认知神经科学研究具有重要价值。

**局限**　预训练数据规模有限（222名参与者），且仅在iEEG模态上验证；生理特征标注依赖人工或半自动流程，可能引入偏差并限制可扩展性。

### 超越站点一致性：面向脑网络泛化的重估计

[Beyond Site Agreement: Re-estimation for Brain Network Generalization](https://openreview.net/forum?id=zV3mnmHXGQ) · 周报 7.97 分 · [决定](https://openreview.net/forum?id=zV3mnmHXGQ&noteId=P3dL7yZP59)

该论文针对静息态fMRI功能连接（FC）估计中因有限且时间相关的BOLD序列导致的跨站点泛化问题，提出了一种考虑FC重估计的OOD泛化方法。它挑战了传统上仅追求跨站点不变性的做法，强调预测证据应在同一扫描内的FC重估计下保持稳定。这项工作为脑网络分析的可复现性和泛化性提供了新的方法学视角，对多中心神经影像研究具有重要参考价值。

**局限**　依赖rs-fMRI FC重估计的可靠性，且提升幅度有限（最高3.8%），跨站点泛化问题仍未根本解决。

### PhysioTRACE：面向生理基础模型的数据溯源感知压力测试

[PhysioTRACE: Provenance-Aware Stress Tests for Physiological Foundation Models](https://openreview.net/forum?id=KJQOfdoqqI) · 周报 7.96 分 · [决定](https://openreview.net/forum?id=KJQOfdoqqI&noteId=rNvGYne1xE)

该研究针对生理基础模型中的采集源偏倚（provenance shortcut）问题，提出了PhysioTRACE四轴行为审计框架，巧妙区分了探针可解码性与固定任务头的实际依赖。通过恢复、压力测试和干预等操作，它能检测模型是否利用记录条件等非生理线索进行预测，这对可穿戴和临床生理信号分析中的泛化性与公平性至关重要。方法学严谨且通用，为神经科学中日益增多的基础模型评估提供了可立即使用的诊断工具，强烈推荐给关注计算神经科学和生物医学AI的读者。

**局限**　证据主要来自受控诱导捷径与观察性设备关联数据，观察性ECG结论无法区分硬件效应与人群/采集地混杂；线性补救在CLEF-Small上全部失效也提示方法适用范围受模型与数据特性限制。

### BrainExplore：大规模发现人脑可解释视觉表征

[BrainExplore: Large-Scale Discovery of Interpretable Visual Representations in the Human Brain](https://openreview.net/forum?id=sQHRHjOQ7m) · 周报 7.96 分 · [决定](https://openreview.net/forum?id=sQHRHjOQ7m&noteId=EJsyycP7xp)

该研究提出了一个大规模自动化框架，用于发现和解释人类大脑中的视觉表征。通过结合fMRI与计算方法，它克服了传统研究小规模、手动检查的局限，能够系统地在全脑范围内探索可解释的视觉概念。这项工作为认知神经科学提供了可扩展的表征发现工具，并有望推动视觉表征研究从假设驱动转向数据驱动，对理解概念在脑中的组织方式具有重要方法学意义。

**局限**　依赖fMRI信号和自然图像数据集，解释的可靠性评分缺乏独立神经生理验证，且因果性证据不足。

### 多视角视频与3D姿态捕捉多任务帕金森病评估及脑深部电刺激治疗效果

[Multi-perspective videos and 3D poses capturing multi-task Parkinson’s disease assessments and deep brain stimulation treatment effects](https://openreview.net/forum?id=qVSLfPnTVM) · 周报 7.95 分 · [决定](https://openreview.net/forum?id=qVSLfPnTVM&noteId=HP59BQDHKs)

该研究推出TULIP-Bench，首个整合多视角视频、无标记三角化3D姿态真值、精细与粗大运动任务及临床评分的帕金森病运动数据集与基准。它突破了传统手动标注严重程度量表的瓶颈，为自动化运动特征提取和DBS疗效预测提供了高质量数据基础，有望推动PD临床评估的客观化与精准化。

**局限**　作为会议论文，数据集规模与多样性未明确，且缺乏与其它PD数据集的系统性泛化验证；DBS反应评分模型依赖非DBS患者表征学习，其临床效用需前瞻性验证。

### 注意力在运动想象脑电解码器中重要吗？诊断与修复注意力失效

[Does Attention Matter in Motor Imagery EEG Decoders? Diagnosing and Repairing Attention Failure](https://openreview.net/forum?id=VcgYbGuRnf) · 周报 7.94 分 · [决定](https://openreview.net/forum?id=VcgYbGuRnf&noteId=6kyVpESyfT)

该研究对混合运动想象EEG解码器中广泛使用的注意力机制进行了严格诊断，发现注意力权重并未真正贡献于分类性能，且通过替换为跨样本或均匀权重即可达到相当效果。这一发现挑战了注意力机制在MI-BCI中的必要性和可解释性假设，为设计更简洁、鲁棒的解码器提供了方法学依据，对脑机接口和神经工程领域具有重要警示意义。

**局限**　仅针对运动想象EEG范式，跨任务和跨模态泛化性未知；SOAMNet的架构复杂度增加可能限制其在实际BCI系统中的部署。

### 利用变分薛定谔桥推断神经动力学

[Inferring Neural Dynamics with Variational Schrödinger Bridges](https://openreview.net/forum?id=HgbFRA7qA5) · 周报 7.93 分 · [决定](https://openreview.net/forum?id=HgbFRA7qA5&noteId=4UIuNVADpI)

NeuBridge将变分薛定谔桥扩展到神经群体活动，从大规模Neuropixels记录中推断自发活动的随机潜动力学，无需重复试次或已知输入。该方法能捕捉内部生成与外部驱动状态间的连续转换，为研究无任务约束下的神经计算提供了新工具，并展示了生成模型在神经动力学推断中的潜力。

**局限**　证据主要来自特定脑区（脑干）和睡眠-觉醒状态的Neuropixels记录，缺乏跨脑区、多任务及真实外部输入时序的直接验证，且与现有潜动态方法相比的统计比较深度有限。

### 为图像到fMRI编码器训练选择哪些刺激？小图像集选择方法

[Which Stimuli to Scan? Small Image-Set Selection for Image-to-fmri Encoder Training](https://openreview.net/forum?id=57B7QuQIk6) · 周报 7.90 分 · [决定](https://openreview.net/forum?id=57B7QuQIk6&noteId=7kYJoFPAGJ)

该研究针对图像到fMRI编码器训练数据昂贵的问题，提出小图像集选择方法，以显著减少所需训练图像数量同时保持预测精度。方法结合图像特征选择与编码模型训练，为视觉神经科学研究中高效的数据采集提供了实用方案，尤其适用于参与者有限或扫描成本高的场景，有望推动大规模个体差异研究。

**局限**　依赖已有大规模fMRI数据集（如NSD）进行刺激选择，对于全新参与者或新实验范式的适用性仍需前瞻性验证；计算成本较高。

### 表征相似性分析：以功能神经元组织弥补其不完整性

[Representational Similarity Analysis: Countering Incompleteness with Functional Neuronal Organization](https://openreview.net/forum?id=B17yL0u5sl) · 周报 7.90 分 · [决定](https://openreview.net/forum?id=B17yL0u5sl&noteId=QKnz0ALm0d)

本文对表征相似性分析（RSA）等基于表征几何的比较方法提出了根本性挑战：仅凭表征几何可能无法反映神经元群体的整体计算，而可能由少数神经元主导。作者通过理论建模与仿真，揭示了当神经元功能组织不均匀时，RSA等对齐指标会产生误导性结论，并提出了结合功能神经元组织进行修正的思路。这项工作为跨脑区、跨物种和跨模型比较提供了更严谨的方法学基础，对计算神经科学和机器学习领域均有重要警示意义。

**局限**　未提出具体的编码流形构建与比较方法，且主要基于相关性证据，缺乏对编码流形因果作用的直接验证。

### BrainWideBench：大规模预训练与跨动物迁移在多区域神经记录中的基准评测

[BrainWideBench: Benchmarking large-scale pretraining and across-animal transfer in multi-region neural recordings](https://openreview.net/forum?id=n4jJegAcQz) · 周报 7.90 分 · [决定](https://openreview.net/forum?id=n4jJegAcQz&noteId=s8BACx01dH)

该研究针对大规模多脑区神经记录，构建了首个评估跨动物迁移能力的基准BrainWideBench，基于IBL脑图谱数据系统比较了预训练策略与下游任务表现。它填补了神经数据基础模型评估的空白，为开发可泛化的神经表征学习提供了标准化平台，对计算神经科学家和神经数据分析方法开发者具有重要参考价值。

**局限**　基准目前仅涵盖小鼠感觉引导决策单一行为范式，跨物种、跨任务泛化能力未知；且未提出新的预训练方法，仅对现有方法进行评估。

### 展平连接组频谱：一种针对功能连接的光谱滤波器为fMRI编码器诱导预训练目标

[Flattening the Connectome Spectrum: A Spectral Filter for FC Induces a Pretraining Target for fMRI Encoders](https://openreview.net/forum?id=AzKzbKycKI) · 周报 7.89 分 · [决定](https://openreview.net/forum?id=AzKzbKycKI&noteId=mLr81YFmwM)

该研究揭示了功能连接（FC）矩阵的谱特性在表型预测中的关键作用：传统核岭回归（KRR）因FC特征值校准偏差而性能受限，而通过谱滤波可有效校正这一偏差，并为fMRI编码器的自监督预训练提供更优目标。这不仅解释了KRR为何在个体表型预测中优于脑基础模型，还提出了一种简单高效的谱滤波方法，有望提升脑基础模型的预训练效果与跨队列泛化能力。对计算神经科学和神经影像方法学读者具有重要参考价值。

**局限**　方法主要针对功能连接矩阵的谱特性进行改进，未深入探索其他模态（如结构连接）或更复杂的脑网络动态；预训练数据虽多但编码器规模较小，泛化到临床样本仍需验证。

### 可预测性不等于溯源：重新审视基于大语言模型的下词预测神经编码

[Predictability Is Not Provenance: Rethinking Next-Word Prediction in LLM-Based Neural Encoding](https://openreview.net/forum?id=8HyrzEICxi) · 周报 7.88 分 · [决定](https://openreview.net/forum?id=8HyrzEICxi&noteId=uZBfSiec9k)

本文对LLM-based神经编码中的一个关键推断提出方法学质疑：目标对齐的滞后相关曲线中，预测性表现可能源于历史词贡献的统计依赖与信号重叠，而非真正的神经预测。作者揭示了传统编码模型在溯源上的模糊性，并提出了区分预测性与来源的思考框架。对使用LLM研究语言预测的神经科学家而言，这是一篇重要的方法学警示，提醒在解释预启动效应时需谨慎控制上下文依赖与响应重叠。

**局限**　方法主要针对词级语义编码，未直接检验更细粒度的神经预测机制；结论依赖于特定模型假设，且未提供开源工具或标准化流程，可复现性受限。

### 用于学习共享神经与行为动力学的球面识别参数化状态空间模型

[Spherical Recognition-Parameterized State Space Models for Learning Shared Neural and Behavioral Dynamics](https://openreview.net/forum?id=HVz5y26OP3) · 周报 7.88 分 · [决定](https://openreview.net/forum?id=HVz5y26OP3&noteId=CZNVkESi2k)

该研究提出sRP-SSM，一种球面识别参数化的状态空间模型，能够从神经活动与行为的多模态时间序列中联合学习共享表征和随机潜在动力学，同时分离各模态的私有变异。其创新在于将对比学习与状态空间模型结合，无需显式重构即可捕获跨模态动力学结构，为神经行为同步记录的分析提供了新的生成式框架。

**局限**　主要验证集中于单一自由活动小鼠范式与特定行为段（如站立），跨脑区、跨物种及更长时程的泛化性，以及共享/私有变异分解的可识别性仍需更广泛验证。

### 自然游戏过程中视觉-语言模型与动作模型推理和动作表征的脑对齐

[Brain alignment of reasoning and action representations from vision–language and action models during naturalistic gameplay](https://openreview.net/forum?id=Kh9cce1kjv) · 周报 7.88 分 · [决定](https://openreview.net/forum?id=Kh9cce1kjv&noteId=B0RU9jrTgR)

该研究将视觉-语言模型与动作基础模型对齐到自然游戏过程中的人脑活动，突破了以往仅用强化学习智能体或理论模型进行交互式脑对齐的局限。它揭示了不同AI基础模型在预测推理与动作规划时与大脑表征的对应关系，为理解人脑如何基于多模态信息进行交互决策提供了计算框架，并展示了基础模型作为认知计算模型的新潜力。

**局限**　仅基于单一Atari类游戏范式和有限被试的fMRI数据，脑区ROI划分与因果解释仍较粗粒度，且LAM与VLM的架构和训练数据不完全匹配，结果向真实复杂动作序列及其他物种、任务推广仍需验证。

### 神经状态预测：阻断EEG基础模型中的捷径学习

[Neural State Prediction: Obstructing Shortcut Learning in EEG Foundation Models](https://openreview.net/forum?id=XFjtmKHspO) · 周报 7.87 分 · [决定](https://openreview.net/forum?id=XFjtmKHspO&noteId=McuvYdf8xB)

该研究针对EEG基础模型掩码预测中的捷径学习问题，提出神经状态预测框架，通过约束预测目标和上下文，迫使模型整合分布式神经信息而非依赖局部线索。这为EEG表征学习提供了更可靠的自监督范式，有望提升跨数据集、跨任务的泛化能力，对脑机接口和临床神经生理学应用具有重要价值。

**局限**　主要在TUEG单一预训练语料上验证，跨数据集、跨物种及跨模态的泛化性尚未充分探索；计算成本较高，且对临床实时部署的可行性未评估。

### 思维世界模型：运动脑电表征与动作条件世界动态的联合学习

[Mind World Models: Joint Learning of Motor EEG Representations and Action-Conditioned World Dynamics](https://openreview.net/forum?id=3i4lkzke7g) · 周报 7.86 分 · [决定](https://openreview.net/forum?id=3i4lkzke7g&noteId=Vp72CFe2tt)

该研究提出“心智世界模型”（MWM），创新性地将运动脑电视为世界模型的潜在动作，从可扩展的自然场景EEG与第一人称视频中联合学习运动表征与动作条件世界动力学，无需动作标注或线索试次。这为无创脑机接口提供了更接近真实使用的解码框架，并展示了自监督世界模型在神经信号建模中的潜力，对计算神经科学与BCI方法学具有重要推动意义。

**局限**　闭环正确性依赖“EEG至当前帧”与未来帧表征之间的对齐假设，跨被试世界模型误差改善从23.2%降至11.0%仍显有限；评测以任务平均指标为主，缺乏EEG非侵入信号噪声、伪迹、长期泛化和真实BCI在线闭环的系统验证。

### 通过侧向回路在预测编码中实现自然梯度学习

[Natural Gradient Learning in Predictive Coding through Lateral Circuits](https://openreview.net/forum?id=BEwseckHht) · 周报 7.86 分 · [决定](https://openreview.net/forum?id=BEwseckHht&noteId=Wmn8lQuRPs)

该研究提出Natural PC，通过侧向回路在预测编码框架中实现精确且高效的自然梯度学习，显著提升了推理阶段的利用效率。它解决了预测编码长期存在的计算成本过高问题，为局部学习算法替代反向传播提供了新思路，对理解大脑高效学习机制及设计类脑算法具有重要价值。

**局限**　仅在图像重建任务上验证，尚未涉及分类、强化学习等更广泛的机器学习任务；与神经科学实验数据的直接联系较弱，生物可解释性仍有待检验。

### 面向线性注意力的海马体：为循环状态遗忘的内容提供精确记忆

[A Hippocampus for Linear Attention: An Exact Memory for What the Recurrent State Forgets](https://openreview.net/forum?id=pUmxcBYyHZ) · 周报 7.86 分 · [决定](https://openreview.net/forum?id=pUmxcBYyHZ&noteId=xV6aF5TAeG)

该研究从互补学习系统理论出发，为线性注意力与状态空间模型设计了一个精确的“海马体”记忆模块，以弥补循环状态对远程事实的遗忘。工作将神经科学中的记忆巩固与提取原理转化为可计算的架构，在语言建模任务上验证了其有效性。对神经科学读者而言，这不仅为海马-新皮层交互提供了新的计算解释，也为理解生物记忆的压缩与精确召回权衡提供了可检验的模型框架。

**局限**　实验规模限于1B参数和50B token，未与更大规模模型或更多检索任务对比；神经科学理论验证仅停留在概念类比层面，缺乏与生物数据的直接对照。

### 脑基础模型的连接组解释器：从直接到有向连接

[A Connectome Interpreter for Brain Foundation Model: From Direct to Directed Connectivity](https://openreview.net/forum?id=wcPaLT8GKW) · 周报 7.86 分 · [决定](https://openreview.net/forum?id=wcPaLT8GKW&noteId=OT0OQSkl2w)

该研究针对脑基础模型（BFM）的“黑箱”问题，提出了一个数据驱动的连接组解释器。通过在大规模人类 lifespan fMRI 数据上训练带有无偏可学习嵌入 token 的典型 BFM，作者揭示了全脑时空自注意力机制与生物连接组之间的对应关系，并发现自注意力能自然涌现出从直接到有向连接的表征。这项工作不仅为理解 BFM 的内部表示提供了可解释性工具，也为连接组学与深度学习理论的融合开辟了新途径，对计算神经科学家和脑成像研究者具有重要参考价值。

**局限**　依赖大规模fMRI数据集和计算资源，可解释性仍基于相关性而非因果机制，且跨物种泛化性需进一步验证。

### EEG并不能拼出你所读的内容：面向开放词汇EEG-to-Text的语义邻域合成

[EEG Does Not Spell What You Read: Semantic Neighbourhood Synthesis for Open-Vocabulary EEG-to-Text](https://openreview.net/forum?id=b72UtULvGP) · 周报 7.85 分 · [决定](https://openreview.net/forum?id=b72UtULvGP&noteId=WEBehj7dGt)

本文对开放词汇EEG-to-文本解码提出了关键反思：逐字复现的评估目标与阅读EEG的信号特性不匹配，n-gram指标可能掩盖模型未超越无信息基线的真相。作者将任务重构为语义重建，并提出语义邻域合成（SNS）方法，将EEG映射到CLIP文本嵌入空间进行检索。这项工作为脑机接口和语言解码提供了更合理的评估框架与建模思路，对计算神经科学和临床转化具有重要参考价值。

**局限**　被试特异性强、跨读者迁移需校准，且逐字重建能力仍有限，尚未证明能推广至更自然或跨语言的阅读场景。

### 中心化核距离：比较神经表征的无维误差界

[Centered Kernel Distance: Dimension-Free Error Bounds for Comparing Neural Representations](https://openreview.net/forum?id=S7QxxP5hFE) · 周报 7.85 分 · [决定](https://openreview.net/forum?id=S7QxxP5hFE&noteId=ijxC4xPU77)

该论文针对神经表征比较中广泛使用的CKA和RSA，提出了其度量对应物——中心化核距离（CKD），并首次给出了同时考虑神经元数量（N）和实验条件数（M）的有限样本误差界。CKD具有无偏估计量，而CKA等常用相似性度量则不存在无偏估计。这项工作为神经科学中表征相似性分析提供了更严格的统计基础，尤其适用于小样本、高维神经群体数据的可靠比较，对计算神经科学和系统神经科学的方法学发展具有重要价值。

**局限**　理论假设（如核函数有界、样本独立性）在真实神经数据中可能不完全满足；实证验证仍限于特定网络架构和视觉皮层数据集，跨脑区与跨任务泛化性有待检验；对非计算背景读者的可读性一般。

### 比较神经网络表征与贝叶斯先验预测分布

[Comparing Neural Network Representations with Bayesian Prior Predictive Distributions](https://openreview.net/forum?id=A5KRtiuXOO) · 周报 7.84 分 · [决定](https://openreview.net/forum?id=A5KRtiuXOO&noteId=1NcXxbgnFH)

该论文提出BayesCompare，一种基于贝叶斯先验预测分布比较神经网络内部表征的新方法。不同于传统的表征相似性度量（如CKA、RSA），该方法通过线性读出的概率分布差异来评估表征相似性，并引入贝叶斯视角处理不确定性。在6种主流架构上的广泛实验表明，该方法能更敏感地捕捉表征差异，为神经科学中比较生物与人工神经网络提供了更稳健的工具，对理解大脑计算机制具有重要方法学意义。

**局限**　评估主要局限于ImageNet训练的视觉模型，未涉及神经科学实验数据，且与现有方法的理论联系和差异仍需深入分析。

### 反向传播与大脑图像响应层级的不对齐

[Backpropagation Misaligns with the Hierarchy of Brain Responses to Images](https://openreview.net/forum?id=zW1rC1dm94) · 周报 7.84 分 · [决定](https://openreview.net/forum?id=zW1rC1dm94&noteId=ogczqLMwcS)

该研究首次系统检验了反向传播梯度与人类大脑视觉响应层级之间的对应关系，利用fMRI和MEG记录自然图像诱发的大脑活动，发现前向激活与皮层层级对齐良好，而反向梯度则出现错位。这一结果对“大脑是否实现反向传播”的争论提供了关键证据，提示反向传播可能并非大脑视觉学习的主导机制，并强调了前向与反向信号在神经编码中的分离。研究为计算神经科学和类脑学习算法提供了重要的理论约束。

**局限**　研究仅基于相关性的编码分析，无法直接因果推断学习机制；且未考虑其他生物合理学习算法（如局部学习规则）的对比。

### ReLIF：利用脉冲神经网络中的有限时间状态合并实现时间并行性

[ReLIF: Exploiting Temporal Parallelism through Finite-Time Coalescence in Spiking Neural Networks](https://openreview.net/forum?id=avqoWQM7j2) · 周报 7.83 分 · [决定](https://openreview.net/forum?id=avqoWQM7j2&noteId=63zILsKhMY)

该研究针对脉冲神经网络（SNN）因递归状态导致的时序串行瓶颈，提出ReLIF模型与Coalescent Chunking算法，通过有限时间状态合并实现时间并行化。这一创新不仅显著提升SNN仿真效率，为大规模脑模拟提供新工具，也深化了对神经元状态动态与计算并行性的理论理解，对计算神经科学和神经形态工程具有重要参考价值。

**局限**　主要针对LIF类神经元模型，对更复杂神经元动力学（如自适应阈值、多室模型）的适用性未验证；加速比依赖于输入序列的负值程度，实际工作负载下可能波动。

### 预训练领域跨物种塑造听觉神经预测性

[Pretraining Domain Shapes Auditory Neural Predictivity Differently Across Species](https://openreview.net/forum?id=P9qGwc6an8) · 周报 7.83 分 · [决定](https://openreview.net/forum?id=P9qGwc6an8&noteId=s6cBhNYiQu)

该研究通过系统比较自监督与监督模型在不同训练域（人类语音 vs. 动物叫声）下对动物和人类听觉神经反应的预测能力，揭示了预训练域对神经预测性的物种特异性影响。动物任务中模型编码精度趋同，而人类条件下则出现领域分离，表明人类听觉表征可能依赖物种特异的语音统计结构。这一发现挑战了深度学习模型跨物种泛化的简单假设，为理解听觉皮层的物种差异和构建更生物合理的计算模型提供了关键约束。

**局限**　仅以语音为案例，且动物神经数据覆盖物种和任务有限，结论的普适性需更多感觉域和物种验证。

### CANDLE：用于无创脑源成像的皮层零空间分解

[CANDLE: Cortical Null-Space Decomposition for Noninvasive Brain Source Imaging](https://openreview.net/forum?id=GQawqCzvfq) · 周报 7.81 分 · [决定](https://openreview.net/forum?id=GQawqCzvfq&noteId=k9ZVNWubmR)

CANDLE针对非侵入式脑电源成像的欠定性与跨个体泛化难题，提出基于皮层零空间分解的学习框架，将源空间先验与个体皮层几何解耦。该方法在保持数据驱动优势的同时，显著提升了跨被试源定位的稳健性，为EEG源成像在认知与临床研究中的可靠应用提供了新思路。

**局限**　完全依赖仿真数据训练，仿真与真实EEG之间的域差距可能限制实际性能；实证任务样本量未明确，且缺乏与金标准（如颅内记录）的全面定量比较。

### 脉冲何时重要？超越发放率的时序编码

[When Do Spikes Matter? Timing Beyond Rates](https://openreview.net/forum?id=szwn5MfjXy) · 周报 7.80 分 · [决定](https://openreview.net/forum?id=szwn5MfjXy&noteId=EZIXyU0wWx)

该研究深入探讨了脉冲神经网络中发放率与时间编码的边界问题，通过宽LIF网络的高斯权重假设，推导出脉冲序列的核函数，为理解脉冲神经网络何时能简化为率模型、何时必须保留时间信息提供了理论框架。这项工作不仅对计算神经科学中编码理论有重要贡献，也为类脑计算和脉冲神经网络的设计提供了严谨的数学基础，有望指导未来神经形态计算和脑机接口中的信息解码策略。

**局限**　理论分析局限于宽LIF网络与高斯权重，未涉及训练动态或生物真实约束；反例为构造性，缺乏大规模任务验证。

### MOST-OPSD：基于双层语音先验蒸馏的高性能语言脑机接口

[MOST-OPSD: Dual-Level Speech-Prior Distillation for High-Performance Language BCIs](https://openreview.net/forum?id=8OuDiCC4lw) · 周报 7.79 分 · [决定](https://openreview.net/forum?id=8OuDiCC4lw&noteId=eoRAHHSNyk)

该研究提出MOST-OPSD框架，通过双层次语音先验蒸馏，利用混合语音教师模型提供连续语音动态和音素间渐变相似性的显式引导，克服了离散音素标签的局限性。在神经记录有限的条件下，显著提升了语言脑机接口的解码性能和泛化能力，为恢复沟通功能提供了更可靠的转化路径。方法学创新与临床转化价值并重，值得神经工程与临床神经科学读者关注。

**局限**　核心创新仍属对现有蒸馏范式的组合与改进，而非全新解码范式；实验主要依赖两个特定基准，跨被试、跨语言及长期稳定性验证不足；与语言模型结合后的端到端可解释性有限。

### 认知专家语言模型与相应脑系统更对齐

[Cognitive Expert Language Models Better Align with the Corresponding Brain Systems](https://openreview.net/forum?id=MpWfEs4E4v) · 周报 7.79 分 · [决定](https://openreview.net/forum?id=MpWfEs4E4v&noteId=xicVVda51m)

该研究挑战了“一个模型通吃所有脑区”的惯例，通过提示和微调构建面向特定认知域的专家语言模型，并检验其与对应脑系统的对齐程度。结果揭示功能特化的脑区需要功能特化的模型才能更好预测，为理解脑区功能分工和构建更生物合理的语言模型提供了新视角，对认知神经科学和计算建模均有重要启示。

**局限**　本质为预测性关联研究，fMRI区域定义与认知域映射较粗糙，未提供因果机制；专家模型均为同一LLM的变体，领域特异性可能部分来自训练数据的表层差异。

### EvoBrain：跨异构BCI任务的EEG基础模型持续学习

[EvoBrain: Continual Learning of EEG Foundation Models Across Heterogeneous BCI Tasks](https://openreview.net/forum?id=n6UYUuQcyI) · 周报 7.78 分 · [决定](https://openreview.net/forum?id=n6UYUuQcyI&noteId=QfXK16XhR8)

该研究提出EvoBrain框架，通过持续学习策略实现EEG基础模型在异构BCI任务间的知识迁移，克服了传统任务隔离微调的局限。其核心创新在于动态适应不同任务分布，显著提升模型可扩展性与泛化能力，为通用脑解码提供了新范式。对神经科学读者而言，这不仅推动了BCI解码方法学，也为理解跨任务脑状态表征提供了计算视角。

**局限**　实验主要基于离线数据集，缺乏在线闭环BCI场景的验证；任务异质性虽覆盖六类但神经生理多样性有限，且未深入探讨模型在临床或真实部署中的计算开销与延迟约束。

### 通过几何建模与掩码的潜空间预测学习用于EEG基础模型

[Latent-Space Predictive Learning for EEG Foundation Models via Geometric Modeling and Masking](https://openreview.net/forum?id=NehFZdk5Jv) · 周报 7.77 分 · [决定](https://openreview.net/forum?id=NehFZdk5Jv&noteId=SKTgU0tIsr)

该论文针对EEG基础模型在冻结表征下迁移性能不足的问题，提出潜空间预测学习框架，通过几何建模整合电极空间关系并设计掩码策略，有效学习可迁移的上下文表征。其方法在多个下游任务上提升了冻结表征的泛化能力，为脑电解码与脑机接口提供了更高效的自监督预训练范式，对神经工程与计算神经科学具有重要参考价值。

**局限**　模型架构与训练策略的组合创新居多，缺乏与最新EEG基础模型（如LaBraM、EEGPT）在同等预训练规模下的严格对比；且未深入探讨所学表征的神经生理可解释性。

### 面向语音脑机接口的通用通信度量标准

[A Common Measure of Communication for Speech Brain-Computer Interfaces](https://openreview.net/forum?id=ttj5xR0Agb) · 周报 7.77 分 · [决定](https://openreview.net/forum?id=ttj5xR0Agb&noteId=tTRwqpUBtJ)

该文针对语音脑机接口领域缺乏统一评估标准的痛点，提出一个基于信息论与语言模型的可量化通信度量框架，并系统论证了目标词分布应如何界定。这一工作为比较不同数据集、记录方式和词汇表下的解码性能提供了共同基准，有望推动语音BCI从碎片化报告走向可复现、可比较的工程化评估，对临床转化与自然交互应用具有重要方法学意义。

**局限**　OVMI依赖于用户预期词汇的参考分布选择，该分布的主观性和领域依赖性可能影响跨研究比较的绝对公平性；实验主要基于离线数据集分析，缺乏在线闭环BCI验证。

### 将神经群体几何蒸馏到Transformer和GRU中以实现运动控制

[Distilling Neural Population Geometry into Transformers and GRUs for Motor Control](https://openreview.net/forum?id=XrSLdoaBAk) · 周报 7.76 分 · [决定](https://openreview.net/forum?id=XrSLdoaBAk&noteId=k9JsIv0f9j)

本文提出Neuro-Dist方法，将猕猴运动皮层的神经群体几何结构蒸馏到人工控制器（GRU和Transformer）中，使控制器在部署时无需神经数据即可实现高精度运动控制。该方法在模拟臂控制任务中优于包括运动蒸馏在内的五种基线，展示了神经群体结构作为归纳偏置的价值。这项工作为理解皮层群体编码的计算优势提供了新视角，并为脑机接口和神经假肢的控制器设计开辟了神经数据驱动的新途径。

**局限**　仅在模拟臂控制和有限数据集上验证，尚未在真实物理系统或更复杂任务中测试；与行为蒸馏相比优势幅度有限，且依赖侵入式神经数据。

### 基于纵向皮层数据的分数衍生谱耦合用于阿尔茨海默病分类

[Alzheimer's Disease Classification via Score-Derived Spectral Coupling from Longitudinal Cortical Data](https://openreview.net/forum?id=ia58NSYkwT) · 周报 7.75 分 · [决定](https://openreview.net/forum?id=ia58NSYkwT&noteId=W6gAYb0is8)

本文提出一种基于球面得分扩散模型的纵向皮层数据分类框架，通过球面谐波表示区间归一化的皮层变化，并学习类条件耦合表示，有效处理了纵向神经影像稀疏、不规则采样的难题。该方法在阿尔茨海默病分类中展现出潜力，为疾病进展的个体化监测提供了新的计算工具，对神经影像方法学和临床转化研究具有参考价值。

**局限**　方法依赖于配对纵向数据，对稀疏且不规则采样的数据可能敏感；可解释性仍有限，且未与金标准生物标志物进行充分关联分析。

### 利用非线性干预状态空间模型识别神经动力学

[Identifying Neural Dynamics Using Nonlinear Interventional State Space Models](https://openreview.net/forum?id=tVPpEk8Sfp) · 周报 7.75 分 · [决定](https://openreview.net/forum?id=tVPpEk8Sfp&noteId=4onJ6tU4cH)

该研究将干预状态空间模型（iSSM）的可识别性理论从线性推广到非线性动力学与更一般的观测模型，为从神经扰动数据中可靠恢复低维潜在动力学提供了理论保证。由于光遗传学等干预实验日益普及，这一进展使计算模型能更准确地对应真实神经回路机制，对系统神经科学的数据建模具有直接方法学价值。

**局限**　实证验证仍限于少数数据集和刺激范式，且对噪声和模型误设的鲁棒性缺乏系统评估。

### FMD-IMHF：面向不完整多模态数据的神经退行性疾病诊断的基础模型蒸馏与超图融合

[FMD-IMHF: Foundation Model Distillation and Hypergraph Fusion for Neurodegenerative Disease Diagnosis with Incomplete Multimodal Data](https://openreview.net/forum?id=xluHvDanmo) · 周报 7.75 分 · [决定](https://openreview.net/forum?id=xluHvDanmo&noteId=li8yDmophk)

该研究针对神经退行性疾病诊断中多模态数据不完整和标注样本少的临床痛点，提出FMD-IMHF框架，通过基础模型蒸馏与超图融合，在缺失模态下实现sMRI、PET和临床数据的有效整合。其创新在于利用预训练医学基础模型的知识蒸馏降低计算成本，并借助超图建模高阶模态交互，为AD/PD的早期精准诊断提供了可扩展的转化工具，对临床神经科学和多模态机器学习具有重要参考价值。

**局限**　创新主要是在现有技术（知识蒸馏、超图学习、不完整多模态学习）上的集成与改进，尚未提出颠覆性范式；机制解释性较弱，且对临床工作流的前瞻性验证不足。

### 当好脑预测器成为差脑控制器：预测-控制分离的回归理论

[When Good Brain Predictors Make Bad Brain Controllers: A Regression Theory of Prediction–Control Dissociation](https://openreview.net/forum?id=yYLwwxqwDv) · 周报 7.75 分 · [决定](https://openreview.net/forum?id=yYLwwxqwDv&noteId=heo5ma7R1i)

该研究针对深度神经网络在视觉皮层编码与控制任务中的预测-控制分离现象，提出了一个几何与分析框架。作者在线性教师-学生模型中揭示，控制性能的差异并非源于预测精度，而是由输入梯度结构决定，且控制过程会创造自生成分布。这一理论为理解神经编码模型与神经调控之间的鸿沟提供了新视角，对设计更有效的脑机接口和神经刺激策略具有重要启示。

**局限**　核心理论证明基于线性师生模型及固定线性特征映射，虽然初步在非线性网络和活体实验中得到验证，但普适性仍受限于模型假设和实验规模，对任意深度网络和复杂任务的可推广性需进一步检验。

### 仅从奖励中学习肌肉协同基

[Learning a Synergy Basis from Reward Alone](https://openreview.net/forum?id=AU3xgZmeHw) · 周报 7.72 分 · [决定](https://openreview.net/forum?id=AU3xgZmeHw&noteId=OufZC3C4AC)

该研究提出Plexus方法，首次实现仅从奖励信号中联合学习肌肉协同基与潜在策略，解决了肌肉骨骼系统高维冗余带来的强化学习难题。其核心创新在于将动作约束为非负协同组合，并使基向量随策略优化端到端更新，无需预先发现或生理先验。这不仅为运动控制的冗余问题提供了新的计算框架，也为理解神经系统如何通过低维协同简化控制提供了可检验的假设，对计算神经科学与运动康复工程均有启示。

**局限**　证据仅限MyoSuite六项运动控制任务，缺乏神经生理数据或真实肌电验证；对神经科学机制的直接启示有限，且与已有协同RL基线的比较未充分展开。

### 拓扑软匹配距离（TSMD）：比较神经调谐空间组织的框架

[Topographic Soft Matching Distance (TSMD): A Framework for Comparing the Spatial Organization of Neural Tuning](https://openreview.net/forum?id=CqEHkct4Dm) · 周报 7.72 分 · [决定](https://openreview.net/forum?id=CqEHkct4Dm&noteId=OugrAd8G29)

该文提出拓扑软匹配距离（TSMD），一种比较神经调谐空间组织跨个体一致性的无监督框架。它绕过了预设调谐变量的限制，可直接处理复杂自然刺激下的高维响应，通过软匹配与最优传输思想量化皮层功能拓扑的相似性。TSMD为系统神经科学提供了可扩展的跨个体比较工具，有望推动对皮层功能组织保守性与变异性的定量理解。

**局限**　方法依赖神经元匹配的准确性，对噪声和记录稀疏性敏感；生物学结论多为相关性，缺乏因果机制解析。

### 可视化不可见之物：生成式视觉锚定赋能多模态大模型的通用脑电理解

[Visualizing the Invisible: Generative Visual Grounding Empowers Universal EEG Understanding in MLLMs](https://openreview.net/forum?id=7Hlf4ThBes) · 周报 7.70 分 · [决定](https://openreview.net/forum?id=7Hlf4ThBes&noteId=Xig07uAm4G)

该研究提出生成式视觉对齐（GVG）框架，利用多模态大模型的生成能力，将EEG信号与视觉内容对齐，克服了视觉诱发EEG数据稀缺的瓶颈。通过生成式视觉监督，GVG为EEG理解提供了细粒度、类别内变化的显式指导，显著提升了跨任务、跨数据集的泛化性能。这项工作为脑信号解码与脑机接口提供了新的方法论，并展示了生成模型在神经科学中的潜力。

**局限**　依赖 EEG-to-Image 生成模型的质量，且代理图像可能引入生成伪影；仅在有限数据集上验证，跨数据集和临床场景的泛化性有待检验。

### 自适应循环神经网络中振荡相位编码的涌现及其在灵活工作记忆中的作用

[Oscillatory Phase Coding Emerges in Adaptive RNNs for Flexible Working Memory](https://openreview.net/forum?id=eLLVmc3fat) · 周报 7.70 分 · [决定](https://openreview.net/forum?id=eLLVmc3fat&noteId=t1CV0NoPog)

该研究通过训练适应性递归神经网络（RNN）执行可变延迟的序列工作记忆任务，发现振荡相位编码（OPC）自发涌现：振荡幅度编码项目身份，相位编码序列顺序。消融实验进一步揭示了OPC的计算必要性。这项工作为长期观察到的神经振荡相位编码现象提供了机制性解释，将计算模型与认知功能（工作记忆）紧密联系，并展示了适应性动力学在形成结构化神经表征中的关键作用，对理解大脑时序信息处理具有重要理论意义。

**局限**　证据完全基于计算模型和模拟，缺乏与生物神经数据的直接对比验证；任务范式较为简化，向更复杂认知功能的推广需进一步研究。

### 交叉注意力编码模型揭示人类高级视觉皮层的动态时空路由

[Cross-attention encoding models reveal dynamic spatiotemporal routing across human higher visual cortex](https://openreview.net/forum?id=vI9sDMoXj0) · 周报 7.69 分 · [决定](https://openreview.net/forum?id=vI9sDMoXj0&noteId=fwVQwQ3jCi)

该研究提出基于交叉注意力机制的fMRI编码模型，突破了传统线性映射的局限，能够捕捉自然视频中复杂的时空动态，显著提升了对人类高级视觉皮层单个体素反应的预测精度。这项工作不仅为理解大脑如何解析动态自然输入提供了新的计算框架，也展示了深度学习与神经影像结合在揭示动态神经表征方面的潜力，对计算神经科学和脑机接口研究具有重要启示。

**局限**　仅基于短视频片段的fMRI数据，时空分辨率有限；模型依赖预训练视频特征，因果性解释不足。

### 基于平均场流的一步式无潜空间脑电生成

[One-Step Latent-free EEG Generation with Mean-Field Flow](https://openreview.net/forum?id=vGevyOeTXG) · 周报 7.68 分 · [决定](https://openreview.net/forum?id=vGevyOeTXG&noteId=8qxJEdT4Cb)

该研究提出Mean-Field Flow，一种无潜变量、单步采样的EEG生成模型，直接生成波形以避免潜变量压缩导致的信息丢失，并利用均值场先验显式建模跨电极相关性。这为缓解EEG数据稀缺、增强跨被试与跨条件泛化提供了高效生成方案，对脑机接口、临床EEG分析等数据受限场景具有重要应用价值。

**局限**　主要依赖现有EEG基准的定量指标，缺少对真实神经生理机制（如振荡相位耦合、癫痫样瞬变）的机制性验证；下游BCI增益2.80个百分点来自合成数据增强，其跨中心、跨范式泛化及与先进EEG生成模型的严格消融对比仍不充分。

### 消除时间捷径可改进非侵入式脑到文本解码

[Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text](https://openreview.net/forum?id=Gz6H1YZtjC) · 周报 7.64 分 · [决定](https://openreview.net/forum?id=Gz6H1YZtjC&noteId=W3pfmPbcHd)

该研究尖锐指出，近期非侵入式脑到文本解码的显著进展可能主要源于时间信息泄漏：固定长度滑动窗口的分割方式隐式编码了词间间隔与词长，使模型无需脑数据即可复现大部分性能。这一发现对脑机接口与神经解码领域具有警示意义，强调必须严格区分真实神经信号与实验设计带来的捷径，并呼吁采用更严谨的评估框架。

**局限**　目前主要针对单一基准和特定解码架构，修复策略在更广泛数据集、跨被试泛化及临床植入式场景中的普适性仍需验证。

### 一次组织，高效适配：面向小样本运动想象脑电适配的目标条件超图检索

[Organize Once, Adapt Efficiently: Target-Conditioned Hypergraph Retrieval for Few-Shot Motor Imagery EEG Adaptation](https://openreview.net/forum?id=f1oZ3j4ojP) · 周报 7.62 分 · [决定](https://openreview.net/forum?id=f1oZ3j4ojP&noteId=z1lNqgD2Ze)

该研究针对运动想象脑机接口在新用户少样本校准下的解码难题，提出目标条件超图检索方法，将源试次迁移效用建模为目标依赖的结构量而非逐点属性。方法创新性地利用试次间高阶关系，在预算约束下实现源试次检索，为跨被试EEG迁移提供了新思路，有望提升BCI实际部署的鲁棒性与效率。

**局限**　评测限于运动想象脑电及少量公开数据集，未系统评估跨范式、跨模态泛化、源池扩展时的可扩展性，以及与深度端到端微调方法的公平比较。

### 从静态描述到状态动力学：面向脑电迁移的多尺度预训练

[From Static Descriptions to State Dynamics: Multi-Scale Pretraining for EEG Transfer](https://openreview.net/forum?id=GHdqwWT2Rp) · 周报 7.62 分 · [决定](https://openreview.net/forum?id=GHdqwWT2Rp&noteId=MtLGZNaBMF)

该研究提出了一种多尺度预训练框架，用于EEG信号的迁移学习。传统方法依赖任务特定监督或简单的掩码重建，而该框架通过显式耦合亚秒级事件与持续节律，实现了对EEG状态动态的更全面建模。这不仅提升了跨任务、跨数据集的泛化能力，也为EEG基础模型的设计提供了新思路，对临床和认知神经科学中EEG数据的有效利用具有重要方法学意义。

**局限**　模型参数量较小（5M编码器），预训练数据量相对有限（2115小时），且主要依赖OmniEEG-Bench基准，跨数据集泛化仅展示了睡眠分期任务，在更广泛的临床或认知任务上的有效性仍需验证。

### 神经运动层级网络：用于可泛化前臂表面肌电解码的生理归纳偏置

[Neuromotor Hierarchy Network: Physiological Inductive Biases for Generalizable Forearm sEMG Decoding](https://openreview.net/forum?id=ORoshkNHjF) · 周报 7.62 分 · [决定](https://openreview.net/forum?id=ORoshkNHjF&noteId=R2v2eRbEl6)

该研究提出神经运动层级网络（NHN），通过学习紧凑的神经运动潜表征，将记录变异性与协调运动活动显式分离，从而提升前臂sEMG跨用户、跨会话的运动解码泛化能力。其核心创新在于引入生理归纳偏置，使模型动力学与多尺度神经肌肉控制层级对齐，为 wearable 神经接口的群体规模应用提供了可解释且可迁移的建模范式。对运动控制、肌电接口及计算神经科学读者均有参考价值。

**局限**　生理机制的理论分析较为简化，且实验仅基于两个公开数据集，缺乏对神经肌肉疾病人群或更广泛任务（如假肢控制）的验证。

### LENS：连接音素、词与句子监督的脑到文本解码

[LENS: Linking Phoneme, Word, and Sentence Supervision for Brain-to-Text Decoding](https://openreview.net/forum?id=aBDrWF4tpW) · 周报 7.61 分 · [决定](https://openreview.net/forum?id=aBDrWF4tpW&noteId=9rOSCDxFW0)

LENS通过将音素、词和句子级语言监督统一连接到神经表征，解决了传统CTC仅做音素级对齐、难以直接监督词句级特征的瓶颈。其无需词级时间标注即可将预训练语言表示与神经特征对齐，为脑到文本解码提供了可迁移的层次化监督框架。对BCI与语言神经科学研究而言，这一方法有望提升解码准确性与表征可解释性，并推动语音意图解码从音素拼装走向语言层级建模。

**局限**　仅在Brain-to-Text基准上验证，泛化到其他模态（如ECoG、fMRI）及跨被试/跨语言场景尚未评估；方法依赖预训练语言模型的质量，且计算复杂度较高。

### SAIL：用于人类视觉与多模态大语言模型可解释对齐的稀疏自编码器

[SAIL: Sparse Autoencoders for Interpretable Alignment of Human Vision and Multimodal Large Language Models](https://openreview.net/forum?id=QrdC1Pq5Q1) · 周报 7.61 分 · [决定](https://openreview.net/forum?id=QrdC1Pq5Q1&noteId=W6N9waG1cn)

该研究提出SAIL框架，利用稀疏自编码器（SAE）解析多模态大语言模型（MLLM）的内部表征，并将其与人类fMRI视觉表征进行稀疏语义对应，从而克服了传统表征相似性分析（RSA）难以揭示对应内容语义的局限。这不仅为理解人脑高级视觉皮层与AI模型之间的信息处理共性提供了可解释的工具，也为计算神经科学中模型-脑对齐研究开辟了新的方法学路径。

**局限**　对齐分析本质上是相关性而非因果性，且依赖NSD数据集和特定MLLM架构，跨模型和跨数据集的泛化性以及语义单元与神经机制的直接对应关系仍需进一步验证。

### 内在时间尺度放置塑造循环网络中的时间计算与学习

[Intrinsic timescale placement shapes temporal computation and learning in recurrent networks](https://openreview.net/forum?id=pfzlSEhvqC) · 周报 7.60 分 · [决定](https://openreview.net/forum?id=pfzlSEhvqC&noteId=xGRrV3yANu)

该研究通过固定循环网络图结构、权重和内在时间尺度集合，仅改变其在节点上的分配，系统揭示了内在时间尺度的空间放置如何塑造有效时间计算库和学习能力。这一发现挑战了“异质性本身即有益”的简化观点，表明循环动力学可压缩或重塑时间异质性的计算优势，为理解皮层区域时间尺度层级如何支持时序计算提供了机制性框架，对计算神经科学和网络动力学研究具有重要理论意义。

**局限**　实证部分仅为相关性且依赖MEG源定位的准确性；计算任务较为简化，向更复杂认知功能和生物物理细节的泛化仍需验证。

### SPAN：面向连续生物信号事件解码的集合预测适应方法

[SPAN: Set-Prediction Adaptation for Continuous Biosignal Event Decoding](https://openreview.net/forum?id=WIgQUeXY6v) · 周报 7.60 分 · [决定](https://openreview.net/forum?id=WIgQUeXY6v&noteId=rDuKEMPJ8i)

该研究指出预训练生物信号基础模型的适配接口（逐窗分类 vs 事件级预测）是决定事件解码质量的关键因素，并提出了SPAN框架，将异构生物信号token映射为时间事件集合，直接输出类别、起止时间。在癫痫监测、睡眠分析、运动想象等任务上，SPAN显著优于传统的阈值-平滑-合并流水线。这项工作为神经电生理信号的连续事件解码提供了新的适配范式，对脑机接口和临床监测具有重要方法学意义。

**局限**　在密集重叠的伪迹标注上边界定位和碎片化问题仍未解决，且方法主要针对EEG，跨模态泛化性有待验证。

### 在循环神经网络中学习并动态部署用于序列工作记忆的序数图式

[Learning and Dynamically Deploying Ordinal Schemas for Sequence Working Memory in RNNs](https://openreview.net/forum?id=6v4Si7sR7o) · 周报 7.58 分 · [决定](https://openreview.net/forum?id=6v4Si7sR7o&noteId=qBlkOSF1eo)

该研究构建循环神经网络模型，重现了猕猴前额叶皮层序列工作记忆中的因子化几何结构——不同序数秩的表征占据近似正交的低维子空间。更重要的是，它揭示了这种几何如何动态部署以支持编码、维持和提取的完整计算过程，为理解工作记忆的神经编码机制提供了可检验的计算框架，并 bridging 了实验观察与理论模型之间的鸿沟。

**局限**　纯计算建模与模拟扰动，缺乏与生物神经数据的直接定量拟合或电生理验证；序列长度和任务多样性有限，仅限RNN架构。

### CANDI：面向神经影像数据的连续摊销隐式神经表示

[CANDI: Continuous Amortized Implicit Neural Representations for Neuroimaging Data](https://openreview.net/forum?id=ZgM6N1hmsW) · 周报 7.56 分 · [决定](https://openreview.net/forum?id=ZgM6N1hmsW&noteId=wNSAg70Dd6)

CANDI提出了一种基于隐式神经表征的连续摊销框架，将神经活动建模为连续时空场，克服了传统离散采样（如体素网格、固定电极）的局限性。其核心创新在于通过摊销推理实现跨被试的快速解码，无需测试时优化，显著提升了神经影像分析的泛化性与效率。该方法为fMRI、EEG/MEG等多模态数据提供了统一的连续场表示，有望推动脑活动解码从离散几何向连续场范式的转变。

**局限**　实验主要基于特定数据集（4D fMRI和EEG），跨模态泛化能力及在更多神经影像模态（如MEG、PET）上的有效性尚未充分验证。

### 超越准确率：EEG基础模型的鲁棒性、可解释性与表达力

[Beyond Accuracy: Robustness, Interpretability and Expressiveness of EEG Foundation Models](https://openreview.net/forum?id=HGxmIPIXBk) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=HGxmIPIXBk&noteId=8a63ltCf92)

该研究系统评估了六种EEG基础模型在噪声、通道缺失等扰动下的鲁棒性、可解释性与表达力，揭示了现有模型在非理想条件下的性能边界。其多维度分析框架为EEG基础模型的开发与选型提供了关键基准，对推动稳健、可信的脑电解码方法具有重要方法学意义。

**局限**　研究以评估和基准测试为主，未提出新的模型架构或训练方法；鲁棒性扰动类型有限，且未涵盖所有可能的现实噪声场景。

### 潜在预测在感觉诱发fMRI中产生跨被试可对齐的表征

[Latent Prediction Yields Cross-Subject Alignable Representations in Sensory-Evoked fMRI](https://openreview.net/forum?id=iohlEQGDm5) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=iohlEQGDm5&noteId=XgfBmHnmi1)

该研究首次将联合嵌入预测架构（JEPA）应用于fMRI数据，通过自监督学习在无刺激图像条件下训练被试特异性编码器，成功获得可跨被试对齐的脑表征。这不仅为解码感觉诱发fMRI提供了新范式，也展示了自监督学习在神经影像分析中的潜力，对理解脑表征的个体差异与共性具有重要价值。

**局限**　仅在NSD单一数据集上验证，且对齐后性能仍有下降；缺乏与其他自监督方法的系统比较和神经科学理论层面的深入阐释。

### 基于感受野约束的人类早期与中级视觉皮层刺激优化

[Receptive-field-constrained stimulus optimization for human early and intermediate visual cortex](https://openreview.net/forum?id=TEk0otWLkb) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=TEk0otWLkb&noteId=hOsOI3VnNI)

该研究针对人类早期和中级视觉皮层小感受野的挑战，提出了两种新的MEI生成框架（感受野约束的扩散模型等），解决了传统方法难以在视网膜拓扑区域合成有效最兴奋刺激的问题。这项工作将计算建模与fMRI结合，为探测皮层特征选择性提供了更精确的工具，对理解视觉编码机制具有重要意义，并推动了方法学在感官神经科学中的应用。

**局限**　证据主要基于计算模型的in-silico验证，缺乏实际神经生理数据（如fMRI或电生理）的直接验证；MEI的生物学可解释性仍依赖模型假设。

### 先对齐，再适应：面向新被试的少样本fMRI视觉重建

[Align, Then Adapt: Few-Shot fMRI Visual Reconstruction for New Subjects](https://openreview.net/forum?id=VsfKX3cZm9) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=VsfKX3cZm9&noteId=l3HC5VhVnl)

该研究针对fMRI视觉图像重建中数据与算力有限的现实瓶颈，提出“先对齐，后适应”的分阶段训练策略。通过轻量级被试特异性适配器在少量数据上显式对齐预训练参考被试的表征空间，实现了跨被试的高效迁移。该方法架构无关，为临床和认知神经科学中个体化脑解码提供了实用工具，尤其适用于罕见病患者或任务配合困难人群的少样本场景。

**局限**　方法本质上是适配策略的改进而非全新范式，且主要基于特定重建架构和数据集，泛化到更多任务和临床场景仍需验证。

### 超越层级对齐：为大脑视觉解码提炼教师多样性

[Beyond Hierarchical Alignment: Distilling Teacher Diversity for Brain Visual Decoding](https://openreview.net/forum?id=YXMCrebFiU) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=YXMCrebFiU&noteId=FF4PGNU6l9)

该研究提出BHA框架，突破传统脑解码中单一目标空间的限制，通过联合学习脑编码器与多视觉空间融合，保留教师模型的互补结构。其核心创新在于超越层级对齐，利用教师多样性蒸馏，显著提升脑视觉解码性能。对计算神经科学而言，BHA为理解大脑视觉表征的多重几何提供了新视角，并为脑机接口与神经假体中的解码算法设计提供了可迁移的方法学思路。

**局限**　主要基于EEG/MEG的视觉解码，缺乏侵入性神经记录验证；教师模型的选择与融合策略可能影响泛化性，跨数据集和跨任务评估有限。

### NeuroAccord：时空频引导的脑电大模型持续学习

[NeuroAccord: Time–Space–Frequency Guided Continual Learning for Large EEG Models](https://openreview.net/forum?id=6UekdpgCft) · 周报 7.54 分 · [决定](https://openreview.net/forum?id=6UekdpgCft&noteId=SvrjxX8Ehl)

该文针对大型EEG基础模型在持续学习中面临的灾难性遗忘问题，提出NeuroAccord框架。其核心创新在于从时间、空间、频率三个维度引导知识保留：动态评估参数重要性以应对表征漂移，并基于时频特征选择代表性样本回放，从而更高效地覆盖历史知识。这项工作为EEG解码模型的跨数据集、跨范式持续适应提供了新思路，对推动脑电基础模型的实用化具有重要方法学意义，尤其适合关注神经工程与机器学习交叉的研究者。

**局限**　关键在于“无回放”是否在所有协议下严格成立——摘要仍提到使用冻结的先前模型特征与当前任务描述符，跨阶段计算成本与可扩展到更多任务的长期行为未充分展示；此外TSF描述子由人工设计且对具体范式/电极布局的依赖可能限制跨被试、跨设备的泛化，消融尚不足以厘清TSF约束与知识蒸馏各自的贡献。

### 利用时间建模与多模态对齐从fMRI中解码自然言语

[Decoding Naturalistic Speech from fMRI with Temporal Modeling and Multimodal Alignment](https://openreview.net/forum?id=CJ5flUjgS0) · 周报 7.54 分 · [决定](https://openreview.net/forum?id=CJ5flUjgS0&noteId=fZFZ0bpap6)

该研究提出NOEMA，一种结合时间卷积与多模态刺激嵌入的fMRI解码器，用于从自然语音刺激下的大脑活动中重建语音内容。其创新在于有效处理fMRI的时间模糊性，并融合文本、音频和语音特征，显著提升了自然语音解码的准确性。这项工作为语言理解的神经表征研究提供了强大的计算工具，并推动了脑机接口与认知神经科学的交叉。

**局限**　仅在两个数据集上验证，且检索准确率（Top-10检索率42%）仍有较大提升空间；未与更先进的生成式解码方法进行充分比较；fMRI的时间分辨率限制可能制约时序建模的收益。

### GLAFE：基于全局–局部建模的全脑EEG到fMRI预测

[GLAFE: Whole-Brain EEG-to-FMRI Prediction via Global–Local Modeling](https://openreview.net/forum?id=HcMQvlIC8F) · 周报 7.54 分 · [决定](https://openreview.net/forum?id=HcMQvlIC8F&noteId=5jo6ynxzqx)

该研究提出GLAFE框架，通过全局-局部建模实现从EEG到fMRI的全脑活动预测。其核心创新在于同时保证时间动态的精确重建与空间结构的保持，为低成本、便携的EEG提供了接近fMRI的空间细节映射能力。这项工作不仅为多模态神经影像融合提供了新思路，也为大规模脑活动监测和临床转化应用开辟了可行路径。

**局限**　依赖EEG-fMRI配对数据训练，跨数据集泛化虽经零样本测试但绝对性能仍需提升；计算复杂度较高，且未在临床或认知任务中验证其神经科学解释力。

### 重新思考颅内脑电的自监督学习：电极起源预测

[Rethinking Self-Supervised Learning for Intracranial EEG: Electrode-Origin Prediction](https://openreview.net/forum?id=JRCs5DMSdV) · 周报 7.54 分 · [决定](https://openreview.net/forum?id=JRCs5DMSdV&noteId=yE617uttMR)

本文重新思考了颅内EEG（iEEG）自监督预训练的目标，提出电极溯源预测（Electrode-Origin Prediction）任务，利用iEEG中持续植入电极的稳定身份作为监督信号。PUPPET模型采用浅层编码器（一个主Transformer块加轻量局部上下文模块），在多项下游任务上达到最先进性能。该方法摆脱了对其他模态预训练目标的简单移植，为iEEG基础模型提供了更贴合数据特性的自监督范式，对跨被试、跨任务、跨机构的神经表征学习具有重要方法学意义。

**局限**　性能提升幅度相对有限（AUROC 0.661 vs 0.645），且依赖电极身份这一iEEG特有属性，向其他模态或更广泛神经科学问题的泛化性尚未验证；四个外部数据集中仅三个显著最优。

### CortexLink：通过事件级语义一致性与连续几何从fMRI重建长视频

[CortexLink: Reconstructing Long Videos from fMRI with Event-Level Semantic Consensus and Continuous Geometry](https://openreview.net/forum?id=8XSTiawhII) · 周报 7.52 分 · [决定](https://openreview.net/forum?id=8XSTiawhII&noteId=mW5WWSRf27)

CortexLink针对fMRI到视频重建中忽略事件结构的问题，提出事件对齐框架，通过语义共识锚定和连续几何约束，显著提升了长视频重建的语义一致性与视觉连贯性。该方法将神经信号解码从片段级推向事件级，为理解自然视觉体验的神经表征提供了新视角，同时也为脑机接口中的视觉解码应用提供了更鲁棒的技术路径。

**局限**　依赖预定义的刺激镜头边界，缺乏对自然连续事件的自适应分割；实验仅在有限数据集上验证，跨被试和跨场景泛化性未知。

### 在原生坐标中学习EEG结构：算子预处理的多视图预训练

[Learning EEG Structure in Its Native Coordinates: Operator-Preconditioned Multi-View Pretraining](https://openreview.net/forum?id=vXtOh1O1xt) · 周报 7.52 分 · [决定](https://openreview.net/forum?id=vXtOh1O1xt&noteId=k4A4JmK2X1)

该研究针对EEG基础模型中的特征空间失配问题，提出算子预处理的多视图预训练框架，通过确定性坐标变换使任务相关结构更易被有限学习者捕获。尽管变换不增加信息，但能显著提升预训练效率与表征质量，为EEG解码、脑机接口和临床神经生理学提供了一种可推广的通用表征学习方法。

**局限**　核心洞见具有一般性（确定性变换不增加信息），且当前实例主要基于EEG，跨模态、跨任务族的泛化与算子设计可扩展性仍需系统验证。

### 从潜在环路到更优导航：理解基于扩散的世界模型与认知地图启发的动力学

[From Latent Loops to Better Navigation: Understanding Diffusion-Based World Models with Cognitive-Map-Inspired Dynamics](https://openreview.net/forum?id=mzgHh8GjeF) · 周报 7.50 分 · [决定](https://openreview.net/forum?id=mzgHh8GjeF&noteId=S4VTRaPykM)

本文通过认知地图理论视角，利用持久同调分析扩散式导航世界模型的潜空间结构，发现其自发形成低维空间表征，但该结构在层级和长时程自回归中不稳定。这一工作架起了计算神经科学与人工智能的桥梁，为理解导航中的地图样表征提供了新工具，并提示稳定性是未来模型优化的关键方向。

**局限**　实验主要基于真实世界导航数据集，缺乏与神经生理数据的直接对比；因果性证据有限，且模型规模与泛化能力未充分探讨。

### BrainDyn：用于预测和生成大脑动态的层神经微分方程

[BrainDyn: A Sheaf Neural ODE for Forecasting and Generating Brain Dynamics](https://openreview.net/forum?id=JOrZJOce7d) · 周报 7.49 分 · [决定](https://openreview.net/forum?id=JOrZJOce7d&noteId=H3UNQ50niq)

BrainDyn 将层论（sheaf）与神经常微分方程（Neural ODE）结合，为脑网络动力学建模提供了新范式。传统图消息传递将所有节点置于同一特征空间，难以刻画不同脑区间的异质通信；该模型通过层结构学习节点特异性特征空间，并以连续时间动力学捕捉脑活动的演化。在预测与生成脑动力学任务上，BrainDyn 展现出优于标准图网络的性能，为计算神经科学提供了兼具可解释性与灵活性的工具。

**局限**　缺乏与真实神经生理机制的定量对比验证，且动态限制映射的计算开销和可扩展性未充分讨论，临床转化证据不足。

### SCoRE：面向跨被试EEG解码的可学习反射等变性

[SCoRE: Learnable Reflection Equivariance for Cross-Subject EEG Decoding](https://openreview.net/forum?id=XwbL97Ct2Z) · 周报 7.47 分 · [决定](https://openreview.net/forum?id=XwbL97Ct2Z&noteId=C4usgz1CSl)

SCoRE针对跨被试EEG解码中的个体差异难题，提出可学习的反射等变模块，使模型在保持紧凑的同时显式编码被试不变结构。相比依赖大规模预训练的高容量模型，该方法降低了计算与推理成本，并提升了跨被试泛化性能与可解释性。其核心思想有望推广至其他生物信号解码任务，为脑机接口的实用化提供新思路。

**局限**　反射等变性假设主要基于运动控制生理学，其在非运动任务、非对称脑活动或不同脑状态下的普适性仍需广泛验证；实验证据局限于EEG数据集，缺乏多模态（如fMRI）或更精细的神经生理学验证。

### 神经纤维算子：在对跖对称球面纤维函数上学习

[Neural Fiber Operators: Learning on Antipodally Symmetric Spherical Fiber Functions](https://openreview.net/forum?id=enNFbX4WOc) · 周报 7.45 分 · [决定](https://openreview.net/forum?id=enNFbX4WOc&noteId=OjUrCXa5AI)

该论文将扩散磁共振中的纤维取向分布（FOD）角超分辨率问题重新定义为球面算子学习，并提出了基于对跖对称性的神经纤维算子（NFO）。该方法首次显式利用FOD的球面-native几何特性，克服了传统回归方法忽略几何结构的局限，在临床白质完整性评估中具有重要潜力。对神经科学读者而言，这不仅提供了一种高效高精度的FOD预测工具，也展示了几何深度学习在神经影像分析中的新范式。

**局限**　临床转化证据仍限于方法学验证，缺乏大规模前瞻性临床效用评估；对非dMRI专家而言，球面算子概念的理解门槛较高。

### 分数广播与去相关：一种基于广播的信用分配的通用框架

[Score Broadcast and Decorrelation: A General Framework for Broadcast-Based Credit Assignment](https://openreview.net/forum?id=k4jC1dafsQ) · 周报 7.45 分 · [决定](https://openreview.net/forum?id=k4jC1dafsQ&noteId=yRDhDcR1MU)

该研究提出了Score Broadcast and Decorrelation (SBD)框架，将基于广播的信用分配机制从均方误差损失推广到一般可微损失函数。SBD通过最优估计量的随机正交性实现隐藏层误差广播，无需反馈权重与前向权重匹配，为理解大脑如何解决信用分配问题提供了新的理论视角。该框架不仅深化了生物合理学习算法的理论基础，还为设计更高效的神经网络训练方法提供了可能，对计算神经科学和机器学习交叉领域具有重要价值。

**局限**　实验仅在CIFAR-10和Tiny ImageNet上验证，缺乏更复杂任务和神经生理数据支持；理论假设较强，实际生物合理性待进一步检验。

### 利用大语言模型增强脑机接口解码

[Empowering Brain-Computer Interface Decoding with Large Language Models](https://openreview.net/forum?id=i8mS0RauMb) · 周报 7.44 分 · [决定](https://openreview.net/forum?id=i8mS0RauMb&noteId=9g4ss3HDrF)

该研究提出UniMind，利用大语言模型构建统一的多任务脑解码框架，克服了传统脑机接口中任务特定预测头与适配流程的割裂问题。其核心创新在于将不同脑状态、神经模式与输出空间的任务整合到共享知识表示中，显著提升了跨任务泛化能力。对神经科学读者而言，这项工作展示了LLM作为通用解码引擎的潜力，为认知、运动与临床BCI应用提供了可扩展的方法学基础，并推动了脑信号解码从任务专用向统一框架的范式转变。

**局限**　缺乏与最新脑基础模型的系统性对比，且未深入分析模型的可解释性及在临床或实时BCI场景中的适用性；跨模态验证仅限于非人灵长类脉冲数据，尚未扩展到人类颅内记录。

### Scryer：一种可扩展的神经群体活动预测框架

[Scryer: A scalable framework for forecasting neural population activity](https://openreview.net/forum?id=GPDuKKavPF) · 周报 7.43 分 · [决定](https://openreview.net/forum?id=GPDuKKavPF&noteId=nERe66h16z)

Scryer提出了一种可扩展的神经群体活动预测框架，通过检索条件化架构让每个目标神经元直接访问单个源神经元的信息，解决了跨记录中神经元身份、解剖覆盖和群体动态变化带来的挑战。该模型结合身份嵌入与活动特征，动态加权候选预测，在多种记录条件下实现了稳健的预测性能。这项工作为理解神经群体编码提供了新视角，并为脑机接口和神经假体的实时解码提供了可迁移的计算工具。

**局限**　方法本质上是现有注意力/检索机制的创新应用，而非全新计算范式；预测性能提升幅度未与强基线充分对比；跨记录泛化能力在更复杂行为任务中仍需检验。

### Delta SNN：脉冲神经网络中学习时变突触权重用于事件视觉

[Delta SNN: Learning Time-Variant Synaptic Weights in Spiking Neural Networks for Event Vision](https://openreview.net/forum?id=rTpoNzwXu1) · 周报 7.42 分 · [决定](https://openreview.net/forum?id=rTpoNzwXu1&noteId=4Htm0xqqmv)

本文针对脉冲神经网络（SNN）处理事件相机数据时权重共享的局限性，提出Delta SNN框架，通过学习时变突触权重来捕捉事件流的时空异质性。该工作将神经科学中的突触可塑性思想与深度学习相结合，为事件视觉任务提供了更灵活的计算模型，有望推动神经形态计算和生物 plausible 网络设计的发展。

**局限**　实验仅在三个事件视觉任务上验证，缺乏与其他时序自适应方法（如时间注意力、动态权重）的系统比较；理论分析局限于表达能力，未涉及学习动态或泛化保证；实际硬件部署的能效优势尚未实测。

### CoFlu-Brain：基于共波动预训练的fMRI连接性基础模型

[CoFlu-Brain: An fMRI Connectivity Foundation Model with Cofluctuation-Based Pretraining](https://openreview.net/forum?id=EyfLgNSMJk) · 周报 7.41 分 · [决定](https://openreview.net/forum?id=EyfLgNSMJk&noteId=wBIF4MONdg)

CoFlu-Brain 针对传统功能连接（FC）仅用单次相关系数矩阵概括扫描、忽略帧间动态的局限，提出以帧级共波动为基本单元的自监督预训练基础模型。该方法将保留与丢弃的共波动观测组织为预训练任务，学习可迁移的脑功能连接表征，为静息态与任务态 fMRI 分析提供了超越单矩阵估计的新范式。其价值在于将计算神经科学的动态连接理论与深度学习基础模型结合，有望提升个体差异刻画、脑状态解码及跨数据集泛化的稳健性，对脑连接组学与临床影像分析具有方法学推动意义。

**局限**　预训练目标依赖于对BOLD帧的随机划分，这种划分方式虽能产生多视图，但可能引入人工噪声；且模型可解释性不足，未能直接揭示共波动动态与神经生理机制的联系。

### 潜在脑状态引导的专家混合模型用于EEG到fMRI重建

[Latent Brain State-Guided Mixture-of-Experts for EEG-to-fMRI Reconstruction](https://openreview.net/forum?id=i6WMPcoUB4) · 周报 7.40 分 · [决定](https://openreview.net/forum?id=i6WMPcoUB4&noteId=RD63a48FqZ)

该研究提出E2fMoE框架，利用潜脑状态引导的混合专家模型，从EEG重建fMRI信号。针对神经血管耦合的时空异质性，模型分离共享血流动力学与区域特异性解码，在推理时仅需EEG即可估计BOLD动力学和功能连接，有望降低fMRI采集成本，为脑功能成像提供可扩展的替代方案。方法创新性强，对计算神经科学和多模态融合有重要参考价值。

**局限**　方法依赖于同步EEG-fMRI训练数据，且模型的可解释性及跨数据集泛化能力仍需进一步验证；计算复杂度较高，可能限制实时应用。

### BiXformer：用于解耦脑区间神经动力学的双向交叉注意力Transformer

[BiXformer: A Bidirectional Cross Attention Transformer for Disentangling Inter-Regional Neural Dynamics](https://openreview.net/forum?id=OF4BXL8CpL) · 周报 7.40 分 · [决定](https://openreview.net/forum?id=OF4BXL8CpL&noteId=GhRAMS2puF)

BiXformer利用双向交叉注意力机制，将脑区间通信分解为时间上领先与滞后的成分，有效分离前馈与反馈信号。该方法针对多脑区同时记录数据中双向且时间偏移的交互特性，为解析大规模神经动力学提供了可解释的计算框架。其创新在于将Transformer架构适配于神经科学问题，有望推动脑区间信息流研究从描述性分析走向机制性建模，对系统神经科学和计算方法学均具重要价值。

**局限**　证据仍以合成数据和单一运动任务的示例性分析为主，真实 recordings 中缺乏延迟真值与因果验证，方向性掩码对弱耦合或高度同步信号的可辨识性及跨数据集泛化尚未系统检验。

### NeuroEvolve：学习生成何种脑电数据以适配基础模型

[NeuroEvolve: Learning What EEG to Generate for Foundation Model Adaptation](https://openreview.net/forum?id=30iIfyLndS) · 周报 7.39 分 · [决定](https://openreview.net/forum?id=30iIfyLndS&noteId=p8x9sr1De8)

该研究挑战了合成EEG生成中以高保真度为目标的传统范式，提出应生成对下游模型适应“有益”的EEG数据。NeuroEvolve通过反馈驱动机制学习生成符合模型需求的数据，为EEG基础模型的少样本适应提供了新思路。这项工作不仅对脑电解码方法学有直接推动，也为其他神经模态的合成数据生成与模型适配提供了可借鉴的框架。

**局限**　缺乏与真实EEG生成保真度指标的对照分析，闭环策略发现依赖多智能体交互，计算成本与可复现性存疑；实验主要在特定EEG任务上验证，跨模态（如fMRI、 spike）泛化性未探讨。

### NeuroAct：通过双环自主研究推进脑电分析与解码

[NeuroAct: Advancing EEG Analysis and Decoding via Dual-Loop Autonomous Research](https://openreview.net/forum?id=JvtsUUXYk2) · 周报 7.38 分 · [决定](https://openreview.net/forum?id=JvtsUUXYk2&noteId=3gm2XhwLRJ)

NeuroAct将自主研究智能体引入EEG分析与解码，通过双环搜索联合优化EEG基础模型、任务特异预测器及其组合，并显式区分信号结构、表征、预测器行为与训练动态对性能和泛化差距的贡献。这为脑机接口、认知评估和睡眠监测中常见的固定流水线与奖励驱动搜索提供了可解释、可复用的自动化替代方案。其价值在于把方法学选择从经验试错推进到系统化机制归因，对关心EEG建模稳健性与跨数据集泛化的研究者具有直接参考意义。

**局限**　主要与基于LLM的基线BrainAgent对比，缺乏与经典EEG解码方法（如EEGNet、DeepConvNet）及更广泛自主研究框架的系统比较；证据局限于EEG解码任务，未涉及神经科学机制验证或跨模态泛化。

### FreeCAB：自由移动海马钙成像的神经编码与解码基准

[FreeCAB: A Benchmark for Neural Encoding and Decoding from Freely Moving Hippocampal Calcium Imaging](https://openreview.net/forum?id=X5SIoxj5CC) · 周报 7.38 分 · [决定](https://openreview.net/forum?id=X5SIoxj5CC&noteId=7bI7DC9exC)

FreeCAB构建了首个面向自由活动海马钙成像的神经编码与解码基准，包含58个配对多视角行为的session级记录，统一了2D位置与3D姿态的双向序列任务。该工作填补了连续自然行为下神经-行为建模评估的空白，为方法比较提供了标准化平台，对系统神经科学和计算建模社区具有重要参考价值。

**局限**　仅为基准论文，未提出新的神经编码/解码方法或理论突破；结论多基于相关性与可解码性，因果机制阐释有限；3D姿态重建的误差传播可能影响部分结论的稳健性。

### 跨脑状态的概念对齐神经元表征迁移

[Concept-Aligned Neuronal Representation Transfer Across Brain States](https://openreview.net/forum?id=qZzjRVKN17) · 周报 7.37 分 · [决定](https://openreview.net/forum?id=qZzjRVKN17&noteId=tjzzr6TZV3)

该研究针对单次自然体验后神经表征在脑状态间（如清醒到睡眠）的迁移与评估难题，提出概念对齐的表征迁移框架，利用稀疏神经数据检测内部生成的重激活。方法学上融合计算建模与机器学习，为人类记忆巩固研究提供了新工具，并深化了对海马重放机制的理解，对计算与系统神经科学具有重要价值。

**局限**　样本量有限（13名参与者，62个概念选择性神经元），且睡眠验证依赖于稀疏记录单元，结论的泛化性和统计效力有待更大规模数据支持。

### 学习（与遗忘）即存储与压缩

[Learning (and Forgetting) as Storage and Compression](https://openreview.net/forum?id=USw9ykuPYE) · 周报 7.36 分 · [决定](https://openreview.net/forum?id=USw9ykuPYE&noteId=4NE4U1Sa9R)

本文提出SCT框架，将神经网络学习统一为存储关联、压缩表征与对齐局部目标三者的交互，并证明反向传播、预测编码和目标传播均为其特例。该框架为理解特征学习与灾难性遗忘提供了新的理论视角，对计算神经科学中信用分配问题的研究具有重要启发意义。

**局限**　实证验证主要局限于类增量学习场景下的重放方法改进，缺乏多模态、多任务和跨架构的广泛验证；理论假设（如局部目标的存在性）在生物合理性上仍需进一步探讨。

### FILM：用于纵向运动解码的柔性电极皮层内记录数据集

[FILM: A Dataset of Flexible-Electrode Intracortical Recordings for Longitudinal Motor Decoding](https://openreview.net/forum?id=6NOzuabYdr) · 周报 7.35 分 · [决定](https://openreview.net/forum?id=6NOzuabYdr&noteId=XWhhm2qRLR)

FILM数据集提供了两个非人灵长类在512通道柔性皮层内电极下的纵向神经记录与同步二维光标运动学数据，旨在评估运动解码器跨天稳定性。该资源填补了高通道柔性电极长期解码稳定性研究的空白，为开发无需重校准的即插即用脑机接口提供了关键基准数据，对神经工程与系统神经科学交叉领域具有重要价值。

**局限**　仅基于两只非人灵长类，任务范式有限；未提供组织学验证或电极长期生物相容性数据；解码器性能仍有显著下降。

### CHIME：成年小鼠脑细胞类型中组蛋白修饰谱的多模态预测

[CHIME: Multimodal Prediction of Histone Modification Profiles across Adult Mouse Brain Cell Types](https://openreview.net/forum?id=RaooFcPDMg) · 周报 7.34 分 · [决定](https://openreview.net/forum?id=RaooFcPDMg&noteId=gEkojbccAF)

CHIME利用染色质可及性、DNA甲基化、RNA表达和序列特征，预测成年小鼠脑多种细胞类型的组蛋白修饰图谱，弥补了现有单细胞表观组图谱在脑区覆盖上的不足。该方法为在缺乏直接测量时推断活跃与抑制性染色质状态提供了高效计算框架，对扩展脑细胞类型表观遗传注释、理解细胞类型特异性调控具有重要价值，并展示了多模态整合在神经表观基因组学中的潜力。

**局限**　细胞类型间相关性较低（平均0.192），跨细胞类型泛化能力有限；且模型依赖训练细胞类型的参考谱，对完全无参考的细胞类型预测效果未充分验证。

### 元学习有状态可塑性：面向在线学习的局部规则

[Meta-Learned Stateful Plasticity: Local Rules for Online Learning](https://openreview.net/forum?id=Xc6fDpUQEP) · 周报 7.31 分 · [决定](https://openreview.net/forum?id=Xc6fDpUQEP&noteId=f78KEPNbtQ)

该研究提出元学习状态可塑性（MLSP）框架，用共享MLP参数化局部学习规则，仅依赖突触局部信息（前后激活、权重、广播信号）实现在线分类。它弥合了生物可解释性与任务优化之间的鸿沟，为理解神经环路如何在线学习提供了计算模型，并为设计高效、可解释的脉冲神经网络学习算法提供了新思路。

**局限**　主要在小型前馈网络和在线分类任务上验证，与反向传播仍有差距，且未在真实神经环路或更复杂任务（如强化学习、时序信用分配）中检验；多项式拟合结果的可解释性有限。

### 文本与语音表征的模态无关大脑微调

[Modality-agnostic brain-tuning of text and speech representations](https://openreview.net/forum?id=0WCcHHgrvl) · 周报 7.30 分 · [决定](https://openreview.net/forum?id=0WCcHHgrvl&noteId=y91zTWYs8v)

该研究首次将脑调优（brain-tuning）扩展到多模态文本-语音模型，利用自然阅读和聆听时的fMRI数据微调模型，探索跨模态共享的语言表征。它证明了脑调优能使多模态模型学习到与大脑更一致的跨模态表征，为理解语言处理的模态通用性提供了计算证据，并展示了如何利用神经数据改进人工智能模型，为认知神经科学与人工智能的交叉研究提供了新范式。

**局限**　仅基于fMRI自然阅读/聆听数据，样本量和被试间变异性未充分说明，且未与大规模预训练基线或其它对齐方法进行广泛对比。

### 基于脑条件的动作策略用于神经运动解码

[Brain-Conditioned Action Policies for Neural Motor Decoding](https://openreview.net/forum?id=2rS4h4KlVA) · 周报 7.30 分 · [决定](https://openreview.net/forum?id=2rS4h4KlVA&noteId=7cyu4fNVXf)

BrainVLA提出了一种基于预训练视觉-语言-动作（VLA）模型的神经运动解码框架，通过语言介导的对齐，将稀缺的神经-动作配对数据与大规模VLA策略知识相结合，显著缓解了脑机接口中数据不足的瓶颈。该方法在运动解码任务上展示了跨模态迁移的潜力，为临床BCI的实用化提供了可扩展的新范式，值得神经工程与转化神经科学读者关注。

**局限**　依赖语言作为中间表征可能丢失细粒度运动信息；仅在两个数据集上验证，跨被试和跨任务泛化性需进一步检验；与端到端神经解码基线的全面对比不足。

### SNAP：基于超体素与成对亲和度的神经元分割

[SNAP: Neuron Segmentation from Supervoxels and Pairwise Affinities](https://openreview.net/forum?id=Tp6EgV7NEH) · 周报 7.30 分 · [决定](https://openreview.net/forum?id=Tp6EgV7NEH&noteId=IKsmMShaI5)

SNAP提出了一种联合预测超体素及其相互亲和力的神经元分割方法，将推理简化为基于亲和力的凝聚过程，避免了复杂的后处理调参。在AC3/AC4和FIB-25基准上达到最先进性能，推理时间与传统方法相当。该方法为连接组学中大规模神经元重建提供了高效、可扩展的解决方案，对理解神经环路结构具有重要价值。

**局限**　核心仍是基于亲和力的分割范式内的务实改进而非概念颠覆；仅在两套电子显微连接组基准上验证，跨模态（如光学成像）与更复杂神经纤维追踪场景的泛化尚未充分证明；缺少与近期基于Transformer/图神经网络的神经分割方法的直接比较。

### 神经表征相异性度量的流匹配框架

[A Flow Matching Framework for Neural Representational Dissimilarity](https://openreview.net/forum?id=ytGJC4pIq7) · 周报 7.28 分 · [决定](https://openreview.net/forum?id=ytGJC4pIq7&noteId=zzxB29MqVc)

该研究提出基于流匹配的统一框架来估计神经表征相异性，将多种常用距离度量纳入同一理论体系，并揭示它们在不同速度约束下对应Jeffreys散度。这为比较神经编码、脑区与模型提供了更灵活且具有理论保证的工具，有助于解决高维、复杂分布下神经表征比较的难题，对系统与计算神经科学具有广泛方法学价值。

**局限**　摘要未提供实验验证细节，证据强度存疑；框架在真实神经数据上的鲁棒性和计算成本有待检验。

### CALIPER：从临床快照进行多模态疾病分期与速度估计

[CALIPER: Multimodal Disease Staging and Velocity Estimation from Clinical Snapshots](https://openreview.net/forum?id=dUPhKzzejI) · 周报 7.27 分 · [决定](https://openreview.net/forum?id=dUPhKzzejI&noteId=21a6WvAUGQ)

CALIPER针对阿尔茨海默病等神经退行性疾病临床数据稀疏、不规则的特点，提出了一种生成式多模态疾病分期与进展速度估计框架。它能够从零散的临床快照中推断个体在淀粉样蛋白、tau和神经退行性变等维度上的特异性阶段与变化速率，并显式建模状态依赖的响应敏感性和残差变异。该方法为利用真实世界不完整数据量化疾病异质性提供了新工具，对推动精准医学和临床试验设计具有重要价值。

**局限**　真实数据验证主要基于ADNI和NACC的回顾性队列，且仅部分模态对显示排序增益；模型假设（如共享疾病时钟）的普适性及临床实用性需前瞻性研究验证。

### 基于自适应时间重校准的脑对齐视觉表征学习用于EEG视觉解码

[Learning Brain-Aligned Visual Representation with Adaptive Temporal Recalibration for EEG-Based Visual Decoding](https://openreview.net/forum?id=IpaGueuAft) · 周报 7.24 分 · [决定](https://openreview.net/forum?id=IpaGueuAft&noteId=NIIjfEf8Vd)

该研究提出BEAT框架，通过脑对齐视觉表征与自适应时间重校准，解决了EEG视觉解码中机器视觉与人类感知的表征失配和时间稀疏性两大瓶颈。方法在零样本泛化上表现突出，为理解视觉感知的神经表征提供了可解释的计算工具，并推动了基于EEG的脑机接口实用化。其创新在于将预训练视觉模型与EEG动态特性深度结合，对计算神经科学和神经工程读者均有重要参考价值。

**局限**　实验主要基于特定EEG数据集和视觉刺激范式，跨被试、跨任务及跨模态的泛化性尚未充分验证；且与神经科学理论的直接关联较弱，更多是工程性改进。

### CaMBRAIN：基于因果状态空间模型的实时连续脑电推断

[CaMBRAIN: Real-time, Continuous EEG Inference with Causal State Space Models](https://openreview.net/forum?id=vOYhrGXdrQ) · 周报 7.23 分 · [决定](https://openreview.net/forum?id=vOYhrGXdrQ&noteId=aqte59vNNV)

该研究提出CaMBRAIN框架，利用因果状态空间模型实现EEG信号的实时连续推理，解决了传统Transformer因二次复杂度无法处理数小时长程EEG的瓶颈。其核心创新在于将因果性与状态空间建模结合，支持无限长度序列的在线推断，为睡眠分期、癫痫监测等临床场景提供了可部署的实时解决方案。方法学上，它规避了注意力机制的 quadratic 缩放，显著降低计算开销，同时保持时序依赖性。对神经科学读者而言，这项工作展示了如何将前沿序列建模技术适配于非平稳、高噪声的脑电信号，推动了可穿戴与床旁监测的实用化，并为闭环神经调控提供了低延迟推断基础。

**局限**　实验主要基于公开EEG基准，缺乏与临床金标准或大规模前瞻性队列的验证；因果性假设虽合理但未充分讨论罕见双向神经事件的影响

### 效率与鲁棒性对循环网络记忆解空间的划分

[Efficiency and robustness partition the solution space for memory in recurrent networks](https://openreview.net/forum?id=M9cjZO1K9C) · 周报 7.22 分 · [决定](https://openreview.net/forum?id=M9cjZO1K9C&noteId=pysMPaiIcU)

该研究通过系统刻画循环神经网络在权重效率、活动效率与鲁棒性约束下的解空间，揭示了这些生物物理约束如何塑造网络实现记忆功能的机制。它不仅为理解生物循环回路在效率与鲁棒性权衡下的设计原则提供了理论框架，也展示了任务训练RNN作为探索神经计算解空间的强大工具，对计算与系统神经科学具有重要启示。

**局限**　主要基于简化任务和模型网络，缺乏与生物实验数据的直接定量对比；理论预测的实验验证尚不充分。

### 以个体为中心的姿态预测建模果蝇社会行为

[Modeling Fly Social Behavior with Agent-Centric Pose Forecasting](https://openreview.net/forum?id=qoFdybfMUk) · 周报 7.22 分 · [决定](https://openreview.net/forum?id=qoFdybfMUk&noteId=1DvMlGheyh)

该研究将Transformer与自我中心表征相结合，构建了输入自我中心感觉、输出自我中心运动的生成模型，模拟果蝇的社会行为。模型无需显式社会线索，仅通过个体间相互感知与响应即可涌现出社交互动，为理解动物行为的算法基础提供了新思路。其自我中心视角与生物约束一致，展示了生成模型在神经行为学中的潜力，并为社会行为的计算建模设立了新基准。

**局限**　研究聚焦于计算建模，与真实神经机制的直接联系有限；仅针对果蝇社交行为，跨物种泛化性未验证；损伤实验虽系统但依赖于模型内部表征，与生物可解释性的对应仍需进一步工作。

### PACE：面向脑电基础模型的渐进式情感对齐

[PACE: PROGRESSIVE AFFECTIVE ALIGNMENT FOR EEG FOUNDATION MODELS](https://openreview.net/forum?id=9QdMLgXMOk) · 周报 7.20 分 · [决定](https://openreview.net/forum?id=9QdMLgXMOk&noteId=FsVX2E75Qq)

该论文针对EEG情感基础模型跨被试、跨数据集迁移困难的问题，提出渐进式情感对比增强（PACE）后训练框架。通过诊断四个EEG基础模型的冻结表征，作者发现情感关系在个体内远比跨数据集稳定，揭示了可恢复情感信息与可迁移情感组织之间的鸿沟。PACE通过渐进式对比学习对齐情感表征，有效提升了跨域泛化性能。这项工作为EEG基础模型的情感解码提供了可迁移的表征学习方案，对脑机接口和情感神经科学具有重要方法学价值。

**局限**　方法本质是对比学习的扩展应用，创新性有限；未涉及神经科学机制解释，且依赖大量标注数据。

### EntiNeuro：基于脑电信号的多实体视觉解码与视频重建

[EntiNeuro: Multi-Entity Visual Decoding and Video Reconstruction from EEG Signals](https://openreview.net/forum?id=BBbDsl4JxS) · 周报 7.20 分 · [决定](https://openreview.net/forum?id=BBbDsl4JxS&noteId=5oNRHqWYMq)

该研究构建了首个显式控制多实体视觉场景的EEG数据集EntiNeuro（624个样本），并提出了多实体视觉解码与视频重建框架。它突破了以往仅关注单一主导语义或整体场景的局限，证明从EEG中可同时解码多个语义实体的信息并支持视频重建。这项工作为理解自然视觉中多实体表征的神经机制提供了新范式，也为脑机接口和视觉神经假体开发了可迁移的方法学工具，对计算神经科学和脑解码领域具有重要推动意义。

**局限**　被试量仍有限（20人），跨被试和跨场景泛化性未充分验证；视频重建质量与自然场景的复杂性仍有差距，且方法依赖眼动辅助，限制了纯EEG解码的适用性。

### OmniBrain：一种经验驱动的智能体用于基于证据的临床脑电图诊断

[OmniBrain: An Experience-Driven Agent for Evidence-Grounded Clinical EEG Diagnosis](https://openreview.net/forum?id=NFMLqAiQOE) · 周报 7.20 分 · [决定](https://openreview.net/forum?id=NFMLqAiQOE&noteId=BNgxVlRcoK)

OmniBrain针对临床EEG诊断中“预测结果缺乏可核查依据”的关键痛点，提出一个无需更新模型权重、可从诊断反馈中学习解释与验证策略的智能体框架。它把模糊的EEG判读转化为可追溯的证据核查流程，在临床语境中提示哪些发现需要进一步检查以及如何评估。该工作将基础模型的预测能力与临床可解释性、质量控制需求结合，对癫痫等EEG相关疾病的辅助诊断落地具有直接转化价值，也为医学AI的可信部署提供了可借鉴的方法学范式。

**局限**　证据完全基于冻结基础模型，缺乏与临床医生前瞻性对照；跨疾病泛化仅验证帕金森病，且DIG提取依赖LLM可能引入偏差。

### 从音素到句子：组合神经基元用于语音数据合成

[From Phonemes to Sentences in the Brain: Composing Neural Primitives for Speech Data Synthesis](https://openreview.net/forum?id=VwJQinKGlB) · 周报 7.20 分 · [决定](https://openreview.net/forum?id=VwJQinKGlB&noteId=uASIyhLu5T)

该研究将运动控制中的神经组合性原理拓展至言语产生，提出前运动皮层通过组合可重用的神经轨迹（音素、双音素、音节、词）来构建句子级动力学。模型简单可解释，并与能捕捉长时程非线性交互的时序卷积网络（TCN）对比，验证了层级组合假设。这项工作为理解大脑如何从离散音素生成连续言语提供了计算框架，对言语神经假体和语言障碍的机制研究具有重要启示。

**局限**　模型基于线性动力学假设，可能无法完全捕捉语音产生中复杂的非线性神经交互；且验证仅限于特定数据集和解码任务，跨被试和跨脑区泛化性未知。

### NeuroProp：面向记忆高效脉冲Transformer的生物启发局部STBP

[NeuroProp: Bio-Inspired Local STBP for Memory-Efficient Spiking Transformers](https://openreview.net/forum?id=5ylJYMtX3n) · 周报 7.14 分 · [决定](https://openreview.net/forum?id=5ylJYMtX3n&noteId=8ArK49I3iU)

NeuroProp提出了一种生物启发的局部化STBP框架，通过将脉冲Transformer划分为连续单元并阻断单元间的梯度传播，在保持代用梯度STBP训练能力的同时，将深度-时间激活图的内存需求从全局耦合降低为局部。该方法为直接训练深度脉冲神经网络提供了可扩展的工程路径，对计算神经科学中探索更符合生物合理性的局部学习规则具有方法学参考价值。

**局限**　缺乏与全局长程STBP的全面精度对比，仅在特定脉冲Transformer架构上验证，AdaIP的神经科学合理性有待进一步实验支持。

### NeuroWeave：面向掩码脑电预训练的频率因子化多槽离散目标

[NeuroWeave: Frequency-Factorized Multi-Slot Discrete Targets for Masked EEG Pre-Training](https://openreview.net/forum?id=BMFkVzbSsO) · 周报 7.13 分 · [决定](https://openreview.net/forum?id=BMFkVzbSsO&noteId=82RyX58r5a)

NeuroWeave针对EEG自监督预训练中离散目标设计的关键瓶颈，提出按delta、theta、alpha频带分解并采用多槽离散表示，避免了单一宽带码对异质节律的压缩。其分阶段评估揭示了目标结构与容量对表征质量的影响，为EEG基础模型提供了更可解释的预训练范式，对脑电信号解码与临床转化具有方法学推动价值。

**局限**　下游频段选择实验主要基于TUAB和TUEV验证集，且beta/gamma频段无一致收益的结论可能受限于数据集和任务范式；频段划分（delta/theta/alpha）采用固定先验，未探索自适应频段分解。

### DANCE：用于无坐标颅内脑电表征学习的域感知网络耦合编码器

[DANCE: Domain-Aware Network-Coupling Encoder for Coordinate-Free Intracranial EEG Representation Learning](https://openreview.net/forum?id=LaGB9LEo2J) · 周报 7.13 分 · [决定](https://openreview.net/forum?id=LaGB9LEo2J&noteId=DyguaJNYWC)

DANCE 将功能连接直接嵌入自监督预训练目标，通过通道无关编码器学习电极间耦合关系，克服了传统 iEEG 模型依赖电极静态位置或隐式学习交互的局限。该方法在多种行为状态下的 iEEG 数据中展现出对脑网络动态的表征能力，为颅内电生理信号的表征学习提供了新范式，并有望推广至其他模态的神经信号分析。

**局限**　在最强基线BaRISTA表现最弱的场景下仅提升16% ROC-AUC，且未在更多任务和更大规模多中心数据上验证泛化性；与现有方法相比，创新性属于改进型而非范式颠覆。

### 面向非侵入式序列运动解码的层次潜变量分解

[Hierarchical Latent Factorization for Non-invasive Sequential Motor Decoding](https://openreview.net/forum?id=whosb2J6SI) · 周报 7.10 分 · [决定](https://openreview.net/forum?id=whosb2J6SI&noteId=tREHPK1qgk)

该研究针对非侵入式神经解码中因上下文依赖导致的表征漂移问题，提出了层次化潜在因子分解框架HiLa。通过利用层次化标签作为监督，HiLa能够分离不同时间尺度的变异来源，稳定解码序列运动中的手指运动。该方法在多个参与者、序列和位置条件下均表现出优越性能，为脑机接口和运动神经假肢提供了鲁棒的解码方案，对推动非侵入式神经解码的实际应用具有重要价值。

**局限**　仅在非侵入式神经信号（如EEG/fNIRS）上验证，解码精度（62.02%和50.44%）仍远低于侵入式方法；缺乏与更多基线方法的全面比较及神经生理学机制的直接证据。

### Wallbreaker：通过皮层层次驱动的神经解码打破视觉-心理表象屏障

[Wallbreaker: Breaking the Vision-Imagery Barrier through Cortical Hierarchy-Driven Neural Decoding](https://openreview.net/forum?id=6kMvoKMrX3) · 周报 7.08 分 · [决定](https://openreview.net/forum?id=6kMvoKMrX3&noteId=77yUEnByl1)

该研究指出视觉感知与心理意象之间的解码鸿沟并非简单的信噪比问题，而是源于视觉皮层层级表征的系统性偏移：感知由自下而上输入驱动，意象则由自上而下生成塑造。作者提出层级驱动的解码框架Wallbreaker，有效缓解了跨状态泛化时的分布偏移。这项工作为理解意象的神经机制提供了新视角，也为脑机接口和认知解码提供了可迁移的方法学思路。

**局限**　核心证据主要来自fMRI重建基准和单一视觉皮层层级假设，缺少多模态或侵入性记录验证；意象“真值”与重建指标本身依赖主观报告和生成模型，因果性与跨数据集泛化仍不足。

### 朗之万时间预测编码：从点估计到后验分布

[Langevin Temporal Predictive Coding: From Point Estimates to Posterior Distributions](https://openreview.net/forum?id=qYLljrZmmE) · 周报 7.08 分 · [决定](https://openreview.net/forum?id=qYLljrZmmE&noteId=nPPWK4VSSj)

本文在时序预测编码（tPC）框架中引入Langevin噪声，将确定性点估计推广为后验分布采样，并基于涨落-耗散定理设定噪声尺度，从而赋予模型局部贝叶斯推断能力。作者比较了单位矩阵与转移协方差两种预条件子，推导了逐方向步长，为序列记忆的神经实现提供了更灵活的理论工具。该工作深化了预测编码与随机动力学的联系，对理解大脑如何表征不确定性及实现局部学习具有重要理论意义。

**局限**　核心贡献仍是预测编码框架内的噪声化扩展，基准主要依赖合成目标和有限时间序列任务，真实高维神经数据与跨脑区泛化证据不足。

### 神经群体模型的响应校准

[RESPONSE CALIBRATION FOR NEURAL POPULATION MODELS](https://openreview.net/forum?id=D22zAVF9SH) · 周报 7.07 分 · [决定](https://openreview.net/forum?id=D22zAVF9SH&noteId=PC5uh85DKx)

该论文针对神经群体模型在预测刺激效应时的校准问题，提出了一个通用的额外训练损失函数，无需电路重置即可无偏估计刺激-空白差异。方法在多种模型家族和模拟回路中验证有效，显著提升了模型对刺激效应的预测准确性。这项工作为计算神经科学中模型评估与训练提供了新思路，尤其适用于光遗传学等刺激实验的预测建模，具有重要的方法学价值。

**局限**　实验验证限于小鼠光刺激和模拟电路，缺乏大规模活体神经记录或跨脑区/任务泛化证据；与高斯预测器的对比仍较初步，临床或神经技术应用价值尚未直接展示。

### PairCal：用于跨被试脑电到图像检索的无训练配对支持校准

[PairCal: Training-Free Paired-Support Calibration for Cross-Subject EEG-to-Image Retrieval](https://openreview.net/forum?id=46Fo90wuC2) · 周报 7.06 分 · [决定](https://openreview.net/forum?id=46Fo90wuC2&noteId=w7x1giyNbs)

该研究针对跨被试EEG-图像检索中的个体差异难题，提出了一种无需训练的配对支持校准框架（PairCal），仅需少量配对样本即可适配预训练检索模型至新被试。其核心创新在于通过双分支校准策略同时调整EEG查询和图像候选的表征，有效缓解了跨被试分布偏移。该方法为脑机接口和神经解码提供了一种低成本的即插即用解决方案，对推动EEG-based视觉解码的实用化具有重要意义。

**局限**　实验主要基于特定数据集和编码器架构，校准效果对支持集质量和数量的依赖性未充分探讨，且缺乏与现有微调方法的计算效率对比。

### 求解器跳过反向传播：连续时间神经网络的高效训练

[Solver-Skipping Backpropagation: Efficient Training of Continuous-Time Neural Networks](https://openreview.net/forum?id=WngfgqUByS) · 周报 7.05 分 · [决定](https://openreview.net/forum?id=WngfgqUByS&noteId=pOU1e4KnWb)

该研究针对连续时间神经网络训练中ODE求解器反向传播带来的计算与内存瓶颈，提出Solver-Skipping Backpropagation（SSBP）方法：前向积分保持不变，但在反向传播中绕过求解器内部步骤，利用积分区间信息构造单步梯度近似。该策略在保持建模表达能力的同时显著降低训练开销，为神经常微分方程、脉冲神经网络等连续时间模型的大规模应用提供了可落地的优化思路，对计算神经科学中复杂动力学系统的拟合与推断具有直接方法学价值。

**局限**　一步梯度近似的理论保证可能依赖于特定条件（如求解器平滑性、步长），在更复杂动力学或刚性ODE上的泛化性未充分探讨；实验主要对比BPTT，缺乏与其它高效训练方法的系统比较；神经科学应用深度有限。

### FoGConcept：从多尺度IMU信号中识别可解释的运动概念用于冻结步态检测

[FoGConcept: Identifying Interpretable Movement Concepts for Freezing-of-Gait Detection from Multi-Scale IMU Signals](https://openreview.net/forum?id=zIwd356WGa) · 周报 7.05 分 · [决定](https://openreview.net/forum?id=zIwd356WGa&noteId=qgHT3Tbv68)

该研究针对帕金森病步态冻结（FoG）的IMU检测模型缺乏可解释性的问题，首次从多尺度信号中识别出九种人类可理解的运动概念（如步态启动、节律性双侧步态、原地颤抖等），使模型预测能够映射到直观的运动学特征。这不仅提升了FoG检测的透明度和临床可信度，也为可穿戴设备在运动障碍评估中的可解释AI设计提供了可迁移的范式，对临床转化和数字生物标志物开发具有重要价值。

**局限**　概念识别依赖于事后解释方法，其因果性尚未通过干预实验验证；且研究基于特定数据集，跨中心、跨设备泛化能力未知；临床转化价值（如对治疗决策的影响）未充分探讨。

### 泊松稀疏成分分析：一种将单试次神经群体活动解析为反映不同神经过程的因子的方法

[Poisson Sparse Component Analysis: A method to parse single-trial neural population activity into factors reflecting distinct neural processes](https://openreview.net/forum?id=L0aAEhQKo6) · 周报 7.03 分 · [决定](https://openreview.net/forum?id=L0aAEhQKo6&noteId=U1ZyrLrWHr)

该论文提出Poisson稀疏成分分析（pSCA），一种无监督方法，用于从单试次神经群体脉冲活动中解析反映不同神经过程的潜在因子。其核心创新在于同时解决两个挑战：分离混合在单个神经元中的不同信号，以及对大规模群体中的随机脉冲进行去噪。pSCA为在无约束行为下研究神经群体动力学提供了新的计算工具，有望推动系统神经科学从试次平均向单试次解析的转变。

**局限**　缺乏与现有方法（如PCA、FA、LFADS等）的全面定量比较；仅在有限数据集上验证，跨脑区、跨任务泛化性及对超参数（如稀疏度、正交性权重）的敏感性未充分探讨；计算成本与可扩展性未明确。

### 基于闭式ROI影响后验的可靠神经影像模型解释

[Reliable Neuroimaging Model Interpretation via Closed-Form ROI Influence Posteriors](https://openreview.net/forum?id=tLa5gXpUyP) · 周报 7.03 分 · [决定](https://openreview.net/forum?id=tLa5gXpUyP&noteId=Q0ROHjorRw)

该论文针对神经影像机器学习模型解释中常见的确定性重要性图不可靠问题，提出了闭式影响后验（CFIP）概率框架，能够量化每个ROI效应的稳定性。在样本量有限、队列异质和训练不确定性的现实条件下，CFIP为脑区重要性提供了可信的概率评估，有助于区分稳健的生物标志物与虚假关联。这项工作对基于ROI的脑疾病和老化研究具有重要方法学价值，提升了影像模型解释的严谨性和可重复性。

**局限**　线性化假设可能低估强非线性模型的不确定性，且验证主要基于结构MRI和fMRI的ROI级特征，对全脑体素级或纵向设计的适用性未充分展示。

### BrainNEST：面向大型EEG模型联邦持续学习的协商共享与路由记忆

[BrainNEST: Negotiated Share with Routed Memory in Federated Continual Learning of Large EEG Models](https://openreview.net/forum?id=X1WIOe5bEj) · 周报 7.03 分 · [决定](https://openreview.net/forum?id=X1WIOe5bEj&noteId=ECyUCvQDjE)

该研究首次系统探讨了预训练大规模EEG模型在联邦持续学习场景下的适应性，提出BrainNEST框架，通过证据门控知识巩固与路由记忆机制，在保护数据隐私的同时实现跨机构、跨任务的知识积累与遗忘缓解。对于神经科学领域，尤其是脑电分析与脑机接口应用，该方法为多中心协作建模和模型持续演进提供了可扩展的解决方案，兼具方法学创新与临床转化潜力。

**局限**　方法组件较多且机制耦合紧密，缺乏与简单联邦持续学习基线的充分消融和统计检验细节；真实多机构非独立同分布与通信开销场景下的可扩展性仍待验证。

### RPT：用于无数据持续脑电模型合并的结果功率传输

[RPT: Resultant-Power Transport for Data-Free Continual EEG Model Merging](https://openreview.net/forum?id=CYaKCtbwGB) · 周报 7.02 分 · [决定](https://openreview.net/forum?id=CYaKCtbwGB&noteId=WFXn896W4I)

该研究提出了一种无数据持续EEG模型合并方法（RPT），通过结果功率传输解决跨被试模型合并中的参数冲突问题，无需存储历史EEG数据即可实现知识保留。方法在隐私保护和存储效率上具有显著优势，为脑机接口和神经监测中的跨被试自适应提供了可扩展的解决方案，对临床和日常EEG应用具有重要价值。

**局限**　仅在三个EEG任务上验证，缺乏与更大规模基线或跨模态数据的比较；理论分析较浅，且未开源代码或详细消融。

### 先降维后编码：面向脑部MRI中二维基础模型的多尺度体数据降维方法

[Reduce, Then Encode: Multiscale Volumetric Reduction for 2D Foundation Models in Brain MRI](https://openreview.net/forum?id=pgcODLzF8Q) · 周报 7.01 分 · [决定](https://openreview.net/forum?id=pgcODLzF8Q&noteId=xMZOp9DP4p)

该研究提出MVR框架，通过多尺度体积降维将3D脑MRI压缩为少量2D互补成分，再输入预训练的2D基础模型，有效解决了2D编码器与3D体积数据的不匹配问题。MVR在多个脑结构分割任务上超越传统切片独立编码方法，为利用大规模2D视觉基础模型进行神经影像分析提供了高效、可扩展的途径，对推动临床脑影像的自动化分析具有重要价值。

**局限**　本质上是2D-to-3D适配中的特征预处理改进，未挑战3D基础模型范式；多数据集多以线性探测指标评估，缺乏与专用3D预训练/微调方法的系统对照，且跨模态与跨扫描仪细节验证有限。

## 核心域 · 简要提及（53 篇）

### PASF：用于睡眠分期测试时适应的持续性感知谱滤波

[PASF: Persistence-Aware Spectral Filtering for Test-Time Adaptation in Sleep Staging](https://openreview.net/forum?id=8j6mtcH7np) · 周报 6.98 分 · [决定](https://openreview.net/forum?id=8j6mtcH7np&noteId=nNR7xV4OTh)

该文提出面向生理信号（睡眠分期）的测试时谱域自适应方法，直接服务于睡眠脑电等神经信号的跨设备泛化，属于神经科学方法学。

**局限**　应用范围主要局限于睡眠分期，跨任务泛化有限；理论分析以经验观察为主，缺乏严格的泛化保证；与更复杂的测试时自适应方法相比，性能提升幅度中等。

### DeepQuest：从知识缺口到阿尔茨海默病科学发现

[DeepQuest: From Knowledge Gaps to Scientific Discovery in Alzheimer's Disease](https://openreview.net/forum?id=Qad1mUrExr) · 周报 6.98 分 · [决定](https://openreview.net/forum?id=Qad1mUrExr&noteId=hDENNJATsw)

该研究开发AI科学家框架直接应用于阿尔茨海默病研究，提出可检验假设并实验验证，属于临床与转化神经科学核心域。

**局限**　论文为ICLR 2027会议投稿且仅有预印本式摘要，缺乏同行评审与完整方法细节；95.24%的“科学发现率”依赖自定义审计标准，存在循环评估风险；所报告发现多为关联性而非机制性因果证据，且基线选择、15项比较的统计显著性和可复现性仍需全文验证。

### 超越片段级EEG重建：对比预训练与多尺度卷积Transformer用于EEG解码

[Beyond Patch-Level EEG Reconstruction: Contrastive Pretraining and Multiscale Convolutional Transformer for EEG Decoding](https://openreview.net/forum?id=S1JZfLsLID) · 周报 6.98 分 · [决定](https://openreview.net/forum?id=S1JZfLsLID&noteId=g67ko4M5BG)

该研究开发了新的EEG自监督预训练与解码方法，直接提升非侵入式脑信号解码性能，属于神经科学方法学核心。

**局限**　作为会议论文，缺乏与最新EEG基础模型的全面对比；机制分析仍以相关性为主，缺乏因果性证据；跨数据集泛化性有待进一步验证。

### 视觉脑编码模型与个体知觉相似性判断的对齐

[Alignment of visual brain encoding models with individual perceptual similarity judgments](https://openreview.net/forum?id=ug6avwOfLy) · 周报 6.98 分 · [决定](https://openreview.net/forum?id=ug6avwOfLy&noteId=2bmpHpNnlG)

该研究通过微调脑编码模型以对齐个体知觉相似性判断，直接涉及视觉脑编码、个体知觉表征及解码，属于计算神经科学核心问题。

**局限**　仅使用NSD中8名被试的100张图像相似性判断，样本量小且图像集有限；个性化相似性模型依赖于AligNet的迁移，可能引入归纳偏置；未在下游解码任务中验证微调带来的实际收益。

### NeuroAction：将脑电信号对齐到离散动作基元实现连续运动解码

[NeuroAction: Aligning EEG to Discrete Motion Primitives for Continuous Motion Decoding](https://openreview.net/forum?id=dPVQubEmwg) · 周报 6.96 分 · [决定](https://openreview.net/forum?id=dPVQubEmwg&noteId=7MvATuXs8q)

该研究直接以脑电信号解码多范式连续运动学，属于脑-机接口与神经解码方法学核心问题，对运动系统神经科学研究具有直接价值。

**局限**　证据主要来自最后会话测试协议下的重建指标，缺乏与神经生理学变量的直接联系和跨被试泛化验证；连续运动解码的绝对精度仍受EEG噪声限制。

### 归一化对称正定矩阵学习的黎曼框架

[A Riemannian Framework for Normalized SPD Matrix Learning](https://openreview.net/forum?id=LVfIUdkJ4K) · 周报 6.95 分 · [决定](https://openreview.net/forum?id=LVfIUdkJ4K&noteId=rr1tDgl5lU)

该研究提出归一化SPD矩阵的黎曼几何学习方法，直接应用于神经科学中的协方差与二阶统计建模，属于神经科学方法学核心进展。

**局限**　方法本质上是将已有标量变换推广到SPD矩阵，创新性有限；对神经科学理论的直接贡献较弱，更偏向于通用机器学习工具。

### 最小表征中认知地图的几何结构

[Geometry of Cognitive Maps in Minimal Representations](https://openreview.net/forum?id=5zAuIXvciA) · 周报 6.94 分 · [决定](https://openreview.net/forum?id=5zAuIXvciA&noteId=MvExB649ne)

该研究通过线性神经网络建模认知地图的几何结构，属于计算神经科学中关于认知地图与表征的理论研究。

**局限**　理论基于线性网络和特定正则化假设，与现实神经网络的非线性、噪声和复杂学习动力学存在差距；缺乏大规模神经生理数据的直接验证。

### AdaRelate：学习获取多尺度证据用于脑电情绪识别

[AdaRelate: Learning to Acquire Multiscale Evidence for EEG Emotion Recognition](https://openreview.net/forum?id=WR7MuVZTH0) · 周报 6.94 分 · [决定](https://openreview.net/forum?id=WR7MuVZTH0&noteId=PqwqyrJrIQ)

该研究提出面向脑电情绪识别的多尺度关系证据获取方法，直接处理神经电生理信号与情感计算，属于神经科学方法学核心问题。

**局限**　当前提升幅度仍属中等（66.81%对65.87%），且核心比较多为单数据集匹配三seed的one-shot/no-RL routing，四数据集完整系统结果与统计检验、跨被试泛化细节披露不足；本质上更接近样本自适应路由/证据选择与分层表征结合的增量式方法，尚不足以构成范式颠覆。

### Ewen：一种用于生理学解释的协变量感知脑电基础模型

[Ewen: A Covariate-Aware EEG Foundation Model for Physiological Interpretation](https://openreview.net/forum?id=KvMIeBWgq8) · 周报 6.92 分 · [决定](https://openreview.net/forum?id=KvMIeBWgq8&noteId=tsNqMpQkzg)

该研究构建协变量感知的脑电基础模型，直接服务于神经信号解码与生理学解释，属于神经科学方法学核心方向。

**局限**　仅在六个EEG基准上验证，缺乏与更强基线（如纯EEG或EEG-LLM）的全面消融；生成评估偏定性，且未在跨被试、跨任务场景下充分测试泛化性。

### SPIRE：扰动下连续多区域LFP的共享-私有表征学习

[SPIRE: Shared-Private Representation Learning for Continuous Multi-Region LFP under Perturbation](https://openreview.net/forum?id=ChOPovfJX1) · 周报 6.87 分 · [决定](https://openreview.net/forum?id=ChOPovfJX1&noteId=eDhbReBJbO)

该研究提出从多区域局部场电位中分离共享与区域特异表征的计算框架，直接服务于系统与环路神经科学的数据建模。

**局限**　真实数据证据仍限于GPi-STN配对记录，且共享/私有分离的功能性意义（非严格统计分离）需更多脑区与任务范式验证；对DBS因果机制的解读有限。

### 分段少脉冲神经元：用于可证明且高效ANN-to-SNN转换的非线性函数逼近

[Piecewise Few-Spikes Neurons: Nonlinear Function Approximation for Provable and Efficient ANN-to-SNN Conversion](https://openreview.net/forum?id=YyzpHfaFn8) · 周报 6.86 分 · [决定](https://openreview.net/forum?id=YyzpHfaFn8&noteId=lUO7TadbUO)

该研究分析脉冲神经网络转换中的非线性表示与激活分辨率问题，并提出分段少脉冲神经元模型，属于计算神经科学中脉冲神经网络的理论与建模范畴。

**局限**　实验仅在标准视觉基准上验证，缺乏神经形态硬件部署和跨任务泛化证据；理论假设可能限制实际复杂网络的适用性。

### STRUM：用于生理模态比较的二元组多模态基准

[STRUM: A Dyadic Multimodal Benchmark for Comparison of Physiological Modalities](https://openreview.net/forum?id=0eLmEWkKWY) · 周报 6.85 分 · [决定](https://openreview.net/forum?id=0eLmEWkKWY&noteId=h4Q4tG8YZj)

该基准同步采集66人33对的多模态生理信号（含EEG），为跨模态神经生理表征比较提供方法学基础设施，直接服务神经科学与计算建模研究。

**局限**　任务仅为两项连续回归且未见外部验证，基准广度与理论深度有限；EEG相对身体信号表现较弱可能受范式与目标选择影响。

### BraVista：用于多任务EEG解码的视觉语言框架

[BraVista: A Visual Language Framework for Multi-Task EEG Decoding](https://openreview.net/forum?id=ALuByLcgi0) · 周报 6.85 分 · [决定](https://openreview.net/forum?id=ALuByLcgi0&noteId=iRoYpJnrn5)

该研究开发了EEG多任务解码的视觉语言框架，直接服务于脑电信号解析与脑机接口，属于神经科学方法学核心范畴。

**局限**　仅在四个EEG数据集上评估，跨数据集、跨任务和跨被试的泛化能力仍需更广泛验证；与端到端EEG专用模型相比的性能优势未充分展示；EEG-to-image表示的选择缺乏理论指导。

### 多模态神经时间序列中行为相关神经动力学的结构化学习

[Structured Learning of Behaviorally Relevant Neural Dynamics in Multimodal Neural Time-series](https://openreview.net/forum?id=RJjgy3e1fh) · 周报 6.85 分 · [决定](https://openreview.net/forum?id=RJjgy3e1fh&noteId=AN9C4LFQOC)

该研究开发多模态神经动力学模型整合行为与多种神经信号，直接服务于脑-行为关系建模，属于计算神经科学核心。

**局限**　仅在两套公开数据集上验证，缺乏对新记录条件（如跨被试、跨任务）的泛化测试；与现有单模态潜变量模型的系统性消融比较不够充分。

### 从k空间学习：面向欠采样3D MRI的采集信息自监督预训练与标签高效分割

[Learning from K-Space: Acquisition-Informed Pretraining for Label-Efficient Segmentation from Undersampled 3D MRI](https://openreview.net/forum?id=SSc3MnQumR) · 周报 6.85 分 · [决定](https://openreview.net/forum?id=SSc3MnQumR&noteId=ljZMjHB9qa)

该研究提出基于k空间的自监督学习框架用于3D脑肿瘤分割，属于神经影像方法学，对临床神经科学和脑肿瘤诊断具有直接价值。

**局限**　仅在脑肿瘤MRI上验证，跨病灶类型、跨模态泛化性不足；依赖特定采样轨迹，实际部署时对扫描仪协议变化的鲁棒性未充分探讨。

### IESSEEG：用于更好理解婴儿癫痫性痉挛综合征的开放脑电图数据集

[IESSEEG: An Open EEG Dataset Towards Better Understanding of Infantile Epileptic Spasms Syndrome](https://openreview.net/forum?id=hphaxV0AGr) · 周报 6.84 分 · [决定](https://openreview.net/forum?id=hphaxV0AGr&noteId=FPYYv5OJi7)

该数据集与EEG基准直接面向婴儿癫痫性痉挛综合征的诊断与治疗反应预测，属于临床神经科学的核心转化研究。

**局限**　数据集仅含100名参与者，样本量有限；治疗反应预测性能仍具挑战性，且未提供外部验证；作为会议论文，方法学创新偏弱，主要贡献在于数据资源。

### 脉冲神经网络中的成对感知自对比学习

[Pair-Aware Self-Contrastive Learning in Spiking Neural Networks](https://openreview.net/forum?id=5NBFbyOBUZ) · 周报 6.82 分 · [决定](https://openreview.net/forum?id=5NBFbyOBUZ&noteId=LXaPlQa6OI)

该研究提出脉冲神经网络的新型自监督学习机制，直接关联计算神经科学中的生物合理学习与脉冲编码建模，属于核心域。

**局限**　方法本质上是SCFF的改进而非全新范式，且实验局限于基准数据集，缺乏对生物合理性或神经科学机制的深入探讨；跨架构泛化性未充分验证。

### GLANCE：神经与上下文嵌入的全局-局部对齐用于脑-语言句子检索

[GLANCE: Global–Local Alignment of Neural and Contextual Embeddings for Brain–Language Sentence Retrieval](https://openreview.net/forum?id=bVzQ1Z3T1p) · 周报 6.81 分 · [决定](https://openreview.net/forum?id=bVzQ1Z3T1p&noteId=mRpD5cqU1J)

该研究提出从sEEG神经活动解码自然语言句子的计算框架，直接面向脑-语言对齐的神经解码问题，属于神经科学方法学核心范畴。

**局限**　被试和记录规模很小（4名参与者、13段记录，且每段独立建模），完全匹配条件下100-way检索的subject-averaged Recall@10仅26.2%，距实用化仍有明显差距，跨被试泛化和基线比较的充分性有限。

### 学习用于控制神经动力学的非线性嵌入

[Learning nonlinear embeddings for control of neural dynamics](https://openreview.net/forum?id=tQl7mn9iR0) · 周报 6.79 分 · [决定](https://openreview.net/forum?id=tQl7mn9iR0&noteId=vUrX8rRsQi)

该研究直接针对神经群体动力学的建模与外部输入控制，属于计算神经科学的核心方法开发。

**局限**　验证完全基于模拟基准，缺乏真实神经记录或闭环实验验证；对高维真实神经数据的泛化能力及计算可扩展性未充分探讨。

### SpikeEEG-3D：基于脉冲神经网络的EEG三维视觉解码

[SpikeEEG-3D: Spiking Neural Networks for 3D Visual Decoding from EEG](https://openreview.net/forum?id=aiLfCzBoHV) · 周报 6.78 分 · [决定](https://openreview.net/forum?id=aiLfCzBoHV&noteId=wsBUW4GEua)

该研究开发了脉冲神经网络框架从EEG信号解码三维视觉内容，属于计算神经科学中脑机接口与神经解码的核心方法研究。

**局限**　证据高度依赖单一EEG-3D数据集和重建式指标，缺乏跨被试、跨数据集及多模态神经验证；与Neuro-3D的能耗比较和3D重建质量的可重复性、统计严谨性仍不足。

### 对抗脑电中时空维度的有害传播

[Counteracting Detrimental Propagation across Space and Time in EEG](https://openreview.net/forum?id=wsfJ3c1ZGt) · 周报 6.77 分 · [决定](https://openreview.net/forum?id=wsfJ3c1ZGt&noteId=6WteXhFLWY)

该研究提出EEG信号中任务无关噪声时空传播的抑制方法，直接服务于神经电生理信号分析，属于神经科学方法学核心问题。

**局限**　摘要未提供具体定量结果或与强基线（如EEGNet、deep learning去噪）的对比细节，且SPDE建模的生物学可解释性及跨数据集泛化性仍需验证。

### NeuroDETR：用于异步脑电事件检测的多尺度离散时空标记化

[NeuroDETR: Multiscale Discrete Spatiotemporal Tokenization for Asynchronous EEG Event Detection](https://openreview.net/forum?id=JNAe5EpbjI) · 周报 6.76 分 · [决定](https://openreview.net/forum?id=JNAe5EpbjI&noteId=lrLdPVFKXE)

该研究提出面向连续EEG异步事件检测的时空标记化框架，直接服务于脑机接口与EEG解码，属于神经科学方法学核心。

**局限**　核心组件（VQ、DETR、稀疏注意力）均为已有技术的组合创新，缺乏神经科学机制层面的新发现；跨数据集泛化及临床实用性仍需独立验证。

### BURST：生成器优先的放电计数生成与自适应离散度用于跨天神经假体校准

[BURST: Generator-First Spike-Count Generation with Adaptive Dispersion for Cross-Day Neuroprosthesis Calibration](https://openreview.net/forum?id=RzS0d7tlJP) · 周报 6.76 分 · [决定](https://openreview.net/forum?id=RzS0d7tlJP&noteId=lTNq3jvOig)

该研究针对皮层内语音解码器的跨天校准问题，提出基于生成式脉冲计数合成的方法，直接服务于神经假体与神经解码，属于神经科学方法学核心问题。

**局限**　仅在单一皮层语音数据集上验证，缺乏多数据集、多脑区及在线闭环实验的泛化证据；生成数据替代真实校准的长期稳定性未评估。

### 提高神经元功能嵌入的几何一致性

[Improving geometric consistency of neuronal functional embeddings](https://openreview.net/forum?id=1lPQ5rtf7r) · 周报 6.75 分 · [决定](https://openreview.net/forum?id=1lPQ5rtf7r&noteId=95NMieLcx2)

该研究开发了改进小鼠视觉皮层神经元功能嵌入几何一致性的计算方法，直接服务于神经科学数据分析，属于方法学核心领域。

**局限**　主要基于小鼠视觉皮层数据，缺乏跨脑区、跨物种验证；计算成本与分析复杂度较高，生物学可解释性依赖后续工作。

### DualBrain：在脑电基础模型中建模双向时空依赖关系

[DualBrain: Modeling Bidirectional Spatiotemporal Dependencies in EEG Foundation Models](https://openreview.net/forum?id=1nCeO53bQq) · 周报 6.75 分 · [决定](https://openreview.net/forum?id=1nCeO53bQq&noteId=7E69QyKIox)

该研究提出面向EEG的基础模型架构，直接服务于神经电生理信号建模与跨任务解码，属于神经科学方法学核心范畴。

**局限**　仅在TUH-EEG上预训练，未探索多数据集联合预训练；缺乏消融实验验证各组件贡献；与最新EEG基础模型的比较可能不全面；理论神经科学意义有限。

### 用于人类颅内记录紧凑时空表征的摘要标记方法

[Compact Spatiotemporal Representations via Summary Tokens for Human Intracranial Recordings](https://openreview.net/forum?id=XJM5zCwMcm) · 周报 6.75 分 · [决定](https://openreview.net/forum?id=XJM5zCwMcm&noteId=WXOfII8sB1)

该研究针对人类颅内脑电（iEEG）开发跨被试跨任务的时空表征模型，属于神经科学数据分析方法学核心工作。

**局限**　证据强度有限：任务覆盖范围、基线对比的全面性以及跨被试泛化能力未充分展示，且缺乏与神经科学理论假设的直接联系。

### SpikeWeave：跨数千时间步的脉冲自注意力

[SpikeWeave: Spiking Self-attention across Thousands of Timesteps](https://openreview.net/forum?id=NzTRW1A1Js) · 周报 6.73 分 · [决定](https://openreview.net/forum?id=NzTRW1A1Js&noteId=gcnsQqgBWx)

该研究提出利用脉冲神经元内在动力学进行长程序列建模的脉冲自注意力架构，直接属于计算神经科学中的神经形态计算与脉冲网络理论。

**局限**　实验仅在长序列建模基准上评估，缺乏与主流Transformer在同等计算预算下的直接比较，且未报告能耗的实测数据；消融实验不够全面，证据强度有限。

### 探索扩散Transformer用于多模态脑状态解码中的跨模态增强

[Exploring Diffusion Transformers for Cross-Modal Augmentation in Multimodal Brain State Decoding](https://openreview.net/forum?id=3dOXrNy9Hh) · 周报 6.72 分 · [决定](https://openreview.net/forum?id=3dOXrNy9Hh&noteId=NQEFQMqDrQ)

该研究提出跨模态扩散Transformer方法，直接应用于多模态脑状态解码（听觉注意与情绪识别），属于神经科学方法学核心进展。

**局限**　核心仍属现有多模态融合与扩散增强的交叉应用，范式突破有限；仅在两个解码任务上验证，缺乏跨数据集、跨脑状态类型及临床场景的泛化证据，与神经科学机制的直接联系较弱。

### RAGMO-Net：面向EEG的状态感知图记忆优化网络

[RAGMO-NET: REGIME-AWARE GRAPH MEMORY OPTIMIZATION NETWORK FOR EEG](https://openreview.net/forum?id=lcoqj6d9OS) · 周报 6.71 分 · [决定](https://openreview.net/forum?id=lcoqj6d9OS&noteId=ufOG5jnDie)

该研究提出用于EEG动态功能连接建模的图记忆优化网络，直接服务于脑电信号分析与脑网络表征，属于神经科学方法学范畴。

**局限**　实验证据主要基于基线对比，缺乏多模态神经科学验证（如同步fMRI或行为数据），对EEG生理意义的解释有限，且“区域感知”在真实神经数据中的有效性尚未充分证明。

### 记忆整合的时机塑造因果不确定性的表征

[Timing of memory integration shapes representations of causal uncertainty](https://openreview.net/forum?id=XFPQRE2EWA) · 周报 6.71 分 · [决定](https://openreview.net/forum?id=XFPQRE2EWA&noteId=OkLalhssGI)

该研究基于海马体计算模型（ESWM）探讨记忆整合时机对因果不确定性表征的影响，直接涉及海马体功能与认知计算，属于计算神经科学核心问题。

**局限**　纯计算模拟缺乏实证神经数据验证，且模型架构与任务设定可能限制结论的生物学普遍性。

### EXIST：面向EEG情感识别的显式引导时空监督

[EXIST: Explicit-Guided Spatiotemporal Supervision for EEG Emotion Recognition](https://openreview.net/forum?id=iHej9De1qL) · 周报 6.70 分 · [决定](https://openreview.net/forum?id=iHej9De1qL&noteId=4eZQOK2Kx2)

该研究提出EEG跨模态蒸馏与时空监督方法用于情感识别，直接面向脑电信号解码与情感神经科学，属于方法学核心域。

**局限**　仅在两个数据集上验证，缺乏跨数据集泛化测试和神经生理学机制的直接证据，且与顶刊神经科学研究的深度仍有差距。

### CLAG-SNN：用于高效脉冲三维点云识别的紧凑局部与抽象全局框架

[CLAG-SNN: Compact Local, Abstract Global for Efficient Spiking 3D Point Cloud Recognition](https://openreview.net/forum?id=QQ74GYa5tD) · 周报 6.70 分 · [决定](https://openreview.net/forum?id=QQ74GYa5tD&noteId=GPSvYHsAsq)

该研究受生物视觉层级处理机制启发，构建脉冲神经网络的计算框架用于点云识别，属于计算与理论神经科学核心范畴。

**局限**　与纯神经科学发现的直接关联较弱，生物合理性主要停留在概念启发层面，缺乏与真实神经数据的验证；实验仅限于3D点云识别任务，跨领域泛化性未知。

### Theta扫描通过向未访问区域广播信息加速认知地图学习

[Theta sweeps accelerate cognitive map learning by broadcasting information to unvisited regions](https://openreview.net/forum?id=AL9I4VjoM4) · 周报 6.65 分 · [决定](https://openreview.net/forum?id=AL9I4VjoM4&noteId=QpaU5Uthxi)

该研究构建方向-网格-位置细胞网络模型，模拟theta扫描加速认知地图学习，属于计算神经科学核心议题。

**局限**　纯计算模拟研究，缺乏直接的实验验证；模型依赖多个自由参数和简化假设，证据强度较弱，且未与现有 theta 序列文献进行充分定量对比。

### BrainMamba：用于耦合多通道时空演化的可扩展脑电基础模型

[BrainMamba: A Scalable EEG Foundation Model for Coupled Multi-Channel Spatiotemporal Evolution](https://openreview.net/forum?id=QChRzNBzza) · 周报 6.65 分 · [决定](https://openreview.net/forum?id=QChRzNBzza&noteId=PrMdBCFsY2)

该研究构建大规模脑电基础模型，直接服务于脑活动表征学习与跨任务解码，属于神经科学方法学核心。

**局限**　方法学上主要是在Mamba架构上的改进与应用，缺乏根本性理论突破；证据主要基于基准测试性能，对神经科学机制的直接解释有限；与现有EEG基础模型的比较可能受预训练数据规模和多样性影响。

### BrainBench：面向全面EEG理解的大语言模型基准测试

[BrainBench: Benchmarking Large Language Models for Comprehensive EEG Understanding](https://openreview.net/forum?id=xuuGeDYUIb) · 周报 6.65 分 · [决定](https://openreview.net/forum?id=xuuGeDYUIb&noteId=tXLUsuYXAP)

该工作构建了评估大语言模型全面理解EEG信号的基准，涉及睡眠评估与神经认知等脑科学任务，属于神经科学方法学核心范畴。

**局限**　作为基准类工作，方法学原创性有限；任务设计和评估标准可能受限于当前LLM能力，且未提供神经科学新发现或机制性见解。

### MontageFlow：蒙太奇一致的高保真双极脑电生成

[MontageFlow: Montage-Consistent High Fidelity Bipolar EEG Generation](https://openreview.net/forum?id=F3joF1TsqO) · 周报 6.64 分 · [决定](https://openreview.net/forum?id=F3joF1TsqO&noteId=b60pUAYskd)

该研究提出一种满足双极蒙太奇线性约束的脑电生成模型，直接服务于脑电数据稀缺问题，属于神经科学方法学核心。

**局限**　声称的1.6–3.0× TS-FID提升仅以单一指标为主，缺乏临床下游效用与多模态验证；精确线性恒等式约束也可通过简单后投影实现，核心方法的不可替代性未被充分证明，且生理状态向量的可解释性与跨数据集泛化性存疑。

### ReGraph："What"与"Where"双视觉通路中涌现泛化的计算解释

[ReGraph: A Computational Account of Emergent Generalization in the "What" and "Where" Dual Visual Streams](https://openreview.net/forum?id=wYnpdJ6D4c) · 周报 6.60 分 · [决定](https://openreview.net/forum?id=wYnpdJ6D4c&noteId=JqPHsEhl2d)

该研究用计算模型解释视觉腹侧/背侧通路与内嗅皮层结构-内容分离的涌现机制，直接整合神经科学实验证据与计算建模，属于计算与理论神经科学核心问题。

**局限**　证据完全来自计算模拟，缺乏与真实神经生理数据（如电生理记录、fMRI）的直接定量对比或预测验证；模型基于动作识别基准（Something-Something V2），其神经生物学合理性及向其他认知领域的推广性有待检验。

### NeuroX-EEG：基于头皮场修复的零样本EEG超分辨率重建

[NeuroX-EEG: Scalp Field Inpainting for Zero-Shot EEG Super-Resolution](https://openreview.net/forum?id=ojCFDyIsq6) · 周报 6.59 分 · [决定](https://openreview.net/forum?id=ojCFDyIsq6&noteId=CalFFRFwyF)

该研究提出零样本EEG超分辨率重建方法，直接服务于脑电信号的高密度重构，属于神经科学方法学核心范畴。

**局限**　仅在单数据集训练场景下验证，跨数据集零样本迁移未涉及；下游BCI解码提升幅度有限，且缺乏对重建信号神经生理保真度的系统评估（如源定位一致性）。

### ShortEEG-Bench：短时间窗协议下脑电基础模型的综合基准测试

[ShortEEG-Bench: A Comprehensive Benchmark for EEG Foundation Models under Short-Window Protocols](https://openreview.net/forum?id=qd6JcY55hS) · 周报 6.57 分 · [决定](https://openreview.net/forum?id=qd6JcY55hS&noteId=AtzWm4yZb8)

该研究系统构建了脑电基础模型短期时间窗下的统一基准，直接服务于脑电解码与低延迟脑机接口，属于神经科学方法学核心范畴。

**局限**　基准研究本身缺乏新方法或机制性解释，短窗设定与具体数据/任务强相关，且会议论文的同行评审严谨性尚待确认。

### 神经共变性的分解

[Partitioning Neural Co-Variability](https://openreview.net/forum?id=yL0Llp2CSU) · 周报 6.55 分 · [决定](https://openreview.net/forum?id=yL0Llp2CSU&noteId=ZALeDhJdiB)

该研究构建神经群体增益波动的统计分解模型，直接服务于神经群体编码与变异性机制的计算神经科学核心问题。

**局限**　实验验证仅基于小鼠视觉皮层Neuropixels记录，且增益协方差与活动协方差频谱错位的生物学解释尚不充分；模型假设增益协方差可分解为神经元和时间因子的Kronecker积，可能忽略更复杂的交互结构。

### 一种用于序列建模的具有分支内非线性调制的树突神经元

[A Dendritic Neuron with Intra-Branch Nonlinear Modulation for Sequence Modeling](https://openreview.net/forum?id=E0fwXNGh5P) · 周报 6.45 分 · [决定](https://openreview.net/forum?id=E0fwXNGh5P&noteId=QvjZzgoDZv)

该研究受皮层锥体树突的区室化非线性整合启发，构建树突神经元计算模型用于序列建模，属于计算神经科学核心范畴。

**局限**　生物学合理性主要基于类比而非直接实验验证；与现有树突神经元模型的消融对比不够充分；实验主要依赖基准性能，缺乏对内部机制的系统分析。

### 基于果蝇启发的脉冲神经网络的无监督稀疏扩展持续学习

[Unsupervised Sparse Expansion for Continual Learning in Fly-Inspired Spiking Networks](https://openreview.net/forum?id=Fc65UgrsSH) · 周报 6.45 分 · [决定](https://openreview.net/forum?id=Fc65UgrsSH&noteId=aSpvL8Dmpq)

该研究基于果蝇蘑菇体环路构建脉冲神经网络计算模型，探讨持续学习的神经机制，属于计算神经科学核心范畴。

**局限**　需要访问未来类别的无标签输入，这在实际持续学习场景中可能不现实；与最先进的持续学习方法缺乏全面比较；在嗅觉任务上活跃集重叠增加，表明特征分离并不一致。

### 任务条件下的指令微调多模态大模型探测：自然刺激下区域特异的脑对齐模式

[Task-conditioned probing of instruction-tuned multimodal LLMs: Region-specific brain alignment patterns under naturalistic stimuli](https://openreview.net/forum?id=iQ0n4eljPQ) · 周报 6.40 分 · [决定](https://openreview.net/forum?id=iQ0n4eljPQ&noteId=1EuC0pp4Z2)

该研究用指令微调多模态大模型表征预测自然观影时fMRI响应，直接探讨模型-脑对齐及任务条件表征，属于计算神经科学核心问题。

**局限**　关键的区域特异性任务效应未通过多重比较校正，统计证据薄弱；仅基于一个自然电影数据集，泛化性存疑；未提供因果或机制性解释。

### RIGS-EEG：基于图-谱重构与加性共参考等变性的脑电缺失通道恢复

[RIGS-EEG: Graph-Spectral Reconstruction with Additive Common-Reference Equivariance for Missing EEG Channel Recovery](https://openreview.net/forum?id=4KoN3KmndE) · 周报 6.30 分 · [决定](https://openreview.net/forum?id=4KoN3KmndE&noteId=GY4OYgq86L)

该研究提出脑电缺失通道重构的图-谱方法，直接服务于神经电生理信号处理与分析，属于神经科学方法学核心工具。

**局限**　证据主要集中于三个公开数据集、固定掩膜与单一随机种子下的重建指标和固定分类器评测，缺少跨被试、跨设备、真实缺失模式及更多随机种子的统计检验；与14个基线的比较未充分说明是否公平调参，且对下游神经科学发现或临床应用的直接验证有限。

### 层次化时空世界模型与内容自适应空间寻址

[Hierarchical Spatiotemporal World Modeling with Content-Adaptive Spatial Addressing](https://openreview.net/forum?id=eZZ1Hqm7Mi) · 周报 6.30 分 · [决定](https://openreview.net/forum?id=eZZ1Hqm7Mi&noteId=Vvy6mG2cXO)

受海马情景记忆与内嗅皮层网格细胞多周期编码启发，构建层次化时空世界模型，属计算神经科学核心的类脑记忆与空间表征建模。

**局限**　属于机制启发式架构改进而非真实神经机制发现；评测主要限于两类导航基准，缺少物理机器人、噪声漂移和多模态任务的系统验证，且与现有分层/记忆Transformer基线的公平对照及消融细节不足。

### 重新思考EEG到图像的解码：从细粒度时间编码到层次一致性设计

[Rethinking EEG-to-Image Decoding: From Fine-Grained Temporal Encoding to Hierarchy-Consistent Design](https://openreview.net/forum?id=NRggRMmx1h) · 周报 6.30 分 · [决定](https://openreview.net/forum?id=NRggRMmx1h&noteId=4spPw6YGkE)

该研究系统分析EEG到图像解码的编码器、对齐与解码阶段，揭示细粒度时间编码的关键作用，属于脑机接口与神经解码方法学核心问题。

**局限**　主要基于THINGS-EEG单一数据集，跨数据集泛化性未验证；且EEG-to-Image任务本身与真实神经科学应用仍有距离，对神经科学理论的直接贡献有限。

### SemLoop：闭合语义相关性与EEG基础模型效用之间的循环

[SemLoop: Closing the Loop Between Semantic Relevance and EEG Foundation Model Utility](https://openreview.net/forum?id=BAK1Eap6u2) · 周报 6.06 分 · [决定](https://openreview.net/forum?id=BAK1Eap6u2&noteId=944EdXYcjI)

该研究提出面向EEG基础模型的语义适配框架，直接提升神经数据建模与迁移学习能力，属于神经科学方法学核心范畴。

**局限**　本质是语义提示/适配层面的工程化改进，缺少神经机制层面的新发现；依赖LLM代理与匿名代码，跨数据集复现性和语义反馈的因果归因仍不充分。

### HB-IGCL：基于长时程心电与脑电的心脑实例-全局对比学习情绪识别

[HB-IGCL: Heart-Brain Instance-Global Contrastive Learning for Emotion Recognition using Long-duration ECG and EEG](https://openreview.net/forum?id=czygDRL3wv) · 周报 5.99 分 · [决定](https://openreview.net/forum?id=czygDRL3wv&noteId=8gM99dcwda)

该研究直接使用脑电与心电信号进行情绪识别，并提出心脑多模态对比学习方法，属于神经科学中方法学与情感神经科学的交叉核心问题。

**局限**　本质上是面向情绪识别的对比学习框架改进，未提供新的神经科学机制或生理学解释；仅在AMIGOS、DREAMER、MPED三个已有数据集上做被试独立验证，缺乏跨数据集、跨任务泛化与消融细节，且片段级情绪监督缺失这一概念问题是否被真正解决仍待更严格检验。

### 单纯复形上的小波混合模型用于神经退行性疾病脑连接组分析

[Mixture of Wavelets on Simplicial Complex for Analysis of Brain Connectome with Neurodegeneration](https://openreview.net/forum?id=WLQIFZs0pZ) · 周报 5.90 分 · [决定](https://openreview.net/forum?id=WLQIFZs0pZ&noteId=BCE31FKJsT)

该研究提出用于脑连接组（含神经退行性疾病）的谱单纯复形小波变换与多尺度专家网络，属神经影像计算方法学核心域。

**局限**　实验仅基于基准脑网络数据集，缺乏多模态验证（如影像遗传学、纵向临床数据），且未与最新GNN基线进行充分比较；对神经科学机制的解释仍较初步。

### NeurDuo-EEG：具有持久状态和显式记忆的长序列脑电基础模型

[NeurDuo-EEG: A Long-Sequence EEG Foundation Model with Persistent State and Explicit Memory](https://openreview.net/forum?id=d3k0gdclVC) · 周报 5.86 分 · [决定](https://openreview.net/forum?id=d3k0gdclVC&noteId=iJnfgIymMk)

该研究提出面向长时程连续EEG的基础模型架构，直接服务于脑电信号建模与分析，属于神经科学方法学核心进展。

**局限**　仅在5个下游任务上评估，且除癫痫检测外其他任务优势不明显；预训练数据全部来自公开数据集，缺乏对新采集数据的泛化验证；与更简单的线性状态空间基线（如S4）缺少直接消融对比。

### ACUMEN：面向自适应认知评估的决策感知多模态蒸馏

[ACUMEN: Decision-Aware Multimodal Distillation for Adaptive Cognitive Assessment](https://openreview.net/forum?id=H1HqsImpwT) · 周报 5.74 分 · [决定](https://openreview.net/forum?id=H1HqsImpwT&noteId=2XyheOWF1p)

该研究直接针对认知障碍的神经心理评估与PET/CSF/MRI多模态生物标志物整合，属于临床转化神经科学。

**局限**　测试选择策略的实际效果尚未进行实验评估，仅停留在方案描述阶段；诊断性能提升主要基于回顾性数据集，缺乏前瞻性临床验证；模态缺失和时序建模的细节未充分展开。

### 指令、推理、解码：面向EEG到文本解码的细粒度语义指令与推理

[Instruct, Reason, Decode: Fine-Grained Semantic Instruction and Reasoning for EEG-to-Text Decoding](https://openreview.net/forum?id=vnnSEgZpnD) · 周报 5.72 分 · [决定](https://openreview.net/forum?id=vnnSEgZpnD&noteId=2SSZucMGGv)

该研究开发EEG到文本的解码框架，直接涉及神经信号语义解码与脑机接口，属于计算神经科学核心方法。

**局限**　仅在ZuCo 1.0/2.0两个阅读脑电数据集上验证，受试者和任务规模有限，缺乏跨数据集、跨范式及更自然场景的泛化证据，结论对低信噪比EEG解码的普适性仍待检验。

### 能量驱动的高阶图状态演化用于脑网络分析

[Energy-Driven Higher-Order Graph State Evolution for Brain Network Analysis](https://openreview.net/forum?id=C7gKNd4S4R) · 周报 5.69 分 · [决定](https://openreview.net/forum?id=C7gKNd4S4R&noteId=F5K0OFgeWX)

该研究提出面向脑网络分析的高阶图学习方法，直接服务于脑疾病相关的脑区群体交互建模，属于神经科学方法学核心范畴。

**局限**　属于已有高阶图学习与能量模型在脑网络上的方法学进展，并非开辟新领域；实验主要局限于疾病预测基准，缺乏多模态、外部队列与纵向验证，且因子可解释性和收敛性的消融不足，与顶刊神经科学循证标准有差距。

## 域外高影响 · 简要提及（110 篇）

### ALICE：上下文内零样本互信息估计基础模型

[ALICE: In-context, Zero-shot, Mutual Information Estimation](https://openreview.net/forum?id=KNj6jBJPLF) · 周报 8.77 分 · [决定](https://openreview.net/forum?id=KNj6jBJPLF&noteId=LstcIX5XmO)

ALICE提出了一种基于基础模型的互信息估计方法，无需针对每个分布重新训练即可在少样本甚至零样本条件下获得竞争性精度。互信息是神经科学中表征信息、神经编码和脑网络连接的核心度量，但传统估计器在小样本和高维数据下偏差大。ALICE的上下文学习能力为神经电生理、功能影像等小样本场景提供了即插即用的估计工具，有望推动神经信息论分析的标准化与普及。

**局限**　仅在有限基准和三个领域展示应用，对高维、非平稳或强噪声神经数据的鲁棒性尚未充分验证；理论保证和可解释性较弱。

### 费舍尔信息量错误预测先验敏感性：曲率相关残差而非噪声所致

[Fisher information mispredicts prior sensitivity: curvature-correlated residuals, not noise](https://openreview.net/forum?id=BYfFscESp0) · 周报 8.61 分 · [决定](https://openreview.net/forum?id=BYfFscESp0&noteId=0GRqNHpP7Z)

该研究揭示了Fisher信息在预测先验敏感性时的系统性失败，并给出了基于曲率相关残差的机制解释。对于广泛使用贝叶斯逆模型（如MEG/EEG源定位、fMRI解码、计算神经科学中的参数估计）的神经科学研究者，这一发现具有直接的方法学警示意义：忽视曲率项可能导致对先验贡献的低估。论文提出的修正框架为更可靠的不确定性量化提供了理论基础。

**局限**　主要针对逆问题中的最大后验估计，对更广泛的贝叶斯推断场景（如MCMC、变分推断）的适用性未充分探讨；且修复方案依赖于近零特征方向的存在，在非病态问题中可能不适用。

### 潜在程序集：语言模型中可执行操作的因果发现与跨任务链接

[Latent Assembly: Causal Discovery and Cross-Task Linking of Executable Operations in Language Models](https://openreview.net/forum?id=P3llbp9Dr2) · 周报 8.59 分 · [决定](https://openreview.net/forum?id=P3llbp9Dr2&noteId=ke9977usup)

该研究提出一个因果框架，从语言模型中提取可执行操作并组装成新程序，通过因果变换而非物理位置识别操作，并验证操作复用。这为理解复杂神经网络的内部计算结构提供了新视角，与神经科学中环路机制解析和计算建模高度相关。其因果发现方法有望启发对生物神经网络功能模块的识别与操控。

**局限**　仅在结构化任务上验证，操作类型有限（SELECT/LOAD），在开放任务和更大模型上的可扩展性未充分证明。

### 模拟而非插值：从离散、不成对快照中恢复连续空间动力学

[Simulate, Don't Interpolate: Recovering Continuous Spatial Dynamics from Discrete, Unpaired Snapshots](https://openreview.net/forum?id=8bFFxIE314) · 周报 8.56 分 · [决定](https://openreview.net/forum?id=8bFFxIE314&noteId=Oa3UjudsLs)

该研究提出REGIS框架，从离散、非配对的时空快照中恢复连续空间动力学，通过模拟而非插值来约束解空间。这对神经科学中破坏性实验（如空间转录组、组织切片）导致的时间序列缺失问题具有重要方法学意义，为研究大脑发育、疾病进展等时空过程提供了新途径。

**局限**　方法在真实生物系统中的验证仍局限于单一数据集，且对快照时间标签的依赖和对抗训练的稳定性可能限制其在更复杂、噪声更大的神经科学场景中的泛化。

### 学习用于医学和生物图像中长度测量的折线几何

[Learning Polyline Geometry for Length Measurement in Medical & Biological Images](https://openreview.net/forum?id=2bOu5RxCkD) · 周报 8.55 分 · [决定](https://openreview.net/forum?id=2bOu5RxCkD&noteId=ApydYRPlzR)

该研究挑战了生物医学图像分析中“长度测量必须依赖分割”的常规思路，提出用多段线标注直接学习几何特征来测量长度。方法在肿瘤长轴、幼虫生长和肠绒毛高度等任务上验证，表明无需密集分割即可获得准确长度。对神经科学中轴突、树突等形态测量具有直接借鉴意义，为高效、可解释的几何量化提供了新范式。

**局限**　方法本质是面向特定几何量（主轴长度）的任务专用设计，泛化到复杂拓扑、分支结构或三维曲率等测量目标尚不明确；折线标注本身存在定义模糊与标注者间一致性风险，且与分割相比在需要区域/体积信息的下游任务中难以复用，顶刊级审稿人会追问标注成本核算的公平性与跨中心外推的鲁棒性。

### 从零演化灵巧机器人

[Evolving Dexterous Robots from Scratch](https://openreview.net/forum?id=O5IYN5whYG) · 周报 8.54 分 · [决定](https://openreview.net/forum?id=O5IYN5whYG&noteId=GGGOjP7hVq)

该研究通过进化算法从零开始生成自由形态的机器人，完成抓取、旋转和使用物体等灵巧操作，且不预设任何身体部件的存在、关节或几何形状。这一工作挑战了传统仿生设计的局限，揭示了形态与行为在进化中的协同优化，为理解生物灵巧性的涌现机制提供了计算模型。对神经科学读者而言，它提示了运动控制中形态计算的重要性，并为具身智能和神经假肢设计提供了新思路。

**局限**　全文为会议投稿且关键细节（如搜索空间规模、实物成功率、与生物操纵器的定量对比）尚未经同行评审；仿真到实物零样本迁移的鲁棒性及计算成本仍待检验，对神经科学的直接机制解释有限。

### 从缓存到信念：面向长上下文语言模型的在线概率记忆

[From Cache to Belief: Online Probabilistic Memory for Long-Context Language Models](https://openreview.net/forum?id=i3Cz8YLmVa) · 周报 8.51 分 · [决定](https://openreview.net/forum?id=i3Cz8YLmVa&noteId=ljjuYFqQpd)

该论文提出一种在线概率记忆机制，使语言模型能超越注意力窗口，对长程证据进行不确定性感知的压缩存储与更新。其核心创新在于将记忆槽从点估计升级为概率分布，从而区分“多次一致提及”与“单次弱证据”，并动态决定写入、覆盖与信任度。对神经科学读者而言，这为理解生物记忆的证据累积、置信度评估与遗忘机制提供了可计算的形式化框架，尤其适用于海马-新皮层交互中记忆巩固与提取的理论建模。

**局限**　仅在语言模型长上下文任务中验证，尚未在神经科学或生物系统实际数据中测试；高斯假设和槽位独立性可能限制对复杂依赖的建模。

### OmniSheaf：通过高效通用逼近器统一层超图网络

[OmniSheaf: Unifying Sheaf Hypergraph Networks via Efficient Universal Approximators](https://openreview.net/forum?id=mkkTktP6Y1) · 周报 8.47 分 · [决定](https://openreview.net/forum?id=mkkTktP6Y1&noteId=bBeAJjPx2e)

该研究提出OmniSheaf框架，将Sheaf超图网络推广为通用逼近器，为建模神经系统中普遍存在的多实体高阶关系（如多脑区协同、群体神经元交互）提供了更灵活且可扩展的拓扑深度学习工具。其理论保证与高效实现有望推动脑网络、连接组及多模态神经数据的表征学习，值得计算神经科学家与方法学研究者关注。

**局限**　实验主要集中在节点分类任务，对更复杂的超图任务（如动态超图、异质超图）的泛化能力尚未充分验证；实际神经科学应用案例缺失，迁移效果需进一步实证。

### CAMOS：用于多模态临床时间序列的耦合振荡状态空间模型

[CAMOS: Coupled Oscillatory State-Space Model for Multimodal Clinical Time-Series](https://openreview.net/forum?id=7LOmFpuhE9) · 周报 8.46 分 · [决定](https://openreview.net/forum?id=7LOmFpuhE9&noteId=gZQ7FJ41ys)

CAMOS针对纵向临床队列中多模态、不规则采样和广泛缺失的难题，提出耦合振荡状态空间模型。该工作从理论上证明，传统线性状态空间层若转移算子不依赖模态可用性模式，则潜在状态是可用性指示符的加性函数，从而存在表征局限；CAMOS通过使转移算子随模态可用性动态耦合，突破了这一限制。在ADNI等队列上的实验表明，该方法能有效利用不完整多模态数据，提升疾病进展预测。对神经科学而言，这为分析真实世界临床纵向数据提供了更鲁棒的计算框架，尤其适用于阿尔茨海默病等神经退行性疾病的早期识别与监测。

**局限**　评估仍局限于特定临床队列（ADNI/OASIS-3）的预测任务，缺乏对潜在生物机制的可解释性分析；模型在多模态更复杂、缺失机制非随机（MNAR）场景下的鲁棒性有待验证。

### 相关性正在破坏你的梯度下降

[Correlations Are Ruining Your Gradient Descent](https://openreview.net/forum?id=52RWGzTY5B) · 周报 8.35 分 · [决定](https://openreview.net/forum?id=52RWGzTY5B&noteId=9tnfm8bevY)

本文深入剖析了自然梯度下降中预条件子的结构，揭示了其包含的两个独立因素：梯度信号相关性与数据相关性。作者证明后者可视为基变换而非曲率修正，从而可从优化器中移除。这一发现不仅简化了优化过程，还加深了对神经网络训练动力学的理解，对计算神经科学中基于梯度的学习模型（如预测编码、脉冲网络训练）具有直接启示。

**局限**　实验验证限于卷积和残差网络，规模与任务多样性有限；与生物抑制性学习的对应尚属概念性，缺乏神经生理数据支持；对大规模训练的实际加速效果未充分展示。

### 纯潜变量高维结构方程模型的可证明学习保证

[Provable Guarantees for Learning Pure Latent High-dimensional Structural Equation Models](https://openreview.net/forum?id=OBTQhjU5At) · 周报 8.35 分 · [决定](https://openreview.net/forum?id=OBTQhjU5At&noteId=aRpYsTtiKa)

该研究提出了一种从观测数据中学习纯潜变量高维结构方程模型（SEM）的通用框架，能够在存在未观测混杂因素的情况下恢复精确的有向无环图（DAG）。传统因果发现方法通常只能恢复马尔可夫等价类或受潜变量混杂影响，而该方法通过两阶段求解器实现了对潜变量因果结构的可识别性保证。对于神经科学中常见的复杂系统（如脑网络、基因调控网络），这一方法为从高维观测数据中推断潜在因果机制提供了理论保障和实用工具，有望推动神经科学中的因果机制研究。

**局限**　方法依赖线性SEM假设和特定的两阶段估计，在非线性、非高斯或存在测量噪声的神经科学数据中的稳健性尚待检验；实验规模相对有限。

### Sudoku：通过学习生成来理解组织的空间组织

[Sudoku: Understanding Spatial Organization of Tissue by Learning to Generate](https://openreview.net/forum?id=kaRKugVrc5) · 周报 8.34 分 · [决定](https://openreview.net/forum?id=kaRKugVrc5&noteId=OfNb9GneSz)

Sudoku 提出了一种用于空间转录组学的基础模型，通过生成式预训练学习组织的空间组织规律，克服了现有方法依赖固定掩码率或人为自回归顺序的局限。该模型在细胞邻域相互作用和多细胞结构建模上具有创新性，为神经科学中解析脑组织空间架构、细胞微环境及疾病相关空间变化提供了强大的计算工具，有望推动跨尺度神经组织图谱研究。

**局限**　作者信息缺失且为会议预印/录用阶段论文，缺乏独立复现与湿实验因果验证；跨模态（如组织学图像、神经电生理）迁移性和对离散空间聚类的敏感性尚未充分评估。

### 当弱注意力沉寂：修复脉冲语言模型中语境放大的注意力失真

[When Weak Attention Goes Silent: Repairing Context-Amplified Attention Distortion in Spiking Language Models](https://openreview.net/forum?id=0zJ8SGJr0a) · 周报 8.32 分 · [决定](https://openreview.net/forum?id=0zJ8SGJr0a&noteId=uS5uHqryXd)

该研究揭示脉冲神经网络在长上下文语言任务中性能下降的机制瓶颈：post-Softmax注意力的少脉冲编码因零响应区压制了弱但集体显著的注意力概率。通过受控干预定位并修复该失真，不仅提升了SNN语言模型的长程信息利用能力，也为理解生物神经系统中稀疏编码与弱信号整合提供了计算模型。对关注脉冲编码、注意力机制和类脑计算的神经科学家具有重要参考价值。

**局限**　方法局限于转换式SNN的后Softmax阶段，未涉及脉冲训练本身；评估限于语言建模与检索任务，缺少神经科学验证或与生物脉冲机制的对照；对极长上下文（>64K）和不同编码方案的泛化性未充分展示。

### 以夜间科学强化科学构想中的智能体创造力

[Reinforcing Agentic Creativity in Scientific Ideation with Night Science](https://openreview.net/forum?id=6Fddxv0uZa) · 周报 8.30 分 · [决定](https://openreview.net/forum?id=6Fddxv0uZa&noteId=mnxKeN2HSg)

该研究提出AI Night-Scientist框架，利用强化学习教大语言模型在科学构想中模仿“夜间科学”的创造性思维，突破其低熵偏见导致的同质化输出。这项工作根植于认知科学，将创造性探索形式化为智能体的决策问题，为理解人类创造性认知的计算机制提供了新视角，也为神经科学研究中假设生成与实验设计自动化提供了潜在方法。对计算神经科学家和认知科学家而言，它架起了强化学习、认知科学与科学发现之间的桥梁。

**局限**　评估主要基于自动指标和预测引用影响，缺乏真实科研场景下由领域专家进行的大规模盲评；创意多样性的长期科学价值仍需纵向验证，且框架在神经科学等高度依赖实验验证的领域中的可迁移性尚未实证。

### 学习计算结构以实现样本高效预测

[Learning Computational Structure for Sample-Efficient Prediction](https://openreview.net/forum?id=b8O2v5N3uq) · 周报 8.30 分 · [决定](https://openreview.net/forum?id=b8O2v5N3uq&noteId=KHhbWi1nDT)

该研究通过CSFRBench基准，系统揭示了梯度训练在利用隐藏组合结构时的局限，并探索了提升样本效率的路径。对神经科学而言，这直接关联大脑如何高效学习结构化世界：组合稀疏性是许多认知与感觉计算的潜在先验，理解其可学习性有助于解释神经表征的泛化机制，并为计算神经科学中的模型设计提供理论约束。

**局限**　基准仍以合成任务为主，真实世界应用验证有限；对平坦低元组合或单高元函数目标优势不明显，且未与最先进的稀疏训练方法进行全面比较。

### RoboFoundry：面向自学习具身智能体的系统即策略进化

[RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents](https://openreview.net/forum?id=7yegfIsdbX) · 周报 8.29 分 · [决定](https://openreview.net/forum?id=7yegfIsdbX&noteId=d8X1mYrhgO)

RoboFoundry 提出将具身智能体的支撑系统整体视为可进化策略，通过诊断能力缺口并转化为持久、经过验证的系统变更，实现自我改进。这一框架超越了孤立优化记忆、技能或动作接口的传统思路，为构建能持续学习的自主智能体提供了新范式。对计算神经科学家而言，其“系统即策略”的视角与大脑通过经验重塑自身计算架构的理念高度共鸣，为理解适应性行为与具身认知提供了可计算的理论框架。

**局限**　论文依赖仿真基准和有限真实机器人部署，长期自主进化中的安全性和稳定性未充分探讨；系统更新的验证机制可能引入额外计算开销，且跨领域（如神经科学）的直接迁移证据尚缺。

### 鲁棒可操控性：分布偏移下语言模型表征的闭环H∞控制

[Robust Steerability: Closed-Loop $H_\infty$ Control of Language Model Representations Under Distribution Shift](https://openreview.net/forum?id=nV8pZSuGxZ) · 周报 8.29 分 · [决定](https://openreview.net/forum?id=nV8pZSuGxZ&noteId=0DMBCEjjb1)

该研究将神经科学中的闭环神经刺激原理迁移至语言模型激活引导，把Transformer深度方向上的激活干预建模为有限时域反馈控制问题，并利用H∞控制理论应对分布偏移下的动态失配。其核心创新在于识别层间局部动力学并量化模型失配，从而提升引导的鲁棒性。对神经科学读者而言，这项工作不仅为理解神经调控中的状态依赖干预提供了计算框架，也展示了控制论与表征工程交叉的前沿方法，有望启发更稳健的脑机接口与自适应神经刺激策略。

**局限**　方法依赖局部线性化假设，在非线性强或层间耦合复杂的场景下证书可能保守；上下文长度偏移下的增益呈模型依赖性，泛化边界尚不清晰；与神经科学的联系仍以类比和动机为主，缺乏闭环干预的实证验证。

### 余像：用于可检视多模态融合的离散适配器

[Afterimage: A Discrete Adapter for Inspectable Multimodal Fusion](https://openreview.net/forum?id=qhy3yS1iSu) · 周报 8.29 分 · [决定](https://openreview.net/forum?id=qhy3yS1iSu&noteId=I0r1gPnb2g)

该研究提出了一种可解释的多模态融合方法，通过离散适配器在融合过程中显式记录各模态特征的贡献，从而解决传统MLLMs融合过程不透明的问题。对于神经科学中日益增多的多模态数据（如fMRI-行为、电生理-影像融合），该方法提供了可审计的特征归因工具，有助于区分预测是源于融合质量还是下游解码器，提升高 stakes 场景下的模型可信度。

**局限**　仅在部分冻结MLLM与特定基座验证，离散码与基序的语义稳定性、跨模型/跨码本泛化及高维临床场景下的假阳性风险仍缺乏系统评估。

### 罕见却充分：冻结视觉表征中极端稀疏的天然支撑集

[Rare but Sufficient: Extremely Sparse Native Supports in Frozen Vision Representations](https://openreview.net/forum?id=yW1ozHEaaK) · 周报 8.20 分 · [决定](https://openreview.net/forum?id=yW1ozHEaaK&noteId=TcpxVpJRd9)

该研究挑战了“稠密表征必然冗余”的常规认知，揭示冻结视觉基础模型中存在极稀疏但性能超常的原生支持子集。通过物理移除通道并重新训练轻量分割头，证明仅保留极少数特征通道即可维持甚至超越全模型的分割表现。这一发现不仅为理解深度视觉表征的稀疏计算原理提供了新视角，也为神经影像分析中高效特征选择与模型压缩提供了可迁移的方法学框架。

**局限**　主要基于相关性搜索与解码器重训练，缺乏对稀疏支持形成机制的理论解释；实验集中于视觉任务，向神经科学等领域的直接迁移仍需验证。

### SigMI：Sigmoid对比模型估计逐点互信息

[SigMI: Sigmoid Contrastive Models Estimate Pointwise Mutual Information](https://openreview.net/forum?id=awUpfbYXXb) · 周报 8.18 分 · [决定](https://openreview.net/forum?id=awUpfbYXXb&noteId=UCJuW6THFV)

该论文揭示了Sigmoid对比模型（如SigLIP）与点互信息（PMI）之间的理论联系，为基于互信息的医学图像配准提供了新视角。神经科学中多模态数据融合（如fMRI-EEG、结构-功能连接）常依赖互信息度量，本文提出的方法有望提升配准精度与表征学习效率，对脑影像分析具有直接借鉴意义。

**局限**　应用目前局限于医学图像配准，理论假设（如采样类先验校正）在实际复杂分布下的稳健性未充分验证；合成训练数据虽减少标注需求，但可能引入模拟与真实数据间的域偏移，影响更广泛场景的适用性。

### MemTime：受海马体启发、具有演化记忆的自适应时间序列预测智能体

[MemTime: Hippocampus-Inspired Agents for Adaptive Time Series Forecasting with Evolving Memory](https://openreview.net/forum?id=ZBxXrGIRAW) · 周报 8.17 分 · [决定](https://openreview.net/forum?id=ZBxXrGIRAW&noteId=2asoj834yD)

该研究受海马记忆机制启发，构建了具有动态记忆的时间序列基础模型，实现了对分布漂移的自适应持续学习。其创新在于将海马的经验编码、选择性提取和长期巩固过程转化为可计算的记忆模块，为时间序列预测提供了新范式。对神经科学读者而言，这不仅展示了生物记忆原理在人工智能中的成功转化，也为理解海马计算功能提供了新的理论模型和验证平台。

**局限**　作为会议论文，实验主要集中于时间序列预测基准，神经科学启发的计算机制与生物海马体之间的直接对应关系验证不足；此外，记忆代谢机制在极端分布漂移下的鲁棒性仍需更多消融和理论分析。

### EurekaBench：测量智能体发现新科学洞见的能力

[EurekaBench: Measuring Agentic Ability to Discover New Scientific Insights](https://openreview.net/forum?id=AwJ9Lw5Pld) · 周报 8.16 分 · [决定](https://openreview.net/forum?id=AwJ9Lw5Pld&noteId=0fEZMx9w2p)

EurekaBench 提出了一个跨领域基准，用于衡量 AI 智能体从观测数据中迭代发现科学规律的能力，这直接呼应了神经科学中从高维神经数据提炼机制的计算需求。它可能推动自动化假设生成与模型检验，为系统神经科学和计算神经科学提供新的研究范式，值得关注其方法论启示。

**局限**　任务数量（26个）和领域覆盖仍有限，且洞见推导的评判标准可能受专家主观性影响；未涉及真实实验闭环，对神经科学复杂多变量场景的迁移性有待验证。

### 差分VLA：通过差分编码实现高效视觉-语言-动作模型推理

[Spot the Difference: Efficient VLA Inference via Differential Coding](https://openreview.net/forum?id=7NfBEUyPMS) · 周报 8.15 分 · [决定](https://openreview.net/forum?id=7NfBEUyPMS&noteId=9edlimYIjR)

该工作将通信中的差分编码与认知科学的预测编码原则相结合，提出Differential VLA框架，通过仅对参考帧运行大规模视觉-语言模型、后续帧仅编码差异，显著降低推理计算成本。其核心思想——"编码参考一次，后续只关注变化"——与大脑高效处理连续感觉输入的方式高度契合，为理解预测编码的计算优势提供了可操作的工程实现。对神经科学读者而言，这项工作不仅展示了类脑计算在机器人操控中的潜力，也为研究感觉冗余消除和注意机制提供了新的计算视角。

**局限**　方法本质是工程加速而非科学发现；在高度非平稳或快速变化场景下的鲁棒性未充分探讨，且长期依赖缓存可能引入误差累积。

### 从要旨到逐字：通过扩散先验可控地重历单张图像

[From Gist to Verbatim: the Controllable Path of One Image Through a Diffusion Prior](https://openreview.net/forum?id=geHi53AphJ) · 周报 8.15 分 · [决定](https://openreview.net/forum?id=geHi53AphJ&noteId=cbG4oJawZE)

本文从控制论视角重新审视扩散模型的记忆形成过程，揭示了从语义抽象（gist）到逐字复现（verbatim）的连续轨迹。这一框架为理解神经系统中记忆的编码、提取与抽象化提供了可计算的理论模型，尤其与海马-皮层记忆巩固和表征转换的动力学高度相关。研究不仅挑战了生成模型中“记忆即失败”的偏见，也为计算神经科学中记忆表征的层级性提供了可检验的预测。

**局限**　研究局限于图像扩散模型，未涉及更广泛的生成架构（如自回归模型）或生物记忆系统；记忆形成的训练动态分析可能受超参数和数据集偏差影响，且缺乏与神经科学记忆理论的直接实证连接。

### 防御蒸馏的黑魔法：无监督发现潜意识学习

[Defence against the dark arts of distillation: Unsupervised discovery of subliminal learning](https://openreview.net/forum?id=ONzfXsihD3) · 周报 8.15 分 · [决定](https://openreview.net/forum?id=ONzfXsihD3&noteId=lncDv2Okac)

本文虽然聚焦于语言模型中的知识蒸馏，但其核心思想——从参数更新中无监督地恢复隐藏特质——对神经科学具有直接的方法学启示。正如神经科学试图从神经活动或连接组变化中解码认知状态，该研究提供了一种从模型参数变化中检测“隐性学习”的通用框架。其利用数据间一致性假设进行无监督发现的策略，可迁移至神经表征分析、疾病模型中的表型筛查等场景，为理解复杂系统中的隐藏状态提供了新的计算视角。

**局限**　方法依赖于教师模型生成多样化数据这一前提，且在真实大规模模型和更复杂特质（如多步推理偏差）上的泛化性尚未充分验证；实验主要基于云等人2026年的合成基准，生态效度有限。

### 不同的语义编辑在视觉语言模型中汇聚于基于图像的真实性判断

[Different Semantic Edits Converge to Grounded Truth in Vision-Language Models](https://openreview.net/forum?id=QtbtZqJ1IF) · 周报 8.15 分 · [决定](https://openreview.net/forum?id=QtbtZqJ1IF&noteId=jaFyODO66F)

该研究揭示了视觉语言模型在语义编辑下如何收敛到“基于证据的真值”计算，而非依赖表面线索。通过精心设计的答案平衡四元组，作者发现早期层保留编辑特异性表征，而后期层收敛到共享真值编码。这一发现为理解人工系统中的语义组合与推理提供了新视角，并启发了对生物视觉推理中类似收敛机制的计算神经科学研究。

**局限**　主要基于自然图像基准，未涉及复杂推理或开放域场景；机制解释仍局限于相关性，缺乏对底层神经回路的深入剖析。

### 以代理式证据管理利用医学视觉-语言模型

[Harnessing Medical Visual-Language Models with Agentic Evidence Management](https://openreview.net/forum?id=rlibEtEb5W) · 周报 8.15 分 · [决定](https://openreview.net/forum?id=rlibEtEb5W&noteId=UARiJDxlux)

该研究构建了Mask-Evidence Med基准，首次系统评估医学视觉-语言智能体在获得分割掩码后是否真正有效利用证据，而非仅关注掩码质量。它分离了证据使用与分割质量，并支持同一掩码的多模态呈现，为评估多模态智能体的推理能力提供了新范式。对神经科学而言，类似方法可迁移至脑影像分析中工具使用与证据整合的评估，推动更可靠的神经影像智能体发展。

**局限**　基准规模相对较小（2.5K），且仅覆盖四种医学图像类型；TUNE 框架的通用性尚未在更广泛的神经科学或非医学视觉-语言任务中得到验证。

### TEMPUS：统一空间组学的时间建模平台

[TEMPUS: TEmporal Modeling Platform for Unified Spatial Omics](https://openreview.net/forum?id=0Fota6C73F) · 周报 8.14 分 · [决定](https://openreview.net/forum?id=0Fota6C73F&noteId=sDkFDzgJhV)

TEMPUS提出统一的空间组学时序建模平台，利用常规且低成本的组织学图像预测高成本时空转录组，实现跨时间点的基因表达空间分布推断。对神经科学而言，该框架为研究脑发育、退行性病变和损伤修复中的时空动态提供了经济高效的计算工具，并有望加速脑图谱构建和疾病机制解析。

**局限**　依赖大量H&E图像和少量空间转录组，在真实临床场景中的泛化性未充分验证；合成基准可能高估性能；模型计算复杂度随观测数量增长。

### 提升应下降：可解释性指标的训练分布控制

[What Goes Up Should Come Down: A Training-Distribution Control for Interpretability Metrics](https://openreview.net/forum?id=WlMyCip81U) · 周报 8.11 分 · [决定](https://openreview.net/forum?id=WlMyCip81U&noteId=x1N9uv4QrE)

本文虽以蛋白质语言模型为例，但揭示了可解释性研究中的一个普遍陷阱：指标的可复现性不等于其解释有效性。作者提出训练分布控制方法，证明稀疏自编码器特征的结构性度量可能被模型训练分布混淆。这对神经科学中日益增多的可解释性分析（如神经元特征归因、表征相似性）具有重要警示意义，提醒研究者在解释复杂模型时需严格区分统计稳健性与解释效度。

**局限**　核心案例局限于蛋白质语言模型的稀疏自编码器特征，向神经科学其他表征（如神经发放、fMRI模式）的迁移仍需直接验证；部分对照（如半胱氨酸指示器）可能引发该领域内关于基线合理性的争议。

### TRACE：基于稀疏证据的轨迹重建与聚类用于疾病亚型分型与分期

[TRACE: Trajectory Reconstruction and Clustering from Sparse Evidence for Disease Subtyping and Staging](https://openreview.net/forum?id=NH8Eqmd9je) · 周报 8.10 分 · [决定](https://openreview.net/forum?id=NH8Eqmd9je&noteId=2nRvUdmJia)

该研究提出TRACE框架，从稀疏、横断面为主的观测数据中重建慢性进展性疾病的异质性轨迹，同时推断个体亚型与疾病阶段。方法创新在于解耦疾病阶段与亚型异质性，并具备良好的可扩展性。对神经科学而言，这为阿尔茨海默病、帕金森病等神经退行性疾病的亚型分型和分期提供了强有力的计算工具，有助于早期诊断和个性化治疗策略的制定。

**局限**　属于方法学论文，实证主要依赖半模拟MRI数据和标准神经退行性疾病数据集，缺乏前瞻性多队列验证，且与经典混合效应/轨迹模型的系统对比和理论可识别性分析有限。

### Partita：基于层次化监督的多粒度可提示3D分割

[Partita: Multi-Granularity Promptable 3D Segmentation from Hierarchical Supervision](https://openreview.net/forum?id=tJlKjJymx9) · 周报 8.09 分 · [决定](https://openreview.net/forum?id=tJlKjJymx9&noteId=8kG59of2xg)

Partita 提出了一种多粒度可提示3D分割模型，通过层级监督学习从单次点击中预测不同粒度的目标，并支持交互式细化。其核心创新在于利用视觉语言模型自动构建嵌套的部件层级标注，解决了单粒度标注限制候选覆盖和目标多样性的问题。对神经科学而言，该技术可应用于脑区、神经元和突触等跨尺度结构的分割，提升神经影像分析的灵活性和精度，为连接组学和脑图谱构建提供新工具。

**局限**　自动标注管线依赖VLM递归分组与纠错，层级标签的噪声与错误传播未充分量化；实验集中于部件级基准，向神经科学真实成像（如连接组、脑区亚结构）的泛化与生物合理性验证不足。

### 用于单细胞时空动态的水平流匹配

[Horizontal Flow Matching for Single-Cell Spatiotemporal Dynamics](https://openreview.net/forum?id=qeTdV8fQ4T) · 周报 8.08 分 · [决定](https://openreview.net/forum?id=qeTdV8fQ4T&noteId=oq1V9XVsW4)

该工作提出横向流匹配框架，从空间转录组快照中学习细胞时空动态，通过连续性-反应方程将共享刚体运动从推断中解耦，避免切片旋转或平移被误读为细胞迁移。方法具有严格的数学基础，能同时估计组织构架、分子状态和细胞丰度的变化，为神经科学中脑发育、损伤修复等时空过程的研究提供了新的计算工具。

**局限**　方法依赖理想种群假设下的解析目标，在真实生物数据中噪声、缺失和细胞异质性可能影响性能；仅在四个生物时间课程上验证，泛化性待进一步检验。

### YoCausal：视频生成距离世界模型还有多远？因果性视角

[YoCausal: How Far is Video Generation from World Model? A Causality Perspective](https://openreview.net/forum?id=zYaFU7hzKq) · 周报 8.05 分 · [决定](https://openreview.net/forum?id=zYaFU7hzKq&noteId=YRxj4si1Z1)

YoCausal 将认知科学中的违反预期范式引入视频扩散模型的因果理解评估，通过时间反转真实视频构建自然反事实样本，提出可扩展的基准。其逆向惊讶指数等指标量化了模型对时间箭头的感知，为检验 AI 是否真正理解因果提供了新视角。对神经科学读者而言，该研究不仅揭示了当前生成模型在物理因果推理上的局限，也为理解生物认知中的因果推断机制提供了可计算的理论框架和评估工具。

**局限**　基准仍局限于视频生成模型，未涉及具身交互；VLM分层可能引入额外偏差；因果认知的评估维度较单一，且未与神经科学实验直接对照。

### 当树结构不够时：用自适应图稀疏自编码器学习混合拓扑特征图

[When Trees Are Not Enough: Learning Mixed-Topology Feature Graphs with Adaptive Graph Sparse Autoencoders](https://openreview.net/forum?id=CDnkuVs7ki) · 周报 8.04 分 · [决定](https://openreview.net/forum?id=CDnkuVs7ki&noteId=tRVTBqchO7)

该研究提出自适应图稀疏自编码器（AG-SAE），突破现有结构化SAE仅能学习树状或森林结构的限制，允许每个特征拥有零个、一个或多个父节点，并通过竞争完整父集假设从数据中自动选择最优结构。这一方法不仅提升了特征间关系恢复的可靠性，还为神经科学中高维数据的可解释性分析提供了新工具——例如用于解析神经群体编码中的多父级层级或混合拓扑关系。其结构引导的训练范式有望推动神经科学领域对复杂表征结构的发现与验证。

**局限**　目前主要在玩具模型和LLM激活上验证，尚未在真实神经科学数据（如电生理、钙成像）中检验其迁移性；计算复杂度可能随特征数量增长，且拓扑恢复的可靠性依赖超参数设置。

### SIGCell：用于可迁移细胞术集合编码器的细胞令牌草图各向同性高斯化

[SIGCell: Sketched Isotropic Gaussianization of Cell Tokens for Transferable Cytometry Set Encoder](https://openreview.net/forum?id=NWJi0waxCm) · 周报 8.04 分 · [决定](https://openreview.net/forum?id=NWJi0waxCm&noteId=y2r9zjG6j2)

该研究针对流式细胞术数据跨机构异质性导致的模型迁移难题，提出SIGCell框架，通过各向同性高斯化与草图化细胞token表示，实现无需微调的冻结编码器跨机构迁移。对神经科学读者而言，其核心价值在于为高维单细胞数据提供了一种可迁移的表征学习方法，有望启发神经免疫学、脑脊液免疫 profiling 等领域的跨中心数据分析与模型复用。

**局限**　方法主要针对流式细胞术数据，其核心思想在其他模态（如单细胞RNA-seq、空间转录组）上的普适性尚未验证；且跨机构评估仍限于有限的数据集和标记面板，对更异质的临床场景泛化能力有待进一步检验。

### Hi-Cell：面向单细胞Hi-C数据的细胞级基础模型

[Hi-Cell: A Cell-Level Foundation Model for Single-Cell Hi-C Data](https://openreview.net/forum?id=NzGStHovb6) · 周报 8.02 分 · [决定](https://openreview.net/forum?id=NzGStHovb6&noteId=asQwFnP6gv)

Hi-Cell是首个针对单细胞Hi-C数据的大规模预训练基础模型，基于32万单细胞和357个bulk Hi-C数据集构建。该模型将每个细胞表示为分层的“细胞句子”，有效处理了scHi-C的高维、稀疏和多尺度接触模式。对于神经科学，该框架为研究脑发育、神经疾病中三维基因组组织提供了强大工具，有望推动从基因组结构到神经功能连接的跨尺度理解。

**局限**　模型依赖大规模预训练数据，对非人类物种或罕见细胞类型的泛化性未充分验证；计算资源需求高，且接触补全的生物学解释仍待深入。

### 共享以推断：学习可复用的响应组件用于单细胞扰动预测

[Share to Extrapolate: Learning Reusable Response Components for Single-Cell Perturbation Prediction](https://openreview.net/forum?id=aKhOOCL7ZQ) · 周报 8.00 分 · [决定](https://openreview.net/forum?id=aKhOOCL7ZQ&noteId=pCqd9YSUPP)

该研究针对单细胞扰动预测中未见扰动泛化的核心难题，提出“共享以推断”框架，通过学习可复用的响应组件来约束未观测条件下的预测。这不仅提升了模型在分布外扰动上的泛化能力，也为神经科学中解析基因扰动如何影响细胞类型特异性转录组提供了新思路，尤其适用于研究神经发育与疾病相关基因的功能。

**局限**　仅在三个公开数据集上验证，对更复杂扰动类型（如组合扰动、时间序列）和跨细胞类型泛化能力仍需更多实证；图路由依赖先验基因图质量，可能引入偏差。

### 基于视觉示范的上下文分割一切模型

[Segment Anything In-Context via Visual Demonstrations](https://openreview.net/forum?id=AzPpBFMquF) · 周报 8.00 分 · [决定](https://openreview.net/forum?id=AzPpBFMquF&noteId=MabfOP28aZ)

SAYD提出了一种基于视觉演示的上下文分割基础模型，无需语言指令即可泛化到新分割任务。其核心在于建立提示图像与查询图像间的视觉对应关系，这为神经科学中复杂的图像分割问题（如电镜连接组、钙成像ROI提取、组织学切片分析）提供了强大的少样本解决方案，有望显著减少标注负担并提升分析可重复性。

**局限**　依赖提示图像及其掩码的质量，对提示的敏感性和在极端域偏移下的鲁棒性未充分讨论；与语言引导方法的互补性有待探索。

### DART：基于文本的解剖结构修复扩散模型

[DART: Diffusion for Anatomical Repair with Text](https://openreview.net/forum?id=kfVEuGOc3U) · 周报 8.00 分 · [决定](https://openreview.net/forum?id=kfVEuGOc3U&noteId=2iGiSDZ54t)

DART利用扩散模型和文本提示学习共享的解剖形状表示，能够纠正分割中不合理的形状错误（如断裂血管、碎片化腺体），且无需额外体素级标注即可泛化到新类别和成像模态。对神经科学而言，该技术可提升脑区、血管和神经纤维分割的解剖合理性，为脑图谱构建和病变分析提供更可靠的工具。

**局限**　方法依赖初始分割概率的质量，且文本描述的覆盖度和准确性可能限制其在复杂或罕见解剖变异上的表现；尚未在神经科学等跨领域数据上验证。

### 在空间与时间中视觉化思考：面向视频分割的接地推理

[Think Visually Across Space and Time: Grounded Reasoning for Video Segmentation](https://openreview.net/forum?id=ARjCWHgWyr) · 周报 7.99 分 · [决定](https://openreview.net/forum?id=ARjCWHgWyr&noteId=MpHbgStCTW)

该研究提出TCoVP框架，将链式推理从纯文本扩展到时空视觉基元，解决了视频推理分割中的“视频参考鸿沟”，实现了对空间关系和时间事件的显式建模。这一进展对神经科学具有双重意义：一方面为理解大脑如何组织跨时空的视觉推理提供了可计算的理论类比，另一方面其视频基元化方法可直接迁移至行为分析和神经影像时序数据的分割与事件检测，助力从复杂动态场景中提取可解释的神经计算特征。

**局限**　属于视频理解与分割的算法改进，虽具方法迁移潜力，但尚未直接触及神经科学核心问题；评测局限于VRS基准，跨领域泛化与理论深度有待检验。

### 连续记忆机器

[Continuous Memory Machines](https://openreview.net/forum?id=cKscm6ONRj) · 周报 7.97 分 · [决定](https://openreview.net/forum?id=cKscm6ONRj&noteId=gjXRED3cQC)

该研究提出连续记忆机（CMM），通过矩阵值短时与长时记忆状态分离加工与存储，解决了传统RNN中单向量状态的信息瓶颈。其设计模拟了生物神经系统在快速神经元处理与长期保持之间的平衡，为理解大脑多时间尺度记忆机制提供了可计算的理论框架，并可能启发新型神经形态计算架构。

**局限**　作为会议论文缺乏与生物神经环路尺度的直接对应验证，且与现有记忆增强架构（如记忆Transformer、状态空间模型）的对比深度和跨任务稳健性仍待检验。

### 大语言模型中的奖励估值：快感缺失的因果诱导

[Reward Valuation in Large Language Models: Causal Induction of Anhedonia](https://openreview.net/forum?id=MvcB9Q9RUr) · 周报 7.96 分 · [决定](https://openreview.net/forum?id=MvcB9Q9RUr&noteId=S7pMDoqprV)

该研究利用临床快感缺失评估工具，在大型语言模型中因果诱导出类似抑郁的快感缺失行为，并机制性地关联到伏隔核与多巴胺奖励系统。它首次将计算模型与临床神经科学测试结合，为奖励评估的机制研究提供了可干预的模拟框架，对理解情感障碍的因果环路具有启发意义。

**局限**　核心主张依赖模型单元与NAc脑记录的预测性对应，但缺乏直接的神经生物学验证；扰动效应的特异性（是否仅影响奖赏动机而非其他认知功能）需更多对照实验支持；临床量表在AI上的适用性尚存争议。

### 基于开放式对话目标推断的灵活智能体对齐

[Flexible Agent Alignment with Goal Inference from Open-Ended Dialog](https://openreview.net/forum?id=Kz2rjtnKgO) · 周报 7.95 分 · [决定](https://openreview.net/forum?id=Kz2rjtnKgO&noteId=8YIwrXKXb4)

本文提出开放宇宙辅助游戏框架，将人类偏好建模为随对话动态更新的自然语言分布，突破了传统辅助游戏预设固定偏好的局限。其核心在于目标推断与偏好构建的在线计算，与认知科学中偏好构建理论深度契合。对神经科学读者而言，该工作为研究真实社交互动中的目标推断与决策提供了可计算的形式化工具，并为构建更自然的人机协作范式奠定了理论基础。

**局限**　在传统多轮偏好基准上增益有限，表明其价值依赖于智能体行为能影响对话进程；且实验主要基于模拟用户，真实场景泛化性有待验证。

### WorldRoPE：面向多视角注意力的概率世界中心旋转嵌入

[WorldRoPE: Probabilistic World-Centric Rotary Embedding for Multi-View Attention](https://openreview.net/forum?id=lDfs80UfAL) · 周报 7.95 分 · [决定](https://openreview.net/forum?id=lDfs80UfAL&noteId=kLJwTCHmBn)

WorldRoPE 针对多视角 Transformer 中因各视图独立坐标导致的跨视图对应难题，提出了一种概率化的世界中心旋转位置编码。该方法将每个图像块反投影为共享世界坐标系中的体积高斯基元，从而在注意力计算中融入几何一致性。对神经科学而言，这为多视角神经影像（如多平面钙成像、多电极阵列记录）的跨视图对齐与融合提供了新的计算思路，有望提升大规模多模态数据的表征学习能力。

**局限**　实验仅限于合成或标准多视角基准（如新视角合成、深度估计），缺乏真实复杂场景（如遮挡、动态、噪声）的验证；计算开销（每层高斯原语投影与协方差衰减）未充分量化；与神经科学的相关性较弱。

### 非凸PnP逆问题中基于MAP收敛性的去噪方法

[MAP-convergent Denoising in Nonconvex PnP for Inverse Problems](https://openreview.net/forum?id=oCU9ruJAG4) · 周报 7.95 分 · [决定](https://openreview.net/forum?id=oCU9ruJAG4&noteId=xNuukBRSxn)

本文针对Plug-and-Play框架中score-based生成模型作为先验时，其退火特性与MAP估计理论联系困难的问题，提出了一种新的非凸PnP去噪方法。该方法有望提升逆问题求解的效率和稳定性，对神经科学中基于扩散先验的脑图像重建（如fMRI、PET、电镜连接组）具有直接的方法学价值。

**局限**　理论保证依赖若干正则性和步长条件，对实际高维成像中最优退火调度与失配权衡的实证指导仍有限；实验主要在标准逆问题基准上，缺少与神经科学数据分布相关的验证。

### 无需模拟的群体动力学学习：Wasserstein拉格朗日残差法

[Simulation-Free Learning of Population Dynamics with Wasserstein Lagrangian Residuals](https://openreview.net/forum?id=Z7CFYLw8Xa) · 周报 7.95 分 · [决定](https://openreview.net/forum?id=Z7CFYLw8Xa&noteId=GXa8LIMkAC)

该研究提出了一种无需数值模拟的Wasserstein拉格朗日残差学习方法（Double-Stitch），用于从非配对快照中学习概率分布的演化动力学。传统Wasserstein梯度流无法描述保守或周期性动力学，而拉格朗日力学虽能涵盖但需昂贵的模拟训练。Double-Stitch通过数学重构实现了高效学习，为神经科学中群体活动（如神经元集群放电解码）的动力学建模提供了新工具，尤其适用于分析具有周期性或保守特性的神经过程（如振荡、工作记忆维持）。其计算效率的提升有望推动大规模神经数据（如钙成像、电生理）的动力学反演与预测。

**局限**　方法依赖于特定变分原理的假设，对更复杂的非保守或随机动力学系统的适用性未充分探讨；实验数据规模有限，尚未在大规模真实神经科学数据（如神经群体记录）上展示。

### SplitJEPA：无需重建的不变与变异潜在世界学习

[SplitJEPA: Learning Invariant and Variant Latent Worlds without Reconstruction](https://openreview.net/forum?id=iyVXG91BzC) · 周报 7.91 分 · [决定](https://openreview.net/forum?id=iyVXG91BzC&noteId=OLw2nRxB8X)

SplitJEPA提出了一种无需重建的联合嵌入预测架构，将潜在状态分解为跨观测共享的不变因子和随观测变化的变异因子。该工作为理解大脑如何在不依赖感觉重建的情况下形成解耦表征提供了可计算的理论框架，并暗示了类似机制可能支撑认知地图的灵活构建与迁移。

**局限**　理论依赖线性高斯假设和满秩条件，实际非线性、非平稳场景下的保证有限；实验限于合成系统和简单机器人操作，尚未在真实高维神经科学数据（如多脑区电生理）中验证。

### 贝尔曼共形推断：校准时间序列的预测区间

[Bellman conformal inference: Calibrating prediction intervals for time series](https://openreview.net/forum?id=7WibQaet8v) · 周报 7.90 分 · [决定](https://openreview.net/forum?id=7WibQaet8v&noteId=JVIM0voH0x)

该研究提出Bellman共形推断（BCI），一种适用于任意时间序列预测模型的校准预测区间框架。BCI通过动态规划求解一维随机控制问题，显式优化区间长度，并在分布偏移和时间依赖下保证长期覆盖。对于神经科学中广泛存在的时序数据（如电生理记录、行为轨迹、fMRI时间序列），BCI提供了一种模型无关的不确定性量化工具，有望提升神经解码和脑机接口的可靠性。

**局限**　主要针对时间序列预测校准，对神经科学中常见的观测噪声大、非平稳且样本有限的数据集，实际覆盖性能与区间紧缩程度仍需验证；与神经科学核心问题（如神经编码、环路机制）的直接关联较弱。

### 面向开放式视觉科学发现的稀疏自编码器方法

[Towards Open-Ended Visual Scientific Discovery with Sparse Autoencoders](https://openreview.net/forum?id=PoyvfwetNP) · 周报 7.90 分 · [决定](https://openreview.net/forum?id=PoyvfwetNP&noteId=SBJvO8SYkv)

该研究提出利用稀疏自编码器（SAE）从视觉基础模型中无监督地提取可解释的视觉特征，为开放式的科学发现提供了新工具。神经科学中，高维神经活动数据的表征解析常受限于预设概念，SAE方法可启发无偏的特征发现，助力探索未知的神经编码模式。其方法学价值在于将可解释AI技术迁移至神经数据分析，推动假设生成而非仅验证。

**局限**　所有实验均为概念再发现（rediscovery），尚未实现真正未知科学现象的前瞻性发现；启发式排序依赖人工设计的统计量（如Mann-Whitney U），可能引入归纳偏置；规模与领域覆盖仍有限。

### ShapeMind：原生3D语义结构化资产的理解与生成

[ShapeMind: Native 3D Understanding and Generation of Semantically Structured 3D Assets](https://openreview.net/forum?id=tg3RLps4il) · 周报 7.90 分 · [决定](https://openreview.net/forum?id=tg3RLps4il&noteId=uJiK9Fn9kU)

ShapeMind 提出了一种结合视觉语言模型与语义部件生成的 3D 资产创建框架，能够生成具有明确语义部件和运动学结构的低多边形网格。尽管并非神经科学实验研究，但其“先思考后生成”的范式与大脑从视觉感知到结构化动作规划的层级处理高度呼应，为具身模拟、虚拟行为实验和神经科学研究中的刺激生成提供了可扩展的工具。

**局限**　主要面向低模和部件级结构，对高保真、复杂拓扑或动态场景的泛化能力未充分验证；且作为会议论文，实验与消融的全面性可能受篇幅限制，对神经科学等领域的直接迁移尚需实证。

### 超越图注：面向生物医学多模态持续预训练的上下文锚定重建

[Beyond Captions: Context-Grounded Reconstruction for Biomedical Multimodal Continued Pretraining](https://openreview.net/forum?id=LRxVjdFXTa) · 周报 7.89 分 · [决定](https://openreview.net/forum?id=LRxVjdFXTa&noteId=Pj7n4qzoYR)

本文提出“上下文接地重建”框架，将生物医学文献中的图表与正文论述重新关联，构建指代连贯的交错图文语料，克服了传统图-文对丢失语境的问题。对于依赖大规模文献挖掘的神经科学研究者，该方法能提升多模态模型对复杂科学图表的理解能力，为自动化知识发现提供更可靠的语料基础。

**局限**　性能提升幅度相对温和（医疗平均+1.46分），且评估主要依赖下游基准，对神经科学等跨领域迁移的实证仍有限；方法对PubMed Central的依赖可能限制泛化。

### M-WAM：以运动为中心的世界-动作模型

[M-WAM: Motion-Centric World Action Model](https://openreview.net/forum?id=trkUmQKK4W) · 周报 7.89 分 · [决定](https://openreview.net/forum?id=trkUmQKK4W&noteId=gt7ZfRzaqy)

M-WAM提出以密集3D场景运动作为动作学习的监督目标，替代传统以视觉外观为主的预测目标，并在机器人控制任务中验证了其有效性。该方法将像素对齐的3D点轨迹组织为运动图，利用预训练图像生成骨干进行建模，并通过运动与动作目标的联合优化提升策略学习。对神经科学读者而言，这项工作为理解大脑如何通过预测自身运动后果来指导行为提供了计算框架，并强调了运动信息在感觉-运动整合中的核心地位，为研究预测编码和动作感知耦合提供了可借鉴的模型。

**局限**　仅在有限基准（RoboTwin、LIBERO-Plus及三个真实任务）上验证，缺乏跨embodiment和复杂动态环境的泛化证据；与神经科学等领域的直接关联尚未展示。

### 超越基因计数：从单个分子中自监督学习细胞表征

[Beyond Gene Counts: Self-Supervised Cell Representations from Individual Molecules](https://openreview.net/forum?id=8NNPhweH0D) · 周报 7.88 分 · [决定](https://openreview.net/forum?id=8NNPhweH0D&noteId=CUmYkZ4IuM)

该研究提出了一种自监督学习框架，直接从单分子空间转录组数据中学习细胞表征，突破了传统基因计数向量的局限，保留了转录本的亚细胞空间组织信息。对于神经科学而言，神经元和胶质细胞的转录本亚细胞定位（如树突、轴突、突触附近）与功能高度相关，该方法为研究神经细胞类型多样性、极性及局部翻译提供了新的计算工具。

**局限**　验证主要依赖重采样自已知定位程序的合成基准，真实数据上的真实亚细胞ground truth仍然缺失，模型在噪声、不完全检测和跨平台泛化上的鲁棒性尚待更充分的实证；作为会议论文，与Nature/Science级实验验证尚有距离。

### 图谱已在其中：从预训练扩散模型中恢复群体模板

[Atlases Are Already Inside: Recovering Population Templates from Pretrained Diffusion Models](https://openreview.net/forum?id=tj74nTn0z5) · 周报 7.86 分 · [决定](https://openreview.net/forum?id=tj74nTn0z5&noteId=ZT0c2rEEoD)

本文提出一种无需重新训练的推理采样器，能从预训练扩散模型中直接提取群体中心解剖结构（内在图谱）。该方法避免了形变配准，单次推理即可获得群体模板，在脑影像等多领域适用。对神经科学而言，这为快速构建脑图谱提供了全新途径，尤其适合数据稀缺或新模态场景，有望推动群体水平脑模板的自动化生成。

**局限**　目前仅在相对受限的模态上验证，缺乏对复杂病理亚群或高维异质群体的鲁棒性评估；内在图谱的生物学可解释性及与临床标准的对齐仍需深入。

### 心电图基础模型的预训练策略与缩放：一项系统性研究

[Pretraining Strategies and Scaling for ECG Foundation Models: A Systematic Study](https://openreview.net/forum?id=sijfRmQcmw) · 周报 7.85 分 · [决定](https://openreview.net/forum?id=sijfRmQcmw&noteId=xq87icRfc3)

该研究系统比较了五种对比与非对比自监督目标在ECG基础模型预训练中的表现，并刻画了预训练数据规模与模型性能的缩放规律。对神经科学读者而言，它提供了生理时序基础模型预训练的“同条件对照”范式，可直接迁移到EEG、LFP、钙成像等神经时间序列的表征学习与规模决策，是评估表征质量与数据扩展收益的实用方法参考。

**局限**　仅限ECG单一生理信号且依赖公开数据；全微调下大尺度下游增益衰减的机制未深入解析，S4优越性结论对更广生理信号与临床任务的泛化仍需外部验证。

### 逐素数启动：涌现模块性的参照框架

[Prime by Prime: A Reference for Emergent Modularity](https://openreview.net/forum?id=ho6cqpAPCt) · 周报 7.84 分 · [决定](https://openreview.net/forum?id=ho6cqpAPCt&noteId=z5ZtILpUai)

该研究以Transformer在数论任务（模加与模乘）上的学习为模型，揭示了模块化组织涌现的关键因素：子任务的可分解性与表征的独立性。通过素数分解提供天然的子任务结构，作者证明网络能自发学习到模块化表征，为理解大脑功能模块化的发展与学习机制提供了可计算的理论框架。对神经科学读者而言，这项工作将认知模块性的抽象概念转化为可检验的计算原则，并提示了任务结构如何塑造表征几何。

**局限**　研究局限于合成算术任务，模块化组织向自然语言、视觉等真实复杂任务的推广性未知；任务设计高度依赖数论预先分解，与现实世界中子任务边界模糊的情况存在差距。

### 圆形拓扑变换：具有完备性的几何手性

[Circular Topological Transforms: Geometric Chirality with Completeness](https://openreview.net/forum?id=Wmk4ndQCrN) · 周报 7.84 分 · [决定](https://openreview.net/forum?id=Wmk4ndQCrN&noteId=QvScxx95Mp)

该研究提出了圆形拓扑变换（CTT），首次在几何图表示中同时实现SE(n)完备性与手性感知，解决了现有方法无法兼顾全局不变性与镜像区分的难题。对于神经科学，这一框架为分析具有手性特征的神经结构（如分子构象、连接组几何）提供了严谨的数学工具，有望提升脑网络表征的判别力与可解释性。

**局限**　方法依赖于形状类存在等变框架（equivariant frame）的假设，对无框架或框架不唯一的几何对象适用性受限；此外，评估主要集中于分子构象的手性检索，在更广泛的神经科学数据（如脑网络、神经元形态）上的泛化能力尚未验证。

### FoMo：用于运动追踪的生成式4D变形模型

[FoMo: Generative 4D Morphing for Motion Tracking](https://openreview.net/forum?id=YK8lGF8TfQ) · 周报 7.80 分 · [决定](https://openreview.net/forum?id=YK8lGF8TfQ&noteId=39o0abmIor)

FoMo 提出了一种基于流匹配的生成式4D网格变形模型，能够从单目视频中精确追踪已知网格的顶点轨迹。其双几何架构有效解决了噪声到顶点传输的歧义问题，在网格追踪和骨骼追踪任务上均优于专用方法。对于神经科学中的动物行为分析，该技术有望实现低成本、高精度的无标记3D运动捕捉，推动行为学研究的自动化与精细化。

**局限**　当前摘要未报告在噪声、遮挡严重或快速非刚性形变场景下的定量鲁棒性，且对计算资源的需求与实时性未说明；跨领域迁移至神经科学行为分析仍需验证。

### SpikeHENA：用于免训练大语言模型到脉冲神经网络转换的脉冲混合编码与非线性近似

[SpikeHENA: Spiking Hybrid Encoding and Nonlinear Approximation for Training-Free LLM-to-SNN Conversion](https://openreview.net/forum?id=3useo7znsf) · 周报 7.78 分 · [决定](https://openreview.net/forum?id=3useo7znsf&noteId=mHgxQ2tETW)

该研究提出SpikeHENA框架，实现了预训练大语言模型到脉冲神经网络的无训练转换，通过混合编码与非线性逼近解决了Softmax、RMSNorm等关键操作在脉冲域难以高保真实现的瓶颈。对神经科学读者而言，这不仅展示了脉冲计算在复杂认知任务上的可行性，也为理解大脑稀疏编码与能量高效计算提供了可借鉴的工程模型。

**局限**　实验仅涵盖零样本准确率和困惑度，缺乏对推理速度、硬件部署可行性和更广泛任务（如生成、推理）的评估；与前沿SNN转换方法（如基于校准或微调的方法）的全面比较不足。

### 摊销搜索空间上的贝叶斯优化

[Bayesian optimization on amortized search space](https://openreview.net/forum?id=7CJ9zfBspD) · 周报 7.75 分 · [决定](https://openreview.net/forum?id=7CJ9zfBspD&noteId=SuIwoQxJlD)

该研究提出了一种利用可微机制模拟器的摊销逆映射来约束贝叶斯优化搜索空间的新框架，并给出了近似偏差与信息增益的理论刻画。对于神经科学中常见的系统辨识、实验参数优化和计算模型拟合等问题，该方法能有效利用问题的低内在维度，提升高维黑箱优化的效率，具有广泛的方法学迁移价值。

**局限**　模拟器误设下的性能保证主要基于数值模拟，缺乏实际临床试验验证；理论假设（如几何和GP假设）较强，在复杂神经科学优化问题中的适用边界尚需探索。

### 从全局到密集表征收敛：共享语义几何简化视觉-语言连接

[From Global to Dense Representational Convergence: Shared Semantic Geometry Simplifies Vision-Language Connection](https://openreview.net/forum?id=3NfPliAAFN) · 周报 7.73 分 · [决定](https://openreview.net/forum?id=3NfPliAAFN&noteId=xkOKVDzeY4)

该研究揭示视觉与语言模型在稠密视觉表征层面也自发涌现相似的语义几何结构，超越了传统的全局嵌入分析。这一发现不仅为理解跨模态表征收敛提供了新证据，更对神经科学中关于语义表征如何在不同系统间对齐的探讨具有启发意义。其方法学框架（基于像素级标注的稠密表征分析）可迁移至神经科学群体编码研究，帮助解析大脑如何组织复杂概念空间。

**局限**　分析主要基于相关性而非因果干预，未揭示对齐产生的机制；评测限于特定模型家族和数据集，结论的普适性需进一步验证。

### 将多模态患者证据与生物医学知识图谱对齐以用于临床大语言模型

[Aligning Multimodal Patient Evidence with Biomedical Knowledge Graphs for Clinical LLMs](https://openreview.net/forum?id=0PMR7eHERh) · 周报 7.70 分 · [决定](https://openreview.net/forum?id=0PMR7eHERh&noteId=lFvEfbvbWU)

MM-KG通过将患者多模态证据（EHR文本、影像、基因组等）与生物医学知识图谱显式对齐，构建统一类型图，使临床LLM的预测可追溯、可消融。该方法为神经精神疾病的精准诊断提供了可解释的知识增强框架，有望推动计算神经科学中多模态数据与机制知识的融合，并促进临床决策支持系统的透明化。

**局限**　评估主要基于MIMIC-IV和ADNI两个数据集，且聚焦于药物选择等特定任务，在其他临床场景和更广泛神经精神疾病中的泛化性仍需验证；图谱对齐的自动化程度和人工干预成本未充分讨论。

### CAD-WAM：基于接触感知世界动作模型的灵巧操作生成

[CAD-WAM: Dexterous Manipulation Generation via Contact-aware World Action Model](https://openreview.net/forum?id=Ro9lmzufLc) · 周报 7.70 分 · [决定](https://openreview.net/forum?id=Ro9lmzufLc&noteId=DbAbBj1rC8)

CAD-WAM提出了一种接触感知的世界动作模型，能够从单张第一人称图像和语言指令生成4D手-物交互轨迹。其核心创新在于显式建模手部不同区域的接触演化，并联合预测未来视频与动作，克服了传统方法中接触仅作为全局运动副产品的局限。对于神经科学读者，该工作为理解目标导向手部操作中的感觉-运动预测与接触表征提供了可计算框架，并可能启发具身认知与运动控制的神经机制研究。

**局限**　仅在两个基准数据集上验证，对更复杂、非结构化场景的泛化能力未知；依赖从视频中提取顶点级接触的解剖图谱引擎，可能受遮挡和视角变化影响；未与神经科学中的人手运动控制模型直接对比。

### 从配对到网络：用于归纳式蛋白质-蛋白质相互作用预测的模体图提示微调

[From Pairs to Networks: Motif Graph Prompt Tuning for Inductive Protein–Protein Interaction Prediction](https://openreview.net/forum?id=xwouX5l8pI) · 周报 7.70 分 · [决定](https://openreview.net/forum?id=xwouX5l8pI&noteId=9PkbuIh260)

该研究提出GraSPPI框架，利用训练阶段完全观测的网络拓扑作为监督信号，通过模体图提示调优解决归纳式蛋白质相互作用预测中查询蛋白无已知互作时网络拓扑失真的难题。其核心创新在于将拓扑从输入转为监督，为生物网络重建提供了新范式，对神经科学中连接组学、脑网络建模及环路拓扑推断具有直接的方法学借鉴意义。

**局限**　仅在PPI基准上验证且为会议论文，缺少跨物种/湿实验与真实复杂网络数据的泛化证据；“以拓扑为监督”可迁移性虽好但尚未在神经科学等域外任务上得到实证，motif选择对结果敏感性也缺乏充分消融。

### GeoMVT：通过几何推理重新思考多视图点跟踪

[GeoMVT: Rethinking Multi-View Point Tracking through Geometric Reasoning](https://openreview.net/forum?id=Duy76BICen) · 周报 7.64 分 · [决定](https://openreview.net/forum?id=Duy76BICen&noteId=mr3DaRuImT)

GeoMVT提出了一种无需深度估计的多视角点跟踪框架，通过几何引导的跨视角推理，同时实现准确的2D跟踪和可靠的3D运动恢复。该方法利用相机几何约束增强跨视角交互，有望为神经科学中的动物三维行为分析、运动捕捉和姿态估计提供更鲁棒、更高效的工具，尤其适用于多相机系统下的无标记追踪场景。

**局限**　训练依赖合成数据（Kubric）可能限制真实场景泛化；与神经科学等领域的直接关联性较弱，需进一步验证在生物运动分析中的适用性。

### Map2Motion：从结构认知地图到可执行运动的类脑前瞻性规划

[Map2Motion: Brain-Inspired Prospective Planning from Structural Cognitive Maps to Executable Motion](https://openreview.net/forum?id=nAgVXhx03o) · 周报 7.62 分 · [决定](https://openreview.net/forum?id=nAgVXhx03o&noteId=1f2Q0OdUAQ)

该研究将哺乳动物导航中的结构认知地图与前瞻性神经序列计算相结合，提出Map2Motion框架，实现从结构知识到可执行运动的规划。它挑战了传统机器人导航对稠密度量地图和精确定位的依赖，展示了紧凑结构表征与前瞻模拟在长时程行为中的优势。对神经科学读者而言，这项工作为认知地图理论提供了可计算实现，并为理解海马-前额叶前瞻序列如何支持灵活导航提供了新视角，同时为类脑智能与机器人学交叉提供了范式。

**局限**　实验主要基于模拟环境与有限真实场景，未在高度动态或复杂社会性环境中验证；与神经科学实证数据的直接对标尚不充分，理论神经机制的解释仍较初步。

### 不变原子：语言模型表征中局部语义几何的稀疏坐标

[Invariant Atoms: Sparse Coordinates of Local Semantic Geometry in Language Model Representations](https://openreview.net/forum?id=dOgxNVt2JF) · 周报 7.60 分 · [决定](https://openreview.net/forum?id=dOgxNVt2JF&noteId=OqljohUIcI)

该研究提出“不变原子假说”，揭示语言模型表征中语义变化沿稀疏、稳定的局部方向组织，并学习共享语义框架以分离语义位移与干扰变化。这一发现不仅为理解人工神经网络中的语义几何提供了新视角，也为神经科学中群体编码的稀疏坐标与不变表征研究提供了可借鉴的计算框架，有望激发对大脑语义表征几何的跨学科探索。

**局限**　实验主要基于语言模型表征，向神经科学等生物系统的直接迁移尚需验证；语义原子的定义与评估受限于当前基准，缺乏与神经活动数据的对照。

### Mem4Act：学习用于长时程机器人操作的有效潜在记忆

[Mem4Act: Learning Effective Latent Memory for Long-Horizon Robotic Manipulation](https://openreview.net/forum?id=0pOYfKBTmN) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=0pOYfKBTmN&noteId=48GKNnkZv4)

Mem4Act提出了一种为长时程机器人操作设计固定大小潜在记忆的框架，通过显式优化记忆表征来平衡历史信息保留与策略输入长度。其核心思想与神经科学中工作记忆的压缩表征、前额叶-海马交互等议题高度呼应，为理解生物记忆系统如何支持长时程行为提供了可计算的计算模型，并为脑机接口和神经假肢的长期控制提供了方法学借鉴。

**局限**　仅在特定机器人操控任务上验证，记忆表示的可解释性及其向其他序列决策领域（如神经科学行为建模）的迁移尚未探索；固定大小记忆可能限制超长时程任务的扩展性。

### ObjectStream：以潜在对象作为流式视频理解记忆锚点

[ObjectStream: Latent Objects as Memory Anchors for Streaming Video Understanding](https://openreview.net/forum?id=I1XtWQTTck) · 周报 7.55 分 · [决定](https://openreview.net/forum?id=I1XtWQTTck&noteId=6KxjQH3EdW)

ObjectStream 提出了一种无需训练的流式视频理解框架，将潜在对象作为记忆锚点来组织随时间演化的视觉证据。该方法从冻结的视频大语言模型表征中直接诱导出空间连贯的潜在对象，突破了传统基于 token 重要性或时间冗余的管理范式。对神经科学读者而言，这种对象中心记忆机制与海马体位置细胞、物体识别通路中的持续表征有概念上的呼应，为理解动态场景中的记忆巩固与检索提供了可计算的理论模型。

**局限**　本质上是Video-LLM推理阶段的记忆管理/上下文压缩方法，属增量式贡献而非新理论；评测集中于少数基准与单一模型族，缺乏跨模型、跨领域的系统泛化验证；潜在物体的稳定性和“物体”语义边界依赖冻结表征质量，对剧烈遮挡、快速形变或高度抽象场景的鲁棒性未充分检验。

### ZoomST：通过可学习的跨粒度变换预训练空间转录组表征

[ZoomST: Pretraining Spatial Transcriptomic Representations with Learnable Cross-Granularity Transformations](https://openreview.net/forum?id=fefUm44ACa) · 周报 7.53 分 · [决定](https://openreview.net/forum?id=fefUm44ACa&noteId=o1eK9MfWCY)

ZoomST提出了一种自监督预训练框架，通过可学习的跨粒度变换显式建模空间转录组中随空间上下文扩展而变化的表征。该方法不仅能学习粒度特异的组织表征，还实现了跨尺度兼容，为解析从细胞邻域到解剖区域的多尺度组织架构提供了新工具。对神经科学而言，该框架有望应用于脑图谱构建、脑区边界识别及疾病微环境分析，推动空间转录组数据在神经科学中的深度利用。

**局限**　仅在小鼠与人类发育图谱上验证，缺乏神经科学功能实验或跨模态（如电生理、影像）证据；作为会议论文其基线覆盖和方法消融的严谨性仍需同行检验。

### 脉冲驱动的视觉-语言-动作模型

[Spike-driven Vision–Language–Action Model](https://openreview.net/forum?id=y3MPRjDgDg) · 周报 7.53 分 · [决定](https://openreview.net/forum?id=y3MPRjDgDg&noteId=XihYdaNQGV)

该研究提出首个脉冲驱动的视觉-语言-动作（VLA）框架，通过稀疏事件驱动计算实现机器人操控的端到端直接训练。相比传统Transformer模型，该方法在保持性能的同时显著降低延迟与能耗，为资源受限平台上的具身智能部署提供了新范式。对神经科学读者而言，这项工作展示了脉冲神经网络在复杂多模态任务中的可行性，为理解大脑高效计算原理及开发类脑智能系统提供了重要参考。

**局限**　仅在仿真基准上验证，缺乏真实机器人部署和硬件能效实测；与Transformer基线相比的性能差距未充分量化，且脉冲训练的稳定性和可扩展性存疑。

### 面向任务保持的医学图像重建的反事实支持场

[Counterfactual Support Fields for Task-Preserving Medical Image Reconstruction](https://openreview.net/forum?id=VKevrwBnq4) · 周报 7.50 分 · [决定](https://openreview.net/forum?id=VKevrwBnq4&noteId=FaotheysSX)

该研究提出CSF-Recon框架，利用反事实支持场（CSF）协调空间靶向重建与诊断证据聚合，以解决医学图像重建中全局保真度与诊断质量不匹配的问题。在径向欠采样MRI和稀疏视角CT下，该方法通过诊断边际加权重建误差，显著提升病灶区域的重建质量。对神经科学读者而言，这项工作为脑成像中的病灶检测与定量分析提供了新思路，尤其适用于低信噪比或快速成像场景下的精准诊断。

**局限**　仅在两个公开数据集上验证，且依赖训练时的病灶标注；对更复杂病变类型、跨模态泛化和临床部署的鲁棒性未充分证明

### 面向脉冲神经网络在线训练的动力学投影资格迹

[Dynamics-Projected Eligibility Traces for Online Training of Spiking Neural Networks](https://openreview.net/forum?id=TyAXKrky6y) · 周报 7.45 分 · [决定](https://openreview.net/forum?id=TyAXKrky6y&noteId=DuKCZ5A6Ai)

该研究针对脉冲神经网络训练中BPTT内存随仿真时长线性增长的核心瓶颈，提出一种动力学投影资格迹在线学习规则，使权重敏感度直接遵循突触后膜电位动力学而非依赖固定衰减。对计算神经科学家而言，它连接了突触可塑性的生物学时间尺度与脉冲神经网络的工程可训练性，提供了一条无需完整时间展开的低内存在线学习路径，对类脑计算和神经形态硬件训练具有直接参考价值。

**局限**　仅在ICLR会议上发表，尚未在神经科学期刊经过同行评议；实验主要基于分类任务，对更复杂的时序决策和生物合理性验证不足；与BPTT的精度差距仍需进一步缩小。

### 神经调制连续耦合动力学用于语言理解

[Neuromodulated Continuous-Coupled Dynamics for Language Understanding](https://openreview.net/forum?id=uhInIGR5x7) · 周报 7.44 分 · [决定](https://openreview.net/forum?id=uhInIGR5x7&noteId=gVAjHLNP66)

本文提出神经调制的连续耦合神经网络（Ne-CCNN），将原本用于感知数据的连续耦合架构拓展至语言理解任务。其核心创新在于引入输入依赖的神经调制机制，动态调整单元间的耦合强度与邻域范围，从而满足语言处理中内容依赖的整合需求。该工作不仅为语言计算提供了一种可解释的动力学框架，更将神经调制的生物学概念转化为可计算原理，为理解大脑如何通过调质系统灵活配置环路动力学以支持认知功能提供了新的理论视角。

**局限**　仅在英文和中文基准上与非预训练基线对比，未与同等规模预训练模型系统比较；语言任务上的绝对性能提升幅度有限（最高6.8分），且神经调控通路在第七个基准上无贡献，泛化能力仍需验证。

### 脉冲DGCNN：面向高效点云学习的最大优先图脉冲网络

[Spiking DGCNN: Max-First Graph Spiking Networks for Efficient Point Cloud Learning](https://openreview.net/forum?id=UAUwDIekdq) · 周报 7.42 分 · [决定](https://openreview.net/forum?id=UAUwDIekdq&noteId=lzt9awQfbP)

该研究针对脉冲神经网络与图点云网络结合时的性能退化问题，提出Max-First脉冲规则，在邻域聚合前保留连续特征以完成选择，再经脉冲神经元量化。这一设计显著提升了脉冲DGCNN的准确率与能效，为事件驱动视觉和类脑计算提供了新思路。对神经科学读者而言，它揭示了脉冲时序编码与图结构信息处理的兼容机制，有望启发更生物合理的视觉皮层模型与高效神经形态硬件。

**局限**　仅在点云分类基准上验证，缺乏在更复杂图任务（如分子图、社交网络）上的泛化证据；APTEC模块的伪时间机制与生物合理性关联较弱，且与最新非脉冲图网络（如Graphormer）的对比缺失。

### 一次性条件流匹配用于条件多变量表格数据生成

[Condition-Once Flow Matching for Conditional Multivariate Tabular Generation](https://openreview.net/forum?id=b5fyX04C1O) · 周报 7.41 分 · [决定](https://openreview.net/forum?id=b5fyX04C1O&noteId=zYofT4Gf8H)

该研究针对条件多变量表格生成问题，提出条件一次流匹配方法，通过可学习条件源编码上下文信息，减少重复上下文供给，在保持条件位置、不确定性和跨响应依赖的同时提升生成效率。对神经科学中多变量行为、生理或组学数据的联合建模与仿真具有方法学借鉴意义。

**局限**　本质是表格生成/流匹配方法论文，领域内影响偏增量；仅在表格任务上验证，标题与摘要均未涉及神经科学或生物机制，跨领域迁移潜力需读者自行推断，且缺少与直接条件速度预测失败的同等量化对比。

### 有用还是仅仅不同？语言模型神经条件化的配对对照评估

[Useful or Merely Different? Paired-Control Evaluation for Neural Conditioning of Language Models](https://openreview.net/forum?id=qskQEF5nGW) · 周报 7.40 分 · [决定](https://openreview.net/forum?id=qskQEF5nGW&noteId=Vz2LgUoU65)

该研究将脑状态条件化语言模型作为一个控制问题，提出配对对照评估原则，区分“有用形变”与“一般扰动”。通过JSD和负对数似然量化，为评估脑信号对语言模型的真实增益提供了严谨框架。对神经科学读者而言，这不仅关乎脑机接口与语言解码的可靠性，更提示在利用神经数据增强AI时需警惕虚假相关。

**局限**　真实MEG效应微弱（ΔNLL约0.1，仅改变10% top-1预测），且依赖特定目标词任务，对标准自回归语言模型的直接增益未证实。

### 单细胞JEPA中不变性与信息保留的平衡

[Balancing Invariance and Information Preservation in Single-Cell JEPA](https://openreview.net/forum?id=iDT8UhdSkV) · 周报 7.39 分 · [决定](https://openreview.net/forum?id=iDT8UhdSkV&noteId=zTsZMXhvo9)

该研究针对单细胞基因组学中自监督学习的核心矛盾——对噪声不变性与生物信息保留的平衡，通过严格控制变量，系统解析了抗塌缩正则化与观测空间保留目标各自对迁移性能的贡献。虽然领域为单细胞基因组学，但其方法学框架对神经科学中高维神经数据（如电生理、钙成像）的表征学习具有直接借鉴意义，有助于设计更稳健的神经解码模型。

**局限**　绝对性能增益有限，且仅聚焦单细胞基因组学场景，跨模态（如神经电生理）的普适性尚未验证。

### 互补检索几何增强多变量时间序列预测

[Complementary Retrieval Geometries for Enhancing Multivariate Time Series Forecasting](https://openreview.net/forum?id=uIyemdaCxv) · 周报 7.26 分 · [决定](https://openreview.net/forum?id=uIyemdaCxv&noteId=TedWWrECHO)

该研究提出CoReG框架，通过构建两种互补的检索几何来增强多变量时间序列预测，解决了传统方法中目标变量时序形状与动态角色共享相似性定义的局限。对神经科学而言，多变量时间序列分析（如多脑区电生理、fMRI）常面临相似性度量单一的问题，CoReG的互补检索思路为神经动力学建模和跨试次预测提供了新工具，尤其适用于脑状态解码和神经环路动态预测。

**局限**　方法主要针对多变量时间序列预测，其检索几何设计是否适用于神经科学中常见的非平稳、高噪声或因果结构复杂的时序数据仍有待验证；且缺乏对检索机制可解释性的深入分析。

### BEATFORMER：面向逐搏分辨心电-光电容积脉搏波表征学习的延迟感知心血管基础模型

[BEATFORMER: A Delay-Aware Cardiovascular Foundation Model for Beat-Resolved ECG–PPG Representation Learning](https://openreview.net/forum?id=fI7KCDBNtX) · 周报 7.25 分 · [决定](https://openreview.net/forum?id=fI7KCDBNtX&noteId=Hp2asDR6iN)

BEATFORMER 提出了一种延迟感知的心血管基础模型，通过将同步 ECG 和 PPG 组织为以 R 峰锚定的成对心跳序列，显式建模心跳间延迟，从而分离心内形态与跨拍节律。其延迟感知融合模块和心跳级表征学习为多模态生理信号分析提供了新范式，对神经科学中依赖自主神经监测的研究（如心率变异性与脑状态关联）具有方法学借鉴意义。

**局限**　研究局限于心血管双模态生理信号，尚未在神经电生理或跨物种/跨人群外部验证中证明泛化；与通用时序基础模型的公平对比及消融细节仍显不足。

### SWE-bench Science：编程智能体能解决科学工程任务吗？

[SWE-bench Science: Can Coding Agents Resolve Engineering Tasks in Science?](https://openreview.net/forum?id=HHAQG0hjNv) · 周报 7.25 分 · [决定](https://openreview.net/forum?id=HHAQG0hjNv&noteId=yeUMP6aDlR)

该论文推出SWE-bench Science，首个面向科学软件工程的代码修复基准，涵盖20个科学领域的119个真实任务。它超越简单的任务成功率，深入分析编码智能体在修复科学代码时的失败模式。对神经科学而言，科学软件（如分析工具、仿真平台）的可靠性直接关乎证据链的稳健性；该基准为评估和提升神经科学计算工具的开发与维护自动化提供了关键基础设施。

**局限**　基准任务规模仍偏小（119个），且主要聚焦软件修复而非科学发现本身；此外，GPT-6 Astra等模型配置依赖闭源API，可复现性与领域外推广性受限。

### FocusMe：困难声学场景下骨传导引导的语音增强

[FocusMe: Bone-Conduction-Guided Speech Enhancement in Challenging Acoustic Scenarios](https://openreview.net/forum?id=KriixIUoHK) · 周报 7.25 分 · [决定](https://openreview.net/forum?id=KriixIUoHK&noteId=tiX9vCAOH9)

FocusMe系统利用骨传导语音同步辅助气传导语音增强，在强干扰下实现因果、免注册的目标说话人提取。其跨模态注意力融合与帧级骨传导说话人表征，为听觉场景分析中的“鸡尾酒会问题”提供了新思路，并展示了可穿戴听觉设备在复杂声学环境中的临床应用潜力。

**局限**　仅在ABCS和ESMB数据集上评估，缺乏与更多最新基线（如基于自监督学习的系统）的比较；骨传导设备的实际佩戴变异性和跨说话人泛化能力未充分验证；消融实验不够全面，难以量化各模块的独立贡献。

### CAST：用于加速MRI的条件采集结构化传输

[CAST: Conditional Acquisition-Structured Transport for Accelerated MRI](https://openreview.net/forum?id=RJK3xPQTFj) · 周报 7.24 分 · [决定](https://openreview.net/forum?id=RJK3xPQTFj&noteId=QDpbqoHf5C)

CAST提出了一种用于加速MRI重建的条件流匹配方法，其核心创新在于训练阶段即引入采集算子来结构化源分布和速度场，使采样过程直接对应k空间缺失数据补全。该方法在2D、3D、心脏电影和低场MRI上均优于现有生成模型，为神经影像中高分辨率、快速扫描提供了新的技术路径，尤其对功能MRI和扩散MRI等对时间分辨率敏感的应用具有潜在价值。

**局限**　方法仍属MRI重建领域的增量创新，理论深度有限；跨模态（如fMRI、EEG）迁移需重新设计采集算子，且临床前瞻性验证规模较小。

### TTFS Transformer转换的电位-时间对偶表示

[Potential–Time Dual Representations for TTFS Transformer Conversion](https://openreview.net/forum?id=QfqzKCr5nD) · 周报 7.23 分 · [决定](https://openreview.net/forum?id=QfqzKCr5nD&noteId=1FzDrUCe0h)

本文提出了一种将预训练Transformer转换为基于TTFS编码的连续时间脉冲神经网络（SNN）的Φ/Ψ转换框架，利用膜电位空间与脉冲时间空间的对偶关系，构建了一组固定原语算子，并系统评估了转换模型在时间噪声下的鲁棒性。该工作为SNN的构建与部署提供了新的理论工具和实用方法，对理解神经编码的时间维度以及开发低功耗神经形态计算具有重要参考价值，尤其适合关注计算神经科学和类脑智能的研究者阅读。

**局限**　主要局限于TTFS编码的转换框架，对更广泛的神经科学理论（如脉冲时序依赖可塑性、多突触集成）的启发性有限；实验评估以标准NLP/视觉任务为主，缺乏对生物合理性或能效优势的深入分析；且未与现有SNN转换方法进行充分对比。

### 零池主动学习：仅通过元数据选择实验

[Zero-pool Active Learning: Choosing Experiments Through Metadata Alone](https://openreview.net/forum?id=Lxp5qq1wpG) · 周报 7.22 分 · [决定](https://openreview.net/forum?id=Lxp5qq1wpG&noteId=tmo1OaOna1)

该论文针对数据生成成本高昂的场景（如神经科学中的电生理记录、功能成像或行为学实验），提出了零池主动学习框架ZALMBIES。它摒弃了传统主动学习对初始标注集和未标注池的依赖，仅通过元数据指定实验条件来高效获取数据。对于需要前瞻性生成数据的神经科学实验，该方法有望显著降低样本成本，优化实验设计，并推动数据驱动的神经科学研究范式。

**局限**　理论保证局限于线性模型和固定权重探索设定，实际中模型失配或非平稳环境下的鲁棒性未充分讨论；与神经科学实验的对接仍显初步，且ICLR 2027尚属预印/会议阶段，缺乏独立复现。

### 利用格式塔简洁性原则于扩散模型以防止未授权3D结构重建

[Exploiting the Law of Prägnanz in Diffusion Models to Prevent Unauthorized 3D Structure Reconstruction](https://openreview.net/forum?id=MC0c6Vsq91) · 周报 7.21 分 · [决定](https://openreview.net/forum?id=MC0c6Vsq91&noteId=UwJ0pyjpr4)

该研究将格式塔心理学的简洁律（Law of Prägnanz）引入扩散模型防御，提出Flatland框架，通过操纵2D视觉信号中的结构信息，阻止未经授权的3D扩散模型重建敏感3D结构。这项工作不仅为AI安全提供了新思路，也揭示了知觉组织原则在生成模型中的计算价值，对神经科学中研究视觉表征与3D感知的学者具有启发意义。

**局限**　简洁律与扩散先验的对应仍停留在行为层面，缺乏机理解释；防御效果依赖低幅注入，在强净化或自适应攻击下的鲁棒性验证有限，且应用价值偏向AI安全而非神经科学本身。

### 用于协方差先验与后验学习的自洽随机插值方法

[Self-Consistent Stochastic Interpolants for Covariance Prior and Posterior Learning](https://openreview.net/forum?id=mq6KFxmjdK) · 周报 7.21 分 · [决定](https://openreview.net/forum?id=mq6KFxmjdK&noteId=IJ6QHJuS92)

本文提出一种自洽的随机插值框架，用于从带噪协方差估计中学习先验并采样后验，解决了逆问题中无干净数据时的分布去模糊难题。其核心创新在于用条件随机插值模拟EM算法中的后验采样步骤，为神经科学中常见的噪声协方差估计（如功能连接、群体编码协方差）提供了新的概率建模工具。

**局限**　计算复杂度随矩阵维度增长较高，实验仅限合成数据、EEG和金融记录，尚未在大型神经影像或高维脑网络数据上验证；对非旋转不变先验的扩展性有限。

### 模型自身的分类学：多模态大语言模型如何组织人类认知任务

[The Model's Own Taxonomy: How MLLMs Organize Human Cognition Tasks](https://openreview.net/forum?id=uBHXpJZ3Uw) · 周报 7.21 分 · [决定](https://openreview.net/forum?id=uBHXpJZ3Uw&noteId=iNEf3ZdkhY)

该研究通过聚类多模态大语言模型的隐藏状态表征，揭示其组织人类认知任务的方式与人类认知分类学之间的三种关系：紧密对应、类别内细分和跨类别重组。这不仅为评估模型与人类认知的相似性提供了新视角，也为理解认知分类的神经计算基础提供了可检验的框架。对认知神经科学家而言，它架起了人工智能与认知理论之间的桥梁，启发如何利用模型表征来反思人类认知结构的本质。

**局限**　仅基于五个MLLM和特定注意力干预，模型分类与人类认知的对应关系缺乏机制性解释；干预提升幅度有限（3.75-7.98%），且未在神经科学实证数据上验证迁移性。

### 为什么采样可枚举之物？基因组工具选择的精确策略优化

[Why Sample What You Can Enumerate? Exact Policy Optimization for Genomic Tool Selection](https://openreview.net/forum?id=9cqxQw3DMn) · 周报 7.20 分 · [决定](https://openreview.net/forum?id=9cqxQw3DMn&noteId=7C0JoVI58z)

本文指出，在工具子集可枚举的专业科学场景中，常用的基于采样的强化学习策略优化（如GRPO）存在结构性失配，并提出了精确策略优化方法。尽管应用背景为基因组学工具选择，但其核心洞见对神经科学中日益增多的AI智能体工具调用、实验设计优化等场景具有直接借鉴意义。该工作为构建可靠、高效的神经科学AI辅助系统提供了严谨的方法学基础。

**局限**　方法依赖于工具子集空间可枚举这一前提，在工具数量大或连续动作空间中适用性受限；实验主要集中于基因组推理和少数科学领域，跨领域泛化仍需更多验证。

### GED：用于无掩模损伤切片配准的高斯期望形变

[GED: Gaussian Expected Deformation for Mask-Free Damaged-Section Registration](https://openreview.net/forum?id=Z8PGaZfqXS) · 周报 7.20 分 · [决定](https://openreview.net/forum?id=Z8PGaZfqXS&noteId=PPhaHgLLQ0)

该研究针对序列切片电镜连接组学中褶皱和撕裂导致的非刚性形变问题，提出无掩膜的GED配准方法。利用各向异性高斯基元建模局部运动，结合序列RANSAC提取多运动组，在损伤边界处自适应调整支撑域，减少不兼容运动的混合。方法无需手动标注损伤掩膜，为大规模连接组重建提供了更稳健的配准工具，有望提升神经环路图谱的自动化重建精度与效率。

**局限**　仅在合成基准上验证，缺乏真实连续切片电镜数据与神经科学下游任务（如突触连接组重建）的实证；与GPO的对比单一，未与更多最新配准方法比较；方法依赖顺序RANSAC初始化和每对优化，计算开销与参数敏感性未充分讨论。

### 从何时到何时：用于时间序列时间定位的多实例学习

[From Which to When: Multiple Instance Learning for Temporal Localization in Time Series](https://openreview.net/forum?id=PgihJ5B0yl) · 周报 7.19 分 · [决定](https://openreview.net/forum?id=PgihJ5B0yl&noteId=47luG88CTA)

该研究将多实例学习从时间序列分类扩展到时间定位，解决了仅凭序列级标签推断事件发生时刻的难题。提出的稀疏、类别分离的证据选择原则和未选实例监督策略，为神经科学中常见的弱标注时间序列数据（如行为视频、电生理记录）提供了精确时间定位的新思路。方法具有普适性，有望推动行为分析、脑机接口等领域的自动化解析。

**局限**　局限于现有基准数据集，缺乏神经科学真实场景（如钙成像、电生理）的验证，且与最新时序定位方法的对比不足。

### CASIN：未知黎曼流形上时间依赖偏微分方程的曲率感知单纯形网络

[CASIN: Curvature-Aware SImplicial Networks for Time-Dependent PDEs on Unknown Riemannian Manifolds](https://openreview.net/forum?id=E5fLHcNXwA) · 周报 7.17 分 · [决定](https://openreview.net/forum?id=E5fLHcNXwA&noteId=DCB0rEZCF7)

该研究提出CASIN，一种在未知黎曼流形上求解时间依赖偏微分方程的曲率感知单纯形网络。它仅依赖有限、不规则采样的系统状态估计，即可同时推断潜藏流形几何并求解演化方程。对神经科学而言，这为处理EEG/MEG电极不规则布局、皮层表面几何未知以及fMRI时空插值等场景提供了新的计算工具，有望提升神经场建模与脑状态估计的几何保真度。

**局限**　验证集中在反应-扩散型PDE和牙面/合成流形，尚未展示对更一般非线性PDE、高维流形或噪声/稀疏观测的鲁棒性；与经典数值方法及图神经PDE求解器的理论保证和计算复杂度对比不足；会议论文的篇幅限制可能使曲率估计细节和消融不够充分。

### GPS：几何感知与周边背景协同的跨域小样本医学图像分割

[GPS: Geometry-aware and Peripheral-background Synergy for Cross-Domain Few-Shot Medical Image Segmentation](https://openreview.net/forum?id=1oxXmuogPk) · 周报 7.16 分 · [决定](https://openreview.net/forum?id=1oxXmuogPk&noteId=2sNCi6Irj6)

该研究针对跨域小样本医学图像分割中的域偏移问题，提出几何感知与周边背景协同的GPS框架，通过捕获稳定的解剖几何结构而非易变的纹理特征，显著提升了模型在未见模态（如MRI到CT）上的泛化能力。其核心思想——利用解剖结构的几何不变性来抵抗域偏移——对神经影像分析具有重要启示，尤其适用于多中心、多模态脑影像的跨域分割与病灶检测任务，为开发鲁棒的神经影像分析工具提供了新思路。

**局限**　核心论点基于器官几何拓扑跨域一致的强假设，在病理形变、术后重建或软组织形变显著的场景下可能失效；仅在三个基准上验证，缺乏大规模多中心临床数据与参数敏感性分析。

### 知道在哪里却读不懂内容：MLLMs中显著性诱导的访问失败

[Knowing Where Without Reading What: Saliency-Induced Access Failure in MLLMs](https://openreview.net/forum?id=Fwc9p8VlfU) · 周报 7.15 分 · [决定](https://openreview.net/forum?id=Fwc9p8VlfU&noteId=8BNlwM7fKh)

DECOY基准利用眼动数据集构建视觉显著性与任务相关性冲突的场景，系统评估多模态大模型在定位证据后能否克服显著干扰。该研究揭示了模型在注意选择上的失败模式，与人类注意捕获和认知控制研究形成直接对话，为理解人工与生物视觉注意的异同提供了新视角。

**局限**　仍属VQA基准与行为/表征诊断研究，缺乏因果干预与训练改进验证；摘要未展示跨数据集泛化、显著性度量效度与模型规模/提示敏感性控制，结论向通用多模态推理外推有限。

### 轻装前行：为长程智能体构建面向对象的上下文

[Pack Light, CarryOn: Building Object-Oriented Context for Long-Horizon Agents](https://openreview.net/forum?id=ld4BYzroVP) · 周报 7.15 分 · [决定](https://openreview.net/forum?id=ld4BYzroVP&noteId=lK6u6bJJcg)

CarryOn提出了一种对象导向的上下文运行时，将长时程智能体的继续执行建立在可复用任务对象而非交互历史上。该方法通过构建延续载体（continuation carriers）来组织上下文，有效压缩了累积的交互历史，为解决长时程任务中的记忆与状态管理提供了新思路。对神经科学而言，该框架与大脑如何压缩经验、提取可复用结构以支持长时程行为有概念上的呼应，也为构建更高效的类脑智能体提供了工程参考。

**局限**　本文属于AI智能体系统工程范畴，与神经科学及计算/系统生物学的直接关联较弱；实验仅在两个基准上验证，泛化性和在真实复杂任务中的鲁棒性有待进一步检验。

### OmniMM：基于生物力学骨架运动的统一语言-动作模型

[OmniMM: A Unified Language-Motion Model with Biomechanical Skeleton Motion](https://openreview.net/forum?id=no9B6rTq9l) · 周报 7.15 分 · [决定](https://openreview.net/forum?id=no9B6rTq9l&noteId=UOLhK6xqnT)

OmniMM 将生物力学骨骼运动作为一等多模态，与参数化运动和语言统一建模，实现了运动生成、理解与跨表征双向拟合。其核心创新在于用解剖驱动的骨骼约束替代纯表面参数化，使生成的运动更符合人体骨骼力学。对神经科学而言，这为研究运动控制、运动障碍及脑机接口提供了更生物可信的计算框架，并可能推动行为学分析与神经假肢的跨学科融合。

**局限**　生物力学骨架运动仅从SMPL序列恢复，可能引入系统偏差；缺乏真实生物力学数据验证；实验主要在计算指标上，尚未展示在神经科学或临床中的直接应用。

### LocalProp：神经局部化的内存高效反向传播

[LocalProp: Neuro-Localized Memory-Efficient Backpropagation](https://openreview.net/forum?id=X5gp1Cy51A) · 周报 7.15 分 · [决定](https://openreview.net/forum?id=X5gp1Cy51A&noteId=wsIyuzhBBg)

LocalProp提出了一种局部化、记忆高效的反向传播训练方法，其核心思想源于大脑学习的局部性原理。该方法在预训练（基于I-JEPA）后通过局部权重更新和剪枝，显著降低了训练内存需求，同时保持了模型性能。对于神经科学读者，这项工作不仅为理解生物学习规则提供了计算模型，也为资源受限的神经数据分析（如大规模电生理或影像数据）提供了高效训练工具。其生物合理性启发了对突触局部可塑性机制的再思考，值得计算神经科学家关注。

**局限**　方法本质上是局部反向传播的变体，创新性有限；与现有局部学习方法的比较不够全面，且摘要中未提供具体性能增益和内存节省的量化数据。

### 脑数据作为块重要性度量用于深度剪枝

[Brain Data as a Block-Importance Metric for Depth Pruning](https://openreview.net/forum?id=LX5bsMJNui) · 周报 7.14 分 · [决定](https://openreview.net/forum?id=LX5bsMJNui&noteId=GIYOrZN73s)

本文创新性地利用脑-模型对齐分数作为深度神经网络块重要性的度量，提出两种模型无关的剪枝指标。研究基于自然场景数据集，验证了对齐变化能否反映网络组件功能重要性，为理解生物与人工神经网络表征关联提供了新视角。对神经科学读者而言，这不仅深化了对脑-模型对齐功能意义的认识，也为神经网络压缩和可解释性研究提供了新工具，有望促进计算神经科学与深度学习的交叉融合。

**局限**　依赖Natural Scenes Dataset的fMRI数据，泛化到其他模态或任务需进一步验证；理论机制（为何导数能反映重要性）仍较初步，且仅评估了视觉模型。

### 发现特征流形需要什么？

[What does it take to find a feature manifold?](https://openreview.net/forum?id=XEG92F8KVG) · 周报 7.13 分 · [决定](https://openreview.net/forum?id=XEG92F8KVG&noteId=XeXppoj2zF)

该研究深入探讨了神经网络中“特征流形”的发现与表征方法，以语言模型中的字符计数为例，系统评估了多种降维和特征识别技术。尽管研究对象是人工神经网络，但其方法论（如流形发现、特征解耦）与神经科学中群体编码、表征几何的研究高度同构。对于面临高维神经数据（如钙成像、电生理）的计算神经科学家，本文提供了可迁移的分析框架和严谨的基准测试，有助于推动从神经活动中提取低维计算变量的标准化流程。

**局限**　本质上是单一案例的深度剖析，结论的普适性受限于特定任务与模型，且将聚类latent可视化回原始激活未能呈现清晰结构，削弱了所提流程的直接实用价值。

### ACT-SNN：活动约束的两阶段转换实现高效脉冲大语言模型

[ACT-SNN: Activity-Constrained Two-Stage Conversion for Efficient Spiking Large Language Models](https://openreview.net/forum?id=TlO7NHkqAg) · 周报 7.12 分 · [决定](https://openreview.net/forum?id=TlO7NHkqAg&noteId=TpSX5tQD4U)

该研究提出ACT-SNN框架，通过活动约束的两阶段转换，将大语言模型高效转化为脉冲神经网络，在保持高转换精度的同时显著降低脉冲活动与能耗，并缓解层间时序累积导致的串行延迟。其核心创新在于基增强多阈值神经元（BA-MTN）联合学习基变换与活动约束，为脉冲神经网络在真实大规模任务中的能效优化提供了新思路。对神经科学读者而言，这项工作不仅展示了脉冲计算范式在复杂认知任务中的可行性，也为理解生物神经网络的高效能信息处理机制提供了计算模型参考。

**局限**　方法依赖特定的神经元和阈值设计，在更广泛的模型架构（如MoE）和硬件平台上的通用性尚未验证；能耗评估基于估计而非实际芯片测量，且缺乏与神经科学中脉冲活动约束的生理合理性对照。

### 基于赢者通吃注意力的无Softmax脉冲Transformer用于语言建模

[Softmax-Free Spiking Transformers for Language Modeling via Winner-Take-All Attention](https://openreview.net/forum?id=dkrS44C3mg) · 周报 7.10 分 · [决定](https://openreview.net/forum?id=dkrS44C3mg&noteId=aRbffdr8yB)

该研究针对脉冲Transformer在语言建模中的计算瓶颈，提出无softmax的赢者通吃（WTA）注意力机制，实现了脉冲驱动的自注意力。这不仅显著降低能耗与计算复杂度，更契合神经形态硬件部署，为构建高效、生物启发的语言模型提供了新路径。对神经科学读者而言，WTA机制与皮层竞争性交互高度相似，为理解注意力与稀疏编码的神经实现提供了计算模型参考。

**局限**　仅为会议论文预印本，实验基线可能不包含最新非脉冲Transformer；WTA机制的生物合理性论证不足，且未报告与标准softmax注意力在能耗-精度权衡上的严格定量对比。

### 双曲逆向强化学习

[Hyperbolic Inverse Reinforcement Learning](https://openreview.net/forum?id=V7TOJEo6ZT) · 周报 7.06 分 · [决定](https://openreview.net/forum?id=V7TOJEo6ZT&noteId=BAvpU9nmXi)

该研究提出双曲逆强化学习（Hyperbolic IRL），首次将双曲几何引入奖励函数建模，以捕捉特征空间中的层次结构。受神经环路几何组织启发，该方法在预测准确性和可解释性上优于传统线性或神经网络IRL。对神经科学而言，它不仅为理解基于层次表征的决策提供了新工具，也为从行为数据中推断内在价值提供了几何先验，有望推动计算神经科学与强化学习理论的交叉。

**局限**　方法在标准基准上仅与 SOTA 持平而非超越，双曲几何的计算开销与稳定性未充分讨论，且神经科学应用仅限单一场景，跨物种/任务泛化性有待验证。

### 将ViT注意力权重构建为层次树结构

[ViT Attention Weight as a Hierarchical Tree](https://openreview.net/forum?id=z9uTxlflad) · 周报 7.06 分 · [决定](https://openreview.net/forum?id=z9uTxlflad&noteId=V5xKYuDfdB)

该研究针对Vision Transformer中注意力权重噪声大、难以解释的问题，提出从单个query-key对层面分析注意力，定义QK特征并构建层次树结构，揭示了注意力权重的结构化模式。虽然属于计算机视觉领域，但其对注意力机制的深入解析为神经科学中注意力、表征层次等研究提供了新的计算视角和方法借鉴，尤其对理解生物注意力机制和构建可解释神经模型具有启发意义。

**局限**　方法依赖于递归聚类的超参数选择，且仅在ViT上验证，在更复杂架构（如多模态Transformer）和神经科学数据上的泛化性尚未证明。

### SpikeMoE：受脑启发的竞争性路由实现灵活的脉冲专家混合模型

[SpikeMoE: Brain-Inspired Competitive Routing for Flexible Spiking Mixture-of-Experts](https://openreview.net/forum?id=HM2yW3MmCx) · 周报 7.05 分 · [决定](https://openreview.net/forum?id=HM2yW3MmCx&noteId=7faIWtXzxu)

该工作将海马CA1区的竞争-抑制机制抽象为脉冲k-WTA路由器，用于脉冲混合专家模型，实现了受生物启发的灵活条件计算。对神经科学读者而言，它展示了如何从环路竞争原理中提取可计算规则，并为研究脉冲活动驱动的专家选择提供了新视角。

**局限**　核心路由仅映射CA1竞争抑制的单一机制，缺乏对生物竞争动力学的定量拟合或实证；能量效率评估依赖仿真/理论估算而非真实神经形态硬件，对比基准以SNN基线为主，对ANN优势的边际贡献有限。

### 渐进式任务条件校正用于语义分割

[Progressive Task-Conditioned Correction for Semantic Segmentation](https://openreview.net/forum?id=iMcxrF1iEf) · 周报 7.05 分 · [决定](https://openreview.net/forum?id=iMcxrF1iEf&noteId=X2n2Gx9L6K)

该研究提出DiCoSeg框架，将层级分割解码重构为渐进式任务条件校正问题，通过一致性引导的方向聚合和校正融合块，动态调整编码器与解码器特征间的差异。其核心思想——将多尺度表征间的“不一致”视为可定向修正的任务信号，而非简单融合——对神经科学中多尺度、多模态数据整合（如跨脑区、跨层次神经活动建模）具有直接借鉴意义。方法学上，其任务条件校正机制为处理神经影像分割、神经元追踪等任务中的层级特征融合提供了新思路。

**局限**　仍属架构改进型工作，理论深度与跨领域普适性有限；实验主要覆盖分割任务，对神经科学等领域的直接迁移证据不足；与现有分层解码方法的本质差异需更严格消融与理论分析。

### 通过原则性后验匹配实现无偏扩散变分反演

[Towards Unbiased Diffusion Variational Inversion via Principled Posterior Matching](https://openreview.net/forum?id=k4hW7kO4qJ) · 周报 7.05 分 · [决定](https://openreview.net/forum?id=k4hW7kO4qJ&noteId=RwPHPFaytt)

该研究提出Principled Posterior Matching (PPM)，一种基于分数的变分框架，用于扩散模型中的无偏后验推断，支持粒子优化和摊销推理。对于神经科学中常见的逆问题（如fMRI解码、钙成像去噪、EEG源定位），PPM提供了 scalable 且非退化的后验估计新途径，有望提升脑信号反演与模型可解释性。

**局限**　实际性能依赖于预训练分数模型的估计精度，且实验主要局限于计算成像任务，在神经科学逆问题（如神经解码、脑源成像）中的有效性和可扩展性尚未验证。

### 定义在对称正定流形上的函数数据的几何特征学习

[Geometric Feature Learning for Functional Data Valued on the Symmetric Positive Definite Manifold](https://openreview.net/forum?id=lRQA08VHtX) · 周报 7.05 分 · [决定](https://openreview.net/forum?id=lRQA08VHtX&noteId=JEwgYmsAMk)

本文提出MatFAE，一种在对称正定（SPD）矩阵流形上学习连续轨迹的函数型神经网络。与常规离散序列模型不同，它将轨迹视为连续函数，可编码一阶导数等动态特征，并保持流形的内在几何结构。该方法对神经科学中脑功能连接矩阵、EEG/EMG协方差序列、运动轨迹等SPD值数据的建模具有直接价值，为分析动态脑网络提供了新的几何深度学习工具。

**局限**　实验仍局限于若干fMRI数据集，缺乏大规模多中心泛化与下游临床任务的严密验证；矩阵分解层的高计算成本和数值稳定性、以及“可解释性”承诺的定量评估尚不充分。

### 阈值而非归一化：以同等性能、无额外开销的稳态脉冲层

[Thresholds, Not Normalization: A Homeostatic Spiking Layer at Parity Without the Overhead](https://openreview.net/forum?id=DJi2Bvtotc) · 周报 7.03 分 · [决定](https://openreview.net/forum?id=DJi2Bvtotc&noteId=AZxDfwIBP1)

该研究提出HomeoLayer，用阈值适应替代传统归一化，在脉冲神经网络中实现无额外开销的稳态调节。其核心创新在于将归一化负担从电流转移到阈值，利用ℓ2权重归一化和逐特征仿射变换，在训练中避免批归约与开方运算，推理时无需存储缩放参数。这一设计不仅提升了计算效率，更在机制上模拟了神经元的稳态可塑性，为理解生物神经系统的阈值调节提供了计算模型。对神经科学读者而言，它展示了如何从生物原理中提炼出高效算法，并启发了对神经元适应机制的深入思考。

**局限**　实验仅限四个事件流分类基准与两种架构，缺少与更先进归一化方法或大规模Transformer类SNN的对比；阈值控制器的稳定性条件与训练收敛性缺少理论保证，且摘要未给出推理延迟/能耗的实测数据，'无开销'主要停留在算法账面而非硬件实测。

### KFC-SNN：用于鲁棒时间学习的卡尔曼滤波复值脉冲神经网络

[KFC-SNN: A Kalman-Filtered Complex-Valued Spiking Neural Network for Robust Temporal Learning](https://openreview.net/forum?id=FUoYzhoj4l) · 周报 7.01 分 · [决定](https://openreview.net/forum?id=FUoYzhoj4l&noteId=SE1SAsEK59)

该研究提出KFC-SNN，将卡尔曼滤波的预测-校正原理与复数脉冲神经网络结合，以增强时序学习的鲁棒性。其核心创新在于用估计理论框架重新诠释生物启发的门控机制，为理解神经元如何整合历史信息与当前输入提供了新视角。对神经科学读者而言，这项工作不仅展示了脉冲网络在噪声环境下的可靠性提升，更提示了预测编码与神经动力学之间的潜在联系，值得计算神经科学家关注。

**局限**　实验验证局限于音频和长文本分类，缺乏与主流SNN基线在更广泛时序任务（如神经形态数据集、强化学习）上的全面比较；复数脉冲的生物学合理性及硬件实现成本未充分讨论。

### 马尔可夫过程间传输的条件流匹配方法

[Conditional Flow Matching for Transport Between Markov Processes](https://openreview.net/forum?id=wZj8oLznJK) · 周报 7.01 分 · [决定](https://openreview.net/forum?id=wZj8oLznJK&noteId=v6aiwK74UL)

该研究提出条件流匹配算法，用于在两个马尔可夫过程轨迹之间进行转换，保持目标马尔可夫结构。虽然源于机器学习，但对神经科学中多种序列转换任务（如神经轨迹对齐、行为序列生成、脑状态转换建模）具有直接方法学价值。其递归生成框架可应用于神经动力学建模和跨条件数据转换，为计算神经科学提供了新的工具。

**局限**　实证仅限EEG图像检索单一任务，且依赖预训练编码器冻结，对更广泛神经科学场景（如钙成像、多通道电生理）的泛化性尚未验证。
