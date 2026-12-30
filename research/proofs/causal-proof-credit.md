# Can the delayed-update proofs already pay the chain cap?

[Registered comparison](../experiments/colt-causal-proof-credit.md) · [Searches, editions and page checks](../experiments/colt-causal-proof-credit-sources.json) · 30 December 2026 UTC

## Common experiment

Take known $T=m^2$ for integer $m\ge16$. Fix a table of loss pairs $\ell_t\in\{0,1\}^2$ and dates $t\le b_t\le T$ before the learner's independent coins. At the end of $k$ disclose the labels and both losses for exactly the labels with $b_t=k$. Before action $t$ the learner has its tape, past actions and the timed batches through $t-1$, including absences. There is no other signal, even of the scalar loss or current delay. Reports do not depend on play.

Let $g_t=\ell_{t1}-\ell_{t2}$ and $x_t$ be the marginal probability of expert one on a fixed table. Expected regret equals $\sum_t x_t g_t-\min(0,\sum_t g_t)$. Thus the comparator is the better fixed expert **of this table**, not the expert minimizing prior mean loss. The target is one policy per horizon, no prior or schedule input, with a universal $O(\sqrt{T\log T})$ bound on every retained table.

Use Gatmiry and Schneider, (3), PDF p. 6: on $S_t=\{s:b_s<t\}$ minimize $\sum_C\|\lambda_C\|_2$ over nonnegative rows supported on maximal chains, with each column summing to one. Retain precisely $UB(S)\le2\sqrt T$. A chain requires $b_s<t$ for every pair $s<t$ in it. The graph is given in that work (p. 1); Algorithm 1 takes it and a feasible allocation (p. 7). We import the program, not a policy. The simplex comparator in (1), p. 4, has the same value.[2]

Write $P=\sum_s(b_s-s)=\sum_t|\{s<t:b_s\ge t\}|$, counting each pending decision once. Page numbers below are PDF pages, not volume pages.

## Causal controls before taking absolute values

| Control | Information and play | Comparison on a fixed input |
|---|---|---|
| Quanrud–Khashabi (QK), pp. 2–4 [11] | $d_s=b_s-s+1$, $D_Q=T+P$; take an affine loss $\ell_{t2}+xg_t$ on $[0,1]$. After play project $x_t-\eta\sum_{b_s=t}g_s$ once. | Any fixed $y$, hence a winning endpoint; rounding by an independent coin preserves mean loss. No prior. Fixed parameter; optimal printed tuning uses total delay. |
| QK, pp. 6–8, 12–13, 16 [11] | Perturbed leader uses costs delivered through $t-1$ plus uniform noise. Delayed mirror descent accumulates delivered subgradients in the dual. No future graph. | Any fixed action, in expectation for perturbations. Signed scalar costs work for Theorem 3.1, not directly for B.1. |
| van der Hoeven et al. (VH), pp. 4–8 [15] | $d_s=b_s-s$, $o_t=S_t$, $m_t=[t-1]\setminus o_t$, $D=P$. (1) minimizes estimated cumulative loss on $o_t$ plus a fixed regularizer. Assume known $T,D,d_{\max}\ge1$ for tuning on nontrivial schedules. | Fixed $u$ for the generic decomposition; in §4 the best fixed action for oblivious losses. With two unit vectors, Algorithm 1 samples with mean $w_t$; derive the selected coordinate from each full report using the saved action and propensity. No prior. |

**Projected gradient.** Put $x_{k,s}=x_k-\eta\sum_{r<s:b_r=k}g_r$; this is an unprojected point inside the calculation, not a decision. Theorem 2.1, (2) on p. 4, bounds regret by

$$
 (2\eta)^{-1}+\eta T/2+\sum_s g_s(x_s-x_{b_s,s}).
$$

Expanding squares in batch order and projecting only at the end verifies the sign. Equations (3)–(4) on p. 5 charge movement by intervening updates instead. The resulting scale is $1/\eta+\eta(T+D_Q)$. Remark 2.3 explicitly invites a sharper signed argument; orthogonality is not automatic here.[11]

