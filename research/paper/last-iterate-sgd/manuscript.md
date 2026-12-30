# A Sharp Summability Criterion for Almost-Sure Last-Iterate Convergence of Projected SGD

Anonymous manuscript

## Abstract

Which rates can one guarantee almost surely for the last objective gap $\Delta_n=f(x_n)-\min_D f$ of projected stochastic subgradient descent? We use Euclidean projection onto $D=[0,1]^2$ from $x_1=(1,0)$ and a globally convex, 1-Lipschitz objective on $\mathbb R^2$. The oracle sees the current step and iterate; conditional on the history up to that query, its response has mean in $\partial f(x_n)$ and raw second moment at most two. For a positive finite nondecreasing sequence $L_n$ with $L_n/n$ eventually nonincreasing to zero, set $B_n=(L_n/n)^{1/4}$. There exists a deterministic horizon-free sequence of finite nonnegative steps giving $\Delta_n=o(B_n)$ almost surely on every such instance exactly when $\sum_{n\ge1}1/(nL_n)<\infty$. The criterion is unchanged for almost-sure $O(B_n)$, with a separate probability-one event for each instance; when the series converges, $a_n=1/(nB_n)$ gives the little-o guarantee. When it diverges, for every admissible deterministic schedule there is a fixed instance, chosen before any draws, with $\limsup_n\Delta_n/B_n=+\infty$ almost surely. The proof also rules out one schedule for all attainable targets: for each schedule we can choose both a profile with convergent series and a fixed instance before any draws so that the same infinite limsup holds almost surely. We use the distance and lower-bound estimates of Ou, Paudice and Wang, a stopped distance to a sublevel set, and weighted bounds for cumulative steps obtainable from a discrete Hardy inequality.[1][20]

## 1. Which targets can be met?

**I1.** An optimization run can enter a low sublevel set and leave it again. Finding a good point in each block does not by itself control the point returned when the run stops at an arbitrary late index. There is a similar distinction for lower bounds: changing the objective at each index does not show recurrent large errors on a single run. We ask which shrinking targets can be met along the whole tail when one must specify the steps before seeing the problem.

**I2.** Ou, Paudice and Wang (OPW) [1, Definition 2.2 and following discussion, Theorems 4.1–4.2, Appendix E] already give almost-sure infinite normalized limsup, not just failure of little-o. Their nonsmooth lower example on $[-1,1]\times[-2,2]$ from $(0,2)$ precedes the choice of any finite nonnegative predictable policy; its scales are $n^{-1/4}\log(e+n)^{-p}$ for $p>0$. Their upper result for convex objectives with an attained constrained minimum and a conditionally second-moment bounded subgradient oracle uses deterministic steps and gives little-o at $(n+t_0)^{-1/4}\log(n+t_0)^{1/2+\eta}$ for each $\eta>0$ with suitable shift. In their lower proof, (E.11) and the ensuing projected shocks suffice even without the log factor on one branch. On the other, (E.13) gives a lower bound on the gap times the fourth root of time equal to a shrinking squared radius divided by four; (E.2) amplifies this by the log power. That bound alone cannot set $p=0$.

**I3.** We give a synthesis for the square and deterministic schedules. It identifies the boundary for whole profiles rather than only a polynomial exponent and shows why the order of target and schedule matters. For example, at $B_n=n^{-1/4}(\log n)^q$ from $n=2$ on, $q\ge0$, take $L_n=(\log n)^{4q}$ there and $L_1=L_2$. The ratio condition holds eventually by differentiation. By the integral test the series below converges exactly for $q>1/4$: even big-O fails as a class guarantee at equality, whereas little-o is possible at $q=3/8$. Neither conclusion follows just by comparing the scales in I2. Conversely, our schedule-dependent witnesses do not give OPW's instance-first policy result.

**I4.** We use OPW's squared-distance estimate for projection and their distinction between shock and movement regimes [1]. We combine this estimate with post-entry control in the spirit of the path maxima of Zhou et al. [91,94]. When the mass diverges but the normalized step energy is finite, a two-weight Hardy test [20] selects slow prefixes; translated slopes from the finite-list Huber comparison of Condat and Richtárik [44] realize them together. The schedule-dependence conclusion is a consequence of reweighting the same estimate. We do not claim separate new mechanisms for these steps. In particular, the sufficiency direction also admits a short deduction from the proof estimates in [1, Lemmas B.3, B.5–B.7] by keeping the old proximal point at the next smoothing parameter.

