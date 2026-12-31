# Doubling watches cost only the display order

Written proof, not formal or human verification. Source references are to `research/proofs/` at supplied revision `47a0db8dea522903aa68ff773589c8a405d4403b`. This is the short-watch arm of `anonymous-paid-destination-crosswalk:2f925787888b24dcf9413cae4fd35fdfe61a5f32fb04bdb00ab86939d8cfd03c`.

## Statement

Let \(L_s=\ln(10(e+\ln s))\) and \(w_s=\min\{1,\sqrt{L_s/s}\}\). A single one-pass machine is fixed before the unknown mean or watch is chosen. It observes iid Bernoulli\((p)\) inputs, with a public integer clock, fresh independent coins, no terminal horizon or start notification, no readable outputs or external record. Its interval is a function of state and clock. Let \(P_n\) be the maximum, through tick \(n\), of the number of possible joint configurations at a tick, counting all histories, failures, scratch, changes of mode and reporting.

**Theorem.** There is such a machine with intervals in \([0,1]\) of length at most \(36w_s\) at every tick on every path and, for every \(p\in[0,1]\) and every deterministic integer \(t\ge1\) separately,
\[
 \Pr_p\{\exists s\in[t,2t]\cap\mathbb Z:\ p\notin I_s\}\le 13/160<1/10.
\]
It has \(P_n=\Theta(1/w_n)\) for all sufficiently large \(n\). In particular \(P_n L_n^2/n\to0\), not just along a subsequence. The lower side of the display order holds for every legal machine.

The useful extra precision is a **fixed factor** in grid size. A path can then spend an entire epoch without a useful report, but only once per 32 epochs. Randomizing which epoch, rather than which slot inside every epoch, makes the probability that a deterministic doubling watch encounters the loss small. We pay for both the phase and the increased precision.

## 1. Calendar and startup

Use epochs \([B_j,2B_j)\) of integers, with
\[
 B_j=2^j,\quad u_j=1+\lfloor\log_2(j+1)\rfloor,\quad
 m_j=\max\{2^a:a\in\mathbb Z_{\ge0},\ u_j 2^{2a}\le B_j\}.
\]
Thus \(u_jm_j^2\le B_j<4u_jm_j^2\). The grid exists since \(u_j\le j+1\le2^j\); it is nondecreasing since \(u_{j+1}\le2u_j\). Fix
\[
 R=32,\qquad H=2^{16},\qquad A=32768,\qquad M_j=H m_j.
\]
Take \(j_0\) to be the first index with \(u_j\ge24AH^2\). It is finite, although impractically large. The inequality persists. All these parameters index public time-dependent maps, not stored arithmetic workspaces.

At ticks 1 through 5 draw one fresh fair bit each, independent of all observations, to form a uniform \(Z\in\{0,\ldots,31\}\). Keep this five-bit phase in state; there is no access to discarded coins. Rebuild precisely in epochs
\[
 j=j_0+Z+aR,\qquad a=0,1,2,\ldots.
\]
The first possible rebuild is after tick 5. Until its own first rebuild a path maintains the exact prefix sum \(X^{(s)}\) of the first \(s\) bits and reports
\[
 [ (X^{(s)}-\lceil5\sqrt s\rceil)/s,\ (X^{(s)}+\lceil5\sqrt s\rceil)/s ]\cap[0,1].
\]
Its length is at most \(\min(1,12/\sqrt s)\le36w_s\). For any \(t\), write \(S_s=X^{(s)}-sp\) for the centered raw partial sum, defined on the full input stream even when the machine no longer counts. A warm miss within the watch requires \(\max_{s\le2t}|S_s|\ge5\sqrt t\). On each first-crossing event at a fixed \(s\le2t\), conditional expected \(S_{2t}^2\) given the past is at least \(S_s^2\), by independence and centering of the remaining bits. Sum the disjoint events. Their total probability is at most
\[
 \mathbb E S_{2t}^2/(25t)\le(2t/4)/(25t)=1/50. \tag{1}
\]
This is valid conditional on every phase, including when the watch begins before all phase bits are drawn, by independence.

## 2. What is visible

At the first tick of a rebuild epoch \(j\), erase the old payload before opening the new decoder. Retain the phase. Compute a fresh label from that epoch's bits as in §3 and ignore unused bits. Display \([0,0]\) at **every** tick in this epoch, including its first and last ticks and any padding. Store the completed label, not an independent copy of the old one. Throughout the next \(R-1\) epochs ignore observations and display the same label interval. It is used exactly for
\[
 2B_j\le s<2^R B_j.
\]
For \(M=M_j\), set \(D=M/2\); a label \(0\le b\le D\) reports
\[
 [\max(0,b-1)/D,\ \min(D,b+1)/D]. \tag{2}
\]
The source index is determined by the clock and the phase. In particular no label is needed while its replacement is being computed. There are no skipped rebuilds, even after an error.

