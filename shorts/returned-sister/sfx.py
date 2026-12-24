# Geraeusche fuer das Schwester-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(31); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
w=lambda i,k=0: L[i]['words'][k][1]
T=lambda d: np.arange(int(d*SR))/SR
filt=lambda x,k,f,o=2: sosfilt(butter(o,f,btype=k,fs=SR,output='sos'),x)
noise=lambda d: rs.standard_normal(int(d*SR))
nt=lambda m: 440*2**((m-69)/12)
def fade(x,a=.003,r=.01): x=x.copy(); A=min(len(x)//2,max(1,int(a*SR))); R=min(len(x)//2,max(1,int(r*SR))); x[:A]*=np.linspace(0,1,A); x[-R:]*=np.linspace(1,0,R); return x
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
CR=np.load('../last-awake/crowd.npz'); CK=[resample_poly(CR[k].astype(float),2,1) for k in CR.files]
X,D,A=Bus(),Bus(),Bus()   # X: trocken, D: mit Raum, A: Umgebung
def jubel(q,n=24,spread=.45,g=.1,hi=1.):   # die Stadt jubelt
    for _ in range(n): x=CK[rs.integers(len(CK))]; k=(.9+.24*rs.random())*hi; x=np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x); D.add(q+rs.random()**1.4*spread,fade(x,.005,.05),g*(.35+.65*rs.random()),rs.random()*1.7-.85)
s=lambda i: SH[i]
def riser_(d=1.0,f0=180,f1=900): t=T(d); u=t/d; return fade((swp(f0*(f1/f0)**u)*.25+filt(noise(d),'band',[900,6500])*.5)*u**2.2,.02,.012)
def munch_(k=3):
    o=np.zeros(int((k*.17+.1)*SR))
    for i in range(k): a=int(i*.17*SR); y=(filt(noise(.09),'band',[450,2400])*np.exp(-T(.09)/.022)+.4*swp(190*np.exp(-T(.09)/.03)+70)*np.exp(-T(.09)/.02)); o[a:a+len(y)]+=y*(.8+.3*rs.random())
    return fade(o,.002,.02)
def drain_(d=.9): t=T(d); u=t/d; return fade((swp(1500*(.13**u)+20*np.sin(2*np.pi*9*t))*.4+filt(noise(d),'band',[400,2600])*.18)*(1-u)**.7*np.minimum(1,u*12),.01,.08)
# ---------- Neue Klaenge fuer dieses Short ----------
def pfiff(d=.5,f=2700,rate=36):            # Trillerpfeife mit Kugel
    t=T(d); k=np.sin(2*np.pi*rate*t+3*np.sin(2*np.pi*2.1*t)); y=swp(f*(1+.018*k)*(1+.03*np.minimum(1,t/.05)))+.55*swp(f*1.07*(1+.02*k))+.12*swp(f*2.02*(1+.018*k)); return fade((y*(.5+.5*np.clip(.5+.8*k,0,1))+filt(noise(d),'band',[2200,7000])*.16)*np.minimum(1,t/.02)*.34,.004,.05)
def honk(f=430,d=.3):                      # Gans
    t=T(d); u=t/d; g=f*np.where(u<.3,1+.5*u/.3,1.62-.3*(u-.3)/.7)*(1+.02*np.sin(2*np.pi*47*t)); saw=2*((np.cumsum(g)/SR)%1)-1; sub=np.sign(np.sin(np.pi*np.cumsum(g)/SR*1.0)); y=saw*(1+.35*sub)+.12*noise(d); return fade((filt(y,'band',[750,1500])*1.3+filt(y,'band',[2300,3500])*.75+filt(y,'band',[300,650])*.35)*np.minimum(1,u*16)*(1-u**3)*.8,.003,.04)
def eis(d=.6,k=9,tief=1.):                 # Eis reisst: scharfer Knall, singender Ton nach unten, Knistern
    t=T(d); o=swp(170+5200*np.exp(-t/.028))*np.exp(-t/.085)*.7+filt(noise(d),'high',2500)*np.exp(-t/.007)*.9+swp(70+160*np.exp(-t/.03))*np.exp(-t/.09)*.6*tief
    for i in range(k): a=int((.02+(d-.08)*rs.random()**1.6)*SR); y=filt(noise(.04),'band',[1300+rs.random()*1800,8500])*np.exp(-T(.04)/(.002+.006*rs.random()))*(.15+.6*rs.random()); m=min(len(y),len(o)-a); o[a:a+m]+=y[:m]
    return fade(o,.0005,.05)
def knister(d,rate=26):                    # leises Knistern im Eis
    o=np.zeros(int(d*SR))
    for i in range(int(d*rate)): a=int(rs.random()*(d-.05)*SR); y=filt(noise(.03),'band',[1500+rs.random()*2500,9000])*np.exp(-T(.03)/(.0015+.004*rs.random()))*rs.random()**1.7; o[a:a+len(y)]+=y
    return fade(o,.02,.05)
