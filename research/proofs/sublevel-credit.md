# Credit for controlling the path after entry

## The comparison that matters

Zhou, Mertikopoulos, Bambos, Boyd and Glynn, *On the Convergence of Mirror Descent Beyond Stochastic Convex Programming*, already control **maxima**, not just endpoints. Their later text even allows a choice of late starting index in a displayed bound. The question is which energy, comparator and error budget this controls.

Use PDF pages. **M** is the Mertikopoulos copy [91]; **B** is the Boyd copy [94], DOI 10.1137/17M1134925 on p. 1, with placeholder volume and pagination. Their files have July 2018 and February 2020 build dates respectively, not assumed publication dates. One work, two readings; [receipts](../experiments/d1-sublevel-credit-boundary-sources.json). In particular **(5.15) is not interchangeable between copies**.

| Dependency | Primary text | What can be taken from it |
|---|---|---|
| Model and information | M pp. 3–4, 6–8, 10, 26; B pp. 3–4, 7–8, 10, 26. Assumptions 1–2, Algorithm 1, footnote 3, (2.12), (3.6)–(3.8), (B.8)–(B.9).[91][94] | Compact convex domain, a.s. continuously differentiable samples (p. 4 mentions nonsmooth extensions), uniform second moment, **not** an a.s. gradient cap. An initial dual score is chosen before sampling, with trivial initial history. IID draws imply centering and a second moment bound given history through draw $i-1$. This is the local pre-response $\mathcal F_i$, not the history after draw $i$. |
| Update | (SMD), Example 2.7 and (6.13): M pp. 6–8, 20; B pp. 7–8, 21.[91][94] | With Euclidean regularization $X_i=\Pi_D Y_i$, the next **score** subtracts the sample step from $Y_i$. The eager step from $X_i$ in (6.13) is a contrast in the discussion of sharp minima, not the recursion of the convergence theorems. |
| Point versus set | Both p. 9, Definition 3.1, Lemma 3.2 (3.2a,b), Assumption 3, Definition 3.3 (3.3b); (B.1)–(B.7) M p. 25, B pp. 25–26.[91][94] | The coupling bounds hold at **every** base point. They also define the infimum over a set and a zone via existence of a dual representative. This is not yet a recursion for distance to an objective sublevel. Reciprocity is an extra convergence assumption, not needed for the one-step bounds. |
| Entry and global convergence | Proposition 3.4 pp. 9–10, (B.10)–(B.12) pp. 26–27; Theorem 4.1, Lemma 4.3 and (4.4)–(4.5) pp. 10–12 in both copies.[91][94] | Under variational coherence and Assumptions 1–3, recurrence uses strict drift off fixed neighborhoods of the minimizer set and compactness. The quasi-Fejér estimate for a fixed minimizer with square-summable errors yields convergence. Infinitely many visits at each fixed radius would not give a visit in each prescribed late window at a shrinking radius. |
| Local containment | Both pp. 12–15, Definition 5.1, Theorem 5.2 (5.2), (5.5), (5.8), (5.10)–(5.12), Appendix A pp. 24–25.[91][94] | A locally coherent set consists of local minimizers; a positive objective sublevel generally does not. Start near the set, tune the step budget to confidence. The proof treats a point and controls the signed noise and nonnegative quadratic error separately by Doob's inequalities. |
| Strongest restart comparison | Theorem 5.3, pp. 15–16: M after (5.15) [91] versus B (5.15)–(5.16) [94]. | Under weak coherence, M argues from recurrence and small late tails. B explicitly displays a bound for **all** $n\ge n_1\ge n_0$ with high probability, then selects $n_1$ near a limit minimizer. Its target remains a minimizer coupling. Allowing even that simultaneous bound does not make a sublevel projection a fixed minimizer. |

## Sources

[91] https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf
[94] https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf
