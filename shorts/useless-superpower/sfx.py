# Geraeusche fuer das Superkraft-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(23); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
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
# Umgebung
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                               # Huellkurve: Staerke g in den Abschnitten (a,b,g)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((0,2.76,1.3),(5.24,8.76,.3),(8.76,10.32,1.3),(10.32,11.98,.3),(15.35,28.08,.3),(28.08,32.7,.3),(32.76,34.1,.3),(34.1,38.74,1.),(38.74,41.37,1.4),(41.37,45.95,.8),(45.95,50.1,.5),(50.1,55.98,1.1),(55.98,57.82,.35),(57.82,59.05,1.2),(60.28,61.84,1.2),(66.77,67.86,1.6),(67.86,68.73,.4),(69.38,70.8,.3),(73.32,79.7,.3),(82.74,89.17,.3),(89.19,END,.25))
A.b+=st(170,800)*(wn*(.6+.4*np.sin(2*np.pi*.33*t+1)*np.sin(2*np.pi*.47*t))*.034)[:,None]
gr=an((0,2.76,1.),(34.1,35.13,.5),(35.13,38.74,1.),(39.02,41.37,.9),(41.37,45.95,.35),(45.95,50.1,.25),(50.1,51.57,1.15),(51.57,55.98,.6),(55.98,57.82,.22),(60.28,61.84,.8))
A.b+=(np.tanh(9*st(28,95))*.05+st(100,420)*.03)*(gr*(.8+.2*np.sin(2*np.pi*2.3*t)))[:,None]
for a,b,g in ((4.3,5.1,.03),(5.4,7.5,.03),(15.4,16.8,.04),(20.2,21.0,.05),(21.8,23.2,.045),(23.9,26.1,.03),(28.2,30.7,.045),(31.7,33.8,.05),(76.0,77.7,.035),(78.9,79.6,.04),(82.8,83.9,.035)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.7+1.2*rs.random()
# Uebergaenge
no=('1','1b','1c','1d','2a','2b','5b','5c','5d','5e','5f','6x','7.3','7z','8','9','9.6','9.9','10','10.2','10b','10z','11.6','11.8','12b','13','14','15.6','16','16b','17','17b','18','18b','18d','19.2','20','20b','20c','21','21c','21t','21z','23.5','24b','25x','26a','26b','26c','26d','26x','27')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.13,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
steps=lambda ts,g,f=140,pan=0,dp=0: [X.add(q,step(f*(1+.06*(k%2))),g,pan+dp*k) for k,q in enumerate(ts)]
# DAS Geraeusch: ein winziges Quietschen - fuer Tasse, Kuh, Haus, Berg und Erde immer dasselbe
QU=quietsch(.13,980)
def qu(t,g=.46,pan=0): X.add(t,QU,g,pan); X.add(t+.115,tick(1900),g*.22,pan)
# 1: riesige Kraft ...
D.add(0,impact(1.6,34,.5),.55); X.add(0,feuer(2.7),.55); X.add(.05,wirbel(2.6),.3); [X.add(q,zapp(),.2,p) for q,p in ((.32,-.5),(.8,.5),(1.3,-.3),(1.78,.4),(2.2,-.4))]; [X.add(q,funken(.35),.24,p) for q,p in ((.2,.4),(.66,-.4),(1.1,.3),(1.6,-.2),(2.05,.4),(2.4,0))]
D.add(.94,impact(1.0,42,.3),.34); [X.add(.95+i*.13,flapp(.12),.16,.6) for i in range(6)]; X.add(1.76,aaah(.86,300),.2,.3); X.add(1.5,riser_(1.26,110,880),.5); D.add(2.42,rever(.33),.3); X.add(2.74,fade(filt(noise(.05),'band',[400,5000]),.001,.03),.3)
# ... ein Zoll nach links
qu(2.93,.6); X.add(3.98,grille(.5),.2,.5); X.add(4.78,grille(.42),.22,.5); pp(4.66,-8,.12)
# 3: Geburtstag
jubel(5.3,8,.5,.03); [X.add(5.5+i*.62,tick(1500),.06,.5) for i in range(3)]; X.add(7.70,sniff(.2)[::-1],.36,.2); X.add(7.74,zisch(.24),.3,-.3); X.add(7.92,sprung(130),.34,.2); X.add(7.93,hoch(.17,340,1300),.26,.2); X.add(7.95,platsch(.8),.22); X.add(7.95,poof(.2),.2); D.add(8.40,shimmer(.7,86),.16); jubel(8.42,20,.3,.06); [X.add(8.2+i*.12,flapp(.1),.13,.3) for i in range(5)]
# 4: fliegen, Laster, Wand
X.add(8.72,whoosh(.7,False,300,4200),.3); [X.add(8.95+i*.17,flapp(.1),.12,.2) for i in range(8)]; X.add(9.42,honk(430,.24),.2,.4); D.add(9.44,honk(430,.24),.16,.4); X.add(10.0,honk(470,.2),.14,.6)
X.add(10.34,thud(.3,58),.5); X.add(10.36,creak(.42),.14); X.add(10.75,hupe(),.3,.4); X.add(11.22,creak(.3),.1); X.add(11.62,suck(.22),.24,.3)
[X.add(12.0+i*.23,blub(300+60*((i*5)%4)),.12,-.4+.2*(i%4)) for i in range(7)]; X.add(12.16,quietsch(.14,1700),.14,-.6); X.add(12.66,whoosh(.5,True,300,5000),.24,.4); D.add(12.70,shimmer(.8,90),.2,.4); X.add(12.72,wirbel(.6),.4,.4)
X.add(13.9,platsch(.6),.4,-.4); X.add(13.92,suppe(.35,14),.16); X.add(13.94,poof(),.18,-.3); X.add(13.95,aaah(.24,820),.1,-.4); [X.add(14.72+i*.17,blub(240+50*i),.12,-.3) for i in range(3)]; X.add(14.9,page(.18),.2,.3)
# 5: Blume, Tasse, Kuh, Haus, Berg
X.add(15.72,tuch(.2),.12,.3); qu(16.96); qu(18.59); D.add(18.66,ting(98,.4),.05); qu(19.66); X.add(19.74,muh(.44),.44,-.2); D.add(19.76,muh(.44),.14,-.2)
qu(21.13); X.add(21.15,thud(.2,90),.24); [X.add(21.2+i*.045,tick(2900-100*i),.1,(-1)**i*.4) for i in range(5)]; X.add(21.24,boing(),.12)
qu(23.38); D.add(23.42,thud(.6,38),.4); X.add(23.46,poof(.4),.2); X.add(23.48,aaah(.26,900),.08,-.2); X.add(23.5,gleit(.3),.1)
qu(24.28); steps((24.42,24.55,24.68),.14,150,.3,-.1); qu(24.78); X.add(24.84,quietsch(.12,1700),.18,.2); steps((24.92,25.03,25.13),.14,150,.3,-.1); qu(25.20); X.add(25.26,honk(450,.22),.24,.1); steps((25.34,25.45,25.55),.14,150,.3,-.1); qu(25.66); X.add(25.74,tuch(.2),.14)
# 6: alle lachen
for k in range(13): f=(118,150,196,232,262,300,330)[k%7]*(1+.08*rs.random()); D.add(26.30+rs.random()*.5+.34*(k%3),haha(f,4+k%3,5+1.3*rs.random()),.10 if k<9 else .07,rs.random()*1.6-.8)
for k in range(6): f=(130,170,210,250,290,320)[k]; D.add(27.2+rs.random()*.35,haha(f,3,5+rs.random()),.045,rs.random()*1.8-.9)
X.add(27.58,blub(620),.16,-.2); X.add(27.82,blub(560),.14,.2); X.add(27.74,sniff(.22),.26)
# 7: Oma und ihre Kugel
D.add(28.6,ting(88,.8),.08,.3); D.add(30.86,glow(.9,76),.3); D.add(30.88,shimmer(.8,88),.14); X.add(31.2,runter(.3,1300,700),.05,.3); X.add(31.3,feuer(.4),.2,.3); pp(31.78,3,.24,-.3)
# 8-9: der Himmel wird rot, der Felsen
X.add(33.62,riser_(.46,90,420),.3); D.add(34.09,impact(1.9,32,.5),.6); D.add(34.12,thud(.8,40),.5); X.add(34.3,filt(noise(.9),'low',300)*np.exp(-T(.9)/.3),.8); pp(34.46,-4,.24,.3); X.add(34.5,sniff(.24),.3)
X.add(35.13,feuer(3.6),.5); X.add(35.13,grollen(1.1),.35); X.add(36.02,knurr(.95,46),.7); D.add(36.06,impact(1.2,30,.3),.4); X.add(37.06,runter(1.6,1500,260),.16); [X.add(37.2+i*.21,aaah(.3,480+50*((i*3)%5)),.045,(-1)**i*.6) for i in range(5)]
# 10: Papa schlaegt, der Felsen schlaegt zurueck
X.add(38.76,tuch(.14),.3); X.add(38.9,sprung(70),.6); X.add(38.9,whoosh(.4,True,300,6500),.46); X.add(38.92,poof(),.3); X.add(39.04,whoosh(.34,True,500,7000),.3)
D.add(39.35,impact(1.2,40,.8),.85); X.add(39.35,patsch(),.8); X.add(39.35,thud(.4,64),.8); X.add(39.37,bruch(.9),.22); [X.add(39.5+rs.random()*.5,step(200+90*rs.random()),.12,rs.random()*1.4-.7) for i in range(8)]
[X.add(q,tick(1200),.2) for q in (40.0,40.16)]; X.add(40.2,knurr(.24,60),.3); X.add(40.42,mahlen(.34),.5,.3); X.add(40.66,whoosh(.16,True),.36,.3)
D.add(40.80,impact(1.3,36,.9),.9); X.add(40.80,patsch(),.8); X.add(40.80,metall(240,.7),.5); X.add(40.82,thud(.5,58),.8); X.add(40.9,runter(.66,1700,300),.3); X.add(41.4,whoosh(.2,False),.3)
X.add(41.61,platsch(.45),.95); X.add(41.61,impact(.6,50,.5),.4); X.add(41.63,suppe(.6,34),.36); X.add(41.64,filt(noise(.5),'band',[500,5200])*np.exp(-T(.5)/.13),.3); [D.add(41.78+i*.1,ting(95+(i%2)*4,.3),.07) for i in range(5)]; X.add(42.06,blub(380),.26)
# 11: die schnellste Frau
D.add(42.46,ting(100,.9),.16,.3); [X.add(42.4+i*.13,flapp(.1),.12) for i in range(6)]; X.add(43.18,gulp(),.24); steps(np.arange(43.46,43.74,.036),.22,240); X.add(43.72,hoch(.24,500,2600),.24,.3); X.add(43.74,whoosh(.42,True,400,8000),.6,.5); D.add(43.76,impact(.6,54,.4),.34,.4); X.add(43.8,zisch(.6),.4)
[X.add(q,step(260),.14*np.interp(q,[43.9,45.3],[1,.12]),.4) for q in np.arange(43.9,45.3,.048)]; X.add(44.4,hoch(.95,300,900),.05,.3); X.add(44.4,zisch(1.1),.2,-.4)
# 12: der Unsichtbare
for q,p in ((46.02,-.4),(46.26,.4),(46.46,-.2),(46.72,.5),(46.98,-.5),(47.2,.2),(47.42,-.3)): X.add(q,whoosh(.15,True),.24,p); X.add(q+.09,flapp(.09),.24,p)
D.add(47.62,ting(96,1.),.14); X.add(47.64,thud(.14,110),.3); X.add(47.86,grille(.5),.3,.5); X.add(48.84,pop(500,1300,.1),.26,.5); D.add(48.88,ting(93,.5),.07,.5); pp(48.95,3,.2,-.3); X.add(49.4,grille(.6),.32,-.4)
# 13-15
X.add(50.08,impact(1.4,30,.5),.5); X.add(50.1,feuer(1.4),.5); X.add(50.12,knurr(1.2,42),.4); [X.add(50.4+i*.17,aaah(.28,460+70*((i*2)%5)),.05,(-1)**i*.6) for i in range(6)]; [X.add(51.62+i*.185,tuch(.12),.22,(-1)**i*.2) for i in range(8)]
X.add(53.36,feuer(.9),.36); X.add(53.5,creak(.3),.08,.2); X.add(53.98,quietsch(.1,600),.08,.2); X.add(55.45,sniff(.24),.26)
# 16: er schaut nach unten
[X.add(q,heart(),g) for q,g in ((56.0,.36),(56.86,.42),(57.36,.46))]; X.add(57.74,step(200),.34,-.1); D.add(57.76,ting(91,.6),.08)
# 17: bis zur ganzen Erde
X.add(57.86,riser_(1.18,120,1200),.5); X.add(57.9,whoosh(1.15,True,260,5200),.6); D.add(58.95,rever(.12),.2); D.add(59.05,impact(1.8,38,.25),.5); D.add(59.08,shimmer(1.3,84),.24); X.add(59.1,glow(1.15,62),.34)
# 18: der Boden
X.add(60.34,riser_(.66,140,1100),.5); X.add(60.62,wirbel(.42),.4); [X.add(q,zapp(),.24,p) for q,p in ((60.66,-.4),(60.84,.4))]; X.add(60.93,whoosh(.12,True),.4)
D.add(61.03,impact(2.0,30,.9),1.); X.add(61.03,thud(.5,48),.9); X.add(61.04,bruch(.8),.34); X.add(61.05,feuer(.8),.7); [X.add(q,zapp(),.3,p) for q,p in ((61.1,.4),(61.32,-.5),(61.56,.3))]; X.add(61.2,mahlen(.6),.4)
# die Erde: absolute Stille, dann dasselbe kleine Quietschen
qu(62.41,.62); D.add(62.5,ting(98,.4),.03)
# 19-20: der Felsen verfehlt uns
X.add(63.54,grollen(.56,.02,.02),.34); X.add(63.54,feuer(.56),.4); X.add(64.08,kratz(.34),.34); pp(64.16,-2,.34,-.3); X.add(64.3,knurr(.2,70),.24); X.add(64.9,vorbei(1.8,.42,120),.3,.5); X.add(64.95,runter(1.5,900,180),.07,.5)
X.add(66.6,vorbei(1.35,.48,130),1.0); X.add(66.86,impact(1.0,30,.2),.3); [X.add(67.0+i*.07,flapp(.1),.2,(-1)**i*.5) for i in range(9)]; X.add(67.62,feuer(.4),.5,-.5)
jubel(67.92,40,.55,.085); [X.add(q,poof(),.24,p) for q,p in ((67.88,-.4),(67.96,.4),(68.1,0))]; D.add(67.94,shimmer(.7,86),.14); X.add(68.05,knurr(.4,52),.12,-.7)
# 21: Kaffee
for q,p in ((68.99,-.2),(69.62,-.4)): qu(q,.4); X.add(q+.03,platsch(.9),.6,p); X.add(q+.05,suppe(.3,16),.24,p); X.add(q+.08,aaah(.2,520),.07,p)
X.add(69.66,platsch(1.1),.5,.1); X.add(69.44,schirm(),.3,.5); X.add(69.72,suppe(.3,26),.2,.5); qu(70.30,.4); X.add(70.30,mahlen(.24),.44,.2); X.add(70.42,boing(),.24,.2); D.add(70.46,thud(.4,52),.5,.2); D.add(70.5,ting(91,.5),.08,.3)
qu(71.0,.5); X.add(71.16,blub(520),.16); X.add(71.64,page(.12),.12); X.add(72.2,platsch(1.4),.16,.4); X.add(72.52,blub(700),.12,.4); X.add(72.76,grille(.5),.26,.5)
# 22: die Statue
X.add(73.74,tuch(.6),.5); X.add(73.8,whoosh(.42,False),.24); [X.add(q,poof(),.28,p) for q,p in ((73.86,-.5),(73.9,.5))]; jubel(73.92,36,.6,.08); D.add(74.0,shimmer(1.2,86),.2); X.add(74.14,thud(.2,80),.24); D.add(74.36,ting(98,1.2),.12); (X.add(74.82,honk(440,.32),.34),D.add(74.82,honk(440,.32),.2)); X.add(75.2,patsch(),.12)
# 23: ein bisschen zu weit rechts
X.add(75.78,slide(400,900,.2),.14); [X.add(76.02+i*.07,tick(2200+90*i),.12) for i in range(4)]; X.add(76.4,slide(1200,500,.24),.16); [X.add(q,piep(),.05) for q in (76.98,77.3)]
qu(78.52,.56); X.add(78.54,mahlen(.14),.2); X.add(78.56,honk(460,.2),.18); D.add(78.68,ting(91,.8),.16); D.add(78.78,ting(98,1.),.18); X.add(79.1,flapp(),.14); X.add(79.22,flapp(),.12)
# 24-25: die kleine Schwester
jubel(79.8,8,.5,.03); X.add(79.8,feuer(1.7),.1); X.add(81.50,sniff(.16)[::-1],.36); X.add(81.52,zisch(.12),.24); D.add(82.02,impact(1.4,38,.4),.42); X.add(82.0,wirbel(.72),.4); X.add(82.0,glow(.7,75),.2); D.add(82.06,shimmer(.6,87),.2); [X.add(q,zapp(),.13,p) for q,p in ((82.1,-.3),(82.4,.3))]
X.add(83.42,tuch(.2),.14,-.3); qu(84.10,.56); X.add(84.12,mahlen(.14),.2); X.add(84.16,honk(470,.2),.2); X.add(84.46,whoosh(.14,True),.3); D.add(84.52,impact(.7,44,.4),.4); X.add(84.54,sniff(.26),.34)
# 26: links, rechts, links, rechts
for q,p in ((85.25,-.2),(86.20,.2),(87.18,-.2),(87.99,.2)): qu(q,.52,p); X.add(q+.02,mahlen(.13),.22,p); X.add(q+.07,honk(440+30*rs.random(),.17),.2,p)
for k in range(7): a=88.50+k*.0998; X.add(a,resample_poly(QU,(1,14,8)[k%3] if k%3 else 1,(1,15,9)[k%3] if k%3 else 1),.46,(-1)**k*.3); X.add(a,mahlen(.08),.2)
X.add(88.52,honk(480,.6),.22); X.add(88.5,riser_(.67,200,1500),.3); [X.add(88.52+i*.07,flapp(.07),.16) for i in range(9)]; X.add(88.55,haha(260,3,5),.0)
# 27: sechs Stunden spaeter
[X.add(q,grille(.62),g,p) for q,g,p in ((89.24,.16,.6),(90.3,.16,-.6),(91.72,.13,.6))]; [X.add(89.3+i*.286+j*.07,tick(3300-300*j),.11,.0) for i in range(12) for j in (0,1)]; X.add(89.5,snore(1.1,66,.2),.13,-.6); X.add(91.05,snore(1.1,66,.2),.12,-.6)
[qu(q,g) for q,g in ((90.02,.4),(90.85,.36),(91.50,.4))]; D.add(91.66,ting(98,1.1),.1)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
# Stille: nach dem grossen Anfang und bevor die Erde rueckt
m=np.ones(N); tt=np.arange(N)/SR
for a,b,lo in ((2.79,2.92,0.),(61.86,62.40,0.),(89.175,89.21,0.)): m*=np.interp(tt,[a-.02,a,b,b+.008],[1,lo,lo,1])
out*=m[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
