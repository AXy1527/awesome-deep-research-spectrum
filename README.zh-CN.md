# Awesome Deep Research Spectrum · 中文导读

**从信息检索到科学发现：围绕 L0–L4 深度研究谱系组织的论文、系统与评测资源。**

[English / 完整目录](README.md) · [正式论文](https://doi.org/10.1631/ENG.ITEE.2026.0188) · [全部条目](docs/catalog.md)

[![论文的 L0–L4 深度研究谱系图](assets/paper/fig01-spectrum.png)](assets/paper/fig01-spectrum.pdf)

[五张原图与 PDF 下载](docs/figures.md) · [按章节阅读](docs/reading-paths.md) · [新增文献](docs/updates.md)

本项目配套综述 *From retrieval to discovery: a capability-centric survey of the deep research spectrum*，作者为 Xingyu Wu、Yuchen Yan、Yongliang Shen、Jian Shao、Yueting Zhuang 和 Jun Xiao，发表于 *ENGINEERING Information Technology & Electronic Engineering*（2026，Early Access）。

从查资料、回答问题，到撰写研究报告，再到提出并验证科学假设，AI 系统需要跨过哪些能力门槛？我们从系统交付的成果和规划跨度出发，梳理五个层级，并把决策权来自人工编排还是学习策略单独说明。

| 层级 | 主要产出 | 典型控制方式 |
| --- | --- | --- |
| L0 · 静态 RAG | 片段级回答 | 固定检索安排 |
| L1 · 工作流搜索 | 聚合回答 | 人工编排的检索与推理流程 |
| L2 · Agentic DeepSearch | 有证据支撑的回答 | 端到端学习的检索决策策略 |
| L3 · DeepResearch | 完整研究报告 | 人工工作流或学习策略，分别注明 |
| L4 · 自主科学家 | 经研究或实验检验的新知识主张 | 根据具体系统配置说明，不能仅凭产出推定自主性 |

这里的分级不意味着“级别越高，所有任务都越好”。能够生成报告也不等于拥有学习得到的自主决策策略。提示驱动的 ReAct、Search-o1 在本文框架中属于 L1/L2 边界案例；新发现则需要可验证的证据，而不仅是新颖的表述。

## 从哪里开始

- 理解分类：[分级规则与边界案例](docs/taxonomy.md)。
- 按层级读系统：[L0](docs/level-l0.md)、[L1](docs/level-l1.md)、[L1/L2 边界](docs/level-boundary.md)、[L2](docs/level-l2.md)、[L3](docs/level-l3.md)、[L4](docs/level-l4.md)，包含当前目录中该组全部系统与相关科学组件。
- 找论文和实现：[完整资源目录](docs/catalog.md)。
- 按能力查阅：[规划、信息获取、记忆、综合生成](docs/capabilities.md)。
- 按优化阶段查阅：[数据、SFT、RL、蒸馏与推理优化](docs/optimization.md)。
- 选择评测方式：[评测指南与基准](docs/evaluation.md)。
- 搭建和比较系统：[组件接口、对照实验和错误诊断](docs/system-design.md)。
- 寻找研究问题：[未来方向与实验建议](docs/research-directions.md)。

2026 年 12 月 5 日扩充后，目录共 **204 条资源**：164 条来自原综述及补充材料，40 条属于扩展阅读。这一轮补充 74 条，并扩写原有 36 个系统的说明。各层级不再只挑选少量代表，而是列出当前目录中对应组的全部条目，说明方法、作用和证据边界；相关组件和评测单独关联，避免把基础设施误当成完整智能体。

每个层级页面包括方法家族、系统介绍、相关技术和评测资源。能力章节补充设计选择和比较维度，优化章节解释数据、监督信号、训练及推理之间的关系，评测章节提供错误诊断和可复现比较要点。[八条章节阅读路线](docs/reading-paths.md)适合按问题深入阅读。

扩展阅读在数据中标记为 `community-update`，索引中显示为 **extended**，既包含较早的基础研究，也包含后续工作。首版条目沿用综述参考文献年份；新增条目使用预印本首发年份时会明确标注。当前目录持续扩充，不宣称穷尽整个领域，也不把不同模型、工具和预算下的分数合并成统一排行榜。

首页仅展示论文图 1。图 2–5 分别放在规划、信息获取、记忆和综合生成章节。五张图直接采用目录中的独立 PDF，原文件未改动，网页预览是完整页面渲染。部分源图文字早于终校版本，详见[图集说明](docs/figures.md)。图件沿用论文的 CC BY-NC-ND 4.0 条款，项目原创文字与脚本采用 MIT。

欢迎通过 issue 或 pull request 补充文献、官方代码和有依据的分类修正，具体要求见 [贡献指南](CONTRIBUTING.md)。引用本综述可使用 [BibTeX](citation.bib)。
