# Tonmischung 800-Jahre-Film.  python3 mix.py [-stems] -> audio/mix_final.wav
# Die Szenen melden ihre Geraeusche selbst (web/snds.json: Name, Zeit, Staerke); hier steht, wie jeder Name klingt.
import sys,subprocess; from mixlib import *
import re; from mixlib import _n; SN=json.load(open(P+'web/snds.json'))
def at(k):      # Zeitangabe wie in den Szenen: 'a1', 'a1:3', 'a1>.2', 'a1:3+.4'
    if not isinstance(k,str): return k
    m=re.match(r'^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',k); l=L[m[1]]; return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+float(m[4] or 0)
# Glocken und Glitzern liegen immer in der Tonart der Musik, die gerade laeuft (tonart.py)
exec(open(P+'tonart.py').read())      # SC: Stueck -> erlaubte Toene
SEG=[]; _m=music; music=lambda n,t0,t1,off,lu,fi=.05,fo=.6: SEG.append((t0,t1,n)); exec(open(P+'mix_m.py').read()); music=_m
def passend(m,t):
    for a,b,n in SEG:
        if a<t<b-.1 and n in SC and m%12 not in SC[n]: return min((x for x in range(m-4,m+5) if x%12 in SC[n]),key=lambda x:(abs(x-m),x))
    return m
# ---------- Helfer
V=lambda i,lv,t,a,b,pan=0,wet=0,**k: play(t,R(i,a,b,**k),lv,pan,wet)      # echte Aufnahme
pp=lambda t,st=0,lv=-27,pan=0: play(t,pop(st),lv,pan)
tt=lambda t,m=93,lv=-28,d=.9,pan=0,wet=.15: play(t,ting(passend(m,t),d),lv,pan,wet)
bb=lambda t,m=81,lv=-26,d=2.4,wet=.35: play(t,bell(passend(m,t),d),lv,0,wet)
glanz=lambda t,lv=-28,d=1.,m=86: [tt(t+i*d/7+rs.random()*.03,m+(0,2,5,7,9,12,14)[(i*3)%7],lv-(i%3)*2-i*.5,.7,(-1)**i*.4,.3) for i in range(7)]
def steps(rec,cuts,t0,t1,dt,lv,pan=0,wet=0,**k):      # Schritte aus einer Aufnahme reihum
    t,i=t0,0
    while t<t1-.05: a,b=cuts[i%len(cuts)]; V(rec,lv-rs.random()*2.5,t+rs.random()*.02,a,b,pan+(rs.random()-.5)*.2,wet,**k); t+=dt; i+=1
def mw(name,lv,t,wet=0,a=0,b=None,lp=None,rate=1.,fi=.002,fo=.08):      # kurzer Musik-Einwurf (Stereo) in den Geraeusche-Bus; lv = lauteste 60 ms
    x=wf.read(P+f'mus/{name}.wav')[1].astype(np.float64)/32768; x=x[int(a*SR):int(b*SR) if b else None]; m=x.mean(1); q=int(.06*SR); pk=np.sqrt(np.convolve(m**2,np.ones(q)/q,'same').max())+1e-9
    e_=np.nonzero(np.abs(m)>pk*.004)[0]; x=x[:e_[-1]+1] if len(e_) else x
    for c in (0,1):
        y=x[:,c]; y=filt(y,'low',lp) if lp else y; y=np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y) if rate!=1 else y; y=fade(y,fi,fo); i=int(round(t*SR)); n=min(len(y),len(X.b)-i); X.b[i:i+n,c]+=(y[:n]*db(lv)/pk).astype(F)
    LOG.append((round(t,2),lv))
