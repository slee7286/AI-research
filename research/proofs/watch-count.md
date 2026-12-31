# How many cheap endpoints fit in one watch?

Venue-neutral proof note. Local line references are to research/proofs/ at supplied revision 932d6537969c1cf7dfc1d30dacbdd61e2c774565. Written argument, AI-assisted, not a formal verification or priority claim.

Write
\[
 L_s=\ln(10(e+\ln s)),\quad w_s=\min(1,\sqrt{L_s/s}),\quad U(t)=t\lceil\ln(et)\rceil,\quad n_j=2^{j+1}-1\quad(j\ge0).
\]
A single one-pass machine, not told the watch or horizon, reads iid Bernoulli bits of any mean \(p\in[0,1]\). It may use the public clock and fresh independent coins. State and time determine the interval; there is no other tape or readback. Require \(|I_s|\le36w_s\) on every path, and, separately for each \(p\) and deterministic integer \(t\ge1\),
\[
 \Pr_p\{\exists s\in[t,U(t)]:p\notin I_s\}\le1/10.
\]
All times are integer. \(P_n\) is the maximum through tick \(n\) of the number of possible joint configurations at a tick over all histories, including failures, transient storage, switches and reporting. For this machine \(M\), let
\[
 F_M(t,C)=\#\{j:n_j\in[t,U(t)],\ P_{n_j}\le C n_j/L_{n_j}^2\}.
\]

**Theorem.** For every fixed \(0<C<\infty\), \(\sup_{M,t} F_M(t,C)<\infty\). In fact for absolute \(c_1,c_2>0\), one fixed deterministic machine \(M_*\) and every sufficiently large \(C\),
\[
 \exp(c_1\sqrt C)\le\limsup_{t\to\infty} F_{M_*}(t,C)
 \le\sup_{M,t} F_M(t,C)\le\exp(c_2\sqrt C).
\]
The machine in the lower example is the existing one in cheap-endpoints.md. Its clusters may have any prescribed finite size if the multiple is allowed to grow. The main point of the converse is that an inexpensive computing history prevents the state from having learned too much **already** at a fixed fraction of the endpoint. Comparing all raw bits at that fraction would not do this.

## 1. Clustering the existing schedule

Use cheap-endpoints.md:18–68, not a new machine depending on the requested count. Here is the resource and error ledger for the facts used. Epoch \(j\) comprises \([2^j,n_j]\), has level \(u=1+\lfloor\log_2(j+1)\rfloor\), level end \(E=2^u-2\), and precision index \(r_j=\min(u,E-j+1)\). Write \(B_j=2^j\). The grid denominator \(M_j=2^J\) is maximal with \(uM_j^2\le B_j\), not chosen with \(r_j\). Hence \(B_j<4uM_j^2\), and the grids are nondecreasing. In this paragraph put \(M=M_j,G=M_{j-1}\). Display a numerator \(y\in[0,M]\cap\mathbb Z\) by clipping \((y\pm3)/M\) to the unit interval. A completed label can be seen only at \(B_j\le s<4B_j\); \(u\le2L_s\) there. Thus the length is at most \(\min(1,12\sqrt{8L_s/s})\le36w_s\) regardless of accuracy. Tick 1 displays the unit interval.

Let \(A=8192a\), where \(a\) is the least power of two with \(2^a\ge2r_j\); \(A\le16384\log_2(2r_j)\). Except for finitely many epochs use the largest power of two \(K\) with \(4AK\le u\), and require \(j\ge1,M\ge4,G\ge u\). In the exceptions (including when no such \(K\) exists), count the epoch exactly and install the empirical mean rounded down on the grid at the last tick. The global error sum of these epochs is at most \(\sum_{u\ge1}2^{u-1}2e^{-8u}\le1/127\) by the Bernoulli tail at \(2/M\). The exceptions are finite since \(A=O(\log(2u))\) and \(G>\frac12\sqrt{2^{j-1}/u}\).

In a regular epoch the old numerator chooses a slot by its residue mod \(K\). Nonmatching waiting paths hold the full label. Only in the matching slot does a path keep just the quotient: the public slot gives the residue. It continues to display the old interval while computing the new answer from scratch. At the last tick of this slot it erases the quotient and displays the new answer; done paths do not reactivate. This works at residues zero and \(K-1\), the numerator \(G\), and after wrong labels. Only the new numeral crosses the seam, even when \(K\) or the update type changes.

