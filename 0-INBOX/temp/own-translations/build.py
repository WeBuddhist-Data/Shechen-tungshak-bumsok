import re,os,glob,sys
HERE='0-INBOX/temp/own-translations/'
NN=['01','02','03','05','06','07','08','09']+[str(n) for n in range(10,21)]
def root(nn):
    p=glob.glob(f'1-SOURCES/Text/{nn}-*.md')[0].replace('\\','/')
    s=open(p,encoding='utf-8').read(); _,fm,body=s.split('---\n',2)
    B=[]
    for b in re.split(r'\n\s*\n',body.strip()):
        m=re.search(r' ?\^([\da-z-]+)\s*$',b)
        if not m: raise SystemExit(f'{nn}: no id: {b[:60]}')
        B.append((m[1],b[:m.start()].strip('\n')))
    return p,fm,B
def work(nn):
    s=open(f'{HERE}{nn}.txt',encoding='utf-8').read(); M={};D={};order=[]
    for c in re.split(r'^(?=[=@])',s,flags=re.M):
        if not c.strip(): continue
        h,_,t=c.partition('\n'); parts=re.split(r'^\|\n',t,flags=re.M)
        if len(parts)!=2: raise SystemExit(f'{nn} {h}: parts {len(parts)}')
        p=[x.strip('\n') for x in parts]
        if h[0]=='=': M[h[1:].strip()]=p
        else:
            i=h[1:].strip()
            if i in D: raise SystemExit(f'{nn} dup {i}')
            D[i]=p; order.append(i)
    for i in D:
        D[i]=[re.sub(r'\{(\w+)\}',lambda m:M[m[1]][k],D[i][k]) for k in (0,1)]
    return D,order
lines=lambda t:[l for l in t.split('\n') if l.strip()]
syl=lambda l:[x for x in re.split(r'[\s་༌།༎༔༄༅༈༑]+',re.sub('</?small>','',l)) if x]
full=lambda l:bool(re.fullmatch(r'\s*<small>((?!</?small>).)*</small>\s*',l))
