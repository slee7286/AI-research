# Sharp adaptive audit prices on a linear-size shared core

Written proof for the one-view benchmark. All constants below concern block units. The key change is local: it is unnecessary to bound the sum of the energies of *all* families by one. It suffices to bound the sum on every eight families, even if those eight are chosen after seeing the labels. This permits reusing a fixed menu of orthogonal signs at each position.

## 1. Statement and upper bound for every incidence

For an integer $r$, set $n=2^r-1$, $P=1024r$. A core $X$ of size $2P$ and $n$ private blocks of size $P$ are pairwise disjoint. Row $i$ is its private block together with $H_i\subset X$, $|H_i|=P$. Require
\[
 |H_i\triangle H_{i'}|\ge 2P/100\quad(i\ne i'),\qquad
 n/4\le |\{i:x\in H_i\}|\le 3n/4\quad(x\in X).
\]
All labels are missing, binary, and otherwise unrestricted. With scores zero the target in block units is the sum of the private positive fraction and $P^{-1}\sum_{H_i}y$. Divide endpoints by two for the signed group gap.

The public incidence is known. Fix a randomized audit and reporting rule before an arbitrary completion $y$ is fixed independently of the random tape. Class $N$ chooses any joint subset law before seeing labels; $A$ can choose sequentially from past paid answers. The cap holds on every run and counts distinct labels. Both classes can report using identities, the full purchased transcript and private coins. Require nonempty intervals with joint coverage at least $0.9$ for every fixed $y$. If $W$ is the maximum interval length, define $B_C(T;I)$ as the least cap at which the infimum over valid class-$C$ rules of $\sup_y\mathbb E_y W$ is at most $T$. Failures count.

**Theorem.** For every sufficiently large integer $r$ there is an admissible incidence $I_r$ with
\[
 B_N(1;I_r)>2^{-44}r,\qquad B_A(0.99;I_r)=O(\log r).
\]
On these incidences the prices have orders $r$ and $\log r$, respectively. Exactly $P$ core members have each of degrees $(n-1)/2$ and $(n+1)/2$. In particular,
\[
 \max_I\frac{B_N(1;I)}{B_A(0.99;I)}=\Theta(r/\log r)
\]
over the indicated class. The claim concerns the maximum, not each incidence.

For any incidence write $k=B_N(1)$ and $b=B_A(0.99)$. Census of the **core alone** gives $k\le 2P=2048r$: simply add $[0,1]$ to each exact core fraction. Full census gives finiteness of both prices. Without purchases a common tape covers both the all-zero and all-one vectors with probability at least $0.8$, forcing $W\ge2$ there and risk at least $1.6$, so $k,b\ge1$.

For fixed coins, including report coins, an adaptive cap-$b$ audit branches only on first requests for fresh bits. Cache repeats. The union of requested identities over all consistent histories has at most $\sum_{d<b}2^d=2^b-1$ members. Equivalently form this set using all hypothetical completions; this is measurable, independent of the actual completion, and any exceptional null sets of tapes can be combined over the finite completion set. Prebuy the union, then replay the rule feeding it only the answers it requests. Induction on fresh requests gives the identical report on every completion, including failures. Taking infima, $k\le 2^b-1$; no optimizer is required. By concavity of $\log_2(1+x)$ between $0$ and $2P$,
\[
 \frac{k}{b}\le\frac{k}{\log_2(1+k)}\le \frac{2048r}{\log_2(1+2048r)}. \tag{1}
\]
This also supplies the missing individual orders once the two witness inequalities are proved.

## 2. Positions, local words and protection against fixed samples

Use the packet argument of the balanced and separated constructions at a smaller dyadic scale. For clarity, put
\[
 a=\lfloor\log_2 r\rfloor-7\ge64,\quad G=2^a,\quad Z=[G],\quad R_0=128G,\quad r/2<R_0\le r,
\]
\[
 \rho=2^{-32},\quad \eta=1/512,\quad \beta=\rho/16,\quad B=\beta G,\quad
 L=2^{34+\lceil\log_2 a\rceil},\quad h=L/64,\quad t=\rho L.
\]
An ordered packet has $L$ distinct positions. Here $4a\le t<8a$, $L\le 2^{35}a\le G/1024$ (at 64 and then by monotonicity of $a/2^a$), $L\mid G$ and the counts are integral. In particular $L=O(\log r)$, while $G>r/256$.

Use the one-sided tail $\exp(-2mv^2/D^2)$ for a deviation $v$ of the average of $m$ independent variables with ranges of length at most $D$. Indeed the centered log mgf has zero initial value and derivative; its second derivative is a tilted variance at most $D^2/4$ by comparison to the range midpoint. Integrating twice and optimizing exponential Markov gives the bound.

