# Stemmata of all sthānas of the Nepalese Suśrutasaṃhitā (December 2026)

Computed stemmata for the Nepalese *Suśrutasaṃhitā*. Each is in both edition files of its sthāna
(`provisional-edition_*_new.xml`, which the editor publishes from, and `provisional-edition_*.xml`), as
`<xenoData><stemma format="nexml">` directly after `</fileDesc>`, and the editor's **Stemma** button draws it.
Where the tree is rooted at K, tick "Root as in the file" in that dialog to see K at the top
(otherwise the editor draws a witness-root as a leaf). `stemmata.png`, `stemmata-ci-ut.png` and `stemmata-su-ut58.png` show all the trees. The earlier SplitsTree trees of the Sūtrasthāna and Uttaratantra 58–66 were replaced by these at Dominik's request.

**Reading a tree rooted at K.** A distance tree is unrooted at heart: it says which witnesses stand near which. Hanging it from K can make two witnesses look like a pair that are only "the rest" seen from K. In Sūtrasthāna 1–31, for instance, the tree says that K and H are closest and N is further off; it does not say that N goes with A (A–N is the largest distance of all).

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

## Stemma codicum (first entry in every Stemma list)

The distance trees below show nearness, not descent. Above them, each edition file now has a
**stemma codicum**, a hypothesis drawn from them on Dominik's premises (December 2026): A and the
Nepalese manuscripts descend independently from a lost archetype **α**; A through a lost, heavily
edited medieval version **β**; the Nepalese manuscripts through a lost Nepalese exemplar **ν**, which
stands nearer to α than A does. A does not descend from K. The trees have no branch lengths: one step
per generation (`stemma-codicum.png`).

| sthāna | stemma codicum | evidence |
|---|---|---|
| Sūtra 1–31 | α → β (A, L); α → ν (N; ancestor of K, H) | KH|AN 99 %; AL|KNH 100 % (adh. 12) |
| Sūtra 32–46 | α → β (A); α → ν (K, N, H) | K only in adh. 32, grouping unresolved (63 %) |
| Nidāna | α → β (A); α → ν (K, N, H) | K only in adh. 16, grouping unresolved (54 %) |
| Śārīra | α → β (A, L); α → ν (N, H) | AL|NH 100 % (adh. 1–2) |
| Cikitsā 1–20 | α → β (A); α → ν (Kb; ancestor of K, H) | HK|AKb 73 % (adh. 19–20) |
| Cikitsā 21–40, Kalpa, Uttara 1–57 | α → β (A); α → ν (K, H) | KH against A at 1,081–1,981 places per sthāna |
| Uttara 58–66 | α → β (A, LSPŚ); α → J; α → ν (K, H) | J's place uncertain (192 characters, adh. 65 only); LSPŚ nearest A |

Rules: an inner node is drawn only where the split has at least 70 % bootstrap support; otherwise the
witnesses hang from the same node. Witnesses on A's side of the root (L, LSPŚ) are put under β.
J is hung from α itself because the data cannot say whether it belongs under ν or apart from it.
The trees are written in by `scripts/codicum.py` from a bracket notation, e.g. `((A)β,(K,H)ν)α`;
change the notation and re-run to revise a hypothesis.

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

## Cikitsāsthāna 1–20

K survives only in adhyāyas 2, 19 and 20; Kb (a duplicate folio of KL 699) in 19–20.

**A, K, H, adhyāyas 2, 19, 20** (1,136 characters; rooted at K). K–H 0.169 · A–H 0.434 · A–K 0.469.
HK against A 314; all different 97; AH against K 51; AK against H 24.

**A, K, Kb, H, adhyāyas 19–20** (298 characters; rooted at K). K–H 0.161 · K–Kb 0.216 · H–Kb 0.241;
A at 0.56–0.60 from all three. HKKb against A 88; HK against Kb (A apart) 19, KKb against H 10, HKb
against K 10. Split AKb|HK: bootstrap 73 %. So the duplicate folio Kb is not a copy of K's text:
K stands nearer to H than to its own duplicate.

