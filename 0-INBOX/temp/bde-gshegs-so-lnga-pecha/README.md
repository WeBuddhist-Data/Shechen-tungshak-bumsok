# བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག (pecha edition): intake log

Source: `0-INBOX/raw-data/BDE GSHEGS SO LNGAI MCHOD CHOG - P-1 PDF 1.pdf` (7 page images, 13 printed pages, no text layer). Output: `1-SOURCES/Text/22-བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག-bo.md`, 51 segments.

- `transcription.txt`: the text as printed, line by line. `{…}` is small print.
- `build.py`: joins the lines, splits them into segments and tags the small print. It stops if the target exists.

## What was done

- Read from the page images by Claude and compared syllable by syllable with texts 05 and 06; every difference was checked again on an enlarged image. Not yet proofread by a person.
- Left out: page numbers, side titles, and the page-top mark `༄༅། །` on pages 3, 5, 7, 9, 11 and 13.
- Shads follow the rules of the other texts. The line-start shad `༑` is written `།`.
- Segments follow texts 05 and 06. Small print was judged by print size.

## Misprints corrected

Corrected in text 22 on 2026-12-27 with the user's approval, to the wording of texts 05 and 06. `transcription.txt` keeps the printed forms, and `build.py` rebuilds the text without these corrections.

| Block | Printed | Corrected to |
|---|---|---|
| `^1-4` | `མངོན་གསུམ་` | `མངོན་སུམ་` |
| `^1-12` | `ཆེན་པའི་ངོ་བོར་བལྟར་ཞིང་` | `ཆེན་པོའི་ངོ་བོར་བལྟ་ཞིང་` |
| `^1-27` | `སྲེད་མེད་གྱི་བུ་` | `སྲེད་མེད་ཀྱི་བུ་` |
| `^1-43` | `བདག་གི་སེམས་ཅན་` | `བདག་གིས་སེམས་ཅན་` |

## Other differences from texts 05 and 06

| Block | This edition | Texts 05 / 06 |
|---|---|---|
| before `^1-1` | refuge and four immeasurables only mentioned | both written out |
| `^1-6` | `བློ་སྟོབས་བསྐྱེད་` | `བློ་སྟོབས་ལ་བསྐྱེད་` |
| `^1-9` | `ཏ་ཐཱ་ག་ཏ་ཧྲྀ་ད་ཡ་` | `ཏ་ཐཱ་ག་ཧྲྀ་ད་ཡ་` |
| `^1-21` | `སངས་རྒྱས་ཤཱཀྱ་ཐུབ་པ་` | `སངས་རྒྱས་དཔལ་རྒྱལ་བ་ཤཱཀྱ་ཐུབ་པ་` |
| `^1-22` | `རྡོ་རྗེའི་སྙིང་པོ་` | `རྡོ་རྗེ་སྙིང་པོ་` |
| `^1-24` | `དཔལ་སྦྱིན་` | `དཔལ་བྱིན་` |
| `^1-29` | `ཡོངས་བསྒྲགས་` | `ཡོངས་གྲགས་` |
| `^1-30` | `གནོན་པས་གཤེགས་` | `གནོན་པ་གཤེགས་` |
| `^1-33` | `ལ་སོགས་པ་ཕྱོགས་` | `ལ་སོགས་ཕྱོགས་` |
| `^1-34` | `སྡིག་པའི་ལས་` | `སྡིག་པ་མི་དགེ་བའི་ལས་` |
| `^1-42` | `ཐོག་མ་མཐའ་མ་` | `ཐོག་མ་དང་མཐའ་མ་` |
| `^1-44`, `^1-46` | `བླ་ན་མེད་པའི་ཡེ་ཤེས་` | `བླ་ན་མེད་པ་ཡེ་ཤེས་` |
| `^1-46` | `མཆོག་དམ་པར་` | `མཆོག་དམ་པ་` |

The five prayers after the sutra in text 06 (`^1-30` to `^1-34`) are not in this edition.

- 2026-12-27: placed in `1-SOURCES/Text/` as `status: 0-raw`.
