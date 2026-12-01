# maps.dat 지명(19구역)·22구역 문자열을 같은 바이트 길이로 한글 치환 (쨈)
import os,sys,struct,re,json,csv
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T); L=os.path.dirname(T)+'/'
from build_talk import u2b
import hanja
B=L+'01_원본백업/maps.dat'
d=bytearray(open(B,'rb').read()); b0=0x200
tb=open(L+'01_원본백업/Resource/big5ToUtf8.bin','rb').read()
dec={tb[i:i+2]:tb[i+2:i+6].rstrip(b'\0').decode('utf8') for i in range(0,len(tb),6)}
def b2u(s):
    o=[];i=0
    while i<len(s):
        if s[i]>=0x81: o.append(dec.get(bytes(s[i:i+2]),'?'));i+=2
        else: o.append(chr(s[i]));i+=1
    return ''.join(o)
offs=list(struct.unpack_from('<26I',d,b0+4))
fix={'蘆':'노','樹林':'수림','階梯':'계단','拓跋':'탁발','拓拔':'탁발','旅店':'여점','寧珂':'영가',}
rows=[]; n=0
for sec in (19,22):
    s=b0+offs[sec]; e=b0+(offs[20] if sec==19 else offs[23])
    for m in re.finditer(rb'((?:[\xa1-\xf9][\x40-\x7e\xa1-\xfe])+)%Q',bytes(d[s:e])):
        a,z=s+m.start(1),s+m.end(1); src=b2u(d[a:z])
        t=src
        for k,v in fix.items(): t=t.replace(k,v)
        t=hanja.translate(t,'substitution')
        nb,miss=u2b(t)
        if miss or len(nb)>z-a: rows.append((sec,src,t,'SKIP')); continue
        nb=nb+b' '*((z-a)-len(nb)); d[a:z]=nb; n+=1; rows.append((sec,src,t,'ok'))
open(L+'02_시험패치/maps.dat','wb').write(d)
csv.writer(open(L+'03_원문/maps_지명.tsv','w',encoding='utf-8-sig',newline=''),delimiter='\t').writerows([('구역','원문','번역','상태')]+rows)
print('replaced',n,'skip',sum(1 for r in rows if r[3]!='ok'))
print(' / '.join(r[2] for r in rows[:60]))
