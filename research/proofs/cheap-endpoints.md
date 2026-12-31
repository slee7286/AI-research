# Cheap endpoints inside expanding watches

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/a2f3f5dd3fbd60cbf45ebc6d79305ea82ed96531/research/experiments/anonymous-paid-separation-reconstruction.md) · [Review](../experiments/anonymous-paid-separation-reconstruction.md#review-anytime-memory) · Written level 2 for the scoped implications only. Hermes gpt-6.3-astra adapted the staggered decoder and proved the endpoint schedule. The AI integrator independently rebuilt the critical steps, compared primary texts and edited the proof record. Human review pending.

The positive limsup at the staggered scale cannot be replaced by a positive liminf. In fact, one deterministic machine retains the all-late upper bound and removes the entire squared logarithm at explicit endpoints.

Write \(L_s=\ln(10(e+\ln s))\), \(w_s=\min(1,\sqrt{L_s/s})\), \(H_s=s(\ln L_s)^2/L_s^2\), \(U(t)=t\lceil\ln(et)\rceil\). Fix the machine before the mean or watch is chosen. For every \(p\in[0,1]\) on iid Bernoulli\((p)\) inputs and every deterministic integer \(t\ge1\), separately,
\[
 \Pr_p\{\exists s\in[t,U(t)]\cap\mathbb Z:\ p\notin I_s\}
 \le 11367/1040384 < 1/10.
\]
Every report is in \([0,1]\) and has length at most \(36w_s\) on every path. With \(P_n\) the historical peak through tick \(n\) of the number of possible joint configurations at a tick, including scratch, updates, switches and reporting,
\[
 P_n=O(H_n),\qquad N_u=2^{2^u-1}-1,\qquad P_{N_u}=O(N_u/L_{N_u}^2)\quad(u\to\infty,\ u\in\mathbb N).
\]
Consequently \(\liminf_n P_n/H_n=0\). No randomization, supplied horizon, start notification, readback or invisible regeneration is used. This is not one event for all starts.

1. Calendar. Epoch \(j\ge0\) comprises ticks \(B=2^j,\ldots,2B-1\). Put
\[
 u=u_j=1+\lfloor\log_2(j+1)\rfloor,\quad E_u=2^u-2,\quad r=r_j=\min\{u,E_u-j+1\}.
\]
Level \(u\) comprises exactly \(2^{u-1}-1\le j\le E_u\). Its last \(u\) epochs have \(r=u,u-1,\ldots,1\); elsewhere \(r=u\). Thus the expensive labels lie farther back from the selected endpoint. Let \(a\) be the least positive power of two with \(2^a\ge2r\), and \(A=8192a\). Only this choice of precision uses \(r\). Put \(M=M_j=2^J\) equal to the largest power of two with \(uM^2\le B\), so \(B<4uM^2\). This grid exists since \(u\le j+1\le B\), and is nondecreasing since \(u\) at most doubles in one step. Write \(G=M_{j-1}\) when \(j\ge1\). These parameters and all block boundaries below index public time-dependent transition maps; they are not evolving data registers.

2. Invariant and fallback. A completed label \(y_j\in\{0,\ldots,M\}\) reports
\[
 I(y_j,M)=[\max(0,y_j-3)/M,\ \min(M,y_j+3)/M].
\]
At tick 1 report \([0,1]\) (also the first label's interval). Each later epoch starts with just the previous label. Report that label until the switch; on the switch tick itself report the replacement. Switch exactly once by epoch end. A label of epoch \(j\) can thus be visible only at \(B\le s<4B\). There \(10(e+\ln s)\ge5(j+1)\), hence \(u\le2L_s\). Length is at most \(\min(1,6/M)\le\min(1,12\sqrt{8L_s/s})\le36w_s\), irrespective of accuracy.

Use the staggered update below exactly when \(j\ge1,M\ge4,G\ge u,4A\le u\). Otherwise count the epoch's \(B\) bits exactly and install \(\lfloor MX/B\rfloor\) for their sum \(X\) on its last tick. Fallbacks are finite, not necessarily consecutive: \(A\le16384\log_2(2u)\), \(u\to\infty\), and \(G>\tfrac12\sqrt{2^{j-1}/u}\). For an average of \(m\) fresh bits, the probability of absolute deviation exceeding \(z>0\) is at most \(2e^{-2mz^2}\): the centered single-bit log mgf vanishes with its derivative at zero and its second derivative is a tilted variance at most \(1/4\); integrate twice and apply exponential Markov at \(\pm4z\). An exact label can miss only for deviation above \(2/M\), costing at most \(2e^{-8u}\). Even summing over every possible exact epoch costs at most \(\sum_{u\ge1}2^{u-1}2\cdot2^{-8u}=1/127\). Compare research/proofs/watch-windows.md:27–35 and staggered-watches.md:43–51.

3. Non-destructive refresh. Take the largest power of two \(K=2^b\) with \(4AK\le u\); then \(u<8AK\), \(K\le G\le M\), and \(K\mid G,B\). Split the epoch into \(K\) slots of \(B/K\) ticks, numbered \(d=0,\ldots,K-1\). Waiting paths retain their whole old numerator \(y\). The first \(J+1\) ticks of each slot are setup: compare its public index to the low \(b\) bits of \(y\) one position per tick, using a reset equality flag, padding as necessary. An empty comparison succeeds. On the last setup tick only matching waiting paths become active. Reinterpret their word as \(x=\lfloor y/K\rfloor\), discarding the low bits. The report is still \(I(Kx+d,G)\). Nonmatching waiting paths ignore the remaining inputs in this slot.

Only active paths decode from fresh bits as below, retaining \(x\) even during padding. On the last slot tick of their selected slot erase \(x\), install the new label as sole payload, emit its interval immediately and enter done mode. Done paths ignore later slots, even if the new residue would match. At epoch rollover keep only the label. This works at \(y=0,G\), at the last address, and after any inaccurate predecessor. No correctness claim depends on unwrapping with the old label. This is the address mechanism of research/proofs/staggered-watches.md:53–55, now allowed to change its slot count abruptly.

4. Decoder and time. Start \(k=0\). For layers \(i=1,\ldots,J\), hold \(k\in[0,2^{i-1})\cap\mathbb Z\) fixed, put \(f=M/2^i,\ c_0=k/2^i,\ c_1=c_0+1/2\). Use \(2^i\) groups of \(i\) votes each, without early exits. Each vote takes a disjoint consecutive block of \(Af^2\) raw bits, with
\[
 V=2Af,\quad Z_0=(f\bmod4)(V/4),\qquad Z\leftarrow (Z+X_s)\bmod V.
\]
Vote for the nearer candidate in circle distance after truncating each of \(Z/V,c_0,c_1\) down to multiples of \(1/256\); ties to zero. AND within groups, OR across groups. Initialize AND to one per group and OR to zero per layer. Include the last vote before updating OR. After erasing the last residue append the updated OR bit \(F\) via \(k\leftarrow k+2^{i-1}F\). After layer \(J\) take \(y_j=2(\operatorname{clip}_{[M/4,3M/4]}k-M/4)\). Ignore unused ticks. The required samples are \(N=AM^2\sum_{i=1}^J i2^{-i}<2AM^2\). Since \(J+2\le2AM^2\), setup, samples and a dedicated switch tick fit even accounting for all skipped slots: \(K(N+J+2)\le4AKM^2\le uM^2\le B\). See research/proofs/deterministic-marginals.md:39–59 for the preset phase, staggered-watches.md:57–69 for the group schedule.

5. Reliability for any entry. At fixed \(p\), conditional on the pre-epoch past, the address is fixed and the chosen bits are fresh. Conditional further at layer entry, votes are iid because their blocks are disjoint and the rule uses the frozen label, not the flags. Write \(q=1/4+p/2\) in the analysis only. The pre-truncation observation satisfies \(Z/V\equiv f(1/4+\bar X/2)\pmod1\); circular error from \(fq\) above \(1/64\) requires sample deviation above \(1/(32f)\). Thus its probability is at most
\[
 \epsilon=2e^{-A/512}=2e^{-16a}\le2/(2r)^{16}\le 2^{-15}/r^2.
\]
With \(D=\operatorname{dist}_{\mathbb T}(k/2^{i-1},2fq)\), candidate distances to \(fq\) are \(D/2,1/2-D/2\) in some order: rotate the first candidate to zero and double the phase. If \(D>7/16\) either distance is at most \(9/32\). Otherwise the gap is at least \(1/16\), while an accurate vote changes it by at most \(2(1/64+2/256)=3/64\). Charge a bad layer only in this forced case when the farther candidate is selected.

When zero is nearer, an all-one group is needed, costing at most \((2\epsilon)^i\) over all groups. When one is nearer let \(z\) be the conditional failure probability of one group, \(m=2^i\). Then \(z\le i\epsilon\), \(1-z\ge(1-\epsilon)^i\). Since \(mz^{m-1}\le\sum_{l=0}^{m-1}z^l\le1/(1-z)\), all groups fail with probability
\[
 z^m\le i\epsilon/[2(1-\epsilon)]^i\le i\epsilon(2/3)^i.
\]
Summing both majorants gives at most \(4\epsilon+6\epsilon=10\epsilon\), with no previous-success conditioning. Without a bad layer, after the first layer the error is at most \(9/32<7/16\), then halves at each layer since the frequency halves. Thus \(\operatorname{dist}_{\mathbb T}(k/M,q)\le9/(16M)<1/4\). A wrap would cost at least \(1/4\) as \(q\in[1/4,3/4]\). Projection and inversion give \(|y_j/M-p|\le9/(8M)<3/M\), including \(p=0,1\). A staggered label therefore misses with unconditional probability at most \(5/(16384r_j^2)\). This rechecks the precision-dependent step of staggered-watches.md:71–84; it does not substitute \(r_j\) for \(u_j\) in the grid or timing.

6. A watch can cross both seams. For \(t=1\) the watch is just tick 1. Else set \(h=\lfloor\log_2 t\rfloor\ge1\), \(v=1+\lfloor\log_2 h\rfloor\). Since \(\lceil1+\ln t\rceil\le h+2\le2^{v+1}\), \(U(t)<2^{h+v+2}\). Every possibly visible label belongs to the deterministic set \(h-1\le j\le h+v+1\), including one made before the watch and any switch exactly at its end. For those indices
\[
 h\le j+1\le h+v+2\le 2^v+v+1\le2^{v+1},
\]
so only levels \(v,v+1,v+2\) can occur. Charge the labels with \(r_j=u_j\) at most \((v+3)/v^2\le4\) in units of \(1/r_j^2\). At each level all \(r_j<u_j\) are distinct positive integers, costing at most \(\sum_{m\ge1}m^{-2}\le2\) by telescoping \(1/[m(m-1)]\) from 2. Total at most \(4+3\cdot2=10\). Union over this superset, not conditional on visibility, address, or past coverage. Adding all exact errors gives \(1/127+10\cdot5/16384=11367/1040384\). A watch starting inside a cheap run, just after it with its last label still displayed, or before the run and ending in the next level is included. No union over different starts is taken.

7. Joint states, including transients. At a fixed tick, charge waiting/setup \(O(G+1)\), done \(O(M+1)\). Only the public slot's address may be active, with at most \(G/K+1\) old quotients. Multiply this count by the full live decoder alphabet \(2^{i-1}\cdot4\cdot2Af=4AM\) (label, two flags and residue), or by \(M+1\) for the completed result awaiting switch. These modes add over histories; no averaging over addresses. Input, equality, top-eight-bit fields, vote, carry and bounded phase tags cost a constant factor. Setup positions use actual ticks, before opening a decoder. Initialization sets the high two residue bits. In-place increment and low-first erasure even with ripple position have fewer than \(2V\) possibilities apiece per remaining payload: after \(l\) propagated or cleared bits the low \(l\) bits are fixed. Save the vote before erasing, free the residue before appending a bit. For the conversion of \(k\), its four high-two-bit classes give before doubling zero, the low \(J-2\) bits, \(M/4\) plus those bits, or \(M/2\); doubling appends zero. No second variable conversion word. Erasing the quotient at switch uses the same geometric bound with the successor retained.

Reports are state maps. Even for successive numerator emission, for \(e=\pm3\) shift \(x\) by the public \(c=\lfloor(d+e)/K\rfloor\) and restore it, with at most three unit shifts each way. Negative shifted values emit 0, those at least \(G/K\) emit \(G\), otherwise append the public low bits \((d+e)\bmod K\) to the shifted quotient. Signed padding is bounded; carry/borrow leaves fixed low zeros/ones, giving \(O(G/K+1)\) possibilities including position, multiplied by the retained decoder. Ordinary readout is the same with no omitted bits. Outputs are not retained. The quotient disappears while the slot still names its residue. At entry into the cheap tail, on exit into the next level, and even when fallback resumes, the only crossing payload is the installed numerator, not the old slot, counters or a preview of the next workspace. The next setup compares it afresh under the new \(K\). For exact epochs one may even reserve count, old and new labels and both numerators at cost \(O((1+B_*)^5)\) for the largest exceptional size \(B_*\); finite time-indexed maps suffice. Keep the finite contribution as \(C_0\) throughout. Compare staggered-watches.md:92–106; the monotonicity of its actual precision no longer holds here.

Thus every staggered tick costs at most a universal constant times
\[
 G+M+(G/K+1)AM=O(AM^2/K)=O(2^j A^2/u_j^2),
\]
since \(G\ge K,\ M\ge G,\ K>u/(8A)\). This is also \(O(2^j)\) since \(4A\le u\). For an all-late envelope replace \(A\) by its monotone majorant \(16384\log_2(2u_j)\); \(2^j/u_j^2\) is nondecreasing for \(u_j\ge3\) because \((1+1/u_j)^2\le2\). At \(2^j\le n<2^{j+1}\), \(L_n\asymp u_j\) by \(5(j+1)\le10(e+\ln n)\le40(j+1)\). Including \(C_0\) gives \(P_n=O(H_n)\).

8. Endpoint ledger. Take a sufficiently large level \(u\), \(E=E_u, B_\mathrm{end}=2^E\) and \(N_u=2B_\mathrm{end}-1\). Every epoch \(j\le E-u\), including every earlier run, costs at most \(C_0+C B_\mathrm{end}2^{-u}\) in the historical maximum. Since \(2^u\ge u^2\) for \(u\ge4\), this pays the incoming peak. All last \(u\) epochs are in this level and eventually staggered. At \(j=E-\ell\), \(0\le\ell<u\), we have \(r=\ell+1\), \(A\le16384\log_2(2r)\le16384(\ell+1)\). Their individual costs are bounded by
\[
 C'\frac{B_\mathrm{end}}{u^2}\,2^{-\ell}(\ell+1)^2.
\]
The discount times the square peaks at \(9/4\) for \(\ell=2\), by consecutive ratios. The last switch is included. The next level's possible higher precision is first used after \(N_u\); it was not allocated early and is charged in later peaks. Consequently \(P_{N_u}\le C_0+C''B_\mathrm{end}/u^2\). Now \(L_{N_u}\asymp u\), \(B_\mathrm{end}/u^2\to\infty\), and \(\ln L_{N_u}\to\infty\), proving both endpoint conclusions. Backward spending and dilution have a local predecessor in research/proofs/sparse-envelope.md:13–29,84–88. There the confidence budget is global and the endpoint overhead depends on run number; here a fixed allowance per level tail is legal because of step 6 and fresh recovery, not because we have discounted the probability of an earlier miss.

## Scope and attribution

Wu, Wang and Deng 2610.39540v1 Appendix A (A.3–A.5) supplies the modular technique; Berg et al. PMLR 134 §§1–2 study fixed memory. Staggered-watches supplies the addressing. The new schedule decouples precision from the grid and dilutes the entire historical peak, not just the displayed label.
