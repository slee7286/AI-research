# One law for the divergent half of T1

31 December 2026 · written proof audit, level 2. [Trial](../experiments/square-fixed-profile-necessity-trace.md#review-last-iterate-sgd) · [referral and SHA-256](../paper/last-iterate-sgd/embedding-audit.md). Only the map-only print, pp. 2–4, through “This completes T1.” The credit comparisons printed there are not premises for the estimates below.

## 1. Order and clock

M and T1 (2L 085–109, 2R 055–063) put $D=[0,1]^2$, $x_1=(1,0)$, $f$ convex and globally 1-Lipschitz on the plane, $\Delta_i=f(x_i)-\min_D f$. At the pre-response history $\mathcal F_i$, $x_i,a_i$ are known. The $\mathcal F_{i+1}$-measurable response has conditional mean in $\partial f(x_i)$ and conditional raw squared norm in expectation at most two. The next query is $x_{i+1}=\Pi_D(x_i-a_iG_i)$, Euclidean projection.

Fix positive finite nondecreasing $L$ with $L_n/n$ eventually nonincreasing to zero and $\sum_n1/(nL_n)=\infty$. Put $B_n=(L_n/n)^{1/4}$. **Then** fix any infinite deterministic schedule of finite nonnegative steps. The instance may use the pair, but must be fixed before drawing. We check (1) as
$$
 \Pr\{\forall k,N\in\mathbb N_{>0}\ \exists n\ge N:\Delta_n>kB_n\}=1.
$$
This excludes a random finite eventual big-O bound. The probability space need not serve other schedules. The [finite-mass result](printed-retention.md) has a different mass condition and an existential schedule.

## 2. Routing every schedule

L1 (3L 152–164, 3R 110–112) uses $A_n=\sum_{i<n}a_i$, $E=\sum_i(a_i/B_i)^2$, $H=\max(1,\sup_i a_i)$. Infinite $E$ goes straight to L2, even with finite total travel. Otherwise $a_i\le\sqrt E\,B_i$ and $H<\infty$. In L6 (4L 198–219, 4R 165–168), split $a_i=i^{-3/8}(i^{3/8}a_i)$. Cauchy–Schwarz and $\sum_{i<n}i^{-3/4}\le4n^{1/4}$ give
$$
 \sum_n\frac{(B_n A_n)^2}{nL_n}
 =\sum_n\frac{A_n^2}{n^{3/2}\sqrt{L_n}}
 \le4\sum_i\frac{i^{3/4}a_i^2}{\sqrt{L_i}}\sum_{n>i}n^{-5/4}\le16E.
$$
The exchange uses nonnegativity, $L_n\ge L_i$ and the tail integral $4i^{-1/4}$. Thus (7) is internal; an inclusive Hardy prefix can dominate but cannot replace the travel clock. Divergent mass rules out an eventual positive floor for $B_nA_n$. The second L1 test follows. Split by $S=\sum_i a_i$; zero and finite support have finite $S,E$. No division by a zero step or strict growth of prefixes is needed.

## 3. Recurrent innovations

L2 (3R 113–145) uses $f(t,u)=t$ and $G_i=(Y_i,0)$. At $a_i=0$, return $Y_i=1$. Otherwise put $q=a_i/B_i$ and draw a mark $m\ge1$ with probabilities $2^{-m}$ (sum one). With $d=1+m/q>1$, put mass $1/(2d^2)$ at each of $1-d,1+d$ and the remainder at 1. Given history and mark, the centered response has mean zero and variance one, so the raw moment is two (one at zero step). The conditional mean is the global gradient. Use fresh independent innovations and the history of past draws, not an independence assumption on M.

For a fixed mark the joint minus probability is
$$
 p_{im}=2^{-m-1}(q/(q+m))^2\ge 2^{-m-1}\min(1,q^2)/(1+m)^2.
$$
This follows on opposite sides of $q=1$, agrees at equality and extends by zero at zero. Either infinitely many summands are truncated at one or only finitely many change. Each mark therefore has divergent total minus probability. On a hit the first coordinate becomes $\min(1,t_i+mB_i)$, so eventually $\Delta_{i+1}/B_{i+1}\ge\min(1/B_i,m)$, also at saturation and equality of scales.

## 4. Travel on one objective

L3 (3R 146–156): for finite $S$, use $f(t,u)=ct$ with $c=1/(2+2S)$ and the exact gradient. The first coordinate is $1-cA_n\ge1-cS>1/2$. Otherwise, for $r_j=2^{-j}$ choose strictly increasing $n_j$ with $s_j=A_{n_j}$ and $(4s_j+2H)B_{n_j}\le r_j^2/j$ as in (5). Both products vanish along one subsequence by step 2 and $B_n\to0$.

L4–L5 (3R 157–164, 4L 165–197) use **all** these choices at once:
$$
 \lambda_j=\frac{r_j}{H+2s_j},\quad h(t)=\sup_j\min(\lambda_j,(t-r_j)_+/H),\quad f(t,u)=\int_0^t h(v)\,dv.
$$
The supremum retains monotonicity and the common Lipschitz bound $1/H$; $0\le h\le1$ and $h=0$ on the negative half-line. This gives a globally convex 1-Lipschitz objective, minimum zero on the square. Both travel protocols use legal exact gradients with squared norm at most one.

Fix $j$ and omit its subscript. Earlier ramps start at or beyond $2r$ and later caps decrease even when $s$ ties. Thus $h\le\lambda$ on $[0,2r]$, not necessarily on the actual path. Each $T_i(v)=v-a_i h(v)$ preserves order even at $a_i=H$, fixes zero and maps $[0,1]$ into itself. For $i\le n_j$, $y_i=2r-\lambda A_i\in[r+(H+s)\lambda,2r]$. From $t_1=1\ge y_1$ and $T_i(y_i)\ge y_{i+1}$ for $i<n_j$, $t_{n_j}\ge y_{n_j}$. Ramp $j$ alone contributes a triangle and rectangle of area
$$
 H\lambda^2/2+s\lambda^2=r\lambda/2=r^2/(2H+4s)\ge j B_{n_j}.
$$

## 5. One event, strict exceedances

For any start $I$, independence makes the probability of no mark-$m$ minus through $J$ at most $\exp(-\sum_{i=I}^J p_{im})\to0$. Intersect over the countable pairs $m,I$ under the original mixture. For given $k,N$, use $m=k+1$ after $N$ and after $B_i\le1/m$ and $B_{i+1}\le B_i$ hold forever. Take $n=i+1$. In the linear case take any late $n$ with $kB_n<c/2$; for the ramps use $j>k$ with $n_j\ge N$. Only the certificate changes with the level. Equality in (5) suffices.

## 6. Reverse check from a purported bounded tail

Suppose all actual outputs from $N$ on obey $\Delta_n\le kB_n$. In L2, on a sufficiently late incoming hit with mark $k+1$, **both** the wall and the pre-clipping value exceed $kB_n$ for $n=i+1$. Thus a bounded tail excludes every such late innovation, a null event. In L3 it would require $cA_n>1/2$ despite $cS<1/2$. In L5 it forces $t_{n_j}<y_{n_j}$ by the area bound. But $T_i$ is nondecreasing and 1-Lipschitz, so $(y_{i+1}-t_{i+1})_+\le(y_i-t_i)_+$. A terminal deficit would propagate through exactly $n_j-1$ updates to a positive initial deficit. No inverse of a flat update is used. If (5) were unavailable on a tail for any fixed $j$, eventually $2HB_n\le r_j^2/(2j)$ would force $A_n B_n>r_j^2/(8j)$ there, contradicting (7). The reverse paths use exactly the printed branches.

## 7. Disposition

Retain T1 on these bytes for specialist review, with the [existing attribution](../paper/last-iterate-sgd/attribution.md). No other export, enlarged model, schedule-selected profile, formal verification or priority claim. Reopen on a pin change or a broken implication in the ledger. The [human and calendar gates](../publication.md) remain separate.
