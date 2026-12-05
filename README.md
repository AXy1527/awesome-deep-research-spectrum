# Awesome Deep Research Spectrum

**From retrieval to discovery — papers, systems, methods, and evaluation across L0–L4.**

[Paper](https://doi.org/10.1631/ENG.ITEE.2026.0188) · [IEEE Xplore](https://ieeexplore.ieee.org/document/11821097) · [All papers](docs/catalog.md) · [Reading paths](docs/reading-paths.md) · [中文导读](README.zh-CN.md)

[![Deep research spectrum: from retrieval and grounded answers to reports and scientific discovery](assets/paper/fig01-spectrum.png)](assets/paper/fig01-spectrum.pdf)

*Figure 1 from our survey.* [Original PDF](assets/paper/fig01-spectrum.pdf) · [Figure notes and attribution](docs/figures.md#figure-1)

How does an AI system progress from finding information to writing a research report and testing a scientific hypothesis? We organize this literature by **what the system delivers and how far ahead it plans**, while recording **decision authority separately**. This collection accompanies *From retrieval to discovery: a capability-centric survey of the deep research spectrum* and extends its reading list.

## Explore by level

Each guide explains the design choices, includes **every system currently indexed in its group**, and connects them to supporting methods and benchmarks. Scientific workflows and components have explicit role notes; inclusion does not certify autonomous discovery.

<!-- SYSTEMS:START -->

| Level guide | Research product | What to understand | Entries |
| --- | --- | --- | --- |
| [L0 · Static retrieval](docs/level-l0.md) | Snippet / retrieved answer | How are evidence retrieval and generation connected? | 5 |
| [L1 · Workflow search](docs/level-l1.md) | Aggregated answer | How does an authored workflow decompose, retrieve, and revise? | 15 |
| [L1/L2 · Prompted decision makers](docs/level-boundary.md) | Evidence-seeking answer | Which decisions are made during inference, and which policy was trained? | 3 |
| [L2 · Agentic DeepSearch](docs/level-l2.md) | Evidence-grounded answer | How is the retrieval decision learned, and when is more search useful? | 19 |
| [L3 · Reports and DeepResearch](docs/level-l3.md) | Coherent research report | How are broad evidence gathering and document-wide synthesis coordinated? | 12 |
| [L4 · Scientific investigation and discovery](docs/level-l4.md) | Tested new-knowledge claim | Which parts of an idea–experiment–revision cycle are demonstrated? | 21 |

<!-- SYSTEMS:END -->

[Assignment rules and boundary cases](docs/taxonomy.md) · [All level guides](docs/levels.md)

## Explore by research question

| Read about | What you will find |
| --- | --- |
| [Planning and task control](docs/capabilities.md#planning-and-task-control) | Decomposition, tree search, agent coordination, and replanning · **Figure 2** |
| [Information acquisition](docs/capabilities.md#information-acquisition-and-grounding) | Retrieval decisions, evidence indexes, tools, ranking, and verification · **Figure 3** |
| [Memory and context](docs/capabilities.md#memory-and-context-management) | Consolidation, indexing, updating, forgetting, and experience reuse · **Figure 4** |
| [Synthesis and generation](docs/capabilities.md#synthesis-reasoning-and-generation) | Outlines, report writing, citation support, and multimodal artifacts · **Figure 5** |
| [Training and inference](docs/optimization.md) | Data construction, SFT, RL, distillation, effort allocation, and context management |
| [Evaluation and benchmarks](docs/evaluation.md) | Task-aligned tests, failure diagnosis, comparison protocols, and benchmark descriptions |
| [Building a research system](docs/system-design.md) | Component interfaces, controlled comparisons, error analysis, and reproducible reporting |
| [Open research directions](docs/research-directions.md) | Research questions, concrete experiments, and evidence needed to assess progress |

The capability diagrams appear in their corresponding chapters. [All original figure PDFs](docs/figures.md) remain available for closer reading.

## Collection and updates

<!-- STATS:START -->

**Collection:** 204 resources (164 survey entries + 40 extended readings) · 76 entries with confirmed repository links · 204 primary URLs checked. Most recent primary-link check: **2026-12-05**.

<!-- STATS:END -->

The catalog covers systems, capability methods, optimization, benchmarks, and related surveys. Each entry includes a method description, a primary source, and confirmed implementation links where available. **Extended** marks reading beyond the published survey, including earlier foundations and later work. The collection is open to additions; it is not a claim of exhaustive worldwide coverage.

The paper covers 2020 through March 2026 and selected later publications. Repository additions have their own dates and source notes. We preserve the survey's classification while identifying configuration-dependent cases, and keep incomparable benchmark scores out of a single leaderboard.

[New additions](docs/updates.md) · [Chapter reading paths](docs/reading-paths.md) · [JSON metadata](data/papers.json) · [Changelog](CHANGELOG.md)

## Paper and citation

**From retrieval to discovery: a capability-centric survey of the deep research spectrum**<br>
Xingyu Wu, Yuchen Yan, Yongliang Shen, Jian Shao, Yueting Zhuang, and Jun Xiao.<br>
*ENGINEERING Information Technology & Electronic Engineering*, 2026, early access.<br>
[DOI: 10.1631/ENG.ITEE.2026.0188](https://doi.org/10.1631/ENG.ITEE.2026.0188)

<details>
<summary><b>BibTeX citation</b></summary>

```bibtex
@article{wu2026retrieval,
  title   = {From retrieval to discovery: a capability-centric survey of the deep research spectrum},
  author  = {Wu, Xingyu and Yan, Yuchen and Shen, Yongliang and Shao, Jian and Zhuang, Yueting and Xiao, Jun},
  journal = {ENGINEERING Information Technology \& Electronic Engineering},
  year    = {2026},
  doi     = {10.1631/ENG.ITEE.2026.0188},
  url     = {https://doi.org/10.1631/ENG.ITEE.2026.0188},
  note    = {Early access}
}
```

</details>

[Download BibTeX](citation.bib) · [Citation metadata](CITATION.cff)

## Contribute and discover more

Missing work, official code, and evidence-backed corrections are welcome. See the [contribution guide](CONTRIBUTING.md) and [maintenance notes](docs/maintenance.md).

Complementary collections: [Awesome Deep Research](https://github.com/Peilin-FF/Awesome-Deep-Research) · [Deep Research Projects](https://github.com/scienceaix/deepresearch) · [Awesome GraphRAG](https://github.com/DEEP-PolyU/Awesome-GraphRAG) · [Awesome Multi-Agent for Science](https://github.com/AI4Collaboration/AwesomeMultiAgentForScience) · [Awesome Agent Benchmarks](https://github.com/RDI-Foundation/awesome-agent-benchmarks).

Their method families, research-stage organization, and separate benchmark indexes informed this collection's navigation. Paper descriptions and classifications here are checked against primary sources.

[![Contributions welcome](https://img.shields.io/badge/Contributions-welcome-38845A)](CONTRIBUTING.md)
[![Validation](https://github.com/AXy1527/awesome-deep-research-spectrum/actions/workflows/validate.yml/badge.svg)](https://github.com/AXy1527/awesome-deep-research-spectrum/actions/workflows/validate.yml)

Original repository text, metadata arrangement, and scripts: [MIT](LICENSE). Author-supplied figures retain **CC BY-NC-ND 4.0** and are excluded from MIT; see [figure attribution](assets/paper/NOTICE.md). Linked third-party materials retain their own licenses.
