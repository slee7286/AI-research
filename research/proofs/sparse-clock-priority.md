# One convex objective for all the slow times

28 December 2026 · ICML D1 · [preregistration](../experiments/sparse-clock-priority-audit.md) · [editions and searches](../experiments/sparse-clock-priority-audit-sources.json). Written proof, level 2. This is an attribution test for the finite-energy branch of [Theorem 1](../paper/last-iterate-sgd/README.md), not an independent review of the whole paper.

**Decision.** The branch follows by a short combination of a two-weight Hardy test, the finite-length construction of Siegel and Wojtowytsch (SW) and the exact discrete clock estimate of Ou, Paudice and Wang (OPW). The connecting choice is to smooth the sparse speed profile with exponentials whose time scales dominate every step. This controls the spatial Lipschitz constant of the gradient, which finite path length alone would not do. Credit the consequence to the combination; do not claim an independently new slow-convergence theorem. None of the three statements says this verbatim.

## 1. Claim and clock selection

Fix a positive finite nondecreasing sequence $L_n$ with $L_n/n$ eventually nonincreasing to zero. Put $B_n=(L_n/n)^{1/4}$ and $w_n=1/(nL_n)$; suppose $\sum_n w_n=\infty$. Fix any infinite deterministic sequence of finite nonnegative steps with $E=\sum_k(a_k/B_k)^2<\infty$. Write $S_n=\sum_{1\le k<n}a_k$ and $M=\max(1,\sup_k a_k)$, finite since $a_k\le\sqrt E B_k$ and $B$ is bounded.

We will choose **one** convex globally 1-Lipschitz objective on $\mathbb R^2$ and deterministic oracle, after these choices and before iteration. For projected SGD on $[0,1]^2$ from $(1,0)$ we will have $\Delta_{n_j}\ge j B_{n_j}$ at increasing times on this same instance. Here $\Delta_n$ is the actual objective gap at the pre-update iterate $x_n$. No common objective across schedules is asserted.

**Hardy input.** Okpoti, Persson and Wedestig, printed pp. 237–238 (1.3), (1.5), (1.9), pp. 239–241 (2.1), Theorem 1(i) and Remark 1(i)*, give the inclusive-prefix test at $s=p=q=2$ with norm at most $2A_2$; they credit Bennett.[3]
For nonnegative input $a_k$, use $v_k=B_k^{-2}$ and $u_n=w_n B_n^2=n^{-3/2}L_n^{-1/2}$. At every $N\ge1$,

$$
 \sum_{k\le N}v_k^{-1}\le 2\sqrt{NL_N},\qquad
 \sum_{n\ge N}u_n\le \frac{3}{\sqrt{NL_N}}.
$$

Indeed bound $L$ by $L_N$ on the respective sides, sum $k^{-1/2}$ from 1, and include the term at $N$ before bounding the remaining tail by an integral. Thus $A_2^2\le6$, and

$$
 \sum_n w_n (B_n S_n)^2\le\sum_n u_n(S_n+a_n)^2\le24 E.
$$

There is no shift of the output weight. Divergent mass forces $\liminf B_n S_n=0$: a positive lower bound on any tail contradicts finiteness. This is not pointwise decay. Only positivity, global monotonicity of $L$ and decay of $B$ are used here; ties and initial irregularity of $B$ are harmless.

**Bounded clock.** If $S_\infty<\infty$, use $f(y,v)=cy$, $c=1/(2+2S_\infty)$ and its constant gradient. Then $y_n=1-cS_n\ge1/2$ and $\Delta_n\ge c/2$. Select increasing $n_j$ by decay of $B$; the gap requirement and both smallness requirements below hold eventually for each fixed $j$. This includes all-zero steps. The minimum here and below is over the square.

**Unbounded clock.** For $j=1,2,\ldots$ choose increasing $n_j$ with

$$
 S_{n_j}\ge M,\qquad S_{n_j}>S_{n_{j-1}}\ (j>1),\qquad
 B_{n_j}\le 2^{-4j},\qquad B_{n_j} S_{n_j}\le 2^{-4j}/(4e^2).
$$

The first three tests hold on a whole tail once earlier choices are fixed, and the last holds arbitrarily late. Take $R_j=2S_{n_j}$ and $p_j=2^{-j}$. These clocks are strictly increasing and unbounded, even when some steps vanish. No realized trajectory enters the selection.

## 2. Prescribe a smooth energy curve

