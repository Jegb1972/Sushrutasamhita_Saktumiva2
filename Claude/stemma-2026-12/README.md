# Stemmata of the Nepalese Suśrutasaṃhitā: method and results (December 2026)

Every provisional-edition file (`*_new.xml` and the published file) has a `<stemma format="nexml">` in
`<xenoData>` directly after `</fileDesc>`. The editor's **Stemma** button lists its trees:

1. **Stemma codicum (hypothesis)**: α, β, ν, no branch lengths (`stemma-codicum.png`).
2. **Distance trees**, one or two per file, rooted at K where K is present (`stemmata.png`,
   `stemmata-ci-ut.png`, `stemmata-su-ut58.png`). Tick "Root as in the file" to see K at the top.

## 1. What comes from the data, and what does not

* **From the data:** K, N and H form one group against A, and the strong sub-groupings inside that
  group (e.g. K with H in Sūtrasthāna 1–31). Also where the extra witnesses fall (L and Candraṭa with A).
* **From Dominik's premises, not from the data:** the archetype α at the root; A descending through
  a lost, heavily edited medieval version β; the Nepalese branch ν standing nearer to α; A not
  descending from K; and rooting the distance trees at K.
* Distances cannot tell an older reading from a newer one. Without these premises the honest result
  would be unrooted trees (or networks). Giving direction from the data alone would need the variants
  judged one by one for error and priority (*Leitfehler*), which has not been done. The counts below
  include every difference, significant and trivial alike.

## 2. Method

SplitsTree was **not** run. The same steps were computed with the scripts in `scripts/`; the SplitsTree6
equivalents are given so that the results can be checked there with the `.nex` files in this folder.

| step | what was done | SplitsTree6 equivalent |
|---|---|---|
| Characters | All alignment files of the section, through the editor's own `nexus.mjs` (*File → NEXUS for SplitsTree*): normalized readings (the `lemma` produced by the collation filters in `editor.config.json`); one character per word group; gaps **not** significant; corrected witnesses **ante correctionem**; lost text (‡) = missing | Open the `.nex` file |
| Characters used | Per tree, only characters where **every** witness of that tree is present (not `?`); gaps then left out pairwise | Exclude characters with missing data; by default SplitsTree keeps them, so its distances will differ slightly |
| Distance | Uncorrected p-distance: differing / compared characters | Distances → **Uncorrected P** (ignore gaps) |
| Tree | Neighbour joining | Trees → **Neighbor Joining** |
| Support | Bootstrap, 1,000 replicates, seed 1 | Bootstrap, 1,000 replicates |
| Root | At K where present; otherwise midpoint (Nidāna and Sūtra 32–46: A, N, H), or between A, L and N, H (Śārīra) | Reroot on K / midpoint / outgroup |
| Stemma codicum | Written by hand from the distance trees on the premises of §1. An inner Nepalese node only where its split has ≥ 70 % bootstrap support, otherwise the witnesses hang side by side; witnesses on A's side of the root go under β | none |

Scripts: `mknexus.mjs` (matrix), `stemma_multi.py` (distances, NJ, bootstrap, NeXML),
`codicum.py` (stemma codicum from bracket notation, e.g. `((A)β,(K,H)ν)α`), `coverage.py` (which
witness is present in which adhyāya), `render.mjs` (pictures).

## 3. Results by section

Distances are p-distances over the common characters. "Own readings" = places where one witness
differs and the others agree.

