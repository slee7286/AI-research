# One hard instance for a law of step sizes

28 December 2026 · ICML D6 · [trial](../experiments/law-selected-sparse-clocks.md) · [primary checks](../experiments/law-selected-sparse-clocks-sources.json) · [manuscript](../paper/last-iterate-sgd/README.md). Written proof, level 2. Not a priority claim, formal verification or independent human review.

## 1. The order of choice

Fix finite positive nondecreasing $L_n$ such that $B_n=(L_n/n)^{1/4}$ is eventually nonincreasing to zero. Suppose $w_n=1/(nL_n)$ has divergent sum. For **every** Borel probability law $\mu$ on $[0,\infty)^{\mathbb N}$ there is **one** instance on $D=[0,1]^2$ such that

$$
 \Pr_{\mu\otimes P}\left(\limsup_{n\to\infty}\frac{\Delta_n}{B_n}=+\infty\right)=1,
 \qquad \Delta_n=f(x_n)-\min_D f.
$$

Here the instance, chosen from $L,\mu$ before either draw, consists of a convex globally 1-Lipschitz objective on the plane and a fixed response kernel. The learner privately samples the entire horizon-free schedule $a$ at time zero. Its finite nonnegative coordinates can be arbitrarily dependent, but the draw is independent of the oracle's fresh innovations (law $P$). From $x_1=(1,0)$ take $x_{k+1}=\Pi_D(x_k-a_kG_k)$ with Euclidean projection. Given pre-response history, the mean response must belong to $\partial f(x_k)$ globally and its raw second moment must be at most two. Our kernel uses only $k,x_k,a_k$.

For a check on the quantifiers, mix the zero schedule and $a_k=B_k$ with equal probabilities. The two possible energies below are zero and infinity. Building an instance for each draw and then averaging the conclusions does not prove the claim. Instead we construct two coordinates that operate **on every round of the same run**.

## 2. Select slow times before drawing the schedule

Write $S_n=\sum_{k<n}a_k$ (empty at one), $E=\sum_{k\ge1}(a_k/B_k)^2$. Both are measurable as limits of finite sums. For every schedule,

$$
 \sum_n w_n(B_n S_n)^2\le 24 E. \tag{1}
$$

Indeed, use the inclusive-prefix Hardy test of Okpoti, Persson and Wedestig, printed pp. 237–241 (1.3), (1.5), (1.9), (2.1), Theorem 1(i), Remark 1(i)*, endpoint $p=q=s=2$ credited there to Bennett.[3] The input weight is $B_k^{-2}$ and output weight $u_n=w_n B_n^2=n^{-3/2}/\sqrt{L_n}$. For each $N$,

$$
 \sum_{k\le N} B_k^2\le 2\sqrt{NL_N},\qquad
 \sum_{n\ge N}u_n\le 3/\sqrt{NL_N}.
$$

These follow by monotonicity of $L$ and integral comparison, including the term at $N$. The operator norm is at most $2\sqrt6$; nonnegative steps let us drop the last term in each prefix. No monotonicity of $B$ on its initial segment is needed.

Put $\delta_j=2^{-4j}$, $j\ge1$, and $A_{n,j}=\{E\le j,\ B_nS_n>\delta_j\}$. Integrating (1) on $\{E\le j\}$ and applying Tonelli gives

$$
 \sum_n w_n\mu(A_{n,j})\le 24j\delta_j^{-2}=24j2^{8j}. \tag{2}
$$

No expectation of the untruncated energy is needed. Since every tail has infinite mass there are arbitrarily late deterministic $n$ with $\mu(A_{n,j})\le2^{-j}$. Choose the first such $n_j>n_{j-1}$ also satisfying

$$
 T_j:=\delta_j/B_{n_j}\ge\max\{j,T_{j-1}+1\},\qquad n_0=T_0=0.
$$

The extra condition holds on a whole tail since $B_n\to0$, even with long plateaus. Thus $B_{n_j}\le\delta_j$ and we never inflate a previously chosen clock ceiling. The first Borel–Cantelli lemma, followed by eventual inclusion in $\{E\le j\}$ of each path of finite energy, gives

$$
 \text{for }\mu\text{-almost every }a:\qquad E<\infty\ \Longrightarrow\ S_{n_j}\le T_j\text{ eventually}. \tag{3}
$$

**Independent finite-block check.** Cauchy–Schwarz gives $S_n^2\le4n^{1/4}\sum_{k<n}k^{3/4}a_k^2$ by summing $k^{-3/4}$. Multiply by $u_n$ and sum up to any finite endpoint. For each $k$, $\sum_{n>k} n^{-5/4}/\sqrt{L_n}\le4k^{-1/4}/\sqrt{L_k}$. Thus the finite sum is at most $16\sum_k a_k^2\sqrt{k/L_k}=16E$. Past both cutoffs take a finite block with mass $W>24j2^{9j}$. The expectation of $\sum_{n\text{ in block}}w_n\mathbf1_{A_{n,j}}/W$ is at most $16j2^{8j}/W<2^{-j}$. The minimum of the **probabilities** on that block suffices; the minimizer must not be chosen from a sampled trajectory. This also proves the selection without the imported inequality.