**I5.** Could one instead sum the failure probabilities of a last-point tail bound? Eldowa and Paudice [148, Theorem 2] take two tail estimates as inputs; the stronger noise conditions of their Corollary 3 are not the decisive restriction. Their steps on a single run must be $\eta/\sqrt t$ for one constant $\eta>0$. On the square below take $f(u,v)=u$, $G_t=(1-Z_t,0)$, where independently $Z_t$ takes each sign of $\sqrt t$ with probability $1/(2t)$ and is otherwise zero. The conditional mean is $(1,0)$ and the raw second moment is two. For $t\ge4$ the positive sign forces $\Delta_{t+1}\ge\min(1,\eta/2)$ even after projection. Thus any vanishing bounds for all late outputs require nonsummable failure probabilities on those steps. This rules out that direct conversion, not other schedules.

## 2. Model and results

**M.** Use Euclidean norm, $D=[0,1]^2$, $x_1=(1,0)$, $f:\mathbb R^2\to\mathbb R$ convex and globally 1-Lipschitz, $f_*=\min_D f$ (attained by compactness), and $\Delta_k=f(x_k)-f_*$. For an infinite deterministic sequence of finite $a_k\ge0$ use
$$
x_{k+1}=\Pi_D(x_k-a_kG_k),\qquad
\mathbb E_k G_k\in\partial f(x_k),\qquad \mathbb E_k\|G_k\|^2\le2.
$$
Here $\Pi$ denotes nearest-point projection; $\partial$ uses global supporting planes. The pre-response filtration $\mathcal F_k$ includes $x_k,a_k$; $G_k$ is $\mathcal F_{k+1}$-measurable and both moment conditions hold almost surely given $\mathcal F_k$ ($\mathbb E_k$). An instance fixes the objective and oracle protocol before any draws. The protocol may use time and this history; samples need not be independent or identically distributed. Compare [1, (2.1), Assumption 6].

**T1 (criterion).** For $n\ge1$ let $0<L_n<\infty$ be nondecreasing with $L_n/n$ eventually nonincreasing to zero. Write
$$
B_n=(L_n/n)^{1/4},\qquad M(L)=\sum_{n\ge1}\frac{1}{nL_n}.
$$
The following are equivalent: $M(L)<\infty$; some horizon-free schedule depending only on $L$ gives $\Delta_n=o(B_n)$ almost surely on each instance; some such schedule gives $\Delta_n=O(B_n)$ almost surely on each instance. Events are per instance and eventual constants and starting indices may be random. For finite mass take $a_k=1/(kB_k)$. If $M(L)=\infty$, for every schedule there is one fixed instance with
$$
\Pr\left(\limsup_{n\to\infty}\Delta_n/B_n=+\infty\right)=1. \tag{1}
$$

**T2 (no common schedule).** For every schedule there exist a profile as in T1 with $M(L)<\infty$ and one fixed instance such that (1) holds. Both are chosen before sampling. In particular, allowing a different almost-sure event and big-O constant for every target and instance does not make a universal schedule possible.

## 3. Finite mass: from entry to the last iterate

**U1. Descent.** Fix the proposed steps and an arbitrary instance. For any $\mathcal F_k$-measurable $z\in D$, nonexpansiveness, expansion before projection and the support inequality give
$$
\begin{aligned}
\mathbb E_k\|x_{k+1}-z\|^2
&\le \|x_k-z\|^2-2a_k\langle\mathbb E_k G_k,x_k-z\rangle+a_k^2\mathbb E_k\|G_k\|^2\\
&\le \|x_k-z\|^2-2a_k(f(x_k)-f(z))+2a_k^2 .
\end{aligned} \tag{2}
$$
Bounded geometry and the raw moment bound give integrability. At a fixed minimizer this is the calculation of [1, (4.1)–(4.3)]. Sum expectations, drop the nonnegative final square and use monotone convergence:
$$
2\mathbb E\sum_k a_k\Delta_k\le 2+2\sum_k a_k^2<\infty,
\qquad a_k^2=k^{-3/2}/\sqrt{L_k}\le k^{-3/2}/\sqrt{L_1}.
$$
Thus the nonnegative weighted sum is finite almost surely.

