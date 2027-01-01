# How many returned reports must be shared?

## Abstract

A delayed loss vector can free the predictor that issued it without informing any other predictor. We study binary losses on $d$ experts when return labels are public but only $B$ returned vectors may be shared on any run. Routing and publication cannot encode values. For a cap $C$ on the fractional chain cost of physical returns, put $Q=T/(1+C-\sqrt T)$. The minimax expected regret against one fixed expert in hindsight is of order
$$\min\{T,\sqrt{\ln d}\,(C+T/\sqrt{Q+B})\}.$$
One polynomial-bit mixture policy knows only $T,d,B$. It counts private assignments that bring a predictor's list length to a square. When the count warrants paying for sampling, it starts a public predictor from scratch. Its movement penalty accounts for both delayed reports and the dependence of the next prediction on the sampled batch. Two separate input laws give matching obstructions even to policies told the cap. The result concerns cap classes, not optimality on each return graph. At twice the minimum physical cap, allowing only one selected return to be published per end preserves this order for every number of experts and every allowance. Sampling one report from each completed block lets the same entropy penalty cover both waiting and the effect of the sample on the next prediction. This all-dimension guarantee has a randomness cost: with only logarithmically many bits in the horizon, even a perfect expert can be hidden long enough to force nearly maximal regret while the benchmark is sublinear.

## Model and theorem

Let $T\ge256$, $d\ge2$, $0\le B\le T$ be integers. Before the learner's coins, fix an unknown joint table $(\ell_s,b_s)_{s=1}^T$ of vectors in $\{0,1\}^d$ and integer dates $s\le b_s\le T$. Dates and values may be related. Before predicting at $t$, irrevocably choose a new issuer (even if one is free) or one whose last report has returned. Play $p_t\in\Delta_d$, incurring $\langle p_t,\ell_t\rangle$; there is no separate loss observation. Play does not affect reports. At the **end** of $t$, deliver each vector in $J_t=\{s:b_s=t\}$ privately to its issuer; the timed label set, even if empty, is public. Decision $t$ sees arrivals only through $t-1$.

The publisher may disclose returned labeled vectors, at most $B$ distinct labels on every tape. Repetitions are free. Routing and all publication choices, including indices, timing, order, repetition and silence, can use only parameters, time, assignments, available arrival metadata and input-independent randomness, never values or predictions. The chosen issuer has its own returned vectors, the possibly shared random tape and the public record (timed arrivals, assignments including the current one, and publications to date). No relay via actions, private state or tape position is allowed.

Measure physical visibility by $S_t=\{s:b_s<t\}$ regardless of disclosure. Use the order program of Gatmiry and Schneider (arXiv:2407.00571v1, §3.2, (3)). A chain is an increasing sequence with $b_s<t$ for each earlier and later pair $s,t$; equivalently its closed intervals $[s,b_s]$ are disjoint. For maximal chains $P$ put
$$U=\min_{\lambda}\sum_P\|\lambda_P\|_2,\qquad \lambda_{Ps}\ge0,\quad \lambda_{Ps}=0\ (s\notin P),\quad \sum_P\lambda_{Ps}=1.$$
Every chain extends to a maximal one. Zero-pad and sum coincident rows, which cannot increase the cost by the triangle inequality. Singletons give feasibility and $U\le T$; the constraints give compactness, and summing the rows gives $U\ge\sqrt T$. Neither graph nor allocation is an input.

For real $\sqrt T\le C\le T$ define $A_C=1+C-\sqrt T$, $Q_C=T/A_C$, $L_C=T/\sqrt{Q_C+B}$, $x=\ln d$, $R(C)=\min\{T,\sqrt x(C+L_C)\}$. Write $\mathcal R=\sum_t\langle p_t,\ell_t\rangle-\min_j\sum_t\ell_{tj}$. Let $V_d(T,C,B)$ be the infimum over legal policies, allowed to know $C$, of the maximum over tables with $U\le C$ of $\mathbb E\mathcal R$ over learner coins.

**Theorem.** For every $T,d,B$ as above the policy below, specified before $C$, uses polynomial total bit time in $T,d$ and $O(T\log T)$ independent fair bits, including replay. For every fixed table it has $\mathbb E\mathcal R\le1200R(U)$. For each admissible $C$ and each policy even given $C$, some fixed table with $U\le C$, chosen before its coins, gives $\mathbb E\mathcal R\ge R(C)/2800$. In particular $V_d(T,C,B)\asymp R(C)$ simultaneously over caps. The constants are not optimized.

For $C\le2\sqrt T$, $Q_C+B\le2T$ implies $C\le2\sqrt2 L_C$; the order is $\min(T,L_C\sqrt x)$. For $C\ge2\sqrt T$, $C/2\le A_C\le C$ gives $T/C\le Q_C\le2T/C$; the order is $\min\{T,\sqrt x(C+T/\sqrt{T/C+B})\}$. These descriptions agree up to constants at the join. Neither identifies a regime the policy must recognize.

### Relation to earlier models

Joulani, György and Szepesvári (ICML 2013, Fig. 1, Algorithm 1 and Theorem 1) give the free-instance reduction and the list decomposition we use before their concavity step. With constant context, rewards $1-\ell$, and delay $b_s-s$, their feedback update follows prediction and goes to the issuing instance. This gives our private lists, not a shared value at a later decision. A common release to every future decision cannot in general represent an unpublished vector visible at one issuer and then invisible at another. Adding the public record as context still requires constructing and pricing a legal publisher. Korotin, V’yugin and Burnaev (arXiv:1902.10433v1, §3.2 and Algorithm 3) update a master from every revealed loss. Van der Hoeven, Hadiji and van Erven (arXiv:2102.07521v2, pp. 2, 5) give the active agent its gradient before bit-limited communication. Here even that agent may still be waiting. Gatmiry and Schneider's Algorithm 1 takes the graph and an allocation; we use their program only in analysis. Our lower proof uses the bounded-query test of Li and Li (arXiv:2612.33697v1, Appendix D.1 (19) and D.2), including their many-expert calculation. The additional task is to identify decisions on which that test applies to the **entire** information available.

## Proof of the upper bound

Fix the least-index global best expert $u$ as a unit vector for analysis, before any marks. All parts compare to this same $u$. Set $D=\lceil\log_2 d\rceil$, so $x\le D\le2x/\ln2<3x$.

### 1. Private assignments and the transition

For now consider running privately throughout, using the first-created free issuer and creating one only when none is free. All issuers with an outstanding earlier label are busy, including a label due at the end of the current tick. Each issue makes one issuer busy; simultaneous returns free exactly the corresponding issuers after prediction. Let $n_i(j)$ count assignments to list $i$ through issue $j$, including any pending one. Put
$$\sigma_j=\sum_i\sqrt{n_i(j)},\qquad M_j=\sum_i\lfloor\sqrt{n_i(j)}\rfloor.$$
Both start at zero, $M_j\le\sigma_j\le2M_j$, and $M_j$ increases by one exactly at positive square lengths, including one. A return or a weight restart never resets it.

At $B=0$ stay private ($a=T+1$); at $B=T$ start publicly ($a=1$). Otherwise switch permanently at the first decision $a\le T$ with $BM_{a-1}^2>T^2$, or set $a=T+1$ if none. Test before assignment. Up to $n=a-1$ the actual assignments agree with the private run by induction on the past batches. No counterfactual continuation is computed. There are no private-phase publications.

On each private list start uniform multiplicative weights afresh in successive blocks of planned lengths $m=1,2,4,\ldots$. Let $h$ be the least power of two at least two with $h^2D\ge m$. Play normalized weights; on return multiply coordinate $j$ by $h-\ell_j$. At reuse all earlier responses are available. For the last assignment on each list include its update in the analysis even if outstanding at the transition. With $\eta=1/h$, after canceling common factors the total-weight ratio is $1-\eta\langle p,\ell\rangle$. Its log is at most $-\eta\langle p,\ell\rangle$, whereas the chosen expert's log multiplier is at least $-(\eta+\eta^2)\ell_u$ since $\eta\le1/2$. Thus a block costs at most $x/\eta+m\eta$ in excess, at most $3\sqrt{mD}$ for $m>4D$; otherwise use $m\le2\sqrt{mD}$. The last started length is at most the list length. Summing the geometric series, even with an incomplete block, costs at most $12\sqrt{Dn_i(n)}$ per list.

Write $r=T/\sqrt B$ for $B>0$ and $r=\infty$ otherwise, and $Y=\min(\sigma_T,r)$. At intermediate budgets the last private issue was authorized with $M_{n-1}\le r$, so $M_n\le r+1$. This includes a first strict hit at issue $T$ with no suffix. Therefore $\sigma_n\le\min(\sigma_T,2(r+1))\le4Y$, and prefix excess is at most $48\sqrt D\,Y$, also at the endpoints. **If an intermediate suffix actually starts, $r<M_n\le\sigma_T$, so $Y=r$.** This is what authorizes the sampling price.

### 2. Paying for the lists with physical slack

Let $e_s=b_s-s$. Each chain has $\sum_{s\in P}(1+e_s)\le T$. Pair $\sqrt{1+e_s}$ with the unit columns, then use row Cauchy–Schwarz to get $\sum_s\sqrt{1+e_s}\le\sqrt T U$. For integer $e\ge1$, $\sqrt e/(\sqrt{1+e}-1)=\sqrt{1+1/e}+1/\sqrt e\le1+\sqrt2$. Hence
$$\sum_s\sqrt{e_s}\le(1+\sqrt2)\sqrt T(U-\sqrt T).$$
For the all-private lists $I_i$ in **creation order**, put $N_i=\sum_{j\ge i}|I_j|$ with zero terminal tail. Each assignment to a later list sees issuer $i$ busy from a unique $s\in I_i$ with $s<t\le b_s$. Thus $N_{i+1}\le\sum_{s\in I_i}e_s$. Consequently $\sum_i\sqrt{N_i}\le\sqrt T+\sum_s\sqrt{e_s}$, and $\sum_i |I_i|/\sqrt{N_i}\le2\sqrt T$ by telescoping $2(\sqrt{N_i}-\sqrt{N_{i+1}})$ over nonempty lists. Cauchy–Schwarz gives
$$\sigma_T^2\le\left(\sum_i\sqrt{N_i}\right)\left(\sum_i|I_i|/\sqrt{N_i}\right)\le5T A_U.$$
This uses no upper restriction on $U$. At $B=0$ it gives $Y\le\sqrt5\,T/\sqrt{Q_U}$. For $B>0$, $Y\le\sqrt5\min(T/\sqrt{Q_U},T/\sqrt B)$, where the minimum lies between $L_U$ and $\sqrt2 L_U$. More precisely $(Q_U+B)Y^2\le6T^2$ for every budget.

### 3. Public play, observation by observation

If $a\le T$, start from scratch with the original $T,d,B$, even for a one-tick suffix. Open a fresh issuer at every remaining decision, even after fill. Deliver every report privately as required. For prediction and publication discard all labels below $a$, even in mixed batches, retaining every tick. For intermediate budgets let $K$ be the least power of two at least $2T/B$ and set $H=\lceil\max(4K,\sqrt{TK/D})\rceil$. For each suffix label $s$, $X_s$ is one exactly when its disjoint, fixed-address block of $\log_2 K$ fair bits is all zero. Inspect it on delivery. Publish the first $B$ marked suffix returns, ties by increasing label. From the decision **after** visible fill play expert $d$, even on exact fill. At full publication set $K=1,X_s=1,H=0$, publish all, and never fall back.

After a batch with $m$ eligible marks and earlier count $c$, append its first $\min(m,B-c)$. Thus the visible count is the minimum of $B$ and cumulative delivered eligible marks. Labels never repeat. Below capacity no mark on an earlier return was suppressed. At capacity no hidden value is needed. Routing, silence, order and bit addresses are functions of permitted metadata and exogenous bits alone.

