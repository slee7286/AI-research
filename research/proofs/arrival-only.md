# What the delay-adaptive bounds certify

[Preregistered comparison](../experiments/colt-arrival-only-adaptation-audit.md) · [Editions, searches and exclusions](../experiments/colt-arrival-only-adaptation-audit-sources.json) · 26 December 2026 UTC. Page numbers are PDF pages. Written arguments (level 2) for the mismatches only. No novelty or full formal verification claim.

## 1. Which learner?

Let $T\ge1$ be an integer. Fix integer delays $0\le d_s\le T-s$ and oblivious losses $\ell_s\in[0,1]^2$. At $t$ predict before all end-of-round deliveries. A labeled vector from $s$ arrives at $r_s=s+d_s$; there is no earlier scalar observation or delay announcement. The learner knows $T$, its own past choices and coins, and the labels, values and times of deliveries through $t-1$. Write $S_t=\{s:r_s<t\}$ and $D=\sum_s d_s$. An expert sampled from $x_t$ has conditional expected loss $\langle x_t,\ell_t\rangle$. The comparator is one fixed expert in hindsight, not one per subproblem.

**Unresolved (level 1).** Is there a universal finite $C$ and, for each $T$, **one** such learner satisfying, for every schedule and loss sequence,

$$\mathbb E\sum_t\ell_{t,A_t}-\min_{i=1,2}\sum_t\ell_{t,i}\le C\,UB(S)?$$

Expectation is only over the learner. For fixed $S$, an algorithm whose $t$-th map takes only the visible losses as arguments can still have **different maps** for different $S$. This distinction matters even if the learner can see delivery times.

**Benchmark.** In the notation of Gatmiry and Schneider [1] pp. 1, 3–5, 7, §§2.1–2.2, (1), (3), (7), Thm 2; [2] pp. 4–6, 8, Thm 4, an order is a chain in which each earlier vector is visible at every later prediction. Over maximal orders $C$, minimize $\sum_C\|\lambda_C\|_2$ with nonnegative weights supported on $C$ and $\sum_C\lambda_{C,t}=1$ for each $t$. Call the minimum $UB(S)$. A partition into chains gives an upper bound equal to the sum of square roots of their sizes: extend to maximal orders with zero padding and merge coincident rows by the triangle inequality. For any $\mu_t\ge0$ with $\sum_{t\in C}\mu_t^2\le1$ for every order, $\sum_t\mu_t=\sum_C\langle\mu,\lambda_C\rangle\le\sum_C\|\lambda_C\|_2$. In particular $UB(S)\ge\sqrt T$ by constant weights $1/\sqrt T$. Only weak duality is needed below.

|Primary result|Information and comparator after reduction|Consequence for the target|
|---|---|---|
|Gatmiry & Schneider [1] Thm 1, Cor. 1; [2] Thm 3, Cor. 8|Known graph, simplex loss vs best expert|Right scale, but the optimal-order Hedge implementation fails the history test (§2).|
|Quanrud & Khashabi [25] Thm 2.1|Delayed affine gradients on a unit interval vs any fixed point|Even granting advance tuning, total delay is too coarse (§§3–4).|
|Ryabchenko, Attias & Roy [39] Thm 2.1; [6] Thm 1|Full vectors, no scheduling needed for this theorem; pending counts are observable|Causal, but no nonincreasing rate choice makes this expression suffice (§§3–4).|
|Zimmert & Seldin [37] Thms 1–3; [38] §7.1|Ignore all but the chosen component at delivery; same expected regret|Even trimming and the refined permutation bound leave an unbounded ratio (§4).|
|Li & Li [40] pp. 1, 4|Direction reversal of prescribed graphs; discussion distinguishes transitive graphs|Scope check only. Here $u\in S_s$, $s\in S_t$ implies $u\in S_t$. Reversal is not a reduction from known maps to one arrival-only learner.|

## 2. A prediction that uses the future graph

