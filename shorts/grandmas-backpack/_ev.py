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
# ---------- Klaenge fuer diesen Short ----------
def nadel(a,b,rate,g,pan=0.):                                                    # Stricknadeln klicken
    q=a; i=0
def quak(d=.34,f=300,m=1.):                 # QUAAAK: Schnarrton durch zwei wandernde "Schnabel"-Bereiche
    t=T(d); u=t/d; f0=f*(1.10-.30*u+.10*np.exp(-t/.02))*(1+.025*np.sin(2*np.pi*41*t)); ph=2*np.pi*np.cumsum(f0)/SR; s=np.tanh(1.6*sum(np.sin(k*ph)/k**.5 for k in range(1,18))); tief=filt(s,'band',[380,900]); mitte=filt(s,'band',[900,1550]); hell=filt(s,'band',[2300,3500]); w=np.clip(t/(.22*d),0,1); y=tief*(1.0-.55*w)+mitte*(.35+.75*w)+hell*(.15+.55*w)+filt(noise(d),'band',[900,3200])*.10
    e=np.minimum(1,t/.010)*np.where(u<.74,1.,np.exp(-(t-.74*d)/.022)); return fade(y/(abs(y).max()+1e-9)*.62*m*e,.001,.012)
# ---------- Klaenge fuer diesen Short ----------
def amb(n_,a,b,g,pan=0.,lo=None,hi=None,k=1.,von=0.,bis=None): A.add(a,loop(n_,max(.4,b-a),von,bis,k,lo,hi,.5,.35),g,pan)
def stapf(q,g=.3,pan=0,k=1.): X.add(q,step(112*k),g,pan); X.add(q,pfote(120*k),g*.35,pan)
def frage(q,g=.2,pan=0): X.add(q,pop(520,1150,.09),g,pan); X.add(q+.10,pop(760,1500,.07),g*.6,pan)
def pingu(q,g=.3,pan=0,d=.30,f=235): x=quak(d,f,1.); t=np.arange(len(x))/SR; X.add(q,x*(.72+.28*np.sin(2*np.pi*27*t)),g,pan)              # Pinguin: heiseres Troeten
def watsch(a,b,rate,g,pan=0):
    q=a
    while q<b: X.add(q,patsch(),g*(.8+.4*rs.random()),pan); q+=1/rate
def schnipp(q,g=.3,pan=0,k=0): X.add(q,rec('schere_389269',(.0,.42,.86)[k%3],(.30,.72,1.16)[k%3],1.08,lo=700,pk=.6,r=.05),g,pan); X.add(q+.05,tick(3100),g*.35,pan)
def raus(q,g=.4,pan=0): X.add(q-.05,suck(.16),g*.7,pan); X.add(q+.10,pop(420,1250,.09),g,pan); X.add(q+.02,tuch(.22),g*.6,pan)                # etwas flutscht aus dem Rucksack
def blitz(q,g=.24): X.add(q-.34,rever(.36),g); X.add(q-.01,whoosh(.3,False,300,4200),g*.8); D.add(q,ting(86,1.2),g*.5); X.add(q,shut(),g*.6)       # so war es wirklich
def prop_(a,b,g,pan=0.,k=1.): X.add(a,loop('propeller_403316',b-a,2.,9.5,k,lo=70,hi=5200,pk=.5),g,pan)
# --- Umgebung ---
A.b+=st(150,900)*(an((0,S('1b'),.35),(S('1b'),S('4b'),.6),(S('5'),S('6'),.6),(S('6'),S('7'),.35),(S('7'),S('16f'),.55))*.009)[:,None]; A.b+=st(260,1500)*(an((S('16f'),END,.8))*.016)[:,None]
for a_,b_,g_ in ((S('1b'),S('2b'),.06),(S('3'),S('4b'),.06),(S('5'),S('6'),.06),(S('7'),S('9.5'),.08),(S('10'),S('11r'),.05),(S('12v'),S('14'),.07),(S('14'),S('16f'),.09)): amb('voegel_398736',a_,b_,g_,.3,lo=1500,von=1.)
amb('bus_336648',S('4b'),S('5'),.17,0,lo=60,hi=2600,von=16.,bis=26.); amb('regen_387225',S('2b')+.05,S('3')-.06,.17,0,lo=500,hi=8000); amb('wind_400992',S('16f'),END,.13,0,lo=200,hi=2600,von=1.); amb('grille_429181',S('7')+.1,S('8'),.035,.4,lo=2000)
# --- Uebergaenge ---
no=('1','1.7','2b','3r','4c','5','5b.2','5b.4','5d','6','6b','6b.4','7','7.5','8','9.5','10','11r','11s','11p','12v','13','13b','13c','14.4','15b','15c','16f','17','18','18p')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Oma huepft auf dem Fallschirm herum, bis er in den Rucksack passt
for k in range(1,5):
    z=(k*np.pi-.9)/5.4
    if z<S('1.7')-.05: X.add(z,tuch(.26),.50); X.add(z,poof(.30),.30); X.add(z+.01,thud(.2,92),.40); X.add(z+.03,creak(.20),.15); X.add(z+.05,quietsch(.12,360+40*k),.15); X.add(z+.13,hoch(.16,240,520),.12)
