# A paid last-iterate endpoint for projected stochastic subgradient descent

## Theorem

Let $D=[0,1]^2$, $X_0=(1,0)$, and let $F:\mathbb R^2\to\mathbb R$ be convex and globally 1-Lipschitz in Euclidean norm. Write $S=\arg\min_D F$, $h=F-\min_D F$. At call $i$ write $x_i=X_{i-1}$ and commit a finite scalar $a_i\ge0$ using only the public past and, optionally, private randomness independent of the oracle innovations. An instance consists of $F$ and a fixed Borel reply kernel on public histories (states, steps and raw replies) and the current commitment. It cannot read hidden coins or future choices. With $\mathcal H_i$ the pre-reply information, including that commitment and the available learner randomness, write $E_i=\mathbb E[\cdot\mid\mathcal H_i]$. The reply $G_i$ is known by $\mathcal H_{i+1}$ and satisfies

$$g_i=E_iG_i\in\partial F(x_i),\qquad E_i\|G_i\|^2\le2.$$

The support inequality is global, not just on the square. Use only $x_{i+1}=X_i=\Pi_D(x_i-a_iG_i)$, without values, resets, modified gradients or extra samples. Every response costs one, including at zero. For $t\ge1$ let $R_t=t^{1/4}h(X_t)$.

1. There is a single deterministic horizon-free feedback rule $\pi_*$ such that for each admissible instance $I$, $\mathbb P_{I,\pi_*}(R_t\to0)=1$.
2. For every prescribed deterministic sequence $c_t>0$ with $c_t\to0$, there is one admissible $I_c$ such that for each predictable policy $\pi$ separately, $\mathbb P_{I_c,\pi}(\limsup_t R_t/c_t=+\infty)=1$.

In particular both limits hold together for the fixed pair $(I_c,\pi_*)$. There is no common event across policies or instances. The second assertion does not preclude instancewise little-o.

## Proof of 1

### 1. The rule and a finite invoice

Use $a_1=0$. On each dyadic block of calls $[M,2M)$, $M=2,4,8,\ldots$, store the actual anchor $x_M$ and put

$$b_M=M^{-1/4},\quad P=M/2,\quad m=\lceil M^{5/8}\rceil,\quad J=\lfloor P/m\rfloor,\quad t_l=M+P+lm\ (0\le l\le J),\quad \alpha_M=32/(Mb_M).$$

Take $P$ zero-step probes and open iff their average $T$ satisfies $\|T\|>b_M/4$. If open, take successive complete slots $[t_{l-1},t_l)$, $1\le l\le J$, each at step $\alpha_M$. After the last reply of a reached slot, test

$$B_l=\mathbf1\{\|x_{t_l}-x_M\|\ge 2lm/M-b_M/4\}.$$

Stop the active phase at the first failure or exhaustion. Test even the last reached slot. Pay zeros for every other call. For $J=0$ the whole second half is idle. Carry $x_{2M}$ into the next block; change only the bookkeeping. The opening indicator $O$ and previous tests give the reach mask $L_i=O\prod_{d<l} B_d$ in slot $l$, evaluated only until the first zero; elsewhere $L_i=0$. Thus $a_i=\alpha_M L_i$ in the block. Neither the last probe nor the last edge of a slot can be priced by its own outcome. These finite comparisons and projections are Borel, and induction on a shared transcript gives identical decisions up to and including the call into the first differing reply. No analysis variable below is an input.

Cut after any deterministic $n$ calls. For $M\le n$ let $e_M=\min(2M,n+1)$, $H=e_M-M$, $p=\min(H,P)$, $s=\min((H-P)_+,Jm)$, $z=(H-P-Jm)_+$. The active count is $K=\sum_{i=M}^{e_M-1}L_i$. The bill is

$$\mathbf1_{n\ge1}+\sum_{M\le n}\{p+K+(s-K)+z\}=n,$$

where sums over block starts here and below are dyadic from 2. This counts projections that erase a proposed move. Let $D_M^n=\max_{M\le v\le e_M}\|x_v-x_M\|$. When $K>0$ put $q=\lfloor(K-1)/m\rfloor$. The first $q$ slots passed and $1\le K-qm\le m$. If $q>0$ the test at $q$ gives $qm/M\le D_M^n/2+b_M/8$. The bound is trivial for $q=0$; no debit at $K=0$. In particular a completed first failure has residual $m$, not zero. With $r_M^n=K/M$,

$$r_M^n\le\min\{1/2,D_M^n/2+b_M/8+m/M\},\qquad \sum_{i=M}^{e_M-1}a_i^2=1024r_M^n/\sqrt M\le512/\sqrt M.\tag{1}$$

### 2. Projection, predictable comparison and absolute error

Fix an instance throughout. Put $\xi_i=G_i-g_i$. For any comparator $w\in D$, projection and support give

$$\|x_{i+1}-w\|^2-\|x_i-w\|^2\le -2a_i(F(x_i)-F(w))+a_i^2\|G_i\|^2-2a_i\langle\xi_i,x_i-w\rangle.\tag{2}$$

For each dyadic $N$, start $y_N^N=x_N$ and, suppressing $N$, set $y'=y_{i+1}=\arg\min_{w\in D}\{a_iF(w)+\tfrac12\|w-y_i\|^2\}$ for every $i\ge N$, including subsequent blocks. Use the actual committed steps, never a rerun on the comparison. Strong convexity gives uniqueness and compactness gives continuity in $(a_i,y_i)$: any subsequential limit of minimizers minimizes the limiting problem. Thus $y'$ is $\mathcal H_i$-measurable for fixed $F$. At zero it equals $y_i$. Comparison with $y'+\theta(w-y')$, convexity, division by $\theta>0$ and passage to zero yield

