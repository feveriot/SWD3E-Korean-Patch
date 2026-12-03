# SWD3E exe 패치 빌더 (쨈) — 원본 exe에서 모든 패치를 다시 적용해 02_시험패치/swd3e.exe 생성
import os,struct,keystone,capstone
T=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(T)+'/'
IB=0x140000000
d=bytearray(open(L+'01_원본백업/swd3e.exe','rb').read())
import pefile; pe=pefile.PE(data=bytes(d))
def off(va): return pe.get_offset_from_rva(va-IB)
def patch(va,old,new):
    o=off(va); assert d[o:o+len(old)]==old,(hex(va),d[o:o+len(old)].hex()); d[o:o+len(new)]=new
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_64)
def asm(src,va): b,_=ks.asm(src,va); return bytes(b)
# ---- 새 섹션 .koqol (RWX) ----
SEC_RVA=0x2b4000; SEC=IB+SEC_RVA; RAW=len(d); SZ=0x1000
DATA=SEC          # 데이터
CODE=SEC+0x100    # 코드
ISKEY=0x140129730; GETSTR=0x140132e70; TOAST=0x1400cabb0; RAND=0x14006ccd0
# 데이터 배치
cfg_exp=DATA+0x00; cfg_money=DATA+0x04; cfg_enc=DATA+0x08
cfg_spd=DATA+0x0C  # 프레임 시간 시프트(0=보통,1=2배,2=4배)
idx=DATA+0x10      # 4바이트: enc,money,exp,spd 인덱스
prev=DATA+0x14     # 4바이트: 이전 키 상태
tbl_enc=DATA+0x20  # dword×4: 100,25,200,2000000000
tbl_money=DATA+0x30 # dword×3: 0,2,4
tbl_exp=DATA+0x40   # dword×3: 0,100,300
tbl_spd=DATA+0x50   # dword×3: 0,1,2
cur_id=DATA+0x18    # 지금 띄우는 안내 문구 ID
tcnt=DATA+0x1C      # 안내를 더 띄울 남은 프레임 수(80프레임×속도배수)
KBOBJ=0x14017db90; FRAMET=0x1401f858c
data=bytearray(0x100)
struct.pack_into('<III',data,0,0,0,100)
struct.pack_into('<4I',data,0x20,100,25,200,0)
struct.pack_into('<3I',data,0x30,0,2,4)
struct.pack_into('<3I',data,0x40,0,100,300)
struct.pack_into('<3I',data,0x50,0,1,2)
def key_block(i,sc,n,tbl,cfg,msgbase):
    return f'''
    mov rcx, rbx
    mov edx, {sc}
    call {ISKEY}
    test al, al
    setne al
    lea rdi, [rip+{hex(prev+i)}-$]
    mov cl, byte ptr [rdi]
    mov byte ptr [rdi], al
    test al, al
    jz k{i}_end
    test cl, cl
    jnz k{i}_end
    movzx eax, byte ptr [rip+{hex(idx+i)}-$]
    inc eax
    cmp eax, {n}
    jb k{i}_ok
    xor eax, eax
k{i}_ok:
    mov byte ptr [rdi-4], al
    mov r12d, eax
    lea rdx, [rip+{hex(tbl)}-$]
    mov edx, dword ptr [rdx+rax*4]
    mov dword ptr [rip+{hex(cfg)}-$], edx
    lea ecx, [r12+{msgbase}]
    mov dword ptr [rip+{hex(cur_id)}-$], ecx
    movzx ecx, byte ptr [rip+{hex(cfg_spd)}-$]
    mov edx, 80
    shl edx, cl
    mov dword ptr [rip+{hex(tcnt)}-$], edx
k{i}_end:
'''
# keystone의 rip 상대 표기 대신 절대주소 + rip 사용을 위해 [rip+X-$] 를 치환
def fix(src):
    import re
    return re.sub(r'\[rip\+(0x[0-9a-f]+)-\$\]',lambda m:f'[{m.group(1)}]',src)
code_src=f'''
hk:
    push rbx
    push rdi
    push r12
    push rax
    sub rsp, 0x28
    lea rbx, [{hex(KBOBJ)}]
''' + key_block(0,0x3f,4,tbl_enc,cfg_enc,1690) + key_block(1,0x40,3,tbl_money,cfg_money,1694) + key_block(2,0x43,3,tbl_exp,cfg_exp,1697) + key_block(3,0x42,3,tbl_spd,cfg_spd,1700) + f'''
    mov edx, dword ptr [{hex(tcnt)}]
    test edx, edx
    jz no_toast
    dec edx
    mov dword ptr [{hex(tcnt)}], edx
    mov ecx, dword ptr [{hex(cur_id)}]
    call {GETSTR}
    mov rcx, rax
    call {TOAST}
no_toast:
    mov edx, dword ptr [{hex(FRAMET)}]
    test edx, edx
    jnz ft_ok
    mov edx, 16
ft_ok:
    movzx ecx, byte ptr [{hex(cfg_spd)}]
    shr edx, cl
    mov ecx, edx
    add rsp, 0x28
    pop rax
    pop r12
    pop rdi
    pop rbx
    ret
enc_stub:
    mov ecx, dword ptr [{hex(cfg_enc)}]
    test ecx, ecx
    jz enc_zero
    jmp {RAND}
enc_zero:
    mov eax, 0x7fffffff
    ret
wasd:
    mov rcx, rax
    movzx eax, byte ptr [rcx+rbx]
    lea edx, [rbx-0x4f]
    cmp edx, 3
    ja wd
    lea r8, [rip+wtbl]
    movzx edx, byte ptr [r8+rdx]
    or al, byte ptr [rcx+rdx]
wd:
    neg al
    sbb al, al
    and al, 0x80
    add rsp, 0x20
    pop rbx
    ret
wtbl:
    .byte 7,4,0x16,0x1a
'''
code=asm(fix(code_src),CODE)
# 라벨 주소 찾기: 재조립으로 오프셋 계산
def label_addr(lbl):
    pre=fix(code_src).split(lbl+':')[0]
    return CODE+len(asm(pre,CODE)) if pre.strip() else CODE
