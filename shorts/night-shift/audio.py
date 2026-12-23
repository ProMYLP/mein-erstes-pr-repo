import numpy as np, sys
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
SR=48000; BPM=136; B=60/BPM; END=56; N=int(SR*(END*B))+1; TAIL=SR*2
rs=np.random.default_rng(5)
def T(d): return np.arange(int(d*SR))/SR
def filt(x,kind,f,o=2): return sosfilt(butter(o,f,btype=kind,fs=SR,output='sos'),x)
def noise(d): return rs.standard_normal(int(d*SR))
def env(n,a=.003,d=.2,p=1.0): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d*p)
def fade(x,a=.003,r=.01): n=len(x); w=np.ones(n); A=max(1,int(a*SR)); R=max(1,int(r*SR)); w[:A]=np.linspace(0,1,A); w[-R:]*=np.linspace(1,0,R); return x*w
class Bus:
    def __init__(s): s.b=np.zeros((N+TAIL,2))
    def add(s,beat,x,g=1,pan=0):
        i=int(round(beat*B*SR)); 
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(s.b)-i)
        if n<=0: return
        l=np.cos((pan+1)*np.pi/4)*1.414; r=np.sin((pan+1)*np.pi/4)*1.414
        s.b[i:i+n,0]+=x[:n]*g*l; s.b[i:i+n,1]+=x[:n]*g*r
def nt(m): return 440*2**((m-69)/12)
def kick(d=.3): t=T(d); f=48+130*np.exp(-t/.028); return fade(np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.13))+.35*filt(noise(d),'high',2500)*np.exp(-t/.004))
def sub(m,d=.7,gl=5): t=T(d); f=nt(m)*(1+gl*.06*np.exp(-t/.03)); x=np.sin(2*np.pi*np.cumsum(f)/SR); return fade(np.tanh(3.2*x*np.exp(-t/(d*.55)))*.8,r=.03)
def clap(d=.22): t=T(d); e=sum(np.where(t>=o,np.exp(-(t-o)/.009),0) for o in (0,.011,.022))+1.2*np.where(t>=.03,np.exp(-(t-.03)/.07),0); return fade(filt(noise(d),'band',[900,4200])*e*.7)
def hat(d=.06,dec=.018): return fade(filt(noise(d),'high',7500)*np.exp(-T(d)/dec))
def sleigh(d=.16,a=1): t=T(d); x=filt(noise(d),'band',[5200,11000])*np.exp(-t/.035)*.7; 
def sleigh(d=.16):
    t=T(d); x=filt(noise(d),'band',[5200,11000])*np.exp(-t/.03)*.6
    for f in (4180,5240,6310,7460,8820): x=x+.16*np.sin(2*np.pi*f*t+rs.random()*6)*np.exp(-t/.05)
    return fade(x,a=.002)
