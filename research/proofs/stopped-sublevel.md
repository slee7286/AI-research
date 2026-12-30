# A low sublevel suffices for every late iterate

## Scope and controls

Fix a positive finite nondecreasing sequence $L_i$ for $i\ge1$ with $L_i/i$ eventually nonincreasing to zero and $\sum_i 1/(iL_i)<\infty$. Put $B_i=(L_i/i)^{1/4}$ and choose **before the instance** the deterministic horizon-free steps $a_i=1/(iB_i)$. The target is $\Delta_i=f(x_i)-f_* = o(B_i)$ almost surely, separately on each instance below. This is just sufficiency, not a claim about a common event, a schedule for all profiles or a new rate.

In any finite-dimensional Euclidean space, take a nonempty closed convex set $D$, a fixed $x_1\in D$ and a globally convex Lipschitz real function $f$ attaining $f_*=\min_D f$ at some $x_*$. Use a finite Lipschitz bound $K>0$ (even a constant function permits this). With the iterate known in the pre-response filtration $\mathcal F_i$, write $\mathbb E_i$ for conditioning there. The raw $G_i$ is $\mathcal F_{i+1}$-measurable, $\mathbb E_i G_i\in\partial f(x_i)$ globally and $\mathbb E_i\|G_i\|^2\le M<\infty$ almost surely for one constant $M\ge0$. Set $x_{i+1}=\Pi_D(x_i-a_iG_i)$. No independence, diameter or pathwise response bound is assumed.

**Closest proof lines.** Ou, Paudice and Wang (OPW), v1 pp.3–4, 10, Assumptions 1–2 and 6, (2.1), Theorem 4.2 [1]: specialize to this geometry and take their raw moment bound at least $M$. Their theorem treats a particular logarithmic family, not the step prescription above. Retain the minimizer square and weighted gap in (4.1)–(4.3), pp.11–12. They next track a Moreau envelope: Lemma B.7, (B.10)–(B.11) on p.20 leads to (4.4); Lemma B.3 and the envelope error from Lemma B.6 (B.8) give the normalized conclusion on p.12.[1] This comparison is of the displayed proof, not a claim of absence elsewhere. See the [edition and search record](../experiments/stopped-sublevel-full-class-sources.json).

**Compare the strongest local control.** The [pre-change proof §1](https://github.com/slee7286/AI-research/blob/72fc4c5efd145843b60fdeffab902449176d0408/research/paper/last-iterate-sgd/README.md#L69-L108) and [envelope audit](diameter-free-envelope.md) already cover this exact scope. After the common weighted sum they test the old proximal minimizer at the new parameter, use a signed cancellation, normalize, select a small deterministic subsequence in expectation, stop at one threshold and transfer back to the gap. A comparison with OPW's stated rate alone would miss this control.

The [square deduction](square-criterion-coverage.md#what-survives-before-taking-expectations) uses the standard pre-expectation square also in Parletta, Paudice and Salzo v2, Lemma 3 (3.2), **not** their clipped algorithm or expectation conclusion. It takes level $\epsilon B_{4N}$, uses bounded geometry and sums miss probabilities. Here the test is whether projection at level $\epsilon B_N$ and pathwise entry remove those restrictions without replacing them with another unproved lemma. The [square extract](../paper/last-iterate-sgd/main-proof.md) is a separate control.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
