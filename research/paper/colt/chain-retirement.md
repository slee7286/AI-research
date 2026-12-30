# When a feedback chain becomes unavailable

Suppose a learner assigns each round to a copy of an immediate-feedback algorithm. A copy can be reused only after its most recent report arrives. If each copy has a regret guarantee proportional to the square root of its number of rounds, adding the guarantees against the same expert gives a bound proportional to

$$ F(P)=\sum_{D\in P}\sqrt{|D|}, $$

where $P$ partitions rounds into the copies' histories. Can a clever rule for reusing copies keep this sum small whenever a good partition exists? With no advance notice of delays the answer is negative, even if the rule knows the horizon and sees exactly which reports are missing. Consider two experts, binary losses, an unknown fixed table, $T=m^2$ and physical chain cost $UB(S)\le2m$. Arrival labels are public; routing and publication are loss-blind. If at most $B$ distinct returned loss pairs can be made public per run, minimax expected regret is of order $T/\sqrt{m+B}$ uniformly from isolation to full sharing. Thus random routing alone cannot improve the $T^{3/4}$ order, pooling achieves order $\sqrt T$, and improving on isolation by a vanishing factor requires and suffices that $B/\sqrt T$ diverge. Our upper guarantee is existential.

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
 \le\tfrac12\left(\sum_{j=1}^n j^{-1/2}-1\right)\le\sqrt n,
$$

since $F_n\ge|D_n|$ and $F_0=1$. Each list depends only on the fixed delivery table. Against the same global best expert the bound can only improve. Summing over lists and applying Cauchy–Schwarz gives $\sqrt{TW}\le\sqrt{T\,UB(S)}\le\sqrt 2\,T^{3/4}$. $\square$

This upper rate follows directly from BOLD Theorem 1 with a square-root base bound and the pending-set substitution in the graph dual.[10][2]
The comparison is about the cost of restricting information, not a new router. Neither competitiveness with the best partition nor a lower bound for every graph follows. See the [direct fractional check, timing cases and attribution](../../proofs/pending-width.md).

## Pooling the reports

What if we remove the routing restriction, but still withhold the delay schedule? At each decision the learner may now use **all** previously delivered loss pairs with their labels and arrival times. This does not make the graph or its fractional optimizer available at the outset.[2]

**Theorem.** For each integer $m\ge16$, $T=m^2$, there is a single randomized pooled policy with expected regret at most $3\sqrt T$ on every oblivious table of binary loss pairs and deliveries satisfying $UB(S)\le2\sqrt T$. The expectation on each table is over the policy alone. The minimax expected regret is at least $\sqrt T/(2\sqrt3)$.

**Proof.** Start with an arbitrary joint law on such tables. Put $I=1$ if expert one wins or ties in hindsight, zero otherwise. Let $M_t$ be its conditional expectation given all report batches through $t-1$, including empty batches. This martingale ends at $M_{T+1}=I$. Respond to the law by choosing expert one with probability $M_t$. Write $d_s=\ell_{s1}-\ell_{s2}$ and $\tau_s=b_s+1$. Then

$$
 \mathbb E R_T=\mathbb E\sum_s d_s(M_s-I)
 =\mathbb E\sum_s d_s(M_s-M_{\tau_s})
 \le\mathbb E\sum_s |M_s-M_{\tau_s}|.
$$

Indeed the reports do not depend on our actions. For each $k$, $d_s1_{\{b_s=k\}}$ is known after batch $k$, so multiplying it by $M_{k+1}$ in place of $I$ preserves expectation. Sum over delivery dates. No independence of losses and delays was assumed.

Write $D_k=M_{k+1}-M_k$. For each **fixed** label $s$, whether $s\le k\le b_s$ is known before batch $k$: the label has started but has not returned through $k-1$. Thus $1_{\{s\le k\le b_s\}}D_k$ are martingale differences with sum $M_{\tau_s}-M_s$. Even an immediate report contributes one step. Define
$$
 Q_s^2=\sum_{k=s}^{b_s}D_k^2,\qquad Q^2=\sum_{k=1}^T D_k^2.
$$

