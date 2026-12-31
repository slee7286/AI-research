# Which states can still cover a given mean?

[Trial and independent checks](../experiments/square-iclr-direct-transfer-audit.md#review-anytime-memory) · Written proof, level 2.

In the [Bernoulli model](../unassigned/anytime-memory.md), let $L_t=\log(e+\log t)+\log 10$, $w_t=\min(1,\sqrt{L_t/t})$. A public-clock machine with $S_t$ persistent states, fresh coins and deterministic reports of width at most $Cw_t$ on every path covers the mean simultaneously at all times with probability at least 0.9 for each mean. Then, whenever $2Cw_n\le1/4$ and $C>0$,

$$\frac14+C\sum_{1\le t<n}S_tw_t\ \ge\ \frac{9}{1000C^3w_n^3}.$$

Consequently $\sup_t S_tw_t=\infty$ and $\max_{t<n}S_t=\Omega_C(n/L_n^2)$, since $\sum_{t<n}w_t\le2\sqrt{nL_n}$. These are **peak**, not pointwise, state bounds. Counting successes uses $t+1$ states with a stitched boundary, e.g. [Howard et al. v10](https://arxiv.org/pdf/1810.08240v10), Theorem 1 and Appendix A.1, geometric epochs, error proportional to $(j+1)^{-2}$ per epoch and sign, variance proxy $t$. The iterated-log gap in state count remains.

### Proof and prior mechanism

The node argument is closely related to [Hughes, *Sharp S^(2/3) law for decision graphs*, v2](https://zenodo.org/records/25803644), Lemma 4 and especially Remark 5, pp. 2–3. That preprint already uses variance, spread and three-factor Hölder. Indeed fixing each randomized transition table in advance gives a read-once graph for the test below, testing bit $t+1$ at layer $t$. For a fixed table the derivative of acceptance is its covariance with the centered sum divided by $u(1-u)$ by differentiation of the bit probabilities. Only the projection of that sum on the sink can contribute. Thus the all-size explained-variance bound in Remark 5 also gives the needed derivative order by Cauchy–Schwarz, then averaging tables. We give details directly with coins to make the reduction explicit. No claim to the node exponent or an independently certified sharp constant.

Fix $x\in[1/4,1/2]$. Count a path dead forever on its first report missing $x$. This is a test for the proof, not additional storage granted to the machine. Up to the $n$th bit there are at most

$$N_x=1+\sum_{1\le t<n}\sum_s {\bf1}\{x\in I_t(s)\}$$

live pre-observation nodes, counting time separately and folding any initial random choice into the first transition. Given a live state and time, the suffix law does not depend on discarded histories. This is where the assumptions on tapes and old outputs matter.

At bit bias $u\in[1/4,3/4]$ let $F(u)$ be the probability of survival through $n$. At each live node $z$ let $m_z$ be its mass and $a_z$ the difference of the two next expected survival values (one minus zero), including the fresh transition coins. Write $r=u(1-u)$. Differentiating the product of the affine killed kernels, one factor at a time, gives $F'=\sum_z m_z a_z$. The continuation value is a martingale ending at the survival indicator. Conditioning first on the next bit and summing its increment variances gives $r\sum m_z a_z^2\le F(1-F)$.

For two independent copies, conditional Jensen implies their expected absolute value difference cannot decrease. On collision at a live node it starts at zero; with probability $2r$ the next bits differ and then the conditional expected distance is at least $|a_z|$. Summing only these gains gives $2r\sum m_z^2|a_z|\le2F(1-F)$. Combine the two inequalities and the node count by Hölder:

$$|F'|^3\le N_x\left(\sum m_z a_z^2\right)\left(\sum m_z^2|a_z|\right)\le N_x/(16r^2)\le16N_x/9.$$

For $d=2Cw_n$, $F(x)\ge0.9$ whereas $F(x+d)\le0.1$: the final interval containing $x$ cannot contain $x+d$. The mean value theorem forces $N_x\ge(36/125)d^{-3}$. Integrate over the quarter-length range of $x$. Each report contributes at most its length, proving the inequality. Paths cannot rejoin after a miss for this test; marginal coverage would not suffice. No union over different true means was taken.

### A terminal answer at the same width is cheaper

Here is the precise comparison with a **known** terminal time $n$ and no required earlier reports. Use [Wu, Wang and Deng v1](https://arxiv.org/pdf/2610.39540v1), Appendix A, especially (A.3)–(A.16), pp. 13–17. The construction is theirs; use its Bernoulli stage, not its Gaussian guarantee. For any fixed $C>0$ and sufficiently large $n$ choose the least power of two $M=2^J\ge4/(Cw_n)$. Recode each bit $X$ independently as a bit with conditional success probability $1/4+X/2$. Its mean $q=1/4+p/2$ stays away from the wrap point.

Start with label $r_0=0$. In layer $j=1,\ldots,J$, with $f=M/2^j$, decide between $r_{j-1}/2$ and $(r_{j-1}+1)/2$ for phase $fq$ modulo one. For each vote take $Af^2$ new bits with $A=16384$, count modulo $Af$, divide by $Af$, and vote for the nearer candidate on the circle. The phase estimate errs by more than $1/64$ with probability at most $2e^{-8}$ by the bounded Bernoulli exponential bound. For previous circular error $e$ at frequency $2f$, the two true distances are $e/2$ and $1/2-e/2$. If $e\le7/16$ each vote is correct with probability at least .99. Otherwise either choice gives error at most $9/32$.

Use $\eta_j=2^{-3j}/16$, $l=\lceil\log(2/\eta_j)/\log99\rceil$ votes per round and $R=\lceil(100/99)^l\log(2/\eta_j)\rceil$ rounds. One bit holds the decision; another records whether every vote this round opposes it. Flip only on unanimous opposition. Conditional on the previous label, when correctness matters the wrong-state probability obeys $p'\le(1-.99^l)p+.01^l$. Iteration bounds it by $e^{-R .99^l}+99^{-l}\le\eta_j$. Relabel only after the last round. Except on probability $\sum_j\eta_j\le1/112$, first-layer error is at most $9/32$ and later errors halve. Final error $9/(16M)<1/4$ is ordinary error, since $q\in[1/4,3/4]$. Clip to that range and invert the recoding. A terminal interval of radius $9/(8M)$ suffices.

The label, two flags and residue require $2^{j-1}\cdot4Af=2AM$ states, with all timing public. The sample count is at most $32AM^2$: use $l\le j+1$, $R\le4(j+1)(100/99)^{j+1}+1$ and sum $[8(j+1)^2/3^j+(j+1)/4^j]$ over positive $j$, giving $259/9$. Since $M<8/(Cw_n)$ and $L_n$ diverges this fits the last half of the stream eventually. Ignore earlier bits in one state; during computation $w_t\le\sqrt2w_n$. Thus even the intermediate states meet the display scale. The terminal lower bound follows by covering $[0,1]$ with all possible outputs. An algorithm chosen anew for each horizon is not a single anytime machine. Neither stationary long-run mean-square risk nor an end-of-run error bound supplies the survival argument above.
