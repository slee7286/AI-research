# Screening can beat every precommitted audit

[Decision and independent check](../experiments/square-anonymous-print-equivalence.md#review-uai) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with analysis, checks and drafting. The AI integrator independently reconstructed the argument and edited this record. Not human or formal verification. No priority claim.

Yes. Two rounds can save an unbounded factor over every randomized precommitment, not just over uniform sampling. The mechanism is to discover which block matters without discovering which of its many group totals changed. The second purchase can then resolve that block instead of identifying the changed total.

Use [the common benchmark](../paper/uai/agenda.md). All unmarked logs are natural. Let r tend to infinity through integers, n=2^r−1, d≥0 any integer, 0≤L≤⌊√r⌋ an integer, P=2^(r+d−1). There are K=n·2^d groups, each of size h=(L+2)P, and M=(n+L+2)P people, all outcomes missing, all scores zero. For the incidence below, with universal factors uniform in d,L, at the **same** ε=17/[16(L+2)] and δ=1/10,

    B_A ≍ r,             B_N ≍ min{n,r+d},             B_U ≍ n log n.

These are least integer hard caps on distinct labels. Rules are chosen before the fixed completion, which cannot see the coins. Require ≥.9 joint coverage for every completion, and infimal worst-completion expected maximum endpoint distance ≤ε, failures included. Arbitrary randomized reports can use the whole labeled transcript. There is no promise on the labels.

Thus B_N/B_A ≍ min{n/r,1+d/r}: bounded for d=O(r), diverging for d/r→∞, saturating at order n/r for d≥n. For example d=r² gives a factor of order r. This onset is within the displayed family, not a characterization of all incidence matrices. L=0 suffices; L=⌊√r⌋ also gives ε→0, log K=o(εh), εh=o(h). This does not contradict the recovery theorem, even apart from growth conditions.

## 1. Public sets and units

Use disjoint blocks V_j of P people for each nonzero j∈F₂^r, a common block of LP people, and a core of 2P people indexed by (x,z)∈F₂^r×F₂^d. For every j≠0 and t∈F₂^d take the common block, V_j, and the half of the core on which χ_{jt}(x,z)=(−1)^(j·x+t·z)=+1. All coordinates and sets are public. For d=0 the second space has a single element. Each V_j serves 2^d reports; for d≥1 and r large, no person is private to one report.

Multiply intervals and gaps by h/P=L+2; thus a report estimates the count divided by P, and the width target becomes T=17/16. Write C for the common positive count divided by P, p_j for the fraction positive in V_j, f=2y−1 on the core, μ=E f, α_{jt}=E fχ_{jt}, with E here the uniform finite average. The target is

    C + p_j + (1+μ+α_{jt})/2.                                      (1)

The last term is in [0,1]. Indeed use 1_{χ=+1}=(1+χ)/2 and Eχ=0. All characters, now including j=0, are orthonormal: averaging over one differing bit kills a nontrivial product. There are as many as points, so expanding in this basis gives Σ_{j,t}α_{jt}²=E f²=1.

## 2. No bounded sparse certificate

Compare [restricted recovery](masked-odds.md), not arbitrary growing read. Its synthesis writes the requested incidence divided by a as a bounded row-norm combination of read-two incidences divided by their t_i. Each active priced row must itself be recovered on a column restriction of the requests with bounded row norm. Take D to bound both norms.

In the control's notation all requested rows have the same scale a=εh. If the norm bound is D, activation of any nonempty priced row i with scale t_i implies 1/t_i≤D/a by looking at one of its nonzero columns in the restricted recovery identity. Thus after multiplying synthesis by a, each binary row is a combination of read-two indicators with coefficient absolute sum ≤D². On q chosen columns at most 2q indicators occur. Round each coefficient toward zero to a multiple of 1/8. The column error is at most 1/4, so thresholding at 1/2 restores the binary pattern. At most ⌊8D²⌋ coefficients survive, from a fixed finite alphabet. Consequently only polynomially many patterns in q are possible for fixed D. But on the r−1 core points (e_i,0), i=2,…,r, fixing j₁=1 and t=0 realizes every pattern by varying the remaining j bits. This contradicts the polynomial bound. It rules out even positive, not necessarily constant, chances of recovery at bounded norm. Empty priced rows could simply be dropped.

## 3. Estimation tool and screening

For iid variables in [−1,1], error u of their average has two-sided probability at most 2 exp(−su²/2) from s draws: the second derivative of log mgf is a tilted variance ≤1, so the centered log mgf is ≤λ²/2; multiply and optimize at ±u. This also covers [0,1]. Thus s(u,H)=⌈2u^(−2) log(200H)⌉ observations per estimate suffice for simultaneous error ≤u on H estimates except on mass .01, by addition, without independence across estimates. All with-replacement draws of labels use independent indices on a fixed completion; repetitions use the cached bit. Set η=1/128.

To learn the energy E_j=Σ_t α_{jt}² of each prefix j, draw z,x,x′ independently uniform and buy the two labels (x,z),(x′,z). For every j compute

    f(x,z) f(x′,z) (−1)^(j·(x+x′)).

Its mean is E_z[(E_x f(x,z)(−1)^(j·x))²]=E_j by the same orthonormal expansion in z alone. Use s(η²,n) independent pairs. Flag j if the estimate exceeds 2η². On the simultaneous accuracy event each flagged energy exceeds η², so at most H₀=η^(−2)=16384 are flagged, and every unflagged |α_{jt}|≤√3 η≤2η. No union over t occurs. If the flag count exceeds H₀ use a fixed fallback report of width T without buying more. This exceptional case is charged to screening error, not to an expected budget.

## 4. Adaptive and precommitted upper bounds

Independently estimate μ to η with s(η,1) core draws and C to η with s(η/L,1) common draws if L>0 (otherwise use 0). For the second round take s(η,H₀) independent draws in each flagged block to estimate p_j to η, using fresh coins conditional on the flags. Use centers

    unflagged: Ĉ + 1/2 + (1+μ̂)/2;        flagged: Ĉ + p̂_j + 1/2.

In (1) the first error is at most 1/2+η+η/2+η, the second at most 1/2+2η. Both are below T/2. Always report nonempty intervals of radius T/2, rescaling back by P/h. At most four .01 charges cover all errors, including overflow. The hard cost is at most 2s(η²,n)+s(η,1)+1_{L>0}s(η/L,1)+H₀s(η,H₀), interpreting the common term as zero at L=0. This is O(r), since L²≤r.

N can predraw exactly these random experiments but take the block sample at every j before seeing any replies. Still use only the flagged estimates. Given the core screen the selected block samples have the same law as before, so no log n factor is needed for those samples. This costs O(n). A different N scheme estimates all α_{jt} and μ to η on s(η,K+1) iid core draws and estimates C as above. Use p_j=1/2 in (1); error ≤1/2+2η. This costs O(r+d). Choose the cheaper public scheme. The independence needed in the first scheme is between the screen and block draws, not between output errors. No cost here exceeds the number of draws, and collapsing repeats leaves the same reports.

## 5. Uniform upper bound

Take b=⌈A n log n⌉ for a sufficiently large absolute A, eventually below M. One legal realization of a uniform b-subset is to draw b iid uniform indices from all people, then augment their distinct set uniformly to size b. Permutation invariance gives the required subset law; equivalently, given the subset one can simulate the draw record conditional on it without labels. Use only the original draws. Each V_j and the common block if present receive binomial counts with mean at least b/(n+L+2). For such a count X of mean v, Pr(X<v/2)≤exp(−(1/2−1/e)v) by Markov on exp(−X). Thus except on mass <.01 all counts suffice for s(η,n) draws in each V_j and s(η/L,1) in the common block, since L²≤r. Conditional on the block identities, within-block draws are iid uniform. Estimate all p_j and C to η, ignore the core and use the flagged center everywhere. Count shortfalls use width-T fallback. This gives honest U at O(n log n), including failures.

## 6. A common converse for A and N

Whenever infimal risk is ≤T in scaled units, choose one honest rule with worst expected scaled maximum width W at most 13/12>T. Take a uniform hidden pair (J,T′) among the K rows. Put f=χ_{JT′}, make the common block zero, and fill each V_j with a single independent fair bit B_j repeated throughout. This is only a mixture of fixed legal completions. Core contributions in (1) are 1 on the hidden row, 1/2 elsewhere.

Fix the hidden pair and all coins, including report coins. At a reached transcript every unvisited block bit remains independent fair: changing those bits reproduces the path by induction. If even one unvisited row fails to contain both totals for its two block-bit choices, conditional joint coverage is at most 1/2. Hence with probability ≥.8 every unvisited row contains both. By Markov, this and W<3/2 occur together with probability at least

    .8 − (13/12)/(3/2) = 7/90.                                    (2)

This uses the unconditional width expectation, not a width bound on successes. On this event, among unvisited prefixes only the hidden row can contain 2: each ordinary row contains 1/2 and has width <3/2. If J is unvisited, the hidden row does contain 2. Make a decoder on every transcript by taking the unique such unvisited row when it exists, otherwise returning no row.

For A specialize to T′=0, J uniform; (2) holds unchanged. List all visited prefixes and the decoder's prefix if present, at most b+1 names. With fixed tape and fixed block bits a depth-b binary tree has at most 2^b leaves (repeat buys give no branches; choices, stop and report are determined). The success probability for uniform J is ≤(b+1)2^b/n, also after averaging. By (2) this forces b=Ω(r), e.g. b≤r/2 eventually fails.

For N retain the full uniform pair. Regard the entire precommitted subset as purchased, even if a report ignores part of it. Its chance of touching V_J is ≤b/n by independence. Off that event the decoder recovers the full pair on (2). With the tape and block bits fixed there are at most 2^b possible replies and at most one decoded pair per reply. Hence

    7/90 ≤ b/n + 2^b/(n·2^d).                                       (3)

For b≤min(n,r+d)/32 the right side is at most 1/32+2^(1−31(r+d)/32), eventually too small. This prices every randomized precommitment, not only a fixed allocation or a linear estimator. A targeted design cannot use a label-independent guess for the critical prefix and then credit itself with the other labels there.

## 7. Uniform converse, including random local counts

A one-hidden-row argument with pure block bits alone would not force the extra logarithm: one hit would reveal the entire bit. Instead let J be uniform and T′=0, core and common block as in step 6. Independently let B_j be iid fair and, given them, fill each V_j independently with iid Bernoulli labels of parameter 15/16 for B_j=1, 1/16 otherwise. Consider this law conditional on B_J=1. It remains a mixture of fixed completions. With probability 1−o(1) all empirical fractions are within 1/64 of their parameters by step 3 and P≥(n+1)/2. Coverage and W<13/10 jointly have probability at least .9−(13/12)/(13/10)=1/15, also under this conditioning. On their intersection with the fraction event, row (J,0) has total ≥123/64, while each (j,0) with B_j=0 has total ≤37/64. The difference 43/32 exceeds 13/10.

Suppose b≤c n log n, c=10^(−4). Write t_j for the uniform count in V_j, s for that in the core, q=(log n)/32. Under the conditioned law the tape is still independent of J, which is still uniform. E t_J≤c log n and E s≤2c log n. Except on probability at most (32+8 log 2)c by Markov, t_J≤q and s≤(log₂ n)/4. From any report form the set D of j with t_j≤q whose scaled interval for (j,0) has supremum ≥123/64. On all the good events above, J∈D and every member of D has B_j=1. We show that under the two count bounds this has probability o(1).

For this last bound remove the conditioning on B_J=1, paying at most a factor two when restoring it. For |D|≤√n, fix tape, subset and all block replies. J is still uniform before the core replies; the common block is zero. The at most 2^s core strings can produce small lists covering at most 2^s√n indices in all. When s≤(log₂ n)/4 the chance of hitting J in such a list is ≤n^(−1/4). For |D|>√n, fix also J, hence all core replies. Before conditioning on any coverage or empirical-fraction event, the posterior B_j are independent because the subset is label-independent and the prior factors. At t_j≤q even the most favorable observed block string has high-to-low likelihood ratio at most 15^q. Thus each selected j still has low probability at least 1/(1+15^q)≥n^(−1/8)/2 since log(15)/32<1/8. The chance all members are high is at most exp(−n^(3/8)/2). These bounds apply to fully data-dependent D because it is fixed by the conditioning. Consequently 1/15−o(1)≤(32+8 log 2)c+o(1), impossible. This proves Ω(n log n) without replacing a random count by its expectation inside a likelihood.