@_n
def rustle(d=.6,k=1.): t=T(d); a=np.clip(filt(np.abs(noise(d)),'low',11)*2.6-.9,0,2)*np.sin(np.pi*(t/d)**.8)**.5; return fade(filt(noise(d),'band',[600*k,5200*k])*a,.02,.08)      # Stoff
@_n
def klonk(f=520): t=T(.32); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t/.02)+.35*np.sin(2*np.pi*f*.5*t))*np.exp(-t/.055)+.3*filt(noise(.32),'low',1200)*np.exp(-t/.01),.0008,.05)
@_n
def holzklopf(f=330): t=T(.30); return fade((np.sin(2*np.pi*f*t)*np.exp(-t/.040)+.55*np.sin(2*np.pi*f*2.32*t)*np.exp(-t/.020)+.28*np.sin(2*np.pi*f*4.1*t)*np.exp(-t/.010))+.45*filt(noise(.30),'band',[250,2600])*np.exp(-t/.006),.0006,.05)      # Holz auf Holz, hohl
@_n
def nassklopf(f=118): t=T(.5); return fade((np.sin(2*np.pi*f*t*(1+.12*np.exp(-t/.03)))*np.exp(-t/.10)+.6*np.sin(2*np.pi*f*2.32*t)*np.exp(-t/.045)+.25*np.sin(2*np.pi*f*4.1*t)*np.exp(-t/.02))+.5*filt(noise(.5),'band',[120,1100])*np.exp(-t/.018)+.18*filt(noise(.5),'band',[900,4200])*np.exp(-t/.05)*np.minimum(1,t/.02),.0008,.12)      # Flosse gegen eine schwere Tuer
@_n
def wirbel(d=1.2,f=190):      # Trommelwirbel
    o=np.zeros(int((d+.2)*SR)); q=0.
    while q<d: k=int(q*SR); x=(filt(noise(.10),'band',[1400,7000])*np.exp(-T(.10)/.022)*.8+swp(f+60*np.exp(-T(.10)/.01))*np.exp(-T(.10)/.03))*(.35+.65*(q/d)**1.4)*(.75+.25*rs.random()); o[k:k+len(x)]+=x[:len(o)-k]; q+=.047+rs.random()*.004
    return fade(o,.01,.1)
@_n
def troet(d=.75):      # Partytroete
    t=T(d); f=330*(1+.35*np.clip(t/.10,0,1)-.10*np.clip((t-d+.18)/.18,0,1))*(1+.012*np.sin(2*np.pi*27*t)); p=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(filt(np.tanh(3*p),'high',420),'low',4200)*(.8+.2*np.sin(2*np.pi*27*t)),.012,.05)
@_n
def psch(d=.7): t=T(d); return fade(filt(noise(d),'band',[2300,9000])*np.sin(np.pi*np.clip(t/d,0,1)**.45)**.7,.02,.14)      # Psst
@_n
def wal(noten,vib=3.2):      # die Meerjungfrau: tiefer, runder Ruf wie ein Wal
    f=[];
    for i,(m,d) in enumerate(noten): a=nt(noten[max(0,i-1)][0]); b=nt(m); u=np.clip(T(d)/min(.5,d*.7),0,1); f.append(a*(b/a)**(u*u*(3-2*u)))
    f=np.concatenate(f); t=np.arange(len(f))/SR; f=f*(1+.010*np.sin(2*np.pi*vib*t)); ph_=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph_)/k**1.9 for k in range(1,8)); x=x+.10*filt(noise(len(f)/SR+.001)[:len(f)],'band',[120,900])
    return fade(filt(x,'low',1500)*np.minimum(1,t/.25),.12,.6)
