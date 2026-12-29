# What a uniform audit guarantees for overlapping groups

UAI · [registered comparison](../experiments/uai-audit-coverage-implication.md) · 29 December 2026 · written proof (2). [Manuscript](../paper/uai/README.md) · [source and execution record](../experiments/uai-audit-coverage-implication-sources.json).

**Decision.** The coverage calculation is a short application of existing sampling theory. The two endpoints cannot be improved in the monotone **count-only** class with the prescribed separate conditional errors. The word “deterministic” alone does not impose this information restriction. A rule that also sees an outside audit identity can improve one endpoint. None of these facts establishes optimal joint width.

## 1. Fix the population before drawing anything

Fix a finite cohort, all scores $s_i\in[0,1]$, the set $V$ of indices with missing labels, all observed binary labels, and $K\ge1$ prespecified nonempty groups. Membership and scores are known. For **each** binary completion of $V$, each $0\le b\le M=|V|$ integral and each $0<\delta<1$, draw $D$ uniformly from the $b$-subsets of $V$. Probability below is over $D$ alone. Labels may have affected initial selection. No distribution on completions, ignorability, partition, fitted bins or group selection after audit is assumed.

For a group $G$ write $h=|G|$, $S=\sum_{i\in G}s_i$, $k=\sum_{i\in G\setminus V}Y_i$, $m=|G\cap V|$ and $t=\sum_{i\in G\cap V}Y_i$. The unknown signed gap is $a_G(t)=(k+t-S)/h$. Write $R=|D\cap G|$ and $X=\sum_{i\in D\cap G}Y_i$. Suppress the group subscript on $R,X$ and on the bounds. Set $c=\delta/(2K)$.

**Claim.** The intervals below cover all $a_G(t)$ at once with probability at least $1-\delta$. For every group and feasible $r$, each endpoint is the best in its direction among nondecreasing functions of $x$ alone given $R=r$ and the fixed pre-audit information, with its own conditional error at most $c$ for every completion. The latter statement compares endpoints, not entire procedures satisfying just the first statement.

## 2. Which conditioning is legal?

At $\max(0,b-M+m)\le r\le\min(m,b)$ the number of possible audits with $(R,X)=(r,x)$ is

$$
\binom{t}{x}\binom{m-t}{r-x}\binom{M-m}{b-r}.
$$

Indeed these are disjoint choices from positives, negatives and outsiders, including any outsiders who belong to other groups. Impossible counts have coefficient zero. Dividing by $\binom Mb$ gives the joint probability. The count with $R=r$ is $\binom mr\binom{M-m}{b-r}$. Divide to obtain

$$
p_t(x)=\Pr_t(X=x\mid R=r)=\binom{t}{x}\binom{m-t}{r-x}/\binom mr.
$$

Here $t$ parametrizes the conditional count law, not the full joint distribution. As a reverse check, reveal only the positions occupied by group members in a uniform permutation of $V$. The group order is still uniform, so the group members among the first $b$ positions form a simple random sample of size $r$. Mixing over those position patterns preserves that law. Revealing *other group counts* does not in general preserve it (§5).

## 3. Invert both tails, including ties

For fixed $r$ write $F_t(x)=\sum_{j\le x}p_t(j)$ and $H_t(x)=\sum_{j\ge x}p_t(j)$. The events in these sums include $x$. **Reject a candidate total at equality** with the tail budget. Define

$$
L_r(x)=\min\{t:H_t(x)>c\},\qquad U_r(x)=\max\{t:F_t(x)>c\},\qquad 0\le t\le m,\quad t\in\mathbb Z.
$$

These are Scholz's lower and upper bounds with $(N,D,n)=(m,t,r)$, defects identified with positives and one-sided error $c$ (§§6.1–6.2, pp. 51–54); use $\alpha=2c$ in §6.3, pp. 54–55.[7]
The proof below includes degenerate sample sizes directly.

