---
name: tibetan-segment
description: >
  Segment a Tibetan liturgical or root text (prayers, aspirations, sādhanas, rituals,
  sūtras for recitation) into chantable segments: verse lines grouped into stanzas of
  4 lines (3, 5 or rarely 6 where a refrain, a meter change or the sense requires it),
  chanted prose regrouped into segments of about 35 syllables (30–40, a hard limit)
  that end on a clause boundary, mantras kept whole, and every instruction, note and colophon (yigchung) set
  apart in <small>…</small> — with short rubrics such as ལན་གསུམ། kept on the line they
  follow. A bundled script does the deterministic pass and proves nothing was lost; the
  model then reviews every flagged segment by meaning, rhyme and rhythm.
  Trigger when asked to "segment this Tibetan text", "split into stanzas", "group the
  verses into fours", "make segments for chanting", "re-segment the prose to ~35
  syllables", "mark the annotations small", "སྡེབ་སྦྱོར་/ཚིགས་བཅད་དུ་དབྱེ", "fix the
  segmentation of the monlam text", or when a text has one line per block and needs
  stanza-level blocks.
profile: rails-vault
---

# tibetan-segment

Produces a segmented copy of a Tibetan text in which every block is one **chantable unit**: a stanza (normally four lines), one prose segment of about thirty syllables, one mantra, or one rubric in `<small>`. It exists because the vault's sources arrive segmented by whatever the intake happened to use — one ebook line per block in the Kagyu Monlam files (median 13 syllables of prose, verse split line by line), whole paragraphs per block in the Taklung files (prose blocks of 60–300 syllables), mechanical fours that cut refrains off the lines they close in some Liturgy files. Correct output keeps every character of the source (verified mechanically), puts each stanza boundary where the sense, the refrain and the meter put it, never cuts a prose segment mid-word or mid-phrase, and never leaves an instruction or colophon looking like chanted text.

The rules below were learned from the hand-segmented files in the Kagyu Monlam, Taklung Monlam Chenmo, Liturgy and Bodhicaryāvatāra vaults. The bundled script reproduces the editors' stanza boundaries with F1 0.95–0.98 on uniform texts (King of Aspirations, Mañjuśrī-nāma-saṃgīti, Maitreya praise, the Way of the Bodhisattva aspiration) and 0.86–0.91 on mixed ritual texts; the model's review closes the rest.

---

## Inputs

| Input | Description | Required |
|---|---|---|
| **Source file** | A Tibetan markdown text: frontmatter, `#` headings, blocks separated by blank lines, a block ID `^…` at the end of each block. Raw text with no IDs also works (IDs are then created). Usually `1-SOURCES/Text/<collection>/<file>-bo.md`. | yes |
| **Prose target** | Syllables per prose segment. Default 35, hard range 30–40 (`--target`, `--min`, `--max`). Change only if the person asks. | no |
| **Auto-small** | Whether high-confidence rubric lines that the source left unmarked are wrapped in `<small>` automatically (`--auto-small`) or only suggested. Default: suggest, decide in review. | no |

If the source has no Tibetan text, or is a commentary (long expository prose with embedded root-verse citations), stop: commentaries go to `commentary-pipeline`.

## Output

All written to `0-INBOX/temp/` — never over the source:

| File | Content |
|---|---|
| `0-INBOX/temp/<stem>.segmented.md` | The segmented text, same frontmatter, headings unchanged, new block IDs |
| `0-INBOX/temp/<stem>.segreport.tsv` | One row per segment: new ID, kind, lines, syllables, old IDs, flags, preview |
| `0-INBOX/temp/<stem>.idmap.tsv` | `old_id → new_id(s)` for every old block — needed by every file that transcludes the source |

Replacing the file in `1-SOURCES/` is a **separate, human-confirmed step** (see Procedure step 8): block IDs are citations, and the translations in `1-SOURCES/Translations/` are block-aligned to the old IDs.

---

## Output file format

