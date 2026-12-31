# Memory for anytime inference

**Statistical learning theory.** A sensor discards every observation after updating its state. Can it report an interval that stays valid however long a user watches, with barely enough memory to store the latest answer?

Start with independent Bernoulli observations of unknown mean $p$. At time $t$ a one-pass algorithm has a public clock, fresh randomness and at most $S_t$ persistent states. It reports an interval determined by the clock and state; old outputs and discarded random bits cannot be read back. There is no terminal horizon. For each $p$ require a single event of probability at least $1-\delta$ on which **every** interval contains $p$. Impose a deterministic width cap at each time.

**Theorem target.** Determine the smallest growth of $S_t$ permitting widths within a universal factor of

$$
 w_t=\min\left\{1,\sqrt{\frac{\log\log(e^e t)+\log(1/\delta)}{t}}\right\}.
$$

Measure states, not just bits: different powers of $t$ can both look logarithmic in bits. Is the space needed to update the answer larger than the space needed to display it? Does continuous validity increase that cost beyond accuracy at one known time?

**First test.** Compare a grid of order $1/w_t$ states with an exact running count. Try a randomized counter that refines its grid in epochs and controls approximation error across all epochs. For the lower bound look for histories that must share a state yet require different future decisions. A proof that only counts how many distinct answers can be printed cannot show an extra cost for updating. A matching grid-size construction would instead rule out that extra cost at this width.

**Closest controls.** Howard et al. require validity over an unbounded horizon.[3] Berg et al. study finite-memory Bernoulli estimation under long-run average quadratic risk.[4] Wu et al. study persistent states and a public clock for a known-horizon Gaussian mean problem.[5] Test whether their methods transfer to simultaneous coverage under one growing state budget; compare the same stream and clock before claiming any separation.

## Sources

[3] https://arxiv.org/pdf/1810.08240v10
[4] https://proceedings.mlr.press/v134/berg21a.html
[5] https://arxiv.org/pdf/2610.39540v1
