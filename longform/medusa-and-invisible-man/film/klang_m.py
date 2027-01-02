# Geraeusche nur fuer den Medusa-Film (wird in mix.py nach klang_g und klang_w geladen)
LIED8=[(0,2),(2,1),(0,2),(-3,2),(0,3),(5,2),(2,2)]      # Mamas Lied (eigene Melodie, 7/8): Halbtoene ueber der Quinte
@_n
def schlangen_(d=1.6,s=1):      # viele kleine Zischer durcheinander
    r=np.random.default_rng(s); o=np.zeros(int((d+.5)*SR)); q=0.
    while q<d-.15: l=r.uniform(.22,.55); t=T(l); x=filt(r.standard_normal(len(t)),'band',[r.uniform(2600,4200),r.uniform(7000,11000)])*np.sin(np.pi*(t/l)**r.uniform(.4,.8))*r.uniform(.35,1.); k=int(q*SR); o[k:k+len(x)]+=x[:len(o)-k]; q+=r.uniform(.07,.20)
    return fade(o[:int(d*SR)],.08,.2)
@_n
def rissig(d=.55,s=2):      # Stein springt: ein harter Schlag, dann laeuft der Riss weiter
    r=np.random.default_rng(s); o=np.zeros(int(d*SR)); t=T(.06); q=0.; i=0
    while q<d-.08: f=r.uniform(700,2600); x=(filt(r.standard_normal(len(t)),'band',[500,7500])*np.exp(-t/.006)+.7*np.sin(2*np.pi*f*t)*np.exp(-t/.009))*(1. if i==0 else r.uniform(.15,.6)*(1-q/d)); k=int(q*SR); o[k:k+len(x)]+=x[:len(o)-k]; q+=r.uniform(.012,.06); i+=1
    return fade(o,.0005,.05)
@_n
def staub(d=1.1,lo=900): t=T(d); u=t/d; return fade(filt(noise(d),'band',[lo,7800])*np.exp(-u*3.4)*np.minimum(1,t/.018)+.55*filt(noise(d),'low',420)*np.exp(-t/.10),.003,.25)      # Mehlwolke
@_n
def riesel(d): r=np.random.default_rng(11); return fade(filt(r.standard_normal(int(d*SR)),'band',[3200,10500])*np.clip(filt(np.abs(r.standard_normal(int(d*SR))),'low',14)*2.2-.9,.12,2),.08,.35)      # Mehl rieselt
@_n
def rille(d=.62):      # Nadel rutscht ueber die Schallplatte
    t=T(d); u=t/d; f=np.where(u<.34,520+2600*(u/.34),3100*np.exp(-(u-.34)*4.2)); x=2*((np.cumsum(f)/SR)%1)-1; return fade(filt(.55*x+.9*filt(noise(d),'band',[900,6500])*(.5+.5*np.sin(np.pi*u)),'band',[320,6800])*np.sin(np.pi*u**.6)**.6,.004,.08)
@_n
def quietsch_(k=1.):      # Gummiente
    a=T(.10); b=T(.15); w=lambda f: filt(np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/SR)),'band',[700*k,5200]); return fade(np.r_[w(k*(820+900*a/.10)),np.zeros(int(.03*SR)),.8*w(k*(1650-700*b/.15))],.004,.03)
@_n
def kicher_mama_(): return noise(.1)
def stein_(t,lv,n=0,pan=0,wet=.18):      # jemand wird zu Stein
    V(164595,lv,t,.84,1.5,pan,wet,rate=(1.,.9,1.08,.84)[n%4],hp=70,fo=.25); play(t,rissig(.5,2+n%5),lv-2,pan,wet); play(t+.03,steinwerden(.8),lv-7,pan,wet); play(t,thud(.35,62),lv-3,pan,.1)
