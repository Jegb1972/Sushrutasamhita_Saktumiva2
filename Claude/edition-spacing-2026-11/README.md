# Word spacing of the provisional edition files (2026-11-30)

Done by Claude for Dominik Wujastyk. The 11 `provisional-edition_*_new.xml` files in the
`0*` folders. Not touched: the `provisional-edition_*.xml` files without `_new`, the
vulgate files, the manuscript transcriptions, `alignments/`.

## Result
- 3,881 word spaces added and 303 misplaced spaces removed in 9 files, every one listed
  in `spaces-changed.tsv` (file, unit, add/remove, source, place).
- The Kalpasthāna file is unchanged (all eight chapters are starred). The Uttaratantra
  27–37 file is unchanged (it holds almost no text yet).
- One `<change when="2026-11-30">` added to the revisionDesc of each of the 9 changed files.
- Checked for every file against the original (`scripts/efinish.py`): well-formed; all
  non-space characters of the body identical (so no letter, punctuation or digit changed);
  xml:ids, `<pb>`, comments and the whole tag sequence identical; header identical apart
  from the change note; no unit of a starred chapter and no unit without an `SS.` id
  (headings, English notes) changed.
- The files are written to disk, not committed.

| file | added | removed |
|---|---|---|
| sutrasthana-1-31 | 351 | 16 |
| sutrasthana-32-end | 384 | 42 |
| nidanasthana | 296 | 31 |
| sarirasthana | 154 | 21 |
| cikitsasthana_01-20 | 623 | 66 |
| cikitsasthana_21-40 | 726 | 50 |
| kalpasthana | 0 | 0 |
| uttaratantra-01-26 | 405 | 13 |
| uttaratantra-27-37 | 0 | 0 |
| uttaratantra-39-24-57 | 841 | 61 |
| uttaratantra-58-38-66 | 101 | 3 |

By source: starred chapters 57, vulgate unit of the same id 2,297, vulgate windows 176,
witnesses 855, reading 440, moved by a judged space 56.

## The starred chapters as model
The starred chapters of `_data/sthanas.yml` (1.1, 1.2, 1.6, 1.13, 1.14, 1.16, 2.1,
3.1–3.4, 3.9, 4.4, 5.1–5.8, 6.64; 117,000 letters) were used in three ways:
1. They are never changed.
2. Their spacing is the first evidence: where a stretch of 5 or 6 letters on each side of a
   junction occurs in them, always spaced or always unspaced, that decides, and overrides
   the vulgate and the witnesses (57 additions; other proposals were blocked by it).
3. They were the test of the other evidence (`scripts/eval1.py`). In the starred chapters
   the vulgate unit of the same id proposes a space where the editors have none 74 times
   against 6,639 agreements (about 1%), and about half of those 74 are real omissions
   (`samyak pariṇatasya`, `tiryag utthitām`, `prāg uktaṃ`); the rest are spaces between
   compound members. Two agreeing witnesses: 53 against 7,507.

The editors write an elided `a` with an avagraha after the space (`bhūyo 'ṣṭadhā`, 200
times in the starred chapters). Nothing with an avagraha was touched. Where the avagraha
is missing, only the space is put (`so pi`), as a few starred places also have it.

## Method
Step 5's method (`../witness-spacing-2026-11/`), with its scripts lib.py, win.py, cls.py,
build.py, sedsim.py, units.py, writeback2.py reused unchanged; new scripts here in `scripts/`.
For each junction between two letters in an unstarred chapter, in this order:
- **starred** windows, as above;
- **vulgate id**: letter-by-letter alignment with the spaced vulgate unit of the same
  xml:id (2,297 additions);
- **vulgate** windows: exact 5- or 6-letter windows anywhere in the vulgate (176);
- **witness(es)**: alignment with the transcriptions of the same folder, spaced in step 5
  (855). A witness space counts only if all witnesses that have the passage agree, and,
  when neither the vulgate nor the starred chapters confirm it, only if the spacing model
  also expects a space there. A witness without a space proves nothing.
A proposed space that would leave a very short token that is not a usual word
(`pṛṣṭhoras su`) is not made automatically.

Differences from step 5: the witnesses are a further source; no retagging of verse and
prose was asked or done; no space is removed without reading.

## Reading stage (Dominik agreed to the cost beforehand; about 1.45 M tokens)
What the automatic stage could not decide was read by 16 Opus agents, as in step 5.
1. **Tokens that might hold two words** (`scripts/SPLIT-ED.md`, 14 agents). 4,649
   different tokens, not words of the vulgate or the starred chapters, in which the
   spacing model (trained on the vulgate and, with triple weight, on the starred chapters)
   expects a junction, or where the evidence conflicts or a witness space had too little
   support. 413 were split (9%; in step 5 it was 22%: the edition was better spaced
   than the transcriptions). 440 spaces added.
2. **Doubtful spaces** (`scripts/JUDGE-ED.md`, 2 agents). 578 different places where the
   edition has a space and the vulgate, aligned, has none (and no witness has it, and the
   starred chapters do not write the two words so). Agents: 280 keep, 240 remove, 58 move.
   Claude read all removals and moves and changed 10: 8 removals back to keep where the
   two words can stand apart (`tathā hitaiḥ`, `na vikṛtāni`, `na hi mān`), 2 moves to plain
   removal where the move put a space inside a compound or a fused vowel. Final: 288 keep,
   234 remove, 56 move; 303 spaces removed, 56 added by moving.
An answer for a token was applied to every occurrence of that token in the unstarred
chapters. Typical removals: `paś cāt`, `śaity ena`, `yathā svam`, `niḥ snehaḥ`, `ma hānti`,
`sandhim uktaṃ` (sandhimuktaṃ), `yaṣṭīm adhuka`, `tasmi n`.

## Limits
- Text that differs from the vulgate and the witnesses was read only where the model
  marked a likely junction; a missing space it did not mark is still missing.
- About 1% of the automatic additions may fall between two members of a compound, where
  the vulgate or a transcription has a space there; spaces between complete compound
  members already in the edition were kept as possibly deliberate.
- A misplaced space was looked for only where the vulgate has the same letters unspaced;
  others remain.
- 7 places have an avagraha without a space before it (`prayojyo'yaṃ`); left. Elided `a`
  without avagraha is spaced bare (`saṃdhayo ṣṭavidhā`); no avagraha was added.
- 5 `+` marks at vowel junctions (`ātmanā+ātmānaṃ`) left.
- The starred chapters themselves have a few omissions (`samyakpariṇatasya` 1.14.3,
  `tiryagutthitām` 2.1.91, `prāguktaṃ` 3.2.9); not touched, as asked. `eval1.py` lists them.
- No verse/prose retagging, no avagraha pass, no consistency pass.
- Claude read the removals and moves and samples of the rest, not everything.
- The `provisional-edition_*.xml` files without `_new` and `alignments/` are now out of
  step with the `_new` files in spacing.

## Files here
`spaces-changed.tsv`; `scripts/`: ed.py (starred chapters, references), ebuild.py
(evidence, additions, reading lists), eapply.py, efinish.py (change note and checks),
eval1.py (test against the starred chapters), conv.py (avagraha usage), the two instruction
sheets, chk.py (checks an agent's answers), meta_s.json and meta_j.json (batch item ids),
agent-answers-split.tsv (the 413 tokens split), agent-answers-judge.tsv (all 578, with the
agent's answer where Claude changed it).
