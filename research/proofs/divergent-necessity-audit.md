# Does the enlargement work at the actual witness times?

**Yes, for the deterministic schedules of Theorem 1.** One objective and one response protocol suffice for every multiplier, not one pair per multiplier. The branch is chosen using the enlarged scale and the full deterministic schedule, never a realized sample path. The argument below checks the implication from divergent mass to infinite normalized limsup. Written level 2; no formal or external review claimed.

[Registered audit](../experiments/divergent-envelope-necessity-audit.md) · [primary readings](../experiments/divergent-envelope-necessity-audit-sources.json) · [manuscript §§2–3](../paper/last-iterate-sgd/README.md#2-enlarge-the-scale-without-losing-divergence). Line numbers refer to intake `fe2d789f121d099121cb990b0e755ed1aafbe0a5`, before the clarifications from this audit.

## 1. The exact test (lines 17–43, 87)

Let $L_n$ be positive, finite and nondecreasing on the positive integers, with $L_n/n$ eventually nonincreasing to zero. Assume $\sum_n 1/(nL_n)=\infty$. Set $B_n=(L_n/n)^{1/4}$. Fix **any** deterministic infinite sequence of finite $a_k\ge0$. It need not be bounded, positive or monotone.

We need a globally convex Euclidean 1-Lipschitz objective on $\mathbb R^2$ and an oracle, fixed before play, with $D=[0,1]^2$, $x_1=(1,0)$ and $x_{k+1}=\Pi_D(x_k-a_k G_k)$. With $x_k,a_k$ known at $\mathcal F_k$, require $G_k$ measurable at $\mathcal F_{k+1}$ and

$$
 \mathbb E[G_k\mid\mathcal F_k]\in\partial f(x_k),\qquad
 \mathbb E[\|G_k\|^2\mid\mathcal F_k]\le2.
$$

The subgradient is global and the moment raw. Write $\Delta_n=f(x_n)-\min_D f$. The target is a probability-one event on which for **every** integer $q\ge1$ and cutoff $R$ there is $n\ge R$ with $\Delta_n>q B_n$. A positive lower limsup at $B$ is insufficient. We first obtain recurrent gaps of at least half of a larger scale $T$, evaluated at the **iterate** index.

## 2. Can a flat clock defeat the enlargement? (lines 75–83)

Choose $N$ with $t_n=n/L_n\ge1$ nondecreasing for $n\ge N$. Then $t_n\to\infty$. Put $w_n=1/(nL_n)$, $S_n=1+\sum_{i=N}^n w_i$ there. Set $h_n=1$ through $N$ and thereafter

$$
 h_n=\min\{S_n,\sqrt{t_n},h_{n-1}t_n/t_{n-1}\}.
$$

At $N$, $1\le\min(S_N,\sqrt{t_N})$. If $h_{n-1}$ is below both external caps (weakly), both next caps and the third candidate are at least $h_{n-1}$. Thus $h$ is nondecreasing, positive and finite. So is $M_n=L_n h_n$, including the join to the prefix. The last candidate gives $h_n/t_n\le h_{n-1}/t_{n-1}$ on the tail, with equality at a clock tie. Also $M_n/n=h_n/t_n\le1/\sqrt{t_n}\to0$. No monotonicity of the clock before $N$ is needed.

For **any** $C>0$, first take $m\ge N$ beyond which both external caps are at least $C$. For $n\ge m$,

$$
 h_n\ge\min(C,h_m t_n/t_m).
$$

The base case is immediate. Multiplying the previous lower bound by $t_n/t_{n-1}\ge1$ and intersecting with the two caps preserves this bound. The second argument eventually exceeds $C$ forever. This proves convergence to infinity, not unboundedness only on selected indices. As a check, dividing the recursion by $t_n$ gives the running minimum of $1/t_N$ and the later values $S_i/t_i,1/\sqrt{t_i}$ for $N<i\le n$. A minimizing index before $m$ contributes at least $h_m t_n/t_m$ after multiplication by $t_n$; an index at or after $m$ contributes at least $C$.

Since $h_n\le S_n$ on the tail, $u_n=1/(nM_n)=w_n/h_n\ge w_n/S_n$. The inclusive-sum comparison is Niculescu and Prăjitură, §2, Lemma 2, p. 2, applied to the positive divergent sequence starting with $1,w_N,w_{N+1},\ldots$.[2] Directly, from $i=N$ take $j>i$ first reaching $S_j\ge2S_i$. Then $\sum_{n=i+1}^j w_n/S_n\ge(S_j-S_i)/S_j\ge1/2$. Repeat from $j$ on disjoint intervals. This handles overshoot, giving $W_m=\sum_{n\le m}u_n\to\infty$. In particular

$$
 T_n=(M_n/n)^{1/4}\downarrow0\ \text{eventually},\qquad
 T_n/B_n=h_n^{1/4}\longrightarrow\infty.
$$

**Attempted obstruction.** Start at $c_0=1$. For $j\ge0$ take $d_j=2^{2^j}c_j$, $c_{j+1}=2d_j$. Let $L_n=2^j$ on $[c_j,d_j]$ and $L_n=2^j n/d_j$ on $[d_j,c_{j+1}]$. Both join values match. During each first stretch the clock grows by the factor $2^{2^j}$; during the second it freezes. The mass on $[c_j,d_j)$ is at least $2^{-j}\log(d_j/c_j)=\log 2$. This is an admissible divergent target with arbitrarily long stretches of both kinds. Replacing $h$ by $S$ would increase $M_n/n$ at the ties. The actual recursion freezes there, and the preceding lower bound applies across every seam.

## 3. Finite energy: can a large early step skip a band? (lines 87–99)

Split on $E=\sum_k(a_k/T_k)^2$ **once**, using $T$, not $B$. Both $E$ and all step prefixes are deterministic. Suppose $E<\infty$. Then $H=\max(1,\sup_k a_k)<\infty$ since $a_k\le\sqrt E\,T_k$ and the convergent sequence $T$ is bounded, including its finite prefix.

For $A_n=\sum_{k<n}a_k$ interchange finite sums:

$$
 \sum_{n\le m}u_n T_n A_n
 =\sum_{k<m}\frac{a_k}{T_k}\left(T_k\sum_{k<n\le m}n^{-5/4} M_n^{-3/4}\right)
 \le4\sqrt{E W_m}.
$$

Indeed the parenthesis is bounded by $T_k M_k^{-3/4}\int_k^\infty x^{-5/4}\,dx=4\sqrt{u_k}$, then use Cauchy–Schwarz. The integral starts at $k$ because the first summand is $k+1$. If $T_n A_n\ge\delta>0$ from $n=s$ onward, the left side is at least $\delta(W_m-W_{s-1})$ (take $W_0=0$), impossible as $m\to\infty$. Thus for every tolerance there are arbitrarily late witnesses, **not** a bound at prescribed times.

Let $b_j=4^{-j}$ for $j\ge1$. First go beyond $n_{j-1}$ when defined, far enough that $T_n\le b_j^2/(8H)$ and, for $j>1$, $T_n\le b_j m_{j-1}/2$ for all later $n$. Both right sides are positive. Choose the first $n_j$ on that common tail with $T_{n_j}A_{n_j}\le b_j^2/16$. Then $m_j=T_{n_j}/b_j>0$ satisfies all three inequalities on line 97. This defines the entire sequence before the first update, even if all steps vanish.

Use $g=m_j$ on $(b_j/2,2b_j]$, $g=m_1$ above $2b_1$, and $g=0$ at nonpositive arguments. The common endpoint $2b_{j+1}=b_j/2$ belongs to band $j+1$ only. Thus $g$ is Borel, nondecreasing and bounded by $m_1\le1/32$. For $f(t,s)=\int_0^t g(u)\,du$, monotonicity gives $f(t,s)-f(y,z)\ge g(y)(t-y)$ for $t$ on either side of $y$, including jumps. This proves global support and convexity; the slope bound gives global 1-Lipschitzness. The minimum over $D$ is zero. Take the deterministic response $(g(y_k),0)$ at $x_k=(y_k,0)$ with trivial filtration. Its raw second moment is at most one.

In band $i$, $a_k g(y_k)\le Hm_i\le b_i/8\le y_k/4$. Above the top band the same bound uses $i=1$; at zero the response vanishes. Consequently projection never clips, $y_k$ decreases weakly and $y_{k+1}\ge3y_k/4$. This is why the first large step cannot destroy the construction.

Fix $j$. If $y_k$ never enters $[0,2b_j]$ through $n_j$, then $y_{n_j}>2b_j$. Otherwise its first entry $e$ satisfies $2\le e\le n_j$ since $y_1=1>2b_j$. The prior point exceeds $2b_j$, so $y_e>3b_j/2$. From then on the slope is at most $m_j$, hence

$$
 y_{n_j}\ge y_e-m_j\sum_{k=e}^{n_j-1}a_k>3b_j/2-b_j/16=23b_j/16>b_j.
$$

The sum is empty at $e=n_j$. The entering step is handled by the fractional bound, not charged at a possibly smaller slope. Integrating over $(b_j/2,b_j]$ now yields $\Delta_{n_j}\ge m_j b_j/2=T_{n_j}/2$. An isolated step of arbitrary finite size followed by zeros has finite energy and is covered by the same $H$ argument, with no uniform bound across schedules.

## 4. Infinite energy: which event recurs? (lines 101–107)

If $E=\infty$, use $f(t,s)=|t|$ on the plane. Take independent uniforms $U_k$ on $[0,1]$ and $\mathcal F_k=\sigma(U_i:i<k)$. At $a_k=0$ use $G_k=(1,0)$ and $p_k=0$, without dividing. Otherwise let $d=1+T_k/a_k$, $p_k=1/(1+d^2)$. The first component of $G_k$ is $1-d$ on $U_k<p_k$ and $1+1/d$ otherwise; the second is zero. All parameters are finite at each positive step, even without a uniform lower bound on steps.

Here $x_k$ is $\mathcal F_k$-measurable by induction from the fixed start. The fresh response is **not required to be** measurable at that time. It and the projected next iterate are $\mathcal F_{k+1}$-measurable. By independence, the conditional first-coordinate mean and raw second moment at positive steps are

$$
 \frac{1-d+d^2(1+1/d)}{1+d^2}=1,\qquad
 \frac{(1-d)^2+(1+d)^2}{1+d^2}=2.
$$

At a zero step both numbers are one. The vector $(1,0)$ supports $|t|$ globally at every feasible point, including $t=0$. This is one protocol fixed before any draws.

For $z=a_k/T_k>0$, $p_k=z^2/(1+2z+2z^2)$. The denominator is at most 5 for $z\le1$ and at most $5z^2$ otherwise. Hence $p_k\ge\min(1,z^2)/5$, also true at zero. Either infinitely many terms are capped, or eventually the uncapped divergent series remains. The **designated draws**, not the gaps, are independent with divergent total probability. Indeed for any $r\le m$ the probability of no hit from $r$ through $m$ is at most $\exp(-\sum_{k=r}^m p_k)$. Taking $m\to\infty$ and intersecting over $r$ gives infinitely many hits almost surely.

At a hit, $a_k>0$ and $-a_k(1-d)=T_k$. From any feasible first coordinate $y_k$, projection gives $y_{k+1}=\min(1,y_k+T_k)$. Saturation is harmless once $T_k\le1$. On that tail $\Delta_{k+1}=y_{k+1}\ge T_k\ge T_{k+1}$. No excursion at the pre-response index was assumed.

## 5. Work backwards from the required event (line 109)

Fix an integer multiplier $q\ge1$ and any integer cutoff $R\ge1$. We need an actual iterate $n\ge R$ with gap greater than $qB_n$. It suffices to have $\Delta_n\ge T_n/2$ and $h_n\ge[2(q+1)]^4$. Section 2 supplies the latter for **all** $n$ from a deterministic cutoff $K_q$ onward. Increase it so $T$ is nonincreasing and at most one from there on.

- In §3 take $n_j\ge\max(R,K_q)$. The same deterministic instance works for every $q,R$.
- In §4 on the event of infinitely many designated draws, take a hit $k\ge\max(R,K_q)$ and set $n=k+1$. The bound is at $T_n$ or better. The event was fixed independently of $q,R$.

Thus on a single probability-one event every integer threshold is exceeded arbitrarily late. This rules out any finite random eventual constant and starting index. The two alternatives exhaust deterministic schedules, not random histories of one policy. No theorem about feedback, a stationary IID sample loss or a universal instance follows.

## 6. What the primary results supply

Ou, Paudice and Wang (OPW) v1, pp. 3–4, Assumptions 1–2, (2.1) and Definition 2.1, and p. 10, Assumption 6, use projected updates, predictable finite nonnegative steps in their larger class and a conditional raw second moment bound.[1]
Theorem 4.1 fixes the instance before the policy but excludes little-o at $k^{-1/4}\log^{-p}(e+k)$ for $p>0$ (p. 10).[1]
Theorem 4.2 is an existence result for upper rates with log power strictly above one half, not a necessity result (p. 10).[1]
Their §3.1 overview (p. 6) and Appendix E, (E.1)–(E.6), pp. 35–36, give the flat-coordinate and step-aware shock mechanisms with a different box and initial point.[1]
In (E.8)–(E.13), pp. 36–38, they split by the sum of $k^{1/2}\Gamma_k^2$, control the projected **next** iterate in the divergent branch, and use a strict-prefix estimate at prescribed times in the other branch.[1]
Here the weight is $1/T_k^2=\sqrt{k/M_k}$, so finiteness need not supply the hypothesis of (E.10). Indeed $M_n\to\infty$; choose increasing $k_j$ with $M_{k_j}\ge j^4$. Steps $a_{k_j}=k_j^{-1/4}$, zero elsewhere, contribute $1/\sqrt{M_{k_j}}\le j^{-2}$ to $E$ but one each to the sum in (E.10). This only separates hypotheses. The proof selects times from the weighted average instead. Neither cited statement by itself supplies the full implication at arbitrary $B$. The inclusive-sum lemma supplies a series comparison, not the monotonicity constraints.[2]

This checks correctness, not originality. The [joint-attribution assessment](../paper/last-iterate-sgd/attribution.md) remains unchanged. The words “the process is adapted” on line 101 refer to the iterate, not the fresh response. The update and filtration already imply the required timing; the manuscript now spells it out. No indispensable estimate failed. Reopen on a specific failure of scale transfer, prefix selection, admissibility or recurrence. A proof defect alone would not refute the universal statement about schedules.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/pdf/1201.5156v1
