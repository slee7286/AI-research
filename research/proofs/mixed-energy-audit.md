# One instance before a private schedule draw

ICML · 28 December 2026 · [trial](../experiments/mixed-energy-corollary-reconstruction.md) · [source checks](../experiments/mixed-energy-corollary-reconstruction-sources.json) · [Corollary 3](../paper/last-iterate-sgd/README.md#corollary-3-private-randomization-before-play). Written proof, level 2. This checks necessity, not priority, formal verification or the upper bound.

## 1. Which choices may depend on which data?

For $n\ge1$ take positive finite nondecreasing $L_n$, with $L_n/n$ eventually nonincreasing to zero. Put $B_n=(L_n/n)^{1/4}$ and $w_n=1/(nL_n)$. Suppose $\sum_n w_n=\infty$. For **each** Borel probability $\mu$ on sequences of finite nonnegative steps, we construct **one** loss and response rule from $L,\mu$ before drawing anything. Write $a\sim\mu$ for the private draw and $P$ for independent fresh randomness. We prove

$$
 (\mu\otimes P)\left\{\limsup_{n\to\infty}\frac{f(x_n)-\min_D f}{B_n}=+\infty\right\}=1,
 \qquad D=[0,1]^2,\quad x_1=(1,0),\quad x_{k+1}=\Pi_D(x_k-a_kG_k).
$$

Projection is Euclidean. The rule sees only the time, iterate and current step. The two coordinates run on **every** round. The energy split below is for analysis, not a switch selecting the objective or the oracle.

Write $S_n=\sum_{k<n}a_k$ and $E=\sum_{k\ge1}(a_k/B_k)^2$. For a point mass at $a$, finite energy implies $\liminf B_nS_n=0$ by §2, giving arbitrarily late slow prefixes. Infinite energy makes the mark hazards in §5 nonsummable. These are controls on the same square and from the same start. Integrating a separate point-mass witness for each draw would prove nothing about a common witness.

**Comparator.** Ou, Paudice and Wang (OPW), v1, pp. 3–4, (2.1), Definition 2.1 and p. 10, Assumption 6, Theorem 4.1, fix an instance first against all finite nonnegative predictable policies at $k^{-1/4}\log(e+k)^{-p}$ for $p>0$. They allow the response to depend on the chosen step. Their box is $[-1,1]\times[-2,2]$, start $(0,2)$, with a flat coordinate and a signed shock coordinate driven by accumulated capped energy (pp. 35–36, (E.3)–(E.7)).[1] Their (E.10) uses $\sum k^{1/2}a_k^2$; (E.11) and (E.12)–(E.13), pp. 37–38, handle the two regimes. The last finite-energy comparison uses logarithmic amplification.[1] Neither setting $p=0$ nor importing that profile is justified. We borrow the two simultaneous coordinates, continuous multiplier and clock idea, not their conclusion. The manuscript's [credit assessment](../paper/last-iterate-sgd/attribution.md) is unchanged.

## 2. Select strict prefixes by expanding their squares

Here is a check without the manuscript's mean schedule, an imported Hardy constant or a regular-variation assumption. Write $u_n=w_nB_n^2=n^{-3/2}/\sqrt{L_n}$ and $D_N^2=\sum_{n\le N}u_n S_n^2$. Since $S_1=0$,

$$
 D_N^2=\sum_{k<N}(2a_k S_k+a_k^2)\sum_{k<n\le N}u_n
 \le 4D_N\sqrt E+2E.
$$

Indeed the tail is at most $2/\sqrt{kL_k}$ by integrating from $k$ and using $L_n\ge L_k$. For the cross term use $\sqrt{u_k}/B_k=1/\sqrt{kL_k}$ and Cauchy–Schwarz. The diagonal coefficient $1/\sqrt{kL_k}=B_k^{-2}/k$ is at most $B_k^{-2}$. Every initial step is included when it enters the iterate. Hence $D_N^2\le25E$ for finite $E$ (zero energy is immediate). This also proves the point-mass liminf, since an eventual positive lower bound would force $D_N^2$ to diverge.

At stage $j\ge1$ start past the last window and far enough out that $B_n\le2^{-8j}$ throughout. A finite window $I_j$ there has mass $\sum_{n\in I_j}w_n\ge25j\,2^{13j}$. Without dividing by the probability of the cap, integrate the finite bound:

$$
 \sum_{n\in I_j}w_n\int_{E\le j}(B_n S_n)^2\,d\mu\le25j.
$$

Take the first minimizer of the **integral** in this window as $n_j$. Its value is at most $2^{-13j}$. No random prefix is minimized. Set $\delta_j=2^{-4j}$, $T_j=\delta_j/B_{n_j}\ge 2^{4j}\ge j$. For all integer caps and requested accuracies $1\le r,h\le j$,

$$
 \mu\{E\le r,\ S_{n_j}/T_j>2^{-h}\}
 \le 2^{8j+2h-13j}\le2^{-3j}.
$$

Even summing over all pairs and stages costs at most $\sum_j j^2 2^{-3j}<\infty$. The union bound on tails thus gives one full-measure set. There, on finite energy, eventually $E\le j$ and the pair $r=h=j$ gives $S_{n_j}/T_j\le2^{-j}$. No expectation of $E$ or of the first step was used. Long plateaus do not hurt: decay puts the scale restriction on a whole tail and every tail has infinite mass.

**Separate check of the printed selection.** Put $t=(1+E)^{-1/2}$ on finite energy and zero otherwise. Each $ta_k\le B_k$ is measurable; even at infinity all coordinates of $ta$ are zero. For $b_k=\int ta_k\,d\mu$, Jensen and Tonelli give $E(b)\le\int E(ta)\,d\mu\le1$. Also the manuscript's linear estimate follows directly: in $\sum_{n\le N}w_n B_nS_n(b)$ the coefficient of $b_k/B_k$ is at most $B_k L_k^{-3/4}\int_k^\infty x^{-5/4}dx=4\sqrt{w_k}$. The sum is at most $4\sqrt{E(b)\sum_{n\le N}w_n}$, giving the same liminf. Select increasing $n_j$ with $B_{n_j}S_{n_j}(b)\le2^{-5j}$ and $T_j\ge j$. Then $\int\sum_j t S_{n_j}/T_j\,d\mu\le\sum_j2^{-j}$. Divide by the fixed positive pathwise $t$ only on finite energy. These times may differ from the window choices. The rest needs only $T_j\ge j$ and $S_{n_j}/T_j\to0$ almost surely on finite energy, not a common rate over draws.

## 3. Fix the loss and oracle once

Use either deterministic sequence from §2. Set $R_j=4T_j$, $p_j=2^{-j-1}$ and, for $s\ge0$,

$$
 z(s)=\sum_{j\ge1}p_j e^{-s/R_j},\qquad q=-z',\qquad
 F(z(s))=\int_s^\infty q(t)^2dt,\qquad F(0)=0.
$$

Since $\sum p_j=1/2$ and $R_j\ge4$, the series and first two derivatives converge uniformly. By dominated convergence $z$ decreases strictly from $1/2$ to zero and $q\to0$. We have $0<q\le1/8$, $0\le-q'\le q/4$. Thus $F(z(s))\le q(s)z(s)$, giving derivative zero at zero. Inside the interval $F'(z(s))=q(s)$ and $F''(z(s))=-q'(s)/q(s)\in[0,1/4]$. Extend by the tangent above $1/2$ and reflect evenly. The continuous derivative is nondecreasing, bounded in absolute value by $1/8$ and $1/4$-Lipschitz, also across the joins. The square of a single summand of $q$ gives the **objective**, not a squared distance:

$$
 F(z(R_j))\ge p_j^2/(2e^2R_j)=4^j B_{n_j}/(32e^2).
$$

For $x=(u,v)$ set $f(x)=F(u-1/2)+v/2$. This globally convex loss has Lipschitz constant at most $\sqrt{17}/8<1$ and minimum zero on $D$ at $(1/2,0)$. Draw independently at each round $\xi\sim U[1/2,3/2]$, a mark $m\ge1$ of mass $2^{-m}$ and $U\sim U[0,1]$, mutually independent and independent of the schedule. Return

$$
 G_k=(\xi F'(u_k-1/2),1/2+Z).
$$

At $a_k=0$ set $Z=0$. Otherwise $A=1+mB_{k+1}/a_k$; assign $-A,+A$ to two disjoint consecutive intervals of $U$ of length $1/(4A^2)$ each, zero elsewhere. These Borel maps never divide by zero. The threshold uses a known target, not the next step. Projection is coordinatewise, continuous, so by induction the iterate is Borel in the schedule and past draws. Conditional on the full schedule and past innovations, even fixing the current mark, $Z$ has mean zero and second moment at most $1/2$. The multiplier has mean one and second moment $13/12$. Thus the mean is the global gradient and the raw second moment is at most $13/(12\cdot64)+1/4+1/2=589/768<2$. The tower property gives the same bounds for pre-response history containing $x_k,a_k$ and previous observations; $G_k$ is observed by the next round. The enlarged history is a proof device only.

## 4. Restart without restarting the process

Fix any schedule. From $y_1=|u_1-1/2|=1/2$, a zero step preserves $y_k$. For $y_k>0$ and a positive step, hitting the center requires exactly $\xi=y_k/(a_k F'(y_k))$, a null event conditional on the past. Clipping to the interval never sends a different value to the interior center. Induction over the countable rounds excludes all exact hits, even with early sign changes or visits to either endpoint.

On finite energy $a_k\to0$. From some finite $K$ onwards $a_k\le1$ and $F'(y)\le y/4$ for $y\ge0$. Hence the update stays on the same side, inside the interval, and $y_{k+1}=y_k-a_k\xi F'(y_k)\ge 5y_k/8$. To check the clock independently let $c=z^{-1}(y_k)$ and $a=a_k$. Since $-q'\le q/4$ and $q$ decreases, $q(c+s)\ge q(c)(1-s/4)$. Therefore

$$
 z(c)-z(c+3a)\ge q(c)(3a-9a^2/8)\ge(15/8)a q(c)\ge a\xi F'(y_k).
$$

So $y_{k+1}\ge z(c+3a)$ and the inverse advances by at most $3a$. This also checks the printed integral argument: $C(y)=\int_y^{1/2}ds/F'(s)=z^{-1}(y)$ by substitution, and $F'(y_{k+1})\ge (1-a\xi/4)F'(y_k)\ge F'(y_k)/2$. Thus $C(y_{k+1})-C(y_k)\le2a\xi$, as in OPW Lemma B.9, (B.13), p. 21 and (E.12), p. 38, here without their factor $1/2$ in the horizontal loss.[1]

On the selected full-measure set of finite-energy draws, $C(y_K)$ is finite almost surely, not uniformly bounded or assumed integrable. No conditioning on $K$ is required. Eventually

$$
 C(y_{n_j})\le C(y_K)+3\sum_{K\le k<n_j}a_k\le C(y_K)+3T_j\le4T_j.
$$

The order reverses on applying $z$. Hence $y_{n_j}\ge z(R_j)$, and $\Delta_{n_j}/B_{n_j}\ge4^j/(32e^2)\to\infty$ by §3 and $v_{n_j}\ge0$. This is a subsequence conclusion, not divergence at every index.

## 5. Infinite energy and the joint event

Keep exactly §3, now fixing any infinite-energy schedule. For any integer $m\ge1$, a hit means a positive step, this mark and $Z=-A$. Given the past its probability is zero at zero steps and otherwise $2^{-m}/(4A^2)$. Eventually $B_{k+1}\le B_k$. Writing $r=a_k/B_k>0$ gives $A\le(1+m)\max(1,1/r)$, so including zeros the probability is at least

$$
 \frac{2^{-m}}{4(1+m)^2}\min\{1,(a_k/B_k)^2\}.
$$

Clipping this divergent series at one before multiplying by the constant preserves divergence: infinitely many large terms suffice, otherwise only finitely many change. Given the schedule the hit indicators for this mark use independent round innovations and no iterate. The probability of no hit in a finite interval is bounded by the exponential of minus the summed probabilities. Let the right endpoint tend to infinity and take the countable union over left endpoints. Hits recur almost surely, without asserting independence of gaps or of unconditional hits.

For **every** feasible pre-state, a hit projects $v_k+a_k/2+mB_{k+1}$ onto $[0,1]$. Hence $v_{k+1}\ge\min(1,mB_{k+1})$ and eventually at hits $\Delta_{k+1}/B_{k+1}\ge m/2$. Intersect the probability-one events over integer marks. No tail cutoff uniform in $m$ is needed.

Finally $E$ is measurable as a monotone limit. The infinite-limsup event is Borel by §3 and its representation as a countable intersection over integer heights and starting times of countable unions of gap exceedances. Its schedule sections have probability one for almost every finite-energy schedule by §§2–4 and for every infinite-energy schedule by §5. Integrate their indicators on the product space. This covers even a null energy branch and gives one joint event, **not** a single exceptional set valid simultaneously for all laws.

## 6. Try to break selection with mixtures

* **Two atoms.** Give equal mass to $a=0$ and $a=B$. On every cap the integrated prefix square is zero. Likewise $b=0$, but this does not prescribe a zero step on the second atom. On the first the gap is the positive constant $F(1/2)$; on the second $E=\infty$ and the hazard lower bound for each mark is eventually a positive constant. Selecting a different loss for the second draw would be unnecessary and invalid.
* **No finite first moment, even within the finite-energy branch.** Take $L=1$, put mass $1/2$ on $a=B$ and mass $2^{-r-1}$ on each schedule $a^{(r)}$, $r\ge1$, with $a_1^{(r)}=2^r$ and $a_k^{(r)}=1/k$ for $k\ge2$. The masses sum to one. Each such energy is $4^r+\sum_{k\ge2}k^{-3/2}<\infty$, but each contributes $1/2$ to the first moment. For $n\ge2$ the truncated integral in §2 is exactly

$$
 n^{-1/2}\sum_{r:E(a^{(r)})\le j}2^{-r-1}\left(2^r+\sum_{2\le k<n}1/k\right)^2.
$$

On this cap $2^r\le\sqrt j$. At the window choices $n_j\ge2^{32j}$, even the largest included $S_{n_j}/T_j$ is bounded by $2^{-4j}(\sqrt j+32j\log 2)$, using that $n^{-1/4}\log n$ decreases there. Every fixed finite atom is eventually included, whereas the supremum over **all** finite atoms at any such $n_j$ is infinite. Separately, in the mean proof $t(a^{(r)})2^r\le1$ and $t(B)=0$; each fixed finite atom has positive mass and weight, so the summable weighted integral controls its own series. The times need not agree. No uniformity is hidden in either proof.

For any fixed profile, $F'(1/2)>0$ and sufficiently large $r$ project the first horizontal update to **zero** even at the smallest multiplier. This is distance $1/2$, not the minimum coordinate. Other overshoots cannot create a center atom by §4. The finite atoms can all restart at round two, and the remaining mass still sees the same §5 mechanism. A bound on the largest realized step used to design the profile, or the raw unweighted average of steps, would fail this test.

## 7. Dependency ledger and disposition

|Pre-audit manuscript, lines 138–156|Check here|Scope|
|---|---|---|
|Model, prefix estimate and order of choice|§§1–2, square increments and caps versus a separate linear bound|No conditioning on the realized branch to design the witness.|
|Profile, oracle and projected restart|§§3–4, direct inverse comparison versus the integral clock|Exponential profile derived here; OPW is a comparator, not a black-box lower bound.|
|Marked shocks and simultaneous conclusion|§5, finite miss products and measurable sections|Independence is conditional on the exogenous schedule. The iterate affected by step $k$ is $k+1$.|
|Moment-free selection|§6, explicit cap calculation versus weighted integrability|No uniform estimate over all finite-energy schedules.|

No unsupported link found for divergence. Keep the shorter mean argument in the paper with the conditioning made explicit. Compare the [original truncation argument](randomized-schedules.md) and the [other two-coordinate realization](fixed-law-frontier.md); neither grade is a premise. A broken kernel, clock or selection lemma would suspend this proof, not refute the theorem. A refutation needs a divergent target and law defeating every admissible fixed instance with positive probability of finite normalized limsup. Feedback could make the law depend on the objective; this reasoning does not resolve that order, a stationary IID sample-loss model or one universal instance. Human review remains open.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
