# AS04: the price of travel on one block · 31 December 2026

[Decision](../experiments/square-integrated-anonymous-proof-audit.md#review-adaptive-sgd) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

D6: AS04 Can indistinguishable convex continuations force a uniform one-block tradeoff between progress and normalized step energy for predictable policies?

Yes, for **each** continuation separately. The obstruction is travel from the common starting point, not a demonstrated cost of learning which continuation is present.

Write $L_k=\log(e+k)$, $B_k=(L_k/k)^{1/4}$, $c=10^{-6}$, $q=c/L_N$, $E=\sum_{k=N}^{2N-1}(a_k/B_k)^2$. For every sufficiently large integer $N$, fix either scaled loss and its sign kernel below before any draws, even before choosing the policy. For every permitted predictable policy and every common exterior history $h$ leaving $x_N=(1,0)$ after zero steps, under the conditional continuation law,

$$\Pr_i\{\Delta_i(x_{2N})>B_N\ \text{or}\ E>q\mid h\}\ \ge\ 1-\frac{1}{8649\sqrt{N L_N}}\ >\ \tfrac14,\qquad i=L,R.$$

Here $\Delta_i=F_i-\min_D F_i$, $D=[0,1]^2$. This holds pointwise for a block started with the specified history and fresh innovations, hence almost surely as a conditional inequality under any admissible prefix law. It includes the learner's remaining private randomness. No common null set over all policies is needed. Conversely, the **same deterministic steps** attain $E=\Theta(1/L_N)$ and terminal success probability tending to one in either world. The constants differ from the tested cap. This is an informal one-block proof with a separate self-check, not an infinite-run statement.

1. **Instance and information.** From research/proofs/hidden-interval.md:5–15, with $l=1/4,r=3/4$, set
   $$F_i(u,v)=64B_N f_i(u),\quad f_L=\max\{l-u,u-r,(u-r)/2\},\quad f_R=\max\{l-u,u-r,(l-u)/2\}.$$
   Let $m_i(u)$ be $64B_N$ times the slope of the first maximizing affine term in that order. For $64B_N<1$ these global maxima of affine functions are convex and the scaled losses are at most 1-Lipschitz. At each query use a fresh uniform to return $(S_k,0)$, $S_k\in\{-1,1\}$, with positive-sign probability $(1+m_i(u_k))/2$. Given the pre-reply field $\mathcal F_k$ containing the iterate, past and finite nonnegative committed step, the mean is an active global subgradient and the raw squared norm is one. This includes zero steps and both walls. Only past responses, iterates, time, target and independent private randomness are available for the step. Euclidean projection gives $u_{k+1}=\Pi_{[0,1]}(u_k-a_kS_k)$ and $v_k=0$. The original vertical noise is not retained. Shared private tapes and uniforms couple both histories through the first interior query and its step, not necessarily its reply: the exterior slopes are $-1,+1$ before scaling, including the respective ties.

2. **Necessary travel.** Intersecting the active faces gives horizontal minimizers $z_L=5/12,z_R=7/12$ with unscaled minimum $-1/6$. The closed terminal targets are respectively $[77/192,43/96]$ and $[53/96,115/192]$ in the first coordinate. In particular both require passing $u\le r$; even on a wall the gap is $(32/3)B_N$. Let $Y_t=1-u_t$ and $d=1-r=1/4$. It suffices to bound any visit to $Y_t\ge d$ before exceeding the budget, including at $t=2N$. This relaxed event includes overshooting the entire hidden interval.

3. **Cauchy benchmark.** $B_k$ decreases since $\log(e+x)>x/(e+x)$. Put $\mu=64B_N$. For any steps of energy at most $q$,
   $$\sum a_k^2\le B_N^2q=:V=\frac{c}{\sqrt{NL_N}},\qquad \mu\sum a_k\le\mu\sqrt{NV}=64\sqrt c=8/125=:b.$$
   More generally, mean-only travel is at most $64\sqrt{L_N E}$ by projection and Cauchy–Schwarz. Reaching the near wall with mean responses would require $E\ge 1/(65536 L_N)$. This is not a pathwise bound for random signs: total signed travel can exceed its drift, and projection at the start can discard outward increments.

4. **Stop before overspend, not after seeing the sign.** Define $C_t=\sum_{N\le j<t}(a_j/B_j)^2$, $w_k=a_k\mathbf1\{C_{k+1}\le q\}$. Despite its index, $C_{k+1}$ is known before reply $k$. The weights retain exactly a prefix up to the first unaffordable step and satisfy the two bounds in step 3 on every path, without any moment assumption on the original steps. The centered sums
   $$M_t=\sum_{N\le k<t}w_k(S_k-m_i(u_k))$$
   are martingale sums with conditional variance increments at most $w_k^2$. For any $s>0$, stop on the first $|M_t|\ge s$ or at $2N$. Expanding the stopped square, cross terms vanish by pre-reply measurability and the expected sum of conditional variances given $h$ is at most $V$. Thus $\Pr(\max_t|M_t|\ge s\mid h)\le V/s^2$. We have not conditioned on the budget event, the future steps or the last projection time.

5. **Reflection and arbitrary probes.** On each affordable prefix ending at $t$, $Y_{k+1}=\Pi_{[0,1]}(Y_k+w_kS_k)$. Dropping the upper cap and inducting from zero bounds $Y_t$ by $\max_{N\le j\le t}\sum_{k=j}^{t-1}w_kS_k$ (empty suffix included). The drift of every such suffix is at most $b$; its centered part is $M_t-M_j$. Thus on all affordable prefixes simultaneously $Y_t\le b+2\max_j|M_j|$. Reaching $d$ requires $s=(d-b)/2=93/1000$ in step 4. This gives the claimed complement bound $V/s^2$. An unaffordable jump already triggers the energy alternative; a zero-step probe has zero weight, not zero information about a future policy choice. Neither a lucky stopping rule nor repeated resets at the wall evade the maximum.

   The same argument conditional at any in-block pre-reply stopping time $j$ with $C_j\le q$ bounds a further increase of $Y$ by $D$ on an affordable prefix with probability at most $4V_j/(D-b_j)^2$ for $D>b_j$, where $V_j=B_j^2(q-C_j)$ and $b_j=\mu\sqrt{(2N-j)V_j}$. Indeed the suffix maximum now includes the initial $Y_j$ on the full suffix; adding $Y_j\ge0$ to all suffixes dominates it. This is residual control after any probes or movements, not the same fixed failure probability after conditioning on already having arrived.

6. **Matching actual last iterate.** After the prescribed zero prefix take $a_k=1/(16 k B_k)$ on the block. This uses neither label nor minimizer nor current sign. Since $L_N\le L_k\le 2L_N$ there,
   $$\frac{1}{1024L_N}\le E=\frac1{256}\sum_{k=N}^{2N-1}\frac1{kL_k}\le\frac{1}{256L_N},\qquad \sum a_k^2\le\frac1{256\sqrt{NL_N}}.$$
   For analysis only, start $p_N=1$ and set $p_{k+1}=\Pi_{[0,1]}(p_k-a_k m_i(p_k))$. Strictly to either side of $z_i$ the slope points downhill under subtraction, with magnitude between $32B_N$ and $64B_N$. The proposed inward move is at least $32B_N/(16 k B_k)\ge1/N$ and at most $4/N$ since $kB_k$ increases. Outside distance $4/N$ this reduces distance by at least $1/N$; inside, even a tie or overshoot stays within $4/N$. Hence $|p_{2N}-z_i|\le4/N$.

   To check the noisy terminal query rather than an average, use monotonicity of the selected subgradient: $(u-p)(m_i(u)-m_i(p))\ge0$ by adding the two supporting inequalities. Nonexpansiveness and the conditional square expansion then give
   $$\mathbb E_k (u_{k+1}-p_{k+1})^2\le (u_k-p_k)^2-2a_k(u_k-p_k)(m_i(u_k)-m_i(p_k))+4a_k^2\le (u_k-p_k)^2+4a_k^2.$$
   Here $|S_k-m_i(p_k)|\le2$. For $N\ge512$ the reference error is at most $1/128$. Conditional Markov on the squared tracking error gives probability at most $256/\sqrt{NL_N}$ of error above $1/128$. Otherwise $|u_{2N}-z_i|\le1/64$, sufficient by the scaled Lipschitz bound. In particular success is at least $3/4$ for all sufficiently large $N$, uniformly in $h$. This supplies cheap entry and completion at the movement order, not at the frozen small constant.

## What this does not cost

This uses the [AS01 faces](hidden-interval.md) but does not need ignorance of the label for the bound: even an informed learner moving by these projected updates faces it. Cheap entry in a different constant regime is not a disproof. Compare [AS03](marked-recurrence.md) and Ou, Paudice and Wang, arXiv:2611.24151v1 §4 and Appendix E: a persistent instance and a divergent energy event on that same law are not supplied by these horizon-indexed experiments. Scaling changes the objective and the exterior mean, and the common zero prefix cannot be assumed anew at later times. No feedback separation, deterministic-core credit or infinite-horizon consequence.
