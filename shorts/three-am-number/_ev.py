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
def fwk(q,g=.3,pan=0,f=48,steig=True):      # Feuerwerk: steigt, knallt, knistert
    if steig and q>.45: X.add(q-.42,swp(900*(2.6)**(T(.40)/.40))*np.sin(np.pi*T(.40)/.40)**.6*.10+filt(noise(.40),'band',[1800,7000])*np.sin(np.pi*T(.40)/.40)*.05,g*.9,pan)
    X.add(q,impact(1.5,f,.6),g,pan); X.add(q,rec('rakete_404436',8.70,9.15,.7,lo=80,pk=.6,r=.2),g*.9,pan); D.add(q+.02,thud(.6,f*1.4),g*.6,pan); X.add(q+.20,knister(1.0,30),g*.42,pan); D.add(q+.12,funken(.5),g*.30,pan)
def stapf(q,g=.3,pan=0,k=1.): X.add(q,rec('schnee_420552',(.08,.56,1.22)[int(q*7)%3],(.34,.80,1.50)[int(q*7)%3],k,lo=180,pk=.6,r=.08),g,pan)
def hups(q,g=.3,pan=0,f=120): X.add(q,pfote(f),g,pan); X.add(q,thud(.16,90),g*.5,pan)
def flip(q,g=.2,pan=0): X.add(q,whoosh(.20,True,500,4200),g,pan); X.add(q+.12,karton(.08),g*.7,pan)
def laden_(q,g=.4,pan=0,m=88): X.add(q,stock_(),g,pan); X.add(q+.02,creak(.16),g*.35,pan); X.add(q+.14,stock_(),g*.7,pan); D.add(q+.05,ting(m,1.),g*.45,pan)
def welle_(q,d,g=.3): X.add(q,whoosh(d,True,180,2600),g); D.add(q,shimmer(d+.5,74),g*.6); X.add(q,riser_(d*.9,160,620),g*.4)
def frage(q,g=.2,pan=0): X.add(q,pop(520,1150,.09),g,pan); X.add(q+.10,pop(760,1500,.07),g*.6,pan)
def quak(d=.34,f=300,m=1.):                 # QUAAAK: Schnarrton durch zwei wandernde "Schnabel"-Bereiche
    t=T(d); u=t/d; f0=f*(1.10-.30*u+.10*np.exp(-t/.02))*(1+.025*np.sin(2*np.pi*41*t)); ph=2*np.pi*np.cumsum(f0)/SR; s=np.tanh(1.6*sum(np.sin(k*ph)/k**.5 for k in range(1,18))); tief=filt(s,'band',[380,900]); mitte=filt(s,'band',[900,1550]); hell=filt(s,'band',[2300,3500]); w=np.clip(t/(.22*d),0,1); y=tief*(1.0-.55*w)+mitte*(.35+.75*w)+hell*(.15+.55*w)+filt(noise(d),'band',[900,3200])*.10
    e=np.minimum(1,t/.010)*np.where(u<.74,1.,np.exp(-(t-.74*d)/.022)); return fade(y/(abs(y).max()+1e-9)*.62*m*e,.001,.012)
def ente(q,g=.6,pan=0.,d=.34,f=300): X.add(q,quak(d,f),g,pan); X.add(q,rec('gans_416893',.90,1.34,1.0,lo=520,pk=.5,r=.08),g*.45,pan)
def summ_(q,d,g=.3,pan=0.):                  # Handy brummt auf dem Holztisch
    t=T(d); X.add(q,fade((np.sign(np.sin(2*np.pi*152*t))*.20+np.sin(2*np.pi*76*t)*.35+filt(noise(d),'band',[300,1900])*.16)*(.72+.28*np.sin(2*np.pi*24*t)),.012,.05),g,pan)
def klingel(q,d,g=.16,pan=0.,ton=(1319,1661,1976,1661),e=.085):   # eigener Klingelton: vier helle Toene
    i=0; z=q
    while z<q+d-.03: X.add(z,mon(ton[i%len(ton)],.075),g,pan); D.add(z,mon(ton[i%len(ton)]*2,.05),g*.25,pan); z+=e; i+=1
