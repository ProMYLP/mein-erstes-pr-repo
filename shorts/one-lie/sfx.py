# Geraeusche fuer den Luegen-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(47); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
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
CR=np.load('../xmas/crowd.npz'); CK=[resample_poly(CR[k].astype(float),2,1) for k in CR.files]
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
# --- neue Klaenge fuer den Riesen ---
def ein(d=1.75,f=43):                      # Riese atmet rasselnd ein
    t=T(d); u=t/d; g=.5+.5*np.sin(2*np.pi*(19+7*u)*t); saw=2*((np.cumsum(f*(1+.25*u))/SR)%1)-1
    return fade((filt(noise(d),'band',[90,620])*(.25+.75*g)*1.1+filt(np.tanh(2*saw)*g,'band',[60,520])*.75)*np.sin(np.pi*u**.8)**1.1,.05,.1)
def aus(d=1.7,f=780):                      # und pfeifend wieder aus
    t=T(d); u=t/d; return fade((filt(noise(d),'band',[180,1300])*.5+swp(f*(1.12-.34*u+.02*np.sin(2*np.pi*5.5*t)))*.16*np.sin(np.pi*u)**.7)*np.sin(np.pi*u**.75)**1.2,.05,.2)
def rumms(d=1.6,f=34):                     # etwas Riesiges schlaegt auf
    t=T(d); return fade(np.tanh(3*swp(f+95*np.exp(-t/.05))*np.exp(-t/(d*.22)))+.7*filt(noise(d),'low',500)*np.exp(-t/.10)+.25*filt(noise(d),'band',[500,2600])*np.exp(-t/.07),.001,.3)
def kratzr(d=.17): t=T(d); return fade(filt(noise(d),'band',[260,2100])*np.sin(np.pi*t/d)**.7*(.6+.4*np.sin(2*np.pi*64*t)),.008,.03)
def gurgel(d=.8,f=120):                    # Bauch grummelt
    t=T(d); g=f*(1+.35*np.sin(2*np.pi*3.4*t)+.2*np.sin(2*np.pi*7.9*t+1)); return fade(np.tanh(2.5*swp(g))*(.45+.55*np.abs(np.sin(2*np.pi*9.5*t+2*np.sin(2*np.pi*1.7*t))))*np.sin(np.pi*t/d)**.6*.6,.02,.08)
def bett(d=.7): t=T(d); u=t/d; f=92+46*np.sin(np.pi*u)+9*np.sin(2*np.pi*14*t); x=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(np.tanh(2*x)*(.4+.6*np.abs(np.sin(2*np.pi*17*t))),'band',[140,1500])*np.sin(np.pi*u)*.7,.03,.08)
def matz(): t=T(.3); return fade(swp(82+120*np.exp(-t/.018))*np.exp(-t/.05)*.9+filt(noise(.3),'band',[160,900])*np.exp(-t/.05)*.6,.001,.05)
def schreiter(q,g,pan=0): X.add(q,tuch(.12),g*.5,pan); X.add(q+.05,step(120),g,pan)
VX=wf.read('voice.wav')[1].astype(np.float64); VX=VX.mean(1) if VX.ndim>1 else VX

# --- neue Klaenge fuer diese Geschichte ---
def klatsch():                             # Haende klatschen zusammen
    t=T(.24); e=sum(np.where(t>=o,np.exp(-np.maximum(t-o,0)/.0035),0) for o in (0,.009,.019))+.55*np.where(t>=.019,np.exp(-np.maximum(t-.019,0)/.042),0); return fade(filt(noise(.24),'band',[820,3900])*e*.75+swp(260*np.exp(-t/.02)+150)*np.exp(-t/.02)*.35,.0005,.03)
