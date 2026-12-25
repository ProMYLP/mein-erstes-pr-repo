# Tonmischung Eiszapfen-Film.  python3 mix.py [-stems] -> audio/mix_final.wav
# Die Szenen melden ihre Geraeusche selbst (web/snds.json: Name, Zeit, Staerke); hier steht, wie jeder Name klingt.
import sys,subprocess; from mixlib import *
import re; from mixlib import _n; SN=json.load(open(P+'web/snds.json'))
def at(k):      # Zeitangabe wie in den Szenen: 'a1', 'a1:3', 'a1>.2', 'a1:3+.4'
    if not isinstance(k,str): return k
    m=re.match(r'^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',k); l=L[m[1]]; return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+float(m[4] or 0)
# Glocken und Glitzern liegen immer in der Tonart der Musik, die gerade laeuft
DD={2,4,6,7,9,11,1}; DP={2,4,6,9,11}; DMI={2,5,7,9,0}; GD={7,9,11,0,2,4,6}; CD={0,2,4,5,7,9,11}; FD={5,7,9,10,0,2,4}; IS={2,3,7,9,0}
SC={'limo':{2,4,5,7,9,11,0},'spann':{2,9},'regeln':GD,'einsam':FD,'geist':IS,'koto':{2,4,7,9,11},'thema1':DP,'thema2':DP,'thema3':DP,'yuki':DMI,'wiege':DP,'winter':GD,'fenster':DMI,'fruehling':DP,'hitze':{9,11,0,2,4,6,7},'jagd':{9,11,0,2,4,5,8},'eiswagen':CD,'flucht':CD,'berg':{2,4,5,7,9,10,0},'opfer':DP,'leer':DP,'sturm':DMI,'still':DP,'hoffnung':DP,'schluss':DP,'ende':DP}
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
def mw(name,lv,t,wet=0,a=0,b=None,lp=None,rate=1.):      # kurzer Musik-Einwurf (Stereo) in den Geraeusche-Bus; lv = lauteste 60 ms
    x=wf.read(P+f'mus/{name}.wav')[1].astype(np.float64)/32768; x=x[int(a*SR):int(b*SR) if b else None]; m=x.mean(1); q=int(.06*SR); pk=np.sqrt(np.convolve(m**2,np.ones(q)/q,'same').max())+1e-9
    e_=np.nonzero(np.abs(m)>pk*.004)[0]; x=x[:e_[-1]+1] if len(e_) else x
    for c in (0,1):
        y=x[:,c]; y=filt(y,'low',lp) if lp else y; y=np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y) if rate!=1 else y; y=fade(y,.002,.08); i=int(round(t*SR)); n=min(len(y),len(X.b)-i); X.b[i:i+n,c]+=(y[:n]*db(lv)/pk).astype(F)
    LOG.append((round(t,2),lv))
@_n
def rustle(d=.6,k=1.): t=T(d); a=np.clip(filt(np.abs(noise(d)),'low',11)*2.6-.9,0,2)*np.sin(np.pi*(t/d)**.8)**.5; return fade(filt(noise(d),'band',[600*k,5200*k])*a,.02,.08)      # Stoff
@_n
def klonk(f=520): t=T(.32); return fade((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t/.02)+.35*np.sin(2*np.pi*f*.5*t))*np.exp(-t/.055)+.3*filt(noise(.32),'low',1200)*np.exp(-t/.01),.0008,.05)
@_n
def pfiff(d=.55): t=T(d); return fade(np.sin(2*np.pi*(2750*t)+ (260/34)*np.sin(2*np.pi*34*t))*(.75+.25*np.sin(2*np.pi*34*t))+.12*filt(noise(d),'band',[2000,6000]),.012,.06)      # Trillerpfeife
@_n
def ausgeh(d=1.1,f0=210,f1=38): t=T(d); f=f0*(f1/f0)**((t/d)**.8); return fade((swp(f)+.5*swp(2*f)+.25*swp(3*f))*(1-t/d)**.7,.01,.2)      # Strom faellt aus
@_n
def frostk(d=.9):      # Frost waechst: feines Knistern, das heller wird
    o=np.zeros(int(d*SR))
    for i in range(60): u=rs.random(); k=int(u*(d-.03)*SR); x=filt(noise(.018),'high',2500+u*4500)*np.exp(-T(.018)/.003)*(.3+.7*rs.random()); o[k:k+len(x)]+=x[:len(o)-k]
    return o+.25*filt(noise(d),'high',7000)*np.sin(np.pi*T(d)/d)**2
@_n
def matsch(d=.3): t=T(d); return fade(filt(noise(d),'band',[220,1500])*np.abs(np.sin(2*np.pi*(17+30*t)*t))**2*np.sin(np.pi*(t/d)**.6)+.5*swp(260-170*t/d)*np.exp(-t/.1),.008,.05)
def drops(t0,t1,lv,dt=(.35,.8),wet=.45):      # einzelne Tropfen in wechselndem Abstand
    t=t0+.1
    while t<t1-.05: tropf(t,lv-rs.random()*4,wet=wet,pan=(rs.random()-.5)*.6); t+=dt[0]+rs.random()*(dt[1]-dt[0])
TR=[(.27,.42),(.71,.86),(1.11,1.22),(1.53,1.64),(1.95,2.08),(2.85,2.95)]; _tn=[0]
def tropf(t,lv=-26,wet=.4,pan=0,rate=1.): a,b=TR[_tn[0]%len(TR)]; _tn[0]+=1; V(418009,lv,t,a-.01,b+.03,pan,wet,rate=rate*(.92+.16*rs.random()),hp=200,fo=.03)
SNOW=[(1.0,1.3),(1.66,2.1)]; HOLZ=[(.02,.12),(.50,.60)]; LAUF=[(1.28,1.48),(1.60,1.95),(2.42,2.70),(2.84,3.12),(3.28,3.54),(3.70,3.84)]; MUD=[(.92,1.3),(1.94,2.36),(3.12,3.36),(3.82,4.3)]
schnee=lambda a,b,dt=.55,lv=-26,**k: steps(262699,SNOW,a,b,dt,lv,**k); holz=lambda a,b,dt=.42,lv=-27,**k: steps(422756,HOLZ,a,b,dt,lv,**k); renn=lambda a,b,dt=.27,lv=-24,**k: steps(389658,LAUF,a,b,dt,lv,**k); gras=lambda a,b,dt=.3,lv=-27,**k: steps(30934,MUD,a,b,dt,lv,**k)
klopfen=lambda t,lv=-15,k=0: V((412858,426372)[0],lv,t,1.36,1.95,0,.28,hp=70)
knarr=lambda t,lv=-26,a=.2,b=1.7,rate=1.: V(125956,lv,t,a,b,0,.3,rate=rate,fi=.06,fo=.25)
hit=lambda t,lv=-17: play(t,impact(1.5,42,.12),lv)
stamp=lambda t,lv=-17: (play(t,thud(.3,78),lv),V(406274,lv-5,t,0,.3,fo=.1))
KL=[(380273,0,.5),(119917,1.76,2.35),(406251,1.44,2.3)]; KN=[(263905,.0,.36),(263920,1.2,1.56),(263905,.48,.9),(263931,.2,.66)]
# ---------- Namen aus den Szenen: f(t, v = Lautstaerke-Versatz in dB, n = wievieltes Mal)
SF=dict(
 freezer=lambda t,v,n: (V(265024,-20+v,t,.18,.62,0,.05),play(t+.12,hah(.9),-33+v),V(200978,-37+v,t+.1,3,4.6,fi=.3,fo=.7)),
 tuer_zu=lambda t,v,n: (V(11582,-15+v,t,.30,.62,0,.12),play(t,thud(.28,64),-20+v)),
 schreck=lambda t,v,n: mw('schock',-17+v,t),
 plopp=lambda t,v,n: pp(t,(0,3,5,7,10,2)[n%6],-25+v,(-.2,.2)[n%2]),
 tropfen=lambda t,v,n: (tropf(t,-21+v,.5),play(t,pop(14+(n%3)*2,.07),-33+v,0,.4)),
 eis_klirr=lambda t,v,n: V(KL[n%3][0],-19+v,t,KL[n%3][1],KL[n%3][2],0,.1,hp=300),
 platsch=lambda t,v,n: V((361030,360942,402402)[n%3],-18+v,t,0,.7,0,.2),
 klopf_glas=lambda t,v,n: [V(427389,-20+v-i,t+i*.17,*GT,0,.15,rate=1.0+.02*i) for i in range(3)],
 tick=lambda t,v,n: play(t,clock((1250,1080)[n%2]),-24+v,0,.12), tick_tief=lambda t,v,n: play(t,clock((700,620)[n%2]),-23+v,0,.35,2.2),
 schlag=lambda t,v,n: hit(t,-14+v), zeitlupe=lambda t,v,n: (play(t,whoosh(1.5,False,120,1500),-24+v),play(t,drone(1.7,33),-26+v)),
 sauer=lambda t,v,n: (play(t,slide(520,1500,.26),-28+v),tt(t+.25,98,-28+v,.5)),
 blatt=lambda t,v,n: play(t,page(.36),-25+v), kamera=lambda t,v,n: V(*KAM[n%len(KAM)][:1],-25+v,t,*KAM[n%len(KAM)][1:]),
 stempel=lambda t,v,n: stamp(t,-17+v), falsch=lambda t,v,n: play(t,buzz(),-26+v), schluck=lambda t,v,n: V(320139,-24+v,t,*SCHL),
 stift=lambda t,v,n: play(t,scrib(.55),-28+v), strom=lambda t,v,n: V(396240,-25+v,t,.12,.95,hp=400),
 uhrlauf=lambda t,v,n: [play(t+1.15*(1-(1-i/13)**1.7),clock((1500,1300)[i%2]),-27+v-abs(i-6)*.4) for i in range(13)],
 zauber=lambda t,v,n: glanz(t,-28+v,1.3,81), glitzer=lambda t,v,n: glanz(t,-29+v,.8,86),
 wind=lambda t,v,n: V(407013,-29+v,t,1.0+n*3,4.2+n*3,0,0,fi=.5,fo=1.2,lp=2500), wind_leise=lambda t,v,n: V(407010,-34+v,t,1,5.5,fi=1.,fo=1.6,lp=1800), windstoss=lambda t,v,n: V(407013,-19+v,t,3.,6.2,fi=.12,fo=1.6),
 toaster=lambda t,v,n: (V(340534,-22+v,t,.10,.30),play(t,klonk(300),-25+v),V(153283,-25+v,t+.06,.03,1.04,0,.05)),
 eis_knack=lambda t,v,n: V(KN[n%4][0],-20+v,t,KN[n%4][1],KN[n%4][2],0,.12),
 uhr=lambda t,v,n: [play(t+i*.5,clock((1250,1050)[i%2]),-29+v,0,.25) for i in range(5)],
 traurig=lambda t,v,n: mw('x_traurig',-23+v,t), fail=lambda t,v,n: mw('x_fail',-20+v,t), geige=lambda t,v,n: mw('x_geige',-18+v,t), grusel=lambda t,v,n: mw('x_grusel',-18+v,t), chor=lambda t,v,n: mw('x_chor',-19+v,t), chor_leise=lambda t,v,n: mw('x_chor2',-23+v,t), koto=lambda t,v,n: mw('x_koto',-21+v,t), fanfare=lambda t,v,n: mw('x_held',-19+v,t),
 klopf=lambda t,v,n: klopfen(t-.02,-14+v), tuer=lambda t,v,n: (V(264154,-27+v,t,.05,.2),knarr(t+.05,-26+v,.2,1.6,1.05)), tuer_auf=lambda t,v,n: (V(265024,-18+v,t,.18,.62),hit(t+.05,-23+v)),
 fluester=lambda t,v,n: V(120666,-31+v,t,0,1.5,.2,.8,fi=.1,fo=.4), herz=lambda t,v,n: (pp(t,7,-27+v),tt(t+.04,86,-27+v),tt(t+.16,90,-27+v)),
 tasse=lambda t,v,n: V(131879,-25+v,t,1.30,1.95), papier=lambda t,v,n: play(t,page(.5),-26+v), wasser=lambda t,v,n: V(406695,-29+v,t,1.0,4.6,0,.1,fi=.25,fo=.7,hp=150),
 duck=lambda t,v,n: V(240015,-20+v,t,.19,.52,rate=.95), ding=lambda t,v,n: tt(t,(93,95,98)[n%3],-25+v,1.1),
 rennen=lambda t,v,n: renn(t,t+1.0,.2,-22+v), krach=lambda t,v,n: (V(420356,-20+v,t,0,.58),V(426355,-24+v,t+.05,*TOPF)), haken=lambda t,v,n: V(340534,-22+v,t,.11,.30,0,.1),
 rutsche=lambda t,v,n: (play(t,whoosh(1.1,False,300,6000),-23+v),schnee(t+.1,t+.9,.2,-32+v)), jubel=lambda t,v,n: V(340962,-26+v,t,2+n*4,4.6+n*4,0,.1,fi=.08,fo=.9), wusch=lambda t,v,n: play(t,whoosh(.36),-23+v),
 frost=lambda t,v,n: (play(t,frostk(1.),-27+v),glanz(t+.2,-34+v,.8,93)), clonk=lambda t,v,n: (play(t,klonk(430),-17+v,0,.12),V(133851,-23+v,t,1.46,1.62)),
 ofen=lambda t,v,n: (play(t,poof(.6),-22+v),V(405754,-26+v,t+.05,.9,2.2,fo=.5)), zaehne=lambda t,v,n: play(t,chatter(1.),-26+v), zittern=lambda t,v,n: play(t,chatter(.7),-30+v), heiss=lambda t,v,n: V(405755,-27+v,t,1.4,2.6,fo=.4),
 winken=lambda t,v,n: play(t,whoosh(.2),-32+v), herzschlag=lambda t,v,n: [play(t+i*.82,heart(),-17+v-i) for i in range(2)], karte=lambda t,v,n: (play(t,whoosh(.18),-28+v),play(t+.06,page(.2),-28+v)),
 hauch=lambda t,v,n: play(t,hah(1.1),-25+v,0,.15), quietsch=lambda t,v,n: V(148949,-27+v,t,(.66,1.7)[n%2],(1.5,2.6)[n%2],0,.12,hp=250,rate=1.25,fo=.1), vorhang=lambda t,v,n: V(345102,-20+v,t,.8,1.62,0,.05),
 schritte=lambda t,v,n: (schnee(t,t+1.9,.55,-26+v) if t<at('g1') else holz(t,t+1.5,.45,-24+v,wet=.2)),
 sprung=lambda t,v,n: play(t,boing(1.1+.15*n),-28+v), glocke=lambda t,v,n: bb(t,(81,74,86)[n%3],-24+v,3.),
 kalender=lambda t,v,n: V(10394,-24+v,t,.2,.62,fo=.1), schmatz=lambda t,v,n: play(t,matsch(.34),-24+v), plopp_schuh=lambda t,v,n: (play(t,matsch(.2),-24+v),play(t+.12,pop(-10,.16),-17+v)),
 aus=lambda t,v,n: (play(t,klonk(240),-20+v),play(t+.02,ausgeh(1.2),-24+v)), blubb=lambda t,v,n: V(410792,-25+v,t,.5,1.7,fo=.2),
 box_auf=lambda t,v,n: (V(265024,-22+v,t,.30,.60),play(t+.03,hah(1.1),-29+v),glanz(t+.1,-34+v,.7,90)), fischklatsch=lambda t,v,n: (V(166963,-15+v,t,0,.38,rate=.8,hp=120),play(t,matsch(.18),-21+v),play(t,thud(.2,90),-20+v)),
 wischer=lambda t,v,n: (V(50903,-24+v,t,2.24,3.24),V(50903,-26+v,t+1.,5.54,6.5)), hupe=lambda t,v,n: (V(433578,-18+v,t,0,.40,rate=1.12),V(433578,-18+v,t+.3,0,.44,rate=1.12)),
 konfetti=lambda t,v,n: (pp(t,-4,-18+v),play(t,poof(.5),-24+v),glanz(t+.08,-28+v,.9,88)), pfeife=lambda t,v,n: (play(t,pfiff(.35),-27+v),play(t+.42,pfiff(.6),-26+v)),
 motor_tot=lambda t,v,n: (V(385935,-15+v,t,0,.40),V(385935,-20+v,t+.45,0,.36,rate=.85),V(385935,-24+v,t+.8,0,.36,rate=.72),play(t+.85,poof(.8),-24+v),play(t+.2,ausgeh(1.4,150,30),-25+v),mw('eiswagen',-26+v,t-.1,a=ph(132,0),b=ph(132,3),rate=.8)),
 rad=lambda t,v,n: [play(t+.55*(1-(.72**i))/.28*.5,klonk(700+i*25),-26+v-i*1.6) for i in range(8)],
 atmen=lambda t,v,n: [play(t+i*.42,hah(.32,i%2),-29+v) for i in range(6)], atmen_leise=lambda t,v,n: [play(t+i*1.5,hah(1.1,i%2),-38+v) for i in range(3)],
 schneeschritt=lambda t,v,n: V(262699,-15+v,t,1.0,1.42,0,.12), schritte_schnee1=lambda t,v,n: schnee(t,t+1.6,.6,-27+v),
 leiter=lambda t,v,n: (V(188204,-29+v,t,3.0,3.8),V(422756,-28+v,t+.3,.02,.12)), schieb=lambda t,v,n: V(406190,-27+v,t,.5,1.5,fo=.2), zischen=lambda t,v,n: V(405754,-22+v,t,.9,2.3,fo=.5),
 fenster=lambda t,v,n: (V(406190,-20+v,t,3.98,4.7,fo=.1),play(t+.3,thud(.35,60),-18+v),V(133851,-20+v,t+.3,1.46,1.66,0,.3)), rascheln=lambda t,v,n: play(t,rustle(.7,(1.,1.15,.85)[n%3]),-24+v),
 setzen=lambda t,v,n: (play(t,rustle(.5,.8),-28+v),play(t+.2,thud(.3,62),-21+v)), wringen=lambda t,v,n: (V(79390,-24+v,t,(0,.8,1.3)[n%3],(.9,1.7,2.4)[n%3],fo=.15,hp=200),V(419738,-29+v,t+.3,*GIESS)),
 teller=lambda t,v,n: V(325254,-25+v,t,2.26,2.7), stoss=lambda t,v,n: (play(t,thud(.2,92),-22+v),play(t,rustle(.3),-30+v)), buch_zu=lambda t,v,n: (play(t,thud(.5,56),-15+v),play(t,page(.25),-24+v),play(t+.02,impact(1.2,40,.1),-24+v)))
KAM=[(410559,0,.4)]; SCHL=(0,.5); TOPF=(0,.6); GT=(0,.3); GIESS=(1,2.4); exec(open(P+'mix_cut.py').read())      # genaue Schnitte aus snd/ev.py
# ---------- lange Geraeusche: f(a, b, v)
def jingle(a,b,v,fern=(1.,0.),tempo=1.):      # Eiswagen-Lautsprecher: enges Band, von fern nach nah
    x=wf.read(P+'mus/eiswagen.wav')[1].astype(np.float64).mean(1)/32768; n=int((b-a)*SR); x=x[:n]; q=np.tanh(filt(filt(x,'high',500),'low',4200)*3); q/=np.sqrt((q**2).mean())+1e-9; f0,f1=fern; u=np.linspace(0,1,len(q)); far=f0+(f1-f0)*u; dull=filt(q,'low',1300); y=q*(1-far)+dull*far; g=db(-31+v)*10**(-far*9/20); y=fade(y*g,.05,.12); l,r=room(y,1.2); i=int(a*SR); m=min(len(y),len(X.b)-i); X.b[i:i+m,0]+=(y[:m]+l[:m]*(.25+.5*far[:m])).astype(F); X.b[i:i+m,1]+=(y[:m]*.8+r[:m]*(.25+.5*far[:m])).astype(F); LOG.append((a,-31+v))