**U2. Entry.** Fix $\epsilon>0$. For each sufficiently large dyadic integer $N$ put $b=\epsilon B_N$, $C=\{z\in D:f(z)\le f_*+b\}$. Let $\tau$ be the first $k\in[N,2N)$ with $x_k\in C$, or infinity. Missing costs at least $\epsilon\sum_{k=N}^{2N-1}1/k\ge\epsilon/2$ in U1 since $B_k\le B_N$. The weighted tail tends to zero almost surely, so eventually every such block has an entry.

**U3. Comparator.** Zhou et al. give a pointwise coupling bound, define a setwise coupling and control separate maxima of signed and quadratic errors around a minimizer [91, Lemma 3.2, Definition 3.3 and proof of Theorem 5.2, (5.5), (5.8)]. Their late-start display [94, (5.15)] compares to a minimizer, not to an objective sublevel; [94, (6.13)] contrasts eager projection with lazy descent. We use eager projection and change the comparator in (2) at every update. The nonempty closed convex set $C$ stays fixed in the block. Write $z_k=\Pi_C x_k$ and $V_k=\|x_k-z_k\|^2$. Continuity makes $z_k$ measurable at the query. Inside $C$ it equals $x_k$; outside, $f(z_k)<f(x_k)$. Testing the next distance at the old $z_k$ gives
$$
\mathbb E_k V_{k+1}\le \mathbb E_k\|x_{k+1}-z_k\|^2\le V_k+2a_k^2. \tag{3}
$$

**U4. Exit.** Let $\sigma$ be the first $k$ from $\tau$ through $4N$ with $V_k\ge b^2$, infinity if no entry or no crossing. The indicator $I_k=\mathbf1_{\{\tau\le k<\sigma\}}$ is known at $k$. With entry, the active increments telescope from zero to the full crossing value or to $V_{4N}$ if there is no crossing; without entry they sum to zero. Thus
$$
b^2\Pr(\sigma<\infty)\le\mathbb E\sum_{k=N}^{4N-1}I_k(V_{k+1}-V_k)\le2\sum_{k=N}^{4N-1}a_k^2 . \tag{4}
$$
This charges the update causing exit, without conditioning on future entry or bounding the size of a realized oracle response.

**U5. Coverage.** Each update belongs to at most two such dyadic windows. Since $B_N\ge B_k$ there, the sum of exit probabilities over late $N$ is at most $4\epsilon^{-2}\sum_k a_k^2/B_k^2=4\epsilon^{-2}M(L)<\infty$. By Borel–Cantelli and U2, eventually for all $2N\le k<4N$,
$$
\Delta_k\le b+\|x_k-z_k\|\le2b,\qquad B_k\ge (N/k)^{1/4}B_N\ge B_N/\sqrt2,
$$
by Lipschitz continuity and monotonicity of $L$, respectively. These intervals cover the tail. Intersecting events for $\epsilon=1/j$, $j\ge1$, proves little-o and hence big-O for the chosen instance.

## 4. Necessary movement and recurrent errors

**L1. Two tests.** Fix the profile and the entire schedule and put
$$
A_n=\sum_{k<n}a_k,\qquad E=\sum_{k\ge1}(a_k/B_k)^2,\qquad H=\max\{1,\sup_k a_k\}.
$$
OPW [1, (E.4)–(E.13)] split on $\sum\sqrt{k}\,a_k^2$ and bound cumulative movement in the finite case. We instead prove (1) whenever either $E=\infty$ or both $H<\infty$ and $\liminf_n B_n A_n=0$. These tests do not require a mass assumption.

**L2. Shocks.** Suppose $E=\infty$. Adapt the symmetric noise and projection argument [1, (E.4)–(E.9), (E.11)] to $f(t,u)=t$ with response $(Y_k,0)$. OPW also use a negative shock on $[0,1]$ and intersect over integer levels in their smooth example [1, pp. 9–10, “Control of the noisy coordinate”]. Here we sample the level itself. Return $Y_k=1$ when $a_k=0$. Otherwise draw a positive integer mark $m$ with probability $2^{-m}$ and set $d=1+mB_k/a_k$. Given the mark take $Y_k=1-d,1+d$ each with probability $1/(2d^2)$ and $Y_k=1$ otherwise. Use fresh independent draws across times with history generated by the past. Even conditional on the mark the mean is 1 and the raw second moment is $1+d^2/d^2=2$ (at a zero step the moment is 1). The loss is globally convex and 1-Lipschitz with minimum zero on $D$.

