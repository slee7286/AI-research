# The moving precision boundary under a hard blind cap

The excess-risk scale is 1/ln ln D. Below that scale the leading constant stays two. Above it no bounded multiple of the discovery budget works. The unit here is a hard cap, not an expected number of episodes.

Precisely, let D=K tend to infinity through integers, L=ln D, w=ln L, H=L/w, δ=1/10 and s=1−δ. Fix any integer m≥0 and any compact [e₀,e₁]⊂(0,1/8). For any public ε=ε_D in that interval with a reachable equality boundary and Δ=R_m(ε)−δ>0 tending to zero, let B_D be the minimum feasible blind list cap in the model below. Then

- wΔ→0 implies B_D/(DH)→2;
- wΔ→∞ implies B_D/(DH)→∞.

In fact the same comparison gives, with F=5/ε²,

    max{2, w ln(1+10Δ)} − o(1) ≤ B_D/(DH) ≤ max{2, 20F wΔ} + o(1).       (1)

The remainders are additive, with uniform estimates on the compact interval once the deficit is sufficiently small. Thus bounded multiples suffice exactly when wΔ is bounded, including for oscillating sequences. This does not identify the exact coefficient in the crossover. No hypothesis that ε_D converges, a derivative exists or an equality precision is unique. This is a uniform corollary of the existing equality argument, not a new general MDP theorem.

Source 932d6537969c1cf7dfc1d30dacbdd61e2c774565. Key `paid-endpoint-redundancy-audit:d83ff7f9ab9220a3d634b310ee2154c40965ded23ba68ab6fc46a8b8ec49be93`. Research registration `research/experiments/paid-endpoint-redundancy-audit.md:127–133`. All internal line references below are to that source revision.

1. Experiment and risk. Use `research/proofs/equality-risk.md:5–18`. A root (i,k) opens to observed column k at rate a=1/2 for i=I and b=1/L otherwise. A blank ends the episode. On opening, the learner chooses u=1 or 2 and observes a Bernoulli terminal state Y with mean μₖᵤ independent of route. Transitions are fresh. Only Y=1 in column j pays. Nature fixes I, the full arbitrary table μ∈[0,1]^(D×2) and j before any draws. One learner for each D jointly randomizes a list of whole reward-blind policies reactive only within each episode. It learns j after the prefix, can reuse all trajectories and may run m adaptive episodes; both caps charge blanks. It must return a policy of fresh expected loss ≤ε with probability ≥s over learning separately for every triple. No simultaneous or data-selected task.

   For θ=μⱼ₁−μⱼ₂, a fair action on reaching j gives the sign 2Y−1 on action 1 and 1−2Y on action 2. Its probability of plus is (1+θ)/2 for every baseline. Playing (I,j) thus gives an iid m-symbol word with blank,+,− probabilities 1/2,(1+θ)/4,(1−θ)/4. Deploying on (I,j) with action-1 probability x has loss

       ℓ(θ,x) = [θ⁺(1−x)+(−θ)⁺x]/2.

   R=R_m(ε) is the infimum over randomized word-to-x kernels of sup over θ∈[−1,1] of Pr_θ(ℓ>ε). Randomness in choosing a kernel output is learning randomness; x is not rounded to a sampled action.

2. Why this is also a lower comparison. Complete column j by ((1+θ)/2,(1−θ)/2) and every other column by (1/2,1/2). Given I, one independent word symbol simulates each adaptive paid episode: retain any opening on I, thin independently by b/a elsewhere, and treat rejects as blanks. Do not show the sign before the terminal action. On a retained j reach invert the encoding for the chosen action, and on other reaches supply an independent fair bit. This reproduces the conditional law at each step, including stopping with ignored padding, for one simulator not knowing θ.

   Integrate deployment randomization. Let zᵤ be the joint mass of aiming at j and taking u if forced open, summed across routes. Value is ≤a Σᵤ μⱼᵤ zᵤ. Moving that mass to (I,j) and assigning unused mass to action 2 weakly increases value, giving the extractable x=z₁. Also if the total root mass on I across all columns is ≤1/2, value is ≤(a+b) maxᵤ μⱼᵤ /2, so on this completion loss is ≥(a−b)/4=1/8−1/(4L)>e₁ eventually. Consequently actual success implies both scalar success and correct largest-root-mass decoding of I (fixed tie rule). This strict inequality is uniform; a smaller fixed loss cutoff would not suffice over the whole range.

