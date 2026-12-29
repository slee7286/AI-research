# Why normalization cannot rescue the raw-gap recurrence

29 December 2026 · ICML D1 · [frozen test and receipts](../experiments/hudiani-stopped-gap-transfer.md) · [manuscript](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass)

**Direct transfer fails.** Even on the unit square with a pure power step, an admissible oracle can force a first-order increase of the actual gap on every even step, on every path, **without ever hitting the minimum**. So removing the stopping rule is not the missing argument. The distance estimate and the normalization idea survive, but they need a different quantity between them. This is a written counterexample to a proof input (level 2), not to the source theorem in its own model or to the desired rate.

## 1. Which step has to transfer?

The search lead is *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, not Hudiani.[3]
We use Marcel Hudiani, *Convergence Rate for the Last Iterate of Stochastic Gradient Descent Schemes*, arXiv:2507.07281v4, 9 March 2026, the last version listed at access.[1][2]
Crossref also lists a 2026 chapter, pp. 220–247; its text was not checked and no locators are transferred to it.[9]

- On p. 1, (1.1) allows $0\le\beta<1$ and (1.2) explicitly takes $\beta=0$: $w_{t+1}=w_t-\alpha_t\nabla\ell(Z_t,w_t)$ without projection. The IID finite-variance data sample has a density and is independent of $\mathcal F_t=\sigma(w_s:s\le t)$ (also Table 2, p. 3); the step is nonrandom.[1]
- Assumption 2.1 (pp. 3–4) requires uniformly $\gamma$-Hölder sample gradients, $0<\gamma\le1$, integrability at each point and attainment. Assumption 2.2 (p. 4) controls the conditional $(1+\gamma)$ moment by an affine combination of gap and gradient norm to that power. Part 2 requires convex sample losses.[1]
- Theorem 2.7(2)(b), p. 6, gives at zero momentum the almost-sure $o(t^{\max(p-1,1-(1+\gamma)p)+\epsilon})$ for $F(w_{\tau\wedge t})-F_*$, where $\tau=\inf\{t>0:F(w_t)=F_*\}$, not an entrance into a positive-width band. The running minimum in (2)(a) is different.[1]
- The theorem prints $O(t^{-p})$, $1/(1+\gamma)<p<1$; the SGD route, Corollary 3.4(2)(b), pp. 8–9, and Lemma 2.5, p. 6, use $\Theta(t^{-p})$. Proposition 3.1, p. 7, asks for $\ell^{1+\gamma}$ steps and $\alpha_t\le\min(1,(L B)^{-1/\gamma})$ throughout (source constants); the corollary also requires nonsummable steps.[1]

**Backward trace.** Write $D_t=F(w_t)-F_*$ and reserve $U_t$ for the auxiliary variable called $Z_t$ in Lemma 2.5, not a sample. The proof on p. 9 separates finite hits (stopped value then zero) from no hit (stopped and actual paths agree). It conditions (3.2) at $s\le t$, shifting the index by one, discards the negative gradient term and invokes C.4, p. 27, to reach a recurrence with constant error coefficient.[1]
The relevant input, relaxed even to allow the auxiliary term of Lemma 2.5, is

$$
 \mathbb E_s D_{t+1}\le(1+c_1\alpha_t^{1+\gamma})\mathbb E_s D_t
 +\alpha_t^{1+\gamma}(\mathbb E_s U_t+c_2),\qquad
 \sum_t\alpha_t\mathbb E(D_t+U_t)<\infty. \tag{H}
$$

Here $c_i$ are finite positive constants and $U_t\ge0$ is adapted. The source lemma requires positive $D_t$ and says “For a fixed $s>0$”; the contradiction below needs only the consequence in **total expectation**, even for one fixed $s$.[1]

Where do the two inputs come from?

