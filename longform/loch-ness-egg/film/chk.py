import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,sys; sys.path.insert(0,ROOT+'/nessie'); from script import S
D={i:t.split() for i,p,t in S}; W=ROOT+'/film/web/'
for f in range(1,6):
    s=open(W+f'shots{f}.js').read()
    for m in re.finditer(r"'([a-l]\d+):(\d+)'",s):
        i,n=m[1],int(m[2])
        if i not in D or n>=len(D[i]): print(f,i,n,'FEHLT',len(D.get(i,[])))
if len(sys.argv)>1:
    for f in sys.argv[1:]:
        s=open(W+f'shots{f}.js').read()
        for m in re.finditer(r"(on|sh)\('([a-l]\d+):(\d+)'",s): print(m[1],m[2],m[3],D[m[2]][int(m[3])],end=' | ')