3. Finite terminal rule, before any data. Put g=max{1,⌈m w²⌉}. On θ=0,±1/g,…,±1 take a minimax linear program with, for each word, one probability vector on 0,1, all endpoints of the closed grid success intervals in x, and one point of each intervening open cell. Minimize an upper bound on every grid failure probability (sum word probability times failing mass). Membership is constant inside each cell; retaining endpoints separately preserves all atoms. The product of finitely many simplexes is compact, so an optimum r_g is attained and r_g≤R. Round a true nonzero magnitude up, preserving sign. Fixed-x failure can only increase, and changing the word law costs ≤m/(4g) by coupling, since the one-symbol total variation is a quarter of the contrast change. Hence the same LP rule has worst failure ≤U=r_g+m/(4g) and

       R ≤ U ≤ R + ξ,       ξ=m/(4g) ≤ 1/(4w²).

   No optimizer of the continuum problem or knowledge of Δ is required. This is the grid argument of `disclosure-phases.md:20–24` with a mesh independent of the unknown deficit. Exact comparisons at the public precision, no computational efficiency claim.

4. One list, two uses. For w>4 set

       T₀=⌈2L/(w−4)⌉,   M=⌈FL⌉,   f=1/2−1/w,
       η=w²/(4T₀)+exp{−(1−ln 2)T₀}.

   For integer T₀≤T≤M assign T slots to each route. Draw a uniform subset of k=⌊DT/M⌋ columns independently before play. In the DT slots, leaving route labels fixed, give each selected column a disjoint block of M slots in label order. Fill any remainder with column 1, ignored for estimation. Use independent fair terminal actions. The inclusion probability of each fixed j is q=k/D, with T/M−1/D≤q≤T/M; kM≤DT pathwise. The subset is not selected for passing the screen.

   On the first T₀ slots of each route require ≥⌈fT₀⌉ opens. Use the unique passer or a fixed fallback. A good miss implies strictly fewer than fT₀ opens, costing ≤w²/(4T₀) by variance. Any bad pass costs at most

       D 2^T₀ b^⌈fT₀⌉ ≤ exp{L−T₀(w/2−1−ln 2)} ≤ exp{−(1−ln 2)T₀}

   by union over positions and L≤T₀(w/2−2). Thus screen error ≤η=o(1/w) since w³/T₀=O(w⁴/L)→0. No requirement on terminal bits entered this calculation.

5. Actual success gain. Use m fresh fair-action attempts at the guess and j. If j was selected, ignore the paid signs and choose the pure action by the sign of its designated blind sum (blank zero, arbitrary tie); otherwise use the LP on the paid word. Deploy on the guess and j. Compare to an oracle changing only the guess to I in paid play and deployment. Conditional just on the list's slot assignment and subset, each selected sum has mean θV and variance ≤V, where V is the sum of its M opening probabilities, ≥M/L≥F. This follows from the second moment of each independent signed symbol. If |θ|≤2ε, even the wrong pure action on the true route succeeds. Otherwise the chance of a wrong sign, including ties adversely, is ≤1/(4ε²V)≤1/20. Outside the subset the oracle uses an unselected independent paid word. Couple on the same blind data and identical future draws when the guess is correct. Thus for every fixed triple actual failure is at most

       q/20 + (1−q)U + η ≤ U − q/20 + η,                              (2)

   since U≥R≥1/10. Screening and estimation need not be independent. In particular at T=T₀ the uniform success gained over 1−R is at least q/20−ξ−η, where q=(2/F+o(1))/w uniformly: T₀/H=2w/(w−4)+O(1/H), M=FL+O(1), and w/D→0. This pays even a deficit much smaller than the grid error; what must be o(1/w) is the total error charged against the gain, not necessarily o(Δ).

