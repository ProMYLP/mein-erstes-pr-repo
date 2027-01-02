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
def hups(q,g=.3,pan=0,f=120): X.add(q,pfote(f),g,pan); X.add(q,thud(.16,90),g*.5,pan)
def frage(q,g=.2,pan=0): X.add(q,pop(520,1150,.09),g,pan); X.add(q+.10,pop(760,1500,.07),g*.6,pan)
def knopf(q,g=.7,pan=0): g*=.40; X.add(q-.02,thud(.12,170),g*.55,pan); X.add(q,tick(1180),g*1.0,pan); X.add(q,stock_(),g*.8,pan); X.add(q+.012,shut(),g*.55,pan); X.add(q+.10,tick(1750),g*.40,pan)     # der rote Knopf rastet ein
def spul(d):                                # Zurueckspulen: Erkennungszeichen dieses Shorts (Band, das rueckwaerts zwitschert)
    t=T(d); u=t/d; f=380*(4.6**(u**.85))*(1+.17*np.sin(2*np.pi*21*t)+.05*np.sin(2*np.pi*7.3*t)); z=2*((np.cumsum(f*.5)/SR)%1)-1; hack=.35+.65*(np.sin(2*np.pi*np.cumsum(22+16*u)/SR)>-.25)
    return fade((swp(f)*.30+filt(z,'band',[600,4600])*.26)*hack*np.minimum(1,(1-u)*7)+filt(noise(d),'band',[1300,7600])*.30*(.35+.65*np.abs(np.sin(2*np.pi*13*t)))*(.4+.6*u),.02,.04)
def zurueck(q,d,g=.5): X.add(q,spul(d),g,-.05); X.add(q,rever(min(.8,d)),g*.55); X.add(q+d-.09,suck(.12),g*.6); D.add(q+d-.01,ting(88,1.0),g*.42); D.add(q+d+.05,ting(95,1.0),g*.30); X.add(q+d-.01,pop(420,1100,.08),g*.6)
def matsch(q,g=.5,pan=0): X.add(q,matz(),g,pan); X.add(q,rec('platsch_360942',0.,.32,.9,lo=120,pk=.6,r=.1),g*.55,pan); X.add(q+.02,patsch(),g*.5,pan); X.add(q+.05,karton(.12),g*.35,pan)
def leer(q,g=.2,pan=0): X.add(q,tick(820),g,pan); X.add(q,klapper(.05),g*.25,pan); X.add(q+.085,tick(640),g*.55,pan)                     # leerer Knopf: klack, sonst nichts
def tasse(q,g=.3,pan=0,k=1.): X.add(q,rec('tassen_389432',.12,.52,k,lo=300,pk=.6,r=.15),g,pan)
def scherb(q,g=.12,pan=0,k=1.): X.add(q,rec('klirr_416288',.18,.48,k,lo=900,pk=.5,r=.1),g,pan)
def ballp(q,g=.3,pan=0,f=1.): X.add(q,thud(.16,115*f),g,pan); X.add(q,swp(330*f*np.exp(-T(.12)/.05)+150)*np.exp(-T(.12)/.035)*.5,g*.7,pan)
def watsch(a,b,rate,g,pan=0):              # Entenfuesse auf Stein
    q=a
    while q<b: X.add(q,patsch(),g*(.8+.4*rs.random()),pan); q+=1/rate
def uhr(a,b,g=.09,pan=-.45,e=.70):
    q=a; i=0
    while q<b: X.add(q,filt(clock(),'low',2600),g*(1,.72)[i%2],pan); q+=e; i+=1
