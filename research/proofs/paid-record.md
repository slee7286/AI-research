# A visit and a moving record suffice after the motion estimate

**SGD-REC · constructive direction · written proof, level 2.** [Independent checks and credits](../experiments/paid-window-record-retention.md#review-adaptive-sgd). This replaces only the deduction *from* the energy estimate, not its geometric proof. The [earlier comparison proof](paid-destinations.md) is not an input.

## Statement and dependencies

Start at $X_0=(1,0)$ in $D=[0,1]^2$. Let $F$ be globally convex and Euclidean 1-Lipschitz on the plane, $S=\arg\min_D F$ and $d_t=F(X_t)-\min_D F$. Commit $a_i\ge0$ finite before seeing $G_i$, pay one call, and set $X_i=\Pi_D(x_i-a_iG_i)$, $x_i=X_{i-1}$. Write $E_i$ for expectation given the pre-reply information, including the commitment. A fixed public-history Borel kernel may see that commitment, not future steps or private randomness. Assume $g_i=E_iG_i\in\partial F(x_i)$ globally and $E_i\|G_i\|^2\le2$. Center by $\xi_i=G_i-g_i$. Neither bounded replies nor independence across calls is required.

Use the [unchanged rule](paid-standalone.md#1-the-rule-and-a-finite-invoice). Pay $a_1=0$. For each dyadic block of calls $[n,2n)$, $n\ge2$, set

$$b=n^{-1/4},\quad P=n/2,\quad m=\lceil n^{5/8}\rceil,\quad J=\lfloor P/m\rfloor,\quad t_l=n+P+lm.$$

At $u=x_n=X_n$ take $P$ zero-step probes starting at call $n$. Open iff their average has norm strictly greater than $b/4$. If open, use successive slots $[t_{l-1},t_l)$ of $m$ calls at $32/(nb)$ until the first failure or exhaustion of $J$ slots. Failure means $D_l:=\|x_{t_l}-u\|<2lm/n-b/4$. All other calls are holds. Restart only the bookkeeping. In particular no slot's own test determines whether its final step is paid or applied. Our only imported estimate is the [stopped motion bound](paid-motion-stopped-telescope.md):

$$\mathcal E=\mathbb E\sum_{i\ge1}\sqrt i\,a_i^2<\infty. \tag{P}$$

For each instance, almost surely for each rational $\epsilon>0$ and all sufficiently late dyadic starts,

$$\min_{n\le t\le2n}d_t\le\epsilon b,\qquad \max_{2n\le t\le4n}d_t\le2\epsilon b.$$

Hence $t^{1/4}d_t\to0$ almost surely. Every index in these conclusions counts replies, including zeros. We prove the retention estimate first so that an initial coarse visit suffices to start the argument.

## 1. Retention without a monotone trajectory

Expansion before projection and global support give, simultaneously for every $z\in D$,

$$\|X_i-z\|^2-\|x_i-z\|^2\le-2a_i(F(x_i)-F(z))+a_i^2\|G_i\|^2-2a_i\langle\xi_i,x_i-z\rangle. \tag{1}$$

Fix $n$. Let $Z_t$ be the earliest point attaining the smallest gap from $n$ through $t$, $V_t=\|X_t-Z_t\|^2$. These are measurable analysis variables for fixed $F$, not information supplied to the learner. For $i>n$, use $Z_{i-1}$ in (1). The drift is nonpositive; a strict improvement resets the new distance to zero, while a tie keeps the old comparator. Thus $E_i V_i\le V_{i-1}+2a_i^2$ and $V_n=0$.

Put $h=\epsilon b$ and stop at the first $V_t\ge h^2$ in $[n,4n]$, with first time $\tau=\infty$ for a miss. The mask $1_{\{\tau\ge i\}}$ is pre-reply, so telescoping the stopped increments gives

$$h^2\Pr(\tau\le4n)\le\mathbb E V_{\tau\wedge4n}\le2\mathbb E\sum_{n<i\le4n} a_i^2.$$

Dividing by $h^2$ gives the factor $2\sqrt n/\epsilon^2$. Each call is charged at most twice since $i/4\le n<i$. By (P), Borel–Cantelli and a countable intersection over tolerances,

$$0\le d_t-\min_{n\le k\le t}d_k\le\sqrt{V_t}=o(b)\quad(n\le t\le4n) \tag{2}$$

uniformly almost surely. Lipschitz continuity is essential here; the control is not of total travel.

## 2. Find a visit without selecting noise

Let $w=\min_{n\le t\le2n}d_t$ and choose $z=\Pi_S u$ **before** the probes. This measurable choice is possible because $S$ is nonempty compact convex. Write $\delta=\|u-z\|$. For the probe error $e=P^{-1}\sum_{i=n}^{n+P-1}\xi_i$, martingale orthogonality gives $\mathbb E\|e\|^2\le2/P$. Consequently $e=o(b)$ a.s. along dyadic starts, since $\sum_n (Pb^2)^{-1}<\infty$ there. On closure all conditional means support at the same point, even when they differ. Their average gives

$$w\le d_n\le (b/4+\|e\|)\delta.$$

For the rest use the **whole deterministic block**. Set

$$C_n=\sum_{n\le i<2n}a_i^2\|G_i\|^2,\qquad M_n=-2\sum_{n\le i<2n} a_i\langle\xi_i,x_i-z\rangle.$$

Then $\mathbb E C_n\le2\mathbb E\sum a_i^2$ and $\mathbb E M_n^2\le16\mathbb E\sum a_i^2$ over that block: $E_i\|\xi_i\|^2\le2$, the squared diameter is two, and earlier increments are known before each later reply. By (P) the sums over dyadic $n$ of both expectations divided by $b^2$ are finite. Hence $U_n=C_n+|M_n|=o(b)$ a.s.; for each $c>0$, $\sum_n\Pr(U_n>cb)<\infty$ by Markov on $C_n$ and $M_n^2$. No conditioning on the last reached slot is involved.

When open and $J>0$ let $l$ be the terminal reached slot, $q=lm/n$. All active sources have paid indices in $[n,2n]$. Since probes and the residual calls have zero step, the block's total step is $32q/b$ and $x_{2n}=x_{t_l}$. Summing (1) yields

$$64q\,w/b\le\delta^2-\|x_{2n}-z\|^2+U_n\le\min\{\delta^2,2\delta D_l\}+U_n. \tag{3}$$

The second drop bound follows by expanding the endpoint square about $u$. There is no general lower bound on mass from (P).

- A failure, even at $l=J$, forces $2q-b/4>D_l\ge0$. Thus $q>b/8$ and $w/b\le\delta/16+U_n/(8b)$. In particular when $\delta\le\epsilon$, an all-high window would require $U_n>60\epsilon q>(15/2)\epsilon b$.
- If all pass, $q=Jm/n\ge1/2-m/n\ge1/4$ eventually, so $w/b\le(\delta^2+U_n)/16$. In fact reaching capacity then spends at least $1024q\ge256$ in weighted energy, only finitely often a.s. by (P). Zero capacity occurs only at early starts.

A passed nonterminal slot mandates the next full slot. A cut inside a slot is not a test and grants no hold. In (3) the last slot contributes the calls through $t_l-2$ **and** the crossing call $t_l-1$, even if $t_l=2n$. The killed slots and leftover $P-Jm$ calls cost time but have zero increments. At the next start the state is carried; no telescope between different minimizers is used.

## 3. Bootstrap on the paid clock

First use $\delta\le\sqrt2$: $w=O(b)$. By (2), $\max_{2n\le t\le4n}d_t\le w+o(b)$, so $d_t\to0$ by coverage. Only now does $\delta\to0$: otherwise a subsequence of anchors would converge by compactness to an optimum a positive distance from $S$. Reinsert this in the closure and open estimates to obtain $w=o(b)$. Equation (2) now gives the two stated bounds, and $t^{1/4}d_t\le2\sqrt2\epsilon$ on the second window. Let rational $\epsilon$ decrease to zero.

In particular, every late destination of block $[M,2M)$, including an initial probe, a partial slot or a hold licensed by closure, failure or exhaustion, lies in $[2n,4n]$ for $n=M/2$. This includes the next block's first probe at $2M$. A long chain of holds gets a new certificate each block; a bound dated at the last movement would not suffice.

## 4. Separate checks

**Latest low.** Launch an excursion from each $k$ with $d_k<h$, $n\le k<4n$. Stop on the next strict low, distance at least $h$ from $X_k$, or $4n$, retaining a crossing on ties. The indicator of launch and no earlier termination is known before each tested reply. On its first edge the old gap equals $d_k$; on every subsequent live edge it is at least $h$. By (1), expected terminal squared distance is bounded by twice the expected step-square cost of the live edges, including termination. Excursions use disjoint edges even with consecutive lows. Summing over deterministic $k$ gives the same crossing probability bound. After a strict low, a first gap at least $2h$ entails a crossing from the latest low. Use a visit at $h/2$ to avoid equality. This is independent of the earliest-record selection.

**Simultaneous prefixes.** For an alternative to the fixed block comparator, form $Y_i=a_i(\langle\xi_i,x_i\rangle,\xi_i)$, with $E_i\|Y_i\|^2\le6a_i^2$. Stop the block prefix sum at first norm at least $\lambda b$ or the end. Counting the crossing gives probability at most $6b^{-2}\mathbb E\sum a_i^2/\lambda^2$. Thus the maximum norm is $o(b)$ a.s. by (P). Differences of prefixes paired with $-2(1,-z)$ now cost at most $4\sqrt3$ times that maximum for **every** minimizer and every subinterval simultaneously. Repeating (3) on the executed prefix through the last failure, rather than on the whole block, is therefore valid even with retrospective selection. Do not center a selected terminal increment separately. Neither argument constructs a second comparison path.

Credit: the projected square is classical (Yousefian, Nedić and Shanbhag, [Proposition 1](https://arxiv.org/abs/1105.4549v1)); compare the original direction's [stopped sublevel argument](stopped-sublevel.md). The issue here is how the paid test supplies the visit and a moving comparator protects every subsequent destination, not a new projection inequality or a new exponent.