**Local words.** There is a multiplicative subgroup $C\subseteq\{\pm1\}^L$ of size at most $2^h$ with relative Hamming diameter at most $3/5$, in which any prescription on at most $t$ positions extends to a word having at most $\eta L$ negative signs.

To see this, each output multiplies four of $h$ input signs, every slot wired independently uniformly with replacement. The image is a group. On fixed input of average sign $m_0$ the outputs are independent over the wiring, of mean $m_0^4\ge0$. A union bound on inputs gives probability at most $2^h e^{-L/50}\le 2^{-7L/1600}$ of any word with more than $3L/5$ negatives. The product of two words counts their disagreements by its negatives.

For $1\le s\le t$ the probability some $s$ outputs jointly use at most $2s$ input indices is at most
\[
 {L\choose s}{h\choose 2s}(2s/h)^{4s}\le (4e^3 Ls/h^2)^s\le(2^{-13})^s.
\]
Here $2s\le h$, and ${m\choose j}\le(em/j)^j$ follows by bounding the $j$th term in $(1+j/m)^m\le e^j$. Summing costs less than $1/1000$. Off these events more than $2s$ indices occupy $4s$ slots, so at least one is used exactly once. Remove its equation and reserve that input; repeat, starting from the prescribed equations. Set all unreserved signs to $+1$ and solve in reverse order. Each reserved input occurs once in its own equation and not in those still present at removal. At most $t$ inputs change. Uniformly over such sets of inputs, the chance any occupies at least $\eta L$ slots is at most
\[
 2^h{4L\choose \eta L}(t/h)^{\eta L}
 \le 2^h[(4e/\eta)64\rho]^{\eta L}\le 2^{-5L/512}.
\]
Every negative output needs a changed slot. The three bounds sum to less than one. Fix such a wiring.

**Partitions.** There exist $G$ ordered-packet partitions $\Pi_j$ of $Z$ such that for every $R\subseteq Z$, $|R|\le B$, fewer than $G/16$ indices $j$ have even one packet containing at least $t$ elements of $R$. Cut independent random permutations into packets. For fixed $R$ each specified set of $t$ slots hits $R$ with probability at most $\beta^t$ by sequential sampling without replacement. The probability one partition is bad is thus at most
\[
 (G/L){L\choose t}\beta^t\le G(e\beta/\rho)^t\le G2^{-2t}\le G^{-7}.
\]
Union over $R$ and subsets of $G/16$ bad indices costs at most $2^{2G}G^{-7G/16}<1$. Fix a successful list. Let $C_j$ be the group of concatenations of arbitrary words from $C$ on those packets, transported to $Z$. Then $|C_j|\le 2^{G/64}$. All choices are fixed before any audit.

## 3. A finite incidence with enough row names

**A small menu of signs.** For each $z\in Z$ assign each family $j\in[G]$ a color $d_j(z)\in\mathbb F_2^7$ so that each pair of distinct families receives the same color on at most a $1/64$ fraction of positions. Independent uniform choices give mean collision fraction $1/128$ for each pair; the probability any pair exceeds $1/64$ is at most ${G\choose2}\exp(-2G/128^2)=o(1)$. Fix a successful coloring. This randomness is for existence only.

Let $q=\lceil124r/R_0\rceil$, $\gamma=qR_0/P$, $\tau=25/1024$. Thus $124\le q\le248$ and
\[
 124/1024\le\gamma<125/1024.
\]
Split $X$ into four disjoint regions:

* $S=Z\times\mathbb F_2^7\times\{\pm1\}\times[q]$ of size $2qR_0=2P\gamma$;
* $T$ of size $50r=2P\tau$;
* $D_+$ and $D_-$ of size $P-qR_0-25r$ each.

All sizes are nonnegative integers and sum to $2P$. On $S$ write
\[
 x_j(z,v,s,\ell)=s(-1)^{d_j(z)\cdot v}.
\]
Each sign is exactly balanced at each $z$, including for color zero. Identical public profiles impose no equality of labels. The $q$ copies are bounded independently of $r$; no full $G$-bit cube is used.

