# How many returned reports must be shared?

> Technical history. Read [the direct all-cap manuscript](all-cap.md) for the current theorem, algorithm and proof. The prior-dependent and peak-width upper arguments below are retained for provenance, not used there. The burst comparison tests the earlier peak policy alone.

## Abstract

A delayed loss report can reach the predictor that requested it without reaching any other predictor. How much does it help to share reports that have already arrived? We study two experts with binary losses. Each round uses a new predictor or one whose last report has returned. Arrival times and labels are public, but at most $B$ distinct returned loss pairs may be made public on any run. Neither assignment nor the publication schedule may encode loss values. The loss and return table is fixed but unknown. Under a cap $C$ on the physical fractional chain cost, minimax expected regret against one best fixed expert is of order $C+T/\sqrt{T/C+B}$, uniformly for integers $T\ge256$, $0\le B\le T$ and real $2\sqrt T\le C\le T$. Two separate input laws account for losses still in transit and for decisions with little private history. A single randomized policy knowing only $T,B$ attains this order in polynomial bit time simultaneously for every such cap. It uses private copies until the number of outstanding reports, including the current request, exceeds $T/B$ for positive intermediate budgets. It then estimates the sum of returned losses from sampled reports. A penalty for changing the prediction pays for the dependence between a batch's sampling error and the next prediction. When every return is public, a deterministic mixture policy incurs regret at most six times the physical fractional chain cost. For $d\ge2$ experts the minimax order is $\min\{T,\sqrt{\ln d}(C+T/\sqrt{T/C+B})\}$. A single mixture policy given only $T,d,B$ attains this order simultaneously for all such large caps in polynomial bit time. It smooths the penalty for pending reports and uses entropy to pay for prediction changes. For a cap between $\sqrt T$ and $2\sqrt T$, the corresponding order is $\min\{T,T\sqrt{\ln d/(T/(1+C-\sqrt T)+B)}\}$. The proof counts how often earlier predictors must have been busy, rather than how many predictors ever existed. A single polynomial-bit mixture policy given only $T,d,B$ attains both ranges. It counts private assignments that bring a predictor’s number of uses to a perfect square, rather than switching on peak congestion. These guarantees do not assert optimality on each graph.

## Introduction

Consider a round in which many reports arrive together. Their arrival frees the predictors that issued them. It need not tell the next predictor any of their values. Conversely, even a publisher with room for every report cannot help a decision made before the reports arrive. To separate these effects we keep the measure of physical delay fixed as we vary the number of reports that can be shared.

Before play an adversary fixes a table of loss pairs $\ell_s\in\{0,1\}^2$ and integer dates $s\le b_s\le T$. Losses and dates may be related. The pair labeled $s$ goes to its issuer at the end of round $b_s$, never earlier. Everyone sees the labels in every arrival batch, including the fact that a batch is empty. Thus decision $t$ sees batches only through $t-1$, even when $b_t=t$. Before predicting, the learner irrevocably assigns the round to a free copy (its last report has returned) or opens a new one, even if a free copy exists. The copy plays an expert or a mixture with linear loss; play does not affect reports.

The publisher may disclose already returned labeled pairs, with at most $B$ distinct round labels over the entire run on every random tape. Repeating a label costs no additional slot. Routing and all publication choices, including indices, order, timing, repetitions and silence, may use only time, assignments, available arrival metadata and input-independent randomness. They cannot use predictions or loss values. The selected copy has only its own returned pairs, the possibly shared random tape and the public record of timed arrivals, assignments including the current one, and publications to date. No private information may pass between copies through actions, shared state or a tape cursor.

We measure delay on $S_t=\{s:b_s<t\}$, whether or not $s$ is published. In the order program of Gatmiry and Schneider (arXiv:2407.00571v1, §3.2, (3)), a chain here is an increasing sequence in which every earlier $s$ satisfies $b_s<t$ for every later $t$. Split one unit per round among maximal chains containing it, using nonnegative weights. The minimum sum, over chains, of the Euclidean norms of their weight vectors is $UB(S)$. We require $UB(S)\le C$ on each table, not just on average. Publishing every pair on return makes all values in $S_t$ available at $t$. It does not give the learner the graph and allocation taken as input by their Algorithm 1.

**The tradeoff.** The learner knows $(T,C,B)$ in the range above, not the table. Let $V$ be the infimum over legal policies of the maximum over these tables of expected cumulative loss minus $\min_{i=1,2}\sum_{s=1}^T\ell_{si}$, with expectation over the policy's randomness. Write $q=T/C$ and $L=T/\sqrt{q+B}$. We show that
$$
\frac{C+L}{500}\le V\le 2(C+L).
$$
At zero sharing the expression $C+L$ is $C+\sqrt{TC}$; at full sharing it is of order $C$. The scale $B=q$ at which public reports match the other term in the denominator is distinct in meaning from the crossover $q+B=q^2$ at which $L=C$. Once $L\le C$, further sharing cannot improve the order.

**Why two lower bounds?** Holding back the last $\lfloor C/2\rfloor$ reports until the end hides a single fair bit repeated throughout that suffix, even under full sharing. This is the independent-set argument described by Li and Li (arXiv:2612.33697v1, p. 3). For a different obstruction, hold a uniformly chosen subset of the same size and bias independent signs conditional on a hidden favorite. The hidden durations are inspired by Mellou, Molinaro and Zhou (arXiv:2408.13178v1, Appendix D, Lemma 9). Here reuse itself reveals a previous return, so we count short private histories when the copy is selected, before learning whether its new report will be held. On these decisions we apply Li and Li's single-decision test (Appendix D.1, (19)) to the union of private and published labels. Each law respects the physical cap on every realization and yields, for each policy, a fixed hard table in expectation over its coins. We take the larger bound, not the sum of regrets on different tables.

**How the upper bound uses sharing.** For $B\le3q$ we publish nothing. The BOLD reduction of Joulani, György and Szepesvári (ICML 2013, Algorithm 1 and Theorem 1) reuses a free copy whenever possible and sends feedback to its issuer. Pending rounds together with the current one meet any chain at most once. This bounds the number of copies by $C$ and gives the isolation bound $\sqrt{TC}$. That calculation counts outstanding reports, not public disclosures. A different communication model, that of van der Hoeven, Hadiji and van Erven (arXiv:2102.07521v2, pp. 2, 5), also allows a common comparator but gives the active agent its gradient before it sends a bit-limited message. Here even the issuer may still be waiting.

Korotin, V’yugin and Burnaev (*Adaptive Hedging under Delayed Feedback*, arXiv:1902.10433v1, §§3.2, 4.1.1, 5.2) let one master use every loss vector revealed before the decision. Here return frees the issuer but does not by itself make a vector visible to another predictor.

For $3q<B<T$ we use new copies and mark labels independently with probability $B/(2T)$. Publish the first $B$ marked returns, or all if fewer arrive, breaking delivery ties by increasing label. Below capacity the record is exactly what it would have been without a cutoff. Once the visible count reaches $B$, play expert two starting at the next decision, even on an exact fill. For $B=T$ publish everything on return and never switch.

The probability of a hindsight win for expert one, counting ties, provides a response to each prior on tables in the experiment without a cutoff. We condition only on the public history. We bound the effect of delay by stopping the changes in this probability at each physical return, using a square-function estimate in the spirit of the Davis inequalities (Zorin-Kranich, arXiv:2404.17197v1, Theorem 1.10). The realized chain allocation enters only after these estimates. A separate term accounts for values not printed. We then charge the cutoff and use finite minimax with the same publisher for every prior. The result is a single lottery over legal responses for the triple, not a requirement that the learner know a distribution on inputs. This argument gives sharper constants but does not efficiently implement the lottery. We next give a computational alternative: first balance the movement terms under full publication, then pay separately for the error in the sampled returns.

## The physical cap and regret

Write $J_k=\{s:b_s=k\}$ for the public set of labels arriving at the end of round $k$, including those whose values are not published. Before decision $t$ only $J_1,\ldots,J_{t-1}$ have arrived. If $x_s$ is the weight played on expert one at round $s$ (zero or one for a pure action), regret is
$$
 R_T=\sum_{s=1}^T\bigl(x_s\ell_{s1}+(1-x_s)\ell_{s2}\bigr)-\min_{i=1,2}\sum_{s=1}^T\ell_{si}.
