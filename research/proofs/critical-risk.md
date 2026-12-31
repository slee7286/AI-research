# A common list at the critical disclosure boundary

31 December 2026. Venue unassigned. Source 47a0db8dea522903aa68ff773589c8a405d4403b, `research/experiments/anonymous-paid-destination-crosswalk.md:60–66`. The internal references below are to this source. Written mathematical argument with a separate check, not formal or human verification.

## Statement

Let K=D tend to infinity through integers, L=ln D, w=ln L, H=L/w, δ=1/10 and s=1−δ. Fix an integer m≥0 and a compact interval [e₀,e₁] inside (0,1/8). For any public sequence ε=ε_D in this interval such that

    Δ = R_m(ε) − δ,                  wΔ → c ∈ (0,∞),

we have, for the hard blind list cap and scalar price defined below,

    B_D/(DH) = max{2, w C_m(ε)} + o(1).                                    (1)

This is an additive comparison with a moving quantity. Even the branch of the maximum need not be decided in advance. The proof requires neither differentiability nor an optimizer, and does not assert a formula in c alone.

**Experiment.** Nature fixes I,j in {1,…,D} and μ in [0,1]^(D×2) before any random draws. A root (i,k) opens to k with probability a=1/2 if i=I and b=1/L otherwise. A blank ends the episode. On opening, action u=1 or 2 gives a Bernoulli terminal state Y with mean μₖᵤ. Transitions are fresh. Only Y=1 in column j pays. Assume D large enough that b<a. The learner draws a joint list of whole blind policies before any observations; only within-episode reactions are allowed in this list. It sees trajectories without rewards, then learns j, can relabel and reuse everything, and may take m adaptive episodes. Both caps include blanks; ignored padding is allowed. B_D is the least feasible hard blind cap: separately for every triple, learning must return a policy of fresh expected loss at most ε with probability at least s. Policies may mix; their fresh evaluation integrates that randomness.

**Scalar experiments** (`research/proofs/disclosure-phases.md:12–18`). Write θ∈[−1,1], x∈[0,1], and

    ℓ(θ,x) = [θ⁺(1−x)+(−θ)⁺x]/2.

O consists of m independent symbols (blank,+,−) with probabilities (1/2,(1+θ)/4,(1−θ)/4). R=R_m(ε) is the infimum over randomized O-to-x kernels of sup_θ Pr_θ{ℓ(θ,x)>ε}. In the augmented experiment choose a nonnegative finite-mean intensity Λ independent of θ and O, reveal it, supply N|Λ ∼ Poi(Λ) and N independent signs of mean θ, independent of O and otherwise conditionally independent given N,θ. C=C_m(ε) is the infimum of EΛ over laws and rules in this experiment with sup_θ Pr_θ{ℓ>ε}≤δ. In particular this is a single rule, and the supremum is outside the exposure randomization.

## Proof

### 1. Reductions, including mixed output

On a reach of j take a fresh fair action. Record Z=2Y−1 on action 1 and Z=1−2Y on action 2. For θ=μⱼ₁−μⱼ₂, the plus probability is (1+θ)/2 regardless of the baseline. Targeting (I,j) gives the paid word, and deploying there with action-1 probability x gives exactly loss ℓ. The optimum value is a maxᵤ μⱼᵤ.

For both converses, work at any common θ with μⱼ=((1+θ)/2,(1−θ)/2) and all other pairs fair. Given I, simulate any paid episode with the next symbol of O: keep an opening on I, retain it independently with probability b/a on another route; all rejects and blanks are blanks. On a retained j reach invert the sign encoding for the action chosen, without showing the sign before that choice. Give an independent fair state at other reached columns. This implements the conditional law at each step, hence also under adaptation, relabeling and stopping with padding. Learner coins may be kept on a common tape.

Given the returned policy integrate its deployment coins. Let zᵤ be the probability of aiming at j and using u if forced open, summed across routes. Its value is at most a Σᵤ μⱼᵤ zᵤ. Move that mass to (I,j) and fill the unused mass with action 2: x=z₁ is extractable without θ and cannot do worse. Moreover if the total root mass on I across columns is ≤1/2, the value is at most (a+b) maxᵤ μⱼᵤ/2, so loss on this subclass is at least (a−b)/4=1/8−1/(4L)>e₁ eventually. Actual success thus implies both scalar success and decoding I by the largest root mass, with fixed tie-breaking. These are the two implications of `equality-risk.md:16–18` and `moving-risk.md:26–28`, not independent events.

