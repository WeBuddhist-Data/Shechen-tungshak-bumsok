"""Independent check. Does not use the PDF library's text extraction: parses the page content streams itself
(ActualText = what was typed, else the font's ToUnicode), with each glyph's size, and compares with the 20 files."""
import collections, glob
from common import *
TOK = re.compile(rb"\((?:\\.|[^\\()])*\)|<<|>>|<[0-9A-Fa-f\s]*>|\[|\]|/[^\s/\[\]()<>]+|[^\s/\[\]()<>]+", re.S)
def unesc(s):
    s = s[1:-1]; o = bytearray(); i = 0
    while i < len(s):
        if s[i] == 92:
            m = re.match(rb"[0-7]{1,3}", s[i+1:i+4])
            if m: o.append(int(m[0], 8) & 255); i += 1 + len(m[0]); continue
            n = s[i+1:i+2]
            if n in (b"n", b"r", b"t", b"b", b"f"): o.append({b"n":10,b"r":13,b"t":9,b"b":8,b"f":12}[n])
            elif n != b"\n": o += n
            i += 2; continue
        o.append(s[i]); i += 1
    return bytes(o)
doc = pymupdf.open(PDF); cm = {}
def cmap(x):
    if x not in cm:
        m = {}; k = doc.xref_get_key(x, "ToUnicode")
        s = doc.xref_stream(int(k[1].split()[0])).decode("latin1") if k[0] == "xref" else ""
        for blk in re.findall(r"beginbfchar(.*?)endbfchar", s, re.S):
            for a, b in re.findall(r"<(\w+)>\s*<(\w+)>", blk): m[int(a, 16)] = bytes.fromhex(b).decode("utf-16-be")
        for blk in re.findall(r"beginbfrange(.*?)endbfrange", s, re.S):
            for a, b, c in re.findall(r"<(\w+)>\s*<(\w+)>\s*<(\w+)>", blk):
                u = bytes.fromhex(c).decode("utf-16-be")
                for q in range(int(a, 16), int(b, 16) + 1): m[q] = u[:-1] + chr(ord(u[-1]) + q - int(a, 16))
        cm[x] = m
    return cm[x]
src = []                                                    # (char, is_small)
for pi in range(3, len(doc)):
    fonts = {f[4]: (f[0], f[3]) for f in doc[pi].get_fonts(full=True)}
    T = TOK.findall(doc[pi].read_contents()); font = None; size = 0; act = None; stack = []
    for i, k in enumerate(T):
        if k == b"Tf": font = fonts[T[i-2][1:].decode()]
        elif k == b"Tm": size = float(T[i-6])
        elif k == b"BDC":
            a = None
            for j in range(i-1, max(0, i-8), -1):
                if T[j] == b"/ActualText": a = unesc(T[j+1])[2:].decode("utf-16-be"); break
                if T[j] in (b"BDC", b"EMC"): break
            stack.append(a); act = a if a is not None else act
        elif k == b"BMC": stack.append(None)
        elif k == b"EMC":
            if stack.pop() is not None: act = None
        elif k in (b"Tj", b"TJ"):
            if "Helvetica" in font[1]: continue             # page number
            if act is not None: txt, act = act, ""          # once per ActualText span
            else:
                j = i - 1; parts = [T[j]]
                if k == b"TJ":
                    parts = []
                    while T[j] != b"[":
                        j -= 1
                        if T[j][:1] == b"(": parts.insert(0, T[j])
                m = cmap(font[0]); codes = [c for p in parts for c in unesc(p)]
                assert all(c in m or c == 32 for c in codes), (pi + 1, codes)      # only the space has no mapping
                txt = "".join(m.get(c, " ") for c in codes)
            src += [(c.replace("༌", "་"), size == 25.0) for c in txt if not c.isspace()]
