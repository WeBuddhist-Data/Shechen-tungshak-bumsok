import sys,collections; sys.path.insert(0,'0-INBOX/temp/own-translations')
from build import *
same=collections.defaultdict(set); n=0
for nn in NN:
    p,fm,B=root(nn); D,o=work(nn)
    if [i for i,_ in B]!=o: print(nn,'IDS differ', [i for i,_ in B if i not in D],[i for i in o if i not in dict(B)])
    for i,t in B:
        if i not in D: continue
        L=lines(t); E,Z=map(lines,D[i])
        if not len(L)==len(E)==len(Z): print(nn,i,'LINES',len(L),len(E),len(Z)); continue
        head=t.startswith('#')
        for l,e,z in zip(L,E,Z):
            c=len(re.findall('[\u4e00-\u9fff]',z)); k=len(syl(l))
            if re.search('[—–]',e+z): print(nn,i,'DASH')
            if re.search('[\u0f00-\u0fff]',e+z) or re.search('[\u4e00-\u9fff]',e): print(nn,i,'SCRIPT',e,z)
            if full(l)==('<small>' in e) and '<small>' in e: print(nn,i,'small double')
            if '<small>' in l and not full(l) and not('<small>' in e and '<small>' in z): print(nn,i,'SMALL missing')
            if not head and len(L)>1 and k in(7,9) and c!=k: print(nn,i,f'{k}≠{c}',l,z)
            if not head and len(L)>1:
                key=tuple(syl(l)); same[key].add((re.sub(r'\W','',e).lower(),re.sub(r'\W','',z),nn+' '+i)); n+=1
print('lines',n)
for k,v in same.items():
    if len({(a) for a,b,_ in v})>1 or len({b for a,b,_ in v})>1:
        print('VARIES','་'.join(k),[(x[2],x[0][:70],x[1]) for x in v])
