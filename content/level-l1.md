L1 organizes retrieval and reasoning into an authored process. A workflow may decompose a question, issue several queries, assess evidence, rewrite a query, and revise its answer. Individual steps can contain trained models, but the overall arrangement of decisions is still provided by the designer under the survey's operational convention.

All catalogued L1 systems are included below, grouped by the mechanism they add. Supporting methods cover prompting, query construction, tree search, and pipeline optimization. These are related design choices rather than interchangeable recipes.

## Three families of workflow decisions

**Decomposition and interleaving** address missing intermediate information. Self-ask makes subquestions explicit; IRCoT connects a reasoning step to the next retrieval; Iter-RetGen uses a provisional answer to improve the next query. ReSP adds compact state so that later searches do not repeat already completed work.

**Signals and routing** change when or how an authored procedure retrieves. FLARE anticipates the next sentence; Self-RAG adds learned reflection signals; Adaptive-RAG chooses a strategy based on question complexity; CRAG reacts to poor evidence; RQ-RAG improves the query. Their learned components operate at different points in the control flow, so “uses learning” is too coarse a description.

**Branching and evidence review** explore alternatives. An ambiguous question may need several interpretations, while a multi-hop question may have several possible evidence paths. Tree methods preserve alternatives and prune unproductive branches; an evidence checklist makes missing support explicit. Both can improve coverage at the cost of additional model and retrieval calls.

## What to record when comparing workflows

| Axis | Questions to ask |
| --- | --- |
| Decomposition | Are subquestions fixed beforehand, generated once, or revised after observations? |
| Retrieval trigger | Is the trigger a fixed rule, confidence signal, classifier, or generated decision? |
| State | Does the workflow retain raw passages, summaries, resolved subquestions, or explicit gaps? |
| Stopping | Does it stop after a fixed number of steps, a sufficient-evidence test, or a confidence threshold? |
| Optimization | Which component is trained, and which decisions remain prescribed by the program? |

Evaluate an authored workflow against a simple retrieval baseline with the same model and tools. Report repeated queries, unsupported intermediate answers, evidence lost during compression, and errors caused by an early wrong decomposition. A better final score alone cannot show which mechanism helped.

**Connection to L2:** the boundary concerns learning the decision policy across a trajectory. A trained router or query rewriter does not automatically establish that condition. Prompted agents that choose actions during inference deserve their own [boundary discussion](level-boundary.md).
