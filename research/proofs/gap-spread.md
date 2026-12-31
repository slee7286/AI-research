# A small shared spread need not reduce blind exploration

[Registered decision and independent review](../experiments/square-integrated-sufficiency-credit.md#review-reward-blind-rl) · Written proof, level 2 · 31 December 2026.

Use the [branch experiment](branch-disclosure.md). Each episode chooses one of $K\ge2$ branches then one of two actions, observing a fresh Bernoulli outcome. Nature fixes all means and one branch $j$; only success there pays. The learner sees $j$ after $n$ episodes and can target $m$ more. Output may be randomized. For each fixed instance and task require value within $\epsilon$ of optimal with probability at least $1-\delta$, for $0<\epsilon\le1/16$, $0<\delta\le1/10$. Write $g_i$ for the first mean minus the second, $L=\epsilon^{-2}\log(1/\delta)$ and $B=m+n/K$.

**Proposition.** If $\max g_i-\min g_i\le 2\epsilon$, $B\ge3L$ suffices and $B\ge21L/256$ is necessary. This includes equality in the spread bound. It is not a theorem about all possible task classes.

1. **Achievability (inherited).** Cycle branches and alternate actions within each, continuing the alternation on $j$ after disclosure. At least $m+\lfloor n/K\rfloor$ visits to $j$ give $t=\lfloor B/2\rfloor$ samples per action, retaining equal counts. This is deterministic for each fixed $j$, even for odd counts, $n<K$, $m=0$ or $n=0$. Output the empirical winner at $j$. For $|g_j|\le\epsilon$ either action suffices. Otherwise the centered signed sum over $2t$ independent observations has log moment generating function at most $t\lambda^2/4$: each term's tilted variance is at most $1/4$, and the centered log moment and its derivative vanish at zero. Exponential Markov at $\lambda=2|g_j|$ bounds misordering including ties by $e^{-tg_j^2}\le\delta$, since $B\ge3L$ implies $t\ge L$ here. No union bound and no pooling of unequal base means.

2. **Choose the task from a law.** Fix an arbitrary learner. Under $P_0$ every pair is $(1/2,1/2)$. Its blind history law is independent of which task will be disclosed. Fix a deterministic minimizer $j$ of the expected blind visits in that law. Use this same $j$ in the full null and in all alternatives. The number $T$ of visits to $j$ across both phases satisfies $E_0T\le n/K+m=B$. Neither a realized least-visited branch nor a visit count under a detectable alternative is used.

3. **Choose the side before play.** Write $x_a$ for the returned policy's joint probability of branch $j$ and action $a$. Thus $x_1+x_2\le1$ even when the output sends mass elsewhere. Use $a_+=1,a_-=2$. At least one sign $s\in\{+1,-1\}$ has $P_0(A_s)\ge1/2$, where $A_s=\{x_{a_s}\le1/2\}$: the events cover the output space. Fix such a sign from the full null law for this $j$, not the realized policy. For any $0<h\le\epsilon$ let $P_{s,h}$ give branch $i$ the pair $((1+g_i)/2,(1-g_i)/2)$ with

   $$g_i=s\big(h+2\epsilon\,\mathbf1\{i=j\}\big).$$

   All means are interior, since $w=2\epsilon+h\le3\epsilon$. There is one exceptional branch. All other gaps are $sh$, and the spread equals $2\epsilon$ for either sign. This legal subfamily suffices for necessity against learners allowed arbitrary nuisance means.

4. **Decision event for mixed policies.** In this alternative, $p=(1+w)/2$ is optimal. Loss equals $w x_{3-a_s}+p(1-x_1-x_2)\ge w(1-x_{a_s})$ because $p\ge w$. On $A_s$ it is at least $w/2>\epsilon$. Thus $P_{s,h}(A_s)\le\delta$ for every positive $h$. By grouping likelihoods on this event and its complement (log-sum inequality), writing $q=P_0(A_s)$, $r=P_{s,h}(A_s)$,

   $$D(P_0\Vert P_{s,h})\ge {\rm kl}(q,r)\ge q\log(1/r)-\log 2\ge \tfrac16\log(1/\delta).$$

   The middle bound uses binary entropy at most $\log 2$; $1/\delta\ge10\ge2^3$. PAC is used only at the alternative, not to force a decision under the tied null.

5. **Adaptive information price.** Include the independent learner tape, including output selection, and condition before each fresh outcome. At a common history the same action kernel, disclosure, relabeling and output map contribute no likelihood ratio. Under the null the conditional divergence for either action at a branch of absolute gap $u$ is

   $$d(u)=\tfrac12\log\frac{1/2}{(1+u)/2}+\tfrac12\log\frac{1/2}{(1-u)/2}=-\tfrac12\log(1-u^2).$$

   Summing conditional expectations, with $N=n+m$, gives $D=E_0T\,d(w)+(N-E_0T)d(h)\le B d(2\epsilon+h)+N d(h)$. This does not condition on final counts. For each **fixed finite** budget the last upper bound holds against the same positive information requirement for every $h>0$ in the range. Take $h\downarrow0$ only in this scalar bound. No strict loss claim at $h=0$, uniform convergence over budgets or interchange of a probability limit with policy optimization is needed. Since $-\log(1-z)\le z/(1-z)$ for $0\le z<1$,

   $$\tfrac16\log(1/\delta)\le B d(2\epsilon)\le B\,\frac{2\epsilon^2}{1-4\epsilon^2}\le B\,(128/63)\epsilon^2.$$

   This proves the stated constant. Equivalently, any strict budget violation permits a sufficiently small *positive*, prechosen $h$ contradicting PAC. If both budgets vanish the upper information bound is zero.

6. **Contrast.** The previous unrestricted and common-pair controls have sufficient $3L$ and necessary $3L/256$ for $m+n/K$ and $m+n$, respectively. The new lower bound also applies to unrestricted tables by inclusion. For one exactly common signed gap, even with different baselines, the shared order still follows: sample a single reference branch in both phases, transfer only the empirical ordering to $j$, and use the common-pair subfamily for necessity. This argument does not require pairing observations across different baselines. At $m=0$, blind cost here is order $KL$ rather than $L$; at $n=0$ both cost order $L$. For example $K=64$, $m=0$, $n=\lceil3L\rceil$ suffices for a common pair but gives $B\le4L/64<21L/256$ here. More generally any proposed universal pooled multiplier can be defeated by choosing $m=0$, $n$ that multiple of $L$ rounded up, and $K$ sufficiently large. The matching criterion is for the full class, not each table separately.

### Comparison

[Du, Huang and Sun, ICML 2023](https://proceedings.mlr.press/v202/du23b/du23b.pdf) §3, Assumptions 3.1–3.3, Theorems 4.1 and 5.1: a shared linear representation, task diversity and a design or context condition, with exact best arms or policies for all tasks on one event. Theorem 4.1 is gap dependent. In our alternatives the signed gaps have population variance $4\epsilon^2(K-1)/K^2$; even the centered contrast can have vanishing diversity. The experiment supplies no uniform conditioning and requires success only for the task fixed before sampling. The allowance for targeted episodes after disclosure is essential. Conversely the present two-action proof supplies no representation guarantee. Retain the [reward-free and hybrid comparisons](branch-disclosure.md); neither absence of direct transfer nor an elementary change of measure establishes novelty.