For clarity, the fresh calculation (cheap-endpoints.md:36–52) uses \(k=0\) initially. In layer \(i=1,\ldots,J\), hold \(k<2^{i-1}\) fixed, put \(f=M/2^i\) and measure phase \(f(1/4+p/2)\) with disjoint blocks of \(Af^2\) bits. Count modulo \(V=2Af\), starting at \((f\bmod4)V/4\); the final phase is \(f(1/4+\bar X/2)\bmod1\). Vote for the closer of \(k/2^i,k/2^i+1/2\) on the circle after truncating all three phases down to eight binary places, ties to zero. Append the OR of \(2^i\) groups of ANDs of \(i\) votes as the next high bit of \(k\), then proceed to the next layer. Install \(2(\operatorname{clip}_{[M/4,3M/4]}k-M/4)\). Setup uses \(J+1\) ticks to compare the address one bit per tick with padding. The sample count per slot is \(N=AM^2\sum_{i=1}^Ji2^{-i}<2AM^2\); \(K(N+J+2)\le4AKM^2\le B_j\), allowing the switch, all other slots and ignored ticks.

Condition on any entry history and then on each layer entry. The slot is predetermined and the votes within the layer are iid. Phase errors over \(1/64\) cost at most \(\epsilon=2e^{-A/512}\le2^{-15}/r_j^2\) by the Bernoulli tail at \(1/(32f)\). If the preceding doubled-phase error is \(D_0\), the candidate errors are \(D_0/2,1/2-D_0/2\). For \(D_0>7/16\) both are at most \(9/32\); otherwise the gap is at least \(1/16>2(1/64+2/256)\). In the forced case, choosing the wrong candidate costs at most \((2\epsilon)^i\) if zero is correct. If one is correct, group failure probability \(z\le i\epsilon\) has \(1-z\ge(1-\epsilon)^i\), and \(z^{2^i}\le z/[2^i(1-z)]\le i\epsilon(2/3)^i\) by summing a geometric progression. The two series cost at most \(10\epsilon\). Without forced mistakes the first error is at most \(9/32\), then halves each step to at most \(9/(16M)<1/4\); no wrap around the protected phase range \([1/4,3/4]\) is possible. Clipping and inversion give error at most \(9/(8M)\), also for \(p=0,1\).

For \(t\ge2\) put \(b=\lfloor\log_2 t\rfloor,v=1+\lfloor\log_2 b\rfloor\). Since \(\lceil1+\ln t\rceil\le b+2\le2^{v+1}\), all possible visible labels have \(b-1\le j\le b+v+1\), in levels \(v,v+1,v+2\). This includes the old display and switches at the last watch tick. The sum of \(r_j^{-2}\) is at most \((v+3)/v^2+3\sum_{r\ge1}r^{-2}\le10\): below the cap the indices are distinct per level. Union over this deterministic superset, not conditional on visibility. The total miss bound is \(1/127+50/16384=11367/1040384<1/10\); the watch at 1 is trivial.

At a tick the waiting and done alphabets add; the active one multiplies at most \(G/K+1\) quotients by \(2^{i-1}\cdot4\cdot2Af=4AM\) inner configurations or by \(M+1\) in padding. Slot and setup positions are public. Input, phase tags, comparisons and vote flags have constant size. Low-first clearing and carries or borrows fix each propagated low bit, so even counting positions costs a geometric sum, less than twice the word alphabet per operation. Clear the residue before appending; clip by the high two bits and reindex the low bits. Active numerator emission shifts and restores the quotient by \(\lfloor(d\pm3)/K\rfloor\) for public slot \(d\), using public low bits and bounded signed padding for clipping. There is no extra independent display word. These are the transient conventions of cheap-endpoints.md:60–68 and staggered-watches.md:92–106. Thus the tick costs
\[
 O(G+M+(G/K+1)AM)=O(B_j A^2/u^2)=O(B_j),
\]
using \(K>u/(8A),\ K\le G\le M\). The maximum over all exceptional ticks, including scratch and changes of mode, is a finite constant \(C_0\), never reset.