got = []; problems = []; nsmall = 0; blocks = 0; fixed = 0
files = sorted(glob.glob(os.path.join(OUT, "[0-9][0-9]-*-bo.md")))
for f in files:
    s = open(f, encoding="utf-8").read(); body = s.split("---\n", 2)[2]; name = os.path.basename(f)
    if any(x in s for x in "\u00a0\u0f0c\r"): problems.append(name + ": stray character")
    lines = body.strip().split("\n"); assert lines[0].startswith("# "); body = "\n".join(lines[1:]).strip()
    last = {}; ch = None
    for b in re.split(r"\n\n+", body):
        m = re.search(r" \^(\d+)-(\d+)$", b)
        if not m: problems.append(f"{name}: no id: {b[:40]}"); continue
        blocks += 1; c, k = int(m[1]), int(m[2]); h = b.startswith("## ")
        if h:
            if k != 0 or c != last.get("ch", 0) + 1: problems.append(f"{name}: heading id {m[0]}")
            last["ch"] = c; last[c] = 0
        elif k != last.get(c, 0) + 1: problems.append(f"{name}: id order {m[0]}")
        else: last[c] = k
        b = re.sub(r"^## \d+\. ", "", b[:m.start()])
        if space_shads(b) != b: problems.append(f"{name}: joined shads in stanza {m[0]}")
        if not h: b = expand_lines(int(name[:2]), f"{c}-{k}", b, undo=True)      # back to the shortened lines of the book
        if "༴" in b and not SHORT.get(str(int(name[:2])), {}).get(f"{c}-{k}"): problems.append(f"{name}: shortened line {m[0]}")
        for fn, fid, old, cor in FIXES:                     # undo each recorded correction, then compare with the PDF
            if fn == int(name[:2]) and fid == f"{c}-{k}":
                if b.count(cor) != 1: problems.append(f"{name}: correction missing {m[0]}")
                b = b.replace(cor, old); fixed += 1
        if b.count("<small>") != b.count("</small>"): problems.append(f"{name}: tags {m[0]}")
        small = h and int(name[:2]) in SMALL_HEADINGS          # title printed small, now a heading
        for x in re.split(r"(</?small>)", b):
            if x == "<small>": small = True; nsmall += 1
            elif x == "</small>": small = False
            else: got += [(q, small) for q in x if not q.isspace()]
a = "".join(c for c, _ in src); b = "".join(c for c, _ in got)
print("files", len(files), "| blocks", blocks, "| small tags", nsmall, "| recorded corrections", fixed)
print("characters  PDF", len(a), "files", len(b), "| identical:", a == b)
if a == b:
    d = [i for i in range(len(a)) if src[i][1] != got[i][1]]
    print("small-letter characters  PDF", sum(x for _, x in src), "files", sum(x for _, x in got), "| differing:", len(d), collections.Counter(a[i] for i in d))
    for i in d: 
        if a[i] not in "།་༔": print(i, a[i-10:i+10])
else:
    i = next(i for i in range(min(len(a), len(b))) if a[i] != b[i]); print("first difference", i, a[i-15:i+15], "|", b[i-15:i+15])
toc = [(m[1].replace("༌", "་").strip(), m[2]) for m in (re.match(r"^(.*?)[་༌]{6,}\s*(\d+)\s*$", l) for l in doc[2].get_text().splitlines()) if m]
for n, (f, (ti, pg)) in enumerate(zip(files, toc), 1):      # file name, title, heading and page = contents page
    s = open(f, encoding="utf-8").read()
    if not (os.path.basename(f) == f"{n:02}-{ti}-bo.md" and f'\ntitle: "{shad(ti)}"\n' in s and f"\n# {ti}\n" in s and f'\nsource_pages: "{pg}-' in s): problems.append(f"{n:02}: differs from the contents page")
for f in files:
    for l in open(f, encoding="utf-8").read().split("\n---\n")[0].split("\n"):
        if re.match(r'(title|author|collection): ".*([^།ག]|ག།)"$', l): problems.append(os.path.basename(f)[:2] + ": final shad: " + l)
print("contents page entries", len(toc))
print("problems:", problems or "none")