1. Sample the same $r$ positions after recoloring the first $t$ and then the first $t+1$ of $m$ items positive. The count increases by zero or one. Thus $H_t(x)$ is nondecreasing and $F_t(x)$ nonincreasing in $t$; no strict increase on impossible counts is needed. Totals $m$ and $0$ witness existence of $L$ and $U$, respectively. Both endpoints are nondecreasing in $x$ by tail nesting. Support forces $L\ge x$ and $U\le m-r+x$.
2. Write $U=U_r(x)$. If $U=m$, then $L\le U$. Otherwise recoloring gives $F_U(x-1)\le F_{U+1}(x)\le c$. Thus $H_U(x)\ge1-c>c$ and again $L\le U$. This is the one-item coupling on p. 55.[7] It follows that the intersection of the two acceptance sets contains precisely the integers from $L$ to $U$.
3. At truth $t$, the event $L_r(X)>t$ is $H_t(X)\le c$. If nonempty on the support, it starts at some first count $j$; the whole upper tail has probability $H_t(j)\le c$. Likewise $U_r(X)<t$ is $F_t(X)\le c$ and ends at a last count with lower-tail probability at most $c$. Empty events cost zero.
4. Translate to the closed interval $I_G=[a_G(L_r(x)),a_G(U_r(x))]$. The map is increasing. Average each conditional error over **that group's** $R$, then sum over the two tails of the $K$ groups. The probability that any target is missed is at most $2Kc=\delta$. This is not a conditional guarantee given all realized counts. Overlap requires no independence in this argument.

For $r=0$ both tails at zero are one for every $t$ and the limits are $0,m$. Thus $b=0$ gives the full identification hull. For $r=m$, $X=t$ and the limits are $x,x$; this holds for all groups at $b=M$. A fully observed group ($m=0$) has $r=x=t=0$ and a point interval, including when $M=b=0$. No unknown mean is divided by zero.

## 4. Why the endpoint restriction matters

Keep all pre-audit information, $b,\delta,G,r$ fixed. Consider any deterministic pair $l(x),u(x)$ in total units. Real endpoints in gap units can be transformed back with $a_G^{-1}$. Require nondecreasing endpoints and, for **each** completion, $\Pr_t(l(X)>t\mid R=r)\le c$ and $\Pr_t(u(X)<t\mid R=r)\le c$. For each integer $0\le t\le m$ some completion realizes it: the other groups do not prescribe additional totals.

If $l(x)>L_r(x)$, take truth $t=L_r(x)$. Every count at least $x$ would exclude $t$ from below, yet this event has probability $H_t(x)>c$. If $u(x)<U_r(x)$ take $t=U_r(x)$ and use $F_t(x)>c$ on counts at most $x$. Hence $l\le L_r$ and $u\ge U_r$ pointwise. Equivalently, the upper comparison follows by relabeling negatives as positives, replacing $(t,x)$ by $(m-t,r-x)$ and reflecting the lower bound. This elementary deduction does not need a uniformly most powerful test or an optimality citation.

The comparison fixes the error on each side at each $r$. It neither allows trading those budgets nor compares average width, shortest two-sided intervals, or all rules based on the actual audit. If monotonicity compares **any** two records with $x'\ge x$ at the same $r$, the two directions at equality already force count-only dependence. If ties need not agree or the ordering holds only with other information held fixed, §5 gives a counterexample.

## 5. One design separates four issues

Let $V=\{1,\ldots,6\}$, $Y_7=1$, $Y_8=0$, $s_i=i/10$, $A=\{1,2,3,4,7\}$, $B=\{3,4,5,6,8\}$. Set $K=2$, $\delta=2/3$, so $c=1/6$ deliberately hits a discrete tail. This is a boundary test, not a suggested confidence level.

- **Wrong conditioning.** Take $b=1$ with missing positives exactly $3,4$. Given $R_A=1$ the probability $X_A=1$ is $1/2$. Add $R_B=1$ and the sampled index must be 3 or 4, so it is one.
- **Strict versus weak.** With $b=r=2$ in $A$, at $t=2$ both $H_2(2)$ and $F_2(0)$ equal $1/6$. Strict acceptance gives $L_2(2)=3$ and $U_2(0)=1$; weak acceptance gives 2 for both. It is conservative to retain ties, but then the ordering against all valid monotone endpoints fails for the weak rule under error **at most** $c$.
- **Extra information.** At $b=2,R_A=1$, change only $A$'s lower limit, from $L_1(1)=1$ to 2 when $X_A=1$ and index 5 was audited. For $X_A=0$ the limit stays zero. This deterministic rule is ordered at strictly different counts, uses no extra coins and never increases width. Given $R_A=1$, the outsider is uniform on $\{5,6\}$ independently of the inside draw by the product count in §2. For $t=1$ the conditional lower error is exactly $1/4\cdot1/2=1/8\le c$ for every placement. For $t=0$ the trigger is impossible, and for $t\ge2$ even the new limit is safe. All other errors retain their bounds. This is a genuine tightening if identities are allowed, not a function of $x$ alone. It exploits randomization in the design, not overlap itself.
- **Identical records.** At $b=2$, the audit $\{5,6\}$ misses $A$ with probability $1/15$. Hold outsider labels fixed. Changing all four missing labels of $A$ from zero to one leaves the full record identical on this event but changes its gap from $-7/50$ to $33/50$. Width $4/5$ is needed to contain both. In general, if the width is always less than $m/h$ on a miss, the two completions' error probabilities sum to at least the miss probability by coupling the same draw. This would contradict uniform coverage if that probability exceeded $2\delta$, not from a miss alone. Indeed, in this design report the full hulls except for a point at the left edge for $A$ on this miss. For every completion joint failure is at most $1/15$, despite zero width for $A$ on the miss.

## 6. What the prior results actually supply

|Source and exact interface|Implication for the audit|Credit or gap|
|---|---|---|
|L. van der Laan and M. van der Laan, *“Calibeating” Prediction-Powered Inference*, v2, §2.1 p. 5, Assumption 1 p. 6; Assumption 2, Theorem 1 (14) and Corollary 1 p. 13.[24]|Target is a population mean. Independent i.i.d. labeled and covariate samples from a common law and its marginal, finite second moment and limiting labeled fraction in $[0,1)$; isotonic regularity and controlled tails for the expansion, positive limiting variance for Wald inference. Neither arbitrary prior labels nor the audit and its complement supply these independent samples.|Failed premise, not a negative result about the estimator. The expansion and normal limit are not finite design coverage. Footnote 3 p. 17 flags fixed-data splits; Appendix J p. 41 still uses pooled i.i.d. data.[24]|
|Angelopoulos, Bates, Fannjiang, Jordan and Zrnic, *Prediction-Powered Inference*, v4, Appendix B pp. 22–24, (11), (12), Theorem B.1 and Corollary B.1.[33]|Fixed pairs and uniform sampled indices. For $m>0$ use **only** the missing members, $N=m$, $n=r$, scalar mean (half squared loss has zero mean gradient there), fixed prediction $f=s$. Given a valid rectifier interval, subtract its endpoints in reverse order from the known mean prediction.|Explicit mean translation, **not** the needed rectifier interval. The setup describes $n\ll N$; the identity below and §3 handle arbitrary fractions directly. The lead reviews PPI on p. 7 and cites the Science article on p. 21; these Appendix B coordinates refer only to the inspected preprint.[24][33]|
|Same v4, Appendix E.2, Propositions E.3 and E.4, pp. 33–34.[33]|E.3 states a nonasymptotic alternative for a bounded fixed sequence sampled uniformly. Binary labels fit directly; raw signed residuals need not lie in the unit interval. E.4 is asymptotic.|Not using the betting construction, its implementation or a CLT. Neither supplies this endpoint comparison.|
|F. Scholz, *Confidence Bounds & Intervals*, 17 Nov 2019, §6 pp. 51–55.[7]|Simple random sample without replacement, defective total unknown, population size known. §2 verifies the conditional design; §3 matches both rejection inequalities and noncrossing.|Explicit one-group inversion. Averaging, simultaneous coverage and score translation are short deductions.|
|S. Lv and K. Krishnamoorthy, 2022, §3.2 p. 4184 (PDF p. 7).[3]|The rejection rule uses a right-tail probability at most $\alpha$, but the displayed definitions of $M_L,M_U$ retain probability at least $\alpha$; prose after the first display says greater. The paragraph attributes monotone dominance to Wang.|The distinction matters at §5's tie. Do not import the displayed weak convention and the dominance assertion together.|
|W. Wang, 2015, *Exact Optimal Confidence Intervals for Hypergeometric Parameters*, institutional abstract only.[6]|The record advertises smallest one-sided intervals. The full text was not authenticated.|No imported theorem, tie convention or claim of error in Wang. Exact correspondence remains open; §4 is a separate derivation.|

To check the sign in Corollary B.1, write $\bar s_V$ for the score mean **within the group's missing part**. Its rectifier is $\bar s_V-t/m$, not its negative.[33]
For $m>0$ use the open interval from $\bar s_V-U/m-1/(2m)$ to $\bar s_V-L/m+1/(2m)$ at failure level $\delta/K$. On the lattice it covers that rectifier exactly when $L\le t\le U$. Reversing and subtracting, then intersecting with the mean grid, gives the same retained totals. Adding $k$, subtracting **all** group scores and dividing by $h$ now gives §3. Conversely, affine translation alone cannot produce coverage without valid input limits. No analyzed implication supplies an optimum for overlapping-group joint width. The first unresolved paper question is what width objective and information class could support a meaningful general gain, not another marginal coverage claim.

