# What the series test adds to the stated bounds

ICML · D1 · 29 December 2026 · [trial](../experiments/envelope-contribution-clause-audit.md) · [inspected editions and file hashes](../experiments/envelope-contribution-clause-audit-sources.json). Comparative review, maturity 0; this is not a new proof grade.

## Decision

Keep one sentence under [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion), immediately after the definition of the targets:

> For each target $B_n$ defined above, we combine earlier arguments to show that $\sum_n 1/(nL_n)<\infty$ exactly when some admissible deterministic horizon-free schedule guarantees $\Delta_n=o(B_n)$ almost surely on every instance of the square model (equivalently, such a schedule exists for $O(B_n)$); if the series diverges, for every admissible deterministic schedule there is a fixed square instance, chosen before any draws, on which $\limsup_n\Delta_n/B_n=\infty$ almost surely.

This is a synthesis. The relevant distinction is between a stated rate and a criterion for deciding attainability, **not** between familiar and new proof mechanisms. A short combination of earlier arguments already suffices for the criterion. The comparison does not establish priority or judge whether the synthesis merits publication.

## Clause ledger

M and A denote the [manuscript](../paper/last-iterate-sgd/README.md) and [attribution matrix](../paper/last-iterate-sgd/attribution.md) at registration, before the wording change. All line numbers below refer to the pinned revision in the source record. The proof subsections have not moved relative to each other.

|Phrase|Written support|Comparison and first inference|
|---|---|---|
|For each target|M37,49; proof §1 M74–81 and §2 M92–102; A41,44|Specify the target first. OPW's stated powers are examples of rate questions, not a test for arbitrary admissible sequences. Check both monotonicities below.|
|Admissible deterministic horizon-free schedule, square model|M25–33,40–43,57; A14,18–19|Specialize the projected recursion and conditional oracle. The lower schedule class includes zeros and has no common bound. Do not import a universal witness at the new scale.|
|Finite sum implies almost-sure little-o for the last gap|M57–88, proof §1; A19–20|Keep the signed term in the OPW estimates before relaxation. Normalize, control hits after a deterministic time and recover the original gap, not just a smoothed average.|
|Equivalently a schedule for big-O|M39–47,88,128; A44|Little-o implies big-O pathwise. For the converse exclude divergent mass by the next row, then use the constructive upper bound. No reverse implication for a given trajectory.|
|Divergence, one instance per schedule before draws, infinite limsup|M92–128, proof §§2–3; A24–26,34–35|In the draft uniformly enlarge the target, then use a strict prefix or fresh shocks. In the joint comparison below work at the original target and choose the times or hazard after fixing the steps.|
|Combine earlier arguments|A20,24–26,34,41; [upper and shocks §§2–3](criterion-implication.md), [smooth profile §§1–3](sparse-clock-priority.md)|The two energy branches cover the same set of schedules between them. Choosing an instance within the applicable branch suffices because the schedule is deterministic and comes first. Treat the whole as class 2 relative to the combination.|

### 1. Match the statements

Ou, Paudice and Wang (OPW) v1, Assumptions 1–2 p. 3, (2.1) and Definitions 2.1–2.2 p. 4, Assumption 6 p. 10: the pre-response history contains the step, the response is measurable at the next time, its conditional mean is a global subgradient and its conditional **raw** second moment is bounded.[1]

Here the projection is Euclidean, $D=[0,1]^2$, $x_1=(1,0)$, $f$ globally convex and 1-Lipschitz, moment cap 2. The output is $f(x_n)-\min_D f$. Every deterministic sequence of finite nonnegative steps fits their finite predictable class; not every such sequence fits the strictly positive bounded subclass. No independence of the responses is required.

Theorems 4.1–4.2 p. 10 (also the HTML theorem blocks) fix a different rectangle and witness before all finite predictable policies at $n^{-1/4}\log^{-p}(e+n)$ for every $p>0$, and give an upper bound with shifted time and log power $1/2+\eta$, $\eta>0$, respectively.[1][2]

