# Which earlier lower bounds transfer to hidden departures?

28 December 2026 · COLT · [question and search limits](../experiments/colt-hidden-departure-priority.md) · [editions and exclusions](../experiments/colt-hidden-departure-priority-sources.json) · [manuscript](../paper/colt/chain-retirement.md)

**Decision.** Reject the direct transfers below, **not** the [retirement proposition](chain-retirement.md). The closest construction is the long-job example of Mellou, Molinaro and Zhou, not a regret theorem.[41] Its random instance, with a change in release times and a different accounting argument, recovers the order of the obstruction (§4). Do not advertise the exponent or the idea of stranding a resource as new. The exact deterministic comparison is a short adaptation; its independent significance is uncertain. Level 2 for the written deductions, no priority clearance.

## 1. What must be preserved

For each integer $m\ge2$, $T=m^2$ known, and **each** deterministic rule valid on every input, find **one** table $b$ before play with $b_s\in\{s,\ldots,T\}$. The two experts always have loss zero. Assignment $t$ uses previous assignments and all labeled deliveries and absences through the end of $t-1$. Append irrevocably to a chain whose last label has arrived or open a chain. Write $P$ for the resulting partition. The target is

$$ F(P)=\sum_{D\in P}\sqrt{|D|}\ \ge\ \tfrac12\sqrt m\ I(b),\qquad I(b)=\min_{Q\text{ legal on }b} F(Q). $$

Put label $s$ on the **closed** interval $[s,b_s]$. Two labels $s<t$ can share a chain iff $b_s<t$; checking consecutive members suffices by persistence of visibility. Thus legal parts are exactly independent sets of the intersection graph. In this presentation, if $s$ conflicts with $u>s$, then it conflicts with every intervening label. Equivalently, unit jobs on $[s,b_s+1)$ conflict at integer starts in precisely the same way. A report due at $t$ is still missing at assignment $t$.

Information has a direction. A lower bound against more informed policies **could** apply by ignoring extra data, given the same instances, horizon and cost. A graph-dependent algorithm cannot generally be run the other way. An adaptive deterministic adversary is not itself a disqualification: it must admit a causal simulation followed by replay (§5).

## 2. Proof comparison

Page numbers are PDF positions unless a printed page is specified. None of the cited regret, hardness or packing bounds is needed as a lemma for §5.

|Primary statement or proof|What transfers|First missing step|
|---|---|---|
|Gatmiry–Schneider, COLT 2024, pp. 1, 5–8, §§2.2, 3.2–3.3, (3), Algorithm 1, Theorems 3–4, (7); Appendix D.1 pp. 21–22.[5] In v1, pp. 5–7, the same programs surround Theorems **1–2**; see Appendix C.1 pp. 17–18.[4]|Known graph; our chains are orders. The sum of row norms agrees with the integral partition cost before merging rows.|The regret upper bound uses graph-dependent fractional weights. Strong duality compares two programs on that graph. Neither selects one input defeating a rule without the graph. See below.|
|Gatmiry–Schneider, Appendix A, Theorem 15, pp. 17–18.[5]|Our visibility graph is transitive. The theorem gives worst-case regret at least $UB(S)/50$ for each transitive graph and learner.|The construction uses biased losses with shared randomness, not the zero vectors. Even large worst-case regret relative to $UB$ need not imply a large cost relative to $I$.|
|Epstein–Levy, *Online Interval Coloring and Variants*, §1 p. 1, §3.2 Theorem 5 pp. 8–9, §4 Lemma 5 p. 10.[8]|Intersection means exclusion for unit bandwidth. Theorem 5 forces a $3/2$ color-count ratio on unit intervals. Lemma 5 targets $3q-2$ colors even given clique bound $q$.|In Theorem 5 the final intervals intersect the initial ones while the intervening second phase misses the initial ones. This order is impossible here. Lemma 5 stops at a palette threshold, not a prescribed number of labels or a bound on class sizes. See §3.|
|Cardinal–Fiorini–Joret, *Minimum Entropy Coloring*, p. 2, Lemmas 1–2 p. 4, Theorem 1 pp. 5–7.[18]|Moving mass toward a larger class also reduces the sum of square roots by concavity.|The theorem cuts a circular-arc instance and uses chosen vertex masses and dominance to prove offline hardness for Shannon entropy. No online history or competitive gap follows. Even at uniform masses the two costs differ (§3).|
|Ren–Tang–Li–Cai, IEEE/ACM ToN 2017, §§III–IV, Fig. 2 and Theorem 1, printed pp. 1326–27.[10]|The Any Fit lower bound uses a second batch just before earlier items leave. Its benchmark integrates the minimum number of bins under repacking.|Opening another chain despite room is legal here. Their forcing uses multiple simultaneous fractional loads per bin and charges time, not completed assignments.|
|Azar–Vainstein, SPAA 2017, printed pp. 77, 79, 82, §4 Definition 4.1, Theorems 4.2–4.3, (1)–(4).[11]|Against deterministic clairvoyant algorithms the lower bound survives comparison to non-repacking OPT via a factor-four offline packing.|At each time a prefix of geometrically increasing lengths is released until enough bins open. The proof charges the last items' durations. Neither the number of assignments nor the cardinality cost follows from this load integral.|
|Mellou–Molinaro–Zhou v1, §1 Fig. 2 p. 2, §2 Theorem 6 and Corollary 1 p. 8, Appendix A Theorem 3 (4)–(6) p. 22 and Appendix D Lemma 9 p. 26.[41]|Hidden durations; few long items can strand many resources. Theorem 6 transfers finite hard families to sublinear expected migrations **for total active time**.|Neither bin capacity nor independence of a whole final assignment from durations survives serialization. Section 4 gives the extent of a repair.|

