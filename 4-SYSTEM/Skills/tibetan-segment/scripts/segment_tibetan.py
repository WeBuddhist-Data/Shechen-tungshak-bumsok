#!/usr/bin/env python3
"""
segment_tibetan.py — segment a Tibetan liturgical text into chantable units.

  stanzas : groups of verse lines, 4 by default, 3 / 5 (rarely 6) when the
            sense, a refrain, a meter change or the run length demands it
  prose   : chanted prose regrouped into ~35-syllable segments that end on a
            clause boundary (shad), never mid-word. 30-40 syllables is a hard
            limit: a shorter segment is produced only when the whole prose run
            between two barriers (heading, rubric, stanza, mantra) is shorter,
            or for a line flagged as a possible rubric
  embeds  : blocks made only of transclusion lines (![[…]]), such as an
            aligned Sanskrit root, are not barriers: each travels with the
            block it stood above and is re-emitted above the segment that
            now holds that block
  rubrics : instructions, notes and colophons (not chanted) as their own
            segments wrapped in <small>…</small>; a short rubric that trails a
            verse or prose line (ལན་གསུམ།) stays on that line, in <small>

Subcommands
  segment <in.md> [--out OUT] [--report TSV] [--map TSV] [--target 35]
          [--min 30] [--max 40] [--auto-small]
  verify  <in.md> <out.md>      no-loss check: same Tibetan character stream
  eval    <gold.md>             re-segment a hand-segmented file's verse and
                                score boundary agreement against it

Standard library only. Python 3.8+.
"""
import argparse
import collections
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TIB = re.compile(r"[ༀ-࿿]")
TIB_LETTER = re.compile(r"[ཀ-ྼ]")
ID_RE = re.compile(r"\s*\^([0-9][\w-]*)\s*$")
SMALL_FULL = re.compile(r"^\s*(?:<span[^>]*>\s*)?<small>(.*?)</small>\s*(?:</span>\s*)?$", re.S)
SPAN_OPEN = re.compile(r"<span[^>]*>")
TAG = re.compile(r"</?(?:small|span)[^>]*>")
# Sanskrit-only signs: a-chung (long vowels), reversed i, ai/au, anusvara/candrabindu, visarga,
# retroflexes, ksa, and the aspirated stops gha/dha/bha/dzha (stacked and subjoined)
SKT = re.compile(r"[ཱྀཾྃཿཻཽཊ-ཎཥཀྵགྷདྷབྷཛྷྒྷྡྷྦྷྫྷྐྵ]")

# ---------------------------------------------------------------- lexicon
# endings that close a sense unit (finite verb, optative, imperative, o-final)
CLOSING_TAILS = (
    "ཤོག", "ཅིག", "ཞིག", "ཤིག", "གསོལ", "འདེབས", "འཚལ", "འཚལ་ལོ", "བཤགས", "འབུལ",
    "བསྔོ", "མཛོད", "རློབས", "སྩོལ", "མཆི", "བགྱི", "བགྱིའོ", "ངོ", "སོ", "འོ", "ལོ",
    "ཏོ", "དོ", "ནོ", "རོ", "ཏེ་གསོལ",
)
# verbal -o endings (ལོ་ སོ་ འོ་ ངོ་ …); NOT nominal པོ་ བོ་ མོ་ (ཆེན་པོ, བཟང་མོ)
O_FINAL = re.compile(r"(?:ལོ|སོ|འོ|ངོ|ཏོ|དོ|ནོ|རོ|གོ)$")
# endings that leave a clause open (connectives, case markers)
OPEN_TAILS = {
    "ཀྱང", "ཡང", "འང", "ནས", "ཏེ", "སྟེ", "དེ", "ཞིང", "ཅིང", "ཤིང", "ལ", "དང", "ནི", "ལས",
    "ཀྱི", "གྱི", "གི", "ཡི", "འི", "ཀྱིས", "གྱིས", "གིས", "ཡིས", "ན", "སུ", "ཏུ", "དུ",
    "རུ", "པས", "བས", "པའི", "བའི", "མའི", "ཕྱིར", "ཅན", "བཞིན", "ཚེ", "ཀྱིས་ནི",
}
STRONG_CONNECT = {"ཏེ", "སྟེ", "དེ", "ནས", "ཞིང", "ཅིང", "ཤིང", "ལ", "ན", "ཀྱང", "ཡང", "པས", "བས"}

# rubric / instruction / colophon cues (Tibetan)
# the quotative "thus": ཞེས / ཅེས, and ཤེས — but not the noun/verb ཤེས "know"
# (ཤེས་རབ wisdom, ཤེས་པ knowledge, ཤེས་བྱ knowable, ཤེས་བཞིན awareness)
QUOT = r"(?:ཞེས|ཅེས|ཤེས(?!་(?:རབ|པ|བྱ|བཞིན|ལྡན|ནས)))"
RUBRIC_TRAIL = re.compile(
    r"^(?:" + QUOT + r"[་\s]?)?(?:ལན|ཚར)་(?:གཅིག|གཉིས|གསུམ|བདུན|བརྒྱ|ཅི་རིགས|ཅི་ནུས|མང)[^།]*།?$"
    r"|^" + QUOT + r"[་\s].{0,40}$"
    r"|^(?:ཅི་ནུས|སོགས|གསུམ|བར)།?$"
)
RUBRIC_LINE = re.compile(
    r"^" + QUOT + r"[་\s]"                          # "thus …" — almost always a rubric
    r"|(?:བཟླ|བཟླས|བརྗོད|བྱའོ|བྱ།|བྱས་ལ|བསྔོ་བར་བྱ|འདོན|གདོན|སྦྱར|ཕུལ།|དབུལ།)"  # do / recite / offer
    r"|(?:ལན|ཚར)་(?:གཅིག|གཉིས|གསུམ|བདུན|བརྒྱ|ཅི་རིགས|ཅི་ནུས|མང)"
)
# colophon formulae: "composed / written / translated by … (final)", "complete", "virtue!"
COLOPHON = re.compile(
    r"(?:(?:མཛད|སྦྱར|བྲིས|བགྱིས|བསྒྱུར|བཀོད|བསྡེབས)་(?:པ|བ)(?:འོ|ས|ར་|་དགེ)|ཞུས་ཏེ་གཏན་ལ་ཕབ|"
    r"གཏན་ལ་ཕབ་པ|ཞུས་དག|རྫོགས་སོ|དགེའོ|སརྦ་མངྒ་ལཾ|མངྒ་ལཾ|ལས་བཏུས|ལས།\s*$|ཞེས་པ་འདི)"
)


# ---------------------------------------------------------------- helpers
def syllables(text):
    t = TAG.sub("", text)
    return len([s for s in re.split(r"[་༌།༎༏༐༑༔\s]+", t) if TIB_LETTER.search(s)])


def syl_list(text):
    t = TAG.sub("", text)
    return [s for s in re.split(r"[་༌།༎༏༐༑༔\s]+", t) if TIB_LETTER.search(s)]


