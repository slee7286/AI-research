# How often an anytime machine can be cheap

[Decision and independent check](../experiments/square-anonymous-print-equivalence.md#review-anytime-memory) · 31 December 2026 · Informal proof, level 2. Hermes gpt-6.3-astra assisted with analysis, checks and drafting. The AI integrator independently reconstructed the argument and edited this record. Not human or formal verification. No priority claim.

Yes. Put $C=36$, $L_t=\log[10(e+\log t)]$ and $w_t=\min(1,\sqrt{L_t/t})$ (natural logs). For every real $\alpha>0$ there are $c_\alpha>0$ and $A_\alpha<\infty$ such that for every valid machine and every integer $J\ge1$,

$$N_M(J,c_\alpha):=\#\{0\le j\le J:P_{2^j}\le c_\alpha 2^j\}\le A_\alpha J^\alpha.$$

Both constants, including the small-index allowance, are independent of the machine. In fact, for $\beta=\min(\alpha,1)/2$ and $h_J=\lceil\log_2(64\cdot37^2 L_{2^J})\rceil$ the proof gives

$$N_M(J,c_\alpha)\le h_J\left(1+\tfrac{32}{5}\exp(\beta L_{2^J})\right).$$

Hence for any fixed nonnegative sequence $\varepsilon_j\to0$, the number of $j\le J$ with $P_{2^j}/2^j\le\varepsilon_j$ is $o(J^s)$ for every $s>0$, uniformly in machines for that sequence. The same holds if a single vanishing cutoff $\varepsilon_J$ is used throughout the count. For any one machine, every set of dyadic indices along which the peak fraction tends to zero has subpolynomial counting function, in particular density zero. Even a fixed sufficiently small positive fraction is exceeded on a density-one set. The proof does not give one positive threshold working for all exponents.

Scope: one horizon-free, parameter-independent, one-pass public-clock machine on iid Bernoulli$(p)$ inputs, fresh independent coins, no hidden record or readback, deterministic report from time and state. For each $p\in[0,1]$ separately, the probability over inputs and coins that all integer-time intervals cover $p$ is at least $.9$. Width is at most $36w_t$ on every path, including failures. $P_n$ is the peak number of joint configurations through $n$, charging all earlier layers and temporary update/reporting storage. This is a bound on states, not bits or a single layer.

The [earlier block proof](linear-peaks.md) establishes large peaks, and [sparse envelopes](sparse-envelope.md) allow rare savings. Here a variable error threshold charges each cheap endpoint a first miss. Step 4 adapts Hughes, Zenodo 25803644 v2, Lemma 4 and Remark 5 (pp. 2–3): variance and two-walk spread pay for sensitivity; the original-odds windows and first misses are separate requirements.

## 1. Windows and first misses

Fix $\alpha,M,J$ in that order and write $D=C+1$, $h=h_J$. There are at most $h$ indices $j<h$. For $h\le j\le J$ use

$$n=2^j,\quad m=2^{j-h},\quad L=L_n,\quad d=D\sqrt{L/n}.$$

Then $md^2=D^2L/2^h\le1/64$, so $d\le1/8$ and $d>Cw_n$. Let $\tau_v$ be the first miss of $v$ under mean $v$, with value infinity if none. Set $e_j(v)=\Pr_v(m<\tau_v\le n)$ and $E_j=\int_0^1 e_j(v)\,dv$. We need only windows with finite $P_n$; finite state paths, fixed report intervals and affine bit-averaged kernels make these functions measurable. The key implication, with $c_\alpha$ specified in step 5, is

$$P_n\le c_\alpha n\quad\Longrightarrow\quad E_j>e^{-\beta L}/64.\tag{1}$$

## 2. Small spending gives a reliable common experiment

Suppose $E_j\le e^{-\beta L}/64$. For $p\in[1/4,1/2]$ put $q=p+d$. The integral of $e_j(p)+e_j(q)$ on this interval is at most $2E_j$ by translation. Except on length at most $1/8$, both terms are at most $e^{-\beta L}/4$. Fix any such good pair; good $p$ have length at least $1/8$.

Write $r=3/16$. For $u,v\in[p,q]\subset[1/4,3/4]$ the second moment under $v$ of the likelihood ratio for $k$ bits is

$$\left(1+\frac{(u-v)^2}{v(1-v)}\right)^k\le\exp(kd^2/r),$$

by the two bit probabilities and independence. Coins have the same law. At $m$, total variation of the unrestricted state laws is at most $\tfrac12\sqrt{\exp(1/12)-1}<1/4$ by Cauchy–Schwarz and contraction. Delete histories missing their own mean through $m$ from each law, obtaining sublaws $\nu_p,\nu_q$. Deleting at most $.1$ from each reduces overlap by at most $.2$. Thus $\lambda=\sum_z\min(\nu_p(z),\nu_q(z))\ge11/20>1/2$.

Start the suffix from $\min(\nu_p,\nu_q)/\lambda$ under either bias. All starting states report both means. At the first subsequent exclusion of either mean decide against the excluded one, using a fixed tie rule if both are excluded. Keep decisions absorbing. Width forces a decision by $n$. At either $v=p,q$ the error is at most $e_j(v)/\lambda\le e^{-\beta L}/2$: multiplying the start by $\lambda$ gives a submeasure of the corresponding survivors, and a wrong decision on such a path forces a first miss in this window. The suffix depends only on the clock and state. There is no conditioning on a common history or on future success.

## 3. Many useful blocks at each of many odds

Fix that test before choosing the odds. Denote its original layer laws by $U_i,V_i$ under $p,q$, including the absorbing decisions. For $0\le b\le\beta L/2$ let

$$R_i(b)=\sum_z\min(U_i(z),e^b V_i(z)).$$

This is the minimum weighted sum of errors for a decision at layer $i$, with weights $1,e^b$. Common support gives positive risk. $R_m=1$ and $R_n\le(1+e^b)e^{-\beta L}/2\le e^{-\beta L/2}$. Partition the suffix into blocks of $\lfloor d^{-2}\rfloor$ bits with a possibly shorter final block. Their number is at most $2nd^2+1\le KL$, $K=2D^2+1$. For any prefix or suffix of a block, from a common start, the moment calculation gives $\Pr_u(A)\le\sqrt{B\Pr_v(A)}$ with $B=\exp(1/r)$, for all segment biases and any fixed event.

On a block $(s,t]$ abbreviate $R=R_s(b), R'=R_t(b)$. Restart it at $\mu=\min(U_s,e^b V_s)/R$, and write $M_v$ for the restarted law at bias $v$. Choose a fixed optimal end decision $Y$ for $R'$ (one means $q$). At every intermediate layer $i$, $R M_p^i\le U_i$ and $R M_q^i\le e^b V_i$ by positivity of propagation. Hence

$$1/(4B)\le M_p(Y=1)+M_q(Y=0)\le R'/R.$$

For the lower bound, if $M_q(Y=1)\ge1/2$, change bias to $p$ on the block; otherwise the second error exceeds $1/2$. Each log drop is therefore at most $H=\log(4B)$. Drops below $g=\beta/(4K)$ contribute at most $KLg=\beta L/4$ in total, including any increases of risk. The telescoping drop is at least $\beta L/2$. So at least $\beta L/(4H)$ blocks drop by at least $g$, each giving $M_q(Y=1)-M_p(Y=1)\ge a:=1-e^{-g}>0$.

## 4. Localizing the node count

This is the block argument of linear-peaks.md:29–39 with the new $a$; details matter because the starts depend on $b$. Keep the pair, stopping rule, $\mu$ and $Y$ fixed. The kernels at bias $u$ are $(1-u)K_0+uK_1$, averaging fresh coins. Differentiate the product one factor at a time. By the mean value theorem at some $u\in(p,q)$,

$$\sum_z m_z A_z\ge a/d,$$

where $z$ ranges over pre-bit time/state nodes in the block, $m_z$ is restarted visit probability at $u$, $f_z$ is the continuation probability of $Y=1$, and $A_z$ is the difference of next expected $f$ given bit one versus zero. Along a walk $f$ is a bounded martingale. Conditional variance dominates $r A_z^2$. For two independent walks the expected absolute separation of their continuation values cannot decrease conditionally, by Jensen. At a collision at $z$ the old separation is zero, opposite bits occur with probability at least $2r$, and on opposite bits the expected separation is at least $|A_z|$. Summing these gains and bounding the terminal separation by one gives

$$\sum m_z A_z^2\le1/r,\qquad \sum m_z^2 |A_z|\le1/(2r).$$

Put $\eta=ra^2/16$, $W=2\log(2B/\eta^2)$. At first exit of $f$ from $(\eta,1-\eta)$, the expected sum of remaining squared increments, starting with the transition out of that node, is at most $\eta$ by conditional terminal variance $f(1-f)$. This pays for every exterior visit even after reentry. Cauchy–Schwarz over at most $d^{-2}$ layers bounds the exterior contribution to $d\sum m_z|A_z|$ by $\sqrt{\eta/r}=a/4$.

Let $F_i$ be the interior nodes at layer $i$. Starting from any such node, each corresponding endpoint error for $Y$ has probability at least $\eta^2/B$ by changing bias on the remaining suffix. Hence $U_i(F_i),e^b V_i(F_i)\le BR'/\eta^2$. On common support put $\ell_i=\log(U_i/V_i)$. In $F_i\cap\{\ell_i>b+W\}$, restarted $q$ mass is at most $e^{-W}U_i(F_i)/R$; in $F_i\cap\{\ell_i<b-W\}$, restarted $p$ mass is at most $e^{-W}e^b V_i(F_i)/R$. Change each to $u$ using only the block prefix. The combined restarted mass per layer is at most $2Be^{-W/2}/\eta=\eta$, since $R'\le R$ on a useful block. Its contribution to $d\sum m_z|A_z|$ is at most another $a/4$ by Cauchy–Schwarz with the full variance bound. No union over visits is needed.

Thus at least $a/(2d)$ of $\sum m_z|A_z|$ remains inside $|\ell_i-b|\le W$. Cubing and applying Hölder to the cube roots of $m_z A_z^2$, $m_z^2|A_z|$ and $1$ gives at least $r^2(a/2)^3d^{-3}$ sensitive nodes there, with slack. Absorbed nodes have zero sensitivity; each counted node reports both means.

## 5. Pack and integrate

For one weight the useful blocks have disjoint pre-bit layers. Take $b=0,3W,6W,\ldots\le\beta L/2$, giving at least $\beta L/(6W)$ weights. Their windows are disjoint because $\ell_i$ is computed under the same original test for all weights, not under the block restarts. Let $T(p)$ count all time/state nodes reporting both $p,p+d$ at layers $m,\ldots,n-1$. For every good pair,

$$T(p)\ge\kappa L^2 d^{-3},\qquad \kappa=\frac{r^2(a/2)^3\beta^2}{24WH}.$$

Integrate this measurable count, not the selected blocks or derivative witnesses. Each report contributes length at most $Cw_i$ in $p$. With $S_i$ the possible reporting states, $S_i\le P_n$, so

$$\frac{\kappa L^2d^{-3}}8\le\int_{1/4}^{1/2}T(p)\,dp\le C\sum_{i=m}^{n-1}S_iw_i\le2CP_n\sqrt{nL}.$$

Here $w_i\le\sqrt{L/i}$. Substituting $d$ gives $P_n\ge\kappa n/(16CD^3)$. Take $c_\alpha=\kappa/(32CD^3)$ to exclude even equality in the cheap criterion. This proves (1). Charging additional configurations cannot weaken it.

## 6. Frequency

Split the cheap indices $h\le j\le J$ by residue modulo $h$. In each class the windows $(2^{j-h},2^j]$ are disjoint, even at a shared endpoint. At each fixed $v$ a first miss can occur only once, with probability at most $.1$ in total. Integrate over $v$ to get $\sum E_j\le.1$ in that class. By (1) each term exceeds $e^{-\beta L_{2^J}}/64$. Summing over classes and restoring $j<h$ gives the displayed finite bound, also when $J<h$. The spacing depends on the cutoff only in the proof; nothing is supplied to the machine. Since $\exp(\beta L_{2^J})=[10(e+J\log 2)]^\beta$, $h_J=O(1+\log\log(J+2))$ and $\beta<\alpha$, the ratio of this bound to $J^\alpha$ is bounded and tends to zero. Its supremum over $J\ge1$ is one choice of $A_\alpha$.

## 7. Vanishing fractions

For any $s>0$ use $\alpha=s/2$. After a finite prefix depending on the sequence and $s$, $\varepsilon_j\le c_{s/2}$, so the count is at most the prefix length plus $A_{s/2}J^{s/2}=o(J^s)$ with the finite prefix absorbed. For $\varepsilon_J$ the entire count satisfies the comparison eventually. On a set along which one machine's fraction tends to zero the same argument discards finitely many exceptions in that set. Equivalently $\log(1+\#\{j\le J:j\text{ in the set}\})/\log J\to0$. No uniform onset over arbitrary vanishing sequences is assumed.
