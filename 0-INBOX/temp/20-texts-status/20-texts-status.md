# Status of the 20 texts of རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས།

State of the work on 2026-12-18, for colleagues who continue it. This folder is in the inbox: it is a working note, not a source. Do not cite it from `2-RAILS/` or `3-TRANSFORMATIONS/`.

| File | What it holds |
|---|---|
| `20-texts-status.md` | This document |
| [wording-differences.md](wording-differences.md) | Where our Tibetan differs from the Kagyu Monlam Tibetan that the translations and transliterations follow |

## 1. Where things stand

| Part | Where | State |
|---|---|---|
| Tibetan texts | `1-SOURCES/Text/` | 20 files, 639 segments. Segmented and numbered; every segment has an ID. All still `status: 0-raw` |
| Machine translations | `3-TRANSFORMATIONS/Translations/Gemini/<language>/` | 8 texts × 6 languages = 48 files. Not checked by a person. `status: draft` |
| Transliterations | `3-TRANSFORMATIONS/Transliteration/<language>-phonetics/` | 8 texts × 7 languages = 56 files. `status: draft` |
| English translations | – | None. Removed on purpose, see section 5 |
| Commentaries, rails | `1-SOURCES/Commentaries/`, `2-RAILS/` | Not started |

Languages: Spanish (`es`), French (`fr`), Italian (`it`), Russian (`ru`), Vietnamese (`vi`) and Chinese (`zh`, traditional characters). The transliterations also have English (`en`).

## 2. The 20 Tibetan texts

Source: `0-INBOX/raw-data/རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས.pdf`, 112 pages, with a real text layer (no OCR). Titles and order follow its contents page (དཀར་ཆག). "Sections" counts the `##` headings.

