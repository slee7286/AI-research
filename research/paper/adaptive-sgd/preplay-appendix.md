# The cost of committing before play

Working appendix · ungraded candidate for the feedback comparison. Not a change to a locked edition.

**Proposition (pre-play).** On $D=[0,1]^2$ start at $X_0=(1,0)$ and pay for every call, including a zero step. At $i\ge1$ announce a finite $a_i\ge0$ before receiving $G_i$ and set $X_i=\Pi_D(X_{i-1}-a_iG_i)$ by Euclidean projection. For **each** Borel law $Q$ of a whole such step sequence, drawn privately before play independently of the oracle innovations, there is **one** instance fixed before the draw with

$$\limsup_{t\to\infty} t^{1/4}\big(F(X_t)-\min_D F\big)=+\infty\quad\text{almost surely}.$$

This includes point masses; the steps need not be mutually independent. The objective is convex and globally Euclidean 1-Lipschitz on the plane. The Borel oracle on every public prefix sees the present commitment but no private coins or future steps. Its conditional mean supports $F$ globally at $X_{i-1}$ and its conditional raw second moment is at most two.

**Choose times from the law.** Write $E=\sum_{i\ge1}\sqrt i\,a_i^2$ and $S_t=\sum_{i=1}^t a_i$. On $E<\infty$, $S_t/t^{1/4}\to0$: split at fixed $r$ and bound the remaining sum by $(2\sqrt t\sum_{i\ge r}\sqrt i\,a_i^2)^{1/2}$ by Cauchy–Schwarz. Take $t$ then $r$ to infinity. Put $\rho_j=8^{-j}$, $\eta_j=\rho_j^3$ for $j\ge1$. Choose strictly increasing positive integers $t_j$ with

$$ Q(E<\infty,\ S_{t_j}>\eta_j t_j^{1/4})\le2^{-j},\qquad A_j=2\eta_j t_j^{1/4}\ge A_{j-1}+1,\quad A_0=8.$$

For each fixed $j$ both tests hold on a tail by bounded convergence of the indicators and growth of the deterministic scale. Summability makes $S_{t_j}\le A_j/2$ eventually on almost every finite-energy path. No expected energy bound or observation of a draw is needed.

**One instance for both cases.** Use the plateau, continuous multiplier and signed shocks of Ou, Paudice and Wang (arXiv:2611.24151v1, §3.1, Appendix E), with law-selected heights. In centered coordinates $(u,v)=X-(1/2,1/2)$ put $F(X)=(|u|+\phi(v))/2$, where $\phi(v)=\int_0^{|v|}\psi(w)\,dw$. Set $\psi(0)=0$, $\psi=\beta_j=\rho_j/A_j$ on $[\rho_j/2,2\rho_j]$, constant above the first plateau, and linear between adjacent plateaus. Since $2\rho_{j+1}=\rho_j/4$, the joining slopes are in $[0,4/A_j]$. Thus $\psi$ is nondecreasing, 1-Lipschitz also at zero, and $0<\psi(w)\le\min(w,1)$ for $w>0$. The objective has the stated convexity and Lipschitz bound and minimum zero at the center.

At the source $(u,v)$ of call $i$ use $\operatorname{sgn}(0)=0$ and

$$b_i=\min(1/2,\sqrt i\,a_i^2),\quad d_i=\sqrt{1+\sum_{k\le i} b_k},\quad s_i=\min(1/2,\sqrt{d_i}\,i^{-1/4}),\quad p_i=\min(1/4,a_i^2/(2s_i^2)).$$

Draw a uniform $V_i$ on $[1/2,3/2]$ and, independently, $J_i=1,-1,0$ with probabilities $p_i/2,p_i/2,1-p_i$, using fresh independent uniforms. Return

$$G_i=(\operatorname{sgn}(u)/2+J_i s_i/a_i,\ V_i\phi'(v)/2),$$

with zero quotient at zero step. This public Borel formula works even on prefixes outside the law's support. By symmetry and $\mathbb E V_i=1$ it gives a global subgradient in mean; the raw second moment is at most $1/4+1/2+13/48=49/48$ since $p_i(s_i/a_i)^2\le1/2$ with the same convention. These checks hold even given the private schedule and all past innovations.

**Fix a schedule for the proof only.** If $E=\infty$, $d_i\to\infty$ (truncation preserves divergence). With $d_0=1$,

$$p_i\ge b_i/(2d_i)\ge(d_i-d_{i-1})/2.$$

At least one shock sign leaves the horizontal distance from center at least $s_i$, even after clipping to $[-1/2,1/2]$. Thus the conditional chance is at least $p_i/2$ on positive steps and the bound is trivial at zero. By iterated conditioning the chance of missing throughout $[m,n]$ is at most $\exp(-\sum_{i=m}^n p_i/2)$. This vanishes for every $m$ as $n$ increases. Infinitely often the scaled gap is at least $i^{1/4}s_i/2\to\infty$.

If $E<\infty$, let $w_t$ be the absolute vertical coordinate after $t$ calls. Almost surely it never vanishes: it starts at $1/2$, clipping cannot create a hit at the interior center, and each positive step from nonzero distance needs one exact value of the atomless multiplier. Zero steps hold. Induct and take a countable union. Eventually $a_i\to0$ allows a finite tail start $r$ with $\lambda_i=a_iV_i/2\le1/2$ for $i\ge r$. There $w_i=w_{i-1}-\lambda_i\psi(w_{i-1})$ without reversal or clipping. This update is nondecreasing as a function of input distance. Comparing with $2\rho_j$ gives

$$\min(w_i,2\rho_j)\ge\min(w_{i-1},2\rho_j)-\lambda_i\beta_j.$$

Eventually $w_{r-1}>2\rho_j$ and, outside the selection exceptions, $S_{t_j}\le A_j/2$. Summation gives $w_{t_j}\ge2\rho_j-3\beta_j A_j/8>\rho_j$. Integrating just the interval $[\rho_j/2,\rho_j]$ yields

$$t_j^{1/4} F(X_{t_j})\ge t_j^{1/4}\rho_j\beta_j/4=1/(8\rho_j)\to\infty.$$

The recursion and countable limsup tests are measurable. Integrate these probability-one innovation sections over $Q$. Both cases use exactly the same instance. A feedback rule can be run against that same public kernel, but the argument cannot condition on its realized future steps. The comparison is between separate laws, not pointwise dominance. $\square$
