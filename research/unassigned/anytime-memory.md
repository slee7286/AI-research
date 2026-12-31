# Memory for anytime inference

**Statistical learning theory.** A sensor discards every observation after updating its state. Can it report an interval that stays valid however long a user watches, with barely enough memory to store the latest answer?

Start with independent Bernoulli observations of unknown mean $p$. At time $t$ a one-pass algorithm has a public clock, fresh randomness and at most $S_t$ persistent states. It reports an interval determined by the clock and state; old outputs and discarded random bits cannot be read back. There is no terminal horizon. For each $p$ require a single event of probability at least $1-\delta$ on which **every** interval contains $p$. Impose a deterministic width cap at each time.

**Theorem target.** Determine the smallest growth of $S_t$ permitting widths within a universal factor of

$$
 w_t=\min\left\{1,\sqrt{\frac{\log\log(e^e t)+\log(1/\delta)}{t}}\right\}.
$$

Measure states, not just bits: different powers of $t$ can both look logarithmic in bits. Is the space needed to update the answer larger than the space needed to display it? Does continuous validity increase that cost beyond accuracy at one known time?

## Claim map · a separation at 90 percent coverage

**31 December · [Matching frequency converse](../proofs/frequency-converse.md), written 2.** Every fixed honest machine has at most exponent $\min(1,A\sqrt c)$ for the number of dyadic indices through $J$ at which all-history peak configurations are at most $c$ times sample size (limsup in $J$, then $c$ small). Together with the construction below this pins down the square-root order. The key change is to stop an auxiliary test before copying common transition rows outside an odds band for the original laws. This localizes the graph cost without a penalty for elapsed time. The leading coefficient and the comparison with fixed-horizon estimation remain open.

**31 December · [Partial score scheduling rules out a linear exponent](../proofs/square-root-frequency.md), written 2.** One deterministic public-clock machine for iid Bernoulli observations has simultaneous coverage at least $1-255/16129$ for each mean, pathwise width at most $36w_t$, and, for every fixed $0<c<1$,