### 2. Uniform reserve and the size of the price

Put F=5/ε², bounded above by 5/e₀². With constant exposure F, ignore O and deploy a pure action by the sign of the Poisson sign sum (break ties arbitrarily). The sum has mean Fθ and variance F by conditioning on its count. At |θ|≤2ε even the worse pure action succeeds; otherwise Chebyshev bounds failure by 1/(4Fε²)=1/20. Thus C≤F. Mixing branches of experiments is legitimate: if the same intensity could result from two branches, resample the branch conditional on Λ, since the observation law at that intensity is identical and the branch weights do not involve θ. In particular mixing this backup with a zero-exposure rule of risk ≤R+τ, τ>0, using backup weight (Δ+τ)/(Δ+τ+1/20), is feasible for all sufficiently large D. Send τ down to zero.

Conversely, on N=0 the exposure is just θ-free randomness independent of O, so the supremum of unconditional failure is at least R Pr(N=0)≥R exp(−EΛ). Hence

    ln(1+10Δ) ≤ C ≤ F Δ/(Δ+1/20) ≤ 20 F Δ.                              (2)

In particular wC is bounded. For the actual transfer let β=w⁻² and choose a feasible scalar law and rule of mean ≤C+β, possible by the definition of infimum. Mix in the same backup with probability β. Its resulting mean u and worst failure satisfy

    u ≤ C+(1+F)β,        u ≤ F+β,        risk ≤ δ−β/20.                 (3)

This buys an explicit margin for o(1) normalized cost even if the near-minimizer has a D-dependent extreme tail. No strict-phase limiting remainder has been used. The backup and zero-count comparison are from `disclosure-phases.md:36`.

### 3. Finite-list lower bounds

Pad a feasible list to n, and for each θ draw independent uniform I,J independent of its entire exogenous tape, using step 1's completion at J. This averages legal fixed triples; J is not sampled from the list. Conditional on the tape the blind roots are fixed.

**Estimation.** For each blind slot r aimed at J with opening rate pᵣ set dᵣ=−ln(1−pᵣ). Use a scalar intensity with the law of Λ=Σᵣ dᵣ over these slots. Its mean is nγ/D, where

    γ=(1−1/D)[−ln(1−b)]+(ln 2)/D.

Indeed for each slot targeting J has probability 1/D, independently of using I, also of probability 1/D. Given Λ, redraw labels and tape conditionally; this θ-free conditioning is on finitely many possible pairs of counts for each D. Split the Poisson signs independently among J-slots with probabilities dᵣ/Λ (do nothing at zero). Conditional on the design, the count generating function is exp(Σᵣ dᵣ(zᵣ−1)), so the counts are independent Poisson(dᵣ). Open iff nonempty and use the first sign in each occupied slot. This gives the exact independent gates and signs, with extras discarded. Carry out the complementary simulation of blind outcomes after action choices, sample off-J gates and fair states directly, and simulate paid play and extract x by step 1. This one scalar kernel has failure ≤δ at every θ. Thus, as in `disclosure-phases.md:28–34`,

    n/(DH) ≥ wC/(Lγ) = wC + o(1).                                      (4)

Here b≤−ln(1−b)≤b/(1−b), hence Lγ=1+O(1/L+L/D); use (2). This finite comparison includes uneven correlated lists.

**Discovery.** Let E denote no blind opening at J, p=Pr(Eᶜ), X the total number of blind openings on I, v=b+(a−b)/D and h=(1−1/w)H. Slotwise averaging gives p≤nv/D and E[X]=n/(2D). Gates and labels have θ-free law. On A=E∩{X≥h} even the conditional prefix, labels and tape are θ-free: no bit from J occurred. Draw that conditional state and use an independent O to simulate paid play, extracting x as above. This single scalar kernel has infimum success over θ at most 1−R; a null A contributes zero.