**Graph comparison.** In the proceedings, Algorithm 1 takes both $S$ and a feasible matrix. Theorem 3 uses an optimum, splitting each loss in (5)–(6) before summing per-order estimates; Theorem 4 separates the Lagrangian by rows in (17)–(20), with finiteness requiring dual Euclidean norm at most one on every order.[5] This is an interface check, not a rederivation of the learning rate. Pad each part indicator to a maximal order and merge coincident rows. Column sums remain one; the triangle inequality gives $UB(S)\le I(b)$. A lower bound for $F/UB$ therefore goes in the **wrong direction** to infer one for $F/I$.

For instance, just before label 2, the schedules $(1,2,3,4)$ and $(1,4,3,4)$ look identical. The first integral optimum must join 1 and 2. On the second input joining them costs at least $2\sqrt2$; splitting them allows $\{1,3,4\},\{2\}$ at $\sqrt3+1<2\sqrt2$. Knowing the graph would permit choosing the offline optimum from the start. This example rejects literal implementation of that choice, not every possible approximation.

## 3. Tests of the objectives

- **Many colors need not cost much.** If $b_s=s$ for all $s$, $I=m$. Sizes $T-m+1,1,\ldots,1$ with $m-1$ singletons are legal even online (e.g. first open the singletons). The count ratio is $m$, yet $F/I<2$. More specifically, the three phases of Epstein–Levy Theorem 5 are each cliques.[8] Even disregarding their order, every part has size at most three, so for $N$ vertices every cost lies between $N/\sqrt3$ and $N$. Their construction cannot give a growing ratio on those vertices.
- **Optimal color count need not control cost.** Continue the current chain until blocked, then start another. Delay each multiple of $m$ until $T$ and deliver the rest immediately. This produces $m$ parts of size $m$. The multiples form a clique at $T$, so this uses the fewest colors possible. Offline put the first $m-1$ multiples alone and **include** $T$ with all other labels. This uses the same $m$ colors but costs less than $2m$ instead of $m\sqrt m$.
- **Entropy is not a substitute.** For uniform weights and class frequencies $p_i$, $F/\sqrt T=\sum_i\sqrt{p_i}$, whereas the entropy uses $-\sum_i p_i\log_2 p_i$.[18] On the edgeless input take $r=\lfloor T/\log_2 T\rfloor$ singletons and one remaining part. Entropy is at most two bits (singleton contribution at most one and remaining term at most one), while $F/I\ge r/\sqrt T$ is unbounded.
- **Time does not measure reuse.** With unit loads the number of occupied bins at every time is the number of active jobs, even with repacking. Hence every legal partition has identical busy time $\sum_s(b_s+1-s)$ when empty bins close. Charging one time unit for every immediate label gives the same $T$ whether there are $T$ singletons or one chain, yet their $F$ ratio is $\sqrt T$. Conversely two simultaneous jobs of size $1/2$ fit together, not in one chain. Thus simply retaining fractional loads does not repair the map.

## 4. How much of the long-job argument survives?

**Deterministic picture.** Figure 2 puts $k^2$ simultaneous size-$1/k$ items into $k$ bins and makes one item per bin long. The illustration compares $k\mu$ with $\mu+k-1$, for duration ratio $\mu$.[41] At $k=m$ every such bin already has $m$ items. In the chain problem this is the conclusion we need, not a capacity constraint. A serial rule can instead open $T$ singletons, so choosing one long item per occupied bin need not be sparse. Selecting an arbitrary earlier item after the bin fills can also invalidate the assignments: if 1 was returned immediately to allow 2 to join it, retroactively delaying 1 to $T$ forbids that very join. At the other extreme, retaining all simultaneous conflicts makes both partition costs $T$. The repair in §5 marks **only the completing label of a full chain**. That is a close adaptation of the picture, not its cost inequality.

**Random instance, direct transfer fails.** Lemma 9 takes $k^2$ simultaneous items and independently makes each long with probability $1/k$. Its proof invokes (4) and (6) of Appendix A; (5) conditions on the entire assignment set $J_i$ because no duration information has arrived.[41] Take $k=m$ and instead give successive labels independent marks $X_t$ with probability $1/m$, using $b_t=T$ on a mark and $t$ otherwise. For a rule that always reuses its current chain when possible, membership of 2 in the first chain certifies $X_1=0$. Conditioning on the final set as in (5) is invalid.