6. Round the budget, not the risk. To price the same construction at a specified precision, set

       T=max{T₀, ⌈M[20(U−δ+η)+1/D]⌉}.

   Since F lies between two positive constants, T₀/M→0 and U−δ≤Δ+ξ→0; eventually T≤M and k≥1. The 1/D term pays for the entire subset floor. Then q≥20(U−δ+η), so (2) is ≤δ without any uncharged rounding. Dividing DT by DH, the second entry of the maximum is 20F wΔ+o(1): the errors are O(w(ξ+η+1/D)+1/H), using M/H=Fw+O(1/H) and bounded U. This proves the upper side of (1). In particular when wΔ→0, T=T₀ eventually. There is no extra independent screening budget.

7. Unobserved-column obstruction. Fix any feasible list padded to n. Average over independent uniform I,J independent of the entire exogenous learner tape, with step 2's completion at J for one common θ. Each θ averages legal fixed triples. Conditional on the tape the blind roots are fixed. Let E be no blind opening at J, p=Pr(Eᶜ), X the number of blind openings on I across all columns, and v=b+(a−b)/D. Each slot reaches J with averaged probability v/D, and opens on I with probability 1/(2D). Thus

       p ≤ nv/D,                         E[X]=n/(2D).

   On E, the conditional joint state consisting of labels, tape and observed prefix is θ-free: no target bit was seen. The same holds on E intersected with any event determined by labels, design and blind gates. Draw this conditional state, independently supply a paid word, simulate by step 2 and extract x. This defines one scalar kernel for the entire conditional event, not a different worst θ per tape or label. Its infimum success is ≤1−R. A null event contributes zero. Grant free success on Eᶜ before taking the infimum over θ. If S is this learner's worst success over all triples, then

       s ≤ S ≤ p+(1−p)(1−R)=1−R+Rp.                                    (3)

   In particular Δ≤Rnv/D, even if the route is gifted at disclosure. At n=DT₀ the gain can be at most R T₀v=O(1/w), matching step 5 in order. For arbitrary n this already gives n/(DH)≥wΔ/(R Lv), with Lv→1. The sharper logarithmic version in (1) follows from the independent product check below.

8. Discovery and estimation must succeed together. Put h=(1−1/w)H. For each θ compare the whole trajectory experiment, including adaptive paid play, with the law having all gates of rate b, keeping the same labels, table and learner. Under this null the decoded label is independent of I, so matches it with probability 1/D. On a fixed history conditional on labels, choice kernels and terminal kernels cancel in the likelihood ratio, even for deterministic outcomes on their support. Each opening on I costs a/b≤exp(w) and each blank there costs (1−a)/(1−b)≤1. At most m further openings on I are possible after disclosure. By step 2, uniformly in θ,

       Pr_θ(success, X<h) ≤ exp{w(h+m)}/D = exp{−H+mw}=:e=o(1/w).

   The cutoff is on the integer X via a real inequality, so no downward integer replacement of the likelihood exponent is needed. Grant Eᶜ success and use the scalar comparison only on A=E∩{X≥h}. Add the uniform low-event bound before taking the infimum. Markov's inequality gives

       s ≤ p+e+(1−R)Pr(A) ≤ nv/D+e+(1−R)n/(2Dh).

   Therefore n/(DH)≥(s−e)/[Hv+(1−R)H/(2h)]→2 as a lower bound, since Hv→0, h/H→1 and 1−R→s. This does not multiply marginal guarantees or select a contrast after seeing discovery. Together with (3) and step 6 it resolves both registered implications. The logarithmic term in (1) is comparable to wΔ since Δ/R≤ln(R/δ)≤Δ/δ by integrating 1/t between δ and R.