On X<h compare the entire law, including the paid episodes, to a null with all gates at b and the same table, labels, tape and learner. The decoded route under the null is independent of I. Given the labels, only gate factors on I remain in the likelihood, by successive conditioning on the past and current choice. Each blank contributes (1−a)/(1−b)≤1, each opening contributes a/b≤exp(w); there are at most m further openings on I. Even deterministic terminal states have identical kernels on their support. Thus for each θ

    Pr_θ(success, X<h) ≤ exp(w(h+m))/D = exp(−H+mw) =: e.

Grant free success on Eᶜ. Add this uniform error before taking the infimum on the assembled bound; Markov gives

    s ≤ p + e + (1−R) Pr(A) ≤ nv/D + e + (1−R)n/(2Dh),
    n/(DH) ≥ (s−e)/[Hv+(1−R)H/(2h)] = 2 + o(1).                       (5)

Indeed Hv→0, h/H→1, e=o(1/w) for fixed m, and 1−R→s. This is the joint cutoff in `moving-risk.md:61–79` and `equality-risk.md:61–75`; decoding alone would lose the terminal factor. Equations (4) and (5) hold for the same list.

### 4. From any revealed law to D hard column capacities

We need the reverse transfer at a moving mean, using the screening slots themselves. First consider an auxiliary experiment with every assigned attempt retained independently at rate b. On retention it supplies a fresh sign of mean θ; otherwise it gives a blank. It also supplies O independently. Step 6 will realize this experiment up to the screen error.

For the law in (3) introduce a virtual integer demand M conditional on Λ with distribution Poi(LΛ). Thus E M=Lu. Given M, taking M trials of rate b yields a retained count with conditional generating function given Λ

    E[(1−b+bz)^M | Λ] = exp(LΛ b(z−1)) = exp(Λ(z−1)).

The retained signs in order have precisely the required law. We must implement that mixture under a deterministic total, not buy the random sum of D independent demands.

Let Q(t)=min{k≥0:Pr(M≤k)≥t} for 0<t<1. It is finite and nondecreasing, and Q(U) has the law of M for U uniform on (0,1), since Q(U)≤k iff U≤Pr(M≤k). Set integer capacities

    tᵣ=Q(r/D)   (1≤r<D),              t_D=0.

The cost is bounded without a tail moment beyond the mean:

    (1/D) Σᵣ tᵣ ≤ Σ_{r=1}^{D−1} ∫_{r/D}^{(r+1)/D} Q(v) dv ≤ E M = Lu.     (6)

The intervals paying for a capacity are deliberately one rank to the right of the intervals using it. Randomly permute the D distinct ranks over the D columns before any play, so every fixed j has uniform rank r, even for equal capacities. Given this rank draw U uniformly in ((r−1)/D,r/D), independently of all trials. For r<D the request Q(U) fits tᵣ. Use the first Q(U) slots in the block, ignoring the remainder. For r=D return an arbitrary mixture in the auxiliary experiment. No physical attempt from this last block is required.

To check the decision rule, in the ideal comparison include the last interval too. Draw Λ from its conditional law given M=Q(U) in the virtual experiment. This kernel is independent of θ: for any k of positive probability reweight the chosen intensity law by exp(−Lλ)(Lλ)^k/k! and normalize (with the usual mass one at k=0, λ=0). Null k need no rule. Couple fresh retained signs and O, and apply the rule in (3) at this Λ. The marginal pair (Λ,M) is exactly the desired pair because U is marginally uniform. Conditional on M, the auxiliary symbols used are independent of Λ. On every rank except D the actual auxiliary decision can therefore equal the ideal one. The price in worst failure is at most 1/D, not a total variation assertion between a continuous intensity and a finite grid of representatives. In particular

    auxiliary risk ≤ δ−β/20+1/D.                                        (7)

All costs in (6) are deterministic under permutation. Only a fixed-target marginal is required in (7); no averaging over the environment in the upper bound is necessary. The tail rank may carry a large fraction of the mean, but costs only its probability in risk.

### 5. Finite choice of design and rule, with the grid charged

The conditional sampling in step 4 is an existence witness. It can be removed, as can knowledge of C, Δ or a near-optimal law. Enumerate the finitely many nonnegative integer vectors t of length D with Σ tᵣ≤DL(F+1). For each, the auxiliary data are the uniform rank r, its tᵣ ternary symbols with probabilities (1−b,b(1+θ)/2,b(1−θ)/2), and O. The step 4 witness is a kernel on these data: additional conditional draws are just private randomness.

