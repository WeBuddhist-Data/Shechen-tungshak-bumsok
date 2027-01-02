"""Compare my sounds with the older phonetics in the vault (sound check only): list syllable groups whose consonants differ."""
import sys,collections,difflib; sys.path[:0]=['0-INBOX/temp/own-phonetics','0-INBOX/temp/own-translations']
from build import *; from sounds import words
def norm(s):
    s=s.lower()
    for a,b in (('chh','ch'),('tsh','ts'),('sh','S'),('zh','S'),('ch','C'),('j','C'),('ts','Z'),('dz','Z'),('z','s'),('ng','N'),('ny','Y'),('kh','k'),('ph','p'),('th','t'),('g','k'),('b','p'),('d','t'),('w','p')): s=s.replace(a,b)
    s=s.translate(str.maketrans('éèäöü','eeeou')); return re.sub(r'[^a-zA-Z]','',s).replace('a','e')
C=collections.Counter(); ex={}; n=0
for f in glob.glob('3-TRANSFORMATIONS/Transliteration/en-phonetics/*.md'):
    nn=os.path.basename(f)[:2]; G={}
    for b in re.split(r'\n\s*\n',open(f,encoding='utf-8').read().split('---\n',2)[2]):
        m=re.search(r' ?\^([\da-z-]+)\s*$',b)
        if m and not b.startswith('!['): G[m[1]]=lines(b[:m.start()])
    for i,t in root(nn)[2]:
        L=lines(t)
        if i not in G or len(G[i])!=len(L): continue
        for l,g in zip(L,G[i]):
            w=words(l); n+=1; a=''.join(norm(x) for x in w); pos=[k for k,x in enumerate(w) for _ in norm(x)]; b=norm(g)
            for o,x1,x2,y1,y2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
                if o!='equal':
                    q=w[pos[min(x1,len(pos)-1)]] if pos else ''
                    k=(q,a[x1:x2],b[y1:y2]); C[k]+=1; ex[k]=(nn,i,' '.join(w),g)
print('lines',n,'diffs',sum(C.values()),len(C))
for k,v in C.most_common(200): print(v,*k,'|',*(ex[k] if v>=1 and len(k[1]+k[2])>1 else ex[k][:2]),sep=' ')
