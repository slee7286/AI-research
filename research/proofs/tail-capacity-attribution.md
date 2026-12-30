# Can one finite-energy path clear every late prefix barrier?

ICML · D1 credit check · 30 December 2026 · [Search, editions and exclusions](../experiments/d-one-tail-capacity-attribution-sources.json) · [Existing discrete proof](weighted-movement.md)

For each positive finite nondecreasing $L_n$ with $L_n/n$ eventually nonincreasing to zero, put

$$
B_n=(L_n/n)^{1/4},\quad A_1=0,\quad A_{n+1}=A_n+a_n,\quad E=\sum_{k\ge1}a_k^2/B_k^2,\quad M=\sum_{n\ge1}1/(nL_n).
$$

The claim under review is $M<\infty$ iff there exists **one** deterministic sequence of finite $a_k\ge0$ with $E<\infty$ and $\liminf_n B_n A_n>0$. The sequence may depend on the profile. There is no oracle or probability in this statement.

## 1. Controls: operator boundedness is not feasibility

**Screened lead only.** Ou, Paudice and Wang v1, p. 10, Theorems 4.1–2, compare a negative log power with a shifted positive-log upper rate. Lemma E.3, p. 37, (E.10), uses Cauchy–Schwarz on a tail with fixed weight $\sqrt k$ to get $A_N=o(N^{1/4})$.[1] This is the constant-profile implication, not the required two-way input.

**Inclusive control.** Okpoti, Persson and Wedestig, pp. 237–238, (1.3), (1.5), (1.9), report Bennett's test for all nonnegative sequences. Match (2.1), Theorem 1(i), Remark 1(i)* on pp. 239–241 at $s=p=q=p'=2$: use (1.9), not a bound singular at the endpoint.[20] With $v_k=B_k^{-2}$ and $u_n=n^{-3/2}L_n^{-1/2}$, their norm bound is $C\le2A_2$, where

$$
A_2^2=\sup_{m\ge1}\left(\sum_{k\le m}v_k^{-1}\right)\left(\sum_{n\ge m}u_n\right)
\le\sup_{m\ge1}(2\sqrt m-1)(2/\sqrt m+m^{-3/2})\le4.
$$

Indeed, bound $L$ by $L_m$ on the two respective sides so the factors cancel. Keep the first term and integrate the remaining decreasing power in each sum. In the product $2/m\le2/\sqrt m$. Thus

$$
\sum_n (B_n A_n)^2/(nL_n)=\sum_n u_n A_n^2\le\sum_n u_n A_{n+1}^2\le16E.
$$

