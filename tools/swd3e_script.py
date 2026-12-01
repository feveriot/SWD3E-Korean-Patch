# SWD3E talk*.dat script decoder (쨈, 2026-11-09)
import struct
TEXT={1,2,3,4,5,6,0x59,0x5a,0x7d,0xab,0xad}
FIX={0x07:2,0x08:4,0x09:2,0x0a:6,0x0b:6,0x0c:8,0x0d:4,0x0e:4,0x0f:6,0x10:8,0x11:8,0x12:4,0x13:2,
0x15:8,0x16:8,0x19:4,0x1a:4,0x1b:14,0x1c:6,0x1d:6,0x1e:6,0x1f:6,0x20:10,0x21:10,0x22:4,0x23:8,0x24:8,
0x25:2,0x26:4,0x27:4,0x28:8,0x2a:2,0x2b:2,0x2c:6,0x2d:6,0x2e:4,0x2f:4,0x30:4,0x31:4,0x32:10,0x33:2,0x34:16,
0x35:2,0x36:6,0x37:4,0x38:4,0x39:4,0x3a:10,0x3b:4,0x3c:2,0x3d:2,0x3e:18,0x40:2,0x41:4,0x42:16,0x43:4,0x44:4,
0x45:4,0x46:10,0x47:6,0x48:4,0x49:8,0x4a:2,0x4b:4,0x4c:6,0x4d:6,0x4e:4,0x4f:16,0x50:2,0x51:10,0x52:6,0x53:16,
0x54:6,0x55:10,0x56:10,0x58:4,0x5b:4,0x5c:4,0x5d:4,0x5e:2,0x5f:2,0x61:2,0x62:4,0x63:4,0x64:6,0x65:4,0x66:6,
0x67:6,0x68:6,0x69:2,0x6a:4,0x6b:6,0x6c:6,0x6e:6,0x6f:6,0x70:2,0x71:6,0x72:8,0x73:4,0x75:6,0x76:4,0x77:4,
0x78:10,0x79:2,0x7a:2,0x7b:10,0x7c:2,0x7e:10,0x7f:10,0x80:6,0x81:8,0x82:8,0x83:6,0x84:8,0x86:10,0x87:2,0x88:6,
0x89:2,0x8a:14,0x8b:4,0x8c:6,0x8d:6,0x8e:8,0x8f:2,0x90:4,0x91:6,0x92:6,0x93:2,0x94:2,0x95:2,0x96:6,0x97:10,
0x98:2,0x99:10,0x9a:4,0x9b:2,0x9c:2,0x9d:8,0x9e:2,0x9f:2,0xa0:2,0xa1:4,0xa2:4,0xa3:8,0xa4:8,0xa5:10,0xa6:10,
0xa7:8,0xa8:8,0xaa:2,0xac:2,0xae:6,0xaf:2,0xb0:2,0xb1:2,0xb2:4,0xb3:10,0xb4:2,0xb5:8,0xb6:8,0xb7:8,0xb8:12,0xb9:12,
0xba:10,0xbb:10,0xbc:6,0xbd:6,0xbe:6,0xbf:4,0xc0:2,0xc1:12,0xc2:8,0xc3:8,0xc4:2,0xc5:8,0xc6:8,0xc7:8,0xc8:12,
0xc9:12,0xca:12,0xcc:12,0xcd:2,0xce:4,0xcf:6,0xd0:6,0xd1:4,0xd2:2,0xd3:2,0xd4:2,0xd5:14,0xd6:2,
0x3fff:2,0x402:2,0x401:2}
# absolute (body-relative) dword pointer field offsets
PTR={0x0f:[2],0x10:[4],0x11:[4],0x15:[4],0x16:[4],0x20:[6],0x21:[6],0xb8:[8],0xb9:[8],0x23:[4],0x24:[4],
0x6e:[2],0x6f:[2],0x7e:[6],0x7f:[6],0x81:[4],0x82:[4],0xa7:[4],0xa8:[4],0x8a:[10],0xa3:[4],0xa4:[4],
0xa5:[6],0xa6:[6],0xba:[6],0xbb:[6],0xc1:[8],0xc8:[8],0xc9:[8],0xca:[8],0xd5:[10],0xcc:[8],0xcf:[2]}
def u16(b,p): return struct.unpack_from('<H',b,p)[0]
def u32(b,p): return struct.unpack_from('<I',b,p)[0]
def insn(b,pc):
    """return (op,size,ptr_offsets(list of byte offsets in insn),text_span or None)"""
    op=u16(b,pc)&0x3fff
    if op in TEXT:
        e=b.find(b'%Q',pc+2)
        if e<0: raise ValueError('no %%Q at %x'%pc)
        hl={1:6,2:6,3:14,4:14,5:14,6:14,0x59:10,0x5a:10}.get(op,2)
        return op,e+2-pc,[],(pc+hl,e)
    if op in (0x60,0xc2):
        e=b.find(b'%Q',pc+2); return op,e+2-pc,[],None
    if op in (0x14,0xa9):
        n=u16(b,pc+2)&0x3fff; return op,4+n*(6 if op==0x14 else 12),[],None
    if op in (0x17,0x18):
        p=pc+2
        while u16(b,p)!=0xff00: p+=2
        return op,p+6-pc,[p+2-pc],None
    if op==0x3f:
        p=pc+4
        while u16(b,p)!=0xff00: p+=2
        return op,p+2-pc,[],None
    if op==0x6d: return op,(u16(b,pc+2)+2)*2,[],None
    if op==0x74: return op,u16(b,pc+2)*6+4,[],None
    if op==0x85:
        p=pc+2
        while u16(b,p)!=0: p+=2
        return op,p+2-pc,[],None
    if op in (0xcb,0x57,0x29):
        p=pc+(6 if op==0xcb else 2)
        ptrs=[]
        while u32(b,p)!=0xff00ff00 and u32(b,p)<len(b) and (u32(b,p)&0xffff)!=0xff00: ptrs.append(p-pc); p+=4
        if u32(b,p)==0xff00ff00: p+=4
        return op,p-pc,ptrs,None
    if op in FIX: return op,FIX[op],PTR.get(op,[]),None
    raise ValueError('unknown op %x at %x'%(op,pc))
