# Supplement: A paid last-iterate endpoint for projected stochastic subgradient descent

Call $i$ is the edge $X_{i-1}\to X_i$. All block starts in Part A are powers of two at least two. Equations (1)–(12), (U), (L) and Lemma 5 are in the main text.

## A. Paying for comparisons on a single run

### Lemma 1. A prefix includes its last attempted slot

The rule (2)–(3) is predictable and deterministic. At any cut after $n$ calls, the invoice is (A1) and the active fraction satisfies (A2) below.

**Proof.** At the start of a slot the gate and all earlier reached tests are known. The step is unchanged through the edge into $X_{r_\ell}$; only then can test $\ell$ affect the next call. The gate likewise cannot affect its last probe. A cut triggers no early decision. If $r_J=2M-1$, test the last reached slot before replacing the anchor. Summation, projection and the comparisons are Borel. Induction on a shared paid prefix gives identical actions up to and including the call into the first differing reply, irrespective of the objective. No comparison path is an input.

Write $\chi_i$ for the reach indicator $O\prod_{d<\ell}B_d$ on slot $\ell$, zero off slots. For $M\le n$ put $e=\min(2M-1,n)$, $H=e-M+1$, $p=\min(P,H)$, $s=\min((H-P)_+,Jm)$, $z=(H-P-Jm)_+$ and $K=\sum_{i=M}^e \chi_i$. Probes, reached slot calls, idle slot calls and remainder give, respectively,

$$
 \mathbf1_{\{n\ge1\}}+\sum_{M\le n}\big[p+K+(s-K)+z\big]=n. \tag{A1}
$$

Indeed the bracket equals $H$, including at closure or $J=0$. Set $D_M^n=\max_{M-1\le v\le e}\|X_v-X_{M-1}\|$, $f_M=K/M$ at this cut. If $K>0$, exactly $q=\lfloor(K-1)/m\rfloor$ complete slots precede the last paid active piece. They passed, so $qm/M\le D_M^n/2+b_M/8$ by test $q$ when $q>0$, trivially when $q=0$. The residual satisfies $1\le K-qm\le m$; it is $m$, not zero, at a completed failure. For $K=0$ there is no active charge. Hence

$$
 f_M\le\min\{1/2,D_M^n/2+b_M/8+m/M\},\qquad
 \sum_{i=M}^e a_i^2=\frac{1024 f_M}{\sqrt M}\le\frac{512}{\sqrt M}. \tag{A2}
$$

This prices calls, not distinct positions. $\square$

### Lemma 2. Absolute error before any motion estimate

For each fixed instance, $\sum_N\mathbb E E_N^*<\infty$. Each comparison (4) has nonincreasing objective and is self-contracted.

**Proof.** Fix $N$ and write $Y_i=Y_i^N$. The minimizer exists by compactness, is unique by strong convexity, and varies continuously with the previous point and step: each subsequential limit minimizes the limiting problem. For fixed $F$, $Y_i$ is therefore $\mathcal H_i$-measurable by induction, though not computable by the rule. At zero step $Y_i=Y_{i-1}$. Compare the minimum to the value at $Y_i+\theta(w-Y_i)$, $w\in D$, $0<\theta\le1$. Convexity, division by $\theta$ and passage to zero give $\langle Y_{i-1}-Y_i,w-Y_i\rangle\le a_i(F(w)-F(Y_i))$, hence

$$
 \|Y_i-w\|^2+\|Y_i-Y_{i-1}\|^2+2a_i(F(Y_i)-F(w))\le\|Y_{i-1}-w\|^2. \tag{A3}
$$

Use $w=Y_{i-1}$ for monotonicity, with identity at a hold. For $N-1\le l\le r\le s$, sum from $l+1$ through $r$ with $w=Y_s$. All gap terms are nonnegative, giving $\|Y_r-Y_s\|\le\|Y_l-Y_s\|$. This future comparator is used only pathwise.

For the stochastic calculation put $Z_i=\|X_i-Y_i\|^2$, $\xi_i=G_i-g_i$. Use projection against $Y_i$, global support at $X_{i-1}$, then (A3) with $w=X_{i-1}$:

