Prompted agents make an important distinction visible: a model can select actions during inference even when no task-specific retrieval policy has been trained. ReAct, Search-o1, and configurable open reasoning agents therefore cannot be understood solely as static pipelines, yet they do not automatically satisfy the survey's end-to-end policy-learning criterion for L2.

This page includes every catalog entry assigned to that boundary group. “Boundary” is a description under this survey's framework, not a judgment that a system is weak or that other authors are wrong to call it agentic.

## Distinguish behavior from its source

| Observable behavior | What it establishes | What still needs evidence |
| --- | --- | --- |
| The model issues a search call | Search is an available action | Whether the search policy was learned for the task |
| It changes its next action after feedback | Control is observation-dependent | Whether improvements come from prompting, training, or the base model |
| Several agents coordinate | Roles and communication are part of the design | Whether the coordination policy is trained or authored |
| It reflects on a failed attempt | Feedback can influence later behavior | Whether weights change, memory changes, or only the prompt changes |

For ReAct, inspect the thought–action–observation loop and the tools exposed to the model. For Search-o1, inspect when search is inserted into a reasoning trace and how retrieved content is processed. For Open Deep Search, separate the search tool from the reasoning agent and record the chosen base model. A model name containing “reasoning” does not describe the training of every surrounding tool-use decision.

## A useful baseline for training studies

Hold the base model, tool interface, corpus, and interaction budget constant. Compare a fixed workflow, a prompted action loop, and a trained policy. Measure not just answer quality but search timing, recovery from irrelevant observations, and the ability to stop after obtaining enough evidence. This gives a more informative test of learned control than comparing unrelated products with different tools.

Tree search, reflection, multi-agent frameworks, and parallel scheduling can all be added to a prompted baseline. Record them explicitly: more inference computation or better orchestration may explain an improvement even when no policy training occurred.

**Where to go next:** [L1](level-l1.md) for authored retrieval strategies, [L2](level-l2.md) for learned search decisions, and [planning](capabilities.md#planning-and-task-control) for control structures shared across both.