This recovers 16 even for the inclusive sum, not just the [manuscript's strict sum](../paper/last-iterate-sgd/square-proof.md). The earlier D3 comparison used a looser $24E$. A positive eventual floor now forces finite mass. For the converse add $a_k=1/(kB_k)$: $E=M$ and $B_n/B_k\ge2^{-1/4}$ for $\lceil n/2\rceil\le k<n$, giving $B_n A_n\ge2^{-5/4}$ for $n\ge2$. This witness is not supplied by the all-input test.

## 2. What the level-function theorem actually supplies

Use Gord Sinnamon, *The level function in rearrangement invariant spaces*, Publ. Mat. 45 (2001), 175–198. Take Lebesgue measure on the positive half-line, extended by zero to the rest of the real line, and $X=L^2$. This is a regular nonatomic Borel measure, finite on left rays, and $X$ is rearrangement invariant. Unequal point masses would **not** meet (2.1), p. 177.[145]

For nonnegative locally integrable $f$, write $F(x)=\int_0^x f$, $Pf(x)=F(x)/x$ for $x>0$. The second term in $P$ on p. 181 is absent because total measure is infinite. By (1.1), p. 175, Theorem 3.1, p. 181 and Proposition 4.6, p. 190 at $p=p'=2$, $P$ is bounded on $L^2$ and for **all** such $f$ one has [145]

$$
D(f):=\sup_{h\ge0\ \mathrm{nonincreasing},\ \|h\|_2\le1}\int_0^\infty f h\ \asymp\ \|Pf\|_2.
$$

This is the average in the original order, not the average of a rearrangement. Do not first assume $f\in L^2$ or even $D(f)<\infty$. The latter restriction in Theorem 4.4(a), p. 189, would not suffice by itself.[145]

Proposition 2.1(b,c), p. 178, starts with bounded functions supported to the left of a finite endpoint. Definition 2.3 and the paragraph following it on p. 179 take $f_j=\min(f,j)\mathbf1_{(-\infty,j]}$ and $f_j^\circ\uparrow f^\circ$, extending (b,c), not the full interval representation (a). Corollary 2.4, p. 180, gives $\|f^\circ\|_2=D(f)$ when finite.[145]

Crucially, the proof of Theorem 3.1, p. 181, **uses the left-ray indicator** to obtain prefix domination for every truncation and every endpoint. Thus one nonnegative level function satisfies $\int_0^x f^\circ\ge F(x)$ at every $x>0$ by monotone convergence.[145] The stray closing bracket after the left integral's domain in the printed Proposition 2.1(b) is absent from the July 2000 author copy (pp. 3, 5–6); the journal proof itself gives the unambiguous inequality.[135][145]

**Constant check.** The proof on p. 181 uses $f_j^\circ\le P(f_j^\circ)$ and Lemma 3.2 to obtain $D(f)\le3\|Pf\|_2$. In (3.1)–(3.2), p. 183, the disjoint level intervals are compared with rightward intervals of length equal to the cumulative measure at the right endpoint. This length can be larger than the original length, whereas Lemma 3.3, p. 184, uses equality.[145] In $L^2$ the comparison follows immediately: each nonnegative coefficient squared multiplies at least its old length, and overlaps add nonnegative cross terms. Pass from finite sums by monotone convergence. The moved sum is at most $2Pf_j$ since the original intervals contributing at $x$ are disjoint, lie to its left and end at or after $x/2$. This checks the factor three by the triangle inequality; it is not the discrete factor sixteen.

## 3. From simultaneous constraints to a single level function

**Result (written proof, level 2).** The scalar iff is an application of §2. The inputs are the norm equivalence and the common majorizing primitive, not a printed theorem about step sizes.[145] Here are the additional steps.

**Fix the tail.** Choose a finite $K\ge2$ beyond which $B$ is nonincreasing. Let $H_0=0$, $H_k=0$ for $k<K$ and $H_k=1/B_{k+1}$ for $k\ge K$. This is nondecreasing, including the jump. Feasibility is equivalent to $A_{k+1}\ge H_k$ for all $k\ge1$ with finite energy. In fact divide any eventually feasible sequence by its positive eventual floor, then increase $a_1$ by the largest remaining positive deficit, if any. Only finitely many constraints can have deficits, and this costs finite energy. Conversely the normalized inequalities give a floor of one from $K+1$ on. This normalization concerns existence, not preservation of the energy value.

**Use intervals, not atoms.** Put $d_k=B_k^2$, $T_0=0$, $T_k=\sum_{j\le k}d_j$ and $I_k=(T_{k-1},T_k]$. The intervals fill the half-line since $L_k\ge L_1>0$. On $I_k$ set

$$
f=(H_k-H_{k-1})/d_k,\qquad g=a_k/d_k.
$$

Both are nonnegative, locally integrable, and can vanish. Their integrals up to $T_k$ are $H_k$ and $A_{k+1}$ respectively. Linear interpolation on each cell therefore makes the normalized inequalities equivalent to $F(x)\le\int_0^x g$ everywhere. Moreover $\|g\|_2^2=\sum_k a_k^2/d_k=E$. The current step $a_n$ never helps meet the constraint at $n$.

**Evaluate the average.** Eventually

$$
T_{k-1}\asymp T_k\asymp k d_k=\sqrt{kL_k},\qquad
H_{k-1}=1/B_k\le H_k\le (1+1/k)^{1/4}/B_k.
$$

For the clock upper bound sum $\sqrt{L_k/j}$ over $j\le k$; for the lower bound use $d_j\ge d_k$ on the last half before $k$. The barrier ratio uses $L_{k+1}\ge L_k$ as well as eventual monotonicity of $B$. Thus on every sufficiently late cell the integral satisfies

$$
\int_{I_k}(Pf)^2\,dx\asymp \frac{d_k}{B_k^2(k d_k)^2}=\frac1{kL_k}.
$$

Earlier cells contribute finitely since the slopes there are finite, including at the origin. This gives $\|Pf\|_2<\infty$ exactly for $M<\infty$, without any smoothness, strict decrease or regular variation.

**Necessity.** A feasible sequence gives $Pf\le Pg$, hence $\|Pf\|_2<\infty$ by boundedness. More precisely, integrating the prefix comparison over superlevel sets of any nonnegative nonincreasing test $h$ gives $\int fh\le\int gh$ by Tonelli, since those sets are initial intervals up to endpoints. Thus $D(f)\le\sqrt E$ for every normalized candidate.

**Sufficiency.** Finite mass gives $D(f)<\infty$ and the **same** $f^\circ\in L^2$ for all prefixes by §2. Take $a_k=\int_{I_k} f^\circ$. These are finite, their sums dominate $H_k$ and Cauchy–Schwarz gives

$$
\sum_k a_k^2/d_k\le\sum_k\int_{I_k}(f^\circ)^2=D(f)^2.
$$

Together the inequalities identify the minimum energy for the fixed normalized obstacle as $D(f)^2$ when finite. There is no assertion of a positive minimum over arbitrary floors. No compactness or exchange of horizon and sequence is needed: the monotone limit and the uniform norm control both occur in the source proof.[145]

## 4. Reverse check and limits of the attribution

Read the construction backwards, starting with **any** nonnegative square-integrable density dominating $F$ in primitive order. For $n\ge K+1$ its integral through $T_{n-1}$ sums precisely the first $n-1$ cell masses, so multiplication by $B_n$ gives at least one. Replacing the density by its cell means preserves those endpoint constraints, cannot raise cost, and restores domination even inside the cells. Going the other way, an increment from $A_n$ to $A_{n+1}$ spreads over length $B_n^2$, not $B_{n+1}^2$. Thus the minimum above is for the original energy and does not require an index-shift estimate.

**Independent analytic check (same integrator).** For $g\ge0$, Cauchy–Schwarz bounds $(Pg(x))^2$ by $2x^{-3/2}\int_0^x \sqrt{s}\,g(s)^2\,ds$. Interchanging integrals gives $\|Pg\|_2\le2\|g\|_2$. Conversely if $u=Pf\in L^2$, take $g(s)=\int_s^\infty u(t)\,dt/t$. By Tonelli $\int gh=\int uPh\le2\|u\|_2\|h\|_2$ for nonnegative $h\in L^2$, so $g\in L^2$. Now

$$
\int_0^x g(s)\,ds=\int_0^x u(t)\,dt+x\int_x^\infty F(t)\,dt/t^2\ge F(x)
$$

because $F$ is nondecreasing. This separately checks both directions of feasibility, not the attribution or optimality of this second density.

**Boundary checks.** For $L_n=1$, mass diverges; even though a single large first step clears any fixed finite list, no finite-energy path clears a tail. For $L_n=\log^2(n+2)$, $L_n/n$ eventually decreases to zero by differentiation and the mass converges by integral comparison. The §1 witness has finite normalized energy but $\sum_k\sqrt{k}a_k^2=\sum_k1/(k\log(k+2))=\infty$. Thus the fixed-weight hypothesis of (E.10) cannot replace the profile test.[1]

| Input | Necessity | Sufficiency | Credit |
|---|---|---|---|
| Inclusive test, pp. 237–241 [20] | Insert weights, dominate strict prefix, sum a positive floor | Add the explicit witness | Bound explicit; synthesis only |
| Level function, pp. 178–181, 183, 190 [145] | Spread increments, interpolate, evaluate the average | Same clock, source's infinite majorant, take cell integrals | Both directions by short application; not verbatim |
| Stochastic last-iterate criterion | Needs an actual fixed hard instance for each schedule | Needs a uniform guarantee over the stated problem class | Neither scalar input proves this; priority open |

Keep the shorter discrete argument in the [square proof](../paper/last-iterate-sgd/square-proof.md). Reopen this credit decision on a defective implication, a corrected source or a closer explicit predecessor, not merely a different proof of the same estimate.

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[135] https://www.math.uwo.ca/faculty/sinnamon/pdf/rilevel.pdf
[145] https://mat.uab.cat/pubmat/fitxers/download/FileType:pdf/FolderName:v45%281%29/FileName:45101_08.pdf
