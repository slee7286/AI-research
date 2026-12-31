# Exploration before the task is known

**Mathematical foundations of reinforcement learning.** A robot gets to explore a building before anyone tells it which room matters. Once told, it has only a few more attempts. How much of the later learning can the first phase replace?

Fix a class of finite episodic Markov decision processes with unknown transitions, a common start and horizon, and a known family of bounded reward functions. Nature fixes the dynamics and one reward before any random draws. The learner observes states and actions for $n$ reward-blind episodes. It then gets the whole reward function, can relabel earlier trajectories and gets $m$ further episodes of its own choosing. It must return an $\epsilon$-optimal policy with probability at least $1-\delta$ for each fixed pair. Do not silently let nature pick the reward from the observed data.

**Theorem target.** Characterize the least $m$ as a function of $n$, precision, confidence and which informative transitions the tasks share. Seek matching bounds and the point where additional exploration before disclosure ceases to be worth as much as a targeted episode. Compare with learning only after disclosure and with no second phase.

**First test.** At the root choose one of $K$ branches, then one of two actions with unknown binary success probabilities. Task $j$ pays only on success in branch $j$. Compare independent unknown action gaps across branches with the same unknown pair shared by every branch. Can the information available for the worst task scale like $m+n/K$ in one family and $m+n$ in the other? Require a lower bound for arbitrary history-dependent exploration, not just a bad uniform policy. If this contrast survives, try to replace branch count by a quantity computed from attainable state–action visits. Two systems with equal proposed complexity but different tradeoffs would refute that formula.

**Closest controls.** Ridel and Cohen study exploration without external rewards and planning for rewards revealed later.[1] Li et al. combine offline data and online interactions without requiring rewards during collection.[2] Here the learner designs the first dataset and can direct a second budget using the revealed task. Before promoting the idea, check whether existing hybrid learning bounds already imply the full two-budget tradeoff.

## Sources

[1] https://proceedings.mlr.press/v306/ridel26a.html
[2] https://arxiv.org/pdf/2305.10282v1
