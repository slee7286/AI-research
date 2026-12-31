# The sharp audit advantage with balanced columns and separated rows

Proof note for the one-view claim in `research/paper/uai/README.md:3` (benchmark `agenda.md:9–28`). The new step is to use only half the available row names for the hard family, then add almost all their complements. The complementary rows need a second estimated offset but no second search for important families. The sharp order, packets, tagging idea, width argument and ceiling come from the earlier notes; see §7.

## 1. Statement

Let $r$ be a positive integer, $n=2^r-1$, $P=2^{r+r^2-1}$. Row $i$ consists of its own private block of $P$ people and a public $P$-subset $H_i$ of the same $2P$-person core $\mathcal X$. The private blocks and core are mutually disjoint. All labels are missing, binary, and all scores are zero. In block units the target is the sum of the private and public-half positive fractions; dividing interval endpoints by two gives intervals for signed group gaps. Require
\[
 |H_i\triangle H_{i'}|\ge 2P/100\quad(i\ne i'),\qquad
 n/4\le\#\{i:x\in H_i\}\le 3n/4\quad(x\in\mathcal X).
\]

Choose the randomized rule before nature fixes any completion independently of the tape. Class $N$ preselects any joint subset law; $A$ can use earlier purchased labels. Pay for distinct identities under a hard cap on every run. Both may use public information, the entire purchased transcript and private coins to report nonempty intervals. For each fixed completion $y$, require joint coverage at least $9/10$. Let $W$ be the maximum length, including failures. Write $B_C(T;I)$ for the least cap where the infimum over valid class-$C$ rules on incidence $I$ of $\sup_y\mathbb E_y W$ is at most $T$.

**Theorem.** For all sufficiently large $r$, there is an admissible $I_r$ with exactly $P$ core people of degree $(n-1)/2$ and $P$ of degree $(n+1)/2$, for which
\[
 B_N(1;I_r)>2^{-37}r,\qquad B_A(0.99;I_r)=O(\log r).
\]
The two prices on this witness have orders $r$ and $\log r$, respectively. The maximum of $B_N(1;I)/B_A(0.99;I)$ over all the stated incidences is $\Theta(r/\log r)$.

## 2. Packet ingredients

Here and below $a=\lfloor\log_2 r\rfloor\ge64$, $G=2^a$, $Z=[G]$. Put
\[
 \rho=2^{-32},\quad \eta=1/512,\quad \beta=\rho/16,\quad B=\beta G,
 \qquad L=2^{34+\lceil\log_2 a\rceil},\quad h=L/64,\quad t=\rho L.
\]
Then $4a\le t<8a$, $L\le 2^{35}a\le G/1024$ (check at 64 and use the decrease of $a/2^a$), $L\mid G$, and all counts are integers. A packet is an ordered list of $L$ distinct positions. We give the details from `separated-audits.md` so the constants can be checked independently of the change to the rows.

We use the one-tail bound $\exp(-2mv^2/D^2)$ at deviation $v$ for the mean of $m$ independent variables of range length at most $D$. Indeed the centered log mgf has zero value and slope at zero; its second derivative is the variance under exponential tilt, at most $D^2/4$ by comparison with the range midpoint. Integrate twice, multiply mgfs and optimize the exponential Markov inequality.

**Patterns.** There exists a group $C\subset\{-1,1\}^L$ under coordinatewise multiplication with $|C|\le 2^h$, relative Hamming diameter at most $3/5$, and this repair property: any signs prescribed at at most $t$ positions extend to a word with at most $\eta L$ negatives.

Take $h$ input signs. Each output is the product of four inputs, wiring all slots independently and uniformly with replacement. The image is a group. For fixed inputs of mean $m_0$ the outputs are independent over the wiring, with mean $m_0^4\ge0$. The probability that some input produces more than $3L/5$ negatives is at most $2^h e^{-L/50}\le2^{-7L/1600}$. The product of two words converts disagreement into negatives.

