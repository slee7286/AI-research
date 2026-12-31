# One calendar for every fixed state fraction

[Decision and independent review](../experiments/square-print-only-theorem-recovery.md#review-anytime-memory) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with analysis, proof development, adversarial checks and drafting. The AI integrator reconstructed and edited the arguments. No formal or human verification or priority claim.

Yes. There exist **one deterministic machine** $M$ and an absolute $b>0$ such that for every real $0<c<1$ there is an integer $J_0(c)$ for which every integer $J\ge J_0(c)$ satisfies

$$N_M(J,c):=\#\{0\le j\le J:P_{2^j}(M)\le c2^j\}\ \ge\ J^{bc}.$$

Neither $c$ nor $J$ is an input to, or used to choose, the machine. This strengthens the requested arbitrarily-large-$J$ statement. The exponent is a lower guarantee, not claimed optimal. For every $p\in[0,1]$ separately on iid Bernoulli$(p)$ bits, the probability that all integer-time intervals contain $p$ is at least $1-383/16129>.9$. Width is at most $36w_t$ on every path, with $L_t=\log[10(e+\log t)]$, $w_t=\min(1,\sqrt{L_t/t})$, natural logs. Public time indexes transitions and reports; no old output, discarded observation, seed, horizon or parameter is available. Fresh coins are allowed but unused. $P_n$ charges the peak number of joint configurations through and including $n$, including all earlier updates, temporary storage and reporting.

Use the [sparse refresh](sparse-peaks.md), compared with the [upper frequency bound](peak-frequency.md).

1. **Public calendar.** Epoch $i\ge0$ occupies times $B=2^i$ through $2B-1$. Group its *index* by $u=1+\lfloor\log_2(i+1)\rfloor$: the level is $[A,2^u-2]$ with $A=2^{u-1}-1$. Write $u=2^{s-1}(2r+1)$ uniquely with integers $s\ge1,r\ge0$. If $r\ge s$, thin exactly epochs $A,\ldots,A+2^r-1$ at depth $d_i=s$; put $d_i=0$ everywhere else. Use the first $m=2^{i-d_i}$ bits of the epoch and ignore the rest. Every pair $1\le s\le r$ gets its own level. Since $u\ge2r+1$, the run fits inside $2^{u-1}$ indices and $i\ge A\ge2s$ on the run. Thus $m\ge\sqrt B$ even there. The calendar is fixed for the infinite stream.

2. **Grid and update.** Let $g=g_i$ be the largest power of two with $g^2u\le B$, $g_{-1}=1$, $G=g_{i-1}$, $\rho=g/G$. Since $u\le i+1\le B$ and $B/u$ is nondecreasing and at most doubles at each step, $\rho\in\{1,2\}$ and $u/B\le g^{-2}<4u/B$. Both $H=m/g$ and $D=m/G=\rho H$ are positive integers. Start with label $a=0$ on denominator 1. In the epoch hold the incoming label $0\le a\le G$, start $R=0$, and on selected bits set $R\leftarrow(R+X)\bmod(16D)$. Report

   $$I(a,G)=[\max(0,a-3)/G,\ \min(G,a+3)/G]$$

   except at the last time. There, after handling that bit, let $v$ be the representative of $\lfloor R/H\rfloor-\rho a$ modulo $16\rho$ in $[-8\rho,8\rho)$. Replace the label by $a'=\operatorname{clip}_{[0,g]}(\rho a+v)$, report $I(a',g)$ immediately and carry only $a'$. The half-open convention covers ties and the clip handles any bad path. Epoch zero has just this final transition and its report is $[0,1]$.

3. **Coverage invariant.** For analysis only let $x$ be the selected count and $E_i=\{|x/m-p|\le2/g\}$. If $|a-Gp|\le3$ on entry (true initially), then on $E_i$ the full-count label $y=\lfloor x/H\rfloor$ obeys $|y-gp|\le3$ and $|y-\rho a|\le3+3\rho<8\rho$. As $16D=16\rho H$, reduction before division preserves the needed congruence. Thus $v=y-\rho a$ exactly and $a'=y\in[0,g]$. On $\bigcap_i E_i$ every update resets the accuracy, and each intervening hold covers as well.

