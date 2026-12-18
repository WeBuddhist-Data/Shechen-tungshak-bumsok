"""Read the PDF text layer into one character stream: [char, style, pdf_page]. style: m body, s small (yigchung), R red heading."""
import glob, os, re, sys
try: import pymupdf
except ImportError: sys.exit("pip install pymupdf")
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PDF = os.path.join(VAULT, "0-INBOX", "raw-data", "རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས.pdf")
OUT = os.environ.get("TUNGSHAK_OUT") or os.path.join(VAULT, "1-SOURCES", "Text")

# Misprints corrected on the contributor's instruction, 2026-12-18: (text, block, as printed, corrected)
FIXES = [
    (1, "5-0", "འཆང་གི་འདེབས", "འཆང་གི་གསོལ་འདེབས"),
    (6, "1-1", "དགེ་འདུན་ལ་སྐྱབས་སུ་མཆིས་འོ", "དགེ་འདུན་ལ་སྐྱབས་སུ་མཆིའོ"),
    (6, "1-3", "ཀླུ་དབང་གི་རྒྱལ་པོ་ལ་ཕྱག་འཚར་ལོ", "ཀླུ་དབང་གི་རྒྱལ་པོ་ལ་ཕྱག་འཚལ་ལོ"),
    (7, "1-17", "ཚེ་ཚོམ༴", "ཐེ་ཚོམ༴"),
    (7, "1-19", "ཚེ་ཚོམ༴", "ཐེ་ཚོམ༴"),
    (8, "1-70", "དྲངས་པོ།།", "དྲངས་པའོ།།"),
    (10, "3-3", "སྲུང་དུ་གསོལ༎", "སྲུང་དུ་གསོལ། །"),
    (17, "0-1", "གཅད་པ་", "བཅད་པ་"),
    (20, "1-39", "ལས་གྱི་", "ལས་ཀྱི་"),
]
# Texts whose headings are small print in the book, made headings on the contributor's instruction, 2026-12-18
SMALL_HEADINGS = {1: " The six prayer titles, small print in the book, are set as level-2 headings on the contributor's instruction, 2026-12-18.",
    19: " One prayer title, small print in the book, is set as a level-2 heading on the contributor's instruction, 2026-12-18."}
def source_note(n):
    f = [x for x in FIXES if x[0] == n]
    if not f: return "Words kept as printed, misprints included."
    return "Words kept as printed, except misprints corrected on the contributor's instruction, 2026-12-18 (block: printed > corrected): " + "; ".join(f"{i}: {a} > {b}" for _, i, a, b in f) + "."

def space_shads(txt):
    """In a stanza (two lines or more) joined shads are separated, on the contributor's instruction, 2026-12-18. Small print and the closing marks །། །། and ། །། are left as they are."""
    L = txt.split("\n")
    return txt if len(L) < 2 else "\n".join(l if "<small>" in l or l.endswith("། །།") else re.sub("།(?=།)", "། ", l) for l in L)