## Cikitsāsthāna 21–40: A, K, H (7,471 characters; rooted at K)

K–H 0.169 · A–H 0.416 · A–K 0.423. HK against A 1,981; all different 625; AH against K 299; AK against H 251.

## Uttaratantra 1–26: A, K, H (6,050 characters; rooted at K)

K–H 0.210 · A–H 0.462 · A–K 0.466. HK against A 1,670; all different 643; AH against K 264; AK against H 253.

## Uttaratantra 27–37: A, K, H (996 characters; rooted at K)

K–H 0.174 · A–H 0.456 · A–K 0.471. HK against A 300; all different 90; AH against K 44; AK against H 32.

## Uttaratantra 39, 24–57: A, K, H (6,289 characters; rooted at K)

H lacks most of adhyāya 40 and part of 39. K–H 0.261 · A–H 0.384 · A–K 0.402.
HK against A 1,153; all different 706; AH against K 461; AK against H 353. K and H are further apart
here than anywhere else, and both stand nearer to A.

## Sūtrasthāna 1–31

**A, K, N, H, all adhyāyas** (6,417 characters; rooted at K). K–H 0.178 · K–N 0.251 · N–H 0.279 ·
A–K 0.368 · A–H 0.370 · A–N 0.430. KNH against A 949; N alone against AKH 441; KH against N (A
apart) 318; H alone 177; KN against H (A apart) 143; K alone 116; NH against K (A apart) 95.
Split KH|AN: bootstrap 99 %. K and H are the closest pair; N is a separate Nepalese line with many
readings of its own.

**A, K, N, H, L, adhyāya 12** (259 characters; L = London BL/IOLR Taylor 1842; rooted at K).
A–L 0.237 is the smallest distance: L belongs with the vulgate. AL|KNH: bootstrap 100 %.

## Sūtrasthāna 32–46

K survives only in adhyāya 32.

**A, N, H, all adhyāyas** (8,544 characters; midpoint root). N–H 0.288 · A–H 0.355 · A–N 0.419.
NH against A 1,422; all different 1,057; N alone 882; H alone 367. As in the Nidāna: N and H together,
N with far more readings of its own, H nearer the vulgate.

**A, K, N, H, adhyāya 32** (136 characters; rooted at K). K–H 0.123 · N–H 0.149 · K–N 0.186; A at
0.45–0.47. Split KH|AN: bootstrap 63 % (weak).

## Uttaratantra 38, 58–66

**A, K, H, all adhyāyas** (3,424 characters; rooted at K). K–H 0.216 · A–K 0.349 · A–H 0.365.
KH against A 619; all different 283; AK against H 218; AH against K 160.

**A, K, H, J, LSPŚ, adhyāya 65** (192 characters; rooted at K). J = Jodhpur RORI 20060; LSPŚ =
Candraṭa's *Suśrutapāṭhaśuddhi*. Candraṭa stands nearest A (0.253; K–LSPŚ 0.362, H–LSPŚ 0.425);
J is far from everything (0.41–0.44). KH|AJLSPŚ: bootstrap 100 %; ALSPŚ|HJK 82 %.

## Across the sthānas

Wherever K and H are both present, they group together against A, and each keeps a few hundred
readings of its own in roughly equal numbers (K usually slightly more): two independent copies of
one Nepalese exemplar.

## Reproduce

```
node scripts/mknexus.mjs 05-su.ka/alignments ka.nex A,J,K,H ac 0      # needs jsdom (saktumiva2-editor/tests/js)
python3 scripts/stemma_multi.py ka.nex 'A,K,H|all|Kalpasthāna: A, K, H|K' > stemma.xml
python3 scripts/stemma_multi.py ni.nex 'A,N,H|all|Nidānasthāna: A, N, H (all adhyāyas)' 'A,K,N,H|16|Nidānasthāna 16: A, K, N, H|K'
python3 scripts/stemma_multi.py sa.nex 'A,N,H,L|1,2|Śārīrasthāna 1–2: A, N, H, L|A,L'
python3 scripts/coverage.py ni.nex A,K,N,H                              # which witness is present in which adhyāya
```
