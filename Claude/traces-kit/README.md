# Traces: a picture of how a text changed between two versions

This kit makes a page like **Traces of the Suśrutasaṃhitā**
(<https://sushrutaproject2.github.io/traces/>) for any text encoded in TEI.
You give it two versions of the text, an earlier one (A) and a later one (B), for example
your edition and a printed vulgate. It aligns them chapter by chapter, letter by letter,
and draws every word as a small stroke:

- black: A's text, kept in B
- saffron: altered in B
- vermilion: added in B
- grey-blue: in A, but not in B

Press Play to watch A turn into B. Point at the strokes to read them, click to open the
passage in a reader that shows A, B, or both as an inline collation.

## What is in the kit

| file | what it is |
|---|---|
| `traces.py` | the program |
| `template.html` | the page design (keep it next to `traces.py`) |
| `example-susruta.toml` | the settings that made the Suśruta page: copy this and adapt it |
| `README.md` | this file |

## 1. Install (once)

You need Python 3.11 or later. Then:

    pip install lxml edlib diff-match-patch

(On some Linux systems: `pip install --user ...`, or `pip install --break-system-packages ...`.)

## 2. What your files must look like

- Both versions are TEI P5 files, in IAST (if your text is in Devanagari, see section 7).
- Each version may be one file or several; give them all, in order.
- The text sits in `<l>`, `<lg>`, `<p>`, `<ab>`, `<seg>` or `<trailer>` elements.
  Text inside `<note>`, `<label>`, `<head>`, `<rdg>`, `<sic>`, `<pb>` and `<standOff>` is ignored;
  inside `<app>` only the `<lem>` is read; inside `<choice>` the `<corr>`/`<reg>`/`<expan>`.
- **The two versions must number their chapters the same way.** The program compares
  chapter 2.5 of A with chapter 2.5 of B. Verse numbers inside a chapter need not agree:
  the alignment works on the letters, not on the verse ids.

The chapter of each passage is found in one of two ways (set in `[structure]`):

- `mode = "id"` (the Suśruta files): from the `xml:id`. `id_pattern` is a regular expression
  whose two bracketed groups are the book and the chapter. For ids like `SS.2.5.14`:
  `'^SS\.(\d+)\.(\d+)'`. For ids like `BhS.1.25.8`: `'^BhS\.(\d+)\.(\d+)'`.
  For a text with chapters only, e.g. `MN.12.3`: `'^MN\.(\d+)'` (all chapters then go into book 1).
  Elements whose id does not match are skipped.
- `mode = "div"`: from nested `<div n="...">`. With `div_levels = 2`, a verse in
  `<div n="3"><div n="7">` belongs to chapter 3.7. Use this if your files have no ids.

## 3. Make your settings file

Copy `example-susruta.toml` to e.g. `my-text.toml` in the same folder and change:

1. `title`, `text`, `book_word`, `chapter_word`, `chapters_word`.
2. In `[a]` and `[b]`: the names, a short note for each (date, editor), and `files`.
   File paths are relative to the settings file; `*` works: `["../edition/*.xml"]`.
3. `[structure]`: `mode` and `id_pattern` (or `div_levels`), as above.
4. `[books]`: the names of the top divisions. If your text has no books, delete the
   entries; the page then says "Book 1".
5. `source_note` and `caveats`: one or two sentences shown under "How it was made".
6. `drop_patterns`: regular expressions for editorial matter inside the text that should
   not count as text, e.g. `[cf. 1938 ed. 1.1.1]`. Delete `drop_patterns_b` unless your
   later version has bracketed alternatives like the Suśruta vulgate.

## 4. Run it

    python3 traces.py my-text.toml

It prints one line per chapter and writes three files into the `output` folder
(default `traces-out`):

- `index.html`: the page. Double-click to open it in a browser; it works without internet
  apart from the fonts.
- `report.txt`: the counts per chapter. **Read this first.** A chapter with almost
  everything "added" and "dropped" usually means the two versions number it differently,
  or a file is missing.
- `traces.json`: the data alone (for putting the page on a website, below).

A text the size of the Suśrutasaṃhitā takes a few seconds.

## 5. Check and correct

- **Chapter names** are guessed from colophons (`... nāma ... 'dhyāyaḥ`) or from
  `athāto ... vyākhyāsyāmaḥ`. Correct or add them under `[titles]`: `"2.5" = "kuṣṭhanidāna"`.
- **Orthography.** With `sanskrit = true`, these are treated as the same before comparing:
  anusvāra and nasal before a consonant, m/ṃ, b/v, geminates (rmm, ddh, tt), s/ś/ṣ before
  k c ṭ t p and visarga, aḥ/o. Everything else counts as a difference. For a text that is not
  Sanskrit in IAST, set `sanskrit = false`.
- A passage that moved counts as dropped in one place and added in the other.
- Gaps in a manuscript show as text added in the other version; say so in `caveats`.

## 6. Put it on a website

Either copy `index.html` alone (the data is built in), or set `embed_data = false`, run
again, and copy `index.html` and `traces.json` together into one folder. The second way
keeps the HTML file small. On a Jekyll site, a folder whose `index.html` has no front matter
is copied as it is: e.g. `mytext-traces/index.html` appears at `/mytext-traces/`.
`back_link` adds a link to the site's home page above the title.

## 7. Texts in Devanagari

The comparison and the orthographic folding work on IAST. Convert both versions to IAST
first (for example with the `indic_transliteration` Python package), or set
`sanskrit = false` and accept that spelling variants count as differences.

## 8. If something goes wrong

| message or symptom | likely cause |
|---|---|
| `No file matches ...` | path in `files` wrong; paths are relative to the settings file |
| `No text units found` | `id_pattern` does not match your ids, or try `mode = "div"` |
| one chapter all vermilion + grey | chapter numbered differently in A and B, or a file missing |
| editorial notes appear as words | add a pattern to `drop_patterns`, or the element to `skip_elements` |
| `Missing package` | run the `pip install` line in section 1 |

## Asking Claude for help

If your files need something the settings cannot do, give Claude this folder, two sample
files and this README, and ask: "Adapt traces.py so that it reads these files; keep the
page design in template.html unchanged."

Written for the Suśruta Project by Claude (Opus 5.5) for Dominik Wujastyk, December 2026,
after Ben Fry's "The Preservation of Favoured Traces" (2009).
