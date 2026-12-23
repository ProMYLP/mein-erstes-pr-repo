# Geraeusche fuer die Story: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR=48000; rs=np.random.default_rng(11); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=min(T_['end'],T_['lines'][-1]['t1']+1.7); N=int(END*SR)
w=lambda i,k=0: L[i]['words'][k][1]
T=lambda d: np.arange(int(d*SR))/SR
filt=lambda x,k,f,o=2: sosfilt(butter(o,f,btype=k,fs=SR,output='sos'),x)
noise=lambda d: rs.standard_normal(int(d*SR))
nt=lambda m: 440*2**((m-69)/12)
def fade(x,a=.003,r=.01): x=x.copy(); A=max(1,int(a*SR)); R=max(1,int(r*SR)); x[:A]*=np.linspace(0,1,A); x[-R:]*=np.linspace(1,0,R); return x
class Bus:
    def __init__(s): s.b=np.zeros((N+3*SR,2))
    def add(s,t,x,g=1,pan=0):
        i=int(round(t*SR)); 
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(s.b)-i)
        if n>0: s.b[i:i+n,0]+=x[:n]*g*np.cos((pan+1)*np.pi/4)*1.414; s.b[i:i+n,1]+=x[:n]*g*np.sin((pan+1)*np.pi/4)*1.414
def rev(x,d=1.4,wet=.3,hp=250):
    n=int(d*SR); t=np.arange(n)/SR; o=x.copy()
    for c in (0,1): ir=filt(rs.standard_normal(n),'high',hp)*np.exp(-t/(d*.22)); ir/=np.sqrt((ir**2).sum()); o[:,c]+=wet*fftconvolve(x[:,c],ir)[:len(x)]
    return o
swp=lambda f: np.sin(2*np.pi*np.cumsum(f)/SR)
def pop(f0=420,f1=980,d=.09): t=T(d); return fade(swp(f0+(f1-f0)*(t/d)**.6)*np.exp(-t/(d*.45)),.002,.01)*.8
def ting(m=93,d=.7): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in ((1,.5,.16),(1.51,.3,.09),(2.63,.25,.05),(4.1,.12,.03))),.001)
def bell(m,d=1.8): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in ((1,1,.6),(2,.35,.35),(2.76,.28,.2),(5.4,.12,.08))),.002,.1)*.5
def whoosh(d=.32,up=True,lo=500,hi=7000): t=T(d); u=t/d; x=noise(d); e=np.sin(np.pi*u**(1.7 if up else .6))**2; return fade((filt(x,'band',[lo,lo*4])*(1-u)+filt(x,'band',[hi/4,hi])*u)*e*.8)
def impact(d=2.0,lo=36,n=.5): t=T(d); return fade(np.tanh(2.4*swp(lo+80*np.exp(-t/.08))*np.exp(-t/(d*.28)))+n*filt(noise(d),'low',2200)*np.exp(-t/.12)+.2*filt(noise(d),'high',3000)*np.exp(-t/.22),r=.25)
def thud(d=.25,f=70): t=T(d); return fade(swp(f+90*np.exp(-t/.02))*np.exp(-t/.06)+.3*filt(noise(d),'low',900)*np.exp(-t/.02))
def tick(f=2600): t=T(.05); return fade(np.sin(2*np.pi*f*t)*np.exp(-t/.006)+.5*filt(noise(.05),'high',4000)*np.exp(-t/.003),.0005)
def clock(): t=T(.16); return fade((np.sin(2*np.pi*1250*t)+.6*np.sin(2*np.pi*2050*t))*np.exp(-t/.018)+.5*filt(noise(.16),'band',[1500,5000])*np.exp(-t/.006),.0005)
def step(f=110): t=T(.11); return fade(swp(f+60*np.exp(-t/.01))*np.exp(-t/.025)*.8+filt(noise(.11),'band',[700,3200])*np.exp(-t/.014)*.35,.001)
def heart(): t=T(.42); b=lambda o,a: np.where(t>=o,np.sin(2*np.pi*52*(t-o))*np.exp(-np.maximum(t-o,0)/.055)*a,0); return fade(np.tanh(2.2*(b(0,1)+b(.17,.75))),.004,.03)
def page(d=.3):
    t=T(d); u=t/d; x=filt(noise(d),'band',[1400,9000])*(np.sin(np.pi*u**.7)**2)*(.6+.4*np.sin(2*np.pi*(18+30*u)*t)**2)*.7; k=int(d*.8*SR); y=filt(noise(.03),'band',[900,5000])*np.exp(-T(.03)/.008); m=min(len(y),len(x)-k); x[k:k+m]+=.6*y[:m]; return fade(x)
def scrib(d=.2): t=T(d); return fade(filt(noise(d),'band',[2600,8200])*(np.abs(np.sin(2*np.pi*9*t+rs.random()*6))**.7)*np.sin(np.pi*t/d)**.5*.5,.01,.03)
def bird():
    o=np.zeros(int(.9*SR)); p=0; b=2600+rs.random()*1600
    for _ in range(rs.integers(2,6)):
        d=.05+rs.random()*.07; t=T(d); f=b*(1+.22*np.sin(2*np.pi*(6+rs.random()*8)*t+rs.random()*6)+(rs.random()-.4)*.5*t/d); y=swp(f)*np.sin(np.pi*t/d)**1.3; i=int(p*SR)
        if i+len(y)>len(o): break
        o[i:i+len(y)]+=y; p+=d+.03+rs.random()*.06
    return o*.5
def bikebell(): t=T(.9); r=np.abs(np.sin(2*np.pi*13*t))**.4; return fade((np.sin(2*np.pi*2350*t)+.7*np.sin(2*np.pi*3170*t)+.4*np.sin(2*np.pi*5400*t))*(np.exp(-t/.16)+np.where(t>.2,np.exp(-np.maximum(t-.2,0)/.2),0))*(.55+.45*r)*.32,.001,.1)
def coin(): t=T(.8); return fade(sum(np.where(t>=o,(np.sin(2*np.pi*f*(t-o))+.5*np.sin(2*np.pi*f*2.41*(t-o)))*np.exp(-np.maximum(t-o,0)/.12),0) for o,f in ((0,2093),(.07,2637),(.12,3136)))*.28+.35*filt(noise(.8),'high',5000)*np.exp(-t/.03),.001,.05)
def riser(d=1.0,f0=180,f1=900): t=T(d); u=t/d; return fade((swp(f0*(f1/f0)**u)*.25+filt(noise(d),'band',[900,6500])*.5)*u**2.2,.02,.012)
def rever(d=.7): return whoosh(d,True,700,9000)*np.linspace(0,1,int(d*SR))**1.6
def shimmer(d=1.4,base=84): 
    o=np.zeros(int((d+1)*SR)); 
    for i in range(int(d*13)): x=ting(base+[0,2,4,7,9,12,14,16,19][rs.integers(0,9)],.6); k=int((i/13+rs.random()*.04)*SR); o[k:k+len(x)]+=x[:len(o)-k]*(1-i/(d*13)*.7)
    return o*.4
