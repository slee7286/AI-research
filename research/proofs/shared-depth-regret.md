# Regret against a single expert when copies cannot share feedback

[Trial](../experiments/colt-shared-depth-regret.md) · [Source checks](../experiments/colt-shared-depth-regret-sources.json) · [Manuscript](../paper/colt/chain-retirement.md). 29 December 2026. Written argument, not a formal verification.

**Claim.** For every integer $m\ge2$, $T=m^2$, each deterministic arrival-only router with possibly randomized, feedback-isolated predictions admits a fixed schedule and fixed binary loss vectors with expected regret at least $T^{3/4}/(2\sqrt3)$ against one best fixed expert, although the full graph has $UB\le2\sqrt T$. The distinction is between what arrives and what the assigned copy may use. Section 6 explains why the regret order is a short deduction from prior graph theory once this distinction is made.

## 1. Compile the table without seeing any losses

Fix an integer $m\ge2$, $T=m^2$, then a learner (its rules, not a realization of its coins). We must choose **one** table and one sequence of loss pairs before play. Let $b_s\in\{s,\ldots,T\}$ be the delivery round for label $s$. The whole pair is delivered at its end. The public record contains times and indices, not values. At $t$ there is no advance signal; even a delivery due at $t$ is not yet visible. Break batch ties in increasing label order.

The router, legal on every such input, is a deterministic function of time, earlier assignments and this public history through $t-1$. It creates a chain or appends to a chain whose last report has returned. Fixing the horizon and router, compute rows $t=1,\dots,T$ in order. Give the router the already computed history, including empty batches. Record its assignment and the new position $h_t$ in that chain, starting at one. Set $b_t=T$ if $h_t=m$ (a mark), and $b_t=t$ otherwise.

This [retirement construction](chain-retirement.md) is a finite recursion, not an adaptive delay adversary. No later row can deliver earlier than its own index, so every prefix can be completed without changing what the router saw. Starting with empty histories, agreement through $t-1$ forces the same assignment at $t$; the same indices then arrive at its end. This proves replay for every choice of losses and prediction seeds. In particular no report at $T$ can affect even the last assignment. Each marked chain is unavailable for the rest of play, so all depths are at most $m$. Even a mark at $T$, with delay zero, accounts for a distinct chain of size $m$. The number $r$ of marks satisfies $rm\le T$.

## 2. Make the good expert common across chains

Draw independent uniform signs $\epsilon_1,\ldots,\epsilon_m$, independent of the entire private random tape $U$. Give every round of depth $j$ the **same** loss pair

$$\ell_t=\big((1+\epsilon_j)/2,(1-\epsilon_j)/2\big),\qquad j=h_t.$$

These are oblivious binary vectors. At $t$ the learner plays a distribution $(p_t,1-p_t)$, including the case of a sampled pure action by putting its random draw into $U$. Its loss is the dot product. The rule may vary with time and copy. The restriction is on **information**, not independence of the copies: the action may use public timing and assignments, $U$, and previous losses from this chain only.

Fix the table. All public times, empty batches, indices, assignments and depths are constants. At depth $j$, the preceding vectors in this chain have depths $1,\ldots,j-1$. Thus $p_t$ is measurable with respect to $\sigma(U,\epsilon_1,\ldots,\epsilon_{j-1})$: start with an empty local history and substitute earlier local actions and states recursively, since they use only subsets of those same inputs. A shared tape does not change the inclusion. Neither a random generator advanced according to other chains' observations nor a shared state encoding those observations is exogenous randomness.

This is **not** conditional fairness given every report received by time $t$. A depth-one report in one chain reveals the sign to a global observer before many other chains start. Even actions could relay it: a copy seeing the first vector could signal its better expert by its next action. Reading that signal elsewhere would use another chain's loss, not just public timing. For example, assign rounds one and two to the same chain and open a new one on round three: those first two assignments are legal on this table even for $m=2$. The action at two could disclose $\epsilon_1$ before the new chain's first prediction. Such a channel is excluded by the stated input list, not by the delay rule alone. Public actions independent of outside losses, or recoverable from the allowed inputs, cause no problem.

