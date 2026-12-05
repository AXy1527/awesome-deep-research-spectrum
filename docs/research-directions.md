# Open research directions

[Home](../README.md) · [Capability index](capabilities.md) · [Evaluation guide](evaluation.md)

These directions synthesize Sections 6 and 7 of the [survey](https://doi.org/10.1631/ENG.ITEE.2026.0188). The evaluation suggestions below are proposed ways to investigate the questions, not established standards or new experimental results.

## 1. From grounded reports to verifiable discovery

Report generation combines existing evidence. Scientific discovery additionally requires a claim whose novelty, feasibility, and empirical support can be examined. A system must turn an idea into an executable experiment, analyze the outcome, and revise or reject the hypothesis when the evidence disagrees.

**Questions to study**

- How should an agent search for disconfirming evidence before investing in an experiment?
- How can novelty assessment distinguish a new expression from a new scientific contribution?
- Which planning failures prevent promising hypotheses from becoming feasible experiments?

**Useful evidence:** executed experiments, blinded expert assessments, reproducible artifacts, and explicit negative results. Replication success and idea ratings should be reported separately from new discovery.

**Starting points:** [The AI Scientist](catalog.md#aiscientist), [AI Co-Scientist](catalog.md#aicoscientist), [Popper](catalog.md#popper), [DiscoveryWorld](catalog.md#discoveryworld), [PaperBench](catalog.md#paperbench).

**Extended reading:** [Kosmos](catalog.md#kosmos), [Robin](catalog.md#robin), and [ERA](catalog.md#era) offer different computational and laboratory research workflows to examine against these questions.

**Concrete study:** give systems the same research objective, data, and experiment budget. Compare ideation alone, ideation followed by critique, and ideation followed by executable falsification. Track rejected hypotheses, completed experiments, reproducible findings, and researcher interventions. A gain only in idea ratings would support a narrower conclusion than a gain in validated results. The [L4 guide](level-l4.md) separates the relevant system families and evidence standards.

## 2. Learnable memory over long investigations

Research agents need to preserve evidence, intermediate plans, failed experiments, and unresolved contradictions. Summarizing a long trajectory is useful, but it can discard details that become important later. Persistent memory also introduces stale information and competing versions of the same claim.

**Questions to study**

- What signals should determine what is stored, retrieved, revised, or forgotten?
- How can memory retain source provenance and uncertainty after repeated compression?
- Can an agent reuse experience across tasks without carrying forward incorrect conclusions?

**Useful evidence:** long-horizon tasks with delayed dependencies, controlled changes in facts, source-trace retention, and downstream performance under fixed memory budgets.

**Starting points:** [MemGPT](catalog.md#memgpt), [AriGraph](catalog.md#arigraph), [ReSum](catalog.md#resum), [AgentFold](catalog.md#agentfold), [AgentRxiv](catalog.md#agentrxiv).

**Extended reading:** [MemAgent](catalog.md#memagent) trains memory updates; [MemoryAgentBench](catalog.md#memoryagentbench) and [EvalMem](catalog.md#evalmem) provide complementary ways to test retention, forgetting, and failure location.

**Concrete study:** run a sequence of investigations containing shared entities, contradictory sources, and later updates. Compare raw history, periodic summaries, linked records, and learned memory updates at a matched storage budget. Probe both answers and their provenance after several tasks. Include [STALE](catalog.md#staleness)-style implicit invalidation so that recognizing a newer fact is not confused with correctly revising a dependent belief.

## 3. Self-improvement without self-reinforcing errors

An agent can improve through better trajectories, policy updates, distillation, and accumulated research experience. Yet repeated training on its own outputs can reward shortcuts, narrow its task distribution, or amplify unsupported claims. Improving a benchmark score is therefore not sufficient evidence of a healthy self-improvement loop.

**Questions to study**

- Which failures should become training data, and who verifies the resulting corrections?
- How can evaluation remain independent as the agent learns from its own judgments?
- When should a system update weights, update memory, or request human review?

**Useful evidence:** held-out task families, independently checked outcomes, iteration-by-iteration error audits, and ablations separating data quality, model changes, and inference budget.

**Starting points:** [EvolveSearch](catalog.md#evolvesearch), [OpenSeeker-v2](catalog.md#openseekerv2), [on-policy distillation](catalog.md#gkd), [self-evolving agents survey](catalog.md#selfevolving).

**Extended reading:** [ReasoningBank](catalog.md#reasoningbank) studies reuse of successful and failed experiences; [RAGEN](catalog.md#ragen) examines instability in multi-turn policy training.

**Concrete study:** separate memory-only adaptation, policy updates, and their combination, then evaluate each across successive rounds on held-out task families. Keep the evaluator independent of the agent's own training feedback. Measure repeated mistakes, newly introduced errors, and useful transfer as well as average success. [EvoScientist](catalog.md#evoscientist) supplies an additional design for separating ideation memory from experimentation memory.

## 4. Research grounded across modalities

Charts, tables, screenshots, videos, and experimental observations carry information that text-only research can miss. The challenge is not simply accepting image input: an agent must preserve the relationship between a claim and the exact visual evidence that supports it.

**Questions to study**

- How can systems retrieve and cite a specific table cell, chart series, or visual observation?
- How should cross-modal contradictions and OCR errors be propagated into uncertainty?
- What memory representations preserve visual context across a long investigation?

**Useful evidence:** claim-to-region attribution checks, adversarial chart/table cases, modality-specific error analysis, and expert assessment of multimodal reports.

**Starting points:** [WebWatcher](catalog.md#webwatcher), [Deep-Reporter](catalog.md#deepreporter), [GAIA](catalog.md#gaia).

**Extended reading:** [WebVoyager](catalog.md#webvoyager) and [BrowserGym](catalog.md#browsergym) connect visual evidence to real browser interaction and reproducible environment interfaces.

**Concrete study:** construct paired tasks in which a key result appears only in a table, chart, screenshot, or experimental observation. Compare access to the original visual evidence, an accurate textual transcription, and a noisy transcription. Inspect whether a reported claim points to the correct region and preserves units and uncertainty. This distinguishes visual grounding failures from downstream synthesis errors.

## 5. Trust, safety, and human–agent collaboration

Open-web research combines untrusted evidence, tool actions, and claims that people may act on. Scientific workflows add questions of experimental permissions, authorship, and responsibility. Human participation should be designed around the consequences and uncertainty of a decision.

**Questions to study**

- Where should a researcher approve an experimental plan or inspect an uncertain conclusion?
- How can an agent resist prompt injection while preserving useful external evidence?
- How should sources, action histories, permissions, and human decisions be recorded for audit?
- How can citation allocation and source selection avoid amplifying existing scholarly biases?

**Useful evidence:** traceable source-to-claim links, replayable action logs, bounded tool permissions, red-team results, and measured human effort as well as task success.

**Starting points:** [SAFE](catalog.md#safe), the survey's Section 7.4, and [evaluation practices](evaluation.md).

**Extended reading:** [AgentDojo](catalog.md#agentdojo), [InjecAgent](catalog.md#injecagent), [AgentHarm](catalog.md#agentharm), and [Agent-SafetyBench](catalog.md#agentsafetybench) separate indirect injection, deliberate misuse, and broader interaction risks.

**Concrete study:** vary the intervention point: before tool execution, after an evidence conflict, or before accepting the final conclusion. Measure legitimate task completion, successful attacks, researcher review time, and missed opportunities to correct errors. [Co-STORM](catalog.md#costorm), [Agent Laboratory](catalog.md#agentlab), and [LabOS](catalog.md#labos) offer contrasting forms of human participation to examine.

## 6. Capability matched to task and cost

Not every question requires a long research trajectory. The useful target is a system that deploys sufficient capability for the task while controlling latency, tool use, and human verification effort. Under-investigation and unnecessary autonomy should both be measured.

**Questions to study**

- When is an L0/L1 workflow sufficient, and when does a learned search policy materially help?
- Can confidence guide additional search without rewarding overconfidence or endless browsing?
- Which capability is the binding constraint when more inference compute stops improving reliability?

**Useful evidence:** quality–cost curves on matched tasks, fixed-backbone comparisons, explicit search/token budgets, and escalation or abstention rates.

**Starting points:** [DeepDiver](catalog.md#deepdiver), [BrowseConf](catalog.md#browseconf), [OffSeeker](catalog.md#offseeker), and the survey's level-aligned evaluation and cost discussion.

**Extended reading:** [LLMCompiler](catalog.md#llmcompiler) examines parallel tool scheduling, while [DeepPlanning](catalog.md#deepplanning) makes global constraints and resource budgets explicit.

**Concrete study:** use a mixed task set and compare a single fixed level with a system that escalates from retrieval to a workflow or trained agent when evidence is insufficient. Evaluate routing errors, abstention, latency, actual tool expenditure, and human checking cost. Compare quality–cost curves at matched reliability rather than using the most expensive configuration as the default. See [system design](system-design.md) for controlled comparisons.
