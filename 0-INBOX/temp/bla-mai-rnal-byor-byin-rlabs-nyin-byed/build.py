"""Build texts 23 and 24 from the line-by-line transcriptions beside this script.

Run from the vault root:  python <this file> [outdir]
Never overwrites a file. See README.md for the marks used in the transcriptions.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else '1-SOURCES/Text'
RAW = '0-INBOX/raw-data/'
LOG = '0-INBOX/temp/bla-mai-rnal-byor-byin-rlabs-nyin-byed/'
NOTE = ('Shads follow the rules of the other texts; line and stanza breaks are editorial. '
        'Small print (yigchung) is marked with small tags from the printed type size. ')

TEXTS = {
    '23': dict(
        title='བླ་མའི་རྣལ་འབྱོར་བྱིན་རླབས་ཉིན་བྱེད།',
        en='The Sun of Blessings: A Guru Yoga',
        author='བཀྲ་ཤིས་དཔལ་འབྱོར།', pages='66-74', work='MW21809_36125D',
        pdf='W21809-v2_img141-158.pdf', images='141-158', who='Author from the colophon.'),
    '24': dict(
        title='བླ་མའི་རྣལ་འབྱོར་བྱིན་རླབས་ཉིན་བྱེད་ཀྱི་ལྷན་ཐབས།',
        en='Supplement to The Sun of Blessings Guru Yoga',
        author='འཁྲུལ་ཞིག་ཆོས་ཀྱི་བློ་གྲོས།', pages='78-82', work='MW21809_E77D64',
        pdf='W21809-v2_img165-174.pdf', images='165-174',
        who='Compiler from the colophon, which gives the short form འཁྲུལ་ཞིག་ཆོས་བློ; '
            'BUDA lists the text in the collected works of Dilgo Khyentse.'),
}


def load(n):
    out = ''
    for line in open(os.path.join(HERE, f'transcription-{n}.txt'), encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or re.fullmatch(r'\[\d+\]', line):
            continue
        out += line if line.endswith('་') else line + ' '
    return out


def segments(raw):
    """Yield (kind, runs); runs are (is_small, text). Small print may span segments."""
    small = False
    for part in raw.split('¶')[1:]:
        kind, body = part.split(' ', 1)
        runs = []
        for tok in re.split(r'([{}])', body):
            if tok == '{':
                assert not small
                small = True
            elif tok == '}':
                assert small
                small = False
            elif tok:
                runs.append((small, tok))
        yield kind, runs
    assert not small


def mark(runs):
    """Private-use characters stand for the tags while shads are worked on."""
    return ''.join(f'\ue000{t}\ue001' if s and t.strip() else t for s, t in runs)


def tags(s):
    s = re.sub(r'(\s+)\ue001', '\ue001\\1', s)
    s = re.sub(r'\ue000(\s+)', '\\1\ue000', s)
    s = re.sub(r' {2,}', ' ', s).strip()
    return s.replace('\ue000', '<small>').replace('\ue001', '</small>')


def lead(s):
    return re.sub(r'^([\s\ue000]*)།', r'\1', s)


def verse(runs):
    s = lead(mark(runs))
    s = re.sub(r'༄༅། །', '\ue002', s)
    s = re.sub(r'[\s།]*(\ue001?)[\s།]*$', r'\1', s)            # drop the final shad, add it back below
    body, close = (s[:-1], s[-1]) if s.endswith('\ue001') else (s, '')
    s = body + ('' if body.endswith('ག') else '།') + close
    lines, small = [], False
    for ln in re.split(r'(?<=[།ག]) །', s):
        ln = ln.strip()
        if small:
            ln = '\ue000' + ln
        small = ln.count('\ue000') > ln.count('\ue001')
        if small:
            ln += '\ue001'
        m = re.match(r'(.*?)(\ue001?)$', ln, re.S)
        core = m.group(1).rstrip()
        assert core[-1] in '།ག', ln
        lines.append(tags(core + ' །' + m.group(2)).replace('\ue002', '༄༅། །'))
    return '\n'.join(lines)


def prose(runs):
    s = lead(mark(runs)).replace('༄༅། །', '\ue002').replace('།། །།', '\ue003')   # closing marks stay as printed
    closing = r'(?:(?:^|་)(?:[གངདནབམརསཏ]ོ|(?<=འཚལ་)ལོ|(?<=གསོལ་)ལོ)་?|འོ)'
    s = re.sub(r'(?<!།)། ?(\ue000?)།(?!།)', r'། \1', s)          # double shad in prose -> single
    s = re.sub(rf'({closing})། (?=\S)', r'\1། །', s)              # but double after a closing particle
    s = re.sub(rf'({closing})།(\ue001?)\s*$', r'\1། །\2', s)
    s = re.sub(r'ག\s*(\ue001?)\s*$', r'ག །\1', s)
    return tags(s).replace('\ue002', '༄༅། །').replace('\ue003', '།། །།')


for n, t in TEXTS.items():
    head, blocks, i0, i1 = None, [], 0, 0
    for kind, runs in segments(load(n)):
        if kind == 't':
            head = f'# ༄༅། །{runs[0][1].strip()} ། ^0'
            continue
        body = verse(runs) if kind.endswith('v') else prose(runs)
        if kind.startswith('0'):
            i0 += 1
            bid = f'0-{i0}'
        else:
            i1 += 1
            bid = f'1-{i1}'
        blocks.append(f'{body} ^{bid}')
    desc = (f'Read by Claude from the page images of {RAW}{t["pdf"]} (pecha, no text layer), 2026-12-28; '
            f'not yet proofread by a person. The scan is images {t["images"]} of volume 2 of གསུང་འབུམ་རབ་གསལ་ཟླ་བ། '
            f'(BDRC MW21809, Shechen Publications, Delhi 1994). Wording kept as printed; suspected misprints are listed in '
            f'{LOG}README.md, beside the transcription. {NOTE}{t["who"]}')
    fm = f'''---
title: "{t['title']}"
title_in_english: "{t['en']}"
author: "{t['author']}"
language: Tibetan
script: Unicode Tibetan
lang_tag: bo
file_type: root-text
chapters: 1
verse_id_format: chapter-verse
source_pages: "{t['pages']}"
source_description: "{desc}"
bdrc_work_id: {t['work']}
source: https://library.bdrc.io/show/bdr:{t['work']}
license:
category_id:
status: 0-raw
---'''
    path = os.path.join(OUT, f'{n}-{t["title"]}-bo.md')
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(fm + '\n\n' + head + '\n\n' + '\n\n'.join(blocks) + '\n')
    print(path, i0, i1)
