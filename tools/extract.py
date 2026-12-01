import os,sys,csv,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from swd3e_script import *
L=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; G=L+'01_원본백업/'
tb=open(G+'Resource/big5ToUtf8.bin','rb').read()
dec={tb[i:i+2]:tb[i+2:i+6].rstrip(b'\0').decode('utf8') for i in range(0,len(tb),6)}
def b2u(s):
    out=[]; i=0
    while i<len(s):
        c=s[i]
        if c>=0x81 and i+1<len(s):
            k=s[i:i+2]; out.append(dec.get(k,'{%s}'%k.hex())); i+=2
        else: out.append(chr(c) if 0x20<=c<0x7f else '{%02x}'%c); i+=1
    return ''.join(out)
os.makedirs(L+'03_원문',exist_ok=True)
tot=collections.Counter()
for fn in ['talk1.dat','talk2.dat','talk3.dat','talk4.dat']:
    h,b,offs=load(G+fn); code,errs=flow(b,[o for o in offs if 4<o<len(b)])
    rows=[]
    for pc in sorted(code):
        op,sz,p,t=code[pc]
        if not t: continue
        spk=u16(b,pc+2) if op in (1,2,3,4,5,6,0x59,0x5a) else ''
        txt=b2u(b[t[0]:t[1]])
        rows.append([f'{fn[:5]}_{t[0]:06X}',f'{op:02X}',f'{spk:04X}' if spk!='' else '',txt,''])
        tot[fn]+=sum(1 for ch in txt if ord(ch)>0x2e80)
    with open(L+f'03_원문/{fn[:5]}.tsv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter='\t'); w.writerow(['ID','op','화자','원문(번체)','번역']); w.writerows(rows)
    print(fn,len(rows),'lines',tot[fn],'CJK chars')
print('total',sum(tot.values()))