def tut(q,d=.34,g=.12,pan=0.,f=425): t=T(d); X.add(q,fade(np.tanh(1.4*np.sin(2*np.pi*f*t))*.4,.008,.012),g,pan)
def lauf(a,b,e,g,pan=0.,k=1.05):             # Laufen im Schnee
    z=a; i=0
    while z<b: stapf(z,g*(1,.82)[i%2],pan+(-.12,.12)[i%2],k); z+=e; i+=1
def knusper(q,g=.4,pan=0.,i=0): a,b=((.28,.82),(.96,1.26),(1.64,1.92),(6.02,6.34))[i%4]; X.add(q,rec('kauen_389655',a,b,1.0,lo=220,pk=.7,r=.08),g,pan)
def rassel(q,d=.22,g=.2,pan=0.):             # Cornflakes-Packung wird geschuettelt
    t=T(d); X.add(q,fade(filt(noise(d),'band',[1500,7200])*(.35+.65*np.abs(np.sin(2*np.pi*13*t))**3)*.6,.004,.05),g,pan); X.add(q,karton(.09),g*.5,pan)
def zahlauf(q,m=79,g=.2,pan=0.): X.add(q,pop(480,1200,.08),g,pan); D.add(q+.01,ting(m,.8),g*.8,pan)
# --- Umgebung ---
A.b+=st(150,900)*(an((0,S('1b'),.55),(S('2'),S('3'),.45),(S('4'),S('8'),.5),(S('22'),S('22b'),.5))*.009)[:,None]
A.b+=st(110,520)*(an((S('1b'),S('2'),.6),(S('3'),S('4'),.6),(S('8'),S('14'),.55),(S('14b'),S('16'),.45),(S('23'),END,.35))*.012)[:,None]
amb('menge_399070',0,S('1b')-.02,.13,0,lo=180,hi=5200); amb('menge_399070',S('4')+.02,S('5.5')-.02,.10,0,lo=180,hi=5200,von=3.); amb('jubel_397434',wd('5',2)-.08,S('5.5')-.02,.15,0,lo=250,hi=6000,von=3.,bis=9.); amb('jubel_397434',S('22')+.05,S('22b')-.05,.075,0,lo=300,hi=5000,von=4.,bis=9.)
for a_,b_,g_ in ((S('1'),S('1b'),.045),(S('4'),S('5'),.045),(S('6b'),S('7'),.035)): amb('voegel_398736',a_,b_,g_,.3,lo=1500,von=1.)
for a_,b_,g_,h_ in ((S('1b'),S('1b.10'),.07,900),(S('8b'),S('9'),.12,1000),(S('10'),S('11'),.12,1200),(S('12'),S('13')+.3,.07,900),(S('6'),S('6b'),.22,2600)): amb('wind_407010',a_,b_,g_,0,lo=120,hi=h_,von=2.)
amb('wind_400992',S('6')+.1,S('6r'),.10,.2,lo=300,von=1.)
# der Schneesturm: draussen laut, drinnen dumpf
for a_,b_,g_,h_ in ((S('16'),S('16.8'),.26,3600),(S('17b'),S('18'),.17,3200),(S('18'),S('18b'),.34,4200),(S('19'),S('19w'),.24,2400),(S('19w'),S('20'),.17,2000),(S('20'),S('21w')+.6,.13,1500)): amb('wind_393003',a_,b_,g_,0,lo=110,hi=h_); amb('wind_407010',a_,b_,g_*.6,.3,lo=120,hi=h_*.6,von=3.)
for a_,b_,g_ in ((S('16.8'),S('17b'),.17),(S('18b'),S('19'),.19)): amb('wind_393003',a_,b_,g_,0,lo=80,hi=620)
amb('feuer_422850',S('22b'),S('23'),.13,-.2,lo=120,hi=6000); amb('feuer_422850',S('19x'),S('21'),.10,.4,lo=200,hi=5000,von=2.); amb('menge_399070',S('22b')+.05,S('23')-.05,.08,0,lo=180,hi=5200); amb('menge_399070',S('19w')+.4,S('20')+.1,.07,0,lo=150,hi=2600); amb('menge_399070',S('23f')+.05,S('24'),.17,0,lo=150,hi=3600,von=4.)
for a_,b_,e_,g_ in ((S('3'),S('3k')+.4,.72,.13),(S('5.9'),S('6')-.1,.72,.05),(S('8'),S('8.5')+.5,.72,.11),(S('9'),S('10'),.72,.08),(S('16b'),S('17'),.72,.09),(S('18b'),S('18b.2')+1.0,.72,.14)):
    q=a_+.15; i=0
    while q<b_: X.add(q,filt(clock(),'low',2600),g_*(1,.72)[i%2],-.4); q+=e_; i+=1
