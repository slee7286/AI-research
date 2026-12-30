# What the published slow-flow example gives for discrete steps

30 December 2026 · ICML D1 · [Decision](../experiments/published-discrete-clock-credit.md) · [Edition checks](../experiments/published-discrete-clock-credit-sources.json)

**Use the chapter for the continuous construction.** It fixes important displays in the preprint. Its discrete section does not transfer that construction to a prescribed sequence of steps. The finite-energy branch of [Theorem 1](../paper/last-iterate-sgd/README.md) remains a short joint deduction, not a separate claim to originality. Even a slow flow sampled at the desired times can correspond to a discrete iteration that is already stationary (§4).

## 1. Which result changed?

The publisher PDF of Siegel and Wojtowytsch (SW), *Explorations in the Mathematics of Data Science* (2024), opens on printed p. 233 with DOI `10.1007/978-3-031-66497-7_10` and ends on p. 279.[60]
The [receipt](../experiments/published-discrete-clock-credit-sources.json) records the match to the publisher metadata and DOI registration. The mathematical comparison below is to the pages themselves, not the abstract or a metadata match.

**Realization.** Compare arXiv:2310.17610v1, Lemma 2.7 (pp. 8–9), with §2.4, Lemma 7 (pp. 246–249).[18][60]
Use only the strictly decreasing case on nonnegative time, with convex $C^2$ energy $g$ tending to zero, $|g'(0)|$ finite and speed $q=\sqrt{-g'}>0$ of finite integral. Let $z(t)=\int_t^\infty q(s)\,ds$. The chapter specifies a convex $C^1$ potential, starts the flow at $X=z(0)$ and sets $F(z(t))=g(t)$.[60]
This is one trajectory, not a fresh objective for each time.

In v1 p. 9 the display defining $X$ has lower limit $t$, the final curvature display uses distance traveled rather than remaining distance, and the last path and energy identities use the inverse and inconsistent signs.[18]
In print p. 248 the length defining $X$ starts at zero, the curvature is evaluated at the remaining length, and p. 249 gives the path $z(t)$ and energy derivative $g'(t)$.[60]
Use the final identities, not every intermediate sign: p. 248 still has a minus in front of the substituted square-root term in the penultimate simplification.[60]
Directly, $z'=-q$, so $F'(z)=q$, $F''(z)=-q'/q=-g''/(2g')$, and $(F\circ z)'=-q^2$. There is no inverse in the trajectory. The inverse maps position to time. The printed quadratic extension to the negative half-line has unbounded slope; it is not a global Lipschitz extension.[60]

**Choice of scales.** Example 2 (pp. 251–252) retains Example 2.9 (v1 p. 11): given an increasing multiplier $u$ diverging to infinity, choose radii with $\sum_j u(R_j)^{-1/3}<\infty$ and superpose speeds of height $u(R_j)^{-1/3}/R_j$ up to $2R_j$.[60][18]
This gives a finite-length profile with $\limsup_t t u(t) g(t)=\infty$. Both versions mention smooth variants.[60][18]
The freedom to pick sparse radii is already there. The issue is choosing them from a prescribed step sequence while controlling the **size** of the spatial curvature. Infinite differentiability of an energy curve alone supplies no bound relative to the largest step.

**Discrete comparison.** The introduction separates the flow result from the summability extension (p. 235, items 3–4).[60]
In §3.1 Lemma 11 and Corollary 4 (pp. 255–257), as in v1 Lemma 3.1 and Corollary 3.2 (pp. 13–14), gradient descent on a smooth convex function uses a fixed positive step below twice the reciprocal gradient Lipschitz constant.[60][18]
The lemma upper-bounds the sum of gaps. The corollary concerns decay and a lower limit; the subsequent finite-length strengthening is posed as a conjecture, not a construction.[60]
The single-step distance estimate on p. 256 can be used before summation, but bounds motion toward the optimum in the wrong direction for the slow-path comparison. Section 3.2, Lemma 12 (pp. 257–259) bounds expected gaps with multiplicative noise.[60]
Setting noise to zero does not reverse the inequality. Nor can one positive constant step have the finite normalized energy below when $B_n\to0$.

