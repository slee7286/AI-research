# Omission packing, simultaneous errors and the value of targeting · 31 December 2026

[Decision](../experiments/square-reversible-attribution-certificate.md#review-uai) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

The proposed packing with a common log K denominator is false for both optimized classes. It charges every group as if K groups had to share uncertainty equally. A single pair of large groups can absorb enough omissions to beat this packing by a factor of order log K, even when all three optimal budgets are asymptotic to census. At the very same group sizes and missing degrees, changing only the endpoints of the missing labels can eliminate the entire targeting advantage.

A matched replacement holds throughout the registered class. Let E be the M missing edges, L=log K (natural), a_g=εh_g, w_g=a_g², t_g=w_g/L. Write s_g(x)=Σ_{e∋g} x_e and ψ_g(s)=exp(−w_g/s) for s>0, ψ_g(0)=0. Define

    P₀ = max { Σ_e x_e : 0≤x_e≤1, s_g(x)≤t_g for all g },
    P  = max { Σ_e x_e : 0≤x_e≤1, Σ_g ψ_g(s_g(x))≤1/10 },
    J  = M max { q∈[0,1] : Σ_g ψ_g(q m_g)≤1/10 }.

Equivalently P packs with capacities w_g/log(1/α_g) for freely allocated nonnegative shares summing to at most .1 (zero share means zero capacity). J restricts P to constant edge weights. Optimize the shares separately. These are public-input quantities, not oracle prevalences.

For every sequence of fixed cohorts with K→∞, each missing binary label in exactly two distinct groups of an arbitrary loopless multigraph, parallel edges allowed, full sizes h_g, positive missing degrees m_g, L=o(min_g a_g) and max_g t_g/m_g→0, eventually, with universal constants,

    D_U := M−B_U(ε,.1) ≍ J,       D_N := M−B_N(ε,.1) ≍ D_A := M−B_A(ε,.1) ≍ P.

Thus the order gain in labels saved is P/J, with no further order gain from adaptation. In particular divergence of P/J is necessary and sufficient for a diverging advantage; bounded P/J means the same order. This is not a claim about leading constants, nor does a diverging ratio of deficits imply a comparable reduction in total purchases.

The benchmark is research/paper/uai/agenda.md:9–28,40–42. Public scores in [0,1], known labels and observation pattern are arbitrary. Write the signed gap as c_g+T_g/h_g with c_g=(k_g−S_g)/h_g public and T_g the missing positive count; a_g here denotes count tolerance, not the gap. Choose the policy and report before nature fixes a completion without seeing the coins. U draws a uniform b-subset, N commits to a random subset before any purchases, A sees only public inputs, its coins and labels already bought; at most b distinct labels on every run. All nonempty intervals may exploit the whole labeled record, identities and private randomness. Require joint coverage ≥.9 for every fixed completion. B_C is the least integer b whose infimum over honest rules of sup_y E_y W is ≤ε, W=max_g |I_g|, endpoint distance including failures. No attainment or conditional honesty is assumed.

## Derivation

1. Scale and what the proposed packing gets right. All maxima exist by continuity on compact sets. Equal shares give P ≥ [L/log(10K)]P₀ by scaling any feasible packing; conversely each feasible s_g for P is ≤w_g/log 10, hence P ≤ [L/log 10]P₀ eventually by scaling down. The original packing is always achievable in order, but this does not prove necessity. Also P≥J≥M min_g w_g/[m_g log(10K)] eventually: this common fraction is below one by hypothesis. As m_g≤M and min_g w_g/L²→∞, J→∞, so integer rounding below costs only a constant. J=o(M) since a common feasible q>0 requires K exp(−max_g(w_g/m_g)/q)≤.1. We do not need to assume P=o(M).

2. Achievability for arbitrary edge weights. For an optimizer x for P, let β_g=max{ψ_g(s_g),1/(20K)}, ℓ_g=log(1/β_g). Then Σβ_g≤.15, ℓ_g≤log(20K), and s_g≤w_g/ℓ_g. The floor on the shares prevents large exponents for extremely light groups. Before observing labels propose independent omissions Z_e with probabilities p_e=x_e/256. For a fixed completion, initially analyze this unconditioned mask. Use the inverse-retention total

    T̂_g = Σ_{e∋g} y_e(1−Z_e)/(1−p_e).

Only retained bits are needed. Each centered term y_e(p_e−Z_e)/(1−p_e) has absolute value ≤1, mean zero and variance ≤2p_e, including when x_e is 0 or 1. For |v|≤1 the log moment of a centered term is at most v² times its variance by the exponential series (Σ_{j≥2}1/j!<1) and log(1+z)≤z. Summing independent log moments gives ≤2v²s_g/256. At v=±8ℓ_g/a_g, uniformly admissible eventually, this is ≤ℓ_g/2 and the threshold a_g/2 costs 4ℓ_g. Thus the probability that any total misses by more than a_g/2 is at most 2Σβ_g³, without any independence across groups.

3. Hard budget, not expected cost. The proposed number of omissions has mean μ=P/256 and variance ≤μ. Draw the mask from its public finite law conditioned on at least d=⌊μ/2⌋ omissions; this event has probability ≥1−4/μ≥1/2 eventually by Chebyshev. This is a single distribution on subsets supported on legal budgets, not a stopping rule based on labels. Audit its complement. Keep the original p_e in the estimator; conditional unbiasedness would generally be false. For each fixed completion the probability of any failure increases by at most a factor two under conditioning. Report c_g+T̂_g/h_g ± ε/2, even if no positives were seen. Failure probability ≤4Σβ_g³≤4(.15)³=.0135, and W=ε always. Hence D_N≥⌊P/512⌋. The scaled mask and conditioning resolve both edge saturation and nonuniform weights; treating deterministic fractional omissions as a survey sample would not.

4. Exact-size uniform design. Use an optimizer q for J, x_e=q, the same β_g,ℓ_g, and omit a uniform d=⌊J/256⌋ subset, q′=d/M≤q/256. For any T specified edges, let Z count their omissions. For u≥0 expand the product of 1+(e^u−1)Z_e: inclusion of any j specified edges has probability (d)_j/(M)_j≤(q′)^j, zero for j>d. Thus E exp(uZ)≤(1−q′+q′e^u)^T. For u<0 apply the positive-exponent argument to T−Z in the retained set and multiply by e^{uT}. For either sign, |u|≤1 gives log E exp(u(Z−q′T))≤q′T u². This is the complement argument of census-deficit.md:15–17, not within-group uniformity given all counts.

    On the T_g positive edges, audited positives divided by 1−q′ have error −(Z−q′T_g)/(1−q′). At the v of step 2, |v|/(1−q′)≤1 eventually and (1−q′)^(−2)≤2. The log moment is at most 2v²q m_g/256, exactly the needed bound. The same intervals work with no conditioning, so D_U≥⌊J/256⌋.

5. Extract one useful terminal record, not a conditional guarantee. For b=B_C take an honest rule with worst risk ≤21ε/20 by the definition of infimum. Mix fixed completions using independent fair edge bits, independent of the entire policy and report tape. This mixture is solely a converse device. Fix the tape first. At any reached terminal path, including stopping, every assignment agreeing on the purchased bits reproduces the path: inductively the next query, any repeated response, the stop decision and report are determined by the tape and the same revealed prefix. Conversely reaching that path requires those bits. Thus the leaf is a cylinder, and unqueried bits remain independent and fair. Equivalently apply this finite-input argument for almost every tape and integrate; no positive atom for a continuous tape is needed. Do not condition on successful coverage.

    Given this record let H be the conditional probability of joint coverage over remaining bits. The output and W are fixed. E H≥.9, and Pr(W≥2ε)≤21/40, so E[H 1_{W<2ε}]≥3/8. In particular the record event G={W<2ε, H≥1/4} has probability ≥1/8. This uses all failures and charges width equality as wide. It accommodates reports that deliberately fail together and does not require an optimal rule to exist.

6. A simultaneous error budget on the leaf. Let n_g be the number of unseen incident edges. On G, subtract the known and purchased contributions and multiply by h_g: the unseen sum must land in a fixed interval of length <2a_g. Its marginal law is Bin(n_g,1/2). Let f_g be its coverage indicator and p_g^miss=1−E f_g on this leaf. The sums are not independent. Integrate a single unseen bit holding all others fixed. Cauchy–Schwarz replaces the two endpoint factors by their separate root mean squares over that bit and leaves all other factors unchanged. Iterate: the square of each updated factor is just the successive average of its original square, and no new occurrences are created. Hence

    1/4 ≤ H = E ∏_g f_g ≤ ∏_g (E f_g²)^(1/2) = ∏_g (1−p_g^miss)^(1/2).

    Therefore Σ p_g^miss≤2 log 4 and each marginal coverage is ≥H≥1/4. This is the read-two product argument (census-deficit.md:27–29), now conditional on a stopped path. It does not say every p_g^miss is O(1/K). That is precisely the faulty premise behind equal log K capacities.

7. Convert leaf errors to loads, uniformly in group size. Suppress g. For n≥1, the largest fair binomial mass is ≤√(2/n): for n=2k the central mass is ∏_{j=1}^k(1−1/(2j))≤(k+1)^(−1/2) by the harmonic sum, and one further fair bit cannot increase the maximum. An interval of length <2a contains ≤2a+1≤3a integers eventually. Coverage ≥1/4 therefore forces n≤288a². This single-group bound is needed even when very few groups are uncertain.

    If n≥16a, either the whole upper tail from n/2+a or the whole lower tail through n/2−a is excluded, since the interval length is strictly <2a. They have equal mass even at lattice boundaries. Under Q tilt each bit to 1/2+u, u=(a+√n)/n≤1/16+1/4<1/2 eventually. The upper tail E has Q(E)≥3/4 by Chebyshev. Under the fair law R, E_R[(dQ/dR)²]=(1+4u²)^n, so Cauchy–Schwarz gives

    p^miss ≥ R(E) ≥ (9/16) exp(−4(a/√n+1)²) ≥ (9/16) exp(−8−8a²/n).

    This uses the tilt of census-deficit.md:23–25 without substituting a global K threshold. Since n≤288a² and 8+288[8+log(50·16/9)]<4096=:C, exp(−C a²/n)≤p^miss/50. For 0<n<16a use exp(−C a²/n)≤exp(−256a); for n=0 the charge is zero. Thus on every G record,

    Σ_g ψ_g(n_g/C) ≤ 2 log(4)/50 + K exp(−256 min_g a_g) < .1

    eventually, with slack independent of the policy. An individual binomial atom as a tail lower bound would lose an uncontrolled factor when degrees are large.

8. Converse for A and N. On any such good record put x_e=1/C if unseen and 0 otherwise. This is a feasible packing for P. At least M−b edges remain on every path by the hard distinct-label budget. Consequently D_N≤D_A≤CP, combining with steps 2–3. It is enough to exhibit one feasible deterministic vector from a leaf; there is no need to infer a public design from a posterior average or from the unknown completion.

9. Converse for U. Set q=(M−b)/M, μ_g=q m_g. If q=0 there is nothing to show. For μ_g≥32L the lower tail in step 4 with u=−1/4 on all m_g edges gives Pr(n_g<μ_g/2)≤exp(−μ_g/16). Except with probability ≤1/K, all these inequalities n_g≥μ_g/2 hold together. Intersect with G, which has mass ≥1/8; no independence is required. On that record, ψ_g(μ_g/(2C))≤ψ_g(n_g/C) for these groups. For the other groups the total additional charge is ≤K exp(−256(min_g a_g)²/L)=o(1). By the strict slack in step 7 the constant vector q/(2C) is feasible, hence D_U≤2CJ. This finishes the matched comparison under the original risk.

10. Regular control and heterogeneity. On the feasible range 0≤s≤w/log 10, ψ(s)=exp(−w/s) extended continuously at zero is increasing and convex: for s>0 its second derivative is w exp(−w/s)(w−2s)/s⁴≥0. Every feasible load is in that range. For common w=a² and common m Jensen gives 2Σx_e/K≤w/log(10K). A constant vector attains equality eventually since w/(m log(10K))<1. Thus P=J=M a²/[m log(10K)] for the regular control, recovering the prior order in all three classes. More generally the restricted load ranges make P a convex feasible-set optimization; no runtime or exact-real implementation claim is needed.

11. Paired counterfamily with the same margins. Let K grow through multiples of six, s=K³, r=(K−3)/3, H=rs. Use K−3 small groups of degree s and three large groups of degree H, all members missing (h=m), zero scores, ε=K^(−5/2). Total M=(K−3)s=3H. The small and large squared tolerances are respectively K and r²K; L=o(√K) and max t_g/m_g=r/(K²L)→0. In both layouts, the K−3 small groups force q≤K/[s log(10(K−3))] in J, and q=K/[s log(10K)] works for all groups. Hence J≍K²/L.

    Clustered layout: make a cycle on the small groups with s/2 parallel edges per link and a disjoint triangle on the large groups with H/2 per link. These are integers and the groups are distinct. By summing capacities and attaining them with the respective constant weights t_g/m_g on the two components,

    P₀ = [(K−3)K+3r²K]/(2L) ≍ K³/L.

    Place weight totaling r²K/log 20 uniformly across just one large pair cell (less than H/2 eventually). Only its two endpoints incur charge, .05 each. Thus P is at least order K³ and at most this order by step 1. So D_N≍D_A≍K³, a factor Θ(log K) above P₀ and Θ(K log K) above D_U. All are o(M). The independent construction below refutes the conjecture even without the replacement theorem.

    Crossed control: connect each small group to each large group by s/3 parallel edges, with no other edges. Degrees, M, tolerances and J are unchanged. Every edge now consumes a small-group slot. Jensen just on the small side gives P≤(K−3)K/log(10(K−3)); P≥J. Also P₀=(K−3)K/L by saturating the small side with constant weight K/(sL), which respects all large capacities. Here all three deficits have order K²/L. It is the ability to concentrate omissions without also loading many stringent groups, not merely the range of sizes, that changes the order.

## Independent check and failure modes

Direct witness without fractional rounding, posterior calculations or any minimax lower bound. In the clustered graph fix one large pair cell of size N=H/2. Leave d=⌊r²K/100⌋ indices uniformly unseen there and audit everything else. Eventually q=d/N≤1/4. For every fixed cell truth with T positives let Z be omitted positives. Its mean is qT and variance ≤qT≤d by the two-index inclusion probability d(d−1)/(N(N−1))≤q². Estimate the cell total by (T−Z)/(1−q), computed entirely from the retained positives. Both affected groups have the very same count error; all other totals are exact. Use radius ε/2 on the two signed gaps and points elsewhere. The probability of any failure is ≤4d/[(1−q)²r²K]≤16/225<.1, and W≤ε on every outcome. The budget is exactly M−d. Even just half the sum of the proposed capacities upper-bounds P₀ by order K³/L, whereas d is order K³. This alone contradicts both conjectured upper bounds because A contains N. No numerical crossing at a finite K is required.

Independent converse check: reveal the entire random tape first. For any adaptive stopping leaf the event specifying that leaf fixes only the queried bits; every unseen assignment follows the same decisions. It is the product over unseen bits, not independence between groups, that allows two applications of square-root bounds per edge. One narrow high-coverage leaf suffices; demanding honesty at each leaf would strengthen the model. In the tilt, 8+288(8+log(50·16/9)) is below 3605, hence 4096 is safe. Conditioning the proposed design is not an unbiasedness argument: measure failure first and divide by the acceptance probability. Even 4(.15)³ is only .0135. The crossed graph forces every omission to pay a small-group capacity. Reopen if a reporting rule can select unseen labels without querying them or if simultaneous error spending is insufficient outside this regime.

## Attribution and limits

Waudby-Smith and Ramdas, *Confidence sequences for sampling without replacement*, NeurIPS 2020, (1.2), §2.2 Theorem 2.1, Theorem 3.1 and Corollary 3.1 pp.1–6: random-order inference on a fixed population, not an overlap allocation law. The proof appendices missing in the short copy are not evidence. Blais and Brody, CCC 2019 §3.2 Lemma 16 (6)–(7), are a product-input direct-sum precedent, not a way to recover the difference from census by subtracting multiplicative bounds on purchases. Jamieson and Jain, arXiv:1809.02235v3 p.29 Theorem 8, compare simultaneous testing with equal Gaussian pulls, not finite shared labels. We need no reduction to these results and prove neither time-uniform inference nor general Boolean direct sum. The regular control and tilt are adapted from [census deficit](census-deficit.md).