def load(path):
    d=open(path,'rb').read(); b=d[0x200:]
    n=(u32(b,4)-4)//4
    offs=list(struct.unpack_from('<%dI'%n,b,4))
    return d[:0x200],b,offs

TERMINAL={0x0f,0xa1,0x29,0x57,0x3fff,0x9e,0x9f,0xcd,0xcb}
def flow(b,entries):
    """decode reachable code. returns dict pc->(op,size,ptrs,text), errors list"""
    code={}; errs=[]; work=list(entries)
    while work:
        pc=work.pop()
        while 0<=pc<len(b) and pc not in code:
            try: op,sz,ptrs,t=insn(b,pc)
            except Exception as e: errs.append((pc,str(e))); break
            code[pc]=(op,sz,ptrs,t)
            for po in ptrs:
                tg=u32(b,pc+po)
                if tg<len(b): work.append(tg)
                else: errs.append((pc,'ptr out %x'%tg))
            if op in TERMINAL: break
            pc+=sz
    return code,errs

def rebuild(header,b,offs,code,repl):
    """repl: dict text_start(pc of text span start) -> new bytes for span (between header and %Q)"""
    spans=[]
    for pc,(op,sz,ptrs,t) in code.items():
        if t and t[0] in repl: spans.append((t[0],t[1],repl[t[0]]))
    spans.sort()
    out=bytearray(); cur=0; marks=[]  # (old_pos, delta_after)
    delta=0
    import bisect
    for s,e,nb in spans:
        out+=b[cur:s]; out+=nb; delta+=len(nb)-(e-s); marks.append((e,delta)); cur=e
    out+=b[cur:]
    keys=[m[0] for m in marks]
    def mp(x):
        i=bisect.bisect_right(keys,x)-1
        # positions strictly inside a replaced span are invalid
        return x+(marks[i][1] if i>=0 else 0)
    # spans: position at span end e maps to e+delta(after) ; start s maps unchanged relative to previous
    for pc,(op,sz,ptrs,t) in code.items():
        npc=mp(pc)
        for po in ptrs:
            v=u32(b,pc+po)
            if v<len(b): struct.pack_into('<I',out,npc+po,mp(v))
    for i,o in enumerate(offs):
        if 4<o<len(b): struct.pack_into('<I',out,4+4*i,mp(o))
    h=bytearray(header); total=len(out)+0x200
    struct.pack_into('<HH',h,2,total%512,(total+511)//512)
    return bytes(h)+bytes(out),mp

def extents(b,code,loads):
    """max byte extent of straight-line code from each load point (must stay < 0x8000)"""
    res={}
    for L in loads:
        pc=L; mx=L
        seen=0
        while pc in code and seen<200000:
            op,sz,ptrs,t=code[pc]; mx=pc+sz; seen+=1
            if op in TERMINAL: break
            pc+=sz
        res[L]=mx-L
    return res
def verify(old_b,old_code,new_b,new_code,mp):
    bad=0
    for pc,(op,sz,ptrs,t) in old_code.items():
        n=new_code.get(mp(pc))
        if not n or n[0]!=op: bad+=1; continue
        for po in ptrs:
            v=u32(old_b,pc+po)
            if v<len(old_b) and u32(new_b,mp(pc)+po)!=mp(v): bad+=1
    return bad
