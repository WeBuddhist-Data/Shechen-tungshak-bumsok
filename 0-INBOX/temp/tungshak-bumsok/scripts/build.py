"""Write the 20 texts. Only clause numbers are given here: every Tibetan character is sliced from the PDF stream.
Block spec: 'a-b' one block, a line per clause | '/4' stanzas of 4 | 'p' prose, joined on one line | 'i' a block per clause | 'j' first two clauses on one line | '##' printed section heading"""
import re, sys
from common import *
doc = pymupdf.open(PDF); out = stream(doc); t, sty, C = clauses(out)
assert len(C) == 2230, len(C)
# (short id used in messages only, English gloss, chapter-0 spec, chapter-1 spec, author slice clause or None)
T = [
("01-supplication-prayers", "Supplication Prayers", "", "0## 1-9j 10-13 14 15-18 19 20-23 24 25## 26-31 32 33## 34-37 38## 39-42 43## 44-47 48## 49-52 53-56 57-60", None),
("02-sutra-of-the-recollection-of-the-three-jewels", "The Sūtra of the Recollection of the Three Jewels", "61 62", "63-69p 70-78p 79-84p 85-93p 94-102p 103-109p 110-118p 119-125p 126-132p 133-143p 144-159/4 160-165", None),
("03-praise-of-the-buddha", "Praise of the Buddha", "166", "167-222/4", None),
("04-praise-of-the-buddha-gang-tshe-rkang-gnyis", "Praise of the Buddha (Gang tshe rkang gnyis)", "", "223-250/4 251-252p", None),
("05-offering-ritual-of-the-thirty-five-buddhas", "Offering Ritual of the Thirty-Five Buddhas", "253 254 255-261p", "262 263-267 268 269-270 271-272 273 274-278j 279-290/4 291 292-295 296 297-298 299 300-303 304 305 306 307-310 311 312 313", (312, "བཀྲ")),
("06-bodhisattvas-confession-of-downfalls", "The Bodhisattva's Confession of Downfalls", "314", "315-318 319 320-335/4 336-338 339-341 342-343 344-351/4 352 353 354-356p 357-359p 360-364p 365-367p 368-370p 371-374p 375-378p 379-383p 384-387p 388-389p 390-393p 394-397p 398-400p 401-404 405-408 409 410-413 414-417 418-421 422-425 426-429", None),
("07-sampa-lhundrup", "The Prayer That Spontaneously Fulfils All Wishes", "430", "431-435j 436-438 439-441 442-445 446-448 449-452 453-455 456-459 460-462 463-466 467-469 470-473 474-476 477-480 481-483 484-487 488-490 491-494 495-497 498-501 502-504 505-508 509-511 512-515 516-518 519-522 523-525 526-529 530-532 533-536 537-539 540-543 544-546 547-550 551-553 554-557", None),
("08-barche-lamsel", "The Prayer That Removes All Obstacles from the Path", "558", "559-562 563-566 567-570 571-574 575 576-580 581-584 585-588 589 590-592 593-595 596-599 600-603 604 605-608 609-612 613-615 616-618 619-622 623-626 627 628-630 631-633 634-636 637-640 641-644 645 646-649 650-653 654-658 659-662 663-666 667 668-671 672-675 676-679 680-683 684 685-689 690-692 693-695 696-699 700-703 704 705-708 709-712 713-717 718-721 722-725 726 727-730 731-735 736-739 740-743 744 745-747 748-750 751-754 755-758 759 760-764 765-768 769-772 773 774-777 778-781 782-785 786 787 788", None),
("09-praises-to-tara", "Praises to Tārā", "789", "790-817/4 818 819-821p 822 823 824-827 828-911/4 912-913 914-933/4 934-935 936 937-972/4", None),
("10-white-parasol-heart-sutra-and-lion-faced-dakini", "White Parasol, Heart Sūtra and Lion-Faced Ḍākinī", "", "973## 974-975j 976-977j 978 979-981p 982 983-984p 985-987p 988-989p 990-992p 993-1000p 1001-1009p 1010-1027p 1028-1032p 1033-1040p 1041-1043p 1044 1045-1051p 1052-1053p 1054 1055-1056p 1057-1064p 1065-1073p 1074 1075## 1076-1079p 1080 1081-1086j 1087 1088 1089 1090-1093p 1094 1095-1102/4 1103 1104## 1105-1140/4 1141-1143 1144 1145## 1146-1149 1150 1151 1152-1157j 1158-1161 1162 1163-1166 1167 1168", None),
("11-king-of-aspiration-prayers-noble-excellent-conduct", "The King of Aspiration Prayers: Excellent Conduct", "1169 1170-1171j 1172-1173j 1174", "1175-1426/4 1427", None),
("12-aspiration-prayer-of-maitreya", "The Aspiration Prayer of Maitreya", "1428", "1429-1528/4", None),
("13-aspiration-prayer-of-samantabhadra", "The Aspiration Prayer of Samantabhadra", "1529", "1530-1535 1536-1542 1543-1548 1549-1553 1554-1557 1558-1561 1562-1567 1568-1573 1574-1577 1578-1582 1583-1588 1589-1594 1595-1599 1600-1605 1606-1610 1611-1617 1618-1623 1624-1629 1630-1635 1636-1640 1641-1645 1646-1650 1651-1654 1655-1658 1659-1663 1664-1668 1669-1673 1674-1678 1679-1682 1683 1684-1685p", None),
("14-yeshe-tsogyals-maha-guru-aspiration-prayer", "Yeshe Tsogyal's Aspiration Prayer, Mahā Guru", "1686 1687 1688-1690p", "1691-1734/4 1735-1739 1740-1751/4 1752-1753 1754 1755 1756 1757", None),
("15-aspiration-prayer-of-the-ten-directions-and-four-times", "The Aspiration Prayer of the Ten Directions and Four Times", "1758 1759 1760-1762p", "1763-1766 1767-1768 1769-1772 1773-1777 1778-1782 1783-1798/4 1799-1800 1801-1804 1805 1806", None),
("16-aspiration-prayer-for-the-flourishing-of-the-early-translation-teachings", "Aspiration Prayer for the Flourishing of the Early Translation Teachings", "1807 1808 1809 1810-1812p", "1813-1817j 1818-1913/4 1914 1915 1916", (1916, "མི་ཕམ")),
("17-verses-of-auspiciousness", "Verses of Auspiciousness", "1917", "1918-1920 1921-1992/4 1993 1994", None),
("18-supplication-of-vajrasana", "Supplication of Vajrāsana", "1995", "1996-2031/4 2032", (2032, "རྒྱལ་ཁམས་པ")),
("19-long-life-and-dedication-prayers", "Long Life, Dedication and Aspiration Prayers", "2033 2034-2037 2038-2041 2042-2045", "2046## 2047-2051j 2052-2059/4 2060 2061-2064 2065-2068 2069 2070-2073 2074-2077 2078-2081 2082-2085 2086-2089p 2090-2093 2094 2095-2098", None),
("20-treasury-of-blessings-shakyamuni-ritual", "Treasury of Blessings: A Ritual of Buddha Śākyamuni", "2099 2100", "2101 2102-2105 2106 2107-2110 2111-2112p 2113-2115p 2116-2120j 2121-2132/4 2133-2135p 2136 2137-2140 2141-2142p 2143 2144-2147 2148-2150p 2151-2154 2155 2156-2183/4 2184 2185-2187p 2188-2189p 2190-2191j 2192-2193p 2194-2196p 2197-2199p 2200-2205p 2206 2207-2208p 2209-2211p 2212 2213-2217p 2218-2219p 2220 2221-2225p 2226-2228p 2229", (2221, None)),
]
# titles come from the book's own contents page
toc = []
for l in doc[2].get_text().splitlines():
    m = re.match(r"^(.*?)་{6,}\s*(\d+)\s*$", l)
    if m: toc.append((m[1].replace("༌", "་").strip(), int(m[2])))
