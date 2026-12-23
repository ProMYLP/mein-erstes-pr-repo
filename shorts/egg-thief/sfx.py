# Geraeusche fuer den Eierdieb: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR=48000; rs=np.random.default_rng(11); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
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
def crack(k=6,d=.16):          # Schale knackt
    t=T(d+.12); o=np.zeros(len(t))
    for i in range(k):
        a=int((i/k)**1.3*d*SR); y=filt(noise(.05),'band',[1100+rs.random()*900,6500])*np.exp(-T(.05)/(.004+.006*rs.random()))*(.6+.6*rs.random()); m=min(len(y),len(o)-a); o[a:a+m]+=y[:m]
    return fade(o*1.5+.35*swp(300*np.exp(-t/.03)+90)*np.exp(-t/.03),.0005,.02)
def peep(f=2500,d=.13): t=T(d); u=t/d; y=swp(f*(1+.42*np.sin(np.pi*u*.8)))*np.sin(np.pi*u)**.8; return fade((y+.25*y**3)*.5,.004,.02)
def suck(d=.42): t=T(d); u=t/d; return fade((swp(240*(6.5**u))*.35+filt(noise(d),'band',[500,5200])*.5)*u**1.8,.02,.006)
def drain(d=.9): t=T(d); u=t/d; return fade((swp(1500*(.13**u)+20*np.sin(2*np.pi*9*t))*.4+filt(noise(d),'band',[400,2600])*.18)*(1-u)**.7*np.minimum(1,u*12),.01,.08)
def minus(): t=T(.42); g=np.where(t<.16,1,0); f=np.where(t<.17,392,277.2); x=swp(f); x=np.tanh(2.2*(x+.3*swp(f*2))); e=np.where(t<.17,np.exp(-t/.12),np.exp(-(t-.17)/.11)); return fade(filt(x*e,'low',2600)*.42,.002,.03)
def plus():
    t=T(.75); o=np.zeros(len(t))
    for i,m in enumerate((72,76,79,84)): a=int(i*.062*SR); y=ting(m,.6)*.9+bell(m,.6)*.35; k=min(len(y),len(o)-a); o[a:a+k]+=y[:k]
    return fade(o*.6)
def munch(k=3):
    o=np.zeros(int((k*.17+.1)*SR))
    for i in range(k): a=int(i*.17*SR); y=(filt(noise(.09),'band',[450,2400])*np.exp(-T(.09)/.022)+.4*swp(190*np.exp(-T(.09)/.03)+70)*np.exp(-T(.09)/.02)); o[a:a+len(y)]+=y*(.8+.3*rs.random())
    return fade(o,.002,.02)
def rain(d,n,lo=88): 
    o=np.zeros(int((d+1)*SR))
    for i in range(n): x=ting(lo+[0,3,5,7,10,12,15,17][rs.integers(0,8)],.35); a=int(rs.random()*d*SR); o[a:a+len(x)]+=x*(.25+.6*rs.random())
    return o*.32
def grill(d):                  # Grillen bei Nacht
    t=T(d); p=(t%.62)/.62; e=np.where(p<.45,np.abs(np.sin(2*np.pi*p/.45*1.5))**.7,0); return fade(np.sin(2*np.pi*4300*t+.6*np.sin(2*np.pi*31*t))*e*.5+.35*np.sin(2*np.pi*4730*t)*np.roll(e,int(.27*SR)),.4,.4)