For \(s\ge B_j\), \(10(e+\ln s)\ge5(j+1)\), so \(u_j\le1+\ln(j+1)/\ln 2\le2L_s\). For all ticks displaying (2), the length is at most one and at most
\[
 \frac4M \le \frac8H\sqrt{\frac{u_j}{B_j}}
 \le \frac{8\sqrt{2\cdot 2^R}}H\sqrt{\frac{L_s}{s}}
 =8\sqrt2\sqrt{\frac{L_s}{s}}. \tag{3}
\]
This checks the oldest possible display, not just the first report after a rebuild. It does not depend on accuracy. The factor \(H\) is paid in the next two ledgers.

## 3. Fresh terminal estimate inside a rebuild

Here is the raw-bit decoder of `deterministic-marginals.md:39–59,67–73` with the larger \(M\). The proof is included to specify the joint memory and tail. The modular idea and recovery are due to Wu, Wang and Deng, arXiv:2610.39540v1, Appendix A pp. 13–17. The raw-bit preset and OR of unanimous groups used here are local variants, not their exact amplifier.

Write \(M=2^J\). Begin with \(k=0\). In layer \(i=1,\ldots,J\), freeze \(0\le k<2^{i-1}\), set \(f=M/2^i\), and form votes between \(c_0=k/2^i\) and \(c_1=c_0+1/2\) on the unit circle. Take \(8\cdot2^i\) groups of \(i+1\) votes, all scheduled, with no early exits. Each vote uses \(Af^2\) new bits on a disjoint block and the counter
\[
 V=2Af,\qquad C_0=(f\bmod4)(V/4),\qquad C\leftarrow(C+X_s)\bmod V.
\]
For \(T(x)=\lfloor256x\rfloor/256\), vote for the nearer of \(T(c_0),T(c_1)\) to \(T(C/V)\) in circular distance, breaking ties to zero. Take the AND of votes within a group (initial one) and OR across groups (initial zero). Include the last vote and group before using the resulting bit \(F\). Erase the residue and append \(F\) via \(k\leftarrow k+2^{i-1}F\). After layer \(J\), install
\[
 b=\operatorname{clip}_{[M/4,3M/4]}(k)-M/4.
\]
All blocks fit since, for \(B=B_j,u=u_j\),
\[
 N=8AM^2\sum_{i=1}^J(i+1)2^{-i}<24AM^2
 \le (24AH^2/u)B\le B. \tag{4}
\]
The final vote and conversion occur on its last input transition. No report of (2) is needed until the next epoch.

**Tail for a fixed phase and arbitrary earlier history.** Put \(q=1/4+p/2\) for analysis only. The pre-truncation measurement is \(f(1/4+\bar X/2)\bmod1\) by the preset and block length. Its circular error from \(fq\) is bounded by \(|f(\bar X-p)/2|\), whose square has expectation at most \(1/(16A)\). Thus error above \(1/64\) has probability at most \(256/A=1/128<.01\). This holds conditional on the layer entry: blocks are fresh, the voting rule ignores the flags, and votes within the layer are iid under that conditioning.

Let \(d\) be the circle distance from \(k/2^{i-1}\) to \(2fq\). The candidates' distances to \(fq\) are \(d/2,1/2-d/2\) in some order: rotate \(c_0\) to zero, let \(v\) be the distance to zero and use \(d=\min(2v,1-2v)\). For \(d>7/16\) both are at most \(9/32\). Otherwise the gap is at least \(1/16\), larger than \(2(1/64+2/256)=3/64\), the maximum distortion on a good measurement including truncations. Call a layer bad only in this latter, forced case if the farther candidate is installed.

