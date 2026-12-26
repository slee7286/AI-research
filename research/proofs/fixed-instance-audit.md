# Can the critical-log lower bound be read off from prior work?

ICML · `last-iterate-sgd` · D1 · 2026-12-26. [Trial](../experiments/deterministic-staircase-implication-audit.md) · [Search and version record](../experiments/deterministic-staircase-implication-audit-sources.json). Informal proof (2). No formal or human certification of the theorem.

## Target and controls

Let $\ell_n=\log(e+n)$, $b_n=(\ell_n/n)^{1/4}$, $S_n=\sum_{1\le k<n} a_k$. For **each** predetermined sequence of finite $a_k\ge0$ choose **one** instance before drawing randomness. Write $D=[0,1]^2$, $X_1=(1,0)$ and $X_{k+1}=\Pi_D(X_k-a_k G_k)$, with Euclidean projection. The objective $f$ on the plane must be convex, nonsmooth and 1-Lipschitz. At every $k$, given the pre-response history $\mathcal F_k$ including the step, the conditional mean must be in $\partial f(X_k)$ and the conditional second moment of its norm at most 2. The claim is

$$\Pr\left(\limsup_{n\to\infty}\frac{f(X_n)-\min_D f}{b_n}\ge\frac12\right)=1.$$

Ou, Paudice and Wang (OPW), arXiv:2611.24151v1 [2][3], pp. 3–4 (Assumptions 1–2, (2.1), Definitions 2.1–2.2), p. 10 (Assumption 6 and Theorems 4.1–4.2) and pp. 35–38 give the closest comparison:

|Feature|OPW nonsmooth lower bound|Here|
|---|---|---|
|Order|One instance **before** every finite nonnegative predictable policy, including randomized ones; sure event need not be common across policies|Schedule before instance, no policy randomness|
|Geometry|$[-1,1]\times[-2,2]$ from $(0,2)$, (E.3)|Unit square, different start; no rescaling of the algorithm assumed|
|Information|Pre-response filtration; oracle can use the chosen step. (E.5)–(E.7) give second moment $\le49/48$; conditional sample losses, not an IID assertion|Same timing, moment $\le2$, not requiring stationary responses|
|Evaluation|One run, last gap; Theorem 4.1 states failure of a.s. little-o at $n^{-1/4}\ell_n^{-p}$ for every $p>0$. The proof gives infinite normalized limsup a.s. (p. 4 and pp. 37–38), stronger than mere failure of a limit a.s.|One run, actual last gap; larger denominator, positive constant|

A hypothetical scalar gap $n^{-1/4}$ meets all those lower envelopes and misses ours. This tests **logic**, not realizability by SGD. Conversely our order cannot recover their universal instance. Theorem 4.2 gives a horizon-free deterministic upper route at little-o of $(n+t_0)^{-1/4}\log^{1/2+\eta}(n+t_0)$, $\eta>0$, not at the target. Thus the theorem statements alone settle neither the new bound nor sharpness.

## 1. The energy split and a direct Hardy substitution

Fix the schedule. Split on $E=\sum_{k\ge1}a_k^2/b_k^2$ before constructing either oracle. OPW's split in (E.10)–(E.11) uses $\sqrt{k}$ instead of $\sqrt{k/\ell_k}$; one cannot import (E.10) under the weaker finiteness hypothesis. For example $a_{2^j}^2=2^{-j/2}/j$ for $j\ge1$ and zero elsewhere costs a harmonic sum there but a finite sum here since $\ell_{2^j}\ge j\log 2$.

Assume $E<\infty$. Use Okpoti, Persson and Wedestig, *Scales of Weight Characterizations for Discrete Hardy and Carleman Type Inequalities* [4], printed pp. 237–238 (1.3), (1.5), (1.9); also (2.1) p. 239, Theorem 1(i) p. 240 and Remark 1(i)* p. 241 at $s=p$. The paper credits Bennett (references 1–2, p. 257); no claim to have checked his originals. This is the inclusive positive-integer prefix test on nonnegative sequences, $1<p\le q<\infty$, **not** a decreasing-input inequality. Set

$$p=q=p'=2,\quad v_k=b_k^{-2},\quad w_n=1/(n\ell_n),\quad u_n=w_n b_n^2=n^{-3/2}\ell_n^{-1/2}.$$

