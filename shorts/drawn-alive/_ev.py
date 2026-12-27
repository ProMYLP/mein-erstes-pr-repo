wd=lambda i,k: L[i]['words'][k][1]
# ---------- Echte Aufnahmen (CC0) ----------
import glob
def rec(n,a,b,k=1.,lo=None,hi=None,pk=.5,r=.04):
    sr,x=wf.read(glob.glob(f'../snd/raw/{n}.wav')[0]); x=x.astype(np.float64)/(32768 if x.dtype==np.int16 else 2147483648 if x.dtype==np.int32 else 1); x=x.mean(1) if x.ndim>1 else x
    x=x[int(a*sr):int(b*sr)]; m=int(len(x)/sr/k*SR); x=np.interp(np.linspace(0,len(x)-1,m),np.arange(len(x)),x)
    if lo: x=filt(x,'high',lo)
    if hi: x=filt(x,'low',hi)
    return fade(x/(abs(x).max()+1e-9)*pk,.004,r)
# ---------- Neue Klaenge: Malen ----------
def huf(f=560): t=T(.09); return fade(swp(f*(1+.6*np.exp(-t/.006)))*np.exp(-t/.016)*.8+filt(noise(.09),'band',[900,3500])*np.exp(-t/.006)*.35+.4*swp(120*np.exp(-t/.02)+60)*np.exp(-t/.02),.0006,.02)
def galopp(a,b,g,pan=(0,0),v=2.05,f=560):       # Dreischlag-Galopp
    q=a
    while q<b:
        for o,h in ((0,.8),(.11,.9),(.23,1.15)):
            if q+o<b: u=(q+o-a)/max(.01,b-a); X.add(q+o,huf(f*(.9+.2*rs.random())),g*h*(.8+.3*rs.random()),pan[0]+(pan[1]-pan[0])*u)
        q+=1/v
def rubbel(d,rate=8.3): t=T(d); m=np.abs(np.sin(np.pi*rate*t)); return fade((filt(noise(d),'band',[600,3600])*m**.7*.75+swp(760+420*np.sin(2*np.pi*rate*t))*m**2*.13)*np.minimum(1,t/.03),.004,.03)
def borste(d): t=T(d); return fade(filt(noise(d),'band',[420,4300])*np.sin(np.pi*t/d)**.45*(.72+.28*np.abs(np.sin(2*np.pi*21*t+1)))*.75+filt(noise(d),'low',260)*np.sin(np.pi*t/d)*.5,.01,.05)
def flamme(d,a=.08): t=T(d); l=.62+.22*np.sin(2*np.pi*7.3*t)+.16*np.sin(2*np.pi*11.7*t+1); return fade((filt(noise(d),'band',[70,900])*1.1+filt(noise(d),'band',[900,5200])*.28)*l,a,min(.25,d*.4))
def prust(d): t=T(d); u=t/d; p=np.abs(np.sin(np.pi*31*t)); saw=2*((np.cumsum(150+90*u)/SR)%1)-1; return fade((filt(noise(d),'band',[300,2600])*p**2*.9+filt(saw,'band',[180,900])*p*.45)*u**1.1,.02,.01)
def krizz(a,b,g,pan=0,rate=8.5):                # Wachsmalstift kritzelt
    q=a
    while q<b: d=.07+.09*rs.random(); X.add(q,scrib(d),g*(.7+.6*rs.random()),pan); q+=1/rate*(.75+.5*rs.random())
def papp(): return fade(np.pad(patsch()*1.0,(0,int(.21*SR)))[:int(.30*SR)]+tuch(.30)*.8+np.pad(thud(.2,120),(0,int(.1*SR)))[:int(.30*SR)]*.5,.0006,.05)   # Papier klatscht auf
def tapsen(a,b,rate,g,pan=(0,0)):               # Papierfuesse
    q=a
    while q<b: u=(q-a)/max(.01,b-a); p=pan[0]+(pan[1]-pan[0])*u; X.add(q,patsch(),g*.5*(.8+.4*rs.random()),p); X.add(q,tuch(.07),g*.8,p); q+=1/rate