def poof(d=.5): t=T(d); return fade(filt(noise(d),'band',[300,3600])*np.exp(-t/.11)*.9+swp(700*np.exp(-t/.12)+90)*np.exp(-t/.1)*.5,.003,.05)
def boing(): t=T(.38); return fade(swp(260+170*np.exp(-t/.09)*np.cos(2*np.pi*15*t)+120*t/.38)*np.exp(-t/.14)*.7,.002,.03)
def creak(d=.55): t=T(d); f=210+130*np.sin(np.pi*t/d)+18*np.sin(2*np.pi*23*t); x=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(x*(.5+.5*np.abs(np.sin(2*np.pi*31*t))),'band',[500,2600])*np.sin(np.pi*t/d)*.5,.02,.05)
def buzz(d=.35): t=T(d); g=(rs.random(int(d*60)+1)>.4).repeat(SR//60)[:len(t)]; return fade(np.sign(np.sin(2*np.pi*100*t))*g*filt(noise(d),'band',[1500,6000])*.5+np.sin(2*np.pi*120*t)*g*.15,.002,.02)
def drone(d,m=33): t=T(d); return fade(sum(np.sin(2*np.pi*nt(m)*r*t+p)*a for r,a,p in ((1,.6,0),(1.5,.3,1),(2.01,.25,2),(1.06,.35,.5)))*(.8+.2*np.sin(2*np.pi*.4*t)),.35,.4)
def deess(v,lim=-10):        # zu scharfe S-Laute je Zeile auf lim dB unter die Stimme druecken
    v=v.copy(); hp=butter(4,5000,btype='high',fs=SR,output='sos'); bp=butter(3,[900,4000],btype='band',fs=SR,output='sos'); rms=lambda x,n: np.sqrt(np.convolve((x**2).mean(1),np.ones(n)/n,'same'))+1e-7
    for l in T_['lines']:
        q=slice(max(0,int((l['t0']-.05)*SR)),min(len(v),int((l['t1']+.1)*SR))); x=v[q]; h=sosfiltfilt(hp,x,axis=0); g=np.minimum(1,rms(sosfiltfilt(bp,x,axis=0),480).max()*10**(lim/20)/rms(h,240)); g=np.convolve(np.pad(g,240,mode='edge'),np.ones(481)/481,'valid'); v[q]=x-h*(1-g)[:,None]
    return v
X,D,A=Bus(),Bus(),Bus()   # X: trocken, D: mit Raum, A: Umgebung
# ---------- Umgebung: Tag (Voegel, Brunnen, Leute) / graue Welt (Wind) ----------
z0=w('33'); g0=z0+.62; back=SH['43']+.3; n=N+3*SR; t=np.arange(n)/SR
g=np.interp(t,[0,.02,w('17',4)-.05,w('17',4)+.2,w('18')-.1,w('18')+.3,w('27',2),w('29')-.1,w('29')+.4,z0-.05,z0,back,back+.4,END],[1,1,1,.45,.45,1,.8,.8,.35,.12,0,0,1,1])
wat=np.stack([filt(rs.standard_normal(n),'band',[700,5200]) for _ in (0,1)],1)*(.8+.2*np.sin(2*np.pi*.31*t))[:,None]; mur=np.stack([filt(rs.standard_normal(n),'band',[180,900]) for _ in (0,1)],1)*(.7+.3*np.sin(2*np.pi*.9*t)*np.sin(2*np.pi*.37*t))[:,None]
A.b+=(wat*.011+mur*.014)*g[:,None]
q=.4
while q<END:
    if q<z0-3 or q>back: D.add(q,bird(),.075*np.interp(q,t[::4800],g[::4800]),rs.random()*1.6-.8)
    q+=.7+rs.random()*1.9
wn=np.interp(t,[0,g0-.1,g0+1.2,w('39b')-.1,w('39b')+.8,back,back+.5],[0,0,1,1,.45,.45,0]); wind=np.stack([filt(rs.standard_normal(n),'band',[160,620]) for _ in (0,1)],1); lf=.6+.4*np.sin(2*np.pi*.23*t+1)*np.sin(2*np.pi*.11*t); A.b+=wind*(wn*lf*.05)[:,None]
A.add(g0+.1,drone(w('39b')-g0-.2,33),.05)
# ---------- Uebergaenge ----------
for k,(i,s) in enumerate(SH.items()):
    if i in ('1','33','34','32','32b','32c','29','39b','43','25.6','41'): continue
    if k%2==0: X.add(s-.13,whoosh(.26,True),.13,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
# 1-2: Zahlen ploppen auf
X.add(0,whoosh(.55,False),.22); D.add(0,ting(88),.16)
for i in range(6): pp(.12+i*.13,[0,2,4,7,9,12][i],.16,(i%3-1)*.5)
for i in range(3): pp(w('1',6)+i*.12,[4,7,12][i],.22,(i-1)*.4)
X.add(SH['2']+.45,boing(),.3)
for i in range(13): X.add(w('3',3)+.05+i*.062,tick(2000+i*110),.13)       # Buergermeister zaehlt hoch
D.add(w('3',3)+.9,bell(84),.2); D.add(w('3',3)+.9,ting(96),.16)
pp(SH['4']+.12,3); D.add(w('4',3),ting(91),.13); pp(SH['5']+.12,5); pp(w('5',5),9,.22); X.add(SH['5']+.3,boing(),.12)
X.add(SH['6.6']+.02,pop(260,620,.13),.5); X.add(w('6',8)-.02,boing(),.24)
D.add(SH['7']+.1,shimmer(.5,88),.17); D.add(SH['8']+.12,coin(),.36); D.add(w('8',3),coin(),.24)
X.add(SH['9']+.05,thud(),.4); X.add(SH['9.6']-.1,riser(w('9',10)-SH['9.6']+.1,150,620),.24); D.add(w('9',10),impact(1.7),.42)
D.add(w('10',3),thud(.4,55),.4); X.add(SH['10.4']+.15,boing(),.2); X.add(SH['10.6']+.1,riser(1.35,120,330),.13)
# Walter
D.add(SH['11.9']+.1,ting(86),.12); D.add(w('12',3),bell(69),.3); D.add(w('12',3)+.03,thud(.4,50),.34)
for i in range(11): X.add(SH['13']+.05+i*.235,step(100+15*(i%3)),.17,np.sin(i)*.7)
pp(w('14',7),7,.3); pp(w('14',7)+.16,12,.24); pp(w('14',11),2,.26); D.add(w('14',14),ting(91),.12)
X.add(SH['15']+.02,bikebell(),.34,-.2); X.add(SH['15.3'],whoosh(.5,True),.24,.3); X.add(SH['15.3']+.12,bikebell(),.16,.4); [pp(SH['15.5']+.08+i*.11,[4,7,12][i],.26,(i-1)*.5) for i in range(3)]
X.add(w('16',5)-.02,buzz(.5),.22); D.add(w('16',5),bell(64),.16); X.add(SH['16']+.3,whoosh(.7,True),.14,-.4)
X.add(SH['17']+.42,thud(.3,60),.36); X.add(SH['17.4'],whoosh(.9,False,300,3000),.2); D.add(w('17',6),bell(62),.24)
pp(SH['18b']+.12,-5,.36); X.add(SH['18b']+.14,boing(),.2); pp(SH['19b']+.12,-3,.36); X.add(SH['19b']+.14,boing(),.2)
for o in (0,.13,.26): X.add(SH['20']-.12+o,thud(.12,140),.3)
X.add(SH['20']+.22,creak(.5),.2); X.add(SH['20b.4']-.02,whoosh(.6,True,250,5000),.3); X.add(w('20b',6),impact(1.2,40,.2),.36); X.add(SH['20b.4']+.75,heart(),.45)
D.add(w('21',6),ting(90),.2); pp(w('21',5),0,.24); X.add(SH['22']+.1,whoosh(.45,True,900,6000),.2); X.add(w('22',4),thud(.3,75),.42)
for i in range(3): X.add(SH['23']+i*.42+.02,page(.32),.42,.2-.2*i)
nz=w('24',5)-w('24',0)+.1; nn=max(1,round(nz/.42))
for i in range(nn): X.add(SH['24']+i*nz/nn+.02,page(.32),.42,.2)
D.add(w('24',6),bell(57),.18)
for k in range(8): X.add(w('25',k)-.02,scrib(.24),.3,.15)
D.add(w('25',6),impact(2.0,38,.2),.4); D.add(w('25',6),bell(52),.28)
X.add(SH['26'],whoosh(.8,True,250,4500),.26); [X.add(SH['26']+.35+i*.78,heart(),.5) for i in range(2)]; D.add(w('26',7),thud(.4,48),.42)
X.add(w('27',2)-.55,rever(.6),.3); X.add(w('27',2)+.1,poof(),.6); D.add(w('27',2)+.12,shimmer(.6,86),.12); D.add(w('27',5),thud(.4,46),.4)
for k in range(8): X.add(w('28b',k)-.02,scrib(.18),.32,.15)
D.add(SH['28b'],drone(w('29')-SH['28b']+.3,38),.12); D.add(w('28b',5),impact(1.8,34,.15),.34)
# Countdown
X.add(w('29')-.7,rever(.7),.3)
for k,i in enumerate(('29','29b','29c')): X.add(w(i),clock(),.5); D.add(w(i),impact(1.0,44-3*k,.35),.46)
for i in range(5): X.add(SH['30']+i*.12,step(130),.34,(-1)**i*.25)
X.add(SH['30.3']+.02,creak(.42),.26); X.add(SH['30.3']+.42,thud(.2,90),.3); [X.add(x,heart(),.5) for x in (SH['30'],SH['30.3']+.55,SH['30b']+.3,SH['30b.4']+.1)]
X.add(SH['30b.4']+.35,clock(),.34); D.add(SH['30b.4']+.02,bell(57),.24); [X.add(SH['31']+.05+i*.42,step(95),.28,-.3) for i in range(4)]; X.add(SH['31']+.2,clock(),.3); X.add(SH['31']+.75,heart(),.5)
X.add(w('32')-.9,riser(w('33')-w('32')+.85,90,1100),.3)
for k,i in enumerate(('32','32b','32c')): X.add(w(i)-.05,clock(),.5); D.add(w(i)-.05,impact(.95,42-3*k,.3),.52); X.add(w(i)+.45,heart(),.62)
D.add(z0,impact(3.0,27,.7),.95); X.add(z0,thud(.5,40),.6)
rt=T(3.2); X.add(g0-.05,fade(np.sin(2*np.pi*3400*rt)*np.exp(-rt/1.1),.25,.4),.035); X.add(g0-.02,whoosh(.9,False,300,5000),.24)
# Graue Welt
D.add(w('35',4),bell(60),.24); D.add(w('35',4)+.35,bell(67),.14); X.add(SH['36']+.15,whoosh(1.7,True,140,1800),.34); D.add(SH['36']+.35,impact(2.8,30,.15),.5); D.add(w('36',3),drone(2.6,28),.1)
D.add(SH['37.5']+.1,bell(64),.12); D.add(w('38',1),thud(.4,48),.3)
X.add(SH['39'],riser(w('39b')-SH['39'],160,1300),.34); [X.add(w('39b')-1.15*(1-(i/12)**.8),tick(1700+i*120),.16) for i in range(12)]
D.add(w('39b')-.04,impact(1.6,50,.2),.36); D.add(w('39b')+.1,shimmer(1.6,84),.27); [D.add(w('39b')+.12+i*.055,bell(m,1.6),.17) for i,m in enumerate((72,76,79,84))]
D.add(SH['40']+.2,shimmer(1.0,88),.1); D.add(w('41',1),impact(1.4,46,.3),.46); D.add(w('41',1),ting(96),.2); D.add(w('41',1),bell(79),.14)
pp(w('42',3),9,.36); D.add(w('42',3),ting(93),.14); D.add(w('42',7),shimmer(.8,86),.24); [D.add(w('42',7)+i*.05,bell(m,1.2),.16) for i,m in enumerate((76,79,84))]; pp(w('42',7),12,.3)
pp(w('42',8),0,.4)
for i in range(15): X.add(w('42',8)+.12+i/17,tick(1500+300*rs.random()),.3,(rs.random()-.5)*.4)
pp(w('42',8)+1.05,12,.34)
# Schluss: Farben kommen zurueck, alle feiern, die Zahl steigt auf 4013 (eins mehr als der Buergermeister)
c=SH['43']; e=SH['43.4']; X.add(c-.15,riser(.6,220,1300),.3); D.add(c+.4,impact(1.6,52,.15),.34); [D.add(c+.4+i*.05,bell(m,1.9),.17) for i,m in enumerate((60,67,72,76,79))]; D.add(c+.42,shimmer(1.6,84),.24)
X.add(e-.12,whoosh(.3,True),.14); X.add(e,pop(300,700,.12),.22)
[X.add(e+(i/24)**1.5*1.1,tick(1700+i*95),.17) for i in range(24)]; D.add(e+1.1,bell(84,1.6),.24); D.add(e+1.1,bell(88,1.6),.16); D.add(e+1.1,ting(96),.18); D.add(e+1.12,shimmer(.9,88),.14)
for i in range(4): D.add(c+.5+i*.55+rs.random()*.2,bird(),.09,rs.random()*1.4-.7)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.45*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