The test is $A_2^2=\sup_N(\sum_{n\ge N}u_n)(\sum_{k\le N}v_k^{-1})$. The tail is at most $3/\sqrt{N\ell_N}$ (first term and integral) and the prefix at most $2\sqrt{N\ell_N}$. The norm bound $2A_2$ therefore gives

$$\sum_{n\ge1} w_n(b_n S_n)^2\le\sum_{n\ge1}u_n S_{n+1}^2\le24 E.$$

The first inequality needs nonnegativity; there is no hidden one-step change of weights. Since $\ell_n\le 2\log n$ eventually, $\sum w_n=\infty$. Hence for **every** $\epsilon>0$ and index cutoff there is a later $n$ with $b_n S_n<\epsilon$. Also $a_k/b_k\to0$ and $b_k\to0$, so $M=\max(1,\sup_k a_k)<\infty$ even with arbitrary finite early spikes.

Independent finite check: put $P_k=S_{k+1}$, $P_0=0$, $U_k=\sum_{n=k}^N u_n$ and $Q=\sum_{n=1}^N u_nP_n^2$. Abel summation gives $Q=\sum_{k=1}^N U_k(2a_kP_k-a_k^2)\le2\sqrt E(\sum_{k=1}^N b_k^2 U_k^2P_k^2)^{1/2}\le6\sqrt{EQ}$ since $b_k^2 U_k^2\le9u_k$. Including $Q=0$, this yields the sufficient uniform bound $36E$ without importing a theorem.

### Falsifying the fixed-clock shortcut

OPW §3.1 p. 7 and (E.1)–(E.2) fix $R_j=4\exp(2^{j^2})$, $T_j=\lceil R_j^4\rceil$. Their (E.12)–(E.13) use the movement bound at **those** times. Even finite $E$ need not make $S_{T_j}/R_j$ small. On the disjoint blocks $\lceil T_j/2\rceil\le k<T_j$ distribute mass $jT_j^{1/4}$ equally, zero elsewhere. The formula gives $R_{j+1}/R_j\ge e^{14}$, so rounding cannot make the blocks meet. There are at least $T_j/3$ terms per block, $\ell_k\ge\ell_{T_j}/2$ there, so the cost per block is at most

$$3\sqrt2\,j^2/\sqrt{\ell_{T_j}}\le (3/\sqrt2)j^2 2^{-j^2/2}.$$

This sums, yet $S_{T_j}/R_j\ge j$. This defeats that choice of test times for the **inference**, not OPW's theorem, their instance, or the target. We need to choose times before specifying heights.

## 2. A schedule-specific version of the OPW clock

Here is the extra selection step. Keep OPW's radii $r_j=2^{-3j}$, $j\ge1$. With $h_0=1,n_0=0$, choose the least $n_j>n_{j-1}$ such that

$$b_{n_j} S_{n_j}< r_j^2/4,\qquad h_j:= b_{n_j}/r_j \le \min\{h_{j-1}/2, r_j/(12M)\}.$$

The second constraint holds on a whole tail, since its right side is strictly positive once previous choices are fixed. The first holds arbitrarily far out by §1. Thus the intersection is nonempty at **every** stage. There is no future trajectory in this recursion. It also handles identically zero steps. The important equality is $h_j r_j=b_{n_j}$, not the old relation between $T_j$ and $R_j$.

Use exactly the profile recipe on p. 7 of [3] with heights $h_j$ replacing $\beta_j$: set $\psi(0)=0$, take $h_j$ on $[r_j/2,2r_j]$, continue $h_1$ above $2r_1$, and on $[r_j/4,r_j/2]$ put

$$\psi(t)=h_{j+1}+(h_j-h_{j+1})(3z^2-2z^3),\qquad z=4t/r_j-1.$$

Since $2r_{j+1}=r_j/4$, endpoints match. The cubic increases from zero to one with derivative at most $3/2$; on a transition the derivative of $\psi$ is bounded by $6h_j/r_j\le1/(2M)$. The profile is nondecreasing, positive off zero and bounded by $h_1\le1/96$. It tends to zero at zero. The Lipschitz bound holds across finitely many pieces on any positive compact interval and extends to zero by continuity. No use of the old $C^2$ or asymptotic claim for changed heights.

