# From a finite Huber example to one slow discrete trajectory

30 December 2026 · ICML D1 · [Registration](../experiments/discrete-slow-descent-attribution.md) · [Edition, searches and exclusions](../experiments/discrete-slow-descent-attribution-sources.json)

**Decision.** Credit CR for the one-horizon Huber coordinate, not for a recurrent lower bound. A fixed copy can converge too fast (§2). Yet one can preserve its entire terminal contribution at each of infinitely many scales: translate the coordinates on the *same line* and take the supremum of their **slopes** (§3). This is a short additional argument, not direct coverage or a claim to priority. Written level 2.

## 1. What the discrete proof supplies

Condat and Richtárik (CR), *Exact Last-Iterate Bounds and Optimal Stepsizes for Proximal Stochastic Gradient Descent*, arXiv:2611.32428v1. The PDF dates the manuscript Nov 23; the history lists submission Nov 24, 2026.[43][44]
This is the **lower construction** after (45), not the [previous comparison](projected-envelope-credit.md) to a noisy-step **upper** inequality. CR attribute the smooth lower instance for uniform variance to Grimmer and Shen and spell out the coordinates for nonuniform variance.[44] The comparison here is to the proof as printed by CR, not a priority claim for its authors.

| CR v1 | What survives with zero noise |
|---|---|
| Assumption 1.1 p. 2, (1)–(2) and following paragraphs p. 3; (4)–(5) p. 4.[44] | Fix $T\ge1$, deterministic start within $D$ of a minimizer and a predetermined positive list, possibly depending on $T$. Write $\ell>0$ for CR's smoothness $L$, $S_t=\sum_{k=t}^{T-1}\gamma_k$. With $R=0$, errors zero, (1) is ordinary gradient descent. Zeros are removable identities. |
| Theorem 1.2(ii), (8)–(10) p. 5; Corollary 4.1 proof p. 18.[44] | General composite attainment for dimension at least $T+1$ gives a terminal instance per list. Its deterministic coordinate uses the **prox** of $D|z|/(2S_0)$ and ends at $D/2$. Do not replace this operation by a general subgradient step. |
| Proposition 3.4 (29) p. 12; (34) p. 14; §4, paragraph immediately after (45) p. 19.[44] | Smooth upper bound assumes $\ell\gamma_t+\gamma_t/(2S_t)\le2$. The matching construction omits zero-variance coordinates. For $D>0$ the one remaining Huber coordinate starts at $D$, threshold $\zeta=D/(1+2\ell S_0)$, terminal contribution $D^2/(4S_0+2/\ell)$. This is the last objective, not squared distance. |

There is no accuracy input: the list fixes the threshold **before that run**, then the display evaluates at its end. The warning on p. 18 concerns the noisy family.[44] For the smooth deterministic coordinate the dependence can be checked directly: even at fixed $D,\ell$, extending a list by one positive step strictly decreases $\zeta$. The upper bound in (29) cannot reverse these quantifiers.

## 2. Substituting a schedule: what fails directly

Use the [Theorem 1](../paper/last-iterate-sgd/README.md) unit square. For $n\ge1$ let $L_n$ be finite, positive and nondecreasing, with $L_n/n$ eventually nonincreasing to zero. Put $B_n=(L_n/n)^{1/4}$, $w_n=1/(nL_n)$, and suppose $\sum_n w_n=\infty$. Fix a deterministic sequence of finite $a_n\ge0$ with $\sum_n a_n=\infty$ and $E=\sum_n(a_n/B_n)^2<\infty$. Set

$$
 A_n=\sum_{k<n}a_k,\qquad H=\max(1,\sup_k a_k)<\infty,
$$

since $a_k\le\sqrt E B_k$ and $B$ is bounded. We seek one objective chosen now, before play and independently of a requested multiple or starting index. The gap refers to the iterate **before** step $a_n$.

**One prefix.** For $s=A_n>0$, take the positive steps strictly before $n$ in order. Their number is $T$, their total is CR's $S_0=s$; after each deletion keep the original target index $n$. Put $\ell=1/H$. Each retained step satisfies (5) since its two terms are at most $1$ and $1/2$. With start $D\in(0,1]$ the smooth coordinate after (45) has

$$
 \lambda=\frac{D}{H+2s},\qquad \zeta=H\lambda,\qquad
 u_k=D-\lambda A_k\quad(1\le k\le n).
$$

Indeed $u_n=(D+\zeta)/2\ge\zeta$, so all candidate points lie on the linear facet of (34), derivative $\lambda$; substitution verifies every update including zeros. Projection changes nothing. Its minimum is zero and its final objective is

$$
 \lambda u_n-H\lambda^2/2=\lambda D/2=\frac{D^2}{4s+2H}. \tag{A}
$$

For $D=1$ this even has the right start. But for **each** $n$ the proof chooses a threshold depending on $A_n$. Infinite total steps force these thresholds to zero. The limiting loss would vanish identically.

**A fixed copy really can fail.** Take $L_n=1$, $a_n=n^{-7/8}$. The mass and steps diverge, the energy is $\sum n^{-5/4}<\infty$, and $A_n\ge 8(n^{1/8}-1)$. For *any* fixed centered Huber (34) with $\ell,\zeta>0$, $\ell\zeta\le1$, start at 1. The projected positive coordinate must enter $[0,\zeta]$: otherwise its constant slope $\ell\zeta$ exhausts the start. It never increases. Thereafter it is multiplied by $(1-\ell a_k)_+\le e^{-\ell a_k}$ each step, including absorption at zero. The gap is eventually at most a constant times $e^{-2\ell A_n}$, hence $\Delta_n/B_n\to0$. This defeats reuse of that family member, not existence of another objective on this schedule.

