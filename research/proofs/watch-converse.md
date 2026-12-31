# A square-root peak is necessary for growing watches

31 December 2026 · [Registered test, independent review and AI credit](../experiments/notice-safe-paid-proof-recovery.md#review-anytime-memory) · Source b83bd390112ac93107b1565b01204c3a90f7bd78. Written level 2 for the scoped statements below. No formal, priority or human clearance.

Let $L_s=\ln(10(e+\ln s))$, $w_s=\min(1,\sqrt{L_s/s})$. A single machine, fixed independently of the mean and watch, reads independent Bernoulli$(p)$ bits one at a time. It may use public time and fresh independent randomness, with no supplied horizon, watch notification, output readback or other retained information outside its state. At tick $s$ it reports an interval $I_s$ determined by the clock and state, of length at most $36w_s$ on every history. For every $p\in[0,1]$ and each deterministic integer $t\ge1$ separately suppose
$$
 \Pr_p\{p\in I_s\text{ for all integers }t\le s\le t\lceil L_t^{1/10}\rceil\}\ge 9/10.
$$
Let $P_n$ be the historical maximum through tick $n$ of the number of possible joint configurations at a tick, including scratch, reporting and failures.

**Theorem.** Every such machine satisfies
$$
 \limsup_{n\to\infty}P_n/\sqrt n\ \ge\ 2^{-63}.
$$
The constant is only for definiteness. Together with the destructive-refresh construction this is a matching order in limsup, not a lower bound at every large time.

**Idea.** Ten watch budgets sum to one. Make the first two watches share a block. A miss there spends risk twice, forcing at least the same probability of complete success in the union. To price such success, track the bias derivative of the state distribution. In a block, before a report misses a small *cell* containing the parameter, few states can participate on average over cells. After that first miss a full-alphabet computation is possible, but its newly acquired sensitivity is multiplied by the actual probability of reaching the miss. This is a product rule, not an assumption about how rebuilds are scheduled. These two charges are incompatible if all the alphabets are too small.

## 1. Graph derivative with a fixed entrance law

Use the full sufficient configuration $Z_s$ at reporting, before disposal of any needed work. Write $S_s$ for the size of its possible alphabet, so $S_s\le P_s$. An infinite peak at a finite time is trivial; otherwise all graphs below are finite. The row from one reporting instant to the next has the form $(1-v)K_0+vK_1$ at input bias $v$: average fresh coins and any remaining local operations into the bit-conditioned kernels. Time may change the kernels arbitrarily. Discarded bits cannot affect future rows. All interior biases give the same possible finite input strings; one can use the common all-history alphabets throughout.

Fix an entrance distribution independently of $v$, a finite layered graph of such rows and any fixed stopping and labeling maps. Let $\nu_v$ be the law on its sinks, which can include an exit time and state. For $v\in[1/4,3/4]$ and at most $N$ bit-using time/state nodes,
$$
 \|\nu'_v\|_1\le4N^{1/3}. \tag{1}
$$
This is the variance, spread and Hölder argument of Hughes, *Sharp S^(2/3) law for decision graphs*, v2, pp. 2–3, Lemma 4 and Remark 5, in stochastic-row form (compare `live-state-bound.md:13–25`). Here and below the norm is the full sum of absolute masses, not half that sum.

Indeed, for a fixed sink payoff in $[-1,1]$, let $m_z$ be the probability of visiting node $z$, and $a_z$ the difference of expected next continuation values for next bit one versus zero. Differentiating the product of affine rows gives derivative $\sum_z m_z a_z$. The continuation value is a martingale; conditioning first on the next bit and summing increment variances gives $r\sum m_z a_z^2\le1$, $r=v(1-v)$. On two independent runs, conditional Jensen makes the expected absolute difference nondecreasing. At a collision at $z$ the old difference is zero; opposite bits have probability $2r$ and then the expected absolute difference is at least $|a_z|$. Padding stopped nodes by constant continuations gives $2r\sum m_z^2|a_z|\le2$. Hence
$$
 (\sum m_z|a_z|)^3\le N(\sum m_z a_z^2)(\sum m_z^2 |a_z|)\le N/r^2.
$$
Use $r\ge3/16$ and take the supremum over fixed payoffs, or freeze the coordinate signs of $\nu'_v$ at the evaluation point. There is no factor for the number of sinks. A fixed subprobability entrance is allowed by adding a null outcome. A fixed random entrance may be mixed into the first bit-conditioned row, using a single initial node.

## 2. Blocks, parameter cells and the first coarse miss

Let $H$ be an arbitrarily large integer and put
$$
 k=\lfloor (\log_2 L_{2^H})/10\rfloor,\quad m=1000 k^2,\quad \ell=10k-1,\quad \eta=2^{-63}.
$$
Use blocks $j=H,\ldots,H+m-1$ of ticks $T_j=2^j$ through $n_j=2^{j+1}-1$, and write $a_j=\sqrt{2^{j+1}}$, $\rho=2^{-1/2}$. In particular $k\to\infty$, $m=o(H)$, and throughout the blocks
$$
 L_s\le 2L_{2^H}<2^{10k+11}.
$$
Indeed the ratio of the arguments of the outer logarithms is at most two eventually. Any $k$ consecutive blocks here are contained in one guaranteed watch starting at their first tick: the final tick is $2^k$ times that first tick minus one, and $2^k\le L_{2^H}^{1/10}$. No rounding down of the user's inclusive watch is required.

We prove that at least one such block has
$$
 A_j:=1+\sum_{s=T_j}^{n_j-1}S_s>\eta T_j a_j. \tag{2}
$$
Indeed $A_j\le T_j P_{n_j}$, so this implies the theorem. Suppose instead that all these inequalities fail. Average $p$ uniformly on $J=[1/4,3/4]$, denoting this average by brackets. Partition $J$ into equal cells of length $h=2^{-\lfloor H/4\rfloor}$, assigning shared endpoints once. Write $C=C(p)$ for the cell of $p$. For **fixed** cell $C$ stop a block at the first report disjoint from $C$, called a coarse miss; if none, stop at the last tick with a distinct no-miss flag. Define
$$
 b_j=\big\langle\Pr_p\{\text{a coarse miss of } C(p)\text{ in block }j\}\big\rangle,\qquad B=\sum_j b_j .
$$
This is an analysis of arbitrary outputs, not a machine flag. A coarse miss is a true miss, not conversely.

For a frozen entrance law this stopped graph uses at most
$$
 N_j(C)=1+\sum_{s=T_j}^{n_j-1}\sum_z {\bf1}\{I_s(z)\cap C\ne\varnothing\}
$$
bit nodes: include the first bit and the transition producing a first miss, but no bit after it. Only still-live histories continue; there is at most one live copy of a configuration at a tick. Even a long record of earlier successes is not available as extra memory. For large $H$ the width cap is strictly smaller than $h$ on this whole range since $36\sqrt{2L_{2^H}/2^H}=o(h)$. Thus a report meets at most two cells and contributes at most $4h$ in the normalized average. By (1) and concavity,
$$
 \frac4{a_j}\langle N_j(C(p))^{1/3}\rangle
 \le\frac4{a_j}(1+4h A_j)^{1/3}\le8h^{1/3}. \tag{3}
$$
Here $A_j\le\eta T_j a_j\le\eta a_j^3$, and $1\le h a_j^3$ eventually. The entrance can be frozen separately at each evaluation point since the estimate is uniform in the fixed law.

## 3. Derivative accounting, with no independence of the outage

For the unrestricted law $\mu_j(p)$ of $Z_{n_j}$ put $D_j=\langle\|\mu'_j(p)\|_1\rangle/a_j$. At $H-1$ the full prefix score is $\sum_{s\le n_{H-1}}(X_s-p)/(p(1-p))$; its expected absolute value is at most $\sqrt{n_{H-1}/(p(1-p))}$ by its variance. Pushing the signed derivative through the algorithm contracts its norm, so $D_{H-1}\le3$. This includes arbitrary prehistory, not a fresh start.

For a fixed cell factor a block kernel as $R_C(p)Q_C(p)$. The first factor returns the stopped outcome from §2 (time, configuration, flag). The second resumes the actual machine from that outcome to the block end, doing nothing on a no-miss outcome or a last-tick hit. This factorization is exact by the independence of unread data and coins, also for a data-dependent hit time. The product itself is the unrestricted kernel for every fixed cell. For entrance law $\mu=\mu_{j-1}$ the derivative is
$$
 \mu'R_C Q_C+\mu R'_C Q_C+\mu R_C Q'_C . \tag{4}
$$
The first term has norm at most $\|\mu'\|_1$. For the second freeze the entrance, apply (1) to the law of **all** stopped outcomes, then contract through $Q_C$. In the last term each nonconstant row starts just after a first miss, so its derivative has norm at most $4A_j^{1/3}$ by (1) on the remaining graph. Weight these row bounds by the actual stopped masses: the sum of their weights is at most the probability of a coarse miss. In particular, differentiating the selection probability was already paid in the second term. The cost does not need independence of the selection, and conditioning on a future success would not justify the bound.

Choose $C(p)$ only after taking the indicated derivatives for fixed $C$. Average, divide by $a_j$, and apply (3):
$$
 D_j\le\rho D_{j-1}+8h^{1/3}+4\eta^{1/3}b_j . \tag{5}
$$
For a stretch on which we discard paths at their first coarse miss, the no-miss sublaw satisfies the same recursion **without the last term**. Indeed retain only the no-miss columns of $R_C$; the incoming sublaw has mass at most one, and the incoming derivative is contracted by a substochastic kernel. No renormalization is used. These derivatives are taken inside each cell, extending the fixed-cell formulas as polynomials to the endpoints. The cell boundaries never get differentiated.

## 4. A terminal interval tests retained sensitivity

For $e=H+\ell-1,\ldots,H+m-1$, let $F_e$ be the averaged probability of no coarse miss in blocks $e-\ell+1,\ldots,e$ **and** true coverage at $n_e$. Use the unrestricted law at $n_{e-\ell}$, then the discarded-path recursion on exactly those $\ell$ blocks. For the resulting terminal sublaw $f_C(p)$ on reporting states,
$$
 \langle\|f'_{C(p)}(p)\|_1\rangle\le a_e(\rho^\ell D_{e-\ell}+32h^{1/3}), \tag{6}
$$
since $(1-\rho)^{-1}<4$.

For a cell and state $z$, the supremum of $f_{C,z}$ on the cell is at most its cell average plus $\int_C|f'_{C,z}|$ by the fundamental theorem of calculus. Only a subset of length at most $W_e=36\sqrt{L_{n_e}/n_e}$ can be covered by its terminal report. Multiply the supremum by this length, sum over states and cells, and divide by $|J|$. Since the total submass is at most one,
$$
 F_e\le W_e\big(h^{-1}+\langle\|f'_{C(p)}(p)\|_1\rangle\big)
 \le 4096 D_{e-\ell}+u_H . \tag{7}
$$
Indeed $W_e a_e\rho^\ell\le36\sqrt{2^{10k+12-\ell}}=36\sqrt{2^{13}}<4096$. One can take $u_H=36\sqrt{2L_{2^H}/2^H}/h+32\cdot36\sqrt{4 L_{2^H}}\,h^{1/3}$, so $m u_H\to0$. There is no variation cost for the true-coverage indicator: it enters only through the interval length, not into the stopped dynamics.

Put $F=\sum_e F_e$. Summing (5) by a geometric series and (7), including the initial index, gives
$$
 F\le4096\cdot4(3+8m h^{1/3}+4\eta^{1/3}B)+m u_H
 \le O(1)+ B/32 . \tag{8}
$$
All constants and vanishing errors here are independent of the machine. Equation (8) says why a rare opportunity to compute cannot be treated as a full new estimate on every path.

## 5. The critical ten budgets

Fix $e$ and number its last $\ell$ blocks locally from 1. Use the ten length-$k$ ranges
$$
 [1,k],\ [k,2k-1],\ [2k,3k-1],\ldots,[9k,10k-1].
$$
Each has true failure probability at most $1/10$ for every fixed $p$. Let $M$ count how many fail. The indicator of at least one failure is at most $M$ minus the indicator of a coarse miss in local block $k$: that block is shared by the first two. Thus the probability of full true success is at least the coarse-miss probability there, by $\mathbb E_p M\le1$. Full true success implies the event in $F_e$. Consequently
$$
 F_e\ge b_{e-\ell+k},\qquad F\ge B-(\ell-1). \tag{9}
$$
In the sum, the shared positions run consecutively, leaving only $\ell-1$ boundary blocks. This is not a fixed positive intersection across starts: the lower bound may vanish. Combining (8) and (9) gives $B\le(32/31)(\ell+O(1))$.

Conversely true terminal coverage alone has probability at least $9/10$, using the watch starting at that tick. Subtracting the probability of any coarse miss in the last $\ell$ blocks and summing gives
$$
 F\ge (9/10)(m-\ell+1)-\ell B . \tag{10}
$$
With (8) this gives $B\ge ((9/10)(m-\ell+1)-O(1))/(\ell+1/32)$. Dividing by $k$, the lower bound tends to 90 while the upper tends to $320/31$. This contradiction proves (2) for every sufficiently large $H$. It forces a large reporting alphabet somewhere in the block, without asserting that an identifiable label is frozen between failures. Counting all scratch or earlier peaks can only increase the cost. Endpoints $p=0,1$ cause no singularity: validity for all means was used only on the interior subinterval $J$.

## Independent check by deterministic gaps

Replace §5 entirely. On each realized path and parameter, mark the coarse-bad blocks among $1,\ldots,m$ and add marks at 0 and $m+1$. For successive marks $i,i+g$, a truly successful $k$-block window ending between them has endpoint at an offset at least $k$ and strictly below $g$. At offsets at least $\ell$ it already contributes to the events counted in $F$. The remaining number is at most
$$
 (\min(g,\ell)-k)_+\le (9/10-1/(200k))g-1/20.
$$
For $g\le k$ the right side is positive; between $k$ and $\ell$ the smallest slack is at $\ell=10k-1$, where it is $1/(200k)$; thereafter the right side increases. The spacings sum to $m+1$, and the expected number of spacings is $B+1$. The expected number of successful windows is at least $(9/10)(m-k+1)$ by separate guarantees. Thus
$$
 F\ge (m+1)/(200k)+(B+1)/20-(9/10)k,
$$
again contradicting (8). This argument uses no independence, no decomposition chosen by the machine and no simultaneous guarantee beyond an individual window.

## Scope and dependencies

The proof uses the graph mechanism of Hughes (Zenodo 25803644 v2, Dec 26 2026, pp. 2–3) but proves the needed bound directly. The earlier stopped reductions in `live-state-bound.md:13–27` and `watch-count.md:53–59,70–99` do not themselves supply a surviving start at this scale. The accounting here is for the derivative before and after a *cell* exit and an overlap forced only in proportion to misses. The growing-watch upper in `growing-watches.md:5–107` uses the modular method of Wu, Wang and Deng, arXiv:2610.39540v1, Appendix A; it is not needed to prove the lower bound. The doubling-watch upper in `doubling-watches.md:99–134` is compatible: fixed doubling would not make $W_e a_e\rho^\ell$ bounded for ten such watches. No lower limit at every time, optimal coefficient, bit-order separation, universal renewal structure, optional-start equivalence or priority is asserted.