$$

The physical graph has $S_t=\{s:b_s<t\}$, even for unpublished values. Write $\mathcal D$ for its maximal chains: increasing sequences maximal under insertion with $b_s<t$ for every earlier and later pair $s,t$ in the sequence. Use Gatmiry and Schneider (arXiv:2407.00571v1, §3.2, (3), p. 5):
$$
 UB(S)=\min_{\lambda\ge0}\sum_{D\in\mathcal D}\|\lambda_D\|_2,
 \qquad \sum_D\lambda_{Ds}=1,\qquad \lambda_{Ds}=0\ \text{if }s\notin D.
$$
Every singleton extends to a maximal chain, so the feasible set is nonempty and compact. Summing the rows gives the all-ones vector, hence $UB(S)\ge\sqrt T$. Their Algorithm 1 (p. 6) takes the graph and an allocation as input. Here neither is supplied.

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

## Adapting to an unknown physical cost

**Theorem (one policy for all tables).** For each integer $T\ge256$ and integer $0\le B\le T$, one policy knowing only $T,B$ satisfies, on every fixed table with $U=UB(S)$,
$$
 \mathbb E R_T\le 3U+4L_U,\qquad L_U=T/\sqrt{T/U+B}.
$$
This includes $\sqrt T\le U<2\sqrt T$. Monotonicity in $U$ gives the upper order for every cap class above, without its sharper known-cap constant.

**A cost known before each action.** Put $c_0=0$. Let $c_t$ be the same program on the first $t$ labels. Every comparison $b_s<v\le t$ is settled by batches through $t-1$. Hence $c_t$ is available even before seeing batch $t$. Restrict a longer allocation to the prefix, extend each surviving chain to a maximal prefix chain with zero padding, and sum coincident rows. Column sums are unchanged and the triangle inequality prevents an increase in cost. Thus $1=c_1\le\cdots\le c_T=U\le T$, the last bound by singleton allocations padded to maximal chains.

**A public policy with a table-dependent guarantee.** First use new copies every round and the same publisher as above, with $p=B/(2T)$ for $0<B<T$ and $p=1$ for $B=T$. In the experiment before cutoff, allow a prior on **all** tables. Equation (2), the unprinted-pair bound and the stopped estimate $3\mathbb E\sum_s Q_s$ used no deterministic ceiling on $U$. But one cannot simply replace $C$ by $U$ inside $3C/2$: the posterior fluctuations can be largest on expensive tables.

Conditional orthogonality and projection of $I-M_j$ give
$$
 \mathbb E\left[\sum_{k=j}^T D_k^2\mid\mathcal F_j\right]
 =\mathbb E[(M_{T+1}-M_j)^2\mid\mathcal F_j]\le M_j(1-M_j)\le 1/4.
$$
Set $A=\sum_k c_kD_k^2$. Expand $c_k=\sum_{j\le k}(c_j-c_{j-1})$. Each difference is nonnegative and known at $\mathcal F_j$, so $\mathbb E A\le\mathbb E U/4$.

On a path, any chain of the first $h$ labels has disjoint actual intervals $[s,b_s]$, even if the last extends past $h$. Since $c_s\le c_k$ throughout each interval, $\sum_{s\in D} c_s Q_s^2\le A$ on every such chain $D$. Pairing $\sqrt{c_s}Q_s$ with the optimal prefix allocation and applying row Cauchy–Schwarz as above gives $H_h=\sum_{s\le h}\sqrt{c_s}Q_s\le c_h\sqrt A$. Put $w_s=1/\sqrt{c_s}$ for $s\ge1$ through $T$, $w_{T+1}=0$. Summation by parts yields
$$
 \sum_s Q_s=\sum_{h=1}^T(w_h-w_{h+1})H_h
 \le\sqrt A\sum_{s=1}^T\frac{c_s-c_{s-1}}{\sqrt{c_s}}
 \le 2\sqrt{AU}.
$$
The last sum telescopes after bounding each term by $2(\sqrt{c_s}-\sqrt{c_{s-1}})$. Cauchy–Schwarz in expectation gives $\mathbb E\sum_s Q_s\le\mathbb E U$. Only the cost increments, not a hindsight allocation, were used in conditional expectations.

For $0<B<T$ keep the first $B$ marked returns with the same tie rule and fallback even on exact fill. Let $a_B=\tfrac12\sqrt{T(1-p)/p}+2T/B$; set $a_T=0$ with full publication and no fallback. The hard cutoff comparison gives prior-average regret at most $3\mathbb E U+a_B$. In the finite matrix above use **all** tables and subtract $3U+a_B$ from every entry in the corresponding column. The publisher is fixed independently of the prior; the response mixture has nonpositive prior average in this shifted matrix for every prior. The same positive-part argument with threshold zero supplies one lottery of public rows attaining $3U+a_B$ on every table. It is chosen without knowing $U$.

**Switch responses, not budgets.** For $0<B<T$ run that publisher from round one. While $Bc_t\le3T$, assign as in BOLD and ignore the prints when predicting. At the first strict crossing and thereafter use new copies. The private prefix length $n$ is fixed by dates alone. Its number of copies is at most $c_n$ by the pending-label argument on the prefix. The list proof includes even a final outstanding loss in the analysis, so prefix regret against any fixed expert is at most $\sqrt{nc_n}$ in expectation (zero for an empty prefix).

For the suffix draw the public row once in advance, independently of marks and private coins. Consult it on the record with all assignments represented as new copies and each printed pair with label $s\le n$ replaced locally by $(0,0)$, even on late returns. Actual publications always carry the true pair. Each new copy can reconstruct this record from the public history, without prior actions or a shared tape cursor. The publisher never restarts, even if it filled before the crossing.

Indeed, for each fixed table replace its first $n$ loss pairs by zeros and keep every date. This is another fixed table with the same cost. Coupled by row and marks, its all-public policy sees exactly the simulated records on the suffix; the prefix costs zero for everyone. Thus real suffix excess against its best expert, and hence against the real global winner, is at most $3U+a_B$ in expectation. Subtracting a possibly negative prefix regret from a full-run bound would not justify this step.

If no crossing occurs then $B\le3T/U$ and $\sqrt{TU}\le2L_U$. Otherwise $B>3T/U\ge3$, so $\sqrt{nc_n}\le\sqrt3 T/\sqrt B\le2L_U$ and $a_B\le(1+1/\sqrt2)T/\sqrt B<2L_U$. Add against the same expert. For $B=0$ use only isolation, giving $\sqrt{TU}$; for $B=T$ use only the all-public policy, giving $3U$. All assignments and disclosures use legal metadata and exogenous randomness, and the cap holds on every tape. $\square$

The lower bound is minimax over a cap class. The lottery itself has no efficient implementation here; the next two sections attain the order without computing it. Neither bound is a comparison to the optimum on each graph. Neither covers a publisher that can encode private values, even by staying silent.

## Efficient play at full publication

The existential lottery is not needed to obtain the order of the bound when every return is public. We retain the linear term in the stopped square-function estimate instead of canceling it in expectation. This term can be computed before each prediction. A charge for moving the prediction pays for the remaining square functions. We use the fractional order program of Gatmiry and Schneider (§3.2, (3)), but only to analyze the policy. The stopped movement estimate parallels the Davis argument used above.

**Theorem (full publication).** For every integer $T\ge256$, at $B=T$ a deterministic mixture policy knowing only $T$ runs in polynomial total bit time and satisfies $R_T\le 6\,UB(S)$ on every fixed table. Pure actions give the same bound in expectation.

**Proof.** Open a new copy each round and publish every return immediately, in increasing label order within a batch. Write $g_s=\ell_{s1}-\ell_{s2}$, $G_t=\sum_{b_s<t}g_s$ and $P_t=\{s:s\le t\le b_s\}$. Let $x_t$ be the weight on expert one and $d_i=x_{i+1}-x_i$. Put $\epsilon=1/T$ and define
$$
 v_{s,k}=\left(\epsilon^2+\sum_{i\le k:\,s\in P_i} d_i^2\right)^{1/2},\qquad
 V_k=\sum_{s=1}^T(v_{s,k}-\epsilon),\qquad V_0=0.
