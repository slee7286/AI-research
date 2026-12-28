# Completed event-time ranks · ICALP Track A

## When a delay costs no extra order of space

Consider a deterministic one-pass algorithm for at most $N$ records over $U$ ordered keys. An event at integer time $s$ arrives between $s$ and $s+L$, within a horizon $T$. At every tick $t$ from $W+L$ to $T$, after all arrivals, a supplied threshold asks for the number of keys at or below it in $(t-L-W,t-L]$. Count ties separately. The allowed error is $\varepsilon$ times the population **of this window**. The external clock advances without records. There is no bound on the number at a timestamp.

**Baseline, not a contribution.** Fix $U$ and $c>1$. For $W\le N\le W^c$, $2W+L\le T\le W^c$, $4<1/\varepsilon\le\sqrt W$, $0\le L<W$ and $L=O(\varepsilon^{-1}\log W)$, the optimal worst-case working space, including pending events, is $\Theta(\varepsilon^{-1}\log^2 W)$ bits. In particular a positive delay in this range does not change the order compared with ordered input.

The key is to separate delay in **ticks** from delay in **records**. All records could be early at once. But only the counts by key at each pending timestamp must be released to an ordered counting algorithm. Conversely, asking for the largest key reveals the window population. The binary counting lower bound still applies if ones become delayed records and zeros become silence. Making zeros into other keys would change the denominator.

[Proof and literature comparison, §§2–4](../../proofs/watermark-rank.md): a specialization of Datar, Gionis, Indyk and Motwani's counting arguments, with explicit expiration, singleton and bit accounting. Written, not formally verified. The result concerns forward ranks, not selection at a supplied quantile. It does not follow by substituting a current observation window for a completed window.

## What would justify continuing?

At $U=2$, $N=W$, $T=2W+L$, $\varepsilon=1/8$, take $L=\lceil\log W\log\log W\rceil$ for large $W$. Our comparison leaves a factor $O(\log\log W)$ between the upper and lower bounds. This may be entirely an artifact of exact pending counts. The direct asynchronous literature has not been cleared. Require an aligned prior-proof check before claiming a separation or investing in a new algorithm. [Scope decision and counterchecks](../../experiments/watermark-rank-priority.md).