For $1\le s\le t$ the probability some $s$ outputs jointly use at most $2s$ inputs is at most
\[
 {L\choose s}{h\choose 2s}(2s/h)^{4s}\le(4e^3 Ls/h^2)^s\le(2^{-13})^s,
\]
using $2s\le h$ and ${b\choose c}\le(eb/c)^c$. The sum is less than $1/1000$. Otherwise every nonempty collection of up to $t$ equations has an input appearing in exactly one slot: there are more than $2s$ inputs but only $4s$ slots. Remove its equation and reserve that input; iterate. Set all unreserved signs to $+1$ and solve in reverse. A reserved sign appears once in its own equation and nowhere in the equations still present when it was reserved. At most $t$ inputs change. Uniformly over all such input sets, the probability any occupies at least $\eta L$ slots is at most
\[
 2^h{4L\choose\eta L}(t/h)^{\eta L}
 \le 2^h[(4e/\eta)64\rho]^{\eta L}\le2^{-5L/512}.
\]
Every negative uses a changed slot. The three failure bounds sum to less than one. Fix a successful wiring.

**Partitions.** There is a list $\Pi_1,\ldots,\Pi_G$ of partitions of $Z$ into packets such that for every $R\subseteq Z$ with $|R|\le B$, fewer than $G/16$ partitions have a packet meeting $R$ at least $t$ times. Cut independent uniform permutations into packets. For fixed $R$, one partition is bad with probability at most
\[
 (G/L){L\choose t}\beta^t\le G(e\beta/\rho)^t\le G2^{-2t}\le G^{-7}.
\]
For any $t$ specified slots each conditional hit probability given previous hits is at most $|R|/G$. Union over all $R$ and all choices of $G/16$ bad partition indices costs at most $2^{2G}G^{-7G/16}<1$. Fix the list before the design. Let $C_j$ consist of all concatenations of words from $C$ in the packet order of $\Pi_j$, placed back on $Z$. It is a group with $|C_j|\le2^{G/64}$.

## 3. Complementing the family inside the row budget

Split the existing core into $S,T,D,E$ of respective sizes $2P\gamma,2P\tau,(1-\gamma-\tau)P,(1-\gamma-\tau)P$, with $\gamma=1/8$ and $\tau=21/1024$. Represent each $(x,z)\in\{-1,1\}^G\times Z$ in $S$ by $2^{r+r^2-3-G-a}$ people, and each $v\in\mathbb F_2^r$ in $T$ by $21\cdot2^{r^2-10}$ people. All exponents are nonnegative and the remaining sizes are integral. Equal public coordinates never constrain labels.

Use the $m=2^{r-1}$ vectors $i\in\mathbb F_2^r$ with first bit one as names. Give each signal $(j,u)$, $j\in[G]$, $u\in C_j$, at least $G$ names. This fits because
\[
 G\sum_j|C_j|\le G^2 2^{G/64}\le 2^{r-1}=m:
 \qquad 2a+G/64\le G-1\le r-1
\]
(the first inequality on exponents holds at $a=64$ and the right side grows faster). Assign leftover names any fixed signal. For a name with signal $(j,u)$ let
\[
 H_{i,+}=D\ \cup\ \{(x,z)\in S:x_j u_z=1\}\ \cup\ \{v\in T:i\cdot v=0\}.
\]
Include every positive row. Except for one fixed name $i_*$, also include $H_{i,-}=\mathcal X\setminus H_{i,+}$. Every included row gets its own private block, including the mates. This is $2m-1=n$ rows, not a doubling of the specified population. The representation is public, or can be found by finite search from the incidence. There is no computation charge.

