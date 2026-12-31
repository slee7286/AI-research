# Exploration before the task is known

**Mathematical foundations of reinforcement learning.** A robot gets to explore a building before anyone tells it which room matters. Once told, it has only a few more attempts. How much of the later learning can the first phase replace?

Fix a class of finite episodic Markov decision processes with unknown transitions, a common start and horizon, and a known family of bounded reward functions. Nature fixes the dynamics and one reward before any random draws. The learner observes states and actions for $n$ reward-blind episodes. It then gets the whole reward function, can relabel earlier trajectories and gets $m$ further episodes of its own choosing. It must return an $\epsilon$-optimal policy with probability at least $1-\delta$ for each fixed pair. Do not silently let nature pick the reward from the observed data.

**Theorem target.** Characterize the least $m$ as a function of $n$, precision, confidence and which informative transitions the tasks share. Seek matching bounds and the point where additional exploration before disclosure ceases to be worth as much as a targeted episode. Compare with learning only after disclosure and with no second phase.

## Claim map · branch experiment

[Written proof, level 2](../proofs/branch-disclosure.md). With $0<\epsilon\le1/16$, $0<\delta\le1/10$, put $L=\epsilon^{-2}\log(1/\delta)$. For $K\ge2$ unrestricted pairs use $B=m+n/K$; for one shared pair use $B=m+n$. In each case $B\ge3L$ suffices and $B\ge3L/256$ is necessary, including adaptive prefixes and randomized output policies. The hardest branch is selected from expected visits before any draws. This is a testing control, not a general RL theorem. Reopen on a policy evading that fixed-task test, an allocation error or direct prior coverage. The spread test below now isolates one partial-sharing boundary.

**Spread at most twice the accuracy.** [Proof and comparison to Du et al.](../proofs/gap-spread.md), written 2. For arbitrary baselines the unrestricted threshold still holds: $m+n/K\ge21L/256$ is necessary and $3L$ suffices. Under a tie law choose a least-visited branch in expectation and a sign receiving at most half the policy mass with probability at least half. Shift all gaps infinitesimally in that direction and the chosen one a further $2\epsilon$. The strict loss is proved before taking a scalar information limit. With identical gaps, one reference branch instead suffices for the pooled order. No general RL tradeoff or claim of priority. Reopen on a mixed-policy or information defect. The strict interior is now covered below.

**Known spread cap.** [Proof](../proofs/slack-frontier.md), written 2. For $D\in[0,2\epsilon]$ and $r=1-D/(2\epsilon)$ replace the budget by $m+n[1/K+(1-1/K)r^2]$. At least $21L/256$ is necessary; $L/2+1$ suffices. Fair signed contrasts cancel baselines, and a clipped mixed action uses indirect weight $r$. A common displacement plus one rare exception charges $r^2$ information on indirect visits. This is a fixed-task frontier only. Reopen on a loss or information defect. The single-sign auxiliary check is withdrawn; the KL proof survives. See the dated correction there.

**Unequal pair distances.** [Optimal blind coefficient](../proofs/metric-frontier.md), written 2. For a known pseudometric on the signed gaps, use $a_{ij}=(1-d(i,j)/(2\epsilon))_+$ and maximize the worst disclosed column $\rho=\max_p\min_j\sum_i p_i a_{ij}^2$. With $B=m+n\rho$, $21L/256$ is necessary and $128L/255$ suffices. Draw blind visits from the optimizing distribution; a least-covered null column has a feasible simultaneous cone of alternative gaps. Uniform branches can lose an unbounded factor even with two zero-distance classes. This is a fixed-task, two-action result, not a general MDP claim or a proof of priority over transfer designs. Check three actions before extrapolating. Reopen on a mixed-output or adaptive exposure defect.

**Original test.** At the root choose one of $K$ branches, then one of two actions with unknown binary success probabilities. Task $j$ pays only on success in branch $j$. Compare independent unknown action gaps across branches with the same unknown pair shared by every branch. Can the information available for the worst task scale like $m+n/K$ in one family and $m+n$ in the other? Require a lower bound for arbitrary history-dependent exploration, not just a bad uniform policy. If this contrast survives, try to replace branch count by a quantity computed from attainable state–action visits. Two systems with equal proposed complexity but different tradeoffs would refute that formula.

**Closest controls.** Ridel and Cohen study exploration without external rewards and planning for rewards revealed later.[1] Li et al. combine offline data and online interactions without requiring rewards during collection.[2] Here the learner designs the first dataset and can direct a second budget using the revealed task. Before promoting the idea, check whether existing hybrid learning bounds already imply the full two-budget tradeoff.

## Sources

[1] https://proceedings.mlr.press/v306/ridel26a.html
[2] https://arxiv.org/pdf/2305.10282v1
