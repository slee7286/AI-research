# What transfers from the ICML proximal proof?

29 December 2026 · [Trial](../experiments/proximal-proof-attribution-audit.md) · [Editions and search](../experiments/proximal-proof-attribution-audit-sources.json) · [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion)

**Short deduction from proof lines, not from the published rate.** The paper really does treat projection. The useful line is just before the authors use individual sample losses. Complete a square there, then use the same proximal inequality a second time, now for a **comparator**, not a second algorithmic step. This gives the finite-mass guarantee below without smoothness or stationary sampling. The moving scale and all-time argument are our reconstruction, not statements in the source. Written level 2; no change to necessity, priority or formal status.

## 1. Which result, which iterate?

The PMLR record (ICML 2026, vol. 306, pp. 123254–123278) links the 25-page paper by Vaidyan, Friedlander and Alacaoglu (VFA), *Convergence Rate of the Last Iterate of Stochastic Proximal Algorithms*.[1][3] Use **PDF page numbers**, including the proofs in Appendix A, pp. 12–20. The proceedings asset listing returned the PDF alone.[6] The Nov 19 preprint v2 agrees on Corollary 3.4 (p. 8) and the signs in (A.4)–(A.8) (p. 17); its Assumption 1 is numbered differently.[4][5] The other supplied search hit, Ou, Paudice and Wang (OPW), arXiv:2611.24151v1, Nov 18, is a different paper, not another version or the source of the following calculation.[2]

- VFA (SPGD), pp. 1–2, (2.2), Assumption 2.1 and Notation, p. 3: a fresh IID component from a fixed law, convex differentiable components with common gradient Lipschitz constant $H$ (their $L$), finite gradient second moment at some solution, and a proper lower semicontinuous convex regularizer $g$. They condition on the iterates through time $t$.[3] Here we bound the **raw** conditional moment at the visited point and require only a supporting mean, given a possibly richer history.
- With $g=\delta_D$ (convex indicator), §3.3 (projSGD), p. 6, is Euclidean projection. We can take their closed convex set to be our square and their $x_0$ to be our $x_1$. At $t=k-1$ the form of the update matches, but not the law or schedule. Corollary 3.4, specialized from Theorem 3.1 (p. 5), bounds the **expected** last gap at $x_{T+1}$ by $O(\log(T+1)/\sqrt T)$ with step $1/(3H\sqrt T)$ held constant for that run. Theorem A.1, p. 12, allows a constant divisor factor above two, still horizon-dependent.[3] Even after shifting to index $T+2$ these are not successive guarantees along our one trajectory.
- Lemma A.4, p. 13, invokes Assumption 2.1. Its proof up to (A.6) needs much less. At (A.7) individual sample convexity enters; (A.8) and the next bounds use a population gradient and smoothness. Lemma A.5, p. 14, uses conditional cancellation and Lemma A.2 (A.1), p. 12, in (A.9). Lemma A.6 (A.10)–(A.12), pp. 14–15, uses horizon-dependent comparison weights and gives an expectation, as does (A.28), p. 19.[3] We do not transfer these conclusions. Section 4 and Appendix B concern a different incremental update; the finite Lipschitz components of Assumption 2.2 cannot sum to the indicator of our square.[3]

**Two separating tests.** Take $L_k=\sqrt k$, so $B_k=k^{-1/8}$, $a_k=k^{-7/8}$ and the mass is $\sum k^{-3/2}$. For $f(t,s)=|t-1/2|$ use the sign in the first coordinate, zero at the kink, and zero in the second. This is an admissible deterministic oracle. Projection sends $(1,0)$ to $(0,0)$ at step one, with gap $1/2$. Moving the loss into $g$ and using its constrained prox instead gives $(1/2,0)$, gap zero, by minimizing $|t-1/2|+(t-1)^2/2$. Leaving it in the smooth part cannot work either: the centered second difference at the kink is $2h$ for $h>0$, whereas averaging the two smooth upper tangent bounds gives at most $Hh^2$.