Use the signed grid 0,±1/g,…,±1, with g=⌈(m+2F+2)w³⌉. For each possible observation use a probability vector on 0,1, the endpoints of all closed grid success intervals in [0,1], and one point of each intervening open cell. Membership in each interval is constant on each such cell. Moving all output mass to these representatives while keeping endpoints distinct preserves every grid risk, including atoms. A finite linear program minimizes the common upper bound on the grid failure probabilities, averaging over rank and both words, by compactness of the product of simplexes. Keep vectors with optimum ≤δ−β/40 and minimize Σ tᵣ among them (fixed tie choices). By (3), (6), (7) and 1/D=o(β) at least one exists eventually; the selected total S satisfies S≤DLu. This construction uses exact public parameters; it makes no efficiency or bit-complexity claim.

Round |θ| up on this grid with sign unchanged. For fixed x failure can only increase; at θ=0 no rounding is needed. Couple observations at both parameters with the same rank. Each paid symbol costs at most 1/(4g) in total variation, each auxiliary symbol at most b/(2g), by direct subtraction. Thus the extra failure is at most

    ξ = (m/4+bS/(2D))/g ≤ 1/(4w³) = o(β).                              (8)

This uses the average capacity, not the maximum, because the same ex ante rank is coupled on both sides. This extends `disclosure-phases.md:20–24` and `moving-risk.md:30–34` to a list-dependent observation length. It neither rounds x across a boundary nor exchanges the supremum with averaging.

### 6. Realization on the very same gates

For w>4 set

    T₀=⌈2L/(w−4)⌉,     T=max{T₀,⌈S/D⌉},     f=1/2−1/w.

Preassign T slots per route. In the ordered DT slots leave these route labels fixed, and give each rank a disjoint block of its selected length tᵣ, targeting the column assigned to that rank by the independent permutation. Fill any remaining slots with column 1 and ignore them for estimation. Use fresh fair terminal actions throughout. A block can cross many routes; no root depends on outcomes. Screen the first T₀ slots of each route, using the unthinned gates. Keep a route with ≥⌈fT₀⌉ openings, using the unique passer or a fixed fallback. A good miss entails fewer than fT₀ opens, so Chebyshev costs ≤w²/(4T₀). By a union over routes and positions, the bad-pass probability is at most

    D 2^T₀ b^⌈fT₀⌉ ≤ exp{L−T₀(w/2−1−ln 2)} ≤ exp{−(1−ln 2)T₀},

since L≤T₀(w/2−2). Thus the screen error η is bounded by the sum of these two terms and is o(β), since w⁴/T₀=O(w⁵/L)→0. This sharpens the error accounting for the same screen as `moving-risk.md:36–47`.

At disclosure, in j's designated block retain an opening independently with probability b/a if its route equals the guess, otherwise retain it surely. Report discarded openings as blanks to the decoder. Use m fresh fair-action slots at the guess and j, apply the selected kernel to the rank, thinned block and paid word, and deploy the resulting x there. Even fallback pays at most the same caps.

Compare unconditionally to an oracle replacing the guess by I for thinning, paid play and deployment only. For each fixed triple, conditional just on the assignment, every designated slot under the oracle is independently retained with probability b: on I it is a·(b/a), elsewhere b. The signs are fresh of mean θ on every retained slot even at arbitrary baselines. The online word is independent and has law O. These facts apply before conditioning on the screen; given passage the thinned symbols need not have that law. Use the same streams for both procedures so that decisions agree whenever the guess is right. By (8) actual failure is at most

    δ−β/40 + ξ + η ≤ δ                                                   (9)

for all sufficiently large D. This is the oracle device of `exposure-threshold.md:84–86` applied to arbitrary mixed-route blocks, not a second exploration stage. Finally (3), (6) and S≤DLu give

    DT/(DH) ≤ max{2w/(w−4), wC+(1+F)/w} + 1/H
             ≤ max{2,wC} + o(1).                                        (10)

There is no sum of discovery and estimation costs. The excess of the first entry over 2 vanishes, as does the second entry's debit uniformly on the compact precision range. This includes the tie and oscillation around it. Equations (4), (5), (9), (10) prove (1).