## 2. Which indices can be slow?

Take finite positive nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero. Set $B_n=(L_n/n)^{1/4}$ and $w_n=1/(nL_n)$, with $\sum_n w_n=\infty$. Fix **any** deterministic horizon-free sequence of finite nonnegative steps $a_k$ with $E=\sum_k(a_k/B_k)^2<\infty$. Write $S_n=\sum_{k<n}a_k$ and $M=\max(1,\sup_k a_k)<\infty$ since $a_k\le\sqrt E B_k$ and $B$ is bounded.

We seek one globally convex 1-Lipschitz objective and one deterministic global subgradient selection chosen now, before play. Project onto the unit square from $(1,0)$ and write $\Delta_n$ for the actual gap at the iterate **before** update $n$. If $S_\infty<\infty$, use $f(y,v)=y/(2+2S_\infty)$ with its constant gradient. Then $y_n\ge1/2$ and $\Delta_n/B_n\to\infty$. This includes all-zero steps.

Otherwise we need arbitrarily late small products $B_n S_n$. This input comes from the weighted Hardy inequality, not the flow example. Okpoti, Persson and Wedestig (1.3), (1.5), (1.9), pp. 237–238 and Theorem 1(i), Remark 1(i)*, pp. 239–241, give the inclusive test with $p=q=s=2$ and norm at most $2A_2$.[20]
Use input weight $B_k^{-2}$ and output weight $w_n B_n^2$. By monotonicity of $L$ and integral comparison,

$$
 A_2^2=\sup_N\Big(\sum_{k\le N}B_k^2\Big)\Big(\sum_{n\ge N}w_nB_n^2\Big)
 \le\sup_N 2\sqrt{NL_N}\,\frac{3}{\sqrt{NL_N}}\le6.
$$

The strict prefix is no larger than the inclusive prefix, so $\sum_n w_n(B_n S_n)^2\le24E$. Divergent mass gives $\liminf_n B_n S_n=0$. Thus, for $p_j=2^{-j}$ we can choose increasing indices $n_j$ and strictly increasing radii

$$
 R_j=2S_{n_j}\ge2M,\qquad 2e^2 R_j j B_{n_j}\le p_j^2.
$$

Require each new prefix to exceed the preceding one before imposing the small-product test. This still leaves a whole tail to search, even with long runs of zero steps. The radii diverge because $S_n\to\infty$. Linear interpolation through $u(R_j)=p_j^{-3}$ with a positive increasing initial segment now fits the published example. Picking arbitrary radii first would not justify this schedule constraint.

## 3. What transfers the path?