**Leader and mirror.** Compare the delivered and full past leaders with the same perturbation distribution. Their signed expected difference in current cost, delivered minus full, is bounded by $\epsilon\|\sum_{s<t:b_s\ge t}c_s\|_1\|c_t\|_\infty$ by Lemma 3.3. Grant this stronger line before replacing the norm by a count. The uniform cubes of side $1/\epsilon$ mismatch on at most an $\epsilon\|\text{shift}\|_1$ fraction by coordinate union; the diameter bound controls the remaining cost difference in either direction.[11]

Lemma 3.4 on p. 8 prints the opposite sign from the final comparison and the displayed prefix there uses $s+d_s\le t$. We use the algorithm on p. 6, the p. 2 delivery convention $s+d_s-1\le t$ and the symmetric comparison above. Thus even with consistent indices the count costs $\epsilon P$ on top of the undelayed comparison in Lemma 3.2. Theorem 3.1 reports order $1/\epsilon+\epsilon D_Q$; doubling as discussed on pp. 3 and 6 addresses knowledge of the total, not the size of the bound.[11]

For mirror descent retain the exact split (9) on p. 13: for affine losses the ordinary first term uses the dual update's primal point just before applying each returned gradient, and the second is the signed inner product of that gradient with play minus that point. Example A.4 gives exponential weights. Theorem A.5 still pays $T+D_Q$ in the step-size term. Theorem B.1 uses a shifted grid and nonnegative costs; its expected-cost comparison uses the perturbed leader's marginals.[11]

**Regularized leader.** In VH (2), p. 5, $H_1$ compares play to the optimizer after adding the **true** missing past losses, dotted with the current true loss. $H_2$ changes those missing losses to estimates and $H_3$ adds the current estimate. The decomposition also has bias and cheating-regret terms. These auxiliary optimizers are not available at play. With exact full losses the bias and $H_2$ vanish; the others need not.[15]

In Appendix A, (7) on p. 20 bounds $H_1$ via the local norm of the missing sum, then by $8\alpha^2|m_t|$; (8)–(9) handle stability and the leader term. Lemma 2 and Corollary 3 (pp. 6–7) require local Hessian control, small loss and estimate norms and second moments; the corollary adds conditional unbiasedness and cross-term cancellation for pending estimates. Even granting these, its right side contains $16\alpha^2 P$ as well as regularization and $16\beta^2T$. Exact estimates remove estimation noise, not the missing true sum.[15]

Algorithm 1 and Theorem 4 on p. 8 retain both total and maximum delay, with the log barrier in (4). The observation line can be implemented by processing each newly available label once before the next relevant optimization, not by adding every old estimate again. The other applications (Theorems 7–8, pp. 11–12) retain delay costs too. Appendix E (Algorithm 4, Theorem 14, p. 36) doubles the estimate of maximum delay using observed delays, with $T,D$ supplied; its guarantee still charges the maximum. These parameter issues are distinct from advance access to a graph.[15]

## One clock that separates the proofs

**Proposition (written, level 2).** For every positive multiple $n$ of eight take $m=n^3$, $T=n^6$. There is a single legal clock and a uniform law on four binary tables on that clock with expected regret at least $T^{2/3}/256$ for **every** stationary nonincreasing response to the delivered cumulative loss difference. This holds even if the rule knows the law and clock. On the same clock, for every fixed projected-gradient step there is a fixed table with at least this regret. The latter table may depend on the step, not on the learner's coin realizations.

Put $h=n^2$, $L=n^4/64$, $a=h+L$ and $B=n^2/2$. Make $B$ blocks of two halves of length $a$ each. In each half, hold its first $h$ reports to the last date of the half. Deliver the next $L$ immediately, including the last in the same batch as the held bundle. All $T-2Ba$ remaining reports are immediate. Since $h\le L$, $2Ba\le T/32$.

All immediate labels fit one chain. For each position among the first $h$, its $2B$ labels across halves form another chain: each release strictly precedes the next such play. Extend each chain to a maximal one, put unit weights only on its assigned labels and add rows coinciding after extension. The triangle inequality gives

$$
 UB(S)\le\sqrt{T-2Bh}+h\sqrt{2B}\le2\sqrt T,
 \qquad P=2B\left(hL+\frac{h(h-1)}2\right)\ge n^8/64.
$$