$$\|y'-w\|^2+\|y'-y_i\|^2+2a_i(F(y')-F(w))\le\|y_i-w\|^2.\tag{3}$$

Apply (2) with $w=y'$ and (3) at $w=x_i$. Writing $Z_i^N=\|x_i-y_i^N\|^2$, we have

$$Z_{i+1}^N-Z_i^N\le -\|y'-y_i\|^2+a_i^2\|G_i\|^2-2a_i\langle\xi_i,x_i-y'\rangle.\tag{4}$$

The projection slack is $\|r\|^2+2\langle r,x_{i+1}-y'\rangle\ge0$ for $r=x_i-a_iG_i-x_{i+1}$ by the projection normal inequality. Neither this nor the support or proximal slack is centered.

For fixed $u>0$ let $\tau_N=\inf\{s\ge N:Z_s^N>u^2\}$ (empty infimum infinity), $I_{N,i}=\mathbf1\{\max_{N\le s\le i}Z_s^N\le u^2\}$ on $N\le i\le n$. The left sum of (4) multiplied by $I_{N,i}$ is $Z_{\tau_N\wedge(n+1)}^N$ since $Z_N^N=0$. The crossing edge remains. In slot $l$ of block $M$, the noise coefficient is

$$-2I_{N,i}\alpha_M O\Big(\prod_{d<l} B_d\Big)(x_i-y_{i+1}^N),$$

and the raw-square coefficient is $I_{N,i}\alpha_M^2 L_i$. Both are zero off slots. The coefficients are pre-reply, bounded for fixed cuts; $E_i\xi_i=0$, $E_i\|\xi_i\|^2\le2$. Hence, with $Q_N=\mathbb E\sum_{i\ge N}a_i^2$,

$$u^2\mathbb P(\tau_N\le n+1)\le2\mathbb E\sum_{i=N}^n I_{N,i}a_i^2\le2 Q_N,\qquad Q_N\le\frac{512N^{-1/2}}{1-2^{-1/2}}.$$

The last bound uses just the ordinary cap in (1). Increase $n$ and integrate $\min(1,2Q_N/u^2)$, splitting at $\sqrt{2Q_N}$ (zero case direct). Thus for $E_N^*=\sup_{s\ge N}\sqrt{Z_s^N}$, $\mathbb E E_N^*\le2\sqrt{2Q_N}$ and $\sum_N\mathbb E E_N^*<\infty$. This is absolute, not yet relative, accuracy. At no point is a future step sequence fixed in a conditional expectation.

### 3. One tail of actual states pays all restarts

By (3) with $w=y_i$, $F(y_i)$ is nonincreasing, including holds. With $w=y_s$ and $N\le a\le r\le s$, summing (3) gives $\|y_r-y_s\|\le\|y_a-y_s\|$. This future comparator is used only pathwise. The following planar calculation implements the exact tail-loss idea of Daniilidis et al., Theorem 3.3, proof (3.6), (3.22).

Fix the same finite $n$ for all starts. For the eight unit directions $U$ spaced $\pi/4$ apart put

$$p_i(u)=\min_{i\le s\le n+1}\langle u,x_s\rangle,\quad W_M=\sum_{u\in U}(p_{e_M}(u)-p_M(u)).$$

Choose $t$ attaining $D_M^n$ and use only the comparison started at $M$ in this paragraph. Let $d=\|y_t-x_M\|\ge D_M^n-E_M^*$. If $d>0$, then $v_s=y_s-x_M$ satisfies $\|v_s\|\ge d/2$ for $s\ge e_M$ by the triple at $M,t,s$ and the triangle inequality. For $e_M\le r\le s$, the triple at $M,r,s$ implies $2\langle v_r,v_s\rangle\ge\|v_r\|^2$. The directions therefore lie in an arc of length at most $\pi/2$: unwrap into a semicircle about one of them and use pairwise nonnegative inner products. A grid direction within $\pi/8$ of the midpoint projects each $v_s$ by at least $\cos(3\pi/8)d/2\ge d/8$. For that direction $p_M(u)\le\langle u,x_M\rangle$ and $p_{e_M}(u)\ge\langle u,x_M\rangle+d/8-E_M^*$. All other increments are nonnegative. Including $d=0$ by $D_M^n\le E_M^*$ in that case,

$$D_M^n\le8W_M+9 E_M^*,\qquad \sum_{M\le n}W_M\le8\sqrt2.\tag{5}$$

Indeed consecutive boundaries meet on the same actual suffix minima; each direction has range at most the diameter. The comparisons themselves do not concatenate. Taking any finite set of starts and then large enough $n$ gives summable expected full-block excursions by (5).

For clarity retain the exact varying prices. If $K>0$ put $\omega_M=(1024/K)\sum_{i=M}^{e_M-1}L_i\sqrt{i/M}$, otherwise set it to zero. Then the weighted cost of the block equals $\omega_M r_M^n$ and $0\le\omega_M\le1024\sqrt2$. For $M(i)$ the dyadic block of $i$,

$$\sum_{M\le n}\omega_M W_M=\sum_{u\in U}\sum_{i=2}^n\omega_{M(i)}(p_{i+1}(u)-p_i(u))\le1024\sqrt2\cdot8\sqrt2.$$

Here one bounds nonnegative increments, not a telescope of changing weights. This identity is pathwise; no $\omega_M$, $p_i$, $t$ or retrospectively selected test weights any centered term. By (1) and (5),

$$\sum_{i\le n}\sqrt i\,a_i^2\le4\sum_{M\le n}\omega_M W_M+1024\sqrt2\sum_{M\le n}\left(\tfrac92 E_M^*+b_M/8+m/M\right).$$

Since $m/M\le M^{-3/8}+M^{-1}$, take expectations then monotone limits of the actual costs to obtain

$$\mathbb E\sum_{i\ge1}\sqrt i\,a_i^2<\infty.\tag{6}$$

### 4. Relative tracking and probes

At any finite cut, summing the stopped (4) with weights $\sqrt N$ and exchanging the finite sums leaves, at edge $i$, the coefficients

$$a_i^2\sum_{N\le i}\sqrt N I_{N,i},\qquad -2a_i\sum_{N\le i}\sqrt N I_{N,i}(x_i-y_{i+1}^N)$$

on $\|G_i\|^2$ and $\xi_i$. The negative distance charge is $-\sum_{N\le i}\sqrt N I_{N,i}\|y_{i+1}^N-y_i^N\|^2$. Each stopped square telescopes separately from its own zero; there is no identification of two different $Z$'s at a restart. These analysis multiplicities do not change the invoice. For $M=M(i)$, $\sum_{N\le i}\sqrt N=(\sqrt M-1)/(1-2^{-1/2})$. Thus Tonelli and (6) give $\sum_N Q_N/b_N^2<\infty$. Use the exit bound at $u=\epsilon b_N$ and sum over $N$ for each positive rational $\epsilon$. The summable probability bound gives $E_N^*/b_N\to0$ almost surely.

On the $P$ probes beginning at $N$, the realized $\bar g=P^{-1}\sum g_i$ supports at the common $x_N$, even if the supporting slope changes. For any deterministic prefix of these probes, put $p_i^0=1$ on its calls and zero elsewhere. The squared average of the masked innovations (denominator $P$) has cross coefficient $2p_i^0\sum_{s<i}p_s^0\xi_s/P^2$ on $\xi_i$ and diagonal $p_i^0/P^2$ on $\|\xi_i\|^2$. The former is pre-reply and square integrable. The full sum therefore has conditional second moment $\mathbb E[\|T-\bar g\|^2\mid\mathcal H_N]\le2/P$, without an opening mask. The probability of error $>b_N/8$ is at most $128/(P b_N^2)$, dyadically summable. Work now on the one probability-one event for this instance with these simultaneous bounds. Eventually $E_N^*\le b_N/4$ and the probe error is at most $b_N/8$.

### 5. Renew by the calendar, not by movement

Write $b=b_N$, $z=\Pi_S x_N$, $\delta_N=\|x_N-z\|$, $H_N=h(y_{2N}^N)$. The minimizer set is nonempty compact convex. For all large starts $Jm/N\ge1/2-m/N\ge1/4$.

* Closed: $H_N\le h(x_N)\le\langle\bar g,x_N-z\rangle\le(3/8)b\delta_N$.
* Open: for each executed slot endpoint $t_l$ let $q=lm/N$. The step mass through it is $32q/b$. Sum (3) at $z$, using monotonicity of the comparison gaps, to get

$$\frac{64q}{b}H_N\le\delta_N^2-\|y_{t_l}^N-z\|^2\le\min\{\delta_N^2,2\delta_N\|x_N-y_{t_l}^N\|\}.\tag{7}$$

If there is a failure (including at capacity), select it now. Its final reply was included; $\|x_N-y_{t_l}^N\|<2q-b/4+E_N^*\le2q$. Absorb the error before dividing: $H_N\le b\delta_N/16$. If all passed use $q=Jm/N\ge1/4$, giving $H_N\le b\delta_N^2/16$. Both are at most $(3/8)b\delta_N$ as $\delta_N\le\sqrt2$. Neither requires positive displacement or division by $\delta_N$.

The same comparison continues monotonically through all following calls. By Lipschitzness, $h(x_s)\le H_N+E_N^*$ for every $s\ge2N$. In particular

$$\max_{2N\le t<4N}R_t\le (4-1/N)^{1/4}\left(E_N^*/b_N+\tfrac38\delta_N\right).\tag{8}$$

Call $2N$ is the first new probe, $4N-1$ lands at $x_{4N}$, and $4N$ switches to the next source. Call $2N-1$ landed at $x_{2N}$ in the preceding window. This covers holds and every late destination, irrespective of the age of the last move; finite initial windows have gap at most $\sqrt2$. First use boundedness of $\delta_N$ in (8): $h(X_t)\to0$. Compactness and continuity now give $\operatorname{dist}(X_t,S)\to0$, since otherwise a subsequence away from $S$ has an optimal limit outside $S$. In particular $\delta_N\to0$ at paid time $N-1$. Reuse (8) to get $R_t\to0$.

## Proof of 2

### 6. A fixed instance for a specified factor

We adapt Ou, Paudice and Wang, §3.1 and Appendix E, including their step-visible shocks and order of quantifiers. Set $C_t=\sup_{s\ge t}c_s$. This deterministic, finite, nonincreasing envelope tends to zero and $R_t/c_t\ge R_t/C_t$. It is used to choose spacings in the proof, not read from a trajectory. For $j\ge1$ set $\rho_j=8^{-j}$ and choose the least even integer $A_j>A_{j-1}$ ($A_0=0$) such that

$$A_j\ge4\exp(2^{j^2}),\qquad C_{A_j^4-1}\le\rho_j^3.$$

Put $\beta_j=\rho_j/A_j$, $T_j=A_j^4$. Define $\psi(0)=0$, $\psi=\beta_1$ for $w\ge2\rho_1$, $\psi=\beta_j$ on $[\rho_j/2,2\rho_j]$, and on $[\rho_j/4,\rho_j/2]$ put

$$\psi(w)=\beta_{j+1}+(\beta_j-\beta_{j+1})(3r^2-2r^3),\qquad r=4w/\rho_j-1.$$

The ends agree since $2\rho_{j+1}=\rho_j/4$. Heights decrease to zero. The slope on transitions lies in $[0,6/A_j]$ by $6r(1-r)\le3/2$. Thus $\psi$ is nondecreasing and 1-Lipschitz, first between positive arguments and then by continuity at zero. In particular $0<\psi(w)\le\min(w,\beta_1)$ for $w>0$. Use centered coordinates $(u,v)=x-(1/2,1/2)$ and set

$$\phi(v)=\int_0^{|v|}\psi(w)\,dw,\qquad F(x)=\tfrac12(|u|+\phi(v)).$$

With $\operatorname{sgn}(0)=0$, $\phi'(v)=\operatorname{sgn}(v)\psi(|v|)$ is nondecreasing. Hence $F$ is convex on the plane, has Euclidean Lipschitz constant at most $\sqrt{1+\beta_1^2}/2<1$ and unique minimum zero at the center. The initial centered point is $(1/2,-1/2)$.

### 7. Protocol and filtration

For every public prefix, even inconsistent or unreachable ones with states in $D$, use only its last centered state $(u_i,v_i)$ and finite nonnegative commitments through $i$. Put

$$e_k=\sqrt k\,a_k^2,\quad B_k=\min(1/2,e_k),\quad d_i=\sqrt{1+\sum_{k\le i} B_k},\quad d_0=1,\quad s_i=\min(1/2,\sqrt{d_i}\,i^{-1/4}),\quad p_i=\min(1/4,a_i^2/(2s_i^2)).$$

Let $q_i=s_i/a_i$ for $a_i>0$ and zero otherwise. From two fresh independent uniforms on $[0,1)$ form $J_i=1,-1,0$ by successive intervals of lengths $p_i/2,p_i/2,1-p_i$ and independently $V_i$ uniform on $[1/2,3/2)$. Return

$$G_i=(\operatorname{sgn}(u_i)/2+J_iq_i,\ V_i\phi'(v_i)/2).$$

These Borel maps pushed forward against fixed product measure define a Borel kernel everywhere. At step zero $p_i=0$, not necessarily $G_i=0$. The mean $(\operatorname{sgn}(u_i)/2,\phi'(v_i)/2)$ supports globally. Symmetry, $\mathbb E V_i=1$, $\mathbb E V_i^2=13/12$ and $p_iq_i^2\le1/2$ give raw second moment at most $1/4+1/2+13/48=49/48<2$.

Only now fix a policy. Take its private source independent of all uniform pairs. By induction the pre-reply inputs are functions only of this source and earlier pairs, so integrating the current pair conditional on $\mathcal H_i$ gives exactly the specified kernel. No hidden variable is an input to it. In centered coordinates let $C$ denote clipping to $[-1/2,1/2]$ (projection, not a change to the reply). For $w_i=|v_i|$, $z_i=u_i-a_i\operatorname{sgn}(u_i)/2$ the actual updates are

$$u_{i+1}=C(z_i-a_i J_i q_i),\qquad v_{i+1}=C(\operatorname{sgn}(v_i)[w_i-a_iV_i\psi(w_i)/2]).$$

When $w_i>0$ a positive step hits zero only for one value of $V_i$, as zero is interior. A zero step cannot do so. Induction and countable union give $w_i>0$ for all $i$ almost surely, even allowing early reversals and saturation.

### 8. Divergent energy

The events $\sum_i e_i=\infty$ and $\sum_i B_i=\infty$ coincide pathwise: either clipping occurs infinitely often or only a finite initial sum changes. Use the observable event

$$D_i=\{a_i>0,\ |a_i(G_i^{(1)}-g_i^{(1)})|=s_i,\ |u_{i+1}|\ge s_i\}\in\mathcal H_{i+1}.$$

At least one sign moves $z_i$ outward to magnitude at least $s_i$, preserved by projection since $s_i\le1/2$. Thus $p_i/2\le P_i:=\mathbb P(D_i\mid\mathcal H_i)\le p_i$, including zero steps. Since $s_i^2\le d_i/\sqrt i$,

$$p_i\ge B_i/(2d_i),\qquad B_i/d_i=(d_i-d_{i-1})(1+d_{i-1}/d_i)\ge d_i-d_{i-1}.$$

Hence $Q_n'=\sum_{i\le n}P_i\ge(d_n-1)/4$. To justify recurrence without conditioning on the partition, fix $L>0$, $Q'_0=0$, and sum $\mathbf1_{Q'_{i-1}<L}(\mathbf1_{D_i}-P_i)$ through $n$. This centered sum has second moment at most $L+1/4$ by orthogonality and the maximum crossing overshoot. The probability of reaching $L$ by $n$ with at most $L/2$ hits through the crossing is at most $4(L+1/4)/L^2$. Increase $n$, then sum over $L=2^k$, $k\ge1$. Almost surely divergent energy implies infinitely many hits. At such paid calls $t=i$,

$$R_i\ge i^{1/4}s_i/2=\tfrac12\min(i^{1/4}/2,\sqrt{d_i})\to\infty$$

on divergence. Eventually $c_i\le1$, so these calls suffice.

### 9. Finite energy

On a no-hit-of-zero path with $\sum_i e_i<\infty$, $a_i\to0$ and $S_n'=\sum_{i<n}a_i=o(n^{1/4})$: for fixed $r<n$, $S_n'-S_r'\le(\sum_{i\ge r}e_i)^{1/2}(2\sqrt n)^{1/2}$ by Cauchy–Schwarz. Divide by $n^{1/4}$ and take $n$ then $r$ to infinity. Eventually $\lambda_i=a_i V_i/2\le1/2$ and $w_{i+1}=w_i-\lambda_i\psi(w_i)\in[w_i/2,w_i]$ without projection changing the proposal. For $H(w)=\int_w^{1/2}ds/\psi(s)$, finite for $w>0$ in the box, $\psi(w_{i+1})\ge(1-\lambda_i)\psi(w_i)$. Therefore $H(w_{i+1})-H(w_i)\le2\lambda_i\le3a_i/2$, so $H(w_n)=o(n^{1/4})$. This late start is purely pathwise.

The plateaus lie inside the box: $H(\rho_j)\ge\rho_j/\beta_j=A_j$ and $\phi(\rho_j)\ge\rho_j\beta_j/2$. Thus $H(w_{T_j})=o(A_j)$ forces $w_{T_j}>\rho_j$ eventually. This state has had exactly $t_j=T_j-1$ replies. Since $t_j^{1/4}/A_j=(1-A_j^{-4})^{1/4}\ge1/2$ eventually,

$$\frac{R_{t_j}}{c_{t_j}}\ge\frac{R_{t_j}}{C_{t_j}}\ge\frac{t_j^{1/4}}{A_j}\frac{\rho_j^2}{4 C_{t_j}}\ge\frac1{8\rho_j}\to\infty.$$

Both branches give $\bigcap_{m,N\ge1}\bigcup_{t\ge N}\{R_t>m c_t\}$ almost surely under this policy. This is a countable event for each law, not an intersection over policies. The instance has not changed between branches.

## Attribution

Past-only scalar scaling is already explicit in X. Li and F. Orabona, *On the Convergence of Stochastic Gradient Descent with Adaptive Stepsizes*, PMLR 89 (2019), (2). The geometric ingredient follows A. Daniilidis, G. David, E. Durand-Cartagena and A. Lemenant, *Rectifiability of self-contracted curves in the Euclidean space and applications*, arXiv:1211.3227v1, proof of Theorem 3.3. The logarithmic comparison, step-visible shocks and flat-coordinate argument are due to W. Ou, A. Paudice and X. Wang, *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, arXiv:2611.24151v1, Theorems 4.1–4.2, §3.1, Appendix E. We use a paid displacement rule and a noisy transfer to one actual path; the converse changes spacings, box, start and paid indexing. Neither a new polynomial exponent nor a new shock mechanism is asserted.

## D8 · prior-implication ledger frozen before derivation · 31 Dec 2026

Comparison boundary: only the two target assertions. No input from a schedule-law result, change-of-learner argument or conditional reconstruction. Working notation: X₀=(1,0), D=[0,1]², globally convex Euclidean 1-Lipschitz F:R²→R; Xᵢ=Π_D(Xᵢ₋₁−aᵢGᵢ). Public kernel on histories and finite committed aᵢ≥0, no hidden coins; pre-reply conditional mean in the global ∂F(Xᵢ₋₁), conditional E‖Gᵢ‖²≤2. Every response counts, zeros included. No values, reset, averaging or extra samples. R_t=t^(1/4)(F(X_t)−min_D F). U: ∃ one deterministic anytime feedback policy ∀ instances P(R_t→0)=1. L: ∀ prescribed deterministic c_t>0→0 ∃ one fixed instance ∀ predictable policies separately P(limsup R_t/c_t=∞)=1. No event shared across experiments.

Local pins (PDF page numbers from 1, SHA256 checked against registration:41,44,46). Text layer via read_file and separate Poppler pdftotext -layout / targeted -raw; editions from front matter and registered hashes, not live status. Mangled symbols in automatic text resolved against page-layout extraction. Author/title/version are work keys, not three new discoveries.

1. A. Daniilidis, G. David, E. Durand-Cartagena & A. Lemenant, Rectifiability of self-contracted curves in the Euclidean space and applications, https://arxiv.org/abs/1211.3227v1 (14 Nov 2012), 1211.3227v1.pdf 2480228c16c29ddc7dbde588db2d53ae9aedc351fd6243f3724f83efb2b49964.

p2 §1.1, p9 Thm 3.3 (3.5) and Claim 1 (3.6), pp10–14 (3.9)–(3.11), (3.17), (3.22), (3.26): for each finite Euclidean dimension, constants only of dimension, every self-contracted curve on an interval (distance to each later point nonincreasing up to it; continuity not required). Length ≤ C_n times mean width of closed convex hull. For earlier x' and later x, W(Ω(x))+ε_n‖x−x'‖≤W(Ω(x')), Ω the closed convex hull of the suffix of this SAME curve. Ordered tails, telescope over any partition; deterministic, no stochastic event, gap or reply rate. pp21–22 (4.19)–(4.22), Lemma 4.15 and Prop. 4.16: exact implicit prox for convex finite function bounded below, t_i∈(0,1], lower sublevel projections, self-contracted polygon. Test on exact constrained shadows via direct optimality, allowing holds, not an assumption on a noisy run. Candidate import: exact suffix loss, not cross-restart comparability or a policy.

2. W. Ou, A. Paudice & X. Wang, Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD, https://arxiv.org/abs/2611.24151v1 (18 Nov 2026), opw.pdf 5993026255fe6d8140f9cd9419d2d12b8ba31a395fc5cc46aa30d61aa002b104.

pp3–4 Assumptions 1–2, (2.1), Definitions 2.1–2.2; p10 Assumption 6. Real separable Hilbert space, finite convex F, closed convex feasible set, minimizer exists, fixed x₁. Pre-call filtration includes algorithmic randomness used for current gain; law may depend on that information. Conditional mean globally supporting, raw second moment ≤σ². Actual projected update; their X_k is before reply k, hence our X_{k−1}. S_fin includes finite nonnegative predictable gains, S_α requires strictly positive bounded gains. Our public kernels fit their hypothesis with σ²=2, not all abstract filtered laws need be public. Their Appendix E actually specifies public dependence. No oracle call for the proof prox.

U control: p10 Thm 4.2; pp11–12 §4.1 (4.1)–(4.4). Under 1,2,6 for any η>0 ∃α,t₀>0 and S_α policy giving Δ(X_k)=o_a.s.((k+t₀)^(-1/4) log^(1/2+η)(k+t₀)), full sequence, per experiment. Explicit deterministic anytime Γ_k=γ₀ n^(-3/4)log^(-p)n, λ_k=λ₀ n^(-1/4)log^(-p)n, r_k=n^(1/4)log^(-p)n, n=k+t₀, p=1/2+η, γ₀,λ₀>0, t₀≥2, log(1+t₀)>4p. Projection gives summable expected Γ-weighted gaps. Moving envelope gap Y obeys conditional increase ≤ Γ_k² E_k‖G_k‖²/(2λ_{k+1})+(λ_k−λ_{k+1})‖E_kG_k‖²/2. pp18,20,22 Lemmas B.3, B.7, B.11 (B.3),(B.10)–(B.11),(B.19)–(B.22): even fixed-λ descent with predictable Γ (integrability required); normalized argument uses deterministic positive θ_k=Γ_k, Δr≤Cθ, ∑θ E Y finite, ∑θ/r infinite, summable r_{k+1}-weighted expected errors and r_kλ_k→0. Test exact endpoint, not just specialization at positive η.

L control: p10 Thm 4.1 states ∃ rectangle, F, oracle, start before ∀ S_fin policies and ∀ p>0, Δ(X_k) not o_a.s.(k^(-1/4)log^(-p)(e+k)). Stronger infinite limsup a.s. follows from proof, not logical negation; pp4–5 and 37–38, all p for each fixed policy. p7 §3.1, pp21–22 Lemmas B.9–B.10, p35 (E.1)–(E.3): ρ_j=2^(−3j), fixed spacings R_j=ρ_j/β_j, T_j^n=ceil(R_j^4), ρ_j² log^p(e+T_j^n)→∞; F=(|u|+φ(v))/2 globally Lipschitz ≤1, φ integral of nondecreasing plateau profile, [−1,1]×[−2,2], start (0,2). p35 (E.4)–(E.5): b_k=min(1/2,√k Γ_k²), d_k=√(1+∑_{i≤k} b_i), h_k=min(1/2,√d_k k^(−1/4)), π_k=min(1/4,Γ_k²/(2h_k²)); symmetric signs total mass π_k, amplitude h_k/Γ_k (zero at zero), independent vertical uniform multiplier [1/2,3/2]. p36 (E.6)–(E.9): mean subgradient, raw moment ≤49/48, vertical never zero a.s., divisor and opposite projected signs. p37 (E.10)–(E.11): finite ∑√k Γ_k² gives cumulative o(N^(1/4)) up to N−1; divergent sum yields π_k≥b_k/(2d_k), recurrent shocks by p18 (B.1), unamplified infinite limsup at X_{k+1}. p38 (E.12)–(E.13): finite branch clock o(N^(1/4)), scaled gap ≥ρ_j²/4 at X_{T_j^n}, hence logs. Test D8's square, changed start, arbitrary c, and paid destinations; credit mechanism and policy order already.

3. X. Li & F. Orabona, On the Convergence of Stochastic Gradient Descent with Adaptive Stepsizes, AISTATS 2019 PMLR 89, https://proceedings.mlr.press/v89/li19c.html, li.pdf 68f1a2775a46dddb05d38e1d0fb1f8004cfda941d675a936edbe233bf1de667d.

pp1–3 (2), §§3–4: unconstrained R^d, bounded-below f, x₁ arbitrary, x_{t+1}=x_t−η_t g_t, η_t=α/(β+∑_{i<t}‖g_i‖²)^(1/2+ε), past only. Current sample excluded for unbiasedness; E_t given past ξ, H3 unbiased gradient oracle, H1 differentiable M-Lipschitz gradient. No projection. p4 Thm 1, pp4–5 proof incl. (5): add H2 L-Lipschitz f, H4 bounded noise support, α,β>0, 0<ε≤1/2; for such problems and parameters ∇f(x_t)→0 a.s. and liminf t^(1/2−ε)‖∇f(x_t)‖²=0 a.s.; pre-update output, no convexity required. Summability argument controls ∑η_t‖∇f(x_t)‖².

p5 Thm 3 and Markov remark; pp6–7 proof (6)–(8) through Jensen. Convex f with minimizer, H1,H3,H4' (E exp(‖noise‖²/σ²)≤e), α,β>0, 0≤ε<1/2, 4αM<β^(1/2+ε). For each T, q=1/2−ε, s=1/2+ε, expected q-th power of gap at arithmetic mean of x₁,…,x_T bounded up to fixed constants by T^(−q) max{M^s γ,(β+Tσ²)^(qs) γ^q}, γ=O(1+log T) for fixed parameters. Proof bounds moment of cumulative gaps before Jensen. Finite-time moment/pointwise confidence, not an a.s. last-gap assertion. Test also the stronger pre-Jensen information and actual a.s. conversions. Timing is a precedent, not a matching theorem by itself.

These are the inputs and candidate implication tests, not a priority decision. No theorem about a different schedule experiment is admitted.

## D8 · implication and adversarial checks

See the preceding implication ledger for editions, clocks and frozen inputs. Equation numbers (1)–(8) below refer to the theorem proof above unless a source is named. These comparisons are part of the written derivation, not external review.

## A. What combining the controls really buys

**A1. The endpoint is not the limit of the logarithmic theorem.** In Ou–Paudice–Wang (OPW) take $\mathcal H=\mathbb R^2$, $\mathcal X=D$, $x_1=(1,0)$, $\sigma^2=2$ in Assumptions 1,2,6. Compactness supplies a minimizer. The initial and filtration conditions fit (pp3–4 and Appendix A p17); no enlargement of oracle access is needed. Their Theorem 4.2 gives a genuine full-sequence almost-sure last gap at $k=t+1$, but only $R_t=o(\log^{1/2+\eta}t)$ for each chosen schedule. The schedule changes with $\eta$; even all such bounds on one sequence allow $R_t=1$. Inserting extra paid zeros cannot give more updates than the clock permits. A doubling construction cannot use independent resets or identify end-of-run bounds with intervening states. Their positive gains already have finite $\sum\sqrt k\,\Gamma_k^2$ for $p>1/2$; **that bill alone does not prove the endpoint**. One needs enough progress on demand. Even the all-zero policy has zero bill and constant positive gap for $F(x)=x^{(1)}$ and deterministic reply $(1,0)$.

Remove the logarithms from OPW (B.19)–(B.22): $r\lambda$ is constant and $r_{k+1}\Gamma_k^2/\lambda_{k+1}\asymp1/k$. There is a more general obstruction to this substitution. Retain their proof's route of buying $\sum\theta_k\mathbb E Y_k<\infty$ from (4.3) by $\theta_k\le C\Gamma_k$, hence $r_{k+1}-r_k\le C'\Gamma_k$ by (B.3). Suppose eventually $r_k\gtrsim k^{1/4}$ and even just $r_k\lambda_k=O(1)$, as required to use their uniform envelope bias bound at this scale or a family with small constant bias. Financing (4.4) by the raw moment ceiling requires

$$\sum_k r_{k+1}\Gamma_k^2/\lambda_{k+1}<\infty\quad\Rightarrow\quad\sum_k\sqrt k\,\Gamma_k^2<\infty.$$

But (E.10), or the tail Cauchy–Schwarz argument of §9, then gives $\sum_{k<n}\Gamma_k=o(n^{1/4})$, contradicting the increment requirement after summing. This concerns the indicated sufficient estimates, **not** arbitrary proofs: a sharper use of the descent term or of actual noise need not pay that ceiling. Substituting the feedback steps directly also fails B.3's deterministic positive $\theta$ premise, and $\Delta r\lesssim a_i$ fails on probes for $r_i=i^{1/4}$. A dormant block can still be certified by information, not step mass. OPW's lower split is not a proof of a moment bound on every instance.

**A2. Use the strongest Li–Orabona (LO) conversion, not just the theorem headline.** Formula (2) is a legal past-only scalar for positive $\beta$; their actual update is unprojected. With $F=0$ and all replies zero, it stays positive constant and LO (5) has zero left side while $\sum\sqrt i\,a_i^2=\infty$. Replacing the update by projection retains a fixed-comparator inequality, not LO's smooth decrease or the specific nonincreasing-gain comparison $\sum\eta_i\delta_i\ge\eta_T\sum\delta_i$ after a zero-to-positive transition. On the square, a nonstationary boundary optimum is allowed ($F(x)=x^{(2)}$); gradient convergence need not even be the target. A symmetric scalar Pareto-tail variable with finite second and infinite exponential-square moment, scaled to second moment one along one axis for constant F, is admissible but satisfies neither H4 nor H4'. Theorem 1's scaled squared-gradient liminf is not a full-sequence objective bound.

For Theorem 3 write $q=1/2-\epsilon$, $s=1-q$, $D_T=\sum_{i=1}^T(f(x_i)-f^*)$. On its own assumptions, the last bound **before Jensen** (p7 left column immediately above §6.2, using (6)–(8)) gives $\mathbb E D_T^q\lesssim (1+\log T)T^{qs}$ at fixed parameters. This is stronger than merely controlling the gap of the average. For $0\le\epsilon<1/4$, Markov at $T=2^j$ bounds $\Pr(D_T>\delta T^{3/4})$ by $O_\delta((1+j)2^{-jq(q-1/4)})$. Sum for rational $\delta>0$; monotonicity of $D_T$ fills the dyadic intervals. Thus $T^{1/4}D_T/T\to0$ a.s. over **all** T, hence also the scaled gap of the average. This conversion loses the last point. Even nonnegative scalar gaps $i^{-1/4}\mathbf1_{\{i=2^j\}}$ have finite sum and satisfy every OPW upper readout without the endpoint. This is a countermodel to the inference from *rates alone*, not an SGD path or a refutation of either theorem. Relabeling an average as the current state, using a virtual smoother's gradient or taking extra unpriced probes would change the experiment.

**A3. Give full credit for geometry.** Daniilidis–David–Durand-Cartagena–Lemenant (DDCL), pp5–6 Definitions 2.1 and 2.5, p9 (3.6), pp10–11 (3.9)–(3.12), pp12–14 (3.17)–(3.26). Each exact shadow gives a self-contracted step function, including repetitions. If $A_s$ is the mean width of the closed convex hull of the actual tail from $s$, and $B_s$ that of the comparison from fixed origin $N$, paired projected extrema differ by at most $E_N^*$, so $|A_s-B_s|\le2E_N^*$ for $s\ge N$. For a maximizing $t$ in the full block, (3.6) gives

$$\epsilon_2(D_N-E_N^*)\le B_N-B_t\le B_N-B_{2N}\le A_N-A_{2N}+4E_N^*.$$

This is a valid short alternative to the grid, *once the absolute tracking errors are paid*. It uses two comparisons of widths, not equality of the tails of independent restarts. The planar derivation above needs no dimension-dependent rectifiability constant. Reusing a fresh diameter per block would not sum. No exact contraction of the noisy path is assumed.

**A4. A valid second proof of the all-destination transfer, conditional only on the paid bill and the stated rule.** This challenges attribution: OPW Lemma B.7, p20 proof of (B.10), can replace the long relative-tracking part, but not the financing argument. Here is the precise composition.

For dyadic N, put $b=N^{-1/4}$ and $A_N'=\mathbb E\sum_{N\le i<4N}a_i^2$. By (6), $\sum_N A_N'/b^2<\infty$ (two labels per edge at most). For any one array of bounded pre-reply vectors $v_{N,i}$ of norm $\le C$, simultaneously on prefixes $N\le n<4N$,

$$\sum_{i=N}^n a_i\langle\xi_i,v_{N,i}\rangle=o(b),\qquad \sum_{N\le i<4N}a_i^2\|G_i\|^2=o(b^2)\quad\text{a.s.}$$

Indeed, stop the first sum on crossing $\epsilon b$ in absolute value (retain crossing), and expand its square; earlier increments are measurable and centered cross terms vanish. Its crossing probability is at most $2C^2 A_N'/(\epsilon^2 b^2)$. The second assertion follows by summing normalized expectations. Intersect countably many arrays and rational thresholds. Sums over subintervals are differences of prefixes.

Fix a rational $\delta>0$, $\lambda=\delta b$ throughout this window. Define $Y(x)=\min_{w\in D}\{h(w)+\|x-w\|^2/(2\lambda)\}$, $p(x)$ the minimizer, $v=(x-p(x))/\lambda$. We have $0\le h(x)-Y(x)\le\lambda/2$ by maximizing $r-r^2/(2\lambda)$. Equation (3) at $w=x$ for this prox implies $\|v\|\le1$ and $\langle g_i,v\rangle\ge\|v\|^2$ at $x=x_i$ by support. Use the pre-reply competitor $p(x_i)$ after projection as in OPW, retaining rather than averaging the noise:

$$Y(x_{i+1})-Y(x_i)\le -a_i\|v\|^2-a_i\langle\xi_i,v\rangle+\frac{a_i^2\|G_i\|^2}{2\lambda}.$$

For each fixed $\delta$ this yields $h(x_s)\le h(x_r)+\delta b/2+o(b)$ uniformly over $N\le r\le s\le4N$. Now take $\delta\downarrow0$ on the countable intersection. The maximum upward gap difference is $o(b)$. The comparison uses a fixed local smoothing scale, not an attempt to sum changes of scales.

With $z=\Pi_S x_N$ use the other bounded vector $x_i-z$ in the prefix estimate. On opening, (2) through every reached $t_l$ gives

$$\frac{64q}{b}\min_{N\le i<t_l}h(x_i)\le \|x_N-z\|^2-\|x_{t_l}-z\|^2+o(b),\qquad q=lm/N.$$

For a failure, $0\le\|x_{t_l}-x_N\|<2q-b/4$, so $q>b/8$. The distance drop is at most $4q\delta_N$, with $\delta_N=\|x_N-z\|$. Thus the minimum is at most $b\delta_N/16+o(b)$ even for small failed fractions. At full success $q\ge1/4$ eventually, giving $b\delta_N^2/16+o(b)$. On closure the probes bound the anchor as in §5. All minima and test choices were made **after** uniform prefix bounds. The upward-difference bound propagates these estimates to $2N\le s\le4N$, including holds. Use diameter then compactness as in (8). This derivation gives the same limit without a forward relative shadow. It shows why a claim of a wholly new last-gap technique would be excessive.

**A5. Residual inference.** Fixed-comparator projection and a one-edge proximal competitor are inherited. The first unsupported stochastic estimate needed in this proof is a *summable absolute budget for whole forward comparisons restarted at the actual anchors on the same noisy steps*, not merely control of an envelope at each current state. The conditional expansion and predictable crossing in (4) earn it from (1). DDCL then supplies most of the geometry. The substantive design inference is the joint implication

$$\text{one last-slot allowance + actual-tail drops + absolute tracking}\ \Longrightarrow\ \mathbb E\sum\sqrt i\,a_i^2<\infty\ \text{for this progress test},$$

with that very test also giving (7) or A4 on the *small* failed fraction. Nothing about $\sum a_i h(x_i)$ or exact path length alone bounds $K/M$: $F(x)=x^{(2)}$, replies $(0,1)$ and steps $i^{-3/4}$ give stationary actual and exact iterates, zero gaps, summable ordinary squares and divergent weighted squares. This is a check on a proposed generic billing implication, not a run of the tested rule. Conversely the all-zero example refutes sufficiency of (6) alone. The combination of the checked statements has no inference allocating these two obligations to the same observable decisions. This is a proof-specific gap in a proposed reduction, not a claim of logical independence from arbitrary mathematics.

**A6. Factor and reverse comparisons.** Read OPW (E.3)–(E.13) at their indicated clocks. On the divergent branch the proof already gives unamplified infinite limsup. On the finite branch $\rho_j^2/4$ is shrinking. All inverse log powers on one event still do not cover $c_t=1/\log\log(e^e+t)$: the numerical sequence $R_t=c_t$ has all those amplified infinite limits and ratio one. For factors eventually no larger than a constant times a fixed inverse log power, the rate implication *does* go through on the original instance (the log index shift is asymptotically harmless). A linear positional rescaling cannot simply be asserted to carry the entire experiment: an affine bijection of rectangles preserves extreme points, whereas (E.3) starts at a side midpoint and the square starts at a vertex. The proof rather than a black-box transformation works: the horizontal argument covers every starting coordinate; the other coordinate begins nonzero and the two needed plateau integrals fit under 1/2. Replacing the spacings preserves the derivative bounds. OPW p38's stray “(77)” is unnecessary; (E.13) and both branch events are independent of the logarithmic power. The existing mechanism extends directly with these checks. No independent lower-method claim.

In reverse, U is sharper on this square in normalization but supplies neither OPW's Hilbert-space coverage nor its strictly positive deterministic schedule, LO's gradient or averaged guarantees, or DDCL's general rectifiability. L gives all inverse-log obstructions on the square even with one appropriately slowly vanishing factor, but does not prove a statement on OPW's specified rectangle by substitution. It is not a lower bound at constant scale. Indeed fix any I and the U policy. Choose increasing deterministic $n_j$ with $\Pr(\sup_{t\ge n_j}R_t>j^{-2})\le2^{-j}$, possible by U. Taking $c_t=1/j$ on $[n_j,n_{j+1})$ and one on the initial prefix gives $R_t/c_t\to0$ a.s. by the summable union bound. Thus no *unchanged square instance* works for every factor. Choosing the objective after the factor but before the policy is indispensable.

## Scope and independent audit · 31 December 2026

Written proof, maturity 2. Internal locators refer to revision `932d6537969c1cf7dfc1d30dacbdd61e2c774565`. [Registered question, checks and credit](../experiments/paid-endpoint-redundancy-audit.md#review-adaptive-sgd).

Ou, Paudice and Wang (2611.24151v1, p10 Thms 4.1–2, §4.1, App B (B.10), App E (E.3)–(E.13)) give logarithmic comparisons, a local envelope step and the shock mechanism. Daniilidis et al. (1211.3227v1, Thm 3.3 (3.6)) treat exact contraction. Li and Orabona (PMLR 89, (2), Thms 1,3) supply past-only scaling, not this projected last point. The residual is observable motion paying for noisy restarts while enforcing progress.

Expand at a deterministic cut n. The mask up to source i, the prox at the committed scalar, and all prior tests are known before reply i. For each dyadic N and exit h the coefficients on Z from edges N through h minus one are minus one at N and plus one at h, even on a failed edge. I expanded 3921 such prefixes for n from 2 to 48, including empty sums, and checked residual slot debits for all positive counts and lengths through 48. At a shared suffix boundary the coefficient is the old price minus the new, not zero. Bound positive increments before summing. The eight-direction projection fraction cos(3 pi/8)/2 exceeds 1/8. Absolute tracking integrates a stopped square tail using only the ordinary cap. Once the weighted bill is known, each edge has restart weight at most sqrt(i)/(1 minus 2^(-1/2)); summing exit probabilities gives relative tracking. The failed slot, closed probe gate and exhausted capacity each pass a bound to the next calendar window. Use compactness only after ordinary convergence. For the converse clipping cannot destroy the outward sign at a threshold at most one half. Crossings have cumulative conditional hazard at least (d_n minus one)/4. On finite energy, split the Cauchy bound at a fixed late index before taking limits. The inverse travel at rho_j costs at least A_j while the state there is tested after A_j^4 minus one calls. The decreasing majorant at that exact index protects oscillatory factors in the correct direction. No conditioning on final steps or event shared across policies.

Exact geometry, a proximal envelope step, predictable scalars and the shock method are inherited. A local envelope can replace part of the transfer once motion is paid for. Nonredundancy against these derivations is not priority, a new exponent, an instancewise rate, or a separation from all pre-play schedules. No anonymous or human clearance.

Hermes gpt-6.3-astra traced the paid estimator, constructed the standalone proof and tested prior implications. The AI integrator independently reconstructed the argument, checked controls and edited the proof and claim record. Human review outstanding.
