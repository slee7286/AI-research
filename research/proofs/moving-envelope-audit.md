# Why conditional descent controls every last iterate

**Result: retain Theorem 1, (1) ⇒ (2). Written proof, level 2.** This checks [§1 of the manuscript](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass) as it stood at `ee0837ec4a9e27b36dc7530be385cceb9986d995`, lines 17–71. The conditional drift has a summable upper bound. The realized increment need not obey it, even eventually. The proof needs only the former. There is no change to the theorem or its attribution.

[Registration](../experiments/moving-envelope-last-iterate-audit.md) · [Edition and search record](../experiments/moving-envelope-last-iterate-audit-sources.json). The second calculations below are by the same integrator, not a specialist review or a Lean verification.

## 1. What has to converge (lines 17–43)

Fix positive finite nondecreasing $L_k$ with $L_k/k$ eventually nonincreasing to zero. Put

$$
 B_k=(L_k/k)^{1/4},\qquad w_k=1/(kL_k),\qquad r_k=1/B_k,\qquad a_k=r_k/k.
$$

Assume $\sum_k w_k<\infty$. This fixes one infinite deterministic schedule before any choice of instance. Fix **any one** such instance: a globally convex Euclidean 1-Lipschitz $f$ on the plane, $D=[0,1]^2$, $x_1=(1,0)$, $x_{k+1}=\Pi_D(x_k-a_kG_k)$. Given the pre-response filtration $\mathcal F_k$ containing $x_k,a_k$, require $G_k$ measurable at $k+1$, $s_k=\mathbb E_kG_k\in\partial f(x_k)$ globally and $\mathbb E_k\|G_k\|^2\le2$ almost surely. Here $\mathbb E_k$ conditions on $\mathcal F_k$. Dependence on the history and step is allowed. The claim is that $\Delta_k/B_k\to0$ almost surely, where $\Delta_k=f(x_k)-\min_D f$. No event common to different instances is needed.

## 2. The control uses the current gap (lines 49–55)

Fix a deterministic minimizer $z_*$ (compactness and continuity). Write $x=x_k$, $x^+=x_{k+1}$, $a=a_k$. Projection fixes $z_*$ and is nonexpansive. Expanding before conditioning gives

$$
 \mathbb E_k\|x^+-z_*\|^2
 \le \|x-z_*\|^2-2a\langle s_k,x-z_*\rangle+a^2\mathbb E_k\|G_k\|^2
 \le \|x-z_*\|^2-2a\Delta_k+2a^2.
$$

Indeed the supporting plane is at **$x$**, tested at $z_*$. Sum expectations from 1 to $N$. The terminal term is $-\mathbb E\|x_{N+1}-z_*\|^2$, not a gap at $N+1$. Thus

$$
 2\sum_{k=1}^N a_k\mathbb E\Delta_k
 \le \|x_1-z_*\|^2+2\sum_{k=1}^N k^{-3/2}/\sqrt{L_1}.
$$

The deterministic bound is on the **expectation** of the series. Tonelli gives $\sum a_k\Delta_k<\infty$ almost surely. This alone cannot finish the proof: a numerical sequence of normalized gaps equal to one at powers of two and zero otherwise has finite harmonic sum without a limit. That sequence is not asserted to be an SGD trajectory.

## 3. Keep the same residual in both estimates (lines 57–62)

For $b>0$ define $F_b(y)=f(y)-f_*+\|x-y\|^2/(2b)$ on $D$, with $f_*=\min_D f$. Its minimum is $Y_b(x)$. For deterministic $0<\mu\le\lambda$ use the minimizer $P$ for **$\mu$ at $x_k$**. It exists and is unique by compactness and strict convexity. A convergent subsequence of minimizers along inputs converging to $x$ must minimize at $x$ by continuity. Compactness and uniqueness therefore give continuity of the map, hence pre-response measurability. No minimizer depending on $G_k$ is used in a conditional cross term.

Let $v=(x-P)/\mu$. For $y\in D$ compare $F_\mu(P)$ to $F_\mu(P+t(y-P))$, $0<t\le1$. Convexity of $f$ and expansion give

$$
 0\le f(y)-f(P)-\langle v,y-P\rangle+t\|y-P\|^2/(2\mu).
$$

