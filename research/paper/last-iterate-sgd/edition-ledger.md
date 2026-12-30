# Which year and which passage? · D1

Proposed citations for specialist review, 30 December 2026. The year identifies the publication. The locator identifies the text we read. Neither dates a hosted file. Preserve the [anonymous source](icml2027.tex), [numbered manuscript](manuscript.md) and both abstract versions pending review. The ICML 2027 example §2.10, p. 5 calls for surname and year; avoid repeating the name in narrative citations. File identities and reverse check: [registered trial](../../experiments/square-edition-attribution-crosswalk.md#review-last-iterate-sgd).

## 20 · a 2005 book reporting a 2004 meeting

**r20.** Okpoti, C. A., Persson, L.-E., & Wedestig, A. (2005). Scales of weight characterizations for discrete Hardy and Carleman type inequalities. In P. Drábek & J. Rákosník (Eds.), *Function spaces, differential operators and nonlinear analysis: Proceedings of the conference held in Milovy, Bohemian-Moravian Uplands, May 28–June 2, 2004*, pp. 236–258. Praha: Mathematical Institute of the Academy of Sciences of the Czech Republic. ISBN 80-85823-52-7. [Copy 20](https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf).

- Start with [LTU DiVA, swepub_mods](https://ltu.diva-portal.org/dice/oai?verb=GetRecord&identifier=oai:DiVA.org:ltu-31303&metadataPrefix=swepub_mods) and [METS](https://ltu.diva-portal.org/dice/oai?verb=GetRecord&identifier=oai:DiVA.org:ltu-31303&metadataPrefix=mets_kb). Record diva2:1004536 joins the three authors, title, host, editors, print ISBN 8085823527 and range to FULLTEXT01. Its SHA-512 matches our file. This is stronger than a title match. DiVA **does** say dateIssued 2004 and Institute of Sociology. Those fields conflict with the book records; do not cite them as the imprint or silently reinterpret dateIssued. Availability in 2016 and record edits in 2023 do not date the copy.
- For this ISBN the [Czech Academy Library, MODS 000080580](https://kramerius.lib.cas.cz/search/api/client/v7.0/items/uuid:1932f348-b44c-4342-9600-4b24b753063d/metadata/mods) and [Olomouc, 000771501](https://aleph.vkol.cz/pub/svk01/00077/15/000771501.htm) agree on the **book's** publisher and 2005 issue, with 2004 in the meeting subtitle. The [scanned contents](https://www.obalkyknih.cz/file/toc/659028/pdf), printed p. 4, identify all three authors and this title at 236, next chapter Opic at 259. The scan's PDF title matches the Academy volume UUID; the article itself runs 236–258. Prefer the identified book for the print citation. This neither explains the repository error nor rules out earlier circulation.

**Passage.** For $1<p\le q<\infty$, fixed nonnegative weights and arbitrary nonnegative input, p. 237 (1.3) maps $\ell^p(v)$ into $\ell^q(u)$ by the **inclusive** first $n$ terms. Its (1.5) tests
$$
 A_2=\sup_{N\ge1}\left(\sum_{n\ge N}u_n\right)^{1/q}
                    \left(\sum_{k\le N}v_k^{1-p'}\right)^{1/p'}.
$$
Use positive input weights here. From (2.1) p. 239 and Theorem 1(i) p. 240, the condition is finiteness of $A_3(s)$ for some $1<s\le p$. Remark 1(i)* p. 241 says $A_3(p)=A_2$ and **replaces** the interior estimate by (1.9) p. 238. Page 237 credits Bennett; p. 245, proof I, leaves only $s<p$ to prove because of Bennett (their references 1–2, p. 257). This is credit **as given there**, not a fresh priority audit of Bennett. Take $s=p=q=2$, $u_n=n^{-3/2}/\sqrt{L_n}$ and $v_n=B_n^{-2}$. The manuscript supplies the bounded test product and passes to the smaller strict prefix by positivity. No unequal-atom claim and no stochastic theorem from this source.

## 91 and 94 · one 2020 article, two displays

**r91.** Zhou, Z., Mertikopoulos, P., Bambos, N., Boyd, S. P., & Glynn, P. W. (2020). On the convergence of mirror descent beyond stochastic convex programming. *SIAM Journal on Optimization* 30(1), 687–716. [DOI 10.1137/17M1134925](https://doi.org/10.1137/17M1134925). Retain **both** linked copies with the labels below.

[SIAM's Crossref deposit](https://api.crossref.org/works/10.1137/17m1134925) gives the five authors, journal, volume, issue and pages, print field January 2020 and online 27 February 2020. The J31 list says March 2020; use the common year, not a month. [10.1137/17m1151031](https://api.crossref.org/works/10.1137/17m1151031) is Davis and Grimmer on proximally guided stochastic subgradients, 29(3), 1908–1930 (2019); its primary and PDF links are for that work. Discard this lead. Neither registry record authenticates a display.

1. [Mertikopoulos J31](https://polaris.imag.fr/panayotis.mertikopoulos/publications/j31-nonconvexmd/) links [91](https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf). PDF p. 9 Lemma 3.2 (3.2a,b) gives pointwise control for a strongly convex regularizer; Definition 3.3(2) takes the infimum of the coupling over a set. Theorem 5.2 proof pp. 13–15 uses a local minimizer $x^*$, the signed partial sum $S_j$ and accumulated quadratic term $R_j$. Equations (5.5),(5.8) take separate suprema over $0\le k\le n$; (5.11) takes $\sup_n\max\{S_n,R_n\}$. Under the small total step-square condition and initial zone, p. 15 (5.15) prints, with probability at least $1-\delta$,
   $$F(x^*,Y_n)\le3\bar\varepsilon+\sum_{k=1}^n\gamma_k\langle v(X_k),X_k-x^*\rangle.$$
   Start **one**. The later discussion of a large start on p. 16 is not a printed simultaneous inequality for every start.
2. [Boyd's publication page](https://web.stanford.edu/~boyd/papers/mirror_descent_stoch.html) links the [manuscript, 94](https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf). Page 1 gives the DOI but placeholder volume, pagination and electronic date; 2019 acceptance is not publication. Both author links yielded the pinned bytes. Here the start-one analogue is (5.14). In the proof of Theorem 5.3, pp. 15–16, choose $n_0(\delta,\varepsilon)$ by a square-step tail. The text just above (5.15) uses separate $\sup_{n\ge n_0}S_n$ and $\sup_{n\ge n_0}R_n$. With $F_j=F(x^*,Y_j)$, p. 16 prints, with probability at least $1-\delta$,
   $$F_n\le F_{n_1}+\sum_{k=n_1}^n\gamma_k\langle v(X_k),X_k-x^*\rangle+2\varepsilon\qquad\text{for all }n\ge n_1\ge n_0.$$
   This compares to a minimizer, not simultaneously to all reference points. Equation (6.13) p. 21 is the **eager** projection contrast after Theorem 6.7.

These are display descriptions, not an invocation of either stochastic theorem or a claim that the version of record has identical numbering. One-sided bounds on prefix sums alone need not bound every late increment. The square proof tests the old projection onto a fixed block sublevel at each update and stops its own errors after entrance. Neither a moving comparator nor that argument is being attributed to Zhou.

## Pointer check in both directions

|TeX line → numbered text|Proposed citation and reverse destination|
|---|---|
|12 → 7, working abstract and six-sentence candidate|Okpoti et al. (2005), 20 for the Hardy input alone; keep Ou et al. separately.|
|22 → 17, I4|Zhou et al. (2020, copies 91 and 94) for path precedent; Okpoti et al. (2005) for the test, not the slow-prefix selection or witnesses.|
|49 → 60, U3|Zhou et al. (2020, 91 p. 9 and pp. 13–14) for coupling and maxima; 94 p. 16 **only** for late starts, 94 p. 21 for eager contrast. Substituting 91 at (5.15) loses the quantifier.|
|88 → 120, L6|Okpoti et al. (2005, 20 pp. 237–241, 245), retain all four locators and Bennett. The subsequent uses of (7) are internal.|
|112, 114 → 152, 156|r20 and r91 above, including both author-year labels and both entry dates. No r94 or second publication.|

The separate I4 Hardy pointer matters: counting only its Zhou parenthesis misses one of seven undated body occurrences. See also [concordance](concordance.md) items 9, 15, 20–21, 26–31 and [credit matrix](attribution.md). This ledger changes no hypothesis, rate, witness, OPW credit or I5. It is not a layout result or human sign-off.