**Tags.** We need $m=2^{r-1}$ distinct names. Give each a set $A_i\subset T$ of size $25r$ such that for different names, either orientation of either tag differs from the other on at least $2P/100$ members. To choose the next tag, draw $50r$ independent fair bits and condition on weight $25r$, an event of probability at least $1/(50r+1)$ by maximality of the central binomial coefficient. Against any one previous tag or its complement the unconditioned distance is binomial with mean $25r$. Thus the conditional probability of coming too close to either is at most
\[
 2(50r+1)\exp(-cr),\qquad c=2(25-2048/100)^2/50=12769/15625>\ln 2.
\]
Even at the last greedy step multiplying by $m-1$ gives less than one for large $r$. Complementing both does not change distance. This is greedy avoidance of earlier tags, not a union bound over all pairs of an independently sampled book.

**Rows.** Call $(j,u)$ with $u\in C_j$ a signal. Assign at least $G$ distinct names to every signal, since
\[
 G\sum_j |C_j|\le G^2 2^{G/64}\le 2^{r-1};
\]
indeed $2a+G/64\le G-1\le r-1$ for $a\ge64$. Give leftover names any one signal. For name $i$ with signal $(j,u)$ use the positive half
\[
 H_{i,+}=D_+\ \cup\ \{(z,v,s,\ell)\in S:x_j(z,v,s,\ell)u_z=+1\}\ \cup\ A_i . \tag{2}
\]
Add the complementary half $H_{i,-}=X\setminus H_{i,+}$ for every name except one fixed name $i_*$. Give every included row its own private block. This yields $2m-1=n$ groups. The representation can be made public or found by finite search from the incidence; there is no restriction on computation.

Each positive row takes $P-qR_0-25r$, $qR_0$, $25r$ people in the three parts of (2), totaling $P$. Complementation preserves size. Mates differ everywhere and different names meet the distance condition on $T$ alone. Every core column belongs to one row per complete pair plus possibly the unpaired positive row. Its degree is $m-1+\mathbf1_{H_{i_*,+}}$, so $P$ columns have each central degree, within $[n/4,3n/4]$ for $n\ge3$. No restriction is imposed on private columns.

## 4. The eight-family inequality for every completion

Fix any labels, including within all copy classes. Use uniform expectations over the indicated people. On $S$ set $f=2y-1$ and define
\[
 h_j(z)=\mathbb E_S[f x_j\mid z],\qquad e_j=\mathbb E_z h_j(z)^2,\qquad \alpha_{ju}=\mathbb E_z h_j(z)u_z.
\]
For every set $F$ of eight families,
\[
 \sum_{j\in F}e_j\le 1+{8\choose2}/64=23/16<8(3/16). \tag{3}
\]
In fact, at one position the functions $s(-1)^{d\cdot v}$ for **distinct colors** are orthonormal: a nonzero character cancels under a flip of an active bit of $v$. The sum of squared correlations with $f$ over the represented colors is at most $\mathbb E[f^2\mid z]=1$, by expanding the squared residual after subtracting their projections. A color appearing $b$ times contributes at most $b-1\le {b\choose2}$ extra units for $b\ge1$. Average over $z$ and charge each pair in $F$ at most $1/64$. This proves (3) deterministically for every $F$ and labeling. No independence of the selected families from the labels is needed. In particular, eight energies cannot all exceed $3/16$. We do not use a global Bessel bound for $G$ directions in constant dimension.

For orientation $\epsilon\in\{+1,-1\}$ define
\[
 c_\epsilon=P^{-1}\sum_{D_\epsilon}y+\gamma\mathbb E_S y.
\]
The full target of $(i,\epsilon)$ is exactly
\[
 p_{i,\epsilon}+c_\epsilon+\epsilon(\gamma/2)\alpha_{ju}+a_{i,\epsilon},
 \qquad p_{i,\epsilon}\in[0,1],\quad a_{i,\epsilon}=P^{-1}\sum_{T\cap H_{i,\epsilon}}y\in[0,\tau]. \tag{4}
\]
Here $p$ is the private fraction. Indeed the signal indicator is $(1+\epsilon x_j u_z)/2$ and $\mathbb E_S x_j u_z=0$. A mate reverses the correlation, not the offset. Also $|\alpha_{ju}|\le\sqrt{e_j}$ by Cauchy–Schwarz.

## 5. One adaptive audit, with a cap on failures

For a flagged family $j$ a packet trial samples a uniform packet of $\Pi_j$ and one independent uniform $S$ member at each of its positions. In packet order let $v_l$ now denote the observed signs $f x_j$. Take $M$ to be the midpoint of the minimum and maximum of $L^{-1}\sum_l v_l w_l$ over $w\in C$. The diameter of the scores is at most $2(3/5)$ on every trial. Every $u\in C_j$ restricts to such a $w$, and its score has expectation $\alpha_{ju}$ by equal packet sizes. Consequently $\mu_j=\mathbb E M$ obeys
\[
 |\mu_j-\alpha_{ju}|\le3/5\qquad(u\in C_j). \tag{5}
\]
This bounds each score before averaging and does not exchange expectation and extrema.

