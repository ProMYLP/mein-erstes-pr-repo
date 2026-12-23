# Geraeusche fuer das Weihnachts-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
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
def rever(d=.7): return whoosh(d,True,700,9000)*np.linspace(0,1,int(d*SR))**1.6
def shimmer(d=1.4,base=84): 
    o=np.zeros(int((d+1)*SR)); 
    for i in range(int(d*13)): x=ting(base+[0,2,4,7,9,12,14,16,19][rs.integers(0,9)],.6); k=int((i/13+rs.random()*.04)*SR); o[k:k+len(x)]+=x[:len(o)-k]*(1-i/(d*13)*.7)
    return o*.4
def poof(d=.5): t=T(d); return fade(filt(noise(d),'band',[300,3600])*np.exp(-t/.11)*.9+swp(700*np.exp(-t/.12)+90)*np.exp(-t/.1)*.5,.003,.05)
def boing(): t=T(.38); return fade(swp(260+170*np.exp(-t/.09)*np.cos(2*np.pi*15*t)+120*t/.38)*np.exp(-t/.14)*.7,.002,.03)
def creak(d=.55): t=T(d); f=210+130*np.sin(np.pi*t/d)+18*np.sin(2*np.pi*23*t); x=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(x*(.5+.5*np.abs(np.sin(2*np.pi*31*t))),'band',[500,2600])*np.sin(np.pi*t/d)*.5,.02,.05)
def crack(k=6,d=.16):          # Schale knackt
    t=T(d+.12); o=np.zeros(len(t))
    for i in range(k):
        a=int((i/k)**1.3*d*SR); y=filt(noise(.05),'band',[1100+rs.random()*900,6500])*np.exp(-T(.05)/(.004+.006*rs.random()))*(.6+.6*rs.random()); m=min(len(y),len(o)-a); o[a:a+m]+=y[:m]
    return fade(o*1.5+.35*swp(300*np.exp(-t/.03)+90)*np.exp(-t/.03),.0005,.02)
def suck(d=.42): t=T(d); u=t/d; return fade((swp(240*(6.5**u))*.35+filt(noise(d),'band',[500,5200])*.5)*u**1.8,.02,.006)
def rain(d,n,lo=88): 
    o=np.zeros(int((d+1)*SR))
    for i in range(n): x=ting(lo+[0,3,5,7,10,12,15,17][rs.integers(0,8)],.35); a=int(rs.random()*d*SR); o[a:a+len(x)]+=x*(.25+.6*rs.random())
    return o*.32
def slide(f0=260,f1=980,d=.3): t=T(d); u=t/d; return fade(swp(f0*(f1/f0)**u)*np.sin(np.pi*np.minimum(1,u*1.02))**.5*.4,.01,.02)
def stroh(d=.35): t=T(d); return fade(filt(noise(d),'band',[1800,8000])*np.abs(np.sin(2*np.pi*17*t+rs.random()*6))**2*np.sin(np.pi*t/d)*.5,.01,.04)
def glow(d,m=74): t=T(d); return fade(sum(np.sin(2*np.pi*nt(m+k)*t*(1+.0012*j))*a for k,a in ((0,.5),(7,.35),(12,.3),(16,.2),(19,.14)) for j in (-1,1))*.25*(.75+.25*np.sin(2*np.pi*3.1*t)),min(.3,d*.3),min(.5,d*.4))
def deess(v,lim=-10):        # zu scharfe S-Laute je Zeile auf lim dB unter die Stimme druecken
    v=v.copy(); hp=butter(4,5000,btype='high',fs=SR,output='sos'); bp=butter(3,[900,4000],btype='band',fs=SR,output='sos'); rms=lambda x,n: np.sqrt(np.convolve((x**2).mean(1),np.ones(n)/n,'same'))+1e-7
    for l in T_['lines']:
        q=slice(max(0,int((l['t0']-.05)*SR)),min(len(v),int((l['t1']+.1)*SR))); x=v[q]; h=sosfiltfilt(hp,x,axis=0); g=np.minimum(1,rms(sosfiltfilt(bp,x,axis=0),480).max()*10**(lim/20)/rms(h,240)); g=np.convolve(np.pad(g,240,mode='edge'),np.ones(481)/481,'valid'); v[q]=x-h*(1-g)[:,None]
    return v