def tail(text, n=1):
    s = syl_list(text)
    return "་".join(s[-n:]) if s else ""


def head(text, n=2):
    s = syl_list(text)
    return "་".join(s[:n]) if s else ""


def is_mantra(text):
    t = TAG.sub("", text)
    letters = TIB_LETTER.findall(t)
    if len(letters) < 4:
        return False
    return len(SKT.findall(t)) / max(1, len(syl_list(t))) >= 0.35


def ending_class(text):
    """closing / open / neutral for the last word of a line or clause."""
    s = syl_list(text)
    if not s:
        return "neutral"
    last, last2 = s[-1], "་".join(s[-2:])
    if last2 in CLOSING_TAILS or last in CLOSING_TAILS or O_FINAL.search(last):
        return "closing"
    if last in OPEN_TAILS or last2 in OPEN_TAILS:
        return "open"
    if last.endswith("འི") or last.endswith("ས") and len(last) <= 3 and last in ("ཀྱིས", "གྱིས", "གིས", "ཡིས"):
        return "open"
    return "neutral"


def strip_id(line):
    m = ID_RE.search(line)
    if m:
        return line[: m.start()].rstrip(), m.group(1)
    return line.rstrip(), None


VERSE_END = re.compile(r"(?:།\s*།|[གཀ]\s*།|༔|།༑|(?<=[ཀ-ྼ])(?<!ཱ)ཿ)\s*$")


def split_trailing_small(text):
    """'body <small>ann</small>' -> (body, ann) ; ann may be ''.
    The space (or none) before <small> is kept at the end of body."""
    m = re.search(r"<small>([^<]*)</small>\s*$", text)
    if m and TIB_LETTER.search(text[: m.start()]):
        return text[: m.start()], m.group(1).strip()
    return text, ""


def split_leading_small(text):
    m = re.match(r"^\s*<small>([^<]*)</small>\s*", text)
    if m and TIB_LETTER.search(text[m.end():]):
        return m.group(1).strip(), text[m.end():]
    return "", text


def split_unmarked_trailing_rubric(text):
    """'… འགྲུབ་པར་ཤོག །ལན་གསུམ།' -> ('… འགྲུབ་པར་ཤོག །', 'ལན་གསུམ།')"""
    m = re.search(r"((?:།\s*།|[གཀ]\s*།|།།)\s*)([^།<>]{2,40}།?)\s*$", text)
    if not m:
        return text, ""
    cand = m.group(2).strip()
    if syllables(cand) <= 8 and RUBRIC_TRAIL.match(cand):
        return text[: m.end(1)], cand
    return text, ""


RUNON_CUT = re.compile(r"(?:།\s*།|[གཀ]\s*།)(?=\s*[ཀ-ྼ<])")


def explode_runon(text):
    """Verse typed as one paragraph ('…ལ། །…མཆི། །…ཀྱིས། །…ཤོག །ལན་གསུམ།') is cut
    back into lines at each shad pair, when the pieces share a meter. Only
    whitespace changes; a short tail that follows the last line stays on it."""
    cuts = [m.end() for m in RUNON_CUT.finditer(text)]
    if len(cuts) < 2:
        return [text]
    bounds = [0] + cuts + [len(text)]
    pieces = [text[a:b] for a, b in zip(bounds, bounds[1:]) if text[a:b].strip()]
    tail_piece = ""
    if pieces and not VERSE_END.search(TAG.sub("", pieces[-1]).strip()) and syllables(pieces[-1]) <= 8:
        tail_piece = pieces.pop()
    meters = [syllables(p) for p in pieces]
    # two pieces are cut only when they share a meter exactly (±1): 'X། །Y། །' typed without a break
    if len(pieces) == 2 and (abs(meters[0] - meters[1]) > 1 or min(meters) < 5 or max(meters) > 21):
        return [text]
    if len(pieces) < 2 or max(meters) - min(meters) > 2 or min(meters) < 5 or max(meters) > 21:
        return [text]
    lines = [p.strip() for p in pieces]
    if tail_piece:
        lines[-1] = lines[-1] + tail_piece.rstrip()
    return lines


# the prose range, as a hard limit; cmd_segment overrides it from the CLI
LIMITS = {"target": 35, "min": 30, "max": 40}

# ---------------------------------------------------------------- parsing
class Unit:
    __slots__ = ("kind", "text", "small", "sep", "old", "block", "flags", "force_break", "chapter", "pre")

    def __init__(self, kind, text, old, block, chapter, small=""):
        self.kind = kind          # verse | prose | mantra | rubric | heading | raw
        self.text = text          # visible text (rubric: without <small>)
        self.small = small        # trailing inline rubric (without tags)
        self.sep = ""             # whitespace the source had before that <small>
        self.old = old            # old block id
        self.block = block        # index of original block
        self.chapter = chapter
        self.flags = []
        self.force_break = bool(small)
        self.pre = []             # transclusion lines that stood above this unit


EMBED_LINE = re.compile(r"^\s*!\[\[[^\]]+\]\]\s*$")
# a mantra opening inside a prose line: …སྔགས་ལ། ཏདྱཐཱ། ག་ཏེ་ག་ཏེ…
MANTRA_START = re.compile(r"(?<=[།\s])\s*(?=(?:ཏདྱཱ?ཐཱ?|ཨོཾ|ཨོྃ)[་།])")


def split_mantra_tail(text):
    """'Tibetan prose + mantra' on one line -> (prose, mantra); else (text, '')."""
    m = MANTRA_START.search(text)
    if not m:
        return text, ""
    pre, man = text[: m.start()], text[m.start():]
    if not pre.strip() or syllables(pre) < 1:
        return text, ""
    return pre, man


SENT_CUT = re.compile(r"(?:[།༔]\s*།?)\s+(?=[ཀ-ྼ])")


def split_long(text):
    """One source line over the maximum is broken — whitespace only — at its
    sentence ends, then at a clause end near the middle of any piece still too
    long, so the optimiser can build in-range segments. Tags and mantras are left whole."""
    if "<" in text:
        return [text]
    def cut(s, rx):
        out, a = [], 0
        for m in rx.finditer(s):
            out.append(s[a:m.end()]); a = m.end()
        out.append(s[a:])
        return [x for x in out if x.strip()]
    res = []
    for piece in cut(text, SENT_CUT):
        while syllables(piece) > LIMITS["max"]:
            n = syllables(piece)
            toks = piece.split("་")
            best = None
            for k in range(len(toks) - 1):
                if not _is_cut_point(toks, k):
                    continue
                left = k + 1
                if left >= 12 and n - left >= 12 and (best is None or abs(left - n / 2) < abs(best[0] - n / 2)):
                    best = (left, len("་".join(toks[:left])) + 1)
            if not best:
                break
            res.append(piece[:best[1]].rstrip()); piece = piece[best[1]:]
        res.append(piece.strip())
    return [r for r in res if r] or [text]


