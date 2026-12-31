# One fewer targeted episode changes the scale

31 December 2026 · Written level 2 · [Trial, editions and review](../experiments/paid-destination-tail-transfer.md#review-reward-blind-rl). References to earlier files are at `6deae39cd6dc5d8438d0af5d2b6f1d335fc1f225`. Hermes gpt-6.3-astra developed the sign experiment, mixed-exposure bound, attaining policy and calibration. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending.

## Statement

In the registered two-decision model, let B_D(51) be the minimum hard length of a jointly randomized blind list. Then

    lim B_D(51)/(D ln D) = λ* ,       0.287201 < λ* < 0.287202.

Here λ* is exactly the infimum in the question. More explicitly, write N = Bin(51,1/2) + Poi(λ) independently, W the sum of N independent signs of mean t given N, and

    T_n(t) = Pr_t(W<0 | N=n) + Pr_t(W=0 | N=n)/2,
    A_λ(t) = E T_N(t),   F(λ) = A_λ(1/4).

λ* is the unique root F(λ*) = 1/10. For the known-route minimax failure R(λ), we have R(λ)>1/10 below this root, equality there, and R(λ)<1/10 above it. This does not require R=F at every intensity. The binding two-point lower bound is a limit from gaps strictly larger than 1/4. A calibrated randomized mixture attains the crossing against the whole table class. Uneven exposure cannot lower this coefficient, even granting perfect route information for inference.

Quantifiers: integer D→∞, D tasks and D routes; a=1/2 on one unknown I and b=1/ln D elsewhere. Each root (i,k) yields a blank or observed k, then on reaching k a choice of u∈{1,2} and observed Bernoulli state with mean μ_ku, independent of i. Fresh transitions given choices. Only success at j pays. One learner per D must work separately for every (I,μ,j) fixed before randomness, μ∈[0,1]^(D×2). Blind policies can react inside an episode but not to other blind trajectories. All data may be reused after j is revealed; exactly 51 targeted episodes, including blanks. Success means the returned policy's fresh expected loss is ≤1/16 with probability ≥9/10 over learning. No simultaneous-task, pure-output, expected-cap or general-MDP assertion.

## Derivation

1. The [52-episode control](fixed-rescue-price.md) prices discovery on a smaller scale. Here the event of blind contact cannot be thrown away.

1. Reduction, including arbitrary deployed policies. On a reach of j take a fresh fair action and use Z=2Y−1 for u=1, its negative for u=2. This is a sign with mean θ=μ_j1−μ_j2 even at unequal baselines. On (I,j) the loss at action-1 mass x is

       ℓ(θ,x) = [θ⁺(1−x)+(−θ)⁺x]/2.

   Conversely set the pair at j to ((1+θ)/2,(1−θ)/2) and all other entries to 1/2. For either chosen action a sign with mean θ simulates its Y by inverting the transformation. For any output integrate its deployment randomness, and let z_u be the probability mass aimed at j and using u if forced open, summed over routes. Value is at most a Σ_u μ_ju z_u. Move these masses to (I,j) and complete unused mass to action 2. This cannot decrease value and gives x=z_1, extractable without θ. Moreover if at most half the root mass uses I, loss on this subclass is at least (a−b)max_u μ_ju/2 ≥3/32 for b≤1/8. Thus real success implies both route decoding by largest mass and terminal success. We will relax the former in the converse, not multiply two marginal guarantees. This rederives fixed-rescue-price.md:33–51 and logarithmic-rescue.md:22–26.

2. Testing with the correct boundary. The known-route observations are 51 iid blank,+,− symbols of probabilities 1/2,(1+θ)/4,(1−θ)/4 and an independent Poisson count of additional iid signs, count independent of θ. Given any sign count n and the ancillary gate information, the equal-prior likelihood ratio for ±t, 1/4<t<1, is ((1+t)/(1−t))^W. The successful x intervals [1−1/(8t),1] and [0,1/(8t)] are disjoint, so any rule's average failure is at least T_n(t) by taking the more likely sign on each word and splitting ties. At exactly 1/4 the intervals touch. First use the strict test, then take t↓1/4 on the lower bound only, by bounded convergence. Thus R(λ)≥F(λ); no continuity of a rule's risk or attainment of a worst parameter is assumed.

3. Curvature that survives exposure mixing. Put h_n(t)=Pr_t(W=0 | N=n). For p=(1+t)/2, h_2j=binom(2j,j)[p(1−p)]^j and odd ties vanish. Adding one sign gives

       T_n(t)−T_{n+1}(t) = t h_n(t)/2.

   For even n only the tie changes; for odd n the changes from ±1 cancel since their mass ratio is p/(1−p). Write r=√(1−t²), v=r cos u and let ⟨·⟩ denote averaging u uniformly on [0,π]. Then h_n=⟨v^n⟩ by the even cosine moments (expand complex exponentials, or integrate by parts). Since T_n→0 for fixed t>0 by the variance bound, summing the identity absolutely yields

       T_n(t) = (t/2) ⟨v^n/(1−v)⟩,
       A_λ(t) = (t/2) ⟨ ((1+v)/2)^51 exp(−λ(1−v))/(1−v) ⟩.

   For 0<t<1 all factors in the second integrand are positive. Thus F is continuous, strictly decreasing and strictly convex, tending to zero. In particular an observed random Poisson intensity Λ independent of the sign parameter, even with its design revealed, costs at least E F(Λ) ≥ F(EΛ) in worst failure: take the same two signs of the parameter before conditioning, then the one-sided limit. This is a common test, not Jensen on an unproved minimax curvature. Step 5 brackets the root.

4. Attaining the limiting test against all gaps. In this step λ=λ*. Write A(t)=A_λ(t), h(t)=E h_N(t), Q(t)=−A′(t) and t₀=1/4. Draw U uniform on [−1/2,1/2] independently, and return

       x = clip_[0,1](1/2+(W+U)/c),       c = Q(t₀)/(2h(t₀)).

   Symmetry reduces to θ=t≥0. All mixtures succeed for t≤1/8. For t>1/8 the exact failure event is W+U<c d(t), d(t)=1/2−1/(8t). Step 5 certifies 53/4<c<107/8. On [0.24,0.26], |c d|<1/2, so only the tie is randomized across the cutoff and failure is G(t)=A(t)+c d(t)h(t). In particular G(t₀)=1/10. We need a maximum there, not just a zero derivative.

   For n≥1 put j=floor((n−1)/2). Differentiating the binomial lower tail for 2j+1 (adjacent terms cancel) and using T_{2j+2}=T_{2j+1} gives

       Q_n(t)=−T_n′(t)=(2j+1) binom(2j,j) [(1−t²)/4]^j / 2,
       Q_0=0,  Q=E Q_N.

   Differentiation on the central interval is justified by the finite count moments (Q_n≤n/2 and its derivative is bounded by a constant times n² there). Q_n/n is nonincreasing for n≥1: from odd to even its numerator is unchanged; from 2k to 2k+1 the ratio of Q_n/n values is 1−t². Under weighting by Q_N, the mean of j is thus at most E[N²]/(2 E N), by j≤N/2 and nonpositive covariance of N with the decreasing weight Q_N/N under the size-biased law. Since Var N≤E N and λ*<0.3, this is <27/2. Consequently

       (log(t² Q(t)))′ = 2/t − 2t E_Q[j]/(1−t²) > 0

   throughout that interval, since 1/0.26²−1>27/2. Here E_Q denotes weighting by Q_N and normalization. As h is positive and nonincreasing, t²Q/h is strictly increasing. In G′=−Q+c h/(8t²)+c d h′ the first two terms sum to zero at t₀, positive to the left and negative to the right; the last term reinforces these signs weakly. This proves the central maximum analytically. The slope 13 from the 52 control would not work at this exact root: its derivative there is −Q+26h<0, hence some smaller t fails the bound.

5. Finite rational certificate for the root, slope and remaining continuum. The calculation is independently reproducible below. All decisions use fractions or integer comparisons. Let α=0.28720, β=0.28721, e=10^−12, η=β−α+e. For K∼Poi(λ), λ≤0.3, both Pr(K>10) and E[K;K>10] are bounded by 0.3^11/10!<e, by the factorial moment bound and the Poisson shift. Use K conditioned on K≤10; for λ=a₀/b₀ its unnormalized weights are a₀^k b₀^(10−k)10!/k!. Convolve with binom(51,h) to weight n=k+h and normalize. At t₀ the conditional positive-count masses are binom(n,u)5^u 3^(n−u)/8^n. Summing the negative tail and half the tie at α,β gives respectively 0.1000000054617344 and 0.09999996218445295 (rounded), on opposite sides even after e. Step 3 now gives α<λ*<β.

   At α the truncated h,Q at t₀ were 0.034621833902641876 and 0.9215247187129474. Couple the Poisson count at λ* to α by adding an independent increment and resampling the α count conditionally only if above 10. The mismatch probability is ≤η. Thus the h error is ≤η and Q error ≤(61/2)η+e/2<31η: use 0≤Q_n≤n/2, charging any excess over 61 to the true Poisson tail. Substituting both adverse endpoints in Q/(2h) gives bounds about 13.30011458 and 13.31675637, strictly inside the interval used in step 4.

   With denominator d₀=4000 take cells [v/d₀,(v+1)/d₀], v=500,…,959 and 1040,…,3999. Under the truncated α law evaluate at the left t (smallest W by common uniforms) and the right cutoff (largest d(t)). Take C=53/4 on the left side and 107/8 on the right, accounting for the sign of d. Given n, sum over u positives with p=(d₀+v)/(2d₀) the binomial expectation of

       clip_[0,1](1/2+C(1/2−d₀/[8(v+1)])−(2u−n)).

   This integrates the jitter and upper bounds every t in the cell, including the safe endpoint 1/8. Restore the true count law at cost η once. All 3420 cells were strictly below 0.0996 before that cost; side maxima at v=959 and 1040 were 0.09953887907253153 and 0.09959489916200323, respectively. The worst including η was bounded by 0.09960489916300323 (display rounded). Thus no asymmetric gap, large gap or arbitrary baseline invalidates the central equality. This is an exact finite inequality check plus the central proof, not a grid estimate of minimax risk.

6. Strict crossing. Below λ* use steps 2–3. At the root steps 4–5 attain the lower bound. For λ>λ*, independently label each extra sign as base with probability λ*/λ, giving independent Poisson blocks of means λ* and λ−λ* by binomial splitting. If the second contains at least 1024 signs, use only its first 1024 and deploy the pure majority action. For |θ|>1/8 its error is at most 1/(1024·(1/8)²)=1/16 by variance; smaller gaps are safe. Otherwise use the base rule with the 51 paid symbols. The switch has positive probability independent of the base, so worst failure is strictly below 1/10. This is a uniform margin for each fixed larger intensity, not a useful finite-D estimate of its size.

7. Converse for arbitrary correlated lists. For a feasible hard cap n draw I,j independently uniform for the proof, and use step 1's complementary table with either fixed sign of t at j. This averages legal fixed triples, not a task selected from the list. Condition on the exogenous policy tape, making blind roots fixed. Write M_j for the number aimed at j and M_Ij for those at (I,j). Grant I, the tape, all blind gates and independent auxiliary coins. With H blind openings at j, give H iid signs and the full independent 51-symbol word, regardless of what is actually used. The sign experiment simulates every blind action and Y, with fair outcomes off j. At each paid choice consume the next symbol, keep an open on I and thin it independently by b/a on a wrong route. Only on retained reaches of j invert the sign for the selected action; elsewhere discard it and supply fair outcomes on reaches. Actions see no latent sign before choosing. This works inductively even with arbitrary rescue, relabeling, sign-dependent discovery and padding. Conditional on the design and gate data the sign count is ancillary; step 2 applies to all the signs, not just those on successful discovery paths. Therefore

       1/10 ≥ E T_{H+Bin(51,1/2)}(1/4),

   where the binomial is independent. This uses the strict pair and then its limit for each D. Knowledge of the route is only granted in the converse.

   Couple the M_Ij good attempts down to b at probability cost ≤(a−b) E M_Ij ≤ (a−b)n/D². Now H conditional on design is Bin(M_j,b); replace it by Poi(b M_j) at cost ≤b² E M_j ≤ b² n/D. Indeed one Bernoulli(b) and Poi(b) differ in total variation by b(1−exp(−b))≤b², and independent couplings add. These are unconditional charges, even for very large random allocations on rare tapes. No discovery event is conditioned upon. By step 3,

       1/10 + (a−b)n/D² + b² n/D ≥ E F(b M_j) ≥ F(n/(D ln D)).

   On any bounded normalized subsequence the error terms vanish. A subsequence separated below λ* is impossible. In particular random intensities or a correlation of favorable exposures with gate recognition cannot buy a smaller leading price.

8. Matching hard policy with shared discovery data. Fix any λ>λ*. Precommit m=ceil(λ ln D) attempts on each (i,i), i=1,…,D, with independent fair actions upon opening. Keep routes with at least ceil(m/4) openings, take the unique passer or a fixed fallback. The good miss costs ≤4/m by variance; the probability of any bad passer is ≤D 2^m b^ceil(m/4)=o(1), since ln ln D diverges. This is a balanced list of length Dm, without another screen. After disclosure keep all blind signs in column j unless j is the guessed route, in which case retain each independently with probability b/a. Spend all 51 paid slots on the guess and j with fresh fair actions, including on fallback. Apply step 6's rule for λ to the retained signs and paid word and deploy its x on that route and j.

   Compare on the same random streams to an oracle using I instead of the guess in thinning, payment and deployment. Unconditionally for every fixed triple the oracle has Bin(m,b) retained signs independent of the paid word, including when j=I. Their count is within m b²+|mb−λ|=o(1) in total variation of Poi(λ), by coupling the excess Poisson mean. On correct discovery the two policies and data agree. Thus real failure is at most oracle failure plus discovery error, without asserting any independence conditional on passing. The strict slack absorbs both errors eventually, uniformly in the triple. Let λ decrease to λ* after taking the limsup. Together with step 7 this gives the claimed limit.

## Independent check

Independent certificate for the same inequalities. Use an integer Laurent vector (index 61 is zero) for the 51-symbol sum. Multiply by the degree-ten exponential polynomial in the two-point shift by Horner recursion and normalize; this conditions on at most ten extras. At fixed count n the product rule bounds the absolute second derivative of a [0,1]-valued signed-word risk by n(n−1), since the derivative sign measure has total variation norm one. Thus the centered difference below has error at most 61·60/10^9. For λ within the tighter bracket the count coupling to the truncated law at 0.287200 adds at most 31(0.000002 + 10^−12) to the derivative error; both together fit within 0.00062. The tie probability error fits within 0.00002. The two half-risk offsets are about +1.134 and −3.194 in units of 10^−9. The exterior cell bounds are rational comparisons, not a sampled risk curve.

```python
from fractions import Fraction as F
from math import factorial

def masses(a,d,v):
    # Index j is the signed sum plus 51 at the end of the blank stage.
    base=[1]
    for _ in range(51):
        z=[0]*(len(base)+2)
        for j,x in enumerate(base):
            z[j]+=(d-v)*x; z[j+1]+=2*d*x; z[j+2]+=(d+v)*x
        base=z
    z=[0]*123
    # Numerator of exp(a*sign) by Horner from degree ten, common scale.
    for k in range(10,-1,-1):
        if k<10:
            z=[a*((d+v)*x+(d-v)*y) for x,y in zip([0]+z[:-1],z[1:]+[0])]
        c=(2000000*d)**(10-k)*(factorial(10)//factorial(k))
        for j,x in enumerate(base): z[j+10]+=c*x
    return z

def risk(a,v,c):
    z=masses(a,4000,v)
    r=F(123,2)+c*(F(1,2)-F(500,v+1))
    # integrate uniform jitter to the right cutoff on the left law
    j=int(r)
    return (sum(z[:j])+(r-j)*z[j])/sum(z)
for a in [287201,287202]:
    z=masses(a,4,1); err=F(sum(z[:61])*2+z[61],2*sum(z))-F(1,10)
    assert abs(err)>F(1,10**9) and (err>0)==(a==287201);print(a,float(err))
z=masses(287200,4,1); h=F(z[61],sum(z)); den=10**9
# Symmetric difference of A has error bounded by sup |A''|/den.
def tail(v):
    z=masses(287200,den,v);return F(2*sum(z[:61])+z[61],2*sum(z))
Q=den*(tail(den//4-1)-tail(den//4+1))/2
# Product of at most 61 sign measures, each first derivative has l1 norm 1.
assert F(53,4)<(Q-F(62,100000))/(2*(h+F(2,100000)))<(Q+F(62,100000))/(2*(h-F(2,100000)))<F(107,8)
print(float(h),float(Q))
for l,r,c in [(500,960,F(53,4)),(1040,4000,F(107,8))]:
    y,j=max((risk(287200,v,c),v) for v in range(l,r));assert y<F(996,10000);print(l,r,j,float(y))
```

I recomputed signed masses by 51 ternary convolutions and degree-ten Horner evaluation of the sign exponential with integer coefficients. Endpoint half-error offsets exceed 1e−9 in magnitude with opposite signs; omitted tail below 1e−12. A centered rational derivative with a product-rule remainder confirms the slope range. All 3420 exterior cells are below 0.0996 before coupling. Inside, the size-biased exponent mean is below 13.5 versus a log-derivative threshold above 13.79. Averaging the actual gate generating factors over fixed route and task before taking limits yields the same lower coefficient even for correlated lists.

## Attribution and limits

Jamieson, Haas and Recht NIPS 2016 §3.2 Claim 1 and Thm 2 study heavy-source identification, not paid terminal risk. Ridel and Cohen PMLR 306 Alg 1 and Thm 5.1 address reward-agnostic exploration before planning, not 51 paid trials. fixed-rescue-price.md gives the distinct 52 control.

A two-decision class, not general MDPs, adaptive blind policies or simultaneous disclosure. Tiny strict slack need not give useful finite-size guarantees. Reopen on failure of uniform calibration, a cheaper legal allocation, or a sign simulation that leaks the unrevealed parameter.
