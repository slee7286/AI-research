# AS01 · A jump can miss all the informative queries

[Trial and independent checks](../experiments/square-iclr-direct-transfer-audit.md#review-adaptive-sgd) · Written proof, level 2.

Work under the [predictable square protocol](../unassigned/adaptive-sgd.md). Fix $0<l<r<1$, $d=r-l$. Before choosing even the policy, define on the whole plane

$$ f_L(u,v)=\max\{l-u,u-r,(u-r)/2\},\qquad f_R(u,v)=\max\{l-u,u-r,(l-u)/2\}. $$

Every affine slope has norm at most one, so the maxima are convex and globally 1-Lipschitz. At the actual query use the horizontal slope of the **first** active face in the displayed order and an independent fair sign vertically. The conditional mean is an active subgradient even given the committed step. The conditional raw second moment is at most two. Exterior values agree and the horizontal responses at and beyond the left and right walls are respectively $-1,+1$ in both worlds.

The crossing of the falling and rising active faces puts the minima at $l+d/3$ and $r-d/3$, both of value $-d/3$. The two half-slope faces sum to $-d/2$, so the gaps sum to at least $d/6$ everywhere. In particular the two closed gap targets at $d/24$ are disjoint.

For each policy couple its entire private tape across worlds and share the fresh vertical signs. Both start at $(1,0)$. At a common exterior query with equal histories, predictability gives identical finite nonnegative steps. Responses and projected updates then coincide, including zero steps and moves across both walls. Induction yields one common first interior query time, possibly infinite, and identical histories through that **query and committed step**, not generally its response. A full crossing in either direction has horizontal displacement at least $d$, at most the step by projection. At each endpoint **both** gaps are at least $d/3$ since exterior values are nonnegative. Landing on a wall is not an interior query.

This is conditional cost, not forced delay: for a known interval a step from the initial point to its midpoint goes directly inside, and at that midpoint the two slopes differ. Zero steps never enter. There is no repeated-crossing theorem, impossibility result or gain over pre-play randomization here. The [earlier law selection](randomized-schedules.md) does not justify conditioning on a realized feedback trajectory.
