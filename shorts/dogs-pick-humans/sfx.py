# Geraeusche fuer den Hunde-Short: alles selbst erzeugt, KEINE Musik. Zeiten kommen aus timing.json / shots.json
import json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR=48000; rs=np.random.default_rng(61); T_=json.load(open('timing.json')); L={l['id']:l for l in T_['lines']}; SH={s['id']:s['t'] for s in json.load(open('shots.json'))}; END=T_['end']; N=int(END*SR)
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

# ---------- Neue Klaenge: Waschbaeren ----------
def keck(k=7,f=900,rate=21):               # Waschbaer schnattert: schnelle, weiche Triller
    d=k/rate+.05; t=T(d); o=np.zeros(len(t))
    for i in range(k):
        y=T(.036); x=swp(f*(1+.35*np.sin(np.pi*y/.036))*(1+.05*rs.random()))*np.sin(np.pi*y/.036)**1.2; x=np.tanh(1.8*x)+.25*filt(noise(.036),'band',[900,4200])*np.sin(np.pi*y/.036); a=int(i/rate*SR); m=min(len(x),len(o)-a); o[a:a+m]+=x[:m]*(.6+.4*np.sin(np.pi*(i+.5)/k))
    return fade(filt(o,'band',[500,5200])*.55,.003,.02)
def hol(d=.62): t=T(d); u=t/d; return fade((filt(noise(d),'band',[700,2600])*.6+filt(noise(d),'band',[2600,6500])*.25+swp(330+260*u)*.10)*u**1.4*(.75+.25*np.sin(2*np.pi*7*t)),.03,.012)
def tschi(): t=T(.75); return fade(np.tanh(1.6*(filt(noise(.75),'band',[1500,8500])*np.interp(t,[0,.012,.09,.3,.75],[0,1,.55,.10,0])*1.3+filt(noise(.75),'band',[350,1700])*np.interp(t,[0,.02,.12,.4],[0,1,.35,0])+swp(620*np.exp(-t/.07)+130)*np.exp(-t/.07)*.8)),.001,.1)
def zaunr(d,rate=11):                      # Maschendraht scheppert leise
    o=np.zeros(int((d+.4)*SR))
    for i in range(int(d*rate)): x=metall(1500+rs.random()*1900,.28); a=int((i+rs.random())/rate*SR); m=min(len(x),len(o)-a); o[a:a+m]+=x[:m]*(.25+.6*rs.random()**2)
    return fade(o,.01,.1)
def ente_(): a=quietsch(.15,1150); b=quietsch(.10,820); o=np.zeros(int(.30*SR)); o[:len(a)]+=a; k=int(.17*SR); o[k:k+len(b)]+=b*.6; return o
def pfeif(N_,d=.17):                       # unschuldig pfeifen
    o=np.zeros(int(len(N_)*d*SR+.15*SR))
    for i,m in enumerate(N_):
        t=T(d*1.05); f=nt(m)*(1+.012*np.sin(2*np.pi*6.5*t))*(1-.10*np.exp(-t/.02)); x=(swp(f)+.05*filt(noise(d*1.05),'band',[1500,6000]))*np.sin(np.pi*np.minimum(1,t/(d*1.05)))**.6; a=int(i*d*SR); o[a:a+len(x)]+=x
    return fade(o,.01,.03)*.6
def klapper(d,r0=11,r1=15):                # Zaehne klappern
    o=np.zeros(int((d+.1)*SR)); q=0
    while q<d: x=(tick(1500+500*rs.random())+.6*tick(900))*1.0; a=int(q*SR); o[a:a+len(x)]+=x*(.45+.55*q/d); q+=1/(r0+(r1-r0)*q/d)*(1+.10*(rs.random()-.5))
    return o