def bruch(d=1.5):                          # Eis bricht: Wumms, Splitter, Wasser
    t=T(d); o=impact(d,38,.5)*.8; n=len(o)
    for q in (0,.05,.12,.2,.33): x=eis(.5,12); a=int(q*SR); m=min(len(x),n-a); o[a:a+m]+=x[:m]*(.9-q)
    for i in range(22): x=ting(90+[0,3,5,7,10,12,15][rs.integers(0,7)],.4); a=int((.06+rs.random()**1.5*.7)*SR); m=min(len(x),n-a); o[a:a+m]+=x[:m]*.12*rs.random()
    return fade(o+filt(noise(d),'band',[250,2600])*np.interp(t,[0,.12,.3,d],[0,.1,.45,0])*.5,.0005,.2)
def platsch(k=1.):                         # Suppe klatscht auf
    t=T(.2); return fade(filt(noise(.2),'band',[350*k,3200])*np.exp(-t/.03)*.8+swp((300*np.exp(-t/.025)+140+420*np.clip((t-.05)/.08,0,1)**2*(rs.random()+.3))*k)*np.exp(-t/.045)*.6,.001,.03)
def suppe(d,rate=24):                      # Suppenregen
    o=np.zeros(int((d+.3)*SR))
    for i in range(int(d*rate)): x=platsch(.7+rs.random()*1.3); a=int(rs.random()*d*SR); o[a:a+len(x)]+=x*(.12+.5*rs.random()**2)
    return o
def schirm():                              # Regenschirm springt auf
    t=T(.42); o=tuch(.42)*.5+np.where(t>.05,filt(noise(.42),'band',[160,2600])*np.exp(-np.maximum(t-.05,0)/.035)*1.3+np.sin(2*np.pi*95*t)*np.exp(-np.maximum(t-.05,0)/.05)*.8,0); x=tick(3200); o[:len(x)]+=x*.6; return fade(o,.001,.05)
def metall(f=900,d=.5): t=T(d); return fade(sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t/q) for r,a,q in ((1,.6,.16),(1.58,.5,.12),(2.41,.45,.1),(3.33,.35,.07),(4.7,.25,.05),(6.1,.18,.03)))*.5+filt(noise(d),'high',3500)*np.exp(-t/.004)*.6,.0005,.05)
def funken(d=.3): 
    o=np.zeros(int((d+.05)*SR))
    for i in range(int(d*110)): a=int(rs.random()**1.7*d*SR); y=filt(noise(.012),'high',4500)*np.exp(-T(.012)/.0018)*rs.random(); o[a:a+len(y)]+=y
    return fade(o,.001,.03)
def wirbel(d,f0=.35):                      # Portal: rauschender Strudel mit singendem Kern
    t=T(d); p=.5+.5*np.sin(2*np.pi*1.7*t); x=noise(d); a=filt(x,'band',[260,900]); b=filt(x,'band',[1100,3400]); return fade((a*(1-p)*.7+b*p*.34)*.8+sum(np.sin(2*np.pi*nt(m)*(1+.004*np.sin(2*np.pi*(.7+.2*j)*t))*t)*g for j,(m,g) in enumerate(((57,.16),(64,.12),(71,.09),(76,.05)))),min(.15,d*.3),min(.3,d*.4))
def saug(d=.55): t=T(d); u=t/d; return fade((swp(300*(5.5**(u**1.3)))*.3*(.7+.3*np.sin(2*np.pi*(9+22*u)*t))+filt(noise(d),'band',[600,6000])*.42*u)*np.sin(np.pi*np.minimum(1,u*1.0))**.7,.02,.03)   # Paket fliegt ins Portal
def zapp(): t=T(.5); return fade((swp(1900*np.exp(-t/.07)+240)*np.exp(-t/.09)*.5+filt(noise(.5),'band',[900,7000])*np.exp(-t/.06)*.35+np.sin(2*np.pi*nt(76)*t)*np.exp(-t/.16)*.2+np.sin(2*np.pi*nt(83)*t)*np.exp(-t/.13)*.14),.002,.08)
def kreide(d=.16): t=T(d); return fade(filt(noise(d),'band',[1800,5600])*(.55+.45*np.sin(2*np.pi*62*t+rs.random()*6))*np.sin(np.pi*t/d)**.4*.45+tick(2000)[:1].sum()*0,.004,.02)+np.pad(tick(1500)*.35,(0,max(0,int(d*SR)-int(.05*SR))))[:int(d*SR)]
def patsch(): t=T(.09); return fade(filt(noise(.09),'band',[500,3800])*np.exp(-t/.014)*.8+swp(330*np.exp(-t/.02)+120)*np.exp(-t/.02)*.5,.001,.015)   # Gaensefuss
def flapp(d=.13): t=T(d); return fade(filt(noise(d),'band',[250,1900])*np.sin(np.pi*t/d)**1.5*.8,.01,.03)
def sprung(f=95): t=T(.3); return fade(swp(f*(1+1.6*np.exp(-t/.05)))*np.exp(-t/.07)*.8,.002,.05)