def bell(m,d=1.1): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/dd) for r,a,dd in ((1,1,.42),(2.0,.35,.25),(2.76,.32,.16),(5.4,.16,.07))),a=.002,r=.05)*.5
def cow(m,d=.32): t=T(d); f=nt(m); x=np.sign(np.sin(2*np.pi*f*t))+.8*np.sign(np.sin(2*np.pi*f*1.503*t)); return fade(np.tanh(filt(x,'band',[f*.85,min(f*4.2,9000)])*1.4)*np.exp(-t/.11)*.6,a=.001)
def saw(f,t,ph=0): return 2*((f*t+ph)%1)-1
def stab(ms,d=.2,cut=3600): t=T(d); x=sum(saw(nt(m)*(1+q),t,rs.random()) for m in ms for q in (-.006,0,.006)); return fade(filt(x,'low',cut)*np.exp(-t/.1)*.11)
def bass(m,d=.2): t=T(d); return fade(np.tanh(1.6*filt(saw(nt(m),t)+.6*np.sin(2*np.pi*nt(m)*t),'low',620))*np.exp(-t/.16)*.6)
def whoosh(d=.32,up=True): t=T(d); u=t/d; x=noise(d); e=np.sin(np.pi*u**(1.7 if up else .6))**2; return fade((filt(x,'band',[500,2200])*(1-u)+filt(x,'band',[1800,7500])*u)*e*.8)
def impact(d=2.2): t=T(d); f=34+75*np.exp(-t/.09); return fade(np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.6))+.55*filt(noise(d),'low',2600)*np.exp(-t/.14)+.25*filt(noise(d),'high',3000)*np.exp(-t/.3),r=.3)
def thud(d=.25): t=T(d); f=70+90*np.exp(-t/.02); return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.06)+.3*filt(noise(d),'low',900)*np.exp(-t/.02))
def ting(d=.6,m=93): t=T(d); f=nt(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/dd) for r,a,dd in ((1,.5,.12),(1.51,.35,.08),(2.63,.3,.05),(4.1,.15,.03))),a=.001)
def rev(x,d=1.0,wet=.25,hp=300): 
    n=int(d*SR); t=np.arange(n)/SR; out=np.zeros_like(x)
    for c in (0,1): ir=filt(rs.standard_normal(n),'high',hp)*np.exp(-t/(d*.23)); ir/=np.sqrt((ir**2).sum()); out[:,c]=fftconvolve(x[:,c],ir)[:len(x)]
    return x+wet*out
# ---- Atem-Stimme "HUSS"/"HO": Quelle (Glottis + Rauschen) durch Formanten ----
def reson(x,f,bw): r=np.exp(-np.pi*bw/SR); th=2*np.pi*f/SR; a=[1,-2*r*np.cos(th),r*r]; return lfilter([ (1-r)*np.sqrt(1-2*r*np.cos(2*th)+r*r) ],a,x)
def glot(f): ph=np.cumsum(f)/SR%1; return np.where(ph<.6,np.sin(np.pi*ph/.6)**2,0)-.35
def vowel(src,F): return sum(g*reson(src,f,bw) for f,bw,g in F)
def huss(p=118,strain=1.0):
    dh,dv,ds=.075,.15,.2; n=int((dh+dv+ds)*SR); t=np.arange(n)/SR; seg=lambda a,b,r=.018: np.clip((t-a)/r,0,1)*np.clip((b-t)/r,0,1)
    f=p*(1+.16*np.exp(-np.maximum(t-dh,0)/.05))*(1+.012*np.cumsum(rs.standard_normal(n))/np.sqrt(np.arange(1,n+1)))
    F=((640,110,1.0),(1180,130,.75),(2450,190,.42),(3400,260,.22))
    h=vowel(rs.standard_normal(n),F)*seg(0,dh+.03,.03)*1.5
    v=(vowel(np.diff(glot(f),prepend=0)*9,F)*1.0+vowel(rs.standard_normal(n),F)*.55)*seg(dh,dh+dv,.02)
    s=(filt(rs.standard_normal(n),'band',[4600,9500],3)*.55)*seg(dh+dv-.03,n/SR,.045)*np.exp(-np.maximum(t-dh-dv,0)/.11)
    x=h/ (np.abs(h).max()+1e-9)*.4+v/(np.abs(v).max()+1e-9)*1.0+s/(np.abs(s).max()+1e-9)*.5
    return fade(np.tanh(1.7*strain*x)*.8,a=.004,r=.03)
def ho(p=96):
    d=.42; n=int(d*SR); t=np.arange(n)/SR; f=p*(1+.22*np.exp(-t/.07)-.08*t/d); w=t/d
    a=((560,90,1.0),(900,110,.8),(2350,180,.2),(3200,240,.1)); b=((430,80,1.0),(760,100,.7),(2300,180,.12),(3200,240,.06))
    s=np.diff(glot(f),prepend=0)*9; v=vowel(s,a)*(1-w)+vowel(s,b)*w; h=vowel(rs.standard_normal(n),a); e=np.clip((t-.045)/.03,0,1)*np.exp(-np.maximum(t-.14,0)/.13)
    x=v/np.abs(v).max()*e+.35*h/np.abs(h).max()*np.clip(t/.02,0,1)*np.exp(-t/.05); return fade(np.tanh(1.5*x)*.85,r=.04)