Set $\phi(x)=\int_0^{|x|}\psi(t)dt$ and $f(x,y)=\phi(x)+|y|/2$. Its first derivative in $x$ is $\operatorname{sgn}(x)\psi(|x|)$, including zero by continuity, and is nondecreasing. Thus $f$ is globally convex, nonsmooth, minimized at the origin, with Lipschitz bound $\sqrt{h_1^2+1/4}<1$. Use this derivative and half the sign of $y$ (zero at zero) as a deterministic subgradient. This also verifies both moment requirements. The second coordinate stays zero.

Write $x_k$ for the first coordinate. From $x_1=1$, $0\le a_k\psi(x_k)\le x_k/2$ keeps every update positive in the box, without any random avoidance of zero. For $H(x)=\int_x^1 dt/\psi(t)$, finite for $x>0$, OPW Lemma B.9, p. 21 (B.13), applies with $K_0=1/(2M)$ and $\epsilon=a_k$. Indeed $\psi(x_{k+1})\ge(1-K_0a_k)\psi(x_k)$, so each clock increment is at most $2a_k$, including zero. The plateau integrals in (B.15)–(B.17), pp. 21–22, now give

$$H(x_{n_j})\le 2S_{n_j}<r_j^2/(2b_{n_j})<r_j/h_j\le H(r_j),\qquad \phi(r_j)\ge r_j h_j/2=b_{n_j}/2.$$

The clock uses $[r_j,2r_j]$; the objective uses $[r_j/2,r_j]$. Strict decrease gives $x_{n_j}>r_j$. No skipped plateau, endpoint ambiguity or moving minimizer. The same function works at all these times. We have **replaced**, not invoked, (B.18) and the choice of $T_j$.

## 3. Divergent energy: shift the kink, not the initial point

Suppose $E=\infty$. Use $f(x,y)=|y-1/2|$ on the plane. This convex nonsmooth function is 1-Lipschitz with constrained minimum zero. Take $d_k=\min(1/2,b_{k+1})$. At a positive step let $p_k=\min(1,a_k^2/d_k^2)$, otherwise $p_k=0$. With fresh independent uniforms, choose $J_k$ equal to either sign with probability $p_k/2$ each and zero otherwise. For $s_k=\operatorname{sgn}(y_k-1/2)$, with sign zero at equality, return

$$G_k=(0,s_k+J_k d_k/a_k),$$

with the fraction defined to be zero at a zero step. Relative to the past uniforms and deterministic data, the state, step and thresholds are measurable before the draw. Conditional mean is $(0,s_k)$; conditional second moment at a positive step is $s_k^2+p_k d_k^2/a_k^2\le2$, and at zero at most 1. Responses are measurable after the draw. The law need not be stationary.

OPW (E.4)–(E.6), pp. 35–36, suggest the variance pricing. We need no online divisor (E.8) or extra flat coordinate. The two signs displace the **centered** pre-projection point $z=y_k-1/2-a_ks_k$ by $\pm d_k$. By (E.9) rescaled to radius $1/2$, one displacement has projected magnitude at least $d_k$ for a positive step: take the outward sign, since clipping then leaves $\min(1/2,|z|+d_k)$. The shift matters: on $[0,1]$ with kink at zero, both signs at $z=-1,d=1/4$ would clip to zero. Assign the successful sign of the update (opposite noise sign) to the first interval of uniform length $p_k/2$, breaking the tie at zero deterministically; assign the other to the next such interval. This preserves the conditional law. Only these **designated intervals**, not the gap events, need be independent.

Since $t\mapsto\log(e+t)/t$ decreases ($t/(e+t)<\log(e+t)$), $d_k\le b_k$. Thus $p_k\ge\min(1,a_k^2/b_k^2)$. Either there are infinitely many saturated terms or truncation of the latter sequence changes only finitely many terms. Consequently $\sum p_k=\infty$. For each fixed tail start $m$, the chance of no designated draw through $N$ is at most $\exp(-\sum_{k=m}^N p_k/2)\to0$. Intersect the resulting full-measure events over integer $m$. Infinitely many successful updates thus give gaps at **$k+1$**, where eventually $d_k=b_{k+1}$. The limsup is at least 1 in this branch.

## 4. Reverse audit

For a positive lower limsup it suffices that after each integer cutoff some evaluated index attains the threshold. In §3 the witness is a post-update iterate selected by a fresh draw, on a countable intersection for a *single* law. Neither that law nor the objective is selected by the event. In §2 every cutoff is passed by the deterministic sequence $n_j$ on one deterministic run, not by restarting at $n_j$. Its entire profile is fixed by the steps, not by values observed at those times. The energy choice itself uses the infinite schedule, permissible here only because the schedule is predetermined. There is no need to intersect events for different instances or schedules. This proves the target, not failure of big-O at the same scale.

