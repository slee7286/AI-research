# Which excursion estimates survive publication?

**Decision (written proof, level 2).** Hudiani's published argument does not give the [square-model sufficient direction](../paper/last-iterate-sgd/README.md#question) by direct transfer. Even with no projection correction, no hits and an exact power step, its conditional drift fails. The other, unstopped endpoint proof uses a Taylor bound that can fail **simultaneously for every eligible start** of the final interval. These are counterexamples to importing estimates, not to the source results under their assumptions, nor to the rate. [Trial](../experiments/hudiani-published-excursion-credit.md) · [edition receipt](../experiments/hudiani-published-excursion-credit-sources.json).

## 1. What would have to follow

For each positive finite nondecreasing sequence $L_n$ with $L_n/n$ eventually nonincreasing to zero and $\sum_{n\ge1}1/(nL_n)<\infty$, fix $B_n=(L_n/n)^{1/4}$ and $a_n=1/(nB_n)$ **before** the instance. On $D=[0,1]^2$ start at $(1,0)$. For every globally convex Euclidean 1-Lipschitz $f$ on $\mathbb R^2$ and every adapted oracle, with $x_n$ known and $G_n$ revealed after the pre-query history $\mathcal F_n$, require

$$
 x_{n+1}=\Pi_D(x_n-a_nG_n),\quad \mathbb E_nG_n\in\partial f(x_n),\quad \mathbb E_n\|G_n\|^2\le2.
$$

Here $\Pi_D$ is Euclidean projection, the support is global, and $\mathbb E_n$ conditions on the full history before the response. For $\Delta_n=f(x_n)-\min_D f$ we need, per instance, probability one that **for every** $\eta>0$ there is a finite cutoff after which $\Delta_n/B_n<\eta$ at **every** index. No absorption, IID representation, smooth extension, choice of horizon or shared null set across instances.

## 2. Where the two editions agree

Read Marcel Hudiani, *Convergence Rate for the Last Iterate of Stochastic Gradient Descent Schemes*, CC 2026, LNNS 1949, printed pp. 220–247 (PDF page 1 is p. 220), against arXiv:2507.07281v4. The locators below follow proof content, not the abstract.[85][41]

**Update.** Chapter (1)–(2), pp. 220–221, versus v4 (1.1)–(1.2), p. 1: nonrandom steps, no projection, an IID finite-variance observation with density, independent of the iterate history $\sigma(w_s:s\le t)$. Although (1) prints strictly positive momentum, p. 221 and Proposition 2 p. 226 explicitly use $\beta=0$, included in v4. Grant this specialization throughout.[85][41]

**Inputs.** Assumptions 1–2, pp. 222–223, correspond to v4 Assumptions 2.1–2.2, pp. 3–4. The nonnegative sample losses have uniformly $\gamma$-Hölder gradients, $0<\gamma\le1$, integrable at each point. The mean $F$ attains its minimum. Write $D_t=F(w_t)-F_*$, $g_t=\nabla F(w_t)$ and $H$ for the smoothness constant. The conditional raw moment of order $1+\gamma$ of the sample gradient is bounded by $A D_t+B\|g_t\|^{1+\gamma}+C$ (constant $B$, not our scale). Add sample convexity for the gap result. Equations (3), (5) on p. 222 match (2.1), (2.3) on v4 p. 4: Taylor upper bound and conditional centering. For the latter use independence from the stated past, not just a product marginal with $w_t$.[85][41]

**Output.** Lemma 1, Remark 1 and Theorem 4(2)(b), p. 224, match Lemma 2.5, Remark 2.6 and Theorem 2.7(2)(b), v4 p. 6. With $\tau=\inf\{t>0:D_t=0\}$, the zero-momentum factor is one and the printed almost-sure rate is for $D_{\tau\wedge t}$: little-oh of $t^{\max(p-1,1-(1+\gamma)p)+\epsilon}$. Do not substitute the running minimum in (2)(a). Both theorem statements print $O(t^{-p})$. The SGD proof uses more: Proposition 2 and Corollary 1, pp. 226–228 (v4 Proposition 3.1 and Corollary 3.4, pp. 7–9), ask for $\sum\alpha_t^{1+\gamma}<\infty$, steps at most $\min(1,(HB)^{-1/\gamma})$, nonsummable steps for the corollary and $\Theta(t^{-p})$, $1/(1+\gamma)<p<1$, for its rate. Part 2.a of the corollary is actual but unscaled. The momentum branch, Proposition 3 and Corollary 2, pp. 228–229, still states a stopped rate.[85][41]

**Proof before stopping.** In (7)–(8), p. 226, shift $t-1$ to $n$. The intermediate Taylor line of v4 (3.1), p. 8, is compressed, but the conditional bound and its relaxation (3.2) remain. In our notation the successive upper bounds on $\mathbb E_n[D_{n+1}-D_n]$ are[85][41]