1. **Gap drift.** Independence from the full past in (1.1), not merely a product marginal with the current point, gives the conditional centering used at (2.3). The uniform sample regularity passes to the mean (C.1 p. 26; locally the gradient is dominated by its integrable value at a fixed point plus a deterministic Hölder bound). The upper Taylor estimate (2.1), C.2 p. 27, integrated along the step, gives (2.5)–(2.6) p. 5 and the first substantive inequality in (3.1) p. 8.[1]
   With $g_t=\nabla F(w_t)$, before the moment majorant this is
   $$
   \mathbb E_t(D_{t+1}-D_t)\le
   \langle g_t,\mathbb E_t(w_{t+1}-w_t)\rangle+
   \frac{L}{1+\gamma}\mathbb E_t\|w_{t+1}-w_t\|^{1+\gamma}.
   $$
   The unprojected mean displacement is $-\alpha_t g_t$. Assumption 2.2 and the power majorization near (2.4) yield the form of (3.2). C.4 controls a gradient **difference** to power $(1+\gamma)/\gamma$ via a convexity residual; at an unconstrained optimum the gradient vanishes. For $\gamma=1$ this gives the squared-gradient bound, and for smaller $\gamma$ a constant plus a multiple of the gap suffices by $u^2\le1+u^{(1+\gamma)/\gamma}$. We need no particular printed constants.[1]
   For the unconstrained bound directly, take a step of length $(\|g_t\|/L)^{1/\gamma}$ along $-g_t/\|g_t\|$ in the Taylor estimate when $g_t\ne0$ and $L>0$. The decrease is at least $\gamma\|g_t\|^{(1+\gamma)/\gamma}/((1+\gamma)L^{1/\gamma})$, hence no larger than the gap. Neither feasibility of that step nor a vanishing gradient at a constrained minimizer is automatic.
2. **Weighted sum.** Proposition 3.1(1),(3), pp. 7–8, uses (3.3) and Proposition 2.4 (Gronwall, Appendix A.1 p. 24 and B.2 p. 26), then the minimizer square below (3.4). The running-gradient minimum in (3.4), the C.3/C.7 argument of Corollary 3.4(1) and the critical-point argument of (2)(a) are not the rate step in (2)(b).[1]
   We take the square **before** bounding the squared sample gradient. A conditional $(1+\gamma)$ moment with $\gamma<1$ alone does not by itself bound the second moment. No such upgrade is needed here.
3. **Other branch.** The heavy-ball argument (3.5)–(3.6), (3.9)–(3.11), pp. 9–10 and Corollary 3.7, pp. 11–12, uses the same smooth descent and Lemma 2.5 on $F(z_t)-F_*+\|v_t\|^2$; at zero momentum $z_t=w_t$ and $v_t=w_t-w_{t-1}$. Even granting this specialization without using constants singular at zero, the velocity correction cannot supply (H) below.[1]

## 2. Substitution before stopping

Fix any positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero and $\sum 1/(nL_n)<\infty$. Before the instance choose $B_n=(L_n/n)^{1/4}$, $r_n=1/B_n$, $a_n=r_n/n$. Fix a nonempty closed convex set in finite dimensions, a fixed feasible start, a convex $H$-Lipschitz objective with minimizer $x_*$ there, and $x_{n+1}=\Pi_D(x_n-a_nG_n)$. Given the pre-response history containing point and step, the conditional mean is a subgradient and $\mathbb E_n\|G_n\|^2\le V$; the next history includes the response. The goal is $\Delta_n/B_n\to0$ almost surely for **each** instance, $\Delta_n=f(x_n)-f(x_*)$.

The useful square on p. 8 transfers as an inequality.[1]
Projection fixes any feasible comparison point $z$. Expanding before projection and using support **after** conditioning yields

$$
 \mathbb E_n\|x_{n+1}-z\|^2\le\|x_n-z\|^2-2a_n(f(x_n)-f(z))+Va_n^2. \tag{S}
$$

This holds for any square-integrable $z$ known before the response. Indeed $\|x_{n+1}-x_*\|\le\|x_n-x_*\|+a_n\|G_n\|$ gives finite-index square integrability; Cauchy–Schwarz controls the product. Take $z=x_*$, sum expectations, and use $a_n^2\le n^{-3/2}/\sqrt{L_1}$ to get $\sum a_n\mathbb E\Delta_n<\infty$. Also $\sum a_n=\infty$ since $r_n\to\infty$.

For (3.1), projection gives $\|x_{n+1}-x_n\|\le a_n\|G_n\|$, so the conditional power remainder **if available** costs at most a constant times $a_n^{1+\gamma}V^{(1+\gamma)/2}$. It does not give the mean displacement identity (at zero on the half-line, equally likely responses $\pm1$ have mean zero but mean displacement $a_n/2$). More fundamentally, Lipschitz convex support is a **lower** bound, not the needed Taylor upper bound. The Lipschitz upper estimate $H\sqrt V a_n$ in conditional expectation costs at least a harmonic series after division by $B_{n+1}$ when its coefficient is positive. This alone would only be a failed estimate.