Algorithm 1, (4)–(6) of [1] p. 6, Cor. 1 p. 8; [2] pp. 7–8, 10. For a row of squared mass $Q_C=\sum_t\lambda_{C,t}^2>0$, run Hedge on the earlier row-weighted losses, mixing the row predictions with current weights. Comparing every row to the **same** expert, the sum of $\log(2)/\eta_C+\eta_C Q_C$ at $\eta_C=\sqrt{\log(2)/Q_C}$ gives $2\sqrt{\log 2}\,UB(S)$ at the optimum. This uses the [independent inverse-rate derivation](equal-delay.md#4-check-the-proof-details-that-affect-the-implication), not a claim that the literal multiplication in line 2 of [1] yields that rate.

Take $T=3$, $\ell_1=(1,0)$, later vectors zero. Compare schedules $(0,0,0)$ and $(0,1,0)$. At prediction 2 both histories consist of the same first vector delivered at time 1. Even the first prediction is uniform in both implementations, so the past actions can be coupled identically.

* Full chain $123$: every weight is one, $Q=3$.
* Fork: the only maximal orders are $12,13$. The endpoints 2 and 3 have unit weight in their respective orders. At 1 the split $x,1-x$ minimizes $\sqrt{1+x^2}+\sqrt{1+(1-x)^2}$ on the unit interval. Strict convexity and symmetry force $x=1/2$. At 2 only row $12$ contributes; $Q=5/4$.

The probability of expert 1 at 2 is $1/(1+\exp(c))$, $c=\eta_C\lambda_{C,1}$. The inverse-rate values are $\sqrt{\log(2)/3}$ and $\sqrt{\log(2)/5}$ respectively. Even the literal rate $\sqrt{Q_C\log 2}$ gives unequal exponents $\sqrt{3\log 2}$ and $\sqrt{5\log 2}/4$. No common history rule can implement both laws. This is **not** a proof that every learner must make incompatible choices to achieve the rate.

## 3. Causal controls and their terms

**Delayed projection.** In [25] pp. 2–3 and proof pp. 4–5, (2), take the probability $p$ of expert 1 as the decision. The affine loss has slope $\ell_{s,1}-\ell_{s,2}$ of magnitude at most one. Project back to the unit interval after subtracting $\eta$ times the sum of delivered slopes. This needs no missing gradient. Their unit no-wait delay means $d_s+1$ here, so their $D$ is $T+D$ here. Theorem 2.1 gives $O(1/\eta+\eta(2T+D))$. The projection argument charges stale gradients via intervening updates. Optimal fixed tuning needs the final total; p. 3 suggests doubling based on the outstanding count. Grant even the optimized expression of order $\sqrt{2T+D}$, without charging restart costs.

**Full vectors.** Use the unrestricted intermediate result in [39] §2 p. 8, Algorithm 5 p. 24, Appendix C pp. 23–30; [6] p. 8, Algorithm 5 p. 23 and proof pp. 23–29. The capacity scheduling results (e.g. [39] p. 14, Thms 5.1–5.2; [6] p. 13, Thms 10–11) are not needed. With scales one and inverse Tsallis coefficient zero, predict proportionally to $\exp(-\beta_t\sum_{s\in S_t}\ell_{s,i})$ and add all delivered vectors after play. For positive nonincreasing rates, the single-round stability and missed-pair charges plus terminal entropy give

$$F=\sum_t\beta_t(1+|W_t|)+(\log 2)/\beta_T,\qquad W_t=\{s<t:r_s\ge t\}.$$

Indeed $W_t$ is known before play and $\sum_t|W_t|=D$ since $s$ is counted at $s+1,\ldots,r_s$. Put $H_t=\sum_{u\le t}(1+|W_u|)$ and choose $\beta_t=\sqrt{\log(2)/H_t}$. For each fixed schedule this is a deterministic nonincreasing sequence, implemented without future knowledge. From $(H_t-H_{t-1})/\sqrt{H_t}\le2(\sqrt{H_t}-\sqrt{H_{t-1}})$ one has $F\le3\sqrt{(T+D)\log 2}$. Conversely **the expression**, not regret, satisfies $F\ge\beta_T(T+D)+(\log 2)/\beta_T\ge2\sqrt{(T+D)\log 2}$ for every admissible tuning.

**Even allowing adaptive skipping.** [37] §2 p. 3 and Algorithms 1–2 p. 4 use the same oblivious inputs and clock. Store $A_s,x_s$; at delivery feed the algorithm only $\ell_{s,A_s}$, yielding $\ell_{s,A_s}e_{A_s}/x_{s,A_s}$. This simulates its bandit observations exactly. It minimizes the dot product with the accumulated observed estimates plus $-2\sqrt t\sum_i\sqrt{x_i}+\eta_t^{-1}\sum_i x_i\log x_i$ on the simplex. Simple inverse rate is $\sqrt{2\sum_{u\le t}|W_u|/\log 2}$. Advanced tuning instead uses $\sqrt{\widetilde D_t/\log 2}$, where $\widetilde D_t$ accumulates pending counts excluding rounds previously marked skipped. Mark for **future** counts when $\min(d_s,t-s)>\eta_t^{-1}$; the minimum is $t-s$ if still missing and otherwise computable from the label and delivery time. No retroactive change or deletion of delivered losses is needed. Zero inverse rate means the entropy term vanishes.

Theorems 1–2 [37] pp. 4–5 give respectively $4\sqrt{2T}+\sqrt{8D\log 2}$ and

$$4\sqrt{2T}+10\max\left\{\min_{R\subseteq\{1,\dots,T\}}\left(|R|+\sqrt{(\log 2)\sum_{s\notin R}d_s}\right),2\log 2\right\}.$$

Check the stronger intermediate expression too. For any permutation satisfying $r_s<t\Rightarrow\rho(s)<\rho(t)$ put $h_t=\#\{s:\rho(s)<\rho(t),\ r_s\ge t\}$. Definition 2 and Theorem 3 [37] p. 6 give, for nonincreasing positive rates,

$$G=4\sqrt{2T}+(\log 2)/\eta_T+\sum_t\min\{1,\eta_t h_t\}.$$

The proof pp. 6–7 separates stability, a capped missing-loss term and regularization. Theorem 2's proof p. 8 uses the permutation analysis (see also Lemma 4 p. 7 and its proof [38] pp. 10–11). Permutations are analysis devices, **not** needed by the learner. We allow the best in hindsight when testing $G$. These are comparisons to the published right sides, not claims that the proofs cannot be sharpened.

## 4. A schedule separating all the expressions

**Sparse delays.** For each integer $m\ge2$, set $q=m^2$, $T=(m+1)q$. Give round $jm$ delay $q$ for $1\le j\le q$ and every other round delay zero. The last slow report arrives at $mq+q=T$. There are $q$ delayed reports and $D=q^2$.

All $T-q=m^3$ immediate rounds form one chain. Partition the delayed rounds by $j$ modulo $m+1$. Successive members are $m(m+1)>q$ apart, so each class is a chain even with the strict visibility convention. Cauchy–Schwarz on their sizes gives

$$\sqrt T\le UB(S)\le\sqrt{T-q}+\sqrt{(m+1)q}\le2\sqrt T.$$

* Total-delay expressions in §3 are at least of order $q$. For any discarded set $R$ containing $r$ delayed rounds, its trimmed cost is at least $r+\sqrt{(q-r)q\log 2}$. This function is concave on $0\le r\le q$, so the minimum is at an endpoint and is at least $q\min(1,\sqrt{\log 2})$. Even $|R|+\sqrt{T+\sum_{s\notin R}d_s}\ge q$ by the same argument.
* For **every** admissible $\rho$, $\sum_t h_t=q^2$ ([38] §7.1, Lemma 6 p. 10). Independently: each pair $s<t\le r_s$ contributes at the endpoint later in the permutation, whichever that is. A visible pair cannot be reversed and contributes nothing. Every conflict has time distance at most $q$, so $h_t\le2q$. If $\eta_T\ge1/(2q)$, each capped term is at least $h_t/(2q)$ and the sum is at least $q/2$. Otherwise the terminal term exceeds $2q\log 2$. Zero counts cost zero even for an infinite initial rate. Thus optimizing rates and permutation cannot rescue $G$.

The ratios of these **certificates** to $UB(S)$ are $\Omega(q/\sqrt T)=\Omega(T^{1/6})$. The gap persists if capped by the trivial regret bound $T$. No lower bound on these algorithms' actual sparse-schedule regret was used.

## 5. Independent check: same histogram, different information

Pack exactly the same $q$ delays of size $q$ into the first $q$ rounds; the rest have delay zero. This is legal since $2q\le T$. None of the first $q$ predictions sees a vector. Putting dual weight one on these rounds and zero elsewhere gives $UB(S)\ge q$; singleton orders there and one suffix chain give $UB(S)\le q+\sqrt{T-q}$.

Independently of the program, choose one fair bit before play: repeat either $(1,0)$ or $(0,1)$ throughout the prefix, then zero. The better fixed expert has zero loss. Even knowing the schedule, each learner's choices before feedback are independent of the bit and its mean regret over the two sequences is $q/2$. Hence for each learner some **fixed oblivious sequence** gives expected regret at least $q/2$ on the packed schedule. Consequently any loss-uniform regret guarantee depending only on $T$ and the multiset of delays and valid on every schedule must also report at least $q/2$ on the sparse schedule. This excludes **all such histogram-only certificates**, not learners that adapt to the order of deliveries. The capped expression $G$ need not be histogram-only; that is why §4 tested it separately.

**Clock checks.** Immediate feedback gives the full chain and $UB=\sqrt T$, $D=0$. Simultaneous delivery at $T$ gives only singleton orders, $UB=T$, $D=T(T-1)/2$. At $T=1$ both conventions agree. For the [earlier even-$m$ examples](equal-delay.md), $T=m^2$ and $D=m^2(m-1)/2$ on both. Total-delay scales match the batches ($UB=m\sqrt m$) but overcharge the delayed prefix ($m\le UB\le3m/2$); trimming that prefix costs only $m/2$ plus the baseline. Hence those examples alone would not reject skipping.

**Decision boundary.** Reject direct transfer of the specified implementation and bounds. A different analysis that charges *where* reports are missing, a different causal rule, or an impossibility theorem quantifying over every such rule could resolve the question. Neither an inability to replay one rule nor a loose upper bound is an adaptation lower bound. Priority remains unverified.

## Sources

[1] https://arxiv.org/pdf/2407.00571v1
[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[6] https://raw.githubusercontent.com/mlresearch/v291/main/assets/ryabchenko25a/ryabchenko25a.pdf
[25] https://www.kentquanrud.com/papers/delayed_learning.pdf
[37] https://proceedings.mlr.press/v108/zimmert20a/zimmert20a.pdf
[38] https://proceedings.mlr.press/v108/zimmert20a/zimmert20a-supp.pdf
[39] https://arxiv.org/pdf/2503.19856v2
[40] https://arxiv.org/pdf/2612.33697v1