Define the ordinary public play below capacity, and for analysis extend it to a process printing all marks without fallback. All sums in the next three steps refer to suffix labels and ticks. For $o=\mathbf1/d$ set $z(p)=(p+o)/2$, $z_t=z(p_t)$, $f(p)=\mathrm{KL}(z(p)\|o)$; play $p_t$, **not** $z_t$. Put
$$h_i^2=\sum_j\frac{(z_{i+1,j}-z_{i,j})^2}{z_{i+1,j}+z_{i,j}},\quad
v_{s,k}^2=T^{-2}+\sum_{s\le i\le\min(k,b_s)}h_i^2,\quad
V_k=\sum_{s=a}^T(v_{s,k}-1/T).$$
Unstarted labels contribute zero to the true sum; keep completed radii. Let
$$\begin{aligned}
\Psi_v(z,c)&=\sum_j\sqrt{(z_j-c_j)^2+v^2(z_j+c_j)^2},\\
A_t(p)&=\sum_{a\le s<t:\,b_s\ge t}\Psi_{v_{s,t-2}}(z(p),z_s),\\
G_t&=K\sum_{s:\,b_s<t}X_s\ell_s,\qquad \lambda_t=H+V_{t-2}/D,\\
F_t(p)&=A_t(p)-\langle G_t,p\rangle-\lambda_t f(p).
\end{aligned}$$
Use the deterministic rational procedure below to find $p_t$ with
$$\langle\nabla F_t(p_t),y-p_t\rangle\le1/T\qquad(y\in\Delta_d).\tag{1}$$
All coefficients are frozen through motion $t-2$. To replay, recover the first square crossing from public assignments and timed batches. Below fill, recompute plays from $a$ through $t$ in order. At $i$ use only records through $i-1$: $G_i$ comes from prints and centers are earlier suffix labels still pending. **After** solving for $p_i$, if $i>a$ add $h_{i-1}^2$ to the squared radii of labels pending at $i-1$, including that tick's issue and those just returned. This supplies the next frozen state. For example a return at the end of its issue tick enters the next released sum if marked and leaves the centers immediately; its motion first enters the penalty one decision later. This proves replay by induction without a private warm start or a mark not yet delivered. Equal public histories need not determine private plays.

### 4. Pathwise delay charge

In the unlimited process append $p_{T+1}=u$ only for analysis; let $\Delta_t=p_{t+1}-p_t$, $V=V_T$, $Z_t=\sum_{s:b_s=t}(1-KX_s)\ell_s$. For suffix excess against $u$,
$$\mathcal R_{\rm suf}(u)=-\sum_t\langle G_t,\Delta_t\rangle+\sum_s\langle\ell_s,p_s-p_{b_s+1}\rangle+\sum_t\langle Z_t,p_{t+1}-u\rangle.\tag{2}$$
Indeed label $s$ enters the first term with coefficient $KX_s$ against $p_{b_s+1}-u$; the last term restores coefficient one. The wait uses the actual loss, not its estimate. Since displacements sum to zero across coordinates and losses have range at most one, each wait is bounded above by $\|z_s-z_{b_s+1}\|_1$.

