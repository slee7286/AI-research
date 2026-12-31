# The price of covering a route before disclosure

[Decision and sources](../experiments/colt-square-counter-dependency-cut.md#review-reward-blind-rl) · 31 December 2026 · Level 2. File locations and PDF pins refer to registration `e32cba828a8fc6606347ffaaae3b343edf147df8`.

The uniform leading constant is 9/5. With natural logs, write w = ln ln D, g = ln(D/(m+1)), z = g/w. Then

    B(m) = (9/5 + o(1)) Dz.

Precisely, for every τ>0 there is a finite R such that |B(m)/(Dz)−9/5|<τ for all integers D,m with D,m,z≥R. Neither divergence needs to keep pace with the other. This is the minimum hard blind budget itself, not a difference of budgets or an expected cost. The factor 2 is the number of probes per unit z needed on a covered route; the factor 9/10 is the fraction of routes one must effectively cover. Fixed-size random sampling lets every fixed good route enjoy that coverage probability.

Control: research/proofs/shared-route.md:19–21 and logarithmic-rescue.md:16. K=D, one good route I of rate 1/2, other rates b=1/ln D, fresh conditional transitions, every μ∈[0,1]^(D×2), task j paying only on (j,1). Nature fixes (I,μ,j) before randomness. One learner for each D,m must return a possibly mixed policy whose fresh expected loss is at most 1/16 with probability at least 9/10 separately for every triple. The blind list may correlate entire within-episode contingent policies but cannot use earlier blind trajectories in later blind episodes. After disclosure it can relabel and adapt for at most m episodes. No simultaneous task guarantee. Informal proof with internal independent checks, not human or formal verification.

## Argument

1. Inclusion despite adaptive rescue. Fix j=1 and all terminal means one. If the output assigns root mass x to route I across all columns, its value is at most x/2+(1−x)b. Thus x≤1/2 costs at least (1/2−b)/2≥3/16 for b≤1/8. Success forces I to be the uniquely largest root route mass, integrating deployment coins. Decode a largest mass, breaking ties deterministically. Average over uniform I independent of all tapes only after fixing this task and table.

   After a real prefix, simulate the learner's continuation on all-b gates, with the same disclosure, terminal law and learner coins. Let S contain the routes it tries and its decoded final guess, so |S|≤m+1 on every path. Couple actual and simulated paid trials by the same gate uniforms. Until the first actual request of I the records agree, including the decision to make that request. If no such request occurs they agree through the guess. Therefore actual success implies I∈S. This is a proof simulation, not extra data provided to the learner. See also shared-route.md:35,41–47.

2. Unequal allocations. Let P be the joint law of I, tape, real prefix and simulated continuation, and Q the same construction with an all-b prefix. Put E={I∈S}. Only under Q is I independent of S; P(E)≥9/10 and Q(E)≤(m+1)/D=e^(−g). Given the full exogenous policy tape, let N_i be the number of blind roots on i. They need not be equal or independent; their sum is at most the hard budget n (pad unused slots if needed). Since the roots are precommitted, E_P N_I≤n/D. On the all-one table, within-episode reactions, terminal observations, relabeling and the common simulation kernel have no extra likelihood factor. On a prefix with X opens among N_I probes of I,

       dP/dQ = (1/(2b))^X (1/(2(1−b)))^(N_I−X).

   Conditional on I and tape under P, X is Bin(N_I,1/2). Hence KL(P||Q)≤(n/D)d with d=kl(1/2||b)=(w−ln 4−ln(1−b))/2. Grouping on E by convexity of u ln u gives KL≥kl(P(E)||Q(E))≥(9/10)g−ln 2, since binary entropy is at most ln 2. Consequently

       B(m)/(Dz) ≥ (9/10−(ln 2)/g) w/d → 9/5.

   This does not test a task picked from the realized allocation, nor charge a likelihood for paid samples after a hit.

3. A blind subset and a hard shortlist. For all sufficiently large parameters set

       η = min(m,z)^(−1/4),   f = 1/2−η,   k = ⌈(9/10+4η)D⌉,
       q = ⌈64 ln(m+1)⌉,      s = ⌊m/(2q)⌋,  T = ⌈m/2⌉,
       t = ⌈ ln(D/(sη)) / (fw−ln 2) ⌉.

   Eventually 4η<1/10, k≤D, b≤1/8, s≥1 and fw−ln 2>0. Draw a uniform k-subset of routes without replacement. Precommit exactly t episodes on each of them on column 1, taking action 1 on an opening and the dummy action on a blank. Ignore terminal observations. Neither the subset nor any blind policy uses j. After the list, keep routes with at least ⌈ft⌉ opens. If empty or of size greater than s, return a fixed fallback without testing the list. Otherwise confirm only these candidates. All learners, including on fallback, may leave slots unused.

   Each fixed I is excluded with probability at most 1/10−4η. Since s≤m+1 and η<1, t≥2z. Conditional on inclusion the good miss costs at most 1/(4tη²) by the variance of the empirical fraction. This is ≤1/(8√z)≤η since η≥z^(−1/4). For any screened bad route the union over subsets of open positions gives

       Pr(pass) ≤ 2^t b^⌈ft⌉ ≤ exp(−t(fw−ln 2)) ≤ sη/D.

   So the expected number of bad passers is at most sη, and the probability of at least s is at most η. Outside these charged events the list contains I and has size from 1 to s, including the possible singleton. Markov controls the probability of fallback, not the number of episodes spent.

4. Paid confirmation. After disclosure use q fresh gate trials on each retained route, aimed at j, ignoring terminal outcomes. Require a unique route of empirical open fraction at least 1/4, else fall back. Conditional on any valid prefix containing I, a good miss has probability ≤exp(−q/8) and a bad pass ≤exp(−q/32) because b≤1/8. Indeed the centered Bernoulli log-mgf has value and derivative zero at zero and second derivative a tilted variance ≤1/4; exponential Markov optimized at tilt ±4 times the deviation gives the one-sided bound exp(−2q·deviation²). Union over at most s routes costs at most s exp(−q/32)≤1/(m+1)≤η. This spends at most qs≤⌊m/2⌋ even if every retained route has to be tested.

5. Terminal reserve and joint error. On the winner, use T fresh episodes on j. Score a blank by 0 and, on reaching j, choose an independent fair action and score 2Y−1 on action 1 and its negative on action 2. Deploy on the winner and j with the action indicated by the sign of the sum (positive for 1, ties arbitrary). Conditional on the past and a correct winner, these scores are independent with mean θ/2 and second moment 1/2, θ=μ_j1−μ_j2. No complementarity of the two means is required. For |θ|≤1/8 either action works, including equality. Otherwise wrong sign requires a sample-mean deviation greater than 1/16, costing at most 128/T≤256/m≤η eventually by Chebyshev and η≥m^(−1/4). Selection used none of these observations.

   The hard paid cost is ≤qs+T≤m on every path, including ties and overflows. The probability of any failure is at most

       (1/10−4η) + η [good miss] + η [too many bad] + η [confirmation] + η [terminal] = 1/10.

   Thus the confidence constraint holds at each sufficiently large pair, not merely in the limit. This is why reserving growing rather than fixed terminal accuracy matters.

6. Uniform cost. As m→∞, m/(2q)→∞, hence s≥m/(4q) eventually. Since m+1≤D and w≥1 eventually, q≤65 ln D and z≤ln D. It follows that

       0 ≤ ln(D/(sη))−g = ln((m+1)/s)+ln(1/η)
         ≤ ln(8q)+(ln z)/4 ≤ ln 520 + (5/4)w.

   In particular the per-candidate logarithmic confirmation cost adds only O(w) inside a logarithm of size g. With the ceilings included,

       B(m)/(Dz) ≤ kt/(Dz)
         ≤ (9/10+4η+1/D) [ (1+(ln 520+5w/4)/g)/(1/2−η−(ln 2)/w) + 1/z ].

   This tends to 9/5 uniformly since w/g=1/z, η→0 and w→∞. Together with step 2 this closes the match. No M approximation, terminal crossing certificate, expected-budget relaxation or uncharged tournament is used.

## Attribution and limits

The null list and KL method come from logarithmic-rescue.md. Jamieson, Haas and Recht, NIPS 2016, §§1.1 and 3.2, Problem 2, study a reservoir and null stopping, not this fixed route and hard confirmation cap. The matched leading coefficient, not the test idea, is the candidate contribution.

Independent reconstruction. Rebuilt the null coupling through first targeted contact including the final policy in m+1 possibilities. Under the good law the screen needs asymptotically 2z probes on the covered fraction. The extra coverage slack pays screening, confirmation and terminal error; after confirmation fresh trials alone estimate the action contrast. Both residual terms vanish without a relation between the two diverging parameters.

Requires the shared gate, K=D, a fixed task before randomness and both divergences. No claim for fixed paid budget, general MDPs or simultaneous tasks.

Hermes (gpt-6.3-astra) assisted in deriving, challenging and drafting the argument. An AI integrator reconstructed the proof, checked primary passages and revised scope and attribution. These are informal checks, not external, human, formal or priority verification.
