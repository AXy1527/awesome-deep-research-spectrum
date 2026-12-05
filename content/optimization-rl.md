Reinforcement learning can optimize a sequence of tool decisions using feedback on the resulting outcome or intermediate progress. The practical difficulty is credit assignment: a final answer may depend on a useful search many steps earlier, while a superficially successful trajectory may contain wasteful or unsafe actions.

Search-R1 and ReSearch connect answer rewards to search trajectories. StepSearch and entity-aware GRPO investigate more informative feedback; IKEA targets knowledge-boundary decisions. ZeroSearch changes the environment by simulating retrieval. Agent Lightning, AgentGym-RL, RAGEN, and ToolRL add perspectives on training interfaces, horizon growth, stability, and reward design.

**Compare:** reward definition, observation masking, rollout freshness, failed-action handling, environment noise, and the total interaction budget. Keep training cost separate from test-time cost. A dense reward can improve learning while also introducing an exploitable proxy, so assess held-out task outcomes and inspect trajectories that obtain high reward but poor evidence.

### Papers and implementations
