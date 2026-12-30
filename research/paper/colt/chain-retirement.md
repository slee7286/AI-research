# When a feedback chain becomes unavailable

Suppose a learner assigns each round to a copy of an immediate-feedback algorithm. A copy can be reused only after its most recent report arrives. If each copy has a regret guarantee proportional to the square root of its number of rounds, adding the guarantees against the same expert gives a bound proportional to

$$ F(P)=\sum_{D\in P}\sqrt{|D|}, $$

where $P$ partitions rounds into the copies' histories. Can a clever rule for reusing copies keep this sum small whenever a good partition exists? With no advance notice of delays the answer is negative, even if the rule knows the horizon and sees exactly which reports are missing. Consider two experts, binary losses, an unknown fixed table, $T=m^2$ and physical chain cost $UB(S)\le2m$. Arrival labels are public; routing and publication are loss-blind. If at most $B$ distinct returned loss pairs can be made public per run, minimax expected regret is of order $T/\sqrt{m+B}$ uniformly from isolation to full sharing. Thus random routing alone cannot improve the $T^{3/4}$ order, pooling achieves order $\sqrt T$, and improving on isolation by a vanishing factor requires and suffices that $B/\sqrt T$ diverge. Our upper guarantee is existential.

More generally, let $C$ be an absolute cap on the physical chain cost. The [uniform bound](#varying-the-physical-cap) separates two costs. Public reports reduce the price of short private histories but cannot help during a batch whose losses have not yet arrived.

## Setup

There are two experts. The entire labeled vector from round $s$ arrives at the end of round $b_s\in\{s,\ldots,T\}$, with no earlier signal. At $t$ a deterministic rule, given the history of labels and delivery times through $t-1$ and its own past assignments, irrevocably appends $t$ to a chain or starts a new chain. A chain may contain $s<t$ only if $b_s<t$. Write $I(S)$ for the least partition cost with the whole visibility graph $S_t=\{s:b_s<t\}$ available.

The fractional benchmark $UB(S)$ of Gatmiry and Schneider minimizes the sum of Euclidean row norms over nonnegative matrices with column sums one and one row supported on each maximal chain (COLT 2024, §3.2, (3); Theorem 4 gives the dual). Their graph is given in advance.[1][2]
We have $\sqrt T\le UB(S)\le I(S)$. Indeed, the row sum vector is all ones. Conversely, place each part's indicator in the row of a maximal chain containing it. Padding with zeros is free and merging indicators into one row cannot increase the sum of norms.

## Proposition: the cost of irrevocable assignments

For each integer $m\ge2$ and each deterministic rule at $T=m^2$, there is a delay schedule fixed before play such that

$$
 \frac{F(P)}{UB(S)}\ \ge\ \frac{F(P)}{I(S)}\ \ge\ \frac{T^{1/4}}{2}.
$$

**Proof.** Compute the schedule in advance by running a copy of the rule. Whenever an assignment makes its chain reach size $m$, mark the assigned round and set its delivery time to $T$. Deliver every other report at the end of its own round. Take every loss vector to be zero.

The construction depends on the rule, not on any observation made during actual play. Initially both runs have empty histories. If their histories agree just before $t$, the assignments agree by determinism. The same labels arrive at the end of $t$ because all delivery times through row $t$ have been fixed and later rows cannot deliver yet. Induction gives identical assignments throughout. This uses the strict cutoff: even a report due at $t$ cannot affect assignment $t$.

A marked round prevents any further use of its chain. Thus $|D|\le m$ for all parts, and $F(P)\ge\sum_D |D|/\sqrt m=m^{3/2}$. The $r$ marks belong to disjoint chains of size $m$, so $r\le m$. Offline, all unmarked rounds form a single chain. Putting each mark in a singleton gives $I(S)\le\sqrt{T-r}+r\le2m$. A mark at $T$ still counts even though its delay is zero. Dividing proves the claim. $\square$

An **integral** offline partition already suffices. This proves a statement about sums of guarantees. It cannot by itself imply large regret: on these zero losses every learner has regret zero. A different loss sequence on the same table changes that conclusion for copies that cannot exchange observations.

## Regret of isolated copies

Consider immediate-feedback copies that update only on their own rounds. For example, implement BOLD (Joulani, György and Szepesvári, Algorithm 1, p. 4) with no side information, separate Base states and a private stream of input-independent coins per copy. Choose the earliest-created free copy, creating one only if all are busy, and send each report just to its issuer.[8][10]
The arrival labels then determine every assignment. We specify this tie rule because choosing independently of past predictions does not by itself fix the assignment. Footnote 2 in the proof of Theorem 1, p. 5, uses the stronger premise that each copy's list is a function of the delays.[10]
The [interface audit](../../proofs/reduction-interfaces.md) distinguishes these statements. We claim applicability to this implementation, not to every algorithm called BOLD.

The proof of Theorem 1 in that paper (p. 5) gives an **upper** bound on regret against one comparator by summing the regrets on the individual lists.[8][10]
Lower bounds on those lists need not add: different experts could win on different lists.

**Proposition.** Keep the deterministic router above. Let each prediction depend only on the public timing and assignments, the previous vectors in that chain and a private random tape independent of the input, possibly shared by the copies. For every such learner and every $T=m^2$, $m\ge2$ integer, there is a fixed delay table and a fixed sequence of binary loss pairs such that

$$
 \mathbb E R_T\ge T^{3/4}/(2\sqrt3),\qquad \sqrt T\le UB(S)\le2\sqrt T.
$$

Here $R_T$ is cumulative loss minus the smaller of the two cumulative expert losses. Only private randomness is averaged. Loss information relayed through another copy's state or actions is not public timing.

**Proof.** Use the preceding schedule. Assign independent fair signs $\epsilon_1,\ldots,\epsilon_m$ to **positions**, not chains. Every $j$-th use of any copy gets $((1+\epsilon_j)/2,(1-\epsilon_j)/2)$. The entire routing table is independent of these signs. Holding the tape and all other signs fixed, flipping $\epsilon_j$ leaves that action unchanged: every previous local observation has smaller depth. The two losses for this action sum to one, so expected learner loss is $T/2$.

If $w_j$ rounds have depth $j$, the better fixed expert loses $(T-|Z|)/2$ for $Z=\sum_j w_j\epsilon_j$. Write $Q=\sum_j w_j^2\ge T^2/m$. Pairing indices gives $\mathbb E Z^2=Q$ and $\mathbb E Z^4=3Q^2-2\sum_j w_j^4$. Hölder yields $Q^3\le(\mathbb E|Z|)^2\mathbb E Z^4$, so the joint expected regret is at least $\sqrt{Q/12}$. Some fixed sign vector therefore gives at least that much expected regret over the tape alone. Neither the graph nor the offline partition has changed. $\square$

**Which graph?** Let $H$ expose only earlier rounds of the same copy. Its maximal orders are precisely the chains, so $UB(H)=F(P)$, whereas $S$ exposes all returned vectors. Once the table is fixed, averaging over the tape defines a distribution on experts for each local view. The regret order then follows directly from Gatmiry and Schneider's transitive-graph lower bound applied to $H$, not $S$ (Theorem 15, p. 17).[2]
Even the sign construction specializes Li and Li's Lemma 10 (pp. 23–24): give each position its own coordinate vector; their Gaussian projections then share exactly the proposed signs and yield $\sqrt Q/\pi$ as a lower bound.[9]
They also share signs across copies explicitly on p. 7.[9]

For the implementation above, the retirement rule holds exactly the multiples of $m$ until $T$. At the start of each block all earlier copies are busy. Until the block ends only the newest one can be reused. Thus there is no tie on this particular input; ambiguity about ties elsewhere is not a way to evade the example.

The point is that deterministic allocation can force the copies to discard useful observations. This particular replay does not handle randomized routing; below we use one distribution instead. See the [information audit, known-graph comparison and prior implications](../../proofs/shared-depth-regret.md).

## A test for randomized routing

What if a router can toss coins and create a copy even when another is free? Unlike Algorithm 1 of BOLD, this rule does not force reuse.[10]
A separate retirement table for each random seed will not do. The following criterion specifies what a single distribution must achieve.

Keep the setup, binary loss pairs and one hindsight expert. The input fixes the whole delivery table and loss sequence before play. At time $t$ the router sees only time, past assignments and labeled arrival batches through $t-1$, including empty batches. A selected copy sees this record, the assignment and **both losses** on each of its earlier rounds. A copy may be reused only once its last report has arrived. The components may share a private input-independent seed. Neither actions, shared state nor a tape cursor may relay information about another copy's losses. Predictions do not affect reports.

**Criterion.** For $C\ge1$, let $v$ be the smallest worst-case expected regret on inputs with $UB(S)\le C\sqrt T$. This cap concerns the full physical graph, not the route.[2]
Let $\nu$ range over laws supported on those inputs and $r$ over deterministic legal routers. Write $V_t^r$ for the selected copy's view before prediction, and $d_t=\ell_{t1}-\ell_{t2}$. Then

$$
 2v=\max_\nu\left\{\mathbb E_\nu\Big|\sum_t d_t\Big|
 -\max_r\sum_t\mathbb E_\nu\big|\mathbb E_\nu[d_t\mid V_t^r]\big|\right\}.
$$

**Proof.** Li and Li already optimize over fixed observation sets (Proposition 4 and (3)–(5), pp. 5–6; Appendix A (10), p. 15).[9]
Here the delivery table is part of the input and a complete causal router is part of a pure policy. Name copies by creation order. Fixing the seed fixes a route function on public histories and a prediction table on local views: each copy can replay all its earlier decisions from the same view and seed. Replace fractional predictions by presampling an expert per table entry. This preserves expected loss on every input since no prediction alters any view. Conversely a seed can select the entire policy before play. Finite minimax therefore gives the largest, over input laws, of the minimum expected regret of a pure policy.

For a given router, twice the regret is $|\sum_t d_t|+\sum_t u_t d_t$, with $u_t=1$ for expert one and $-1$ for two. In each positive-mass cell choose the opposite sign to the conditional mean, breaking ties arbitrarily. This minimizes all prediction terms simultaneously. Optimizing the router subtracts the **largest** such advantage. One router must act consistently on identical public histories, even across different tables. $\square$

Fix $c>0$. At $T=m^2$ it therefore suffices to find one law making the difference in braces at least $2cT^{3/4}$ under a pointwise graph cap. See the [derivation and direct checks](../../proofs/oblivious-routing-dual.md). The following construction needs only the easier direction, averaging over inputs.

## A lower bound for randomized routing

**Theorem.** For every integer $m\ge16$ and $T=m^2$, one distribution on delay tables and binary loss pairs, supported on $UB(S)\le2\sqrt T$, forces every randomized learner in the preceding isolated model to incur expected regret at least $T^{3/4}/320$. In particular, for each learner some fixed input attains this lower bound in expectation over its private coins.

**Proof.** Choose a uniform $m$-subset of the $T$ labels. Hold the selected labels until the end of $T$ and return all others immediately at the end of their rounds. The latter form one chain; adding the $m$ held singletons gives $UB(S)\le\sqrt{T-m}+m$ even if the final label is marked. Independently draw a fair sign $H$. Given $H$, draw independent signs $d_t$ of mean $\delta H$ with $\delta=1/(16\sqrt m)$, independently of the table. Give losses $((1+d_t)/2,(1-d_t)/2)$.

Fix the independent tape and put $n=\lfloor T/2\rfloor$. Write $X_t$ for the mark indicator and $A_t$ for the indicator that the selected copy has seen at most $16m$ earlier pairs. Count **marked** decisions of this short kind first. Each mark on a longer history retires a distinct copy with more than $16m$ prior uses. These uses are disjoint, so there are at most $n/(16m)$ such long-history marks by $n$, whereas the expected number of all marks by $n$ is $n/m$.

Since assignments use only past timing and the tape, $A_t$ is fixed by the preceding marks. For $t\le n$ the conditional chance of a mark is at most $2/m$, even if none remain. Thus

$$
 \frac{15n}{16m}\le\mathbb E\sum_{t\le n}X_t A_t
 =\sum_{t\le n}\mathbb E\left[A_t\frac{m-\sum_{i<t}X_i}{T-t+1}\right]
 \le\frac2m\,\mathbb E\sum_{t\le n} A_t.
$$

This gives at least $15n/32\ge T/5$ short decisions in expectation.

Conditional on the timing, the observed indices are fixed independently of the signs. Each local pair reveals precisely one sign. Use the two-expert test of Li and Li, Appendix D.1, (19), p. 22, with query cap $d=16m$ **only at those short decisions**.[9]
Indeed, for $k\le d$ observations the likelihood ratios $\Lambda_\pm$ against fair independent signs have second moments $(1+\delta^2)^k$. Under the equal prior a guess of $H$ therefore succeeds with probability at most

$$
 \tfrac12\mathbb E_{\mathrm{fair}}\max(\Lambda_+,\Lambda_-)
 \le\sqrt{(1+\delta^2)^k/2}\le\sqrt{e^{1/16}/2}<3/4,
$$

where the first expression integrates the better likelihood under the equal prior. Use expert two as the guess $+1$ and expert one as $-1$, sampling from a mixture if needed. The current sign is fresh given $H$, so a wrong guess costs $\delta$ in expectation relative to the fixed expert for $H$. A correct guess costs zero. Even long histories have nonnegative expected excess. Hindsight can only improve on this **one** comparator. Averaging also over the tape gives at least $(T/5)\delta/4=T^{3/4}/320$. The input law does not depend on the tape or the learner, so averaging over its finite support proves the fixed-input assertion. $\square$

This is a short synthesis. Mellou, Molinaro and Zhou's random durations motivate the law, but their simultaneous placement estimate (Appendix A, (5)) fails for serial reuse.[7] The [marked-decision count](../../proofs/serial-implication.md) replaces that estimate and lets us apply Li and Li's test locally.[9] The result does not cover pooling. For instance, Quanrud and Khashabi's delayed gradient update, Theorem 2.1, p. 3, uses a single projected point and all delivered gradients.[11]
See the [posterior calculation, controls and source comparison](../../proofs/selected-view-hazard.md).

### Sharing a small set of reports

**Corollary.** The same law still forces expected regret at least $T^{3/4}/320$ if every copy may also see up to $m$ distinct labeled pairs made public over the **entire** run. Only reports delivered before the decision may be published. The timing, choice and repetition of labels must depend only on past arrival metadata, assignments, time and the independent seed. Routing stays loss-blind; other channels remain excluded.

**Proof.** Count short decisions using only earlier assignments to the selected copy. These sets are disjoint for different retired copies, whereas published labels need not be. Thus the same hazard calculation gives at least $T/5$ short decisions in expectation. Only now fix the complete delivery table and seed. They fix the publication lists as well as the route. Replay the selected copy from its private pairs and all publications to date, including any used in earlier actions. A duplicate reveals the same sign, not another independent draw. Even publishing the whole budget early gives at most $17m$ distinct signs at a short decision, none current.

Keep $\delta=1/(16\sqrt m)$, not the bias recalibrated for a larger sample. The likelihood bound (19) of Li and Li[9] now gives success at most $\sqrt{e^{17/256}/2}\le\sqrt{128/239}<3/4$. The current sign is still fresh given $H$. Summing excess over the one expert for $H$ gives $(T/5)\delta/4$ as before. $\square$

The upper policy below can ignore the channel. This is a robustness result, not a sharp communication threshold. Even silence could carry additional information if the publisher could inspect unshared losses. [Independent test and limits](../../experiments/square-stochastic-predecessor-audit.md#review-colt).

## Matching the lower bound

**Corollary.** For integer $m\ge16$ and $T=m^2$, let $v$ be the worst-case expected regret minimized over randomized isolated learners, with $UB(S)\le2\sqrt T$ on every input. Then

$$
 T^{3/4}/320\le v\le\sqrt 2\,T^{3/4}.
$$

**Proof.** The preceding theorem gives the lower bound. For the upper bound, add the new label to those still missing just before each decision:

$$
 A_t=\{t\}\cup\{s<t:b_s\ge t\},\qquad W=\max_t |A_t|.
$$

For $r<s$ in $A_t$, $b_r\ge t\ge s$, so $r$ cannot precede $s$ on a chain. Thus the indicator of $A_t$ puts squared mass at most one on every maximal chain. This is a feasible point of Gatmiry and Schneider's dual (7), Theorem 4, p. 8, so $W\le UB(S)$.[2]

Use the specified BOLD implementation. Immediately before assignment each earlier missing report occupies a distinct busy copy, and every busy copy accounts for one such report. Creating a copy only when all are busy therefore brings the count to $|A_t|$ at each creation. Releases follow the decision, even for immediate feedback. The number ever created equals $W$, one plus the running peak of missing earlier reports in BOLD (1), pp. 4–5, not one plus their final count.[10]

On local use $j$ let $D_{j-1}$ sum the copy's previous loss differences, starting at zero, and put $F_j=\sqrt{D_j^2+j+1}$. Predict expert one with probability $(1-D_{j-1}/F_{j-1})/2$. With $d_j$ the current local difference, concavity of the square root and $|d_j|\le1$ give

$$
 F_j-F_{j-1}\le D_{j-1}d_j/F_{j-1}+1/\sqrt j.
$$

All earlier pairs have returned. Include the last pair only in the terminal calculation if necessary. Subtracting the better expert total on a list of length $n$ from expected loss gives

$$
 \tfrac12\left(|D_n|-\sum_{j=1}^n D_{j-1}d_j/F_{j-1}\right)
 \le\tfrac12\left(1+\sum_{j=1}^n j^{-1/2}\right)\le\sqrt n,
$$

since $F_n\ge|D_n|$, the initial potential contributes $+F_0=1$, and the sum is at most $1+\int_1^n x^{-1/2}dx=2\sqrt n-1$. Each list depends only on the fixed delivery table. Against the same global best expert the bound can only improve. Summing over lists and applying Cauchy–Schwarz gives $\sqrt{TW}\le\sqrt{T\,UB(S)}\le\sqrt 2\,T^{3/4}$. $\square$

This upper rate follows directly from BOLD Theorem 1 with a square-root base bound and the pending-set substitution in the graph dual.[10][2]
The comparison is about the cost of restricting information, not a new router. Neither competitiveness with the best partition nor a lower bound for every graph follows. See the [direct fractional check, timing cases and attribution](../../proofs/pending-width.md).

## Pooling the reports

What if we remove the routing restriction, but still withhold the delay schedule? At each decision the learner may now use **all** previously delivered loss pairs with their labels and arrival times. This does not make the graph or its fractional optimizer available at the outset.[2]

**Theorem.** For each integer $m\ge16$, $T=m^2$, there is a single randomized pooled policy with expected regret at most $3\sqrt T$ on every oblivious table of binary loss pairs and deliveries satisfying $UB(S)\le2\sqrt T$. The expectation on each table is over the policy alone. The minimax expected regret is at least $\sqrt T/(2\sqrt3)$.

**Proof.** We prove the upper bound together with a sampling estimate. Use a fresh copy at every decision and only public information. In the sharing model, for any positive integer budget $B\le T$, set $p=B/(2T)$. For full pooling take instead $B=T$, $p=1$. We will obtain, respectively,
$$
 3m+\tfrac12\sqrt{T(1-p)/p}+2T/B,\qquad 3m.
$$
The same delay bound applies because the return of a label is public even when its losses are not.

Before choosing any law on tables, fix independent Bernoulli marks $X_s$ of parameter $p$ in distribution, independently of the table and prediction coins. Initially ignore the cutoff: publish each marked pair at the end of its delivery round. Write $J_k=\{s:b_s=k\}$. The record $\mathcal F_t$ before decision $t$ contains the timed sets $J_k$, even empty ones, and the labeled publications for $k<t$. Assignments are deterministic. A returned label's mark is known, but an unprinted pair is hidden; do not use marks of unreturned labels. Include batch $T$ for analysis only.

Take any joint law on the allowed tables. Write $d_s=\ell_{s1}-\ell_{s2}$, $I=1_{\{\sum_s d_s\le0\}}$, $M_t=\mathbb E[I\mid\mathcal F_t]$, $D_k=M_{k+1}-M_k$ and $\tau_s=b_s+1$. Respond to this law by playing expert one with probability $M_t$. For $p<1$ a record with $a$ returned and $j$ printed labels weights each compatible table by its prior mass times $p^j(1-p)^{a-j}$: match the arrival history and just the printed values. Under full pooling $M_{T+1}=I$, but in general we use only orthogonality and conditional Jensen:
$$
 Q^2=\sum_k D_k^2,\qquad
 \mathbb E Q^2=\mathbb E(M_{T+1}-M_1)^2\le\operatorname{Var}(I)\le1/4.
$$

Set $Z_k=\sum_{s\in J_k}(1-X_s/p)d_s$. In the uncapped process,
$$
 \begin{aligned}
 \mathbb E R_T&=\mathbb E\sum_s d_s(M_s-I)
 =\mathbb E\sum_s(X_s/p)d_s(M_s-M_{\tau_s})\\
 &=\mathbb E\sum_s d_s(M_s-M_{\tau_s})+\mathbb E\sum_k Z_kD_k.
 \end{aligned}
$$
Indeed actions do not change reports. Given the table and marks delivered before $s$, $X_s$ is fresh, so inserting $X_s/p$ in the first sum preserves expectation. Separately, $X_sd_s1_{\{b_s=k\}}$ is known after batch $k$, even for an unprinted return. Thus in this marked product we can replace $I$ by $M_{k+1}$ on each return slice. Expanding $X_s/p=1-(1-X_s/p)$, the centered term against $M_s$ vanishes by freshness. Given the table and marks from strictly earlier batches, $M_k$ is fixed and $Z_k$ has mean zero; do **not** cancel it against $M_{k+1}$. Under the same conditioning distinct centered marks within the batch have zero cross moments. Hence
$$
 \mathbb E\sum_k Z_k^2=\frac{1-p}{p}\mathbb E\sum_s d_s^2\le T(1-p)/p.
$$
Cauchy–Schwarz over batches and outcomes gives the cost $\tfrac12\sqrt{T(1-p)/p}$.

For the first term fix a label $s$. Before batch $k$, $s\le k\le b_s$ means that $s$ has started and has not appeared in any earlier physical batch. Thus $y_k=1_{\{s\le k\le b_s\}}D_k$ are martingale differences, even for a label that will never be printed. Their sum is $M_{\tau_s}-M_s$ and their sum of squares is $Q_s^2=\sum_{k=s}^{b_s}D_k^2$. Immediate feedback contributes one step.

Here is the square-function estimate with the constant we need (compare the Davis inequalities [14, Theorem 1.10]). Before an increment $y$ let $x$ be the accumulated sum, $q$ the square root of the sum of squares so far, $r=\sqrt{x^2+q^2}$ and $h=x/r$ (zero if $r=0$). Put $q'=\sqrt{q^2+y^2}$, $u=\sqrt{r^2+y^2}$. The tangent at $u^2$ gives
$$
 \sqrt{(x+y)^2+(q')^2}-r-hy
 \le (u-r)(1-hy/u)+y^2/(2u)\le3(q'-q).
$$
Indeed $|hy|\le u$, $u-r\le q'-q$ and $y^2=(q'-q)(q'+q)\le2u(q'-q)$; if $u=0$ the step is trivial. Telescope from zero. Since $h$ is known before the step, $\mathbb E[hy]=0$. This bounds $\mathbb E|M_{\tau_s}-M_s|$ by $3\mathbb E Q_s$.

Sum these expectations **before** using a realized allocation. In each physical chain $C$ the step sets $[s,b_s]$ are disjoint since $b_s<t$ for successive labels $s,t$. Consequently $\sum_{s\in C}Q_s^2\le Q^2$ simultaneously for all chains. For every feasible allocation in (3) [1], unit column sums and Cauchy–Schwarz give
$$
 \sum_s Q_s=\sum_C\sum_{s\in C}\lambda_{Cs}Q_s\le Q\sum_C\|\lambda_C\|_2.
$$
Minimize on this path. Since $|d_s|\le1$, the first term in the regret decomposition is at most $3\mathbb E\sum_s Q_s\le3\mathbb E[UB(S)Q]\le3m$. No future chain weight was used in a martingale cancellation.

For $p=B/(2T)$ publish only the first $B$ marked returns ordered by date then label, suppressing later successes even within the exhausting batch. Play expert two from the **next** decision on. This enforces the cap on every tape without inspecting losses for selection. Couple to the uncapped rule with the same marks and response choices through the action preceding exhaustion. All actions agree if $N=\sum_s X_s<B$. Since $\mathbb E N=B/2$ and $\operatorname{Var}(N)\le B/2$, Chebyshev gives $\Pr(N\ge B)\le2/B$, including equality. The comparator cancels, so the extra expected loss is at most $2T/B$. For $p=1$ publish everything; there is no cutoff cost and $Z_k=0$.

Finally form the finite game of complete deterministic public response maps against admissible joint tables, averaging the fixed publisher tape **inside** each entry. For each prior, presample choices at all nonexhausted records using the uncapped probabilities, independently of that tape, arbitrarily at null records. Before exhaustion the records coincide; afterwards the fallback is fixed. Since actions cannot affect a record, the mixture realizes the prior bound just proved. Finite minimax now gives one mixture for all tables in each case, without giving it the law or the graph. At $B=T$ printing everything permits any pooled policy, and a pooled learner can simulate any legal sharing policy from its seed and all past returns.

Conversely, deliver independent fair pairs $(1,0)$ or $(0,1)$ immediately. One chain costs $\sqrt T$; every policy has expected loss $T/2$. For $Z=\sum_s d_s$, the better fixed expert loses $(T-|Z|)/2$. Pairing gives $\mathbb E Z^2=T$, $\mathbb E Z^4=3T^2-2T$ and Hölder gives $(\mathbb E Z^2)^3\le(\mathbb E|Z|)^2\mathbb E Z^4$. Averaging proves the lower bound. $\square$

The proof is existential. It gives neither an efficient policy nor constant-factor adaptation to every graph. The random-order guarantee of Bernasconi et al. (Corollary 4.4) uses a random permutation not imposed by the cap.[12][13] See the [signed check and timing audit](../../experiments/square-confidence-transfer-audit.md#review-colt).

The order cannot in general be reached by a fixed score rule. On one admissible delivery schedule for each $T=n^6$ with $n$ a positive multiple of eight, four fixed loss tables force mean regret at least $T^{2/3}/256$ for every stationary nonincreasing response to the cumulative **reported** loss difference. Alternating runs punish a steep response; constant signs punish a flat one. This covers fixed exponential weights and the exact-loss leader with a fixed regularizer and consistent ties, not arbitrary pooled policies.[11][15] The [proof and scope](../../proofs/causal-proof-credit.md#one-clock-that-separates-the-proofs) also distinguish projected updates from cumulative scores.

### Sampling more than a square root of the reports

Take $B=\lfloor m^{3/2}\rfloor$, $p=B/(2T)$ and $K=\lceil(\log_2 T)/2\rceil$. The sampled policy above uses no private losses. Since $K\ge4$, its $3m$ delay cost is at most $2\sqrt{T(1+4K)}$. In particular its worst-case expected regret is at most
$$
 2\sqrt{T(1+4K)}+\tfrac12\sqrt{T(1-p)/p}+2T/B
 =O(T^{5/8})=o(T^{3/4}),
$$
using $B\ge m^{3/2}/2$ and $\log T=O(T^{1/4})$. The same numerical delay comparison holds for full pooling. The [separate variation estimate](../../proofs/pooled-variation.md#paying-once-per-scale) uses the greedy stopping idea in Zorin-Kranich's proof of Lépingle's inequality [14, Theorem 2.1, p. 13], not the theorem at exponent two. It bounds net displacements, not just elementary increments. Its bound $\mathbb E V^2\le1+4K$ also holds for the uncapped sampled record: in the stopping argument use $\mathbb E(M_{T+1}-M_1)^2\le1/4$ for the total expected segment energy. No variation bound is needed for the regret proof.

This is an existence result. It gives no efficient implementation; the converse below settles the order at this budget. Sampling a uniform fixed-size subset and retaining the constant conditional propensity argument would be invalid. [Proof audit and failed control](../../experiments/square-theorem-standalone-audit.md#review-colt).

## How many reports buy a better rate?

Write $v_B$ for the minimax expected regret in the same two-expert model with a hard cap of $B$ distinct public labels. In particular, the publisher is loss-blind: even its timing and silence cannot encode the values of private pairs. For integer $m\ge16$, $T=m^2$ and $0\le B\le T$ integer,

$$
 \frac{T}{320\sqrt{m+B}}\ \le\ \frac{T}{80\sqrt{16m+B}}\ \le\ v_B\ \le\ \frac{7T}{\sqrt{m+B}}.
$$

Thus at $B=\lfloor m^{3/2}\rfloor$ the rate is exactly $\Theta(T^{5/8})$. A budget sequence gives $o(T^{3/4})$ if and only if $B/m\to\infty$. The upper bound uses one randomized policy per parameter pair, not a response chosen after seeing the table.

**Proof.** Retain the uniform set of $m$ delayed labels in the randomized-routing lower bound. Change the hidden-sign bias to $\delta=1/(4\sqrt{16m+B})$. The losses and held set are independent, with the same conditional sign laws and binary encoding as before except for this bias. The choice is made before any learner coins. One order of unheld labels and $m$ singletons certify the physical cap on every table by (3) of Gatmiry and Schneider.[2] Publication changes information, not that graph.

The short-history calculation counts only assignments, so it still gives at least $T/5$ short decisions in expectation. Fix the table of deliveries and the entire exogenous tape **after** this count. They fix the route and the list of public labels, even with repeated publications or simultaneous arrivals. Replay the selected copy from the union of its own past labels and those public so far. The union has size $k\le16m+B$ when short. Old decisions, duplicate observations and the absence of publication supply no additional independent signs. This does not expose the current sign, even on an immediate delivery.

Conditional on the fixed metadata and tape, the hidden sign is still fair and these $k$ signs are independent given it. The second moment under fair signs of either likelihood ratio is $(1+\delta^2)^k\le e^{1/16}$. The two-way test (19) of Li and Li[9] thus bounds the chance of guessing correctly by $\sqrt{e^{1/16}/2}<3/4$. Compare throughout to the one expert favored by the hidden sign. Each short decision costs at least $\delta/4$ in conditional expectation, and every other decision costs at least zero. Averaging yields $T\delta/20$, also a lower bound against hindsight. Some fixed joint input attains at least this expectation over the learner's tape.

**Upper bound.** Put $R_B=T/\sqrt{m+B}$. For $0\le B<m$ ignore the channel: $\sqrt2 T^{3/4}\le2R_B$. For $m\le B<T$ take $p=B/(2T)$ in the sampled bound. Since $m+B\le2B$, $B\ge16$ and $B\le T$,
$$
 \tfrac12\sqrt{T(1-p)/p}\le T/\sqrt{2B}\le R_B,\qquad
 2T/B\le R_B,\qquad 3m\le3\sqrt2 R_B.
$$
Thus $(3\sqrt2+2)R_B$ suffices throughout this range. At $B=T$ full pooling costs at most $3m\le3\sqrt2 R_B$.

For comparison, with $L=\log_2 T$ we have $8\le L\le m$ and $1+4\lceil L/2\rceil\le3L$. On $m\le B\le T/L$ even the weaker numerical delay term is at most $2\sqrt{3TL}\le2\sqrt6 R_B$ since $m+B\le2T/L$. Both constants after adding the two sampling costs are below seven. Finally $16m+B\le16(m+B)$, and $R_B/T^{3/4}=(1+B/m)^{-1/2}$. This proves both directions of the threshold, including necessity along every subsequence with bounded $B/m$. At the stated floor $m+B$ is of order $m^{3/2}$, proving the matching $T^{5/8}$ order. $\square$

This recalibrates the selected-view test; it supplies neither a new testing inequality nor a guarantee for arbitrary encoders. BOLD's Theorem 1 uses outstanding feedback, not this budget.[10] Hold multiples of $m$ to $T$, returning others immediately: one immediate chain and $m$ singletons certify the cap, yet forced reuse gives $m$ lists of length $m$. Even before Jensen, summing square-root guarantees costs $m\sqrt m$ in place of order $m$ at $B=T-1$. This separates certificates, not regrets. A publications-only clock, efficient computation and adaptation to each graph remain outside the result. [Lower control](../../experiments/square-manuscript-source-concordance.md#review-colt) · [atom and stopping audit](../../experiments/sparse-public-stopped-innovations.md#review-colt). · [common proof and negative controls](../../proofs/public-clock-cut.md).

## Varying the physical cap

**Theorem.** Let $T\ge256$ be any integer, $2\sqrt T\le C\le T$ real and $0\le B\le T$ integral. Here $C$ is an absolute budget, not a factor multiplying $\sqrt T$. For each known triple let $V$ denote the minimax expected regret in the preceding hard-report model over fixed joint tables with $UB(S)\le C$. Put $q=T/C$, $L=T/\sqrt{q+B}$ and $h=\lfloor C/2\rfloor$. Then
$$
 \frac{C+L}{500}\le\max\left\{\frac h2,\frac{T}{80\sqrt{16T/h+B}}\right\}\le V\le 2(C+L).
$$
This is one policy per triple, not a policy given the table. The sharper square bounds above still apply.

**Two lower laws.** In each law hold $h$ labels to the end of round $T$, returning the rest immediately. One immediate chain and $h$ singletons cost at most $\sqrt{T-h}+h\le C$ on every realization. First hold the last $h$ labels. Use zeros elsewhere and the same fair choice of $(1,0)$ or $(0,1)$ throughout that suffix. No prediction sees this bit. The best expert pays zero, so even full sharing costs $h/2$ in expectation.

Separately choose a uniform $h$-subset. Let $n=\lfloor T/2\rfloor$, $D=16T/h$, $X_t$ indicate a held label and $A_t$ indicate a choice of copy with at most $D$ previous assignments. Fix the independent tape. Before assignment $t\le n$ the chance of a mark given earlier marks is at most $h/(T-t+1)\le2h/T$. The routing rule makes $A_t$ measurable there. Each long marked choice retires a distinct copy; charge more than $D$ disjoint earlier uses to it. Thus
$$
 (2h/T)\,\mathbb E\sum_{t\le n} A_t\ge\mathbb E\sum_{t\le n}X_t A_t
 \ge nh/T-n/D=15nh/(16T).
$$
The expected short count is at least $15n/32\ge T/5$. This count charges assignments, not copies of public reports.

Draw the earlier independent fair hidden sign and conditionally independent loss signs with bias $\delta=1/(4\sqrt{D+B})$. Once the delivery table and tape are fixed, public indices, including any silences, are fixed independently of values. Replaying a short decision needs at most $k\le D+B$ distinct earlier signs, counting overlap once. The second moment under fair signs is $(1+\delta^2)^k\le e^{1/16}$ for each likelihood ratio. Hence [9, (19)] bounds guessing success by $\sqrt{e^{1/16}/2}<3/4$. The current sign is fresh given the hidden one. Excess against the single favored expert costs at least $\delta/4$ on short decisions in expectation and is nonnegative on the others. Hindsight can only increase regret. Averaging gives $T\delta/20$, and some fixed input attains at least that much in expectation over the learner. Take the **maximum**, not the sum, of the two guarantees. Since $h\ge4C/9$, we have $D\le36q$, so $C\le9V/2$ and $L\le480V$.

**Upper bound.** If $B\le3q$, ignore reports and use the preceding free-copy bound $\sqrt{TC}=T/\sqrt q\le2L$. Otherwise use fresh copies and the public policy. The only physical input to its proof is the pathwise inequality $\sum_s Q_s\le UB(S)Q$, applied after stopping each fixed label. Thus $3m$ becomes $3C/2$ by $\mathbb E Q^2\le1/4$. This uses timed physical identities, not losses of unpublished pairs. At $B=T$ publish everything. For $3q<B<T$, use $p=B/(2T)$, so $B\ge4$. The other two costs satisfy
$$
 \tfrac12\sqrt{T(1-p)/p}+2T/B\le(1+1/\sqrt2)T/\sqrt B\le2L,
$$
since $(1+1/\sqrt2)\sqrt{4/3}<2$. Retain the hard cutoff even within the exhausting batch and the fixed publisher distribution inside each minimax payoff. No square padding, efficient implementation or guarantee for loss-dependent encoders is implied. $\square$

The two terms coincide when $q+B=q^2$. For large physical budgets additional sharing therefore stops changing the order well before every report is public. This extends the parameter range of the selected-view argument, not the testing inequality, fractional program [1] or BOLD router [10].

## What is inherited from packing and coloring?

There is a close precedent for the adversary. In Figure 2 of Mellou, Molinaro and Zhou, $k^2$ jobs of size $1/k$ arrive together, filling $k$ bins in the illustration. One job per bin stays for a long time, whereas the offline packing groups those jobs together.[7]
In our setting there is no capacity limit on a chain's **total** use. The rule can also open more than $m$ chains. Choosing an earlier label to keep after observing the whole assignment could change the very decisions that filled its chain. Choosing only the label that completes a chain of size $m$ avoids both problems.

The randomized construction in their Appendix D, Lemma 9, uses independent long jobs; Appendix A, (5), conditions on the assignment made before any departures.[7]
That conditioning fails after sequential release: reusing a chain tells us its previous label was not held. But the idea still gives the **order** of our bound. Independently mark each label before play with probability $1/m$, holding it to $T$ if marked and delivering it immediately otherwise. Write $X_t$ for the mark and $H_t$ for the rank of label $t$ within its chain. Only $H_t$'s independence of its own $X_t$ is needed. Each mark ends a distinct chain, so

$$
 \sum_t X_t H_t\le T,\qquad
 \mathbb E\sum_{D\in P}|D|^2=2\mathbb E\sum_t H_t-T\le(2m-1)T.
$$

The part of an independent uniform label has expected size at most $2m-1$. Charging each label the inverse square root of its part size and using Jensen's inequality gives $\mathbb E F\ge T/\sqrt{2m-1}$. Meanwhile $\mathbb E I\le 2m$ by the same offline partition as before. Thus some table has ratio at least $T^{1/4}/(2\sqrt2)$. This adaptation uses a different cost from total bin usage time, also the objective in Ren et al., Theorem 1, and Azar and Vainstein, Theorem 4.3.[4][5]
With one unit of demand per label, total busy time is independent of how the labels are partitioned.

Nor does the number of colors in online interval coloring (Epstein and Levy, Theorem 5) specify the cost.[3]
For example, deliver only the multiples of $m$ at $T$, all other labels immediately. Reusing the current chain until it is blocked produces $m$ equal parts. The $m$ multiples conflict at $T$, so this is color-optimal. But the same number of colors suffices to put the first $m-1$ multiples alone and everything else together, cutting the cost from $m\sqrt m$ to less than $2m$. The preference for uneven sizes resembles minimum entropy coloring (Cardinal, Fiorini and Joret, Lemmas 1–2), but that objective uses Shannon entropy of color masses.[6]

[Comparison proofs and the limit of the random argument](../../proofs/hidden-departure-priority.md) · [Proof audit and boundary cases](../../proofs/chain-retirement.md) · [What aggregate delay measures miss](equal-delay.md)

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[3] https://math.haifa.ac.il/lea/cibbsr.pdf
[4] https://nbjl.nankai.edu.cn/_upload/article/files/b8/df/788a01c9442a8597ae8379cb37f1/4e6e6970-d0e9-4a7e-bd5a-adb7440f5b00.pdf
[5] http://library.usc.edu.ph/ACM/SPAA%202017/pdfs/p77.pdf
[6] https://gjoret.be/papers/entropy-coloring.pdf
[7] https://arxiv.org/pdf/2408.13178v1
[8] https://arxiv.org/pdf/1306.0686v2
[9] https://arxiv.org/pdf/2612.33697v1
[10] https://proceedings.mlr.press/v28/joulani13.pdf
[11] https://www.kentquanrud.com/papers/delayed_learning.pdf
[12] https://arxiv.org/pdf/2510.02820v1
[13] https://raw.githubusercontent.com/mlresearch/v267/main/assets/bernasconi25b/bernasconi25b.pdf
[14] https://arxiv.org/pdf/2404.17197v1
[15] https://proceedings.mlr.press/v195/hoeven23a/hoeven23a.pdf

## Main manuscript

Read the [stand-alone theorem and proof](main-proof.md) for the cap result and its square corollary. The longer development above retains the failed reductions and alternative bounds. The cap proof needs neither the partition objective nor the variation estimate.
