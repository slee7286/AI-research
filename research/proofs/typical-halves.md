# Typical cost of balanced complementary halves

31 December 2026 · [Review, sources and AI contributions](../experiments/paid-endpoint-first-print-audit.md#review-uai) · Base 752bbcffe1036037a50d4704adbd80b0e0f8e49b. Written level 2 for the stated result only, not formal or human verification.

## Model and theorem

For an integer $r$, set $n=2^r-1$, $P=1024r$. A core $X$ of size $2P$ and $n$ private blocks of size $P$ are pairwise disjoint. Row $i$ is its private block together with $H_i\subset X$, $|H_i|=P$. Require
\[
 |H_i\triangle H_{i'}|\ge 2P/100\quad(i\ne i'),\qquad
 n/4\le |\{i:x\in H_i\}|\le 3n/4\quad(x\in X).
\]
All labels are missing, binary, and otherwise unrestricted. With scores zero the target in block units is the sum of the private positive fraction and $P^{-1}\sum_{H_i}y$. Divide endpoints by two for the signed group gap.

The public incidence is known. Fix a randomized audit and reporting rule before an arbitrary completion $y$ is fixed independently of the random tape. Class $N$ chooses any joint subset law before seeing labels; $A$ can choose sequentially from past paid answers. The cap holds on every run and counts distinct labels. Both classes can report using identities, the full purchased transcript and private coins. Require nonempty intervals with joint coverage at least $0.9$ for every fixed $y$. If $W$ is the maximum interval length, define $B_C(T;I)$ as the least cap at which the infimum over valid class-$C$ rules of $\sup_y\mathbb E_y W$ is at most $T$. Failures count.

Set $m=2^{r-1}$, choose $m$ independent uniform halves, include all their complements except the mate of a predetermined draw, then condition on separation (event $S$). Write $R_A(b;I)$ for the adaptive infimal worst expected width at cap $b$, and $V_i$ for private block $i$. For $r\ge3$, with conditional probability at least $1-\tfrac12(4e^{-2})^r$, both classes have prices between $r$ and $2048r$ at either width 1 or 0.99. Contrast the [extremal](small-core.md) adaptive order $\log r$. This is not the uniform law over all admissible incidences.

## Proof

1. **Where the incidence bound comes from.** Exactly $m-1$ complete pairs contribute one membership each to every core member. The unmatched half adds one on exactly $P$ members. Thus degrees are $(n-1)/2$ and $(n+1)/2$, each $P$ times, within the required range for $r\ge2$. For halves write
   \[
   D(i,j)=|H_i\triangle H_j|/(2P)=1-|H_i\cap H_j|/P.
   \]
   Let $E$ be the event that all distinct rows have $D\ge15/32$. Mates have $D=1$. Before conditioning, any pair from different base draws, with either orientation of either draw, consists of independent uniform halves. This is a pairwise statement, not independence of the whole array.

2. **A uniform half without replacement.** Fix the first half $H$. Generate the second by a uniform perfect matching on $X$ and independent fair choices of one endpoint per edge. Permutation invariance and size $P$ give the uniform law. Given a matching with $k$ crossing edges from $H$ to its complement, the intersection size $Z$ has law $(P-k)/2+\operatorname{Bin}(k,1/2)$. Its centered mgf at $s>0$ is $\cosh(s/2)^k\le e^{Ps^2/8}$, since $(\log\cosh u)'=\tanh u\le u$ for $u\ge0$. This includes $k=0$. Exponential Markov at $s=4/32$ gives
   \[
   \Pr(Z>17P/32)\le \exp[-2P(1/32)^2]=e^{-2r}.
   \]
   Union over fewer than $4^r/2$ unordered pairs gives $\Pr(E^c)\le u_r=\tfrac12(4e^{-2})^r$. Since $E\subset S$, $\Pr(S)\ge1-u_r>0$ and $\Pr(E\mid S)=\Pr(E)/\Pr(S)\ge1-u_r$. No independence after rejection is needed. This also handles duplicates and complementary collisions between different draws: any resulting equality of retained rows fails $E$.

3. **A deterministic packing bound.** Now fix the incidence, not its distribution. Suppose $F$ is a set of $M\ge1$ row names with $D(i,j)\ge d$ for distinct names in $F$, $0<d\le1$. Set $\lambda=1+d$ and $\eta_b=2^{-(n-b)}$. For $0\le b<n$ we prove
   \[
   R_A(b;I)\ \ge\ \lambda(0.9-\eta_b)-d\min\{1,2^b/M\}. \tag{1}
   \]
   Draw $J$ uniformly in $F$. Set the core labels to $1_{H_J}$ and every label of $V_i$ to $U_i$, where the $U_i$ are independent fair bits independent of $J$. This is one distribution of completely fixed legal populations, independent of the audit and report tape. The core contribution is $c_J=1$, while $c_i=|H_i\cap H_J|/P\le1-d$ on $F\setminus\{J\}$. A private purchase reveals a bit but carries no direct marker of $J$.

4. **What a short report must reveal.** Let $V$ be the names of all private blocks touched, $h=|V|$. Form a list $L$ from the transcript and reports: include $V\cap F$, and include the unique name in $F\setminus V$ whose interval contains 2 if there is exactly one; otherwise add nothing. Neither coverage nor an unpurchased truth is used. To evaluate coverage, fix $J$, the entire tape and a reached transcript. Here C denotes simultaneous coverage. The unvisited bits remain independent fair: any change to them preserves every request, answer, stop and report inductively, and each visited bit is specified. This conditioning is **before** any conditioning on success. Let $Q$ be the conditional probability of $C$ in that cell.

   * If $W<1$, every unvisited interval contains at most one of $c_i,c_i+1$, hence $Q\le2^{-(n-h)}\le\eta_b$.
   * If $W<\lambda$ and $Q>1/2$, each unvisited interval must contain both its possible values; missing either loses at least half the cell. If $J$ is unvisited its interval then contains 2. Each other unvisited packed row contains $c_i\le1-d$ and cannot also contain 2, as the distance is at least $\lambda$. If $J$ was visited it is already listed. Thus $J\notin L$ and $W<\lambda$ imply $Q\le1/2$.

   Consequently in every cell
   \[
   W\ \ge\ \lambda(Q-\eta_b)-d\,1_{\{J\in L\}}. \tag{2}
   \]
   Below 1 the right side is nonpositive. On $[1,\lambda)$ it is at most $\lambda/2\le1$ on a miss and at most $\lambda-d=1$ on a hit. At or above $\lambda$ use $Q\le1$. The two strict cutoffs matter. There is no inference that all short reports succeed, or that an expected width bound holds pathwise.

5. **Charging a variable-size list.** For this separate counting calculation freeze the tape and **all** private bits, not $J$. The prior on $J$ is still uniform. Compress the run to the answers to fresh core requests. Private replies are now determined by the fixed bits, repeated replies by the cache. Even an adaptively chosen label identity or a randomized stopping/reporting decision is determined by these fixed inputs and the earlier replies. The reached leaf words are prefix-free: a stopped word cannot cause a further request on another run with the same prefix. A leaf with $k$ distinct core requests and $h$ visited blocks has $k+h\le b$ (several purchases in one block only cost more). It lists at most
   \[
   h+1\le 2^h\le 2^{b-k}
   \]
   names. This is at most the number of length-$b$ binary extensions of its word. These extension sets are disjoint over leaves, so at most $2^b$ hidden names in total can be listed on their own runs. Thus $\Pr(J\in L)\le\min(1,2^b/M)$, also after averaging the fixed inputs. This removes the spurious multiplier $b+1$ from counting all leaves at full depth while also listing every visited block. The two conditionings in steps 4 and 5 compute different averages under the same prior; we do not assert fresh private randomness after fixing the private vector. Finite completion support permits discarding a common tape-null set if needed.

6. **Risk and hard prices.** Per-completion joint honesty gives $\mathbb E Q\ge0.9$ under that prior. The worst-completion expectation dominates the prior mean of $W$, including failures. Average (2) and apply step 5 to obtain (1) uniformly, hence also after the infimum. On $E$ take $F=[n]$, $d=15/32$, $\lambda=47/32$. For $r\ge3$ and $b\le r-1$, $n-b\ge2^r-r\ge5$ and $2^b/n\le 2^{r-1}/(2^r-1)\le4/7$. Thus
   \[
   R_A(b;I)\ge \frac{47}{32}\left(\frac9{10}-\frac1{32}\right)-\frac{15}{32}\frac47
    =\frac{36131}{35840}>1. \tag{3}
   \]
   This is a common strict margin, not a failure to find an optimal rule. It excludes every sublinear adaptive price on a positive-probability subsequence of the specified conditional laws.

7. **Matching order.** Prebuy the $2P=2048r$ shared labels only. From these compute every actual $c_i=P^{-1}\sum_{H_i}y$. For width 1 report $[c_i,c_i+1]$ throughout. For 0.99, with a single common independent coin of probability 0.9 use all those intervals, otherwise use singletons $[c_i,c_i]$. Coverage is at least 0.9 on each completion, the expected maximum is 0.9 on each completion, and the same cap holds on both branches. This is N, not uniform sampling of the cohort. A can use it too. No private mean estimate, independence across groups, or optimizer is needed.

Provenance and comparison. Steps 1–7 are self-contained. `research/proofs/screened-blocks.md:55–65` and `polynomial-audits.md:27–35,44–50` supply hidden-row, fair-private-bit and marker arguments in a Walsh setting; `small-core.md:26–31,169–184,190` supplies census, replay and the two-width accounting precedent. Here random overlap replaces Walsh equality, and charging the list by its remaining transcript depth together with (2) gives the finite $r$ lower bound. This is not credit for inventing binary decision trees, packing or concentration.