```markdown
---
(frontmatter carried over unchanged)
---

# ༈སྐྱབས་འགྲོ་སེམས་བསྐྱེད། ^0

བདག་ལ་སྡང་བར་བྱེད་པའི་དགྲ། གནོད་པར་བྱེད་པའི་བགེགས། ཐར་པ་དང་ཐམས་ཅད་མཁྱེན་པའི་བར་དུ་གཅོད་པར་བྱེད་པ་ཐམས་ཅད་ཀྱིས་གཙོ་བྱས་པའི། ^1-1

<span class="ann-repeat" data-from="02-01-refuge-and-bodhichitta#^1-1"><small>ཞེས་ལན་གསུམ་དང༌།</small></span> ^1-3

<small>སྤྱོད་འཇུག་ལས།</small> ^1-10

བྱང་ཆུབ་སྙིང་པོར་མཆིས་ཀྱི་བར། །
སངས་རྒྱས་རྣམས་ལ་སྐྱབས་སུ་མཆི། །
ཆོས་དང་བྱང་ཆུབ་སེམས་དཔའ་ཡི། །
ཚོགས་ལའང་དེ་བཞིན་སྐྱབས་སུ་མཆི། ། ^1-11

སངས་རྒྱས་ཆོས་དང་ཚོགས་ཀྱི་མཆོག་རྣམས་ལ། །
བྱང་ཆུབ་བར་དུ་བདག་ནི་སྐྱབས་སུ་མཆི། །
བདག་གིས་སྦྱིན་སོགས་བགྱིས་པའི་བསོད་ནམས་ཀྱིས། །
འགྲོ་ཕན་ཕྱིར་སངས་རྒྱས་འགྲུབ་པར་ཤོག །<small>ལན་གསུམ།</small> ^1-12

ཨོཾ་ཨ་མྲྀ་ཏེ་ཧཱུྃ་ཕཊ། <small>གསུམ་གྱིས་བསངས།</small> ^1-13
```

Shape rules:

- **Stanza** — its lines on consecutive lines, the block ID on the last line only.
- **Prose** — one line per segment.
- **Rubric** — `<small>…</small>` alone in its block; an existing `<span class="ann-…">` wrapper is kept.
- **Inline rubric** — a short instruction after a verse or prose line stays on that line in `<small>`, with exactly the spacing the source had before it.
- **IDs** — `^chapter-n` renumbered from 1 within each chapter (`^n` when the frontmatter says `verse_id_format: verse`); headings and their `-0` IDs are untouched. A same-file reference such as `data-from="<stem>#^1-6"` is rewritten to the new ID.

---

## Rules

### A. Integrity

1. **No loss, no addition.** The Tibetan character stream of the output (markup, IDs and whitespace removed) must equal the source's. `segment_tibetan.py verify` proves it; a FAIL is never accepted or worked around.
2. **Never fix wording.** Spelling, OCR damage and punctuation are `format-commentary` / `clean-raw-text` work. Only whitespace, line breaks, `<small>` tags and IDs may change.
3. **Never write into `1-SOURCES/`** without the person's explicit confirmation of the exact file (the vault's protected-source rule).

### B. Kinds of text

