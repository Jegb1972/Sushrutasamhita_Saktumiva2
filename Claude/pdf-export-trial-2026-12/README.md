# PDF export trial, December 2026

A trial of typesetting SS.3.5 (Śārīrasthāna 5) as a printed critical edition with reledmac
and XeLaTeX, in Devanagari. Nothing here is wired into saktumiva-editor yet.

## Folders

- `first-trial-charles-xsl/` – output of Charles Li's own exporter (`lib/export.mjs` +
  `lib/latex.xsl`), unchanged except for one added line defining `\siglum`.
- `book-style/` – second trial, in the style of the *Surgery of the Ears and Nose* book.
  `SS.3.5-book.pdf` is the result. `ss-trial.sty` is a patched copy of that book's
  `edition/SS-critical-edition.sty`.
- `prepared/` – `SS.3.5.xml` (chapter 5 cut out of `03-su.sa/provisional-edition_sarirasthana.xml`)
  and `prepped-*.xml` (the same with the apparatus placed inline by Charles's `export.mjs`).

## How it was made

1. `extract.py <published.xml> 5 SS.3.5.xml` cuts out one adhyāya with its standOff blocks.
2. `harness.html`, served by `latextest-server.py` next to a copy of the `saktumiva` app folder,
   runs Charles's `exportLaTeX` in a browser. The browser used had no `XSLTProcessor` (Chrome is
   removing XSLT), so the harness stubs it and uploads the prepared TEI instead.
3. `mksty.py <SS-critical-edition.sty> ss-trial.sty 90` makes the patched style file.
   The number is reledmac's `\footfudgefiddle`; 90 stopped the pages overflowing.
4. `tei2book.py prepared/prepped-iast.xml SS.3.5-book.tex 'Critical edition of\\ Śārīrasthāna 5'`
   writes the LaTeX (add `nojoin` as a last argument to keep words apart).
5. `xelatex SS.3.5-book.tex`, three times.

Needs TeX Live with reledmac and polyglossia, the Sanskrit 2003 and TeX Gyre Pagella fonts, and
`RomDev.tec` and `sanskrit-hyphenations.tex` from the local texmf tree.

## Decisions so far

- The model is the Ears and Nose book.
- `<trailer>` (vulgate reference) becomes a footnote-size note in the right margin.
- Words are joined in Devanagari (ity ucyate → इत्युच्यते).
- Layers: MS variants (A), Variants from Su 1938 (D), Notes (familiar D). No Witnesses layer yet.
- Passage numbers are added from the xml:id (॥ ३ ॥).