# --- Uebergaenge ---
no=('1','1b','1b.10','2','3k','3b','4b','5.9','6w','6r','7w','7b','8','8.5','8b','9.5','10t','11','12.4','13','14','14.2','14.4','15','16','16.8','16b','17b','18','18b','18b.2','19','19w','19x','20','21w','22b','23','23q','23f','23b','24','end')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: jeder hat eine Zahl
X.add(.0,impact(1.1,46,.4),.26); D.add(.02,shimmer(1.2,81),.12); [zahlauf(.10+z,m_,.13,p_) for z,m_,p_ in ((.02,76,-.5),(.10,79,.5),(.18,83,-.2),(.26,88,.2))]; q=S('1.6'); [zahlauf(q+z,m_,.22,p_) for z,m_,p_ in ((.02,79,-.5),(.47,83,-.15),(1.10,86,.15),(1.50,91,.5))]
# 1b: der Buergermeister ruft an, fuenf springen herein
q=S('1b'); tut(q+.02,.22,.10,-.2); z=wd('1b',3)-.10; [(X.add(z+.17*i,pop(420*1.12**i,900*1.12**i,.09),.26,p_),X.add(z+.17*i,poof(.22),.13,p_),D.add(z+.17*i,ting((76,79,83,86,91)[i],.7),.14,p_)) for i,p_ in enumerate((-.45,.45,-.3,.3,0))]
z=wd('1b',11)-.03; X.add(z,stempel(),.24); X.add(z,klapper(.06),.16); D.add(z,rec('uhrgong_388314',3.13,5.4,.62,lo=50,pk=.6,r=1.),.20); X.add(z,impact(1.6,38,.35),.18)
# 2: meine Zahl ist 1
q=S('2'); X.add(q-.06,whoosh(.2,False),.10); z=wd('2',2)-.03; X.add(z,pop(620,240,.12),.28); D.add(z+.02,ting(64,1.1),.20); X.add(z+.16,runter(.26,420,190),.10)
# 3: Oma schlaeft.  Klingeln.  Weg ist sie.
q=S('3'); X.add(q+.15,rec('schnarch_432996',.38,1.8,1.10,lo=90,pk=.5,r=.2),.20,-.1); q=S('3k'); klingel(q+.02,.62,.17,.3); summ_(q+.02,.60,.22,.3); X.add(q+.44,pop(700,1500,.05),.22,-.2); X.add(q+.62,tick(1700),.26,-.2); X.add(q+.63,impact(.4,70,.4),.20,-.2); X.add(q+.78,poof(.45),.46,-.2); X.add(q+.78,whoosh(.24,True,400,4200),.30,.2)
q=S('3b'); X.add(q,rumms(.9,46),.26); X.add(q,rec('tuer_264154',.02,.42,1.25,lo=120,pk=.7,r=.1),.32); X.add(q+.03,stock_(),.38); X.add(q+.02,impact(.7,52,.5),.27); X.add(q+.22,pfote(110),.32,.1); X.add(q+.16,rec('gasp_414213',0.,.6,1.25,lo=250,pk=.5,r=.1),.13,.6); z=wd('3b',3); X.add(z-.02,whoosh(.26,True,260,3600),.30,-.2); X.add(z+.12,metall(410,.9),.12,-.2); X.add(z+.14,flapp(.1),.16,-.2)
# 4: der Baecker
z=wd('4',3)-.05; X.add(z,pop(520,1500,.09),.28); [D.add(z+.05*k,ting((79,83,86,91)[k],.8),.20,(-.2,.2)[k%2]) for k in range(4)]; q=S('4.5'); [hups(q+.12+.393*k,.18,(-.4,.4)[k%2]) for k in range(4)]; X.add(q+.10,rec('kicher_351170',0.,.6,1.0,lo=250,pk=.5,r=.1),.15,-.4); X.add(q+.62,rec('jubel_403057',.5,1.3,1.15,lo=300,pk=.5,r=.3),.15,.3); X.add(q+.9,munch_(2),.16,-.4)
# 4b: die Ente, vierhundert
q=S('4b'); X.add(q-.08,whoosh(.3,True,240,3000),.18); z=wd('4b',3)-.04; X.add(z,impact(.9,44,.5),.27); D.add(z,shimmer(1.8,79),.20); [D.add(z+.045*k,ting((79,83,86,91,95,98)[k],1.),.15,(-.3,.3)[k%2]) for k in range(6)]; X.add(z+.02,poof(.4),.16); D.add(z+.06,aaah(.8,523)*.5+aaah(.8,659)*.4,.13); q=S('4b.5'); [X.add(q+.10+.09*k,quietsch(.09,(420,470,390,450,410)[k]),.10,(-.4,.3,-.2,.4,0)[k]) for k in range(5)]; frage(q+.30,.16,0); [X.add(q+.42+.05*k,tuch(.16),.17,(-.4,.3,-.2,.4,0)[k]) for k in range(5)]; X.add(q+.52,rec('hmm_275808',0.,.5,1.1,lo=150,pk=.5,r=.1),.10,-.3); ente(te('4b')+.10,.17,0,.13,420)
# 5: Chad, zwei Millionen
q=S('5'); [(X.add(q+z_,shut(),.44,p_),X.add(q+z_+.02,rec('kamera_176542',0.,.30,1.,lo=400,pk=.6,r=.08),.18,p_)) for z_,p_ in ((.18,-.4),(.52,.4),(.86,-.6),(1.22,.4),(1.50,-.4))]; z=wd('5',2)-.05; X.add(z,rec('kasse_351304',.45,1.6,1.05,lo=300,pk=.6,r=.4),.22); [D.add(z+.04*k,ting((84,88,91,96,100)[k],.8),.15,(-.3,.3)[k%2]) for k in range(5)]
q=S('5.5'); [X.add(q+.05+.185*k,quietsch(.07,(520,610)[k%2]),.17,(-.15,.15)[k%2]) for k in range(4)]; [X.add(q+.09+.185*k,pfote((150,180)[k%2]),.22,(-.15,.15)[k%2]) for k in range(4)]; q=S('5.9'); X.add(q+.02,rec('schnarch_108519',1.0,2.4,1.25,lo=120,pk=.5,r=.1),.42,.2)
# 6: der Wind nimmt den Hut
q=S('6'); X.add(q+.10,riser_(.72,160,520),.10); X.add(q+.2,flapp(.1),.14,.1); X.add(q+.42,flapp(.1),.16,.1); X.add(q+.60,flapp(.1),.18,.1); q=S('6w'); X.add(q-.04,whoosh(.55,True,200,3800),.44,.2); X.add(q+.02,hoch(.75,300,1300),.17,.4); X.add(q+.10,pop(900,220,.14),.40); D.add(q+.12,ting(58,1.4),.26); X.add(q+.13,rec('keuch_333397',.14,1.2,1.15,lo=200,pk=.5,r=.3),.30); [X.add(q+.20+.14*k,flapp(.08),.10,.3+.1*k) for k in range(5)]
q=S('6r'); X.add(q+.02,tick(1300),.12); X.add(q+.52,patsch(),.44,.1); X.add(q+.56,patsch(),.36,-.1); X.add(q+.62,tuch(.2),.20); X.add(S('6b')-.10,rec('schnuef_118965',0.,.5,1.2,lo=250,pk=.4,r=.1),.10)
# 7: Abo-Knopf: die Ente landet drauf.  Die Zahl ruettelt ... und bleibt 1
q=S('7'); X.add(q+.02,hoch(.34,320,980),.20,.4); ente(q+.10,.20,.4,.12,460); X.add(q+.62,shut(),.44); X.add(q+.62,bump(),.56,.1); ente(q+.64,.26,.2,.13,400); [D.add(q+.68+.08*k,ting((91,96,103)[k],1.2),.24-.02*k) for k in range(3)]; X.add(q+.66,rec('jubel_403057',.5,1.2,1.1,lo=300,pk=.5,r=.3),.12); X.add(q+.70,riser_(S('7w')-q-.72,200,760),.14)
q=S('7w'); z=q; i=0
while z<q+.60: X.add(z,tick((1500,1900,2300)[i%3]),.30); X.add(z,karton(.03),.14); z+=.0667; i+=1
X.add(q+.62,stempel(),.42); X.add(q+.63,metall(260,.5),.10); X.add(q+.70,runter(.46,560,150),.24); q=S('7b'); X.add(te('7b')-.16,loop('grille_429181',.5,0.,None,1.,lo=1800,pk=.4),.10,-.4)
# 8: drei Uhr nachts
q=S('8'); D.add(q,rec('uhrgong_388314',3.13,5.4,.62,lo=50,pk=.6,r=1.),.14); X.add(q+.25,rec('atem_409743',0.,.9,1.,lo=180,pk=.4,r=.2),.08,.2); q=S('8.5')
for a_,b_ in ((0.,.55),(.80,1.35),(1.6,S('8b')-q-.02)): summ_(q+a_,b_-a_,.42,.2); klingel(q+a_,b_-a_,.12,.2,(1175,1480,1760,1480))
z=te('8b')+.06; X.add(z,tick(1500),.22); [tut(z+.18+.30*k,.15,.11,.0,440) for k in range(3)]; X.add(S('8b')+.9,rec('eule_398734',1.40,2.70,.95,lo=200,pk=.4,r=.2),.13,.5); D.add(z+.10,glow(1.3,50),.10)
# 9: niemand verwaehlt sich nachts um drei
frage(S('9')+1.08,.20); z=te('9')+.02; X.add(z,tuch(.24),.26); X.add(z+.24,pfote(110),.40); X.add(z+.24,thud(.16,90),.22); X.add(z+.02,bett(.3),.14)
# 10: also ging ich hin.  Mit der Ente
q=S('10'); lauf(q+.03,S('10t')-.03,.209,.30); z=q+.10; i=0
while z<S('10t')-.05: X.add(z,ente_()[:int(.14*SR)],.12,-.45); rassel(z+.04,.10,.11,.1); z+=.418; i+=1
q=S('10t')
for k,z in enumerate((.18,.36,.54)): X.add(q+z,rec('klopft_412858',(1.395,1.575,1.755)[k],(1.565,1.745,2.02)[k],.95,lo=60,pk=.8,r=.05),.62); D.add(q+z,stock_(),.12)
X.add(q+.94,shut(),.26); X.add(q+.98,rec('tuer_104098',.18,.80,.95,lo=150,pk=.6,r=.15),.30); D.add(q+1.05,glow(1.1,74),.16)
z=wd('11b',2)-.10; X.add(z,whoosh(.16,True,400,3200),.14); rassel(z+.10,.30,.34,.1); D.add(z+.16,ting(91,1.),.18)
# 12: zwei Schuesseln.  Es knuspert abwechselnd
n0=0
for t0_ in np.arange(np.floor(S('12')*.85)-1,np.ceil((S('12.4')+.2)*.85)+1):
    for ph,p_ in ((0.,-.4),(.45,.4)):
        q=(t0_+.30-ph)/.85
        if S('12')+.05<q<S('12.4')+.10: knusper(q,.36,p_,n0); X.add(q-.16,rec('besteck_406428',0.,.14,1.1,lo=600,pk=.5,r=.05),.12,p_); n0+=1