| No. | Text | English title | PDF pages | Segments | Sections | Author in the properties |
|---|---|---|---|---|---|---|
| 1 | [གསོལ་འདེབས།](../../../1-SOURCES/Text/01-གསོལ་འདེབས།-bo.md) | Supplication Prayers | 1–4 | 17 | 6 | – |
| 2 | [དཀོན་མཆོག་རྗེས་དྲན་གྱི་མདོ།](../../../1-SOURCES/Text/02-དཀོན་མཆོག་རྗེས་དྲན་གྱི་མདོ།-bo.md) | The Sūtra of the Recollection of the Three Jewels | 4–8 | 18 | – | – |
| 3 | [ཐུབ་བསྟོད།](../../../1-SOURCES/Text/03-ཐུབ་བསྟོད།-bo.md) | Praise of the Buddha | 8–11 | 15 | – | – |
| 4 | [གང་ཚེ་རྐང་གཉིས།](../../../1-SOURCES/Text/04-གང་ཚེ་རྐང་གཉིས།-bo.md) | Praise of the Buddha (Gang tshe rkang gnyis) | 11–13 | 8 | – | – |
| 5 | [བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག](../../../1-SOURCES/Text/05-བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག-bo.md) | Offering Ritual of the Thirty-Five Buddhas | 13–16 | 26 | – | བཀྲ་ཤིས་དཔལ་འབྱོར། |
| 6 | [ལྟུང་བཤགས།](../../../1-SOURCES/Text/06-ལྟུང་བཤགས།-bo.md) | The Bodhisattva's Confession of Downfalls | 16–23 | 35 | – | – |
| 7 | [བསམ་པ་ལྷུན་གྲུབ།](../../../1-SOURCES/Text/07-བསམ་པ་ལྷུན་གྲུབ།-bo.md) | The Prayer That Spontaneously Fulfils All Wishes | 23–29 | 37 | – | – |
| 8 | [བར་ཆད་ལམ་སེལ།](../../../1-SOURCES/Text/08-བར་ཆད་ལམ་སེལ།-bo.md) | The Prayer That Removes All Obstacles from the Path | 29–39 | 71 | – | – |
| 9 | [སྒྲོལ་མ།](../../../1-SOURCES/Text/09-སྒྲོལ་མ།-bo.md) | Praises to Tārā | 39–48 | 51 | – | – |
| 10 | [གདུགས་ཤེར་སེང་གསུམ།](../../../1-SOURCES/Text/10-གདུགས་ཤེར་སེང་གསུམ།-bo.md) | White Parasol, Heart Sūtra and Lion-Faced Ḍākinī | 48–57 | 54 | 4 | – |
| 11 | [བཟང་སྤྱོད་སྨོན་ལམ།](../../../1-SOURCES/Text/11-བཟང་སྤྱོད་སྨོན་ལམ།-bo.md) | The King of Aspiration Prayers: Excellent Conduct | 57–70 | 68 | – | – |
| 12 | [བྱམས་སྨོན།](../../../1-SOURCES/Text/12-བྱམས་སྨོན།-bo.md) | The Aspiration Prayer of Maitreya | 70–75 | 26 | – | – |
| 13 | [ཀུན་བཟང་སྨོན་ལམ།](../../../1-SOURCES/Text/13-ཀུན་བཟང་སྨོན་ལམ།-bo.md) | The Aspiration Prayer of Samantabhadra | 75–81 | 45 | – | – |
| 14 | [མཚོ་རྒྱལ་སྨོན་ལམ་མཧཱ་གུ་རུ།](../../../1-SOURCES/Text/14-མཚོ་རྒྱལ་སྨོན་ལམ་མཧཱ་གུ་རུ།-bo.md) | Yeshe Tsogyal's Aspiration Prayer, Mahā Guru | 81–85 | 23 | – | – |
| 15 | [ཕྱོགས་བཅུ་དུས་བཞི།](../../../1-SOURCES/Text/15-ཕྱོགས་བཅུ་དུས་བཞི།-bo.md) | The Aspiration Prayer of the Ten Directions and Four Times | 85–87 | 16 | – | – |
| 16 | [སྔ་འགྱུར་བསྟན་པ་རྒྱས་པའི་སྨོན་ལམ།](../../../1-SOURCES/Text/16-སྔ་འགྱུར་བསྟན་པ་རྒྱས་པའི་སྨོན་ལམ།-bo.md) | Aspiration Prayer for the Flourishing of the Early Translation Teachings | 88–93 | 31 | – | མི་ཕམ་འཇམ་དབྱངས་རྣམ་རྒྱལ་རྒྱ་མཚོ། |
| 17 | [བཀྲ་ཤིས་པའི་ཚིགས་སུ་བཅད་པ།](../../../1-SOURCES/Text/17-བཀྲ་ཤིས་པའི་ཚིགས་སུ་བཅད་པ།-bo.md) | Verses of Auspiciousness | 93–97 | 22 | – | – |
| 18 | [རྡོ་རྗེ་གདན་གྱི་གསོལ་འདེབས།](../../../1-SOURCES/Text/18-རྡོ་རྗེ་གདན་གྱི་གསོལ་འདེབས།-bo.md) | Supplication of Vajrāsana | 98–100 | 11 | – | རྒྱལ་ཁམས་པ་མངྒ་ལ། |
| 19 | [ཞབས་བརྟན་བསྔོ་སྨོན་གྱི་རིམ་པ།](../../../1-SOURCES/Text/19-ཞབས་བརྟན་བསྔོ་སྨོན་གྱི་རིམ་པ།-bo.md) | Long Life, Dedication and Aspiration Prayers | 100–103 | 19 | 1 | – |
| 20 | [ཐུབ་ཆོག་བྱིན་རླབས་གཏེར་མཛོད།](../../../1-SOURCES/Text/20-ཐུབ་ཆོག་བྱིན་རླབས་གཏེར་མཛོད།-bo.md) | Treasury of Blessings: A Ritual of Buddha Śākyamuni | 104–109 | 46 | – | མི་ཕམ་འཇམ་དབྱངས་རྣམ་རྒྱལ་རྒྱ་མཚོ། |

The words are as printed, except nine misprints corrected on instruction and 66 lines that the book shortens with ༴, now written in full (texts 7, 8 and 16). Both are listed in the intake log: [0-INBOX/temp/tungshak-bumsok/README.md](../tungshak-bumsok/README.md).

