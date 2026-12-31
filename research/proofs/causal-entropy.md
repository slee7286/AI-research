# Many experts without advance knowledge of feedback times · 31 December 2026

[Decision](../experiments/square-proof-preserving-placement-certificate.md#review-colt) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

Yes. For each integer $T\ge256$, integer $d\ge2$, real $2\sqrt T\le C\le T$ and $B=T$ (the full endpoint of the integer budget range $0\le B\le T$), there exists **one deterministic public-record mixture policy** such that for every fixed joint table of binary $d$-vectors and integer dates $s\le b_s\le T$ with physical $UB(S)\le C$,
\[
 R_T=\sum_{s=1}^T\langle x_s,\ell_s\rangle-\min_{i\in[d]}\sum_{s=1}^T\ell_{si}\le \min\{T,C\sqrt{\ln d}\}=:D_*.
\]
Pure actions can attain the same bound in expectation over the learner's tape. The learner knows the parameters, not the table, its law, future batches or a chain allocation. The delay law of research/proofs/many-experts.md:18–28 therefore gives $D_*/12\le V_d(T,C,T)\le D_*$. This is a cap-class result, not a comparison to the optimum on each graph. The proof is existential, not a polynomial-time guarantee.

The key step is to charge **predictable conditional information about the winning expert** to each physical batch, including silence. For a fixed label the expected posterior displacement in total variation is bounded by the expectation of the square root of the accumulated charges while that label is outstanding. The square root must stay inside this expectation until the chain calculation.

Source locators refer to registration `deccbaa594ed0168396bf92b1030668f53de011b`. M denotes research/paper/colt/manuscript.md. The lower bound is inherited. The upper bound is a new step in this dossier.

## Argument

1. **Try to force incompatible actions.** Extend the small fork of research/proofs/arrival-only.md:25–34. Put $w=\lfloor\sqrt T\rfloor$, $n=T-w$. Compare all-immediate returns with an immediate prefix of length $n$ followed by $w$ reports all returned at $T$. Set $\ell_1=(1,0,\ldots,0)$ and all other vectors zero. At $n+1$ the time-stamped public observations are identical; under a common tape the earlier assignments, private observations and publications can also be coupled identically. In the first graph the sole maximal chain has all unit weights. In the second the maximal chains consist of the prefix plus one tail label each. For prefix rows $z_j$ the objective is $\sum_{j=1}^w\sqrt{1+\|z_j\|_2^2}$ with $\sum_j z_j=\mathbf1_n$; strict convexity forces all $z_j=\mathbf1_n/w$. Thus the costs are $\sqrt T$ and $\sqrt{n+w^2}\le\sqrt{2T}\le C$.

   With row Hedge rate $\sqrt{\ln d/Q}$ for row squared mass $Q$, the first expert's probability at $n+1$ is $1/(1+(d-1)e^c)$ with $c=\sqrt{\ln d/T}$ versus $\sqrt{\ln d/(n+w^2)}$. These differ. Even the literal multiplicative-in-$Q$ rate printed in Algorithm 1 line 2 gives unequal exponents: the ratio of their squares (fork to chain) is $(1+n/w^2)/(Tw^2)$. The transfer fails on a legal shared history, not just in running time. It does **not** follow that the regret guarantee forces either prediction. The policy below uses neither prescription.

2. **A fixed disclosure rule and a response to an arbitrary prior.** Open a fresh copy irrevocably before each prediction and print every full returned labeled vector at the end of its delivery round, in increasing label order. Exactly $T$ distinct labels are printed on every tape. No assignment, publication, repetition, order, timing or silence depends on losses or actions. Let $\mathcal F_t$ be the public history before decision $t$: all end batches $J_k=\{s:b_s=k\}$, including empties, and their full labeled values for $k<t$, with the deterministic assignments. Include $\mathcal F_{T+1}$ for analysis. The history is unaffected by play. This uses no private relay, history of actions, mutable shared state or tape cursor.

   For now take any prior on the finite set of admissible joint tables, without independence assumptions. Let $I$ be the least index minimizing total loss on the table and $p_t=\mathbb E[e_I\mid\mathcal F_t]$ (arbitrary simplex choices at null records). Respond by playing the mixture $p_t$. Write $\tau_s=b_s+1$. For fixed $s,k$, $1_{\{b_s=k\}}\ell_s$ is $\mathcal F_{k+1}$-measurable, interpreted as zero if absent. Hence its inner product with $p_{k+1}-e_I$ has mean zero. Summing over delivery times, with $\operatorname{tv}(q,p)=\|q-p\|_1/2$,
\[
 \mathbb E R_T=\sum_s\mathbb E\langle p_s-p_{\tau_s},\ell_s\rangle
 \le\sum_s\mathbb E\operatorname{tv}(p_{\tau_s},p_s).
\]
   The last inequality sums at most the positive mass of a zero-sum difference. No prediction uses the loss of its own round, even for $b_s=s$.

3. **One charge per physical tick.** Use natural logs, $H(p)=-\sum_i p_i\ln p_i$, $K(q,p)=\sum_{i:q_i>0}q_i\ln(q_i/p_i)$. Along any positive-probability path, a zero posterior coordinate stays zero by nonnegativity and the martingale property, so all divergences below are finite. For $k=1,\ldots,T$ put
\[
 a_k=\mathbb E[K(p_{k+1},p_k)\mid\mathcal F_k]
 = H(p_k)-\mathbb E[H(p_{k+1})\mid\mathcal F_k],\qquad A=\sum_k a_k.
\]
   The identity follows by averaging the linear log-reference term. Thus $a_k\ge0$ is known before batch $k$ under the prior and $\mathbb E A=H(p_1)-\mathbb E H(p_{T+1})\le\ln d$ (compare to the uniform distribution). This is not a pathwise entropy bound. Information from the timing pattern is included even when no vector arrives.

   For completeness, on the support of $p$ and for $q$ supported there, $f(u)=K(p+u(q-p),p)$ has $f(0)=f'(0)=0$ and for $0\le u<1$,
\[
 f''(u)=\sum_i\frac{(q_i-p_i)^2}{p_i+u(q_i-p_i)}\ge\|q-p\|_1^2
\]
   by Cauchy–Schwarz. Integration and continuity give the Pinsker bound $K(q,p)\ge 2\operatorname{tv}(q,p)^2$, also proving the nonnegativity used here.

4. **Localize without a dimension loss.** Fix $s$. For $k\ge s$ let $Y_k=K(p_{k+1},p_s)$, $Y_{s-1}=0$, $A_{s,k}=\sum_{j=s}^k a_j$, $A_{s,s-1}=0$. Expanding $Y_k$ with reference $p_s$ and using $\mathbb E[p_{k+1}\mid\mathcal F_k]=p_k$ gives
\[
 \mathbb E[Y_k-Y_{k-1}\mid\mathcal F_k]=a_k.
\]
   This increment need not be positive. For $\varepsilon>0$ set $r_k=\sqrt{\varepsilon+A_{s,k}}$ for $k\ge s-1$. Pathwise, for every $m\ge s$,
\[
 \sum_{k=s}^m\frac{Y_k-Y_{k-1}}{r_k}
 =\frac{Y_m}{r_m}+\sum_{k=s}^{m-1}Y_k(1/r_k-1/r_{k+1})\ge\frac{Y_m}{r_m}.
\]
   Now take $m=b_s$. For $k\ge s$, the event $b_s\ge k$ means no earlier batch included $s$, and belongs to $\mathcal F_k$. So does $r_k$, **including** the new conditional charge $a_k$. Taking expectations with these predictable weights gives
\[
 \mathbb E\frac{Y_{b_s}}{r_{b_s}}\le \mathbb E\sum_{k=s}^{b_s}\frac{a_k}{r_k}
 \le 2\mathbb E(r_{b_s}-\sqrt\varepsilon),
\]
   since $a_k=(r_k-r_{k-1})(r_k+r_{k-1})$. By Pinsker and Cauchy–Schwarz,
\[
 \mathbb E\operatorname{tv}(p_{\tau_s},p_s)
 \le\sqrt{\tfrac12\mathbb E(Y_{b_s}/r_{b_s})\,\mathbb E r_{b_s}}
 \le\mathbb E r_{b_s}.
\]
   Let $\varepsilon\downarrow0$ on the finite space. This gives the required $\mathbb E\operatorname{tv}(p_{\tau_s},p_s)\le\mathbb E Q_s$ for $Q_s=\sqrt{A_{s,b_s}}$, including zero charge. The interval is closed: an immediate report costs one tick, a terminal report includes tick $T$. A direct unconditional Pinsker/Jensen bound $\sqrt{\mathbb E A_{s,b_s}/2}$ has the expectation in the wrong place for random chains. No vector extension of a scalar Davis inequality is assumed.

5. **Only now use the realized chain certificate.** On each path, $S_t=\{s:b_s<t\}$. For any maximal chain $D$, its intervals $[s,b_s]$ are disjoint, so $\sum_{s\in D} Q_s^2\le A$. For every nonnegative supported allocation with $\sum_D\lambda_{Ds}=1$,
\[
 \sum_s Q_s=\sum_D\sum_{s\in D}\lambda_{Ds}Q_s\le\sqrt A\sum_D\|\lambda_D\|_2.
\]
   Minimize on that path, then average. Steps 2–4 give $\mathbb E R_T\le\mathbb E[UB(S)\sqrt A]\le C\sqrt{\mathbb E A}\le C\sqrt{\ln d}$. This needs a pointwise physical cap; the charges, losses and eventual allocation may be correlated. Neither a hindsight chain weight nor the final value of $A$ occurs in a conditional cancellation. Also $R_T\le T$ on every table by the loss range.

6. **One policy, not a prior oracle.** Let $X$ be the finite product of copies of $\Delta_d$, one for each time and possible public history with the above fixed routing and publisher. For each admissible table $j$, the sequence of visited histories is fixed independently of $x\in X$, so the table's regret $R_j(x)$ is affine in $x$. Choose a minimizer of $\max_j R_j(x)$ over $X$, breaking ties by minimum squared Euclidean norm of the whole array. This specifies one array from the parameters only (compact convex domain and convex minimizer set). It is a policy definition, not an efficient method to compute it.

   To prove its guarantee, minimize $\sum_j(R_j(x)-D_*)_+^2$ over $X$ at $x^0$. If $z_j=(R_j(x^0)-D_*)_+$ were not all zero, differentiation toward any $x\in X$ would give $\sum_j z_j R_j(x)\ge D_*\sum_j z_j+\sum_j z_j^2$. The prior proportional to $z$ contradicts steps 2–5, which supplied a response in this same $X$ for every prior. Thus some array meets the target and so does the chosen minimax array. Each fresh copy looks up one entry by its own public record. At indistinguishable histories it returns the same mixture, regardless of which optimal allocation exists in hindsight. If pure play is desired use an independent time-addressed draw for that entry; no cursor or previous action is needed. Linearity and unaffected records preserve expected regret table by table.

7. **Lower comparison at the requested endpoint.** Reconstruct M:338 and research/proofs/many-experts.md:16–28 only. With $q=T/C$, $x=\ln d$, $m=\lfloor\min(\log_2 d,q^2)\rfloor$ and $w=\lfloor C/(2\sqrt m)\rfloor$, both arguments of the minimum are at least one, $m\ge\min(x,q^2)/2$, $2^m\le d$, $mw\le T/2$, and $C/(2\sqrt m)\ge C^2/(2T)\ge2$. Hence $w\ge C/(4\sqrt m)$. Use $T-mw$ immediate zeros then $m$ blocks of width $w$, all reports of a block arriving after its last decision. Prefix and equal-position chains cost at most $\sqrt T+w\sqrt m\le C$ by zero-extending to maximal chains and merging coincident rows. Assign the experts all $m$-bit strings with duplicates as necessary. Draw the block bits independently and fairly in advance; losses are disagreement at the current position. Even fully informed past records and the tape do not reveal the current bit. Every mixture pays $1/2$ in expectation per block decision, and a single string pays zero throughout. The finite law gives, for each policy, a fixed table with expected regret at least $mw/2\ge D_*/(8\sqrt2)\ge D_*/12$. This covers $d=2$, nonpowers of two, $C=T$ and arbitrarily large $d$ without a new asymptotic assumption.

## Independent challenges

The fork at $T=256$ costs 16 and $\sqrt{496}$, both below 32. It obstructs a particular advance row prescription; using that as a lower bound against every causal action would conflate two games. The localization is the substantive change. The ratio by which a realized posterior moves is not itself predictable. In contrast the accumulated *conditional* entropy costs through the current batch are known under the prior even when its contents and the delay are not. Also the unpaid label indicator survives through its own return. This checks both the sign in the Abel step and the endpoint of the pathwise chain pairing.

To check the order of play independently, take the vector of regrets indexed by feasible fixed tables for a policy in the product of record simplices. Suppress the learner's own past plays from those records: with the prescribed assignments and publication they cannot change any future input. Thus this vector is affine in all probabilities taken together, even if losses and timing are correlated. Add the nonnegative orthant to its compact convex image. If the constant target vector is outside, projection onto this closed convex upper set strictly separates it with a nonzero nonnegative normal (from target to projection). Normalize to a prior. The posterior response contradicts that separation. This proves existence without giving the policy access to a prior selected after play. Neither a generic online implementation nor a partial-publication bound follows.

## Credit and limits

- Gatmiry and Schneider, *Adversarial Online Learning with Temporal Feedback Graphs*, https://arxiv.org/abs/2407.00571v1, stamp 30 Jun 2024, title page dated July 2; same work as the local COLT 2024 lead https://proceedings.mlr.press/v247/gatmiry24b.html. Used the pinned v1 only, gs.pdf, SHA-256 e3088b20277f07585aadc8b105f588c108119b33f7e6164fea0507389d52b965. Checked via document extraction (lines 15–26,64–72,88–135,194–196) and page-layout extraction (PDF pp. 1,4–6,8): graph known a priori; §2.1 (1) simplex versus one fixed comparator, §2.2 maps for given visible sets; §3.2 (3) maximal orders and fractional cost; Algorithm 1 input, (4) and Theorem 1 (5)–(6) decompose against the same expert; Corollary 1 is for each given graph. The rate normalization in step 1 follows Lemma 1's inverse scaling, not literal line 2: for losses scaled by $\lambda_t$, telescoping log total Hedge weight via $e^{-u}\le1-u+u^2/2$ for $u\ge0$ bounds row regret by $(\ln d)/\eta+\eta\sum_t\lambda_t^2/2$. See also research/proofs/equal-delay.md:48–51. This imports the benchmark, not a black-box causal policy. Our result in turn does not cover arbitrary visible sets or give their implementation theorem.
- Zorin-Kranich, *Martingale inequalities*, https://arxiv.org/abs/2404.17197v1, 26 Apr 2024, 2404.17197v1.pdf, SHA-256 8f61444a7af61f0b24f408a27bd3cf7b815c1cb7ed8b2be93653330b09d373e0. Checked extraction lines 67,262–280,297–299,346–399 against PDF pp. 1,8–11 (layout and pp. 10–11 raw). Theorem 1.10 compares maximal and square functions for a zero-initial martingale. More pertinent here are §1.1 Lemma 1.17 (all-threshold clipped first moments imply fractional moments for positive variables) and the pre-crossing stops in Corollaries 1.18–1.19 (nonnegative sums versus predictable sums; maximal martingale versus predictable square function). The independent check below adapts that proof pattern, not a direct application to signed KL increments or an asserted $\ell_1$ martingale inequality. Both PDF hashes match registration lines 59,63. No external probability theorem is needed for steps 2–6.
