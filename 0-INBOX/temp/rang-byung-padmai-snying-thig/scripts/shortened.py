"""Lines the book shortens with ༴ in file 34, written in full on the contributor's instruction, 31 December 2026.
The full wording is printed in the same passages. LINES: block -> numbers of its shortened lines."""
FULL = {"གཤེགས༴": "གཤེགས་སུ་གསོལ། །", "ཐུགས༴": "ཐུགས་དམ་བསྐང་། །"}
LINES = {'2-15': [1, 2, 3, 4], '2-16': [1, 2, 3], '6-2': [4], '6-3': [2, 4], '6-4': [2, 4], '6-5': [2, 4], '6-6': [2, 4], '6-7': [2, 4], '6-8': [2, 4], '6-9': [2, 4], '6-10': [2, 4], '6-11': [2, 4], '6-12': [2], '9-2': [4], '9-3': [4], '9-4': [4], '9-5': [4]}
def expand(body):
    """body with block IDs -> (body in full, {block: [line numbers]})"""
    out = []; rec = {}
    for b in body.split("\n\n"):
        i = b[b.rindex("^") + 1:]; L = b.split("\n")
        for k, l in enumerate(L):
            for a, f in FULL.items():
                if a in l: L[k] = l.replace(a, f); rec.setdefault(i, []).append(k + 1)
        out.append("\n".join(L))
    assert "༴" not in "".join(out)
    return "\n\n".join(out), rec
def shorten(i, t):
    """undo, for the comparison with the PDF"""
    L = t.split("\n")
    for k in LINES.get(i, []):
        m = [(a, f) for a, f in FULL.items() if L[k-1].endswith(f)]; assert len(m) == 1, (i, k, L[k-1])
        L[k-1] = L[k-1][:-len(m[0][1])] + m[0][0]
    return "\n".join(L)