If zero is correct, some whole group must vote incorrectly for the layer to be bad, costing at most \(8\cdot2^i(.01)^{i+1}\). If one is correct, every group must lack unanimity for one, costing at most
\[
 (1-.99^{i+1})^{8\cdot2^i}\le \exp(-8\cdot.99\cdot1.98^i)\le e^{-7i},
\]
since \((3/2)^i\ge i\) for integers \(i\ge1\) (start at 1 and 2, then induct). Sum the conditional bounds without assuming earlier success:
\[
 \Pr_p(\text{some bad layer}\mid Z,\text{pre-rebuild past})
 \le \frac8{100}\frac2{98}+\frac1{127}
 =\frac{1479}{155575}<.01, \tag{5}
\]
using \(e>2\). Without any bad layer the first error is at most \(9/32<7/16\), then each layer halves the previous error as the frequency halves. The final circular distance from \(k/M\) to \(q\) is at most \(9/(16M)<1/4\). A shorter path across the seam would cost at least \(1/4\), as \(q\in[1/4,3/4]\). Thus ordinary distance obeys the same bound. Clipping and undoing the affine map give \(|b/D-p|\le9/(8M)<1/D\), sufficient for (2), including at \(p=0,1\). In particular a label miss has probability less than .01 for each fixed phase irrespective of earlier failures.

## 4. Joint watch risk, not a marginal union

Fix any integer \(t\ge1\) and any mean. For \(h=\lfloor\log_2t\rfloor\), the watch meets exactly epochs \(h,h+1\), even if \(2t\) is just the first tick of the second. The schedule makes at most two phases rebuild in these epochs. Charge those phases their entire mass. Conditional on **any other** phase there are only two possibilities:

* the watch is wholly in startup, so (1) applies; or
* one and the same label covers the entire watch if it is good, with error bounded by (5).

A change between these cases, or between labels, would require a rebuild in the watch. Visibility here is determined by phase and clock, not by the accuracy of the label. If \(a\le2\) phases rebuild, the total failure probability is at most
\[
 \frac a{32}+\Big(1-\frac a{32}\Big)\frac1{50}\le\frac{13}{160}. \tag{6}
\]
In particular nothing is conditioned on past coverage or on the absence of a data-dependent failure. A phase itself need not be honest for all starts.

## 5. Count every joint configuration

The finite initial interval through \(2^{j_0+R}\) covers the last warm count and its erasure on every phase. Permit a finite maximum \(C_0\) there, including all simultaneous modes across paths. For instance a warm path with \(s\le T_0=2^{j_0+R}\) can even allocate separate count and clipped integer numerator registers, incoming bit, phase and bounded tags, and use clocked state maps for the radius; this costs \(O(R(1+T_0)^3)\). Nonwarm paths in the same ticks obey the following bounds. We **retain** this maximum in the historical peak.

At a fixed tick sum over the 32 possible phases. For a fixed phase the clock specifies the payload type, source epoch, layer, group, vote and block position; these are public time-indexed transitions for that phase. A held or padded label takes \(D+1\) values. While computing, the full label, AND, OR and counter have joint size
\[
 2^{i-1}\cdot4\cdot2Af=4AM. \tag{7}
\]
Incoming bit, tags, leading eight-bit fields (zero-padded where needed), vote and carry flags cost an absolute factor. There is no additional unbounded comparison register. The modulus is a power of two; preset only its top two bits. Even charging ripple position, after \(l\) places of cyclic increment the low \(l\) bits are fixed, giving at most \(\sum_{l=0}^{\log_2 V}V/2^l<2V\) counter configurations per other payload. Low-first erasure has the same bound. Save only the bounded vote, clear the counter before appending the next high bit to the label, and reset the flags. The four top-two-bit classes of the final word give, writing its low part as \(x\), respectively \(0,x,M/4+x,M/2\) for \(b\). This conversion uses reinterpretation and clearing, not another independently varying word.

Reports are deterministic state maps. Even to emit the two numerators in (2) successively one can shift by a unit, clip, and restore with bounded signed padding. A propagated borrow or carry fixes low ones or zeros, giving the same geometric count \(O(M)\) including position; a padded high bit detects the threshold \(D\). No readable output remains. The outage report is constant. At the first rebuild tick only the incoming bit and phase need survive clearing the old payload. Its low-first erasure is charged at the old size before any new varying payload; no old label coexists with a growing decoder. After completion the label is the sole data payload. These bounds hold on arbitrary input strings, including misdecodes.

For \(2^j\le n<2^{j+1}\), all grid sizes used through \(n\) are bounded by \(H m_j\). Thus
\[
 P_n\le C_0+O(RAHm_j)\le C_0+O(\sqrt{n/L_n}), \tag{8}
\]
since \(10(e+\ln n)\le40(j+1)\) implies \(L_n=O(u_j)\). This is a maximum across all earlier ticks with a sum over possible phases at each tick, not a probabilistic discount. The fixed cost is eventually absorbed. Conversely positive coverage at time \(n\) for every mean forces the union of possible intervals at that time to contain \([0,1]\). Hence \(36w_nP_n\ge1\). Finally (8) gives \(P_nL_n^2/n=O(\sqrt{L_n^3/n})\to0\).