def bird():
    o=np.zeros(int(.9*SR)); p=0; b=2600+rs.random()*1600
    for _ in range(rs.integers(2,6)):
        d=.05+rs.random()*.07; t=T(d); f=b*(1+.22*np.sin(2*np.pi*(6+rs.random()*8)*t+rs.random()*6)+(rs.random()-.4)*.5*t/d); y=swp(f)*np.sin(np.pi*t/d)**1.3; i=int(p*SR)
        if i+len(y)>len(o): break
        o[i:i+len(y)]+=y; p+=d+.03+rs.random()*.06
    return o*.5
def coin(): t=T(.8); return fade(sum(np.where(t>=o,(np.sin(2*np.pi*f*(t-o))+.5*np.sin(2*np.pi*f*2.41*(t-o)))*np.exp(-np.maximum(t-o,0)/.12),0) for o,f in ((0,2093),(.07,2637),(.12,3136)))*.28+.35*filt(noise(.8),'high',5000)*np.exp(-t/.03),.001,.05)
def peep(f=2500,d=.13): t=T(d); u=t/d; y=swp(f*(1+.42*np.sin(np.pi*u*.8)))*np.sin(np.pi*u)**.8; return fade((y+.25*y**3)*.5,.004,.02)
def shut(): t=T(.16); c=lambda o,g: np.where(t>=o,np.exp(-np.maximum(t-o,0)/.006)*g,0); return fade(filt(noise(.16),'band',[1300,8000])*(c(0,1)+c(.07,.8))*.9,.0005)
# ---------- Neue Klaenge fuer dieses Short ----------
def wuff(f=430,d=.15): t=T(d); u=t/d; g=f*(1.25-.7*u); saw=2*((np.cumsum(g)/SR)%1)-1; y=np.tanh(2*(saw+.35*noise(d))); return fade((filt(y,'band',[420,1100])*1.2+filt(y,'band',[1500,2600])*.45)*np.minimum(1,u*14)*np.exp(-t/.055)*1.1,.002,.03)
def winsel(f=1150,d=.34): t=T(d); u=t/d; y=swp(f*(1-.34*u+.05*np.sin(2*np.pi*7*t))); return fade((y+.22*swp(f*2.02*(1-.34*u)))*np.sin(np.pi*u)**.8*.42,.02,.05)
def knurr(d=.6,f=74): t=T(d); saw=2*((np.cumsum(f*(1+.05*np.sin(2*np.pi*3*t)))/SR)%1)-1; return fade(filt(np.tanh(3*saw*(.55+.45*np.sin(2*np.pi*27*t))),'band',[160,1300])*np.sin(np.pi*np.minimum(1,t/d))**.5*.5,.04,.08)
def kratz(d=.42): t=T(d); u=t/d; v=np.sin(2*np.pi*(2.1*u+.55*u*u))*(1-.5*u); return fade((filt(noise(d),'band',[900,5200])*np.abs(v)**.7*.8+swp(500+900*np.abs(v))*np.abs(v)*.35)*(1-u)**.4,.002,.03)   # Plattenspieler-Kratzer
def aaah(d=.9,f=590): t=T(d); g=f*(1+.045*np.sin(2*np.pi*7.5*t)+.12*np.minimum(1,t/.12)); saw=2*((np.cumsum(g)/SR)%1)-1; return fade((filt(saw,'band',[720,1150])*1.1+filt(saw,'band',[1250,1750])*.7+filt(saw,'band',[2700,3500])*.25+swp(g)*.2)*(.85+.15*np.sin(2*np.pi*11*t))*.6,.03,.08)   # Schrei
def quietsch(d=.1,f=980): t=T(d); return fade(swp(f*(1+.4*np.sin(np.pi*t/d)))*np.sin(np.pi*t/d)**.7*.35,.005,.015)
def grille(d=.6): t=T(d); return fade(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*33*t)>.1)*(np.sin(2*np.pi*3.4*t+.2)>-.1)*.3,.02,.05)
def blub(f=240): t=T(.14); return fade(swp(f+260*(t/.14)**2)*np.sin(np.pi*t/.14)**.7*.6,.004,.02)
def runter(d=.26,f0=1150,f1=240): t=T(d); return fade((swp(f0*(f1/f0)**(t/d))+.25*swp(2*f0*(f1/f0)**(t/d)))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.45*.4,.008,.03)   # Lotusfloete nach unten
def hoch(d=.3,f0=420,f1=1500): t=T(d); return fade((swp(f0*(f1/f0)**((t/d)**.8))+.25*swp(2*f0*(f1/f0)**((t/d)**.8)))*np.sin(np.pi*np.minimum(1,t/d*1.02))**.45*.4,.008,.03)
# ---------- Neue Klaenge fuer dieses Short ----------
def muh(d=.5,f=138): t=T(d); u=t/d; g=f*(.86+.3*np.sin(np.pi*np.minimum(1,u*1.15))**.7); saw=2*((np.cumsum(g)/SR)%1)-1; o=np.clip(np.sin(np.pi*u)*1.3,0,1); return fade((filt(saw,'band',[180,420])*1.1+filt(saw,'band',[480,900])*o*.9+filt(saw,'band',[1700,2500])*o*.18)*np.minimum(1,u*9)*(1-u**4),.03,.1)
def haha(f=180,k=5,rate=5.4):              # Lachen: kurze Silben, fallend
    o=np.zeros(int((k/rate+.2)*SR))
    for i in range(k):
        d=.13; t=T(d); u=t/d; g=f*(1.18-.05*i)*(1.12-.3*u); saw=2*((np.cumsum(g)/SR)%1)-1; y=(filt(saw,'band',[600,1000])*1.1+filt(saw,'band',[1150,1600])*.6+filt(saw,'band',[2500,3300])*.22)*np.sin(np.pi*u)**.6+filt(noise(d),'band',[900,4200])*np.exp(-t/.03)*.28; a=int(i/rate*SR); o[a:a+len(y)]+=y*(1-.09*i)
    return fade(o,.003,.03)
