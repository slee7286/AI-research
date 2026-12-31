# The cost of leaving all 52 episodes for the task

31 December 2026 · Written argument, level 2 · [Trial and integrator review](../experiments/square-paid-prefix-certificate.md#review-reward-blind-rl) · pass on the registered question.

One fixed paid horizon and gate family, taskwise success and mixed output. No exact numerical value of the terminal minimax risk.

## Statement and model

```text
Write L=ln D, w=ln ln D, H=L/w, R=R52 and s=1−R. For the minimum hard blind list length B_D(52),

    lim_{D→∞} B_D(52)/(D H) = (9/5)/s.

This is an informal proof with an independent derivation of the converse (level 2), not an
    estimate of R. The coefficient lies between approximately 1.99770 and 1.99831. In particular
    the growing-rescue coefficient 9/5 alone would underprice this budget.

Scope: integer D→∞, K=D, one common good route I with gate a=1/2, other gates b=1/L. A root
    (i,k) yields observed k on opening and a blank otherwise; at k the chosen action u gives an
    observed Bernoulli terminal state of mean μ_ku, independent of i. All transitions are fresh
    given choices. Only success at j pays. For each D one learner must succeed separately for
    every (I,μ,j) fixed before randomness, μ∈[0,1]^(D×2). It draws a joint list of complete
    policies, reactive within episodes but not across blind trajectories. After j is disclosed
    it can relabel, search adaptively and use all outcomes. Exactly 52 paid episodes including
    blanks, padding if needed. Success means fresh expected loss of the returned, possibly mixed
    policy ≤1/16 with probability ≥9/10 over learning. Neither simultaneous task success nor
    expected sample caps.
```

## Derivation

```text
1. Terminal experiment and output. Throughout take D sufficiently large that b ≤ 1/8. Put
    θ=μ_j1−μ_j2 and ℓ(θ,x)=[θ⁺(1−x)+(−θ)⁺x]/2 for action-1 mass x. R is the infimum, over
    randomized maps of 52 iid symbols to [0,1], of the supremum over θ∈[−1,1] of Pr{ℓ>1/16}. The
    blank,+,− probabilities are 1/2,(1+θ)/4,(1−θ)/4. On the good route aimed at j, choose a
    fresh fair action on opening and use Z=2Y−1 for action 1, its negative for action 2. Its
    conditional sign mean is θ on any table. Using x on this route and column gives loss exactly
    ℓ. Conversely set the two means at j to ((1+θ)/2,(1−θ)/2) and both means elsewhere to 1/2.
    For either selected action one sign of mean θ simulates Y by inverting the transformation.
    This is the reduction of logarithmic-rescue.md:22–30 and target-rescue.md:23–31, with b≤1/8
    eventually.

   For an arbitrary returned policy, integrate its own deployment coins. If at most half the
    root probability uses I across all columns, its loss on this subclass is at least (a−b)max_u
    μ_ju/2 ≥3/32>1/16. Decode the largest route mass with fixed tie breaking. Let z_u be joint
    mass of aiming at j and using u if forced open, summed over routes. Since z_1+z_2≤1 and the
    value is ≤a∑_u μ_ju z_u, moving those masses to (I,j) and completing unused mass to action 2
    cannot decrease value. Thus for x=z_1, real success implies BOTH correct decoding and
    ℓ(θ,x)≤1/16. The decoder and x require no knowledge of θ or I. This implication, not
    optimality of a pure deployed action, is needed.

2. Fix a column without fixing the route from the data. For a proposed feasible learner of
    length n, put v=b+(a−b)/D. Under the auxiliary all-fair terminal table, average the
    pointwise requirements over a uniform I independent of the tape. Each precommitted blind
    root has mean opening probability v over I, so the expected total number of blind reaches is
    at most nv. There is one deterministic j with probability p≤nv/D of any blind reach of j
    under this average. Choose it from the learner's law, not the realized list. Keep I uniform
    for the rest of the comparison. On E={no blind reach of j} the joint sublaw of I, tape and
    prefix is identical when we change only column j to the complementary pair for any θ.
    Indeed, use the same gate draws and all outcomes off j; no bit at j is needed on E. The
    probability p of Eᶜ is unchanged too. Grant success there. Bounding attempts instead of
    reaches would lose this step.

3. Simulate on every fixed oracle word o, even words of zero probability at a particular θ. Use
    the all-fair prefix law of step 2 without conditioning on E. Take the full independent
    learner seed (including future learning coins), plus fresh independent thinning and
    off-column coins. They and the prefix are generated independently of the word. After
    disclosure, consume the next symbol on every paid episode. On a good request use its open
    indicator, on a wrong request retain an opening with probability b/a independently. On a
    retained reach of j simulate the chosen action's Y with the sign, elsewhere use a fresh fair
    Y. A blank gives only the dummy transition; a rejected sign is discarded. Pad ignored slots.
    Integrated against the word law at θ, this gives exactly the real paid kernel on E by
    induction: decisions precede the next gate, the action may react to the gate but does not
    see the underlying sign, and the next unused symbol is independent of the past. Routing,
    stopping, terminal reuse and output may otherwise depend on the entire observed history.
    Only the proof simulator knows I.

   For each o define ν_o(C) to be the probability, over the preceding auxiliary draws, of E,
    correct decoding by this simulation, and x∈C. It is a θ-independent subprobability measure.
    The target is a bound on ν_o([0,1]) for EVERY o, not just its expectation. An adaptive route
    search can be more successful on some sign sequences than on others.

4. A wordwise inclusion bound. For this same o, from the same prefix also simulate a
    continuation treating every request as wrong, with the same thinning and other coins. Let
    S_o contain its requested routes and decoded final guess. It has size ≤53 pathwise. Until
    the first real request of I the simulations coincide, including the decision to make it;
    without such a request they agree through the guess. Consequently real correct decoding
    implies I∈S_o. No equality of continuations after that first request is required.

   Let P use the good-route prefix with fair terminals, Q an all-b prefix with fair terminals;
    both include uniform I, tapes and the common all-wrong continuation kernel at fixed o. Do
    not include the real paid observations in this likelihood comparison. Under Q only, I is
    independent of S_o, so Q(I∈S_o)≤53/D. Here an all-wrong continuation at fixed o need not
    have iid b gates: we use only its cardinality, lack of access to I and equality of its
    kernel under P and Q. If N_I is the blind count at I and X its openings, the prefix density
    is

       dP/dQ = (a/b)^X ((1−a)/(1−b))^(N_I−X).

   The root counts are fixed given the exogenous list tape and have sum ≤n. Dependence between
    list entries is immaterial. X given I and tape is Bin(N_I,a); within-episode choices and
    fair terminal draws contribute no likelihood. Hence KL(P||Q)≤(n/D)d, where
    d=kl(1/2||b)=(w−ln 4−ln(1−b))/2. Group the likelihood by inclusion and its complement
    (convexity of u ln u); binary entropy is at most ln 2. With g=ln(D/53)>0 this gives,
    uniformly in o,

       ν_o([0,1]) ≤ P(I∈S_o) ≤ C_n := min{1, ((n/D)d+ln 2)/g}.

   This is unconditional in the prefix. Conditioning the KL calculation on E or a successful
    search could distort the price. The null list is inherited from shared-route.md:41–47 and
    list-constant.md:15–25. The word-by-word simulation and completion below have an antecedent
    in target-rescue.md:35–47 and dense-rescue.md:49–55. Here the sharp list information bound
    replaces their missing-route mass estimate, and no blind REACH replaces no attempt.

5. Joint risk, not a product assumption. Complete ν_o to mass C_n with an atom at x=1/2 and
    divide by C_n. This defines one legal randomized known-route rule A on all words,
    independent of θ (zero mass would simply give zero contribution). For each θ the actual
    success averaged over I is at most p+C_n Pr_θ{ℓ(θ,A)≤1/16}, by steps 1–4. Every θ has
    average success ≥9/10. Take the infimum over θ for this single rule. Since its worst success
    is at most s, necessarily

       9/10 ≤ nv/D + s C_n ≤ nv/D + s ((n/D)d + ln 2)/g.             (1)

   There is no exchange of minimax order or assumption of an attained worst gap. Rearranging,

       n/(D H) ≥ (9/10 − s ln 2/g) / [H(v + s d/g)].

   As D grows, Hv=1/w+O(H/D)→0, g/L→1 and d/w→1/2. Thus the liminf is at least (9/5)/s. This
    applies directly to any feasible n, without presupposing its order. Applying the older
    inclusion inequality only on all-one means, then multiplying by terminal success, would not
    justify (1).

6. Legal upper bound. The strict s>9/10 needed here is checked below. Fix any c with
    (9/10)/s<c<1 and any κ>0. Choose a known-route rule of worst success at least r with
    (9/10)/c<r<s; possible by the definition of s. Fix 1/(2+κ)<f<1/2. Draw a uniform k=⌈cD⌉
    subset without replacement. Precommit t=⌈(2+κ)H⌉ episodes on each of those routes at column
    1, action 1 on opening and dummy otherwise. Ignore all blind Y. Keep routes with ≥⌈ft⌉
    opens. Choose the sole passer if unique and a fixed fallback route otherwise. This needs no
    paid confirmation and uses no knowledge of j.

   Each fixed I is sampled with probability k/D. Given inclusion, its miss probability is at
    most 1/[4t(1/2−f)²] by variance. For any bad route a union over sets of opening positions
    costs ≤2^t b^⌈ft⌉. The probability of any bad passer is at most exp{L−t(fw−ln 2)}=o(1),
    since (2+κ)f>1. Thus the winner is correct with probability at least c−o(1), uniformly in
    the triple. On every branch, even fallback, use exactly 52 fresh episodes on the chosen
    route and disclosed j, record a blank or fair-action sign in each slot, use the rule, and
    deploy its mixture on that route and j. Conditional on a correct winner these are exactly
    the unselected known-route symbols. Success is ≥(c−o(1))r>9/10 for all sufficiently large D,
    not just at the limit. The hard budgets are kt and 52 including ties, blanks and multi-pass
    outcomes. The limsup is at most c(2+κ); send c down to (9/10)/s and κ down to zero after the
    limit. This matches (1). The subset screen adapts list-constant.md:29–41; its growing paid
    confirmation/estimation split at :43–51 is not used.
```

## Stress test

```text
A different converse avoids both KL and wordwise completion. Use the same fixed j, fair prefix,
    E and exogenous learner tape. Before drawing paid data run the continuation on 52 forced
    blanks; call the set of attempted routes and decoded guess S₀. Put A=E∩{I∈S₀}. Its
    membership is determined before the paid word and is θ-independent. On A generate the whole
    auxiliary state conditional on A independently of a fresh word and simulate all real paid
    trials by thinning as in step 3. This gives one ordinary terminal rule, so the worst joint
    success contribution on A is at most Pr(A)s (zero if A is null). On E outside A, unless some
    wrong route opens, the real history follows the blank path through the guess and cannot be
    correct: by induction it never even requests I. The chance of any paid wrong opening is ≤52b
    by summing conditional probabilities before each gate, regardless of reuse after it opens.
    Thus 9/10≤p+52b+s Pr(A); no conditioning on observing 52 actual blanks.

For any fixed 0<ρ<1 set h=(1−ρ)H. Under Q, Pr(I∈S₀)≤53/D. On X<h the prefix likelihood is at
    most exp(wX)≤D^(1−ρ), since its blank factor is ≤1. This portion of A costs ≤53D^(−ρ) under
    P. The rest has mass ≤E_P X/h≤n/(2Dh) by the precommitted counts. Substitution gives

    9/10 ≤ nv/D + 52b + s[53D^(−ρ) + n/(2D(1−ρ)H)].

Let D→∞ then ρ↓0. The same liminf follows. This check allows a learner to give priority to
    unusually favorable terminal histories; it only charges the first departure from a
    forced-blank path on a wrong opening. Such a charge would not automatically vanish for
    growing m. Separately, the screen has a strict exponent gap for each fixed f and κ, and
    exactly kt blind slots even if every bad route passes. There is no implicit event-dependent
    extension of either budget.

Exact terminal slack. Reconstructed logarithmic-rescue.md:30,96,102 against
    target-rescue.md:81–85,91. Let W sum signs with blanks zero, U independent uniform on
    [−1/2,1/2], x=clip_[0,1](1/2+(W+U)/13). Reflect negative θ. At |θ|≤1/8 all mixtures succeed.
    For θ>1/8, failure is W+U<13(1/2−1/(8θ)). On [v/d,(v+1)/d] the left law of W is
    stochastically smallest (common gates and monotone sign uniforms) and the right cutoff
    largest. For d=6144, v=d/8,…,d−1, the upper probability is the left expectation of
    clip_[0,1](7−W−13d/[8(v+1)]). Thus the check covers a continuum, not just grid points. At
    W=k−52 the left mass has numerator [z^k]((d−v)+2dz+(d+v)z²)^52 and denominator (4d)^52.

Independent exact check. For each v substitute z=2^800 and read base-z digits of the powered
    integer (every coefficient is bounded by the total mass (4d)^52 < z). Verify their sum.
    Multiply the digit at k by min(u,max(0,(59−k)u−13d)), u=8(v+1). Divide the sum by u(4d)^52.
    Cross multiplication puts all 5376 cells strictly below 199/2000, maximum at v=1522 (about
    0.09923733258). Thus s>1801/2000. The jitter need not be optimal.

Conversely, take d=10000 and v=2501. At θ=±v/d the two successful action intervals are disjoint
    (unlike at 1/4). The likelihood ratio is ((d+v)/(d−v))^W. Thus R is at least the
    positive-parameter probability of W<0 plus half that of W=0 by equal-prior testing. The same
    digits give about 0.098964586; summing half the smaller of opposite masses agrees exactly.
    Substitution brackets the asymptotic coefficient between 1.99770 and 1.99831. Use exact
    fractions for inequalities.
```

## Credit and scope

Jamieson, Haas and Recht, NIPS 2016 paper 6072, §3.2 Claim 1, Thm 2 and Cor. 1 concern coin search with null stopping control or equal counts. Here a hard blind list may be unequal, no correctness under the null, and a fixed downstream risk survives. The growing-rescue screen is from list-constant.md.

Internal references and line numbers use `d4506e1eb2c033a8d94f031780773c9963351b7a`. The registration pins the primary documents. A Hermes researcher (gpt-6.3-astra) developed the argument and tested its failure modes; the AI integrator selected, edited and independently checked the derivation. Not human review, formal verification or a claim of priority.
