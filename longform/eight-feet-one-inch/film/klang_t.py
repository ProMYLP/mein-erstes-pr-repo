# Geraeusche nur fuer Film 9 (Mama 8 Fuss, Papa 1 Zoll); wird in mix.py nach klang_g, klang_w und klang_m geladen
VOK=dict(a=(900,1500),e=(620,2300),i=(420,2900),o=(600,1050),u=(430,900))
@_n
def stimm(sil,f0=600,k=1.5,s=3):      # kleines Comic-Stimmchen: Silben (Dauer, Tonhoehe Anfang, Ende, Vokal, Pause danach)
    o=[]
    for d,a,b,v,p in sil:
        t=T(d); u=t/d; f=f0*(a+(b-a)*u)*(1+.012*np.sin(2*np.pi*6.2*t)); q=2*np.pi*np.cumsum(f)/SR; F1,F2=VOK[v][0]*k,VOK[v][1]*k; x=np.zeros(len(t)); m=f0*(a+b)/2
        for h in range(1,int(min(26,9000/m))+1): x+=np.sin(h*q)*(np.exp(-((h*m-F1)/(260*k))**2)+.55*np.exp(-((h*m-F2)/(360*k))**2)+.05)/h**.35
        o+=[x*np.minimum(1,u/.12)*np.minimum(1,(1-u)/.28),np.zeros(int(p*SR))]
    return fade(np.concatenate(o),.004,.04)
@_n
def schnurr_(d=1.5): t=T(d); return fade(filt(noise(d),'band',[70,900])*(.5+.5*np.sin(2*np.pi*24*t))**2.2*np.sin(np.pi*(t/d)**.7)**.6,.08,.25)      # Katze schnurrt
@_n
def brodel_(d=1.5,s=4):      # Magenknurren
    r=np.random.default_rng(s); o=np.zeros(int((d+.5)*SR)); q=0.
    while q<d-.2: l=r.uniform(.14,.38); t=T(l); f=r.uniform(58,125)*(1+r.uniform(-.35,.5)*t/l); x=np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*r.uniform(16,30)*t))*np.sin(np.pi*t/l)**.7; i=int(q*SR); o[i:i+len(x)]+=x*r.uniform(.5,1.); q+=r.uniform(.06,.2)
    return fade(filt(o[:int(d*SR)],'low',900)+.0,.03,.2)
@_n
def dong_(): t=T(1.1); return fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/z)*a for f,z,a in ((96,.16,1.),(171,.11,.7),(262,.07,.45),(540,.03,.3),(1210,.012,.25)))+.6*filt(noise(1.1),'band',[120,2600])*np.exp(-t/.012),.0006,.1)      # Kopf an Holzbalken
def trp_(t,lv,ns):
    for q,m,d in ns:
        t_=T(d); f=nt(m)*(1+.006*np.sin(2*np.pi*5.4*t_)*(d>.3)); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*p)/k**.8 for k in range(1,10)); play(t+q,fade(filt(x,'band',[260,3400])*np.minimum(1,t_/.018),.006,.06),lv-(2 if d<.3 else 0),.1,.28,1.8)
def lampe_(t,lv,n=0):      # Mama stoesst an eine Papierlampe
    p=(-.25,.2,-.1,.3)[n%4]; play(t,holzklopf((250,285,232,268)[n%4]),lv,p,.12); play(t,thud(.16,118),lv-1.5,p,.06); play(t+.02,rustle(.38,1.7),lv-9,p,.1); play(t+.06,klonk((980,1130)[n%2]),lv-17,p,.25); play(t+.34,rustle(.3,1.9),lv-14,-p,.1)
