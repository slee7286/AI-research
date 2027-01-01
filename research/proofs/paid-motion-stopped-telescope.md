# Paying for motion without conditioning on the future

[ICML D8 trial and source pins](../experiments/paid-motion-stopped-telescope.md) · 1 January 2027. Standalone derivation for the main proof. The audit is recorded separately in the trial.

## Statement and clock

Fix the following rule first. For each convex Euclidean 1-Lipschitz $F$ on the plane and each fixed Borel public reply kernel as below, we prove

$$\mathbb E\sum_{i\ge1}\sqrt i\,a_i^2<\infty.\tag{C}$$

Use $D=[0,1]^2$, $x_1=(1,0)$, $x_{i+1}=\Pi_D(x_i-a_iG_i)$. Every reply costs one. The pre-reply field $\mathcal H_i$ contains public history and the announced finite scalar; adjoining $G_i$ gives the post-reply field, contained in $\mathcal H_{i+1}$. The kernel can use the announcement. Write $E_i$ for conditional expectation given $\mathcal H_i$, $g_i=E_iG_i\in\partial F(x_i)$ globally and $E_i\|G_i\|^2\le2$. Then $\xi_i=G_i-g_i$ is centered there with conditional second moment at most two. No tail, independence or smoothness condition is needed.

Start with $a_1=0$. For each dyadic $M\ge2$, write $b=M^{-1/4}, P=M/2, m=\lceil M^{5/8}\rceil,J=\lfloor P/m\rfloor, t_l=M+P+lm$, $\alpha=32/(Mb)$. Hold the anchor $x_M$ for $P$ zero-step probes. Open iff the norm of their mean exceeds $b/4$. If open, use $\alpha$ on whole successive slots $[t_{l-1},t_l)$ for $1\le l\le J$, continuing only if

$$\|x_{t_l}-x_M\|\ge 2lm/M-b/4.$$

Test after the last reply of each reached slot; use zero elsewhere up to $2M-1$. No state reset. The mask $L_i$ is zero outside slots and inside is opening times all **earlier** passes, short-circuited after failure. Hence $a_i=\alpha L_i$ is pre-reply, even on a failed slot's last edge.

Fix any deterministic paid cutoff $n\ge1$. For each $M\le n$ let $e=\min(2M,n+1)$, $K=\sum_{i=M}^{e-1}L_i$, $r=K/M$, $D_M^n=\max_{M\le s\le e}\|x_s-x_M\|$. Of $H=e-M$ paid calls, $p=\min(H,P)$ are probes, $K$ active, $\min(H-p,Jm)-K$ unused slot calls and $(H-p-Jm)_+$ terminal holds. Together with call 1 this partitions the first $n$, including if $J=0$. For $K>0$ there were $q=\lfloor(K-1)/m\rfloor$ passed slots before the last touched slot. Thus $qm/M\le D_M^n/2+b/8$ by the test (trivial for $q=0$), and $1\le K-qm\le m$, including an entire failed slot at divisibility. Also for $K=0$,

$$r\le\min\{1/2,D_M^n/2+b/8+m/M\},\qquad \sum_{i=M}^{e-1}a_i^2=1024r/\sqrt M\le512/\sqrt M.\tag{A}$$

## A comparison whose price is fixed before the reply

For each dyadic $N\ge2$ start $y_N=x_N$ and, through **all** subsequent blocks, take
$y'=y_{i+1}=\arg\min_{w\in D}\{a_iF(w)+\|w-y_i\|^2/2\}$.
This is an analysis variable only. The unique minimizer is continuous in $(a_i,y_i)$ by compactness, continuity and uniqueness (take subsequences), so $y'$ is pre-reply. At zero it just holds. Strong convexity at the minimum gives for any $w\in D$

