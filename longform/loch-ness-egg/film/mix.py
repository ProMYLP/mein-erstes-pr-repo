# Tonmischung Nessie-Film.  python3 mix.py [-stems] -> audio/mix_final.wav
# Die Szenen melden ihre Geraeusche selbst (web/snds.json: Name, Zeit, Staerke); hier steht, wie jeder Name klingt.
import sys,subprocess; from mixlib import *
import re; from mixlib import _n; SN=json.load(open(P+'web/snds.json'))
def at(k):      # Zeitangabe wie in den Szenen: 'a1', 'a1:3', 'a1>.2', 'a1:3+.4'
    if not isinstance(k,str): return k
    m=re.match(r'^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',k); l=L[m[1]]; return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+float(m[4] or 0)
# Glocken und Glitzern liegen immer in der Tonart der Musik, die gerade laeuft (alle Stuecke stehen in D oder G -> music.py)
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
def mw(name,lv,t,wet=0,a=0,b=None,lp=None,rate=1.,fi=.002,fo=.08,leise=None):      # kurzer Musik-Einwurf (Stereo) in den Geraeusche-Bus; lv = lauteste 60 ms
    x=wf.read(P+f'mus/{name}.wav')[1].astype(np.float64)/32768; x=x[int(a*SR):int(b*SR) if b else None]; m=x.mean(1); q=int(.06*SR); pk=np.sqrt(np.convolve(m**2,np.ones(q)/q,'same').max())+1e-9
    e_=np.nonzero(np.abs(m)>pk*.004)[0]; x=x[:e_[-1]+1] if len(e_) else x
    for c in (0,1):
        y=x[:,c]; y=filt(y,'low',lp) if lp else y; y=np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y) if rate!=1 else y; y=fade(y,fi,fo); y=y if leise is None else y*10**(leise[1]*np.clip((np.arange(len(y))/SR+t-leise[0]+.3)/.3,0,1)/20); i=int(round(t*SR)); n=min(len(y),len(X.b)-i); X.b[i:i+n,c]+=(y[:n]*db(lv)/pk).astype(F)
    LOG.append((round(t,2),lv))
@_n
def rustle(d=.6,k=1.): t=T(d); a=np.clip(filt(np.abs(noise(d)),'low',11)*2.6-.9,0,2)*np.sin(np.pi*(t/d)**.8)**.5; return fade(filt(noise(d),'band',[600*k,5200*k])*a,.02,.08)      # Stoff
@_n
def klonk(f=520): t=T(.32); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t/.02)+.35*np.sin(2*np.pi*f*.5*t))*np.exp(-t/.055)+.3*filt(noise(.32),'low',1200)*np.exp(-t/.01),.0008,.05)
@_n
def holzklopf(f=330): t=T(.30); return fade((np.sin(2*np.pi*f*t)*np.exp(-t/.040)+.55*np.sin(2*np.pi*f*2.32*t)*np.exp(-t/.020)+.28*np.sin(2*np.pi*f*4.1*t)*np.exp(-t/.010))+.45*filt(noise(.30),'band',[250,2600])*np.exp(-t/.006),.0006,.05)      # Holz auf Holz, hohl
@_n
def sonar(f=1180,d=2.2): t=T(d); return fade((np.sin(2*np.pi*f*t)+.12*np.sin(2*np.pi*2*f*t))*np.exp(-t/.33),.004,.3)
@_n
def tier(noten,vib=5.5,tief=0,rauh=.18):      # Nessies Gesang: gleitende Toene mit Mund-Klang.  noten=[(midi,dauer)…]
    f=[]; z=0
    for i,(m,d) in enumerate(noten): a=nt(noten[max(0,i-1)][0]); b=nt(m); u=np.clip(T(d)/min(.16,d*.6),0,1); f.append(a*(b/a)**(u*u*(3-2*u)))
    f=np.concatenate(f); t=np.arange(len(f))/SR; f=f*(1+.018*np.sin(2*np.pi*vib*t)*np.clip(t/.3,0,1)); ph_=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph_)/k**1.15 for k in range(1,14))
    m_=.5+.5*np.sin(2*np.pi*1.1*t-1.2); s_=2**(-tief/12); A1=filt(x,'band',[420*s_,980*s_]); A2=filt(x,'band',[1050*s_,1750*s_]); y=.55*filt(x,'low',500*s_)+1.2*A1*(.5+.5*m_)+.7*A2*m_+rauh*filt(noise(len(f)/SR+.001)[:len(f)],'band',[500*s_,2600*s_])*(.5+.5*np.sin(ph_))
    return fade(y*np.minimum(1,t/.05),.03,.18)
