# Can the delayed-update proofs already pay the chain cap?

[Registered comparison](../experiments/colt-causal-proof-credit.md) · [Searches, editions and page checks](../experiments/colt-causal-proof-credit-sources.json) · 30 December 2026 UTC

## Common experiment

Take known $T=m^2$ for integer $m\ge16$. Fix a table of loss pairs $\ell_t\in\{0,1\}^2$ and dates $t\le b_t\le T$ before the learner's independent coins. At the end of $k$ disclose the labels and both losses for exactly the labels with $b_t=k$. Before action $t$ the learner has its tape, past actions and the timed batches through $t-1$, including absences. There is no other signal, even of the scalar loss or current delay. Reports do not depend on play.

Let $g_t=\ell_{t1}-\ell_{t2}$ and $x_t$ be the marginal probability of expert one on a fixed table. Expected regret equals $\sum_t x_t g_t-\min(0,\sum_t g_t)$. Thus the comparator is the better fixed expert **of this table**, not the expert minimizing prior mean loss. The target is one policy per horizon, no prior or schedule input, with a universal $O(\sqrt{T\log T})$ bound on every retained table.

Use Gatmiry and Schneider, (3), PDF p. 6: on $S_t=\{s:b_s<t\}$ minimize $\sum_C\|\lambda_C\|_2$ over nonnegative rows supported on maximal chains, with each column summing to one. Retain precisely $UB(S)\le2\sqrt T$. A chain requires $b_s<t$ for every pair $s<t$ in it. The graph is given in that work (p. 1); Algorithm 1 takes it and a feasible allocation (p. 7). We import the program, not a policy. The simplex comparator in (1), p. 4, has the same value.[2]

Write $P=\sum_s(b_s-s)=\sum_t|\{s<t:b_s\ge t\}|$, counting each pending decision once. Page numbers below are PDF pages, not volume pages.

## Causal controls before taking absolute values

| Control | Information and play | Comparison on a fixed input |
|---|---|---|
| Quanrud–Khashabi (QK), pp. 2–4 [11] | $d_s=b_s-s+1$, $D_Q=T+P$; take an affine loss $\ell_{t2}+xg_t$ on $[0,1]$. After play project $x_t-\eta\sum_{b_s=t}g_s$ once. | Any fixed $y$, hence a winning endpoint; rounding by an independent coin preserves mean loss. No prior. Fixed parameter; optimal printed tuning uses total delay. |
| QK, pp. 6–8, 12–13, 16 [11] | Perturbed leader uses costs delivered through $t-1$ plus uniform noise. Delayed mirror descent accumulates delivered subgradients in the dual. No future graph. | Any fixed action, in expectation for perturbations. Signed scalar costs work for Theorem 3.1, not directly for B.1. |
| van der Hoeven et al. (VH), pp. 4–8 [15] | $d_s=b_s-s$, $o_t=S_t$, $m_t=[t-1]\setminus o_t$, $D=P$. (1) minimizes estimated cumulative loss on $o_t$ plus a fixed regularizer. Assume known $T,D,d_{\max}\ge1$ for tuning on nontrivial schedules. | Fixed $u$ for the generic decomposition; in §4 the best fixed action for oblivious losses. With two unit vectors, Algorithm 1 samples with mean $w_t$; derive the selected coordinate from each full report using the saved action and propensity. No prior. |

**Projected gradient.** Put $x_{k,s}=x_k-\eta\sum_{r<s:b_r=k}g_r$; this is an unprojected point inside the calculation, not a decision. Theorem 2.1, (2) on p. 4, bounds regret by

$$
 (2\eta)^{-1}+\eta T/2+\sum_s g_s(x_s-x_{b_s,s}).
$$

Expanding squares in batch order and projecting only at the end verifies the sign. Equations (3)–(4) on p. 5 charge movement by intervening updates instead. The resulting scale is $1/\eta+\eta(T+D_Q)$. Remark 2.3 explicitly invites a sharper signed argument; orthogonality is not automatic here.[11]

**Leader and mirror.** Compare the delivered and full past leaders with the same perturbation distribution. Their signed expected difference in current cost, delivered minus full, is bounded by $\epsilon\|\sum_{s<t:b_s\ge t}c_s\|_1\|c_t\|_\infty$ by Lemma 3.3. Grant this stronger line before replacing the norm by a count. The uniform cubes of side $1/\epsilon$ mismatch on at most an $\epsilon\|\text{shift}\|_1$ fraction by coordinate union; the diameter bound controls the remaining cost difference in either direction.[11]

Lemma 3.4 on p. 8 prints the opposite sign from the final comparison and the displayed prefix there uses $s+d_s\le t$. We use the algorithm on p. 6, the p. 2 delivery convention $s+d_s-1\le t$ and the symmetric comparison above. Thus even with consistent indices the count costs $\epsilon P$ on top of the undelayed comparison in Lemma 3.2. Theorem 3.1 reports order $1/\epsilon+\epsilon D_Q$; doubling as discussed on pp. 3 and 6 addresses knowledge of the total, not the size of the bound.[11]

For mirror descent retain the exact split (9) on p. 13: for affine losses the ordinary first term uses the dual update's primal point just before applying each returned gradient, and the second is the signed inner product of that gradient with play minus that point. Example A.4 gives exponential weights. Theorem A.5 still pays $T+D_Q$ in the step-size term. Theorem B.1 uses a shifted grid and nonnegative costs; its expected-cost comparison uses the perturbed leader's marginals.[11]

**Regularized leader.** In VH (2), p. 5, $H_1$ compares play to the optimizer after adding the **true** missing past losses, dotted with the current true loss. $H_2$ changes those missing losses to estimates and $H_3$ adds the current estimate. The decomposition also has bias and cheating-regret terms. These auxiliary optimizers are not available at play. With exact full losses the bias and $H_2$ vanish; the others need not.[15]

In Appendix A, (7) on p. 20 bounds $H_1$ via the local norm of the missing sum, then by $8\alpha^2|m_t|$; (8)–(9) handle stability and the leader term. Lemma 2 and Corollary 3 (pp. 6–7) require local Hessian control, small loss and estimate norms and second moments; the corollary adds conditional unbiasedness and cross-term cancellation for pending estimates. Even granting these, its right side contains $16\alpha^2 P$ as well as regularization and $16\beta^2T$. Exact estimates remove estimation noise, not the missing true sum.[15]

Algorithm 1 and Theorem 4 on p. 8 retain both total and maximum delay, with the log barrier in (4). The observation line can be implemented by processing each newly available label once before the next relevant optimization, not by adding every old estimate again. The other applications (Theorems 7–8, pp. 11–12) retain delay costs too. Appendix E (Algorithm 4, Theorem 14, p. 36) doubles the estimate of maximum delay using observed delays, with $T,D$ supplied; its guarantee still charges the maximum. These parameter issues are distinct from advance access to a graph.[15]

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[11] https://www.kentquanrud.com/papers/delayed_learning.pdf
[15] https://proceedings.mlr.press/v195/hoeven23a/hoeven23a.pdf
