import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../hunde/'; N='am_fenrir'
VO=dict(milo=(N,1.0),walt=('bm_george',.9),riese=('am_onyx',.84),girl=('af_sky',1.2),klein=('af_bella',1.3))   # Stimme, Tonhoehe
M,W,R,GI,KL='milo','walt','riese','girl','klein'; MX=EM=TE='-'; LI=GI; GR=KL
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"In this town, you don't pick your dog. Your dog picks you.",1.0,.12),
('2',M,"Once a year, all the kids sit in a row. And the dogs go shopping.",1.02,.4),
('3',M,"They check your teeth. They check your smell.",1.02,.45),
('4',M,"The tiniest dog always picks the biggest guy.",1.0,.6),('4b',R,"He likes me!",.95,.3),
('5',M,"Everybody gets picked when they're six.",.98,.6),('6',M,"I'm eleven.",.92,.6),
('7',M,"The first year, I combed my hair. Nothing.",1.0,.7),
('8',M,"Then, I learned tricks. Nothing.",1.0,.45),
('9',M,"Then, I put sausages in my pockets.",1.0,.45),('9b',M,"They picked the sausages.",.92,1.2),('9c',M,"Subscribe, if you'd pick the sausages, too.",1.0,.55),
('10',W,"Maybe next year, kid.",.92,.6),
('11',M,"But there is no next year. When you turn twelve, you're too old.",.97,.55),
('12',M,"So today is my last chance.",.95,.4),
('13',M,"And one by one, everybody gets picked.",.97,.7),('14',M,"Until it's just me.",.92,1.0),
('15',W,"I'm sorry, kid.",.88,1.1),
('16',M,"And then, I hear something.",.95,1.1),
('17',M,"Outside, there are fifty stairs. And on stair forty-seven, there's a dog.",.96,1.2),
('18',M,"He's old. He has three legs. And he's completely out of breath.",.95,.65),
('19',W,"Him? He comes every year. But he's always too late.",.92,.6),
('20',M,"And then I see what's in his mouth.",.95,.75),
('21',M,"It's my name tag. From my very first year.",.93,.8),
('22',M,"He picked me when I was six.",.92,.95),
('22b',M,"The first year, he made it to stair ten. Then twenty. Then thirty.",.96,.75),('22c',M,"He never stopped climbing.",.9,.5),
('23',M,"So if nobody picked you yet, maybe somebody is still on the stairs.",.94,1.7),
('24',M,"The next year, I build a ramp.",.98,.95),('25',M,"And guess who gets picked.",.97,1.1),
('26',W,"Me?",.9,.9),('27',W,"You're late.",.85,1.4)]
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
    END=t+3.2; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({k:(.08,.8) for k in ('1','2','3','4','4b','5','6','7','8','9','9b','9c','10','11','12','13','26','27')}); ROOM.update({k:(.14,1.3) for k in ('14','15','16')})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