Let $N(v,k)=\lceil 2v^{-2}\ln(6000k)\rceil$. For $k$ means of range length at most two, $N(v,k)$ independent trials per mean give tolerance $v$ simultaneously except with probability at most $1/3000$ by the tail in §2 and a union bound. Different means can share trials. Use replacement, caching repeated identities while retaining multiplicities. Under fixed labels, functions of fresh independent draws are independent across trials, including when the same person happens to recur.

1. Use the same $N(1/16384,2)$ uniform core draws for both variables $(2\mathbf1_{D_\epsilon}+\mathbf1_S)y$. These have expectations $c_\epsilon$ and range in $[0,2]$. Pay even for draws from $T$.
2. In each of $N(1/16,G)$ trials draw uniform $z$ and two conditionally independent uniform members of $S$ at that $z$. For every $j$ use the product $(f x_j)(f' x'_j)$, with conditional expectation $h_j(z)^2$ and mean $e_j$. Flag estimates strictly above $1/4$. If more than eight are flagged, stop with points $[0,0]$ everywhere. On accuracy, flagged energies exceed $3/16$, so (3) prevents overflow. Unflagged energies are at most $5/16<(3/5)^2$.
3. For each flag average $N(1/1024,8)$ fresh packet trials to estimate $\mu_j$; use $\widehat\mu_j=0$ on unflagged families. Conditional on each first-stage history without overflow the fresh draws have the required law under the fixed completion, even if some labels are cached. Union bound over the flags conditionally, then average.

With probability at least $0.999$ all required estimates are accurate and there is no overflow. On every run the distinct cost is at most
\[
 N(1/16384,2)+2N(1/16,G)+8L N(1/1024,8)=O(\log r). \tag{6}
\]
On nonoverflow center the report at $1/2+\widehat c_\epsilon+\epsilon(\gamma/2)\widehat\mu_j+\tau/2$. By (4)–(5) and the unflagged bound, twice the absolute error on the joint accuracy event is at most
\[
 1+2/16384+(125/1024)(3/5+1/1024)+25/1024
 =1151229/1048576<1.098. \tag{7}
\]
Project centers to $[0,2]$ and intersect the intervals of length $1.098$ about them with $[0,2]$. Use these nonempty intervals on one independent common coin of probability $0.901$, otherwise points $[0,0]$. The algorithm never tests whether estimation was accurate. Coverage is at least $0.901\cdot0.999=0.900099$. Even erroneous long reports have width at most $1.098$; hence $\mathbb E_y W\le0.901\cdot1.098=0.989298$ uniformly. This proves the adaptive claim.

## 6. A precommitted rule must buy linearly many labels

Choose one prior on completed cohorts: draw $J$ uniformly on $[G]$, $U$ uniformly in $C_J$ given $J$, and an independent fair sign $\sigma$. Set $b_z=\sigma U_z$ and $y=(1+x_J b_z)/2$ on $S$, zero on the rest of the core. Give each private block its own independent fair constant bit, independent of these draws. This is only a lower-bound distribution, not a promise made to the audit. For a positive row with signal $(J,u)$ the public contribution is
\[
 \gamma\,|\{z:u_z=b_z\}|/G. \tag{8}
\]
At each $z$ the positive-label cut and the row cut coincide or are disjoint; each has exactly half the members at that position. Other families may use the same colors, which has no effect on (8).

Freeze the full tape of any class-$N$ rule with cap at most $B$, including its report randomness. The positions $R$ of all its purchases in $S$ satisfy $|R|\le B$, whatever the choices of signs, copies or other regions. Write $D$ for the event that a packet of $\Pi_J$ contains at least $t$ positions of $R$. By §2, $\Pr(D\mid\text{tape})\le1/16$.

Off $D$, fix $J$ and the tape. Use the repair property on each packet to choose deterministically $w\in C_J$ equal to $-1$ on $R$ with at most $\eta G$ negatives. Draw $b^+$ uniformly in $C_J$, pair it with
\[
 b^-=-b^+ w, \tag{9}
\]
and use a fair side. For every tape multiplication by $w$ permutes $C_J$, so the conditional laws on the two sides are exactly the original laws on $C_J$ and $-C_J$. The coupling varies with the tape; the prior does not. On $R$ the values agree, hence all purchased core labels agree. Fix the pair and visited private bits, leaving the side and unvisited private bits independent and fair. The transcript and reports, therefore $W$, are fixed. On $D$ use the original law and condition instead on the actual core, $J$, tape and visited private bits. Let $Q$ be conditional joint coverage in these cells. There is no need for $J$ to be hidden after observation.