def bump(): t=T(.3); return fade(swp(105+150*np.exp(-t/.018))*np.exp(-t/.06)*1.0+filt(noise(.3),'band',[260,1500])*np.exp(-t/.02)*.35,.001,.05)
def wackel(d=.92): t=T(d); u=t/d; return fade(swp(640*(1.55**np.sin(2*np.pi*3.34*t+.6)))*(.75+.25*np.sin(2*np.pi*6.7*t))*np.minimum(1,(1-u)*6)*.34,.02,.04)
def gruss_(q,k=1.,d=.92,pan=0):            # CLAP, BUMP, WIGGLE: ueberall derselbe Klang, daran erkennt Milo ihn
    X.add(q-.12,whoosh(.13,True),.16*k,pan); X.add(q,klatsch(),1.0*k,pan); D.add(q,klatsch(),.35*k,pan)
    X.add(q+.52,bump(),.95*k,pan); X.add(q+.52,pop(260,620,.10),.30*k,pan); D.add(q+.52,bump(),.25*k,pan)
    X.add(q+1.04,wackel(d),.42*k,pan); m=int(d/.15); [X.add(q+1.05+j*.15,flapp(.12),.30*k,(-1)**j*.45) for j in range(m)]
def motor(d): t=T(d); x=2*((np.cumsum(41*(1+.02*np.sin(2*np.pi*2.1*t)))/SR)%1)-1; return fade((filt(x,'low',210)*.9+filt(noise(d),'band',[60,420])*.5)*(.78+.22*np.sin(2*np.pi*13.6*t)),.12,.2)
def spruehen(d,ph=0.): t=T(d); return fade(filt(noise(d),'band',[1300,7200])*(.25+.75*np.abs(np.sin(np.pi*(1.6*t+ph)))**2)*.35,.05,.1)
def tapp(a,b,g=.06,pan=(0,0)):             # Tippen am Handy
    q=a
    while q<b: X.add(q,tick(2100+900*rs.random()),g*(.5+.5*rs.random()),pan[0]+(pan[1]-pan[0])*(q-a)/(b-a)); q+=.07+.13*rs.random()
def lauf_(a,b,dt,g,pan=(0,0),f=120):       # Schritte
    q=a
    while q<b: X.add(q,step(f+12*rs.random()),g*(.85+.3*rs.random()),pan[0]+(pan[1]-pan[0])*(q-a)/(b-a)); q+=dt

# --- neue Klaenge fuer die Luegen-Stadt ---
def bohrer_(d,last=0.):                    # Zahnarzt-Bohrer: Surren, unter Last tiefer
    t=T(d); f=2350*(1-.16*last)*(1+.012*np.sin(2*np.pi*27*t)+.02*np.sin(2*np.pi*3.1*t))*np.minimum(1,.45+t/.18); m=2*((np.cumsum(f/11)/SR)%1)-1
    return fade((swp(f)*.30+swp(f*2.01)*.14+filt(m,'band',[160,1600])*.32+filt(noise(d),'band',[3000,8500])*.10)*(.82+.18*np.sin(2*np.pi*31*t)),.05,.12)
def bohrer_aus(d=.75): t=T(d); u=t/d; f=2350*(.16**u); m=2*((np.cumsum(f/11)/SR)%1)-1; return fade((swp(f)*.30+filt(m,'band',[90,1500])*.34)*(1-u)**.8,.003,.08)
def wieher(d=1.0):                         # Pferd: hoch einsetzend, zitternd abfallend, Schnauben
    t=T(d); u=t/d; f=(620+520*np.sin(np.pi*np.minimum(1,u*1.5))**.6)*(1-.30*u)*(1+.10*np.sin(2*np.pi*(13-3*u)*t)*np.minimum(1,u*4)); saw=2*((np.cumsum(f)/SR)%1)-1; y=np.tanh(1.7*(saw+.18*noise(d)))
    o=(filt(y,'band',[750,1700])*1.1+filt(y,'band',[2100,3600])*.55)*(.62+.38*np.sin(2*np.pi*(13-3*u)*t+.6))*np.minimum(1,u*12)*(1-u)**.6; return fade(o,.01,.08)
