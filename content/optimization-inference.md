Inference-time methods change how an existing system spends effort: deeper search, more candidate trajectories, parallel agents, additional verification, or adaptive stopping. The important question is which additional computation yields useful evidence or correction for a particular task.

Tree of Thoughts and LATS allocate effort across alternatives; LLMCompiler schedules independent calls; BrowseConf conditions effort on confidence. Search-intensity and interaction-scaling studies address longer engagement with an environment. Distinguish a trained ability to use additional interactions from simply raising a maximum-call setting.

**Compare:** single-run quality, repeated-sampling quality, wall-clock latency, token and tool costs, and the rule used to select a final output. A pass-at-many result is not a single-attempt guarantee. Plot quality against actual expenditure and inspect where extra calls add duplicate evidence, accumulate errors, or stop improving the outcome.

### Papers and implementations
