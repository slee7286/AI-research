# Credit for controlling the path after entry

## The comparison that matters

Zhou, Mertikopoulos, Bambos, Boyd and Glynn, *On the Convergence of Mirror Descent Beyond Stochastic Convex Programming*, already control **maxima**, not just endpoints. Their later text even allows a choice of late starting index in a displayed bound. The question is which energy, comparator and error budget this controls.

Use PDF pages. **M** is the Mertikopoulos copy [91]; **B** is the Boyd copy [94], DOI 10.1137/17M1134925 on p. 1, with placeholder volume and pagination. Their files have July 2018 and February 2020 build dates respectively, not assumed publication dates. One work, two readings; [receipts](../experiments/d1-sublevel-credit-boundary-sources.json). In particular **(5.15) is not interchangeable between copies**.

| Dependency | Primary text | What can be taken from it |
|---|---|---|
| Model and information | M pp. 3–4, 6–8, 10, 26; B pp. 3–4, 7–8, 10, 26. Assumptions 1–2, Algorithm 1, footnote 3, (2.12), (3.6)–(3.8), (B.8)–(B.9).[91][94] | Compact convex domain, a.s. continuously differentiable samples (p. 4 mentions nonsmooth extensions), uniform second moment, **not** an a.s. gradient cap. An initial dual score is chosen before sampling, with trivial initial history. IID draws imply centering and a second moment bound given history through draw $i-1$. This is the local pre-response $\mathcal F_i$, not the history after draw $i$. |
| Update | (SMD), Example 2.7 and (6.13): M pp. 6–8, 20; B pp. 7–8, 21.[91][94] | With Euclidean regularization $X_i=\Pi_D Y_i$, the next **score** subtracts the sample step from $Y_i$. The eager step from $X_i$ in (6.13) is a contrast in the discussion of sharp minima, not the recursion of the convergence theorems. |
| Point versus set | Both p. 9, Definition 3.1, Lemma 3.2 (3.2a,b), Assumption 3, Definition 3.3 (3.3b); (B.1)–(B.7) M p. 25, B pp. 25–26.[91][94] | The coupling bounds hold at **every** base point. They also define the infimum over a set and a zone via existence of a dual representative. This is not yet a recursion for distance to an objective sublevel. Reciprocity is an extra convergence assumption, not needed for the one-step bounds. |
| Entry and global convergence | Proposition 3.4 pp. 9–10, (B.10)–(B.12) pp. 26–27; Theorem 4.1, Lemma 4.3 and (4.4)–(4.5) pp. 10–12 in both copies.[91][94] | Under variational coherence and Assumptions 1–3, recurrence uses strict drift off fixed neighborhoods of the minimizer set and compactness. The quasi-Fejér estimate for a fixed minimizer with square-summable errors yields convergence. Infinitely many visits at each fixed radius would not give a visit in each prescribed late window at a shrinking radius. |
| Local containment | Both pp. 12–15, Definition 5.1, Theorem 5.2 (5.2), (5.5), (5.8), (5.10)–(5.12), Appendix A pp. 24–25.[91][94] | A locally coherent set consists of local minimizers; a positive objective sublevel generally does not. Start near the set, tune the step budget to confidence. The proof treats a point and controls the signed noise and nonnegative quadratic error separately by Doob's inequalities. |
| Strongest restart comparison | Theorem 5.3, pp. 15–16: M after (5.15) [91] versus B (5.15)–(5.16) [94]. | Under weak coherence, M argues from recurrence and small late tails. B explicitly displays a bound for **all** $n\ge n_1\ge n_0$ with high probability, then selects $n_1$ near a limit minimizer. Its target remains a minimizer coupling. Allowing even that simultaneous bound does not make a sublevel projection a fixed minimizer. |

## What transfers