def grollen(d,a=.15,r=.2): t=T(d); return fade(np.tanh(2.2*filt(noise(d),'low',95,3)*(.8+.2*np.sin(2*np.pi*3.1*t)))*.9+filt(noise(d),'band',[120,520])*.35*(.6+.4*np.sin(2*np.pi*1.3*t+1))+filt(noise(d),'band',[900,3800])*.06*(.5+.5*np.sin(2*np.pi*7*t)),a,r)
def mahlen(d=.3): t=T(d); return fade(filt(noise(d),'band',[180,1500])*(.45+.55*np.abs(np.sin(2*np.pi*31*t+rs.random()*6)))*np.sin(np.pi*t/d)**.4,.01,.04)   # Stein reibt auf Stein
def vorbei(d=1.4,m=.5,f=150):              # Felsen rauscht vorbei, Ton faellt
    t=T(d); u=t/d; e=np.exp(-((u-m)/.16)**2)+.35*np.exp(-((u-m)/.34)**2); k=1/(1+np.exp((u-m)*16)); y=np.tanh(1.8*(2*((np.cumsum(f*(.62+.5*k))/SR)%1)-1)); return fade((filt(y,'low',700)*.35+filt(noise(d),'band',[90,700])*.9+filt(noise(d),'band',[700,5200])*.45*k+filt(noise(d),'low',80)*1.2)*e,.05,.1)
def hupe(d=.34): t=T(d); return fade(filt(sum(np.tanh(1.5*(2*((f*t)%1)-1)) for f in (233,277,349)),'low',1900)*.22,.015,.05)
def zisch(d=.5): t=T(d); return fade(filt(noise(d),'band',[2200,8000])*np.exp(-t/(d*.4))*.4,.01,.1)
# ---------- Neue Klaenge fuer dieses Short ----------
def grunz(d=.24,f=96): t=T(d); u=t/d; g=f*(1+.95*np.sin(np.pi*u)); saw=2*((np.cumsum(g)/SR)%1)-1; y=filt(np.tanh(3*saw*(.6+.4*np.sin(2*np.pi*41*t))),'band',[380,1250])+filt(noise(d),'band',[700,2600])*.35; return fade(y*np.sin(np.pi*u)**.6*.8,.006,.03)      # Sparschwein
def mega(d=.9,f=640): return fade(filt(np.tanh(4.5*aaah(d,f)),'band',[620,3400])*.5,.02,.06)                       # Schrei durch das Megafon
def dumpf(x): return filt(x,'low',380,3)*2.2                                                                        # wie durch dicke Kopfhoerer
def kasse():                               # Registrierkasse: Taste, Schublade, Glocke
    o=np.zeros(int(1.5*SR)); 
    for a,x,g in ((0,tick(1500),.7),(.05,tick(1100),.6),(.09,mahlen(.16),.5),(.24,thud(.12,150),.5),(.10,bell(100,1.1),.8),(.10,ting(107,.8),.5)): k=int(a*SR); o[k:k+len(x)]+=x*g
    return o
