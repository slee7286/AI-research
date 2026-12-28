# How much of finite-mass sufficiency predates OPW?

28 December 2026 · [Registered comparison](../experiments/pre-opw-envelope-credit-chain.md) · [editions, searches and exclusions](../experiments/pre-opw-envelope-credit-chain-sources.json) · [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion)

**Decision: short implication, not a separate upper-bound contribution.** No inspected statement gives this full conclusion verbatim. But the conditional projection calculation of Davis and Drusvyatskiy (DD) and the parameter comparison of Boţ and Böhm (BB) already fit together. The remaining choice of weights and passage to all times take elementary estimates. Even the separate parameter lemma can be avoided. This fails the registered distinction, **not** the mathematical assertion. Written proof (2); no priority, referee or Lean certification.

## 1. What has to match

For each positive finite nondecreasing sequence $L$ with $L_k/k$ eventually nonincreasing to zero and $\sum_{k\ge1}1/(kL_k)<\infty$, put $B_k=(L_k/k)^{1/4}$. Fix the infinite schedule $a_k=1/(kB_k)$ **before** the instance. On $D=[0,1]^2$ start at $(1,0)$. For any convex globally 1-Lipschitz $f$ on the plane write $f_*=\min_D f$, $\Delta_k=f(x_k)-f_*$. With $x_k,a_k$ known at $\mathcal F_k$, $G_k$ measurable at $\mathcal F_{k+1}$, require

$$
 x_{k+1}=\Pi_D(x_k-a_kG_k),\qquad s_k=\mathbb E_k G_k\in\partial f(x_k),\qquad \mathbb E_k\|G_k\|^2\le2.
$$

The norm is Euclidean, the subgradient global, the second moment raw. The claim is $\Delta_k/B_k\to0$ almost surely at **all** indices, separately on each instance. No horizon, smoothness, stationary distribution or common event across instances. Write $g=f-f_*+\iota_D$ with the extended-real indicator, and

$$
 Y_\nu(x)=\min_{z\in D}\{f(z)-f_*+\|x-z\|^2/(2\nu)\},\quad z_\nu(x)=\arg\min_{z\in D}\{\cdots\},\quad v_\nu(x)=(x-z_\nu(x))/\nu.
$$

For $\nu>0$ compactness and strict convexity give a unique minimizer. Along any convergent sequence of inputs, every subsequential limit of minimizers minimizes the limiting problem, hence the map is continuous. At a feasible $x$, $0\le Y_\nu(x)\le f(x)-f_*\le\sqrt2$. Proximal points below are measurable **comparators**, never new iterates.

## 2. Primary dependencies

PDF pages, then nonempty layout rows as in the receipt. Ou, Paudice and Wang (OPW) v1, 18 Nov 2026, p. 14 and pp. 19–20, Lemmas B.5–B.7: the proof of (B.9) keeps the smaller-parameter residual before relaxing it; p. 20 rows 8–10 identify DD for (B.10) and BB and Böhm–Wright (BW) for the decreasing-parameter extension (B.11).[1] This locates the sources, **not** a premise in §§3–5. The [earlier OPW comparison](upper-attribution.md) remains credited.

