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
# ---------- Klaenge fuer diesen Short: der Zug ----------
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
def fahrt(a,b,g,pan=0,k=1.,hi=None,pts=None,klack=1.):                                                                                  # der Zug faehrt: Rollen, Radstoesse, Tiefe
    d=b-a; x=loop('zug_402074',d,0.,None,k,45,hi,.5,.30)+.55*klack*loop('zug_423356',d,0.,None,k*1.05,180,hi,.5,.02)+.5*loop('zug_419932',d,12.,17.5,k,30,220,.5,.4); X.add(a,huell(x,pts) if pts else x,g,pan)
def pfeife(q,g=.2,pan=0,k=1.048,d=.62): X.add(q,rec('zug_407394',4.74,4.74+d*k,k,lo=350,pk=.6,r=.10),g,pan); D.add(q,rec('zug_407394',4.74,4.74+d*k,k,lo=350,pk=.6,r=.10),g*.55,pan)
def wecker(q,d,g=.16,pan=0): [X.add(q+.052*i,metall((2350,2600)[i%2],.12),g*(1 if i*.052<d*.7 else .6),pan) for i in range(int(d/.052))]; X.add(q,klapper(d),g*.5,pan)
def quak(q,g=.2,pan=0,k=1.): X.add(q,rec('ente_365517',0.,.45,k,lo=250,pk=.6,r=.1) if ENTE else ente_(),g,pan)
ENTE=0
# --- Umgebung ---
for a_,b_ in ((S('1.7'),S('2')),(S('2.5'),S('2.13')),(S('2.13')+1.2,S('3.6')),(S('5'),S('5.5')),(S('6.8'),S('7z')+.3),(S('10'),S('11b')),(S('12z'),S('13b')),(S('16'),S('17')),(S('17z'),END)): amb('voegel_398736',a_,b_,.050,-.3,lo=1500,von=1.); amb('wind_407010',a_,b_,.012,.3,lo=250,hi=1600)
for a_,b_ in ((S('3.6'),S('3.13')),(S('4b')+.3,S('5'))): grillen(a_,b_,.055); amb('wind_400992',a_,b_,.022,0,lo=100,hi=700)
grillen(S('13b'),S('16'),.040); amb('wind_400992',S('13b'),S('16'),.016,0,lo=100,hi=700)
amb('kneipe_340928',S('9.6'),S('10')-.05,.010,0,lo=150,hi=900,k=.9); [X.add(z,clock(),.060,-.5) for z in np.arange(S('9.6')+.25,S('10')-.1,.5)]                              # Bahnhofsuhr im Buero
# --- Uebergaenge ---
no=('1','1.7','2','2.13','4','4.1','4.2','4.3','4b','5.5','5b','5b.4','5b.9','6','6.10','6.12','7z','8','9b.3','9c','10','10.4','10.8','10z','11.4','11b','11b.1','11b.2','12a','12b','12c','12d','12','12.3','12z','13','13.5','13b','13b.5','13b.9','14a','14.6','15','15b.4','15b.5','15b.9','15b.10','15b.14','15c','15c.1','16b','17.6','17z')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
VIER=(79,83,86,91)                                                                                                                       # eins, zwei, drei, vier: g h d g
# 1: der Zug faehrt schon, die Haende
q=S('1.7'); fahrt(0.,q+2.2,.26,pts=[(0,1),(q-.02,1),(q+.25,.55),(q+1.1,.20),(q+2.2,0)]); A.add(0.,loop('wind_407010',q+.5,0.,None,1.2,500,6000,.5,.3),.10,.3); pfeife(.02,.10,.35,1.048,.5)
X.add(q-.10,whoosh(.5,False,300,5200),.26,.3); X.add(q+.02,vorbei(1.0,70,1.),.16,.5); schild(q+.06,.40,91); X.add(q+.55,runter(.42,500,240),.09,-.2); X.add(q+.95,tuch(.2),.12,-.2); D.add(q+.95,ting(74,1.2),.07)
# 2: Mama faehrt
q=S('2'); fahrt(q-.05,S('2.5')+.12,.17); a_=wd('2',2)+.02; X.add(a_-.05,tick(520),.20,.2); X.add(a_-.03,quietsch(.10,520),.08,.2); pfeife(a_+.02,.22,.2,1.048,.62); X.add(a_+.03,rec('zug_398077',.95,1.95,1.,lo=900,pk=.6,r=.3),.09,.3)
q=S('2.5'); [X.add(q+.16*k,tick((1500,1250)[k%2]),.085,-.4+.05*k) for k in range(12)]; D.add(q+.40,ting(79,.7),.10,-.3); D.add(q+.87,ting(83,.7),.10,-.1); z=wd('2',9); X.add(z,runter(.30,420,190),.15,.1); X.add(z+.02,bump(),.16); D.add(q+1.42,ting(86,.7),.07,.3); D.add(q+1.75,ting(88,.7),.06,.4)
q=S('2.13'); fahrt(q-.08,q+2.0,.30,pts=[(0,.35),(.18,1),(1.15,1),(1.32,.35),(2.08,0)]); A.add(q-.05,loop('wind_407010',1.5,3.,None,1.25,400,5500,.5,.3),.15,-.2); X.add(q+1.12,whoosh(.5,False,260,4800),.28,.4); X.add(q+1.25,tuch(.22),.14,-.2); X.add(q+1.38,tuch(.14),.10,.1); quak(q+1.72,.13,.4)
# 3: 5 Uhr 14
q=S('3'); [X.add(z,clock(),.17) for z in np.arange(q+.06,wd('3',5)-.12,.30)]; wecker(wd('3',5)-.05,.42,.17); D.add(wd('3',5)-.02,ting(91,.8),.10)
q=S('3.6'); X.add(q+.10,rec('schnee_420552',.3,.62,1.2,lo=300,hi=4500,pk=.5,r=.12),.12,.1); X.add(q+.55,rec('schnee_420552',.7,1.0,1.2,lo=300,hi=4500,pk=.5,r=.12),.10,.1); D.add(wd('3',12),glow(1.1,74),.06); X.add(q+.9,rec('zug_434714',8.5,10.2,1.,lo=80,hi=1200,pk=.5,r=.5),.05,-.5)
q=S('3.13'); [X.add(q+.12+.20*k,tuch(.12),.12) for k in range(4)]; z=wd('3',15)-.02; X.add(z,quietsch(.12,760),.13); X.add(z+.05,tick(880),.16); D.add(z+.10,ting(91,1.2),.13); [X.add(q+.25+.63*k,flapp(.05),.09,-.25) for k in range(4)]
# 4: eins, zwei, drei, vier
q=S('4'); fahrt(q-.10,S('4b')+.5,.34,pts=[(0,.45),(.25,1),(1.05,1),(1.6,.55),(2.75,0)]); A.add(q-.05,loop('wind_407010',1.9,1.,None,1.25,450,6000,.5,.3),.13,.2); pfeife(q+.02,.13,-.2,1.048,.40)
for k,(i,o) in enumerate(((0,.30),(1,.26),(2,.26),(3,.32))): z=wd('4',i); D.add(z,ting(VIER[k],1.0),.20); X.add(z-.03,pop(360+90*k,760+150*k,.07),.17)
D.add(S('4.2')+.05,shimmer(.8,91),.07); X.add(S('4.3')+.02,whoosh(.7,False,260,5200),.24,.4)
q=S('4b'); X.add(q-.05,poof(.6),.22,.1); X.add(q+.10,rec('husten_399627',0.,.35,1.3,lo=250,pk=.5,r=.1) if os.path.exists('../snd/raw/husten_399627.wav') else poof(.2),.07,.3); X.add(q+.45,tuch(.2),.10,-.2); X.add(q+1.15,grille(.5),.09,-.5)
# 5: Schilder
q=S('5'); [X.add(q+.05+.349*k,filt(tuch(.22),'high',900),.34,.1) for k in range(3)]; X.add(q+.62,rec('eisglas_380273',0.,.25,.8,lo=500,pk=.4,r=.1),.05,-.4); quak(q+.86,.09,.4)
q=S('5.5'); fahrt(q-.04,S('5b')+.05,.12); X.add(q,whoosh(.45,True,300,3600),.10,-.3); z=q+.62+.15; X.add(z,boing(),.13,.2); D.add(z,ting(77,.9),.13,.2); X.add(z+.32,hoch(.30,280,470),.09,.1)
q=S('5b'); fahrt(q-.05,S('5b.9')+1.05,.10); X.add(q-.02,whoosh(.4,True,300,3800),.13,-.4); schild(wd('5b',1)-.05,.34,83); D.add(wd('5b',3),ting(95,.8),.12,-.3); X.add(wd('5b',3),tick(2300),.12,-.3)
q=S('5b.4'); X.add(q-.06,whoosh(.4,True,300,3800),.13,-.4); schild(wd('5b',4),.34,86); quak(wd('5b',7)+.10,.22,0); quak(wd('5b',7)+.42,.14,0,1.08)
q=S('5b.9'); X.add(q-.06,whoosh(.45,True,250,2600),.10,-.4); D.add(wd('5b',10),ting(79,1.6),.13); fahrt(q+.95,S('6'),.07,hi=900); D.add(q+1.04,shimmer(.9,86),.06); X.add(q+1.30,tropf(760),.07,-.2); X.add(q+1.36,rec('schnief_157163',0.,.42,1.4,lo=350,pk=.5,r=.12),.09,.1)
# 6: Mama wirft Sachen aus dem Fenster
q=S('6'); fahrt(q-.05,S('6.8')+.1,.13); a_=wd('6',2); X.add(a_-.22,whoosh(.26,True,350,3200),.16,.1); [X.add(a_+.05*k,flapp(.05),.13,(-.3,.3)[k%2]) for k in range(7)]; X.add(a_+.05,hoch(.4,360,900),.10,.2)
q=S('6.8'); [(X.add(q+.02+.075*k,step(300+40*(k%3)),.20,(-.4,.1,.4)[k%3]),X.add(q+.02+.075*k,tick(700+90*(k%4)),.10,(-.4,.1,.4)[k%3])) for k in range(8)]; X.add(q+.30,munch_(2),.12,.3)
q=S('6.10'); X.add(q-.02,flapp(.18),.16,.3); X.add(q+.20,patsch(),.30); X.add(q+.21,karton(.12),.26); X.add(q+.62,quietsch(.28,520),.09); D.add(q+.24,ting(74,.6),.10)
q=S('6.12'); a_=wd('6',14)-.03; X.add(q+.02,runter(a_-q-.02,1250,260),.17,.1); X.add(q+.05,whoosh(a_-q,True,300,2600),.12,.1); plumps(a_,.46); X.add(a_+.01,metall(620,.5),.20); X.add(a_+.03,rec('klirr_416288',0.,.35,1.,lo=900,pk=.5,r=.15),.09); X.add(a_+.30,metall(1400,.12),.05); X.add(a_+.75,tick(1150),.34); D.add(a_+.77,glow(.9,79),.15); D.add(a_+.78,ting(91,1.2),.13)
# 7: die anderen lachen
q=S('7'); X.add(wd('7',2)-.05,rec('lachen_416703',.2,1.6,1.1,lo=300,pk=.5,r=.3),.09,-.4); X.add(te('7')-.30,rec('kicher_343991',0.,.9,1.1,lo=300,pk=.5,r=.3),.10,.4); X.add(te('7')-.25,rec('lachen_434108',0.,1.0,1.05,lo=300,pk=.5,r=.3),.09,0)
q=S('7z'); X.add(q-.02,whoosh(.25,False,250,2000),.08); D.add(q+.05,glow(.8,72),.07); X.add(q+.36,rec('seufz_324895',0.,.9,1.35,lo=200,pk=.5,r=.25),.08,.1); quak(q+.60,.08,.2,.9)
# 8: vier Sekunden zum Abonnieren
q=S('8'); fahrt(q+.10,S('9')+.05,.24,pts=[(0,.10),(.55,.9),(1.5,.95),(2.15,.75),(2.75,.55)]); a_=wd('8',5)+.05; T0=wd('8',1)-.05
[(X.add(T0+(a_-T0)/4*k,tick(1300+130*k),.36),D.add(T0+(a_-T0)/4*k,ting((79,81,83,86)[k],.6),.20)) for k in range(4)]; X.add(a_-.34,hoch(.32,300,820),.16,.1)
X.add(a_,tick(1500),.40); X.add(a_+.01,bump(),.32); X.add(a_,thud(.10,140),.32); quak(a_+.05,.22); [D.add(a_+.08+.07*k,ting((79,83,86,91,95)[k],1.1),.20,(-.3,.3)[k%2]) for k in range(5)]; pfeife(a_+.55,.15,.3,1.048,.5); jubel(a_+.12,10,.35,.05)
# 9: bei der Bahn
q=S('9'); [klein(q+.08+.349*k,.26,-.1,.95) for k in range(2)]; [X.add(q+.06+.175*k,pfote(330),.15,.3) for k in range(4)]
q=S('9.6'); X.add(q-.04,rec('tuer_264154',0.,.6,1.,lo=80,pk=.6,r=.2),.13,-.3); [klein(q+.12+.349*k,.18,-.2,.95) for k in range(2)]; D.add(wd('9',6)+.35,ting(98,1.4),.11,.3); X.add(wd('9',6)+.35,metall(2350,.4),.09,.3)
q=S('9b'); X.add(q+.05,tuch(.2),.10); X.add(q+.12,thud(.12,105),.13); q=S('9b.3'); X.add(q+.02,whoosh(.22,True,300,2400),.13,.2); X.add(wd('9b',6)-.02,thud(.14,96),.20); X.add(wd('9b',6)-.02,klapper(.05),.05)
q=S('9c'); X.add(q-.02,pop(260,760,.12),.30,-.1); X.add(q+.20,brettk(.0) if 0 else step(170),.18,-.2); X.add(q+.24,step(160),.16,.1); quak(wd('9c',3)+.62,.15,.4)
for k,(i,o) in enumerate(((1,.0),(3,.0),(6,.0))): z=wd('9d',i)-.02; X.add(z-.02,pop(300+90*k,840+150*k,.09),.34,(-.35,0,.35)[k]); D.add(z+.03,ting(VIER[k],1.3),.22,(-.35,0,.35)[k])
z=wd('9d',1); X.add(z+.12,step(150),.24,-.3); X.add(z+.14,klapper(.05),.05,-.3); wecker(wd('9d',3)+.04,.40,.13); z=wd('9d',6); X.add(z+.12,bump(),.18,.3); X.add(z+.14,wackel(.5),.05,.3); X.add(z+.55,hoch(.35,300,520),.08)
# 10: Milo baut
q=S('10'); [(X.add(q+.02+.449*k,creak(.30),.15,-.1),X.add(q+.02+.449*k,rec('schnee_420552',.3,.75,.85,lo=200,hi=4500,pk=.5,r=.15),.18,0)) for k in range(3)]; X.add(q+.35,rec('kicher_351170',0.,.7,.8,lo=200,pk=.5,r=.25),.09,-.4)
q=S('10.4'); wecker(q,.74,.15); [klein(q+.05+.20*k,.24,0,1.) for k in range(4)]
q=S('10.8'); a_=wd('10',11)-.07; X.add(a_,rec('platsch_361030',0.,.5,1.2,lo=250,pk=.7,r=.2),.34); X.add(a_+.01,patsch(),.24); X.add(a_+.03,poof(.2),.12); [X.add(a_+.22+.13*k,tropf(560+90*(k%3)),.10,(-.3,.2,.4)[k%3]) for k in range(4)]
q=S('10z'); [(X.add(q+.04+.242*k,rec('platsch_402402',0.,.20,1.8,lo=500,hi=7000,pk=.6,r=.1),.15,-.4+.16*k),X.add(q+.04+.242*k,quietsch(.05,900),.06,-.4+.16*k)) for k in range(5)]; quak(q+.86,.17,.2); X.add(q+.10,filt(tuch(.25),'high',900),.22,.3); X.add(q+.68,filt(tuch(.25),'high',900),.22,.3)
q=S('10b'); X.add(q+.05,tuch(.15),.09); [X.add(q+.25+.3*k,tropf(620),.06,.2) for k in range(2)]
q=S('10b.5'); X.add(q-.05,whoosh(.4,False,260,3800),.18); X.add(q+.05,creak(.35),.12,.1); [X.add(q+.12+.24*k,quietsch(.07,640-60*k),.06,.1) for k in range(4)]; gluck(q+.06,.16); quak(q+1.25,.12,-.4)
# 11: 5 Uhr 14
q=S('11'); stapf(q+.02,.24,-.1); X.add(q+.28,rec('gasp_414213',0.,.5,.95,lo=200,pk=.5,r=.12),.16); D.add(q+.32,ting(86,1.4),.10)
q=S('11.4'); X.add(q+.08,clock(),.18); a_=wd('11',5)-.07; wecker(a_,.62,.18); D.add(a_,ting(91,.9),.11)
q=S('11z'); X.add(q+.42,tuch(.22),.13); X.add(q+.40,whoosh(.22,True,350,3000),.12,-.3); X.add(q+.46,quietsch(.05,1100),.08,.2); X.add(q+.62,rec('zug_188240',.2,1.9,1.133,lo=350,hi=3500,pk=.5,r=.4),.055,-.7); D.add(q+.62,rec('zug_188240',.2,1.9,1.133,lo=350,hi=3500,pk=.5,r=.4),.05,-.7)
# 11b: eins, zwei, drei …
q=S('11b'); fahrt(q-.55,S('12a')+.10,.30,pts=[(0,0),(.55,.30),(.85,.62),(1.15,.85),(1.95,.85)]); A.add(q,loop('wind_407010',1.4,1.,None,1.2,450,6000,.5,.3),.08,.2)
for k in range(3): z=wd('11b',k); D.add(z,ting(VIER[k],1.2),.22); X.add(z-.03,pop(360+90*k,760+150*k,.07),.18)
X.add(S('11b.1')+.02,rec('einatmen_65620',0.,.30,1.25,lo=350,pk=.5,r=.06),.16,.1); z=S('11b.2')+.16; X.add(z,rec('gasp_397317',0.,.5,1.05,lo=300,pk=.5,r=.12),.20); X.add(z+.02,pop(500,1400,.08),.22,.3); D.add(z+.02,ting(93,.8),.14,.3)
# 12a-d: Bremse!
def quiet_(d,g): return fade(rec('zug_417658',1.45,min(2.45,1.45+d*1.0),1.0,lo=700,pk=.6,r=.05),.03,.06)*g
q=S('12a')+.22; fahrt(S('12a')-.02,S('12b')+.1,.26); X.add(q-.10,whoosh(.18,True,400,3800),.20); X.add(q,metall(430,.6),.40); X.add(q,thud(.16,95),.44); X.add(q+.03,klapper(.08),.08)
q=S('12b'); br=S('12d')+.44; d=br-q; sq=loop('zug_417658',d,1.5,2.35,1.0,650,None,.6,.12)+.45*loop('zug_417658',d,11.85,12.5,1.0,1500,None,.6,.12); sq=huell(sq,[(0,0),(.06,1),(d*.55,.95),(d*.85,.60),(d-.02,.30),(d,.0)]); m_=np.interp(np.arange(len(sq))/SR,[0,d*.6,d],[1,1,.86]); sq=np.interp(np.cumsum(m_),np.arange(len(sq)),sq); X.add(q,sq,.27); D.add(q,sq,.08)
fahrt(q,br,.34,hi=1500,pts=[(0,1),(d*.5,.75),(d-.05,.15),(d,0)]); [X.add(q+.05+.11*k,funken(.28),.24-.02*k,(-.3,.3,0)[k%3]) for k in range(6)]; X.add(q,rumms(.5,60),.26)
A.add(S('12c')-.10,loop('wind_407010',1.15,2.,None,1.3,350,5500,.5,.25),.17,0); X.add(S('12c')-.05,whoosh(.6,True,250,4200),.20)
z=br; X.add(z,impact(.8,46,.10),.36); X.add(z,metall(260,.7),.26); X.add(z+.02,klapper(.12),.10); X.add(z+.16,metall(300,.4),.10); X.add(z+.05,huell(rec('zug_388568',.05,3.4,.92,lo=700,pk=.6,r=.8),[(0,1),(.8,.75),(3.2,0)]),.30,.2); X.add(z+.05,rec('zug_398077',.95,2.05,.85,lo=600,pk=.6,r=.5),.14,-.2)
# 12: es gab keine Vier
q=S('12'); [(X.add(q+.02+.10*k,tick(900+120*k),.16),D.add(q+.02+.10*k,ting(VIER[k],.8),.09)) for k in range(3)]
q=S('12.3'); X.add(q+.02,tuch(.2),.08); X.add(q+.25,heart(),.22); X.add(q+.75,heart(),.16); q=S('12z'); quak(q+.62,.10,.1); X.add(q+.15,rec('zug_398077',1.1,2.0,.8,lo=700,pk=.5,r=.6),.05,.4)
# 13: der rote Schuh ist die Vier
q=S('13'); X.add(q-.06,gleit(.3),.10,.3); X.add(q+.02,thud(.10,120),.14,.3); z=q+.62; brettr(q+.36,.14); brettr(z,.40); D.add(z,ting(91,2.2),.30); D.add(z+.02,shimmer(1.6,91),.13); X.add(z+.05,knarr_() if 0 else creak(.22),.07)
q=S('13.5'); [X.add(q+z,tuch(.16),.09,p) for z,p in ((.45,-.2),(1.32,.2),(1.95,0))]; D.add(wd('13',8),ting(83,1.4),.08)
q=S('13b'); D.add(q+.05,glow(1.3,74),.09); D.add(wd('13b',4),ting(86,1.4),.07); D.add(S('13b.5')+.10,ting(79,1.6),.08); D.add(S('13b.9')+.05,shimmer(1.6,86),.10); X.add(S('13b.9')+.2,tuch(.2),.07)
# 14: das lange Schild, die Umarmung
q=S('14a'); X.add(q+.02,rec('papier_426815',.1,.5,1.,lo=500,pk=.6,r=.12),.18); X.add(q+.16,huell(filt(noise(1.62),'band',[900,6500])*(.6+.4*np.abs(np.sin(np.arange(int(1.62*SR))/SR*2*np.pi*7))),[(0,.2),(.7,1),(1.5,.7),(1.62,0)]),.055); X.add(q+.16,hoch(1.5,190,430),.07); X.add(q+1.72,bump(),.24); X.add(q+1.72,karton(.12),.16); X.add(q+1.80,flapp(.10),.12)
z=wd('14',7)-.02; druecken(z,.30); X.add(z+.02,hoch(.26,300,700),.10); X.add(z+.16,rec('kicher_351170',0.,.8,1.15,lo=350,pk=.5,r=.25),.10,-.2); gluck(z+.30,.15); [D.add(z+.55+.36*k,ting((91,95,98,95)[k],1.0),.08,(-.3,.3)[k%2]) for k in range(4)]; X.add(z+1.0,tuch(.3),.09)
# 15: der Chef
q=S('15'); X.add(q-.04,rever(.22),.14); X.add(q+.02,impact(.7,50,.10),.30); X.add(q+.02,mon(38,1.4),.16); [stapf(q+.05+.24*k,.34,.1,.8) for k in range(3)]; [X.add(q+.10+.21*k,karton(.10),.17,.3) for k in range(8)]; X.add(q+.12,klapper(.2),.05)
def aug(q,m): X.add(q+.01,quietsch(.07,m),.09); X.add(q+.10,tick(1500),.13)
aug(S('15b'),760); q=S('15b.4'); X.add(q+.02,creak(.28),.17,-.2); quak(q+.16,.18,.2); D.add(wd('15b',4),ting(VIER[0],1.4),.17)
aug(S('15b.5'),860); q=S('15b.9'); wecker(q+.10,.22,.11); X.add(q+.10,rec('zettel_x',0,.1) if 0 else klapper(.5),.10); X.add(q+.34,bump(),.20); X.add(q+.40,boing(),.08); D.add(wd('15b',9),ting(VIER[1],1.4),.17)
aug(S('15b.10'),960); q=S('15b.14'); X.add(q+.02,creak(.4),.14,.1); [X.add(q+.3+.42*k,quietsch(.07,600-50*k),.055,.1) for k in range(3)]; X.add(q+.52,tropf(620),.13); X.add(q+.98,tropf(560),.09); D.add(wd('15b',14),ting(VIER[2],1.6),.18)
# 15c: ein Stern auf der Karte ist die Vier
q=S('15c'); X.add(q+.05,rec('seufz_324895',0.,.6,.92,lo=150,pk=.5,r=.2),.10,.1); q=S('15c.1'); X.add(q+.14,rec('schreiben_392153',.2,.75,1.2,lo=500,pk=.6,r=.08),.26); z=q+.14+.18; X.add(z,pop(420,1300,.10),.38); D.add(z+.04,ting(91,2.0),.30); gluck(z+.10,.17); X.add(z+.27,tick(1200),.18)
q=q+1.30; druecken(q+.04,.24,.1); X.add(q+.30,rec('schnief_157163',0.,.42,.85,lo=200,pk=.5,r=.12),.14,.3)
# 16: elf Minuten
q=S('16'); X.add(q+.02,rec('zug_398077',.95,1.95,1.,lo=900,pk=.6,r=.4),.08,.4); X.add(q+.05,hoch(.22,260,620),.12); X.add(q+.28,bump(),.26); X.add(q+.30,wackel(.4),.05); [stapf(q+.20+.24*k,.16,(-.4,.4)[k%2]) for k in range(5)]; X.add(q+.4,rec('kinder_340962',7.,8.6,1.,lo=300,pk=.5,r=.4),.05,.4)
q=S('16.5'); X.add(q-.05,whoosh(.25,True,300,2600),.09); D.add(q+.05,glow(1.2,79),.08); [D.add(q+.25+.33*k,ting((91,95,98)[k],1.),.08,(-.3,.3)[k%2]) for k in range(3)]; X.add(q+.55,munch_(2),.10,-.3)
q=S('16.8'); X.add(q-.05,whoosh(1.2,False,200,2600),.10); amb('menge_399070',q,S('16b')+2.4,.040,0,lo=250); X.add(q+.3,rec('kinder_340962',7.,9.2,1.,lo=300,pk=.5,r=.5),.07,.4); [X.add(q+.10+.556*k,whoosh(.30,k%2==0,500,3200),.08,(-.5,.5)[k%2]) for k in range(5)]
q=S('16b'); [X.add(q+.02+.449*k,step(120),.20,-.3) for k in range(6)]; [X.add(q+.13+.449*k,step(150),.14,-.1) for k in range(6)]; X.add(q+.35,rec('schnarch_432996',7.,8.6,1.,lo=80,pk=.6,r=.3),.13,.3); X.add(q+1.75,rec('schnarch_432996',7.1,8.0,1.,lo=80,pk=.6,r=.3),.11,.3); quak(q+2.3,.08,0,.85)
# 17: die Ente nimmt den Zug
q=S('17'); quak(wd('17',2)-.02,.24,.2); [X.add(q+.15+z,rec('zug_398077',.95,1.35,1.1,lo=300,hi=5000,pk=.6,r=.15),.16-.01*i,.1) for i,z in enumerate((0,.36,.66,.90,1.09))]; fahrt(q+.15,S('17.6')+.10,.16,pts=[(0,0),(1.0,1),(1.3,1)]); pfeife(wd('17',5)+.02,.20,.1,1.048,.45)
q=S('17.6')
for k,o in enumerate((.05,.32,.60,.88)): z=q+o+.08; X.add(z-.07,flapp(.08),.17,(-.35,.35)[k%2]); X.add(z,tick(900+80*k),.32,(-.35,.35)[k%2]); X.add(z,karton(.09),.18,(-.35,.35)[k%2]); D.add(z,ting(VIER[k],1.1),.20,(-.35,.35)[k%2])
quak(q+1.18,.15,.2)
q=S('17z'); [(schild(q+o,.36,VIER[k]-(0 if k<3 else 0)),X.add(q+o,pop(420+60*k,900+120*k,.07),.14)) for k,o in enumerate((.30,1.18,2.06,2.94))]; fahrt(q+3.05,END,.30,pts=[(0,0),(.45,.45),(.62,1),(1.05,1)]); A.add(q+3.4,loop('wind_407010',END-q-3.4,0.,None,1.2,500,6000,.5,.2),.10,.3); X.add(q+3.50,whoosh(.4,True,300,4800),.18,.3); X.add(q+3.60,tuch(.2),.10)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