## 7. Reproduce the finite check

Run the Python block below as `python3 -I enumerate.py` (standard library; no input, seed or network). The reference frequencies use literal subsets and labels, independently of the binomial-coefficient routine that constructs the proposed intervals. Each histogram is checked before testing the endpoint order. The extra identity rule is checked against its **conditional** tail budget. This is a diagnostic by the same integrator, not a second referee or a proof for other designs.

Across 64 completions and all $b=0,\ldots,6$, there were 4,096 completion–audit pairs and 1,920 completion–budget–group–count strata. Worst simultaneous failure over completions, in order of $b$, was $0,0,4/15,2/5,4/15,0,0$. The scan tested 251 nondecreasing integer vectors across the five values of $r$, each in both endpoint roles. No assertion failed.

```python
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb as C


def bounds(r, x, weak=False):
    left, right = [], []
    for t in range(5):
        weights = [C(t, j)*C(4-t, r-j) for j in range(r+1)]
        if 6*sum(weights[x:]) > C(4, r)-weak:
            left.append(t)
        if 6*sum(weights[:x+1]) > C(4, r)-weak:
            right.append(t)
    return min(left), max(right)


M = set(range(1, 7))
G = ({1, 2, 3, 4, 7}, {3, 4, 5, 6, 8})
worst, refined = defaultdict(Q), Q(0)
hist, total, strata = {}, 0, 0
for b in range(7):
    audits = list(map(set, combinations(M, b)))
    for mask in range(64):
        Y = {7} | {i for i in M if (mask >> (i-1)) % 2}
        bad, total = 0, total + len(audits)
        counts = defaultdict(Counter)
        for D in audits:
            miss = False
            for g, group in enumerate(G):
                r = len(D.intersection(group))
                x = len(D.intersection(group, Y))
                lo, hi = bounds(r, x)
                a = int(g == 0 and b == 2 and r == x == 1 and 5 in D)
                counts[g, r][x, a] += 1
                k = len((group-M).intersection(Y))
                s = Q(sum(group), 10)
                gap = sum(int(i in Y)-Q(i, 10) for i in group)/5
                if not (k+lo-s)/5 <= gap <= (k+hi-s)/5:
                    miss = True
            bad += miss
        assert 3*bad <= 2*len(audits)
        worst[b] = max(worst[b], Q(bad, len(audits)))
        for (g, r), freqs in counts.items():
            t = len(M.intersection(G[g], Y))
            n = sum(freqs.values())
            assert n == C(4, r)*C(2, b-r)
            strata += 1
            below = above = alt = 0
            row = []
            for x in range(r+1):
                w = sum(freqs[x, a] for a in (0, 1))
                assert w == C(t, x)*C(4-t, r-x)*C(2, b-r)
                row.append(Q(w, n))
                lo, hi = bounds(r, x)
                assert x <= lo <= hi <= 4-r+x
                below += w*(t < lo)
                above += w*(t > hi)
                alt += sum(freqs[x, a]*(t < lo+a) for a in (0, 1))
            assert 6*max(below, above, alt) <= n
            if (g, b, r, t) == (0, 2, 1, 1):
                refined = max(refined, Q(alt, n))
            assert hist.setdefault((r, t), row) == row
assert refined == Q(1, 8)
assert bounds(2, 2) == (3, 4) and bounds(2, 2, True) == (2, 4)
assert bounds(2, 0) == (0, 1) and bounds(2, 0, True) == (0, 2)
print(total, strata, refined, *(str(worst[b]) for b in range(7)))
# Check every ordered integer endpoint vector using only direct frequencies.
tested = 0
for r in range(5):
    xs = range(r+1)
    L, U = zip(*(bounds(r, x) for x in xs))
    assert tuple(sorted(L)) == L and tuple(sorted(U)) == U
    for v in combinations_with_replacement(range(5), r+1):
        tested += 1
        if all(6*sum(hist[r, t][x] for x in xs if v[x] > t) <= 1 for t in range(5)):
            assert all(v[x] <= L[x] for x in xs)
        if all(6*sum(hist[r, t][x] for x in xs if v[x] < t) <= 1 for t in range(5)):
            assert all(v[x] >= U[x] for x in xs)
print(tested)
```

## Sources

[3] https://userweb.ucs.louisiana.edu/~kxk4695/2022-LV-CS-2.pdf
[6] https://corescholar.libraries.wright.edu/math/299
[7] https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf
[24] https://arxiv.org/pdf/2604.21260v2
[33] https://arxiv.org/pdf/2301.09633v4
