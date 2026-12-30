# A square proof without smoothing or enlargement

## Backward ledger · 30 December 2026

At [the pinned revision](https://github.com/slee7286/AI-research/tree/a4e9d481e563ff74a88d39782f87b11faa7e48c9/research/paper/last-iterate-sgd), fix the working abstract and the complete [control](../paper/last-iterate-sgd/main-proof.md), including the corollary. [Hashes and primary readings](../experiments/square-proof-dependency-cut-sources.json). The two promises are about the actual gap at $x_n$, starting at 1. Quantify over deterministic infinite nonnegative finite steps. On the upper side choose them after the profile, before the instance. On the lower side choose the instance after the steps and profile but before the draws; only for the corollary can the profile itself depend on the steps. Never intersect across instances.

| Required conclusion | Previous chain, read backwards | What the cut must supply |
|---|---|---|
| Little-o (hence big-O) for each instance at finite mass | Crossings ← moving envelope ← minimizer square | All late indices from countably many tolerances; block exit including overshoot after entry; pathwise entry from the weighted gap. No bounded-sample assumption. |
| Infinite limsup for each schedule at divergent mass | Conclusion ← shocks or staircase at an enlarged target ← Dini comparison | Infinitely many multipliers in one oracle law at the original scale, or one objective with infinitely many large terminal values. Need bounded steps and arbitrarily small normalized strict prefixes in the latter case. |
| No common schedule even for finite mass | Diagonal ← prefix convolution or pilot shocks | Prove those same witness hypotheses anew, allowing sparse steps. A lower bound for one pilot only in its infinite-energy case cannot close the other case. |

**What the sources supply.** The lead is Ou, Paudice and Wang v1, not the paper with the restart display. Use (2.1) and Assumption 6 with moment bound two; retain (4.1)–(4.3) for a minimizer. Theorem 4.2 gives a logarithmic family, not this characterization; Appendix E supplies shock and projection ideas.[1]

Zhou et al. give a pointwise coupling inequality and separate maxima (Lemma 3.2, (5.5), (5.8)).[91] Their other copy's (5.15) allows all sufficiently late restarts but still controls a minimizer; eager (6.13) is a contrast, not their lazy iteration.[94] Changing to the measurable nearest sublevel point needs a proof. Do not transfer their convergence assumptions.

The discrete Hardy criterion, Theorem 1(i) at $p=q=s=2$, uses inclusive prefixes.[20] Prove the needed strict version directly. The Huber coordinate after (45), with (34), fixes a threshold for one list.[44] Neither keeping one threshold nor changing the problem at each selected horizon proves recurrence. All nonstandard inferences must be in the candidate; the longer notes are checks, not premises.

## Decision · adopt for the square

The [two complete texts at freeze](https://github.com/slee7286/AI-research/tree/798c378513a031d067457d9c15187f46346ded97/research/paper/last-iterate-sgd) passed the format check. Heights in CSS pixels, smaller is better:

| Width | Control | Candidate | Saved | Before Sources, control → candidate |
|---|---:|---:|---:|---:|
| 450pt | 2263.59375 | 2154.6875 | 108.90625 (4.81%) | 2195.625 → 2034.734375 |
| 490pt | 2155.53125 | 2036.59375 | 118.9375 (5.52%) | 2087.5625 → 1916.640625 |

In the same offline render at each width the control has 158 math spans (10 displays), the challenger 127 (7 displays). Counts match the source delimiters. No overflow, font failure or invalid equation. The extra sources reduce but do not erase the savings. These are paired deterministic measurements, not sampling estimates. Margins could change in a different layout; no inference about fitting eight ICML pages.

Use the new proof for the two deterministic square statements (written level 2). Keep the earlier proof as a control and the longer manuscript for the wider upper class and the private-law argument. The comparison changes neither credit nor the theorem. Reopen on a missing inference, a legal counterexample, omitted material or a failed reproduction. Source links are credit, not substitutes for proofs.

## Reverse check of the frozen challenger

Read from the demanded failure, not from the control. Fix an arbitrary schedule. After the profile and instance are fixed, ask for a ratio above any $c>0$ after any index $K$.

1. **Shock output.** Pick an integer $m>c$ on the intersection of the countably many recurrence events. The minus outcome with this mark hits after $K$ with $B_k<1/m$ and $B_{k+1}\le B_k$, so even saturation at one suffices at **the next iterate**. For $u=a_k/B_k>0$ the exact event probability is $2^{-m-1}u^2/(u+m)^2$. Split at $u=1$ for the displayed lower bound. Infinitely many large terms suffice; otherwise truncation changes a finite prefix. Zeros have probability zero and require no division. Even extremely sparse active times work because the independent events are about the draws, not the iterates. The two rare outputs have opposite centered values and total probability $1/d^2$; the other output is the gradient. This gives the global support and raw budget even after mixing. No almost-sure bound on a single response is used.
2. **Deterministic output.** At finite total movement the final coordinate is at least $1-S/(2+2S)>1/2$, even for the empty active list. Otherwise take $j>c$ with $n_j>K$. These are indices of ramps already in the same continuous derivative, not new losses. Check without following the comparison path: for $b=2r_j$ and $0\le z\le1$, a coarser ramp is at most $(z-b)_+/H$; the others are at most $\lambda_j$. Hence $\min(b,z-a h(z))\ge\min(b,z)-a\lambda_j$ for $0\le a\le H$, even crossing $b$. Clip to the box and sum only through $n_j-1$. At the resulting height at least $b-s_j\lambda_j$, the width where the derivative exceeds $q$ is at least $r_j-s_j\lambda_j-Hq$ for $0<q<\lambda_j$. Integrating in $q$ yields $r_j^2/(4s_j+2H)$, including any large finite prefix in $H$ and $s_j$. Thus only bounded steps and arbitrarily late small $B_n A_n$ are required.
3. **One finite-mass profile.** The infinite pilot energy branch already satisfies item 1. For finite pilot energy, use the reciprocal constructed in the corollary. Each term is nonincreasing, and nondecreasing after multiplication by $n$. The latter supremum tends to infinity since at $n=N_j$ the supremum is at least $N_j/(j^2\log N_j)\ge j^4$. Charge through $N_j$ by $1+\log N_j$ and beyond it by $N_j\int_{N_j}^\infty x^{-2}\,dx=1$, both divided by $j^2\log N_j$. The upper bound on $B_{N_j} A_{N_j}$ only improves when other terms overlap. First freeze this profile using the pilot prefixes; then, if necessary, select the ramp indices on its tail. They need not be consecutive or equal to the profile indices. No appeal to divergent mass for either target.
4. **Check the source of sparsity separately.** Put $u_n=n^{-3/2}/\sqrt{L_n}$ and $Q_M=\sum_{n\le M}u_n A_n^2$. Instead of the forward weighted inequality expand the increments of $A^2$. Since $\sum_{n=k+1}^M u_n\le2/\sqrt{k L_k}$ for each $k$,

$$
 Q_M\le 2\sum_{k<M}\frac{2A_k a_k+a_k^2}{\sqrt{kL_k}}
 \le 4\sqrt{Q_M E}+2E.
$$

Here $\sqrt{u_k}/B_k=1/\sqrt{kL_k}$ and $1/\sqrt{kL_k}\le B_k^{-2}$. Thus finite energy bounds $Q_M$ uniformly (also when zero). This checks finiteness independently; the candidate's constant 16 comes from the two integral bounds there. For the divergent profile $Q_M$ weights $(B_n A_n)^2$ by the divergent mass. For the pilot the **same summands** instead weight $[(\log n/n)^{1/4}A_n]^2$ by $1/(n\log n\log\log n)$ on the tail. Integration with variable $\log\log n$ distinguishes this harmonic weight from the pilot's integrable inverse square. No density condition on the small prefixes was inserted.

**Upper claim in reverse.** A violation at arbitrarily late indices for one positive tolerance would occur in infinitely many intervals $[2N,4N)$, with $N$ dyadic. Choose $1/j$ smaller than that tolerance divided by $2\sqrt2$. Absent misses, every such violation forces distance at least $b$ by Lipschitzness. Check the stopped estimate by making a process zero until entry, equal to $V$ until exit and frozen at the full exit value thereafter. At activation the value is zero; while active its conditional increment is at most $2a_k^2$ by comparing to the old projection, elsewhere zero. Its nonnegative terminal value dominates $b^2$ on exit, including an exit at $4N$. Each update is charged by at most two windows, at cost at most $2j^2 a_k^2/B_k^2$ each. No conditioning on a future hit and no clipping an overshoot to argue about its expectation. The minimizer estimate rules out arbitrarily late misses on this same instance. This closes both implications and matches the two abstract statements; these checks are by the same integrator, not specialist or Lean verification.

## Frozen comparison method

[Challenger](../paper/last-iterate-sgd/square-proof.md) SHA-256 `d8204f8fbc08744eea07b5253b3ac9c3abbd2bb7cff4e275ea1529e1dfeeff4f`; [control](../paper/last-iterate-sgd/main-proof.md) `abe018495fb22cf0556a2b2205dc359b503693ac07d81e37f3ad249d37403986`. Same title, model, theorem and corollary statement. The control keeps all its original credit and URLs; the challenger also pays for the Huber and two restart-paper links. Neither uses the attribution matrix or external notes to fill in an implication. Use ordinary projection nonexpansiveness, Tonelli/monotone convergence, integral comparison, Cauchy–Schwarz, elementary calculus and the two Borel–Cantelli lemmas as standard facts. No imported rate theorem.

Run the following as `galley.cjs` (UTF-8, final LF, `b276b8979925513c4079af7ae47f10ab92f4e77e18b26607ea03d9d975b674cf`), with the exact two files and local node_modules in the working directory. Node 24.19.0, KaTeX 0.19.1, playwright-core 1.64.1, Chromium headless shell 159.0.8154.6 at `/browser/chrome-headless-shell`, Liberation Serif regular and bold. Use `node galley.cjs main-proof.md square-proof.md` in a disposable offline namespace with read-only inputs, temporary home and no credentials. Parse only these two texts' subset: headings, bold, paragraphs, inline and display math, one line per source. Display groups may wrap between KaTeX bases. Measure both whole articles in CSS pixels, also from the top to the Sources heading. This includes title, section spacing and derivations, not the audit itself. Require valid math and no overflow at either measure.

```js
const fs = require('node:fs'), katex = require('katex');
const {chromium} = require('playwright-core');
const root = require('node:url').pathToFileURL(process.cwd()+'/').href;
function text(s) {
  return s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
          .replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
}
function typeset(file) {
  let count=0, displays=0;
  const doc=fs.readFileSync(file,'utf8').trim();
  const body=doc.split(/\n\n+/).map(block=>{
    let tag=block.startsWith('## ')?'h2':block.startsWith('# ')?'h1':'p';
    let content=block.replace(/^##? /,'').split(/(\$\$[\s\S]+?\$\$|\$[^$]+?\$)/g)
      .map((s,i)=>{
        if(i%2===0) {
          if(s.includes('$')) throw Error(s);
          return text(s).replace(/\n(?=\[\d+\] https:)/g,'<br>');
        }
        let displayMode=s.startsWith('$$'), k=displayMode?2:1;
        count++; if(displayMode) displays++;
        return katex.renderToString(s.slice(k,-k),{displayMode,output:'html',trust:false,throwOnError:true});
      }).join('');
    return `<${tag}>${content}</${tag}>`;
  }).join('');
  return {file,body,count,displays};
}
(async()=>{
  const docs=process.argv.slice(2).map(typeset);
  const browser=await chromium.launch({executablePath:'/browser/chrome-headless-shell',args:['--disable-gpu']});
  try {
    const page=await browser.newPage({offline:true});
    await page.goto(root+'node_modules/katex/package.json');
    await page.setContent(`<meta charset=utf-8><link rel=stylesheet href="${root}node_modules/katex/dist/katex.min.css">
      <style>article{display:flow-root;font:10pt/13pt 'Liberation Serif';overflow-wrap:anywhere}
      h1{font:bold 14pt/17pt 'Liberation Serif'} h2{font:bold 12pt/15pt 'Liberation Serif'}
      p,h1,h2,.katex-display{margin:0 0 5pt} .katex-display{margin-top:5pt}
      .katex-display>.katex,.katex-display>.katex>.katex-html{white-space:normal}
      .katex .base{white-space:nowrap;overflow-wrap:normal}</style>`+
      [450,490].flatMap(w=>docs.map(d=>`<article style="width:${w}pt">${d.body}</article>`)).join(''));
    const result=await page.evaluate(async()=>{
      await document.fonts.ready;
      const fonts=[...document.fonts];
      if(!fonts.some(f=>f.status==='loaded' && f.family.startsWith('KaTeX')) ||
          fonts.some(f=>f.status==='error') || !document.fonts.check('10pt "Liberation Serif"')) throw Error('fonts');
      return [...document.querySelectorAll('article')].map(a=>{
        const r=a.getBoundingClientRect(), src=[...a.querySelectorAll('h2')].find(h=>h.textContent==='Sources');
        return {width:a.style.width,px:r.height,body:src.getBoundingClientRect().top-r.top,
          count:a.querySelectorAll('.katex').length,displays:a.querySelectorAll('.katex-display').length,
          overflow:a.scrollWidth>a.clientWidth+1 || [...a.querySelectorAll('.base')].some(b=>{
            const box=b.getBoundingClientRect(); return box.left<r.left-1 || box.right>r.right+1;
          })};
      });
    });
    for(const [i,r] of result.entries()) {
      const d=docs[i%docs.length];r.file=d.file;
      if(r.count!==d.count || r.displays!==d.displays || r.overflow) throw Error(JSON.stringify(r));
    }
    console.log(JSON.stringify(result));
  } finally { await browser.close(); }
})();
```

## Sources

[1] https://arxiv.org/pdf/2611.24151v1
[20] https://www.diva-portal.org/smash/get/diva2:1004536/FULLTEXT01.pdf
[44] https://arxiv.org/pdf/2611.32428v1
[91] https://polaris.imag.fr/panayotis.mertikopoulos/files/NonConvexMD.pdf
[94] https://stanford.edu/~boyd/papers/pdf/mirror_descent_stoch.pdf