# ---------- Neue Klaenge fuer Weihnachten ----------
def schelle(d=.22):             # ein Schlag Schlittenglocken
    t=T(d); o=np.zeros(len(t))
    for _ in range(11): f=3600+rs.random()*6400; o+=np.sin(2*np.pi*f*t+rs.random()*6)*np.exp(-t/(.02+.05*rs.random()))*(.4+.6*rs.random())
    return fade(o*.15+.22*filt(noise(d),'high',6500)*np.exp(-t/.02),.001,.03)
def jingle(d,rate=6.2,acc=.5):
    o=np.zeros(int((d+.3)*SR))
    for i in range(int(d*rate)): x=schelle()*(1 if i%2==0 else acc)*(.8+.3*rs.random()); a=int((i/rate+rs.random()*.008)*SR); o[a:a+len(x)]+=x[:len(o)-a]
    return o
def turm(m=62,d=4.0,k=.5): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t/(q*d/4)) for r,a,q,p in ((.5,.5,2.2,0),(1,.8,1.5,1),(1.25,.4,1.1,2),(1.5,.35,.8,.5),(2,.9,.9,1.5),(2.52,.3,.5,.3),(3.01,.35,.4,2.2),(4.03,.25,.25,1.1),(5.3,.15,.14,.7)))*.4+k*filt(noise(d),'band',[1500,6000])*np.exp(-t/.008),.0008,.3)
def feuer(d):
    t=T(d); o=filt(noise(d),'low',240)*.22*(.7+.3*np.sin(2*np.pi*1.7*t))
    for _ in range(int(d*10)): a=int(rs.random()*(d-.06)*SR); y=filt(noise(.05),'band',[900+rs.random()*1500,8000])*np.exp(-T(.05)/(.002+.005*rs.random()))*rs.random()**2; o[a:a+len(y)]+=y
    return fade(o,.2,.3)
def snore(d=1.0,f=72,pf=0.):    # rasselnd ein, leise pfeifend aus
    t=T(d); u=t/d; saw=2*((np.cumsum(f*(1+.12*np.sin(2*np.pi*3*t)+.25*u))/SR)%1)-1; p=np.maximum(0,saw)**3; ein=filt((p*1.3+.5*noise(d)*p),'band',[190,1900])*np.where(u<.52,np.sin(np.pi*np.minimum(1,u/.52))**.8,0)
    q=np.clip((u-.6)/.4,0,1); return fade(ein*1.5+filt(noise(d),'band',[900,3600])*np.sin(np.pi*q)*.14+pf*swp(1650-650*q)*np.sin(np.pi*q)*.22,.01,.04)
def baa(f=430,d=.42): t=T(d); u=t/d; saw=2*((np.cumsum(f*(1+.06*np.sin(2*np.pi*11*t))*(1.08-.12*u))/SR)%1)-1; return fade((filt(saw,'band',[650,1500])*1.1+filt(saw,'band',[2100,3200])*.5)*(.65+.35*np.sin(2*np.pi*11*t+1.2))*np.minimum(1,u*14)*(1-u)**.5,.005,.04)
def sniff(d=.2): t=T(d); u=t/d; return fade(filt(noise(d),'band',[900,5200])*u**1.4*(1-.2*np.sin(2*np.pi*28*t))*.5,.01,.015)
def schnee(d=.14): t=T(d); return fade(filt(noise(d),'band',[1400,7500])*np.sin(np.pi*t/d)**.6*(.35+.65*np.abs(np.sin(2*np.pi*(38+20*rs.random())*t+rs.random()*6)))*.55+.4*swp(150*np.exp(-t/.02)+60)*np.exp(-t/.03),.002,.02)
def gulp(): t=T(.2); return fade(swp(260+420*np.clip((t-.05)/.1,0,1)**2)*np.sin(np.pi*np.minimum(1,t/.19))**.7*.6,.004,.02)
def piep(): t=T(.09); return fade(np.sign(np.sin(2*np.pi*2050*t))*.25+np.sin(2*np.pi*2050*t)*.4,.002,.01)
def tuch(d=.4): t=T(d); return fade(filt(noise(d),'band',[350,3400])*np.sin(np.pi*t/d)**1.5*(.7+.3*np.sin(2*np.pi*13*t))*.6,.02,.05)
def gleit(d): t=T(d); return fade(filt(noise(d),'band',[700,3800])*(.7+.3*np.sin(2*np.pi*2.3*t))*.5,.15,.25)
CR=np.load('crowd.npz'); CK=[resample_poly(CR[k].astype(float),2,1) for k in CR.files]
X,D,A=Bus(),Bus(),Bus()   # X: trocken, D: mit Raum, A: Umgebung
def jubel(q,n=24,spread=.45,g=.1,hi=1.):   # die Stadt jubelt
    for _ in range(n): x=CK[rs.integers(len(CK))]; k=(.9+.24*rs.random())*hi; x=np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x); D.add(q+rs.random()**1.4*spread,fade(x,.005,.05),g*(.35+.65*rs.random()),rs.random()*1.7-.85)
