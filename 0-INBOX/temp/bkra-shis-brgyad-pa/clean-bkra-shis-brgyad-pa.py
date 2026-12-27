#!/usr/bin/env python3
"""Clean text no. 1 (bkra shis brgyad pa) and place it in 1-SOURCES/Text/. Run from the vault root.
Only joins page-wrapped lines and drops the page-top mark that falls mid-verse. No word is changed.
Never overwrites the target."""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
RAW = Path('0-INBOX/raw-data/UTMW1PD100944_D54143_I1PD106559_bo,sa,zh.txt')
OUT = Path('0-INBOX/temp/bkra-shis-brgyad-pa/cleaned.md')
TITLE = 'འཕགས་པ་བཀྲ་ཤིས་བརྒྱད་པ།'
DEST = Path(f'1-SOURCES/Text/21-{TITLE}-bo.md')
HEAD = '༄༅། །'
L = [l.strip() for l in RAW.read_text(encoding='utf-8-sig').splitlines()]
assert L[8].startswith(HEAD + 'འཕགས་མཆོག')
L[8] = L[8][len(HEAD):]
def join(ls):
    s = ''
    for l in filter(None, ls):
        s += l if (not s or s.endswith('་')) else ' ' + l
    return s
paras = [L[0], join(L[2:18]), join(L[18:])]
body = '\n\n'.join(paras) + '\n'
norm = lambda s: ''.join(s.split())
raw = norm(RAW.read_text(encoding='utf-8-sig'))
assert len(raw) - len(norm(body)) == len(norm(HEAD))
OUT.write_text(body, encoding='utf-8', newline='\n')
fm = f'''---
title: "{TITLE}"
title_in_english: "The Verses of the Eight Noble Auspicious Ones"
author: "འཇམ་དཔལ་དགྱེས་པའི་རྡོ་རྗེ།"
language: Tibetan
script: Unicode Tibetan
lang_tag: bo
file_type: root-text
source_description: "Digital text supplied by the contributor, 2026-12-27: {RAW.as_posix()}. Lines joined and one page-top mark removed with {Path(__file__).as_posix() if not Path(__file__).is_absolute() else '0-INBOX/temp/bkra-shis-brgyad-pa/' + Path(__file__).name}. Words kept as received, possible misprints included. Title from no. 1 of the contents page in 0-INBOX/raw-data/Content_01.jpeg; the text's own title line is kept in the body. Author from the colophon."
book_id: "UTMW1PD100944_D54143_I1PD106559"
bdrc_work_id:
source:
license:
category_id:
status: 0-raw
---

'''
with open(DEST, 'x', encoding='utf-8', newline='\n') as f:
    f.write(fm + body)
print('written', DEST)
