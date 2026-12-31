# The two cuts in P.4 count disjoint targets

31 December 2026 · [registered check](../experiments/square-fixed-profile-necessity-trace.md#review-icalp), written level 2. Only the [Track A print](../paper/icalp/layout-audit.md) `c8785a88257ada191ec800a64c06dfdf8363327be00daba638bba81b1cd16441`: pp. 2–3, p. 5 theorem and P.1, p. 9 P.4. Assume the printed root guarantees. This is a statement about the true counts approximated, not about the identity of emitted units.

For sufficiently large integer $W$ and known integer $1\le L\le2^{\lfloor(\log_2 W)^{1/5}\rfloor}$, let $D=2^{\lceil\log_2 L\rceil}$, so $L\le D<W$. There are at most $W$ labeled occurrences, keys in $\{1,2\}$, integer $1\le s\le a\le\min(s+L,2W+L)$. At every output tick $W+L\le t\le 2W+L$ set $b=t-L$, $x=b-W$. For every threshold $z$, an occurrence with key $k$ has total multiplicity $1_{k\le z}1_{x<s\le b}$ in the two targets, for every arrival tie order.

**Follow one qualifying occurrence.** Let $e=D\lceil s/D\rceil$. In its period $(e-D,e]$ use positions $s-e+D$ and $e-s+1$ in the forward and reverse roots. Each root receives at most $W$ inputs. Processing precedes the first output: on every tick process arrivals, expire through $x$ even on silence, close and emit at positive period ends $b$, then answer when required. Before closure, any needed open period intersects $[\max(1,t-L),t]$. Even at $L=D$ this touches at most two periods: two stamps in nonadjacent periods differ by at least $D+1$.

The three critical times satisfy
$$
 a\le s+L\le e+L<s+W+L.
$$
Before $s+L$ the stamp is too new even if stored. From $s+L$ up to but excluding $e+L$, the forward prefix covers it. This segment is empty at $s=e$. At closure all ties have been processed, including arrivals at $e+L$, and even $e-D+1>e-W$. Closure includes the period once, with zero forward contribution. From then until $s+W+L$ the occurrence belongs only to the closed target. At $s+W+L$ it expires, including on silence. Intersect these intervals with the required output ticks. An unqualified key enters neither sum.

**Read backward from the cuts.** Put $p=\lfloor x/D\rfloor+1$, $h=\lfloor b/D\rfloor$, $c=hD$. Since $b-c<D<W$, $x<c$ and $p\le h$. The surviving part of period $p$ is the reverse cut $pD-x\in[1,D]$, representing $(x,pD]$. When $D$ divides $x$ it is a whole period, not cut zero. The following closed periods supply $(pD,c]$ and the unclosed forward cut supplies $(c,b]$. The three disjoint lengths add to $W$. In particular $x$ and $b+1$ are out; $x+1$ and $b$ are in. At the first output $x=0$; for $D=1$ every output is a closure. At $b=2W$ every required stamp has arrived, even in the last unfinished period. No flush is needed or authorized.

**What actually telescopes.** In a closed period with $x<e$, let $y=\max(x+1,e-D+1)$. The surviving emitted mass before bucket approximation is $\sum_{q=y}^e(F(q)-F(q+1))=F(y)$ since $F(e+1)=0$. Earlier suffix truths dominate the one at $y$, so their estimates retain its lower envelope under the running minimum; the term at $y$ gives the upper envelope. For $x\ge e$ no emitted mass is live. There is no query of a retired root. Removing all buckets ending at or before $x$ loses no live unit. Expired units inside a straddler belong to the separate [ordered counting error](tied-carries.md), not to the true membership ledger. Treating an individual difference as an exact input count would be unjustified.

Reopen for a changed interface, lost arrival or duplicated target, not for an irregular synthetic difference. No new delay range, lifetime bound, general quantile result or implication from asynchronous prior work.