Even at $f=0$, the law $G_1=0$, $G_2=\pm e_1$ equiprobably and all later responses zero is admissible. At the same point the conditional laws differ, impossible for gradients of fresh IID samples of a fixed loss family. Finally, even on **one** probability space, expected smallness is not enough: independent indicators of probability $1/k$ have expectation $o(k^{-1/8})$ but infinitely many ones almost surely (the no-hit product from $m$ to $n$ is $(m-1)/n$). This last test concerns logic, not an SGD counterexample.

## 2. A deduction using just the proximal inequalities

Fix positive finite nondecreasing $L_k$ with $L_k/k$ eventually nonincreasing to zero and $\sum 1/(kL_k)<\infty$. Choose $B_k=(L_k/k)^{1/4}$, $r_k=1/B_k$, $a_k=r_k/k$ before the instance. Fix any convex globally Euclidean 1-Lipschitz $f$ on the plane. Put $F=f-\min_D f$, $D=[0,1]^2$, $x_1=(1,0)$, $\Delta_k=F(x_k)$. At pre-response $\mathcal F_k$, $x=x_k$ and $a=a_k$ are known; $G=G_k$ is $\mathcal F_{k+1}$-measurable with $\mathbb E_k G\in\partial f(x)$ globally and $\mathbb E_k\|G\|^2\le2$ almost surely. Let $x^+=x_{k+1}=\Pi_D(x-aG)$.

**First use: the actual update.** VFA Lemma A.3 (A.4), p. 13, gives $\langle u-y,z-u\rangle\ge\tau(g(u)-g(z))$ for $u=\operatorname{prox}_{\tau g}(y)$.[3] It applies to arbitrary input $y$. Take $y=x-aG$, $g=\delta_D$, $\tau=a$, $u=x^+$. Expand with $d=x^+-x$. This is (A.5)–(A.6), p. 13, equivalently (3.1)–(3.3), p. 5, now pointwise for every vector $G$ and $z\in D$:[3]

$$
 \|x^+-z\|^2-\|x-z\|^2
 \le -\|d\|^2+2a\langle G,z-x^+\rangle
 =2a\langle G,z-x\rangle+a^2\|G\|^2-\|d+aG\|^2.
$$

The equality is the first extra step. Only now drop the last square and condition for $\mathcal F_k$-measurable $z$. The linear factor $z-x$ is known and bounded, and the raw moment controls the quadratic term. The supporting plane yields

$$
 \mathbb E_k\|x^+-z\|^2\le\|x-z\|^2-2a(F(x)-F(z))+2a^2. \tag{S}
$$

With a fixed minimizer, taking expectations and telescoping gives $2\sum a_k\mathbb E\Delta_k\le\|x_1-x_*\|^2+2\sum a_k^2<\infty$, since $a_k^2=k^{-3/2}/\sqrt{L_k}$.

**Second use: the old comparator.** Write $r=r_k$, $r'=r_{k+1}$ and

$$
 Z_k=\min_{z\in D}\{r F(z)+r^2\|x-z\|^2/2\}.
$$

The minimizer $w$ exists by compactness, is unique by strict convexity and varies continuously with $x$ (any subsequential limit must minimize at the limiting input). Thus $w$ is known before $G$. Apply (A.4) with $g=F+\delta_D$, $y=z=x$, $u=w$, $\tau=1/r$ to get $F(x)-F(w)\ge r\|x-w\|^2$.[3] Use **this same** $w$ in (S) and as a competitor at the next scale. Subtract the old value to obtain

$$
 \mathbb E_k Z_{k+1}-Z_k\le
 (r'-r)F(w)+\left(\frac{(r')^2-r^2}{2}-ar(r')^2\right)\|x-w\|^2+a^2(r')^2.
$$