q=S('12.4'); X.add(q+.30,rec('gaehn_240139',1.66,2.98,1.42,lo=170,pk=.6,r=.15),.34,.3); X.add(q+1.12,tuch(.22),.14,.3)
# 13: die Null ist weg
z=wd('13',5)-.02; X.add(S('13')+.05,riser_(max(.4,z-S('13')-.05),140,900),.18); [X.add(S('13')+.4+.075*k,tick(900+90*k),.10+.012*k,.3) for k in range(int(max(0,(z-S('13')-.45)/.075)))]; X.add(z+.10,pop(420,1700,.12),.46,.2); X.add(z+.10,impact(1.4,50,.35),.34); D.add(z+.12,shimmer(2.0,84),.32); [D.add(z+.12+.07*k,ting((79,83,86,91,95,98,103)[k],1.1),.20,(-.3,.3)[k%2]) for k in range(7)]
# 14: jetzt rufen alle an
q=S('14'); X.add(q+.02,rec('frauschrei_384213',.70,1.12,1.1,lo=300,pk=.6,r=.1),.17,-.1); [X.add(q+.05+.07*k,stock_()[:int(.05*SR)],.15,.4) for k in range(8)]; X.add(q+.02,klapper(.5),.10,-.2)
q=S('14.2'); [X.add(q+z_,quietsch(.12,f_),.24,p_) for z_,f_,p_ in ((.03,330,-.2),(.20,390,.2),(.37,310,-.1))]; X.add(q+.02,boing(),.20)
q=S('14.4'); e_=S('14b')-q; klingel(q+.02,e_-.06,.13,-.5,(1319,1661,1976,1661),.085); klingel(q+.04,e_-.08,.11,.5,(988,1319,988,1480),.11); klingel(q+.05,e_-.1,.09,0,(1760,2093),.07); summ_(q+.02,e_-.06,.34,0); X.add(q,rec('telefon_389604',.86,.86+e_*1.2,1.2,lo=300,pk=.5,r=.1),.14,.2); X.add(q+.52,tick(1300),.2)
z=te('14b')+.05; frage(z+.02,.24,.4); X.add(z,ente_(),.16,.4); X.add(z+.34,loop('grille_429181',.7,0.,None,1.,lo=1800,pk=.4),.07,-.4)
# 15: nicht geschlafen seit Dienstag
z=te('15')+.38; summ_(z-.30,.40,.34,.4); X.add(z+.05,runter(.18,520,190),.18); q=z+.20; X.add(q,platsch(),.52); plumps(q,.30); X.add(q+.01,bump(),.34); X.add(q+.03,klirr(),.12); [D.add(q+.22+.13*k,tropf((640,560,700)[k]),.16,(-.3,.3)[k%2]) for k in range(3)]

