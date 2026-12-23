import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='./'; N,DA,LI='am_fenrir','am_michael','af_jessica'; KID=1.22; DEEP=.93
# (id, Stimme, Text, Tempo, Pause davor)
L=[('1',N,"In this town, the last person awake on Christmas Eve disappears.",1.0,.05),('2',N,"For exactly one year.",.98,.3),
('3',N,"The baker did. The mail man did.",1.02,.22),('3b',N,"And when they came back, they never said where they were.",1.0,.2),('4',N,"So now, everybody goes to bed at five. Even the dogs.",1.02,.24),
('5',N,"But three years ago, my dad stayed up. He just wanted to finish my sister's sled.",.98,.3),('6',N,"In the morning, the sled was done. And Dad was gone.",.94,.34),('7',N,"We waited one year. He didn't come back.",.94,.34),
('8',N,"And here's the weird part. After him, nobody else disappeared.",1.0,.3),('9',N,"Until tonight.",.94,.3),
('10',LI,"Milo? I can't sleep.",.95,.4),('11',N,"It was eleven thirty. I tried everything.",1.03,.24),('11b',N,"Warm milk. A boring book. Counting sheep.",1.0,.16),('12',N,"At eleven fifty, she finally snored.",1.0,.34),
('13',N,"Then I looked outside. Every window in town was dark. Except ours.",.98,.5),('14',N,"The last person awake was me.",.94,.3),('15',N,"I closed my eyes. Sleep. Sleep! Sleep!",1.04,.3),
('16',N,"Too late. Something landed on our roof.",.98,.75),('17',N,"Big boots. A red coat. A white beard.",.96,.5),('18',N,"Santa looked at me. And he started to cry.",.94,.36),
('19',DA,"You got so tall.",.9,.5),('20',N,"I knew that voice.",.92,.42),('20b',N,"Dad?",.86,.34),
('21',DA,"The last one awake has to wear the coat. Until the next one takes it.",.98,.55),('22',N,"So he could have come home. Every single Christmas. He just had to give the coat to somebody else.",.97,.34),
('23',N,"But every year, he found the last one awake. And tucked them in.",.93,.36),('24',DA,"Close your eyes, buddy. I can do one more year.",.92,.45),
('25',N,"No.",.9,.4),('26',N,"One minute to midnight. The last person awake. But what if there is no last person?",1.02,.28),('27',N,"So I started running. Pajamas. Snow. Bell tower.",1.06,.3),
('28',N,"And I rang that bell until the whole town fell out of bed.",1.04,.3),('29',N,"One window. Ten. All of them.",.98,.8),('30',N,"Midnight. Everybody was awake. Nobody was last.",.95,.5),('31',N,"And the red coat just fell off.",.92,.55),
('32',LI,"Daddy?",.86,1.25),('33',N,"That night, he finally pulled her sled.",.94,2.3),('34',N,"And the presents? Now the whole town delivers them. Together.",.99,.45),('35',N,"So if you're awake right now, say it. Nobody should be the last one.",.95,.5)]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v!=LI else 140),x); x=x+(.42 if v!=LI else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v!=LI else .3)*sosfilt(sos('band',[110,240] if v!=LI else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); return x/np.abs(x).max()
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
def speak(s,v,sp): return cached('s',repr((s,v,sp,KID,ph(s))+((DEEP,) if v==DA else ())).encode(),lambda:speak_(s,v,sp))
def speak_(s,v,sp):
    if v==N: return trim(say(s,v,sp),th=.006,pad=.02)
    k=KID if v==LI else DEEP; q=Fraction(1/k).limit_denominator(40); return resample_poly(trim(say(s,v,sp*1.02/k),th=.006,pad=.02),q.numerator,q.denominator)
if __name__=='__main__':
    t=0; parts=[]; T=[]
    for i,v,s,sp,gap in L:
        w=speak(s,v,sp); t+=gap; W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v)
        T.append(dict(id=i,who={N:'milo',DA:'dad',LI:'lily'}[v],t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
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
    ids=[l[0] for l in L]; ROOM={**{k:(.08,.6) for k in ('9','10','12','14','15','16','17','18','19','20','20b','21','24','25')},**{k:(.16,1.3) for k in ('22','23')},**{k:(.12,1.1) for k in ('28','29','30','31','32')},**{k:(.09,.9) for k in ('33','34','35')}}
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.9 if v==N else .84 if v==LI else .95),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
