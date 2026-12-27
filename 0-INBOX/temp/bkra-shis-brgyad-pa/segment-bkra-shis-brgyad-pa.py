#!/usr/bin/env python3
"""Split text 21 into verse lines and segments with block IDs. Run from the vault root.
Stops if the file in 1-SOURCES/Text/ is no longer the unsegmented text. Only whitespace and IDs change."""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
TITLE = 'འཕགས་པ་བཀྲ་ཤིས་བརྒྱད་པ།'
F = Path(f'1-SOURCES/Text/21-{TITLE}-bo.md')
clean = Path('0-INBOX/temp/bkra-shis-brgyad-pa/cleaned.md').read_text(encoding='utf-8')
_, fm, body = F.read_text(encoding='utf-8').split('---\n', 2)
assert body.strip() == clean.strip(), 'file already segmented or edited'
title, main, post = clean.strip().split('\n\n')

def cut(s, start):
    i = s.index(start); return s[:i].rstrip(), s[i:]
def lines(s):
    s = s.replace('མཆོག། བྱང', 'མཆོག །བྱང')            # shad spacing at a page wrap
    return [l.strip() for l in re.sub(r' །(?=[^\s།])', ' །\n', s).split('\n')]

intro, rest = cut(main, 'ཨོཾ། སྣང་སྲིད')
verses, colophon = cut(rest, 'རབ་ཚེས་མེ་སྤྲེལ')
verse2, end = cut(post, 'ཅེས་པའང་')
v, v2 = lines(verses), lines(verse2)
assert (len(v), len(v2)) == (48, 4), (len(v), len(v2))
four = lambda x: ['\n'.join(x[i:i+4]) for i in range(0, len(x), 4)]
segs = [(title, '0-1'), (intro, '0-2')]
segs += [(s, f'1-{n}') for n, s in enumerate(four(v) + [colophon] + four(v2) + [end], 1)]
new = '\n\n'.join(f'{s} ^{i}' for s, i in segs)
norm = lambda s: ''.join(s.split())
assert norm(re.sub(r' \^\d+-\d+$', '', new, flags=re.M)) == norm(clean)
fm = fm.replace('file_type: root-text\n', 'file_type: root-text\nchapters: 1\nverse_id_format: chapter-verse\n')
fm = fm.replace('Words kept as received', 'Line and stanza breaks are editorial. Words kept as received')
F.write_text(f'---\n{fm}---\n\n# {TITLE}\n\n{new}\n', encoding='utf-8', newline='\n')
print(len(segs), 'segments')
