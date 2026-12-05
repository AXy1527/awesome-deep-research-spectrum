## Diagnose the failure before adding more capability

The following interventions are practical study designs, not new results from the survey. Change one source of difficulty at a time and report the complete protocol.

| Suspected failure | Controlled intervention | Evidence to inspect |
| --- | --- | --- |
| The right evidence was never found | Supply a fixed relevant evidence set | Improvement in supported answer or report quality |
| Evidence was found but ignored | Keep the evidence and change its presentation or ranking | Whether the final claims use the supplied support |
| Planning omitted a required subtask | Supply a valid task decomposition | Missing requirements and unnecessary branches |
| A long trace lost a crucial fact | Restore the original observation with its provenance | Recovery versus persistence of the error |
| Sources disagree | Introduce documented contradictions and changed facts | Source attribution, uncertainty, and justified resolution |
| Report writing introduces unsupported statements | Use an oracle context and inspect atomic claims | Factual precision, citation completeness, and omitted findings |
| Scientific code runs but answers the wrong question | Fix the target measurement and inspect intermediate outputs | Alignment between the hypothesis, analysis, and conclusion |
| A judge rewards superficial quality | Compare with blinded expert or executable assessment | Disagreement, verbosity effects, and sensitivity to formatting |

## Choose benchmarks by the claim being made

For **retrieval or answer quality**, inspect evidence access and answer extraction with the same corpus and budget. For **web behavior**, distinguish an executable action goal from a difficult question whose answer is checked at the end. For **reports**, combine a task-specific rubric with source-level factual checks. For **science**, specify whether the test concerns ideas, executable analyses, reproduction, replication, or new findings.

Memory, planning, visual grounding, and safety benchmarks are component diagnostics. They can expose a bottleneck even when final-answer scores look good, but they do not replace evaluation of the intended research artifact. Conversational memory, for example, does not test every requirement of a provenance-preserving scientific record.

## A minimum comparison record

Record the model and version, policy training, orchestration, tool interface, corpus or web date, context limit, token and action budgets, repeat count, output-selection rule, judge or checker, and human interventions. Include task failures and unavailable sources. Report actual latency and expenditure alongside quality rather than citing only a configured maximum budget.

Separate **single-run reliability** from success after repeated sampling, and distinguish **the paper's reported result** from an independent reproduction. For automated judges, disclose the rubric and use an independently checked subset to examine disagreement. No aggregate leaderboard is presented here because the listed works do not share a common evaluation protocol.

## Benchmark catalog

The categories below include every benchmark currently indexed with the corresponding tag. A resource can appear in more than one category when it tests several capabilities.