HK=label_addr('hk'); ENC=label_addr('enc_stub'); WASD=label_addr('wasd')
sec=bytearray(SZ); sec[0:0x100]=data; sec[0x100:0x100+len(code)]=code
# 섹션 헤더 추가
nsec=pe.FILE_HEADER.NumberOfSections; sh=pe.sections[-1].get_file_offset()+40
hdr=struct.pack('<8sIIIIIIHHI',b'.koqol\x00\x00',SZ,SEC_RVA,SZ,RAW,0,0,0,0,0xE0000020)
d[sh:sh+40]=hdr
fh=pe.FILE_HEADER.get_file_offset(); struct.pack_into('<H',d,fh+2,nsec+1)
oh=pe.OPTIONAL_HEADER.get_file_offset(); struct.pack_into('<I',d,oh+56,SEC_RVA+SZ)  # SizeOfImage
d+=sec
# ---- 코드 패치 ----
patch(0x1400ef490,bytes.fromhex('488bc4'),bytes.fromhex('c39090'))            # 시작 로고 생략
patch(0x1400d0f88,bytes.fromhex('0fb705'),bytes.fromhex('31c00f1f440000'))      # 글자 지연값 0
# 대사 전체 즉시 표시 (2026-12-02 수정): 예전엔 0x1400fcd24 je를 nop → 넘김(스킵) 모드가 매 프레임 켜져 대사가 저절로 넘어감.
# 이제 글자 대기값 [rbx+0x32]=0x8fff만 매 프레임 넣고, 스킵 플래그(r12b·0x1401f93f8)는 원래 조건(je)대로 둠 → 키를 눌러야 넘어감
_fs=0x1400fcd24
_new=asm('mov word ptr [rbx+0x32],0x8fff; je L; mov r12b,1; mov dword ptr [0x1401f93f8],1; mov dword ptr [rsp+0x68],r12d; jmp 0x1400fcd48; L: mov r12d,dword ptr [rsp+0x68]',_fs)
assert len(_new)<=0x24,len(_new)
patch(_fs,bytes.fromhex('741db8ff8f000041b40166894332c705bcc60f00010000004489642468eb05448b642468'),_new+b'\x90'*(0x24-len(_new)))
patch(0x14012977f,bytes.fromhex('0fb60403'),asm(f'jmp {WASD}',0x14012977f))    # WASD
# F6~F9 단축키: 예전엔 Ctrl+F9 검사 자리(0x1400be2b3)에 걸어 Ctrl을 눌러야만 동작했음 → 매 프레임 도는 메인 루프 프레임 대기 계산 자리로 이동
patch(0x140130f3d,bytes.fromhex('8b0d49760c00'),asm(f'call {HK}',0x140130f3d)+b'\x90')
patch(0x14012d052,bytes.fromhex('448d4207'),bytes.fromhex('448d4203'))   # 수직동기 끔(VSYNC 플래그 제거) → 4배속이 60Hz에 막히지 않게
def rip_disp(va,target,length=7): return struct.pack('<i',target-(va+length))
o=off(0x140095281); assert d[o:o+3]==bytes.fromhex('0fb705'); d[o+3:o+7]=rip_disp(0x140095281,cfg_exp)     # 경험치 보너스%
o=off(0x1400952cb); assert d[o:o+3]==bytes.fromhex('0fb705'); d[o+3:o+7]=rip_disp(0x1400952cb,cfg_money)   # 은냥 배수
patch(0x1400c8992,bytes.fromhex('b964000000'+'48c1e608'+'e8'),asm('shl rsi,8',0x1400c8992)+asm(f'call {ENC}',0x1400c8996)+b'\x90'*5)
open(L+'02_시험패치/swd3e.exe','wb').write(d)
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_64)
print('HK',hex(HK),'ENC',hex(ENC),'WASD',hex(WASD),'code',len(code))
for va in (0x140130f3d,0x14012d052,0x1400c8992,0x140095281,0x1400952cb,0x14012977f):
    o=off(va); i=list(md.disasm(bytes(d[o:o+12]),va))[:2]; print([ (hex(x.address),x.mnemonic,x.op_str) for x in i])
