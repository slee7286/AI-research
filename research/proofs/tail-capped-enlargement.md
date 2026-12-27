# One enlarged scale rules out every eventual constant

27 December 2026 · [D3 trial](../experiments/tail-capped-mass-enlargement.md) · [Manuscript](../paper/last-iterate-sgd/README.md) · [Source checks](../experiments/tail-capped-mass-enlargement-sources.json). Written proof, maturity 2. The second derivation is by the same integrator. Neither a priority verdict nor a formal or external review.

## 1. Claim and strongest objection

On the positive integers call $L$ admissible if each $L_n$ is finite and positive, $L$ is nondecreasing and $L_n/n$ is eventually nonincreasing to zero. Write $B_n=(L_n/n)^{1/4}$ and $w_n=1/(nL_n)$. Assume $\sum_n w_n=\infty$.

**Lemma.** There is an admissible $M$ depending only on $L$ with $\sum_n1/(nM_n)=\infty$ and $M_n/L_n\to\infty$.

The difficulty is preserving two opposite monotonicities, not merely slowing a divergent series. On stretches where $n/L_n$ is constant, any increasing multiplier must actually be constant if the enlarged ratio $M_n/n$ is not to increase. One cannot presume these stretches have bounded length. An unbounded ratio along a chosen sparse subsequence might miss every hard iterate.

**Test of the shortcut.** Start at $L_1=1$ and keep $L$ constant except at $n=2^j$, $j\ge2$, where $L_n/L_{n-1}=n/(n-1)$. The product stays bounded because its log is at most $\sum_{j\ge2}1/(2^j-1)<\infty$. The mass diverges by comparison with the harmonic series. The ratio $L_n/n$ decreases to zero with equality at each jump. Multiplication by strictly increasing partial sums alone makes that ratio increase at every jump. This falsifies naive reweighting, not the lemma.

## 2. The registered construction

Use $r_n=n/L_n$. Choose $N$ so that $r_n\ge1$ and $r_{n+1}\ge r_n$ for all $n\ge N$. In particular $r_n\to\infty$. Write $S_{N-1}=1$ and $S_n=1+\sum_{j=N}^n w_j$ on the tail. Here $S$ denotes mass, **not** cumulative SGD steps. Put $h_n=1$ through $N$ and then

$$
 h_n=\min\left\{S_n,\sqrt{r_n},h_{n-1}\frac{r_n}{r_{n-1}}\right\},
 \qquad M_n=L_n h_n\quad\text{for all }n.
$$

All terms are finite and strictly positive at each index. The two external caps dominate one at $N$ and do not decrease. Inductively both dominate $h_{n-1}$ and so does the third candidate. Thus $h_n$ never decreases and $M_n$ is nondecreasing, including across $N$. The third candidate forces $h_n/r_n\le h_{n-1}/r_{n-1}$ for $n>N$. Since $0<M_n/n=h_n/r_n\le1/\sqrt{r_n}$ there, the enlarged clock tends to zero. A finite prefix need not obey this second monotonicity.

**Separation on the entire tail.** For any $C>0$ choose $m\ge N$ with $S_m,\sqrt{r_m}\ge C$. At every $n\ge m$,

$$
 h_n\ge\min\{C,h_m r_n/r_m\}.
$$

This holds at $m$. For the induction step multiply the lower bound by $r_{n+1}/r_n\ge1$ and take the minimum with two numbers at least $C$. Eventually $h_m r_n/r_m\ge C$, and stays so. Thus $h_n\to\infty$, with no growth-rate or strict-increase assumption on $r$.

**Divergence.** We have $1/(nM_n)=w_n/h_n\ge w_n/S_n$ on the tail. Take $m_0\ge N$ and recursively choose the first $m_{j+1}>m_j$ for which $S_{m_{j+1}}\ge2S_{m_j}$. These indices exist and tend to infinity. On each disjoint interval,

$$
 \sum_{n=m_j+1}^{m_{j+1}}\frac{w_n}{S_n}
 \ge\frac{S_{m_{j+1}}-S_{m_j}}{S_{m_{j+1}}}\ge\tfrac12.
$$

Large overshoots cannot hurt this lower bound. This proves the lemma.

## 3. Independent formula and mass check

Divide the recursion by $r_n$. The resulting running minimum has the closed form

$$
 \frac{h_n}{r_n}=\min\left(\{1/r_N\}\cup
 \{S_i/r_i,\ 1/\sqrt{r_i}: N<i\le n\}\right).
$$

The initialization is $1/r_N$, **not** the minimum of the external ratios at $N$. Conversely adjoining the two new entries at each index gives exactly the recursion. The minimum cannot increase. After multiplication by $r_n$ every old entry is nondecreasing in $n$, and the two new values are at least the previous multiplier. For fixed $C$, all terms introduced after sufficiently large $m$ contribute at least $C$ after multiplication, since $r_n/r_i\ge1$ and both caps exceed $C$ there. The finitely many earlier positive entries multiplied by $r_n$ tend to infinity together. This independently rules out a bounded multiplier or infinitely many returns below $C$.