For fixed $m$, the joint probability of that mark and the minus outcome is at least
$$
\frac{2^{-m}}{2(1+m)^2}\min\{1,(a_k/B_k)^2\},
$$
by comparing $a_k/B_k$ with 1. The truncated series diverges, since either infinitely many terms are at least one before truncation or only finitely many change. Independence and Borel–Cantelli give recurrence for every $m$ simultaneously by countable intersection. At such a hit the first coordinate gains $mB_k$ before clipping, so eventually
$$
\Delta_{k+1}/B_{k+1}\ge \min\{1/B_k,m\}.
$$
Here the old coordinate is nonnegative and $B_{k+1}\le B_k$. As $B_k\to0$, this proves (1) with one law, not a different law for every multiplier.

**L3. Bounded steps with slow prefixes.** Suppose $H<\infty$ and $\liminf B_n A_n=0$. If $S=\sum_k a_k<\infty$, use $f(t,u)=t/(2+2S)$ with its exact gradient. The total displacement is less than $1/2$, so the gap stays bounded away from zero. Otherwise set $r_j=2^{-j}$, $j\ge1$. Choose strictly increasing $n_j$ with $s_j=A_{n_j}$ and
$$
(4s_j+2H)B_{n_j}\le r_j^2/j. \tag{5}
$$
This is possible along a subsequence on which both $A_n B_n$ and $B_n$ vanish.

**L4. One objective.** In their discussion of the smooth lower construction, which credits Grimmer and Shen for the uniform-variance case, Condat and Richtárik [44, (4), (34), paragraph after (45)] describe an initial-distance Huber coordinate for one list: at curvature $\ell$, distance $R$ and total step $s$ its threshold is $R/(1+2\ell s)$ and contribution $R^2/(4s+2/\ell)$. Use $\ell=1/H$, $R=r_j$, $s=s_j$. Translate the positive half of each slope to start at $r_j$, and take their supremum:
$$
\lambda_j=\frac{r_j}{H+2s_j},\qquad h(t)=\sup_{j\ge1}\min\{\lambda_j,(t-r_j)_+/H\},\qquad f(t,u)=\int_0^t h(v)\,dv . \tag{6}
$$
The common slope bound implies $h$ is $1/H$-Lipschitz; it is nondecreasing, zero for nonpositive inputs and bounded by 1. Thus this single convex globally 1-Lipschitz objective has minimum zero on $D$ and the legal exact gradient $(h(t),0)$.

**L5. Simultaneous comparison.** For fixed $j$, $h\le\lambda_j$ throughout $[0,2r_j]$: earlier ramps have not started, and later caps are smaller since $s_j$ is nondecreasing. Each update $T_k(t)=t-a_k h(t)$ preserves order by $a_k\le H$, fixes zero, and satisfies $T_k(t)\le t$, so clipping is inactive on $[0,1]$. The comparison points $y_k=2r_j-\lambda_j A_k$, $k\le n_j$, lie in $[r_j+H\lambda_j,2r_j]$ since $r_j=(H+2s_j)\lambda_j$. Starting at $1\ge y_1$, the actual first coordinate stays above or equal to $y_k$ by $T_k(y_k)\ge y_{k+1}$ for $k<n_j$. Integrating just ramp $j$ up to $y_{n_j}$ yields
$$
\Delta_{n_j}\ge\lambda_j(r_j-s_j\lambda_j)-H\lambda_j^2/2
= r_j\lambda_j/2 = r_j^2/(2H+4s_j)\ge jB_{n_j}.
$$
All these comparisons hold on one trajectory. This proves the second test in L1.

**L6. Prefix estimate.** For the link to mass we need
$$
\sum_n\frac{(B_n A_n)^2}{n L_n}=\sum_n\frac{A_n^2}{n^{3/2}\sqrt{L_n}}\le16 E . \tag{7}
$$
Finiteness for finite $E$ follows from the discrete Hardy inequality [20, (1.3), (1.5), Theorem 1(i), Remark 1(i)*], at the endpoint credited there to Bennett. At $p=q=s=2$ take $u_n=n^{-3/2}/\sqrt{L_n}$, $v_n=1/B_n^2$. The test product $(\sum_{n\ge N}u_n)(\sum_{k\le N}1/v_k)$ is bounded by $(3/\sqrt{NL_N})(2\sqrt{NL_N})$ by monotonicity and integral comparison. The printed prefix includes $a_n$, so it dominates our nonnegative strict prefix.