**Cluster calculation.** For large \(u\) let \(1\le k\le u/2\) and start at \(t=2^{E-k+1}\). Then \(2^k\le1+(E-k+1)\ln2\) for all sufficiently large \(u\); the watch includes the last \(k\) epochs in full. At any \(j=E-\ell\), \(0\le\ell<k\), epochs through \(E-u\) cost at most \(C_0+O(2^{E-u})\), negligible relative to \(2^j/u^2\) uniformly since \(u^2 2^{-u/2}\to0\). At an intervening epoch \(j-d\) through \(j\) itself, \(r_{j-d}=\ell+d+1\le k+d\). Therefore its cost relative to \(2^j/u^2\) is
\[
 O(2^{-d}\log_2^2(2(k+d)))=O(2^{-d}(d+1)^2\log_2^2(2k))=O(\log_2^2(2k)).
\]
Here \(k+d\le k2^d\) and \(\sup_{d\ge0,\ d\in\mathbb Z}(d+1)^2 2^{-d}=9/4\). Since \(L_{n_j}\asymp u\) by \(5(j+1)\le10(e+\ln n_j)\le40(j+1)\), **all** \(k\) endpoints cost at most \(C_*\log_2^2(2k)n_j/L_{n_j}^2\) for an absolute \(C_*\). For large \(C\), take \(k=\lfloor 2^{\sqrt{C/C_*}}/2\rfloor\), then let \(u\) tend to infinity. Neither \(C\) nor \(k\) is supplied to the machine.

**Why not repeat the cheapest precision?** Making \(r=1\) throughout the last \(u\) epochs of each large level would pay the incoming peak by the same discount, but fails coverage. Conditional on any past, the fresh calculation uses fewer than \(2AM^2\) selected bits, \(A=8192\). At \(p=1/2\) compare to \(q=1/2+7/M\) for large grids. Under fresh \(q\)-bits the new interval contains \(q\) with probability at least \(1-5/16384\); its length is at most \(6/M\). The likelihood-ratio second moment under fresh \(p\)-bits is at most \(\exp(392A)\). Cauchy–Schwarz forces conditional miss at \(p\) at least \((1-5/16384)^2 e^{-392A}>0\) on each replacement. Iterating conditional probabilities over \(\lfloor u/2\rfloor\) visible endpoints makes joint success tend to zero. This refutes that modification, not arbitrary correlated refreshes.

## 2. A finite graph bound used in both directions of the test