def tuerb():                               # Tuer fliegt auf
    o=np.zeros(int(1.4*SR)); 
    for a,x,g in ((0,impact(1.4,46,.6),.9),(0,thud(.3,85),1.),(.02,karton(.25),.7),(.12,creak(.38),.55),(.20,thud(.25,120),.7),(.32,thud(.2,140),.35)): k=int(a*SR); m=min(len(x),len(o)-k); o[k:k+m]+=x[:m]*g
    return fade(o,.0005,.2)
def anzeige(q,m=88,g=.16): X.add(q,pop(520,1150,.08),g*1.6); D.add(q,ting(m,.7),g*.9); D.add(q+.07,ting(m+5,.7),g*.7)
pp=lambda t,m=0,g=.34,pan=0: X.add(t,pop(420*2**(m/12),980*2**(m/12)),g,pan)
schwer=lambda q,g=.5,pan=0: (X.add(q,step(72),g,pan),X.add(q,thud(.2,58),g*.8,pan))
# --- Umgebung ---
n=N+3*SR; t=np.arange(n)/SR; st=lambda lo,hi: np.stack([filt(rs.standard_normal(n),'band',[lo,hi]) for _ in (0,1)],1)
def an(*iv):
    e=np.zeros(n)
    for a,b,g in iv: e=np.maximum(e,np.interp(t,[a-.03,a+.03,b-.03,b+.03],[0,g,g,0]))
    return e
S=lambda i: SH[i]

# ---------- Neue Klaenge: Hunde ----------
def hechel(d,rate=4.6,f=1500,g=1.):        # Hecheln: ein (heller) - aus (dunkler)
    o=np.zeros(int((d+.2)*SR)); q=0; k=0
    while q<d:
        l=.5/rate*1.5; t=T(l); x=filt(noise(l),'band',[f*(1.0 if k%2 else .62),f*(3.4 if k%2 else 2.1)])*np.sin(np.pi*t/l)**1.3*(.55 if k%2 else .8); a=int(q*SR); m=min(len(x),len(o)-a); o[a:a+m]+=x[:m]; q+=.5/rate*(1+.08*(rs.random()-.5)); k+=1
    return fade(o,.02,.08)*.55*g
def pfote(f=150): t=T(.09); return fade(swp(f*(1+.8*np.exp(-t/.008)))*np.exp(-t/.018)*.6+filt(noise(.09),'band',[1500,5200])*np.exp(-t/.007)*.35,.0008,.015)   # Pfote mit Krallen
def pfoten(a,b,rate,g,pan=(0,0),f=150):
    q=a
    while q<b: u=(q-a)/max(.01,b-a); X.add(q,pfote(f*(.85+.4*rs.random())),g*(.7+.5*rs.random()),pan[0]+(pan[1]-pan[0])*u); q+=1/rate*(.75+.5*rs.random())
def bell_(f=430,k=1,dt=.20,d=.15):         # mehrmals bellen
    o=np.zeros(int((k*dt+.3)*SR))
    for i in range(k): x=wuff(f*(1+.05*rs.random()),d); a=int(i*dt*SR); o[a:a+len(x)]+=x*(1-.08*i)
    return o
