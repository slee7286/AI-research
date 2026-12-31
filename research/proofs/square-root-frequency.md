# One anytime machine beats the linear frequency conjecture

[Decision and independent review](../experiments/burst-suffix-prediction-separation.md#review-anytime-memory) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with derivation, challenges, comparison and drafting. The AI integrator reconstructed the argument and edited this record. Not external, human or formal verification. References to draft lines and packet filenames use the registration revision.

No. The proposed linear upper envelope is false. One deterministic machine M and an absolute b>0 satisfy, for every fixed real 0<c<1,

    liminf_{J→∞} log(1+N_M(J,c))/log J ≥ b√c,
    N_M(J,c) = #{integers 0≤j≤J : P_{2^j}(M) ≤ c 2^j}.

Here J runs through integers. M is fixed before both c and J. Thus even for this M the limsup divided by c is unbounded as c decreases to zero. Deterministic transitions suffice to refute a bound allowing randomization. This is an attainable exponent, not an assertion of optimality.

For every p∈[0,1] separately on iid Bernoulli(p) observations, all reports cover p with probability at least 1−255/16129 > .9. At every integer t≥1 on every path the interval length is ≤36w_t, with L_t=log[10(e+log t)], w_t=min(1,√(L_t/t)), natural logs. Only public time and the current state are available, no readback, horizon, retained inputs or seed. Fresh coins are permitted but unnecessary. P_n charges the largest number of joint configurations at any time through n, including all earlier peaks and temporary update and reporting configurations.

## Argument

Registration research/experiments/burst-suffix-prediction-separation.md:131–137, key burst-suffix-prediction-separation:4f03492e23493b68eab575043bc92f42e3a8d4cd7d88857f303992c1d18ed773, supplied source 48d54ab07ba69aa16186a4bfb5a081dbbdfcc9a9. Venue-free claim map research/unassigned/anytime-memory.md:5–19. The proof below is self-contained. The central change is to schedule just the low digit of an accumulated score by the public clock. Retain its quotient. The k-fold increase in scheduled time per vote both reduces the number of votes by k and lets the active counter coexist with only 1/k of the score alphabet. The peak fraction drops quadratically, but the error exponent only linearly.

1. Where the preceding converse spends the fraction. In research/proofs/peak-frequency.md:19–39, for n=2^j, m=2^{j−h_J}, h_J=ceil(log₂(64·37² L_{2^J})), write E_j=∫₀¹ Pr_p(m<τ_p≤n) dp for the first miss τ_p. Small spending ≤exp(−βL_n)/64 gives a common survivor experiment with small endpoint errors. The constants before the weighted tests are uniform: md²≤1/64 at d=37√(L_n/n), overlap >1/2 after both deletions, and good left endpoints have length ≥1/8. But at :43–81 the usable log drop is β/(4K₀) with K₀=2·37²+1, advantage a=1−exp(−β/(4K₀)) of order β, interior cutoff η of order a² and odds half-width W of order log(1/β) as β↓0. There are order βL_n guaranteed useful blocks per weight and order βL_n/W packed weights in the large-L regime, with a³ in the node charge. The certified fraction there is proportional to β²a³/W, hence of order β⁵/log(1/β), not β. At :83–85 the residue classes spend ≤.1 each and the finite bound is h_J(1+(32/5)exp(βL_{2^J})), giving exponent at most β at that certified fraction. Keeping only overlap halvings instead costs L_n² in the spending exponent (research/proofs/overlap-halving.md:11–15,37–54). Neither calculation proves linearity. Step 9 below shows why a linear spending conjecture itself fails, not just this extraction of constants.

2. Calendar and held report. Use the grid and held-label convention of research/proofs/positive-frequency.md:13–21,33, but a different schedule and refinement. Epoch i≥0 is [B,2B−1] in observation times, B=2^i. Put u=1+floor(log₂(i+1)); level u consists of epoch indices A=2^{u−1}−1 through 2^u−2. For each s≥1, k=2^s and integer r≥k, give the pair (k,r) level

    u=2048 k(2r+1)=4096 k(r+1/2).

These levels are distinct by the power of two dividing u. Make epochs A,…,A+2^r−1 special at that level; 2^r≤2^{u−1}. Every other epoch is ordinary. This partitions an infinite, prespecified calendar, not a schedule tailored to the fraction tested.

Let g=g_i be the largest power of two with g²u≤B, g_{−1}=1, G=g_{i−1}, ρ=g/G. Since u≤i+1≤B and B/u never decreases or more than doubles, ρ is 1 or 2 and u/B≤g^{−2}<4u/B. On entry hold a∈{0,…,G}, initially 0. Until the last tick display

    I(a,G)=[max(0,a−3)/G, min(G,a+3)/G].

At the last tick use the offset z below, replace a by a′=clip_{[0,g]}(ρa+z), immediately report I(a′,g), and carry only a′. On a surviving entry |a−Gp|≤3, so y=gp−ρa satisfies |y|≤6. It suffices that |z−y|≤3 since projection cannot increase the error. For p∈[0,1] the invariant is exactly coverage by that label. Epoch zero has only its final report, which is [0,1]. A label made at epoch i is displayed from 2B−1 through 4B−2. Throughout this range 10(e+log t)≥5(i+1), so u≤1+log₂(i+1)≤2L_t; also t<4B. Thus length ≤min(1,6/g)≤min(1,6√(32 L_t/t))≤36w_t even after errors. No extra accuracy assumption is used.

3. Ordinary epochs. Write [v]₃₂ for the unique representative modulo 32 in [−16,16). Take H=B/g, count all bits modulo 32H and use z=[floor(R/H)−ρa]₃₂ with final residue R. For full count x, if |x/B−p|≤2/g then |floor(x/H)−gp|≤3, so the offset from ρa has absolute value ≤9 and is recovered exactly. Conditional failure probability on a valid entry is at most 2exp(−8B/g²)≤2exp(−8u). Here and below for m fresh bits the probability of |x/m−p|>v is ≤2exp(−2mv²): the centered log mgf and its derivative vanish at zero and its second derivative is a tilted bit variance ≤1/4; integrate twice and use exponential Markov with parameter ±4v. This includes p=0,1.

4. Special epochs: measurements and score. Let T be the largest power of two ≤16r, so 8r<T≤16r and k divides T. Use T rows, each with k successive public slots numbered l=0,…,k−1, each lasting 256g² actual observations. The entire schedule, including skipped slots, fits:

    256g² k T ≤4096 k r g² < u g² ≤ B.

Pad the rest of the epoch by ignoring inputs. Every path uses one slot per row, selected before that row from the current score. In the active slot use m=128g² designated fresh bits, H=m/g=128g. Initialize the counter to H/2 and increment it on ones modulo 32H=4096g. From its final residue R form

    D=[floor(R/H)−ρa]₃₂,     V=D+16 ∈ {0,…,31}.

Thus one vote estimates a bounded offset; it is not a full count. In analysis let S be the sum of the V's so far, initially zero. At epoch end use z=floor(S/T)−16, the floor of the average of the D's. This rule, including every wrap and tie, is defined even on invalid entries.

5. Partial serialization and full workspace. At row boundaries encode S=k b₀+w, 0≤w<k, 0≤b₀<32T/k since S≤31T. Hold b₀ and one word of 4096g values with w in it. Mark ready. In slot l only a ready path with w=l engages. It erases w before using that same word for R; the clock now specifies the erased value, not the high quotient. Save V in five bits and erase R. Reload and update in place:

    w ← (l+V) mod k,       b₀ ← b₀+floor((l+V)/k).

Mark done until the next row. All other paths keep their encoded score and ignore that slot's inputs. Thus there is exactly one activation, even if the new low digit is a later address. Induction gives the claimed encoding of S after every row. The final offset is floor(b₀/(T/k))−16, read from the top five bits of the fixed-length quotient word. No full S is held beside a sample counter. This interpolates between keeping a whole score and the full public scan in research/proofs/serial-refinement.md:35–50,72–74; see also sparse-envelope.md:35–50,80–84. Keeping the whole score during the measurement would lose a factor k. Scanning every score separately would not have the displayed time bound for unbounded r at fixed k.

Here are implementation details to make the charge explicit. Special i≥32; 2^i≥4(i+1)³ there by induction, so g≥u≥T,k. The word has d=12+log₂ g bits and the quotient 5+log₂(T/k)≤d. A bit pass compares w with the public l using one equality flag, a pass clears/initializes the active word to H/2, then m ticks count by cyclic successor. The high five residue bits and low five bits of ρa suffice for V. Clear the word; write its low s bits by adding V to the public bits of l from low to high with bounded carry. The remaining carry is floor((l+V)/k); add it through the quotient in place. The initialization, comparison, extraction, clear, reload and high update fit in 16(d+1)≤128g² non-sample ticks (log₂ g≤g and g≥u on special epochs). Use fixed tick positions, padding and flags even on skipped slots. Carry starts at most 31 and stays bounded. No stored pointer, second counter, private clock or unbounded temporary copy of l is needed. The time-indexed maps for cyclic successor, unchanged and bounded label shifts are as in positive-frequency.md:35. The ordinary update similarly uses only five high residue bits and low label bits for z. At rollover save the bounded offset, erase work registers, shift a by at most one bit, add and clip in place. Endpoints can be emitted successively by shifting and restoring the label with a bounded clipping deficit. Reserving [−16,g+16] for the label suffices; flags for phase, input, equality, active/ready/done, bounded carry, offset, and clipping cost an absolute factor. The new epoch's work registers are not live at the preceding refresh.

Consequently even counting all these joint configurations at the same public time, including invalid paths, the ordinary cost is O((g+33)32B/g)=O(B). In a special epoch it is

    O((g+33)(32T/k)(4096g)) = O(g² T/k),    g² T/k ≤ B T/(u k) < B/(256k²).

Waiting, active and done paths all fit this product, not just the most likely path. Fix a single absolute K≥1 bounding the two costs by KB and KB/k² respectively. No factor in K depends on k,r,i,p,c,J.

6. Conditional accuracy and first-miss sum. Fix p and any surviving entry history. At each row start the address is already determined; the entire fresh row consists of disjoint slots with the same measurement law. Therefore the chosen block has that law given the past, independently of which low digit selected it. This iterates without conditioning on future addresses. If the selected x satisfies |x/m−p|≤1/(2g), then floor(x/H+1/2) differs from gp by at most one. Its offset from ρa is within 7, hence the modulo calculation gives precisely that offset and |D−y|≤1. Even on a bad block |D−y|≤22. Each bad-block probability is ≤2exp(−64) conditionally. If at most T/32 blocks are bad, averaging and flooring gives |z−y|≤2+22/32=43/16<3. Otherwise a subset of at least T/32 rows is bad. Conditional iteration for each fixed subset and union over subsets bound the probability by

    2^T (2exp(−64))^{T/32} ≤ exp(−T) < exp(−8r),

since (64−log 2)/32−log 2>1. No vote independence across different entry histories is needed.

A first miss occurs only at a refresh, on a valid entry. With q=1/128>2exp(−8), the ordinary costs at level u sum to ≤2^{u−1}·2exp(−8u)≤q^u. A whole special run costs ≤2^r exp(−8r)≤q^r, and for each r there are at most r eligible k. Sum over the entire calendar, not only certified cheap indices:

    Pr_p(τ_p<∞) ≤ Σ_{u≥1}q^u + Σ_{r≥1}r q^r = 1/127+128/16129 = 255/16129.

This is a single simultaneous guarantee per p. Holding an unchanged interval adds no fresh miss opportunity.

7. Historical peak and density. At any j in a special run, even charging the whole epoch j at the first tick 2^j, all epochs before A cost at most K2^{A−1}, and the run through j costs at most K2^j/k². Thus for A+2s≤j<A+2^r,

    P_{2^j} ≤ K max(2^{A−1},2^j/k²) ≤ K2^j/k².

There are at least 2^r−2s≥2^{r−1} such indices (2s≤2^s=k≤r≤2^{r−1}). Do not count 2^{A+2^r}, which can start an expensive epoch. For fixed k and every sufficiently large J choose the largest r≥k with 2^u−2≤J. The next level at this same k has index u+4096k. Hence J^{1/(4096k)}<2^{r+3/2} and

    N_M(J,K/k²) ≥ 2^{r−1} ≥ (1/8) J^{1/(4096k)}.

Only the analysis chose k. For a given c take the least dyadic k≥2 with K/k²≤c. Then 1/k>√(c/K)/2, also for k=2 since c<1≤K. This proves the claim with b=1/(8192√K). In particular for c_k=K/k²<1 the exponent divided by c_k is at least k/(4096K)→∞. The calendar is one witness against every proposed coefficient, not a family switching with J.

8. Relation to prior evidence. The earlier calendar (research/experiments/square-print-only-theorem-recovery.md:239–251; positive-frequency.md:37–47) thins individual epochs and gets an exponent proportional to its certified fraction. It never upper-bounds other machines. The old uniform converse (research/experiments/square-anonymous-print-equivalence.md:286–298) makes the fraction depend on the exponent. Our fractions tend to zero with their guaranteed exponents, so neither that result nor the sparse-endpoint obstruction (square-anonymous-print-dependency-equivalence.md:262–270 in the same directory) is reversed.

9. Direct first-miss falsification. Use exactly the windows of step 1, J=2^u−2 at a special level and A+max(2s,h_J)≤j<A+2^r. For fixed k these indices exist for all large r: h_J=O(log u). Only the h_J special refreshes in epochs j−h_J through j−1 can cause a first miss in (2^{j−h_J},2^j]. There is no refresh at this large 2^j. By step 6, uniformly in p and hence after integration,

    E_j ≤ h_J exp(−T) ≤ h_J exp(−L_{2^j}/(2048k)).

Indeed L_{2^j}≤log(10(e+log 2))+u log 2≤2u here, and 2u/(2048k)=4r+2<8r. Also L_{2^j}≥log(5(j+1))≥log 5+(u−1)log 2. For any proposed absolute A₀>0 choose k>2048 A₀K and then let r grow. At c_k the last bound is o(exp(−A₀ c_k L_{2^j})), since log h_J=o(L_{2^j}). Thus even an arbitrarily small fixed positive prefactor cannot restore that linear-exponent lower price per cheap window. This calculation is separate from the actual count contradiction in step 7; defeating a sufficient proof route alone would not refute the question.

Source checks and search record (2026-12-31). First ran python3 -B -m research.tools.literature search on '"branching programs" AND "estimation"' and '"finite memory" AND "coin"' with --limit 8 (both empty). Broadened to '"finite memory" OR "finite state" OR "branching programs"' --limit 16 (11 hits, no verified new relevant work) and '(streaming OR memory) AND ("mean estimation" OR "bias estimation" OR "confidence sequences")' --limit 12 (empty). All four local searches exited 0. No index rebuild, web, papersearch or citation-provider calls. Five previously recorded works, zero newly verified relevant works. Local title/abstract coverage is limited; no inference of absence. sha256sum *.pdf matched all five pins at research/experiments/burst-suffix-prediction-separation.md:44–48. Checked primary text using document extraction and again with pdftotext -layout at the cited model, statement and proof pages. Compared exact local editions; no live edition or withdrawal checks. The primary comparisons are context, not assumptions of the witness.

- Berg, Ordentlich and Shayevitz, Deterministic Finite-Memory Bias Estimation, COLT 2021 PMLR 134, berg.pdf pp. 2–3 (1)–(7), Thm 1 and Cor 2; pp. 5,9 (10),(24)–(29). Fixed deterministic time-invariant update, S states, worst-case long-run average quadratic risk Θ(1/S), with the lower order credited there to the randomized lower bound. The proof weights estimation classes by stationary mass and holding times. Neither that risk nor its clock assumption supplies a bound on first misses for a growing clocked machine. Our coverage is not an average-risk theorem for fixed S.
- Anonymous, Finite-Memory Bernoulli Estimation at a Fixed Horizon, fixed.pdf, six-page working paper, Zenodo file record 25432659 (prior pin research/experiments/square-iclr-direct-transfer-audit.md:37,52), pp. 1–4 §1, Thm 2, §§2.1–2.3. Design may depend on n,S; a stationary randomized kernel without time signal uses a cycle delay decoded at that evaluation time. The stated terminal MSE upper bound for large n,S is C max{S^{−5/4},n^{−5/6}}. This is neither an all-time confidence event nor the public-clock control.
- Wu, Wang and Deng, The Cost of Working Memory in Streaming Mean Estimation, arXiv:2610.39540v1, wu.pdf p. 4 (2.1)–(2.3), pp. 13–17 Appendix A (A.3)–(A.16) and bounded-input paragraph after (A.18). Known horizon and public time, terminal Gaussian risk and baseline safety, persistent states with unrestricted within-update work. The Bernoulli subroutine uses modular counts, a four-state amplifier and a growing label times shrinking counter; for dyadic M the bounded-input reduction gives O(M^{−2}) terminal MSE with O(M) states and O(M²) samples. Taking M of order 1/w_n with a sufficiently large constant permits a fixed-time interval by Markov, not simultaneous coverage. See the matched adaptation in research/proofs/live-state-bound.md:29–37. Here all temporary states are counted explicitly; we do not import free workspace or the binary amplifier.
- Hughes, Sharp S^{2/3} law for decision graphs, sharp.pdf, Dec 26 preprint pinned as Zenodo 25803644 v2 in the prior record, pp. 2–3 Lemma 4 (1), Remark 5. Orthogonal increments, spread and Hölder control total nodes of read-once independent-bit graphs. This is the prior node method, not a peak-frequency statement; no sharp constant or formal certificate used.
- Howard et al., Time-uniform, nonparametric, nonasymptotic confidence sequences, arXiv:1810.08240v10, howard.pdf p. 1 (1), p. 8 Thm 1, pp. 25–26 Appendix A.1 (38)–(46). Geometric epochs and summable crossing allocations for sub-gamma boundaries control time-uniform error, not configurations. Our direct conditional error calculation does not require an imported boundary.

## Adversarial checks

I checked the proof by separate calculations, not external review.

- Reverse count: at completed levels alone log₂(1+N)≥r−1, log₂ J≤u=4096k(r+1/2). Their limiting ratio already contradicts a limsup bound at K/k², without interpolation to arbitrary J or c. Charging previous epochs needs 2s steps because the new fraction is 2^{−2s}, not 2^{−s}; the complete-level check still loses only 2s indices. The stronger all-large-J conclusion uses the spacing in step 7.
- Alternative tail check: if I_h indicates bad noise in the h-th chosen block, conditional on all earlier rows E[exp(48 I_h)]≤1+2exp(−16). Iterate, then apply Markov to ΣI_h>T/32. The result is ≤exp(−(3/2−2exp(−16))T)<exp(−T). This requires no conditioning on the final score or on future success. Even adversarial bad offsets cost at most 22 each, so the test includes biased wraps and both rounding ties.
- The score split can be checked directly from k·floor((l+V)/k)+((l+V) mod k)=l+V. Crucially the clock does not identify b₀: it is charged throughout. Without done, starting at low 0 with k=4 and V=1 on each activation would engage at 0,1,2,3 in one row. Without erasure the active Cartesian product could instead cost order g²T. Neither shortcut is used.

## Independent reconstruction and scope

I reconstructed a row as one conditional measurement, not k independent votes. A ready flag consumes the matching low digit once; without done status a later slot could sample again. The quotient persists, but the erased remainder and active counter never need a product alphabet. Restoring the remainder plus bounded carry recovers the full score and its top bits even at a wrap. The deterministic display persists until just before the next refresh; at the far end the factor 6 sqrt(32) is below 36. Conditional exponential tilting of bad-row indicators at 48 gives a tail at most exp((2 exp(−16)−3/2)T). A union bound over first misses gives 255/16129. I discarded 2s initial indices for the previous peak and used the next level for this same k to bound J; the exponent has one factor of 1/k while the state fraction has two. This is a single machine even as c varies; the onset is not uniform in c.

Berg et al. COLT 2021 pp.2–3 Theorem 1 and Corollary 2 concern fixed-state long-run risk. Wu et al. v1 Appendix A pp.13–17 use modular terminal estimation. Howard et al. v10 Theorem 1 p.8 controls time-uniform error, not peak states. Partial score serialization is the distinguishing mechanism here, not stitching alone.