## 3. Keeping the finite lower bounds on one line

**Select once.** We need only the [strict-prefix estimate](published-discrete-clock.md#4-reverse-check-and-a-failed-shortcut). For completeness let $W_m=\sum_{n\le m}w_n$. In $\sum_{n\le m}w_nB_n A_n$ the coefficient of $a_k/B_k$ is

$$
 B_k\sum_{k<n\le m} n^{-5/4}L_n^{-3/4}
 \le 4B_k L_k^{-3/4}k^{-1/4}=4\sqrt{w_k}.
$$

By Cauchy–Schwarz the weighted average is at most $4\sqrt{E/W_m}\to0$, so $\liminf B_n A_n=0$. Because $B_n\to0$ and $A_n\to\infty$, choose strictly increasing $n_j$ for $j\ge1$ with

$$
 r_j=2^{-j},\quad s_j=A_{n_j}>0,\quad (4s_j+2H)B_{n_j}\le r_j^2/j.
$$

For example take the first eligible index past the preceding one. This uses the existing time selection, not an enlarged target. Apply (A) with $D=r_j$, $s=s_j$; denote its parameters by $\lambda_j,\zeta_j$. The caps $\lambda_j$ decrease strictly.

**First missing construction after (45).** Instead of choosing one threshold or summing losses in new dimensions, put the positive half of coordinate $j$ at offset $r_j$. Define for real $z,v$

$$
 h_j(z)=\min\{\lambda_j,(z-r_j)_+/H\},\qquad h(z)=\sup_{j\ge1} h_j(z),\qquad
 f(z,v)=\int_0^z h(t)\,dt. \tag{B}
$$

The supremum preserves monotonicity and the common Lipschitz constant $1/H$ (bound every increment from above before taking the supremum). Also $0\le h\le\lambda_1\le1$, with $h=0$ on the negative half-line and at zero. Thus $f$ is globally convex and 1-Lipschitz on the plane; the fixed supporting slope is its gradient $(h(z),0)$. The square minimum is zero. No scale index or threshold is supplied to the oracle at run time.

**Why the other scales do not destroy (A).** On $[r_j+\zeta_j,2r_j]$ the slope equals $\lambda_j$: earlier ramps start at or above $2r_j$, later caps are smaller, and ramp $j$ has saturated. For each $k$, $P_k(z)=z-a_kh(z)$ is nondecreasing since $a_k\le H$. It fixes zero and does not increase a nonnegative input. Hence from $(1,0)$ the actual projected update has second coordinate zero and first coordinate

$$
 z_{k+1}=\min(1,\max(0,P_k(z_k)))=P_k(z_k).
$$

The comparison path $2r_j-\lambda_j A_k$ stays on the stated plateau through $n_j$ by (A), so it follows this same map, starting at $2r_j\le1$. Induction gives $z_{n_j}\ge r_j+u_{n_j}$ with $u$ from (A) for scale $j$. Integrating **only** $h_j$ from $r_j$ to that comparison endpoint recovers exactly (A). Consequently

$$
 \Delta_{n_j}=f(z_{n_j},0)\ge \frac{r_j^2}{4s_j+2H}\ge j B_{n_j}. \tag{C}
$$

Given any multiplier $c>0$ and starting index $N$, take $j>c$ with $n_j>N$. Neither choice changes (B). This is an unbounded normalized limsup on a single deterministic trajectory, not a sequence of finite-horizon suprema.

## 4. Reverse check: maximal displacement and objective area

Check (C) without invoking the comparison trajectory. At a step as large as $H$, every ramp obeys $Hh_i(z)\le\min\{r_i,(z-r_i)_+\}\le z/2$ for $z\ge0$. Thus even an arbitrarily large early step included in $H$ leaves at least half the input. That alone would not certify a late gap. Fix $j$ and truncate at $b=2r_j$. For $z\le b$ in the square, $h(z)\le\lambda_j$. Above $b$, coarser ramps contribute at most $(z-b)/H$ to the supremum and all other ramps at most $\lambda_j$. Therefore for every $a\in[0,H]$,

$$
 \min\{b,z-ah(z)\}\ge\min\{b,z\}-a\lambda_j.
$$

This charges only the part of a crossing below $b$, even at equality $a=H$. Summing from $z_1=1$ up to but excluding $a_{n_j}$ gives $z_{n_j}\ge b-s_j\lambda_j$. At each height $0<q\le\lambda_j$, the slope is at least $q$ from $r_j+Hq$ onward. The area under $h$ up to $z_{n_j}$ is thus at least

$$
 \int_0^{\lambda_j}(r_j-s_j\lambda_j-Hq)\,dq
 =r_j\lambda_j-(s_j+H/2)\lambda_j^2=r_j\lambda_j/2.
$$

The widths are nonnegative because $r_j=(H+2s_j)\lambda_j$. This recovers the same objective coefficient without using the source's formula for the value.

**Reverse attribution.** Reading back from (C), $j$ selects a preinstalled ramp, not a fresh problem. Removing (B) leaves only $T$ then a finite list then the one threshold in §1, with the clock from (4), not a loss valid for all requested multiples. CR supply the terminal coordinate.[44] The sparse selection and simultaneous comparison are extra; credit the combination as a short deduction. This does not replace the [short manuscript proof](../paper/last-iterate-sgd/main-proof.md), establish priority, or address private schedules, infinite energy or the stochastic upper bound. Both derivations are by one integrator; no outside or formal audit.

## Sources

[43] https://arxiv.org/abs/2611.32428
[44] https://arxiv.org/pdf/2611.32428v1
