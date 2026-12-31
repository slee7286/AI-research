# A constant blind intensity is optimal in the estimation phase

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/315c11e8a6c43f9d3249a065d3181dbbbbf0bca0/research/experiments/paid-feedback-quantifier-bridge.md) · [Integrator review](../experiments/paid-feedback-quantifier-bridge.md#review-reward-blind-rl) · Written level 2 only for the supported claims. Hermes gpt-6.3-astra derived the inverse decoder and cell inequalities. The AI integrator independently reconstructed the critical steps, compared primary texts, wrote and ran a different rational certificate and edited the evidence. Human verification pending. No priority claim.

No. In the entire registered estimation phase the infimum mean equals the least feasible constant intensity. In fact a nonconstant revealed intensity with that same mean is infeasible. This is a written proof with a finite rational inequality certificate, not formal or human verification.

Take any fixed integer m≥0 and any fixed 0<ε<1/8 with known-route minimax failure R_m(ε)>δ=1/10. Put c=4ε. Given a constant λ≥0, let N=Bin(m,1/2)+Poi(λ) independently, and W the sum of N independent signs of mean t given N. Define

    A_λ(t) = Pr_t(W<0) + Pr_t(W=0)/2.

Then both prices equal the unique positive solution λ* of A_λ(c)=δ. At λ* a single randomized rule returning a mixed action has failure ≤δ for every signed contrast. The result does not identify the minimax risk at every intensity. By the existing phase reduction, λ* is the leading coefficient of D ln D for the minimum hard blind list. The proof below concerns the price, not the R_m=δ regime.

## Derivation and primary comparisons

Source line numbers and local edition names in this edited researcher derivation refer to the registered packet, not to later drafts.

1. Control and common lower bound. K=D, one good route I opens with probability 1/2 and all others with 1/ln D. A root chooses route and column; a blank consumes the episode, and on opening the chosen column admits two actions with arbitrary Bernoulli means independent of route. Fresh transitions; only success in column j pays. Nature fixes I, table and j before randomness. A jointly randomized hard blind list may react within each episode only. After disclosure all data can be used and m paid slots may be adaptive. The guarantee is ≥9/10 probability of fresh expected loss ≤ε separately for every triple, not simultaneous across tasks.

   Use research/proofs/disclosure-phases.md:12–18,28–44 for the reduction and hard-cap theorem. Fair terminal actions, encoding 2Y−1 on action one and its negative on action two, produce mean θ=μ_j1−μ_j2; complementary means (1±θ)/2 reverse this simulation. Thus the paid observations can be taken as m iid symbols with probabilities 1/2,(1+θ)/4,(1−θ)/4 for blank,+,−. Independent exogenous Λ≥0 of finite mean is revealed and supplies Poi(Λ) extra iid signs independently of the word given Λ. Both competitors may randomize x∈[0,1], the probability of deploying action one. Failure is [θ⁺(1−x)+(−θ)⁺x]/2>ε. The inherited reduction uses Poisson bins of intensity minus log nonopening probability for the converse; strict slack, independent thinning and a pre-play overflow check for the upper. It does not require attaining the limiting coefficient at finite D.

   For each common t∈(c,1), the good x intervals for ±t are disjoint. Under the equal prior, conditional on the ancillary information including Λ and all counts, the likelihood ratio is ((1+t)/(1−t))^W. The supremum of unconditional failure is at least the unconditional average for these two contrasts, hence ≥E A_Λ(t). Take t↓c only on this bound, by bounded convergence. Testing at c directly is invalid: x=1/2 then serves both. In particular no adversary here observes Λ before choosing θ.

   Write g(z)=((1+z)/2)^m exp(λ(z−1)), the pgf of N for a constant intensity. With r_t=√(1−t²), v=r_t cos u and brackets denoting uniform averaging over u∈[0,π],

       A_λ(t) = (t/2) ⟨g(v)/(1−v)⟩.                                      (1)

   Indeed the fixed-count half-error T_n falls by t Pr_t(W=0|n)/2 on adding a sign (odd counts have cancelling ±1 contributions). The tie mass is ⟨v^n⟩ by the cosine moments, and T_n→0 by variance. Sum the geometric series; absolute domination by 1/(1−r_t) permits averaging over all counts. This is the argument of research/proofs/exposure-threshold.md:30–41 with arbitrary m including zero. At c, (1) is strictly decreasing and strictly convex in λ, continuous and tending to zero. Hence every feasible law has

       δ ≥ E A_Λ(c) ≥ A_{EΛ}(c),

   strictly in the second inequality for a nonconstant Λ. No Jensen step on minimax risk is used. What needs proof is attainment at the crossing against all other contrasts.

2. Fix any constant λ≥0 and c∈(0,1/2) with A_λ(c)=δ, and suppress λ. Let μ=m/2+λ, L=μc², r=r_c. We will use

       1.30 < L < 1.67.                                                  (2)

   In (1) substitute tan(u/2)=c tan(πx/2)/(1+r), 0≤x≤1. Then 1−v=c²/H, H=1+r cos(πx), and A(c)=(1/2)∫₀¹ g(1−c²/H) dx. For d=c²/H, the bounds −z/(1−z)≤log(1−z)≤−z at z=d/2 give

       exp(−L/(H−c²/2)) ≤ g(1−d) ≤ exp(−L/H).

   The lower bound at 1.30 integrates with the half factor to >.108; the upper at 1.67 to <.0992. See step 9 for exact enclosures. This proves (2), in particular μ>5.2. No normal approximation is used.

3. The rule. Add an independent U uniform on [−1/2,1/2] to W. Let G(t,z)=Pr_t(W+U<z) and q(t) its lower δ-quantile in z. Then q(c)=0. On [c/2,c] the quantile is finite, continuous, strictly increasing and piecewise smooth, as justified below. For 0≤y≤1 define

       Z(y)=−q(c/(1+y)),

   extend Z oddly to [−1,1], and return x=(1+Z^{-1}(W+U))/2, saturating the inverse at ±1 beyond its range. This curve is computed from the known experiment, not the unknown contrast. By reflection it suffices to check θ=t≥0. All choices succeed for t≤c/2. For c/2<t≤1 failure is exactly W+U<Z(1−c/t). Thus for c/2<t≤c the failure is δ by definition. On the other side we must prove

       G(t₊,Z(y)) ≤ δ,    t₊=c/(1−y),   t₋=c/(1+y),   0≤y≤1−c.             (3)

   The issue is whether the same cutoffs work on reflection. Mere optimal testing at each separated pair would not construct such a rule.

4. Motion of a probability cutoff. For 0<t<1 let p=(1+t)/2, a_t=√((1+t)/(1−t)), and P_j,D_j be the Laurent coefficients at j of g(pz+(1−p)/z), g′(pz+(1−p)/z), respectively. D is not a probability normalization. For z₀=j−1/2+f, 0<f<1, G equals Pr(W<j)+fP_j. The velocity at fixed probability is

       V_j(t,f)=−G_t/G_z=[D_j+(1−f)D_{j−1}+f D_{j+1}]/(2P_j).             (4)

   Differentiate the pgf by multiplying g′ by (z−1/z)/2 and sum through the cutoff. Use one-sided velocities at cell ends. The distribution is contiguous (all integers if λ>0, otherwise −m,…,m); at every interior probability the density in its cell and the velocity are positive. Indeed D has the λP contribution or the (m/2) times m−1 word contribution. This proves the quantile properties in step 3 by inversion, with finitely many cell crossings on that compact interval. For fixed λ the count pgf has all exponential moments: differentiating n-sign laws in total absolute mass costs at most n for one derivative and n(n−1) for two, by the product rule. Power series below with polynomial factors converge locally absolutely. These differentiations are never applied to an arbitrary mixing law.

   Remove the tilt by writing P_j=a_t^j S_j, D_j=a_t^j D̃_j, so S,D̃ are symmetric coefficients of g,g′ evaluated at r_t(z+1/z)/2. Each is unimodal about zero: symmetric lazy steps with weights proportional to (r_t/2,1,r_t/2) and symmetric Poisson differences are convoluted, and g′ is a positive combination of the m and m−1 cases. Symmetric unimodality is preserved by convolution (decompose into centered integer uniforms); approximate the Poisson factor by powers of symmetric lazy steps. Omit the m−1 term when m=0.

5. Three comparisons without truncating N. For k≥0 with P_k>0 put H_k=D̃_k/S_k. With b_n=n! Pr(N=n), let J have weights proportional to

       b_{k+2j} (r_t/2)^{k+2j} / [j!(j+k)!],   j≥0.

   This is the number of minus signs conditional on W=k. Coefficient extraction gives

       H_k=E[b_{k+2J+1}/b_{k+2J}],
       D̃_{k−1}/S_k=2(k+EJ)/r_t,      D̃_{k+1}/S_k=2EJ/r_t.                (5)

   As t increases, H_k and EJ/r_t² are nondecreasing; so is X_k=2(k+EJ)/r_t for k≥1. Here are details, including the parity issue.

   (a) b is log concave with no gaps. It starts as a geometric sequence times a constant for the Poisson part (point mass at zero allowed). Adding a fair Bernoulli replaces b_n, up to scale, by b_n+n b_{n−1}. The adjacent log-concavity difference expands as the old difference plus (n−1)(b_n b_{n−1}−b_{n−2}b_{n+1}) + n² b_{n−1}²−(n²−1)b_{n−2}b_n, nonnegative with negative indices zero. Thus the ratio inside H_k decreases with j, while the law of J shifts down as t increases by its geometric tilt.

   (b) Write ρ=r_t². Then dEJ/d log ρ=Var J. The weights w_j of J have (j+1)w_{j+1}/w_j nonincreasing, since the ratio is ρ b_{k+2j+2}/[4(j+k+1)b_{k+2j}]. Its covariance with J is Var J−EJ≤0. This gives the assertion for EJ/ρ.

   (c) For k≥1 take two independent copies of J and condition on sum l. Without the b factors the first copy has weights binom(l+k,j) binom(l+k,l−j), a hypergeometric count from l draws among two groups of l+k. Its variance is l(l+2k)/[4(2l+2k−1)] by pairwise sampling indicators. The omitted factor b_{k+2j} b_{k+2(l−j)} is symmetric and nonincreasing in |j−l/2| by log concavity. Restoring it can only lower that variance, by opposite ordering with the squared deviation. The displayed variance is ≤(l+2k)/8 for k≥1. Since Var J is half the mean squared difference of the copies, it is twice the mean conditional variance, hence ≤(EJ+k)/2. Differentiating (k+EJ)/√ρ proves the assertion for X_k. This last bound was not assumed for k=0.

6. Central cell. Write h(t)=P_0 and s(t)=−A′(t)/h(t)=V_0(t,1/2). Formulae (4)–(5) give s=H_0/2+EJ/r_t², nondecreasing by step 5. Also h is nonincreasing by the even tie formula. We have s(t)≤μ/r_t: the λP term in D contributes at most λ(1+1/r_t)/2 by S_1≤S_0. For m>0 let R₁ be the ratio of tilted-removed coefficients at 1 and 0 for the m−1 word with the same Poisson part. Then 0≤R₁≤1 and the other contribution is (m/2)(1+R₁/r_t)/(1+r_t R₁)≤m/(2r_t), by convolving back the missing lazy step.

   While 0≤Z≤1/2,

       Z=[A(t₋)−A(c)]/h(t₋) ≤ s(c)(c−t₋)
          ≤ s(c)(t₊−c) ≤ [A(c)−A(t₊)]/h(t₊).

   The outer inequalities integrate s(t)h(t). Thus (3) holds in this cell, and at its exit 1/2≤(μ/r)c y/(1+y). Consequently throughout later cells

       y ≥ c r/(2L−cr).                                                   (6)

7. Outer cells: locating and bounding the relevant ratio. Suppose Z=k−1/2+f with k≥1 and 0<f<1. All quantities in this paragraph refer to t=t₋. Since G(t,−Z)=δ, Pr_t(W≤−k)≥δ. The exponential moment at −1 and log(1+x)≤x give

       k/μ ≤ cosh(1)−1−t sinh(1)+ln(10)/μ
           ≤ .544−.58c+2.31c²/1.30 < .70

   by convexity and endpoint checks. In particular D̃_k>0 even for finite support. Put B=D̃_{k−1}/D̃_k. We need B≤3 and, for k=1, the stronger

       B ≤ b+√(1+b²) < 1.28,       b=c²/[r(L−c²/2)].                       (7)

   To see this, tilt each symmetric component of D̃ additionally by exp(hj), h≥0. With l=m or m−1 its mean is

       r_t sinh(h) [λ + l/(1+r_t cosh(h))].                              (8)

   If each present mean is ≥k then B≤exp(h). Indeed each tilted lazy step is a sum of two Bernoullis minus one: its shifted quadratic has nonpositive real roots since r_t≤1. Approximate the two Poisson variables by binomials, writing negative Bernoullis as shifted Bernoullis. For a shifted sum with masses f_j and mean M, f_{k−1}>f_k in the support implies M≤k: deleting any Bernoulli i leaves log-concave masses f^{−i} with f^{−i}_{k−1}≥f^{−i}_k (the adjacent ratio of the convolution lies between the two adjacent ratios of the deletion). Log concavity follows by induction convolving with a Bernoulli, expanding the adjacent difference; the mixed term is a positive multiple of f_j f_{j−1}−f_{j−2}f_{j+1} for the old masses. Now (k−M)f_k=Σ_i p_i(1−p_i)(f^{−i}_{k−1}−f^{−i}_k) by conditioning on bit i. This proves the needed ordering for M>k; use a slightly larger tilt, take binomial limits and then decrease the tilt to include equality. Summing the unnormalized ordered components gives the assertion for D̃.

   At h=ln 3, (8) is at least (μ−1/2)·.866·(4/3)·2/(1+5/3)>.70μ. For k=1 set sinh(h)=1/[r_t(μ−1/2)]. Since (μ−1/2)t≥(L−c²/2)/(2c)>1, r_t cosh(h)≤1 and (8) is ≥1. Replacing r_t by the smaller r in the upper bound on sinh(h) proves (7).

   Finally H_1≤λ+m≤2μ by the blank contribution to P_1. In the cell centered at −1, (4) is at most H_1(1+a_t B)/2≤3.22μ, since D̃_0≥D̃_2 and a_t≤√3. From c down to t₋, reaching the cell centered at −2 or beyond therefore requires a contrast change at least r/(2μ)+1/(3.22μ): half a central cell by step 6 and a full next cell by this velocity bound. In particular

       k≥2  ⇒  y/(1+y) ≥ c(r/2+1/3.22)/L  ⇒  y≥.44c.                   (9)

8. Reflected cutoff comparison. In (3) we need V_k(t₊,f) times h_y=((1+y)/(1−y))² to dominate V_{−k}(t₋,1−f). Indeed Z′=c V_{−k}(t₋,1−f)/(1+y)², whereas t₊′=c/(1−y)². Then the left side of (3) has nonpositive derivative. Compare the two affine velocities at the endpoints in f, using t₊<1.

   At f=1, twice the positive velocity is H_k(t₊)+2E₊J/(1−t₊); twice the negative one is H_k(t₋)+2E₋J/(1+t₋). The former dominates even before multiplication, by step 5(a,b), factoring out EJ/r_t². At f=0 the respective doubled expressions are H_k(t₊)+X_k(t₊)/a_{t₊} and H_k(t₋)+a_{t₋}X_k(t₋). By step 5(a,c) and X_k(t₋)/H_k(t₋)=B, it suffices to show

       h_y(1+B u) > 1+B a,   u=√((1−y−c)/(1−y+c)),   a=√((1+y+c)/(1+y−c)). (10)

   Step 9 certifies (10). Thus (3) continues to hold across all cells by continuity. Only finitely many are traversed since q on [c/2,c] is bounded. At t₊=1 pass by continuity of the jittered CDF (condition on the count, use bounded convergence). This finishes the uniform risk certificate, including the unbounded Poisson support.

9. Interval certificate (independent integrator version, Python standard library, assertions on). For (2), enclose r in four rectangles spanning [.864,1]. On 320 equal x intervals bound r cos(πx) by monotonicity in x and both r endpoints. Use the lower H minus the largest c²/2 for the lower integrand (zero if nonpositive), the upper H for the upper integrand. The bounds 3.141592 < π < 3.141593 follow by bracketing each arctangent in 16 atan(1/5) − 4 atan(1/239) by its eight and nine term alternating sums. At i<320 even the enlarged angle is below π. Use degree 22 and 24 cosine bounds and Taylor degrees 63 and 64 directly for exp(−s), with remainder of the next sign. Beyond s=10 use [0,1/20000]. All rounding in inequalities is outward; floats only display diagnostics.

   For (10) the worst B is the largest since (1+Ba)/(1+Bu) increases. For y≤.22 the ratio of left to right increases in y at fixed B,c: the log derivative of h_y is ≥4, the negative contribution from u has magnitude ≤c/((1−y)²−c²)<4, and a decreases. For y≥.45 use h_y>1+3√3. For .22≤y≤.45 use c=1/2, B=3, taking the lower h_y, lower u and upper a per interval of width .002. For y≤.22 and y≥.44c use y=.44c, B=3. For y≤.22 and y<.44c only k=1 is possible; use (6) and the upper B in (7). At a reduced y=cd rationalize a−u and cancel c: it suffices that

       d [1−c²(1−d)²] (a+u)(1/B+u) − (1−cd)² > 0.

   The cancellation uses a²−u²=4c/[1−(y−c)²]. For d=.44 use 300 cells in c. For d=r/(2L−cr) bound numerator and denominator separately in 300 by 74 cells. The lower a uses smaller c and larger y; the lower u uses larger c and larger y. The middle y range uses 115 cells. Square roots round down on a grid of spacing 10^(−10), with one grid step added for upper bounds. The three minimum lower bounds are positive, respectively above .043, .008 and .23. The scale tests give more than .108 and less than .0992, respectively. All comparisons cover cells, not just points.

```python
from fractions import Fraction as Q
from math import factorial,isqrt
D=10**10
def floor(x):return Q(int(x*D//1),D)
def root(x):return Q(isqrt(int(x*D*D)),D)
def cos(x,j):return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(j+1))
def expneg(x,b):
    if x>=10:return Q(0) if not b else Q(1,20000)
    z=Q(1)
    for k in range(64 if b else 63,0,-1):z=1-x*z/k
    return -floor(-z) if b else max(0,floor(z))
assert sum(Q(10**k,factorial(k)) for k in range(30))>20000
n=320
u=[(floor(cos(Q('3.141593')*i/n,11)),-floor(-cos(Q('3.141592')*i/n,12))) for i in range(n)]+[(-1,-1)]
for j in range(4):
    r,s=Q(864+34*j,1000),Q(898+34*j,1000);lo=hi=0
    for i in range(n):
        a=1+min(v*u[i+1][0] for v in [r,s])-(1-r*r)/2
        z=1+max(v*u[i][1] for v in [r,s])
        if a>0:lo+=expneg(Q(13,10)/a,False)
        hi+=expneg(Q(167,100)/z,True)
    print('scale',r,s,float(lo/(2*n)),float(hi/(2*n)));assert lo>Q(108,1000)*2*n and hi<Q(992,10000)*2*n
# Cancel c; use a lower bound on a at smallest c, largest y. Check coarser mesh independently.
def low(c,C,d,D1,b):
    y=c*d;Y=C*D1
    a=root(1+2*c/(1+Y-c));u=root(1-2*C/(1-Y+C))
    return d*(1-C**2*(1-d)**2)*(a+u)*(1/b+u)-(1-y)**2
m1=m2=m3=1
for j in range(300):
    c=Q(j,600);C=Q(j+1,600);r=root(1-C*C);R=root(1-c*c)+Q(1,D)
    m1=min(m1,low(c,C,Q(11,25),Q(11,25),Q(3)))
    for k in range(260,334):
        z=Q(k,200);Z=Q(k+1,200);v=C**2/(r*(z-C*C/2));b=v+root(1+v*v)+Q(1,D)
        m2=min(m2,low(c,C,r/(2*Z-c*r),R/(2*z-C*R),b))
for j in range(110,225):
    y=Q(j,500);Y=y+Q(1,500);m3=min(m3,((1+y)/(1-y))**2*(1+3*root(1-1/(Q(3,2)-Y)))-1-3*(root(1+1/(Q(1,2)+y))+Q(1,D)))
print(float(m1),float(m2),float(m3));assert min(m1,m2,m3)>0
```

10. Existence and conclusion. If A_0(c)≤δ, continuity from A_0(0)=1/2 gives some 0<c′≤c with A_0(c′)=δ. Steps 2–9 applied at λ=0,c′ would give R_m(ε)≤δ by nesting, contrary to the phase hypothesis. Thus A_0(c)>δ, and (1) gives a unique positive crossing. Step 1 excludes every smaller mean and every nonconstant law at that mean λ*. Steps 2–9 make the constant feasible. This proves equality of the two prices, without optimizing separately after seeing a contrast or a count.

Primary controls and access (31 December 2026). Checked the registered bytes and SHA256 twice (sha256sum and openssl dgst), PDF pages via local extraction and separately Poppler layout, with raster glyph checks for the dropped infinity and δ in the second control. Both are repeats of research/experiments/square-oracle-multiplier-audit.md:256, not mathematical premises.

- Ridel & Cohen, Improved Bounds for Reward-Agnostic and Reward-Free Exploration, ICML 2026 PMLR 306, https://proceedings.mlr.press/v306/ridel26a.html, data/sources/ridel.pdf, 607353 bytes, 49c37dd0b1b698e0bcd4dc7752249787b9e0b9618e3ad1bdc1f9cc660779758b. Page 4 setting and Algorithm 1 lines 2–6, Algorithm 2 lines 3–9, pp.7–8 Algorithms 3–4 and Theorem 5.1: online exploration can use earlier trajectories, then no further interaction after reward disclosure. The guarantee for a reward from a polynomial-size class uses the estimated kernel and offline planning. B.2 p.20 splits significant and nonsignificant contributions using B.10 and 4.2. It does not compare these two prices; the special two-decision comparison does not imply their tabular bound.
- Jamieson, Haas & Recht, The Power of Adaptivity in Identifying Statistical Alternatives, NIPS 2016, https://papers.nips.cc/paper/6072-the-power-of-adaptivity-in-identifying-statistical-alternatives.pdf, data/sources/heavy-coin-6072.pdf, 464736 bytes, 4e0377564df4ee564d8784f6ebf90b22886e4860f2dba3ba62648e5fa12a47ea. Page 3 Algorithm 1 and Definition 2, pp.5–6 §3.2 P2, Claim 1 and Theorem 2: equal blocks per source in the reduction, P₀(N<∞)≤δ and probability ≥1−δ of encountering a heavy source under the alternative. Our learner must return even without an identifiable heavy source under a hypothetical null. No such stopping constraint, no converse implication. Page 4 refers proofs to an appendix absent from the nine-page packet; no theorem proof borrowed.

## Additional checks on the derivation

A separate way to audit (4) is to fix the count and differentiate one sign at a time. At the strict cut W<j, flipping one sign from minus to plus changes the event exactly when the other signs sum to j−1 or j. Multiply those masses by n/2 and average over n. The weights n Pr(N=n) on n−1 remaining signs generate g′, giving the left edge of (4); shifting the cut by one gives the other edge. This checks the direction and the two indices without a Laurent derivative. For the reflection, increasing y lowers t₋; the negative quantile moves left, so its negative moves right. The positive cut is safe precisely when it moves no faster than the constant-probability cut at t₊. In particular f=0 on the right corresponds to f=1 on the left, not f=0. In the lower bound the ancillary data have identical laws at both signed alternatives even with heavy-tailed Λ, so summing the smaller joint likelihood before passing to the limit gives the same unconditional bound.

## Integrator check and boundary

I checked the likelihood on strict pairs first: at the boundary itself a half mixture serves both. The integrated exponential has positive second derivative on a positive-measure set, so Jensen is strict for nonconstant intensity, with no derivative of the mixing law. Differentiating the fixed-count generating law shifts the two adjacent coefficients with opposite signs. Pairing two conditional minus counts at fixed sum gives a hypergeometric variance upper bound by symmetric reweighting, sufficient for the velocity comparison only for k at least one. The central cell needs its separate monotonicity. I checked the tilt ordering by conditioning on one deleted Bernoulli, and rationalized a²−u² as 4c divided by 1−(y−c)². I replaced the finite bounds with an independent rational mesh and direct exponential series in the proof record. A single inverse quantile map works on both signs including saturation, without choosing the contrast after seeing exposure.

Fixed parameters and confidence, strict phase only. No solution of the boundary case or general MDP tradeoff. Finite rational checks are part of the proof, not formal verification.

An invalid derivative or interval sign, failure of the common decoder at a legal contrast, or a feasible lower-mean law reopens the crossing proof.
