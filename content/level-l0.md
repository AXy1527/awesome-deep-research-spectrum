L0 is the starting point for connecting a language model to an external knowledge source. The system follows a fixed retrieval schedule, passes the resulting evidence to a reader or generator, and returns an answer. The important change from a closed-book model is access to an updateable corpus. The model does not yet control a sustained investigation.

The catalog below includes every L0 system currently indexed in this repository. The supporting-method list covers retrievers, query expansion, ranking, and structured indexes. These components can also serve higher-level agents; their presence does not determine a system's level.

## How to read this layer

Separate **knowledge storage**, **evidence selection**, and **answer generation**. REALM studies retrieval during pre-training; RAG couples a retriever and generator; FiD studies how multiple passages are fused; Atlas examines few-shot adaptation and index content. They address different parts of the same interface between parametric knowledge and external documents.

GraphRAG, RAPTOR, and associative graph retrieval broaden the unit of evidence beyond an isolated passage. Community summaries, hierarchical summaries, and graph neighborhoods can improve access to corpus-wide relationships. This is an architectural choice about what is retrieved. It does not by itself establish a learned policy for deciding the next research action.

## Comparisons that reveal useful differences

| Design question | What to compare | What the comparison isolates |
| --- | --- | --- |
| Can the evidence be found? | Sparse retrieval, DPR, Contriever, query expansion | Corpus coverage and relevance matching |
| Is the question local or global? | Passage retrieval, community summaries, hierarchical retrieval | Whether the retrieval unit matches the information need |
| Can the model combine evidence? | Retrieved passage count and fusion strategy | Reader capacity versus retrieval recall |
| Can knowledge be updated? | Rebuilt or incrementally updated indexes, corpus snapshots | Cost and freshness of external knowledge |

A useful experiment fixes the generator and corpus, changes one retrieval component, and reports both evidence recall and answer quality. Add index construction cost, query latency, and the effect of irrelevant passages. Otherwise a larger or cleaner corpus can be mistaken for a better reasoning method.

**Connection to L1:** move to an authored workflow when one retrieval stage cannot expose all the intermediate facts. The additional capability is decomposition and repeated acquisition, not simply a larger context window.