4. **One error sum, including all depths.** A centered bit's log mgf vanishes with its derivative at zero and has second derivative a tilted bit variance at most $1/4$, hence is bounded by $\lambda^2/8$. Apply exponential Markov at $\lambda=\pm 8/g$ to the deterministic block of $m$ independent bits. For every $p$, including 0 and 1,

   $$\Pr_p(E_i^c)\le2e^{-8m/g^2}\le2e^{-8u/2^{d_i}}.$$

   Put $q=1/128>2e^{-8}$. At most $2^{u-1}$ ordinary epochs per level cost at most $q^u$ together. In a depth-$s$ run, $u/2^s=r+1/2$; its **entire** cost is at most $2^r\cdot2e^{-8(r+1/2)}\le2q^r$. For each $r\ge1$ there are exactly $r$ eligible depths. Thus the union bound is

   $$\sum_{u\ge1}q^u+2\sum_{r\ge1}r q^r=1/127+256/16129=383/16129<.1.$$

   This charges even epochs discarded from the density count. No union over repeated displays, conditioning on future success or shared event across means is used.

5. **Width.** The label from epoch $i$ is displayed at times $2B-1$ through $4B-2$. Throughout, $B\le t<4B$ and $10(e+i\log 2)\ge5(i+1)$ gives $u\le1+\log_2(i+1)\le2L_t$. Thus $|I_t|\le\min(1,6/g)\le\min(1,6\sqrt{32L_t/t})\le36w_t$ even after a wrap error. There is no fallback enlargement.

6. **Full layer charge.** The clock indexes the selection, scale, modulus and reporting maps, not a stored program counter traversing the calendar. At most $(G+1)16D\le32m$ held-label/residue pairs and $g+1\le2m$ outgoing labels are needed. A cyclic register successor processes a selected one. The last step needs only the high part $\lfloor R/H\rfloor<16\rho\le32$ and $a\bmod16$ to obtain the bounded signed offset. Save it, erase $R$, then shift the label by at most one bit, add in place and clip. Emit endpoints successively by shifting the label in place and restoring with a bounded clipping deficit; the denominator is public. This works with the residue present during holds. Even reserving the entire signed label range $[-16,g+16]$ concurrently with the residue gives $(g+33)16D\le560m$ possibilities before the fixed finite alphabet of input, phase, carry, offset and clipping flags. These are clock-indexed state maps as in sparse-peaks.md:37, not a private-clock bit-cost model. Consequently one absolute $K\ge1$ bounds *all* configurations in an epoch by $Km$, independently of $s,r,i$. No second large label, full count, output buffer product or next-epoch register is required.

7. **Historical peak at exactly $2^j$.** In a run starting at $A$, all epochs before $A$ together have peak at most $K2^{A-1}$. From $A$ through $j$ in this run the bound is $K2^{j-s}$, even charging the **whole** epoch $j$ though only its first time is needed. Hence

   $$P_{2^j}\le K\max(2^{A-1},2^{j-s})\le K2^{-s}2^j\qquad(A+s\le j<A+2^r).$$

   We lose the first $s$ indices, not a fraction of the run. Counting $2^{A+2^r}$ instead would enter a full refresh. Merely bounding the last reporting state would not pay for earlier peaks.

8. **Density in the index, not observation time.** Fix $c$ now and choose the least $s\ge1$ with $K2^{-s}\le c$. Then $2^{-s}>c/(2K)$. At each level $u=2^{s-1}(2r+1)$, $r\ge s$, the run certifies at least $2^r-s\ge2^{r-1}$ cheap indices since $s\le r\le 2^{r-1}$. For any $J$ at least the end of the first such level take the largest such $r$ with $2^u-2\le J$. The next level of this same depth has index $u+2^s$, so $J^{2^{-s}}<2^{r+3/2}$. Therefore

   $$N_M(J,c)\ge 2^{r-1}\ge \tfrac18 J^{2^{-s}}\ge \tfrac18 J^{c/(2K)}.$$

   Taking $b=1/(4K)$ absorbs the constant for all sufficiently large $J$ depending on $c$. Only the analysis selected $s$; all these runs and their errors already belonged to the same machine.

## Integrator check

I counted complete levels ending no later than J rather than claiming a subsequence suffices. Consecutive levels at one depth differ by 2^s, while depth s occurs at one level for each r at least s. Dropping s early indices pays for the previous maximum. The residue and incoming label form a product, but the high part modulo 16 times the grid ratio suffices at rollover. The probability sum is 383/16129 and the width multiplier is at most 6√32, below 36. The one infinite machine precedes both c and J. This is consistent with the earlier upper theorem, which shrinks c with the desired exponent.
