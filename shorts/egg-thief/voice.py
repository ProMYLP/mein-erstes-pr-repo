import numpy as np, json, difflib, re, scipy.io.wavfile as wf, sys; from fractions import Fraction; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import os,hashlib,pickle; import tts_egg as tts; from tts_egg import *; import asr
def cached(tag,key,fn):
    p=f'cache/{tag}_'+hashlib.md5(key).hexdigest()+'.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=fn(); os.makedirs('cache',exist_ok=True); pickle.dump(r,open(p,'wb')); return r
class W_:
    def __init__(s,w,a,b): s.word,s.start,s.end=w,a,b
def heard(w): return cached('h',np.asarray(w,np.float32).tobytes(),lambda:[(x.word,float(x.start),float(x.end)) for q in asr.hear(w) for x in q.words])
SR=48000; OUT='./'; N,MO,LI='am_fenrir','af_heart','af_jessica'; KID=1.22
# (id, Stimme, Text, Tempo, Pause davor)
L=[('1',N,"If you steal an egg in this town, the egg steals something from you.",1.04,.05),('2',N,"Nobody knows what.",1.02,.16),('2b',N,"But once it hatches, you never get it back.",1.02,.14),('3',N,"My name is Milo. And I stole four.",1.0,.18),
('4',N,"The first egg took my left shoe.",1.04,.26),('5',N,"That's it? A shoe?",1.02,.22),('6',N,"Then it hatched. And it started making money.",1.04,.18),('7',N,"So I stole another one.",1.06,.14),
('8',N,"That one took my shadow.",1.0,.18),('9',N,"I mean, who needs a shadow?",1.03,.55),('10',N,"The third one took the color orange.",1.02,.22),('11',N,"My vest has never looked the same.",1.02,.42),
('12',N,"But I was rich. New house. New TV. A really big couch.",1.03,.22),('13',N,"Only my little sister Lily hated it.",1.02,.22),('13b',N,"She's seven. And every morning, she steals my last pancake.",1.04,.14),('14',LI,"Milo, please stop. One day, it'll take something you can't buy back.",.97,.16),
('15',N,"I didn't listen. Because there was one egg left.",1.02,.24),('15b',N,"The golden one. On top of the clock tower.",.98,.16),('16',N,"Nobody had ever dared to touch it. So that night, I did.",1.0,.2),
('17',N,"I waited. My hands? Still there. My hair? Still there. My other shoe? Still there.",1.02,.4),('18',N,"The golden egg took nothing. I won.",.98,.26),
('19',N,"The next morning, there was a strange girl in our kitchen. Eating my last pancake.",.99,.6),('20',N,"Um, who are you?",.98,.2),('21',LI,"Milo? That's not funny.",.94,.32),('22',MO,"Sweetie. That's your sister.",.92,.28),('23',N,"But I don't have a sister.",.9,.42),
('24',N,"Then she showed me a photo. Me, and her.",.96,.55),('25',N,"And on the back, my own handwriting. Best day ever. With Lily.",.95,.18),('26',N,"I didn't remember that day. I didn't remember her.",.95,.34),('27',N,"But I remembered the rule.",.96,.24),
('28',N,"The golden egg did take something. It took my sister.",.95,.28),('29',N,"And it was already cracking. If it hatched, I'd never get her back.",1.0,.3),('30',N,"So I ran. One shoe. No shadow. Straight up the tower.",1.08,.24),('31',N,"Three cracks. Four. Five.",1.06,.22),
('32',N,"I put it back.",.94,.34),('32b',N,"Nothing. I was too late.",.9,.7),('33',N,"Then, pancakes.",.9,.9),('33b',N,"The lake.",.9,.28),('33c',N,"The girl who steals my last one. Every single morning.",.95,.26),('34',N,"Lily.",.82,.55),('34b',LI,"You owe me a pancake.",.94,.5),
('35',N,"I never got my shoe back. Or my shadow.",.97,.6),('36',N,"But Lily says, we can share hers.",.92,.3)]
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
def speak(s,v,sp): return cached('s',repr((s,v,sp,KID,ph(s))).encode(),lambda:speak_(s,v,sp))
def speak_(s,v,sp):
    if v!=LI: return trim(say(s,v,sp),th=.006,pad=.02)
    q=Fraction(1/KID).limit_denominator(40); return resample_poly(trim(say(s,v,sp*1.02/KID),th=.006,pad=.02),q.numerator,q.denominator)
if __name__=='__main__':
    t=0; parts=[]; T=[]
    for i,v,s,sp,gap in L:
        w=speak(s,v,sp); t+=gap; W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v)
        T.append(dict(id=i,who={N:'milo',MO:'mom',LI:'lily'}[v],t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
    END=t+2.6; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
    def verb(x,wet,d):
        n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
        for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
        return o
    ids=[l[0] for l in L]; ROOM={**{k:(.2,1.6) for k in ('33','33b','33c')},**{k:(.1,1.1) for k in ('16','32','32b','34','34b')},**{k:(.13,.9) for k in ('30','31')},**{k:(.07,.6) for k in ('17','18','20','21','22','23')}}
    for k,(a,x,v) in enumerate(parts):
        wet,d=ROOM.get(ids[k],(.035,.5)); y=verb(x*(.9 if v==N else .84 if v==LI else .88),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
    wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
    env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
    print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
