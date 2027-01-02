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
# ---------- Klaenge fuer diesen Short ----------
def amb(n_,a,b,g,pan=0.,lo=None,hi=None,k=1.,von=0.,bis=None): A.add(a,loop(n_,max(.4,b-a),von,bis,k,lo,hi,.5,.35),g,pan)
def stapf(q,g=.3,pan=0,k=1.): X.add(q,step(112*k),g,pan); X.add(q,pfote(120*k),g*.35,pan)
def frage(q,g=.2,pan=0): X.add(q,pop(520,1150,.09),g,pan); X.add(q+.10,pop(760,1500,.07),g*.6,pan)
HU=[('hupe_431841',.50,.98),('hupe_170243',.05,.40),('hupe_431841',2.0,2.72),('hupe_433578',.0,.42),('hupe_431841',3.75,4.70),('hupe_431841',5.25,7.3)]
def tut(q,i=0,g=.2,pan=0,k=1.,lo=260,hi=6500,x=X): n_,a,b=HU[i%6]; x.add(q,rec(n_,a,b,k,lo=lo,hi=hi,pk=.6,r=.05),g,pan)
def paddel(a,b,dt,g,pan=0):                                                              # Flossen schieben sich ueber den Asphalt
    q=a; i=0
    while q<b: X.add(q,gleit(.16),g,pan); X.add(q+.10,pfote(150),g*1.3,pan); q+=dt; i+=1
def tuer_(q,g,pan=0,k=1.): X.add(q,rec('autotuer_36834',.0,.3,k,lo=80,pk=.6,r=.05),g,pan)
def pieps(q,g=.1,pan=0,f=1900): X.add(q,pop(f*.8,f*1.35,.06),g,pan)                       # Schildkroeten-Baby
def trippel(a,b,n_,g):                                                                   # viele winzige Flossen
    for k in range(n_): q=a+(b-a)*rs.random(); X.add(q,tick(700+1500*rs.random()),g*(.5+.6*rs.random()),rs.random()*1.6-.8)