$$
 \begin{aligned}
 Z_i&\le\|X_{i-1}-Y_i\|^2+2a_i(F(Y_i)-F(X_{i-1}))
       -2a_i\langle\xi_i,X_{i-1}-Y_i\rangle+a_i^2\|G_i\|^2,\\
 Z_i-Z_{i-1}&\le-\|Y_i-Y_{i-1}\|^2-2a_i\langle\xi_i,X_{i-1}-Y_i\rangle+a_i^2\|G_i\|^2 .
 \end{aligned} \tag{A4}
$$

Indeed the proposal minus its projection, $v=X_{i-1}-a_iG_i-X_i$, contributes discarded slack $\|v\|^2+2\langle v,X_i-Y_i\rangle\ge0$ by the projection normal inequality. It is not centered. Compare OPW (4.2) and the pre-reply proximal competitor in (B.10); here the competitor advances from the preceding comparison point.

For deterministic $u>0$ set $\tau=\inf\{s\ge N: Z_s>u^2\}$ with empty infimum $\infty$. For $N\le i\le n$ use

$$
 I_{N,i}=\mathbf1\{\max_{N-1\le v<i}Z_v\le u^2\},\qquad
 \sum_{i=N}^n I_{N,i}(Z_i-Z_{i-1})=Z_{\tau\wedge n},\quad Z_{N-1}=0. \tag{A5}
$$

This includes the crossing edge, also after equality. In a slot in block $M$ the coefficients of $\xi_i$ and $\|G_i\|^2$ are respectively $-2I_{N,i}\alpha_M\chi_i(X_{i-1}-Y_i)$ and $I_{N,i}\alpha_M^2\chi_i$, zero off slots. Both are bounded and pre-reply. Since $E_i\xi_i=0$, (1) and (A4) give $u^2\mathbb P(\tau\le n)\le 2\mathbb E\sum_{i=N}^n I_{N,i}a_i^2$. Increase $n$ and use only the ordinary cap in (A2):

$$
 Q_N:=\mathbb E\sum_{i\ge N}a_i^2\le\frac{512N^{-1/2}}{1-2^{-1/2}},\qquad
 \mathbb P(E_N^*>u)\le\min(1,2Q_N/u^2),\qquad
 \mathbb E E_N^*\le2\sqrt{2Q_N}. \tag{A6}
$$

The last inequality integrates the tail on either side of $\sqrt{2Q_N}$, with zero immediate if $Q_N=0$. The bound is summable over dyadic $N$. This is not yet relative accuracy. $\square$

### Lemma 3. Observable motion finances the weighted squares

For the same rule and each instance, $\mathbb E\sum_{i\ge1}\sqrt i\,a_i^2<\infty$.

**Proof.** Fix one finite $n$ for all comparisons. For the eight unit directions $\mathcal U$ equally spaced around the circle define, using only actual destinations,

$$
 p_v(u)=\min_{v\le s\le n}\langle u,X_s\rangle,\qquad
 W_M=\sum_{u\in\mathcal U}(p_e(u)-p_{M-1}(u)),\qquad e=\min(2M-1,n).
$$

Every increment is nonnegative. The following is a planar version of DDCL's exact tail-width argument (Theorem 3.3, (3.6), (3.22)), transferred back with error:

$$
 D_M^n\le8W_M+9E_M^*,\qquad \sum_{M\le n}W_M\le8\sqrt2. \tag{A7}
$$

Choose $t$ attaining $D_M^n$. Use just the comparison from $M$ and put $v_s=Y_s^M-X_{M-1}$, $d=\|v_t\|\ge D_M^n-E_M^*$. If $d=0$ the first inequality follows already. Otherwise for $e\le s\le n$, self-contraction gives $\|v_t-v_s\|\le\|v_s\|$, hence $\|v_s\|\ge d/2$. For $e\le r\le s\le n$ the same inequality with $r$ in place of $t$ yields $2\langle v_r,v_s\rangle\ge\|v_r\|^2$. Thus their directions lie on an arc of length at most $\pi/2$: unwrap angles into a semicircle about one direction, then every pair differs by at most $\pi/2$. Some grid direction $u$ lies within $\pi/8$ of the arc midpoint. Every $v_s$ in this tail projects onto it by at least $d\cos(3\pi/8)/2\ge d/8$.

Now $p_{M-1}(u)\le\langle u,X_{M-1}\rangle$, while $p_e(u)\ge\langle u,X_{M-1}\rangle+d/8-E_M^*$. Thus $W_M\ge d/8-E_M^*$, proving the first bound even for $t=e$. Consecutive blocks meet at the same actual suffix boundary; per direction the sum telescopes to $p_n(u)-p_1(u)\le\sqrt2$ for $n\ge2$. The comparison paths do not concatenate.