Fix \(p\in I=[1/4,1/2], q=p+d,0<d\le1/8,\ \rho=3/16\). Consider a finite layered binary test with a common initial law. A row is a fixed stochastic kernel or \((1-v)K_0+vK_1\) at bias \(v\in[p,q]\). Fix all decisions, rows and the initial law before interpolating. If at most \(N\) time/state nodes can use a bias-dependent row, the probability \(F(v)\) of deciding for \(q\) satisfies
\[
 |F(q)-F(p)|^3\le d^3 N/(2\rho^2). \tag{1}
\]
Indeed differentiate the product of the rows at a common bias \(v\). For node visit probabilities \(m_z\) and differences \(a_z\) of expected next continuation values (bit one minus bit zero), \(F'=\sum m_z a_z\). The continuation probability is a bounded martingale, so conditioning on the next bit and summing increment variances gives \(\rho\sum m_z a_z^2\le1\). Two independent copies have conditionally nondecreasing expected absolute separation by Jensen. On collision at \(z\) the old distance is zero; opposite bits have probability at least \(2\rho\) and give expected distance at least \(|a_z|\). Thus \(2\rho\sum m_z^2|a_z|\le1\). Apply Hölder with factors \((m_z a_z^2)^{1/3},(m_z^2|a_z|)^{1/3},1\), then the mean-value theorem. This is the stochastic version of Hughes, *Sharp S^(2/3) law for decision graphs*, Dec 26 2026, pp. 2–3, Lemma 4 and Remark 5; see live-state-bound.md:13–27 and frequency-converse.md:59–65. No sharp constant is imported.

## 3. Why a fixed-ratio cut suffices

Fix a **target** watch \([T,U(T)]\), a cheap endpoint \(n=n_j\) in it, and set
\[
 W=36,\quad D=37,\quad B=8WD^3,\quad d=D\sqrt{L_n/n},\qquad
 h=\min\{l\in\mathbb Z_{\ge1}:2^l\ge(4096 BC)^2\},\qquad m=\lfloor n/2^h\rfloor .
\]
First suppose \(m\ge T\) and \(n\ge n_0\), for an absolute threshold specified next. The raw data through \(m\) need not have small total variation at these two biases. In particular \(md^2\) need not be bounded. Instead put
\[
 b=\lfloor n/(64D^2 L_n)\rfloor,\qquad s=\min(T,b).
\]
Choose \(n_0\) so \(d\le1/8,b\ge1,U(b)\ge n\) thereafter. This is possible since \(b\sim n/(64D^2 L_n)\), \(\ln b\sim\ln n\) and \(\ln n/L_n\to\infty\). Thus \(s\le T\le m\) and **one** deterministic watch starting at \(s\) covers \([s,m]\): use the target if \(s=T\), otherwise the guarantee for start \(b\). This auxiliary guarantee will only bound how much two state laws overlap. We will not sum any failure probabilities of auxiliary watches.

At a reporting instant use the full sufficient configuration, before the readout is discarded; its count at each \(i\le n\) is at most \(P_n\). All discarded histories, coins and inputs through \(s\) are accounted for in the unrestricted law at \(s\). Its total variation distance at \(p,q\) is at most
\[
 \tfrac12\sqrt{(1+d^2/[p(1-p)])^s-1}\le\tfrac12\sqrt{e^{1/12}-1}<1/4. \tag{2}
\]
This follows by multiplying the one-bit likelihood-ratio second moments under \(p\) and contracting through the common algorithm; \(sd^2\le1/64\). There is no reset at \(s\).

Write \(N_-(p),N_+(p)\) for the numbers of actual time/configuration pairs displaying **both** \(p,q\) at times \(s,\ldots,m-1\) and \(m,\ldots,n-1\), respectively, even on failed histories. Each contributes at most the report length on integration in \(p\). With \(\mathbb E_I\) the uniform average on \(I\),
\[
 \mathbb E_I d^3N_-\le 8W d^3P_n\sqrt{mL_n}\le BC\,2^{-h/2},\qquad
 \mathbb E_I d^3N_+\le 8W d^3P_n\sqrt{nL_n}\le BC . \tag{3}
\]
Indeed \(\sum_{i=1}^m i^{-1/2}\le2\sqrt m\) and \(P_n\le Cn/L_n^2\). By two Markov bounds there is a set \(G\subset I\) of length at least \(1/8\) on which
\[
 d^3N_-\le4BC\,2^{-h/2}\le2^{-10},\qquad d^3N_+\le4BC. \tag{4}
\]
Only actual interval indicators have been integrated, not selected tests or derivatives.

**Prefix test.** For \(p\in G\) follow reports from \(s\) through \(m\), deciding against the first excluded endpoint (fixed choice if both excluded). At \(m\), on still-live paths decide for the larger of the two **unnormalized** live masses at the state, breaking ties deterministically. Let \(\lambda\) be the sum of their pointwise minima. The two errors sum to at most \(1/5+\lambda\): every wrong exclusion misses its own mean in \([s,m]\), and the final live rule incurs exactly \(\lambda\). Freeze this rule. To bound its advantage first change only the initial state law at \(s\), costing less than \(1/4\) by (2), then vary only subsequent bits with one initial law fixed. Stopped decisions are absorbing and the only bias-sensitive nodes display both endpoints. By (1) and (4) the latter change is at most \((2^{-10}/(2\rho^2))^{1/3}=(1/72)^{1/3}<1/4\). The errors therefore sum to at least \(1/2\), and
\[
 \lambda\ge 1/2-1/5=3/10>1/4. \tag{5}
\]
This prices the information in an arbitrary carried state, not just the displayed interval. A merger after an exclusion cannot make a dead test path live again. There is only one live copy of a configuration at a time.

## 4. Charge only a first miss in the target watch

Let \(\tau_v\) be the first miss of the true \(v\) in \([T,U(T)]\), infinity if none, and let \(e(v)=\Pr_v(m<\tau_v\le n)\). Normalize the common mass in (5) to a single initial law at \(m\) for a suffix test. Under each endpoint its unnormalized version is dominated by the state's own **target** survivor sublaw at \(m\), since \(s\le T\) and live means both endpoints were covered throughout \([s,m]\). From the common law use actual transitions and decide against the first excluded endpoint after \(m\), with fixed ties and absorbing decisions. Width forces decision by \(n\), since \(d>Ww_n\). At either endpoint \(v\), multiplying the suffix error by \(\lambda\) gives at most \(e(v)\): integrate the conditional probability of a wrong decision against the dominating survivor sublaw. Only state, time and fresh bits/coins matter to the suffix. A wrong decision on such a history forces a target first miss in \((m,n]\). No conditional coverage assumption is made.

For completeness the finite testing inequality from frequency-converse.md:29–71 is derived here; no raw-data separation at \(m\) or global confidence premise enters it. Write \(U_i,V_i\) for the laws of this **one** suffix experiment under \(p,q\), including sinks. Put
\[
 R_i(b')=\sum_z\min(U_i(z),2^{b'}V_i(z)),\qquad H=\log_2(1/R_n(0)).
\]
The supports coincide since the biases are interior and the start and bit-conditional kernels are common. Thus \(H<\infty\), and \(e(p)+e(q)\ge\lambda R_n(0)\) by the terminal error sum.

