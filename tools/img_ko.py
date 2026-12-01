import os,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/mnt/SWD3E/SWD3E_Korean_Localization/01_원본백업/Resource/')
OUT=os.path.expanduser('~/mnt/SWD3E/SWD3E_Korean_Localization/02_시험패치/Resource/')
FONT=os.path.expanduser('~/work/fonts/SongMyung-Regular.ttf')
LIGHT=dict(fill=(246,240,222),stroke=(28,18,8))
DARK=dict(fill=(38,24,10),stroke=(226,204,150))
def process(fn,boxes,mode,texts,size,vertical=False,sw=2,style=None,outname=None):
    src=R+fn
    im=Image.open(src).convert('RGBA'); a=np.array(im); rgb=a[:,:,:3].copy(); alpha=a[:,:,3]
    lum=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY).astype(int)
    mask=np.zeros(lum.shape,np.uint8)
    for (x0,y0,x1,y1) in boxes:
        sub=lum[y0:y1,x0:x1]
        if mode=='light': m=(sub>165)
        elif mode=='dark': m=(sub<95)
        else: m=(sub>190)|(sub<85)
        m=m.astype(np.uint8)*255
        m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=2 if mode!='dark' else 1)
        mask[y0:y1,x0:x1]|=m
    bgr=cv2.cvtColor(rgb,cv2.COLOR_RGB2BGR)
    inp=cv2.inpaint(bgr,mask,4,cv2.INPAINT_TELEA)
    rgb2=cv2.cvtColor(inp,cv2.COLOR_BGR2RGB)
    out=Image.fromarray(np.dstack([rgb2,alpha]),'RGBA')
    d=ImageDraw.Draw(out); st=style or (LIGHT if mode=='light' else DARK if mode=='dark' else LIGHT)
    for (x0,y0,x1,y1),t in zip(boxes,texts):
        f=ImageFont.truetype(FONT,size)
        if vertical:
            cy=(y0+y1)/2; n=len(t); step=size*1.02
            for i,ch in enumerate(t):
                yy=cy+(i-(n-1)/2)*step
                d.text(((x0+x1)/2,yy),ch,font=f,anchor='mm',fill=st['fill'],stroke_width=sw,stroke_fill=st['stroke'])
        else:
            s=size
            while True:
                f=ImageFont.truetype(FONT,s); w=d.textlength(t,font=f)
                if w<=(x1-x0)+2 or s<9: break
                s-=1
            d.text(((x0+x1)/2,(y0+y1)/2+1),t,font=f,anchor='mm',fill=st['fill'],stroke_width=sw,stroke_fill=st['stroke'])
    os.makedirs(OUT,exist_ok=True); out.save(OUT+(outname or fn))
    return out
def variants(base):
    vs=[base]
    for suf in ('Click','Sel','N'):
        f=base.replace('.png',suf+'.png')
        if os.path.exists(R+f): vs.append(f)
    return vs
JOBS=[]
def job(base,*a,**k):
    for f in variants(base): JOBS.append((f,a,k))
sysb=(3,18,47,48)
for f,t in [('SysSave.png','저장'),('SysLoad.png','읽기'),('SysJournal.png','기록'),('SysSetting.png','설정'),('SysExit.png','닫기')]:
    job(f,[sysb],'light',[t],19)
for f,t in [('ItemF1.png','사용'),('ItemF2.png','정리'),('ItemF3.png','버림')]:
    job(f,[(5,18,50,48)],'light',[t],20)
for f,t in [('AcceptIcon.png','확인'),('AutoON.png','자동'),('AutoOFF.png','자동'),('Retreat.png','도주')]:
    job(f,[(10,8,78,44)],'light',[t],24)
book=['천신','마신','선령','신수','마수','요령','정괴','귀혼','활시','생물','인족']
for i,t in enumerate(book,1):
    JOBS.append((f'BookT{i:02d}.png',([(5,3,37,51)],'both',[t],19),dict(vertical=True,sw=2,style=DARK)))
    JOBS.append((f'BookT{i:02d}Sel.png',([(5,3,37,51)],'both',[t],19),dict(vertical=True,sw=1,style=LIGHT)))
tabs=['신품','회복','보조','법보','장비','활물','기타']
for i,t in enumerate(tabs,1):
    JOBS.append((f'ItemTab{i}.png',([(4,3,36,51)],'both',[t],19),dict(vertical=True,sw=2,style=DARK)))
    JOBS.append((f'ItemTab{i}Sel.png',([(4,3,36,51)],'both',[t],19),dict(vertical=True,sw=1,style=LIGHT)))
JOBS.append(('BotlItem.png',([(4,3,38,51)],'both',['물품'],19),dict(vertical=True,sw=2,style=DARK)))
if os.path.exists(R+'BotlItemSel.png'): JOBS.append(('BotlItemSel.png',([(4,3,38,51)],'both',['물품'],19),dict(vertical=True,sw=2,style=LIGHT)))
for f in variants('BotlPreview.png'): JOBS.append((f,([(7,4,64,32)],'light',['미리보기'],14),dict(sw=2)))
for f in variants('Buy.png'): JOBS.append((f,([(7,28,21,44)],'light',['사'],11),dict(sw=1)))
for f in variants('Sell.png'): JOBS.append((f,([(7,28,21,44)],'light',['팔'],11),dict(sw=1)))
JOBS.append(('EquipTop.png',([(4,10,53,42),(124,10,172,42),(243,10,292,42)],'light',['공격','방어','민첩'],22),dict(sw=2)))
JOBS.append(('shopTitle.png',([(66,1,110,34),(168,1,212,34),(228,1,272,34),(288,1,334,34)],'both',['물품','단가','수량','보유'],19),dict(sw=2,style=DARK)))
if __name__=='__main__':
    n=0
    for f,a,k in JOBS:
        if os.path.exists(R+f): process(f,*a,**k); n+=1
        else: print('missing',f)
    print('done',n)