def shut(): t=T(.16); c=lambda o,g: np.where(t>=o,np.exp(-np.maximum(t-o,0)/.006)*g,0); return fade(filt(noise(.16),'band',[1300,8000])*(c(0,1)+c(.07,.8))*.9,.0005)
def slide(f0=260,f1=980,d=.3): t=T(d); u=t/d; return fade(swp(f0*(f1/f0)**u)*np.sin(np.pi*np.minimum(1,u*1.02))**.5*.4,.01,.02)
def stroh(d=.35): t=T(d); return fade(filt(noise(d),'band',[1800,8000])*np.abs(np.sin(2*np.pi*17*t+rs.random()*6))**2*np.sin(np.pi*t/d)*.5,.01,.04)
def glow(d,m=74): t=T(d); return fade(sum(np.sin(2*np.pi*nt(m+k)*t*(1+.0012*j))*a for k,a in ((0,.5),(7,.35),(12,.3),(16,.2),(19,.14)) for j in (-1,1))*.25*(.75+.25*np.sin(2*np.pi*3.1*t)),min(.3,d*.3),min(.5,d*.4))
def deess(v,lim=-10):        # zu scharfe S-Laute je Zeile auf lim dB unter die Stimme druecken
    v=v.copy(); hp=butter(4,5000,btype='high',fs=SR,output='sos'); bp=butter(3,[900,4000],btype='band',fs=SR,output='sos'); rms=lambda x,n: np.sqrt(np.convolve((x**2).mean(1),np.ones(n)/n,'same'))+1e-7
    for l in T_['lines']:
        q=slice(max(0,int((l['t0']-.05)*SR)),min(len(v),int((l['t1']+.1)*SR))); x=v[q]; h=sosfiltfilt(hp,x,axis=0); g=np.minimum(1,rms(sosfiltfilt(bp,x,axis=0),480).max()*10**(lim/20)/rms(h,240)); g=np.convolve(np.pad(g,240,mode='edge'),np.ones(481)/481,'valid'); v[q]=x-h*(1-g)[:,None]
    return v
X,D,A=Bus(),Bus(),Bus()   # X: trocken, D: mit Raum, A: Umgebung
s=lambda i: SH[i]
# ---------- Umgebung ----------
n=N+3*SR; t=np.arange(n)/SR; ip=lambda *p: np.interp(t,[q[0] for q in p],[q[1] for q in p]); st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
platz=ip((0,1),(s('4')-.02,1),(s('4')+.03,.0),(s('8')-.02,0),(s('8')+.03,1),(s('12.4'),1),(s('12.4')+.05,0),(s('13b'),0),(s('13b')+.03,1),(s('13b.2'),1),(s('13b.2')+.05,0),(s('15b.3'),0),(s('15b.3')+.1,.8),(s('16.7')-.05,.8),(s('16.7'),0),(s('27'),0),(s('27')+.03,1),(s('28'),1),(s('28')+.03,0),(s('30.5'),0),(s('30.5')+.03,1),(s('30.7'),1),(s('30.7')+.03,0),(END,0))
A.b+=st(700,5200)*(.0105*platz*(.8+.2*np.sin(2*np.pi*.31*t)))[:,None]+st(180,900)*(.013*platz)[:,None]
drau=ip((0,1),(s('12.6'),1),(s('12.6')+.05,0),(s('13b'),0),(s('13b')+.05,1),(s('13b.2')+.05,1),(s('13b.2')+.1,.35),(s('14'),.35),(s('14')+.05,0),(s('19')-.05,0),(s('19')+.05,1),(s('19.4'),1),(s('19.4')+.1,.5),(w('21'),.5),(w('22'),.2),(w('23'),0),(s('24'),0),(s('24')+.4,.22),(s('26'),.22),(s('26')+.4,0),(s('30'),0),(s('30')+.05,.7),(s('30.7'),.7),(s('30.7')+.05,0),(s('33.1'),0),(s('33.1')+.05,.7),(s('33c.9b'),.7),(s('34'),.5),(END,.5))
q=.4
while q<END:
    g=drau[int(q*SR)]
    if g>.03: D.add(q,bird(),.075*g,rs.random()*1.6-.8)
    q+=.7+rs.random()*1.7