assert len(toc) == 20, len(toc)

def tagged(a, b):
    """text[a:b] with <small> round every small run; shads and spaces at a run's edge keep their own printed size"""
    s = ""; i = a
    while b > a and t[b - 1] == " ": b -= 1
    while i < b:
        j = i; small = sty[i] == "s"
        while j < b and ((sty[j] == "s") == small or t[j] == " "): j += 1
        while j < b and t[j - 1] == " ": j -= 1                      # leave spaces outside the tag
        r = t[i:j]
        if small and r.strip():
            lead = len(r) - len(r.lstrip(" ")); r = r[:lead] + "<small>" + r[lead:].rstrip(" ") + "</small>" + " " * (len(r) - len(r.rstrip(" ")))
        s += r; i = max(j, i + 1) if j > i else i + 1
    return s.strip()

def expand(spec):
    for e in spec.split():
        m = re.match(r"^(\d+)(?:-(\d+))?(/4|p|i|j|##)?$", e); a = int(m[1]); b = int(m[2] or a); k = m[3]
        if k == "/4":
            assert (b - a + 1) % 4 == 0, e
            for x in range(a, b + 1, 4): yield x, x + 3, None
        elif k == "i":
            for x in range(a, b + 1): yield x, x, None
        else: yield a, b, k