def grosser_schritt(t,lv,p=0): play(t,thud(.35,64),lv,p,.12); play(t,holzklopf(150),lv-8,p,.12)
SF.update(
 lampe=lambda t,v,n: lampe_(t,-15+v*.7,n), fledermaus_kurz=lambda t,v,n: V(429899,-21+v,t,.55,1.55,.25,.1,hp=140,fi=.04,fo=.2), knarr=lambda t,v,n: knarr(t,-25+v,.2,1.1,.85), knarr_holz=lambda t,v,n: (knarr(t,-22+v,.2,1.7,.60),play(t+.1,thud(.3,70),-27+v)), buch=lambda t,v,n: (play(t,thud(.2,125),-17+v),play(t,holzklopf(230),-23+v),play(t+.02,page(.3),-25+v)),
 katze_schnurr=lambda t,v,n: (V(415107,-26+v,t,0.,.85,.15,.08,hp=120,fo=.1),play(t+.7,schnurr_(1.2),-30+v,.15,.05)), ruf_klein=lambda t,v,n: play(t,stimm(((.15,1.,1.06,'a',.05),(.24,1.34,1.12,'i',0)),690,1.55),-25+v,.12,.16), ruf_hall=lambda t,v,n: play(t,filt(stimm(((.11,1.,1.05,'i',.03),(.17,1.2,1.26,'a',.0),(.12,1.1,1.,'i',.05),(.10,1.,1.02,'i',.02),(.28,1.32,1.,'i',0)),560,1.4),'low',2600),-25+v,0,.75,2.4),
 jubel_papa=lambda t,v,n: (play(t,stimm(((.12,1.,1.12,'a',.05),(.17,1.35,1.5,'e',.04),(.12,1.45,1.35,'o',.02),(.34,1.75,1.4,'u',0)),172,1.05),-24+v,.05,.14),trp_(t+.05,-35+v,((.0,77,.12),(.16,81,.12),(.32,84,.4)))), kichern_papa=lambda t,v,n: V(119459,-22+v,t,.18,1.72,.05,.12,rate=1.06,hp=110,fo=.25),
 herz_klopf=lambda t,v,n: [play(t+i*.86,heart(),-17+v-i*2) for i in range(2)], seufz=lambda t,v,n: V((399641,399642)[n%2],-27+v,t,(.72,1.38)[n%2],(1.75,2.55)[n%2],0,.1,hp=170,fi=.05,fo=.25), puh=lambda t,v,n: V(399641,-25+v,t,.80,1.45,0,.08,rate=1.28,hp=220,fi=.03,fo=.18),
 knack=lambda t,v,n: (V(354095,-21+v,t,0.,.25,(-.2,.2,0)[n%3],.1,rate=(1.5,1.25,1.0)[n%3],hp=150,fo=.08),play(t,rissig(.14,40+n),-25+v,(-.2,.2,0)[n%3],.1)), schatten=lambda t,v,n: (play(t,whoosh(.7,False,60,520),-19+v),play(t+.35,thud(.5,46),-20+v)), zittern=lambda t,v,n: play(t,chatter(.55),-33+v,0,.06), eis_kratz=lambda t,v,n: (play(t,skate(.30),-25+v,.1,.15),play(t+.05,klonk(1750),-31+v,.1,.3),V(398897,-31+v,t+.1,.1,.7,0,.05,hp=900)),
 knister=lambda t,v,n: [play(t+i*.13,tick(2700+300*(i%3)),-33+v,(-.2,.2)[i%2],.1) for i in range(4)], zip=lambda t,v,n: V(388477,-19+v,t,1.75,2.65,.1,.05,rate=1.35,hp=400,fo=.06), schlucken_leise=lambda t,v,n: SF['schluck'](t,v-7,n), ticken_aus=lambda t,v,n: [play(t+q,clock((1250,1040)[i%2]),-26+v-i*3,.15,.3) for i,q in enumerate((0,.5,1.1,1.95))],
 glocke_winzig=lambda t,v,n: (tt(t,(108,105,105,101)[n%4],-25+v,.9,.22,.35),tt(t+.02,(96,93,93,89)[n%4],-36+v,.7,.22,.3)), tuer_klein=lambda t,v,n: (play(t,klonk(1900),-28+v,.1,.15),play(t,tick(2300),-27+v),n%2==0 and play(t+.05,slide(1500,1900,.12),-38+v)), umarmung=lambda t,v,n: (play(t,rustle(.35,1.5),-28+v),tt(t+.18,101,-33+v,1.2)) if n%2==0 else (play(t,rustle(.7,.6),-23+v),play(t+.05,thud(.35,88),-22+v)),
 tuer_wumms=lambda t,v,n: (gross(t,-17+v,1.),V(389798,-19+v,t,0.,.34,0,.3,rate=.72,hp=50,lp=1800,fo=.08),play(t,nassklopf(92),-20+v,0,.25),play(t,holzklopf(128),-21+v,0,.3),play(t+.04,SF_rassel(),-27+v,.1,.2)), tuer_fall=lambda t,v,n: (V(400653,-17+v,t-.55,7.0,7.7,0,.2,fo=.1),play(t-.35,whoosh(.35,True,70,900),-20+v),gross(t,-12+v,1.),play(t,holzklopf(105),-16+v,0,.35),[play(t+.07+i*.085,holzklopf(210+80*((i*3)%5)),-20+v-i*1.7,-.3+i*.08,.25) for i in range(7)],play(t+.05,staub(1.6,500),-20+v,0,.2)),
 fanfare_kurz=lambda t,v,n: trp_(t,-25+v,((0,69,.10),(.13,69,.10),(.26,76,.55))), schlag_holz=lambda t,v,n: (play(t,dong_(),-9.5+v,0,.22),play(t,thud(.5,58),-12+v),play(t+.02,klonk(320),-20+v,0,.3),play(t+.03,staub(.9,900),-27+v,0,.1),play(t+.10,bell(63,1.8),-29+v,0,.35)), schluck_gross=lambda t,v,n: (play(t,slide(330,72,.30),-15+v,0,.12),play(t+.06,nassklopf(74),-15+v,0,.12),play(t+.30,thud(.3,52),-17+v),SF['gluckern'](t+.25,v-2,n)),
 bauch_grummel=lambda t,v,n: play(t,brodel_(1.7),-19+v,0,.25), stups=lambda t,v,n: (play(t,boing((1.5,1.8)[n%2]),-26+v,.1,.08),pp(t,(7,11)[n%2],-28+v)), niesen_gross=lambda t,v,n: (V(54505,-19+v*.5,t-.03,1.16,2.05,0,.25,rate=.66,hp=60,fo=.2),V(54505,-16+v*.5,t+.70,1.42,2.05,0,.45,rate=.62,hp=60,fo=.3),play(t+.25,whoosh(.55,True,120,3800),-22+v),gross(t+.28,-17+v,.9)),
 sitz_wumms=lambda t,v,n: (gross(t,-11+v,1.),play(t,thud(.6,44),-12+v),play(t+.03,rustle(.6,.5),-23+v),V(404477,-27+v,t+.08,0.,.5,.35,.25,rate=.9,fo=.15),play(t+.04,staub(1.2,500),-25+v)), klick_gross=lambda t,v,n: (play(t,tick(1250),-20+v),play(t+.004,klonk(700),-15+v,0,.25),play(t,thud(.25,84),-16+v),bb(t+.03,77,-23+v,3.,.45)),
 glanz_gross=lambda t,v,n: (glanz(t+.05,-24+v,1.7,84),play(t,shimmer(2.6,84),-25+v,0,.45,2.2)), streich_durch=lambda t,v,n: (kritz(t,-19+v,.30),play(t+.02,whoosh(.22,True,900,6000),-31+v)), streich_warm=lambda t,v,n: warm_(t,-26+v,0), fanfare_warm=lambda t,v,n: (warm_(t,-24+v,0),tt(t+.5,89,-30+v,1.6)), pling=lambda t,v,n: tt(t,101,-24+v,1.8,.1,.35),
 reissen=lambda t,v,n: V(10394,-18+v,t,0.,.75,0,.08,hp=200,fo=.12), tritt=lambda t,v,n: (play(t,thud(.26,96),-13+v),play(t,holzklopf(175),-18+v,0,.12),play(t+.01,rustle(.18,1.),-25+v),play(t+.07,quietsch_(.74),-29+v)), zauber=lambda t,v,n: zauber_(t,-17+v,n),
 pfeifen=lambda t,v,n: play(t,pfeiflied(((77,3),(72,1),(74,3),(72,1),(74,1),(69,2)) if n%2==0 else ((84,1),(79,1),(81,2),(79,1),(81,1),(76,2)),.105),-31+v,.1,.2),
 nadel_kratz=lambda t,v,n: (play(t,thud(.08,160),-25+v,.1),play(t,tick(900),-27+v,.1),V(398809,-31+v,t+.05,0.,1.2,.1,.05,fi=.02,fo=.5)) if t<460 and t>440 else play(t,rille(.66),-17+v*.6,0,.05))
@_n
def SF_rassel(): r=np.random.default_rng(8); o=np.zeros(int(.5*SR)); [o.__setitem__(slice(i,i+900),o[i:i+900]+filt(r.standard_normal(900),'band',[900,5200])*np.exp(-np.arange(900)/160)*r.uniform(.3,1)) for i in (np.array([0,.05,.09,.15,.2,.28])*SR).astype(int)]; return fade(o,.001,.08)
def zauber_(t,lv,n=0):
    H=[53,57,60,65,69,72,77,81,84,89,93,96,101]
    if n%2==0:      # Mitternacht: einer waechst, eine schrumpft
        play(t,whoosh(.95,True,110,5200),lv-3,0,.2); play(t,riser(.95,140,1400),lv-13,0,.2)
        for i,m in enumerate(H): play(t+i*.07,zupf(m,1.6,.55),lv-9+i*.3,-.4+i*.06,.35); tt(t+i*.07,H[-1-i]+(0 if H[-1-i]>76 else 12),lv-13+i*.2,.9,.4-i*.06,.35)
        gross(t+.95,lv+2,.9); play(t+.95,shimmer(2.8,84),lv-6,0,.5,2.4); bb(t+.95,65,lv-7,3.2,.5); bb(t+.95,89,lv-12,2.6,.5); play(t+.95,impact(1.8,38,.05),lv-3)
    else:      # ein Tanz: hoch und tief wandern aufeinander zu
        play(t,shimmer(3.4,84),lv-7,0,.55,2.6); play(t,whoosh(1.3,True,160,2600),lv-11,0,.25)
        for i in range(7): play(t+i*.16,zupf(H[i],2.2,.4),lv-8+i*.4,-.45+i*.07,.4); tt(t+i*.16,H[-1-i],lv-11+i*.3,1.4,.45-i*.07,.4)
        bb(t+1.15,77,lv-7,3.4,.5); bb(t+1.15,72,lv-10,3.4,.5); play(t+1.15,thud(.5,58),lv-5)