@_n
def troet(d=.75):      # Partytroete
    t=T(d); f=330*(1+.35*np.clip(t/.10,0,1)-.10*np.clip((t-d+.18)/.18,0,1))*(1+.012*np.sin(2*np.pi*27*t)); p=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(filt(np.tanh(3*p),'high',420),'low',4200)*(.8+.2*np.sin(2*np.pi*27*t)),.012,.05)
@_n
def wirbel(d=1.2,f=190):      # Trommelwirbel
    o=np.zeros(int((d+.2)*SR)); q=0.
    while q<d: k=int(q*SR); x=(filt(noise(.10),'band',[1400,7000])*np.exp(-T(.10)/.022)*.8+swp(f+60*np.exp(-T(.10)/.01))*np.exp(-T(.10)/.03))*(.35+.65*(q/d)**1.4)*(.75+.25*rs.random()); o[k:k+len(x)]+=x[:len(o)-k]; q+=.047+rs.random()*.004
    return fade(o,.01,.1)
@_n
def psch(d=.7): t=T(d); return fade(filt(noise(d),'band',[2300,9000])*np.sin(np.pi*np.clip(t/d,0,1)**.45)**.7,.02,.14)      # Psst
@_n
def rausch(d=.8): t=T(d); return fade(filt(noise(d),'band',[900,9000])*(.7+.3*np.sin(2*np.pi*50*t))*np.exp(-t/(d*.5)),.004,.1)      # Fernseher
@_n
def dampf(d=.16,k=1.): t=T(d); return fade(filt(noise(d),'band',[180*k,2400*k])*np.exp(-t/.05),.004,.05)
HOLZ=[(.10,.32),(1.10,1.26),(2.14,2.30),(3.12,3.32),(4.34,4.54),(6.46,6.60),(7.28,7.48)]; SLIP=[(.08,.18),(.50,.62),(.88,1.0),(1.36,1.48),(1.86,1.96)]; SNOW=[(1.0,1.3),(1.66,2.1)]; LAUF=[(1.28,1.48),(1.60,1.95),(2.42,2.70),(2.84,3.12),(3.28,3.54),(3.70,3.84)]; KIES=[(.2,.62),(.9,1.3),(1.6,2.0),(2.3,2.72),(3.0,3.42)]; NAGEL=[(.28,.46),(.76,.94),(1.32,1.5),(1.80,1.98),(2.20,2.38),(2.74,2.92),(3.24,3.42)]
schnee=lambda a,b,dt=.55,lv=-26,**k: steps(262699,SNOW,a,b,dt,lv,**k); holz=lambda a,b,dt=.48,lv=-27,**k: steps(405112,HOLZ,a,b,dt,lv,**k); renn=lambda a,b,dt=.27,lv=-24,**k: steps(389658,LAUF,a,b,dt,lv,**k); kies=lambda a,b,dt=.42,lv=-27,**k: steps(419931,KIES,a,b,dt,lv,**k); slip=lambda a,b,dt=.36,lv=-30,**k: steps(388518,SLIP,a,b,dt,lv,**k)
klopfen=lambda t,lv=-15: V(412858,lv,t,1.36,1.95,0,.28,hp=70)
knarr=lambda t,lv=-26,a=.2,b=1.7,rate=1.: V(125956,lv,t,a,b,0,.3,rate=rate,fi=.06,fo=.25)
hit=lambda t,lv=-17: play(t,impact(1.5,42,.12),lv)
stamp=lambda t,lv=-17: (play(t,thud(.3,78),lv),V(406274,lv-5,t,0,.3,fo=.1))
gross=lambda t,lv=-15,r=1.: (V(212143,lv,t,0,1.35,0,.25,rate=r,fo=.3),play(t,thud(.5,58),lv-3))
KM=[(410559,0,.4),(176542,.06,.5),(428904,.86,1.5)]; DU=[(240015,.18,.52),(240015,.60,.96),(379234,.68,.98)]; KU=[(233130,.80,2.55),(233127,.80,2.2),(233133,.82,1.96)]; HU=[(407839,.28,.8),(410493,1.55,2.1)]; MZ=((.22,.82),(1.48,2.18),(2.8,3.4),(3.98,4.32)); KN=[(263905,.0,.36),(263920,1.2,1.56),(263905,.48,.9),(263931,.2,.66)]
quak=lambda t,lv=-20,n=0,rate=.95,pan=0: V(DU[n%3][0],lv,t,*DU[n%3][1:],pan,.05,rate=rate)
BABY=[[(74,.22),(79,.34),(78,.5)],[(79,.26),(74,.24),(76,.55)],[(74,.18),(81,.42),(79,.45)]]; GROSS=[[(50,.5),(57,.7),(55,.9)],[(57,.45),(62,.7),(59,1.0)]]
# ---------- Namen aus den Szenen: f(t, v = Lautstaerke-Versatz in dB, n = wievieltes Mal)
SF=dict(
 plopp=lambda t,v,n: pp(t,(0,3,5,7,10,2)[n%6],-25+v,(-.2,.2)[n%2]),
 kamera=lambda t,v,n: V(KM[n%3][0],-24+v,t,*KM[n%3][1:],(-.3,.3,0)[n%3]),
 herz=lambda t,v,n: (pp(t,7,-27+v),tt(t+.04,86,-27+v),tt(t+.16,90,-27+v)),
 platsch=lambda t,v,n: V((361030,360942,402402)[n%3],-18+v,t,0,.7,0,.2), platsch_gross=lambda t,v,n: gross(t,-14+v), platsch_riesig=lambda t,v,n: (gross(t,-10+v,.78),hit(t,-13+v),V(240791,-22+v,t+.1,.78,3.,0,hp=28,fi=.05,fo=1.4)),
 uhr=lambda t,v,n: play(t,clock((1250,1050)[n%2]),-24+v,0,.25), ping=lambda t,v,n: play(t,sonar(),-24+v,0,.8,2.4),
 stempel=lambda t,v,n: stamp(t,-17+v), blatt=lambda t,v,n: play(t,page(.36),-25+v), karte=lambda t,v,n: (play(t,whoosh(.18),-28+v),play(t+.06,page(.2),-28+v)),
 sing_baby=lambda t,v,n: play(t,tier(BABY[n%3],6.5,-7,.12),-22+v,.1,.25), sing_nessie=lambda t,v,n: play(t,tier(GROSS[n%2],4.6,5,.2),-21+v,.1,.55,2.2), sing_fern=lambda t,v,n: play(t,filt(tier(GROSS[n%2],4.6,5,.2),'low',900),-26+v,.2,1.,2.6),
 wind_leise=lambda t,v,n: V(407010,-34+v,t,1,5.5,fi=1.,fo=1.6,lp=1800), wind_held=lambda t,v,n: V(407013,-25+v,t,1.,4.6,fi=.3,fo=1.4,lp=3500),
 wasser_sanft=lambda t,v,n: V(316579,-26+v,t,0,1.45,0,.15,fi=.12,fo=.5,lp=5000), menge=lambda t,v,n: V(399070,-30+v,t,1+n*2.1,3.2+n*2.1,0,.1,fi=.12,fo=.9), menge_oh=lambda t,v,n: V(397317,-25+v,t,.44,1.98,0,.25,fo=.4), jubel=lambda t,v,n: (V(397434,-25+v,t,.2,2.9,0,.1,fi=.05,fo=.8),V(102106,-29+v,t+.3,.4,3.0,.2,.15,fo=.8)),
 hammer=lambda t,v,n: V(420105,-20+v,t,*NAGEL[n%7],0,.1), nagel_raus=lambda t,v,n: (V(264154,-22+v,t,.05,.36,0,.1),play(t+.3,klonk(620),-24+v)), klopf=lambda t,v,n: klopfen(t-.02,-18+v),
 knock=lambda t,v,n: [(play(t+i*.62,holzklopf(330-8*i),-13+v-i*1.5,0,.55,1.9),V(402443,-22+v,t+i*.62,(.34,.74)[i],(.62,1.02)[i],0,.3)) for i in range(2)],
 ente=lambda t,v,n: quak(t,-20+v,n), enten=lambda t,v,n: [quak(t+q,-22+v-i%2,i,.9+.1*(i%3),(i%3-1)*.5) for i,q in enumerate((0,.34,.62,1.02,1.4))],
 zeitung=lambda t,v,n: (mw('x_zeitung',-20+v,t+.05),play(t,whoosh(.3),-28+v),V(332112,-24+v,t+.25,.04,.9,fo=.3)), quietsch=lambda t,v,n: V(148949,-27+v,t,(.66,1.7)[n%2],(1.5,2.6)[n%2],0,.12,hp=250,rate=1.25,fo=.1),
 kasse=lambda t,v,n: V((209578,351304)[n%2],-23+v,t,(.06,.50)[n%2],(.95,1.6)[n%2],0,.05,fo=.2), huesteln=lambda t,v,n: V(HU[n%2][0],-24+v,t,*HU[n%2][1:],0,.1),
 blubb=lambda t,v,n: V(410792,-25+v,t,.5,1.7,fo=.2), blubb_gross=lambda t,v,n: V(411761,-21+v,t,*((8.44,9.7),(2.26,3.9),(9.8,11.3))[n%3],0,.1,rate=.8,fo=.35),
 wusch=lambda t,v,n: play(t,whoosh(.36),-23+v), schlag=lambda t,v,n: hit(t,-14+v), stampf=lambda t,v,n: (play(t,thud(.4,60),-15+v),V(406274,-26+v,t,0,.3,fo=.1)),
 schreiben=lambda t,v,n: V(387927,-25+v,t,1.0,2.6,.1,fo=.2), zeichnen=lambda t,v,n: V(387927,-24+v,t,1.0,2.6,-.1,fo=.2), kreide=lambda t,v,n: [play(t+i*.16,scrib(.12),-27+v) for i in range(5)], pinsel=lambda t,v,n: [play(t+i*.3,rustle(.28,1.3),-27+v) for i in range(3)],
 glanz=lambda t,v,n: glanz(t,-28+v,1.2,81), harfe_glanz=lambda t,v,n: glanz(t,-27+v,1.4,79), spieluhr=lambda t,v,n: [tt(t+i*.26,m_,-26+v,1.,0,.35) for i,m_ in enumerate((86,90,93,91,90,86))],
 ei_riss=lambda t,v,n: [V(KN[(n+i)%4][0],-20+v-i,t+i*.28,*KN[(n+i)%4][1:],0,.15,rate=.8) for i in range(3)], ei_auf=lambda t,v,n: (V(144890,-20+v,t,1.04,1.7,0,.15,rate=1.2),pp(t+.12,5,-22+v)),
 dudel_quak=lambda t,v,n: mw('d_kurz',-20+v,t+.12,a=(0,.9)[n%2],b=(1.3,2.2)[n%2],fo=.12), dudel_vierzig=lambda t,v,n: mw('d_vierzig',-19+v,t+.25,b=2.1,fi=.02,fo=.35), dudel_fern=lambda t,v,n: mw('d_kind',-27+v,t,a=1.,b=4.5,lp=1300,fi=.3,fo=1.2), dudel_unterwasser=lambda t,v,n: mw('d_vierzig',-22+v,t,b=5.,lp=420,fi=.4,fo=1.4),
 chor=lambda t,v,n: mw('x_chor',-20+v,t,b=4.5,fo=1.6,leise=(L['k13']['t0']-.05,-15)), held=lambda t,v,n: mw('x_held',-19+v,t), tusch=lambda t,v,n: mw('tusch',-19+v,t,b=2.6,fo=.6), schreck=lambda t,v,n: mw('x_schock',-17+v,t), kuh_treppe=lambda t,v,n: (mw('x_kuh',-24+v,t),[V(KU[i][0],-24+v,t+q,*KU[i][1:],0,.1,rate=(1.,1.1,.92)[i],fo=.2) for i,q in enumerate((.1,1.0,1.9))]),
 zug=lambda t,v,n: (V(188240,-25+v,t,.1,2.4,-.1,.2,hp=350,fi=.05,fo=.6),[play(t+.2+i*.21,dampf(.16,1.+.1*(i%4==0)),-27+v-(0 if i%4==0 else 4),.1) for i in range(11)]),
 zaehne=lambda t,v,n: [V(400504,-24+v-i,t+i*.26,.1,.62,rate=.9) for i in range(2)], trommel=lambda t,v,n: [play(t+i*.3,thud(.35,82),-17+v) for i in range(3)], trommelwirbel=lambda t,v,n: play(t,wirbel(1.4),-23+v), troete=lambda t,v,n: play(t,troet(),-22+v,0,.12), gong=lambda t,v,n: V(411370,-22+v,t,0,3.,0,.2,fo=1.2),
 schritte=lambda t,v,n: kies(t,t+1.8,.45,-26+v), schritte_holz=lambda t,v,n: holz(t,t+2.2,.56,-23+v,wet=.15), schritte_schnee=lambda t,v,n: schnee(t,t+2.,.55,-26+v), schleichen=lambda t,v,n: slip(t,t+2.4,.34,-28+v,wet=.12), rennen=lambda t,v,n: renn(t,t+1.0,.2,-22+v), schaufel=lambda t,v,n: V(422758,-20+v,t,.04,.98,0,.05,rate=.8),
 motor=lambda t,v,n: V(394932,-30+v,t,.3,4.4,fi=.4,fo=1.2,lp=2500), bus_weg=lambda t,v,n: V(138247,-24+v,t,2.,6.,.1,fi=.2,fo=1.6), bus_hupe=lambda t,v,n: (V(433578,-20+v,t,0,.40,rate=.92),V(433578,-20+v,t+.3,0,.5,rate=.92)),
 moewe=lambda t,v,n: V((166710,174892)[n%2],-28+v,t,(.64,1.)[n%2],(3.2,3.4)[n%2],.3,.2,fi=.05,fo=.8,hp=500), moewe_tot=lambda t,v,n: (V(166710,-25+v,t,.64,1.2,hp=500,fo=.1),play(t+.35,slide(900,210,.7),-25+v),play(t+1.05,thud(.25,95),-20+v)),
 metall=lambda t,v,n: (play(t,klonk(300),-20+v,0,.12),V(426355,-22+v,t,0,.6,fo=.2)), maus=lambda t,v,n: V(143125,-25+v,t,(6.22,7.6)[n%2],(7.4,8.8)[n%2],0,.08,hp=900,fo=.1), pferd=lambda t,v,n: V(397236,-21+v,t,1.94,2.42,0,.1), loewe=lambda t,v,n: V(410343,-20+v,t,.2,1.9,0,.15,fi=.05,fo=.5,hp=45),
 hippo=lambda t,v,n: play(t,growl(.8),-20+v,0,.1), kaffee=lambda t,v,n: V(419738,-26+v,t,1.,2.4,hp=200,fo=.2), lachen=lambda t,v,n: V((399089,416703)[n%2],-24+v,t,.02,2.4,(-.2,.2)[n%2],.1,fo=.5), muenzen=lambda t,v,n: [V(391951,-22+v-i,t+i*.14,*MZ[i%4],(-1)**i*.3) for i in range(4)],
 holz_leise=lambda t,v,n: V(422756,-24+v,t,.02,.14,0,.25), holz_quietsch=lambda t,v,n: knarr(t,-25+v), holz_bruch=lambda t,v,n: (V(144890,-17+v,t,1.04,1.7,0,.1),play(t+.02,thud(.35,75),-18+v)), kasten_zu=lambda t,v,n: (play(t,thud(.35,88),-17+v,0,.2),play(t+.02,holzklopf(210),-20+v,0,.2)),
 glocke=lambda t,v,n: bb(t,(81,74,86)[n%3],-24+v,3.), glocke9=lambda t,v,n: [bb(t+i*.85,69,-25+v-i*3,3.2,.6) for i in range(2)], fuellen=lambda t,v,n: V(419738,-26+v,t,1.,2.8,hp=200,fi=.1,fo=.3),
 tropfen=lambda t,v,n: V(418009,-23+v,t,.27,.45,0,.4,hp=200), stricken=lambda t,v,n: [play(t+i*.17,ting((105,103)[i%2],.12),-35+v) for i in range(10)], schnarch=lambda t,v,n: V(432996,-26+v,t,.4,1.8,.2,.15,rate=.8,lp=2500,fi=.1,fo=.3), schluerf=lambda t,v,n: (V(320139,-25+v,t+.1,0,.5),play(t,slide(700,1100,.22),-36+v)),
 schalter=lambda t,v,n: (play(t,klonk(1500+n*60),-25+v,(-.5,.4,-.1,.6,-.3,.2)[n%6]),V(402443,-30+v,t,.34,.5)), ruf=lambda t,v,n: play(t,slide(330,520,.5),-34+v), oma_ruf=lambda t,v,n: (play(t,slide(380,900,.7),-27+v),play(t,whoosh(.7),-26+v)), psst=lambda t,v,n: play(t,psch(.75),-28+v), prost=lambda t,v,n: V(131879,-19+v,t,1.30,1.95,0,.15),
 nachrichten=lambda t,v,n: None, knirsch=lambda t,v,n: (V(144890,-16+v,t,1.04,1.7),V(406251,-20+v,t+.03,1.44,2.3,hp=300),play(t,thud(.3,70),-15+v)), knacks=lambda t,v,n: V(354103,-19+v,t,1.04,1.5,0,.05), klappe=lambda t,v,n: (V(265003,-20+v,t,.34,.6,0,.15),play(t,tick(1900),-20+v)),
 ladenglocke=lambda t,v,n: (V(192761,-22+v,t,.06,.62,0,.3),tt(t+.02,98,-27+v,1.2),tt(t+.2,93,-29+v,1.2)), feuerwerk=lambda t,v,n: (V(404436,-24+v,t,5.94,6.2,0,.2),V(404436,-19+v,t+.5,8.76,9.3,0,.5),play(t+.5,poof(.7),-24+v)), fernseher=lambda t,v,n: (play(t,klonk(800),-24+v),play(t+.04,rausch(.9),-29+v)), fenster_auf=lambda t,v,n: (V(406190,-21+v,t,3.98,4.6,fo=.1),play(t+.08,holzklopf(260),-19+v),play(t+.2,holzklopf(240),-21+v)),
 donner=lambda t,v,n: V(240791,-20+v,t,.78,4.0,0,hp=28,fi=.02,fo=1.6), aufzieh=lambda t,v,n: (V(414260,-24+v,t,.32,.80),V(414260,-24+v,t+.55,1.24,1.74)), buch_zu=lambda t,v,n: (play(t,thud(.5,56),-15+v),play(t,page(.25),-24+v),play(t+.02,impact(1.2,40,.1),-24+v)))
