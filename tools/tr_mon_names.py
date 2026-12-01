import os,csv,hanja
L=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
ov=dict(l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/work/tr/mon_names_override.txt'),encoding='utf8') if '\t' in l)
p=L+'03_원문/mon.tsv'
rows=list(csv.reader(open(p,encoding='utf-8-sig'),delimiter='\t'))
fix={'拓拔':'탁발','拓跋':'탁발','寧珂':'영가','于如雪':'우여설'}
n=0
for r in rows[1:]:
    if r[1]!='이름': continue
    s=r[2]
    if s in ov: r[3]=ov[s]
    else:
        t=s
        for k,v in fix.items(): t=t.replace(k,v)
        t=hanja.translate(t,'substitution')
        t=t.replace('【','【').replace('（','(').replace('）',')')
        r[3]=t
    n+=1
csv.writer(open(p,'w',encoding='utf-8-sig',newline=''),delimiter='\t').writerows(rows)
print(n)
left=[r[3] for r in rows[1:] if r[1]=='이름' and any('一'<=c<='鿿' for c in r[3])]
print('hanzi left',left)
print(' / '.join(r[3] for r in rows[1:] if r[1]=='이름'))
fix2={'張烈':'장열','宇文拓':'우문탁','斷臂宇文拓':'외팔 우문탁'}
rows=list(csv.reader(open(p,encoding='utf-8-sig'),delimiter='\t'))
for r in rows[1:]:
    if r[1]=='이름':
        for k,v in fix2.items():
            if r[2]==k: r[3]=v
        if r[2].startswith('張烈') and r[3].startswith('장렬'): r[3]='장열'+r[3][2:]
csv.writer(open(p,'w',encoding='utf-8-sig',newline=''),delimiter='\t').writerows(rows)