On the regular tail $q=r'/r\ge1$ by monotonicity of $L_k/k$, and $q^4\le1+1/k$ by monotonicity of $L_k$. Thus $r'-r\le a/4$ and $q^2-1\le1/(2k)$ by concavity, including ties. The bracket is at most $r^2(1/4-(r')^2)/k\le0$ eventually since $B_k\to0$. Finally $a^2(r')^2=q^2/(kL_k)$. Hence

$$
 \mathbb E_k Z_{k+1}-Z_k\le C_k:=a_k\Delta_k/4+\sqrt2/(kL_k),\qquad \sum\mathbb E C_k<\infty.
$$

**All times.** We have $0\le Z_k\le r_k\Delta_k\le r_k\sqrt2$, so each variable is integrable and $\sum \mathbb E Z_k/k<\infty$. Choose deterministic $n$ tending to infinity along which $\mathbb E Z_n\to0$ by harmonic divergence. Starting at any such late $n$, let $\tau$ be the first index at or after $n$ with $Z_\tau\ge\varepsilon>0$, infinity if none. Multiply the drift by the known indicator of $\tau>k$, sum and take expectations:

$$
 \varepsilon\,\mathbb P(\tau\le N)\le\mathbb E Z_{\tau\wedge N}
 \le\mathbb E Z_n+\sum_{k=n}^{N-1}\mathbb E C_k.
$$

Let $N\to\infty$, then send $n$ out along the subsequence. Infinitely many hits have probability zero. Intersect for $\varepsilon=1/j$ over positive integers. Since $r F(w)\le Z_k$ and $r\|x-w\|\le\sqrt{2Z_k}$, Lipschitzness gives

$$
 0\le\Delta_k/B_k\le Z_k+\sqrt{2Z_k}\longrightarrow0
$$

almost surely on **each** instance. No event uniform over laws, restart, averaging, or horizon-indexed oracle is used.

## 3. Independent checks and credit

**Reverse calculation by the same integrator.** Without invoking Lemma A.4 or Corollary 3.4, project $y=x-aG$ and use $\langle y-x^+,z-x^+\rangle\le0$ to get $\|x^+-z\|^2\le\|y-z\|^2-\|y-x^+\|^2$. Expansion recovers the entire first display of §2. A tempting earlier conditioning fails: for $f=0$, $G_1=\pm e_1$ symmetrically and zero thereafter with the same test schedule, $\mathbb E_1\langle G_1,x_1-x_2\rangle=1/2$, not zero.

Now work **before** normalization. For $\lambda=1/r$, $\mu=1/r'$ use only the minimality comparison $F(x)-F(w)\ge\|x-w\|^2/(2\lambda)$. In $Y_\lambda=Z_k/r$ the new distance coefficient from (S) minus the old one is $1/(2\mu)-a/(2\lambda\mu)-1/(2\lambda)=(\lambda-\mu-a)/(2\lambda\mu)$. It is nonpositive since $\lambda-\mu\le\lambda/(4k)\le a$ eventually. Multiplying by $r'$ and adding $(r'-r)Y_\lambda$ recovers the same drift bound. The penalty, not a fixed additive error of order $B_k$, is what recovers little-o. This weaker route is already in the [earlier envelope comparison, §§2–4](pre-opw-envelope-chain.md); keep it in the manuscript.

**Credit boundary.** VFA explicitly display a standard pathwise input, not a normalized almost-sure theorem. They flag the prox condition as known on p. 12.[3] Nothing in the deduction requires their smooth variance bound or last-iterate reduction. The [DD/BB/BW comparison](pre-opw-envelope-chain.md) and [OPW audit](upper-attribution.md) retain their separate roles. Cite VFA as a parallel source for the input. Do not claim priority for that inequality, a separate upper-bound innovation or prior publication of the two-sided characterization. Reopen on a changed text or a defect in the substitution, sign, or all-time transfer.

## Sources

[1] https://proceedings.mlr.press/v306/vaidyan26a.html
[2] https://arxiv.org/pdf/2611.24151
[3] https://raw.githubusercontent.com/mlresearch/v306/main/assets/vaidyan26a/vaidyan26a.pdf
[4] https://arxiv.org/abs/2602.05489
[5] https://arxiv.org/pdf/2602.05489
[6] https://api.github.com/repos/mlresearch/v306/contents/assets/vaidyan26a?ref=main