## 5. Comparison with the written proof and implication verdict

The reconstruction above uses the published smooth clock and a centered absolute value. It does not need the manuscript's discontinuous profile or its asymmetric two-point law. The following checks concern the [manuscript](../paper/last-iterate-sgd/lower-bound.md) as written, not a substitution of a different proof for an unchecked one.

|Dependency|Attempted failure and check|Attribution|
|---|---|---|
|[Movement](CriticalMovement/README.md#2-finite-cutoff-proof)|An inclusive last step would change the coefficient. In the finite swap $k<n$, the integral from $k$ bounds the sum from $k+1$. Multiplying $4k^{-1/4}\ell_k^{-3/4}$ by $b_k$ gives $4/\sqrt{k\ell_k}$. Cauchy–Schwarz and division by the divergent mass give the stated liminf; $N=1$ contributes zero.|Direct Hardy consequence [4]; §1 gives a second check by summation by parts. Not a new inequality.|
|[Joint selection](StaircaseBarrier/README.md#2-joint-selection-before-constructing-the-function)|Two infinite sets might be disjoint, but one requirement is eventual. With $r_j=4^{-j}$, a scale drop by eight makes the slope fall by at least two. The other two requirements use $b_n\le r_j^2/(8M)$ and $b_n S_n\le r_j^2/16$ on the **same** index. Positivity and strict increase persist for all finite stages.|Additional diagonal choice proved here in §2 with alternative constants; not (E.1)–(E.2).|
|[Bands and entry](StaircaseBarrier/README.md#3-a-fixed-objective-and-admissible-oracle)|The lower band owns each shared endpoint. The selected monotone slope supports its integral on both sides, including at jumps and zero. Distinct adjacent slopes give a kink. The cap $a_k h(t)\le t/4$ holds on every band and above the top, so no jump can enter below $3r_j/2$ from above $2r_j$. After entry, nonincrease keeps the slope at most $m_j$, even if entry is exactly at the upper edge. The strict-prefix charge leaves more than $23r_j/16$; empty post-entry sum and no entry are harmless. The area from $r_j/2$ to $r_j$ gives $b_{n_j}/2$.|Written crossing is valid but not essential: B.9 cannot be applied to a discontinuity; changing to §2's continuous interpolation makes it applicable. Plateau geometry and area are inherited [3].|
|[One-sided law](ProjectedShock/README.md#1-independent-checks)|For a positive step put $d=1+b_k/a_k$. Centered values $-d,1/d$ with odds $1:d^2$ have mean zero and variance one. Adding one gives the claimed law and second moment two, with mean a valid supporting slope even at the left face of the box. Zero steps instead return one. For $x=a_k/b_k$, the probability $x^2/(x^2+(1+x)^2)$ is at least $\min(1,x^2)/5$, tight at one. Thus even sparse saturated spikes count. Clipping $t_k+b_k$ cannot spoil the lower bound once $b_k\le1$. Only uniform-threshold events are independent; $b_k\ge b_{k+1}$ transfers to the correct clock.|Alternative implementation. The step-aware variance allocation, favorable sign and recurrence of (E.4)–(E.11) [3] adapt directly as in §3, not by keeping the old heights.|

**Decision.** Retain the written deterministic theorem at level 2; reject a standalone novelty pitch based on D1. Neither OPW's statements nor blind substitution into their prescribed clock give it. But Hardy plus their proof machinery **with one elementary diagonal retuning** suffices. The narrow candidate contribution is matching a schedule-selected low-movement time to each plateau height while controlling every step by a common cap. The different policy order makes this possible. No separate crossing principle, original Hardy estimate or new stochastic mechanism is required. This is a mathematical reduction, not evidence that someone has or has not already published the combination. The bounded search, including version and citation checks [2][5][6], cannot establish priority. Reopen on an actual earlier implication, a violated hypothesis or a contrary upper guarantee in exactly this model.

## Sources

[2] https://arxiv.org/abs/2611.24151
[3] https://arxiv.org/pdf/2611.24151v1
[4] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[5] https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2611.24151
[6] https://export.arxiv.org/api/query