| Primary proof | What transfers | What does not |
|---|---|---|
| DD v3, 26 Aug 2018, Lemma 2.2 p. 11 rows 27–29; A1–A3 and Algorithm 3.1 p. 12 rows 18–44; Theorem 3.1 p. 13 rows 2–23.[8] | Set the regularizer to the indicator of $D$. Its prox is exactly projection. Take $t=k-1$, $x_t^{\rm DD}=x_k$, $\alpha_t=a_k$, $\bar\rho=1/\mu$. The Moreau gradient is $v_\mu$. | DD sample IID with a mean condition on an open set and raw second moment bounded by their $L^2$ on the domain. Their (3.3) averages over history; (3.4) controls expected stationarity at a sampled index. Neither is an all-index gap theorem. |
| DD proof, p. 13 rows 31–67 (3.6)–(3.8) and p. 14 rows 2–9 **before taking total expectation**.[8] | Conditional drift at fixed smoothing is bounded by $-\alpha_t(\bar\rho-\rho)\|v_\mu\|^2/\bar\rho+\alpha_t^2\bar\rho L^2/2$. Replay the convex calculation ($\rho=0$, moment bound 2), one deterministic $\mu$ at a time. | Do not transfer IID to our process. Only the two conditional identities are needed, as checked below. For the distance sum do not silently shift DD's next-point gap in the proof of (4.17), p. 23 rows 2–8. |
| BB v1, 16 May 2019, Lemma 2.1 p. 3, Lemmas 2.6–2.7 p. 5 rows 21–56; journal, 22 Oct 2020, p. 3 and p. 5 rows 23–58, **Lemmas 2.5–2.6, (5)**.[9][12] | Proper lsc convex $g$, $\mu_1=\mu$, $\mu_2=\lambda$, same old $x$. Cost $(\lambda-\mu)\|v_\mu(x)\|^2/2$ uses the **smaller** parameter when $\mu\le\lambda$. This is the comparison also used on p. 10. | No global Lipschitz property of the extended indicator sum; do not use journal (6). Journal Lemma 2.6 credits its reference 28, Lemma 10(b) (bibliography p. 29). That second hop is a lead, not checked priority. |
| BB v1, Algorithm 4.1 p. 15 rows 11–42, Corollary 4.1 pp. 22–23, after (29).[9] | Only the deterministic envelope inequality is needed. | The estimator targets a **smoothed** gradient at the extrapolated point, with bounded conditional variance. The prox/extrapolation update, rate in expectation and unscaled almost-sure convergence do not supply our claim. |
| BW v3, 31 May 2021, Lemma 3.1 p. 7; Algorithm 1, Theorem 4.1 and Lemma 4.1 p. 11 rows 1–39; proof p. 12 rows 1–18 and lines after (26).[10] | Their first comparison at $\mu_2=\mu\le\mu_1=\lambda<1/\rho$ costs $(\lambda-\mu)\lambda\|v_\lambda(x)\|^2/(2\mu)$, testing the old minimizer. Convexity allows a positive weak convexity constant, e.g. 1 on the eventual tail $\lambda<1$. | **Larger** parameter residual, different coefficient. Deterministic steps on smoothed functions and best-index stationarity do not transfer. We check the comparator algebra on the constrained problem directly, not via their Lipschitz relaxation. |

To read BW even with a finite-valued objective convention, use $f(u)-f_*+\operatorname{dist}(u,D)$. For feasible $x$, projection of any candidate $u$ cannot increase this objective by 1-Lipschitzness or its quadratic penalty by nonexpansiveness. Hence both envelopes and minimizers agree at these inputs. This observation concerns only the comparison function, not the stochastic update.

## 3. Combining the earlier estimates

Let $x=x_k$, $x^+=x_{k+1}$, $a=a_k$. For every $\mathcal F_k$-measurable feasible $z$, nonexpansiveness against $z$, expansion, the supporting inequality at $x$ and the raw moment give

$$
 \mathbb E_k\|x^+-z\|^2\le \|x-z\|^2-2a(f(x)-f(z))+2a^2. \tag{A}
$$

This is the projected square in DD with the comparator left free. A fixed minimizer gives $2\sum_k a_k\mathbb E\Delta_k\le \|x_1-z_*\|^2+2\sum_k a_k^2<\infty$, since $a_k^2=k^{-3/2}/\sqrt{L_k}$. No weighting of a shifted or averaged gap.

At $z=z_\mu(x)$, testing $z+t(y-z)$ in the minimum, using convexity, dividing by $t$ and letting $t\downarrow0$ gives $f(y)\ge f(z)+\langle v_\mu,y-z\rangle$ on $D$. Thus $f(x)-f(z)\ge\mu\|v_\mu\|^2$. Use (A) at this $z$ to bound the envelope at $x^+$ by the same competitor. For the parameter change minimize the supporting plane plus the $\lambda$-penalty even over the whole plane. Respectively these are the DD and BB estimates:

$$
 \mathbb E_kY_\mu(x^+)\le Y_\mu(x)-a\|v_\mu(x)\|^2+a^2/\mu,\qquad
 Y_\mu(x)\le Y_\lambda(x)+(\lambda-\mu)\|v_\mu(x)\|^2/2. \tag{B}
$$