def tief(f=170,d=.24): t=T(d); u=t/d; g=f*(1.22-.55*u); saw=2*((np.cumsum(g)/SR)%1)-1; y=np.tanh(2.4*(saw+.45*noise(d))); return fade((filt(y,'band',[190,720])*1.5+filt(y,'band',[900,1900])*.45)*np.sin(np.pi*np.minimum(1,u*1.05))**.55*.55,.004,.05)      # alter Hund
def raeder(d,f=620): t=T(d); return fade((filt(noise(d),'band',[260,1700])*.5*(.6+.4*np.sin(2*np.pi*11*t))+np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*7*t))*np.abs(np.sin(2*np.pi*3.6*t))**8*.10),.04,.08)     # Wagenraeder, eine quietscht
def kleber(): return fade(np.pad(klatsch()[:int(.2*SR)],(0,int(.15*SR)))*.9+np.pad(thud(.2,120),(0,int(.15*SR)))[:int(.35*SR)]*.5+np.pad(patsch(),(0,int(.26*SR)))[:int(.35*SR)]*.6,.0005,.05)
def aufkl(q,g=.5,m=0,pan=0): X.add(q-.10,whoosh(.13,True),g*.45,pan); X.add(q,kleber(),g,pan); D.add(q+.01,ting(88+m,.7),g*.42,pan)
def summer(d=.62): t=T(d); return fade(np.tanh(2.2*sum(2*((f*t)%1)-1 for f in (116.5,123.5,174.6)))*.16+.10*np.sin(2*np.pi*58*t),.006,.05)
def lampe_aus(): return fade(np.pad(tick(1500)*1.2,(0,int(.35*SR)))+np.pad(thud(.2,74),(0,int(.20*SR)))[:int(.40*SR)]*.8+np.pad(metall(420,.4),(0,int(.05*SR)))[:int(.40*SR)]*.18,.0005,.05)
def besen_(d=.42): t=T(d); return fade(filt(noise(d),'band',[1500,6800])*np.sin(np.pi*t/d)**1.6*(.75+.25*np.sin(2*np.pi*44*t))*.42,.03,.06)
def stock_(): return fade(np.pad(tick(1050)*1.0,(0,int(.15*SR)))+np.pad(thud(.16,190),(0,int(.04*SR)))[:int(.20*SR)]*.7,.0005,.03)
def zettel_(d=.5,rate=13): t=T(d); return fade(filt(noise(d),'band',[1900,8200])*np.abs(np.sin(np.pi*rate*t+rs.random()*3))**2.4*np.sin(np.pi*t/d)**.5*.40,.01,.04)
def hopp(q,g=.4,pan=0,f=105,s=0): X.add(q-.16,tuch(.12),g*.40,pan); (X.add(q,schnee(.14),g*1.1,pan) if s else X.add(q,pfote(f*1.2),g*1.1,pan)); X.add(q+.045,pfote(f),g*.9,pan); X.add(q,thud(.14,f),g*.55,pan)      # dreibeiniger Sprung auf die naechste Stufe
def plumps(q,g=.6,pan=0): X.add(q,thud(.34,72),g,pan); X.add(q,tuch(.24),g*.7,pan); X.add(q+.03,poof(.35),g*.45,pan); D.add(q,impact(.9,50,.06),g*.35,pan)
def seufz(d=.7,f=330): t=T(d); u=t/d; return fade((swp(f*(1.10-.42*u))*.28+filt(noise(d),'band',[500,2300])*.30)*np.sin(np.pi*u**.6)**1.1,.03,.12)
wd=lambda i,k: L[i]['words'][k][1]
hor=lambda a,b,n0,h,off=0: [a+off+(j+.62)/h for j in range(int((b-a-off)*h)+1) if a+off+(j+.62)/h<b]      # Aufsetzer beim Treppensteigen
# --- Umgebung: Halle (Raumton, Gemurmel), draussen (Wind, Voegel), Regen, Schnee ---
hal=an((0,S('14'),.40),(S('14'),S('17'),.30)); wind_=an((S('17'),S('19.5'),.5),(S('20'),S('21.4'),.5),(S('22'),S('22b'),.45),(S('22b'),S('22b.9'),.4),(S('22c'),S('24'),.45),(S('24'),END,.42),(S('22b.11'),S('22c'),.95))
A.b+=st(120,560)*(hal*.016)[:,None]; A.b+=st(170,800)*(wind_*(.6+.4*np.sin(2*np.pi*.33*t+1)*np.sin(2*np.pi*.47*t))*.030)[:,None]
mur=an((0,S('6'),.9),(S('7'),S('8'),.45),(S('12'),S('13')+.4,.6),(S('13')+.4,S('13')+1.2,.3))
A.b+=st(260,900)*(mur*(.55+.45*np.abs(np.sin(2*np.pi*2.7*t)*np.sin(2*np.pi*4.3*t+1)))*.014)[:,None]
for a,b,g in ((S('17')+.1,S('18.6'),.030),(S('20')+.1,S('21')+.6,.022),(S('21.4'),S('22'),.032),(S('22b'),S('22b.9'),.030),(S('24')+.2,END-.4,.030)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.9+1.4*rs.random()
for a,b,g in ((S('19.5'),S('20'),.34),(S('22b.9'),S('22b.11'),.34)): x=regenr(b-a+.06); A.add(a-.03,x,g,-.3); A.add(a-.03,np.roll(x,9000),g,.3)
[A.add(S('23')+.1+k*.62,grille(.5),.030,(-1)**k*.6) for k in range(7)]
# --- Uebergaenge ---
no=('1','1.8','2.10','3.4','4.4','4b','6','7.7','8.4','9s','9b','9c','11','13','14','16','17','17.5','18','18.2','18.6','19.5','20','21','21.4','21n','22b.9','22b.11','22h','23.6','25','26')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: ein Hund schiebt ein Kind im Einkaufswagen
X.add(.0,raeder(1.75),.40,-.1); [X.add(.05+k*.31,pfote(120),.26,-.3) for k in range(6)]; X.add(.08,bell_(360,2,.19),.34,-.25); D.add(.05,ting(88,.8),.12); X.add(.62,gicker(560,5),.12,.1); [X.add(.2+k*.21,metall(1500+300*(k%3),.12),.05,.1) for k in range(7)]
q=wd('1',11)-.02; X.add(q-.26,whoosh(.28,True),.34); X.add(q,kleber(),.95); D.add(q,impact(1.3,46,.2),.34); D.add(q+.02,ting(91,1.1),.26); D.add(q+.05,shimmer(1.2,88),.14); X.add(q+.34,bell_(400,1),.16,-.1)
# 2: die Reihe, dann gehen die Tueren auf
pfoten(3.4,4.9,7,.05,(-.5,.5)); [X.add(q_,quietsch(.08,520+90*k),.05,(-.4,.3,.6)[k]) for k,q_ in enumerate((3.55,4.1,4.62))]
q=S('2.10'); X.add(q,tuerb(),.46,-.1); D.add(q+.02,impact(1.3,48,.2),.22); pfoten(q+.10,7.12,16,.17,(-.3,.3)); [X.add(q_,bell_(f_,k_,.17),g_,p_) for q_,f_,k_,g_,p_ in ((5.34,300,2,.24,-.35),(5.92,520,2,.20,.35),(6.56,250,1,.24,-.1))]; X.add(5.6,hechel(1.4,5.2),.16,.1); X.add(6.24,creak(.22),.06,.3)
# 3: Zaehne und Geruch
X.add(7.34,slide(620,1050,.16),.10,.2); q=wd('3',3); X.add(q-.02,pop(500,1200,.08),.26); D.add(q+.02,ting(98,1.0),.20); D.add(q+.10,ting(103,.9),.12); X.add(7.40,klapper(.55,13,15),.10,.25); X.add(7.86,tick(2400),.10)
q=S('3.4'); [X.add(q+.02+k*.13,sniff(.12),.24,(-.35,.35)[k%2]) for k in range(4)]; X.add(q+.42,slide(500,1300,.14),.12,-.3); X.add(q+.62,winsel(980,.34),.26,-.3); X.add(q+.92,thud(.34,64),.80,-.2); X.add(q+.92,poof(.4),.34,-.2); D.add(q+.92,impact(1.1,42,.12),.26); [D.add(q+1.04+k*.11,ting(91+2*(k%3),.4),.07,(-1)**k*.3) for k in range(4)]; X.add(q+1.12,grille(.0) if 0 else tick(1900),.0)
# 4: der kleinste Hund und der groesste Kerl
pfoten(9.70,10.66,21,.11,(-.5,.2),330); X.add(9.92,quietsch(.08,1250),.12,-.2); q=wd('4',6)-.05; X.add(10.80,quietsch(.10,1180),.16,-.3); X.add(10.93,quietsch(.09,1420),.14,-.3); [X.add(q+dt,step(60),g_) for dt,g_ in ((0,.42),)]; D.add(q,impact(1.4,38,.06),.30); X.add(q+.42,gulp(),.20,.1)
q=S('4b'); X.add(q+.0,sprung(170),.14,-.1); X.add(q+.02,poof(.25),.14); aufkl(q+.42,.40,5); D.add(q+.05,shimmer(1.1,86),.13); X.add(q+.70,winsel(1500,.20),.12); X.add(q+.98,quietsch(.09,1500),.12)
# 5: jeder wird mit sechs gewaehlt
for k,q in enumerate((wd('5',1),wd('5',2),wd('5',3)+.06)): aufkl(q,.52,(0,4,7)[k],(-.4,0,.4)[k]); X.add(q-.06,sprung(140),.16,(-.4,0,.4)[k]); X.add(q+.08,wuff((330,410,480)[k]),.18,(-.4,0,.4)[k])
q=wd('5',5); [X.add(q+.41*(k+1),step(120),.20) for k in range(3)]; jubel(q+.05,14,.6,.05)
# 6: elf
q=S('6'); X.add(q-.03,bremse(.30),.24); X.add(q+.02,thud(.24,80),.40); X.add(16.62,quietsch(.16,300),.06); X.add(16.98,tick(2400),.10,-.4); X.add(17.10,tick(2200),.10,.4)
# 7: gekaemmt
[X.add(17.72+k*.225,stroh(.16),.16,.1) for k in range(4)]; q=S('7')+.62; D.add(q,ting(100,1.0),.24); D.add(q+.06,shimmer(.8,91),.12); q=S('7')+1.02; X.add(q,abzieh(.20),.16); X.add(q+.04,zettel_(.5),.30,-.2); X.add(q+.02,whoosh(.4,False),.14,-.3)
pfoten(S('7.7'),20.10,9,.16,(-.6,.6),120); q=wd('7',7); X.add(q+.02,runter(.24,520,230),.16)
# 8: Kunststuecke
[X.add(20.22+k*.21,boing(),.09) for k in range(5)]; [X.add(20.25+k*.42,slide(520,760,.16),.06,(-1)**k*.3) for k in range(2)]
q=S('8.4'); [(X.add(q+d_+.02,pop(300-30*k,560-50*k,.10),.42,(.4,0,-.4)[k]),X.add(q+d_+.05,stock_(),.24,(.4,0,-.4)[k])) for k,d_ in enumerate((0,.10,.20))]; X.add(q+.34,summer(.34),.42)
# 9: Wuerstchen
[X.add(q_,munch_(1),.0) for q_ in (22.6,)]; X.add(22.56,quietsch(.09,420),.12,-.2); X.add(22.74,quietsch(.09,480),.12,.2); X.add(23.10,sniff(.18),.14,-.6); X.add(23.28,sniff(.16),.14,.6)
q=wd('9',6)+.10; [(X.add(q+d_,pop(420+60*k,980),.30,(-.5,.5,-.25,.25)[k]),X.add(q+d_+.05,wuff((360,450,300,250)[k]),.22,(-.5,.5,-.25,.25)[k])) for k,d_ in enumerate((0,.12,.24,.36))]; X.add(q+.2,hechel(.75,6.),.20)
q=S('9s'); pfoten(q,q+1.05,34,.20,(-.3,.3),110); [X.add(q+.02+k*.135,step(105),.22) for k in range(8)]; X.add(q+.02,aaah(.62,640),.26); [X.add(q+dt,bell_(f_,2,.16),.24,p_) for dt,f_,p_ in ((.12,320,-.5),(.34,480,.5),(.55,260,-.2),(.72,410,.3))]; D.add(q,impact(1.2,40,.1),.20); X.add(q+.98,scheppern(.7,240),.10); X.add(q+1.0,thud(.3,70),.34); X.add(q+1.0,poof(.4),.24)
q=wd('9b',1)+.02; aufkl(q,.62,3,-.2); D.add(q+.06,shimmer(1.2,86),.14); pfoten(25.75,27.0,20,.10,(-.7,.7),260); X.add(26.05,quietsch(.10,900),.08,0); X.add(26.62,tick(2300),.10,.5); X.add(26.74,tick(2100),.09,.5); X.add(25.35,muh(.0) if 0 else hechel(1.2,4.6),.12,-.3)
# 9c: der Dackel drueckt den Abo-Knopf
q=wd('9c',5)+.03; pfoten(S('9c')+.05,S('9c')+.46,22,.18,(.8,.4),240); X.add(q-.62,sprung(190),.24,.3); X.add(q-.58,hoch(.40,420,1300),.13,.2); X.add(q,thud(.2,110),.60); X.add(q,tick(900),.6); X.add(q+.02,pop(300,640,.10),.40); D.add(q+.05,bell(88,1.8),.34); D.add(q+.22,bell(93,1.8),.28); D.add(q+.06,shimmer(1.4,91),.16); jubel(q+.08,16,.6,.05); X.add(q+.42,wuff(560),.22); X.add(q+.62,wuff(610),.18)
# 10: Walter kehrt
[X.add(S('10')+.15+k*.68,besen_(.46),.26,.35) for k in range(4)]; [X.add(S('10')+.15+k*.68+.34,besen_(.34),.16,.45) for k in range(3)]
# 11: das Schild
X.add(S('11')+.14,whoosh(.6,True,300,3000),.16,.2); q=S('11')+.76; X.add(q,thud(.14,140),.20,.2); D.add(q,ting(76,.8),.10); q=S('11.6'); X.add(q+.25,hoch(.24,320,760),.14,.2); X.add(q+.52,tick(1500),.14)
q=wd('11',11)-.02; X.add(q,summer(.66),.85); D.add(q,impact(1.2,42,.2),.30); X.add(q+.05,pfote(80),.3,-.5); pfoten(q+.05,q+.75,18,.16,(-.6,.6),100); X.add(q+.20,poof(.25),.26); X.add(q+.20,thud(.2,90),.42); X.add(q+.24,slide(900,300,.36),.14,.5)
# 12: heute oder nie
[D.add(S('12')+.15+k*.62,heart(),.30+.05*k) for k in range(4)]
# 13: einer nach dem anderen
for n_,p_ in zip(range(7),(.5,-.5,.7,-.8,-.3,-.6,.3)): q=S('13')+.30+n_*.27; X.add(q-.04,sprung(150+8*n_),.18,p_); X.add(q+.20,poof(.28),.26,p_); X.add(q+.20,pop(420*2**((14-2*n_)/12),980*2**((14-2*n_)/12)),.26,p_); (X.add(q+.02,wuff(300+45*(n_%4)),.15,p_) if n_%2==0 else None)
# 14: Lampe um Lampe
for k in range(4): q=wd('14',3)+(.42,.68,.94,1.20)[k]; X.add(q,lampe_aus(),.62-.04*k,(-.6,.6,-.35,.35)[k]); D.add(q,lampe_aus(),.30)
X.add(41.42,creak(.30),.05,-.3)
# 15: Tut mir leid
X.add(43.72,tuch(.22),.16,.2); X.add(43.90,patsch(),.10,.1); X.add(44.74,sniff(.24),.12,-.2); X.add(45.42,sniff(.20),.09,-.2)
# 16: tapp ... tapp (weit weg, draussen)
q=te_=L['16']['t1']; [ (D.add(q_,pfote(130),.30,-.3),D.add(q_+.05,dumpf(pfote(110)),.30,-.3),D.add(q_,dumpf(thud(.16,100)),.26,-.3)) for q_ in (S('16')+.02,q+.05,q+.56,q+1.02) if q_<S('17')-.05]; X.add(45.62,creak(.18),.0)
# 17: hinaus auf die Treppe
q=S('17'); X.add(q-.06,tuerb(),.40); X.add(q+.02,whoosh(.6,False,250,1800),.18); [X.add(q+.12+k*.22,step(130),.22,.15) for k in range(4)]; D.add(wd('17',3)-.02,impact(1.5,40,.05),.24); [D.add(q_,dumpf(pfote(120)),.34,0) for q_ in (49.55,50.02)]
q=S('17.5'); [hopp(q_,.46,.2) for q_ in hor(q,wd('17',11)+.06,44.9,1.35,.10)]; X.add(q+.55,hechel(2.2,3.4,1300),.34,.1); D.add(wd('17',11)-.02,impact(1.2,48,.04),.18)
# 18: alt, drei Beine, ausser Atem
X.add(S('18'),hechel(1.65,3.6,1300),.50); q=S('18.2')+.30+.55; hopp(q-.05,.62); q=wd('18',9)+.14; plumps(q,.72); X.add(q+.10,seufz(.75,300),.22); X.add(q+.62,hechel(.6,2.8,1100),.24)
# 19: Walter kennt ihn; Regen, Tuer zu
X.add(S('19')+.2,hechel(1.6,2.8,1100),.12,-.3); X.add(57.72,besen_(.3),.08,.4); q=S('19.5'); X.add(q-.02,tueren(),.34); X.add(q+.02,creak(.4),.10); X.add(wd('19',8)+.30,winsel(820,.42),.24); D.add(q+.05,impact(1.3,40,.04),.16); [X.add(q+.30+k*.42,creak(.16),.04) for k in range(4)]
# 20: was hat er im Maul
D.add(S('20')+.05,shimmer(1.6,81),.10); q=wd('20',7)-.05; X.add(q,zettel_(.45),.42); X.add(q+.10,whoosh(.28,True),.16); D.add(q+.34,impact(1.6,38,.03),.30); D.add(q+.36,ting(81,1.2),.14); D.add(q+.44,ting(88,1.2),.12)
# 21: das Namensschild von damals
[D.add(S('21')+.04+k*.55,heart(),.36) for k in range(2)]; X.add(S('21')+.05,zettel_(.5,16),.22); q=S('21.4'); X.add(q,rever(.0) if 0 else zettel_(1.2,9),.34,-.1); D.add(q+.0,shimmer(1.3,86),.14); [X.add(q+.1+k*.36,whoosh(.34,k%2==0,500,3000),.08,(-1)**k*.4) for k in range(4)]
q=S('21n')+.26; X.add(q,patsch(),.55); X.add(q,kleber(),.34); X.add(q+.02,quietsch(.09,700),.14); D.add(q+.42,shimmer(1.2,90),.16); D.add(q+.42,ting(93,1.),.16); X.add(q+.55,wuff(470),.24)
# 22: auf der Rueckseite: PICKED!
q=S('22')+.12; X.add(q,page(.26),.40); X.add(q+.30,tick(1300),.20); D.add(q+.32,impact(2.0,36,.03),.34); D.add(q+.33,ting(93,1.6),.20); D.add(q+.42,ting(97,1.6),.14); D.add(q+.34,shimmer(1.8,88),.18); X.add(q+1.30,sniff(.24),.12)
# 22b: Stufe zehn, zwanzig, dreissig
for i,T0,s_ in (('22b',wd('22b',8),0),('22b.9',wd('22b',10)+.08,0),('22b.11',wd('22b',12)+.10,1)):
    [hopp(q_,.42,.1,s=s_) for q_ in hor(S(i),T0-.05,0,1.9,(T0-S(i))%(1/1.9))]; plumps(T0+.12,.56); X.add(T0+.16,hechel(max(.2,.55),3.2,1200),.24)
[X.add(S('22b.9')+.05+k*.13,tropf(500+140*rs.random()),.05,rs.random()*1.4-.7) for k in range(7)]
# 22c: er hat nie aufgehoert zu klettern
[hopp(q_,.46) for q_ in hor(S('22c'),S('22h'),37.6,1.6)]; X.add(S('22c')+.05,hechel(1.5,3.2,1200),.26); D.add(S('22c'),impact(1.6,42,.02),.20)
q=S('22h'); X.add(q+.02,tuch(.34),.30); X.add(q+.10,thud(.18,95),.30); X.add(q+.30,winsel(1250,.26),.20); X.add(q+.62,wuff(420),.24); [X.add(q+.2+k*.145,tuch(.10),.12,(-1)**k*.3) for k in range(8)]; D.add(q+.05,shimmer(1.6,86),.16)
# 23: Abend; und dann: Stock, Raeder, Quietscheente
[X.add(S('23')+.3+k*.42,tuch(.14),.06,.2) for k in range(3)]; q=S('23.6'); [X.add(q+.20+k*.62,stock_(),.42,-.45) for k in range(5)]; [X.add(q+.34+k*.55,pfote(105),.24,-.4) for k in range(5)]; X.add(q+.1,raeder(2.7,720),.20,.45); [X.add(q+.45+k*.86,ente_(),.16,.1) for k in range(3)]; [hopp(q_,.16,.2) for q_ in (q+.5,q+1.3,q+2.1)]; D.add(q+.05,shimmer(2.2,81),.14); X.add(q+1.75,tief(210,.18),.14,-.3)
# 24: die Rampe
q=wd('24',6)-.02; [X.add(S('24')+.05+k*.23,klatsch() if 0 else stock_(),.0) for k in range(1)]; [(X.add(S('24')+.12+k*.24,thud(.12,150),.36,-.2),X.add(S('24')+.12+k*.24,metall(1150,.12),.20,-.2)) for k in range(3)]; X.add(q-.34,whoosh(.34,False,250,2600),.36); X.add(q,rumms(1.2,40),.62); X.add(q,thud(.4,62),.90); X.add(q+.01,karton(.24),.50); D.add(q,impact(1.8,38,.3),.40); X.add(q+.12,thud(.14,130),.30); X.add(q+.32,boing(),.22,.3); X.add(q+.34,pop(380,900),.30,.3); D.add(q+.36,ting(88,.9),.16,.3); [ (X.add(q+.62+k*.333,thud(.12,150),.34,-.1),X.add(q+.62+k*.333,metall(1150,.12),.20,-.1)) for k in range(3)]
# 25: sie kommen alle hoch
q=S('25'); X.add(q,raeder(1.9,680),.34,.2); pfoten(q+.02,q+2.0,15,.18,(.1,-.4),130); [X.add(q+.12+k*.42,ente_(),.24-.04*k,-.2) for k in range(4)]; X.add(q+.25,bell_(330,2,.18),.22,-.3); X.add(q+.92,rolle(.8),.18,-.4); X.add(q+1.20,wuff(520),.18,-.4); [X.add(q+1.35+k*.36,pfote(95),.30,.05) for k in range(2)]
# 26: Ich?
q=L['26']['t1']+.24; X.add(S('26')+.02,stock_(),.40,-.3); D.add(q-.40,heart(),.30); aufkl(q,.92,0,.15); D.add(q,impact(1.8,38,.05),.36); D.add(q+.06,ting(93,1.4),.22); D.add(q+.16,ting(97,1.4),.16); D.add(q+.05,shimmer(1.8,88),.18); X.add(q+.64,sniff(.24),.12,.2)
# 27: Du bist spaet dran. - Wuff.
q=L['27']['t1']; X.add(q+.05,tuch(.36),.28); X.add(q+.30,tief(168,.26),.62,-.2); D.add(q+.30,tief(168,.26),.10); D.add(q+.60,ting(88,1.4),.22); D.add(q+.68,ting(93,1.4),.18); D.add(q+.62,shimmer(1.8,86),.14); [X.add(q+.7+k*.24,tuch(.12),.09,(-1)**k*.3) for k in range(9)]; X.add(q+1.75,wuff(430),.12,.5); X.add(q+2.30,winsel(1250,.20),.08,.4)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
