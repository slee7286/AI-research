# Does the short proof need the supplement?

Read line numbers against [the frozen cut](../paper/last-iterate-sgd/main-proof.md) at `387712bae799003abbc0966bf3e6e0acb13e82bc`, not against the longer draft. The question is logical sufficiency for the two square-model claims, not the novelty of individual steps. Lines 3 and 5 (definitions and hypotheses only) are inputs. The theorem and corollary conclusions themselves cannot serve as lemmas. Line 7 gives credit only.

## Backward trace

### U. From almost-sure little-o back to the schedule

1. **All indices (30 ← 26–28).** For a given instance the minimizer in 17 satisfies $f(w)-f_*\le Y_\lambda(x)$ and $\|x-w\|/\lambda\le\sqrt{2Y_\lambda(x)/\lambda}$. Thus one needs vanishing $Z$ along the entire tail. For each fixed positive reciprocal integer, infinitely many hits imply at least one hit after *every* deterministic start. The bound in 28 controls that event by taking the finite end to infinity first (increasing union), then starts with vanishing right side. Countably many levels suffice. No intersection over oracles. Eventual ratio below one implies big-O with the same steps.
2. **Can a rare kick escape after entry? (28 ← 23, 26.)** For large deterministic $n$, $\{\tau>k\}$ is known before the response. The stopped increment equals $1_{\tau>k}(Z_{k+1}-Z_k)$, so it **includes** the jump into the crossing, not just the increments strictly before it. An initial hit costs $Z_n$; on no hit the terminal value is nonnegative. The upper bound includes the full nonnegative error tail. Entry need only be cheap in expectation: $Z_k/k\le a_k\Delta_k$ and 15 force liminf of $\mathbb E Z_k$ zero, else the harmonic sum diverges. This supplies arbitrarily late deterministic starts while error tails vanish. No block deadline, independence, pathwise noise bound or overshoot estimate is required.
3. **Error budget (23 ← 19–21, 15).** Keep the change of normalization: dividing 19 by $\mu$ adds $(q-1)Z_k$, at most $a_k\Delta_k/4$. Indeed $q^4=(1+1/k)L_k/L_{k+1}$ lies between one and $1+1/k$ eventually. Also $\lambda-\mu\le\lambda/(4k)\le a_k$ once $\lambda^2\le4$, and $a_k^2/\mu^2=q^2/(kL_k)$ with $q^2\le\sqrt2$. The two terms are summable in expectation by 15 and finite mass. Initial nonmonotonicity costs only finitely many finite terms.
4. **Signed comparison (19 ← 17, 13).** Subtract the current minimum after testing the old minimizer at the new iterate. The change in inverse scale contributes $(\lambda-\mu)/(2\lambda\mu)$ times squared distance. The support term contributes at most $-a_k/(2\lambda\mu)$ times that distance squared by testing at the current iterate. One cannot simply drop the positive scale cost. For fixed positive parameter, compactness gives convergent subsequences of minimizers; passing the minimizing inequality against each fixed competitor to the limit and using uniqueness yields continuity. No future response enters $w$.
5. **Distance (15 ← 11–13, 3–5).** The square is a closed convex box. Projecting cannot increase distance to a feasible comparator. The mixed term is integrable by bounded distances and the conditional raw bound. Conditioning replaces the response by a global support at the current point, not at the comparator. A constrained minimizer exists by continuity and compactness. The expected squared distances telescope, leaving twice the weighted expected gaps bounded by initial squared distance plus twice the step-square sum. The steps $1/(kB_k)$ are positive, finite and fixed by the target alone, with summable squares even without the finite-mass hypothesis.

### N. From infinite limsup back to the split

