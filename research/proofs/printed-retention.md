# Does entry pay for every query? A two-way audit of T1

[Decision](../experiments/square-printed-retention-coverage.md#review-last-iterate-sgd) · written level 2. Locations are printed columns and numbers, not extraction offsets. Sole input: map-only-140033bd.pdf, SHA-256 `140033bd2201cf0f8069088c7e8e1a8ba86759a250dd9d24731e39affda64541`, pp. 2–3. No alternate sufficiency argument.

## 1. Conventions and target

M (2L 085–100), T1 (2L 102–109 to 2R 055–059). In the Euclidean square $D=[0,1]^2$ start at $x_1=(1,0)$. Fix before draws a convex globally 1-Lipschitz function on the plane and an oracle protocol, possibly history dependent. Write $f_*=\min_D f$, $\Delta_k=f(x_k)-f_*$. The pre-response $\mathcal F_k$ contains $x_k,a_k$; $G_k$ is measurable at $\mathcal F_{k+1}$, with $E_kG_k\in\partial f(x_k)$ and $E_k\|G_k\|^2\le2$ almost surely, where $E_k$ conditions on $\mathcal F_k$. Update $x_{k+1}=\Pi_D(x_k-a_kG_k)$.

For **every** finite positive nondecreasing profile $L$ with $L_n/n$ eventually nonincreasing to zero and $M(L)=\sum_n1/(nL_n)<\infty$, fix $B_n=(L_n/n)^{1/4}$ and deterministic steps $a_n=1/(nB_n)$ before the instance. For **each** such instance the target is
$$\Pr(\forall\delta>0\ \exists K<\infty\ \forall n\ge K:\ \Delta_n\le\delta B_n)=1.$$
For fixed $\epsilon>0$ and late dyadic $N$, set $b=\epsilon B_N$, $C=\{z\in D:f(z)\le f_*+b\}$. First entry $\tau$ is restricted to $[N,2N)$, including equality in the gap test. First exit $\sigma$ tests squared distance $V_k$ to this fixed set from entry **through** $4N$ at threshold $\ge b^2$. A missing time is infinite; no entry means no exit. Outputs are $[2N,4N)$, at query time, not response time.

## 2. Entry is a pathwise tail implication

U1 (2R 073–093, (2)). For any current measurable $z\in D$, projection, expansion, the conditional support inequality and the raw moment, in that order, give
$$E_k\|x_{k+1}-z\|^2\le\|x_k-z\|^2-2a_k(f(x_k)-f(z))+2a_k^2.$$
The cross term pairs the conditional mean with a known displacement. No bound on a realized response follows. Fix a minimizer (continuity and compactness); telescope finite expectations, drop the final nonnegative term and take increasing limits. Then $2E\sum a_k\Delta_k\le2+2\sum k^{-3/2}/\sqrt{L_k}<\infty$ by $L_k\ge L_1$. Thus the nonnegative series has vanishing tails almost surely.

U2 (2R 095–100). A miss costs at least $\epsilon\sum_{k=N}^{2N-1}1/k\ge\epsilon/2$ in that tail since $B_k\le B_N$. Hence eventually every block has entry. This neither conditions drift on the entry event nor proves that entry persists.

## 3. Forward ledger of signed increments

U3 (2R bottom to 3L 110–119, (3)). The set is nonempty, closed and convex. The old comparator $z_k=\Pi_C x_k$ is measurable by continuity and $f(z_k)\le f(x_k)$ (inside it equals $x_k$). Compare the new minimum distance at this **old** point. U1 implies $E_k(V_{k+1}-V_k)\le2a_k^2$.

U4 (3L 120–136, (4)). For every edge $N\le k<4N$, the mask $I_k=1_{\{\tau\le k<\sigma\}}$ is the disjoint union over $N\le i\le\min(k,2N-1)$ of first entry at $i$ and $V_i,\ldots,V_k<b^2$. This is pre-response. In particular, checking $V_{k+1}\ge b^2$ **after** an active edge singles out exactly $\sigma=k+1$; that check is not in the multiplier. The stopped sum is zero on a miss, $V_\sigma-V_\tau$ on exit and $V_{4N}-V_\tau$ on entry without exit. Since $V_\tau=0$ on entry,
$$b^2\Pr(\sigma\le4N)\le E\sum_{k=N}^{4N-1} I_k(V_{k+1}-V_k)\le2\sum_{k=N}^{4N-1}a_k^2.$$
It is the signed sum that pays, not a lower bound on the last jump. Returning to $C$ before exit does not restart the clock, nor does reentry erase an exit. Entry at gap exactly $b$ activates its own edge. Entry at $2N-1$ can exit at $2N$; a first hit at $2N$ is instead a miss for this window. Equality at $b^2$ exits. The edge $4N-1\to4N$ is charged; no edge out of $4N$ belongs to this sum.

## 4. Multiplicity and scale

U5 (3L 138–150). Each charged index satisfies $k/4<N\le k$, at most two dyadic bases including at powers of two. Since $B_N\ge B_k$ eventually, the sum of exit probabilities over late windows is at most
$$4\epsilon^{-2}\sum_k a_k^2/B_k^2=4\epsilon^{-2}\sum_k1/(kL_k).$$
By the union bound on tails, exits eventually cease almost surely. Intersect with eventual entry. Each output query has $\Delta_n\le b+\sqrt{V_n}\le2b$ by Lipschitz continuity. Now it is monotonicity of **L** that gives $B_n\ge (N/n)^{1/4}B_N\ge B_N/\sqrt2$. Intersect these events over $\epsilon=1/j$, positive integer $j$. For any requested $\delta$ use $2\sqrt2/j\le\delta$ and that path's cutoff. No independence or simultaneous assertion over oracle laws or profiles is needed.

## 5. Reverse coverage test

Start at arbitrary late $n$; let $Q$ be the greatest dyadic integer at most $n$, $N=Q/2$. This unique output window needs a hit by $Q-1$. If present at $i$, a gap at least $2b$ at $n$ forces $V_n\ge b^2$. Trace to the **earliest** such $r$ after $i$ up to $n$. Every candidate $r=i+1,\ldots,n$ has incoming edge $r-1$ active precisely when the preceding distances since entry stayed below threshold. No last visit must be picked in hindsight. Equivalently the coefficient of $V_r$ in the signed sum is $I_{r-1}-I_r$ with exterior masks zero: the sole negative boundary multiplies zero, and the positive one is at exit or the last state. At the seam $n=4N$ the former proof even pays for that landing, but coverage uses the new base $2N$, with its own sublevel and hit interval. This also explains why no update beyond the printed endpoint is needed.

## 6. Disposition

M/T1 specify the required filtration and order; U1–2 certify entry, U3 the current comparison, U4 all incoming exit edges, U5 the sum and every late output. Both ledgers agree. Retain the finite-mass promise for this artifact alongside the separate T2 check. No finding about the divergent half, priority, any replacement export or human approval. Reopen if an essential edge, comparator or normalization is absent or changed.
