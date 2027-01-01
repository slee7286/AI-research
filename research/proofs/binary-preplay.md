# A binary obstruction to committing before play

**SGD-A2 · original direction · written proof, level 2.** [Independent checks, limitations and provenance](../experiments/paid-window-record-retention.md#review-last-iterate-sgd). Direct lower dependency for the adaptive manuscript. No appeal to a separate summability theorem.

## Proposition

Start at $X_0=(1,0)$ in $D=[0,1]^2$. On call $i$ announce a finite $a_i\ge0$ before seeing $G_i$ and pay one call, even at zero. Set $X_i=\Pi_D(X_{i-1}-a_iG_i)$ by Euclidean projection. For **each** Borel law $Q$ on $[0,\infty)^{\mathbb N}$, there is one convex globally Euclidean 1-Lipschitz $F$ on the plane and one public Borel kernel such that a private draw of the whole sequence from $Q$, independent of the oracle innovations, gives

$$\limsup_{t\to\infty}R_t=\infty\quad\text{almost surely},\qquad R_t=t^{1/4}(F(X_t)-\min_D F).$$

The kernel sees the public prefix including the current commitment, never the private seed or future choices. At every such input its mean supports $F$ globally at the current state, its raw second moment is at most $11/14$, and it has at most two possible replies, with the same deterministic vertical component. This is a conditional support bound, not a fixed alphabet, bounded noise or an IID law. Point masses are allowed; the steps need not be mutually independent.

## Proof

**1. Dates from the law.** Let $E=\sum_i\sqrt i\,a_i^2$ and $M_t=\sum_{i\le t}a_i$. On $E<\infty$, $M_t=o(t^{1/4})$: the tail starting at $r$ is bounded by $(2\sqrt t\sum_{i\ge r}\sqrt i\,a_i^2)^{1/2}$ by Cauchy–Schwarz. Divide by $t^{1/4}$, send $t$ to infinity to remove the fixed prefix and then $r$ to infinity. For $j\ge1$ put $\rho_j=8^{-j}$, $A_0=8$. Choose strictly increasing integers $t_j$ such that

$$Q(E<\infty,\ M_{t_j}>\rho_j^3 t_j^{1/4})\le2^{-j},\qquad A_j=2\rho_j^3 t_j^{1/4}\ge A_{j-1}+1.$$

For each fixed $j$ both conditions hold eventually by bounded convergence of the exceptional indicators and deterministic growth. Thus $M_{t_j}\le A_j/2$ eventually for $Q$-almost every finite-energy sequence. We never average the energy.

**2. Choose a minimum the vertical path cannot hit.** Set $\beta_j=\rho_j/A_j$ and define $\psi(0)=0$, $\psi(w)=\beta_1$ for $w\ge\rho_1/2$ and $\psi(w)=\beta_j$ on $[\rho_j/2,\rho_{j-1}/2)$ for $j\ge2$. This nondecreasing staircase satisfies $0<\psi(w)\le\min(1,w/4)$ for $w>0$. Put $\phi(v)=\int_0^{|v|}\psi(w)\,dw$ and $l(v)=\operatorname{sgn}(v)\psi(|v|)/2$, taking sign zero at zero.

For every finite word $l_1,\ldots,l_n$ in the countable alphabet $\{0\}\cup\{\pm\beta_j/2:j\ge1\}$ iterate $y_i=\Pi_{[0,1]}(y_{i-1}-a_i l_i)$ from $y_0=0$. Each endpoint is a Borel function of the sequence, independent of any choice of center. Its distribution has at most countably many atoms: at mass at least $1/m$ there are at most $m$. Choose $c\in(1/3,2/3)$ outside the union of these atoms over all words. For $Q$-almost every sequence no word ever hits $c$, including the actual word to be selected. Taking the union before selection avoids a conditioning error.

For $(x,y)$ write $u=x-1/2$, $v=y-c$. Take

$$F(x,y)=(|u|+\phi(v))/2,\qquad g(u)=\operatorname{sgn}(u)/2.$$

The signed slope $l$ is nondecreasing and integrates from zero to $\phi/2$. Integrating on both sides of each point proves global support, including at jumps. Hence $F$ is convex, has supporting vector $(g,l)$, Lipschitz constant at most $\sqrt2/2$, and unique minimum zero at $(1/2,c)$.

**3. One public protocol.** At the source $(x,y)=X_{i-1}$ compute from commitments through $i$

$$b_i=\min(1/2,\sqrt i\,a_i^2),\quad d_i=\sqrt{1+\sum_{k\le i}b_k},\quad h_i=\min(1/2,\sqrt{d_i}\,i^{-1/4}),\quad q_i=\min(1/8,a_i^2/(4h_i^2)).$$

Set $z=u-a_i g(u)$ and $e=1$ if $z\ge0$, $-1$ otherwise. Write $H=h_i/a_i$ at positive steps and zero otherwise. With fresh independent uniforms $U_i$ return $G_i=(g(u)+W_i,l(v))$, where

$$W_i=\begin{cases}-eH,&U_i<q_i,\\ eHq_i/(1-q_i),&U_i\ge q_i.\end{cases}$$

At zero $q_i=H=0$. The two deviations have mean zero and second moment $q_iH^2/(1-q_i)\le2/7$. Thus the raw bound is $1/4+1/4+2/7=11/14$. These finite-prefix Borel rules and bounds apply even to histories outside the schedule's support. The uniform is fresh conditional on the learner's independent private source and all earlier observations. This is one fixed instance for both cases below.

**4. Finite energy.** Fix a finite-energy sequence outside the two null exceptions. For $w_t=|X_t^{(2)}-c|$ we have $w_t>0$ at every finite time by coordinatewise projection and the word argument. On a tail $i\ge r$, $a_i\le1$. The proposed vertical move stays between the old value and the center, so

$$w_i=w_{i-1}-a_i\psi(w_{i-1})/2\in[7w_{i-1}/8,w_{i-1}].$$

If $w_{i-1}\ge4\rho_j$ then $w_i>2\rho_j$; otherwise $\psi(w_{i-1})\le\beta_j$. Consequently

$$\min(w_i,2\rho_j)\ge\min(w_{i-1},2\rho_j)-a_i\beta_j/2.$$

For all large $j$, $w_{r-1}>2\rho_j$, $t_j\ge r$ and $M_{t_j}\le A_j/2$. Sum through call $t_j$ to get $w_{t_j}\ge7\rho_j/4$. Integrating just on $[\rho_j/2,\rho_j]$ gives $R_{t_j}\ge t_j^{1/4}\rho_j\beta_j/4=1/(8\rho_j)\to\infty$. No monotonicity of the Euler map across jumps is assumed.

**5. Infinite energy.** For any such sequence $d_i\to\infty$: truncation either caps infinitely many terms or alters a finite prefix. Since $h_i^2\le d_i/\sqrt i$, $b_i\le1/2$ and $d_i\ge1$, both entries of the minimum defining $q_i$ are at least $b_i/(4d_i)$. Therefore

$$\sum_{i=m}^n q_i\ge(d_n^2-d_{m-1}^2)/(4d_n)\to\infty,\qquad d_0=1.$$

Given the independent pre-play draw the probability of no $U_i<q_i$ from $m$ to $n$ is at most $\exp(-\sum_{i=m}^n q_i)$. Almost surely infinitely many successes occur. Each has positive step and centered proposal $z+eh_i$ of magnitude $|z|+h_i$. Projection preserves magnitude at least $h_i\le1/2$. Thus along the successes

$$R_i\ge\tfrac12\min(i^{1/4}/2,\sqrt{d_i})\to\infty.$$

The recursion is Borel and the limsup event uses countably many levels and dates. Integrating probability-one innovation sections over $Q$ gives the joint claim. This last conditioning is **not** available for an endogenous step sequence. The all-prefix protocol nevertheless remains admissible when a feedback rule replaces the pre-play learner under a different law.

**Attribution.** Ou, Paudice and Wang, [arXiv:2611.24151v1](https://arxiv.org/abs/2611.24151v1), §3.1, (E.4)–(E.13), supply the flat coordinate, movement bound and divided shock mechanism. The law-first endpoint uses the original direction's [private schedules](randomized-schedules.md) and [fixed-law control](fixed-law-frontier.md). Compare the [continuous variant](../paper/adaptive-sgd/preplay-appendix.md). The changes here are the translated countable staircase and an outward shock with a compensating atom. No other manuscript is required for the proof.
