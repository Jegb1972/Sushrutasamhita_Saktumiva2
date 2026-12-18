# Stemma of the Kalpasthāna (December 2026)

A first computed stemma for the Nepalese *Suśrutasaṃhitā*, Kalpasthāna. It is embedded in
`05-su.ka/provisional-edition_kalpasthana_new.xml` and `05-su.ka/provisional-edition_kalpasthana.xml`
as `<xenoData><stemma format="nexml">` directly after `</fileDesc>`, and the editor's **Stemma** button draws it.

## Data

* The 692 alignment files in `05-su.ka/alignments/`, turned into a character matrix by the editor's own
  `nexus.mjs` (the code behind *File → NEXUS for SplitsTree…*): normalized readings (`lemma`), one character
  per word group, gaps not significant, K and H *ante correctionem*. 4,841 characters.
  The matrix is `kalpasthana_A-J-K-H_ac.nex`; it opens in SplitsTree for a check.
* Witnesses: K (KL 699), H (NAK 5-333), A (vulgate, 1938). N (NAK 1-1079) has no Kalpasthāna.
* J (Jodhpur RORI 20060) is left out of the tree: it shares only 51 comparable characters with the others,
  all in adhyāya 3, and part of that stretch is misaligned (e.g. SS.5.3.5.14). A position for J on that
  evidence would be noise.

## Method

Uncorrected p-distance (characters missing or gapped in either witness left out, as SplitsTree's
"Uncorrected P"), neighbour joining, midpoint root (`scripts/nexml_tree.py`).

| pair  | differing / compared | p-distance |
|-------|----------------------|-----------:|
| K – H | 638 / 4,472          | 0.143 |
| A – K | 1,522 / 4,041        | 0.377 |
| A – H | 1,528 / 4,088        | 0.374 |

Variant places where all three witnesses are present (`scripts/analyse.py`):

| grouping | places | meaning |
|----------|-------:|---------|
| KH against A | 1,081 | Nepalese text against the vulgate |
| A, H, K all different | 278 | |
| AH against K | 155 | readings peculiar to K |
| AK against H | 138 | readings peculiar to H |

K ante/post correctionem and "gaps significant" change the distances by less than 0.01 and not the picture.

## What it shows, and what it does not

* K and H stand together against A by a wide margin: one Nepalese branch, the vulgate on the other.
* K and H each have well over a hundred readings of their own that the other lacks, in nearly equal numbers.
  So neither is a copy of the other: both descend independently from a common Nepalese exemplar.
* With three witnesses an unrooted tree has only one shape; the computation gives the branch lengths, not a
  choice between shapes. The root (midpoint) is a convention, not evidence of descent. The counts are of all
  differences, significant errors and trivial slips alike; they have not been sifted for *Leitfehler*.

## Next steps

* The Sūtrasthāna, Nidāna- and Śārīrasthāna have N as well (and L, PUL 7082 in places): with four or more
  witnesses the tree has real alternatives to choose between, and the same scripts apply.
* Sifting the KH|A places for true shared errors would turn the grouping into a Lachmannian argument.

## Reproduce

```
node scripts/mknexus.mjs 05-su.ka/alignments out.nex A,J,K,H ac 0      # needs jsdom (saktumiva2-editor/tests/js)
python3 scripts/nexml_tree.py out.nex A,K,H "label" > stemma.xml
python3 scripts/analyse.py out.nex A,K,H
```
