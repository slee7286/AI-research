# Why a communication budget is not a returned-label budget

The direct scalar Theorem 7 transfer fails. This is a counterexample to a protocol identification and a test of a bound, **not** a regret lower bound for a distributed algorithm. See the [target theorem](../paper/colt/main-proof.md) and [registered decision](../experiments/square-italic-embedding-invariance.md#review-colt).

## Match the comparator first

Use van der Hoeven, Hadiji and van Erven, [Distributed Online Learning for Joint Regret with Communication Constraints](https://arxiv.org/pdf/2102.07521v2), arXiv:2102.07521v2, Oct 2021, SHA-256 `c9047ade6a9daad8c2e86432935c3a609576a77690000cbe8ac42b4c1b9480ec`. Page references are to this edition. At round $t$, identify the active node with the selected copy. For a probability $w$ of expert one, write $g_t=\ell_{t1}-\ell_{t2}$ and $f_t(w)=\ell_{t2}+wg_t$. Their joint regret (pp. 2, 5) becomes $\sum_t(w_t-u)g_t$ with one fixed $u=1$ for $\sum g_t\le0$, zero otherwise. Grant the constrained reduction to $[0,1]$ (p. 6); the unconstrained product need not itself be a probability. No comparator switch is needed.

The protocol on pp. 2, 5, 7–10 observes the active node's gradient **before** encoding and forwarding. The network has diameter $\Delta>0$ on nodes, not a physical graph on time labels. Its $b$ bits per node per round give $k=\lfloor b/\Delta\rfloor$ bits per gradient. At dimension one and $G=1$, even a clique with two bits meets the stochastic threshold. Appendix D.2 pp. 29–30 samples the sole coordinate, not the round. Inputs 0 and 1 round exactly at these parameters. Grant intended bounded unbiased coding for both signs; we need no interpretation of negative signed rounding on p. 29 or the reversed slot ratio at the end of p. 27.

Theorem 7 p. 10, Algorithm 2 p. 24 and B.2 pp. 26–27 feed $\hat g_t$ to the direction and $z_t\hat g_t$ to the scale, predicting their direction/scale product. The proof replaces the true gradient by its conditionally unbiased estimate **after prediction**, then charges the encoded sequence by Theorem 18. Algorithm 1's correction uses available gradients and those missing at earlier predictions. Neither skipping an update nor zeroing all unpublished gradients is that identity. The displayed order is $\nu+|u|\widetilde O(G\sqrt{(1+\Delta/b)\Delta T})$. More incisively, the first expression for the charge on p. 27 includes both $4\sqrt{\widehat\Lambda}$ and $276H\Delta\ln_+(312|u|H\Delta/\nu)$, with $H=2G$ here, $\ln_+\ge1$, and
$$
 \widehat\Lambda=\sum_t\left(\hat g_t^2+2|\hat g_t|\sum_{s\in\gamma(t)}|\hat g_s|\right)
$$
for missing predecessors $\gamma(t)$ (pp. 4, 26–27). We test this expression, not a lower bound inferred from big-O. Grant the auxiliary bookkeeping and the favorable slot convention. Immediate feedback, full publication and a clique can supply the inputs; the question is uniformity.

## Before return

For each even integer $a\ge4$, let $T=a^4$, $C=2a^2$, $B=T$. In each of $a^2$ blocks of length $a^2$, return its first $a$ reports at block end and all others immediately. Use a chain of the immediate positions and one chain per delayed position across blocks. Extend each to a maximal chain with zero weight on added positions; combine coincident rows by the triangle inequality. Thus
$$
 UB(S)\le\sqrt{T-a^3}+a\sqrt{a^2}\le C.
$$
Take $(0,1)$ everywhere except at label 1, which is either $(0,0)$ or $(1,0)$. These are fixed tables with the same best expert $u=1$. On a common exogenous tape the histories through the empty end-1 batch coincide. The first issuer is still busy at decision 2. Even unlimited public capacity for returned labels cannot form an end-1 code with decoded means 0 and 1 on identical histories. In a clique the next active node would already receive it. Larger diameters do not manufacture the issuer's input. This distinguishes required messages, not necessarily the next actions of all possible implementations.

## After return

Even grant deferred coding. Use the same $T,C$ and $B=T/8$, returning labels $2j-1,2j$ at end $2j$. Parity gives two chains costing $\sqrt{2T}\le C$. Take $(1,0)$ through $3T/8$ and $(0,1)$ thereafter. The sum of gradients is $-T/4$. By decision $T$ this prefix has returned, but one copy owns at most one label in each consecutive pair. Even with disjoint publications it sees at most $3T/16+T/8$ prefix values, missing at least $T/16$.

If $\Delta<T/16$, the source condition $|\gamma(T)|\le\Delta$ requires a prefix input absent from the selected copy's legal view. For a random router the finite union of the events that a particular such label is required has probability one. Choose a **fixed** label with positive event probability. Change just that pair to $(0,0)$. The comparator stays one. On these tapes the dates, loss-blind assignments, timing and contents of publications, and selected private view coincide; the required code differs. Here the network and forwarding follow the direct protocol, not an extra value-dependent communication channel. With inflated $G$ and ordinary fresh bounded unbiased rounding, the event that every prefix estimate is nonzero still has positive probability (conditional probability at least $1/H$ each). Apply the same finite union on that event; zero encodes to zero. An expected bit count cannot certify a hard cap.

For $\Delta\ge T/16$ the explicit diameter term is at least of linear order for $u=1$, whereas $F=C+T/\sqrt{T/C+B}\le(2+\sqrt8)a^2$. A disconnected collection of separate algorithms is not this single-network theorem.

## Give the stale repair all the values

Return to the block dates with $B=T$ and set every pair to $(0,1)$. Give the learner all returns and even grant the suggested delay substitution (pp. 6, 11). With exact scalar codes the minimal physical missing set charges $s$ at $s+1,\ldots,b_s$, **including** decision $b_s$. Hence
$$
 \Lambda_*=T+2\sum_s(b_s-s)=a^4+2a^2\sum_{i=1}^a(a^2-i)=2a^5-a^3.
$$
Counting pending predecessors instead gives $\min(j-1,a)$ at block position $j$; for $a=4$ this gives 864 incidences and lag 1984. Thus the square-root charge grows as $a^{5/2}$ while $F\le3a^2$. This is a large certificate even on an easy table.

For fresh, bounded, conditionally unbiased estimates on this fixed sequence, the lag $Y$ on the physical missing pairs has $\mathbb E Y\ge\Lambda_*$ by conditioning each cross product on earlier coding draws and using $|g_t|=1$. Also $Y\le H^2\Lambda_*$. Thus $\mathbb E\sqrt Y\ge\mathbb EY/(H\sqrt{\Lambda_*})\ge\sqrt{\Lambda_*}/H$, not a reverse Jensen step. Substituting a maximum delay at least $a^2-1$ in the diameter charge already requires $H=O(1)$ to meet the target. Reindexing by return instead would pair the loss with the wrong prediction.

Independent time sampling at propensity $p>0$ with inverse weights changes the expected diagonal to $T/p$ but leaves the cross term unchanged. For $B<T$ it can exceed the cap. Truncation loses positive propensity after exhaustion; a uniform size-$B$ sample has next propensity $(B-1)/(T-1)$ after the first inclusion, not $B/T$ for $0<B<T$. This does not bar sampling. It explains why the [fixed publisher and cutoff proof](../paper/colt/main-proof.md) needs its own cancellations and physical charges. Revisit only for a legal direct simulation or elimination of the missing inputs **and** a uniform rate argument within the source. No claim about other aggregation results, new analyses, priority or efficiency.
