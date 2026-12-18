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

- Small print (25 pt; the body is 47 pt) is `<small>…</small>`. Nothing was judged by meaning.
- `^0-N` is the printed heading and what stands before the recited text; the recited text starts at `^1-1`. Text 10 holds four printed sections, so it has four `##` headings. Texts 1 and 4 have no printed heading. In text 1 the six prayer titles, small print in the book, are `##` headings on the contributor's instruction. In text 19 the one prayer title in small print is a `##` heading too; the three verses before it are `^0-2` to `^0-4`.
- Line and stanza breaks are editorial: the book runs on without them. The words are as printed, apart from the corrections listed below.
- File names are the Tibetan titles exactly as on the contents page (final shad included), with the book's order in front and `-bo` behind, on the contributor's instruction (2026-12-18). This is the "native-script filenames" alternative of `1-SOURCES/About Sources.md`; it still has to be declared in the vault annex.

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

## Misprints corrected (the list is in `scripts/common.py`)

| File | Block | Printed | Corrected |
|---|---|---|---|
| 01 | `^5-0` | `འཆང་གི་འདེབས` | `འཆང་གི་གསོལ་འདེབས` |
| 07 | `^1-9` | `ཚེ་ཚོམ༴` | `ཐེ་ཚོམ༴` |
| 07 | `^1-10` | `ཚེ་ཚོམ༴` | `ཐེ་ཚོམ༴` |
| 08 | `^1-53` | `དྲངས་པོ།།` | `དྲངས་པའོ།།` |
| 17 | `^0-1` | `གཅད་པ་` | `བཅད་པ་` |
| 20 | `^1-39` | `ལས་གྱི་` | `ལས་ཀྱི་` |

`cleaned.md` keeps the printed readings.
