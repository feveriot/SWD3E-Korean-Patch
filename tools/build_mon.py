import os,sys,csv,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mon_tool import *
from build_talk import u2b
G=L+'01_원본백업/'
def build(out):
    d=open(G+'mon.dat','rb').read(); h=bytearray(d[:0x200]); b=d[0x200:]
    tr={}
    for r in csv.DictReader(open(L+'03_원문/mon.tsv',encoding='utf-8-sig'),delimiter='\t'):
        if r['번역'].strip(): tr[int(r['ID'][4:],16)]=r['번역'].strip()
    spans=[]; miss=set()
    for s,e,t in strings(b):
        if s in tr:
            nb,m=u2b(tr[s]); miss|=m; spans.append((s,e,nb))
    out_b=bytearray(); cur=0; marks=[]; delta=0
    for s,e,nb in spans:
        out_b+=b[cur:s]+nb; delta+=len(nb)-(e-s); marks.append((e,delta)); cur=e
    out_b+=b[cur:]
    import bisect; keys=[m[0] for m in marks]
    def mp(x):
        i=bisect.bisect_right(keys,x)-1; return x+(marks[i][1] if i>=0 else 0)
    n=(struct.unpack_from('<I',b,4)[0]-4)//4
    for i in range(n):
        o=struct.unpack_from('<I',b,4+4*i)[0]
        if 0<o<len(b): struct.pack_into('<I',out_b,4+4*i,mp(o))
    total=len(out_b)+0x200; struct.pack_into('<HH',h,2,total%512,(total+511)//512)
    open(out,'wb').write(bytes(h)+bytes(out_b))
    print('mon.dat',len(spans),'strings',len(b),'->',len(out_b),'없는글자',''.join(sorted(miss)))
    # verify
    b2=bytes(out_b); s2=strings(b2); print('strings after',len(s2),'/',len(strings(b)))
if __name__=='__main__': build(L+'02_시험패치/mon.dat')