Both residuals use $x_k$, not $x_{k+1}$. The first assembly choice not supplied as a rate by those papers is to put $\lambda=B_k$, $\mu=B_{k+1}$ in (B) **before** relaxing either norm, and weight the new envelope by $1/\mu$. It requires no premise about successive oracle draws. Put $r_k=1/B_k$. On the nonincreasing tail, $1\le q=\lambda/\mu=r_{k+1}/r_k\le(1+1/k)^{1/4}\le1+1/(4k)$ by nondecreasing $L$ and concavity. Thus $\lambda-\mu\le\lambda/(4k)\le a$ once $B_k^2\le4$. The signed coefficient in (B) is nonpositive even on plateaus. Finite initial irregularities cause no summability problem.

## 4. Backward check and shorter derivation

**From last gap to envelope.** For $Z_k=r_kY_{B_k}(x_k)$, the feasible prox has gap at most $Y_{B_k}$ and distance to $x_k$ at most $\sqrt{2B_kY_{B_k}}$. Hence

$$
 0\le Z_k\le \Delta_k/B_k\le Z_k+\sqrt{2Z_k}. \tag{C}
$$

Thus one normalized envelope suffices. The coarser additive bias $B_k/2$ alone would not vanish after division; the previous [countable-scale argument](moving-envelope-audit.md) is valid but unnecessary.

**From all times to a conditional bound.** Since $\sum_k\mathbb E Z_k/k\le\sum_k a_k\mathbb E\Delta_k<\infty$, harmonic divergence gives a deterministic subsequence with $\mathbb E Z_n\to0$. The sum alone is not enough (unit spikes at powers of two). It is enough also to have $\mathbb E_k Z_{k+1}\le Z_k+C_k$ eventually with $C_k\ge0$ adapted and $\sum\mathbb E C_k<\infty$. Indeed, from deterministic $n$ on this tail let $\tau$ be the first $j\ge n$ with $Z_j\ge\varepsilon$, or infinity. For finite $N\ge n$, sum the increments multiplied by $1_{\{\tau>k\}}$, known at $k$. Nonnegativity and integrability give

$$
 \varepsilon\,\mathbb P(\tau\le N)\le\mathbb E Z_{\tau\wedge N}\le\mathbb E Z_n+\sum_{k=n}^{N-1}\mathbb E C_k.
$$

Send $N$ to infinity and then $n$ along the subsequence. Infinitely many hits have probability zero. Intersect for $\varepsilon=1/j$, positive integers $j$. This proves all-index convergence, with no appeal to a previously unverified convergence theorem and no pathwise bound on individual increments.

**From conditional bound back to (A).** It suffices to pay $a^2/\mu$ in unnormalized drift: multiplying by $1/\mu$ gives

$$
 C_k=(r_{k+1}-r_k)Y_\lambda(x)+a^2/\mu^2
 \le a_k\Delta_k/4+\sqrt2/(kL_k),
$$

because $a^2/\mu^2=q^2/(k L_k)$ and $q^4\le1+1/k$. Both terms have summable expectations. Equation (B) pays exactly this allowance. Independently, use just the **old** comparator $w=z_\lambda(x)$ in (A) and test it at the **new** parameter for $x^+$. Since comparison with $x$ gives $f(x)-f(w)\ge\|x-w\|^2/(2\lambda)$, subtraction yields

$$
 \mathbb E_k Y_\mu(x^+)-Y_\lambda(x)
 \le \frac{\lambda-\mu-a}{2\lambda\mu}\|x-w\|^2+a^2/\mu\le a^2/\mu. \tag{D}
$$

This is the old-prox comparison behind BW inserted into the DD square **before** estimating the gap. It needs neither a mixed-residual cancellation nor a new transfer lemma. All inputs to (A) remain pre-response measurable. The same process supplies the distance sum, stopping estimate and (C). This is a second calculation by the integrator, not a separate review.

## 5. Attribution boundary

The earlier signed inequalities are explicit. The schedule, normalization, elementary stopped sum and gap transfer are a short deduction, not stated by the cited theorems. OPW remains the close direct context. Use (D) in the manuscript, retain (B) here, and remove any separate technical novelty claim for sufficiency. The candidate contribution is the **two-sided characterization** under the exact quantifiers, not proof that the synthesis is original or deep enough. This test neither regraded necessity nor treated predictable steps or IID losses. Reopen for a defective substitution, an earlier explicit statement, or a changed edition affecting these comparisons.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[8] https://arxiv.org/pdf/1803.06523v3
[9] https://arxiv.org/pdf/1905.06553v1
[10] https://arxiv.org/pdf/2003.07612v3
[12] https://d-nb.info/1224377877/34
