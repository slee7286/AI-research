# The record at the last public slot

[Uniform-cap proof](../paper/colt/main-proof.md) · [trial](../experiments/square-compact-retention-audit.md#review-colt) · written 2, a check of the upper proof, not a new rate.

Use the registered short proof lines 5–14, 20–29, 57–129. An unknown fixed joint binary loss and date table has physical $UB(S)\le C$. Public physical identities arrive after play even when values are suppressed. For known $T\ge256$, $2\sqrt T\le C\le T$ and integral $0\le B\le T$ put $q=T/C$, $L=T/\sqrt{q+B}$. The following verifies that $2(C+L)$ needs neither an oracle revealing exhaustion of a latent counter nor a prior supplied to the deployed learner.

## Which histories need a posterior?

In the sampling branch use fresh issuers. Fix independent hidden marks with $p=B/(2T)$ and an independent response tape. Immediately before $t$, let $n_t$ be the number of marks among physically delivered labels and $j_t$ the visible number of prints. On every path
$$
 j_t=\min(n_t,B),\qquad j_t<B\implies\text{the complete record agrees with the unlimited one}.
$$
Initially empty, this persists because a batch of $f$ successes prints exactly its first $\min(f,B-j_t)$ in label order. This is after the decision at $t$. Below the cap there could not have been any censorship, including a suppressed batch hidden as silence. All dates, absences, assignments and printed values agree. Use the unlimited response there. At equality play expert two from the next decision, even on an exact fill, even if future silence resolves the table. No test of invisible excess, suppressed values or posterior under censorship is needed. Even at $t=T$ the final batch respects the cap. No schedule decision encodes a loss.

With the same response coins, $N=\sum_s X_s<B$ implies identical actions. The other event includes equality: the comparator is fixed, so excess regret is at most $T$ there. With mean $B/2$ and variance at most $B/2$, Chebyshev costs at most $2T/B$ in expectation. This coupling is **after** analyzing the unlimited law, not a conditioning of that law on nonoverflow.

## Trace back from a policy to the unlimited calculation

Use rows specifying a deterministic expert at every possible timed public history with the fixed fallback. Columns are fixed admissible tables. Average the same publisher law inside every entry. For any prior, presample choices at all nonfull histories independently of the publisher, with the unlimited winning probabilities there and arbitrary choices at null histories. These choices do not change observation histories. To see why a single lottery suffices, minimize $\|(x-c\mathbf1)_+\|^2$ over the finite row hull, where $c$ bounds every prior's achievable mean. A nonzero residual $z$ satisfies $z\cdot(w-x)\ge0$ toward every row $w$. The prior proportional to $z$ would force at least $c+\|z\|^2/\|z\|_1$ against every mixture. Thus the minimizing lottery, sampled independently of the publisher, works table by table. This does not choose the publisher after the prior.

For that prior in the unlimited law write $I$ for expert one's hindsight win including ties, $M_t=E[I\mid\mathcal F_t]$ for the pre-action public posterior and $D_k=M_{k+1}-M_k$. Timed batches are included through the end for analysis. Jensen and orthogonality give $E\sum D_k^2\le1/4$ without $M_{T+1}=I$. For loss differences $g_s$, subtract the physically stopped contribution $E\sum_s g_s(M_s-M_{b_s+1})$ from expected regret. In the remainder, printed terms $1_{b_s=k}X_sg_s/p$ times $M_{k+1}-I$ have mean zero by post-batch measurability. Thus the remainder is
$$
 E\sum_k Z_kD_k,\qquad Z_k=\sum_{s\in J_k}(1-X_s/p)g_s.
$$
Indeed, conditional on the whole table and earlier delivered flags, $M_k-I$ is fixed and batch flags are fresh, so its product with $Z_k$ cancels. The same conditioning kills cross terms, giving $E\sum Z_k^2\le T(1-p)/p$. This costs at most $\tfrac12\sqrt{T(1-p)/p}$. Neither the post-batch posterior nor the actual censored print indicator permits that freshness argument.

For each fixed $s$, $y_k=1_{s\le k\le b_s}D_k$ uses a predictable multiplier (no earlier physical arrival), including one increment for immediate delivery. With running sum $x$, square function $v$, $r=\sqrt{x^2+v^2}$, $a=x/r$ or zero and $u=\sqrt{r^2+y^2}$, the tangent at $u^2$ gives $r'-r-ay\le(u-r)(1-ay/u)+y^2/(2u)\le3(v'-v)$; use $u-r\le v'-v$, $|ay|\le u$, $v'+v\le2u$, and zero change at $u=0$. Telescope and take expectations. Only now allocate the final square functions: closed update intervals are disjoint on each chain. Rowwise Cauchy–Schwarz gives a sum at most $UB(S)\sqrt{\sum D_k^2}$ pathwise. Thus the physical term costs at most $3C/2$. No cancellation on a hindsight-selected chain is needed.

For $3q<B<T$, $B\ge4$ and the two extra charges divided by $L$ sum to at most $(1+1/\sqrt2)\sqrt{4/3}<2$. At $B=T$ take $p=1$ and no switch. For $B\le3q$, including zero and equality, use no prints. First-free routing opens at most $W\le UB(S)$ copies: pending labels together with the current one form an antichain. On list use $j$ with past difference sum $a$, $F=\sqrt{a^2+j}$, probability $(1-a/F)/2$ for expert one and next difference $g$, the tangent gives $F'-F\le ag/F+1/\sqrt j$. Telescoping from one and $\sum_{j\le l}1/\sqrt j\le2\sqrt l-1$ bound local regret by $\sqrt l$. Summing against the common comparator gives $\sqrt{TW}\le T/\sqrt q\le2L$.

## Why both shortcuts matter

Use $T=256,C=32,B=25$. Take equiprobable tables, all omitted pairs zero with immediate dates. Labels 25 and 26 return at 27. In table A the pairs at 27 and 28 are $(1,0),(0,1)$ with dates 27 and 29; in D they are $(0,0),(1,0)$ with immediate dates. The immediate chain plus at most three singletons costs at most 19. A is a tie; D favors two. After 24 straight marks, 25 unmarked and 26 marked, the action at 27 is still a fair choice. Only 26 prints. Marking 27 would resolve the unlimited posterior at 28, not the visible one. Leaving it and all later labels unmarked gives exact fill: on A the unlimited action one at 28 saves one loss relative to fallback with positive probability. Thus charging only strict overflow is unsafe. Given A and just the first 24 marks, the actual chance to print 27 is $p(1-p)^2$, not $p$.

As an independent sign check, in the unlimited law with $a=1_A$, $2M_{28}=1+X_{27}(2a-1)$ and $M_{29}=M_{30}=a$ by the date of 28. Averaging first over the mark at 27 gives regret $1/4-p/2=231/1024$, physical contribution $1/2-3p/4=949/2048$ and residual $(p-1)/4=-487/2048$. A zero residual would be wrong. The finite example checks the reasoning, not the uniform theorem. [Gatmiry and Schneider v1](https://arxiv.org/pdf/2407.00571v1), §3.2 (3), p. 5, supplies the maximal-order benchmark, not a causal publisher, efficiency or a graphwise guarantee.