**Finite excursion lemma (written proof, level 2).** Take any positive finite nondecreasing profile $L_i$ with $L_i/i$ eventually nonincreasing to zero and $\sum_i1/(iL_i)<\infty$. Fix $B_i=(L_i/i)^{1/4}$ and $a_i=1/(iB_i)$ before the instance. In any finite-dimensional Euclidean space let $D$ be nonempty closed convex and $f$ globally convex and $K$-Lipschitz ($0<K<\infty$), with minimum $f_*$ attained on $D$. Start at fixed $x_1\in D$ and run
$$
x_{i+1}=\Pi_D(x_i-a_iG_i),\qquad g_i=\mathbb E_iG_i\in\partial f(x_i),\qquad \mathbb E_i\|G_i\|^2\le M<\infty.
$$
Here $x_i$ is $\mathcal F_i$-measurable, $G_i$ is $\mathcal F_{i+1}$-measurable, $\mathbb E_i$ conditions on $\mathcal F_i$ and the support is global. For each rational $\epsilon>0$ and dyadic $N$, set $T=4N$, $b=\epsilon B_N$, $h=b/K$, $C=\{x\in D:f(x)-f_*\le b\}$. Let $\tau$ be the first visit to $C$ at $N\le i<2N$, infinite on a miss. Then
$$
\Pr\{\exists j:\tau\le j\le T,\ \mathrm{dist}(x_j,C)\ge h\}
\le \frac{M}{h^2}\sum_{i=N}^{T-1}a_i^2. \tag{E}
$$
This is the [local exit bound (3)](stopped-sublevel.md#3-the-cost-of-leaving), **not** a probability conditional on entry. The steps need only be finite deterministic and positive for this finite calculation. No tuning to $M,K$ or confidence is needed.

### 1. The first extra inference is geometric

Even in Euclidean geometry one cannot identify the two recursions. For instance start at score and point zero on $[0,1]$, take independent fair signs as slopes of linear samples (mean loss zero), and first steps $1,1/2$ (take $L_i=i$ through 2 and $\sqrt{2i}$ thereafter). On signs $+1,-1$ the lazy score ends at $-1/2$, so its point is zero, while eager projection gives $1/2$. This checks the update distinction, not a failure of convergence.

Instead **reset the input score in a deterministic inequality**, not in the source theorem. Put $z_i=\Pi_C x_i$ and $U_i=\mathrm{dist}(x_i,C)^2/2$. Apply (3.2a,b) [91][94] at $p=z_i$, $y=x_i$, $y'=x_i-a_iG_i$ with quadratic regularizer $\|\cdot\|^2/2$ (their strong convexity constant is one). For an unbounded $D$ one may intersect it with any closed ball about zero containing $x_i,z_i,x_{i+1}$ **for this pointwise calculation**: both projections of $y,y'$ onto $D$ remain feasible minimizers. No random constraint is imposed on the process. By (3.1), $F(z_i,y)=U_i$ since $Q(y)=x_i$. Thus
$$
 U_{i+1}\le\tfrac12\|x_{i+1}-z_i\|^2\le F(z_i,y')
 \le U_i-a_i\langle G_i,x_i-z_i\rangle+\tfrac12 a_i^2\|G_i\|^2.
$$
The next comparison is with the **same set**, not the same point or carried dual score. Since $z_i=x_i$ inside $C$ and $f(z_i)<f(x_i)$ outside, $\langle g_i,x_i-z_i\rangle\ge0$. Consequently
$$
 U_{i+1}-U_i\le a_i\xi_i+q_i,\qquad
 \xi_i=\langle g_i-G_i,x_i-z_i\rangle,\quad q_i=\tfrac12 a_i^2\|G_i\|^2. \tag{D}
$$
This is the error decomposition of (4.4) with the drift sign **reproved**. Fixing the point of entry forever would not justify the sign when a later value is lower. For example, for $f(x)=x$ on $[0,1]$ the pairing with an earlier larger point is negative.

### 2. One maximum instead of two

Use the finite-horizon form of Doob's inequality in (5.8), Theorem A.3 (A.2) [91][94], but change the process. Put $J_i=1_{\{\tau\le i\}}$ and
$$
 W_j=\sum_{i=N}^{j-1}J_i(a_i\xi_i+q_i),\qquad N\le j\le T.
$$
The set $C$ is deterministic, closed, convex and contains a minimizer $x_*$. Projection is continuous and nonexpansive; $\|x_i-z_i\|\le\|x_i-x_*\|\in L^2$ by finite induction using $\|x_{i+1}-x_*\|\le\|x_i-x_*\|+a_i\|G_i\|$ (see [projection details](stopped-sublevel.md#1-finite-total-weighted-gap)). Thus the products are integrable by Cauchy–Schwarz and $q_i$ needs only the raw second moment. Both $z_i$ and $J_i$ are known before the response, so $\mathbb E_i[J_i\xi_i]=0$. The $\mathcal F_j$-adapted $W_j$ is a submartingale with $\mathbb E W_T\le (M/2)\sum_{i=N}^{T-1}a_i^2$.

Crucially $W_j$ is **nonnegative on every prefix**. It is zero before entry or on a miss; afterwards (D) telescopes from $U_\tau=0$ to give $W_j\ge U_j$. Thus no diameter estimate or even exit indicator is needed here. On the event in (E), $\max_{N\le j\le T}W_j\ge h^2/2$. For clarity, partition this maximum event by its first hit $j$. Each part $A_j$ belongs to $\mathcal F_j$, so
$$
 (h^2/2)\sum_j\Pr(A_j)\le\sum_j\mathbb E[1_{A_j}W_j]
 \le\sum_j\mathbb E[1_{A_j}W_T]\le\mathbb E W_T.
$$
This proves precisely the finite maximal inequality used and gives (E). The sum includes update $j-1$ into a hit at $j$, even at $T$, whatever its size. An entry at $2N-1$ activates that same index; entry at $N$ needs no preceding observation. No conditioning on future visits, confinement, or the identity of a limit point occurs.

### 3. Reverse check against the split estimate

**Trace backwards from the threshold.** An exit costs $h^2/2$ in this normalization. Apply the separate finite maxima in (5.5) and (5.8) [91][94] with threshold $h^2/4$ each. For a fixed bound $d$ on comparator distance the signed-error estimate would cost $16 d^2 M\sum a_i^2/h^4$, versus $2 M\sum a_i^2/h^2$ for the quadratic term (sums over the updates in (E)). Use an actual distance bound, e.g. diameter, not the radius about zero in (5.4); compare (B.14)–(B.15) in M p. 27. Also count the updated score in (5.12) as the next index, as in (3.6) and (4.4), irrespective of the printed $F_n$ label. Only the finite maxima are imported, not a tail inequality with an unspecified endpoint.

Even granting a positive constant diameter, the first budget need not work: $L_i=i^{1/4}$ is admissible, $B_i=i^{-3/16}$, $a_i=i^{-13/16}$, and the block square sum is of order $N^{-5/8}$. Dividing by $h^4$ gives order $N^{1/8}$ rather than the summable dyadic $N^{-1/4}$ after division by $h^2$. This defeats this substitution, **not** the probability claim. B (5.15)–(5.16) [94] allows late indices in the display, but it still uses a fixed minimizer in the error process and the small-tail budget of (5.10). A simultaneous event for starts at a fixed comparator is not a bound for changing comparators.

**Independent route.** Expand the old-comparator square directly using nonexpansiveness of $\Pi_D$ to recover (D), without duality. Let $\sigma$ be the first exit in (E), infinite if absent, and now multiply the two errors separately by $I_i=1_{\{\tau\le i<\sigma\}}$. This is predictable for response $i$ since both tests use points through $i$. On $I_i=1$, comparator distance is below $h$ and
$$
 \mathbb E_i[(I_i\xi_i)^2]\le h^2\mathbb E_i\|G_i-g_i\|^2\le h^2 M
$$
by conditional centering in Euclidean space. Up to the first exit the two sums still dominate $U_\sigma$ on exit. The signed partial sum is a martingale with final second moment at most $h^2 M\sum a_i^2$ by orthogonality; apply the preceding first-hit inequality to its square and to the nonnegative accumulated quadratic error. The union bound costs $(16+2)M\sum a_i^2/h^2$. This checks the scale using the source's split strategy with a **predictable** localization, not a cap on $G_i$. For the exact constant in (E), conditioning (D) and summing the $I_i$-weighted increments gives the [stopped telescope](stopped-sublevel.md#3-the-cost-of-leaving): it ends at $U_\sigma$ on exit, at nonnegative $U_T$ on a visit without exit, and zero otherwise.

## Credit decision

- **Explicit precedent:** arbitrary-point and setwise couplings, maximal error control and late-start containment around minimizers [91][94]. Doob's inequality itself is classical. Do not claim that looking after entry, rather than only at the endpoint, is new.
- **Short deduction, not literal theorem coverage:** reset the score, project onto the block's fixed objective sublevel and re-establish the drift sign. Activate errors on entry and keep their sum nonnegative, or localize before crossing. These steps give (E) without an IID or compactness assumption. The manuscript's stopped square remains shorter.
- **Separate dependencies:** [local steps 1–2 and 4](stopped-sublevel.md#proof-on-the-full-class) supply entry by weighted gap, the charge $a_i^2/B_N^2\le1/(iL_i)$ on late blocks with overlap at most two, and the Lipschitz transfer on $2N\le j\le4N$. It is that coverage and a countable intersection over rational tolerances **per instance** that yield the actual all-index little-o statement. These are not conclusions of the cited maxima. Retain the [earlier input credits](../paper/last-iterate-sgd/attribution.md); priority beyond this comparison remains open.

## Sources

[91] https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf
[94] https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf
