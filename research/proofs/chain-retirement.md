# A fixed delay schedule that retires long chains

[Preregistration](../experiments/colt-chain-retirement-obstruction.md) · [Searches and editions](../experiments/colt-chain-retirement-obstruction-sources.json) · [Manuscript](../paper/colt/chain-retirement.md). 27 December 2026. Written proof, level 2. The comparison is between **costs of partitions**, not between regrets.

## 1. Benchmark and dependencies

Write $b_s=s+d_s$ for the delivery round, with integer $s\le b_s\le T$. Delivery is at the **end** of $b_s$. At prediction $t$ the visible labels are $S_t=\{s:b_s<t\}$. A chain is an increasing list in which each label is visible at every later member. Checking only consecutive members suffices: if $b_s<t$, then $b_s<u$ for every $u>t$.

For a partition $P$ of the rounds into nonempty chains put $F(P)=\sum_{D\in P}\sqrt{|D|}$, and let $I(S)$ be the minimum of $F$ with the schedule known. For the family $\mathcal C$ of maximal chains set

$$
 UB(S)=\min\left\{\sum_{C\in\mathcal C}\|\lambda_C\|_2:
 \lambda_{C,t}\ge0,\quad \lambda_{C,t}=0\ (t\notin C),\quad
 \sum_{C\in\mathcal C}\lambda_{C,t}=1\ (1\le t\le T)\right\}.
$$

**Source check.** This is Gatmiry and Schneider's primal (3), COLT 2024 §3.2 p. 6, named on p. 7. The graph is known in advance (p. 1, §2.2 p. 5); Algorithm 1 takes it and a feasible solution as inputs. Theorem 3 concerns regret; Theorem 4 on p. 8 identifies the value of dual (7), not a causal way to find a partition.[2]
The preprint has the same programs on pp. 5 and 7, with Algorithm 1 and Theorem 1 on p. 6 and duality numbered Theorem 2, not 4.[1]
No learning-rate convention, regret bound, logarithmic factor or strong duality is needed in §§2–3.

**Direct comparison.** Every chain extends to a maximal one by finiteness. For each part place its indicator in its chosen maximal row, padding with zeros. If several parts choose the same row, add their indicators. Column sums are one by disjointness, and the triangle inequality bounds the resulting objective by $F(P)$. Conversely the sum of all row vectors is the all-ones vector. Thus

$$\sqrt T\ \le\ UB(S)\ \le\ I(S)\ \le\ F(P).$$

## 2. Schedule before play

**Proposition.** Fix any integer $m\ge2$, $T=m^2$, and any deterministic rule $A$ legal on every schedule. It knows $T$ but no delays in advance. It irrevocably assigns $t$ to a new chain or appends to an available one, using its past choices and labeled delivery times through $t-1$. It sees no early signal. Use fixed two-expert loss vectors $(0,0)$ and one fixed comparator throughout. There exists a deterministic schedule fixed before play such that, for the resulting partition $P_A$,

$$F(P_A)\ \ge\ m^{3/2},\qquad UB(S)\ \le\ I(S)\ \le\ 2m.$$

**Construction.** With the rule fixed, compute a finite table before running it. In row $t$ feed a copy of $A$ exactly the previously computed deliveries strictly before $t$ (including which rounds delivered nothing). Record its assignment. Mark $t$ if the chosen chain now contains exactly $m$ labels. Set $b_t=T$ if marked and $b_t=t$ otherwise. Keep this mark even when $t=T$. The prescribed delay $b_t-t$ is legal. Process simultaneous reports as a labeled batch, or in the same fixed label order in both runs.

There is no circular query: at the time of the assignment the new entry has not been delivered under **any** possible completion. Each prefix is realizable, for example by assigning zero delays to all unspecified rounds. No future choice or private random draw is an input. Once all entries are computed, pass only the resulting schedule to the delivery mechanism; do not revise it during play.

**Replay.** Before round 1, the states coincide. Suppose past assignments and all end-of-round batches through $t-1$ coincide. Even a rule that depends on every absent label then chooses the same chain at $t$. The batch at the end of $t$ in either run consists precisely of labels $s\le t$ with table entry $b_s=t$, all with the same values. No future row can contribute to that batch. Hence states agree for the next step. Induction includes the last assignment, made before the entire final batch. In particular marks computed off-line describe the actual chain sizes at assignment.

