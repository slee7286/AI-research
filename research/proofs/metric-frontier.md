# A two-budget design for pseudometric branches · 31 December 2026

[Decision](../experiments/square-integrated-anonymous-proof-audit.md#review-reward-blind-rl) · Written argument, maturity 2. Hermes gpt-6.3-astra assisted with the argument, source comparisons, counterchecks and writing. Independent reconstruction by the AI integrator is not formal or human verification. No priority claim.

The blind coefficient is the best guaranteed mean squared slack, not the slack of an average distance. The targeted coefficient is one. This is a written proof with an internal independent check (proof maturity 2), for the branch experiment only.

For every finite $K\ge2$ (also $K=1$ by degeneration), every known pseudometric $d$ on $[K]$, $0<\epsilon\le1/16$, $0<\delta\le1/10$ and finite nonnegative integers $n,m$, define
\[
 a_{ij}=\left(1-\frac{d(i,j)}{2\epsilon}\right)_+,\quad
 R_j(p)=\sum_i p_i a_{ij}^2,\quad \rho=\max_{p\in\Delta_K}\min_j R_j(p),\quad
 B=m+n\rho,\quad L=\epsilon^{-2}\log(1/\delta).
\]
Then
\[
 B\ge (128/255)L\quad\Longrightarrow\quad\text{fixed-task PAC feasible}\quad\Longrightarrow\quad B\ge(21/256)L.
\]
One learner must work for every table of two Bernoulli means per branch in $[0,1]$ with signed gaps $g_i=\mu_{i1}-\mu_{i2}$ satisfying $|g_i-g_k|\le d(i,k)$ for all pairs, and every task $j$. Both are fixed before randomness. Each selected branch and action gives one fresh independent bit; only success on $j$ pays. Reveal $j$ after $n$ blind episodes, allow relabeling and $m$ further episodes. With probability at least $1-\delta$ over data and learner randomness, the returned policy's expected value must be within $\epsilon$ of optimal. Arbitrary baselines, adaptive sampling and mixed branch/action policies are allowed. This is not a simultaneous event over tasks.

The fair contrast, output rule and tied null come from [the spread-cap proof](slack-frontier.md). Here the blind design has to cover every possible disclosed column, and a hard displacement must satisfy all pair constraints at once.

1. **Implement the allocation.** The minimum of finitely many linear functions is continuous on the compact simplex; take a maximizer $p^*$, independent of the table and task. Equivalently maximize $t$ subject to $p\in\Delta_K$ and $R_j(p)\ge t$ for every $j$. Uniform sampling and $a_{jj}=1$ give $1/K\le\rho\le1$. Draw exactly $n$ independent blind branches from $p^*$, then visit $j$ exactly $m$ times. Use independent fair actions $A=+1,-1$ for actions 1,2. For bit $Y$, $X=A(2Y-1)\in\{-1,1\}$ has mean $[(2\mu_{i1}-1)-(2\mu_{i2}-1)]/2=g_i$ on branch $i$.

2. **A safe mixture, not a sign test.** For the disclosed $j$ set $b_t=a_{I_t j}$ at visited branch $I_t$, $W=\sum b_t$, $Q=\sum b_t^2$, $S=\sum b_t X_t$. Set $z=S/W$ if $W>0$, otherwise zero. Return a policy entirely on $j$ with action-one probability $[1/2+z/(4\epsilon)]_{[0,1]}$. For $u=|g_j|>0$ and $\sigma=\operatorname{sign}(g_j)$, $\sigma z\ge u-2\epsilon$ implies better-action mass at least $\min(1,u/(4\epsilon))$. For $u\le4\epsilon$ loss is then at most $u(1-u/(4\epsilon))=\epsilon-(u-2\epsilon)^2/(4\epsilon)$, and above that it is zero. Ties cost nothing.

3. **Conditional margin.** Condition only on the branch sequence of this nonadaptive design for the fixed task. The contrasts remain independent. Since $\sigma g_i\ge u-d(i,j)$, each visit contributes at least $b_t(2\epsilon-d(I_t,j))=2\epsilon b_t^2$ to $E[\sigma S\mid I]-(u-2\epsilon)W$, including zero weights. The centered log mgf of $-\sigma b_t X_t$ is at most $\lambda^2 b_t^2/2$: its value and derivative vanish at zero and its second derivative is a tilted variance bounded by $b_t^2$. Exponential Markov at $\lambda=2\epsilon$ bounds conditional failure by $e^{-2\epsilon^2 Q}$. This bound is one if $W=0$; no coverage assumption was smuggled in.

4. **Integer visits without a union bound.** Replacing random $Q$ by its mean in that exponential would use Jensen backwards. Instead integrate exactly, writing $x=2\epsilon^2$:
\[
 P(\mathrm{fail})\le e^{-xm}\Big(\sum_i p_i^*e^{-x a_{ij}^2}\Big)^n
 \le \exp\{-xm-n(1-e^{-x})R_j(p^*)\}.
\]
Indeed the convex exponential lies below its endpoint chord on $[0,1]$ as a function of $a^2$, and $1-y\le e^{-y}$. Now $1-e^{-x}\ge x-x^2/2=2\epsilon^2(1-\epsilon^2)\ge(255/128)\epsilon^2$. The bound is at most $\exp[-(255/128)\epsilon^2 B]$. This works even if a target gets no direct visit. All realized counts are integral and sum to the exact budget. Only one fixed column is evaluated, so no $\log K$ cost.

5. **Fix the hard task before play.** Take any learner and the all-fair null $P_0$. Let $N_i$ count blind visits, $v_i=E_0 N_i$. The null prefix law does not depend on the unrevealed task. Select a deterministic minimizer $j$ of $\sum_i v_i a_{ij}^2$. For $n>0$, $v/n$ is a feasible allocation, so the minimum is at most $n\rho$; for $n=0$ it is zero. Under the full null with this same disclosure let $x_+,x_-$ be the returned joint masses on $j$ and actions 1,2. Since $x_++x_-\le1$, the events $A_s=\{x_s\le1/2\}$ cover the sample space. Fix $s$ with $P_0(A_s)\ge1/2$. Neither choice uses a realized transcript.

6. **Simultaneously satisfy every pair constraint.** For each $0<h\le\epsilon$, set $w=2\epsilon+h$, $u_i=(w-d(i,j))_+$ and $g_i=s u_i$ with means $((1+g_i)/2,(1-g_i)/2)$. They are interior since $u_i\le3\epsilon$. The positive part is nonexpansive, hence $|g_i-g_k|\le |d(i,j)-d(k,j)|\le d(i,k)$, even for two non-targets or distinct points at distance zero. In fact any feasible gaps with $g_j=s w$ must have $|g_i|\ge u_i$; the displayed table attains all these minima together. On $A_s$ its loss is
\[
 w x_{-s}+\tfrac{1+w}{2}(1-x_+-x_-)\ge w(1-x_s)\ge w/2>\epsilon.
\]
Thus $P_{s,h}(A_s)\le\delta$. At $h=0$ this strict test could fail for a half mixture. No correctness demand at a tied null forces the decision.

7. **Information for both adaptive phases.** Grouping the laws on $A_s$ and its complement (log-sum, or Jensen on each part) and bounding binary entropy by $\log 2$ gives
\[
 D(P_0\Vert P_{s,h})\ge\tfrac12\log(1/\delta)-\log 2\ge\tfrac16\log(1/\delta).
\]
Include the learner's independent random tape through output. On a common history only fresh bits have likelihood factors; disclosure, reward relabeling, choices and the output rule are identical maps. For either action the conditional fair-to-alternative divergence before the bit is $f(u_i)=-\tfrac12\log(1-u_i^2)$. Summing conditional expectations of log ratios gives
\[
 D(P_0\Vert P_{s,h})=E_0\sum_{t=1}^{n+m}f(u_{I_t})\le\sum_i v_i f(u_i)+m f(w).
\]
The learner need not stay on $j$ after disclosure. No conditioning on final adaptive counts and no comparison of counts across different laws occurs. For these fixed finite budgets take $h\downarrow0$ only in the numerical upper bound: $u_i\to 2\epsilon a_{ij}$. Since $-\log(1-y)\le y/(1-y)$,
\[
 f(2\epsilon a)\le\frac{2\epsilon^2a^2}{1-4\epsilon^2}\le\frac{128}{63}\epsilon^2a^2.
\]
Consequently $\log(1/\delta)/6\le(128/63)\epsilon^2 B$. A strict budget violation already contradicts PAC at some positive prechosen $h$. This completes the match.

## Independent checks and correction

**Reverse the loss implication.** For $u\le\epsilon$ both on-task actions suffice. For $u>\epsilon$ failure requires better-action mass below $1-\epsilon/u\in(0,1)$. Unclipping this strict inequality requires $\sigma z<2\epsilon-4\epsilon^2/u\le u-2\epsilon$, the final difference being $(u-2\epsilon)^2/u$. This checks the margin without assuming that a sign was learned.

**Paired likelihood check and inherited error.** On the same null paths use both signs in step 6. Write $L_\pm=dP_{\pm,h}/dP_0$. At each observed bit the factors are $1\pm A_t(2Y_t-1)u_{I_t}$. Even with history-dependent choices,
\[
 \sqrt{L_+L_-}=\prod_t\sqrt{1-u_{I_t}^2}=\exp[-\textstyle\sum_t f(u_{I_t})].
\]
Split its null expectation on $A_+$ and $A_+^c\subseteq A_-$. Cauchy–Schwarz bounds the two terms by $\sqrt{P_+(A_+)P_-(A_+)}$ and $\sqrt{P_+(A_+^c)P_-(A_+^c)}$, each at most $\sqrt\delta$. Jensen now gives $E_0\sum_t f(u_{I_t})\ge\tfrac12\log(1/\delta)-\log 2$ without the binary KL test or choosing a likely sign. This also checks that the exposure law is the null, not the law under an alternative.

The last sentence of research/proofs/slack-frontier.md:21 is incorrect if read as $E_0\sqrt{dP_{s,h}/dP_0}\le2\sqrt\delta$ for the single alternative used there. The complement need not be rare under the null. Concrete legal check: $K=2,D=2\epsilon,\epsilon=1/16,\delta=1/100,n=0,m=600,h=1/128$. Use that proof's fair-action clipped learner; $600>L/2+1$ and its failure bound is 0.009210 or less. Both signs have null event probability at least half by symmetry. All visits are direct, $w=17/128$, and single-sign affinity is $[(\sqrt{1+w}+\sqrt{1-w})/2]^{600}\simeq0.264008>0.2$. The base exceeds $399/400$ by squaring, and $(399/400)^{600}>1/5$ by exact integer comparison. This refutes only the shortcut. The scalar KL proof and its constants stand; the paired calculation repairs the check.

**Allocation stress tests.** Constant off-diagonal distance $D$ gives $R_j=r^2+(1-r^2)p_j$, $r=(1-D/(2\epsilon))_+$, hence the old coefficient. All-zero distances give one; all off-diagonals at least $2\epsilon$ give $1/K$. Zero-distance classes separated by at least $2\epsilon$ give the minimum class mass, optimized by equal class masses regardless of size. For sizes $1,K-1$ uniform branch sampling guarantees only $1/K$ instead of $1/2$. With no blind visits only $m$ enters; with no targeted visits only $n\rho$ enters. Both zero violate necessity.

## Related guarantees

Li et al., arXiv:2305.10282v1 p. 12, Theorem 1 (37a,b): occupancy and miscoverage thresholds for historical behavior data plus interaction, not the necessary price of designing a prefix before a particular task is disclosed. Ridel and Cohen, PMLR 306 Theorem 5.1 pp. 7–8: planning from reward-free data after exploration, no targeted second collection. Du, Huang and Sun, PMLR 202 Theorem 4.1 p. 6: shared linear structure, diversity and joint identification rather than a fixed-task event with arbitrarily small gaps. No imported RL theorem or claim for general dynamics. The allocation is an exact optimization of a coefficient in constant-factor inequalities, not an exact finite-sample optimality theorem for the policy.
