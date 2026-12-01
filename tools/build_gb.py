import os,json
from fontTools.ttLib import TTCollection, TTFont
from fontTools import subset
G=os.path.expanduser('~/mnt/SWD3E'); L=G+'/SWD3E_Korean_Localization'; B=L+'/01_원본백업'; OUT=L+'/02_시험패치'
os.makedirs(OUT+'/zh-Hans',exist_ok=True)
m=json.load(open(L+'/hangul_big5_map.json',encoding='utf8'))
tb=bytearray(open(B+'/Resource/big5ToUtf8GB.bin','rb').read())
idx={bytes(tb[i:i+2]):i for i in range(0,len(tb),6)}
for ch,h in m.items():
    i=idx[bytes.fromhex(h)]; u=ch.encode(); tb[i+2:i+6]=u+b'\0'*(4-len(u))
open(OUT+'/Resource/big5ToUtf8GB.bin','wb').write(tb)
# font CS
c=TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'); f=c.fonts[2]
orig=TTFont(B+'/Resource/CS.ttf'); cm=f.getBestCmap()
gbchars={bytes(tb[i+2:i+6]).rstrip(b'\0').decode('utf8','ignore') for i in range(0,len(tb),6)}
need=set(orig.getBestCmap())|{ord(x) for x in gbchars if len(x)==1}|set(range(0xac00,0xd7a4))|set(range(0x3131,0x318f))|set(range(0x20,0x7f))
miss=[u for u in need if u not in cm]; print('missing',len(miss),[hex(u) for u in miss[:15]])
opt=subset.Options(); opt.layout_features=[]; opt.name_IDs=['*']; opt.notdef_outline=True; opt.hinting=False
s=subset.Subsetter(opt); s.populate(unicodes=[u for u in need if u in cm]); s.subset(f)
cm=f.getBestCmap()
alias={0x223c:0xff5e,0x2263:0x2261,0x2216:0x5c,0x2218:0xb7,0x2219:0xb7,0x2024:0x2025,0x203e:0xaf,0x2c6:0x5e,0x2cd:0x5f,0x305:0xaf,0x308:0xa8}
for a,b in alias.items():
    if a not in cm and b in cm:
        for t in f['cmap'].tables:
            if t.isUnicode() and t.format in (4,12): t.cmap[a]=cm[b]
f['hhea'].ascent=880; f['hhea'].descent=-120; f['hhea'].lineGap=0
o=f['OS/2']; o.sTypoAscender=880; o.sTypoDescender=-120; o.sTypoLineGap=0; o.usWinAscent=880; o.usWinDescent=120
f.save(OUT+'/Resource/CS.ttf')
t=open(B+'/zh-Hans/StringDB.txt','r',encoding='utf-8-sig').read() if os.path.exists(B+'/zh-Hans/StringDB.txt') else open(G+'/zh-Hans/StringDB.txt','r',encoding='utf-8-sig').read()
rep={'1647':'게임 시작','1648':'진행 불러오기','1617':'불러오기','1620':'나가기','1623':'게임 종료','1092':'계속'}
lines=t.split('\n')
for k,l in enumerate(lines):
    p=l.split(' ',1)
    if p[0] in rep: lines[k]=p[0]+' '+rep[p[0]]+('\r' if l.endswith('\r') else '')
open(OUT+'/zh-Hans/StringDB.txt','w',encoding='utf-8-sig',newline='').write('\n'.join(lines))
print('ok')
