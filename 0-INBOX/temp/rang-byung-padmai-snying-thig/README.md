# Working log: files 25-34, from རང་འབྱུང་པདྨའི་སྙིང་ཐིག.pdf (31 December 2026)

Source: `0-INBOX/raw-data/རང་འབྱུང་པདྨའི་སྙིང་ཐིག.pdf`, 114 pages, real text layer. Printed page = PDF page - 3.
Skill: `tibetan-segment`. Its drafts are in `draft/` (its IDs are not the final ones); the final breaks are set by hand in `scripts/layout.py`.

- `scripts/pdfstream.py` reads the PDF's page content directly, with each character's type size.
- `scripts/build.py FOLDER` writes a preview; `build.py --save` writes to `1-SOURCES/Text` and refuses to overwrite.
- `scripts/verify.py` compares the files with the PDF and checks IDs and tags.

## Decisions
- One file per entry of the contents page. File name and `title` from the contents page; `#` heading = the text's own full title line.
- Small print (25/26 pt) = `<small>`. Titles made headings carry no small tag.
- File 34: the general rite stands directly under the title (`^0-…`, `^1-…`); sections 2-18 are level-2 headings. Seven are large-type titles in the book (2-7, 11). Ten are small-print titles ending in ནི། or བཞུགས།། or standing alone (8, 9, 10, 12-18). The rite's closing part follows section 18 without a title of its own, so it carries `^18-…` IDs from `^18-11` on.
- File 34 `^1-1` starts with the small-print words མཆོད་གཏོར་རྣམས།, which lead into the first mantra.
- `ཿཿ` and `ཾཾ` given by the PDF library are single signs on the page; written single.
- English titles are renderings made for the frontmatter, not from the book.
- File name and collection keep the PDF's spelling རང་འབྱུང; the book prints རང་བྱུང.

## Shortened lines (༴), written in full: 31, all in file 34
On the contributor's instruction, 31 December 2026. The full wording is the one printed in the same passages. Misprints were not touched.

| Blocks | Lines | Printed | Written in full |
|---|---|---|---|
| `^2-15`, `^2-16` | 7 | གཤེགས༴ | གཤེགས་སུ་གསོལ། ། |
| `^6-2` to `^6-12` | 20 | ཐུགས༴ | ཐུགས་དམ་བསྐང་། ། |
| `^9-2` to `^9-5` | 4 | ཐུགས༴ | ཐུགས་དམ་བསྐང་། ། |

Each line is listed by block and line number in `scripts/shortened.py`; `verify.py` turns them back into the printed form before it compares the file with the PDF.

## Doubtful readings, left as printed
| Block | Printed | Perhaps |
|---|---|---|
| 25 ^1-22 | གསོལ་བ་འདབས། | འདེབས། |
| 28 ^1-70 | དྷཱ་གི་ནི | དྷཱ་ཀི་ནི, as in the other mantras |
| 32 ^1-28 | ཉགས་ཆག | ཉམས་ཆག |
| 32 ^1-67 | གཤགས་པར་བགྱི༔ | བཤགས་པར་བགྱི༔ |
| 33 ^1-5 | སྲོག་རྟེན་ཅིག | བརྟེན་ or སྟེན་ཅིག |
| 34 ^2-4 | བིང་ཆེན | བེང་ཆེན, as elsewhere in the text |
| 34 ^4-12 | བེང་གསོལ | བེང་གསོར, as in section 2 |
| 34 ^10-5 | ཡིག་གེ་བརྒྱ་བ | ཡི་གེ་བརྒྱ་པ |
| 34 ^17-1 | སྤྱན་དྲང་པར | སྤྱན་དྲངས་པར, as elsewhere in the text |

Also to look at: 30 `^1-28` ཀུན་གཟིགས་དྷརྨ་མ་ཏིའི་གསང་མཚན། མཆན། reads like a note but is printed in large type, so it has no small tag. 25 and 32 keep any emphasis mark ༵ as printed. This list is what was noticed while segmenting, not a full proofreading.

## Checks (31 December 2026)
- `verify.py`: 95,174 characters in the PDF and in the files, identical once the 31 completed lines are turned back into their printed form; 13,309 small-print characters, none differing outside the headings; IDs in order; tags balanced.
- Sample pages rendered and compared by eye with the text layer (PDF pages 4, 21, 23, 34, 40, 46).
- Not proofread by a person. Files 01-24 not changed.
