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
def poch(q,g=.4,pan=0,k=1.):                                                           # Klopfen in der Eierschale: hell, hohl, mit etwas Raum
    X.add(q,rec('klopft_413270',.42,.60,1.5*k,lo=260,hi=7000,pk=.7,r=.05),g,pan); X.add(q,thud(.09,230*k),g*.55,pan); D.add(q,rec('klopft_413270',.42,.60,1.5*k,lo=300,hi=5000,pk=.6,r=.05),g*.55,pan)
def knack(q,g=.5,pan=0,k=1.): X.add(q,rec('knack_400653',7.0,7.9,1.5*k,lo=600,pk=.7,r=.15),g,pan); X.add(q,klapper(.05),g*.5,pan); X.add(q,thud(.07,300),g*.3,pan); D.add(q,rec('knack_400653',7.0,7.6,1.4*k,lo=800,pk=.6,r=.15),g*.35,pan)
def roll(a,b,g0,g1,lo=50,hi=700,pan0=0.,pan1=0.):                                        # Ei rollt ueber Pflaster: dumpfes, unrundes Rollen
    n_=int((b-a)*SR); x_=raeder(b-a+.05,46)[:n_]; t_=np.arange(len(x_))/SR; x_=filt(x_,'low',hi); x_=x_*(.62+.38*np.sin(2*np.pi*2.1*t_))*np.linspace(g0,g1,len(x_)); X.add(a,fade(x_,.05,.10),1.,(pan0+pan1)/2)
def gluck(q,g=.14,pan=0): [D.add(q+.055*k,ting((84,88,91,96)[k],1.1),g,pan+(-.2,.2)[k%2]) for k in range(4)]
def kreide_(a,b,g,pan=0):                                                               # Wachsmaler kritzelt
    X.add(a,loop('schreiben_392153',b-a,1.,5.,1.35,lo=700,hi=8000,pk=.5,x_=.1),g,pan)
