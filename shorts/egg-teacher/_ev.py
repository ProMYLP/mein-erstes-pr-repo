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
# ---------- Klaenge fuer diesen Short ----------
def amb(n_,a,b,g,pan=0.,lo=None,hi=None,k=1.,von=0.,bis=None): A.add(a,loop(n_,max(.4,b-a),von,bis,k,lo,hi,.5,.35),g,pan)
def schritt(a,b,rate,g,pan=(0,0),f=112):
    q=a; i=0
    while q<b: u=(q-a)/max(.01,b-a); X.add(q,step(f*(1,.9)[i%2]),g*(.85+.3*rs.random()),pan[0]+(pan[1]-pan[0])*u); q+=1/rate; i+=1
def rutsch(d,f0=1500,f1=880): t=T(d); u=t/d; return fade(swp(f0*(f1/f0)**u*(1+.05*np.sin(2*np.pi*19*t)))*np.sin(np.pi*np.minimum(1,u*1.03))**.5*.26+filt(noise(d),'band',[2200,6400])*np.sin(np.pi*u)*.10,.01,.02)   # Brille rutscht
def alarm(q,g=.2,pan=0): X.add(q,mon(988,.13),g,pan); X.add(q+.16,mon(784,.15),g,pan)
def knusper(q,g=.4,k=1.,pan=0): X.add(q,munch_(3),g,pan); X.add(q+.03,rec('essen_429111',0.,.9,k,lo=250,pk=.5,r=.1),g*.8,pan)
def flieg(q,g=.12,pan=0): X.add(q,zettel_(.34,11),g,pan); X.add(q,whoosh(.3,True,900,5200),g*.6,pan)
def hups(q,g=.3,pan=0,f=120): X.add(q,pfote(f),g,pan); X.add(q,thud(.16,90),g*.5,pan)
# --- Umgebung ---
A.b+=st(180,900)*(an((0,S('6'),.5),(S('7b'),S('10'),.5),(S('11'),S('11d'),.5),(S('12'),S('14b'),.5),(S('16'),END,.45))*.010)[:,None]
for a_,b_,g_ in ((0,S('2'),.10),(S('9'),S('10'),.07),(S('11'),S('11c'),.09),(S('13'),S('14.5'),.10),(S('20.3'),END,.10)): amb('klasse_341509',a_,b_,g_,0,lo=250,hi=4200)
for a_,b_,g_ in ((S('10'),S('11'),.10),(S('11d'),S('12'),.06),(S('5')+.2,S('5b')+.1,.05)): amb('grille_429181',a_,b_,g_,-.3,lo=2200)
A.b+=st(300,2600)*(an((S('6')+.3,S('7')+.5,.8),(S('15')+.1,S('16'),.35))*(.6+.4*np.sin(2*np.pi*.7*t))*.030)[:,None]; amb('wind_407010',S('6')+.2,S('7')+.5,.26,.1,lo=250,von=1.); amb('wind_407010',S('15')+.1,S('16'),.10,0,lo=150,hi=1600,von=3.)
q=S('5')+.15; i=0
while q<S('5b')+.1: X.add(q,filt(clock(),'low',3200),.13*(1,.75)[i%2],.45); q+=.62; i+=1
# --- Uebergaenge ---
no=('1','1.4','2.4','4b','5','5.5','5b','7c','8b','11c2','11d.3','11d.6','12.11','14.5','14b','14c','15','15b','16','16.2','16.12','17','17.4','18','18b','18c','20.3')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: ein Ei am Lehrerpult
X.add(.10,scrib(.2),.10,-.4); X.add(.45,creak(.3),.07,.4); q=S('1.4'); X.add(q-.03,whoosh(.2,True,400,3800),.22); X.add(q+.02,rutsch(.20,1300,1050),.22); D.add(q+.16,ting(84,1.3),.20)
# 2: die Direktorin klopft auf das Thermometer
q=wd('2',3)-.12; [X.add(q+.04+.157*k,stock_(),.46,.3) for k in range(3)]; [X.add(q+.045+.157*k,metall(1250,.2),.13,.3) for k in range(3)]; q=S('2.4'); X.add(q-.02,whoosh(.18,True,300,2600),.26); X.add(q+.06,impact(.8,54,.35),.34); schritt(S('2')+.02,S('2')+.35,4.5,.16,(.4,.3),150)
# 3: die schlimmste Klasse im Land
q=S('3'); e_=S('3b'); X.add(q,loop('kinder_340962',e_-q+.05,2.,9.,1.05,lo=250,hi=6500,pk=.5),.34); X.add(q+.05,rec('kindschrei_219657',0.,1.2,1.1,lo=300,pk=.5,r=.3),.13,.5); [X.add(q+.02+.5*k,sprung(118),.26,.3) for k in range(4)]; [X.add(q+.12+.21*k,karton(.1),.20,-.4) for k in range(9)]; [flieg(q+.1+.33*k,.10,(-.6,.6,-.2,.4)[k%4]) for k in range(6)]; X.add(q+1.15,scheppern(.7,560),.18,.6); X.add(q+.62,honk(500,.2),.14,-.5)
q=S('3b'); p_=np.pi/17; z=q+.05; i=0
while z<S('4')-.1: u=(z-q)/3.; X.add(z,step(150),.36,-.6+1.1*u); X.add(z+.02,karton(.09),.20,-.6+1.1*u); z+=p_; i+=1
X.add(q+.10,abzieh(.3),.14,-.5); X.add(q+1.30,honk(640,.14),.12,.2); X.add(q+2.2,poof(.4),.12,.4)
# 4: Papierflieger
q=S('4'); D4=te('4')-q
for i in range(6):
    z=q+.12+i*D4/7.6; X.add(z-.02,whoosh(.16,True,700,5200),.18,(-.4,.4)[i%2]); flieg(z+.08,.12,(-.3,.3)[i%2]); X.add(z+.55,patsch(),.34 if i<5 else .20,.1*(-1)**i); X.add(z+.555,pop(700-40*i,500,.05),.12)