def halt(q,g=.5,pan=0): X.add(q-.12,whoosh(.16,True,300,3800),g*.45,pan); X.add(q,thud(.22,96),g,pan); X.add(q,patsch(),g*.45,pan); X.add(q+.01,impact(.9,58,.25),g*.6,pan)   # Papas Hand: STOPP
# --- Umgebung ---
E8=S('8')
A.b+=st(120,700)*(an((0,S('5c'),.7),(S('6'),S('7c'),.6),(S('7c'),E8,.3),(S('9'),S('9.5'),.25),(S('14.8'),END,.5))*.012)[:,None]
amb('autoinnen_369053',0,S('5'),.20,-.1,lo=45,hi=900); amb('autoinnen_369053',S('6'),S('6.3'),.14,0,lo=45,hi=800); amb('autoinnen_369053',S('6.9'),S('7c')+.5,.16,0,lo=45,hi=800); amb('autoinnen_369053',S('10'),S('11.9')+.9,.10,0,lo=45,hi=600); amb('autoinnen_369053',S('15'),END,.14,0,lo=45,hi=800)
for a_,b_,g_ in ((0,S('3'),.07),(S('3'),S('3b'),.12),(S('3b'),S('4.8'),.05),(S('7c'),E8,.07),(S('9b'),S('11.9'),.09),(S('11.9'),S('13'),.13),(S('13'),S('14'),.09),(S('14.4'),END,.12)): amb('wellen_425074',a_,b_,g_,.35,lo=160,hi=5200,von=1.)
for a_,b_ in ((0,S('3')),(S('5'),S('5c')),(S('9'),S('9.5')),(S('14.4'),END)): amb('voegel_398736',a_,b_,.05,-.3,lo=1500,von=1.)
amb('wellen_425074',S('8.6')-.12,S('9'),.42,0,lo=120,hi=8000,von=2.); amb('moewe_331685',S('8.6'),S('9'),.11,.3,lo=700,von=2.); amb('meer_245683',S('9.16')-.1,S('9b')+.2,.24,.1,lo=120,hi=7000)
amb('grille_429181',S('11.9')+1.2,S('14'),.045,.4,lo=2000)
# --- Uebergaenge ---
no=('1','1.9','2.5','3.7','5b','5c','5d','6.3','6.7','6.9','7','7c','8','8.6','8.15','8.22','9.5','9.16','9b','9h','10','10.5','10b','10p','11','11.9','11c','12','12.6','13b','13c','13d','14','14.4','14.8','15')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Papa haelt den Verkehr auf
halt(.12,.62); tut(.03,2,.24,-.4,1.06); [tut(q_,i_,g_,p_,k_) for q_,i_,g_,p_,k_ in ((.60,0,.36,-.5,1.),(1.05,1,.34,.5,1.18),(1.50,4,.17,-.2,.92),(1.85,3,.30,.5,1.1),(2.25,2,.24,-.5,.84))]; X.add(.55,impact(.9,52,.2),.22)
q=S('1.9'); paddel(q+.06,S('2')-.1,.62,.16,.1); frage(q+.52,.17,.1)
# 2: kein Polizist.  Er verkauft Sofas
q=S('2'); z=wd('2',4)+.03; X.add(z-.02,pop(300,900,.12),.40); X.add(z,whoosh(.44,True,400,5200),.24,.3); D.add(z+.04,ting(83,.8),.12,.3); X.add(z+.62,flapp(.10),.18,.6); tut(q+.30,1,.10,-.6,1.1)
q=S('2.5'); X.add(q-.03,poof(.5),.44); X.add(q,thud(.26,74),.44); X.add(q+.06,creak(.34),.22); X.add(q+.12,boing(),.14); X.add(q+.60,rec('tassen_389432',.0,.35,1.1,lo=500,pk=.4,r=.1),.10,.2); D.add(wd('2',7)-.02,ting(91,1.),.16); tut(q+.95,3,.10,.6,1.05)
# 3: Montag: sie will ueber die Strasse
q=S('3')
for z,p_,k_ in ((q+1.417,-.8,1.),(q+2.05,.8,.92)): X.add(z-.55,vorbei(1.1,.55,95*k_),.50,p_*.4); X.add(z-.30,whoosh(.62,True,180,3600),.42,-p_*.5); tut(z-.42,2,.17,p_*.6,k_*1.06); X.add(z+.03,poof(.4),.16)
[X.add(q+z_,suck(.10),.20) for z_ in (.70,1.48)]; [X.add(q+z_,pop(420,800,.07),.16) for z_ in (1.15,1.95)]; paddel(q+.05,q+.6,.38,.20)
q=S('3.7'); n_=(L['3']['words'][12][1] if len(L['3']['words'])>12 else te('3')); X.add(q+.02,rec('reifen_426021',.16,.86,1.0,lo=300,hi=7000,pk=.7,r=.06),.60,0); X.add(q+.02,loop('laster_401550',BR_+.1,.2,2.8,1.1,lo=50,hi=1600,pk=.6),.42,0); [stapf(q+.05+.105*k,.40,.6-.15*k,1.1) for k in range(4)]; halt(q+BR_,.66); X.add(q+BR_,rec('stein_164595',.8,1.1,.7,lo=60,hi=900,pk=.1),.0); X.add(q+BR_+.03,bump(),.40); X.add(q+BR_+.05,creak(.40),.26); X.add(q+BR_+.10,poof(.8),.34); X.add(q+BR_+.30,rec('sprueh_344664',.02,.7,.8,lo=600,pk=.5,r=.2),.22,-.3)
q=S('3b'); [tut(q+z_,i_,.22,p_,k_) for z_,i_,p_,k_ in ((.05,0,-.6,1.1),(.60,3,.6,1.),(1.10,1,-.2,.9))]; q=S('3c'); paddel(q+.1,S('4')-.1,.56,.13); tut(q+1.62,1,.09,-.7,1.05)
# 4: die Schlange wird laenger
q=S('4'); X.add(q-.05,whoosh(1.5,True,160,2600),.20); [tut(q+z_,i_,.22,p_,k_) for z_,i_,p_,k_ in ((.15,2,-.5,.95),(.6,0,.4,1.12),(1.05,3,-.4,.9),(1.45,1,.5,1.2))]; z=wd('4',6); D.add(z,ting(88,.9),.16,.3); D.add(z+.08,ting(95,.9),.12,.3); X.add(z,pop(420,980,.08),.18,.3)
q=S('4.8'); [X.add(q+.08+1.62*(k/22)**.85,pop(300+34*k,560+52*k,.05),.18+.004*k,-.5+k/22) for k in range(23)]; X.add(q+1.75,impact(.8,60,.3),.24); [D.add(q+1.76+.06*k,ting((86,90,93,98)[k],1.),.16,.3) for k in range(4)]; tut(q+1.9,2,.12,.5,1.1)
q=S('4b'); X.add(q,rec('jubel_403057',.5,2.4,1.1,lo=350,pk=.5,r=.6),.20); [X.add(q+.02+.03*k,pop(600+90*k,1500+120*k,.05),.20,(-.5,.5)[k%2]) for k in range(4)]; X.add(q+.02,poof(.5),.28); [tut(q+.22+z_,(0,1)[k%2],.17,(-.4,.4)[k%2],1.12) for k,z_ in enumerate((0.,.26,.52,.66,.92))]; [D.add(q+.1+.33*k,ting((79,83,86,91,86,83)[k],1.4),.14,(-.3,.3)[k%2]) for k in range(6)]
# 5: in der Schule lachen alle
q=S('5'); X.add(q+.02,rec('kinder_340962',7.0,9.2,1.0,lo=250,pk=.6,r=.5),.34,-.2); X.add(q+.3,rec('kicher_343991',0.,.9,1.05,lo=250,pk=.5,r=.2),.22,.4); X.add(q+.9,rec('kicher_351170',0.,.6,1.1,lo=250,pk=.5,r=.2),.16,-.5); q=S('5b'); X.add(q+.02,tuch(.16),.12,-.3); X.add(te('5b')-.05,rec('kicher_351170',0.,.5,1.0,lo=250,pk=.5,r=.1),.14,.5)
q=S('5c'); X.add(q-.04,rec('kratzer_337736',1.10,1.40,1.,lo=300,pk=.6,r=.05),.0); q=S('5d'); X.add(q+.02,impact(1.4,41,.06),.22); X.add(q+.12,tuch(.42),.16); X.add(q+.52,seufz(.5,150),.06)
# 6: wenn du abonnierst, wird sie schneller.  Wird sie nicht
q=S('6'); X.add(q-.02,poof(.3),.18); X.add(q+.02,bump(),.24); X.add(q+.25,creak(.3),.12); w_=wd('6',2); X.add(w_,pop(420,900,.09),.22)
q=S('6.3'); X.add(q-.10,riser_(.16,300,1800),.24); X.add(q,rec('motor_410131',2.2,3.7,1.45,lo=60,hi=5200,pk=.8,r=.1),.52); X.add(q,loop('feuer_422850',1.38,1.,None,1.1,lo=200,hi=6000,pk=.7),.32); X.add(q,rec('reifen_426021',.2,1.55,1.25,lo=600,pk=.6,r=.1),.22,.2); X.add(q,whoosh(1.35,True,240,5200),.52); X.add(q+.02,impact(1.2,44,.3),.40)
q=S('6.7'); X.add(q-.02,rec('kratzer_337736',1.10,1.42,1.,lo=300,pk=.7,r=.05),.34); X.add(q+.12,rec('grille_429181',1.,1.0+S('6.9')-q-.1,1.,lo=2000,pk=.5,r=.08),.20); X.add(q+.26,tick(1500),.18); X.add(q+.42,tick(1250),.14)
q=S('6.9'); w_=wd('6',10)+.12; X.add(w_-.30,gleit(.18),.20); X.add(w_-.10,whoosh(.12,False,500,3400),.28); X.add(w_,patsch(),.62); X.add(w_,bump(),.52); X.add(w_+.01,impact(.9,60,.3),.36); X.add(w_+.03,shut(),.30); [D.add(w_+.05+.07*k,ting((86,91,95,98,103)[k],1.3),.26,(-.3,.3)[k%2]) for k in range(5)]
# 7: der Buergermeister huepft ueber die Autodaecher
q=S('7')
for k in range(5):
    z=q+.15+.40*k; g_=.30+.07*k; X.add(z,metall(150+16*k,.34),g_*.8,.3); X.add(z,thud(.2,88+5*k),g_*1.3,.3); X.add(z+.01,klapper(.10),g_*.35,.3)
    if k<4: X.add(z+.02,boing(),.10+.02*k,.3); X.add(z+.10,whoosh(.26,True,300,2600),.10,.3)
