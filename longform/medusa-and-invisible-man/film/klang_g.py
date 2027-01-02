# Geraeusche nur fuer den Herbst-Film (wird in mix.py nach SF und BD geladen)
@_n
def gewachsen(d=.75,k=1.): t=T(d); u=t/d; return fade(.8*np.sin(2*np.pi*np.cumsum(150*k*(1+3.2*u**1.6))/SR)*np.sin(np.pi*u**.7)**1.2*(.55+.45*np.sign(np.sin(2*np.pi*(9+16*u)*t)))+.5*filt(noise(d),'band',[500,3600])*u**.8*np.exp(-((u-.62)/.3)**2),.02,.12)      # Holz knarzt, etwas schiebt sich hoch
@_n
def verwelkt(d=.9): t=T(d); u=t/d; return fade(.55*np.sin(2*np.pi*np.cumsum(430*(1-.62*u**.7))/SR)*np.exp(-u*2.2)*(1+.25*np.sin(2*np.pi*6.5*t))+.6*filt(noise(d),'band',[1400,6200])*np.exp(-((u-.35)/.26)**2)*.5,.01,.25)      # sinkt zusammen
@_n
def hickser(k=1.): t=T(.20); f=np.where(t<.055,260+4200*t,490-900*(t-.055))*k; x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4+np.sin(2*np.pi*np.cumsum(f)/SR); return fade(filt(x,'band',[380*k,2300*k])*np.where(t<.085,1,np.exp(-(t-.085)/.012))+.5*filt(noise(.20),'band',[900,3200])*np.exp(-t/.012),.004,.03)
@_n
def gummiknall(): t=T(.34); q=np.where(t<.16,(t/.16)**2,0); return fade(.32*np.sin(2*np.pi*np.cumsum(520+900*(t/.16)**1.5*(t<.16))/SR)*q*(.6+.4*np.sign(np.sin(2*np.pi*62*t)))+1.3*np.where(t>=.17,np.exp(-(t-.17)/.018),0)*filt(noise(.34),'band',[700,6800])+.9*np.where(t>=.17,np.exp(-(t-.17)/.05),0)*np.sin(2*np.pi*190*t),.02,.05)      # dehnen, dehnen, FLAPP
@_n
def trillerpfeife(d=.62): t=T(d); m=1+.5*np.sign(np.sin(2*np.pi*31*t)); return fade((np.sin(2*np.pi*2790*t)+.7*np.sin(2*np.pi*3010*t))*m*.5+.22*filt(noise(d),'band',[2200,4200])*m,.02,.05)
@_n
def fluegel(d,f=610.): t=T(d); w=f*(1+.05*np.sin(2*np.pi*.7*t)+.03*np.sin(2*np.pi*2.3*t+1)); ph_=2*np.pi*np.cumsum(w)/SR; return fade(np.sin(ph_)+.6*np.sin(2*ph_)+.4*np.sin(3*ph_)+.2*np.sin(5*ph_),.15,.2)
@_n
def brabbel(d,f0=108,s=7):      # ein Onkel erzaehlt: Silben ohne Worte
    r=np.random.default_rng(s); x=np.zeros(int(d*SR)); q=.02
    while q<d-.16:
        l=r.uniform(.10,.20); n=int(l*SR); t=np.arange(n)/SR; f=f0*(1+r.uniform(-.14,.2))*(1-.25*t/l); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(p*k)/k**.7 for k in range(1,22)); F1,F2=r.choice([300,450,600,720]),r.choice([850,1150,1500,1900]); y=filt(y,'band',[F1*.75,F1*1.35])+.45*filt(y,'band',[F2*.85,F2*1.2]); y=y/np.abs(y).max()*np.sin(np.pi*t/l)**.6*r.uniform(.6,1.); i=int(q*SR); x[i:i+n]+=y[:len(x)-i]; q+=l*r.uniform(.85,1.05)+(r.uniform(.16,.34) if r.random()<.14 else 0)
    return fade(x,.05,.3)
