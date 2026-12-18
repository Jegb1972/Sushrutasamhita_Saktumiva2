# Stemmata of the Kalpa-, Nidāna- and Śārīrasthāna (December 2026)

Computed stemmata for the Nepalese *Suśrutasaṃhitā*. Each is in both edition files of its sthāna
(`provisional-edition_*_new.xml`, which the editor publishes from, and `provisional-edition_*.xml`), as
`<xenoData><stemma format="nexml">` directly after `</fileDesc>`, and the editor's **Stemma** button draws it.
Where the tree is rooted at K, tick "Root as in the file" in that dialog to see K at the top
(otherwise the editor draws a witness-root as a leaf). `stemmata.png` shows all four trees.

## Method

* Matrix: the alignment files of the sthāna, turned into characters by the editor's own `nexus.mjs`
  (the code behind *File → NEXUS for SplitsTree…*): normalized readings, one character per word group,
  gaps not significant, corrected witnesses *ante correctionem*. The `.nex` files here open in SplitsTree.
* Each tree uses only the characters where all its witnesses are present (so that every pair is
  compared over the same text), then uncorrected p-distance (gaps left out pairwise), neighbour joining
  (`scripts/stemma_multi.py`).
* Root: at K wherever K is in the tree (Dominik's choice, December 2026). Without K: the Nidāna tree
  A, N, H has a midpoint root (it falls on A's branch); the Śārīra tree is rooted between A, L and N, H.
  A root is a convention, not evidence of descent.
* A, the 1938 printed edition, descends from an unknown, heavily edited medieval version of the work
  (Dominik, December 2026). Its long branch therefore measures that revision as much as copying, and the
  places where the Nepalese manuscripts agree against A are mostly recensional differences, not shared
  errors of the Nepalese manuscripts.
* The counts include every difference, significant error and trivial slip alike; they have not been
  sifted for *Leitfehler*.

## Kalpasthāna: A, K, H (rooted at K)

Witnesses: K, H, A. N has no Kalpasthāna. J (RORI 20060) is left out: 51 comparable characters, all
in adhyāya 3, part of them misaligned (e.g. SS.5.3.5.14). 4,252 characters with all three present.

K–H 0.141 · A–K 0.376 · A–H 0.372.
Groupings at variant places: KH against A 1,081; all different 278; AH against K 155; AK against H 138.

K and H form the Nepalese branch against the vulgate. Each has well over a hundred readings of its own,
in nearly equal numbers, so neither was copied from the other.

## Nidānasthāna

K survives only in adhyāya 16, so there are two trees.

**A, N, H, all adhyāyas** (5,212 characters; midpoint root). N–H 0.302 · A–H 0.368 · A–N 0.438.
NH against A 880; all different 679; AH against N 568; AN against H 216.
N and H group together; N has many more readings of its own than H (568 against 216), and H stands
nearer the vulgate than N does.

**A, K, N, H, adhyāya 16** (388 characters; rooted at K). K–H 0.282 · N–H 0.260 · K–N 0.332 ·
A–K 0.463 · A–N 0.492 · A–H 0.394. KNH against A 64. Within the Nepalese group the signal is weak and
conflicting: NH share readings against K at 27 places, KN against H at 16, KH against N at 10; the
neighbour-joining split AK|NH has 54 % bootstrap support (AH|KN 46 %). The tree puts N and H together
but should be read as nearly unresolved.

## Śārīrasthāna: A, N, H, L, adhyāyas 1–2 (rooted between A, L and N, H)

K is absent; N is present only in adhyāyas 1–2, L (Lahore PUL Woolner 7082) in 1–3. Adhyāyas 3–10 have
only A and H, too few for a tree. 631 characters with all four present.

N–H 0.280 · A–H 0.345 · A–N 0.449 · A–L 0.455 · H–L 0.461 · N–L 0.536.
NH against the others: 80 places (NH against A and L separately 53, NH against AL 27).
Split AL|NH: bootstrap 100 %. L joins the vulgate side, though L is itself far from A.

## Reproduce

```
node scripts/mknexus.mjs 05-su.ka/alignments ka.nex A,J,K,H ac 0      # needs jsdom (saktumiva2-editor/tests/js)
python3 scripts/stemma_multi.py ka.nex 'A,K,H|all|Kalpasthāna: A, K, H|K' > stemma.xml
python3 scripts/stemma_multi.py ni.nex 'A,N,H|all|Nidānasthāna: A, N, H (all adhyāyas)' 'A,K,N,H|16|Nidānasthāna 16: A, K, N, H|K'
python3 scripts/stemma_multi.py sa.nex 'A,N,H,L|1,2|Śārīrasthāna 1–2: A, N, H, L|A,L'
python3 scripts/coverage.py ni.nex A,K,N,H                              # which witness is present in which adhyāya
```