**Order only, after replacing (5).** Keep this distribution on tables fixed before play and a deterministic rule. Let $H_t$ be the rank of $t$ in its chosen chain, including $t$. It is determined before seeing $X_t$. A marked label is necessarily last in its part, including a mark at $T$ (the final mark is latent and need not be observable). Thus, pathwise, $\sum_t X_t H_t\le T$. Independence of the **current** mark gives

$$
 \mathbb E\sum_{D\in P}|D|^2=2\mathbb E\sum_t H_t-T\le (2m-1)T.
$$

Indeed a part of size $d$ contributes ranks $1,\ldots,d$. Let $N$ be the size of the part of a uniformly sampled label, sampled independently of the table. Then $\mathbb E N\le2m-1$ and convexity gives $\mathbb E F=T\mathbb E[N^{-1/2}]\ge T/\sqrt{2m-1}$. The unmarked chain plus marked singletons gives $\mathbb E I\le m+\mathbb E\sum_t X_t=2m$. On this finite support some one table must satisfy

$$ F/I\ \ge\ \mathbb E F/\mathbb E I\ \ge\ \frac{m}{2\sqrt{2m-1}}\ \ge\ \frac{T^{1/4}}{2\sqrt2}. $$

Otherwise averaging $F$ would contradict the definition of the ratio of expectations. This uses the distributional idea of Lemma 9, not its conclusion. It gives a reason to discount rate novelty even without the exact factor.

**Can a sharper calculation of these same expectations give the requested half?** No. For the reuse-until-blocked rule, a new part starts initially and just after each mark before $T$. Conditional on a start at a given time, its length is a geometric $G$ of mean $m$ (trials through first success), truncated by the remaining horizon. For $m\ge100$,

$$ \Pr(G\le m/4)\ge 1-e^{-1/5}\ge 1/6, $$

since $\lfloor m/4\rfloor\ge m/5$. The tangent bound $\sqrt x\le(1+x)/2$ has slack at least $1/8$ for $0\le x\le1/4$. Apply it to $G/m$ and sum over possible starts to obtain $\mathbb E F\le(1+(T-1)/m)(47/48)\sqrt m$. On every table the $r$ marks form a clique. For $r\ge1$ the cheapest unconstrained sizes with at least $r$ parts put all excess in one part (move units from smaller to larger). Hence $I\ge r-1+\sqrt{T-r+1}\ge r-1+m-r/m$, using $\sqrt{1-u}\ge1-u$ for $u=r/T$. The last lower bound also holds for $r=0$ since $I\ge m$. Now $\mathbb E I\ge2m-2$, and $(m+1)47/48<m-1$ for $m\ge100$. Thus $\mathbb E F/\mathbb E I<\sqrt m/2$ for that rule. This rejects only this particular averaging argument, **not** existence of a better individual table or another distribution.

## 5. Independent check of the exact control

Simulate the deterministic rule on the history so far, assigning $b_t=T$ precisely when $H_t=m$, otherwise $b_t=t$. Any prefix can be completed by making future reports immediate; no such choice can change a previous batch. Freeze the table. Induct from the empty history: equal histories force equal assignments, and at the end of $t$ exactly the same labels among $1,\ldots,t$ have date $t$, with the same absences. Later labels cannot arrive. Use the same tie order if needed. Thus the simulated ranks are the actual ranks. No endpoint is sent in advance.

In the interval representation a marked interval covers every later start. Each rank list therefore stops by $m$ and every marked list uses exactly $m$ distinct labels. There are $r\le T/m=m$ marks. Charge each label in a part of size $d$ the amount $1/\sqrt d\ge1/\sqrt m$; this gives $F\ge m^{3/2}$. The unmarked point intervals are disjoint, so $I\le\sqrt{T-r}+r\le2m$ on **that same table**. This yields the exact factor. At $m=2$ the reuse rule gives $(1,4,3,4)$: 2 and 4 arrive together only after assignment 4. Both are marked, only one has positive delay. The online and optimal costs are as in §2 (a conflict requires at least two parts). Always opening a chain instead yields no marks and $F=T$.

The first step not supplied by the simultaneous example is the causal choice of which jobs to hold, together with an argument for arbitrarily many partially filled chains. A prior serial construction supplying that step or an exact reduction with the same comparator would change the assessment. The original sources behind Fig. 2, including Li–Tang–Cai (SPAA 2014, cited there as reference 40), still warrant direct inspection.[41] No theorem about private coins or actual regret is inferred. In particular every learner has zero regret on these tables with the specified losses.

## Sources

[4] https://arxiv.org/pdf/2407.00571v1
[5] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[8] https://math.haifa.ac.il/lea/cibbsr.pdf
[10] https://nbjl.nankai.edu.cn/_upload/article/files/b8/df/788a01c9442a8597ae8379cb37f1/4e6e6970-d0e9-4a7e-bd5a-adb7440f5b00.pdf
[11] http://library.usc.edu.ph/ACM/SPAA%202017/pdfs/p77.pdf
[18] https://gjoret.be/papers/entropy-coloring.pdf
[41] https://arxiv.org/pdf/2408.13178v1
