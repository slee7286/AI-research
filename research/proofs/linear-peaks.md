# A linear state peak along a subsequence

[Registered decision and independent review](../experiments/colt-transcript-local-replay.md#review-anytime-memory) · Written proof, level 2 · 31 December 2026.

Consider a single public-clock procedure with fresh randomness on independent Bernoulli$(p)$ bits. Between observations it has $S_t$ possible states, no hidden tape or output readback, and a deterministic report given state and time. For each $p$ require simultaneous coverage at least $.9$. On every path require interval length at most $Cw_t$, where $C>0$ is fixed, $L_t=\log(e+\log t)+\log 10$ and $w_t=\min(1,\sqrt{L_t/t})$.

**Theorem.** For infinitely many $n$, $\max_{1\le i<n} S_i\ge c_C n$, with $c_C>0$ independent of the procedure. In particular **no** valid machine has sublinear peak states, even before charging within-step storage. This is not a positive liminf. In contrast, a known terminal time alone admits the [earlier clocked decoder](live-state-bound.md). The separation concerns numbers of states, not different orders of bits.

### A common binary experiment

Set $m=2^{(j-1)^2},\ n=2^{j^2},\ L=L_n,\ D=C+1,\ d=D\sqrt{L/n}$. Write $e_j(v)$ for the probability under $v$ of the **first** miss occurring in $(m,n]$. The sum of the integrals over $[0,1]$ is at most $.1$, so infinitely often the integral is at most $1/j$. Use only these large $j$. Except on length at most $2/\sqrt j$ in $[1/4,1/2]$, both $e_j(p)$ and $e_j(q)$ are at most $1/\sqrt j$ for $q=p+d$. Good $p$ thus occupy length at least $1/8$.

For biases $u,v$ between these endpoints the second moment under $v$ of the likelihood ratio of $k$ bits is $(1+(u-v)^2/[v(1-v)])^k$ by multiplying the two-point factors. It tends to one for $k=m$, since $md^2\to0$. Cauchy–Schwarz and contraction through the common machine give total variation $o(1)$ at $m$. Retain at each endpoint only the sublaw of states that survived all reports through $m$ at **that** mean. Their pointwise minimum has mass at least $.8-o(1)$, by subtracting both lost masses from the overlap. Normalize it to a common start. No coupling of complete surviving histories is needed.

Kill the suffix test at the first interval excluding either endpoint, deciding against the excluded one (arbitrary if both). The width forces termination by $n$. Pad with absorbing decisions. At either bias the error is at most $2/\sqrt j\le e^{-L/8}$ eventually: before normalization the restart is dominated by the corresponding surviving sublaw, so a wrong decision costs a first miss. This uses state sufficiency for the suffix. Every sensitive pre-bit node at time $i$ reports an interval containing both means, including at $i=m$.

### Weighted testing in blocks

Fix this test **before** choosing any odds. Let $P_i,Q_i$ be its laws at layer $i$ under $p,q$. For $0\le b\le L/32$, set
$$R_i(b)=\sum_z\min(P_i(z),e^b Q_i(z)).$$
This is the minimum sum of the two error probabilities with weights $1,e^b$, by choosing separately at each state. Initially it equals one. At the end it is at most $(1+e^b)e^{-L/8}$, so total log decrease is at least $L/16$ eventually.

Partition $(m,n]$ into consecutive blocks of $\lfloor d^{-2}\rfloor$ bits with a possibly shorter last block. Their number is at most $KL$, $K=2D^2+1$. Within a block, between any two biases in the segment from any common start, any prefix or suffix event satisfies $\Pr_u(A)\le\sqrt{B\Pr_v(A)}$ with $r_0=3/16$, $B=\exp(1/r_0)$ by the second moment above. Include fresh randomization in the kernel, not in the likelihood ratio.

For a block $(s,t]$, put $R=R_s(b), R'=R_t(b)$. Restart just this block at the normalized minimum $\mu=\min(P_s,e^bQ_s)/R$. Write $M_v$ for restarted probabilities. Use a fixed optimal end decision $Y$ for $R'$ (one means $q$). Then
$$1/(4B)\le M_p(Y=1)+M_q(Y=0)\le R'/R.$$
For the first inequality split at $M_q(Y=1)=1/2$ and change measure; for the second use domination separately. Common support gives positive risks. Each block can decrease log risk by at most $\log(4B)$. Even allowing increases, at least $L/(32\log(4B))$ blocks decrease it by $g=1/(32K)$ or more: all smaller decreases together cost at most $L/32$. In each such block $M_q(Y=1)-M_p(Y=1)\ge a=1-e^{-g}$.

### Which nodes can pay for this advantage?

Hold $\mu,Y$ fixed. Differentiate the finite product of affine transition kernels in the common bias, one layer at a time. At some $u\in(p,q)$, $\sum_z m_z A_z\ge a/d$. Here nodes include time, $m_z$ is restarted visit probability at $u$, $h$ the continuation probability of $Y=1$ at that bias, and $A_z$ the conditional difference of expected next $h$ for bit one versus zero. The continuation is a bounded martingale. As in Hughes [6], Lemma 4 and Remark 5,
$$\sum m_z A_z^2\le1/r_0,\qquad \sum m_z^2 |A_z|\le1/(2r_0).$$
Indeed conditional variance dominates $u(1-u)A_z^2$. For two independent copies, expected absolute separation cannot decrease conditionally. On collision at $z$ the old separation is zero; opposite next bits give expected separation at least $|A_z|$ by Jensen. Sum the gains. This also handles randomized transitions.

Let $\eta=r_0 a^2/16$. From first exit of $h$ from $(\eta,1-\eta)$, including that node, expected remaining quadratic variation is at most $\eta$, by the terminal conditional variance. Cauchy–Schwarz over at most $d^{-2}$ layers bounds the contribution of exterior nodes to $d\sum m_z|A_z|$ by $\sqrt{\eta/r_0}=a/4$.

At each layer let $E$ be the interior nodes. The same continuation decision makes each corresponding endpoint error with probability at least $\eta^2/B$ there, by changing bias on the **suffix**. Consequently $P_i(E),e^bQ_i(E)\le BR'/\eta^2$. Write $\ell_i(z)=\log(P_i(z)/Q_i(z))$ on common support. In $E\cap\{\ell_i>b+W\}$ the restarted $q$ probability is bounded by $e^{-W}P_i(E)/R$, by propagating the initial domination. In $E\cap\{\ell_i<b-W\}$ the restarted $p$ probability is at most $e^{-W}e^bQ_i(E)/R$. Change bias to $u$ on the **prefix** of this block only. The combined mass at any layer is at most $2B e^{-W/2}/\eta=\eta$ for $W=2\log(2B/\eta^2)$, since $R'\le R$. By Cauchy–Schwarz and the full variance estimate this costs another $a/4$. There is no union bound on repeated visits.

Thus $\sum m_z|A_z|\ge a/(2d)$ inside the odds window. Cube this sum and use Hölder on the cube roots of $m_z A_z^2$, $m_z^2|A_z|$ and one. At least $r_0^2(a/2)^3d^{-3}$ sensitive nodes are necessary. Absorbed states have zero sensitivity.

### Two packings and a control

Use $b=0,3W,6W,\ldots\le L/32$. The windows are disjoint because the likelihood ratios are those of the **original** test, not of its block restarts. For a given weight the blocks have disjoint pre-bit layers. We need at least $c'_C L^2d^{-3}$ live nodes per good pair, with $c'_C=r_0^2(a/2)^3/(96W\cdot32\log(4B))$. Integrate the number of states reporting both endpoints, not the chosen witnesses. Each state at layer $i$ contributes length at most $Cw_i$. Hence
$$c'_C L^2d^{-3}/8\le C\sum_{m\le i<n} S_iw_i\le 2C\sqrt{nL}\max_{i<n}S_i.$$
This gives $c_C=c'_C/(16CD^3)$. As a reverse check, even if all the paths coalesce, the per-layer tails above cost only $\eta$ of restarted mass because the two factors $R'$ and $1/R$ occur in the same block. Counting with the restarted likelihood ratio instead would invalidate the packing. The two factors of $L$ come from different resources: decreases and distinct odds.

A universal width multiplier suffices with linear peak. Store the exact count $k$. At $2^j\le t<2^{j+1}$ put $u_j=\lceil\log_2(j+2)\rceil$, $b_j=\lceil\sqrt{4\cdot 2^j u_j}\rceil$ and report $[(k-b_j)/t,(k+b_j)/t]\cap[0,1]$. Public time fixes all thresholds; overwrite the count, emitting endpoints successively with a phase flag. Only a constant factor of temporary states is needed. For a signed centered sum the log mgf per bit is at most $\lambda^2/8$ by tilted variance. Stop its exponential supermartingale at crossing or $2^{j+1}$ and optimize: each tail costs at most $e^{-4u_j}\le(j+2)^{-5}$. Twice the sum is at most $3/32$. Since $u_j\le2L_t$, length is at most $8w_t$ including rounding, even on failures. No reset at seams. Multiplying two exact inner and outer vote counters does not by itself save states; the lower bound does not presume that architecture.

**Credit.** [Dossier references](../unassigned/anytime-memory.md#sources): Hughes [6] pp. 2–3 already supplies the graph spread and Hölder step, Howard et al. [3] Theorem 1 supplies geometric time-uniform spending, and Wu et al. [5] §2 study a fixed Gaussian horizon. None of those steps as stated packs one common surviving experiment across both odds and means. Priority for that combination is unresolved. No lower bound at every horizon follows from the first-miss subsequence.
