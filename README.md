# Awesome Deep Research Spectrum

**From retrieval to discovery — papers, systems, methods, and evaluation across L0–L4.**

[Paper](https://doi.org/10.1631/ENG.ITEE.2026.0188) · [IEEE Xplore](https://ieeexplore.ieee.org/document/11821097) · [All papers](docs/catalog.md) · [Reading paths](docs/reading-paths.md) · [中文导读](README.zh-CN.md)

[![Deep research spectrum: from retrieval and grounded answers to reports and scientific discovery](assets/paper/fig01-spectrum.png)](assets/paper/fig01-spectrum.pdf)

*Figure 1 from our survey.* [Original PDF](assets/paper/fig01-spectrum.pdf) · [Figure notes and attribution](docs/figures.md#figure-1)

How does an AI system progress from finding information to writing a research report and testing a scientific hypothesis? We organize this literature by **what the system delivers and how far ahead it plans**, while recording **decision authority separately**. This collection accompanies *From retrieval to discovery: a capability-centric survey of the deep research spectrum* and extends its reading list.

This homepage follows the whole survey, from its motivation and classification to capabilities, optimization, evaluation, challenges, future directions, and conclusions. The chapter pages provide deeper explanations, all associated reading, and the remaining original figures.

**Read the survey overview:** [Motivation](#1-motivation-and-main-idea) · [L0–L4 spectrum](#2-the-deep-research-spectrum) · [Core capabilities](#3-core-capabilities) · [Optimization](#4-training-and-inference) · [Data and evaluation](#5-datasets-environments-and-evaluation) · [Challenges](#6-challenges-and-their-dependencies) · [Future directions](#7-future-directions) · [Conclusions](#8-conclusions-and-practical-takeaways)

## 1. Motivation and main idea

Retrieval-augmented generation, search agents, report-writing systems, and autonomous-science projects are often discussed as separate research areas. Yet they reuse many of the same components, and their names can hide important differences. A system that follows a sophisticated search workflow may have no learned decision policy; one that writes a polished report may still lack the ability to design and test a scientific hypothesis. Comparing them only by model size, tool access, or a shared benchmark score misses these distinctions.

The survey connects these areas through an **L0–L4 capability spectrum**. It asks three questions: **What does the system deliver? How far ahead must it plan? Who or what controls its decisions?** Output granularity and planning horizon determine the level, while decision authority is recorded separately. The recurring capabilities are planning, information acquisition, memory, and synthesis. Their composition changes as the task grows from answering a question to conducting an investigation.

Our method is a comparative synthesis of system designs, training recipes, and evaluation protocols. The survey supplies operational assignment rules, examines boundary cases, and maps techniques and benchmarks to the capability they actually test. It is a framework for reading the literature, rather than a new agent or a controlled cross-system leaderboard. Its central working hypothesis is that progress depends on strengthening the capability that constrains the intended research product.

**Keywords:** deep research · retrieval-augmented generation · search agents · planning · memory · evidence grounding · autonomous scientific discovery.

## 2. The deep research spectrum

The five levels describe increasingly demanding research products. They are not a guarantee that a higher-level system performs better on every task, and they do not imply a single training recipe. The L1/L2 boundary group makes prompted decision makers visible without introducing an additional level.

Below are **all systems and scientific components currently indexed in each level group**, organized by method family. **†** marks extended reading beyond the published survey. Each linked record explains the method and its classification; each level guide adds supporting methods and benchmarks.

<!-- SYSTEMS:START -->

| Level guide | Research product | What to understand | Entries |
| --- | --- | --- | --- |
| [L0 · Static retrieval](docs/level-l0.md) | Snippet / retrieved answer | How are evidence retrieval and generation connected? | 5 |
| [L1 · Workflow search](docs/level-l1.md) | Aggregated answer | How does an authored workflow decompose, retrieve, and revise? | 15 |
| [L1/L2 · Prompted decision makers](docs/level-boundary.md) | Evidence-seeking answer | Which decisions are made during inference, and which policy was trained? | 3 |
| [L2 · Agentic DeepSearch](docs/level-l2.md) | Evidence-grounded answer | How is the retrieval decision learned, and when is more search useful? | 19 |
| [L3 · Reports and DeepResearch](docs/level-l3.md) | Coherent research report | How are broad evidence gathering and document-wide synthesis coordinated? | 12 |
| [L4 · Scientific investigation and discovery](docs/level-l4.md) | Tested new-knowledge claim | Which parts of an idea–experiment–revision cycle are demonstrated? | 23 |

### L0 · Static retrieval

The starting point connects a retriever to a generator through a predetermined retrieval schedule. RAG combines retrieved passages with generation; REALM and Atlas explore retrieval-augmented learning, while FiD combines evidence from multiple passages in the decoder. A stronger retriever or a larger index can improve the evidence available without giving the model authority to decide a new sequence of research actions.

- **Retrieval-augmented models:** [RAG](docs/catalog.md#rag2020) · [REALM](docs/catalog.md#realm) · [Fusion-in-Decoder (FiD)](docs/catalog.md#fid) · [Atlas](docs/catalog.md#atlas).
- **Corpus structure and global retrieval:** [GraphRAG](docs/catalog.md#graphrag).

**Boundary to keep in view:** fixed control is the important distinction here. GraphRAG's global summaries can support broader answers than a snippet, so its fixed-control configuration should not be read as proof that every GraphRAG output has L0 granularity.

[Methods, individual system descriptions, and evaluation →](docs/level-l0.md)

### L1 · Workflow search

An authored workflow decomposes the question, alternates retrieval with reasoning, revises a query, or reviews conflicting evidence. Its answer aggregates information over several steps. Self-ask and IRCoT expose this interleaving; routing, critique, and query-refinement methods improve individual decisions inside the workflow. Branching interpretations and evidence review can broaden coverage while the overall procedure remains specified by the designer.

- **Decomposition, interleaving, and consolidation:** [Self-ask](docs/catalog.md#selfask) · [IRCoT](docs/catalog.md#ircot) · [Iter-RetGen](docs/catalog.md#iterretgen) · [Demonstrate–Search–Predict (DSP)](docs/catalog.md#dsp) · [Chain-of-Knowledge (CoK)](docs/catalog.md#chainofknowledge) · [ReSP](docs/catalog.md#resp).
- **Retrieval signals, routing, and query refinement:** [FLARE](docs/catalog.md#flare) · [Self-RAG](docs/catalog.md#selfrag) · [Adaptive-RAG](docs/catalog.md#adaptiverag) · [CRAG](docs/catalog.md#crag) · [RQ-RAG](docs/catalog.md#rqrag) · [DRAGIN](docs/catalog.md#dragin).
- **Branching interpretations and evidence review:** [Tree of Clarifications](docs/catalog.md#treeofclarifications) · [Tree of Reviews](docs/catalog.md#treeofreviews) · [FAIR-RAG](docs/catalog.md#fairrag2).

**What changes at the next boundary?** Training a retriever, a confidence signal, or a router alone does not establish an end-to-end learned retrieval policy. The assignment depends on how the system's decisions are produced, not simply on whether some component was trained.

[Methods, individual system descriptions, and evaluation →](docs/level-l1.md)

### L1/L2 · Prompted decision makers

Prompted agents can choose tools and issue new searches during inference. ReAct interleaves reasoning and action, Search-o1 integrates search into a reasoning process, and Open Deep Search combines search tools with prompted control. These systems make adaptive decisions, but that fact alone does not demonstrate that the retrieval decision policy was learned end to end.

- **Reasoning and acting with prompted control:** [ReAct](docs/catalog.md#react) · [Search-o1](docs/catalog.md#searcho1) · [Open Deep Search](docs/catalog.md#opendeepsearch).

**Why keep a separate group?** These are the survey's L1/L2 boundary cases, not a sixth level. Inspect the cited configuration and training evidence before calling a prompted decision maker L2.

[Methods, individual system descriptions, and evaluation →](docs/level-boundary.md)

### L2 · Agentic DeepSearch

At L2, a learned policy decides whether, when, and what to retrieve in pursuit of an evidence-grounded answer. Search-R1, R1-Searcher, and ReSearch integrate retrieval with policy learning. Other systems isolate query construction, knowledge-boundary decisions, difficulty-adaptive effort, or training in simulated search environments. The central capability is reliable information seeking over a multi-step trajectory; the useful result is an answer supported by the evidence collected.

- **Learning to reason and search:** [WebGPT](docs/catalog.md#webgpt) · [Search-R1](docs/catalog.md#searchr1) · [R1-Searcher](docs/catalog.md#r1searcher) · [ReSearch](docs/catalog.md#research) · [ZeroSearch](docs/catalog.md#zerosearch).
- **Query quality and adaptive search effort:** [DeepRetrieval](docs/catalog.md#deepretrieval) · [IKEA](docs/catalog.md#iker) · [DeepDiver](docs/catalog.md#deepdiver).
- **Long-horizon browsing and difficult-task synthesis:** [WebDancer](docs/catalog.md#webdance) · [WebSailor](docs/catalog.md#websailor) · [WebSailor-V2](docs/catalog.md#websailorv2) · [DeepDive](docs/catalog.md#deepdive) · [WebExplorer](docs/catalog.md#webexplorer).
- **Data efficiency, compact agents, and verification:** [OpenSeeker](docs/catalog.md#openseeker) · [Marco DeepResearch](docs/catalog.md#marcodr) · [DR-Venus](docs/catalog.md#drvenus) · [AgentCPM-Explore](docs/catalog.md#agentcpm) · [REDSearcher](docs/catalog.md#redsearcher).
- **Interaction scaling and the report boundary:** [MiroThinker](docs/catalog.md#mirothinker).

**Training route and level are different questions.** Supervised learning, reinforcement learning, or distillation can produce the relevant policy. OpenSeeker illustrates an SFT-based route; a result on one browsing benchmark does not establish that the same recipe replaces RL across environments or tasks.

[Methods, individual system descriptions, and evaluation →](docs/level-l2.md)

### L3 · Reports and DeepResearch

The product becomes a coherent research report. A system must decide what the report should cover, gather evidence across subtopics, revise an outline, maintain state over a long investigation, and reconcile sources when drafting. STORM and AutoSurvey show how an authored workflow can support report-level synthesis; other systems interleave research, evolving outlines, and writing. Scientific-answer and survey-generation frameworks are included with their task-specific role notes.

- **Outlines, section writing, and user-guided research:** [STORM](docs/catalog.md#storm) · [Co-STORM](docs/catalog.md#costorm) · [AutoSurvey](docs/catalog.md#autosurvey) · [SurveyX](docs/catalog.md#surveyx) · [SurveyForge](docs/catalog.md#surveyforge) · [SurveyGen / QUAL-SG](docs/catalog.md#surveygen).
- **Scholarly evidence and citation-backed synthesis:** [OpenScholar](docs/catalog.md#openscholar) · [PaperQA2](docs/catalog.md#paperqa2) †.
- **Interleaved investigation and evolving reports:** [WebThinker](docs/catalog.md#webthinker) · [WebWeaver](docs/catalog.md#webweaver) · [WebResearcher](docs/catalog.md#webresearcher) · [Tongyi DeepResearch](docs/catalog.md#team2025tongyi).

**Report generation does not by itself prove learned control.** The survey distinguishes workflow-orchestrated L3w from policy-driven L3p systems. A dynamic outline is evidence of adaptive planning, but the training record is still needed to establish a learned policy. Individual guide entries explain configuration-dependent assignments.

[Methods, individual system descriptions, and evaluation →](docs/level-l3.md)

### L4 · Scientific investigation and discovery

The intended product is a tested new-knowledge claim, supported by a cycle of hypothesis formation, experiment design, execution, analysis, and revision. Computational scientists, laboratory assistants, hypothesis generators, and research communities address different portions of this cycle. Useful progress includes making an experiment executable, seeking evidence against an idea, and retaining failed as well as successful investigations for later work.

- **Integrated computational research workflows:** [The AI Scientist](docs/catalog.md#aiscientist) · [The AI Scientist-v2](docs/catalog.md#aiscientistv2) · [Agent Laboratory](docs/catalog.md#agentlab) · [MLR-Copilot](docs/catalog.md#mlrcopilot) · [AI-Researcher](docs/catalog.md#airesearcher) · [Kosmos](docs/catalog.md#kosmos) † · [Empirical Research Assistance (ERA)](docs/catalog.md#era) † · [Agon](docs/catalog.md#agon) †.
- **Hypothesis generation, critique, and falsification:** [AI Co-Scientist](docs/catalog.md#aicoscientist) · [ResearchAgent](docs/catalog.md#researchagent) · [MOOSE-Chem](docs/catalog.md#moosechem) · [VirSci / Virtual Scientists](docs/catalog.md#virsci) † · [Popper](docs/catalog.md#popper) · [AutoSR](docs/catalog.md#autosr) †.
- **Domain tools, laboratory work, and human collaboration:** [Coscientist](docs/catalog.md#coscientist) · [ChemCrow](docs/catalog.md#chemcrow) · [Biomni](docs/catalog.md#biomni) † · [Robin](docs/catalog.md#robin) † · [LabOS](docs/catalog.md#labos) · [STELLA](docs/catalog.md#stella).
- **Shared research experience and evolving teams:** [AgentRxiv](docs/catalog.md#agentrxiv) · [ResearchTown](docs/catalog.md#researchtown) · [EvoScientist](docs/catalog.md#evoscientist) †.

**The evidence bar rises with the claim.** A novel-sounding idea, reproduced result, simulated discovery, and externally validated finding are different outcomes. This group includes complete workflows and scientific components; inclusion is not certification of an autonomous scientist. The guide records each contribution's role, and authored L4w workflows remain distinct from learned control.

[Methods, individual system descriptions, and evaluation →](docs/level-l4.md)

<!-- SYSTEMS:END -->

### Three transition boundaries to investigate

The survey highlights three of the four transitions between adjacent levels. **L1 → L2** concerns the migration of retrieval decisions from an authored procedure to a learned policy. **L2 → L3** adds long-horizon planning, persistent research state, and report-wide synthesis. **L3 → L4** adds the obligation to establish verifiable novelty through investigation or experimentation. These are proposed concentrations of difficult research problems, not proven universal thresholds. Authored report and scientific workflows also show why output level and decision authority must be read together.

[Assignment rules and boundary cases](docs/taxonomy.md) · [All level guides](docs/levels.md) · [Back to overview](#1-motivation-and-main-idea)

## 3. Core capabilities

The same four capabilities recur throughout the spectrum. What changes is their required depth, their interaction, and the consequences of failure.

### Planning and task control

Planning determines how an investigation is decomposed, how actions depend on one another, and when a plan should change. Parallel decomposition can collect independent evidence; sequential chains allow each result to inform the next search; tree search explores alternative reasoning or research paths. [Least-to-most prompting](docs/catalog.md#leasttomost), [IRCoT](docs/catalog.md#ircot), [Tree of Thoughts](docs/catalog.md#tot), and [LATS](docs/catalog.md#lats) illustrate different structures rather than interchangeable solutions.

Control can reside in one agent or be distributed among planners, searchers, readers, and reviewers. [ManuSearch](docs/catalog.md#manusearch), [Co-STORM](docs/catalog.md#costorm), and [ResearchTown](docs/catalog.md#researchtown) make different choices about specialization and coordination. More agents introduce communication, evidence-sharing, and error-propagation problems of their own. At L3, the planner must preserve document-wide goals while revising local searches; at L4, it must handle experimental dependencies, budgets, and negative results.

[Planning chapter, all associated methods, and Figure 2 →](docs/capabilities.md#planning-and-task-control)

### Information acquisition and grounding

Acquisition combines **whether to retrieve, when to retrieve, and what to retrieve** with a choice of tools and evidence sources. A fixed corpus, live search engine, browser, code sandbox, and physical instrument offer different observations and actions. Learned query generation, knowledge-boundary arbitration, and difficulty-adaptive search address different parts of the decision. Examples include [DeepRetrieval](docs/catalog.md#deepretrieval), [IKEA](docs/catalog.md#iker), and [DeepDiver](docs/catalog.md#deepdiver).

Finding material is only the first step. The agent must rank candidate passages, compress relevant context, assess source credibility, and reconcile conflicts between sources or between retrieved evidence and internal knowledge. [RankGPT](docs/catalog.md#rankgpt) supports passage ordering; [CoVe](docs/catalog.md#cove) introduces verification questions; [FAIR-RAG](docs/catalog.md#fairrag2) studies faithful refinement. The useful acquisition target is evidence that improves a decision or supports a claim, rather than the largest number of search calls.

[Acquisition chapter, all associated methods, and Figure 3 →](docs/capabilities.md#information-acquisition-and-grounding)

### Memory and context management

Research state includes evidence, source provenance, unresolved questions, decisions, and failed attempts. The survey treats memory as a lifecycle: **consolidate, index, update, and forget**. Unstructured summaries are compact, while relational tables, trees, and knowledge graphs can preserve explicit relationships. [MemGPT](docs/catalog.md#memgpt), [AriGraph](docs/catalog.md#arigraph), [A-MEM](docs/catalog.md#amem), and [Mem0](docs/catalog.md#mem0) make different tradeoffs between organization, retrieval, and maintenance.

Long-context access does not by itself solve long-term memory. Repeated compression can erase evidence needed later, and outdated beliefs can survive even after a source changes. [ReSum](docs/catalog.md#resum) and [AgentFold](docs/catalog.md#agentfold) manage extended trajectories through summarization or folding; [CraniMem](docs/catalog.md#cranimem) explores bounded retention; [AgentRxiv](docs/catalog.md#agentrxiv) connects memory to accumulated research experience. The important question is what useful, traceable information survives across steps and tasks.

[Memory chapter, all associated methods, and Figure 4 →](docs/capabilities.md#memory-and-context-management)

### Synthesis, reasoning, and generation

Synthesis integrates plans, evidence, and memory into an answer, report, or scientific claim. At L2, the central requirement is an evidence-grounded answer. At L3, synthesis must also maintain coverage, a coherent argument, consistent terminology, and a useful document structure. Dynamic outlines, sectioned writing, and interleaved research and drafting offer different ways to coordinate this process. [STORM](docs/catalog.md#storm), [WebWeaver](docs/catalog.md#webweaver), and [WebThinker](docs/catalog.md#webthinker) illustrate these design choices.

Grounding requires a traceable relation between a claim and its evidence. [LongCite](docs/catalog.md#longcite) and [OpenScholar](docs/catalog.md#openscholar) address citation-supported generation; [SAFE](docs/catalog.md#safe) checks individual factual claims against search results. Multimodal reports extend attribution to table cells and chart content, while slides and posters change the output format. At L4, faithful synthesis of existing sources remains necessary, but a new scientific claim additionally needs evidence that tests its novelty and validity.

[Synthesis chapter, all associated methods, and Figure 5 →](docs/capabilities.md#synthesis-reasoning-and-generation)

### How the capabilities compose

An investigation forms a loop: planning requests evidence, acquisition supplies observations, memory retains and revises state, and synthesis exposes gaps that trigger further work. A strong component cannot always compensate for a weak one. Better retrieval may have little effect if a report loses its sources during compression; more writing capacity cannot validate an untested hypothesis. The survey therefore proposes a migrating bottleneck: acquisition decisions at L2, planning and memory at L3, and verifiable novelty at L4. This is a hypothesis to test with controlled component ablations.

[Component interfaces and comparison designs →](docs/system-design.md) · [All original figure PDFs →](docs/figures.md)

## 4. Training and inference

Optimization can change the task distribution, model parameters, or behavior at inference time. These interventions serve different capabilities and are often combined in one system.

| Route | What changes | Main question |
| --- | --- | --- |
| Data and environment construction | Tasks, examples, tools, and interaction trajectories | Does training expose the agent to the decisions it must make? |
| Training-free optimization | Prompts, decomposition, orchestration, and search structure | Can a better procedure improve the existing model's behavior? |
| Supervised fine-tuning (SFT) | Parameters learned from successful or curated trajectories | Can demonstrated behavior become a reliable decision policy? |
| Agentic reinforcement learning (RL) | Parameters optimized against outcome or process feedback | Can exploration discover useful actions and assign credit correctly? |
| On-policy distillation | Student behavior trained on feedback for its own trajectories | Can stronger feedback improve states the student actually encounters? |
| Inference-time and context optimization | Effort, tool scheduling, search depth, and retained state | How much computation and context does this task warrant? |

**Data and environments.** Task synthesis, environment diversity, and trajectory curation shape what a policy can learn. [WebShaper](docs/catalog.md#webshaper) constructs information-seeking tasks; [AgentFrontier](docs/catalog.md#agentfrontier) targets tasks near an agent's capability frontier; [environment scaling](docs/catalog.md#envscaling) broadens training experience. Data quality, coverage, and leakage matter alongside the number of examples. A reproducible simulator can reduce training cost, but transfer to live search still requires evaluation.

**Training-free methods and SFT.** Prompting and workflow design organize the capabilities of an existing model. SFT can then teach a model to reproduce tool-use trajectories or retrieval decisions. The relevant distinction is what was learned: training a local signal differs from learning the decision policy. Curated demonstrations can be especially effective in a well-specified task distribution, but successful imitation does not demonstrate recovery from every unseen failure.

**Agentic RL.** Policies may optimize final-answer rewards, process rewards, or verifier feedback. PPO and [GRPO](docs/catalog.md#grpo) provide optimization machinery; [StepSearch](docs/catalog.md#stepsearch) and [E-GRPO](docs/catalog.md#repurposing) offer finer reward signals; [DAPO](docs/catalog.md#dapo) addresses aspects of training stability. Long trajectories, stochastic tools, and delayed outcomes make credit assignment difficult. Reward improvements should be checked against actual task success and grounded behavior.

**Distillation and inference.** [On-policy distillation](docs/catalog.md#gkd) trains on student-generated trajectories, reducing the mismatch between demonstration states and the states the student visits. At deployment, [BrowseConf](docs/catalog.md#browseconf) adjusts effort using confidence, while context management preserves useful state over long runs. More inference effort can help, but repeated search, latency, and verification cost must be measured alongside quality.

**What the evidence supports.** SFT, offline synthesis, and distillation challenge the idea that a full RL pipeline is always necessary. The survey treats this as a limited, task-dependent observation: available comparisons do not establish that RL is dispensable in general. Training recipe, learned capability, and output level should be reported separately.

[Full optimization chapter and method lists →](docs/optimization.md)

## 5. Datasets, environments, and evaluation

### Three different roles for data

**Training datasets** supply questions, research tasks, demonstrations, or trajectories that shape behavior. Their useful diversity includes different evidence requirements, tool sequences, task lengths, and recoverable failures. **Interaction environments** determine what an agent can observe and do: static corpora, search engines, browser interfaces, code execution, simulations, and laboratories impose different constraints. **Evaluation benchmarks** measure specified outcomes under a protocol. A dataset can be valuable in one role without validating the others.

The environment is part of the experiment. [WebArena](docs/catalog.md#webarena) provides controlled web interaction, while live browsing introduces changing pages, search rankings, and access failures. [DiscoveryWorld](docs/catalog.md#discoveryworld) tests investigation in a simulation; computational research and physical experiments require different execution and safety arrangements. Record the environment version, available tools, and human intervention when reporting results.

### Match the measurement to the research product

| Target | Evidence to examine | Example reading routes |
| --- | --- | --- |
| Short and aggregated answers | Correctness, exact match/F1 where appropriate, evidence retrieval | [SimpleQA](docs/catalog.md#simpleqa), [MultiHop-RAG](docs/catalog.md#multihoprag), [FRAMES](docs/catalog.md#frames) |
| Agentic search and web interaction | Answer correctness, claim support, completed actions, calibration, and search cost | [GAIA](docs/catalog.md#gaia), [BrowseComp](docs/catalog.md#browsecomp), [BrowseComp-ZH](docs/catalog.md#browsecompzh), [DeepSearchQA](docs/catalog.md#deepsearchqa) |
| Research reports | Coverage, organization, citation accuracy, consistency, and task-specific rubrics | [DeepResearch Bench](docs/catalog.md#deepresearchbench), [DEER](docs/catalog.md#deer), [ResearchRubrics](docs/catalog.md#researchrubrics), [ReportBench](docs/catalog.md#reportbench) |
| Scientific investigation | Hypothesis quality, feasible execution, falsification, novelty, and reproducibility | [AI Idea Bench](docs/catalog.md#aiideabench), [PaperBench](docs/catalog.md#paperbench), [DiscoveryBench](docs/catalog.md#discoverybench), [RE-Bench](docs/catalog.md#rebench) |
| Cross-cutting components and safety | Memory retention, planning failures, citation support, and robustness to hostile inputs | [MemoryAgentBench](docs/catalog.md#memoryagentbench), [DeepPlanning](docs/catalog.md#deepplanning), [ALCE](docs/catalog.md#alce), [AgentDojo](docs/catalog.md#agentdojo) |

These resources measure different targets; for example, reproducing a paper is not the same as discovering a new result. The [complete evaluation index](docs/evaluation.md) includes every benchmark currently in the collection and describes its purpose.

### From outcome scores to process evidence

As investigations lengthen, a final score hides more of the mechanism. Search traces, step success, failed actions, source selection, and memory changes help diagnose why an answer or report failed. For open-ended outputs, model judges can evaluate a rubric at scale, but they may favor particular styles, positions, or their own model family. Report the judge, rubric, and settings, and use independent checks or expert assessment for consequential claims. Novel scientific findings need appropriate experiments and scrutiny beyond a single model judgment.

Quality must also be read alongside cost: model usage, search calls, wall-clock time, experimental resources, and researcher review effort. Compare systems under matched backbones, tools, budgets, and task sets where possible. The survey's cost profiles are indicative, not controlled measurements of a universal per-level multiplier. Live and contamination-resistant evaluation help, but neither removes the need to disclose the protocol.

[Benchmark descriptions, diagnostic tests, and comparison guidance →](docs/evaluation.md)

## 6. Challenges and their dependencies

### Reliable retrieval decisions

An agent can learn to search without learning to search reliably. Final-answer rewards may not reveal whether a particular call was needed, mistimed, or poorly formulated. Over-search wastes resources, while under-search can leave an answer unsupported. The open problem joins knowledge-boundary awareness, query quality, stopping decisions, calibration, and robustness when tools or task distributions change.

### Memory evolution at scale

Useful research memory must retain provenance, resolve contradictions, revise outdated beliefs, and forget selectively. Current structured and unstructured approaches solve different pieces of this problem. Learning what to write, read, and discard remains difficult, especially when the value of a memory appears only much later. Errors need to be traced through successive updates rather than evaluated only in the final response.

### Instability of agentic RL

Sparse rewards and long action sequences make it difficult to attribute success to a specific decision. Tool failures and changing environments add uncertainty, while reward hacking can improve the training signal without improving research quality. Jointly training planning, acquisition, and memory is harder than optimizing a single action. Stable initialization, better supervision, and comparisons with non-RL alternatives are all relevant research directions.

### Evaluation frontiers

Reports require document-wide reasoning and coherence; discoveries require separating novelty from unsupported invention. Neither is fully captured by short-answer accuracy. Model judging adds its own biases, and static benchmarks can become contaminated or fail to reflect changing evidence. The challenge is to combine outcome quality, process diagnosis, expert assessment, and reproducible execution without making evaluation prohibitively expensive.

### Faithfulness and source grounding

A real citation may still fail to support the associated claim. Sources can disagree, retrieved text can be misleading, and a summary can omit a qualification that changes the meaning. Grounding must preserve the claim-to-source relation through retrieval, memory, and writing, including visual evidence. At L4, source agreement cannot replace an experiment when the claim itself is new.

### Why the challenges must be studied together

An unreliable retrieval decision can introduce weak evidence; compression may then remove its uncertainty; a report can present the resulting memory as established fact. Reusing that output for training can reinforce the error, and a shallow evaluator may fail to detect it. The survey connects these challenges through this propagation chain. Component-isolating comparisons and end-to-end audits are both needed to identify where an intervention actually helps.

[Research questions and concrete study designs →](docs/research-directions.md) · [System design and failure diagnosis →](docs/system-design.md)

## 7. Future directions

### From reports to verifiable discovery

The L3 → L4 frontier requires more than generating a plausible idea. An agent needs to identify what is unknown, search for prior and disconfirming evidence, turn a hypothesis into an executable experiment, and revise or reject it after observing the result. Computational and laboratory workflows expose different constraints on this loop. Useful evidence of progress includes feasible experiments, reproducible artifacts, explicit negative results, and independent assessment of novelty. Idea ratings, replication, and validated new findings should remain separate outcomes.

### Self-improving research agents

Most deployed systems do not continually learn from every investigation they perform. A self-improving loop could select better trajectories, update a policy, distill stronger behavior, or accumulate reusable experience. [EvolveSearch](docs/catalog.md#evolvesearch), [OpenSeeker-v2](docs/catalog.md#openseekerv2), and [AgentRxiv](docs/catalog.md#agentrxiv) address different routes. The hard question is how to improve without repeatedly trusting the agent's own mistakes. Evaluation should distinguish memory-only adaptation from parameter updates and check transfer to held-out task families across successive rounds.

### Multimodal deep research

Relevant evidence may reside in charts, tables, screenshots, audio, video, or experimental observations. A research agent must connect these inputs to precise claims, preserve units and uncertainty, and retain useful visual context over time. [WebWatcher](docs/catalog.md#webwatcher) and [Deep-Reporter](docs/catalog.md#deepreporter) connect this agenda to browsing and reporting. Beyond perception, open problems include cross-modal retrieval, memory, contradiction detection, and evaluation of whether a cited region actually supports a conclusion.

### Creativity, safety, and human–agent collaboration

Research assistance should help people explore useful questions while preserving accountability for consequential actions and claims. This includes equitable source selection, resistance to citation manipulation and benchmark gaming, and clear attribution of contributions and responsibility. Open-web agents also need to handle indirect prompt injection and tool permissions; laboratory workflows add the consequences of physical action. Human review is most useful when placed at uncertain or consequential decisions, rather than added only after a polished report is finished.

[Co-STORM](docs/catalog.md#costorm), [Agent Laboratory](docs/catalog.md#agentlab), and [LabOS](docs/catalog.md#labos) provide different settings for studying collaboration. Compare researcher effort, missed errors, task success, and auditability as well as the agent's independent score. The appropriate amount of autonomy depends on the task: an economical retrieval workflow may suffice for a simple query, while a genuine investigation may require more sustained control.

### Toward general intelligence

Scientific investigation brings together long-horizon planning, persistent memory, reliable tools, evidence-grounded reasoning, and self-correction. That makes it a demanding test of general-purpose agency. The survey presents this connection as an open research agenda, not as a claim that current scientific agents have achieved general intelligence. The unifying question is how far these capabilities can be combined, transferred, and trusted across unfamiliar research problems.

[Expanded research agenda, reading, and proposed experiments →](docs/research-directions.md)

## 8. Conclusions and practical takeaways

The survey offers four synthesized observations, with different strengths of evidence:

1. **Decision authority needs an explicit operational test.** Prompted tool use and a learned retrieval policy should not be conflated; report generation also does not uniquely determine control.
2. **The capability bottleneck appears to migrate.** Acquisition decisions, long-horizon planning and memory, and verifiable novelty become especially important at different stages. Controlled ablations are still needed to test this organizing hypothesis.
3. **Evaluation often lags behind the output being evaluated.** The benchmark landscape makes the mismatch visible: long reports and scientific claims need evidence beyond a short-answer score or a single model judge.
4. **RL is one route to capable research behavior.** SFT, offline data construction, and distillation provide alternatives in some settings; current evidence supports a qualified conclusion, not a universal replacement claim.

For a new project, begin with the required research product, identify the planning horizon and decision authority, then choose the capability improvements and evaluation protocol that match that target. Measure quality and cost together. The practical aim is sufficient, verifiable capability for the investigation, rather than the highest possible autonomy label.

[Chapter reading paths](docs/reading-paths.md) · [Build and compare a system](docs/system-design.md) · [Complete resource catalog](docs/catalog.md) · [Back to top](#awesome-deep-research-spectrum)

## Collection and updates

<!-- STATS:START -->

**Collection:** 208 resources (164 survey entries + 44 extended readings) · 79 entries with confirmed repository links · 208 primary URLs checked. Most recent primary-link check: **2026-12-14**.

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
