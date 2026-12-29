# What does an anytime last-iterate bound actually guarantee?

29 December 2026 · ICML D1 · [Trial](../experiments/sharp-envelope-priority-trace.md) · [Query, edition and access log](../experiments/sharp-envelope-priority-trace-sources.json) · [Control before this review](https://github.com/slee7286/AI-research/blob/06bd84dfb8b717d17d8c4391cb7e290728715702/research/paper/last-iterate-sgd/README.md#L21-L86)

**Decision.** Credit an anytime bound on the expected gap even for nonsmooth projected SGD without a bounded domain. Do not contrast our theorem with earlier work merely by saying that the step does not depend on the horizon or that projection is allowed. The difference here is the probability-one statement over an entire run. None of the four **statements checked below** covers a sharp direction. This is a comparison, not evidence of priority or a proof of the cited results.

## 1. What would count as coverage?

Let $L_n$ be positive, finite and nondecreasing, $B_n=(L_n/n)^{1/4}$ eventually nonincreasing to zero, $S=\sum_n1/(nL_n)$. A direct match must survive substitution or reindexing alone:

- For each target with finite $S$, choose one infinite deterministic nonnegative finite step sequence **before** the instance. On each instance separately, $\Delta_n/B_n\to0$ a.s. for the actual last objective gap. Check existence separately from matching $a_k=1/(kB_k)$. A finite random eventual bound would only give big-O.
- For divergent $S$, each such schedule must face one fixed instance with $\limsup_n\Delta_n/B_n=\infty$ a.s. A positive limsup alone does not suffice. For [Corollary 3](../paper/last-iterate-sgd/README.md#corollary-3-private-randomization-before-play), the instance can depend on the law but not its private pre-play draw; use joint probability, not separate adversaries after each draw.

Use the square control of [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion): start at $(1,0)$ on $[0,1]^2$, Euclidean projection, globally convex 1-Lipschitz loss, global subgradient in conditional mean and conditional **raw** second moment at most two given pre-response history including the step and iterate. No IID requirement. For sufficiency alone also test any nonempty closed convex set in finite dimensions with attainment, fixed feasible start and finite uniform Lipschitz and moment bounds. A match just on the square would already matter.

## 2. Closest new upper comparison: an anytime step with a mean guarantee

Vaidyan, Alacaoglu and Friedlander (VAF), 2611.07334v1, §2 pp. 6–7, Lemma 3.4, Theorem 3.5(ii) and Remarks 3.6–3.7 p. 10.[77] This is a different paper from the [ICML 2026 proximal comparison](proximal-attribution.md). The nonsmooth branch does **not** require the IID component hypothesis of Assumption 2(b).

**Direct substitution.** In (proxSGD) set $g=\delta_D$, the convex indicator. Then $h=f$ on the iterates and the prox is projection. Assumption 1 includes attainment and conditional unbiasedness in the subgradient sense. In 2(a), rename their growth constant $B$ to $b$ to avoid confusing it with a target. The bound is on the raw response second moment, by $b^2\|x-x_0\|^2+G^2$. With a uniform moment bound $V$, one may use $b=1$, $G^2=V$; no division by zero. For this comparison one can grant the all-query bound on $D$ in 2(a), even if only an along-trajectory condition was specified in a particular application. Their conditioning is on iterates; for our deterministic steps passage to that smaller history preserves both the raw bound and the conditional subgradient inequality by the tower property (test a countable dense set, then use continuity).

For this branch, VAF give a single choice $\tau_t=1/(4\sqrt{3}\,b\log(t+2)\sqrt{t+2})$ for which the **expected** gap at $x_{T+1}$ is $O(\log(T+2)/\sqrt{T+1})$ for fixed problem constants. Part (i) instead uses $T$ in the steps. Part (iii) also bounds an expectation. Lemma 3.4 already has expectations on both sides of the reduction.[77] Thus even allowing a different attaining schedule cannot fix the event mismatch by substitution.

**Independent order check by the same integrator.** Start again at their $x_0$, condition on $\sigma(x_0,\ldots,x_t)$ and read the update through $t=T$. With our one-based start the reported point is $x_{T+2}$, not an average. With the problem and positive growth constant fixed, (ii) selects steps, then for **each** $T\ge2$ integrates over the oracle. There is no event outside the horizon quantifier. The apparent exception is Remark 3.7: removing expectation there specializes to a deterministic oracle, not all conditional second-moment oracles. The deterministic comparison is real: $\log n/\sqrt n=o(B_n)$ even using only $L_n\ge L_1>0$. It does not give the stochastic assertion.[77]

For example, $L_n=\log^2(n+2)$ has finite mass by the integral test and $L_n/n$ eventually decreases to zero. For this target the mean bound divided by $B_n$ is of order at most $n^{-1/4}\sqrt{\log n}$. Using that displayed majorant in Markov's inequality gives a **nonsummable majorant** at any fixed positive relative threshold. This is not divergence of the actual probabilities. Passing to dyadic times alone would leave all intervening iterates uncontrolled. The missing step is a pathwise excursion argument, not a change of variables. Our [stopped normalized envelope](diameter-free-envelope.md) supplies such control for our own schedule, not a pathwise upgrade of VAF's schedule.

## 3. Strongest new two-sided comparison

Beretta, Cesari, Colomboni and Paudice, 2611.27922v1, §1 (1)–(3), Theorem 1 (4)–(6), pp. 1–2.[78] The problem allows closed convex sets with attainment, convex Lipschitz functions, a deterministic start and Euclidean projection. The response is a predictable bounded **relative** subgradient plus centered history-dependent noise. At $p=2$ with both bounds at most one, the conditional raw second moment is at most two by expanding the square. This gives genuine overlap, not identical hypotheses: a relative subgradient need not be a prescribed global one, and a raw bound of two does not impose noise variance at most one.

Read (3) before optimizing: for given dimension, $n$, moment order, initial distance budget $D$ and constant $\eta>0$, take a supremum of **expectations**. The instance may depend on $n$ and $\eta$. At $p=2$, (4) gives $1+\log n$ since the other term is at most $\log n$. At positive $D$ the optimized order is $D\sqrt{(1+\log n)/n}$ and (6) tunes the constant step to $n$. Reversing the optimization does not turn constant-step runs into arbitrary variable schedules. Even the unoptimized lower side of (5) does not select a single recurrent witness. Neither a lower bound per deterministic infinite schedule nor one before a random schedule draw is stated.[78]

## 4. Other apparent matches

- **A summability condition on steps.** Wu, Yin, Dai and Wang, 2611.11992v1, (1.1)–(1.2) pp. 1–2, Assumption 2.3 p. 5 and Theorem 3.6 p. 9.[79] Projected local nodes on a common closed convex domain with solution, bounded subgradients and conditionally unbiased responses with a raw second-moment bound. Even granting identical synchronized nodes, $\alpha/\sqrt t$ gives a last-local-iterate **expectation** at each $T$, of order at most $\log(T)/\sqrt T$. In §4, Assumptions 4.1–4.2 and Remark 4.4 p. 14, the sufficient mixing control involves $\sup_{T,t}\sum_{k=0}^{t-1}\lambda^k(\alpha^{t-k}/\alpha^t)^2$ for $0<\lambda<1$, not the mass of a target. The cooldown in (4.1) p. 15 uses a partition depending on $T$; Theorem 4.10 p. 17 gives a convex $O(1/\sqrt T)$ mean guarantee with bounded diameter. No pathwise event or converse in either statement. Use the PDF numbering rather than a search snippet's remark number.
- **A new citing record with sharp extremizers.** Reznikov, deposit 25687451 v1, §1.1 pp. 1–2 (1)–(3), Theorem A p. 4 (8)–(9), Theorem B p. 7 (13)–(14); reference 35 p. 23 confirms the Li–Chen–Wang edge.[80] Fix $N,d$, deterministic start and positive steps. Ordinary unconstrained SGD on convex objectives with 1-Lipschitz **gradient**, minimum at zero and centered conditional variance bound. For strict steps the uncapped supremum of expected $f_N$ equals the sharp value, while exact attainment requires dimension at least $N+1$. In (3), $T$ tends to infinity as a **tail budget**, not the horizon. The deficit from a supremum is not the gap to the minimum. No fixed infinite trajectory or prescribed rate family here.

## 5. Attribution decision

|Category|What the evidence supports|
|---|---|
|Explicit equivalence|None of these inspected statements. No universal absence claim.|
|Explicit sharp direction|Neither almost-sure sufficiency on the square or broader class nor one-instance necessity for deterministic schedules or private laws in the tested statements.|
|Restricted overlap|Credit anytime projection and the deterministic specialization (§2), sharp constant-step expectations (§3), network mixing control and finite-horizon extremizers (§4). Do not claim the first anytime or unbounded-domain last-iterate result.|
|Deduction only|The [earlier comparison](fixed-law-frontier.md) still gives short joint deductions. An expectation inequality cannot simply be substituted for the all-times event, and a supremum per time cannot furnish recurrence by reindexing. No claim about every possible use of the new proofs.|
|Unavailable or not assessed|Both Semantic Scholar requests rate-limited. OpenAlex work count and citing filter differ for LCW. Unselected leads include information accounting, smooth stepsize criteria, IID learning and gradient domination. Abstracts, snippets and missing edges are not exclusions.|

Both anchor histories listed only v1 when fetched: Ou–Paudice–Wang, 18 Nov, and Li–Chen–Wang, 8 Sep 2026.[6][7]

The matched first pages identify the same editions; the latter's typeset 9 Sep date is not a revision.[8][9] The [previous six comparisons](attainable-envelope-priority.md) are controls, not new evidence. Raw and layout reads plus rendered pages resolve typography, not independent replication. Reopen for an exact competing statement, changed edition, incorrect hypothesis translation or concrete proof-level transfer. Keep the synthesis claim qualified before freeze; specialist review and priority remain open.

## Sources

[6] https://arxiv.org/abs/2611.24151
[7] https://arxiv.org/abs/2609.08537
[8] https://arxiv.org/pdf/2611.24151v1
[9] https://arxiv.org/pdf/2609.08537v1
[77] https://arxiv.org/pdf/2611.07334v1
[78] https://arxiv.org/pdf/2611.27922v1
[79] https://arxiv.org/pdf/2611.11992v1
[80] https://zenodo.org/api/records/25687451/files/paper_preprint.pdf/content