Consequently the learner loss $1/2+(p_t-1/2)\epsilon_j$ has conditional mean $1/2$ in the indicated sigma field. Summing expectations gives $T/2$, without any independence claim about the actions. A single shared sign across **all** depths would fail this test after the first report.

## 3. One hindsight minimization

Let $w_j=|\{t:h_t=j\}|$, zero for unused depths, and $Z=\sum_j w_j\epsilon_j$. The **two totals** are $(T+Z)/2$ and $(T-Z)/2$. The best fixed expert therefore loses $(T-|Z|)/2$. This is not a sum of per-chain minima. Thus for external regret $R$,

$$\mathbb E_{\epsilon,U}R=\tfrac12\mathbb E|Z|.$$

Put $Q=\sum_j w_j^2$. Independence and zero means give $\mathbb E Z^2=Q$. In $Z^2-Q=2\sum_{i<j}w_iw_j\epsilon_i\epsilon_j$ the pair products are orthogonal: distinct unordered pairs leave at least one unpaired sign. Hence

$$\mathbb E Z^4=Q^2+4\sum_{i<j}w_i^2w_j^2\le3Q^2.$$

Apply Hölder with exponents $3/2,3$ to $|Z|^{2/3}|Z|^{4/3}$. Cubing gives $Q^3\le(\mathbb E|Z|)^2\mathbb E Z^4$, so $\mathbb E|Z|\ge\sqrt{Q/3}$. Since $T=\sum_j w_j$, Cauchy gives $T^2\le mQ$. In particular

$$\mathbb E_{\epsilon,U}R\ge\frac{T}{2\sqrt{3m}}=\frac{T^{3/4}}{2\sqrt3}.$$

## 4. Remove the sign randomness and audit the calculation

The left side is the arithmetic mean of $2^m$ numbers $\mathbb E_U R(\epsilon,U)$, each computed under the **same** seed law. Some fixed sign vector attains at least this mean. Choose it before play. The learner need not be deterministic, and the vector need not work for each seed. We used fairness only before this choice, not under the selected input.

Two checks independent of the conditional-mean and pair-orthogonality derivations:

1. Fix $U$, a round of depth $j$ and **all** other signs. Flip just sign $j$. The table and the local action agree in both runs, so the two learner losses sum to one. Pair separately for each round, then sum. In contrast the two expert totals on each run differ by $Z$; ties give exactly $T/2$ to both. No assertion that the whole trajectory stays fixed is needed.
2. Expand $Z^4$ directly. Among ordered quadruples only four equal indices or two equal pairs survive. For each unordered pair of distinct indices there are six placements. The result $\sum_i w_i^4+6\sum_{i<j}w_i^2w_j^2=3Q^2-2\sum_i w_i^4$ confirms the bound. Balanced depths minimize $Q$; opening fresh chains only gives $w_1=T$ and the construction yields mean regret $T/2$. At $m=2$ with two full chains the four sums are $4,0,0,-4$, giving mean regret one, including the two ties.

## 5. Price the actual graph, not the restricted view

Write $S_t=\{s:b_s<t\}$. In Gatmiry and Schneider (COLT 2024, §§2–3, pp. 4–7, (1), (3)), an order requires visibility of **every** earlier member at every later one; the graph is given, and $UB(S)$ is the minimum sum of Euclidean row norms over nonnegative matrices, one row supported on each maximal order and every column summing to one.[1]

By the triangle inequality every feasible objective is at least the norm of the sum of its rows, $\sqrt T$. All unmarked labels form one order, since each returns at its own round end. Put each mark in a singleton. Even at the last round the partition covers each label once. Extend each part to some maximal order by finiteness; put its indicator in that row with zeros elsewhere. If choices coincide, add the indicators in that row. Each column still sums to one and merging cannot raise the objective. Writing $I$ for the best integral sum of square roots gives

$$\sqrt T\le UB(S)\le I(S)\le\sqrt{T-r}+r\le 2m.$$

