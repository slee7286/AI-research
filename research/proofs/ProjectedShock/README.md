# Projected shocks: verification and attribution

The [manuscript proof](../../paper/last-iterate-sgd/lower-bound.md) gives the theorem and its derivation. This record checks the stochastic part a second way, identifies exactly what Lean proves, and separates the change of scale from the inherited argument. The full theorem is at level 2, not level 5 or publication-ready.

## 1. Independent checks

**Derive the admissible probability backwards.** Fix a positive step $a$, target $b>0$ and designated response $-b/a$. Write $d=1+b/a$. The centered adverse value is $-d$. At probability $q\in[0,1)$, zero conditional mean of the centered law forces its other value to be $qd/(1-q)$. Its conditional variance is therefore

$$q d^2+(1-q)\left(\frac{q d}{1-q}\right)^2=\frac{q d^2}{1-q}.$$

The raw second-moment cap of two, with mean one, means variance at most one. Hence $q\le1/(1+d^2)$. Equality recovers the registered law and ordinary response $1+1/d=1+a/(a+b)$. This checks the direct moment computation without assuming the proposed probability. It is not a claim that this oracle is optimal among lower-bound constructions.

**Recurrence without invoking Borel–Cantelli.** Fix a deterministic cutoff $m$. On the product uniform space, for every $M\ge m$,

$$
\mathbb P\left(\bigcap_{k=m}^M A_k^c\right)
=\prod_{k=m}^M(1-p_k)\le\exp\left(-\sum_{k=m}^M p_k\right).
$$

The right side tends to zero because removing a finite prefix preserves divergence. By continuity from above the entire tail is missed with probability zero. The countable union over $m$ still has probability zero. The factorization is for the designated events, **not** for the dependent iterates or their gap events.

**Clock.** An update at $k$ produces the gap at $k+1$, not $k$. Independently of monotonicity,

$$
(b_k/b_{k+1})^4=(1+1/k)L_k/L_{k+1}\longrightarrow1.
$$

Thus even the ratio argument gives limsup at least one. The written and formal proofs use the stronger pointwise comparison at late times. A sparse subsequence suffices; no assertion about its density or the expected last gap follows.

**Boundary audit.** At a zero step the strict event $U_k<0$ is empty. At a tiny positive step the magnitude $b_k/a_k$ can be arbitrarily large, but its probability is asymptotic to $(a_k/b_k)^2$ as $a_k/b_k\to0$. At $a_k=b_k$ the factor $1/5$ is attained. At arbitrarily large finite steps the probability tends to $1/2$ as the step-to-scale ratio diverges. Infinitely many such spikes suffice even if all other steps vanish. At $t=0$, the right supporting slope of $|t|$ is valid; at $t=1$, clipping a shock leaves one. Finitely many $b_k>1$ are discarded, not counted as successes.

## 2. Comparison with the primary proof

The [source log](../../experiments/recurrent-projected-shock-certificate-sources.json) identifies the pinned PDF. The arXiv record listed v1 dated 18 November 2026 on the audit date.[2]
Ou, Paudice and Wang use the same pre-sample filtration convention and update clock (pp. 3–4, (2.1), Definitions 2.1–2.2); Assumption 6 on p. 10 is a conditional second-moment bound, not a uniform bound on responses.[1]
Their Theorem 4.1 covers all finite predictable policies with one instance and excludes $o_{a.s.}(k^{-1/4}L_k^{-p})$ for every $p>0$. Their Theorem 4.2 attains a shifted power $1/2+\eta$ for every $\eta>0$.[1]
Neither displayed rate implies or contradicts our deterministic conclusion at power $+1/4$.

**What is already in the argument.** In Appendix E, pp. 35–37, (E.3)–(E.6) use $|u|/2$ plus a flat coordinate and symmetric noise about the drift. Equations (E.8)–(E.11) preserve divergent shock mass, select a projected sign and force recurrence.[1]
Here is an explicit reduction using that method, **not** a transcription of their stated theorem:

