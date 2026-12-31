# Display-size peaks at prescribed sparse times for growing watches

31 December 2026 · [Registered test, independent review and AI credit](../experiments/paid-square-structural-preflight.md#review-anytime-memory) · Source 34edab37c633490370279ffe4e0c5c514c835995. Written level 2 for the scoped statements below. No formal, priority or human clearance.

Let \(L_s=\ln(10(e+\ln s))\), \(w_s=\min(1,\sqrt{L_s/s})\), \(U(t)=t\lceil L_t^{1/10}\rceil\). A single public-clock machine reads IID Bernoulli\((p)\) bits, with fresh independent coins. It gets no horizon, notification, output readback or other record. The interval is a function of the state and time, of length at most \(36w_s\) on every path. For each \(p\in[0,1]\) and each deterministic integer \(t\ge1\), separately, require
\[
  \Pr_p\{p\in I_s\text{ for every integer }t\le s\le U(t)\}\ge 9/10.
\]
Write \(P_n\) for the largest number of possible joint configurations at a tick through \(n\), including failures, scratch and reporting. We use the same public time-indexed transition convention as in `growing-watches.md`: the schedule and the maps indexed by the public clock are fixed, not mutable advice or uncharged counters.

**Theorem.** Fix a sufficiently large integer \(N_1\) and set \(N_{i+1}=N_i^{64}\). There is one such machine with
\[
             P_{N_i}=\Theta(\sqrt{N_i/L_{N_i}})\qquad (i\to\infty).
\]
In particular \(\liminf_n P_n/\sqrt n=0\). The endpoint order is best possible: at any tick \(n\), the union of the possible reports must contain every \(p\), by the guarantee starting at \(n\). Hence \(36w_n P_n\ge1\). The construction does not have a uniform square-root upper bound. The separation is between a sharp sparse order and a limsup lower bound, not between bit orders.

**Idea.** Before a cheap date \(N\), stop increasing the precision of new estimates once their grid is fine enough even for \(2N\). Two issues prevent simply freezing grid size. Many source dates would each cost a copy of that grid, and a fixed probability of error per source would exceed the slack in the outage budget. We forget dates exactly when the corresponding paths cannot be scheduled again before a reset. We spend the growing sample supply on reliability instead of further precision. A second count, started strictly *after* the cheap date, pays for a valid restart even for observers who straddle the switch.

## 1. Calendar, including what happens after the endpoint

Use \(r=17/16,\ h=\ln r,\ B_j=\lceil r^j\rceil,\ D(s)=\ln L_s+\ln5\). Epoch \(j\) has ticks \([B_j,B_{j+1})\). A stage with target \(N=N_i\) has a run of active epochs from a specified late epoch through tick \(2N\) inclusive. Truncate the last epoch there. The first activation is a sufficiently late fixed epoch, chosen below, and each subsequent activation is the first \(B_j\ge(2N_{i-1})^2\). No selections are made in the gaps. The calendar is infinite and fixed; the observer supplies none of these dates.

Initially every path is warm, with an exact count from tick 1. At ticks \(N+1,\ldots,2N\), **in parallel with all operations and reports of the old stage**, start and maintain a count of all bits since \(N\) exclusive. At tick \(2N+1\) discard the old stage, add the incoming bit to this count and use it as the new warm count on every path. No other old state is required. A warm path with anchor \(d=0\) initially or \(d=N\) after this reset uses the count on \((d,s]\) until its first selection. At every visible warm tick \(m=s-d\ge s/2\). Report the empirical mean with radius \(\min(m,\lfloor18m w_s\rfloor)/m\), clipped to \([0,1]\). If the radius is not one it is at least \(17w_s\), since then \(m w_s\ge1\).

In each active run use oldest-first selection as in `growing-watches.md`, §1. Select an unconditional mass \(q_j\) of paths, independent of the data, with
\[
       h/D(B_j)\le q_j\le h/D(B_j)+2\cdot 2^{-j}.                 \tag{1}
\]
Warm paths are oldest; other paths are ordered by the date of their last selection. Starting afresh with warm mass one, round the target up in units \(2^{-j}\), take whole cohorts in order, then round up the required fraction of the one split cohort in those units. Each rounding adds at most \(2^{-j}\) to selected mass. Recur using the actual masses. These deterministic thresholds are part of the time-indexed maps. Compare \(j\) fresh fair bits to a split threshold in the last \(j\) ticks preceding \(B_j\), with a bounded comparison flag. Thresholds zero and one are deterministic. Allow this padding before activation as well. Neither the comparison nor selection uses the observations, even on warm paths.

Selected paths erase their old payload at the first tick, produce \([0,0]\) for the whole selected epoch, and compute a new label from fresh bits of the epoch. This includes both boundary ticks and unused padding. No result need be computed in a final epoch whose label would never be displayed. Other paths continue their warm report or hold their label. A selection for the next epoch does not yet change the visible report.

For an interval \([l,b]\) of active epochs within one run, the probability of no selection there is
\[
                   (1-\textstyle\sum_{j=l}^b q_j)_+.             \tag{2}
\]
Indeed, paths untouched since \(l\) precede every path already touched since \(l\). Each epoch removes as much of the remaining untouched mass as possible. In particular, if a label from \(j\) is still held at \(v\) in epoch \(b\), then \(\sum_{i=j+1}^b q_i<1\); hence \((b-j)h<D(v)\) by (1). Since \(v<r^{b+1}\),
\[
             r^j L_v/v>1/(5r)>1/6.                              \tag{3}
\]
These are pathwise scheduling statements where needed: every realized finite fair-bit history has positive probability. From an activation at \(B\) warm paths disappear by \(B^2\) for large \(B\) if the run lasts that long, because the selections through that tick sum to at least \((\ln B-O(1))/D(B^2)>1\). The specified spacings provide this time.

## 2. When the date can be erased

Put \(H=2^{40}\), \(T=H N/L_N\), let \(a\) be the first index with \(B_a\ge T\), and let \(z\) be the epoch of \(2N\). For sufficiently large targets the run starts well before \(a\) and \(B_a<N\). Use the ordinary, dated decoder below for selections before \(a\). For \(a\le j\le z\) use a single grid, independent of \(j\), with
\[
              M=2^J\text{ the least power of two }\ge\sqrt{2N/L_N}.
\]
On this last segment \(D(B_j)=D(N)+o(1)\) uniformly: \(|\ln B_j-\ln N|=O(\ln L_N)\), while \(\ln N\) grows faster. There are at most \(\ln(2N/T)/h+2\) epochs. Therefore
\[
 D(N)\sum_{j=a}^z q_j\le \ln L_N +\ln(2/H)+2h+o(1)<D(N).       \tag{4}
\]
The uniform error per epoch in \(q_j\) is \(o(D(N)^{-2})\) and there are \(O(D(N))\) epochs. By (2) and oldest-first service, **no path selected in this segment is selected twice there**. In fact positive untouched mass remains even after the last step. Thus after each computation its date is unnecessary: the entire future through the reset consists of holding the common-grid label, ignoring further selections and participating in the same post-\(N\) count as all other paths. During its own outage a separate mode still distinguishes it from previously installed labels. Unselected dated paths retain their dates. One may analyze a notional fully dated calendar, but the actual transition on every merged state is identical. No schedule is computed from data or from the number of paths that happened to succeed.

## 3. One grid, summable errors

Here are the decoder details, including the cost of the extra reliability. The circular recovery and last-incorrect-layer argument are due to Wu, Wang and Deng, arXiv:2610.39540v1, Appendix A, especially (A.3)–(A.5), (A.8)–(A.10) and Lemma A.4. Use the raw-bit preset, truncation and OR of unanimous groups of `doubling-watches.md`, §3, with the following time-dependent boost.

Set \(A=2^{14}\). To decode on any dyadic size \(M=2^J\ge4\) with boost \(b\ge0\), start at \(k=0\). In layer \(i=1,\ldots,J\), let \(f=M/2^i,\ l=i+b\), freeze \(k<2^{i-1}\), and compare \(k/2^i\) and \(k/2^i+1/2\) on the unit circle. Each vote uses \(Af^2\) disjoint fresh bits. Count ones modulo \(V=2Af\) with preset \((f\bmod4)V/4\). The final residue divided by \(V\) equals \(f(1/4+\bar X/2)\bmod1\). Round this measurement and both candidates down to eight binary places, choose the nearer in circular distance, and break ties to zero. Take \(8\cdot2^l\) groups of \(l+1\) votes, AND within a group and OR across groups; use the last vote and group too. Clear the residue and append the resulting bit \(F\) by \(k\gets k+2^{i-1}F\). There is no early exit. Finally return
\[
         R=2\operatorname{clip}_{[1/4,3/4]}(k/M)-1/2
\]
on denominator \(M/2\).

For \(\theta=1/4+p/2\), the measurement misses \(f\theta\) by more than \(1/64\) on the circle with probability at most \(2e^{-A/512}<.01\), by the Bernoulli bound at \(1/(32f)\). The bound \(2\exp(-2mz^2)\) for a mean error above \(z\) on \(m\) bits follows by bounding the centered log mgf's second derivative by \(1/4\) (a tilted bit variance), integrating twice and using the two signs of \(4z\). It holds at both endpoint biases.

If the previous circular error against \(2f\theta\) was \(d\), the two true distances are \(d/2,1/2-d/2\), by rotation and doubling. For \(d>7/16\) both are at most \(9/32\). Otherwise their gap is at least \(1/16>2(1/64+2/256)\); a good measurement selects the nearer. Call the layer bad only in this latter forced case when it installs the farther candidate. Conditional on the layer entrance, the votes are IID and unaffected by the two group flags. For correct zero use a union bound over all-one groups; for correct one bound the probability of no all-one group. Thus the bad-layer probability is at most
\[
      e_l=8\cdot2^l(.01)^{l+1}+e^{-7l}\le2\cdot50^{-l},           \tag{5}
\]
since \(8\cdot2^l(.99)^{l+1}\ge7l\) for \(l\ge1\). On no bad layer the first layer reduces error to at most \(9/32\), and subsequent layers halve it, giving \(9/(16M)<1/4\). A wrap to \(\theta\in[1/4,3/4]\) would cost at least \(1/4\); hence \(|R-p|\le9/(8M)<2/M\).

For the segment in §2, put \(j=a+d,\ g=\lfloor d/32\rfloor,\ b=4+g\). Display \(R\pm 2/M\) clipped to \([0,1]\) throughout its holding time. Its width is at most \(4/M\le4w_{2N}\le36w_s\) there, since \(w_s\) is nonincreasing (differentiate \(L_s/s\)). Its error probabilities, indexed by the *unrecorded* birth dates, have sum at most
\[
       \sum_{d\ge0}\sum_{i\ge1} e_{i+4+\lfloor d/32\rfloor}
       \le64\,50^{-5}/(1-1/50)^2<1/1000.                        \tag{6}
\]
The exact sample count is
\[
  8AM^2 2^b\sum_{i=1}^J(i+b+1)2^{-i}<8AM^2 2^b(b+3).          \tag{7}
\]
Here \(M^2<8N/L_N\), \(2^b(b+3)\le16\cdot7\cdot4^g\), and \(B_{a+d}\ge (T/2)r^d\ge (T/2)4^g\) since \(r^{32}>4\). Thus (7) costs at most \((7/32768) B_j<B_j/32\), leaving room for comparison padding in an epoch of length \(B_j/16+O(1)\). A truncated last outage can discard all work. The boost increases time, not the number of flags.

## 4. What is inherited before the cap

For clarity, the precise input from `growing-watches.md`, §§2–4,6, is as follows. On a selection at \(B=B_j<T\), the ordinary decoder needs \(O(\sqrt B)\) joint configurations and fits with padding. With \(x=BL_v/v\ge1/6\) for the last watched tick \(v\) at which its label is held, its probability of any miss during that hold up to \(v\), conditional on its calendar, is at most
\[
       2e^{-(512/20)x}+384C/(K\sqrt x),\qquad C=2^{34},\quad K=2^{56}. \tag{8}
\]
No claim about repeated independent trials of that probability is needed. Here is a derivation checking the interface.

Use the decoder of §3 with boost zero and largest dyadic \(M_0\) with \(32AM_0^2\le B/128\) for a coarse anchor. If the last bad layer is \(i\), the next layer recovers error at most \(9/32\) and the rest halve, giving circular error at most \((9/16)2^i/M_0\), also valid for \(i=J_0=\log_2 M_0\). The event is contained in the layer-bad event. By (5), using its two original terms and \(e>2\), \(\sum 4^i e_i\le (8/100)(8/92)+1/31<1\). With the no-bad term, the mean squared circular error is below \(1/M_0^2\). Ordinary distance is at most four times circular distance to the protected range, so after conversion \(\mathbb E(R-p)^2\le64/M_0^2<C/B\).

Before computing the anchor, take \(G\) least dyadic \(\ge16\sqrt B\), \(d_0=\lfloor B/(19G)\rfloor\), \(m=Gd_0\in[B/20,B/19]\) eventually. For the first \(m\) bits with sum \(S\), keep only remainder mod \(d_0\) and quotient mod \(K\); erase the remainder and carry \(z=\lfloor S/d_0\rfloor\bmod K\) through the fresh anchor. Since \(1/19+1/128<1/16\), both fit. Lift \(z\) to the member \(Y'\) of \((z+K\mathbb Z)/G\) nearest \(R\), ties down, and clip to get \(Z\). The unrecorded \(Y=\lfloor S/d_0\rfloor/G\) belongs to that lattice; \(|Z-p|\le|Y-p|+2|R-p|\), and a wrong lift requires \(|Y-R|\ge K/(2G)\). Report \(Z\) plus or minus \(\lfloor18Gw_s\rfloor/G\) with only the leading eight binary digits of the integer kept, rounded down and clipped to the unit interval. This always respects the width cap; when held, \(Gw_s\ge Gw_v\ge16\sqrt x>6\) and the radius before clipping is at least \((127/128)(18-1/6)w_s>17w_s\).

Now \(|S/m-p|\le16w_v\) implies \(|Y-p|\le(16+1/6)w_v\). Failure then requires both a wrong lift and \(|R-p|>w_v/3\). Since \(\mathbb E(Y-p)^2\le11/B\), \(\mathbb E(Y-R)^2\le4C/B\). Thus the intersection costs at most \(\min(2^{14}C/K^2,9C/x)\le384C/(K\sqrt x)\), by the geometric mean; the empirical tail gives the other term of (8). This uses no independence between the two necessary errors.

## 5. Watches, including all crossings

Fix \(p,t\) and put \(u=U(t)\). Since \(U\) is increasing and \(U(2N)<(2N)^2\) eventually, a watch can meet at most one active run and at most one reset. A reset here is the switch to warm reporting at \(2N+1\). Count a selection in **any** intersected active epoch as an exposure, including an outage in progress at \(t\), one beginning at \(u\), or a truncated one. On the complement there can be at most one held label, but there can also be a warm part. Starting a second count on \(N+1\) is not a change of report. Crossing the grid cap is not a relabeling of existing paths.

For any warm part with anchor \(d\), a miss forces a raw centered partial sum from \(d+1\) to have absolute value at least \((17/2)\sqrt{tL_t}\) by time \(u\), since \(m\ge s/2\) and radius one cannot miss. At a first crossing the conditional expected square at the end is at least the crossing square by centering and independence of future increments. Summing disjoint crossings and bounding the terminal variance by \(u/4\) costs at most \(u/(289tL_t)\) per anchor. Even two such charges are \(o(1/D(t))\). Count raw data whether or not the machine retained them. This also covers the warm part **after** a watch has already used an old label, without conditioning on success in either part.

If the watch meets the run targeting \(N\), put \(v=\min(u,2N)\). For every possible unexposed held source \(j\), (3) applies at \(v\); its probability of being that source is at most \(q_j\), even if its date was forgotten. The calendar is independent of the observations, so (6),(8) apply under this selection. For the exposure epochs and all possible held sources,
\[
             q_j\le h/D(t)+o(D(t)^{-2})                           \tag{9}
\]
uniformly: their start ticks lie between \(t/(6L_u)\) and \(u\) eventually by (3) and epoch spacing. Hence \(\ln B_j=\ln t+O(\ln L_t)\), \(D(B_j)=D(t)+o(1)\), and the dyadic rounding is negligible. These estimates do not depend on the run number.

There are at most \(\ln(u/t)/h+2\) intersected epochs, since \(r^j\le s<r^{j+1}\) for any integer tick in epoch \(j\). Thus \(D(t)\) times the exposure probability is at most \((\ln L_t)/10+2h+o(1)\), including the ceiling in \(U(t)\). By (6),(9), the capped held error contributes at most \(1/1000+o(1)\) in the same units. List the possible uncapped source indices in increasing order, starting at rank \(k=0\). By (3) their \(x\)'s are at least \(r^k/6\) even if some dates are missing. By (8),(9), their total contribution is at most
\[
  \frac{2he^{-4}}{1-r^{-4}}+
  \frac{384hC\sqrt6}{K(1-r^{-1/2})}+o(1)<1/80+1/100+o(1).
\]
Indeed \(r^k\ge1+kh\), \(h<1/16\), \(e^{-4}<1/50\), \(1-r^{-4}>1/5\), \((1-r^{-1/2})^{-1}<34\) and \(\sqrt6<3\). The errors in the weights multiply convergent series. Summing all contributions gives
\[
   D(t)\Pr_p\{\exists s\in[t,u]:p\notin I_s\}
   \le (\ln L_t)/10+297/2000+o(1)<D(t)/10,                     \tag{10}
\]
since \(\ln 5>8/5\). The bound is uniform in \(p\), including 0 and 1. First take a sufficiently large deterministic cutoff for these estimates. Activate after every watch starting at or below that cutoff, late enough for the ordinary decoder and calendar. Choose \(N_1\) sufficiently large for all spacing, cap and sample inequalities, in particular beyond disappearance of the initial warm paths and with the cap beginning later still. All earlier watches below the cutoff are entirely initial warm and have risk at most \(\lceil L_t^{1/10}\rceil/(289 L_t)<1/10\). This ordering avoids a circular startup assumption.

## 6. Joint peak ledger

All costs below count simultaneous alternatives by addition and coexisting payloads by multiplication. The public time and mode determine the current computation, including every layer, group, vote, boost and bit position. The possible held dated labels, dates included, have total size \(O(\sum_{B_j<T}\sqrt{B_j})=O(\sqrt T)\) by the geometric series. The first ordinary counter has \(K d_0=O(\sqrt B)\) possibilities, then only \(K\) accompany the anchor. The common-grid held states have total size \(M/2+1\), **not one copy per boosted date**, by (4). One current rebuilding cohort suffices. In a modular layer the joint alphabet for partial label, AND, OR and residue is
\[
                   2^{i-1}\cdot4\cdot 2Af=4AM
\]
(or \(4AM_0\) for the anchor), independently of the boost. Bounded flags include the incoming bit, comparison, mode, vote, truncation fields and the finite phase of a local operation. Erase an old payload, including any unnecessary date, before opening a growing new one. A completed label in padding retains its outage flag.

For explicit scratch accounting as in `doubling-watches.md:116–122` and `growing-watches.md:101–107`, a carry, borrow or low-first erasure fixes its traversed bits, so summing over its position costs a geometric factor in the word alphabet. A comparison to a public threshold can test equality in the map or stop at the first unmatched high bit with the same count. Pad a non-power-of-two range to the next binary size. For the clipped numerator on denominator \(M/2\), the four high-bit classes give \(0,x,M/4+x,M/2\) for low part \(x\); no second word is needed. In the ordinary lift, \(GR\) is integral by dyadic padding, and only a fixed number of low bits is needed to choose the signed offset in \([-K/2,K/2)\); apply it in place with fixed padding and clip. Capped endpoints are a unit shift, ordinary endpoints at most eight public power-of-two shifts; emit successively and restore. A shifted carry leaves lower free bits unchanged and fixes the traversed ones. Even allowing boundedly many unit shifts for the fixed \(K\), no new growing register is introduced. These counts include erasure and erroneous paths. Thus apart from warm work and the shadow count, the entire stage through \(2N\) costs \(O(\sqrt T+M)=O(\sqrt{N/L_N})\).

Here is a deliberately loose bound for the expensive modes. A visible warm count, two clipped integer endpoint fields and a position/operation field cost at most \(O((s+1)^4)\), including final erasure; the denominator and shifts are public. During \((N,2N]\) the additional count contributes a *factor* of at most \(N+1\), so that even charging the reset/erasure tick the combined cost is \(O((2N+2)^5)\). No such count is allocated by tick \(N\) for this restart. For \(N=N_i,\ i>1\), write \(Q=N_{i-1}\). Every previous reset, and the current warm phase including its last erasure, ends by \(O(Q^4)\) since its activation is at \(B=O(Q^2)\) and it disappears by \(B^2\). All these earlier modes and earlier ordinary and capped peaks together are bounded by a fixed startup cost plus \(O((Q+1)^{20})\), using even a fifth power of tick time on that prefix. This is \(o(\sqrt{N/L_N})\) as \(N=Q^{64}\). The first finite warm peak is retained forever. This proves the historical bound and the theorem.

## 7. Check against a backward derivative budget

For an arbitrary prescribed large \(n\) put \(P=P_n\), \(L=L_n\), \(W=36\sqrt{L/n}\), \(s_d=\lfloor n2^{-d}\rfloor\), \(m_d=s_d-s_{d+1}\), \(R=\lceil2\log_2 L\rceil\). Number blocks \((s_{d+1},s_d]\) **backwards**. Average uniformly on \([1/4,3/4]\) partitioned into equal cells of length \(\delta=2^{-\lfloor(\log_2 n)/4\rfloor}\). Let \(b_d\) be the average probability of any report disjoint from the true parameter's cell in block \(d\), and \(F_\ell\) the average probability of no such coarse miss on \((s_\ell,n]\) and true coverage at \(n\). For every \(1\le\ell\le R\),
\[
 F_\ell\le W\left[\delta^{-1}+3\sqrt{s_R}
 +4\sum_{d=0}^{R-1}(1+4\delta m_dP)^{1/3}
 +4\sum_{d=\ell}^{R-1} b_d(m_dP)^{1/3}\right].                 \tag{11}
\]
To see this, use the stopped graph of `watch-converse.md:19–97` with a cell fixed before differentiating. For a fixed entrance law, the derivative of the sink distribution in full \(\ell_1\) norm is at most \(4V^{1/3}\) on \(V\) bit nodes. Indeed for a bounded sink payoff in \([-1,1]\) with visit masses \(u\) and bit-conditional continuation gaps \(g\), its derivative is \(\sum ug\). Martingale variance gives \(p(1-p)\sum ug^2\le1\); the increase in expected absolute difference of two independent copies at collisions gives \(p(1-p)\sum u^2|g|\le1\) by conditional Jensen. Hölder and duality yield the bound (Hughes, *Sharp S^(2/3) law for decision graphs*, Lemma 4 and Remark 5, in stochastic-row form). All reporting widths here are eventually below \(\delta\), so an interval hits at most two cells. The graph through the first coarse miss has at most \(1+4\delta m_dP\) bit nodes **on average**; use concavity. One entrance node mixes the frozen starting law. Before the final \(\ell\) blocks resume from the stopped time and state: the derivative of the resumed kernel costs at most \(4(m_dP)^{1/3}\) per miss row weighted by its actual mass. The derivative of the stopping law was already charged. In the final blocks discard misses without renormalizing instead. Incoming derivatives contract; the full prefix through \(s_R\) has norm at most \(3\sqrt{s_R}\) by the Bernoulli score variance. Finally bound each terminal state submass on the cell by its cell average plus integrated absolute derivative, and multiply by the length \(W\) it can cover. This proves (11) without differentiating a coverage indicator or assuming a restart independent of its trigger.

At display order \(P=\Theta(\sqrt{n/L})\), all but the last sum on the right, including the factor \(W\), are \(o(1/D(n))\): the prefix costs \(O(L^{-1/2})\), and the live terms cost \(O(RW+\delta^{1/3}L^{1/3})\) by a geometric sum. The remaining weights of \(b_d\) are of order \((L2^{-d})^{1/3}\). Set \(k=\lfloor(\log_2 L_{\lfloor\sqrt n\rfloor})/10\rfloor\). Consecutive \(k\) blocks fit a watch from their first tick, since \(s_R\ge\sqrt n\) eventually and \(s_d<2^k(s_{d+k}+1)\). At \(\ell=10k-1\), ten such ranges sharing block \(\ell-k\) in the first two imply \(F_\ell\ge b_{\ell-k}\): the expected number failing is at most one, and a shared miss spends two. They do not give a fixed positive lower bound.

Indeed at our dates \(n=N_i\) these blocks are entirely in one active run. Each has \(b_d=\Theta(1/D(n))\) uniformly: a full selected epoch misses every interior cell under the placeholder, and a factor-two interval meets only boundedly many epochs, with held error \(O(1/D(n))\) by the same calculation as §5. At the critical cut \(2^\ell\asymp L\), (11) allows precisely order \(1/D(n)\). Independently, (2) bounds survival there by \((1-\ell\ln 2/D(n)+O(1/D(n)))_+=O(1/D(n))\), since any intersecting exposure is a coarse miss. At \(9k\) blocks the union bound does force success at least \(1/10\), but the first retained miss weight in (11) is of order \(L^{1/30}\), not a small constant. The sliding proof for limsup needs a long run of small **relative** local alphabets. A small historical peak at one date does not provide it.

## Boundary checks

Compare [the converse](watch-converse.md). A public reset does not make old observations available for free: both reports and the shadow sum must coexist on the ticks strictly after N and through 2N. Charging the product there cannot raise the past peak at N. On the next stage the previous bound of order at most \(Q^{20}\) is absorbed by \(Q^{32}/\sqrt{L_{Q^{64}}}\), not by a constant-space restart. At the reset itself the new anchor already has more than half the current sample. An exposure ending exactly on a watch boundary is included in (10). The two explicit series in §5 are below .01032 and .00046, respectively; even the weaker displayed charges leave a positive margin \((\ln 5)/10-297/2000\). This slack is uniform in the parameter, not a bound on the union over all start times.