def _join_om(units):
    """A ༀ that the source left at the end of the previous line opens the next
    unit: ༀ་ + ཨཱཿཧཱུྃ་བཛྲ… (a mantra), ༀ། + རྗེ་བཙུན་མ… (a homage). With nothing
    chanted after it in the chapter, it stands as a mantra of its own."""
    out = []
    for i, u in enumerate(units):
        if u.kind != "om":
            out.append(u)
            continue
        nxt = units[i + 1] if i + 1 < len(units) else None
        if nxt and nxt.chapter == u.chapter and nxt.kind in ("mantra", "prose", "verse"):
            sep = "" if nxt.kind == "mantra" and nxt.text.startswith("<") is False else " "
            nxt.text = u.text + sep + nxt.text
            nxt.pre = u.pre + nxt.pre
            nxt.flags.append("om-joined")
            if nxt.kind != "mantra":
                nxt.kind = "mantra" if is_mantra(TAG.sub("", nxt.text)) else nxt.kind
        else:
            u.kind = "mantra"
            out.append(u)
    return out


def attach_embeds(units):
    """Fold embed units (transclusion-only blocks) into the unit that follows
    them, so they do not cut a prose run. An embed before a heading, at a
    chapter change or at the end of the file stays where it is."""
    out, pending = [], []
    for u in units:
        if u.kind == "embed":
            pending.append(u)
            continue
        if pending:
            if u.kind in ("heading", "raw") or u.chapter != pending[0].chapter:
                for e in pending:
                    e.kind = "raw"
                    out.append(e)
            else:
                for e in pending:
                    u.pre.extend(e.text.split("\n"))
            pending = []
        out.append(u)
    for e in pending:
        e.kind = "raw"
        out.append(e)
    return out


def parse(path, auto_small=False):
    raw = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    fm, body = "", raw
    if raw.startswith("---\n"):
        end = raw.find("\n---\n", 4)
        if end != -1:
            fm, body = raw[: end + 5], raw[end + 5:]
    blocks = [b for b in re.split(r"\n[ \t]*\n", body)]
    units = []
    chapter = "1"
    for bi, b in enumerate(blocks):
        lines = [l for l in b.split("\n") if l.strip()]
        if not lines:
            continue
        _, bid = strip_id(lines[-1])
        if bid and "-" in bid:
            chapter = bid.rsplit("-", 1)[0]
        # transclusion-only block (e.g. the aligned Sanskrit) -> embed
        if not lines[0].lstrip().startswith("#") and all(EMBED_LINE.match(l) for l in lines):
            units.append(Unit("embed", "\n".join(l.strip() for l in lines), None, bi, chapter))
            continue
        # heading or non-Tibetan block -> pass through verbatim
        if lines[0].lstrip().startswith("#") or not TIB.search(b):
            u = Unit("heading" if lines[0].lstrip().startswith("#") else "raw", b.strip("\n"), bid, bi, chapter)
            if bid and bid.endswith("-0"):
                chapter = bid[:-2]
            units.append(u)
            continue
        # whole block in one <small> (possibly spanning lines) -> one rubric unit
        joined = "\n".join(strip_id(l)[0] if i == len(lines) - 1 else l for i, l in enumerate(lines))
        if SMALL_FULL.match(joined) and joined.count("<small>") == 1:
            units.append(Unit("rubric", joined, bid, bi, chapter))
            continue
        phys = []
        for li, line in enumerate(lines):
            text = strip_id(line)[0] if li == len(lines) - 1 else line.rstrip()
            om = re.match(r"^(.*?(?:[།༔ཿ]|\S\s))\s*(ༀ[་།]?)\s*$", text)
            if om and TIB_LETTER.search(TAG.sub("", om.group(1))):
                text = om.group(1)
            else:
                om = None
            for piece in explode_runon(text):
                pro, man = split_mantra_tail(piece)
                phys.extend((split_long(pro) if syllables(pro) > LIMITS["max"] else [pro]) + ([man] if man else []))
            if om:
                phys.append("\x00" + om.group(2).strip())
        for text in phys:
            if text.startswith("\x00"):
                units.append(Unit("om", text[1:], bid, bi, chapter))
                continue
            if not TIB.search(text):
                continue
            if SMALL_FULL.match(text):
                units.append(Unit("rubric", text.strip(), bid, bi, chapter))
                continue
            lead, text = split_leading_small(text)
            if lead:
                units.append(Unit("rubric", f"<small>{lead}</small>", bid, bi, chapter))
            body_txt, small = split_trailing_small(text)
            if not small:
                body_txt, small = split_unmarked_trailing_rubric(body_txt)
                if small:
                    flag = "auto-small-trailing"
                else:
                    flag = None
            else:
                flag = None
            plain = TAG.sub("", body_txt).strip()
            n = syllables(plain)
            if "ann-mantra" in body_txt or is_mantra(plain) or MANTRA_START.search(" " + plain):
                kind = "mantra"
            elif VERSE_END.search(plain) and 4 <= n <= 25:
                kind = "verse"
            else:
                kind = "prose"
            u = Unit(kind, body_txt.strip(), bid, bi, chapter, small)
            u.sep = re.search(r"\s*$", body_txt).group() if small else ""
            if flag:
                u.flags.append(flag)
            units.append(u)
    units = attach_embeds(units)
    units = _join_om(units)
    _promote_verse(units)
    _demote_ametrical(units)
    _mark_rubric_candidates(units, auto_small)
    return fm, units