if __name__ == "__main__":
    nxt = 0; force = "--overwrite-own" in sys.argv; tot = 0
    for n, (slug, en, c0, c1, au) in enumerate(T):
        title, page = toc[n]
        name = f"{n + 1:02}-" + title + "-bo.md"      # file name = title exactly as on the contents page
        path = os.path.join(OUT, name)
        if os.path.exists(path) and not force: sys.exit("already there, not touched: " + path)
        body = []; first = nxt; chapters = 0
        for ch, spec in ((0, c0), (1, c1)):
            k = 0
            for a, b, kind in expand(spec):
                assert a == nxt, (slug, a, nxt); nxt = b + 1        # nothing skipped, nothing twice
                if kind == "##":
                    chapters += 1; ch = chapters; k = 0
                    h = tagged(C[a]["a"], C[a]["b"])
                    if n + 1 in SMALL_HEADINGS: h = re.sub("</?small>", "", h)
                    for fn, fid, old, cor in FIXES:
                        if fn == n + 1 and fid == f"{ch}-0": assert h.count(old) == 1; h = h.replace(old, cor)
                    body.append(f"## {ch}. {h} ^{ch}-0"); continue
                k += 1
                txt = tagged(C[a]["a"], C[b]["b"]) if kind == "p" else "\n".join(tagged(C[x]["a"], C[x]["b"]) for x in range(a, b + 1))
                if kind == "j": txt = txt.replace("\n", " ", 1)
                txt = re.sub(r"(?m)^༈(\n|(?=<small>))", "༈ ", txt)            # the mark opens the line that follows it
                for fn, fid, old, cor in FIXES:
                    if fn == n + 1 and fid == f"{ch}-{k}": assert txt.count(old) == 1; txt = txt.replace(old, cor)
                txt = expand_lines(n + 1, f"{ch}-{k}", txt)
                body.append(f"{space_shads(txt)} ^{ch}-{k}")
        tot += len(body)
        assert C[first]["p"] - 3 == page, (slug, C[first]["p"] - 3, page)      # starts on the page the contents page gives
        author = ""
        if au:
            full = t[C[au[0]]["a"]:C[nxt - 1]["b"]]
            pat = {5: r"བཀྲ་ཤིས་དཔལ་འབྱོར", 16: r"མི་ཕམ་འཇམ་དབྱངས་རྣམ་རྒྱལ་རྒྱ་མཚོ", 18: r"རྒྱལ་ཁམས་པ་མངྒ་ལ", 20: r"མི་ཕམ་འཇམ་དབྱངས་རྣམ་རྒྱལ་རྒྱ་མཚོ"}[n + 1]
            author = re.search(pat, full)[0]
        last = C[nxt - 1]; endp = out[last["b"] - 1][2] - 3
        fm = ["---", f'title: "{shad(title)}"', f'title_in_english: "{en}"', f'author: "{shad(author)}"' if author else "author:", "language: Tibetan", "script: Unicode Tibetan", "lang_tag: bo", "file_type: root-text", f"chapters: {chapters or 1}", "verse_id_format: chapter-verse",
              'collection: "རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས།"', f'collection_order: "{n+1}"', f'source_pages: "{page}-{endp}"' if endp != page else f'source_pages: "{page}"',
              f'source_description: "Text layer of 0-INBOX/raw-data/རྡོར་གདན་ལྟུང་བཤགས་འདོན་བསྒྲིགས.pdf (112 pages, made with Pages, 15 December 2026), read with 0-INBOX/temp/tungshak-bumsok/scripts. {source_note(n + 1)}{full_note(n + 1)} Small print (yigchung) is marked with small tags from the printed type size.{SMALL_HEADINGS.get(n + 1, "")} Title from the contents page."',
              "bdrc_work_id:", "source:", "license:", "category_id:", "status: 0-raw", "---"]
        open(path, "w", encoding="utf-8", newline="\n").write("\n".join(fm) + f"\n\n# {title}\n\n" + "\n\n".join(body) + "\n")
        print(f"{name} p{page}-{endp} blocks {len(body)}")
    assert nxt == len(C), (nxt, len(C)); print("blocks", tot)
    cut = [C[next(expand(c0 + " " + c1))[0]]["a"] for _, _, c0, c1, _ in T] + [len(t)]
    open(os.path.join(HERE, "..", "cleaned.md"), "w", encoding="utf-8", newline="\n").write("\n\n".join(t[a:b].strip() for a, b in zip(cut, cut[1:])) + "\n")
