# The price of simultaneous coverage with private missing labels

[Trial and independent checks](../experiments/square-iclr-direct-transfer-audit.md#review-uai) · Written proof, level 2.

Use the [audit model](../paper/uai/agenda.md). Select $k\ge1$ groups of sizes at most $H$, each with $m\ge1$ missing members belonging to none of the other selected groups. Extra memberships outside the selection are allowed. Write $a=\epsilon H$, $0<a\le m/8$. For simultaneous 90% coverage and worst-completion expected maximum interval width at most $\epsilon$,

$$ B_A(\epsilon,1/10)\ \ge\ \frac{k}{40000}\min\{m,(m/a)^2\log(1+k)\}. $$

All logarithms here are natural. The proof is an application of strong direct-sum reasoning. [Blais and Brody, CCC 2019](https://drops.dagstuhl.de/storage/00lipics/lipics-vol137-ccc2019/LIPIcs.CCC.2019.29/LIPIcs.CCC.2019.29.pdf), Lemma 16, pp. 29:13–14, already reduce small vector error on product inputs to single-copy error of order $1/k$ with abort. We give a direct stopped comparison to handle unequal audits and finite depletion. [Jamieson and Jain](https://arxiv.org/pdf/1809.02235v3), Theorem 8 p. 29, treats equal-count Gaussian pulls, not this allocation problem. [Waudby-Smith and Ramdas](https://proceedings.neurips.cc/paper_files/paper/2020/file/e96c7de8f6390b1e6c71556e4e0a4959-Paper.pdf), (1.2) and Theorem 2.1, use sequential hypergeometric observations for a single population under random ordering.

### From honest intervals to recovering all bits

For any budget $b$ meeting the infimal risk requirement take an honest rule with risk at most $6\epsilon/5$. Fix every other missing label at zero. Put $d=\lceil4a\rceil$, $t_0=\lfloor(m-d)/2\rfloor$, $t_1=t_0+d$. Draw independent fair bits $U_i$ and place exactly $t_{U_i}$ ones uniformly in block $i$, independently. This only averages valid fixed completions. The two possible signed gaps in group $i$ differ by at least $4\epsilon$. Decode each interval to its unique candidate when possible, breaking ambiguity arbitrarily. Simultaneous coverage and maximum width strictly below $4\epsilon$ suffice. By Markov the whole vector is recovered with probability at least $9/10-(6/5)/4=3/5$. Expectations include failures.

### Why the logarithm survives adaptation

If $b\ge km/80$ we are done. Otherwise choose a uniform block $J$ and a uniform nominal bit vector $S$, independently. Under $P$ set $U=S$; under $Q$ flip only bit $J$ of $S$. Neither $S$ nor $J$ goes to the auditor. In either experiment $J$ is independent of the true vector and the **uncensored** run, including all reporting coins. With $r=\lfloor m/8\rfloor$, censor the transcript just before the $(r+1)$st new label in block $J$. Let $E$ mean no censoring and decoded vector equal to $S$. Then

$$P(E)\ge3/5-b/[k(r+1)]\ge1/2,\qquad Q(E)\le2/(5k).$$

Indeed at most $b/(r+1)$ blocks overflow per run. Under $Q$, drop the no-overflow constraint and condition on the true vector and full run. Exactly one error is necessary, and then just one index can be $J$. This also covers correlated failures. Checking only the selected bit would lose the factor $1/k$.

Compare laws of $S,J$, the tape and the censored transcript, **not** the hidden placements. Conditional on the past, every compatible placement gives the same actions. A new label in a block of total $t$ after $s$ distinct inspections with $x$ successes has probability $(t-x)/(m-s)$ of being one. All other blocks have identical kernels in the two experiments, even with overlapping unselected groups. Repeats cost no information. For $s<r$, at least $m/8$ of each color remain since $t_0\ge m/4-1$ and $s\le r-1$. The two probabilities lie in $[1/8,7/8]$ and differ by at most $8d/(7m)$. The Bernoulli divergence is bounded by $(p-q)^2/[q(1-q)]\le16(d/m)^2$ using $\log x\le x-1$. Summing expected conditional log ratios, with $N_J$ the uncensored number bought there,

$$D(P\Vert Q)\le16(d/m)^2 E_P\min(N_J,r)\le16(d/m)^2 b/k.$$

If $r=0$ the two censored laws coincide, already impossible. Grouping by $E$ and using monotonicity gives the lower bound $\operatorname{kl}(1/2,2/(5k))$. At $k=1$ it is $\log(25/24)/2\ge1/50$ and its derivative in $\log k$ is $(1/2-q)/(1-q)\ge1/10$ for $q=2/(5k)$. Hence it is at least $\log(1+k)/50$. Combining, $b\ge k(m/d)^2\log(1+k)/800$. Now $d\le5\max(1,a)$ and $m^2\log(1+k)\ge m/2$ give the stated constant, also for subunit $a$.

### When a fixed allocation matches

For exactly $k$ equal groups of size $H$ whose missing sets are disjoint and each of size $m$, allocate $n=\min\{m,\lceil2(m/a)^2\log(20k)\rceil\}$ per group. At $n=m$ inspect all. Otherwise predraw $n$ independent uniform indices with replacement, paying only for the distinct union, and count repeats in the estimate. On any fixed completion these draws yield independent Bernoulli observations. Substitute $m\bar Y$ for the missing total and report radius $\epsilon/2$. The centered log-mgf has second derivative at most $1/4$ (tilted Bernoulli variance), so the two-tail miss probability is at most $2\exp(-na^2/(2m^2))\le1/(10k)$. A union bound suffices. This spends at most $kn$ on every path, proving matching orders for optimized nonadaptive and adaptive budgets. The crossover $a^2=m\log(1+k)$ concerns census **order**, not compulsory full inspection. When all missing sets coincide, one estimate and $\log20$ suffice for the same equal-size groups. Neither argument gives an allocation law for general overlap.