## 3. Make one horizontal profile

A boundary minimum with a deterministic positive slope at the starting point is unsafe. For example, let $a_1$ have unbounded support and all later steps be zero. For any such fixed slope a large step projects the horizontal coordinate straight to the minimum with positive probability. A realized upper bound on steps cannot be used to design the profile. We instead put the minimum at the interior coordinate $1/2$ and use the no-hit device of Ou, Paudice and Wang (OPW), Appendix E, pp. 35–36 (E.4)–(E.7).[2]

Use the [exponential version](sparse-clock-priority.md) of the remaining-length inversion and sparse speeds of Siegel and Wojtowytsch, Lemma 2.7 pp. 8–9 and Example 2.9 p. 11.[4] For $t\ge0$ let

$$
 R_j=4T_j,\qquad p_j=2^{-j-1},\qquad
 z(t)=\sum_{j\ge1}p_j e^{-t/R_j},\qquad
 q(t)=-z'(t)=\sum_{j\ge1}\frac{p_j}{R_j}e^{-t/R_j},\qquad
 g(t)=\int_t^\infty q(s)^2\,ds.
$$

Since $R_j\ge4$ and $\sum p_j=1/2$, the series and its first two derivatives converge uniformly. We have $0<q\le1/8$, $0\le-q'\le q/4$. By dominated convergence $z$ decreases strictly from $1/2$ to zero and $q\to0$. Thus $z(t)=\int_t^\infty q$ and $g(t)\le q(t)z(t)$ is finite and tends to zero.

Define $F(z(t))=g(t)$ and $F(0)=0$. On $(0,1/2]$ its derivative $h$ satisfies $h(z(t))=q(t)$ and $h'(z(t))=-q'(t)/q(t)\in[0,1/4]$ (one-sided at the endpoint). The bound on $g/z$ gives $h(0)=0$ by right differentiation, and $h$ is continuous at zero and $1/4$-Lipschitz on the closed interval. Extend $F$ by its tangent past $1/2$ and reflect evenly across zero. This gives a convex $C^1$ function on the line with $|F'|\le1/8$. Keeping just the $j$th squared speed yields

$$
 g(R_j)\ge \frac{p_j^2}{2e^2R_j}=\frac{4^j}{32e^2}B_{n_j}\ge jB_{n_j}\qquad\text{eventually}. \tag{4}
$$

## 4. Fix the objective and response on both coordinates

Set $x_k=(u_k,v_k)$, $c=1/2$ and $f(u,v)=F(u-1/2)+cv$. Its constrained minimum is zero at $(1/2,0)$ and its squared Lipschitz constant is at most $1/64+1/4=17/64$. At each round draw independently a uniform $\xi_k$ on $[1/2,3/2]$, a mark $M_k$ with $P(M_k=m)=2^{-m}$ for integers $m\ge1$, a fair sign and a uniform $U_k$ on $[0,1]$. All rounds are independent of one another and the schedule. Use

