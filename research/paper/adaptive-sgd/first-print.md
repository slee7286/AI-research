# First anonymous endpoint print: reject this pair

31 December 2026 · [Decision, handoff and primary comparisons](../../experiments/paid-endpoint-first-print-audit.md#review-adaptive-sgd) · Base 752bbcffe1036037a50d4704adbd80b0e0f8e49b. The mathematical control is [the source pair](anonymous.md) and [A–B](supplement.md), checked against [U and L](../../proofs/paid-standalone.md). This is not a second proof review. No printed version approved.

## Authority before conversion

Official ICML 2027 sources retrieved on that date. Line numbers refer to the saved HTML or kit, not the rendered site. SHA-256:

- call.html: https://icml.cc/Conferences/2027/CallForPapers · d2f48670bc4d04339ce1131a33d18e2a526446399e1f243a945ff7ec7f137987
- instructions.html: https://icml.cc/Conferences/2027/AuthorInstructions · df900ee87c8b9065fa3ab7b6c3aeaef9ddbc53ec87afd7368bd5aca8ef815f53
- policy.html: https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors · d17675dbce5aecb0550d9de5557e8db44c63f82ca6e3717c872d1ec2406697f4
- style.zip: https://icml.cc/media/icml-2027/styles/icml2027.zip · c0e73471172b87e63511fb402efa7aa705fe485942c206648d670304a63d8f31

Call 1632,1653,1657,1739–47,1770; Author Instructions 1645–47,1659–65,1671–73; AI policy 1631–43,1669–71,1690–94. Both linked media files identical to kit. Example 141–167,172–187,253–303,334–395,486–562,594–627,640–653 incorporated. No camera-ready rules. Single anonymous submission PDF <=50MB containing all text appendices after references, <=8 main pages, optional anonymous supplementary manuscript at same deadline. Never rely on separately uploaded proof. Retain critical derivations in main, include complete A–B in that file; the second PDF is the same supplement pages as a reading copy, not a second conversion or required separate upload. Both anonymous, descriptive neutral filenames and no identifying links, accounts, acknowledgements, grants or private metadata. Review full main in page order, then appendix, then copy; first decisive defect stops. Inspect stock title, rules, notice, headings with content capitals, abstract, margins, equations, proof locators, Times body nominal 10/11, embedded Type 1 all styles, no squeezing or clipping, columns (6.75in, gutter .25, one-column appendix permitted), furniture and page boundary. Use unchanged style as in example. Author-year citations once, punctuation, order, hanging complete references with pages where available. No floats planned. Unnumbered Impact and AI Disclosure Statement before References outside count; methodology in counted body; describe material uses and checks without inventing author verification. Later human accountability, overlap and private author/profile checks separate. No submission. If no decisive defect, reconstruct only from print, seal, then reconcile. No editing after freeze.

## Frozen production and decisive evidence

The individual linked style and example matched the kit. A single faithful conversion included the statement, public-law and payment model, main proof road map and critical derivations, proof crosswalk, methodology, unnumbered end matter, bibliography and full one-column A–B. Local isolated stock review build: pdfLaTeX, BibTeX and two resolution passes on unchanged inputs, all returned success. The companion is the appendix page range from that very file via pdfseparate and pdfunite, not an independent typesetting. PDF utility recursion warnings remain unevaluated. Initial pagination inventory: 11 pages, main through 4, references 4–5, A–B 6–11. These counts and process exits are not format approval.

Local fingerprints (SHA-256; private working files and rejected PDFs are not distributed):

- main.tex 8d905f996cb5cfa15ea375d10c177c9a369cea0889cd640a36e3def3e5cde1e1
- credit.bib c7abec8d64a79c653b0e10c4466b02528df153872d17f3d16e0af9b88253f57c
- rules.txt 8acdd786910c116b6cae5a2ceb0691f3df9cbda665ac430a365d1418d3a45e15
- render.py 307cd2b83065f55384a7f61726f1faf8cf996285b96226354425aba7d8d15e02
- credits.md 4c79b5aa1e120a536f38cbcaf5c9081171f67e943202115d9af4f6e9a80d48ca
- ledger.md aab7ec75b20817d89e3bac9780939d1f7ba822d81e3974e37e006d05713e53d8
- anonymous.md 4559249489c40da7ebe372cd99e501b2b61568e200b316c2c9a132b135f2f400
- supplement.md 31b33018110b5e0d14c19367ebe9363feeff0872aefd9547cd1986284b64452c
- paid-standalone.md 8c237e6e5fd6ed2b30293a31d6f63923ceba4b5b1b9cca9f628f7f76a63294e9
- pdftex.map 82230d6cf85b339ff5edcf6be964706dbcb16826f53c25ace1f6f41ec060b077
- pdflatex.fmt 0795d7eebcb2d7187db1a7270c9f4c5a9c314b802bd0ad9ddc569eb0ee5f1ca3
- Freeze manifest 9bc1615091ea3782fc108531dea361db17bc93adf948cce74c2da61dfb252da9
- Paper (383114 bytes) 7c65122d06277acdf8b0b8a124caec3b4bcde89e29295c5b43e39b4ea28ba1d8
- Reading copy (1294590 bytes) 332cca7e8a07841c72c5a295e834f1c4347c9013ceedb90562f5137eeb2552dd

Page 1, lower left, lines 050–051 actually displays **AUTHORERR: Missing \icmlcorrespondingauthor.** This is a typeset error, not just a compiler message. Independently visible on the raster and in the layout extraction; log line 435 agrees. In the frozen TeX, lines 10–17 reach the notice without the corresponding-author command. Compare the example lines 100–101 and icml2027.sty:492–502,521–535. Review mode suppresses the real value but still needs the anonymous marker; the missing-marker branch prints the diagnostic. Thus even if it disclosed no person and took no ninth page, the pair failed the official front matter. It affects the submission containing both clauses, not either mathematical implication.

The first-defect rule ended the audit there. No repair, second score, later-page clearance, independent print reconstruction, comparison with the sealed ledger or inference that all other checks would pass. Keep the rejected pair as the negative control. AI produced the conversion and inspection record; human verification of science, attribution, disclosure and submission remains necessary.