1. Put $\Gamma_k=a_k$, $z_k=(a_k/b_k)^2=\sqrt{k}\,a_k^2/\sqrt{L_k}$. In (E.4) replace the running-divisor height by $h_k=\min(1/2,2b_k)$ and keep $\pi_k=\min(1/4,a_k^2/(2h_k^2))$. The factor two offsets the coefficient $1/2$ in (E.3). Their notation for the truncated energy is not our $b_k$.
2. Keep (E.5) and its zero convention. The variance contribution $\pi_k h_k^2/a_k^2\le1/2$ for a positive step, so the (E.6) moment computation is unchanged. The no-hit property (E.7) for the flat coordinate is unnecessary here. Neither the online divisor in (E.8) nor the finite-energy implication (E.10) is needed.
3. Replace (E.11) by $\pi_k\ge\min(1,z_k)/8$. Equation (E.9) supplies at least one favorable sign about the pre-noise center, with conditional probability at least $\pi_k/2$. The sign can depend on the past, so use their conditional recurrence argument (or select that sign by a predictable tie-break). Eventually $h_k/2=b_k$. This gives recurrent gaps at our scale **on their domain**. The one-sided two-point construction in the manuscript instead works on the specified unit box with independent designated events.

**Why changing the height matters.** Their (E.4) uses $c_k=(1+\sum_{i\le k}\min(1/2,\sqrt i\,a_i^2))^{1/4}$ and $h_k=\min(1/2,c_k k^{-1/4})$.[1]
For $a_k=k^{-3/4}L_k^{-1/4}$, our energy is $\sum 1/(kL_k)=\infty$ but the old cumulative weight grows only as $O(\sqrt{L_k})$ by the integral test applied to $1/(k\sqrt{L_k})$. Hence the old certified height divided by $b_k$ is $O(L_k^{-1/8})$, tending to zero. This is a limit of that guarantee, not an upper bound on the actual error.

For finite energy the prescribed times in (E.1), (E.12)–(E.13), pp. 35 and 38, give a normalized certificate $\varrho_j^2/(4 L_{T_j}^{1/4})$ tending to zero.[1]
Our [finite argument](../StaircaseBarrier/README.md#7-what-the-closest-proof-does-and-does-not-supply) chooses times and slopes **after** fixing the deterministic schedule. This trades policy scope for a larger certified scale. Treat the shock mechanism as inherited, not as the novelty of a paper. Priority and significance of the combination remain open.

## 3. Correspondence and replay

[ProjectedShock.result](Proof.lean#L74) proves the [frozen type](Statement.lean#L26). The functions `chance`, `shock` and `ordinary` encode the equivalent rational law from §1. Lean totalizes division at zero; its unused zero-step shock value has mass zero and the hypothesis requires an empty event there. `position` starts at one and applies both branches of the clipped update. At index $i$ it is the first coordinate of $x_{i+1}$; an event at $i$ uses step $i+1$ and gives a bound at $i+2$.

- `mass_bound`, `moments`, `lands`: local bounds for all real nonnegative steps and positive scales, including exact second moments. The landing estimate needs a positive step and scale at most one.
- `divergent`: if the probabilities were summable then so would the truncated energy be. Its terms would eventually be below one, so the tail would equal the original energy.
- `recurrent`: nonsummability of the real probabilities forces infinite extended sum. Mathlib's `ProbabilityTheory.measure_limsup_eq_one` applies to the supplied independent measurable sets. A measurable countable intersection of tail unions converts this to the almost-everywhere statement. `result` then selects events beyond both cutoffs and excludes zero steps.

The proof is conditional on the event model and scale hypotheses, not on recurrence. The manuscript supplies the product uniforms, pre-response conditioning, monotonicity and limit, the convex subgradient and two-dimensional interpretation. The existing [movement](../CriticalMovement/Statement.lean) and [staircase](../StaircaseBarrier/Statement.lean) formalizations are separate. Their common positive-index scale, strict prefix and simultaneous cutoff witnesses are matched in the written finite case. The deterministic energy split is made once, not from a random future path.

For a fresh checkout use the [earlier cache instructions](../StaircaseBarrier/README.md#6-formal-correspondence) and `lake exe cache get Mathlib.Probability.BorelCantelli`, then `make proofs`. See the [freeze](freeze.json) and [axiom audit](audit.json). No external PDF or model call is needed to replay the formal certificates.

## Sources
[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