# Lines the book shortens with ༴, written in full on the contributor's instruction, 2026-12-18.
# FULL: text -> shortened line -> the full line as printed elsewhere in the same text. SHORT: text -> block -> its shortened lines.
FULL = {
 "7": {
  "ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴": "ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ་གསོལ་བ་འདེབས༔",
  "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴": "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར་བྱིན་གྱིས་རློབས༔",
  "ཡིད་གཉིས་ཐེ་ཚོམ༴": "ཡིད་གཉིས་ཐེ་ཚོམ་མེད་པར་གསོལ་བ་འདེབས༔",
  "ཡིད་གཉིས༴": "ཡིད་གཉིས་ཐེ་ཚོམ་མེད་པར་གསོལ་བ་འདེབས༔",
  "ཡིད་གཉིས་༴": "ཡིད་གཉིས་ཐེ་ཚོམ་མེད་པར་གསོལ་བ་འདེབས༔"
 },
 "8": {
  "ཨོཾ་ཨཱཿཧཱུྃ༴": "ཨོཾ་ཨཱཿཧཱུྃ་བཛྲ་གུ་རུ་པདྨ་སིདྡྷི་ཧཱུྃ༔"
 },
 "16": {
  "མཚོ་སྐྱེས་རྒྱལ་བའི༴": "མཚོ་སྐྱེས་རྒྱལ་བའི་བསྟན་པ་རྒྱས་གྱུར་ཅིག །",
  "མཚོ་སྐྱེས༴": "མཚོ་སྐྱེས་རྒྱལ་བའི་བསྟན་པ་རྒྱས་གྱུར་ཅིག །"
 }
}
SHORT = {"7": {"1-4": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-6": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-8": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-10": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-12": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-13": ["ཡིད་གཉིས་ཐེ་ཚོམ༴"], "1-14": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-15": ["ཡིད་གཉིས་ཐེ་ཚོམ༴"], "1-16": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-17": ["ཡིད་གཉིས་ཐེ་ཚོམ༴"], "1-18": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-19": ["ཡིད་གཉིས་ཐེ་ཚོམ༴"], "1-20": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-21": ["ཡིད་གཉིས་ཐེ་ཚོམ༴"], "1-22": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-23": ["ཡིད་གཉིས༴"], "1-24": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-25": ["ཡིད་གཉིས༴"], "1-26": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-27": ["ཡིད་གཉིས༴"], "1-28": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-29": ["ཡིད་གཉིས༴"], "1-30": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-31": ["ཡིད་གཉིས་༴"], "1-32": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-33": ["ཡིད་གཉིས༴"], "1-34": ["ཨོ་རྒྱན་པདྨ་འབྱུང་གནས་ལ༴", "བསམ་པ་ལྷུན་གྱིས་གྲུབ་པར༴"], "1-36": ["ཡིད་གཉིས་༴"]}, "8": {"1-9": ["ཨོཾ་ཨཱཿཧཱུྃ༴"]}, "16": {"1-4": ["མཚོ་སྐྱེས་རྒྱལ་བའི༴"], "1-5": ["མཚོ་སྐྱེས༴"], "1-6": ["མཚོ་སྐྱེས༴"], "1-7": ["མཚོ་སྐྱེས༴"], "1-8": ["མཚོ་སྐྱེས༴"], "1-9": ["མཚོ་སྐྱེས༴"], "1-10": ["མཚོ་སྐྱེས༴"], "1-11": ["མཚོ་སྐྱེས༴"], "1-12": ["མཚོ་སྐྱེས༴"], "1-13": ["མཚོ་སྐྱེས༴"], "1-14": ["མཚོ་སྐྱེས༴"], "1-15": ["མཚོ་སྐྱེས༴"], "1-16": ["མཚོ་སྐྱེས༴"], "1-17": ["མཚོ་སྐྱེས༴"], "1-18": ["མཚོ་སྐྱེས༴"], "1-19": ["མཚོ་སྐྱེས༴"], "1-20": ["མཚོ་སྐྱེས༴"], "1-21": ["མཚོ་སྐྱེས༴"], "1-22": ["མཚོ་སྐྱེས༴"], "1-23": ["མཚོ་སྐྱེས༴"], "1-24": ["མཚོ་སྐྱེས༴"]}}
def expand_lines(n, block, txt, undo=False):
    L = txt.split("\n"); at = 0
    for s in SHORT.get(str(n), {}).get(block, []):
        a, b = s, FULL[str(n)][s]
        if undo: a, b = space_shads(b), s
        at = L.index(a, at); L[at] = b; at += 1
    return "\n".join(L)
def full_note(n):
    c = sum(map(len, SHORT.get(str(n), {}).values()))
    if not c: return ""
    return f" {c} line{'s' if c > 1 else ''} that the book shortens with ༴ {'are' if c > 1 else 'is'} written in full, in wording the book prints elsewhere in this text, on the contributor's instruction, 2026-12-18."

def shad(name):
    """Tibetan titles and names in the properties end with a shad, but not after the letter ག, on the contributor's instruction, 2026-12-18."""
    return name if not name or name[-1] in "།ག" else name + "།"

def stream(doc):
    S = []
    fl = pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_PRESERVE_LIGATURES
    for pi in range(3, len(doc)):                       # 0-2: cover, blank, contents
        for b in doc[pi].get_text("dict", flags=fl)["blocks"]:
            for l in b.get("lines", []):
                L = []
                for s in l["spans"]:
                    sz = round(s["size"], 1)
                    if sz == 30.0: continue             # page number
                    st = "s" if sz == 25.0 else ("R" if s["color"] else "m")
                    L += [[c, st, pi + 1] for c in s["text"]]
                if not "".join(c[0] for c in L).strip(): continue
                S += L
                last = L[-1][0]
                if last not in " \u00a0་༌":
                    assert last in "།༔༴ཿ", (pi + 1, last)   # no line breaks inside a syllable
                    S.append([" ", L[-1][1], pi + 1])
    out = []
    for c in S:
        ch = {"\u00a0": " ", "\u0f0c": "\u0f0b"}.get(c[0], c[0])
        if ch == "ཿ" and out and out[-1][0] == "ཿ": continue  # doubled by the PDF library, single in print
        if ch == " " and out and out[-1][0] == " ": continue
        out.append([ch, c[1], c[2]])
    return out

def clauses(out):
    t = "".join(c[0] for c in out); sty = [c[1] for c in out]; N = len(t); cuts = {0, N}
    for m in re.finditer(r"[ །༎]*[།༎][ །༎]*|༔[༔ ]*|༴[ །]*", t):
        if t[max(0, m.start() - 1)] != "༅": cuts.add(m.end())
    cuts |= {i for i in range(N) if t[i] in "༈༄"}
    p = sty[0]
    for i in range(N):
        if t[i] in " ་": continue
        if sty[i] != p: cuts.add(i); p = sty[i]
    cs = sorted(cuts); C = []
    for a, b in zip(cs, cs[1:]):
        if not t[a:b].strip():
            if C: C[-1]["b"] = b
            continue
        C.append(dict(a=a, b=b, st=next(sty[i] for i in range(a, b) if t[i] != " "), p=out[a][2]))
    return t, sty, C