We use an elementary form of the martingale square-function inequality. For a bounded martingale starting at zero, the expected absolute terminal value is at most three times the expected square root of its sum of squared increments. Indeed, just before increment $y$ let $x$ be the current value, $q$ the square root of the sum so far, $r=\sqrt{x^2+q^2}$ and $h=x/r$ (zero at $r=0$). Set $q'=\sqrt{q^2+y^2}$ and $u=\sqrt{r^2+y^2}$. The tangent bound at $u^2$ gives
$$
 \sqrt{(x+y)^2+(q')^2}-r-hy
 \le (u-r)(1-hy/u)+y^2/(2u)\le3(q'-q).
$$
Here $|hy|\le u$, $u-r\le q'-q$ and $y^2=(q'-q)(q'+q)\le2u(q'-q)$; the all-zero case is immediate. Telescope and take expectations: the multiplier $h$ is known before the step, so the terms $hy$ have mean zero.

Apply this estimate to each label separately, giving $\mathbb E R_T\le3\mathbb E\sum_s Q_s$. **Only now** choose an allocation on the realized graph. In a chain $C$ the step sets $[s,b_s]$ are disjoint since $b_s<t$ for successive $s,t$. Hence $\sum_{s\in C} Q_s^2\le Q^2$ for every chain simultaneously. By the unit column sums in (3) [1] and Cauchy–Schwarz,
$$
 \sum_s Q_s=\sum_C\sum_{s\in C}\lambda_{Cs}Q_s\le Q\sum_C\|\lambda_C\|_2.
$$
Minimizing pathwise gives $\sum_s Q_s\le UB(S)Q\le2\sqrt T Q$. Orthogonality gives $\mathbb E Q^2=\operatorname{Var}(I)\le1/4$, proving the response bound. Pre-sample its choices at every timed record to get a mixture of complete causal maps. The pure maps and admissible tables are finite, so finite minimax gives one mixture for all tables, without supplying the law to that policy.

Conversely, deliver independent fair pairs $(1,0)$ or $(0,1)$ immediately. One chain costs $\sqrt T$; every policy has expected loss $T/2$. For $Z=\sum_s d_s$, the better fixed expert loses $(T-|Z|)/2$. Pairing gives $\mathbb E Z^2=T$, $\mathbb E Z^4=3T^2-2T$ and Hölder gives $(\mathbb E Z^2)^3\le(\mathbb E|Z|)^2\mathbb E Z^4$. Averaging proves the lower bound. $\square$

The proof is existential. It gives neither an efficient policy nor constant-factor adaptation to every graph. The random-order guarantee of Bernasconi et al. (Corollary 4.4) uses a random permutation not imposed by the cap.[12][13] See the [signed check and timing audit](../../experiments/square-confidence-transfer-audit.md#review-colt).

The order cannot in general be reached by a fixed score rule. On one admissible delivery schedule for each $T=n^6$ with $n$ a positive multiple of eight, four fixed loss tables force mean regret at least $T^{2/3}/256$ for every stationary nonincreasing response to the cumulative **reported** loss difference. Alternating runs punish a steep response; constant signs punish a flat one. This covers fixed exponential weights and the exact-loss leader with a fixed regularizer and consistent ties, not arbitrary pooled policies.[11][15] The [proof and scope](../../proofs/causal-proof-credit.md#one-clock-that-separates-the-proofs) also distinguish projected updates from cumulative scores.

### A variation estimate for the sampling comparison

We retain a weaker pathwise estimate for the budget argument below. Put $K=\lceil (\log_2 T)/2\rceil$. Use the same $M_t,\tau_s$ as above for now; the sampling argument will change the information in $M_t$.

The best fractional allocation can depend on the future. To avoid sampling the martingale along such a choice, let $V^2$ be the maximum of $\sum_i(M_{v_i}-M_{u_i})^2$ over disjoint integer intervals $(u_i,v_i]$ in the index range from 1 to $T+1$. In a chain, $s<t$ implies $\tau_s\le t$; touching intervals are disjoint in this convention. For $a_s=|M_s-M_{\tau_s}|$ each chain thus has $\|a_C\|_2\le V$. Unit column sums and Cauchy–Schwarz give, on every path,

$$
 \sum_s a_s=\sum_C\langle\lambda_C,a_C\rangle
 \le V\sum_C\|\lambda_C\|_2,
 \qquad \sum_s a_s\le V\,UB(S)\le 2\sqrt T V,
$$

where the inner product restricts both vectors to $C$ and the second inequality uses an optimal allocation.

For the variation estimate we use the greedy stopping idea in the proof of Lépingle's inequality (Zorin-Kranich, Theorem 2.1, p. 13), not an endpoint invocation of the theorem.[14]
Starting at 1, reset whenever the distance from the last reset value first reaches or exceeds $r>0$. If $N_r$ counts resets after the start, then $r^2\mathbb E N_r\le\mathbb E(I-M_1)^2\le1/4$. Indeed the increments between these stopping times, finished and padded at $T+1$, are orthogonal: membership of step $k$ to $k+1$ in a segment is known at $k$, so cross terms vanish by conditioning. Include the unfinished segment in the sum of squares, but not in the count.

Any $(u,v]$ of displacement greater than $2r$ contains a reset, or both values would be within $r$ of the same anchor. Disjoint intervals cannot use the same reset. Group displacements in $(2^{-j-1},2^{-j}]$ for $0\le j<K$ and bound the remaining at most $T$ displacements by $2^{-K}$. Simultaneously for all partitions,

$$
 V^2\le T4^{-K}+\sum_{j=0}^{K-1}4^{-j}N_{2^{-j-2}},\qquad \mathbb E V^2\le 1+4K.
$$

Thus $\mathbb E V\le\sqrt{1+4K}$. This [variation argument](../../proofs/pooled-variation.md#reverse-audit) charges squared **net** displacements over arbitrary intervals, unlike the sum of elementary squared increments in the sharp pooled proof.

### Sampling more than a square root of the reports

Keep the hard publication budget of the sparse-sharing model, but raise it to $B=\lfloor m^{3/2}\rfloor$ distinct labels. There is now a policy with worst-case expected regret at most
$$
 2\sqrt{T(1+4K)}+\tfrac12\sqrt{T(1-p)/p}+2T/B,\qquad p=B/(2T),
$$
which is $O(T^{5/8})=o(T^{3/4})$. The cap on the **full** graph is unchanged. A fresh copy at each decision suffices: no private losses are needed. The key is to charge the delays on the full graph and the cost of sampling to the innovations of a single posterior.

**Proof.** First ignore the hard budget. Mark each label $s$ by an independent Bernoulli $X_s$ of parameter $p$, independent of the table and of prediction coins. Publish marked pairs at the end of their delivery round for use at the next decision. Predict without looking at marks of unreturned labels, even if the entire tape is available. Keep the arrival metadata, so on delivery the presence or absence of a publication reveals the mark. Extend the record through batch $T$ just for analysis.

Under any joint law on allowed tables let $M_t$ now be the conditional mean of the same hindsight indicator given this smaller public history through $t-1$. Respond as before. Given the table and previously revealed marks, $X_s$ is fresh at prediction $s$. Moreover $X_s d_s1_{\{b_s=k\}}$ is observable after batch $k$ even if $X_s=0$. Conditioning first before prediction and then, separately, on the public record after each possible delivery gives
$$
 p\,\mathbb E R_T=\mathbb E\sum_s X_s d_s(M_s-I)
 =\mathbb E\sum_s X_s d_s(M_s-M_{\tau_s}).
$$
It would be wrong to require $M_{T+1}=I$ now. Write $D_k=M_{k+1}-M_k$. Orthogonality and conditional Jensen give $\mathbb E\sum_k D_k^2=\mathbb E(M_{T+1}-M_1)^2\le\mathbb E(I-M_1)^2\le 1/4$. Thus the same reset proof gives $\mathbb E V^2\le1+4K$.

Put $Z_k=\sum_{s:b_s=k}(p-X_s)d_s$. Center the marks in the last display. The terms against $M_s$ cancel in expectation by freshness. Against $M_{k+1}$ only $D_k$ remains: given the table and the flags from strictly earlier batches, $M_k$ is fixed and $Z_k$ has mean zero. Consequently
$$
 \mathbb E R_T=\mathbb E\sum_s d_s(M_s-M_{\tau_s})+p^{-1}\mathbb E\sum_k Z_k D_k.
$$
On each path the first sum is bounded by $V\,UB(S)$, using the physical intervals exactly as above. For the second sum, condition only on the table: even if deliveries concentrate in one batch, distinct centered marks have zero cross moments. Hence $\mathbb E\sum_k Z_k^2\le p(1-p)T$. Cauchy–Schwarz over times and outcomes gives the second term in the bound. We did not assume independence of the batch and the **new** posterior.

Publish just the first $B$ marked returns in delivery order, breaking ties by label. Switch permanently to expert two once the budget is filled. With the same coins and prediction randomness, actions agree with the ideal policy if $\sum_s X_s<B$. The sum has mean $B/2$ and variance at most $B/2$, so the exceptional probability is at most $2/B$ by Chebyshev. There the comparator cancels and the extra cost is at most $T$. This enforces the cap on every run without conditioning the sampling law. Selection, stopping and routing are loss-blind.

Finally fix this randomized publisher and integrate over its tape in the finite game of pure public response maps versus tables. For every law we exhibited a mixture of such maps independent of the tape, using only its public effects. Finite minimax produces a single mixture for all tables. $\square$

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

**Upper bound.** Put $R_B=T/\sqrt{m+B}$ and $L=\log_2 T$; $8\le L\le m$. Below $m$ use isolation at cost at most $2R_B$. From $m$ through $T/L$ use the preceding sampled estimate with $p=B/(2T)$. The variation term is at most $2\sqrt{3TL}\le2\sqrt6 R_B$ since $1+4\lceil L/2\rceil\le3L$. The variance and overflow terms are each at most $R_B$ for $B\ge m\ge16$, by $m+B\le2B$. At $B=T$ publish everything and use the pooled policy at cost at most $3m$.

It remains to handle $T/L<B<T$. We show the upper bound
$$
 3m+\tfrac12\sqrt{T(1-p)/p}+2T/B.
$$
The first term is at most $3\sqrt2 R_B$, so both comparisons fit the stated constant. Choose a new copy every time. Fix the independent marks and the rule for exposing them **in distribution**, before introducing any prior: each $X_s$ is Bernoulli with parameter $p$, independent of the table and prediction coins, unused until delivery. First analyze printing all marked arrivals, ordered by label within each batch. The actual publisher stops at the $B$th printed pair.

Use the preceding sign convention $d_s=\ell_{s1}-\ell_{s2}$, $I=1_{\{\sum_s d_s\le0\}}$. Under any supported joint law let $M_t$ be the posterior mean of $I$ on the uncapped public record before action $t$ and play expert one with that probability. This record contains the timed sets $A_k=\{s:b_s=k\}$, including empties, and the labeled printed pairs for $k<t$. Assignments are deterministic. On an atom with returned union $A$ and printed union $J$, each compatible table has weight equal to its prior mass times $p^{|J|}(1-p)^{|A|-|J|}$; compatibility checks the exact arrivals and just the printed values. Unreturned marks and unprinted losses are not observed. The record extends through $T$ for analysis, but $M_{T+1}$ need not equal $I$.

Write $D_k=M_{k+1}-M_k$ and $Z_k=\sum_{s\in A_k}(1-X_s/p)d_s$, here normalizing the innovation by $p$. Then the uncapped expected regret is
$$
 \mathbb E\sum_s d_s(M_s-I)
 =\mathbb E\sum_s (X_s/p)d_s(M_s-M_{b_s+1})
 =\mathbb E\sum_s d_s(M_s-M_{b_s+1})+\mathbb E\sum_k D_k Z_k.
$$
The mark is fresh at prediction given the table and earlier delivered marks. On each return slice $X_sd_s1_{\{b_s=k\}}$ is observable after batch $k$, permitting projection of $I$. Subtract the centered term against $M_s$ by freshness and against $M_k$ by conditioning on the table and strictly earlier marks. Do **not** cancel it against $M_{k+1}$. Under this last conditioning the centered factors within a batch have zero cross moments and each has variance $(1-p)/p$. Consequently $\mathbb E\sum_k Z_k^2\le T(1-p)/p$. Orthogonality and conditional Jensen give $\mathbb E Q^2=\mathbb E\sum_k D_k^2\le\operatorname{Var}(I)\le1/4$. Cauchy–Schwarz on rounds and outcomes gives the displayed variance cost.

The remaining charge uses the physical clock, not publication times. Even for an unprinted label $s$, before batch $k$ the event $s\le k\le b_s$ means precisely that $s$ has started and has not appeared in earlier physical batches. Thus the pooled square-function proof applies to this **smaller** filtration: for each fixed label, bound the expected absolute displacement by $3\mathbb E Q_s$ with $Q_s^2=\sum_{k=s}^{b_s}D_k^2$. Only now use a realized fractional optimizer. The step sets are disjoint on each chain, so $\sum_s Q_s\le UB(S)Q$ pathwise by row Cauchy–Schwarz and unit column sums. The expected charge is at most $3(2m)/2$. A future chain weight never multiplies a centered transform.

Couple the two processes on the same tape and response choices until exhaustion. The exhausting action precedes the batch; suppress later successes even within that batch and play expert two from the next action on. Every seed respects the cap, without loss-dependent silence. As above the additional cost is at most $T\Pr(\sum X_s\ge B)\le2T/B$, including equality. Fix this route and publisher and average that tape **inside** each payoff of a finite game of complete public response maps against legal tables. For each prior, presample the responses at all nonexhausted records independently of the publisher tape, arbitrarily at null records; records are action-independent. The resulting mixture meets the bound in prior expectation. Finite minimax gives one mixture against every table. This proves the upper bound. The lower bound precludes little-o on any subsequence with bounded $B/m$. $\square$

This recalibrates the selected-view test; it supplies neither a new testing inequality nor a guarantee for arbitrary encoders. BOLD's Theorem 1 uses outstanding feedback, not this budget.[10] Hold multiples of $m$ to $T$, returning others immediately: one immediate chain and $m$ singletons certify the cap, yet forced reuse gives $m$ lists of length $m$. Even before Jensen, summing square-root guarantees costs $m\sqrt m$ in place of order $m$ at $B=T-1$. This separates certificates, not regrets. A publications-only clock, efficient computation and adaptation to each graph remain outside the result. [Lower control](../../experiments/square-manuscript-source-concordance.md#review-colt) · [atom and stopping audit](../../experiments/sparse-public-stopped-innovations.md#review-colt).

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
[14] https://arxiv.org/pdf/2404.17197
[15] https://proceedings.mlr.press/v195/hoeven23a/hoeven23a.pdf