For $K>0$ let $\omega_M=(1024/K)\sum_{i=M}^e \chi_i\sqrt{i/M}$, and set $\omega_M=0$ otherwise. The exact weighted cost in this block is $\omega_M f_M$, with $0\le\omega_M\le1024\sqrt2$. Write $M(i)$ for the block of $i\ge2$. Only after taking nonnegative differences can we cap the varying prices:

$$
 \sum_{M\le n}\omega_M W_M
 =\sum_{u\in\mathcal U}\sum_{i=2}^n\omega_{M(i)}(p_i(u)-p_{i-1}(u))
 \le1024\sqrt2\cdot8\sqrt2. \tag{A8}
$$

By (A2) and (A7),

$$
 \sum_{i=1}^n\sqrt i\,a_i^2\le4\sum_{M\le n}\omega_M W_M+
 1024\sqrt2\sum_{M\le n}\left(\tfrac92 E_M^*+b_M/8+m/M\right). \tag{A9}
$$

These prices and extrema are retrospective, never multipliers of centered terms. Since $m/M\le M^{-3/8}+M^{-1}$, Lemma 2 bounds the expected right side uniformly in $n$. Apply monotone convergence to the left side, not to differences of minima. $\square$

### Lemma 4. Simultaneous accuracy for the progress test

For the fixed instance, with probability one along dyadic $N$, $E_N^*/b_N\to0$ and eventually $\|T-\bar g\|\le b_N/8$ in block $N$, where $\bar g=P^{-1}\sum_{i=N}^{r_0}g_i$.

**Proof.** Charge each edge for every origin still using it. For $i\ge2$, summing a geometric progression gives

$$
 \sum_{N\le i}\sqrt N=\frac{\sqrt{M(i)}-1}{1-2^{-1/2}},\qquad
 \sum_N Q_N/b_N^2=\mathbb E\sum_{i\ge2}a_i^2\sum_{N\le i}\sqrt N<\infty. \tag{A10}
$$

The exchange is nonnegative and the bound follows from Lemma 3. More explicitly, at a finite cut and thresholds $u_N=\epsilon b_N$, summing stopped (A4) with weights $\sqrt N$ gives on edge $i$ the pre-reply coefficients

$$
 -2a_i\sum_{N\le i}\sqrt N I_{N,i}(X_{i-1}-Y_i^N),\qquad
 a_i^2\sum_{N\le i}\sqrt N I_{N,i} \tag{A11}
$$

on the innovation and raw square. Each stopped difference telescopes from its own zero. This multiplicity pays for whole forward tails, not extra oracle calls and not one separate maximal estimate per destination. Apply (A6) at $u_N$ and sum over $N$ by (A10); for each positive rational $\epsilon$ only finitely many exceedances occur almost surely, by the union bound on tails of a summable series.

On probes all conditional means support at the same anchor, so their realized average does also. It need not equal $E_N T$. With $p_i^0=\mathbf1\{N\le i\le r_0\}$, the squared norm of the averaged probe noise has cross coefficient $2p_i^0\sum_{s<i}p_s^0\xi_s/P^2$ on $\xi_i$ and diagonal coefficient $p_i^0/P^2$ on $\|\xi_i\|^2$. The former is pre-reply and square integrable by finite summation. Conditional centering and $E_i\|\xi_i\|^2=E_i\|G_i\|^2-\|g_i\|^2\le2$ yield, with no opening mask,

$$
 E_N\|T-\bar g\|^2\le2/P,\qquad
 \mathbb P(\|T-\bar g\|>b_N/8)\le128/(P b_N^2). \tag{A12}
$$

Again the probabilities sum since $P=N/2$. Intersect these events of eventual control, the rational-threshold events and the countably many per-edge and prefix identities. On this event Lemma 5 may select any executed endpoint. We never condition on the completed feedback schedule. $\square$

## B. One public protocol for both energy regimes

The construction follows OPW §3.1, Lemmas B.9–B.10 and Appendix E. Unlike an implication from their logarithmic conclusion, the argument below uses the prescribed factor to set the plateau heights in (8).

### Lemma 6. Admissibility and the vertical coordinate

Equations (8)–(11) with (B1) define a fixed admissible instance. Under each policy $W_t:=|V_t|>0$ for all $t\ge0$ almost surely.

