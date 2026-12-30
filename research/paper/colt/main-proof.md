# How many returned reports must be shared?

Sharing can compensate for a short private history. It cannot reveal a loss before it arrives. We separate these two costs using the same physical graph for measuring delay regardless of what the learner publishes.

**Information and benchmark.** Before play the adversary fixes a joint table of pairs $\ell_s\in\{0,1\}^2$ and dates $b_s\in\{s,\ldots,T\}$. Dates and losses may be related. The table is unknown. The pair from $s$ arrives, labeled, at the **end** of round $b_s$, with no earlier feedback. All see the timed batches $J_k=\{s:b_s=k\}$, including empty batches, through $k=t-1$ before decision $t$. An immediate return is still too late for its own decision.

Assign $t$ irrevocably to a new copy or to one whose last report has returned; opening a copy is allowed even when one is free. Each pair goes to its issuer. A publisher may make already returned labeled pairs public, at most $B$ distinct labels over the whole run on **every** tape. Repeats cost no new label. Routing and the publication schedule (indices, order, times, repeats and silence) use only time, available arrival metadata, assignments and input-independent randomness, not values or predictions. Copies may share this exogenous tape. The selected copy uses only the tape, its own past returned pairs and the public record (timing, assignments including the current one, and publications to date). Neither actions, shared state nor a tape cursor may relay other private information. Play an expert or a mixture, with linear loss; sampling gives the same expectation. Actions do not affect reports. Regret $R_T$ subtracts $\min_{i=1,2}\sum_s\ell_{si}$ from cumulative loss, once for the whole table.

The physical graph has $S_t=\{s:b_s<t\}$, even for unpublished values. Write $\mathcal D$ for its maximal chains: increasing sequences maximal under insertion with $b_s<t$ for every earlier and later pair $s,t$ in the sequence. Use Gatmiry and Schneider (arXiv:2407.00571v1, §3.2, (3), p. 5):
$$
 UB(S)=\min_{\lambda\ge0}\sum_{D\in\mathcal D}\|\lambda_D\|_2,
 \qquad \sum_D\lambda_{Ds}=1,\qquad \lambda_{Ds}=0\ \text{if }s\notin D.
$$
Every singleton extends to a maximal chain, so the feasible set is nonempty and compact. Summing the rows gives the all-ones vector, hence $UB(S)\ge\sqrt T$. Their Algorithm 1 (p. 6) takes the graph and an allocation as input. Here neither is supplied.

