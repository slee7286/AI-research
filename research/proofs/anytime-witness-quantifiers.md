# Do two earlier anytime proofs give the hard instance in Theorem 1?

**Not by reusing their witnesses.** Jain, Nagaraj and Netrapalli (JNN) already have recurrence on a fixed problem. Kornowski and Shamir (KS) already rule out a better uniform anytime rate, even without noise. But on **the same schedule** $a_n=n^{-2/3}$ every fixed bounded-noise strongly convex example of the first kind and every deterministic bounded-subgradient example of the second kind has gap $o(B_n)$ almost surely. This includes the examples after fixed changes of units. See §4 for a check independent of the quoted lower bounds. The missing step is not just swapping two quantifiers.

[Trial](../experiments/anytime-witness-quantifier-audit.md) · [edition checks and queries](../experiments/anytime-witness-quantifier-audit-sources.json) · [claim map](../paper/last-iterate-sgd/attribution.md). Written comparison and deductions, level 2. No assertion of novelty, external review or formal verification.

## 1. What has to follow

Use the [model and Theorem 1](../paper/last-iterate-sgd/README.md#model). For **each** positive finite nondecreasing $L$ with $L_n/n$ eventually nonincreasing to zero and $\sum_n1/(nL_n)=\infty$, set $B_n=(L_n/n)^{1/4}$. For **each** deterministic sequence of finite $a_n\ge0$, one must fix **one** objective and response protocol before all draws, possibly using $L,a$, such that

$$
 \Pr\left(\bigcap_{m=1}^\infty\bigcap_{N=1}^\infty
 \bigcup_{n\ge N}\{f(x_n)-\min_D f>mB_n\}\right)=1.
$$

Here $D=[0,1]^2$, $x_1=(1,0)$, $x_{n+1}=\Pi_D(x_n-a_nG_n)$ and $f$ is globally convex and 1-Lipschitz on the plane. At step $n$ the iterate and step are known. The next-measurable $G_n$ has conditional mean in the global subdifferential here and conditional raw second moment at most two. No IID requirement. The event is per schedule and instance, not simultaneous across policies. We use $B_n\ge L_1^{1/4} n^{-1/4}$ and eventually $(n/(n+1))^{1/4}\le B_{n+1}/B_n\le1$.

**Editions.** De Feo v1 §1.2 p. 2 and references 10 and 12 p. 10 give the trail; the per-time supremum in (1.4) is only the [baseline](attainable-envelope-priority.md).[20] The COLT 2019 extended abstract p. 1 explicitly identifies arXiv:1904.12443v2 as its full version.[3] We use that version (29 May 2019), not an assumed transcription of the inaccessible 2021 SIAM article. Theorem 5 p. 5 and Appendix B pp. 13–19 were also located in v1 and in the author preprint.[21][23][31] For KS use arXiv:2604.13870v3 (26 October 2026). Do not transfer its exponent to v1 Theorem 3 p. 3 or v2 Theorem 3 p. 4: their log powers are $1/8$ and $1/12$, respectively, over $\sqrt t$. Their finite-dimensional constructions already use $T+1$ coordinates (v1 Lemma 8 p. 11, v2 Lemma 9 p. 13).[22][24][25]

## 2. JNN: one infinite path really is present

**What is stated.** Algorithm 1 and Assumptions 1–3 p. 3, §2.2 and Theorem 5 p. 5: for every strictly positive infinite stepsize sequence, some bounded-domain Lipschitz strongly convex problem with bounded stochastic subgradients is bad in at least one sense. Either there are deterministic $t_j$ with $t_j\mathbb E\Delta_{t_j}\to\infty$, or almost surely there are random $t_j$ with $t_j\Delta_{t_j}\to\infty$. It is not the second alternative for every sequence *as stated*. Neither rate implies a violation at $B_t$.[21]

**Reverse trace.** Appendix B, Lemmas 8–12 and the closing case split, pp. 13–19.[21] Use the interval in their signed coordinates $[-1,1]$, start at 1, IID fair signs $\epsilon_t$ and interval projection. Write $\gamma_t$ for the step in those units. There is no accuracy, confidence or terminal-time tuning of the sample space.

* Lemma 8, pp. 13–14: if $t\gamma_t$ is unbounded, the cusp $F(y)=|y|+y^2/2$ with $g=\operatorname{sgn}(y)+y+3\epsilon_t$ yields $\mathbb E|y_{t+1}|\ge\min(1,\gamma_t)/2$. The outward sign moves by at least $\gamma_t$ before clipping, conditionally with probability at least half, taking sign zero at zero. The affected gap is at **$t+1$**.
* For $\gamma_t\le C/t$ let $I_k=\{2^k,\ldots,2^{k+1}-1\}$, $S_k=\sum_{I_k}\gamma_t$, $Q_k=\sum_{I_k}\gamma_t^2$. Lemmas 9–10 pp. 14–16, (20)–(23): the quadratic $F(z)=z^2/2$ with $g=z+\epsilon_t$ has second moment $u_t=\mathbb E z_t^2$ with recursion $u_{t+1}=(1-\gamma_t)^2u_t+\gamma_t^2$ once steps are below one. Use the p. 14 normalization giving this recursion; after a step at least one it is the **absolute value** that equals one. The sign in the additive recursion can be reversed in law. The bad-expectation branch assumes in each block either $Q_k\ge c_k2^{-k}S_k^2$ or $S_k\le d_k$, with $c_k\to\infty$, $d_k\to0$. In fact $Q_k\le C2^{-k}S_k$, hence $S_k\to0$. The product of the squared contractions then gives $u_t\ge t^{-o(1)}$ from a positive tail value: sum the block masses to get $o(\log t)$ and use $\log(1-x)\ge-2x$ for small $x$. No reliance on the scalar minimization following (21) is needed.
* Lemmas 11–12 pp. 16–18, (24)–(25): in the remaining case infinitely many blocks have $S_k\ge d>0$, $Q_k\le c2^{-k}S_k^2$. Runs of equal signs in the **same cusp process** force actual excursions of order at least $(\log t)/t$ infinitely often almost surely. This suffices for every multiplier of $1/t$, not of $B_t$: $(\log t)/(t B_t)\to0$.

**Independent run check.** Use one convention for the dyadic blocks (the endpoints shift by one on p. 16; for steps bounded by $C/t$ this changes $S_k$ by $O(2^{-k})$ and $Q_k$ by $O(2^{-2k})$). Split each large good block into equal runs of length $r=2^{\lfloor\log_2(k/2)\rfloor}$. The largest run mass is at most $Cr/2^k$ and the average at least $dr/2^k$, so at least a fraction $d/(2C)$ of the runs have mass at least $dr/2^{k+1}$. These candidates are deterministic. Independence bounds the probability none has all plus signs by

$$
 \exp\{-d\,2^{k-r}/(2Cr)\},
$$

summable in $k$ since $k/4\le r\le k/2$. Thus almost surely all sufficiently late good blocks work. During such a run the cusp iterate decreases by at least each step until it clips at $-1$ and stays there through the run. Compare the state before the first update with the state **after** the final update. At least one absolute value is at least the smaller of one and half the run mass. Both indices are comparable to $2^k$. This avoids counting the final step in a pre-update endpoint in (24), and avoids the subtraction below (25), where the union bound needs the probability of the **complement** of the all-plus-run event. The repaired estimate still has the smaller scale.[21]

### What the same examples imply after alignment

Take $z=2x^{(1)}-1$, ignore the second coordinate, continue each $F$ linearly by its endpoint tangents, and use $f(x)=cF(z)/4$, $G=(cg/2,0)$ for a fixed $0<c\le1/4$. The active coordinate starts at 1 and follows exactly the signed projected recursion with $\gamma_n=c a_n$. The extensions are convex, $|F'|\le2$ wherever differentiable and $|g|\le5$; hence the global Lipschitz constant is at most $c$ and the raw conditional moment at most $25c^2/4<2$. Draw signs after the history, on one product space. These are changes of units of the two p. 14 examples, not new oracles.[21]

1. If $\limsup a_n/B_n=\infty$, choose a deterministic subsequence along which the ratio tends to infinity. The outward-sign estimate gives a projected gap at least $(c/4)\min(1,c a_n)$ on successes. The probability of missing the next $r$ selected times given the past is at most $2^{-r}$ by iteration. Thus infinitely many successes occur almost surely and their ratios to $B_{n+1}$ diverge. This upgrades an expectation argument on this subclass, not on all sequences with unbounded $na_n$.
2. Even the quadratic can cover slow schedules. Suppose the steps are bounded and along some $n\to\infty$ the strict prefix $A_n=\sum_{i<n}a_i\le C\log(1/B_n)$ with fixed $C>0$. Take $c$ small enough that every $ca_i\le1/2$ and $2cC\le1/4$. Write $P_n=\prod_{i<n}(1-ca_i)$. Along these indices $P_n\ge\exp(-2c A_n)\ge B_n^{1/4}$. Projection is inactive by convex combination. Unrolling gives

$$
 z_n/P_n=1-\sum_{i<n}(ca_i/P_{i+1})\epsilon_i.
$$

For infinitely many positive steps, fix any $r$ positive coefficients. Condition on all signs except those $r$. The event $\Delta_n\le mB_n$ puts this sum in an interval of length at most $2\sqrt{8m/c}\,B_n^{1/4}$ on the chosen subsequence. Eventually this is less than twice the smallest of the fixed coefficients. Thus the sets of plus signs giving a hit form an antichain: strict inclusion moves the sum by more than the interval width. A uniformly permuted chain of subsets meets at most one such set; a set of size $s$ is met with probability $1/\binom rs$. The conditional hit probability is therefore at most $2^{-r}\binom r{\lfloor r/2\rfloor}\to0$ (for even $r=2j$ this ratio is $\prod_{i=1}^j(1-1/(2i))$). First take the subsequence limit superior, then let $r$ grow. Hence the probability of **eventually** staying below $mB_n$ is zero, with no independence between iterates needed. Intersect over integers $m$; $c$ was fixed without them. For finitely many positive steps take $c$ still smaller so $2c\sum_i a_i<1/2$; the total possible motion leaves $z_n>1/2$.

In particular all $a_n=O(1/n)$ are covered by this rescaling: divergent mass forces $L_n\le\sqrt n$ infinitely often (otherwise compare with $n^{-3/2}$), so $\log(1/B_n)\ge (\log n)/8$ there. The antichain argument is a deduction here, **not** a statement of JNN. It checks a stronger reading than simply dismissing their expectation branch. Neither subclass covers the schedule in §4.

## 3. KS: a common bound, not a common trajectory

**Statement.** In v3, §3 Definition 1 p. 3 and Theorem 3 and Remark 4 p. 4, steps $\eta_0,\eta_1,\dots$ are nonnegative and fixed. A single deterministic bound must dominate every expected gap at every time, over convex objectives, bounded closed convex domains of diameter at most $D$, starts and admissible responses (second moment bounded by $G^2$). The statement conditions on the current point, whereas the upper proof p. 5 uses the past. We use only the deterministic lower examples and the deterministic form of the suffix calculation. For them both conditioning requirements hold. No such bound can be $o(DG\sqrt{\log(t)/t})$, even for GD.[22] For the worst-case curve this gives some positive multiple at arbitrarily late times, allowing an approximate maximizing problem **after** each time is picked. It gives neither an unbounded multiplier at that scale nor a lower bound at $B_{t+1}$, since $\sqrt{\log(t)/t}=o(B_{t+1})$. Their $t$ updates correspond to our state $x_{t+1}$.

**Where the choices enter.** Normalize as in §5 pp. 6–9 to $G=1$, $D=2$. The examples are deterministic after a subgradient rule is specified; there is no confidence parameter or rare event.[22]

1. Lemma 6 p. 6: choose $\epsilon$ small and slope $\epsilon/\sum_{j<t-1}\eta_j$ on the central piece of an interval objective. The initialization is $\epsilon$; arrival at zero immediately before the selected step allows the subgradient $-1$ and projection to $\min(1,\eta_{t-1})$. Letting $\epsilon$ decrease gives the bound on the curve. If the last step is zero the bound is trivial; with zero earlier sum one can start at zero on the limiting absolute value and take $-1$ at the last update. These choices do not arrange repeated arrivals on one trajectory.
2. Lemma 7 p. 7: with $H_t=\sum_{j<t}\eta_j\ge1/2$, the witness is $x^2/(4H_t)$ on $[-1,1]$, from 1. The iterate is $\prod_{j<t}(1-\eta_j/(2H_t))\ge e^{-1}$. The curvature changes with $H_t$; if $H_t\to\infty$ its pointwise limit is flat. **Exception:** for a finite total take a single $H\ge\max(1/2,\sum_j\eta_j)$ instead. Every prefix has the same lower product bound. This works directly on the first coordinate of the unit square, continuing quadratically defined values outside $[-1,1]$ by endpoint tangents; the deterministic response is bounded by one. Thus a fixed witness does follow here, including the zero schedule. Compare also p. 8 footnote 2 for a small total.
3. Lemma 8 pp. 7–8 and Appendix A Lemma 9 pp. 12–15: fix the interval of updates $[u,v]$, its mass $S$, and $\delta>0$ bounding its steps. For **each** $u<t\le v+1$, take $T=t$, $b_j=b=1/(2\sqrt{1+\delta S})$ and $a'_j=b\eta_j/(2(\delta+\sum_{k=j}^{t-1}\eta_k))$ on $u\le j<t$, both zero otherwise. The unit ball is in $\mathbb R^{T+1}$, start zero; the objective is the maximum of the linear forms with slopes $v_i=\sum_{j<i} a'_j e_{j+1}-b_i e_{i+1}$. Each slope has norm at most one by Lemma 9(i),(iii). Both dimension and earlier coefficients can change with the terminal index. Equation (8) p. 15 sums inequalities for the **guarantee**, weighted by $\eta_{t-1}$, not realized gaps of one problem. Equations (4)–(5) p. 8 and the contradiction on p. 9 then compare interval totals with Lemma 7; no compatibility is introduced.

**Forward check of (6)–(8).** At state $s\le T$, coordinate $j+1$ for $j<s$ is $b_j\eta_j-a'_j\sum_{k=j+1}^{s-1}\eta_k$, between half and all of $b_j\eta_j$; later coordinates vanish. Their squared norm sums to at most $1/4$ by (ii), so projection does not change the update. All $v_i$ with $i\ge s$ maximize at this state; earlier forms omit nonnegative terms and subtract a nonnegative term. Choosing $v_s$ therefore propagates the formula. Since zero is feasible, the gap at $T$ is at least $\sum_{j<T}a'_j b_j\eta_j/2$, giving (8). This checks the strongest finite-horizon reading subject to two details.[22]

* The minimum-index tie rule on pp. 12–13 need not pick $v_s$ when coefficients vanish. For $u=v=1$, $\eta_0=0,\eta_1=1,\eta_2=0$, $\delta=1,T=2$, we have $v_0=0$, $b_1^2=1/8$, $a'_1=b_1/4$. Minimum index at zero returns zero forever, while choosing $v_1$ at step 1 gives gap $1/32$, above the $1/64$ bound. The latter time-indexed choice is legal in Definition 1. It fixes the finite proof, not the prefix problem.
* Lemma 9(iv) p. 12 prints a sum through $T$; p. 14 verifies through $t-1$. Only updates through $T-1$ affect the evaluated state. Use the weaker condition just checked directly, or zero the unused step for that calculation. A prefix ending later with another positive step changes $a'_j$ even on the same interval when $\eta_j>0$. Matching by padding vectors with zeros does not fix this.

## 4. One schedule separates both families

Fix $a_n=n^{-2/3}$, independently of $L$. Its prefix grows as $n^{1/3}$, while $\log(1/B_n)=O(\log n)$ and $a_n/B_n\to0$. The following are **upper checks on the proposed witnesses**, not a new lower construction.

**Deterministic projected responses.** For any fixed finite diameter $D$ and subgradient bound $G$, the suffix argument of KS Theorem 5, p. 5 (2)–(3), works without their particular steps.[22] Fix evaluation index $t$, $h=\lceil t/2\rceil$, $S_k=\sum_{j=k}^t a_j$, $A_k=\sum_{j=k}^t a_j f(x_j)/S_k$. For $k\ge h$, $a_t\le a_k\le2a_t$. The projected square summed against $z$ gives

$$
 2\sum_{j=k}^t a_j(f(x_j)-f(z))\le\|x_k-z\|^2+2G^2 a_t S_k.
$$

Use a minimizer for $k=h$, obtaining $A_h-f_*\le D^2/(2S_h)+G^2 a_t$. Use $z=x_k$ for each $h\le k<t$ to get
$A_{k+1}-A_k=a_k(A_k-f(x_k))/S_{k+1}\le 2G^2a_t/(t-k)$.
Telescoping to $A_t=f(x_t)$ yields $O(t^{-1/3}+t^{-2/3}\log t)=o(B_t)$. This is uniform even over dimensions and terminal-time choices with fixed bounds. It is not a pathwise bound for noisy updates.

**JNN bounded stochastic responses.** In the active coordinate let $y_n$ be displacement from the minimizer. In both signed examples $y_n\mathbb E_n g_n\ge\lambda y_n^2$ for a fixed $\lambda>0$ and $|g_n|\le G$ for a fixed $G$ (absorb any fixed positive rescaling into $g_n$). Projection cannot increase absolute displacement compared to the tentative update. Expand $y^{16}$ at $y=y_n$, with $a=a_n\le1$. The linear term has conditional expectation at most $-16\lambda a|y|^{16}$; the remainder is bounded by $C(a^2|y|^{14}+a^{16})$ using the second derivative along the segment. Substituting $v=|y|/\sqrt a$ and bounding $Cv^{14}-8\lambda v^{16}$ above absorbs the first remainder term. Thus, for $M_n=\mathbb E|y_n|^{16}$,

$$
 M_{n+1}\le (1-8\lambda a_n)M_n+C' a_n^9.
$$

Then $M_n\le K a_n^8$ on a tail: start late enough for a nonnegative coefficient and $a_{n+1}^8/a_n^8\ge1-4\lambda a_n$ (the loss is $O(1/n)$). Take $K$ to cover the initial moment and $C'/(4\lambda)$; substitution proves induction. For each fixed $\varepsilon>0$ the probability of $|y_n|>\varepsilon n^{-1/4}$ is at most $K\varepsilon^{-16}n^{-4/3}$. Summability and intersection over $\varepsilon=1/j$ give $|y_n|=o(n^{-1/4})$ almost surely. Lipschitz continuity on the interval transfers this to the actual gap. Constants can depend on the fixed example. Only the active coordinate needs strong convexity. This moment proof also works for bounded responses and strong convexity in higher dimension by expanding the sixteenth power of the norm; the scalar calculation suffices here.

**Decision.** Even a choice between these families made with full knowledge of this schedule fails. The first missing inference is a large enough recurring gap for the remaining schedules in JNN, and a compatible fixed instance at a larger scale in KS. Taking the common worst-case bound does not repair either. For this very schedule $(a_n/B_n)^2$ divided by $1/(nL_n)$ equals $n^{1/6}\sqrt{L_n}$, so divergent mass puts it in the [infinite-energy branch](divergent-necessity-audit.md) of the manuscript (also for its admissible divergent enlargement). That branch uses a different, not uniformly bounded, response mechanism. Our moment calculation cannot be used with only two moments. Nor does this prove unbounded noise is necessary on *all* convex problems.

Credit JNN for a fixed-instance recurrence mechanism and KS for a sharp dimension-free anytime comparison. The [existing joint implication](fixed-law-frontier.md) via other ingredients still makes the manuscript a short synthesis. The reverse implication does not follow either: lower gaps for general conditional oracles need not be realized in strong convexity with bounded responses or by deterministic GD. A different transfer using their ideas, a changed edition or an explicit earlier characterization could change attribution. These checks do not rule those out.

## Sources

[3] https://proceedings.mlr.press/v99/jain19a/jain19a.pdf
[20] https://arxiv.org/pdf/2612.41420v1
[21] https://arxiv.org/pdf/1904.12443v2
[22] https://arxiv.org/pdf/2604.13870v3
[23] https://arxiv.org/pdf/1904.12443v1
[24] https://arxiv.org/pdf/2604.13870v1
[25] https://arxiv.org/pdf/2604.13870v2
[31] https://www.prateekjain.org/publications/all_papers/JainNN19.pdf