def schnorch(q,g=.10,pan=0,k=1.6): X.add(q,rec('schnarch_432996',7.0,8.6,k,lo=160,hi=3000,pk=.5,r=.3),g,pan)
# --- Umgebung ---
A.b+=st(110,620)*(an((S('1b'),S('3'),.5),(S('4'),S('5'),.45),(S('9'),S('10z'),.6),(S('11'),S('14.5'),.45),(S('15'),S('17'),.45))*.012)[:,None]
for a_,b_ in ((S('1b'),S('3')),(S('4'),S('5')),(S('9'),S('10')),(S('11b'),S('12k')),(S('13'),S('14')),(S('15'),S('17'))): amb('voegel_398736',a_,b_,.055,-.3,lo=1500,von=1.)
amb('grille_429181',S('5'),S('5b'),.05,.4,lo=2000); amb('grille_429181',S('8'),S('9'),.045,-.4,lo=2000); amb('grille_429181',S('17'),S('18'),.05,.4,lo=2000)
amb('brunnen_276279',S('4'),S('5'),.05,-.5,lo=300,hi=5000); amb('brunnen_276279',S('12'),S('14'),.035,-.5,lo=300,hi=4000); amb('brunnen_276279',S('15'),S('17'),.04,-.5,lo=300,hi=4000)
[X.add(S('5')+.25+.5*k,tick((900,740)[k%2]),.06,.6) for k in range(6)]; amb('feuer_422850',S('18'),END,.030,.0,lo=900,hi=6000)
# --- Uebergaenge ---
no=('1','1.4','1.6','2.7','2.14','3.2','3.3','3z','4c','5k','6b','6b.2','6b.4','7.7','9b','9c','10','10v','10b','10z','11','11.5','12','12k','13','13.4','14','14.5','14.8','14.10','14b','15','15b','16','17k','18b','19')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Das ist mein Bruder.  Er ist acht.  Er ist ein Ei
X.add(.08,pop(300,820,.10),.34); X.add(.10,tuch(.2),.14); D.add(wd('1',3)+.02,ting(84,1.2),.20); q=S('1.4'); X.add(q,poof(.25),.24); X.add(q+.02,honk(520,.22),.13,.2); D.add(q+.06,ting(88,1.),.16); q=S('1.6'); X.add(q-.04,suck(.12),.18); poch(wd('1',8)+.02,.30,.1); X.add(wd('1',8)+.18,boing(),.20)
q=S('1b'); X.add(q-.06,whoosh(.3,True,300,3800),.24); X.add(q+.35,whoosh(.2,True,500,4200),.20); z=wd('1b',2); X.add(z,metall(170,.5),.30,.5); X.add(z+.03,klapper(.16),.22,.5); X.add(z+.02,thud(.2,120),.34,.5); X.add(q+.5,rec('menge_399070',3.,5.0,1.05,lo=300,hi=3800,pk=.5,r=.5),.10)
# 2: Babys kommen in Eiern
q=S('2'); X.add(q+.02,rec('stroh_319206',1.0,2.1,1.1,lo=600,pk=.6,r=.3),.16); [X.add(q+.12+.16*k,pop(420+90*k,900+160*k,.08),.24,(-.5,0,.5)[k]) for k in range(3)]; gluck(wd('2',5),.13)
q=S('2.7'); D_=S('2.14')-q; z=(D_-.55)/8.99; [X.add(q+.15+z*k,stock_(),.20,(-.2,.2)[k%2]) for k in range(1,9)]; [D.add(q+.15+z*k,ting(76+2*k,.7),.10,(-.2,.2)[k%2]) for k in range(1,9)]; X.add(q+D_-.42,klapper(.36),.16)
q=S('2.14'); [knack(q+z_-.02,.34,p_,1.1+.1*k) for k,(z_,p_) in enumerate(((.10,-.5),(.34,0.),(.58,.5)))]; [X.add(q+z_+.04,pop(480+80*k,1250+150*k,.10),.34,(-.5,0,.5)[k]) for k,z_ in enumerate((.10,.34,.58))]; X.add(q+.25,rec('kicher_351170',0.,.55,1.25,lo=350,pk=.6,r=.15),.20,-.3); X.add(q+.62,rec('kicher_351170',0.,.55,1.45,lo=350,pk=.6,r=.15),.18,.4); gluck(q+.75,.14)
q=S('2b'); a_=wd('2b',4); X.add(q+.02,bump(),.20); X.add(a_-.42,klapper(.40),.16); knack(a_-.02,.42,-.1); X.add(a_,pop(260,900,.13),.42,-.1); X.add(a_+.02,whoosh(.32,True,350,4200),.20); X.add(a_+.35,pfote(130),.34); [X.add(a_+.46+.085*k,pfote(190),.24-.01*k,.0+.05*k) for k in range(9)]; X.add(a_+.40,rec('schluessel_433669',.0,.3,1.1,lo=900,pk=.4,r=.1),.07,.2)
# 3: dreitausend Tage
for k,(i,m_) in enumerate((('3.2',76),('3.3',83),('3z',88))): q=S(i); X.add(q-.02,stempel(),.40); X.add(q,poof(.22),.16); D.add(q+.02,ting(m_,1.2),.18)
# 4: ein Stein.  Ein Omelett.  Mein Bruder
q=S('4'); [X.add(q+z_,stock_(),.40,.2) for z_ in (.12,.40,.68)]; [poch(q+z_,.24,.15,.8) for z_ in (.12,.40,.68)]
q=S('4b'); X.add(q-.02,whoosh(.22,True,400,4200),.20); X.add(q+.12,metall(420,.7),.26,-.3); D.add(q+.12,ting(79,1.),.10,-.3); X.add(q+.4,loop('zisch_'+ZI_,.9,.2,None,1.,lo=2500,pk=.4,x_=.1),.05,-.3)
q=S('4c'); X.add(q-.03,whoosh(.18,True,400,4200),.26); X.add(q+.12,tuch(.2),.30); X.add(q+.14,thud(.16,120),.34); X.add(q+.2,quietsch(.12,700),.08)
# 5: Tag 611.  Er hat geklopft
q=S('5'); schnorch(q+.35,.13,-.3); schnorch(q+1.9,.10,-.3); q=S('5k'); poch(q+.34,.62,.05); poch(q+.66,.70,.05,1.06); X.add(q+.92,rec('gasp_414213',0.,.6,1.25,lo=300,pk=.5,r=.2),.24,-.3); X.add(q+.94,pop(420,980,.08),.18,-.3)
q=S('5b'); X.add(q+.05,tuch(.2),.14); [X.add(q+.25+.16*k,heart()[:int(.12*SR)],.12) for k in range(2)]; [X.add(q+.86+.37*k,tuch(.18),.13,(-.4,.4)[k%2]) for k in range(3)]; X.add(q+1.0,runter(.5,330,200),.10); X.add(q+1.05,rec('seufz_'+SEU_,0.,1.,1.,lo=150,pk=.5,r=.3),.10,.4)
# 6: jeden Tag eine Geschichte
q=S('6'); [stapf(q+.04+.14*k,.34,-.6+.12*k,1.2) for k in range(4)]; X.add(q+.52,whoosh(.36,True,300,3200),.22,-.2); X.add(q+.92,boing(),.18); X.add(q+.92,thud(.18,140),.34); X.add(q+.94,rec('stroh_319206',1.0,1.7,1.2,lo=600,pk=.6,r=.2),.20); gluck(q+1.2,.10)
q=S('6.9'); X.add(q-.02,shut(),.24); X.add(q+.02,tuch(.3),.12); [X.add(q+.5+.52*k,ting(96,.35)*.5+metall(900,.25)[:len(ting(96,.35))] if 0 else schelle(),.10,-.3) for k in range(3)]; X.add(q+.45,loop('feuer_422850',.42,1.,None,1.1,lo=250,hi=5000,pk=.7,x_=.1),.20,.3); X.add(q+1.35,loop('feuer_422850',.42,1.5,None,1.2,lo=250,hi=5000,pk=.7,x_=.1),.20,.3); X.add(q+.40,mon(70,.5),.14,.3)
q=S('6b'); X.add(q-.02,mon(62,.55),.26,.1); X.add(q,loop('feuer_422850',.40,1.,None,1.15,lo=200,hi=6000,pk=.7,x_=.1),.34,-.2); X.add(q-.02,whoosh(.4,True,200,3600),.22)
q=S('6b.2'); X.add(q-.02,loop('wellen_425074',.95,2.,None,1.2,lo=200,hi=6000,pk=.6,x_=.2),.22); X.add(q+.05,creak(.4),.22,-.2); X.add(q+.50,creak(.3),.16,.2); D.add(q+.05,ting(79,1.),.10)
q=S('6b.4'); [X.add(q+.02+.262*k,bump(),.26) for k in range(7)]; [X.add(q+.02+.262*k,matz(),.12,(-.2,.2)[k%2]) for k in range(7)]
# 7: Geburtstage, Schulfoto
q=S('7'); X.add(q-.02,poof(.3),.18); X.add(q+.05,honk(480,.30),.15,-.3); [X.add(q+(.5+k)*np.pi/8-((t0_:=0)),klatsch(),.13,-.4) for k in range(2)]; X.add(q+.1,rec('jubel_403057',.5,1.3,1.1,lo=350,pk=.5,r=.3),.12)
q=S('7.3'); X.add(q+.02,rec('kinder_340962',7.0,7.9,1.05,lo=300,pk=.6,r=.25),.18); q=S('7.7'); X.add(q-.36,riser_(.30,900,3600),.06); X.add(q-.02,rec('kamera_176542',0.,.5,1.,lo=300,pk=.6,r=.1),.46); X.add(q,poof(.2),.24); X.add(q+.12,whoosh(.72,True,200,2400),.18); X.add(q+.85,rec('grille_429181',1.,2.2,1.,lo=2000,pk=.5,r=.2),.07); D.add(wd('7',11)+.12,ting(98,.9),.16); D.add(wd('7',11)+.22,ting(103,.9),.11)
# 8: leise abonnieren
q=S('8'); D_=wd('8',2)-q; [X.add(q+.08+.13*k,pfote(230),.09,-.5+.12*k) for k in range(3)]; X.add(q+D_+.18,tick(1500),.24); X.add(q+D_+.32,bump(),.12); [D.add(q+D_+.44+.07*k,ting((86,91,95,98,103)[k],1.),.11,(-.3,.3)[k%2]) for k in range(5)]; X.add(wd('8',5)+.35,rec('schnuef_118965',0.,.5,1.,lo=1200,pk=.3,r=.1),.10,-.2)
schnorch(q+.15,.05,.4,1.9); schnorch(wd('8',7)-.05,.13,.4,1.8); schnorch(wd('8',7)+1.0,.11,.4,1.8)
# 9: der Muellwagen
q=S('9'); D_=wd('9',8)+.15-q; X.add(q-.05,loop('laster_401550',D_+.25,.2,2.8,1.05,lo=45,hi=1900,pk=.6),.40,-.1); X.add(q+D_-.62,rec('reifen_426021',.2,.95,.8,lo=400,hi=5200,pk=.6,r=.15),.20,.2); X.add(q+D_,thud(.3,60),.36,.2); X.add(q+D_+.05,rec('zisch_'+ZI_,0.,.7,1.,lo=900,pk=.5,r=.3),.24,.3); X.add(q+D_+.25,klapper(.2),.12,.4); amb('laster_401550',q+D_+.1,S('9c')+.2,.10,.4,lo=45,hi=700,k=.75)
q=S('9b'); X.add(q+.04,zettel_(.30),.42,.0); X.add(q+.30,flapp(.10),.20); X.add(wd('9b',4),stempel(),.14)
q=S('9c'); X.add(q+.05,whoosh(.55,True,220,2600),.26,.1); X.add(q+.55,metall(110,.7),.34,.3); X.add(q+.55,thud(.3,66),.48,.3); X.add(q+.60,klapper(.18),.22,.3); poch(q+.57,.20,.3,.8); X.add(q+.9,rec('laster_433866',2.0,3.2,1.05,lo=45,hi=2200,pk=.7,r=.3),.30,.2)
# 10: hinterher!
q=S('10'); X.add(q-.04,whoosh(.2,True,300,3600),.22); [stapf(q+.03+.112*k,.36,(-.15,.15)[k%2],1.15) for k in range(int((S('10b')-q)/.112))]; X.add(q,rec('schnief_'+SN_,0.,.5,1.1,lo=300,pk=.4,r=.1),.08)
X.add(S('10v')-.02,loop('laster_401550',S('10b')-S('10v')+.95,.2,2.8,1.25,lo=45,hi=2400,pk=.6),.36,.1); q=S('10v'); [X.add(q+.15+.36*k,tuch(.10),.12) for k in range(3)]
q=S('10b'); z=wd('10b',5)+.08; X.add(z-.03,impact(1.1,46,.3),.46); X.add(z,thud(.32,58),.44); X.add(z+.02,klapper(.22),.36,.2); X.add(z+.02,metall(95,.7),.26,.2); X.add(z+.26,thud(.26,64),.44,-.1); X.add(z+.27,klapper(.16),.24,-.1); X.add(z+.28,boing(),.30); X.add(z+.30,hoch(.55,320,1500),.18); X.add(z+.28,whoosh(.42,True,300,5200),.34)
q=S('10z'); D.add(q+.02,shimmer(1.2,84),.15); X.add(q,rec('wind_407010',2.,3.0,1.1,lo=300,hi=4000,pk=.5,r=.3),.12); [X.add(q+.12+.40*k,heart(),.26) for k in range(2)]; X.add(S('11')-.30,runter(.30,1400,420),.18); X.add(S('11')-.22,whoosh(.24,False,300,4200),.24)
# 11: durch die Baeckerei, durch die Hochzeit
q=S('11'); X.add(q-.01,rec('topf_415893',1.,1.9,1.05,lo=250,pk=.8,r=.35),.24,-.3); X.add(q,impact(.8,60,.3),.40); X.add(q+.02,poof(.7),.44); X.add(q+.10,karton(.3),.24,.3); [X.add(q+.16+.10*k,pop(380+80*k,820+140*k,.07),.16,(-.4,.4)[k%2]) for k in range(5)]; X.add(q+.25,rec('manschrei_'+MS_,0.,.8,1.15,lo=250,pk=.5,r=.3),.12,-.4) if MS_ else None; X.add(q+.05,rec('ladengl_192761',0.,.8,1.,lo=600,pk=.6,r=.2),.16,.4); roll(q,S('11.5'),.62,.80,pan0=0)
q=S('11.5'); X.add(q-.05,rec('glocke_426216',0.,2.6,1.35,lo=200,pk=.6,r=.9),.13,-.2); z=q+.95; X.add(z-.25,whoosh(.5,True,250,4200),.36); X.add(z,tuch(.35),.32); X.add(z+.02,poof(.4),.30); X.add(z+.05,rec('gasp_414213',0.,.6,1.0,lo=250,pk=.5,r=.2),.24,-.4); X.add(z+.12,rec('gasp_397317',0.,.7,1.1,lo=250,pk=.5,r=.2),.20,.4); X.add(z+.30,rec('jubel_403057',.5,1.9,1.12,lo=350,pk=.5,r=.6),.13); [D.add(z+.1+.05*k,ting((88,91,95,98,100,103)[k],1.),.12,(-.3,.3)[k%2]) for k in range(6)]; roll(q,S('11b')-.02,.55,.72)
q=S('11b'); E_=te('11b')+.12; roll(q,E_,.62,.10,hi=560); [X.add(E_-.02+z_,thud(.09,150-10*k),g_) for k,(z_,g_) in enumerate(((.0,.30),(.35,.18),(.66,.10)))]; X.add(E_+.02,pfote(120),.24)
# 12: Und dann habe ich es gehoert
q=S('12'); X.add(q+.1,tuch(.3),.10); X.add(wd('12',2)-.1,rec('schnuef_118965',0.,.7,1.05,lo=250,pk=.4,r=.1),.10,-.3)
q=S('12k')
for k,z_ in enumerate((.12,.78,1.42)): knack(q+z_,(.46,.60,.80)[k],.1,(1.25,1.1,.95)[k]); X.add(q+z_,thud(.14,(190,160,120)[k]),(.22,.30,.42)[k],.1); D.add(q+z_+.02,ting((79,83,88)[k],1.6),(.08,.11,.16)[k])
X.add(q+.98,rec('gasp_397317',0.,.6,1.05,lo=250,pk=.5,r=.2),.12,.4); X.add(S('13')-.34,suck(.30),.30); X.add(S('13')-.40,riser_(.36,300,1600),.14)
# 13: Schlafanzug und Wachsmaler
q=S('13'); X.add(q-.02,pop(220,900,.14),.54); X.add(q-.01,poof(.5),.40); X.add(q,impact(.9,56,.25),.34); X.add(q+.01,rec('knack_400653',7.0,8.6,1.3,lo=500,pk=.8,r=.4),.44); X.add(q+.03,klirr(),.14); [X.add(q+.35+.11*k,tick(1500+300*rs.random()),.12*(.8**k),rs.random()*1.2-.6) for k in range(9)]; [D.add(q+.05+.06*k,ting((79,84,88,91,96)[k],1.8),.22,(-.3,.3)[k%2]) for k in range(5)]; X.add(q+.25,rec('gasp_414213',0.,.6,1.0,lo=250,pk=.5,r=.2),.22,-.4)
q=S('13.4'); X.add(q+.10,whoosh(.18,True,500,4200),.18,-.3); X.add(q+.30,pop(520,1250,.09),.32,-.3); D.add(q+.34,ting(91,1.4),.20,-.3); D.add(q+.44,ting(98,1.4),.14,-.3)
# 14: innen ist alles bemalt
q=S('14'); X.add(q+.25,whoosh(.92,True,160,3400),.40); X.add(q+.3,suck(.5),.16); D.add(q+.5,shimmer(1.6,79),.16)
q=S('14.5'); X.add(q-.02,poof(.4),.22); kreide_(q+.02,q+.85,.17,.2); D.add(q+.05,ting(84,1.8),.16); z=wd('14',7); X.add(z-.02,mon(110,.4),.16,-.2); X.add(z+.1,loop('feuer_422850',.35,1.,None,1.3,lo=400,hi=6000,pk=.7,x_=.1),.12,-.3)
q=S('14.8'); X.add(q-.06,whoosh(.2,True,500,4200),.20); kreide_(q+.02,q+.40,.15,-.2); X.add(q+.02,loop('wellen_425074',.8,2.,None,1.3,lo=300,hi=6000,pk=.6,x_=.2),.13); D.add(q+.02,ting(88,1.6),.15); X.add(q+.2,creak(.3),.12)
q=S('14.10'); X.add(q-.06,whoosh(.2,True,500,4200),.20); kreide_(q+.02,q+.55,.15,.2); D.add(q+.02,ting(91,1.8),.16); [X.add(q+.30+.262*k,matz(),.10) for k in range(3)]; [X.add(q+.30+.262*k,bump(),.12) for k in range(3)]
q=S('14b'); X.add(q-.05,whoosh(1.3,True,120,1800),.22); X.add(q+.5,impact(1.4,44,.08),.18); D.add(q+1.0,shimmer(2.0,76),.16); [D.add(q+1.35+.09*k,ting((79,83,86,91,95)[k],2.),.11,(-.3,.3)[k%2]) for k in range(5)]; X.add(q+.7,aaah(1.2,96),.05)
# 15, 16: Warum bist du nicht rausgekommen?
q=S('15'); X.add(q+.1,tuch(.25),.08,-.3); N_=te('15')+.10; [X.add(N_+.02+.24*k,tuch(.12),.13-.02*k,.2) for k in range(4)]; [X.add(N_+.05+.24*k,klapper(.03),.06,.2) for k in range(3)]
q=S('16'); X.add(q+.1,tuch(.2),.07); X.add(te('16')+.18,rec('schnuef_118965',0.,.6,1.35,lo=350,pk=.4,r=.1),.08,.1)
# 17: an der besten Stelle
q=S('17'); T0=wd('17',4); X.add(q+.12,rec('zeitung_'+ZT_,0.,.6,1.2,lo=400,pk=.4,r=.2),.10,-.2); X.add(T0+.06,thud(.18,105),.56); X.add(T0+.06,patsch(),.38); X.add(T0+.07,poof(.3),.18); D.add(T0+.12,ting(72,1.3),.12); X.add(T0+.30,rec('kicher_351170',0.,.5,1.05,lo=300,pk=.5,r=.15),.12,-.3)
q=S('17k'); poch(q+.16,.66,.05); poch(q+.46,.74,.05,1.06)
# 18: alle dreitausend Enden
q=S('18'); X.add(q-.05,tuch(.4),.16); D.add(q+.1,ting(79,1.8),.10); X.add(q+.5,rec('zeitung_'+ZT_,0.,.5,1.2,lo=400,pk=.4,r=.2),.07,-.2)
q=S('18.10'); X.add(q-.02,whoosh(.24,True,300,2800),.12); X.add(q+.10,rec('menge_399070',5.,7.2,.95,lo=200,hi=2600,pk=.5,r=.8),.07); X.add(q+.75,rec('schnuef_118965',0.,.7,.85,lo=200,pk=.4,r=.1),.13,.1); X.add(q+.3,aaah(1.2,150),.06)
q=S('18b'); T0=wd('18b',3)-q; [X.add(q+T0*k/5-.01,flapp(.09),.30,(-.2,.2)[k%2]) for k in range(6)]; X.add(q+T0,stempel(),.30); D.add(q+T0+.02,ting(76,1.4),.16); schnorch(q+.35,.13,-.5,1.0); schnorch(q+1.35,.11,.5,1.15)
# 19: Nochmal
q=S('19'); D.add(ts('19')-.02,ting(91,.9),.14,.2); z=te('19')+.50; X.add(z-.05,creak(.40),.16,-.2); X.add(z+.05,runter(.42,620,170),.22,-.2); X.add(z+.46,thud(.34,70),.44,-.4); X.add(z+.46,impact(.9,55,.25),.24,-.4); X.add(z+.47,poof(.4),.26,-.4); X.add(z+.62,boing(),.12,-.3); X.add(z+1.05,rec('kicher_351170',0.,.55,1.35,lo=350,pk=.6,r=.15),.24,.3); X.add(z+1.55,rec('kicher_351170',0.,.55,1.5,lo=350,pk=.6,r=.15),.16,.3)
[D.add(z+1.0+.06*k,ting((84,88,91,96)[k],1.2),.12,(-.2,.2)[k%2]) for k in range(4)]; schnorch(z+2.2,.12,-.4,1.0)
z=END-.62; X.add(z,whoosh(.60,True,160,3000),.36); X.add(END-.16,tuch(.2),.24)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