For \(0\le b'\le H/2\), \(R_m(b')=1\) and \(R_n(b')\le2^{-H/2}\). Cut successively at the first fall to at most half the last cut value. Each step retains at least \((1-d)R_i(b')\) by coupling the common weighted mass with matching bits and common coins on agreement. Hence each crossing ends above one quarter of its start and an unfinished part retains at least half. There are at least \(H/4-1/2\ge H/8\) complete crossings if \(H\ge4\).

For one crossing from \(l\) to \(r\), set \(B_i'=2^{b'}V_i\), \(R=R_l(b')\). Restart an auxiliary test with both unnormalized masses \(X_l=Y_l=\min(U_l,B_l')\), of total \(R\) each. At each layer before \(r\), **first** stop wherever one remaining mass is more than seven times the other, deciding for the larger. On continuing nodes with \(U_i>32B_i'\) use the row \(K_q\) under both biases; with \(B_i'>32U_i\) use \(K_p\) under both; elsewhere use the actual bias-dependent row. These comparisons are pointwise. For every row the two endpoint probabilities are within a factor of three entrywise, since both bit probabilities lie in \([1/4,3/4]\). The inequalities \(X_i\le U_i,Y_i\le B_i'\) persist: on the high side \(X_iK_q\le7B_i'K_q\le21B_i'K_p\le U_i K_p\), while \(Y_iK_q\le B_i'K_q\); reverse on the low side. Positivity handles the band and summing handles mergers. At \(r\) decide for the larger remaining mass. Early mistakes cost at most \(2R/8\) in total, since each stopped node loses at most an eighth of its pooled mass; final errors cost at most \(R_r(b')\le R/2\).

Normalize by \(R\). The advantage is at least \(1/4\). All stop and decision tables are frozen from endpoint laws before interpolation. Only accessible original nonsinks in \(|\log_2(U_i/V_i)-b'|\le5\) can use a bias-dependent row. Copied rows have common support and cannot open new nodes. By (1) each crossing requires at least \(2\rho^2 4^{-3}d^{-3}\ge2^{-10}d^{-3}\) such nodes. At one weight the pre-bit layers are disjoint; at weights \(0,16,32,\ldots\le H/2\) the **original**, not restarted, bands are disjoint. With at least \(H/32\) weights this gives \(d^3N_+\ge2^{-18}H^2\) for \(H\ge4\). In all cases, on \(G\),
\[
 H\le4+512\sqrt{d^3N_+}\le4+1024\sqrt{BC}.
\]
Translation of \(p\mapsto p+d\) and \(|G|\ge1/8\) now give
\[
 2\int_0^1e(v)\,dv\ge\int_G(e(p)+e(p+d))\,dp\ge\tfrac18\tfrac14\,2^{-4-1024\sqrt{BC}}.
\]
These probabilities are measurable by the finite state histories, interval indicators and affine rows. Thus each qualifying suffix costs at least
\[
 \eta(C)=2^{-10-1024\sqrt{BC}} \tag{6}
\]
in integrated **target-watch** first misses. Neither \(G\) nor the test needs to be common to different endpoints. The random time \(\tau_v\) for each true \(v\) is common to all of them.

## 5. Counting endpoints, not just separated representatives

There are at most \(J_0=\#\{j\ge0:n_j<n_0\}\) small endpoints. At most the first \(h\) dyadic endpoints from \(T\) have \(m<T\): if \(a=\lfloor\log_2 T\rfloor\), the first is \(n_a\), and for \(j\ge a+h\), \(m=n_{j-h}\ge T\). Split the remaining cheap indices by residue modulo \(h\). Within a class the pieces \((n_{j-h},n_j]\) are disjoint, including when the cuts touch. For each true mean at most one piece contains the target first miss; its total probability in this watch is at most \(1/10\). Integrate, apply (6), and add the classes:
\[
 F_M(T,C)\le J_0+h+\frac{h}{10\eta(C)}. \tag{7}
\]
The bound is uniform over starts and machines, and \(h=O(\log(2+C))\). This proves the theorem together with Section 1. The argument also handles a watch of one tick, a left endpoint equal to a cut, and a switch exactly at the right endpoint. Infinite historical peaks cannot be cheap.

## Independent check of finiteness

Replace the live-terminal comparison by the optimal decision on the **unrestricted** state laws at \(m\). Interrupt it at a first exclusion from \(s\) to \(m\) as before. Under either bias a new mistake requires a miss of that bias, so the optimal sum of errors on unrestricted states rises by at most \(1/5\) in this modification. Equations (1)–(4) force the modified sum to be at least \(1/2\). Hence unrestricted overlap is at least \(3/10\); deleting even both target failure masses still leaves at least \(1/10\) in common. This check does not equate an observed state with evidence of past success.

One can also discard odds localization entirely for the yes/no conclusion. In an unweighted first halving of suffix overlap, restart at the normalized minimum. The two restarted end laws have overlap at most \(1/2\) by domination, so a fixed end decision has advantage at least \(1/2\). By (1) this needs at least \(2^{-10}d^{-3}\) nodes. The number of disjoint halvings is at most \(2^{10}d^3N_+\le2^{12}BC\); overshoot and the unfinished tail give \(R_n(0)\ge 4^{-2^{12}BC}/2\). This positive price already proves bounded counts, though not the stated square-root dependence. Compare overlap-halving.md:37–47. The matching order uses the weighted argument above.

## Scope and credit

The separated-piece price in watch-windows.md:13–25 and staggered-watches.md:27–41 required \(md^2\le1/64\), which allows a growing cluster of indices in the counting argument. The prefix test removes that restriction using the same historical budget on the earlier live graph. The infinite-watch summation in linear-peaks.md:9–15 is not available. The destructive rebuild of deterministic-marginals.md:23–37 cannot be hidden from a watch covering its epoch. Credit Wu, Wang and Deng, arXiv:2610.39540v1, Appendix A pp. 13–17, for terminal modular recovery; Berg, Ordentlich and Shayevitz, PMLR 134 (2021), pp. 2–3, 5, 8–9, study time-invariant long-run quadratic risk. Neither theorem is a premise of the converse. No upper bound here is a claim about a single event over all starts, optional starts, or the count of all integer times.

## Scope and independent audit · 31 December 2026

Written proof, maturity 2. Internal locators refer to revision `932d6537969c1cf7dfc1d30dacbdd61e2c774565`. [Registered question, checks and credit](../experiments/paid-endpoint-redundancy-audit.md#review-anytime-memory).

Hughes, Sharp S^(2/3) law for decision graphs, pp. 2–3 Lemma 4 motivates the spread argument; Wu, Wang and Deng 2610.39540v1 App A supplies modular recovery. Berg et al. PMLR 134 Thm 1 concerns long-run fixed memory. Cheap-endpoints supplies the lower schedule. The live-prefix test makes the suffix cut independent of the endpoint at fixed C.

Freeze endpoint-based terminal decisions before interpolating the bias. The prefix graph contribution cubed is at most 1/72 below 1/64. Together with the early total variation cost below one quarter and the two 0.1 misses this leaves at least 0.3 common live mass. Domination is on unnormalized survivors, not conditional probabilities. A quarter-advantage crossing costs at least 2(3/16)^2/64 times inverse cubed separation, exceeding the stated 2^(-10) coefficient. Disjoint original odds bands, not the restarted distributions, supply the second factor in the count of crossings. The floor cut on the dyadic endpoint is exactly the endpoint h indices earlier; I checked the shifts through index 59. Only target first misses are summed within a residue, so neither a union over watch starts nor a reset of historical storage enters.

An informative carried state defeats raw-data testing at the later cut. The live prefix avoids that objection only with the stated watch guarantees. These are counts of selected endpoints, not all cheap times, bits or optional starts.

Hermes gpt-6.3-astra developed the live-prefix and odds-band arguments. The AI integrator independently reconstructed the argument, checked controls and edited the proof and claim record. Human review outstanding.
