# Welche echte Aufnahme spielt in welcher Zeile?  (Probe: passt jedes Geraeusch zum Text?)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,sys,glob,os; P=ROOT+'/film/'; sys.path.insert(0,P); os.chdir(P)
src=open(P+'mix.py').read(); sys.argv=['x']; i=src.index('\nV=lambda i'); g={}; exec(src[:i],g)
NM={re.search(r'(\d{4,6})',os.path.basename(x))[1]:os.path.basename(x).split('_')[0] for x in glob.glob(ROOT+'/snd/raw/*.wav') if re.search(r'(\d{4,6})',os.path.basename(x))}
LOG=[]; g['R']=lambda i,a,b,**k: ('R',i,a,b)
def play(t,x,lv,pan=0.,wet=0.,**k):
    if isinstance(x,tuple) and x[0]=='R': LOG.append((t,NM.get(str(x[1]),'?')+'_'+str(x[1]),lv,round(x[3]-x[2],2)))
g['play']=play; g['bed']=lambda i,a,b,lv,**k: LOG.append((a,'~'+NM.get(str(i),'?'),lv,round(b-a,1))); g['ST']=lambda n,lv,t,*a,**k: LOG.append((t,'*'+str(n),lv,0))
rest=src[i:]; rest=re.sub(r"exec\(open\(P\+'mix_(m|end)\.py'\)\.read\(\)\)",'pass',rest)
try: exec(rest,g)
except SystemExit: pass
import json; T=json.load(open(P+'web/timing.json'))['lines']; LOG.sort(key=lambda x:x[0]); a,b=(sys.argv+['','',''])[1:3] if 0 else (None,None)
for q,l in enumerate(T):
    e=T[q+1]['t0'] if q+1<len(T) else 1e9; s0=l['t0'] if q else -9; X=[x for x in LOG if s0-.35<=x[0]<e-.35]; o=[]
    for t,n,lv,d in X:
        k=f"{n}({lv:.0f})"; 
        if o and o[-1][0]==n: o[-1][1]+=1
        else: o.append([n,1,f'{lv:.0f}',f'{t-l["t0"]:.1f}'])
    print(l['id'],'"'+' '.join(w[0] for w in l['w'])[:88]+'"','|',' '.join(f'{n}{"x"+str(c) if c>1 else ""}[{lv}@{t}]' for n,c,lv,t in o))
