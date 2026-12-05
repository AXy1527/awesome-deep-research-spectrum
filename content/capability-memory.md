Memory determines what survives as an investigation exceeds the current context window or continues across tasks. Useful research memory may include evidence, provenance, hypotheses, unsuccessful searches, experiment configurations, and lessons about effective behavior. A summary is only one possible representation.

| Lifecycle stage | Main decision | Literature connections |
| --- | --- | --- |
| Consolidation | Which observations become durable records? | Generative Agents, A-MEM, Mem0 |
| Indexing and retrieval | How can relevant past information be found? | MemGPT, AriGraph, HippoRAG, ToG-3 |
| Updating | Which records change when new evidence conflicts with them? | A-MEM, structured memory, STALE diagnostics |
| Compression and forgetting | What can be removed without losing future utility? | ReSum, AgentFold, MemAgent, CraniMem |
| Reuse across tasks | Which experiences generalize beyond one trace? | Reflexion, ReasoningBank, AgentRxiv, EvoScientist |

Distinguish working context from persistent memory and non-parametric updates from model training. A larger context window does not automatically solve stale beliefs, source loss, or selection of relevant experience. Likewise, a useful conversational memory result does not establish that the system can manage conflicting scientific hypotheses.

**Evaluation lens:** test delayed dependencies, provenance after repeated compression, explicit and implicit changes of fact, and selective forgetting under a fixed storage budget. [LongMemEval](catalog.md#longmemeval), [MemoryAgentBench](catalog.md#memoryagentbench), [STALE](catalog.md#staleness), and [EvalMem](catalog.md#evalmem) probe different parts of this lifecycle. See the [figure notes](figures.md#figure-4) for the intended grouping of the labels in the supplied source artwork.

### Papers and implementations
