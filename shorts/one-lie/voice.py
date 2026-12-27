import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../luege/'; N='am_fenrir'
VO=dict(milo=(N,1.0),kid=('am_puck',1.3),zahn=('bm_george',.95),lehr=('af_heart',1.02),girl=('af_sky',1.24),dad=('am_michael',.93),verk=('am_adam',1.03),leo=('am_puck',1.16),gran=('af_bella',.88),arzt=('am_onyx',1.0))   # Stimme, Tonhoehe
M,KI,ZA,TE,GI,DA,VE,LE,GR,AR='milo','kid','zahn','lehr','girl','dad','verk','leo','gran','arzt'; MX=KI; EM=TE; LI=GI
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"In my town, everyone gets one lie.",.98,.12),
('2',M,"One. For your whole life.",.98,.45),
('3',M,"And when you use it, your hair turns blue.",1.0,.55),('3b',M,"Forever.",.9,.5),
('4',M,"Most people waste it before they're five.",1.03,.95),
('5',KI,"I did not eat the cookie!",1.0,.3),
('6',M,"The dentist lost his on,",1.03,1.1),('7',ZA,"This won't hurt a bit.",.98,.2),
('8',M,"My teacher lost hers on,",1.03,1.1),('9',TE,"Wow! What a beautiful horse.",1.0,.2),('9b',GI,"That's my mom.",.95,1.0),
('10',M,"And my dad lost his on Grandma's soup.",1.03,.85),('11',DA,"Mmm. Delicious.",.93,.6),
('12',M,"But I'm twelve. And I still have mine.",.98,1.25),
('13',M,"So everybody wants it.",1.02,.7),
('14',VE,"Five hundred coins! Just tell them it drives!",1.08,.35),
('15',LE,"Tell my mom I was at your house!",1.08,.95),
('16',M,"I always say no. I'm saving it for something big.",1.0,.55),
('17',M,"And then, Grandma gets sick.",.92,1.0),
('18',M,"The doctor doesn't say anything.",.95,.95),('18b',M,"And in my town, that's how you know it's bad.",.95,.5),
('19',GR,"Milo? Am I going to be okay?",.92,1.2),
('20',M,"So this is it. This is what I saved it for.",.95,1.1),
('21',M,"I take her hand.",.93,.6),
('22',M,"Yes, Grandma. You're going to be fine.",.93,.75),
('23',M,"And I close my eyes, and wait for my hair to turn blue.",.95,.8),
('24',M,"One second.",.93,.75),('24b',M,"Two.",.93,.75),('24c',M,"Three.",.93,.8),
('25',M,"Nothing.",.9,1.1),
('26',AR,"Kid. Your hair. It's still brown.",.93,1.0),
('27',M,"And then I get it.",.95,1.3),('27b',M,"It didn't turn blue. Because it wasn't a lie.",.93,.55),
('28',M,"Three weeks later, Grandma is back in her kitchen.",1.02,1.7),
('29',GR,"So? How's my soup?",.98,.7),
('30',M,"And she looks at me. With those eyes.",.98,.9),
('31',M,"It's... delicious.",.9,1.0),
('32',DA,"Welcome to the club.",.93,1.7)]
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
            pass
            k+=1
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.09,.8) for k in ('9','9b','7')}); ROOM.update({k:(.08,.9) for k in ('17','18','18b','19','20','21','22','23','24','24b','24c','25','26','27','27b')})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
