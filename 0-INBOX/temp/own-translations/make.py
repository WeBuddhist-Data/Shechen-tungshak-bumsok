"""Build the four draft files of every text from NN.txt. --again overwrites drafts made by this script."""
import sys; sys.path[:0]=['0-INBOX/temp/own-phonetics','0-INBOX/temp/own-translations']
from build import *; from sounds import words; from hanzi import HAN
GEM={'02','03','06','10','11','12','15'}
def sound(l,zh):
    num=''; m=re.match(r'^(#+ )(\d+\. )?',l)
    if m: num=m[2] or ''; l=l[m.end():]
    w=words(l); s=' '.join(HAN[x] for x in w) if zh else ' '.join(w)
    if full(l): s=f'<small>{s}</small>'
    elif '<small>' in l:
        a,b=re.match(r'^(.*?)<small>(.*)</small>\s*$',l).groups(); f=lambda x:' '.join((HAN[y] if zh else y) for y in words(x))
        s=(f(a)+' '+f'<small>{f(b)}</small>').strip()
    return num+s
def write(path,fm,B,get):
    o=[]
    for i,t in B:
        x=get(i,t); h=re.match(r'^(#+) ',t)
        if i=='0': o.append(f'# {x} ^0'); continue
        o+=[f'![[{ROOT}#^{i}]]',f'{h[1]+" " if h else ""}{x} ^{i}']
    if os.path.exists(path) and '--again' not in sys.argv: sys.exit('exists: '+path)
    os.makedirs(os.path.dirname(path),exist_ok=True)
    if os.path.exists(path):  # keep the header: it holds the upload fields and the library ids
        H=open(path,encoding='utf-8').read().split('\n---\n',1)[0]
        open(path,'w',encoding='utf-8',newline='\n').write(H+'\n---\n\n'+'\n\n'.join(o)+'\n'); return
    open(path,'w',encoding='utf-8',newline='\n').write('---\n'+fm+'generated_by: claude-opus-5-6\ngeneration_date: 2027-01-02\nstatus: draft\n---\n\n'+'\n\n'.join(o)+'\n')
q=lambda s:'"'+s.replace('"','\\"')+'"'
for nn in NN:
    ROOT,_,B=root(nn); D,_=work(nn); stem=os.path.basename(ROOT)[:-3]
    h=[t for i,t in B if i=='0'][0]; orig=re.sub(r'^#\s*[༈༄༅།\s]*','',h).strip()
    for k,(tag,lang,who,scr) in enumerate((('en','English','english','Latn'),('zh','Chinese','chinese','Hant'))):
        def tr(i,t):
            L=lines(t); T=lines(D[i][k]); m=re.match(r'^#+ (\d+\. )',t)
            T=[f'<small>{x}</small>' if full(l) and '<small>' not in x else x for l,x in zip(L,T)]
            return (m[1] if m else '')+'\n'.join(T)
        used=nn in GEM
        write(f'3-TRANSFORMATIONS/Translations/{tag}-plain/{stem}-{tag}.md',f'''title: {q(D['0'][k])}
title_original: {q(orig)}
translator:
language: {lang}
lang_tag: {tag}
script: {scr}
file_type: translation
transformation_type: translation
track: {tag}-plain
root_text: "{ROOT}"
context_packages: []
approach: "Translated directly from the Tibetan root text, line for line. {'An existing version was used only to check the meaning afterwards (see references_consulted); no wording was copied.' if used else 'No existing translation was consulted.'} There are no rails or commentaries in this vault yet, so the meaning has not been checked against the tradition."
references_consulted: {'["Gemini draft in Chinese, copied from the 24th Kagyu Monlam vault (removed from this vault 2027-01-02)"]' if used else '[]'}
''',B,tr)
        used=nn in GEM and tag=='en'
        write(f'3-TRANSFORMATIONS/Transliteration/{tag}-chanting/{stem}-phon-{tag}.md',f'''title: {q(sound(h,tag=='zh'))}
title_original: {q(orig)}
file_type: transliteration
transformation_type: transliteration
script: {scr}
phonetics_for: {who}
transliteration_of: "{ROOT}"
approach: "Spelled from the Tibetan root text with this vault's own rules (0-INBOX/temp/own-phonetics/). {'Published phonetics were used only to compare the sounds afterwards (see references_consulted); no spelling was copied.' if used else 'No published phonetics of this text were consulted.'}"
references_consulted: {'["Kagyu Monlam phonetics for English readers, copied from the 24th Kagyu Monlam vault (removed from this vault 2027-01-02)"]' if used else '[]'}
''',B,lambda i,t:'\n'.join(sound(l,tag=='zh') for l in lines(t)))
print('built',len(NN)*4)
