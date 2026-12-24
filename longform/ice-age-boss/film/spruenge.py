# spruenge.py <video> : einzelne falsche Bilder (Blitzer), unerwartete Schnitte, Flackern. Vergleich mit den Szenenanfaengen.
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,json,subprocess,numpy as np; from concurrent.futures import ThreadPoolExecutor as TP
P=ROOT+'/film/'; v=sys.argv[1]; TH=float(sys.argv[2]) if len(sys.argv)>2 else .05; I=json.load(open(P+'web/shots.json')); N=I[-1]['f1']; W,H=96,54; K=4; part=-(-N//K)
def dec(k):
    a=max(0,k*part-2); n=min(N,(k+1)*part+2)-a; r=subprocess.run(['ffmpeg','-v','error','-ss',f'{a/30+.001:.4f}' if a else '0','-i',v,'-frames:v',str(n),'-an','-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-threads','1','-'],capture_output=True).stdout
    return a,np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(np.float32)/255
with TP(K) as x: B=list(x.map(dec,range(K)))
X=np.zeros((N,H,W),np.float32); 
for a,b in B: m=min(len(b),N-a); X[a:a+m]=b[:m]
D=np.r_[0,np.abs(X[1:]-X[:-1]).mean((1,2))]; D2=np.r_[0,np.abs(X[2:]-X[:-2]).mean((1,2)),0]
start={s['f0']:s['at'] for s in I}; at=lambda f:next(s['at'] for s in I if s['f0']<=f<s['f1'])
bl=[(at(i),i,round(float(D[i]),3)) for i in range(1,N-1) if D[i]>.03 and D[i+1]>.03 and D2[i]<.35*min(D[i],D[i+1])]; print('Einzelbild-Fehler:',len(bl),bl[:20])
cut=[i for i in range(1,N) if D[i]>.09 and D[i]>3*max(np.median(D[max(0,i-6):i+7]),.004)]; un=[(at(i),i-next(s['f0'] for s in I if s['f0']<=i<s['f1']),round(float(D[i]),2)) for i in cut if not any(abs(i-f)<=1 for f in start)]; print('Spruenge mitten in Szenen:',len(un),un[:40])
m=(X**2.2).mean((1,2)); fl={}
for a in range(0,N-30,5):
    y=m[a:a+31]; e=[y[0]]; n=0; up=None
    for q in y[1:]:
        if up is None and abs(q-e[-1])>TH: up=q>e[-1]; e.append(q); n+=1
        elif up is not None:
            if (q>e[-1])==up: e[-1]=q
            elif abs(q-e[-1])>TH: up=not up; e.append(q); n+=1
    if n>6: fl[at(a)]=max(n,fl.get(at(a),0))
print('Flackern (>3 Blitze je s):',fl)