Use the [smooth specialization](sparse-clock-priority.md#2-prescribe-a-smooth-energy-curve) rather than the rectangular cutoffs:

$$
 q(t)=\sum_j \frac{p_j}{R_j}e^{-t/R_j},\quad
 z(t)=\int_t^\infty q(s)\,ds,\quad g(t)=\int_t^\infty q(s)^2\,ds.
$$

The sum of the $p_j$ is one. Hence $z(0)=1$, $z\downarrow0$ and $0<q\le K=1/(2M)$. Each derivative series of order $r$ is dominated by the summable sequence $p_j K^{r+1}$. Termwise $0\le -q'\le Kq$. In particular $g'=-q^2$, $g''\ge0$ and $g\le qz$, so the continuous construction applies. By §1 the resulting derivative $h=F'$ has $0\le h'\le K$ on the interior. Set $F(0)=h(0)=0$: $g/z\le q\to0$ verifies the derivative and continuity at zero. Continue by the tangent above 1 and reflect evenly across zero. The derivative stays nondecreasing and bounded by $K$ in magnitude. Thus $f(y,v)=F(y)$ is globally convex and 1-Lipschitz. In either branch the deterministic gradient is measurable, globally valid and has squared norm at most one, within the raw second-moment bound of two.

**Discrete step.** Ou, Paudice and Wang (OPW), Lemma B.9, p. 21 (B.13), applies with upper endpoint 1, slope bound $K$ and step $a_k$, since $h$ is nondecreasing, positive away from zero on $(0,1]$, and $a_kK\le1/2$.[1][52]
For $y^+=y-a_kh(y)$ it gives

$$
 y/2\le y^+\le y,\qquad C(y^+)-C(y)\le2a_k,\qquad
 C(y)=\int_y^1\frac{ds}{h(s)}.
$$

Indeed $h(y)\le Ky$ and $h(y^+)\ge(1-a_kK)h(y)$. This covers a zero step and the largest finite early step. Projection never changes this update and the second coordinate stays zero. The clock is decreasing, $C(z(t))=t$ by substitution, and $C(y_n)\le2S_n$. Therefore $y_n\ge z(2S_n)$. Only now do we get a lower bound on the loss: keeping just the $j$-th squared term in $g$ gives

$$
 \Delta_{n_j}\ge g(R_j)\ge\frac{p_j^2}{2e^2R_j}\ge j B_{n_j}.
$$

All thresholds hold on the same deterministic trajectory. This is infinite normalized limsup with probability one. OPW supplies the clock comparison, not the choice of times or the objective values there.

## 4. Reverse check and a failed shortcut

Start with the demand $\Delta_{n_j}\ge j B_{n_j}$. For this construction it suffices to have the one-term bound above and $y_n\ge z(2S_n)$. Check the latter without $C$. The update map is increasing on the unit interval. For $0\le a\le M$ the speed bound gives $q(t+s)\ge(1-sK)q(t)$ for $0\le s\le2a$ (integrate $-q'\le Kq$ and use monotonicity). Thus

$$
 z(t)-z(t+2a)\ge(2a-2Ka^2)q(t)\ge a q(t).
$$

Apply the update first at $z(t)$ and then use order preservation. Induction from $z(0)=1$ proves the comparison. The one-term requirement reduces to the small-product threshold in §2. Independently, in $\sum_{n\le N}w_n B_n S_n$ the coefficient of $a_k/B_k$ is at most $B_k L_k^{-3/4}\sum_{n>k}n^{-5/4}\le4\sqrt{w_k}$. Cauchy–Schwarz bounds the weighted average by $4\sqrt{E/\sum_{n\le N}w_n}\to0$. Thus one can fix every radius before the first update; there is no horizon-dependent retuning.

**Why not just sample a slow flow?** Keep the smooth objective in §3 fixed and change only the first step to $1/h(1)$. This is finite, at least $2M$, and preserves finite energy and unbounded total steps. Write $d=1/h(1)-a_1>0$. At all later indices the strict clock increases by the same $d$. Since each $R_j\ge2M$,

$$
 q(t+2d)\ge e^{-d/M}q(t),\qquad g(t+2d)\ge e^{-2d/M}g(t).
$$

The sampled flow still has infinite normalized limsup at the shifted times $2(S_{n_j}+d)$. But the first discrete update lands exactly at zero and all subsequent gaps vanish. This defeats automatic transfer, **not** the theorem: for the altered schedule one may choose the profile again, using its new maximum step. No objective here is required to defeat every schedule.

**Credit decision.** The chapter explicitly supplies inversion, curvature identity and the sparse continuous construction. The multiplier choice is an immediate specialization *after* selecting times. The weight estimate, curvature control relative to all steps, bounded-slope extension and one-sided discrete comparison are separate inputs. They combine briefly; this does not establish that any particular technique is necessary or that the combination is new. Written level 2, two checks by the same integrator, no machine or outside audit.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[18] https://arxiv.org/pdf/2310.17610v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[52] https://arxiv.org/html/2611.24151v1
[60] https://link.springer.com/content/pdf/10.1007/978-3-031-66497-7_10.pdf
