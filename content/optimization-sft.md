Supervised fine-tuning can train the sequence of reasoning and tool-use actions, making it a direct route to a learned decision policy. Its effectiveness depends on what the demonstrations show: successful actions alone, recovery from mistakes, evidence evaluation, context updates, or explicit stopping decisions.

WebDancer uses a supervised cold start before reinforcement learning. OpenSeeker emphasizes high-quality synthesized trajectories in an SFT-based recipe. Compact-agent studies add their own combinations of SFT, RL, model fusion, or context processing; the use of a small dataset does not imply that a method is SFT-only. LongWriter and LongCite train output capabilities that can be used inside a broader agent workflow.

**Compare:** teacher quality, trajectory filtering, loss masking over tool observations, coverage of failure recovery, and generalization to new environments. A useful ablation fixes the base model and inference budget while varying demonstrations and training stages. Report both task success and whether the learned behavior transfers beyond the training task format.

### Papers and implementations
