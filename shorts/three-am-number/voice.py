import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='../drei/'; N='am_fenrir'
VO=dict(milo=(N,1.0),live=(N,1.05),oma=('af_bella',.88),chad=('am_liam',1.08),post=('bm_george',.96))   # Stimme, Tonhoehe
M,V,G,C,B='milo','live','oma','chad','post'; LI='-'; EM=G; TE=MX=GR='-'; TEL={'8b','17b','14b'}      # TEL: durchs Telefon
# (id, wer, Text, Tempo, Pause davor)
L=[('1',M,"In my town, everyone has a number above their head.",1.0,.10),
('1b',M,"It's how many people would come, if you called them at three AM.",.98,.30),
('2',M,"Mine is one.",.90,.50),
('3',M,"It's my grandma. She's eighty-four.",.97,.55),
('3b',G,"Who do I hit?",.92,1.45),
('4',M,"The baker has ninety. He gives free donuts.",.98,.85),
('4b',M,"The duck has four hundred. Nobody knows why.",.96,.50),
('5',M,"Chad has two million followers. And he never takes off his hat.",.98,.75),
('6',M,"Then one day, the wind did.",.92,.45),
('6b',C,"Please don't tell anyone.",.90,1.75),
('7',M,"Subscribe, and my number goes up.",.98,.85),
('7b',M,"Wow. Okay.",.88,1.25),
('8',M,"That night, at three AM, my phone rang.",.95,.80),
('8b',C,"Sorry. Wrong number.",.90,1.15),
('9',M,"Nobody calls the wrong number at three AM.",.92,1.0),
('10',M,"So I went.",.90,.60),
('11',C,"You came?",1.0,2.0),
('11b',V,"I brought cereal.",.93,.55),
('12',M,"There was no emergency. He just couldn't sleep.",.93,.75),
('13',M,"And then, his zero was gone.",.90,.90),
('14',M,"After that, everybody called me.",.98,1.35),
('14b',B,"Do ducks have knees?",.92,.60),
('15',M,"I haven't slept since Tuesday.",.90,.65),
('16',M,"Then came the coldest night of the year. And our heater died.",.93,1.0),
('16b',G,"I'm fine.",.84,.60),
('17',M,"So at three AM, I called Chad.",.93,.90),
('17b',C,"I'm coming!",1.0,.75),
('18',M,"But he didn't come.",.88,1.2),
('18b',M,"Ten minutes. Nothing.",.88,.95),
('19',M,"And then, I saw the lights.",.90,1.4),
('20',C,"Sorry I'm late. I had to wake everybody up.",.92,2.3),
('21',V,"Chad. Look up.",.90,1.0),
('22',M,"It turns out, your number doesn't go up when people like you.",.95,2.2),
('22b',M,"It goes up, when you call.",.90,.45),
('23',M,"Which explains the duck.",.94,.85),
('24',G,"Who do I hit?",.92,2.6)]
us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,v):
    x=sosfilt(sos('high',80 if v not in(LI,EM,GR,TE,MX) else 140),x); x=x+(.42 if v not in(LI,EM,GR,TE,MX) else .2)*sosfilt(sos('band',[2600,5200],1),x)+(.15 if v not in(LI,EM,GR,TE,MX) else .3)*sosfilt(sos('band',[110,240] if v not in(LI,EM,GR,TE,MX) else [240,700],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); x=x/np.abs(x).max()
    return x
def tel(x): y=sosfilt(sos('band',[430,3100],3),x); y=np.tanh(y/np.abs(y).max()*2.2); y=sosfilt(sos('band',[380,3400],2),y); return y/np.abs(y).max()*.86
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
CH=['af_heart','am_michael','bf_lily','am_puck','am_onyx','af_sky','am_santa','af_nova','am_adam','af_jessica']
def menge(s):      # alle zaehlen zusammen: jedes Wort jeder Stimme auf denselben Schlag
    gr=(.0,.86,1.72); o=np.zeros(int(2.75*24000)); r=np.random.default_rng(3)
    for k,st in enumerate(CH):
        w=trim(say(s,st,.98),th=.006,pad=.02); h=[b for a,b,c in heard(w)]; 
        if len(h)!=3: print('   Menge: ',st,len(h),'Worte'); continue
        cut=[0]+[int(max(0,q-.05)*24000) for q in h[1:]]+[len(w)]
        for j in range(3):
            y=w[cut[j]:cut[j+1]].copy(); f=min(240,len(y)//4); y[-f:]*=np.linspace(1,0,f); y[:60]*=np.linspace(0,1,60); p=int((gr[j]+r.uniform(0,.035))*24000); y=y[:len(o)-p]; o[p:p+len(y)]+=y*r.uniform(.7,1.)
    return trim((o/np.abs(o).max()*.9).astype(np.float32),th=.004,pad=.02)
def speak(s,v,sp): return cached('s',repr((s,VO[v],sp,ph(s))+((tuple(CH),4) if v=='alle' else ())).encode(),lambda:menge(s) if v=='alle' else speak_(s,v,sp))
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
        w=speak(s,v,sp); w=np.concatenate([w,np.zeros(max(0,21600-len(w)),w.dtype)]) if i=='11' else w; t+=gap;   # Laenge wie vorher, damit das Bild weiter passt
        W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v); x=tel(x) if i in TEL else x
        T.append(dict(id=i,who=v,t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
    END=t+4.4; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    ids=[l[0] for l in L]; ROOM={k:(.05,.6) for k in ids}; ROOM.update({'11':(.07,.8),'11b':(.07,.8),'16b':(.07,.8),'20':(.08,.9),'21':(.08,.9),'6b':(.08,.9)})
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.84 if v==LI else .86 if v in(EM,GR) else .9),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