**Proof.** Complete (9) on $w\ge0$ by

$$
 \psi(w)=\begin{cases}
 0 & w=0,\\
 \beta_1 & w\ge2\rho_1,\\
 \beta_j & \rho_j/2\le w\le2\rho_j,\\
 \beta_{j+1}+(\beta_j-\beta_{j+1})(3r^2-2r^3),\quad r=4w/\rho_j-1
    & \rho_j/4\le w\le\rho_j/2,
 \end{cases}\qquad j\ge1. \tag{B1}
$$

At $2\rho_{j+1}=\rho_j/4$ the formulas agree, as at all other joins. The heights strictly decrease to zero with $j$. Since $0\le6r(1-r)\le3/2$ on $[0,1]$, transition slopes in $w$ are at most $6/A_j<1$ and nonnegative. Between positive arguments only finitely many joins intervene; continuity at zero extends the Lipschitz bound there. Thus $0<\psi(w)\le\min(w,\beta_1)$ for $w>0$. The derivative $\phi'(v)=\operatorname{sgn}(v)\psi(|v|)$ is nondecreasing, including at zero. Hence $F$ is convex on the plane, has unique minimum zero at the center, and is Euclidean Lipschitz with constant at most $\sqrt{1+\beta_1^2}/2<1$ by Cauchy–Schwarz.

For every finite public prefix, even an unreachable one, use its last square state and commitments in (10)–(11). Use one uniform on $[0,1)$ cut at $p_i/2,p_i$ for $J_i$ and another plus $1/2$ for $L_i$. These are Borel maps, including $q_i=0$ at zero step. Integrating indicators against fixed product Lebesgue measure gives a Borel kernel. This finishes the specification before any policy choice. Now take any policy and independent uniform pairs, fresh across calls and independent of its private source. By recursion the pre-reply inputs depend only on that source and earlier pairs. Integrating the new pair conditional on $\mathcal H_i$ gives exactly the specified law; the kernel sees no private random variable.

By symmetry, $\mathbb E L_i=1$, $\mathbb E L_i^2=13/12$ and $p_iq_i^2\le1/2$ (zero at a hold),

