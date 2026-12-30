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

## What survives before taking expectations

One cannot just interpret the clipped response as a D1 sample. For the zero objective (Lipschitz bound 1), use the second coordinate, taking values $-3$ and $1/3$ with probabilities $1/10$ and $9/10$. The raw mean is zero and second moment one. Clipping at 2 raises the mean to $1/10$, outside the subdifferential. Even the first projected update from $(1,0)$ differs on the negative draw at step $1/4$; both AT1 rules permit these first parameters. A growing finite threshold need not be inactive on an unbounded law.

But v2 Lemma 3 (3.2) p.7 [89] contains a useful **pre-expectation** estimate. For feasible comparator $z$, response $H$, subgradient $s$ at $x$, step $a\ge0$ and $x^+=\Pi_D(x-aH)$, its algebra is
$$
2a(f(x)-f(z))\le \|x-z\|^2-\|x^+-z\|^2+2a\langle H-s,z-x\rangle+a^2\|H\|^2.
$$
Use the statement, not a literal reading of (3.3) and the following bound: the displayed norm cost there prints a single step factor, and the latter old distance uses $x_*$ instead of the comparator. Expanding $\|x-z-aH\|^2$, using nonexpansiveness and $\langle s,x-z\rangle\ge f(x)-f(z)$ gives the formula above directly. This check does not rely on the later rate constants.

**A short upper deduction on the square.** Retain just this standard algebra, **not** the clipped algorithm or the suffix reduction. For finite target mass run the raw update with $a_i=1/(iB_i)$ fixed before the instance. Let $\mathcal F_i$ include the iterate and step before the response. Take $G_i$ measurable at $i+1$. With $H=G_i$, $s=\mathbb E_i G_i\in\partial f(x_i)$ globally and $\mathbb E_i\|G_i\|^2\le2$, every $\mathcal F_i$-measurable $z\in D$ gives
$$
\mathbb E_i\|x_{i+1}-z\|^2\le \|x_i-z\|^2-2a_i(f(x_i)-f(z))+2a_i^2.
$$
Indeed the cross term centers conditionally; the box and moment bound ensure integrability. A fixed minimizer and telescoping yield $\sum_i a_i\mathbb E\Delta_i<\infty$, since $a_i^2\le i^{-3/2}/\sqrt{L_1}$.

Fix $\epsilon>0$ and a sufficiently late dyadic $N$. Put $b=\epsilon B_{4N}$ and $C=\{z\in D:f(z)-f_*\le b\}$. This deterministic nonempty closed convex set is only for analysis. Two costs suffice:

1. **Missing the set.** If no $x_i$ enters $C$ for $N\le i<2N$, then
   $$
   \sum_{i=N}^{2N-1}a_i\Delta_i\ge b/(2B_N)\ge\epsilon/(2\sqrt2).
   $$
   Here $B_i$ eventually decreases weakly and $B_N/B_{4N}\le\sqrt2$ by monotonicity of $L$. The probabilities of missing are summable by the finite expected total and disjoint entry windows.
2. **Leaving its neighborhood.** Write $V_i=\operatorname{dist}(x_i,C)^2$. Use $z=\Pi_C x_i$, known before the response by continuity. Inside $C$ it equals $x_i$; outside it has lower value. Minimizing the next distance therefore gives $\mathbb E_i V_{i+1}\le V_i+2a_i^2$. Let $\tau$ be the first visit in the entry window and $\sigma$ the first $i$ from that visit through $4N$ with $V_i\ge b^2$ (infinite for a missing hit or visit). Sum increments with indicator $1_{\{\tau\le i<\sigma\}}$, known at $i$. On a visit this telescopes from zero through the crossing value or the last endpoint; otherwise the sum is zero. Thus
   $$
   \Pr(\sigma\le4N)\le\frac{2}{b^2}\sum_{i=N}^{4N-1}a_i^2
   \le\frac4{\epsilon^2}\sum_{i=N}^{4N-1}\frac1{iL_i}.
   $$
   Indeed $B_i^2/B_{4N}^2\le2$ there and $a_i^2/B_i^2=1/(iL_i)$. A cost index occurs in at most two dyadic blocks.

By the first Borel–Cantelli lemma, eventually neither failure occurs. On $2N\le i<4N$, Lipschitzness then gives $\Delta_i\le b+\sqrt{V_i}\le 2\epsilon B_i$. These ranges cover the tail. Intersect over $\epsilon=1/j$, $j\ge1$, to obtain little-o, hence big-O, almost surely on each instance. No slow variation, smoothness or independence was added.

The projection step is explicit in PPS. Replacing the clipped increment and using the conditional square bound are immediate. The **sublevel comparator, entry and stopped exit** are extra reasoning, not (4.1) with an earlier iterate. This recombines the same distance budget and overlapping blocks as the [shadow check](dyadic-shadow.md) without a second trajectory. It is an alternative to the [OPW envelope deduction](upper-attribution.md), not a claim of priority.

## A fixed law separates the anytime conclusions

