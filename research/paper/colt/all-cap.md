# How many returned reports must be shared?

## Abstract

A delayed loss vector can free the predictor that issued it without informing any other predictor. We study binary losses on $d$ experts when return labels are public but only $B$ returned vectors may be shared on any run. Routing and publication cannot encode values. For a cap $C$ on the fractional chain cost of physical returns, put $Q=T/(1+C-\sqrt T)$. The minimax expected regret against one fixed expert in hindsight is of order
$$\min\{T,\sqrt{\ln d}\,(C+T/\sqrt{Q+B})\}.$$
One polynomial-bit mixture policy knows only $T,d,B$. It counts private assignments that bring a predictor's list length to a square. When the count warrants paying for sampling, it starts a public predictor from scratch. Its movement penalty accounts for both delayed reports and the dependence of the next prediction on the sampled batch. Two separate input laws give matching obstructions even to policies told the cap. The result concerns cap classes, not optimality on each return graph.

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

The restriction on publication timing is substantive. Keep the oblivious table, public end-of-tick arrival sets, private deliveries, blind routing and prohibition on relaying information. Change only publication: a central publisher sees all deliveries through the current tick and can then print the oldest unprinted returned vector (delivery time, then label), or remain silent. Repetition and other messages are forbidden. In particular, the publisher cannot choose the payload to encode a prediction.

**Proposition (informed FIFO).** Let $T\ge256$ be an integer, $d=2$, $C=2\sqrt T$, $B=\lfloor T^{3/5}\rfloor$. Let $V_{\rm FIFO}$ denote the minimax expected regret in this variant on the same class $U\le C$, against the better single expert on all $T$ labels. Put $L=\lceil\sqrt T\rceil$ and $K=\tfrac83\exp(1/(4\ln 2))$. Then
$$
\frac{\lfloor\sqrt T\rfloor}{2}\le V_{\rm FIFO}\le 6\sqrt T+KT\,2^{-(B+1)/L}+1=O(\sqrt T).
$$
One policy per horizon works for every table and respects the cap on every tape. This is an existence result, not a polynomial-time guarantee. Under the original value-blind rule the main theorem gives order $T^{7/10}$ for these parameters. Restricting a blind publisher to one-use FIFO cannot improve that rate.

**Proof.** We first respond to an arbitrary distribution on admissible joint tables, then remove the distribution by a finite game argument. Write $g_s=\ell_{s1}-\ell_{s2}$ and $I=\mathbf1\{\sum_s g_s\le0\}$. Regret at first-expert weights $x_s$ is $\sum_s g_s(x_s-I)$. Reports do not depend on play.

**Smooth only at arrivals.** Let $0=a_0<a_1<\cdots<a_m=T$ be the times of the nonempty batches. For analysis pad to $T$ batches with time $T$ and null records. Let $\mathcal H_j$ record the first $j$ batches, including their times, labels and returned values, with $\mathcal H_0$ trivial. This is publisher information, not issuer information. Define
$$
 M_j=\mathbb E[I\mid\mathcal H_j],\qquad D_j=M_j-M_{j-1},\qquad Q^2=\sum_{j=1}^T D_j^2.
$$
Use arbitrary fixed values in $[0,1]$ at null histories. $M_T=I$ almost surely; orthogonality of the increments, also conditional on an earlier record, gives
$$
 \mathbb E\left[\sum_{j>i}D_j^2\mid\mathcal H_i\right]=M_i(1-M_i)\le1/4. \tag{F1}
$$
In particular $\mathbb E Q\le1/2$. For issue $s$ let $r_s$ be the first batch index with $a_{r_s}\ge s$ and $k_s$ the batch delivering $s$. The target at prediction is $M_{r_s-1}$: hold the previous conditional mean even when the absence of deliveries is informative. The number of earlier nonempty batches is known; neither future index is needed. Since $\mathbf1\{k_s=j\}g_s$ is $\mathcal H_j$-measurable, $\mathbb E[g_s(M_{k_s}-I)]=0$ by summing over $j$.