For a single coordinate write $\phi_v(y,c)=(y+c)g((y-c)/(y+c))$ with $g(w)=\sqrt{w^2+v^2}$. Subtracting the tangent at $x$ leaves $(y+c)[g(w_y)-g(w_x)-g'(w_x)(w_y-w_x)]$, $w_x=(x-c)/(x+c)$. Now $|g'|\le1$, $0\le g''\le1/v$, and $w_y-w_x=2c(y-x)/((x+c)(y+c))$. Thus the remainder is bounded by both $4|y-x|$ and $2(y-x)^2/[v(x+y)]$, using $(x+c)^2(y+c)\ge c^2(x+y)$. Sum over coordinates and use $\|z_{t+1}-z_t\|_1\le\sqrt2 h_t$. With $v=v_{s,t-2}$ the remainder on $s\le t\le b_s$ is at most
$$6\min(h_t,h_t^2/v)\le18(\sqrt{v^2+h_t^2}-v)\le18(v_{s,t}-v_{s,t-2}).$$
The middle inequality follows by rationalizing and splitting at $h_t=v$. Every radius increment is used at most twice. Telescope the distance potential from $s$ through $b_s$: the starting value is $2/T$, the terminal value dominates the required distance, and $0\le\partial_v\Psi_v\le\sum_j(z_j+c_j)=2$, so changing parameters costs at most twice total growth. At $t=s$ the gradient in the first lifted argument is constant across coordinates, hence pairs to zero. This explains its absence from $A_s$ even for an immediate return. Summing waits gives at most
$$2+38V+\sum_t\langle\nabla A_t(p_t),\Delta_t\rangle.$$

Write $k_t=\mathrm{KL}(z_{t+1}\|z_t)$. The affine lift gives $\langle\nabla f(p_t),\Delta_t\rangle=f(p_{t+1})-f(p_t)-k_t$. Also $k_t\ge h_t^2/2$ by Taylor's formula for $x\ln x$, whose second derivative on the segment between positive $x,y$ is at least $1/(x+y)$. Combine (1) at $y=p_{t+1}$ with (2). Stationarity errors sum to at most one. By summation by parts, monotonicity of the true $\lambda_t$ and $0\le f\le x$, the entropy endpoint costs at most $Hx+V$. Therefore
$$\mathcal R_{\rm suf}(u)\le3+39V+Hx-\frac1{2D}\sum_t V_{t-2}h_t^2+\sum_t[\langle Z_t,p_{t+1}-u\rangle-Hk_t].\tag{3}$$

At each cut $i$, $v_{s,T}-v_{s,i-1}$ is at most the Euclidean norm of movements $h_t$ on $[s,b_s]\cap[i,T]$, by the triangle inequality. Split these demands by the original unit columns with zero demand on prefix labels. Within each physical row the intervals are disjoint. Row Cauchy–Schwarz yields $V-V_{i-1}\le U(\sum_{t\ge i}h_t^2)^{1/2}$. Since $h_t^2\le2$, expanding by $\Delta V_i=V_i-V_{i-1}$ gives
$$\sum_t V_{t-2}h_t^2=\sum_i\Delta V_i\sum_{t\ge i+2}h_t^2\ge\sum_i\Delta V_i\left[(V-V_{i-1})^2/U^2-4\right]\ge V^3/(3U^2)-4V.$$
We deleted **two** diagonals and integrated the decreasing square by left rectangles. The $V$ terms in (3) are at most $41V-V^3/(6DU^2)\le656U\sqrt D$, splitting at $16U\sqrt D$. This step is pathwise. No future-selected weight enters a mean-zero identity.

### 5. Sampling, censoring and the join

For full publication there is no sampling term. Otherwise condition in the unlimited process on the fixed table and strictly earlier delivered marks. This fixes $p_t,u$ and the current batch but not in general $p_{t+1}$. The term $\langle Z_t,p_t-u\rangle$ has conditional mean zero. For the movement, nonnegativity of the divergence from $z_{t+1}$ to the normalized weights $z_{t,j}\exp(2Z_{t,j}/H)$ gives
$$\langle Z_t,\Delta_t\rangle-Hk_t\le H\ln\sum_j z_{t,j}\exp(2Z_{t,j}/H)-2\langle Z_t,z_t\rangle.$$
For each coordinate a summand $Y_s=(1-KX_s)\ell_{sj}$ is centered, bounded by $K$ in magnitude, and has second moment at most $K-1$. As $H\ge4K$, $e^v\le1+v+v^2$ for $|v|\le1/2$ gives $\mathbb E e^{2Y_s/H}\le\exp(4(K-1)/H^2)$. Multiply over independent arriving labels, not coordinates. Jensen's inequality for the log bounds the displayed conditional expectation by $4(K-1)/H$ per arriving suffix label. This includes the final movement to $u$ and empty batches.

Couple to the actual run only now. If the total number $N_X$ of marked suffix labels is less than $B$, the runs agree. Otherwise charge $T$ extra even for equality. For $\mu=\mathbb E N_X\le B/2$, $\operatorname{Var}N_X\le\mu$; applying Markov to $(N_X-\mu+1)^2$ gives
$$\Pr(N_X\ge B)\le(\mu+1)/(B-\mu+1)^2\le2/(B+2)\le1/\sqrt{2B}.$$
No conditional estimate was made given survival. For $D\le B$, using $K<4T/B$,
$$Hx+4T(K-1)/H\le4KD+5\sqrt{TKD}+D\le27T\sqrt{D/B}.$$
Thus at an intermediate switch sampling and cutoff cost at most $28\sqrt D\,r=28\sqrt D\,Y$. If $D>B$ at such a switch use $\mathcal R\le T<\sqrt D\,Y$ directly; this is not a change in play. With no suffix pay only for the lists, at full publication only for deterministic public play. Since $U\ge16$,
$$\mathbb E\mathcal R\le\min\{T,\sqrt D(657U+76Y)\}\le1200 R(U).$$
Monotonicity gives the cap guarantee. In particular $B=1$ cannot start a suffix since $M_{t-1}\le t-1$; at $U=\sqrt T$ all delays vanish by Step 2. At $C=T$ clipping matters even with all returns public. No minimizing chain allocation, prior or cap is needed by the learner.

### 6. Finite computation

Counts, next-square tests and $BM_j^2\le T^3$ use $O(\log T)$ bits per integer. Compute $D,K,H,h$ by integer comparisons and roots. Private products and their sum have $O(T\log T+\log d)$ bits since $h\le2\sqrt T+2$. No mixture is sampled. At most $T\log_2 K=O(T\log T)$ fair bits suffice for marks at intermediate budgets; the endpoints are deterministic.

Set $N=Td$, $R_0=N^4$. Throughout the simplex $|F_t|$ and the Hessian operator norm are at most $R_0$. Indeed $1/(2d)\le z_j\le1$, $1/T\le v\le2T$, $V\le2T^2$, $H\le16T$, $\lambda_t\le3T^2$, $\|G_t\|_\infty\le4T^2$, $\Psi_v\le2+2v$. The Hessians are diagonal: $\phi_v''(x,c)=4v^2c^2/\phi_v(x,c)^3\le4/(vx)$ gains a factor $1/4$ under the lift and $\partial_{jj}f=1/(4z_j)$.

Let $A$ be the least power of two at least $8R_0T$. Start each solve at uniform if $H>0$, otherwise the least-index vertex minimizing $G_t$. Compute a rational gradient $g$ with coordinate error at most $1/(16T)$ as specified next. Choose the first maximizing coordinate $j$. If $g_j-\langle g,p\rangle\le1/(2T)$, return $p$. Otherwise move fraction $1/A$ toward $e_j$. The directional error on any simplex displacement is at most $1/(8T)$, so exit certifies (1). An update increases the **true frozen** objective by at least $3/(8TA)-R_0/A^2\ge1/(4TA)$ since $\|e_j-p\|_2^2\le2$. Hence at most $J=1+8R_0TA$ evaluations suffice. Concavity is unnecessary.

Take $M=2^b$ least such that $M\ge N^{10}$. Save played rationals exactly; compute energies and squared radii exactly. For $V_{t-2}$ truncate each suffix radius, including untouched ones, down to a multiple of $1/M$ and subtract $1/T$ exactly. This approximation need not be nonnegative. For each pending coordinate truncate toward zero
$$\frac{(x-c)+v^2(x+c)}{2\sqrt{(x-c)^2+v^2(x+c)^2}},\qquad x=z_j(p),\quad c=z_{s,j},$$
using the exact $v^2$. Its square is rational: for a nonnegative root of $P/Q$ use $\lfloor\sqrt{\lfloor M^2P/Q\rfloor}\rfloor/M$ and restore sign. For the entropy derivative $(1+\ln(dx))/2$ use $m=d(b+d+2)$ terms of $2\sum_{i\ge0} y^{2i+1}/(2i+1)$ for the logarithm, $y=(dx-1)/(dx+1)$. Here $|y|\le1-1/d$ and the tail is at most $2d\exp(-2m/d)\le1/M$. With $|\ln(dx)|\le d$ the total coordinate error is at most $[T+T(d+2)+3T^2]/M\le1/(16T)$, including coefficient error. Comparisons are rational, not equality tests on radical sums.

Each iterate denominator divides $d A^J$ independently of the bit lengths on previous ticks. Each squared radius uses at most $Td$ rational motion terms with polynomial bit lengths; even a product denominator has bit length at most their summed lengths. The log powers have degree at most $2m$ and polynomially many additions. Integer roots by bisection and schoolbook arithmetic suffice. Only a vertex index and the stop decision pass from gradient evaluation to the next iterate, not its denominator. At most $T(T+1)/2$ solves are required across all chronological replays, not a recursive tree. Label sorting, record scans, private storage and transmission of allowed records add polynomial work. This is a bit bound, not a practical running-time assertion.

## Proof of the converse

Fix any legal policy, possibly knowing the real cap. Each input law below is drawn before the tape and is supported pointwise on feasible binary tables.

### 7. Delay, including many experts

For $C\ge2\sqrt T$ put $q=T/C$, $m=\lfloor\min(\log_2 d,q^2)\rfloor$, $w=\lfloor C/(2\sqrt m)\rfloor$. Then $m\ge1$, $2^m\le d$, $m\ge\min(x,q^2)/2$, $C/(2\sqrt m)\ge C^2/(2T)\ge2$, $w\ge C/(4\sqrt m)$ and $mw\le T/2$. After $T-mw$ immediate zero vectors, use $m$ consecutive batches of width $w$ each returning together at the end of its last tick. The prefix chain and the $w$ chains of equal positions across batches cost at most $\sqrt T+w\sqrt m\le C$.

Give the experts all $m$-bit strings, duplicating any for extra experts. Draw independent fair bits for the batches. Throughout batch $j$ charge disagreement of the expert's $j$th coordinate with bit $j$. One expert matches the entire draw. Flipping the bit leaves every history through that batch's last prediction unchanged, even with all returns public: no report from the batch has arrived, and other batches' bits are independent. Thus expected regret is $mw/2\ge C\sqrt m/8\ge\min(T,C\sqrt x)/12$. A single hidden bit (compare Li and Li, p. 3) would not provide the growing expert factor.

### 8. Scarce histories under terminal holds

For $C\le2\sqrt T$ set $h=\lfloor C-\sqrt T\rfloor$; above it set $h=\lfloor C/2\rfloor$ (the formulas agree at equality). Choose a uniform $h$-subset of labels and hold their reports to the end of $T$, returning all others immediately. The unheld chain and held singletons cost at most $\sqrt{T-h}+h\le C$, including when $T$ is selected. Hidden durations are motivated by Mellou, Molinaro and Zhou (arXiv:2408.13178v1, Appendix D, Lemma 9); here the number is fixed and the assignments are sequential.

Put $r_0=16T/\max(1,h)$ and $a_0=r_0+B$. In the low range $A_C<h+2\le3h$ for $h\ge1$ and $A_C<2$ for $h=0$, so $a_0\le48(Q_C+B)$. In the high range $h\ge C/2-1\ge4C/9$, so $a_0\le36(q+B)$.

Fix the exogenous tape. Let $U_t$ be the hold indicator and $S'_t$ the event that the selected issuer has at most $r_0$ earlier assignments. At $t\le n_0=\lfloor T/2\rfloor$, $S'_t$ is decided by earlier indicators **before** the current hold is known. Its conditional hold probability given those earlier indicators is $(h-\sum_{s<t}U_s)/(T-t+1)\le2h/T$. A hold on a long history retires its issuer through the last prediction. Such retirements use disjoint sets of more than $r_0$ previous assignments each, hence number at most $n_0/r_0$. For $h>0$,
$$\frac{2h}{T}\mathbb E\sum_{t\le n_0}\mathbf1_{S'_t}\ge\mathbb E\sum_{t\le n_0}U_t\mathbf1_{S'_t}\ge n_0h/T-n_0/r_0=15n_0h/(16T).$$
This gives at least $15n_0/32\ge T/5$ short selections in expectation. For $h=0$ all are short. No assumption that the policy reuses a free issuer is needed.

Independently of the holds draw a uniform favorite $I\in[d]$. Given $I$, draw all entries independently, Bernoulli losses of mean $1/2$ except for $1/2-\delta$ in column $I$, with $\delta=\min(1,\sqrt{x/a_0})/4$.

**Entire view at one selection.** Fix the hold set and tape, not the losses. These determine all assignments and the publication schedule, including omissions, indices, order, repeated labels and silence, by induction over timed metadata. In particular they fix the selected issuer and whether the decision is short, independently of $I$ and values. Let $E_t$ be its earlier labels union all labels published by this decision. All are strictly earlier; the issuer's own earlier reports are back. Couple any two value tables agreeing on $E_t$. Their public records through selection agree. Replay only this issuer from initialization: at every earlier local call, the public record is the corresponding prefix, its own available responses coincide, and its previous internal actions and random accesses coincide by induction. Between calls it can receive only the same private returns and public data. Other issuers' private actions have no edge to this history, not even via tape position. Thus the two current mixtures coincide. Repetition and overlap add no queries. The argument does not claim equality of private play from public history alone.

On a short selection $k=|E_t|\le a_0$. Apply the calculation of Li and Li (Appendix D.1 (19), D.2 final paragraph, gains $1-\ell$) directly at this integer $k$, not by rounding $a_0$. Relative to independent fair entries on the $k$ full vectors, favorite $i$ has likelihood $\Lambda_i=\prod_{s\in E_t}(1+2\delta(1-2\ell_{si}))$. Only column $i$ changes. Thus $\mathbb E_0\Lambda_i^2=(1+4\delta^2)^k\le e^{4a_0\delta^2}\le d^{1/4}$ and
$$\mathbb E p_{t,I}=d^{-1}\mathbb E_0\sum_i p_{t,i}\Lambda_i\le d^{-1}\sqrt{\sum_i\mathbb E_0\Lambda_i^2}\le d^{-3/8}<4/5.$$
This averages over favorite and values, not over a posterior fixed by its answers. Given the favorite and past, the current vector is fresh: conditional expected excess over that same favorite is $\delta(1-p_{t,I})$, nonnegative even on long and late decisions. Hindsight pays no more. Hence the law gives at least $T\delta/25$, at least $\min(T,L_C\sqrt x)/700$ in the low range and $\min(T,T\sqrt{x/(q+B)})/600$ in the high range.

### 9. Fixed tables and saturation

For each policy the expectation under each finite law averages that policy's fixed-table expectations. Some table in its support attains at least the average, without selecting it after seeing any coins. In the low range $1+2\sqrt2<4$ makes the hold bound sufficient. In the high range let $W$ be the worst fixed-table expectation. By the two laws, $\min(T,C\sqrt x)\le12W$ and $\min(T,L_C\sqrt x)\le600W$ since $Q_C\ge q$. The sum of these truncated numerators dominates $R(C)$ even when only their sum saturates. Thus $R(C)\le612W$ there. We take the larger obstruction, not a sum of regrets on different tables. This proves the theorem.

## Appendix: why the switch matters

**A short burst separates the switches.** For two experts and $0<B<T$, keep the private rule, fresh suffix, tape, solver and visible cutoff in the upper proof, but switch instead at the first $t$ with $B(t-\sum_{i<t}|J_i|)>T$ (current issue included); never switch if absent. Call this the peak-width policy. For even $k\ge4$, take $T=k^4$, $B=2k^3$ and $b_s=\max(k,s)$. Each of $k$ chains gets one burst label and $1/k$ of every later label. Thus the physical cost is at most $C_k=\sqrt{T-k+k^2}<\sqrt T+1/2$. The all-cap theorem gives minimax order $k^2$ on the class of cost at most $C_k$ and attains it with the square counter. On these dates its final private count is $\lfloor\sqrt{T-k+1}\rfloor+k-1<T/\sqrt B$. In contrast, some fixed binary loss table gives the peak-width policy expected regret at least $3(T-k)/(32\sqrt B)$.

**Proof.** Give both experts zero loss through $k$. The peak rule switches at decision $k/2+1$, since it includes the current issue and uses strict inequality. At the end of $k$ only marked labels from the switch onward can consume slots. Every subsequent decision still uses a fresh issuer. Fix its tape and a decision $j>k$. If already visibly full it plays expert two, even after exact fill. Otherwise replay from the crossing, reading each printed post-burst pair before $j$ once. Indeed, past timed labels fix the centers and printed values fix the released sum. Earlier replayed plays fix all radii through motion $i-2$ at solve $i$; the same rational comparisons give the same play, after which motion $i-1$ updates the labels pending at $i-1$, including those just returned. This induction uses no private value. Thus at most $B$ earlier post-burst bits suffice, including all indirect dependencies.

Use the bounded-query test of Li and Li (Appendix D.1), with the following constants. Given a fair sign $h$, take independent post-burst signs $Y_s$ of mean $h\delta$, $\delta=1/(2\sqrt B)$, and losses $((1+Y_s)/2,(1-Y_s)/2)$. For an independent uniform post-burst decision, the likelihoods relative to fair answers on the $q$ distinct queries are $L_\pm=\prod_r(1\pm\delta Y_{s_r})$. Their product is $(1-\delta^2)^q\ge3/4$. Since $E_0\max(L_+,L_-)\le2$, Cauchy–Schwarz gives $E_0\min(L_+,L_-)\ge3/8$. The two wrong-expert masses for a common transcript sum to one, so their sign-averaged expectation is at least $3/16$. The current sign is fresh conditional on $h$ and the past. The expected excess over the expert favored by $h$ is therefore at least $3\delta/16$ per post-burst decision on average. Hindsight can only improve on that expert. Averaging over the table law gives a fixed table with the claimed regret over the learner's tape. This is a failure of the specified peak policy, not a lower bound for all policies using a switch. $\square$

## Appendix: silence can convey a prediction

To isolate the publisher's information, impose the same FIFO rule in two games. Keep the original table, physical cost, private returns and public record. Routing uses only parameters, time, past assignments, arrival labels through the previous end and input-independent randomness, not publication decisions. A fresh issuer is always allowed. After each end batch, even an empty one, the publisher may remain silent or, if stock and budget permit, print once the oldest unprinted return, ordered by delivery time and then label. All current arrivals enter the queue before this choice. There are at most $B$ prints on each tape, no repetitions and no other messages. The blind decision uses only the original metadata and randomness; the chosen record is copied without inspecting its contents. The informed decision additionally sees all pairs delivered through this end. Neither sees predictions or issuer state. Issuers see the timed batches and actual publications only through the preceding end, together with their own returns and the usual assignment and randomness information. Write $V_{\rm FIFO}^{0}$ for the blind value and $V_{\rm FIFO}$ for the informed value.

**Proposition (efficient informed FIFO).** Let $T\ge256$ be an integer, $d=2$, $C=2\sqrt T$, $B=\lfloor T^{3/5}\rfloor$ and $L=\lceil\sqrt T\rceil$. Write $V_{\rm FIFO}$ for the minimax expected regret in this variant against the better fixed expert on all labels on the same class $U\le C$. Then
$$
\frac{\lfloor\sqrt T\rfloor}{2}\le V_{\rm FIFO}\le 2+8L+2eT\,2^{-(B+1)/L}=O(\sqrt T).
$$
One polynomial-bit-time policy per horizon gives the upper bound on every fixed joint table, with the print cap on every tape. Every blind FIFO policy is legal in the main theorem's blind class: its queue of labels and all its print choices can be replayed from metadata and randomness alone. Thus $V_{\rm FIFO}^{0}\ge V_2(T,C,B)=\Theta(T^{7/10})$, since $Q_C=T/(1+\sqrt T)$. Consequently $V_{\rm FIFO}=o(V_{\rm FIFO}^{0})$. Only the blind lower bound transfers to FIFO by restriction; the main policy can skip older returns and print several marks at one end.

**Corollary (blind FIFO).** At exactly the parameters above,
$$
 T^{3/4}/384\le V_{\rm FIFO}^{0}\le T^{3/4}.
$$
Thus blind FIFO, arbitrary blind sharing and informed FIFO have respective orders $T^{3/4},T^{7/10},T^{1/2}$. This is not a lower bound for informed timing or for arbitrary service order.

**Proof.** Prepend $B$ immediate zero pairs to $n=T-B$ calls. Every print is now a zero: reaching the suffix requires more than $B$ prints. Silence is independent of suffix values given dates and tape. In particular each issuer can replay the prefix and the entire public transcript without seeing another issuer's values. If an arbitrary zero-print suffix instance costs $U'\le2\sqrt n$, append the same prefix columns to each chain, putting the row's original norm divided by $U'$ in each such column. The new cost is $\sqrt{(U')^2+B}\le2\sqrt T$. Relabel issuers on first suffix use, reconstructing their virtual prefix state from zeros. Private reuse and regret agree on every tape. This embeds the zero-print game, including adaptive private predictions. Conversely a silent policy is still legal.

For the explicit constants, hide $h=\lfloor\sqrt n\rfloor$ uniform suffix labels until the final end and use immediate dates elsewhere. A long list with more than $2n/h$ previous suffix assignments retires if hit by a hold. Disjointness and the conditional hold probabilities imply at least $n/12$ short assignments in expectation. A fair hidden bias with sign magnitude $1/(2\sqrt{2n/h})$ leaves variation distance at most one half on each short history. Comparing with the favored expert gives the stated lower bound. In the other direction route to free lists, each playing projected gradient descent from the half mixture with step $1/\lceil T^{1/4}\rceil$. At most $2\sqrt T$ lists coexist by the physical chain constraints. The [full proof and replay](../../proofs/blind-fifo.md) give the constants and the fixed-table extraction.

[Derivation and AI credit](../../experiments/anonymous-paid-separation-reconstruction.md#review-colt).

**Proposition (selectable blind service).** Keep the same two-expert table, $C=2\sqrt T$ and $B=\lfloor T^{3/5}\rfloor$. Allow one previously unprinted return of the publisher's choice per end, even when no new reports arrive. Neither routing nor selection sees the values. Minimax expected regret is $\Theta(T^{7/10})$, matching unrestricted publication. Thus the FIFO loss here comes from having to serve the head of the entire stream.

**Proof.** Reserve capacity when the blind batched rule selects a label. Enqueue only these labels and print one whenever possible. Its routing and admissions depend on metadata and the tape, so keep them unchanged. Before the switch retain the private algorithm. Afterwards, if behind, play the half mixture; otherwise replay the *virtual* public solves chronologically, restoring prints to their original batches. Use only the public prefix available to each virtual solve, never actual past suffix actions. Fresh suffix issuers and an oblivious table make the recovered prediction exact. Each prediction made while behind is bracketed by two consecutive prints: the previous end left positive stock, and the current end can serve it. Charge to the second print injectively, losing at most $B-1=o(T^{7/10})$ in total. The main lower bound transfers by inclusion. The [direct proof](../../proofs/selected-service.md) also establishes the constants $1/(96\sqrt 5)$ and $23/2$ by a private-view test and a clipped scalar policy. The additive charge need not be sharp when the budget is large.

[Review and AI credit](../../experiments/paid-endpoint-redundancy-audit.md#review-colt).

**Proof of the upper bound.** Write $g_s=\ell_{s1}-\ell_{s2}$. The publisher computes a deterministic target probability of expert one. It neither observes nor needs the actions used to realize that target.

**1. The batch clock.** Write $0=a_0<a_1<\cdots<a_m=T$ for the nonempty ends, $r_s=\min\{j:a_j\ge s\}$ and $a_{k_s}=b_s$. Hold score $x_j$ on issues $a_{j-1}<s\le a_j$, starting at $x_1=1/2$. Set $h_j=x_{j+1}-x_j$, $H=32L$. Before batch $j$ put
$$
 G_j=\sum_{k_s<j}g_s,\quad P_j=\{s:r_s<j\le k_s\},\quad
 v_{s,i}^2=T^{-2}+\sum_{r_s\le l\le\min(i,k_s)}h_l^2.
$$
For $r_s\le j\le k_s$ let
$$
 d_{s,j}=\frac{x_j-x_{r_s}}{\sqrt{(x_j-x_{r_s})^2+v_{s,j-1}^2}},\qquad
 F_j=\sum_{s\in P_j}d_{s,j}-G_j-H(x_j-1/2).
$$
We require, including at the score just after the last batch,
$$
 F_j(y-x_j)\le 1/T\qquad(0\le y\le1). \tag{F1}
$$
The initial field is zero. In the sum for $F_j$ we may add the current interval's issues: their coefficients are zero. Thus the labels in play at step $j$ are exactly $r_s\le j\le k_s$, including immediate reports.

**2. Computing the next score.** At end $a_j$ incorporate the entire batch into $G_{j+1}$ and remove its labels from the pending list, having entered each issue with its current score as centre. The survivors $P_{j+1}$ are exactly the labels issued through $a_j$ not yet returned. To evaluate $F_{j+1}$ at a trial $p$, each survivor contributes
$$
 \frac{p-x_{r_s}}{\sqrt{(p-x_{r_s})^2+v_{s,j-1}^2+(p-x_j)^2}}. \tag{F2}
$$
For a new centre the old squared radius is $T^{-2}$. After choosing $x_{j+1}$, add $h_j^2$ to each survivor's squared radius. Completed radii are needed only in the proof. No future index is required, and no empty end changes the score.

Take $D$ the least power of two at least $16T^3$. Use the grid $p=i/D$, truncating each contribution in (F2) toward zero to a multiple of $1/D$; keep the linear terms exact. Return zero if the computed field there is nonpositive, else one if its field is nonnegative. Otherwise bisect the grid bracket with positive left and negative right field, returning an exact computed zero if encountered and the left point when adjacent. No monotonicity is needed. In fact for nonzero vectors $a,b$,
$$
 \|a/\|a\|-b/\|b\|\|\le 2\|a-b\|/\|a\|
$$
by adding and subtracting $b/\|a\|$. Apply this to $(p-x_{r_s},v_{s,j-1},p-x_j)$: each term is $3T$-Lipschitz. The true field error is at most $T/D$ at a grid point. Hence the endpoint test or the adjacent signs give (F1), since $(T+H+3T^2)/D\le1/T$.

Explicitly let $c,o$ be centre and old score grid indices and $E=D^2(v_{s,j-1}^2-T^{-2})$. The absolute integer contribution in units $1/D$ is the integer square root of
$$
 \left\lfloor\frac{D^2 T^2(i-c)^2}{D^2+T^2((i-c)^2+E+(i-o)^2)}\right\rfloor.
$$
Restore the sign of $i-c$. Since $E\le TD^2$, all operands and sums use $O(\log T)$ bits. Compute $L,B,D$ by integer comparisons (for $B$ compare fifth powers with $T^3$). There are at most $T$ solves with $O(\log T)$ field evaluations and at most $T$ terms each. Schoolbook arithmetic and bisection for integer roots suffice, for example $O(T^2\log^4 T)$ bit operations with sequential list scans, including ordering deliveries, queue handling and public count replay. No history tree or real-number oracle is involved.

**3. Paying for motion.** For any such path write $Q^2=\sum_j h_j^2$ and $V=\sum_s(v_{s,k_s}-1/T)$. Then
$$
 \sum_s|h_{k_s}|\le\sum_s\Big(\sum_{j=r_s}^{k_s}h_j^2\Big)^{1/2}\le UQ,\qquad V\le UQ. \tag{F3}
$$
Indeed the contributing batch times lie in $[s,b_s]$, disjoint within a physical chain. Split by the unit columns and use row Cauchy–Schwarz. The radius increase is bounded by the same interval norm.

For one active label set $z=x_j-x_{r_s}$, $v=v_{s,j-1}$, $h=h_j$, $v'=\sqrt{v^2+h^2}$. Put $b=(z,v,0)$, $a=(z+h,v,h)$ and let $d,d'$ be the first coordinates of their respective unit vectors. Then
$$
 |(d'-d)h|\le 3h^2/v'\le6(v'-v),\qquad
 \|a\|-\|b\|\le dh+8(v'-v). \tag{F4}
$$
The first bound follows by normalization as above and $h^2=(v'-v)(v'+v)$. For the second, project $a-b$ onto the unit vector of $a$ to bound the norm increase above by $d'h+h^2/\|a\|$. These estimates include a label's first motion, even if also its last.

**4. Why the score moves little.** Use the actual scores through $x_{m+1}$. Test (F1) at each adjacent score in both directions. Thus $(F_j-F_{j+1})h_j\le2/T$, or
$$
 Hh_j^2\le 2/T+\sum_{s\in P_{j+1}}(d_{s,j+1}-d_{s,j})h_j
       -\sum_{k_s=j}(d_{s,j}+g_s)h_j.
$$
Here a newly pending label has $d_{s,j}=0$. Continuing labels cost at most $6V$ in total by (F4); endings cost at most $2\sum_s|h_{k_s}|$. Hence $HQ^2\le2+8UQ$, so $Q<1$ since $H=32L$ and $U\le2L$. In particular $\sum_j|h_j|\le\sqrt T$. This conclusion uses no lower bound on regret.

**5. Regret of the target.** In this paragraph only replace $x_{m+1}$ by the comparator $u\in\{0,1\}$ and recompute the last motion and its charges. The fields through $m$ are unchanged; we do not use Step 4 for this path. For each $s$, telescoping the second inequality in (F4) from $r_s$ through $k_s$ bounds $|x_{r_s}-x_{k_s+1}|$ by $1/T+\sum_{j=r_s}^{k_s}d_{s,j}h_j+8(v_{s,k_s}-1/T)$. The released sum starts strictly after the delivery batch. Therefore
$$
\begin{aligned}
 \sum_s g_s(x_{r_s}-u)
 &= -\sum_j G_j h_j+\sum_s g_s(x_{r_s}-x_{k_s+1})\\
 &\le 1+8V+\sum_j (F_j+H(x_j-1/2))h_j\\
 &\le 2+8UQ+H/8-HQ^2/2\le 2+8L.
\end{aligned}
$$
We used (F1) at the next point, the difference of squares about $1/2$, and maximization of the quadratic in $Q$.

**6. Realizing the target.** Open a fresh issuer every tick and deliver privately as usual. Until a nonempty batch has occurred play the half mixture. Thereafter play expert one for odd public print count and expert two for even, using only the record through the previous end. Partition nonempty batches online into frames of $L$, the last possibly short. Reserve one independent uniform word in $\{0,\ldots,D-1\}$ at a fixed address per frame, at most $L\log_2D$ fair bits on every tape. After batch $j$ the desired bit is one iff its frame word is less than $Dx_{j+1}$. Append every arrival in label order to the FIFO queue. Print and remove its head iff the bit disagrees with parity and the count is below $B$. Otherwise stay silent. At a print, the bit is conveyed by the change in parity, not the identity of the head. On empty ticks neither refresh nor print. From stock $S$ and count $n$ a print indicator $p$ gives $(S+|J_t|-p,n+p)$, initially $(0,0)$. A nonempty batch always supplies a possible toggle, even from zero stock. At exhaustion parity freezes; arrivals still join the queue. Count a final print at $T$. No payload, action, private return or tape position is decoded.

Couple to the uncapped process on the same words. Its parity after every nonempty end is the desired bit, also throughout the following stall. For the fixed table, scores and frames are deterministic, so the marginal weight at each issue is exactly its target, without conditioning on survival. Step 5 bounds ideal expected regret. Let $N$ count ideal prints. Charge each frame start one print; the internal flip counts $Y_f\in[0,L]$ are independent across frames. A shared word gives disagreement probability equal to the absolute score difference, so $N\le L+\sum_fY_f$ and $\sum_f\mathbb EY_f\le\sqrt T$ by Step 4. Since $2^x\le1+x$ on $[0,1]$,
$$
 \mathbb E2^{N/L}\le 2\prod_f(1+\mathbb EY_f/L)\le2e.
$$
On $N\le B$ the two runs coincide, including exact fill. Otherwise all later changes together cost at most $T$ against the same expert. Markov's inequality at $B+1$ gives the claimed bound. Since $(B+1)/L\ge(16/17)T^{1/10}$, the cutoff term is $O(\sqrt T)$ by $e^x\ge x^5/5!$.

**Lower bound.** Put $h=\lfloor\sqrt T\rfloor$. Give immediate zero pairs on the first $T-h$ labels and on the last $h$ repeat either $(1,0)$ or $(0,1)$, returning all of them at end $T$. A prefix chain and $h$ singleton rows cost at most $\sqrt{T-h}+h\le C$. On common tapes the two histories agree through the last prediction, even if old stock is spent during the blackout. Hindsight pays zero and the two suffix regrets sum to $h$. For every policy one of these fixed tables therefore costs at least $h/2$ in expectation. $\square$

The [earlier two-thirds bound](../../proofs/fifo-timing.md) and the [existential derivation](https://github.com/slee7286/AI-research/blob/994e5daba79a94c6ecb91d6763917f24b8f3b5fc/research/paper/colt/all-cap.md#L164-L219) used this same informed publication convention. Here a deterministic online score replaces the posterior and only its threshold crossing is communicated. We use the order program of Gatmiry and Schneider for analysis, not their offline allocation. Unlike gradient coding, the bit describes a prediction. [Review and AI credit](../../experiments/square-oracle-multiplier-audit.md#review-colt). See the [matched replay and counterfactual checks](../../proofs/fifo-transcripts.md) for the information comparison. [Review and AI credit](../../experiments/paid-feedback-quantifier-bridge.md#review-colt).

### Selectable service with full allowance

**Proposition.** Keep the blind selectable protocol above, now with $B=T$, two experts, $T\ge256$ and physical $U\le2\sqrt T$. Write $V_{\rm sel}$ for its minimax expected regret and $V_{\rm full}$ for the value with simultaneous publication allowed. Then
$$
\frac{\lfloor\sqrt T\rfloor}{2}\le V_{\rm full}\le V_{\rm sel}\le 4+56\lceil\sqrt T\rceil.
$$
One policy per horizon suffices on every fixed joint table of binary pairs and dates; it uses at most $\lfloor T/2\rfloor$ prints on every tape. The conclusion compares worst-case orders, not losses on each graph.

**Proof.** Pair consecutive *returns*, not consecutive issues. The second return in a pair makes one publication job ready. This creates service slack without requiring an issuer to predict a future delay. We first bound the motion lost to waiting for the partner and then to waiting for the print. We use the physical order program of Gatmiry and Schneider (2407.00571v1, §3.2, (3)), not advance knowledge of its solution. The prediction argument specializes the scalar field and motion estimate in the informed FIFO proof above, but here **only the acting issuer** computes the field, from public data.

**1. Publication and effective observations.** Use a fresh issuer at every play, leaving every private delivery intact. After prediction and the private deliveries at end $t$, append the public arrival labels in increasing order to the stream. Group consecutive labels of the stream in pairs, carrying at most one unmatched label across ends. Enqueue each newly completed pair in stream order. After these admissions, even at an empty arrival end or at $T$, serve the oldest waiting pair if any. Print exactly one member, selected by an independent fair bit at the fixed address of that pair's ordinal; discard the other from service. Otherwise remain silent. This uses opaque records, not values, predictions, issuer states or a variable tape position. It never serves a label twice. If $T$ is odd the final singleton is label $T$ itself and is not printed.

For a pair $j$ let $c_j$ be its completion end. Give both members the same effective date $d_s$: the service end if served, $T$ otherwise. Give a singleton date $T$. These dates are only notation for analysis. Before play $t\le T$, the already served pairs are exactly those with $d_s<t$; the public timed labels and previous prints identify these pairs and both their members. All other previously issued labels are treated as pending, including any unmatched return. No future pair, terminal stock size or date is needed.

Put $g_s=\ell_{s1}-\ell_{s2}$. For the proof assign bits also to unserved pairs. Set $y_s=g_s$ for the chosen member of each pair, $y_s=0$ for its partner, and $y_T=g_T/2$ for an odd singleton. Thus $|y_s|\le1$. Whenever $d_s<t$, the chosen difference and the other member's **assigned zero** are known; this does not assert that the other true difference vanishes. No play needs $y_s$ with $d_s=T$. There is no terminal flush.

Fix the whole table and one hindsight-best mass $u\in\{0,1\}$ on expert one. Let $x_s$ be the played mass, computed below using only preceding public observations and ignoring unused bits. Pair membership and service times are then fixed by dates. The bit of the pair containing $s$ has not been used by decision $s$, since its completion is no earlier than $b_s\ge s$. Holding all other bits fixed leaves $x_s$ unchanged. Hence
$$
\mathbb E\mathcal R=\mathbb E\sum_s g_s(x_s-u)=2\mathbb E\sum_s y_s(x_s-u). \tag{S1}
$$
No independence of the two marks within a pair, or of losses and dates, is required. It would not suffice to center the estimate at a prediction made after service.

**2. The price of repeated bursts.** For any real sequence $h_1,\ldots,h_T$ denote its Euclidean norm on an index set $I$ by $q(I)$ and its full norm by $Q$. We claim
$$
\sum_s q([s,d_s])\le (3U+\sqrt{\lfloor T/2\rfloor})Q\le 7\sqrt T\,Q. \tag{S2}
$$
All intervals here are on integer ticks. Split a paired member's interval at $b_s$ and $c_j$ into $[s,b_s]$, $(b_s,c_j]$, $(c_j,d_s]$ and add the three norms as an upper bound. The singleton has only the physical part. For the first parts, take an optimal physical allocation $\lambda$. Summing $\lambda_{Ps}q([s,b_s])$ over labels on row $P$ costs at most $\|\lambda_P\|_2 Q$ by disjointness and Cauchy–Schwarz. This uses all physical columns, including unprinted ones. For the second parts only the first member can wait, and these half-open waits are disjoint across pairs even at ties. Their total is at most $\sqrt{\lfloor T/2\rfloor}Q$.

Partition the actual print ends into maximal runs $R=[a,e]$ of consecutive prints. Let $m_R=e-a+1$ and let $n_R$ count pairs **completed** during this run, not just those served. No stock enters from a preceding silent end, though one unmatched label may do so. Thus $n_R\ge m_R$. Every completion belongs to a run, and each service tail $(c_j,d_s]$ lies in its completion run: the policy cannot be silent with a waiting pair. This includes pairs still waiting at $T$.

Let $W_R=\{s:s\le a,\ b_s\in R\}$. At least $2n_R-1$ labels arrive in $R$, since at most one of the paired arrivals can precede $a$. At most $m_R-1$ of these labels can have been issued **after** $a$. Therefore
$$
|W_R|\ge 2n_R-m_R\ge n_R. \tag{S3}
$$
Each physical interval in $W_R$ contains $a$; the sets are disjoint across runs by return date. For each row $P$ the vector $(\sum_{s\in W_R}\lambda_{Ps})_R$ has norm at most $\|\lambda_P\|_2$, since at most one of the columns in each set can occur on that row. Summing vectors and using the unit columns gives $\|(n_R)_R\|_2\le\|(|W_R|)_R\|_2\le U$. Thus the service tails cost at most
$$
2\sum_R n_R q(R)\le 2UQ,
$$
which proves (S2). The squared sizes of entire runs are paid by distinct physical columns, not by a separate unit of regret at every backlogged prediction.

**3. Public scalar prediction.** Set $L=\lceil\sqrt T\rceil$, $H=112L$, and $G_t=\sum_{d_s<t} y_s$. Write $h_i=x_{i+1}-x_i$ and, for $s\le t\le d_s$, define
$$
v_{s,t-1}^2=T^{-2}+\sum_{i=s}^{t-1}h_i^2,\qquad
D_{s,t}=\frac{x_t-x_s}{\sqrt{(x_t-x_s)^2+v_{s,t-1}^2}}.
$$
Play $x_t\in[0,1]$ satisfying
$$
F_t(z-x_t)\le 1/T\quad(0\le z\le 1),\qquad
F_t=\sum_{s<t\le d_s}D_{s,t}-G_t-H(x_t-1/2). \tag{S4}
$$
The current label would contribute zero. To try $p$ at $t$, replace $x_t$ by $p$ throughout, including in the last squared movement $(p-x_{t-1})^2$ for each older pending label. At $t=1$ the sum is empty. Previous masses are recovered by chronological replay of this deterministic rule using only the public prefixes available at the respective decisions. No other issuer's action is read. Inductively these computed masses equal the actual masses, since every issuer is fresh and uses exactly this procedure.

For completeness take a dyadic denominator $D$, the smallest power of two at least $16T^3$. Truncate each normalized summand toward zero to a multiple of $1/D$, leaving the linear terms exact. Choose zero if its computed field is nonpositive, else one if its computed field is nonnegative there. Otherwise bisect to adjacent grid points with positive left and nonpositive right field and return the left. No monotonicity is needed. Normalizing nonzero vectors $a,b$ changes them by distance at most $2\|a-b\|/\|a\|$ between their unit vectors, by adding and subtracting $b/\|a\|$. Apply this to $(p-x_s,\sqrt{T^{-2}+\sum_{i=s}^{t-2}h_i^2},p-x_{t-1})$ to get Lipschitz constant $3T$ per summand. Thus the field error is at most $T/D$ at the grid points, and the endpoint test or bracket gives (S4) since $(T+3T^2+H)/D\le1/T$. Squared radii have common denominator $T^2 D^2$ on the grid; integer comparisons of squares suffice for truncation. Replay takes polynomial bit time and needs no extra random bits.

**4. Regret.** Append $x_{T+1}=u$ only for analysis, so $Q^2=\sum_{t=1}^T h_t^2$ includes the comparator edge. For one active interval put $w=x_t-x_s$, $v=v_{s,t-1}$, $h=h_t$, $v'=\sqrt{v^2+h^2}$. For $b=(w,v,0)$, $a=(w+h,v,h)$ let $D_{s,t}$ and $D'$ be their respective first normalized coordinates (old and new). Project $a-b$ on $a/\|a\|$ and use the normalization bound to get
$$
\|a\|-\|b\|\le D'h+h^2/\|a\|\le D_{s,t}h+4h^2/v'\le D_{s,t}h+8(v'-v).
$$
Indeed $\|a-b\|=\sqrt2|h|$, $\|a\|\ge v'$ and $h^2=(v'-v)(v'+v)$. Telescoping from $s$ through $d_s$ gives
$$
|x_s-x_{d_s+1}|\le 1/T+\sum_{t=s}^{d_s}D_{s,t}h_t+8q([s,d_s]).
$$
This includes immediate labels and all terminal stock. The released part starts strictly after service, so
$$
\begin{aligned}
\sum_s y_s(x_s-u)
&=-\sum_t G_t h_t+\sum_s y_s(x_s-x_{d_s+1})\\
&\le 1+56\sqrt T\,Q+\sum_t(F_t+H(x_t-1/2))h_t\\
&\le 2+56 L Q+H/8-HQ^2/2\\
&\le 2+28L .
\end{aligned}
$$
The second line uses (S2); the next uses (S4) with $z=x_{t+1}$ and $2(x_t-1/2)h_t=(x_{t+1}-1/2)^2-(x_t-1/2)^2-h_t^2$. The last line completes the square. Now (S1) proves the upper bound without conditioning on the queue or on a future sampled value.

**5. Comparison.** Simultaneous publication can simulate unit service, or reveal every return and let issuers ignore the extra values. For the other direction, specialize the delay lower bound to a zero immediate prefix followed by $w=\lfloor\sqrt T\rfloor$ labels all due at end $T$. A prefix chain and $w$ singleton rows cost at most $\sqrt{T-w}+w\le2\sqrt T$ (zero-pad and merge if necessary). Use a fair bit to choose between repeating $(1,0)$ and repeating $(0,1)$ in the last block. No public or private history through its last prediction can see the bit; even play $T$ precedes those deliveries. Hindsight pays zero. Averaging gives expected regret $w/2$ and hence one fixed table for each policy before its tape is drawn. This lower bound holds even with full publication. $\square$

[Review and AI credit](../../experiments/anonymous-paid-destination-crosswalk.md#review-colt).

### Selectable service at every allowance

**Proposition.** For two experts, integer $T\ge256$, physical $U\le2\sqrt T$ and every integer $0\le B\le T$, let $V_{\rm sel}(T,B)$ denote the blind selectable value: after the private deliveries at each end, even an empty end, print at most one previously unprinted returned label, at most $B$ in total on every tape. With the same table class, information restrictions and one fixed comparator as above,
$$
 V_2(T,2\sqrt T,B)\ \asymp\ V_{\rm sel}(T,B)\ \asymp\ \sqrt T+\frac{T}{\sqrt{\sqrt T+B}}.
$$
One policy for each $(T,B)$ suffices. The obstruction under blind FIFO at the smaller allowance is not a consequence of the unit transmission rate.

**Proof.** The unrestricted lower bound of the main theorem applies by inclusion, with $Q_C=T/(1+\sqrt T)\asymp\sqrt T$. For $B<\sqrt T$ use the silent private lists of the blind FIFO proof: at most $2\sqrt T$ lists, each starting at $1/2$ with projected step $1/\lceil T^{1/4}\rceil$, cost at most $T^{3/4}$ in total. Indeed a last creation sees a physical clique meeting all earlier busy intervals; projection telescopes against the same comparator on each list. For $J=\lceil T^{1/4}\rceil$ the bound is $2\sqrt T J/8+T/(2J)\le T^{3/4}$. Assume $B\ge\sqrt T$ below. Write $g_i=\ell_{i1}-\ell_{i2}$ and fix a hindsight-best mass $u$ on expert one before any random choices.

**1. Reserve jobs, not individual marks.** Let $K$ be the least power of two at least $\max(2,T/B)$. Use a fresh issuer each tick and keep every private delivery. Append the return labels in end order, breaking ties by increasing label. Every complete successive block of $K$ labels admits one job, at the end $c_j$ of its last arrival. After admissions serve the oldest waiting job if any, including on empty ends and at $T$. Copy just one uniform member, using independent $\log_2 K$-bit words addressed by block ordinal and used only at service. The other members never print. There are exactly $\lfloor T/K\rfloor\le B$ admissions; even exact fill needs no cutoff. The last incomplete block, if present, has no job. No flush is assumed.

Give all members effective date $d_i$ equal to their service end, or $T$ for an unserved or incomplete block. Set the incomplete block's completion date to $T$ for analysis. For a job served at $t$ let $A_t$ be $K$ times the printed difference; otherwise set $A_t=0$. Set $G_t=\sum_{a<t} A_a$. At play $t$ all previously issued labels except members of already served blocks are treated as pending. Both this set and $G_t$ are public: group the earlier timed arrivals, remove a full block for each print in order, and use only the printed value. In particular a physically returned but unmatched label remains a center. No future completion, unprinted loss, selection word or private play is needed.

**2. Charge the effective intervals.** For any movements $h_t$ let $q(I)$ be their Euclidean norm on $I$ and $Q=q([1,T])$. We claim
$$
 \sum_i q([i,d_i])\le (3U+\sqrt{T(K-1)})Q. \tag{S5}
$$
Split at $b_i$ and at the block completion $c_j$. The physical pieces cost $UQ$ by Cauchy–Schwarz on each disjoint row of the original unit-column allocation. At tick $a$ the waits $(b_i,c_j]$ containing $a$ belong to returns in the unfinished block just before end $a$, at most $K-1$ labels. Summing squared norms counts each movement at most $K-1$ times; Cauchy–Schwarz over labels gives the square-root term.

For service tails $(c_j,d_i]$, partition print ends into maximal consecutive runs $R=[a,e]$. No job carries in, but up to $K-1$ unmatched labels can. If $m=e-a+1$ and $n$ jobs complete in the run, then $n\ge m$. Each completion belongs to a run and its tail lies in that run, even if stranded at $T$, since service cannot be silent with a waiting job. If $n=1$, the tail is empty. Otherwise at least $Kn-(K-1)$ labels arrive in $R$, and at most $m-1$ were issued after $a$. Thus for $W_R=\{i:i\le a,\ b_i\in R\}$,
$$
 |W_R|\ge Kn-(K-1)-(m-1)\ge Kn/2,
$$
since the last slack is at least $(K-2)(n-2)/2$. The sets are disjoint by return end and each is a clique of physical intervals through $a$. For each row $P$, the vector $(\sum_{i\in W_R}\lambda_{Pi})_R$ has norm at most $\|\lambda_P\|_2$: at most one such column per run can occur in the row. Summing these vectors shows $\|(|W_R|)_R\|_2\le U$. All tails therefore cost at most $2\sum_R |W_R|q(R)\le2UQ$. This proves (S5). In particular the argument does not require $K$ physical arrivals crossing the start of a one-print run.

**3. Public play and true waiting costs.** Set $L=\lceil\sqrt{TK}\rceil$, $H=60L$. Use (S4) with these dates, this $G_t$ and $H$: for the mass $x_t$ on expert one, put $h_t=x_{t+1}-x_t$ and
$$
 D_{i,t}=\frac{x_t-x_i}{\sqrt{(x_t-x_i)^2+T^{-2}+\sum_{a=i}^{t-1}h_a^2}},\qquad
 F_t=\sum_{i<t\le d_i}D_{i,t}-G_t-H(x_t-1/2).
$$
Require $F_t(z-x_t)\le1/T$ for every $z\in[0,1]$. As in (S4), test a candidate also inside the last squared movement. Replay the deterministic grid solves from the start, supplying each solve only its own preceding public prefix. Induction gives the earlier masses without reading actions. The same grid denominator $D$ (least power of two at least $16T^3$) suffices: $K\le2T/B\le T$, $L\le T$, and $(T+3T^2+H)/D\le1/T$. The score is an integer of magnitude at most $T$. Thus the endpoint tests and sign bisection of (S4), truncating normalized summands towards zero, still take polynomial bit time.

Append $x_{T+1}=u$ only for analysis. For one active label let $w=x_t-x_i$, $v^2=T^{-2}+\sum_{a=i}^{t-1}h_a^2$, $h=h_t$, $v'=\sqrt{v^2+h^2}$, $P=\sqrt{w^2+v^2}$ and $P'=\sqrt{(w+h)^2+(v')^2}$. Then $|P'-P|\le\sqrt2|h|$ by the triangle inequality on $(w,v,0)$ and $(w+h,v,h)$. Rationalizing gives
$$
 P'-P-D_{i,t}h=\frac{2h^2-D_{i,t}h(P'-P)}{P'+P}\le4(v'-v).
$$
Telescope from $i$ through $d_i$, noting $D_{i,i}=0$ and total radius growth at most $q([i,d_i])$. Since $|g_i|\le1$,
$$
 \sum_i g_i(x_i-x_{d_i+1})\le 1+4\sum_i q([i,d_i])+\sum_t h_t\sum_{i<t\le d_i}D_{i,t}.
$$
Importantly, this uses the true differences, **not** the scaled representatives.

**4. Cost of sampling at service.** For $t<T$ let $Z_t=\sum_{i:d_i=t}g_i-A_t$, and put $Z_T=0$. Telescoping the released score gives the exact identity
$$
 \mathcal R=-\sum_tG_t h_t+\sum_i g_i(x_i-x_{d_i+1})+\sum_t Z_t(x_{t+1}-u).
$$
Every effective date $T$ contributes only a wait, including a final burst, unserved stock and any partial block. Given the fixed table and earlier served words, $x_t$ is fixed and $Z_t$ is centered: before $T$ there is either no release or one complete block sampled uniformly by a fresh word. Thus $\mathbb E Z_t(x_t-u)=0$. The next play may depend on the sample. But $\sum_t Z_t^2\le4K^2\lfloor T/K\rfloor\le4KT$ on every tape, so $\sum_t Z_th_t\le2\sqrt{KT}\,Q$.

Use (S5), $3U+\sqrt{T(K-1)}\le7L$, and the field inequality at $z=x_{t+1}$. Summing $2(x_t-1/2)h_t=(x_{t+1}-1/2)^2-(x_t-1/2)^2-h_t^2$ gives
$$
 \mathcal R-\sum_t Z_t(x_t-u)\le 2+30LQ+H/8-HQ^2/2\le2+15L.
$$
The last quadratic peaks at $Q=1/2$. Taking expectation, $2+15L\le17\sqrt{TK}\le34T/\sqrt{\sqrt T+B}$ since $T\ge256$, $K\le2T/B$ and $B\ge\sqrt T$. This proves the comparison. $\square$

**Scope and related service models.** Jia, [One Slot for Delayed Expert Feedback](https://arxiv.org/abs/2612.47656v1), §§2–5 and Theorems 1 and 7, studies a slot reserved at request and loss of declined observations. Stability under admission there must handle dependent blockers. Here the slot is at publication, deliveries still reach their issuers, and sample choices affect neither queue nor availability. The result is about a cap class, not individual schedules.

[Review and AI credit](../../experiments/paid-endpoint-first-print-audit.md#review-colt).

### Selectable service with arbitrarily many experts

**Proposition.** In the blind selectable protocol, for integers $T\ge256$, $d\ge2$, $0\le B\le T$, take the same physical class $U\le2\sqrt T$, now with binary $d$-vectors. Write $V_{\rm sel}(T,d,B)$ for its minimax expected regret against one fixed expert in hindsight. With $R=R(2\sqrt T)$ from the main theorem,
$$
 R/2800\le V_d(T,2\sqrt T,B)\le V_{\rm sel}(T,d,B)\le520R.
$$
One polynomial-bit-time policy for each $(T,d,B)$ suffices. It uses at most $\lfloor T/2\rfloor$ independent fair bits. No physical allocation or future dates are supplied.

**Proof.** The first two inequalities follow from the main converse and inclusion. Fix the whole table and its least-index best expert $u$, as a unit vector, for analysis. Write $x=\ln d$, $D=\lceil\log_2 d\rceil$, $Q=T/(1+\sqrt T)$; $x\le D<3x$.

**1. Regimes and service.** If $B<\sqrt T$, use the private lists of Step 1 of the main proof throughout, making no prints. At the last creation, the new and earlier busy intervals all meet that tick. Each physical row contains at most one of these labels, so there are at most $U$ lists. Summing $12\sqrt{D n_i}$ against the same $u$ costs at most $12\sqrt{2D}\,T^{3/4}$ by Cauchy–Schwarz. Together with the trivial bound $T$ this suffices since $Q+B\le2\sqrt T$. For $B\ge\sqrt T$ and $D>B$, even silent uniform play suffices: $Q+B\le2B$ and $R\ge T/\sqrt6$.

Otherwise $B\ge\sqrt T$ and $D\le B$. Take the least power of two $K\ge\max(2,T/B)$ and set
$$
 H=\left\lceil40\sqrt{TK/D}\right\rceil .
$$
Use the block policy of (S5). Open a fresh issuer every tick. After private delivery append the public labels in increasing order within the end batch. Each consecutive complete block of $K$ returns makes one job. After admissions, even on an empty end or at $T$, serve the first waiting job if any. Copy one uniform member using that block's fixed-address independent word, first used at service. Discard its peers from service. No value is inspected to make a choice. There are $\lfloor T/K\rfloor\le B$ jobs, with no cutoff even at equality, and $\lfloor T/K\rfloor\log_2 K\le\lfloor T/2\rfloor$ bits since $k\le2^{k-1}$ for integers $k\ge1$.

Let $d_i$ be the service end of the block containing $i$, or $T$ for unserved and incomplete blocks. These dates depend only on physical dates. Set $Y_t$ to $K$ times the printed vector, or zero on silence, and $G_t=\sum_{r<t}Y_r$. At play $t$ the pending centers are all $i<t$ except members of already served blocks, that is, $i<t\le d_i$. Remove a whole block for each previous print, in stream order. A physically delivered but unmatched label still contributes a center. This determines the set and $G_t$ without knowing future dates or values of any unprinted members.

**2. The public response.** Use Step 3 of the main proof from the first play with these centers, this $G_t$ and **constant** entropy coefficient $H$. Explicitly, let $o=\mathbf1/d$, $z(p)=(p+o)/2$, $z_i=z(p_i)$, $f(p)=\mathrm{KL}(z(p)\|o)$, and
$$
 h_t^2=\sum_j\frac{(z_{t+1,j}-z_{t,j})^2}{z_{t+1,j}+z_{t,j}},\qquad
 v_{i,r}^2=T^{-2}+\sum_{i\le l\le\min(r,d_i)}h_l^2.
$$
With $\Psi_v(z,c)=\sum_j\sqrt{(z_j-c_j)^2+v^2(z_j+c_j)^2}$ put
$$
 A_t(p)=\sum_{i<t\le d_i}\Psi_{v_{i,t-2}}(z(p),z_i),\qquad
 F_t(p)=A_t(p)-\langle G_t,p\rangle-H f(p).
$$
Play $p_t$, not its lift, satisfying (1): $\langle\nabla F_t(p_t),y-p_t\rangle\le1/T$ for all simplex points $y$. Replay the deterministic Step 6 procedure from the start using only the preceding public prefix at each solve. For a pending center the radius uses exactly movements $i$ through $t-2$, available from earlier reconstructed plays. Induction therefore gives the actual earlier predictions without reading actions, private values or future words. Since $K\le2T/B\le2\sqrt T$, $H\le16T$ and $\|G_t\|_\infty\le T$, the same bit bounds apply, omitting approximation of a variable entropy coefficient. No optimization over a future graph is involved.

**3. Charge true waits.** Append $p_{T+1}=u$ only for analysis and write $\Delta_t=p_{t+1}-p_t$, $M^2=\sum_t h_t^2$, $V=\sum_i(v_{i,T}-1/T)$. By (S5), applied pathwise to this scalar sequence of lifted movements,
$$
 V\le\sum_i\left(\sum_{t=i}^{d_i}h_t^2\right)^{1/2}
 \le (3U+\sqrt{T(K-1)})M\le5\sqrt{TK}\,M.
$$
Indeed $(6+r)/\sqrt{1+r^2}$ decreases for $r=\sqrt{K-1}\ge1$, starting at $7/\sqrt2<5$. There is no assumption on the allocation cost of the effective graph.

The true waits obey
$$
 \sum_i\langle\ell_i,p_i-p_{d_i+1}\rangle
 \le 2+18V+\sum_t\langle\nabla A_t(p_t),\Delta_t\rangle . \tag{S6}
$$
To see this, each wait is at most $\|z_i-z_{d_i+1}\|_1$ by the unit loss range. Keep the two tangent estimates of Step 4 separate. For lifted coordinates $a,b$ and center $c$, writing $w_a=(a-c)/(a+c)$, the perspective of $g(w)=\sqrt{w^2+v^2}$ has remainder $(b+c)[g(w_b)-g(w_a)-g'(w_a)(w_b-w_a)]$. From $|g'|\le1$, $g''\le1/v$ and $w_b-w_a=2c(b-a)/((a+c)(b+c))$, this is at most both $4|b-a|$ and $2(b-a)^2/[v(a+b)]$. Thus at $v=v_{i,t-2}$ the summed remainder is at most
$$
 \min(4\sqrt2 h_t,2h_t^2/v)\le8(\sqrt{v^2+h_t^2}-v)\le8(v_{i,t}-v_{i,t-2}).
$$
For the middle inequality rationalize and split at $h_t/v=2\sqrt2$: the quadratic ratio increases to eight and the linear ratio decreases from eight. Telescope from $i$ through $d_i$. Each radius increment is counted at most twice, and changing the frozen parameter costs at most twice total growth since $0\le\partial_v\Psi_v\le2$. The initial potential is $2/T$, the terminal potential dominates the distance, and the initial gradient is constant across coordinates and pairs to zero. This gives (S6), including immediate and terminal labels.

**4. One price for motion and sampling.** For $t<T$ put $Z_t=\sum_{i:d_i=t}\ell_i-Y_t$ and set $Z_T=0$. Telescoping the released sum gives
$$
 \mathcal R=-\sum_t\langle G_t,\Delta_t\rangle
 +\sum_i\langle\ell_i,p_i-p_{d_i+1}\rangle
 +\sum_t\langle Z_t,p_{t+1}-u\rangle .
$$
Indeed each $Y_t$ multiplies $p_{t+1}-u$ in the first sum; all labels dated $T$ contribute only waits, without a flush. Conditional on the fixed table and words served strictly earlier, $p_t$ is fixed. Before $T$ a nonempty release consists of one complete block sampled by a fresh word. Hence $\mathbb E\langle Z_t,p_t-u\rangle=0$. This need not hold with $p_{t+1}$. Instead, on every tape,
$$
 \sum_t\|Z_t\|_\infty^2\le K^2\lfloor T/K\rfloor\le KT,\qquad
 \sum_t\langle Z_t,\Delta_t\rangle\le2\sqrt{2KT}\,M,
$$
using $\|\Delta_t\|_1=2\|z_{t+1}-z_t\|_1\le2\sqrt2 h_t$. This allows arbitrary dependence among the coordinates of a printed vector.

Apply (1) at $p_t$ with $y=p_{t+1}$ and use $\langle\nabla f(p_t),\Delta_t\rangle=f(p_{t+1})-f(p_t)-k_t$, where $k_t=\mathrm{KL}(z_{t+1}\|z_t)\ge h_t^2/2$ by the curvature of $a\ln a$ on each coordinate segment. Since $0\le f\le x$, combining (S6) with the last display yields
$$
 \mathcal R-\sum_t\langle Z_t,p_t-u\rangle
 \le3+Hx+93\sqrt{TK}\,M-\tfrac H2 M^2
 \le3+Hx+\frac{93^2TK}{2H}.
$$
The entropy debit is used just once. Taking expectations gives at most $150\sqrt{TKD}$: $Hx\le41\sqrt{TKD}$ since $D\le B\le TK$, and $3/\sqrt{TKD}\le3/16$. Finally $K\le2T/B$, $Q+B\le2B$ and $D<3x$ imply $150\sqrt{TKD}\le150\sqrt{12}\,T\sqrt{x/(Q+B)}$. Intersect with the pathwise bound $T$ to obtain $520R$, including saturation. $\square$

[Review and AI credit](../../experiments/notice-safe-paid-proof-recovery.md#review-colt).

### Logarithmic randomness for two experts

**Theorem.** With the hypotheses of Selectable service at every allowance, the same order holds with at most $4\lceil\log_2(T+1)\rceil$ fair bits, including setup, on every tape. Time in bits is polynomial. The next section shows why the restriction to two experts matters.

Keep the silent small-budget rule. Otherwise reserve one job per complete block of $K$ returns as in (S5), but select with four-wise independent words. The old conditional-expectation step is no longer justified: a history of prints can determine future words. Instead use a deterministic clock computed from the pending sets. Recursively bisect by the number of service marks. On each interval expand the smooth prediction map to first order in the internal sampling noise. Bound the correction at a split **uniformly** in the entering history. Only then average: prefix sums require fourth moments and ordered quadratic terms require orthogonality of distinct pairs, including pairs sharing a job. Neither requires freshness given the transcript. [Construction, uniform remainder, grid implementation and proof (S6)–(S13)](../../proofs/four-wise-service.md). This proves sufficiency, not a matching lower bound on bits.

### Why a logarithmic tape cannot suffice uniformly in the number of experts

**Proposition.** Let $n=2^m$, $T=2^n$, $B=T^{3/4}$, $d=2^{B/n}$ and $L=\lfloor n/(256m)\rfloor$, for sufficiently large integers $m$. Against any blind selectable policy using at most $nL/8$ fair bits, some fixed table with $U\le2\sqrt T$ and a perfect expert gives expected regret $(1-o(1))T$, uniformly over such policies. Yet $R(2\sqrt T)=O(T/\sqrt n)$. In particular no constant times $\log_2(T+1)$ bits suffices for the arbitrary-dimension proposition, even without a computation bound.

**Proof.** We use only a bound $2^{nL/8}$ on the number of possible blind schedules for any fixed dates. This follows by padding a bounded-bit tape. A schedule includes all assignments and print choices but not the payloads. We construct the dates first, then a single multiset of expert columns against all schedules on those dates.

**Short histories.** Put $r=T^{5/8}$ and $\alpha=T^{-1/8}$. Call a selection long if the current issuer has more than $r$ previous assignments. Starting with the empty calendar, compute the probability of a long selection at each tick over the policy's tape law. This is determined before the current deliveries and without losses. If the probability exceeds $\alpha$, hold the current report until end $T$; otherwise return it immediately. These choices are made off line, not by watching the learner. Each held long selection retires a distinct issuer through the last decision and consumes more than $r$ disjoint previous assignments. Thus $h$ holds imply $h\alpha\le T/r$ by expectation. This bound applies also when counting a proposed hold: the current issuer cannot be any previously held one. Hence $h\le\sqrt T$ and each prefix has a feasible immediate continuation. One row for the immediate labels and a singleton per hold give $U\le\sqrt{T-h}+h\le2\sqrt T$, extending and merging rows as before. The expected number of long selections is at most $\alpha T+\sqrt T$.

Index the possible schedules on these dates by $a\in[M]$, $M\le2^{nL/8}$. Write $P_a$ for all labels ever printed on schedule $a$, so $|P_a|\le B$. At a short decision $q=(a,t)$ let $E_q$ be the union of labels printed strictly before $t$ and all previous assignments of the acting issuer. Then $E_q\subseteq[t-1]$ and $|E_q\setminus P_a|\le r$. Fixing the entire tape, the play depends on the losses only through these vectors: replay this issuer's calls with their corresponding public prefixes and its returned reports. Other issuers' actions and private histories have no channel to it. The final $P_a$ is used for counting, not supplied to the player.

**Pruning the views.** For a set $X$ of times let $N(X)=|\{a:X\subseteq P_a\}|$. If $N(X)>0$, put
$$
 C(X)=\{t:N(X\cup\{t\})\ge\alpha N(X)\};
$$
otherwise take $C(X)=\varnothing$. Counting incidences with the rows containing $X$ gives $|C(X)|\le B/\alpha$. Put $k=\lceil B/n^4\rceil$. Remove from row $a$ every target $t$ with
$$
 \sum_{X\subseteq P_a,\ |X|<3L}k^{-|X|}\mathbf1\{t\in C(X)\}\ \ge\ 1/4.
$$
By summing scores over $t$, the number removed in any row is at most
$$
 4(B/\alpha)\sum_{i<3L}\binom Bi k^{-i}
 \le 4(B/\alpha)(1+n^4)^{3L}\le4T^{239/256},
$$
since $1+n^4\le 2^{5m}$. Keep the short, nonremoved decisions.

We claim that an increasing sequence of kept targets, each with a chosen row, in which every later view contains all earlier targets has length less than $3Lk$. The rows need not agree. Otherwise split its first $3Lk$ targets into $3L$ consecutive blocks of $k$ and independently choose one uniformly from each block. Before adding each choice to the set $X$ of earlier choices, count a decrease if $N(X)>0$ and the new choice is outside $C(X)$. There can be at most $L$ decreases: each multiplies the count by strictly less than $\alpha$, counts never increase and $M\alpha^L\le1$.

On the other hand, condition only on the current block's chosen target $t$ with its designated row $a$. Of all targets in earlier blocks at most $r$ lie outside $P_a$, since they all belong to the current view. Thus $\Pr(X\not\subseteq P_a)\le r/k\le1/4$ for large $m$. Each possible earlier set $X$ has probability $k^{-|X|}$: its elements determine the choices in their disjoint blocks. The probability of $X\subseteq P_a$ and $t\in C(X)$ is therefore less than $1/4$ by the removal rule. In the remaining case $N(X)\ge1$ and a decrease occurs. Expected decreases are at least $3L/2$, a contradiction.

**Columns closed under the views.** Each node of a tree denotes a separate expert, with loss zero exactly on the node's set $Z$ and one elsewhere. Start at $Z=[T]$. At every node, for every kept $q=(a,t)$ with $t\in Z$, attach $T$ distinct children each with set $Z\cap E_q$. Do not merge equal columns. Along a branch each later edge's target belongs to every earlier edge's view, hence is strictly earlier in time. Reversing the edges gives a sequence as in the claim. Depth is therefore less than $3Lk$. There are at most $MT^2$ children per node, so the base-two logarithm of the number of nodes is at most
$$
 3Lk\log_2(1+MT^2)\le 3Lk(1+2n+nL/8)\le B/n
$$
for large $m$, using $k\le2B/n^4$, $L\le n/(256m)$ and the parenthesis at most $n^2$. Thus the tree fits the already fixed dimension. Fill unused positions with all-one loss columns.

Uniformly permute all named columns once, independently of the tape. Fix any tape and kept decision $q=(a,t)$. Partition the columns by their entire restriction to $E_q$. In each class every zero at $t$ has $T$ children in the same class with a one at $t$, since $t\notin E_q$. These children are distinct for distinct parents. Conditional on the observed matrix on $E_q$, the names within each pattern are uniformly permuted. Thus every coordinate has conditional expected loss at least $T/(T+1)$, as does the actual mixture. The root pays zero and every other loss is nonnegative. Averaging over tapes and permutations gives expected regret at least
$$
 \frac{T}{T+1}\left(T-\alpha T-\sqrt T-4T^{239/256}\right).
$$
Some one permutation attains this in expectation over the tape. This produces a fixed joint table for the policy. Finally $Q+B\ge B$ and $\ln d=(B/n)\ln2$ give the stated benchmark. The argument used the number of distinct prints, not the one-per-end restriction. $\square$

The proof only requires blindness of assignment and publication, not of predictions. A value-dependent choice that relays information through the public schedule is outside this result. [Lower bound review](../../experiments/paid-square-structural-preflight.md#review-colt). The [two-expert upper bound](../../proofs/four-wise-service.md) leaves open whether a sublogarithmic tape can suffice even there.

## AI usage (draft for author review)

Hermes (gpt-6.3-astra) developed the four-wise construction, variation argument and proof text. The AI integrator checked the service reduction, dependence on the entering history, moment bounds and implementation and edited the result. [Review and attribution](../../experiments/closed-structural-trace-correspondence.md#review-colt). Human verification outstanding.

For the randomness lower bound Hermes (gpt-6.3-astra) developed the calendar, weighted pruning, tree construction and draft. The AI integrator independently checked the physical cover, cross-schedule chain argument, dimension cost and symmetrization against fixed tables and compared the primary controls. Written proof only; author and priority review outstanding.

For the arbitrary-dimension extension Hermes (gpt-6.3-astra) developed the joint service and entropy proof, ran consistency checks and drafted the proposition. The AI integrator reconstructed the run, replay, dependence and lower-bound arguments, independently enumerated small services and checked primary sources. No human validation implied.

For the uniform allowance comparison Hermes (gpt-6.3-astra) derived the block policy, run charge, release decomposition and draft. The AI integrator checked physical and information bounds independently, compared the service model with primary texts and edited the proof. Human review pending.

For the full allowance proposition, Hermes (gpt-6.3-astra) developed the pairing policy, motion bound and proof and ran finite queue checks. The AI integrator checked conditional unbiasedness, derived the physical crossing count and terminal-stock charge independently, checked the scalar calculation and edited the text. The allocation and earlier scalar method are not claimed anew.

Hermes (gpt-6.3-astra) was asked to separate the unit-service restriction from FIFO order. It developed the admission rule, replay, alternative scalar policy and lower-bound checks. The AI integrator independently checked the queue charge, information sets and regret derivation and edited the proposition. Human verification and approval remain outstanding.

Hermes (gpt-6.3-astra) was asked to make the informed FIFO separation computationally explicit at the same cap. It developed the finite grid score, proof, timing code and exact scratch checks. The AI integrator checked the adjacent field signs, release indices, comparator replacement, physical chain charge and hard cutoff separately. The earlier derivation and its AI credit follow.

Hermes (gpt-6.3-astra) developed the FIFO appendix, including the posterior, crossing charge and finite lottery. The AI integrator independently reconstructed the first-jump, chain, stock and cutoff arguments, checked the minimax conversion and edited the text. Human verification is pending.

For the direct proof Hermes (gpt-6.3-astra) was asked to eliminate the existence proof and peak switch from the main argument. It traced dependencies, checked cases and drafted the reduction. The AI integrator reconstructed routing, lagged updates, arithmetic and both lower laws and separated the earlier burst comparison. The following history covers development, including approaches no longer used as proof dependencies.

Hermes using gpt-6.3-astra was prompted to test the original peak switch on a fixed burst family using sparse prediction histories. It traced the lagged solver and cutoff, derived a fixed-table lower bound and a second likelihood calculation, wrote finite checks and drafted the comparison. The AI integrator reconstructed the replay, checked the policy counts and an inverse-likelihood bound and edited the proof. These checks are not independent human verification.

Hermes using gpt-6.3-astra was prompted to test a switch based on realized private list costs without cap advice. It proposed the square counter, derived the stopping and suffix charges, checked endpoint and saturation cases, wrote finite routing checks and drafted the corollary. These are AI-assisted internal checks, not independent human verification. The AI integrator independently checked the charges, comparator and information available at a switch and edited the proof.

Hermes proposed and helped check the low-slack extension. An AI integrator rederived the list and hold bounds, checked the model and edited the proof. This is not human verification.

For the lagged many-expert theorem, Hermes using gpt-6.3-astra was asked to break local replay and the bit and regret bounds. It reconstructed the decoder, proposed stress tests and drafted analysis. The AI integrator checked the private prefix exception, timing of old pending sets, batch dependence, rounding and hard cutoff and edited this account. This is not independent human verification.

Hermes using gpt-6.3-astra was prompted to replace the many-expert minimax array by a computable policy under the same information and publication restrictions. It proposed the lagged lifted potential, derived the delay, sampling and bit bounds, wrote finite checks and drafted the argument. An AI integrator reconstructed the signs, lag, sample dependence, local replay and precision argument and edited the proof. Human review is outstanding.

Hermes using gpt-6.3-astra was prompted to test a single observable private-to-public switch without the physical cap, including late returns and dates identifying the winner. It adapted the conditional entropy argument, derived the suffix reduction, drafted the corollary and checked a finite joint law and a failed plug-in estimate. These are AI-assisted derivations and internal checks, not independent human verification.

For intermediate budgets with many experts, Hermes using gpt-6.3-astra derived the slot refinement and drafted the extension. The AI integrator reconstructed both conditional cancellations, tested the identity on a finite correlated table law, checked hard truncation and integrated the proof. Independent human review is pending.

For the many-expert extension, Hermes with gpt-6.3-astra was asked to test the saturated lower bound in the same transcript model. It drafted the batch construction and adapted a published likelihood argument. AI review reconstructed the cap, predictable counting and comparator bounds and checked the original full-vector test. For the full-publication upper bound, Hermes with gpt-6.3-astra was prompted to check whether conflicting requirements on identical histories obstruct a causal reduction to the physical chain bound. It derived and drafted the stopped entropy argument and checked variants. An AI integrator reconstructed the predictable weighting and independently checked the minimax step by separation. These are not human or formal checks.

AI assistance extended to the research and proofs, not just prose. In the local replay audit, Hermes using gpt-6.3-astra was prompted to work from the fixed policy, reconstruct each predictor from its timed observations, seek indistinguishable histories requiring different decisions, and check the batch, budget and computation bounds. This produced candidate derivations, a finite stress test and manuscript text. An AI integrator separately traced dependencies, rederived the regret charges by issuing label, compared the primary sources and edited the proof. Neither the test nor agreement between these readings verifies the theorem. Before submission the authors must reconcile earlier and later uses, prompting, substantive human guidance, verification and responsibility. This is not an attestation that these checks are complete.

## References

The martingale notes below concern the discarded route, not a dependency of the direct argument.

Korotin, V’yugin and Burnaev. Adaptive Hedging under Delayed Feedback. https://arxiv.org/abs/1902.10433v1.

Khashayar Gatmiry and Jon Schneider. Adversarial Online Learning with Temporal Feedback Graphs. arXiv:2407.00571v1 [cs.LG], 30 June 2024.

Pooria Joulani, András György and Csaba Szepesvári. Online Learning under Delayed Feedback. In Proceedings of the 30th International Conference on Machine Learning, Atlanta, Georgia, USA, 2013. JMLR: W&CP, volume 28, 9 pp. https://proceedings.mlr.press/v28/joulani13.pdf

Shaoang Li and Jian Li. The Direction of Feedback Can Determine Online Learnability. arXiv:2612.33697v1 [cs.LG], 20 December 2026.

Konstantina Mellou, Marco Molinaro and Rudy Zhou. The Power of Migrations in Dynamic Bin Packing. arXiv:2408.13178v1 [cs.DS], 23 August 2024.

Dirk van der Hoeven, Hédi Hadiji and Tim van Erven. Distributed Online Learning for Joint Regret with Communication Constraints. arXiv:2102.07521v2 [cs.LG], 25 October 2021.

Pavel Zorin-Kranich. Martingale inequalities. Lecture notes, University of Bonn, winter term 2021/22. arXiv:2404.17197v1 [math.PR], 26 April 2024.