**Rates.** The power multiplier of (A.2), p. 24, has exponent $0<r<\min(1-p,p(1+\gamma)-1)$, using the strict inequalities there.[1]
Our $a_n=n^{-3/4}L_n^{-1/4}$ need not be comparable to any power (take $L_n=\log^2(n+1)$). Even if $a_n\asymp n^{-p}$ then $r_n\asymp n^{1-p}$ is an endpoint. Instead let $q=r_{n+1}/r_n$; eventually $1\le q\le(1+1/n)^{1/4}\le1+1/(4n)$. Thus the multiplier change costs at most $a_n\Delta_n/4$. The normalized constant cost in (H) would be proportional to

$$
 r_{n+1}a_n^{1+\gamma}=q n^{-(2+3\gamma)/4}L_n^{-(2+\gamma)/4}.
$$

At $\gamma=1$ it is summable, and its gap and auxiliary multiples are covered by the weighted sum since $r_{n+1}a_n$ is bounded. This need not hold for the constant cost at $\gamma=1/2$ with the log example. The obstruction next holds **even** for $\gamma=1$, pure power steps, positive gaps and inactive projection.

## 3. A trajectory that never hits

Use the manuscript square from $(1,0)$ and $f(u,v)=|u-1/2|$. Fix $L_n=16\sqrt n$, so $B_n=2n^{-1/8}$, $a_n=n^{-7/8}/2$ and the mass is $\sum n^{-3/2}/16$. Write $X_n=u_n-1/2$ and keep $v_n=0$. Prescribe

$$
 |X_n|=d_n=\begin{cases}a_n & n\text{ odd},\\ a_n/3 & n\text{ even}.\end{cases}
$$

Initially $X_1=d_1=1/2$. At each update set $m_n=X_n-a_n\operatorname{sign}X_n$. Using a fresh uniform draw, choose $T=+d_{n+1}$ with probability $(1+m_n/d_{n+1})/2$, and $-d_{n+1}$ otherwise. Return $G_n=((X_n-T)/a_n,0)$. This is a fixed time-and-state rule, not a choice made after observing future iterates.

- On odd steps $m_n=0$; on even steps $|m_n|=2a_n/3\le a_{n+1}=d_{n+1}$ since $(n/(n+1))^{7/8}\ge2/3$ for $n\ge2$. Both probabilities are legal. The proposed next coordinate $1/2+T$ is feasible, so $X_{n+1}=T$ exactly. Off the reachable states one can just return a deterministic subgradient of norm at most one.
- $\mathbb E_nT=m_n$, so the mean response is the global subgradient $(\operatorname{sign} X_n,0)$. The raw moment is $1+(d_{n+1}^2-m_n^2)/a_n^2\le2$ by conditional variance. Independently expanding the two atoms gives $2b-b^2+(d_{n+1}/a_n)^2$ for $b=d_n/a_n\in\{1,1/3\}$, again at most two. The objective is globally convex and 1-Lipschitz, with minimum zero. Every visited point is differentiable for this objective.
- The actual gap is deterministic, strictly positive and has $\sum a_n\Delta_n\le\sum a_n^2<\infty$. But on **every even step**,
  $$
  \Delta_{n+1}-\Delta_n=a_{n+1}-a_n/3\ge a_n/3.
  $$
  In fact the linear term in (3.1) here is exactly $-a_n$, since projection is inactive and the gradient has norm one. The remainder would be $O(a_n^{1+\gamma})$ for any fixed positive Hölder exponent at most one, by the moment check. This contradicts the displayed rise on every sufficiently late even step.

  Even discarding the linear term does not repair the estimate. For any $0<\gamma\le1$, (H) in total expectation would force $a_n^{1+\gamma}\mathbb E U_n\ge a_n/6$ eventually on even indices: the fixed coefficients contribute $o(a_n)$. This is impossible since $a_n^{1+\gamma}\le a_n$, $\sum a_n\mathbb E U_n<\infty$, and the even steps have divergent sum. In particular this tests the permitted power $p=7/8$ at $\gamma=1$. Adding squared velocity cannot help: $\|x_n-x_{n-1}\|^2\le4a_{n-1}^2=o(a_n)$, so the same first-order increases remain.

