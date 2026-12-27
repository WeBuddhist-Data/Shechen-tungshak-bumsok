#!/usr/bin/env python3
"""Make each text's own full title line (^0-1) its # heading, in place of the short contents-page title.
The line keeps its ID, so links to it still work. Texts 01, 04, 10 and 17 have no full title line and are skipped.
Run from the vault root. Everything is checked before any file is written."""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
SKIP = {'01', '04', '10', '17'}
norm = lambda s: ''.join(re.sub(r'</?small>', '', s).split())
out = []
for f in sorted(Path('1-SOURCES/Text').glob('*-bo.md')):
    if f.name[:2] in SKIP: continue
    with open(f, encoding='utf-8', newline='') as h: s = h.read()
    m = re.search(r'^# (?P<short>[^\r\n^]+?)(?P<nl>\r?\n)\s*?\r?\n(?P<full>[^\r\n]+?) \^0-1[ \t]*(?=\r?\n)', s, re.M)
    assert m, f.name
    full = re.sub(r'</?small>', '', m['full']).strip()
    new = s[:m.start()] + f'# {full} ^0-1' + s[m.end():]
    assert norm(new) == norm(s.replace(f"# {m['short']}{m['nl']}", '# ', 1)), f.name
    ids = lambda x: re.findall(r' \^(\d[\d-]*)\s*$', x, re.M)
    assert ids(new) == ids(s) and len(set(ids(new))) == len(ids(new)), f.name
    out.append((f, new, full))
assert len(out) == 17, len(out)
for f, new, full in out:
    with open(f, 'w', encoding='utf-8', newline='') as h: h.write(new)
    print(f.name[:2], full)
