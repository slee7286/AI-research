# A fixed objective for the finite-energy case

The order of choices matters. Choose the deterministic schedule first. Choose all test times next, and **then** build one objective. Nothing changes as the algorithm runs. This avoids having to hit the times of a pre-existing example or changing the example with the horizon.

## 1. Claim and dependencies

Let $a_k\ge 0$ be arbitrary finite real numbers indexed by $k\ge 1$. Set

$$
L_k=\log(e+k),\qquad b_k=(L_k/k)^{1/4},\qquad
S_n=\sum_{1\le k<n}a_k,\qquad E=\sum_{k\ge 1}(a_k/b_k)^2.
$$

**Finite-energy lemma.** If $E<\infty$, there exist a single globally convex, nonsmooth, 1-Lipschitz objective $f:\mathbb R^2\to\mathbb R$ and a fixed deterministic subgradient selection $g$ such that on $D=[0,1]^2$, starting at $x_1=(1,0)$, the iterates

$$
x_{k+1}=\Pi_D(x_k-a_k g(x_k))
$$

satisfy $f(x_n)-\min_D f\ge b_n/2$ for infinitely many $n$. Thus the normalized last gap has limsup at least $1/2$ almost surely. The domain and initialization do not even depend on the schedule. The objective and selection can depend on its entire deterministic sequence. This is not an online construction from a random realized path.

