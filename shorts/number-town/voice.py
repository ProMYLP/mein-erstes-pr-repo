import numpy as np, json, difflib, re, scipy.io.wavfile as wf; from scipy.signal import resample_poly, butter, sosfilt, fftconvolve
import tts; from tts import *; from asr import hear
from phonemizer.backend import EspeakBackend
SR=48000; OUT='./'; N,BK,LE,MO,WA='am_fenrir','am_onyx','am_puck','af_heart','bm_george'
# (id, Stimme, Text, Tempo, Pause davor)
L=[('1',N,"In this town, everyone has a number above their head.",1.08,.05),('2',N,"And nobody knows what it means.",1.08,.12),('3',N,"The mayor has four thousand and twelve.",1.1,.16),('4',N,"The baker has nine hundred and three.",1.1,.12),('5',N,"My best friend Leo has two hundred and six.",1.1,.12),('6',N,"And me? My name is Milo. I have eleven.",1.02,.14),
('7',N,"Some people say it's luck.",1.08,.2),('8',N,"Some say it's money.",1.08,.1),('9',N,"But everyone agrees on one rule. Never let it hit zero.",1.04,.12),('10',N,"What happens at zero? Nobody knows. Nobody has ever seen it.",1.05,.2),
('11',N,"On the bench by the fountain sits an old man named Walter.",1.05,.3),('12',N,"His number is one.",.95,.15),('13',N,"People walk right past him, like he isn't even there.",1.05,.2),('14',N,"So every morning, I stop and say hi. And he gives me half of his sandwich.",1.08,.16),
('15',N,"Then summer came. New bike. New friends.",1.05,.25),('16',N,"And for one week, I forgot about him.",.95,.16),('17',N,"When I came back, the bench was empty.",1.0,.35),
('18',N,"I asked the baker.",1.1,.3),('18b',BK,"What old man?",1.0,.06),('19',N,"I asked Leo.",1.1,.14),('19b',LE,"What old man?",1.0,.06),('20',N,"I asked my mom.",1.1,.14),('20b',MO,"Honey, that bench has always been empty.",1.0,.08),
('21',N,"But on the bench, there was half a sandwich.",1.02,.35),('22',N,"And under it, a notebook.",1.02,.12),('23',N,"Every page was full of names. People I'd never heard of.",1.05,.18),('24',N,"And on the last page, one sentence.",1.0,.16),
('25',WA,"The number is how many people remember you.",.88,.35),('26',N,"That's why nobody has ever seen a zero.",1.02,.45),('27',N,"When someone hits zero, we forget they ever existed.",1.02,.16),('28',N,"And below it, in tiny letters:",1.05,.22),('28b',WA,"Once you know, the town forgets you too.",.88,.2),
('29',N,"Eleven.",.95,.4),('29b',N,"Ten.",.95,.32),('29c',N,"Nine.",.95,.32),('30',N,"I ran home. My mom opened the door.",1.1,.2),('30b',MO,"Can I help you, sweetie?",.96,.15),('31',N,"Leo walked right past me.",1.02,.4),('32',N,"Three.",.9,.4),('32b',N,"Two.",.9,.36),('32c',N,"One.",.9,.4),('33',N,"Zero.",.85,.55),
('34',N,"Everyone was gone. No voices. No colors.",.95,1.1),('35',N,"And on the bench, sat Walter.",.95,.35),('36',N,"Behind him stood everyone from the notebook.",1.0,.3),('37',WA,"There's only one way back. Someone out there has to remember you.",.92,.4),
('38',N,"But who? Everyone had forgotten us.",1.0,.3),('39',N,"Then, my number moved.",.96,.4),('39b',N,"One.",.9,.35),('40',N,"Somebody still remembers me.",.96,.35),('41',N,"It's you.",.85,.45),
('42',N,"My name is Milo. His name is Walter. Write it down. Please.",.98,.35),('43',N,"Then we can all come home.",.84,.4)]
gb=EspeakBackend('en-gb',preserve_punctuation=True,with_stress=True); us=tts._g
sos=lambda k,f,o=2: butter(o,f,btype=k,fs=SR,output='sos')
def tone(x,warm=False):
    x=sosfilt(sos('high',80),x); x=x+(.25 if warm else .42)*sosfilt(sos('band',[2600,5200],1),x)+(.4 if warm else .15)*sosfilt(sos('band',[110,240],1),x); e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6; x=x*np.minimum(1,(.12/e)**.45); return x/np.abs(x).max()
