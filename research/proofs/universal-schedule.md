# No deterministic schedule serves all attainable targets

ICML · [trial](../experiments/universal-schedule-profile-diagonal.md) · [sources and diagnostics](../experiments/universal-schedule-profile-diagonal-sources.json) · 30 December 2026 · written proof, level 2.

**Statement.** For every deterministic sequence of finite $a_n\ge0$ ($n\ge1$), there exist one positive finite nondecreasing $L$ with $L_n/n$ eventually nonincreasing to zero and $\sum_n1/(nL_n)<\infty$, and one fixed instance, such that for $B_n=(L_n/n)^{1/4}$,

$$
 \mathbb P\left(\limsup_{n\to\infty}\Delta_n/B_n=+\infty\right)=1.
$$

On $D=[0,1]^2$, $x_1=(1,0)$, $x_{n+1}=\Pi_D(x_n-a_nG_n)$ uses Euclidean projection. The objective $f$ on $\mathbb R^2$ is convex and globally 1-Lipschitz, and $\Delta_n=f(x_n)-\min_D f$. Given pre-response history including $x_n,a_n$, the conditional mean of $G_n$ is a global subgradient at $x_n$ and its conditional **raw** second moment is at most two. The response is measurable by the next history. The instance includes its response rule. All deterministic data are fixed after the steps, before any draws.

Thus even allowing an event, finite random constant and finite random starting index **separately for each target and instance** cannot save a single schedule. Yet each of these targets admits target-dependent steps, $1/(nB_n)$, giving almost-sure little-o on every instance by Theorem 1. The negative proof below does not assume this upper bound.

## 1. What the comparison already gives

Ou, Paudice and Wang (OPW), v1, Assumptions 1–2 and (2.1), Definition 2.1, pp. 3–4, and Assumption 6 p. 10, use projected updates and conditional raw moments; the response can depend on the step. Their finite predictable class contains our schedules.[1] The versioned HTML lead agrees with the PDF; the history lists v1 (18 November 2026).[52][2]

Their Theorem 4.2 (p. 10) fixes $\eta>0$ **before** choosing the steps. The power $p=1/2+\eta$ enters both steps and normalization on p. 11, (4.3)–(4.4) and the limit on p. 12, and (B.19)–(B.22), p. 22.[1] It gives neither success for every target with one sequence nor a converse. Our finite-mass upper control is [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion), not a second upper result here.

Theorem 4.1 (p. 10) fixes a different box and instance before all finite predictable policies, but excludes little-o at $n^{-1/4}\log(e+n)^{-p}$ for $p>0$. Appendix E, pp. 35–38, (E.1)–(E.13) gives recurrence, not just a finite-horizon statement.[1] That log factor would require a decreasing $L$ with divergent mass. Even an unbounded ratio at the bare polynomial scale would not by itself force failure at a finite-mass scale.