The first jump $D_{r_s}$ need not be predictably selected. Pay it in absolute value. For the remaining jumps write
$$
 M_{k_s}-M_{r_s-1}=D_{r_s}+\sum_j h_{sj}D_j,\qquad
 h_{sj}=\mathbf1\{a_{j-1}\ge s,\ s\text{ not delivered through batch }j-1\}.
$$
The indicator is $\mathcal H_{j-1}$-measurable and selects precisely $r_s<j\le k_s$. An immediate delivery can leave only the first term.

We recall the elementary stopped square-function estimate used here. For martingale differences $y_j$, $\mathbb E|\sum_j y_j|\le3\mathbb E(\sum_j y_j^2)^{1/2}$. Indeed let $x,v$ be the preceding sum and square function, $r=\sqrt{x^2+v^2}$, $c=x/r$ (zero at zero), and $w=\sqrt{r^2+y^2}$ for the next difference $y$. With primes denoting updated values, $(r')^2=w^2+2xy+y^2$. By the square-root tangent at $w^2$,
$$
 r'-r-cy\le(w-r)(1-cy/w)+y^2/(2w)\le3(v'-v),
$$
since $|cy|\le w$, $w-r\le v'-v$, and $v'\le w$; at $w=0$ the step is zero. Telescope from zero and use predictability of $c$.

Apply this estimate separately for each $s$ with $y_j=h_{sj}D_j$. Put $W_s^2=\sum_{j=r_s}^{k_s}D_j^2$. The first jump costs at most $W_s$, so
$$
 \mathbb E\sum_s g_s(M_{r_s-1}-I)\le4\mathbb E\sum_s W_s\le4\mathbb E[UQ]\le2C. \tag{F2}
$$
Indeed the actual batch times contributing to $W_s$ lie in $[s,b_s]$. Within a physical chain $P$ these intervals are disjoint, giving $\sum_{s\in P}W_s^2\le Q^2$. Split by the unit columns of the fractional allocation and use Cauchy–Schwarz in each row, then minimize. This is a pathwise bound **after** the fixed-label estimates; no random allocation enters a martingale cancellation.

**One toggle per batch.** Use a fresh issuer at every prediction and deliver privately as usual. Play expert two at even public print count, including zero, and expert one at odd count. The issuer uses neither payload nor tape. Partition nonempty batches online into frames of $L$, allowing a short last frame. For the prior response draw one independent uniform threshold in $(0,1)$ per frame, independent of the table. Just after batch $j$ the desired bit is one if that frame's threshold is below $M_j$, zero otherwise. Print exactly if parity disagrees and fewer than $B$ prints have occurred. Never print on empty ticks.

More explicitly, at tick $t$ append all $J_t$ in increasing label order to the FIFO queue, then pop and print its head if indicated. With $p_t\in\{0,1\}$ the print indicator, stock and count change from $(S,n)$ to $(S+|J_t|-p_t,n+p_t)$, starting at $(0,0)$. A nonempty batch supplies stock even from zero; it requires at most one change regardless of burst size or order reversals. A stall neither refreshes a threshold nor changes the action, even just after a frame boundary. At exhaustion the last parity persists; subsequent returns still enter stock. A final print at $T$ is counted. No action, routing choice, extra metadata or tape position transmits a bit.

Couple to the same rule without the cutoff. Its parity after each actual batch equals the desired bit by induction. Conditional on any fixed table of positive prior mass, from then until the next batch inclusive of that next prediction tick, the ideal action has the required marginal. This statement is not conditioned on survival. Before the first batch the action is two rather than the target $M_0$, costing at most $a_1\le U$: the first $a_1$ intervals all contain $a_1$, so each allocation row meets them at most once and their unit columns require cost at least $a_1$. Thus (F2) bounds ideal prior-average regret by $3C$ including this adjustment.

