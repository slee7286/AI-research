# One published vector, many experts · 31 December 2026

[Decision](../experiments/square-integrated-anonymous-proof-audit.md#review-colt) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

Write $x=\ln d$, $q=T/C$, $L=T/\sqrt{q+B}$. For every integer $T\ge256$, every integer $d\ge2$, every real $2\sqrt T\le C\le T$ and every integer $0\le B\le T$,
$$
 V_d:=\inf_{\pi\ \mathrm{legal}}\max_{(\ell,b):\,UB(S)\le C}
 \mathbb E_\pi\left[\sum_{t=1}^T\langle p_t,\ell_t\rangle-\min_{i\in[d]}\sum_{t=1}^T\ell_{ti}\right]
 \ \ge\ \frac1{612}\min\{T,\sqrt{x}(C+L)\}.
$$
Here the expectation on a fixed input is over the policy's tape, and a pure prediction is a simplex vertex. The two laws below are each fixed without knowing the policy; the hard table extracted from a law may depend on the policy but not its realized tape. This is a cap-class lower bound, not a bound on every schedule. Full vectors do not remove the scarcity term: under the testing law, for each candidate favorite only one coordinate changes distribution. In contrast, the delay obstruction hides a different bit in each batch, with one expert matching all bits.


Control. M (at registration) = research/paper/colt/manuscript.md:11–17,33–54 (SHA-256 `3f6a983889ef2e33de4710dcf896cf1f2c6e46c917de8329100e67bfa83eeba9`). Only replace pairs by binary $d$-vectors and extend the action and fixed comparator accordingly. The learner knows $T,d,C,B$, not the table. Losses and dates may be related in the input class. Each round is assigned irrevocably before prediction to a new copy (allowed even if another is free) or one whose last report has returned. A vector goes to its issuer at the end of integer round $b_s\in[s,T]$. All timed arrival batches, even empty ones, are public through $t-1$ at decision $t$. A publisher may share returned labeled vectors, at most $B$ distinct labels on every run. Indices, timing, order, repeats, silence and routing depend only on time, assignments, available arrival metadata and input-independent randomness, not values or predictions. The selected copy sees its own returned vectors, tape and public record including current assignment and publications to date. No private relay by actions, state or tape cursor; actions do not affect reports.

1. **Physical certificate rule.** Use $S_t=\{s:b_s<t\}$ whether or not values are printed. Each chain has $b_s<t$ for every earlier/later pair $s,t$. A partition into such chains certifies cost at most the sum of the square roots of the part sizes: extend each to a maximal chain, put ones only on its original columns and zeros elsewhere, and add contributions in coincident rows. Columns sum to one and the triangle inequality controls the sum of row Euclidean norms. This concerns actual dates, not a policy's effective observation graph.

2. **Delay law, even with every return public.** Put
$$
 m=\lfloor\min\{\log_2 d,q^2\}\rfloor,\qquad w=\left\lfloor\frac{C}{2\sqrt m}\right\rfloor,\qquad P=T-mw.
$$
Both entries of the minimum are at least one. Thus $1\le m$, $2^m\le d$, $m\ge\tfrac12\min\{x,q^2\}$. Also $C/(2\sqrt m)\ge C^2/(2T)\ge2$, whence $w\ge C/(4\sqrt m)$, and $mw\le C\sqrt m/2\le T/2$. Use $P$ immediate zero vectors followed by $m$ batches of $w$ labels. All labels of batch $j$ return after the prediction at $P+jw$. The prefix is one chain; the labels in any one position across the batches form another. Therefore $UB(S)\le\sqrt P+w\sqrt m\le\sqrt T+C/2\le C$ on every input.

   Give the experts all binary strings of length $m$, duplicating any string for extra experts. Draw $m$ independent fair bits in advance. In batch $j$ the loss of expert $i$ is the indicator that its $j$-th bit disagrees with bit $j$ of the draw, repeated unchanged across the batch. Even with the schedule known and every returned vector available, the current bit is independent of all observations and the tape up to and including the last prediction in its batch. Every mixture pays $1/2$ in expectation at each such prediction. A single expert, not a succession of batch winners, has zero total loss. Hence, writing $D=\min\{T,C\sqrt x\}$,
$$
 \mathbb E R_T=mw/2\ge C\sqrt m/8\ge D/(8\sqrt2)\ge D/12.
$$
A single hidden suffix bit as in M:58 pays only order $C$ regardless of duplication; it cannot on its own certify the growing factor. The batch count is truncated to fit the horizon, not to require a power-of-two expert count.

3. **Scarcity law and cap.** Separately take $h=\lfloor C/2\rfloor$, a uniform $h$-subset of the $T$ labels and indicators $U_t$ of membership. Hold those reports to the end of $T$, returning every other report immediately. The unheld chain and $h$ singletons cost at most $\sqrt{T-h}+h\le C$ pointwise by step 1, including when $T$ is held and its date is indistinguishable from an immediate return. Independent Bernoulli holds would not enforce a pointwise cap in general. Set $n=\lfloor T/2\rfloor$, $r=16T/h$ (the private cutoff called $d$ at M:62), $a=r+B$, and
$$
 \delta=\tfrac14\min\{1,\sqrt{x/a}\}.
$$
Independently of the holds, draw $H$ uniformly on $[d]$. Given $H$, draw all loss entries independently, with mean $1/2-\delta$ at expert $H$ and $1/2$ elsewhere. The whole table precedes play. Independence here is a choice of hard law, not a restriction on the adversary.

4. **Count short selections, not completed histories.** Fix the entire exogenous tape. Let $K_t$ count earlier assignments of the copy chosen for $t$, all already returned by legality. Write $A_t=1\{K_t\le r\}$. At $t\le n$, previous indicators determine availability, the timed metadata, assignments and publication choices through selection, so $A_t$ is determined before $U_t$ is revealed. The conditional hold probability is $(h-\sum_{s<t}U_s)/(T-t+1)\le2h/T$ and can be zero. A hold at a long selection retires its issuer through the last prediction. Distinct such retirements use disjoint sets of more than $r$ past assignments each, hence $\sum_{t\le n}U_t(1-A_t)\le n/r$ pathwise. This remains true if a copy is saved for later or many fresh copies are opened. Consequently
$$
 \frac{2h}{T}\mathbb E\sum_{t\le n}A_t\ge\mathbb E\sum_{t\le n}U_t A_t
 \ge nh/T-n/r=15nh/(16T).
$$
There are at least $15n/32\ge15(T-1)/64\ge T/5$ short selections in expectation. This is the serial argument at M:60–68. It neither charges public prints to private lists nor conditions on final list membership, which would reveal survival.

5. **The full-vector information inequality.** Now fix the hold set and tape, not any values. The entire routing and publication schedule, including all negative timing information, is then fixed independently of $H$ and the loss draws. At $t$ take the union $I_t$ of the selected copy's previous labels and all labels printed by that decision. Every such label is strictly earlier. Replay the copy's earlier decisions in order using prefixes of that record, its own returned values and the same tape. No other copy's private state or action is an input. Thus the prediction is a function of values on this union and fixed data; repetitions and private/public overlap supply no fresh draws. On $A_t=1$, $k=|I_t|\le r+B=a$. Even revealing the entire union cannot make the following test easy.

   Against the reference $Q$ of independent fair entries on these $k$ full vectors, the likelihood under $H=i$ is
$$
 \Lambda_i=\prod_{s\in I_t}\bigl(1+2\delta(1-2\ell_{si})\bigr),\qquad
 \mathbb E_Q\Lambda_i^2=(1+4\delta^2)^k\le e^{4a\delta^2}\le d^{1/4}.
$$
The other $d-1$ coordinates cancel in this likelihood, not in the learner's view. This is Li and Li v1, Appendix D.1 (19) **and D.2, final lower-bound paragraph**, with gains $1-\ell$, their $K=d$ and the actual integer $k$ bounded by the real $a$. We use the displayed argument, not an integer-budget theorem with a rounded parameter. For a prediction $p_t$ the average mass on the favorite, conditional only on holds and tape, satisfies
$$
 \mathbb E[p_{t,H}]=\frac1d\mathbb E_Q\sum_i p_{t,i}\Lambda_i
 \le\frac1d\mathbb E_Q\max_i\Lambda_i
 \le\frac1d\sqrt{\sum_i\mathbb E_Q\Lambda_i^2}
 \le d^{-3/8}\le2^{-3/8}<4/5.
$$
This includes $k=0$, pure actions and arbitrary mixtures. It is not a bound at each realized posterior. No factor of $d$ multiplies the sample count.

6. **Do not lose the comparator on the long decisions.** Given $H$, holds, tape and prior values, the current vector is fresh. Expected excess over the same expert $H$ is $\delta(1-p_{t,H})$. This is nonnegative even outside the short selections and in the second half, and at least $\delta/5$ on a short selection after averaging its values and $H$. Hindsight pays no more in total than $H$ on each realization. Steps 4–5 give $\mathbb E R_T\ge T\delta/25$. Since $C\ge32$, $h\ge C/2-1\ge4C/9$, so $a\le36q+B\le36(q+B)$. With $F=\min\{T,L\sqrt x\}$ this yields
$$
 \mathbb E R_T\ge\frac{T}{100}\min\{1,\sqrt{x/a}\}\ge F/600.
$$
The truncation in $\delta$ is essential: even when $x\ge a$ the means remain valid and $4a\delta^2\le x/4$.

7. **Worst fixed table and joint saturation.** For each policy take the average of its fixed-table expected regret under each finite law. Some table in each support reaches that law's bound over the tape. Thus the worst-table expectation $K$ is at least $\max\{D/12,F/600\}$, not the sum of regrets on two tables. Since $\min\{T,(C+L)\sqrt x\}\le D+F\le612K$, the claim follows upon taking the infimum. This also covers joint saturation when neither term alone reaches $T$.

## Attribution and boundary

Gatmiry and Schneider, arXiv:2407.00571v1 §3.2 (3), Algorithm 1 and Corollary 1: physical program, graph and allocation available, not a causal unknown-graph policy. Joulani, György and Szepesvári (PMLR 28, BOLD) supply the free-copy precedent. Mellou, Molinaro and Zhou (arXiv:2408.13178v1 Appendix D Lemma 9) motivate hidden holds. Li and Li, arXiv:2612.33697v1 pp. 22–23, give the favorite test itself, **including full vectors**. See [manuscript references](../paper/colt/manuscript.md#references). The contribution under test is how to put that test on predictable short selections in this private/public transcript and combine it with a physically affordable batch code. Not an upper bound or a claim about every graph. Value-dependent publication or even value-dependent silence invalidates the fixed-union reduction.