def klein_(t,lv,n=0,pan=0): play(t,rissig(.16,20+n%9),lv,pan,.10); play(t,holzklopf((620,760,560,840,690)[n%5]),lv-5,pan,.08)
def warm_(t,lv,n=0):      # ein warmer Schimmer: Harfe und eine kleine Glocke, in der Tonart der Musik
    for i,m in enumerate(((53,60,65,69,72),(55,62,67,71,74))[n%2]): play(t+i*.085,zupf(passend(m,t),2.4,.42),lv-i*.7,-.3+i*.15,.35)
    bb(t+.46,(77,79)[n%2],lv-7,2.6,.45)
def fanfare_(t,lv,n=0):      # Helden-Trompete, der letzte Ton geht daneben
    for q,m,d in ((0,62,.13),(.16,62,.13),(.32,66,.15),(.50,(69,68)[n%2],.62)):
        t_=T(d); g=1-.030*np.clip((t_-.18)/.3,0,1)*(d>.5); f=nt(m)*g*(1+.007*np.sin(2*np.pi*5.5*t_)*(d>.3)); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*p)/k**.75 for k in range(1,10)); play(t+q,fade(filt(x,'band',[260,3600])*np.minimum(1,t_/.02),.006,.05),lv-(2 if d<.3 else 0),.15,.28,1.8)