def _promote_verse(units):
    """A line with a single shad inside a verse run, of the run's meter, is verse."""
    for i, u in enumerate(units):
        if u.kind != "prose":
            continue
        n = syllables(u.text)
        nb = [units[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(units)]
        vs = [syllables(x.text) for x in nb if x.kind == "verse"]
        if len(vs) >= 2 and any(abs(n - v) <= 1 for v in vs) and n <= 25 and re.search(r"[།ག]\s*$", u.text):
            prev_v = i > 0 and units[i - 1].kind == "verse"
            next_v = i + 1 < len(units) and units[i + 1].kind == "verse"
            if prev_v or next_v:
                u.kind = "verse"
                u.flags.append("verse-single-shad")


def _demote_ametrical(units):
    """Shad-shad lines without a steady meter are prose lines, not verse:
    e.g. the refuge formula ...སྐྱབས་སུ་མཆིའོ། ། in lines of 12/10/8/9 syllables."""
    i, n = 0, len(units)
    while i < n:
        if units[i].kind != "verse":
            i += 1
            continue
        j = i
        while j < n and units[j].kind == "verse":
            j += 1
        run = units[i:j]
        m = [syllables(u.text) for u in run]
        prose_near = (i > 0 and units[i - 1].kind == "prose") or (j < n and units[j].kind == "prose")
        if len(run) == 1 or (len(run) == 2 and prose_near):
            # a lone '…གྱུར་ཅིག །' between prose sentences is the end of a sentence
            for u in run:
                u.kind = "prose"
                u.flags.append("ametrical")
        elif len(run) <= 6 and max(m) - min(m) >= 3:
            for u in run:
                u.kind = "prose"
                u.flags.append("ametrical")
        elif sum(1 for k in range(len(run))
                 if sum(abs(m[k] - w) <= 1 for w in m[max(0, k - 4):k] + m[k + 1:k + 5]) >= 2) < len(run) / 2:
            # a litany of '…གྱུར་ཅིག །' sentences of 11-30 syllables: most lines have
            # fewer than two neighbours within ±1 syllable, so the run has no meter
            for u in run:
                u.kind = "prose"
                u.flags.append("ametrical")
        else:
            for k, u in enumerate(run):
                win = m[max(0, k - 4):k] + m[k + 1:k + 5]
                if not win:
                    continue
                mode = collections.Counter(win).most_common(1)[0][0]
                if abs(m[k] - mode) >= 4 and all(abs(m[k] - w) >= 3 for w in win):
                    u.kind = "prose"
                    u.flags.append("ametrical")
            # a line demoted on its own between two verse lines would be a prose
            # island under the minimum; it stays in the stanza instead
            for k, u in enumerate(run):
                if ("ametrical" in u.flags and 0 < k < len(run) - 1 and m[k] < LIMITS["min"]
                        and run[k - 1].kind == "verse" and run[k + 1].kind == "verse"):
                    u.kind = "verse"
                    u.flags.remove("ametrical")
        i = j
    # a prose line broken mid-clause ('…བྱང་ཆུབ་ཀྱི་') is finished by the next line,
    # even when that line looks like verse ('ཡན་ལག་བདུན་དང་ལྡན་པར་གྱུར་ཅིག །')
    for k in range(len(units) - 1):
        u, v = units[k], units[k + 1]
        if (u.kind == "prose" and v.kind == "verse" and not u.small and v.chapter == u.chapter
                and syllables(u.text) >= 5
                and re.search(r"[ཀ-ྼ]་?\s*$", TAG.sub("", u.text)) and not re.search(r"[།༔]\s*$", u.text)):
            v.kind = "prose"
            v.flags.append("continues-prose")


# the end-title of a work — "<title> རྫོགས་སོ། །" (also རྫོགས་སྷོ / ཚར་རོ / གྲུབ་བོ) — is a
# colophon, never chanted, even when it is the sūtra's own closing line:
# འཕགས་པ་ཤེས་རབ་ཀྱི་ཕ་རོལ་ཏུ་ཕྱིན་པའི་སྙིང་པོ་རྫོགས་སོ། །
END_TITLE = re.compile(r"(?:རྫོགས་(?:སོ|སྷོ)|ཚར་རོ|གྲུབ་བོ|རྫོགས་པའོ)[།༎\s]*$")


# '…མཐུ་ལས།' 'by the power of …' ends a chanted clause; it is not a source note '<title> ལས།'
POWER_LAS = re.compile(r"(?:མཐུ|སྟོབས|བྱིན་རླབས|བྱིན་བརླབས|ནུས་པ|ནུས་མཐུ|བདེན་པ|དབང|མོས་པ|མཐུ་སྟོབས)(?:འི|ཡི)?[་\s]*(?:ལས|ལ་བརྟེན་ནས)།\s*$")
# a short stand-alone section announcement: ཕན་ཡོན་ནི། 'the benefits:'
ANNOUNCE = re.compile(r"ནི།\s*$")


def _mark_rubric_candidates(units, auto_small):
    for u in units:
        if u.kind in ("prose", "verse") and not u.small:
            t = TAG.sub("", u.text).strip()
            if END_TITLE.search(t) and 3 <= syllables(t) <= 60:
                u.kind = "rubric"
                u.text = f"<small>{u.text}</small>"
                u.flags.append("auto-small-colophon")
                continue
        if u.kind != "prose":
            continue
        t = TAG.sub("", u.text)
        n = syllables(t)
        if n <= 6 and ANNOUNCE.search(t.strip()) and not u.small:
            u.kind = "rubric"
            u.text = f"<small>{u.text}</small>"
            u.flags.append("auto-small-announce")
            continue
        strong = bool(re.match(r"^" + QUOT + r"[་\s]", t)) or (n <= 6 and RUBRIC_TRAIL.match(t.strip()))
        colophon = bool(COLOPHON.search(t)) and n >= 6 and not POWER_LAS.search(t)
        weak = bool(RUBRIC_LINE.search(t))
        if strong or colophon:
            if auto_small:
                u.kind = "rubric"
                u.text = f"<small>{u.text}</small>"
                u.flags.append("auto-small")
            else:
                u.flags.append("suggest-small")
        elif weak:
            u.flags.append("check-rubric")


# ---------------------------------------------------------------- verse
SIZE_COST = {1: 30, 2: 10, 3: 3.0, 4: 0.0, 5: 3.0, 6: 8.0, 7: 16.0, 8: 24.0}


def _tail_key(text, n=3):
    return tail(text, n)


STRONG_CLOSE = re.compile(
    r"(?:ཤོག|ཅིག|ཞིག|ཤིག|གསོལ|འདེབས|རློབས|མཛོད|སྩོལ|འཚལ་ལོ|བཤགས|བསྔོའོ|བགྱིའོ|[ལསངཏདནར]ོ|འོ)\s*[།༔]\s*།?\s*(?:<small>.*)?$")
VOCATIVE = re.compile(r"^(?:ཀྱེ|ཀྱཻ|ཀྱེ་ཀྱེ|ཨེ་མ་ཧོ|ཨེ་མ|ཧཱུྃ|ཧཱུཾ|ཧྲཱིཿ|ཨོཾ་ཨཱཿཧཱུྃ|ཨ་ལ་ལ|བྷོ)[་]?[།༔]")


def _periodic_keys(keys, min_occ=3, max_gap=6):
    """keys that recur at one regular gap of 3-max_gap lines (>= 60% of their gaps)."""
    pos = collections.defaultdict(list)
    for i, k in enumerate(keys):
        if k:
            pos[k].append(i)
    out = set()
    for k, ps in pos.items():
        if len(ps) < min_occ:
            continue
        gaps = [b - a for a, b in zip(ps, ps[1:])]
        g, c = collections.Counter(gaps).most_common(1)[0]
        if 3 <= g <= max_gap and c >= max(1, 0.6 * len(gaps)):
            out.add(k)
    return out


def group_verse(run, all_lines_freq):
    """DP over a run of verse units -> list of segment sizes."""
    n = len(run)
    if n <= 5:
        return [n] if n != 0 else []
    tails3 = [_tail_key(u.text, 3) for u in run]
    heads3 = [head(u.text, 3) for u in run]
    # refrain: a 3-syllable tail that recurs at a regular interval (every 3-6
    # lines) — "…ལ་ཕྱག་འཚལ་ལོ།", "…གསོལ་བ་འདེབས།", "…མཐོལ་ལོ་བཤགས།"
    refrain_keys = _periodic_keys(tails3)
    refrain = [t in refrain_keys and len(syl_list(run[i].text)) > 3 for i, t in enumerate(tails3)]
    # identical whole lines repeated across the file (a chorus)
    norm = [re.sub(r"[\s།༌]", "", TAG.sub("", u.text)) for u in run]
    chorus_keys = _periodic_keys(norm, min_occ=2, max_gap=7)
    chorus = [all_lines_freq[x] >= 2 and x in chorus_keys for x in norm]
    # anaphora: a recurring 3-syllable opening that begins stanzas
    anaphora_keys = _periodic_keys(heads3)
    anaphora = [h in anaphora_keys for h in heads3]
    # a vocative / exclamation opens a new stanza: ཀྱེ། ཀྱཻ། ཨེ་མ་ཧོ། ཧཱུྃ། ཨོཾ་ཨཱཿཧཱུྃ།
    vocative = [bool(VOCATIVE.match(TAG.sub("", u.text).strip())) for u in run]
    meter = [syllables(u.text) for u in run]
    ends = [ending_class(u.text) for u in run]
    # with no refrain or chorus to justify it, a 3- or 5-line stanza must earn
    # its place: uniform texts stay in fours
    # strong closers (optative ཤོག, supplication གསོལ, ཕྱག་འཚལ་ལོ …) mark stanza ends —
    # unless nearly every line ends that way (a litany), when they say nothing
    strong = [bool(STRONG_CLOSE.search(TAG.sub("", u.text))) for u in run]
    def local_w(k):  # judged in a 16-line window, since one poem changes texture
        win = strong[max(0, k - 8):k + 8]
        return 3.5 if sum(win) / len(win) <= 0.45 else 0.5
    w_close = [local_w(k) for k in range(n)]
    patterned = any(refrain) or any(chorus)
    chorus_period = 0
    blk = collections.Counter(u.block for u in run)
    size_cost = dict(SIZE_COST)
    if not patterned:
        size_cost[3] = size_cost[5] = 6.0
    else:
        # a chorus (identical lines) that recurs every g lines sets the stanza length:
        # four lines + a two-line refrain (བླ་མའི་སྐུ་ཚེ་བརྟན་པ་དང༌། … རློབས།) is a 6-line stanza
        gaps = []
        for i in range(n):
            if chorus[i]:   # whole repeated lines only: a shared ཤོག། tail says nothing
                nxt = next((j for j in range(i + 1, min(n, i + 9)) if norm[j] == norm[i]), None)
                if nxt:
                    gaps.append(nxt - i)
        if gaps:
            g, c = collections.Counter(gaps).most_common(1)[0]
            if g in (3, 5, 6, 7) and c >= 0.6 * len(gaps):
                size_cost[g] = 0.0
                size_cost[4] = 2.0
                chorus_period = g

    def end_cost(i):  # segment ends after line i
        c = 0.0
        if chorus_period and i + 1 < n and run[i].block == run[i + 1].block and blk[run[i].block] == chorus_period:
            c += 8.0              # the editor's stanza is exactly one chorus period: keep it whole
        if strong[i]:
            c -= w_close[i]
        elif ends[i] == "closing":
            c -= 2.0
        elif ends[i] == "open":
            c += 3.0
        if refrain[i] or chorus[i]:
            c -= 3.0
        if i + 1 < n:
            if (refrain[i + 1] or chorus[i + 1]) and not (refrain[i] or chorus[i]):
                c += 6.0          # never cut a refrain off the lines it closes
            if (refrain[i] and refrain[i + 1]):
                c += 5.0          # double refrain stays together
            if anaphora[i + 1]:
                c -= 2.0
            if vocative[i + 1]:
                c -= 6.0
            if abs(meter[i] - meter[i + 1]) >= 2:
                c -= 2.5
        return c

    def inner_cost(a, b):  # lines a..b inside one segment
        c = 0.0
        for k in range(a, b):
            if refrain[k] and not refrain[k + 1] and k < b:
                c += 4.0          # a refrain in mid-segment
            if strong[k]:
                c += w_close[k] * 0.6  # a closing line in mid-segment
            if abs(meter[k] - meter[k + 1]) >= 2:
                c += 2.5
            if run[k].force_break:
                c += 50.0
        return c

    INF = float("inf")
    best = [INF] * (n + 1)
    back = [0] * (n + 1)
    best[0] = 0.0
    for j in range(1, n + 1):
        for size in range(1, 9):
            i = j - size
            if i < 0:
                break
            if best[i] == INF:
                continue
            c = best[i] + size_cost[size] + inner_cost(i, j - 1) + (end_cost(j - 1) if j < n else 0)
            if c < best[j]:
                best[j], back[j] = c, size
    sizes, j = [], n
    while j > 0:
        sizes.append(back[j])
        j -= back[j]
    return sizes[::-1]


# ---------------------------------------------------------------- prose
CLAUSE_SPLIT = re.compile(r"(?<=[།༔])\s*(?=[^\s།])")


def clauses_of(text):
    """Split after each shad, keeping the original spacing on each piece,
    so that "".join(pieces) == text."""
    cuts = [m.end() for m in CLAUSE_SPLIT.finditer(text)]
    bounds = [0] + cuts + [len(text)]
    return [text[a:b] for a, b in zip(bounds, bounds[1:]) if text[a:b].strip()]


def boundary_penalty(clause):
    cls = ending_class(clause)
    last = (syl_list(clause) or [""])[-1]
    if cls == "closing":
        return 0.0
    if last in STRONG_CONNECT:
        return 0.8
    if cls == "open":
        return 2.5
    if not re.search(r"[།༔]\s*$", clause):
        return 6.0
    return 1.2


# clause-final converbs and purposive phrases only: a cut after ལ་ / ན་ / པས་
# would break a phrase such as དཀྱིལ་འཁོར་ལ་གནས་པའི ("residing on the disc")
SPLIT_CONVERBS = {"ནས", "ཏེ", "སྟེ", "དེ", "ཞིང", "ཅིང", "ཤིང", "ཀྱང", "ཡང", "དང"}
# multi-syllable clause ends, matched on the syllables that precede the cut
SPLIT_PHRASES = (("དོན", "དུ"), ("ཆེད", "དུ"), ("སླད", "དུ"), ("ཕྱིར",), ("བཟུང", "ནས"),
                 ("བརྟེན", "ནས"), ("ཐོག", "ནས"), ("ཙམ", "ནས"))


# ཏེ / སྟེ inside a fixed phrase is not a converb: གལ་ཏེ = "if", ཅི་སྟེ = "if"
NOT_AFTER = {("གལ", "ཏེ"), ("གལ", "སྟེ"), ("ཅི", "སྟེ"), ("འོན", "ཏེ"), ("ཅི", "ཏེ")}
# a particle that leans on the syllable before it: never cut it off from that word
NOT_BEFORE = {"ཀྱང", "ཡང", "ནི", "ཀྱི", "གྱི", "གི", "ཡི", "འི", "ལ", "ན", "པས", "བས",
              "སྟེ", "ཏེ", "དེ", "ཅིང", "ཞིང", "ཤིང", "རུང", "གམ", "ངམ", "ཏམ", "དམ",
              "ནམ", "རམ", "སམ", "ཞེས", "ཅེས", "ཤེས", "པ", "བ", "ཅན", "ཙམ"}


def _bare(tok):
    return re.sub(r"[།༎༌\s<>/]|<[^>]*>", "", tok)


# monosyllables that pair across དང་ around one shared head — ཕྱི་དང་ནང་གི་བར་ཆད་
# ("outer and inner obstacles") is one phrase, so དང་ there is not a list boundary
TIGHT_PAIR = {"ཕྱི", "ནང", "གསང", "སྟོད", "སྨད", "གོང", "འོག", "ཡར", "མར", "སྔ", "བདེ",
              "སྡུག", "ཆེ", "ཕྲ", "གསོན", "གཤིན", "ཉེ", "རིང", "མཐོ", "དམན", "མཆོག",
              "ཐུན", "སྐྱེ", "འཆི", "བཟང", "ངན", "དཀར", "ནག", "རྒྱས", "བསྡུས"}


def _is_cut_point(toks, k):
    """Is a cut after toks[k] a clause end?"""
    w = _bare(toks[k])
    if k + 1 < len(toks) and _bare(toks[k + 1]) in NOT_BEFORE:
        return False
    if w == "དང" and k > 0 and _bare(toks[k - 1]) in TIGHT_PAIR:
        return False
    if k > 0 and (_bare(toks[k - 1]), w) in NOT_AFTER:
        return False
    if w in SPLIT_CONVERBS:
        return True
    for ph in SPLIT_PHRASES:
        if len(ph) <= k + 1 and all(_bare(toks[k - len(ph) + 1 + i]) == s
                                    for i, s in enumerate(ph)):
            return True
    return False


def split_long_clause(clause, maxs):
    """A shad-less run longer than max: cut after a converb, keeping >= 12
    syllables on each side (6 for a soft cut), so the optimiser can reach the range.
    "".join(pieces) == clause."""
    if syllables(clause) <= maxs:
        return [clause]
    toks = clause.split("་")
    total = len(toks)
    pieces, cur = [], []
    for k, tok in enumerate(toks):
        cur.append(tok)
        if len(cur) >= 12 and total - k - 1 >= 12 and _is_cut_point(toks, k):
            pieces.append("་".join(cur) + "་")
            cur = []
    if cur:
        pieces.append("་".join(cur))
    return [p for p in pieces if p.strip()]


def _agentive_cut(toks, k):
    """Is a cut after toks[k] the end of an agentive subject phrase?"""
    w = _bare(toks[k])
    if w not in AGENTIVE or k == 0:
        return False
    if w in AGENTIVE_BARE and _bare(toks[k - 1]) not in AGENTIVE_AFTER:
        return False
    return not (k + 1 < len(toks) and _bare(toks[k + 1]) in NOT_BEFORE)


def soft_cuts(clause):
    """Converb cut points inside one clause, as pieces, with >= 10 syllables on
    each side. These are a last resort — the range penalty is the only thing
    that should buy one — so each is charged SOFT_CUT in the optimiser."""
    toks = clause.split("་")
    total = len(toks)
    if total < 10:
        return [clause]
    pieces, cur = [], []
    for k, tok in enumerate(toks):
        cur.append(tok)
        if len(cur) >= 5 and total - k - 1 >= 5 and (_is_cut_point(toks, k) or _agentive_cut(toks, k)):
            weak = not _is_cut_point(toks, k)
            pieces.append(("\x01" if weak else "") + "་".join(cur) + "་")
            cur = []
    if cur:
        pieces.append("་".join(cur))
    return [p for p in pieces if p.strip()] or [clause]


# an agentive ("by …") that closes a subject phrase: a weaker boundary than a
# converb, so it is charged more and only bought when the range needs it
# པས / བས carry their own nominaliser (པ/བ + ས), so they always close a phrase
AGENTIVE_NOMINAL = {"པས", "བས"}
# a bare ergative needs a nominaliser or a plural/person word before it, so that
# it ends a subject phrase and is not inside a fixed verb (བསམ་གྱིས་མི་ཁྱབ་པ
# "inconceivable", བྱིན་གྱིས་བརླབས་ "to bless")
AGENTIVE_BARE = {"གིས", "གྱིས", "ཀྱིས", "ཡིས"}
AGENTIVE = AGENTIVE_NOMINAL | AGENTIVE_BARE
AGENTIVE_AFTER = {"པ", "བ", "པོ", "བོ", "མོ", "མ", "རྣམས", "ཅད", "དག", "ཀུན", "ང",
                  "བདག", "ཁོ", "ཁྱོད", "སུ", "ཚོ", "ཉིད"}
SOFT_CUT = 5.0
SOFT_CUT_WEAK = 20.0


def group_prose(items, target, mins, maxs):
    """items: list of (text, unit). Returns list of lists of clause strings + unit indices."""
    clauses = []  # (text, syl, unit_idx, is_block_end, ends_at_shad)
    for ui, (text, unit) in enumerate(items):
        cl = clauses_of(text)
        for ci, c in enumerate(cl):
            for piece in split_long_clause(c, maxs):
                parts = soft_cuts(piece)
                for pi, part in enumerate(parts):
                    weak = part.startswith("\x01")
                    part = part.lstrip("\x01")
                    clauses.append([part, syllables(part), ui, False,
                                    pi == len(parts) - 1, weak])
        if clauses:
            clauses[-1][3] = True
            # an old line break becomes a space — except after a tsheg, where it
            # only wrapped a word-run (…ལ་སོགས་པ་|སངས་རྒྱས…) and leaves nothing
            if not clauses[-1][0][-1:].isspace() and not clauses[-1][0].endswith("་"):
                clauses[-1][0] += " "
    n = len(clauses)
    if n == 0:
        return []
    INF = float("inf")
    best = [INF] * (n + 1)
    back = [0] * (n + 1)
    best[0] = 0.0
    pre = [0]
    for c in clauses:
        pre.append(pre[-1] + c[1])
    # an editor's block that already fits the range is not cut inside: a cut
    # there tends to part members of a parallel (གཟུགས་སྟོང་པ་ཉིད་དེ། | སྟོང་པ་ཉིད་ཀྱང་གཟུགས་སོ།)
    unit_syl = collections.Counter()
    for c in clauses:
        unit_syl[c[2]] += c[1]
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            syl = pre[j] - pre[i]
            if syl > maxs * 2.2 and j - i > 1:
                break
            if best[i] == INF:
                continue
            dev = (syl - target) / 9.0
            c = dev * dev
            # mins..maxs is a hard limit: the penalties dwarf every preference
            # below, so a segment leaves the range only when no cut of the run
            # can keep it inside (a run shorter than mins; one clause > maxs)
            # the range dominates every preference below, however many tsheg
            # cuts an in-range partition needs; and it is quadratic, so a run
            # that cannot be partitioned inside the range spreads the miss over
            # its segments instead of paying for one extreme segment (54 + 29)
            # one flat charge per segment outside the range, so the optimiser
            # first maximises how many segments comply; then severity, steeper
            # above the maximum, since an over-long segment is the one a chanter
            # cannot take in a breath
            if syl > maxs:
                c += 5000 + (syl - maxs) ** 2 * 60
            if syl < mins:
                c += 5000 + (mins - syl) ** 2 * 10
            if j < n:
                c += boundary_penalty(clauses[j - 1][0])
                if not clauses[j - 1][4]:
                    # a cut inside a clause: at a converb, or (dearer) at an agentive
                    c += SOFT_CUT_WEAK if clauses[j - 1][5] else SOFT_CUT
                if clauses[j - 1][3] and syl >= mins:
                    # the editor's own block end: preferred once the segment
                    # is long enough to stand alone, never below the minimum
                    c -= 2.0
                elif not clauses[j - 1][3] and unit_syl[clauses[j - 1][2]] <= maxs:
                    c += 4.0
            c += best[i]
            if c < best[j]:
                best[j], back[j] = c, i
    segs, j = [], n
    while j > 0:
        i = back[j]
        segs.append(clauses[i:j])
        j = i
    return segs[::-1]


# ---------------------------------------------------------------- driver
class Seg:
    def __init__(self, kind, lines, olds, chapter, flags=None, verbatim=False):
        self.kind, self.lines, self.olds, self.chapter = kind, lines, olds, chapter
        self.flags = flags or []
        self.verbatim = verbatim
        self.new = None
        self.pre = []             # transclusion lines rendered above the segment


def _verse_shaped(text):
    inner = TAG.sub("", text).strip()
    return "\n" not in inner and bool(VERSE_END.search(inner)) and 4 <= syllables(inner) <= 25


def build_segments(units, target, mins, maxs):
    freq = collections.Counter(
        re.sub(r"[\s།༌]", "", TAG.sub("", u.text)) for u in units if u.kind == "verse")
    segs = []
    seen = set()

    def take_pre(seg, parts):
        """Give seg the embeds of the units it holds, the first time each
        unit appears; an identical line repeated in the stack is kept once."""
        for p in parts:
            if id(p) in seen:
                continue
            seen.add(id(p))
            for ln in p.pre:
                if ln not in seg.pre:
                    seg.pre.append(ln)
        segs.append(seg)

    i, n = 0, len(units)
    while i < n:
        u = units[i]
        if u.kind in ("heading", "raw"):
            segs.append(Seg(u.kind, [u.text], [u.old], u.chapter, verbatim=True))
            i += 1
            continue
        if u.kind == "rubric":
            # rubric lines in verse form (a colophon in verse, each line in <small>)
            # are grouped like stanzas; everything else is one segment per rubric
            j = i
            while j < n and units[j].kind == "rubric" and units[j].chapter == u.chapter                     and _verse_shaped(units[j].text):
                j += 1
            if j - i >= 3:
                run = units[i:j]
                k = 0
                for s in group_verse(run, freq):
                    part = run[k:k + s]
                    k += s
                    take_pre(Seg("rubric", [p.text for p in part], [p.old for p in part],
                                 u.chapter, ["rubric-verse"]), part)
                i = j
                continue
            m = re.fullmatch(r"<small>([^<\n]*)</small>", u.text.strip())
            if m and syllables(m.group(1)) > maxs * 2:
                # a long note or colophon: cut at sentence ends into ~prose-sized
                # pieces, each its own segment in its own <small>
                for g in group_prose([(m.group(1), u)], target + 10, mins, maxs + 15):
                    piece = "".join(c[0] for c in g).strip()
                    take_pre(Seg("rubric", [f"<small>{piece}</small>"], [u.old], u.chapter,
                                 list(u.flags) + ["rubric-split"]), [u])
                i += 1
                continue
            take_pre(Seg("rubric", [u.text], [u.old], u.chapter, list(u.flags)), [u])
            i += 1
            continue
        if u.kind == "verse":
            j = i
            while j < n and units[j].kind == "verse" and units[j].chapter == u.chapter:
                j += 1
                if units[j - 1].force_break:
                    break
            run = units[i:j]
            sizes = group_verse(run, freq)
            k = 0
            for s in sizes:
                part = run[k:k + s]
                k += s
                lines = []
                for p in part:
                    ln = p.text
                    if p.small:
                        ln = f"{ln}{p.sep}<small>{p.small}</small>"
                    lines.append(ln)
                fl = [f for p in part for f in p.flags]
                if any(STRONG_CLOSE.search(TAG.sub("", p.text)) for p in part[:-1])                         and not STRONG_CLOSE.search(TAG.sub("", part[-1].text)):
                    fl.append("closer-mid-stanza")
                if s in (2, 6, 7, 8) or (s == 1 and len(run) > 1):
                    fl.append(f"stanza-{s}-lines")
                take_pre(Seg("stanza", lines, [p.old for p in part], u.chapter, sorted(set(fl))), part)
            i = j
            continue
        # prose / mantra run: same kind, same chapter, stop after a trailing rubric
        kind = u.kind
        j = i
        while j < n and units[j].kind == kind and units[j].chapter == u.chapter \
                and "suggest-small" not in units[j].flags:
            j += 1
            if units[j - 1].force_break:
                break
        if j == i:  # a suggest-small prose line stands alone
            j = i + 1
        run = units[i:j]
        if kind == "mantra":
            # mantras: keep each original line; split only if very long
            for p in run:
                pieces = [p.text]
                if syllables(p.text) > maxs * 2:
                    pieces = ["".join(c[0] for c in g).strip() for g in group_prose([(p.text, p)], target * 2, mins, maxs * 2)]
                for pi, pc in enumerate(pieces):
                    ln = pc
                    if p.small and pi == len(pieces) - 1:
                        ln = f"{ln}{p.sep}<small>{p.small}</small>"
                    take_pre(Seg("mantra", [ln], [p.old], u.chapter, list(p.flags)), [p])
            i = j
            continue
        run_syl = sum(syllables(p.text) for p in run)
        groups = group_prose([(p.text, p) for p in run], target, mins, maxs)
        for g in groups:
            text = "".join(c[0] for c in g).strip()
            uidx = sorted(set(c[2] for c in g))
            last_unit = run[uidx[-1]]
            ends_unit = g[-1][3]
            if last_unit.small and ends_unit:
                text = f"{text}{last_unit.sep}<small>{last_unit.small}</small>"
            fl = sorted(set(f for x in uidx for f in run[x].flags))
            if not g[-1][4]:
                fl.append("agentive-cut" if g[-1][5] else "tsheg-cut")
            syl = sum(c[1] for c in g)
            if syl > maxs:
                fl.append("long-prose")
            elif syl < mins:
                # the whole run between two barriers is itself under the minimum:
                # rule 17's first exception, not a cut the optimiser could avoid
                fl.append("short-run" if run_syl < mins else "short-prose")
            take_pre(Seg("prose", [text], [run[x].old for x in uidx], u.chapter, fl), [run[x] for x in uidx])
        i = j
    return segs


def assign_ids(segs, fmt_single):
    counters = collections.defaultdict(int)
    for s in segs:
        if s.verbatim:
            continue
        ch = s.chapter or "1"
        counters[ch] += 1
        s.new = str(counters[ch]) if fmt_single else f"{ch}-{counters[ch]}"


def remap_internal_refs(segs, stem):
    """Rewrite same-file references (data-from="<stem>#^OLD", [[#^OLD]]) to the new ids."""
    first = {}
    for s in segs:
        if s.verbatim:
            continue
        for o in s.olds:
            if o and o not in first:
                first[o] = s.new
    base = re.sub(r"-bo$", "", stem)

    def sub(m):
        pre, old = m.group(1), m.group(2)
        return f"{pre}^{first.get(old, old)}"

    pat = re.compile(r"((?:" + re.escape(stem) + "|" + re.escape(base) + r")?#)\^([0-9][\w-]*)")
    for s in segs:
        if s.verbatim:
            continue
        s.lines = [pat.sub(sub, ln) for ln in s.lines]


def render(fm, segs):
    out = [fm.rstrip("\n"), ""] if fm else []
    for s in segs:
        if s.pre:
            out.append("\n".join(s.pre))
            out.append("")
        if s.verbatim:
            out.append(s.lines[0])
        else:
            lines = list(s.lines)
            lines[-1] = f"{lines[-1]} ^{s.new}"
            out.append("\n".join(lines))
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def stream(path):
    raw = open(path, encoding="utf-8").read()
    if raw.startswith("---\n"):
        end = raw.find("\n---\n", 4)
        if end != -1:
            raw = raw[end + 5:]
    raw = re.sub(r"(?m)\s*\^[0-9][\w-]*\s*$", "", raw)
    raw = TAG.sub("", raw)
    return "".join(TIB.findall(raw.replace("༌", "་")))


def cmd_segment(a):
    LIMITS.update(target=a.target, min=a.min, max=a.max)
    fm, units = parse(a.input, a.auto_small)
    fmt_single = bool(re.search(r"verse_id_format:\s*verse\b", fm))
    segs = build_segments(units, a.target, a.min, a.max)
    assign_ids(segs, fmt_single)
    stem = os.path.splitext(os.path.basename(a.input))[0]
    remap_internal_refs(segs, stem)
    out = a.out or os.path.join(os.path.dirname(a.input), f"{stem}.segmented.md")
    open(out, "w", encoding="utf-8", newline="\n").write(render(fm, segs))
    rep = a.report or os.path.splitext(out)[0] + ".segreport.tsv"
    mp = a.map or os.path.splitext(out)[0] + ".idmap.tsv"
    with open(rep, "w", encoding="utf-8", newline="\n") as f:
        f.write("new_id\tkind\tlines\tsyllables\told_ids\tflags\tpreview\n")
        for s in segs:
            if s.verbatim:
                continue
            txt = " / ".join(s.lines)
            f.write(f"{s.new}\t{s.kind}\t{len(s.lines)}\t{syllables(txt)}\t"
                    f"{','.join(sorted(set(o for o in s.olds if o), key=s.olds.index))}\t"
                    f"{','.join(s.flags)}\t{TAG.sub('', txt)[:90]}\n")
    with open(mp, "w", encoding="utf-8", newline="\n") as f:
        f.write("old_id\tnew_ids\n")
        m = collections.OrderedDict()
        for s in segs:
            if s.verbatim:
                continue
            for o in s.olds:
                if o:
                    m.setdefault(o, [])
                    if s.new not in m[o]:
                        m[o].append(s.new)
        for o, ns in m.items():
            f.write(f"{o}\t{','.join(ns)}\n")
    kinds = collections.Counter(s.kind for s in segs if not s.verbatim)
    sizes = collections.Counter(len(s.lines) for s in segs if s.kind == "stanza")
    flags = collections.Counter(fl for s in segs for fl in s.flags)
    ok = stream(a.input) == stream(out)
    print(f"wrote {out}\n      {rep}\n      {mp}")
    print(f"segments: {dict(kinds)}  stanza sizes: {dict(sorted(sizes.items()))}")
    print(f"flags: {dict(flags)}")
    print(f"no-loss check: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 2


def cmd_verify(a):
    s1, s2 = stream(a.input), stream(a.output)
    if s1 == s2:
        print(f"PASS  {len(s1)} Tibetan characters identical")
        return 0
    k = next((i for i in range(min(len(s1), len(s2))) if s1[i] != s2[i]), min(len(s1), len(s2)))
    print(f"FAIL  first difference at char {k}\n  in : …{s1[max(0,k-40):k+40]}\n  out: …{s2[max(0,k-40):k+40]}")
    return 1


def cmd_eval(a):
    """Gold: blocks of verse lines. Flatten, re-segment verse runs, compare boundaries."""
    fm, units = parse(a.input)
    freq = collections.Counter(
        re.sub(r"[\s།༌]", "", TAG.sub("", u.text)) for u in units if u.kind == "verse")
    tp = fp = fn = 0
    exact = total = 0
    i, n = 0, len(units)
    sizes_gold, sizes_pred = collections.Counter(), collections.Counter()
    while i < n:
        if units[i].kind != "verse":
            i += 1
            continue
        j = i
        while j < n and units[j].kind == "verse":
            j += 1
            if units[j - 1].force_break:
                break
        run = units[i:j]
        gold = set(k for k in range(1, len(run)) if run[k].block != run[k - 1].block)
        sizes = group_verse(run, freq)
        pred, acc = set(), 0
        for s in sizes[:-1]:
            acc += s
            pred.add(acc)
        tp += len(gold & pred)
        fp += len(pred - gold)
        fn += len(gold - pred)
        gb = [0] + sorted(gold) + [len(run)]
        pb = [0] + sorted(pred) + [len(run)]
        gs = set(zip(gb, gb[1:]))
        ps = set(zip(pb, pb[1:]))
        exact += len(gs & ps)
        total += len(gs)
        for x, y in gs:
            sizes_gold[y - x] += 1
        for x, y in ps:
            sizes_pred[y - x] += 1
        i = max(j, i + 1)
    p = tp / max(1, tp + fp)
    r = tp / max(1, tp + fn)
    print(f"boundary precision {p:.3f}  recall {r:.3f}  F1 {2*p*r/max(1e-9,p+r):.3f}")
    print(f"stanzas reproduced exactly: {exact}/{total} ({exact/max(1,total):.1%})")
    print(f"gold sizes {dict(sorted(sizes_gold.items()))}\npred sizes {dict(sorted(sizes_pred.items()))}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("segment")
    s.add_argument("input")
    s.add_argument("--out")
    s.add_argument("--report")
    s.add_argument("--map")
    s.add_argument("--target", type=int, default=35)
    s.add_argument("--min", type=int, default=30)
    s.add_argument("--max", type=int, default=40)
    s.add_argument("--auto-small", action="store_true")
    v = sub.add_parser("verify")
    v.add_argument("input")
    v.add_argument("output")
    e = sub.add_parser("eval")
    e.add_argument("input")
    a = ap.parse_args()
    return {"segment": cmd_segment, "verify": cmd_verify, "eval": cmd_eval}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