sy=lambda a,b: np.interp(t,[a-.05,a+.05,b-.05,b+.05],[0,1,1,0])
# --- Umgebung ---
ruhig=an((0,S('6'),.5),(S('7'),S('11.8'),.45),(S('13'),S('14'),.35),(S('16'),S('20'),.35),(S('24'),S('25'),.3),(S('26'),S('29'),.45),(S('30e'),END,.45))
bang=an((S('12b'),S('13'),.7),(S('14'),S('16'),.55),(S('20'),S('21b'),.95),(S('23'),S('24'),.8),(S('25'),S('25.4'),.6),(S('25b'),S('26'),1.))
A.b+=st(150,760)*(ruhig*.016)[:,None]; A.b+=st(110,620)*(bang*(.6+.4*np.sin(2*np.pi*.33*t+1)*np.sin(2*np.pi*.47*t))*.040)[:,None]; A.b+=st(90,300)*(an((S('6'),S('7'),.5))*.02)[:,None]
for a,b,g in ((.1,S('6'),.034),(S('7'),S('11.8')-.2,.032),(S('13'),S('14'),.026),(S('16'),S('20'),.024),(S('26')+.8,S('29'),.032),(S('30e'),END-.4,.032)):
    q=a
    while q<b-.2: D.add(q,bird(),g*(.7+.6*rs.random()),rs.random()*1.6-.8); q+=.9+1.4*rs.random()
