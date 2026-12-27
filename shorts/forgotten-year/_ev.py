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
# --- Umgebung ---
A.b+=st(150,900)*(an((0,S('5'),.6),(S('6'),S('10'),.5),(S('12'),S('15'),.45),(S('kl'),END,.45))*.009)[:,None]
A.b+=st(120,520)*(an((S('10'),S('12'),.5),(S('15'),S('kl'),.7))*.012)[:,None]
q=S('fw'); Q0=q+.92                                                               # so lange feiert die Stadt, dann kommt die Welle
amb('menge_399070',0,Q0,.17,0,lo=180,hi=5200); amb('jubel_397434',S('1.6')-.1,S('1.6')+.40,.10,.2,lo=300,hi=5000,von=3.,bis=9.); amb('jubel_397434',S('2')-.05,Q0,.20,0,lo=250,hi=6000,von=3.,bis=9.)
amb('wind_407010',S('fw')+.9,S('5'),.13,0,lo=150,hi=1500,von=1.); amb('wind_407010',S('7b')+.6,S('8'),.16,0,lo=150,hi=1500,von=4.)
amb('klasse_341509',S('5')+.02,S('6'),.08,0,lo=250,hi=4200); amb('menge_399070',S('7'),S('7b')+.55,.10,0,lo=180,hi=5200)
for a_,b_,g_ in ((S('8'),S('10'),.07),(S('12'),S('15'),.05),(S('kl')+.4,S('19b'),.07),(S('19b.6'),S('22'),.06)): amb('voegel_398736',a_,b_,g_,.3,lo=1500,von=1.)
amb('feuer_422850',S('10'),S('12'),.16,-.2,lo=120,hi=6000)
for a_,b_,g_ in ((S('15'),S('16'),.09),(S('16'),te('16')+.80,.07)): amb('wind_407010',a_,b_,g_,0,lo=120,hi=900,von=2.)
q=S('15')+.25; i=0
while q<te('16')+.7: X.add(q,filt(clock(),'low',2600),.11*(1,.72)[i%2],-.4); q+=.70; i+=1
# --- Uebergaenge ---
no=('1','1b','2','2.1','2.2','bong','fw','3b','3c','6','7b','10.4','11.2','13','13b','13c','14','14.4','15','15b','16','kl','17','18','19','19b','19b.3','19b.6','hug','20','20b','20c','20d','21','22','23','24','end')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: Party, Feuerwerk weit weg.  Dann vergessen alle
fwk(.10+.45,.12,.5,52); fwk(.10+1.15,.12,-.3,46); X.add(.32,rec('kork_379407',0.,.30,1.,lo=120,pk=.6,r=.1),.26,-.5); X.add(.95,honk(560,.22),.07,.6)
q=S('1.6'); welle_(q+.10,.55,.22); [X.add(q+z,pop(760,300,.09),.20,p_) for z,p_ in ((.36,-.4),(.42,0),(.47,.4))]; frage(q+.62,.17,-.35); frage(q+.76,.15,.05)
X.add(S('1b')+.02,thud(.4,54),.18)
# 2: drei, zwei, eins
for i,q in enumerate((S('2'),S('2.1'),S('2.2'))): X.add(q+.02,impact(.9,(52,49,46)[i],.4),.34+.05*i); X.add(q+.02,klatsch(),.16,.2)
X.add(S('2.1')+.02,clock(),.60); X.add(S('2.1')+.32,clock(),.44); X.add(S('2')+.1,riser_(S('bong')-S('2')-.15,150,980),.12); X.add(S('2.2')+.1,wirbel(S('bong')-S('2.2')-.12),.22)
# Mitternacht
q=S('bong'); X.add(q,rec('uhrgong_388314',3.13,7.6,.80,lo=60,pk=.7,r=1.2),.62); D.add(q,rec('uhrgong_388314',3.13,7.6,.80,lo=60,pk=.6,r=1.2),.24); X.add(q,impact(2.2,34,.5),.60); X.add(q+.02,rumms(1.2,36),.24); D.add(q+.05,shimmer(1.6,72),.22); X.add(q+.10,whoosh(.7,True,200,3600),.24)
q=S('fw'); [fwk(q+z,g_,p_,f_,z>.3) for z,g_,p_,f_ in ((.0,.40,-.4,46),(.12,.42,.45,42),(.42,.46,-.05,38),(.70,.32,.6,50),(.92,.24,-.6,54))]; X.add(q,rec('jubel_403057',.4,1.9,1.05,lo=250,pk=.5,r=.5),.30); welle_(q+.10,1.25,.42); X.add(q+1.32,poof(.4),.14); D.add(q+1.34,ting(76,1.6),.10)
# 3: das Brautpaar
q=S('3'); X.add(q+.18,pop(900,460,.09),.20,-.3); X.add(q+.3,flapp(.1),.10,-.2); X.add(S('3b')+.02,tuch(.2),.10,.3); D.add(te('3b')-.02,ting(96,1.),.20,.3); q=S('3c'); [D.add(q+.03+.05*k,ting((88,92,95,100)[k],.8),.17,-.3) for k in range(4)]; X.add(q+.04,klatsch(),.24,-.3)
# 4: wem gehoeren diese Arme?
q=S('4'); X.add(q+.02,whoosh(.2,True,300,2600),.20); X.add(q+.50,creak(.28),.26); X.add(q+.52,hoch(.26,160,420),.26); X.add(q+.76,bump(),.56); X.add(q+.77,boing(),.24); [X.add(q+z,quietsch(.12,(420,470,400,450)[k%4]),.13,(-.4,.4)[k%2]) for k,z in enumerate((1.05,1.40,1.75,2.10))]; D.add(q+.90,ting(98,1.2),.20)
# 5: die Schule faengt neu an
X.add(S('5')-.02,rec('ladengl_192761',0.,.85,1.1,lo=500,pk=.5,r=.3),.18,-.3); X.add(S('5')+.3,kreide(.14),.12,.4); X.add(S('5')+.62,kreide(.12),.10,.4); q=S('5.4'); X.add(q+.06,rec('tuer_264154',.02,.42,.9,lo=200,pk=.6,r=.1),.26,.2); X.add(q+.95,rec('tuer_264154',.02,.42,1.1,lo=200,pk=.6,r=.1),.14,.2); z=wd('5',10)-.03; X.add(z,stempel(),.36); D.add(z+.02,ting(79,1.),.16)
# 6: Abo-Knopf und das Foto
q=S('6'); X.add(q-.06,whoosh(.26,True,300,3200),.18); X.add(q+.44,shut(),.46); X.add(q+.50,bump(),.50); D.add(q+.52,ting(91,1.2),.26); D.add(q+.60,ting(96,1.2),.24); D.add(q+.68,ting(103,1.4),.20); X.add(q+.52,rec('jubel_403057',.5,1.3,1.1,lo=300,pk=.5,r=.3),.12); z=wd('6',5)-.06; flip(z,.34,.4); X.add(z+.24,runter(.40,900,260),.18,.4); X.add(z+.26,pop(900,420,.09),.18,.4)
# 7: Leo.  Wunderkerzen, Feuerwerk, Lachen
q=S('7'); e_=S('7b')+.50; X.add(q+.02,loop('zisch_405754',e_-q,.6,2.4,1.25,lo=3000,hi=11000,pk=.4),.16,-.2); [fwk(q+z,.15,p_,f_) for z,p_,f_ in ((.10,-.5,50),(.70,.5,46),(1.35,0,44),(1.90,-.5,52))]; X.add(q+.25,rec('kicher_343991',0.,.8,.95,lo=250,pk=.5,r=.1),.16,-.3); X.add(q+1.75,rec('kicher_351170',0.,.5,.95,lo=250,pk=.5,r=.1),.14,.3)
q=S('7b')+.52; welle_(q-.22,.50,.26); X.add(q+.12,pop(760,280,.10),.28,.3); X.add(q+.10,zisch(.25),.10,.3); frage(q+.45,.20,.3); stapf(S('7b')+1.08,.26,.3); stapf(S('7b')+1.42,.24,.4); X.add(q+.62,thud(.5,48),.18)
# 8/9: Kennen wir uns?  Der Plan
X.add(S('8')+.06,tuch(.2),.10,.2); q=S('9'); X.add(q-.02,zettel_(.3),.20); X.add(q+.12,impact(.8,60,.4),.34); X.add(q+.12,klatsch(),.30); q=S('9.4'); [stapf(q+.06+.372*k,.42,(-.2,.2)[k%2],.92) for k in range(6)]; [X.add(q+.10+.372*k,klapper(.12),.07,0) for k in range(5)]
# 10: Pizza mit Ananas
q=S('10'); X.add(q+.02,karton(.12),.26); X.add(q+.02,thud(.2,80),.24); X.add(q+.60,karton(.2),.34); X.add(q+.62,creak(.24),.12); D.add(q+.76,shimmer(1.5,83),.26); X.add(q+.78,hol(.3),.08); [D.add(q+.82+.14*k,ting((91,95,98)[k],.7),.12,(-.3,.3,0)[k]) for k in range(3)]
q=S('10.4'); X.add(q+.06,mega(.0001) if False else quietsch(.12,520),.16,.2); z=q+.30
while z<S('11')-.12: X.add(z,munch_(2),.34,.2); X.add(z+.02,rec('essen_429111',.1,.5,1.2,lo=300,pk=.5,r=.1),.22,.2); z+=.385
[X.add(q+.4+.52*k,patsch(),.10,(.5,-.1,.4)[k]) for k in range(3)]
# 11: gewinnen lassen
q=S('11'); z=q+.04; i=0
while z<S('11.2')+.24: X.add(z,tick((2300,1900,2600)[i%3]),.17,.35); i+=1; z+=.055+.03*rs.random()
[X.add(q+.05+.098*k,mon((784,988,784,1175,988,784,659,784,988,1175)[k%10],.07),.055,0) for k in range(8)]; q=S('11.2')+.28; [X.add(q+.09*k,mon((784,988,1175,1568)[k],.12 if k<3 else .34),.15,0) for k in range(4)]; X.add(q,poof(.3),.14); X.add(q+.02,rec('jubel_403057',.4,1.2,1.1,lo=300,pk=.5,r=.3),.20); q=S('11.2')+.66; [X.add(q+.419*k,boing(),.12,.4) for k in range(2)]; [hups(q+.419*(k+1),.34,.4) for k in range(2)]
# 12/13: der Witz.  Ba-dum-tss
q=S('12'); X.add(q+.04,rec('tuer_264154',.05,.40,.85,lo=150,pk=.6,r=.1),.18); X.add(q+.50,pop(480,1050,.08),.22,-.3); D.add(q+.62,ting(96,1.),.24,-.3); X.add(S('13b')+.02,tick(1500),.14,.2)
q=te('13c')+.06; X.add(q,patsch(),.42,-.1); X.add(q,thud(.16,150),.30,-.1); X.add(q+.15,patsch(),.38,.1); X.add(q+.15,thud(.18,105),.34,.1); X.add(q+.34,filt(noise(.9),'high',5200)*np.exp(-T(.9)/.22),.16,.3); X.add(q+.34,metall(3100,.6),.05,.3); X.add(q+.34,bump(),.24)
# 14: er lacht Traenen
q=S('14'); X.add(q-.20,runter(.20,900,300),.18,.2); X.add(q-.02,bump(),.70,.2); X.add(q-.02,poof(.5),.34,.2); X.add(q+.01,rec('schnee_420552',.08,.34,.7,lo=120,pk=.7,r=.1),.50,.2); X.add(q+.04,rec('lachen_434108',.35,2.4,1.06,lo=250,pk=.5,r=.4),.30,.2); [X.add(q+.12+.196*k,tuch(.14),.16,(.1,.4)[k%2]) for k in range(6)]
X.add(S('14.4')+.02,rec('lachen_434108',2.6,3.4,1.0,lo=250,pk=.5,r=.4),.10,.3); X.add(wd('14',7)-.02,heart(),.20)
# 15: dieses Jahr bin ich muede
q=S('15'); [X.add(q+.13+.13*k,page(.14),.13,(-.3,0,.3)[k%3]) for k in range(6)]; X.add(q+.02,tuch(.5),.12); X.add(q+1.45,rec('seufz_344407',0.,.9,1.15,lo=200,pk=.5,r=.2),.16); q=S('15b'); X.add(q+.02,zettel_(.4),.12); D.add(q+1.75,tropf(620),.22); D.add(q+2.65,tropf(560),.18); X.add(q+3.0,sniff(.22),.12)
q=S('16'); X.add(q+.03,tuch(.6),.30); X.add(q+.10,bett(.6),.18)
for k,z in enumerate((.86,1.13,1.40)): X.add(te('16')+z,rec('klopft_412858',(1.395,1.575,1.755)[k],(1.565,1.745,2.02)[k],.92,lo=60,pk=.8,r=.05),.80,-.3); X.add(te('16')+z,thud(.18,92),.44,-.3); D.add(te('16')+z,stock_(),.12,-.3)
# Die Tuer geht auf
q=S('kl'); [X.add(q+z,pfote(150),.20,.4) for z in (.04,.20,.34)]; X.add(q+.28,klapper(.10),.34); X.add(q+.32,shut(),.30); X.add(q+.36,rec('tuer_104098',.18,.80,1.15,lo=180,pk=.6,r=.15),.26); X.add(q+.40,whoosh(.45,True,200,2400),.20); D.add(q+.46,glow(1.1,76),.12); D.add(q+.52,shimmer(1.3,79),.14)
# 17-19: er weiss es noch
X.add(S('18')+.02,rec('gasp_414213',0.,.8,1.15,lo=250,pk=.5),.20); X.add(S('18')+.03,hol(.3),.10); [D.add(wd('18',1)+z,tropf(f_),.13,p_) for z,f_,p_ in ((.45,640,-.2),(.85,580,.2))]
# Rueckblick: was wir nicht gesehen haben
for i in ('19b','19b.3'): X.add(S(i)-.16,rever(.30),.26); X.add(S(i),shut(),.34); D.add(S(i)+.01,ting(84,1.),.12)
X.add(S('19b.6')-.14,whoosh(.28,False),.16); X.add(S('19b.6')+.55,sniff(.2),.10)
q=S('hug'); X.add(q-.02,karton(.14),.30,.4); X.add(q+.02,poof(.5),.28,.4); X.add(q+.03,rec('schnee_420552',.56,.80,.8,lo=150,pk=.6,r=.1),.30,.4); X.add(q+.17,tuch(.5),.46); X.add(q+.20,thud(.35,72),.50); D.add(q+.30,shimmer(2.2,84),.20); [D.add(q+.34+.22*k,ting((88,91,95,100)[k],.9),.13,(-.3,.3)[k%2]) for k in range(4)]; X.add(q+1.05,rec('schnuef_118965',0.,.8,1.1,lo=250,pk=.4,r=.1),.14)
# 20: ein Fenster nach dem anderen
q=S('20'); laden_(q+.02,.62,.2,88); X.add(q+.28,rec('gasp_397317',0.,.7,1.2,lo=300,pk=.5,r=.2),.16,.2); laden_(S('20b')-.06,.62,-.3,91); X.add(S('20c')+.02,tick(1500),.12); z=wd('20c',5)-.03; X.add(z,stempel(),.36); D.add(z+.02,ting(79,1.),.16); q=S('20d'); X.add(q+.04,tuch(.18),.14,.2); D.add(q+.06,ting(98,1.),.16,.2); X.add(te('20d')+.02,munch_(2),.40,.1); X.add(te('20d')+.05,rec('essen_429111',.1,.7,1.2,lo=300,pk=.5,r=.1),.24,.1)
q=S('21'); [laden_(q+z,g_,p_,m_) for z,g_,p_,m_ in ((.05,.56,-.4,91),(.35,.52,-.3,95),(.67,.56,.4,96),(.97,.58,.4,100))]; X.add(q+1.0,poof(.4),.24); X.add(q+1.02,rec('jubel_403057',.4,1.9,1.02,lo=250,pk=.5,r=.4),.30); D.add(q+1.1,loop('jubel_397434',S('22')-q-1.15,3.,9.,1.,lo=300,hi=5200,pk=.5),.17)
q=S('21.5'); [hups(q+.523*k,.16,(-.4,.4)[k%2]) for k in range(1,6)]; [D.add(q+.1+.3*k,ting((93,96,100,103,98)[k%5],.8),.10,(-.4,.4)[k%2]) for k in range(8)]
# 22-24: aber dann erinnern sich ja alle an ALLES
q=S('22'); X.add(q-.06,rec('kratzer_337736',0.,.5,1.2,lo=250,pk=.6,r=.1),.40); stapf(q+.08,.44,-.4,.8); stapf(q+.24,.48,-.3,.8); X.add(q+.26,thud(.3,60),.40,-.3); X.add(q+.20,zettel_(.26),.18); z=wd('22',4)-.04; X.add(z,rec('kasse_351304',.45,1.6,1.,lo=300,pk=.6,r=.4),.34,.1); D.add(z+.1,ting(96,.9),.12)
q=S('23'); X.add(q+.04,whoosh(.22,True,300,2800),.18,.4); stapf(q+.10,.36,.4,1.1); stapf(q+.24,.36,.3,1.1); X.add(q+.20,zettel_(.26),.18,.3); [X.add(q+.9+.17*k,kreide(.10),.15,.3) for k in range(4)]; z=te('23')-.55; X.add(z,stempel(),.30,.2); X.add(te('23')+.10,gulp(),.24,-.3)
X.add(S('24')-.02,tick(1400),.16); X.add(S('24')+.02,thud(.4,54),.18)
q=S('end'); X.add(q-.06,whoosh(.36,True,240,3600),.34); z=q+.02; i=0
while z<END-.25: stapf(z,.30,(-.5,.5,-.2,.3)[i%4],1.12); z+=.083+.02*rs.random(); i+=1
X.add(q+.05,rec('jubel_403057',.4,1.9,1.08,lo=300,pk=.5,r=.4),.18); D.add(q+.1,loop('lachen_403058',END-q-.25,.4,5.6,1.05,lo=300,hi=6000,pk=.5),.13); X.add(q+.7,honk(500,.16),.12,-.5); X.add(q+1.25,honk(640,.14),.10,.5); fwk(q+1.0,.12,.4,50); fwk(q+2.0,.12,-.4,46); [X.add(q+.2+.21*k,flapp(.08),.08,.3) for k in range(9)]
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
