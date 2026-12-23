import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='./'; N='am_fenrir'
VO=dict(milo=(N,1.0),lily=('af_jessica',1.22),gran=('af_bella',.88),mail=('am_puck',1.0),dad=('am_michael',.93))   # Stimme, Tonhoehe
M,LI,GR,EM,DA,PO='milo','lily','gran','emma','dad','mail'
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"This is my superpower.",.96,.12),
('2',M,"One inch. To the left. That's it.",1.0,1.75),
('3',M,"In my town, everybody gets a superpower when they turn ten.",1.05,.5),
('4',M,"My friend Leo can fly.",1.04,.35),('4b',M,"My dad can lift a truck.",1.04,.4),('4c',M,"Our mailman walks through walls.",1.03,.45),('4d',PO,"Good morning!",1.05,.45),
('5',M,"Me? I touch something, and it moves one inch.",1.02,.75),
('5b',M,"A cup.",1.0,.55),('5c',M,"A cow.",1.0,.55),('5d',M,"A whole house.",1.0,.6),
('5e',M,"It doesn't matter how heavy it is.",1.03,.75),('5f',M,"Always one inch. Always to the left.",1.0,.4),
('6',M,"Everybody laughed.",1.0,.55),('6b',M,"Except my grandma.",.96,.85),
('7',GR,"One day, sweetie, one inch will be enough.",.93,.4),
('8',M,"Then, one morning, the sky turned red.",.97,.8),
('9',M,"A rock the size of a mountain was falling right on top of us.",1.03,.55),
('10',M,"My dad punched it.",1.0,.55),('10b',M,"It punched back.",1.0,.7),
('11',M,"The fastest woman in the world ran away. Really fast.",1.04,1.0),
('12',M,"The invisible man did something.",1.02,.7),('12b',M,"Nobody knows what.",1.0,.75),
('13',M,"Nobody could stop it.",.97,.7),
('14',LI,"Milo! Do something!",1.0,.4),
('15',M,"But I can only move things I can touch.",.97,.5),
('16',M,"And then, I looked down.",.92,.75),
('17',M,"I was already touching something.",.92,.75),
('18',M,"So I moved the Earth.",.92,1.0),
('19',M,"One inch. To the left.",.95,1.7),
('20',M,"And the rock missed us.",.97,.6),('20b',M,"By one inch.",.95,.8),
('21',M,"All over the world, people spilled their coffee.",1.03,1.1),('21b',M,"Nobody knows why.",1.0,.7),
('22',M,"Now there's a statue of me in the town square.",1.03,.7),
('23',M,"It was a little too far to the right.",1.0,.55),('23b',M,"So I fixed it.",.98,.45),
('24',M,"But yesterday, my little sister turned ten.",.98,.95),
('25',LI,"One inch. To the right!",1.0,.75),
('26a',M,"Left.",1.0,.95),('26b',LI,"Right.",1.0,.42),('26c',M,"Left!",1.05,.36),('26d',LI,"Right!",1.05,.3),
('27',M,"That was six hours ago.",.95,.85)]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v not in(LI,EM,GR) else 140),x); x=x+(.42 if v not in(LI,EM,GR) else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v not in(LI,EM,GR) else .3)*sosfilt(sos('band',[110,240] if v not in(LI,EM,GR) else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); return x/np.abs(x).max()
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
def speak_(s,v,sp):
    st,k=VO[v]
    if k==1: return trim(say(s,st,sp),th=.006,pad=.02)
    q=Fraction(1/k).limit_denominator(40); return resample_poly(trim(say(s,st,sp*1.02/k),th=.006,pad=.02),q.numerator,q.denominator)
if __name__=='__main__':
    t=0; parts=[]; T=[]
    for i,v,s,sp,gap in L:
        w=speak(s,v,sp); t+=gap; W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v)
        T.append(dict(id=i,who=v,t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
    END=t+2.3; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    for l in T:
        W=l['words']; k=0
        while k<len(W)-1:
            if W[k][0].lower()=='mail' and W[k+1][0].startswith('man'): W[k][0]='mail'+W[k+1][0]; del W[k+1]
            k+=1
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.12,1.6) for k in ('17','18','19')}); ROOM.update({'1':(.12,1.3),'4d':(.14,.5)})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
