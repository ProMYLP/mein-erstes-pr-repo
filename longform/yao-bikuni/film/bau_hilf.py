# setzt die allgemeinen Bausteine aus Film 2 in hilf_y.js ein
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,io
P=ROOT+'/'
n=open(P+'nessie/web/hilf_n.js').read().split('\n'); want=['stern','tv','bauchbinde','wasser','glanzw','platsch','denk','sag','jahr']
out=[]
for w in want:
    m=[l for l in n if re.match(r'export (const|function) '+w+r'\b',l)]; assert len(m)==1,(w,len(m)); out.append(m[0])
lit=[l for l in n if l.startswith('Object.assign(LIT')]; assert len(lit)==1; out.insert(0,lit[0])
s=open(P+'film/web/hilf_y.src.js').read(); assert s.count('//@N')==1
open(P+'film/web/hilf_y.js','w').write(s.replace('//@N','\n'.join(out))); print('ok',len(out))