The lower statement is non-little-o; the display after Definition 2.2 and Appendix E pp. 37–38 give the stronger infinite limsup at those scales.[1] Recurrence itself is not our distinction. The upper proof uses deterministic steps. Neither statement supplies the two implications for the full target family. Nor does our deterministic converse imply their policy-uniform order.

### 2. Transfer sufficiency, without imposing a diameter

Fix finite positive nondecreasing $L_n$ and $B_n=(L_n/n)^{1/4}$ eventually nonincreasing to zero. Write $w_n=1/(nL_n)$ and assume $\sum w_n<\infty$. Choose $a_k=1/(kB_k)$ before the instance. In M51,57–67, only sufficiency is proved domain by domain: any nonempty closed convex set in finite-dimensional Euclidean space with attained minimum, any fixed feasible start and finite global Lipschitz and conditional raw moment bounds $H,V$. The distance to a minimizer is square integrable by finite induction; the measurable proximal comparator is also square integrable by comparison with that minimizer. No uniform iterate bound is needed.

OPW (4.1)–(4.3) pp. 11–12 apply since $a_k^2\le k^{-3/2}/\sqrt{L_1}$ and give $\sum a_k\mathbb E\Delta_k<\infty$.[1]

Write $Y_\lambda$ for the constrained envelope minus the optimum, $\lambda=B_k,\mu=B_{k+1}$. The support display in the proof of (B.9) and the descent term in (B.10), p. 20, both use $v_\mu(x_k)$ if we evaluate the latter at the **smaller** parameter.[1]

Their combined coefficient of $\|v_\mu(x_k)\|^2$ is $(\lambda-\mu)/2-a_k$, not the unsigned variation charge obtained after (B.11). In the draft, testing the old minimizer instead gives coefficient $(\lambda-\mu-a_k)/(2\lambda\mu)$ on the squared **displacement**. Both are eventually nonpositive: $1\le\lambda/\mu\le(1+1/k)^{1/4}\le1+1/(4k)$, so $\lambda-\mu\le\lambda/(4k)\le a_k$ eventually. This uses both monotonicities, not strict decrease or slow variation.

For either calculation $Z_k=Y_{B_k}(x_k)/B_k$ eventually has conditional drift at most $C_k=a_k\Delta_k/4+V\sqrt2 w_k/2$, with summable expectations. Since $0\le Z_k/k\le a_k\Delta_k$, harmonic divergence gives a deterministic subsequence with $\mathbb E Z_n\to0$. Stop at the first hit of $\varepsilon$ after or at $n$, truncating at $N$. M81–88 bounds the hit probability through $N$ by $(\mathbb E Z_n+\sum_{k\ge n}\mathbb E C_k)/\varepsilon$. Send $N$ to infinity first, then $n$ along that subsequence. Intersect over reciprocal integer thresholds and use $\Delta_k/B_k\le Z_k+H\sqrt{2Z_k}$. This is convergence at **all** indices. The lower proof needs only the square, not hardness on every feasible set.

### 3. Transfer necessity without exchanging quantifiers

**Manuscript route.** Under divergence put $P_n=\sum_{i\le n}w_i$ and $M_n=1+L_nP_n$. The unit corrects ties: on a tail the increment of $M_n/n$ is at most $1/n^2-1/[n(n-1)]<0$. Also $P_n\le M_n/L_n\le2P_n$. Each successive doubling of $P$ contributes at least $1/2$ to $\sum w_n/P_n$. Thus $M$ is increasing, enlarged mass still diverges and $M_n/n\to0$ (a positive limit contradicts divergence). With $T_n=(M_n/n)^{1/4}$ the separation $T_n/B_n\to\infty$ holds on the whole tail.