**Counterexample to transfer, not to the expectation bounds.** Take $L_n=\sqrt n$ so $B_n=n^{-1/8}$ and the target series converges. For either PPS AT1 rule at $p=2$, every fixed positive tuning and fixed finite batch size $m\ge1$, the following *same* instance gives infinite normalized limsup almost surely. The event is asserted for each fixed run. This also holds without clipping at these steps, in particular for raw D1 with $m=1$.

1. On the square start at $(1,0)$ and use $f(t,y)=y$. Use fresh independent samples of the linear loss $(1+SW/3)y$ with fair sign $S$ independent of $W$, where $\Pr(W\ge u)=u^{-9/4}$ for $u\ge1$. The population objective is globally convex and 1-Lipschitz; its minimum on the box is zero. The fixed sample gradient has conditional mean $e_2$ and raw second moment $1+\mathbb EW^2/9=2$ since $(9/4)/(9/4-2)=9$. Thus the centered second moment is one at every query. The sample Lipschitz constants need not be uniformly bounded. The raw batch mean has second moment $1+1/m$.
2. Let $h_n=n^{-1/16}$, $r_n=h_n/\gamma_n=n^{7/16}\log(en)^\alpha/\gamma$. Require the first sample to have negative sign and $W\ge6mr_n$ and all remaining magnitudes to have $W\le2$. The second component of the batch mean is at most $1+2/3-2r_n\le-r_n$ eventually. Since $\gamma_n\lambda_n\ge\gamma\lambda>0$, even after clipping the step **increases** the second coordinate by at least $h_n$ before projection for all large $n$. Projection to $[0,1]$ leaves $\Delta_{n+1}\ge h_n$ from every prior state.
3. These events are independent over $n$, with eventual probabilities
   $$
   \tfrac12(6mr_n)^{-9/4}(1-2^{-9/4})^{m-1}
   =c\,n^{-63/64}\log(en)^{-9\alpha/4},\quad c>0.
   $$
   The sum diverges (eventually bounded below by $c n^{-127/128}$). The second Borel–Cantelli lemma gives infinitely many hits, and $h_n/B_{n+1}\ge n^{1/16}\to\infty$. This rules out even big-O. It does not prevent the target-tuned schedule in the preceding section from succeeding.

**Why this is not the converse.** In v1 Remark 4 p.11 the cited noiseless comparison fixes $\gamma/\sqrt k$; in v2 Remark 2(i) p.9 the optimality comparison is for a finite-horizon average.[88][89] The suffix and epoch proofs above upper-bound errors; neither constructs a bad law after seeing an arbitrary schedule. The example here handles the second-moment AT1 family at one **convergent** target, not every deterministic schedule at each divergent target. Indeed the cap product and tail sum used above need not persist for other steps. A family of separate worst cases indexed by horizon would not repair this. The [weighted prefix argument](weighted-movement.md) and [two branches at an enlarged scale](../paper/last-iterate-sgd/main-proof.md#necessity) remain separate dependencies. Conversely D1 does not give PPS's finite-time clipped expectation rates or its $p<2$ result.

## Reverse check and credit

* **From a pathwise violation back to the draw.** Set $W=U^{-4/9}$ with fresh uniform $U$ on $(0,1)$, so $\int_0^1 u^{-8/9}\,du=9$. Independently of the first event calculation, take all $m$ signs negative and $U_1\le(6mn^{7/16}\log(en)/\gamma)^{-9/4}$. This covers the smaller of the two steps: the mean scalar is at most $1-2r_n$, enough for the projected gap at $n+1$. On $N\le n<2N$ the probability of no such batch is at most $\exp(-c' N^{1/64}/\log(2eN)^{9/4})$ eventually for some $c'>0$, by independence and $1-u\le e^{-u}$. Summing over dyadic $N$ gives the same recurrence without assuming independent iterates.
* **From a large gap back to block costs.** If a gap exceeds $2b$ after entry it forces distance above $b$. On the finite block the nonnegative process $1_{\{\tau\le i\}}V_i+2\sum_{j=i}^{4N-1}a_j^2$ is a supermartingale: on a new entry the distance is zero, before entry the first term is zero, afterwards use conditional drift. The maximal inequality gives the same exit charge starting from the deterministic variance budget. Infinitely many missed blocks would also contradict $\sum_i a_i\Delta_i<\infty$ almost surely by finite expectation. This checks the crossing convention and all-index conclusion independently of the suffix algebra.
* **Decision.** Fail direct coverage. Credit PPS for the clipped mean bounds and underlying distance inequality. An alternate short upper synthesis survives; neither the required pathwise transfer for AT1 nor the divergent-mass quantifier follows from the compared guarantees. Keep the [existing synthesis](../paper/last-iterate-sgd/attribution.md), not an originality claim. Reopen on a different implication supplying the missing quantifiers or a defect in the separation. Written level 2, same-integrator checks, not external review or formal verification.

## Sources

[88] https://arxiv.org/pdf/2410.00573v1
[89] https://arxiv.org/pdf/2410.00573v2
