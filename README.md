# Awesome Deep Research Spectrum

**From retrieval to discovery: papers, systems, and benchmarks across L0–L4.**

[![Paper](https://img.shields.io/badge/Paper-ENG.ITEE.2026.0188-2457A6)](https://doi.org/10.1631/ENG.ITEE.2026.0188)
[![Contributions welcome](https://img.shields.io/badge/Contributions-welcome-38845A)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-687588)](LICENSE)
[![Validation](https://github.com/AXy1527/awesome-deep-research-spectrum/actions/workflows/validate.yml/badge.svg)](https://github.com/AXy1527/awesome-deep-research-spectrum/actions/workflows/validate.yml)

[English](README.md) · [中文导读](README.zh-CN.md) · [Paper](https://doi.org/10.1631/ENG.ITEE.2026.0188) · [IEEE Xplore](https://ieeexplore.ieee.org/document/11821097) · [Full catalog](docs/catalog.md) · [Reading paths](docs/reading-paths.md) · [What's new](docs/updates.md)

How does an AI system move from retrieving information to answering questions, writing research reports, and testing scientific hypotheses? This repository accompanies our survey:

> **From retrieval to discovery: a capability-centric survey of the deep research spectrum**  
> Xingyu Wu, Yuchen Yan, Yongliang Shen, Jian Shao, Yueting Zhuang, and Jun Xiao.  
> *ENGINEERING Information Technology & Electronic Engineering*, 2026, early access.  
> DOI: [10.1631/ENG.ITEE.2026.0188](https://doi.org/10.1631/ENG.ITEE.2026.0188).

We organize the literature around what a system delivers, how far ahead it plans, and who controls its research decisions. The collection connects **five levels**, **four recurring capabilities**, **optimization methods**, and **evaluation protocols**.

[![The authors' illustrated deep research spectrum, from retrieval to discovery](assets/paper/fig01-spectrum.png)](assets/paper/fig01-spectrum.pdf)

*Author-supplied Figure 1.* [Original PDF](assets/paper/fig01-spectrum.pdf) · [All five figures and reading notes](docs/figures.md). Figure assets retain their [separate license](assets/paper/NOTICE.md).

**Expanded collection · 2026-12-05:** 39 additions, including **35 works beyond the survey** and 4 survey backfills. Start with the [chapter-by-chapter reading paths](docs/reading-paths.md), or browse [all additions](docs/updates.md).

## Contents

- [Start here](#start-here)
- [The L0–L4 spectrum](#the-l0l4-spectrum)
- [Paper figures](#paper-figures)
- [Representative systems](#representative-systems)
- [Four capabilities](#four-capabilities)
- [Training and inference](#training-and-inference)
- [Benchmarks and evaluation](#benchmarks-and-evaluation)
- [Open research questions](#open-research-questions)
- [Scope and updates](#scope-and-updates)
- [Contributing](#contributing)
- [Citation](#citation)
- [Related collections](#related-collections)

## Start here

| Your question | Reading path |
| --- | --- |
| What separates RAG, search agents, and research agents? | [Taxonomy and assignment rules](docs/taxonomy.md) → [systems below](#representative-systems) |
| Which component should I improve? | [Capability index](docs/capabilities.md): planning, acquisition, memory, synthesis |
| How are these systems trained? | [Optimization index](docs/optimization.md): data, SFT, RL, distillation, inference |
| How should I evaluate a system? | [Evaluation guide and benchmarks](docs/evaluation.md) |
| Where can I find a particular paper or implementation? | [Searchable-by-text catalog](docs/catalog.md) · [JSON metadata](data/papers.json) |
| What research gaps remain? | [Future directions](docs/research-directions.md) |
| How can I read beyond the published survey? | [Eight guided chapter routes](docs/reading-paths.md) · [New additions](docs/updates.md) |
| Where are the paper's figures? | [Figure gallery and original PDFs](docs/figures.md) |

## The L0–L4 spectrum

![Five levels from snippets to new knowledge, with decision authority reported separately](assets/spectrum.svg)

*Compact repository overview, with output, planning, and control aligned for comparison.* [Editable SVG](assets/spectrum.svg)

| Level | Typical output | Planning horizon | Decision authority |
| --- | --- | --- | --- |
| **L0 — Static RAG** | Snippet-level response | Single retrieval/generation step or fixed architectural schedule | Fixed retrieval control |
| **L1 — Workflow search** | Aggregated answer | Short, designed retrieval/reasoning loop | Human-authored workflow |
| **L2 — Agentic DeepSearch** | Evidence-grounded answer | Multi-step information seeking | End-to-end learned retrieval decision policy |
| **L3 — DeepResearch** | Coherent research report | Long-horizon investigation and synthesis | Authored workflow (`L3w`) or learned policy (`L3p`) |
| **L4 — Autonomous scientist** | New knowledge claims tested through investigation or experiments | Cross-experiment research loop | Record the configuration; authored workflows (`L4w`) also occur |

**Output and planning horizon do not uniquely determine decision authority.** A report-generation workflow can be L3w without a learned agent policy. A prompted ReAct or Search-o1 configuration is an **L1/L2 boundary case** under the survey's criterion. SFT and distillation can learn a decision policy just as RL can; an RL label alone does not determine a level. See [the assignment rules and boundary cases](docs/taxonomy.md).

## Paper figures

The four capability diagrams below come directly from the authors' standalone PDFs. Click a preview for the full PDF; see the [gallery](docs/figures.md) for source-version notes and attribution.

| Planning and task control · Figure 2 | Information acquisition and grounding · Figure 3 |
| --- | --- |
| [![Planning and task control](assets/paper/fig02-planning.png)](assets/paper/fig02-planning.pdf) | [![Information acquisition and grounding](assets/paper/fig03-acquisition.png)](assets/paper/fig03-acquisition.pdf) |
| **Memory and context management · Figure 4** | **Synthesis, reasoning, and generation · Figure 5** |
| [![Memory and context management](assets/paper/fig04-memory.png)](assets/paper/fig04-memory.pdf) | [![Synthesis, reasoning, and generation](assets/paper/fig05-synthesis.png)](assets/paper/fig05-synthesis.pdf) |

[Browse the illustrated capability index →](docs/capabilities.md)

## Representative systems

The selections below provide an entry point. The [full catalog](docs/catalog.md) includes capability methods, training methods, benchmarks, and related surveys. Descriptions and labels refer to the cited configuration, not every version of a project. **Extended** marks additions beyond the published survey.

<!-- SYSTEMS:START -->

### L0 — Static retrieval

| System | Classification / role | Resource |
| --- | --- | --- |
| [RAG](docs/catalog.md#rag2020) | L0 | [Paper](https://arxiv.org/abs/2005.11401) |
| [GraphRAG](docs/catalog.md#graphrag) | L0 (fixed-control configuration) | [Paper](https://arxiv.org/abs/2404.16130) |

### L1 — Workflow search

| System | Classification / role | Resource |
| --- | --- | --- |
| [Self-ask](docs/catalog.md#selfask) | L1 | [Paper](https://arxiv.org/abs/2210.03350) |
| [IRCoT](docs/catalog.md#ircot) | L1 | [Paper](https://arxiv.org/abs/2212.10509) · [Repository](https://github.com/StonyBrookNLP/ircot) |
| [FLARE](docs/catalog.md#flare) | L1 | [Paper](https://arxiv.org/abs/2305.06983) · [Repository](https://github.com/jzbjyb/FLARE) |
| [Self-RAG](docs/catalog.md#selfrag) | L1 under the survey criterion | [Paper](https://arxiv.org/abs/2310.11511) |
| [Adaptive-RAG](docs/catalog.md#adaptiverag) | L1 | [Paper](https://arxiv.org/abs/2403.14403) · [Repository](https://github.com/starsuzi/Adaptive-RAG) |
| [CRAG](docs/catalog.md#crag) | L1 | [Paper](https://arxiv.org/abs/2401.15884) |
| [RQ-RAG](docs/catalog.md#rqrag) | L1 | [Paper](https://arxiv.org/abs/2404.00610) · [Repository](https://github.com/chanchimin/RQ-RAG) |

### L1/L2 — Prompted boundary cases

| System | Classification / role | Resource |
| --- | --- | --- |
| [ReAct](docs/catalog.md#react) | L1/L2 (prompted variant) | [Paper](https://arxiv.org/abs/2210.03629) |
| [Search-o1](docs/catalog.md#searcho1) | L1/L2 | [Paper](https://arxiv.org/abs/2501.05366) · [Repository](https://github.com/RUC-NLPIR/Search-o1) |

### L2 — Agentic DeepSearch

| System | Classification / role | Resource |
| --- | --- | --- |
| [Search-R1](docs/catalog.md#searchr1) | L2 | [Paper](https://arxiv.org/abs/2503.09516) · [Repository](https://github.com/PeterGriffinJin/Search-R1) |
| [R1-Searcher](docs/catalog.md#r1searcher) | L2 | [Paper](https://arxiv.org/abs/2503.05592) |
| [ReSearch](docs/catalog.md#research) | L2 | [Paper](https://arxiv.org/abs/2503.19470) |
| [ZeroSearch](docs/catalog.md#zerosearch) | L2 | [Paper](https://arxiv.org/abs/2505.04588) |
| [DeepRetrieval](docs/catalog.md#deepretrieval) | L2 in Table 5 | [Paper](https://arxiv.org/abs/2503.00223) · [Repository](https://github.com/pat-jj/DeepRetrieval) |
| [IKEA](docs/catalog.md#iker) | L2 | [Paper](https://arxiv.org/abs/2505.07596) |
| [DeepDiver](docs/catalog.md#deepdiver) | L2 | [Paper](https://arxiv.org/abs/2505.24332) |
| [WebDancer](docs/catalog.md#webdance) | L2 | [Paper](https://arxiv.org/abs/2505.22648) · [Repository](https://github.com/Alibaba-NLP/DeepResearch) |
| [WebSailor](docs/catalog.md#websailor) | L2-oriented search | [Paper](https://arxiv.org/abs/2507.02592) |
| [OpenSeeker](docs/catalog.md#openseeker) | L2-oriented search | [Paper](https://arxiv.org/abs/2603.15594) |

### L3 — Reports and DeepResearch

| System | Classification / role | Resource |
| --- | --- | --- |
| [STORM](docs/catalog.md#storm) | L3w | [Paper](https://arxiv.org/abs/2402.14207) |
| [AutoSurvey](docs/catalog.md#autosurvey) | L3w | [Paper](https://arxiv.org/abs/2406.10252) · [Repository](https://github.com/AutoSurveys/AutoSurvey) |
| [WebThinker](docs/catalog.md#webthinker) | L3p | [Paper](https://arxiv.org/abs/2504.21776) · [Repository](https://github.com/RUC-NLPIR/WebThinker) |
| [WebWeaver](docs/catalog.md#webweaver) | L3p in Table 3 | [Paper](https://arxiv.org/abs/2509.13312) |
| [OpenScholar](docs/catalog.md#openscholar) | Report synthesis; authority not assigned here | [Paper](https://arxiv.org/abs/2411.14199) |
| [SurveyX](docs/catalog.md#surveyx) | Report synthesis; authority not assigned here | [Paper](https://arxiv.org/abs/2502.14776) |
| [Tongyi DeepResearch](docs/catalog.md#team2025tongyi) | Research agent; consult the reported configuration | [Paper](https://arxiv.org/abs/2510.24701) |
| [PaperQA2](docs/catalog.md#paperqa2) · **extended** | Literature synthesis workflow; learned decision authority not assigned | [Paper](https://arxiv.org/abs/2409.13740) |

### L4 — Scientific workflows and discovery components

| System | Classification / role | Resource |
| --- | --- | --- |
| [The AI Scientist](docs/catalog.md#aiscientist) | L4w | [Paper](https://arxiv.org/abs/2408.06292) · [Repository](https://github.com/SakanaAI/AI-Scientist) |
| [The AI Scientist-v2](docs/catalog.md#aiscientistv2) | L4-oriented scientific workflow | [Paper](https://arxiv.org/abs/2504.08066) · [Repository](https://github.com/SakanaAI/AI-Scientist-v2) |
| [AI Co-Scientist](docs/catalog.md#aicoscientist) | L4w | [Paper](https://arxiv.org/abs/2502.18864) |
| [Coscientist](docs/catalog.md#coscientist) | L4-oriented chemical experimentation | [Paper](https://doi.org/10.1038/s41586-023-06792-0) · [Repository](https://github.com/gomesgroup/coscientist) |
| [STELLA](docs/catalog.md#stella) | Scientific research component; no blanket level assignment | [Paper](https://arxiv.org/abs/2507.02004) |
| [Popper](docs/catalog.md#popper) | Hypothesis-validation component | [Paper](https://arxiv.org/abs/2502.09858) |
| [AgentRxiv](docs/catalog.md#agentrxiv) | Collaborative research infrastructure | [Paper](https://arxiv.org/abs/2503.18102) |
| [ResearchTown](docs/catalog.md#researchtown) | Research-community simulation | [Paper](https://arxiv.org/abs/2412.17767) |
| [Kosmos](docs/catalog.md#kosmos) · **extended** | Scientific discovery workflow; decision authority not independently assigned | [Paper](https://arxiv.org/abs/2511.02824) |
| [Robin](docs/catalog.md#robin) · **extended** | Laboratory-in-the-loop scientific workflow; human participation is explicit | [Paper](https://arxiv.org/abs/2505.13400) |
| [Empirical Research Assistance (ERA)](docs/catalog.md#era) · **extended** | Scientific software optimization; discovery evidence is task-specific | [Paper](https://arxiv.org/abs/2509.06503) |

<!-- SYSTEMS:END -->

## Four capabilities

| Capability | What changes along the spectrum? | Entry points |
| --- | --- | --- |
| **Planning and task control** | From an authored sequence to adaptive investigations and experiment loops | [ReAct](docs/catalog.md#react), [ManuSearch](docs/catalog.md#manusearch), [WebWeaver](docs/catalog.md#webweaver) |
| **Information acquisition and grounding** | From a fixed retrieval call to deciding whether, when, and what to retrieve | [Search-R1](docs/catalog.md#searchr1), [IKEA](docs/catalog.md#iker), [WebWatcher](docs/catalog.md#webwatcher) |
| **Memory and context management** | From transient context to structured, persistent, and selectively retained research experience | [MemGPT](docs/catalog.md#memgpt), [ReSum](docs/catalog.md#resum), [AgentFold](docs/catalog.md#agentfold) |
| **Synthesis, reasoning, and generation** | From grounded answers to coherent reports and testable knowledge claims | [STORM](docs/catalog.md#storm), [SAFE](docs/catalog.md#safe), [Popper](docs/catalog.md#popper) |

→ [Browse the capability index](docs/capabilities.md).

## Training and inference

The survey separates **where a method acts** from **which capability it serves**. Data synthesis changes the training distribution; SFT, RL, and distillation change model behavior; inference scaling and context management change how a trained system uses its resources.

→ [Browse methods by intervention stage](docs/optimization.md), including WebShaper, AgentFrontier, WebDancer, Search-R1, on-policy distillation, BrowseConf, ReSum, and AgentFold.

## Benchmarks and evaluation

| Intended product | What should be checked? | Example resources |
| --- | --- | --- |
| Answer | Correctness, evidence retrieval, and attribution | SimpleQA, MultiHop-RAG |
| Autonomous information seeking | Answer quality, tool/action traces, calibration, and search budget | GAIA, WebArena, BrowseComp, BrowseComp-Plus |
| Research report | Coverage, organization, claim–citation support, and task-specific rubrics | DeepResearch Bench, ReportBench, ResearchRubrics |
| Scientific investigation | Novelty, feasibility, executed experiments, reproducibility, and falsification | DiscoveryBench, DiscoveryWorld, PaperBench, RE-Bench |

These are **evaluation entry points, not a universal leaderboard**. A benchmark can test one capability without certifying an entire level. PaperBench measures replication, for example, which must not be equated with new scientific discovery. Cross-system scores also depend on backbone, tool access, evaluation date, and budget.

→ [Read the evaluation guide and benchmark catalog](docs/evaluation.md).

## Open research questions

- **From report to discovery:** how can an agent turn a plausible hypothesis into an executable, falsifiable, and reproducible investigation?
- **Learnable research memory:** what should an agent write, retrieve, revise, and forget across tasks?
- **Self-improvement:** how can experience improve future research without amplifying errors or exploiting the evaluator?
- **Multimodal evidence:** how should claims be grounded in tables, charts, screenshots, and experimental observations?
- **Trust and human collaboration:** where should people intervene, and how should systems preserve evidence, permissions, and responsibility?
- **Cost-aware capability:** which level is sufficient for the task, and what does additional autonomy cost?

→ [Detailed questions and evaluation targets](docs/research-directions.md).

## Scope and updates

The published survey covers work from **2020 through March 2026 and selected later publications**. This repository begins with a curated subset of that literature. It is not an exhaustive systematic review. Dates in the catalog follow the survey bibliography where available and may differ from the first arXiv posting date.

<!-- STATS:START -->

**Collection:** 130 resources (95 survey entries + 35 extended readings) · 54 entries with confirmed repository links · 130 primary URLs checked. Most recent primary-link check: **2026-12-05**.

<!-- STATS:END -->

Works beyond the survey are marked `community-update` in the metadata and **extended** in the indexes. This includes earlier foundations omitted from the article as well as later publications. The [updates page](docs/updates.md) separates these works from backfills of existing survey references. Original entries retain bibliography years; additions explicitly note when a year is the first preprint posting. Classification is an interpretation under this survey's framework, not an endorsement by the authors of a listed system. Missing code links mean that a link has not been confirmed in this catalog; they do not establish that code is unavailable.

[Changelog](CHANGELOG.md) · [Curation policy](CONTRIBUTING.md) · [Repository structure](docs/maintenance.md)

## Contributing

We welcome missing papers, official code links, benchmark updates, and evidence-backed corrections. Please include a primary source and explain the relevant capability or research stage. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

## Citation

If this survey informs your research, please cite:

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

[Download BibTeX](citation.bib) · [Machine-readable citation](CITATION.cff)

## Related collections

Useful complementary collections include [Awesome Deep Research](https://github.com/Peilin-FF/Awesome-Deep-Research), [Deep Research Projects](https://github.com/scienceaix/deepresearch), [Awesome GraphRAG](https://github.com/DEEP-PolyU/Awesome-GraphRAG), and [Awesome Multi-Agent for Science](https://github.com/AI4Collaboration/AwesomeMultiAgentForScience). Their category-based navigation, separation of papers and benchmarks, and explicit inclusion criteria informed this repository's organization.

The repository's original text, metadata arrangement, compact SVG overview, and scripts are available under the [MIT license](LICENSE). The survey figure PDFs and their previews in `assets/paper/` retain the paper's CC BY-NC-ND 4.0 terms and are excluded from MIT; see the [figure asset notice](assets/paper/NOTICE.md). Other linked papers, code, datasets, logos, and third-party materials retain their own licenses.