$$
 g_i=\tfrac12(\operatorname{sgn}(U_{i-1}),\phi'(V_{i-1})),\qquad
 E_i\|G_i\|^2\le\tfrac14+\tfrac12+\tfrac{13}{48}=\tfrac{49}{48}<2. \tag{B2}
$$

The scalar supporting inequalities for absolute value and $\phi$ give global support, including at the boundary. Let $C$ denote projection onto $[-1/2,1/2]$, $z_i=U_{i-1}-a_i\operatorname{sgn}(U_{i-1})/2$ and $\lambda_i=a_iL_i/2$. The actual projected coordinates are

$$
 U_i=C(z_i-a_iJ_iq_i),\qquad
 V_i=C\big(\operatorname{sgn}(V_{i-1})[W_{i-1}-\lambda_i\psi(W_{i-1})]\big). \tag{B3}
$$

At zero step both hold, though the reply need not vanish. From $W_{i-1}>0$ at positive step, hitting zero requires exactly $L_i=2W_{i-1}/(a_i\psi(W_{i-1}))$ since zero is interior. This has conditional probability zero. Induct from $(U_0,V_0)=(1/2,-1/2)$ and take a countable union. Early reversals and saturation are allowed. $\square$

### Lemma 7. Divergent energy gives recurrent shocks

Almost surely on $\{\mathcal E=\infty\}$ the first implication of (12) holds.

**Proof.** The sums of $e_i$ and $b'_i$ diverge together pathwise: infinitely many terms at least $1/2$ force both, otherwise only finitely many finite terms change. Define a marked success observable by $\mathcal H_{i+1}$,

$$
 D_i=\{a_i>0,\ |a_i(G_i^{(1)}-g_i^{(1)})|=s_i,\ |U_i|\ge s_i\},\quad
 P_i=\mathbb P(D_i\mid\mathcal H_i),\qquad Q'_n=\sum_{i=1}^nP_i,\quad Q'_0=0.
$$

For $a_i>0$, at least one of $z_i\pm s_i$ has magnitude at least $s_i$. Projection preserves this inequality even for $s_i=1/2$. Thus $p_i/2\le P_i\le p_i$, also at zero. Since $s_i^2\le d_i/\sqrt i$ and $d_i\ge1$,

$$
 p_i\ge\min(1/4,e_i/(2d_i))\ge b'_i/(2d_i),\qquad
 b'_i/d_i=(d_i-d_{i-1})(1+d_{i-1}/d_i),\qquad Q'_n\ge(d_n-1)/4. \tag{B4}
$$

For deterministic $L\ge1$ let $\tau_L=\inf\{i:Q'_i\ge L\}$, infinite on a miss. Retain the crossing. The centered sum through $n$ satisfies

$$
 M_{L,n}=\sum_{i\le n}\mathbf1_{\{Q'_{i-1}<L\}}(\mathbf1_{D_i}-P_i),\qquad
 \mathbb E M_{L,n}^2=\mathbb E\sum_{i\le n}\mathbf1_{\{Q'_{i-1}<L\}}P_i(1-P_i)\le L+1/4. \tag{B5}
$$

Earlier increments and the mask are pre-reply; the crossing overshoot is at most $1/4$. Reaching $L$ by $n$ with at most $L/2$ successes through $\tau_L$ entails $M_{L,n}\le-L/2$, with probability at most $4(L+1/4)/L^2$. Let $n$ increase, then sum over $L=2^k$, $k\ge1$. Almost surely only finitely many such shortfalls occur. On divergence, $d_i\to\infty$ and every level is reached by (B4), so there are infinitely many successes. At their paid destinations,

$$
 R_i\ge i^{1/4}s_i/2=\tfrac12\min(i^{1/4}/2,\sqrt{d_i})\longrightarrow\infty. \tag{B6}
$$

No conditional mean was taken given the energy event. $\square$

### Lemma 8. Finite energy leaves a plateau gap

On the no-zero event of Lemma 6, $\mathcal E<\infty$ implies the second line of (12).

**Proof.** Fix such a path. Then $a_i\to0$. For fixed $r\le t$, Cauchy–Schwarz and $\sum_{i\le t} i^{-1/2}\le2\sqrt t$ give

$$
 \sum_{i=1}^t a_i\le\sum_{i<r}a_i+
 \left(\sum_{i\ge r}e_i\right)^{1/2}(2\sqrt t)^{1/2},\qquad
 \sum_{i=1}^t a_i=o(t^{1/4}). \tag{B7}
$$

Divide first by $t^{1/4}$ and take $t\to\infty$, then $r\to\infty$. Eventually $\lambda_i\le1/2$. By (B3) and $\psi(w)\le w$, $W_i=W_{i-1}-\lambda_i\psi(W_{i-1})\in[W_{i-1}/2,W_{i-1}]$ without the projection changing the proposal. This late cutoff is pathwise, not used to center noise.

The strictly decreasing function $H(w)=\int_w^{1/2}ds/\psi(s)$ is finite at every $0<w\le1/2$. By Lipschitzness $\psi(W_i)\ge(1-\lambda_i)\psi(W_{i-1})$. Thus by monotonicity,

$$
 H(W_i)-H(W_{i-1})\le\frac{W_{i-1}-W_i}{\psi(W_i)}\le2\lambda_i\le3a_i/2,
 \qquad H(W_t)=o(t^{1/4}) \tag{B8}
$$

by summing from the late cutoff, using its finite initial value and (B7). Holds cost time but contribute zero to this difference. Both integrations below fit since $2\rho_1=1/4\le1/2$:

$$
 H(\rho_j)\ge\int_{\rho_j}^{2\rho_j}\frac{ds}{\beta_j}=A_j,\qquad
 \phi(\rho_j)\ge\int_{\rho_j/2}^{\rho_j}\beta_j\,ds=\rho_j\beta_j/2. \tag{B9}
$$

Now $H(W_{t_j})=o(A_j)$, hence $W_{t_j}>\rho_j$ eventually. The point before reply $T_j$ is precisely $X_{t_j}$, and $t_j^{1/4}/A_j=(1-A_j^{-4})^{1/4}\to1$. Using (8) at that paid index,

$$
 \frac{R_{t_j}}{c_{t_j}}\ge\frac{R_{t_j}}{C_{t_j}}
 \ge\frac{t_j^{1/4}}{A_j}\frac{\rho_j^2}{4C_{t_j}}\ge\frac1{8\rho_j}\longrightarrow\infty. \tag{B10}
$$

No comparison of adjacent factors is valid in general or needed here. $\square$
