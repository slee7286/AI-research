# Two completions suffice for the four quarter-phase endpoints

31 December 2026 · [trial](../experiments/square-fixed-profile-necessity-trace.md#review-uai) · written level 2. This checks the balanced neighborhood of the [lattice calculation](half-share-lattice.md), not the minimax value of an audit.

Use its lines 5–13, 31–33 and 53–69. At even $h$ nearest $4(j+1/4)^2/z^2$ (ties down), $n=h/2$, $R=\sqrt h$, $z=\Phi^{-1}(1-1/80)$, $\rho=zR/2$. Two groups of size $h$ have shared, A-only, B-only and exterior cells each of size $n$. Scores are zero; one uniform labeled $h$-subset of the $2h$ initially missing labels is audited. The least unconditional separate-width maximizer $t$ fixes $\lfloor t/2\rfloor$ shared positives, $x_*=\lceil t/2\rceil$ per exclusive cell and none outside. Keep the generating placement arbitrary and fixed. These margins do **not** constrain alternative completions.

**Scalar inputs.** For group $i$ let $r_i,x_i$ be its own sample size and positives. Every such subset has $\binom h{h-r_i}$ extensions. Use both inclusive tails of $\mathrm{Hyp}(h,T,r_i)$ strictly above $1/80$; equality rejects. [Scholz, 17 November 2019](https://faculty.washington.edu/fscholz/DATAFILES498B2008/ConfidenceBounds.pdf), §6 pp. 51–55, supplies this scalar inversion and the recoloring comparison, not joint feasibility. Retention of both truths is a restriction on records, not an extra condition in a scalar sampling law.

With bounded $|\beta|=|(n-t)/R|\le B_0$, $e\le C_e R$ exclusive misses, and both $|Y_i|=|r_i-n|/R\le\tau=1/[64(B_0+2z+1)]$, take the scalar endpoint input at line 69. Write $J_i=2x_i-(r_i-n)$, $M=1+\lfloor\rho\rfloor$. The endpoints are $T_{i,\sigma}=J_i+\sigma M$ for $\sigma=-1,+1$. To check the rounding in (1), retention gives $|V_i|\le z/2+o(1)$ and $\gamma=o(1)$. The signed boundary distance from $J_i$ is $1+\rho-\gamma+2\sigma Y_i(\beta-V_i-\sigma z/2)$. Its excess over $M$ is $1/4+o(1)$ up to a perturbation of at most $1/32+o(1)$. Neither adjacent integer can meet a vanishing uncertainty strip, even at $|Y_i|=\tau$. The construction below needs only these common integer offsets, not the cut test or any new asymptotic expansion.

**Build the labels.** Let $m_A=a,m_B=d$, $a+d=e$. Write $S,F$ for the audited shared count and its positives; $e-S$ exterior labels were audited. Of group $i$'s missed exclusive labels let $p_i$ be positives and $g_i=m_i-p_i$ negatives under the generating truth. Thus $r_i=n+S-m_i$, $x_i=x_*+F-p_i$. In the paper's orientation $p_A=a-f_A$ and $p_B=f_B$.

Keep every audited value. For either sign, assign ones to the indicated number of missed labels in each cell, in any fixed order, and zeros to the rest:

|Cell|Missed capacity|Ones|
|---|---:|---:|
|Shared|$n-S$|$b_\sigma=x_*+F-S+\sigma M$|
|A only|$a$|$g_A=f_A$|
|B only|$d$|$g_B=d-f_B$|
|Exterior|$n-e+S$|0|

The capacities sum to $h$. Both $b_\sigma$ and $n-S-b_\sigma=n-x_*-F-\sigma M$ equal $h/4+O(R)$ uniformly at fixed bounds, since $0\le F\le S\le e$. They are nonnegative eventually. All exclusive and exterior constraints are inclusive, including zero cells and saturated fills. For **both** groups,
$$
 x_i+b_\sigma+g_i=2x_i-(S-m_i)+\sigma M=T_{i,\sigma}.
$$
Thus minus realizes both lower endpoints and plus both uppers. Swapping the names changes nothing. There is no assertion about an opposite-sign pair. Keeping the old missed positives instead of using the negatives generally fails: the two requested shared counts would differ by $e-2(f_A+f_B)$.

**Independent construction from observations.** For either sign let $y_i=T_{i,\sigma}-x_i$. Hypergeometric support forces $0\le y_i\le n-S+m_i$. Use $b'=\min(n-S,y_A,y_B)$ shared ones, $y_i-b'$ exclusive ones and no new exterior ones. If the shared cell binds, support suffices. If $y_j$ binds, the remaining requirement for $i$ is
$$
 y_i-y_j=(r_j-x_j)-(r_i-x_i)=g_i-g_j\le m_i,
$$
nonnegative by the minimum. The observed shared zeros cancel, and the exclusive cells started with the same number of zeros. This also handles ties, $e=0$ and either extreme color. Only the proof uses the hidden composition; this recipe does not. It verifies the same four endpoints without invoking the cut characterization.

The projected hulls equal the separate intervals here. This does not restore a second asymptotic constant, show a practical width gain, or compare all honest reporting rules. Keep the result as a control for a broader, separately defined risk.
