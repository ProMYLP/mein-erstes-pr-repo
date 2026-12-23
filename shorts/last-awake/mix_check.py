# mix_check.py datei k m : versteht die Spracherkennung jede Zeile auch in der fertigen Mischung?
import json,sys,re,numpy as np,scipy.io.wavfile as wf; from scipy.signal import resample_poly; from asr import hear
p,k,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=json.load(open('timing.json'))['lines']; sr,x=wf.read(p); x=x.astype(np.float32); x=x/(32768 if abs(x).max()>4 else 1); x=resample_poly(x.mean(1),1,2); n=lambda s: re.sub(r"[^a-z' ]",'',s.lower()).split(); bad=0; tot=0
import os; O=os.environ.get('NUR','').split(); T=[l for l in T if not O or l['id'] in O]
for l in T[k::m]:
    h=n(' '.join(s.text.strip() for s in hear(x[max(0,int((l['t0']-.12)*24000)):int((l['t1']+.15)*24000)]))); w=n(' '.join(a for a,_ in l['words'])); miss=[a for a in w if a not in h]; tot+=len(w); bad+=len(miss)
    if miss: print(l['id'],'| fehlt:',' '.join(miss),'| gehoert:',' '.join(h),flush=True)
print('Woerter',tot,'nicht erkannt',bad)