* **Rows.** The positive row contains all of $D$, half of $S$ by sign symmetry for each $z$, and half of $T$ because $i\ne0$. Its size is $(1-\gamma-\tau)P+\gamma P+\tau P=P$; a mate has size $P$ as well. Full groups have size $2P$.
* **Columns.** Each person in every region, including each copy and $v=0$, occurs exactly once in every complete pair. Its degree is $m-1+\mathbf1_{H_{i_*,+}}$. This is $m$ for $P$ people and $m-1$ for the other $P$. Both are within the required bounds for $n\ge3$; total incidence is $P(2m-1)=nP$. Private columns have degree one and are exempt.
* **Pairs.** Mates differ everywhere. For different names, disagreement on $T$ is a level set of the nonzero form $(i+i')\cdot v$; changing either orientation only changes the level. Thus even for repeated signals and leftover names the symmetric difference is at least $|T|/2$, or $21/2048>1/100$ of the whole core.

## 4. One adaptive screen, two paid offsets

Fix an arbitrary completion, including arbitrary labels within all copy classes. Write $\epsilon=\pm1$ for row orientation, $D_+=D,D_-=E$, and $p_{i,\epsilon}$ for the row's private fraction. Expectations over $S$ are uniform over people. Put $f=2y-1$ on $S$ and
\[
 h_j(z)=\mathbb E_S[f x_j\mid z],\quad e_j=\mathbb E_z h_j(z)^2,\quad
 \alpha_{ju}=\mathbb E_z h_j(z)u_z,\qquad
 c_\epsilon=P^{-1}\sum_{D_\epsilon}y+\gamma\mathbb E_S y.
\]
Since $2\mathbf1\{x_j u_z=\epsilon\}=1+\epsilon x_j u_z$ and the sign has zero mean, the target is exactly
\[
 p_{i,\epsilon}+c_\epsilon+\epsilon(\gamma/2)\alpha_{ju}+q_{i,\epsilon},
 \qquad q_{i,\epsilon}=P^{-1}\sum_{T\cap H_{i,\epsilon}}y\in[0,\tau].
\]
Thus a minus row negates only the correlation, not the offset. The $x_j$ are orthonormal conditional on $z$; expand the nonnegative mean square of $f-\sum_j h_j(z)x_j$ and average to get $\sum_j e_j\le1$. Cauchy–Schwarz gives $|\alpha_{ju}|\le\sqrt{e_j}$.

For a selected $j$, choose a uniform packet of $\Pi_j$ and independently a uniform $S$ person at each of its positions. Write $v_\ell=f x_j$ for their signs. Compute the midpoint $M$ of the extreme values of $L^{-1}\sum_\ell v_\ell w_\ell$ over $w\in C$. The diameter of these scores is at most $2(3/5)$. Each $u\in C_j$ restricts to an allowed word on the packet, and its score has expectation $\alpha_{ju}$ by equal packet sizes. Hence $\mu_j=\mathbb E M$ obeys $|\mu_j-\alpha_{ju}|\le3/5$ for every $u$. This compares on each draw before taking expectations; no extremum and expectation were interchanged. The negative rows use $-M$, not a midpoint over the union of two opposite groups.

With $F(v,q)=\lceil 2v^{-2}\ln(6000q)\rceil$, the bound in §2 and a union bound give simultaneous tolerance $v$ for $q$ means of range length at most two with failure probability at most $1/3000$, using $F(v,q)$ independent trials per mean. Means may share trials. Use replacement throughout, cache repeated identities and retain multiplicities.

1. From the **same** $F(1/2048,2)$ independent uniform core draws average both variables $(2\mathbf1_{D_\epsilon}+\mathbf1_S)y$. They lie in $[0,2]$ and have expectations $c_\epsilon$. Charge even draws from $T$.
2. In each of $F(1/16,G)$ trials sample a uniform $z$ and two independent uniform $S$ people at $z$. Average $(f x_j)(f' x'_j)$ for every $j$; conditional independence gives mean $e_j$ after averaging over $z$. Flag estimates strictly above $1/4$. Return points $[0,0]$ everywhere and stop if more than eight flags occur. On accuracy each flag has energy $>3/16$, so overflow is impossible. The unflagged energies are at most $5/16<(3/5)^2$.
3. For every flag take $F(1/128,8)$ fresh independent packet trials to estimate $\mu_j$. Use $\widehat\mu_j=0$ for the others. Conditional on any first-stage history without overflow, indices are fresh and labels fixed, so these trials have the stated law even if past identities recur. Union over the at most eight flags conditionally and then average. All required accuracies and no overflow occur with probability at least $0.999$.

The hard cap, including unsuccessful runs, is at most
\[
 F(1/2048,2)+2F(1/16,G)+8L F(1/128,8)=O(\log r).
\]
Without overflow center row $(i,\epsilon)$ at $1/2+\widehat c_\epsilon+\epsilon(\gamma/2)\widehat\mu_j+\tau/2$. On joint accuracy twice its absolute error is at most
\[
 1+2/2048+\gamma(3/5+1/128)+\tau=5619/5120<1.098.
\]
This pays for every private block and the entire tag range on every completion. Project centers to $[0,2]$, then clip the intervals of length $1.098$ around those centers to $[0,2]$. Use these nonempty intervals on one independent coin of probability $0.901$, otherwise report points $[0,0]$. The rule never observes whether estimation succeeded. Joint coverage is at least $0.901\cdot0.999=0.900099$, and even erroneous long reports satisfy the length cap, giving $\mathbb E_y W\le0.901\cdot1.098=0.989298$ for every $y$.

## 5. The lower prior survives the additional rows

Choose $J$ uniformly on $[G]$, $U$ uniformly in $C_J$ given $J$, and an independent fair sign $\sigma$. Write $s=\sigma U$. Put $y=(1+x_J s_z)/2$ on $S$, and zero on $T,D,E$. Fill each private block with its own independent fair bit, independent of everything else. This is a single prior on fixed legal completions. A positive row of signal $(J,u)$ has core contribution $\gamma\#\{z:u_z=s_z\}/G$, since the cuts coincide or are disjoint at each position.

Fix any $N$ rule of cap at most $B$ and expose its entire tape, including report coins. Let $R$ be the positions of all its purchases in $S$, regardless of copy, signs or which row suggested the purchase. The set is fixed and $|R|\le B$. By §2 the event $D_{\rm bad}$ of some packet of $\Pi_J$ meeting $R$ at least $t$ times has probability at most $1/16$ conditional on this tape.

On a good partition fix the tape and $J$. Using repair separately on each packet, deterministically choose $w\in C_J$ equal to $-1$ on $R$ with at most $\eta G$ negatives. Pair uniform $s^+\in C_J$ with $s^-=-s^+w$ and choose the side fairly. Multiplication by $w$ permutes $C_J$, so the two conditional marginals on $C_J,-C_J$ are exact for **each** tape. Only the coupling depends on the tape. On $R$, $s^+=s^-$, so even repeated positions with different sign coordinates return identical purchased labels. Outside $S$ all core labels are zero. Fix the pair and the bits of visited private blocks. The reports, hence $W$, are identical on both sides; the side and untouched bits are still independent and fair. On bad partitions keep the original law and fix instead the actual core and visited bits as well as $J$ and the tape. Let $Q$ be conditional joint coverage on these cells.

There are at least $G>B$ positive versions of $(J,s^+)$, so even counting all purchases across all rows one has an untouched private block. Select it from the pair and visited identities, not the side or hidden bits. The public fractions there are $\gamma$ and at most $\gamma\eta$, a difference at least $511/4096>0.12$. If $W<\lambda=1.12$, the interval cannot contain both the plus target with private one and the minus target with private zero. Each has conditional mass $1/4$. Thus $Q\le3/4$ on good cells at these widths. This does not require hiding $J$ after observation.

On every cell with $W<1$, for each possible core at most one bit per untouched block can be covered. Therefore $Q\le2^{-(n-B)}\le\delta_*=2^{-16}$. It follows cellwise that
\[
 W\ge\lambda(Q-\delta_*)-(\lambda-1)\mathbf1_{D_{\rm bad}}.
\]
Below one the right side is nonpositive; in $[1,\lambda)$ it is at most $3\lambda/4<1$ on good cells and at most one on bad cells. At or above $\lambda$ use $Q\le1$. Thus equality at each threshold is charged. Averaging the unchanged prior against per-completion honesty gives $\mathbb E Q\ge0.9$, whence
\[
 \sup_y\mathbb E_y W\ge\mathbb E W\ge 1.12(0.9-2^{-16})-0.12/16=2048989/2048000>1.
\]
The margin survives the infimum. Consequently $B_N(1)>B=2^{-36}G>2^{-37}r$.

## 6. Matching ceiling

For any incidence in §1 put $k=B_N(1)$, $b=B_A(0.99)$, $H=2048(r+6)$. Census gives finiteness. At zero purchases a common tape covers both all-zero and all-one completions with probability at least $0.8$, forcing $W\ge2$ there and risk at least $1.6$.

For a fixed full tape an adaptive cap-$b$ rule branches only on first requests for unknown binary labels. The union of identities over all possible completions has size at most $2^b-1$ by counting internal nodes. It depends only on public inputs and the tape; the finite set of completions also allows any exceptional null sets to be combined. Prebuy this union and replay using only requested answers. Induction on the history gives identical reports including failures. Taking infima yields $k\le 2^b-1$ without assuming an optimal rule exists.

Independently, $H$ uniform core draws with replacement suffice for $N$. Estimate each public fraction by averaging $2y\mathbf1_{H_i}$ and clipping to $[0,1]$. By §2 the probability any error exceeds $1/32$ is at most $2n\exp(-H/2048)\le1/32$. On a common independent coin of probability $15/16$ give each estimate minus $1/32$ to that estimate plus $1+1/32$, clipped to $[0,2]$; otherwise give points. Joint coverage is at least $465/512$ and worst expected maximum length at most $255/256$. Thus $k\le H$. By concavity, $b\ge\log_2(1+k)\ge(k/H)\log_2(1+H)$. This proves the uniform ceiling $k/b\le H/\log_2(1+H)$, and together with §§4–5 proves the two individual orders and the restricted maximum. No ordering of prices at unequal widths was assumed.

## 7. Credit and limits

`research/proofs/binary-audit-extremum.md:25–120` supplies the packet strategy, but its single-person swaps are not separated. `research/proofs/separated-audits.md:19–58,62–132` supplies the tighter diameter, spare name capacity, tags, conditional width charge and lower prior. `research/proofs/binary-audit-ceiling.md:12–34` supplies replay and shared sampling. The change here is §§3–4 and retention of the positive versions in §5; the shared sample must now control **two** offsets. See the source comparison and linked review below. No priority claim.

Column balance removes universal and unused core people, not repeated column profiles. Every person in $D$ shares one profile, every person in $E$ its opposite. Sharpness is extremal, not a claim about ordinary cohorts, computational cost, signal spread, or a pathwise width criterion. This is an AI-assisted written derivation, not human or formal verification.

## Scope and independent audit · 31 December 2026

Written proof, maturity 2. Internal locators refer to revision `932d6537969c1cf7dfc1d30dacbdd61e2c774565`. [Registered question, checks and credit](../experiments/paid-endpoint-redundancy-audit.md#review-uai).

Separated-audits §§ on packets and tags and binary-audit-extremum supply the order and prior. Complement pairing with two paid offsets adds degree balance. Kunsch and Wnuk 2408.01098v1 Thm 4.1 uses real linear information and Maiti, Xu and Jamieson COLT 2026 §2.5 Thms 7–8 PAC linear observations, not honest finite-population interval reports.

Count one membership per complementary pair before deleting a mate. The missing half has size P, giving P columns at each central degree. Distinct nonzero parity tags separate even opposite orientations. The two offsets are estimated on the same draws, not given as side information. Bessel bounds flags jointly; unflagged energy at most 5/16 is below (3/5) squared. Exact arithmetic gives twice-error allowance 5619/5120 below 1.098, joint coverage at least 0.900099 and expected maximum width at most 0.989298. Do not condition on accurate estimation when pricing the long report. A tape-dependent coupling is legal because each marginal prior is unchanged. There is still an unvisited positive private block in the selected cell. Finally prebuying the depth-b binary tree costs at most 2^b minus one, independently of the uniform core upper bound.

A complement lift can retain repeated column profiles and a very large core. It tests incidence balance, not diffuse signal, typical gains or computational practicality. The budget ratio compares different width targets, not one pathwise width.

Hermes gpt-6.3-astra derived the paired incidence construction and two-offset audit. The AI integrator independently reconstructed the argument, checked controls and edited the proof and claim record. Human review outstanding.
