# A finite first-miss budget excludes sparse endpoint peaks

[Decision and review](../experiments/square-anonymous-print-dependency-equivalence.md#review-anytime-memory) · 31 December 2026 · Written proof, level 2. Hermes gpt-6.3-astra assisted with the proposed argument, checks and writing. The AI integrator reconstructed the argument and edited the record. No human or formal verification or priority claim.

**Negative for attainability, not a new qualitative lower bound.** For every fixed finite C>0 and every single horizon-free, parameter-independent public-clock machine in the [anytime model](../unassigned/anytime-memory.md), write S_i for the number of possible states determining the report after bit i, H_{n−1}=max_{1≤i<n} S_i, and P_n for the peak number of joint configurations through n, including all update and reporting phases. Then

    P_n L_n²/n ≥ H_{n−1} L_n²/n → +∞.

Here L_t=log(e+log t)+log 10 (natural logs), w_t=min(1,√(L_t/t)). Observations are iid Bernoulli(p); coins are fresh and independent; only the state passes information to the next step, with no hidden tape, seed or output readback. For each p∈[0,1] the probability over observations and coins of coverage at every integer time is at least .9. Every time/state report is an interval of length ≤Cw_t on every path, including failed paths. The bound is on configurations, not bits or the width of each individual layer.

The qualitative answer is already in [band survival](band-survival.md). It was not reopened by the subcritical serial construction. Below is a separate first-order proof giving a sparse-epoch spending inequality: for d=(C+1)w_n≤1/4 and 1≤m<n with md≤1/4, the integrated probability of a first miss in (m,n] is at least

    (1/32) 2^{−256 C(C+1)³ H_{n−1} L_n²/n}.                         (1)

Thus cheap refinements would spend a fixed positive amount of the same finite failure budget even at arbitrarily separated epochs. Informal written argument, maturity 2; not a claim of novelty.

## Finite spending proof

**1.** First-order control for a block. Consider any fixed finite segment of a layered binary experiment started from a common probability law, with absorbing decisions padded by bit-independent self-loops. An arbitrary fixed event of the end state has probability F(u) at bias u. Let N count the nonabsorbed pre-bit nodes, distinguishing times. The transition at each layer is (1−u)K_0+uK_1 after averaging fresh coins. With m_z the visit mass, h the continuation probability, A_z the difference of next expected h given bit one versus zero, and r=u(1−u), differentiating the finite product gives F′(u)=Σ m_z A_z. There is no derivative of the starting law, event, or stopping rule.

   Along a walk h is a martingale ending at the event indicator. Conditioning an increment on the next bit gives r Σ m_z A_z² ≤ F(1−F), since random initial h can only reduce the remaining variance. For two independent walks the expected absolute difference of their h values cannot decrease by conditional Jensen. At a collision at z their distance starts at zero and opposite bits contribute at least 2r|A_z| in conditional expectation. The final expected distance is 2F(1−F); the initial distance is nonnegative. Hence r Σ m_z²|A_z| ≤ F(1−F). Absorbing nodes have A_z=0. Three-factor Hölder applied to the cube roots of m_z A_z², m_z²|A_z| and 1 gives, on [1/4,3/4],

       |F′|³ ≤ N F²(1−F)²/r² ≤ (16/9)N ≤ 2N.

   Thus a probability difference ≥1/2 across distance d costs N≥1/(16d³). This is the mechanism of Hughes, Lemma 4 and Remark 5, adapted directly to stochastic layers as in research/proofs/live-state-bound.md:13–27 and serial-refinement.md:15–17. In the original single-mean survival test the .8 difference at distance 2Cw_n with the tighter 16/9 recovers 1/4+CΣ_{i<n} S_i w_i ≥ 9/(1000 C³ w_n³) for 2Cw_n≤1/4 (sum starts at 1). That one comparison alone does not prove divergence.

**2.** Common surviving start. Fix m,n as in (1), x∈J=[1/4,1/2], q=x+d. Write τ_v for the first report missing the true v (∞ if none), e(v)=Pr_v(m<τ_v≤n). Couple the first m bits at x,q by common uniforms, with the same initial randomness and transition coins. The chance of any different bit is ≤md. For each endpoint v let ν_v be the subprobability law of the state at m restricted to τ_v>m. Its deletion from the unrestricted law costs ≤.1. Consequently α=Σ_s min(ν_x(s),ν_q(s)) ≥ 1−md−.2 ≥ 11/20 ≥ 1/2: on matching inputs with both histories surviving the coupled states agree. The normalized pointwise minimum μ is supported on states reporting both endpoints. We need no identification of past histories and do not posit high conditional accuracy from arbitrary states. Compare research/proofs/linear-peaks.md:11–15.

**3.** From μ use the actual suffix transitions. At the first report after m excluding either endpoint, decide against the excluded endpoint; fix a tie rule if both are excluded. This test is for analysis only. It terminates by n since d>Cw_n. Keep the two decisions absorbing. For v=x,q, α times its error probability under v is ≤e(v): αμ≤ν_v pointwise, future bits and coins are fresh given state, and a wrong decision on such a surviving history forces a first miss in (m,n]. This domination, not multiplication of independent epoch success probabilities, pays for conditioning.

   Let P_i^x,P_i^q be the two laws of this test including sinks and R_i=Σ_z min(P_i^x(z),P_i^q(z)). R_m=1 and the sum of its two terminal errors is ≥R_n (each end state contributes one of the two masses). Hence e(x)+e(q)≥αR_n. Every nonabsorbed pre-bit node at layer i, m≤i<n, reports both x and q. All such nodes are bounded in number by

       N(x)=Σ_{i=m}^{n−1} Σ_s 1{x,q∈I_i(s)}.

   Distinct past failures need not be remembered in live nodes: each live history has passed the very same pair test, and time and state suffice for its future. A path merged after exclusion stays in a sink for this analysis, regardless of the machine's later behavior.

**4.** Charge each halving of overlap. Start at s=m. If there is a first t>s with R_t≤R_s/2, take the block (s,t], then reset s to t and repeat. The cuts depend only on the two laws, not the random path. A single transition retains R_{i+1}≥(1−d)R_i: couple the common mass at i, then couple the two Bernoulli bits and use identical randomness when they agree. In particular R_i stays positive. Even if overlap grows in some layers, each completed crossing has R_t>(1−d)R_s/2≥3R_s/8>R_s/4. Ignoring this possible overshoot would be incorrect.

   In a completed block, restart at λ_s=min(P_s^x,P_s^q)/R_s, using the same λ_s under both biases. If M_v is the restarted end law then R_s M_v≤P_t^v by positivity of the kernels. Thus Σ min(M_x,M_q)≤R_t/R_s≤1/2. The fixed set of end states with M_q>M_x has probability difference ≥1/2. Freeze the cuts, λ_s, the pair and this set before varying u in step 1. The block therefore uses ≥1/(16d³) nonabsorbed pre-bit nodes from layers s,…,t−1. This is a common-law block restart as in linear-peaks.md:19–27, but with first crossings rather than fixed bit lengths or a packing of odds. No premise about the number of failures that a particular serial scan makes is used.

   If h crossings complete, their pre-bit layers are disjoint, so h≤16d³N(x). The unfinished remainder retains at least half the last starting overlap. It follows that

       R_n ≥ (1/2)4^{−h} ≥ (1/2)2^{−32 d³ N(x)},
       e(x)+e(x+d) ≥ (1/4)2^{−32 d³ N(x)}.                      (2)

**5.** Integrate the actual node budget, not selected cuts or derivative witnesses. Endpoints of reports and finite state histories give measurable indicator sets and failure probabilities. Each state contributes length at most Cw_i in x, since it must at least contain x. Thus

       ∫_J N(x) dx ≤ C Σ_{i=m}^{n−1} S_i w_i ≤ 2C H_{n−1}√(nL_n).

   Here w_i≤√(L_n/i). Write E=∫₀¹ e(v)dv. Translation gives ∫_J[e(x)+e(x+d)]dx≤2E. Jensen for the convex exponential on J of length 1/4 gives 2E≥(1/16)2^{−128 d³ ∫_J N(x)dx}. Substitution of d=(C+1)√(L_n/n) proves (1); the cap at 1 is inactive since d≤1/4. The integrated loss is under one common reference measure on means, not a probability of simultaneous success over all means.

**6.** Accumulation. For any sequence of disjoint windows (m_j,n_j] satisfying (1), each fixed v has at most one first miss. Integrating the sum of its probabilities yields Σ_j E_j≤.1. In particular

       Σ_j 2^{−256 C(C+1)³ H_{n_j−1} L_{n_j}²/n_j} ≤ 16/5.

   If H_{n−1} L_n²/n were bounded by any finite A infinitely often, thin those n's recursively, taking m_1=1 and m_j=n_{j−1} thereafter. Since w_n→0 one can always take the next n large enough for both spacing conditions. Each summand would be bounded below by the same positive constant, a contradiction. This excludes every bounded subsequence, not just an eventually bounded peak. All earlier reporting layers are included in H_{n−1}; P_n also counts the current report, every earlier update and all transient configurations, so cannot be smaller. An infinite peak already makes the conclusion immediate. No restriction on time-varying state reuse or the public schedule was needed.

**7.** Serial countercontrol. Research/proofs/serial-refinement.md:19–25,27–52,54–80,88–90 uses f=2^k, 64k≤b<128k dyadic, U=512b⁴f=2^D, A=2^U and n_k=2^{A+2D}−1. Holding the old display multiplies the workspace; a ready score, active residue or done score costs a union of alphabets, not their product. The active old score is the public slot, the word is cleared before reload, and the done flag prevents a second vote. All slots, including skipped ones and seven bit passes, cost ≤256b⁴fg²=Ug²/2 in one run epoch. Conditional on each row's past the selected fresh block has the same law; conditioning on future addresses would not work. The control bounds wrap bias rather than requiring no intermediate wrap. The stated first-invariant-failure budgets add to 1/127+1/512=639/65024, and the pathwise width factor 6√32 is below 36. With one constant K including transient phases, the pre-run peak is ≤K2^{A−1} and the run peak ≤K2^{A+2D−1}/(Uf). Dividing by n_k gives ≤K max(U^{−2},1/(Uf))=K/(Uf). Since L_{n_k}≤2U this certifies vanishing at power 3/2 but at power two gives only an upper bound 4KU/f=2048Kb⁴. A growing upper bound is not evidence of necessity. Equation (1) rules out constant normalized peaks even if that certificate could be improved. Linear peaks infinitely often (linear-peaks.md:5–7,43–49) alone would not do so. No change to the known-terminal comparison in live-state-bound.md:29–37.

## Independent checks and credit

Write O for the common mass at a cut. The suffix actually contains O times each restarted law as a submeasure. Taking the minimum **after** propagation therefore gives an upper bound on the overlap of the restarted laws, exactly the direction needed for a test of fixed power. Conversely common coins and a common uniform bit retain at least (1−d)O. The two comparisons are compatible: a first crossing has overlap between 3O/8 and O/2. No monotonicity of overlap is needed. The fixed end event in the derivative bound may depend on the two laws but must not vary with the differentiating bias. Jensen on a quarter-length interval multiplies the exponent by four; integrating both translates costs a factor two. First misses are disjoint at fixed bias even on windows selected arbitrarily far apart. This rules out the sparse endpoint without granting independent repeated chances of failure.

Hughes, Sharp S^(2/3) law for decision graphs, Zenodo 25803644 v2, Lemma 4 and Remark 5, pp. 2–3, supply the node spread method. The randomized layer calculation is given above. Wu–Wang–Deng, arXiv:2610.39540v1, Lemma A.3 p. 14 amplifies independent high-accuracy votes; it is not a simultaneous-width result. The previous [linear peak argument](linear-peaks.md) supplies the common-start idea. Credit only the explicit spending inequality and alternate route here. Its summability does not imply a uniform divergent multiplier for all machines. Reopen on overshoot, hidden state, conditioning or an honest bounded subsequence. No claim about private clocks or a new fixed-horizon rate.
