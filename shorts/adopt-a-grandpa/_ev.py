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
# ---------- Klaenge fuer diesen Short ----------
def amb(n_,a,b,g,pan=0.,lo=None,hi=None,k=1.,von=0.,bis=None): A.add(a,loop(n_,max(.4,b-a),von,bis,k,lo,hi,.5,.35),g,pan)
def stapf(q,g=.3,pan=0,k=1.): X.add(q,step(112*k),g,pan); X.add(q,pfote(120*k),g*.35,pan)
def schlurf(q,g=.2,pan=0,k=1.): X.add(q,rec('schnee_420552',.3,.62,1.5*k,lo=500,hi=4500,pk=.5,r=.12),g*.55,pan); X.add(q+.03,pfote(96*k),g,pan)          # Hausschuhe
def stpl(q,g=.6,k=1.,hall=.25): X.add(q-.02,stempel(),g); X.add(q,thud(.12,92*k),g*.85); X.add(q+.02,holz_(),g*.25); D.add(q,thud(.10,120*k),g*hall)
HU_='395199'; KE_='171942'; KO_=(.0,.16); LN_=te('20')
def holz_(): return stock_()
def stapf_(f): return pfote(f)
def gluck(q,g=.14,pan=0,m=(84,88,91,96)): [D.add(q+.055*k,ting(z,1.1),g,pan+(-.2,.2)[k%2]) for k,z in enumerate(m)]
def glas(q,g=.3,pan=0,k=1.): X.add(q,rec('klopft_412858',1.0,1.14,1.35*k,lo=300,pk=.7,r=.05),g,pan); X.add(q,ting(103,.10),g*.20,pan)                       # Finger an der Scheibe
def quiet(q,a,d,g=.2,pan=0,k=1.): X.add(q,rec('quietschglas_344712',a,a+d*k,k,lo=500,hi=7000,pk=.6,r=.06),g,pan)                                       # Finger quietscht auf Glas
def tell(q,g=.3,pan=0,k=1.): X.add(q,rec('tasse_365519',.36,.80,1.*k,lo=500,pk=.7,r=.2),g,pan); X.add(q,thud(.06,210),g*.5,pan)                          # Teller auf den Tisch
def laden(q,g=.2,pan=0,k=1.): X.add(q,rec('ladengl_192761',0.,.85,k,lo=600,pk=.6,r=.25),g,pan)
def schnorch(q,g=.10,pan=0,k=1.): X.add(q,rec('schnarch_432996',7.0,8.6,k,lo=120,hi=3000,pk=.5,r=.3),g,pan)
def grillen(a,b,g=.05): amb('grille_429181',a,b,g,.4,lo=2000); amb('grille_429181',a,b,g*.6,-.45,lo=2400,k=1.1,von=2.)
# --- Umgebung ---
TAG=((S('1'),S('4')),(S('9'),S('10')+.6)); SPAET=((S('10')+.4,S('12')),(S('12c'),S('13.10')),(S('14y'),S('16z')+.1)); NACHT=((S('6'),S('8')),(S('8b')+.55,S('9')),(S('13.10')+1.0,S('14y')))
for a_,b_ in TAG: amb('voegel_398736',a_,b_,.050,-.3,lo=1500,von=1.); amb('menge_399070',a_,b_,.020,.3,lo=300,hi=2600,von=3.,bis=9.)
for a_,b_ in SPAET: amb('voegel_398736',a_,b_,.026,-.3,lo=1800,von=4.,k=.92); amb('wind_407010',a_,b_,.022,.3,lo=200,hi=1600)
for a_,b_ in NACHT: grillen(a_,b_,.05); amb('wind_400992',a_,b_,.018,.0,lo=120,hi=900)
amb('uhrgong_388314',S('17'),S('18')-.02,.0001) if 0 else None
[X.add(S('17')+.20+.62*k,tick((880,700)[k%2]),(.13,.10)[k%2],.35) for k in range(6)]; [D.add(S('17')+.20+.62*k,tick((880,700)[k%2]),.05,.35) for k in range(6)]; amb('wind_400992',S('17'),S('18'),.014,0,lo=120,hi=700)
amb('kneipe_421168',S('18z'),END,.050,.2,lo=200,hi=3200,von=.2,bis=5.); grillen(S('18'),END,.030)
# --- Uebergaenge ---
no=('1','1.9','2.6','2.9','2.12','3.4','4b','6.9','6b','6b.4','7','7b','8.7','8.12','8b','10c','11.9','12','12.4','12b','12c','13','13.10','14','14.4','14.9','14y','14z','15','15y','15b','15z','15w','16','16.5','17','17z','18','19','19.3','20','20z')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Der Laden voller Opas
X.add(.07,pop(300,820,.10),.34); X.add(.12,tuch(.25),.12); [X.add(.35+.42*k,tuch(.14),.08,(-.4,0,.4)[k%3]) for k in range(4)]; D.add(wd('1',4)+.02,ting(84,1.2),.14); gluck(wd('1',8),.13); X.add(wd('1',8)+.02,rec('ladengl_192761',0.,.8,1.1,lo=700,pk=.5,r=.3),.09,.3)
q=S('1.9'); X.add(q-.05,whoosh(.2,True,400,4200),.20); X.add(q+.18,thud(.10,230),.42); glas(q+.18,.34,.0,.9); X.add(q+.20,boing(),.10); quiet(q+.34,3.2,.28,.12,-.2,1.2); quiet(q+.80,1.6,.24,.10,.2,1.3)
q=S('1b'); a_=wd('1b',2); e_=wd('1b',4)+.30; X.add(q-.05,whoosh(.35,True,300,3400),.22)
for k in range(1,15): z=a_+(e_-a_)*k/14; X.add(z-.02,stempel(),.10+.006*k,(-.25,.25)[k%2]*(k<14)); X.add(z,thud(.06,130-3*k),.14+.02*k)
stpl(e_,.24,.9,.5); X.add(e_+.12,runter(.40,420,170),.10)
# 2: Die kleinen Schilder
q=S('2'); [X.add(q+.10+.23*k,karton(.12),.15,(-.4,0,.4)[k]) for k in range(3)]; D.add(wd('2',5)+.02,ting(86,1.),.13)
q=S('2.6'); X.add(q-.03,pop(420,950,.08),.24,-.2); X.add(q+.10,rec('lachen_148915',.0,1.25,1.0,lo=140,pk=.6,r=.35),.24,-.2); [X.add(q+.16+.331*k,klatsch(),.12,-.3) for k in range(4)]; X.add(q+.95,rec('seufz_'+SEU_,0.,.6,1.15,lo=150,pk=.5,r=.2),.10,.4)
q=S('2.9'); X.add(q-.03,pop(480,1050,.08),.22); X.add(q+.03,rec('hund_420449',0.,.24,1.15,lo=200,pk=.7,r=.06),.24,.3); X.add(q+.30,rec('hund_420449',0.,.24,1.6,lo=300,pk=.7,r=.06),.15,-.3); X.add(q+.02,rec('hundk_427871',4.,4.6,1.2,lo=300,pk=.6,r=.15),.12,.1)
q=S('2.12'); X.add(q-.03,pop(260,520,.09),.20); schnorch(q+.10,.26,.0,1.1); [X.add(q+.35+.36*k,pop(500+90*k,760+90*k,.07),.07,.3) for k in range(3)]
q=S('2b'); a_=wd('2b',3)-.04; X.add(a_,whoosh(.20,True,400,3600),.16); X.add(a_+.16,karton(.18),.26); X.add(a_+.30,thud(.14,140),.22); D.add(a_+.32,mon(65,.9),.12); X.add(a_+.55,rec('seufz_'+SEU_,0.,1.,.92,lo=120,pk=.5,r=.3),.12)
# 3: Ein bisschen kaputt
q=S('3'); laden(q+.05,.07,.4,1.05); X.add(q+.20,tuch(.2),.08,-.3)
z=wd('3',8)+.02; X.add(z-.30,creak(.28),.20); X.add(z,rec('ast_354095',0.,.4,1.05,lo=300,pk=.9,r=.12),.44); X.add(z,stock_(),.40); X.add(z+.09,thud(.26,78),.52); X.add(z+.09,bump(),.30); X.add(z+.13,boing(),.20); [X.add(z+.24+.10*k,holz_(),.18*(.7**k),.3) for k in range(4)]
q=S('3z'); [stapf(q+.06+.33*k,.22,(-.15,.15)[k%2],1.05) for k in range(2)]; laden(q+.02,.11,-.3,.98); X.add(q+.20,rec('kicher_351170',0.,.45,1.25,lo=350,pk=.5,r=.15),.09,.2)
# 4: jeden Tag dieselbe Geschichte
q=S('4'); X.add(q+.02,tick(1300),.16); D.add(q+.04,ting(79,.9),.10)
for k,z in enumerate((wd('4',2)-.05,wd('4',5)-.05,S('4b'))): X.add(z-.03,flapp(.10),.32,(-.1,.1,0)[k]); X.add(z,tick((1200,1100,900)[k]),.20); D.add(z+.02,ting((81,83,76)[k],.9),.10)
X.add(wd('4',5)+.45,rec('gaehn_240139',.3,1.2,1.1,lo=200,pk=.5,r=.3),.09,.3); [X.add(S('4b')+.3+.45*k,tuch(.12),.07,(-.3,.3)[k%2]) for k in range(4)]
# 5: Immer ein Teller zu viel
q=S('5'); h=wd('5',3); X.add(q+.05,tuch(.2),.10,-.3); X.add(h-.50,whoosh(.42,True,300,2600),.16,.1); tell(h+.05,.52,.25,.95); D.add(h+.07,ting(88,.8),.08,.25)
for k,(z,m_) in enumerate(((wd('5',4)+.05,79),(wd('5',5)+.05,83),(wd('5',6)+.05,82))): X.add(z-.02,pop(420+90*k,900+120*k,.08),.22,(-.3,0,.35)[k]); D.add(z,ting(m_,1.2 if k<2 else 1.8),.16,(-.3,0,.35)[k])
X.add(wd('5',6)+.18,boing(),.09,.3)
# 6: jede Nacht zurueck in den Laden
q=S('6'); X.add(q-.1,rever(.35),.10); [schlurf(q+.10+.41*k,.24,.35-.14*k,1.+.05*(k%2)) for k in range(6)]; [X.add(q+.25+.82*k,metall(1250,.16),.035,.3-.2*k) for k in range(3)]; X.add(q+.7,rec('eule_398734',0.,1.6,1.,lo=250,pk=.5,r=.5),.06,-.6)
q=S('6.9'); X.add(q+.30,tuch(.35),.14); X.add(q+.52,creak(.42),.18); X.add(q+.78,thud(.16,105),.26); X.add(q+.95,rec('seufz_'+SEU_,0.,1.,.88,lo=120,pk=.5,r=.3),.10)
# 6b: er hat sich selbst zurueckgegeben
q=S('6b'); D.add(q+.05,mon(67,1.2),.07); a_=wd('6b',5)+.10; X.add(a_-.40,tuch(.22),.10,-.2); X.add(a_-.24,suck(.22),.16); stpl(a_,.44,.8,.9); D.add(a_+.02,mon(55,1.4),.13); X.add(a_+.20,klapper(.05),.10,-.2)
# 7: Opa, warum?
q=S('7'); X.add(q+.02,creak(.25),.09,.3); q=S('7b'); X.add(q-.02,rec('atem_409743',.2,.9,1.,lo=500,hi=5000,pk=.5,r=.3),.09,-.1)
quiet(q+.05,2.1,.50,.20,.1,.95); quiet(q+.62,8.2,.16,.17,.0,1.3); quiet(q+.80,8.2,.12,.12,.0,1.5); quiet(q+.98,14.2,.38,.17,.15,1.1); quiet(q+1.50,3.4,.48,.20,.1,1.15); D.add(q+1.98,ting(76,1.6),.10,.1)
# 8: der Umzug
q=S('8'); X.add(q-.30,rever(.32),.16); D.add(q,shimmer(1.2,84),.12); amb('jubel_403057',q,S('8.12')+.35,.075,.2,lo=300,hi=5200,k=1.,von=.4); amb('kinder_340962',q,S('8.12')+.2,.05,-.3,lo=350,von=2.); [stapf(q+.15+.224*k,.10,.1,1.5) for k in range(8)]
q=S('8.7'); X.add(q-.05,whoosh(.3,True,260,3400),.20); X.add(q+.02,quietsch(.2,340),.05,-.3); [X.add(q+.02+.242*k,thud(.16,66),.36,-.1) for k in range(5)]; [X.add(q+.02+.121*k,rec('trwirbel_13213',1.5,1.58,1.1,lo=300,pk=.6,r=.04),.07,.2) for k in range(9)]; X.add(q+.1,rec('jubel_397434',.5,1.6,1.05,lo=350,pk=.5,r=.4),.15,.3)
q=S('8.12'); a_=wd('8',15); [X.add(q+.242*k,thud(.16,66),.30*(1-.12*k),-.4+.2*k) for k in range(5)]; X.add(a_-.50,vorbei(.7,60,1.),.10); X.add(a_-.10,suck(.24),.22); D.add(a_+.06,mon(50,1.8),.20); X.add(a_+.06,impact(1.0,46,.10),.22); [X.add(a_+.30+.44*k,heart(),.34) for k in range(3)]; X.add(a_+.12,rec('gasp_414213',0.,.6,.92,lo=200,pk=.5,r=.2),.15)
z=wd('8b',3)-.02; X.add(z-.30,riser_(.28,240,900),.10); X.add(z,impact(1.3,42,.12),.30); D.add(z,mon(48,1.6),.13); X.add(z+.25,rec('seufz_'+SEU_,0.,1.,.86,lo=110,pk=.5,r=.3),.10)
# 9: er wuerde gern abonnieren
q=S('9'); p_=wd('9',9)+.02; X.add(q+.10,pop(330,900,.10),.26); [glas(q+.35+.33*k,.17,(-.2,.2)[k%2],1.05) for k in range(6) if q+.35+.33*k<p_-.35]; quiet(q+.95,12.2,.30,.09,.1,1.2)
[stapf(p_-1.10+.19*k,.18,.7-.14*k,1.2) for k in range(4)]; X.add(p_,tick(1500),.50); X.add(p_+.01,bump(),.34); X.add(p_,thud(.09,150),.32); [D.add(p_+.12+.07*k,ting((79,84,88,91,96)[k],1.1),.20,(-.3,.3)[k%2]) for k in range(5)]; X.add(p_+.16,poof(.25),.14); X.add(p_+.22,rec('jubel_397434',.5,1.5,1.3,lo=450,pk=.5,r=.4),.10)
# 10: ich habe mitgewartet
q=S('10'); X.add(q+.02,whoosh(.26,True,400,3000),.13,.3); X.add(q+.38,thud(.13,120),.34,.25); X.add(q+.39,creak(.20),.16,.25); [X.add(q+.55+.30*k,tuch(.10),.07,(-.3,.3)[k%2]) for k in range(4)]; [X.add(q+.62+.62*k,tick((980,760)[k%2]),.07) for k in range(2)]
q=S('10b'); X.add(q-.05,whoosh(.22,True,350,3600),.14); quiet(q+.10,9.1,.22,.12,-.1,1.2); [glas(q+.75+.16*k,.13,.2,1.2) for k in range(2)]; D.add(wd('10b',5)+.02,ting(91,.9),.09)
q=S('10c'); X.add(q+.10,pop(260,700,.10),.36,.2); X.add(q+.14,karton(.16),.26,.2); X.add(q+.30,thud(.09,170),.22,.2); D.add(q+.16,ting(74,.9),.09,.2); X.add(q+.75,rec('husten_'+HU_,0.,.35,1.1,lo=200,pk=.4,r=.1),.07,-.3)
# 11: Gesichter aus Rosinen
q=S('11'); [X.add(q+.25+.50*k,munch_(k),.10,.25) for k in range(6)]; gluck(wd('11',8),.09,.1,(81,84,88))
q=S('11.9'); X.add(q-.02,pop(700,1300,.07),.24,-.15); D.add(q+.02,ting(91,1.),.13,-.15); z=wd('11',13)-.05; X.add(z-.08,whoosh(.18,True,400,2600),.12); X.add(z,pop(240,900,.14),.42,.15); X.add(z+.06,boing(),.24,.15); D.add(z+.04,ting(79,1.5),.18,.15); X.add(z+.45,rec('puh_352391',.0,.7,1.1,lo=200,pk=.4,r=.2),.06,-.2)
# 12: das Broetchen in meiner Hand
q=S('12'); X.add(q+.04,munch_(1),.12); q=S('12.4'); X.add(q-.05,whoosh(.55,True,200,2600),.20); X.add(q+.42,impact(1.3,48,.08),.24); D.add(q+.45,mon(74,1.8),.15); D.add(q+.62,mon(73,1.9),.10); D.add(q+.45,ting(98,1.6),.07); [X.add(q+.95+.52*k,heart(),.30) for k in range(4)]
q=S('12b'); X.add(wd('12b',3)-.10,tuch(.3),.10); [X.add(q+.12+.52*k,heart(),.26) for k in range(3)]
q=S('12c'); X.add(q-.06,whoosh(1.05,True,140,2600),.30); D.add(q+.70,shimmer(1.4,79),.12); X.add(q+.80,rec('ladengl_192761',0.,.85,.92,lo=600,pk=.5,r=.35),.08,.3)
# 13: der Baecker, seit dreissig Jahren
q=S('13'); X.add(q-.25,rever(.24),.10); X.add(q+.05,karton(.25),.24); D.add(q+.12,ting(84,1.3),.11)
for k,(z,m_) in enumerate(((wd('13',5)-.05,76),(wd('13',6)+.18,81),(wd('13',7)+.20,86))): X.add(z-.02,poof(.26+.08*k),.24+.06*k); X.add(z,pop(280+70*k,760+160*k,.11),.28+.03*k); X.add(z+.03,holz_(),.28,.2); X.add(z+.12,holz_(),.20,-.2); D.add(z+.02,ting(m_,1.3),.17); X.add(z,thud(.14,110-14*k),.26+.08*k)
z=wd('13',7)+.20; gluck(z+.06,.12,0,(86,90,93,98)); X.add(wd('13',8),holz_(),.10,.3); X.add(wd('13',9),holz_(),.10,-.3)
q=S('13.10'); X.add(q+.2,whoosh(1.2,True,120,900),.07); X.add(q+1.6,tuch(.25),.06); D.add(wd('13',19)+.02,ting(76,1.8),.09)
# 14: beide Seiten derselben Strasse
q=S('14.9'); X.add(q-.05,whoosh(1.1,True,100,1500),.20); D.add(q+.25,shimmer(2.2,74),.12); D.add(wd('14',11)+.02,ting(79,2.),.10,-.4); D.add(wd('14',14)+.02,ting(86,2.),.10,.4)
q=S('14y'); laden(q-.03,.34,-.2,1.05); X.add(q-.03,tuerb(),.28); [stapf(q+.05+.155*k,.32,(-.2,.2)[k%2],1.15) for k in range(6)]; X.add(q,whoosh(.45,True,260,3600),.20); X.add(q+.3,rec('keuch_'+KE_,0.,.5,1.2,lo=250,pk=.4,r=.15),.08)
q=S('14z'); laden(q+.10,.28,.2,.94); X.add(q+.12,creak(.22),.18); [stapf(q+.28+.20*k,.18,.1,.95) for k in range(3)]; X.add(q+.62,rec('gasp_397317',0.,.35,1.,lo=200,pk=.5,r=.1),.20)
# 15: du kommst spaet, Tommy
z=S('15y')-.02; X.add(S('15')+.42,klapper(.10),.12); X.add(z,rec('topf_415893',1.,1.9,1.2,lo=350,pk=.8,r=.4),.34); X.add(z,metall(520,.6),.24); X.add(z+.02,thud(.15,120),.36); [X.add(z+.10+.09*k,bump(),.18*(.8**k),(-.3,.3)[k%2]) for k in range(5)]; X.add(z+.20,klapper(.35),.10)
X.add(S('15y')+.35,rec('gasp_414213',0.,.6,.80,lo=140,pk=.5,r=.25),.13); D.add(S('15y')+.55,shimmer(1.4,81),.09)
q=S('15z'); X.add(q-.02,whoosh(.32,True,240,3800),.26); [stapf(q+.03+.10*k,.30,(-.5,.5)[k%2],1.1) for k in range(3)]; X.add(q+.28,tuch(.4),.40); X.add(q+.28,thud(.24,72),.44); X.add(q+.29,poof(.7),.28); D.add(q+.32,shimmer(2.2,84),.17); gluck(q+.34,.15,0,(79,84,88,91,96))
q=S('15w'); X.add(q+.10,rec('schnief_157163',0.,.45,1.,lo=250,pk=.4,r=.1),.10,.2); X.add(q+.48,rec('klopft_412858',1.0,1.1,.7,lo=60,hi=700,pk=.6,r=.05),.12,-.1); X.add(q+.70,rec('klopft_412858',1.0,1.1,.7,lo=60,hi=700,pk=.6,r=.05),.11,-.1)
# 16: also habe ich ihn zurueckgegeben
q=S('16'); X.add(q+.1,tuch(.2),.08); X.add(wd('16',4)+.05,tuch(.2),.07); z=wd('16',6)+.06; X.add(z-.24,suck(.22),.12); stpl(z,.42,1.05,.6); [D.add(z+.06+.07*k,ting((79,84,88,91,96,100)[k],1.8),.17,(-.3,.3)[k%2]) for k in range(6)]; D.add(z+.1,shimmer(1.8,79),.10)
q=S('16z'); X.add(q-.10,whoosh(.5,True,160,1500),.10); [stapf(q+.10+.36*k,.20,.1-.1*k,1.05) for k in range(3)]; X.add(q,rec('wind_407010',2.,3.2,.95,lo=200,hi=2000,pk=.5,r=.4),.09)
# 17: die Kueche war sehr still
q=S('17'); tell(wd('17',5)+.02,.09,.2,.85) if 0 else None; X.add(q+1.35,rec('seufz_'+SEU_,0.,.9,1.2,lo=180,pk=.5,r=.3),.10,.2)
q=S('17z')
for k,z_ in enumerate((.42,.70)): X.add(q+z_,rec('klopf_133889',KO_[0],KO_[1],1.,lo=70,pk=.9,r=.08),.62,.35); X.add(q+z_,thud(.12,105),.50,.35); D.add(q+z_,thud(.10,150),.20,.35); X.add(q+z_+.01,holz_(),.22,.35)
X.add(q+.62,rec('gasp_414213',0.,.4,1.25,lo=300,pk=.5,r=.12),.10); X.add(q+1.05,creak(.12),.10,.1); [X.add(q+1.12+.13*k,stapf_(150),.20,.1+.1*k) for k in range(4)]
# 18: wir haben einen Teller zu viel
q=S('18'); X.add(q-.08,creak(.36),.26); X.add(q-.06,tuerb(),.20); D.add(q+.26,ting(79,1.6),.14); D.add(q+.32,ting(88,1.6),.10); tell(wd('18',3)+.02,.16,.0,1.05); gluck(wd('18',5)+.1,.10,0,(84,88,91))
q=S('18z'); X.add(q-.06,whoosh(.35,True,240,3600),.20); X.add(q+.02,rec('jubel_397434',.5,2.1,1.0,lo=250,pk=.5,r=.6),.30); X.add(q+.10,rec('applaus_138113',1.,2.2,1.,lo=300,pk=.5,r=.5),.12,.3); D.add(q+.05,shimmer(1.6,81),.10); [stapf(q+.12+.30*k,.16,0,1.1) for k in range(3)]; X.add(q+.5,rec('tassen_389432',.2,1.1,1.,lo=500,pk=.5,r=.3),.07,-.4)
# 19: und diesmal war es meiner
q=S('19'); D.add(q+.02,ting(83,1.8),.17); D.add(q+.10,ting(88,1.8),.13); X.add(q+.05,flapp(.12),.10,.1); z=wd('19',5)+.32; D.add(z,ting(91,2.),.17); gluck(z+.10,.13,0,(84,88,91,96)); X.add(z+.1,rec('schnief_157163',0.,.45,1.25,lo=300,pk=.4,r=.1),.08); D.add(z-.05,shimmer(1.6,79),.10)
# 20: und jetzt erzaehlt er von mir
q=S('20'); X.add(q+.15,tuch(.2),.08,.2); D.add(wd('20',6)+.02,ting(86,1.8),.15); D.add(wd('20',6)+.12,ting(91,1.8),.11)
q=S('20z'); z=q+.50; [X.add(z+.03+.07*k,thud(.12,(120,140,105,130,112,150)[k]),(.34,.26,.30,.24,.28,.22)[k],(-.5,.4,-.2,.5,-.4,.2)[k]) for k in range(6)]; X.add(z+.10,rec('tassen_389432',.2,.9,1.,lo=500,pk=.5,r=.3),.13,.2); X.add(z+.05,runter(.5,520,150),.12)
for a_,p_,k_,g_ in ((z+.55,-.5,1.,.17),(z+1.15,.5,1.25,.13),(z+2.05,-.4,.95,.17),(z+2.55,.45,1.3,.12)): schnorch(a_,g_,p_,k_)
X.add(z+1.0,rec('lachen_148915',.0,.9,1.05,lo=140,pk=.5,r=.3),.08,.2); X.add(LN_-.02+.45,pop(420,1000,.09),.16); D.add(LN_+.47,ting(91,1.4),.10)
z=END-.62; X.add(z,whoosh(.60,True,160,3000),.36); X.add(END-.12,stempel(),.16)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
