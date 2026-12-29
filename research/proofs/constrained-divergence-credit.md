# What the classical series comparison gives Theorem 1

29 December 2026 · [Registered D1 review](../experiments/constrained-divergence-credit-audit.md) · [Editions, searches and exclusions](../experiments/constrained-divergence-credit-audit-sources.json) · [Manuscript, proof §2](../paper/last-iterate-sgd/README.md#2-enlarge-the-scale-without-losing-divergence). Written proof, level 2. The cross-checks are by the same integrator, not specialist or Lean verification.

**Decision.** A short consequence, not an explicit constrained theorem in the comparisons below. Use Dini's inclusive normalization.[4] The one extra operation is to add a unit to the **scale**, not to the partial sum. The added $1/n$ in the ratio pays for each new summand, even when the old ratio is flat. No separate novelty claim for this step.

## 1. The deduction

Fix any positive finite nondecreasing sequence $L$ on the positive integers. Assume $q_n=L_n/n$ is eventually nonincreasing to zero and $\sum w_n=\infty$, where $w_n=1/(nL_n)$. We need one such sequence $M$ with divergent mass and $M_n/L_n\to\infty$ on the whole tail. Define

$$
 P_n=\sum_{i=1}^n w_i,\qquad M_n=1+L_nP_n.
$$

The terms $w_n$ decrease to zero since $L_n\ge L_1>0$. Thus even the restriction on the terms in Dini no. 6, pp. 34–35, is met. His exponent one gives $\sum w_n/P_n=\infty$.[4] This is exactly the inclusive comparison in Niculescu and Prăjitură §2, Lemma 2, p. 2.[1] A direct check is to partition into successive doublings of $P$: from $i$ to the first $j>i$ with $P_j\ge2P_i$, the terms indexed $i+1,\ldots,j$ contribute at least $(P_j-P_i)/P_j\ge1/2$. This argument is also in Nathanson, Appendix A, pp. 5–6, crediting Knopp.[6]

- **First inference beyond direct substitution.** The raw scale $L_nP_n$ adds $q_n w_n=1/n^2$ to its ratio even at ties. Since $1/(n-1)-1/n>1/n^2$, use the displayed $M$ instead. For $n\ge2$,
  $$
  \frac{M_n}{n}-\frac{M_{n-1}}{n-1}
  =(q_n-q_{n-1})P_{n-1}-\frac1{n^2(n-1)}.
  $$
  This is strictly negative whenever $q_n\le q_{n-1}$, with no restriction on how often equality occurs or for how long.
- **Cost of the correction.** $M$ is positive, finite and increasing from the start. Since $1/L_n\le 1/L_1=P_1\le P_n$, we have $P_n\le M_n/L_n\le 2P_n$. Hence separation holds for all sufficiently large indices at each threshold and $\sum 1/(nM_n)\ge\tfrac12\sum w_n/P_n=\infty$.
- **Decay.** The eventual ratio has a nonnegative limit. A positive limit would give $M_n\ge cn$ eventually for some $c>0$, contradicting divergence by comparison with $\sum 1/(cn^2)$. No separate cap or initial ratio condition is needed.

**Independent limit and sign checks.** Write $t_i=i/L_i$ and choose a tail from $N$ on which $t_i$ is nondecreasing. Then $M_n/n=1/n+\sum_{i\le n}(t_i/t_n)/i^2$. The finitely many early terms vanish as $t_n\to\infty$; from any $m\ge N$ onward the sum is bounded by $\sum_{i\ge m}i^{-2}$ for every $n\ge m$. This proves decay without using divergence of the new mass. On the tail all old terms in the sum decrease weakly and only $1/n^2$ enters. The multiplier $M_n/L_n$ itself can **decrease** at ties; neither the claim nor the proof of Theorem 1 requires its monotonicity.

## 2. Attribution and the failed shortcut

For a direct test set $d_n=w_n$ and take the proposed uncorrected scale $L_n D_n$. In the table, “immediate” means substitution or an elementary inequality; “fails” identifies a counterexample, not a missing citation. In each of the first three rows the original comparison explicitly supplies divergent divided mass. None of these displayed divisors enforces the ratio constraint.

|Input and substitution|Positive finite, nondecreasing scale|Ratio tends to zero|Whole-tail separation|Divergent mass|Eventually nonincreasing ratio|
|---|---|---|---|---|---|
|Abel, unnumbered theorem and log telescope, pp. 80–81: $D_n=P_{n-1}$ for $n\ge2$; put $D_1=P_1$.[3]|Immediate|Bound by $P_n/t_n$ as in §1|Immediate|Explicit, lagged|Fails|
|Dini no. 6 at exponent one; Pringsheim (8) and consequences, pp. 322–323; NP Lemma 2: $D_n=P_n$.[4][5][1]|Immediate|As above|Immediate|Explicit, inclusive|Fails|
|Dini at $0<\mu<1$: $D_n=P_n^\mu$.[4] Also compare OPW Lemma E.2, (E.8), p. 36: $D_n=\sqrt{1+\sum_{i\le n}\min(1/2,w_i)}$.[2]|Immediate|At most $1+P_n$ in the numerator eventually|Immediate|Explicit; OPW truncation is finite here|Fails|
|Corrected $M$ of §1|Immediate|By mass and monotonicity, or direct split|Immediate|Factor two|By the difference identity|

**One witness for all failed cells.** As in the [D3 check](tail-capped-enlargement.md#1-claim-and-strongest-objection), start at $L_1=1$, keep $L$ fixed except for multiplication by $n/(n-1)$ when $n=2^j$, $j\ge2$. The log product is bounded by $\sum_{j\ge2}1/(2^j-1)<\infty$. Thus the mass diverges, $q_n$ decreases weakly to zero and ties occur arbitrarily late. Every raw divisor in the table increases strictly at those ties. Prepending any fixed positive term to the series cannot fix that. More precisely, in $L_n P_n+c$ the ratio change at a tie is $1/n^2-c/[n(n-1)]$, positive eventually for every fixed $c<1$. The unit correction is sharp **within this additive family only**.

**What is actually printed.**

- Abel's 1828 note concerns positive terms $a_0,a_1,\ldots$; divide $a_n$ by the sum through $n-1$, not $n$. The proof uses $\log(1+x)<x$.[3] With $a_0=w_1$ this gives the first row after reindexing. To pass to inclusive terms write $x=w_n/P_{n-1}$; $w_n/P_n=x/(1+x)\ge x/2$ here. This is an implication, not identical wording.
- Dini, *Sulle serie a termini positivi*, no. 6 in the collected text, pp. 34–35: positive divergent input with terms that do not grow indefinitely; $S_n$ includes $u_n$. The proof takes $k_n=S_n^{-\mu'}$ and for $\mu=\mu'=1$ obtains $h_n=1/S_n$, $m_n=1$. No. 7 iterates the comparison.[4] At the divergence boundary the iterated product contains strictly increasing positive factors, so the same ties still obstruct direct multiplication. Pringsheim, p. 323, explicitly puts both divisors side by side and distinguishes Abel and Dini in the first footnote.[5] Use the corresponding formulas, not a claim of historical priority. NP gives a statement and illustration, not a proof of Lemma 2 on p. 2.[1]
- Pringsheim also compares increments of a power, then of a logarithm, pp. 324–325.[5] For $0<\rho<1$ the secant slope of $x^\rho$ on successive intervals of partial sums strictly decreases, as does that of $\log x$. Dividing $w_n$ by the corresponding reciprocal slope gives the increment, hence a divergent series by telescoping. But the reciprocal slope strictly increases, again failing at ties. This check uses only the displayed transformations, not a claim about every possible interpolation.
- Cesàro, nos. 8–9, (2)–(4), pp. 357–358: with $a_n=nL_n$, the input $1/a_n$ decreases, $\sigma_n=P_n$ and (3) has terms $w_n/P_n$. Here $a_n\sigma_n\to\infty$; (4) compares their partial sums with $\log\sigma_n$ up to a converging difference.[7] This gives the inclusive row, not ratio control. The no. 11 test (5), p. 359, **assumes** an eventual inequality on successive terms. It does not supply a constrained divisor. The linked errata, p. 528, do not list these pages.[8]
- Nathanson Theorem 4 (2) p. 3, Theorem 7 (5) pp. 5–6, allows arbitrary positive divergent input.[6] Only the divergence proof at exponent one is needed. No claim about the other proof steps. The OPW reference list, PDF pp. 14–16, did not identify a closer series citation.[2] The bounded search leaves interpolation literature and inaccessible leads unresolved. No negative priority inference follows.

## 3. Check against the pre-audit recursion

This checks the [written route](tail-capped-enlargement.md#2-the-registered-construction), not a claim that its output equals §1. Take $N$ with $t_n\ge1$ nondecreasing thereafter. Its $S_n=1+\sum_{i=N}^n w_i$ corresponds to **prepending** the term one to the tail in Lemma 2 and deleting the first divided term.[1] Through $N$ the old multiplier is one, not $S_N$. Multiplying its three candidates by $L_n$ gives directly

$$
 R_n=L_n\ (n\le N),\qquad
 R_n=\min\{L_n S_n,\sqrt{n L_n},n R_{n-1}/(n-1)\}\ (n>N).
$$

At $N$ both external bounds dominate $R_N$. Subsequently both are nondecreasing and dominate the previous output, as does the third term. Positivity, finiteness and global monotonicity follow. The third term makes $R_n/n$ nonincreasing on the tail, the second forces it to zero, and the first gives $1/(nR_n)\ge w_n/S_n$. At a tie of $t$ the third term wins weakly: divided by $L_n$ it is the previous multiplier, which both nondecreasing external multiplier bounds still dominate.

For separation, expand $R_n/n$ as the minimum of the seed $L_N/N$ and $L_iS_i/i,\sqrt{L_i/i}$ for $N<i\le n$. Multiply by $t_n$ to recover $R_n/L_n$. For any fixed threshold $K$, all sufficiently late entries now contribute at least $K$ because $t_n/t_i\ge1$ and $S_i,\sqrt{t_i}\to\infty$. Each of the finitely many earlier positive entries times $t_n$ tends to infinity. This checks the full limit across arbitrary plateaus, including the prefix seam, without assuming prior grades.

**Paper boundary.** Either sequence gives $T_n=(M_n/n)^{1/4}$ with $T_n/B_n\to\infty$. A positive limsup at $T$ then gives infinite limsup at $B$ on the same event. One target first, one deterministic schedule next, one instance before draws. No new SGD mechanism or claim for arbitrary decreasing targets. Keep §1 in the paper and this reconstruction as a check. Reopen credit on an explicit constrained predecessor or changed text; reopen the proof on a failed identity or downstream hypothesis.

## Sources

[1] https://arxiv.org/pdf/1201.5156v1
[2] https://arxiv.org/pdf/2611.24151v1
[3] https://zenodo.org/records/1616294/files/article.pdf
[4] https://it.wikisource.org/wiki/Sulle_serie_a_termini_positivi
[5] https://zenodo.org/records/1742562/files/article.pdf
[6] https://arxiv.org/pdf/2404.00843v1
[7] https://www.numdam.org/item/NAM_1890_3_9__353_0.pdf
[8] https://www.numdam.org/item/NAM_1890_3_9__528_1.pdf
