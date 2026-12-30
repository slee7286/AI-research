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

## Sources

[96] https://proceedings.mlr.press/v178/liu22d/liu22d.pdf
[97] https://alekhagarwal.net/CameraReady_IEEE.pdf
