"""Tibetan syllable -> sound (onset, vowel, coda), by spelling rules written for this vault.
Uses no published phonetics. Central Tibetan reading; tones are not written."""
import re
BASE = dict(zip("ཀཁགངཅཆཇཉཏཐདནཔཕབམཙཚཛཝཞཟའཡརལཤསཧཨ",
    "k k g ng ch ch j ny t t d n p p b m ts ts dz w zh z - y r l sh s h -".split()))
BASE["-"] = ""
SUB = {"ྐ":"ཀ","ྑ":"ཁ","ྒ":"ག","ྔ":"ང","ྕ":"ཅ","ྖ":"ཆ","ྗ":"ཇ","ྙ":"ཉ","ྟ":"ཏ","ྠ":"ཐ","ྡ":"ད","ྣ":"ན","ྤ":"པ","ྥ":"ཕ","ྦ":"བ","ྨ":"མ","ྩ":"ཙ","ྪ":"ཚ","ྫ":"ཛ","ླ":"ལ","ྷ":"ཧ"}
VOW = {"ི":"i","ུ":"u","ེ":"e","ོ":"o"}
PREF = {"ག":"ཅཉཏདནཙཞཟཡཤས","ད":"ཀགངཔབམ","བ":"ཀགཅཏདཙཞཟཤསཇཉཛརལངན","མ":"ཁགངཆཇཉཐདནཚཛ","འ":"ཁགཆཇཐདཕབཚཛ"}
# Sanskrit names, read syllable by syllable as the Tibetan spells them
SPECIAL = {"ལུམྦི":["lum","bi"],"ཤཱཀྱའི":["sha","kye"],"ནཻ":["nai"],"རཉྫ":["ran","dza"],"ནའི":["ne"],"དྷ":["dha"],"ཎཱ":["na"],"ཏའི":["te"]}
ENDING = {"བ","བའི","བར","བས","བོ","བོའི","བོར","བོས"}
def parse(s, start=False):
    """start: first syllable of a line (then བ is read b, not w)."""
    if s in ENDING and not start and s != "བོར": w = True
    else: w = False
    m = re.match(r"^([ཀ-ཬ])?([ཀ-ཬ][ྍ-ྼ]*)([ིེོུ]?)([ཀ-ཬ]?)(ས|ད)?((?:འ[ིོུ]ས?)?)$", s)
    best = None
    L = re.match(r"^([ཀ-ཬ]*?)([ཀ-ཬ][ྍ-ྼ]+|[ཀ-ཬ](?=[ིེོུ])|)([ིེོུ]?)([ཀ-ཬ]*?)((?:འ[ིོུ]ས?)?)$", s)
    if not L: raise ValueError("cannot read " + s)
    pre, root, v, post, tail = L.groups()
    if not root:                                   # no vowel sign and no stack: find the root letter
        c = pre + post
        if len(c) == 1: pre, root, post = "", c, ""
        elif len(c) == 2:
            pre, root, post = ("", c[0], c[1]) if not (c[1] == "འ") else (c[0], c[1], "")
            if tail and c[0] in PREF and c[1] in PREF[c[0]]: pre, root, post = c[0], c[1], ""
        elif len(c) == 3:
            if c[2] in "འ": pre, root, post = c[0], c[1], ""
            elif c[2] == "ས" and c[1] in "གངབམ" and not (c[0] in PREF and c[1] in PREF[c[0]]): pre, root, post = "", c[0], c[1:]
            else: pre, root, post = c[0], c[1], c[2]
        elif len(c) == 4: pre, root, post = c[0], c[1], c[2:]
        else: raise ValueError("cannot read " + s)
    if len(pre) > 1 or (pre and root[0] not in PREF.get(pre, "")): raise ValueError("prefix? " + s)
    st = [root[0]] + [SUB.get(x, x) for x in root[1:]]
    ya, ra = "ྱ" in st, "ྲ" in st; st = [x for x in st if x not in "ྱྲྭ"]
    lh = st == ["ལ", "ཧ"]
    la = len(st) > 1 and st[-1] == "ལ" and not (st[0] in "རསལ" and False)
    b = st[-1]; on = BASE[b]; 
    if on == "-": on = ""
    if lh: on = "lh"
    elif la: on = "d" if st[0] == "ཟ" else "l"
    elif ra: on = {"ཀ":"tr","ཁ":"tr","ཏ":"tr","ཐ":"tr","པ":"tr","ཕ":"tr","ག":"dr","ད":"dr","བ":"dr","ས":"s","ཧ":"hr","མ":"m","ཤ":"sh"}[b]
    elif ya: on = {"ཀ":"ky","ཁ":"ky","ག":"gy","པ":"ch","ཕ":"ch","བ":"j","མ":"ny"}[b]
    if pre == "ད" and b == "བ" and not ra: on = "y" if ya else ("w" if v != "ུ" else "")
    if w: on = "w"
    vow = VOW.get(v, "a"); f = post[:1]; coda = {"ག":"k","ང":"ng","ན":"n","བ":"p","མ":"m","ར":"r","ལ":"l"}.get(f, "")
    if f in ("ད","ན","ལ","ས") or tail[1:2] == "ི": vow = {"a":"e","o":"ö","u":"ü"}.get(vow, vow)
    out = [(on, vow, coda)]
    if tail[1:2] == "ུ": out.append(("", "ü" if tail.endswith("ས") else "u", ""))
    if tail[1:2] == "ོ": out.append(("", "o", ""))
    return out
def latin(s, start=False):
    if s in SPECIAL: L = SPECIAL[s]
    else: L = ["".join(x) for x in parse(s, start)]
    return [x[:-1] + "é" if x.endswith("e") else x for x in L]
def syllables(line): return [x for x in re.split(r"[\s་༌།༎༔༄༅༈༑]+", re.sub(r"</?small>", "", line)) if x]
def words(line):
    o = []
    for i, s in enumerate(syllables(line)): o += latin(s, i == 0)
    return o