@_n
def blasen(): t=T(.16); return fade(np.sin(2*np.pi*np.cumsum(330+3000*t)/SR)*np.exp(-t/.05),.006,.05)
def grossklatsch(t,lv,i=0,pan=0,wet=.12,r=.82): a,b=((.07,.20),(.27,.36),(1.39,1.50),(1.93,2.04),(2.29,2.36))[i%5]; V(411059,lv,t,a,b,pan,wet,rate=r*(.94+.03*(i%5)),hp=80,fo=.05)
hopser=lambda t,lv,k=0,pan=0: (V(382275,lv,t,*((.60,.96),(1.22,1.56),(1.82,2.06),(2.40,2.74),(3.64,3.88),(6.06,6.40),(6.68,7.0),(7.30,7.7))[k%8],pan,.06,rate=.97+.02*(k%4),hp=70,fi=.01,fo=.08))      # ein Schritt im Schnee
SF.update(
 asche=lambda t,v,n: (play(t,rustle(.7,1.5),-25+v),play(t+.05,poof(.6),-29+v)), wuchs=lambda t,v,n: (play(t,gewachsen(.75,(1.,1.25,1.12,1.5,.8,1.35,1.,.9,.62,1.1)[n%10]),-23+v,0,.08),play(t+.1,rustle(.6,1.1),-27+v),[pp(t+.22+i*.10,(0,4,7,12)[i]+(n%3),-30+v-i*.5,(-1)**i*.25) for i in range(4)]),
 welken=lambda t,v,n: (play(t,verwelkt(.9),-25+v,(-.15,.15)[n%2],.12),play(t+.12,rustle(.5,.8),-29+v)), pinsel=lambda t,v,n: [play(t+i*.30,filt(psch(.26),'band',[900,5200]),-29+v-i,(-.25,.25)[i%2],.05) for i in range(3)], kamera=lambda t,v,n: V(410559,-21+v,t,0.,1.05,0,.12,hp=200,fo=.25),
 welle=lambda t,v,n: (play(t,welle(1.7),-28+v,(-.2,.2)[n%2],.1),V(425074,-30+v,t,2.0,3.6,0,.05,hp=150,fi=.3,fo=.9)),
 streich_gruselig=lambda t,v,n: mw('x_grusel1',-21+v,t,b=1.7,fo=.8), klinge=lambda t,v,n: play(t,stahl(1.8),-25+v,.1,.3,2.), blubb=lambda t,v,n: V(395280,-24+v,t,1.36,1.72,0,.1,rate=.8,fo=.06), miau=lambda t,v,n: V(372900,-22+v,t,0.,.55,.15,.12,hp=200,fo=.06), waschen_kurz=lambda t,v,n: V(190914,-25+v,t,1.14,2.3,0,.1,hp=180,fi=.02,fo=.25),
 hamster_quiek=lambda t,v,n: (V(240015,-26+v,t,.20,.50,.1,.12,rate=(1.45,.52)[n%2],hp=(500,120)[n%2],fo=.05),V(240015,-27+v,t+(.16,.52)[n%2],.62,.92,.1,.12,rate=(1.6,.45)[n%2],hp=(500,120)[n%2],fo=.05)), knall_klein=lambda t,v,n: (play(t,impact(1.2,72,.10),-16+v),V(406251,-22+v,t,1.44,2.2,.1,.15,fo=.2),[play(t+.06+i*.07,klonk(760+130*(i%4)),-26+v-i,(-1)**i*.35,.15) for i in range(6)]),
 gummi=lambda t,v,n: play(t-.17,gummiknall(),-19+v,(.15,-.15,0)[n%3],.10), pfeife=lambda t,v,n: (play(t,trillerpfeife(.30),-27+v,0,.25),play(t+.36,trillerpfeife(.62),-26+v,0,.25)), kleb=lambda t,v,n: (play(t,tick(1700),-24+v),play(t+.02,klonk(300),-28+v),play(t+.075,page(.09),-29+v)),
 hupe=lambda t,v,n: ((V(433578,-31+v,t,0.,.40,.45,.45,rate=.62,lp=2600,fo=.12),V(433578,-31+v,t+.72,0.,.44,.45,.45,rate=.62,lp=2600,fo=.2)) if n==0 else (V(433578,-23+v,t,0.,.36,.35,.18,rate=.68,lp=4200,fo=.08),V(433578,-22+v,t+.58,0.,.44,.35,.18,rate=.68,lp=4200,fo=.14))),
 hicks=lambda t,v,n: (play(t,hickser((1.,1.06,.97,1.1,1.02,1.)[n%6]),-20+v,.05,.10),pp(t+.02,-5,-33+v)), strom_kurz=lambda t,v,n: (play(t,buzz(.30),-24+v),[V(396240,-25+v,t+q,.14,.14+d,.1,.1,hp=600,fi=.002,fo=.02) for q,d in ((0,.09),(.14,.05),(.26,.12))],play(t+.40,stromweg(.5),-23+v)), klonk=lambda t,v,n: play(t,klonk((430,980)[n%2]),-22+v,.1,.12), boing_leise=lambda t,v,n: play(t,boing(.6),-30+v,.1,.05),
 # DER Klatscher: trocken, gross, dann haelt die ganze Strasse den Atem an
 klatsch_gross=lambda t,v,n: (grossklatsch(t,-14.5,0,0,.30,.80),grossklatsch(t+.004,-20,3,-.35,.35,.66),grossklatsch(t+.007,-20,2,.35,.35,.70),play(t,thud(.42,58),-15),play(t+.01,impact(3.2,34,.06),-16,0,.3,2.2)), impact_gold=lambda t,v,n: (play(t,impact(2.8,41,.03),(-17,-15)[n%2]+v,0,.35,2.2),glanz(t+.10,-27+v,2.2,81),play(t+.05,shimmer(3.2),-31+v,0,.4,2.)),
 rauschen=lambda t,v,n: (V(405140,-22+v,t,2.0,5.2,0,.12,hp=160,fi=.5,fo=1.2),play(t,whoosh(1.5,True,180,2600),-27+v)), schnee_plumps=lambda t,v,n: (play(t,thud(.26,92),-19+v,0,.05),V(382275,-21+v,t+.02,4.26,5.0,0,.08,fo=.2),play(t+.10,rustle(.5,.9),-28+v)), schwung_klein=lambda t,v,n: play(t,whoosh(.24,bool(n%2),420,3600),-29+v,(-.35,.35)[n%2]))
