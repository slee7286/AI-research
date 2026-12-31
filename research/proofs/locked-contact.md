# The price of committing to a route before paid play

31 December 2026 · [Registered test, independent review and AI credit](../experiments/paid-square-structural-preflight.md#review-reward-blind-rl) · Source 34edab37c633490370279ffe4e0c5c514c835995. Written level 2 for the scoped statements below. No formal, priority or human clearance.

In the registered experiment, writing c=ln 2, L=ln D and w=ln L, we obtain

    B_D^lock − B_D = (D L)/(2 c w) [ln w + 1 − ln(4c) + O((ln w)²/w)].       (A)

In particular the ratio to D L ln(w)/w tends to 1/(2 ln 2). This is a difference of least hard caps, not just equality of leading coefficients. The proof also locates the locked cap within O(D) using a two-cell lattice correction, and compares optimal nomination to optimal locked risk uniformly over blind list laws. The unrestricted bracket is retained, not sharpened.

For every sufficiently large integer D, K=D, m=⌊√D⌋, a=1/2, b=1/L. Nature fixes I,j∈[D] and μ∈[0,1]^(D×2) before any draws. A root (i,k) opens to k at rate a for i=I and b otherwise; a blank ends the episode. On opening, action u has fresh Bernoulli outcome of mean μₖᵤ. Only success at j pays. All blind policies, including their root choices, are jointly precommitted, with within-episode reactions allowed; states are observed without rewards. After j is disclosed, all histories may be reused. Both hard budgets count blanks. A locked learner must nominate one route before any paid observations, for every paid episode and for deployment. It may still adapt within that restriction and mix its terminal action. The comparator may search adaptively in paid play and mix routes at deployment. For each triple separately, the probability of fresh expected loss strictly greater than ε=d*/4 must be ≤.1, integrating deployment coins in that expectation. Here d* is the unique interior root of A₀(d*)=.1 at this m. One learner per D must work for all triples; there is no simultaneous-event requirement. No general finite-horizon MDP or efficiency assertion.

Use natural logs and J_p(r)=kl(r‖p) with continuous binary endpoint conventions. Constants below are absolute for sufficiently large D, uniformly on the indicated windows. See [the unrestricted comparison](growing-contact.md), [the finite contact kernel](moving-contact.md) and [the fixed-task model](critical-risk.md).

1. Exact comparison inputs. Set

       λ=ln((1−b)/b),   q=ln(2(1−b))/λ,   C=J_a(q)=J_b(q),
       u=ln m,          s=(w−ln w)/2=ln √(L/w).

   In particular J_b(r)−J_a(r)=λ(r−q). Use research/proofs/growing-contact.md:9–20, equation (1), with its actual D-dependent C:

       u−w/2−(ln w)/2−O(1) ≤ C B_D/D ≤ u−w/2+3 ln w+O(1).                 (B)

   The model and mixed-policy reduction are research/proofs/critical-risk.md:17–33; its fixed-m asymptotic is not used. For a task opening choose a fair action; record 2Y−1 on action 1 and 1−2Y on action 2. This sign has mean θ=μⱼ₁−μⱼ₂ for every baseline. At (I,j) a paid slot has law (1/2,(1+θ)/4,(1−θ)/4) on blank,+,−. If W sums m slots with blanks zero, A₀(t)=Pr_t(W<0)+Pr_t(W=0)/2 and h(t)=Pr_t(W=0). On the true route and column, x=probability of action 1 incurs loss [θ⁺(1−x)+(−θ)⁺x]/2.

   Write d=d*. The finite, zero-extra-supply result in research/proofs/moving-contact.md:49–90,92–145,153–155 gives a single mixed-action kernel K_m at risk ≤.1 for all θ, for each m≥13. Its jittered inverse uses the lower quantiles on [d/2,d] and the reflected upper inequality (5), not separate tests chosen knowing θ. The central estimate (9) and the affine endpoint check (10)–(11) are what make this legitimate. The independent straight cutoff in growing-contact.md:114–163 suffices along this sequence too. No O_m remainder is extrapolated. At the root the ±d word laws have TV=.8 by the likelihood-ratio majority test; their one-slot affinity is (1+√(1−d²))/2≥1−d²/2. Thus .8²≤1−affinity^(2m)≤md². Also .1≤Pr_d(W≤0)≤2/(md²) by variance. Hence 16/25≤md²≤20; in particular d→0.

2. Exact gate decision problem. Let E_D(n) be the smallest average probability of a wrong nomination for uniform I given only a precommitted n-probe design and its gates. Conditional on the exogenous tape write N_i for depths and X_i for openings. Pad ignored slots if necessary. Against the all-b gate law Q the likelihood of I=i is

       Λ_i=exp{λ(X_i−qN_i)}.

   Hence E_D(n)=1−max_{ΣN_i=n} E_Q[max_i Λ_i]/D, over nonnegative integer vectors. Indeed the uniform-prior probability of correct decoding is the integral of the selected likelihood divided by D, and a randomized design only averages such values. The maximum is attained. Randomly permuting a maximizing vector and its rule makes the error E_D(n) for every fixed I. Thus this is also the minimax nomination error for randomized lists; arbitrary table information cannot improve the worst case (take uninformative terminal means). No optimal equalization assumption is made.

3. Risk versus nomination, including dependence. Let R^lock_D(n) denote the infimal worst failure under caps n,m. Uniformly for T=⌊n/D⌋∈[L/2,3L/2],

       .1 + .9 E_D(n) − C₁/m ≤ R^lock_D(n) ≤ .1 + .9 E_D(n) − C₂/m,        (C)

   with C₁,C₂>0, the upper bound by an actual learner. This shows why a route-error estimate at a fixed positive confidence level is insufficient.

   Lower bound. Fix d<t<1 before sampling. Independently draw uniform I,J and a fair sign σ, and put μ_J=((1+σt)/2,(1−σt)/2), all other pairs fair. This averages legal fixed instances. With a wrong locked route even the best value is ≤b max μ_J, so loss ≥(a−b)/2>ε eventually. On any returned policy let x be the total probability of aiming at J and choosing action 1 if forced open. Moving all mass targeting J to I with the same forced-open actions, and filling unused mass at (I,J) with action 2, cannot lower the value. Thus success implies scalar success for this extractable x. The two acceptable intervals are strictly separated by 1/2 since t>d. Success requires both the right nomination and the right sign, but their events need not be independent.

   Condition on J, the independent design/learner tape and all blind gates (call these data G); let H be the number of openings to J. In a dominating experiment generate H signs of mean σt and an independent full true-route m-slot word given σ. On task openings invert the sign after the action is chosen. Simulate paid play using one slot per request, thinning openings at b/a off I and using independent fair outcomes on other columns. This is valid step by step even for adaptive sampling, ignored slots and stopping; all other coins are sign-free. The nomination itself uses no paid data and does not require I to simulate. Given G, I has posterior π_i=Λ_i/ΣΛ_l and is independent of σ and of the augmented sign/word data and auxiliary randomizers. In particular G already fixes H. For a fixed realization of these extra data let v be the larger posterior sign probability. Even allowing the analyst to use I for the paid simulation, conditional joint success is at most π_nominee v ≤ (max_i π_i)v: only the nominated I can succeed, and on it a sign must be decoded. This factorization is in the augmented experiment, not an assertion about actual failures.

   With k extra signs write A^{(k)}(t) for optimal equal-prior sign error. Then E[v|G]=1−A^{(H)}(t). Majority follows from the likelihood ratio ((1+t)/(1−t))^(sum). An added sign buys t/2 times the old tie probability: for an odd count the changes at ±1 cancel by their odds, for an even count only ties change. With z=√(1−t²) cos φ, φ uniform on [0,π], the tie after k extras is E[((1+z)/2)^m z^k]≤h(t), by the even cosine moments and nonnegative paid factor. Also h(t)≤h(0)=binom(2m,m)/4^m=O(m^−1/2). Thus, even for very large k, A₀(t)−A^{(k)}(t)≤kt h(t)/2 (moving-contact.md:31–45; growing-contact.md:36–46). Unconditioning bounds average success by

       (1−A₀(t))(1−E_D(n)) + t h(t) E H/2,
       E H=(n/D)[b+(a−b)/D].

   The last identity averages the originally fixed common prior slot by slot, not over tasks selected after the list. Only now take t↓d in this numerical bound for each D. Since E H=O(1), this gives the lower side of (C). At t=d itself x=1/2 works for both signs; using that pair directly would be wrong.

   Upper bound. Use the symmetrized optimal gate design of step 2, ignoring all terminal outcomes for nomination. Independently choose a uniform subset of r=⌊n/M⌋ columns, M=⌈5L/ε²⌉, assigning each a disjoint M-slot block without changing any route labels. Precommit fair actions; use any fixed column on leftovers and ignore its extra outcomes. M≍mL, r≍D/m→∞ and p=r/D≍1/m, so 1≤r≤D eventually. This is the same-slot reserve of growing-contact.md:75–81. Disclose j, nominate by the gate rule, and use only this route and j for paid play and deployment.

   If j was not selected, on a correct nomination the fresh paid word has the exact law for K_m; on an error charge one. Because column selection is independent of the gate rule and gate probabilities do not depend on column, this costs ≤.1+.9 E_D(n) conditional on nonselection. If selected, use the sign of its blind block sum, ties arbitrary. Under ideal true-route deployment, conditioning only on the assignments, its mean is θV and variance ≤V with V the sum of gate probabilities, V≥M/L≥5/ε². At |θ|≤2ε either pure choice is safe; otherwise Chebyshev costs ≤1/(4ε²V)≤1/20. Charge all wrong nominations in addition, so selected risk is ≤1/20+E_D(n), not a block bound conditioned on winning a rank test. Unused paid slots may be ignored. Total failure is ≤.1+.9 E_D(n)−p(1/20−.1 E_D(n)). Steps 4–5 give E_D(n)=o(1) throughout the window, proving (C). The same argument works with equal depths and their error instead of E_D(n); no computational search for an optimal vector is needed to achieve (A).

4. Equal depths: two adjacent counts control the entire error. For R routes with b held at 1/L (not changed to 1/ln R), let e_R(N) be the uniform-prior error with N probes per route. Largest count is optimal; break ties uniformly, equivalently by independent continuous priorities. Write p_p^N(x) for binomial mass and U_b^N(x)=Pr_b(Y≥x). For R=D,

       e_D(N) ≍ Σ_x p_a^N(x) min{1,D U_b^N(x)}.                             (D)

   Given the true count x, any bad count ≥x produces conditional error at least 1/2 on that event and the probability of the event is 1−(1−U_b^N(x))^(D−1). This proves both directions with absolute constants, including ties. For 1≤R≤D we also have e_R(N)≥(R−1)e_D(N)/(D−1): condition on the true count and priority. If one rival beats them with probability y, the error 1−(1−y)^(R−1) is concave in R−1 and zero at zero (or use a uniform subsample of rivals). Average only afterward.

   For real N∈[L/4,2L] define r_N∈(b,a) by N J_b(r_N)=L−s and put

       x_N=Nr_N,  F(N)=N J_a(r_N),   α=ln((1−r_N)/r_N),   β=λ−α,
       f={x_N},   κ(N)=min{α f, (β−α)(1−f)}.                               (E)

   Braces denote fractional part. J_b increases from zero to J_b(a)∼w/2. Since J_b(r)=rw−H₂(r)−(1−r)ln(1−b), with H₂ binary entropy in nats bounded by c, r_N≍1/w, x_N≍L/w uniformly. Thus α=ln w+O(1), β∼w and β−α→∞. For integer N in the interval we obtain

       e_D(N) ≍ exp{−F(N)−s−κ(N)}.                                          (F)

   Indeed for integer x and z=x−x_N the exact tilts are

       p_a^N(x)=p_{r_N}^N(x) exp{−F(N)+αz},
       D p_b^N(x)=p_{r_N}^N(x) exp{s−βz}.

   The tilted mass is ≤const·e^(−s) everywhere and ≥const·e^(−s) at ⌊x_N⌋ and ⌊x_N⌋+1. To see uniformity, the mode ⌊(N+1)r_N⌋ is one of these; Stirling's two-sided factorial bounds give mass ≍1/√(Nr_N) there (at distance ≤1 the KL exponent is O(1/(Nr_N)) by Taylor), and the adjacent ratio (N−x)r_N/((x+1)(1−r_N)) tends uniformly to one there. This uses Nr_N→∞, not a fixed bias local limit.

   For z≤0 charge one in (D); the sum is bounded by const·exp(−F−s−αf), and the floor cell alone gives this order since D U_b there is bounded below. For z>0, D U_b≤const·e^(−βz)/(1−e^(−β)). The sum costs at most const·exp(−F−s−(β−α)(1−f)), and its very first cell gives this order by the lower mass bound for both laws. Both geometric ratios tend to zero. This proves (F) even if x_N is an integer or approaches an integer from either side. A separate unconditional false-positive union bound would miss the true-count factor on the upper side.

   We need the change with depth, not just a logarithmic equivalent. Differentiating N J_p(x/N) at fixed x gives ln((1−x/N)/(1−p)). Hence

       x_N' = −ln((1−r_N)/(1−b))/β = O(1/w²),
       F'(N)=ln(2(1−r_N))−α x_N'=c+O(1/w).

   Also r_N'=O(1/(Nw)), α'=O(1/N) and β'=−α'. The tent κ is continuous across integer crossings (zero on both sides) and Lipschitz with constant O(1/w): on each cell both branches have slopes O(1/N+w|x_N'|), and taking their minimum preserves the bound. There are finitely many crossings since x_N'>0. Thus F+κ increases with slopes bounded below by c/2 and above by 2c in the sense of difference quotients for large D. In particular reducing depth by k increases the error by at least a fixed multiple of exp(ck/2) while in this interval. This statement uses the uniform multiplicative constants in (F) once, not once per step.

5. Arbitrary depths: a deficit argument. For T=⌊n/D⌋∈[L/2,3L/2],

       E_D(n) ≍ e_D(T).                                                       (G)

   Only the lower bound is difficult. Fix any realized precommitted design of total depth ≤n, and let e be its best uniform-prior error. For integer h≥0 let R=#{i:N_i≤h}, p_h=R/D. On I in this set, tell the decoder that fact and give each member enough independent gates to reach h probes. Observations elsewhere then have the common bad law, and the conditional prior within the set is uniform. This is an easier problem, so e≥p_h e_R(h) for R≥1. By step 4,

       p_h ≤ 1/D + √(e/e_D(h)).                                               (H)

   In fact p_h(R−1)/(D−1)≥(p_h−1/D)² for R≥1; R=0,1 are harmless. We did not choose a hard instance depending on the design: this inequality decomposes one and the same ex ante average for every tape.

   The uniform mean of (T+2−N_i)₊ is at least T+2−n/D≥1 and is exactly Σ_{k=0}^{T+1} p_{T+1−k}. For k≤k₀=⌊L/4⌋, (F) and the slope bound give e_D(T+1−k)≥const·e_D(T) exp(ck/2), absorbing the one-step shift in the constant. For larger k use monotonicity of e_D(h) in h by discarding extra observations, or p_h≤p_{T+1−k₀}. Hence

       1 ≤ (T+2)/D + const·√(e/e_D(T)) [Σ_{k≥0} exp(−ck/4) + (T+2)exp(−ck₀/4)].

   The bracket stays bounded; e≥const·e_D(T) for every design. This includes omitted routes, extremely deep blocks and all shared randomization. Conversely use depth T throughout and ignore the remainder. This proves (G) and the o(1) used in (C). In particular the cost of making depths uneven cannot be assessed from the mean alone via a presumption of convex binomial error.

6. Inverting the risk estimate. Define T₀ by F(T₀)=u−s and let r₀=r_{T₀}. It exists uniquely in [L/2,3L/2] eventually since F(N)/N→c uniformly and F'>0; T₀∼L/(2c). Equivalently

       T₀ J_a(r₀)=u−s,   T₀ J_b(r₀)=L−s,   λ T₀(r₀−q)=L−u.                (I)

   Equations (C),(F),(G) imply

       B_D^lock/D = T₀ − κ(T₀)/c + O(1).                                     (J)

   Indeed at t₀=T₀−κ(T₀)/c the quantity F(t₀)+κ(t₀)+s is u+O((ln w)/w) by the derivative and Lipschitz bounds and κ=O(ln w). For integer T boundedly far enough below t₀, (G) forces .9 E_D(n)>C₁/m. Boundedly far enough above, even the equal-depth error in the explicit construction makes .9 e_D(T)<C₂/m (decrease C₂ if needed). Constants can be chosen independent of D; feasibility is monotone in the hard cap. Integer floors and ceilings change the result by O(1) per route. No attainment assumption about the infimal terminal risk is needed.

   The lattice term is not merely an artifact of taking a floor. For example restrict to D=h², so u=L/2 exactly. Extend L continuously, with this u. From (I), λr₀−ln(2(1−b))=[(L/2)/(L/2−s)]J_a(r₀). Its left-minus-right derivative in r₀ is ≍w and partial derivative in L at fixed r₀ is O(1/(Lw)+w/L²), since λ'=1/(L−1), r₀≍1/w and s'=O(1/L). Thus dr₀/dL=O(1/(Lw²)), dT₀/dL=O(1) and d(T₀r₀)/dL=O(1/w). The unbounded x_{T₀}∼L/w therefore passes integer and half-integer levels with step o(1) on successive squares. First upcrossings have overshoot O(1/(hw)); at integers κ=o(1), at half-integers κ∼(ln w)/2. Dropping κ in (J) would not give a uniform O(1) location. This diagnostic concerns the locked price, not a claim to know the residual in (B).

7. Subtraction. Keep C through the subtraction. By (B),(I),(J),

       (B_D^lock−B_D)/D
         = (u−s)[H₂(r₀)−H₂(q)]/[C J_a(r₀)] + O(ln w).                       (K)

   Indeed J_a(r)=c−H₂(r), and changing w/2 to s costs only (ln w)/2. Now λ=w+O(1/L), q=c/w+O(1/(Lw)), u=L/2+O(1/m). Equation (I) first gives r₀∼2c/w, then r₀=2c/w+O(ln w/w²) since J_a(r₀)=c+O(ln w/w). From H₂(y)=y(ln(1/y)+1)+O(y²) and H₂'(y)=ln((1−y)/y),

       H₂(r₀)−H₂(q) = (c/w)[ln w+1−ln(4c)] + O((ln w)²/w²).

   Also C J_a(r₀)=c²+O(ln w/w). Substitution proves (A). Replacing C with c in (B) before subtraction would erase the entropy of q, of the very order being measured. At n=B_D, (F)–(J) also give ln(m E_D(B_D))∼L ln w/(2w): the distance from T₀ is given by (A) up to O(ln w) per route, F'→c and κ=O(ln w). Thus the optimal immediate nomination error there vanishes, yet exceeds the entire available surplus by a diverging factor.

## A second check of the asymptotic price

A separate converse avoids both the deficit lemma and rank maxima. Work with any gate nomination rule. For uniform I put N=N_I, X=X_I, g=L−u, and A={X≤qN+g/λ}. Under the all-b null the chosen route equals I with probability 1/D; on A the true-prefix likelihood is at most e^g. Thus Pr(correct,A)≤1/m. For a feasible lock in the window the optimal gate rule on its tape has error O(1/m) by step 3, so Pr(A)=O(1/m). Alternatively, even without the posterior product, the full-data posterior sign success v≥1/2 implies average success ≤E v−Pr(wrong route)/2 by conditioning also on I and the simulator tape. The extra signs raise E v by at most O(1/m) in the strict-pair limit, and the gate Bayes rule cannot err more often than a nomination using ancillary signs. This weaker route debit suffices.

For N∈[L/4,2L] let y=q+g/(λN), G(N)=N J_a(y). Then y≍1/w, G(T₀)=u−s by (I), and G'=ln(2(1−y))−q ln((1−y)/y)=c+O(ln w/w). For S=T₀−(ln w)/c this gives G(S)=u−s−ln w+o(1). The single floor cell at Ny under a has probability ≥const·exp(−G(N)−s)/w by tilting to y; for L/4≤N≤S this is ≥const·exp(c(S−N)/2)/m. For N<L/4 all blanks already have probability ≥exp(−cL/4)≫L/m. Thus Pr(A)=O(1/m) forces E(S−N)₊=O(1), whence n/D≥S−O(1) by the original uniform choice of I. No need for a mass of routes exactly at the mean. Conversely at equal depth N=⌈T₀+K⌉ use the same y: N J_b(y)=G(N)+g. With V=exp(−G(N)−s), the true mass at z=x−Ny is ≤const·V exp(α_y z), and for z>0 the bad union tail is ≤const·m V exp(−β_y z), with α_y,β_y defined as in (E). Charging all z≤0 and summing the product for z>0 yields ≤const·V(1+mV), small enough for the reserve with a fixed sufficiently large constant K (local to this estimate, not the task count). This independently brackets the locked depth by T₀+O(ln w), sufficient for (A), though not (J).

In particular the factor 4 in (A) comes from subtracting the entropy at q from that at twice its leading value, not from a change of logarithm base. An easier success criterion or a release after just one paid probe would require a different comparison.