4. A **verse line** ends in a shad pair (`། །`, `།།`), `ག །` / `ཀ །`, or `༔`, has 4–25 syllables, and shares a meter (syllable count ±1) with its neighbours. A line ending in a single shad inside a verse run, in the run's meter, is verse too (`…དོན་དུ་བདག།`).
5. Shad-pair lines **without a steady meter** are prose lines: the refuge formula `…སྐྱབས་སུ་མཆིའོ། །` in lines of 12/10/8/9 syllables, or a lone `…གྱུར་ཅིག །` between prose sentences.
6. A **mantra** (dense Sanskrit marks: ཱ ྀ ཾ ྃ ཿ ཊ ཎ ཥ ཀྵ གྷ དྷ བྷ, or `class="ann-mantra"`, or opening with `ཏདྱཐཱ` / `ཨོཾ`) is its own segment, never merged with Tibetan prose, cut only at a shad and only when longer than twice the prose maximum. A mantra written on the same line as a Tibetan lead-in (`…སྔགས་ལ། ཏདྱཐཱ། ག་ཏེ་ག་ཏེ…`) is split from it: the lead-in joins the prose before it, the mantra stands alone.
7. A **rubric** is anything not chanted: instructions (`ཞེས་ལན་གསུམ།`, `ཅི་ནུས་བཟླ།`, `…བྱའོ།`, `…ཕུལ།`), section announcements (`སེམས་བསྐྱེད་ནི།`, `བྱིན་གྱིས་བརླབ་པ་ནི།`), source notes (`སྤྱོད་འཇུག་ལས།`), and colophons (`…མཛད་པའོ།`, `…སྦྱར་བ་དགེའོ།`, `…རྫོགས་སོ།`, `སརྦ་མངྒ་ལཾ།`). Every rubric is wrapped in `<small>`.
   **The end-title of a work is a colophon**, even when it is the sūtra's or dhāraṇī's own closing line and even though it is printed like text: `འཕགས་པ་ཤེས་རབ་ཀྱི་ཕ་རོལ་ཏུ་ཕྱིན་པའི་སྙིང་པོ་རྫོགས་སོ། །` ("This completes the Heart Sūtra") is `<small>`, never chanted. Any line `<title> རྫོགས་སོ། །` (also `རྫོགས་སྷོ`, `ཚར་རོ`, `གྲུབ་བོ`, `རྫོགས་པའོ`) gets this treatment; the script wraps it automatically and flags it `auto-small-colophon`. Wrap the corresponding line of each block-aligned translation in `<small>` too.
8. **Vocatives and exclamations** — `ཨེ་མ་ཧོ།` `ཀྱེ།` `ཀྱཻ།` `ཧཱུྃ།` `ན་མོ་གུ་རུ།` — standing alone are a prose segment of their own. Written at the head of a verse line, they open a new stanza.

### C. Stanzas

