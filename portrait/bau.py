# Stimme eines Hochkant-Shorts: Zeilen aus dem Film (gleiche Kennung, Wortnummern bleiben) + neue Zeilen -> <short>/voice.wav + web/timing.json
#   python3 bau.py e1 e2 ...
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,sys,numpy as np,scipy.io.wavfile as wf
from scipy.signal import resample_poly,butter,sosfiltfilt
P=ROOT+'/'; K=P+'portrait/'; sys.path.insert(0,K); from zeilen import N; from plan import PLAN,KEEP; SR=48000; GAPMAX=.38
band=lambda x,sr: sosfiltfilt(butter(2,[180,6500],btype='band',fs=sr,output='sos'),x)
def lvl(x,sr):
    y=band(x,sr); m=int(.1*sr); b=np.array([(y[k:k+int(.4*sr)]**2).mean() for k in range(0,max(1,len(y)-int(.4*sr)),m)]); return np.sqrt(b[b>b.max()*.1].mean())
FL={}
def film(f):
    if f not in FL: FL[f]=({l['id']:l for l in json.load(open(P+'longform/'+f+'/film/web/timing.json'))['lines']},wf.read(P+'longform/'+f+'/film/voice.wav',mmap=True)[1])
    return FL[f]
def old(f,i,w0=0,w1=None):
    T,V=film(f); l=T[i]; W=l['w'][w0:w1]; t0=l['t0'] if w0==0 else (l['w'][w0-1][2]+W[0][1])/2; t1=l['t1'] if w1 is None else W[-1][2]+.06
    if w1 is not None and w1<len(l['w']): t1=min(t1,(W[-1][2]+l['w'][w1][1])/2) if l['w'][w1][1]>W[-1][2]+.02 else W[-1][2]+.02
    x=np.asarray(V[int(t0*SR):int(t1*SR)]).astype(np.float64)/32768; x=x.mean(1) if x.ndim>1 else x; n=int(.012*SR); x[:n]*=np.linspace(0,1,n); m=int(.03*SR); x[-m:]*=np.linspace(1,0,m); return x,[[a,max(0,b-t0),c-t0] for a,b,c in W]
def new(i,ref):
    if not os.path.exists(K+f'al/{i}.json'):      # noch nicht gesprochen: geschaetzte Zeiten, Stille
        TX=N[i].split(); w=[]; u=0
        for z in TX: d=.11+.055*len(z); w.append([z,u,u+d]); u+=d+(.30 if z[-1] in '.?!' else .12 if z[-1]==',' else 0)
        print('  geschaetzt:',i); return np.zeros(int((w[-1][2]+.05)*SR)),w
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

def straff(i,x,w):      # lange Pausen im Satz kuerzen
    n=int(.02*SR); e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); q=e<e.max()*10**(-33/20); runs=[]; st=None
    for k in range(0,len(q),96):
        if q[k] and st is None: st=k
        if not q[k] and st is not None: runs.append((st,k)); st=None
    for a,b in reversed(runs):
        if a<.15*SR or b>len(x)-.05*SR: continue
        mid=(a+b)/2/SR; idx=sum(1 for z in w if z[1]<mid-.02)-1; g=KEEP.get((i,idx),GAPMAX)
        if (b-a)/SR<g+.06: continue
        c0,c1=int(a+g*SR*.5),int(b-g*SR*.5); f=int(.008*SR); L,R=x[:c0].copy(),x[c1:].copy(); L[-f:]*=np.linspace(1,0,f); R[:f]*=np.linspace(0,1,f); x=np.concatenate([L,R]); d=(c1-c0)/SR; mv=lambda t: t if t<=c0/SR else max(c0/SR,t-d); w=[[z[0],mv(z[1]),mv(z[2])] for z in w]
    return x,w

if __name__=='__main__':
    for k in sys.argv[1:]:
        S=PLAN[k]; f=S['film']; T,_=film(f); alt=[q for q in S['zeilen'] if q[0] in T]; ref=np.median([lvl(old(f,q[0],*(q[2].get('w',()) if len(q)>2 else ()))[0],SR) for q in alt])
        t=0; out=[]; L=[]
        for q in S['zeilen']:
            i,p=q[:2]; o=q[2] if len(q)>2 else {}; w0,w1=(tuple(o.get('w',()))+(0,None))[:2] if 'w' in o else (0,None)
            if i in T: x,w=old(f,i,w0,w1); n0=len(T[i]['w']); x=x*np.clip(ref/lvl(x,SR),.75,1.35)
            else: x,w=new(i,ref); n0=len(w); w=[list(z) for z in w]
            x,w=straff(i,x,w)
            for n,z in sorted(o.get('gap',{}).items(),reverse=True):
                n-=w0; u,v=w[n][2]-.03,max(w[n][2]+.03,w[n+1][1]); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); q0,q1=int(u*SR),int(v*SR); c=q0+int(np.argmin(e[q0:q1])); x=np.concatenate([x[:c],np.zeros(int(z*SR)),x[c:]]); w=[[a,b,d] if j<=n else [a,b+z,d+z] for j,(a,b,d) in enumerate(w)]
            t+=p; out.append((int(t*SR),x)); d=len(x)/SR; W=[['',round(t,3),round(t,3)]]*w0+[[a,round(t+b,3),round(t+c,3)] for a,b,c in w]; W+=[['',round(t+d,3),round(t+d,3)]]*(n0-len(W)); L.append(dict(id=i,p=p,t0=round(t,3),t1=round(t+d,3),w=W)); t+=d
        END=round(t+S.get('ende',1.6),3); v=np.zeros(int(END*SR)+SR)
        for s,x in out: v[s:s+len(x)]+=x
        v=v[:int(END*SR)]; os.makedirs(K+k+'/web',exist_ok=True); wf.write(K+k+'/voice.wav',SR,(np.clip(v,-1,1)*32767).astype(np.int16)); json.dump(dict(end=END,lines=L),open(K+k+'/web/timing.json','w')); print(k,'Laenge',END,'s;',' '.join(f"{l['id']}@{l['t0']:.1f}" for l in L))
