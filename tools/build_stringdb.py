import os
L=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; G=os.path.dirname(L.rstrip('/'))+'/'
tr={}
for l in open(L+'04_번역/stringdb_ko.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if ' ' in l: k,v=l.split(' ',1); tr[k]=v
for lang in ('zh-Hant','zh-Hans'):
    src=open(L+f'01_원본백업/{lang}/StringDB.txt',encoding='utf-8-sig').read().split('\n')
    n=0
    for i,l in enumerate(src):
        cr=l.endswith('\r'); s=l.rstrip('\r'); k=s.split(' ',1)[0]
        if k in tr: src[i]=k+' '+tr[k]+('\r' if cr else ''); n+=1
    have={l.rstrip('\r').split(' ',1)[0] for l in src}
    extra=[k+' '+v+'\r' for k,v in tr.items() if k not in have]
    if extra: src=src[:-1]+extra+[src[-1]] if src[-1]=='' else src+extra
    for out in (L+f'02_시험패치/{lang}/StringDB.txt',G+f'{lang}/StringDB.txt'):
        open(out,'w',encoding='utf-8-sig',newline='').write('\n'.join(src))
    print(lang,n)
