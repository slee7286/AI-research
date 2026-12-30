# Which last-iterate rates can one schedule attain?

**Model.** Start at $x_1=(1,0)$ on $D=[0,1]^2$. For convex globally 1-Lipschitz $f:\mathbb R^2\to\mathbb R$, put $f_*=\min_D f$, $\Delta_k=f(x_k)-f_*$. Use Euclidean projection $x_{k+1}=\Pi_D(x_k-a_kG_k)$ and an infinite deterministic sequence of finite $a_k\ge0$. A protocol fixed before draws may use time and pre-response history $\mathcal F_k$ including $x_k,a_k$. Require $G_k$ measurable at $k+1$, with $\mathbb E_k G_k\in\partial f(x_k)$ (global) and $\mathbb E_k\|G_k\|^2\le2$ almost surely, conditioning on $\mathcal F_k$.

**Theorem 1.** For positive finite nondecreasing $L_n$ ($n\ge1$) with $L_n/n$ eventually nonincreasing to zero, set $B_n=(L_n/n)^{1/4}$. Exactly when $\sum 1/(nL_n)<\infty$, some horizon-free schedule depending only on the target guarantees $\Delta_n=o(B_n)$ almost surely on every instance. The same criterion holds for $O(B_n)$, allowing random eventual constants and a separate event per instance. At divergence each schedule admits one fixed instance with $\limsup_n\Delta_n/B_n=+\infty$ almost surely.

We adapt the envelope and lower-bound mechanisms of Ou, Paudice and Wang (§§3–4, Apps. B, E).[1] We give the weighted prefix estimates directly rather than invoke the discrete Hardy criterion (Okpoti, Persson and Wedestig, Theorem 1(i), $p=q=s=2$).[2]

## Sufficiency

**Distance.** Take $r_k=1/B_k$, $a_k=r_k/k$. For any history-measurable $z\in D$, nonexpansiveness, expansion and the conditional support inequality give
$$
\mathbb E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(f(x_k)-f(z))+2a_k^2.
$$
The box and moment bound ensure integrability. With $z$ a minimizer, sum expectations to get $\sum a_k\mathbb E\Delta_k<\infty$ since $a_k^2\le k^{-3/2}/\sqrt{L_1}$.

**Drift.** Let $Y_\lambda(x)=\min_{z\in D}\{f(z)-f_*+\|x-z\|^2/(2\lambda)\}$, $x=x_k$, $\lambda=B_k$, $\mu=B_{k+1}$. Compactness, continuity and strict convexity give a unique minimizer $w$, continuous in $x$ (every subsequential limit minimizes), hence known. Testing at $x$ gives $f(x)-f(w)\ge\|x-w\|^2/(2\lambda)$. Test at $w$ next and use Distance:
$$
\mathbb E_kY_\mu(x_{k+1})-Y_\lambda(x)\le(\lambda-\mu-a_k)\|x-w\|^2/(2\lambda\mu)+a_k^2/\mu.
$$
Eventually $1\le q=\lambda/\mu\le(1+1/k)^{1/4}\le1+1/(4k)$ by both monotonicities and concavity, so $\lambda-\mu\le\lambda/(4k)\le a_k$. Thus $Z_k=r_kY_{B_k}(x_k)\in[0,r_k\Delta_k]$ satisfies
$$
\mathbb E_kZ_{k+1}-Z_k\le(q-1)Z_k+q^2/(kL_k)\le a_k\Delta_k/4+\sqrt2/(kL_k)=:C_k.
$$

**Crossings.** At finite mass $\sum\mathbb E C_k<\infty$. Also $\sum\mathbb E Z_k/k<\infty$, so along deterministic $n\to\infty$, $\mathbb E Z_n\to0$ by harmonic divergence. For first $\tau\ge n$ with $Z_\tau\ge\epsilon>0$ (infinity if absent), sum the drift with indicator $1_{\tau>k}$ to get
$$
\epsilon\Pr(\tau\le N)\le\mathbb E Z_{\tau\wedge N}\le\mathbb E Z_n+\sum_{k=n}^{N-1}\mathbb E C_k.
$$
Send $N$ then subsequential $n$ to infinity: infinitely many hits have probability zero. Intersect for $\epsilon=1/j$, $j\ge1$. Lipschitzness and both nonnegative envelope terms give $\Delta_k/B_k\le Z_k+\sqrt{2Z_k}\to0$ almost surely, hence also big-O.

## Necessity

Fix the schedule first. The objective, oracle law and any design indices are fixed before sampling; shock times can be random.

**Enlargement.** At divergence put $w_n=1/(nL_n)$, $P_n=\sum_{i\le n}w_i$, $M_n=1+L_nP_n$. Dini's comparison gives $\sum w_n/P_n=\infty$: each successive doubling of $P$ contributes at least half. Thus $M$ increases, $P_n\le M_n/L_n\le2P_n$ and $u_n=1/(nM_n)$ has divergent sum. The increment of $M_n/n$ is eventually negative:
$$
(L_n/n-L_{n-1}/(n-1))P_{n-1}+1/n^2-1/[n(n-1)]<0.
$$
A positive limit would make $u$ summable. Hence $T_n=(M_n/n)^{1/4}$ eventually decreases to zero while $T_n/B_n\to\infty$. Split at $E=\sum(a_k/T_k)^2$; write $A_n=\sum_{k<n}a_k$.

