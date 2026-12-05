Distillation transfers behavior or judgment from a teacher to a student. In an agent setting, the teacher can provide complete trajectories, action preferences, or token-level feedback. On-policy methods use states reached by the student, addressing the mismatch between copying a teacher's ideal trace and recovering from the student's own decisions.

The catalog includes general on-policy language-model distillation as methodological background, along with systems and components that use distillation-related techniques. RankGPT also shows that a capability such as ranking can be transferred into a smaller specialized model. Distilling a component does not necessarily train the surrounding research policy.

**Compare:** whose trajectories generate the training states, whether tool observations are replayed or regenerated, which teacher signals are available, and how success changes after errors. Include teacher generation or scoring cost. Assess whether a smaller student preserves evidence quality and tool behavior, rather than only matching the teacher's prose.

### Papers and implementations