tut(q+1.80,1,.26,.4,1.05); tut(q+.62,3,.10,-.5,1.1); D.add(wd('7',2) if len(L['7']['words'])>2 else q+.4,rec('uhrgong_388314',3.13,4.6,1.3,lo=90,pk=.5,r=.6),.12)
q=S('7b'); [X.add(q+.12+.21*k,tuch(.08),.10,.2) for k in range(7)]; D.add(q+.1,ting(96,.7),.05,.3); q=S('7c'); z=wd('7c',2)-.28; X.add(z,tuch(.20),.16); X.add(z+.12,zettel_(.22),.26,.2)
# 8: das alte Foto
q=S('8'); X.add(q-.05,whoosh(.4,True,200,1800),.12); X.add(q+.06,zettel_(.25),.20); X.add(S('8.6')-.55,whoosh(.60,True,160,2800),.20); D.add(S('8.6')-.4,rever(.42),.24)
q=S('8.6'); X.add(q-.02,rec('kamera_176542',0.,.5,1.,lo=300,pk=.6,r=.1),.36); D.add(q+.02,ting(91,1.6),.18); D.add(q+.10,shimmer(1.6,79),.12)
q=S('8.15'); X.add(q-.02,rec('moewe_174892',.4,2.3,1.08,lo=500,pk=.6,r=.4),.30,-.3); [X.add(q+.05+.13*k,flapp(.09),.16,(-.5,.1,.5)[k%3]) for k in range(12)]; halt(q+.10,.34); X.add(q+.9,rec('moewe_166710',2.6,4.2,1.1,lo=600,pk=.5,r=.4),.18,.5)
q=S('8.22'); [X.add(q+.08+.21*k,pfote(210),.20,-.05) for k in range(12)]; [X.add(q+.08+.21*k,tuch(.07),.10) for k in range(12)]; [D.add(q+.55+.32*k,ting((88,93,96,100)[k],1.2),.13,(-.2,.2)[k%2]) for k in range(4)]; pieps(q+.40,.09); pieps(q+1.5,.07)
# 9: Meeresschildkroeten kommen wirklich zurueck
q=S('9'); X.add(q-.04,whoosh(.2,True,300,2600),.10); X.add(q+.12,flapp(.14),.34,-.2); X.add(q+.14,karton(.12),.20,-.2)
q=S('9.5'); D_=S('9.16')-q; X.add(q-.12,whoosh(.7,True,120,2200),.24); [X.add(q+D_*k/30,tick(620+34*k),.12+.002*k,(-.2,.2)[k%2]) for k in range(1,31)]; D.add(q+.1,shimmer(2.6,76),.12); [X.add(q+.15+.45*k,gleit(.24),.12) for k in range(6)]
q=S('9.16'); X.add(q-.02,rec('platsch_361030',0.,.9,.9,lo=150,pk=.7,r=.3),.44,.2); [X.add(q+.1+.09*k,tropf(560+420*rs.random()),.08,rs.random()*.6) for k in range(9)]; paddel(q+.5,S('9b')-.1,.50,.20,.1); D.add(wd('9',19) if len(L['9']['words'])>19 else te('9'),ting(84,1.4),.10)
# 9b: das Versprechen
q=S('9b'); X.add(q+.1,tuch(.25),.08); q=S('9h'); paddel(q+.1,S('10')-.1,.7,.12); [D.add(q+.52+.30*k,ting((84,88,91,96)[k],1.5),.13,(-.2,.2)[k%2]) for k in range(4)]
# 10: Milo stellt sich dazu
q=S('10'); D_=S('10.5')-q; [stapf(q+.06+.235*k,.40,-.4+.06*k,1.12) for k in range(int((D_-.05)/.235))]; q=wd('10',8)+.02; halt(q+.06,.56,-.2); D.add(q+.12,ting(79,1.6),.12); D.add(q+.16,ting(86,1.6),.10)
q=S('10p'); X.add(q+.28,rec('schnuef_118965',0.,.8,1.0,lo=250,pk=.4,r=.1),.17,.1)
# 11: alle steigen aus.  Und machen das Licht aus
q=wd('11',4)-.05
for k in range(17): z=q+.03+.115*k+.05*rs.random(); tuer_(z,max(.10,.46-.022*k),rs.random()*1.5-.75,.9+.25*rs.random())
X.add(q+.25,rec('autotuer_411526',.2,.8,1.,lo=100,pk=.5,r=.1),.26,.4); X.add(q+.2,rec('menge_399070',5.,8.2,1.,lo=200,hi=3500,pk=.5,r=.8),.10); [stapf(q+.4+.13*k,.12,rs.random()*1.4-.7,.9+.2*rs.random()) for k in range(12)]; X.add(S('11')+.05,whoosh(2.0,True,140,1500),.13)
q=wd('11',12)-.05
for k in range(26): z=q+.045*k; X.add(z,tick(max(420,1500-42*k)),.34*np.exp(-.07*k)+.03,(-.35,.35)[k%2]); X.add(z,thud(.10,130-2*k),.22*np.exp(-.09*k)+.02,(-.35,.35)[k%2])
X.add(q+.05,rec('motoraus_405322',0.,1.2,1.,lo=50,hi=1500,pk=.5,r=.5),.22); X.add(q+.1,runter(1.4,150,52),.14); D.add(q+1.35,shimmer(2.2,81),.10)
q=S('11c'); X.add(q+.12,gleit(.30),.20); X.add(q+.34,pfote(110),.24); X.add(q+.78,gleit(.30),.20); X.add(q+1.0,pfote(105),.24); X.add(q+.5,rec('atem_409743',.2,1.0,1.,lo=250,pk=.4,r=.2),.07,-.2)
# 12: 21 Uhr 14.  Jubeln, aber leise
q=S('12'); w_=wd('12',1); X.add(w_-.02,pfote(95),.44,-.2); X.add(w_,thud(.24,84),.34,-.2); X.add(w_+.30,gleit(.32),.24,-.1); [D.add(w_+.55+.06*k,ting((79,83,86,91,95)[k],1.5),.15,(-.3,.3)[k%2]) for k in range(5)]; [X.add(w_+.60+.09*k,tuch(.09),.09,rs.random()*1.4-.7) for k in range(14)]; X.add(w_+.62,rec('atem_409743',.2,1.2,.9,lo=300,pk=.4,r=.3),.12,.3)
q=S('12.6'); X.add(q-.05,rec('wischer_50903',5.0,7.9,1.05,lo=150,hi=5000,pk=.6,r=.3),.34,-.2); [X.add(q+.30+.40*k,tropf(620+90*(k%3)),.24,(-.3,.2)[k%2]) for k in range(6)]; [X.add(q+.62+.40*k,tropf(380),.12,(-.3,.2)[k%2]) for k in range(5)]; tut(wd('12',9)+.02,0,.24,-.2,.70,180,2400); tut(wd('12',9)+.62,1,.16,-.2,.62,180,2000); [X.add(q+.4+.7*k,pfote(130),.16,.4) for k in range(3)]
# 13: 104 Eier
q=wd('13',1); D_=te('13')-q
for k in range(46): z=q+D_*k/46; X.add(z,pop(330+11*k,620+22*k,.05),.20,(-.2,.1,.3)[k%3])
z=te('13'); X.add(z,poof(.4),.24); [D.add(z+.02+.06*k,ting((84,88,91,96,100)[k],1.3),.20,(-.2,.2)[k%2]) for k in range(5)]; X.add(z+.30,rec('gasp_414213',0.,.6,1.1,lo=250,pk=.5,r=.2),.13,.3)
q=S('13b'); z=wd('13b',3)-.12; X.add(z,gleit(.40),.26); X.add(z+.42,gleit(.34),.24); X.add(z+.78,pfote(110),.26); X.add(z+.80,pop(500,300,.10),.20)
q=S('13c'); X.add(q-.06,rec('kratzer_337736',1.10,1.45,1.,lo=300,pk=.7,r=.05),.44); [X.add(q+.12+.07*k,tuch(.22),.24,(-.4,.4)[k%2]) for k in range(5)]; X.add(q+.34,rec('seufz_'+SEU_,0.,1.2,.85,lo=120,pk=.5,r=.3),.18,-.4); X.add(q+.30,aaah(.9,120),.12,.4); tut(q+.98,4,.14,.5,.95)
q=S('13d'); X.add(q+.10,tuch(.22),.16); halt(q+.62,.44,.2); halt(q+.68,.34,-.3)
# 14: Sommer.  Alle auf einmal
q=S('14'); D_=S('14.4')-q; [X.add(q+D_*(k+.02)/5,whoosh(.20,True,400,3600),.16,(-.4,.4)[k%2]) for k in range(5)]; [X.add(q+D_*k/20,tick((1500,1200)[k%2]),.11,.1) for k in range(20)]
q=S('14.4'); X.add(q-.02,poof(.7),.52); X.add(q,thud(.3,70),.42); X.add(q+.02,rec('knack_400653',7.0,8.6,1.4,lo=500,pk=.7,r=.2),.34); [X.add(q+.04+.60*(k/34)**1.0,pop(620+900*rs.random(),1400+900*rs.random(),.045),.17,rs.random()*1.4-.7) for k in range(34)]; [pieps(q+.12+.055*k,.07,rs.random()*1.4-.7,1500+1100*rs.random()) for k in range(11)]
q=S('14.8'); trippel(q,S('15'),210,.055); [pieps(q+.1+.17*k,.055,rs.random()*1.4-.7,1500+1100*rs.random()) for k in range(13)]; X.add(q+.1,rec('jubel_403057',.5,2.4,1.12,lo=350,pk=.5,r=.8),.10)
# 15: Nummer zwoelf
q=S('15'); trippel(q,te('15')+1.3,240,.036); tut(q+.45,1,.12,-.5,1.1); tut(q+1.55,3,.10,.5,1.05); w_=wd('15',14) if len(L['15']['words'])>14 else te('15')-.3; D.add(w_,ting(95,1.2),.16,-.1); D.add(w_+.08,ting(100,1.2),.12,-.1); X.add(w_-.02,flapp(.09),.16)
z=te('15')+1.35; X.add(z-.35,quietsch(.10,900),.10,.1); pieps(z-.30,.14,.1,1500); X.add(z-.05,runter(.42,900,380),.13,.1); X.add(z+.55,flapp(.12),.36,-.1); X.add(z+.56,pop(700,320,.10),.26,-.1); D.add(z+.60,ting(76,1.),.12)
z=END-.62; X.add(z,whoosh(.60,True,160,3000),.40); X.add(END-.16,tuch(.2),.26)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
