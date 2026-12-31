# A fixed IID law can select shocks at the boundary

[Decision and sources](../experiments/colt-square-counter-dependency-cut.md#review-last-iterate-sgd) · 31 December 2026 · Level 2. File locations and PDF pins refer to registration `e32cba828a8fc6606347ffaaae3b343edf147df8`.

Fix the profile and the deterministic steps before choosing the instance. Under the registered control there is even a fixed IID convex sample-loss oracle for which the actual gaps are bounded away from zero infinitely often almost surely. The law and the measurable selection are fixed before the first draw. The event is for that pair, not simultaneous over schedules.

More precisely, let D=[0,1]², x₁=(1,0), xₖ₊₁=Π_D(xₖ−aₖG(xₖ,Wₖ)), Δₖ=f(xₖ)−min_D f. Let L be positive, finite, nondecreasing, Lₙ/n eventually nonincreasing to zero, ∑1/(nLₙ)=∞, Bₙ=(Lₙ/n)^(1/4). For every sequence of finite aₖ≥0 with ∑aₖ²=∞ there is one such instance with P(limsup Δₙ/Bₙ=∞)=1. Each sample is globally convex and integrable at every fixed input, f is its globally convex 1-Lipschitz expectation, and the mean of the selected sample subgradient supports f globally. The raw second moment is at most 2 at every query in D, including points never reached. The proof also handles the manuscript's larger infinite-energy branch ∑(aₖ/Bₖ)²=∞, where only the normalized conclusion is asserted. Neither branch needs the mass assumption once its energy condition holds.

The distinction is between a fixed distribution of functions and a fixed distribution of returned slopes. At a boundary kink a single sample can offer many legal slopes. A deterministic first coordinate lets a fixed rule select a different rare atom at different queries without any time, history or step argument.

## Argument

### A. Exact one-step test, separate partial evidence

1. Set rₖ=aₖ/Bₖ, N(u)=#{k:rₖ≥u} for u>0 and Q=sup_{u>0} u²N(u), allowing infinity. For IID scalar linear losses Gy with EG=1 and EG²≤2, define a shock as the displacement aₖ(−Gₖ)₊ available even from y=0, capped at 1. There is one law making the normalized shock limsup infinite almost surely iff Q=∞. In fact if Q<∞ the normalized shocks tend to zero almost surely for every such law. Using Bₖ₊₁ instead of Bₖ changes neither verdict: eventually 1≤Bₖ/Bₖ₊₁≤((k+1)/k)^(1/4), and 1/Bₖ₊₁→∞. A shock lower-bounds the next gap for this linear objective from any feasible state; the converse concerns shocks only, not gaps built up over many steps.

2. For a fixed law let Y=(−G)₊. For b>0, ∑ₖ P(rₖYₖ≥b)=E[N(b/Y)] by nonnegative summation, with zero contribution at Y=0. This is the exact fixed-law tail test: for infinite limsup these sums must diverge for every positive integer b, and that suffices by independence and a countable intersection (eventual clipping level exceeds each fixed b). For Q finite the sum is at most Q EY²/b². Apply the first Borel–Cantelli lemma at b=1/j. In fact this exclusion works with the norm of any fixed square-integrable additive vector.

3. If Q=∞, choose 0<uⱼ≤1 with uⱼ²N(uⱼ)≥2ʲ(j+1)² for each j≥1. This restriction costs nothing: if N(1) is finite, the finitely many rₖ≥1 are bounded, and otherwise u=1 suffices. Put dⱼ=1+j/uⱼ. Give G=1±dⱼ mass 2^(−j)/(2dⱼ²) per sign and put the remaining mass at 1. Mark labels may be retained even if values coincide. Symmetry gives EG=1 and EG²=2. For every integer b≥1, the probability sum is at least ∑_{j≥b} 2^(−j)N(uⱼ)/(2dⱼ²)=∞ since dⱼ≤(j+1)/uⱼ. This uses a single distribution for all multipliers. Zero steps contribute nothing.

4. Critical checks. For L=1 and aₖ=k^(−1/2), Q=∞ by testing u=n^(−1/4) on the first n indices. In contrast the manuscript's reciprocal aₖ=1/(kBₖ) gives rₖ²=1/(kLₖ), divergent sum but Q≤1/L₁. Its raw square sum is finite, so it is not a counterexample under the literal registration. Even with raw divergence the obstruction is real: set aₙ=Bₙ/√n, hence Q=1. To realize both divergences, start at integers p=c=1. Let q=p·4^c, p'=q·4^q; put Lₙ=c on [p,q), Lₙ=cn/q on [q,p'), then restart with (p,c)=(p',c·4^q). The values match at the joins. L is nondecreasing; Lₙ/n is nonincreasing and falls by a factor 4^c per cycle. By harmonic integral comparison each first interval contributes ≥log 4 to ∑1/(nLₙ); each second contributes ≥√(c/q) log(p'/q)=√(cq) log 4 to ∑aₙ². Thus even on a registered pair no fixed finite-variance additive slope supplies recurrent single-step shocks of any fixed positive normalized size. This does not give an upper rate.

### B. Full witness by query dependence

1. If the steps are unbounded, infinitely many are ≥2. Take IID linear losses Gy with G equally likely −1/2 or 1. The mean slope is 1/4 and the raw moment 5/8. Negative draws at those indices recur almost surely and project to y=1, giving gap 1/4. Hence suppose A=sup aₖ<∞. Raw divergence implies ∑aₖ=∞. If considering normalized energy only and S=∑aₖ<∞, the degenerate linear loss t/(2+2S) keeps the first coordinate above 1/2 forever, settling that case directly (compare square-proof.md:33).

2. Fix λ=1/[2(1+A)], H(t)=λ∫₀ᵗ min(1,max(0,s)) ds. Define a single IID mark law by P(W=w)=1/(4w²) for w=2ʲ, j≥1, and P(W=0)=11/12. The nonzero mass is 1/12, EW=1/4 and EW²=∞. Use the sample loss on all of R²

   ℓ_W(t,y)=H(t)+y/2+W(−y)₊+(W−1/4).

   The centered constant is optional; it makes marks distinguishable even by the restricted sample functions. These are finite convex functions with integrable absolute values at each point, even integrable suprema of absolute values on compact sets. Their mean f=H(t)+y/2+(−y)₊/4 has horizontal slopes in [0,λ] and vertical slopes between 1/4 and 1/2, so its global Euclidean Lipschitz constant is ≤√(λ²+1/4)≤1. On D the minimum is zero at the origin and Δ≥y/2.

3. Choose deterministic desired heights hₖ>0. Under raw divergence simply use hₖ=1. For each aₖ>0 let wₖ be the smallest power of two ≥2 with aₖ(wₖ−1/2)≥hₖ. It satisfies wₖ≤4 max(1,hₖ/aₖ). Consequently the potential match probability pₖ=1/(4wₖ²) is ≥min(1,(aₖ/hₖ)²)/64. Set pₖ=0 at zero steps. For hₖ=1 the sum diverges, since truncation at 1 preserves divergence.

   To check the normalized convention of square-proof.md:27 instead, let vₖ=min(1,rₖ²). If ∑vₖ=∞, partition the indices successively into finite consecutive blocks j≥1, ending each at the first point where its v-sum reaches j². Set hₖ=jBₖ there. Then min(1,(aₖ/hₖ)²)≥vₖ/j², so ∑pₖ=∞ also in this convention. This choice requires no run data.

4. Before draws form t₁=1, tₖ₊₁=(1−λaₖ)tₖ. These are positive and strictly decrease at every positive step. In particular the tₖ indexed by positive steps are all distinct, even with intervening runs of zeros. Fix a Borel function w(t) by w(tₖ)=wₖ at those countably many points and w(t)=2 elsewhere. It has no step argument. A repeated query at a zero step has exactly the same rule; its draw cannot change the iterate.

5. Return horizontal component H′(t) and vertical component

   g(t,y,W)=1/2 for y>0; 1/2−W for y<0; 1/2−W·1{W=w(t)} for y=0.

   This fixed jointly measurable map selects a global sample subgradient: at the kink both endpoints of [1/2−W,1/2] are legal. Its mean supports f globally, either by integrating the supporting inequality or by observing that at y=0 the mean is 1/2−1/(4w(t)) in [1/4,1/2]. On every feasible query with y>0 the vertical square is 1/4; at y=0 the expected square is 1/4+(w²−w)/(4w²)=1/2−1/(4w). Adding H′(t)² gives at most 3/4. Fresh independent marks turn these pointwise bounds into conditional ones. Horizontal projection never changes the tentative horizontal coordinate, so the actual first coordinate is exactly tₖ for every sample path. The lookup is a function of the query, not a counter advanced by the oracle.

6. Call a positive-step match Wₖ=wₖ an opportunity, and an opportunity with yₖ=0 a hit. Opportunities are independent with divergent probability sum; hence infinitely many occur almost surely. Hits need not be independent. At a hit, yₖ₊₁≥min(1,hₖ). On every non-hit, yₖ₊₁=max(0,yₖ−aₖ/2), including zero steps and matches above the face. If there were only finitely many hits, ∑aₖ=∞ would force return to zero in finite time after the last one, and the next opportunity would be a hit. Thus there are infinitely many hits on that same event. In the raw case Δₖ₊₁≥1/2 there. With the normalized block heights, Δₖ₊₁/Bₖ₊₁≥min(1/Bₖ₊₁,j)/2 eventually at hits since Bₖ≥Bₖ₊₁. Both lower bounds give the required infinite limsup. No law is reselected after observing a trajectory.

## Attribution and limits

Ou, Paudice and Wang (2611.24151v1, App. E (E.3)–(E.6), (E.11)) calibrate conditional shocks to a step. This replaces that mechanism in the divergent-energy branch by a fixed sample law and query selection. It is not a second proof of a feedback separation.

Independent reconstruction. Checked that only positive steps require distinct clock labels. The selected feasible second moment is bounded despite infinite second moment of the sample slope envelope. Independent opportunities recur; hits are not independent, but after a last hit the vertical coordinate would return to zero and force another. The weak-square counting test rules out an additive single-jump proof for every pair.

Exact real state can encode the schedule. We do not impose a common square-integrable envelope or the same moment bound outside the square. No common witness for all schedules, feedback result or finite normalized-energy converse follows.

Hermes (gpt-6.3-astra) assisted in deriving, challenging and drafting the argument. An AI integrator reconstructed the proof, checked primary passages and revised scope and attribution. These are informal checks, not external, human, formal or priority verification.