$$\liminf_{J\to\infty}\frac{\log(1+\#\{0\le j\le J:P_{2^j}\le c2^j\})}{\log J}\ge b\sqrt c$$

for an absolute $b>0$. In selected runs the machine scans $k$ public slots for the low digit of a vote sum. Only the matching slot uses a sample counter, replacing that digit while retaining the quotient. This reduces the peak fraction to $O(k^{-2})$ while retaining an exponent of order at least $1/k$. The peak includes earlier epochs and temporary configurations. Neither $c$ nor $J$ is supplied to the machine. Thus no universal upper exponent proportional to $c$ holds as $c$ tends to zero. The matching upper order remains open. Reopen on a coupled slot, rollover or first-miss defect. Seek a matching upper bound on frequency, not another isolated cheap time. AI-assisted derivation and checks, not human verification.

**31 December · [Positive frequency](../proofs/positive-frequency.md), written 2.** One infinite deterministic Bernoulli confidence machine meets the 36-width multiplier and simultaneous coverage with all temporary states charged. For every fixed $0<c<1$ and all sufficiently large $J$ depending on $c$, at least $J^{bc}$ indices $j\le J$ have $P_{2^j}\le c2^j$, for one absolute $b>0$. No fraction is input to the machine. This is compatible with the previous sparsity theorem, not a fixed-horizon converse. Reopen on a rollover or joint-error defect. The linear converse fails by the stronger construction above.

**31 December · [Frequency of low peaks](../proofs/peak-frequency.md), written 2.** For each $\alpha>0$ there is a fraction $c_\alpha>0$ such that only $O_\alpha(J^\alpha)$ dyadic indices through $J$ can cost at most $c_\alpha 2^j$ peak states, uniformly over honest machines at the stated width. Charge the first coverage miss, not repeated errors. Vanishing fractions therefore occur subpolynomially often. This sharpens the limsup obstruction without excluding sparse savings. Not a bound on final-layer width, and not linear in bits. Reopen if the common survivor mass, original odds packing or window disjointness fails. Test attainable counts for each fixed fraction. No venue.

**31 December · [Arbitrarily slow sparse overhead](../proofs/sparse-envelope.md), written 2.** For every eventually positive nondecreasing $F$ tending to infinity there is one public-clock machine with $P_n L_n^2/(nF(n))$ tending to zero on a deterministic subsequence, retaining the 36 width multiplier and simultaneous 90 percent coverage. Folded votes remove scale-dependent bias and backward spending pays for old peaks. This is compatible with strict divergence below. Reopen on a transient-state product, reflection or coverage loss. The kernels may depend on F; next ask about dense times, not a different sparse exponent.

**31 December · [Overlap halving](../proofs/overlap-halving.md), written 2.** Fail for a bounded subsequence of $P_nL_n^2/n$. The earlier band argument already implies divergence. The added result is a first-order exponential lower bound on integrated first misses in a separated window and a finite spending inequality for arbitrary disjoint such windows. It survives transient workspace and does not rely on a particular scan. Reopen for overshoot or restart-law errors. Next: how slowly can normalized peaks diverge along a subsequence?

**31 December · [Serial refinement](../proofs/serial-refinement.md), written 2.** Fail for positive liminf at power $3/2$. Scan public slots for every score; count only on the matching slot and reload the new score after erasing the counter. This charges every waiting path and every transient, with the same 36 multiplier and simultaneous coverage at least $1-639/65024$. Along sparse endpoints $P_n/n=O(b^4/U^2)$ with $b=O(\log U)$ and $L_n$ of order $U$. This leaves a slowly varying gap to the lower bound at power two. Test that endpoint rather than one more intermediate exponent. No fixed-time separation follows.

**31 December · [Sparse weak votes](../proofs/weak-votes.md), written 2.** Fail for positive lower limit. A single randomized machine with public time covers each Bernoulli mean simultaneously with probability at least $1-639/65024$ and width at most $36w_t$ on every path, yet $\liminf P_nL_n/n=0$. Sparse runs use an OR of unanimous groups, not Wu et al.'s fixed high-reliability votes. Earlier peaks and transient configurations are charged. This improves the bounded-subsequence result without contradicting infinitely-often peaks. Next: test positivity with $L_n^{3/2}$ in the numerator. No terminal-risk or private-clock extrapolation.

**Eventual divergence refuted · [rare refreshes](../proofs/rare-refresh.md), written 2, 31 December.** For all Bernoulli means one public-clock machine with multiplier 36 has simultaneous coverage at least $1-159/4064$ and $P_n L_n/n$ bounded along an unbounded deterministic subsequence. During rare epochs reuse small residue counters in independent groups. Agreement within two offset units lets any accurate member certify the representative. Joint storage includes the held display and earlier peaks. Contrast Wu et al. Appendix A, Lemma A.3, a clocked binary test. Reopen for a wrap, selection or joint-state defect. The positive liminf at this normalization remains open. No contradiction to infinitely many linear peaks, no change of venue.

[Written proof, level 2](../proofs/live-state-bound.md). For any fixed width multiplier $C>0$, $L_n=\log(e+\log n)+\log 10$, the peak state requirement through $n$ is $\Omega_C(n/L_n^2)$, whereas a known terminal report alone needs and admits order $1/w_n$ states for large $n$, counting intermediate storage too. This rejects display-scale anytime memory, not all sublinear memory. The exact count gives $t+1$ states and leaves a gap. Reopen for a failure of the survival reduction or the clocked decoder. The peak order itself is unattainable, as follows.

**Strict peak obstruction.** [Proof](../proofs/band-survival.md), written 2: for every single valid machine, $P_{n-1}=\max_{1\le t<n}S_t$ satisfies $P_{n-1}L_n^2/n\to\infty$. A first miss of a narrow band is unlikely late inside it on average, yet remains likely just outside. A drift version of Hughes's spread argument bounds every Taylor coefficient of this test. At the proposed peak, uniform propagation from inside to outside is impossible. This is stronger than the old constant bound, not a quantitative multiplier or a linear lower bound. Reopen on any failure of the suffix, band or all-orders argument. The next result rules this out.

**Linear peaks are unavoidable.** [Proof](../proofs/linear-peaks.md), written 2. Every such machine has $P_{n-1}\ge c_C n$ infinitely often. From a shared surviving start, a binary suffix test must drive down error at many prior odds. A block can only do so through states near those odds under the original laws. Pack disjoint odds windows, then integrate over means. The exact count attains a linear upper bound with a universal width multiplier. This closes the sublinear question, not the pointwise peak order. Reopen on a failure of survival or odds localization. The stronger positive liminf is false.

**Peak density can vanish along a subsequence.** [Construction](../proofs/sparse-peaks.md), written 2, 31 December. For multiplier 36, a clock-selected sparse run uses fewer inputs at each epoch. The previous displayed label decodes the new count residue. The entire history of peak states is diluted by the end of the run, without losing simultaneous coverage. Thus $\liminf P_n/n=0$ is compatible with the preceding positive limsup. This is not $o(n)$, a change of bit order, or a new fixed-horizon separation. Reopen on wrap, spending or workspace failure. The stronger divergence question is answered negatively above.

Hughes [6], Lemma 4 and Remark 5, already has the spread and Hölder estimate for decision graphs. Credit Wu et al. [5], Appendix A, for the terminal construction. The issue for originality is the passage from simultaneous coverage to integrated live-state counts, not the graph exponent. The fixed-time stationary comparison [7] uses a different risk and clock.

**Original test.** Compare a grid of order $1/w_t$ states with an exact running count. Try a randomized counter that refines its grid in epochs and controls approximation error across all epochs. For the lower bound look for histories that must share a state yet require different future decisions. A proof that only counts how many distinct answers can be printed cannot show an extra cost for updating. A matching grid-size construction would instead rule out that extra cost at this width.

**Closest controls.** Howard et al. require validity over an unbounded horizon.[3] Berg et al. study finite-memory Bernoulli estimation under long-run average quadratic risk.[4] Wu et al. study persistent states and a public clock for a known-horizon Gaussian mean problem.[5] Test whether their methods transfer to simultaneous coverage under one growing state budget; compare the same stream and clock before claiming any separation.

## Sources

[3] https://arxiv.org/pdf/1810.08240v10
[4] https://proceedings.mlr.press/v134/berg21a.html
[5] https://arxiv.org/pdf/2610.39540v1
[6] https://zenodo.org/records/25803644
[7] https://zenodo.org/records/25432659
