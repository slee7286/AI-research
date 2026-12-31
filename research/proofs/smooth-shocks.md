# Smooth sample gradients with a recurrent boundary shock

31 December 2026 · [Decision, checks and sources](../experiments/square-oracle-multiplier-audit.md#review-last-iterate-sgd) · Written level 2 for the scoped result only. Based on the last-iterate-sgd researcher's derivation at [registration](https://github.com/slee7286/AI-research/blob/994e5daba79a94c6ecb91d6763917f24b8f3b5fc/research/experiments/square-oracle-multiplier-audit.md). Hermes gpt-6.3-astra constructed the smooth gates and inactive return argument, checked joins and drafted the proof. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending. No priority claim.

Fix exactly the deterministic A.4 pair below and the start (1,0). There exists one countable law of globally convex C∞ losses on the plane, fixed before any draws, such that for fresh IID samples and their actual gradients,
$$
 x_{n+1}=\Pi_D(x_n-a_n\nabla\ell_{J_n}(x_n)),\qquad
 \Pr\left(\limsup_{n\to\infty}\frac{f(x_n)-\min_D f}{B_n}=+\infty\right)=1,
 \qquad D=[0,1]^2.
$$
Norms and projection are Euclidean. Each loss is integrable at each fixed input, the mean $f=\mathbb E\ell_J$ is globally convex and 1-Lipschitz, and the expected gradient supports it globally. On **all** of D the raw second moment is at most 3/4 and the squared norms are uniformly integrable. There is no simultaneous square-integrable gradient envelope and no uniform sample smoothness constant. No choice at a kink, extra reply randomness, step or time input is used. This is a one-pair existence result, not a lower bound for all schedules, pre-play laws or feedback policies.

The key is to put every horizontal transition strictly between successive deterministic queries. Its height can be arbitrarily small without reducing the normal derivative at the face. Reserve an inactive part of each block to return to the face; smoothing otherwise invalidates the old return argument.

1. **Freeze the clock.** Start with $p=c=1$; set $q=p4^c,\ p'=q4^q$, use $L_n=c$ on $[p,q)$ and $L_n=cn/q$ on $[q,p')$, then restart at $(p',c4^q)$. Set $B_n=(L_n/n)^{1/4}$ and $a_n=B_n/\sqrt n$ (`research/proofs/iid-selection.md:21`, `enveloped-accumulation.md:18–29`). The ratio $L_n/n$ decreases from $c/p$ to $c/q$, stays there through the join since $c4^q/p'=c/q$, and falls by a factor $4^c$ per cycle. Hence $1\ge B_n\downarrow0$; $L_n\ge1$ gives $1\ge a_n\ge n^{-3/4}>0$. Before play form
   $$
   s_1=1,\qquad s_{n+1}=(1-a_n/2)s_n.
   $$
   These numbers strictly decrease, remain positive, and tend to zero since $\sum a_n=\infty$. They are parameters of fixed functions, not additional observations.

2. **Freeze the law.** For integers $j\ge2$ write $N=N_j=4^{j-1}$, $w_j=2^j j^{1/4}$, $p_j=\Pr(J=j)=1/(4j4^j)$. Put all remaining mass at 0, with $w_0=0$. The positive mass is at most $\frac14\sum_{j\ge1}4^{-j}=1/12$, and $\mu=\mathbb E w_J=\frac14\sum_{j\ge2}2^{-j}j^{-3/4}\le1/4$. Two different charges matter:
   $$
      p_j w_j^2=\frac1{4\sqrt j},\qquad N_jp_j=\frac1{16j}.
   $$
   The thinning and contraction come from `research/proofs/uniform-shocks.md:19–25,34–54`. Only the middle $N$ calls of $[N,4N)$ will be active, not the entire block. These blocks do not change the steps or targets.

3. **Smooth gates without tangential error.** Let $\theta$ be the cumulative integral, normalized to total mass one, of $\exp[-1/(v(1-v))]$ on $0<v<1$, extended by zero as a density elsewhere. Thus $\theta$ is smooth nondecreasing, zero on $( -\infty,0]$, one on $[1,\infty)$, with all positive-order derivatives zero at both endpoints (the exponential dominates every inverse power). Put $R(z)=\int_0^z\theta(v)\,dv$; it is convex and $0\le R(z)\le z_+$. Define H by
   $$
   H(0)=H'(0)=0,\qquad H''(t)=\tfrac12\theta(4t+1)\theta(5-4t).
   $$
   On $[0,1]$, $H(t)=t^2/4$; globally $0\le H''\le1/2$ with support in $[-1/4,5/4]$, so $|H'|\le5/8$.

   With N as in step 2 set
   $$
   u_j(t)=\theta\!\left(\frac{t-s_{3N}}{s_{3N-1}-s_{3N}}\right)
           \theta\!\left(\frac{s_{2N-1}-t}{s_{2N-1}-s_{2N}}\right),\qquad
   \delta_j=\frac{1}{16(1+\|u'_j\|_\infty+\|u''_j\|_\infty)}.
   $$
   Both denominators in the gate are positive. Its support is contained in $[s_{3N},s_{2N-1}]\subset(0,1)$; the next support ends at $s_{8N-1}<s_{3N}$. Thus even the closed supports are pairwise disjoint. The plateau is $[s_{3N-1},s_{2N}]$; the two open transitions occupy individual clock gaps. Consequently **for every n and j**,
   $$
   u_j(s_n)=\mathbf1_{\{2N_j\le n<3N_j\}},\qquad u'_j(s_n)=0.
   $$
   This includes transition endpoints. Each gate is smooth with compact support, so $0<\delta_j\le1/16$ and both $\delta_j|u'_j|$ and $\delta_j|u''_j|$ are at most $1/16$. No lower bound on the clock gaps is required.

4. **One loss per mark, on the whole plane.** Put $\ell_0(t,y)=H(t)+y/2$, and for $j\ge2$ set
   $$
     z_j=u_j(t)-w_j y/\delta_j,\qquad
     \ell_j(t,y)=H(t)+y/2+\delta_j R(z_j).
   $$
   These C∞ functions and their gradients are jointly Borel in the query and discrete mark. Writing $r=\theta(z_j)$, $d=(u'_j(t),-w_j/\delta_j)^\top$, their actual derivatives are
   $$
   G_j=\big(H'(t)+\delta_j r u'_j(t),\ 1/2-w_j r\big),\qquad
   \nabla^2\ell_j=\operatorname{diag}(H''+\delta_j r u''_j,0)+\delta_j\theta'(z_j)dd^\top.
   $$
   The first diagonal entry is at least $7/16$ on the gate support, and elsewhere equals $H''\ge0$. The second matrix is positive semidefinite, even for $y<0$. This pays for the negative curvature of a localized bump, including the mixed derivative. Each Hessian is bounded for its own mark. At $t=s_{2N}$, changing y from 0 to $\delta_j/w_j$ changes the vertical derivative by $w_j$, so a common gradient Lipschitz constant would be at least $w_j^2/\delta_j$ for every j, impossible.

5. **Population and support.** The extra term lies between 0 and $\delta_j+w_j|y|$, proving absolute integrability at every fixed point. Globally $\|G_J\|\le 2+w_J$, an integrable first-power bound. Dominated differentiation (or integration of the sample supporting inequality for support) gives $\nabla f=\mathbb E G_J$ everywhere, continuously, including at the accumulation point. Its horizontal magnitude is at most $5/8+1/16=11/16$; its vertical component belongs to $[1/2-\mu,1/2]$. Thus $\|\nabla f\|^2\le185/256<1$. Convexity holds by expectation. On D, $f(t,y)\ge H(t)+y/2\ge y/2$, with $f(0,0)=0$ since all gates vanish there. In particular a height gives an objective gap, not just a displacement.

6. **Neighbors, tails and the envelope.** On D, if $u_j(t)=0$ then $z_j\le0$, so $G_j=G_0$. Even within a gate the extra derivative vanishes for $y\ge\delta_j u_j(t)/w_j$. Thus at each feasible query, including arbitrary transition points, at most one positive mark can change the base gradient, whose squared norm is at most $1/2$. For that mark, since $0\le r\le1$ and $w_j\ge2$,
   $$
    \|G_j\|^2\le(9/16)^2+(w_j-1/2)^2\le w_j^2.
   $$
   Hence $\sup_D\mathbb E\|G_J\|^2\le1/2+1/4=3/4$ and, for $T>1$,
   $$
   \sup_{x\in D}\mathbb E[\|G_J(x)\|^2\mathbf1_{\{\|G_J(x)\|>T\}}]
   \le \sup_{j:w_j>T}\frac1{4\sqrt j}\longrightarrow0.
   $$
   Conversely, test $(s_{2N_j},0)$ for every j. On mark j the vertical magnitude there is $w_j-1/2\ge w_j/2$, so any simultaneous envelope Z has $\mathbb E Z^2\ge\sum_{j\ge2}1/(16\sqrt j)=\infty$. A countable set of tests suffices. The UI estimate is a supremum over locations, not this sum. We impose no second moment off D. With $\mathcal F_n=\sigma(J_1,\ldots,J_{n-1})$, the iterate is measurable and the fresh independent draw gives the asserted conditional mean, moment and tail bounds.

7. **Exact trajectory and a forced return.** Write $x_n=(t_n,y_n)$. If $t_n=s_n$, step 3 makes the horizontal derivative exactly $s_n/2$ for every mark and every y. The tentative next coordinate is $s_{n+1}\in(0,1]$, unchanged by coordinatewise projection. Induct from $t_1=1$. On $[N,2N)$ no gate is active at a clock point, for any mark. Thus for all paths
   $$
   y_{2N}=\left(y_N-\tfrac12\sum_{n=N}^{2N-1}a_n\right)_+,
   \qquad \tfrac12\sum_{n=N}^{2N-1}a_n\ge\tfrac N2(2N)^{-3/4}=(N/128)^{1/4}.
   $$
   Since $y_N\le1$, every sufficiently late block starts its active window at zero. On $[2N,3N)$ it stays zero until the first draw of j. This avoids any assumption on repeated draws inside the thin positive-height transition layer.

8. **Recurrence and actual destination.** For each $n\in[2N_j,3N_j)$ the event $J_n=j$ only uses the fresh mark. All these events are independent and their probability sum is $\sum_{j\ge2}N_jp_j=\sum_{j\ge2}1/(16j)=\infty$. Independent Borel–Cantelli yields infinitely many successful windows almost surely, since each window is finite. At the first such n in each sufficiently late successful window, $y_n=0$, $z_j=1$, $r=1$, and
   $$
   y_{n+1}=\min\{1,a_n(w_j-1/2)\},\qquad
   \frac{f(x_{n+1})-\min_D f}{B_{n+1}}
   \ge\tfrac12\min\left\{\frac1{B_n},\frac{w_j-1/2}{\sqrt n}\right\}
   \ge\tfrac12\min\left\{\frac1{B_n},\frac{j^{1/4}}2\right\}.
   $$
   Here $B_{n+1}\le B_n$ across all joins and $n<4N_j=4^j$. Both terms diverge along these windows. Neither non-clipping nor independence of actual hits is needed.

## Independent check and scope

I tested the full Hessian in any direction: the extra square is nonnegative and the only possible negative diagonal cost is at most one sixteenth where base curvature is one half. At clock endpoints all gate derivatives in the horizontal direction vanish. A global first-moment majorant justifies differentiating the expectation even at zero. On the square at most one exceptional mark contributes, whereas the sum of the individual squared suprema diverges in expectation. The inactive drift is at least the fourth root of the ratio N to 128, eventually clearing the unit height. The product of no-hit probabilities over late windows is bounded by exp of minus the divergent sum of one over 16j. Only the first mark is needed. Clipping gives the alternative inverse B term and the target never increases at a join.

Only this deterministic pair. No uniform mean-gradient Lipschitz estimate, common sample smoothness, square envelope, all-schedule impossibility or step-visible oracle.

## Attribution and controls

Ou, Paudice and Wang 2611.24151v1 §3.1 pp.7–10 have a dominated boundary shock at smaller targets; Appendix E uses committed steps. Internal uniform-shocks used kink selection. Here thin smooth gates retain the normal derivative and force return between windows. No adaptive-SGD contribution counted.

[Ou–Paudice–Wang v1](https://arxiv.org/abs/2611.24151v1), Theorem 3.1(i) and §3.1 pp.5,7–10: the linear boundary gap and inward shocks already appear, with feasible bound by a constant plus an integrable-in-square innovation. Divergence at an inverse-log improvement is insufficient at the larger A.4 denominator. Theorem 4.1, Lemma E.1 and (E.11)–(E.13), pp.10,35–38 allow a conditional step-visible law. Here the marks are IID, but the step sequence is fixed; no converse implication to their policy class.