X.add(.06,karton(.2),.16); q=S('1.7'); X.add(q-.02,suck(.22),.50); X.add(q+.13,shut(),.50); X.add(q+.14,bump(),.36); X.add(q+.15,klapper(.12),.18); D.add(q+.20,ting(95,1.2),.20); D.add(wd('1',11)-.02,ting(100,1.4),.18) if len(L['1']['words'])>11 else None
q=S('1b'); z=wd('1b',3)-.06; X.add(q+.02,tuch(.18),.10); X.add(z-.34,riser_(.34,220,900),.20); X.add(z,pop(260,900,.12),.38); X.add(z,poof(.7),.40); X.add(z+.01,impact(1.0,56,.4),.40); X.add(z+.02,flapp(.16),.46); X.add(z+.10,tuch(.6),.44); X.add(z+.05,rec('gasp_414213',0.,.8,1.25,lo=250,pk=.5),.20); X.add(z+1.05,runter(.20,700,260),.12); X.add(z+1.25,tuch(.4),.46); X.add(z+1.25,thud(.26,84),.42); X.add(z+1.27,poof(.4),.22)
# 2: der Regenschirm.  Es regnet nur auf ihn
q=S('2'); z=wd('2',4)+.05; X.add(z-.30,suck(.12),.26); X.add(z-.20,schirm(),.42); X.add(z-.16,flapp(.12),.30); X.add(z+.14,rec('kicher_343991',0.,.8,1.05,lo=250,pk=.5,r=.1),.20,.4); X.add(z+.40,rec('kicher_351170',0.,.5,1.1,lo=250,pk=.5,r=.1),.14,-.4)
q=S('2b'); X.add(q-.02,rec('regen_387225',4.,4.0+S('3')-q,1.,lo=700,hi=9000,pk=.5,r=.12),.42,0); [X.add(q+.05+.052*k,tropf(520+520*rs.random()),.075,rs.random()*.5-.25) for k in range(int((S('3')-q-.2)/.052))]; X.add(q-.06,bump(),.20); X.add(te('2b')+.30,seufz(.5,330),.12)
# 3: die Ersatzhose.  RATSCH
q=S('3'); z=wd('3',3); raus(z-.24,.42); [schnipp(q+.10+.349*k,.12,-.6,k) for k in range(4)]; X.add(z+.02,flapp(.12),.24)
q=S('3r'); D.add(q+.03,ting(103,1.1),.24,.5); D.add(q+.12,ting(108,1.),.16,.5); X.add(q+.08,creak(.24),.10); z=q+.42; X.add(z-.01,rec('riss_10394',.62,1.12,1.12,lo=250,pk=.85,r=.08),.95); X.add(z,karton(.2),.40); X.add(z+.02,rec('gasp_397317',0.,.7,1.15,lo=300,pk=.5,r=.2),.22,.3); X.add(z+.16,rec('kicher_343991',0.,.8,1.0,lo=250,pk=.5,r=.1),.22,.5)
q=S('3b'); [X.add(q+.06+.349*k,quietsch(.10,(420,470)[k%2]),.12,.2-.1*k) for k in range(5)]; [stapf(q+.06+.349*k,.24,.2-.1*k,.95) for k in range(5)]; X.add(q+.05,rec('lachen_434108',.35,2.0,1.12,lo=250,pk=.5,r=.4),.17,.5)
# 4: ein Fisch.  Und ein Pinguin im Bus
q=S('4'); z=wd('4',3); raus(z-.24,.46); X.add(z-.08,rec('platsch_361030',0.,.5,1.2,lo=250,pk=.5,r=.15),.36)
for k in range(5):
    a_=z+.55+np.pi/16*(k+.5)
    if a_<S('4b')-.04: X.add(a_,patsch(),.62*np.exp(-.32*k),(-.2,.2)[k%2]); X.add(a_,rec('platsch_402402',0.,.22,1.3,lo=300,pk=.6,r=.08),.40*np.exp(-.32*k),(-.2,.2)[k%2])
