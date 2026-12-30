# What survives an anytime stopping proof?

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

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[100] https://arxiv.org/pdf/2512.13123v5
