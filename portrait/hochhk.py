# Hochkant-Bilder scharf vergroessern: python hochhk.py <quelle.png>=<short>/<name> ...
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,time; sys.path.insert(0,ROOT+'/longform/winter-1314/ml'); K=ROOT+'/portrait/'
from up import up
for a in sys.argv[1:]:
    q,z=a.split('='); s,n=z.split('/'); t=time.time(); aus=K+s+'/web/bgx/'+n+'.jpg'; tmp=aus+'.neu.jpg'; up(K+'voll/'+q,tmp,1440,2560); os.replace(tmp,aus); print(z,round(time.time()-t,1),flush=True)
print('hoch fertig',flush=True)
