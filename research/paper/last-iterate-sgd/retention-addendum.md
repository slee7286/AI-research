Retention for the actual iterate

In M take positive finite nondecreasing L with L_n/n eventually nonincreasing to zero and finite sum of 1/(n L_n). Set B_n=(L_n/n)^(1/4), a_n=1/(n B_n) before fixing the instance and drawing responses. Retain OPW's projection estimate and Zhou et al.'s path-control precedent. Here is another deduction, not a printed rate. Asi and Duchi (arXiv:1810.05633v2, (6), Lemmas 3.1 and 3.3, Proposition 1) use distance comparison and almost-supermartingale convergence; Corollary 3.3 concerns averages.

Use the all-point inequality before sample-loss relaxation: for the affine update absorb −2a_n⟨G_n,d⟩−‖d‖² into a_n²‖G_n‖² (d=x_{n+1}−x_n), then condition on M's pre-response F_n. This gives U1 by conditional support and raw moment, without independence.

Fix rational q>0. Separately for each parity of j, tile a late tail by [m,4m), m=2^j. Set b=B_{4m}, S={x in D: Δ(x)≤qb}. Throughout, 1≤B_n/b≤(4m/n)^(1/4)≤√2 by monotonicities. Missing S on [m,2m) costs at least q/(2√2) in U1's finite weighted sum, so eventually every window has first-half entry almost surely.

Reset X to zero at m. Through this window X_n is zero until observed entry into S, thereafter dist(x_n,S)²/b². At entry it is zero. For active steps U3 tests at the continuous projection of x_n onto S, so
E[X_{n+1}|F_n] ≤ X_n + 2a_n²/b² ≤ X_n + 4/(n L_n).
This also holds before entry (even next entry gives zero) and into resets. Activation is F_n-measurable; squares are bounded at each fixed index. Lemma 3.1 gives almost-sure convergence separately, hence zero limits by resets.

Even entry at 2m−1 charges that update. Each [2m,4m) is eventually active; together these halves cover every late index. Lipschitz continuity gives Δ_n/B_n≤q+√X_n there. Intersect over both parities and all such q for this instance: Δ_n=o(B_n) almost surely.
