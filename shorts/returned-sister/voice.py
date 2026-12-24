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
VO=dict(milo=(N,1.0),lily=('af_jessica',1.22),emma=('af_heart',1.0),clerk=('bm_george',.93))   # Stimme, Tonhoehe
M,LI,GR,EM,CL='milo','lily','gran','emma','clerk'
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"I returned my little sister to the store.",1.0,.12),
('2',CL,"Do you have the receipt?",1.0,.34),
('3',M,"In my town, there's a store that takes back everything.",1.06,1.15),
('4',M,"A bad haircut.",1.0,.42),('4b',M,"A rainy day.",1.0,.55),('4c',M,"Somebody even returned Monday.",1.03,.55),
('5',M,"And my sister Lily was loud.",1.0,.8),
('6',M,"She ate my last cookie.",1.03,1.0),('6b',M,"She drew on my shoes.",1.03,.5),
('7',M,"So I put her in a box.",.98,.55),
('8',CL,"Reason for return?",1.0,.75),('8b',M,"Too loud.",1.0,.35),
('9',CL,"You get four dollars.",1.0,.85),
('10',LI,"Bye, Milo!",1.0,.6),
('11',M,"She thought it was a game.",.95,.5),
('12',M,"The first hour was perfect.",1.02,.7),
('13',M,"The second hour was quiet.",.95,.9),('13b',M,"I told a joke. Nobody laughed.",.98,.5),
('14',M,"And at dinner, there were only three plates.",.97,.75),
('15',M,"Mom? Where's Lily?",1.0,.55),('15b',EM,"Who's Lily?",.96,.6),
('16',M,"So I read the receipt.",.95,1.1),
('16b',M,"When you return something, everybody forgets it.",.99,.4),
('16c',M,"And when the store closes, it's gone forever.",.97,.45),
('17',M,"The store closes at six.",1.0,.55),
('18',M,"I ran.",1.0,.45),
('19',M,"I want my sister back!",1.04,2.0),
('20',CL,"What's her name?",.97,.5),
('21',M,"And I couldn't remember.",.92,1.1),
('22',M,"Then I saw my shoe.",.94,.9),
('23',M,"Lily! Her name is Lily!",1.03,.85),
('24',CL,"That's one thousand dollars.",1.0,.55),
('25',M,"You gave me four!",1.05,.35),('25b',CL,"That's how stores work.",.98,.32),
('26',M,"I had four dollars. And ten seconds.",.98,.65),
('27',CL,"Wait. She already paid.",.95,1.5),
('28',LI,"My brother will come back. And he'll be broke.",.98,.75),
('29',LI,"You took forever!",1.0,1.1),
('30',M,"I never returned her again.",.96,.75),
('31',M,"But that night, I found a sticker on my neck.",.98,.75),
('32',M,"Returned. Three times.",.92,.75),
('33',M,"Lily?!",1.0,.6),
('34',LI,"You snore.",.95,.55)]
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
    END=t+2.6; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    for l in T:
        W=l['words']; k=0
        while k<len(W)-1:
            if W[k][0].lower()=='mail' and W[k+1][0].startswith('man'): W[k][0]='mail'+W[k+1][0]; del W[k+1]
            k+=1
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.08,.7) for k in ('1','2','8','8b','9','19','20','23','24','25','25b','27','28','29')}); ROOM.update({'10':(.14,.9),'28':(.16,1.3),'15b':(.1,1.2)})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
