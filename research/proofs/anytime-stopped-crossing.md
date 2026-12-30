# What survives an anytime stopping proof?

**Decision.** The one-step proof transfers with a new choice of comparator and a maximum starting at entry. The stopping theorem itself does not give the last-iterate guarantee.

**Question.** Can an all-times bound for a reported point also pay for excursions of the actual iterate after an accurate visit? [Trial](../experiments/anytime-stopped-crossing-transfer.md) · [Edition and search log](../experiments/anytime-stopped-crossing-transfer-sources.json) · [Square control](../paper/last-iterate-sgd/square-proof.md#sufficiency).

## 1. Put the statements on one clock

**Target.** For each deterministic positive finite nondecreasing profile $L_k$ with $L_k/k$ eventually nonincreasing to zero and $\sum_k 1/(kL_k)<\infty$, set $B_k=(L_k/k)^{1/4}$ and $a_k=1/(kB_k)$ forever. On $D=[0,1]^2$ start at $x_1=(1,0)$ and use $x_{k+1}=\Pi_D(x_k-a_kG_k)$ with Euclidean projection. For every convex globally 1-Lipschitz $f$ on the plane let $f_*=\min_D f$ and $\Delta_k=f(x_k)-f_*$. Take any protocol fixed before the draws, possibly history dependent: $x_k,a_k$ are known at $\mathcal F_k$, $G_k$ at $\mathcal F_{k+1}$ and, given $\mathcal F_k$,
$$
h_k=\mathbb E_k G_k\in\partial f(x_k),\qquad \mathbb E_k\|G_k\|^2\le 2
$$
almost surely, with global subgradients. Require $\Pr(\lim_k\Delta_k/B_k=0)=1$ **per instance**, with the same steps for every instance of that target. The gap at $k$ precedes response $k$.

**Primary.** Aolaritei and Jordan (AJ), v5, pp. 2–4, (1)–(3): the projected step matches. Their history through response $k-1$ is contained in our pre-response history at $k$; their history through $k$ includes the new response. Assumption 1.1 admits these deterministic steps. Assumption 1.2 writes the mean as a gradient and requires a uniform conditional sub-Gaussian bound (2) for the centered response in every direction.[100]

Use the gradient formulation literally on the differentiable overlap. A conditional raw second moment passes down to the observed history by the tower property; it does not imply (2). Below we redo the drift with the global supporting vector on the **given** history, not by enlarging a conditioning field in a source assertion.

With $S_t=\sum_{k\le t}a_k$, Theorem 2.1 and Corollary 2.2 (pp. 9–10, (5)–(6) and observable variant) cover $\sum_{k\le t}a_k\Delta_k/S_t$ simultaneously for all $t$ with probability at least $1-\alpha$, for each fixed $0<\alpha<2/e$. By convexity this covers the gap at $\bar x_t=\sum_{k\le t}a_kx_k/S_t$. Theorem 3.1 (p. 16, (10)–(12)) bounds the joint probability of finite stopping and an inaccurate **average** by $\alpha$ when the observable bound first falls to the chosen tolerance. The test uses responses through $t$; neither the tolerance nor $\alpha$ has to change these steps.[100]

**Strongest consequence before changing the proof.** Assumption 2.7 (p. 13) adds a raw moment bound, not a replacement for (2). Under (9), Proposition 2.8(ii) (p. 14, proof p. 35) gives $U^{\rm obs}_t(\alpha)=O(1/S_t)$ a.s. for fixed confidence; Proposition 3.2(i) (p. 17) gives a.s. finite stopping.[100]

Indeed $a_k^2=k^{-3/2}/\sqrt{L_k}$ is summable and eventually $a_k\ge1/k$. On the overlap, coverage and this almost sure width imply $\Pr(\sum a_k\Delta_k<\infty)\ge1-\alpha$. The event on the left does not involve $\alpha$; let $\alpha$ decrease to zero. This is a genuine almost sure implication, not a claim that every confidence band covers at once. It gives a way into small sublevels, not a bound on subsequent exits. As scalar information alone the weighted sum even permits unit spikes at powers of two ($a_k\le L_1^{-1/4}k^{-3/4}$); that sequence is not an SGD counterexample.

## 2. Where the proof branches

Write $Z_k=\|x_k-x_*\|^2$ for one fixed constrained minimizer. AJ pp. 20–21, (14)–(20), Lemma 4.1, use
$$
X_k=2a_k\Delta_k+Z_{k+1}-Z_k-a_k^2\|G_k\|^2,
\qquad X_k\le -2a_k\langle x_k-x_*,G_k-h_k\rangle.
$$
This gives (16), nonpositive conditional drift. For (17) they use (2) to bound the conditional exponential moment at $\lambda\ge0$ by $\exp(2\lambda^2\sigma^2a_k^2 Z_k)$.[100]

The algebra (21), (26) survives: $2\sum_{k\le t}a_k\Delta_k=\sum_{k\le t}X_k+Z_1-Z_{t+1}+\sum_{k\le t}a_k^2\|G_k\|^2$. But the mixture in Lemma 4.2 (pp. 22–23, steps (i)–(ii)) needs the exponential step before applying Ville's inequality; its maximum concerns a partial sum. Lemma 4.3 (pp. 25–26, (24)–(26)) then drops the terminal squared distance to bound cumulative loss.[100]

**Secondary check.** Ou, Paudice and Wang (OPW), v1, pp. 3–4, 10, Assumptions 1, 2, 6 and (2.1) allow exactly this clock, subgradient condition and raw moment bound with $\sigma^2=2$. The square has a minimizer by compactness and continuity; our positive bounded deterministic steps meet Definition 2.1. Theorem 4.2 is a last-iterate result, but for each $\eta>0$ it supplies a schedule for a specific shifted log power $1/2+\eta$ times $(k+t_0)^{-1/4}$. The proof on p. 11 fixes corresponding steps, not arbitrary prescribed $1/(kB_k)$.[1]

OPW (4.1)–(4.3), pp. 11–12, give the fixed-minimizer descent and weighted summability argument before using an envelope.[1] The same argument works with our steps by square summability. Thus even combining this part with AJ's weighted conclusion does not by itself bound the maximum distance from a shrinking sublevel after entry. The relevant substitution is at the one-step inequality, not the reported output.

## 3. Two stress tests and a repair

For both tests take $L_k=(1+\log k)^2$. This is nondecreasing, $L_k/k$ decreases to zero past $e$, and the integral test gives finite mass. In particular $a_1=1$ and $a_k\to0$.

**An accurate certificate followed by a departure.** Use $f(u,v)=u$ and response $(1,0)$ except during a fixed interval $m\le k<\ell$. Choose $m$ arbitrarily late with all subsequent $a_k<1/12$, and $\ell$ least with $\sum_{k=m}^{\ell-1}a_k\ge1/4$. This sum is below $1/3$. During the interval draw the first coordinate independently as $-1$ with probability $1/5$ and $3/2$ otherwise; the second stays zero. The mean is the gradient, the raw moment is two, and the bounded noise satisfies AJ's tail condition.

Before the interval $x_m=0$. On the positive-probability all-negative stretch the pre-response gap at $\ell$ is at least $1/4$. Yet **on every path** the entire weighted sum is at most
$$
1+(1/3)^2+(1/3)(1/3+1/12)=5/4.
$$
Indeed the gap never exceeds $1/3$ during the excursion, and deterministic descent afterwards spends at most another $1/3+1/12$ of steps before projection to zero, counting the final step. The observable bound in AJ Corollary 2.2 is at least $(\operatorname{diam}(D)^2+a_1^2\|G_1\|^2)/(2S_t)=3/(2S_t)$.[100]

Thus the entire run satisfies the weighted certificate. For fixed confidence its numerator stays bounded uniformly in $m$ by bounded responses and square summability. The rule for any fixed small tolerance can already have stopped before $m$, and the certificate can still be tiny at $\ell$. This tests a possible pathwise inference from the certificate, not the probability of infinitely many departures in one instance. The displayed all-negative event has probability $5^{-(\ell-m)}\le 5^{-1/(4a_m)}$ since $a_k$ is nonincreasing.

**Even the projected residual can violate (17).** Take $f(u,v)=v$, $x_*=(0,0)$, and $G_1=(\pm1/2,1)$ with a fair sign. For $k\ge2$, use independent $G_k=(J_k,1)$ with $J_k=\pm c/a_k$ each with probability $a_k^2/2$, zero otherwise, $c=1/4$. This fixed protocol has the required mean and raw moments $5/4$ then $1+c^2$. The gap stays zero. For each late $k$ there is positive probability that $x_k=(1/2,0)$ (positive first sign, no intervening jumps).

There a negative jump sends $x_{k+1}$ to $(3/4,0)$ and $X_k=1/4-a_k^2\ge1/8$. Set $\lambda_k=32\log(1/a_k)$. The conditional exponential moment is at least $a_k^2 e^{\lambda_k/8}/2=1/(2a_k^2)$, while $\exp(2\lambda_k^2\sigma^2a_k^2 Z_k)\to1$ there for every fixed finite $\sigma$. So the full all-$\lambda$ estimate cannot be imported under our assumptions. This violates neither the rate nor AJ under its own assumptions.

**But the mixture need not fail.** AJ pp. 22–25 use only $\lambda_j=e^{-j/2}$ for $j\ge0$, with weights $6/(\pi^2(j+1)^2)$; (22) takes an infimum over this grid.[100] On the square the following repair actually recovers the partial-sum test. Put $Y_k=-2a_k\langle x_k-x_*,G_k-h_k\rangle$. By projection and support, $X_k\le Y_k$, and by its definition $X_k\le H=2+2\sqrt2\sup_k a_k<\infty$. Then $T_k=\min(Y_k,H)$ dominates $X_k$, has nonpositive conditional mean, and $\mathbb E_k T_k^2\le\mathbb E_k Y_k^2\le 8a_k^2 Z_k$ by centering. For $0\le\lambda\le1$, Taylor's upper remainder gives
$$
\mathbb E_k e^{\lambda X_k}\le 1+\tfrac12 e^H\lambda^2\mathbb E_k T_k^2
\le \exp(4e^H\lambda^2 a_k^2 Z_k).
$$
Only the proof variable is bounded above; the oracle and iteration are unchanged.

Consequently every grid exponential of $\lambda\sum_{k\le t}X_k-4e^H\lambda^2\sum_{k\le t}a_k^2 Z_k$ is a nonnegative supermartingale at the post-response times, as is their normalized mixture by conditional monotone convergence. Even the $\lambda=1$ component alone suffices: starting from one, its chance of ever reaching $r>1$ is at most $1/r$ by stopping at first passage capped at a finite horizon and taking the horizon to infinity. Its supremum is finite a.s.; so is $\sup_t\sum_{k\le t}X_k$ since $Z_k\le2$. Also $\sum a_k^2\|G_k\|^2$ has finite expectation. Hence the identity in §2 gives $\sum a_k\Delta_k<\infty$ a.s. on the full D1 class. This argument neither assumes (17) at large tilts nor needs the optimized boundary constants. It still controls a cumulative quantity.

## 4. The added inference: control the path from entry

**Claim (written proof, level 2).** Under §1 the target holds. In fact for each fixed rational $\epsilon>0$ the failure probabilities for covering $[2N,4N]$ at gap $2\epsilon B_N$ are summable over late dyadic $N$.

**Entry.** A shorter check of the input from §3 uses just (16) and the same identity: taking expectations gives
$$
2\mathbb E\sum_{k\ge1}a_k\Delta_k\le Z_1+2\sum_{k\ge1}a_k^2<\infty
$$
by monotone convergence. Fix $b=\epsilon B_N$, $C=\{x\in D:f(x)\le f_*+b\}$, and let $\tau$ be the first $k\in[N,2N)$ with $x_k\in C$, infinity if none. On a miss, $\sum_{N\le k<2N}a_k\Delta_k\ge\epsilon\sum_{N\le k<2N}1/k\ge\epsilon/2$ since eventually $B_k\le B_N$. For fixed $\epsilon$ the weighted tail vanishes a.s.; also the disjoint search intervals give a summable miss probability by the expectation bound. No uniform lower bound on drift for all tolerances is assumed.

**Change the comparator, not the run.** The deterministic set $C$ is nonempty closed convex. Set $z_k=\Pi_C x_k$, $V_k=\|x_k-z_k\|^2$. Continuity gives pre-response measurability, including on each stratum $\{\tau=k\}$; the entry state on finite entry is known then. Keep $z_k$ fixed through response $k$, then recompute the nearest point. Indeed
$$
V_{k+1}\le\|x_{k+1}-z_k\|^2\le V_k-2a_k\langle x_k-z_k,G_k\rangle+a_k^2\|G_k\|^2.
$$
Thus the analogue of AJ (15), (20) satisfies
$$
2a_k(f(x_k)-f(z_k))+V_{k+1}-V_k-a_k^2\|G_k\|^2
\le -2a_k\langle x_k-z_k,G_k-h_k\rangle
$$
by the supporting inequality at $x_k$. The first difference in objective is nonnegative, including inside $C$ where it vanishes. Every term is integrable by bounded geometry and the conditional moment bound. Therefore $\mathbb E_k V_{k+1}\le V_k+2a_k^2$. This argument needs no simultaneous event over random comparators.

**Replace the partial-sum test.** For $N\le t\le4N$ put
$$
W_t=\mathbf1_{\{\tau\le t\}}V_t+2\sum_{k=t}^{4N-1}a_k^2,
\qquad W_N=Q_N:=2\sum_{k=N}^{4N-1}a_k^2.
$$
This is a nonnegative supermartingale on the pre-response clock. Once active the preceding drift pays for the next update. While inactive, even entry on the next step adds exactly zero distance, so no prediction of entry is required. With $\rho$ the first $t\in[\tau,4N]$ such that $V_t\ge b^2$ (infinity if absent), stop $W$ at $\rho\wedge 4N$. Its expectation is at most $Q_N$, by summing the increments with the known masks $\mathbf1_{\{t<\rho\}}$. On crossing it is at least $b^2$. Thus
$$
\Pr(\rho<\infty)\le Q_N/b^2.
$$
This is an unconditional first-passage bound. No resetting of SGD, post-selection on entry, confidence spending across reruns or truncation of overshoot occurs.

**Endpoint accounting.** For $N\le k\le4N$ sufficiently late,
$$
B_{4N}\le B_k\le B_N,\qquad (B_k/B_{4N})^2=\sqrt{4N L_k/(k L_{4N})}\le2.
$$
The first comparison uses eventual monotonicity of $L_k/k$, the second monotonicity of $L_k$. Even pricing at the smaller endpoint scale gives
$$
\frac{Q_N}{b^2}\le\frac{Q_N}{\epsilon^2 B_{4N}^2}
\le \frac4{\epsilon^2}\sum_{k=N}^{4N-1}\frac1{k L_k},
\qquad \frac{a_k^2}{B_k^2}=\frac1{k^2 B_k^4}=\frac1{kL_k}.
$$
Every update belongs to at most two such windows. Outside a miss or crossing, $\Delta_k\le b+\sqrt{V_k}\le2b$ throughout $[2N,4N]$ by Lipschitzness. Borel–Cantelli gives eventual coverage for this tolerance without independence. The closed intervals meet at $4N$; $B_N/B_k\le\sqrt2$ on each. Intersecting over positive rational tolerances on this **one** path gives $\limsup\Delta_k/B_k\le2\sqrt2\epsilon$ for every such $\epsilon$, hence the result by nonnegativity.

## 5. Reverse check and credit

Independently of $W$, index each increment by its **arrival** $j$. On every path the sum
$$
\sum_{j=N+1}^{4N}\mathbf1_{\{\tau\le j-1<\rho\}}(V_j-V_{j-1})
$$
equals zero for no entry, $V_{4N}$ for entry without crossing, and $V_\rho$ for a crossing. At $j=\rho$ it uses the actual overshoot from response $j-1$, even at $4N$; the test is known at $j-1$. Taking expectations gives the same bound with $2a_{j-1}^2$. Directly, $a_{j-1}^2/B_N^2\le1/((j-1)L_{j-1})$ and a charged $k=j-1$ requires $k/4<N\le k$. There are at most two dyadic choices, including when $k$ is dyadic. This recovers the [short proof](../paper/last-iterate-sgd/square-proof.md#sufficiency) without using any exponential inequality. Both checks are by the integrator, not an independent referee or formal verification.

| Question | Decision for the inspected proofs |
|---|---|
| Direct coverage | AJ gives simultaneous weighted control and certified stopping under its hypotheses. OPW gives a last-gap theorem for specified schedules. Neither statement yields §1 directly.[100][1] |
| What fails? | Importing (17) for every tilt under the raw moment alone, or treating a certified average as confinement. Neither test refutes D1. |
| What transfers? | The projected residual and fixed-minimizer telescope; even the grid test can be repaired here. The additional step is to retest distance to a fixed block sublevel at each update and activate a maximum at entry. It works starting from either one-step proof. |
| What remains open? | The [earlier maximal comparison](sublevel-credit.md) already makes this a short recombination. No new mechanism or priority claimed. Reclassify on a matched source for the excursion and profile charge or an equally direct all-iterate implication. No change to necessity, the wider domain result or the target schedule. |

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[100] https://arxiv.org/pdf/2512.13123v5
