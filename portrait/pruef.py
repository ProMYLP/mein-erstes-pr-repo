# Endkontrolle am fertigen Video:  python3 pruef.py <short> <datei.mp4>
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
k,f=sys.argv[1:3]; K=ROOT+f'/portrait/{k}/'; I=json.load(open(K+'web/shots.json')); cuts=[s['f0'] for s in I]
def bild():
    p=subprocess.run(['ffmpeg','-hide_banner','-v','error','-xerror','-i',f,'-an','-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'],capture_output=True); x=np.frombuffer(p.stdout,np.uint8).reshape(-1,96,54); r=['Fehler beim Lesen: '+(p.stderr.decode()[:300] or 'keine')]
    g=(x.astype(np.float64)/255)**2.2; m=g.mean((1,2)); bad={}
    for a in range(0,len(g)-30,5):
        for q in (m[a:a+30],*[g[a:a+30,24*i:24*i+24].mean((1,2)) for i in range(4)]):
            ext=[q[0]]; up=0
            for v in q[1:]:
                if up>=0 and v>=ext[-1]: ext[-1]=v; up=1
                elif up<=0 and v<=ext[-1]: ext[-1]=v; up=-1
                elif abs(v-ext[-1])>=.08: ext.append(v); up=-up or (1 if v>ext[-2] else -1)
            if len(ext)-1>6: bad[round(a/30,1)]=max(bad.get(round(a/30,1),0),len(ext)-1)
    r.append('Flackern: '+(str(bad) if bad else 'nein')); y=x.astype(np.float32); d=np.abs(np.diff(y,axis=0)).mean((1,2))
    r.append('Spruenge ohne Schnitt: '+str([(i+1,round((i+1)/30,2),round(float(v),1)) for i,v in enumerate(d) if v>11 and not any(-1<=i+1-c<=9 for c in cuts)]))
    st=[]; n=0
    for i,v in enumerate(d):
        if v<.012: n+=1
        else:
            if n>=9: st.append((round((i-n)/30,2),n))
            n=0
    if n>=9: st.append((round((len(d)-n)/30,2),n))
    r.append('Standbilder ab 0,3 s: '+str(st)); r.append(f'Bilder {len(x)}, dunkelstes Bild {m.min():.3f}, hellstes {m.max():.3f}, schwarze Bilder {[i for i,v in enumerate(m) if v<.004][:5]}'); return r
def ton():
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true,silencedetect=n=-45dB:d=0.7','-f','null','-'],capture_output=True,text=True).stderr; z=e.split('Summary:')[1]; g=lambda q:[l.split(q)[1].strip() for l in z.splitlines() if q in l][0]; return [f"Ton: {g('I:')}, Schwankung {g('LRA:')}, Spitze {g('Peak:')}, Stille: {[l.split('silence_')[1] for l in e.splitlines() if 'silence_' in l]}"]
with ThreadPoolExecutor(2) as ex: a,b=ex.submit(bild),ex.submit(ton); print('\n'.join([k]+a.result()+b.result()))