For the displayed constant, Cauchy–Schwarz and $\sum_{k<n}k^{-3/4}\le4n^{1/4}$ give $A_n^2\le4n^{1/4}\sum_{k<n}k^{3/4}a_k^2$. Interchange nonnegative sums and use $L_n\ge L_k$ and $\sum_{n>k}n^{-5/4}\le4k^{-1/4}$ to obtain (7). If $E<\infty$, then $a_k\le\sqrt E B_k$ gives $H<\infty$. At divergent mass (7) forces $\liminf B_n A_n=0$, since a positive eventual lower bound makes the left side infinite. L2 or L3–L5 now gives (1), excluding even almost-sure big-O. This completes T1.

## 5. Why a schedule must depend on the profile

**D1. Pilot.** Fix the schedule first. With natural logarithms take $L_n^0=\log n\,(\log\log n)^2$ for $n\ge16$, constant at its value at 16 earlier. This is positive and nondecreasing; $L_n^0/n$ tends to zero and eventually decreases since its log derivative with respect to $\log n$ tends to $-1$. The mass is finite by integrating with $v=\log\log n$, giving a tail integral of $v^{-2}$. If $E$ at $B_n^0=(L_n^0/n)^{1/4}$ is infinite, L2 gives T2 at this pilot.

**D2. Transfer.** Otherwise $H<\infty$ and (7) at the pilot gives
$$
\sum_{n\ge16}\frac{[(\log n/n)^{1/4}A_n]^2}{n\log n\log\log n}<\infty .
$$
The weights alone have divergent sum by the same substitution with $v^{-1}$. Hence the bracket has liminf zero. Choose strictly increasing $N_j\ge16$ with
$$
D_j=(j^2\log N_j/N_j)^{1/4}\le 1/j,\qquad D_j A_{N_j}\le1/j.
$$
For each fixed $j$ the first quantity tends to zero as the candidate index grows and the second is $\sqrt j$ times the bracket there.

**D3. One new target.** Define all terms together by
$$
1/L_n=\sup_{j\ge1}\frac{\min\{1,N_j/n\}}{j^2\log N_j} .
$$
This reciprocal is positive, bounded and nonincreasing. Multiplication by $n$ gives a nondecreasing sequence with values at $N_j$ at least $D_j^{-4}\to\infty$, so $L_n/n$ decreases weakly to zero. Bounding the supremum by a sum, the $j$th term costs at most $(2+\log N_j)/(j^2\log N_j)$ in mass: use $\sum_{n\le N}1/n\le1+\log N$ and $N\sum_{n>N}n^{-2}\le1$. Thus the new mass is finite. Since $B_{N_j}\le D_j$, we have $\liminf B_n A_n=0$. Apply L3–L5 with this profile and the original bounded steps, without transferring any energy assumption to the new profile. This proves T2.

## 6. Scope

**S.** The schedule may depend on the entire prescribed profile but not on a stopping horizon or on the instance. A zero schedule and schedules with intervening zeros are included. The upper proof controls the last point under conditional moments, not a confidence bound or a claim about all instances on one event. The lower law may use time and the step; our argument does not impose stationary sampling or treat feedback policies. The profile restriction matters to the proof both for coverage in U5 and for the weighted comparison in L6. We make no conclusion for arbitrary shrinking sequences.

## References

[1] Weiming Ou, Andrea Paudice and Xiao Wang. Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD. arXiv:2611.24151v1. https://arxiv.org/pdf/2611.24151v1

[20] Christopher A. Okpoti, Lars-Erik Persson and Anna Wedestig. Scales of Weight Characterizations for Discrete Hardy and Carleman Type Inequalities. DiVA 1004536. https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf

[44] Laurent Condat and Peter Richtárik. Exact Last-Iterate Bounds and Optimal Stepsizes for Proximal Stochastic Gradient Descent. arXiv:2611.32428v1. https://arxiv.org/pdf/2611.32428v1

[91,94] Zhengyuan Zhou, Panayotis Mertikopoulos, Nicholas Bambos, Stephen Boyd and Peter W. Glynn. On the Convergence of Mirror Descent Beyond Stochastic Convex Programming. Two copies of one work, cited separately because the displays differ: [91] https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf and [94] https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf

[148] Khaled Eldowa and Andrea Paudice. General Tail Bounds for Non-Smooth Stochastic Mirror Descent. AISTATS 2024, PMLR 238. https://proceedings.mlr.press/v238/eldowa24a/eldowa24a.pdf