wn=ip((0,0),(s('16.7')-.05,0),(s('16.7')+.1,.8),(s('17')-.05,.8),(s('17')+.05,0),(s('32')-.05,0),(s('32')+.1,.7),(s('32b')-.1,.9),(s('32b')+.3,1.5),(s('33'),1.5),(s('33')+.6,.5),(s('33.1'),.3),(s('33.1')+.05,0),(s('33c.9b')-.02,0),(s('33c.9b')+.1,.6),(s('34b.4'),.45),(s('35'),.1),(END,.1))
A.b+=st(160,620)*(wn*(.6+.4*np.sin(2*np.pi*.23*t+1)*np.sin(2*np.pi*.41*t))*.055)[:,None]
A.add(s('16.7'),grill(s('19')-s('16.7')),.016,-.4); A.add(s('35'),grill(END-s('35')),.014,.4); A.add(s('15b'),grill(s('16.7')-s('15b')+.1),.008,.3)
# ---------- Uebergaenge ----------
no=('1','4.5','12.4','12.6','12.8','14.3','14.7','17.2','17.6','17.10','18.5','19.11','20','21','22','23','23.5b','24','24.6','25','26','26.5','28.6','29','31','31.2','31.3','32','32b','32b.1','33','33.1','33b','33c','33c.7','33c.8','33c.9','33c.9b','34','34b','34b.4')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.12,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
# 1-3: Der Mann, das Ei, die Frisur
X.add(0,whoosh(.45,False),.2); [X.add(.2+i*.14,step(120),.2,.3) for i in range(4)]; X.add(.62,stroh(),.3); X.add(w('1',5)+.0,slide(300,820,.26),.3); D.add(1.12,ting(91),.12)
g=w('1',10)+.12; X.add(g-.36,suck(.36),.4); X.add(g,poof(),.62); X.add(g+.01,pop(300,900,.12),.5); X.add(g+.12,boing(),.3); D.add(g+.05,shimmer(.5,86),.1)
for i,o in ((0,0),(1,.16),(2,.32)): pp(s('2')+.12+o,[0,4,-5][i],.26,(i-1)*.5)
X.add(w('2',2)+.1,boing(),.16)
h=w('2b',3)+.06; X.add(h-.34,crack(4,.1),.3); X.add(h+.1,crack(7,.12),.3); X.add(h+.12,poof(),.16); X.add(h+.16,pop(380,1100,.1),.26); [X.add(h+.42+i*.15,peep(2700+200*i),.2,.1) for i in range(2)]; D.add(h+.05,shimmer(.4,88),.12)
[X.add(s('2b.4')+.12+i*.42,peep(2500),.17,-.2) for i in range(2)]; [X.add(s('2b.4')+.02+i*.419,boing(),.1,-.2) for i in range(3)]
[pp(s('3')+.05+i*.09,[0,4,7,12][i],.16,(i-1.5)*.4) for i in range(4)]; D.add(w('3',7)-.02,coin(),.18); D.add(w('3',7),shimmer(.7,88),.16)
# 4-6: Schuh
[X.add(s('4')+.05+i*.2,step(95),.16,-.3) for i in range(4)]; g=w('4',6)+.08; X.add(g-.02,slide(700,250,.3),.26); X.add(g-.1,suck(.4),.4); X.add(g+.3,pop(260,620,.13),.5); X.add(g+.3,boing(),.24); X.add(w('4',6)+.18,minus(),.42)
[X.add(s('5')+.12+i*.24,pop(300+40*(i%2),420,.05),.12) for i in range(4)]
h=w('6',2)+.08; X.add(h-.1,crack(8,.16),.62); X.add(h,poof(),.36); X.add(h+.02,pop(340,1000,.1),.4); [X.add(h+.2+i*.16,peep(2100+350*i),.22) for i in range(2)]
g=s('6.5'); X.add(g,whoosh(.4,True),.16); D.add(g+.02,rain(1.2,46),.5); D.add(w('6',7)-.03,coin(),.42)
# 7-9: Schatten
for i in range(7): X.add(s('7')+.04+i*.19,step(120+15*(i%2)),.28,.2); X.add(s('7')+.12+i*.21,step(90),.14,-.5)
D.add(s('7')+.2,rain(1.0,12),.24); g=w('8',2)-.05; X.add(g,slide(180,620,.26),.3); D.add(g+.02,drone(.9,38),.2); X.add(g+.28,boing(),.14); X.add(g+.78,suck(.34),.5); X.add(g+1.1,pop(240,560,.14),.52); X.add(w('8',4)+.64,minus(),.42)
X.add(s('9')+.02,thud(),.18)
# 10-11: Orange
[X.add(s('10')+.05+i*.21,step(95),.15,.3) for i in range(4)]; X.add(s('10.5')+.1,boing(),.12); g=w('10',6)+.02; X.add(g-.02,drain(.8),.5); X.add(g+.1,suck(.3),.3); X.add(g+.4,pop(260,600,.12),.4); X.add(w('10',6)+.36,minus(),.42)
X.add(s('11')+.95,boing(),.14); X.add(s('11')+.1,pop(300,420,.06),.16)
# 12: Reich
g=s('12'); D.add(g,rain(.8,40),.5); D.add(w('12',3)-.02,coin(),.44); D.add(w('12',3),shimmer(.5,88),.16)
g=s('12.4'); X.add(g,slide(200,900,.24),.3); X.add(g+.24,thud(.3,70),.5); X.add(g+.24,boing(),.2); D.add(g+.26,ting(93),.16); X.add(g+.14,pop(500,900,.08),.2,.4)
g=s('12.6'); X.add(g-.02,whoosh(.3,True),.24); D.add(g+.12,impact(.9,45,.2),.32); [D.add(g+.14+i*.09,bell(m,.7),.18) for i,m in enumerate((77,81,84))]
g=s('12.8'); X.add(g,pop(300,520,.1),.3); X.add(w('12',9)-.08,whoosh(.62,False,300,5000),.34); D.add(w('12',9)+.42,impact(1.1,40,.15),.3); D.add(g+.1,rain(1.1,30),.34)
# 13-14: Lily
X.add(s('13')+.02,boing(),.12); X.add(w('13',5)+.0,thud(.25,85),.34); [X.add(s('13.5')+.14+i*.285,step(80),.22) for i in range(3)]; D.add(w('13',4),ting(89),.12)
[pp(s('13b')-.02+i*.06,[5,9,12][i],.12,(i-1)*.4) for i in range(3)]; D.add(w('13b',1)+.42,ting(96),.1)
def klau(q): X.add(q-.18,whoosh(.2,True,900,9000),.24,.2); D.add(q,ting(101,.5),.2); X.add(q+.02,pop(420,980,.08),.34); X.add(q+.12,boing(),.16)
klau(w('13b',6)-.05); X.add(s('13b.8')+.1,munch(5),.44,.1); [X.add(s('14')+.1+i*.35,filt(noise(.12),'band',[700,3000])*np.sin(np.pi*T(.12)/.12)*.3,.3,-.2) for i in range(3)]
D.add(w('14',9),thud(.4,50),.34); D.add(w('14',9),bell(57),.16)
# 15-16: Das goldene Ei
[X.add(s('15')+.06+i*.2,step(105),.22,.2) for i in range(3)]; X.add(s('15')+.2,whoosh(.25,True,700,5000),.14)
D.add(s('15.3')+.3,glow(1.8,76),.16); D.add(w('15',4)+.1,ting(93),.14); D.add(s('15b')-.02,glow(1.1,74),.42); D.add(s('15b')+.02,shimmer(1.0,86),.2); D.add(w('15b',1),bell(81),.16)
X.add(s('15b.3'),whoosh(1.4,True,200,4200),.2); D.add(s('15b.3')+1.2,glow(.7,74),.24); D.add(w('16',0)+.02,thud(.5,48),.3); D.add(s('16')+.6,glow(1.2,69),.1)
[X.add(s('16.7')+.06+i*.17,step(90),.2,-.3+.15*i) for i in range(4)]; g=s('16.10'); X.add(g+.12,stroh(.3),.4); D.add(g+.2,glow(1.0,74),.55); D.add(g+.26,impact(1.4,50,.1),.34); [D.add(g+.26+i*.05,bell(m,1.2),.16) for i,m in enumerate((74,78,81,86))]
# 17-18: Warten
g=s('17'); [X.add(g+.02+i*.07,tick(1900+(i%2)*500),.24) for i in range(8)]; [X.add(q,clock(),.2,.3) for q in np.arange(s('17.2'),s('18.5')-.1,.5)]
[pp(w('17',i)-.02,m,.26) for i,m in ((3,0),(7,2),(12,4))]; [D.add(w('17',i)+.02,ting(m),.14) for i,m in ((5,89),(9,91),(14,93))]; [X.add(s('17.10')+.3+i*.2,pop(330,460,.05),.14) for i in range(3)]
D.add(s('18')+.1,glow(1.3,74),.22); D.add(w('18',4),thud(.4,50),.24); g=s('18.5'); [X.add(g+.1+i*.4247,boing(),.2) for i in range(2)]; D.add(w('18',6),coin(),.16); D.add(g+.3,shimmer(.55,91)[::1],.2); D.add(g+.68,glow(.8,73),.3); D.add(g+.72,bell(61,1.4),.16)
# 19-23: Das fremde Maedchen
D.add(s('19')+.05,ting(91),.12); [X.add(s('19.4')+.1+i*.33,munch(1),.22,.1) for i in range(3)]; X.add(w('19',7)+.05,boing(),.12); D.add(s('19.10')+.02,ting(101,.5),.16); X.add(s('19.11')+.32,munch(6),.44); X.add(w('19',14)+.44,pop(420,900,.08),.18)
X.add(s('20')+.14,pop(300,760,.12),.3); X.add(s('20')+.16,boing(),.16); D.add(s('21')+.02,thud(.3,60),.2); D.add(w('21',1)-.05,bell(62,1.6),.14)
D.add(w('22',2),thud(.5,48),.36); D.add(w('22',2),bell(57,2.0),.18); [X.add(q,heart(),.5) for q in (s('23')+.1,s('23')+.85)]; X.add(s('23.5b')+.3,ting(98,.5),.22); X.add(s('23.5b')+.31,thud(.12,160),.16); D.add(s('23.5b')+.03,drone(.5,38),.08)
# 24-27: Das Foto
X.add(s('24')+.1,page(.26),.2,-.2); X.add(s('24.6')-.03,shut(),.3); D.add(s('24.6'),ting(89),.1); X.add(w('25',2)+.0,page(.45),.44); [X.add(w('25',k)-.02,scrib(.2),.16,.1) for k in (7,8,9,10,11)]
D.add(w('26',4),thud(.4,46),.22); [D.add(s('26.5')+.25+i*.62,ting(86-3*i,.8),.07) for i in range(2)]; X.add(w('27',4)-.62,rever(.6),.3); D.add(w('27',4),impact(1.5,42,.35),.5); X.add(w('27',4),thud(.3,60),.4)
# 28-29: Sie ist im Ei
D.add(s('28')+.1,glow(1.6,62),.2); [X.add(q,heart(),.42) for q in (s('28')+.35,s('28')+1.1)]; D.add(s('28.6'),glow(1.4,74),.34); X.add(w('28',9)-.6,rever(.55),.26); D.add(w('28',9)-.02,impact(1.9,34,.25),.6); D.add(w('28',9),bell(50,2.2),.24); X.add(w('28',9)+.14,minus(),.4)
X.add(s('29')+.02,crack(5,.12),.5); g=w('29',4)+.02; X.add(g,crack(8,.16),.8); X.add(g+.22,crack(10,.2),.9); D.add(g,impact(1.0,44,.2),.34); [X.add(q,heart(),.5) for q in (s('29')+.4,s('29')+1.15,s('29.5')+.35,s('29.5')+.95)]; X.add(s('29.5')+.1,whoosh(.3,True),.2); X.add(s('29.5')+.75,thud(.25,80),.3); X.add(s('29.5')+1.2,crack(3,.08),.3); X.add(s('30')-.7,riser(.68,140,900),.24)
# 30-31: Rennen
for q in np.arange(s('30')+.02,s('30.7')-.04,.171): k=int(round((q-s('30'))/.171)); X.add(q,step(125 if k%2 else 100),.42 if s('30.3')<=q<s('30.5') else .26,(-1)**k*.2)
for q in np.arange(s('30.7')+.03,s('32')-.1,.16): D.add(q,step(150),.34,0)
X.add(s('30.3')-.05,whoosh(.2,True),.2); X.add(s('30.5')-.05,whoosh(.2,True),.2)
for i,(q,m) in enumerate(((s('31'),44),(s('31.2'),42),(s('31.3'),40))): X.add(q-.03,crack(5+2*i,.07),.42+.05*i); D.add(q-.03,impact(.45,m,.12),.24+.04*i)
X.add(s('32')-.3,riser(.3,300,1500),.2)
# 32: Zurueck ins Nest, Stille
X.add(s('32')+.02,step(110),.22); X.add(w('32',1)+.26,stroh(.4),.42); X.add(w('32',1)+.28,thud(.22,90),.3); X.add(s('32')+1.05,heart(),.4); D.add(w('32b',4),thud(.5,42),.2); X.add(s('32b.1')+1.1,filt(noise(.4),'band',[300,1500])*np.sin(np.pi*T(.4)/.4)*.3,.1)
# 33: Alles kommt zurueck
g=s('33'); D.add(g,shimmer(.75,84)[::-1],.4); [X.add(g+o,crack(3,.06)[::-1],.24) for o in (.22,.38,.52,.64)]; D.add(g+.05,glow(.9,77),.36); X.add(g+.1,rever(.58),.24)
for i,k in enumerate(('33.1','33b','33c','33c.7','33c.8','33c.9')): X.add(s(k)-.08,whoosh(.3,False,700,8000),.17,(-1)**i*.3); D.add(s(k),bell([77,81,84,82,84,86][i],1.2),.15)
D.add(s('33b')+.1,rev(np.stack([filt(noise(.8),'band',[500,2600])*np.sin(np.pi*T(.8)/.8)]*2,1))[:,0],.05); klau(w('33c',3)-.02); [X.add(s('33c.8')+.03+i*.1,step(170),.2,.1+.1*i) for i in range(3)]; X.add(s('33c.9')+.08,munch(3),.4); D.add(s('33c.9b'),bell(72,1.8),.14); D.add(s('33c.9b')+.05,glow(.8,77),.16)
# 34: Lily ist wieder da
D.add(w('34'),bell(77,2.2),.18); D.add(w('34')+.02,shimmer(1.1,89),.16); X.add(w('34')+.12,plus(),.42); [X.add(s('34b')-.32+i*.13,step(165),.2,-.4+.1*i) for i in range(3)]; X.add(s('34b.4')+.02,whoosh(.26,True,300,3000),.2); X.add(s('34b.4')+.26,thud(.25,95),.36); D.add(s('34b.4')+.28,shimmer(.8,86),.18)
# 35-36: Ein Schatten fuer zwei
[X.add(s('35')+.3+i*.4,peep(2100+250*i),.2,.4) for i in range(2)]; X.add(w('35',4),boing(),.16); X.add(w('35',8),pop(420,300,.1),.2); X.add(w('36',3)-.03,slide(380,760,.2),.2); X.add(w('36',5)+.02,plus(),.42)
[X.add(q,step(105 if k%2 else 85),.17,(-1)**k*.15) for k,q in enumerate(np.arange(s('36.6')+.1,END-.4,.34))]; pp(LQ:=L['36']['t1']+.35,5,.34); D.add(LQ+.02,ting(93),.16)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.5*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
