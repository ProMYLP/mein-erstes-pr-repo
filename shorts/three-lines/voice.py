import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../npc/'; N='am_fenrir'
VO=dict(milo=(N,1.0),npc=(N,1.06),mia=('af_bella',1.2),skip=('am_puck',1.03),bro=('am_liam',.95))   # Stimme, Tonhoehe
M,V,A,K_,B='milo','npc','mia','skip','bro'; LI=A; MX=EM=TE=GR='-'
WT,NW,HC="Welcome to our town!","Nice weather today!","Have you seen my chicken?"
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"I'm an NPC. I can only say three things.",1.0,.12),
('2',V,WT,1.0,.45),('3',V,NW,1.0,.60),('4',V,HC,1.0,.60),
('5',M,"That's it. Even when I'm on fire.",.98,.55),('5b',V,NW,1.0,.45),
('6',M,"And nobody ever listens. They skip my text.",1.0,.75),('6b',K_,"Skip, skip, skip, skip!",1.12,.20),
('7',M,"They jump on my head.",.98,.45),
('8',M,"One guy stole my pants.",.97,1.15),('8b',V,WT,1.0,.80),
('9',M,"Subscribe, if you ever skipped an NPC. You owe us.",.98,1.0),
('10',M,"But one player always stopped. Mia.",.95,.80),
('11',A,"Oh no. You lost your chicken?",.98,.65),
('12',M,"She looked for it, every single day.",.97,.95),
('13',A,"Is this your chicken?",.97,.60),('13b',V,HC,1.0,.35),
('14',A,"Is THIS your chicken?",.97,.95),('14b',V,HC,1.0,.65),
('15',M,"But here's the thing. There is no chicken. The developers forgot it.",.96,.95),
('16',M,"And I couldn't tell her. I can only say three things.",.95,.60),
('17',M,"Then, one day, this was in the sky.",.94,.95),
('18',M,"So everybody left.",.92,1.75),('18b',B,"Here's your pants back. Sorry, bro.",.98,1.35),
('19',M,"One minute left. And then, she came.",.92,1.15),
('20',A,"I looked everywhere. I never found your chicken.",.92,1.0),
('21',M,"I wanted to say, it's okay. I wanted to say, don't go.",.92,.85),
('22',V,NW,1.0,.85),
('23',A,"Yeah. It really is.",.88,.95),
('24',A,"I couldn't find him. So I made you one.",.90,1.0),
('25',M,"Quest complete. It took six years. And for the first time, I got a new line.",.96,2.1),
('26',M,"Thank you for stopping.",.84,1.0),
('29',M,"That chicken was the first thing Mia ever made. Today, she makes her own games.",.97,5.2),
('30',M,"And guess who's in all of them.",.97,.45),
('30b',V,"Welcome to our moon!",1.0,.40),('30c',V,"Have you seen my arm?",1.0,.45),
('31',M,"And now, I can say anything I want.",.98,.65),
('32',V,"Hi! Do you like soup? I love soup! My chicken can drive!",1.12,.40),('32b',K_,"Skip! Skip! Skip!",1.10,.10)]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v not in(LI,EM,GR,TE,MX) else 140),x); x=x+(.42 if v not in(LI,EM,GR,TE,MX) else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v not in(LI,EM,GR,TE,MX) else .3)*sosfilt(sos('band',[110,240] if v not in(LI,EM,GR,TE,MX) else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); x=x/np.abs(x).max()
    if v=='npc': y=sosfilt(sos('low',5600),sosfilt(sos('high',240),x)); y=np.tanh(y/abs(y).max()*2.0); y=y+.22*np.concatenate([np.zeros(1250),y])[:len(y)]; x=y/abs(y).max()*.92      # wie aus einem Spiel
    return x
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
def speak(s,v,sp): return cached('s',repr((s,VO[v],sp,ph(s))).encode(),lambda:speak_(s,v,sp))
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
        w=speak(s,v,sp); t+=gap; W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v)
        T.append(dict(id=i,who=v,t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
    END=t+3.3; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.09,1.1) for k in ('19','20','21','22','23','24','26')})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
