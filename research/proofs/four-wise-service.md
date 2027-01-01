# Four-wise sampling suffices for two experts

1 January 2027 · Written proof, maturity 2, not externally reviewed. [Independent review, sources and AI credit](../experiments/closed-structural-trace-correspondence.md#review-colt).

We use [the selectable model and service lemma](../paper/colt/all-cap.md#selectable-service-at-every-allowance). Nature fixes binary loss pairs and return ends $i\le b_i\le T$ jointly before the tape. An issuer must be new or free before play, receives its own value privately at the end, and sees public timing and publications but no relay of private history. Blind assignment, selection, timing and silence cannot depend on values. After deliveries at each end, including idle ends, at most one unused returned pair may be published; at most $B$ in all. Predictions are rational mixtures charged their linear losses against the best fixed expert. $U$ is the minimum sum of row Euclidean norms of a nonnegative allocation with unit column sums, each row supported on disjoint closed physical intervals $[i,b_i]$. Here $R(2\sqrt T)=\min\{T,\sqrt{\ln 2}(2\sqrt T+T/\sqrt{Q+B})\}$, $Q=T/(1+\sqrt T)$.

For clarity, (S5) below charges effective movements in three pieces. In each disjoint row use Cauchy–Schwarz for the physical part, costing $U$ times the full movement norm. At most $K-1$ returns await block completion per tick, hence the waits cost at most $\sqrt{T(K-1)}$ times that norm by summing squares first. In a maximal run of $m$ consecutive prints, $n\ge m$ jobs complete and their service tails stay inside the run, even at truncation. For $n=1$ there is no tail. Otherwise at least $Kn-(K-1)-(m-1)\ge Kn/2$ returning labels meet the first tick physically. These cliques are disjoint across runs; a row meets each at most once. By the triangle inequality the vector of clique sizes has norm at most $U$, so charging $Kn$ copies of the run norm costs at most twice the physical bound. This argument never depends on a selected value.

**Proposition.** In the blind selectable game, let $T\ge256$, $0\le B\le T$ be integers, $d=2$, $U\le2\sqrt T$. One uniform polynomial-bit-time rule uses at most $4\lceil\log_2(T+1)\rceil$ fair bits on every run and, on every fixed joint table, has expected regret $O(R(2\sqrt T))$ with an absolute constant. It needs no graph, allocation or advice. In particular the lower bound with growing dimension does not extend to two experts.

**Proof.** Write $g_i=\ell_{i1}-\ell_{i2}$, and let $u\in\{0,1\}$ be the mass on expert one of a fixed best expert on the entire table. When $B<\sqrt T$, take the first free issuer, creating one if necessary, and stay silent. Start each list at $1/2$ and on return project $x-g_i/J$ onto $[0,1]$, where $J=\lceil T^{1/4}\rceil$. At the last creation all earlier busy intervals meet the new one at its start, so there are at most $U$ lists by the unit columns. Squared distance to $u$ telescopes on each list, for total excess at most $UJ/8+T/(2J)=O(T^{3/4})$. Here $Q+B\le2\sqrt T$, $Q=T/(1+\sqrt T)$. This branch uses no coins.

**Service and tape.** Otherwise use the block service of (S5), with $K$ the least power of two at least $\max(2,T/B)$. Issue to a fresh predictor every tick. After private deliveries append the labels in increasing order within each batch; each consecutive complete group of $K$ returns creates a job. Serve the oldest waiting job after admissions, even on empty ends and at $T$, printing only its selected member. No peers print. There are $N=\lfloor T/K\rfloor\le B$ jobs. Give each label effective date $d_i$ equal to its group's service end, or $T$ for incomplete or unserved groups. These dates are determined by physical dates alone. Define $A_t$ as $K$ times the printed difference, zero on silence, and $G_t=\sum_{s<t}A_s$. As before, the proof uses
$$
 \sum_i\sqrt{\sum_{t=i}^{d_i}a_t}\le 7L\sqrt{\sum_t a_t}\qquad(a_t\ge0),\qquad L=\lceil\sqrt{TK}\rceil. \tag{S6}
$$
Indeed apply (S5) to $\sqrt{a_t}$. Its run and unfinished-group counts do not use the selection words.

Use four-wise independent uniform words, one per job ordinal. Here is an elementary implementation. Put $p=4\lceil\log_2(T+1)\rceil$, $w=\log_2 K$. Form $N$ groups of $w$ binary columns of height $p$ in order. Choose each column as the first (in increasing binary integer order) outside the union of spans of the columns already in its group together with any at most three **whole earlier groups**. The number forbidden is at most
$$
 2^{w-1}\sum_{j=0}^3 {N\choose j}K^j\le (K/2)(1+NK)^3 < 2^p.
$$
In a dependence among columns from at most four groups the last participating column would have been forbidden. Thus dotting all columns with one uniform $p$-bit vector over $\mathbb F_2$ gives the claimed joint laws by full rank. Interpret the first bit of a group as the least significant, and count offsets from zero. Enumerating $2^p=O(T^4)$ candidates, subsets of up to three groups and binary rank tests is polynomial; construction is deterministic. This is not a table of supplied schedules.

**A clock from the public labels.** The action will be a smooth function of the sampled score and earlier actions. We need the coefficients on earlier actions to be small and independent of the sampled values. At decision $t$ let $I_t=\{i:i\le t\le d_i\}$: take all labels through $t$, removing a complete group for each print before $t$. Include the new label. Compute the least integer $a_t\ge1$ such that
$$
 S_{it}=\sum_{k=i}^t a_k,\quad r_{it}=\lceil\sqrt{S_{it}}\rceil,\qquad \sum_{i\in I_t}1/r_{it}\le1. \tag{S7}
$$
The choice $t^2$ suffices. This is online: no knowledge of which pending labels will be released tonight is used. Let $P=\sum_t a_t$. When $a_t>1$, lowering it by one fails, so $\sum_{i\in I_t}1/\sqrt{S_{it}}>1/\sqrt2$ by $S_{it}\ge2$. As $a_t/\sqrt{S_{it}}\le2(\sqrt{S_{it}}-\sqrt{S_{it}-a_t})$,
$$
 P\le T+2\sqrt2\sum_i\sqrt{S_{i,d_i}}\le T+14\sqrt2 L\sqrt P.
$$
Consequently $P=O(L^2)$ and $\sum_i r_{i,d_i}\le T+7L\sqrt P=O(L^2)$. Put $c_{ti}=L/r_{it}$ on $I_t$, zero elsewhere. Their row sum is at most $L$; after issue each column is nonincreasing, including its disappearance.

**The ideal play.** Set $H=1024L$, $f(v)=(1+e^{-v})^{-1}$. Use the unique solution
$$
 x_t=f\left(-G_t/H+\sum_{i<t}(c_{ti}/H)(x_t-x_i)\right). \tag{S8}
$$
The right side is a contraction since $0<f'\le1/4$. We give the rational implementation below. Append $x_{T+1}=u$ for analysis and write $h_t=x_{t+1}-x_t$. For $t<T$ let $Z_t=\sum_{i:d_i=t}g_i-A_t$, and set $Z_T=0$. The release identity is
$$
 \mathcal R=-\sum_t G_t h_t+\sum_i g_i(x_i-x_{d_i+1})+\sum_t Z_t(x_t-u)+\sum_t Z_t h_t.
$$
Indeed the first sum assigns $A_t$ to $x_{t+1}-u$; that multiplier vanishes at $T$. By $|g_i|\le1$ and the nonincreasing coefficients,
$$
 g_i(x_i-x_{d_i+1})\le\frac{1}{2c_{d_i i}}+\frac{c_{d_i i}}2(x_{d_i+1}-x_i)^2
 \le \frac{r_{i,d_i}}{2L}+\sum_{t=i}^{d_i}c_{ti}\big[(x_t-x_i)h_t+h_t^2/2\big].
$$
The last sum is a weighted difference of squares starting at zero, with a nonnegative contribution at each weight drop. Thus the linear terms together give $H\sum_t h_t\log(x_t/(1-x_t))$ by (S8). For $\phi(x)=x\log x+(1-x)\log(1-x)$, $\phi''\ge4$, so these cost at most $H\ln 2-2H\sum_t h_t^2$, including the endpoint by continuity. Also $\sum_t Z_t^2\le4K^2N\le4L^2$. Hence, by completing the square,
$$
 \mathcal R\le O(L)+\sum_t Z_t(x_t-u). \tag{S9}
$$
The remaining sum cannot be dropped by conditioning on the preceding prints. We prove a bound in absolute first moment.

**A four-wise estimate for feedback with small memory coefficients.** Let $\xi_t$ be centered, $|\xi_t|\le1$, four-wise independent on a deterministic set of $n\ge1$ marked ticks, zero elsewhere. Let $0\le\lambda\le1/\sqrt n$. For deterministic real $b_t$ and lower triangular $M$ assume
$$
 \max_t\sum_i|M_{ti}|\le2/1024,\qquad
 \sum_{i<a}\max_{t\ge a}|M_{ti}|\le1/1024\quad\text{at every cut }a. \tag{S10}
$$
For the unique causal solution
$$
 X_t=f\left(b_t+\lambda\sum_{j<t}\xi_j+\sum_{i\le t}M_{ti}X_i\right)
$$
we claim
$$
 \mathbb E\left|\sum_t \xi_t X_t\right|\le C\sqrt n. \tag{S11}
$$
No conditional independence is assumed. We prove this by keeping a first-order approximation on each time interval; the correction on splitting an interval is of summable order.

*Uniform tests on a block.* For an interval $I=[a,b]$ with $m$ marked ticks, let $y=(y_i)_{i<a}$ denote arbitrary incoming plays, $z$ a common real score shift and $v$ an additional input vector on $I$. Let $F_t(z,y;v)$ be the solution on $I$ with argument
$$
 b_t+z+v_t+\sum_{i<a}M_{ti}y_i+\sum_{a\le i\le t}M_{ti}F_i.
$$
Put $e^j_t=\mathbf1\{j<t\}$ on $I$ and $V_t=\sum_{j\in I,j<t}\xi_j$. Define the random scalar functions
$$
 A_I(z,y)=\sum_{t\in I}\xi_t F_t(z,y;0),\qquad
 B_I(z,y)=\sum_{j<t\text{ in }I}\xi_j\xi_t\,D_v F_t(z,y;0)[e^j].
$$
In particular $B_I=\sum_t\xi_t D_v F_t[V]$ by causality. For derivatives in $(z,y)$ of orders $k=0,1,2$ use the multilinear operator norm on sup-norm directions. There is a nonnegative random $W_I$ with $\|W_I\|_{L^2}\le C$ such that simultaneously for all real $z$ and $\|y\|_\infty\le1$,
$$
 \|D^k A_I(z,y)\|\le W_I(1+|z|)^{3/4}\sqrt m,\qquad
 \|D^k B_I(z,y)\|\le W_I(1+|z|)^{3/4}m. \tag{S12}
$$
The case $m=0$ is trivial. Here are details ensuring that the cost does not grow with the number of incoming plays.

For fixed real $z$ expand $F_t(z+s,y;\tau e^j)$ in the variables $(y,s,\tau)$, including all $j$ simultaneously as an array index. Use the norm
$$
 \sum_{\alpha,k,l}2^{|\alpha|}32^{-k-l}\max_{t,j}|[y^\alpha s^k\tau^l]F_t(z+s,y;\tau e^j)|.
$$
This weighted absolutely summable coefficient space is complete and pointwise products have submultiplicative norm by convolution. The inside-block matrix acts with norm at most $2/1024$ by the row bound; the incoming linear polynomial has norm at most $2/1024$ by the **cut** bound. Thus on the ball of radius two for $F$, the perturbation $q$ of $b_t+z$ in the argument has norm at most $2/32+6/1024<1/8$. Writing $p_t=f(b_t+z)$, the series
$$
 p_t\big[1+(1-p_t)(\exp(-q)-1)\big]^{-1}
$$
has norm at most $1/(2-e^{1/8})<2$ by geometric expansion. Its Lipschitz constant in $q$ is at most $e^{1/8}/(2-e^{1/8})^2<2$ by subtracting the inverses and the exponential series. Composition with the internal matrix is therefore contractive. The resulting fixed series agrees on real inputs in the interior with the unique real response. In particular, for each $0\le k\le3$, $l=0,1$, the sum over $\alpha$ of $2^{|\alpha|}$ times the maximum absolute coefficient of $y^\alpha$ in $\partial_z^k\partial_\tau^l F_t(z,y;\tau e^j)|_{\tau=0}$ over $t,j$ is bounded by an absolute constant, uniformly in $z$. Differentiation follows by local power series uniqueness, or by varying $s$ before taking coefficients.

For fixed $z$ the coefficients are deterministic. Testing any coefficient array of maximum modulus $c$ against $\xi_t$ has $L^2$ norm at most $c\sqrt m$. Testing it against $\xi_j\xi_t$ for $j<t$ has norm at most $cm$: distinct ordered pairs with increasing indices are orthogonal, even when they share one index, by centering and four-wise independence. Thus by the triangle inequality in $L^2$ the same two bounds, up to absolute constants, hold for the suprema over $\|y\|_\infty\le1$ of all derivatives of the tests of total order at most three. Indeed at most a constant times $(1+|\alpha|)^3$ is lost to directional differentiation of a monomial on this cube, absorbed by $2^{|\alpha|}$; the number of variables does not enter. Normalize by $\sqrt m$ and $m$ respectively. For each integer $q$, the supremum $W_q$ of the normalized orders through two for $q\le z\le q+1$ and all these $y$ has bounded $L^2$ norm: use the value at $q$ plus the integral of the suprema for the next derivative. Take $W_I$ to be a constant times $(\sum_{q\in\mathbb Z}(1+|q|)^{-3/2}W_q^2)^{1/2}$. This proves (S12), including for arguments chosen using the very same tape.

*Summing the splitting errors.* Evaluate
$$
 P_I=A_I(z,y)+\lambda B_I(z,y),\qquad
 z=\lambda\sum_{j<a}\xi_j,\quad y_i=X_i\ (i<a).
$$
This is the value plus the first variation of the tested plays with respect to the internal input $\lambda V$, at zero internal input. On a one-mark interval it is exact, since no local noise precedes that mark. At the root $\mathbb E|P_I|\le C(\sqrt n+\lambda n)$ by (S12).

Split $I$ into consecutive $J,D$ with the marks divided as evenly as possible. Interpolate the left input as $\theta\lambda V$ on $J$ for $0\le\theta\le1$, keeping its incoming data fixed. Write $w(\theta)$ for the resulting data $(z_D,y_D)$ at the start of $D$: add $\theta\lambda\sum_{j\in J}\xi_j$ to $z$ and append the interpolated plays in $J$ to $y$. The right part of $P_I$ is exactly
$$
 A_D(w(0))+(A_D\circ w)'(0)+\lambda B_D(w(0)).
$$
Indeed multiplying all internal noise by $\theta$ changes the incoming data and adds the local input $\theta\lambda V^D$, where $V^D$ counts only marks in $D$. Differentiate at zero. The left part is $P_J$, whereas $P_D=A_D(w(1))+\lambda B_D(w(1))$.

Let $M_* =\lambda\max_{k\in J}|\sum_{j\in J,j\le k}\xi_j|$. Then $\|w'\|_\infty\le CM_*$, $\|w''\|_\infty\le CM_*^2$ uniformly in $\theta$: differentiate the left fixed point, invert $I-\operatorname{diag}(f')M_{JJ}$ by a geometric series in row norm, and use bounded $f''$ on the resulting squared first input derivative. All plays lie in $[0,1]$ and $|z_D|\le |z|+M_*$. Taylor's formula for $A_D\circ w$ and the first derivative bound for $B_D\circ w$, using (S12), give
$$
 |P_J+P_D-P_I|\le C W_D(1+|z|+M_*)^{3/4}
 \left[\sqrt m\min(M_*^2,M_*)+\lambda m M_*\right]. \tag{S13}
$$
For the linear alternative in the minimum simply bound both the change in $A_D$ and the subtracted derivative by first derivatives.

Any sum of $r$ consecutive marks has fourth moment at most $3r^2$ by expansion. Its maximum absolute prefix sum has $L^4$ norm $O(\sqrt r)$: pad to a power of two $p<2r$ (or $p=r$), decompose a prefix into at most one aligned block of each dyadic size $h$, and bound the $L^4$ norm of the maximum at that size by $(3ph)^{1/4}$ before summing geometrically. Thus $\|z\|_4\le C$, $\|M_*\|_4\le C\lambda\sqrt m$. Use $\min(a^2,a)\le a^{5/4}$ for $a\ge0$. By Cauchy–Schwarz with $W_D$ and Hölder ($3/4+5/4=2$), the expectation in (S13) is at most
$$
 C\sqrt m\big[(\lambda\sqrt m)^{5/4}+(\lambda\sqrt m)^2\big]
 \le C\sqrt m (m/n)^{5/8}.
$$
At depth $l$ the counts sum to at most $n$ and every nonsingleton count is at most $2n/2^l$. Thus that level costs $O(\sqrt n\,2^{-l/8})$. Telescoping to the leaves proves (S11).

**Application and finite computation.** Mark the service ends strictly before $T$. For their count $n\le N$, take $\xi_t=Z_t/(2K)$, $\lambda=2K/H$, $b_t=-H^{-1}\sum_{i:d_i<t}g_i$. The marks and $b_t$ are deterministic for the fixed table. The words give four-wise independence, centering and $|\xi_t|\le1$ even for labels in a common physical batch. Also $\lambda\sqrt n\le2\sqrt{KT}/H\le1$. Equation (S8) has exactly the input in (S11), with off-diagonal entries $-c_{ti}/H$ for $i<t$ and diagonal $\sum_{i<t}c_{ti}/H$. The row bound follows from (S7); for $i<a$ the largest modulus on $t\ge a$ is attained at $a$ by column monotonicity. This is (S10). Consequently $\mathbb E|\sum_t Z_t(x_t-u)|=O(K\sqrt n)=O(L)$, using also the second moment for the comparator. If there are no marks the sum vanishes. This closes (S9) without treating any earlier play as independent of the word about to be used.

For an actual rational rule take the least power of two $D\ge64T^2$. Recompute chronologically from public prefixes. At each tick start the current scalar at $1/2$ and perform $\log_2 D+2$ iterations of (S8) with earlier **rounded** plays fixed. For an argument $v$, $a=|v|\le T+1$, use $P_m=\sum_{j=0}^m a^j/j!$ at the first $m\ge0$ with $m+2\ge2a$ and $2a^{m+1}/(m+1)!\le1/D$. The tail is at most $1/D$ by the term ratio. Use $P_m/(1+P_m)$ for $v\ge0$, $1/(1+P_m)$ otherwise; round to the nearest grid point of mesh $1/D$, ties upward. Each iteration errs by at most $2/D$. The test succeeds by $16(T+1)$ using $k!\ge(k/e)^k$ and $D<128T^2$. As the scalar contraction factor is at most $1/4$, each output is within $4/D$ of the exact solution with its rounded past. The whole vector map has sup-norm contraction factor at most $(2/1024)/4$; equivalently, comparing exact local solutions for the two pasts costs at most $(1/4096)/(1-1/4096)$ times the maximum previous error. Induction gives error at most $8/D$ throughout. Publication is unchanged so the regret change is at most $8T/D$. The clock tests involve integer roots and sums of at most $T$ fractions of polynomial bit length; the rounded inputs reset the precision each iteration. Exact Taylor arithmetic uses only polynomially many bits (a common denominator is the argument denominator to power $m$ times $m!$). All chronological replays together require at most $T(T+1)/2$ scalar solves. No action, unprinted payload, extra bit or future label is consulted: prior timed batches identify the complete groups already served and their printed values give $G_t$, so replay agrees by induction. Only the publisher needs the fixed seed.

Finally $K\le2T/B$, $Q+B\le2B$ in this branch, so $O(L)=O(T/\sqrt{Q+B})$. Intersect with the bound $T$ and combine with the private branch. This is the asserted order; the unrestricted converse applies by inclusion. $\square$
