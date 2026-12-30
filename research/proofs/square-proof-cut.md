# A square proof without smoothing or enlargement

## Backward ledger · 30 December 2026

At [the pinned revision](https://github.com/slee7286/AI-research/tree/a4e9d481e563ff74a88d39782f87b11faa7e48c9/research/paper/last-iterate-sgd), fix the working abstract and the complete [control](../paper/last-iterate-sgd/main-proof.md), including the corollary. [Hashes and primary readings](../experiments/square-proof-dependency-cut-sources.json). The two promises are about the actual gap at $x_n$, starting at 1. Quantify over deterministic infinite nonnegative finite steps. On the upper side choose them after the profile, before the instance. On the lower side choose the instance after the steps and profile but before the draws; only for the corollary can the profile itself depend on the steps. Never intersect across instances.

| Required conclusion | Previous chain, read backwards | What the cut must supply |
|---|---|---|
| Little-o (hence big-O) for each instance at finite mass | Crossings ← moving envelope ← minimizer square | All late indices from countably many tolerances; block exit including overshoot after entry; pathwise entry from the weighted gap. No bounded-sample assumption. |
| Infinite limsup for each schedule at divergent mass | Conclusion ← shocks or staircase at an enlarged target ← Dini comparison | Infinitely many multipliers in one oracle law at the original scale, or one objective with infinitely many large terminal values. Need bounded steps and arbitrarily small normalized strict prefixes in the latter case. |
| No common schedule even for finite mass | Diagonal ← prefix convolution or pilot shocks | Prove those same witness hypotheses anew, allowing sparse steps. A lower bound for one pilot only in its infinite-energy case cannot close the other case. |

**What the sources supply.** The lead is Ou, Paudice and Wang v1, not the paper with the restart display. Use (2.1) and Assumption 6 with moment bound two; retain (4.1)–(4.3) for a minimizer. Theorem 4.2 gives a logarithmic family, not this characterization; Appendix E supplies shock and projection ideas.[1]

Zhou et al. give a pointwise coupling inequality and separate maxima (Lemma 3.2, (5.5), (5.8)).[91] Their other copy's (5.15) allows all sufficiently late restarts but still controls a minimizer; eager (6.13) is a contrast, not their lazy iteration.[94] Changing to the measurable nearest sublevel point needs a proof. Do not transfer their convergence assumptions.

The discrete Hardy criterion, Theorem 1(i) at $p=q=s=2$, uses inclusive prefixes.[20] Prove the needed strict version directly. The Huber coordinate after (45), with (34), fixes a threshold for one list.[44] Neither keeping one threshold nor changing the problem at each selected horizon proves recurrence. All nonstandard inferences must be in the candidate; the longer notes are checks, not premises.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[44] https://arxiv.org/pdf/2611.32428v1
[91] https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf
[94] https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf
