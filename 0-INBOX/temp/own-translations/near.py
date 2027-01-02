import sys,difflib; sys.path.insert(0,'0-INBOX/temp/own-translations')
from build import *
try:
    from opencc import OpenCC; conv=OpenCC('s2t').convert
except Exception: conv=lambda x:x; print('no opencc')
for f in sorted(glob.glob('3-TRANSFORMATIONS/Translations/Gemini/zh/*.md')):
    nn=os.path.basename(f)[:2]
    if nn not in NN: continue
    s=open(f,encoding='utf-8').read().split('---\n',2)[2]
    G={}
    for b in re.split(r'\n\s*\n',s):
        m=re.search(r' ?\^([\da-z-]+)\s*$',b)
        if m and not b.startswith('!['): G[m[1]]=[conv(x) for x in lines(b[:m.start()])]
    D,_=work(nn); n=h=0
    for i in D:
        for z in lines(D[i][1]):
            z1=re.sub(r'\W','',z); n+=1
            for g in G.get(i,[]):
                g1=re.sub(r'\W','',g); r=difflib.SequenceMatcher(None,z1,g1).ratio()
                if len(z1)>5 and r>.84: h+=1; print(nn,i,round(r,2),z,'||',g); break
    print('==',nn,f[-40:],'blocks',len(G),'lines',n,'near',h)