q=S('4b'); [X.add(q+.12+.331*k,klapper(.09),.10,(-.4,.4)[k%2]) for k in range(9)]; X.add(q+.02,bremse(.2),.08,.5); z=wd('4b',4); D.add(z+.02,ting(74,1.),.14); X.add(z+.58,quietsch(.16,300),.16); X.add(z+.62,rec('atem_409743',.2,.7,1.2,lo=250,pk=.4,r=.1),.10,.3)
q=S('4c'); n_=te('4c')+.15; X.add(n_-.24,quietsch(.14,340),.16); X.add(n_+.10,tick(1500),.24); X.add(n_+.22,tick(1300),.16); pingu(n_+.30,.40,0,.26)
# 5: heute bleibe ich am Boden
q=S('5'); [X.add(q+.02+.45*k,tuch(.30),.30,-.2+.1*k) for k in range(6)]; [X.add(q+.12+.45*k,gleit(.25),.10) for k in range(6)]; [stapf(q+.62+.21*k,.34,.6-.25*k) for k in range(5)]; X.add(q+.3,creak(.5),.08,.4); X.add(q+1.3,creak(.5),.08,.5)
q=S('5b'); [X.add(q+.04+np.pi/11*k,thud(.16,130-12*k),.42) for k in range(3)]; [X.add(q+.05+np.pi/11*k,tuch(.12),.24) for k in range(3)]
q=S('5b.2'); X.add(q-.02,creak(.34),.30,.1); X.add(q+.08,whoosh(.46,True,260,2400),.30,.1); X.add(q+.34,tuch(.2),.16); X.add(q+.46,creak(.26),.18,-.1)
q=S('5b.4'); [X.add(q+.02+.598*k,whoosh(.26,True,600,5200),.24,0) for k in range(3)]; [X.add(q+.16+.598*k,patsch(),.34,0) for k in range(3) if q+.16+.598*k<S('5c')]; [X.add(q+.17+.598*k,tuch(.10),.20) for k in range(2)]
q=S('5c')
for k in range(1,4):
    z=q+np.pi/4.4*k-.36
    if q<z<S('5d')-.05: X.add(z-.02,boing(),.46,.2); X.add(z,quietsch(.18,520),.16,.2); X.add(z+.02,thud(.2,86),.26,.2); X.add(z+.14,whoosh(.34,True,300,2600),.12,.2)
