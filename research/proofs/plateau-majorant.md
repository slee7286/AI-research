# A decreasing target that no regular majorant can handle

[Registered test](../experiments/plateau-majorant-obstruction.md) · [Theorem 1](../paper/last-iterate-sgd/README.md#theorem-1-exact-criterion) · 28 December 2026. Written counterexample, level 2. The obstruction concerns a comparison of sequences, not the behavior of SGD.

## 1. What would transfer?

For a sequence $B$ of finite positive real numbers indexed by positive integers, write

$$
W(B)=\sum_{n\ge1}\frac{1}{n^2 B_n^4}.
$$

Suppose $B$ is nonincreasing to zero with $W(B)=\infty$. A way to extend the divergent side of Theorem 1 would be to find a positive $T$ decreasing weakly to zero with $nT_n^4$ nondecreasing, $W(T)=\infty$ and $T_n\ge B_n$ eventually. Indeed, put $L_n=nT_n^4$ in that theorem. For each deterministic schedule the **same** fixed instance, on the **same** probability-one event, would give

$$
\limsup_n \Delta_n/B_n\ \ge\ \limsup_n \Delta_n/T_n=+\infty.
$$

Here $\Delta_n$ is the nonnegative last objective gap. There is no change of iterate, oracle, event or instance with the multiplier. A minorant would give the wrong inequality.

**Counterexample.** There is a single such $B$ for which **every** finite positive $T$ eventually dominating $B$ with $nT_n^4$ eventually nondecreasing has $W(T)<\infty$. We do not even need $T$ itself to decrease or tend to zero. Both cutoffs may depend on $T$.

## 2. Original mass

Let $N_k=2^{k^2}$ for $k\ge1$, $I_k=\{N_k,\ldots,N_{k+1}-1\}$, and set

$$
 B_1^4=1/2,\qquad B_n^4=1/N_k\quad(n\in I_k).
$$

Take positive fourth roots. The prefix meets the first plateau at $N_1=2$. The values are finite, positive and nonincreasing, and tend to zero. Each plateau contains the integers from $N_k$ through $2N_k-1$, since $N_{k+1}/N_k=2^{2k+1}$. Thus

$$
 \sum_{n\in I_k}\frac1{n^2B_n^4}
 \ge N_k\sum_{n=N_k}^{2N_k-1}\left(\frac1n-\frac1{n+1}\right)=\frac12.
$$

These disjoint contributions prove divergence. Directly, each of the first $N_k$ terms exceeds $1/(4N_k)$. The mass is concentrated near the **start** of a plateau, just where $n B_n^4$ has dropped back to one.

## 3. Every regular majorant loses divergence

Fix any candidate $T$ and put $R_n=nT_n^4$. Let $m$ be large enough that domination and monotonicity of $R$ both hold from $m$ onward. For every $k\ge2$ with $N_k-1\ge m$, the last index of the preceding plateau forces, for **all** $n\in I_k$,

$$
 R_n\ge R_{N_k-1}\ge (N_k-1)B_{N_k-1}^4
 =\frac{N_k-1}{N_{k-1}}=2^{2k-1}(1-2^{-k^2}).
$$

Using $N_k$ in place of $N_k-1$ in the inherited record would be unjustified: $B$ has already jumped down at $N_k$. Retaining the first term of the harmonic sum and integrating the rest gives

$$
\begin{aligned}
\sum_{n\in I_k}\frac1{n^2 T_n^4}
&=\sum_{n\in I_k}\frac1{nR_n}\\
&\le \frac{N_{k-1}}{N_k-1}\left(\frac1{N_k}+\log\frac{N_{k+1}-1}{N_k}\right)\\
&\le 4^{1-k}\big(1+(2k+1)\log 2\big).
\end{aligned}
$$

The last inequality uses $N_k-1\ge N_k/2$. The series in $k$ converges, and the omitted prefix contributes finitely many finite terms. Larger choices of $R$ only reduce the mass. This argument places no restriction on how $T$ is constructed or what future values it uses.

## 4. Independent dyadic check

Discard the seam estimate and start instead at $p=2^{k^2-1}=N_k/2$. For all sufficiently large $k$, $p\ge m$ and $N_{k-1}\le p<N_k$. Thus $R_p\ge p/N_{k-1}=4^{k-1}$. The plateau $I_k$ is the disjoint union of exactly $2k+1$ integer intervals $2^j\le n<2^{j+1}$ with $k^2\le j<(k+1)^2$. On each, $R_n\ge R_p$, so each of its $2^j$ terms is at most $2^{-j}4^{1-k}$. The block costs at most $(2k+1)4^{1-k}$ without a harmonic integral or a last-index comparison. The ratio of successive bounds is $(2k+3)/(4(2k+1))\le7/20$ for $k\ge2$. A cutoff inside any plateau affects only a finite prefix. This proves the same conclusion by a second count.

## 5. Scope

The [capped enlargement](tail-capped-enlargement.md) starts with nondecreasing $nB_n^4$; it was never a way to restore that property after repeated drops. This example rules out **any** such whole-tail repair preserving divergence, not just the capped formula. Even if $T_n\ge c B_n$ only for some fixed $c>0$ on a tail, apply the argument to $T/c$: $W(T/c)=c^4 W(T)$.

No schedule has been constructed or ruled out for this $B$. In particular $W(T)<\infty$ at a larger scale does not imply a guarantee at $B$. A direct necessity proof or one comparing only at suitable witness indices is a different question. Theorem 1 stays in its stated class. No priority, formal verification or external review is claimed.