## 3. Rules to keep when editing the texts

These were decided by the contributor. Please keep to them.

**Names and IDs**
- File name: number, Tibetan title as on the contents page, then `-bo.md`.
- Every segment ends with an ID such as `^1-5`. `^0-N` is the printed heading and what stands before the recited text. A section heading has `^N-0`.
- The `#` heading is the text's own full title line and keeps its ID `^0-1` (changed 2026-12-27). Texts 1, 4, 10 and 17 have no such line; their heading is the title on the contents page.
- Prayer titles inside texts 1, 10 and 19 are `##` headings.

**Segments**
- A verse of four lines is one segment. Seven lines are split 3 + 4, and eight lines 4 + 4. The Seven-Line Prayer (text 1) has eight lines with its mantra, so it is split 4 + 4 (`^1-1`, `^1-2`).
- A short opening mantra or syllable (`ཨེ་མ་ཧོ༔`, `ཧཱུྃ༔`, `ན་མོ།`) stays on the same line as the first verse line, with a space.
- Prose is divided by meaning.
- If someone has grouped a text by hand, their grouping is kept.

**Shads**
- Verse lines: a space between two shads, `། །`.
- Prose: a single shad. A double shad stays after a closing particle (རྫོགས་ཚིག, such as `པའོ། །` or `གཟུགས་སོ། །`) and in the opening mark `༄༅། །`.
- Closing marks at the end of a text (`།། །།`) and closing words of blessing (such as `མངྒ་ལཾ།།`) stay as they are.
- Tibetan titles and names in the properties end with a shad, except after the letter ག.

**Small print**
- Small letters in the book (yigchung) are marked `<small>…</small>`, judged by print size, not by meaning. One exception: a first line that ends in `ནི།`, such as `༈ ཀུན་ཏུ་བཟང་པོའི་སྨོན་ལམ་ནི།`, is always marked as yigchung, though the book prints it in large letters. This applies to text 17. A heading is not tagged, so the title lines of texts 6, 9, 12 and 13 are not tagged since they became `#` headings.

## 4. Translations and transliterations