q=S('5d'); X.add(q-.02,metall(620,.5),.18,.1); X.add(q,bump(),.44); X.add(q+.01,impact(.9,54,.3),.32); [X.add(q+.10+.09*k,metall((620,700)[k%2],.14),.07,.1) for k in range(8)]; X.add(ts('5d')+.05,klapper(.5),.16)
# 6: abonnieren, dann packt sie auch deinen Rucksack
q=S('6'); w_=wd('6',5) if len(L['6']['words'])>5 else te('6')-.6; X.add(q+.05,tuch(.25),.12); X.add(w_-.48,whoosh(.42,True,300,3600),.24); X.add(w_-.12,bump(),.40); X.add(w_+.10,shut(),.46); X.add(w_+.10,bump(),.36); [D.add(w_+.13+.08*k,ting((91,96,103)[k],1.3),.27-.03*k) for k in range(3)]; X.add(w_+.14,rec('jubel_403057',.5,1.4,1.08,lo=300,pk=.5,r=.3),.14); X.add(w_+.12,poof(.4),.18)
q=S('6b'); z=wd('6b',3); raus(z-.30,.50,-.2); X.add(z-.02,pop(700,260,.12),.36,-.2); D.add(z+.04,ting(95,1.),.18,-.2)
q=S('6b.4'); X.add(q-.05,whoosh(.3,True,140,1200),.20); X.add(q+.02,impact(1.4,38,.2),.40); X.add(q+.42,rec('donner_399327',.2,2.2,.9,lo=40,hi=900,pk=.6,r=.8) if glob.glob('../snd/raw/donner_399327.wav') else rumms(1.2,34),.36); X.add(q+.95,tropf(520),.20)
# 7: drei Uhr.  Nichts passiert
q=S('7'); [D.add(q+.06+.36*k,rec('uhrgong_388314',3.13,5.4,1.12,lo=90,pk=.6,r=1.),.34,.2) for k in range(3)]; X.add(q+.10,klapper(.7),.12,-.3); q=S('7.5'); X.add(q+.08,tuch(.24),.18); X.add(q+.40,creak(.16),.07); [D.add(q+.30+.42*k,tropf(1300-140*k),.05,.3) for k in range(4)]; X.add(q+1.15,grille(.5),.12,.3)
# 8: du hast dich geirrt!
q=S('8'); w_=wd('8',1); z=q+.04; k=0
while z<w_-.03: stapf(z,.34+.02*k,-.1,1.05); z+=.165; k+=1
[X.add(w_+.02+.393*i,pfote(150),.26) for i in range(1,5)]; X.add(w_+.02,whoosh(.2,True,300,2600),.14); X.add(w_+.05,rec('jubel_403057',.5,1.3,1.15,lo=350,pk=.5,r=.3),.08)
# 9: das Flugzeug springt nicht an
q=S('9'); X.add(q+.16,rec('schluessel_433669',.55,1.5,1.1,lo=700,pk=.5,r=.2),.20,-.2); q=S('9.5'); z=q
for k in range(9): a_=(k/9)**.5*.60; X.add(q+a_,thud(.10,95+8*k),.26+.02*k,.1); X.add(q+a_,tick(700+90*k),.16,.1)
X.add(q,rec('motor_410131',1.95,2.75,1.15,lo=60,hi=4200,pk=.7,r=.1)[:int(.62*SR)],.50,.1); X.add(q+.61,impact(1.2,48,.6),.38,.1); X.add(q+.61,rec('kork_379407',0.,.30,.8,lo=80,pk=.7,r=.1),.36,.1); X.add(q+.62,metall(330,.6),.16,.1); X.add(q+.64,poof(.9),.44,.1); X.add(q+.90,runter(.5,420,120),.18,.1); [X.add(q+1.05+.21*k,klapper(.08),.10-.02*k,.1) for k in range(4)]; X.add(q+1.42,metall(1500,.22),.10,.2)
# 10: das...  WAS?
q=S('10'); X.add(q-.04,whoosh(.18,True),.08); X.add(q+.06,tick(1400),.14); X.add(te('10')+.05,impact(1.0,44,.15),.24); X.add(te('10')+.12,riser_(.40,200,1200),.20)
# 11: so war es wirklich
q=S('11r'); blitz(q); X.add(q,rec('regen_387225',8.,8.0+S('11s')-q,1.,lo=700,hi=9000,pk=.5,r=.1),.30,-.2); X.add(q+.02,rec('sprueh_344664',.02,.9,.8,lo=300,pk=.5,r=.1),.22,.3); X.add(q+.90,rec('sprueh_344664',1.4,2.0,.8,lo=300,pk=.5,r=.1),.16,.3); X.add(q+1.0,rec('kicher_351170',0.,.5,.86,lo=200,pk=.5,r=.1),.24,.4)
q=S('11s'); blitz(q); [schnipp(q+.10+.349*k,.52,-.2,k) for k in range(5)]; [X.add(q+.02+.33*k,tuch(.10),.10,-.4) for k in range(5)]
q=S('11p'); blitz(q); X.add(q+.02,loop('bus_336648',S('12v')-q-.05,17.,26.,.9,lo=60,hi=1600,pk=.5),.16); X.add(q+.12,quietsch(.5,300),.20); X.add(q+.70,quietsch(.45,360),.18); [X.add(q+.10+.40*k,tuch(.22),.24) for k in range(4)]; X.add(q+.30,creak(.4),.16); pingu(q+.78,.44,.1,.30,250); X.add(q+1.45,pop(700,300,.10),.28); X.add(q+1.47,bump(),.24); [X.add(q+.2+.13*k,patsch(),.08,.1) for k in range(4)]
# 12/13: warum
q=S('12v'); X.add(q-.30,rever(.32),.16); D.add(q,ting(79,1.6),.10); X.add(q+.12,tuch(.2),.08); X.add(S('13b')+.02,tuch(.24),.12); X.add(te('13b')-.02,rec('schnuef_118965',0.,.7,1.1,lo=250,pk=.4,r=.1),.10)
q=S('13c'); X.add(q+.62,whoosh(.44,False,200,2200),.12); D.add(q+.86,shimmer(1.4,84),.20); [D.add(q+.90+.10*k,ting((91,95,98,103)[k],1.),.12,(-.2,.2)[k%2]) for k in range(4)]
# 14: am naechsten Morgen: Schleife zu, Schleife auf
q=S('14'); [X.add(q+.06+.21*k,tuch(.16),.26,(-.1,.1)[k%2]) for k in range(4)]; [X.add(q+.12+.21*k,zettel_(.12),.10) for k in range(4)]; X.add(q+.93,slide(300,1100,.10),.24); X.add(q+.95,tuch(.12),.30); D.add(q+.97,ting(98,1.),.20)
q=S('14.4'); X.add(q+.10,tick(1500),.08); X.add(q+.42,tick(1350),.08); X.add(q+.64,slide(1100,300,.16),.36); X.add(q+.66,tuch(.2),.40); X.add(q+.67,flapp(.10),.30); X.add(q+.98,pop(700,980,.07),.10)
q=S('15'); X.add(q+.02,tuch(.14),.06); q=S('15b'); X.add(q-.02,tuerb(),.34,.4); X.add(q+.02,bump(),.26,.4); [stapf(q+.14+.105*k,.36,.4-.1*k,1.15) for k in range(7)]; [D.add(q+.12+.07*k,ting((88,91,95,100,103)[k],.8),.12,.3-.1*k) for k in range(5)]
q=S('15c'); [X.add(q+.02+.16*k,tuch(.14),.22,(-.1,.1)[k%2]) for k in range(4)]; X.add(q+.61,slide(300,1100,.10),.24); D.add(q+.64,ting(98,1.2),.22); D.add(q+.72,ting(103,1.2),.16)
# 16: das Flugzeug reparieren und los
q=S('16'); e_=np.pi/7.5
for k in range(5): X.add(q+.10+e_*k,metall((900,1040,860,980,1120)[k],.26),.17,-.3); X.add(q+.10+e_*k,stock_(),.18,-.3)
watsch(q+.05,q+1.8,5,.14,-.4); pingu(q+.62,.20,-.4,.18,260); X.add(q+1.0,rec('schluessel_433669',2.4,3.4,1.1,lo=700,pk=.5,r=.2),.10)
q=S('16f'); X.add(q-.34,riser_(.36,160,700),.22); X.add(q-.05,whoosh(.9,True,200,4200),.46); prop_(q-.02,S('18p')+.05,.24); X.add(q+.02,motor(1.1),.16); X.add(q+.15,rec('jubel_403057',.5,1.5,1.12,lo=350,pk=.5,r=.3),.12); D.add(q+.2,shimmer(1.4,81),.12)
# 17/18: wo ist der zweite Fallschirm?
X.add(S('17')-.04,whoosh(.24,True,240,2400),.14); X.add(te('17')+.02,impact(1.0,46,.12),.26); X.add(te('17')+.30,creak(.30),.10); X.add(S('18')-.02,whoosh(.2,True,240,2400),.10); D.add(te('18')+.06,ting(74,1.2),.12)
q=S('18p'); X.add(q-.06,flapp(.2),.50); X.add(q-.02,tuch(.6),.36); X.add(q,poof(.6),.26); [X.add(q+.25+.33*k,flapp(.13),.16,(-.3,.3)[k%2]) for k in range(9)]; pingu(q+.42,.55,0,.30,240); [X.add(q+.95+.25*k,patsch(),.10,.2) for k in range(4)]; pingu(q+2.05,.40,0,.22,260); X.add(q+.1,loop('propeller_403316',2.8,2.,9.5,1.12,lo=200,hi=3200,pk=.5)*np.linspace(1,.25,int(2.8*SR)),.13,.4); X.add(q+.55,rec('kindschrei_222583',.05,1.1,1.1,lo=350,hi=4200,pk=.5,r=.3),.09,.5)
z=END-.62; X.add(z,whoosh(.60,True,160,2600),.44); X.add(z+.34,tuch(.30),.60); X.add(END-.16,poof(.3),.30)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