def hunde_(a,b,v):      # Pfoten im Galopp; auf dem Schulflur (Traum) auf Gras, zum Schluss EINER im Schnee
    schnee=a>at('p6'); k=0; t_=a+.05
    while t_<b-.06:
        u=(t_-a)/(b-a); l=-3*(1-u) if schnee else -1.5*abs(u-.5)
        for q in (0,.055,.15,.205): play(t_+q,thud(.09,(150,170,140,160)[k%4]),-27+v+l,(-.5+u if schnee else (k%5-2)*.22),.05); k+=1
        schnee and hopser(t_+.02,-30+v+l,k//4,-.5+u); t_+=.30 if schnee else .27
    if schnee: V(317538,-27+v,a+.7,.84,1.04,-.3,.3,rate=1.12,fo=.08); V(317538,-24+v,a+1.35,1.36,1.58,-.1,.2,rate=1.12,fo=.08)
    else: V(420449,-27+v,a+.4,.03,.26,-.4,.15); V(317538,-28+v,a+1.0,.84,1.04,.4,.15); V(317538,-28+v,a+1.25,1.36,1.58,.4,.15); V(170015,-25+v,a+1.9,1.24,1.46,-.2,.15,rate=1.1)
def schnee_(a,b,v):      # drei gehen durch den Schnee: erst sehr langsam, dann immer schneller (sie wird juenger)
    lang=b-a>10; t_=a+.15; k=0
    while t_<b-.1: u=(t_-a)/(b-a); hopser(t_,-27+v-(k%2)*1.5,k,(-.25,.25)[k%2]); (k%3==1) and hopser(t_+.13,-31+v,k+3,.1); t_+=(.66-.28*u if lang else .50); k+=1
BD.update(
 bienen=lambda a,b,v: [play(a+.05*i,filt(fly(b-a),'high',160),-36+v-i*2,(-.6,.6,.1)[i],.05) for i in range(3)], muecke=lambda a,b,v: [play(a+i*.12,fluegel(b-a-i*.12,(606.,655.,578.,628.)[i]),-34+v-i*2,(.55,-.6,.1,-.2)[i],.03) for i in range(1 if v<-1 or b-a<2.2 else 4)],
 band=lambda a,b,v: (play(a,hum(max(.5,b-a)),-40+v),takt(a+.1,b,.36,lambda t,i: (play(t,klonk(250+30*(i%2)),-31+v,(-.3,.3)[i%2],.1),play(t+.05,tick(1300),-33+v)))), unterwasser=lambda a,b,v: (bed(387225,a,b,-41+v,lp=420,hp=60,fi=.25,fo=.4),V(190914,-28+v,a+.1,1.14,2.3,-.3,.2,rate=.7,lp=1800,fi=.03,fo=.3),V(190914,-30+v,a+(b-a)*.55,2.44,3.94,.3,.2,rate=.7,lp=1800,fi=.03,fo=.3),takt(a+1.2,b-.5,1.55,lambda t,i: [play(t+rs.random()*.6+j*.11,blasen(),-31+v-j*1.5,(-1)**i*.35,.15) for j in range(3)])),
 uhrlauf_langsam=lambda a,b,v: takt(a+.05,b,.5 if b-a>1.5 else .27,lambda t,i: play(t,clock((1180,980)[i%2]),-26+v,.1,.28)), meer=lambda a,b,v: bed(425074,a,b,-36+v,off=.2,end=12.3,hp=90,lp=6500,fi=.4,fo=.7), applaus=lambda a,b,v: V(138113,-28+v,a,.14,.14+min(b-a+.25,4.9),0,.10,hp=250,fi=.05,fo=.35), klatschen_dumpf=lambda a,b,v: takt(a+.25,b-.2,1.,lambda t,i: [[grossklatsch(t+q+rs.random()*.03,-27+v,j,(j-2)*.25,.35,.75) for j in range(4)] for q in (0,.25)]),
 kinder_singen=still_, kinder_gemurmel=lambda a,b,v: bed(340962,a,b,-41+v,hp=220,lp=3800,fi=.3,fo=.4), kino_musik=still_, gemurmel_mann=lambda a,b,v: play(a+.05,brabbel(b-a-.05),-29+v,.35,.15), rollen=lambda a,b,v: (bed(105053,a,b,-30+v,hp=90,fi=.15,fo=.25),takt(a+.2,b-.1,.42,lambda t,i: (play(t,thud(.07,180),-29+v,(t-a)/(b-a)-.5),play(t+.06,thud(.07,170),-31+v,(t-a)/(b-a)-.5)))),
 rauschen_wind=lambda a,b,v: (bed(405140,a,b,-32+v,hp=150,fi=.4,fo=.7),V(400992,-33+v,a,.1,.1+min(b-a,4.2),0,.1,lp=2200,fi=.4,fo=.8)), kamin=lambda a,b,v: (bed(394754,a,b,-38+v,hp=70,lp=5200,fi=.4,fo=.6),takt(a+.4,b-.3,1.1,lambda t,i: V(418274,-30+v-(i%3)*2,t+rs.random()*.5,*((.53,.62),(2.28,2.36),(10.64,10.74))[i%3],(-1)**i*.3,.1,hp=300))),
 schritte_schnee=schnee_, hunde_lauf=hunde_, wecker=lambda a,b,v: V(14262,-25+v,a,.10,.10+min(b-a,4.2),0,.08,hp=500,fo=.015))