Send $t$ to zero. Taking $y=x$ and using the global support at $x$ gives $\mu\|v\|^2\le f(x)-f(P)\le\mu\langle s_k,v\rangle$. The support at $P$ need only hold on $D$, including at its boundary. Lower-bound $F_\lambda$ there by that affine support plus the penalty. Relax **only the minimization of the lower bound** to the whole plane. Its minimizer is $x-\lambda v$, giving

$$
 Y_\lambda(x)\ge f(P)-f_*+\langle v,x-P\rangle-\lambda\|v\|^2/2
 =Y_\mu(x)-(\lambda-\mu)\|v\|^2/2. \tag{A}
$$

At $x^+$ use $P$ as competitor, then $\|x^+-P\|^2\le\|x-P-aG_k\|^2$. Consequently

$$
 \mathbb E_kY_\mu(x^+)\le Y_\mu(x)-a\langle s_k,v\rangle+\frac{a^2}{2\mu}\mathbb E_k\|G_k\|^2
 \le Y_\lambda(x)+\big((\lambda-\mu)/2-a\big)\|v\|^2+a^2/\mu. \tag{B}
$$

The raw second moment pays for the entire quadratic term. Neither a variance substitution nor an independence assumption is valid in general.

## 4. Both moving factors (lines 64–69)

Fix $d>0$ **for analysis only**. Write $Y_k=Y_{dB_k}(x_k)$, $Z_k=r_kY_k$. Take $\lambda=dB_k$, $\mu=dB_{k+1}$ in (B). On the deterministic monotone tail,

$$
 1\le t_k:=B_k/B_{k+1}=r_{k+1}/r_k\le(1+1/k)^{1/4}\le1+1/(4k).
$$

The lower bound uses monotonicity of $L_k/k$, the upper uses that of $L_k$ and then concavity. A flat $B$ gives $t_k=1$, a flat $L$ gives the largest allowed ratio. These are adjacent-index bounds even at every seam; arbitrary lengths or alternation do not add endpoint terms. Since $1-1/t_k\le t_k-1$,

$$
 0\le\frac{\lambda-\mu}{2a_k}\le dB_k^2/8\to0.
$$

Thus a deterministic tail depending on $d,L$ suffices to discard the **combined** residual. Multiply by $r_{k+1}$ and subtract $r_kY_k$. Since $0\le Y_k\le\Delta_k$ by testing at $x_k$,

$$
 (\mathbb E_k Z_{k+1}-Z_k)_+
 \le (r_{k+1}-r_k)Y_k+\frac{a_k^2}{dB_{k+1}^2}
 \le \frac{a_k\Delta_k}{4}+\frac{t_k^2w_k}{d}
 \le C_k:=\frac{a_k\Delta_k}{4}+\frac{\sqrt2\,w_k}{d}. \tag{C}
$$

Here $a_k^2/B_k^2=1/(k^2B_k^4)=w_k$. The predictable bound uses $\Delta_k$, not $\Delta_{k+1}$. By §2 **and** finite mass, $\sum\mathbb E C_k<\infty$, hence $\sum C_k<\infty$ almost surely. The reference to (1) on line 71 uses the preceding distance estimate as well.

### A false stronger reading

Replacing the left side of (C) by $(Z_{k+1}-Z_k)_+$ with the same bound is false. Take $L_k=\sqrt k$, so $B_k=k^{-1/8}$, $a_k=k^{-7/8}$, $w_k=k^{-3/2}$. Let $f(u,y)=u$ and the second component of $G$ be zero. At positive $u$ return first component 1. At zero draw $-2$ with probability $1/10$ and $4/3$ otherwise, using a fresh independent draw at each visit. This fixed oracle has conditional mean 1 in the first coordinate and raw second moment 2 at zero, 1 elsewhere. Projection and $\sum a_k=\infty$ force a return from every departure, so there are infinitely many visits and almost surely infinitely many negative draws there.

At a late such draw $u_k=0$, $u_{k+1}=2a_k<\min(1,dB_{k+1})$. For $0\le u\le b$ the constrained proximal first coordinate is zero and $Y_b=u^2/(2b)$. Thus the jump is $2t_k^2w_k/d>\sqrt2 w_k/d=C_k$. This refutes the realized-step reading only: the gap at the jump divided by $B_{k+1}$ is $2t_k\sqrt{w_k}\to0$. The manuscript bounds **conditional expected** increase.

