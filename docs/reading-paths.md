# Reading paths by survey chapter

[Home](../README.md) · [Full catalog](catalog.md) · [New additions](updates.md) · [Figures](figures.md)

Use these routes to connect the survey's questions to a wider literature. Each route starts with an anchor from the survey and introduces complementary work. **Extended reading** means a work is outside the published survey, including both earlier foundations and later publications; it is not an assertion that all additions are recent. The catalog records coverage and year conventions for each entry.

For complete system lists, use the six [level guides](levels.md). The routes here are thematic sequences through the literature; the capability and benchmark indexes retain every tagged entry. For implementation-oriented reading, continue to [building and comparing a research system](system-design.md).

<a id="planning"></a>

## 1. Planning and task control · Section 3.2

**Question:** When should an agent decompose a task, search over possible plans, or execute independent actions in parallel?

- **Survey anchors:** [ReAct](catalog.md#react), [ManuSearch](catalog.md#manusearch), and [WebWeaver](catalog.md#webweaver).
- **Extended reading:** [ADaPT](catalog.md#adapt) for decomposition triggered by execution difficulty; [LATS](catalog.md#lats) for tree search with feedback; [LLMCompiler](catalog.md#llmcompiler) for dependency-aware parallel tool calls.
- **Test the capability:** [DeepPlanning](catalog.md#deepplanning) examines global constraints and budgets; [Agent Planning Benchmark](catalog.md#agentplanningbench) diagnoses plan quality under feedback, tool failures, and infeasible requests.

Compare the plan representation, replanning trigger, execution dependencies, and resource budget. A better search strategy need not imply that the policy was trained end to end.

**Broaden the comparison:** [Tree of Thoughts](catalog.md#tot), [Tree of Reviews](catalog.md#treeofreviews), and [RAG-Star](catalog.md#ragstar) use different units and feedback for branching search. [AutoGen](catalog.md#autogen) and [MetaGPT](catalog.md#metagpt) provide orchestration perspectives; they are infrastructure rather than standalone level assignments.

<a id="acquisition"></a>

## 2. Information acquisition and grounding · Section 3.3

**Question:** Which evidence representation and retrieval mechanism help when the answer spans many sources?

- **Survey anchors:** [GraphRAG](catalog.md#graphrag), [Search-R1](catalog.md#searchr1), and [IKEA](catalog.md#iker).
- **Extended reading:** [RAPTOR](catalog.md#raptor) retrieves from summary hierarchies; [LightRAG](catalog.md#lightrag) combines graph indexing with two retrieval levels; [HippoRAG](catalog.md#hipporag) introduces associative graph retrieval; [MemoRAG](catalog.md#memorag) uses global memory to form retrieval clues.
- **Visual interaction:** [WebVoyager](catalog.md#webvoyager) connects screenshots to browser actions. [BrowserGym](catalog.md#browsergym) helps compare web agents under a shared environment interface.

Evaluate evidence recall and support separately from final-answer accuracy. Compare index construction and updates as well as query-time cost; retrieval infrastructure and learned retrieval control are different design decisions.

**Foundations now included:** [DPR](catalog.md#dpr), [Contriever](catalog.md#contriever), [REALM](catalog.md#realm), [FiD](catalog.md#fid), and [Atlas](catalog.md#atlas) explain the retriever and reader interfaces. [HyDE](catalog.md#hyde), [Query2doc](catalog.md#query2doc), and [RankGPT](catalog.md#rankgpt) act at different points in query formation and evidence selection.

<a id="memory"></a>

## 3. Memory and context management · Section 3.4

**Question:** What should survive across steps and tasks, and how can memory failures be localized?

- **Survey anchors:** [MemGPT](catalog.md#memgpt), [A-MEM](catalog.md#amem), [ReSum](catalog.md#resum), and [AgentFold](catalog.md#agentfold).
- **Extended reading:** [ReasoningBank](catalog.md#reasoningbank) retains strategies from successful and failed experiences; [MemAgent](catalog.md#memagent) trains segmented reading and memory updates; [MemoRAG](catalog.md#memorag) links a compressed global memory to retrieval.
- **Test the capability:** [LongMemEval](catalog.md#longmemeval) covers updates, time, multi-session reasoning, and abstention; [LoCoMo](catalog.md#locomo) emphasizes long conversations; [MemoryAgentBench](catalog.md#memoryagentbench) includes incremental learning and forgetting; [EvalMem](catalog.md#evalmem) separates encoding, retrieval, and generation defects.

Use conversational benchmarks as component tests. A research-memory evaluation also needs provenance, contradictory evidence, changing hypotheses, and useful reuse across investigations.

<a id="synthesis"></a>

## 4. Synthesis and report generation · Section 3.5

**Question:** Can a system combine evidence into a coherent report with claims that its sources actually support?

- **Survey anchors:** [STORM](catalog.md#storm), [OpenScholar](catalog.md#openscholar), and [SAFE](catalog.md#safe).
- **Extended reading:** [PaperQA2](catalog.md#paperqa2) studies literature search, cited summaries, and contradiction detection; [RARR](catalog.md#rarr) repairs unsupported content after generation.
- **Test the capability:** [ALCE](catalog.md#alce) evaluates citation quality; [FActScore](catalog.md#factscore) checks atomic factual support; [DEEPSYNTH](catalog.md#deepsynth) requires cross-source synthesis and verifiable conclusions; [DeepSynth-Eval](catalog.md#deepsyntheval) isolates survey-writing synthesis with oracle contexts.

Distinguish retrieval coverage, claim support, citation completeness, organization, and novelty. In particular, **DEEPSYNTH and DeepSynth-Eval are different benchmarks**: the former evaluates multi-source information synthesis, while the latter isolates consolidation in survey writing.

**Broaden report synthesis:** compare [Co-STORM](catalog.md#costorm), [SurveyForge](catalog.md#surveyforge), [SurveyGen / QUAL-SG](catalog.md#surveygen), and [WebResearcher](catalog.md#webresearcher) for user participation, outline construction, source quality, and evolving report state. [LongWriter](catalog.md#longwriter) and [LongCite](catalog.md#longcite) isolate output length and citation capabilities.

<a id="training"></a>

## 5. Training agents and their components · Section 4

**Question:** What is optimized, which feedback reaches the policy, and how does training survive long interactions?

- **Survey anchors:** [Search-R1](catalog.md#searchr1), [DeepResearcher](catalog.md#deepresearcher), [WebDancer](catalog.md#webdance), and [ReTool](catalog.md#retool).
- **Extended reading:** [Agent Lightning](catalog.md#agentlightning) separates execution from training; [AgentGym-RL](catalog.md#agentgymrl) studies multi-turn environments and horizon scaling; [RAGEN](catalog.md#ragen) diagnoses trajectory-level training instability; [ToolRL](catalog.md#toolrl) studies reward design for tool selection and use; [MemAgent](catalog.md#memagent) trains a memory mechanism.

Track the learning target, reward granularity, rollout distribution, environment noise, and interaction budget. Infrastructure frameworks and component optimization methods should not receive a standalone L0–L4 level.

<a id="evaluation"></a>

## 6. Evaluation from end results to failure diagnosis · Section 5

**Question:** Which test can distinguish a failure to find evidence from a failure to plan, remember, or synthesize it?

| Target | Existing survey entry | Complementary extended reading |
| --- | --- | --- |
| Search and browsing | [BrowseComp](catalog.md#browsecomp), [WebArena](catalog.md#webarena) | [BrowserGym](catalog.md#browsergym), [DeepPlanning](catalog.md#deepplanning) |
| Long-horizon planning | [GAIA](catalog.md#gaia) | [Agent Planning Benchmark](catalog.md#agentplanningbench) |
| Persistent memory | Capability methods in Section 3.4 | [MemoryAgentBench](catalog.md#memoryagentbench), [EvalMem](catalog.md#evalmem) |
| Reports and evidence | [DeepResearch Bench](catalog.md#deepresearchbench), [ResearchRubrics](catalog.md#researchrubrics) | [ALCE](catalog.md#alce), [DeepSynth-Eval](catalog.md#deepsyntheval) |
| Insight synthesis | [DiscoveryBench](catalog.md#discoverybench) | [DEEPSYNTH](catalog.md#deepsynth) |
| Safety during interaction | Safety and auditability discussion | [AgentDojo](catalog.md#agentdojo), [Agent-SafetyBench](catalog.md#agentsafetybench) |

These are complementary targets, not interchangeable scores. Use the [evaluation guide](evaluation.md) to record tool access, budgets, source snapshots, and judge settings.

<a id="discovery"></a>

## 7. Self-improvement and scientific discovery · Sections 7.2–7.4

**Question:** How can an agent retain research experience and turn literature and computation into experimentally testable progress?

- **Survey anchors:** [The AI Scientist](catalog.md#aiscientist), [AI Co-Scientist](catalog.md#aicoscientist), [Coscientist](catalog.md#coscientist), and [AgentRxiv](catalog.md#agentrxiv).
- **Extended reading:** [Kosmos](catalog.md#kosmos) coordinates data analysis and literature search with a shared world model; [Robin](catalog.md#robin) connects hypothesis revision to laboratory experiments; [ERA](catalog.md#era) optimizes empirical scientific software through tree search; [ReasoningBank](catalog.md#reasoningbank) studies reuse of agent experience.
- **Broader perspective:** [Autonomous Agents for Scientific Discovery](catalog.md#scienceagentsvision) examines coordination among human scientists, language, code, and physical processes.

Separate the architecture from its discovery claims. Record human intervention, experiment execution, validation, and reproducibility; scientific reports, useful hypotheses, and verified new knowledge are different outcomes.

**Broaden the workflow comparison:** [ResearchAgent](catalog.md#researchagent) and [VirSci](catalog.md#virsci) focus on ideas; [Agent Laboratory](catalog.md#agentlab) and [AI-Researcher](catalog.md#airesearcher) integrate execution; [Biomni](catalog.md#biomni) and [ChemCrow](catalog.md#chemcrow) organize domain tools; [LabOS](catalog.md#labos) emphasizes a shared laboratory workspace. [EvoScientist](catalog.md#evoscientist) connects persistent experience to both ideation and experimentation.

<a id="safety"></a>

## 8. Safety and human–agent collaboration · Section 7.4

**Question:** Can the agent continue legitimate research while resisting malicious content and unsafe tool use?

- **Indirect prompt injection:** [InjecAgent](catalog.md#injecagent) and [AgentDojo](catalog.md#agentdojo) examine external content that attempts to redirect tool-using agents.
- **Deliberate misuse:** [AgentHarm](catalog.md#agentharm) tests harmful multi-step requests and jailbreak robustness.
- **Broader interaction risks:** [Agent-SafetyBench](catalog.md#agentsafetybench) covers multiple safety categories and failure modes.

Report legitimate task utility and adversarial robustness separately. A research agent can be accurate on a benign benchmark and still mishandle a malicious source or an unsafe action.