**Shocks.** If $E=\infty$, use this construction for heights $h_k=T_k$. For any deterministic positive heights take $f(t,s)=|t|$. At zero steps return $(1,0)$ with no shock. Otherwise put $d=1+h_k/a_k$, returning first component $1-d$ with probability $p_k=1/(1+d^2)$ and $1+1/d$ otherwise, second component zero. Independent uniforms with past uniforms as history give conditional mean $(1,0)$ (support even at zero), raw moment $[(1-d)^2+(d+1)^2]/(1+d^2)=2$ (one at zero steps). With $p_k=0$ at zero steps,
$$
p_k=\frac{a_k^2}{a_k^2+(a_k+h_k)^2}\ge\tfrac15\min(1,a_k^2/h_k^2).
$$
Divergent energy implies divergent truncated sum, hence infinitely many shocks almost surely by independent Borel–Cantelli. Each adds $h_k$ before clipping, so $\Delta_{k+1}\ge\min(1,h_k)\ge T_{k+1}$ on late shocks.

**Movement.** If $E<\infty$, $H=\max(1,\sup a_k)<\infty$ since $a_k\le\sqrt E T_k$. For $W_m=\sum_{n\le m}u_n$,
$$
\sum_{n\le m}u_n T_n A_n=\sum_{k<m}(a_k/T_k)T_k\sum_{k<n\le m}n^{-5/4}M_n^{-3/4}\le4\sqrt{E W_m}.
$$
Indeed the inner sum times $T_k$ is at most $4T_k k^{-1/4}M_k^{-3/4}=4\sqrt{u_k}$ by integral comparison; use Cauchy–Schwarz. Since $W_m\to\infty$, $\liminf T_n A_n=0$.

**Staircase.** For $b_j=4^{-j}$, $j\ge1$, choose strictly increasing $N_j$ with $m_j=T_{N_j}/b_j$ satisfying
$$
Hm_j\le b_j/8,\qquad m_j A_{N_j}\le b_j/16,\qquad m_j\le m_{j-1}/2\quad(j>1\text{ for the last}).
$$
Decay ensures the outer conditions on a tail; use the liminf there for the middle one. More generally, given positive slopes obeying these three inequalities, let $g=m_j$ on $(b_j/2,2b_j]$, $m_1$ above and zero on nonpositive inputs. The bands abut. Since $g$ increases weakly in $[0,1]$-valued steps, $f(t,s)=\int_0^t g(v)\,dv$ is convex, globally 1-Lipschitz with minimum zero and deterministic legal support $(g(t),0)$ even at jumps. The first coordinate $y$ moves down by at most $y/4$ per step by the first constraint, without clipping. At first entry $e$ into $[0,2b_j]$, $e>1$ since $y_1=1$, so $y_e\ge3y_{e-1}/4>3b_j/2$. From entry through iterate $N_j$ the drop is at most $m_j A_{N_j}$. Thus $y_{N_j}>b_j$ even if no entry occurred; integration gives $\Delta_{N_j}\ge m_j b_j/2$, here $T_{N_j}/2$.

**Conclusion.** Either branch gives infinitely many $n$ with $\Delta_n/B_n\ge T_n/(2B_n)$ on one probability-one event, proving infinite limsup and excluding big-O.

## Corollary: no common schedule

For each schedule we can even choose a **finite-mass** profile and one instance before draws giving that infinite limsup almost surely.

**Pilot.** Use $L_n^0=\log n(\log\log n)^2$ from 16 on, constant earlier; it increases weakly, its ratio to $n$ eventually decreases to zero and the mass is finite by the integral test. Write $B_n^0=(L_n^0/n)^{1/4}$. If $\sum(a_n/B_n^0)^2=\infty$, end successive blocks $r\ge1$ when the block sum truncated termwise at one first reaches $r^2$. Use Shocks with $h_n=\min(1,rB_n^0)$ there. Since $\min(1,a_n^2/h_n^2)\ge r^{-2}\min(1,a_n^2/(B_n^0)^2)$, each block contributes at least $1/5$ in probabilities. Independent shocks recur almost surely with $\Delta_{n+1}/B^0_{n+1}\ge\min(1/B_n^0,r)\to\infty$ along them.

**Prefix.** Otherwise $H<\infty$. Let $c_k=2^{-k/4}A_{2^k}$ and $e_i^2$ be pilot energy over $2^i\le n<2^{i+1}$, $i\ge0$, $e_i\ge0$. Block Cauchy–Schwarz, using $\sum_{2^i\le n<2^{i+1}}(B_n^0)^2\le 2^{i/2}\sqrt{L^0_{2^k}}$ for $i<k$, gives
$$
c_k/(L^0_{2^k})^{1/4}\le\sum_{i<k}2^{-(k-i)/4}e_i.
$$
The right side is square summable by the triangle inequality in $\ell^2$ and geometric summability. Hence $\sum_{k\ge4} c_k^2/(\sqrt k\log k)<\infty$, so $\liminf k^{1/4}c_k=0$ by divergence of $\sum 1/(k\log k)$.

**Diagonal.** Choose strictly increasing $k_j\ge j$, $N_j=2^{k_j}$, $D_j=(j^2 k_j/N_j)^{1/4}$, $m_j=4jD_j/b_j$ satisfying the three Staircase constraints. For fixed $j$ use exponential decay, then $D_j A_{N_j}=\sqrt j\,k_j^{1/4}c_{k_j}$ arbitrarily small. Put
$$
1/L_n=\sup_{j\ge1}\min(1,N_j/n)/(j^2k_j).
$$
This is positive, bounded and nonincreasing; $n/L_n$ is nondecreasing and at $N_j$ at least $D_j^{-4}\to\infty$. Bounding the supremum by a sum and splitting each term at $N_j$ bounds mass by $\sum_j(2+\log N_j)/(j^2k_j)<\infty$. Now $B_{N_j}\le D_j$, so Staircase gives $\Delta_{N_j}\ge2jD_j\ge2jB_{N_j}$ without testing energy again.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
