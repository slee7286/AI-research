# Why the original hard example admits escape

[Proposition 2](../paper/last-iterate-sgd/README.md#proposition-2-why-the-fixed-example-cannot-just-be-reused) · [trial](../experiments/opw-escape-attribution-audit.md) · [editions and search limits](../experiments/opw-escape-attribution-audit-sources.json) · 28 December 2026

**Decision.** Treat this as a short deduction, not an independently original construction. A deterministic comparison trajectory replaces the earlier look-ahead over inverse levels. Its gap sets the steps so that distance decrease pays for exactly the energy charged by the noise. The formula for the steps is our substitution, not a quotation or a claim to priority. Written proof, level 2.

## 1. Which example, and in what order?

**Imported.** Ou, Paudice and Wang (OPW) v1, pp. 3–4, (2.1), Definition 2.1; p. 10, Assumption 6 and Theorem 4.1; §3.1 p. 7; Appendix E pp. 35–36, (E.3)–(E.7).[1] Start $X_1=(u_1,v_1)=(0,2)$, use Euclidean projection onto $[-1,1]\times[-2,2]$ and minimize $F(u,v)=(|u|+\phi(v))/2$ with minimum zero at the origin. Use the **flat coordinate only** from p. 7, not the smooth first coordinate there.

For clarity, $\phi(v)=\int_0^{|v|}\psi(s)\,ds$. At levels $i\ge1$ take $\rho_i=2^{-3i}$ and $\beta_i=(\rho_i/4)\exp(-2^{i^2})$. The slope is zero at zero, $\beta_1$ above $2\rho_1$, and $\beta_i$ on $[\rho_i/2,2\rho_i]$. On $[\rho_i/4,\rho_i/2]$ interpolate from $\beta_{i+1}$ to $\beta_i$ by $3r^2-2r^3$ with $r=4s/\rho_i-1$. Lemma B.10, p. 21, (B.14)–(B.16) gives $0<\psi(s)\le\min(s,1)$ for positive $s$, $0\le\psi'\le1$, convex $C^2$ potential and clock $C(w)=\int_w^2 ds/\psi(s)$.[1]

The profile and oracle **rule** are fixed first. Write $a_k=\Gamma_k$ for the step, not OPW's energy term. After selecting it, set exactly as in (E.4)–(E.5):[1]

$$
 e_k=\sqrt{k}a_k^2,\quad b_k=\min(1/2,e_k),\quad d_k=(1+\textstyle\sum_{i=1}^k b_i)^{1/2},\quad
 h_k=\min(1/2,\sqrt{d_k}k^{-1/4}),\quad \pi_k=\min(1/4,a_k^2/(2h_k^2)).
$$

Given pre-call $\mathcal F_k$, draw $J_k=+1,-1,0$ with probabilities $\pi_k/2,\pi_k/2,1-\pi_k$ and independently $\xi_k$ uniform on $[1/2,3/2]$. The response, measurable at $k+1$, is

$$
 G_k=(\operatorname{sgn}(u_k)/2+J_kh_k/a_k,\ \xi_k\phi'(v_k)/2),\qquad X_{k+1}=\Pi(X_k-a_kG_k).
$$

Use zero for the noise quotient at zero step and $\operatorname{sgn}(0)=0$. Symmetry and unit multiplier mean give a conditional subgradient; the second moment is at most $1/4+1/2+13/48=49/48$ by (E.6).[1] The distribution depends on the steps; nothing is made IID. We seek **one** deterministic positive bounded sequence for this profile such that $\sum e_k<\infty$ and $n^{1/4}F(X_n)\to0$ almost surely. No common schedule for all profiles, no step chosen after a draw and no oracle substitution.

## 2. What is already in the proofs?

- **OPW alone.** Theorem 4.1 rules out almost-sure little-o at $n^{-1/4}\log^{-p}(e+n)$ for each $p>0$, not at $p=0$. Appendix E, (E.10)–(E.13), pp. 37–38 bounds the clock **from above** for finite energy and gives a sparse lower certificate. It cannot simply be reversed. Nor can the divergent-hazard implication (E.11) or Lemma B.1 p. 18 be reversed. Instead use the definitions, the *other* endpoint of the integral in Lemma B.9 p. 21, and a scalar distance difference. These suffice with the elementary choice below.[1]
- **Siegel and Wojtowytsch (SW) v1 alone.** For convex flow with a minimizer, Lemma 2.3 and Corollary 2.4 p. 6 give integrable objective gap and little-o of inverse time. With $x(0)=2$, $x'=-\psi(x)$, separation gives elapsed time $C(x)$; the trajectory stays positive since $\psi(x)\le x$. Thus the continuous area is $\int_0^2\phi(s)/\psi(s)\,ds\le2$. This is the area in the [older level proof, §5](criterion-implication.md#5-stronger-test-the-actual-hard-example-admits-an-escaping-schedule), not yet an energy allocation in iteration time.[1][2] Indeed for $q_m=2^{-m/4}$ and $H_m=\int_{0<s\le2:\,\phi(s)\ge q_m}ds/\psi(s)$, summing the geometric tail under the integral yields $\sum q_m H_m\le2/(1-2^{-1/4})$. The inverse construction in Lemma 2.7 pp. 8–9 builds a potential for a prescribed decay; Example 2.9 p. 11 chooses a slow curve against a proposed improvement. Neither selects steps for this given potential. Lemmas 3.1 and 3.3 pp. 13–15 use fixed steps, with smoothness and, in the stochastic case, multiplicative noise. They do not cover the kink and its additive shocks.[2]
- **Jointly.** Use only SW Lemma 3.1 **proof Step 2** p. 14 before summation and the decreasing-series observation just before Corollary 3.2.[2] The first is a one-step squared-distance inequality, valid for each step separately. Apply it to a deterministic scalar trajectory for $\phi$, not to the stochastic process. The first addition is to choose the comparison step proportional to its own precomputed gap divided by $\sqrt k$. This makes the summand proportional to $e_k$; no interchange of schedule and sample quantifiers is needed.

## 3. Short implication on one sequence

**Choice and substitution.** Set recursively

$$
 y_1=2,\qquad g_k=\phi(y_k),\qquad a_k=\frac{g_k}{2\sqrt k},\qquad
 \eta_k=a_k/8,\qquad y_{k+1}=y_k-\eta_k\psi(y_k).
$$

Only the fixed function enters this recursion. Induction gives $0<y_{k+1}\le y_k\le2$, $0<a_k\le k^{-1/2}$, since $g_k\le y_k$ and $y_{k+1}\ge7y_k/8$. This is in OPW's $S_1\subset S_{\rm fin}$. On every path with all multipliers in range, the real flat iterate stays in $(0,2]$ (the next value is at least $v_k/4$), so projection there is inactive. By (B.13) with Lipschitz constant one and $\eta_k\le1/8$, and then monotonicity of $\psi$ on the actual step,[1]

$$
 C(y_{k+1})-C(y_k)\le 2\eta_k=a_k/4
 \le (v_k-v_{k+1})/\psi(v_k)\le C(v_{k+1})-C(v_k).
$$

Consequently $C(y_n)\le\sum_{k<n}a_k/4\le C(v_n)$ and $\phi(v_n)\le g_n$; the clock is decreasing in position.

**One-step estimate.** SW's distance inequality at minimizer zero gives[2]

$$
 y_k^2-y_{k+1}^2\ge 2\eta_k g_k-\eta_k^2\psi(y_k)^2
 \ge \eta_k g_k=e_k/4,
 \qquad e_k=\frac{g_k^2}{4\sqrt k}.
$$

Here $\eta_k\le g_k$ and $\psi\le1$. Thus $\sum e_k\le16$. The sequence $e_k$ is decreasing, so $ke_k\to0$, i.e. $k^{1/4}g_k=2\sqrt{ke_k}\to0$. In particular $y_k\to0$, hence $C(y_k)\to\infty$ since $\psi(s)\le s$. The steps have divergent sum despite finite energy.

**Offsets.** For any fixed integer $j\ge0$, at $n=2^{m+1}$ we have $g_n/q_{m+j}=2^{(j-1)/4}n^{1/4}g_n\to0$. Thus $\sum_{k<2^{m+1}}a_k/4\ge H_{m+j}$ eventually, even on arbitrarily long plateaus. Above the initial gap the level cost is zero. Throughout $2^{m+1}\le n<2^{m+2}$ the flat loss is then at most $q_{m+j}$, so its scaled value is at most $2^{(2-j)/4}$. The cutoff may depend on $j$; the sequence never does. This is prefix clearance, not an assumption that each block alone must finance the entire clock.

**Shocks and recovery.** For $k\ge16$, $h_k\ge k^{-1/4}$, so $\pi_k\le e_k/2$ directly from (E.4).[1] The expected number of shocks is finite by summing the conditional probabilities. Almost surely, eventually $J_k=0$. Since $\phi$ is 1-Lipschitz, $g_{k+1}\ge g_k-\eta_k\ge15g_k/16$, hence $a_{k+1}\ge15a_k/(16\sqrt2)>a_k/2$. After shocks stop, whenever $|u_k|>a_k$ its magnitude decreases by $a_k/2$. It must enter $|u_k|\le a_k$ because the steps sum to infinity. Inside, even with an overshoot or exact zero, $|u_{k+1}|\le a_k/2\le a_{k+1}$. Thus $n^{1/4}|u_n|\to0$. Both estimates hold on the same event of probability one; the result follows for the half-sum.

## 4. Backward falsification check

Independent calculation by the integrator, not another reviewer. Fix the event of all multipliers in support and finitely many shocks. Its complement is null by a countable union and the tail bound $\Pr(\exists k\ge N:J_k\ne0)\le\sum_{k\ge N}e_k/2$ for $N\ge16$. No independence across events is needed. If the scaled gap were at least $\epsilon>0$ arbitrarily late, then at least one unhalved coordinate would reach that scaled threshold arbitrarily late.

1. **Flat.** Without clocks, $x\mapsto x-\eta_k\psi(x)$ is increasing on the positive interval by (B.14). The actual subtraction coefficient is at least $a_k/4$, so induction gives $v_k\le y_k$. Without SW, factor the scalar difference: $(y_k+y_{k+1})\eta_k\psi(y_k)\ge\eta_k\phi(y_k)=e_k/4$ by convexity. A bad $n$ forces $g_k\ge\epsilon n^{-1/4}$ throughout $\lceil n/2\rceil\le k\le n$, hence that energy tail is at least $\epsilon^2/8$, impossible. This checks every iterate, not just a level crossing, without inferring a gap from a gradient norm.
2. **Kink.** A late bad $n$ has $|u_n|>a_n$. Work backwards to a fixed time after the last shock. At each step the previous magnitude must exceed $a_k$ (otherwise the next would be at most $a_k/2$), hence equals the next magnitude plus $a_k/2$. This would require unbounded magnitude in the unit interval. Independently, finite total steps would force $y_n\ge2\prod_{k<n}(1-a_k/8)$ bounded away from zero since the factors are at least $7/8$, contradicting finite energy and positive slope away from zero.

All offsets work on this same event, or equivalently by countable intersection. There is no simultaneous probability assertion over schedules. Attaining little-o without the logarithm need not attain little-o after division by a positive log power. **Reopen** for a changed primary law, a faulty comparison or a closer explicit result. This example alone cannot refute a different universal hard instance. The synthesis, rather than a new escape technique, still needs a publication case.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/pdf/2310.17610v1