norm=lambda s: re.sub(r"[^a-z0-9']",'',s.lower())
def onsets(w,text):
    tok=text.split(); H=[(norm(x.word),max(0,float(x.start)-.2)) for q in hear(w) for x in q.words]; T=[norm(x) for x in tok]; on=[None]*len(tok)
    for b in difflib.SequenceMatcher(None,T,[h[0] for h in H],autojunk=False).get_matching_blocks():
        for k in range(b.size): on[b.a+k]=H[b.b+k][1]
    D=len(w)/24000; on[0]=0.; i=0
    while i<len(on):       # Luecken nach Silbenlaenge fuellen
        if on[i] is None:
            a=i-1; b=i
            while b<len(on) and on[b] is None: b+=1
            t1=on[b] if b<len(on) else D-.08; c=np.cumsum([len(T[k])+1.5 for k in range(a,b)]); 
            for k in range(a+1,b): on[k]=on[a]+(t1-on[a])*c[k-a-1]/c[-1]
            i=b
        else: i+=1
    for j in range(1,len(on)): on[j]=max(on[j],on[j-1]+.07)
    return [[a,round(o,3)] for a,o in zip(tok,on)]
t=0; parts=[]; T=[]
for i,v,s,sp,gap in L:
    tts._g=gb if v[0]=='b' else us; w=trim(say(s,v,sp),th=.006,pad=.02); t+=gap; W=onsets(w,s); x=tone(resample_poly(w,2,1).astype(float),v==WA)
    T.append(dict(id=i,who={N:'milo',BK:'baker',LE:'leo',MO:'mom',WA:'walter'}[v],t0=round(t,3),t1=round(t+len(w)/24000,3),words=[[a,round(t+o,3)] for a,o in W])); parts.append((t,x,v)); t+=len(w)/24000
END=t+1.7; tot=np.zeros((int(END*SR)+SR,2)); rng=np.random.default_rng(2)
def verb(x,wet,d): n=int(d*SR); q=np.arange(n)/SR; o=np.stack([x,x],1); o=np.vstack([o,np.zeros((n,2))]); 
def verb(x,wet,d):
    n=int(d*SR); q=np.arange(n)/SR; o=np.zeros((len(x)+n,2)); o[:len(x)]+=x[:,None]
    for c in (0,1): ir=sosfilt(sos('high',300),rng.standard_normal(n))*np.exp(-q/(d*.2)); ir/=np.sqrt((ir**2).sum()); f=fftconvolve(x,ir)[:len(o)]; o[:len(f),c]+=wet*f
    return o
ids=[l[0] for l in L]; g0=ids.index('34')
for k,(a,x,v) in enumerate(parts):
    i=ids[k]; wet,d=(.3,1.6) if i in('25','28b') else (.22,1.4) if k>=g0 and k<ids.index('40') else (.035,.5); y=verb(x*(.9 if v!=WA else .95),wet,d); p=int(a*SR); y=y[:len(tot)-p]; tot[p:p+len(y)]+=y
wf.write(OUT+'voice.wav',SR,(tot[:int(END*SR)]*.8).astype(np.float32)); json.dump(dict(end=round(END,3),lines=T),open(OUT+'timing.json','w'),indent=0)
env=np.sqrt(np.convolve((tot[:,0]**2),np.ones(1600)/1600,'same'))[::1600]; json.dump([round(float(q),3) for q in env/env.max()],open(OUT+'env.json','w'))
print('Laenge %.1fs, Worte %d'%(END,sum(len(l[2].split()) for l in L))); print(' | '.join(f"{q['id']}:{q['t0']:.1f}" for q in T))
