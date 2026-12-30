# A confidence conversion that fails on the square

[Decision and edition pin](../experiments/square-confidence-transfer-audit.md#review-last-iterate-sgd) · [Manuscript I5, M, T1](../paper/last-iterate-sgd/manuscript.md). Written counterexample, level 2. The question concerns a direct application to prefixes of the same projected run, not whether a different schedule works.

## What the last-point theorem requires

Eldowa and Paudice, [AISTATS 2024, PMLR 238](https://proceedings.mlr.press/v238/eldowa24a/eldowa24a.pdf), §3 pp. 2–3, §5 pp. 6–7, Theorem 2 and Appendix D.5 pp. 23–26 (PDF pages). For each fixed horizon $T$ and $0<\delta<1$, the output is $x_T$, **before** update $T$. Confidence does not enter the update. The general result takes two upper-tail bounds as inputs, one for $T^{-1/2}\sum_{t=1}^T\Delta_t$ and one for the centered, weighted squared noise. It does not assume the stronger tails of Corollary 3 (D.6, pp. 27–28).

1. Take the Euclidean quadratic on the plane. Assumption 1(ii) holds and completing the square in Algorithm 1 gives precisely Euclidean projection. On the compact square a minimum exists. A global supporting slope has norm at most one by testing along its own direction. This is not true of all **relative** supporting slopes at the boundary: for $f(u,v)=u$ at $(1,0)$ they include $(1+r,0)$ for every $r\ge0$. Grant the favorable global reading of Assumption 2.
2. For the pre-response history including the step, put $g_t=\mathbb E_t G_t$ and $\xi_t=g_t-G_t$. The conditional mean of $\xi_t$ is zero and its conditional second moment is at most $2-\|g_t\|^2$ by expansion. Conditioning down preserves those moment bounds, not necessarily the predictability of every query. The paper writes the noise past on p. 2 and indexes $\mathcal F_t$ by that past but conditions on $\mathcal F_{t-1}$ on p. 3. Grant the pre-draw convention for the proof's predictable weights. The example below has deterministic means and independent innovations; the moment checks do not depend on that indexing choice.
3. Although Algorithm 1 allows more steps, Theorem 2 invokes Lemma 1 with $a_t=\eta/\sqrt t$, constant $\eta>0$. D.2, pp. 19–20, after (5), substitutes both this step and $(\sqrt t-\sqrt{t-1})/\eta$ for its inverse increment. D.5 begins with that lemma and uses Lemma 2 in (10). Identical schedule prefixes force $\eta=a_1$ at every horizon, hence the entire sequence. Constant rescaling of the quadratic only changes the constant. Restarting, changing the oracle or retuning by horizon is not this implication.

## Even exact last-gap quantiles cannot suffice

From $(1,0)$ take $f(u,v)=u$ and $G_t=(1-Z_t,0)$ with independent $Z_t$ equal to each of $\pm\sqrt t$ with probability $1/(2t)$ and otherwise zero. This fixes one oracle in advance, ignoring the step. Its conditional mean is $(1,0)$ and its raw second moment is $1+1=2$. The centered $p$th absolute moment is $t^{p/2-1}$; there is no uniform higher-moment or sub-Weibull bound as in the corollary. But the obstruction does not require that corollary.

For every fixed $\eta>0$, when $Z_t=+\sqrt t$ and $t\ge4$ the first coordinate after projection is
$$
 \Delta_{t+1}=\min\{1,u_t+\eta(1-1/\sqrt t)\}\ge c_\eta:=\min\{1,\eta/2\}.
$$
Thus any deterministic $b_T\to0$ forces $\Pr(\Delta_T>b_T)\ge1/[2(T-1)]$ eventually. Even a simultaneous budget for a finite set of late outputs $S$ must cover the union of their positive signs. By independence this costs at least $1-\exp(-s)$, $s=\sum_{T\in S}1/[2(T-1)]$. Summing over any deterministic cover of a tail diverges: $1-e^{-s}\ge(1-e^{-1})\min(1,s)$ and the total untruncated mass diverges. The probability of avoiding the signs forever after any fixed time is zero by the same product bound. They recur almost surely.

This holds for each profile even if $\eta$ depends on it. In particular $o(B_T)$ vanishes for every T1 profile. For $L(x)=\log x(\log\log x)^{1+\epsilon}$ eventually, $\epsilon>0$, pad the head constantly. The log derivative times $x$ is $(1+(1+\epsilon)/\log\log x)/\log x$, eventually in $(0,1)$ and tending to zero. Thus $L/x$ decreases to zero, and $v=\log\log x$ reduces the mass integral to a finite tail of $v^{-1-\epsilon}$. There is no escape near this boundary.

## Check using the printed tail input

Independently of projection, Lemma 1 and (8) give
$$
 \Lambda_2=\sum_{t=\lceil T/2\rceil}^T\rho_t(Z_t^2-1),\qquad
 \rho_t=\sum_{j=\lceil T/2\rceil}^{\min(t,T-1)}\frac1{(T-j)(T-j+1)}.
$$
With $m=\lfloor T/2\rfloor$, telescoping gives $\rho_{T-1}=\rho_T=m/(m+1)$, and counting $T-j+1$ appearances gives $\sum_t\rho_t=H_m=\sum_{j=1}^m1/j$. Use the defining sum, not the $1/2$ equality on p. 27 (already $2/3$ at $T=4$). Either nonzero sign at $T-1$ gives $\Lambda_2\ge(T-1)/2-H_m\ge(T-1)/4$ eventually. Its probability is $1/(T-1)$. Consequently every valid strict-exceedance bound $\Xi_{2,T}(u)$ at $u<1/(T-1)$ is at least $(T-1)/4$. The nonnegative term $35\cdot9\sqrt2\,\eta\,\Xi_{2,T}(\delta/3)\log(3/\delta)/\sqrt T$ in Theorem 2 alone precludes a vanishing right side unless eventually $\delta_T\ge3/(T-1)$. This latter constant applies to the printed certificate, not the true failure probability.

The argument grants the theorem as stated. It neither audits all intermediate constants nor excludes a new derivation before the schedule substitution. In particular T1 uses $a_t=1/(tB_t)$, for which $\sqrt t\,a_t=(tL_t)^{-1/4}\to0$. Nothing here challenges that sufficiency result or establishes its priority.