1. **One event (60 ← 40, 46 or 58; order in 34).** At actual indices $n=k+1$ or $N_j$, the lower ratio is at least $T_n/(2B_n)$ infinitely often. This deterministic bound exceeds any given finite number on a whole tail. Thus even a finite path-dependent constant fails on the *same* event. For fixed $L$ and a proposed entire schedule, the positive finite $T_k$ make the nonnegative series in 40 either infinite or finite. This decision uses no draws. Neither branch optimizes over instances at each horizon.
2. **Infinite energy (46 ← 42–44).** Projection clips coordinates separately. On $D$, the absolute-value gap is exactly the first coordinate (the minimum is zero); $-a_k(1-d)=h_k$ makes its next value at least $\min(1,h_k)$. Take $h_k=T_k$: only late hits matter, when $1\ge T_k\ge T_{k+1}$. The denominator of the probability is at most five times $\max(a_k,h_k)^2$. Truncation preserves divergence: either infinitely many terms reach one or the tail is unchanged. The events use deterministic thresholds and fresh independent uniforms, as required by the second Borel–Cantelli lemma. Given past uniforms the two centered outcomes have weighted numerator $-d+d^2/d=0$ and centered second moment $(d^2+1)/(1+d^2)=1$. Adding the squared mean gives two, not a variance allowance of two. Zero steps are treated separately. Starting at $(1,0)$ the iterates are measurable by recursion, with second coordinate zero; the convex global 1-Lipschitz objective admits support $(1,0)$ everywhere visited, including the boundary.
3. **Finite energy: barrier (58 ← 54–56).** The area from $b_j/2$ to $b_j$ suffices. At first entry by $N_j$ the previous coordinate exceeds $2b_j$; keeping at least three quarters and then losing at most $b_j/16$ leaves more than $23b_j/16$. The later drop uses only steps $e$ through $N_j-1$ (none when $e=N_j$). Without entry the coordinate still exceeds $2b_j$. The relative step bound follows on each band from $a_k m_j\le b_j/8<y/4$, also above the first band by the same bound for $j=1$. Thus no step clips. The touching endpoint belongs to the smaller-coordinate band; monotonicity gives a support by integrating the slope on either side, including at any jump and at zero. All slopes are at most one, so the response is measurable, deterministic and has raw squared norm at most one. This constructs one global function with constrained minimum zero, not one per band.
4. **Finite energy: simultaneous choices (54–56 ← 48–52).** Bounded $T$ and finite energy give finite $H$, including if all steps vanish. For each fixed $j$, go past the preceding index and both decay cutoffs, then take $T_n A_n\le b_j^2/16$. This gives all three constraints with positive slope. To see the required liminf, expand the strict prefix before summing. The factor $u_nT_n=n^{-5/4}M_n^{-3/4}$ on $n>k$ costs at most $4k^{-1/4}M_k^{-3/4}$ in sum. Multiplying by $T_k$ gives $4/\sqrt{kM_k}$. Hence the weighted average in 50 after division by $W_m$ tends to zero; an eventual positive infimum would survive deletion of a fixed finite prefix. No infinite-sum interchange is needed.
5. **Common scale (40 ← 36–38, 5).** $1/L_n\le P_1$ gives the factor two. On each successive first doubling $i\to j$, $\sum_{i<n\le j}w_n/P_n\ge(P_j-P_i)/P_j\ge1/2$. Thus $u_n\ge w_n/(2P_n)$ has infinite sum. The inclusive update contributes $1/n^2$ to the ratio increment; the additive one in $M$ subtracts $1/[n(n-1)]$, essential even at ties. The nonnegative eventual decreasing ratio has limit zero, else $u_n=O(n^{-2})$. Meanwhile $M_n/L_n\ge P_n\to\infty$. This gives both the uniform tail enlargement and the decay needed above.

### D. Back from failure at an attainable target

1. **Negation (64 ← 66 or 78, U).** For each common schedule, choose one admissible finite-mass profile and one instance before the draws. Infinite limsup almost surely contradicts big-O even with an event depending on that pair. U supplies a different, target-specific guarantee. Failure for a divergent endpoint alone would not do this.
2. **Finite pilot energy: target (78 ← 76, 74).** At $N_j$, $1/L_{N_j}\ge1/(j^2k_j)$, hence $B_{N_j}\le D_j$. The reusable part of 58 ends at $m_j b_j/2$; it does not require $m_j=T_{N_j}/b_j$. This gives a ratio at least $2j$ on the one staircase. The reciprocal in 76 is bounded by one and positive already from its first term. Each term decreases weakly; multiplying by $n$ makes each nondecreasing. Taking suprema preserves those orders separately. Since $D_j^4\le k_j^3/2^{k_j}\to0$, $n/L_n$ tends to infinity, not just along a subsequence. The mass through $N_j$ of each term costs at most $(1+\log N_j)/(j^2k_j)$ and its tail at most $1/(j^2k_j)$ by integrating $x^{-2}$. Bounding finite partial sums by the sum of these bounds gives convergence since $\log N_j=k_j\log2$. No interchange of a supremum with equality is needed.
3. **Finite pilot energy: indices (74 ← 68–72, 56).** $H$ is finite since $B^0$ is bounded and the pilot energy is finite. For fixed $j$ the exponential denominator ensures the first and third constraints eventually; use $D_j A_{N_j}\le b_j^2/(64j)$ arbitrarily late to get the second. Indeed the strict prefix comprises exactly blocks $0$ through $k-1$. In block $i$, Cauchy–Schwarz costs $e_i 2^{i/4}(L^0_{2^k})^{1/4}$. After normalization each shifted energy-root vector costs at most its norm times $2^{-h/4}$ at lag $h\ge1$. Triangle first on finite prefixes bounds all norms uniformly. Now $\sqrt{L^0_{2^k}}=\sqrt{k\log 2}\log(k\log 2)$ on the indicated tail, comparable to $\sqrt k\log k$. An eventual positive lower bound for $k^{1/4}c_k$ would force divergence in 72. No regularity beyond the pilot is needed here.
4. **Infinite pilot energy (66 ← 42–46).** Truncation still leaves infinite sum, so every consecutive block ends at a finite deterministic index. Heights are positive and at most one. Each block pays at least $1/5$ in total probability, not necessarily probability of a hit *in that block*. Apply independence across the individual draws. On late hits divide by the next pilot scale, no larger than the old one. Both $1/B_n^0$ and the block number tend to infinity. This uses the generic bound in 44, not the special enlarged-scale conclusion of 46.
5. **Pilot legality (66 ← 5).** The logs are positive from 16. The continuous extension of the product on that tail is increasing with logarithmic derivative times $x$ equal to $(1+2/\log\log x)/\log x\to0$, so its ratio to $x$ eventually decreases to zero. The mass integral becomes $\int_{\log\log 16}^\infty t^{-2}\,dt$; the constant prefix is finite. The split at this pilot concerns the proposed schedule, not the one supplied by U.

