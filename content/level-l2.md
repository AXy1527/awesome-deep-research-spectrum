L2 turns information acquisition into a learned sequence of decisions. A system must decide whether it needs external evidence, when to ask for it, what query or action to issue, and how to continue after observing a result. Its typical product is an evidence-grounded answer reached through multi-step search.

The complete list of currently catalogued L2 systems follows below. Some long-horizon agents sit near the report boundary; their role notes identify that uncertainty. Supporting data engines, training frameworks, and memory mechanisms appear separately so that the list does not equate a component with a complete agent.

## Read the training recipe as a chain of design choices

The early learned-search cluster makes different commitments about supervision. Search-R1 and ReSearch optimize reasoning-and-search trajectories using outcome feedback. R1-Searcher structures learning into stages. ZeroSearch changes the training environment itself by simulating retrieval. WebGPT supplies an earlier route through imitation and preference feedback.

Later work expands the training stack: create difficult information-seeking tasks, collect trajectories, initialize the policy, optimize interactions, and manage long contexts. WebDancer makes these stages explicit; WebSailor and DeepDive emphasize difficult tasks and uncertainty reduction; WebExplorer uses exploration to generate training problems. These papers should be compared at the data and environment level as well as at the optimizer level.

## Separate four questions about search

| Decision | Papers to examine | Useful diagnostic |
| --- | --- | --- |
| Whether to retrieve | IKEA and knowledge-boundary-aware training | Missed searches versus unnecessary searches |
| What to retrieve | DeepRetrieval, query and task synthesis methods | Evidence relevance and retrieval recall |
| How intensely to search | DeepDiver, BrowseConf, interaction scaling | Quality versus calls, latency, and uncertainty |
| How to sustain a trajectory | ASearcher, ReSum, AgentFold, compact-agent recipes | Goal drift, context loss, and repeated actions |

OpenSeeker is a useful counterpoint to an RL-only reading of this level: supervised trajectories can train the decision policy. Conversely, compact-agent reports such as DR-Venus combine SFT and RL. Record the actual recipe rather than inferring it from parameter count, data size, or a system's marketing name.

## Evaluation beyond the final answer

An answer can be correct because the model already knew it, because retrieval found it, or because the agent combined several pieces of evidence. Preserve action traces and evaluate each possibility. Search benchmarks differ in corpus openness, navigation requirements, language, and temporal stability. A live web run and a fixed-corpus run may not offer the same evidence.

For a controlled comparison, match backbone, tool interface, answer extraction, maximum calls, and repeat count. Report incorrect answers, unsuccessful runs, latency, and the number of sources actually supporting the conclusion. Search efficiency should consider useful evidence acquired per action, not simply fewer calls.

**Connection to L3:** long search traces alone do not make a research report. L3 adds broad coverage, document-wide organization, coherent synthesis, and supported citations across many claims.