## 3. Two partitions of the same rounds

After a chain reaches size $m$, its last label cannot be used at any later prediction, even at $T$. Thus no final length $k$ exceeds $m$. Summing $\sqrt k\ge k/\sqrt m$ gives $F(P_A)\ge T/\sqrt m=m^{3/2}$. Each mark ends a distinct length-$m$ chain, so the number $r$ of marks satisfies $mr\le T$.

All $T-r$ unmarked labels form **one** chain: for any two of them $s<t$, $b_s=s<t$. Give each mark a singleton. These parts cover every round exactly once and cost

$$\sqrt{T-r}+r\ \le\ \sqrt T+T/m=2m.$$

The comparison in §1 applies even when a singleton is not maximal. Both $F(P_A)/I(S)$ and $F(P_A)/UB(S)$ are therefore at least $\sqrt m/2=T^{1/4}/2$. For every family $(A_T)$ and every finite $C>0$, take an integer $m>\max\{1,4C^2\}$ and apply the construction to $A_{m^2}$. This gives a strict violation of the proposed factor $C$. Neither a single schedule for all rules nor an adaptive adversary during play is asserted.

## 4. Independent checks by the integrator

**Closed intervals.** Represent each job by $[s,b_s]$. A chain is a color class of pairwise disjoint closed intervals; touching at a shared endpoint is a conflict. A marked interval contains $T$ and blocks its color for all later starts. The other members of that color are exactly $m-1$ earlier points. Thus the marked colors account for $mr$ jobs, and each remaining color has fewer than $m$ jobs. Charging every job the reciprocal square root of its color's final size sums exactly to the online cost and charges each job at least $1/\sqrt m$. This also excludes a putative improvement by opening extra colors to avoid reaching the threshold.

The point class and the $r$ exceptional intervals give an assignment matrix: an unmarked column has one unit in the point row, a marked column one unit in its own row. All other entries are zero, including padding. Extending rows cannot introduce a second unit, even if their supports are placed in a common maximal chain. A mark at $T$ is itself a point and still gets only its exceptional row. This verifies the comparison column by column, with no need to recognize marks from the final delays.

**Dual check.** In (7), any feasible nonnegative $\mu$ has $\sum_{t\in C}\mu_t^2\le1$ on each maximal order, hence also on any suborder. Cauchy–Schwarz bounds the sum on the unmarked labels by $\sqrt{T-r}$ and the singleton bounds contribute at most $r$. This recovers the offline bound on $UB$ via Theorem 4.[2]
For the equality check, Appendix D.1 pp. 21–22 (17)–(20) relaxes column sums to at least one (shrink excess columns), dualizes coverage and separates rows.[2]
Equivalently, use only supported variables: assigning two to every such variable strictly covers every column since every singleton extends to a maximal order. The convex relaxation therefore has strict feasibility. For a multiplier $\mu\ge0$ the row infimum of $\|x\|_2-\langle x,\mu_C\rangle$ over $x\ge0$ is zero at $x=0$ for $\|\mu_C\|_2\le1$ (including the zero multiplier), and is unbounded below along $x=a\mu_C$, $a\to\infty$, otherwise. This avoids division by a zero norm. Compare preprint Appendix C.1 pp. 17–18.[1]
Weak duality alone would not turn an upper bound on dual values into an upper bound on the primal. The direct certificate in §3 avoids that dependency.

**Extremes.** Opening a new chain every time yields $r=0$, $F=T$, $UB=I=\sqrt T$. Filling each chain until blocked yields $m$ consecutive groups of $m$, marks at $m,2m,\ldots,T$, and $F=m\sqrt m$. Only $m-1$ marks then have strictly positive delay. Confusing marks with positive delays would miscount this case. At $m=2$ the claimed ratio bound is below one, harmless since divergence uses arbitrarily large $m$.

**Scope.** On the chosen vectors every learner has zero regret. The result rules out a uniform comparison of this certificate, not a regret guarantee, even for a learner that uses chains. It does not cover reassignment, fractional decisions or randomization: fixing a seed before making the table would generally change the schedule with the seed. The factor already holds against the offline integral optimum; no integrality gap is required. Originality and the general arrival-only question remain open.

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