def klirr(m=101): 
    o=np.zeros(int(.6*SR)); 
    for a,x,g in ((0,ting(m,.5),.7),(.004,ting(m+6.4,.4),.4),(0,tick(2400),.6),(0,thud(.08,240),.4),(.05,ting(m+.3,.3),.25)): k=int(a*SR); o[k:k+len(x)]+=x*g
    return o
def regenr(d):                             # echter Regen
    o=filt(noise(d),'band',[900,8500])*.10
    for i in range(int(d*120)): y=filt(noise(.03),'band',[1200+rs.random()*2200,8000])*np.exp(-T(.03)/(.0015+.004*rs.random()))*rs.random()**2; a=int(rs.random()*(d-.04)*SR); o[a:a+len(y)]+=y*.7
    return fade(o,.05,.12)
def rolle(d=.9): t=T(d); u=t/d; return fade(filt(noise(d),'band',[1600,8500])*(.45+.55*np.abs(np.sin(2*np.pi*(9*t+16*t*t/d))))*np.sin(np.pi*u**.7)**.6*.55,.01,.05)
def abzieh(d=.36): t=T(d); u=t/d; return fade(filt(noise(d),'band',[900,3200])*(1-u)*(.4+.6*(np.sin(2*np.pi*74*t)>0))*.8+filt(noise(d),'band',[2500,9000])*u*(.4+.6*(np.sin(2*np.pi*96*t)>0))*.7,.01,.02)
def gicker(f=500,k=4,rate=8.2): return haha(f,k,rate)
def stempel(): return fade(np.pad(thud(.3,74)*1.1,(0,int(.3*SR)))+.6*impact(.6,58,.8),.0005,.05)
def bremse(d=.42): t=T(d); u=t/d; return fade((swp(1250-420*u+60*np.sin(2*np.pi*31*t))*.24+filt(noise(d),'band',[1500,6000])*.34)*(1-u)**.6,.01,.05)
def karton(d=.3): t=T(d); return fade(filt(noise(d),'band',[220,1700])*(.5+.5*np.abs(np.sin(2*np.pi*19*t+rs.random()*6)))*np.sin(np.pi*t/d)**.6*.9,.01,.04)
def tueren(): 
    o=np.zeros(int(1.4*SR)); 
    for a,m,g in ((0,88,.8),(.13,92,.7),(.30,88,.35),(.42,92,.25)): x=ting(m,.9); k=int(a*SR); o[k:k+len(x)]+=x*g
    return o
