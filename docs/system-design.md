# Building and comparing a research system

[Home](../README.md) · [Levels](levels.md) · [Capabilities](capabilities.md) · [Evaluation](evaluation.md)

Use the spectrum to choose the required research product and then identify the mechanism that limits it. The design questions below connect the literature into an implementation and evaluation workflow. They are proposed comparison strategies, not claims that one architecture is best for every application.

## 1. Specify the artifact and evidence obligation

Write down what the system must return, what sources it may use, and how a reader will verify its answer. A short factual answer, a broad research report, and an experimentally tested hypothesis impose different obligations. Also specify the available time, tool budget, and opportunities for human intervention.

| Intended artifact | Initial design to examine | Evidence obligation |
| --- | --- | --- |
| Factual answer from a known collection | [L0 retrieval](level-l0.md) | The answer follows from accessible source material |
| Multi-hop answer through a repeatable process | [L1 workflow](level-l1.md) | Intermediate facts and their composition are supported |
| Evidence-grounded answer under uncertain search needs | [L2 policy](level-l2.md) | The acquisition trace obtains sufficient relevant evidence |
| Research report covering several perspectives | [L3 synthesis](level-l3.md) | Coverage, organization, and citations support the document's conclusions |
| New scientific claim | [L4 investigation](level-l4.md) | Appropriate experiments or analyses test the hypothesis |

Do not infer the required level from output length alone. Some short answers require a difficult investigation, while a long document can be assembled through a prescribed workflow.

## 2. Describe the system through inspectable interfaces

**Planner:** What state does it observe? Which actions can it request? What triggers replanning? Compare authored decomposition, prompted decision making, and learned control with the same tools.

**Acquisition:** What information is indexed, which queries or browser actions are available, and how are candidates ranked? Include source failures and conflicting evidence. The [acquisition chapter](capabilities.md#information-acquisition-and-grounding) separates retrieval infrastructure from retrieval decisions.

**Memory:** What is stored, how is it retrieved, and how does it change after contradictory observations? Preserve source identifiers across compression. The [memory chapter](capabilities.md#memory-and-context-management) connects this lifecycle to relevant methods and diagnostics.

**Synthesis and verification:** How does the system map sources to claims and organize the final artifact? Separate correction of unsupported content from stylistic revision. See [synthesis](capabilities.md#synthesis-reasoning-and-generation).

## 3. Build a comparison that answers one research question

| Question | Comparison | Keep fixed |
| --- | --- | --- |
| Does a learned search policy help? | Authored workflow, prompted agent, trained agent | Backbone, tools, corpus, answer checker, budget |
| Does structured retrieval improve evidence access? | Flat passages, hierarchical summaries, graph retrieval | Source collection, query set, generator |
| Does persistent memory improve later work? | No memory, raw history, compressed records, structured memory | Task sequence, storage allowance, evaluation queries |
| Does multi-agent coordination improve a report? | Single agent and coordinated roles | Total inference budget, evidence access, writing rubric |
| Does a reward improve actual research behavior? | Outcome-only and additional feedback | Data, model initialization, training interactions |
| Does a verifier repair factual errors? | Generation only and generation plus verification | Initial responses, sources, claim-level evaluation |

These comparisons connect to [Search-R1](catalog.md#searchr1), [OpenSeeker](catalog.md#openseeker), [GraphRAG](catalog.md#graphrag), [RAPTOR](catalog.md#raptor), [A-MEM](catalog.md#amem), [Co-STORM](catalog.md#costorm), [E-GRPO](catalog.md#repurposing), and [RARR](catalog.md#rarr). The papers motivate mechanisms to investigate; their original scores need not be directly comparable.

## 4. Locate errors along the investigation

Retain the research question, plan revisions, tool inputs and outputs, retrieved sources, memory updates, intermediate drafts, and final claims. When a run fails, ask where the first unsupported assumption entered. Later steps may be internally consistent while following an incorrect early premise.

An oracle-evidence run can reveal synthesis failures. A fixed valid plan can reveal execution failures. Restoring an earlier observation can reveal memory loss. Repeating the same task with a matched budget can reveal whether improvement depends on a lucky trajectory. The [evaluation diagnostics](evaluation.md#diagnose-the-failure-before-adding-more-capability) organize these interventions.

## 5. Report a result another researcher can inspect

Provide the system configuration, data and tool versions, evaluation prompts or rubrics, budgets, and selection procedure. Include failures and changes in human effort. Release permitted artifacts sufficient to inspect the connection between observations and conclusions: source references for answers, evidence mappings for reports, and code or protocols for experiments.

For scientific workflows, distinguish proposed ideas, executed analyses, reproduced findings, and independently checked new results. For long-running agents, also separate gains due to more interactions from gains due to a better policy or more reliable memory. This makes the spectrum useful as an experimental description rather than merely a label.

## Further routes

- [All level guides](levels.md): complete current system lists and role descriptions.
- [Training and inference](optimization.md): intervention stage and learning target.
- [Reading paths](reading-paths.md): chapter-based routes through the wider literature.
- [Open research directions](research-directions.md): concrete questions and proposed tests.