9. **Four lines is the default.** In a run of uniform meter with no refrain, keep fours; any 3- or 5-line stanza must be justified by rules 10–14.
10. **A refrain closes its stanza.** A tail recurring at a regular interval — `…ལ་ཕྱག་འཚལ་ལོ།`, `…ལ་གསོལ་བ་འདེབས།`, `…མཐོལ་ལོ་བཤགས།`, `…འགྲུབ་པར་ཤོག` — is the **last** line of its stanza, even when that makes the stanza 3 or 5 lines (Taklung: 5-line `…གསོལ་བ་འདེབས།` stanzas; Sukhavati: 3-line homage stanzas). Never leave a refrain as the first line of the next stanza. This is the most common error in mechanically segmented files.
11. **A double refrain stays together**: `བླ་མ་དེ་ལ་གསོལ་བ་འདེབས། / རྗེ་ཡི་བྱིན་གྱིས་བརླབ་ཏུ་གསོལ།` closes a 6-line stanza. A **chorus** — identical whole lines recurring every 3, 5, 6 or 7 lines — sets the stanza length: four lines plus `བླ་མའི་སྐུ་ཚེ་བརྟན་པ་དང༌། / བསྟན་པ་རྒྱས་པར་བྱིན་གྱིས་རློབས།` is a 6-line stanza; five lines plus `ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ་གསོལ་བ་འདེབས༔ / བསམ་པ་ལྷུན་གྱིས་འགྲུབ་པར་བྱིན་གྱིས་རློབས༔` is a 7-line stanza, kept whole when the editor's block is exactly that long. A shared `…ཤོག` tail is not a chorus, and an 8-line period (Ratana Sutta) stays 4+4.
12. **A stanza ends on a closing line**: optative `ཤོག` `ཅིག`, supplication `གསོལ` `འདེབས` `རློབས` `མཛོད` `སྩོལ`, a finite verb with -o (`…ལོ།` `…སོ།` `…འོ།` `…ངོ།` `…བགྱིའོ།`). It never ends on an open line: converbs and case endings `…ཏེ།` `…ནས།` `…ཞིང་།` `…ཅིང་།` `…ཀྱང་།` `…ལ།` `…དང་།` `…པའི།` `…གིས།` `…ན།`. In a litany where nearly every line ends in `ཤོག`, line endings say nothing — fall back to fours.
13. **Meter changes are boundaries.** A switch between 7-, 9- and 11-syllable lines starts a new stanza.
14. **Anaphora opens stanzas.** A recurring opening (`འཇིག་རྟེན་ཁམས་འདི་དཔག་མེད་ན།`, `ཡེ་ཤེས་མཁའ་འགྲོ་…མཁའ་ལ་ཤར།`) marks the first line of each stanza.
15. **No 1- or 2-line stanzas** except an indivisible closing couplet (`བྱང་ཆུབ་སེམས་དཔའ་གང་ན་སུ་ཞུགས་པ། / དེ་དག་ཀུན་གྱི་སྨོན་ལམ་འགྲུབ་པར་ཤོག`) or a run that is only that long. A remainder is spread out as 3+3 or 5, never left as an orphan.
16. **Verse run together as one paragraph** (`…ལ། །…མཆི། །…ཀྱིས། །…ཤོག །ལན་གསུམ།`) is cut back into lines at each shad pair when the pieces share a meter — two pieces only when their meter matches within one syllable (`…རབ་སྟེར། །སྡིག་པ་…ཞི་བ། །`). A line ending in visarga `ཿ` (a slip for `༔` in terma verse) is a verse line.
16a. **Litany lines are not islands.** In a litany of `…གྱུར་ཅིག །` lines, a line of odd length between two verse lines stays in its stanza rather than becoming a prose segment under 18 syllables; a run in which most lines have no neighbour within one syllable has no meter and is prose throughout.
16b. **A stray `ༀ` at a line end opens what follows.** `…སྐྱབས་སུ་མཆི༔ ༀ་` + `ཨཱཿཧཱུྃ་བཛྲ་…` → the ༀ joins the mantra (or the homage) that follows it (flag `om-joined`).

### D. Prose