In fact (E.3)–(E.7) combine two coordinates, a step-aware shock and a randomized flat descent; the raw moment is at most $49/48$. At infinite $\sum\sqrt n\,a_n^2$, (E.8)–(E.11) force arbitrarily large polynomially normalized excursions. For finite sum, (E.10) controls the strict prefix and (B.13)–(B.18), pp. 21–22, feed the clock at prescribed times in (E.12)–(E.13).[1] The [escape schedule](../paper/last-iterate-sgd/README.md#proposition-2-why-the-fixed-example-cannot-just-be-reused) on that very example gives little-o even at the bare scale, hence at every target here since $L_n\ge L_1>0$. Changing the witness matters.

The [earlier movement proof](weighted-movement.md#3-independent-forward-checks) already supplies the squared dyadic estimate below for any nondecreasing profile, including convergent mass. The inclusive Hardy test gives another proof of the needed summability.[20] Neither the estimate alone nor the failure of a sufficient choice of steps answers the question. The extra inference is to **test energy at one attainable target but permit a different attainable target at the resulting slow times**.

## 2. A test for schedules with large prefixes

Write $S_n=\sum_{i<n}a_i$, $A_k=S_{2^k}$, $c_k=2^{-k/4}A_k$ and $E(B)=\sum_n(a_n/B_n)^2$. Fix the schedule throughout. The extended liminf of $k^{1/4}c_k$ is either positive (including infinity) or zero.

For the first case take $L_n^0=\log n\,(\log\log n)^2$ from $n=16$ on and extend constantly to the left. All logs are natural. It is positive and nondecreasing. The derivative of $\log L^0_n$ with respect to $\log n$ on the tail is $(1+2/\log\log n)/\log n\to0$, so $L_n^0/n$ eventually decreases to zero (eventually the derivative for the ratio in log coordinates is below $-1/2$). Mass is finite by integration with $u=\log\log x$, giving $\int du/u^2$. Write $B^0_n=(L_n^0/n)^{1/4}$.

Suppose $E(B^0)<\infty$. Set $I_i=[2^i,2^{i+1})\cap\mathbb N$, $i\ge0$, and $z_i^2=\sum_{n\in I_i}(a_n/B^0_n)^2$, $z_i\ge0$. For $i<k$ we have $\sum_{n\in I_i}(B^0_n)^2\le 2^{i/2}\sqrt{L^0_{2^k}}$. Blockwise Cauchy–Schwarz gives

$$
 \frac{c_k}{(L^0_{2^k})^{1/4}}
 \le\sum_{0\le i<k}2^{-(k-i)/4}z_i,\qquad
 \sum_{k\ge1}\frac{c_k^2}{\sqrt{L^0_{2^k}}}
 \le \left(\sum_{h\ge1}2^{-h/4}\right)^2 E(B^0).
$$

Indeed, square the convolution using Cauchy–Schwarz with its geometric weights, then sum in $k$ for each $i$. Nonnegative terms allow this exchange. The strict prefix uses exactly the completed blocks. Since $\sqrt{L^0_{2^k}}=\sqrt{k\log 2}\,\log(k\log 2)$ on the tail, this forces $\sum_{k\ge4} c_k^2/(\sqrt k\log k)<\infty$. But $c_k\ge\epsilon k^{-1/4}$ eventually for some $\epsilon>0$ would give a divergent multiple of $\sum 1/(k\log k)$. Thus in the positive case **energy at this finite-mass target is infinite**.

**Independent check via Hardy.** Okpoti, Persson and Wedestig, (1.3), (1.5), (1.9), (2.1), Theorem 1(i), Remark 1(i)*, pp. 237–241, with $p=q=s=2$, bound the inclusive prefix norm by $2\mathcal A_2$.[20] Use input weights $v_n=(B_n^0)^{-2}$ and output weights $u_n=n^{-3/2}/\sqrt{L_n^0}$. They are positive and the inputs nonnegative. By monotonicity and integral comparison,

$$
 \sum_{n\le m}1/v_n\le2\sqrt{m L_m^0},\qquad
 \sum_{n\ge m}u_n\le 3/\sqrt{m L_m^0}.
$$

So $\mathcal A_2^2\le6$ and $\sum_n u_n S_{n+1}^2\le24 E(B^0)$. On $I_k$, $S_{n+1}\ge A_k$ so this block costs at least $2^{-3/2}c_k^2/\sqrt{L^0_{2^{k+1}}}$. This gives the same contradiction, with the **next** log index in the denominator. Finite mass of $L^0$ is not an obstacle to this operator bound.

## 3. Infinite energy at any of our targets

Here $B$ is fixed, positive and eventually nonincreasing to zero. If $E(B)=\infty$, then $q_n=\min(1,a_n^2/B_n^2)$ has infinite sum: either there are infinitely many caps or eventually none. Starting at 1, end block $r=1,2,\ldots$ at the first index making its sum of $q_n$ at least $r^2$, and begin the next at the following index. All blocks are deterministic and finite. In block $r$ put $h_n=\min(1,rB_n)$.

Take $f(t,s)=t$, with constrained minimum zero. For $a_n=0$ set $p_n=0$ and return $(1,0)$. Otherwise set $d=1+h_n/a_n$, $p_n=1/(1+d^2)$. Return $(1-d,0)$ if $U_n<p_n$ and $(1+1/d,0)$ otherwise, with independent uniform draws and history $\sigma(U_i:i<n)$. The step is deterministic, the current iterate is measurable by induction and the response is known at the next index. The noise has mean $-p_nd+(1-p_n)/d=0$ and second moment $p_nd^2+(1-p_n)/d^2=1$. Thus the mean is the global gradient and the raw moment is two (one at zeros). There is no assumption of absorption at an optimum.

For every step, including zero,

$$
 p_n=\frac{a_n^2}{a_n^2+(a_n+h_n)^2}
 \ge\tfrac15\min(1,a_n^2/h_n^2)\ge\frac{q_n}{5r^2}.
$$

For the first inequality the denominator is at most five times the larger square; for the second use $h_n\le rB_n$ and $r\ge1$. Each block therefore contributes at least $1/5$. The **draw events**, not the gaps, are independent. The second Borel–Cantelli lemma gives infinitely many successes almost surely. On each, if the old first coordinate is $y\in[0,1]$, the new one is $\min(1,y+h_n)\ge h_n$. Thus along late successes

$$
 \frac{\Delta_{n+1}}{B_{n+1}}\ge\frac{h_n}{B_n}=\min(1/B_n,r)\longrightarrow\infty.
$$

**Reverse check.** Demand a bad response of first coordinate $-h_n/a_n$ at a positive step. Imposing mean one forces the other atom to be $1+p_nd/(1-p_n)$. The raw moment becomes $1+p_nd^2/(1-p_n)$, so saturating two gives exactly the probability above. Clipping is safe even from zero and even when $rB_n>1$. The probability of missing every success in any $m$ consecutive whole blocks is at most $\exp(-m/5)$ by the product formula, hence every tail has a success almost surely. This checks recurrence without assuming repeated independent iterates. The construction adapts the [manuscript two-atom law](../paper/last-iterate-sgd/README.md#3-one-fixed-instance-at-the-enlarged-scale); the block thresholds replace the role of the OPW online divisor (E.8).[1]

## 4. At small prefixes build a single finite-mass target

Suppose $\liminf_k k^{1/4}c_k=0$. We cannot simply charge the endpoint $L_n=\log n$: it is not summable in the required sense. For $j\ge1$ let $b_j=4^{-j}$. Choose strictly increasing integers $k_j\ge j$, with $N_j=2^{k_j}$, $D_j=(j^2 k_j/N_j)^{1/4}$ and $m_j=4jD_j/b_j$, so that

$$
 A_{k_j}D_j\le b_j^2/(64j^8),\qquad m_j\le b_j^2,\qquad
 m_j\le m_{j-1}/2\quad(j>1).
$$

For fixed $j$ the last two requirements hold on a whole tail because $k/2^k\to0$. On that tail the first left side equals $\sqrt j\, k_j^{1/4}c_{k_j}$, arbitrarily small at arbitrarily late choices. This is one recursive choice before iteration, with no knowledge of future draws.

Define for every positive integer $n$

$$
 R_n=\sup_{j\ge1}\frac{\min(1,N_j/n)}{j^2 k_j},\qquad
 L_n=1/R_n,\qquad B_n=(nR_n)^{-1/4}.
$$

Each term is positive and at most one. Their supremum is nonincreasing, and $nR_n$ is nondecreasing since each numerator after multiplication is $\min(n,N_j)$. It diverges: at $N_j$ it is at least $D_j^{-4}$ and $D_j\to0$. Thus $L$ has both required monotonicities and $B_n\to0$. By bounding a supremum by a sum and summing nonnegative terms,

$$
 \sum_{n\ge1}\frac1{nL_n}\le\sum_j\frac{1}{j^2 k_j}
 \left(\sum_{n\le N_j}\frac1n+N_j\sum_{n>N_j}n^{-2}\right)
 \le\sum_j\frac{2+k_j\log 2}{j^2 k_j}<\infty.
$$

In particular $B_{N_j}\le D_j$ and $S_{N_j} B_{N_j}\le j^{-8}$. As a check on the direction, there is equality $B_{N_j}=D_j$: earlier terms of $N_j R_{N_j}$ contribute $D_i^{-4}$ for $i<j$, smaller since $D_i>D_j$ by the height constraints, and later denominators $i^2k_i$ are larger. The proof only needs the inequality.

**An actual obstruction to the naive split.** Set $a_{2^i}=i$ for $i\ge1$ and all other steps zero. Then $A_k=k(k-1)/2$ for $k\ge1$, so the liminf is zero despite unbounded steps. This prevents importing a uniform bound from slow prefixes. If $E(B)=\infty$ at the constructed profile, apply §3 **at this profile**. Otherwise $H=\max(1,\sup_n a_n)<\infty$ since $a_n\le\sqrt{E(B)} B_n$ and $B$ is bounded. Only this latter case needs a barrier.

## 5. A flat loss that cannot be skipped

A small slope **inside** an interval does not bound the step entering it. For example, take slope $1/4$ above $1/2$, a slope of $1/100$ on $(0,1/2]$ and zero on the negative half-line including zero. From 1 a first step of 4 hits 0 and stays there with that selection. We instead bound the fractional movement everywhere.

Take $j_0$ large enough that $Hb_{j_0}\le1/8$. Keep the target unchanged. Use slope $g=m_j$ on $(b_j/2,2b_j]$ for $j\ge j_0$, extend the top slope constantly above $2b_{j_0}$, and set $g=0$ on $(-\infty,0]$. The bands meet at $2b_{j+1}=b_j/2$ with each shared endpoint owned by the lower band. This Borel function is nondecreasing and lies in $[0,1]$. Thus

$$
 f(t,s)=\int_0^t g(v)\,dv,\qquad G_n=(g(y_n),0),\qquad x_n=(y_n,0)
$$

give a globally convex 1-Lipschitz objective with minimum zero on the square and a deterministic oracle. Integrating on either side gives global support even at jumps. Use trivial histories; the raw moment is at most one.

In band $i$, $a_n g(y_n)\le Hm_i\le Hb_i^2\le b_i/8\le y_n/4$; the same bound holds above the top band using $i=j_0$. Hence $3y_n/4\le y_{n+1}\le y_n$ from the first update, without clipping. If entry into $[0,2b_j]$ occurs by $N_j$, its first index $e$ is at least 2 and $y_e>3b_j/2$. Only from then on charge the slope $m_j$:

$$
 y_e-y_{N_j}\le m_j\sum_{n=e}^{N_j-1}a_n\le m_j A_{k_j}\le b_j/(16j^7).
$$

This includes entry at $N_j$. Hence $y_{N_j}>b_j$ with or without entry. Integrating just over $(b_j/2,b_j]$ gives $\Delta_{N_j}\ge m_j b_j/2=2jD_j\ge2jB_{N_j}$. This holds for every retained $j$ on the **same** instance.

**Direct audit without an entry time.** For each fixed $j\ge j_0$ the invariant $y_n\ge 3b_j/2-m_j S_n$ holds initially. From $y_n>2b_j$ the fractional bound alone puts the next point above $3b_j/2$. Otherwise the loss of position is at most $a_n m_j$. This proves the invariant at $n+1$ by $S_{n+1}=S_n+a_n$, and gives the same bound at $N_j$. It also covers a zero schedule, long runs of zeros and a single arbitrarily large early step. Relative to the [earlier audit, §3](divergent-necessity-audit.md), the new inputs are the simultaneous height constraints and the factor $4j$, not a new entry argument.

## 6. What changes and what does not

The two cases exhaust all deterministic schedules. In both the ratio is unbounded almost surely on a fixed pair, not just bounded away from zero. No intersection over profiles is used. Even interleaving a countable family of schedules produces another sequence covered by the proof. There is no assertion that one target defeats all schedules; the upper control rules that out.

**Shorter route and credit.** Test $E(B^0)$ first. If infinite, §3 suffices. If finite, it gives both a global step bound and the zero liminf by §2. Then §4 and §5 work without testing the second energy. The Hardy estimate plus the manuscript's two witnesses therefore reduce the result to one choice of weights and the reciprocal profile. Treat this as a short consequence for positioning, not an independent lower-bound technique. The bounded [source check](../experiments/universal-schedule-profile-diagonal-sources.json) does not establish priority or significance.

The proof selects the profile using the entire deterministic schedule. It says nothing about one private random law, a feedback rule or a stationary IID loss requirement. It does not classify which subsets of targets admit common steps. The derivations above are internal cross-checks, not a formal proof or independent referee report.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[2] https://arxiv.org/abs/2611.24151
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[52] https://arxiv.org/html/2611.24151v1
