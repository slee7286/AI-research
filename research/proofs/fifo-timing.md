# One bit in the time of a FIFO publication

31 December 2026 · Written argument, level 2 · [Trial and integrator review](../experiments/square-paid-prefix-certificate.md#review-colt) · pass on the registered question.

A gap remains between square root and two thirds for timing. No better rate in the original value-blind model follows.

## Statement and model

```text
Timing alone suffices. For every integer T ≥ 256 let d = 2, C = 2√T and B = ⌊T^(3/5)⌋. Write
    V_FIFO for the minimax expected regret with the informed timing rule of
    research/experiments/square-paid-prefix-certificate.md:97–103. Then

    ⌊√T⌋/2 ≤ V_FIFO ≤ O(T^(2/3)) = o(T^(7/10)).

One policy fixed before the table gives the upper bound uniformly for every oblivious joint
    table of binary pairs and dates s ≤ b_s ≤ T with physical U ≤ C. Expectation is only over
    its independent fair bits. The publication limit holds on every tape. The comparator is the
    single best expert on the original T labels, including labels ignored by the predictor. This
    meets the registered little-o criterion; it does not identify the exact new minimax order.

Control: research/paper/colt/all-cap.md (A), lines 11–23. Here Q_C = T/(1+√T) is of order √T, so
    Q_C+B is of order T^(3/5), and the original order is T^(7/10). Restricting that value-blind
    publisher to one-use FIFO could only strengthen its lower bound. The improvement therefore
    does not require greater freedom to choose payloads. The direct theorem is unchanged.
```

## Derivation

```text
1. Physical accounting and score. Put g_s = ℓ_{s1}−ℓ_{s2}, w_s = 1+b_s−s. For each chain P the
    closed intervals are disjoint, so ∑_{s∈P} w_s ≤ T. Multiplying √w_s by the unit column sums
    in A:15–17 and using row Cauchy–Schwarz gives

       ∑_s √w_s ≤ √T U ≤ 2T.                                      (1)

   This is A:47, not a graph input. Let H be the least power of two with H³ ≥ T², D = 2H, L =
    ⌈√T⌉. Set a_s = g_s if w_s ≤ H and zero otherwise. This classification is made only on
    delivery. The publisher maintains the integer sum of the a_s that have returned. For
    analysis put

       q(z) = clip_[0,1](1/2 − z/D),   G_t = ∑_{b_s<t} a_s,   x_t = q(G_t).

   No issuer needs G_t. This score is constant across empty deliveries. At a nonempty end tick
    the publisher processes the whole batch, including immediate returns. A long report is
    excluded only from the score, never from the FIFO queue.

2. Regret of the target probabilities. Fix either endpoint u ∈ {0,1} as the weight on expert
    one. Write P_t = ∑_{s<t}a_s for the analysis-only issue prefix. The minimum F(z) of
    H(y−1/2)²+zy over 0 ≤ y ≤ 1 is attained at q(z). Evaluating the old minimum at the new
    minimizer shows

       a_t q(P_{t+1}) ≤ F(P_{t+1})−F(P_t).

   Thus ∑ a_t(q(P_{t+1})−u) ≤ H/4, since F(0)=0. For each retained t, replacing q(P_{t+1}) by
    x_t costs at most |P_{t+1}−G_t|/D by clipping. The difference sums only retained s ≤ t with
    b_s ≥ t. This includes the current label even if immediate and the decision on an earlier
    label's delivery tick. Each s is counted at most w_s times. Charge at most one per ignored
    label against the same u. Hence

       ∑ g_t(x_t−u) ≤ H/4 + ∑_{w_s≤H} w_s/D + #{s:w_s>H}
                    ≤ H/4 + (∑ √w_s)/√H ≤ (5/2) T^(2/3).        (2)

   Indeed T^(2/3) ≤ H < 2T^(2/3). No stochastic independence between dates and values, or
    knowledge of retention at issue, was used.

3. Actual code. Route to a fresh issuer on every tick, irrespective of prints, predictions,
    returns or coins. Deliver privately as required. Number only the nonempty end batches j =
    1,…,M, in order. Partition these online into consecutive frames of L batches each, allowing
    a short last frame. For frame i use an independent uniform integer K_i in {1,…,D} from its
    fixed address on the tape (log₂ D fair bits). No lookahead to M is needed. After processing
    batch j let m_j = D q(sum now returned and retained), an integer in [0,D]. The desired bit
    is z_j = 1{K_i ≤ m_j}. Start the public print count at zero. At this tick end print exactly
    if the count is below B and its parity differs from z_j. When printing, remove and disclose
    the oldest unprinted returned labeled vector, ordering by delivery then label. Otherwise
    stay silent. Always stay silent on empty ticks.

   At decision t, use only the public history through end t−1. If no nonempty batch has yet
    occurred play the half mixture. Otherwise play expert one for odd print count and expert two
    for even count. No tape access by the issuer, observed action, private relay, identity
    choice or payload decoding is necessary. Every nonempty tick supplies at least one new
    unprinted vector before the potential print; even if all previous stock was used, one toggle
    is possible. A simultaneous batch needs at most one toggle and adds every vector to stock. A
    stall neither advances the frame nor changes the score or target. This includes a completely
    silent prefix, a frame ending just before a stall and a final batch at T (its print is
    counted but cannot affect a prediction). At fill the new parity is retained forever, not
    reset. There is at most one print per tick and B in total, with no repetition.

4. Ideal replay and hard cutoff. On the same tape first analyze the rule without the cutoff.
    Induction on nonempty batches gives print parity z_j after batch j, starting from the even
    sentinel. Before the first return the action is already x_t = 1/2. Thereafter the most
    recent batch's integer m_j is D x_t until another return. For a fixed table the frame and
    m_j are deterministic, so the unconditional expert-one probability is exactly x_t, including
    during stalls. Shared thresholds create dependence across decisions, harmless for linear
    expected loss against a fixed table. In particular (2) bounds ideal expected regret. Do not
    condition this argument on having slots left.

   Let N count all ideal prints, including any at T. There are at most ⌈M/L⌉ ≤ L frame starts.
    Charge each one a print regardless of the previous bit. Let Y_i count changes between
    successive desired bits strictly within frame i, Y = ∑ Y_i. Then N ≤ L+Y. Each internal
    change has probability |m_j−m_{j−1}|/D, since both use the same threshold. Clipping and the
    triangle inequality bound the sum of the absolute integer changes by ∑|a_s| ≤ T. Thus μ = E
    Y ≤ T/D. Unlike boundary flips, the Y_i are independent for the fixed table: each uses just
    K_i. Since 0 ≤ Y_i ≤ L,

       Var Y ≤ ∑ E Y_i² ≤ Lμ ≤ T^(5/6).

   For all sufficiently large T, B−L−μ ≥ T^(3/5)/2 (already for T ≥ 2^20 by subtracting
    2+√T+T^(1/3)/2 from T^(3/5)). Chebyshev yields Pr(N>B) ≤ 4 T^(−11/30). The actual rule
    agrees whenever N ≤ B, including exact fill; otherwise its excess over ideal loss is at most
    T. Consequently for T ≥ 2^20

       E R ≤ (5/2) T^(2/3) + 4 T^(19/30).                         (3)

   Use T trivially below this threshold. Dividing (3) by T^(7/10) leaves terms of orders
    T^(−1/30) and T^(−1/15). The only randomized resource is at most L log₂ D bits; the score,
    frame index, parity, cap check and queue use ordinary integer operations. No unpriced bit
    channel is assumed.

5. What hiding still achieves. Set h = ⌊√T⌋. Return zero pairs immediately on the first T−h
    ticks. On the last h ticks repeat either (1,0) or (0,1), chosen by one fair bit, with all
    these returns at end T. The prefix chain and h singletons cost ≤ √(T−h)+h ≤ C (A:126–128;
    research/paper/colt/manuscript.md:60–62). On common tapes both tables give identical
    histories through the last prediction, even for an informed publisher spending old stock
    during the blackout. Hindsight pays zero, and the average regret is h/2, so one fixed table
    costs at least that in expectation for each policy. In contrast the separate scarce-history
    law of A:132–146 needs A:142: fixing dates and tape fixes omissions and silence. It no
    longer does. The new upper covers that law and all other admissible tables, not just these
    examples.
```

## Stress test

```text
Reorder the retained labels by (delivery,label), not issue. For label s let Z_s be the inclusive
    cumulative retained difference in this order. The post-update comparator charge ∑
    a_s(q(Z_s)−u) is ≤ H/4 by the same minimum inequality applied in this new order. All reports
    visible by issue s precede s in delivery order. The difference Z_s−G_s contains s and just
    those earlier-delivered retained labels r with b_r ≥ s. Each such r has r ≤ b_r ≤ b_s, so
    the two closed intervals intersect. Conversely each intersecting pair is counted exactly
    once, at its later member in delivery order, including tied dates. Charge the pair to the
    earlier *issue* i: the later issue lies in (i,b_i], with at most w_i−1 choices. Adding the
    diagonal costs at most ∑retained w_i. The 1/D Lipschitz constant recovers (2) even when late
    deliveries reverse issue order. This checks the clock without the issue-prefix substitution.
```

## Credit and scope

Gatmiry and Schneider 2407.00571v1 §3.2, (3), Algorithm 1 supply the allocation benchmark, not the timing protocol. Van der Hoeven et al. 2102.07521v2 pp.1–5 charge communicated bits in distributed learning, not value-dependent silence under a print cap.

Internal references and line numbers use `d4506e1eb2c033a8d94f031780773c9963351b7a`. The registration pins the primary documents. A Hermes researcher (gpt-6.3-astra) developed the argument and tested its failure modes; the AI integrator selected, edited and independently checked the derivation. Not human review, formal verification or a claim of priority.