def schwert_(t,lv,n=0): play(t,stahl(1.5),lv-2,(.2,-.15)[n%2],.28,2.); V(387957,lv-1,t,.28,1.05,(.2,-.15)[n%2],.2,hp=700,fo=.2); n%2 and V(395264,lv-3,t+.35,0.,.4,0,.15)
def kritz(t,lv,d=.20): play(t,scrib(d),lv,0,.05); V(104008,lv-5,t,.2,.2+min(d,.3),0,.05,hp=900)
def brumm_kalt(a,b,lv): bed(413566,a,b,lv,hp=50,lp=3200,fi=.25,fo=.3)
def ping8_(t,lv,n=0): bb(t,(62,57,60,64,59)[n%5],lv,2.8,.4)
def hu_(t,lv,r,a,b,**k): V(238638,lv,t,a,b,(-.1,.1)[int(a*10)%2],.14,rate=r,hp=170,fo=.12,**k)
# ---------- kurze Geraeusche
SF.update(
 krack=lambda t,v,n: stein_(t,-17+v*.8,n), krack_klein=lambda t,v,n: klein_(t,-25+v,n,((n*3)%7-3)*.16), stein_kurz=lambda t,v,n: (klein_(t,-22+v,n),play(t,thud(.18,95),-25+v)), stein_dreh=lambda t,v,n: (V(406190,-22+v,t,1.0,1.9,(.2,-.3)[n%2],.15,rate=.55,hp=60,fi=.04,fo=.2),play(t,steinwerden(.9),-27+v,(.2,-.3)[n%2],.15)),
 ster=lambda t,v,n: ster_(t,-12.5), schlangen_zisch=lambda t,v,n: [(V((343928,343927)[i%2],-20+v-i*1.6,t+i*.09,0.,(.86,.6)[i%2],(-.35,.3,.05)[i],.08,rate=(1.,1.18,.84)[i],hp=900,fo=.1)) for i in range(3)], schnapp=lambda t,v,n: (klatscher(t,(-18,-25)[n%2]+v,1.5),play(t,knirsch(980),(-21,-28)[n%2]+v),play(t+.03,tick(2600),-29+v)),
 tuete=lambda t,v,n: (V((398897,405320,398897)[n%3],-23+v,t,(.0,.1,.45)[n%3],(.75,1.25,1.3)[n%3],(-.1,.1)[n%2],.05,rate=(1.,.9,.86)[n%3],hp=180,fo=.15),play(t+.02,page(.3),-28+v)), papier_tuete=lambda t,v,n: V(398897,-24+v,t,.0,.75,0,.05,hp=180,fo=.15),
 wachs_ratsch=lambda t,v,n: (kritz(t,-20+v,.28),play(t+.02,skate(.22),-29+v)), kreide_strich=lambda t,v,n: (kritz(t,-26+v,.17),play(t,tick(1900+150*(n%3)),-31+v)), kreis=lambda t,v,n: (kritz(t,-24+v,.30),kritz(t+.28,-25+v,.26)), zunge=lambda t,v,n: (play(t,slide(330,620,.12),-28+v,0,.05),play(t+.10,quietsch_(.62),-31+v)),
 pop=lambda t,v,n: pp(t,(0,4,7,2,9,5)[n%6],-28+v,(-.15,.15,0)[n%3]), pop_tief=lambda t,v,n: pp(t,(-8,-5,-10)[n%3],-25+v), plumps_weich=lambda t,v,n: (play(t,thud(.35,82),-18+v),play(t+.02,rustle(.55,.7),-26+v)), kissen=lambda t,v,n: (play(t,thud(.24,112),-17+v,.1,.05),play(t+.01,rustle(.4,.8),-22+v,.1,.05)), sofa_plumps=lambda t,v,n: (play(t,thud(.4,76),-15+v),play(t+.03,rustle(.6,.65),-23+v),play(t+.05,boing(.55),-31+v)),
 mehl_plumps=lambda t,v,n: (play(t,thud(.4,68),-14+v),play(t+.02,staub(1.1,700),-20+v,0,.08),play(t+.05,rustle(.6,.8),-27+v)), mehl_wolke=lambda t,v,n: (play(t,whoosh(.45,True,160,2400),-21+v),play(t+.30,staub(2.2,500),-15+v,0,.15),play(t+.30,thud(.5,58),-14+v)), mehl_leise=lambda t,v,n: (play(t,staub(.8,1100),-26+v,(-.1,.15,0)[n%3],.08),play(t,thud(.2,105),-28+v)), hand_staub=lambda t,v,n: [(klatscher(t+i*.26,-24+v,1.1),play(t+i*.26+.02,staub(.4,1400),-29+v)) for i in range(2)],
 schwert=lambda t,v,n: schwert_(t,-19+v,n), blech=lambda t,v,n: ((V(415670,-23+v,t,.2,.9,.1,.12,fo=.2)) if n%3<2 else (V(415670,-16+v,t,.28,1.9,.05,.2,fo=.5),play(t,klonk(260),-18+v),play(t,thud(.35,80),-17+v))), fanfare_schief=lambda t,v,n: fanfare_(t,-22+v,n), hupe_bus=lambda t,v,n: (V(433578,-19+v,t,0.,.36,.3,.18,rate=.60,lp=3800,fo=.08),V(433578,-18+v,t+.50,0.,.50,.3,.18,rate=.60,lp=3800,fo=.14)),
 bremse_kurz=lambda t,v,n: (play(t,skate(.28),-25+v),play(t+.05,slide(1500,700,.18),-34+v)), nadel_kratz=lambda t,v,n: play(t,rille(.66),-17+v*.6,0,.05), hut_roll=lambda t,v,n: [play(t+.9*(1-(1-i/13)**1.9),thud(.07,210+8*i),-25+v-i*.7,-.2+i*.03,.08) for i in range(13)], ruck=lambda t,v,n: (play(t,rustle(.3,.8),-22+v),play(t+.05,thud(.22,92),-19+v),klein_(t+.06,-29+v,n+3)),
 schritt_dumpf=lambda t,v,n: (V(405112,-21+v,t,*HOLZ[n%7],(-.3,-.15,0,.1,.25,.35)[n%6],.16,rate=.86,fo=.1),play(t,thud(.2,84),-23+v,(-.3,-.15,0,.1,.25,.35)[n%6],.1)), klirr=lambda t,v,n: (V(389804,-14+v,t,.22,.85,.35,.25,fo=.2),V(404477,-20+v,t+.05,0.,.5,.3,.25,fo=.1)), plumps_schirm=lambda t,v,n: (gross(t,-15+v,.9),V(420356,-16+v,t+.02,0.,1.1,-.25,.25,fo=.4),[play(t+.10+i*.09,holzklopf(300+70*((i*3)%5)),-22+v-i*1.4,-.35+i*.06,.2) for i in range(6)],play(t+.3,stahl(.6),-28+v,-.2,.2)), schirm_klapp=lambda t,v,n: (play(t,flap(.16),-20+v,-.25,.15),play(t+.07,whoosh(.28,True,260,3000),-23+v,-.25,.15),play(t+.26,tick(1500),-25+v,-.25,.1)),
 klick_licht=lambda t,v,n: (play(t,tick(1100),-17+v*.5),play(t+.012,klonk(760),-20+v*.5),play(t+.055,tick(2400),-24+v*.5),play(t,thud(.10,150),-20+v*.5)), klick_leise=lambda t,v,n: play(t,tick(1500),-29+v), tick_kurz=lambda t,v,n: play(t,clock((1250,1040)[n%2]),-25+v,.15,.25), blinzel=lambda t,v,n: (pp(t,12,-34+v),pp(t+.07,9,-36+v)), augen_gross=lambda t,v,n: (play(t,slide(420,980,.16),-31+v),pp(t+.16,10,-29+v)),
 kalenderblatt=lambda t,v,n: (play(t,page(.17 if v<-2 else .30),-26+v*.7,(-.12,.12)[n%2]),(v>-2) and play(t+.02,zip_(.2),-31+v)), page_um=lambda t,v,n: (play(t,page(.42),-24+v),play(t+.20,rustle(.25,1.5),-31+v)), aha=lambda t,v,n: (bb(t,(65,69,72,77,72)[n%5],-25+v,2.2,.35),play(t,tick(1700),-32+v)), ping_falsch=lambda t,v,n: (play(t,bell(75,1.3),-27+v,0,.25),play(t,bell(74,1.3),-28+v,0,.25)), ping_tief=lambda t,v,n: ping8_(t,-24+v,n),
 warm=lambda t,v,n: warm_(t,-25+v,1 if any(a<t<b and nm in ('foto8','schal8','bleibt8','schlaf8','erzaehl8','umkehr8','neu8') for a,b,nm in SEG) else 0), glas_schimmer=lambda t,v,n: play(t,shimmer(2.2,86),-28+v,0,.45,2.2), impact_leise=lambda t,v,n: play(t,impact(1.6,44,.05),-23+v,0,.2), streich_gruselig_kurz=lambda t,v,n: mw('x_grusel1',-25+v,t,b=1.1,fo=.5), streich_kurz=lambda t,v,n: mw('x_stich',-22+v,t,b=1.6,fo=.6),
 klopf_weich=lambda t,v,n: [(play(t+i*.20,thud(.14,128),-21+v,0,.05),play(t+i*.20,rustle(.14,.7),-27+v)) for i in range(2)], klatsch_leise=lambda t,v,n: (klatscher(t,-22+v,1.2),play(t,rustle(.3,.9),-27+v)), klonk_gold=lambda t,v,n: (play(t,klonk(1480),-24+v,.1,.2),tt(t+.02,88,-29+v,1.)), knusper=lambda t,v,n: [V(389655,-22+v-i*1.5,t+i*.17,*KAU[(n+i)%5],.05,.04,hp=300) for i in range(2)], biss=lambda t,v,n: (V(389655,-22.5+v,t,*KAU[n%5],0,.04,hp=200),play(t,rissig(.14,40+n),-27+v)),
 kuehl_ruck=lambda t,v,n: (play(t,klonk(150),-19+v,-.2,.15),play(t,thud(.3,64),-18+v,-.2,.1),[play(t+.10+i*.075,klonk(430+40*(i%3)),-29+v-i*1.5,-.2,.1) for i in range(5)]), vogel_kurz=lambda t,v,n: V(398736,-27+v,t,(3.,11.2,7.1)[n%3],(3.9,12.0,8.1)[n%3],(.35,-.35)[n%2],.25,hp=1200,fi=.03,fo=.15), quietsch_ente=lambda t,v,n: play(t,quietsch_((1.,1.12,.94)[n%3]),-25+v,.1,.1),
 pfiff_luecke=lambda t,v,n: mw('x_pfiff8',(-23,-21)[n%2]+v*.5,t+(.05,.02)[n%2],b=(1.55,2.95)[n%2],fo=.1), pfeifen=lambda t,v,n: mw('x_pfiff8',-29+v,t,b=1.55,fo=.1), lachen_mama=lambda t,v,n: hu_(t,-20+v*.5,1.02,.25,1.95), lacher_papa=lambda t,v,n: V(148915,-28+v,t,.12,1.05,.1,.15,rate=.98,hp=120,fo=.15),
 harfe=lambda t,v,n: [play(t+i*(.11,.085)[n%2],zupf(passend(m,t),1.8,.5),-25+v-i*.6,-.3+i*.09,.25) for i,m in enumerate(((57,64,69,71,72,76,81),(81,76,72,71,69,64,57,69))[n%2])])