SW v1, Lemma 2.7 and its proof pp. 8–9, realize decreasing convex energies by inverting the remaining length $\int_t^\infty\sqrt{-g'}$; Example 2.9 p. 11 superposes rectangular speeds on sparse scales.[42]
Use the **construction**, not an inference that an arbitrary integrable target can be interpolated. In that example one can interpolate an increasing multiplier with values $p_j^{-3}$ at $R_j$ (positive initial segment and linear between successive knots); the summability condition is then $\sum p_j=1$ and the speed coefficients are $p_j/R_j$. A discontinuous rectangular sum does not directly supply the smoothness we need. Replace its cutoffs by exponential tails:

$$
 q(t)=\sum_{j\ge1}\frac{p_j}{R_j}e^{-t/R_j},\quad
 z(t)=\int_t^\infty q(s)\,ds,\quad g(t)=\int_t^\infty q(s)^2\,ds,\qquad t\ge0.
$$

Each differentiated series of order $r\ge0$ is uniformly dominated termwise by $p_j/(2M)^{r+1}$. Thus $0<q\le K=1/(2M)$ and $0\le -q'\le K q$. Nonnegative integration gives $z(t)=\sum p_j e^{-t/R_j}$, $z(0)=1$ and $z(t)\downarrow0$. In particular $g\le Kz$, $g'=-q^2$, $g''=-2qq'\ge0$, $|g'(0)|<\infty$ and $\int_0^\infty\sqrt{-g'}=1$. These verify the smooth finite-length hypotheses and zero limit directly. One term of the speed suffices for each lower bound:

$$
 g(R_j)\ge \frac{p_j^2}{R_j^2}\int_{R_j}^\infty e^{-2s/R_j}\,ds
 =\frac{4^{-j}}{4e^2 S_{n_j}}\ge 4^j B_{n_j}\ge j B_{n_j}.
$$

**Spatial profile.** On $(0,1]$ set $F(z(t))=g(t)$ and $F(0)=0$. Since $z'=-q<0$, differentiation gives

$$
 h(z(t)):=F'(z(t))=q(t),\qquad h'(z(t))=-q'(t)/q(t)\in[0,K].
$$

At zero $g(t)/z(t)\le q(t)\to0$ by monotonicity, so $h(0)=0$ and the Lipschitz estimate extends by continuity. Use the tangent line at 1 above 1 and even reflection on the negative side. The extended derivative is nondecreasing, continuous and bounded in magnitude by $K$; across zero use $h(y)\le Ky$ for $y\ge0$. Thus $F$ is convex, globally $K$-Lipschitz and has $K$-Lipschitz derivative. Reflection avoids importing the unbounded slope of the quadratic extension on SW p. 9.[42]
For clarity, the path is $z(t)$, not its inverse; the inverse takes a position to time, and $dF(z(t))/dt=-q(t)^2$. These identities follow from the defining integral, so no inverse or sign convention in the last display of that proof is needed.

## 3. Exact discrete transfer

Set $f(y,v)=F(y)$ and return $(F'(y),0)$. In both clock cases the oracle is a deterministic Borel function, hence measurable at the pre-update point with conditional mean a global subgradient and conditional raw second moment at most $1\le2$. The second coordinate stays zero. In the unbounded case, $a_k K\le1/2$ even for early spikes. At $0<y\le1$ the next point $y^+=y-a_k h(y)$ lies in $[y/2,y]$; projection does nothing. This holds from the first round.

OPW v1 Lemma B.9, p. 21 (B.13), applies with upper endpoint 1, $K_0=K$ and $\epsilon=a_k$.[2]
Indeed $h(y^+)\ge(1-a_kK)h(y)\ge h(y)/2$, so the clock $C(y)=\int_y^1 ds/h(s)$ increases by at most $2a_k$, including zero steps. Since $C(z(t))=t$ by substitution, $C(y_n)\le 2S_n$ implies $y_n\ge z(2S_n)$. Therefore

$$
 \Delta_{n_j}=F(y_{n_j})\ge g(2S_{n_j})=g(R_j)\ge j B_{n_j}.
$$

All indices concern the **same deterministic trajectory**, so the limsup is infinite with probability one, not merely positive. This excludes any finite eventual random constant on this instance. There is no countable choice of different instances and no conditioning on future learner or oracle randomness.

## 4. Checks independent of the clock calculation

**Movement without Hardy.** At finite cutoff $N$, the coefficient of $a_k/B_k$ in $\sum_{n\le N} w_n B_n S_n$ is $B_k\sum_{k<n\le N}n^{-5/4} L_n^{-3/4}\le4\sqrt{w_k}$ by integration from $k$. Cauchy–Schwarz gives an average at most $4\sqrt{E/\sum_{n\le N}w_n}\to0$. This recovers arbitrarily late witnesses even with zero steps.

**Euler order without the inverse clock.** The update map $y\mapsto y-a_k h(y)$ is increasing on the unit interval because $a_k K\le1/2$. For $a=a_k>0$, $q(t+s)\ge e^{-s/(2M)}q(t)$ termwise. Hence

$$
 z(t)-z(t+2a)\ge 2M(1-e^{-a/M})q(t)\ge 2(1-e^{-1})a q(t)\ge a q(t),
$$

by concavity of $1-e^{-x}$ on $[0,1]$. Equality of both displacements holds at $a=0$. Inducting from $y_1=z(0)$ gives $y_n\ge z(2S_n)$ directly. This is a one-sided bound on the discrete path, not equality with a flow.

**Order of choices.** The [escaping schedule](criterion-implication.md#5-stronger-test-the-actual-hard-example-admits-an-escaping-schedule) is constructed *from* the given profile. Feeding a different schedule into §1 changes the allowed step cap and the selected clocks. Thus escape from the original OPW instance does not contradict the new statement, nor can the new statement be used to reverse the quantifiers. These checks are by the integrator, not a referee or a formal verification.

## 5. Which inferences were already available?

**OPW comparison.** The update and filtration agree in the relevant direction (v1 pp. 3–4, (2.1)). Theorem 4.1 under Assumption 6, p. 10, fixes the example before predictable policies. Its proof reaches infinite limsup against $n^{-1/4}/\log^p(e+n)$ for every $p>0$, not the present class of targets.[2]

| OPW v1, Appendix E pp. 35–38 [2] | Test against the control |
|---|---|
| §3.1 p. 7, Lemma B.10 (B.14)–(B.18) pp. 21–22; (E.1)–(E.3) | They prescribe $T_j=\lceil R_j^4\rceil$, the half-scaled kink plus flat potential on $[-1,1]\times[-2,2]$, start $(0,2)$. We cannot prescribe times independently of the schedule by §1. We use the unit square directly and need no kink in this branch. |
| (E.4)–(E.7), Lemma E.1 | After the step, fresh symmetric shocks and a continuous multiplier give the subgradient mean, raw second moment at most $49/48$ and no exact hit of the flat minimizer. Our deterministic profile instead guarantees no hit from round one by its slope bound. |
| Lemma E.2 (E.8), (E.9), (E.11) and Lemma B.1 | The accumulated divisor, two projected displacements and conditional recurrence serve the divergent **original energy** branch. They are not inputs to §3. This split need not agree with ours. |
| Lemma E.3 (E.10), p. 37 | Finite $\sum\sqrt{k}a_k^2$ gives $S_n=o(n^{1/4})$. Our hypothesis has weight $\sqrt{k/L_k}$ instead. Hardy gives selected times, not this estimate. |
| (E.12)–(E.13), p. 38 | After a random finite start, Lemma B.9 gives $H_2(w_N)\le H_2(w_\tau)+3S_N/2$; (E.10) beats the fixed clock levels and (E.2) gives logarithmic amplification. Retain B.9, not the prescribed times or logarithmic gain. §§2–3 put the gain into one profile. |

For example, take $L_k=1+\log k$, $N_j=2^{j^6}$, $a_k=k^{-3/4}$ on $N_j\le k<2N_j$ and zero elsewhere. The mass diverges by integration. The blocks are disjoint and each costs at most $1/\sqrt{1+\log N_j}$ in $E$, summable over $j$. Yet $S_{2N_j}/(2N_j)^{1/4}\ge1/2$. This invalidates **transplanting** (E.10), not OPW's lemma or their separate shock branch.

**Credit for the replacement.**

| Step | Cited input | Added here |
|---|---|---|
| Choose clocks | Discrete two-weight test [3] | Elementary weight bounds, domination of strict prefixes and subsequence choice; affine fallback for bounded total steps. |
| Select one speed | SW Example 2.9, p. 11 [42] | Use the selected clocks as scales. Replace the indicators of $(0,2R_j]$ by exponentials. This is the first profile-specific addition: it yields a bound on the logarithmic derivative even when successive scales are far apart. |
| Realize the gaps | SW Lemma 2.7, pp. 8–9 [42] | Verify hypotheses, differentiate in space and extend with bounded slope. SW's general smoothing remark is not being quoted as a bound on curvature, nor is its fixed-step upper estimate (Lemma 3.1, p. 13) a discrete lower bound. |
| Transfer to projected iterates | OPW Lemma B.9 (B.13), p. 21 [2] | Substitute the bounded steps and constructed gradient; compare at each selected index, not each horizon on a different trajectory. |

**Competing implication.** Li, Chen and Wang v1, Definitions 2.1–2.2 p. 3 and Theorems 2.3 p. 4 and 4.1 p. 6, address a different but important series frontier: unconstrained smooth convex optimization with a minimizer and centered conditionally norm-sub-Gaussian noise, a deterministic boundary proportional to $\min(1,h(n)/\sqrt n)$ at confidence $1-\alpha$ uniformly over problems and times, and a reciprocal-square dyadic test on their profiles.[43] The relevant bias argument (Lemma 4.3 p. 7, Appendix C.1 p. 22) uses $\lambda_n=\min(L_{\rm smooth},1/S_n)/2$ for positive elapsed step sum, otherwise $L_{\rm smooth}/2$, and transfers marginal validity to the limiting quadratic via Lemma C.3.[43] The curvature can vary with $n$. This does not by itself give one witness for infinitely many times. A full comparison with their frontier, rather than just this bias proof, remains open.

**Decision boundary.** Treat the finite-energy result as category 2 in the [matrix](../paper/last-iterate-sgd/attribution.md): a short deduction from earlier proofs with the explicit specializations above. The attribution survives even though the original example does not suffice. Keep the simpler staircase in the main proof. Reopen for an error in the weight test, smooth realization or discrete comparison, or a closer primary result. No claim of priority, independent certification or an implication for adaptive steps follows.

## Sources

[2] https://arxiv.org/pdf/2611.24151v1
[3] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[42] https://arxiv.org/pdf/2310.17610v1
[43] https://arxiv.org/pdf/2609.08537v1