## Independent checks and falsification

**Different packing calculation.** No quantiles are needed to verify the critical implementation. For the same virtual demand put pₖ=Pr(M=k), J₀=⌊√D⌋. Allocate exactly ⌊Dpₖ⌋ columns of length k for 1≤k≤J₀; put the rest at zero and permute. Cost is at most D E M. For a fixed target, keep the ideal mass p₀ at zero, and mass ⌊Dpₖ⌋/D at each positive retained k, with the ideal conditional rule given k. The zero-length ranks have enough mass for the original p₀; sample that branch there with conditional probability p₀ divided by the new zero mass if positive, and use a fallback for the rest. Unlike rounding intensities in total variation, this keeps a common subprobability law of the virtual count and decision. The omitted mass is bounded by

    J₀/D + Pr(M>J₀) ≤ J₀/D + Lu/(J₀+1) = o(w⁻²),

since u≤F+1. This independently suffices in (7) with that error replacing 1/D. The sign law can also be checked directly: given λ, the probability of k retained and l missed out of the random demand is exp(−Lλ) λ^k ((L−1)λ)^l/(k! l!), the product of two Poisson masses. Summing over l leaves exactly Poi(λ), including λ=0. No high-probability guarantee on fitting a random population is used.

**Separate check on the low-opening term.** After the real prefix simulate only an all-b continuation. The set of its paid routes plus the decoded route has size at most m+1. Real and simulated decisions can coincide until the first request of I, including the request itself; if no such request is made they agree through decoding. Thus real success implies I is in that set. Under an all-b prefix too the set is independent of I, and on X<h the prefix likelihood is at most exp(wh). This bounds low-X success by (m+1)exp(−H), also negligible, with no adaptive paid likelihood factor. This is the continuation check of `disclosure-phases.md:46–55`, independent of using the full likelihood in step 3.

**Nonvacuity and necessity of both prices.** Recheck `equality-risk.md:20–28`. For m=1000 take ε₋=1/10000, ε₊=1/10. At ±5ε₋ the acceptable sets are disjoint and word TV≤5mε₋/2, so testing gives R_m(ε₋)≥3/8. At ε₊ a pure decision by the paid signed sum (blanks zero) has failure ≤1/(2mε₊²)=1/20 by its mean mθ/2 and variance ≤m/2 for |θ|>2ε₊; smaller contrasts are safe. For continuity take 0<d<e<1/2, A=(1−d)/(1−e), r=Ae/d. To go from e/4 to d/4 scale 2x−1 by A and clip to [−1,1]. Compare true magnitude t>0 with u=min(1,rt) of the same sign. Old success gives signed coordinate ≥1−e/u, hence after scaling ≥1−d/t (if u=1 use A(1−e)=1−d); clipping preserves the bound. The word coupling cost is ≤m(r−1)/4. By nesting and infima this proves continuity on the interval. Thus for any c>0, R=δ+c/w occurs there for every sufficiently large D. By (2), sufficiently small fixed c with 20(5/ε₋²)c<2 forces the discovery branch, while 10c>2 forces the exposure branch. This verifies that neither price is redundant without identifying the switching c. For m=0 the two unit contrasts and a fair pure recommendation give R=1/2, so no such sequence exists.

**What would fail.** The separate screen in `disclosure-phases.md:38–44` costs order DH and its finite-mean law of large numbers is for a fixed law. It cannot by itself establish (10). Even a demand taking value D with probability 1/D and zero otherwise has mean one and the probability of no positive count in D iid draws tends to exp(−1); uniform concentration from only a first-moment bound is invalid. This is a diagnostic for the argument, not a counterexample to (1). Rounding every population mass up need not fit either. Conditioning retained samples on a screen can bias them even for one slot. Opposite gaps at exactly 4ε both allow x=1/2. No identification of R by a touching-pair test, or use of the fixed-law calibration in `blind-price.md`, is needed.

## Review and attribution

31 December 2026 · Written level 2. Hermes (gpt-6.3-astra) developed the construction and drafted the argument. The AI integrator reconstructed the critical steps, checked the scope against primary sources and edited this record. [Review and AI credit](../experiments/anonymous-paid-destination-crosswalk.md#review-reward-blind-rl). No formal, human or priority certification.