17. **Chanted prose: about 35 syllables per segment, never fewer than 30 nor more than 40** (a syllable is one tsheg unit, so བཀྲ་ཤིས་ = 2). The range is a **hard limit**, not a preference: being a "complete sentence", a parallel member or one of the editor's own blocks is **not** a reason to leave a segment at 20 or 25 syllables — it is merged with its neighbour. Segments end at a shad, preferring in this order: a sentence end (`…ཐོབ་པར་བྱ།` `…མཆིའོ།` `…གྱུར་ཅིག`), a clause-final converb (`…ཏེ།` `…ནས།` `…ཞིང་།` `…ཅིང་།`), any other shad.

    **Cutting inside a clause.** Where no arrangement of shad boundaries reaches the range, cut at a tsheg — but only after one of these, with at least 5 syllables on each side:
    - a clause-final converb `ནས་ ཏེ་ སྟེ་ ཞིང་ ཅིང་ ཤིང་ ཀྱང་ ཡང་`,
    - a purposive phrase `དོན་དུ་ ཆེད་དུ་ སླད་དུ་ ཕྱིར་ ལ་བརྟེན་ནས་ ནས་བཟུང་`,
    - the coordinator `དང་` between members of a series that the source wrote without a shad (rule 19's boundary, in its shad-less form) — but **not** between two monosyllables that share one head: `ཕྱི་དང་ནང་གི་བར་ཆད་` ("outer and inner obstacles") is a single phrase, as are `བདེ་དང་སྡུག་`, `གསོན་དང་གཤིན་`, `བཟང་དང་ངན་`,
    - an **agentive** ending a subject phrase — `…བས་ …པས་` always, and a bare ergative `…ཀྱིས་ …གྱིས་ …གིས་` only after a nominaliser or a plural/person word (`རྣམས་ཀྱིས་`, `ཐམས་ཅད་ཀྱིས་`, `བདག་གིས་`). This is a weaker boundary than a converb, so it costs the optimiser more and is bought only when the range needs it, and it is flagged `agentive-cut` separately. It must never fall inside a fixed verb phrase — `བསམ་གྱིས་|མི་ཁྱབ་པ་` ("inconceivable") and `བྱིན་གྱིས་|བརླབས་` ("to bless") are wrong, which is what the nominaliser condition rules out.

    Never after `ལ་`, `ན་`, or a genitive `ཀྱི་ གྱི་ འི་` (`…དཀྱིལ་འཁོར་ལ་|གནས་པའི…` would break "residing on the disc"), and never cut a leaning particle off the word it follows (`…ཐོབ་ནས་|ཀྱང་…`: cut after `ཀྱང་`, not before it). A shad cut always wins over a tsheg cut; the tsheg cut exists to bring a segment into the range, not to balance it more neatly. Every segment that ends on one is flagged `tsheg-cut` / `agentive-cut` and read aloud in review.

    **When the range cannot be met.** Two cases, and no others:
    - **The run is too short.** A prose run between two barriers (heading, rubric, stanza, mantra) totalling under 30 syllables is one segment of its own length. It is never merged across a barrier.
    - **No partition of the run fits.** A run's total decides this before any cutting: a run of 41–59 syllables can be neither one segment (over 40) nor two (under 30 each), and one of 81–89 neither two nor three. The same happens when the clause lengths give no boundary at the needed place. In such a run the optimiser **first maximises how many of its segments comply**, then keeps the miss small, and it treats going over the maximum as worse than falling under it — an over-long segment is the one a chanter cannot take in a breath, while a short one is merely inelegant. So a run of 51 that can be cut 35 + 16 is cut there, not 29 + 22: one compliant segment beats two near misses.

    The second case is the only reason a segment of 2 or more clauses may sit outside the range, so **before leaving one outside, check that no other partition of its whole run works** — the script's optimiser does this exhaustively, and a hand edit must not undo it. A segment outside 30–40 is flagged `short-prose` / `long-prose` (a whole run under 30: `short-run`), is checked in review, and is named in the report to the person with which case it falls under.
17a. **A line broken mid-clause continues.** A prose line ending on a bare tsheg (`…བྱང་ཆུབ་ཀྱི་`) is finished by the next line, even when that line looks like verse (`ཡན་ལག་བདུན་དང་ལྡན་པར་གྱུར་ཅིག །`): flag `continues-prose`. A source line over 40 syllables is broken (whitespace only) at its sentence ends and then at a clause end, so the optimiser can still build in-range segments.
17b. **`…མཐུ་ལས།` is chanted.** "By the power of …" (`མཐུ་ / སྟོབས་ / བྱིན་རླབས་ / བདེན་པ་ / ནུས་པ་ …ལས།`) closes a chanted clause; it is never a source note `<title> ལས།`. A stand-alone announcement of up to 6 syllables ending `ནི།` (`ཕན་ཡོན་ནི།`) is a rubric (flag `auto-small-announce`).
18. **Every prose segment is independent.** Prose is never merged into a stanza, a rubric or a mantra, and never across a heading.
19. **Parallel members stay parallel.** A series such as the three refuges, the four immeasurables, or `བདེ་བ་དང་ལྡན། / སྡུག་བསྔལ་དང་བྲལ།` is cut between members, not inside one. Where the source writes the series without a shad, the boundary is the tsheg after `དང་`.
20. **Respect the editor's sentence blocks — inside the range.** Where the source already separates sentences of 30–40 syllables (Taklung), keep those boundaries; such a block is not cut inside, because the cut tends to part the members of a parallel (`གཟུགས་སྟོང་པ་ཉིད་དེ། | སྟོང་པ་ཉིད་ཀྱང་གཟུགས་སོ།`). A block under 30 syllables (Kagyu ebook lines) is always merged with its neighbours, and one over 40 is always cut.
21. **Transclusions are not barriers.** A block made only of transclusion lines — the aligned Sanskrit root `![[…-sa#^…]]` above each Tibetan block — never stops a prose run. Each such line travels with the block it stood above and is printed above the segment that now holds that block; when several merge, their lines stack in order, and a line repeated inside one stack is kept once. Every distinct transclusion target of the source must still be in the output.

### E. Rubrics

22. **Short trailing rubric → stays inline**: `…འགྲུབ་པར་ཤོག །<small>ལན་གསུམ།</small>`, `ཨོཾ་ཨ་མྲྀ་ཏེ་ཧཱུྃ་ཕཊ། <small>གསུམ་གྱིས་བསངས།</small>`. An unmarked one (`ལན་གསུམ།`, `ཚར་གསུམ།`, `ཞེས་…`, `ཅི་ནུས།`, up to ~8 syllables after the final shad of a line) is wrapped in `<small>` and closes its segment.
23. **Any other rubric → its own segment** in `<small>`, never inside a chanted segment. A long note or colophon (over ~90 syllables) is cut at sentence ends into pieces of about 40, each in its own `<small>`.
24. **Rubrics in verse form** (a colophon of `<small>` lines ending `། །`) are grouped into stanzas by the same rules as chanted verse.
25. **Prose that is clearly not chanted but unmarked** — opens with `ཞེས་`/`ཅེས་`, or is a colophon formula — is flagged `suggest-small`. The model decides; when in doubt, ask the person rather than shrink chanted text.

---

## Procedure

1. **Pre-flight.**
   a. Confirm the source exists and contains Tibetan. Open its frontmatter: note `verse_id_format` and whether it carries `protected: true`.
   b. Search `1-SOURCES/Translations/` and `2-RAILS/` for files that transclude the source (`grep -rl "<stem>#^"`). List them for the person: they will need the ID map.

2. **Run the deterministic pass.**
   ```bash
   python 4-SYSTEM/Skills/tibetan-segment/scripts/segment_tibetan.py segment "<source>" \
       --out "0-INBOX/temp/<stem>.segmented.md"
   ```
   Add `--target N`, `--min`, `--max` or `--auto-small` only if the person asked. The script prints the segment counts, the stanza-size histogram, the flag counts and `no-loss check: PASS|FAIL`. On FAIL, stop and report the first difference (`verify` prints it); do not hand-edit around it.

3. **Read the report.** Open `<stem>.segreport.tsv`. Every row with a flag must be reviewed in step 4. Also scan for stanza sizes other than 4 and prose rows outside 30–40 syllables.

4. **Review each flagged segment by meaning.** Read it in the segmented file with its neighbours and decide:

   | Flag | What to check | Typical fix |
   |---|---|---|
   | `closer-mid-stanza` | A `ཤོག`/`ཕྱག་འཚལ་ལོ`/`གསོལ` line sits inside a stanza whose last line is open | Move the boundary so the closing line ends its stanza (rule 10/12) — re-balance the neighbours as 3/4/5 |
   | `stanza-2-lines`, `stanza-6-lines`, `stanza-1-lines` | Is it an indivisible couplet / double refrain (rules 11, 15)? | Otherwise merge or re-split with a neighbour |
   | `long-prose`, `short-prose`, `short-run` | Prose outside 30–40 (`short-run`: the whole run between two barriers is shorter than 30) | Re-cut or merge with a neighbour until it is inside the range (rule 17). Leave it outside only in the cases rule 17 lists, and name each one in the report |
   | `suggest-small`, `check-rubric` | Is the line chanted or an instruction / colophon? | Wrap in `<small>` if not chanted (rule 7); otherwise leave |
   | `auto-small-trailing` | Was the trailing text really an instruction? | Unwrap if it is part of the chanted line |
   | `tsheg-cut`, `agentive-cut` | The segment ends inside a clause — at a converb, `དང་` or a purposive phrase; `agentive-cut`: at `…པས་ / …རྣམས་ཀྱིས་` (rule 17) | Read it aloud: the break must fall where a chanter would breathe, and never inside a fixed phrase |
   | `om-joined` / `continues-prose` / `auto-small-announce` | Rules 16b / 17a / 17b applied | Check the join or the small reads right |
   | `auto-small-colophon` | An end-title `…རྫོགས་སོ། །` wrapped as a colophon (rule 7) | Keep it small; unwrap only if the line is not a work's end-title |
   | `ametrical` | Shad-pair lines treated as prose | Confirm they are prose; if they are a real stanza of irregular meter, regroup |
   | `verse-single-shad` | A single-shad line pulled into verse | Confirm it is a verse line |
   | `rubric-split`, `rubric-verse` | Long note cut / verse colophon grouped | Confirm the cuts fall at sentence ends |

   Also read the whole file once, top to bottom, as a chanter would: each stanza must read as one complete thought ending on its closing word; each prose segment must be breathable in one phrase.

   Edit only `0-INBOX/temp/<stem>.segmented.md`, moving line breaks, blank lines, `<small>` tags and IDs. After moving boundaries, renumber the IDs in order (`^c-1, ^c-2, …`) and update `<stem>.idmap.tsv` for the old IDs involved.

5. **Verify no loss after review.**
   ```bash
   python 4-SYSTEM/Skills/tibetan-segment/scripts/segment_tibetan.py verify "<source>" "0-INBOX/temp/<stem>.segmented.md"
   ```
   Must print `PASS`.

6. **Optional calibration.** When working on a text family the script has not seen, run `eval` on any hand-segmented file of that family to see how closely the script matches its editors:
   ```bash
   python 4-SYSTEM/Skills/tibetan-segment/scripts/segment_tibetan.py eval "<hand-segmented file>"
   ```

7. **Report to the person**: counts by kind, stanza-size histogram, the segments you changed in review and why (one line each), anything you were unsure of (especially chanted-or-rubric decisions), the verify result, and the list of files from step 1b that transclude the source.

8. **Promotion (only on explicit confirmation).** Replacing `1-SOURCES/...` with the segmented file changes its block IDs. Ask the person first, naming the file. After they approve: copy the file over the source, then hand the ID map to whoever re-aligns the dependent translations (`translation-alignment-check`), and — if the text is published on the library — to `segment-mapping` / `segment-id-remap`. Do not re-align translations inside this skill.

---

## Completion check

- [ ] Output written to `0-INBOX/temp/<stem>.segmented.md`, `.segreport.tsv` and `.idmap.tsv`; the source file is untouched
- [ ] `verify` prints `PASS` after the review edits
- [ ] Every flagged row in the report was reviewed and either fixed or consciously kept
- [ ] No refrain line (`…ཕྱག་འཚལ་ལོ།`, `…གསོལ་བ་འདེབས།`, `…ཤོག`) begins a stanza whose previous stanza it closes
- [ ] No stanza ends on an open line (`…ཏེ།` `…ནས།` `…ཞིང་།` `…ལ།` `…དང་།` `…པའི།`) unless the text gives no alternative, and each such case is in the report to the person
- [ ] Stanzas of other than 4 lines are each justified by a refrain, a meter change, a closing line or an indivisible couplet
- [ ] Every prose segment ends at a shad or a permitted tsheg cut, is independent, and is 30–40 syllables; each exception is one of the two cases rule 17 allows and is named in the report
- [ ] Every distinct transclusion target of the source is still in the output, above the segment that holds its block
- [ ] Every instruction, note and colophon is in `<small>`; short trailing rubrics (ལན་གསུམ།) stay on their line
- [ ] Block IDs run in order within each chapter; headings and `-0` IDs unchanged; same-file `data-from` references point at the new IDs
- [ ] The person has the list of dependent files and the ID map; nothing in `1-SOURCES/` was replaced without their explicit confirmation
