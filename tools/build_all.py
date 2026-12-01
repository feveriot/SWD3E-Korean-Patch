# 번역 TSV 전부 반영 → 02_시험패치 생성 → 게임 폴더 복사 (쨈)
import os,sys,shutil
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T)
L=os.path.dirname(T)+'/'; GAME=os.path.dirname(L.rstrip('/'))+'/'
import build_talk, build_mon
for fn in ['talk1.dat','talk2.dat','talk3.dat','talk4.dat']:
    build_talk.build(fn,L+'02_시험패치/'+fn)
build_mon.build(L+'02_시험패치/mon.dat')
for fn in ['talk1.dat','talk2.dat','talk3.dat','talk4.dat','mon.dat']:
    try: shutil.copyfile(L+'02_시험패치/'+fn,GAME+fn); print('copied',fn)
    except PermissionError: print('게임 실행 중이라 복사 못함',fn)
