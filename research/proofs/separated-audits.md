# Sharp allocation savings with separated public memberships

31 December 2026 · [Registration and line references](https://github.com/slee7286/AI-research/blob/a2f3f5dd3fbd60cbf45ebc6d79305ea82ed96531/research/experiments/anonymous-paid-separation-reconstruction.md) · [Review](../experiments/anonymous-paid-separation-reconstruction.md#review-uai) · Written level 2 for the scoped implications only. Hermes gpt-6.3-astra developed the separated incidence, screen and width coupling. The AI integrator independently rebuilt the critical steps, compared primary texts and edited the proof record. Human review pending.

**Proposition.** Let $r$ be a positive integer, $n=2^r-1$ and $P=2^{r+r^2-1}$. Each row combines its own disjoint private block of $P$ people with a public $P$-subset $H_i$ of a separate common core of $2P$ people. Restrict to incidences with
\[
  |H_i\mathbin{\triangle} H_{i'}|/(2P)\ge 1/100\qquad (i\ne i').
\]
All labels are missing binary outcomes, scores zero. In block units the target is the sum of the private and public-half positive fractions; halve interval endpoints for the signed group gap. Choose the rule before nature chooses any completion independent of its random tape. Class $N$ buys an arbitrary randomized subset in advance; $A$ may buy based on already bought answers. Both pay once per distinct person with a hard cap on every run and may report using all identities, answers and private coins. For each fixed completion require probability at least $0.9$ that all target values are simultaneously covered by their respective reports (nonempty intervals). Let $W$ be maximum endpoint distance, even on failures. Write $B_C(T)$ for the least cap at which the infimum, over valid class-$C$ rules, of $\sup_y\mathbb E_y W$ is at most $T$.

For every sufficiently large $r$, some such incidence has
\[
 B_N(1)>2^{-37}r,\qquad B_A(0.99)=O(\log r).
\]
In fact these prices have orders $r$ and $\log r$ respectively on the constructed incidences, and the **maximum** of $B_N(1)/B_A(0.99)$ over the restricted class is $\Theta(r/\log r)$.

**Idea.** Attach a separate balanced membership pattern to each row on a small region of the existing core. This gives separated versions of the same signal, each with its own fully arbitrary private block. Even if precommitment targets these versions, one untouched version of the relevant signal suffices. The adaptive rule must pay for all possible labels on the separating region. To do so we tighten the signal diameter and use the cost of conditional coverage, rather than bounding the probabilities of two length thresholds separately.

## 1. Public sign patterns

Write $a=\lfloor\log_2 r\rfloor\ge64$, $G=2^a$, $Z=[G]$, and put
\[
 \rho=2^{-32},\quad \eta=1/512,\quad \beta=\rho/16,\quad B=\beta G,\qquad
 L=2^{34+\lceil\log_2 a\rceil},\quad h=L/64,\quad t=\rho L.
\]
Then $4a\le t<8a$, $L\le2^{35}a\le G/1024$ (check $a=64$ and monotonicity of $a/2^a$), $L\mid G$, and all counts are integral. A packet is an ordered list of $L$ positions of $Z$.

For later use, an average of $m$ independent variables each of range length at most $D$ has one-sided tail at deviation $v>0$ bounded by $\exp(-2mv^2/D^2)$. Indeed the log mgf of a centered variable has zero value and slope at zero and second derivative at most $D^2/4$ by bounding the tilted variance about the range midpoint. Integrate twice, multiply mgfs and optimize the exponential Markov bound.

There is a multiplicative group $C\subseteq\{-1,1\}^L$ of size at most $2^h$ with both properties:

* Relative Hamming diameter at most $3/5$.
* On any at most $t$ positions, any signs extend to a member of $C$ with at most $\eta L$ negatives.

To see this, use $h$ input signs. Each output multiplies four slots, filled independently and uniformly from $[h]$ with replacement across all slots. The image is a group. For each fixed input of mean sign $m_0$, each output has expectation $m_0^4\ge0$ and outputs are independent over the wiring. The probability of more than $3L/5$ negatives for some input is at most
\[
 2^h\exp(-L/50)\le 2^{-7L/1600}.
\]
Pairwise disagreement is the negative set of a group product.

For $1\le s\le t$, the probability that some $s$ outputs use at most $2s$ distinct inputs is bounded by
\[
 \binom Ls\binom h{2s}(2s/h)^{4s}\le(4e^3 Ls/h^2)^s\le(2^{-13})^s.
\]
Here $2s\le h$, and we used $\binom uv\le(eu/v)^v$. The sum is below $1/1000$. Otherwise, in every nonempty set of at most $t$ equations an input occurs in exactly one slot: $4s$ slots cannot cover more than $2s$ inputs at multiplicity at least two. Remove its equation and reserve that input; iterate. Start unreserved inputs at $+1$ and solve in reverse order. Each reserved input occurs once in its own equation and not at all in equations remaining when removed. At most $t$ inputs need change. Uniformly over all such choices, the probability that any set of at most $t$ inputs occupies at least $\eta L$ slots is at most
\[
 2^h\binom{4L}{\eta L}(t/h)^{\eta L}
 \le 2^h[(4e/\eta)64\rho]^{\eta L}\le 2^{-5L/512}.
\]
Every negative output uses at least one changed slot. The three failure bounds sum to less than one. Fix a successful wiring publicly.

## 2. Partitions against dependent designs

Fix $G$ partitions $\Pi_j$ of $Z$ into packets so that for **every** $R\subseteq Z$ of size at most $B$, fewer than $G/16$ partitions have a packet meeting $R$ at least $t$ times. For existence, cut independent uniform permutations into consecutive packets. For fixed $R$, the probability a given partition is bad is at most
\[
 (G/L)\binom Lt\beta^t\le G(e\beta/\rho)^t\le G2^{-2t}\le G^{-7}.
\]
For any $t$ designated slots, the successive conditional hit probabilities given previous hits are at most $|R|/G$. Union over all $R$ and sets of $G/16$ named bad partitions costs at most $2^{2G}G^{-7G/16}<1$. This choice precedes the design. Let $C_j$ consist of concatenations of arbitrary members of $C$ in the packet order of $\Pi_j$, transported back to $Z$. It is a group with $|C_j|\le 2^{G/64}$.

## 3. Full incidence and distance

Split the existing core into $S,T,D,E$. Write $\gamma=1/8$ and $\tau=21/1024$. The sizes are $2P\gamma,2P\tau,(1-\gamma-\tau)P,(1-\gamma-\tau)P$. In $S$ represent $(x,z)\in\{-1,1\}^G\times Z$ equally, with $2^{r+r^2-3-G-a}$ copies each. In $T$ represent $v\in\mathbb F_2^r$ equally, with $21\cdot2^{r^2-10}$ copies each. All counts are integral in the stated range. Copies denote distinct people with no constraint on their outcomes.

Assign each of the $n$ rows a unique nonzero vector $i\in\mathbb F_2^r$ and a signal $(j,u)$, $j\in[G]$, $u\in C_j$. Give **each** signal $G$ rows first. This takes at most $G^2 2^{G/64}\le 2^{r-1}$ rows, since $2a+G/64\le G-1$ for $a\ge64$. Give every remaining row any fixed signal. Define
\[
 H_i=D\ \cup\ \{(x,z)\text{ in }S:x_j u_z=1\}\ \cup\ \{v\text{ in }T:i\cdot v=0\}.
\]
Each condition takes half its region, so $|H_i|=P$. In $T$ the indicators of any two rows disagree on the nonzero linear form $(i+i')\cdot v=1$, exactly half the region. Thus every pair differs on at least $\tau/2=21/2048>1/100$ of the **whole** core, including pairs with equal signals and all remaining rows. Each row gets exactly one distinct private block. The code, partitions and coordinates are public; they can also be recovered by finite search for a representation of the given incidence. There is no computational efficiency assumption.

## 4. Adaptive rule for arbitrary labels

Fix any completion. Set $f=2y-1$ on $S$ and define, using uniform averages over people including copies,
\[
 h_j(z)=\mathbb E_S[f x_j\mid z],\quad e_j=\mathbb E_z h_j(z)^2,\quad
 \alpha_{ju}=\mathbb E_z h_j(z)u_z,\quad
 c=P^{-1}\sum_D y+\gamma\mathbb E_S y.
\]
Row $i$ has target
\[
 p_i+c+\tfrac\gamma2\alpha_{ju}+q_i,\qquad 0\le p_i\le1,\qquad
 q_i=P^{-1}\sum_{v\text{ selected in }T} y\in[0,\tau],
\]
by $2\mathbf 1\{x_j u_z=1\}=1+x_j u_z$ and sign balance. At fixed $z$ the $x_j$ are orthonormal even when outcomes vary across copies. Expanding $\mathbb E_S[(f-\sum_j h_j(z)x_j)^2\mid z]\ge0$ and averaging gives $\sum_j e_j\le1$. Thus $|\alpha_{ju}|\le\sqrt{e_j}$ by Cauchy–Schwarz.

For a selected family $j$, sample a uniform packet of $\Pi_j$ and one independent uniform $S$ person at each of its positions. Write $v_\ell=f x_j$ for the acquired signs in packet order. Let $M$ be the midpoint of the extreme values of $L^{-1}\sum_\ell v_\ell w_\ell$ over $w\in C$. Two such scores differ by at most $2(3/5)$ pointwise, so every score differs from $M$ by at most $3/5$. Each $u\in C_j$ gives a packet score with expectation $\alpha_{ju}$ by equal packet sizes. Hence $\mu_j=\mathbb E M$ satisfies $|\alpha_{ju}-\mu_j|\le3/5$ simultaneously for all $u$; there is no interchange of expectation and extrema.

Use independent trials with replacement, caching repeats at no new cost but retaining multiplicities. For $q$ averages of range length at most two, $F(v,q)=\lceil 2v^{-2}\ln(6000q)\rceil$ trials per average suffice for simultaneous error at most $v$ except with probability $1/3000$ by Section 1. Different averages may share trials.

1. Estimate $c$ by $F(1/2048,1)$ uniform core draws of $(2\mathbf1_D+\mathbf1_S)y$.
2. Use $F(1/16,G)$ trials, each drawing a uniform $z$ and two independent uniform people of $S$ at that $z$. For every $j$ average $(f x_j)(f' x'_j)$; its mean is $e_j$. Flag estimates strictly above $1/4$. If more than eight flags, return points $[0,0]$ everywhere and stop. On accuracy flagged energies exceed $3/16$ so overflow is impossible, and unflagged energies are at most $5/16<(3/5)^2$.
3. For each flag estimate $\mu_j$ by $F(1/128,8)$ fresh packet trials; set $\widehat\mu_j=0$ for unflagged families. Conditional on any first-stage history without overflow, these fresh indices give the same fixed-population guarantee, even if previously bought people happen to be drawn. Thus all required accuracies and no overflow hold with probability at least $0.999$.

The pathwise purchase bound is
\[
 F(1/2048,1)+2F(1/16,G)+8L F(1/128,8)=O(\log r).
\]
Without overflow center each row at $1/2+\widehat c+(\gamma/2)\widehat\mu_j+\tau/2$. Twice the absolute error on joint accuracy is at most
\[
 1+2/2048+\gamma(3/5+1/128)+\tau=5619/5120<1.098.
\]
This allows the full tag range and independent extremes of the private fractions. Project centers to $[0,2]$ and intersect centered intervals of length $1.098$ with $[0,2]$. Use these on a single independent coin with probability $0.901$, otherwise report points $[0,0]$. No test of true accuracy is used. Every interval is nonempty, joint coverage is at least $0.901\cdot0.999=0.900099$, and $\mathbb E_y W\le0.901\cdot1.098=0.989298$ even counting failures.

## 5. A prior independent of every audit tape

Choose $J$ uniform on $[G]$, $U$ uniform in $C_J$ conditional on $J$, and an independent fair sign $\sigma$. Write $s=\sigma U$. On $S$ set $y=(1+x_J s_z)/2$ and set all other core labels to zero. Fill each private block with its own independent fair bit, independent of these draws. This is one distribution on legal fixed completions. For a row of signal $(J,u)$ the public contribution is exactly $\gamma |\{z:u_z=s_z\}|/G$: the two half-cuts at any position coincide or are disjoint.

Consider any $N$ rule of cap at most $B$. Freeze the complete tape, including any reporting coins. The purchased set is fixed. Let $R$ be the positions represented by purchases in $S$, regardless of $x$ or copies. Then $|R|\le B$. By Section 2 the event $D_{\rm bad}$ of a packet of $\Pi_J$ having at least $t$ such positions has probability at most $1/16$ conditional on each tape. This uses no independence between purchases.

Off this event, fix the tape and $J$. Use Section 1 on every packet to fix $w\in C_J$ equal to $-1$ on $R$ and with at most $\eta G$ negatives. For a uniform $s^+\in C_J$ pair
\[
 s^-=-s^+w.
\]
This is a bijection onto $-C_J$, preserving both conditional marginals **for each tape**. Draw the side fairly. The induced law of the actual completion given the tape is the original prior; only the coupling depends on the tape. The two sides agree on every purchased core label, even with many queries at the same position. Fix the pair and the bits of visited private blocks. The reports and $W$ are now identical on the two sides. The side and unvisited bits remain independent and fair. On $D_{\rm bad}$ use the original conditional law and fix the actual core and visited bits instead. Denote conditional joint coverage on these cells by $Q$.

There is a row of signal $(J,s^+)$ whose private block was not visited: it has at least $G>B$ versions. Choose one from the pair and visited identities, without seeing the side or the unvisited bits. Its public contributions are $\gamma$ on the plus side and at most $\gamma\eta$ on the minus side. Their difference is at least $511/4096>0.12$. If $W<1.12$, this row cannot cover both the plus target with private bit one and the minus target with private bit zero. Each event has conditional probability $1/4$, so on good cells $Q\le3/4$ at these lengths. It does not matter whether observed answers identify $J$.

## 6. Price transfer and matching comparison

On **all** cells, if $W<1$, then for either fixed core every untouched block permits at most one bit consistent with coverage. Therefore $Q\le2^{-(n-B)}\le\delta_*=2^{-16}$. Put $\lambda=1.12$. Cell by cell,
\[
 W\ge \lambda(Q-\delta_*)-(\lambda-1)\mathbf1_{D_{\rm bad}}.
\]
Below one the right side is nonpositive. In $[1,\lambda)$ it is at most $3\lambda/4<1$ on good cells and at most one on bad cells. At or above $\lambda$ use $Q\le1$. The strict thresholds charge equality. Honesty separately for every completion gives $\mathbb E Q\ge0.9$ after integrating the fixed prior. Hence
\[
 \sup_y\mathbb E_y W\ge\mathbb E W\ge1.12(0.9-2^{-16})-0.12/16
 =2048989/2048000>1.
\]
The margin is uniform before taking the infimum. Thus $k=B_N(1)>B=2^{-36}G>2^{-37}r$.

For completeness, on every allowed incidence write $b=B_A(0.99)$ and $H=2048(r+6)$. With no purchases, the all-zero and all-one coverage events intersect on at least $0.8$ of the common tape, forcing width two there and risk at least $1.6$. Both prices are positive and finite by census. For any fixed tape a cap-$b$ adaptive policy branches only on fresh bits. The union of all possible request identities over completions has size at most $2^b-1$, the binary tree's internal-node bound. Prebuy this union, replay with the same tape revealing only requested answers, and preserve all reports on every completion. The union is a function of public inputs and tape alone; there are finitely many completions, so any exceptional null sets can be combined. Taking infima gives $k\le 2^b-1$.

Separately, $H$ uniform core draws with replacement suffice nonadaptively: average $2y\mathbf1_{H_i}$ and clip to $[0,1]$ to estimate each half fraction. All errors are at most $1/32$ except with probability at most $2n\exp(-H/2048)\le1/32$. On a common independent coin of probability $15/16$, use intervals from estimate minus $1/32$ to estimate plus $1+1/32$, clipped to $[0,2]$, and otherwise points. Joint coverage is at least $465/512$ and expected maximum length at most $255/256$. Thus $k\le H$ and concavity gives $k/b\le H/\log_2(1+H)$. Together with Sections 4–6 this proves both claimed orders and the restricted maximum.

The distance guarantee is literal, not a claim of diffuse differences. All rows retain a large common region, and the separating region may carry no information under the lower prior. The theorem concerns hard label caps and unconditional expected width, not computational efficiency, a pathwise length guarantee, or a benefit on typical cohorts.

## Scope and attribution

Binary-audit-extremum §§ on packets and repair and binary-audit-ceiling supply the baseline. Kunsch and Wnuk 2408.01098v1 Thm 4.1 concern real linear queries; Maiti et al. PMLR 336 Thm 7 concerns best-arm identification. The new issue is separating memberships while paying for arbitrary tag outcomes, not discovering adaptivity gaps.
