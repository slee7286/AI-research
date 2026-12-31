# Many experts in polynomial bit time without a cap input

[Decision and review](../experiments/square-anonymous-print-dependency-equivalence.md#review-colt) · 31 December 2026 · Written proof, level 2. Hermes gpt-6.3-astra assisted with the proposed argument, checks and writing. The AI integrator reconstructed the argument and edited the record. No human or formal verification or priority claim.

Use the [manuscript's model](../paper/colt/manuscript.md), in particular public arrival labels, private issuers, mixtures, a value-blind assignment and publication process and one fixed joint table against one best expert. In the physical program a unit of each label is divided among nonnegative rows supported on physical chains and the cost is the sum of row Euclidean norms. It is not the cost of the publication graph.

For each integer $T\ge256$, integer $d\ge2$ and integer $0\le B\le T$, the mixture algorithm below, given only $(T,d,B)$, takes polynomial total bit time in $T,d$ including replay, and at most $O(T\log T)$ independent fair bits. For every fixed joint table $\ell_s\in\{0,1\}^d$, integer $s\le b_s\le T$, write $U=UB(S)$ for the physical program on $S_t=\{s:b_s<t\}$, $L_u=T/\sqrt{T/u+B}$. With a universal constant, it satisfies
$$
 \mathbb E\left[\sum_t\langle p_t,\ell_t\rangle-\min_j\sum_t\ell_{tj}\right]
 =O\!\left(\min\{T,\sqrt{\ln d}\,(U+L_U)\}\right)
$$
in the sense of an upper bound. Expectation is over the learner only. This implies the requested bound simultaneously for every real $2\sqrt T\le C\le T$ with $U\le C$. It is not a bound on absolute regret. No advice, posterior, comparator, future dates, cap, fractional allocation or real arithmetic oracle is supplied. Publications are limited on every tape. Written argument, not formal or human verification.

The key is to freeze motion through $t-2$, not to solve a vector analogue of the scalar implicit equation. A smooth approximation to total variation on a lifted simplex has both a linear and a local quadratic error bound. Freezing costs a second diagonal in the delay charge. It leaves an ordinary scalar objective whose approximate first-order condition can be found by ascent, even if it is not concave. The other part of the same entropy penalty pays for sampling without taking a maximum of noisy coordinates.

## Construction and proof

**1. Observable switch and private lists.** Put $D=\lceil\log_2 d\rceil$, $q=T/U$. Thus $\ln d\le D\le 2\ln d/\ln 2$. Before decision $t$ set $P_t=\{s:s\le t\le b_s\}$. Its size is $t-\sum_{k<t}|J_k|$, where $J_k$ is the physical batch at the end of tick $k$. At intermediate budgets let $a$ be the first $t$ with $B|P_t|>T$, or $T+1$ if absent. Set $a=T+1$ at $B=0$ and $a=1$ at $B=T$. Keep the first crossing even if congestion falls.

Before $a$ publish nothing. Use the first-created free copy, opening one only if necessary (BOLD). The prefix through $n=a-1$ uses exactly $W=\max_{t\le n}|P_t|$ copies, with empty maximum zero: busy copies correspond one-to-one to pending earlier labels. Each chain meets each such set at most once, so summing the unit columns in any feasible allocation gives $|P_t|\le U$. Thus $W\le U$ and $BW\le T$.

On each private list restart uniform multiplicative weights in successive blocks of planned lengths $m=1,2,4,\ldots$. Take the largest reciprocal power of two $\eta\le\min(1/2,\sqrt{D/m})$, play the normalized weights and multiply by $1-\eta$ on a one loss. Every preceding list loss has returned at reuse. Include the final update analytically even if still outstanding. In a block, total weight has ratio $1-\eta\langle p,\ell\rangle$ per step. Comparing its log to that of any one expert and using $-\ln(1-\eta)\le\eta+\eta^2$ gives excess at most $\ln d/\eta+\eta m$. For $m>4D$ this is at most $3\sqrt{mD}$; otherwise use $m\le2\sqrt{mD}$. On a length-$r$ list the largest started block has $m\le r$; summing the geometric series costs at most $12\sqrt{rD}$. Against the same expert on all lists, the prefix therefore costs at most
$$
 12\sqrt{nWD}\le 12T\sqrt{D/\max(q,B)}\le12\sqrt{2D}\,L_U.
$$
At an intermediate crossing $B>q$ and $T/\sqrt B\le\sqrt2 L_U$. Without a suffix this ends the proof of regret. The private update uses integers: with $\eta=1/h$, multiply by $h-\ell_j$ and normalize only to play. Choose $h$ by squared integer comparisons. Products and their sum use $O(T\log T+\log d)$ bits.

**2. Suffix record.** From the crossing onward open a fresh copy at every decision. Always return all vectors privately to their issuers after play. Ignore prefix labels for publication and suffix prediction, even on a late tied return. Keep all physical ticks, including empty ones. For $0<B<T$ let $K$ be the least power of two at least $2T/B$, and
$$
 H=\left\lceil\max\{4K,\sqrt{TK/D}\}\right\rceil.
$$
Use disjoint fixed blocks of $\log_2K$ fair bits indexed by label; $X_s=1$ if the block is zero. Publish the first $B$ marked suffix returns in order of delivery then increasing label. After visible fill play expert $d$ starting at the next decision, even on exact fill. For $B=T$ put $K=1$, $X_s=1$, $H=0$, print every return and never fall back. These choices use neither values nor actions to control routing, order, timing or silence. We first analyze the experiment with all marked suffix returns printed and no fallback.

**3. A scalar objective on the simplex.** All subsequent time and label sums refer to the suffix unless indicated. Write $o=\mathbf1/d$, $z(p)=(p+o)/2$, $z_t=z(p_t)$, $f(p)=\mathrm{KL}(z(p)\|o)$. Play $p$, not $z(p)$. Define
$$
 h_i^2=\sum_j\frac{(z_{i+1,j}-z_{i,j})^2}{z_{i+1,j}+z_{i,j}},\qquad
 r_{s,k}=\left(\epsilon^2+\sum_{i\le k:\,s\le i\le b_s}h_i^2\right)^{1/2},\qquad
 V_k=\sum_s(r_{s,k}-\epsilon),\qquad \epsilon=1/T.
$$
Unstarted labels contribute zero; retain completed radii. In particular $V_k=0$ before the suffix. Let
$$
 \Psi_v(x,c)=\sum_j\sqrt{(x_j-c_j)^2+v^2(x_j+c_j)^2},\qquad
 \widehat G_t=K\sum_{s:\,b_s<t}X_s\ell_s,\qquad \lambda_t=H+V_{t-2}/D.
$$
With $A_t(p)=\sum_{a\le s<t:\,b_s\ge t}\Psi_{r_{s,t-2}}(z(p),z_s)$, use the objective
$$
 F_t(p)=A_t(p)-\langle\widehat G_t,p\rangle-\lambda_t f(p).
$$
Select $p_t$ by the bit algorithm in step 8 to satisfy
$$
 \langle\nabla F_t(p_t),y-p_t\rangle\le1/T\quad(y\in\Delta_d). \tag{A}
$$
All radii and coefficients here are fixed before solving: the last used motion is from $p_{t-2}$ to $p_{t-1}$. Pending membership uses batches through $t-1$, including unprinted labels. A return at $t-1$ is no longer pending at $t$; its last motion $h_{t-1}$ enters $V_{t-1}$ at decision $t+1$, not $t$. No prefix prediction initializes the suffix.

**4. Pathwise cost of pending reports.** Fix any one expert $u$ (a unit vector) and append $p_{T+1}=u$ only in the analysis. Write $\delta_t=p_{t+1}-p_t$, $V=V_T$, and $Z_t=\sum_{s:\,b_s=t}(1-KX_s)\ell_s$. Splitting each loss at its return and telescoping gives
$$
 R_{\rm suf}(u)=-\sum_t\langle\widehat G_t,\delta_t\rangle
 +\sum_s\langle\ell_s,p_s-p_{b_s+1}\rangle
 +\sum_t\langle Z_t,p_{t+1}-u\rangle. \tag{B}
$$
Only the first term uses importance weighting of delivered losses. The middle summand is at most $\|z_s-z_{b_s+1}\|_1$ because the loss range is at most one and the difference of the played vectors has zero sum.

Here is the needed dimension-free linearization bound. For one coordinate write $\phi_v(x,c)=(x+c)g((x-c)/(x+c))$, $g(w)=\sqrt{w^2+v^2}$. For a change from $x$ to $y$, put $w_x=(x-c)/(x+c)$ and similarly $w_y$. Subtracting the tangent in $x$ gives exactly
$$
 (y+c)[g(w_y)-g(w_x)-g'(w_x)(w_y-w_x)].
$$
Since $|g'|\le1$, $0\le g''\le1/v$ and $w_y-w_x=2c(y-x)/((x+c)(y+c))$, this is bounded by both $4|y-x|$ and $2(y-x)^2/[v(x+y)]$; for the latter use $(x+c)^2(y+c)\ge c^2(x+y)$. All lifted coordinates are positive. Summing and using $\|z_{t+1}-z_t\|_1\le\sqrt2 h_t$ gives a remainder at most
$$
 6\min(h_t,h_t^2/v)\le18(\sqrt{v^2+h_t^2}-v)
 \le18(r_{s,t}-r_{s,t-2})
$$
for $s\le t\le b_s$, $v=r_{s,t-2}$. The middle inequality follows by rationalizing and splitting at $h_t=v$. The last includes the skipped movement if present. The sum over this interval is at most $36(r_{s,b_s}-\epsilon)$ since each radius increment occurs at most twice.

Telescope $\Psi$ on that interval. Its starting value at $z_s$ is $2\epsilon$; the final value dominates the required distance. Changing the parameter between steps costs at most twice its increase since $0\le\partial_v\Psi_v(x,c)\le\sum_j(x_j+c_j)=2$. At $t=s$ the gradient in the first lifted argument is the constant vector $v\mathbf1$, so its pairing with the movement is zero; it need not appear in $A_s$. This also covers $b_s=s$. Summing over labels yields
$$
 \sum_s\langle\ell_s,p_s-p_{b_s+1}\rangle
 \le 2+38V+\sum_t\langle\nabla A_t(p_t),\delta_t\rangle. \tag{C}
$$

**5. Paying physical delay with lagged entropy.** Write $k_t=\mathrm{KL}(z_{t+1}\|z_t)$. The affine lift gives exactly $\langle\nabla f(p_t),\delta_t\rangle=f(p_{t+1})-f(p_t)-k_t$. Also $k_t\ge h_t^2/2$: on each coordinate the second derivative of $x\ln x$ along the segment is bounded below in the scalar argument by $1/\max(x,y)\ge1/(x+y)$, and linear terms cancel in the divergence. Use (A) at $y=p_{t+1}$ in (B)–(C). Since $0\le f\le\ln d$ and $\lambda_t$ is nondecreasing, summation by parts gives
$$
 R_{\rm suf}(u)\le 3+39V+H\ln d-\frac1{2D}\sum_t V_{t-2}h_t^2
 +\sum_t\big[\langle Z_t,p_{t+1}-u\rangle-Hk_t\big]. \tag{D}
$$
Here $V\ln d/D\le V$. To pay the linear charge, the reverse triangle inequality bounds each $r_{s,T}-r_{s,i-1}$ by the norm of the movements on $[s,b_s]\cap[i,T]$. On any physical chain these sets are disjoint. Pair with the original unit-column allocation, putting zero demand on prefix labels, and apply row Cauchy–Schwarz, then minimize:
$$
 V-V_{i-1}\le U\sqrt{\sum_{t\ge i}h_t^2}.
$$
With $\Delta V_i=V_i-V_{i-1}$ and $h_t^2\le2$,
$$
 \sum_t V_{t-2}h_t^2=\sum_i\Delta V_i\sum_{t\ge i+2}h_t^2
 \ge\sum_i\Delta V_i\left[(V-V_{i-1})^2/U^2-4\right]
 \ge V^3/(3U^2)-4V.
$$
The last comparison integrates the decreasing function $(V-v)^2$ by left rectangles. Deleting two diagonals, not one, is essential. Thus the $V$ terms in (D) are at most $41V-V^3/(6DU^2)\le656 U\sqrt D$: split at $V=16U\sqrt D$. No chain or future information enters play. For full publication the remaining batch terms vanish and the bound is deterministic.

**6. Paying sampled releases without a second logarithm.** At an intermediate crossing condition on the whole fixed table and marks delivered strictly before $t$ in the uncensored experiment. This fixes $p_t,u$ and the arriving suffix labels. Their marks are independent and fresh. The term $\langle Z_t,p_t-u\rangle$ has mean zero; in general $\langle Z_t,\delta_t\rangle$ does not. Set $z=z_t$, $w=z_{t+1}$. Nonnegativity of the divergence from $w$ to the normalized vector with entries $z_j\exp(2Z_{tj}/H)$ gives, pathwise,
$$
 \langle Z_t,\delta_t\rangle-Hk_t
 \le H\ln\sum_j z_j\exp(2Z_{tj}/H)-2\langle Z_t,z\rangle. \tag{E}
$$
Nonnegativity itself follows from $\ln r\le r-1$. For each coordinate, each summand $Y=(1-KX_s)\ell_{sj}$ in $Z_{tj}$ is centered, bounded in absolute value by $K$, with second moment at most $K-1$. As $H\ge4K$, $e^v\le1+v+v^2$ for $|v|\le1/2$ gives $\mathbb E e^{2Y/H}\le\exp(4(K-1)/H^2)$. Multiply over the $m_t$ arriving suffix labels, not over coordinates. Jensen for the log in (E) then bounds its conditional expectation by $4m_t(K-1)/H$ because the $z_j$ sum to one. This includes empty batches and the last movement to $u$. Neither a maximum over coordinates nor independence of the next prediction is needed. The sum including the endpoint price in (D) is at most
$$
 H\ln d+4T(K-1)/H=O(\sqrt{TKD}+KD+D).
$$
When $D\le B$, this is $O(T\sqrt{D/B})$ by $K<4T/B$ and $B\le T$. When $D>B$ at a crossing, $q<B$ implies $L_U\sqrt D>T/\sqrt2$; use the trivial $T$ bound for the actual policy. There is no need to test this regime using $U$ in the algorithm.

**7. Censoring and one comparator.** On time-ordered batches the visible count is exactly the minimum of $B$ and the number of marked suffix labels so far: append only the first remaining slots by increasing label. Below capacity no earlier mark could have been suppressed. Couple to the unlimited prints on the same original marks. If the total suffix count $N_X<B$ all actions agree; otherwise charge at most $T$, including equality. With $\mu=\mathbb E N_X\le B/2$, $\operatorname{Var}(N_X)\le\mu$,
$$
 \Pr(N_X\ge B)\le\frac{\mathbb E(N_X-\mu+1)^2}{(B-\mu+1)^2}\le\frac{2}{B+2}\le\frac1{\sqrt{2B}}.
$$
Do not condition step 6 on avoiding fill. No publications occur before the switch; none are reserved for late prefix reports. A suffix shorter than $B$ changes none of the parameters. Fix $u$ throughout to be the least-index global minimizer, fixed before marks; the learner never needs it. Add step 1 to the suffix estimate, using $T/\sqrt B\le\sqrt2 L_U$ only at intermediate crossings. At $B=0$ or no crossing there is only the private bound, at $B=T$ only the unsampled public bound. Since $U\ge\sqrt T$ by the triangle inequality on the allocation rows, additive constants are harmless. Truncate at $T$ and use monotonicity in $U$ for the cap statement.

**8. Uniform bit computation and replay.** Set $N=Td$, $R=N^4$. On the simplex $|F_t|\le R$ and the Euclidean Hessian operator norm is at most $R$. Indeed $1/(2d)\le z_j\le1$, $1/T\le v\le2T$, $V\le2T^2$, $H\le16T$, $\lambda_t\le3T^2$, $\|\widehat G_t\|_\infty\le4T^2$, and $\Psi_v\le2+2v$. The second derivative of one coordinate in the lifted argument is $4v^2c^2/\phi_v(x,c)^3\le4/(vx)$. The affine lift adds a factor $1/4$ for second derivatives; that of $f$ in $p_j$ is $1/(4z_j)$. Hessians are diagonal, so summing these bounds suffices.

Start anew at each decision: uniform for $H>0$, otherwise the least-index vertex minimizing the released sum $\widehat G_t$ (not future losses). Fix $\alpha$ the largest reciprocal power of two at most $1/(8RT)$. Compute a rational gradient $g$ within $1/(16T)$ coordinatewise. Take the least index $j$ maximizing $g_j$. If $g_j-\langle g,p\rangle\le1/(2T)$ return $p$; otherwise set $p\leftarrow(1-\alpha)p+\alpha e_j$. The error on any simplex displacement is at most $1/(8T)$, proving (A) on exit. Every update increases the true fixed objective by at least $3\alpha/(8T)-R\alpha^2\ge\alpha/(4T)$, using $\|e_j-p\|_2^2\le2$. Thus at most $1+8RT/\alpha$ gradient evaluations suffice. This is polynomial, not a search over nets or an assumption that a general variational inequality is easy.

For specificity take $M=2^b$ the least power of two at least $N^{10}$. Save the played rationals exactly. Compute $h_i^2,r_{s,t-2}^2$ as exact rationals from those plays and physical intervals. For $V_{t-2}$ truncate each radius toward zero to a multiple of $1/M$ and subtract $1/T$ exactly. For each pending coordinate use the original squared radius $v^2$ and truncate the signed quantity
$$
 \frac{(x-c)+v^2(x+c)}{2\sqrt{(x-c)^2+v^2(x+c)^2}}
$$
to the same grid. Its square is rational; truncate a nonnegative root of $P/Q$ by $\lfloor\sqrt{\lfloor M^2P/Q\rfloor}\rfloor/M$, restoring the sign. No equality test on sums of radicals is used. For $x=z_j$ compute $\ln(dx)$ by the first $m=d(b+d+2)$ terms of $2\sum_{i\ge0}y^{2i+1}/(2i+1)$, $y=(dx-1)/(dx+1)$ (integrate the geometric series). Since $|y|\le1-1/d$, the tail is at most $2d\exp(-2m/d)\le1/M$. Use $(1+\ln(dx))/2$ for the entropy gradient. The total coordinate error is at most $[T+T(d+2)+3T^2]/M\le1/(16T)$ by $|\ln(dx)|\le d$ and the coefficient bounds. Compute comparisons, ties, $D,K,H$ and grid sizes by integer operations; e.g. $\lceil\sqrt{TK/D}\rceil=1+\lfloor\sqrt{\lfloor(TK-1)/D\rfloor}\rfloor$.

To see that the arithmetic bound is on bits, put $J=1+8RT/\alpha$. Each iterate has common denominator dividing $d(1/\alpha)^J$, hence bit length $O(\log d+J\log N)$ per coordinate, independent of denominators on earlier ticks. Adding at most $Td$ rational energy terms for a squared radius needs at most their summed bit lengths plus logarithmic overhead using product denominators. The log series at each trial uses powers of one rational with exponent at most $2m$ and $m$ additions, again polynomial bit length even with product denominators. Square roots of integers can use bisection. No approximate coefficient or gradient denominator is fed into the next iterate; only the index and stop test are. With polynomially many coordinates, labels and iterations, schoolbook arithmetic suffices.

A fresh copy reconstructs $a$ from counts, checks fill, and otherwise replays decisions chronologically from $a$ through the current one, using at each $i$ only records through $i-1$. The printed sum is exact below capacity. After reconstructing $p_i$, add $h_{i-1}^2$ to squared radii for labels pending at $i-1$ including that tick's new label, even if just returned, for use at $i+1$; initialize label $i$ at $\epsilon^2$. Skip the first such update at $a$. This yields precisely the frozen coefficients by induction, including after empty arrivals. Rational ties are deterministic. Each time index is solved at most $T$ times across fresh copies, not via recursive branching. Sorting, record scans, transmission of the permitted record, and storing private lists all add polynomial work. The only randomness for mixture play is at most $T\log_2 K$ addressed bits at intermediate budgets, zero at the endpoints. There is no random-length draw for a rational mixture, and no replay of a private action.

## Checks, dependence and reversal

The [prior unknown-cap argument](unknown-cap.md) chooses an array by minimax, not an implementation. The scalar method in the manuscript already pays for delayed motion and censoring. Joulani, György and Szepesvári (ICML 2013, Algorithm 1 and Theorem 1, pp. 4–5) supply private free lists. Gatmiry and Schneider (arXiv:2407.00571v1, (3), Algorithm 1, Theorem 1, pp. 5–6) use the visibility sets and Hedge on orders; here those chains are analysis only. The added step is the lagged, lifted scalar objective and a bit-accurate stationarity test. No fast practical solver or graphwise lower bound follows.

Independent sign check: collect the contributions for one label s in (B). These are respectively KX times the loss paired with the return-successor minus u, the loss paired with play minus return-successor, and the remaining (1−KX) times the first displacement. Thus the unsampled middle term has no inverse-probability multiplier. In (C) the Taylor term has a plus sign; the gradient condition cancels it against the released term, leaving a negative entropy divergence. The diagonal loss really is two: increment i first appears as a coefficient at i+2. For the dual estimate split each tail norm among its rows by the label weights; within each row distinct closed pending intervals share no tick. This gives the same full U even with labels from the discarded prefix. The polynomial ascent is inside one tick with past rational plays frozen, so neither nonconcavity nor a product of all historical gradient denominators blocks the runtime claim.

A contrary check on unbiasedness: at T=256, d=3, B=8 hold labels 212–243 until 253, all others immediate, only label 244 losing on coordinate one. Switch at 244 (33 pending), then K=64,H=256. With no mark the next weight is uniform; with a mark a first weight at least 1/4 would give lifted mass at least 7/24, hence a competitor at most 17/48. Transferring it would give a first-order gain at least (64−128·3/14)/4=64/7, impossible. The expected batch error paired with the move exceeds 21/256, not zero. The conditional exponential argument, not independence of the next play, pays for it. Reopen on a legal replay mismatch, unpaid diagonal, arithmetic precision failure or violation of the hard budget.
