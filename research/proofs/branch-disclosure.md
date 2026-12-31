# Targeted episodes after task disclosure

[Trial and independent checks](../experiments/square-iclr-direct-transfer-audit.md#review-reward-blind-rl) · Written proof, level 2.

In the [branch experiment](../unassigned/reward-blind-rl.md), let $K\ge2$ and $n,m\ge0$ be integers. Each episode selects a branch then one of two actions and sees one fresh independent Bernoulli result of the corresponding mean. Only success on branch $j$ pays. The means and $j$ are fixed before play; the learner knows the family but learns $j$ only after $n$ episodes. Let $L=\epsilon^{-2}\log(1/\delta)$ for $0<\epsilon\le1/16$, $0<\delta\le1/10$. Put $B=m+n/K$ for unrestricted pairs and $B=m+n$ for one common pair. For either family,

$$ B\ge 3L\quad\Longrightarrow\quad\text{fixed-task PAC feasible}\quad\Longrightarrow\quad B\ge(3/256)L.$$

Here a single learner must, for each fixed instance separately, return a policy of expected value within $\epsilon$ of optimal with probability at least $1-\delta$. This is not simultaneous accuracy on a data-dependent task, nor an exact threshold for the residual $m$ near cancellation.

**Upper.** Cycle through branches and alternate the two actions within each. After disclosure continue the alternation at $j$ for $m$ visits. With a known common pair use any branch first and alternate globally, then play on $j$. In both cases retain $t=\lfloor B/2\rfloor$ observations per action and choose the empirical winner on $j$. For fixed $j$ the samples are independent, with no selection by outcomes. A gap at most $\epsilon$ is harmless. For gap $g>\epsilon$ the centered log-mgf of each signed Bernoulli is at most $\lambda^2/8$ by the tilted variance bound $1/4$. The probability of misordering the two sums is at most $\exp(-\lambda tg+t\lambda^2/4)=e^{-tg^2}$ at $\lambda=2g$. Here $t\ge L$; no union over branches is needed.

**Lower.** Fix the learner and let $w=4\epsilon$, $p=(1+w)/2$, $q=(1-w)/2$. Give every branch the pair $(p,q)$ in the plus world. Select $j$ minimizing its expected pre-disclosure count in this law, hence at most $n/K$. The choice is made from the law before draws, not from the observed counts. Swap only that pair in the minus world. In the common family take $j=1$ and swap all pairs instead.

If $x_1,x_2$ are the returned policy's joint probabilities of branch $j$ and the two actions, its plus loss is $w x_2+p(1-x_1-x_2)\ge w(1-x_1)$. The analogous minus inequality swaps indices. Thus $x_1>1/2$ tests the worlds with each error at most $\delta$, even for mixed policies. By grouping likelihoods on that event and bounding binary entropy by $\log 2$, divergence is at least $(1-\delta)\log(1/\delta)-\log 2\ge\tfrac12\log(1/\delta)$.

Condition instead on the independent learner tape and each past history. The same actions, disclosure and relabeling add no likelihood term. Either action on a changed branch contributes $w\log((1+w)/(1-w))\le2w^2/(1-w)\le128\epsilon^2/3$ in conditional expectation. Under plus the expected number of such visits across **both** phases is at most $B$. Summation proves the lower implication without conditioning on final adaptive counts.

**Credit.** This is an elementary testing benchmark. [Ridel and Cohen](https://proceedings.mlr.press/v306/ridel26a.html), Algorithm 1 and Proposition 3.1 p. 4, collect before revelation; compare $m=0$, not a sharp two-phase subclass threshold. [Li et al. v1](https://arxiv.org/pdf/2305.10282v1), Theorem 1 (37a,b), pp. 12–13, give sufficient conditions on total and online data using an offline behavior distribution and coverage parameters. They do not give this adaptive-prefix converse by substitution. Conversely the branch proof cannot handle their general transition model. A full prior-art and hybrid-equivalence audit is open.
