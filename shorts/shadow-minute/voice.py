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
VO=dict(milo=(N,1.0),dad=('am_michael',.93),lily=('af_jessica',1.22),emma=('af_heart',1.13),leo=('am_puck',1.16),gran=('af_bella',.88),mayor=('bm_george',.95),baker=('am_onyx',1.0))   # Stimme, Tonhoehe
M,DA,LI,EM,LE,GR,MY,BA='milo','dad','lily','emma','leo','gran','mayor','baker'
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"In my town, your shadow is one minute ahead of you.",1.0,.12),
('2',M,"So when my shadow slips, I have one minute to find the banana.",1.04,.35),
('3',M,"The mailman's shadow got bitten by a dog.",1.04,1.0),('3b',M,"So now he wears armor.",1.0,.25),
('4',M,"The mayor's shadow lost its pants.",1.03,.45),('4b',M,"So he bought a belt.",1.0,.3),
('5',M,"Grandma's shadow was dancing.",1.03,.45),('5b',M,"So she bought a lottery ticket.",1.0,.25),
('6',M,"It was a great system.",1.0,.7),
('7',M,"But today, my shadow lay down.",.95,.45),('7b',M,"And then, it disappeared.",.93,.6),
('8',M,"That could only mean one thing.",.98,.8),('8b',M,"I had one minute left to live.",.95,.35),
('9',M,"I wasted twenty seconds screaming.",1.03,.3),
('10',M,"Then I told everyone the truth.",1.04,.5),
('11',M,"Leo, nobody stole your bike. I broke it.",1.04,.45),
('12',M,"Lily, the dog didn't eat your birthday cake. I did.",1.04,.55),
('13',M,"Mayor, the mustache on your statue? That was me.",1.05,.55),
('14',M,"I licked the donuts. All of them.",1.02,.55),
('15',M,"Grandma, your soup tastes like feet.",1.02,.7),
('16',M,"Dad, the car isn't at the shop. It's in the lake.",1.04,.7),
('17',M,"And Emma? I've liked you since second grade.",.95,.95),
('18',M,"Then I lay down, and I closed my eyes.",.95,.9),
('19',M,"Three.",.9,.4),('19b',M,"Two.",.9,.4),('19c',M,"One.",.9,.4),
('20',M,"It was a cloud.",.93,2.3),
('21',M,"Nobody had a shadow. I just never looked.",.98,.6),
('22a',LE,"My bike?",1.0,.75),('22b',LI,"My cake?",1.0,.12),('22c',MY,"My statue?",1.0,.12),('22d',BA,"My donuts?",1.0,.12),('22e',GR,"Feet?!",.92,.14),('22f',DA,"The lake?",.95,.2),
('23',M,"Then the sun came back. And so did my shadow.",.98,.9),
('24',M,"It was running.",.95,.45),
('25',M,"And it was holding somebody's hand.",.95,.8),
('26',EM,"Come on, dummy. Run!",1.0,1.0),
('27',M,"At least we got a one minute head start.",1.0,.7)]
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
    t=0; parts=[]; T=[]; G={'2': 0.4, '3': 1.25, '3b': 0.3, '4': 0.6, '4b': 0.35, '5': 0.6, '5b': 0.3, '6': 0.8, '7': 0.5, '7b': 1.05, '8': 0.9, '8b': 0.35, '9': 0.4, '10': 0.55, '11': 0.95, '12': 1.25, '13': 1.3, '14': 1.3, '15': 1.35, '16': 1.35, '17': 1.75, '18': 1.7, '20': 2.4, '21': 0.7, '22a': 0.9, '23': 1.0, '24': 0.6, '25': 1.15, '26': 1.15, '27': 0.75}; L=[(i,v,x,sp,G.get(i,g)) for i,v,x,sp,g in L]
    # Uhr: 60 s vom Verschwinden bis null, davon 20 s im Zeitraffer (Zeile 9). Pausen 11-18 passend strecken
    D={i:len(speak(x,v,sp))/24000 for i,v,x,sp,g in L}; P={}; q=0
    for i,v,x,sp,g in L: q+=g; P[i]=q; q+=D[i]
    W9=onsets(speak(L[[l[0] for l in L].index('7b')][2],M,.93),"And then, it disappeared."); weg=P['7b']+W9[3][1]+.35; fa=P['9']-.05; fb=P['9']+D['9']+.25; null=fb+(60-(fa-weg)-20); ist=P['19']+3.0; F=['11','12','13','14','15','16','17','18','19']; su=sum(g for i,v,x,sp,g in L if i in F); k=(null-ist+su)/su; print('weg',round(weg,2),'Zeitraffer',round(fa,2),round(fb,2),'null',round(null,2),'Pausen x',round(k,2)); L=[(i,v,x,sp,g*k if i in F else (1-D['19'] if i=='19b' else 1-D['19b'] if i=='19c' else g)) for i,v,x,sp,g in L]
    json.dump(dict(weg=weg,fa=fa,fb=fb,null=null),open(OUT+'uhr.json','w'))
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
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
