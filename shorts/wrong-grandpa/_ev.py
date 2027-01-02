import os
wd=lambda i,k: L[i]['words'][k][1]; te=lambda i: L[i]['t1']; ts=lambda i: L[i]['t0']
# ---------- Echte Aufnahmen (CC0) ----------
import glob
def rec(n,a,b,k=1.,lo=None,hi=None,pk=.5,r=.04):
    sr,x=wf.read(glob.glob(f'../snd/raw/{n}.wav')[0]); x=x.astype(np.float64)/(32768 if x.dtype==np.int16 else 2147483648 if x.dtype==np.int32 else 1); x=x.mean(1) if x.ndim>1 else x
    x=x[int(a*sr):int(b*sr)]; m=int(len(x)/sr/k*SR); x=np.interp(np.linspace(0,len(x)-1,m),np.arange(len(x)),x)
    if lo: x=filt(x,'high',lo)
    if hi: x=filt(x,'low',hi)
    return fade(x/(abs(x).max()+1e-9)*pk,.004,r)
def loop(n,d,a=0.,b=None,k=1.,lo=None,hi=None,pk=.5,x_=.35):          # Aufnahme beliebig lang, weich aneinandergehaengt
    sr,x=wf.read(glob.glob(f'../snd/raw/{n}.wav')[0]); b=b or len(x)/sr; y=rec(n,a,b,k,lo,hi,pk,.02); o=np.zeros(int((d+1)*SR)); i=0; xf=int(x_*SR); y[:xf]*=np.linspace(0,1,xf)**.5; y[-xf:]*=np.linspace(1,0,xf)**.5
    while i<len(o): m=min(len(y),len(o)-i); o[i:i+m]+=y[:m]; i+=len(y)-xf
    return fade(o[:int(d*SR)],.08,.18)
BR_=.62; SEU_='324895'
ZI_='405754'; SN_='157163'; MS_='391362'; ZT_='332112'
# ---------- Klaenge fuer diesen Short: der falsche Opa im Paket ----------
def amb(n_,a,b,g,pan=0.,lo=None,hi=None,k=1.,von=0.,bis=None): A.add(a,loop(n_,max(.4,b-a),von,bis,k,lo,hi,.5,.35),g,pan)
def stapf(q,g=.3,pan=0,k=1.): X.add(q,step(112*k),g,pan); X.add(q,pfote(120*k),g*.35,pan)
def klein(q,g=.24,pan=0,k=1.): X.add(q,step(168*k),g,pan); X.add(q+.02,pfote(190*k),g*.45,pan)
def brettr(q,g=.3,pan=0,k=1.): X.add(q,rec('klopft_413270',.42,.60,.78*k,lo=70,pk=.8,r=.08),g,pan); X.add(q,step(150*k),g*.8,pan)      # Schuh auf Holz
def gluck(q,g=.14,pan=0,m=(79,83,86,91)): [D.add(q+.055*k,ting(z,1.1),g,pan+(-.2,.2)[k%2]) for k,z in enumerate(m)]
def grillen(a,b,g=.05): amb('grille_429181',a,b,g,.4,lo=2000); amb('grille_429181',a,b,g*.6,-.45,lo=2400,k=1.1,von=2.)
def schild(q,g=.34,m=79): X.add(q-.02,tick(1100),g); X.add(q,karton(.12),g*.7); D.add(q+.02,ting(m,1.1),g*.42)
def druecken(q,g=.2,pan=0): X.add(q-.14,whoosh(.2,True,350,3000),g*.6,pan); X.add(q,tuch(.28),g*1.1,pan); X.add(q+.02,thud(.14,120),g*1.2,pan); X.add(q+.12,tuch(.35),g*.6,pan)
def huell(x,pts):                                                                                                                       # Lautstaerkekurve [(Sekunde, Faktor), …]
    t=np.arange(len(x))/SR; return x*np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def pfft(d,g,pan=0):                                                                                                                       # Ketchup kommt aus der Flasche
    t=np.arange(int(d*SR))/SR; x=filt(noise(d)[:len(t)],'band',[260,2600])*(.45+.55*(np.sin(2*np.pi*(31-13*t/d)*t)>-.2))*np.interp(t,[0,.03,d*.7,d],[0,1,.8,0]); X.add(pfft.q,x,g,pan)
