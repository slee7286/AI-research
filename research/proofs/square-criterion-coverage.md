# What can a clipped last-iterate bound tell us about the square criterion?

**Test.** Fix the [square theorem](../paper/last-iterate-sgd/main-proof.md) and the [recorded OPW comparison](criterion-implication.md). For every positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero let $B_n=(L_n/n)^{1/4}$. At finite $\sum_n 1/(nL_n)$ we need one deterministic sequence of finite nonnegative steps, chosen for the target before the instance, giving $\Delta_n=o(B_n)$ almost surely on each instance. At divergence we need, for each such schedule, one pre-draw instance with $\limsup_n \Delta_n/B_n=\infty$ almost surely. This rules out even path-dependent eventual big-O constants.

## Edition and assumption check

Parletta, Paudice and Salzo (PPS) changed both title and anytime rule. Compare arXiv:2410.00573v1 (Oct 2024, *Optimal Rates for the Last Iterate…*) [88] and v2 (Apr 2025, *An Improved Analysis…*) [89] as **one work**. See the [source receipt](../experiments/square-criterion-primary-coverage-sources.json) for the pinned inputs. Page numbers below are PDF pages.

| Axis | Explicit in PPS | Deduction or missing interface |
|---|---|---|
| Geometry and start | v1 pp.3–4 H1–2, Alg. 1; v2 pp.4–5 H1–3, Alg. 1: separable Hilbert space, globally convex Lipschitz objective, computable projection onto a nonempty closed convex set, feasible start. v2 assumes attainment. | Take $D=[0,1]^2$, $x_1=(1,0)$, Lipschitz bound 1, minimizer by compactness. Same gap $\Delta_n=f(x_n)-\min_D f$. |
| Oracle and time | v1 H3–4 and (3.2); v2 H4–5 and (2.2)–(2.3): pointwise mean in the global subdifferential, centered moment of order $1<p\le2$, independent copies within a batch; v2 explicitly takes independent batches. | A fixed map with fresh draws gives the conditional mean for the **raw** sample. D1 instead permits time, step and past dependence given pre-response history $\mathcal F_n$. A common pointwise sampling law need not exist. |
| Moment and update | Both clip the batch mean at $\lambda_n$ before taking the projected step. | At $p=2$, D1 gives centered variance at most 2 along the run by subtracting the squared mean. A PPS variance bound alone does not fix raw moment at 2. Even $m=1$ need not give the D1 update or mean after clipping. |
| Time scale | At $p=2$, AT1 has $d_n=\sqrt n\,\log(en)^\alpha$, $\gamma_n=\gamma/d_n$, $\lambda_n=\max\{(1+\epsilon)L,\lambda d_n\}$ for positive constants and Lipschitz bound $L$; $\alpha=1$ in v1 p.4, $1/2$ in v2 p.4. | Deterministic and horizon-free, not a characterization in $L_n$. FH2 instead builds epochs back from the requested end time. |

**Which output?** FH2 bounds the expected last gap at the chosen horizon: v1 §5.1 pp.8–9 Theorem 2 (5.2) [88]; v2 §4.1 pp.15–18 Theorem 3 (4.7) [89]. The epoch minima in v2 p.15 minimize expected values, not a stopped sample path. The high-probability bound in v2 Theorem 2 p.10 (3.8) and its specialization p.14 (3.17) concern the **average**. See also v1 p.13 and v2 §7 p.23 on the last-iterate question.[88][89]

**Strongest direct comparison.** AT1 does target $x_n$ for every $n$. At $p=2$ the expectation bounds have order $\log(en)/\sqrt n$ in v1 §5.2 pp.10–11 Theorem 3 (5.4) [88] and at most $\sqrt{\log(en)/n}\,(1+\log(1+\log n))^2$ in v2 §4.2 pp.18–20 Theorem 4 (4.10) [89], with fixed parameters. Both are $o(B_n)$ since $L_n\ge L_1>0$. This gives convergence of the normalized gap in probability, even almost surely on dyadic indices by Markov and summability, **for those runs**. It does not yet control gaps between indices.

The distinction persists in the proof. In v1 p.10 Lemma 4 and the split into A and B use expected errors and suffix comparisons to $x_{k-j}$; compare also Lemma 7 (B.1) p.19.[88] In v2 Lemma 7(i) p.18 is an algebraic identity, but p.19 applies it to $\beta_i=\gamma_i\mathbb E\Delta_i$. The average term uses (3.5), the suffix term uses Lemma 4 (4.1) p.14 with the earlier iterate, then (4.8)–(4.9) and the distance bound of Theorem 1(ii); see (4.11)–(4.13). The result controls expectations, not the maximum last gap on a block.[89]

## Sources

[88] https://arxiv.org/pdf/2410.00573v1
[89] https://arxiv.org/pdf/2410.00573v2
