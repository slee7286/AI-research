# How often can an honest confidence sequence be cheap?

[Decision and sources](../experiments/colt-square-counter-dependency-cut.md#review-anytime-memory) · 31 December 2026 · Level 2. File locations and PDF pins refer to registration `e32cba828a8fc6606347ffaaae3b343edf147df8`.

There is a uniform square-root upper bound. Put $C=36$, $D=37$, $L_t=\ln[10(e+\ln t)]$, $w_t=\min(1,\sqrt{L_t/t})$, and take, without optimizing,

$$A=512(\ln 2)\sqrt{8CD^3}.$$

For every honest machine $M$ and every fixed $0<c<1$,

$$\limsup_{J\to\infty}\frac{\ln(1+N_M(J,c))}{\ln J}\le \min\{1,A\sqrt c\},\qquad N_M(J,c)=\#\{0\le j\le J:P_{2^j}(M)\le c2^j\}.$$

$J,j$ are integers. Even the finite count bound below is uniform in $M$. Take $c\downarrow0$ only after the fixed-$c$ exponent. Together with the prior single-machine liminf construction (research/proofs/square-root-frequency.md:5–12,69–78), this pins down the optimal order, not the leading constant.

Control: one parameter- and horizon-independent one-pass machine, iid Bernoulli($p$), public time, fresh independent coins, state as the only record, no seed or output readback. At each integer time the state and time determine an interval of length at most $Cw_t$ on every path. For every $p\in[0,1]$ separately the probability that all intervals cover $p$ is at least $.9$. $P_n$ charges the peak number of joint configurations through $n$, including history and all temporary update/reporting phases. The proof only needs the smaller count of states between observations. No joint score/counter alphabet is assumed.

The new step is to stop a restarted experiment when its own surviving odds become extreme. Until then, at nodes with extreme **original** odds one can replace the observation law under both hypotheses by the same kernel, preserving two pointwise dominations. Thus an arbitrarily long overlap halving costs a constant times $d^{-3}$ nodes in a constant-width original log-odds band. This avoids any time-length loss. Written proof with self-checks, not human or formal verification.

## Argument

The inherited ingredients are the survivor test and odds packing of research/proofs/peak-frequency.md:19–49,71–85, the first-crossing idea of research/proofs/overlap-halving.md:37–44, and the graph spread method credited below. The following derivation includes the details needed here. Log odds and reliability $H$ in steps 2–5 are in **bits**; $L$ and the final exponent use natural logs.

1. **Windows and survivor law.** For $J\ge1$ set $h=\lceil\log_2(64D^2 L_{2^J})\rceil$. At $h\le j\le J$ let $n=2^j$, $m=2^{j-h}$, $L=L_n$, $d=D\sqrt{L/n}$. Then $md^2\le1/64$, $d\le1/8$ and $d>Cw_n$. Write $\tau_v$ for the first failure to cover the true mean $v$ (infinity if none), $e_j(v)=\Pr_v(m<\tau_v\le n)$ and $E_j=\int_0^1 e_j(v)\,dv$. Only windows with finite $P_n$ need be considered.

   Fix any $p\in I=[1/4,1/2]$, $q=p+d$, $r=3/16$. Both parameters and their segment are in $[1/4,3/4]$. Under $p$, the second moment of the $q$ versus $p$ likelihood ratio through $m$ is $(1+d^2/[p(1-p)])^m\le e^{1/12}$, by multiplying the two-point moments. Coins have common law. Thus state TV is at most $\frac12\sqrt{e^{1/12}-1}<1/4$ by Cauchy–Schwarz and contraction. Delete from each state law the histories already missing its own mean. Each deletion costs at most $.1$, so the pointwise minimum of the survivor sublaws has mass $\lambda\ge 1-1/4-.2>1/2$.

   Start the same suffix from this minimum divided by $\lambda$ under either bias. Every starting state reports both means. At the first subsequent exclusion of either, decide against the excluded mean (fixed tie rule if both excluded), and pad by bit-independent absorbing decisions. The width at $n$ forces termination. At each endpoint $v$, $\lambda$ times the suffix error is at most $e_j(v)$: before normalization the start is dominated by the corresponding surviving states, the future depends only on time, state and fresh inputs/coins, and a wrong decision forces a first miss. No coupling of complete surviving pasts, no uniform conditional-success assumption and no conditioning on future coverage are needed.

2. **Halvings at many original weights.** Let $U_i,V_i$ be the laws of this one suffix test at layer $i$ under $p,q$, including its sinks. Fix these laws before choosing weights. Define

   $$R_i(b)=\sum_z\min\{U_i(z),2^b V_i(z)\},\quad H=\log_2(1/R_n(0)).$$

   Supports agree because both bit probabilities are positive and the start and conditional kernels are shared. Thus $H$ is finite. The final decisions give $e_j(p)+e_j(q)\ge\lambda R_n(0)$. For $0\le b\le H/2$, $R_m(b)=1$ and $R_n(b)\le 2^b R_n(0)\le2^{-H/2}$.

   Starting at $s=m$, cut at the first $t>s$ with $R_t(b)\le R_s(b)/2$, reset $s=t$, and repeat if possible. The cuts are deterministic functions of the laws. Even for the weighted submeasures, $R_{i+1}(b)\ge(1-d)R_i(b)$: propagate their common part with coupled bits and common transition coins, retaining the equal-bit mass. Each completed crossing therefore ends **above** $R_s(b)/4$, and an unfinished piece retains at least half its start. With $k_b$ completed crossings, $R_n(b)\ge 4^{-k_b}/2$, so $k_b\ge H/4-1/2\ge H/8$ if $H\ge4$. This allows arbitrarily large intervening risk increases.

3. **Localization without a length bound.** Fix one crossing $(s,t]$ and one $b$. Write $B_i=2^b V_i$, $R=R_s(b)$. At each original time/state node let $K_v=(1-v)K_0+vK_1$ denote its row at bias $v$, averaging the fresh coins given each bit. The rows may vary with time and state. Entrywise $K_p\le3K_q$ and $K_q\le3K_p$ since all bit probabilities are in $[1/4,3/4]$.

   Build a separate auxiliary test for this block. Work in mass units $R$ under each endpoint, starting both at $X_s=Y_s=\min(U_s,B_s)$; divide by $R$ to run it as a probability experiment. $X_i,Y_i$ below are **unnormalized masses still undecided by the auxiliary rule**, under $p,q$ respectively. At a layer $i<t$ first stop at any node with $X_i>7Y_i$ or $Y_i>7X_i$ and decide for the larger mass. Delete both masses there from further propagation. For each continuing node use the following row at variable bias $v$:

   - If $U_i>32B_i$, use the fixed row $K_q$ for **both** hypotheses and all $v$.
   - If $B_i>32U_i$, use the fixed row $K_p$ for both and all $v$.
   - Otherwise use the real row $K_v$.

   Zero-mass nodes need no special rule. The fixed rows can be sampled independently of the actual bit. The auxiliary test is an analytical device, not a modification of the confidence machine. The early stop table is computed recursively from the two endpoint sublaws using only earlier table entries. It is then fixed, just like the original-odds table, before any interpolation in $v$. A single active copy of each node suffices; early decisions go to new bit-independent sinks. Original sinks may be retained as constant rows.

   **Induction:** before each stop, $X_i\le U_i$ and $Y_i\le B_i$ pointwise. This holds at $s$, and deletion preserves it. In the band use positivity. On the high side $U_i>32B_i$, the continuing masses satisfy $X_i\le7Y_i\le7B_i$, so, row by row,

   $$X_i K_q\le21B_i K_p\le U_i K_p,\qquad Y_i K_q\le B_i K_q.$$

   On the low side $Y_i\le7X_i\le7U_i$, so $Y_iK_p\le21U_iK_q\le B_iK_q$ and $X_iK_p\le U_iK_p$. Sum incoming rows, including any mergers, to get the induction at $i+1$. There is no multiplication of change-of-measure factors with block length.

   Early decisions cost at most $(X_i+Y_i)/8$ in summed error at each stopped node. Their deleted pooled mass over all layers is at most $2R$, since deleted paths never return. At $t$ decide for the larger remaining endpoint mass at each node, breaking ties deterministically. Its summed error costs $\sum\min(X_t,Y_t)\le R_t(b)\le R/2$. Hence after normalization the sum of the two errors is at most $1/4+1/2=3/4$. If $F(v)$ is the probability of deciding $q$, then $F(q)-F(p)\ge1/4$. Only original nonsink nodes with

   $$|\log_2(U_i(z)/V_i(z))-b|\le5 \tag{*}$$

   can use a bias-dependent row on the accessible support. This is the needed distinction: the factor 7 concerns the **auxiliary live** masses; the band (*) concerns the **original** laws. They need not have equal odds.

4. **Per-crossing node cost.** For the fixed auxiliary test, differentiate the finite product of affine transition matrices. Stopping can be folded into the row of the current node. At some $v\in(p,q)$ the derivative is at least $1/(4d)$. Write $m_z$ for the normalized visit probability at a pre-bit time/state node $z$ at this $v$, $f$ for continuation probability of deciding $q$, and $a_z$ for the difference of next expected $f$ given bit one versus zero. The product rule gives $F'(v)=\sum m_z a_z$; fixed rows have $a_z=0$. No derivative of a start, a cut or a decision table occurs.

   Along the walk $f$ is a bounded martingale. Between-bit conditional variance gives $r\sum m_z a_z^2\le1$ by summing squared increments. For two independent walks, conditional Jensen says their expected absolute difference in $f$ cannot decrease. At a collision at $z$ the old distance is zero; opposite bits occur with probability at least $2r$ and then the expected distance is at least $|a_z|$ by Jensen, even with random transitions. The final distance is at most one, so $2r\sum m_z^2|a_z|\le1$. These are the variance and spread arguments of Hughes, adapted here to stochastic rows and a common random start. If $N$ counts the relevant distinct original pre-bit nodes in (*) on $s,\ldots,t-1$, Hölder yields

   $$(4d)^{-3}\le(\sum m_z|a_z|)^3\le N(\sum m_z a_z^2)(\sum m_z^2|a_z|)\le N/(2r^2).$$

   Thus $N\ge (9/8192)d^{-3}\ge 2^{-10}d^{-3}$. The test with modified rows cannot invent sensitive nodes: an active node has the original time and state, its biased row is the original one, and an originally unreachable node is unreachable under interpolation too (common support of every row on the segment). No count of auxiliary sink or analysis storage enters the lower bound.

5. **Pack and invert.** Let $T(p)$ count all pairs $(i,z)$ for $m\le i<n$ where the actual report contains both $p$ and $p+d$. Every counted sensitive node is of this kind. For fixed $b$ the crossings use disjoint pre-bit layers. For $b=0,16,32,\ldots\le H/2$ the bands (*) are disjoint even if the crossing times or auxiliary laws differ. There are at least $H/32$ weights. Thus for $H\ge4$,

   $$T(p)\ge (H/32)(H/8)2^{-10}d^{-3}=2^{-18}H^2d^{-3}.$$

   For all $H$, $H\le4+512\sqrt{d^3T(p)}$. The first-miss reduction now gives the pointwise inequality

   $$e_j(p)+e_j(p+d)\ge 2^{-5}\,2^{-512\sqrt{d^3T(p)}}. \tag{1}$$

   This is a reliability charge on the total live time/state graph, not on a particular summary statistic or on any single layer.

6. **Integrate the actual reports.** For finite $P_n$ the first-miss probabilities are measurable by finite state paths, interval membership and affine kernels. $T(p)$ is a finite sum of interval indicators; there is no need to integrate the selected auxiliary tests. Each state at layer $i$ contributes length at most $Cw_i$ even if it is reached only on a failed path. Therefore

   $$\int_I T(p)\,dp\le C\sum_{i=m}^{n-1}S_iw_i\le2C P_n\sqrt{nL},$$

   where $S_i$ is the number of reporting states and $w_i\le\sqrt{L/i}$. Translation bounds the integral of the left side of (1) by $2E_j$. On the right use Jensen under the uniform probability on $I$ (length $1/4$): the exponential of minus a positive multiple of a square root is convex. Since $d^3\cdot8CP_n\sqrt{nL}=8CD^3 L^2 P_n/n$, this proves the separated-window price

   $$\boxed{E_j\ge 2^{-8}\exp\{-A L_n\sqrt{P_n/n}\}.} \tag{2}$$

7. **Frequency.** Split cheap $h\le j\le J$ by residue mod $h$. Within each class the windows $(2^{j-h},2^j]$ are disjoint even at shared endpoints. For each true $v$ the same machine has at most one first miss and its total probability is at most $.1$. Integrate to get $\sum E_j\le.1$ in each class. By (2) each term is at least $2^{-8}\exp(-A\sqrt c\, L_{2^J})$. Restoring at most $h$ early indices gives, also for $J<h$,

   $$N_M(J,c)\le h\left(1+\frac{128}{5}[10(e+J\ln 2)]^{A\sqrt c}\right).$$

   Here $\ln h=o(\ln J)$. Taking the limsup and also using $N_M\le J+1$ proves the claim. The windows, odds and auxiliary tests are chosen only in analysis; neither $J$ nor a changing fraction is supplied to the machine.

## Attribution and limits

Credit Hughes, Sharp S^{2/3} law for decision graphs, Zenodo 25803644 v2 pp.2–3 Lemma 4 and Remark 5 for the spread and Hölder argument. Zenodo 25432659 Theorem 2 concerns terminal clockless MSE; Berg et al., COLT 2021 Theorem 1 concerns long-run risk. The change is localization to a weighted overlap crossing and charging disjoint first misses.

Independent reconstruction. Rechecked the auxiliary stop at odds seven separately from the original band of 32. Outside the band a common row costs at most a factor three; 21 is below 32 before summing incoming mass, even at mergers. Count actual graph states only, sum disjoint halvings in separated odds bands, then use disjoint first misses, not independent windows.

Order of the exponent only, for the stated Bernoulli clock and width. Not a sharp coefficient, arbitrary confidence tradeoff or strict separation from a terminal machine.

Hermes (gpt-6.3-astra) assisted in deriving, challenging and drafting the argument. An AI integrator reconstructed the proof, checked primary passages and revised scope and attribution. These are informal checks, not external, human, formal or priority verification.
