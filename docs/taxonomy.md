# Taxonomy and assignment rules

[Home](../README.md) · [Full catalog](catalog.md)

This guide restates the operational distinctions in Sections 2.1–2.7 and Tables 3–5 of the [survey](https://doi.org/10.1631/ENG.ITEE.2026.0188). Labels describe the configuration under discussion, not an immutable property of a model or repository.

## Three dimensions to record

1. **Output granularity:** a snippet, aggregated answer, evidence-grounded answer, research report, or new knowledge claim.
2. **Planning horizon:** a local retrieval step, a short workflow, a multi-step search, a sustained investigation, or a cross-experiment research loop.
3. **Decision authority:** a fixed schedule, human-authored control flow, a prompted decision maker, or an end-to-end learned policy.

The first two dimensions organize the output-oriented spectrum. Decision authority is recorded separately because a system can produce a report or support discovery through an authored workflow.

## Assign a system configuration

| Check | What to record |
| --- | --- |
| What is actually delivered? | Use the demonstrated output, not the product name or a claim of being a scientist. |
| How far does the system plan? | Distinguish answering one question from coordinating an investigation or experiments. |
| Who decides whether, when, and what to retrieve? | Inspect control flow and the trained policy, not just the presence of a learned retriever. |
| Is a decision policy learned end-to-end? | RL, SFT, and distillation can all qualify; a trained router alone need not. |
| Does a report/discovery system use authored control? | Preserve the output level and use `w`, as in L3w or L4w. |
| Is the evidence incomplete? | Describe the observable capability and leave authority unassigned. |

## Why learned components do not automatically imply L2

The survey distinguishes a learned signal (Self-RAG), a retrieval trigger (FLARE), a router (Adaptive-RAG or CRAG), query reformulation (RQ-RAG), and an end-to-end retrieval policy (Search-R1). Under its operational test, the first four can remain inside human-authored control flow. Only the last establishes the learned decision-policy criterion for L2.

This is the survey's classification convention. Other papers may use the word *agentic* more broadly. A catalog entry should explain the configuration and evidence rather than treating terminology alone as a contradiction.

## Boundary and counterexample cases

| Case | Repository treatment | Reason |
| --- | --- | --- |
| Prompted ReAct / Search-o1 | L1/L2 boundary | Decisions arise during inference, but the cited configuration has no task-specific learned retrieval policy. |
| SFT-trained search policy | May qualify as L2 | The criterion is policy learning, not the use of RL specifically. |
| GraphRAG with fixed control | L0 configuration | A more structured index does not by itself change decision authority. |
| STORM / AutoSurvey | L3w | Report-level output can be reached through authored orchestration. |
| WebThinker / WebWeaver | L3p in the survey's Table 3 | Report synthesis is paired with the policy-based configuration discussed there. |
| The AI Scientist / AI Co-Scientist | L4w in Table 3 | Discovery-oriented output and learned control are distinct dimensions. |
| Memory module or benchmark | No standalone level | A component supports capabilities; a benchmark probes them. Neither is a complete system. |

## What the spectrum does not establish

- A higher level does not guarantee better accuracy, lower cost, or better performance on a simpler task.
- A plausible hypothesis is not automatically a verified discovery.
- Success on one benchmark does not certify all capabilities required at that level.
- The proposed concentration of bottlenecks at L1→L2, L2→L3, and L3→L4 is a synthesis hypothesis, not a controlled causal result.

When adding or correcting a label, cite the paper section, algorithm, released training configuration, or execution trace that supports it. See [CONTRIBUTING.md](../CONTRIBUTING.md).
