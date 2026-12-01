# 번역 TSV -> talk*.dat 재조립 (쨈)
import os,sys,csv,json,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from swd3e_script import *
L=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; G=L+'01_원본백업/'
tb=open(G+'Resource/big5ToUtf8.bin','rb').read()
rev={}
for i in range(0,len(tb),6):
    u=tb[i+2:i+6].rstrip(b'\0').decode('utf8'); rev.setdefault(u,tb[i:i+2])
hmap={ch:bytes.fromhex(h) for ch,h in json.load(open(L+'hangul_big5_map.json',encoding='utf8')).items()}
SPACE=b' '  # 반각 공백 시험 중
def u2b(s):
    out=bytearray(); i=0; miss=set()
    while i<len(s):
        m=re.match(r'\{([0-9a-f]{2}(?:[0-9a-f]{2})?)\}',s[i:])
        if m: out+=bytes.fromhex(m.group(1)); i+=m.end(); continue
        ch=s[i]
        if ch in hmap: out+=hmap[ch]
        elif ch==' ': out+=SPACE
        elif ord(ch)<0x80: out.append(ord(ch))
        elif ch in rev: out+=rev[ch]
        else: miss.add(ch)
        i+=1
    return bytes(out),miss
def build(fn,outpath):
    h,b,offs=load(G+fn); code,errs=flow(b,[o for o in offs if 4<o<len(b)])
    repl={}; allmiss=set(); n=0
    with open(L+f'03_원문/{fn[:5]}.tsv',encoding='utf-8-sig') as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['번역'].strip():
                nb,miss=u2b(r['번역'].strip()); allmiss|=miss
                repl[int(r['ID'].split('_')[1],16)]=nb; n+=1
    new,mp=rebuild(h,b,offs,code,repl)
    b2=new[0x200:]; nn=(u32(b2,4)-4)//4; offs2=list(struct.unpack_from('<%dI'%nn,b2,4))
    code2,e2=flow(b2,[o for o in offs2 if 4<o<len(b2)])
    bad=verify(b,code,b2,code2,mp)
    open(outpath,'wb').write(new)
    print(fn,'translated',n,'size',len(b),'->',len(b2),'verify bad',bad,'errs',len(e2),'없는글자',''.join(sorted(allmiss)))
if __name__=='__main__':
    for fn in sys.argv[1:]: build(fn,L+'02_시험패치/'+fn)