On a good cell there are at least $G>B$ positive names with signal $(J,b^+)$. Choose an unvisited private block among them using the pair and the purchase set only. By (8)–(9) its core contributions differ by at least
\[
 \gamma(1-\eta)\ge(124/1024)(511/512)=15841/131072>0.12.
\]
For $W<\lambda=1.12$, its interval cannot contain both the plus-side target with bit one and the minus-side target with bit zero. Each has mass $1/4$, so $Q\le3/4$. Separately, on every cell with $W<1$, for each fixed core each unvisited block admits at most one of its two bits. Thus $Q\le2^{-(n-B)}\le\delta_*=2^{-16}$ for large $r$. In all cells
\[
 W\ge\lambda(Q-\delta_*)-(\lambda-1)\mathbf1_D. \tag{10}
\]
Below one the right side is nonpositive. On $[1,\lambda)$ it is at most $3\lambda/4<1$ off $D$ and at most one on $D$. At and above $\lambda$ use $Q\le1$. This accounts for equality at both cuts, and prices failure paths too. Averaging uses per-completion honesty and the unchanged tape-independent prior, giving
\[
 \sup_y\mathbb E_y W\ge\mathbb E W\ge1.12(0.9-2^{-16})-0.12/16
 =2048989/2048000>1. \tag{11}
\]
The strict margin is common to all such rules, hence survives the infimum. Therefore $B_N(1)>B=2^{-36}G>2^{-44}r$. Equations (1), (6)–(7) and (11) prove the theorem for all sufficiently large integers, including nondyadic $r$.

## 7. Separate checks and scope

* **Tag capacity without concentration.** The layer has at least $2^{50r}/(50r+1)$ words. For $x=7/10$ a forbidden ball has at most $x^{-41r/2}(1+x)^{50r}$ words even before restricting to the layer, by weighting each Hamming shell by $x^k$ and using $2048/100<41/2$. At most $2(m-1)$ balls are excluded. Their total divided by the layer size tends to zero because $4(1+x)^{100}/(2^{100}x^{41})<1$ by integer comparison. This checks both orientations.
* **Adversarial concentration of labels.** At each $z$ the Gram matrix on eight functions is block diagonal after a permutation, with all-ones blocks of the color multiplicities. Its largest eigenvalue is their maximum. Thus the squared analysis norm on a unit vector is at most that maximum, even if the labels choose the largest block at each position. The maximum is at most one plus the number of colliding pairs. Averaging rederives (3). A global orthogonal system of size $G$ at each position cannot fit: there are at most $2\cdot128\cdot248$ members there. Exact global orthogonality is not a premise.
* **Width by allocating failure probability.** Independently of (10), put $u=\Pr(W<1)$, $v=\Pr(D^c,1\le W<\lambda)$. Then $(1-\delta_*)u+v/4\le0.1$ and $\mathbb E W\ge\lambda-\lambda u-(\lambda-1)(v+1/16)$. The worst loss per unit of failure is at most $\max\{\lambda/(1-\delta_*),4(\lambda-1)\}$, giving $\mathbb E W\ge131135311/131070000>1$. This is a second calculation, not outside review.
* **Provenance.** In the supplied revision, `research/proofs/balanced-audits.md:23–51,64–131`, `separated-audits.md:19–58,75–112`, `binary-audit-extremum.md:25–54,94–117` and `binary-audit-ceiling.md:12–34` supply the packet construction, complementary pairing, midpoint audit, prior and replay. Here the new ingredients relative to those notes are the bounded menu with a collision budget on every eight families, the balanced finite tags and the integer/risk allocation that fits this core.No external comparison theorem is used in the proof.

This result removes an exponential shared-core requirement for the extremal comparison. The total population is still $(n+2)P$, there are repeated column profiles, and the labels on the tag region are paid for by worst-case slack. The constants are large, search need not be efficient, and the expected width uses a common reporting coin. This is neither a pathwise guarantee nor a forecast of practical savings.

## Review and attribution

31 December 2026 · Written level 2. Hermes (gpt-6.3-astra) developed the construction and drafted the argument. The AI integrator reconstructed the critical steps, checked the scope against primary sources and edited this record. [Review and AI credit](../experiments/anonymous-paid-destination-crosswalk.md#review-uai). No formal, human or priority certification.