def glug(): d=.16; t=T(d); f=170+330*(t/d)**1.6; return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.clip(t/d,0,1))**.7,r=.02)*.9
def ahh(d=.45): n=int(d*SR); t=np.arange(n)/SR; F=((760,110,1),(1250,130,.6),(2500,200,.3)); v=vowel(np.diff(glot(135-38*t/d),prepend=0)*9,F)*.7+vowel(rs.standard_normal(n),F)*.8; return fade(v/np.abs(v).max()*np.sin(np.pi*np.clip(t/d,0,1))**.8,r=.08)*.55
def woo(p,d=.5): n=int(d*SR); t=np.arange(n)/SR; f=p*(1+.45*np.sin(np.pi*t/d)); F=((380,90,1),(850,110,.5),(2500,200,.15)); v=vowel(np.diff(glot(f),prepend=0)*9,F); return fade(v/np.abs(v).max()*np.sin(np.pi*t/d),r=.05)

party,train,sfx,vox=Bus(),Bus(),Bus(),Bus(); bells=Bus()
CH=[(60,64,67),(59,62,67),(57,60,64),(57,60,65)]; RT=[36,43,45,41]; ML=[[79,76,79,84],[83,79,74,79],[81,84,88,84],[81,77,81,84]]
def play_party(a,b,bus,bb,g=1,k=True):
    x=a
    while x<b-1e-6:
        i=int(x//2)%4; e=int(round((x%2)*2))
        bb.add(x,bell(ML[i][e]),.36*g,(-.3,.3)[e%2]); bb.add(x+.0,sleigh(),.34*g,.25); bb.add(x+.25,sleigh(),.16*g,-.25)
        if x%1==0:
            if k: bus.add(x,kick(),.95*g)
            if int(x)%2==1: bus.add(x,clap(),.5*g)
            bus.add(x+.5,stab(CH[i]),.95*g); bus.add(x+.5,hat(),.28*g); bus.add(x+.5,bass(RT[i]),.75*g)
        x+=.5
def play_train(a,b,hits,full=True,g=1):
    pat=[(0,69),(.75,69),(1.5,72),(2,76),(2.75,74),(3.25,72),(3.5,67)]
    x=a
    while x<b-1e-6:
        for o,m in pat:
            if x+o<b: train.add(x+o,cow(m),.30*g,.15)
        for o in np.arange(0,4,.25):
            if x+o<b: train.add(x+o,hat(.05,.012 if (o*4)%2 else .02),(.13 if (o*4)%2 else .22)*g,-.2)
        for o,m in ((0,33),(1.5,33),(3,31)):
            if x+o<b and full: train.add(x+o,sub(m,.62),.55*g)
        if x+2<b and full: train.add(x+2,clap(),.55*g)
        x+=4
    for h in hits: train.add(h,kick(.35),1.05*g)
for a,b in ((0,6),(12,16),(20,24),(30,34)): play_party(a,b,party,bells)
# gedaempfte Party von weitem waehrend der Hinterhof-Szenen
far=Bus(); farb=Bus()
for a,b in ((6,8),(16,18),(24,26),(34,36)): play_party(a,b,far,farb,.8)
farx=np.stack([filt(far.b[:,c]+farb.b[:,c]*.5,'low',420,3) for c in (0,1)],1)*.55
play_train(8,12,[8,9,10]); play_train(18,20,[],False,.8); play_train(26,30,[26,27,28]); play_train(36,40,[36,37,38]); play_train(44,48,[44,46]); play_train(48,52,[48,49,50]); play_train(52,56,[52,53,54])
for x in np.arange(48,56,.5): bells.add(x,bell([81,84,88,84,79,83,86,83][int(x*2)%8]),.26,(-.3,.3)[int(x*2)%2]); bells.add(x,sleigh(),.34,.2); bells.add(x+.25,sleigh(),.16,-.2)
for h in (44,): 
    for m,o in ((72,0),(76,.02),(79,.04),(84,.06),(88,.1)): bells.add(h+o,bell(m,1.8),.42)
    for o in np.arange(0,2.5,.25): bells.add(h+o,sleigh(),.4*np.exp(-o*.8),.2)
for a in (25,35):   # Wirbel vor dem Kraftakt
    for i,o in enumerate(np.arange(0,.99,.125)): train.add(a+o,clap(.1),.10+.04*i)
for a,ms in ((26,1),(36,1)): sfx.add(a-1,whoosh(B*1.0),.5)
for c in (12,16,20,24,30,34): sfx.add(c-.45,whoosh(.26),.5,(-.4,.4)[c%4==0])
sfx.add(6-.1,fade(np.sin(2*np.pi*np.cumsum(np.linspace(420,55,int(.3*SR)))/SR)*np.exp(-T(.3)/.16)),.5)  # Musik "faellt" weg
for i,h in enumerate((8,9,10,11,48,49,50,51)): sfx.add(h,thud(),.8); sfx.add(h,ting(.5,91+i%3),.22,-.3)
for i,h in enumerate((18,18.5,19)): sfx.add(h,glug(),.85)
sfx.add(19.45,ahh(),.4)
for h in (12.55,14.55): sfx.add(h,ting(.5,96),.42,-.2); sfx.add(h+.03,ting(.5,99),.32,.2)
for h in (26,27,28): sfx.add(h-.25,whoosh(.16),.4); sfx.add(h,impact(.7),.32); [sfx.add(h+o,sleigh(),.45,p) for o,p in ((.05,-.3),(.16,.3),(.3,0))]
for h in (36,37,38,52,53,54): sfx.add(h-.25,whoosh(.16),.4); sfx.add(h,impact(.7),.32); sfx.add(h+.12,thud(.18),.35)
# Stille vor der Aufloesung: Wind, Herzschlag, Anstieg
w=noise(4*B+.1); lf=.55+.45*np.sin(2*np.pi*.7*T(4*B+.1)); sfx.add(40,fade(filt(w,'band',[260,900])*lf,a=.05,r=.05),.22)
for h in (40.15,40.5,41.65,42,43.0,43.3): sfx.add(h,thud(.3),.8)
r=1.55*B; t=T(r); sfx.add(42.3,fade(filt(noise(r),'high',1500)*(t/r)**2.4*.5+np.sin(2*np.pi*np.cumsum(180+900*(t/r)**2)/SR)*(t/r)**2*.25,r=.004),.6)
sfx.add(44,impact(2.4),1.0)
for i,h in enumerate((8,9,10,26,27,28,36,37,38,52,53,54)): vox.add(h-.12,huss([122,116,108][i%3],[1,1.1,1.35][i%3]),[.8,.85,1.0][i%3])
for i,h in enumerate((48,49,50)): vox.add(h-.08,ho([104,99,90][i]),[.9,.95,1.1][i])
for i in range(16): sfx.add([.1,3.1,12.1,14.2,20.2,22.4,30.2,32.3][i%8]+rs.random()*.5,woo(260+rs.random()*230,.35+rs.random()*.25),.05,rs.random()*1.4-.7)
mus=party.b*.62+rev(bells.b,1.2,.3)*.7+rev(train.b,.5,.08)*.72+farx
fx=rev(sfx.b,1.4,.16); vx=rev(vox.b,.7,.16)
import scipy.io.wavfile as wf
def cut(x): x=x[:N].copy(); k=int(.02*SR); x[-k:]*=np.linspace(1,0,k)[:,None]; return x
for n,x in (('music',mus),('sfx',fx),('huss',vx)): x=cut(x); print(n,'Spitze %.2f RMS %.3f'%(np.abs(x).max(),np.sqrt((x**2).mean()))); wf.write(n+'.wav',SR,x.astype(np.float32))
