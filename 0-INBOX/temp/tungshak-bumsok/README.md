# རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས: intake log

Source: `0-INBOX/raw-data/རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས.pdf` (112 pages; real text layer, no OCR). Output: 20 files in `1-SOURCES/Text/`, in the order of the book's contents page.

## Profile

| Issue | Count | What was done |
|---|---|---|
| Page numbers | 109 | removed |
| Non-breaking tsheg U+0F0C | about 208 | written as the normal tsheg U+0F0B |
| Non-breaking and double spaces | about 849 | one normal space |
| `ཿ` doubled by the PDF library, single in print | 20 | one `ཿ` |
| Cover, blank page and contents page | 3 pages | not in the texts; titles in the frontmatter come from the contents page |

## Rules used

- Small print (25 pt; the body is 47 pt) is `<small>…</small>`. Nothing was judged by meaning. One exception: a first line that ends in `ནི།`, such as `༈ ཀུན་ཏུ་བཟང་པོའི་སྨོན་ལམ་ནི།`, is marked as yigchung on the contributor's instruction, though the book prints it in large letters.
- `^0-N` is the printed heading and what stands before the recited text; the recited text starts at `^1-1`. Text 10 holds four printed sections, so it has four `##` headings. Texts 1 and 4 have no printed heading. In text 1 the six prayer titles, small print in the book, are `##` headings on the contributor's instruction. In text 19 the one prayer title in small print is a `##` heading too; the three verses before it are `^0-2` to `^0-4`.
- Line and stanza breaks are editorial: the book runs on without them. The words are as printed, apart from the corrections listed below.
- File names are the Tibetan titles exactly as on the contents page (final shad included), with the book's order in front and `-bo` behind, on the contributor's instruction (2026-12-18). This is the "native-script filenames" alternative of `1-SOURCES/About Sources.md`; it still has to be declared in the vault annex.
- In stanzas, joined shads (`།།`) are written with a space (`། །`) on the contributor's instruction. Small print and the closing marks `།། །།` and `། །།` keep the printed form. Prose has a single shad, except after a closing particle.
- Lines the book shortens with `༴` are written in full on the contributor's instruction, in wording printed elsewhere in the same text. `verify.py` turns them back before comparing with the PDF.
- A short opening mantra or syllable (`ཨེ་མ་ཧོ༔`, `ན་མོ།`, `ཨ།` …) stands on the same line as the first verse line, with a space between, on the contributor's instruction.

## Scripts

- `scripts/build.py` writes the files. It stops if a file exists; `--overwrite-own` rebuilds them and loses later edits.
- `scripts/verify.py` parses the PDF a second, independent way and compares every character and its size.
- `cleaned.md` is the plain text.

## Runs