# 16: die kaelteste Nacht.  Die Ente rutscht vorbei
q=S('16'); X.add(q-.05,whoosh(.9,True,160,2600),.34); X.add(q+.02,rec('wind_400992',1.2,3.0,1.1,lo=250,pk=.5,r=.4),.22,.3); X.add(q+.10,raeder(1.5,880),.12,-.2); ente(q+.40,.20,.1,.14,430); X.add(q+.35,pop(700,1500,.08),.20,.3); X.add(q+1.2,eis(.4,5),.10,.4)
q=S('16.8'); z=wd('16',11)-.06; X.add(q,motor(max(.3,z-q+.05)),.17,.1); [X.add(q+.08+.11*k,metall((520,610,480)[k%3],.12),.07,.1) for k in range(int(max(1,(z-q-.1)/.11)))]; X.add(z,eis(.8,12),.40,.1); X.add(z+.02,impact(.8,48,.4),.24); X.add(z+.05,runter(.5,480,70),.24,.1); X.add(z+.06,klirr(),.14,.2); D.add(z+.04,shimmer(1.2,91),.16); X.add(z+.22,rec('eisk_263920',.18,.86,1.1,lo=300,pk=.5,r=.1),.18,.2)
q=S('16b'); X.add(q+.02,klapper(max(.1,ts('16b')-q-.02)+.02),.26,-.1); X.add(te('16b')-.02,klapper(.62),.30,-.1); D.add(te('16b')+.10,ting(98,.8),.10,-.1)
# 17: ich rufe an
q=S('17'); [X.add(q+.10+.13*k,mon((697,852,941,770,852)[k],.07),.14,.1) for k in range(4)]; X.add(q+.72,tick(1700),.14); q=S('17.5'); tut(q+.04,.62,.22,.0); tut(q+1.02,.40,.20,.0); X.add(q+.02,pop(520,980,.07),.14)
q=S('17b'); X.add(q,rumms(.8,42),.26); X.add(q,rec('tuer_264154',.02,.42,1.1,lo=100,pk=.7,r=.1),.32,-.2); X.add(q+.05,stock_(),.36,.2); X.add(q+.02,impact(.6,50,.5),.26); D.add(q+.08,glow(1.0,74),.12); z=q+.16; i=0
while z<S('18')-.02: (X.add(z,step(150),.26,(-.15,.15)[i%2]) if i<3 else stapf(z,.40,(-.15,.15)[i%2],1.0)); z+=.2417; i+=1
# 18: aber er kommt nicht
q=S('18'); X.add(q-.05,whoosh(.7,True,140,2400),.32); X.add(q+.15,rec('tuer_104098',.18,.80,.75,lo=130,pk=.6,r=.15),.17,-.5); X.add(q+1.05,creak(.5),.12,-.5); [X.add(q+.3+.4*k,flapp(.08),.08,.4) for k in range(4)]
q=S('18b'); X.add(q+.10,stempel(),.20); X.add(q+.10,klapper(.06),.18); D.add(q+.12,rec('uhrgong_388314',3.13,6.0,.56,lo=45,pk=.6,r=1.2),.14)
q=S('18b.2'); [X.add(q+.75+z_,filt(noise(.05),'band',[1800,8000])*np.exp(-T(.05)/.012),.24,.3) for z_ in (0,.07,.13,.20,.26)]; X.add(q+.75,rec('strom_396240',.15,.50,1.,lo=900,pk=.5,r=.05),.07,.3); X.add(q+1.05,shut(),.44); X.add(q+1.05,thud(.6,46),.44); X.add(q+1.07,runter(.55,260,60),.16)
# 19: die Lichter
z=wd('19',3)-.05; D.add(z,shimmer(2.6,79),.24); D.add(z,glow(2.6,70),.20); [D.add(z+.12+.16*k,ting((86,91,95,98,103,98,95,91)[k],1.1),.10,(-.4,.4)[k%2]) for k in range(8)]
r_=np.random.default_rng(7); z=S('19w')+.05
while z<S('20')+.15:                         # sehr viele Fuesse im Schnee, erst weit weg, dann nah
    u=np.clip((z-S('19w'))/(S('19x')+.5-S('19w')),0,1); stapf(z,.05+.19*u*r_.uniform(.7,1.2),r_.uniform(-.7,.7),r_.uniform(.8,1.15)); z+=.045+.035*r_.random()
