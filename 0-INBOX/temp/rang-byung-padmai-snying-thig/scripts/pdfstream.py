"""Independent reading of the PDF: parses the page content streams (ActualText, else the font's ToUnicode) with each glyph's size.
stream() -> [(char, is_small, printed_page)], white space left out. Small = type size under 40 (25/26 pt); recited text and headings are 41-45 pt."""
import os, re, sys
import pymupdf
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
NAME = "རང་འབྱུང་པདྨའི་སྙིང་ཐིག.pdf"
PDF = os.path.join(VAULT, "0-INBOX", "raw-data", NAME)
TOK = re.compile(rb"\((?:\\.|[^\\()])*\)|<<|>>|<[0-9A-Fa-f\s]*>|\[|\]|/[^\s/\[\]()<>]+|[^\s/\[\]()<>]+", re.S)
def unesc(s):
    if s[:1] == b"<": return bytes.fromhex(re.sub(rb"\s", b"", s[1:-1]).decode())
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
def stream():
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
    src = []; missing = set()
    for pi in range(3, len(doc)):
        fonts = {f[4]: (f[0], f[3]) for f in doc[pi].get_fonts(full=True)}
        T = TOK.findall(doc[pi].read_contents()); font = None; size = 0; act = None; stack = []
        for i, k in enumerate(T):
            if k == b"Tf": font = fonts[T[i-2][1:].decode()]
            elif k == b"Tm": size = abs(float(T[i-6]))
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
                if "Helvetica" in font[1]: continue
                if act is not None: txt, act = act, ""
                else:
                    j = i - 1; parts = [T[j]]
                    if k == b"TJ":
                        parts = []
                        while T[j] != b"[":
                            j -= 1
                            if T[j][:1] in b"(<": parts.insert(0, T[j])
                    m = cmap(font[0]); codes = [c for p in parts for c in unesc(p)]
                    missing |= {(font[1], c) for c in codes if c not in m and c != 32}
                    txt = "".join(m.get(c, " ") for c in codes)
                src += [(c.replace("༌", "་"), size < 40, pi - 2) for c in txt if not c.isspace()]
    if missing: print("glyph codes without a character:", missing)
    return src
if __name__ == "__main__":
    s = stream(); print(len(s), sum(x[1] for x in s)); print("".join(c for c, _, _ in s[:200]))