def quetsch(q,d,g,pan=0): pfft.q=q; pfft(d,g,pan)
def schluerf(q,d,g,pan=0):                                                                                                                 # Suppe schluerfen
    t=np.arange(int(d*SR))/SR; x=filt(noise(d)[:len(t)],'band',[900,5200])*(.5+.5*np.sin(2*np.pi*(17+9*t/d)*t))*np.interp(t,[0,.08,d*.8,d],[0,.6,1,0]); X.add(q,x,g,pan); X.add(q+.03,hoch(d*.9,280,560),g*.35,pan)
def putz(a,b,g,pan=0,f=9.55):                                                                                                              # Zaehneputzen
    t=np.arange(int((b-a)*SR))/SR; X.add(a,filt(noise(b-a)[:len(t)],'band',[1500,7000])*np.abs(np.sin(np.pi*f*t))**1.5*np.interp(t,[0,.03,b-a-.03,b-a],[0,1,1,0]),g,pan)
def karre(a,b,g,pan=0): X.add(a,huell(raeder(b-a,9),[(0,0),(.15,1),(b-a-.15,1),(b-a,0)]),g,pan); [X.add(z_,quietsch(.12,(640,700)[k%2]),g*.38,pan) for k,z_ in enumerate(np.arange(a+.25,b-.15,.62))]
def klack(q,g,pan=0,k=1.): X.add(q,rec('klopft_413270',.42,.60,1.05*k,lo=110,pk=.8,r=.08),g,pan); X.add(q,tick(700*k),g*.5,pan); X.add(q+.01,karton(.10),g*.5,pan)
def auf_(q,g=.26,pan=0): X.add(q-.05,whoosh(.22,True,300,3600),g*.6,pan); X.add(q,karton(.16),g*1.3,pan); X.add(q+.08,karton(.12),g,pan); X.add(q+.01,thud(.10,150),g*.7,pan)
# --- Umgebung ---
for a_,b_ in ((0.,S('1b')),(S('1c'),S('3.7')),(S('4e.4'),S('4e.6')),(S('5'),S('5b')),(S('6'),S('7')),(S('11.4'),S('12.a')),(S('12.c'),END)): amb('voegel_398736',a_,b_,.050,-.3,lo=1500,von=1.); amb('wind_407010',a_,b_,.012,.3,lo=250,hi=1600)
for a_,b_ in ((S('4b'),S('4c')+.05),(S('5b'),S('6'))): grillen(a_,b_,.050); amb('wind_400992',a_,b_,.016,0,lo=100,hi=700)
amb('wind_407010',S('7'),S('7b'),.030,.2,lo=200,hi=1500); amb('wind_400992',S('12.a')-.1,S('12.c')+.1,.075,0,lo=150,hi=1800,k=.9)
for a_,b_ in ((S('1b'),S('1c')),(S('7b'),S('11'))): amb('kneipe_340928',a_,b_,.010,0,lo=150,hi=900,k=.9); [X.add(z,clock(),.050,-.5) for z in np.arange(a_+.3,b_-.2,.75)]
# --- Uebergaenge ---
no=('1','1b','1c','1c.4','2','2b','2c','3.5','4','4b.s','4c','4c.2','4d','4e','5.4','5.12','5b','5b.8','5b.13','6','6.7','7.3','8','8.6','8b','9','9.3','9b','9c','9c.6','9c.m','10','10.w','10b','10c','10c.d','11','11.4','11b','12','12.a','12.b','12.c','13','13.o','13.k')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Opa kommt mit der Post
q=S('1'); karre(q,S('1.6'),.20,.3); X.add(q+.03,pop(300,880,.10),.26,.1); X.add(q+.03,karton(.18),.24,.1); D.add(q+.06,ting(84,1.),.12); X.add(q+.25,rec('lachen_416703',.2,1.1,1.1,lo=300,pk=.5,r=.3),.08,-.4); gluck(wd('1',4),.10)
q=S('1.6'); auf_(q+.04,.30); X.add(q+.05,pop(260,960,.12),.34); X.add(q+.05,poof(.4),.24); gluck(q+.10,.15); jubel(q+.10,9,.5,.05)
# 1b: billiger als der Bus
q=S('1b'); z=wd('1b',1)+.05; X.add(z-.16,whoosh(.16,True,400,3800),.18); X.add(z,stempel(),.36); X.add(z,patsch(),.26); X.add(z+.01,thud(.14,120),.30); X.add(z+.42,quietsch(.10,880),.10); D.add(wd('1b',4)-.02,ting(83,.9),.12,-.3); X.add(wd('1b',4)-.02,tick(1500),.18,-.3)
# 1c: der Falsche
q=S('1c'); [(X.add(q+o,karton(.12),.30),X.add(q+o,klapper(.14),.14),X.add(q+o,bump(),.24)) for o in (.02,.46)]
q=S('1c.4'); auf_(q+.04,.34); X.add(q+.10,hoch(.52,190,430),.12); X.add(q+.12,creak(.45),.10); X.add(q+.62,rec('gasp_414213',0.,.5,1.2,lo=300,pk=.5,r=.12),.13,-.4); X.add(q+.72,hoch(.34,300,640),.12); X.add(q+1.0,whoosh(.22,True,350,4200),.20); X.add(q+1.0,tuch(.2),.14); D.add(q+1.12,ting(98,1.4),.16,-.1); D.add(q+1.12,shimmer(.7,96),.06)
# 2: Das ist nicht Opa
q=S('2'); X.add(q-.02,tick(820),.14); X.add(q+.80,tuch(.18),.10,.3); X.add(te('2')+.06,quietsch(.05,900),.05,-.2)
q=S('2b'); X.add(q-.08,whoosh(.24,True,350,3600),.18,.3); X.add(q+.02,klapper(.05),.07,.3); X.add(q+.30,quietsch(.24,560),.12,-.3); X.add(q+.32,karton(.08),.10,-.3); D.add(te('2b')+.05,ting(74,.8),.08)
q=S('2c'); [(X.add(q+o,creak(.24),.17),X.add(q+o,hoch(.22,200+90*k,380+150*k),.13),X.add(q+o,tick(600+200*k),.16),X.add(q+o+.02,karton(.10),.16)) for k,o in enumerate((.28,.66,1.02))]; X.add(q+1.34,whoosh(.28,True,250,2800),.18); klack(q+1.62,.22); X.add(q+1.70,tuch(.2),.10)
# 3: die Post ist zu
q=S('3'); X.add(q+.04,creak(.35),.08,-.2); z=wd('3',4)-.02; X.add(z,bump(),.24,-.2); X.add(z,tick(700),.22,-.2); X.add(z+.05,klapper(.06),.06,-.2); amb('laster_401550',S('3'),S('3.7'),.020,.4,lo=60,hi=900)
q=S('3.5'); X.add(q+.08,whoosh(.32,True,260,2600),.13,.4); X.add(q+.14,creak(.26),.09,.3); D.add(wd('3',6),ting(72,1.1),.09)
q=S('3.7'); X.add(q+.05,rec('besteck_406428',.0,.5,1.,lo=600,pk=.5,r=.2),.07,-.2); X.add(wd('3',11)-.04,quietsch(.06,980),.07); D.add(wd('3',11),ting(86,.8),.09); X.add(wd('3',11)+.02,boing(),.08)
# 4: Ketchup auf Pfannkuchen
q=S('4'); z=q+wd('4',2)-wd('4',0)+.02; X.add(q+.02,tuch(.2),.12); quetsch(z,.50,.24,-.1); X.add(z+.02,runter(.40,420,240),.07); X.add(z+.50,matz(),.16)
q=S('4.4'); [X.add(q+.08+.26*k,munch_(k%2+1),.17,-.3) for k in range(5)]; X.add(q+.06,rec('gasp_397317',0.,.5,1.15,lo=300,pk=.5,r=.12),.10,.5); X.add(q+.72,whoosh(.20,True,400,3400),.13); X.add(q+.80,tuch(.14),.12); D.add(q+.82,ting(79,.8),.10)
# 4b: er schnarcht Trompete
q=S('4b'); X.add(q+.08,rec('schnarch_432996',7.0,8.6,1.35,lo=120,hi=2600,pk=.5,r=.3),.12,.3); z=te('4b'); X.add(z-.10,rec('einatmen_65620',0.,.30,1.1,lo=300,pk=.5,r=.06),.07,.3)
for o in (0,.36,.58,.80): X.add(z+o,klapper(.10),.12,.2); X.add(z+o,wackel(.2),.05,-.2); X.add(z+o+.03,pop(500+500*o,1100+600*o,.06),.12,(-.4,.1,.3,.0)[int(o*4)%4])
# 4c: Guten Morgen, Kevin!
q=S('4c'); [X.add(q+.03+.018*k,metall(2100+90*(k%3),.05),.055,-.5+.04*k) for k in range(9)]; X.add(q-.02,whoosh(.26,True,350,5200),.24); D.add(q+.07,glow(1.0,79),.12); D.add(q+.08,shimmer(1.0,88),.08); X.add(q+.12,rec('gasp_414213',0.,.5,1.25,lo=300,pk=.5,r=.12),.14,.4); X.add(q+.10,boing(),.09,.4)
q=S('4c.2'); X.add(q-.05,whoosh(.22,True,300,4600),.22); X.add(q+.10,bump(),.26); X.add(q+.12,quietsch(.08,820),.06)
q=S('4d'); [X.add(z_,clock(),.10,-.4) for z_ in np.arange(te('4d')+.12,S('4e')-.05,.28)]; X.add(te('4d')+.06,quietsch(.045,1150),.05); X.add(te('4d')+.30,quietsch(.045,1150),.04)
# 4e: das ganze Wochenende
q=S('4e'); putz(q,S('4e.4'),.12,-.3); putz(q+.03,S('4e.4'),.10,.3,8.6); X.add(q-.02,pop(420,900,.07),.14)
q=S('4e.4'); X.add(q+.14,thud(.12,130),.38,.3); X.add(q+.14,rec('klopft_413270',.42,.60,.7,lo=70,pk=.8,r=.08),.20,.3); X.add(q+.16,whoosh(.32,True,350,3600),.20,.1); X.add(q+.50,filt(tuch(.24),'high',700),.24); jubel(q+.52,9,.5,.06); gluck(q+.52,.13)
q=S('4e.6'); X.add(q-.05,whoosh(.26,True,300,2800),.12); D.add(q+.28,ting(88,1.),.12); X.add(q+.28,rec('tasse_365519',.36,.80,1.,lo=400,pk=.5,r=.1),.10)
q=S('4e.9'); X.add(wd('4e',12)-.12,tuch(.25),.12); z=wd('4e',12)+.57; schluerf(z,.34,.07); X.add(z+.42,gulp(),.16); D.add(z+.62,ting(84,1.2),.10)
# 5: er repariert alles
q=S('5'); [X.add(q+.03+.052*k,tick(2300),.075*(1-.02*k),-.2) for k in range(18)]; [X.add(q+.242*k+.12,klatsch(),.09,.4) for k in range(4)]; X.add(q+.42,schelle(),.13,.1); X.add(q+.56,schelle(),.10,.1); D.add(q+.42,ting(91,1.1),.12)
q=S('5.4'); [(X.add(q+.2417*k,rec('klopft_413270',.42,.60,1.25,lo=140,pk=.8,r=.07),.34,.3),X.add(q+.2417*k,metall(880,.10),.09,.3),X.add(q+.2417*k,thud(.07,200),.20,.3)) for k in range(5)]
q=S('5.8'); X.add(q+.05,creak(.5),.12,.2); X.add(q+.12,rec('seufz_324895',0.,.6,.9,lo=150,pk=.5,r=.2),.07,.3); [stapf(q+.06+.30*k,.16,-.3) for k in range(2)]; X.add(S('5.12')-.22,hoch(.24,220,520),.10)
q=S('5.12')+.05; X.add(q,rec('knack_400653',7.0,8.2,1.15,lo=300,pk=.8,r=.3),.40,.1); X.add(q,impact(.5,70,.10),.20); X.add(q+.02,klapper(.16),.18,.1); X.add(q+.08,boing(),.14,.1); D.add(q+.16,ting(91,1.2),.13); jubel(q+.55,11,.6,.06); gluck(q+.56,.15); [X.add(q+.62+.314*k,klatsch(),.10,-.3) for k in range(4)]; [hopp(q+1.03+.483*k,.16,.2) for k in range(2)]
# 5b: die Geschichte
q=S('5b'); X.add(q+.10,zettel_(.28),.16,-.3); X.add(q+1.1,zettel_(.24),.11,-.3)
q=S('5b.8'); X.add(q-.04,whoosh(.14,True,400,3400),.12); X.add(q+.01,aaah(.32,560),.12,-.2); X.add(q+.02,quietsch(.24,1250),.05,-.2); X.add(q+.41,honk(690,.13),.13,-.2); X.add(q+.58,honk(610,.13),.12,-.2); X.add(q+.81,mon(46,.42),.20,-.2); X.add(q+.81,rumms(.2,60),.10)
z=te('5b')+.02; X.add(z,huell(creak(.66),[(0,.3),(.35,1),(.62,.8),(.66,0)]),.36,-.2); X.add(z,rec('quietschglas_344712',.0,.6,.55,lo=200,hi=2600,pk=.4,r=.1),.05,-.2); X.add(z+.20,tuch(.18),.10,.3); X.add(z+.70,thud(.06,240),.10,-.2)
# 6: abonnieren, dann kommt einer mit der Post
q=S('6')+.34; X.add(q-.30,whoosh(.28,True,300,3400),.14,-.3); X.add(q+.05,tick(1500),.38); X.add(q+.06,bump(),.34); X.add(q+.05,thud(.10,140),.34); [D.add(q+.12+.07*k,ting((77,81,84,89,93)[k],1.1),.20,(-.3,.3)[k%2]) for k in range(5)]; auf_(q+.56,.32); X.add(q+.55,pop(240,900,.13),.36); X.add(q+.57,boing(),.14); jubel(q+.60,9,.4,.05)
q=S('6.7'); a1=q+wd('6',8)-wd('6',7)+.10; a2=q+wd('6',10)-wd('6',7)+.08
for z,p in ((a1,-.3),(a2,.3)): X.add(z-.14,whoosh(.14,True,500,3800),.12,p); X.add(z,rec('riss_10394',.62,.80,.8,lo=300,pk=.7,r=.06),.24,p); X.add(z,karton(.10),.34,p); X.add(z,pop(520,240,.06),.28,p); X.add(z+.01,thud(.08,160),.26,p)
X.add(a2+.34,pop(420,1300,.10),.30); D.add(a2+.36,ting(91,1.2),.14); X.add(a2+.70,quietsch(.05,1050),.06); X.add(a2+.95,quietsch(.05,1200),.09); X.add(a2+.96,tick(1700),.12); X.add(a2+1.05,quietsch(.05,1000),.06)
# 7: zurueck zur Post
karre(S('7')-.05,S('7b')+.02,.17,.1); [stapf(S('7')+.10+.46*k,.17,-.3,.8) for k in range(6)]; [klein(S('7')+.02+.40*k,.14,.35) for k in range(7)]; X.add(S('7')-.15,whoosh(.4,False,250,2200),.10); X.add(te('7')+.08,rec('seufz_324895',0.,.7,1.3,lo=250,pk=.5,r=.25),.07,.3)
q=S('7b'); X.add(q-.06,rec('ladengl_192761',.0,.9,1.,lo=900,pk=.4,r=.4),.05,.5); X.add(q+.10,hoch(.75,150,340),.09); X.add(q+.10,creak(.6),.08); X.add(q+.88,quietsch(.06,760),.07); X.add(te('7b')+.10,rec('husten_399627',0.,.35,.9,lo=200,pk=.4,r=.1) if os.path.exists('../snd/raw/husten_399627.wav') else tuch(.2),.05,.2)
# 8: kein Name
q=S('8'); X.add(q+.42,huell(gleit(.95),[(0,0),(.1,1),(.8,.8),(.95,0)]),.20); X.add(q+.45,creak(.6),.10,.1); X.add(q+1.37,thud(.12,110),.26); X.add(q+1.37,karton(.12),.16)
q=S('8.6'); [X.add(q+.12+.24*k,tick(1350),.05,(-.2,.2)[k%2]) for k in range(3)]; z=wd('8',10); D.add(z,ting(69,1.8),.10); X.add(z+.70,runter(.35,300,190),.06)
q=S('8b'); z=wd('8b',4)-.25; X.add(z,whoosh(.30,True,250,2800),.14); X.add(z+.22,rec('papier_426815',.1,.45,.9,lo=400,pk=.5,r=.12),.13); D.add(wd('8b',4)+.02,glow(2.0,65),.09); X.add(te('8b')+.30,heart(),.16); X.add(te('8b')+.72,heart(),.10)
# 9: ich bin die Kiste gewohnt
q=S('9'); [X.add(q+.22+.45*k,tuch(.18),.15,.2) for k in range(2)]; [X.add(q+.24+.45*k,pfote(200),.08,.2) for k in range(2)]
q=S('9.3'); X.add(q+.02,karton(.15),.14); klack(q+.50,.40,-.1); klack(q+1.0,.42,.1,1.12); X.add(q+1.42,creak(.30),.14); X.add(q+1.42,runter(.32,300,170),.08); X.add(q+1.74,karton(.16),.20); X.add(q+1.76,thud(.12,100),.20)
q=S('9b'); auf_(q+.05,.24,.2); D.add(wd('9b',2)+.02,ting(81,.9),.10); X.add(te('9b')+.08,clock(),.10); X.add(te('9b')+.46,clock(),.08)
q=S('9c'); X.add(wd('9c',0)+.10,tuch(.3),.08); X.add(wd('9c',5)+.55,rec('seufz_324895',0.,.7,.8,lo=120,pk=.5,r=.25),.06)
q=S('9c.6'); X.add(q+.03,rec('papier_426816',.1,.5,1.,lo=500,pk=.5,r=.12),.14); [(X.add(q+.36+.10*k,flapp(.06),.16,-.4+.2*k),D.add(q+.38+.10*k,ting((72,74,77,79,81)[k],1.5),.10,-.4+.2*k)) for k in range(5)]
q=S('9c.m'); X.add(q+.10,rec('schnief_157163',0.,.42,1.3,lo=350,pk=.5,r=.12),.12); X.add(q+.74,tick(1250),.26); X.add(q+.74,whoosh(.22,True,300,2600),.11); D.add(q+.76,ting(77,1.4),.12)
# 10: der Stift
q=S('10'); [stapf(q-.02+.24*k,.18,-.2,1.1) for k in range(2)]; X.add(q+.30,rec('schnief_157163',0.,.42,.85,lo=200,pk=.5,r=.12),.09,.3); z=wd('10',5)-.04; X.add(z-.14,whoosh(.20,True,400,3600),.14); D.add(z+.04,ting(89,1.6),.17); D.add(z+.06,shimmer(.8,89),.06)
q=S('10.w'); X.add(q+.12,rec('schreiben_392153',.2,.62,1.15,lo=500,pk=.7,r=.08),.34); X.add(q+.12,whoosh(.34,True,500,4800),.14)
for k in range(4): z=q+.62+.255*k; X.add(z,rec('schreiben_392153',.2+.1*k,.42+.1*k,(1.0,1.1,1.0,.92)[k],lo=500,pk=.7,r=.06),.34,-.3+.2*k); D.add(z+.02,ting((72,77,77,81)[k],1.6),.16,-.3+.2*k)
X.add(q+1.66,tick(1400),.22); D.add(q+1.68,shimmer(1.0,89),.08)
q=S('10b'); X.add(q+.02,tuch(.3),.08); X.add(q+.10,heart(),.20); X.add(te('10b')+.12,rec('schnief_157163',0.,.42,.78,lo=180,pk=.5,r=.12),.10); X.add(te('10b')+.06,heart(),.18)
q=S('10c'); druecken(q+.06,.30); X.add(q+.4,tuch(.4),.10); D.add(te('10c')+.02,shimmer(1.3,89),.09)
q=S('10c.d')+.62; X.add(q-.18,whoosh(.18,True,400,3800),.18,-.2); X.add(q,stempel(),.38,-.1); X.add(q,thud(.14,110),.36); X.add(q+.02,karton(.12),.24); gluck(q+.08,.17,0,(77,81,84,89)); jubel(q+.10,10,.5,.05); X.add(q+.34,rec('schnief_157163',0.,.42,.9,lo=200,pk=.5,r=.12),.10,-.4)
# 11: es klingelt
q=S('11'); [X.add(q+.05+.16*k,munch_(k%2+1),.10,(-.3,.3)[k%2]) for k in range(2)]; z=wd('11',3)+.01; D.add(z,ting(88,1.3),.34); X.add(z,metall(1320,.5),.10); D.add(z+.30,ting(84,1.6),.34); X.add(z+.30,metall(1050,.6),.10); X.add(z+.10,thud(.10,130),.22); X.add(z+.10,rec('besteck_406428',.0,.4,1.,lo=600,pk=.5,r=.2),.09)
q=S('11.4'); X.add(q+.08,rec('tuer_264154',0.,.6,1.1,lo=80,pk=.6,r=.2),.20,-.4); [(X.add(q+.02+.143*k,karton(.09),.20,.3),X.add(q+.02+.143*k,klapper(.05),.07,.3)) for k in range(7)]; X.add(q+.40,rec('gasp_397317',0.,.5,1.2,lo=300,pk=.5,r=.12),.12,-.4); X.add(q+.55,mon(74,.36),.10,.3)
q=S('11b'); auf_(q+.02,.36); X.add(q+.02,pop(240,880,.12),.38); X.add(q+.04,boing(),.12); [X.add(q+.30+.42*k,whoosh(.12,True,700,4200),.08,.3) for k in range(6)]; X.add(wd('11b',4)-.06,whoosh(.20,True,350,3400),.14,-.3); X.add(te('11b')+.10,mon(66,.32),.09)
q=S('11c'); schluerf(q+1.20,.50,.17,-.1); X.add(q+1.74,gulp(),.14); D.add(q+1.80,ting(84,1.),.10); [X.add(q+.42+.72*k,filt(noise(.34),'high',2600)*np.linspace(1,0,int(.34*SR)),.030,.5) for k in range(2)]; [X.add(q+1.0+.20*k,tick(620),.10,.5) for k in range(5)]
# 12: das Ketchup-Duell
q=S('12'); X.add(q+.05,creak(.3),.07,-.3); [X.add(q+.12+.449*k,quietsch(.05,1000),.05,(-.3,.3)[k%2]) for k in range(3)]; D.add(wd('12',4),ting(77,1.),.09)
for i,p in (('12.a',-.2),('12.b',.2)): q=S(i); X.add(q-.05,whoosh(.18,True,300,2600),.16,p); X.add(q+.02,impact(.45,58,.10),.20,p); X.add(q+.24,quietsch(.06,900),.06,p)
q=S('12.c'); [X.add(q+.10,whoosh(.18,True,450,4600),.20,p) for p in (-.4,.4)]; [(X.add(q+.22+.03*k,tick(1100-200*k),.28,(-.4,.4)[k]),X.add(q+.22+.03*k,tuch(.10),.14,(-.4,.4)[k])) for k in range(2)]; z=q+.75; X.add(z,rec('klirr_416288',0.,.35,1.35,lo=900,pk=.5,r=.15),.09); X.add(z,klapper(.04),.12); X.add(z,tick(1500),.26); D.add(z,ting(93,1.3),.22); jubel(z+.06,8,.35,.05)
# 13: noch ein Paket
q=S('13'); D.add(q+.04,shimmer(1.4,84),.09); [D.add(q+.35+.34*k,ting((84,89,93)[k],1.1),.07,(-.3,.3)[k%2]) for k in range(3)]; a_=wd('13',6)-.05; [(X.add(a_+.2417*k,bump(),.28*.6**k),X.add(a_+.2417*k,karton(.12),.30*.6**k),X.add(a_+.2417*k,klapper(.08),.10*.6**k)) for k in range(3)]
q=S('13.o'); auf_(q+.06,.36); X.add(q+.05,pop(260,1100,.14),.38); X.add(q+.06,poof(.5),.26); D.add(q+.10,shimmer(1.6,89),.12); gluck(q+.12,.17,0,(77,81,84,89)); jubel(q+.14,12,.7,.05); X.add(q+.50,aaah(.9,118),.09,-.4); X.add(q+.62,aaah(.8,150),.08,.4); [D.add(q+.55+.33*k,ting((89,93,96)[k],1.),.08,(-.3,.3)[k%2]) for k in range(3)]
q=S('13.k'); [(X.add(q+.04+.3696*k,filt(tuch(.16),'high',1800),.24,(-.4,.4)[k%2]),X.add(q+.05+.3696*k,filt(noise(.10),'band',[2500,7000])*np.linspace(1,0,int(.10*SR)),.028,(-.4,.4)[k%2])) for k in range(7)]; X.add(q+.90,tick(900),.20); X.add(q+.92,quietsch(.05,1100),.05); X.add(q+1.02,tuch(.20),.12); [D.add(q+1.35+.33*k,ting((93,96,101)[k],1.),.07,(-.3,.3)[k%2]) for k in range(3)]
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