def tropf(f=900): t=T(.16); return fade(swp(f*(1+1.1*np.clip((t-.01)/.05,0,1)**2))*np.exp(-t/.035)*.7,.001,.03)
def mon(f=784,d=.10): t=T(d); return fade((np.sin(2*np.pi*f*t)+.22*np.sin(2*np.pi*2*f*t))*.5,.006,.02)
def scheppern(d=.8,f=520):                 # Blech faellt und wackelt aus
    o=metall(f,d)*.9; n=len(o)
    for k in range(5): q=.09*(k+1)*(.93**k); x=metall(f*(1.15+.35*rs.random()),.25)*.55*.62**k; a=int(q*SR); m=min(len(x),n-a); o[a:a+m]+=x[:m]
    return fade(o+.6*thud(d,90),.0005,.06)
def klemmbrett(): 
    o=np.zeros(int(.6*SR))
    for a,g,f in ((0,1.,1500),(.075,.45,1900),(.13,.25,2300)): x=tick(f)*1.2; k=int(a*SR); o[k:k+len(x)]+=x*g; y=thud(.12,210); o[k:k+len(y)]+=y*g*.8; z=karton(.09); o[k:k+len(z)]+=z*g*.6
    return fade(o,.0005,.03)
def fluester(d=.5): t=T(d); return fade(filt(noise(d),'band',[1500,5200])*(.3+.7*np.abs(np.sin(2*np.pi*5.2*t+rs.random()*6)))*.3,.03,.08)
def blau(q,pan=0,k=1.,tr=0):       # Eine Luege ist verbraucht: Luft holen, PAFF, Farbe spritzt, Tropfen
    X.add(q-.17,suck(.17),.15*k,pan); X.add(q,poof(.55),.62*k,pan); X.add(q,platsch(.8),.55*k,pan); X.add(q+.005,pop(300*2**(tr/12),1250*2**(tr/12),.13),.55*k,pan); X.add(q+.01,boing(),.17*k,pan)
    D.add(q,impact(.9,52,.25),.24*k,pan); D.add(q+.03,rain(.7,11,86+tr),.20*k,pan); X.add(q+.10,runter(.34,1300,330),.12*k,pan)
    for j in range(5): X.add(q+.20+.11*j+rs.random()*.05,tropf(700+rs.random()*700),.10*k*(1-.13*j),pan+(rs.random()-.5)*.8)
