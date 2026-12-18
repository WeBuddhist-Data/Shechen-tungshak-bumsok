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
- `^0-N` is the printed heading and what stands before the recited text; the recited text starts at `^1-1`. Text 10 holds four printed sections, so it has four `##` headings. Texts 1 and 4 have no printed heading.
- Line and stanza breaks are editorial: the book runs on without them. The words are as printed, misprints included.

## Scripts

- `scripts/build.py` writes the files. It stops if a file exists; `--overwrite-own` rebuilds them and loses later edits.
- `scripts/verify.py` parses the PDF a second, independent way and compares every character and its size.
- `cleaned.md` is the plain text.

## Runs

- 2026-12-18: 20 files, 625 blocks. 77,682 characters in the PDF and in the files, identical; 9,433 small-letter characters, identical.

## Places to check in the printed book (left as printed)

| File | Block | Printed | Question |
|---|---|---|---|
| 01 | `^1-16` | `འཆང་གི་འདེབས།` | is `གསོལ་` missing? The neighbouring headings have `གསོལ་འདེབས།` |
| 07 | `^1-9`, `^1-10` | `ཚེ་ཚོམ༴` | `ཐེ་ཚོམ༴` in the other stanzas |
| 08 | `^1-53` | `སྤྱན་དྲངས་པོ།།` | `པའོ།།`? |
| 17 | `^0-1` | `ཚིགས་སུ་གཅད་པ` | the contents page has `བཅད་པ` |
| 20 | `^1-39` | `ལས་གྱི་སྒྲིབ་པ` | `ལས་ཀྱི་`? |