**Communication versus observation.** Van der Hoeven, Hadiji and van Erven ([v2](https://arxiv.org/pdf/2102.07521v2), pp. 2, 5, 10, 24, 26–27) also compare to one fixed decision. In their Theorem 7 the active node receives the current gradient before coding it. Setting the gradient to the difference of expert losses matches the comparator, not that observation. Even with $B=T$, an empty first batch can conceal either difference 0 or 1. And even granting stale updates, some tables with $UB(S)\le2\sqrt T$ give their square-root lag charge order $T^{5/8}$ rather than $\sqrt T$. The [two obstructions](../../proofs/joint-communication.md) concern direct specialization, not the algorithm's actual regret or all network methods.

**Partitioning the comparison does not partition the play.** In the same work (pp. 10–11, Appendix C, Lemma 19 and Theorems 9 and 20), all subgraphs containing the active node contribute to the prediction. Only the comparator is restricted to a disjoint cover. The missing first observation still obstructs a shared component. Even granting stale exact inputs and free local reuse, the [partition calculation](../../proofs/subgraph-aggregation.md) gives tables at $T=m^2$, $C=2m$, $B=T/8$ where the sum of root lag charges is of order at least $T^{3/4}$ in expectation for the winning endpoint, against a target of order $\sqrt T$. This prices unavailable cross-issuer inputs, not the learners' realized regret.

**Theorem (uniform physical cap).** For each known integer $T\ge256$, real $2\sqrt T\le C\le T$ and integer $0\le B\le T$, let $V=V(T,C,B)$ be the infimum over legal policies of the maximum, over fixed tables satisfying $UB(S)\le C$, of $\mathbb E R_T$ over the policy's coins. Put
$$
 h=\lfloor C/2\rfloor,\qquad q=T/C,\qquad L=T/\sqrt{q+B}.
$$
Then
$$
 \frac{C+L}{500}\ \le\ \max\left\{\frac h2,\frac{T}{80\sqrt{16T/h+B}}\right\}
 \ \le\ V\ \le\ 2(C+L).
$$
The upper guarantee is attained by a single policy for each triple. The terms cross at $q+B=q^2$: beyond this point the physical delay alone determines the order.

**Proof: two different lower laws.** In each law hold $h$ labels until the end of $T$ and return the rest immediately. Put weight one on all unheld labels in a row extending their chain, and for each held label put one unit in its column in any row containing it. If rows coincide add the contributions. By the triangle inequality this costs at most $\sqrt{T-h}+h\le C$ on every realization, even if $T$ is held.

First hold the last $h$ labels. Give the earlier labels zero pairs and repeat one fair choice of $(1,0)$ or $(0,1)$ throughout the suffix. Even the last action misses this bit. Hindsight pays zero, giving expected regret $h/2$ even with full sharing.

For the second law choose a uniform $h$-subset. We credit Mellou, Molinaro and Zhou (arXiv:2408.13178v1, Appendix D, Lemma 9, PDF p. 26) for the hidden-duration idea, not this fixed-size law or the selection bound. Here the assignments are sequential: a copy's reuse already discloses that its previous report was not held. We count decisions at the moment of selection.

Fix the learner's tape. Put $n=\lfloor T/2\rfloor$, $d=16T/h$, let $U_t$ indicate a held label, and let $A_t$ indicate that the selected copy has at most $d$ previous assignments. For $t\le n$, $A_t$ is determined by earlier hold indicators, **before** seeing $U_t$. Given these indicators the hold probability is $(h-\sum_{s<t}U_s)/(T-t+1)\le 2h/T$. Each held decision with $A_t=0$ retires a different copy and uses up more than $d$ disjoint earlier assignments. Hence
$$
 \frac{2h}{T}\,\mathbb E\sum_{t\le n} A_t
 \ \ge\ \mathbb E\sum_{t\le n}U_t A_t
 \ \ge\ \frac{nh}{T}-\frac nd=\frac{15nh}{16T}.
$$
Thus there are at least $15n/32\ge15(T-1)/64\ge T/5$ short decisions in expectation. Public observations are not charged in this retirement count. They enter the following test separately.

Independently of the holds take a fair sign $H$ and, given $H$, independent signs $g_s$ with mean $\delta H$, where $\delta=1/(4\sqrt{d+B})$. Give losses $((1+g_s)/2,(1-g_s)/2)$. This entire law is chosen before learner coins. Now fix the delivery dates and tape, not the losses. They fix the assignment and publication indices, including all silences. Replay the selected copy from its own earlier labels and all labels published so far: earlier local actions can be reconstructed from prefixes of this record and the tape. Repetitions and overlap reveal the same sign. On a short decision the union contains $k\le d+B$ distinct earlier signs, with $H$ still fair before seeing their values.

Apply the single-decision test of Li and Li (arXiv:2612.33697v1, Appendix D.1, (19) and “Two experts”, p. 22; gains $1-\ell$). For completeness, against independent fair signs the two likelihoods are $\Lambda_a=\prod_{i=1}^k(1+a\delta g_{s_i})$, $a=\pm1$. Their second moments are $(1+\delta^2)^k$. Any guess of $H$ therefore succeeds with probability at most
$$
 \tfrac12\mathbb E_0\max_a\Lambda_a
 \le \tfrac12\sqrt{\mathbb E_0\sum_a\Lambda_a^2}
 \le \sqrt{e^{1/16}/2}<3/4,
$$
using $e^x\le1/(1-x)$ for $0\le x<1$. This is an average over values, not a bound on every posterior. Guess $+1$ by playing expert two and $-1$ by playing one (sample a mixture for this comparison). Given $H$ the current sign is fresh, so a mistake costs $\delta$ in expectation relative to the **one** expert favored by $H$, and a correct guess costs zero. Long decisions also have nonnegative expected excess. Hindsight can only increase regret. Thus the second law gives at least $T\delta/20$ after averaging over dates and tape.

Each law works against all policies, so for each policy a fixed input in its support achieves at least its bound in expectation over the tape. Take the maximum $K$ of the two bounds, not their sum. Since $h\ge C/2-1\ge4C/9$, we have $d\le36q$, $C\le9K/2$ and $L\le480K$. This proves the lower inequalities.

**Upper bound without publication.** Let $P_t=\{t\}\cup\{s<t:b_s\ge t\}$ and $W=\max_t|P_t|$. If $r<s$ belong to $P_t$, then $b_r\ge t\ge s$, so each chain meets this antichain at most once. For every feasible allocation,
$$
 |P_t|=\sum_D\sum_{s\in P_t}\lambda_{Ds}\le\sum_D\|\lambda_D\|_2,
 \qquad W\le UB(S).
$$
Use BOLD with constant context and first-created free copy, creating only if all are busy, forwarding each return to its issuer after prediction. This is the reduction of Joulani, György and Szepesvári (ICML 2013, vol. 28, Algorithm 1 and Theorem 1, PDF pp. 4–5), with rewards $1-\ell$, fixed delays $b_s-s$ and the delay-determined lists of proof note 2. Busy copies correspond bijectively to pending earlier labels: each assignment adds one and the batch frees exactly its issuers. Thus the number created through $t$ is the maximum of the previous count and $|P_t|$, starting at zero. The final count is $W$, one plus the running peak of outstanding feedback, not a public-report budget.

On use $j$ of a copy let $z_j$ be that round's first minus second loss, $a_j=\sum_{i\le j}z_i$, $a_0=0$, $F_j=\sqrt{a_j^2+j+1}$. Play one with probability $(1-a_{j-1}/F_{j-1})/2$. All earlier pairs have returned; the last update may be purely for analysis. Concavity of the square root gives
$$
 F_j-F_{j-1}\le\frac{a_{j-1}z_j}{F_{j-1}}+\frac{1+z_j^2}{2F_{j-1}}
 \le\frac{a_{j-1}z_j}{F_{j-1}}+j^{-1/2}.
$$
Subtracting the better local total from expected loss cancels the pair midpoints. For a list of length $r\ge1$ this gives
$$
 \frac12\left(|a_r|-\sum_{j=1}^r\frac{a_{j-1}z_j}{F_{j-1}}\right)
 \le\frac12\left(F_0+\sum_{j=1}^r j^{-1/2}\right)\le\sqrt r,
$$
since $F_r\ge|a_r|$, the initial term is **plus** $F_0=1$, and the sum is at most $1+\int_1^r x^{-1/2}dx=2\sqrt r-1$. Against the same global expert on all lists the regret is no larger. Summing and applying Cauchy–Schwarz gives $\sqrt{TW}\le\sqrt{TC}$. This is the square-root base case of the BOLD bound, not a new allocation rule.

**Upper bound using public returns.** Use a fresh copy each time. For $B>0$ we prove the bound
$$
 \frac{3C}{2}+\frac12\sqrt{T(1-p)/p}+\frac{2T}{B},\qquad p=B/(2T),
 \tag{1}
$$
and for $B=T$ also $3C/2$ by taking $p=1$ with no cutoff. Fix the publisher law first: independent Bernoulli flags $X_s$ of parameter $p$, independent of the table and response coins. Initially ignore the budget and print each flagged pair on return.

Take any prior on admissible joint tables. Let $\mathcal F_t$ be the public record before $t$ in this uncapped experiment: all $J_k$ and labeled prints for $k<t$, including absences. Assignments are deterministic. Include batch $T$ for analysis. For $p<1$ a record with $a$ returned labels and $j$ prints weights each compatible table by its prior mass times $p^j(1-p)^{a-j}$: match dates so far and only printed values. No future flags, private values or response coins enter. For $p=1$ all returned values are public.

Write $g_s=\ell_{s1}-\ell_{s2}$, $I=1_{\{\sum_s g_s\le0\}}$, $M_t=\mathbb E[I\mid\mathcal F_t]$, $D_k=M_{k+1}-M_k$ and $Q^2=\sum_{k=1}^T D_k^2$. Respond to this prior by playing one with probability $M_t$. As $\mathbb E[D_k\mid\mathcal F_k]=0$, distinct increments are orthogonal. Conditional Jensen gives
$$
 \mathbb E Q^2=\mathbb E(M_{T+1}-M_1)^2\le\operatorname{Var}(I)\le1/4.
$$
We need not have $M_{T+1}=I$.

**What the unprinted pairs cost.** Put $\tau_s=b_s+1$ and $Z_k=\sum_{s\in J_k}(1-X_s/p)g_s$. Then
$$
 \mathbb E R_T=\mathbb E\sum_s g_s(M_s-I)
 =\mathbb E\sum_s g_s(M_s-M_{\tau_s})+\mathbb E\sum_k Z_kD_k. \tag{2}
$$
Indeed, after subtracting the first term on the right, the residual is $\mathbb E\sum_k\sum_{s\in J_k}g_s(M_{k+1}-I)$. For each $s,k$, $1_{\{b_s=k\}}X_sg_s$ is $\mathcal F_{k+1}$-measurable, zero for an unprinted return. Its product with $M_{k+1}-I$ has mean zero. Subtracting these products divided by $p$ leaves $\mathbb E\sum_k Z_k(M_{k+1}-I)$.

Now condition instead on the entire table and flags delivered strictly before batch $k$. This fixes $M_k,I,J_k$, while batch flags are independent and fresh. Thus $Z_k(M_k-I)$ has mean zero, giving the **plus** sign in (2). We cannot cancel against $M_{k+1}$, nor assert a posterior martingale under this enlarged conditioning. The same freshness kills cross terms within a batch, so
$$
 \mathbb E\sum_k Z_k^2=\frac{1-p}{p}\mathbb E\sum_s g_s^2\le T(1-p)/p.
$$
By Cauchy–Schwarz over batches and outcomes the last term of (2) costs at most $\tfrac12\sqrt{T(1-p)/p}$. It vanishes for $p=1$.

**Stopping on the physical clock.** For each fixed label $s$, $1_{\{s\le k\le b_s\}}$ is known before batch $k$: the label has started and has not appeared in any earlier batch. This uses physical identities even for returns never printed. Hence $y_k=1_{\{s\le k\le b_s\}}D_k$ are martingale differences on the public record. They sum to $M_{\tau_s}-M_s$ and have square function $Q_s=(\sum_{k=s}^{b_s}D_k^2)^{1/2}$. An immediate return contributes one step.

We prove $\mathbb E|\sum_k y_k|\le3\mathbb E Q_s$. Compare the Davis inequalities in Zorin-Kranich (arXiv:2404.17197v1, Theorem 1.10, pp. 8–9), which compare expected maximal and square functions for a zero-initial martingale; we need an explicit constant. Just before an increment $y$, let $x$ be the running sum, $v$ the running square function, $r=\sqrt{x^2+v^2}$ and $a=x/r$ (zero at $r=0$). Put $v'=\sqrt{v^2+y^2}$, $r'=\sqrt{(x+y)^2+(v')^2}$, $u=\sqrt{r^2+y^2}$. For $u>0$, $(r')^2=u^2+2xy+y^2$, so the tangent at $u^2$ gives
$$
 r'-r-ay\le (u-r)(1-ay/u)+y^2/(2u)\le3(v'-v).
$$
Indeed $|ay|\le u$, $u-r\le v'-v$ since $r\ge v$, and $y^2=(v'-v)(v'+v)\le2u(v'-v)$. At $u=0$ nothing changes. Telescope from zero: the final $r$ dominates the absolute sum, and $ay$ has mean zero because $a$ is known before the increment. This proves the estimate.

Only **after** summing these fixed-label expectations do we use a realized allocation. The first term of (2) is bounded by $\sum_s\mathbb E|M_{\tau_s}-M_s|\le3\mathbb E\sum_s Q_s$. On every path the closed intervals $[s,b_s]$ for $s$ on any one chain are disjoint. Thus $\sum_{s\in D}Q_s^2\le Q^2$ for every chain simultaneously, and
$$
 \sum_s Q_s=\sum_D\sum_{s\in D}\lambda_{Ds}Q_s\le Q\sum_D\|\lambda_D\|_2.
$$
Minimizing pathwise gives a cost at most $3\mathbb E[UB(S)Q]\le3C/2$. No future chain weight multiplies a martingale cancellation.

**A hard budget and a single policy.** For $p=B/(2T)$ print only the first $B$ successes in delivery order, ties by increasing label. Before decision $t$ the visible print count is $j_t=\min(B,\sum_{k<t}\sum_{s\in J_k}X_s)$. Indeed, after that action, a batch with $f$ successes prints its first $\min(f,B-j_t)$ and suppresses the rest. If $j_t<B$ nothing could have been suppressed yet: use the uncapped response on this identical record. If $j_t=B$ play two, even after an exact fill. No copy needs to infer hidden excess or update a censored posterior. This rule counts only prints and never uses losses to select them. Coupled with the same flags and response coins, all actions agree with the uncapped ones if $N=\sum_s X_s<B$. Since $\mathbb E N=B/2$ and $\operatorname{Var}N\le B/2$, Chebyshev gives $\Pr(N\ge B)\le2/B$, including equality. The comparator is unchanged and the extra loss is at most $T$ on this event, proving (1) for the prior. With $B=T,p=1$ print everything and never switch.

To remove the prior, make a finite matrix with columns the admissible tables and rows the complete deterministic expert choices on public records, with the prescribed fallback. Average the **fixed publisher law inside each entry**. For each prior, independently of that tape, presample choices at every nonexhausted record with the uncapped probabilities, arbitrarily at null records. Records before exhaustion coincide, and choices cannot affect records. This mixture of rows therefore has prior-average regret at most the asserted bound $c$.

Here is the finite minimax step. On the compact convex hull of row vectors minimize $\|(x-c\mathbf1)_+\|_2^2$, taking the positive part coordinatewise. At a minimizer $x$, if $z=(x-c\mathbf1)_+\ne0$, differentiation toward each row $w$ gives $z\cdot w\ge z\cdot x=c\|z\|_1+\|z\|_2^2$. The prior $z/\|z\|_1$ would defeat every mixture, a contradiction. Hence one mixture works on all tables, without receiving the prior, table or future flags.

**Combining the bounds.** If $B\le3q$, isolation gives $\sqrt{TC}=T/\sqrt q\le2L$. If $3q<B<T$, then $B\ge4$ since $q\ge1$, and the two sampling costs in (1) satisfy
$$
 \tfrac12\sqrt{T(1-p)/p}+2T/B
 \le(1/\sqrt2+1)T/\sqrt B\le(1/\sqrt2+1)\sqrt{4/3}\,L<2L.
$$
At $B=T$ use full publication. This proves the theorem. $\square$

**Corollary (square horizons).** For every integer $m\ge16$, $T=m^2$, $C=2m$ and integer $0\le B\le T$, put $v_B=V(T,2m,B)$ and $R_B=T/\sqrt{m+B}$. Then
$$
 \frac{R_B}{320}\le\frac{T}{80\sqrt{16m+B}}\le v_B\le7R_B,
 \qquad \frac{T^{3/4}}{320}\le v_0\le\sqrt2\,T^{3/4},
 \qquad \frac m{2\sqrt3}\le v_T\le3m.
$$
In fact one lower law gives $T^{3/4}/320$ simultaneously for all $B\le m$. At $B=\lfloor m^{3/2}\rfloor$ the order is $T^{5/8}$. Along square horizons $v_B=o(T^{3/4})$ if and only if $B/m\to\infty$.

**Proof.** Here $h=m$, $d=16m$ and $16m+B\le16(m+B)$. For the common small-budget law keep the isolation bias $1/(16\sqrt m)$: $k\le17m$ gives success at most $\sqrt{e^{17/256}/2}\le\sqrt{128/239}<3/4$. The same count yields the stated lower bound. For larger budgets use the recalibrated bias of the theorem.

Below $m$ isolation costs at most $\sqrt2\,T^{3/4}\le2R_B$. For $m\le B<T$, (1) costs $3m+\tfrac12\sqrt{T(1-p)/p}+2T/B$. Since $m+B\le2B\le2T$ and $B\ge16$, the terms are bounded by $3\sqrt2 R_B$, $T/\sqrt{2B}\le R_B$ and $2T/B\le R_B$, respectively. Their sum is below $7R_B$. At $B=T$ the cost is $3m\le3\sqrt2 R_B$. Full publication with fresh copies implements any pooled policy from past returns and a seed, and a pooled learner can simulate any legal sharing policy. The suffix law even gives $v_T\ge m/2$. The displayed weaker floor holds already with immediate independent fair signs: expected learner loss is $T/2$, hindsight pays $(T-|Z|)/2$ for their sum $Z$. Independence gives $\mathbb E Z^2=T$, $\mathbb E Z^4=T+6\binom T2=3T^2-2T$, and Hölder gives $(\mathbb E Z^2)^3\le(\mathbb E|Z|)^2\mathbb E Z^4$.

For comparison with the earlier logarithmic upper estimate put $l=\log_2 T$, $j=\lceil l/2\rceil$. Then $8\le l\le m$ and $1+4j\le 5+2l\le3l$. In (1) one can therefore replace $3m$ by the larger $2\sqrt{T(1+4j)}$; on $m\le B\le T/l$ this is still at most $2\sqrt6 R_B$ since $m+B\le2T/l$. At $B=\lfloor m^{3/2}\rfloor\ge m^{3/2}/2$ even this looser sum is $O(T^{5/8})$ since $\log T=O(T^{1/4})$, and $m+B=\Theta(m^{3/2})$ gives the matching lower order. Finally $R_B/T^{3/4}=(1+B/m)^{-1/2}$, so every bounded-ratio subsequence prevents a vanishing improvement. $\square$

The result is minimax over a cap class. It provides neither an efficient implementation of the public policy nor a comparison to the optimum on each graph. It does not cover a publisher that can encode private values, even by staying silent.

---

Proof record (written, level 2). [Full control and credit history](chain-retirement.md#varying-the-physical-cap) · [hidden-duration comparison](../../proofs/serial-implication.md) · [integration review](../../experiments/square-integrated-export-equivalence.md#review-colt) · [last-slot audit and exact-fill example](../../proofs/last-slot.md). No appendix is needed for the inequalities above.