| section | witnesses (characters) | K–H | other Nepalese | A to Nepalese | own readings | stemma codicum |
|---|---|---|---|---|---|---|
| Sūtra 1–31 | A K N H (6,417) | 0.18 | K–N 0.25, N–H 0.28 | 0.37–0.43 | N 441, H 177, K 116 | α(β(A,L), ν(N,(K,H))); KH 99 % |
| Sūtra 12 | + L = BL 1842 (259) | 0.22 | | A–L 0.24 | | L with A (100 %) |
| Sūtra 32–46 | A N H (8,544) | | N–H 0.29 | 0.36–0.42 | N 882, H 367 | α(β(A), ν(K,N,H)) |
| Sūtra 32 | A K N H (136) | 0.12 | K–N 0.19, N–H 0.15 | 0.45–0.47 | | unresolved (63 %) |
| Nidāna | A N H (5,212) | | N–H 0.30 | 0.37–0.44 | N 568, H 216 | α(β(A), ν(K,N,H)) |
| Nidāna 16 | A K N H (388) | 0.28 | K–N 0.33, N–H 0.26 | 0.39–0.49 | | unresolved (54 %) |
| Śārīra 1–2 | A N H, L = PUL 7082 (631) | | N–H 0.28 | 0.35–0.45; A–L 0.46 | | α(β(A,L), ν(N,H)); AL\|NH 100 % |
| Cikitsā 2, 19–20 | A K H (1,136) | 0.17 | | 0.43–0.47 | K 51, H 24 | |
| Cikitsā 19–20 | + Kb, duplicate folio of K (298) | 0.16 | K–Kb 0.22, H–Kb 0.24 | 0.56–0.60 | | α(β(A), ν(Kb,(K,H))); 73 % |
| Cikitsā 21–40 | A K H (7,471) | 0.17 | | 0.42 | K 299, H 251 | α(β(A), ν(K,H)) |
| Kalpa | A K H (4,252) | 0.14 | | 0.37 | K 155, H 138 | α(β(A), ν(K,H)) |
| Uttara 1–26 | A K H (6,050) | 0.21 | | 0.46–0.47 | K 264, H 253 | α(β(A), ν(K,H)) |
| Uttara 27–37 | A K H (996) | 0.17 | | 0.46–0.47 | K 44, H 32 | α(β(A), ν(K,H)) |
| Uttara 39, 24–57 | A K H (6,289) | 0.26 | | 0.38–0.40 | K 461, H 353 | α(β(A), ν(K,H)) |
| Uttara 38, 58–66 | A K H (3,424) | 0.22 | | 0.35–0.37 | K 160, H 218 | α(β(A,LSPŚ), J, ν(K,H)) |
| Uttara 65 | + J = RORI 20060, LSPŚ = Candraṭa (192) | 0.23 | | A–LSPŚ 0.25 | | KH\|rest 100 %; J uncertain |

Coverage: N has no Kalpa, Cikitsā or Uttaratantra, and only Śārīra 1–2. K survives in the Nidāna only
in adhyāya 16, in the Śārīra not at all, in Cikitsā 1–20 only in 2, 19 and 20, and in Sūtra 32–46 only
in 32. J in the Kalpasthāna (51 characters, partly misaligned) was left out. Passages found only in A
(e.g. 140 in the Kalpa) do not enter any distance.

## 4. Where the parts of the work diverge

The overall picture is the same everywhere: the Nepalese manuscripts against A, with K and H as two
independent copies (each has its own readings, in comparable numbers). The differences are of degree:

* **K and H are closest in the Kalpa (0.14) and furthest apart in Uttaratantra 39–57 (0.26)**;
  elsewhere 0.17–0.22. In 39–57 both also stand **nearer to A** (0.38–0.40) than in the rest of the
  Uttaratantra (0.46–0.47). This section is the one to look at for a change of exemplar or for
  contamination, though H's gaps there (most of adhyāya 40 and part of 39) may play a part.
* **Distance from the vulgate varies**: highest in Uttaratantra 1–37 (0.46–0.47) and the Cikitsā
  (0.42–0.47), lowest in the Kalpa (0.37), Uttaratantra 58–66 (0.35–0.37) and, for H, Śārīra 1–2 (0.35).
  This would fit a revision (β) that worked unevenly over the work, but it also depends on the state of
  transcription and alignment.
* **Which of K and H has more readings of its own** changes: K in most sections, H in Uttaratantra
  58–66 (218 against 160).
* **N's place**: over the long stretch where K, N and H are all present (Sūtra 1–31), K and H pair
  against N (99 %), and N has by far the most readings of its own (so also in the Nidāna and Sūtra
  32–46). In the two short stretches where K appears beside N (Nidāna 16, Sūtra 32), N and H come out
  slightly closer than K and H. The samples are small and the grouping unresolved, so this is not yet
  a contradiction, but it should be checked as more of K is collated.
* **The second witness on A's side differs by section**: BL 1842 (Sūtra 12), PUL 7082 (Śārīra) and
  Candraṭa (Uttara 65) all group with A, as β would lead one to expect.

## 5. Reproduce

```
node scripts/mknexus.mjs 05-su.ka/alignments ka.nex A,J,K,H ac 0          # needs jsdom (saktumiva2-editor/tests/js)
python3 scripts/stemma_multi.py ka.nex 'A,K,H|all|Kalpasthāna: A, K, H|K' > trees.xml
python3 scripts/codicum.py 05-su.ka/provisional-edition_kalpasthana_new.xml '((A)β,(K,H)ν)α' 'Stemma codicum (hypothesis)'
```
Spec for `stemma_multi.py`: `WITNESSES|ADHYĀYAS or all|LABEL|ROOT` (ROOT = one witness; several =
outgroup; none = midpoint).
