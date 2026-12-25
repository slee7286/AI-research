# A lower limit for normalized cumulative movement

**Result.** Finite weighted step energy forces the normalized prefix sum to be arbitrarily small at arbitrarily late times. This does not specify the times. The statement is a corollary of a classical discrete Hardy inequality, not a new result to claim in isolation.[3]

## 1. Statement and scope

For any sequence of finite real numbers $a_k\ge 0$ indexed by $k\ge 1$, put

$$
 L_n=\log(e+n),\qquad b_n=(L_n/n)^{1/4},\qquad S_n=\sum_{1\le k<n}a_k,
 \qquad x_k=a_k/b_k,\qquad E=\sum_{k\ge1}x_k^2.
$$

**Lemma.** If $E<\infty$, then $\liminf_{n\to\infty} b_n S_n=0$.

Equivalently, for each $\varepsilon>0$ and each integer $N\ge0$ there exists $n>N$ with $0\le b_nS_n<\varepsilon$. This last form is the [frozen statement](Statement.lean#L12). There is no monotonicity or randomness assumption. In particular, $S_1=0$ does not settle the assertion. Neither convergence along the whole sequence nor a result at preassigned times is asserted.

**Control.** Ou, Paudice and Wang, *Nearly Tight Almost Sure Convergence Rates for the Last iterate of SGD*, arXiv:2611.24151v1 (18 Nov 2026), pp. 3–4, 10 and 35–38, treat the projected last iterate with a pre-sample step, conditional mean subgradient and bounded conditional second moment.[1]
Their Theorem 4.1 rules out almost-sure little-o rates at $k^{-1/4}\log(e+k)^{-p}$ for $p>0$ under their predictable policies; Theorem 4.2 achieves a power $1/2+\eta$ of the logarithm for $\eta>0$ with a deterministic schedule and shifted index.[1]
In Appendix E the lower instance is compact and two-dimensional, the objective is 1-Lipschitz, the oracle can observe the step and (E.6) bounds its conditional second moment by $49/48<2$.[1]

Lemma E.3, p. 37, (E.10), assumes $\sum\sqrt{k}\,a_k^2<\infty$ and concludes $a_k\to0$ and $S_n=o(n^{1/4})$ by splitting off a finite prefix and using Cauchy–Schwarz on the tail.[1]
Here the input weight is smaller by $\sqrt{L_k}$ and the target is a subsequence at the smaller scale $(n/L_n)^{1/4}$. The original estimate alone does not give this: the same tail argument with our weights only bounds the tail by its energy norm times $\sqrt{2}(nL_n)^{1/4}$, since $\sum_{k<n}b_k^2\le2\sqrt{nL_n}$. After normalization this still costs $\sqrt{2L_n}$. Conversely the new lemma does not justify substituting arbitrary low-movement times for the prescribed times in (E.12)–(E.13).[1]

## 2. Finite-cutoff proof

**Step 1: choose a diverging test.** Write $w_n=1/(nL_n)$, $W_N=\sum_{n=1}^N w_n$ and $W_0=0$. The decreasing function $w(t)=1/(t\log(e+t))$ lies between the derivative of $\log\log(e+t)$ and $(1+e)$ times that derivative for $t\ge1$. Thus

$$
 \log L_{N+1}-\log L_1\ \le W_N\le\ w_1+(1+e)(\log L_N-\log L_1).
$$

In particular $W_N\to\infty$ at order $\log\log(e+N)$.

**Step 2: estimate each coefficient uniformly in the cutoff.** Interchanging two finite sums gives

$$
 T_N=\sum_{n=1}^N w_n b_n S_n
 =\sum_{k=1}^{N-1}x_k C_{k,N},\qquad
 C_{k,N}=b_k\sum_{n=k+1}^N n^{-5/4}L_n^{-3/4}.
$$

The lower index is $k+1$, not $k$. Since $L_n$ increases and $t^{-5/4}$ decreases,

$$
 0\le C_{k,N}\le b_k L_k^{-3/4}\int_k^\infty t^{-5/4}\,dt
 =4 k^{-1/2}L_k^{-1/2}=4\sqrt{w_k}.
$$

This also works for $k=1$; for $N=1$ the sum is empty. Consequently $\sum_{k<N}C_{k,N}^2\le16 W_{N-1}$, with positive indices understood.

**Step 3: exclude an eventual floor.** Cauchy–Schwarz yields $T_N\le 4\sqrt{E W_N}$. If $b_n S_n\ge c>0$ for every $n\ge m$, nonnegativity yields $T_N\ge c(W_N-W_{m-1})$ for $N\ge m$. Divide by $W_N$ and let $N\to\infty$: the lower bound tends to $c$ while the upper bound tends to zero. This proves the lemma.

## 3. Independent dyadic check

This argument uses neither the coefficient estimate nor the test sum in §2. For $j\ge0$, define $B_j=\{2^j,\ldots,2^{j+1}-1\}$ and $r_j^2=\sum_{k\in B_j}x_k^2$ with $r_j\ge0$. Then $\sum_j r_j^2=E$. Within a block, $b_k^2\le 2^{-j/2}\sqrt{L_{2^{j+1}}}$. Cauchy–Schwarz over its $2^j$ terms gives

$$
 \sum_{k\in B_j} a_k \le 2^{j/4} L_{2^{j+1}}^{1/4} r_j.
$$

At $n=2^m$ the strict prefix consists of exactly the blocks $j<m$. With $q=2^{-1/4}$ and $Y_m=b_{2^m}S_{2^m}/\sqrt{L_{2^m}}$,

$$
 0\le Y_m\le \sum_{0\le j<m} q^{m-j}
 \left(\frac{L_{2^{j+1}}}{L_{2^m}}\right)^{1/4} r_j
 \le \sum_{0\le j<m} q^{m-j}r_j.
$$

Let $Q=\sum_{d\ge1} q^d=q/(1-q)$. Weighted Cauchy–Schwarz and a finite interchange give, for every $M$,

$$
 \sum_{m=1}^M Y_m^2 \le Q\sum_{j=0}^{M-1}r_j^2\sum_{m=j+1}^M q^{m-j}\le Q^2 E.
$$

But $L_{2^m}\le L_1+m\log 2$ since $e+2^m\le(e+1)2^m$. Even a positive eventual floor only at dyadic indices would force $\sum_m Y_m^2\ge\sum_{m\text{ large}}c^2/(L_1+m\log 2)=\infty$. Thus the lower limit is zero even along dyadic endpoints. Empty movement blocks and individual arbitrarily sparse spikes are covered by the same inequalities: no division by a block norm, density assumption or regularity of the steps occurs. With only finitely many nonzero terms the prefix is eventually constant and $b_n\to0$, in agreement with both proofs.

## 4. Lean certificate and correspondence

[CriticalMovement.result](Proof.lean#L139) proves exactly §1, not the dyadic strengthening. Only the indices must be positive; the step values may vanish. `Summable` ranges over `i + 1`; the prefix uses `Finset.Ico 1 n`. The scale at zero and $a_0$ never enter. The real fourth root is the positive one by `scale_pos` and `scale_four`. The proof uses a discrete potential instead of an integral comparison or an imported Hardy theorem.

1. Put $p_n=b_n/L_n$. Then $(b_n p_n)^2=w_n$ and $n p_n^4=L_n^{-3}$. Hence $(n+1)p_{n+1}^4\le n p_n^4$, so $p_{n+1}\le p_n$. Factoring the difference of fourth powers yields $p_n^4\le4(n+1)p_n^3(p_n-p_{n+1})$. Thus $b_n w_n=p_n/n\le8(p_n-p_{n+1})$ for $n\ge1$ (`dual_drop`). Also $\log L_{n+1}-\log L_n\le w_n$ by applying $\log t\le t-1$ twice (`log_step`).
2. Under an eventual floor $\varepsilon$, $\varepsilon w_n\le 8(p_n-p_{n+1})S_n$. Expanding $(\varepsilon b_n p_n-8x_n)^2\ge0$ gives $16\varepsilon p_n a_n\le\varepsilon^2 w_n+64x_n^2$. With $S_{n+1}=S_n+a_n$ and $p_{n+1}\le p_n$, these estimates imply $P_{n+1}\le P_n+64x_n^2$ for $P_n=\varepsilon^2\log L_n+16\varepsilon p_n S_n$ (`charge`).
3. Induct from the first index past the cutoff. The potential is bounded by its initial value plus $64E$, but dominates $\varepsilon^2\log L_n$, which is unbounded. Lean chooses a natural number above a double exponential to witness the contradiction.

The [audit](audit.json) is tied to the [statement freeze](freeze.json) and dependency pins. For a fresh checkout with Elan, fetch `lake exe cache get Mathlib.Analysis.SpecialFunctions.Pow.Real Mathlib.Topology.Algebra.InfiniteSum.Real Mathlib.Algebra.BigOperators.Intervals Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.Ring` and run `make proofs`. The mathematical checks in §§2–3 are separate derivations by the same integrator, not a human review.

## 5. Attribution and limit of the result

The classical two-weight discrete Hardy criterion, stated by C. A. Okpoti, L.-E. Persson and A. Wedestig in *Scales of Weight Characterizations for Discrete Hardy and Carleman Type Inequalities*, printed pp. 237–238, (1.3), (1.5), (1.9), applies to nonnegative sequences with $p=q=2$ and $p'=2$.[3]
For positive weights $u,v$, if $A^2=\sup_{m\ge1}(\sum_{n\ge m}u_n)(\sum_{k\le m}v_k^{-1})$ is finite, the norm of the inclusive prefix map from $\ell^2(v)$ to $\ell^2(u)$ is at most $2A$.[3]
The paper attributes this form to Bennett; the original Bennett papers were not independently checked.[3]

Take $v_k=b_k^{-2}$ and $u_n=w_n b_n^2=n^{-3/2}L_n^{-1/2}$. Then $\sum_{k\le m}v_k^{-1}\le 2\sqrt{mL_m}$ by integral comparison, while

$$
 \sum_{n\ge m} u_n\le L_m^{-1/2}\left(m^{-3/2}+2m^{-1/2}\right)\le 3/\sqrt{mL_m}.
$$

Thus $A^2\le6$. Our strict prefix is bounded by the inclusive one by nonnegativity, so the cited theorem gives the stronger $\sum_n w_n(b_nS_n)^2\le24E$.[3]
As $\sum_n w_n=\infty$, this also proves §1. **Do not claim this lemma as a standalone novelty.** This comparison is not a dependency of the independent proofs or the Lean certificate.

The application remains open: nothing here builds a fixed hard objective, lower-bounds an objective gap, or checks an oracle at the new scale. Those are separate obligations. A counterexample to such a reduction would leave this deterministic lemma intact.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[3] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