**Independent normalized check.** On even indices the increase of $\Delta_n/B_n$ is at least $a_n/(3B_n)=n^{-3/4}/12$. Even a one-sided conditional increment bound for this normalized gap with any nonnegative errors of summable expectations is impossible. Nevertheless $0<\Delta_n/B_n\le n^{-3/4}/4\to0$. There is no contradiction: convergence does not require summable positive increments. This rules out the raw-gap recurrence, not a schedule, still less every schedule.

## 4. What happens to stopping and normalization?

For a finite first exact hit the source freezes the **observable**, not the SGD update (Remark 2.6 p. 6 and Corollary 3.4 p. 9).[1]
For example, take the same steps on the square and $f(u,v)=|u-1|$. At the initial minimizer an equiprobable horizontal response $\pm1$ has mean zero, a valid subgradient, and raw moment one. Thereafter take a deterministic subgradient, zero at a minimum. With probability one half the next gap is $a_1$ although the stopped gap is zero. This checks nonabsorption only. On the event of no hit the values agree pathwise, but one cannot condition the oracle on future avoidance by default. In §3 avoidance is certain, so neither that difficulty nor any restart at an exact hit explains the failure.

Appendix A.2 multiplies by the next power in (A.2) and uses a positive record-minimum subsequence on p. 25. The running-minimum rate there, attributed to Knopp, follows directly under the power hypotheses: multiply the minimum through $t$ by $\sum_{i=\lceil t/2\rceil}^t\alpha_i\gtrsim t^{1-p}$ and bound by the weighted tail. A zero makes the record minimum uninformative about later times.[1]
We do not use the absolute-value passage after (A.3): an upper bound on a signed conditional difference does not bound its absolute value. Also retain the summable constant cost from (A.2) when summing; (A.3)–(A.4) display the auxiliary variable without that constant.[1]
For example a negative signed difference can have arbitrary magnitude under an upper bound of zero. We do not import a limit via dominated convergence on p. 25, or infer convergence merely from bounded expectations.[1]
No verdict on the full source theorem is needed. If a one-step inequality holds at **each current history**, an unstopped repair is routine. With power steps and the strict exponent above, $t^{r-1}=O(\alpha_t)$ and $t^r\alpha_t^{1+\gamma}=O(t^{r-p(1+\gamma)})$ is summable and eventually bounded by a multiple of $\alpha_t$ (the exponent is below $-1$). Thus (H) at $s=t$ would give summable expected positive drift **bounds** for $t^rD_t$, with $\sum_t\mathbb E[t^rD_t]/t<\infty$. The finite-horizon argument below works also with zeros. A bound conditioned at just one early time would not license multiplying by later survival indicators.

**Prior normalization.** Hudiani explicitly follows Liu and Yuan in Appendix A.2, p. 24 (reference 9, p. 29).[1]
In the JMLR edition, Lemma 19 (37), pp. 29–30, already treats nonnegative adapted $Y_t$, $\alpha_t=\Theta(t^{-2/3-\eta})$, $0<\eta<1/3$, $\sum\alpha_tY_t<\infty$ almost surely and one-step conditional drift with a quadratic cost. The proof charges the growth of $t^{1/3-\eta}$ to $\alpha_tY_t$ and applies Proposition 2, p. 8, to obtain almost-sure convergence of the product; the stated bound is big-O.[11]
A positive limit would contradict the weighted sum by harmonic divergence. Their Theorem 13 p. 18 and its SGD application (38)–(39), pp. 30–31, use smoothness for the raw gap and a minimizer square for the weighted sum (Assumptions 1, 3 with zero curvature and 4, pp. 6–7). The proof writes conditioning on the current point at (38); here we establish drift given the whole pre-response history, not an upgrade from point conditioning.[11]
Even at $\eta=5/24$, which matches §3, (37) on the raw gap fails. The antecedent for normalization is real; it does not supply the missing inequality.

## 5. Reverse check against the manuscript

