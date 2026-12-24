# Stimme je Short zusammensetzen: alte Zeilen aus dem langen Film + neue Zeilen -> voice_<k>.wav + web/timing_<k>.json
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,sys,numpy as np,scipy.io.wavfile as wf,subprocess
from scipy.signal import resample_poly,butter,sosfiltfilt,sosfilt
P=ROOT+'/'; K=P+'kurz/'; sys.path.insert(0,K); from zeilen import N; SR=48000
TL={l['id']:l for l in json.load(open(P+'long/web/timing.json'))['lines']}; _,LV=wf.read(P+'long/voice.wav',mmap=True)
band=lambda x,sr: sosfiltfilt(butter(2,[180,6500],btype='band',fs=sr,output='sos'),x)
def lvl(x,sr):
    y=band(x,sr); m=int(.1*sr); b=np.array([(y[k:k+int(.4*sr)]**2).mean() for k in range(0,max(1,len(y)-int(.4*sr)),m)]); return np.sqrt(b[b>b.max()*.1].mean())
# (neue id, Quelle, Pause davor, {Extra-Pause nach Wort n}, Wort von, Wort bis)
PLAN={
'a':[('a1','A1',.12,{9:.22}),('a2','A2',.30,{}),('a3','g3',.30,{}),('a4','A4',.32,{}),('a5','g5',.25,{}),('a6','g6',.35,{}),('a7','g7',.35,{}),('a8','g8',.32,{}),('a9','A9',.28,{}),('a10','A10',.45,{}),('a11','A11',.75,{})],
'b':[('b1','B1',.12,{}),('b2','h4',.38,{}),('b3','B3',.65,{}),('b4','d9',.32,{}),('b5','d10',.38,{}),('b6','d11',1.75,{}),('b7','B7',.45,{}),('b8','B8',.50,{})],
'c':[('c1','C1',.12,{}),('c2','C2',.38,{}),('c3','f3',.35,{}),('c4','f4',.40,{}),('c5','C5',.30,{}),('c6','f6',.35,{},7,None),('c7','f7',.32,{}),('c8','f8',.38,{}),('c9','C9',.45,{}),('c10','C10',.60,{})]}
SWAP={'a': {'a4': {1: '1314,', 2: ''}}, 'b': {}, 'c': {'c8': {11: '2,000', 12: ''}}}
TAIL=dict(a=3.0,b=3.0,c=3.0)
def old(i,w0=0,w1=None):
    l=TL[i]; W=l['w'][w0:w1]; t0=l['t0'] if w0==0 else (l['w'][w0-1][2]+W[0][1])/2; t1=l['t1'] if w1 is None else W[-1][2]+.06; x=np.asarray(LV[int(t0*SR):int(t1*SR)]).astype(np.float64)/32768; n=int(.012*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x,[[w,a-t0,b-t0] for w,a,b in W]
def new(i,ref):
    a=json.load(open(K+f'al/{i}.json')); sr,x=wf.read(a['f']); x=x.astype(np.float64)/(32768 if x.dtype==np.int16 else 1); x=x[a['a']:a['b']]; TX=N[i].split(); w=[list(q) for q in a['w']]
    n=int(.012*sr); x[:n]*=np.linspace(0,1,n); m=int(.05*sr); x[-m:]*=np.linspace(1,0,m)
    e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/(.02*sr),'same')); qz=20*np.log10(e/e.max()+1e-9)<-31; sil=[]; st=None     # Wortgrenzen auf Sprechpausen einrasten
    for k in range(0,len(qz),96):
        if qz[k] and st is None: st=k
        if not qz[k] and st is not None: ((k-st)/sr>.11 and st>.1*sr) and sil.append((st/sr,k/sr)); st=None
    used=set()
    for s0,s1 in sorted(sil,key=lambda q:q[0]-q[1]):
        c=[(abs((w[k][1]+w[k+1][0])/2-(s0+s1)/2)-(.30 if TX[k][-1] in '.,?!' else 0)-(.1 if w[k+1][0]-w[k][1]>.05 else 0),k) for k in range(len(w)-1) if k not in used]
        if not c: continue
        d,k=min(c)
        if d<.42:
            used.add(k); w[k][1]=max(w[k][0]+.04,s0); w[k+1][0]=s1
            for y in range(k,0,-1):
                if w[y][0]>=w[k][1]-.03*(k-y+1): w[y][0]=w[k][1]-.04*(k-y+1); w[y-1][1]=min(w[y-1][1],w[y][0])
            for y in range(k+1,len(w)): w[y][0]=max(w[y][0],w[y-1][1] if y>k+1 else s1); w[y][1]=max(w[y][1],w[y][0]+.06)
    x=x*np.clip(ref/lvl(x,sr),.4,2.6); return resample_poly(x,SR,sr),[[t,u,v] for t,(u,v) in zip(TX,w)]