Dependencies and contrary routes. `research/proofs/equality-risk.md:38–77` already contains the slot reuse, oracle coupling, null likelihood and buffer at exact equality. `disclosure-phases.md:12–36,46–59` supplies the scalar model, log nonopening cost and joint split; `exposure-threshold.md:72–86` supplies the shared-data oracle precedent. The addition is uniform error control and inversion of both comparisons at the moving risk, not attribution of those ingredients as new. Substituting a moving ε into the fixed strict-phase asymptotic would leave an uncontrolled error in units DH. The strict-pair barrier in `blind-price.md:17–31,166` is not an identity for R at arbitrary precision; at |θ|=4ε, x=1/2 passes for both signs. Nor may one infer that concentrating probes optimizes the leading estimation coefficient: the earlier cheaper-mixture conjecture failed (`research/experiments/paid-feedback-quantifier-bridge.md:252–264`). Here concentration merely supplies a uniform order of gain.

## Product bound instead of a union bound

 Conditional on tape and labels write N_J for attempts aimed at J and N_IJ for those at (I,J). Independence of fresh gates gives Pr(E | design,I,J)=(1−a)^N_IJ (1−b)^(N_J−N_IJ). The counts have means n/D and n/D² respectively, regardless of dependence between slots. Applying Jensen to the exponential, not to the minimax risk, gives

       Pr(E) ≥ exp(−nγ/D),   γ=(ln 2)/D+(1−1/D)[−ln(1−1/L)].

   By (3), δ≥R Pr(E). Hence n/(DH)≥w ln(R/δ)/(Lγ). The elementary bounds b≤−ln(1−b)≤b/(1−b) give Lγ=1+O(1/L+L/D). Since ln(R/δ) is bounded and w(1/L+L/D)→0, the additive error is o(1) even for a diverging normalized price. This proves the other lower term of (1). Highly uneven lists cannot evade it by saturation on lucky tapes.

## Scope and independent audit · 31 December 2026

Written proof, maturity 2. Internal locators refer to revision `932d6537969c1cf7dfc1d30dacbdd61e2c774565`. [Registered question, checks and credit](../experiments/paid-endpoint-redundancy-audit.md#review-reward-blind-rl).

Equality-risk lines 38–77 and disclosure-phases lines 12–36 supply reuse, the null and no-hit controls. This is a uniform moving-risk consequence. Ridel and Cohen ICML 2026 Thm 5.1 and App B.2 consider a subsequent offline use, and Jamieson, Haas and Recht (2016 pp. 5–6) iid reservoir search, not this shared-route paid comparison.

With symmetric completion and a fixed target, retain I openings and thin all others. The sign is hidden until the action. At good rate 1/2, other rate 1/9, contrast minus 2/5 I compared exact probabilities of all three-symbol outcomes on three calls for every route-type and action pattern (1728 identities). Conditional one-step equality suffices by induction for adaptive paid play. Given no target opening, the history is contrast-free. Jensen applied to the product of blank probabilities bounds it below by exp of minus n times the averaged log cost divided by D. It cannot be applied to the optimized risk. In the other direction keep assignments fixed and couple to the correct route before charging screen error. Uniform subset inclusion is within 1/D of T/M, and slot reuse costs no independent second prefix. Grid and screening losses are little-o of 1/w, not necessarily of the deficit.

This is close to the fixed equality proof. No sharp crossover constant, conversion from risk to precision distance, uniformity for increasing paid budgets, or arbitrary MDP claim.

Hermes gpt-6.3-astra derived the moving-risk bounds and oracle comparison. The AI integrator independently reconstructed the argument, checked controls and edited the proof and claim record. Human review outstanding.
