# Does an earlier proof rule out a common schedule?

30 December 2026 · ICML D1 · [trial](../experiments/d1-common-schedule-implication-audit.md) · [editions, searches and control hashes](../experiments/d1-common-schedule-implication-audit-sources.json). Page numbers below are local to the two linked PDFs. The first was an open discovery hit, not a completed proof screen. Its Remark 4 and first bibliography entry identify the second work; we use the author PDF, not assumed journal pagination.[96][97]

## What has to match

Use the [square model and proof](../paper/last-iterate-sgd/square-proof.md). On $D=[0,1]^2$, $x_1=(1,0)$ and $x_{k+1}=\Pi_D(x_k-a_k G_k)$ in Euclidean norm. The gap is $\Delta_n=f(x_n)-\min_D f$ **before** response $n$. The instance is a globally convex 1-Lipschitz function on $\mathbb R^2$ and a fixed protocol. Given pre-response history $\mathcal F_k$ including the point and step, require $G_k$ measurable at $k+1$, $\mathbb E_kG_k\in\partial f(x_k)$ globally, $\mathbb E_k\|G_k\|^2\le2$ a.s.; no independence requirement.

For finite positive nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero write $B_n=(L_n/n)^{1/4}$. Theorem 1 gives a schedule $1/(nB_n)$ attaining $o(B_n)$ a.s. on each instance if $\sum_n 1/(nL_n)<\infty$. The [corollary](../paper/last-iterate-sgd/square-proof.md#corollary-no-common-schedule) asks for

$$
\forall a\in[0,\infty)^{\mathbb N_{\ge1}}\quad
\exists L\text{ of finite mass},\ I:\qquad
\Pr_{a,I}\{\limsup_n\Delta_n/B_n=+\infty\}=1.
$$

The deterministic list may vanish or oscillate arbitrarily. Choose both witnesses before sampling. Neither a different hard problem for each horizon, nonzero probability of failure, a positive finite limsup, nor failure of one sufficient estimate suffices. No event common to different instances is requested.

## Reverse reading: start at the proof, not the rate

**Liu and Yuan.** For the SGD part, Appendix D pp. 19–20 starts (32) with the smooth upper Taylor bound at $x_t-\alpha_t g_t$, the actual unconstrained update (9) p. 5. The distance recursion (33) to an unconstrained minimizer yields summability of $\alpha_t Y_t$ for $Y_t=f(x_t)-f_*$ via Proposition 1. The first insertion of the moment bound on p. 20 needs only an inequality, not the printed equality.[96]

In Assumptions 1–3 pp. 3–4 take general convexity, smoothness, attained global infimum and unbiased gradients with raw second moment bounded by $A Y_t+B\|\nabla f(x_t)\|^2+C$. For the filtration argument take fresh oracle draws or the corresponding conditional assumptions given the past; conditioning just on the current point in the display does not by itself license a larger filtration. The square bound matches the numeric envelope with $(A,B,C)=(0,0,2)$ at queried points but supplies neither the smooth expansion at a kink nor the unprojected step or unconstrained optimum.[96]

Dropping the negative term of (32) gives Lemma 4 (31). It uses positive $\alpha_t\asymp t^{-2/3-\epsilon}$, $0<\epsilon<1/3$: multiply by $(1+t)^{1/3-\epsilon}$ and the additive errors are bounded by a constant times $\alpha_tY_t+t^{-1-3\epsilon}$. The multiplicative excess is summable. Thus the normalized gap converges a.s. to a finite limit, giving the **upper** $O(t^{-1/3+\epsilon})$ in §4.2 Theorem 5 p. 12. This is for each qualifying problem and steps, not a converse for all schedules.[96]

Indeed $\epsilon=1/12$ admits $a_t=t^{-3/4}$ and gives $O(t^{-1/4})=o(B_t)$ for **every** finite-mass profile in that setting: monotonicity and finite mass force $L_t\to\infty$. This comparison is of scales, not a theorem about projected nonsmooth dynamics. Nor can one feed arbitrary $a_t$ as the decreasing positive weights of Lemma 2 p. 5: (7)–(8) control an average and a running minimum, not the last term.[96]

**Agarwal, Bartlett, Ravikumar and Wainwright.** Work backwards from Theorem 1(a)'s proof p. 9. The reduction chooses $\delta=18\varepsilon/c$ for target accuracy $\varepsilon$; (27) trades $T\delta^2$ against dimension. The mixture (16) p. 6, testing reduction (21) p. 7 and Oracle A p. 8 operate on a finite experiment. Making the bound sharp in $T$ changes the bias, hence the problem. The displayed large-packing argument uses $d\ge11$, not two.[97]

This matches pp. 2–4, (1)–(5), Definitions 1–2 and Theorem 1(a) (9): at **each** $T$, supremum over oracles of infimum over methods of supremum over losses of **expected** query-$T$ gap. Use $p=2$, dimension two, Lipschitz and moment parameters one and inscribed box radius $1/2$ after translation. The oracle supplies a noisy value and a subgradient estimate with unbiased value, mean in the subdifferential and raw second moment at most one. Projected SGD from the prescribed corner can ignore values. A lower bound of order $T^{-1/2}$ is smaller than $B_T$, even before asking for a fixed instance or an almost-sure conclusion.[97]

## What does transfer from the averaging proof?

**Claim (written proof, level 2).** For any such $a,L$ let $A_n=\sum_{k<n}a_k$, $e_k=a_k^2\sqrt{k/L_k}$, $E=\sum_k e_k$. If $E<\infty$, the recursion in Liu and Yuan gives a route to

$$
\sum_n\frac{A_n^2}{n^{3/2}\sqrt{L_n}}\le 128\cdot 2^{3/4} E.
$$

This is an alternate check of an existing Hardy estimate, not a new bound. For example, taking $X_t$ to be the indicator of powers of two with weights $t^{-3/4}$ (finite geometric weighted sum, limsup one) already shows why the small average conclusion alone should not be read as last-term decay.

**Input.** Use Lemma 2 (7) and Appendix B (26), pp. 5, 17–18. With $R_t=\sum_{i\le t}\alpha_i$, $Y_1=X_1$, the update and its rearrangement are [96]

$$
Y_{t+1}=(1-2\alpha_t/R_t)Y_t+(2\alpha_t/R_t)X_t,
\qquad R_tY_{t+1}=R_{t-1}Y_t-\alpha_tY_t+2\alpha_t X_t.
$$

**Added substitution.** Take auxiliary weights $\alpha_t=t^{-3/4}$ **independent of the steps**. Then $t^{1/4}\le R_t\le4t^{1/4}$ by monotonicity and integral comparison. Hence $\alpha_t/R_{t-1}\ge 1/(4t)$ from $t=2$ (the printed first denominator in the divergence condition vanishes). Set $X_1=0$ and $X_{k+1}=e_k/\alpha_{k+1}$. Now $Y_2=0$, later weights lie in $[0,1]$ and all terms are nonnegative. Telescope the displayed identity directly to get $\sum_t\alpha_t Y_t\le2E$; this uses $2\alpha_t X_t$, not the subscript 2 in the prose after (26).[96]

**Added lower estimate.** For $2\le i\le n$, factor each update coefficient:

$$
\prod_{j=i+1}^n(1-2\alpha_j/R_j)
=\left(\frac{R_i}{R_n}\right)^2\prod_{j=i+1}^n\left(1-\frac{\alpha_j^2}{R_{j-1}^2}\right)
\ge \frac12\left(\frac{R_i}{R_n}\right)^2.
$$

Indeed $\alpha_j/R_{j-1}\le 1/(j-1)$ and $\prod_{r=i}^\infty(1-r^{-2})=(i-1)/i$. Unroll from $i=2$, with the contribution $2e_{i-1}/R_i$ inserted at update $i$. This gives the **strict** prefix

$$
R_n^2Y_{n+1}\ge\sum_{k<n}R_{k+1}e_k\ge\sum_{k<n}\frac{k^{3/4}a_k^2}{\sqrt{L_k}}.
$$

Cauchy–Schwarz now gives $A_n^2\le4 n^{1/4}\sqrt{L_n} R_n^2Y_{n+1}$. Divide by $n^{3/2}\sqrt{L_n}$ and sum. The cost is at most $64\sum_n n^{-3/4}Y_{n+1}\le64\cdot 2^{3/4}\sum_t\alpha_tY_t$, as claimed.

**Independent check.** Bypass the recursion. Bound $A_n^2$ by $4n^{1/4}\sum_{k<n}k^{3/4}a_k^2$, then sum first over $n>k$ using $L_n\ge L_k$ and $\sum_{n>k}n^{-5/4}\le4k^{-1/4}$. This recovers the sharper $16E$ of [Why one witness applies](../paper/last-iterate-sgd/square-proof.md#necessity). No monotonicity or positivity of the SGD steps was used.

## Can the finite-horizon hard family itself work?

**Alignment.** Translate the half-box in (28) to $D$. Take $c=1/2$, signs $s_i\in\{-1,1\}$ and $0<\delta\le1/4$. Oracle A independently picks a uniform coordinate $i$ and then chooses $c|x_i|$ with probability $1/2+s_i\delta$, otherwise $c|x_i-1|$. The mean of the sampled functions gives (16). Return a global subgradient of the sampled function to SGD; taking conditional expectations of the supporting inequalities makes the response mean a global subgradient of the mean loss. The global loss is convex and $c$-Lipschitz, and the conditional raw second moment is at most $c^2$. This uses the absolute values visible in the rendered (28), not affine extensions or arbitrary normal vectors at the boundary.[97]

Let $z_i=x_i$ for $s_i=1$ and $z_i=1-x_i$ otherwise. Inside the box the gap is $\mu\sum_i z_i$, $\mu=c\delta$: each coordinate's linear coefficient in $x$ is $cs_i\delta$. This exact formula checks the translation and dimension factor.

**Check the strongest finite version.** Lemma 4 p. 8 as printed in this copy gives worst testing error at least $1-\sqrt{8T\delta^2}$. At $T=2,\delta=1/16$, guess the higher bias iff the first bit is one. Both errors equal $7/16$, less than the displayed $3/4$. Do not use that constant or (27) in dimension two. This check concerns this PDF, not other editions or the order in (9).[97]

Instead compare all-positive to all-negative signs with a common sign-blind tie rule. Even revealing all $T$ index/bit pairs allows only a binary test: the adaptive transcript is a function of these and an independent method tape. The one-round affinity (sum of square roots of paired probabilities) is $\sqrt{1-4\delta^2}$; independence raises it to the power $T$. By Cauchy–Schwarz applied to the difference and sum of square roots, total variation is at most $\sqrt{1-(1-4\delta^2)^T}\le2\sqrt T\delta$. For equal priors any test errs on average at least half of one minus this bound, by summing the smaller probabilities. With $\delta=1/(8\sqrt T)$ the error is at least $3/8$. Decoding by the side of $1/2$ of the first coordinate of $x_T$, a mistake costs at least $\mu/2$ in gap. Thus some sign has expected gap at least $3\mu/16$; the **bias depends on the horizon** even in this repaired calculation.

**Fixed-member check (written proof, level 2).** In contrast, one sequence $a_k=k^{-3/4}$ gives gap $O(n^{-3/4}\log n)$ a.s. for each fixed sign vector, fixed bias and any adapted choice of global sampled slopes. In one oriented coordinate write $H_k=s_i G_{k,i}$ and $z_k=z_i(x_k)$. Then

$$
z_{k+1}=\operatorname{clip}_{[0,1]}(z_k-a_k H_k),\qquad |H_k|\le c,
\qquad \mathbb E_k H_k\ge\mu\quad\text{if }z_k>0.
$$

In the interior the mean is exactly $\mu$. At $z_k=1$ the slope of the term centered at that endpoint can only increase from its interior oriented value. At zero we use only boundedness, including at the initial corner.

For a deterministic interval $[l,n)$ in the last half ($l\ge\lceil n/2\rceil$), let $h=n-l>0$. The conditional log moment generating function of the centered $H_k$ is bounded by $c^2 u^2/2$ at argument $u$: value and derivative vanish at zero and the second derivative is a tilted variance on an interval of length $2c$, at most $c^2$. Iterating conditionally with arguments $-u a_k$ and optimizing the exponential Markov bound gives

$$
\Pr\left\{\sum_{k=l}^{n-1} a_k(H_k-\mathbb E_kH_k)\le-\frac\mu2\sum_{k=l}^{n-1}a_k\right\}
\le \exp\left(-\frac{\mu^2(\sum a_k)^2}{8c^2\sum a_k^2}\right)
\le e^{-\mu^2 h/(32c^2)},
$$

since the steps there are within a factor two. Union over at most $2n$ starts and coordinates with $h\ge C\log n$, $C>96c^2/\mu^2$. The probabilities are summable. Almost surely, eventually every such suffix with positive distances up to $n-1$ has net inward displacement at least $(\mu/2)\sum a_k$ before clipping. This simultaneous check avoids conditioning on a future last visit.

If a coordinate never hits zero in $[\lceil n/2\rceil,n]$, lower clipping is inactive and upper clipping only helps. The full half-window displacement then exceeds one eventually, impossible. From the last zero $j<n$ restart with $z_{j+1}\le c a_j$ (if $j=n$ we are done). A long remaining suffix cannot increase that distance; a short one costs at most $C\log n$ steps of size at most $c(2/n)^{3/4}$. This proves the claim, hence $o(B_n)$ for every admissible profile on that instance. Fixing a member of this family cannot witness failure for every schedule. This neither excludes other oracles for the same objectives nor converts a per-instance event to an event over all protocols.

## Joint implication and attribution

| Input | What is already supplied | First additional inference and limit |
|---|---|---|
| Liu–Yuan Theorem 5, (31)–(33) [96] | Last-gap upper in the smooth unprojected regime | No reversal for the square. Zeros and sparse lists need not fit the power hypothesis. |
| Liu–Yuan Lemma 2, (7), (26) [96] | Averaging identity and summable weighted average term | Encode shifted energies, bound the product **below**, then use Cauchy–Schwarz. This recovers an already credited prefix estimate, not the diagonal. |
| Agarwal et al. Theorem 1(a), (16), (21), Oracle A, (28) [97] | Expected minimax obstruction with a tolerance parameter | Global translation is legal; fixing the parameter leaves a family beaten by one schedule. No a.s. recurrence follows. |
| [Square proof](../paper/last-iterate-sgd/square-proof.md#necessity) | Infinite-energy and slow-movement witnesses; shorter prefix proof | Still need the weight change and one new attainable target in the finite-energy branch of this deduction. |

**Close the interfaces.** Fix $a$. Test $L_n^0=\log n\,(\log\log n)^2$ from 16 on, constant earlier. It has finite mass by integral comparison, and the log derivative of $L^0_n/n$ with respect to $\log n$ tends to $-1$. If $E$ there is infinite, invoke **Infinite energy** at this pilot itself: the marked responses have raw moment at most two and clipped increases at arbitrarily late steps for every integer mark on a countable intersection of full events.

Otherwise $H=\max(1,\sup_k a_k)<\infty$ since $a_k\le\sqrt E B_k^0$. In the prefix bound rewrite the tail summand as

$$
\frac{[(\log n/n)^{1/4} A_n]^2}{n\log n\log\log n}.
$$

The **new** weights sum to infinity; pilot mass does not. Thus the bracket has liminf zero. For fixed $j\ge1$ choose successively larger $N_j\ge16$ with $D_j=(j^2\log N_j/N_j)^{1/4}\le1/j$ and $D_j A_{N_j}\le1/j$ (the product is $\sqrt j$ times the bracket). Set $1/L_n=\sup_j\min(1,N_j/n)/(j^2\log N_j)$. It is positive, bounded and nonincreasing; $n/L_n$ increases weakly and at $N_j$ is at least $D_j^{-4}$. Bounding the supremum by a sum, each plateau and tail cost at most $(2+\log N_j)/(j^2\log N_j)$ together. This gives one finite-mass profile with $B_{N_j}\le D_j$ and $\liminf B_n A_n=0$.

Apply **Slow movement** with that $H$ and the new profile regardless of its energy. Finite total movement (including all zeros) uses one affine loss; otherwise the single integrated supremum of translated slopes built on a further subsequence gives $\Delta_{n_j}\ge jB_{n_j}$ with exact gradients from $(1,0)$. Both choices precede draws. This uses the square lemmas, not the corollary as a premise.

**Decision.** Retain the [short consequence](universal-schedule.md) with its existing dependencies. Neither screened proof supplies the full inference as read, even though one supplies useful algebra. This is a route-specific attribution result, not a logical independence theorem, novelty clearance, or a second mechanism. The alternate derivations are by the same integrator, not specialist review. Reclassify on an aligned proof or a shorter joint implication supplying the missing selection and fixed-instance steps.

## Sources

[96] https://proceedings.mlr.press/v178/liu22d/liu22d.pdf
[97] https://alekhagarwal.net/CameraReady_IEEE.pdf