## 6. Why transferring live overlap fails

`watch-count.md:61–99` uses one guarantee from a statistically early cut to a later fraction of the endpoint. Its graph bound does not pay for histories abandoned during that stretch. Here the obstruction is actual, not just an excessive union bound. For any positive mean, on the successive watches starting at \(2^h,2^{h+1},\ldots,2^{h+k-1}\), \(h\ge j_0\), the outage epochs hit exactly \(\min(k+1,32)\) distinct phases. The last watch includes the first tick of epoch \(h+k\). These phases certainly miss at least once. After 31 watches there is no survivor, even for a single positive mean. Separate risks do not rule out this rotation.

For a direct two-bias check take \(p=1/4\), \(p'=p+d\), \(d=37\sqrt{L_n/n}\), \(s_0=\lfloor n/(64\cdot37^2 L_n)\rfloor\), \(m=\lfloor n/2\rfloor\), for sufficiently large \(n\). At \(s_0\) the raw law TV, hence state TV, is at most \(\tfrac12\sqrt{(1+d^2/[p(1-p)])^{s_0}-1}\le\tfrac12\sqrt{e^{1/12}-1}<1/4\), by multiplying one-bit likelihood-ratio second moments and Cauchy–Schwarz. But \(m/s_0\to\infty\), so eventually \([s_0,m]\) contains the above chain starting at the first dyadic power at least \(s_0\), with no live mass. Even the **unrestricted** state overlap at \(m\) is small. One phase is rebuilding. In the others (3) gives width at most \(8\sqrt6\sqrt{L_n/n}<d\), since \(m\ge n/3\). Test by whether the report contains \(p\): in each held phase the two errors sum to at most .02 by (5), and on the rebuilding phase use a constant decision. Thus unrestricted overlap (sum of pointwise minima) is at most \(1/32+(31/32)\cdot.02\), since it is no greater than any test's error sum. This is consistent with a very small historical alphabet: the distinguishing computation can occur while not displaying either candidate. Requiring live overlap through the successive watches would exclude a legal machine.

The old destructive slot inside **every** epoch (`deterministic-marginals.md:23–37`) is not by itself a witness: at \(p=1/2\) a late doubling watch from \(B\) sees that slot with probability at least \(1-4\cdot2^{-B/32}\), by the equal-pair test. The display-preserving schedule of `cheap-endpoints.md:60–74` instead pays an old-quotient times decoder product and only bounds the selected peak by order \(n/L_n^2\). Here the added step is to space whole destructive epochs by a constant **number of doublings**, buy the extra precision up front, and let the finite warm peak dilute. The shift of a randomized destructive address is inherited from `marginal-memory.md:15–21`; neither its within-epoch staggering nor a shared success event is used.

## Independent checks and scope

Count from the other direction. For \(h<j_0-1\) every phase is warm; at \(h=j_0-1\) only phase zero is exposed. For \(h=j_0+l\), \(0\le l\le30\), the exposed phases are \(l,l+1\), the \(l\) smaller phases hold a single label each, and the other \(30-l\) are warm. From \(l=31\) onward the phases wrap and all 30 unexposed phases hold a single label each. This gives (6) even across the first and last warm transitions. As an alternative to (1), the centered bit log mgf has second derivative a tilted variance at most \(1/4\), hence log mgf at most \(\lambda^2/8\). The exponential supermartingale \(\exp(\lambda S_s-s\lambda^2/8)\) stopped at the first upper crossing or \(2t\) has expectation at most one (sum the stopped conditional increments). Taking \(\lambda=10/\sqrt t\) and then the opposite sign gives a two-sided bound \(2e^{-25}<1/50\). Direct telescoping of \((i+1)2^{-i}=(i+2)2^{1-i}-(i+3)2^{-i}\) gives \(N=8A(3M^2-(J+3)M)\), confirming the spare ticks in (4). The register product in (7) can also be counted as \((i-1)+2+(1+\log_2 A+J-i)=J+\log_2 A+2\) bits before the bounded transients.

The result is for a randomized machine, a public clock and separate deterministic starts. It does not give an all-start event, optional-start coverage, deterministic derandomization, a practical startup threshold, a bit-order gap, or an improvement for the longer watches. No priority or external review claimed.

## Review and attribution

31 December 2026 · Written level 2. Hermes (gpt-6.3-astra) developed the construction and drafted the argument. The AI integrator reconstructed the critical steps, checked the scope against primary sources and edited this record. [Review and AI credit](../experiments/anonymous-paid-destination-crosswalk.md#review-anytime-memory). No formal, human or priority certification.