Indeed the delays in a bundle are $a-1,\ldots,L$. This refutes $P=O(T\log T)$ even with sparse delayed labels. In particular optimizing the positive expression $1/\eta+\eta(T+D_Q)$ cannot give the target. A large upper estimate by itself says nothing about actual regret.

### A common prior against stationary responses

Let $z_t=\sum_{s:b_s<t}g_s$. Require that on each fixed table the marginal probability of expert one is $F(z_t)$ for the **same** nonincreasing $F:\mathbb Z\to[0,1]$. Arbitrary dependence among private draws is fine, including mixtures of fixed response curves. The condition is on marginals, not a restriction to deterministic actions.

Represent $+1,-1,0$ by $(1,0),(0,1),(0,0)$. On the active $2Ba$ dates use either a constant sign throughout, or alternate signs by half; take both initial signs for each choice. Pad with zero losses. Write $\Delta=F(-a)-F(a)\in[0,1]$.

* On the two constant inputs, the first $a$ scores have magnitude at most $a$, and subsequent regret contributions are nonnegative. Summed across these two tables, regret is at least $a(F(a)+1-F(-a))=a(1-\Delta)$.
* On the positive-first alternating table the experts tie, and the score resets to zero after each block. The held labels contribute $h(F(0)-F(a))$ per block. The immediate labels contribute $\sum_{j=0}^{L-1}(F(j)-F(a-j))\ge0$: reverse the second list to pair $j$ with $h+1+j$. On the reflected table swap experts and use $1-F(-z)$, giving at least $h(F(-a)-F(0))$ per block.

The uniform mean is at least $[a(1-\Delta)+Bh\Delta]/4\ge a/4\ge n^4/256$ since $Bh\ge a$. Thus no such policy can meet the target uniformly as $n\to\infty$. This is **not** a hard prior for unrestricted play: after the first immediate sign at the end of date $h+1$, stick to the expert favored by that sign. It is optimal in hindsight on every support table, so regret is at most $h+1$.

**Independent signed check.** On a positive-first block with all losses available after one round, the score walks from $0$ to $a$ and back. The cost relative to expert two telescopes to $F(0)-F(a)$. This is also the sum using the before-update points in delivery order: within each half all signs agree. Hence the *signed* delayed-minus-full cost is at least $(h-1)(F(0)-F(a))$ per block. The reflected calculation is identical with the experts exchanged. This locates a real obstruction before taking norms when $\Delta$ is large. When it is small the constant tables already punish the base response. We are not asserting that every delay residual is large on every table.