BD=dict(
 brumm=lambda a,b,v: bed(413566,a,b,-37+v,hp=70,lp=2600,fi=.15,fo=.05), fliegen=lambda a,b,v: play(a,fly(b-a),-33+v,.3), tropf=lambda a,b,v: drops(a,b,-26+v), zikaden=lambda a,b,v: (bed(243044,a,b,-41+v,hp=700,fi=.4,fo=.4),bed(20062,a,b,-46+v,hp=2500,fi=.6,fo=.5)),
 rennen=lambda a,b,v: (renn(a,b,.24,-23+v),renn(a+.11,b,.19,-28+v,rate=1.25)), schmatzen=lambda a,b,v: [V(400504,-25+v-rs.random()*4,t_,.1,.62,(rs.random()-.5)*.9,rate=.85+.4*rs.random()) for t_ in np.arange(a,b-.3,.33)], wasser=lambda a,b,v: bed(276279,a,b,-36+v,hp=300,fi=.1,fo=.3),
 eiswagen=lambda a,b,v: None if a>at('g12') else jingle(a,b,v+4,(1.,.35) if a<at('g11') else (.2,.2)), schnarchen=lambda a,b,v: [V(432996,-24+v,t_,.4,1.8,.2,lp=2500,fi=.1,fo=.3) for t_ in np.arange(a,b-1.,2.6)], motor=lambda a,b,v: (bed(401550,a,b,-33+v,fi=.2,fo=.05),bed(433866,a,b,-38+v,off=3.,end=10.,fi=.3,fo=.05)),
 kinder=lambda a,b,v: (bed(340962,a,b,-33+v,hp=250,fi=.2,fo=.5),renn(a,b,.13,-32+v)), laufen=lambda a,b,v: gras(a,b,.26,-24+v), wind=lambda a,b,v: bed(407010,a,b,-42+v,fi=.6,fo=.8), schritte_schnee=lambda a,b,v: schnee(a,b,.72,-26+v), sturm=lambda a,b,v: (bed(407013,a,b,-33+v,fi=.5,fo=.25),bed(256862,a,b,-41+v,hp=180,fi=.8,fo=.25)),
 giessen=lambda a,b,v: bed(419738,a,b,-35+v,hp=200,off=1.,end=20.,fi=.2,fo=.3), generator=lambda a,b,v: bed(367175,a,b,-38+v,hp=80,fi=.1,fo=.4))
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
mw('x_titel',-18,at('a6>.08'))      # Titelkarte: der Schlussakkord faellt auf 'DON'T DRINK!'
# ---------- Umgebung je Ort
exec(open(P+'mix_amb.py').read())
exec(open(P+'mix_m.py').read()); exec(open(P+'mix_end.py').read())