On a flat stretch of $r$, the multiplier freezes by the third candidate; on a flat stretch of $L$, it can grow by at most $n/(n-1)$ at each step. The checks concern every adjacent pair, so alternating stretches and their seams cause no exception. If $r_N=1$ or $N=1$ the same initialization works. Inclusion of $w_N$ in $S_N$ does not change $h_N$. The model permits plateaus but excludes a permanently bounded clock $r$.

For a second proof of divergence, $w_n\le 1/(nL_1)\to0$, so $S_n/S_{n-1}=1+w_n/S_{n-1}\le2$ eventually. Then

$$
 0\le\log S_n-\log S_{n-1}\le w_n/S_{n-1}\le 2w_n/S_n.
$$

Sum and use $S_n\to\infty$. The upper bound on the **log increment** gives the required lower bound on accumulated mass. Reversing this comparison would not suffice.

## 4. Transfer and equivalence

Use exactly the [lower theorem](../paper/last-iterate-sgd/lower-bound.md#theorem) with $M$. Its clock $T_n=(M_n/n)^{1/4}$ is positive, eventually nonincreasing to zero, and $M$ is nondecreasing with divergent mass by §2. For each fixed sequence of finite nonnegative deterministic steps $a_k$, the branch is chosen from $\sum_k(a_k/T_k)^2$, **not** the old energy. No equivalence of energies is needed. The [finite case](weighted-movement.md#5-finite-energy-a-single-staircase) chooses the staircase once from strict prefixes $\sum_{k<n}a_k$. The [infinite case](weighted-movement.md#6-infinite-energy-the-post-update-gap) produces $\Delta_{k+1}\ge T_k\ge T_{k+1}$ on infinitely many late designated draws a.s. Neither case substitutes an average, an expected gap, a time-varying objective or an instance depending on a desired constant.

The result is one objective and one protocol on the original square, chosen after the schedule and before any draws. On their single probability-one event there are arbitrarily late $n$ with

$$
 \frac{\Delta_n}{B_n}\ge\frac{T_n}{2B_n}=\tfrac12 h_n^{1/4}.
$$

For any finite positive threshold $C$, eventually $h_n>(2C)^4$. There are witnesses after that cutoff and after any proposed burn-in. This is a deterministic implication on each path of the same event, so even a path-dependent finite constant and cutoff fail. Equivalently the infinite-limsup event is the countable intersection over positive integers $j,k$ of $\bigcup_{n\ge k}\{\Delta_n>jB_n\}$, hence measurable. No intersection over schedules, instances or uncountably many thresholds is needed.

Conversely, finite mass gives [D4](upper-attribution.md#4-short-deduction-from-the-intermediate-estimates) with steps $1/(kB_k)$ on this same class. The schedule is fixed before all instances and the limit holds a.s. on each instance separately. Little-o implies big-O pathwise. The preceding paragraph excludes big-O when mass diverges. These are the three implications; no converse about SGD follows merely from the scalar movement equivalence. The [main text](../paper/last-iterate-sgd/README.md) gives the full model and both proof branches together.

## 5. Attribution and limits

**Prior statement.** Ou, Paudice and Wang (OPW), v1, Definitions 2.1–2.2 and (2.1) p. 4, Assumption 6 and Theorem 4.1 p. 10, put a different fixed box and instance before every finite predictable policy and exclude almost-sure little-o at $n^{-1/4}\log(e+n)^{-p}$ for $p>0$.[1] Appendix E pp. 35–38, especially (E.1)–(E.3) and (E.10)–(E.13), gives infinite normalized limsup there, using prescribed times in the finite-energy case.[1] Our deterministic-schedule scope is narrower, and the instance order is weaker. Those negative log powers are not this admissible class. No implication from comparing exponents alone. The history showed v1 at inspection.[2]

**Divisor, not constrained enlargement.** Niculescu and Prăjitură, §2, Lemma 2 p. 2, record the classical divergence of a positive divergent series divided term by term by its inclusive partial sums, attributing the observation to Abel.[16] Prepend one to the tail of $w$ and delete that single summand after applying the lemma: this gives exactly the mass comparison for $S_n$. We checked their v1 text, not Abel's original publication.[15][16] OPW Lemma E.2 (E.8), p. 36, uses a different divisor, the **square root** of one plus accumulated truncated mass, for recurrent shocks.[1] Neither displayed comparison by itself enforces nonincrease of $M_n/n$. The extra step audited here is to cap the multiplier while proving whole-tail separation. It could be an elementary consequence of broader comparison results. No priority claim for the cap or combined theorem.

**Scope.** No new argument about adaptive policies, stationary sample losses, a universal instance, arbitrary irregular positive targets outside the hypotheses or formal verification. The proposed concave interpolation was not needed and was not tested. Reopen for a failed invariant, oracle or indexing mismatch, a missing hypothesis in an imported step, or an aligned prior implication; the last changes attribution, not necessarily correctness.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
[15] https://arxiv.org/abs/1201.5156
[16] https://arxiv.org/pdf/1201.5156v1
