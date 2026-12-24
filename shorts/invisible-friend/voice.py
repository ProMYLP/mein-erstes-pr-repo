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
VO=dict(milo=(N,1.0),max=('am_puck',1.16),papa=('am_michael',.95),mama=('af_heart',1.0),lehr=('af_bella',.94),ella=('af_sky',1.2))   # Stimme, Tonhoehe
M,MX,PA,EM,TE,LI,GR='milo','max','papa','mama','lehr','ella','gran'
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"Nobody can see my best friend.",.98,.12),
('2',M,"His name is Max.",1.0,.42),
('3',M,"At school, the teacher always asks,",1.03,.6),('3b',TE,"Who are you talking to?",1.0,.2),
('4',M,"On the bus, we only pay for one.",1.02,.75),
('5',M,"And when we play hide and seek, nobody ever finds me.",1.04,.75),
('6',M,"Even Mom says,",1.0,.75),('6b',EM,"Honey, there's nobody there.",.98,.2),
('7',M,"But I don't care.",1.0,.7),('7b',M,"We have a secret handshake.",1.0,.4),
('8',M,"Then every birthday, Max got taller.",.98,2.1),
('9',M,"I didn't.",.93,.65),
('10',M,"And one morning, he didn't say hi.",.97,1.0),
('11',M,"I held out my hand.",.95,.7),
('12',M,"And he walked right through me.",.92,.75),
('13',M,"It wasn't Max nobody could see.",.92,1.7),
('14',M,"It was me.",.88,.55),
('15',M,"I was his imaginary friend.",.92,3.0),
('16',M,"Kids grow up. And they forget us.",.93,.8),
('17',M,"So I moved into the closet, with the old toys.",.96,.75),('17b',M,"And I waited.",.92,.45),
('18',M,"One year.",.95,.6),('18b',M,"Ten years.",.93,.55),('18c',M,"Twenty years.",.9,.55),
('19',M,"Then the door opened.",.96,1.1),
('20',LI,"Hi!",1.0,1.0),
('21',M,"You can see me?",.95,.9),
('22',M,"Who taught you that?",.97,2.3),
('23',LI,"My daddy.",1.0,.5),
('24',PA,"Is he here?",.92,1.3),
('25',LI,"Yes. He's crying.",1.0,.55),
('26',M,"I'm not crying.",.95,.45),
('27',LI,"He says he's not crying.",1.02,.4),
('28',PA,"Tell him I never forgot him.",.9,.8),
('29',M,"Nobody can see me.",.93,1.6),
('30',M,"Except my best friend.",.92,.5)]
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
    END=t+3.0; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    for l in T:
        W=l['words']; k=0
        while k<len(W)-1:
            if W[k][0].lower()=='mail' and W[k+1][0].startswith('man'): W[k][0]='mail'+W[k+1][0]; del W[k+1]
            k+=1
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.09,.8) for k in ('3b','6b','20','21','22','23','24','25','26','27','28')}); ROOM.update({k:(.10,1.3) for k in ('13','14','15','16')})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