$$
 -\alpha_n\|g_n\|^2+\frac{H\alpha_n^{1+\gamma}}{1+\gamma}
 \begin{cases}
 A D_n+B\|g_n\|^{1+\gamma}+C & (7),\\
 A D_n+2B\|g_n\|^2+2+C & (8).
 \end{cases}
$$

Indeed the mean unprojected displacement is $-\alpha_ng_n$ and the Taylor remainder costs the raw displacement moment. In contrast the distance calculation on p. 227 (v4 p. 8) has a projected analogue without smoothness; see §5.[85][41]

**Use.** Part 2.b, p. 228, splits at a finite hit. On the no-hit branch it sets $Y_t=D_t$, conditions (8) at time $s$, drops the negative term and invokes Lei–Shi–Guo, reference 7, Lemma 13 (bibliography p. 246), where v4 p. 9 uses (3.2) and Lemma C.4. Grant any finite constants in the resulting bound. Even the more flexible input of Lemma 1, p. 224, requires positive adapted $Y$, nonnegative adapted auxiliary $U$, $\sum\alpha_n\mathbb E(Y_n+U_n)<\infty$, and for fixed $s>0$ and all $n\ge s$,[85][41]

$$
 \mathbb E_sY_{n+1}\le(1+c_1\alpha_n^{1+\gamma})\mathbb E_sY_n
       +\alpha_n^{1+\gamma}(\mathbb E_s U_n+c_2).
$$

Appendix A.2, pp. 243–245, (49)–(51), like v4 pp. 24–25, (A.2)–(A.4), starts from this input, multiplying by $(n+1)^r$ with $r<\min(1-p,p(1+\gamma)-1)$. It supplies no replacement drift. Grant the downstream rate argument for this comparison; no inference here takes absolute values of a one-sided bound.[85][41]

## 3. Direct contradiction, independent of the stop