Fix the steps. At finite $\sum(a_k/T_k)^2$, M106–114 forces $\liminf T_n A_n=0$ for $A_n=\sum_{k<n}a_k$: weighting by $1/(nM_n)$ yields at most a constant times the square root of partial mass, against linear growth for any eventual positive lower bound. The bands in M116–118 are chosen before iteration. Entry above $3b_j/2$ and subsequent loss at most $b_j/16$ keep the trajectory above $b_j$ at $n_j$, including first entry exactly at $n_j$. The deterministic supporting slope is valid at jumps and the gap is at least $T_{n_j}/2$.

Otherwise M120–126 uses a fixed step-aware kernel for $f(t,s)=|t|$. At a positive step set $d=1+T_k/a_k$; the first response is $1-d$ with probability $1/(1+d^2)$, otherwise $1+1/d$. Its conditional mean is 1 and raw moment 2; at zero step return 1. The second component is zero. Fresh uniforms and deterministic thresholds give independent hits with divergent total probability by the lower bound $\min(1,(a_k/T_k)^2)/5$. The projected gap at **$k+1$** is then at least $T_k\ge T_{k+1}$ for late hits. Since $T_n/B_n=(M_n/L_n)^{1/4}\to\infty$, both branches thus exceed every finite normalized threshold arbitrarily late on a single probability-one event for the selected schedule and instance. No new instance per threshold is needed.

**Credit check bypassing enlargement.** Split instead at $E=\sum(a_k/B_k)^2$. These are alternative proofs, not an assertion that the two splits coincide. OPW (E.10) p. 37 uses $\sum\sqrt{k}a_k^2$, so we cannot simply keep its clock conclusion or their prespecified slow times.[1]

- Finite $E$: the inclusive Hardy inequality of Okpoti, Persson and Wedestig, (1.3) p. 237, (2.1) p. 239 and Theorem 1(i) p. 240 with $p=q=s=2$, applies with $v_k=B_k^{-2}$ and $u_n=w_n B_n^2$.[4] The reciprocal prefix is at most $2\sqrt{NL_N}$ and the output tail at most $3/\sqrt{NL_N}$ by monotonicity and integration. Their product is bounded; the strict prefix is smaller by nonnegativity. Hence $\sum w_n(B_n A_n)^2<\infty$ and $\liminf B_n A_n=0$.
- Bounded $A_n$ permits a small constant slope. Otherwise set $H_0=\max(1,\sup a_k)<\infty$. Select increasing $n_j$ with $A_{n_j}\ge H_0$ increasing to infinity and $B_{n_j}A_{n_j}\le 2^{-4j}/(4e^2)$. Siegel and Wojtowytsch v1, Lemma 2.7 pp. 8–9 and Example 2.9 p. 11, supply the finite-length inversion and sparse speeds, not the discrete statement.[3] Replace their cutoffs by $q(t)=\sum_j 2^{-j}\exp(-t/R_j)/R_j$, $R_j=2A_{n_j}$. With $z(t)=\int_t^\infty q$ and $F(z(t))=\int_t^\infty q^2$, the gradient $q(t)$ has spatial Lipschitz bound $-q'/q\le1/(2H_0)$. Start at $z(0)=1$, extend by reflection at zero and tangent beyond one, and use just the first coordinate. OPW Lemma B.9 (B.13), p. 21, bounds each clock increment by $2a_k$, even at an early spike.[1] The one fixed trajectory therefore has gap at least $F(z(R_j))\ge 4^{-j}/(4e^2 A_{n_j})\ge 4^jB_{n_j}$.
- Infinite $E$: retune OPW (E.4)–(E.9), (E.11), pp. 35–37, as in [the square calculation](criterion-implication.md#3-reading-appendix-e-in-order).[1] Put $b_k=\min(1/2,(a_k/B_k)^2)$, $d_k=\sqrt{1+\sum_{i\le k}b_i}$, $h_k=\min(1/2,\sqrt{d_k}B_k)$. On a centered square coordinate with loss $|u|/2$ use drift $\operatorname{sgn}(u)/2$ and equiprobable signed noise $h_k/a_k$ on a shock of probability $\pi_k=\min(1/4,a_k^2/(2h_k^2))$, zero noise at zero step. The unused coordinate can be constant. Conditional mean is a subgradient, raw moment at most $1/4+1/2$. Since $\pi_k\ge b_k/(2d_k)$ and $d_k-d_{k-1}\le b_k/d_k$, total hazard diverges. From any state at least one sign leaves absolute displacement from the center at least $h_k$ after projection. Conditional Borel–Cantelli (OPW Lemma B.1 p. 18) gives infinitely many such hits.[1] The ratio is at least $h_k/(2B_{k+1})\to\infty$ there.

Thus the joint argument works directly at the target. It does not need an assertion of originality for the staircase, the unit correction or the shock law.

## Reverse reading and attempted falsification

Reading only the sentence with the meanings of its defined symbols, put $R_n=\Delta_n/B_n$. For each allowed target separately:

- Series finite $\iff \exists a\ \forall I:\ \mathbb P_{a,I}(R_n\to0)=1$.
- Series finite $\iff \exists a'\ \forall I:\ \mathbb P_{a',I}(\exists m,N\in\mathbb N\ \forall n\ge N:\ R_n\le m)=1$.
- Series infinite $\implies \forall a\ \exists I:\ \mathbb P_{a,I}(\forall m,N\in\mathbb N\ \exists n\ge N:\ R_n>m)=1$.