## Independent forward construction

A separate source-order pass by the same integrator, not a blind second reader. I used the frozen Git blob, displaying the definitions through the first sentence of 5, omitting 7, 60 and the stated corollary (62–64), and did not consult the backward trace in this pass. The series under test is the sum of $1/(nL_n)$. Keep conditional implications as nodes: joining two energy branches requires *both implications*, never both incompatible assumptions.

1. **Start from a target and arbitrary legal oracle.** Lines 3–15 yield a predictable comparison valid for every feasible past-dependent point. Its fixed-point application bounds the expected weighted gaps. The minimizing comparison at the old scale (17–23) instead gives a normalized process with future conditional increases financed by those same weighted gaps plus a deterministic multiple of mass. Thus for finite mass there are two sequences tending to zero along common starts: the expected normalized envelope along a subsequence, and the full expected tail payment. Lines 26–30 control the probability of *any* subsequent crossing by their sum divided by the level. As the starts escape, the tail supremum goes to zero almost surely by the countable levels. The two parts of the minimized value bound value error and displacement respectively. This yields actual last-gap little-o, hence big-O, with one target-specific choice across oracles.
2. **Start instead from arbitrary steps.** Lines 34–40 convert infinite mass into a larger decaying scale with the same mass status. Extract two reusable statements in source order. For any positive deterministic heights with divergent truncated relative energy, 42–46 give a legal fixed law that delivers their clipped heights infinitely often at the next iterates. For any bounded schedule and slopes meeting 56, the construction in 58 delivers their half-band areas at the chosen indices. These statements use neither a terminal horizon nor a target-specific oracle change during sampling. The first applies at infinite enlarged energy because next scale is eventually no larger. Otherwise 48–52 give weighted mean tending to zero and hence the late small products needed in 54–58. The second applies with area half the enlarged scale. Dividing either output by the original scale yields almost-sure infinite limsup. This excludes any big-O schedule in the divergent case and closes the equivalences.
3. **Reset only the target.** For the same arbitrary steps, 66 supplies a regular finite-mass pilot. In its high-energy case choose the deterministic block heights; the first reusable statement applies because the block probability payments sum to infinity. The height relative to the next pilot scale escapes every finite level. In the other case 68–72 bound a shifted sum of block energy roots, producing arbitrarily small scaled strict prefixes. Choose indices for 56 *before* constructing the target (74). The second reusable statement fixes one objective. Independently, the capped terms in 76–78 give the required reciprocal monotonicities and a summable mass majorant, and force the scale at those indices below or equal to the selected $D_j$. The objective therefore beats that scale by unbounded factors. Both profiles are attainable by step 1. Neither argument here uses the divergent-target branch as a black box.

The [source receipt](../experiments/d1-short-core-dependency-trace-sources.json) lists the forward graph. For each row `node lines parents...`, add the node when all parents are present, in order; `-` denotes a logical join. Only `model` and `profile` are roots; `prefix_notation` imports just the definitions of the strict prefix and step bound, not finiteness. A separate Python process checked source positions, coverage, order and reachability from the isolated cut. The edges are human-readable mathematical judgments, **not** inferred or verified by Python. The position of the normalized definition (21) is included in `entry` as well as in the drift calculation.