There is even an elementary performance comparison if given $S$. Choose a minimizing integral partition. On a part of size $k$, play first-expert probability $p$, starting at $1/2$, and on receiving the loss update to the projection of $p-(\ell_1-\ell_2)/\sqrt k$ onto the unit interval. Each update is ready before reuse. For fixed expert indicator $a\in\{0,1\}$, expansion and contraction toward $a$ give

$$ (p-a)(\ell_1-\ell_2)\le\tfrac{\sqrt k}{2}\big((p-a)^2-(p_{\rm next}-a)^2\big)+\tfrac1{2\sqrt k}. $$

Telescope (including a notional final update) to get at most $\sqrt k$ per part for **the same** $a$, hence at most $2m$ in all. This is an existence comparison, not a claim that $UB$ is itself a realized loss or that the graph is causally available.

**Conclusion.** Every learner in §§1–2 admits one such fixed input at each square horizon with $\mathbb E_U R\ge T^{3/4}/(2\sqrt3)$ and $\sqrt T\le UB(S)\le2\sqrt T$. The old zero-loss example alone cannot do this. The proof does not address routing with coins, loss-dependent allocation, global loss memory, or high probability.

## 6. What follows from earlier work?

The proof above uses the published **definition** of the benchmark, not a regret theorem. The following prior implications limit what to claim.

- **Copy reduction.** Joulani, György and Szepesvári, arXiv:1306.0686v2, Fig. 1 p. 2, Algorithm 1 p. 4 and Theorem 1 with proof and n. 2 p. 5, use labeled delayed feedback, a free instance chosen independently of past predictions, creation when all are busy, and updates to the issuing instance.[2]
  Set side information constant, rewards to one minus the losses, use full feedback, delays $b_s-s$, and the two constant experts. A deterministic free-copy implementation without shared observations is included here; we also allow starting copies earlier. With prediction-independent delays and the stipulated base bound, their proof upper-bounds the single supremum by a **sum** of suprema before applying concavity.[2]
  That comparison cannot be reversed. It supplies a relevant architecture, not this lower bound.
- **The rate is already a short deduction.** For the fixed partition $P$, let $H_t$ consist of earlier members of the same chain. This graph is acyclic and transitive, and its maximal orders are exactly the full chains. Each column has only one possible row, so $UB(H)=\sum_{D\in P}\sqrt{|D|}\ge T/\sqrt m$. After fixing the table, integrate the action over $U$ at each possible local view. This defines a deterministic simplex-valued function of that view. For every fixed loss array its loss is the original expected loss by linearity; the comparator does not change. Giving $H$ in advance only enlarges the class. Gatmiry and Schneider §2.2 p. 5 and Theorem 15 p. 17 thus give the order immediately on **H** with factor $1/50$ for bounded losses.[1]
  Applying that theorem instead on **S** would miss the cost of isolation. The added step is to realize a large discrepancy between the two graphs for every allowed router.
- **Even the sign law has a precedent.** Li and Li, arXiv:2612.33697v1, (1) p. 2 and (4)–(5) p. 6, allow only the designated view and private randomness and express doubled regret using the absolute sign sum and predictable contributions; §3 p. 7 explicitly shares signs across disjoint copies.[23]
  Switch gains to one minus losses. On $H$, set $u_t=e_{h_t}$: adjacent vertices have different depths, so the unit vectors are orthogonal on edges. Their Lemma 10, Appendix E.1 pp. 23–24, (21)–(22), assigns signs of Gaussian projections and yields at least $\|\sum_t u_t\|_2/\pi=\sqrt Q/\pi$.[23]
  Indeed take the handle parallel to the sum. The coordinate signs are precisely independent fair depth signs (a global sign flip for losses is immaterial). This even improves the moment constant. The Gaussian handle comparison is against a random expert, dominated pointwise by the best expert in hindsight. No Gaussian result is needed for §§1–5.

**Credit.** The retirement schedule plus the restricted-view reduction is a synthesis. Neither the exponent nor the common-sign trick supports a priority claim. A publication case would need to defend why this information restriction matters beyond a direct consequence of known results. Independent human review remains open.

## Sources

[1] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[2] https://arxiv.org/pdf/1306.0686v2
[23] https://arxiv.org/pdf/2612.33697v1