# Umgebung
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                               # Huellkurve: Staerke g in den Abschnitten (a,b,g)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((0,5.07,.22),(5.07,8.04,.6),(8.04,18.93,.2),(18.93,20.87,.8),(20.87,34.41,.2),(34.41,36.22,.9),(36.22,51.01,.18),(47.65,49.24,.9),(51.01,53.63,1.2),(53.63,57.44,.2),(57.44,59.46,.8),(59.46,79.42,.2),(79.42,81.54,.6),(81.54,END,.22))
A.b+=st(170,800)*(wn*(.6+.4*np.sin(2*np.pi*.33*t+1)*np.sin(2*np.pi*.47*t))*.032)[:,None]
ld=an((0,5.07,1),(8.04,13.15,1),(20.87,29.72,1),(47.65,49.24,1.2),(53.63,57.44,1),(59.46,74.37,1),(74.37,77.54,.6),(77.54,79.42,1))     # Leuchtreklame summt im Laden
A.b+=np.stack([np.sin(2*np.pi*120*t)*.5+np.sin(2*np.pi*240*t+1)*.3+np.sin(2*np.pi*360*t)*.12]*2,1)*(ld*.0035)[:,None]
for a,b,g in ((5.1,8.0,.045),(19.0,20.8,.05),(29.8,31.9,.045),(51.1,52.4,.03),(79.5,81.4,.05)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.7+1.2*rs.random()
# Uebergaenge
no=('1','1c','2b','4','4b','4c','6b','8','9','9b','13','13c','15','15b','15c','16b','16c','16d','17','19','20b','21','22','22b','23b','24','26b','26c','26d','27','27b','28','29','31b','32','34','34b')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.13,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
steps=lambda ts,g,f=140,pan=0,dp=0: [X.add(q,step(f*(1+.06*(k%2))),g,pan+dp*k) for k,q in enumerate(ts)]
ti=lambda q,g=.3,pan=0,hi=1: X.add(q,clock()*(1 if hi else .8),g,pan)
# 1: die Kiste, der Stempel
D.add(0,tueren(),.16,.4); X.add(.02,mahlen(.34),.6,-.2); X.add(.04,karton(.3),.4,-.2); X.add(.36,thud(.2,95),.4); D.add(1.0,gicker(520,4,8.4),.09); X.add(1.62,whoosh(.15,True),.3)
X.add(1.76,stempel(),.72); D.add(1.76,impact(.8,52,.5),.24); X.add(1.78,karton(.2),.3); X.add(2.06,suck(.2),.12)
# 2: Kassenzettel
X.add(2.40,tuch(.16),.14,.3); X.add(4.0,page(.3),.5,-.2); X.add(4.10,whoosh(.22,True),.3,-.2); D.add(4.30,ting(98,.9),.17,-.2); D.add(4.38,shimmer(.4,88),.12,-.2)
# 3: Schlange vor dem Laden
D.add(5.02,tueren(),.10,.3); X.add(5.42,honk(440,.24),.13,-.6); X.add(6.05,honk(470,.2),.09,-.6); steps(np.arange(5.1,6.4,.21),.06,170,-.3,.08); D.add(7.70,ting(91,.8),.12); D.add(7.78,ting(98,.9),.13); X.add(7.68,zapp(),.07,.2)
# 4: Peruecke, Regen, Montag
D.add(8.03,tueren(),.09,.6); X.add(8.42,suck(.18),.36,-.4); pp(8.60,5,.3,-.2); X.add(8.68,poof(.3),.34); X.add(8.70,kreide(.1),.0)
D.add(9.50,tueren(),.09,.6); X.add(9.50,regenr(1.36),.62,-.3); X.add(9.52,grollen(.6,.02,.2),.10); X.add(9.88,whoosh(.4,True,300,4000),.2,.2); X.add(10.26,platsch(1.),.5,.5); X.add(10.34,suppe(.4,30),.22,.5); X.add(10.45,filt(noise(.05),'band',[400,4000])*np.exp(-T(.05)/.01),.3,.5)
D.add(10.80,tueren(),.09,.6); X.add(11.46,whoosh(.22,True),.3); X.add(11.69,impact(.9,46,.6),.62); X.add(11.69,patsch(),.6); D.add(11.73,ting(103,.5),.12,.4); D.add(11.86,ting(103,.4),.07,.4)
X.add(12.28,mahlen(.32),.42); X.add(12.58,thud(.2,80),.44); X.add(12.60,karton(.2),.2); X.add(12.86,creak(.24),.08)
# 5: laut!
X.add(13.99,sniff(.12)[::-1],.2,.4); X.add(14.09,mega(.66,640),.15,.4); X.add(14.70,mega(.78,690),.42,.3); D.add(14.70,mega(.74,690),.12,.3); [X.add(14.12+i*.05,tick(1500+120*(i%5)),.09,-.7+.05*i) for i in range(28)]; X.add(14.1,page(.3),.3,-.6); X.add(14.62,thud(.18,90),.3,-.7); X.add(15.48,hoch(.1,900,600),.0)
# 6: Keks und Schuh
X.add(16.90,munch_(4),.5,.2); X.add(17.16,gulp(),.24,.2); pp(16.86,-4,.1,-.4)
[X.add(17.40+i*.115,scrib(.12),.42,-.05+.03*i) for i in range(9)]; X.add(18.44,quietsch(.1,1500),.12,.2); D.add(18.50,ting(98,.7),.12); D.add(18.58,ting(103,.8),.12); X.add(18.62,gicker(500,3,8.6),.16,.4)
# 7: ab in die Kiste
steps(np.arange(18.98,20.8,.142),.26,150,-.4,.045); X.add(18.95,hoch(.34,500,1300),.10,.2); [X.add(19.05+i*.42,karton(.16),.24,-.1+.12*i) for i in range(4)]; X.add(20.26,gicker(520,4,8.6),.22,.3)
# 8: zu laut
X.add(20.86,thud(.14,110),.2); X.add(22.58,scrib(.16),.34,.3); X.add(22.74,tick(2100),.2,.3); X.add(22.80,sniff(.10)[::-1],.2,.2)
X.add(22.88,mega(.70,660),.14,.3); X.add(23.60,mega(.74,720),.40,.3); D.add(23.60,mega(.72,720),.12,.3); [X.add(22.9+i*.048,ting(104+(i*5)%7,.12),.035,.8*(-1)**i) for i in range(29)]
# 9: vier Dollar
X.add(24.44,tick(1500),.2); X.add(24.50,mahlen(.18),.26); [X.add(24.92+i*.17,patsch(),.26,-.4+.26*i) for i in range(4)]; [X.add(24.86+i*.17,flapp(.08),.2,-.4+.26*i) for i in range(4)]; X.add(25.46,kasse(),.40); D.add(25.56,ting(103,.9),.1); D.add(25.96,shimmer(.4,88),.10)
# 10-11: Tschuess
X.add(26.76,suck(.16),.14,.5); X.add(27.50,grunz(.22),.30,.5); X.add(27.70,grunz(.14,120),.18,.5); D.add(27.45,ting(100,.8),.16,-.2); X.add(28.12,honk(430,.2),.07,.5); X.add(29.12,honk(450,.34),.34,.5); D.add(29.12,honk(450,.34),.10,.5); X.add(29.40,gicker(510,3,8.8),.14,-.3); X.add(29.36,flapp(.1),.2,.5)
# 12: Ruhe
[pp(29.86+i*.5,7-2*i,.08,-.3+.2*i) for i in range(4)]; X.add(31.22,fade(filt(noise(.7),'band',[500,2200])*np.sin(np.pi*T(.7)/.7)**1.4*.3,.05,.1),.34,-.2); X.add(31.24,tuch(.3),.14,-.2)
# 13: zu ruhig
[(D.add(32.02+i*.5,clock()*.9,.20 if i%2 else .24,.5)) for i in range(4)]; X.add(33.42,creak(.3),.08,-.2)
X.add(35.56,grille(.6),.34,.6); X.add(34.45,whoosh(1.6,False,180,1500),.18,.2); [X.add(34.5+i*.24,stroh(.12),.14,.7-.22*i) for i in range(7)]; X.add(35.62,sniff(.24),.10,-.2)
# 14-15: drei Teller
[(X.add(36.73+i*.20,klirr(99+2*i),.30,-.5+.5*i)) for i in range(3)]; D.add(38.18,impact(1.1,40,.05),.26); X.add(38.2,heart(),.3); X.add(39.7,klirr(94),.10,.5)
D.add(41.06,ting(86,.9),.07); X.add(41.12,whoosh(.2,False),.14); D.add(41.26,shimmer(.9,84)[::-1],.40); D.add(41.30,rever(.66),.22); D.add(41.94,ting(79,1.2),.12); X.add(41.96,impact(.7,38,.05),.18)
# 16: der lange Kassenzettel
X.add(42.26,rolle(.95),.40); X.add(43.30,page(.24),.3); X.add(43.62,whoosh(.3,True,400,4000),.16); X.add(46.02,rolle(.42),.30); D.add(44.98,impact(.8,42,.1),.16); D.add(47.70,impact(1.2,36,.1),.30)
[X.add(q,zapp(),g,p) for q,g,p in ((47.68,.10,-.3),(48.14,.08,.3),(48.80,.16,0))]; X.add(48.76,heart(),.42); X.add(47.65,glow(1.5,58),.14)
# 17: fuenf Uhr sechsundfuenfzig
[ti(49.26+i*.41,.30,0,i%2) for i in range(3)]; D.add(50.07,impact(1.1,40,.3),.34); D.add(50.12,bell(64,1.2),.12); X.add(50.62,sniff(.2),.44); X.add(50.62,riser_(.42,180,900),.24)
# 18: lauf
steps(np.arange(51.05,51.95,.128),.42,150,0,0); X.add(51.0,wirbel(1.5)*0+whoosh(1.5,True,250,3600),.22); X.add(51.96,sprung(110),.34,-.3); X.add(52.06,honk(470,.22),.24,.2); X.add(52.10,flapp(.1),.2,.2); X.add(52.18,flapp(.1),.2,.2); X.add(52.38,thud(.16,95),.36,.4); steps((52.42,52.54),.36,150,.5)
X.add(52.84,creak(.26),.20,.5); X.add(53.06,klirr(92),.16,.5); X.add(53.16,tick(1200),.26,.5); steps((52.78,52.9,53.0),.34,150,-.6,.1); X.add(53.04,bremse(.46),.34,-.2)
# 19-20: Tresen
X.add(53.62,impact(.6,58,.5),.52); X.add(53.62,patsch(),.62); D.add(53.66,klirr(90),.10,.4); X.add(54.90,klirr(95),.10,.5); X.add(55.24,page(.2),.26,.2); X.add(56.42,tick(1900),.16,.3)
X.add(56.50,kratz(.2),.0); X.add(56.62,heart(),.46); D.add(57.0,ting(76,1.),.08)
# 21: ihr Name
[X.add(q,heart(),g) for q,g in ((57.46,.34),(58.66,.44),(59.1,.36))]; pp(57.80,-6,.16,.4); X.add(57.6,glow(1.6,57),.12); D.add(58.62,rever(.5),.12); D.add(58.72,runter(.5,900,300),.06,.4)
# 22: der Schuh
D.add(60.04,ting(91,1.),.10); D.add(60.66,shimmer(.8,86),.34); D.add(60.66,glow(.8,74),.36); D.add(60.70,ting(98,1.),.18); X.add(61.18,sniff(.2)[::-1],.24)
# 23: LILY
X.add(61.44,sprung(130),.24); X.add(61.90,whoosh(.14,True),.3); D.add(62.00,impact(.9,46,.2),.36); D.add(62.02,shimmer(.8,88),.30); [X.add(q,poof(.3),.28,p) for q,p in ((61.98,-.5),(62.02,.5))]; jubel(62.55,6,.3,.03); X.add(62.58,gicker(540,4,8.8),.24)
# 24-25: tausend Dollar
X.add(63.50,whoosh(.18,True),.2,-.3); X.add(63.62,flapp(.08),.3,-.3); X.add(63.76,klirr(88),.20,-.3); D.add(64.98,ting(104,.8),.13,-.3); X.add(65.16,whoosh(.16,True),.24); [X.add(65.28+i*.11,flapp(.07),.17,-.4) for i in range(9)]; X.add(66.20,thud(.14,90),.16)
X.add(67.98,ting(98,.7),.14,.2); X.add(68.06,ting(98,.6),.08,.2); X.add(68.04,boing(),.10,.2)
# 26: zehn Sekunden
X.add(68.60,page(.2),.18,-.3)
T10=w('26',5)-.04
for k in range(4): ti(T10+k/1.62,.62,0,1); D.add(T10+k/1.62,bell(76,.7),.10); X.add(T10+k/1.62+.31,heart()*.9,.30)
D.add(70.50,shimmer(.6,82)[::-1],.24); [X.add(70.52+i*.2,zapp(),.08,(-1)**i*.4) for i in range(3)]; X.add(71.10,riser_(.84,160,1250),.44); X.add(71.12,mega(.0+.7,520)*0,.0)
# 27: Moment
X.add(71.94,kratz(.32),.40); X.add(72.56,whoosh(.2,True,300,4000),.24); X.add(72.76,thud(.24,84),.52); X.add(72.76,klirr(86),.24); X.add(73.72,grunz(.26),.40,.1)
for i in range(11): D.add(72.80+.10*i+.04*rs.random(),coin(),(.09 if i<8 else .15),rs.random()*1.4-.7)
# 28: Rueckblick
D.add(74.30,rever(.2),.2); D.add(74.38,shimmer(.7,84),.14); X.add(74.50,mahlen(.4),.24,.1); X.add(74.52,karton(.3),.12); X.add(76.50,kasse(),.30); X.add(76.78,gicker(470,5,7.6),.34); D.add(76.80,gicker(470,5,7.6),.08)
# 29: Sprung in die Arme
X.add(77.54,hoch(.3,420,1300),.10); X.add(77.58,whoosh(.4,True),.26); X.add(78.02,thud(.22,86),.40); X.add(78.03,tuch(.22),.4); [X.add(q,poof(.3),.26,p) for q,p in ((78.02,-.5),(78.08,.5))]; D.add(78.06,shimmer(1.,86),.20); D.add(78.76,bell(79,1.6),.22,.3); D.add(79.10,bell(79,1.6),.18,.3); X.add(78.76,gicker(520,4,8.4),.18,.2)
# 30: nach Hause, Milo hoert (fast) nichts
X.add(79.44,dumpf(mega(1.36,620)),.10,.2); X.add(80.88,mega(.56,700),.36,.4); steps(np.arange(79.5,81.5,.24),.12,130,0)
# 31: nachts
[X.add(q,grille(.62),g,p) for q,g,p in ((81.62,.10,.6),(83.78,.16,-.6),(85.90,.10,.6),(88.44,.10,.6),(90.1,.14,-.6))]; [D.add(81.6+i*.5,clock()*.8,.05,.7) for i in range(18) if not 84.4<81.6+i*.5<86.4]
X.add(82.10,kreide(.1),.12,-.2); X.add(82.24,kreide(.1),.10,-.2); X.add(83.76,abzieh(.34),.44,-.2); X.add(84.10,page(.14),.24,-.1)
D.add(84.44,impact(1.4,38,.2),.30); D.add(84.72,impact(1.4,32,.2),.34); X.add(85.88,heart(),.44); X.add(86.28,whoosh(.16,True),.28)
# 34: Lily
X.add(87.40,tick(2400),.34,.5); X.add(87.42,whoosh(.18,False),.22,.4); X.add(87.52,creak(.3),.08,.5); X.add(88.42,creak(.3),.12,.5); X.add(88.84,whoosh(.18,True),.34,.1)
X.add(89.01,patsch(),.85,-.1); X.add(89.01,thud(.14,120),.4,-.1); X.add(89.02,boing(),.26,-.1); D.add(89.05,ting(103,.8),.15); X.add(89.46,gicker(500,5,8.2),.30,.4); D.add(89.46,gicker(500,5,8.2),.07,.4); D.add(90.36,ting(98,.9),.12); D.add(90.46,ting(103,1.),.13)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
# Stille: wenn der Verkaeufer nach dem Namen fragt, und vor dem "Moment!"
m=np.ones(N); tt=np.arange(N)/SR
for a,b,lo in ((56.50,56.60,0.),(71.90,71.935,0.),(85.86,85.88,0.)): m*=np.interp(tt,[a-.02,a,b,b+.008],[1,lo,lo,1])
out*=m[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
