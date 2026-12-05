L3 delivers a coherent research report rather than only an answer. The investigation must cover relevant perspectives, organize evidence across sections, resolve inconsistencies, and preserve claim-to-source support. Its planning horizon spans an evolving document and the information still needed to complete it.

Every report-oriented system currently assigned to this group is listed below. The grouping includes authored workflows and policy-based agents. The output level is not evidence, by itself, that the research decisions were learned.

## Three ways to organize report generation

**Pre-write, outline, and draft.** STORM uses perspective-driven research before writing. AutoSurvey and SurveyX organize literature collection, section drafting, and revision. SurveyForge studies outline heuristics and memory-guided generation; SurveyGen adds quality-aware source selection and evaluates different levels of human guidance. These works make the document plan an explicit artifact.

**Retrieve and synthesize scholarly evidence.** OpenScholar and PaperQA2 emphasize finding relevant scientific sources and producing supported literature answers. This route highlights citation correctness, source quality, and conflicting findings. It also shows why evidence access and the synthesis model must be evaluated together.

**Interleave research and writing.** WebThinker can search and draft during reasoning; WebWeaver revises an evidence-linked outline and supplies focused evidence to each section; WebResearcher retains an evolving report as research state. These designs make it possible for a gap discovered during writing to initiate another investigation.

## Questions that distinguish report systems

| Design choice | Why it matters |
| --- | --- |
| Static or evolving outline | New evidence may change the question's structure and the report's coverage |
| Shared memory or full-context prompting | Sources must remain accessible without overwhelming each writing step |
| Section-level evidence selection | Each claim needs appropriate support, even when the full collection is large |
| User participation | A researcher can redirect scope, clarify priorities, and resolve ambiguous objectives |
| Revision and verification | Polishing language, repairing citations, and correcting claims are different operations |

## Assess the report as both a document and a research product

Use separate assessments for topical coverage, factual support, citation completeness, organization, and useful synthesis. A long report may repeat a narrow evidence set; a well-cited report may still cite sources that do not entail its claims. Evaluate unsupported statements and missing but important findings, not only the fluency of paragraphs.

To locate a failure, provide an oracle evidence set and repeat synthesis, then provide a fixed outline and repeat drafting. These interventions help distinguish acquisition, planning, and writing failures. DeepSynth-Eval is relevant to this separation; rubric-based report benchmarks provide complementary end-to-end tests.

**Connection to L4:** a new interpretation of existing literature can be valuable, but a claimed scientific discovery needs a testable proposition and appropriate validation. Longer writing or a more elaborate agent team does not remove that requirement.