- 2026-12-18: 20 files, 625 blocks. 77,682 characters in the PDF and in the files, identical; 9,433 small-letter characters, identical.
- 2026-12-18: the misprints below corrected on the contributor's instruction. With these undone, the files are still identical to the PDF.
- 2026-12-18: the 20 files renamed from English to Tibetan; contents unchanged.
- 2026-12-18: text 1: six prayer titles made `##` headings and its blocks renumbered (`^1-1` to `^6-3`); the contributor's own joined first line kept.
- 2026-12-18: text 19: one prayer title made a `##` heading and its blocks renumbered (`^0-1` to `^1-15`).
- 2026-12-18: text 5: the contributor joined the lines of ཚད་མེད་བཞི into two blocks and `ཨ།` with the line after it; blocks renumbered (`^1-1` to `^1-23`). The set is now 623 blocks.
- 2026-12-18: text 6: 32 of the homage lines to the thirty-five buddhas grouped in stanzas of four on the contributor's instruction; blocks renumbered (`^1-1` to `^1-32`). The set is now 599 blocks.
- 2026-12-18: text 6: two misprints corrected on the contributor's instruction (listed below).
- 2026-12-18: text 6: the contributor regrouped six homage lines and the two long ones (3, 3, 2) and split `ལས་ཀྱི་སྒྲིབ་པ་གང་གིས་…` in two; blocks renumbered (`^1-1` to `^1-34`). The set is now 601 blocks.
- 2026-12-18: joined shads separated in 15 stanza lines (texts 1, 3, 6, 9, 10, 12, 19).
- 2026-12-18: final shad added to 25 Tibetan titles and names in the properties: `collection` in all 20 files, `author` in 5, 16, 18 and 20, `title` in 5.
- 2026-12-18: rule from the contributor: no shad after a title or name that ends in the letter ག. The shad on the `title` of text 5 (`…མཆོད་ཆོག`) was taken off again, as on the contents page.
- 2026-12-18: 66 shortened lines written in full: text 7 (44), text 8 (1), text 16 (21). The lists are in `scripts/common.py`.
- 2026-12-18: text 7: its 17 seven-line segments split into three and four lines on the contributor's instruction; blocks renumbered (`^1-1` to `^1-35`). The set is now 618 blocks.
- 2026-12-18: text 7: the contributor joined `ཨེ་མ་ཧོ༔` with the line after it; this first segment split into three and four lines too; blocks renumbered (`^1-1` to `^1-36`). The set is now 619 blocks.
- 2026-12-18: short opening mantras joined to the line after them: text 10 (`^2-3`, `^4-4`), 16 (`^1-1`), 19 (`^1-1`), 20 (`^1-7`, `^1-30`). Text 16 renumbered (`^1-1` to `^1-28`). The set is now 618 blocks.
- 2026-12-18: text 8: the 13 eight-line refrains split into four and four lines on the contributor's instruction; blocks renumbered (`^1-1` to `^1-66`). The set is now 631 blocks.
- 2026-12-18: text 8: regrouped by the contributor (the opening mantra joined with three verse lines, the six-line and some five- and seven-line segments divided); blocks renumbered (`^1-1` to `^1-70`). Text 7: one line moved by the contributor from `^1-2` to `^1-1`. The set is now 635 blocks.
- 2026-12-18: text 9: the contributor put the closing mark `།། །།` of `^1-50` back as printed. Block IDs checked, no change needed.
- 2026-12-18: text 11: the contributor joined `རྒྱ་གར་སྐད་དུ།` and `བོད་སྐད་དུ།` with the titles after them (`^0-2`, `^0-3`). Text 12: the closing mark `། །།` of `^1-25` put back as printed by the contributor. Text 10: block IDs checked, no change needed.
- 2026-12-18: text 10: `རྒྱ་གར་སྐད་དུ།` and `བོད་སྐད་དུ།` joined with the titles after them (`^1-1`, `^1-2`) on the contributor's instruction.
- 2026-12-18: text 9: `རྒྱ་གར་སྐད་དུ།` joined with the title after it (`^1-9`) on the contributor's instruction; `^1-10` and `^1-11` stay separate.
- 2026-12-18: text 2: double shads in the prose made single, except after a closing particle and in the opening mark, on the contributor's instruction (35 shads fewer than printed). The last verse split in two by the contributor (`^1-15`, `^1-16`). Text 9: the double shad at the end of `^1-9` made single. `verify.py` now reports these 36 shads as a difference from the PDF. The set is now 636 blocks (625 segments and 11 headings).
- 2026-12-18: status document for the 20 texts, their translations and transliterations: `0-INBOX/temp/20-texts-status/20-texts-status.md`.
- 2026-12-18: text 1: the contributor split the Seven-Line Prayer into four and four lines, and the first verse of section 2 into three and three; blocks renumbered (`^1-1` to `^6-3`). The set is now 638 blocks (627 segments and 11 headings).
- 2026-12-18: text 13: the contributor split the six- and seven-line segments into parts of two to four lines, and moved the last line of four five-line segments to the segment after it; blocks renumbered (`^1-1` to `^1-45`). The set is now 652 blocks (641 segments and 11 headings).
- 2026-12-18: text 13: `འབྲས་བུ་དམྱལ་བའི་གནས་སུ་ལྟུང་༔` moved back from `^1-34` to the end of `^1-33` on the contributor's instruction; no ID changed.
- 2026-12-18: text 13: the contributor joined `^1-34` and `^1-35`; blocks renumbered (`^1-1` to `^1-44`). The set is now 651 blocks (640 segments and 11 headings).
- 2026-12-18: first lines that end in `ནི།` marked as yigchung on the contributor's instruction: `^0-1` of texts 6, 9, 12, 13 and 17. The heading that opens text 10 is left as it is. No word and no ID changed.
- 2026-12-27: the short contents-page title above each text removed and the text's own full title line made the `#` heading, on the contributor's instruction, with `scripts/full_titles.py` (texts 2, 3, 5 to 9, 11 to 16, 18 to 20, and text 21). The line keeps its ID `^0-1`, because translations link to it and list it. As headings, the title lines of texts 6, 9, 12 and 13 no longer have `<small>` tags. Texts 1, 4, 10 and 17 have no full title line and keep the short title. `build.py` still writes the old layout.
- 2026-12-27: text 16: the longer title line (`…ཞལ་ལུང་ཞེས་བྱ་བ།`, before `^0-2`) made the `#` heading as `^0-1`, on the contributor's instruction. The printed short heading `༈ སྔ་འགྱུར་བསྟན་པ་རྒྱས་པའི་སྨོན་ལམ།` left out, and `^0-3`, `^0-4` renumbered `^0-2`, `^0-3`. Nothing linked to them. Text 16 has one segment fewer.

## Misprints corrected (the list is in `scripts/common.py`)

| File | Block | Printed | Corrected |
|---|---|---|---|
| 01 | `^5-0` | `འཆང་གི་འདེབས` | `འཆང་གི་གསོལ་འདེབས` |
| 06 | `^1-1` | `དགེ་འདུན་ལ་སྐྱབས་སུ་མཆིས་འོ` | `དགེ་འདུན་ལ་སྐྱབས་སུ་མཆིའོ` |
| 06 | `^1-3` | `ཀླུ་དབང་གི་རྒྱལ་པོ་ལ་ཕྱག་འཚར་ལོ` | `ཀླུ་དབང་གི་རྒྱལ་པོ་ལ་ཕྱག་འཚལ་ལོ` |
| 07 | `^1-17` | `ཚེ་ཚོམ༴` | `ཐེ་ཚོམ༴` |
| 07 | `^1-19` | `ཚེ་ཚོམ༴` | `ཐེ་ཚོམ༴` |
| 08 | `^1-70` | `དྲངས་པོ།།` | `དྲངས་པའོ།།` |
| 10 | `^3-3` | `སྲུང་དུ་གསོལ༎` | `སྲུང་དུ་གསོལ། །` |
| 17 | `^0-1` | `གཅད་པ་` | `བཅད་པ་` |
| 20 | `^1-39` | `ལས་གྱི་` | `ལས་ཀྱི་` |

`cleaned.md` keeps the printed readings.