KEEP={('a6',2):.50,('a6',6):.45,('a6',9):1.0,('b2',19):.60,('c3',2):1.30,('c7',9):.95,('c7',11):.80,('c7',16):.60,('c7',18):.55}; GAPMAX=.36
def straff(i,x,w):      # lange Pausen im Satz kuerzen
    n=int(.02*SR); e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); q=e<e.max()*10**(-33/20); runs=[]; st=None
    for k in range(0,len(q),96):
        if q[k] and st is None: st=k
        if not q[k] and st is not None: runs.append((st,k)); st=None
    for a,b in reversed(runs):
        if a<.15*SR or b>len(x)-.05*SR: continue
        mid=(a+b)/2/SR; idx=sum(1 for z in w if z[1]<mid-.02)-1; G=KEEP.get((i,idx),GAPMAX)
        if (b-a)/SR<G+.06: continue
        c0,c1=int(a+G*SR*.5),int(b-G*SR*.5); f=int(.008*SR); L,R=x[:c0].copy(),x[c1:].copy(); L[-f:]*=np.linspace(1,0,f); R[:f]*=np.linspace(0,1,f); x=np.concatenate([L,R]); d=(c1-c0)/SR; mv=lambda t: t if t<=c0/SR else max(c0/SR,t-d); w=[[z[0],mv(z[1]),mv(z[2])] for z in w]
    return x,w
ref=np.median([lvl(old(i)[0],SR) for i in ('g3','g5','g6','g7','g8','h4','d9','d10','d11','f3','f4','f7','f8')])
for k in (sys.argv[1:] or 'abc'):
    t=0; out=[]; L=[]
    for q in PLAN[k]:
        i,s,p,gap=q[:4]; x,w=(new(s,ref) if s[0].isupper() else old(s,*(q[4:] or ())))
        x,w=straff(i,x,w)
        for n,z in sorted(gap.items(),reverse=True):
            u,v=w[n][2]-.03,max(w[n][2]+.03,w[n+1][1]); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); q0,q1=int(u*SR),int(v*SR); c=q0+int(np.argmin(e[q0:q1])); x=np.concatenate([x[:c],np.zeros(int(z*SR)),x[c:]]); w=[[a,b,d] if j<=n else [a,b+z,d+z] for j,(a,b,d) in enumerate(w)]
        t+=p; out.append((int(t*SR),x)); d=len(x)/SR; L.append(dict(id=i,p=p,t0=round(t,3),t1=round(t+d,3),w=[[a,round(t+b,3),round(t+c,3)] for a,b,c in w])); t+=d
    END=round(t+TAIL[k],3); v=np.zeros(int(END*SR))
    for s,x in out: v[s:s+len(x)]+=x
    wf.write(K+f'voice_{k}.wav',SR,(np.clip(v,-1,1)*32767).astype(np.int16)); old_=json.load(open(K+f'web/timing_{k}.json')) if os.path.exists(K+f'web/timing_{k}.json') else {}
    json.dump(dict(end=END,lines=L,swap=SWAP[k] if 'SWAP' in globals() else old_.get('swap',{})),open(K+f'web/timing_{k}.json','w')); print(k,'Laenge',END,'s;',' '.join(f"{l['id']}@{l['t0']:.1f}" for l in L))