$$
 G_k=(\xi_k F'(u_k-1/2),\ c+Z_k).
$$

For $a_k=0$ set $Z_k=0$. Otherwise, given mark $m$, put $A=2c+mB_{k+1}/a_k$ and let $Z_k$ be the signed amplitude $\pm A$ if $U_k\le\min(1,1/(2A^2))$, zero otherwise. This is the [marked shock transfer](attainable-rate-comparison.md#4-what-the-necessity-proof-actually-supplies) calibrated to the next gap. Neither coordinate reads the energy.

All maps are Borel, with the division defined only at positive steps. In the enlarged pre-response filtration generated by the private schedule and innovations strictly before $k$, $x_k,a_k$ are measurable and $G_k$ is measurable at the next round. Conditional on this history and even on the mark, symmetry gives zero mean and second moment at most $1/2$ for $Z_k$. Since $\mathbb E\xi_k=1$, $\mathbb E\xi_k^2=13/12$, the conditional mean of $G_k$ is $\nabla f(x_k)$ and

$$
 \mathbb E_k\|G_k\|^2\le\frac{13}{12\cdot64}+\frac14+\frac12=\frac{589}{768}<2.
$$

The same statements hold by the tower property for the observed pre-response history including the current step and iterate. Enlargement is for analysis only. The distribution of the response does not require access to the seed or future steps.

## 5. Finite energy: restart the clock, not the iterate

Let $y_k=|u_k-1/2|$. Almost surely $y_k>0$ at **every** finite time. Indeed $y_1=1/2$. Given a nonzero distance, a zero step preserves it; a positive step would need a single exact value of the atomless $\xi_k$ to hit the center since $h(y_k)>0$. Projection cannot map any other value to the center. Induct and take a countable union of null events. Projection on the square is coordinatewise, so vertical shocks do not affect this argument.

Work pathwise on this event and (3), with $E<\infty$. Then $a_k\to0$. Take any finite $\tau$ after which, including $\tau$, $a_k\le1$; we never condition on $\tau$. With $\epsilon_k=\xi_k a_k\le3/2$ and $h(y)\le y/4$, the unprojected update preserves side and stays in the interval:

$$
 y_{k+1}=y_k-\epsilon_k h(y_k)\in[y_k/2,y_k].
$$

For $C(y)=\int_y^{1/2}ds/h(s)$, $C(z(t))=t$ by substitution. As in OPW Lemma B.9, p. 21 (B.13), $h(y_{k+1})\ge(1-\epsilon_k/4)h(y_k)\ge h(y_k)/2$, so the clock increment is at most $2\epsilon_k\le3a_k$.[2] Thus eventually

$$
 C(y_{n_j})\le C(y_\tau)+3 S_{n_j}\le C(y_\tau)+3T_j\le R_j.
$$

The initial clock is finite, though it need not be bounded uniformly over paths. Since $T_j\to\infty$, (4) gives $\Delta_{n_j}\ge F(y_{n_j})\ge g(R_j)\ge j B_{n_j}$ eventually. This includes bounded total movement and arbitrarily large early steps.

**Independent transfer check.** For $0\le\epsilon\le3/2$ the Euler map $y\mapsto y-\epsilon h(y)$ is nondecreasing. The speed bound gives $q(t+s)\ge e^{-s/4}q(t)$ and hence

$$
 z(t)-z(t+2\epsilon)\ge4(1-e^{-\epsilon/2})q(t)\ge\epsilon q(t),
$$

using the chord of $1-e^{-x}$ on $[0,1]$. Starting at $t=C(y_\tau)$, induction gives $y_n\ge z(t+2\sum_{\tau\le k<n}\epsilon_k)$ for $n\ge\tau$, the same bound without summing discrete clock increments.

## 6. Infinite energy: force arbitrarily large normalized gaps

Fix any exogenous schedule with $E=\infty$ for the analysis. For each fixed $m$, consider the event of mark $m$, activation and negative sign. At a positive step its probability is $2^{-m}/(4A^2)$ since $A\ge1$. At zero it is zero. Eventually $B_{k+1}\le B_k$, so in both cases the probability is at least

$$
 \frac{2^{-m}}{4(1+m)^2}\min\{1,(a_k/B_k)^2\}.
$$

Indeed for $r=a_k/B_k>0$, $A\le1+m/r\le(1+m)\max(1,1/r)$. The truncated sum diverges: either infinitely many terms reach one or the tail is unchanged. For this fixed schedule the designated events use independent innovations, not the iterates. The probability of missing all hits from $N$ to $K$ is at most the exponential of minus the sum of their probabilities, tending to zero. Take the countable intersection over $N$ and $m$.

At a hit, the **unprojected** upward increment is $a_k(A-c)=c a_k+mB_{k+1}$. Hence $v_{k+1}\ge\min(1,mB_{k+1})$. The projected **position**, not necessarily the displacement from $v_k$, is bounded below: at $v_k=1$ the displacement could be zero. The position is what the objective requires. For each fixed $m$ we obtain $\Delta_{k+1}/B_{k+1}\ge cm$ infinitely often since $B_{k+1}\to0$. This proves infinite limsup.

## 7. Joint event, scope and attribution

The limsup event is measurable by the recursion and countable tests. For $\mu$-almost every finite-energy schedule (3) holds, and the no-hit induction works with that schedule fixed. For every infinite-energy schedule §6 applies. Integrating these probability-one sections on the product space proves §1. No independence between the two energy cases or between the selection exceptions was assumed. The same instance therefore defeats both atoms of the initial two-point mixture. More generally, assigning positive mass to each member of any specified countable family gives one instance hard for each member; one may even couple their innovations and intersect countably many events. This says nothing about all schedules at once, or each exceptional draw of an atomless law.

When mass is finite the deterministic schedule in [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion) is a point mass. Hence existence of a private law attaining almost-sure big-O on every instance, existence for little-o, and summability are equivalent. A finite random eventual constant cannot coexist with infinite limsup. The logarithmic threshold is unchanged. For feedback policies the step law may itself depend on the instance, and fixing the steps may destroy innovation independence. This is not a feedback or stationary sample-loss theorem.

**Credit.** OPW v1 (2.1), Definition 2.1 pp. 3–4 and Assumption 6, Theorem 4.1 p. 10 give a different and in policy order stronger lower statement: one instance on $[-1,1]\times[-2,2]$ before all finite nonnegative predictable policies, at $k^{-1/4}/\log^p(e+k)$ for $p>0$.[2] Appendix E (E.4)–(E.7) already pairs a current-step shock with continuous slope noise, conditional raw bound $49/48$ and no exact hit. Its (E.10)–(E.13), pp. 37–38 split at $\sum\sqrt{k}a_k^2$, restart the clock and prove infinite limsup at those scales.[2] That normalization does not give the present one. Relative to the deterministic deduction, the first additional implication is (2)–(3): selecting from a truncated **measure** fixes the times before any draw. The rest combines inherited mechanisms at those times and the target scale. Whether the combination already appears or is a short consequence of other results remains open.

## Sources

[2] https://arxiv.org/pdf/2611.24151v1
[3] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[4] https://arxiv.org/pdf/2310.17610v1
