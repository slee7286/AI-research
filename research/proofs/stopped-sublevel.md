# A low sublevel suffices for every late iterate

## Scope and controls

Fix a positive finite nondecreasing sequence $L_i$ for $i\ge1$ with $L_i/i$ eventually nonincreasing to zero and $\sum_i 1/(iL_i)<\infty$. Put $B_i=(L_i/i)^{1/4}$ and choose **before the instance** the deterministic horizon-free steps $a_i=1/(iB_i)$. The target is $\Delta_i=f(x_i)-f_* = o(B_i)$ almost surely, separately on each instance below. This is just sufficiency, not a claim about a common event, a schedule for all profiles or a new rate.

In any finite-dimensional Euclidean space, take a nonempty closed convex set $D$, a fixed $x_1\in D$ and a globally convex Lipschitz real function $f$ attaining $f_*=\min_D f$ at some $x_*$. Use a finite Lipschitz bound $K>0$ (even a constant function permits this). With the iterate known in the pre-response filtration $\mathcal F_i$, write $\mathbb E_i$ for conditioning there. The raw $G_i$ is $\mathcal F_{i+1}$-measurable, $\mathbb E_i G_i\in\partial f(x_i)$ globally and $\mathbb E_i\|G_i\|^2\le M<\infty$ almost surely for one constant $M\ge0$. Set $x_{i+1}=\Pi_D(x_i-a_iG_i)$. No independence, diameter or pathwise response bound is assumed.

**Closest proof lines.** Ou, Paudice and Wang (OPW), v1 pp.3–4, 10, Assumptions 1–2 and 6, (2.1), Theorem 4.2 [1]: specialize to this geometry and take their raw moment bound at least $M$. Their theorem treats a particular logarithmic family, not the step prescription above. Retain the minimizer square and weighted gap in (4.1)–(4.3), pp.11–12. They next track a Moreau envelope: Lemma B.7, (B.10)–(B.11) on p.20 leads to (4.4); Lemma B.3 and the envelope error from Lemma B.6 (B.8) give the normalized conclusion on p.12.[1] This comparison is of the displayed proof, not a claim of absence elsewhere. See the [edition and search record](../experiments/stopped-sublevel-full-class-sources.json).

