# Awesome Deep Research Spectrum · 中文导读

**从信息检索到科学发现：围绕 L0–L4 深度研究谱系组织的论文、系统与评测资源。**

[English / 完整目录](README.md) · [正式论文](https://doi.org/10.1631/ENG.ITEE.2026.0188) · [全部条目](docs/catalog.md)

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
- 找论文和实现：[完整资源目录](docs/catalog.md)。
- 按能力查阅：[规划、信息获取、记忆、综合生成](docs/capabilities.md)。
- 按优化阶段查阅：[数据、SFT、RL、蒸馏与推理优化](docs/optimization.md)。
- 选择评测方式：[评测指南与基准](docs/evaluation.md)。
- 寻找研究问题：[未来方向](docs/research-directions.md)。

首版整理综述中的代表性文献。后续新增工作在数据中标记为 `community-update`，与论文原有收录区分。目录中的年份沿用综述参考文献，可能与预印本首发年份不同。我们不将不同骨干模型、工具条件和预算下的分数拼接成统一排行榜。

欢迎通过 issue 或 pull request 补充文献、官方代码和有依据的分类修正，具体要求见 [贡献指南](CONTRIBUTING.md)。引用本综述可使用 [BibTeX](citation.bib)。