# --- Uebergaenge ---
no=('1','1.5','2b','2c','5.4','5x','6b','8.5','9','11.8','12','12b.3','13.4','14x','15.5','16','21','21b','22.6','23','24','25','25.4','25b','26b','26c','27','30e')
for k,(i,q) in enumerate(SH.items()):
    if i not in no: X.add(q-.13,whoosh(.26,True),.10,(-1)**(k//2)*.35)
# 1: malen ... und es lebt
krizz(.04,1.36,.30,-.1,9); D.add(.0,ting(88,.8),.10); q=wd('1',6)-.10; X.add(q-.30,riser_(.30,300,1300),.20); X.add(q,pop(300,1100,.13),.62); X.add(q+.02,poof(.3),.26); D.add(q,impact(1.2,50,.1),.24); D.add(q+.02,shimmer(1.4,86),.26); X.add(q+.06,boing(),.18)
[pp(q+a,m,.24,p) for a,m,p in ((.10,3,.5),(.18,5,-.5),(.24,8,-.4),(.30,7,.4),(.42,10,-.2))]; X.add(q+.34,ente_(),.18,.5); X.add(q+.34,gicker(620,5),.12,.2)
# 2: ... und ich kann nicht malen
q=wd('2',3)+.10; X.add(S('2')+.05,tick(1400),.06); X.add(q,abzieh(.26),.26,.2); X.add(q+.12,runter(.28,900,260),.22,.2); X.add(q+.42,papp(),.80,.15); D.add(q+.42,thud(.3,70),.20)
q=S('2b')+.05; X.add(q,slide(260,980,.26),.26,.1); X.add(q+.22,boing(),.20,.1); X.add(q+.02,tuch(.3),.22)
MOO=L['2b']['t1']+.42; X.add(MOO,rec('kuh_233133',.84,1.96,1.0,pk=.62,r=.10),.92); D.add(MOO,rec('kuh_233133',.84,1.96,1.0,pk=.5),.10)
# 3: das Pferd der Schwester
krizz(S('3')+.02,wd('3',4)-.10,.20,.3,8); q=wd('3',4)-.06; X.add(q-.28,riser_(.28,300,1200),.18); X.add(q,poof(.3),.26); X.add(q,pop(300,1000,.12),.34); D.add(q,impact(1.5,46,.12),.30); D.add(q+.02,shimmer(1.5,86),.30); D.add(q+.06,turm(81,1.2,.05),.05); X.add(q+.18,wieher(.95),.34,.1); X.add(q+.30,huf(520),.30,.1); X.add(q+.36,huf(460),.30,.1); [D.add(q+.5+.16*k,ting(88+[0,4,7,12][k],.9),.12,.4) for k in range(4)]
# 4: meins: fuenf Beine im Durcheinander
q=S('4')
for k,o in enumerate((.06,.17,.24,.40,.46,.58,.71,.76,.88,.94)): X.add(q+o,huf(380+60*(k%3)),.34*(.6+.05*k),-.7+.07*k); X.add(q+o+.01,tuch(.06),.16,-.7+.07*k)
q+=1.02; X.add(q-.05,bremse(.34),.22,-.1); X.add(q,boing(),.30,-.1); [X.add(q+.05*k,huf(330+40*k),.30,-.1+.05*k) for k in range(4)]; X.add(q+.22,quietsch(.16,520),.16); X.add(q+.38,gulp(),.16,-.1)
# 5: Beine zaehlen
[pp(S('5.4')+.15*k+.02,2*k,.30,-.4+.2*k) for k in range(5)]; X.add(L['5']['t1']+.30,quietsch(.14,640),.14,.2)
# 6: Torte
D.add(S('6')+.05,shimmer(1.0,88),.10); q=wd('6',6)-.05; X.add(q,pop(420,1000),.30); X.add(q+.33,karton(.14),.18); D.add(q,ting(91,.9),.14)
q=S('6b'); X.add(q+.01,knurr(.22,150),.34); q=wd('6b',1)-.04; X.add(q-.03,whoosh(.16,True),.30); X.add(q+.10,munch_(2),.90); X.add(q+.12,thud(.2,95),.50); X.add(q+.11,klatsch(),.36); D.add(q+.12,impact(.8,60,.1),.18); X.add(q+.26,rec('frauschrei_241591',.42,1.25,1.12,lo=250,hi=2600,pk=.5),.34,-.2); [X.add(q+.42+.17*k,munch_(1),.30,-.1) for k in range(4)]; [X.add(q+.3+.21*k,tuch(.14),.16,(-1)**k*.4) for k in range(5)]
# 7: die Stifte weg
[X.add(S('7')+.02+.20*k,karton(.16),.18,(-1)**k*.2) for k in range(3)]; q=wd('7',4)-.05; X.add(q-.04,whoosh(.2,True),.30,.3); X.add(q,pop(500,1300),.34,.3); [X.add(q+.05+.045*k,tick(1200+160*k),.16,.35) for k in range(6)]; X.add(q+.10,quietsch(.18,700),.10,-.4)
q=wd('7',6)-.04+.13; X.add(q-.18,runter(.17,1400,500),.14); X.add(q,stock_(),.60); X.add(q,thud(.34,66),.80); D.add(q,impact(1.2,44,.2),.34)
# 8: das Fahndungsbild
q=wd('8',2)-.02+.10; X.add(q-.16,whoosh(.17,True),.34); X.add(q,kleber(),.75); X.add(q,stempel(),.42); D.add(q,impact(1.3,42,.25),.32); X.add(q+.12,zettel_(.3),.16); q=wd('8',8); X.add(q-.02,shut(),.26); D.add(q+.05,ting(91,.7),.10)
# 9: Nope.
X.add(S('9')+.0,page(.24),.26,-.1); X.add(S('9')+.42,tuch(.14),.12,-.4); X.add(wd('9',2)+.42,quietsch(.12,820),.08,.3)
# 10: Abo-Knopf
q=S('10'); [X.add(q+.02+.11*k,quietsch(.07,620+(k%2)*160),.15,-.8+.18*k) for k in range(4)]; tapsen(q,q+.45,11,.42,(-.8,0)); X.add(q+.50,boing(),.14); pp(q+.62,4,.24); pp(q+.80,7,.22)
q=wd('10',5)-.06; X.add(q+.02,creak(.28),.14); X.add(q+.12,runter(.22,900,300),.18); X.add(q+.34,papp(),.95); X.add(q+.34,poof(.4),.36); D.add(q+.34,impact(1.1,46,.15),.36); X.add(q+.62,peep(1500,.12),.10); X.add(q+.36,pop(300,520),.12,-.4)
# 11: die beste Malerin
q=S('11'); [X.add(q+.10+.33*k,borste(.24),.20,-.2) for k in range(5)]; D.add(q+.4,shimmer(1.4,84),.12); q=S('11.8'); X.add(q-.62,riser_(.62,110,900),.42); D.add(q-.5,rec('loewe_185069',.38,1.6,.8,pk=.5),.26)
X.add(q,rumms(1.5,34),.75); D.add(q,impact(2.2,34,.35),.60); X.add(q+.02,poof(.5),.50); D.add(q+.04,shimmer(1.5,80),.20); X.add(q+.22,whoosh(.55,False,160,1500),.55); X.add(q+.50,whoosh(.4,False,150,1100),.34); X.add(q+.12,rec('loewe_429124',.20,1.10,.72,pk=.6),.42); D.add(q+.12,rec('loewe_429124',.20,1.10,.72,pk=.5),.20)
# 12: wunderschoen
q=S('12'); D.add(q,glow(1.5,74),.36); D.add(q+.04,shimmer(1.6,88),.24); X.add(q+.12,whoosh(.6,False,140,1300),.30); [D.add(q+.2+.2*k,ting(86+[0,4,7,11,14][k],1.),.12,(-1)**k*.5) for k in range(5)]
# 12b: sehr wuetend
q=S('12b'); X.add(q,rec('loewe_185069',4.0,5.2,.86,pk=.6),.55); D.add(q,rec('loewe_185069',4.0,5.2,.86,pk=.5),.20); D.add(q,impact(1.6,34,.05),.36)
q=S('12b.3')+.03; X.add(q,rec('loewe_410343',1.46,3.9,1.18,pk=.75),.74); D.add(q,rec('loewe_410343',1.46,3.9,1.18,pk=.6),.26); X.add(q+.08,flamme(1.78),.46,-.25); D.add(q,impact(1.8,36,.3),.42); X.add(q+.22,rec('frauschrei_384213',1.94,3.30,1.05,lo=300,pk=.5),.20,.4); X.add(q+.55,rec('schrei_166157',.68,2.2,1.15,lo=250,pk=.5),.16,-.4); X.add(q+.95,rec('frauschrei_241591',.42,1.5,1.0,lo=300,pk=.5),.13,-.2); lauf_(q+.1,q+1.9,.075,.20,(-.6,.6),130)
# 13: Ritter malen
q=S('13'); krizz(q+.02,q+1.5,.20,-.5,9); krizz(q+.05,q+1.5,.18,0,10); krizz(q+.03,q+1.5,.18,.5,8)
q=S('13.4')
for k in range(3): z=q+.18+.30*k; X.add(z,step(80),.62); X.add(z,metall(680,.22),.20); X.add(z+.01,thud(.2,68),.52); D.add(z,impact(.7,52,.1),.16)
q=wd('13',5)-.02; X.add(q,rec('schwert_395264',0,.66,1.0,pk=.6),.42,-.4); X.add(q+.05,rec('schwert_395264',0,.66,1.12,pk=.6),.34,.4); X.add(q+.02,whoosh(.2,True),.24); [D.add(q+.10+.07*k,ting(93+[0,4,7][k],1.1),.26,(-.5,0,.5)[k]) for k in range(3)]; D.add(q+.1,shimmer(1.2,90),.16)
# 14: wie Kartoffelchips
q=wd('14',1)-.10; X.add(S('14')-.02,rec('papier_426815',.1,.9,1.1,lo=500,pk=.5),.34,.3); X.add(q,whoosh(.34,True,300,2600),.34,-.3); X.add(q+.02,hoch(.34,380,1050),.16,-.2)
KN=lambda z,g: (X.add(z,rec('kauen_400504',.12,.66,.92,lo=300,pk=.6),g),X.add(z,metall(520,.16),g*.34),X.add(z,thud(.12,130),g*.5))
[KN(q+.42+.37*k,.62-.05*k) for k in range(2)]; X.add(q+.42,thud(.3,74),.42); [KN(S('14x')+.08+.36*k,.56) for k in range(3)]
q=L['14']['t1']+.10; X.add(q,rec('lachen_399762',.12,.98,.82,pk=.7),.80); D.add(q,rec('lachen_399762',.12,.98,.82,pk=.6),.24); X.add(q+.04,metall(900,.4),.20,-.3); X.add(q+.62,scheppern(.7,560),.34,-.6)
# 15: hinter dem Tisch
q=S('15'); D.add(q+.05,rec('loewe_185069',11.38,13.4,.9,pk=.5),.30); D.add(q+.1,flamme(2.4),.16); X.add(q+.1,klapper(1.0),.05,-.4); D.add(S('15.5')+.1,rec('loewe_185069',7.52,9.28,.95,pk=.5),.20)
q=wd('15',8)-.15; [X.add(q+o,creak(.24),.13,p) for o,p in ((.02,-.5),(.16,-.2),(.30,.1))]; krizz(S('15.5')+.05,q+1.0,.12,.5,7); X.add(q+1.10,quietsch(.10,900),.08,.5); D.add(q+.05,impact(1.4,40,.03),.18)
# 16: Oh no.
q=wd('16',1)-.03; D.add(q,impact(1.6,38,.1),.42); X.add(L['16']['t1']+.16,gulp(),.34); [D.add(L['16']['t1']+.22+.42*k,heart(),.40) for k in range(1)]
# 17: der beste Ritter
q=S('17'); krizz(q+.02,q+2.35,.34,-.2,12); [X.add(q+a,tick(900+200*k),.22,-.3) for k,a in enumerate((.62,1.44,2.02))]; q=wd('17',6)-.10; X.add(q,rec('schreck_414213',.48,.84,1.05,pk=.5),.20,.3); X.add(q+.20,rec('schreck_414213',.48,.84,.86,pk=.5),.16,.5)
# 18: Gary
q=S('18'); X.add(q-.16,whoosh(.18,True),.30); X.add(q,pop(320,1050,.12),.44); X.add(q,poof(.35),.26); D.add(q+.02,shimmer(1.1,88),.28); D.add(q,impact(1.1,50,.1),.24); q+=.62; X.add(q,runter(.24,1000,330),.32,.2); X.add(q+.16,boing(),.42,.2); X.add(q+.17,quietsch(.10,430),.18,.2)
# 19: Hi. I'm Gary.
[X.add(S('19')+.06+.285*k,tuch(.13),.16,-.3) for k in range(6)]; X.add(L['19']['t1']+.14,pop(500,900),.14)
# 20: der Weg zum Drachen
q=S('20'); tapsen(q+.02,q+2.55,4.14,.62,(-.7,-.25)); [X.add(q+.02+.2416*k,quietsch(.06,900+(k%2)*140),.07,-.6+.03*k) for k in range(10)]; D.add(q+.1,rec('loewe_185069',.38,2.26,.72,pk=.5),.40); X.add(q+1.55,rec('loewe_185069',15.94,17.48,.74,pk=.5),.42,.3); X.add(q+1.6,creak(.9),.10,.4); D.add(q+2.6,impact(1.5,36,.03),.34); [D.add(q+.1+.62*k,heart(),.22+.03*k) for k in range(5)]
# 21: Boo. (und dann Stille)
q=wd('21',0); X.add(q,tuch(.16),.26,-.3); X.add(q,pop(700,1500,.07),.16,-.3); X.add(q+.25,patsch(),.14,-.3); X.add(q+.70,boing(),.12,-.3); X.add(q+1.02,tick(1700),.22,.3); D.add(q+.72,grille(.42),.05,.5)
q=S('21b'); X.add(q+.30,tick(1700),.26); X.add(q+.45,prust(.38),.42); X.add(q+.50,quietsch(.30,360),.12); LA=57.02
kl=lambda a,b,k,pk=.6: rec('lachen_434108',a,b,k,lo=180,pk=pk,r=.12)
X.add(LA-.02,poof(.4),.55); X.add(LA,whoosh(.5,False,300,3200),.46); D.add(LA,impact(1.4,44,.25),.36); X.add(LA+.02,kl(.02,1.62,1.06),.80); D.add(LA+.02,kl(.02,1.62,1.06),.16); X.add(LA+.03,kl(.02,1.10,.62),.26); X.add(LA+.05,zettel_(.7,15),.22,-.6)
# 22: er kugelt sich
q=S('22'); X.add(q+.02,kl(1.62,3.18,1.04),.42); X.add(q+1.30,kl(3.30,4.10,1.04),.42); [ (X.add(q+.12+.2416*k,thud(.2,58),.34,(-1)**k*.3),D.add(q+.12+.2416*k,impact(.5,46,.05),.10)) for k in range(5)]
for k,(o,p) in enumerate(((.05,-.5),(.30,.5),(.55,0))): X.add(q+o,pop(260+60*k,820+120*k,.11),.44,p*.4); X.add(q+o+.03,whoosh(.4,False,500,2600),.14,p); X.add(q+o+.46,metall(620+90*k,.34),.34,p); X.add(q+o+.46,thud(.2,86),.44,p)
q=S('22.6'); o=wd('22',9)-.05; [X.add(q+a,flamme(.16,.02),g,0) for a,g in ((0,.50),(.17,.42),(.33,.34),(.48,.24),(.60,.16))]; X.add(o,rec('zisch_405754',.92,1.70,1.15,lo=900,pk=.5),.46); X.add(o,poof(.45),.44); X.add(o+.10,runter(.30,760,190),.26); X.add(o+.62,peep(1150,.11),.14); X.add(o+.86,kl(4.10,4.62,1.10),.30)
# 23: das wuetende Gesicht
q=wd('23',4)-.05; lauf_(q+.02,q+.7,.13,.13,(0,.8),110); lauf_(q+.06,q+.7,.14,.12,(0,-.8),120); X.add(S('23')+1.98,tropf(700),.26); D.add(S('23')+1.98,tropf(700),.10)
# 24: Idee
q=wd('24',4)-.04; D.add(q,ting(88,1.4),.34); D.add(q+.07,ting(95,1.4),.26); D.add(q+.03,shimmer(1.2,90),.22); X.add(q,pop(520,1250),.20)
# 25: jemand hat ihn so gemalt
D.add(S('25')+.05,glow(1.25,69),.20); D.add(S('25')+1.28,tropf(620),.16); q=S('25.4'); X.add(q-.08,rever(.0) if 0 else whoosh(.3,True,300,3000),.16); X.add(q+.10,borste(.52),.62,-.3); X.add(q+.80,borste(.52),.66,.3); D.add(q+.60,impact(1.0,46,.05),.22); D.add(q+1.32,impact(1.8,38,.06),.40); X.add(q+1.32,rec('loewe_185069',4.0,5.0,.8,pk=.5),.22)
# 25b: alle rennen weg
q=wd('25b',2)-.12; far=lambda x: filt(x,'low',2300)*1.25; D.add(q,far(rec('frauschrei_384213',1.94,3.30,1.0,lo=300,pk=.5)),.22,.5); D.add(q+.2,far(rec('schrei_166157',.68,2.0,1.1,lo=250,pk=.5)),.14,.4); lauf_(q+.02,q+1.5,.07,.14,(.2,.7),130); X.add(S('25b')+.08,tuch(.24),.12,.2); X.add(L['25b']['t1']+.08,seufz(.75,240),.42,-.2); D.add(L['25b']['t1']+.08,seufz(.75,240),.12,-.2)
# 26: radieren und neu malen
X.add(S('26')+.10,rubbel(.66),.62,.2); X.add(S('26b')+.05,rubbel(.58),.62,-.2); [X.add(a,poof(.2),.12,p) for a,p in ((S('26')+.74,.2),(S('26b')+.62,-.2))]
q=S('26c'); X.add(q+.10,scrib(.72)*1.7+rubbel(.72,3)*.12,.60); X.add(q+.92,scrib(.25)*1.6,.56,-.3); X.add(q+1.20,scrib(.25)*1.6,.56,.3); D.add(q+.86,ting(86,.9),.16); D.add(q+1.18,ting(90,.9),.16); D.add(q+1.46,ting(93,1.2),.20); D.add(q+.1,shimmer(1.4,86),.12)
# 27: Hi. I'm Kevin.
q=S('27'); X.add(q-.12,whoosh(.2,True),.22); D.add(q,impact(1.2,50,.05),.20); D.add(q+.02,shimmer(1.6,88),.24); [X.add(q+.2+.285*k,tuch(.15),.12,-.4) for k in range(7)]; [pp(q+1.36+.13*k,5+2*k,.22,(-.3,.3,0,.4)[k]) for k in range(4)]
# 28: Schlange
q=S('28'); krizz(q+.02,q+2.4,.16,-.5,9); [X.add(q+.2+.5*k,zettel_(.24,12),.14,-.4+.25*k) for k in range(4)]; X.add(q+1.0,gicker(420,4),.10,.2); X.add(q+1.75,ente_() if 0 else quietsch(.12,760),.08,.5); jubel(q+1.6,10,.5,.05)
# 29: Rennen
q=S('29'); e=S('30'); JB=rec('jubel_397434',2,12.5,1.0,lo=200,pk=.5,r=.6); A.add(q-.05,JB[:int((S('30e')-q+.4)*SR)]*np.interp(np.arange(int((S('30e')-q+.4)*SR))/SR,[0,.15,e-q-.1,e-q+.1,S('30e')-q,S('30e')-q+.4],[0,.8,1.1,1.3,.9,0]),.20)
galopp(q,e,.30,(-.1,.1),2.05,600); galopp(q+.08,e,.24,(.2,.3),2.15,500); galopp(q+.15,e,.24,(-.3,-.2),1.95,680); z=q+1.05
[X.add(q_,huf(420+80*(k%3)),.24+.20*min(1,k/10),-.8+1.8*min(1,k/22)) for k,q_ in enumerate(np.arange(z-.6,z+1.5,.062))]; X.add(z,riser_(.8,160,900),.20,-.5); X.add(z+.62,whoosh(.55,False,500,6000),.56,.2); X.add(z+1.05,slide(500,1700,.24),.16,.7)
# 30: Oh. That's why.
q=S('30'); [X.add(q+a,pop(200,700,.1),.26,p) for a,p in ((.02,-.5),(.12,.5),(.62,.2))]; X.add(q+.04,konf() if 'konf' in globals() else poof(.4),.2); X.add(q+.02,huf(380),.24); X.add(L['30']['t1']+.10,wieher(.55),.12); D.add(L['30']['t1']+.05,ting(91,1.1),.18)
q=S('30e'); X.add(q-.12,whoosh(.2,True),.24); X.add(q,poof(.3),.24); X.add(q,pop(300,1050,.12),.36); D.add(q,impact(1.4,46,.1),.32); D.add(q+.02,shimmer(1.8,86),.26); jubel(q+.05,20,.6,.07); [X.add(q+.3+.285*k,tuch(.12),.08,-.4) for k in range(7)]
X.add(END-.92,rec('kuh_233133',.84,1.96,1.27,pk=.62,r=.10),.80,.3)