s=lambda i: SH[i]
# ---------- Umgebung: Wind draussen, Kaminfeuer drinnen ----------
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                    # Huellkurve: 1 in den Abschnitten (a,b,staerke)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((0,s('1.6'),1),(s('3.3'),s('4.7'),.55),(s('7'),s('9'),.8),(s('13.4'),s('14'),1.1),(s('16.2'),s('17'),.9),(s('21.4'),s('21.9'),.6),(s('22'),s('22.9'),1.2),(s('27'),s('28.7'),.9),(s('29'),s('30.1'),.9),(s('30.1'),s('33'),.3),(s('33'),s('34.9'),.5),(s('34.9'),s('35.8'),.25),(s('35.8'),END,.7))
A.b+=st(170,700)*(wn*(.6+.4*np.sin(2*np.pi*.23*t+1)*np.sin(2*np.pi*.41*t))*.05)[:,None]+st(900,2600)*(wn*(.5+.5*np.sin(2*np.pi*.31*t)*np.sin(2*np.pi*.17*t+2))*.006)[:,None]
A.add(s('4.7'),feuer(s('6')-s('4.7')),.13)
[X.add(q,clock(),.09,.3) for q in np.arange(s('17')+.55,s('21.4')-.1,.5)]; [X.add(q,clock(),.09,.3) for q in np.arange(s('24')+.1,s('25')+.6,.5)]
# ---------- Uebergaenge ----------
no=('1','3','3b.5','8.5','9','11b','11b.2','11b.5','12','15.4','15.5','15.6','16','17.2','17.5','18','18.4','19','20','20b','21','21.4','21.9','22','22.6','22.9','23','23.4','23.9','24','24.4','25','26','26.4','26.8','27.4','28','28.5','28.7','28.10','29','29.3','30','30.1','31','31.5','32','32b','34.3','35.8')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.12,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
aus=lambda t,i,g=.17,pan=0: X.add(t,pop(760-45*i,360-22*i,.07),g,pan)     # Fenster geht aus
# 1-3: Die Regel
X.add(0,whoosh(.5,False),.2); D.add(.02,bell(50,2.6),.26); [aus(.42+i*.15,i,.17,(-1)**i*.4) for i in range(6)]
X.add(2.29,boing(),.16); X.add(2.58,suck(.36),.32); X.add(2.95,poof(),.6); X.add(2.96,pop(300,900,.12),.46); D.add(3.0,shimmer(.5,86),.1); X.add(3.37,thud(.22,95),.3); X.add(3.38,boing(),.14)
[X.add(q,tick(1700+(i%2)*450),.17) for i,q in enumerate(np.arange(4.0,5.25,.085))]; D.add(5.27,ting(93),.14)
X.add(5.45,poof(),.46); X.add(5.46,pop(340,1000,.1),.36); D.add(5.5,shimmer(.4,86),.09); X.add(6.3,poof(),.42); X.add(6.31,pop(320,940,.1),.3); X.add(6.42,page(.3),.24,-.3); X.add(6.95,page(.34),.24,.3)
[pp(q,m,.25,p) for q,m,p in ((7.67,0,-.5),(7.92,4,0),(8.17,7,.5))]; t_=T(.36); X.add(8.42,fade(filt(noise(.36),'band',[2400,7800])*np.sin(np.pi*t_/.36)**.7,.03,.06),.1)
# 4: Alle ins Bett
[X.add(10.04+i*.143,step(98+14*(i%3)),.17,(i%5-2)*.3) for i in range(12)]; [aus(11.5+i*.08,i+2,.15,(i-1)*.4) for i in range(3)]; X.add(11.86,snore(1.1,56),.26); X.add(12.98,snore(1.0,56),.2)
# 5-7: Papa
[X.add(q,scrib(.22),.24,.1) for q in (16.25,16.65,16.86,17.71)]; X.add(17.76,suck(.34),.26); X.add(18.09,poof(),.5); X.add(18.1,pop(300,900,.12),.36); X.add(18.4,thud(.12,190),.3); X.add(18.41,tick(1500),.2)
[X.add(18.46+i*.105,step(150),.15,-.4+.08*i) for i in range(6)]; X.add(19.08,boing(),.15); D.add(w('6',6)-.02,ting(91),.12); D.add(w('6',6),shimmer(.5,86),.1); D.add(w('6',10),thud(.5,44),.3); D.add(w('7',7),thud(.4,46),.16)
# 8-9: Das Seltsame
X.add(s('8')+.06,page(.32),.18); [(X.add(q,tick(1300),.26),X.add(q+.01,pop(420,900,.08),.24),D.add(q+.03,ting(88+3*i),.1)) for i,q in enumerate((25.76,26.34))]; jubel(26.42,7,.3,.045); X.add(27.16,rever(.44),.24); D.add(w('9',1),impact(1.3,42,.12),.42); X.add(27.82,pop(380,1200,.09),.24); D.add(27.84,ting(98),.12)
# 10-12: Lily kann nicht schlafen
[X.add(q,piep(),.13) for q in (30.62,30.74,35.36,35.48)]; [X.add(31.75+i*.31,boing(),.15,-.3) for i in range(4)]; X.add(33.02,gulp(),.34); X.add(33.2,gulp(),.24); X.add(33.36,filt(noise(.1),'band',[500,3200])*np.exp(-T(.1)/.03),.26); X.add(33.47,page(.28),.3); X.add(33.86,snore(.34,95),.2)
[X.add(q,baa(f),.2,p) for q,f,p in ((34.02,430,-.5),(34.52,520,.1),(35.02,400,.5))]; X.add(36.14,snore(1.1,94,.6),.22); X.add(37.28,snore(1.0,94,.6),.36)
# 13-14: Alle Fenster dunkel, nur unseres nicht
X.add(38.0,thud(.22,95),.26); X.add(38.02,boing(),.1); [aus(39.0+i*.135,i,.16,(-1)**i*.45) for i in range(8)]; X.add(40.42,whoosh(.42,True),.3); D.add(w('13',11),impact(1.2,44,.1),.36); D.add(w('13',11),bell(57,2.0),.14); [X.add(q,heart(),.42) for q in (42.1,42.95)]; D.add(w('14',5),thud(.5,48),.34)
# 15-16: Schlaf! ... Rumms
X.add(43.88,whoosh(.28,True),.16); X.add(44.16,thud(.25,85),.36); X.add(44.1,stroh(.4),.24); [(X.add(q-.05,whoosh(.18,True),.2),X.add(q,pop(260+60*i,520+120*i,.09),.26)) for i,q in enumerate((44.6,44.9,45.16))]
D.add(46.0,impact(1.6,38,.45),.66); X.add(46.0,thud(.4,55),.6); X.add(46.1,crack(6,.3),.22); X.add(46.16,filt(noise(.5),'band',[1800,8000])*np.exp(-T(.5)/.16),.07); D.add(46.22,jingle(.34,7),.1)
D.add(47.1,jingle(1.2,7.5),.2); X.add(47.54,thud(.3,70),.5); X.add(47.55,schnee(.3),.4); [X.add(47.62+i*.11,step(130),.24,.4) for i in range(4)]
# 17-18: Stiefel, Mantel, Bart
X.add(48.93,filt(noise(.14),'band',[500,3000])*np.linspace(.2,1,int(.14*SR)),.14); D.add(49.07,impact(.8,46,.4),.5); X.add(49.07,thud(.3,62),.6); X.add(49.1,poof(),.2); X.add(49.5,tuch(.36),.24); D.add(49.86,schelle(),.12); X.add(50.42,tuch(.3),.16); D.add(w('18',0),bell(55,2.4),.1)
X.add(53.86,sniff(.24),.3); [D.add(q,ting(m,.9),.06) for q,m in ((53.3,86),(53.95,83),(54.9,81))]; X.add(55.62,sniff(.2),.22)
# 20-21: Papa
X.add(56.0,heart(),.34); X.add(57.27,slide(230,520,.24),.14); X.add(57.58,pop(260,560,.12),.24); X.add(58.02,tuch(.3),.16); [(X.add(q,poof(),.28),X.add(q+.01,pop(300,860,.1),.24)) for q in (59.16,59.57,60.11)]; X.add(60.84,tuch(.4),.24)
# 22-23: Jedes Jahr
X.add(63.95,tuch(.4),.12); X.add(65.95,tuch(.36),.2); X.add(67.1,tuch(.3),.14); X.add(68.78,page(.3),.24); X.add(69.34,stroh(.42),.34); X.add(70.56,stroh(.42),.34); X.add(71.26,tick(1100),.3); X.add(71.27,thud(.08,200),.14)
# 25-26: Nein!
D.add(w('25'),thud(.5,42),.42); [X.add(q,clock(),.32) for q in np.arange(s('26')+.03,79.4,.4545)]; X.add(79.95,pop(420,1300,.1),.3); D.add(79.97,ting(96),.2); D.add(80.29,ting(100),.12)
# 27: Los!
X.add(81.52,whoosh(.32,True),.3); [X.add(q,schnee(),.26,(-1)**k*.2) for k,q in enumerate(np.arange(81.68,84.5,.152)) if not 82.75<q<82.98]; X.add(82.6,whoosh(.24,True),.24); X.add(82.8,poof(),.34); X.add(82.8,thud(.3,75),.4); X.add(82.82,schnee(.4),.26); X.add(82.9,filt(noise(.4),'band',[1500,7000])*np.exp(-T(.4)/.12),.06); X.add(83.5,creak(.4),.1)
# 28: Die Glocke
for q,g in ((84.77,.3),(85.39,.3),(86.0,.27),(86.6,.24),(87.5,.85),(88.04,.34),(88.62,.1),(89.72,.6)): D.add(q,turm(62,4.2),g); X.add(q,turm(62,1.4,.8),g*.4)
X.add(84.9,creak(.34),.08); X.add(86.38,thud(.3,70),.44); X.add(86.4,stroh(.3),.2); X.add(86.7,boing(),.13); X.add(86.96,thud(.18,120),.24)
# 29: Fenster fuer Fenster
D.add(88.17,ting(86),.22); X.add(88.17,tick(1500),.24); [(D.add(88.86+i*.03,ting(86+[0,3,5,7,10,12,15][i],.5),.08,(i-3)*.25)) for i in range(7)]; D.add(89.08,rain(.55,46,86),.6); X.add(89.02,whoosh(.55,True),.24); D.add(89.1,glow(1.0,74),.2)
# 30: Mitternacht
D.add(90.27,turm(50,5.0,.4),.5); D.add(90.27,impact(1.2,40,.08),.28); jubel(90.66,26,.5,.075); jubel(91.62,10,.3,.05); X.add(92.42,boing(),.12); jubel(92.72,30,.55,.13); D.add(92.5,shimmer(.8,86),.14)
# 31: Der Mantel faellt
D.add(93.58,glow(1.1,74),.2); X.add(94.42,tuch(.44),.34); X.add(94.88,poof(),.3); X.add(94.9,thud(.22,85),.26); D.add(94.92,schelle(.3),.2); D.add(95.2,shimmer(1.0,86),.12)
# 32: Daddy
[X.add(97.16+i*.12,schnee(.12),.2,.5-.12*i) for i in range(4)]; X.add(97.62,thud(.22,90),.3); X.add(97.62,tuch(.3),.24); D.add(97.64,shimmer(1.1,89),.16); D.add(97.64,bell(79,2.2),.14); X.add(98.32,thud(.2,95),.24); X.add(98.34,tuch(.26),.18)
# 33-34: Schlitten und Geschenke
X.add(99.0,gleit(2.6),.12); D.add(99.0,jingle(2.5,5.6),.13); X.add(101.74,pop(380,820,.09),.24); [X.add(102.47+i*.14,schnee(),.16,-.4+.2*i) for i in range(3)]; D.add(102.86,jingle(1.4,7.6),.22); X.add(102.86,whoosh(1.1,True,300,5200),.18); jubel(104.12,20,.4,.075); [X.add(104.18+i*.05,pop(400*2**(m/12),900*2**(m/12),.09),.16,(i-1)*.4) for i,m in enumerate((0,4,7))]
# 35: Und du?
pp(108.32,5,.32); D.add(108.34,ting(93),.16); D.add(108.2,jingle(2.7,5.4)*np.interp(np.arange(int(3.0*SR))/SR,[0,1.2,3.0],[.4,1,.25]),.13); D.add(109.1,shimmer(1.4,86),.07)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.5*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