They were copied on 2026-12-18 from the vault [24th-Kagyu-monlam-rails](https://github.com/WeBuddhist-Data/24th-Kagyu-monlam-rails). The English transliterations come from its `main` branch. Everything else comes from the branch `gemini-translations-six-languages`, which was not merged at that time. Each file names its source file and commit in `copied_from` and `copied_from_commit`.

| Our text | Title | Kagyu text no. | Translations | Transliterations | Segments with nothing |
|---|---|---|---|---|---|
| 2 | དཀོན་མཆོག་རྗེས་དྲན་གྱི་མདོ། | 04 | 14 of 18 | 14 of 18 | `^0-1`, `^1-14`, `^1-15`, `^1-16` |
| 3 | ཐུབ་བསྟོད། | 22 | 14 of 15 | 14 of 15 | `^0-1` |
| 4 | གང་ཚེ་རྐང་གཉིས། | 22 | 7 of 8 | 7 of 8 | `^1-8` |
| 6 | ལྟུང་བཤགས། | 13 | 32 of 35 | 32 of 35 | `^0-1`, `^1-29`, `^1-30` |
| 10 | གདུགས་ཤེར་སེང་གསུམ། (section 1, Heart Sūtra, only) | 33 | 21 of 23 | 21 of 23 | `^1-3`, `^1-23` |
| 11 | བཟང་སྤྱོད་སྨོན་ལམ། | 35 | 67 of 68 | 66 of 68 | `^0-1`; transliterations also `^1-64` |
| 12 | བྱམས་སྨོན། | 36 | 24 of 26 | 24 of 26 | `^0-1`, `^1-25` |
| 15 | ཕྱོགས་བཅུ་དུས་བཞི། | 45 | 12 of 16 | 11 of 16 | `^0-2`, `^0-3`, `^1-12`, `^1-13`; transliterations also `^0-1` |

**Not found there:** texts 1, 5, 7, 8, 9, 13, 14, 16, 17, 18, 19, 20, and sections 2 to 4 of text 10. Other vaults have not been searched for them. A few single verses of texts 1, 5, 9, 10 and 19 also occur in the Kagyu book, but they were not copied.

**How the files are made**
- The words are unchanged. The lines were only regrouped to follow our segment IDs. Each segment shows our Tibetan first (`![[…#^1-5]]`), then the translation or transliteration with the same ID.
- They follow the Kagyu wording of the Tibetan, so a translation or transliteration may not fit ours exactly. See [wording-differences.md](wording-differences.md).
- Five verses missing from the matching Kagyu text come from another prayer in the same book: text 2 `^1-11` to `^1-13` (Kagyu text 11), and text 6 `^1-32` and `^1-34` (Kagyu text 35).
- Text 6: the Kagyu version has an extra confession section, which was left out. In the translations, `འཆགས་སོ།` of `^1-22` is translated at the end of `^1-21`.

**Who made them**
- Translations: Google Gemini (`gemini-3.1-pro-preview`), guided by the published Kagyu Monlam book where it has the same verse.
- English transliterations: people, from the KIBI Publications book *The Gate of Two Merits* (2026).
- Other transliterations: lines of the printed Kagyu Monlam book where it has them (nearly all of text 11, none of text 10). The rest come from a syllable table and Gemini.

## 5. Copyright: read before publishing

- **English translations:** the 8 human translations from the KIBI book were removed on the contributor's instruction because of copyright. Please do not copy them in again without permission. Older commits of this repository still contain them.
- **English transliterations:** kept on the contributor's decision. The book is marked "All rights reserved" and "Only for free distribution", with the licence CC BY-NC-ND.
- **Other transliterations and the Gemini translations:** many lines are copied from the printed Kagyu Monlam book (transliterations) or follow its wording (translations).
- Permission for any of these has not been confirmed yet.

## 6. What is left to do

1. **Proofread the 20 texts** against the PDF, and change `status` when a reviewer is satisfied.
2. **Fill in the properties.** `source`, `license`, `category_id` and `bdrc_work_id` are empty in all 20 files. `author` is empty in texts 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19; take it from the colophon or another citable source.
3. **Ask for permission** for the material in section 5.
4. **Have the translations and transliterations checked** by someone who reads the language and Tibetan. Only a specialist sets `complete`.
5. **Find or make translations and transliterations** for the texts and sections not found, and an English translation for all 20.
6. **Finish the vault setup.** `README.md`, `4-SYSTEM/CLAUDE.md` and `4-SYSTEM/Guidelines/vault-annex.md` still have template blanks such as `[name of text]`. The annex should also record the Tibetan file names.
7. **Add the track files.** The vault's rules ask for `requirements.md`, `termbase.md` and `audience.md` in each transliteration folder. The Kagyu branch has them for the six non-English ones. The two "About" files still say that no tracks exist.
8. **Add commentaries**, so that the rails can be built. This vault's rules base its own translations on finished rails.

## 7. Practical tips

- **Read first:** `4-SYSTEM/CLAUDE.md` and `4-SYSTEM/Skills/SKILLS-CATALOG.md`.
- **After regrouping a text by hand**, renumber its IDs with the `tibetan-segment` skill. This writes a new file and a list of old and new IDs, and leaves the original alone:

```powershell
python 4-SYSTEM/Skills/tibetan-segment/scripts/segment_tibetan.py renumber "1-SOURCES/Text/<file>.md" --out "0-INBOX/temp/<file>.renumbered.md" --map "0-INBOX/temp/<file>.idmap.tsv"
```

- **If the IDs of text 2, 3, 4, 6, 10, 11, 12 or 15 change**, its 13 translation and transliteration files must be changed too, or they will show the wrong Tibetan.
- **Do not run** `build.py --overwrite-own` in `0-INBOX/temp/tungshak-bumsok/scripts/`. It rebuilds the texts from the PDF and loses later edits made by hand.
- `verify.py` in the same folder compares the texts with the PDF. It now reports "identical: False", because 36 printed shads were removed from the prose of texts 2 and 9 on instruction. Apart from those shads, the texts are unchanged since the last full match.