@_n
def sog(d=2.4): t=T(d); u=t/d; return fade(filt(noise(d),'band',[90,1500])*u**1.6*np.where(u<.93,1,(1-u)/.07)+.45*filt(noise(d),'band',[1200,6500])*u**2.6*np.where(u<.93,1,(1-u)/.07),.05,.03)      # das Meer zieht ab
@_n
def welle(d=2.6): t=T(d); u=t/d; return fade(filt(noise(d),'band',[70,1200])*np.sin(np.pi*u**.45)**1.2+.5*filt(noise(d),'band',[900,7000])*np.sin(np.pi*u**.6)**2,.02,.5)
@_n
def geist(d=2.6,m=57): t=T(d); return fade((sum(np.sin(2*np.pi*nt(m+k)*(1+.004*np.sin(2*np.pi*(.7+.2*i)*t))*t+i)*a for i,(k,a) in enumerate(((0,1),(1,.55),(13,.35),(18,.25))))+.5*filt(noise(d),'band',[300,1400])*(.5+.5*np.sin(2*np.pi*.8*t)))*np.sin(np.pi*(t/d)**.6),.25,.9)      # unheimlich, leise
HOLZ=[(.10,.32),(1.10,1.26),(2.14,2.30),(3.12,3.32),(4.34,4.54),(6.46,6.60),(7.28,7.48)]; SLIP=[(.08,.18),(.50,.62),(.88,1.0),(1.36,1.48),(1.86,1.96)]; SNOW=[(1.0,1.3),(1.66,2.1)]; LAUF=[(1.28,1.48),(1.60,1.95),(2.42,2.70),(2.84,3.12),(3.28,3.54),(3.70,3.84)]; KIES=[(.2,.62),(.9,1.3),(1.6,2.0),(2.3,2.72),(3.0,3.42)]
holz=lambda a,b,dt=.48,lv=-27,**k: steps(405112,HOLZ,a,b,dt,lv,**k); renn=lambda a,b,dt=.27,lv=-24,**k: steps(389658,LAUF,a,b,dt,lv,**k); kies=lambda a,b,dt=.42,lv=-27,**k: steps(419931,KIES,a,b,dt,lv,**k); slip=lambda a,b,dt=.36,lv=-30,**k: steps(388518,SLIP,a,b,dt,lv,**k)
klopfen=lambda t,lv=-15: V(412858,lv,t,1.36,1.95,0,.28,hp=70)
knarr=lambda t,lv=-26,a=.2,b=1.7,rate=1.: V(125956,lv,t,a,b,0,.3,rate=rate,fi=.06,fo=.25)
hit=lambda t,lv=-17: play(t,impact(1.5,42,.12),lv)
stamp=lambda t,lv=-17: (play(t,thud(.3,78),lv),V(406274,lv-5,t,0,.3,fo=.1))
gross=lambda t,lv=-15,r=1.: (V(212143,lv,t,0,1.35,0,.25,rate=r,fo=.3),play(t,thud(.5,58),lv-3))
poch=lambda t,lv=-13,f=118: (play(t,nassklopf(f),lv,0,.5,2.),play(t,thud(.45,52),lv-3,0,.25,2.),V(361030,lv-15,t+.015,0,.35,0,.2,hp=150))      # unten an der Tuer
KM=[(410559,0,.4),(176542,.06,.5),(428904,.86,1.5)]; MZ=((.22,.82),(1.48,2.18),(2.8,3.4),(3.98,4.32)); KAU=[(.28,.66),(.96,1.26),(1.64,1.92),(3.62,3.76),(6.02,6.34)]
kau=lambda t,lv=-25,n=4,dt=.32: [V(389655,lv-i,t+i*dt,*KAU[i%5],0,.03,hp=150) for i in range(n)]
kratz_=lambda t,lv=-25,n=3,dt=.13: [(play(t+i*dt+rs.random()*.02,scrib(.10+.05*rs.random()),lv-i*.4,(rs.random()-.5)*.3,.08),V(104008,lv-4,t+i*dt,.2+.12*(i%5),.34+.12*(i%5),0,.05,hp=900)) for i in range(n)]
def klingel(t,lv,d=1.2): V(389604,lv,t,.84,.84+d,0,.12,hp=300,fo=.12)      # altes Telefon
def sirene(t,lv,d=4.2,pan=0): V(315758,lv,t,.12,.12+d,pan,.1,hp=250,lp=5200,fi=.25,fo=1.4)
# ---------- Namen aus den Szenen: f(t, v = Lautstaerke-Versatz in dB, n = wievieltes Mal)
SF=dict(
 plopp=lambda t,v,n: pp(t,(0,3,5,7,10,2)[n%6],-25+v,(-.2,.2)[n%2]), kamera=lambda t,v,n: V(KM[n%3][0],-24+v,t,*KM[n%3][1:],(-.3,.3,0)[n%3]),
 herz=lambda t,v,n: (pp(t,7,-27+v),tt(t+.04,86,-27+v),tt(t+.16,90,-27+v)), stempel=lambda t,v,n: stamp(t,-17+v),
 glanz=lambda t,v,n: glanz(t,-28+v,1.2,81), harfe_glanz=lambda t,v,n: glanz(t,-27+v,1.4,79), ping=lambda t,v,n: bb(t,(86,81,88)[n%3],-26+v,1.6,.2),
 ping_h1=lambda t,v,n: tt(t,79,-24+v), ping_h2=lambda t,v,n: tt(t,83,-24+v), ping_h3=lambda t,v,n: tt(t,86,-24+v), ping_h4=lambda t,v,n: tt(t,91,-23+v), ping_tief=lambda t,v,n: bb(t,55,-22+v,3.6,.6),
 blatt=lambda t,v,n: play(t,page(.36),-25+v), karte=lambda t,v,n: (play(t,whoosh(.18),-28+v),play(t+.06,page(.2),-28+v)), karten14=lambda t,v,n: [(play(t+i*.085,page(.13),-28+v-(i%2)*1.5,(i-6.5)/9),pp(t+i*.085,(0,2,4,7,9)[i%5]+12*(i//5)*.5,-31+v,(i-6.5)/9)) for i in range(14)],
 blattern=lambda t,v,n: [play(t+i*.19,page(.26),-26+v-i) for i in range(4)], papier=lambda t,v,n: (play(t,rustle(.45,1.5),-27+v),play(t+.05,page(.3),-27+v)), zettel=lambda t,v,n: (play(t,page(.28),-25+v),play(t+.10,thud(.14,120),-24+v)),
 falsch=lambda t,v,n: play(t,buzz(.26),-26+v), schlag=lambda t,v,n: hit(t,-14+v), schlag_tief=lambda t,v,n: (play(t,impact(2.2,33,.05),-13+v),play(t,thud(.5,46),-17+v)), wusch=lambda t,v,n: play(t,whoosh(.36),-23+v),
 sprung=lambda t,v,n: play(t,boing(1.),-24+v), spannung=lambda t,v,n: play(t,swell(2.0,38),-24+v,0,.3), unheimlich=lambda t,v,n: play(t,geist(2.6,(57,56,52)[n%3]),-27+v,(-.2,.2)[n%2],.5,2.4),
 gong=lambda t,v,n: V(411370,-22+v,t,0,3.,0,.2,fo=1.2), gong_tief=lambda t,v,n: (V(411370,-20+v,t,0,3.1,0,.35,rate=.55,fo=1.6),play(t,impact(2.4,34,.03),-19+v)), chor=lambda t,v,n: mw('x_chor',-19+v,t,b=4.5,fo=1.6), held=lambda t,v,n: mw('x_held',-19+v,t),
 uhr=lambda t,v,n: play(t,clock((1250,1050)[n%2]),-24+v,0,.25), uhrlauf=lambda t,v,n: [play(t+.62*(1-(1-i/13)**1.7)*2.2,clock((1250,1050)[i%2]),-26+v-i*.3,0,.2) for i in range(13)],
 donner=lambda t,v,n: V(240791,-19+v,t,.78,4.0,0,hp=28,fi=.02,fo=1.6),
 pochen1=lambda t,v,n: poch(t,-13+v), pochen2=lambda t,v,n: [(poch(t+i*.30,-13+v-i) if t<at('k1') else (play(t+i*.30,holzklopf(300-8*i),-14+v-i,0,.4,1.6),V(402443,-22+v,t+i*.30,(.34,.74)[i],(.62,1.02)[i],0,.25))) for i in range(2)], pochen3=lambda t,v,n: [poch(t+i*.36,-12+v-i*.7,118-3*i) for i in range(3)],
 klopf_hell=lambda t,v,n: klopfen(t-.02,-19+v), tuer_auf=lambda t,v,n: (V(265024,-20+v,t,.30,.60),knarr(t+.05,-24+v,.2,2.4,.8)), kuehl_auf=lambda t,v,n: (V(265024,-22+v,t,.30,.60),play(t+.03,hah(1.1),-29+v)), glas_schieb=lambda t,v,n: (V(404477,-29+v,t+.02,.12,.34,.2),V(104008,-27+v,t,.2,1.0,0,.08,hp=700),V(416288,-31+v,t+.42,.24,.54,.3)),
 dose_auf=lambda t,v,n: (play(t,klonk(760),-25+v,0,.1),play(t+.05,rustle(.3,.8),-29+v),tt(t+.16,88,-29+v)), klick_ganz=lambda t,v,n: (play(t,klonk(900),-20+v,0,.2),play(t,tick(2100),-20+v),bb(t+.05,79,-22+v,3.,.5)),
 schuessel=lambda t,v,n: (V(365519,-22+v,t,.40,.62,0,.15),play(t,thud(.2,120),-23+v)), schluerf=lambda t,v,n: (V(320139,-23+v,t+.1,1.58,2.1),play(t,slide(700,1100,.22),-37+v)), kauen=lambda t,v,n: kau(t,-25+v,4), biss=lambda t,v,n: (V(400504,-21+v,t,.12,.68,0,.05,hp=120),kau(t+.7,-27+v,3)),
 magen=lambda t,v,n: play(t,growl(1.1),-19+v,0,.1), huhn=lambda t,v,n: V(155145,-20+v,t,8.12,8.70,0,.1,fo=.1), frosch=lambda t,v,n: V(251938,-20+v,t,.03,.48,0,.12,fo=.04),
 baer=lambda t,v,n: (V(410343,-18+v,t,.2,1.9,0,.15,rate=.82,fi=.05,fo=.5,hp=40),play(t+.05,growl(1.3),-22+v)), baer_au=lambda t,v,n: V(118969,-23+v,t,3.06,3.64,0,.12,rate=.72,fo=.15), klatsch=lambda t,v,n: (V(148995,-13+v,t-.01,.19,.45,0,.3),play(t,thud(.16,130),-19+v)),
 atem=lambda t,v,n: V(409743,-27+v,t,0,1.6,fi=.1,fo=.4), schnuef=lambda t,v,n: V(331449,-24+v,t,2.0,2.56,0,.08,hp=180), keuch=lambda t,v,n: [V(232472,-23+v-i,t+i*.62,(3.58,4.58,6.72)[i],(3.92,4.92,7.06)[i],0,.06,hp=150) for i in range(3)], seufz2=lambda t,v,n: (V(427722,-23+v,t,1.08,1.75,-.25,.1,rate=.80,fo=.2),V(427722,-24+v,t+.62,1.08,1.75,.25,.1,rate=1.08,fo=.2)),
 weinen=lambda t,v,n: V(172738,-26+v,t,4.50,6.74,0,.2,fi=.05,fo=.4,hp=200), weinen_leise=lambda t,v,n: V(368388,-31+v,t,3.06,4.95,0,.2,hp=200,fi=.05,fo=.3), schrei_mama=lambda t,v,n: (V(384213,-13+v,t-.02,1.94,3.32,0,.35,fi=.01,fo=.25,hp=300),),
 schnarch=lambda t,v,n: V(432996,-23+v,t,.4,1.8,.2,.12,rate=.85,lp=2600,fi=.1,fo=.3), schnarch_leise=lambda t,v,n: V(432996,-28+v,t,7.84,8.5,0,.1,lp=3000,fi=.1,fo=.2), lachen2=lambda t,v,n: V(399089,-25+v,t,.02,2.3,0,.12,fi=.04,fo=.7),
 fluester=lambda t,v,n: V(120666,-31+v,t,0,1.3,0,.25,hp=350,fi=.1,fo=.4), fluester_gib=lambda t,v,n: (V(120666,-24+v,t-.25,.9,2.5,0,1.,rate=.72,hp=250,fi=.1,fo=.5),play(t,geist(2.2,50),-28+v,0,.6,2.4)), psst=lambda t,v,n: play(t,psch(.75),-28+v), gerede=lambda t,v,n: [V(421168,-29+v,t+i*.55,.4+i*1.7,.85+i*1.7,(-.3,.3)[i%2],.05,hp=250,fo=.08) for i in range(4)],
 menge_oh=lambda t,v,n: V(397317,-25+v,t,.44,1.98,0,.25,fo=.4), jubel=lambda t,v,n: (V(397434,-25+v,t,.2,2.9,0,.1,fi=.05,fo=.8),V(102106,-29+v,t+.3,.4,3.0,.2,.15,fo=.8)), kinder=lambda t,v,n: V(190894,-26+v,t,9.86,12.4,0,.12,fi=.08,fo=.7,hp=250),
 kasse=lambda t,v,n: V((209578,351304)[n%2],-23+v,t,(.06,.50)[n%2],(.95,1.6)[n%2],0,.05,fo=.2), muenzen=lambda t,v,n: [V(391951,-22+v-i,t+i*.14,*MZ[i%4],(-1)**i*.3) for i in range(4)],
 graben=lambda t,v,n: V(422758,-20+v,t,.04,.98,0,.05,rate=.8), metall=lambda t,v,n: (play(t,klonk(300),-20+v,0,.12),V(426355,-22+v,t,0,.6,fo=.2)), metall3=lambda t,v,n: [(V(131879,-22+v-i,t+i*.17,(2.74,3.04,1.30)[i],(2.92,3.24,1.50)[i],(-.4,0,.4)[i],.15),tt(t+i*.17,(98,103,107)[i],-29+v,.5,(-.4,0,.4)[i])) for i in range(3)],
 holz_leise=lambda t,v,n: V(422756,-24+v,t,.02,.14,0,.25), knacks=lambda t,v,n: V(354103,-19+v,t,1.04,1.5,0,.05), kratzen=lambda t,v,n: kratz_(t,-25+v,4), kratzen_viel=lambda t,v,n: kratz_(t,-26+v,9,.115),
 schreiben_kurz=lambda t,v,n: V(387927,-24+v,t,2.32,3.5,.1,fo=.2), stift=lambda t,v,n: (play(t,tick(2400),-28+v),V(387927,-26+v,t+.08,.52,1.6,.1,fo=.2)), schwert=lambda t,v,n: (V(395264,-20+v,t,0,.66,0,.35,fo=.3),play(t,whoosh(.25),-26+v)), pfeil=lambda t,v,n: (play(t-.12,whoosh(.2,True,900,8000),-24+v),play(t+.05,holzklopf(420),-20+v,0,.2)),
 platsch=lambda t,v,n: V((361030,360942,402402)[n%3],-20+v,t,0,.7,0,.2), wasser_rein=lambda t,v,n: (V(419738,-28+v,t,1.,3.4,0,.15,hp=200,fi=.5,fo=1.),V(410792,-28+v,t+.4,.5,1.7,0,.1,fo=.3)), wasser_hand=lambda t,v,n: (V(361030,-24+v,t,0,.7,0,.2,fo=.25),V(410792,-28+v,t+.2,.5,1.7,.1,fo=.3)),
 blubb=lambda t,v,n: V(410792,-25+v,t,.5,1.7,fo=.2), blubb_gross=lambda t,v,n: V(411761,-21+v,t,*((8.44,9.7),(2.26,3.9),(9.8,11.3))[n%3],0,.1,rate=.8,fo=.35), tropfen_einz=lambda t,v,n: [V(418009,-24+v-i,t+i*.7,*((.27,.45),(1.10,1.25),(1.52,1.68))[i],(-.3,.2,0)[i],.4,hp=200) for i in range(3)], regen_kurz=lambda t,v,n: V(387225,-29+v,t,1.,3.6,0,0,fi=.3,fo=1.),
 meer_auf=lambda t,v,n: (play(t-.15,riser(.5,90,300),-25+v),play(t+.34,welle(2.3),-13+v,0,.25,2.0),V(240791,-17+v,t+.36,.78,3.1,0,hp=26,fi=.08,fo=1.6),play(t+.35,shimmer(2.2,79),-29+v,0,.5,2.2)), meer_tief=lambda t,v,n: play(t,wal(((38,1.1),(41,.8),(36,1.6)) if n%2==0 else ((41,.9),(38,1.5))),-22+v,.15,.8,2.6), meer_weg=lambda t,v,n: (play(t,sog(2.6),-15+v,0,.2,2.),play(t+.2,wal(((36,1.0),(43,1.2),(48,.9))),-24+v,.2,.8,2.6)),
 feuer_an=lambda t,v,n: (play(t,flame(1.3),-18+v,0,.1),play(t,thud(.4,60),-20+v),V(418274,-25+v,t+.2,.5,2.6,hp=200,fi=.1,fo=1.)), puff=lambda t,v,n: play(t,poof(.6),-21+v), troete=lambda t,v,n: play(t,troet(),-22+v,0,.12),
 loeschzug=lambda t,v,n: (sirene(t-.3,-23+v,4.0),[bb(t+i*.42,93,-31+v,.8,.1) for i in range(6)],V(401550,-31+v,t,.5,3.5,.2,fi=.3,fo=1.)), bus_hupe=lambda t,v,n: (V(433578,-20+v,t,0,.40,rate=.92),V(433578,-20+v,t+.3,0,.5,rate=.92)), bus_weg=lambda t,v,n: V(138247,-24+v,t,2.,6.,.1,fi=.2,fo=1.6), telefon=lambda t,v,n: (klingel(t-.35,-27+v,1.),klingel(t+1.0,-31+v,.8)), zug_fern=lambda t,v,n: V(188240,-29+v,t,.1,3.4,-.3,.35,lp=900,fi=.5,fo=1.4),
 schritte=lambda t,v,n: kies(t,t+1.7,.46,-26+v), schritte_socken=lambda t,v,n: slip(t,t+2.2,.46,-27+v,wet=.12), rennen=lambda t,v,n: renn(t,t+1.0,.2,-23+v), summen=lambda t,v,n: None,
 herzschlag=lambda t,v,n: [play(t+i*.86,heart(),-16+v-i*1.2) for i in range(2)], grille=lambda t,v,n: V(429181,-31+v,t,2.,4.6,.2,.1,hp=900,fi=.2,fo=.6),
 buch_zu=lambda t,v,n: (play(t,thud(.5,56),-15+v),play(t,page(.25),-24+v),play(t+.02,impact(1.2,40,.1),-24+v)))
# ---------- lange Geraeusche: f(a, b, v); alles, was nur Umgebung ist, steht in mix_amb.py
still_=lambda a,b,v: None
BD=dict(garten=still_,nacht_innen=still_,park=still_,wiese=still_,winter=still_,unterwasser=still_,meer_nacht=still_,stube_tag=still_,praxis=still_,buero=still_,kaffeehaus=still_,menge_leise=still_,feuer_klein=still_,auto=still_,
 regen=lambda a,b,v: bed(387225,a,b,-37+v,hp=150,fi=.4,fo=.6), tropfen=lambda a,b,v: [V(418009,-31+v,t_,*((.27,.45),(1.10,1.25),(1.52,1.68),(2.84,2.98))[i%4],(rs.random()-.5)*.8,.5,hp=200) for i,t_ in enumerate(np.arange(a+.4,b-.4,1.35))],
 feuer_gross=lambda a,b,v: bed(418274,a,b,-36+v,hp=120,fi=.3,fo=.4), kuehl_brumm=lambda a,b,v: bed(413566,a,b,-42+v,fi=.3,fo=.3), fernseher_leise=lambda a,b,v: V(421168,-35+v,a,.2,.2+min(b-a,7.5),0,.05,hp=700,lp=3200,fi=.2,fo=.3), schreiben_leise=lambda a,b,v: V(387927,-28+v,a,1.9,1.9+min(b-a,16),.1,0,fi=.1,fo=.4))
dbv=lambda g: 13*(g-.7)
cnt={}; miss=set()
if __name__=='__main__':
    for q in sorted(SN['sounds'],key=lambda q:q['at']):
        n=cnt[q['name']]=cnt.get(q['name'],-1)+1
        if q['name'] in SF: SF[q['name']](max(0,q['at']),dbv(q['g']),n)
        else: miss.add(q['name'])
    for q in SN['beds']:
        if q['b']-q['a']<.3: continue
        if q['name'] in BD: BD[q['name']](q['a'],q['b'],dbv(q['g']))
        else: miss.add(q['name'])
    if miss: print('OHNE KLANG:',sorted(miss))
    mw('x_titel',-18,at('a4>.75'))      # Titelkarte
    # ---------- Umgebung je Ort
    exec(open(P+'mix_amb.py').read())
    exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
