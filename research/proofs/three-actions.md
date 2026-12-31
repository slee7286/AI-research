# Three actions · reconstructing the value of blind episodes · 31 December 2026

[Decision](../experiments/square-proof-preserving-placement-certificate.md#review-reward-blind-rl) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

Yes. With three actions the cutoff is $c=3\epsilon/2$. The same blind design works for every fixed task; its guarantee does not require a simultaneous event. Write
\[
 a_{ij}=(1-d(i,j)/c)_+,\quad R_j(p)=\sum_i p_i a_{ij}^2,\quad
 \rho=\max_{p\in\Delta_K}\min_j R_j(p),\quad B=m+n\rho,\quad L=\epsilon^{-2}\log(1/\delta).
\]
Then, with natural logarithms,
\[
 B\ge 4L\quad\Longrightarrow\quad\text{fixed-task PAC feasible}\quad\Longrightarrow\quad B\ge (5/108)L.
\]
The targeted coefficient is one in both implications. These are universal bounds on effective budget, not exact constants or an exact formula for residual $m$ near cancellation.

For every finite $K\ge2$, known pseudometric $d$ on $[K]$, $0<\epsilon\le1/16$, $0<\delta\le1/10$ and finite nonnegative integers $n,m$, feasibility means there is one learner such that for every table $\mu\in[0,1]^{K\times3}$ satisfying
\[
 |(\mu_{ia}-\mu_{ib})-(\mu_{ka}-\mu_{kb})|\le d(i,k)\qquad(\text{all }i,k,a,b)
\]
and every task $j$, both fixed before any randomness, the returned policy has expected value at least $\max_a\mu_{ja}-\epsilon$ with probability at least $1-\delta$ over data and learner randomness. Each episode chooses a branch and an action and observes one fresh Bernoulli bit of that mean. Only success on $j$ pays. Reveal $j$ after $n$ blind episodes, allow relabeling and $m$ further episodes on any branches. Sampling can be adaptive; output can mix over branches and actions. No alignment of baseline means is assumed.

Source locators refer to registration `deccbaa594ed0168396bf92b1030668f53de011b`. Control: research/experiments/square-proof-preserving-placement-certificate.md:118–124; research/unassigned/reward-blind-rl.md:5–21. The two-action design, random-count transform and null exposure are inherited from research/proofs/metric-frontier.md:21–54. The new obligation is to protect one mixture against all three potentially optimal actions without reducing the cutoff. The proof below uses no imported RL rate.

## Argument

1. **A common safe decision.** Suppose scores $z\in\mathbb R^3$ satisfy, for a true maximizing action $k$ and both $b\ne k$,
\[
 \mu_{jk}-\mu_{jb}\le z_k-z_b+c. \tag{1}
\]
The learner need not know $k$. Take the unique threshold $\tau$ solving $\sum_b(z_b-\tau)_+=c$ and return the distribution $q_b=(z_b-\tau)_+/c$ on branch $j$. The sum is continuous, strictly decreasing below $\max z$ from infinity to zero. For every action $b$, $z_b-cq_b\le\tau$, with equality wherever $q_b>0$. Thus $q\cdot z=\tau+c\|q\|_2^2$. Multiplying (1) by $q_b$ and summing only over $b\ne k$ gives
\[
 \mu_{jk}-q\cdot\mu_j\le z_k-q\cdot z+c(1-q_k)
 \le c(1-\|q\|_2^2)\le 2c/3=\epsilon. \tag{2}
\]
The last inequality is Cauchy–Schwarz. This is one rule for every winner, including ties and zero coordinates. Charging the diagonal an error $c$ would lose the result. At tied scores each of the three possible single-winner shifts by $c$ is compatible with a contrast error of $c$; some winner has mass at most $1/3$ under any mixture. The worst loss there is at least $2c/3$, attained by uniform play.

2. **Collect legal scores.** Maximize $t$ subject to $p\in\Delta_K$ and $R_j(p)\ge t$ for every $j$. Compactness gives an optimizer $p^*$, and $1/K\le\rho\le1$ by the diagonal and uniform allocation. Draw exactly $n$ independent blind branches from $p^*$, then choose $j$ exactly $m$ times. On every visit choose an independent uniform action $A_t$ and record $X_t=3(Y_t-1/2)e_{A_t}$, with $Y_t$ the bit and $e_a$ the coordinate vector. Given branch $i$, the mean of coordinate $a$ is $\mu_{ia}-1/2$, so its differences are the required contrasts. For the disclosed $j$ let $b_t=a_{I_tj}$, $W=\sum_t b_t$, $Q=\sum_t b_t^2$. Use $z=\sum_t b_tX_t/W$ if $W>0$, otherwise $z=0$.

3. **Pay for the margin.** For analysis only, fix a maximizing $k$ from the table and task with deterministic tie breaking. Given this design's branch sequence, for a rival $r$ set $g_i=\mu_{ik}-\mu_{ir}$ and $D_t=X_{tk}-X_{tr}$. These independent variables are in $[-3/2,3/2]$ with means $g_{I_t}$. The conditional mean of $\sum_t b_t[D_t-(g_j-c)]$ is at least
\[
 \sum_t b_t(c-d(I_t,j))=cQ,
\]
including the terms of weight zero. The centered log mgf of $-b_tD_t$ is bounded by $9\lambda^2b_t^2/8$: its first derivative and value vanish at zero and its second derivative is a tilted variance at most $9b_t^2/4$. Exponential Markov at $\lambda=4c/9$ bounds violation of (1) for that rival by $e^{-xQ}$, $x=2c^2/9=\epsilon^2/2$. At $W=0$ use the trivial bound one per rival. A union over the two rivals suffices; no tasks are unioned.

4. **Integrate counts, not their exponent.** Independence of blind draws gives
\[
 P(\mathrm{failure})\le 2e^{-xm}\Big(\sum_i p_i^* e^{-x a_{ij}^2}\Big)^n
 \le 2\exp\{-xm-n(1-e^{-x})R_j(p^*)\}.
\]
Use the chord of $u\mapsto e^{-xu}$ on $[0,1]$ and $1-y\le e^{-y}$, not Jensen in the wrong direction. Since $x\le1/2$, $1-e^{-x}\ge x/(1+x)\ge\epsilon^2/3$. The bound is at most $2e^{-\epsilon^2 B/3}\le 2\delta^{4/3}\le\delta$ when $B\ge4L$. Counts are integral without rounding an LP solution or assuming a positive direct count.

5. **Select the hard column and winner from a law.** Fix any learner. Under the all-fair null $P_0$ write $v_i=E_0N_i$ for expected blind visits. The prefix law is independent of the hidden task. Choose a fixed minimizer $j$ of $\sum_i v_i a_{ij}^2$; this minimum is at most $n\rho$ by $v/n\in\Delta_K$ if $n>0$, and is zero otherwise. Now under the full null with this disclosure let $x_s$ denote the output policy's joint mass on $(j,s)$. Since $\sum_s x_s\le1$, the events $E_s=\{x_s\le1/3\}$ cover all outputs. Fix a winner label $s$ with $P_0(E_s)\ge1/3$. Neither selection is made from a realized trajectory.

6. **Displace one winner strictly.** For each fixed $0<h\le\epsilon$, set $w=c+h$, $u_i=(w-d(i,j))_+$. Under $P_{s,h}$ give action $s$ mean $(1+u_i)/2$ and both others mean $(1-u_i)/2$ at $i$. All are interior since $w\le5/32$. Each signed contrast is identically zero, $u_i$ or $-u_i$ across branches. Nonexpansiveness of positive part and the reverse triangle inequality give $|u_i-u_\ell|\le d(i,\ell)$, including non-target pairs and distinct points at distance zero. For every winner-to-loser contrast equal to $w$ at $j$, the constraint requires magnitude at least $u_i$ at $i$; this cone realizes those minima simultaneously. Writing $X=\sum_b x_b$, loss on $E_s$ is
\[
 w(X-x_s)+\tfrac{1+w}{2}(1-X)\ge w(1-x_s)\ge 2w/3>\epsilon.
\]
Thus feasibility implies $P_{s,h}(E_s)\le\delta$. At $h=0$ the uniform policy could meet the tolerance exactly; the strict displacement is essential.

7. **Price both phases under the null.** Grouping likelihoods on $E_s$ and its complement by log-sum gives
\[
 D(P_0\Vert P_{s,h})\ge {\rm kl}(1/3\Vert\delta)
 \ge \tfrac13[\log(1/\delta)-\log(27/4)]\ge \tfrac1{18}\log(1/\delta). \tag{3}
\]
Binary KL increases in its first argument and decreases in its second when the first exceeds the second. The second bound drops $-(2/3)\log(1-\delta)$; the last uses $(27/4)^6\le10^5$ and $\delta\le1/10$. The old binary probability $1/2$ cannot be assumed here.

Include the learner's independent tape through output. On the same history, choice, disclosure, relabeling and output add no likelihood factor. Conditional on past and present choice, the fair-to-alternative bit divergence is $f(u_i)=-\tfrac12\log(1-u_i^2)$ for **every** action, even a loser. Summing conditional log-ratio expectations before each bit gives
\[
 D(P_0\Vert P_{s,h})=E_0\sum_{t=1}^{n+m}f(u_{I_t})\le\sum_i v_i f(u_i)+m f(w).
\]
There is no conditioning on final adaptive counts or assumption about where targeted visits go. Only in this finite numerical upper bound let $h\downarrow0$; $u_i\to c a_{ij}$. For $0\le a\le1$, $-\log(1-y)\le y/(1-y)$ and $c\le1/4$ give
\[
 f(ca)\le\frac{c^2a^2}{2(1-c^2)}\le\tfrac65\epsilon^2a^2.
\]
Together with (3) this forces $B\ge5L/108$. Every strict violation already fails at some positive prechosen $h$. This closes the comparison.

## Independent challenges

I checked the common decision as a projection: project $z/c$ onto the simplex. Its variational inequality against each vertex $e_k$ gives $(e_k-q)\cdot z\le c(q_k-\|q\|^2)$. Thus the absent self-comparison saves exactly the term that would be lost by charging a full vector of errors. The tied-score obstruction prevents shrinking the worst simultaneous loss below $2c/3$ on this score event. A pure tie break does not work.

For the strict lower alternative, the identity of the weakly covered task uses expected **blind** counts at the null, not counts after learning the task. No adaptation or unused actions introduce a log ratio beyond the observed bits. At equality an equally mixed policy could succeed, so the positive perturbation must precede the divergence comparison. I checked $(27/4)^6=387420489/4096<10^5$ and $(9/8)/(1-1/16)=6/5$, giving $(1/18)/(6/5)=5/108$. Random blind counts require the exponential transform, not the exponential evaluated at mean counts. No arbitrary transition or growing-action result.

## Credit and limits

- Li, Zhan, Lee, Chi and Chen, *Reward-agnostic Fine-tuning: Provable Statistical Benefits of Hybrid Reinforcement Learning*, arXiv:2305.10282v1, hybrid.pdf, 1:8, 5:19–54, Def. 2 p. 6, Thm. 1 p. 12:7–27 (37a,b), 13:36–40. Independent historical trajectories from a behavior policy plus online collection; the algorithm queries reward only at output. Sufficient total/online thresholds depend on partial concentrability and miscoverage, with additional polynomial floors on both budgets. Proof §6 p. 15 (43)–(44), p. 16 (53), §6.3.4 p. 22:22–49 combines (60),(68),(70). A designed iid prefix could supply historical data, but these conditions do not give the adaptive-prefix necessity or exploit disclosure to price a direct visit at one; the floors also exclude zero-budget endpoints.
- Ridel and Cohen, *Improved Bounds for Reward-Agnostic and Reward-Free Exploration*, PMLR 306 (2026), ridel26a, ridel.pdf, 4:20–25 and Algorithm 1, 7:41–47, Thm. 5.1 pp. 7–8 and Algorithm 4. No further interaction after revelation; polynomial-size reward class for the agnostic guarantee. §B.2 p. 20:3–54 splits significant and other triples using Lemma B.10 and Thm. 4.2. Relevant to $m=0$, not a necessary two-budget coefficient.
- Du, Huang and Sun, *Multi-task Representation Learning for Pure Exploration in Linear Bandits*, PMLR 202 (2023), du23b, du.pdf §3 p. 3, Assumptions 3.1–3.2, Thm. 4.1 p. 6:42–57. Shared linear representation, diverse task parameters and design conditioning; the gap-dependent guarantee identifies best arms for all tasks. §C.4 p. 31:27–39 intersects the events of Lemmas C.3/C.7 and uses C.9 for elimination up to the minimum-gap phase. Our class allows ties and arbitrarily weak diversity, with no such identification objective. Conversely this branch result proves none of the broader transition or representation guarantees above.
- Li, Yan, Chen and Fan, *Minimax-Optimal Reward-Agnostic Exploration in Reinforcement Learning*, PMLR 247 (2024), li24a, li.pdf p. 1:26–32,53. Extended abstract only; n. 1 points to arXiv:2304.07278v2, not among the controls. Not hybrid.pdf and not used as proof. Prior record: research/experiments/square-iclr-direct-transfer-audit.md:45–47,172; also research/proofs/gap-spread.md:39 and metric-frontier.md:72.
