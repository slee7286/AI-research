# Which targets are attainable? A comparison of six statements

28 December 2026 · [Registration](../experiments/attainable-envelope-priority-crosswalk.md) · [edition, retrieval and search log](../experiments/attainable-envelope-priority-crosswalk-sources.json) · [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion)

**Decision.** Retain the criterion as a synthesis. None of these statements gives both implications in our model, explicitly or by changing variables. The closest new projected theorem has the right projection and second moment but takes a supremum **at each time**. The closest series theorem has the right schedule quantifier but a different gap scale and oracle. This is a comparison, not a priority certificate. The [short joint deduction](fixed-law-frontier.md) remains a substantive objection to originality, including for the extension to private schedule laws.

## 1. What would count as a match?

Take finite positive nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero. Put $B_n=(L_n/n)^{1/4}$ and $S=\sum_n 1/(nL_n)=\sum_n 1/(n^2B_n^4)$. A shift from $n$ to $n+1$ is immaterial **for this rate**: eventually $(n/(n+1))^{1/4}\le B_{n+1}/B_n\le1$. It does not turn a supremum at each time into a pathwise statement.

The square is $[0,1]^2$, the start $(1,0)$ and the objective convex and globally 1-Lipschitz on the plane. At step $n$ the pre-response history contains the current point and step. The next-measurable response has conditional mean in the global subdifferential and conditional raw second moment at most two. Subtract step times response and project in Euclidean norm. Let $Y_n$ be the actual last objective gap to the constrained minimum divided by $B_n$.

- Finite $S$: there exists one deterministic infinite schedule of finite nonnegative steps (ours is $1/(nB_n)$), chosen for the target **before** the instance, such that on each instance $Y_n\to0$ almost surely. Hence the same holds with convergence replaced by boundedness. The event and bound can depend on the instance and trajectory.
- Infinite $S$: for every such schedule there is one instance, including the oracle protocol, fixed before play, with $\Pr(\limsup_n Y_n=\infty)=1$. This rules out either guarantee. The **negation of attainable almost-sure big-O** needs only positive probability of infinite limsup for that instance. Negating almost-sure little-o needs only positive probability of positive limsup. Neither negation alone supplies the stronger witness.

All finite prefixes have finite gaps and positive denominators. Thus a.s. big-O for one instance is equivalent to $\sup_n Y_n<\infty$ almost surely, or to a bound on that supremum with arbitrarily high confidence using a deterministic multiplier **for that instance**. This last reformulation does not allow the multiplier to be moved before the instance.

## 2. Two translations of the exact profile theorem

Li, Chen and Wang (LCW), v1, 8 September, (1) p. 1, Definitions 2.1–2.2 and profile class p. 3, Theorem 2.3 and Corollary 2.4 p. 4, Theorems 3.4 and 4.1 and Remark 4.2 pp. 5–6.[2] Fix smoothness, initial radius and noise parameters. They use a smooth convex function with attained minimum on a real separable Hilbert space, unconstrained SGD from time zero, independent fresh seeds and conditionally centered noise with a norm-sub-Gaussian bound given past seeds. The response is measurable at the next step. This is not raw second-moment control for nonsmooth projected SGD.

For positive eventually nondecreasing $h=o(\sqrt n)$, their test is $\sum_j h(2^j)^{-2}<\infty$. It is equivalent to existence of one infinite deterministic schedule independent of horizon, instance and confidence, such that for each $\alpha\in(0,1)$ a finite $C_\alpha$ works on **every** LCW instance: with probability at least $1-\alpha$ the gap at every $n\ge1$ is at most $C_\alpha\min(1,h(n)/\sqrt n)$.[2] The probability is per instance. Theorem 4.1 even allows confidence dependence in the necessity argument.[2]

**Match the sum.** Set $h(n)=\sqrt{L_n}$. It meets both profile conditions. For $m=2^j$,

$$
 \frac{1}{2L_{2m}}\le \sum_{n=m}^{2m-1}\frac1{nL_n}\le \frac1{L_m}.