# ---------- lange Geraeusche
def schritte9(a,b,v):      # Walzerschritte im Takt der Musik
    gr=a>680; bt=60/(172 if gr else 124); t0=at('m6')-.10 if gr else at('l10')-.15; i=int(np.ceil((a-t0)/bt-.02)); q=t0+i*bt
    while q<b-.05:
        if i%3==0: (grosser_schritt(q,-19+v) if gr else V(405112,-19+v,q,*HOLZ[(i//3)%7],-.1,.12,rate=.85,fo=.1))
        else: V(405112,-27+v,q,*HOLZ[i%7],(.15,-.15)[i%2],.12,rate=1.15,fo=.08)
        q+=bt; i+=1
def summ9(a,b,v):      # Mama summt genau mit der Musik (vorfreude9, 176 Schlaege je Minute)
    bt=60/176; t0=at('g5')-.15; M=[(k,(c*3+p*.5),d*.5) for c,tk in enumerate(C_) for k,p,d in tk]; off=8*3*bt; ns=[(deg9(k),t0+off+q*bt,d*bt) for k,q,d in M if a-.05<=t0+off+q*bt<b-.25]
    for m,t,d in ns: play(t,summ([(m,d*.96)]),-25+v,.05,.28,1.8)
deg9=lambda k: 53+12*(k//7)+(0,2,4,5,7,9,11)[k%7]
A9=[[(7,0,4),(4,4,2)],[(5,0,6)],[(4,0,2),(5,2,2),(2,4,2)],[(1,0,6)],[(2,0,4),(4,4,2)],[(8,0,4),(7,4,2)],[(5,0,2),(4,2,2),(2,4,2)],[(4,0,6)]]; C_=[[(7,0,4),(4,4,2)],[(5,0,4),(8,4,2)],[(9,0,3),(8,3,1),(7,4,2)],[(8,0,6)],[(9,0,4),(11,4,2)],[(8,0,2),(7,2,2),(5,4,2)],[(4,0,2),(5,2,2),(8,4,2)],[(7,0,6)]]
def plapper_(a,b,v):
    r=np.random.default_rng(5); q=a+.05
    while q<b-.3: k=int(r.integers(2,5)); sil=[(r.uniform(.07,.13),r.uniform(.92,1.15),r.uniform(.9,1.2),'aeiou'[int(r.integers(0,5))],r.uniform(.01,.04)) for _ in range(k)]; x=stimm(tuple(sil),300,1.2); play(q,x,-31+v,-.1,.08); q+=len(x)/SR+r.uniform(.08,.22)
BD.update(
 schnarch_leise=lambda a,b,v: V(419783,-35+v,a+.1,2.1,3.7,-.2,.1,rate=1.35,hp=150,fi=.15,fo=.4), putzen=lambda a,b,v: takt(a+.05,b-.1,.21,lambda t,i: (play(t,rustle(.13,2.3),-31+v-(i%2)*2,.1,.04),i%5==4 and play(t,slide(1900,2400,.07),-40+v))), summen_mama=summ9, schlittschuh=lambda a,b,v: takt(a+.05,b-.2,.52,lambda t,i: play(t,skate(.42),-25+v-(i%2),(-.35,.35)[i%2],.3)),
 glanz_bett=lambda a,b,v: play(a,shimmer(max(1.,b-a+.3),80),-31+v,0,.4), stille9=still_, spieluhr_leise=still_, kichern_klein=lambda a,b,v: [(V((343991,351170)[i%2],-26+v-i*1.2,a+q,0.,(.8,.5)[i%2],.2,.25,rate=(1.85,1.7)[i%2],hp=500,fo=.1),tt(a+q+.05,(108,105,101,108)[i%4],-31+v,.8,.2,.35)) for i,q in enumerate((0.,.62,1.15,1.85)) if a+q<b],
 fledermaus_klein=lambda a,b,v: V(429899,-28+v,a,.55,.55+min(2.,b-a),.2,.1,hp=140,fi=.1,fo=.2), voegelchen=lambda a,b,v: [V(398736,-29+v,a+.05+i*.24,(3.,11.2,7.1)[i%3],(3.3,11.5,7.4)[i%3],(-.5,0,.5,0)[i%4],.2,rate=1.3,hp=1500,fi=.02,fo=.08) for i in range(int((b-a)/.24))], oger_kicher=lambda a,b,v: (V(405613,-14+v,a,.2,.2+min(1.9,(b-a)*.84),0,.18,rate=.84,hp=60,fi=.03,fo=.2),b-a>2.3 and V(405613,-15+v,a+2.25,4.1,4.1+min(2.4,(b-a-2.2)*.84),0,.18,rate=.84,hp=60,fi=.05,fo=.35)),
 kind_plappert=plapper_, tanz_schritte=schritte9, planschen=lambda a,b,v: [SF['platsch'](a+.1+i*.47,v-5-i,i) for i in range(int((b-a)/.47))])
