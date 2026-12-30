# An observation before coding, a partition only for comparison

[Uniform physical cap](../paper/colt/main-proof.md) · [trial and edition pin](../experiments/square-proposition-one-retention-audit.md#review-colt) · written 2, counterexample to direct transfer. This is a separate test from [single-network regret](joint-communication.md). It is not a regret lower bound for the cited learners.

## Which algorithm would have to run?

Van der Hoeven, Hadiji and van Erven, *Distributed Online Learning for Joint Regret with Communication Constraints*, [arXiv:2102.07521v2](https://arxiv.org/pdf/2102.07521v2), 25 October 2021, pp. 2–4, 8, 10–11, 24–28. At each activation the active node predicts, **receives** a subgradient, then communicates. The budget $b$ controls bits, not the number of distinct labels ever disclosed. Restrict the activation sequence to each member $F$ of a fixed collection $\mathcal Q$. Write $n_F$ for its length, $D_F$ for its diameter, $D_* = \max_F D_F$ and $\gamma_F(t)$ for the missing earlier inputs of that subsequence just before prediction. The lag functional for magnitudes $a$ is
$$
 L_F(a)=\sum_{t:I_t\in F}\left(a_t^2+2a_t\sum_{s\in\gamma_F(t)}a_s\right).
$$
The diagonal matters even with no missing input. In the expert game set $g_t=\ell_{t1}-\ell_{t2}$ and play probability $[y_t]_0^1$ of expert one, where brackets denote clipping. The extension $e_t(y)=\ell_{t2}+g_t[y]_0^1+|g_t|d(y,[0,1])$ is convex (slopes $-|g_t|,g_t,|g_t|$), dominates played loss and agrees at both comparator endpoints. Take middle slopes at the endpoints. Thus $d=G=1$ suffices, with scalar subgradient $h_t$.

Appendix C, Lemma 19, plays the **sum** $y_t=\sum_{F:I_t\in F}w_t^F$. All containing learners are live, including both direction and scale updates (Algorithm 2), not just those chosen for comparison. For a disjoint cover $\mathcal P$ of activated nodes by members of $\mathcal Q$, give each selected cell $v_F=u$, the one winning endpoint, and all others zero. Expanding gives
$$
 \sum_t(y_t-u)h_t=\sum_F\sum_{t:I_t\in F}(w_t^F-v_F)h_t .
$$
The identity holds even for a split summing to $u$ per activation. Unselected cells cost at most $|\mathcal Q|\nu$ by the origin guarantee, $\nu=1/|\mathcal Q|$; keep also the selected base costs, at most another one. A comparison does not select which messages must be obtainable. In particular one may not minimize separate expected bounds over partitions chosen on the encoding coins.

For $u=1$ and positive diameters the p. 28 Theorem 9 deterministic and theorem 20 stochastic rate expressions per selected cell, apart from constants, are respectively
$$
 \sqrt{L_F\log(1+|\mathcal Q|D_F n_F)}+2^{-b/D_*}n_F,
 \qquad \sqrt{(1+D_*/b)D_F n_F\log(1+|\mathcal Q|D_F n_F)} .
$$
They use $\lfloor b/D_*\rfloor$ slots in bits per encoding, discard messages older than $D_*$, and the latter requires $b\ge2D_*$ here. We grant arbitrarily many bits per legal disclosure. The deterministic proof (Theorem 18, p. 25) itself pays $4|v_F|\sqrt{L_F}$ even before the positive errors and logarithmic terms, and $4|v_F|\epsilon n_F$ for approximation. A code too coarse to distinguish zero and a unit ($\epsilon\ge1/2$) already incurs linear price. For the stochastic calculation pp. 26–27 use a common decoded estimate before conditioning back; the displayed diameter charge alone suffices below. We do not infer a lower bound on regret by reversing big-O.

Section C.1 includes radius zero. With $D_*=0$ the bit division is not defined; plugging zero into a simplified rate is not an online guarantee. With immediate returns, a fair choice between $(0,1)$ and $(1,0)$ at the first label and ties thereafter costs expected regret $1/2$ against a zero-loss expert. Give singletons a local learner with no communication cost, retaining only the square-root diagonal for unit inputs. Reusing a free issuer locally is legal. Calling several issuers one virtual node does not give them one another's state.

## A missing observation, even at full budget

Activate adjacent nodes A then B with both singletons and their edge in the family. The first pair, either $(0,0)$ or $(1,0)$, returns at end 2; all later pairs are $(0,1)$ and immediate. Expert one wins for $T\ge256$. The physical price is at most $1+\sqrt{T-1}$ by a singleton and the remaining chain, extending to maximal chains with zero padding. The first issuer is busy at 2. With a common tape both histories up to prediction 2 have the same empty return batch, including at $B=T$. The gradient required after action 1 has magnitude zero versus one. Neither a fine deterministic encoding nor a common unbiased encoding with those different means can be generated there. This concerns the required input, not whether the next actions necessarily differ. Selecting the singletons for comparison does not remove the edge learner. Removing the edge learner entirely leaves the local-cost question below.

## Grant stale exact updates and the best partition

Take $T=m^2$, $m\ge16$ a multiple of four, $C=2m$, $B=T/8$. Hold a uniform $m$-subset to the end of $T$; return everything else immediately. Every table has $UB\le\sqrt{T-m}+m$ by the same padding, merging coincident rows by the triangle inequality. Use $(0,1)$ throughout, so $|h_t|=1$ and $u=1$. Computing an input merely by guessing this table would not be legal on all tables.

Fix the routing tape. In the first $T/2$ decisions mark a decision short if its issuer has at most $16m$ prior assignments. The mark is made before the current hold is known, so the conditional hold probability is at most $2/m$. Every long hold retires a different copy, consuming more than $16m$ disjoint earlier decisions. Thus the expected number of short holds is at least $m/2-T/(32m)=15m/32$, giving at least $15T/64$ short decisions in expectation. Keep those short labels never made public: at least $7T/64$ in expectation, even subtracting the whole cap. This uses the selection count of the [cap proof](../paper/colt/main-proof.md), not independence of a hindsight list and its holds.

For **any** cell let $x_i$ count kept labels on actual issuer $i$, $n=\sum x_i$, $R=16m+1$. Each $x_i\le R$. Every earlier kept input is missing at any later decision by a different issuer: changing just that earlier pair to zero leaves the latter's view unchanged, including routing and publications, and changes the required input. Thus
$$
 L_F\ge n+n^2-\sum_i x_i^2\ge\left(\sum_i\sqrt{x_i}\right)^2\ge n^2/R.
$$
The middle inequality uses integrality of positive counts. This bound holds simultaneously for every subset, including subdivisions of issuers. A valid diameter bound on the number missing implies $L_F\le(1+2D_F)n_F$, so the positive-diameter stochastic display too prices at least a constant times $n/\sqrt R$ on these unit inputs. Otherwise that diameter does not bound the actual delay. A genuinely zero-delay singleton pays at least $\sqrt{n_F}$ under our favorable convention and has $n\le R$. Sum over the partition. Even replacing the winning endpoint by a separate comparator of absolute value below $1/2$ costs at least $n_F/2$ to translate back since $e_t(y)=|1-y|$; for larger absolute values retain the constant fraction of the charge. For the exact component root price an exact split also pays by $\sum_{F:I_t\in F}|v_F|\ge1$.

Averaging over tapes and then fixing a hold set gives a fixed legal table with expected root price at least $7T/(64\sqrt R)$ for the endpoint comparison, order $T^{3/4}$, versus target at most $(2+\sqrt8)m$. The obstruction survives $B=0$ for observations but that endpoint alone would not separate the rates. One interior sequence suffices against uniformity.

**Clipping check.** An alternative reduction sends $h_t=g_t$ if $g_t(y_t-[y_t]_0^1)\ge0$ and zero otherwise. It still dominates clipped linear regret against either endpoint: when dropped, the clipped choice is optimal. The constant table alone would be unsafe for that rule. Instead take independent fair signs for the first half and $g_t=-1$ thereafter, so one remains a weak winner. Each short decision retains unit magnitude with conditional probability at least half before its sign. At $B=T/16$ at least $7T/128$ such short labels remain unpublished in expectation. The same zero-change and subset proof applies to these retained exact inputs and the fixed endpoint. Averaging fixes signs as well as dates.

These are direct protocol and certificate obstructions. They do not cover every stochastic surrogate, redesigned base learner, proof using cancellations, or arbitrary causal reduction. They neither change the cap theorem nor establish priority.
