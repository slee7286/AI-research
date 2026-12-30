# From a finite Huber example to one slow discrete trajectory

30 December 2026 · ICML D1 · [Registration](../experiments/discrete-slow-descent-attribution.md) · [Edition, searches and exclusions](../experiments/discrete-slow-descent-attribution-sources.json)

## 1. What the discrete proof supplies

Condat and Richtárik (CR), *Exact Last-Iterate Bounds and Optimal Stepsizes for Proximal Stochastic Gradient Descent*, arXiv:2611.32428v1. The PDF dates the manuscript Nov 23; the history lists submission Nov 24, 2026.[43][44]
This is the **lower construction** after (45), not the [previous comparison](projected-envelope-credit.md) to a noisy-step **upper** inequality. CR attribute the smooth lower instance for uniform variance to Grimmer and Shen and spell out the coordinates for nonuniform variance.[44] The comparison here is to the proof as printed by CR, not a priority claim for its authors.

| CR v1 | What survives with zero noise |
|---|---|
| Assumption 1.1 p. 2, (1)–(2) and following paragraphs p. 3; (4)–(5) p. 4.[44] | Fix $T\ge1$, deterministic start within $D$ of a minimizer and a predetermined positive list, possibly depending on $T$. Write $\ell>0$ for CR's smoothness $L$, $S_t=\sum_{k=t}^{T-1}\gamma_k$. With $R=0$, errors zero, (1) is ordinary gradient descent. Zeros are removable identities. |
| Theorem 1.2(ii), (8)–(10) p. 5; Corollary 4.1 proof p. 18.[44] | General composite attainment for dimension at least $T+1$ gives a terminal instance per list. Its deterministic coordinate uses the **prox** of $D|z|/(2S_0)$ and ends at $D/2$. Do not replace this operation by a general subgradient step. |
| Proposition 3.4 (29) p. 12; (34) p. 14; §4, paragraph immediately after (45) p. 19.[44] | Smooth upper bound assumes $\ell\gamma_t+\gamma_t/(2S_t)\le2$. The matching construction omits zero-variance coordinates. For $D>0$ the one remaining Huber coordinate starts at $D$, threshold $\zeta=D/(1+2\ell S_0)$, terminal contribution $D^2/(4S_0+2/\ell)$. This is the last objective, not squared distance. |

There is no accuracy input: the list fixes the threshold **before that run**, then the display evaluates at its end. The warning on p. 18 concerns the noisy family.[44] For the smooth deterministic coordinate the dependence can be checked directly: even at fixed $D,\ell$, extending a list by one positive step strictly decreases $\zeta$. The upper bound in (29) cannot reverse these quantifiers.

## Sources

[43] https://arxiv.org/abs/2611.32428
[44] https://arxiv.org/pdf/2611.32428v1
