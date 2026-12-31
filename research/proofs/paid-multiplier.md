# No prescribed speed at the fourth-root endpoint

31 December 2026 · [Decision, checks and sources](../experiments/square-oracle-multiplier-audit.md#review-adaptive-sgd) · Written level 2 for the scoped result only. Based on the adaptive-sgd researcher's derivation at [registration](https://github.com/slee7286/AI-research/blob/994e5daba79a94c6ecb91d6763917f24b8f3b5fc/research/experiments/square-oracle-multiplier-audit.md). Hermes gpt-6.3-astra adapted the OPW proof and wrote the two-branch and index checks. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending. No priority claim.

**Proposition (adapted from Ou, Paudice and Wang, arXiv:2611.24151v1, Appendix E).** Let $D=[0,1]^2$, $X_0=(1,0)$ and $x_i=X_{i-1}$. For each deterministic sequence $a_t>0$ tending to zero there exist a globally convex Euclidean 1-Lipschitz $F:\mathbb R^2\to\mathbb R$ and one measurable reply protocol $K$ such that for **each** privately randomized predictable scalar policy $P$,

$$
\mathbb P_{F,K,P}\left(\bigcap_{m,N\ge1}\bigcup_{t\ge N}
\{t^{1/4}(F(X_t)-F_\star)>m a_t\}\right)=1,\qquad F_\star=\min_D F.
$$

All indices here are positive integers. Each policy commits $0\le\eta_i<\infty$ from its allowed past and independent private randomness before receiving $G_i$; $X_i=x_{i+1}=\Pi_D(x_i-\eta_iG_i)$. Each reply costs one call, including at zero. No reset, current-reply scaling, gradient modification, values, extra samples or future information are used. The protocol sees past public data and the commitment, not the private coins. Its conditional mean is a global subgradient at $x_i$ and its raw conditional second moment is at most two. No event common to different policies is asserted.

OPW's (2.1) indexes **pre-call** states by $X_k$; these correspond to our $x_k$, not our $X_k$. Their Theorem 4.1 and Appendix E fix a rectangle instance before the policies and rule out every positive inverse log power at this exponent. We use their step-dependent kernel and two-coordinate argument, checking the smaller box, changed start, deterministic spacing and paid indices below.

## 1. Instance before policy

Fix $a$. Put $\rho_j=2^{-3j}$ for $j\ge1$. Let $n_j$ be the first positive integer with $\sup_{t\ge n_j}a_t\le\rho_j^3$. It exists by convergence, not monotonicity. Starting from $A_0=0$, let $A_j$ be the least even integer greater than $A_{j-1}$ with

$$
 A_j\ge 4\exp(2^{j^2}),\qquad A_j^4-1\ge n_j.
$$

Set $\beta_j=\rho_j/A_j$, $T_j=\lceil A_j^4\rceil=A_j^4$ and $t_j=T_j-1$. Thus $a_{t_j},a_{T_j}\le\rho_j^3$, $T_j^{1/4}=A_j$, and $t_j^{1/4}/A_j=(1-A_j^{-4})^{1/4}\to1$, in particular $\ge1/2$ eventually. These are constants, not dates chosen using a trajectory. This is an existence construction, not an algorithm for predicting an unknown multiplier.

Use the profile of OPW §3.1 with these heights. Set $\psi(0)=0$, $\psi=\beta_1$ above $2\rho_1$, and for each $j$ set

$$
\psi(w)=\begin{cases}
\beta_j & \rho_j/2\le w\le2\rho_j,\\
\beta_{j+1}+(\beta_j-\beta_{j+1})(3r^2-2r^3),\quad r=4w/\rho_j-1 & \rho_j/4\le w\le\rho_j/2.
\end{cases}
$$

The intervals meet at $2\rho_{j+1}=\rho_j/4$ with agreeing endpoints. Heights strictly decrease to zero; the interpolant has derivative $6r(1-r)\in[0,3/2]$ in $r$. The slope in $w$ is between zero and $6/A_j<1$. On $[\rho_j/4,2\rho_j]$, $\psi(w)/w\le4/A_j\to0$. Thus the nondecreasing profile extends continuously and 1-Lipschitzly through zero (first compare two positive points, then take a limit), with $0<\psi(w)\le\min(w,\beta_1)$ for $w>0$.

Write $u=x^{(1)}-1/2$, $v=x^{(2)}-1/2$, $\phi(v)=\int_0^{|v|}\psi(w)\,dw$ and

$$ F(x)=\tfrac12(|u|+\phi(v)). $$

With $\operatorname{sgn}(0)=0$, $\phi'(v)=\operatorname{sgn}(v)\psi(|v|)$ is nondecreasing, so $F$ is convex on the plane. Differences are bounded by $(|\Delta u|+\beta_1|\Delta v|)/2$, giving Euclidean Lipschitz constant at most $\sqrt{1+\beta_1^2}/2<1$. The center uniquely minimizes it, with $F_\star=0$. Write $h=F-F_\star$. The initial centered point is $(1/2,-1/2)$.

## 2. All-history kernel and its edges

For each $i$ use the entire product of $i$ square states, $i-1$ past raw replies and $i$ finite nonnegative commitments as input, even if some prefixes never occur. Use just the last state and commitments. For $k\le i$ and then at $i$ put

$$
e_k=\sqrt{k}\,\eta_k^2,\quad b_k=\min(1/2,e_k),\quad d_i=\sqrt{1+\sum_{k\le i}b_k},\quad d_0=1,
$$
$$
s_i=\min(1/2,\sqrt{d_i}\,i^{-1/4}),\qquad \pi_i=\min(1/4,\eta_i^2/(2s_i^2)).
$$

These are OPW (E.4), including the current step in $d_i$. Set $q_i=s_i/\eta_i$ for $\eta_i>0$ and $q_i=0$ otherwise. Push forward two independent uniforms $U,V$ on $[0,1)$ by the following map (OPW (E.5)):

- $J=1$ if $U<\pi_i/2$, $J=-1$ if $\pi_i/2\le U<\pi_i$, and zero otherwise; $\xi=1/2+V$.
- $G=(\operatorname{sgn}(u_i)/2+Jq_i,\ \xi\phi'(v_i)/2)$, with $(u_i,v_i)$ centered coordinates of $x_i$.

This defines $K_i$ pointwise. Every map is Borel, including the separate zero case; integration of the indicator of any Borel reply set against fixed product Lebesgue measure gives a Borel probability kernel. All $K_i$ together are one protocol on the countable union of history spaces. No limiting energy, policy distribution or private randomness enters. Here $0<s_i\le1/2$, and the masses $\pi_i/2,\pi_i/2,1-\pi_i$ are nonnegative and sum to one. Equality at any cap gives the same value from either formula. At $\eta_i=0$ the shock mass is zero, not the entire reply.

The kernel mean is $g_i=(\operatorname{sgn}(u_i)/2,\phi'(v_i)/2)$. The scalar supporting inequalities for absolute value (zero selected at zero) and $\phi$ give $F(y)\ge F(x_i)+\langle g_i,y-x_i\rangle$ for **every** $y\in\mathbb R^2$, even at the square boundary. By symmetry and $\mathbb E\xi=1$, $\mathbb E\xi^2=13/12$, the integral of the squared raw norm is

$$
\operatorname{sgn}(u_i)^2/4+\pi_i q_i^2+(13/48)\phi'(v_i)^2
\le 1/4+1/2+13/48=49/48<2.
$$

Indeed $\pi_i q_i^2\le1/2$ for positive steps by the uncapped probability expression, and is zero at zero. There is no almost-sure bound on the quotient required.

Let $C(r)=\max(-1/2,\min(1/2,r))$, $z_i=u_i-\eta_i\operatorname{sgn}(u_i)/2$ and $w_i=|v_i|$. At a positive step the three horizontal destinations for $J=1,-1,0$ are $C(z_i-s_i),C(z_i+s_i),C(z_i)$, respectively. On every branch the vertical destination is

$$
v_{i+1}=C\left(\operatorname{sgn}(v_i)\left[w_i-(\eta_i\xi/2)\psi(w_i)\right]\right).
$$

These are coordinatewise projection of the original raw update. Exterior proposals saturate at the appropriate endpoint, equality is unchanged, and a sign reversal is allowed. At $u_i=0$ the horizontal drift is zero; at $v_i=0$ the vertical reply and destination are zero. At a zero step both coordinates stay fixed. No restriction on early finite steps is needed.

## 3. The law and the energy partition

Only now take any admissible policy. Adjoin independent uniform pairs $(U_i,V_i)$ to its private random source, independently across calls and of that source. Recurse with the actual commitment, the preceding map and projection. Write $\mathcal H_i$ for the original pre-reply information, including the current commitment, state, past and available policy randomness; $G_i,x_{i+1}$ are known by $\mathcal H_{i+1}$. The current pair is independent of $\mathcal H_i$: by induction all inputs are functions of the private source and earlier pairs. Even if that larger field is used to see independence, its extra variables are not passed to the kernel or policy. For $B\in\mathcal H_i$ and bounded Borel $f$, integrating the fresh pair gives

$$
\mathbb E[\mathbf1_B f(G_i)]=\mathbb E[\mathbf1_B\, K_i f(\text{public prefix},\eta_i)].
$$

The right-hand kernel value is $\mathcal H_i$-measurable. This proves the conditional law on the original field, also for moments by truncation. No latent mark is assumed observable. In particular, when $v_i\ne0$ and $\eta_i>0$, a zero destination would require exactly $\xi=2w_i/(\eta_i\psi(w_i))$ because zero is interior. Even endpoint values have zero conditional probability. At zero step such a hit is impossible. Induction from $v_1=-1/2$ and countable union give $w_i>0$ for all $i$ almost surely.

Both $E=\sum_i e_i$ and $B_\infty=\sum_i b_i$ are measurable limits of nonnegative partial sums. Finiteness of $E$ implies finiteness of $B_\infty$. If $B_\infty$ is finite, at most finitely many $e_i\ge1/2$ occur and every changed term is finite, so $E$ is finite. This is pathwise on all valid sequences, including ties. Thus $\Omega_f=\{E<\infty\}=\{B_\infty<\infty\}$ and $\Omega_\infty=\{E=\infty\}=\{B_\infty=\infty\}$ partition the paths, ignoring at most null failures of the per-call rules. These are events for analysis, not conditioning fields.

## 4. Divergent energy: a stopped count

Use the observable event

$$
D_i=\{\eta_i>0,\ |\eta_i(G_i^{(1)}-g_i^{(1)})|=s_i,\ |u_{i+1}|\ge s_i\}\in\mathcal H_{i+1}.
$$

It selects only successful nonzero shocks. Let $p_i=\mathbb P(D_i\mid\mathcal H_i)$. For $z_i\ge0$ the proposal $z_i+s_i$ works, and for $z_i\le0$ the proposal $z_i-s_i$ works. Clipping preserves the threshold, including equality at $s_i=1/2$. Hence $\pi_i/2\le p_i\le\pi_i$, also at zero step. Since $s_i^2\le d_i/\sqrt i$ and $b_i\le\min(e_i,1/2)$, $d_i\ge1$,

$$
\pi_i\ge\min(1/4,e_i/(2d_i))\ge b_i/(2d_i),\qquad
 b_i/d_i=(d_i-d_{i-1})(1+d_{i-1}/d_i)\ge d_i-d_{i-1}.
$$

Conversely $s_i^2=\min(1/4,d_i/\sqrt i)$ gives $\pi_i\le\max(2\eta_i^2,e_i/(2d_i))\le2e_i$ and $\pi_i\le1/4$, so $\pi_i\le2b_i$. Therefore $Q_n=\sum_{i\le n}p_i\ge(d_n-1)/4$ and divergence of $Q_n$, $\sum\pi_i$ and $E$ coincide. This equivalence concerns **marked** hits, not all large horizontal states.

For $L\ge1$, $Q_0=0$, stop after the first call $\tau_L$ with $Q_i\ge L$, infinity if absent. The mask $I_i=\mathbf1_{\{Q_{i-1}<L\}}$ keeps the crossing. At finite $n$ the martingale sum $M_{L,n}=\sum_{i\le n} I_i(\mathbf1_{D_i}-p_i)$ has mean zero and

$$
\mathbb E M_{L,n}^2=\mathbb E\sum_{i\le n}I_i p_i(1-p_i)\le L+1/4.
$$

Earlier increments are known at each next conditioning, and the compensator overshoot is at most $1/4$. If $\tau_L\le n$ but the count through $\tau_L$ is at most $L/2$, then $M_{L,n}\le-L/2$. Its probability is at most $4(L+1/4)/L^2$. Increase $n$ to infinity, then sum over $L=2^r$, $r\ge1$. By the summable union bound only finitely many such shortfalls occur almost surely. On $\Omega_\infty$ every level is reached, hence there are infinitely many marked hits almost surely. No expectation of an unbounded step or conditioning on $\Omega_\infty$ was used.

At those calls the **paid** index is $t=i$:

$$ i^{1/4}h(X_i)\ge i^{1/4}s_i/2=\tfrac12\min(i^{1/4}/2,\sqrt{d_i})\longrightarrow\infty $$

along the hits on this event. Eventually $a_i\le1$, so the same hits exceed $m a_i$ arbitrarily late for each $m$.

## 5. Finite energy: a deterministic clock

On a no-zero path in $\Omega_f$, $\eta_i\to0$. Put $S_n=\sum_{i<n}\eta_i$ (OPW's $A_N$ with $N=n$). For fixed $r<n$,

$$ S_n\le S_r+\left(\sum_{i\ge r} e_i\right)^{1/2}(2\sqrt n)^{1/2}, $$

by Cauchy–Schwarz and $\sum_{i<n}i^{-1/2}\le2\sqrt n$. Divide by $n^{1/4}$ and send first $n$, then $r$ to infinity. Thus $S_n=o(n^{1/4})$. Choose a pathwise tail start $k$ with $\lambda_i=\eta_i\xi_i/2\le1/2$ for all $i\ge k$. It is not used as a stopping time. Since $\psi(w_i)\le w_i$, the projection does not alter these proposals and

$$ w_{i+1}=w_i-\lambda_i\psi(w_i)\in[w_i/2,w_i]. $$

For $H(w)=\int_w^{1/2}ds/\psi(s)$, finite at every positive $w\le1/2$, Lipschitzness gives $\psi(w_{i+1})\ge(1-\lambda_i)\psi(w_i)$. Monotonicity bounds each clock increment by $2\lambda_i\le3\eta_i/2$. Hence $H(w_n)\le H(w_k)+3S_n/2=o(n^{1/4})$. This does not require a uniform bound on the random initial clock.

Because $2\rho_1=1/4\le1/2$, both plateau integrals survive the smaller box:

$$ H(\rho_j)\ge\rho_j/\beta_j=A_j,\qquad \phi(\rho_j)\ge\rho_j\beta_j/2. $$

At $n=T_j$ the clock is $o(A_j)$, so $w_{T_j}>\rho_j$ eventually by strict decrease. This state is $x_{T_j}=X_{t_j}$, with exactly $t_j=T_j-1$ paid replies. Consequently

$$ \frac{t_j^{1/4}h(X_{t_j})}{a_{t_j}}\ge
\frac{t_j^{1/4}}{A_j}\frac{\rho_j^2}{4a_{t_j}}\ge\frac1{8\rho_j}\longrightarrow\infty. $$

In particular for every $m,N$ choose $j$ sufficiently large for the strict exceedance and $t_j\ge N$. On each branch the exceptions for every pair are null under the chosen policy law. Take the countable intersection over the pairs and the two eventwise implications, using the partition. This proves the proposition with precisely the instance of §§1–2.

## 6. Separate finite-prefix and index checks

**Inverting the horizontal edge.** Conditional on a finite prefix including the step, the three subintervals of the fresh $U_i$ have lengths $\pi_i/2,\pi_i/2,1-\pi_i$ independently of the vertical variable. Since $0<s=s_i\le1/2$, $|C(y)|<s$ iff $-s<y<s$. The plus mark ($z-s$) fails precisely for $0<z<2s$; the minus mark ($z+s$) fails precisely for $-2s<z<0$. These intervals are disjoint. Thus

$$ p_i=\frac{\pi_i}{2}\big(1+\mathbf1_{\{z_i=0\ \mathrm{or}\ |z_i|\ge2s_i\}}\big),\qquad
\mathbb P_i(|u_{i+1}|\ge s_i)=p_i+(1-\pi_i)\mathbf1_{\{|z_i|\ge s_i\}}. $$

At a zero step the marked term vanishes. Integrating over each new pair, not over a frozen schedule, gives for every fixed start $r$ and finite $n\ge r$

$$ \mathbb E\prod_{i=r}^n\frac{1-\mathbf1_{D_i}}{1-p_i}=1. $$

Indeed the preceding product is known pre-call and the last factor has conditional mean one; denominators are at least $3/4$. On a miss throughout, the product is at least $\exp(\sum_{i=r}^n p_i)$. Thus the probability of no hit through $n$ and accumulated mass at least $L$ is at most $e^{-L}$. A permanent miss with divergent mass belongs to the liminf of those events, so has probability zero by sending $L$ to infinity. Union over $r$ gives recurrence independently of the stopped-count proof.

**Counting from a paid endpoint, without the integral.** Call $i$ takes $x_i$ to $x_{i+1}$, so an endpoint $t$ includes exactly edges $1,\ldots,t$, and $S_{t+1}$ counts their step mass. On a positive-$w$ finite-energy path take a later tail with $\lambda_i\le1/4$. For large $j$ it starts above $2\rho_j$. Suppose $w_{t+1}\le\rho_j$ for either $t=T_j-1$ or $T_j$. Let $l$ be the first tail call entering $w_{l+1}\le2\rho_j$. Then $w_{l+1}\ge3w_l/4>3\rho_j/2$. Every remaining edge through $t$ has its source on or below that plateau's top, hence moves at most $3\eta_i\beta_j/4$. It follows that $\sum_{i=l+1}^t\eta_i>2A_j/3$. Cauchy–Schwarz in **paid** indices now forces

$$ \sum_{i=l+1}^t e_i>\frac{(2A_j/3)^2}{2\sqrt t}\ge 2/9. $$

Such entries must escape every finite prefix (its minimum $w$ is positive), contradicting the vanishing energy tail if this happens infinitely often. This checks both adjacent destinations directly, without identifying their multipliers or omitting the last call.

**Boundary and selection tests.** Runs of zeros leave the point and cumulative truncated energy unchanged but advance the calendar in $s_i$ and the multiplier. All zeros give no marked hits despite large unmarked states. After any leading zeros a single step $4/\beta_1$ gives vertical proposal $-1/2+2\xi\ge1/2$, including the endpoint tie; horizontal proposals all clip to $-1/2$. For any other huge finite step the single possible exact vertical zero still has conditional probability zero. Finitely many such steps can make the initial clock large, not infinite on the no-zero event; infinitely many saturated energy terms force divergence.

For a conditioning falsifier, use a fair private bit to choose $\eta_1=0$ or $1$, then use step one forever iff $\eta_1=1$ and $G_1^{(1)}=1$, otherwise zero forever. With $\eta_1=1$ one has $s_1=1/2$, $\pi_1=1/4$, $z_1=0$. The three horizontal replies $1,0,1/2$ have masses $1/8,1/8,3/4$. Divergence has probability $1/16$; conditioning on it changes the horizontal mean from $1/2$ to $1$. The proof uses neither this conditioning nor future steps.

For an index falsifier let $L(t)=1+\lfloor\log_2(1+\lfloor\log_2 t\rfloor)\rfloor$ and use $a_t=1/t$ on even $t$, $1/L(t)$ on odd $t$. Consider **only as a test of a shortcut** the unprotected scales $A'_j=2^{2+2^{j^2+1}}\ge4\exp(2^{j^2})$ and $T'_j=(A'_j)^4=2^{k_j}$, $k_j=8+2^{j^2+3}\ge9j$. Then $a_{T'_j}\le\rho_j^3$ but $L(T'_j-1)=1+\lfloor\log_2 k_j\rfloor=j^2+4$. Dividing the shrinking state bound $\rho_j^2/4$ by $a_{T'_j-1}$ gives $(j^2+4)2^{-6j}/4\to0$, even before the paid quarter-root correction. This invalidates the inference from that numerical bound alone, not the oracle theorem. The tail choice in §1 enforces the inequality at the actual destination whatever its parity.

## Independent check and scope

I reconstructed the event without observing a mark: compare the absolute horizontal residual times the committed step to s and intersect with the projected threshold. For either clipping face at least one sign works, even at s equal to one half. If N counts successes and Q sums their predictable probabilities, exp((1−exp(−1))Q−N) is a nonnegative supermartingale by the Bernoulli transform. Fatou excludes bounded N on divergent Q. On the other branch a late first descent below twice the radius retains more than three halves of it. To reach one radius by paid T_j−1 then needs over two thirds of A_j in remaining step mass, costing over 2/9 tail energy. This checks the clock independently. Zeros spend time, a huge jump can reverse but cannot hit the center with positive probability. Conditioning on future energy biases even the first sign; alternating multipliers defeat adjacent-index substitution.

No one event across policies, universal instance across multipliers, IID oracle, contradiction at constant scale, or novelty clearance. The pre-play comparison is separate.

## Source and attribution ledger

Scope: the registered local editions only, before modifying any scale. PDF pages count from the cover. The paper's own X_k is denoted Y_k here so it is not confused with the manuscript's post-call X_t. An index conversion below is bookkeeping, not transfer of a multiplier.

### Ou, Paudice and Wang

Weiming Ou, Andrea Paudice and Xiao Wang, Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD, arXiv:2611.24151v1 [math.OC], 18 Nov 2026, https://arxiv.org/pdf/2611.24151v1 . data/sources/opw.pdf, 38 pages, 425955 bytes, SHA-256 5993026255fe6d8140f9cd9419d2d12b8ba31a395fc5cc46aa30d61aa002b104. Matches research/experiments/square-oracle-multiplier-audit.md:42 and research/proofs/adaptive-endpoint.md:92. No claim about another version.

1. pp.3–5 Assumptions 1–2, (2.1), Definitions 2.1–2.2; Appendix A p.17; p.10 Assumption 6 and Theorem 4.1. Convex real-valued F on real separable Hilbert space; closed convex feasible set with minimizer, Δ=F−min feasible F. Pre-call ℱ_k includes step-selection randomness. Y_1=x_1, Y_k and Γ_k known then; reply G_k known by ℱ_{k+1}, conditional distribution may depend on ℱ_k; Y_{k+1}=Π(Y_k−Γ_k G_k). Independent algorithm seed may be put in ℱ_1. S_fin allows any predictable 0≤Γ_k<∞ with no deterministic cap, not just S_α's 0<Γ_k≤α. Current-response scaling is not generally predictable. E_k G_k∈∂F(Y_k) and E_k‖G_k‖²≤σ² (some σ>0, not a centered bound). There exist one rectangle [−1,1]×[−2,2], nonsmooth F, oracle and start before all S_fin policies and all p>0 such that Δ(Y_k) is not o_a.s.(k^(−1/4) log(e+k)^(−p)). Not-o by Definition 2.2 merely negates probability-one convergence of the ratio to zero. Their explicit strengthening pp.4–5 and proof pp.35–38 give probability-one infinite limsup, simultaneously for p>0 for each fixed policy. Not p=0. Theorem 4.2 instead has a positive log overhead 1/2+η (η>0), not the written square upper.
2. §3.1 p.7 (flat coordinate only), Lemmas B.9–10 pp.21–22 (B.13)–(B.18), Appendix E p.35 (E.1)–(E.3). For j≥1, ρ_j=2^(−3j), R_j=4 exp(2^(j²)), β_j=ρ_j/R_j, T_j^n=ceil(R_j^4) (n a label). ψ(0)=0, ψ=β_1 on [2ρ_1,∞), β_j on [ρ_j/2,2ρ_j], β_{j+1}+(β_j−β_{j+1})(3r²−2r³) for r=4w/ρ_j−1 on [ρ_j/4,ρ_j/2]. φ(v)=∫_0^|v| ψ(w)dw. H_B(w)=∫_w^B ds/ψ(s), 0<w≤B, B≥2ρ_1=1/4. In (E.3), γ_n=1/2, F=γ_n(|u|+φ(v)), start (0,2), Fstar=0 at (0,0); globally Lipschitz with bound √(1+β_1²)/2. Not the smooth §3.1 noisy coordinate or the cubic test times of Appendix C.2.
3. p.35 (E.4)–(E.5). AFTER commitment use a_k^n=√k Γ_k², b_k=min(1/2,a_k^n), d_k=√(1+∑_{i=1}^k b_i), c_k=√d_k, h_k=min(1/2,c_k k^(−1/4)), π_k=min(1/4,Γ_k²/(2h_k²)). Given ℱ_k draw J_k=1,−1,0 with respective probabilities π_k/2,π_k/2,1−π_k and independently ξ_k uniform on [1/2,3/2]. Both are in their ℱ_{k+1}; fresh uniforms are explicit even for fully randomized history dependence. ζ_k=J_k h_k/Γ_k if positive step, zero otherwise. G_k=(γ_n sgn(u_k)+ζ_k,γ_n ξ_k φ′(v_k)), sgn(0)=0. p.36 Lemma E.1 (E.6)–(E.7): conditional support, raw moment ≤49/48<2, convex random losses not asserted i.i.d., v_k never zero a.s. via the atomless multiplier and interior zero. These are not new timing or randomness claims.
4. pp.36–37 Lemmas E.2–3, (E.8)–(E.11); p.18 B.1. The two events are ∑_k √k Γ_k² infinite / finite, NOT a policy split and not an assumption on expectations. Divergence survives truncation; ∑ b_k/d_k diverges, π_k≥b_k/(2d_k). At least one of Π_[−1,1] (z±h_k), z=u_k−γ_n Γ_k sgn(u_k), has magnitude ≥h_k. The event |u_{k+1}|≥h_k has conditional probability ≥π_k/2. Conditional Borel–Cantelli for round events in ℱ_{k+1} gives infinitely many on divergence, up to nulls. The proof bounds (k+1)^(1/4)Δ(Y_{k+1}) below by γ_n min(k^(1/4)/2,c_k) there. This is the state after call k, not after call k+1.
5. pp.37–38 (E.10),(E.12)–(E.13). On finiteness Γ_k→0, A_N=∑_{k<N}Γ_k=o(N^(1/4)). With w_k=|v_k|>0 eventually w_{k+1}=w_k−γ_n Γ_k ξ_k ψ(w_k); (B.13) with γ_n Γ_k ξ_k≤1/2 gives H_2(w_N)≤H_2(w_τ)+(3/2)A_N=o(N^(1/4)). H_2(ρ_j)≥R_j, (T_j^n)^(1/4)/R_j→1 from above, so w_{T_j^n}>ρ_j eventually. Then (T_j^n)^(1/4)Δ(Y_{T_j^n})≥(T_j^n)^(1/4)ρ_j β_j/4≥ρ_j²/4. State Y_{T_j^n} has had T_j^n−1 calls. (B.18),(E.2) multiply this shrinking bound by log(e+T_j^n)^p, obtaining at least 4^p 2^(p j²−6j)/4 for every p>0. The last paragraph actually prints “(77)” on p.38. No identity is assumed for that reference: the displayed (E.13) and the no-hit/recurrence events themselves are independent of p.

### Internal state-clock records and upper control

research/proofs/adaptive-endpoint.md:19,92–104 (§7), adaptive-separation-review.md:7–11,53–65 (§6) already center the actual square at (1/2,1/2), start at centered (1/2,−1/2), clip at ±1/2, use H_{1/2}, keep the step-visible formulas, and allow strictly increasing A_j≥R_j replacing R_j, with β_j=ρ_j/A_j, T_j=ceil(A_j^4), c_{T_j}≤ρ_j³ for prescribed state-index c_n→0. Their e_i,b′_i,d_i,s_i,π_i are OPW's a_i^n,b_i,d_i,h_i,π_i; their a_i is a step, not the requested multiplier. They use the pre-reply field and a first-hit mask (also marked-recurrence.md:15–21). Their shock state x_{i+1} is paid X_i; their flat state x_{T_j} is paid X_{T_j−1}. The historical c_{T_j} check alone does not compare a_{T_j−1} with a_{T_j}. adaptive-separation-review.md:99–105 already warns about conditioning on future steps and reversing the instance/multiplier order. No repeat of a witness experiment or new credit for respacing.

research/proofs/paid-destinations.md:5–29,110–134 and experiments/paid-destination-tail-transfer.md:155–169 give the written control only: the one fixed D2 feedback rule has t^(1/4)h(X_t)→0 a.s. separately for each admissible square instance, with X_t=x_{t+1} after all t calls including zeros. No uniform speed, new policy, converse or pre-play conclusion imported. A post-exit mask is not predictable.

### Li and Orabona

Xiaoyu Li and Francesco Orabona, On the Convergence of Stochastic Gradient Descent with Adaptive Stepsizes, AISTATS 2019, PMLR 89, https://proceedings.mlr.press/v89/li19c/li19c.pdf . data/sources/li.pdf, 10 pages, 407617 bytes, SHA-256 68f1a2775a46dddb05d38e1d0fb1f8004cfda941d675a936edbe233bf1de667d. Matches registration:40; prior comparison research/proofs/predictable-transfer.md:9–13.

- PDF p.1 (2) uses α/(β+∑_{i<t}‖g(x_i,ξ_i)‖²)^(1/2+ε). p.3 §§3–4 conditions on ξ_1,…,ξ_{t−1} and warns in Example 1 about including the current gradient. This gives precedent for the timing. The unconstrained update has no square projection; (3) is coordinatewise.
- pp.4–5 Theorem 1, α,β>0, 0<ε≤1/2, H1–4: bounded-below smooth Lipschitz objective, unbiased gradient, bounded noise. The proof uses (5), divergent step mass and Lemma 1 for gradient convergence to zero a.s., plus liminf t^(1/2−ε)‖∇f(x_t)‖²=0 a.s., not an all-time last-gap rate.
- pp.5–7 Theorem 3, convex, H1,H3,H4′ (smooth, unbiased, exponential squared-noise moment), α,β>0, 0≤ε<1/2, 4αM<β^(1/2+ε). The bound is on E[(f(x̄_T)−f(x*))^(1/2−ε)] for x̄_T=T^(−1)∑_{t≤T} x_t. Proof p.6 conditions before the sample, sums weighted gaps, uses Lemmas 4,8 and (6)–(8), p.7 concludes via Jensen. Neither result gives the requested multiplier guarantee or an opposing lower. Conversely a nonsmooth last-state obstruction with only conditional second moments does not rule out these smooth or averaged results. No missing auxiliary appendix proof is imported.
