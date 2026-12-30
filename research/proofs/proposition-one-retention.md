# Last gap by the distance comparison used in Proposition 1

[Decision and pins](../experiments/square-proposition-one-retention-audit.md#review-last-iterate-sgd) · [numbered proof](../paper/last-iterate-sgd/manuscript.md#3-finite-mass-from-entry-to-the-last-iterate) · written 2. This is a deduction from proof ingredients, **not** a quotation of a rate, a theorem-level implication by matching hypotheses, or a claim that the stopped proof appeared there.

## What transfers

Hilal Asi and John C. Duchi, *Stochastic (Approximate) Proximal Point Methods: Convergence, Optimality, and Adaptivity*, [arXiv:1810.05633v2](https://arxiv.org/pdf/1810.05633v2), 3 July 2019. Read this edition only.

- Pp. 1–3: expectation of convex losses, iid sample before update (4), convex subdifferentiable lower model exact at the query (C.i–ii); A1 gives attainment and a second-moment bound for selections at optima, A2 a nondecreasing distance-dependent bound for selections elsewhere. Linear model (6), p. 5. The sample field on p. 8 through draw $k-1$ plays the role of our pre-response field at $k$.
- P. 10 §3.2 assumes positive nonsummable, square-summable steps. Proposition 1 gives weighted gap summability and unscaled convergence on bounded-distance paths. Corollary 3.3 uses Jensen and Kronecker for **averages**. With weights $1/a_k$ its example would normalize the average by $k a_k$, not the actual last gap.
- P. 9 Lemma 3.3 compares the realized model update to **every** feasible point. Use this before the relaxation to sample losses in Lemma 3.4 (pp. 10–11). P. 11 (11) is for optimizers; just below it the authors project the current point onto the optimizer set and invoke the general Robbins–Siegmund lemma (their Lemma 3.1, p. 8, attributed to [49]) again. The compact annulus and net on pp. 11–12 yield no shrinking-distance modulus. We use the general lemma they invoke, not such a modulus.

Fix any positive finite nondecreasing $L$ with $L_k/k$ eventually nonincreasing to zero and $\sum1/(kL_k)<\infty$. Set $B_k=(L_k/k)^{1/4}$ and $a_k=1/(kB_k)$ before the instance and draws. Take any globally convex 1-Lipschitz objective on the plane, $D=[0,1]^2$, $x_1=(1,0)$, $x_{k+1}=\Pi_D(x_k-a_kG_k)$, conditional mean a subgradient and conditional raw second moment at most two given the pre-response history including query and step. Write $\Delta_k=f(x_k)-\min_D f$. We prove $\Delta_k=o(B_k)$ almost surely **for this instance**. No common sample losses or iid representation need exist.

**U1.** The affine model has exactly this update by completing the square. In Lemma 3.3, put $d=x_{k+1}-x_k$; the terms $-2a_k\langle G_k,d\rangle-\|d\|^2$ are at most $a_k^2\|G_k\|^2$. The remaining model difference is linear in $x_k-z$. Thus for any pre-response measurable $z\in D$ insert it pathwise, then condition and use the support inequality:
$$
 E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(f(x_k)-f(z))+2a_k^2.
$$
There is no exchange of quantifiers over null sets, or use of a sampled value at $z$. This is also immediate by nonexpansiveness. Compactness gives bounded distances and attainment. Eventually $a_k\ge1/k$ and $a_k^2=k^{-3/2}/\sqrt{L_k}$ is summable. For a fixed minimizer, integration, telescoping and monotone convergence give $2\sum a_k E\Delta_k\le2+2\sum a_k^2$. In particular the random weighted sum is finite a.s.; the expectation bound does not follow from that last assertion alone.

**U2–3.** For positive rational $q$ and late dyadic $m$, write $b=qB_m$, $S_m=\{z\in D:f(z)\le f_*+b\}$, $V^m_k=d(x_k,S_m)^2$. Missing even $[m,2m)$ costs at least $q/2$ of the vanishing weighted tail. Entry therefore holds eventually with either endpoint convention. The nearest point in this compact convex sublevel is continuous in the query, equals it inside and has lower objective outside. Testing the next distance at that old projection gives $E_k V^m_{k+1}\le V^m_k+2a_k^2$. This is the projection operation below (11), using the all-point comparison above, **not** (11) with a nonoptimal point relabeled optimal.

## The literal crossing and a direct substitute

**U4 test.** Take first entry $\tau$ in $[m,2m]$ and first subsequent $V^m_\sigma\ge b^2$ through $4m$, with missing times infinite. Multiply the last increment bound by the pre-draw indicator $1_{\tau\le k<\sigma}$ and sum from $m$ through $4m-1$. With entry the increments start at zero and end at the crossing square or the nonnegative terminal square; without entry they vanish. Hence
$$
 b^2\Pr(\tau\le2m,\sigma\le4m)\le 2\sum_{k=m}^{4m-1}a_k^2.
$$
This adds a stopped telescope. It includes $k=\tau$ for immediate exit and $k=4m-1$ for exit at the endpoint. A test that the next point survives could drop exactly that jump. Each update belongs to at most two such windows; $a_k^2/B_m^2\le1/(kL_k)$. Thus these probabilities sum to at most $4q^{-2}\sum1/(kL_k)$. Borel–Cantelli and entry yield $\Delta_n\le 2qB_m$ eventually on $[2m,4m]$ by Lipschitz continuity.

**No exit lemma is needed for the rate.** Here is an explicit second use of v2 Lemma 3.1 as in Proposition 1, substituting a normalized distance and an adapted additive error. Let $t_m$ minimize $E\Delta_i$ over $m\le i<2m$, breaking ties to the left. These are deterministic proof indices for the fixed law, not steps or restarts. By the block mean,
$$
 E\Delta_{t_m}/B_m\le 2\sum_{i=m}^{2m-1} a_i E\Delta_i.
$$
The left sides sum over dyadic $m$, so $x_{t_m}\in S_m$ eventually a.s. For $t_m\le k<t_{2m}$ take in the lemma
$$
 A_{k+1}=V^m_{k+1}/B_m^2,\qquad C_k=2a_k^2/B_m^2+1_{k=t_m}V^m_k/B_m^2,
$$
with initial $A=0$ and multiplicative error and debit zero. $E_k A_{k+1}\le A_k+C_k$: at a switch we pay the **entire new** square at $k$, never charge it one step too early. Each variable is nonnegative, adapted and integrable at its index. The switch terms eventually vanish a.s.; no summability of their expectations is needed. The other terms sum by the same mass comparison. Thus $A_k$ has a finite a.s. limit. The old square at each sufficiently late switch is also zero since $S_m\subseteq S_{m/2}$. The limit is zero.

**U5.** Every output $n=k+1$ falls under the estimate with $m\le n\le t_{2m}<4m$. Since $1\le B_m/B_n\le(n/m)^{1/4}\le\sqrt2$, Lipschitz continuity gives $\Delta_n/B_n\le\sqrt2(q+\sqrt{A_n})$. Intersect over positive rational $q$ for this instance. This proves the same conclusion as the stopped route without a maximal inequality.

## Reverse check without selected anchors

Work backwards from a required output $2m\le n<4m$. We need small normalized distance to $S_m$ there. Instead of selecting an index, in Lemma 3.1 use the sum over late dyadic $m\le k\le4m$ of
$$
 w_m(k)\min(1,V^m_k/B_m^2),\qquad w_m(k)=\min(1,(k-m)/m).
$$
A new block starts with zero weight and dropping an old one costs nothing. The minimum is concave nondecreasing, so U3 gives additive error at most $4/(kL_k)$ for the two updating blocks. Increasing the weight on the **current** capped square costs at most $1_{\Delta_k>qB_m}/m\le 2a_k\Delta_k/q$ in the unique ramp $m\le k<2m$. Thus U1 supplies a.s. summable adapted errors. The sum converges and is zero at arbitrarily late U2 entries: the finest current sublevel contains the iterate and all coarser ones contain it too. It tends to zero, so the full-weight capped term tends to zero, hence so does its uncapped argument. This confirms retention even without the expectation-based choice. At $4m$ the old term may coexist with two others, but its last update was already charged. All steps use the pointwise model inequality, not off-query sample information.

**Proposed insertion after I4, not applied to the frozen artifacts.** “Sufficiency can also be deduced from the linear comparison and Robbins–Siegmund argument used by Asi and Duchi (2019, arXiv:1810.05633v2, Proposition 1, Lemmas 3.1, 3.3–3.4). We condition before the sample-loss relaxation and apply the convergence lemma to normalized distances to sublevels. Their Corollary 3.3 is for averages. We give a stopped proof for actual iterates.” Include the substitution above with this wording. Neither choice of normalized process nor the first-exit display is attributed to their text. No converse, novelty or independence claim follows from this comparison.
