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
def klein(q,g=.24,pan=0,k=1.): X.add(q,step(168*k),g,pan); X.add(q+.02,pfote(190*k),g*.45,pan)                                                     # kleine Schuhe
def nass(q,g=.24,pan=0,k=1.): X.add(q,rec('platsch_402402',0.,.24,1.35*k,lo=300,hi=6500,pk=.6,r=.12),g*.62,pan); X.add(q,step(120*k),g*.55,pan)       # Schritt im Regen
def schlurf(q,g=.2,pan=0,k=1.): X.add(q,rec('schnee_420552',.3,.62,1.5*k,lo=500,hi=4500,pk=.5,r=.12),g*.55,pan); X.add(q+.03,pfote(96*k),g,pan)      # Hausschuhe
def gluck(q,g=.14,pan=0,m=(84,88,91,96)): [D.add(q+.055*k,ting(z,1.1),g,pan+(-.2,.2)[k%2]) for k,z in enumerate(m)]
def grillen(a,b,g=.05): amb('grille_429181',a,b,g,.4,lo=2000); amb('grille_429181',a,b,g*.6,-.45,lo=2400,k=1.1,von=2.)
def schild(q,g=.34,m=81): X.add(q-.02,tick(1100),g); X.add(q,karton(.12),g*.7); D.add(q+.02,ting(m,1.1),g*.42)                                         # Zahl klappt um
def regen(a,b,g=.13,hi=7000,k=1.): amb('regen_387225',a,b,g,-.25,lo=250,hi=hi,k=k,von=1.); amb('regen_387225',a,b,g*.7,.35,lo=400,hi=hi,k=k*1.07,von=6.)
def schirmr(a,b,g=.045): amb('regen_387225',a,b,g,0,lo=900,hi=3200,k=.72,von=3.); [X.add(z,tropf(620+170*(k%3)),g*.55,(-.3,.2,.4)[k%3]) for k,z in enumerate(np.arange(a+.1,b-.1,.23))]        # Regen auf dem Schirm
def druecken(q,g=.2,pan=0): X.add(q-.14,whoosh(.2,True,350,3000),g*.6,pan); X.add(q,tuch(.28),g*1.1,pan); X.add(q+.02,thud(.14,120),g*1.2,pan); X.add(q+.12,tuch(.35),g*.6,pan)              # Umarmung
SKALA=(72,74,76,77,79,81,83,84,86,88,91)
# --- Umgebung ---
for a_,b_ in ((0.,S('3')),(S('4'),S('4.4')),(S('4b'),S('6')),(S('8'),S('9.3')),(S('16b'),END)): amb('voegel_398736',a_,b_,.050,-.3,lo=1500,von=1.); amb('wind_407010',a_,b_,.012,.3,lo=250,hi=1600)
amb('voegel_398736',S('6'),S('8'),.016,-.2,lo=1300,hi=3400,von=5.); amb('wind_400992',S('3'),S('4'),.010,0,lo=120,hi=600); grillen(S('4.6'),S('4b'),.055); amb('wind_400992',S('4.4'),S('4b'),.022,0,lo=100,hi=700)
amb('wind_407010',S('9.3'),S('9.7')+.7,.050,.2,lo=180,hi=1700); regen(S('9.7')+.62,S('10b'),.105); regen(S('10b'),S('14.4'),.095); regen(S('14.4'),S('15'),.040,1100,.9); regen(S('15'),S('16b')+.05,.090); schirmr(S('11b.6')+.5,S('14.4')); schirmr(S('15'),S('16b')-.05)
# --- Uebergaenge ---
no=('1','1b','3','3.11','4.4','4.6','4bz','5b','5c','5d','5z','6','7','7b','7c','8.7','9','10','10.4','10.8','10b','10c','11','11b','11b.6','11z','12','12b','12c','12z','13','14','14.4','14.8','14z','14y','15','15z','16','16b.5','16z')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
def takt9(a,b,f,**o): n=int(a*9/np.pi)+1; [f(z,**o) for z in np.arange(n,int(b*9/np.pi)+1)*np.pi/9 if a+.03<z<b-.02]                                    # Schritte wie im Bild (alle .349 s)
# 1: er marschiert los
X.add(.05,pop(300,860,.10),.34); takt9(.05,S('1b'),klein,g=.27); [X.add(z,metall(1500,.10),.035,.2) for z in np.arange(.2,S('1b'),.349)]; X.add(.50,rec('schnief_157163',0.,.42,1.35,lo=350,pk=.5,r=.12),.12); D.add(wd('1',4)+.02,ting(79,1.),.12)
schild(S('1.6')+.34,.42,86); X.add(S('1.6')+.34,boing(),.07)
# 1b: genau am Bordstein
q=S('1b'); a_=wd('1b',1)-.03; X.add(a_,quietsch(.16,720),.16); X.add(a_+.03,bump(),.26); [X.add(a_+.08+.14*k,whoosh(.13,k%2==0,500,3600),.11,(-.3,.3)[k%2]) for k in range(4)]; [X.add(a_+.66+.48*k,tick((900,760)[k%2]),.13,(-.4,.4)[k%2]) for k in range(2)]
X.add(q+1.62,tuch(.2),.13); X.add(q+1.80,thud(.14,120),.30); X.add(q+1.82,klapper(.05),.06); X.add(q+.55,gleit(1.7),.035,.4); [X.add(q+.7+.42*k,tropf(420+40*(k%2)),.05,.4-.1*k) for k in range(4)]
# 2: elf Schritte bis zum Briefkasten
q=S('2'); a_=wd('2',2)-.05; b_=wd('2',8)+.05
for k,m_ in enumerate(SKALA): z=a_+(b_-a_)*k/10; X.add(z-.02,pop(400+45*k,820+70*k,.06),.10+.003*k,-.3+.05*k); D.add(z,ting(m_,.9 if k<10 else 1.8),.12 if k<10 else .24,-.3+.05*k)
X.add(b_+.02,rec('schnief_157163',0.,.42,1.35,lo=350,pk=.5,r=.12),.12,.1)
# 3: Rucksack
q=S('3'); X.add(q+.08,rec('riss_10394',.62,1.12,1.5,lo=700,pk=.5,r=.1),.13); X.add(q+.35,tuch(.3),.12); w_=(wd('3',5)-.11,wd('3',6)-.07,wd('3',10)-.15); [X.add(z-.03,pop(380,1000,.08),.28,-.2) for z in w_]; [X.add(z+.34,tuch(.14),.10,-.1) for z in w_[:2]]
X.add(w_[0]+.04,metall(2100,.4),.13,-.2); D.add(w_[0]+.04,ting(91,1.),.12,-.2); X.add(w_[1]+.04,quietsch(.10,1250),.10,-.2); D.add(w_[1]+.04,ting(84,.8),.10,-.2); X.add(w_[2]+.04,tick(1700),.24,-.2); D.add(w_[2]+.04,ting(79,.8),.10,-.2)
q=S('3.11'); amb('regen_387225',q,S('4'),.045,0,lo=2200,hi=6500,k=1.3,von=2.); X.add(q-.05,whoosh(.2,True,400,3600),.12); [X.add(q+z,tick(520),.26,-.2) for z in (.21,.63,1.05,1.47)]; X.add(q+1.10,runter(.32,420,190),.10)
# 4: Brokkoli
q=S('4'); X.add(q,rec('kindschrei_222583',.1,.95,1.12,lo=300,hi=6000,pk=.5,r=.2),.13); takt9(q,S('4.4'),klein,g=.28,k=1.05)
q=S('4.4'); X.add(q-.30,rever(.32),.16); D.add(q+.02,mon(38,1.6),.30); X.add(q+.02,impact(.9,44,.10),.30); z=wd('4',6)-.02; D.add(z,mon(36,1.6),.26); X.add(z,impact(.8,40,.10),.28); X.add(q+.05,riser_(.9,120,300),.06)
# der Mond laeuft mit
q=S('4.6'); X.add(q-.08,whoosh(.25,True,250,2200),.13); [klein(q+z,.25,.2-.3*k/3) for k,z in enumerate((.20,.53,.86))]; X.add(q+.97,quietsch(.12,800),.10); [klein(q+1.36+.115*k,.24,0,1.1) for k in range(6)]; X.add(q+1.97,quietsch(.12,760),.10); [klein(q+2.37+.112*k,.24,-.1-.05*k,1.1) for k in range(7)]
for z,d_ in ((.28,.95),(1.63,.60),(2.63,.50)): D.add(q+z,glow(d_,79),.13,.35); X.add(q+z,gleit(d_),.03,.4)
D.add(q+1.24,ting(91,.8),.10,.4); D.add(q+2.24,ting(93,.8),.10,.4); X.add(q+1.30,rec('gasp_414213',0.,.5,1.45,lo=300,pk=.5,r=.12),.12,-.1)
# 4b: vergessen
q=S('4b'); a_=wd('4b',4)-.20; [D.add(q+.12+.30*k,ting((76,79,77,74)[k],.6),.06) for k in range(4)]; X.add(a_-.10,pop(300,1100,.10),.34,-.3); D.add(a_-.08,ting(88,1.),.18,-.3); X.add(a_,hoch(.22,300,800),.12); X.add(a_+.30,bump(),.24); X.add(a_+.31,klapper(.05),.06)
[klein(S('4b.5')+.05+.24*k,.27,0,1.05) for k in range(5)]
q=S('4bz'); X.add(q+.12,rec('tuer_104098',0.,.5,1.05,lo=80,pk=.8,r=.15) if 0 else shut(),.52); X.add(q+.12,thud(.22,86),.44); X.add(q+.13,klapper(.04),.05); X.add(q+.44,creak(.16),.18); X.add(q+.54,thud(.14,110),.24); [klein(q+.60+.24*k,.27,0,1.05) for k in range(3)]
# 5: Mama kommt raus
q=S('5'); X.add(q+.02,creak(.22),.09,-.3); [schlurf(q+.12+.43*k,.26,-.2+.05*k) for k in range(4)]; q=S('5.7'); [schlurf(q+.10+.43*k,.28,-.3+.05*k) for k in range(4)]; D.add(wd('5',11)+.05,ting(84,1.4),.10); X.add(q+1.95,tuch(.3),.12,-.2)
X.add(S('5b')+.05,tuch(.3),.14,-.2); D.add(wd('5b',4),ting(79,1.4),.07); D.add(S('5c')+.55,ting(88,1.2),.10); D.add(S('5d')+.02,glow(.9,81),.09)
q=S('5z'); X.add(q-.02,hoch(.2,320,760),.10,.2); druecken(q+.24,.24); gluck(q+.30,.13)
# 6: vom Kuechenfenster aus
q=S('6'); X.add(q-.05,whoosh(.3,True,300,2600),.10); [X.add(q+.15+.5*k,tick((760,640)[k%2]),.09,.4) for k in range(4)]; X.add(q+.30,rec('tasse_365519',.36,.80,1.1,lo=600,pk=.6,r=.2),.13,-.4); X.add(q+.6,whoosh(1.2,True,200,1400),.05); D.add(wd('6',6)+.05,ting(76,1.4),.07)
# 7: lass ihn doch
q=S('7'); X.add(q+.02,whoosh(.2,True,400,3000),.09); X.add(q+.62,hoch(.30,330,640),.10,.3); X.add(q+.95,runter(.34,640,300),.10,.3); X.add(q+.62,rec('seufz_'+SEU_,0.,.9,1.25,lo=180,pk=.5,r=.25),.08,.3)
q=S('7b'); [X.add(q+.15+.9*k,tuch(.12),.08,.3) for k in range(2)]; q=S('7c'); [schlurf(q+z,.26,-.1-.15*k) for k,z in enumerate((1.05,1.48,1.90))]; D.add(wd('7c',4)+.1,ting(76,1.2),.08)
# 8: Abo-Knopf, die Fahne springt hoch
q=S('8'); p_=wd('8',2)+.07; X.add(q-.05,whoosh(.22,True,400,3200),.12); X.add(p_-.38,hoch(.34,260,760),.17); X.add(p_,tick(1500),.50); X.add(p_+.01,bump(),.36); X.add(p_,thud(.10,140),.36); [D.add(p_+.10+.07*k,ting((79,84,88,91,96)[k],1.1),.20,(-.3,.3)[k%2]) for k in range(5)]
X.add(p_+.12,quietsch(.10,900),.10,.4); X.add(p_+.20,tick(880),.24,.4); X.add(p_+.34,hoch(.14,300,560),.09); X.add(p_+.66,bump(),.22); takt9(p_+.92,S('8.7'),klein,g=.24)
q=S('8.7'); [(X.add(q+z,pop(300+70*k,760+140*k,.09),.26,(-.4,0,.4)[k]),X.add(q+z,rec('stroh_319206',1.0,1.45,1.2,lo=500,pk=.5,r=.15),.12,(-.4,0,.4)[k])) for k,z in enumerate((.04,.18,.32))]; X.add(q+.50,rec('kicher_351170',0.,.6,1.1,lo=350,pk=.5,r=.2),.08,.1); takt9(q,S('9')-.1,klein,g=.22)
# 9: Donnerstag
q=S('9'); D.add(q+.02,ting(69,1.8),.11); X.add(q-.12,whoosh(.3,False,250,2000),.10); [X.add(q+.25+.52*k,tuch(.10),.06) for k in range(2)]
q=S('9.3'); X.add(q-.13,whoosh(.3,True,260,2600),.12); X.add(q+.05,vorbei(1.1,70,1.),.10,.5); X.add(q+.50,tuch(.16),.10,-.2); X.add(wd('9',6)+.05,runter(.34,360,150),.15); [X.add(q+.62+.22*k,tick(980),.08,-.2) for k in range(3)]
q=S('9.7'); a_=wd('9',11)-.07; X.add(a_-.30,runter(.28,1500,520),.12); X.add(a_,tropf(760),.62); X.add(a_+.01,rec('platsch_402402',0.,.3,1.5,lo=400,pk=.6,r=.12),.22); X.add(a_+.05,rec('gasp_414213',0.,.5,1.45,lo=300,pk=.5,r=.12),.12); X.add(a_+.55,rec('donner_399327',3.,8.,.9,lo=40,hi=900,pk=.7,r=1.6),.17,.3)
# 10: er kommt nicht rein
q=S('10'); [X.add(q+.1+.19*k,tropf(560+130*(k%3)),.05,(-.4,.3,0)[k%3]) for k in range(4)]
for n_,m_ in (('10.4',74),('10.8',69)): z=S(n_); X.add(z,tick(700),.20); D.add(z+.02,ting(m_,1.4),.15); D.add(z+.03,rec('uhrgong_388314',3.13,4.6,1.12,lo=200,pk=.5,r=.7),.07)
X.add(S('10.8')+.45,quietsch(.09,1300),.08,-.3); X.add(S('10.8')+.6,klapper(.55),.045); X.add(S('10.8')+.95,rec('donner_399327',12.,16.5,.85,lo=40,hi=700,pk=.7,r=1.6),.12,-.3)
q=S('10b'); X.add(q-.05,whoosh(.2,True,350,3000),.12); X.add(q+.02,creak(.2),.12,-.2); q=S('10c'); X.add(q+.02,klapper(.5),.05); X.add(q+1.6,rec('schnief_157163',0.,.42,1.3,lo=350,pk=.5,r=.12),.10); X.add(q+2.0,klapper(.6),.045)
# 11: Milo versteht
q=S('11'); a_=wd('11',3)-.05; X.add(q-.05,whoosh(.25,False,250,2000),.09); X.add(a_,rec('gasp_414213',0.,.6,1.12,lo=250,pk=.5,r=.2),.15); D.add(a_+.05,ting(84,1.8),.15); D.add(a_+.55,shimmer(1.2,81),.10); [X.add(q+.12+.40*k,heart(),.16) for k in range(5)]
q=S('11b'); [ (X.add(q+.62*k-.10,rever(.14),.12), X.add(q+.62*k,tick((880,780,660)[k]),.20), D.add(q+.62*k+.02,ting((79,76,72)[k],1.2),.12)) for k in range(3)]; amb('voegel_398736',q,q+.62,.045,-.3,lo=1500,von=1.); grillen(q+1.24,S('11b.6'),.045)
q=S('11b.6'); X.add(q+.12,tuch(.2),.10); X.add(q+.30,schirm(),.50,-.2); X.add(q+.33,thud(.10,150),.20,-.2); [nass(q+.80+.35*k,.26,-.1) for k in range(3)]
q=S('11z'); [nass(q+.08+.182*k,.24,-.35+.05*k,1.+.03*(k%2)) for k in range(11)]; [D.add(q+.08+.182*k,ting(SKALA[k],.8),.055,-.3+.05*k) for k in range(11)]
# 12: Da bist du
q=S('12'); X.add(q+.02,tuch(.3),.14,-.2); X.add(q+.08,thud(.12,110),.18,-.2); D.add(wd('12',2)+.1,glow(1.2,76),.08); D.add(S('12b')+.62,ting(88,1.2),.12); X.add(S('12b')+.66,rec('schnief_157163',0.,.42,1.3,lo=350,pk=.5,r=.12),.09); D.add(S('12c')+.02,glow(.9,81),.10); q=S('12z'); X.add(q-.02,hoch(.2,320,760),.10,.2); druecken(q+.24,.26); gluck(q+.30,.14)
# 13: schwerer als er aussieht
q=S('13'); X.add(q+.05,tuch(.25),.14); X.add(q+.12,hoch(.34,190,420),.12); [X.add(q+.45+.185*k,creak(.12),.09+.012*k,(-.1,.1)[k%2]) for k in range(6)]; [klein(q+.62+.26*k,.20,(-.2,.2)[k%2],.8) for k in range(4)]; X.add(q+1.20,runter(.34,520,150),.17); z=q+1.58; plumps(z,.46); X.add(z,rec('platsch_361030',0.,.5,1.1,lo=200,pk=.7,r=.2),.24); X.add(z+.02,bump(),.24); X.add(z+.16,boing(),.12); X.add(z+.42,rec('kicher_351170',0.,.9,1.25,lo=350,pk=.6,r=.25),.17,.2); X.add(z+.55,rec('kicher_343991',0.,.8,1.1,lo=300,pk=.5,r=.25),.09,-.2) if glob.glob('../snd/raw/kicher_343991.wav') else None
# 14: Mama rennt nach Hause
q=S('14'); [nass(q+.04+.150*k,.30,-.6+.17*k,.92) for k in range(7)]; [X.add(q+.08+.196*k,flapp(.08),.13,-.5+.2*k) for k in range(5)]; X.add(q+.35,rec('kicher_351170',0.,.6,1.3,lo=400,pk=.5,r=.2),.09,.1)
q=S('14.4'); X.add(q-.06,creak(.22),.15,.3); X.add(q+.12,thud(.14,100),.20,.3); [X.add(q+.12+.42*k,tropf(700-60*(k%2)),.13,(-.1,.2)[k%2]) for k in range(3)]; [X.add(q+.25+.5*k,tick((760,640)[k%2]),.10,.4) for k in range(2)]; D.add(wd('14',7)+.05,mon(50,1.4),.10)
q=S('14.8'); X.add(q-.05,whoosh(.4,True,220,2200),.12); X.add(q+.25,whoosh(.9,True,180,1500),.07); D.add(wd('14',11)+.02,ting(77,1.4),.11); X.add(wd('14',11)-.05,rec('papier_426815',.1,.5,1.1,lo=600,pk=.5,r=.15),.10); [X.add(q+.4+.5*k,tropf(640),.08,.1) for k in range(3)]
q=S('14z'); X.add(q+.02,rec('gasp_414213',0.,.6,.95,lo=200,pk=.5,r=.2),.17); X.add(q+.24,whoosh(.25,True,300,1800),.07,-.3); D.add(q+.40,shimmer(1.3,84),.12); D.add(S('14y')+.05,glow(1.,76),.10); X.add(S('14y')-.03,whoosh(.4,True,220,1800),.08)
# 15: elf Schritte
q=S('15')
for k,m_ in enumerate(SKALA): z=q+.08+1.48*k/11; nass(z,.27,-.3+.05*k,.95); X.add(z-.02,pop(400+45*k,820+70*k,.06),.07,-.3+.05*k); D.add(z,ting(m_,.9 if k<10 else 1.9),.13 if k<10 else .26,-.3+.05*k)
q=S('15z'); nass(q+.10,.20,0,.9); X.add(q+.38,tuch(.35),.17); druecken(q+.66,.22); gluck(q+.72,.12,0,(79,84,88,91)); X.add(q+.75,rec('kicher_351170',0.,.8,1.2,lo=350,pk=.5,r=.25),.09,.2)
z=wd('16',6)-.05; schild(z,.44,88); gluck(z+.16,.15)
# 16b: Nummer 414
q=S('16b'); D.add(q+.02,shimmer(.9,88),.07); schild(wd('16b',2),.42,86); z=wd('16b',4)-.10; X.add(z-.24,whoosh(.34,True,300,3800),.20); X.add(z+.06,thud(.18,92),.34); X.add(z+.08,boing(),.13); X.add(z+.10,rec('schnief_157163',0.,.42,.85,lo=200,pk=.5,r=.12),.12)
q=S('16b.5'); X.add(q-.03,rec('papier_426815',.1,.5,1.,lo=500,pk=.6,r=.15),.18,-.3); [X.add(q+.25+.26*k,flapp(.05),.10,-.3) for k in range(5)]; z=wd('16b',9)-.02; X.add(z,rec('kasse_351304',.45,1.4,1.,lo=300,pk=.6,r=.35),.20); X.add(z+.30,runter(.4,360,130),.12)
q=S('16z'); [klein(q+.08+.30*k,.24,-.5+.12*k) for k in range(4)]; X.add(q+1.22,rec('klatsch_x',0.,.1) if 0 else patsch(),.13,-.1); X.add(q+1.24,tuch(.2),.12); [D.add(q+2.05+.24*k,ting((79,84,79)[k],.8),.09,-.2) for k in range(3)]; gluck(q+2.38,.16,0,(79,84,88,91,96)); X.add(q+2.5,rec('schnief_157163',0.,.42,.85,lo=200,pk=.5,r=.12),.08); X.add(q+.3,gleit(3.4),.03,0); [X.add(q+.6+.55*k,quietsch(.06,1500),.035,-.4+.16*k) for k in range(6)]
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