X.add(q+.2,gicker(520,4,8.),.09,-.5); X.add(q+1.1,gicker(610,4,8.6),.08,.5)
q=S('4b'); [X.add(q+.02+.03*k,tuch(.22),.12,(-.5,.5,-.2,.3)[k]) for k in range(4)]; X.add(q+.05,hol(.34),.18); [X.add(q+.62+.09*k,pop(560+50*k,820+60*k,.05),.13,(-.5,.5,-.2,.3,-.35,.1)[k]) for k in range(6)]; flieg(q+.2,.10,.3); X.add(q+.92,pfote(300),.10,-.2)
# 5: nur enttaeuscht: die Brille rutscht
q=S('5b')+.12; X.add(q,rutsch(.25,1500,1320),.30); X.add(q+.26,tick(1900),.10); X.add(q+.47,rutsch(.42,1380,760),.36); X.add(q+.87,tick(1500),.24); D.add(q+.87,ting(79,1.2),.14)
q=S('5c'); [X.add(q+.02+.05*k,tuch(.3),.12,(-.5,.5,-.2,.3)[k]) for k in range(4)]; X.add(q+.14,rec('seufz_344407',0.,.9,1.15,lo=200,pk=.5,r=.2),.16,-.2); X.add(q+.3,creak(.35),.08,.4)
# 6: kalt!
q=S('6'); X.add(q+.25,runter(.62,1500,260),.30); X.add(q+.3,eis(.5,7,1.),.14,.2); q=S('6.4'); [alarm(q+.02+.524*k,.20,.2) for k in range(3)]; X.add(q,klapper(1.5),.30,0); X.add(q+.02,rec('eisglas_119917',0.,1.2,1.,lo=900,pk=.4,r=.3),.10,-.3); X.add(q+.06,aaah(.7,720),.13,.4); X.add(q+.25,rec('gasp_414213',0.,.8,1.2,lo=250,pk=.5),.16,-.4); [X.add(q+.1+.133*k,tick(1100),.13) for k in range(11)]
# 7: Gus setzt sich drauf
q=S('7'); X.add(q-.08,whoosh(.30,True,300,3000),.20); X.add(q+.12,runter(.42,1100,380),.24); z=q+.54; X.add(z,bump(),.80); X.add(z,impact(.9,48,.3),.36); X.add(z+.01,boing(),.30); X.add(z+.03,tuch(.4),.26); X.add(z+.02,poof(.4),.18); X.add(z+.10,rec('gasp_397317',0.,1.1,1.05,lo=250,pk=.5,r=.2),.22); X.add(z+.36,quietsch(.09,760),.16)
X.add(S('7b')+.05,creak(.35),.10); q=S('7c'); z=q; i=0
while z<S('8')-.06: X.add(z,tuch(.12),.20,(-.3,.3)[i%2]); X.add(z+.02,flapp(.08),.10,(.3,-.3)[i%2]); z+=np.pi/15; i+=1
# 8: leise!
q=wd('8',3)-.10; X.add(S('8')+.05,rutsch(.3,900,620),.10,.3); X.add(q,stock_(),.62,.25); X.add(q,scheppern(.6,900),.26,.25); X.add(q+.175,stock_(),.36,.25); X.add(q+.35,stock_(),.18,.25); D.add(q,metall(760,.6),.16,.25)
q=S('8.4'); X.add(q+.04,rec('fluester_120666',.3,1.6,1.1,lo=900,hi=8000,pk=.5,r=.2),.26,-.3); X.add(q+.12,rec('fluester_120666',1.2,2.6,1.2,lo=900,hi=8000,pk=.5,r=.2),.20,.4)
q=S('8b'); X.add(q+.03,creak(.45),.16,.2); X.add(q+.45,pop(500,900,.06),.12); z=wd('8b',4)+.12; X.add(z,seufz(.4,420),.14); X.add(z+.05,runter(.36,800,240),.16); X.add(z+.45,thud(.4,56),.80); X.add(z+.45,impact(1.,44,.3),.44); X.add(z+.47,klirr(97),.07,.4); X.add(z+.55,poof(.4),.12)
# 9: Mathe und Lesen, aus Versehen
q=S('9'); [X.add(q+.08+.175*k,kreide(.11),.26,.35) for k in range(11)]; X.add(q+.6,rec('hmm_275808',0.,1.1,1.15,lo=200,pk=.4,r=.2),.07,-.3); z=wd('9',7)-.05; X.add(z,pop(520,1150,.08),.34); D.add(z,ting(88,1.),.20); X.add(z+.02,stempel(),.22)
q=S('10'); X.add(q+.1,page(.3),.20,.3); X.add(q+1.35,page(.3),.18,.3); [X.add(q+.35+1.15*k,snore(.8,150,.5),.10,(-.5,.2)[k%2]) for k in range(3)]; z=wd('10',8)-.05; X.add(z,pop(520,1150,.08),.32); D.add(z,ting(91,1.),.20); X.add(z+.02,stempel(),.20)
q=S('11'); X.add(q+.08,page(.3),.18); X.add(q+.52,quietsch(.09,640),.14); q=S('11.3'); [X.add(q+.1+.36*k,page(.24),.14,(-.3,.3)[k%2]) for k in range(4)]; [X.add(q+.5+.2*k,kreide(.1),.12,.4) for k in range(4)]
z=wd('11b',1)-.06; X.add(z,impact(.9,50,.3),.26); X.add(z+.02,rec('jubel_403057',.4,1.9,1.05,lo=250,pk=.5,r=.4),.42); D.add(z+.02,loop('jubel_397434',S('11c')-z,3.,9.,1.,lo=300,hi=5200,pk=.5),.16); [hups(z+np.pi/8.5*(k+1),.30-.04*k,0) for k in range(3)]; X.add(z+.03,flapp(.12),.24); [D.add(z+.05+.06*k,ting((88,91,95,100)[k],.7),.10,(-.4,.4)[k%2]) for k in range(4)]
# 11c: Klassenfoto
q=wd('11c',2)+.32; X.add(q-.62,riser_(.52,700,2600),.10); X.add(q-.10,rec('kamera_176542',0.,.8,1.,lo=150,pk=.7,r=.1),.60); X.add(q-.08,shut(),.40); X.add(q-.06,whoosh(.24,False),.16); D.add(q-.05,ting(96,.6),.10); z=S('11c2')+.98; D.add(z,ting(100,1.6),.24); D.add(z+.10,ting(103,1.4),.14)
# 11d: Elternabend
q=S('11d'); X.add(q+.02,tuch(.2),.08); i=0; z=q+.1
while z<S('12')-.2: X.add(z,filt(clock(),'low',2600),.10*(1,.75)[i%2],.5); z+=.62; i+=1
X.add(S('11d.3')+.10,creak(.5),.16,.3); X.add(S('11d.3')+.45,quietsch(.1,700),.10,.3); q=S('11d.6'); X.add(q+.02,tuch(.36),.20); X.add(q+.62,rec('fweint_172738',1.,2.5,1.05,lo=250,pk=.5,r=.3),.30,-.1); X.add(q+1.42,sniff(.22),.24,-.1)
# 12: der Knopf ist auch ein Ei
q=S('12'); z=wd('12',3); X.add(z-.42,runter(.40,1100,420),.24); X.add(z,bump(),.76); X.add(z+.02,boing(),.24); X.add(z+.12,ting(96,1.2),.34); D.add(z+.12,ting(100,1.2),.22); X.add(z+.04,poof(.4),.18); X.add(z+.14,rec('jubel_403057',.5,1.4,1.1,lo=300,pk=.5,r=.3),.14)
q=S('12.7'); [(X.add(q+.13+.12*k,pop(560,1200,.08),.30,(-.5,0,.5)[k]),D.add(q+.13+.12*k,ting((88,91,95)[k],.8),.16,(-.5,0,.5)[k])) for k in range(3)]; X.add(q+.62,rec('huhn_233093',0.,.8,1.25,lo=300,pk=.5,r=.1),.16,.3); [X.add(q+.1+.52*k,quietsch(.07,700+90*(k%2)),.10,(-.4,.4)[k%2]) for k in range(3)]
q=S('12.11'); X.add(q+.10,rec('kratzer_337736',0.,.5,1.2,lo=250,pk=.6,r=.1),.34); X.add(q+.14,pop(900,420,.09),.18); X.add(q+.70,pfeif([88,91,90],.15),.20,.2); X.add(q+.62,tuch(.2),.12)
# 13: beste Klasse im Land
z=wd('13',5)-.30; X.add(z-.08,metall(420,.4),.18,-.1); X.add(z,runter(.5,900,200),.18,-.1); X.add(z+.36,thud(.3,70),.26,.2); X.add(z+.12,whoosh(.32,True,240,2600),.22); X.add(z+.46,impact(1.2,44,.5),.56); X.add(z+.46,bell(76,1.4),.16); X.add(z+.48,rec('jubel_403057',.4,1.9,1.,lo=250,pk=.5,r=.4),.36); D.add(z+.5,loop('jubel_397434',S('14.5')-z-.5,3.,9.,1.,lo=300,hi=5200,pk=.5),.20)
q=S('13.7'); [(X.add(q+.1+.42*k,poof(.3),.18,(-.5,.5,0)[k%3]),D.add(q+.12+.42*k,ting((93,96,100,103)[k%4],.7),.10,(-.5,.5,0)[k%3])) for k in range(4)]; [hups(q+.449*k+.02,.18,(-.4,.4)[k%2]) for k in range(1,5)]; [X.add(q+.02+.449*k,tuch(.16),.10) for k in range(5)]
# 14: Knacks
z=wd('14',6)-.02; X.add(z,crack(6,.16),.95); X.add(z,impact(.9,46,.6),.40); X.add(z+.02,rec('ast_144890',.0,.5,1.35,lo=300,pk=.6,r=.1),.40); D.add(z,crack(4,.16),.40); X.add(z+.32,crack(3,.14),.30)
q=S('14b'); X.add(q+.02,rec('gasp_414213',0.,.8,1.1,lo=250,pk=.5),.34); X.add(q+.12,hol(.3),.22); X.add(q+.48,heart(),.30)
q=S('14c'); D5=ts('15')-.06-q; [X.add(q+.03+z_,tick(900+40*i),.20+.02*i) for i,z_ in enumerate(np.cumsum([.11,.10,.095,.09,.08,.07,.06,.05]))]; X.add(q,riser_(D5-.42,240,900),.22); X.add(q+.38*D5,crack(6,.16),.60); X.add(q+.02,glow(D5,79),.12); z=q+D5-.42; X.add(z,crack(6,.16),.70); X.add(z,pop(300,900,.12),.40); D.add(z+.02,shimmer(1.6,88),.34); X.add(z+.05,whoosh(.4,True,500,5200),.20)
# 15: leer. Ein Brief
z=wd('15',2)-.05; X.add(z,thud(.5,46),.30); D.add(z,tropf(620),.30); X.add(S('15')+.02,hol(.3),.12); D.add(z+.62,tropf(540),.18)
q=S('15b'); X.add(q-.02,whoosh(.4,True,300,2200),.10); X.add(q+.62,rec('papier_426815',.2,1.1,1.,lo=500,pk=.5,r=.2),.30)
# 16: der Brief
q=S('16'); X.add(q+.02,zettel_(.4),.16); X.add(S('16.2')+.05,zettel_(.5,7),.10); q=S('16.8'); [X.add(q+.03+.07*k,kreide(.07),.14,.3) for k in range(3)]; X.add(S('16.10')+.06,page(.24),.14); z=wd('16',13)-.05; X.add(z,tuch(.5),.20); X.add(z+.05,hol(.5),.10); D.add(z,shimmer(1.8,84),.12); X.add(z+.75,rec('schnuef_118965',0.,.8,1.1,lo=250,pk=.4,r=.1),.16,.3); X.add(z+1.35,sniff(.2),.12,-.3)
# 17/18: wer hat meine Brote gegessen?
q=S('17'); X.add(q-.05,rec('fweint_425776',1.,1.6,1.25,lo=300,pk=.5,r=.15),.12); X.add(S('17.4')+.04,tick(1500),.12); D.add(S('17.4')+.03,ting(74,.9),.12); X.add(S('17.4')+.9,rec('klirr_404477',0.,.6,1.2,lo=600,pk=.4,r=.1),.10)
knusper(te('17')-.42,.13,1.25,-.5); knusper(te('17')+.02,.20,1.25,-.45)
q=S('18'); X.add(q+.05,whoosh(.18,True,300,2600),.26); [X.add(q+.06+.03*k,creak(.2),.09,(-.5,.5,-.2,.3)[k]) for k in range(4)]; X.add(q+.24,tuch(.32),.22); q=S('18b'); [X.add(q+.02+.1*k,patsch(),.20+.03*k,-.1-.15*k) for k in range(5)]; knusper(q+.06,.36,1.2,-.5)
q=S('18c'); X.add(q+.06,whoosh(.24,True,300,3000),.22); X.add(q+.10,hoch(.22,500,1400),.20); X.add(q+.36,pfote(150),.24); [X.add(q+.12+.17*k,munch_(1),.34,-.1) for k in range(2)]; z=q+ts('19')-.06-q-.62; X.add(z,rec('ruelps_399761',0.,.9,1.32,lo=120,pk=.7,r=.15),.62); X.add(z+.05,rec('feuer_422850',.5,1.2,1.3,lo=140,pk=.6,r=.3),.44); X.add(z+.04,whoosh(.42,True,200,3800),.40); D.add(z+.05,thud(.4,70),.3)
# 19: das steht nicht im Lehrplan
q=S('19'); X.add(q-.02,zisch(1.2),.24,.3); X.add(q+.05,rec('zisch_405754',.4,2.4,1.,lo=900,pk=.4,r=.8),.10,.3); X.add(q+1.0,rec('husten_395199',0.,.6,1.2,lo=300,pk=.4,r=.1) if len(glob.glob('../snd/raw/husten_395199.wav')) else sniff(.2),.10,.3); X.add(te('19')+.25,quietsch(.12,1250),.22,-.3); X.add(te('19')+.42,quietsch(.10,1420),.18,-.3)
# 20: der neue neue Lehrer
q=S('20'); [X.add(q+.02+.628*k,pfote(140),.18,-.05) for k in range(8)]; [X.add(q+.25+.31*k,quietsch(.07,(1250,1400,1180,1500)[k%4]),.12,0) for k in range(3)]; q=S('20.3'); X.add(q+.02,stock_(),.30); [X.add(q+.12+.06*k,tuch(.2),.14,(-.5,.5,-.2,.3)[k]) for k in range(4)]; z=te('20')+.35; X.add(z,pop(420,1000,.09),.22); D.add(z,ting(96,1.),.12); [X.add(z+.30+.33*k,quietsch(.08,(1300,1480,1220,1560,1350,1500)[k%6]),.13,0) for k in range(6)]; X.add(z+1.55,stock_(),.24); X.add(z+1.70,stock_(),.24); knusper(z+2.2,.22,1.25,-.05); D.add(z+.1,loop('lachen_148915',END-z-.2,.5,5.5,1.05,lo=300,hi=6000,pk=.5),.10)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
