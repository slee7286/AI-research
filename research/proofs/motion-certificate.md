# AS07 · Paying for motion with unbounded replies · 31 December 2026

[Decision](../experiments/square-reversible-attribution-certificate.md#review-adaptive-sgd) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

D6: AS07 Can past zero-step observations certify a useful local scale for changing predictable steps under only a conditional raw second-moment bound?

Yes, for the registered horizontal, dyadic problem. One deterministic horizon-free predictable rule, fixed before the instance, has the following property. For every fixed unknown globally convex 1-Lipschitz loss F(u,v)=f(u) and every admissible history-dependent square oracle, starting from x₁=(1,0),

    E[Σ_{k≥1} a_k²/B_k²] < ∞,
    P{Σ_{k≥1} a_k²/B_k² < ∞ and h(u_{2N}) ≤ B_N for all sufficiently large dyadic N} = 1,

where x_k=(u_k,v_k), h=f−min_[0,1] f, L_k=log(e+k) and B_k=(L_k/k)^(1/4). The almost-sure event is per instance. The rule keeps even AS06's chunk sizes, move size and cap. It changes the continuation test: measure cumulative projected displacement from the probe point and allow one B_N/4 tolerance per block, not one tolerance per chunk. First pay for movement without assuming accurate probes or small shocks. The resulting finite expected energy then pays for simultaneous move confidence. The probes certify a threshold on an average supporting slope, not a gap lower bound or a forecast of the next reply.

Written argument with a separate self-check, maturity 2. No formal or human verification, novelty claim, all-time conclusion, full-class separation or ICML credit.

## Derivation

1. Information and geometry. At each time k, including zero steps, the pre-reply field F_k contains the history, query x_k and committed finite scalar a_k≥0. The oracle sees that step. Write G_k=(X_k,Y_k), E_k=E[·|F_k], g_k=E_k X_k, ξ_k=X_k−g_k. At every admissible query the conditional mean is a global subgradient of F there, and E_k||G_k||²≤2. Thus g_k∈∂f(u_k), |g_k|≤1, E_k Y_k=0 and E_k ξ_k²≤2. No independence, identical law, constancy of the active selection or higher moments are assumed. The raw update is x_{k+1}=Π_[0,1]²(x_k−a_kG_k), with Euclidean projection onto the square, hence horizontal update Π_[0,1](u_k−a_kX_k). Vertical motion can affect future kernels but cannot change this identity. Fix any one z minimizing f on [0,1], only for analysis. Put D_i=|u_i−z|. Support and Lipschitz continuity give

    0 ≤ h(u_i) ≤ g_i(u_i−z),     h(u_i) ≤ D_i.

In particular for τ=±1 and τ(u_i−z)>0, τg_i≥h(u_i), since D_i≤1. Convexity makes f nondecreasing with distance on each side of z within the interval.

2. Observable rule. Set a₁=0. For each N=2^j, j≥1, use block [N,2N) with

    P=N/2,   b=B_N,   m=ceil(b^(−5/2)),   J=floor(min(P,b^(−4))/m),
    a=8b³,   η=m b⁴,   δ=b/4,   t_i=N+P+i m   (0≤i≤J).

Take P zero steps and form T=P^(−1)Σ_{N≤k<N+P} X_k. If J=0 or |T|≤b/4, idle to 2N. Otherwise set σ=sign(T). For every k in [t_i,t_{i+1}), i<J, use a_k=a exactly if the probe gate opened and every completed prefix ℓ=1,…,i passed

    σ(u_N−u_{t_ℓ}) ≥ 2ℓη−δ.                                      (G)

Otherwise use zero. After the slots use zero to 2N. The first chunk needs only the probe gate. Evaluate the same predicate at the end of the last executed chunk for accounting, even at the cap. A failed prefix cannot be undone. Each move is decided before its own reply; σ is not a multiplier in the update. There are P probes, C m moves for C≤J, and P−C m further zero steps, with C m≤floor(N/L_N). All steps receive their one reply. No values, optimum input, new starting points, clipping, iterate averages or private coins are used.

3. Probe confidence. The probes query the same point. For ḡ=P^(−1)Σ_probe g_k, martingale difference orthogonality conditional on F_N gives

    P(|T−ḡ|>b/8 | F_N) ≤ 128/(P b²).

Indeed the conditional squared centered sum is at most 2P by iterating the zero conditional means. The probabilities are summable since P b²=√(N L_N)/2 on dyadic N. On this good event ḡ is an average of active slopes at u_N. A threshold skip implies h(u_N)≤3b/8. An opening implies |ḡ|>b/8 with the observed sign. Whenever h(u_N)>b/2 every probe mean has magnitude >b/2 and sign sign(u_N−z), so the threshold opens in that direction. This remains true with arbitrary tie selections. J≥1 eventually.

4. One motion error covering all intervals. Within a block define

    S_t=Σ_{k=N}^{t−1} a_k ξ_k   (N≤t≤2N),   V=max_t |S_t|,   W=2V,   R=a+W,
    U_N=Σ_{N≤k<2N} a_k²/b²=64η C,            Q_N=Σ_{N≤k<2N} a_k²/B_k².

These are analysis variables, not inputs to (G). For λ>0,

    P(V≥λ | F_N) ≤ 2 E[Σ_block a_k² | F_N]/λ².                     (1)

Stop the sum at its first absolute hit of λ or at 2N. Each increment retained has a pre-reply indicator (no earlier hit); the stopped second moment is at most twice the expected sum of the actual squared steps, and on a hit the stopped square is at least λ². This proves (1) without conditioning on the eventual number of moves. The deterministic cap gives Σ a_k²≤64 b². Integrating min(1,128 b²/λ²), split at √128 b, yields E[W|F_N]≤4√128 b. This first, coarse bound is for unnormalized displacement only; at scale b the cap alone would give no summable failure bound.

5. Projection, including a crossing by an unbounded reply. On any interval [s,t] in the block orient y_i=τ(u_i−z) for either τ. The transformed projection interval contains zero. Whenever y_{k+1}>0 the lower wall cannot have raised the result, and the upper wall can only lower it. Thus if y_{s+1},…,y_t>0,

    y_t−y_s ≤ −Σ_{k=s}^{t−1} a_k τg_k − τ(S_t−S_s)
             ≤ −Σ_{k=s}^{t−1} a_k τg_k + W.                        (2)

If y_t>0 and there is a last nonpositive state r∈[s,t), apply (2) from r, including its crossing step. The first mean can cost at most a because |g_r|≤1; all later oriented means are nonnegative. Hence y_t≤a+W=R. This bounds the centered part of the crossing and the subsequent suffix together, not the raw response by one. Otherwise, on a positive interval, y_t≤y_s+W. Consequently, writing w_+=max(w,0), for every interval and both orientations,

    (y_t)_+ ≤ (y_s)_+ + R,      D_t≤D_s+R,
    y_t>R  implies  y_i>0 for all i∈[s,t].                        (3)

These deterministic implications cover walls, flat minimizers, exact ties and jumps across z without a query there. Neither the last crossing nor the eventual orientation needs to be predictable.

6. Pay for every movement before invoking fine confidence. For C≥1 take i=C−1, * = t_i. All i prefixes passed, including the vacuous case i=0 with u_*=u_N. With d_k=(−σ(u_k−z))_+, the identity σ(u_k−z)=D_k−2d_k and (3) give

    2iη−δ ≤ σ(u_N−u_*) = D_N−D_*+2(d_*−d_N) ≤ D_N−D_*+2R.

In particular a wrong direction or an overshoot does not earn uncharged displacement. The last chunk, whether failed or capped, plus the idle remainder gives D_{2N}≤D_*+R. Hence on every block, including C=0 where D_{2N}=D_N,

    U_N ≤ 32 (D_N−D_{2N}+3R+δ+2η),       Q_N ≤ √2 U_N.             (4)

The second inequality uses B_k²≥b²/√2 on [N,2N). Projected stays pay full energy. Sum (4) over consecutive dyadic blocks starting at 2: the distance terms telescope to at most 1 for this same fixed z. The expectations of the remainder are summable by step 4, a=8b³, η≤b^(3/2)+b⁴, and Σ_dyadic b<∞ (successive ratio tends to 2^(−1/4)). Monotone convergence of nonnegative partial costs gives E Σ U_N<∞ and E Σ Q_N<∞. The initial step costs zero. No probe accuracy, eventual success, or summability of normalized noise was assumed here.

7. Now spend the actual cost on confidence. By (1) at λ=b/8,

    P(W>b/4 | F_N) ≤ 128 E[U_N | F_N].                            (5)

Taking expectations and summing is now justified by (4). Together with step 3 the expected number of blocks failing either bound is finite. Thus almost surely on one tail of all dyadic blocks the probe error is ≤b/8 and every interval has |S_t−S_s|≤W≤b/4, including intervals selected after seeing the moves. This also holds jointly with finite energy. There is no uniform conditional tail assumption about future kernels.

8. Actual terminal gap. Eventually a<b/4, R<b/2 on the good tail, and Jη≥1−η because L_N≥2 and b^(−4)=N/L_N. Thus 2Jη−δ>1. If activated, some executed prefix must fail (G), since even the projected diameter is only one. Suppose h(u_{2N})>b. Orient by τ=sign(u_{2N}−z); then y_{2N}>b>R. By (3) every state from N through 2N is on that side. By (2) on every suffix, y_i≥y_{2N}−W. A nearer point loses at most W in gap by Lipschitz continuity, a farther one loses nothing by convexity. Therefore every h(u_i)>b/2. The probes must open with σ=τ. For each executed prefix of ℓ chunks, (2) from N gives

    σ(u_N−u_{t_ℓ}) ≥ a ℓ m b/2 − W ≥ 4ℓη−δ ≥ 2ℓη−δ.

Even the first failed prefix would pass, a contradiction. The same backward implication at any completed prefix with gap >b prevents premature shutoff there. The argument concerns the inherited state at 2N after all idling, not a best iterate or an interior visit.

## Independent check and failure modes

1. Indistinguishable probes. At u=1, f₀(u)=u and f₁(u)=|u−1| both permit the exact reply (1,0) even though the respective gaps are 1 and 0. Select +1 at the tie, the usual slopes elsewhere, and take vertical component zero. Both are globally convex 1-Lipschitz and have legal all-query means and raw moment one. Their zero-step histories there agree for any length, but a large probe average cannot certify a large gap. Compare the stopped rather than perpetual coupling in research/proofs/hidden-interval.md:5–15. The proof only needs a safe skip, correct orientation when far, and a bound on unnecessary spending even if the gate opens at a minimizer.

Independently, use the last crossing relative to a fixed minimizer. Projection cannot enlarge a positive oriented endpoint on that step, and only the first **mean** can have adverse sign; the jump noise is inside the interval maximum. At a paid prefix convert displacement to a drop of distance plus twice the opposite-side overrun. The final untested chunk costs at most one extra η unit of scaled movement. This does not assume correct direction. The cap gives summable rough displacement on dyadic blocks before one knows the normalized costs; only after telescoping those costs is the finer relative-error estimate summable. A bad terminal iterate forces all earlier points in the block to be far on the same side, including the probes. This would contradict a failed prefix or the diameter. Reopen if a non-horizontal objective or all-time requirement is introduced; neither follows from the recorded decision.

## Attribution and limits

Ou, Paudice and Wang, arXiv:2611.24151v1 (2.1), Definition 2.1, Assumptions 1,2,6, Theorems 4.1–2, §4.1, Appendix E (E.3)–(E.6). Their lower instance precedes every predictable policy, but on a different rectangle from (0,2), with two active coordinates and target k^(−1/4)log(e+k)^(−p), p positive. The deterministic upper uses log exponent above one half. Neither covers this horizontal dyadic gate at the quarter-log endpoint; nor does it defeat that lower bound. The [sign probe](probe-motion.md) is the immediate control, not a guarantee for unbounded moves. No all-time or full-class separation, deterministic theorem credit, or ICML result.
