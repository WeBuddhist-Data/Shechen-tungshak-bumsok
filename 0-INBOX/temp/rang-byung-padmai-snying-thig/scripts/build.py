"""Writes the ten files to OUT (default: a preview folder given as argument; with --save: 1-SOURCES/Text, new files only)."""
import os, re, sys
from pdfstream import stream, VAULT, HERE, NAME
from layout import T, edit
from shortened import expand, LINES
CP = ["འཁྲུངས་རབས་གསོལ་འདེབས།", "རྣམ་ཐར་གསོལ་འདེབས།", "བརྒྱུད་འདེབས།", "འཕྲིན་ལས་འབྲིང་པོ།", "ཚོགས་བསྡུས།", "བསྐང་བ།", "རྒྱུན་གྱི་གསོལ་འདེབས།", "ན་རཀ་བཤགས་པ།", "མར་མེ་སྨོན་ལམ།", "དམ་ཅན་སྤྱི་གཏོར།"]
EN = ["Prayer to the Succession of Lives", "Prayer to the Life Stories", "Lineage Prayer", "Middle-Length Activity Practice", "Condensed Feast Offering", "Fulfilment Prayer", "Regular Prayer", "Narak Confession", "Lamp Aspiration Prayer", "General Torma Offering to the Oath-Bound Protectors"]
A = "པདྨ་གར་དབང་མདོ་སྔགས་གླིང་པ།"; AU = [A, "", A, A, A, A, A, "", "", ""]
NOTE = {26: "The colophon names no author.", 32: "The colophon says it is put together from a treasure of གུ་རུ་ཆོས་ཀྱི་དབང་ཕྱུག and the Northern Treasures.", 33: "No author is named.",
        34: "The colophons name several authors, so the author field is empty. Level-2 headings: the book's own titles, seven in large type and ten in small print; the general rite before the first of them stands directly under the title."}
def render(x):
    out = []; ch = 1; k = 0; z = x.zero
    for i, blk in enumerate(re.split(r"\n\n+", "".join(chr(0xE000) + q if f and not q.isspace() else q for q, f in x.c).strip())):
        if blk.startswith("## "):
            ch += 1; k = 0; out.append(f"## {ch}. {blk[3:].replace(chr(0xE000), '').strip()} ^{ch}-0"); continue
        L = []
        for l in blk.split("\n"):
            l = re.sub(r"((?:\ue000[^\ue000])(?:\s*\ue000[^\ue000])*)", lambda m: "<small>" + m[1].replace("\ue000", "") + "</small>", l.strip())
            l = re.sub(r"<small>(\s+)", r"\1<small>", l); l = re.sub(r"(\s+)</small>", r"</small>\1", l).strip()
            L.append(re.sub("  +", " ", l))
        if z: z -= 1; idn = f"0-{x.zero - z}"
        else: k += 1; idn = f"{ch}-{k}"
        out.append("\n".join(L) + f" ^{idn}")
    return "\n\n".join(out).replace("ཧྲཱིཿ ། སྣང", "ཧྲཱིཿ །སྣང"), ch
def main():
    save = "--save" in sys.argv; out = os.path.join(VAULT, "1-SOURCES", "Text") if save else sys.argv[1]
    os.makedirs(out, exist_ok=True); src = stream(); pos = 0; files = []
    for n in range(25, 35):
        x = T(n, open(os.path.join(HERE, "..", "draft", f"{n}.txt"), encoding="utf-8").read()); edit(x); body, ch = render(x)
        if n == 34: body, rec = expand(body); assert rec == LINES
        size = len(re.sub(r"\s|## ", "", x.title + x.p())); p0, p1 = src[pos][2], src[pos + size - 1][2]; pos += size; i = n - 25
        fm = f'''---
title: "{CP[i]}"
title_in_english: "{EN[i]}"
author: {'"' + AU[i] + '"' if AU[i] else ''}
language: Tibetan
script: Unicode Tibetan
lang_tag: bo
file_type: root-text
chapters: {ch}
verse_id_format: chapter-verse
collection: "རང་འབྱུང་པདྨའི་སྙིང་ཐིག"
collection_order: "{i + 1}"
source_pages: "{p0}-{p1}"
source_description: "Text layer of 0-INBOX/raw-data/{NAME} (114 pages, made with Pages, 30 December 2026), read with 0-INBOX/temp/rang-byung-padmai-snying-thig/scripts. Words kept as printed, misprints included.{" The 31 lines the book shortens with ༴ are written in full on the contributor's instruction, 31 December 2026." if n == 34 else ''} Small print (yigchung) is marked with small tags from the printed type size. Title from the contents page.{' ' + NOTE[n] if n in NOTE else ''}"
bdrc_work_id:
source:
license:
category_id:
status: 0-raw
---

# {x.title} ^0

'''.replace("author: \n", "author:\n")
        files.append((os.path.join(out, f"{n}-{CP[i]}-bo.md"), fm + body + "\n"))
    assert pos == len(src), (pos, len(src))
    if save: assert not any(os.path.exists(f) for f, _ in files), "a file exists already"
    for f, t in files:
        with open(f, "x" if save else "w", encoding="utf-8", newline="\n") as h: h.write(t)
        print(os.path.basename(f), len(t))
main()