Use the [documented never-hit oracle, §3](stopped-gap-transfer.md#3-a-trajectory-that-never-hits), not a new sample. For $f(u,v)=|u-1/2|$, $L_n=16\sqrt n$, the mass is $\sum n^{-3/2}/16$, $B_n=2n^{-1/8}$ and $a_n=n^{-7/8}/2$. Thus even the power requirement works at $\gamma=1$. Write $X_n=u_n-1/2$. Its radius $d_n=|X_n|=\Delta_n$ is $a_n$ for odd $n$ and $a_n/3$ otherwise. The next two atoms $\pm d_{n+1}$ have conditional mean $m_n=X_n-a_n\operatorname{sign}X_n$. Projection is inactive and the other coordinate stays zero. In particular the mean response is the unique gradient there; the conditional **raw** moment is $1+(d_{n+1}^2-m_n^2)/a_n^2\le2$. Thus the problem is not failure to control a moment, a gradient choice at a kink, or a change of filtration.

Every even update gives $d_{n+1}-d_n\ge a_n/3$, deterministically. But (7) and (8) after substitution would give $-a_n+O(a_n^{1+\gamma})$ since $\|g_n\|=1$. No fixed finite constants work, even on a tail or after dropping the negative term. Even in **total expectation**, the lemma input would force $a_n^{1+\gamma}\mathbb E U_n\ge a_n/6$ for all late even $n$. This contradicts the weighted sum since $a_n^{1+\gamma}\le a_n$ and the even steps have divergent sum. Conditioning earlier cannot help. No future avoidance event was imposed: the hit time is infinite on every path.

On a finite hit it is the observable, not the update, that freezes. The [departure check, §4](stopped-gap-transfer.md#4-what-happens-to-stopping-and-normalization) allows the next actual gap to be $a_1$ with probability one half at an initial optimum. One departure alone says nothing asymptotic, and conditioning a general oracle on future avoidance need not preserve its mean. Neither issue explains the no-hit contradiction. Even the exponent with arbitrary positive slack would not force the endpoint: at $p=7/8$, $\gamma=1$, the scalar sequence $n^{-1/8}$ meets all those slack bounds without being little-oh of $B_n$. That scalar comparison is not an SGD witness.

## 4. Could the unstopped proof bypass this?

Theorem 5, p. 225 and Remark 3, p. 226, treat the actual endpoint at high probability: convex smooth samples with $\gamma=1$, Assumption 3 (bounded sample loss at a minimizer, p. 223), a small nonincreasing step between constant multiples of $t^{-p}$, $1/2<p<1$. The power $\max(p-1,1-2p)$ carries a squared logarithm in $T/\delta$. With uniform constants, summable failure probabilities could give eventual bounds, so the probability label alone is not decisive. Theorem 6, p. 242, (44)–(47), and Remark 7, p. 243, choose a low-gap time $j$ in the final half by weighted averaging. The first bound in (47), before concentration is used to finish the interval estimate, needs[85]

$$
 \Delta_{T+1}-\Delta_j-\sum_{t=j}^T\langle g_t,x_{t+1}-x_t\rangle
 \le (H/2)\sum_{t=j}^T\|x_{t+1}-x_t\|^2.
$$

One bad step need not disprove a bound for a selected interval. Check **all** candidate starts together. Use even $T$ and the same control. Each term in the telescoped residual is exactly $2d_{t+1}$ on a change of sign of $X$ and zero otherwise. Given the past the crossing probability is at least $1/2$: $m_t$ is zero or points opposite $X_t$. For each deterministic suffix of $k$ updates ending at $T$ let $C_k$ count its crossings. Each new factor in $2^{-C_k}$ has conditional expectation at most $3/4$. Iterating forward on this fixed interval and applying Markov gives

$$
 \mathbb P(C_k<k/4)\le (2^{1/4}\cdot 3/4)^k < 0.9^k.
$$

The union over $k\ge64$ costs at most $0.9^{64}/0.1<1/4$. The last update crosses with probability at least $1/2$. Hence with probability at least $1/4$ every suffix has $C_k\ge k/64$ (for shorter suffixes one crossing suffices). No independence or predictable choice of $j$ is needed. For $T/2\le t\le T$, $d_{t+1}\ge a_{T+1}/3\ge a_T/6$ and the displacement is at most $2a_t\le4a_T$. Thus on that event for **every** $j\in[T/2,T]$, $k=T-j+1$, the left side is at least $k a_T/192$ while the right side is at most $8H k a_T^2$. For any fixed $H$ and all large even $T$ this rules out the transferred step even on a proposed event of probability $1-\delta$ for $\delta<1/4$. This attacks the Taylor comparison, not the theorem's final bound.

## 5. Reverse check from the required event

Work backward on an arbitrary instance. A sufficient way to exclude late crossings of a nonnegative adapted $Z_n$ is to find a deterministic subsequence with $\mathbb E Z_n\to0$ and $\mathbb E_n Z_{n+1}\le Z_n+C_n$ eventually, with nonnegative errors of summable expectations. Indeed, multiply by the indicator of no crossing of $\eta$ yet since $n$, measurable **before** the response, and telescope through $N$. The probability of a crossing by $N$ times $\eta$ is at most $\mathbb E Z_n+\sum_{k=n}^{N-1}\mathbb E C_k$. Send $N$ to infinity and take the subsequence. Intersect over reciprocal positive integers. This controls departures as well as first approaches.

For $Z_n=\Delta_n/B_n$, the subsequence is easy: expand the projected square at a fixed minimizer. Nonexpansiveness and conditional support give drift at most $-2a_n\Delta_n+2a_n^2$; $a_n^2\le n^{-3/2}/\sqrt{L_1}$. Hence $\sum\mathbb E Z_n/n=\sum a_n\mathbb E\Delta_n<\infty$. But in §3 the normalized even increases are at least $a_n/(3B_n)=n^{-3/4}/12$, not summable, while $0<Z_n\le n^{-3/4}/4\to0$. Thus this sufficient drift test is not necessary and changing normalization alone does not save it.

The [manuscript](../paper/last-iterate-sgd/README.md#1-a-schedule-for-finite-mass) instead divides the minimum of $f(z)-f_*+\|x_n-z\|^2/(2B_n)$ over $D$ by $B_n$ to get $Z'_n\le Z_n$. The old minimizer is known before the query. Using it in the projected square and at the new scale leaves a distance coefficient with sign $B_n-B_{n+1}-a_n\le0$ eventually: $1\le B_n/B_{n+1}\le1+1/(4n)$ on the tail and $B_n\to0$. The normalized errors are at most $a_n\Delta_n/4+\sqrt2/(nL_n)$, since $a_n^2/B_{n+1}^2=(B_n/B_{n+1})^2/(nL_n)$ and the squared ratio is at most $\sqrt2$. The preceding crossing test applies to $Z'_n$ and Lipschitzness gives $Z_n\le Z'_n+\sqrt{2Z'_n}$. This identifies the missing change of observable, **not** a line supplied by the chapter. The square argument in turn does not prove a momentum theorem or a smooth high-probability rate.

Credit the weighted distance and power-normalization ideas, not the full upper implication from this proof. Revisit for a valid alternative estimate under the pinned model or a defect in the control. No priority conclusion or change to the converse.

## Sources

[41] https://arxiv.org/pdf/2507.07281v4
[85] https://link.springer.com/content/pdf/10.1007/978-3-032-24804-6_13.pdf
