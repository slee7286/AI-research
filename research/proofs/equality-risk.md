# Blind exploration at exact terminal risk

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/a2f3f5dd3fbd60cbf45ebc6d79305ea82ed96531/research/experiments/anonymous-paid-separation-reconstruction.md) · [Review](../experiments/anonymous-paid-separation-reconstruction.md#review-reward-blind-rl) · Written level 2 for the scoped implications only. Hermes gpt-6.3-astra derived the boundary transfer, allocation, converse and finite checks. The AI integrator independently rebuilt the critical steps, compared primary texts and edited the proof record. Human review pending.

This note fills only the fixed equality row of the shared-route model. Logs are natural. Set δ=1/10, s=1−δ, L=ln D, w=ln L, H=L/w. Take D sufficiently large and K=D. An episode chooses a route and column (i,k); it opens to observed k at rate a=1/2 on the common unknown route I and b=1/L on all other routes. A blank ends the episode. On opening, action u∈{1,2} yields an observed binary state Y with mean μₖᵤ independent of route. Transitions are fresh. Only a success at j pays one. Nature fixes I, the arbitrary table μ∈[0,1]^(D×2) and j before any draws. The learner jointly draws a list of whole blind policies reactive only within each episode, observes trajectories without rewards, learns j, may reuse all data and has m adaptive episodes. Both budgets are hard, including blanks. Success means the returned policy has fresh expected loss at most ε, with probability at least s over learning separately for every fixed triple. Let B_D be the least feasible blind cap.

## Terminal experiment and existence of the boundary

For θ∈[−1,1], the word O has m independent symbols (blank,+,−) with probabilities (1/2,(1+θ)/4,(1−θ)/4). Put

    ℓ(θ,x) = [θ⁺(1−x)+(−θ)⁺x]/2,
    R_m(ε) = inf_K sup_θ P_θ{ℓ(θ,K(O))>ε},

where K in the infimum denotes a randomized decision kernel returning a probability x∈[0,1], not a sampled deployment action.

1. **Equivalence.** Write θ=μⱼ₁−μⱼ₂. On reaching j use a fresh fair action and record Z=2Y−1 on action 1 and its negative on action 2. Then P(Z=1)=(1+θ)/2 regardless of baseline. Aiming at (I,j) gives the word and deploying there with action-1 probability x has loss ℓ. For the reverse comparison set μⱼ=((1+θ)/2,(1−θ)/2), all other pairs (1/2,1/2). One word symbol suffices per adaptive episode. Retain a nonblank on I, elsewhere thin it independently at rate b/a; other cases give a blank. Only at a retained j reach invert the sign encoding for the chosen action, never exposing the sign before that choice. On other reaches give a fresh fair bit. This gives the conditional law episode by episode even for randomized stopping with padding. The simulator knows the route, not θ.

   Integrate deployment randomization. Let zᵤ be the total probability of aiming at j and choosing u if forced open, over all routes. Value is at most a Σᵤ μⱼᵤ zᵤ, so moving this mass to (I,j) and filling the rest with action 2 weakly improves it; x=z₁ is available without θ. Also if total root mass on I is ≤1/2, value is ≤(a+b) maxᵤ μⱼᵤ /2. On the complementary subclass the loss is then ≥(a−b)/4=1/8−1/(4L)>ε eventually for each fixed ε<1/8. Thus success requires both a correct largest-mass route guess (fixed tie rule) and scalar success. Conversely we can deploy a guess and a mixture, and joint success suffices on all tables.

2. **Continuity at positive precision, including atoms.** For 0<c<C<1/2 set A=(1−c)/(1−C), r=AC/c. From any rule at precision C/4 form a rule at c/4 by replacing 2x−1 by its multiple A(2x−1) clipped to [−1,1]. For a true contrast of magnitude t>0 compare to the same sign at u=min(1,rt); this comparison is not used by the learner. Let y=sgn(θ)(2x−1). Old success at u means y≥1−C/u. If u=rt then Ay≥A−c/t≥1−c/t; if u=1 then Ay≥1−c≥1−c/t. Clipping preserves this lower bound, exactly the new success requirement. The zero contrast is safe. This handles endpoint atoms where merely rounding up t would run outside the parameter set.

   One-symbol total variation at these contrasts is (u−t)/4. Couple the m symbols and use the same kernel randomness on equality. By nesting and taking infima,

       0 ≤ R_m(c/4)−R_m(C/4) ≤ m(r−1)/4 = m(C−c)/[4c(1−C)].

   Thus the minimax value is continuous even though a particular rule's failure can jump.

3. **Nonvacuity.** For m=1000 take ε₋=1/(10m), t=5ε₋. At ±t the acceptable intervals are disjoint because t>4ε₋. Any decision therefore induces a test correct whenever the decision succeeds. The two word laws have TV at most mt/2, so equal-prior testing gives R_m(ε₋)≥(1−mt/2)/2=3/8 (sum the smaller probabilities on each word, divided by two). At ε₊=1/10, use the pure choice by the sign of the sum, blank zero. For |θ|≤2ε₊ even a wrong choice succeeds; otherwise the mean is mθ/2 and variance ≤m/2, so error is at most 1/(2mε₊²)=1/20 by Chebyshev. Continuity gives at least one fixed interior equality precision. This argument needs no numerical calibration or assumption about least favorable pairs. At m=0 the value is 1/2 by opposite unit gaps and a fair pure recommendation.

## Theorem and proof

For every fixed integer m≥0 and fixed 0<ε<1/8 with R_m(ε)=δ,

    B_D = (2+o(1)) D ln D / ln ln D.

In fact at the explicit cap below the best uniform excess of success over s is of order 1/w. All constants may depend on the fixed pair. No simultaneous-task inference is involved.

4. **One hard list.** For w>4 put

       T=⌈2L/(w−4)⌉,    F=5/ε²,    M=⌈FL⌉,
       k=⌊DT/M⌋,          q=k/D ∼ 2/(Fw).

   Eventually 1≤k≤D since T/M∼2/(Fw) and D/w diverges. Preassign T slots to each route. Draw a uniform subset of k columns, independently of the environment. In the ordered DT slots, give each selected column a block of M slots in label order, leaving all route labels in place. Assign leftover slots to column 1 and ignore them for estimation. Take fresh fair terminal actions throughout. Since kM≤DT, this is a precommitted list on every tape. It uses the same observations for discovery and for occasional high-quality estimation.

5. **Discovery.** Keep routes with at least ⌈fT⌉ openings, f=1/2−1/w. Take the unique passer or a fixed fallback. A good miss implies strictly fewer than fT opens; Chebyshev bounds it by w²/(4T). A union over bad routes and opening positions bounds any bad pass by

       D 2^T b^⌈fT⌉ ≤ exp{L−T(w/2−1−ln 2)} ≤ exp{−(1−ln 2)T}.

   The last inequality uses L≤T(w/2−2). Their sum η_D is o(1/w), since w²/T=O(w³/L). Neither calculation conditions on observed signs.

6. **A finite paid rule.** For q>0 choose integer g=max(1,⌈10m/q⌉). On θ=0,±1/g,…,±1, use a finite minimax linear program: for each word take a probability vector over 0,1, the endpoints of every grid success interval in [0,1] and one representative of each intervening open cell. Minimize a common upper bound on the grid failures, each a sum over words of the word probability times its failing mass. The grid constraints reproduce every possible rule's grid performance by moving actions within open cells to representatives and retaining endpoint atoms. The finite product of simplexes is compact; take any minimizer, breaking ties deterministically. Its grid risk is at most R_m(ε). Round a true magnitude up to the next grid point with the same sign. Failure at fixed x can only increase, and coupling the word costs at most m/(4g). The resulting rule has worst failure ≤δ+q/40. It is a single rule known before the data; no exact minimax optimizer or ability to decide an equality numerically is needed.

7. **Slack without conditioning on discovery.** Use all m paid slots on the guess and j with independent fair actions, ignoring them if j was selected. If selected, use the sign of the sum of the M designated blind symbols with blanks zero, breaking ties arbitrarily, and deploy the corresponding pure action. Otherwise use step 6 on the paid word. In either case deploy on the guess and j.

   Compare to an oracle that replaces the guess by I for paid play and deployment, keeping the entire blind list unchanged. For each fixed triple, conditional only on the subset and slot assignment, the selected sum has mean θV and variance ≤V, where V is the sum of the M opening probabilities, at least M/L≥F. Indeed each independent symbol has second moment equal to its opening probability. For |θ|>2ε its wrong-sign probability is ≤1/(4ε²V)≤1/20, and for smaller or equal magnitudes no mixture fails. Otherwise the oracle has exactly the independent word used in step 6. Averaging the ex ante inclusion of this particular j, the oracle fails with probability at most

       q/20 + (1−q)(δ+q/40) ≤ δ−q/40.

   Couple the actual learner to this oracle with the same blind data and the same future draws when the guess is right. Failure is at most δ−q/40+η_D<δ eventually. The shared gates can correlate screening and estimation; no independence after screening has been invoked. This proves sufficiency with exactly DT blind and m paid slots.

8. **Joint converse.** For a list padded to n take independent uniform I,J and the step 1 complementary completion at J with one common θ. Each θ averages legal fixed instances; no task is chosen from data. Let E mean no blind reach of J, p=P(Eᶜ), X the number of blind openings on I over all columns, and v=b+(a−b)/D. Conditional on the exogenous list tape the roots are fixed. Averaging over the labels and using a union bound,

       p ≤ nv/D,      E[X]=n/(2D).

   Both E and X have joint law independent of θ. Put h=(1−1/w)H and A₀=E∩{X≥h}. On A₀ the conditional distribution of labels, learner randomness and blind observations is independent of θ: no terminal bit from J was seen. Draw this state conditionally and use an independent word to simulate all paid choices by step 1. Extract x. This is one scalar kernel, so the infimum over θ of its success is at most s. For each θ the original contribution to success on A₀ is bounded by P(A₀) times this kernel's success. If A₀ is null its contribution is zero.

   For X<h compare the entire actual experiment P_θ, **including** the adaptive paid episodes, to Q_θ with every gate of rate b but the same labels, table, disclosure and learner. Under Q_θ the decoded route is independent of I, so its chance of equaling I is 1/D. Given labels, only the gate likelihood factors on I change. Each blank there contributes (1−a)/(1−b)≤1; each opening contributes a/b≤exp(w). This product rule follows by conditioning on the past and current choice at each slot; the terminal kernels cancel even at degenerate means. There are at most m further openings on I. Consequently, uniformly in θ,

       P_θ(success, X<h) ≤ exp(w(h+m))/D = exp(−H+mw) =: e_D = o(1/w).

   Grant free success on Eᶜ and add this uniform error before taking the infimum in θ. The worst success over all triples, denoted by S, satisfies

       S ≤ p + e_D + s P(A₀) ≤ nv/D + e_D + s n/(2Dh).

   For a feasible list S≥s. Hence n/(DH)≥(s−e_D)/(Hv+sH/(2h))→2, since Hv→0 and h/H→1. Step 7 gives the matching upper bound. This converse allows arbitrary dependencies among blind policies and adaptive use of the entire paid history.

9. **Price of the buffer.** Running just the scalar comparison on E instead of A₀, ignoring the route requirement there, yields S≤p+(1−p)s=s+δp. This remains true even if I is supplied for free at disclosure. At n=DT the gain above s is thus at most δTv=O(1/w), whereas step 7 guarantees at least q/40−η_D=Ω(1/w) without that gift. Neither this order comparison nor the theorem claims an optimal coefficient for the buffer or an exact second-order blind price.

## Dependency notes

The sign equivalence, grid rule and high-opening split are adaptations of disclosure-phases.md, steps 1, 2 and 7. The subset idea is in dense-rescue.md, §4, at fixed wrong-gate rate; exposure-threshold.md, step 8, compares shared screening data to an oracle at fixed positive exposure. Here the subset fits inside a shrinking per-column exposure budget, and its vanishing improvement pays both screen error and grid approximation. The complementary-pair warning in blind-price.md, step 1, matters: at exactly t=4ε, x=1/2 serves both signs. No Poisson price, inverse-quantile certificate or external theorem on exploration is assumed.

## Exact independent boundary check

For m=52 and contrast t=c/d, let a_i be the coefficients in ascending powers of ((d−c)+2d z+(d+c)z²)^52. By factoring the sign likelihood, the sum statistic suffices for the two simple alternatives. The Bayes testing error under equal priors is

    sum_i min(a_i,a_{104−i}) / (2 (4d)^52).

Iterating the integer convolution with these three weights gives an error strictly between 0.15266246 and 0.15266247 at t=1/5, and between 0.09914840 and 0.09914841 at t=2499/10000. The first lower-bounds failure at ε=1/24 by disjoint acceptance. For the second take ε=t/2. Pure sign with fair tie cannot fail below or at t, and above t its error is nonincreasing in magnitude by common-uniform coupling, bounded by this testing error. By continuity there is equality strictly inside (1/24,2499/20000). The comparison would not work at a pair of contrasts ±4ε: mixing equally covers both.

## Scope and attribution

Disclosure-phases steps 1,2,7 give the scalar experiment and split, dense-rescue §4 the subset idea. Ridel and Cohen PMLR 306 Thm 5.1 address reward-agnostic exploration; Jamieson et al. NIPS 2016 Claim 1 concerns sequential alternatives. New here is a vanishing uniform surplus at exact minimax equality.
