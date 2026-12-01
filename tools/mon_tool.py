import os,re,struct,csv
L=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
PAT=re.compile(rb'((?:[\xa1-\xf9][\x40-\x7e\xa1-\xfe]|[\x20-\x7e])+)\$\$')
def strings(b):
    out=[]
    for m in PAT.finditer(b):
        tag=b[m.start()-2:m.start()]
        if tag in (b'\xe8\x03',b'\x1e\x00'): out.append((m.start(),m.end()-2,tag))
    return out