# --- Umgebung ---
A.b+=st(150,900)*(an((0,S('4'),.6),(S('4'),S('5'),.35),(S('5'),S('7'),.6),(S('7'),S('8'),.35),(S('8'),S('9'),.6),(S('9'),S('11.7'),.35),(S('11.7'),S('12'),.6),(S('12'),S('15'),.35),(S('15'),END,.55))*.009)[:,None]
for a_,b_,g_ in ((0,S('3d.5'),.07),(S('5'),S('5b'),.07),(S('6'),S('7'),.06),(S('8'),S('9'),.06),(S('11.7'),S('11c'),.09),(S('11e')+1.2,S('12'),.08),(S('15'),S('15.3')+3.2,.05)): amb('voegel_398736',a_,b_,g_,.3,lo=1500,von=1.)
amb('menge_399070',0,S('2'),.055,0,lo=200,hi=4200); amb('menge_399070',S('3'),S('3d'),.045,0,lo=200,hi=4200,von=3.); amb('klasse_341509',S('5b'),S('5b.5'),.06,0,lo=250,hi=4200)
amb('brunnen_276279',S('8'),S('9'),.045,-.4,lo=300,hi=5000); amb('wind_407010',S('3d'),S('4'),.10,0,lo=150,hi=1300,von=2.)
uhr(S('4')+.3,S('5'),.07); uhr(S('7b')+.2,S('8'),.09); uhr(S('9')+.35,S('11.7'),.085); uhr(S('12')+.35,S('13'),.07); amb('grille_429181',S('13c'),S('14'),.06,.3,lo=2000)
# --- Uebergaenge ---
no=('1','1.8','2','2a','2b1','2r','2s','2b','2c','3','3d.5','4.5','4c','5b.5','6','6.7','7.4','7k','7b','8b','8c','8d','8e','9b','9k','10.4','11.7','11b','11b.3','11c','11d','11r','11e','11f','12','12b','13b','13c','13d','14.6','14.8','15','15.3')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: jeder hat einen roten Knopf.  Auch das Baby
q=.10; X.add(q+.02,rec('kette_340534',.08,.34,1.1,lo=600,pk=.5,r=.1),.16,.1); X.add(q+.10,whoosh(.34,True,300,3000),.13); X.add(q+.52,rec('kette_340534',.08,.34,.95,lo=600,pk=.5,r=.1),.10,.1); D.add(wd('1',5)-.02,ting(91,1.1),.20); D.add(wd('1',6)-.02,ting(98,1.2),.22,.1)
q=S('1.8'); [X.add(z,tick(1500),.11,.05) for z in (q+.10,q+.42)]; z=wd('1',10)-.02; [X.add(z+.05+.145*k,tick(1650),.17+.02*k,.05) for k in range(int(max(2,(S('2')-z-.1)/.145)))]; X.add(z+.05,rec('gasp_397317',0.,.7,1.1,lo=300,pk=.5,r=.2),.24,-.2); X.add(z+.09,rec('gasp_414213',0.,.8,1.15,lo=250,pk=.5),.18,.3); frage(z+.03,.20)
# 2: das Sandwich.  faellt, KLICK, zurueck, faellt wieder
q=S('2'); X.add(q-.06,whoosh(.24,True,300,3200),.12); [D.add(q+.12+.13*k,ting((88,92,95)[k],.8),.13,(-.2,.2,0)[k]) for k in range(3)]; X.add(wd('2',4)-.02,karton(.10),.12)
q=S('2a'); X.add(q+.02,runter(.58,1250,300),.24); X.add(q+.02,tuch(.16),.16); X.add(q+.06,rec('gasp_414213',0.,.8,1.25,lo=250,pk=.5),.20); matsch(q+.62,.66)
q=S('2b1'); X.add(q-.02,whoosh(.18,True,300,2600),.12); knopf(q+.20,.95); X.add(q+.22,impact(.8,60,.3),.30); D.add(q+.21,ting(84,1.2),.24)
zurueck(S('2r'),S('2s')-S('2r'),.62); X.add(S('2r')+.02,matz()[::-1],.40); D.add(S('2s')+.10,shimmer(.9,84),.12)
z=wd('2b',2)-.30; X.add(z+.02,runter(.50,1250,300),.20); matsch(z+.55,.62); X.add(z+.62,rec('gasp_414213',0.,.8,1.05,lo=250,pk=.5),.10)
q=S('2c'); [leer(q+.01+k/4.2,.40,-.1) for k in range(4)]; watsch(q+.02,q+.50,9,.13,.4); X.add(q+.34,quak(.20,330),.22,.4); [X.add(q+.58+.16*k,munch_(1),.22,.3) for k in range(2)]
# 3: alle sparen ihren
q=S('3'); X.add(q-.04,whoosh(.40,True,240,2600),.13,-.4); X.add(q+.14,metall(760,.22),.16,-.5); X.add(q+.16,shut(),.20,-.5); X.add(q+.62,tuch(.20),.15,-.2); X.add(q+1.05,tuch(.16),.14,.2); [X.add(q+1.42+.09*k,quietsch(.06,(1300,1450,1380)[k%3]),.10,.5) for k in range(3)]; D.add(q+1.62,ting(98,.9),.16,.5)
q=S('3b'); X.add(q-.06,whoosh(.22,True),.10); X.add(q+.04,wackel(1.85),.30); [stapf(q+.10+.46*k,.30,(-.2,.2)[k%2],.9) for k in range(6)]; [X.add(q+.30+.62*k,creak(.22),.12,(.2,-.2)[k%2]) for k in range(4)]; [tasse(q+.42+.62*k,.07,0,1.3) for k in range(3)]; D.add(te('3b')+.10,ting(95,1.),.20); D.add(te('3b')+.18,ting(100,1.),.16)
q=S('3c'); X.add(q+.02,glow(1.7,62),.11); D.add(q+.10,ting(103,1.4),.14); X.add(q+.74,whoosh(.24,True,300,2600),.18); [X.add(q+1.04+.015*k,step(84),.40,(-.6,.6)[k]) for k in range(2)]; X.add(q+1.05,metall(520,.30),.10,0)
q=S('3d'); X.add(q+.02,impact(1.2,44,.12),.22); X.add(q+.30,creak(.30),.07); X.add(te('3d')-1.62,quak(.26,300),.40)
q=S('3d.5'); [X.add(q+.04+.42*k,klapper(.34),.16,(-.4,.4,0)[k%3]) for k in range(4)]; X.add(q+.55,impact(1.0,48,.3),.44); X.add(q+.56,rec('gasp_397317',0.,.7,1.15,lo=300,pk=.5,r=.2),.24,.2); frage(q+.57,.16); X.add(q+1.0,quietsch(.14,520),.10)
# 4: Oma spart ihren
q=S('4'); X.add(q-.02,rec('kette_340534',.08,.34,.9,lo=600,pk=.5,r=.1),.05,.3); D.add(S('4.5')+.24,ting(88,1.3),.15,.2); X.add(S('4.5')+.16,tuch(.24),.12,.2); X.add(S('4b')-.02,tuch(.18),.08,-.3); q=S('4c')+.45; [X.add(q+.10+.30*k,tuch(.14),.17,-.2) for k in range(3)]; [X.add(q+.13+.30*k,pfote(130),.10,-.2) for k in range(3)]; D.add(te('4c')+.10,ting(95,1.4),.12)
# 5: vorsichtig.  Alles quietscht und knackt
q=S('5'); [X.add(q+.12+.37*k,quietsch(.10,(520,600,480,560)[k%4]),.13,(-.3,.3)[k%2]) for k in range(7)]; [X.add(q+.08+.37*k,tuch(.18),.20,(-.3,.3)[k%2]) for k in range(7)]; [X.add(q+.2+.23*k+.1*rs.random(),pop(900+500*rs.random(),2200,.025),.09,rs.random()-.5) for k in range(9)]; watsch(q+.05,q+1.5,8,.07,.5); X.add(q+1.55,quak(.24,340),.42,.4); X.add(q+1.60,rec('gasp_414213',0.,.8,1.25,lo=250,pk=.5),.22); X.add(q+1.62,boing(),.14)
q=S('5b'); z=wd('5b',4)+.10; X.add(q-.04,rec('ladengl_192761',0.,.6,1.1,lo=500,pk=.5,r=.3),.09,-.3); X.add(z-.05,rec('kratzer_337736',1.10,1.55,1.,lo=250,pk=.6,r=.1),.42); X.add(z+.06,rec('kinder_340962',7.,9.2,1.05,lo=300,pk=.5,r=.3)[:int(max(.4,S('5b.5')-z+.1)*SR)],.30); X.add(z+.02,impact(.7,60,.3),.22); X.add(z+.30,runter(.34,620,260),.12)
q=S('5b.5'); [D.add(q+.30+.13*k,ting((91,95,98)[k],.8),.12,.2) for k in range(3)]; X.add(q+.40,karton(.12),.16); X.add(q+1.1,tuch(.16),.09,.4)
# 6: aus Versehen auf den Abo-Knopf
q=S('6'); a_=wd('6',4)+.02; [X.add(q+.06+.34*k,quietsch(.10,(520,600,480)[k%3]),.11,-.3) for k in range(int((a_-.42-q)/.34))]; X.add(a_-.42,boing(),.36,-.2); X.add(a_-.40,hoch(.30,300,1300),.24); X.add(a_-.38,rec('gasp_414213',0.,.8,1.3,lo=250,pk=.5),.20)
X.add(a_,bump(),.52); X.add(a_,shut(),.38); X.add(a_+.01,quietsch(.16,420),.24); X.add(a_+.02,impact(.9,58,.4),.24); [D.add(a_+.06+.08*k,ting((91,96,103)[k],1.3),.28-.03*k) for k in range(3)]; X.add(a_+.05,rec('jubel_403057',.5,1.5,1.08,lo=300,pk=.5,r=.3),.18); X.add(a_+.03,poof(.4),.24); D.add(a_+.12,funken(.6),.14)
q=S('6.7'); X.add(q+.02,tuch(.2),.10); X.add(q+.62,quak(.20,320),.26,.4); D.add(q+1.10,ting(98,1.),.12)
# 7: der Ball.  Die Tasse von Opa
q=S('7'); T0=wd('7',4)-.05; e_=np.pi/7.2; k=1
while q+k*e_<T0-.36: ballp(q+k*e_,.40,-.1,1.25); k+=1
X.add(T0-.36,whoosh(.34,True,400,3200),.24); X.add(T0-.35,hoch(.30,360,900),.14)
q=S('7.4'); X.add(q-.02,bump(),.50,.2); X.add(q,stock_(),.36,.2); [tasse(q+.03+.24*k,.22-.02*k,.2,(1.0,1.08,.96,1.12)[k%4]) for k in range(3)]; X.add(q+.10,creak(.30),.12,.2); X.add(q+.62,runter(.55,900,420),.10,.2); X.add(q+.64,tuch(.3),.08); ballp(q+.95,.22,-.5)
q=S('7k'); X.add(q+.02,runter(.60,1500,260),.24); X.add(q+.02,riser_(.58,200,700),.12); z=q+.62; X.add(z,rec('vase_389804',0.,.42,1.,lo=200,pk=.8,r=.12),.74,.1); X.add(z,rec('klirr_404477',.05,.45,1.,lo=300,pk=.7,r=.15),.36,.2); X.add(z,impact(1.6,46,.25),.40); D.add(z+.01,rec('eisglas_380273',.1,.6,1.05,lo=600,pk=.6,r=.2),.32,.1); [scherb(z+.16+z_,g_,p_,k_) for z_,g_,p_,k_ in ((.0,.26,.3,1.1),(.13,.18,-.2,1.3),(.24,.13,.4,1.5),(.42,.08,0,1.7))]
q=S('7b'); D.add(q+.02,ting(86,2.),.10); scherb(q+.10,.05,.1,1.4); X.add(q+1.55,sniff(.22),.18,-.3); X.add(te('7b')+.05,rec('schnuef_118965',0.,.7,1.1,lo=250,pk=.4,r=.1),.12,-.3)
# 8: er fragt alle
q=S('8'); [stapf(q+.04+.20*k,.34,-.5+.12*k,1.1) for k in range(8)]; [scherb(q+.10+.20*k,.10+.03*(k%2),-.5+.12*k,1.1+.12*(k%3)) for k in range(8)]; X.add(S('8b')-.06,bremse(.16),.10,-.2); scherb(S('8b')+.02,.12,-.2,1.2)
X.add(S('8b')+.02,tuch(.22),.16,.2); X.add(te('8b')-.02,runter(.24,520,300),.10,.2); q=S('8c'); X.add(q-.06,whoosh(.20,True),.10); X.add(q+.34,whoosh(.24,True,240,2400),.22); [X.add(q+.57+.012*k,step(74),.40,(-.4,.4)[k]) for k in range(2)]; X.add(q+.57,shut(),.32); X.add(q+.58,impact(.9,52,.3),.32); X.add(q+.58,metall(430,.4),.16); scherb(q+.62,.16,-.3,1.1)
q=S('8d'); X.add(q-.06,whoosh(.20,True),.10); X.add(q+.33,rec('kasse_351304',.45,1.6,1.,lo=300,pk=.6,r=.4),.50,.2); D.add(q+.42,ting(100,1.2),.20,.2); D.add(q+.50,ting(103,1.2),.16,.3)
q=S('8e'); X.add(q-.06,whoosh(.20,True),.10); X.add(q+.02,karton(.10),.10,-.3); watsch(q+.44,q+.78,12,.16,.2); X.add(q+.46,quietsch(.24,380),.12,.2); X.add(q+.78,quak(.18,270,.9),.36,.2); frage(q+.76,.14,.2); X.add(te('8e')+.10,grille(.5),.10)
# 9/10: Oma nimmt die Kette ab.  Kein Knopf, ein Kronkorken
X.add(S('9')+.05,sniff(.22),.10,-.3); X.add(S('9b')+.05,tuch(.24),.12,.2); X.add(S('9b')-.02,seufz(.5,360),.10,.2); q=S('9k'); X.add(q+.12,rec('kette_340534',.08,.34,.85,lo=500,pk=.5,r=.1),.24,.2); X.add(q+.20,tuch(.45),.16,.1); X.add(q+.62,rec('kette_340534',.08,.34,1.05,lo=500,pk=.5,r=.1),.18,-.1); X.add(q+.84,metall(2300,.22),.10,-.2); D.add(q+.60,glow(1.0,70),.10)
q=S('10'); X.add(q+.10,tuch(.2),.08); q=S('10.4'); X.add(q+.10,metall(2500,.18),.12); X.add(q+.12,whoosh(.26,True,900,5200),.12); X.add(q+.50,metall(2050,.35),.30); X.add(q+.50,tick(2100),.26); D.add(q+.51,ting(91,1.4),.16); X.add(q+.52,rec('gasp_414213',0.,.8,1.15,lo=250,pk=.5),.18,-.2); z=wd('10',9)-.10; X.add(z,metall(2500,.18),.10); X.add(z+.02,whoosh(.26,True,900,5200),.10); X.add(z+.40,metall(1750,.35),.24); X.add(z+.40,tick(1700),.20); X.add(z+.42,thud(.5,50),.18)
# 11: damals, an einem Dienstag
q=S('11.7'); X.add(q-.42,rever(.44),.26); X.add(q-.01,whoosh(.3,False,300,4200),.20); D.add(q,shimmer(1.7,79),.22); X.add(q,poof(.4),.12); e_=np.pi/6.5; k=1
while q+k*e_<S('11b'): ballp(q+k*e_,.36,-.1,1.2); k+=1
[D.add(q+.3+.21*k,ting((91,95,98,100,98,95)[k%6],.7),.08,(-.3,.3)[k%2]) for k in range(6)]; X.add(q+.5,rec('kicher_351170',0.,.5,1.25,lo=300,pk=.5,r=.1),.16,-.2)
q=S('11b'); ballp(q+.40,.36,-.1,1.2); [ballp(q+.45+z,.34-.05*k,.05*k,1.2) for k,z in enumerate((.35,.62,.84))]; X.add(q+.50,hoch(.24,300,700),.14)
q=S('11b.3'); [X.add(q+.10+.165*k,pfote(170),.34,-.1) for k in range(8)]; [X.add(q+.11+.165*k,step(150),.18,-.1) for k in range(8)]; X.add(q+.02,raeder(1.3),.05); X.add(q+.70,rec('gasp_397317',0.,.7,1.1,lo=300,pk=.5,r=.2),.24,.4); X.add(q+.8,heart(),.24)
q=S('11c'); d_=S('11r')-q; v_=rec('laster_401550',.2,1.7,1.0,lo=50,hi=3400,pk=.7,r=.05); X.add(q-.30,v_*np.linspace(.15,1,len(v_))**1.4,.80,.4); m_=motor(d_+.02); X.add(q+.02,m_*np.linspace(.3,1,len(m_)),.50,.2); X.add(q+.26,rec('hupe_431841',3.7,5.0,.62,lo=90,pk=.7,r=.08),.95,.2); X.add(q+.10,riser_(d_-.1,140,900),.32); X.add(q+.30,heart(),.40); X.add(q+.72,heart(),.46); X.add(q+.95,rec('reifen_426021',.2,1.6,1.1,lo=300,pk=.6,r=.1)[:int((d_-.93)*SR)],.30,.1)
z=S('11d')+.28; knopf(z,1.25); X.add(z+.01,impact(1.4,44,.4),.44); D.add(z+.02,ting(84,1.6),.34); D.add(z+.02,shimmer(1.2,76),.24)
zurueck(S('11r'),S('11e')-S('11r'),.70)
q=S('11e'); X.add(q+.04,pfote(170),.30); X.add(q+.13,pfote(170),.30); X.add(q+.19,tuch(.16),.62,.1); X.add(q+.20,flapp(.12),.40,.1); X.add(q+.21,thud(.16,120),.40); X.add(q+.23,quietsch(.10,900),.14,-.1); X.add(q+.02,raeder(.5),.06)
v_=rec('laster_401550',.6,2.0,1.0,lo=50,hi=5200,pk=.8,r=.05); t_=np.arange(len(v_))/SR; X.add(q+.28,v_*np.exp(-((t_-.62)/.30)**2),.78,-.1); X.add(q+.30,vorbei(1.3,.5,120),.42,-.1); X.add(q+.36,rec('hupe_431841',3.7,4.7,.66,lo=90,pk=.7,r=.35),.40,-.4); X.add(q+.92,rec('kork_379407',0.,.30,1.,lo=120,pk=.7,r=.1),.44); X.add(q+.92,klatsch(),.26); X.add(q+.94,impact(.8,60,.4),.30); [X.add(q+1.10+.12*k,patsch(),.09,(-.4,.3,.1)[k]) for k in range(3)]; X.add(q+1.36,rec('puh_352391',0.,.7,1.05,lo=200,pk=.5,r=.2),.22,.1)
q=S('11f'); X.add(q+.02,tuch(.4),.26); X.add(q+.06,thud(.25,72),.26); X.add(q+.20,heart(),.24); D.add(q+.05,shimmer(1.2,84),.12)
# 12: warum hast du nichts gesagt?
q=S('12'); X.add(q-.30,rever(.32),.20); D.add(q,ting(79,1.4),.10); X.add(q+.42,sniff(.2),.08,-.3); X.add(S('12b')+.02,tuch(.18),.07,.2); D.add(te('12b')+.04,ting(95,1.2),.12)
# 13: danke!  danke!  danke!
q=S('13'); X.add(q-.02,whoosh(.20,True,300,3200),.16); X.add(q+.18,tuch(.4),.46); X.add(q+.19,thud(.28,80),.50); [D.add(q+.24+.10*k,ting((88,92,95)[k],.9),.13,(-.2,.2,0)[k]) for k in range(3)]
q=S('13b'); X.add(q-.05,shut(),.40,.2); X.add(q-.03,creak(.24),.42,.2); X.add(q+.20,stock_(),.42,.2); X.add(q+.13,rec('gasp_397317',0.,.7,1.05,lo=300,pk=.5,r=.2),.24,-.4); D.add(q+.22,ting(95,1.),.14,.2)
q=S('13c'); X.add(q-.18,rec('schnarch_432996',.2,1.0,1.1,lo=80,pk=.5,r=.1)[:int(.34*SR)],.20,.2); X.add(q-.02,hoch(.24,260,820),.26,-.4); X.add(q+.20,boing(),.20,-.4); X.add(q+.30,rec('gasp_397317',0.,.7,1.05,lo=300,pk=.5,r=.2),.26,.2); X.add(q+.32,bett(.4),.16,.2)
X.add(S('13d')+.03,bett(.35),.14); X.add(te('13d')+.12,rec('seufz_344407',0.,.9,1.1,lo=200,pk=.5,r=.2),.20,.1); X.add(te('13d')+.30,rec('kicher_343991',0.,.8,.95,lo=250,pk=.5,r=.1),.16,-.4)
# 14: Klebeband.  Sie ist undicht.  Sie ist perfekt
q=S('14'); X.add(q-.04,whoosh(.22,True),.10); X.add(q+.12,rec('klebeband_235502',1.35,2.35,1.,lo=300,pk=.7,r=.08),.62,-.2); X.add(q+1.14,tick(2600),.30,-.2); X.add(q+1.17,patsch(),.24,-.1); X.add(q+1.2,rec('giessen_419738',2.,2.9,1.25,lo=300,hi=7000,pk=.5,r=.1)[:int((S('14.6')-q-1.18)*SR)],.22,.1)
q=S('14.6'); X.add(q+.01,pop(900,420,.07),.26,-.3); X.add(q+.08,pop(1000,460,.07),.24,.3); X.add(q+.16,pop(820,380,.07),.22,0); [X.add(q+.12+.085*k,tropf((820,1040,700,940,1180)[k%5]),.17,(-.6,.6,-.3,.3)[k%4]) for k in range(int((te('14')+.95-q)/.085))]; amb('giessen_419738',q+.06,te('14')+.95,.10,0,lo=600,hi=7000,von=3.,bis=12.); [D.add(q+.30+.31*k,metall((1500,1900,1300,1700)[k%4],.12),.07,(-.6,.6,-.3,.3)[k%4]) for k in range(6)]
X.add(S('14.8')+.30,rec('lachen_416703',.1,1.6,1.05,lo=250,pk=.5,r=.4),.16,.2); D.add(wd('14',9)-.02,ting(100,1.4),.16); X.add(te('14')+.25,rec('kicher_351170',0.,.5,.95,lo=250,pk=.5,r=.1),.14,-.3)
# 15: und die Ente?
TIP=END-1.92; PR=END-1.62; q=S('15'); X.add(q-.02,impact(1.4,42,.12),.32); X.add(te('15')-1.30,thud(.4,50),.14)
[X.add(S('15.3')+.10+.44*k,klapper(.30),.08+.006*k,(-.5,.5,-.2,.3)[k%4]) for k in range(int((TIP-S('15.3'))/.44))]; k=0; z=te('15')+.32
X.add(z-.02,pop(420,1100,.09),.26); D.add(z,ting(91,1.2),.16)
while z+.15<TIP: X.add(z+.15,heart(),.20+.03*k,0); z+=.62; k+=1
X.add(TIP-.62,creak(.40),.16); X.add(TIP-.02,quak(.24,310),.48); X.add(TIP+.01,hoch(.28,280,760),.18); X.add(TIP+.03,rec('gasp_397317',0.,.7,1.15,lo=300,pk=.5,r=.2),.34,-.2); X.add(TIP+.06,rec('schreck_414213',0.,.8,1.1,lo=250,pk=.5),.26,.3)
knopf(PR,1.30); X.add(PR+.01,impact(1.3,42,.4),.44); D.add(PR+.02,ting(84,1.4),.30); d_=END-PR-.12; X.add(PR+.12,spul(d_),.66); X.add(PR+.12,rever(d_*.98),.36); [X.add(PR+.22+.19*k,tick((1500,1900,1300)[k%3]),.10,(-.4,.4)[k%2]) for k in range(6)]
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