def ster_(t,lv):      # 31 Helden rufen ihr Wort zu Ende
    x=wf.read(P+'audio/ster.wav')[1].astype(np.float64)/32768; x=np.pad(x,((0,int(.9*SR)),(0,0))); q=int(.06*SR); pk=np.sqrt(np.convolve(x.mean(1)**2,np.ones(q)/q,'same').max()); i=int(t*SR)
    for c,g in ((0,1.),(1,1.)): y=x[:,c]; e=np.zeros(len(y)); [e.__setitem__(slice(int(z*SR),None),e[int(z*SR):]+y[:len(y)-int(z*SR)]*a) for z,a in ((.11+.02*c,.30),(.23-.02*c,.16),(.41+.03*c,.08))]; X.b[i:i+len(y),c]+=((y+filt(e,'low',2600))*db(lv)/pk).astype(F)
    LOG.append((round(t,2),lv))
# ---------- lange Geraeusche
def viele_z(a,b,v): play(a,schlangen_(max(.4,b-a),int(a)%50),-33+v,.05,.06); [V((343928,343927)[i%2],-35+v,t_+rs.random()*.2,0.,(.86,.6)[i%2],(-.4,.4,0)[i%3],.08,rate=.9+rs.random()*.35,hp=900,fo=.1) for i,t_ in enumerate(np.arange(a+.15,b-.5,.62))]
def strick_(a,b,v):
    for i,t_ in enumerate(np.arange(a+.05,b-.1,.155)): play(t_+rs.random()*.02,tick((2900,3500,3100,2600)[i%4]),-29+v-(i%2)*2,(-.2,.2)[i%2],.05); (i%4==0) and play(t_,rustle(.25,1.1),-33+v)
