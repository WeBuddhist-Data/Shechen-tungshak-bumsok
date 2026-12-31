"""Compares files 25-34 with the PDF (every character and its size) and checks IDs, tags and layout. Argument: folder (default 1-SOURCES/Text)."""
import glob, os, re, sys
from pdfstream import stream, VAULT
from shortened import shorten, LINES
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(VAULT, "1-SOURCES", "Text")
F = [f for n in range(25, 35) for f in glob.glob(os.path.join(D, f"{n}-*-bo.md"))]
src = stream(); got = []; bad = []; look = []; tot = 0
syl = lambda t: len([x for x in re.split(r"[་།༔\s]+", re.sub(r"<small>.*?</small>|[༈༄༅]", "", t)) if x])
for f in F:
    n = os.path.basename(f)[:2]; s = open(f, encoding="utf-8").read(); body = s.split("---\n", 2)[2].strip()
    if re.search("[\u00a0\u0f0c\r\ue000-\uf8ff]", s) or "\n\n\n" in s or re.search(r"[ \t]$", body, re.M): bad.append((n, "stray character"))
    ch, k = 1, 0; seen0 = 0; ns = 0
    for b in re.split(r"\n\n", body):
        m = re.search(r" \^(\S+)$", b)
        if not m or b.count("^") != 1: bad.append((n, "id", b[:40])); continue
        t = b[:m.start()]; i = m[1]; small = False
        if n == "34":
            if "༴" in t: bad.append((n, "still shortened", i))
            t = shorten(i, t)
        if t.startswith("# "): ok = i == "0"; t = t[2:]
        elif t.startswith("## "):
            ch += 1; k = 0; h = re.match(r"## (\d+)\. ", t); ok = i == f"{ch}-0" and int(h[1]) == ch; t = t[h.end():]; small = None
        elif i.startswith("0-"): seen0 += 1; ok = i == f"0-{seen0}" and ch == 1 and k == 0
        else: k += 1; ok = i == f"{ch}-{k}"
        if not ok: bad.append((n, "id order", i))
        ns += 1
        if t.count("<small>") != t.count("</small>") or "<small></small>" in t: bad.append((n, "tags", i))
        for l in t.split("\n"):
            if l.count("<small>") != l.count("</small>"): bad.append((n, "tag over lines", i))
        for x in re.split(r"(</?small>)", t):
            if x == "<small>": small = True
            elif x == "</small>": small = False
            else: got += [(q, small, n + " " + i) for q in x if not q.isspace()]
        L = t.split("\n"); c = [syl(l) for l in L if not l.startswith("<small>")]
        if len(L) > 1 and len(set(c)) > 1: look.append(f"{n} {i} uneven {c}")
        if len(L) == 1 and syl(re.sub("</?small>", "", t)) > 100: look.append(f"{n} {i} long {syl(re.sub('</?small>', '', t))}")
        if len(L) > 1 and not small and re.search(r"(?:^|་)(དང་|ནས|ཞིང་|ཅིང་|ཤིང་|ལ|ན|ཏེ|སྟེ|ཡིས|ཀྱིས|གིས|གྱིས)[།༔ ]*$", re.sub("<small>.*?</small>", "", L[-1])): look.append(f"{n} {i} open end")
    tot += ns; print(n, "segments and headings", ns, "| sections", ch)
a = "".join(c for c, _, _ in src); b = "".join(c for c, _, _ in got)
print("files", len(F), "| blocks", tot, "| characters PDF", len(a), "files", len(b), "| identical:", a == b)
if a == b:
    d = [i for i in range(len(a)) if got[i][1] is not None and src[i][1] != got[i][1]]
    print("small characters PDF", sum(x[1] for x in src), "| differing outside headings:", len(d), [(got[i][2], a[i-8:i+8]) for i in d[:20]])
else:
    i = next(i for i in range(min(len(a), len(b))) if a[i] != b[i]); print("first difference", got[i][2], a[i-15:i+15], "|", b[i-15:i+15])
print("problems:", bad or "none"); print("lines written in full, shortened with ༴ in the PDF:", sum(map(len, LINES.values())), "| in the PDF:", a.count("༴"))
if "--look" in sys.argv: print("\n".join(look))
