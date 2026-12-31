# How far can adaptive binary audits beat precommitment?

31 December 2026 · [Decision, checks and sources](../experiments/square-oracle-multiplier-audit.md#review-uai) · Written level 2 for the scoped result only. Based on the uai researcher's derivation at [registration](https://github.com/slee7286/AI-research/blob/994e5daba79a94c6ecb91d6763917f24b8f3b5fc/research/experiments/square-oracle-multiplier-audit.md). Hermes gpt-6.3-astra combined exact audit simulation with the uniform core design and derived the price bound. The AI integrator independently reconstructed the argument, checked the primary comparisons and edited the text. Human verification pending. No priority claim.

The advantage is sublogarithmic. For every integer r ≥ 1 let n = 2^r−1, d = r², P = 2^(r+d−1) and L = 2048(r+6). For every allowed incidence I, write k = B_N(1; I) and b = B_A(0.99; I) in block units. Then

    1 ≤ k ≤ min{2P, L, 2^b−1},     b ≥ 1,
    max_I B_N(1; I)/B_A(0.99; I) ≤ L/log₂(1+L) = O(log n / log log n) = o(log n).

This proves the registered uniform negative alternative, not a matching rate. The obstruction is that an audit with boundedly many binary purchases can be reproduced exactly at bounded precommitted cost, while even a large adaptive budget competes with one shared core sample.

Scope: n disjoint P-person private blocks and a disjoint 2P-person core, one distinct public P-subset of that core per block. All binary labels missing, scores zero. The rule is chosen before an arbitrary completion y independent of its randomness. Each group target in block units is p_i+c_i, the positive fractions of its private block and core half added together. With zero scores and the label-minus-score convention divide both endpoints by two to return to group means (reflect the interval if reporting the opposite sign). For every y require simultaneous coverage ≥ 0.9 by nonempty intervals. R_C(t) is the infimum over such rules in class C at hard cap t of sup_y E_y W, W the maximum length, including failures. B_C(T) is the least cap with R_C(t) ≤ T. N chooses any joint subset law in advance; A can use bought labels. Both may use identities, answers and private randomness to report. No assumption of an optimizer or of independent selections.

1. Prices are finite by census of M = (n+2)P people. With no purchases use the same tape on the all-zero and all-one completions. Both coverage events hold together with probability at least 0.8, forcing W ≥ 2 there, hence risk ≥ 1.6. This proves both positivity statements even for infimal risk.

2. Uniform core control. Specialize research/proofs/clustered-audits.md:21–29 and polynomial-audits.md:19–25 to n rows, with the following sample count. Preselect L independent uniform indices in the core with replacement. Buy the distinct union (≤ min{2P,L}), keep multiplicities, and buy no private labels. For half H_i average X_i(U) = 2 y(U) 1{U ∈ H_i} and clip the result to [0,1], obtaining ĉ_i. The expectation before clipping is c_i because the core has size 2P. For fixed y the trials are independent functions of independent indices, even though realized duplicates use the same bit. No independence across rows is needed.

   A centered X_i has log moment generating function with value and slope zero at zero and second derivative at most 1: the tilted variance is at most the mean squared distance of X_i from 1 under that tilt. Thus the log mgf is ≤ λ²/2. Applying the exponential bound at ±u to the sum and using clipping, at u = 1/32 the joint error probability is at most

       2n exp(−L u²/2) = 2n exp(−r−6) ≤ 1/32

   by n < 2^r and e > 2. With one independent coin of probability 15/16 use [ĉ_i−u, ĉ_i+1+u] intersected with [0,2] for every row; otherwise use [0,0] everywhere. These are nonempty. The long branch covers jointly on accuracy since p_i ∈ [0,1]. Coverage is at least 465/512 > 0.9. On every outcome, W ≤ (17/16) times the long-branch indicator, including estimation errors. Hence E_y W ≤ 255/256 < 1. This is an N control, not uniform sampling of all missing people. It proves k ≤ min{2P,L} but by itself gives only a logarithmic ratio bound.

3. Exact precommitment. Fix any A rule at hard cap t and expose its entire random tape, including report randomness, before any purchases. This is a coupling for the design, not a disclosure to nature. Conditional on the tape, keep a cache of known answers and branch only on the first request for a new identity. Every repeat, decision to stop, next identity and report is determined by the tape and the history of these fresh bits. Consider only paths consistent with some completion. Each new bit has at most two children. At depth j < t there are at most 2^j request nodes; a path that stops early contributes none below its leaf. The set D of identities on all request nodes therefore has size at most min{M, 2^t−1}. Shared identities on different branches cost only once.

   Equivalently D is the union of the purchases the fixed-tape rule would make over all hypothetical completions of this finite cohort. This defines a measurable set from public inputs and the tape alone, with no access to the actual y; it also avoids needing behavior on impossible histories. A common tape can be drawn up front even for coins used only conditionally. If outputs are defined only almost surely per completion, the finite union of exceptional null sets is null; use a no-purchase full-hull fallback there.

   N buys D in one batch and runs the original rule internally with the same tape, feeding it only the answers it requests. By induction the next request and its reply agree with the actual A run on y until the same stop and the identical interval vector. Thus for every fixed y both joint coverage and the entire distribution of W agree, including all tails on failures. There is no averaging of the cost over tapes, no restriction to product designs and no branch selection based on unpurchased data. Taking infima gives

       R_N(min{M,2^t−1}) ≤ R_A(t).

   In particular at t=b this is ≤ 0.99 < 1, proving k ≤ 2^b−1. No optimal adaptive reporter needs to exist. The binary tree observation is already present for a leaf lower bound in polynomial-audits.md:29; here we buy all internal-node identities. The special two-round simulation in one-view-audits.md:115–122 need not describe the optimal rule.

4. Uniform comparison. From step 3, b ≥ log₂(1+k). By concavity and log₂(1+0)=0, log₂(1+k) ≥ (k/L) log₂(1+L) for 0 < k ≤ L. Therefore k/b ≤ L/log₂(1+L) pointwise, before maximizing. Since r = log₂(n+1), the displayed little-o follows. This argument does not assume that the two prices at different widths are ordered by class inclusion.

5. What fails in the contrary route. A bounded adaptive cap cannot coexist with growing k: randomization may move the tree to different people on every tape, but the precommitted subset can move with that very tape. Bounding the union over all tapes instead would give no useful cost. Conversely, expanding just one realized path would illegally use the labels. The previous unbounded example (research/proofs/triple-allocation.md:7–13,66–86; research/experiments/paid-destination-tail-transfer.md:209–223) has k > g/64 and b = O(log g) at r = 2g³+log₂ g. It does not furnish the requested logarithmic-in-n ratio. The earlier common-slice negative (research/experiments/burst-suffix-prediction-separation.md:213–225) does not extend its marker decoder to arbitrary halves; no such extension is needed here.

## Independent check and scope

I padded each stopped binary history with dummy symbols to depth b. There is at most one next fresh request per live prefix; caching makes repeats free. The union over prefixes is legal, unlike the realized path; the output law agrees even on failure. Infima therefore transfer without compactness. Independently the core statistic lies in zero to two and has the right untrimmed mean. Its two-sided tail summed over rows is at most one thirty-second. The shared long-branch coin gives coverage at least 465/512 and expected maximum width at most 255/256 without multiplying independent row coverages. Opposite completions force risk at least 1.6 at zero purchases.

No matching extremal construction or general upper for arbitrary group structures, observations with real responses or expected rather than hard purchase caps.

## Attribution and controls

Kunsch and Wnuk 2408.01098v1 Theorem 4.1 compares expected errors with real linear information. Maiti et al. PMLR 336 Theorems 7–8 use noisy Gaussian measurements for one best arm. The binary tree and core sampling ideas are standard or internal; the consequence is an extremal ceiling for this price ratio.

[Kunsch–Wnuk v1](https://arxiv.org/pdf/2408.01098v1), pp.1–2,16–18,21: adaptive linear measurements on norm balls, expected sup error at fixed cost. [Maiti, Xu and Jamieson, COLT 2026](https://proceedings.mlr.press/v336/maiti26a.html), pp.2,10–11,57–58, Apps I–J: select a light block in expected allocation then compare Gaussian observations. Neither the binary replay bound nor those lower arguments transfer directly between the models.