def schwung_w(a,b,v):
    for i,t_ in enumerate(np.arange(a+.05,b-.3,.52)): V((395264,395265)[i%2],-22+v-(i%3)*1.5,t_+rs.random()*.08,0.,.4,((-.4,.35,-.1,.45)[i%4]),.15,rate=(1.,.9,1.1)[i%3]); (i%3==2) and play(t_+.1,stahl(.6),-31+v,(-.3,.3)[i%2],.2)
BD.update(
 schlangen=viele_z, braten=lambda a,b,v: bed(417995,a,b,-37+v,off=2.,end=7.,hp=250,fi=.1,fo=.2), feuer_leise=lambda a,b,v: bed(394754,a,b,-40+v,hp=70,lp=5200,fi=.2,fo=.3), zaehl_ping=lambda a,b,v: [pp(a+(b-a-.1)*(i/22)**.85,-4+i,-32+v+i*.15,(-1)**i*.2) for i in range(23)], wachs=lambda a,b,v: takt(a+.02,b,.19,lambda t,i: kritz(t,-26+v-(i%3)*1.2,(.17,.13,.20,.15)[i%4])), kreide=lambda a,b,v: kritz(a,-27+v,.2), stift=lambda a,b,v: kritz(a,-28+v,.18), stricken=strick_,
 dusche=lambda a,b,v: (bed(276279,a,b,-36+v,hp=700,lp=9000,fi=.15,fo=.2),bed(398960,a,b,-44+v,off=2.4,end=20.5,fi=.15,fo=.2)), blubber=lambda a,b,v: (V(410792,-27+v,a,.15,.15+min(4.6,b-a),0,.05,rate=.8,hp=60,lp=2200,fi=.15,fo=.4)), stufen=lambda a,b,v: takt(a+.03,b,(b-a)/14.2,lambda t,i: (V(405112,-23+v,t,*HOLZ[i%7],0,.18,fo=.08),play(t,thud(.1,100+3*i),-28+v))), wind=lambda a,b,v: (bed(400992,a,b,-33+v,off=.1,end=4.2,fi=.3,fo=.9),bed(387225,a,b,-38+v,hp=150,fi=.3,fo=.9)),
 kinder_lachen=lambda a,b,v: (V(416703,-22+v,a,.1,.1+min(3.5,b-a+.8),-.15,.15,hp=220,fi=.03,fo=.5),V(434108,-27+v,a+.05,.2,.2+min(2.,b-a+.4),.3,.15,hp=220,fi=.03,fo=.4)), pfeif_brief=lambda a,b,v: play(a+.05,pfeiflied([(67,1),(71,1),(74,1),(72,1),(71,1),(69,1),(71,2),(67,1)],.15),-31+v,.3,.25), kochen=lambda a,b,v: (bed(190914,a,b,-42+v,off=1.1,end=3.9,hp=180,lp=2600,fi=.3,fo=.4),takt(a+.1,b-.1,.115,lambda t,i: pp(t+rs.random()*.07,(8,3,12,6,15,10)[i%6]+rs.integers(-2,3),-36+v,(-1)**i*.35))), kochen_leise=lambda a,b,v: play(a,fade(filt(noise(b-a),'band',[3800,9500]),.5,.6),-37+v,.2,.1),
 schritte_langsam=lambda a,b,v: holz(a+.05,b,.58,-24+v), mehl_rieseln=lambda a,b,v: play(a,riesel(b-a),-35+v*.6,0,.05), kuehl_brumm=lambda a,b,v: brumm_kalt(a,b,-37+v*.9), licht_summ=lambda a,b,v: play(a,hum(max(.4,b-a)),-38+v), summen=lambda a,b,v: play(a+.05,summ([(60+h-(0 if h<5 else 0),d*(b-a-.15)/14.) for h,d in LIED8]),-28+v,.05,.35,2.), herzschlag_leise=lambda a,b,v: takt(a+.05,b-.3,.92,lambda t,i: play(t,heart(),-19+v+min(i,5)*.6)),
 schwung_wild=schwung_w, hund_schnarcht=lambda a,b,v: V(419783,-29+v,a+.05,2.1,2.1+min(1.6,b-a),.25,.1,rate=1.15,hp=90,fi=.15,fo=.3), tippen=lambda a,b,v: takt(a+.02,b,.095,lambda t,i: (play(t+rs.random()*.02,tick(1500+rs.integers(0,500)),-28+v,(-.1,.1)[i%2]),play(t,thud(.04,240),-32+v))), hand_staub=lambda a,b,v: [(klatscher(a+.05+i*.30,-25+v,1.1),play(a+.07+i*.30,staub(.4,1400),-29+v)) for i in range(int((b-a)/.3))],
 **{k:still_ for k in 'nacht nacht_innen klavier_leise streich_lang_bett'.split()})
