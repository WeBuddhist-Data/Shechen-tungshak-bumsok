"""Independent check of the finished files (reads the output, not the working notes)."""
import sys,collections; sys.path.insert(0,'0-INBOX/temp/own-translations')
from build import *; import yaml
bad=0; n=0; ln=0
def say(*a):
    global bad; bad+=1; print(*a)
for nn in ['04']+NN:
    p,_,B=root(nn); stem=os.path.basename(p)[:-3]; cnt={}
    clean=lambda s:re.sub('^[༈༄༅། ]+','',s)
    for path in (f'3-TRANSFORMATIONS/Translations/en-plain/{stem}-en.md',f'3-TRANSFORMATIONS/Translations/zh-plain/{stem}-zh.md',f'3-TRANSFORMATIONS/Transliteration/en-chanting/{stem}-phon-en.md',f'3-TRANSFORMATIONS/Transliteration/zh-chanting/{stem}-phon-zh.md'):
        n+=1; tag=path.split('/')[-2]; _,fm,body=open(path,encoding='utf-8').read().split('---\n',2); y=yaml.safe_load(fm)
        if y['status']!='draft' or not y['title']: say(path,'frontmatter')
        out=[]; links=[]
        for b in re.split(r'\n\s*\n',body.strip()):
            if b.startswith('!['): links.append(re.search(r'#\^([\w-]+)\]\]$',b)[1]); assert p in b; continue
            m=re.search(r' \^([\da-z-]+)$',b); out.append((m[1],b[:m.start()]))
        if [i for i,_ in out]!=[i for i,_ in B]: say(path,'ids')
        if links!=[i for i,_ in B if i!='0']: say(path,'links')
        for (i,t),(_,x) in zip(B,out):
            L,X=lines(t),lines(x); ln+=len(X)
            if len(L)!=len(X): say(path,i,'lines')
            if re.match('#*',t)[0]!=re.match('#*',x)[0]: say(path,i,'heading')
            num=lambda s:(re.match(r'#+ (\d+\.)',s) or [0,0])[1]
            if num(t)!=num(x): say(path,i,'number')
            for l,o in zip(L,X):
                if ('<small>' in l)!=('<small>' in o) or full(clean(l))!=full(o): say(path,i,'small',o[:50])
                if o.count('<small>')!=o.count('</small>'): say(path,i,'small open')
                if re.search('[\u0f00-\u0fff—–{}]',o): say(path,i,'char',o[:60])
                if 'chanting' in tag: cnt.setdefault((i,l),[]).append(len([1 for w in re.sub('</?small>|^#+ |\\d+\\. ','',o).split()]))
                if tag=='zh-chanting' and re.search('[a-zA-Z]',re.sub('</?small>','',o)): say(path,i,'latin',o[:50])
    for k,v in cnt.items():
        if v[0]!=v[len(v)//2]: say(nn,k[0],'syllables',v)
print('files',n,'lines',ln,'problems',bad)
