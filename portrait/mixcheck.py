# Wo uebertoent ein Geraeusch die Stimme? Wie laut ist die Musik unter der Stimme?
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,json,numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt
P=ROOT+'/portrait/'+sys.argv[1]+'/'; T_=json.load(open(P+'web/timing.json')); SH=json.load(open(P+'web/shots.json')); SR=48000; h=2400; bp=butter(2,[300,5000],btype='band',fs=SR,output='sos')
def lv(f):
    x=wf.read(P+f'audio/{f}.wav',mmap=True)[1]; n=len(x)//h; o=np.zeros(n); C=h*200; z=None
    for i in range(0,n*h,C): y=np.asarray(x[i:i+C],dtype=np.float64); y=y.mean(1) if y.ndim>1 else y; y=sosfilt(bp,y); y=y[:len(y)//h*h]; o[i//h:i//h+len(y)//h]=np.sqrt((y.reshape(-1,h)**2).mean(1))
    return 20*np.log10(o+1e-7)
v,s,a,m=[lv(f) for f in ('v2','sfx','amb','mus')]; act=v>-34; print('Median unter Stimme: Stimme %.0f, Musik %.0f, Umgebung %.0f, Geraeusche(90%%) %.0f'%(np.median(v[act]),np.median(m[act]),np.median(a[act]),np.percentile(s[act],90)))
qu=~act; print('Median in Pausen: Musik %.0f, Umgebung %.0f'%(np.median(m[qu]),np.median(a[qu])))
W=[(b,c,w,l['id'],k) for l in T_['lines'] for k,(w,b,c) in enumerate(l['w'])]; bad={}
for b,c,w,i,k in W:
    x,y=int(b*20),max(int(b*20)+1,int(c*20)); V=v[x:y].max(); q=np.sort(s[x:y])[::-1]; q=q[min(1,len(q)-1)]; r=10*np.log10(10**(s[x:y].max()/10)+10**(a[x:y].max()/10)+10**(m[x:y].max()/10))
    if V>-38 and (q-V>-6 or r-V>-4): bad.setdefault(i,[]).append(f'{k}:{w}({q-V:+.0f}/{r-V:+.0f})')
print('Worte mit lautem Geraeusch:',sum(map(len,bad.values())),'von',len(W))
for i,x in bad.items(): print(' ',i,' '.join(x))
import sys
if '-k' in sys.argv:      # Einzelteile der auffaelligen Worte
    for b,c,w,i,k in W:
        x,y=int(b*20),max(int(b*20)+1,int(c*20)); V=v[x:y].max(); q=np.sort(s[x:y])[::-1]; q=q[min(1,len(q)-1)]; r=10*np.log10(10**(s[x:y].max()/10)+10**(a[x:y].max()/10)+10**(m[x:y].max()/10))
        if V>-38 and (q-V>-1 or r-V>0): print(f'{i}:{k} {w} t={b:.2f}  Stimme {V:.0f} | Ger. {s[x:y].max():.0f} Umg. {a[x:y].max():.0f} Mus. {m[x:y].max():.0f}')
