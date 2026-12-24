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
VO=dict(milo=(N,1.0),gran=('af_bella',.88),riese=('am_onyx',.62),mum=('bf_lily',.62),hic=(N,1.22),rhic=('am_onyx',.58))   # Stimme, Tonhoehe
M,LI,GR,EM,RI,MU,HI,RH='milo','lily','gran','emma','riese','mum','hic','rhic'
FL={'15','21','21b'}                       # diese Zeilen werden gefluestert
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"If I make one sound, this giant wakes up.",1.03,.12),
('2',M,"And I have the hiccups.",.97,.38),
('h0',HI,"Hic!",1.0,.32),
('3',M,"My whole town is built on a sleeping giant.",1.04,.95),
('4',M,"So nobody here ever makes a sound.",1.0,.38),
('5',M,"We clap like this.",.98,.5),
('6',M,"Our dogs bark like this.",.98,1.0),
('7',M,"Even our babies cry like this.",.98,1.05),
('7b',M,"Last year, somebody dropped a spoon.",.98,1.15),
('7c',M,"We used to be two towns.",.94,.95),
('8',M,"Then I drank my soda too fast.",1.0,1.1),
('h1',HI,"Hic!",1.0,.55),
('9',M,"The giant stopped snoring.",.95,1.1),
('10',M,"My mom said, hold your breath.",1.0,.95),
('h2',HI,"Hic!",1.0,1.05),
('11',M,"That was the bakery.",.97,1.45),
('12',M,"My dad said, drink upside down.",1.0,.65),
('h3',HI,"Hic!",1.0,1.0),
('13',M,"That was the school.",.97,1.35),
('13b',M,"Nobody complained.",.98,.45),
('14',M,"My grandma said, you need a scare.",1.0,.7),
('15',GR,"Boo.",.9,.5),
('16',M,"That did nothing.",1.0,.75),
('17',M,"Then I felt it. The big one.",.94,.8),
('18',M,"So they wrapped me in nine mattresses.",1.0,.55),
('h4',HI,"Hic!",.95,1.5),
('19',M,"And it worked!",1.0,1.3),
('19b',M,"So the whole town cheered.",1.0,.4),
('20',M,"And the giant sat up.",.92,2.9),
('21',RI,"Shhh.",.9,1.5),
('21b',RI,"You'll wake up my mom.",.92,.5),
('22',M,"Your mom?",1.0,.75),
('24',M,"I was so scared, my hiccups stopped.",.98,2.3),
('25',RH,"Hic!",.95,.95),
('26',M,"Oh no.",.92,.95),
('27',MU,"Who is awake?",.92,1.3)]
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
def lpc(x,o):
    r=np.correlate(x,x,'full')[len(x)-1:len(x)+o]; r[0]=r[0]*1.0001+1e-9; a=np.zeros(o+1); a[0]=1; e=r[0]
    for i in range(1,o+1): k=-(r[i]+np.dot(a[1:i],r[i-1:0:-1]))/e; a[1:i+1]=a[1:i+1]+k*np.r_[a[i-1:0:-1],1.]; e*=1-k*k
    return a
def whisper(w,sr=24000,o=28):
    from scipy.signal import lfilter
    w=lfilter([1,-.95],[1],w.astype(float)); n=int(.03*sr); h=n//4; win=np.hanning(n+1)[:n]; q=np.random.default_rng(4); y=np.zeros(len(w)+n); g=np.zeros(len(w)+n)
    for a in range(0,len(w)-n,h):
        f=w[a:a+n]*win
        if (f**2).mean()<1e-9: continue
        A=lpc(f,o); r=lfilter(A,[1],f); z=lfilter([1],A,q.standard_normal(n)*np.sqrt((r**2).mean()/(win**2).mean()))*win; y[a:a+n]+=z; g[a:a+n]+=win**2
    y=y[:len(w)]/np.maximum(g[:len(w)],.3); y=lfilter([1],[1,-.72],y); return y/np.abs(y).max()*.9
def dumpf(w): from scipy.signal import butter as B_,sosfilt as F_; y=F_(B_(4,520,btype='low',fs=24000,output='sos'),w); return y/np.abs(y).max()*.5
def hicks(w,up=1.55,ab=.62):               # kurzer Schluckauf: Ton springt nach oben und reisst ab
    n=len(w); d=min(n,int(.30*24000)); x=w[:d]; k=np.linspace(0,1,d); sp=ab+(up-ab)*np.minimum(1,k/.55)**1.4; p=np.cumsum(sp); p=p[p<d-1]; y=np.interp(p,np.arange(d),x); m=len(y); e=np.minimum(1,np.arange(m)/60)*np.minimum(1,(m-np.arange(m))/260); return y*e/np.abs(y).max()*.95
def speak(s,v,sp): return cached('s',repr((s,VO[v],sp,ph(s))).encode(),lambda:speak_(s,v,sp))
def speak_(s,v,sp):
    st,k=VO[v]
    if k==1: return trim(say(s,st,sp),th=.006,pad=.02)
    q=Fraction(1/k).limit_denominator(40); return resample_poly(trim(say(s,st,sp*1.02/k),th=.006,pad=.02),q.numerator,q.denominator)
def misch(w,b): r=lambda x: np.sqrt((x**2).mean()); a=whisper(w); v=w/np.abs(w).max(); y=a/r(a)+b*v/r(v); return y/np.abs(y).max()*.9      # Fluestern mit etwas Stimme, damit man es versteht
def schh(d=1.35):            # ein grosses, weiches Schhh
    from scipy.signal import butter as B_,sosfilt as F_
    n=int(d*24000); t=np.arange(n)/24000; q=np.random.default_rng(9).standard_normal(n); f=lambda lo,hi,k: F_(B_(2,[lo,hi],btype='band',fs=24000,output='sos'),q)*k
    y=f(1500,3000,1.)+f(3000,6200,.8)+f(500,1400,.25); e=np.minimum(1,t/.09)*np.minimum(1,(d-t)/.42)**1.3*(1-.18*np.sin(2*np.pi*3.2*t)); y=y*e; return y/np.abs(y).max()*.55
if __name__=='__main__':
    t=0; parts=[]; T=[]
    for i,v,s,sp,gap in L:
        if i=='21b': VO['riese']=('am_onyx',.78)
        w=speak(s,v,sp); w=misch(w,1.2) if i=='21b' else schh() if i=='21' else whisper(w) if i in FL else dumpf(hicks(w)) if i=='h4' else hicks(w,*((1.55,.62) if v==HI else (1.35,.7))) if v in (HI,RH) else w; t+=gap; t=64.777 if i=='22' else t; W=[['Shhh.',0.]] if i=='21' else onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v)
        T.append(dict(id=i,who=v,t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
    END=t+3.2; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    for l in T:
        W=l['words']; k=0
        while k<len(W)-1:
            if W[k][0].lower()=='mail' and W[k+1][0].startswith('man'): W[k][0]='mail'+W[k+1][0]; del W[k+1]
            k+=1
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({'21':(.30,2.2),'21b':(.30,2.2),'27':(.42,3.0),'25':(.42,3.0),'h0':(.12,1.),'h1':(.14,1.),'h2':(.12,.8),'h3':(.16,1.2),'h4':(.34,2.4)})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
