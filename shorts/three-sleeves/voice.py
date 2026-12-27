import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../strick/'; N='am_fenrir'
VO=dict(milo=(N,1.0),oma=('af_bella',.88),coach=('am_onyx',1.02),sis=('af_jessica',1.22),tommy=('am_puck',1.10),buer=('bm_george',.95),ruf=(N,1.04))   # Stimme, Tonhoehe
M,G,C,A,T_,B,R='milo','oma','coach','sis','tommy','buer','ruf'; LI=A; EM=G; MX=TE=GR='-'
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"My grandma gave me a sweater with three sleeves.",.98,.12),
('2',M,"And in this town, grandmas knit your future.",.95,.55),
('3',M,"The mailman's sweater said, run.",.97,.75),
('4',M,"My sister's had a crown. We thought, princess.",.99,1.25),('4b',M,"It was the dentist.",.94,.55),
('4c',M,"They're always right. Just never how you think.",.96,.70),
('5',M,"Tommy got a parachute. He hasn't left his house since.",.99,1.05),
('6',M,"So now, every morning, I check.",.96,.80),('7',M,"Still two.",.90,.75),
('8',M,"My coach already bought me a third glove.",.98,.80),('8b',C,"Any day now!",.98,.30),
('9',M,"I asked Grandma what it's for.",.97,.65),('9b',G,"You'll know.",.86,.45),
('10',M,"Subscribe, if you have two arms or less. Yes, that means you.",.98,.80),
('11',M,"So I put the glove in the sleeve. And some cookies.",.97,.60),
('12',M,"Then, a duck moved in.",.94,.55),
('13',M,"Then came the worst snowstorm in a hundred years.",.95,1.25),
('14',M,"And Grandma was out there. Because I forgot my hat.",.92,.65),
('15',B,"Nobody goes outside until morning!",.96,.70),
('16',M,"I went outside.",.90,.60),
('17',T_,"I knew it!",.98,1.05),
('18',R,"Grandma! Grandma!",.95,1.05),
('19',M,"I found her at the bus stop.",.92,1.45),
('20',G,"You forgot your hat.",.84,1.05),
('21',M,"She was ice cold. And she had no coat.",.92,1.20),
('22',M,"And I only had one sweater.",.91,.55),
('23',M,"And then, I got it.",.90,1.05),
('23b',M,"The snow. The duck. The bus.",.90,.80),
('24',M,"The third sleeve was never for me.",.88,.85),
('25',G,"Ooh. It's warm in here. And there's cookies!",.92,2.3),
('26',M,"You knew?",.90,1.05),
('27',G,"Sweetie. Why do you think I left my coat at home?",.88,.60),
('28',M,"So we walked home. In one sweater.",.93,1.45),
('29',C,"He grew the arm!",.98,.95),('29b',A,"And a head!",.98,.25),
('30',M,"This year, she made me a new one.",.95,1.35),
('31',M,"It has eleven sleeves.",.90,.80),
('31b',M,"And a whale.",.90,1.15),
('32',M,"I can't wait.",.88,1.25)]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v not in(LI,EM,GR,TE,MX) else 140),x); x=x+(.42 if v not in(LI,EM,GR,TE,MX) else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v not in(LI,EM,GR,TE,MX) else .3)*sosfilt(sos('band',[110,240] if v not in(LI,EM,GR,TE,MX) else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); x=x/np.abs(x).max()
    if v=='ruf': y=np.tanh(x/abs(x).max()*1.6); x=y/abs(y).max()*.95      # ruft im Sturm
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
    END=t+3.6; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.09,1.1) for k in ('19','20','21','22','23','23b','24','26')}); ROOM.update({'17':(.16,1.4),'18':(.24,1.8),'15':(.10,1.0)})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
