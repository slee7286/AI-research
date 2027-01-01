# The price of a shortlist at disclosure

1 January 2027 · Written proof, maturity 2, not externally reviewed. [Independent review, sources and AI credit](../experiments/closed-structural-trace-correspondence.md#review-reward-blind-rl).

Controls: [growing contact](growing-contact.md), [the lock](locked-contact.md), [moving contact](moving-contact.md) and [critical risk](critical-risk.md).

Sibling proof references are at revision 38d81fd23e834734e45a7cd0e75446baae28b82d. Natural logarithms throughout.

## Statement

For each sufficiently large integer D let K=D, m=⌊√D⌋, ℓ=⌊√m⌋, L=ln D, w=ln L, c=ln 2, a=1/2, b=1/L. Fix I,j in [D] and a table μ in [0,1]^(D×2) before any sampling or learner randomization. Each root choice (i,k) opens to k with probability a on i=I and b otherwise, and a blank ends the episode. On opening, action v gives a Bernoulli state of mean μₖᵥ. Transitions are fresh. Only success at j pays. The learner precommits jointly to whole blind policies, may react within an episode, sees states without rewards, learns j and can reuse its histories. Before any paid observation it fixes at most ℓ routes. All m adaptive paid slots and the returned policy are restricted to those routes. Both caps count blanks. Let B_list be the least hard blind cap for which **one** learner achieves failure probability ≤.1 separately for every such triple. Failure means fresh expected value loss **strictly greater** than ε, integrating the deployment coins in value. Use the same definition with one route for B_lock and without the restriction for B_D. This is the model of `critical-risk.md:17–33` and `locked-contact.md:11`, not a simultaneous guarantee.

A paid slot on (I,j) with a fair action gives a symbol in {0,+1,−1} of law P_θ=(1/2,(1+θ)/4,(1−θ)/4), θ=μⱼ₁−μⱼ₂: code blanks by zero, and outcomes Y by 2Y−1 for action 1 and 1−2Y for action 2. With W the sum of m independent slots put A(t)=Pr_t(W<0)+Pr_t(W=0)/2, h(t)=Pr_t(W=0). Take d=d* the interior root A(d)=.1 and ε=d/4. On (I,j), action-1 probability x has loss [θ⁺(1−x)+(−θ)⁺x]/2. We use the finite root and the growing-m straight cutoff, not a fixed-m asymptotic expansion (`moving-contact.md:49–55`, `growing-contact.md:114–163`).

**Theorem.** Put P=DL/(2cw) and U=ln w+1−ln c. Then

    (B_list−B_D)/P = U/2 − (3/2) ln(3/2) + O((ln w)²/w),              (1)
    (B_lock−B_D)/P = U − 2 ln 2 + O((ln w)²/w).                      (2)

In particular the ratio of the premiums tends to 1/2, **from above**. In fact

    B_list − (B_D+B_lock)/2 = P [ (1/2) ln(32/27) + o(1) ].         (3)

Equation (2) is the previous `locked-contact.md` (A). The price in (1) involves a change in the count of openings that a bad route must mimic, not a constant change in the leading DL cost. We also locate B_list up to o(D) by a finite linear program, without assuming balanced blind depths. This finer location is for the shortlist alone; we do not narrow the unrestricted bracket to o(D).

## 1. A gate problem and its terminal price

Write u=ln m, s=(w−ln w)/2, λ=ln((1−b)/b), q=ln(2(1−b))/λ, v_D=b+(a−b)/D, and τ=d h(d)/2. For n blind slots, write N_i for the number at route i and X_i for its openings. Condition on a precommitted design tape, padding to n as needed. Against the all-b gate law Q the likelihood under I=i is

    Λ_i = exp{λ(X_i−qN_i)}.

Let E_r(n) be the minimum uniform-I miss probability of a list of at most r routes based on the blind gate experiment, optimizing also over the design. With Λ_(k) in decreasing order,

    E_r(n) = 1 − max_{Σ N_i=n} E_Q[Σ_{k≤r} Λ_(k)]/D.                  (4)

Indeed the selected likelihood sum integrates to D times the success probability. Ties may be resolved by independent priorities; random designs average fixed-design values. The finite maximum is attained. Permuting the routes of an optimizer uniformly gives that miss for each I. Giving the learner arbitrary table outcomes cannot improve the minimax gate miss: take an uninformative table. The posterior ranking for a fixed experiment is standard list testing (Asadi Kangarshahi–Guillén i Fàbregas, arXiv:2110.14608v1, §III, Lemma 1, (13)–(26)). The design optimization and its connection to loss still have to be proved.

Write R(n) for the infimum of worst failure with the shortlist. We will show, uniformly for n≤2DL and E_ℓ(n)≤C₀/m for any fixed C₀,

    0 ≤ R(n) − [.1 + .9 E_ℓ(n) − τ v_D n/D] ≤ O(1/(mL)).             (5)

The left inequality needs no small-miss assumption. The upper bound is by an actual policy. In particular a miss at constant confidence, or a miss merely tending to zero, is not enough.

**Converse.** For fixed d<t<1 draw I,J independently uniformly and a fair independent sign σ. Set μ_J=((1+σt)/2,(1−σt)/2) and make all other columns fair. This averages legal fixed instances. If the list misses I, loss is at least (a−b)/2>ε eventually. For any deployment move its mass aiming at J to I with the same forced-open actions and fill unused mass with action 2 at (I,J). This cannot decrease value; the resulting x is the original probability of aiming at J and using action 1 if forced open, independent of the unknown sign given the output. Success implies scalar success, hence correct decoding by the side of 1/2 since t>d. This argument imposes identification only as a necessary condition on a subclass.

Condition on G consisting of J, the learner's exogenous tape and the blind gates. Let H be the number of openings to J; G fixes H. Supply H independent signs of mean σt and, independently given σ, a full m-slot word with law P_{σt}^m. Invert signs after the learner chooses actions at task openings. Simulate any paid request by a word slot, thinning openings independently by b/a off I and using fresh fair outcomes on other columns. This realizes every step, including stopping and ignored slots. All remaining randomizers are sign-free. Given G, the posterior π_i=Λ_i/ΣΛ_l on I is independent of the augmented signs, word and auxiliary coins. For fixed augmented data the blind list S does not require I to simulate. Even simulating the paid policy separately for each possible I, success has conditional probability at most π(S) times the larger posterior sign mass V, hence at most V times the sum of the ℓ largest π_i. This is not independence of actual errors.

The sign likelihood ratio is ((1+t)/(1−t)) to the total signed sum. Adding a sign to any fixed number of signs improves the half-tie test by t/2 times the old tie probability: at even length only ties matter, at odd length the changes from ±1 cancel by their odds. After k extra signs the tie probability is at most h(t). Indeed, with z=√(1−t²) cos φ and φ uniform on [0,π], it is E[((1+z)/2)^m z^k]≤E[((1+z)/2)^m], by the even cosine moments and symmetry. Thus E[V|G]≤1−A(t)+H t h(t)/2, even on extremely exposed columns. Averaging yields success at most

    (1−A(t))(1−E_ℓ(n)) + (t h(t)/2) v_D n/D,

since each precommitted slot hits the uniform J and opens with probability v_D/D. Only now send t down to d in this numerical inequality at fixed D. At d itself x=1/2 serves both signs. This proves the lower bound in (5); see also `locked-contact.md:40–49` for the one-route argument.

## 2. A uniform local sign credit

We need a single rule, not a test tuned to the unknown contrast. Here d≍m^(−1/2): TV of the opposite words is .8, so by the affinity ρ=(1+√(1−d²))/2, .8²≤1−ρ^(2m)≤md². Conversely .1≤Pr_d(W≤0)≤2/(md²). Set a_m=−A′(d)/h(d). The straight rule of `growing-contact.md:118–163` uses U₀ uniform on [−1/2,1/2] independently and returns

    2x−1 = clip((W+U₀)/(a_m d),−1,1).

Its proved zero-extra risk is ≤.1 for all sufficiently large m and all θ; a_m=(m/2)(1+O(d²)). Specifically the central-cell inequality there is at lines 132–145, and the two endpoint velocities at lines 147–163 use md²<24/7, justified independently at lines 122–124. We use these at the exact root only. With k extra independent signs of mean θ, add their sum to W in the **same** rule. For 0≤k≤⌈L⌉ we claim uniformly

    failure ≤ .1 − k τ + O(k m^(−1−1/8)),     τ≍1/m.                 (6)

For θ=t>0 only t>d/2 needs analysis, by the scalar loss; negative θ follows by reflection. Failure is the jittered sum falling below z=a_m d(1−d/t). Put e=m^(−1/8), r=t/d. First suppose |r−1|≤e. We give the lattice estimate explicitly. Write p_j(t)=Pr_t(W=j), γ=atanh(t), ρ_t=(1+√(1−t²))/2. Exponential tilting gives

    p_j(t)=ρ_t^m exp(γ j) Q_j(t),
    Q_j(t)=(1/π)∫₀^π cos(jφ)[1−p(1−cos φ)]^m dφ,
    p=√(1−t²)/(1+√(1−t²)).

Indeed the tilted slot has equal ± masses p/2. Here p∈[1/3,1/2] eventually. The bracket lies in [0,exp(−C φ²)] for some C>0. Integrating also over [0,1/√m] for the lower bound gives Q₀≍1/√m. Moreover

    |Q_j−Q₀| ≲ j² m^(−3/2),    |Q_{j+1}−Q_j| ≲ (|j|+1)m^(−3/2).

Use |1−cos(jφ)|≤j²φ²/2 and the difference-of-cosines formula. Differentiating the integrand for Q₀ in p bounds the derivative by O(m∫φ² exp(−C(m−1)φ²)dφ)=O(m^(−1/2)). Since |t²−d²|=O(e/m), p differs from its value at d by O(e/m), and ρ_t^m/ρ_d^m=1+O(e). In particular h(d)≍1/√m. Uniformly for |j|≤C′m^(3/8) with any fixed C′, exp(γ j)=1+O(e). Factoring the difference of consecutive tilted masses now gives

    p_j(t)=h(d)(1+O(e)),      p_{j+1}(t)−p_j(t)=d h(d)+O(e/m).

For the second estimate, exp(γ)−1=d+O(de), and the difference of the Q's contributes O(m^(3/8−3/2))=O(e/m). These estimates persist after convolving with any of the first k signs: the shifts are ≤⌈L⌉=O(ln m), and |z|=O(m^(3/8)).

For the current convolved masses P_j at z=j−1/2+f, 0≤f≤1, the decrease of the jittered CDF upon one further sign is exactly

    (1+t)[(1−f)P_{j−1}+fP_j]/2 − (1−t)[(1−f)P_j+fP_{j+1}]/2.

The two estimates give t h(d)−d h(d)/2+O(e/m)=τ+O(e/m), also on cell boundaries. Telescoping proves (6) near contact.

If |r−1|>e, even allowing the worst shift k+1, the standardized distance from the mean to the cutoff is at least

    (mt/2−z−k−1)/√(m/2) ≥ d√(m/2)(r+1/r−1) − O((k+1)/√m).

Here |1−1/r|≤1, the numerator is positive eventually and the variance per slot is 1/2−t²/4∈[1/4,1/2]. For r>1/2 outside the indicated neighborhood, (r−1)²/r≥e²/2 eventually (minimize at the nearer boundary on each side). The bounded-slot Berry–Esseen inequality has uniform O(m^(−1/2)) remainder, including t=1. It also gives .1=Φ(−d√(m/2))+O(m^(−1/2)) at contact by sandwiching the half-tie cutoff within one lattice step and using d²=O(1/m). Since d√(m/2) stays in a compact positive interval, the extra standardized distance buys at least a constant times e² in CDF slack, dominating (k+1)/√m and kτ. This proves (6) everywhere. In particular no exact finite-k calibration away from d is asserted.

## 3. Near-optimal list miss makes delay inexpensive

Let g=ln(D/(mℓ)) and F=exp(g). Under uniform I, any gate selection with miss O(1/m) and **expected** size ≤ℓ under Q satisfies

    Pr(Λ_I≤F) ≤ O(1/m)+Fℓ/D = O(1/m),
    Pr(Λ_I≤D²) ≤ m^(−1+o(1)).                                         (7)

The first bound charges selected low likelihoods by change of measure. For the second, given N=N_I≤4L, Λ_I≤D² implies X_I≤qN+2L/λ=O(L/w). Its probability under a is ≤2^(−N) exp(O(L ln w/w)): bound the binomial sum by that for ⌈4L⌉ trials up to O(L/w) using binom(n,k)≤(en/k)^k. All blanks already contribute 2^(−N) to the first event (including N=0). For N>4L the cutoff fraction is O(1/w), so the binomial Chernoff bound is exp(−(c−o(1))N)≤D^(−2) eventually. These bounds average over **any** depths and shared tape. By Markov and a union bound, conditional on I and design the chance some bad likelihood exceeds D² is ≤1/D. Thus in the full likelihood order

    Pr(rank(I)>1) ≤ m^(−1+o(1)).                                     (8)

This includes ties. It need not be o(1/m); charging failure on every second choice would not work.

Use a symmetrized optimal design in (4) for r=ℓ. Independently assign each slot a uniform column and use fresh independent fair actions, precommitted before the blind phase. At disclosure keep exactly the first ℓ likelihood ranks; use independent priorities. Validation depends only on gates. At column j test candidates in order, k₀=⌈128L⌉ paid episodes each, accepting if the opening fraction is ≥1/4. On acceptance spend the remainder there and deploy there at j. After exhausting the list use a listed fallback. Since k₀ℓ=o(m), all tests fit. Charge each rejected candidate k₀ slots including blanks. Keep all accepted-route symbols including the test, and append R draws with replacement from their empirical ternary law when R slots went to rejected routes. Apply the rule in §2 with the first min(H,⌈L⌉) blind task signs. Empirical draws and jitter are computation, not observations.

Pre-generate independent streams. Any erroneous first-block classification costs ≤D exp(−k₀/32)≤D^(−3) by Hoeffding since b≤1/8 eventually. On inclusion compare to an oracle rejecting just the ranks before I. It agrees when the tests are right; **do not condition its word on that event**. Given design, columns, blind gates and priorities, the oracle takes n′=m−R independent true symbols, R=k₀(rank(I)−1), independent of the retained task signs, which still have mean θ and are independent since the order ignores outcomes and action coins. With P̂ the empirical law the divergence from completed to genuine full word equals R E KL(P̂∥P_θ)≤R E χ²(P̂∥P_θ)≤2R/n′ by summing multinomial variances on the support. This direction is finite also at θ=±1. Pinsker costs ≤√(R/n′). Averaged on inclusion the debit is at most

    √(2k₀ℓ/m) Pr(rank(I)>1) = o(1/(mL))

by (8); in particular the first validator is not subtracted from the word. Symmetrization makes all these gate bounds valid for every fixed I.

For each fixed I,j, E H=v_D n/D. In fact conditional on the permuted depths, H is a sum of independent Bernoulli variables of total mean M=nb/D+(a−b)N_I/D. Since E N_I=n/D and N_I²≤n N_I, E M²=O(1+L²/D)=O(1), hence E H²=O(1). Thus truncation loses O(1/L) in mean signs and ignoring all misses loses at most ⌈L⌉ E_ℓ(n) more after truncation. Use (6) on inclusion, charge one on misses, and add classification and completion costs. The resulting failure is ≤.1+.9 E_ℓ(n)−τ v_D n/D+O(1/(mL)). This proves (5), with no independence premise on H and inclusion. Other columns and signs on rejected paid routes are not needed.

## 4. From an expected-size screen to a hard shortlist

Here is a finite optimization that retains lattice effects. For 0≤T≤2L let G(T) minimize

    Σ z_{N,k} Pr_a(Bin(N,a)<k)
    subject to Σ z_{N,k}=1,  z≥0,  Σ z_{N,k} N≤T,
               Σ z_{N,k} Pr_b(Bin(N,b)≥k) ≤ ℓ/D.                       (9)

Use integers 0≤N≤⌈2DL⌉, 0≤k≤N+1; probabilities denote ordinary binomial tails, including accept-all and reject-all. This LP has no terminal inputs. At T=n/D,

    G(T) ≤ E_ℓ(n),    E_ℓ(n)−G(T)=O(1/(mL)) if G(T)≤C₀/m.             (10)

For the first bound condition on the design, pick a uniform index and marginalize its inclusion under Q given its own count. Under that index being true the conditional inclusion function is unchanged because its likelihood depends only on that count. Average null inclusion is ≤ℓ/D. At each depth take a threshold with the same null probability and maximal true inclusion by the increasing likelihood ratio (move null mass upward). A fractional boundary is a mixture of adjacent integer thresholds. This proves the relaxation, with no assumption on symmetry, tie choices or dependence among inclusions.

For the reverse choose a vertex optimizer supported on at most three atoms: normalization and two inequalities give at most three independent active rows apart from nonnegativity (otherwise perturb within their kernel on the support). Give ⌊D z_{N,k}⌋ routes each prescribed depth and flag test; remaining routes get zero depth and reject. This uses ≤n slots, expected flags ≤ℓ under Q, and uniform miss before truncation ≤G(T)+3/D. Work for now with these deterministic depths and no padding. The flags are independent under Q, so the expected excess of their sum over ℓ, positive part, is ≤√ℓ by variance. Arbitrarily removing excess flags is not justified. Keep the ℓ highest likelihoods **among flags** when necessary. Set M₀=F D^(1/16). Lost true mass from discarded flags of likelihood ≤M₀ is at most

    M₀ √ℓ/D = D^(1/16)/(m√ℓ) = o(1/(mL)).

To lose a higher true likelihood there must be at least ℓ other likelihoods above M₀. Under Q the expected number above M₀, flagged or not, is bounded using (7) for the untruncated flags by

    (D/M₀) Pr(Λ_I≤D²) + D/D² ≤ ℓ D^(−1/16+o(1)) + 1/D = o(ℓ).

Indeed split at D² and change measure in the lower range. With I=i the other likelihoods are independent with those same null marginals. For their exceedance count of mean μ′=o(ℓ), the chance of ≥ℓ is ≤(e μ′/ℓ)^ℓ≤exp(−ℓ) eventually, uniformly in i. Thus all losses fit (10), even if a large tied cell straddles the boundary. The actual top ℓ over **all** likelihoods cannot have greater average miss than the auxiliary capped-flag rule. Pad to n if needed and re-rank using the full design; the best rule with added observations can always ignore them. Finally permute. Thus the near-optimal policy in §3 can equally use this rounded LP construction, with G in place of E_ℓ up to the same error. This does not identify the hard and expected constraints at finite D.

## 5. Inversion without a smoothness assumption on the optimal depths

Let J_p(y)=kl(y∥p), so J_b−J_a=λ(y−q). On L/4≤N≤2L set

    y_N=q+g/(λN),    f(N)=N J_a(y_N),    f(T₀)=u−s.                    (11)

Here g=L/4+O(m^(−1/2)), λ=w+O(1/L), q=c/w+O(1/(Lw)), y_N≍1/w. At fixed D,

    f′(N)=ln(2(1−y_N))−q ln((1−y_N)/y_N)=c+O(ln w/w).

Thus T₀ exists uniquely and T₀∼L/(2c). Also T₀ J_b(y_{T₀})=L−ln ℓ−s. In contrast to the single nomination the exponent for bad competitors is reduced by ln ℓ.

Let T_* be the first T in [0,2L] such that .9 G(T)≤τ v_D T. The program has compact feasible sets and convex nonincreasing piecewise-linear value (mix designs); equivalently minimize T with this extra linear constraint. At zero G(0)=1−ℓ/D. We prove

    T₀−(ln w)/c−O(1) ≤ T_* ≤ T₀+O(1),       B_list/D=T_*+o(1).         (12)

For integer N in (11) set A_N=exp(−f(N)−s). Binomial tilting at y=y_N gives, for z=x−Ny, α=ln((1−y)/y), β=λ−α,

    p_a(x)=p_y(x) exp(−f(N)+αz),   p_b(x)=p_y(x) exp(−f(N)−g−βz).

The maximum p_y(x) is O(exp(−s)) and p_y(⌊Ny⌋)≳exp(−s) uniformly. Indeed the mode is ⌊(N+1)y⌋, within one of Ny; there and at the floor Stirling bounds give mass comparable to 1/√(Ny) as N kl(x/N∥y)=O(1/(Ny)) and Ny≍L/w→∞. Sum the two geometric tails, using exp α≍w and β∼w. The test X>Ny has true miss ≲A_N and null pass ≲A_N exp(−g). For N_+=⌈T₀+C₁⌉ with a sufficiently large absolute constant C₁, A_N≤exp(−c C₁/2)/m. Thus it is feasible for (9), since exp(−g)/m=ℓ/D, and .9G(N_+)−τ v_D N_+≤−C₂/m for some C₂>0. This proves existence and the upper location.

For a mixture in (9) with miss O(1/m), under the true count law Pr(Λ≤F)=O(1/m) by the same change of measure as in (7). For any N in (11), the floor cell alone gives conditional probability ≳A_N/w. Put S=T₀−(ln w)/c; then f(S)=u−s−ln w+o(1) by the derivative bound. For L/4≤N≤S this floor bound is ≳exp(c(S−N)/2)/m. For N<L/4 the all-blank probability is ≥exp(−cL/4)≫L/m. Consequently E(S−N)₊=O(1), since on both ranges S−N is bounded by a constant times m times the conditional probability. Applied at T_* (where G=O(1/m)), this proves the lower location. No convexity of the exact binomial miss in N is assumed.

The converse in (5) and (10) forces n/D≥T_* for feasible caps in the window, and larger caps trivially satisfy it. For sufficiency take T=(1−L^(−1/2))T_*+L^(−1/2) N_+, n=⌈DT⌉. Convexity gives .9 G(n/D)−τ v_D n/D≤−C₂/(m√L), beating the O(1/(mL)) error in (5),(10). Use the explicit policy there. The extra mean depth is O((1+ln w)/√L)+1/D=o(1). This proves (12) without assuming a lower slope of a lattice risk function or attainment of a terminal infimum.

## 6. Subtraction

Retain C=J_a(q) from `growing-contact.md:9–20` (1): B_D/D=(u−s)/C+O(ln w). Write H₂ for binary entropy in nats. With r=y_{T₀}, (11)–(12) give

    (B_list−B_D)/D = (u−s)[H₂(r)−H₂(q)]/[C J_a(r)] + O(ln w).

Indeed J_a(y)=c−H₂(y). From (11), T₀=(L/(2c))(1+O(ln w/w)), hence r=γ c/w+O(ln w/w²) with γ=3/2. Using H₂(y)=y(ln(1/y)+1)+O(y²), H₂′(y)=ln((1−y)/y) and u=L/2+O(1/m),

    H₂(r)−H₂(q) = (c/w)[(γ−1)U−γ ln γ] + O((ln w)²/w²).

Since C J_a(r)=c²+O(ln w/w), this proves (1). The locked analogue uses γ=2, exactly `locked-contact.md:114–123` and (A). Subtract half of (2) from (1): ln 2−(3/2)ln(3/2)=(1/2)ln(32/27)>0. This proves (3) and the ratio because (2) diverges in units P. Substituting the limit c for C before subtraction would lose an entire premium-scale term.

## 7. Independent bracket at the scale of the locked premium

Here is a check avoiding the LP, its truncation, the extra-sign upper expansion, and both prior cap expansions. It uses the zero-extra scalar rule, the test envelope and a separate source of terminal slack. Write A_L=L ln w/w. Associate β=1/2,3/4,1 to unrestricted, shortlist and lock respectively, and let r=m+1,ℓ,1 respectively, so ln(D/r)=βL+o(1). We show directly that the respective cap divided by D lies between

    N(2β−η) and N(2β+η)+1,     N(z)=(L+z A_L)/(2c),                    (13)

for any fixed 0<η<1/4 eventually.

For necessity, on the strict prior above any successful deployment has mass >1/2 on I: otherwise value ≤(a+b) max μ_J/2 gives loss ≥(a−b)/4>ε. For unrestricted play simulate a paid continuation treating every route as bad, using the augmented word thinned at b/a everywhere. Its requested routes and largest-mass final route form a set of size ≤m+1. Under the same simulator coins real play agrees through the choice of the first request of I, or to the end if none. Success requires I in this set. For restricted play take just the preselected set. In either case given G and augmented data the set is formed without I. Conditional on also I, success is ≤V times the inclusion indicator, hence ≤V minus half the miss indicator. Its average miss is ≥E_r(n) by the conditional posterior in §1. Taking t↓d shows E_r(n)=O(1/m) for any feasible n≤2DL. This weaker argument works even for the paid-dependent simulated set.

If n/D≤N(2β−η), every tape has a fraction ≳η ln w/w of routes of depth at most h₀=⌊N(2β−η/2)⌋, by counting total depth. Conditional on uniform I there, announce this fact, supply independent additional probes up to h₀ on each such route, and retain all original data. The outside gates are uninformative and the problem only became easier. With equal depths the best list ranks counts. Put x=⌊(β−η/8)L/w⌋. For a bad route the mass at x+1 is exp(−(β−η/8)L+o(L)), so the expected number strictly above x among the other light routes exceeds r by a diverging factor and tends to infinity. Independence and the variance bound imply at least r such routes with probability 1−o(1). At the same time the true mass at x is

    exp(−c h₀+(β−η/8)A_L+O(L/w)) = exp(−u+(η/8)A_L+O(L/w)).

Both estimates use ln binom(h₀,x)=x ln(h₀/x)+O(x), and h₀ b=O(1). Even after multiplication by the light fraction this forces miss ≫1/m. This argument uses strict competitors, not a concavity assertion for a growing rank cutoff.

For sufficiency take equal depth h₁=⌈N(2β+η)⌉. Use the order of blind counts, truncating at ℓ or 1 when restricted. In unrestricted play continue testing only while previous rejections have used ≤m/2 slots. Use §3's validator and empirical completion, with any legal fallback, and the zero-extra rule. Let Z count bad routes preceding I. A list miss conditional on true count x costs ≤D U_b(x)/r in the restricted cases, with U_b(x)=Pr_b(Bin(h₁,b)≥x) including all ties. The mean completion/truncation debit conditional on x costs ≤√(2k₀ D U_b(x)/m) by Jensen, since E[Z|x]≤D U_b(x) and R>m/2 may be charged one. For unrestricted play only this latter bound is needed. Classification costs ≤D^(−3) separately.

Set x₊=⌈(β+η/8)L/w⌉. The true mass at x₊ is exp(−u−(3η/8)A_L+O(L/w))=o(1/m), and the entire left tail is of this order by consecutive binomial ratios. At x₊, U_b≤exp(−(β+η/8)L+o(L)), so both applicable conditional bounds are o(1), since β≥1/2. To the right, a step increases the true mass by a factor at most O(w), and multiplies the bad upper tail by at most O(w/L) by summing the termwise ratios. Both products with true mass are summable by geometric comparison, including for the square root since w√(w/L)→0. Thus the unconditional debit is o(1/m), not just o(1).

To pay it use `growing-contact.md:75–81`: independently select a uniform subset of ⌊D h₁/M⌋ columns, M=⌈5L/ε²⌉, assigning each M distinct existing slots in disjoint blocks without changing routes. Fill leftover slots and ignore their outcomes. For each fixed j its inclusion probability is ≍1/m. If selected, use the pure sign of its blind sum instead of the paid estimate. Conditional only on assignment, the sum has mean θV′ and variance ≤V′, with V′ the sum of opening probabilities ≥M/L≥5/ε². Either choice is safe for |θ|≤2ε; otherwise Chebyshev costs ≤1/20 on ideal true-route deployment. For nonselection use the ideal full-word rule. Average first, then add the preceding unconditional debits by oracle comparison. The margin ≍1/m covers them without conditioning the blind sum on rank or acceptance. This proves (13).

Thus in units D A_L/(2c), after subtracting DL/(2c), the three coefficients are 1, 3/2 and 2. For fixed η the liminf and limsup of the difference ratio are bounded below by (1/2−2η)/(1+2η) and above by (1/2+2η)/(1−2η). Sending η to zero checks the result independently at the required scale.

## Scope and comparisons

The top-list identity is inherited from Bayesian list testing. Single-arm screening LPs and two-stage refinement also have precedents: Cao et al., arXiv:2312.13875v1, §§2.1, 2.3–2.4, (17)–(19), Algorithms 1–2 and §3.2 use independent prior draws, within-screen feedback and a random survivor count with prescribed mean. Here the null is used to relax a hard list for one fixed exceptional route, and the likelihood-weighted overflow bound recovers the hard constraint at the scale of terminal slack. Ridel–Cohen, PMLR 306, Theorem 5.1 and §B.2, use online exploration before offline planning. Jamieson–Haas–Recht, NIPS 2016, Definition 2 and Theorem 2, use a reservoir and a null stopping condition. None of these comparisons is a priority determination. The result does not assert a finite optimum from the LP, efficient computation, a fixed-depth optimizer, general MDP prices, or a guarantee for a task chosen after observations.
