# Physical slack prices repeated occupation, not peak width

[Decision and independent check](../experiments/square-anonymous-print-equivalence.md#review-colt) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with analysis, checks and drafting. The AI integrator independently reconstructed the argument and edited this record. Not human or formal verification. No priority claim.

The proposed interpolation matches, for all integer dimensions d ≥ 2. Write M = [the manuscript](../paper/colt/manuscript.md) at registration. For every integer T ≥ 256, real known √T ≤ C ≤ 2√T and integer 0 ≤ B ≤ T, put

$$
 x=\ln d,\quad \Delta=C-\sqrt T,\quad A=1+\Delta,\quad Q=T/A,\quad L_*=T/\sqrt{Q+B},\quad F=\min\{T,L_*\sqrt x\}.
$$

Then, in the model of M:11–17,33–45,329–331 at registration,

$$
 F/700\ \le\ V_d(T,C,B)\ \le\ 80 F.
$$

In particular the order is also $\min\{T,(C+L_*)\sqrt{x}\}$: since $Q+B\le2T$, $C\le2\sqrt2 L_*$. The physical term need not have a separate lower law here. This is an order result, not the old constants with a changed denominator.

Precisely, the infimum is over legal policies for the known tuple, then the maximum over fixed joint tables of binary d-vectors and integer end-of-round dates $s\le b_s\le T$ satisfying physical $U=UB(S)\le C$ individually. The objective is policy-expected $\sum_t\langle p_t,\ell_t\rangle-\min_{i\in[d]}\sum_t\ell_{ti}$. Dates and losses may be related. Before prediction choose irrevocably a free or new copy, even if others are free. Play a simplex mixture or vertex; actions do not affect feedback. The issuer receives its own vector after play at its date. All timed arrival labels, including empty batches, are public through t−1. Publish only returned labeled vectors, at most B distinct labels on every tape. Routing and all publication choices (order, indices, timing, repetitions and silence included) use only time, available arrival metadata, assignments and exogenous randomness, not values or actions. The selected copy sees its own returned vectors, the tape and the public record including current assignment and publications to date. No relay by state, actions or random cursor. One causal policy works for every table in the class; for every policy some fixed table works in expectation over its tape, not chosen in response to the realized tape.

## 1. Delay slack

Physical slack controls a sum over labels, not just a peak. Set $e_s=b_s-s$. This is exactly the number of later labels incomparable to s: $s<t\le b_s$. The closed tick intervals $[s,b_s]$ of a physical chain are disjoint. Hence $\sum_{s\in D}(1+e_s)\le T$ for each chain D. For any feasible fractional row allocation in M:38–43, use the unit column sums and rowwise Cauchy–Schwarz:

$$
 \sum_s\sqrt{1+e_s}=\sum_D\sum_{s\in D}\lambda_{Ds}\sqrt{1+e_s}
 \le\sqrt T\sum_D\|\lambda_D\|_2.
$$

Minimize and subtract T. For integer $e\ge1$, $\sqrt e/(\sqrt{1+e}-1)=\sqrt{1+1/e}+1/\sqrt e\le1+\sqrt2$; zeros cost nothing. Thus

$$
 M_e:=\sum_s\sqrt{e_s}\le(1+\sqrt2)(U-\sqrt T)\sqrt T\le(1+\sqrt2)\Delta\sqrt T.\tag{1}
$$

In particular equality at the minimum forces every return immediate; conversely the all-immediate chain attains it. The inequality is for the fractional optimum itself. No integral partition is substituted for a lower bound on U.

## 2. Tail occupancy

Keep the list sizes before the BOLD Jensen step. Publish nothing and always choose the earliest-created free copy, opening a new one only if all are busy. Index nonempty lists $I_i$ by creation, $n_i=|I_i|$, $R_i=\sum_{j\ge i} n_j$, and append a zero tail. Whenever a decision goes to j > i, copy i has already been created and is pending from a unique assignment $s\in I_i$, with $s<t\le b_s$. Thus every time in the tail after i is covered by the busy ticks of i:

$$
 R_{i+1}\le\sum_{s\in I_i}e_s,\qquad
 \sum_i\sqrt{R_i}\le\sqrt T+\sum_i\sum_{s\in I_i}\sqrt{e_s}=\sqrt T+M_e.\tag{2}
$$

One decision can be covered at several ranks; they use different labels. This handles simultaneous holds. No list sizes are sorted or predicted. Since $n_i=R_i-R_{i+1}$, $n_i/\sqrt{R_i}\le2(\sqrt{R_i}-\sqrt{R_{i+1}})$. It follows that

$$
 \left(\sum_i\sqrt{n_i}\right)^2
 \le\left(\sum_i\sqrt{R_i}\right)\left(\sum_i n_i/\sqrt{R_i}\right)
 \le2\sqrt T(\sqrt T+M_e)\le2(1+\sqrt2)TA.\tag{3}
$$

## 3. Legal upper policy

Causal upper. For $B<Q$ use step 2 with the private base from research/proofs/lagged-entropy.md:18–26, before that proof's width bound. For $D=\lceil\log_2 d\rceil\le4x$, each list restarts uniform multiplicative weights at planned block lengths $m=1,2,4,\ldots$, with largest reciprocal power of two $\eta\le\min(1/2,\sqrt{D/m})$; multiply weights by $1-\eta$ on a one-loss. All previous list vectors are available at reuse. The log weight comparison gives $x/\eta+m\eta$ per block, at most $3\sqrt{mD}$ for $m>4D$; otherwise use $m\le2\sqrt{mD}$. The last started length is at most the list length, so the geometric sum costs at most $12\sqrt{Dn_i}$ even for an unfinished block. Sum against the same global expert. By (3) and $\sqrt{TA}=T/\sqrt Q\le\sqrt2 L_*$, the result is below $80L_*\sqrt x$.

For $B\ge Q$, run the existing known-cap policy for $C_0=2\sqrt T$, not a sampled policy whose large-budget premise was silently changed. Every input here is feasible there. By M:375–394 (research/proofs/slot-entropy.md:5–10,47–51), its upper bound is at most

$$
 3\sqrt x\left(2\sqrt T+T/\sqrt{T/(2\sqrt T)+B}\right)
 \le9\sqrt x\,T/\sqrt B\le9\sqrt2 L_*\sqrt x.
$$

Invoke the entire endpoint policy, including its private option. When it samples, marks are independent of values, delivery ties use label order, and the first B successes exhaust the slots. Fallback starts at the next decision even at exact fill. At B=T it prints all. Nothing here requires observing a suppressed mark or a private action. The trivial bound T yields the claimed truncation. Alternatively the per-table lagged policy M:423–441, research/proofs/lagged-entropy.md:5–12,108–126 gives the same order on this branch since $U\le2\sqrt T$ and $T/\sqrt{T/U+B}\le T/\sqrt B$. The explicit constant above uses the endpoint theorem, not an unspecified constant from the efficient policy. No large-cap theorem is reproved.

## 4. A hard input distribution

One feasible lower law. Use $h=\lfloor\Delta\rfloor$, $r=16T/\max(1,h)$, $a=r+B$. Choose a uniform h-subset of labels to return at T; all others return immediately. The unheld chain and h singletons extend to maximal rows (add on coincidence). They cost at most $\sqrt{T-h}+h\le C$ on every draw. This includes the empty subset, simultaneous holds and selecting T itself. No independent-count tail is being discarded. For h ≥ 1, $A<h+2\le3h$; for h = 0, $A<2$. Thus $a\le48(Q+B)$ without rounding a sample count up.

## 5. Counting short histories

Use the selection argument of research/proofs/many-experts.md:30–43 with this h, not its large-cap inequality $h\ge4C/9$. With the tape fixed, let $A_t$ indicate at most r previous assignments of the selected copy and $Z_t$ indicate a hold. For $t\le n=\lfloor T/2\rfloor$, $A_t$ is determined by earlier hold indicators before $Z_t$; the conditional hold probability is at most $2h/T$. A held long selection retires a distinct copy through the final prediction and uses more than r disjoint earlier assignments. Hence for h positive,

$$
 (2h/T)\mathbb E\sum_{t\le n}A_t\ge\mathbb E\sum_{t\le n}Z_tA_t
 \ge nh/T-n/r=15nh/(16T).
$$

There are at least $15n/32\ge T/5$ expected short selections. For h = 0 every selection is short; no division by zero. Optional fresh copies or saving a free copy cannot undo the count.

## 6. A single favorite

Independently of holds choose a uniform favorite H in [d]. Conditional on H all entries are independent Bernoulli losses of mean 1/2 except for mean $1/2-\delta$ in column H, where $\delta=\tfrac14\min\{1,\sqrt{x/a}\}$. Fix holds and tape, not values. Routing, every publication index and negative timing information are fixed. At a short selection the chosen copy can be replayed from at most $k\le r+B$ distinct earlier vectors (its previous labels union all public labels). Repeated reports and overlap count once. No current vector occurs. Under the all-fair reference law P the likelihood for H=i changes only column i. The Li–Li full-vector calculation, research/proofs/many-experts.md:43–63, gives

$$
 \mathbb E_P\Lambda_i^2=(1+4\delta^2)^k\le e^{4a\delta^2}\le d^{1/4},\qquad
 \mathbb E[p_{t,H}]\le d^{-1}\mathbb E_P\max_i\Lambda_i
 \le d^{-1}\sqrt{\sum_i\mathbb E_P\Lambda_i^2}\le d^{-3/8}<4/5.
$$

This is averaged over H and values, not a pointwise posterior claim. Freshness conditional on H gives expected excess $\delta(1-p_{t,H})$ against the same expert H, nonnegative also on long decisions. Hindsight can only lower the comparator loss. Therefore the law gives regret at least $T\delta/25\ge F/(100\sqrt{48})\ge F/700$. The finite law precedes learner coins. Averaging fixed-table expectations extracts a table for each policy. Saturation uses the clipped bias, not duplication of a single hidden suffix bit.

## 7. Transitions

Transitions. B=0 gives $\min\{T,\sqrt{TAx}\}$ in order. B of order Q balances the denominator terms; for B ≥ Q the scale is $\min\{T,T\sqrt{x/B}\}$ up to constants. B=T gives $\Theta(\min\{T,\sqrt{Tx}\})$, as does the whole budget range for bounded excess. The displayed F clips at $x\ge Q+B$; no sharp constant threshold for actual regret is asserted. When x is large, changing B need not improve the clipped order at the denominator balance. At C=2√T, Q differs from T/C by the factor $2\sqrt T/(1+\sqrt T)\in[1,2]$. No square horizon, dyadic dimension, integer cap or integral Q is needed.