**Which algorithms?** Minimizing $zx+R(x)$ on $[0,1]$ with fixed penalty and consistent selection is nonincreasing: adding the optimality inequalities for $z<z'$ gives $(z'-z)(x'-x)\le0$. On the two-expert simplex the common additive loss drops out. Thus this includes VH (1) with exact reports, and QK's additive dual update with fixed initial dual point and fixed positive step: maximizing the dual pairing minus the regularizer absorbs initialization into the penalty. It includes exponential weights. The calculation above tests VH's exact-loss $H_1$ and QK's (9) directly, not an estimate for unobserved noise.[11][15]

For QK Theorem 3.1 take $K=\{0,1\}$ with cost $g_t$; the diameter and absolute costs are at most one. A fixed perturbation added to $z$ gives a threshold, so its marginal also qualifies. The delivered-minus-full check applies before the cube comparison. For B.1 take actions $e_i/2$ and costs $\ell_t/2$: all costs are nonnegative with unit or smaller one-norm, the diameter is one and regret scales by $1/4$. At each fixed delivered sum, rounding up to an independently coordinate-shifted grid adds uniform coordinate residuals in distribution, despite reusing the shift. Thus the same marginal argument applies on oblivious tables.[11]

### Projection does not rescue a fixed step

QK's projected update on $[0,1]$ need not be a function of the cumulative score. Allow arbitrary initialization, even randomized, and a fixed $\eta\ge0$.[11]

If $\eta\le1/(4L)$ choose the constant sign penalizing the initially more probable expert in expectation. In the first $L$ plays, at most $L$ unit gradients have arrived, so the expected weight on that expert stays at least $1/4$. Regret is at least $L/4$.

Otherwise use alternating halves starting positive. Keep the same dates and signs for the held bundles. Of the $L$ immediate labels in each half use zeros except for the **last** $r=\min(L,\lceil1/\eta\rceil)$, which carry the half's sign. This prevents spending many rounds at the clipped endpoint with the right prediction. All choices are made before play. Both experts tie.

Set $c=\eta(h+r)$, $d=\min(1,c)\ge1/4$. From a starting value $x$, one block maps

$$
 x\longmapsto \min(1,\max(0,x-c)+c)=\max(x,d).
$$

The formula holds because within each half all nonzero updates have the same sign. After the first block, each block starts at some $x\ge d$ and its second half starts at $x-d$ (if $c\ge1$, then $x=1$). For $0\le j<r$, $j\eta\le d$: before the last batch no clipping changes the active positions $x-j\eta$ and $x-d+j\eta$. Thus each later block contributes

$$
 hd+\sum_{j=0}^{r-1}(d-2j\eta)=hd+r(d-\eta(r-1))\ge h/4.
$$

Even charging $-a$ for the first block gives $(B-1)h/4-a\ge n^4/16$ using $n\ge8$. The lower bound holds for every initialization in this branch. It does not quantify over mixtures of different steps or arbitrary restarts.

Check the signed residual in (2) separately. In each later half each held label, numbered $j=0,\ldots,h-1$, sees $r-1$ earlier active immediate updates and $j$ preceding held updates when expanded at delivery. This gives $\eta(r-1+j)$ after multiplying by its sign. The last immediate label adds $\eta h$. The total per half is $\eta(hr+h(h-1)/2)$; the first block's terms are nonnegative by same-sign motion. Since $\eta r\ge1/4$ in this branch, a small signed drift bound cannot repair the substitution either.

### Keeping the sampled estimator

The exact-score argument alone would **not** cover a bandit estimate. Take VH Algorithm 1, $K=2$ with actions $e_1,e_2$ and their size bound one. Grant the true delays' summary parameters, and use Theorem 4's $\gamma=1/[64^2(1+d_{\max})^2]$ in (4) with any $\eta>0$. On the same clock put $(1,0)$ on **every** date including the tail. Then $1+d_{\max}=a$.[15]

The second estimate is zero. The first is nonnegative with conditional mean one at its sampling date: its saved indicator is divided by the positive sampling probability. The barrier ensures positivity. Hence the sum $Z$ of first estimates in $o_t$ has expectation at most $T$ for every $t$; the set is fixed. With probability at least $1/2$, $Z\le2T$. At first weight $x=1/4$ the derivative of the one-dimensional objective on that event is

$$
 Z-\frac{\log 3}{\eta}-\frac{8}{3\gamma}<0,
$$

since $64^2a^2\ge n^8$. Strict convexity puts the optimizer above $1/4$. Thus expected regret is at least $T/8$. This tests the specified parameterization, not every choice of estimator, barrier, delay clipping or doubling scheme. It is consistent with the theorem's large maximum-delay term.

## The prior and the policy are different objects

For a separate check of the [pooled argument](pooled-variation.md), let $\mu$ be **any** law on the finite retained set, not necessarily a product over losses and clocks. Partition columns by the entire timed record before $t$; write $\mathcal F_t$ for that information. Induct on the common tape: identical report records give identical earlier actions and then the same action at $t$. Integrating over the independent tape gives identical marginal laws. In particular the two opposite constant inputs above have identical records through the first $h$ empty batches, although a policy given their individual completions would choose opposite experts. Future-selected rows are not generally admissible advice.

**Cellwise check.** Actions do not affect subsequent reports. For fixed $\mu$ a pure best reply can therefore minimize expected loss independently in each cell, choosing expert one if the conditional mean difference is negative. Off-support cells are arbitrary. Using $\min(u,v)=(u+v-|u-v|)/2$ twice, the minimum expected regret is exactly

$$
 \tfrac12\left(\mathbb E_\mu|\textstyle\sum_t g_t|-\sum_t\mathbb E_\mu|\mathbb E_\mu[g_t\mid\mathcal F_t]|\right).
$$

The first absolute value must be **inside** expectation. This alternative test does not supply a uniform upper bound by itself.

**Where the extra estimate enters.** Let $I$ indicate a first-expert win or tie, $M_t=\mathbb E[I\mid\mathcal F_t]$, and play with probability $M_t$. For each fixed date $k\ge s$, $g_s1_{\{b_s=k\}}$ is measurable after batch $k$, being zero on absence. Its expectation against $I$ equals that against $M_{k+1}$. Sum over dates to obtain

$$
 \mathbb E_{\mu,\mathrm{coins}} R_T=\mathbb E_\mu\sum_s g_s(M_s-M_{b_s+1}).
$$

This is a signed expectation, **not** a pathwise equality. For example give immediate reports, $g_1=1$, $g_2$ equally likely $-1$ or zero, all later losses zero. One chain suffices. Then $M_1=M_2=1/2$. On the zero branch the mean regret given the table is $1/2$ but the displayed summand total is zero. Multiplying the original substitution by a future-dependent chain indicator is not justified either.

Only **after** this change, bound the signed sum on each path. Define $V^2$ as the maximum sum of squared posterior displacements on disjoint integer-endpoint intervals $(u,v]\subseteq(1,T+1]$. In a chain, $(s,b_s+1]$ are disjoint, touching allowed. Each row's weighted absolute increments sum to at most its Euclidean norm times $V$ by Cauchy–Schwarz. Sum rows and minimize **on that path** to get $UB(S)V\le2\sqrt T V$. No conditional independence of that optimizer is used.

For completeness, start at index one and reset at the first displacement at least $r$ from the current anchor, repeatedly. With $N_r$ resets, $r^2\mathbb E N_r\le\operatorname{Var}(I)\le1/4$: telescope the squared residual from the anchor, adding back the squared displacement on each reset. The cross term with the next martingale difference has mean zero because the previous residual is known. Each interval moving more than $2r$ contains a reset, so disjoint intervals require distinct resets. With $K=\lceil(\log_2 T)/2\rceil$, bin magnitudes in $(2^{-j-1},2^{-j}]$, $0\le j<K$, charging $4^{-j}N_{2^{-j-2}}$ per bin. At most $T$ smaller displacements remain. Hence $\mathbb E V^2\le T4^{-K}+4K\le1+4K$, even for the maximizing family. This is the finite endpoint step in the [existing proof](pooled-variation.md#paying-once-per-scale).

**Normal form.** Columns are the retained tables; rows list all choices of an expert on every possible pre-action record at every date. Both sets are finite. Tapes give mixtures of rows by replay; conversely one can sample a row before play. In particular for each prior the posterior response can pre-sample its choices on all cells. The minimum row expectation for that prior is at most the response bound $2\sqrt{T(1+4K)}$ by the preceding estimate and Cauchy–Schwarz. Taking the maximum over priors and applying finite matrix minimax now gives one mixture with that bound in every column. Minimizing separately after seeing each clock would reverse the needed quantifiers. The [convex separation check](pooled-variation.md#reverse-audit) gives the same conclusion without invoking minimax by name.

## Credit decision

* **Direct.** Import the benchmark, the causal algorithms and their signed estimates, not a uniform capped estimate. No missing primary text among the three controls.[2][11][15]
* **Joint.** The cap does not control the delay counts at the needed scale. Even with all three sources, using the specified updates unchanged and sharpening only their regret analysis cannot work on these witnesses. The common law also defeats choosing a stationary curve **after** seeing a prior. It does not defeat unrestricted prior responses.
* **Added inference.** Minimax is standard. What still needs an argument is the bound for every prior: substitute at the labeled return in signed expectation, then charge the full pathwise variation. Neither current-cost stability nor the graph program alone performs those operations. A different causal law-by-law bound would suffice too. No priority claim or exclusion of other combinations, adaptive policies or earlier work outside the check.
* **Separate comparison.** The [isolated upper](pending-width.md) is inherited and the [lower](serial-implication.md) a short synthesis under loss-blind assignment, reuse only after delivery and no cross-copy loss communication. Neither applies as a lower bound on pooled policies. Conversely the pooled result neither implements a restricted router nor supplies all-graph guarantees. Keep the [separation](../paper/colt/chain-retirement.md#pooling-the-reports) as a candidate subject to independent proof and credit review.

## Arithmetic check

Same integrator, not a referee or formal verification. The general arguments above do not rely on enumeration. For two sizes this independent replay advances the score **after** charging each action, assembles labeled batches, checks strict row reuse and evaluates the within-batch drift without clipping intermediate points. The tail carries no loss in these checks. Run the following block with `python3` (Python 3.14.9, standard library, no inputs). Columns: $n$, pending mass, smallest uniform mean over the five sampled curves, number of step/initialization pairs, smallest projected regret in that sample. Units are original binary losses.

```text
8 391168 193/4 27 449/8
16 75464704 1537/4 27 20231/32
```

```python
from fractions import Fraction as Q
from math import ceil

for n in [8, 16]:
    T, h, L, B = n**6, n*n, n**4//64, n*n//2
    a = h+L
    N = 2*B*a
    # 0-based clock; row h is the immediate chain including the null tail.
    last, count = [-1]*(h+1), [0]*(h+1)
    P = 0
    for t in range(N):
        j = t % a
        row = min(j,h)
        b = t if row == h else t+a-1-j
        assert last[row] < t <= b < T
        last[row], count[row] = b, count[row]+1
        P += b-t
    assert last[h] < N <= T
    count[h] += T-N
    assert sum(count)==T and count[:h]==[n*n]*h and h*n==n**3
    assert P==2*B*(h*L+h*(h-1)//2)

    # Return the loss paid and the decision index to which it is reported.
    def stream(sign,cycle,r):
        for t in range(N):
            i,j = divmod(t,a)
            g = -sign if cycle and i%2 else sign
            if h<=j<a-r: g=0
            yield g, (t+a-1-j if j<h else t)

    # Four tables; marginals scaled by four. Null tail on every table.
    def stationary(f,sign,cycle):
        due = [0]*N
        z = pay = total = full = 0
        for t,(g,b) in enumerate(stream(sign,cycle,L)):
            pay += f(z)*g
            full += f(total)*g
            total += g
            due[b] += g
            z += due[t]
        assert z==total
        if cycle:
            gap = abs(f(0)-f(sign*a))
            assert full==B*gap and pay-full>=B*(h-1)*gap
        return pay-4*min(0,total)
    rules = [lambda z: 2, lambda z: 4*(z<0), lambda z: 4*(z<=0),
             lambda z: 4*(z<=a), lambda z: max(0,min(4,2-z//h))]
    sums = [sum(stationary(f,s,c) for s in [1,-1] for c in [0,1]) for f in rules]
    assert min(sums)>=4*a

    # Attack fixed steps, reading x before the batch. Integer units 1/q.
    def projected(eta,start):
        p,q = eta.numerator, 2*eta.denominator
        p *= 2
        cycle = 4*p*L>q
        r = min(L,ceil(Q(q,p))) if cycle else L
        x = q*start//2
        sign = 1 if cycle or 2*x>=q else -1
        pay = drift = total = 0
        batch = []
        for t,(g,b) in enumerate(stream(sign,cycle,r)):
            pay += g*x
            total += g
            if b>t:
                batch.append((x,g))
                continue
            y = x
            if t%a==a-1:
                for old,v in batch:
                    drift += v*(old-y)
                    y -= p*v
                batch.clear()
            drift += g*(x-y)
            x = max(0,min(q,y-p*g))
        assert not batch
        loss = Q(pay,q)-min(0,total)
        if cycle:
            assert not total and loss>=Q(n**4,16)
            assert Q(drift,q)>=2*(B-1)*eta*(h*r+h*(h-1)//2)
        else:
            assert loss>=Q(L,4)
        return loss
    steps = [Q(0), Q(1,4*L), Q(1,4*L-1), Q(1,a), Q(1,L), Q(3,2*L), Q(2,3), Q(1), Q(3)]
    losses = [projected(e,x) for x in range(3) for e in steps]
    print(n,P,min(Q(v,16) for v in sums),len(losses),min(losses))
```

## Sources

[2] https://proceedings.mlr.press/v247/gatmiry24b/gatmiry24b.pdf
[11] https://www.kentquanrud.com/papers/delayed_learning.pdf
[15] https://proceedings.mlr.press/v195/hoeven23a/hoeven23a.pdf
