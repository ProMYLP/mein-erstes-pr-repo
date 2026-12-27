import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../wasch/'; N='am_fenrir'
VO=dict(milo=(N,1.0),wa=('bm_george',1.22),wb=('am_michael',.86),wc=('af_sky',1.42),insp=('am_onyx',.9),ia=('bm_george',1.3),ib=('am_adam',.9),ic=('af_bella',1.4),girl=('af_sky',1.2),kid=('am_puck',1.3),klein=('af_bella',1.42),mama=('af_heart',1.06),papa=('am_michael',.95))   # Stimme, Tonhoehe
M,WA,WB,WC,IN,IA,IB,IC,GI,KI,KL,MA,PA='milo','wa','wb','wc','insp','ia','ib','ic','girl','kid','klein','mama','papa'; MX=KI; EM=IC; LI=GI; GR=KL; TE=MA
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"My new teacher is three raccoons in a coat.",1.0,.12),
('2',M,"And nobody says anything.",.98,.35),
('3',WA,"Good.",.9,.5),('3b',WB,"Morning.",.9,.16),('3c',WC,"Class.",.9,.16),
('4',M,"He writes with his left hand. And his right hand. And...",1.0,.55),('4b',M,"that one.",.92,.5),
('5',M,"At lunch, he eats in the parking lot. From the trash can.",1.03,.65),
('6',M,"And once, he sneezed.",.98,.6),
('7',M,"But here's the thing. He's the best teacher we've ever had.",1.0,1.9),
('8',M,"In math, we count cans. In sports, we climb fences.",1.02,.5),
('8b',M,"And he never gives our homework back. Because he eats it.",1.02,.4),
('8c',M,"And when I had nobody to sit with at lunch,",.95,.7),('8d',M,"all three of him sat with me.",.93,.35),
('9',M,"And for the first time in my life, I got an A.",.97,.95),
('9b',WA,"So.",.88,.55),('9c',WB,"Proud.",.88,.16),('9d',WC,"Of you.",.9,.16),
('10',M,"Then, the inspector shows up.",.95,.95),
('11',IN,"One of the teachers in this school is not human.",.9,.7),
('12',M,"He checks everybody. And then, he gets to our teacher.",.98,.5),
('12d',IN,"What is two plus two?",.92,.5),('12e',WA,"Two.",.9,.55),('12f',WB,"Three.",.9,.14),('12g',WC,"Four!",.95,.14),
('12b',M,"And he starts to shake.",.95,.75),('12c',M,"All three of him.",.93,.35),
('13',M,"So I stand up.",.95,.75),
('14',M,"It's me! I'm three raccoons!",1.02,.45),
('15',GI,"No! I'm three raccoons!",1.03,.45),
('16',KI,"I'm three raccoons!",1.05,.3),('16b',KL,"I'm two raccoons and a duck!",1.0,.35),
('17',M,"The inspector looks at us. For a very long time.",.95,.85),
('18',IN,"Good.",.85,1.5),
('19',M,"And then he turns around. And I see it.",.95,.7),
('20',IA,"Keep.",.88,1.0),('20b',IB,"Him.",.88,.2),('20c',IC,"Safe.",.88,.2),
('21',M,"I think I need to look at my parents again.",.97,1.1),
('22',MA,"Dinner.",.92,.75),('22b',PA,"Is.",.9,.2),('22c',WC,"Ready.",.92,.2),
('23',M,"Whose hand is that?",.95,1.9)]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v not in(LI,EM,GR,TE,MX) else 140),x); x=x+(.42 if v not in(LI,EM,GR,TE,MX) else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v not in(LI,EM,GR,TE,MX) else .3)*sosfilt(sos('band',[110,240] if v not in(LI,EM,GR,TE,MX) else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); return x/np.abs(x).max()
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
    END=t+3.2; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    for l in T:
        W=l['words']; k=0
        while k<len(W)-1:
            pass
            k+=1
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.09,.8) for k in ('3','3b','3c','9b','9c','9d','11','14','15','16','16b','18','20','20b','20c')})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
