# Every paid destination has a recent source

31 December 2026 · Written level 2 · [Trial, editions and review](../experiments/paid-destination-tail-transfer.md#review-adaptive-sgd). References to earlier files are at `6deae39cd6dc5d8438d0af5d2b6f1d335fc1f225`. Hermes gpt-6.3-astra derived the inverse coverage, stopped estimates and stress tests. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending.

## Statement

D3 survives the paid-destination audit, using the supplied D2 energy result. Fix the deterministic D2 rule below first. For every fixed globally convex Euclidean 1-Lipschitz F on the plane and every admissible conditional reply protocol, separately on the resulting law, with D=[0,1]², Fstar=min_D F, S=argmin_D F, h=F−Fstar and X_t the state **after** t paid calls,

    P(lim_{t→∞} t^(1/4) h(X_t) = 0) = 1.

Every window of calls [2N,4N) for dyadic N≥2 can use a single source X_{N−1}, even if there was no successful motion test. The source is renewed by calendar time, not by the last movement. The proof first gives a bounded scaled maximum, then obtains distance convergence, then improves the maximum to zero. No speed for that distance is assumed. This is an informal written proof and internal cross-check, not human, external or formal verification. Candidate upper bound only; hold manuscript promotion for dependency review.

## Derivation

1. Fixed rule and dependency. Use the original pre-reply filtration ℋ_i and E_i=E[·|ℋ_i]. Write x_i=X_{i−1}, x_1=(1,0); a_i is finite, nonnegative and committed at x_i before G_i. With G_i known by ℋ_{i+1}, set x_{i+1}=Π_D(x_i−a_i G_i). At every call, including zeros, g_i=E_i G_i supports F globally at x_i and E_i‖G_i‖²≤2. The protocol may see history and step, not future private randomness. No independence, realized bound or fixed selection of subgradients. No resets, values, clipping of replies, extra samples, known solution or learner-computed shadows.

Pay a_1=0. For M=2^k, k≥1, use the following parameters on calls [M,2M), suppressing M on local quantities:

    b_M=M^(−1/4), P=M/2, m=ceil(M^(5/8)), J=floor(P/m),
    t_l=M+P+lm (0≤l≤J), α_M=32/(M b_M).

Take P zero steps, T=P⁻¹∑_{M≤i<t_0}G_i, O=1{‖T‖>b_M/4}. In slot [t_{l−1},t_l), 1≤l≤J, use a_i=α_M L_i with L_i=O∏_{1≤d<l} B_d, short-circuiting after closure or failure. Only after completing a reached slot test B_l=1{‖x_{t_l}−x_M‖≥2lm/M−b_M/4}. Opening ties close, motion ties pass. Test even at l=J. Otherwise and on [t_J,2M) pay zeros. At 2M carry x_{2M} unchanged as the new anchor after any old test. J=0 leaves the entire second half idle. A cut within probes or a slot triggers no early decision. This is `paid-prefix.md:88–143`, `adaptive-endpoint.md:19–33`, not the logarithmic b and weighted clock in `feedback-clock.md:14–31,57–72` and `clock-audit.md:15–23,52–72`.

Imported from `paid-prefix.md:19–31,192–262` and the prior review `research/experiments/square-paid-prefix-certificate.md:153–167`:

    E∑_{M dyadic≥2} D_M < ∞,  D_M=max_{M≤s≤2M}‖x_s−x_M‖,
    E∑_{i≥1} √i a_i² < ∞.                                             (D2)

Only the second expectation is needed downstream. For C executed slots r=Cm/M≤min(1/2,D_M/2+b_M/8+m/M); ∑_block a_i²=1024r/√M≤512/√M and ∑_block √i a_i²≤1024√2 r. The penultimate passed prefix, not the final outcome, finances all but one slot. D2 used the ordinary cap for absolute tracking, then a telescope of directional minima of the **actual** tails to finance motion, then the weighted sum. The ordinary cap alone allows order-one relative cost in every block. Neither an integrable conditional tail envelope nor relative tracking is an input. The proposed additional inequality is `adaptive-endpoint.md:59–86`, (4)–(5), proved below; cf. `shadow-excursions.md:26–32,80–95`. No transfer of an older log-profile conclusion by deleting its logarithm.

2. Primary controls: Li and Orabona, PMLR 89 (2019), (2), pp.3–7 Thms 1 and 3: past-only scaling with a bias warning, smooth gradient convergence or averaged performance, not all-paid gaps. Daniilidis et al. 1211.3227v1 Thm 3.3 proof (3.6) prices exact contracting tails, not noise. Endpoint already proposed in adaptive-endpoint.md; new audit, not a second theorem. See the pinned editions in the linked trial. All prior line references here are at the registration revision.

3. Inverting a destination. For j≥0 define A_j=max_{2^j≤t<2^(j+1)} t^(1/4)h(X_t). At t=1 the initial zero is paid. Otherwise fix t, M=2^j≤t<2M, and v=t+1. In the actual M block let c=0 if closed, else the first failed slot f if any, else J. This uses only executed outcomes and is retrospective. The four destination intervals in state indices are

    (M,t_0]      probe; x_v=x_M,
    (t_0,t_c]    reached slot l with t_{l−1}<v≤t_l, including edge t_l−1,
    (t_c,t_J]    closed or killed slots; x_v=x_{t_c},
    (t_J,2M]     remainder; x_v=x_{t_c}.

For c=0 use t_c=t_0. The condition l≤c on a slot means precisely opening and no earlier failure, not passage of l. In particular v=t_f is paid at the old positive step even if f=1 or J. After that, no movement is needed for the claim. If J is exhausted successfully the last test still costs its full slot. A projection can erase any active displacement. For the cut at v, consecutive differences of min(v,·) at the five ordered boundaries give the four counts and telescope to v−M; the earlier blocks and call 1 bring the total to t. If K is the second count and K>0, q₀=floor((K−1)/m) earlier slots passed and K−q₀m∈[1,m], not a possibly zero residue. For K=0 no active debit. The exact weighted active cost to this cut is α_M²∑_{t_0<w≤min(v,t_c)}√(w−1). This counts responses, not distinct states.

For M≥4 set N=M/2. Use the completed **previous** block N, anchored at x_N=X_{N−1}, not the last successful slot of M. Its certificate uses the last probe at t_0(N)−1 if closed, the edge t_f(N)−1 if failed, or t_J(N)−1 if all J>0 passed. A hold carries its state to x_{2N}; the comparison itself continues with every actual step through x_v. No-success cases are closure, empty capacity or failure at the first reached slot; an opening alone certifies no gap. An open empty cap gets the trivial diameter bound, needed only finitely often. At t=2N−1 the destination x_{2N} belongs to the preceding paid window; t=2N is the first new probe. At t=4N−1 the destination x_{4N} still uses N; t=4N switches to 2N. These conventions include a final test with no remainder. For M=2 use x_2=X_1 and the trivial bound (J=0); t=1 uses x_1. All finite exceptional windows below have h≤√2. Old certificates are available but never required instead of this renewal.

4. Exact and noisy edges. At each dyadic N≥2 start y_N=x_N. For every i≥N let y′=y_{i+1} minimize a_i F(w)+‖w−y_i‖²/2 over D on the **actual** steps. Uniqueness follows from strong convexity; compactness and continuity imply continuity in (a_i,y_i) by subsequences. Hence y′ is ℋ_i-measurable for this fixed F, not an executable observation. At a_i=0 it is y_i. Compare with y′+λ(w−y′), use convexity, divide by λ and send λ↓0. For every w∈D,

    ‖y′−w‖²+‖d_i‖²+2a_i(F(y′)−F(w)) ≤ ‖y_i−w‖²,  d_i=y′−y_i.            (1)

At w=y_i this gives nonincrease of F and ‖d_i‖≤a_i by Lipschitzness, also at zero. Pathwise summation with w=y_s up to r≤s gives ‖y_r−y_s‖≤‖y_p−y_s‖ for N≤p≤r≤s. No future point is used to center noise.

Let ξ_i=G_i−g_i, Z_i=‖x_i−y_i‖², x⁺=x_{i+1}, r_i=x_i−a_iG_i−x⁺. Write out all slacks:

    π_i=‖r_i‖²+2⟨r_i,x⁺−y′⟩ ≥ 0                         (projection normal),
    s_i=2a_i[⟨g_i,x_i−y′⟩−F(x_i)+F(y′)] ≥ 0             (global support),
    p_i=Z_i−‖x_i−y′‖²−‖d_i‖²−2a_i(F(y′)−F(x_i)) ≥ 0     (1 at x_i).

Expanding the unprojected proposal gives the identity

    Z_{i+1}−Z_i = −‖d_i‖²−π_i−s_i−p_i
                  −2a_i⟨ξ_i,x_i−y′⟩ + a_i²‖G_i‖².                     (2)

In particular the projection residual is signed, not another centered increment. For any ℋ_i-measurable vector u_i used below, E_i⟨u_i,ξ_i⟩=0 and

    E_i⟨u_i,ξ_i⟩² ≤ ‖u_i‖² E_i‖ξ_i‖²
                   = ‖u_i‖²(E_i‖G_i‖²−‖g_i‖²) ≤ 2‖u_i‖².              (3)

The finite-prefix coefficients are bounded or square-integrable as specified below. The support inequalities hold simultaneously in w (one can first intersect on a countable dense set and use continuity).

5. Exact multiplicities and simultaneous prefix bounds. Let b=b_N, Q_N=E∑_{i≥N}a_i², R_N=sup_{s≥N}√Z_s for this shadow. A single t∈[2N,4N) uses the edges N,…,t. The union of its window's prefixes is [N,4N), not a separate error sum at each t. Indeed a given i in that union lies in 4N−max(2N,i) destination prefixes, but their **maximum** will be controlled by one maximal inequality. A maximal distance scales by (4N−1)^(1/4), its square by w_N=√(4N−1). In b units these factors are λ_N=(4−1/N)^(1/4) and λ_N², respectively. No scaling of a very late destination by an arbitrarily old source is used.

For i∈[M,2M), M=2^k≥2, the local windows [N,4N) using i have exactly N=M and, if M≥4, N=M/2. The first prepares the next window; the second serves this one. Before survival masking the exact coefficient on a_i² in the summed square budgets is therefore

    √M + 1{M≥4}√(M/2)                 in b_N^(−2) units,
    w_M + 1{M≥4}w_{M/2}               in maximal paid-destination units.

For the stronger whole-tail estimate, keep all N=2^l≤i, l≥1. There are k labels, not two. The corresponding coefficients are

    ∑_{l=1}^k 2^(l/2) = (√M−1)/(1−2^(−1/2)),
    ∑_{l=1}^k √(4·2^l−1) ≤ 2(√M−1)/(1−2^(−1/2)).                      (4)

These are alternative ledgers, not costs to add. With survival, insert the individual mask below inside each sum; the actual factor on a slot is α_M² L_i, zero elsewhere. In particular Tonelli and D2 give ∑_N Q_N/b_N² ≤ E∑_i√i a_i²/(1−2^(−1/2))<∞. This pays even inherited errors, without assuming future reach or bounding the number of blocks since the last displacement.

For fixed N take I_{N,i}=1{max_{N≤s≤i} Z_s≤b²} on i≥N, and truncate at a deterministic last edge n when forming prefixes. This retains the crossing, including equality at the pre-state. Let τ=inf{s≥N: Z_s>b²}, with infinity on a miss. The normalized centered prefix and nonnegative budget are

    U_{N,n}=∑_{i=N}^n ⟨−2 I_{N,i} a_i (x_i−y′)/b², ξ_i⟩,
    V_N=∑_{i≥N} I_{N,i} a_i² ‖G_i‖²/b².

In block M the vector uses exactly −2 I_{N,i} α_M O_M(∏_{d<l}B_d)(x_i−y′)/b_N² on slot l, zero off slots. In particular the coefficient does not use the completed current test or survival through i+1. Raw-square coefficient I_{N,i}α_M² L_i/b_N². In paid units multiply both by λ_N², hence multiply the variance by λ_N⁴, not by the number of destinations. By (1) on survival, ‖x_i−y′‖≤b+a_i≤(1+32/√N)b since the containing M≥N. For N≥1024 this is ≤2b. Thus (3) bounds the conditional variance by 32 I_{N,i} a_i²/b² there (in general 8(1+32/√N)² I_{N,i} a_i²/b²). Orthogonality and Doob's L² maximal inequality on finite prefixes followed by monotone convergence give

    E sup_n |U_{N,n}|² ≤ 128 Q_N/b²   (N≥1024),     E V_N ≤ 2Q_N/b².

The finitely many smaller N use the displayed general bound times four. Equivalently in paid units the variance budget per edge before Doob is ≤32 I_{N,i} w_N² b_N² a_i² for large N, with w_N² b_N²=(4−1/N)√N. Both series of expectations are summable by (4). No fourth moment of G_i was taken. Almost surely sup_n|U_{N,n}|+V_N→0. But summing (2) with this mask up to n gives

    Z_{min(τ,n+1)}/b² ≤ sup_m |U_{N,m}|+V_N.

A finite strict hit would put the left side above one at its crossing. Thus eventually there is no hit at all, and the same inequality now yields R_N/b_N→0. This one-threshold argument controls all forward prefixes before any backward choice; it does not integrate a weak tail bound to assert square integrability of a normalized maximum.

6. Probe sums. In the N block use P=N/2 and p_i^0=1{N≤i<N+P}. Let B^0_{N,n}=P⁻¹∑_{i≤n}p_i^0 ξ_i. Per coordinate the coefficient is p_i^0 e_d/P for a coordinate unit vector e_d. In the squared norm the cross coefficient is (2p_i^0/P²)∑_{s<i}p_s^0 ξ_s, pre-reply and L² by finite summation, so (3) applies also to it. The diagonal is p_i^0/P². No opening mask. Orthogonality conditional on ℋ_N and the vector raw bound yield E_N‖T−ḡ‖²≤2/P, ḡ=P⁻¹∑_{probe}g_i; Doob gives E sup_n‖B^0_{N,n}‖²≤8/P. Each probe is in one such sum, with squared normalized weight 1/(P² b_N²), or w_N/P² in paid units. Thus ∑_N 8/(P b_N²)<∞ since 1/(P b_N²)=2/√N. The full-probe error probability at >b_N/8 is ≤128/(P b_N²). The realized ḡ supports at the unchanged x_N by averaging; it need not be E_N T.

Intersect the per-call support and moment events, recursions, countably many dyadic starts and finite-prefix statements, and the probability-one events from the nonnegative summable budgets and probe bounds. For this fixed instance, eventually R_N≤b/4 and ‖T−ḡ‖≤b/8, with R_N/b→0. No conditioning on this eventual event, a returned index, a completed block length, or the whole schedule occurred in the estimates.

7. Distance-sensitive certificate. On that event let z=Π_S x_N, δ_N=‖x_N−z‖. S is nonempty compact convex by continuity, compactness and convexity. This nearest point is for proof only. Let H=h(y_{2N}). For large N, Jm/N≥1/2−m/N≥1/4 since m/N≤N^(−3/8)+1/N.

- Closed: H≤h(x_N)≤⟨ḡ,x_N−z⟩≤(3/8)bδ_N.
- Open: for every executed prefix l≥1 put q=lm/N. Its step mass is 32q/b. Every post-step shadow gap through t_l is ≥H. Sum (1) at z; expanding the final square gives

      (64q/b)H ≤ δ_N²−‖y_{t_l}−z‖² ≤ min(δ_N², 2δ_N‖x_N−y_{t_l}‖).     (5)

  Now select the first failure if present, even at capacity. Its last reply is included. Then ‖x_N−y_{t_l}‖<2q−b/4+R_N≤2q. Use the margin **before** dividing by q: H≤bδ_N/16. If all tests pass, use l=J and H≤bδ_N²/16≤(√2/16)bδ_N. No division by δ_N, lower bound on net movement, or earlier success is needed. With zero motion a nonpositive threshold passes; the first strictly positive one fails if reached.

The same shadow continues on subsequent actual steps, with nonincreasing objective. Lipschitz transfer gives simultaneously

    sup_{s≥2N} h(x_s) ≤ (3/8)b_N δ_N + R_N.                              (6)

For t∈[2N,4N), x_{t+1} is in this tail. Hence eventually, with N=2^(j−1),

    A_j ≤ λ_N R_N/b_N + (3λ_N/8) min(δ_N,√2),   λ_N=(4−1/N)^(1/4)≤√2.   (7)

The modulus r↦min(r,√2) is bounded and vanishes at zero; there is only one relevant source. If desired add (4N−1)^(1/4)√2 times the indicator of bad tracking, bad probe accuracy or insufficient cap to (7) for all j≥2. This is a pathwise eventually zero residual, not an event on which to center. The first two finite windows were covered in step 3.

8. Limits in order. First δ_N≤√2 implies bounded A_j on this event and h(X_t)≤2^(−j/4)A_j→0. If distances failed to vanish, a subsequence bounded away from S would have a convergent subsequence in D. Its limit has zero gap by continuity and therefore belongs to S, a contradiction. In particular δ_N→0 because the source paid index N−1 escapes even on a constant stretch. Only now reapply (7): A_j→0. The windows partition all positive paid indices. This also gives the manuscript's x_n formulation via X_{n−1}=x_n and (n/(n−1))^(1/4)→1.

## Independent check

Payment convention in the forward audit: after call one install the first anchor. At every dyadic start M retain the completed comparison with origin M/2 (when available), and initialize the new one at the actual point. Probe steps are zero in both comparisons. Evaluate opening only after probe P. In a live slot update both with the committed scalar, increment paid length and positive length, then and only then change reach at offset m. A hold increments only paid length. Thus by induction a failure enters exactly once, including the final test with zero remaining capacity. There is no access to a future test or to a shadow in this machine. Old inherited gaps are certified anew. In particular the last active edge may be arbitrarily old without multiplying its error by the current time factor.

For the local alternative argument, stop on crossing distance ε/(4N−1)^(1/4). Before a crossing the indicator is known; integrate (2) from N through 4N−1 with that mask. The left side telescopes to the nonnegative stopped square, at least ε²/√(4N−1) on a hit. Only the diagonal bill remains in expectation by (3). This yields the probability estimate below without ever fixing a random schedule. Borel–Cantelli over N for each rational ε and intersection give the simultaneous bounds on those two-block windows. This version and the whole-tail estimate need not be added. The D2 two-sign test at 415 gives conditional means 0 for the retained step, +1/128 on multiplying by passage and −1/128 on multiplying by post-edge survival: opposite wrong masks, neither permissible.

I reconstructed forward with two shadows: at call i in block M update M and, if present, M/2 even on the final failed edge. On closure, killed slots and remainder advance the clock with identities. Drop the older label only after the last such destination. This exactly matches the inverse ledger, including calls 2M−1 and 2M. For each label use the first pre-alive exit above ε in scaled units through 4N. Telescoping expected stopped squares gives probability at most 2√(4N−1) times the ordinary expected two-block bill divided by ε². Each edge therefore costs at most 8√i/ε² jointly, not once per destination. Probe error contributes a geometric series. Intersect rational ε events before choosing a return. The margin absorbs error before division by even a tiny failed fraction. Distance convergence follows only after unscaled gaps vanish.

## Attribution and limits

Li and Orabona, PMLR 89 (2019), (2), pp.3–7 Thms 1 and 3: past-only scaling with a bias warning, smooth gradient convergence or averaged performance, not all-paid gaps. Daniilidis et al. 1211.3227v1 Thm 3.3 proof (3.6) prices exact contracting tails, not noise. Endpoint already proposed in adaptive-endpoint.md; new audit, not a second theorem.

No deterministic distance speed, uniform null set, prescribed vanishing multiplier, converse, pre-play separation or novelty clearance from this test. An uncovered paid transition, a post-reply mask or an invalid D2 debit would reopen the proof. Refutation of the rate needs a fixed legal positive-probability violation.