- **Imported:** [CriticalMovement.result](../CriticalMovement/Proof.lean#L139), [statement](../CriticalMovement/Statement.lean). The series uses positive indices, the logarithm and fourth root above, and the strict prefix $S_n$, exactly as here. It gives $b_n S_n$ arbitrarily small beyond every cutoff. The [Hardy comparison](../CriticalMovement/README.md#5-attribution-and-limit-of-the-result) is attribution, not a further hypothesis.
- **Proved here:** simultaneous selection and the single-instance reduction (§§2–4); a separate reverse crossing check (§5); [Lean scope](#6-formal-correspondence) (§6).
- **Open:** the complementary infinite-energy case of the parent conjecture, priority and human manuscript review. None is needed for this lemma.

## 2. Joint selection before constructing the function

Since $b_n>0$ and $b_n\to0$ by $\log(e+n)/n\to0$, the scales are bounded. Each $a_k\le\sqrt E\,b_k$, so $M=\max(1,\sup_{k\ge1}a_k)$ is finite, even if an early step is very large. For any $\varepsilon>0$ and cutoff $N$, first increase the cutoff so that all later $b_n<\varepsilon$. Apply the imported lemma beyond this larger cutoff. The **same** $n>N$ has $b_n<\varepsilon$ and $b_n S_n<\varepsilon$.

Let $r_j=4^{-j}$ for $j\ge 1$, $n_0=0$. Inductively take $N=n_{j-1}$ in the joint selection, with

$$
\varepsilon_j=\min\left\{r_j^2/16,\ r_j^2/(8M),\ b_{\max(1,N)}/8\right\}>0.
$$

Take any witness $n_j$ (for instance the least) and put $m_j=b_{n_j}/r_j$. Then

$$
M m_j\le r_j/8,\qquad m_j S_{n_j}\le r_j/16,\qquad
0<m_{j+1}\le m_j/2.
$$

The first two follow by dividing the corresponding bounds by $r_j$; the last uses the factor eight in the scale versus the factor four in the radius. In particular $m_j\to0$ and $m_1\le 1/32$. No regularity of the steps and no prior lower bound on the density of good times entered.

## 3. A fixed objective and admissible oracle

Set $h(t)=0$ for $t\le0$, $h(t)=m_1$ for $t>2r_1$, and

$$
h(t)=m_j\quad\text{for }r_j/2<t\le2r_j.
$$

These half-open bands tile $(0,2r_1]$: $2r_{j+1}=r_j/2$, and the endpoints tend to zero. The lower band owns each common endpoint. Thus $h$ takes the left slope at jumps, is nondecreasing and Borel, and lies in $[0,1]$. At zero there is no jump because $m_j\to0$.

Define $F(t)=\int_0^t h(u)\,du$, $f(t,s)=F(t)$ and $g(t,s)=(h(t),0)$. For $y>t$, integrate $h(u)\ge h(t)$ from $t$ to $y$; for $y<t$, integrate $h(u)\le h(t)$ from $y$ to $t$ and negate. This gives

$$
F(y)\ge F(t)+h(t)(y-t)
$$

at **every** point, including all kinks. Hence $F$ is the supremum of its supporting lines and is convex. At $t=r_1/2$ the two supporting slopes $m_2<m_1$ are distinct, so the objective is nonsmooth even inside the box. The slope bound gives $|F(y)-F(t)|\le |y-t|$, hence the Euclidean Lipschitz bound in two dimensions. The minimum is zero, attained on $\{0\}\times[0,1]$ in $D$; uniqueness is not required.

With the pre-oracle history $\mathcal F_k$, the response $g(x_k)$ is already measurable, so its conditional mean is this very subgradient and its conditional squared-norm expectation is at most $1\le2$. It can ignore the visible step. Equivalently use a one-point probability space with the same loss each time. The second coordinate stays zero, and orthogonal projection on the box clips the first coordinate to $[0,1]$.

## 4. Forward entry and the gap

Write $x_k=(t_k,0)$. On the $i$th band and for any $k$,

$$
0\le a_k h(t)\le M m_i\le r_i/8\le t/4.
$$

The same estimate holds above the top band using $i=1$, and at zero by definition. The bound is for $t\ge0$, precisely what the dynamics need. By induction from $t_1=1$, clipping is inactive and $3t_k/4\le t_{k+1}\le t_k\le1$; in particular $t_k>0$ at every finite time.

Fix $j$ and abbreviate $(r,m,n)=(r_j,m_j,n_j)$. Initially $1>2r$. If no entry into $[0,2r]$ has occurred by $n$, then $t_n>2r$. Otherwise let $q\le n$ be the first entry. Since $t_{q-1}>2r$, the quarter-step bound yields $t_q>3r/2$. All subsequent slopes are at most $m$, including at $2r$. Therefore

$$
t_n=t_q-\sum_{k=q}^{n-1}a_k h(t_k)
\ge t_q-mS_n>3r/2-r/16=23r/16>r.
$$

The entering step is already accounted for by $t_q$, not charged as a step inside. If $q=n$ the remaining sum is empty. Now

$$
f(x_n)-\min_D f=F(t_n)\ge\int_{r/2}^{r}h(u)\,du=mr/2=b_n/2.
$$

The selected times are strictly increasing and the instance is the same for all of them. This proves the claim, not a finite-horizon family or an expectation bound.

## 5. Independent reverse check and edge cases

Assume instead a first index $p\le n$ with $t_p<r$. Look backwards for the last $i<p$ with $t_i>2r$. If there is none then $t_1\le2r$, impossible. If $i=p-1$, the required drop exceeds $t_i/2$, whereas the step costs at most $t_i/4$. Otherwise $t_{i+1},\ldots,t_{p-1}$ all lie in $[r,2r]$ by the two choices of indices. Every slope there is **exactly** $m$. Reversing the recurrence gives

$$
t_{i+1}=t_p+m\sum_{k=i+1}^{p-1}a_k<r+r/16=17r/16,
\qquad
t_i\le 4t_{i+1}/3<17r/12<2r,
$$

contradicting the defining predecessor. This check does not assume the forward entry estimate. It uses the same verified step cap, not an independent human review.

Zero steps leave the coordinate unchanged and enter no denominator. For an all-zero schedule $E=0,M=1$ and only scale smallness matters. For a finite total sum, $b_nS_n\to0$ directly; a finite nonzero prefix or a sparse sequence needs no change. Even a large step landing exactly on an upper edge encounters the smaller, left slope next. The proof does not use that $a_k$ decreases or that $S_n$ diverges.

## 6. Formal correspondence

[StaircaseBarrier.result](Proof.lean#L191) proves the [frozen scalar statement](Statement.lean) for **any** positive scale with the joint selection property and steps bounded by $M\ge1$. The same $F,h,x$ precede every cutoff. `supports` quantifies over the entire real line. A support at each point with slopes between zero and one yields convexity and the Lipschitz bound, and two distinct supports certify a kink. No uniqueness or invertibility is assumed.

1. `selectBands` uses $j=0$ for the first band and $r(j)=4^{-(j+1)}$. It implements §2 with strict positive times and `Finset.Ico 1 n`.
2. `profile` takes the supremum over all $i$ of $m_i$ if $r_i/2<t$ and zero otherwise. The first active band has the largest active slope, exactly §3. `supportAt` compares interval integrals on open interiors so it also accepts the right slope as a supporting line at a jump.
3. `barrier` proves a third certificate by induction: $t_k+m S_k\ge3r/2$. Above $2r$, the next position alone restores the invariant. Below or at $2r$, the increment $m a_k$ pays the loss. Both clip bounds are checked before replacing the projected update by subtraction. At $n$ this gives $t_n\ge23r/16$. The final proof uses the support of slope $m$ at $r/2$ and $F(r/2)\ge0$, equivalent to the integrated lower bound.

The [freeze](freeze.json) precedes the [audit](audit.json). Both the movement and scalar propositions replay at level 5; the complete two-dimensional finite-energy lemma is **level 2**. The analytic passage to the joint inputs, interpretation of the scalar inequalities, Euclidean embedding and probability statements are written arguments, not part of the frozen scalar claim.

From a clean checkout, use the [movement cache list](../CriticalMovement/README.md#4-lean-certificate-and-correspondence), plus `lake exe cache get Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic`, then `make proofs`. No PDF is required for replay.

## 7. What the closest proof does and does not supply

The arXiv record for Ou, Paudice and Wang, *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, lists v1 (18 November 2026) at the time of the audit.[2]
Their Assumptions 1, 2, 6, (2.1) and Definition 2.1, pp. 3–4, 10, concern a convex objective, a closed convex feasible set with a minimizer, projected last iterates and a conditional mean subgradient with bounded conditional second moment.[1]
Their Theorem 4.1 fixes a compact two-dimensional problem and a step-aware protocol **before** quantifying over all finite predictable policies, excluding almost-sure little-o at $k^{-1/4}L_k^{-p}$ for every $p>0$; their Theorem 4.2 attains a shifted rate with logarithmic power $1/2+\eta$ for $\eta>0$.[1]
Appendix E, (E.3)–(E.6), pp. 35–36, verifies a 1-Lipschitz objective and second moment at most $49/48<2$.[1]

The flat plateaus and their area estimate are inherited ideas: §3.1 p. 7 and Lemma B.10 (B.15)–(B.18), pp. 21–22, set $R_j=\varrho_j/\beta_j$ and give $\phi(\varrho_j)\ge\varrho_j\beta_j/2$ and a clock of at least $R_j$.[1]
Their clock increment bound in Lemma B.9 assumes a Lipschitz profile; our discontinuous $h$ does not meet that hypothesis.[1]
We use the discrete entry bound instead. The corresponding crossing cost is $r_j/m_j=r_j^2/b_{n_j}$; the selection makes $S_{n_j}$ at most one sixteenth of that cost. The height times radius now equals the desired scale by construction.

Two distinctions prevent direct substitution into the cited finite-sum argument:

- Lemma E.3 (E.10), p. 37, uses $\sum_k\sqrt{k}\,a_k^2<\infty$ and proves $S_n=o(n^{1/4})$.[1] The hypothesis here is weaker. For example $a_k=k^{-3/4}L_k^{-1/2}$ gives summands $1/(kL_k^{3/2})$ here and $1/(kL_k)$ there, convergent versus divergent by the integral test. Even the all-time little-o estimate by itself supplies no $L_n^{-1/4}$ gain.
- Equations (E.1), (E.12)–(E.13), pp. 35, 38, use prescribed $T_j=\lceil R_j^4\rceil$ and guarantee $T_j^{1/4}\Delta(X_{T_j})\ge\varrho_j^2/4$.[1] Dividing that lower bound by $L_{T_j}^{1/4}$ gives a vanishing certificate, **not** a claim that the actual ratio vanishes. The movement lemma alone does not select these times.

Thus the displayed prior estimates do not directly certify this result. We pay for the stronger scale by choosing the profile after the deterministic schedule. This is a candidate adaptation, not a claim of priority or a strengthened theorem for their full policy class. See the [bounded search log](../../experiments/adaptive-staircase-gap-certificate-sources.json) for exclusions.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