# ---------- lange Geraeusche: f(a, b, v); alles, was nur Umgebung ist, steht in mix_amb.py
still_=lambda a,b,v: None
BD=dict(nacht_see=still_,unterwasser=still_,see_ufer=still_,nacht_innen=still_,kamin=still_,wiese=still_,wasser_dunkel=still_,sonar_raum=still_,menge_leise=still_,laden_luft=still_,dorf_luft=still_,dachboden_luft=still_,
 auto=lambda a,b,v: (bed(401550,a,b,-36+v,fi=.25,fo=.15),bed(433866,a,b,-41+v,off=3.,end=10.,fi=.3,fo=.15)))
dbv=lambda g: 13*(g-.7)
cnt={}; miss=set()
for q in sorted(SN['sounds'],key=lambda q:q['at']):
    n=cnt[q['name']]=cnt.get(q['name'],-1)+1
    if q['name'] in SF: SF[q['name']](max(0,q['at']),dbv(q['g']),n)
    else: miss.add(q['name'])
for q in SN['beds']:
    if q['b']-q['a']<.3: continue
    if q['name'] in BD: BD[q['name']](q['a'],q['b'],dbv(q['g']))
    else: miss.add(q['name'])
if miss: print('OHNE KLANG:',sorted(miss))
mw('x_titel',-18,at('a6>1.25'))      # Titelkarte
mw('x_fail',-21,at('g5>-.55')); mw('x_titel',-19,at('l5>8.35'))      # der Fuss vom Schirmstaender; Buch geht zu
# ---------- Umgebung je Ort
exec(open(P+'mix_amb.py').read())
exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