for k in range(12): X.add(S('19w')+.15+.32*k,schelle(),.045+.012*k if k<9 else .15,(-.5,.5)[k%2])
D.add(S('19w')-.02,riser_(1.45,120,520),.16); q=S('19x'); X.add(q+.02,impact(1.4,46,.35),.30); [X.add(q+.10+.52*k,metall(300,.4),.13,.5) for k in range(3)]; [X.add(q+.05+.262*k,ente_()[:int(.14*SR)],.10,0) for k in range(5)]; X.add(q+.30,rec('besteck_406428',0.,.2,.9,lo=400,pk=.5,r=.06),.13,-.4)
# 20: "Sorry I'm late"
q=S('20'); X.add(q+.04,pfote(100),.36); X.add(q+.20,pfote(90),.26); z=wd('20',7); X.add(z+.02,tuch(.28),.26); X.add(z+.02,whoosh(.3,True,200,2200),.14)
# 21: Chad, schau nach oben
z=wd('21',1)-.05; X.add(z,tuch(.22),.18); D.add(z+.10,ting(91,1.2),.14); q=S('21w'); X.add(q-.05,whoosh(.2,True,300,2600),.12)
for k in range(30): v=k/30; X.add(q+.18+.82*(1-(1-v)**(1/3)),mon(520*3.4**v,.045),.17,(-.2,.2)[k%2]); X.add(q+.18+.82*(1-(1-v)**(1/3)),tick(1500+1200*v),.12)
q+=1.0; X.add(q,impact(1.6,42,.5),.52); X.add(q,poof(.4),.30); X.add(q+.12,poof(.35),.20,-.4); X.add(q+.20,poof(.35),.20,.4); X.add(q+.01,rec('kork_379407',0.,.30,1.,lo=120,pk=.6,r=.1),.30,-.3); D.add(q,shimmer(2.0,84),.30); [D.add(q+.05*k,ting((79,83,86,91,95,98,103)[k],1.2),.22,(-.3,.3)[k%2]) for k in range(7)]; X.add(q+.02,rec('jubel_403057',.4,1.9,1.02,lo=250,pk=.5,r=.5),.34); D.add(q+.08,loop('jubel_397434',max(.6,S('22')-q-.12),3.,9.,1.,lo=300,hi=5200,pk=.5),.22); [X.add(q+.15+.09*k,flapp(.07),.08,(-.5,.5)[k%2]) for k in range(9)]
# 22: Roentgenblick unter den Hut
q=S('22'); [(X.add(q+z_,shut(),.34,p_),X.add(q+z_+.02,rec('kamera_176542',0.,.30,1.,lo=400,pk=.6,r=.08),.13,p_)) for z_,p_ in ((.30,-.4),(.85,.4),(1.35,-.6),(1.9,.4),(2.45,-.4),(2.9,.4))]; X.add(q+.24,zapp(),.30); D.add(q+.28,glow(1.4,79),.12); X.add(q+.42,pop(480,230,.12),.30); D.add(q+.44,ting(58,1.4),.20); [X.add(q+.9+.42*k,pop(900+90*(k%3),1500,.05),.10,(-.5,.4)[k%2]) for k in range(6)]; z=wd('22',9)-.05; X.add(z,bump(),.30); X.add(z+.02,runter(.34,420,160),.16)
# 22b: das Wohnzimmer ist voll
z=wd('22b',2)-.05; X.add(z,pop(460,1650,.12),.42,-.2); X.add(z,impact(1.2,48,.35),.26); D.add(z+.02,shimmer(1.7,84),.24); [D.add(z+.02+.055*k,ting((79,83,86,91,95,98)[k],1.1),.18,(-.3,.3)[k%2]) for k in range(6)]; X.add(z+.18,rec('lachen_416703',0.,1.2,1.,lo=250,pk=.5,r=.3),.12,.3); knusper(S('22b')+.35,.16,.3,1); knusper(S('22b')+1.5,.16,-.3,2)
# 23: "Which explains the duck."  Stille ... QUAAAK
q=S('23q')+.10; ente(q,.98,0,.44,286); X.add(q,impact(.9,60,.5),.30); D.add(q+.02,quak(.40,286),.26); [X.add(q+z_,filt(quak(.36,286),'low',1700),g_,p_) for z_,g_,p_ in ((.27,.16,-.6),(.42,.08,.6))]
q=S('23f'); [laden_(q+z_,.38,p_,m_) for z_,p_,m_ in ((.02,-.4,84),(.10,.4,86),(.17,-.35,88),(.06,.35,91),(.24,-.4,93),(.14,.4,95))]
def resample(n,k):
    sr,x=wf.read(f'rufe/{n}.wav'); x=x.astype(np.float64)/32768; m=int(len(x)/k); return fade(np.interp(np.linspace(0,len(x)-1,m),np.arange(len(x)),x)*.5,.003,.03)
