import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../kroete/'; N='am_fenrir'
VO=dict(milo=(N,1.0),live=(N,1.05),chad=('am_liam',1.08),dad=('am_michael',.95),bm=('bm_george',.96))   # Stimme, Tonhoehe
LI='klein'; EM='oma'; TE=MX=GR='-'; TEL=set()      # TEL: durchs Telefon
# (id, wer, Text, Tempo, Pause davor)
L=[
('1','milo','My dad has been stopping traffic for eleven days. For one turtle.',0.98,0.1),      # Papa mit Hand hoch, Stau bis zum Horizont, winzige Schildkroete
('2','milo',"He's not even a policeman. He sells couches.",0.98,0.9),      # Papa mit Namensschild COUCHES
('3','milo','On Monday, she walked onto Main Street. And Dad put up his hand.',0.98,0.95),      # erster Tag
('3b','chad','How long is this gonna take?',1.0,0.5),      # Fahrer
('3c','dad','As long as she needs.',0.92,0.5),      # 
('4','milo','On Tuesday, the line reached the bakery. On Wednesday, it reached the next town.',0.98,1.0),      # Karte
('4b','milo','On Friday, somebody got married in it.',0.96,0.75),      # Hochzeit auf Autodaechern
('5','milo','And everybody at school knew.',0.94,0.95),      # Kinder am Zaun
('5b','chad','Is that your dad?',0.98,0.45),      # 
('5c','live','No.',0.9,0.8),      # Papa hoert es
('6','milo',"If you subscribe, the turtle goes faster. She doesn't. But subscribe.",0.98,1.1),      # Abo-Knopf vor der Schildkroete
('7','milo','On day eleven, the mayor came.',0.96,1.0),      # Hubschrauber/Limousine
('7b','bm','Just carry her across!',1.0,0.45),      # 
('7c','dad','She was here first.',0.9,0.7),      # holt ein altes Foto heraus
('8','milo','And he showed us a picture. There was no street. There was only a beach. And my dad, when he was seven. And a very small turtle.',0.92,1.0),      # Foto wird lebendig
('9','milo',"That's true, by the way. Turtles always come back to the beach, where they were born. Even after thirty years.",0.94,1.1),      # Meer, Weg der Schildkroete
('9b','dad',"I promised her, I'd hold the door.",0.86,1.0),      # kleiner Papa winkt, grosser Papa schaut
('10','milo','So I walked out there. And I put up my hand, too.',0.9,1.3),      # Milo stellt sich daneben
('10b','live',"That's my dad!",1.02,0.7),      # laut zu allen
('11','milo','And then, they all got out of their cars. And they turned off their lights.',0.9,1.2),      # tausend Haende, Lichter aus, Sterne
('12','milo','She made it at nine fourteen. Even the truck cried.',0.92,1.6),      # Schildkroete im Sand, Wischwasser vom Laster
('13','milo','She laid a hundred and four eggs.',0.94,1.5),      # Sandloch, Eier
('13b','milo','And then, she turned around.',0.92,0.9),      # sie muss zurueck
('13c','chad','Oh, come on!',1.02,0.7),      # alle stoehnen
('14','milo','That was in summer. Now, the eggs are hatching. All of them.',0.94,1.4),      # 104 Mini-Schildkroeten auf dem Zebrastreifen
('15','milo',"So if you're stuck in traffic right now, sorry. That's us. We're at number twelve.",0.96,1.3),      # Papa und Milo Hand hoch, winken in die Kamera
]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v not in(LI,EM,GR,TE,MX) else 140),x); x=x+(.42 if v not in(LI,EM,GR,TE,MX) else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v not in(LI,EM,GR,TE,MX) else .3)*sosfilt(sos('band',[110,240] if v not in(LI,EM,GR,TE,MX) else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); x=x/np.abs(x).max()
    return x
def tel(x): y=sosfilt(sos('band',[430,3100],3),x); y=np.tanh(y/np.abs(y).max()*2.2); y=sosfilt(sos('band',[380,3400],2),y); return y/np.abs(y).max()*.86
norm=lambda s: re.sub(r"[^a-z0-9']",'',s.lower())
def onsets(w,text):
    tok=text.split(); H=[(norm(a),max(0,b-.2)) for a,b,_ in heard(w)]; T=[norm(x) for x in tok]; on=[None]*len(tok)
    for b in difflib.SequenceMatcher(None,T,[h[0] for h in H],autojunk=False).get_matching_blocks():
        for k in range(b.size): on[b.a+k]=H[b.b+k][1]
    D=len(w)/24000; on[0]=0.; i=0
    while i<len(on):
        if on[i] is None:
            a=i-1; b=i
            while b<len(on) and on[b] is None: b+=1
            t1=on[b] if b<len(on) else D-.08; c=np.cumsum([len(T[k])+1.5 for k in range(a,b)])
            for k in range(a+1,b): on[k]=on[a]+(t1-on[a])*c[k-a-1]/c[-1]
            i=b
        else: i+=1
    for j in range(1,len(on)): on[j]=max(on[j],on[j-1]+.07)
    return [[a,round(o,3)] for a,o in zip(tok,on)]
CH=['af_heart','am_michael','bf_lily','am_puck','am_onyx','af_sky','am_santa','af_nova','am_adam','af_jessica']
def menge(s):      # alle zaehlen zusammen: jedes Wort jeder Stimme auf denselben Schlag
    gr=(.0,.86,1.72); o=np.zeros(int(2.75*24000)); r=np.random.default_rng(3)
    for k,st in enumerate(CH):
        w=trim(say(s,st,.98),th=.006,pad=.02); h=[b for a,b,c in heard(w)]; 
        if len(h)!=3: print('   Menge: ',st,len(h),'Worte'); continue
        cut=[0]+[int(max(0,q-.05)*24000) for q in h[1:]]+[len(w)]
        for j in range(3):
            y=w[cut[j]:cut[j+1]].copy(); f=min(240,len(y)//4); y[-f:]*=np.linspace(1,0,f); y[:60]*=np.linspace(0,1,60); p=int((gr[j]+r.uniform(0,.035))*24000); y=y[:len(o)-p]; o[p:p+len(y)]+=y*r.uniform(.7,1.)
    return trim((o/np.abs(o).max()*.9).astype(np.float32),th=.004,pad=.02)
def speak(s,v,sp): return cached('s',repr((s,VO[v],sp,ph(s))+((tuple(CH),4) if v=='alle' else ())).encode(),lambda:menge(s) if v=='alle' else speak_(s,v,sp))
def schnitt(w,tl=.02,mi=.06):
    h=120; e=np.sqrt(np.convolve(w**2,np.ones(360)/360,'same'))[::h]; q=e<max(e)*tl; best=None; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*h/24000>=mi and i>0 and j<len(q)-6 and (len(q)-j)*h/24000>.16: best=j
            i=j
        else: i+=1
    return None if best is None else w[max(0,best*h-288):]
def speak_(s,v,sp):
    st,k=VO[v]
    if len(s.split())==1:
        for vor in ('Listen. ','Okay then. ','Look at me. '):
            y=trim(say(vor+s,st,sp*1.02/k),th=.006,pad=.02); c=schnitt(y); c=schnitt(y,.05,.04) if c is None else c
            if c is not None:
                c=trim(c,th=.006,pad=.012); q=Fraction(1/k).limit_denominator(40); return resample_poly(c,q.numerator,q.denominator) if k!=1 else c
    if k==1: return trim(say(s,st,sp),th=.006,pad=.02)
    q=Fraction(1/k).limit_denominator(40); return resample_poly(trim(say(s,st,sp*1.02/k),th=.006,pad=.02),q.numerator,q.denominator)
if __name__=='__main__':
    t=0; parts=[]; T=[]
    for i,v,s,sp,gap in L:
        w=speak(s,v,sp); t+=gap
        W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v); x=tel(x) if i in TEL else x
        T.append(dict(id=i,who=v,t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
    END=t+4.4; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