## 5. All indices on a single run (line 71)

On the tail, $Z_k,C_k$ are nonnegative, adapted and integrable at every fixed index: $\Delta_k\le\sqrt2$ and all deterministic factors are finite. Apply the Robbins–Siegmund form in Ou, Paudice and Wang (OPW), Theorem B.2, (B.2), p. 18 [1], with process $Z$, zero multiplicative error, zero decrease and additive error $C$. Condition (C) and summable expectations verify its hypotheses after reindexing the deterministic tail. It gives a finite almost-sure limit. On the same probability-one event as §2,

$$
 \sum_k Z_k/k=\sum_k a_kY_k\le\sum_k a_k\Delta_k<\infty.
$$

A positive limit would force a divergent harmonic tail. Hence $Z_k\to0$.

**Independent limit check.** Even without invoking that theorem, $\sum_k\mathbb E Z_k/k<\infty$ provides deterministic $n_j\uparrow\infty$ with $\mathbb E Z_{n_j}\to0$. For $n$ on the tail let $\tau=\inf\{k\ge n:Z_k\ge\epsilon\}$ for $\epsilon>0$. For finite $N\ge n$, multiply the drift bound at $k$ by the pre-response indicator of $\tau>k$ and sum expectations. Including the crossing step gives

$$
 \epsilon\,\mathbb P(\tau\le N)\le\mathbb E Z_{\tau\wedge N}\le\mathbb E Z_n+\sum_{k=n}^{N-1}\mathbb E C_k.
$$

Send $N\to\infty$, then take $n=n_j\to\infty$. The probability of infinitely many crossings is zero (indeed, of infinitely many exceedances). Taking countably many positive reciprocal thresholds controls all indices, not just the chosen subsequence.

Finally $0\le\Delta_k-Y_k\le dB_k/2$ by Lipschitzness and $u-u^2/(2dB_k)\le dB_k/2$ for $u=\|x_k-P_k\|$ with $P_k$ the minimizer at $dB_k$. One fixed $d$ only bounds the normalized limsup by $d/2$. Intersect the events for $d=1/q$, $q=1,2,\ldots$; neither steps nor observations change with $q$. Nonnegativity gives the claimed limit zero, hence also the almost-sure big-O conclusion.

## 6. Independent parameter check and verdict

Take $Q$ minimizing $F_\lambda$ at the same $x$. Comparing both objectives at $Q$ alone loses the needed coefficient. Keep the gap $F_\mu(Q)-F_\mu(P)\ge\|Q-P\|^2/(2\mu)$: apply strong convexity along the segment from $P$ to $Q$, use minimality at $P$, divide by the segment fraction and let it decrease to zero. With $b=x-Q$,

$$
 Y_\mu(x)-Y_\lambda(x)
 \le \frac{\lambda-\mu}{2\mu\lambda}\|b\|^2-\frac{\|\mu v-b\|^2}{2\mu}
 =\frac{\lambda-\mu}{2}\|v\|^2-\frac{\|b-\lambda v\|^2}{2\lambda}.
$$

Dropping the square recovers (A), including equality of the two parameters. The distance and envelope calculations both charge the state before response $k$. **No broken implication or change of schedule was found.** Clarify the conditioning and the two sources of summability, not the hypotheses. Reopen for an admissible violation of (A)–(C), a failure of the limit transfer or a nonzero normalized limsup with positive probability for these steps. An invalid intermediate estimate alone would not refute the schedule.

**Credit boundary.** OPW v1, Assumptions 1–2 and (2.1), pp. 3–4, Assumption 6 and Theorem 4.2, p. 10, give the projected setting and an almost-sure last-iterate rate with log power strictly above one half [1]. Their proof, pp. 11–12, (4.1)–(4.4), and Lemma B.11, p. 22, (B.19)–(B.22), use a different smoothing scale [1]. The retained residual in the proof of (B.9) and the signed (B.10) on p. 20 give the two ingredients of (B) before relaxation to (B.11) [1]. This is a short recombination, not a new descent lemma. This audit does not establish novelty, necessity, a different oracle model or publication readiness.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