**Price the entire cutoff.** Let $N$ count ideal prints. Pay one for the first batch of every frame, at most $L$ in total since $T\le L^2$. Conditional on the table, internal flip counts $Y_f$ in different frames are independent, each in $[0,L]$. A pair of successive bits within a frame disagrees with probability $|D_j|$ by the common threshold. Hence $N\le L+\sum_fY_f$ and their conditional means sum to $\mu\le\sum_j|D_j|\le\sqrt T Q$. By $2^x\le1+x$ for $0\le x\le1$,
$$
 \mathbb E[2^{N/L}\mid\text{table}]\le2\prod_f(1+\mathbb E[Y_f\mid\text{table}]/L)\le2e^{\mu/L}\le2e^Q.
$$
The remaining average is over the prior. By (F1), $\mathbb E2^{Q^2}\le\mathbb E\prod_j(1+D_j^2)\le\sum_{k=0}^T4^{-k}\le4/3$. In fact the expected sum of products over $k$ strictly increasing indices is at most $1/4$ times that for $k-1$: condition at the penultimate index and sum the possible last squares, starting at index zero for $k=1$. Completing the square gives $e^Q\le e^{1/(4\ln2)}2^{Q^2}$. Thus
$$
 \Pr(N>B)\le K2^{-(B+1)/L}.
$$
On $N\le B$ both rules agree even at exact fill. Otherwise their common comparator is unchanged and **all** later loss differences together cost at most $T$. This proves the asserted upper bound before its additive one, averaged over the prior and thresholds. Since $(B+1)/L\ge(16/17)T^{1/10}$, the cutoff term is $O(\sqrt T)$, for example by $e^x\ge x^5/5!$.

**Remove the prior.** Columns are admissible tables and rows are all deterministic maps from the publisher's delivered histories to desired bits, with the stated queue, cutoff, routing and decoder fixed. Both sets are finite. For each prior, freezing all frame thresholds defines such a row, including at null histories. The resulting distribution on rows attains the preceding prior bound. Finite minimax therefore gives a single mixture attaining it on every column. Equivalently, if the convex hull of row regrets missed the coordinatewise upper bound $c$, minimize $\|(x-c\mathbf1)_+\|^2$ over that hull. The nonzero residual $z=(x-c\mathbf1)_+$ would satisfy $z\cdot w\ge z\cdot x>c\|z\|_1$ for every row $w$ by directional differentiation, contradicting the prior proportional to $z$.

For $n$ columns one may keep at most $n+1$ rows: use a dependence of the augmented vectors $(w,1)$ to shift masses until one vanishes and repeat. Round probabilities to multiples of $1/D$ for the least power of two $D\ge T(n+1)$, flooring and distributing the remaining units to largest remainders. Total absolute change is at most $1/T$, adding at most one in regret. Only the publisher needs the initial $\log_2D=O(T\log T)$ independent fair bits since $n\le(4T)^T$. This finite lottery, not access to a prior, continuous random variables or future data, is the actual rule. Its description may be very large.

**Lower bound.** Put $h=\lfloor\sqrt T\rfloor$. Give immediate zero pairs on the first $T-h$ labels and on the last $h$ repeat either $(1,0)$ or $(0,1)$, returning all of them at end $T$. A prefix chain and $h$ singleton rows cost at most $\sqrt{T-h}+h\le C$. On common tapes the two histories agree through the last prediction, even if old stock is spent during the blackout. Hindsight pays zero and the two suffix regrets sum to $h$. For every policy one of these fixed tables therefore costs at least $h/2$ in expectation. $\square$

The [earlier efficient two-thirds bound](../../proofs/fifo-timing.md) uses the same publication convention. The stronger order above comes at a computational cost. Whether a polynomial-time publisher achieves it remains open.

## AI usage (draft for author review)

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