Start from the desired event. For the constrained envelope $Y_\lambda(x)=\min_{z\in D}\{f(z)-f_*+\|x-z\|^2/(2\lambda)\}$, write $Z_n=Y_{B_n}(x_n)/B_n$. At the minimizing $w$ the two nonnegative terms separately cost at most $Y_{B_n}(x_n)$, hence

$$
 0\le\Delta_n/B_n\le Z_n+H\sqrt{2Z_n}.
$$

We need $Z_n\to0$. Since $Y_{B_n}(x_n)\le\Delta_n$, (S) already supplies $\sum_n\mathbb E Z_n/n<\infty$. Thus some deterministic $j\to\infty$ have $\mathbb E Z_j\to0$. Given $\mathbb E_n Z_{n+1}-Z_n\le C_n$ eventually with $C_n\ge0$ adapted and $\sum\mathbb E C_n<\infty$, stop at $\sigma=\inf\{k\ge j: Z_k\ge\varepsilon\}$. Summing conditional increments against $1_{\{\sigma>n\}}$ through $N-1$ gives

$$
 \varepsilon\,\mathbb P(\sigma\le N)\le \mathbb E Z_{\sigma\wedge N}
 \le\mathbb E Z_j+\sum_{n=j}^{N-1}\mathbb E C_n.
$$

This includes hits at entry and overshoots. Let $N\to\infty$, then take the chosen $j$; infinitely many hits have probability zero. Intersect over positive reciprocal integers. This is one event for all indices of the original path per instance, with no random restart. Alternatively Proposition 2 of Liu and Yuan with zero multiplier increment and no subtracted term gives convergence, and harmonic summability forces the limit to vanish.[11]

**Where does that drift come from?** At $x=x_n$, $\lambda=B_n$, $\mu=B_{n+1}$, the old $w$ exists uniquely by continuity, coercivity and strict convexity on the closed convex feasible set. Testing at $x_*$ bounds $\|x-w\|\le\|x-x_*\|$; at fixed parameter this ensures bounded minimizers along converging inputs, and every subsequential limit minimizes at the limit. Hence $w$ is continuous in $x$, known and square integrable. Testing at $x$ gives $f(x)-f(w)\ge\|x-w\|^2/(2\lambda)$. Apply (S) at $w$, not just $x_*$, and test this **same** point at the new scale and next iterate. The unnormalized coefficient of $\|x-w\|^2$ in the drift bound is

$$
 \frac{1}{2\mu}-\frac{1}{2\lambda}-\frac{a_n}{2\lambda\mu}
 =\frac{\lambda-\mu-a_n}{2\lambda\mu}\le0
$$

eventually since $\lambda-\mu\le\lambda/(4n)\le a_n$. On dividing the new bound by $\mu$ and allowing for the old multiplier, take

$$
 C_n= a_n\Delta_n/4+Vq^2/(2nL_n),\qquad
 a_n^2/B_n^2=1/(nL_n),\qquad q^2\le\sqrt2.
$$

This is summable in expectation. No independence, smooth sample, bounded diameter, pathwise drift or absorbing hit was used. In §3 even the envelope values are small enough for this change to matter: testing at the center gives $Z_n\le d_n^2/(2B_n^2)\le1/(2nL_n)$.

**Credit boundary.** The fixed-minimizer square extends by elementary algebra, and changing the multiplier is a short adaptation. But inserting a moving feasible comparator, paying for its changing scale and converting back using the retained penalty **replace** (3.1); they are not substitutions into its raw-gap recurrence. Neither Part 2.b on p. 9 nor the branch on p. 12 supplies that replacement.[1]
The [earlier projection and smoothing comparison](pre-opw-envelope-chain.md#3-combining-the-earlier-estimates) and [closed-domain reconstruction](diameter-free-envelope.md) already account for it. Keep the short joint deduction, not separate novelty. Reopen for a different authenticated proof controlling excursions without (H), a revised edition with a matching argument, or an error in the witness or transfer. No lower-bound, priority or external-review inference.

## Sources

[1] https://arxiv.org/pdf/2507.07281v4
[2] https://arxiv.org/abs/2507.07281
[3] https://arxiv.org/html/2611.24151
[9] https://api.crossref.org/works/10.1007/978-3-032-24804-6_13
[11] https://www.jmlr.org/papers/volume25/23-1436/23-1436.pdf
