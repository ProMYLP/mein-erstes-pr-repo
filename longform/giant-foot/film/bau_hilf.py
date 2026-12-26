# setzt die allgemeinen Bausteine aus Film 2 in hilf_f.js ein
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re
P=ROOT+'/'
def hol(f,want):
    n=open(P+f).read().split('\n'); out=[]
    for w in want:
        m=[l for l in n if re.match(r'export (const|function) '+w+r'\b',l)]; assert len(m)==1,(w,len(m)); out.append(m[0])
    return out,n
a,n=hol('nessie/web/hilf_n.js',['stern','tv','bauchbinde','wasser','glanzw','platsch','denk','sag','jahr','schrei']); b,_=hol('nessie/web/dinge_n.js',['zeitung'])
lit=[l for l in n if l.startswith('Object.assign(LIT')]; assert len(lit)==1
s=open(P+'film/web/hilf_f.src.js').read(); assert s.count('//@N')==1
open(P+'film/web/hilf_f.js','w').write(s.replace('//@N','\n'.join([lit[0],'const mit=R.mit, rr=R.rr;']+a+b))); print('ok',len(a)+len(b))