$$\|y'-w\|^2+\|y'-y_i\|^2+2a_i(F(y')-F(w))\le\|y_i-w\|^2.$$

Put $Z_i=\|x_i-y_i\|^2$. Compare the two updates **at the new proximal point**: projection bounds $Z_{i+1}$ by $\|x_i-y'-a_iG_i\|^2$. Bound the constant term $\|x_i-y'\|^2$ by the last display with $w=x_i$; the linear mean term is at most $-2a_i(F(x_i)-F(y'))$ by support. The function values cancel, leaving

$$\Delta Z_i+\|y'-y_i\|^2\le a_i^2\|G_i\|^2+U_i,\qquad U_i=-2a_i\langle x_i-y',\xi_i\rangle.\tag{B}$$

Here $\Delta Z_i=Z_{i+1}-Z_i$. This preserves the sign of the innovation on reversals. Projection only subtracts nonnegative slack: for residual $v=x_i-a_iG_i-x_{i+1}$ it removes $\|v\|^2+2\langle v,x_{i+1}-y'\rangle$. No actual displacement is assumed proportional to the step.

Fix $u>0$, $\tau=\inf\{s\ge N:Z_s>u^2\}$ (empty infimum infinity). For $N\le i\le n$ multiply (B) by $I_i=1_{\{\tau>i\}}$. This uses only states through $i$. Thus $E_i[I_iU_i]=0$; finite-cut integrability follows from bounded diameter, bounded scheduled steps and the raw second moment. The left differences sum to $Z_{\tau\wedge(n+1)}-0$. Consequently

$$u^2\Pr(\tau\le n+1)\le 2\mathbb E\sum_{i=N}^n I_i a_i^2\le2Q_N,\quad Q_N=\mathbb E\sum_{i\ge N}a_i^2\le\frac{512N^{-1/2}}{1-2^{-1/2}}.$$

Only (A) and nonnegative summation were used. In particular, the crossing edge is inside, even at simultaneous failure. To see the price of a post-reply mask, write $I_{i+1}=I_i-H_i$ with $H_i=1_{\{\tau=i+1\}}$. Its innovation contributes $-E_i[H_i U_i]$, not zero in general. Its absolute value is at most $2a_i\|x_i-y'\|\sqrt{2E_i H_i}$ by Cauchy–Schwarz. The omitted exit contributes exactly the opposite term; keeping both before taking bounds cancels them. The two raw-square pieces add to the single entry payment. Dropping a slot on its own failure would have the same selection defect; we never do so.

Let $E_N^*=\sup_{s\ge N}\|x_s-y_s\|$. Increase $n$ by continuity of probability from below and integrate $\min(1,2Q_N/u^2)$ over positive $u$, splitting at $\sqrt{2Q_N}$ (zero if $Q_N=0$). This gives $\mathbb E E_N^*\le2\sqrt{2Q_N}$. These bounds are summable on dyadic starts. The ordinary tail comparison is not a partition: a raw edge at $i$ is eligible once for each dyadic $N\le i$, with its own entry mask. We pay one whole error bound per start, not one per later block visited by that comparison.

## One common suffix, even when comparisons restart

In the proximal inequality set $w=y_i$ to get nonincrease of $F(y_i)$ (at zero use the hold). Then set $w=y_s$ for later $s$ and telescope pathwise to obtain $\|y_j-y_s\|\le\|y_k-y_s\|$ for $N\le k\le j\le s$. This use of a future comparator involves no centering.

For every block use the same $n+1$ endpoint. For the eight equally spaced unit directions $v$ let $p_i(v)=\min_{i\le s\le n+1}\langle v,x_s\rangle$ and $W_M=\sum_v(p_e(v)-p_M(v))$. Each difference is nonnegative. Take $N=M$ and choose $j\in[M,e]$ attaining $D_M^n$. Set $d=\|y_j-x_M\|\ge D_M^n-E_M^*$. If $d>0$, all vectors $y_s-x_M$ for $e\le s\le n+1$ have norm at least $d/2$ by the triangle inequality and self-contraction. They make pairwise angles at most $\pi/2$: for $s\le t$ expand $\|y_t-y_s\|^2\le\|y_t-x_M\|^2$. Unwrap their arguments within $\pm\pi/2$ of any one; the extreme arguments then differ by at most $\pi/2$. A grid direction within $\pi/8$ of their midpoint gives every vector projection at least $(d/2)\cos(3\pi/8)\ge d/8$. This is the planar tail-loss argument of Daniilidis et al., Theorem 3.3 proof (3.6), (3.22), specialized here rather than assuming any contraction of the observed path.

Transfer only the far suffix: $p_e(v)\ge\langle v,x_M\rangle+d/8-E_M^*$, whereas $p_M(v)\le\langle v,x_M\rangle$ exactly. Hence, also for $d=0$,

$$D_M^n\le8W_M+9E_M^*,\qquad \sum_{M\le n}W_M=\sum_v(p_{n+1}(v)-p_2(v))\le8\sqrt2.\tag{D}$$

For $n=1$ both sums are empty. No comparison endpoint is pasted to the next one: the potential uses the identical actual suffix at each join. In particular the reset difference in that potential is zero. The old squared error has already been stopped with its own terminal value; each new comparison starts at zero.

## Varying prices and the limit

Set $\omega_M=(1024/K)\sum_{i=M}^{e-1}L_i\sqrt{i/M}$ for $K>0$, zero otherwise; $0\le\omega_M\le C=1024\sqrt2$. The block contributes exactly $\omega_M r$. This random price is introduced **after** the noise estimate. For $n\ge2$ order the blocks $M_1,\ldots,M_k$, write $w_j=\omega_{M_j}$, $V_i=\sum_v(p_{n+1}(v)-p_i(v))$. Summation by parts gives

$$\sum_M\omega_M W_M=w_1 V_2+\sum_{j=2}^k(w_j-w_{j-1})V_{M_j}-w_k V_{n+1}=C V_2-\sum_M(C-\omega_M)W_M.$$

Indeed $W_M=V_M-V_e$ and $V_{n+1}=0$. The internal signed price changes need not be small. The second equality controls them together by a nonpositive correction to the capped bill, not by discarding individual increases. Each actual suffix edge $p_{i+1}-p_i$ occurs once at its own block price. Each error price correction $(\omega_M-C)E_M^*$ is separately nonpositive, as are those for the probe tolerance and final slot. Thus (A) and (D) give, without ever centering a future-weighted innovation,

$$\sum_{i=1}^n\sqrt i\,a_i^2\le4\sum_{M\le n}\omega_M W_M+C\sum_{M\le n}\left(\tfrac92 E_M^*+b_M/8+m_M/M\right),$$

where $b_M,m_M$ are the block parameters. The first term is at most $4C\cdot8\sqrt2$. Take expectations. The remaining terms are summable since $m_M/M\le M^{-3/8}+M^{-1}$, $b_M=M^{-1/4}$ and the expected errors are dyadically summable. Only the original left side needs monotone convergence; neither the varying prices nor the suffixes are passed through a limit. This proves (C), hence also finiteness almost surely per fixed instance. It does not by itself prove a last-iterate rate.