$$

Summing and shifting one block proves both directions without smooth variation, including arbitrarily long plateaus. The boundary is eventually $B_n^2$, not $B_n$. Finite mass therefore buys a.s. big-O of $B_n^2$ in the LCW class (let the error probability decrease for the same schedule), hence little-o of $B_n$. Infinite mass rules out their uniform boundary at $B_n^2$, not even a uniform one at $B_n$. Conversely, the identity $L=h^2$ returns an admissible target up to a finite prefix only when $h^2/n$ also eventually decreases weakly to zero; LCW do not require this extra monotonicity.

**Match the gap instead.** The required profile $h(n)=\sqrt n B_n=(nL_n)^{1/4}$ is nondecreasing and $o(\sqrt n)$. Its dyadic terms are bounded by $2^{-j/2}/\sqrt{L_1}$. Thus **every** target under review passes the LCW test at its own gap scale. Indeed their Corollary 2.4 permits a smaller attainable profile, hence a.s. little-o at this scale there.[2] Conversely, any eventually comparable profile has the same convergent dyadic test by comparison. Take $L_n=1$: our mass diverges. Notation or a constant factor cannot repair the mismatch.

**Adversarial reread.** Starting from the raw definitions and display instead of the layout extraction, the order on p. 4 is schedule, confidence, multiplier, infimum over instances, probability of a joint event.[2] At fixed confidence, failure for every multiplier can select a different instance for every multiplier. For example, a family of deterministic normalized sequences with a single spike of height $m$ at time $m$, one sequence per positive integer $m$, has this failure yet each converges to zero. This is a logical test of the inference, **not** an SGD construction. Even a common instance failing each bound with probability greater than a fixed $\alpha$ need only have infinite supremum with probability at least $\alpha$ by continuity from above. The fixed Gaussian example in the LCW proof is not a statement of the required projected obstruction; see the [proof-level audit](fixed-law-frontier.md#1-compare-the-events-before-comparing-the-series).

## 3. Closest new projected comparison

Filippo de Feo, v1 submitted 24 December (manuscript dated 22 December), §1.1 (1.1)–(1.4), Theorem 1.1 pp. 1–2, §2.1 (2.2)–(2.3) p. 3.[85] Here the step sequence really is infinite, deterministic and nonnegative. The set is nonempty closed convex in finite dimensions, the start deterministic and feasible, and the objective $G$-Lipschitz and $\mu$-strongly convex **on the set**. Projection is explicit. Given earlier responses the mean is a relative subgradient and the raw second moment is at most $G^2$. There are no independence requirements on these subgradients. Time $t$ is after $t$ updates from $x_0$.[85]

- **Upper.** One schedule controls the supremum of expected last gaps by $C\log(t)/t$ at every $t\ge2$.[85] For our entire family the ratio to $B_t$ is at most $C L_1^{-1/4}\log(t)/t^{3/4}\to0$, even for divergent mass. That is a statement about expectations on a different class. Markov's bound at $L=1$ gives a nonsummable majorant for fixed normalized exceedances. Failure of that argument does not disprove an a.s. result.
- **Lower.** For every schedule, infinitely many $t$ have a deterministic worst-case gap at least $c\log(t)/t$.[85] In the second extraction, (1.4) places the supremum inside the sequence; (2.3) chooses the problem *after* $t$ and $m\le t/2$, allowing dimension up to $m+2$.[85] This is not an infinite sequence of violations on one fixed square. Even ignoring that order, the displayed lower scale divided by $B_t$ tends to zero. It cannot certify positive normalized limsup at our scale.

## 4. Other overlaps and exclusions

**Actual projected average.** Bonnerjee and Ramdas v1, 16 October, §9.4 p. 54, and v2, 30 October, (11) p. 13, Table 6 p. 51 and §9.4 (43)–(44) p. 57.[88][86] For differentiable convex objectives on a closed convex set with a minimizer, predictable positive observable steps and conditionally unbiased gradients, (43) controls a squared distance plus **twice the accumulated weighted gaps at pre-update points**. The stitched bound (44) additionally uses bounded radius and sub-Gaussian process control.[86] Table 6 gives $Z_{t,4}=\sum_{s\le t}\eta_s(F(x_{s-1})-F^*)/\sum_{s\le t}\eta_s$.[86] Isolating a single term loses the total-weight normalization. Neither an attaining last-gap schedule at each admissible target nor an obstruction for all schedules is stated there. The last-point RSI argument instead imposes growth and bounded stochastic gradients (§3.1, (12) p. 14).[86]

**Clipping.** Peng, Tang and Jia v1, 24 October, Theorems 3 and 5, Definition 4, pp. 11–12 (8), (11); v4, 14 November, Assumptions 1–2 p. 5, Theorems 2 and 4 and Definition 3, pp. 7–8 (5)–(6), (8)–(9).[87][31] Unconstrained smooth convex, attained minimum, bounded initial distance, one fresh response with conditional mean gradient and bounded centered $p$-moment given past and independent coins. The multiplier may use the **current** gradient. At $p=2$ the confidence-independent clipping schedule controls all post-step gaps at $O(t^{-2/5}\log^4 t)$ a.s., hence little-o of every $B_t$ there.[31] The lower bound for a faster exponent, even with a one-dimensional IID witness, gives probability above $\delta$ of **some** crossing for each rule, constant and log power.[31] It neither applies to arbitrary projection nor gives recurring crossings on one instance. The polynomial threshold is not a summability test.

**Confidence cost.** Siddharth Agrawal, Zenodo v1, 24 December, §1.1, Definition 1 and (1)–(3) pp. 1–2, Theorems 2–4 (5)–(6) pp. 3–4.[30] Same smooth unconstrained setting and centered moment convention, with confidence-indexed gradient-only rules. At finite variance, exponent $r$ between $2/5$ (excluded) and $1/2$ (included) costs optimal confidence exponent $(5/2)(r-2/5)$ for the **fixed-time** post-step gap. Theorem 3 supplies an upper rule with confidence input; Theorem 4 permits confidence, time and instance to follow the proposed family and constants.[30] One cannot decrease the error probabilities across times as though the different rules generated a common trajectory. Neither direction is the a.s. criterion.

**Nearest oracle.** Ou, Paudice and Wang v1, 18 November, Assumptions 1–2, (2.1), Definition 2.1 pp. 3–4 and Assumption 6, Theorems 4.1–4.2 p. 10.[1] The projected convex setting with conditional raw moments is close. Their lower statement fixes a box and protocol before even predictable policies, but excludes a.s. little-o at $n^{-1/4}\log^{-p}(e+n)$ for $p>0$. Their deterministic construction suffices for log powers above one half.[1] Neither settles even the intervening log powers by simple comparison. The [earlier proof audit](criterion-implication.md) explains why the ingredients nonetheless deserve credit.

## 5. Residual risk

All six relevant texts predate the 27 December repository checkpoint of the three-way statement; this dates a comparison, **not** public priority. For the two revised works we checked both v1 and the latest edition listed. This internal two-extraction review establishes material differences in the cited statements, not the absence of a short deduction from their proofs, nor novelty against uninspected texts. De Feo's §1.2 p. 2 and bibliography p. 10 point to Jain–Nagaraj–Netrapalli and Kornowski–Shamir.[85] Treat those as leads only. A directly covering primary theorem, or a new version changing a decisive quantifier, would reopen this decision. No new SGD theorem or formal check here.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/pdf/2609.08537v1
[30] https://zenodo.org/api/records/25608491/files/confidence_cost.pdf/content
[31] https://arxiv.org/pdf/2610.33381v4
[85] https://arxiv.org/pdf/2612.41420v1
[86] https://arxiv.org/pdf/2610.23570v2
[87] https://arxiv.org/pdf/2610.33381v1
[88] https://arxiv.org/pdf/2610.23570v1
