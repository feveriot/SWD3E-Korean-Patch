import pickle,struct,pefile,os,bisect,re,collections
ins=pickle.load(open('ins.pkl','rb'));addrs=[i[0] for i in ins]; idx={a:k for k,a in enumerate(addrs)}
pe=pefile.PE(os.path.expanduser('~/mnt/SWD3E/swd3e.exe'));base=pe.OPTIONAL_HEADER.ImageBase;img=pe.get_memory_mapped_image()
LO,HI=0x1400f2d90,0x1400fa500
def analyze(start,maxsteps=3000):
    res=set(); seen=set(); work=[start]; steps=0
    while work and steps<maxsteps:
        a=work.pop()
        if a in seen or a not in idx: continue
        seen.add(a)
        k=idx[a]
        while True:
            steps+=1
            ad,sz,m,o=ins[k]
            if 'r12]' in o and m in('add','mov','inc','sub') and 'word ptr [r12]' in o:
                res.add(f'{m} {o.split(",")[-1].strip() if "," in o else ""}'); break
            if m=='jmp':
                if o.startswith('0x'):
                    t=int(o,16)
                    if LO<=t<HI: work.append(t)
                    else: res.add('exit:'+o)
                else: res.add('ijmp')
                break
            if m.startswith('j'):
                t=int(o,16) if o.startswith('0x') else None
                if t and LO<=t<HI: work.append(t)
            if m=='ret': res.add('ret');break
            if ad==0x1400f7770 or ad==0x1400f7769: res.add('LOOP-noadv'); break
            k+=1
    return res
if __name__=='__main__':
    for op in range(1,0xd7):
        t=base+struct.unpack_from('<I',img,0xfa504+(op-1)*4)[0]
        print(hex(op),hex(t),sorted(analyze(t)))
