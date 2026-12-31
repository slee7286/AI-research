# Staggered refreshes attain the expanding-watch peak order

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/315c11e8a6c43f9d3249a065d3181dbbbbf0bca0/research/experiments/paid-feedback-quantifier-bridge.md) · [Integrator review](../experiments/paid-feedback-quantifier-bridge.md#review-anytime-memory) · Written level 2 only for the supported claims. Hermes gpt-6.3-astra designed staggered reuse and priced the peak. The AI integrator independently reconstructed the critical steps, compared primary texts and edited the evidence. Human verification pending. No priority claim.

Yes. There is one deterministic horizon-free machine, fixed before the mean and watch are chosen, with

\[
 P_n=O\!\left(n\frac{(\ln L_n)^2}{L_n^2}\right),\qquad
 \lim_{n\to\infty} P_n L_n/n=0.
\]

Here \(L_s=\ln(10(e+\ln s))\), \(w_s=\min(1,\sqrt{L_s/s})\), and \(P_n\) is the maximum through tick \(n\) of the number of joint configurations at a tick, over all histories, including scratch and intermediate phases. For every \(p\in[0,1]\) on iid Bernoulli\((p)\) bits and every deterministic integer \(t\ge1\), separately,

\[
 \Pr_p\{\exists s\in[t,t\lceil\ln(et)\rceil]\cap\mathbb Z:\ p\notin I_s\}
 \le 158/3937<1/10.
\]

Every interval lies in \([0,1]\) and has length at most \(36w_s\) on every path. Only public time, the charged state and the incoming bit are used. No readback, coins, supplied start or terminal horizon. Written proof with self-checks, not formal or human verification.

The decisive change is to schedule the votes by a low digit of the **old display**, not by an independent slot address. Only the matching paths open a decoder. Their low digit is known from the public slot even while they must report. They discard the quotient and switch displays before the slot changes. The localized first-miss price already forces the displayed upper order along a subsequence, not at every horizon.

## Derivation and primary comparisons

Source line numbers and local edition names in this edited researcher derivation refer to the registered packet, not to later drafts.

1. **What can be charged.** Fix a watch starting at \(T\), ending at \(U=T\lceil\ln(eT)\rceil\). Let \(\tau_v\) be the first miss of \(v\) *within that watch*, infinity if none. For disjoint pieces \((m,n]\subseteq[T,U]\), \(m\ge T\), the sum of \(E_{m,n}=\int_0^1\Pr_v(m<\tau_v\le n)\,dv\) is at most .1. Import the separated-piece price from research/proofs/watch-windows.md:13–25, with the graph argument at research/proofs/frequency-converse.md:29–83. For \(C=36,D=37,d=D\sqrt{L_n/n},\ md^2\le1/64\), it gives

   \[
   E_{m,n}\ge 2^{-8}\exp(-A_0 L_n\sqrt{P_n/n}),\qquad A_0=512(\ln2)\sqrt{8CD^3}.
   \]

   Transfer check: for \(p\in[1/4,1/2],q=p+d\), the full \(m\)-bit likelihood-ratio second moment under \(p\) is \((1+d^2/[p(1-p)])^m\le e^{1/12}\); state TV is below \(1/4\) even with common-law coins. Delete each law's own misses in \([T,m]\) only. The minimum of the surviving report-state laws has mass \(\lambda\ge1-1/4-.2>1/2\). From that normalized common start decide against the first excluded endpoint, fixed tie rule, padding after decision. Width forces decision by \(n\); by domination each endpoint error times \(\lambda\) is at most its piece's first-miss probability. The suffix sees no earlier data except the state. This is the same binary experiment required by the cited finite graph lemma, not the globally summable experiment of research/proofs/linear-peaks.md:9–15,41–45.

   More explicitly, for that fixed suffix with endpoint laws \(U_i,V_i\), put \(H=\log_2(1/\sum_z\min(U_n(z),V_n(z)))\). The cited halving argument uses original odds bands of half-width 5 bits, spaced 16 bits apart. For \(H\ge4\), at least \(H/32\) bands times \(H/8\) disjoint crossings per band, each costing at least \(2^{-10}d^{-3}\) nodes, give \(H\le4+512\sqrt{d^3N(p)}\) also for small \(H\). Here \(N(p)\) counts actual pre-bit report nodes containing both endpoints. In particular the auxiliary test stops at live odds beyond 7 **before** copying the smaller original weighted side's row outside the band: row ratio at most 3 gives \(7\cdot3<32\), preserving domination. The resulting advantage is at least \(1/4\); variance and two-walk spread give the per-crossing constant \(2(3/16)^2/4^3=9/8192\). No packing of restarted odds. Integrating reports gives \(\int_{1/4}^{1/2}N(p)dp\le2CP_n\sqrt{nL_n}\). Integrate the error sum lower bound \(\lambda 2^{-H}\), use translation for the upper bound \(2E_{m,n}\) and Jensen on the interval of length \(1/4\) to recover the price. Infinite peaks require no lower argument.

   Take \(R=\lceil64D^2 L_U\rceil\) and consecutive endpoints \(TR^i\), \(0\le i\le k=\lfloor\ln(U/T)/\ln R\rfloor\). Each qualifies. Since \(\ln(U/T)\sim L_T\) and \(L_U\sim L_T\), \(k\sim L_T/\ln L_T\). Some endpoint \(n\) has \(E_{m,n}\le1/(10k)\), hence for large \(T\),
   \[
   P_n/n\ge[\ln(10k/256)/(A_0L_n)]^2.
   \]
   Thus the price forces positive limsup at normalization \(L_n^2/[n(\ln L_n)^2]\), since \(\ln k\sim\ln L_n\) throughout the watch. It does not force positive limsup at \(L_n/n\). Spending one .1 across unrelated starts would change the premise. The construction below, not a failed lower argument, decides the question.

2. **Clock, display and exact fallback.** Epoch \(j\ge0\) runs from \(B=2^j\) through \(2B-1\). Put \(u=u_j=1+\lfloor\log_2(j+1)\rfloor\); let \(M=M_j=2^J\) be the largest power of two with \(uM^2\le B\). It exists, \(B<4uM^2\), and \(M_j\) is nondecreasing because \(u\le j+1\le B\) and \(u\) at most doubles per step. Set \(G=M_{j-1}\) for \(j\ge1\). A label \(y_j\in\{0,\ldots,M\}\) displays
   \[
   I(y_j,M)=[\max(0,y_j-3)/M,\ \min(M,y_j+3)/M].
   \]
   At 1 report \([0,1]\). Each later epoch starts with the preceding label; display it until the switch tick, then display the new label including that tick and carry it forward. Every path switches once per epoch by the last tick. Thus a label made at \(B\) can only be used at \(B\le s<4B\), now including its own epoch. Since \(10(e+\ln s)\ge5(j+1)\), \(u\le2L_s\). Length is at most \(\min(1,6/M)\le\min(1,12\sqrt{8L_s/s})\le36w_s\), including all failures.

   Let \(a\) be the smallest power of two at least \(\log_2(2u)\), equivalently the first with \(2^a\ge2u\), and \(A=8192a\). Use a staggered epoch only if \(j\ge1, M\ge4, G\ge u, 4A\le u\). Otherwise count the \(B\) bits exactly, install \(y_j=\lfloor M X/B\rfloor\) for count \(X\) on the last tick, and discard the old label. These exceptions are finite: \(A=O(\ln(2u))\), \(u\to\infty\), and \(G\) grows at least as fast as \(\tfrac12\sqrt{2^{j-1}/u}\). Contiguity of the exceptions is unnecessary.

   For a mean of \(m\) fresh bits the two-sided deviation bound at \(z>0\) is \(2e^{-2mz^2}\): the centered one-bit log mgf has zero value and slope at zero and second derivative a tilted variance at most \(1/4\); integrate twice and apply exponential Markov at \(\pm4z\). An exact label can miss only if \(|X/B-p|>2/M\), with probability at most \(2e^{-8u}\). There are \(2^{u-1}\) indices of level \(u\) even before restricting to exact epochs. All such errors together cost at most \(\sum_{u\ge1}(2/256)^u=1/127\). This uses the grid and spending of research/proofs/watch-windows.md:27–35, with different switch times.

3. **Stagger the old digit, not a correctness certificate.** In a staggered epoch take the largest power of two \(K=2^b\) with \(4AK\le u\). Then \(u<8AK\), \(K\le G\le M\), and \(K\) divides \(G,B\). Split the epoch into \(K\) consecutive slots of length \(B/K\), numbered \(d=0,\ldots,K-1\). Enter waiting with the old numerator \(y\). Its address is \(y\bmod K\), not an extra register. Each slot reserves \(J+1\) setup ticks. A waiting path compares the low \(b\) bits with the public slot number one bit per tick using an equality flag (empty comparison succeeds); pad and on the last setup tick, if equal, enter active mode with just \(x=\lfloor y/K\rfloor\). The low bits are discarded by reinterpreting the word. Until the switch the report remains exactly \(I(Kx+d,G)\). Nonmatching waiting paths keep reporting \(I(y,G)\) and ignore inputs.

   Only an active path performs step 4. Hold its result with \(x\) through any padding. On the slot's final tick erase \(x\), install the result as sole label, report it immediately, and mark done. Done paths ignore all later slots, even if the new low bits would match. At epoch rollover discard the mode, not the new label. Thus even \(y=0,G\), arbitrary wrong predecessors and the last address activate exactly once. At no slot change must a path retain both an unrestricted old and a new label. Compare the partial score scan in research/proofs/square-root-frequency.md:44–58: here the public digit belongs to the live report, and a complete fresh vote sequence runs before that digit ceases to be public. No offset unwrap is based on this report.

4. **Vote sequence and timing.** Start \(k=0\). At layer \(i=1,\ldots,J\), set \(f=M/2^i\), \(r=k/2^{i-1}\) with \(0\le k<2^{i-1}\). Hold \(k\) fixed for \(2^i\) groups of \(i\) votes each, no early exit. Each vote takes \(Af^2\) consecutive fresh bits, with
   \[
   V=2Af,\qquad Z_0=(f\bmod4)(V/4),\qquad Z\leftarrow(Z+X_s)\bmod V.
   \]
   For final \(z=Z/V\) vote for the nearer of \(c_0=r/2,c_1=(r+1)/2\) in distance modulo one after replacing **each** of \(z,c_0,c_1\) by \(\lfloor256v\rfloor/256\); ties to zero. Take AND within a group, OR over groups. Initialize AND to one, OR to zero; include the last vote before folding into OR, reset AND for each new group, and use the final updated OR \(F\) to append the bit \(k\leftarrow k+F2^{i-1}\) after clearing the residue. Reset flags each layer. At the end use
   \[
   y_j=2(\operatorname{clip}_{[M/4,3M/4]}(k)-M/4).
   \]
   This is the raw phase method of research/proofs/deterministic-marginals.md:39–59 with a growing vote precision and a different group budget. Public time fixes the entire schedule. The sample count per active slot is
   \[
   N=AM^2\sum_{i=1}^J i2^{-i}<2AM^2.
   \]
   Setup and one final switch tick cost \(J+2\le2AM^2\); all unallocated ticks ignore inputs. Hence \(K(N+J+2)\le4AKM^2\le uM^2\le B\), including the time of every skipped slot. The vote ends, flag updates and layer resets are within-tick state maps, with their transient states charged below. No input is used twice.

5. **Error with an arbitrary entry history.** Fix \(p\) and condition on the past before the epoch. The entire selected slot is then fixed; the fresh bits there have their ordinary iid law irrespective of the address. At layer entry condition further on the past: the votes are conditionally iid because the layer label is frozen, the blocks disjoint, and the rule ignores current flags. Put \(q=1/4+p/2\) in analysis only. For the vote sample mean \(\bar X\), \(z\equiv f(1/4+\bar X/2)\pmod1\). Circular error beyond \(1/64\) requires \(|\bar X-p|>1/(32f)\), so has probability at most
   \[
   \epsilon=2e^{-A/512}=2e^{-16a}\le 2/(2u)^{16}\le 2^{-15}/u^2.
   \]

   Write \(d_0=\operatorname{dist}(r,2fq)\) on the circle. Rotating \(c_0\) to zero puts the candidates at 0 and 1/2, so for distances \(v,1/2-v\), \(d_0=\min(2v,1-2v)\). The unordered distances are \(d_0/2,1/2-d_0/2\). Above \(7/16\) either choice has error at most \(9/32\); otherwise the gap is at least \(1/16\). An accurate measurement and truncations perturb the gap by at most \(2(1/64+2/256)=3/64\), so each vote then picks the unique nearer candidate. Call a layer bad only in this latter, forced regime if it ultimately picks the farther one.

   If zero is nearer, an all-one group is required for error, costing at most \((2\epsilon)^i\) over the groups. If one is nearer, the first group must fail (cost \(\le i\epsilon\)) and so must all remaining independent groups. The latter cost at most
   \[
   \exp[-(2^i-1)(1-\epsilon)^i]\le e^{-i/2}\le(2/3)^i,
   \]
   since \(\epsilon\le1/4\) and \((3/2)^i\ge i\) (check 1 and 2, then induct). This first-group factor is important: a bound independent of \(u\) on small layers would not pay for a growing watch. Summing both bounds over all layers costs at most \(4\epsilon+6\epsilon=10\epsilon\le1/(124u^2)\) even without prior layer success.

   With no bad layer, the first error is at most \(9/32<7/16\); each subsequent one halves because the preceding frequency is twice the current one. Thus \(\operatorname{dist}(k/M,q)\le9/(16M)<1/4\). A wrap would give distance at least \(1/4\) since \(q\in[1/4,3/4]\). Clipping and inverting the affine transformation give \(|y_j/M-p|\le9/(8M)<3/M\). Endpoints \(p=0,1\) are included. This bounds the new label's risk for any incoming label, not the old label's conditional correctness.

6. **Which errors matter.** For \(t=1\) the entire watch is tick 1. Else let \(2^h\le t<2^{h+1}\), \(v=u_{h-1}=1+\lfloor\log_2 h\rfloor\). Then \(\lceil1+\ln t\rceil\le h+2\le2^{v+1}\) and \(U(t)<2^{h+v+2}\). Every possible visible label has deterministic index between \(h-1\) and \(h+v+1\) inclusive, at most \(v+3\) labels, each of level at least \(v\). The extra possible label relative to research/proofs/watch-windows.md:59–63 pays for immediate switches. Union over this entire deterministic superset, not conditional on visibility or survival. Including all exact epochs gives
   \[
   1/127+(v+3)/(124v^2)\le1/127+4/124=158/3937.
   \]
   An already displayed label may have been computed before the watch. No other prior success event is needed.

7. **All joint configurations.** At one tick, waiting/setup paths use \(O(G+1)\) possibilities and done paths \(O(M+1)\). During a vote only one address can be active. Its old quotient has \(G/K+1\) possibilities including the endpoint. The simultaneous inner alphabet is
   \[
   2^{i-1}\cdot4\cdot 2Af=4AM,
   \]
   for the label, two flags and counter. Post-decoding padding needs at most \((G/K+1)(M+1)\) states. Add the alternatives at that tick; do not average over addresses or multiply the active product by all slots. The digit is public only in active mode. Waiting retains its full address, and done retains no address.

   More explicitly, the incoming bit, phase, equality, vote, truncation fields and carry flags have bounded alphabets. Setup uses public positions and no decoder while dropping the low bits. Counter initialization presets the top two bits; cyclic increment and low-to-high erasure in place cost fewer than \(2V\) possibilities per other payload even with position, because after propagating or clearing \(l\) places the low \(l\) bits are fixed. Save the bounded comparison result before clearing. Erase the residue before appending the high bit of \(k\). For the final clip and shift, the four top-two-bit classes of \(k\) give before doubling: zero, the low \(J-2\) bits, \(M/4\) plus those bits, or \(M/2\). Reinterpret the bits and append zero; no second free label word. Clearing \(x\) at the switch has the same geometric erasure bound and takes place while the slot still names \(d\). The next epoch starts with only the installed label.

   Reports are deterministic state maps. Even to emit the active numerators successively, for \(e=\pm3\) the clock specifies \(c=\lfloor(d+e)/K\rfloor\) and low bits \((d+e)\bmod K\). Shift \(x\) by \(c\) and restore, at most three unit shifts each way. A signed padded quotient below zero gives endpoint 0, at least \(G/K\) gives \(G\), otherwise output the shifted quotient with those public low bits. The extreme classes are detectable by the padded high bits since \(G/K\) is a power of two. No expansion into an independently varying old word. Carry/borrow has fixed low zeros/ones after propagation; bounded padding, shifts and restoration cost \(O(G/K+1)\) jointly with their phase, multiplied by the retained decoder. Ordinary labels use the same method with no removed bits. No output register survives as memory. At the finite exceptional epochs even separate count, previous label, result and both numerators cost only a finite past constant, e.g. \(O((1+B_*)^5)\) for their largest size \(B_*\).

   Consequently the entire staggered tick costs
   \[
   O(G+M+(G/K+1)AM)=O(A M^2/K)=O(B A^2/u^2).
   \]
   Here \(G\ge K\), \(M\ge G\), \(K>u/(8A)\). For \(u\ge3\), \(2^j/u_j^2\) is nondecreasing since levels increase by at most one and \((1+1/u)^2\le2\); \(A\) is nondecreasing too. Hence at \(2^j\le n<2^{j+1}\), **all** earlier costs are bounded by a finite constant plus \(O(2^j A_j^2/u_j^2)\). Since \(L_n\asymp u_j\) by the epoch bounds and \(A_j=O(\ln u_j)\) eventually, this proves the asserted rate and the limit. Neither dilution on a subsequence nor a free temporary register is used.

8. **Controls, failures and credit.** A random destructive slot fails: at \(p=1/2\) a watch beginning at a sufficiently late dyadic start sees the whole epoch; the selector in research/proofs/deterministic-marginals.md:23–37 succeeds with probability at least \(1-4\cdot2^{-B/32}\) and then prints \([0,0]\) in that slot. A predecessor-based offset vote (research/proofs/square-root-frequency.md:30–42,58) relies on a valid entry; just charging the visible suffix leaves aliases uncontrolled. A delayed switch that stores both full labels after leaving the matching slot loses the digit saving in that accounting. None of these failed shortcuts is a universal obstruction.

   Primary checks: matched SHA256 against registration lines 69,73 and checked both editions, statements and proof passages via `read_file` PDF extraction and separately `pdftotext -layout` with page ranges.

   * Wu, Wang and Deng, The Cost of Working Memory in Streaming Mean Estimation, https://arxiv.org/pdf/2610.39540v1 (29 Oct 2026), data/sources/wu.pdf, SHA256 `eda04eff02f1ed3e423630142152a75d2eb8e8e0f97b3eec1db6454648a72bc8`. §2 p.4 (2.1)–(2.3): known horizon, Gaussian observations, public time, persistent state budget, unrestricted within-step computation, terminal loss and baseline protection. Appendix A pp.13–17 (A.3)–(A.5), Lemmas A.2–A.4, (A.8)–(A.11), (A.15)–(A.18): the Bernoulli modular measurement, antipodal recovery, conditional votes, shrinking counter times growing label, halving and terminal conversion are close predecessors. Their four-state flip amplifier differs from the OR of ANDs here. Their p.17 bounded-data reduction uses fresh uniforms; the preset raw-bit version and OR/AND idea are inherited locally. Neither the terminal risk statement nor its fixed schedule supplies the charged, always-visible watch construction; this result does not solve their Gaussian minimax problem.
   * Berg, Ordentlich and Shayevitz, Deterministic Finite-Memory Bias Estimation, COLT 2021, PMLR 134, https://proceedings.mlr.press/v134/berg21a.html, data/sources/berg.pdf, SHA256 `6b1b8d43f0595ade5af487b0c0f573d6d034f3be57cec4e42490e44982bde7ca`. pp.2–3 (1)–(7), Theorem 1 and Corollary 2: predetermined initial state, fixed deterministic time-invariant machine and output, worst-mean limiting time-average squared risk of minimax order \(1/S\), with the lower comparison credited there to Leighton–Rivest. §2 p.5 (8)–(10), pp.8–9 (19)–(29) use stationary class masses, tails and holding times, not a finite joint event. Neither model/risk statement implies the other. Prior comparison record: research/experiments/square-oracle-multiplier-audit.md:276. Graph spread credit follows the dossier's Hughes attribution; the local stochastic proof above is the comparison used, not a new graph exponent or a reliance on an unverified sharp constant.

## Additional checks on the derivation

I checked the two endangered products separately from the main bounding argument.

* At slot \(d\) the arithmetic progression of matching old numerators has exactly \(G/K+\mathbf1_{d=0}\) elements. Even allowing **every** candidate successor on **every** matching predecessor at handoff costs at most this times \(M+1\); the very next slot needs only the projection onto the successor coordinate for these paths. A done path with a later matching digit never re-enters. Counting backwards, a visible label \(j\) must satisfy \(2^j\le U(t)\) and \(4\cdot2^j>t\), hence \(h-1\le j\le\lfloor\log_2 U(t)\rfloor\le h+v+1\), including a last-tick switch.
* Summing by the number of samples remaining after each frequency halving gives the exact telescoping identity \(i/2^i=(i+1)/2^{i-1}-(i+2)/2^i\), hence \(N=A(2M^2-(J+2)M)\). This pays setup and switch even without using the full factor-four slack. At forced layers the direct worst-case group errors are bounded by \(1-(1-\epsilon^i)^{2^i}\) and \([1-(1-\epsilon)^i]^{2^i}\), respectively, from disjoint products rather than the union estimate. Both depend on the selected slot only through fixed fresh block positions.

## Integrator check and boundary

I checked the old label at a nonmatching slot remains whole, while the matching slot identifies its residue and therefore needs only the quotient. At most one address is active per tick. The quotient must disappear before the slot ceases to name the residue. Counting waiting and done additively and active states as (G/K+1) times 4AM respects even histories with a bad old display. Conditional on the epoch entry the slot uses fresh bits. The circular forcing margin 1/16 exceeds the distortion 3/64. The deterministic set of possible visible indices gives 1/127+4/124=158/3937 without conditioning on the switch. For the converse the endpoint distances give state TV below one quarter, leaving common surviving mass above half. Disjoint first misses sum within a watch only; one cheap piece forces a peak, not necessarily at the final endpoint.

Separate deterministic expanding watches, not simultaneous over all starts or optional starts. Astronomical finite fallback. No positive liminf converse.

An uncharged joint word or transition, loss of fresh bits at entry or a failed graph transfer changes the claimed match.
