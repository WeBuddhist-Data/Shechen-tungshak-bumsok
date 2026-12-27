#!/usr/bin/env python3
"""Build text 22 from transcription.txt: join lines, split into segments, tag small print. Run from the vault root.
Never overwrites the target. {...} in the transcription is small print; [n] is the printed page number."""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path('0-INBOX/temp/bde-gshegs-so-lnga-pecha')
DEST = Path('1-SOURCES/Text/22-བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག-bo.md')
s = ''
for n, page in re.findall(r'\[(\d+)\]\n(.*?)(?=\n\[|\Z)', (D/'transcription.txt').read_text(encoding='utf-8'), re.S):
    if int(n) > 2: page = page.removeprefix('༄༅། །')      # page-top mark
    for l in page.strip().split('\n'):
        s += l if (not s or s.endswith(('་', ' །'))) else ' ' + l
full, HEAD = s, '༄༅། །བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག་བཞུགས། །'
# kind: p prose, s small prose, v verse/homage lines, m mantra lines; start of each segment
S = '''p|༄༅། །ན་མོ་གུ་རུ
s|དེ་ཡང་རྒྱལ་སྲས
s|སྐྱབས་སེམས་ཚད་མེད
v|ཨ། སྟོང་ཉིད
v|སུམ་ཅུ་རྩ་ལྔའི་བདེ་བར
v|རྒྱལ་བའི་སྲས་དང་ཉན
v|དཔག་མེད་རྣམ་བཞིའི
s|ཞེས་འབྱོར་ན
v|ཚོགས་ཞིང་ལྷ་རྣམས
s|ཞེས་བསམ་ལ
m|ན་མཿསརྦ
s|དེ་བཞིན་གཤེགས་པ་སྤྱིའི
v|ཚོགས་ཞིང་འོད་ཀྱིས
s|ཞེས་མ་བཅོས
s|སླར་ཡང་སྒྱུ་མ
s|ཐ་ནའང་
v|བདེ་གཤེགས་སུམ་ཅུ
s|ཅེས་སྙིང་ཐག
s|ཞེས་པའང་རང་ཉིད
s|སརྦ་དཱ
s|༈ {བྱང་ཆུབ
v|སེམས་ཅན་ཐམས་ཅད་རྟག
v|བཅོམ་ལྡན་འདས་དེ་བཞིན་གཤེགས་པ་དགྲ
v|རྡོ་རྗེའི་སྙིང་པོ
v|དཔལ་དགྱེས་ལ
v|རིན་ཆེན་ཟླ་བ་ལ
v|ཚངས་པས་བྱིན
v|ཙནྡན་དཔལ
v|མྱ་ངན་མེད་པའི
v|དེ་བཞིན་གཤེགས་པ་ཚངས་པའི
v|ནོར་དཔལ་ལ
v|ཤིན་ཏུ་རྣམ་པར་གནོན་པའི
v|རིན་ཆེན་པདྨས
v|དེ་བཞིན་གཤེགས་པ་དགྲ་བཅོམ
p|དེ་དག་ལ་སོགས་པ
p|བདག་གི་སྐྱེ་བ་འདི
p|མཆོད་རྟེན་གྱི
p|མཚམས་མ་མཆིས
p|མི་དགེ་བ་བཅུའི
p|ལས་ཀྱི་སྒྲིབ་པ་གང་གིས
p|ཀླ་ཀློར
p|སངས་རྒྱས་འབྱུང་བ
p|འཆགས་སོ
p|སངས་རྒྱས་བཅོམ་ལྡན་འདས་དེ་དག
p|བདག་གིས་ཚུལ་ཁྲིམས
p|བདག་གིས་བླ་ན་མེད་པའི་ཡེ་ཤེས་ཀྱི་དགེ
p|ཇི་ལྟར་འདས་པའི
v|སྡིག་པ་ཐམས་ཅད་ནི
v|མི་མཆོག་རྒྱལ་བ
s|འཕགས་པ་ཕུང་པོ'''.split('\n')
s = s[len(HEAD):].strip()
pos, cuts = 0, []
for x in S:
    kind, start = x.split('|'); pos = s.index(start, pos); cuts.append((pos, kind)); pos += 1
assert cuts[0][0] == 0
segs = []
for n, (a, kind) in enumerate(cuts):
    raw = s[a: cuts[n+1][0] if n+1 < len(cuts) else len(s)]
    t = re.sub(r'[{}]', '', raw).replace('༑', '།').strip()
    if n+1 < len(cuts): t = re.sub(r'(?<=[།ག]) །$', '', t).strip()   # opening shad of the next segment
    if kind in 'vm':
        if kind == 'm': ls = re.findall(r'[^།]+།', t)
        else:
            lead = 'ཨ། ' if t.startswith('ཨ། ') else ''
            ls = [l.strip() for l in re.split(r'།', t[len(lead):]) if l.strip()]
            ls[0] = lead + ls[0]
            ls = [l + (' །' if l.endswith('ག') else '། །') for l in ls]
        t = '\n'.join(l.strip() for l in ls)
    elif not t.endswith('།།') and re.search(r'(འོ|སོ|ལོ|ངོ|དོ|བོ)།$', t): t += ' །'
    elif t.endswith('ག'): t += ' །'
    segs.append((kind, f'<small>{t}</small>' if kind == 's' else t))
ids = ['0-2', '0-3'] + [f'1-{i}' for i in range(1, len(segs)-1)]
body = f'# {HEAD} ^0-1\n\n' + '\n\n'.join(f'{t} ^{i}' for (_, t), i in zip(segs, ids)) + '\n'
# checks: same syllables in the same order, and the same small print, as the transcription
syl = lambda x: [w for w in re.split(r'[་།༑\s{}#]+', x) if w]
plain = re.sub(r'</?small>| \^\d+-\d+$', '', body, flags=re.M)
assert syl(plain) == syl(full)
small = lambda x, a, b: [w for m in re.findall(a + '(.*?)' + b, x, re.S) for w in syl(m) if w != '༈']
assert small(body, '<small>', '</small>') == small(full, r'\{', r'\}')
fm = '''---
title: "བདེ་གཤེགས་སོ་ལྔའི་མཆོད་ཆོག"
title_in_english: "Offering Ritual of the Thirty-Five Buddhas"
author: "བཀྲ་ཤིས་དཔལ་འབྱོར།"
language: Tibetan
script: Unicode Tibetan
lang_tag: bo
file_type: root-text
chapters: 1
verse_id_format: chapter-verse
source_pages: "1-13"
source_description: "Read by Claude from the page images of 0-INBOX/raw-data/BDE GSHEGS SO LNGAI MCHOD CHOG - P-1 PDF 1.pdf (pecha, 13 printed pages, no text layer), 2026-12-27; not yet proofread by a person. Another edition of text 05, followed by the Confession of Downfalls (text 06). Transcription as printed: 0-INBOX/temp/bde-gshegs-so-lnga-pecha/transcription.txt. Words kept as printed, possible misprints included. Line and stanza breaks are editorial and shads follow the rules of the other texts. Small print (yigchung) is marked with small tags from the printed type size. Author from the colophon."
bdrc_work_id:
source:
license:
category_id:
status: 0-raw
---

'''
with open(DEST, 'x', encoding='utf-8', newline='\n') as f: f.write(fm + body)
print(len(segs)+1, 'segments;', len(syl(full)), 'syllables match'); print(body)
