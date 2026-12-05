# Figures from the survey

[Home](../README.md) · [Capability index](capabilities.md) · [Reading paths](reading-paths.md)

These are the authors' **standalone figure PDFs**, copied without alteration from the supplied figure directory. The previews render each complete PDF page at 2200 pixels wide; they are not screenshots or crops from the typeset article. Click an image to open its original PDF.

The supplied artwork precedes some final copyediting, so wording and abbreviations can differ from the published article. The [published paper](https://doi.org/10.1631/ENG.ITEE.2026.0188) and [taxonomy guide](taxonomy.md) govern classification. The repository's [compact overview](../assets/spectrum.svg) is a separate, editable diagram with aligned typography and explicit decision-authority labels.

| Figure | Topic | Original PDF |
| --- | --- | --- |
| 1 | L0–L4 spectrum | [Download](../assets/paper/fig01-spectrum.pdf) |
| 2 | Planning and task control | [Download](../assets/paper/fig02-planning.pdf) |
| 3 | Information acquisition and grounding | [Download](../assets/paper/fig03-acquisition.pdf) |
| 4 | Memory and context management | [Download](../assets/paper/fig04-memory.pdf) |
| 5 | Synthesis, reasoning, and generation | [Download](../assets/paper/fig05-synthesis.pdf) |

<a id="figure-1"></a>

## Figure 1 · Deep research spectrum

[![Original overview of the five deep research levels](../assets/paper/fig01-spectrum.png)](../assets/paper/fig01-spectrum.pdf)

Read the staircase as a progression of typical outputs and planning horizons. The three starred transitions highlight selected bottlenecks, not every adjacent transition. A higher level does not automatically establish learned control: authored workflows can produce L3 reports and support L4 research.

[Classification rules](taxonomy.md) · [Representative systems](../README.md#representative-systems)

<a id="figure-2"></a>

## Figure 2 · Planning and task control

[![Planning topology, agent coordination, and long-horizon control](../assets/paper/fig02-planning.png)](../assets/paper/fig02-planning.pdf)

The figure connects task decomposition, sequential and tree-based search, agent coordination, and replanning. Topology alone does not determine a system's level or how its controller was learned.

[Methods](capabilities.md#planning-and-task-control) · [Extended planning route](reading-paths.md#planning)

<a id="figure-3"></a>

## Figure 3 · Information acquisition and grounding

[![Retrieval decisions, tools and environments, and evidence filtering](../assets/paper/fig03-acquisition.png)](../assets/paper/fig03-acquisition.pdf)

The three panels separate retrieval decisions, available tools, and evidence filtering. Search-o1 remains a prompted boundary case under the survey criterion. The physical-instrument example in this source version is **Coscientist**, distinct from Google's AI Co-Scientist.

[Methods](capabilities.md#information-acquisition-and-grounding) · [Extended acquisition route](reading-paths.md#acquisition)

<a id="figure-4"></a>

## Figure 4 · Memory and context management

[![Consolidation, indexing, updating, and forgetting](../assets/paper/fig04-memory.png)](../assets/paper/fig04-memory.pdf)

The lifecycle connects how memories are formed, found, revised, and discarded. In the supplied source artwork, the active-forgetting examples wrap awkwardly: read **ReSum** with fixed-schedule compression, **AgentFold** with agent-decided folding, and **CraniMem** with gated, bounded retention. The original PDF is retained unchanged.

[Methods](capabilities.md#memory-and-context-management) · [Memory diagnostics](evaluation.md#long-term-memory-and-failure-diagnosis)

<a id="figure-5"></a>

## Figure 5 · Synthesis, reasoning, and generation

[![Evidence integration, coherent synthesis, citations, and structured writing](../assets/paper/fig05-synthesis.png)](../assets/paper/fig05-synthesis.pdf)

The four panels connect upstream evidence to coherent, structured, and attributable output. SAFE denotes the Search-Augmented Factuality Evaluator, and CoT denotes chain of thought. At L4, a new-knowledge claim still requires verification; generating a manuscript is not sufficient by itself.

[Methods](capabilities.md#synthesis-reasoning-and-generation) · [Extended synthesis route](reading-paths.md#synthesis)

## Attribution and source records

Figures: Xingyu Wu, Yuchen Yan, Yongliang Shen, Jian Shao, Yueting Zhuang, and Jun Xiao, *From retrieval to discovery: a capability-centric survey of the deep research spectrum* (2026), [DOI: 10.1631/ENG.ITEE.2026.0188](https://doi.org/10.1631/ENG.ITEE.2026.0188). © The Authors 2026. Figure assets retain the paper's **CC BY-NC-ND 4.0** terms; they are excluded from the repository's MIT license. See [the asset notice](../assets/paper/NOTICE.md).

[Source filenames and checksums](../assets/paper/manifest.json) record the selected standalone versions. Run `scripts/build_assets.py --figure-source /path/to/figs-t` to reproduce the copies and previews.