ruf=lambda n,q,g,pan=0.,k=1.: X.add(q,filt(resample(n,k),'high',160),g,pan)
ruf('hey',q+.10,.44,.4); ruf('nochmal',q+.20,.50,-.35); ruf('ernst',q+.34,.36,.4); ruf('drei',q+.46,.34,-.45); ruf('ruhe',q+.62,.34,.3)
q=S('23b'); [stapf(q+z_,.40,p_,.85) for z_,p_ in ((.06,-.4),(.12,.4),(.20,-.2),(.26,.3))]; [X.add(q+z_,thud(.2,70),.22,p_) for z_,p_ in ((.08,-.4),(.14,.4),(.22,0))]
# 24: "Who do I hit?"  Alle zeigen auf die Ente.  Und die quakt einfach noch einmal
q=S('24'); X.add(q-.02,whoosh(.26,True,240,3600),.34,-.4); X.add(q+.20,bremse(.22),.26); X.add(q+.22,pfote(100),.36); z=wd('24',3); X.add(z-.02,whoosh(.26,True,260,3600),.28,-.2); X.add(z+.12,metall(410,.9),.10,-.2)
q=S('end'); [X.add(q+.05+.022*k,tuch(.14),.17,(-.5,.5,-.3,.3,-.1,.1,0,.4)[k]) for k in range(8)]; X.add(q+.06,whoosh(.2,True,300,3000),.22); X.add(q+.10,impact(.8,56,.35),.26); D.add(q+.12,ting(91,1.),.12); X.add(q+1.12,quietsch(.10,520),.14,-.1); X.add(q+1.74,quietsch(.10,470),.14,.1); X.add(q+1.95,gulp(),.16,.3)
q+=2.15; ente(q,1.0,0,.46,280); X.add(q,impact(1.0,56,.5),.34); D.add(q+.02,quak(.42,280),.28); [hups(q+.27+.02*k,.26,(-.5,.5,-.3,.3,0)[k]) for k in range(5)]; X.add(q+.30,metall(330,1.2),.24,-.4); X.add(q+.10,rec('gasp_397317',0.,.6,1.2,lo=300,pk=.5,r=.2),.16,.3); [hups(q+.56+.02*k,.12,(-.4,.4,0)[k]) for k in range(3)]; D.add(q+.62,loop('lachen_403058',max(.5,END-q-.75),.4,5.6,1.05,lo=300,hi=6000,pk=.5),.16)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
