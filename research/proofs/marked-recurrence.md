# AS03: conditional recurrence of marked shocks

[Registered decision and independent review](../experiments/colt-transcript-local-replay.md#review-adaptive-sgd) · Written proof, level 2 · 31 December 2026.

**Allocation and statement.** One [venue-free AS03 decision](../unassigned/adaptive-sgd.md). On the unit square start at $(1,0)$, let $f(t,u)=t$, $\Delta_k=f(x_k)-\min f$, $B_k=(\log(e+k)/k)^{1/4}$. Use one response and Euclidean projected update $x_{k+1}=\Pi(x_k-a_kG_k)$. The policy commits to a finite nonnegative step using history and private coins; the oracle sees this step, not future coins. There is a single fixed oracle protocol such that for **each** such policy
$$\left\{\sum_k(a_k/B_k)^2=\infty\right\}\subseteq\{\limsup_k\Delta_k/B_k=\infty\}\quad\text{up to a policy-dependent null set}.$$
No claim that the left event has positive probability.

**Protocol.** Reuse the [deterministic marked construction](attainable-rate-comparison.md), not a new law selected for each policy. At zero step return $(1,0)$. Otherwise draw a fresh $m\ge1$ with probability $2^{-m}$, put $d=1+mB_k/a_k$ and, given the mark, draw $Z=\pm d$ with probability $1/(2d^2)$ each, zero otherwise. Return $(1+Z,0)$. In the pre-response field $\mathcal F_k$ containing the committed step and past, even given the mark the conditional mean is the global gradient and the raw second moment is two (one at zero). No bound on realized amplitude.

For fixed $m$ define $H_{km}=\{-a_kG_{k,1}=mB_k\}\in\mathcal F_{k+1}$. No hidden mark is needed in the next history. For $q=a_k/B_k$ the conditional probability is
$$p_{km}=2^{-m-1}(q/(q+m))^2\ge 2^{-m-1}\min(1,q^2)/(1+m)^2.$$
This includes zero. Truncating a divergent series of finite nonnegative terms at one preserves divergence: either infinitely many exceed one or only a finite prefix changes.

**Check the random divergence event.** For fixed $m,N$ let $R_k$ indicate no hit since $N$ strictly before $k$. This mask is predictable. For every $n\ge N$,
$$ E\sum_{k=N}^n R_k p_{km}=E\sum_{k=N}^nR_k\mathbf1_{H_{km}}=\Pr(\text{at least one hit in }[N,n])\le1.$$
Monotone convergence makes the infinite masked sum finite almost surely. With divergent energy and no further hits it would be infinite. Union over the countable pairs $(m,N)$. Thus almost surely on divergence every level hits infinitely often. The argument never conditions on future steps. A policy stopping after a hit may avoid further hits, but then has only finitely many nonzero steps.

A hit leaves first coordinate at least $\min(1,mB_k)$, even from zero. For each fixed level, eventually this is $mB_k\ge mB_{k+1}$ since $\log(e+x)>x/(e+x)$ and $B_k\to0$. The next query, not the current one, witnesses the excursion. Countable levels give the assertion.

**Independent route and credit.** Ou, Paudice and Wang [v1](https://arxiv.org/abs/2611.24151v1), Lemma B.1, p. 18, applied to the observable hits gives exactly the recurrence above. Their Appendix E (E.3)–(E.11) already uses step-dependent shocks and conditional recurrence. This is a filtration check and rescaling of existing machinery, not a new recurrence theorem, an unconditional policy lower bound or a second ICML result. An invisible current step would invalidate this protocol. No finite-energy decision here.
