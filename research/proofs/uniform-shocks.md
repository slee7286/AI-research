# Uniform integrability still permits recurrent shocks

31 December 2026 · Written level 2 · [Trial, editions and review](../experiments/paid-destination-tail-transfer.md#review-last-iterate-sgd). References to earlier files are at `6deae39cd6dc5d8438d0af5d2b6f1d335fc1f225`. Hermes gpt-6.3-astra designed the fixed-law atom thinning and return argument. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending.

## Statement

Fix the deterministic A.4 pair first. There exists one law of globally convex sample losses and one jointly Borel subgradient selection, both fixed before the IID draws, for which
\[
\sup_{x\in D}\mathbb E\big[\|G(x,W)\|^2\mathbf 1_{\{\|G(x,W)\|>T\}}\big]\longrightarrow 0,
\qquad
\Pr\!\left(\limsup_{n\to\infty}\frac{f(x_n)-\min_D f}{B_n}=+\infty\right)=1.
\]
Here \(D=[0,1]^2\), \(x_1=(1,0)\), and \(x_{n+1}=\Pi_D(x_n-a_nG(x_n,W_n))\) in the Euclidean norm. The losses are integrable at each point of the plane; their mean is globally convex and 1-Lipschitz, the mean selection supports it globally, and the raw second moment is at most \(3/4\) everywhere on D. There is no simultaneous square-integrable envelope. The probability is over the samples for this single instance, not over schedules.

The distinction is quantitative: the squared amplitude charged to mark j at a query is only \(1/(4\sqrt j)\), but the total opportunity probability over the queries assigned that mark is \(3/(16j)\). This allows recurrent shocks of growing normalized size.

## Derivation

1. **Freeze the pair.** Use iid-selection.md:21 and enveloped-accumulation.md:18–29 verbatim for the pair: start at \(p=c=1\), take \(q=p4^c,\ p'=q4^q\), set \(L_n=c\) on \([p,q)\) and \(L_n=cn/q\) on \([q,p')\), and restart at \((p',c4^q)\). Set \(B_n=(L_n/n)^{1/4}\), \(a_n=B_n/\sqrt n\). The ratio \(L_n/n\) goes from \(c/p\) down to \(c/q\), stays there through the restart since \(c4^q/p'=c/q\), and loses a factor \(4^c\) per cycle. Thus \(1\ge B_n\downarrow0\); since \(L_n\ge1\), \(1\ge a_n\ge n^{-3/4}>0\) and \(\sum a_n=\infty\). The following blocks label sample choices only; they do not redefine either sequence.

2. **A single mark law.** For integers \(j\ge1\) put
   \[
   I_j=[4^{j-1},4^j)\cap\mathbb N,\qquad w_j=2^j j^{1/4},\qquad p_j=\Pr(W=w_j)=\frac{1}{4j4^j}.
   \]
   Put the remaining mass at \(w_0=0\). The positive mass is at most \(\frac14\sum_{j\ge1}4^{-j}=1/12\); \(\mu=\mathbb EW=\frac14\sum_{j\ge1}2^{-j}j^{-3/4}\le1/4\). The marks are distinct and \(p_j w_j^2=1/(4\sqrt j)\). This sequence vanishes but is not summable.

3. **Global losses.** Write a point as \((t,y)\). Let
   \[
   H(t)=\tfrac12\int_0^t\min(1,\max(0,s))\,ds,\qquad
   \ell_W(t,y)=H(t)+y/2+W(-y)_++W-\mu.
   \]
   The last constant distinguishes even the restrictions to D. The derivative of H is continuous, nondecreasing and in \([0,1/2]\). Every loss is finite and convex on the plane because \(W\ge0\); absolute integrability at each point follows from \(\mathbb EW<\infty\). The mean is \(f(t,y)=H(t)+y/2+\mu(-y)_+\). Its vertical slopes lie in \([1/2-\mu,1/2]\), so its Euclidean Lipschitz constant is at most \(\sqrt{1/2}\). On D, \(\min_D f=f(0,0)=0\) and \(\Delta(t,y)\ge y/2\).

4. **A query-only selection.** Before sampling form \(s_1=1,\ s_{n+1}=(1-a_n/2)s_n\). These numbers are strictly decreasing and positive. Define \(J(t)=j\) on \((s_{4^j},s_{4^{j-1}}]\) for \(j\ge1\) and zero outside their union. These disjoint half-open intervals give a Borel map including at endpoints and the accumulation point. Set \(G(t,y,W)=(H'(t),g(t,y,W))\), with
   \[
   g=\begin{cases}
   1/2 & y>0,\\
   1/2-W\mathbf 1_{\{W=w_{J(t)}\}} & y=0,\\
   1/2-W & y<0.
   \end{cases}
   \]
   This map is jointly Borel. At zero it picks an endpoint of the sample's vertical subdifferential \([1/2-W,1/2]\); elsewhere it is the derivative. This checks every point of the plane, not just the trajectory. Integrating the sample supporting inequality is legal since \(\|G\|\le1+W\) and both function values are integrable. In particular at the face with label \(j\ge1\), \(\mathbb Eg=1/2-p_jw_j\in[1/2-\mu,1/2]\); label zero gives \(1/2\). No step, index, history or additional randomness is supplied to the selection.

5. **All feasible queries, including those never visited.** Except for the single matching positive mark at a labelled face point the squared norm on D is at most \(1/2\). At such a point the full second moment is
   \[
   H'(t)^2+1/4+p_j(w_j^2-w_j)\le 1/2+1/(4\sqrt j)\le3/4.
   \]
   On the match itself the squared norm is at most \(w_j^2-w_j+1/2\le w_j^2\). Thus for \(T>1\) the supremum of the tail expectations is at most \(\sup_{j:w_j>T}1/(4\sqrt j)\to0\). This is a supremum, not a sum: at each query at most one mark contributes. Conversely any simultaneous envelope Z must dominate \(w_j-1/2\ge w_j/2\) on \(\{W=w_j\}\), by testing \((s_{4^{j-1}},0)\) for each j. Even these countably many tests force \(\mathbb EZ^2\ge\sum_{j\ge1}1/(16\sqrt j)=\infty\). The feasible moment and support conclusions hold conditionally at each iterate since it is measurable in the past draws and \(W_n\) is fresh and independent of them.

6. **Opportunities versus hits.** Write \(x_n=(t_n,y_n)\). On \([0,1]\), \(H'(t)=t/2\); projection is coordinatewise and cannot change the tentative horizontal coordinate. Induction gives \(t_n=s_n\) on every path, so \(J(t_n)=j\) exactly for \(n\in I_j\). The events \(O_n=\{W_n=w_j\}\) for \(n\in I_j\) are independent, with
   \[
   \sum_{n\in I_j}\Pr(O_n)=(4^j-4^{j-1})p_j=\frac{3}{16j}.
   \]
   By independent Borel–Cantelli, infinitely many opportunities occur almost surely. A hit is \(O_n\cap\{y_n=0\}\). No independence of hits is asserted. Every non-hit, including an opportunity above the face, gives \(y_{n+1}=(y_n-a_n/2)_+\). If there were only finitely many hits, the divergent remaining step sum would return y to zero in finite time and leave it there until the next opportunity, necessarily another hit. This is a pathwise contradiction on the event of recurrent opportunities.

7. **Actual next iterate.** At a hit in \(I_j\), \(y_{n+1}=\min\{1,a_n(w_j-1/2)\}\). Since \(\sqrt n\le 2^j\), \(w_j-1/2\ge w_j/2\) and \(B_{n+1}\le B_n\),
   \[
   \frac{\Delta(x_{n+1})}{B_{n+1}}
   \ge\frac12\min\left\{\frac1{B_n},\frac{w_j-1/2}{\sqrt n}\right\}
   \ge\frac12\min\left\{\frac1{B_n},\frac{j^{1/4}}2\right\}.
   \]
   Both terms diverge along the infinitely many hits, because every block is finite. This includes clipping at one and indices across profile joins. No limiting frequency of visits to the face is assumed.

## Independent check

For a common envelope Z, summing the probabilities of Z ≥ d√n is bounded by E[Z²]/d² for d positive, by counting how many n can fit for each realized Z. Uniform integrability at individual queries has no such sum. The independent events here are availability of a particular atom on the prescribed horizontal clock; the vertical state is not used to select the opportunity law.

I checked supporting slopes globally on both sides and all face points including the accumulation point. Each query pays at most one excess squared mass 1/(4√j), but testing all left-time endpoints forces any common envelope to sum divergent disjoint costs. The normalized next height is bounded below by the minimum of the clipping ceiling and a growing fourth root. No independence of actual hits or rate for return times is needed.

## Attribution and limits

Ou, Paudice and Wang 2611.24151v1 Thm 4.1 and Appendix E (E.4)–(E.11) use a conditional step-dependent shock mechanism, not this fixed IID selection. iid-selection.md retained nonvanishing tail charge; enveloped-accumulation.md rules out the result under a common envelope.

The selection is discontinuous across marked parts of a nonsmooth boundary. This concerns one deterministic pair, not all schedules or adaptive feedback. Reopen on a failure of joint measurability, the uniform tail inequality, or the projected next-index lower bound.