def anzeige(q,m=88,g=.16): X.add(q,pop(520,1150,.08),g*1.6); D.add(q,ting(m,.7),g*.9); D.add(q+.07,ting(m+5,.7),g*.7)
def bohr_(a,b,g,last=0.,pan=.25): A.add(a,bohrer_(b-a,last),g,pan)
# --- Umgebung ---
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):                               # Huellkurve: Staerke g in den Abschnitten (a,b,g)
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
wn=an((0,4.12,.45),(27.88,40.58,.45)); raum_=an((4.12,8.1,.35),(8.11,10.3,.4),(10.3,12.57,.4),(12.57,16.56,.4),(16.56,22.68,.4),(22.68,27.88,.4),(40.6,77.3,.36),(77.32,END,.4))
A.b+=st(170,800)*(wn*(.6+.4*np.sin(2*np.pi*.33*t+1)*np.sin(2*np.pi*.47*t))*.026)[:,None]; A.b+=st(120,520)*(raum_*.016)[:,None]
g_=np.interp(t,[40.55,40.75,61.9,62.1,66.3,66.55,68.0,68.4,71.2,73.2],[0,1,1,.65,.65,.40,.40,.7,.7,0])                       # Regen am Fenster, hoert auf, wenn Oma wieder gesund wird
rg=regenr(33.2); rg2=regenr(33.2); k0=int(40.5*SR); A.b[k0:k0+len(rg),0]+=rg*g_[k0:k0+len(rg)]*.50; A.b[k0:k0+len(rg2),1]+=rg2*g_[k0:k0+len(rg2)]*.50
for a,b,g in ((.2,3.9,.03),(28.0,30.4,.022),(35.4,36.9,.018),(38.3,40.4,.024),(73.4,77.2,.03),(78.0,80.3,.014),(89.8,92.0,.02)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.9+1.4*rs.random()
# --- Uebergaenge ---
no=('1','1b','2','3b','7','12b','16b','17','18','18b','19','20','21','22','23','23b','24','24b','24c','25','26','26b','27','27b','27c','30b')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
# 1-2: Stadt
for p,dt,o,f in ((0,.30,0,115),(-.5,.30,.08,100),(.5,.31,.15,125),(-.8,.29,.2,130),(.8,.30,.04,108)): lauf_(.05+o,2.3,dt,.20 if p==0 else .10,(p,p*1.1),f)
anzeige(1.32,88,.20); X.add(1.24,whoosh(.16,True),.16); D.add(1.60,impact(.9,48,.05),.12); X.add(2.42,whoosh(.14,True),.22); X.add(2.50,patsch(),.30); D.add(2.50,ting(93,.8),.16); X.add(3.40,slide(900,520,.26),.10)
# 3: Badewanne
pp(4.22,4,.28,-.1); [X.add(4.30+k*.19,tropf(650+250*(k%3)),.09,(-1)**k*.4) for k in range(6)]; blau(5.49,.05,.95,0); X.add(5.62,platsch(.6),.35,-.2)
D.add(6.52,impact(1.8,40,.05),.24); [D.add(6.60+k*.41,clock(),.10,(-1)**k*.3) for k in range(4)]; X.add(6.86,slide(1500,520,.74),.07,-.35); X.add(7.60,quietsch(.10,1250),.10,-.35); D.add(7.05,tropf(820),.14,.4); D.add(7.86,tropf(760),.12,.4)
# 4: vier Kleine
for k in range(4): q=8.23+.16*k; pp(q,3*k,.36,-.45+.3*k); X.add(q+.01,poof(.3),.16,-.45+.3*k); X.add(q+.02,quietsch(.09,700+90*k),.08,-.45+.3*k)
X.add(8.98,gicker(560,4),.055,-.4); X.add(9.35,gicker(640,4),.05,.4); X.add(9.86,gicker(600,3),.045,.1)
# 5: Keks
X.add(10.34,munch_(2),.20,-.1); [X.add(10.52+k*.21,tick(3300),.05,.3) for k in range(5)]; blau(11.64,0,1.0,1); X.add(11.95,tick(2600),.14,.35); X.add(12.02,karton(.10),.10,.35)
# 6-7: Zahnarzt
lauf_(12.62,13.36,.19,.24,(.9,.4),104); bohr_(12.60,14.10,.105,0,.35); X.add(13.40,quietsch(.22,900),.09,-.4); X.add(13.76,gulp(),.16,-.4)
bohr_(14.06,15.58,.10,.6,.2); [X.add(14.10+k*.23,quietsch(.10,1000+70*(k%3)),.05,-.4) for k in range(6)]; blau(15.59,.35,1.05,2); X.add(15.60,bohrer_aus(.75),.13,.25); X.add(16.26,winsel(700,.26),.07,-.4)
# 8-9: das Bild
X.add(16.60,page(.30),.26,-.2); X.add(17.10,tuch(.2),.08,-.4); X.add(18.06,klatsch(),.13,.35); X.add(18.30,klatsch(),.10,.35); blau(19.76,.4,1.0,3); X.add(20.02,page(.2),.12,-.2)
X.add(20.92,whoosh(.26,True),.22,.7); X.add(21.20,stempel(),.42,.45); X.add(21.24,quietsch(.10,520),.08,.45); D.add(21.98,wieher(.72),.20,.1); X.add(22.30,zisch(.22),.06,.3)
# 10-11: Omas Suppe
[X.add(22.74+k*.17,blub(200+70*(k%4)),.17,.25) for k in range(14)]; [X.add(22.8+k*.63,mahlen(.24),.10,.3) for k in range(4)]; X.add(23.62,klirr(94),.05,.3); X.add(24.40,gurgel(.7,110),.24,-.3); X.add(24.96,klirr(90),.05,.25)
X.add(25.38,klirr(99),.09,-.05); X.add(25.44,gulp(),.24); [X.add(25.7+k*.2,blub(230+60*(k%3)),.09,.3) for k in range(5)]; X.add(26.50,quietsch(.16,420),.10); blau(26.75,0,1.05,5); X.add(27.22,gulp(),.22)
# 12: ich habe meine noch
X.add(28.36,whoosh(.22,True),.24); D.add(28.46,shimmer(1.7,84),.26); D.add(28.46,glow(1.8,77),.14); X.add(28.86,patsch(),.22); D.add(28.92,ting(96,.9),.16,.3); X.add(29.02,scrib(.16),.08,.2); X.add(29.24,scrib(.16),.08,.2)
# 13: alle wollen sie
jubel(30.92,30,.55,.075); [lauf_(30.92+rs.random()*.14,32.0,.155+.03*rs.random(),.13,(p,p*.5),88+50*rs.random()) for p in (-.9,-.6,-.35,-.15,.2,.45,.7,.95)]; A.add(30.90,grollen(1.12,.25,.12),.26); X.add(30.80,quietsch(.12,900),.18); lauf_(31.12,32.0,.17,.30,(0,0),130)
# 14: das Auto
[X.add(32.10+k*.13+.03*rs.random(),coin(),.10+.05*(k%2),-.4) for k in range(5)]; A.add(32.03,motor(1.68),.34,.4); X.add(32.5,hupe(.12),.0)
q=33.70; X.add(q,scheppern(1.0,430),.62,.2); X.add(q,thud(.3,62),.8,.2); X.add(q+.02,zisch(.8),.40,.5); X.add(q+.06,creak(.32),.24,.4); X.add(q+.26,scheppern(.7,690),.46,.7); [X.add(q+.10+k*.10,metall(1300+260*(k%3),.2),.14*.75**k,-.2-.13*k) for k in range(6)]; X.add(q+.08,rolle(.9),.26,-.6); D.add(q,impact(1.4,40,.2),.30); X.add(q+.92,metall(1700,.5),.13,-.7); A.add(q+.2,zisch(1.2),.10,.5)
# 15: Leo
[X.add(35.26+k*.331,tuch(.16),.13,(-1)**k*.15) for k in range(5)]; [X.add(35.35+k*.571,step(150),.20,.5) for k in range(3)]; X.add(36.66,winsel(900,.24),.06,.2)
# 16
X.add(37.50,tuch(.14),.16,-.2); X.add(37.74,tuch(.14),.16,.2); X.add(37.98,tuch(.14),.12,-.2); D.add(38.16,shimmer(1.9,86),.16); D.add(38.16,glow(2.1,72),.13); anzeige(39.12,91,.10)
# 17-20: Krankenhaus
X.add(40.52,riser_(.10,900,260),.0); D.add(40.62,thud(.5,48),.55); D.add(40.62,impact(2.2,36,.03),.22)
def beeps(a,b,bpm,f,g):
    k=int(a*bpm)-1
    while (k+.23)/bpm<b:
        q=(k+.23)/bpm
        if q>=a: D.add(q,mon(f),g,.45)
        k+=1
beeps(40.72,61.95,.78,698,.085); beeps(62.0,66.45,.78,698,.055); beeps(68.2,71.2,.78,698,.10); beeps(71.24,77.25,1.15,880,.105); beeps(71.24,73.4,1.15,1318.5,.05)
X.add(43.10,page(.22),.16,.2); X.add(43.62,tuch(.2),.09,.2); X.add(46.30,sniff(.22),.13,-.1); X.add(47.35,sniff(.24),.16,-.1); D.add(48.0,tuch(.3),.10); X.add(50.36,tuch(.22),.09)
anzeige(51.32,84,.15); D.add(51.36,glow(2.5,74),.13); [X.add(q_,heart(),g_2) for q_,g_2 in ((51.95,.18),(52.85,.22),(53.75,.28))]
X.add(54.16,tuch(.34),.24,-.2); X.add(54.60,thud(.12,120),.16,.1); D.add(54.62,ting(81,1.2),.12); X.add(55.3,sniff(.2),.10,-.2)
X.add(57.86,sniff(.22),.12,-.2)
X.add(58.80,tuch(.2),.08); [X.add(q_,heart(),g_2) for q_,g_2 in ((59.30,.18),(60.05,.22),(60.80,.27),(61.45,.33))]; X.add(60.95,riser_(1.05,110,460),.12)
# 24: eins, zwei, drei - warten auf den Knall, der nicht kommt
for q,m,g in ((62.02,43,.34),(63.61,41,.40),(64.91,38,.48)): D.add(q,impact(1.7,m,.06),g); X.add(q,tick(900),.26); [X.add(q+.02+j*.40,clock(),.13,(-1)**j*.3) for j in range(4 if q<64.9 else 3)]
for q,g in ((62.45,.34),(63.15,.36),(63.95,.42),(64.55,.44),(65.30,.50),(65.82,.54)): X.add(q,heart(),g)
X.add(66.16,suck(.30),.20)
# 25-26: nichts ... dann faellt das Klemmbrett
X.add(66.96,quietsch(.07,700),.08); D.add(67.72,tropf(640),.07,-.5); X.add(68.06,whoosh(.14,True),.10,.3); X.add(68.77,klemmbrett(),.85,.25); D.add(68.77,klemmbrett(),.20,.25)
X.add(70.60,tuch(.2),.08); D.add(71.24,ting(88,1.4),.24,.3); D.add(71.24,glow(1.5,76),.22,.2); D.add(71.26,rain(1.0,12,86),.14); X.add(71.92,tuch(.3),.16); X.add(72.16,scrib(.16),.10); X.add(72.36,scrib(.14),.08)
D.add(72.44,shimmer(1.8,84),.14); X.add(74.22,tuch(.42),.34,-.1); X.add(74.52,thud(.18,100),.26); D.add(74.54,shimmer(2.6,88),.16); X.add(75.90,sniff(.24),.16,.5); X.add(76.40,gicker(420,3),.06,.1); [X.add(q_,heart(),.22) for q_ in (75.85,76.55)]
# 28-29: Omas Kueche
pp(77.36,2,.40); D.add(77.40,ting(91,.8),.16); [ (X.add(77.33+k*.55+.42,step(170),.26,-.15), X.add(77.33+k*.55+.10,tuch(.16),.10,-.15)) for k in range(6)]; [X.add(77.42+k*.21,blub(210+70*(k%4)),.15,.35) for k in range(14)]; X.add(78.56,klirr(96),.07,.3); X.add(79.86,klirr(101),.07,.3)
X.add(80.45,mahlen(.2),.36); X.add(80.64,klirr(88),.13); X.add(80.64,thud(.12,140),.34); [X.add(80.9+k*.19,blub(190+60*(k%4)),.14) for k in range(8)]; X.add(82.02,gurgel(.44,95),.18)
# 30-31: diese Augen
X.add(82.60,gulp(),.24); [X.add(82.66+k*.196,tuch(.10),.10,.4) for k in range(3)]; D.add(83.28,shimmer(1.8,88),.20); D.add(83.28,glow(1.9,76),.15); D.add(83.86,ting(100,.9),.14); [pp(83.4+k*.42,8+2*k,.08,(-1)**k*.4) for k in range(5)]
X.add(85.32,klirr(99),.08); X.add(85.42,quietsch(.10,520),.06); X.add(86.38,gulp(),.0); blau(86.53,-.05,1.2,0); D.add(86.53,impact(1.6,44,.2),.30); X.add(86.60,runter(.46,980,210),.20); anzeige(86.98,76,.12)
# 32: der Club
X.add(88.10,klatsch(),.18,.3); X.add(88.14,thud(.14,110),.24,.2); X.add(89.16,whoosh(.18,True),.16,-.4); X.add(89.34,haha(330,4,5.8),.10,-.4); X.add(89.52,haha(170,4,5.2),.09,.4); pp(89.68,0,.40,-.2); pp(89.80,5,.44,.2); D.add(89.84,ting(93,.8),.15)
[X.add(90.1+k*.25,blub(220+70*(k%3)),.09) for k in range(8)]
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
m=np.ones(N); tt=np.arange(N)/SR           # echte Stille: vor dem Krankenhaus und nach der Drei
for a,b,lo in ((40.47,40.58,.0),(66.46,66.53,.05)): m*=np.interp(tt,[a-.03,a,b,b+.006],[1,lo,lo,1])
out*=m[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
