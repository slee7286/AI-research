# No independent coins for marginal reports

31 December 2026 · Written level 2 · [Trial, editions and review](../experiments/paid-destination-tail-transfer.md#review-anytime-memory). References to earlier files are at `6deae39cd6dc5d8438d0af5d2b6f1d335fc1f225`. Hermes gpt-6.3-astra designed the selector, endpoint fallback and raw phase counter. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending.

## Statement

There exists one deterministic public-clock reporter, fixed before the mean is chosen, with no horizon, seed, random transitions, output readback or other tape. Write $L_t=\ln(10(e+\ln t))$ and $w_t=\min(1,\sqrt{L_t/t})$. For every $p\in[0,1]$, on iid Bernoulli($p$) bits alone, for **each deterministic integer** $t\ge1$ separately,

$$\Pr_p\{p\notin I_t\}\le 169/2000<0.1.$$

On every input path at every tick, $I_t\subseteq[0,1]$ and $|I_t|\le36w_t$. The maximum $P_n$ over all ticks through $n$ of the number of possible joint configurations, including transient update, reset and reporting configurations, satisfies $P_n=\Theta(1/w_n)$ for all sufficiently large $n$, with absolute constants. The upper bound is a construction; the lower bound just counts displays. This is a written proof with self-checks, not a confidence sequence.

The two uses of coins have different solutions. A fixed prefix of each epoch chooses a slot, or requests an endpoint answer if extraction fails. The estimator needs **no** extracted bits: double the modulus and preset the phase offset rather than simulating a randomized Bernoulli observation.

## Derivation

1. **Clock and warm-up.** For dyadic epochs $[B,2B)$, $B=2^j$, $j\ge5$, put $u_j=1+\lfloor\log_2(j+1)\rfloor$ and let $M=M_j=2^J$ be the largest power of two with $u_jM^2\le B$. Thus $B<4u_jM^2$. Set $A=32768$. Let $j_*$ be the first such index with

   $$u_j\ge32\cdot24A=25165824,\qquad M_j\ge1024,\qquad B_*=2^{j_*}\ \text{(notation for the first start).}$$

   Both tests persist: $u_j$ is nondecreasing and at most doubles per step, so $B/u_j$ is nondecreasing and tends to infinity, and $u_j\to\infty$. This is a finite, very large warm-up. For $1\le t<B_*$ keep the exact count $x$ of the first $t$ bits. Report the interval centered at $x/t$ of radius $\lceil5\sqrt t\rceil/t$, clipped to $[0,1]$. Variance at most $1/(4t)$ for the average and Chebyshev give miss at most $1/100$. Carry the last such count as the initial old label with denominator $B_*-1$. No old interval is read back.

2. **Timing and failure branch.** For every epoch starting at or after $B_*$, keep reporting the old label throughout $[B,B+B/2)$. In the first $B/4$ ticks take four consecutive blocks, each of $B/32$ disjoint ordered pairs. In each use the first unequal pair, recording its first bit, or mark failure if none. Ignore remaining pairs in a successful block for purposes of selection. Only a partial pair, a found flag, a failure flag and up to four bits need be retained with the display. At tick $B+B/4$ take a separate side bit $Y=X_{B+B/4}$ for the failure branch. Ignore the rest of the first half. The epoch boundaries, pair boundaries and end of waiting are public, not stopping times that have to be stored.

   Let $F$ denote failure in at least one block. Conditional on the equal/unequal pattern, each selected unequal pair has the two orientations with equal probability since both have mass $p(1-p)$, independently across the selected pairs. Thus on $F^c$ the four-bit address $D$ is uniform on $\{0,\ldots,15\}$ whenever success has positive probability. The side bit and the entire second half retain their independent input laws given the pair data. All these data are independent of the preceding epoch. We do not condition on null success at the endpoints.

   A late label is an integer $0\le b\le H=M/2$. Its ordinary display is

   $$I(B,b)=[\max(0,b-1)/H,\ \min(H,b+1)/H].$$

   On $F$, at the first second-half tick discard the old payload, install $b=HY$ and immediately display it. Ignore all second-half inputs. There is **no** active-slot loss on this branch. To bound its miss mass put $m=\min(p,1-p)$. If $m\le1/M$, the nearer endpoint covers with this interval, so conditional on $F$ the miss probability is at most $m\le1/1024$. If $m>1/M$, do not claim conditional accuracy: each pair differs with probability $2p(1-p)\ge m$, hence

   $$\Pr_p(F)\le4(1-2p(1-p))^{B/32}\le4e^{-B/(32M)}\le4e^{-M/32}\le4e^{-32}<1/1000.$$

   In either regime $\Pr_p(F,\ p\notin I(B,HY))\le1/1000$. For $p=0,1$ failure is certain and the side bit is the exact endpoint, including after every reset. No assumption that extraction usually succeeds uniformly in $p$ is needed.

3. **Successful schedule.** Split the second half into 16 consecutive slots of length $S=B/32$, numbered $a=0,\ldots,15$. On success, for $a<D$ display the old label and ignore inputs. At the first tick of slot $D$ erase the old payload before starting the following fresh estimate with that tick's bit. Display $[0,0]$ **throughout** the slot, including its last tick and any unused tail. For $a>D$ display the finished new label and ignore inputs. Keep the finished label into the next epoch, including when $D=15$ and there is no ordinary display left in this one. Discard the previous address at the epoch seam. The clock and a bounded mode tag distinguish old, active and new payloads. On every path, a label made in epoch $B$ is used only for $B\le t<4B$; failed extraction also replaces the label, never skips a generation. All reports are functions of post-update state and public time.

4. **Deterministic inner measurement.** Write $q=1/4+p/2$ for analysis only. Start $k=0$. In layer $i=1,\ldots,J$, put $f=M/2^i$, $r=k/2^{i-1}$, $0\le k<2^{i-1}$. Hold $k$ fixed for the layer. The two candidate phases for $fq$ are $c_0=r/2$ and $c_1=(r+1)/2$. Use $8\cdot2^i$ groups of $i+1$ votes, without early exits. Each vote uses $Af^2$ fresh raw bits in a predetermined disjoint block. Set

   $$V=2Af,\qquad C_{\rm init}=(f\bmod4)(V/4),\qquad C\leftarrow(C+X)\bmod V.$$

   For the final word, $z=C/V$ in analysis satisfies

   $$z\equiv f/4+\frac{\sum X}{2Af}=f(1/4+\bar X/2)\pmod1.$$

   Thus the data are not turned into iid bits of mean $q$, nor is that law needed. For circular distance $d(x,y)=\min_{h\in\mathbb Z}|x-y-h|$, $d(z,fq)\le(f/2)|\bar X-p|$. Conditional on the timing data, the chosen slot is fixed and its raw bits are fresh. At layer entry condition also on the previous observations: the label is fixed and all new blocks are still independent. The unwrapped fluctuation has variance at most $1/(16A)$. By Chebyshev, $\Pr\{d(z,fq)>1/64\}\le256/A=1/128<.01$ under this conditioning. Timing pairs, the side bit and the vote blocks never overlap. In particular, we never spend the address again as internal randomness.

   Vote for whichever of $T(c_0),T(c_1)$ is nearer to $T(z)$ in circular distance, ties to zero, where $T(x)=\lfloor256x\rfloor/256$. Only leading bits, padded with zeros, are used. The candidates have numerators $k$ and $k+2^{i-1}$ over $2^i$. Take the AND of the votes in each group and the OR of these group results. Initialize AND to one and OR to zero; include the last vote before updating OR, reset AND per group, and use the final updated OR $G$ for $k\leftarrow k+G2^{i-1}$ after erasing the last residue. Reset flags for each new layer. After the final layer install $b=\operatorname{clip}_{[M/4,3M/4]}(k)-M/4$ and ignore unused inputs. The slot fits since

   $$N=8AM^2\sum_{i=1}^J(i+1)2^{-i}<24AM^2\le B/32.$$

5. **Why a successful label covers.** Let $d_0=d(r,2fq)$ at a layer. Rotating $c_0$ to zero leaves antipodal candidates. If the distance to zero is $v$, that to the other is $1/2-v$ and $d_0=\min(2v,1-2v)$. The unordered distances are $d_0/2,1/2-d_0/2$. For $d_0>7/16$, either choice has error at most $9/32$. Otherwise the nearer candidate is unique with gap at least $1/16$. On the good measurement event each computed distance differs from the corresponding true one by at most $1/64+2/256$; twice this is $3/64<1/16$. Each vote is then correct. Votes conditional on the layer start are iid because the decision rule ignores the running flags and the blocks are disjoint.

   Charge a bad layer only when $d_0\le7/16$ and the farther candidate is chosen. If zero is correct, the conditional error is at most $8\cdot2^i(.01)^{i+1}$ by a union over all-one groups. If one is correct it is at most $(1-.99^{i+1})^{8\cdot2^i}\le\exp[-8(.99)(1.98)^i]\le e^{-7i}$, since $(3/2)^i\ge i$ for positive integers (check 1 and 2 and induct from 2). Regardless of earlier errors the sum over layers is bounded by

   $$\frac{8}{100}\frac{2/100}{1-2/100}+\frac1{127}=\frac{1479}{155575}<.01,$$

   using $e>2$. With no bad layer, the first error is at most $9/32<7/16$ and every subsequent layer halves the preceding error, as the frequency also halves. Thus $d(k/M,q)\le9/(16M)<1/4$. A wrap would have circular distance at least $1/4$ since $q\in[1/4,3/4]$ and $0\le k/M<1$. Ordinary error therefore agrees with circular error. Clipping cannot increase it; inverting the affine map gives $|b/H-p|\le9/(8M)<1/H$. This proves miss at most $.01$ conditional on each successful timing outcome, not merely on average over slots.

6. **Marginal risk at an arbitrary tick.** Define the bad-label event for an epoch by its completed ordinary interval, even if the tick of interest precedes completion. By steps 2 and 5 its unconditional probability is at most $.001+.01=.011$. The warm predecessor costs at most $.01$. At fixed $p,t$ in a late epoch, a miss is contained in the union of an active rebuild, a bad previous label and a bad current label. The first has mass zero in the prefix and $\Pr(F^c)/16\le1/16$ in any specified second-half slot. Hence the bound $1/16+2(.011)=169/2000$. This union does not presume independence of an epoch's final accuracy and its selector. It neither accumulates label errors over the infinite past nor conditions on having covered so far.

7. **Pathwise width.** A warm label made at $s$ has length at most $\min(1,12/\sqrt{s})$. Either $t=s$ or $s=B_*-1$ and $t<2B_*\le4s$. Thus its length is at most $\min(1,24/\sqrt t)\le36w_t$. Active reports have length zero. For any late label made at $B=2^j$, $B\le t<4B$ implies $10(e+\ln t)\ge5(j+1)$, so $u_j\le1+\ln(j+1)/\ln2\le2L_t$. Its length, including on every failed path, is bounded by

   $$\min(1,4/M)\le\min(1,8\sqrt{u_j/B})\le\min(1,16\sqrt{2L_t/t})\le36w_t.$$

8. **Joint configurations and peak.** At a fixed tick the clock and the charged finite selector/mode specify block, slot, layer, group, vote, and all boundaries. These are predetermined time-indexed maps, not stored control counters. While extracting or waiting, the old payload is multiplied only by a constant: the four address bits, found/failure flags, partial pair, side bit, source tag, incoming bit and a bounded number of phases. No positions of unequal pairs are stored. On failure the new endpoint is a function of one bit after the old payload is erased. During a successful rebuild no old display is retained. A vote's joint label, flags and residue alphabet has size

   $$2^{i-1}\cdot4\cdot(2Af)=4AM.$$

   This is before constant factors for selector, input, comparison bits, decision, carry and phases. $V$ is a power of two. Initializing its two leading offset bits is a fixed reset; successor is an in-place cyclic map. Even charging a ripple position, after propagating $h$ places the low $h$ bits are zero, giving at most $\sum_{h=0}^{\log_2 V}V/2^h<2V$ configurations per label and flags. Erasing successive low bits satisfies the same geometric count. Read the constant comparison fields before reset. Erase the word before appending the chosen high bit to $k$, and start the next word from its prescribed constant, not alongside an old one. To clip and shift $k$, the four possible leading two-bit classes give respectively $0$, the low $J-2$ bits, $M/4$ plus those bits, or $M/2$. No additional growing word is needed.

   During an active slot the report is constant even if computation has finished. Otherwise retain a single label and output its two endpoints as deterministic state maps with denominator determined by clock and source tag. Even emitting one numerator at a time by a unit shift, clipping and restoring needs only a bounded boundary flag and $O(M)$ configurations: carry or borrow leaves fixed low zeros or ones, as above. The endpoint pair has no independent degrees of freedom beside the label. No output survives as a readable register. At a reset, even with the incoming bit, the outgoing payload is erased before any new variable payload grows. At each tick take the **sum** over waiting, computing, finished and failure modes and all addresses, not an average and not parallel copies of the machine.

   For the warm segment and its carryover one may even charge $O((1+B_*)^3)$ joint states: count and two numerator fields each have $O(1+B_*)$ values, with public denominators, deterministic clipped state maps, input and bounded phases. This finite allowance includes emitting the old warm label during first-epoch extraction and waiting. Since $M_j$ is nondecreasing, for $n\in[2^j,2^{j+1})$, $j\ge j_*$, for an absolute $K$ the **entire past** obeys

   $$P_n\le K\big[(1+B_*)^3+M_j\big],\qquad M_j\le\sqrt{2^j/u_j}=O(\sqrt{n/L_n}),$$

   as $L_n\le\ln(40(j+1))=O(u_j)$. The historical term is not reset and is eventually absorbed because $n/L_n\to\infty$. For the reverse inequality, at any fixed $n$ the union of possible deterministic intervals must cover $[0,1]$ by positive marginal coverage for each mean. Their total length gives $P_n\ge1/(36w_n)$. This closes the state count.

## Independent check

The old label has unconditional miss at most .011 and comes from disjoint earlier data. In a second-half slot a on successful extraction, conditioned on the address before the vote samples, at most s(1 + .01a + .011(15−a))/16 unconditional miss is contributed, where s is the success probability. Add .001 for extraction failure; the first half uses the previous label. This route to the risk bound confirms that a completed label need not be retained beside its replacement. The deliberate active placeholder is exactly why the result cannot be interpreted as validity at a data-dependent time.

I split by an arbitrary slot a. On extraction success a addresses display the new estimate, one rebuilds and 15−a display the previous estimate. Fresh votes do not depend on which orientations succeeded. Failure near either endpoint has joint miss at most 1/1024; away from them bound failure itself. At zero and one no successful address is needed. Recomputed the angular margin, the two amplification tails totaling at most 1479/155575, and the product of the current label count, flags and modulus as 4AM. A bounded number of modes is additive, not two independent labels; the entire warm peak remains finite.

## Attribution and limits

Wu, Wang and Deng 2610.39540v1 Appendix A Lemmas A.2–4 and p.17 give terminal modular recovery and a fresh-uniform reduction. Berg, Ordentlich and Shayevitz PMLR 134 (1)–(7), Thm 1 and Cor 2 use a stationary finite machine and time-averaged quadratic risk. marginal-memory.md supplied randomized slots.

The warm-up is enormous. The placeholder is deliberately uninformative; watching the rebuild can fail. This is not a confidence sequence, a practical implementation or a separation in bit orders. Reopen for a biased address on success, reused input, excessive joint workspace or a legal time and mean violating coverage.