$$
At decision $t$, substitute a trial value $x_t=x$ in all expressions through movement $t-1$, including $d_{t-1}$ if $t>1$. Define
$$
 A_t(x)=\sum_{s\in P_t}\frac{x-x_s}{\sqrt{(x-x_s)^2+v_{s,t-1}^2}},\qquad
 F_t(x)=A_t(x)-G_t-2V_{t-1}(x-1/2),
$$
where the $s=t$ summand is zero and $V_{t-1}$ also uses the trial value. Choose $x_t\in[0,1]$ so that
$$
 F_t(x_t)(y-x_t)\le 1/T\qquad(0\le y\le1). \tag{3}
$$
Only batches through $t-1$ are used: even membership in $P_t$ is known. A label returned in batch $t-1$ still includes the trial movement in its radius, but is now in $G_t$, not $P_t$. We give the finite computation below.

Fix $u\in\{0,1\}$ and **only in the analysis** append $x_{T+1}=u$. Telescoping each $x_s-u$ first through its return and then over the remaining movements gives
$$
 R(u)=\sum_s g_s(x_s-u)
 =-\sum_t G_t d_t-\sum_s g_s\sum_{t=s}^{b_s}d_t.
$$
For $s\in P_t$, set $z=x_t-x_s$, $v=v_{s,t-1}$, $d=d_t$, $r=\sqrt{z^2+v^2}$ and $a=z/r$. After the step let $v'=\sqrt{v^2+d^2}$ and $r'=\sqrt{(z+d)^2+(v')^2}$. The tangent bound at $h^2=r^2+d^2$ gives
$$
 r'-r-ad\le (h-r)(1-ad/h)+d^2/(2h)\le3(v'-v),
$$
since $|ad|\le h$, $h-r\le v'-v$ and $v'\le h$. Along $[s,b_s]$ the radius $r$ starts at $\epsilon$ and ends at least $|\sum_{t=s}^{b_s}d_t|$. As $|g_s|\le1$, summing and applying (3) with $y=x_{t+1}$ yields, with $V=V_T$,
$$
 \begin{aligned}
 R(u)&\le 1+3V+\sum_t(A_t(x_t)-G_t)d_t\\
 &\le 2+3V+\sum_t V_{t-1}\big[(x_{t+1}-1/2)^2-(x_t-1/2)^2-d_t^2\big]\\
 &\le 2+\tfrac{13}{4}V-D,\qquad D=\sum_t V_{t-1}d_t^2.
 \end{aligned}
$$
The last inequality uses monotonicity of $V_k$ and $(x_t-1/2)^2\le1/4$.

To see why the negative term suffices, put $U=UB(S)$. For every $i$, the increase $v_{s,T}-v_{s,i-1}$ is bounded by the norm of the movements on $[s,b_s]\cap[i,T]$. On each chain these intersections are disjoint. Pair the increases with any feasible allocation and apply Cauchy–Schwarz in each row, then minimize:
$$
 V-V_{i-1}\le U\left(\sum_{t=i}^T d_t^2\right)^{1/2}.
$$
With $\Delta V_i=V_i-V_{i-1}$, exchanging sums gives
$$
 D=\sum_i\Delta V_i\sum_{t>i}d_t^2
 \ge\sum_i\Delta V_i\left[(V-V_{i-1})^2/U^2-1\right]
 \ge V^3/(3U^2)-V.
$$
Here we removed $d_i^2\le1$ and used left rectangles for the decreasing function $(V-z)^2$ on $[0,V]$. Thus $R(u)\le 2+U\max_{w\ge0}(17w/4-w^3/3)=2+(17\sqrt{17}/12)U\le6U$ since $U\ge\sqrt T\ge16$. Maximize the excess over the two endpoints.

**Finite computation.** Let $M$ be the least power of two at least $32T^3$. On the grid $j/M$, truncate each $v_{s,t-1}$ for $s<t$ and each summand of $A_t$ separately toward zero to multiples of $1/M$, using the original squared radii for both. Subtract $\epsilon$ exactly in each term of $V_{t-1}$; unstarted labels contribute zero. The resulting $\widehat F_t$ differs from $F_t$ by at most $2T/M$. The exact field is $5T^2$-Lipschitz: each nonzero-form summand in $A_t$ is a coordinate of a normalized vector of length at least $\epsilon$ whose derivative before normalization has norm at most $\sqrt2$, and $V_{t-1}\le T\sqrt T$ is $T$-Lipschitz.

Use $1/2$ if its approximate field is zero. Otherwise use $0$ if $\widehat F_t(0)\le0$, then $1$ if $\widehat F_t(1)\ge0$. In the remaining case bisect, keeping a positive left and nonpositive right approximate field. At adjacent grid points take the left one. No monotonicity is required: there the exact absolute field is at most $(5T^2+2T)/M\le1/T$. The endpoint tests give the required one-sided bounds as well.

All squared movements are integers over $M^2$; squared radii have common denominator $T^2M^2$. Truncating a nonnegative square root $\sqrt{p/q}$ uses $\lfloor\sqrt{\lfloor M^2p/q\rfloor}\rfloor/M$. Thus only $O(\log T)$-bit integers are needed, with no exact comparison of sums of radicals. Maintaining the past squared-movement totals per label during a replay takes one scan per candidate and $O(\log T)$ candidates per decision. Even replaying the public history from scratch for every new copy costs $O(T^3\operatorname{polylog} T)$ bit operations using sequential scans in label order. No actions need be transmitted. For pure play compare an independent uniform integer in $\{0,\ldots,M-1\}$ to $Mx_t$ using $\log_2 M$ bits per round, and replay the weights, never the draws. Since reports do not depend on play, this preserves expected loss. $\square$

## Efficient play with a hard publication budget

**Theorem.** For every integer $T\ge256$ and integer $0<B<T$, a single policy knowing only $T,B$ has, on every fixed table,
$$
 \mathbb E R_T\le 6U+4L_U,\qquad U=UB(S),\quad L_U=T/\sqrt{T/U+B}.
$$
It uses $O(T^3\log^4 T)$ bit operations and $O(T\log T)$ random bits in total, including replay. It does not optimize over chains.

**Proof.** Use the full-publication grid $M$ and set $q_U=T/U$. Before each decision count the current label and all earlier labels not returned through the preceding tick. Let $a$ be the first $t$ for which $B|P_t|>T$ with this count, or $T+1$ if none. This is an online switch, not a date supplied to the algorithm.

Before $a$ publish nothing and use the first-free BOLD rule and private list predictor above. Round its probability to within $1/M$ on the grid by truncating the signed correction to $1/2$ toward zero. This uses integer square root as above and leaves the list sums unchanged. Write $n=a-1$ and $W_n=\max_{t\le n}|P_t|$ (zero for an empty prefix). By the antichain and list arguments, against either fixed expert the prefix costs at most
$$
 \sqrt{nW_n}+T/M\le T/\sqrt{\max(q_U,B)}+T/M\le\sqrt2 L_U+T/M,
$$
since $W_n\le\min(U,T/B)$. This includes a final loss on each list still in transit. If the count never crosses, stop here. This same rounded rule with no switch also suffices at $B=0$. If $a\le T$, then $B>q_U$ because $|P_a|\le U$. In particular $T/\sqrt B\le\sqrt2 L_U$.

From $a$ on, open new copies and use only suffix labels, ignoring even late prefix returns for prediction and publication. Let $K$ be the least power of two at least $2T/B$, and $H=\lceil\sqrt{TK}\rceil$. Mark suffix labels independently with probability $1/K$, using a separate block of $\log_2 K$ fair bits indexed by each label. On return publish the first $B$ marked suffix pairs in delivery order, breaking ties by label. Once $B$ prints are visible play expert two thereafter, including on an exact fill. Continue opening a fresh copy each round. The router and publisher select labels without using losses. After a fill, they need not reveal any suppressed marks.

Analyze first the rule without cutoff or fallback. Restrict all indices in the full-publication construction to $a,\ldots,T$, retaining $\epsilon=1/T$ and starting $V_{a-1}=0$. For mark $X_s$ and difference $g_s=\ell_{s1}-\ell_{s2}$, use
$$
 \widehat G_t=\sum_{s\ge a:\, b_s<t} K X_s g_s,\qquad
 F_t(x)=A_t(x)-\widehat G_t-2(H+V_{t-1})(x-1/2).
$$
Use (3) with this field. Radii, $A_t$ and $V_{t-1}$ still use **all physical suffix labels**, not just prints. The trial movement $x-x_{t-1}$ is included for $t>a$, even in the radius of a label just delivered at $t-1$. The rule never consults an undelivered mark. It sees batches only through $t-1$.

Fix the table and a comparator $u\in\{0,1\}$, and append $x_{T+1}=u$ only in the analysis. Write $d_t=x_{t+1}-x_t$ and $Z_t=\sum_{s\ge a:\,b_s=t}(1-KX_s)g_s$. The true delivered sum minus $\widehat G_t$ equals $\sum_{k=a}^{t-1}Z_k$. Thus the full-publication telescoping identity becomes
$$
 R_{\rm suf}(u)=-\sum_t\widehat G_t d_t-\sum_s g_s\sum_{i=s}^{b_s}d_i
                  +\sum_t Z_t(x_{t+1}-u).
$$
Indeed $-\sum_{t>k}d_t=x_{k+1}-u$. Crucially, the pending term contains $g_s$, not $KX_sg_s$. With $V=V_T$, the same radius tangent therefore bounds it by $1+3V+\sum_t A_t(x_t)d_t$. Apply (3) with $y=x_{t+1}$. Writing $f(x)=(x-1/2)^2$, the field contributes at most
$$
 1+\sum_t(H+V_{t-1})[f(x_{t+1})-f(x_t)-d_t^2]
 \le 1+(H+V)/4-D-H\sum_t d_t^2,\quad D=\sum_t V_{t-1}d_t^2.
$$
Here the coefficient is nondecreasing. In the summation by parts every intermediate coefficient of $f$ is nonpositive, even though $V_{t-1}$ at decision $t$ includes the trial movement. The same disjoint-interval bound $V-V_{i-1}\le U(\sum_{t\ge i}d_t^2)^{1/2}$ uses the **original** allocation with zero demand on prefix labels. Hence, just as above, $D\ge V^3/(3U^2)-V$ (removing the diagonal costs at most $V$), so $2+13V/4-D\le6U$. This leaves
$$
 R_{\rm suf}(u)\le6U+H/4+\sum_t\big[Z_t(x_t-u)+Z_td_t-Hd_t^2\big].
$$
The switch depends on dates alone. Given the fixed table and marks delivered strictly before $t$, $x_t$ is fixed and the current marks are fresh. Thus the first product has mean zero and independence within each batch gives $\mathbb E\sum_t Z_t^2=(K-1)\sum_s g_s^2\le T(K-1)$. The next weight can depend on the batch. Use $Z_td_t-Hd_t^2\le Z_t^2/(4H)$ rather than canceling this product. The expected excess beyond $6U$ is at most
$$
 \frac H4+\frac{T(K-1)}{4H}\le\frac{\sqrt{TK}}2\le\frac{T}{\sqrt B},
$$
since $(H-\sqrt{TK})^2\le T$ and $K<4T/B$.

Couple to the hard rule by the same marks. Below capacity the whole public history agrees with the uncensored one. If the total number $N$ of suffix marks is less than $B$, all actions agree. Otherwise charge at most $T$, including equality. With $\mu=\mathbb E N\le B/2$ and $\operatorname{Var}N\le\mu$,
$$
 \Pr(N\ge B)\le\frac{\mathbb E(N-\mu+1)^2}{(B-\mu+1)^2}
 \le \frac2{B+2}\le\frac1{\sqrt{2B}}.
$$
This comparison does not condition the uncensored analysis on success. Add the prefix and suffix bounds against the global winner, fixed before the marks. The total is at most $6U+(2\sqrt2+1)L_U+T/M\le6U+4L_U$ since $L_U\ge1$ and $T/M\le1/16$.

**Local replay lemma.** We now give the maps used by the actual hard policy. Fix the loss and return table. Give labels disjoint blocks of $\log_2 K$ fair bits for marks (zero means marked), and decisions disjoint additional blocks of $\log_2 M$ fair bits for pure play. Addresses are fixed; use no shared cursor. The publisher can inspect a label block on delivery. A predictor need not read any mark block.

1. **Route.** With $J_k$ the batch of labels returning at the end of $k$, recompute the first $i\le t$ with $B(i-\sum_{k<i}|J_k|)>T$. Before a crossing, public assignments and returns identify all busy copies. Use the first-created free one, or open one if necessary. All its preceding assignments have returned privately. If this is its $j$th use and $z$ is the sum of those earlier loss differences, the numerator is
$$M/2-\operatorname{sgn}(z)\left\lfloor\sqrt{\left\lfloor (Mz/2)^2/(z^2+j)\right\rfloor}\right\rfloor.$$
This initializes an unused copy as well. Starting at the first crossing $a$, open a fresh copy each time, even if the count falls. No earlier weight initializes the suffix.

2. **Publish after prediction.** Forward pairs to their issuers. Ignore all labels below $a$ for sharing, even on late delivery. Given $c$ earlier prints and $f$ marked suffix arrivals, append the first $\min(f,B-c)$ such pairs by label. With no switch print nothing. The visible count is inductively the smaller of $B$ and the number of delivered suffix marks. It never exceeds the distinct-label budget, including at the final batch. The labels, order, timing, repetitions (none) and silence are unchanged if losses are replaced at fixed dates and bits. Below capacity every earlier marked delivery is visible. At capacity the next weight is zero forever, whether the last batch filled exactly or suppressed marks. A fresh copy never needs to distinguish those histories.

3. **Replay below capacity.** Given the record at $t\ge a$, reconstruct $p_i=Mx_i$ in order from $a$ through $t$, using only batches through $i-1$ at each step. Write $Q_i=\{a,\ldots,i\}\setminus\bigcup_{k<i}J_k$, $Q_{a-1}=\varnothing$. Use $K$ times the sum of **printed** differences for $\widehat G_i$. Retain per earlier suffix label the integer
$$e_s=\sum_{h=a}^{i-2}\mathbf1_{s\in Q_h}(p_{h+1}-p_h)^2.$$
For trial numerator $j$ at $i>a$ put
$$e'_s=e_s+\mathbf1_{s\in Q_{i-1}}(j-p_{i-1})^2,\quad R_s=M^2+T^2e'_s,\quad w_s=T(j-p_s).$$
Here $R_s=T^2M^2v_{s,i-1}^2$. Include **all** earlier suffix labels in $V_{i-1}$, including frozen radii. Include only earlier labels in $Q_i$ in $A_i$ (the current summand is zero). A return at $i-1$ therefore gets its final trial movement but leaves the pending sum. The two truncations in grid units are
$$\left\lfloor\sqrt{\left\lfloor R_s/T^2\right\rfloor}\right\rfloor,\qquad
\operatorname{sgn}(w_s)\left\lfloor\sqrt{\left\lfloor M^2 w_s^2/(R_s+w_s^2)\right\rfloor}\right\rfloor.$$
Subtract $1/T$ exactly per earlier label in $V_{i-1}$. Use the full-publication grid tests in the stated order, beginning at the midpoint. At $a$ all sums are empty and $p_a=M/2$. Commit the trial totals only for the selected numerator, and set $e_i=0$.

Inductively every trial uses the same prior numerators, pending flags and printed sum as the chronological policy, hence gives the same sign including a tie. This proves equality of weights, not just their marginals. Route, private updates and prints also coincide by induction over physical ticks. For pure play take expert one iff the current independent play block as an integer is below $p_t$. This couples actions on the same tape; replay no draws. Conditional on the table and marks the weights are independent of those play blocks, giving the mixture loss in expectation. In particular, varying unprinted losses at fixed public history cannot force incompatible suffix actions. BOLD (Algorithm 1) provides the private update, not this public reconstruction. Algorithm 1 of Gatmiry and Schneider takes the graph and feasible allocation as input; neither is given here.

**Total bit cost.** The sampled integer sum has magnitude at most $KT$, $H\le2T$. The extra slope $2H$ gives a $9T^2$ Lipschitz bound. The error in the truncated field is still at most $2T/M$. Thus $(9T^2+2T)/M\le 1/T$ suffices for (3) by the same endpoint and adjacent-sign tests. After truncation the sign can be taken over denominator $TM^2$. Since $e'_s\le TM^2$, $M<64T^3$ and $K<4T/B$, all operands have $O(\log T)$ bits.

Use label-ordered scans for each trial and one scan to commit. Keep the two pending flags while merging each batch and its prints. Even ordering batches by repeated scans costs at most $O(T^2)$ record visits per replay, since their sizes sum to at most $T$. Decision $i$ is evaluated at most $T-i+1$ times over all fresh copies. Each evaluation uses $O(\log T)$ trials of $O(T)$ terms, with schoolbook arithmetic and binary search for integer roots costing $O(\log^3 T)$ bit operations per term. Scanning assignments, private lists, addressed blocks and distributing the public record fit this $O(T^3\log^4 T)$ total. At most $T\log_2 K$ mark bits and $T\log_2 M$ additional pure bits suffice. Rereading is not resampling. $\square$

## What changes with many experts?

Let a label carry one full vector in $\{0,1\}^d$, with $d\ge2$ known. Use the same physical cap, transcript restrictions, parameter ranges and best fixed expert comparator. We first allow knowledge of $C$ and then remove it from the upper bound. It does not assume that the future return graph is revealed.

**Proposition (lower bound).** Writing $x=\ln d$, $q=T/C$ and $L=T/\sqrt{q+B}$, every legal policy has a fixed input of expected regret at least
$$
 \frac{1}{612}\min\{T,\sqrt{x}(C+L)\}.
$$

**Proof.** First let $m=\lfloor\min(\log_2 d,q^2)\rfloor$ and $w=\lfloor C/(2\sqrt m)\rfloor$. After $T-mw$ immediate zero losses, use $m$ batches of length $w$, each returning together after its last prediction. The prefix and chains in equal positions across batches cost at most $\sqrt T+w\sqrt m\le C$. Here $mw\le T/2$, $m\ge\min(x,q^2)/2$ and $C/(2\sqrt m)\ge2$, so $w\ge C/(4\sqrt m)$. Assign experts every binary string of length $m$, duplicating as needed. In each batch charge disagreement with an independent fair bit at the corresponding position. One expert matches the entire string, but even fully shared predictions cost half in expectation. Thus regret is at least $mw/2\ge\min(T,C\sqrt x)/12$.

Separately use the uniform $h=\lfloor C/2\rfloor$ terminal holds above. The same predictable count gives at least $T/5$ selections in expectation with at most $16T/h$ previous assignments. Conditional on holds and tape each such prediction is a function of at most $a=16T/h+B$ distinct earlier vectors: replay the selected copy with the public record, counting each repeated label once. This conditioning fixes the indices without conditioning on any losses.

Apply Li and Li (v1, Appendix D.1 (19) and the final lower-bound argument of D.2, pp. 22–23). For a uniform favorite $H$, take independent entries conditional on $H$, fair except for mean $1/2-\delta$ in column $H$, where $\delta=\min(1,\sqrt{x/a})/4$. Against the all-fair law $Q$, each favorite likelihood on $k\le a$ full vectors has second moment $(1+4\delta^2)^k\le d^{1/4}$: only that column changes. Thus the expected mass on $H$ is at most $d^{-1}\mathbb E_Q\max_i\Lambda_i\le d^{-1}(\sum_i\mathbb E_Q\Lambda_i^2)^{1/2}\le d^{-3/8}<4/5$. The current loss is fresh conditional on the favorite and past, giving nonnegative expected excess over that same expert even on the other rounds. Hindsight pays no more. Hence expected regret is at least $T\delta/25\ge\min(T,L\sqrt x)/600$ since $a\le36(q+B)$.

Each law is supported on feasible fixed tables. The worst expectation dominates both averages. The sum of the two truncated numerators dominates the joint truncation, proving the proposition. See the [full argument](../../proofs/many-experts.md). The favorite test is prior work. The physical certificates and transcript count are essential here. For full publication the next proposition closes this gap. See the [causal argument and source comparisons](../../proofs/causal-entropy.md).

**Proposition (many experts, full publication).** At $B=T$, for each admissible $(T,d,C)$ there is a single causal mixture policy with regret at most $\min\{T,C\sqrt{\ln d}\}$ on every table of physical cost at most $C$. Together with the first batch construction above this gives the minimax order at full publication. This proof does not efficiently implement the displayed constant for growing $d$. The final construction attains the order in polynomial bit time.

**Proof.** Open a fresh copy each round and publish every vector on return in label order. Under any prior on admissible joint tables, let $p_t$ be the conditional distribution of the least-index hindsight winner given the public record $\mathcal F_t$ through batch $t-1$, including empty batches. Include batch $T$ for analysis. Play $p_t$ for this prior. Since $1_{\{b_s=k\}}\ell_s$ is measurable after batch $k$, we may replace the winner's unit vector by $p_{k+1}$ in expectation against this product. Thus
$$
 \mathbb E R_T=\sum_s\mathbb E\langle p_s-p_{b_s+1},\ell_s\rangle
 \le\sum_s\mathbb E\operatorname{tv}(p_{b_s+1},p_s),\qquad \operatorname{tv}(q,p)=\tfrac12\|q-p\|_1.
$$
Write $K(q,p)=\sum_{i:q_i>0}q_i\ln(q_i/p_i)$ and $H(p)=-\sum_{i:p_i>0}p_i\ln p_i$. Zero posterior coordinates stay zero almost surely. The charge
$$
 a_k=\mathbb E[K(p_{k+1},p_k)\mid\mathcal F_k]
 =H(p_k)-\mathbb E[H(p_{k+1})\mid\mathcal F_k]
$$
is known before batch $k$ under the prior, and $\mathbb E\sum_k a_k\le\ln d$. We use $K(q,p)\ge2\operatorname{tv}(q,p)^2$: on the support of $p$ the function $K(p+u(q-p),p)$ starts with value and derivative zero and has second derivative $\sum_i(q_i-p_i)^2/(p_i+u(q_i-p_i))\ge\|q-p\|_1^2$ for $0\le u<1$ by Cauchy–Schwarz. Take the limit at one.

Fix $s$. Put $Y_{s-1}=0$, $Y_k=K(p_{k+1},p_s)$ for $k\ge s$ and $r_k=(\varepsilon+\sum_{j=s}^k a_j)^{1/2}$, $r_{s-1}=\sqrt\varepsilon>0$. The posterior martingale property cancels the linear term involving $\ln p_s$, giving $\mathbb E[Y_k-Y_{k-1}\mid\mathcal F_k]=a_k$. Although $Y_k$ may decrease, it is nonnegative and $1/r_k$ is nonincreasing. Summation by parts, followed by conditioning, gives
$$
 \mathbb E\frac{Y_{b_s}}{r_{b_s}}
 \le \mathbb E\sum_{k=s}^{b_s}\frac{Y_k-Y_{k-1}}{r_k}
 =\mathbb E\sum_{k=s}^{b_s}\frac{a_k}{r_k}
 \le 2\mathbb E(r_{b_s}-\sqrt\varepsilon).
$$
Indeed $1_{\{b_s\ge k\}}/r_k$ is known before batch $k$ for $k\ge s$, and $a_k/r_k\le2(r_k-r_{k-1})$. Cauchy–Schwarz bounds expected total variation by $[\mathbb E(Y_{b_s}/r_{b_s})\,\mathbb E r_{b_s}/2]^{1/2}\le\mathbb E r_{b_s}$. Letting $\varepsilon\downarrow0$ yields
$$
 \mathbb E\operatorname{tv}(p_{b_s+1},p_s)\le\mathbb E Q_s,\qquad Q_s=\left(\sum_{k=s}^{b_s}a_k\right)^{1/2}.
$$
This keeps the square root inside the expectation. Compare the predictable square-function estimates of Zorin-Kranich (§1.1, Lemma 1.17 and Corollaries 1.18–1.19); here the charge is conditional information about a single winner.

Only now use the realized allocation. On each chain the closed intervals $[s,b_s]$ are disjoint, so $\sum_{s\in D}Q_s^2\le\sum_k a_k$. Pairing with the fractional rows and applying Cauchy–Schwarz gives $\sum_s Q_s\le UB(S)\sqrt{\sum_k a_k}$ pathwise. Averaging costs at most $C\sqrt{\ln d}$. The same finite minimax argument as for two experts applies: the rows now specify one of $d$ actions at every public record, and the publisher is fixed. Presample each prior response at all records, with arbitrary choices on null records. One lottery then works for all tables. As the records do not depend on play, using its action marginals at each record gives a deterministic mixture policy with the same losses in expectation. Finally regret never exceeds $T$. $\square$

**Theorem (all budgets, known cap).** For each admissible $T,d,C,B$ the many-expert minimax expected regret satisfies
$$
 \Phi/612\le V_d(T,C,B)\le3\Phi,\qquad \Phi=\min\{T,(C+L)\sqrt{x}\}.
$$
The cap restricts physical returns, not the date of a public announcement. The upper bound is an existence statement. We first remove the cap input and then give a polynomial bit-time policy, allowing different universal constants.

**Proof.** The lower proposition and the full-publication endpoint above leave the upper bound for $B<T$. When $B\le3q$, publish nothing and reuse the first free copy as in BOLD. At most $C$ copies are needed: each physical chain intersects the pending set including today's request at most once. With learning rate $\eta=\sqrt{2Cx/T}$, exponential weights on each private list against the same expert gives total regret at most $Cx/\eta+T\eta/2\le2\sqrt2 L\sqrt x$. Indeed each list pays $x/\eta$ initially and at most $\eta/2$ per step beyond its comparator, by bounding $e^{-z}\le1-z+z^2/2$ for $z\ge0$ in the weight potential.

Otherwise open a fresh copy every round. Mark labels independently with probability $\rho=B/(2T)$ and publish marked returns on arrival in label order. First ignore the publication cutoff. Under a prior on joint tables let $p_t$ be the posterior of the least-index winner $I$ given public dates and marked payloads strictly before play. Use $p_t$ as the prediction. Refine the record **after** play by first exposing the physical batch, then its individual mark and payload slots. Write $a_s^-,a_s^+$ for the winner posteriors just before and after label $s$'s slot. This is an analysis of the visible record, not play between arrivals.

Split $p_s-e_I$ at $a_s^+$. The expected total cost of reaching those slots is at most $C\sqrt x$: on the event of return at $k$, already known after exposing the batch, $a_s^+$ is the conditional expectation of $p_{k+1}$ at the slot. Convexity bounds expected total variation from $p_s$ by that to the batch end. Apply the preceding predictable entropy calculation to the sampled public record. Its conditional entropy drops still sum in expectation to at most $x$, and the event that a physical return has not occurred before $k$ is still known before the batch. No full-publication regret identity is being invoked here.

For the residual, $X_s\ell_s$ is visible at the slot, where $X_s$ is the mark. Thus its expected pairing with $a_s^+-e_I$ vanishes. In contrast, given the whole table and all **other** marks, $a_s^-$ is fixed and $X_s$ still has mean $\rho$. Subtract both cancellations:
$$
 \mathbb E\langle\ell_s,a_s^+-e_I\rangle
 =\mathbb E[(1-X_s/\rho)\langle\ell_s,a_s^+-a_s^-\rangle].
$$
The last increment need not be independent of the mark. The sum of its expected squared total variations is at most $x/2$ by the divergence inequality and telescoping entropy over the refined record, dropping metadata costs. Cauchy–Schwarz bounds the total residual by $\sqrt{T(1-\rho)x/(2\rho)}$.

Now print only the first $B$ successes. Play a fixed expert after visible fill. Couple on the original marks: with fewer than $B$ successes nothing changes. Otherwise charge $T$ even for exact fill. Since the success count has mean $B/2$ and variance at most $B/2$, this costs at most $2T/B$ in expectation. The last two charges sum to at most $3L\sqrt{x}$ since $B>3q$, $B\ge4$ and $x\ge1/2$. The law of reached public records for each table is fixed by the publisher independently of play. Thus regret is affine in the array of public-record mixtures; finite minimax as above gives one array for all tables. Truncate by $T$. $\square$

See the [slot calculation and source comparison](../../proofs/slot-entropy.md).

**Corollary (many experts without the cap).** For each $T,d,B$ in the stated ranges a single policy, given only these parameters, satisfies on every fixed joint table with $U=UB(S)$ and $L_U=T/\sqrt{T/U+B}$
$$
 \mathbb E R_T\le\min\{T,(2U+3\sqrt2 L_U)\sqrt{\ln d}\}.
$$
Thus advance knowledge of the physical cap does not change the minimax order. This proof gives no running-time guarantee. We next attain the order without computing the array.

**Proof.** Write $x=\ln d$. First prepare a public rule for each remaining length $1\le m\le T$, with local labels $1,\ldots,m$. Use fresh copies and the preceding publisher with $\rho=B/(2T)$ for $0<B<T$, or full publication with $\rho=1$ for $B=T$. Retain the original $T,B$ even for $m<B$. Under any prior on **all** length-$m$ joint tables, use the posterior of the best fixed expert on this segment, breaking ties by least index. Prior to cutoff, the slot argument above costs at most $\sqrt{m(1-\rho)x/(2\rho)}$ beyond $\mathbb E\sum_s Q_s$, where $Q_s^2=\sum_{k=s}^{b_s}a_k$ and $a_k$ is the conditional entropy drop on the sampled record. Neither localization nor the two slot cancellations use a physical ceiling. By the tower property,
$$
 \mathbb E\left[\sum_{k=j}^m a_k\mid\mathcal F_j\right]=H(p_j)-\mathbb E[H(p_{m+1})\mid\mathcal F_j]\le x.
$$
Let $c_0=0$ and let $c_j$ be the physical cost of the first $j$ local labels. As in the two-expert adaptation proof, $c_j$ is nondecreasing and known before batch $j$. Expanding $c_k$ in increments in $A=\sum_k c_ka_k$ therefore gives $\mathbb E A\le x\mathbb E c_m$. Each chain of the first $h$ labels has disjoint actual intervals, even when the last extends beyond $h$, and $c_s\le c_k$ on $[s,b_s]$. Hence $\sum_{s\in D}c_s Q_s^2\le A$ on such a chain. Pairing with the prefix allocation gives $\sum_{s\le h}\sqrt{c_s}Q_s\le c_h\sqrt A$. Summing by parts with $1/\sqrt{c_s}$ yields
$$
 \sum_s Q_s\le\sqrt A\sum_s(c_s-c_{s-1})/\sqrt{c_s}\le2\sqrt{Ac_m},
 \qquad \mathbb E\sum_s Q_s\le2\sqrt x\,\mathbb E c_m.
$$
For $B<T$ print only the first $B$ successes in delivery order, ties by label, and play expert $d$ after visible fill, including exact fill. The count has mean before censoring $m\rho\le B/2$ and variance no greater. As in the hard-budget coupling, the chance of at least $B$ successes is at most $2/(B+2)\le1/\sqrt{2B}$. Sampling and cutoff thus cost at most $2T\sqrt{x/B}$ together; both costs vanish with full publication. Subtract $2c_m\sqrt x$ and the applicable surcharge in each table column. With the fixed publisher averaged inside the entries the prior responses have nonpositive shifted mean for every prior. Finite minimax gives one public-record array per length satisfying the bound table by table.

For $0<B<T$ switch at the first $a$ with $B|P_a|>T$, or take $a=T+1$ if none. Use $a=T+1$ at zero budget and $a=1$ at full budget. Before $a$ publish nothing and use first-free BOLD. On the $j$th use of a private copy play exponential weights on its own past cumulative losses with $\eta_j=2\sqrt{x/j}$. For $F_\eta(S)=-\eta^{-1}\ln(d^{-1}\sum_i e^{-\eta S_i})$, the played loss is at most the increment of $F_{\eta_j}$ at that rate plus $\eta_j/8$, since the second derivative of the log moment generating function is a tilted variance at most $1/4$. Convexity of the log average exponential and its value zero at rate zero make $F_\eta$ nonincreasing in $\eta$. Thus a list of length $r$ pays at most $x/\eta_r+\sum_{j\le r}\eta_j/8\le\sqrt{rx}$ beyond any fixed expert, including a last loss still in transit. With $n=a-1$ and prefix peak $W_n$, this costs at most $\sqrt{nW_n x}\le\sqrt2 L_U\sqrt x$ by $W_n\le U$ and $BW_n\le T$.

At a crossing use the prepared rule for $m=T-a+1$ thereafter. Discard prefix labels even on late returns, both for publication and in the local public record, keeping all suffix ticks including empty ones. The crossing is reconstructed from public counts and the remaining length is known then. For each fixed table this gives exactly the record of the reindexed suffix game. Its cost is at most $U$ by restriction of rows, extension by zeros and merging coincident rows. Excess over the global winner on that suffix is at most excess over the suffix winner. At an intermediate-budget crossing $B>T/U$, so $T/\sqrt B\le\sqrt2 L_U$. Add the bounds against the global winner and truncate at $T$. $\square$

See the [unknown-cap proof, comparisons and failed shortcut](../../proofs/unknown-cap.md).

## Polynomial bit time without the cap

**Theorem.** For $T\ge256$, $d\ge2$ and $0\le B\le T$ integral, one mixture policy knowing only these parameters uses polynomial total bit time in $T,d$ and $O(T\log T)$ fair bits. For every fixed binary table of physical cost $U$, its expected regret against the best fixed expert is at most a universal constant times

$$\min\{T,\sqrt{\ln d}\,(U+T/\sqrt{T/U+B})\}.$$

The publication budget holds on every tape. No optimization oracle, visibility forecast, prior or cap is used.

**Proof outline.** Keep the outstanding-label switch. Double the planned lengths of private multiplicative-weight runs, using dyadic rates. On the public suffix, draw independent marks of probability $1/K$, where $K$ rounds $2T/B$ up to a power of two for intermediate budgets. Publish in return order with label ties; after visible fill, including exact fill, predict a fixed expert. Publish everything when $B=T$. Analyze the uncensored process first.

Let $D=\lceil\log_2 d\rceil$, and lift each mixture halfway to uniform for the potential only. In lifted coordinates set $h_i^2=\sum_j(z_{i+1,j}-z_{i,j})^2/(z_{i+1,j}+z_{i,j})$. Each pending label has a radius equal to the square root of $T^{-2}$ plus the energy of movements during its delay. Write $V$ for the total increase of all radii, retaining completed labels. Freeze the radii through $t-2$ rather than asking the new play to determine its own coefficients. This makes the response an approximate first-order condition for a smooth scalar objective. Its three terms reward smoothed separation from pending plays, subtract estimated released loss and penalize entropy relative to uniform. Bounded curvature lets rational ascent find the required first-order condition without solving a global optimization problem.

The delay Taylor remainder costs at most a constant times $V$ by using the smaller of a linear and a quadratic estimate. The lag leaves two uncharged diagonals, but the physical chains still give $\sum_t V_{t-2}h_t^2\ge V^3/(3U^2)-4V$. This absorbs the linear cost at order $U\sqrt D$. The remaining entropy penalty pays for the latest batch by a conditional log moment, not by assuming the next play independent of the batch. Couple to the censored run only after the expectation estimate. The [full proof](../../proofs/lagged-entropy.md), steps 1–8, includes the label-by-label telescope, the hard-budget coupling, public replay, integer precision and bit lengths. The algorithm is polynomial, not claimed practical. $\square$

### What can a fresh predictor reconstruct?

The private prefix is not a public algorithm. Two runs can agree on all assignments, release times and published vectors yet disagree on a private weight. This does not change when the switch occurs: the number pending is the number issued through the current decision less the number returned strictly earlier. After the switch the suffix uses no private prefix weight or loss. Reconstruct from the first crossing even if congestion subsequently falls.

Here is the order of operations for suffix decision $i$. Use printed suffix losses returned strictly before $i$, with their inverse sampling weights. Use pending centers other than $i$ and radii updated only through motion $i-2$. Solve with the fixed rational tie rule. Now add the motion from $i-1$ to $i$ to the labels that were pending **at** $i-1$, not just those still outstanding. In particular, a label returned immediately after $i-1$ can affect the new loss sum at $i$ but first contributes this motion to the penalty at $i+1$. A fresh predictor can therefore replay by induction. At intermediate budgets, publication within a release batch proceeds by label until the cap is reached. Even an exact fill triggers the fixed fallback on the next play. No suppressed loss or future mark is needed to detect that event.

This argument uses equality of public histories for suffix play only. The [decoder proof](../../proofs/decoder-replay.md) charges the arithmetic of replay from scratch, including all release batches. For the regret calculation only the **current** play in the uncensored run precedes the returning marks. Factoring the next play out of a conditional expectation would not be valid.

### Caps near the minimum and simultaneous adaptation

**Theorem.** Keep the many-expert model, with $T\ge256$, $d\ge2$ and $0\le B\le T$ integral, but now let the known real cap satisfy $\sqrt T\le C\le2\sqrt T$. Put $A=1+C-\sqrt T$, $Q=T/A$ and $x=\ln d$. Then
$$
 V_d(T,C,B)\asymp \min\{T,T\sqrt{x/(Q+B)}\}.
$$
The constants are universal. This is equivalent to retaining the additive $C$ inside the previous rate and replacing $T/C$ by $Q$, since $C\le2\sqrt2\,T/\sqrt{Q+B}$.

**Proof.** Write $e_s=b_s-s$. Every physical chain consists of disjoint closed tick intervals $[s,b_s]$. Pair $\sqrt{1+e_s}$ with each row of the fractional program and apply Cauchy–Schwarz. The column sums give $\sum_s\sqrt{1+e_s}\le\sqrt T\,UB(S)$. Subtract $T$ and use integrality of positive delays to obtain
$$
 \sum_s\sqrt{e_s}\le(1+\sqrt2)(A-1)\sqrt T.
$$

For $B<Q$ publish nothing. In BOLD always choose the first-created free copy and create one only if needed. Let $I_i$ be its lists in creation order, $n_i=|I_i|$, and $R_i=\sum_{j\ge i}n_j$. Whenever a list later than $i$ is used, list $i$ is waiting for a report from some $s\in I_i$ with $s<t\le b_s$. Thus $R_{i+1}\le\sum_{s\in I_i}e_s$ and $\sum_i\sqrt{R_i}\le\sqrt T+\sum_s\sqrt{e_s}$. Keeping the list bounds before averaging them, we have
$$
 \left(\sum_i\sqrt{n_i}\right)^2
 \le\left(\sum_i\sqrt{R_i}\right)\left(\sum_i n_i/\sqrt{R_i}\right)
 \le2\sqrt T\left(\sqrt T+\sum_s\sqrt{e_s}\right)=O(TA),
$$
where $n_i/\sqrt{R_i}\le2(\sqrt{R_i}-\sqrt{R_{i+1}})$. The private doubling rule above costs $O(\sqrt{n_i x})$ on each list against the same expert. Hence the total is $O(\sqrt{TAx})$. For $B\ge Q$ simply use the all-budget policy for cap $2\sqrt T$. Its bound is $O((\sqrt T+T/\sqrt B)\sqrt x)$ on this subclass. Both branches give the stated upper order, since regret never exceeds $T$.

For the converse take $h=\lfloor C-\sqrt T\rfloor$ uniform terminal holds, leaving other reports immediate. The unheld chain and held singletons cost at most $\sqrt{T-h}+h\le C$. Put $r=16T/\max(1,h)$ and $a=r+B\le48(Q+B)$. If $h=0$ all selections have at most $r$ earlier assignments. Otherwise, with the tape fixed, the conditional hold probability through $n=\lfloor T/2\rfloor$ is at most $2h/T$ and a selection is short or long before its hold is known. At most $n/r$ holds retire long lists, so the expected number of short selections is at least $(nh/T-n/r)T/(2h)=15n/32\ge T/5$.

Use the same uniform favorite law and Li–Li full-vector test as in the lower proposition with $\delta=\min\{1,\sqrt{x/a}\}/4$. Given holds and tape, a short selection uses at most $a$ distinct previous vectors including all publications. The fair-reference second moment is at most $\exp(4a\delta^2)\le d^{1/4}$, so its expected mass on the favorite is at most $d^{-3/8}<4/5$. All other decisions have nonnegative expected excess against that same favorite. Comparing with hindsight and averaging gives a fixed table for each policy with expected regret at least $T\delta/25$, as required. $\square$

**Corollary (one policy down to the minimum).** For every integer $T\ge256$, $d\ge2$, $0\le B\le T$, one mixture policy given only these parameters attains both minimax orders simultaneously for all real $\sqrt T\le C\le T$, in polynomial bit time and with $O(T\log T)$ fair bits.

**Proof.** For analysis run the first-created free rule privately to the end. Let $n_i(j)$ count uses through $j$, including those awaiting feedback, and put $\sigma_j=\sum_i\sqrt{n_i(j)}$, $M_j=\sum_i\lfloor\sqrt{n_i(j)}\rfloor$. Then $M_j\le\sigma_j\le2M_j$. The public assignment record determines $M_j$: add one exactly when the new list length is a positive square. The duration and tail inequalities above apply for every $U=UB(S)$ and give $\sigma_T^2\le5T(1+U-\sqrt T)$.

At $0<B<T$ use the private doubling predictors without publication until the first decision $a$ with $BM_{a-1}^2>T^2$, or $a=T+1$ if absent. The private history agrees with the analysis run up to $n=a-1$. Write $r=T/\sqrt B$, $Y=\min(\sigma_T,r)$. Since the last private issue increases the count by at most one, $M_n\le r+1$ even if the last issue is at $T$. Thus $\sigma_n\le4Y$, and the private bound costs $O(Y\sqrt{\ln d})$ against the global winner, including the last loss on each list even if pending. At a switch $r<M_n\le\sigma_T$, so $Y=r$.

Run the lagged public suffix from scratch with the original $T,B$, ignoring every private label even on late returns. The start depends only on dates and is replayable by integer comparisons. Before using any width comparison, the lagged calculation charges $O(U\sqrt D)$ for physical delay, $D=\lceil\log_2 d\rceil$: use zero demand on discarded labels in the row bound. The independent marks are still fresh at delivery in the uncensored calculation. For $D\le B$ the entropy and sampling terms $H\ln d+4T(K-1)/H$ and subsequent visible-fill coupling cost $O(T\sqrt{D/B})=O(Y\sqrt D)$. For $D>B$ at a switch use $T<Y\sqrt D$. No private prediction is replayed. The same publication cutoff, including fallback after exact fill, and rational solver apply. At zero budget stay private with $Y=\sigma_T$; at full budget start publicly at one with no sampling cost. The extra counters and squared threshold test use $O(\log T)$ bits per integer.

Setting $Q_U=T/(1+U-\sqrt T)$ gives $(Q_U+B)Y^2\le6T^2$. Hence expected regret is $O(\min\{T,\sqrt{\ln d}(U+T/\sqrt{Q_U+B})\})$. Replace $U$ by $C$ by monotonicity. Below $2\sqrt T$ the second term absorbs $C$ up to a constant; above it $T/C\le Q_C\le2T/C$. The preceding lower bounds allow knowledge of $C$. $\square$

The [full argument](../../proofs/square-counter.md) includes the integer test, endpoint conventions and a case in which switching at peak congestion gives a loose charge. For the regret comparison and detailed replay see [the burst proof](../../proofs/burst-regret.md).

**A short burst separates the switches.** Specialize the polynomial peak-width policy above to two experts. For even $k\ge4$, take $T=k^4$, $B=2k^3$ and $b_s=\max(k,s)$. Each of $k$ chains gets one burst label and $1/k$ of every later label. Thus the physical cost is at most $C_k=\sqrt{T-k+k^2}<\sqrt T+1/2$. The preceding theorem and corollary give minimax order $k^2$ on the class of cost at most $C_k$ and attain it with the square counter. On these dates its final private count is $\lfloor\sqrt{T-k+1}\rfloor+k-1<T/\sqrt B$. In contrast, some fixed binary loss table gives the peak-width policy expected regret at least $3(T-k)/(32\sqrt B)$.

**Proof.** Give both experts zero loss through $k$. The peak rule switches at decision $k/2+1$, since it includes the current issue and uses strict inequality. At the end of $k$ only marked labels from the switch onward can consume slots. Every subsequent decision still uses a fresh issuer. Fix its tape and a decision $j>k$. If already visibly full it plays expert two, even after exact fill. Otherwise replay from the crossing, reading each printed post-burst pair before $j$ once. Indeed, past timed labels fix the centers and printed values fix the released sum. Earlier replayed plays fix all radii through motion $i-2$ at solve $i$; the same rational comparisons give the same play, after which motion $i-1$ updates the labels pending at $i-1$, including those just returned. This induction uses no private value. Thus at most $B$ earlier post-burst bits suffice, including all indirect dependencies.

Use the bounded-query test of Li and Li (Appendix D.1), with the following constants. Given a fair sign $h$, take independent post-burst signs $Y_s$ of mean $h\delta$, $\delta=1/(2\sqrt B)$, and losses $((1+Y_s)/2,(1-Y_s)/2)$. For an independent uniform post-burst decision, the likelihoods relative to fair answers on the $q$ distinct queries are $L_\pm=\prod_r(1\pm\delta Y_{s_r})$. Their product is $(1-\delta^2)^q\ge3/4$. Since $E_0\max(L_+,L_-)\le2$, Cauchy–Schwarz gives $E_0\min(L_+,L_-)\ge3/8$. The two wrong-expert masses for a common transcript sum to one, so their sign-averaged expectation is at least $3/16$. The current sign is fresh conditional on $h$ and the past. The expected excess over the expert favored by $h$ is therefore at least $3\delta/16$ per post-burst decision on average. Hindsight can only improve on that expert. Averaging over the table law gives a fixed table with the claimed regret over the learner's tape. This is a failure of the specified peak policy, not a lower bound for all policies using a switch. $\square$

## AI usage (draft for author review)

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

Korotin, V’yugin and Burnaev. Adaptive Hedging under Delayed Feedback. https://arxiv.org/abs/1902.10433v1.

Khashayar Gatmiry and Jon Schneider. Adversarial Online Learning with Temporal Feedback Graphs. arXiv:2407.00571v1 [cs.LG], 30 June 2024.

Pooria Joulani, András György and Csaba Szepesvári. Online Learning under Delayed Feedback. In Proceedings of the 30th International Conference on Machine Learning, Atlanta, Georgia, USA, 2013. JMLR: W&CP, volume 28, 9 pp. https://proceedings.mlr.press/v28/joulani13.pdf

Shaoang Li and Jian Li. The Direction of Feedback Can Determine Online Learnability. arXiv:2612.33697v1 [cs.LG], 20 December 2026.

Konstantina Mellou, Marco Molinaro and Rudy Zhou. The Power of Migrations in Dynamic Bin Packing. arXiv:2408.13178v1 [cs.DS], 23 August 2024.

Dirk van der Hoeven, Hédi Hadiji and Tim van Erven. Distributed Online Learning for Joint Regret with Communication Constraints. arXiv:2102.07521v2 [cs.LG], 25 October 2021.

Pavel Zorin-Kranich. Martingale inequalities. Lecture notes, University of Bonn, winter term 2021/22. arXiv:2404.17197v1 [math.PR], 26 April 2024.
