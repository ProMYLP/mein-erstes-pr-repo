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
def flamme(d,a=.08): t=T(d); l=.62+.22*np.sin(2*np.pi*7.3*t)+.16*np.sin(2*np.pi*11.7*t+1); return fade((filt(noise(d),'band',[70,900])*1.1+filt(noise(d),'band',[900,5200])*.28)*l,a,min(.25,d*.4))
sy=lambda a,b: np.interp(t,[a-.05,a+.05,b-.05,b+.05],[0,1,1,0])
# ---------- Spiel-Klaenge ----------
sq=lambda f,t,w=.5: np.where((f*t)%1<w,1.,-1.)
def bip(m=76,d=.045,w=.25): t=T(d); return fade(filt(sq(nt(m),t,w)*np.exp(-t/(d*.55)),'low',5200)*.34,.001,.008)
def feld(q,g=.30): X.add(q,pop(360,760,.07),g*.9); X.add(q+.02,bip(81,.05),g*.45)                   # Textkasten geht auf
def tipp(i,g=.050,m=72):                                                                              # Buchstaben laufen durch den Kasten
    for k,(w_,a,*_) in enumerate(L[i]['words']):
        for j in range(max(1,min(3,len(w_)//2))): X.add(a+.055*j,bip(m+(0,2,-1,3)[(k+j)%4],.032),g)
def klick(g=.4,pan=.25,f=1): X.add_(g,pan,f) if 0 else None
def knopf(q,g=.42,pan=.3,m=0):                                                                        # SKIP: Klick und Zipp
    X.add(q,tick(2100),g*.9,pan); X.add(q+.004,thud(.08,210),g*.6,pan); X.add(q+.02,slide(520*2**(m/12),1900*2**(m/12),.075),g*.55,pan)
def geld(q,g=.3,pan=0,m=0): X.add(q,coin(),g*1.1,pan); X.add(q,bip(84+m,.05,.25),g*.8,pan); X.add(q+.05,bip(91+m,.12,.25),g*.8,pan)
def weg(q,g=.5,pan=0): X.add(q,runter(.20,980,300),g*.75,pan); X.add(q+.02,poof(.36),g*.8,pan); X.add(q+.10,bip(64,.09),g*.45,pan); X.add(q+.19,bip(57,.16),g*.45,pan); D.add(q+.05,ting(79,.7),g*.24,pan)   # Spieler verlaesst das Spiel
def nein(q,g=.42): x=fade(np.tanh(1.8*(sq(nt(45),T(.26))+sq(nt(46),T(.26))))*.17,.004,.04); X.add(q,x,g); X.add(q+.14,bip(45,.12),g*.4); X.add(q+.02,metall(1250,.16),g*.5); X.add(q+.03,thud(.13,150),g*.9)   # gesperrt: Brummen und Schloss
def ja(q,g=.3,m=0,pan=0): X.add(q,pop(420*2**(m/12),980*2**(m/12)),g,pan); X.add(q+.005,bip(76+m,.06),g*.35,pan)
def servo(d=.10,f=620): t=T(d); return fade((filt(2*((f*t)%1)-1,'band',[400,2600])*.20+filt(noise(d),'band',[1800,5200])*.10)*np.sin(np.pi*t/d)**.4,.004,.02)
def buck(k=1.,g=1.): return rec('huhn_233093',.29,.42,k,pk=.6,r=.02)*g
BOCK=lambda k=1.,pk=.6: rec('huhn_233097',.38,1.52,k,pk=pk,r=.08)
GACK=lambda k=1.,pk=.6: rec('huhn_155145',8.12,8.70,k,lo=200,pk=pk,r=.08)
def kracks(a,b,rate,g):                                                                               # die Welt zerfaellt in Wuerfel: kleine Pixeltoene
    q=a
    while q<b: X.add(q,bip(int(rs.choice([72,76,79,84,88,91])),.03+.03*rs.random(),.5),g*(.4+.8*rs.random()),rs.random()*1.6-.8); q+=-np.log(rs.random()+1e-9)/rate
def ruder(a,b,rate,g,pan=(0,0),f=118):
    q=a
    while q<b: u=(q-a)/max(.01,b-a); X.add(q,step(f*(.9+.2*rs.random())),g*(.85+.3*rs.random()),pan[0]+(pan[1]-pan[0])*u); q+=1/rate
# --- Umgebung ---
sonne=an((0,S('3'),.5),(S('4'),S('5.2'),.45),(S('6'),S('15'),.42),(S('31'),END,.45)); leer=an((S('18b'),S('22'),.8),(S('26x'),S('26x')+3.0,.75))
A.b+=st(150,760)*(sonne*.015)[:,None]; A.b+=st(120,520)*(leer*(.6+.4*np.sin(2*np.pi*.31*t+1)*np.sin(2*np.pi*.47*t))*.050)[:,None]; A.b+=st(60,190)*(an((S('29'),S('30b'),.5))*.020)[:,None]; A.b+=st(50,140)*(an((S('30b'),S('30c'),.8))*.05)[:,None]
for a,b,g in ((.3,S('3')-.3,.026),(S('6'),S('10')-.2,.026),(S('10.5')+.2,S('15')-.2,.030),(S('16'),S('17')-.3,.030),(S('25.6'),S('26x'),.026),(S('31'),END-.4,.026)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.9+1.4*rs.random()
# --- Uebergaenge ---
no=('1','2','3','5','5.2','6b','8.4','9.7','10','12','12.4','15','15.4','17.3','18','18b','19','20.3','21','21.6','22','24.4','24x','25','25.2','26','26x','29','29.9','30','30b','30c','32','32b','end')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: ich bin ein NPC, alle rennen vorbei
D.add(.0,ting(91,1.0),.22); X.add(.0,bip(79,.07,.5),.14); X.add(.07,bip(84,.10,.5),.14)
for a,g,p in ((.0,.22,(-.8,.9)),(.16,.14,(.9,-.8)),(.34,.16,(-.9,.9)),(.62,.40,(.9,-.9))): X.add(a,whoosh(.42,True,300,3600),g,(p[0]+p[1])/2); ruder(a,a+.55,7.5,g*.95,p)
X.add(.62,metall(700,.20),.16,.3); X.add(.86,metall(640,.20),.14,-.3)
[ja(q,.36,m,(-.2,0,.2)[k]) for k,(q,m) in enumerate(((wd('1',7)-.04,0),(wd('1',7)+.12,4),(wd('1',7)+.28,7)))]
# 2: Welcome to our town!
feld(S('2')-.04,.34); tipp('2'); [X.add(S('2')+.10+.349*k,servo(.09,600+90*(k%2)),.16,.3) for k in range(4)]; ruder(S('2')+.02,S('2')+1.3,3.6,.16,(-.4,0),110)
# 3: Nice weather today! (Gewitter)
q=S('3'); X.add(q-.06,impact(1.5,40,.7),.36); D.add(q-.06,impact(1.8,36,.4),.28); X.add(q-.08,crack(9,.12),.24); X.add(q+.88,impact(.9,44,.8),.46,-.4); D.add(q+.88,impact(1.4,38,.4),.30)
R_=loop('regen_420469',1.62,2,9,1.,lo=300,pk=.5); A.add(q-.04,R_,.42,-.35); A.add(q-.04,R_[::-1].copy(),.36,.35); A.b+=st(260,1500)*(an((q,S('4'),1.))*(.6+.4*np.sin(2*np.pi*1.9*t))*.085)[:,None]
feld(q-.02,.30); tipp('3'); X.add(q+.10,aaah(.92,640),.20,-.2); X.add(q+.16,whoosh(.85,True,260,2600),.30,.2); X.add(q+.08,hechel(.1)*0 if 0 else tuch(.4),.20)
# 4: Have you seen my chicken?
q=S('4'); feld(q-.02,.30); tipp('4'); X.add(q+.02,creak(.26),.16,-.3); X.add(q+.95,rec('hmm_275808',0,1.2,1.0,pk=.4,r=.1) if 0 else quietsch(.14,420),.10,.3); X.add(q+.45,pop(500,1050),.20,.4); D.add(q+.46,ting(86,.8),.10,.4); X.add(q+.96,metall(760,.22),.14,.4)
# 5: sogar wenn ich brenne
q=S('5'); X.add(q-.06,rumms(1.1,36),.46); D.add(q-.06,impact(1.4,38,.1),.24); X.add(q+.02,rec('loewe_185069',.38,1.4,.80,pk=.6),.22); X.add(q-.04,mahlen(.3),.14)
q=S('5.2')+.06; G_=rec('loewe_410343',1.46,3.3,1.05,pk=.75); G_*=np.interp(np.arange(len(G_))/SR,[0,.95,1.2,2],[.42,.42,1,1]); X.add(q-.04,G_,.52); D.add(q,G_,.14); F_=flamme(1.60); F_*=np.interp(T(1.6)[:len(F_)],[0,1.0,1.2,1.6],[.55,.55,1,1]); X.add(q+.02,F_,.56); D.add(q,impact(1.6,38,.12),.30); X.add(q-.02,poof(.4),.24)
q=S('5b'); feld(q-.02,.30); tipp('5b'); X.add(q-.05,flamme(1.74,.02),.30); X.add(q,loop('feuer_422850',1.66,0,1.2,1.,pk=.5,x_=.12),.34); X.add(q+.72,tuch(.16),.18,.4); X.add(q+.98,zisch(.5),.26,.4); X.add(q+1.02,tick(1300),.14,.4)
# 6: niemand hoert zu
q=S('6'); feld(q,.24); [X.add(q+.10+.483*k,step(150),.24,.35) for k in range(3)]; [X.add(q+.06+.09*k,bip(72+(0,2,-1,3)[k%4],.03),.045) for k in range(12)]
for k,i in enumerate((5,7)): knopf(wd('6',i)+(.13 if k==0 else -.05),.40,.3,3*k)
q=S('6b')
for k in range(15): X.add(q+k/9.5,tick(2000+60*k),.34,.3); X.add(q+k/9.5+.012,slide(480*2**(k/12),1500*2**(k/12),.06),.20,.3); X.add(q+k/9.5+.03,bip(70+k%5,.03),.06)
[X.add(q+.02+.2*k,step(170),.16,.4) for k in range(7)]
# 7: sie springen auf meinen Kopf
q=S('7')
for k,h in enumerate((.60,.98,1.34,1.70)):
    p=(-.3,.3,-.3,.3)[k]; X.add(q+h-.30,whoosh(.30,True,420,2600),.18,-p); v_=(.55,.8,1.,1.)[k]; X.add(q+h,boing(),.50*v_,p*.3); X.add(q+h,patsch(),.40*v_); X.add(q+h+.005,thud(.18,120),.52*v_); X.add(q+h+.02,quietsch(.10,560+70*k),.22); geld(q+h+.05,.38,p,(0,2,4,7)[k])
# 8: die Hose
q=S('8'); [X.add(q+.02+.17*k,step(140),.12,.5-.1*k) for k in range(3)]; q=S('8.4'); X.add(q-.03,rec('riss_10425',0,.5,1.2,lo=300,pk=.6),.46) if 0 else X.add(q-.10,abzieh(.16),.34); X.add(q-.02,pop(300,1300,.10),.30); X.add(q+.02,whoosh(.3,True),.18,-.2); X.add(q+.01,poof(.3),.14,.3)
X.add(q+.58,rec('lachen_399762',.12,.98,1.35,pk=.6),.44,-.4); [X.add(q+.08+.112*k,flapp(.10),.14+.02*k,-.4) for k in range(9)]; ruder(q+.05,q+1.3,7.5,.24,(-.3,-.9),130); X.add(q+.98,whoosh(.34,True),.30,-.7)
q=S('8b'); feld(q-.02,.30); tipp('8b'); X.add(q+.04,rec('gasp_414213',0,.8,1.15,pk=.5),.20,-.5) if 0 else X.add(q+.04,einatm(.3) if 'einatm' in globals() else tuch(.2),.14,-.5); [X.add(q+.12+.349*k,servo(.09,600+90*(k%2)),.14,-.2) for k in range(5)]; X.add(q+.30,quietsch(.12,900),.12,.5); X.add(q+.42,quietsch(.12,1050),.10,-.5)
# 9: Abo
q=S('9'); D.add(q+.04,shimmer(1.4,84),.13); X.add(q+.06,servo(.16,520),.12,-.2); X.add(q-.04,stock_(),.20,.1); D.add(wd('9',0)-.05,ting(91,1.0),.16); X.add(wd('9',6)+.02,klick_() if 'klick_' in globals() else tick(1800),.20)
q=S('9.7'); X.add(q+.02,whoosh(.2,True),.18); X.add(q+.24,whoosh(.16,True),.30); X.add(q+.34,thud(.24,80),.50); D.add(q+.34,impact(1.0,46,.10),.30); X.add(q+.30,tick(1500),.18)
# 10: eine blieb immer stehen
q=S('10'); [ruder(q-.1+o,q+1.75,r,.17,p,f) for o,r,p,f in ((0,7.6,(-.9,.9),120),(.05,7.1,(.9,-.9),132),(.02,6.6,(-.7,.7),108),(.08,7.9,(.6,-.6),140))]; [X.add(q+a,whoosh(.36,True,320,3000),.20,p) for a,p in ((.05,-.5),(.45,.5),(.85,-.4),(1.2,.5))]
q=wd('10',5); X.add(q+.02,bremse(.18),.10,.4); [X.add(q-.16+.12*k,step(130),.26,.8-.2*k) for k in range(3)]; D.add(q-.04,shimmer(1.8,84),.15); D.add(q-.04,ting(84,1.5),.16); X.add(q+.52,tuch(.2),.10,.3)
# 11: Oh nein
X.add(S('11')+.02,patsch(),.18); X.add(S('11')+.03,tuch(.2),.14); q=te('11')+.16; anzeige(q,79,.26); X.add(q+.02,whoosh(.2,True),.18,-.5); X.add(q-.02,thud(.14,140),.24,.3)
# 12: gesucht
q=S('12'); X.add(q-.10,rec('platsch_402402',0,1.0,1.1,pk=.7,r=.2),.36); X.add(q-.04,blub(300),.20); [X.add(q+.22+.08*k,tropf(700+130*(k%4)),.16,(-1)**k*.4) for k in range(5)]
q=S('12.4'); X.add(q,rec('muenze_395824',.30,1.08,1.15,pk=.7),.26); [X.add(q+.02+.052*k,ting(96+(0,3,7,5)[k%4],.3),.09,(-1)**k*.5) for k in range(11)]; [X.add(q+.04+.14*k,karton(.12),.20,(-1)**k*.2) for k in range(4)]
q=S('12.6'); [X.add(q+.02+.13*k,stroh(.13),.22,.1) for k in range(8)]; [X.add(q+.08+.26*k,step(100),.12,.1) for k in range(4)]; [X.add(q+.55+.16*k,quietsch(.09,980+(k%2)*160),.20,.8-.35*k) for k in range(4)]
# 13: Ente
q=S('13'); X.add(q+.03,ente_(),.42); X.add(q+.02,tuch(.2),.14); X.add(te('13')+.08,ente_(),.30); q=S('13b'); feld(q-.02,.30); tipp('13b'); X.add(q+.02,creak(.2),.10,-.3); X.add(q+1.16,abzieh(.14),.20,.2); X.add(q+1.22,zettel_(.36),.26,.2); X.add(q+1.56,patsch(),.14,.2); X.add(q+1.62,rec('ente_240015',.18,.98,1.2,pk=.5),.30,.2)
# 14: Drache
q=S('14'); X.add(q,rumms(1.0,38),.58); D.add(q,impact(1.4,36,.1),.26); X.add(q+.12,karton(.4),.44,.2); X.add(q+.5,karton(.3),.26,.2); q=te('14')-.03; X.add(q,BOCK(.42,.75)[:int(.62*SR)]*np.linspace(1,0,int(.62*SR))**.3,.86,.15); D.add(q,BOCK(.42,.6)[:int(.62*SR)],.20,.15)
q=S('14b'); feld(q-.02,.30); tipp('14b'); X.add(q+.02,creak(.2),.10,-.3); X.add(q+1.34,karton(.22),.24,.3); X.add(q+1.42,tick(1700),.20,.3); X.add(q+1.62,quietsch(.16,520),.12,.3)
# 15: es gibt kein Huhn
q=S('15'); X.add(q-.02,tick(1200),.20); q=S('15.4'); D.add(q,impact(1.8,34,.05),.40); [D.add(q+.05+.62*k,grille(.6),.10,(-1)**k*.6) for k in range(6)]; A.b+=st(110,420)*(an((q,S('16'),.7))*.026)[:,None]; q=wd('15',7); X.add(q,thud(.4,56),.70); D.add(q,impact(1.8,40,.10),.50); q=S('15.8'); [X.add(q+.36+.19*k,quietsch(.09,900+(k%2)*150),.15,-.8+.27*k) for k in range(7)]
X.add(wd('15',10)+.02,papp_() if 'papp_' in globals() else zettel_(.2),.18,.2)
# 16: ich konnte es nicht sagen
q=S('16'); D.add(q+.05,shimmer(1.3,84),.08); [D.add(q+1.0+.9*k,heart(),.16) for k in range(3)]
# 17: am Himmel
q=S('17'); [X.add(q+.06+.05*k,tuch(.10),.12,(-1)**k*.4) for k in range(5)]; q=S('17.3'); X.add(q-.02,riser_(.42,120,620),.36); q+=.42; X.add(q,impact(2.0,32,.12),.44); D.add(q,impact(2.6,30,.1),.34); X.add(q,rumms(1.4,34),.24); X.add(q+.02,summer(.62),.20); X.add(q+.92,summer(.62),.40); X.add(q+1.84,summer(.5),.30)
# 18: alle gehen
q=S('18')
for k,h in enumerate((.34,.72,1.08,1.44)): weg(q+h,(.36,.42,.56,.50)[k],(-.5,.5,-.6,.5)[k])
q=S('18b'); X.add(q+.04,tuch(.3),.26,.3); X.add(q+.5,seufz(.5,220),.08,.3); q=te('18b')+.30; weg(q,.62,.4); X.add(q+.24,tuch(.2),.30,.2); X.add(q+.34,flapp(.14),.60,.2); X.add(q+.35,thud(.16,110),.34,.2)
# 19: noch eine Minute
bp=lambda q,g=.34,m=84: (X.add(q,bip(m,.12,.5),g),D.add(q,bip(m,.10,.5),g*.5)); bp(S('19')+.0); bp(S('19.3')+.0); bp(S('19.3')+.9); bp(S('19.3')+1.8)
kracks(S('19'),S('20'),9,.075); kracks(S('20'),S('22'),6,.045); q=S('19.3'); [ (X.add(q+.34+.137*k,step(128),(.05+.012*k if k<6 else .10+.022*k),.2-.012*k),D.add(q+.34+.137*k,step(128),.09+.006*k,.2)) for k in range(13)]; X.add(q+2.02,bremse(.14),.08,.1)
[X.add(q+.7+.45*k,einz(.25) if 'einz' in globals() else hol(.36),.08+.05*k,.1) for k in range(3)]
# 20: ich habe es nie gefunden
X.add(S('20')+.02,hol(.40),.18); X.add(S('20')+1.02,sniff(.2),.34); X.add(te('20')+.18,sniff(.22),.40,.2); [X.add(S('20.3')+a,tropf(760),.20,.3) for a in (1.38,1.9)]
# 21: gesperrte Worte
for a,b,m in ((wd('21',4)-.02,wd('21',5)+.42,0),(wd('21',10)-.02,wd('21',11)+.44,3)): ja(a,.34,m); nein(b,.46)
D.add(S('21.6')+.1,heart(),.20); D.add(S('21.6')+1.0,heart(),.20)
# 22/23: schoenes Wetter im Regen
q=S('22'); e=S('24.4')+.95; R1=loop('regen_420469',e-q+.3,2,16,1.,lo=260,pk=.5); R2=loop('regen_387225',e-q+.3,3,15,1.,lo=260,pk=.5); A.add(q-.10,R1,.30,-.4); A.add(q-.10,R2,.30,.4); D.add(q-.05,impact(2.2,34,.03),.20); feld(q-.02,.26); tipp('22',.044)
[D.add(q+.3+.41*k+.2*rs.random(),tropf(560+300*rs.random()),.08,rs.random()*1.4-.7) for k in range(13)]
X.add(S('23')-.10,hol(.3),.12); X.add(te('23')+.16,sniff(.22),.34); X.add(te('23')+.44,gicker(520,3),.10)
# 24: ich hab dir eins gemacht
q=S('24')+.1; [X.add(q+.12*k,tuch(.14),.14,.3) for k in range(6)]; q=S('24.4')+.34; X.add(q-.30,riser_(.30,300,1300),.09); X.add(q-.03,pop(320,1100,.13),.30); D.add(q-.02,shimmer(2.0,79),.20); D.add(q,impact(1.4,48,.04),.18); X.add(te('24')+.04,buck(1.12),.50); X.add(te('24')+.20,buck(1.24),.44)
BN=ts('25')-1.42; q=BN; X.add(q-.30,whoosh(.32,True,300,5200),.30); X.add(q-.30,tuch(.24),.26); X.add(q,poof(.5),.44); D.add(q,impact(2.2,40,.25),.55); D.add(q+.02,shimmer(2.2,84),.50); X.add(q+.02,klatsch(),.24); [D.add(q+.05+.06*k,ting(84+(0,4,7,12,16,19,24)[k],1.2),.26,(-1)**k*.5) for k in range(7)]; X.add(q+.34,GACK(1.10),.34)
[X.add(q+.02+.349*k,hopp_(.1) if 'hopp_' in globals() else thud(.14,90),.20) for k in range(4)]
# 25: sechs Jahre
q=S('25'); [X.add(q+.32+.22*k,klatsch(),.08,.4) for k in range(2)]; q=S('25.2'); [ (X.add(q+.215*k,tick(1500+140*k),.20),X.add(q+.215*k-.05,whoosh(.16,True),.09,(-1)**k*.4),X.add(q+.215*k,bip(72+2*k,.06,.5),.11)) for k in range(6)]
q=S('25.6')+.10; [ja(q-.08+.05*k,.13,(0,4,7)[k]) for k in range(3)]; q=wd('25',13)-.02; X.add(q-.36,riser_(.36,300,1500),.10); X.add(q,pop(420,1500,.12),.24); D.add(q,ting(91,1.6),.18); D.add(q+.07,ting(96,1.6),.16); D.add(q+.02,shimmer(1.8,91),.17); D.add(te('25')+.10,ting(103,1.4),.16)
# 26: Danke
q=S('26'); feld(q-.03,.34); D.add(q+.02,shimmer(2.0,84),.20); tipp('26',.030,76); X.add(te('26')+.46,tuch(.35),.34); X.add(te('26')+.62,thud(.2,70),.22); D.add(te('26')+.7,heart(),.20); kracks(S('26x')+.4,S('26x')+3.0,16,.075)
C3=te('26')+.92; CRT=C3+2.62; [bp(C3+.86*k,.40,(81,81,81)[k]) for k in range(3)]; X.add(CRT-.42,riser_(.40,90,300),.20)
X.add(CRT,tick(900),.50); X.add(CRT,runter(.26,2600,60),.42); X.add(CRT,zisch(.30),.24); X.add(CRT+.01,thud(.3,60),.50); D.add(CRT+.02,impact(1.4,38,.05),.34); q=CRT+.92; X.add(q,buck(1.18),.70); X.add(q+.20,rec('huhn_233095',.29,.42,1.42,pk=.6,r=.02),.62); D.add(q,buck(1.18),.16)
# 29: Mia heute
q=S('29'); X.add(q-.10,whoosh(.2,True),.16); X.add(q+.02,pop(300,900,.1),.20); D.add(q+.02,ting(84,1.4),.16); X.add(S('29.5')+.0,rec('tippen_426259',1.0,2.8,1.05,lo=250,pk=.6,r=.1),.30,-.2); X.add(S('29.9')+.0,rec('tippen_426259',3.0,5.35,1.05,lo=250,pk=.6,r=.2),.24,-.2); X.add(S('29.5')+.80,creak(.3),.08,-.2)
q=S('30'); X.add(q+.55,riser_(1.16,120,1300)*np.interp(T(1.16),[0,.7,.85,1.16],[.5,.5,1,1]),.34); X.add(q+1.1,whoosh(.68,True,200,5200),.40)
q=S('30b'); X.add(q,poof(.5),.34); D.add(q,impact(1.8,40,.08),.36); D.add(q+.02,shimmer(1.6,77),.22); feld(q+.02,.24); tipp('30b'); [X.add(q+.12+.349*k,servo(.09,600+90*(k%2)),.12,-.3) for k in range(4)]; D.add(q+.55,buck(.80),.30,-.4); X.add(q+.3,hol(.5),.10,.2); X.add(q+.9,hol(.4)[::-1].copy(),.10,.2)
q=S('30c'); X.add(q-.02,whoosh(.2,True),.24); D.add(q,impact(1.8,34,.05),.36); D.add(q+.02,rec('eule_398734',0,1.4,1.05,pk=.5,r=.3),.24,.5); [D.add(q+.05+.62*k,grille(.6),.08,(-1)**k*.6) for k in range(3)]; feld(q,.24); tipp('30c'); X.add(q+.28,knochen_() if 'knochen_' in globals() else crack(3,.10),.30,.6); [X.add(q+.30+.075*k,pfote(190),.24,.9-.12*k) for k in range(15)]; [X.add(q+a,buck(1.25+.1*i),.44,.6-.7*i) for i,a in enumerate((.36,.70,1.08))]
# 31/32: jetzt kann er alles sagen
q=S('31'); X.add(q-.10,whoosh(.2,True),.16); X.add(q-.02,poof(.4),.15); X.add(q-.02,klatsch(),.10); D.add(q-.02,impact(1.4,46,.05),.22); D.add(q-.02,shimmer(1.7,84),.16); [geld(q+1.72+.09*k,.20,(-1)**k*.5,(0,2,4,7,9)[k]) for k in range(5)]
feld(S('32')-.03,.30); tipp('32',.040,74); q=S('32.8'); X.add(q-.02,whoosh(.3,True,200,2400),.20,-.6)
def kart(d,m=.5,f=92): t=T(d); u=t/d; g=f*(1+.22*np.tanh((m-u)*7)*-1*-1)*(1+.02*np.sin(2*np.pi*17*t)); x=2*((np.cumsum(g)/SR)%1)-1; y=2*((np.cumsum(g*2.01)/SR)%1)-1; return fade((filt(np.tanh(1.8*x),'band',[80,1500])*.55+filt(y,'band',[300,2600])*.16+filt(noise(d),'band',[200,1600])*.10)*np.exp(-((u-m)/.30)**2),.03,.06)
X.add(q+.05,kart(1.25),.44); X.add(q+.44,hupe(.10),.18,-.2); X.add(q+.58,hupe(.14),.18,.1); X.add(q+1.20,GACK(1.15),.46,.5); X.add(q+.92,reif(.4) if 'reif' in globals() else bremse(.34),.24,.7)
q=S('32b')
for k in range(11): X.add(q+k/8,tick(2000+70*k),.24,.35); X.add(q+k/8+.012,slide(480*2**(k/12),1500*2**(k/12),.06),.18,.35)
q=S('end'); X.add(q-.12,whoosh(.2,True),.20); D.add(q+.05,ting(88,1.4),.20); n_=END-q
for k in range(3): z=q+.35+2.92*k*.5; X.add(z-.45,kart(1.35,.5,84+6*(k%2)),.34,(-.6,.6,-.6)[k])
[X.add(q+.02+.074*k,bip(74+(0,3,-1,5,2,-2)[k%6],.03),.050) for k in range(int((n_-.1)/.074)) if k%8!=7]; [X.add(q+.62*k,pop(380,800,.06),.14) for k in range(5)]; X.add(q+1.35,hupe(.12),.24,.5); X.add(q+1.50,hupe(.16),.24,.4); X.add(q+2.10,GACK(1.15),.36,-.3)
out=X.b+rev(D.b,1.9,.34)+A.b; out=out[:N]; k=int(.4*SR); out[-k:]*=np.linspace(1,0,k)[:,None]; out[:240]*=np.linspace(0,1,240)[:,None]
wf.write('sfx.wav',SR,out.astype(np.float32)); r,v=wf.read('voice.wav'); v=v.astype(np.float64)/(32768 if v.dtype==np.int16 else 1); v=v[:N]; v=np.pad(v,((0,N-len(v)),(0,0))) if v.ndim>1 else np.pad(np.stack([v,v],1),((0,N-len(v)),(0,0))); wf.write('voice_cut.wav',SR,deess(v).astype(np.float32)); print('Laenge',round(END,2),'Spitze',round(float(abs(out).max()),2))
