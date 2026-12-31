# What is known before a paid reply?

31 December 2026 · Written argument, level 2 · [Trial and integrator review](../experiments/square-paid-prefix-certificate.md#review-adaptive-sgd) · pass on the registered question.

This is not the all-late endpoint, its converse, an originality clearance or a claim that proof shadows are computable.

## Statement and model

```text
D2: Can the actual paid query transcript implement every coefficient used in the stopped
    feedback proof?

Yes for every executed decision. No if “implement” means the learner must compute even the proof
    variables. That stronger property is false and unnecessary. In particular the next shadow
    point is predictable for each fixed instance, not a common function available to the learner
    across instances. Neither the realized future steps nor the successful completion of the
    current chunk is needed to center its noise.

Fix the deterministic rule below before the instance. For every globally convex Euclidean
    1-Lipschitz F on the plane and every admissible, possibly history- and step-dependent reply
    protocol, on the resulting law separately,

    E ∑_{j≥1} D_j < ∞,                 E ∑_{i≥1} √i a_i² < ∞,
    D_j = max_{N≤s≤2N} ‖x_s−x_N‖,      N=2^j.

These nonnegative sums are then finite almost surely per instance. No common exceptional set or
    uniform bound was assumed. This certifies the motion-cost input to the separate last-iterate
    argument, not the whole separation. In particular the claimed P(lim n^(1/4)[F(x_n)−min_D
    F]=0)=1 in research/proofs/adaptive-endpoint.md:7–13,65–86 requires the additional
    distance-weighted tail argument. No new length, rate multiplier, larger domain, or priority
    claim.
```

## Derivation

```text
1. Scope of the two primary controls.

Xiaoyu Li & Francesco Orabona, On the Convergence of Stochastic Gradient Descent with Adaptive
    Stepsizes, AISTATS 2019, PMLR 89, https://proceedings.mlr.press/v89/li19c/li19c.pdf. li.pdf,
    407617 bytes, SHA256 68f1a2775a46dddb05d38e1d0fb1f8004cfda941d675a936edbe233bf1de667d. P.1
    update and (2), p.3 §§3–4: η_t=α/(β+∑_{s<t}‖G_s‖²)^(1/2+ε) really excludes the current
    response. They already identify the bias risk. Unprojected minimization on R^d of a
    lower-bounded smooth function, unbiased gradients. Theorem 1 pp.4–5 uses H1–H4 including
    Lipschitzness and bounded noise, α,β>0, 0<ε≤1/2; a.s. gradient convergence and a scaled
    squared-gradient liminf, not our bill. Lemma 3 and (5) bound a sum involving η_t²‖G_t‖² by
    shifting the denominator to t+1 and paying the difference of consecutive squares, then use
    ∑η_t‖∇f_t‖², divergent step mass and Lemma 1. The shifted denominator there is an algebraic
    device, not the step used for centering. With F≡0 and zero replies (2) is constant positive:
    even (5) with zero left side cannot entail ∑√t η_t²<∞. Our rule instead stays closed.
    Theorem 2 uses diagonal steps (3).

   Theorem 3 p.5, proof pp.6–7: convexity, H1,H3,H4′ (exponential squared noise), α,β>0,
    0≤ε<1/2, 4αM<β^(1/2+ε). The fixed-minimizer expansion and conditioning before (6) transfer
    as an inequality under projection. Lemmas 4,8 and (6)–(8) use smoothness and the particular
    denominator; the comparison with η_T times the accumulated gap and final Jensen give a
    (1/2−ε)-moment of the average iterate gap. A zero-to-positive step after probes does not
    even satisfy that monotone step comparison. Theorem 4 pp.7–8 bounds a best gradient, not
    this endpoint. A conditional raw moment alone gives neither H4 nor H4′. No direct stopped
    implication here, and D2 implies neither their smooth nonconvex gradient result nor their
    adaptive averaged rates. The main PDF refers some lemma proofs to an appendix not supplied
    there; no such lemma is needed below. Prior ledger: clock-audit.md:88.

A. Daniilidis, G. David, E. Durand-Cartagena & A. Lemenant (DDCL), Rectifiability of
    Self-Contracted Curves in the Euclidean Space and Applications,
    https://arxiv.org/abs/1211.3227v1, stamp 14 Nov 2012. 1211.3227v1.pdf, 521069 bytes, SHA256
    2480228c16c29ddc7dbde588db2d53ae9aedc351fd6243f3724f83efb2b49964. Pp.5–6 (2.2), Definitions
    2.1,2.5 (2.4): no continuity or injectivity required; ordered triples satisfy d₂₃≤d₁₃. For a
    bounded such path, write Ω_s for its closed convex tail hull, w for average projection
    length. Theorem 3.3 p.9 (3.5) is a length bound; the stronger comparison needed here is
    proved inside it: for s≤t,

       ε_d ‖y_t−y_s‖ ≤ w(Ω_s)−w(Ω_t).                                    (A)

   Claim 1 (3.6) reduces the theorem to this statement. Claim 2 pp.10–11 (3.9)–(3.12) gives
    projection loss ≥ one quarter the displacement on a cap of fixed positive measure and no
    loss of the opposite sign elsewhere. It is not left as a hypothesis: pp.12–14 (3.17)–(3.26)
    use the separating half-space, nonobtuse secants, perturbation and Lemma 3.2 p.8 on the
    transverse sphere. In the last display after (3.26), use division by √(1+δ²) from (3.14),
    not multiplication: 3^(−2d)/√(1+δ²)≥3^(−3d)=δ for d≥2, enough for (3.9). The planar
    verification below does not need that display. Step functions of exact sequences qualify;
    arbitrary noisy trajectories do not. At fixed shadow origin the mean widths of paired tails
    differ by ≤2R_j (each projected extremum differs by ≤R_j), so (A) costs up to 4R_j when
    transferred at both ends. DDCL does not supply that budget or a count of spent updates. D2
    is not a general rectifiability theorem. Credit the exact geometry, not just the theorem
    title, to DDCL.

2. Pre-reply information and fixed machine. D=[0,1]², x₁=(1,0). At every paid index i let ℋ_i be
    generated by the permitted fixed initial data and (x_s,a_s,G_s)_{s<i}, including any already
    available learner coins if used (none here). This contains x_i by recursion. Decisions
    computed from it do not enlarge it. Use E_i conditional on this pre-reply field,
    g_i=E_iG_i∈∂F(x_i) globally, E_i‖G_i‖²≤2, ξ_i=G_i−g_i, G_i available by ℋ_{i+1}. If the
    bounds are given on a larger pre-reply field containing this history and step, conditioning
    down preserves them: apply the tower property to the raw bound and the supporting
    inequalities first on a countable dense set, then use continuity. No time independence,
    fixed face selection or realized norm bound. The law may see the step. F, its minimum and
    oracle state are not learner inputs.

   Pay a₁=0. For each dyadic block [M,2M), M=2^k, k≥1, set b_M=M^(−1/4), P=M/2, m=⌈M^(5/8)⌉,
    J=⌊P/m⌋, t_l=M+P+lm, 0≤l≤J, A_M=32/(M b_M). Suppress block subscripts locally. The pre-state
    consists of i, x_i, anchor X=x_M, the running probe sum, and the live flag; phase, chunk and
    offset follow from i. At each row commit the indicated scalar at x_i, receive exactly one
    G_i, set x⁺=Π_D(x_i−a_iG_i), and increment the paid count by one. The last column uses that
    completed update and is available before i+1.

   | Pre-reply row | a_i | After reply and projection |
   |---|---:|---|
   | i=1 | 0 | Keep x⁺=x₁; start M=2. |
   | M≤i<t₀ | 0 | Add G_i to the probe sum. Only at i=t₀−1 set O=1{‖T‖>b_M/4}, T=sum/P; live iff O and J>0. Equality closes. |
   | t_{l−1}≤i<t_l, live, 1≤l≤J | A_M | Keep live inside the chunk. At i=t_l−1 test B_l=1{‖x⁺−X‖≥2lm/M−b_M/4}; equality passes. Set live iff B_l and l<J. Test even l=J. |
   | t₀≤i<t_J, not live | 0 | Stay idle; no further tests. |
   | t_J≤i<2M | 0 | Pay every remainder call, no test. |

   Always carry x_{i+1}=x⁺. At 2M, after any old test, store this same point as next anchor,
    clear sum and flag, and begin the new probes. No reset of x. In particular J=0 leaves the
    entire second half as remainder even if opened; t_J=2M leaves no remainder and the last test
    precedes anchor replacement. A truncated probe list makes no opening decision; a truncated
    live chunk pays its observed part, has no premature test and retains its step on
    continuation. Failure is irreversible within the block, not retroactive. Projection may
    erase a paid nonzero move. No evaluation of an empty test list, retries, or waiting for
    positive motion. The fixed row dispatch, at most one test and a block rollover suffice
    between consecutive calls.

   Couple any two compatible histories, even under different objectives and protocols, by
    identifying their common prefix and available coins, without equating conditional laws.
    Initially the states agree. Equal states at i give identical queries, steps and precommitted
    row actions. If reply i is shared, projection, the new sum, any test, flag and rollover
    agree too. Induction gives the assertion at every common prefix, pointwise, not by
    conditioning on a positive-probability prefix. At the first differing reply post-actions may
    differ, not the action into it. Deterministic integer partitioning, continuous summation,
    norms and projection, strict/closed Borel comparisons and finite case splits give Borel maps
    at each i. No decision depends on a version of g_i.

3. Coefficients on the raw clock. In a slot [t_{l−1},t_l) write

       L_i = O_M ∏_{d=1}^{l−1} B_{M,d},          a_i=A_M L_i.              (B)

   Use a_i=L_i=0 outside slots, including i=1. Products short-circuit after a zero; no
    fictitious tests are run. The empty product is one. Each included B_d uses state t_d≤i, not
    the reply at t_d. In particular on i=t_l−1 the multiplier is reach l, not pass l. O is
    likewise unavailable for its last probe. These flags at their indicated times, counters,
    steps, anchors and past observations are executable. C (final number executed), r_j=Cm/M and
    D_j are observable only retrospectively in general.

   Predictable for analysis only, for each fixed F and each shadow origin N=2^j separately: g_i,
    F(x_i), y_i, y′=y_{i+1}, Z_i=‖x_i−y_i‖² and the no-hit mask below. Set y_N=x_N; for every
    i≥N including later blocks, y′ uniquely minimizes a_i F(w)+‖w−y_i‖²/2 on D. Strong convexity
    gives uniqueness; compactness and continuity make any subsequential limit along convergent
    (a,y) a minimizer for the limit, hence the map is continuous. At zero y′=y_i. Thus y′ is
    ℋ_i-measurable inductively. No entire step path is fixed in this conditional reasoning. A
    nearest minimizer Π_{argmin_D F}x_N if used downstream is likewise analysis-only. Q_j below
    is a deterministic law quantity, not a parameter. Post-reply/pathwise: ξ_i, the realized raw
    square, Z_{i+1}, the current test result, the first-hit state, the terminal step sequence,
    maximizing indices, future shadow comparators, R_j, directional infima and chosen direction.
    These do not weight a current centered innovation. The same variable can become known later.

   Compare y′ with y′+λ(w−y′), use convexity, divide the difference by λ>0 and let λ↓0.
    Rearranging gives simultaneously for w∈D

       ‖y′−w‖² + ‖y′−y_i‖² + 2a_i(F(y′)−F(w)) ≤ ‖y_i−w‖².                (C)

   Projection against y′, then the support at x_i and (C) at w=x_i, give

       ΔZ_i ≤ −‖y′−y_i‖² − 2a_i⟨ξ_i,x_i−y′⟩ + a_i²‖G_i‖².

   For a deterministic last paid index n and u>0 put

       I_i = 1{N≤i≤n} 1{max_{N≤s≤i} Z_s ≤ u²}  (zero off the range).

   The entire stopped coefficient of ξ_i, in the unique slot of the calendar block M containing i, is

       −(64/(M b_M)) 1{N≤i≤n} 1{max_{N≤s≤i} Z_s≤u²}
            × 1{t_{l−1}≤i<t_l} O_M ∏_{d<l, d≥1} B_{M,d} (x_i−y′).        (D)

   Off slots it is zero. N need not equal M. The raw-square coefficient is I_i A_M² L_i on
    slots, zero otherwise; the coefficient on the negative shadow square is I_i. All are
    pre-reply. The vector norm in (D) is ≤2·32√2, E_i‖ξ_i‖²≤2, and the square coefficient is
    bounded by 32². Thus the centered term is integrable with conditional mean zero and the raw
    term has conditional expectation ≤2I_i a_i²; no fourth moment needed. Without the mask this
    gives exactly E_i Z_{i+1}≤Z_i−‖y′−y_i‖²+2a_i². Neither C nor B_l nor a future maximizer is
    inserted.

   Probe cancellation, used at the endpoint interface, not to finance motion: let p_i=1{M≤i<M+P,
    i≤n}. The partial centered probe sum has coefficient p_i/P (identity on vectors). In its
    squared norm the cross-term multiplier of ξ_i is (2p_i/P²)∑_{s<i}p_s ξ_s, diagonal
    coefficient p_i/P². The former is pre-reply and L² by finite summation, the product L¹ by
    Cauchy–Schwarz, and the tower to ℋ_M kills it. No opening or later execution mask. For all P
    probes, E_M‖T−ḡ‖²≤2/P where ḡ=P⁻¹∑g_i over the probes supports at unchanged X by
    averaging. It need not equal E_M T. The error probability at >b_M/8 is ≤128/(P b_M²). These
    are the centered cancellations needed here, not the historical mass-tag or exit proofs.

4. Every deterministic cut, including the failed chunk. Cut after calls 1,…,n, with last state
    n+1. For M≤n let e_M=min(2M,n+1), h=e_M−M, p=min(h,P), s=min((h−P)_+,Jm), z=(h−P−Jm)_+. In
    that block the observed slot lengths are d_l=min(m,(e_M−t_{l−1})_+). The charged intervals
    are [t_{l−1},min(t_l,e_M)) of positive length reached by (B). Their total length is K=∑_l
    d_l O_M∏_{d<l}B_{M,d}, with empty terms skipped. Outside them are precisely the first p
    probes, s−K closed/failed idle slot calls, and z remainder calls. Thus, including the
    outside initial call,

       1{n≥1} + ∑_{M≤n dyadic, M≥2} [p + K + (s−K) + z] = n.             (E)

   Indeed p+s+z=h and consecutive block intervals meet only at a boundary state. This also gives
    zero for the empty cut. Every row is paid; “outside” means zero energy only. Different
    analysis tails may use the same edge, but do not generate additional calls or additional
    terms in (E).

   Write r^n=K/M, D^n=max_{M≤v≤e_M}‖x_v−X‖. If K>0 write K=q m+d, q=⌊(K−1)/m⌋, 1≤d≤m. Exactly q
    full chunks precede the last paid active piece. When q>0 test q passed, so qm/M≤D^n/2+b_M/8;
    when q=0 use zero. Thus r^n≤min(1/2,D^n/2+b_M/8+m/M), also at K=0. At an exact chunk end
    d=m, not zero. In particular a first failure, a failure at J or a capped success is charged
    once in full; a partial last piece costs d/M. No displacement lower bound on that piece is
    used. For full blocks K=Cm. Since b_M⁴=1/M,

       ∑_{i=M}^{e_M−1} a_i² = 1024 r^n/√M ≤ 512/√M,
       ∑_{i=M}^{e_M−1} √i a_i² ≤ 1024√2 r^n.                              (F)

   Only the first inequality's cap is usable initially. In particular Q_j=E∑_{i≥N}a_i²≤512
    N^(−1/2)/(1−2^(−1/2)) by the ordinary caps and monotone convergence.

5. Stopped budget, geometry and limit on those indices. For N≤n let τ=inf{s≥N: Z_s>u²}, inf ∅=∞.
    Then ∑_{i=N}^n I_i ΔZ_i=Z_{τ∧(n+1)}−Z_N, Z_N=0. Equality at u retains the next edge; a
    crossing into n+1 is included. Taking expectations by (D), dropping the nonpositive term,
    gives

       u² P(τ≤n+1) ≤ 2 E ∑_{i=N}^n I_i a_i² ≤ 2Q_j.

   Increasing n yields P(R_j>u)≤min(1,2Q_j/u²) for R_j=sup_{s≥N}√Z_s. Integrate below and above
    √(2Q_j) to get E R_j≤2√(2Q_j), zero immediately at Q_j=0. Consequently ∑_j E R_j<∞ from
    ∑2^(−j/4)<∞, before invoking any weighted energy or probe accuracy.

   For the pathwise step only, couple each shadow to the realized steps forever. By (C) with
    w=y_i, F(y_i) never increases (identity at zero). Taking w=y_s pathwise and summing before
    r≤s gives ‖y_r−y_s‖≤‖y_a−y_s‖ for N≤a≤r; this is exactly DDCL's triple condition. Verify the
    manuscript constants even at a cut: now M=N, e=e_N, R^n=max_{N≤s≤n+1}√Z_s. For the eight
    unit directions U spaced π/4 put p_v^n(u)=min_{v≤s≤n+1}⟨u,x_s⟩ and
    W_j^n=∑_{u∈U}(p_e^n(u)−p_N^n(u)).

   Take t attaining D^n, d=‖y_t−x_N‖≥D^n−R^n. If d=0 use D^n≤R^n. Otherwise for e≤s≤n+1 the
    triple at N,t,s gives d≤2‖v_s‖ with v_s=y_s−x_N. For e≤r≤s, squaring at N,r,s gives
    2⟨v_r,v_s⟩≥‖v_r‖². Unwrap about one direction into [−π/2,π/2]; all pairwise differences
    there are ≤π/2, so a grid direction within π/8 of the arc midpoint projects all v_s by at
    least cos(3π/8)d/2≥d/8. Its actual minimum increases by ≥d/8−R^n because p_N^n≤⟨u,x_N⟩. All
    other increments are nonnegative. Thus

       D^n ≤ 8W_j^n + 9R^n,                 ∑_{N≤n} W_j^n ≤ 8√2.           (G)

   The last sum is over dyadic starts ≥2. It telescopes to the same final state n+1 in each
    direction on one actual path, with range ≤√2; no restarted supports are identified. This
    covers t=e and an incomplete final block. For each fixed j send n to infinity: finite minima
    decrease to countable infima p_v(u)=inf_{s≥v}⟨u,x_s⟩, e becomes 2N, R^n↑R_j. Thus
    D_j≤8W_j+9R_j with W_j=∑_U(p_{2N}−p_N), ∑W_j≤8√2 by telescoping. No monotonicity of the
    differences in n is needed. These extrema are measurable, never oracle inputs.

   In particular E∑D_j<∞. Directly at every cut (E)–(G) give

       E ∑_{i=1}^n √i a_i² ≤ 1024√2 [32√2 + (9/2)∑_j E R_j
                                      + ∑_{M dyadic≥2}(b_M/8+m/M)].

   The last series converges since m/M≤M^(−3/8)+1/M. Monotone convergence of the actual
    nonnegative bills proves the claim. Only after that, Tonelli gives ∑_j
    Q_j/b_{2^j}²=E∑_{i≥2}a_i²∑_{2^j≤i,j≥1}2^(j/2)≤E∑_{i≥2}√i a_i²/(1−2^(−1/2)). This is the
    relative-tracking input in adaptive-endpoint.md:59–64, not a premise of (G).
```

## Stress test

```text
1. Invert from stopped endpoints, without a machine state. For fixed N,u,n≥N (u positive real),
    expand Z_{τ∧(n+1)}−Z_N in formal adjacent differences. The coefficient on edge i is the sum
    of endpoint coefficients at states strictly greater than i: 1{N≤i≤n}1{τ≥i+1}. Hence it is
    exactly no strict hit through state i, not survival through i+1. Starting instead from the
    projected square about y_{i+1}, the linear response coefficient on that edge is
    −2(x_i−y_{i+1}) times the spent step. The deterministic mean part is absorbed since
    ⟨y_i−y′,x_i−y′⟩≤a_i(F(x_i)−F(y′))≤a_i⟨g_i,x_i−y′⟩. Expanding ‖x_i−y_i‖² recovers the
    negative shadow square with unit edge weight. The raw-square weight is the edge weight times
    the spent step squared. This reconstructs the sign, comparator and crossing independently of
    a gate implementation.

2. Recover the spent steps from the prefix tests in the source. Index by destination v, not
    query. The l-th attempted run has destinations t_{l−1}<v≤t_l. When open let f be the least
    slot endpoint with displacement strictly below threshold, J+1 if none; for inversion one may
    read the inequalities on the actual recorded states, since endpoints after the first failure
    cannot change the minimum. When closed set c=0, otherwise c=min(f,J). Indeed a failed
    endpoint is itself reached and excludes only later runs. For a cut only endpoints strictly
    before the slot in question are needed: for destination v in slot l the condition l≤c is
    opening and absence of any failure d<l. It uses no completion beyond the cut. Thus v=i+1
    gives [t_{l−1},t_l) and exactly (B); substituting in step 1 gives (D), I_i A_M²L_i and −I_i
    on the shadow square term, including the failed test edge. At a zero call both movements
    vanish. The mean of probes has destinations M<v≤t₀, so its coefficient is 1/P for M≤i<t₀,
    zero elsewhere; collecting the two orders of each earlier/later pair gives precisely the
    factor 2/P² with the earlier noise, never O_M.

3. Count by endpoints instead of rows. With e=min(2M,n+1), the numbers of destinations in
    (M,t₀], (t₀,t_c], (t_c,t_J], (t_J,2M] clipped at e are respectively

       min(e,t₀)−M,   min(e,t_c)−min(e,t₀),
       min(e,t_J)−min(e,t_c),   e−min(e,t_J).

   These telescope to e−M and match p,K,s−K,z term by term, even c=0, J=0 or t_J=2M. Destination
    2 is supplied once by call 1 if present; adjacent blocks share no destination. The weighted
    contribution is exactly A_M²∑_{t₀<v≤min(e,t_c)}√(v−1), not √v and not a weight at a
    compressed move index. For positive active count the last destination lies in a unique
    right-closed slot l; its debit is (l−1)m plus its offset in {1,…,m}. This is q m+d above and
    recovers (F) and the one-piece slack. Reverse reconstruction and ledger agree. Here c, like
    τ, is an inversion device, not an input for conditioning.

4. Two falsification controls. First, all replies through 11 can equal (1/2,0) both for
    F(u,v)=|u|/2 with deterministic positive support on the square and for F≡0 with independent
    fair ±(1/2,0). Both satisfy the raw bound. N=2,4 have J=0; at N=8 the first possible active
    call is 12. The same opening and scalar >2 occur in both histories, but the first shadow
    update has horizontal coordinate 0 for the former and 1 for the latter. This disproves
    literal common observability of the shadow, not predictability for either fixed instance. No
    executed branch reads it.

   Second, test the tempting substitution of “pass” for “reach” on an actual centered term. Use
    F(u,v)=v/2, ordinary G=(0,1/2), adding independent fair horizontal ±1/8 at call 414 and ±1/4
    at 415 only. Global mean unchanged, raw second moment ≤1/4+1/16≤2. The vertical coordinate
    stays zero; before these signs the path is pinned at (1,0), as is the N=256 shadow
    throughout. P=128, m=32, J=4, b=1/4, A=1/2, t₁=416. Condition only on the first sign
    positive. At 415 the horizontal state is 15/16, tracking distance exactly u=1/16, so the
    edge is retained. The next horizontal coordinate is 13/16 for + and 1 for −. The former
    passes at equality 3/16 and crosses u; the latter fails and stays below u. The step at 416
    is respectively 1/2 or 0. The conditional expectation of −2a₄₁₅⟨ξ₄₁₅,x₄₁₅−y₄₁₆⟩ is 0;
    multiplying by pass instead gives 1/128, by post-edge survival −1/128. Thus conditioning on
    the future schedule can reveal the sign, but the source mask does not do that. Separately
    F=v/16 with deterministic supporting reply (0,1/16) ties the N=256 opening threshold and
    closes. These are controls against wrong variants, not witnesses against D2.
```

## Credit and scope

Li and Orabona, PMLR 89 (2019), (2), Thms 1 and 3: past-only normalization and bias warning, not this energy (constant zero replies leave their steps constant). Daniilidis et al., 1211.3227v1, Thm 3.3 proof (3.6) supplies the exact geometry; credit only the noisy transfer and accounting here.

Internal references and line numbers use `d4506e1eb2c033a8d94f031780773c9963351b7a`. The registration pins the primary documents. A Hermes researcher (gpt-6.3-astra) developed the argument and tested its failure modes; the AI integrator selected, edited and independently checked the derivation. Not human review, formal verification or a claim of priority.
