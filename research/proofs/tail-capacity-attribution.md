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

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[135] https://www.math.uwo.ca/faculty/sinnamon/pdf/rilevel.pdf
[145] https://mat.uab.cat/pubmat/fitxers/download/FileType:pdf/FolderName:v45%281%29/FileName:45101_08.pdf
