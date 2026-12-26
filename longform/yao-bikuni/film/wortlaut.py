# wortlaut.py [db]  Welche Worte werden von Geraeuschen oder Musik verdeckt? (Sprachband 300-4000 Hz)
import sys,json,numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt
D=float(sys.argv[1]) if len(sys.argv)>1 else 5
def lade(n):
    sr,x=wf.read(f'audio/{n}.wav'); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); x=x.mean(1) if x.ndim>1 else x
    return sr,sosfilt(butter(2,[300,4000],'band',fs=sr,output='sos'),x).astype(np.float32)
sr,v=lade('v2'); rest={n:lade(n)[1] for n in ('sfx','mus','amb')}
cs={n:np.concatenate([[0],np.cumsum(x.astype(np.float64)**2)]) for n,x in {'v':v,**rest}.items()}
rms=lambda n,a,b: 10*np.log10((cs[n][min(b,len(cs[n])-1)]-cs[n][min(a,len(cs[n])-1)])/max(1,b-a)+1e-12)
T=json.load(open('web/timing.json')); aus=[]; zahl=0
for l in T['lines']:
    for k,w in enumerate(l['w']):
        a,b=int(w[1]*sr),int(max(w[2],w[1]+.12)*sr); q=int(.05*sr); vv=max(rms('v',i,i+q) for i in range(a,max(a+1,b-q),q//2)); zahl+=1
        for n in rest:
            r=rms(n,a,b)
            if r>vv-D: aus.append((l['id'],k,w[0],round(vv),n,round(r)))
print(zahl,'Worte;',len(aus),'mit weniger als',D,'dB Abstand')
for x in aus: print(' ',*x)
