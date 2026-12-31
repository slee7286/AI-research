# A square envelope prevents accumulation on the irregular pair

31 December 2026 · Written argument, level 2 · [Trial and integrator review](../experiments/square-paid-prefix-certificate.md#review-last-iterate-sgd) · fail on the registered question.

One deterministic pair only. Pointwise moments alone do not imply this conclusion; no change to the conditional-oracle or adaptive results.

## Statement and model

On the exact deterministic pair in research/proofs/iid-selection.md:21 (A.4), for every admissible fixed IID sample-loss law and fixed selection with the simultaneous square-integrable bound,

$$
\Pr\!\left(\lim_{n\to\infty}\frac{f(x_n)-\min_D f}{B_n}=0\right)=1.
$$


This is the registered finite-limsup alternative, in fact little-o. The event is per instance, not common to the class. The common bound rules out both the previous isolated shocks and an accumulation witness. The estimate that works is uniform over time intervals **after subtracting a fraction of the available descent**, not a claim that unpenalized noise is negligible over a whole dyadic block.

Fix the pair first. Then fix any law of globally convex sample losses integrable at each input with globally convex 1-Lipschitz mean f on the plane, and a jointly measurable sample subgradient selection G(x,W) using only the query and a fresh IID draw. At every x in D=[0,1]² the mean supports f globally and the raw second moment is at most 2. Require a measurable H(W)≥0 with E H²<∞ and, almost surely, ‖G(x,W)‖≤H(W) simultaneously on D. No bound of 2 on E H² is needed. From x₁=(1,0) use x_{k+1}=Π_D(x_k−a_k G_k), G_k=G(x_k,W_k), Δ_k=f(x_k)−min_D f. All norms and projections are Euclidean. Write E_k for conditioning on the past before W_k, and g_k=E_k G_k. Then g_k∈∂f(x_k), ‖g_k‖≤1, E_k‖G_k‖²≤2. The replies themselves need not be IID.

## Derivation

1. Pair and single-jump control. Start p=c=1; set q=p·4^c, p'=q·4^q. Use L_n=c on [p,q), L_n=cn/q on [q,p'), restart with (p',c·4^q), and take B_n=(L_n/n)^(1/4), a_n=B_n/√n. The joins preserve nondecreasing L and nonincreasing L_n/n, with L_n→∞ and B_n→0. The first stretch contributes at least log 4 to ∑1/(nL_n); the second at least √(cq) log 4 to ∑a_n² by integration. Yet a_k/B_k=1/√k gives weak-square constant 1. Indeed for d>0,

$$
\sum_k\Pr(H(W_k)\ge d\sqrt k)=\mathbb E\lfloor H^2/d^2\rfloor<\infty.
$$


   Thus H_k/√k→0 a.s., H_k=H(W_k), and projection gives ‖x_{k+1}−x_k‖/B_k→0. This extends A.1–2 to all the selections here; it does not alone prove the result. The boundary lookup at iid-selection.md:27–45 spends nonvanishing second moment on each of infinitely many selected marks across queries, not under a common L² bound. The direct exit charge in square-proof.md:19–23 also fails as a summability argument here: ∑(a_k/B_k)²=∑1/k, and even one block [N,2N) costs order one in units B_N². We do not assume finite total weighted gap.

2. Scales and square costs. For dyadic N write b=B_N, r_k=a_k/b on N≤k<4N, and ρ=N^(−1/8). Monotonicity on both sides of the joins gives

$$
b/\sqrt2\le B_k\le b\quad(N\le k\le4N),\qquad
   1/\sqrt{8N}\le r_k\le1/\sqrt N,\qquad b^2\sqrt N=\sqrt{L_N}\to\infty.
$$


   By the IID strong law for H_k², with M=E H², the prefix sums through m are Mm+o(m) a.s. The maximum absolute prefix error through 4N is o(N): bound late errors by any fixed multiple of m tending to zero and the finite early maximum separately. Thus simultaneously for all integer intervals I=[s,t)⊂[N,4N),

$$
\sum_{k\in I}r_k^2\|G_k\|^2\le N^{-1}\sum_{k\in I}H_k^2\le M|I|/N+o(1). \tag{1}
$$


   This is O(1) over the block and o(1) on all windows of length o(N), including path-selected windows.

3. Uniform fluctuation estimate. For each fixed predictable array u_k=u_{N,k} with ‖u_k‖≤2, almost surely, simultaneously over all these intervals,

$$
\sum_{k\in I} r_k\langle g_k-G_k,u_k\rangle
   \le \rho\sum_{k\in I}r_k\|u_k\|^2+o(1). \tag{2}
$$


   The error is uniform in endpoints, not over uncountably many arrays. We need only countably many arrays. Here is the proof, including the cost of truncating a query-dependent selection.

   Fix η>0, A=4/η, h=1/(16A), θ=A log N. Put T_k=G_k 1{H_k≤h√N} and X_k=r_k⟨E_k T_k−T_k,u_k⟩. These are analysis variables only. Conditionally, X_k is centered, |X_k|≤4h, and E_k X_k²≤2r_k²‖u_k‖² by the selected moment bound. From exp(z)≤1+z+z² exp(|z|)/2,

$$
\log E_k e^{\theta X_k}\le \theta^2 N^{1/4}r_k^2\|u_k\|^2
      \le (\theta\rho/2)r_k\|u_k\|^2
$$


   eventually, since exp(4hθ)=N^(1/4) and θN^(−1/4)≤ρ/2 eventually. Iterate the conditional bound for the compensated exponential over any deterministic interval; its expectation is ≤1. The probability that ∑_I(X_k−ρr_k‖u_k‖²/2)>η for some interval is at most (3N+1)² exp(−θη)=(3N+1)²N^(−4), summable over dyadic N. No stopping indicator for a future endpoint was used.

   By step 1, eventually H_k≤h√N throughout each such block (√k≤2√N). Replacing T_k by G_k on this event does not authorize replacing their conditional means. Independence of W_k from the past gives

$$
\|g_k-E_kT_k\|\le \mathbb E[H1_{H>h\sqrt N}]\le
       \frac{\mathbb E[H^2 1_{H>h\sqrt N}]}{h\sqrt N}=o(N^{-1/2}).
$$


   Multiplication by 2∑r_k≤6√N costs o(1) uniformly. Borel–Cantelli and intersection for η=1/j give (2), even with ρ/2 on the right. No exponential moment of H was used.

4. Returns. Fix any minimizer x*. Expand the projected square against x*, retaining the centered term. On the full block J=[N,4N),

$$
\sum_J a_k\Delta_k\le \tfrac12\|x_N-x^*\|^2+
   \sum_J a_k\langle g_k-G_k,x_k-x^*\rangle+\tfrac12\sum_J a_k^2\|G_k\|^2.
$$


   In (2) use u_k=b(x_k−x*), bounded by √2 since b≤1. The centered sum is at most 6ρ b²√N+o(1). By (1) and the diameter, the whole right side is at most 1+6ρ√L_N+O(b²)+o(1)=o(√L_N). For fixed ε>0 each k with Δ_k>εb costs at least ε√L_N/(√8 N). Thus only o(N) indices in J are above εb. For every integer t∈[2N,4N], eventually there is a last s∈[N,t) with Δ_s≤εb, and t−s≤1+#{k∈J:Δ_k>εb}=o(N), uniformly. Such s need not be a stopping time.

5. Accumulation after return. Fix λ=εb on the entire block. Let Φ(x)=min_{z∈D}{f(z)+‖x−z‖²/(2λ)}, z(x) its unique minimizer, and v(x)=(x−z(x))/λ. The minimizer is continuous by uniqueness and compactness; v is a support of f restricted to D at z(x) by convex optimality. Comparing the supports there and at x=x_k gives ⟨g_k,v_k⟩≥‖v_k‖² and ‖v_k‖≤1, v_k=v(x_k). The competitor x and Lipschitzness give 0≤f(x)−Φ(x)≤λ/2 on D. Testing Φ(x_{k+1}) at z(x_k) and expanding before projection gives pathwise

$$
\Phi(x_{k+1})-\Phi(x_k)\le -a_k\langle G_k,v_k\rangle+
          a_k^2\|G_k\|^2/(2\lambda).
$$


   This is the signed comparison before taking expectations in Ou–Paudice–Wang, Lemma B.7. Apply (2) to the predictable v_k, sum, divide by b and use (1): for every I=[s,t),

$$
\frac{\Phi(x_t)-\Phi(x_s)}b
   \le -(1-\rho)\sum_I r_k\|v_k\|^2+\frac{M|I|}{2\epsilon N}+o(1). \tag{3}
$$


   Now take the last return s from step 4. The right side is at most o(1) uniformly in t. This includes the outgoing update at s and the update into t. It follows that Δ_t/b≤ε+ε/2+o(1). Since B_t≥b/√2 and these dyadic output ranges cover the tail, intersecting over ε=1/j proves the claim. All limits with ε fixed precede letting ε decrease. No optimizer uniqueness, lower curvature, or regular spacing of the plateaux was used.

## Stress test

A second derivation of the critical tail step, without recentering a truncated reply: keep Y_k=r_k⟨g_k−G_k,u_k⟩ centered under the original law and multiply the exponential at each step by 1_{C_k}, C_k={‖G_k‖≤h√N}. On C_k, |Y_k|≤4h eventually. The absolute missing conditional linear term |E_k[Y_k 1_{C_k}]|=|E_k[Y_k 1_{C_k^c}]| is bounded by r_k‖u_k‖d_N with d_N=4/(h√N), by E_k‖G_k‖²≤2, ‖g_k‖≤1 and h√N≥1. The conditional quadratic moment of Y_k is at most 2r_k²‖u_k‖². Taylor expansion on C_k and Young's inequality therefore give

$$
E_k[1_{C_k} e^{\theta Y_k}]\le
 \exp\{\theta r_k(\rho\|u_k\|^2+d_N^2/(2\rho))\}.
$$


Here half of ρ pays the linear term and half pays the exponential remainder. Multiplying these compensated factors by conditional iteration bounds the bad sum **and** all C_k in the interval, without conditioning on that future intersection. The deterministic extra debit is at most 3√N d_N²/(2ρ)=24/(h²ρ√N)→0. The same interval union bound applies; step 1 makes all C_k hold eventually. This recovers (2) with no tail-bias cancellation assumption.

## Credit and scope

Ou, Paudice and Wang 2611.24151v1, Lemma B.7 before (B.10) supplies proximal descent. Appendix E (E.3)–(E.6), Lemmas E.1–2 allow a changing conditional law. The pointwise IID construction in iid-selection.md does not supply the simultaneous envelope.

Internal references and line numbers use `d4506e1eb2c033a8d94f031780773c9963351b7a`. The registration pins the primary documents. A Hermes researcher (gpt-6.3-astra) developed the argument and tested its failure modes; the AI integrator selected, edited and independently checked the derivation. Not human review, formal verification or a claim of priority.