**Compare the strongest local control.** The [pre-change proof §1](https://github.com/slee7286/AI-research/blob/72fc4c5efd145843b60fdeffab902449176d0408/research/paper/last-iterate-sgd/README.md#L69-L108) and [envelope audit](diameter-free-envelope.md) already cover this exact scope. After the common weighted sum they test the old proximal minimizer at the new parameter, use a signed cancellation, normalize, select a small deterministic subsequence in expectation, stop at one threshold and transfer back to the gap. A comparison with OPW's stated rate alone would miss this control.

The [square deduction](square-criterion-coverage.md#what-survives-before-taking-expectations) uses the standard pre-expectation square also in Parletta, Paudice and Salzo v2, Lemma 3 (3.2), **not** their clipped algorithm or expectation conclusion. It takes level $\epsilon B_{4N}$, uses bounded geometry and sums miss probabilities. Here the test is whether projection at level $\epsilon B_N$ and pathwise entry remove those restrictions without replacing them with another unproved lemma. The [square extract](../paper/last-iterate-sgd/main-proof.md) is a separate control.

## Proof on the full class

### 1. Finite total weighted gap

For any nonempty closed convex $S$ here, squared distance to a given point has a unique minimizing point in $S$ by coercivity, continuity and strict convexity. Testing along the segment from $p=\Pi_S x$ to $y\in S$ gives $\langle x-p,y-p\rangle\le0$. Using this in both directions at two inputs gives $\|p-p'\|^2\le\langle p-p',x-x'\rangle$, hence nonexpansiveness and measurability. This will apply twice, even for unbounded sets.

By the tower property $\mathbb E\|G_i\|^2\le M$. Since $d_i=\|x_i-x_*\|$ satisfies $d_{i+1}\le d_i+a_i\|G_i\|$, finite induction puts $d_i,x_i$ in $L^2$; $0\le\Delta_i\le Kd_i$. For any $\mathcal F_i$-measurable square-integrable $z\in D$, $f(z)$ is integrable and so is $\langle G_i,x_i-z\rangle$ by Cauchy–Schwarz. Expand the distance to $z$ before projection, then condition and use the global supporting inequality:

$$
\mathbb E_i\|x_{i+1}-z\|^2
\le \|x_i-z\|^2-2a_i\langle\mathbb E_iG_i,x_i-z\rangle+M a_i^2
\le \|x_i-z\|^2-2a_i(f(x_i)-f(z))+M a_i^2. \tag{1}
$$

We have $a_i^2=i^{-3/2}/\sqrt{L_i}\le i^{-3/2}/\sqrt{L_1}$. With $z=x_*$, (1) makes
$$
 d_i^2+2\sum_{j<i}a_j\Delta_j+M\sum_{j\ge i}a_j^2
$$
a nonnegative integrable supermartingale. Only its expectation bound is needed: monotone convergence on the **partial sums** gives $2\mathbb E\sum_i a_i\Delta_i\le d_1^2+M\sum_i a_i^2<\infty$. Thus the weighted tail vanishes almost surely. No assertion of monotonicity for the realized gaps or distances is needed.

### 2. Every late block has an entry

Fix rational $\epsilon>0$. For dyadic $N=2^j$ beyond the monotonicity cutoff let $b=\epsilon B_N$ and
$$
 C_N=\{z\in D:f(z)-f_*\le b\}.
$$
This deterministic closed convex set contains $x_*$. It is used only in the proof. Let $\tau$ be the first $i\in\{N,\ldots,2N-1\}$ with $x_i\in C_N$, or $\infty$ if absent. On a miss,
$$
 \sum_{i=N}^{2N-1}a_i\Delta_i\ge\epsilon\sum_{i=N}^{2N-1}\frac{B_N}{iB_i}\ge\epsilon/2.
$$
This contradicts a vanishing tail if misses occur arbitrarily late. Entry is therefore eventual on the event in step 1. We do **not** condition the next estimate on this event.

### 3. The cost of leaving

Within one block put $z_i=\Pi_{C_N}x_i$, $V_i=\|x_i-z_i\|^2$. Then $z_i$ is measurable at $i$ and $\|z_i-x_*\|\le d_i$, $V_i\le d_i^2$. Inside the set $z_i=x_i$; outside, $f(z_i)<f(x_i)$. Minimize the next distance against the **same set**, using the old $z_i$ in (1):
$$
 \mathbb E_i V_{i+1}\le\mathbb E_i\|x_{i+1}-z_i\|^2\le V_i+M a_i^2. \tag{2}
$$

Let $T=4N$, $h=b/K$ and $\sigma$ be the first $i$ with $\tau\le i\le T$ and $V_i\ge h^2$, again infinite for no crossing or no entry. Both times are stopping times: entry up to $i$ and any crossing since entry up to $i$ use only observed iterates. Thus $I_i=1_{\{\tau\le i<\sigma\}}$ is known **before** $G_i$. Multiply the increment in (2) by $I_i$, take expectations and sum. On a visit the sum of realized increments telescopes from $V_\tau=0$ to $V_{\sigma\wedge T}$, and on a miss it is zero. The terminal value is nonnegative even without an exit, so
$$
 h^2\Pr(\sigma\le T)\le\mathbb E\sum_{i=N}^{T-1} I_i(V_{i+1}-V_i)
 \le M\sum_{i=N}^{T-1}a_i^2. \tag{3}
$$
The update **into** an exit is paid, not deleted; there is no cap on its realized size. When $\tau=N$ payment starts immediately, and if $\tau=2N-1$ the first paid update still precedes $2N$.

### 4. From the block to each output

For $N\le i\le4N$ the two monotonicities give
$$
 1\le B_N/B_i\le(i/N)^{1/4}\le\sqrt2,\qquad
 \frac{a_i^2}{B_N^2}\le\frac{a_i^2}{B_i^2}=\frac1{iL_i}.
$$
Hence (3) costs at most $(MK^2/\epsilon^2)\sum_{i=N}^{4N-1}1/(iL_i)$ in probability. Each update belongs to at most two such blocks: its dyadic left endpoints lie in $(i/4,i]$. The resulting series is finite. First Borel–Cantelli needs no independence, so only finitely many exits occur almost surely.

Together with step 2, on all sufficiently late blocks every $2N\le i\le4N$ satisfies
$$
 0\le\Delta_i\le f(z_i)-f_*+K\sqrt{V_i}<2b\le 2\sqrt2\,\epsilon B_i.
$$
The next output interval begins at $4N$, so there is no seam or omitted subsequence. Intersect these probability-one events over positive rational $\epsilon$ **for this instance**. Nonnegativity gives $\Delta_i/B_i\to0$. The constants $K,M$ never enter the schedule. For $M=0$ the raw response vanishes almost surely at all steps and the support at the start already certifies optimality; a zero Lipschitz constant makes all gaps zero.

## Second derivation and boundary tests

**Frozen process.** Independently of the increment telescope, set $Y_i=0$ before entry, $Y_i=V_i$ from entry until just before exit, and $Y_i=V_\sigma$ from an exit through $T$. This is adapted and integrable (bounded by a finite sum of integrable $V_j$). We have $Y_N=0$ even if entry is immediate. Given $\mathcal F_i$:

- Still waiting: $Y_{i+1}=0$ even if the next point enters, since its distance is then zero. A missed window leaves the process off permanently.
- Already exited: $Y_{i+1}=Y_i$.
- Active: $Y_{i+1}=V_{i+1}$ whether or not the next iterate exits. Thus (2) applies, not a bound conditional on survival at $i+1$.

Consequently $Y_i+M\sum_{j=i}^{T-1}a_j^2$ is a supermartingale on this finite interval. Comparing initial and terminal expectations and using $Y_T\ge h^2 1_{\{\sigma\le T\}}$ recovers (3)'s probability bound. This checks stopping by a second argument using the same drift, not a second referee.

**A legal terminal overshoot.** Take $D=[0,\infty)\times\mathbb R$, $f(u,v)=u$, $x_1=(7/4,0)$, $L_i=i$ up to 8 then $\sqrt{8i}$ (finite mass by the power tail). For $N=2$, $\epsilon=1/4$, $K=1$ we have $B_i=1$ on the block and $C_N$ is an unbounded strip. Use the first unit vector except at step 7. There take first component $1-R,1+R$ with probabilities $1/(2R^2)$ each, otherwise 1; second component zero throughout. A fresh draw gives conditional mean the first unit vector and raw second moment 2. The first coordinates at times 2, 3 are $3/4,1/4$, hence entry at the last eligible index, and times 4 through 7 are at zero. For $R=15$ the negative response sends the terminal coordinate to 2 with probability $1/450$, giving $V_8=49/16$ versus $h^2=1/16$. The expected cost $49/7200$ is below $2/49$, the budget for that one update. Increasing $R$ permits arbitrarily large overshoot. A pathwise upper cap or a rule paying only through $\sigma-2$ would fail here, not (3).

**Profile corners.** On $4^j\le i<4^{j+1}$, $j\ge0$, set $L_i=2^j\min(i/4^j,2)$. It rises then stays flat, matching the next initial value. The ratio $L_i/i$ is first constant then falling, including across the seam, and at most $2^{-j}$. The mass per block is at most $3\cdot2^{-j}$. Both equality in the lower ratio bound and equality in the upper power comparison are possible; no strict decrease or smooth interpolation is needed. Even an abrupt initial jump is harmless: reduce $L_1$ alone to any smaller positive number. Late arbitrary upward jumps of $L$ are not admissible since eventually $L_{i+1}/L_i\le1+1/i$.

## Choice of proof

Cancel the common square, finite-time integrability, summability and supporting inequalities. The following compares actual remaining obligations, not page counts.

| Issue | Short envelope control | Fixed sublevel |
|---|---|---|
| Auxiliary optimization | Minimize the penalized loss; prove uniqueness, continuity and integrability of the old minimizer. | Project onto another closed convex set. Same projection fact as for the algorithm; domination by $d_i$ suffices. |
| Drift and scale | Compare two smoothing parameters, absorb the signed change, then pay the normalizer increment and scaled noise. | Use (1) unchanged: the objective difference has the right sign. Two endpoint inequalities bound the cost and gap. |
| From small gaps to a tail | Harmonic weighted bound, deterministic subsequence in mean, stopped normalized process and infinite-horizon passage. | A missed window pays a fixed amount. One finite stopped sum per block; must check entry timing, bounded overlap, Borel–Cantelli and coverage. |
| Output | Recover the original gap using both the proximal value and penalty. | Lipschitz bound at the same projection as in (2). |

**Adopt for §1.** Block bookkeeping replaces, rather than eliminates, a stopping argument. The gain is that no second optimization principle, changing-parameter estimate, normalized drift or small-mean subsequence is needed. The only probabilistic imports beyond elementary conditional expectation are monotone convergence for nonnegative sums and the first Borel–Cantelli implication for a summable series of probabilities. No new source-dependent lemma is needed. This is a short recombination at **maturity 2** (written proof), not novelty clearance, machine verification or an upgrade to necessity. Keep the envelope as a check. A failed drift, charge, or coverage step would reverse the substitution pending repair; an earlier matching argument would change attribution, not invalidate the bound.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