Here $a,a'$ range over admissible deterministic step sequences and $I$ over square instances. The quantifiers do not require simultaneous success across instances. Neither a terminal horizon nor any oracle randomness comes before the choice of $I$ in the last line.

This matches M25–47. The reverse pass used the sentence and its defined terms without the first mapping, by the same integrator, not a blind referee. In particular the big-O constants may be random. The sequence $\Delta_n=B_n$ is big-O but not little-o, so the equivalence must be about existence, not an identity of events.

Two logical controls, not proposed SGD instances:

1. At $L_n=\sqrt n$, independent unit gaps with probabilities $1/n$ and zero otherwise give $\mathbb E\Delta_n/B_n=n^{-7/8}\to0$ but infinite normalized limsup almost surely by Borel–Cantelli. An expected rate cannot certify the upper clause.
2. At $L_n=1$, instance $j$ with gap $1_{\{n=j\}}$ has ratio $j^{1/4}$ at its chosen horizon, but zero eventually for every fixed $j$. Even unbounded horizon-by-horizon ratios cannot certify the lower clause.

## Wording not retained

- M9's bare series announcement did not specify the event. A10's “a single schedule” could suggest a schedule chosen before the target. Remove both formulations; the reverse reading does **not** decide that stronger question.
- Do not headline escape. M136–155 compares the specific OPW (E.3)–(E.5) p. 35 trajectory to a slower deterministic one using Siegel and Wojtowytsch's one-step square, proof of Lemma 3.1 Step 2 p. 14.[1][3] The summable decreasing energy bounds the flat gap and shock count. It explains why changing the witness matters, not a refutation at OPW's smaller scales.
- Keep the law result separate. M159–175, A42–43 and [the joint derivation §§3–4](fixed-law-frontier.md) use the **law**, not a sampled path: weight the steps by $(1+E)^{-1/2}$, zero at infinite energy. Jensen bounds mean-sequence energy by one. Hardy selects times for the mean, and Tonelli transfers to almost every finite-energy draw. The same instance includes shocks for infinite energy; fix the schedule for the probability calculation only and integrate the sections. This is pre-play randomization independent of oracle innovations, not a feedback result. The current step is observable, so neither converse establishes a fixed IID sample-loss lower bound.
- No separate claim for an independent mechanism, first publication, a universal hard instance or an unrestricted rate family. Reopen for a contrary primary passage, a failed transfer or a concrete mismatch in the statement or proof, not a new paraphrase.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/html/2611.24151v1
[3] https://arxiv.org/pdf/2310.17610v1
[4] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
