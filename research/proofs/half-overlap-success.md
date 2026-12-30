# Testing the successful-audit obstruction in reverse

Written 2 · [statement, explicit bound and proof](../paper/uai/README.md#a-worst-truth-where-shortening-requires-a-miss) · [trial and sources](../experiments/square-abstract-bidirectional-equivalence.md#review-uai). Two groups of even size $h$ sharing $h/2$, cohort $2h$, all labels missing and scores zero, fixed binary truth, simple random sample of $h$ people. Each group uses both inclusive tails strictly above $1/80$ at its own count; project feasible joint completions or fall back to separate intervals. The counterexample concerns all successful draws at **one** maximizer of unconditional separate expected summed width for each sufficiently large even $h$.

## Eliminate the shared variable first

Use the smallest maximizing scalar total $t$ in each exclusive cell and zero shared positives. Reflection of colors puts $t\le h/2$; the expected sum cannot exceed twice the scalar maximum divided by $h$, and this truth attains it. An arbitrary configuration of positives in the two exclusive cells gives the same separate risk. There is no need for uniqueness, a central maximum, or any claim about joint optimizers.

Suppose a successful audit deletes an endpoint $p$ in remaining counts in group A. Write $a,d,s$ for capacities remaining in A-only, B-only and shared, and $[l,u]$ for B's accepted remaining counts. These are contiguous by recoloring one member at a time, which moves the two tails in opposite directions. A feasible shared count must lie in
$$
 [\max(0,p-a,l-d),\ \min(s,p,u)].
$$
Conversely every integer there works: choose a B count in $[l,u]\cap[j,j+d]$ and fill both exclusive cells. On success $l\le y_B\le d$ for the true B residual. Individual feasibility gives $p-a\le s$ and $p\ge0$. Hence the only possible obstruction is $p>a+u$. It requires $p-y_A>y_B$, as $y_A\le a$. The proof in the manuscript instead constructs completions with B fixed at the truth. These two checks agree even if a cell is empty. The truth itself excludes fallback. Interchange A and B for the other endpoint.

## Why a rare boundary draw cannot work

Take any unbounded sequence of purported successful deletions. The scalar count-width bound in the manuscript, from averaging over colorings and bounding each conditional binomial atom, gives $\max W=\Omega(\sqrt h)$. For a second check of the sparse bound, acceptance implies $|\sqrt\mu-\sqrt x|\le\sqrt{80}$ by rationalizing the difference (the double-zero case is immediate). The range of $\mu$ thus has diameter $O(1+\sqrt x)$, since $\sqrt\mu$ lies in an interval of length at most $2\sqrt{80}$ and is at most $\sqrt x+\sqrt{80}$. On $r\ge h/4$ translate back by a factor at most four; the complement contributes at most four counts in expectation. Thus $t/h$ stays away from zero. No sampled data were used to choose $t$.

Pass to a subsequence on which $t/h\to q>0$ and both sampling fractions converge. If A's fraction tends to zero or one, the draw differs by $o(h)$ people from A's complement or A. B's sample fraction then tends to one half, while its observed count divided by $h$ tends to $q$ or zero. Both contradict the $q/2$ forced by acceptance of B's truth and the $\sqrt{20h}$ deviation bound. Both fractions are therefore interior. On success, every retained A total differs from $t$ by $O(\sqrt h)$ along this subsequence, while $y_B/h$ has a strictly positive limit. This contradicts the necessary obstruction above. This compactness argument checks eventuality; the manuscript gives the explicit sufficient cutoff.

Scholz (17 November 2019), [§6, pp. 51–55](https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf), supplies scalar inversion and the recoloring principle. There is no conditioning the tests on cell geometry or on joint success. The counterexample disproves the universal success claim, not the strict unconditional comparison, and gives neither a conditional guarantee nor a useful minimum size.
