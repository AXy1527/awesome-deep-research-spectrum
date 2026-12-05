Planning specifies how an investigation is divided, which actions depend on one another, and when observations should change the plan. A useful description includes both the **topology** of the work and the **location of control**. A sequential chain, a tree search, and a team of agents can each be driven by an authored workflow or a learned policy.

| Method family | Mechanism | Papers to compare |
| --- | --- | --- |
| Decomposition | Split a question into smaller tasks with explicit dependencies | Least-to-most, Decomposed Prompting, Plan-and-Solve, ADaPT |
| Reasoning–action iteration | Update the next action using newly obtained evidence | ReAct, IRCoT, ReSP, Search-R1 |
| Branching search | Explore, evaluate, prune, or revisit candidate steps | Tree of Thoughts, Tree of Reviews, LATS, RAG-Star |
| Role and dependency coordination | Divide responsibilities and synchronize partial results | ManuSearch, AutoGen, MetaGPT, LLMCompiler |
| Document or experiment planning | Revise a sustained investigation around an evolving artifact | WebWeaver, WebResearcher, The AI Scientist-v2 |

Compare whether decomposition occurs once or after failures, how alternatives are scored, and what makes the agent replan. Parallel agents can cover more perspectives, but the integration step must handle duplication and contradictory conclusions. A planner that succeeds with perfect tools may fail when observations are delayed, noisy, or incomplete.

**Evaluation lens:** measure constraint satisfaction, recovery after a failed tool call, redundant work, and quality at a fixed interaction budget. Use [DeepPlanning](catalog.md#deepplanning) and [Agent Planning Benchmark](catalog.md#agentplanningbench) for complementary diagnostics; retain task-specific checks for research reports and scientific experiments.

### Papers and implementations