## Reconciliation after both passes

Both routes reach the two claims of the [working abstract](../paper/last-iterate-sgd/README.md#working-abstract) at `a0c7fa6d481a40c1b96cf508fec7069a61e0b08e`. The forward endpoint `last` matches U; `divergence` matches N; `pilot_large` and `pilot_small` together with `last` give D. No assertion in the abstract is needed to supply an edge. The comparison below is provenance, not a third proof.

|Full lines|Short lines|What must survive|
|---|---|---|
|35–65, 150|3–5, 11, 34, 64|Global support, raw conditional bound, same box and initial point, all finite nonnegative deterministic steps including zero. The schedule is target-specific in the upper result; the order reverses in the corollary.|
|73–79, 85–106|11–30|Specialize to Lipschitz constant one and moment bound two. Keep the old minimizer, signed parameter cost, harmonic entry and the stopped increment through the first hit.|
|110–124|34–40|Keep the unit correction, doubled partial sums, strict prefix and split at the enlarged scale.|
|138–146|42–46, 60|Specify heights, zero-step law and post-update index.|
|126–136, 146|48–60|Keep the finite-sum bound, all slope cutoffs, entry from above and area bound for general allowed slopes.|
|152–169|66–78|Separate pilot split, block truncation, strict dyadic prefix with a summable kernel and one reciprocal supremum, not one target per horizon.|

**Deletion test.** In the recorded graph suppressing either entry or the error budget loses the all-index conclusion. Removing either reusable witness blocks both complete claims. Removing just the enlarged scale leaves the attainable-target corollary; removing dyadic selection's prefix input or the admissibility check leaves the criterion but loses the corollary. These describe this derivation, not impossibility of other proofs.

**Disposition.** No missing premise or line to restore for those two claims. Keep the extract for specialist review at written level 2. It is not a replacement for the full positioning or bibliography. Line 67 and the unbounded-domain work in 73–85 are unnecessary on the square; lines 79–83 contain comparisons, not needed lemmas. Keep their credit and that of the doubling argument (110) in the paper. Lines 171–229 (logarithms, example, Proposition 2 and private randomization) can sit outside the main proof. Do not import stronger scope from them. Preserve the limitations and source record from 230 onward separately. No claim about eight-page fit, priority, formal verification or an independent referee. A changed proof, a lost hypothesis or a legal counterexample reopens the corresponding edge.

## Replay the structural checks

Run at the repository root with the original commits available. This checks the two source snapshots, not the correctness of the edges.

```sh
python3 -c 'import hashlib, json, subprocess
from pathlib import Path
r = json.loads(Path("research/experiments/d1-short-core-dependency-trace-sources.json").read_bytes())
def blob(record):
    data = subprocess.check_output(["git", "show", record["revision"] + ":" + record["file"]])
    assert hashlib.sha256(data).hexdigest() == record["sha256"]
    return data
c, a = r["control"], r["candidate"]
lo, hi = c["lines_inclusive"]
full = b"".join(blob(c).splitlines(keepends=True)[lo-1:hi])
assert len(full) == c["range_bytes"] and hashlib.sha256(full).hexdigest() == c["range_sha256"]
cut = blob(a)
assert len(cut) == a["bytes"] and len(cut.splitlines()) == a["lines"]
lines = cut.decode().splitlines()
g = r["forward"]
edges, used = {}, set()
for row in g["rules"]:
    node, loc, *needs = row.split()
    assert node not in edges and set(needs) <= edges.keys()
    assert needs or node in ("model", "profile")
    if loc != "-":
        used.update(map(int, loc.split(",")))
    edges[node] = set(needs)
assert sorted(used) == g["prose_and_equations"]
assert used == {n for n, s in enumerate(lines, 1) if n <= 78 and n not in (7, 60, 64)
                and s and s != "$$" and not s.startswith("#")}
def outputs(skip):
    have = set()
    for name, needs in edges.items():
        if name != skip and needs <= have:
            have.add(name)
    return sorted(have.intersection(("criterion", "common_failure", "last", "divergence",
                                     "pilot_large", "pilot_small")))
assert outputs(None) == g["outputs"]
for omitted, expected in g["withholding"].items():
    assert omitted in edges and outputs(omitted) == expected
print(len(full), len(cut), len(edges), len(used), outputs(None))'
```
