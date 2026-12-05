Acquisition includes evidence retrieval, interaction with tools and environments, selection of relevant information, and checks on its credibility. The central questions are **whether, when, what, and how much to retrieve**. These decisions should be separated from the index or retriever that executes them.

| Layer | Design choices | Failure to look for |
| --- | --- | --- |
| Evidence representation | Passages, summaries, graph neighborhoods, structured records | Relevant information is absent or stored at the wrong granularity |
| Query formation | Original query, expansion, decomposition, learned query generation | A plausible query fails to express the missing fact |
| Interaction | Search engine, browser, code tool, domain database, laboratory interface | The correct tool is invoked with an unsuitable action or argument |
| Selection and verification | Reranking, evidence-gap checks, source comparison | Irrelevant or conflicting evidence is treated as support |

DPR and Contriever address retrieval representations; HyDE and Query2doc improve query matching; RAPTOR, GraphRAG, and HippoRAG change evidence organization. RankGPT acts after initial retrieval. Search policies such as Search-R1 and IKEA instead decide how to use these resources during a task. These contributions can be combined without collapsing them into a single mechanism.

**Evaluation lens:** record evidence recall, source diversity, conflicting-source handling, and supported claims as well as answer accuracy. A correct answer from parametric memory does not demonstrate successful acquisition. In a dynamic web setting, preserve accessible source snapshots or precise retrieval records so that another reader can inspect what the agent observed.

### Papers and implementations
