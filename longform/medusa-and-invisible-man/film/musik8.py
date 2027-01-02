# Eigene Musik fuer den Medusa-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  musik8.py [stueck ...]
# EIN Lied im ganzen Film: die Melodie, die Mama durch ihre Zahnluecke pfeift. 7/8 (3+2+2), griechisch gezupft. Als Wiegenlied wird sie 3/4, als Marsch 4/4,
# im Spiegel laeuft sie RUECKWAERTS, und fuer den unsichtbaren Papa fehlt jeder dritte Ton.
import sys,os,re
from mus_lib import *
CELE,ACC,CLEAN,GLASS,WHIS,HARPS,REC,MUTEG,FID,DUL,MAN_,CFAG,BKL,MUTET,HRM=8,21,27,92,78,6,74,28,110,15,25,70,71,59,22
HIJ=[0,1,4,5,7,8,10]; SKA=dict(ion=ION,aeo=AEO,dor=DOR,hm=HM,hij=HIJ,mix=[0,2,4,5,7,9,10])
# Melodie: (Stufe, Beginn in Achteln 0-7, Dauer) je Takt
A_=[[(4,0,2),(5,2,1),(4,3,2),(2,5,2)],[(4,0,3),(7,3,2),(5,5,2)],[(4,0,2),(5,2,1),(4,3,1),(2,4,1),(1,5,2)],[(2,0,3),(0,3,4)],
    [(4,0,2),(5,2,1),(4,3,2),(2,5,2)],[(4,0,3),(7,3,2),(9,5,2)],[(8,0,2),(7,2,1),(5,3,2),(6,5,2)],[(7,0,7)]]
B_=[[(7,0,2),(8,2,1),(9,3,2),(8,5,2)],[(7,0,3),(5,3,4)],[(5,0,2),(6,2,1),(7,3,2),(6,5,2)],[(5,0,3),(4,3,4)],
    [(4,0,2),(5,2,1),(7,3,2),(5,5,2)],[(4,0,2),(5,2,1),(4,3,2),(2,5,2)],[(1,0,2),(2,2,1),(4,3,2),(1,5,2)],[(0,0,7)]]
HA={'A':[0,0,4,0,0,5,4,0],'B':[0,3,3,0,3,0,4,0]}; HH={4:1,5:0}
rueck=lambda M:[[(k,7-a-d,d) for k,a,d in reversed(b)] for b in reversed(M)]      # Spiegel: die Melodie von hinten
unt=lambda p,o=45: p if p<=o else p-12
POSI={'7':lambda p:p*.5,'3':lambda p:(0,.34,.67,1,1.5,2,2.5,3)[p],'4':lambda p:(0,.5,1.5,2,2.5,3,3.5,4)[p]}; TAKT={'7':3.5,'3':3.,'4':4.}; GRU={'7':(0,1.5,2.5),'3':(0,1.,2.),'4':(0,2.,3.)}
def lied(name,bpm,form='A',m='7',sc='ion',root=67,solo=MAN_,ok=0,zwei=None,zok=-1,drei=None,dok=0,beg=PIZ,muster='tanz',st=0.,bass=BASS,chor=0,horn=0,perc=None,v=70,vb=46,leg=.9,room=.6,lev=.52,intro=1,ende=1,wach=0.,ab=1,dab=1,gegen=None,loch=0,spiegel=0,schluss=None,vib=0):
    s=Song(bpm); S_=SKA[sc]; Hb=TAKT[m]; G3=GRU[m]; X=POSI[m]; hij=sc=='hij'; cm=(lambda g: HH.get(g,g)) if hij else (lambda g:g)
    solo is not None and s.inst(0,solo,106,54,74); beg is not None and s.inst(1,beg,88,42,70); s.inst(2,SLO,74,64,112); bass is not None and s.inst(3,bass,96,64,44); zwei is not None and s.inst(4,zwei,96,80,80); chor and s.inst(5,CHO,62,64,122); horn and s.inst(6,HORN,84,40,100); drei is not None and s.inst(7,drei,88,68,90); gegen is not None and s.inst(8,gegen,84,30,96); perc and s.inst(9,0,80,64,42)
    C=[0]*intro; F_=[]
    for q in form: F_.append((len(C),q)); C+=[cm(g) for g in (list(reversed(HA[q])) if spiegel else HA[q])]
    lo,mi=root-36,root-12
    for i,g in enumerate(C):
        T=i*Hb; g=tief(g); h=min(1.3,.80+i*wach) if wach else 1.; w=lambda q,k,d,u=1.,o=lo+12: s.n(1,tj(T+q),deg(S_,o,g+k),d,hu(vb*u*h)); one=i%2==0; ak=ch(S_,mi,g)
        if beg is not None:
            if muster=='tanz': [s.n(1,tj(T+q,.006),p,.28,hu(vb*u*h)) for q,u in ((G3[1],1.),(G3[2],.84)) for p in ak]; w(0,0,.45,1.2)
            elif muster=='schrumm': [s.n(1,tj(T+q,.004)+j_*.014,p,d_,hu(vb*u*h)) for q,u,d_ in ((0,1.12,.9),(G3[1],.9,.6),(G3[2],.8,.6),(G3[2]+.5,.55,.3)) for j_,p in enumerate(ak+[deg(S_,mi,g+7)])]
            elif muster=='zupf': n_=int(Hb*2); [w(k_*.5,k,1.4,1.14 if k_*.5 in G3 else .88) for k_,k in enumerate((0,4,7,9,7,11,9,7)[:n_])]
            elif muster=='wiege': [w(q,k,1.9,1.1 if q==0 else .9) for q,k in zip(G3,((0,4,9),(0,7,11))[i%2])]
            elif muster=='still' and one: [w(q,k,2*Hb-.1) for q,k in ((0,0),(.09,4),(.18,9),(.27,11))]
            elif muster=='schleich': w(0,0,.28,1.1); w(G3[1],4,.22,.8); w(G3[2],(2,3)[i%2],.2,.7)
            elif muster=='marsch': w(0,0,.4,1.15); w(G3[1],4,.35,.95); [s.n(1,tj(T+q,.005),p,.18,hu(vb*u*h)) for q,u in ((Hb/4,.85),(Hb*3/4,.9),(Hb*3/4+.5,.6)) for p in ak]
            elif muster=='klopf': [s.n(1,tj(T+k_*.5,.004),p,.24,hu(vb*(1.1 if k_*.5 in G3 else .7)*h)) for k_ in range(int(Hb*2)) for p in (ak[0]-12 if k_*.5 in G3 else ak[0],ak[1+k_%2])]
            elif muster=='trem' and one: [s.n(1,T,p,2*Hb-.05,hu(vb*h)) for p in ak]
        if st and (one or C[i]!=C[i-1]): a=(30+min(i,24)*.5)*st*h; [s.n(2,T,p,(2*Hb if one and i+1<len(C) and C[i+1]==C[i] else Hb)-.03,hu(a,2)) for p in ak]
        if horn: s.n(6,T,deg(S_,mi,g+4),Hb-.04,hu((42+min(i,20)*.5)*horn*h,2)); s.n(6,T,deg(S_,mi,g+2),Hb-.04,hu((38+min(i,20)*.5)*horn*h,2))
        if chor and i>=intro: [s.n(5,T,p,Hb-.02,hu((36+min(i,24)*.6)*chor*h,2)) for p in ch(S_,root,g,(0,2))]
        if bass is not None:
            r=unt(deg(S_,lo,g)); lang=muster in ('zupf','wiege','still','trem'); s.n(3,tj(T),r,Hb*.92 if lang else .6,hu((58 if lang else 74)*h)); (not lang) and s.n(3,tj(T+G3[2] if m!='4' else T+2),unt(deg(S_,lo,g+4)),.45,hu(56*h))
        if perc:
            a,b,c_=G3; K_={'klick':((0,76,34),(b,77,22),(c_,77,18)),'uhr':tuple((q,(76,77)[int(q)%2],20) for q in range(int(Hb))),'tamb':((0,54,46),(.5,54,16),(1.,54,22),(b,54,38),(b+.5,54,16),(c_,54,34),(c_+.5,54,18)),'daff':((0,64,66),(1.,62,34),(b,63,52),(c_,63,46),(c_+.5,62,30),(0,54,30),(b,54,24),(c_,54,24)),
              'gross':((0,36,66),(b,38,40),(c_,38,46),(0,54,36),(b,54,30),(c_,54,30),(.5,42,18),(1.,42,24),(b+.5,42,18),(c_+.5,42,22))+(((0,49,48),) if i%16==intro else ()),'marsch':((0,36,64),(1.,38,54),(2.,36,54),(3.,38,58),(3.5,38,34)),'snare':((0,38,48),(.5,38,20),(.75,38,24),(1.,38,38),(1.5,38,22),(2.,38,44),(2.75,38,24),(3.,38,40),(3.5,38,26)),'finger':((1.,39,20),(3.,39,24))}[perc]
            [s.n(9,tj(T+q,.005),k,.2,hu(u*h,3)) for q,k,u in K_]
    z=0
    for j,(i0,q) in enumerate(F_):
        N_={'A':A_,'B':B_}[q]; N_=rueck(N_) if spiegel else N_; vv=v+j*2*(1.6 if wach else .6)
        for b,takt in enumerate(N_):
            for k,a,d in takt:
                t=(i0+b)*Hb+X(a); D=(X(a+d)-X(a))*leg; z+=1; weg=loch and z%loch==0
                if solo is not None and not weg: s.n(0,tj(t,.007),deg(S_,root+12*ok,k),D,hu(vv)); vib and d>=3 and s.n(0,t+D*.5,deg(S_,root+12*ok,k+1),.07,vv-22)
                if weg: s.inst(9,0,80,64,42); s.n(9,t,77,.1,46)
                zwei is not None and j>=ab and s.n(4,tj(t,.012),deg(S_,root+12*ok+12*zok,k),D,hu(vv-10)); drei is not None and j>=dab and s.n(7,tj(t,.012),deg(S_,root+12*ok+12*dok,k+2),D,hu(vv-16))
            gegen is not None and j>=ab and s.n(8,(i0+b)*Hb+(0 if b%2 else G3[1]),deg(S_,root-12,tief(C[i0+b])+(9,7,11,9,7,9,11,7)[b]),Hb*.8,hu(vv-14))
    T=len(C)*Hb
    if ende: beg is not None and [s.n(1,T+i*.07,p,4.5,vb) for i,p in enumerate(deg(S_,lo+12,k) for k in (0,4,7,9,11))]; st and [s.n(2,T,p,4.5,34*st) for p in ch(S_,mi,0)]; bass is not None and s.n(3,T,unt(deg(S_,lo,0)),3,58); solo is not None and s.n(0,T,deg(S_,root+12*ok,7),3.2,v-8)
    schluss and schluss(s,T); s.save(name,room,lev)
# ------------------------------------------------ a-c: die Familie, die man nicht sieht
def foto8(): lied('foto8',132,'ABA',solo=MAN_,ok=1,zwei=KLA,zok=-1,beg=PIZ,muster='tanz',perc='klick',v=78,vb=46,leg=.8,room=.5,lev=.42,ab=1)      # das Familienfoto: trocken, gezupft
def find8():      # bis Donnerstag weisst du es: Uhr, tiefe Saiten, der Liedanfang in Moll. 120
    s=Song(120); s.inst(0,BKL,106,56,70); s.inst(1,TREM,76,64,104); s.inst(2,CB,104,64,60); s.inst(3,DUL,88,80,90); s.inst(9,0,76,64,46)
    for b in range(8):
        T=b*4; s.n(2,T,28 if b<6 else 29,3.9,hu(56+b*4)); [s.n(1,T,p,3.98,hu(28+b*6)) for p in ((52,59),(52,59),(52,58),(53,59),(52,59,64),(52,58,64),(53,59,65),(54,60,63,66))[b]]; [s.n(9,T+q,(76,77)[int(q)%2],.1,hu(20+b*3,2)) for q in range(4)]; b>5 and [s.n(9,T+q*.5,38,.1,18+b*3+q*4) for q in range(8)]
        b%2==0 and [s.n(0,tj(T+a),deg(HM,52,k),d,hu(74)) for k,a,d in ((4,0,.9),(5,1,.4),(4,1.5,.9),(2,2.5,1.4))]; b%2==1 and [s.n(3,T+2+i*.25,deg(HM,76,k),.5,42+b*2) for i,k in enumerate((7,5,4,2,1,0))]
    s.save('find8',.66,.6)
def mama8(): lied('mama8',138,'ABAB',sc='hij',root=64,solo=KLA,ok=0,zwei=DUL,zok=1,beg=DUL,muster='schrumm',bass=BASS,perc='daff',v=82,vb=44,leg=.9,room=.52,lev=.46,ab=1,vib=1,wach=.006)      # Medusa: Klarinette, Hackbrett, Trommel
def salon8():      # Friseur: Fahrstuhlmusik, viel zu freundlich. 126
    lied('salon8',126,'AB',m='4',root=65,solo=VIB,ok=1,beg=CLEAN,muster='tanz',st=.5,bass=BASS,perc='finger',v=62,vb=40,leg=.9,room=.6,lev=.55,intro=0)
def held8(): lied('held8',118,'AB',m='4',sc='hij',root=62,solo=TRP,ok=0,zwei=POS,zok=-1,beg=BR,muster='marsch',bass=TUB,perc='marsch',v=88,vb=48,leg=.8,room=.62,lev=.56,intro=1,ab=0,horn=.8)      # die Helden
def schal8(): lied('schal8',104,'A',m='3',solo=REC,ok=1,beg=HARP,muster='wiege',st=.7,bass=None,v=62,vb=40,room=.78,lev=.72,intro=0,ende=1)      # sie strickt Schals
def papa8(): lied('papa8',124,'ABA',m='4',root=65,solo=CELE,ok=1,zwei=FAG,zok=-2,beg=PIZ,muster='schleich',bass=BASS,perc='klick',v=76,vb=50,leg=.6,room=.55,lev=.48,loch=3,ab=1)      # der unsichtbare Papa: jeder dritte Ton fehlt
def raetsel8(): lied('raetsel8',112,'AB',sc='dor',root=62,solo=BKL,ok=0,beg=MAR,muster='schleich',bass=PIZ,perc='klick',v=78,vb=46,leg=.55,room=.55,lev=.5,intro=1)      # manchmal ist er ein bisschen seltsam
# ------------------------------------------------ d-e: die Insel; wie Sonntagmorgen
def insel8(): lied('insel8',84,'AB',m='3',sc='aeo',root=69,solo=OBO,ok=0,beg=HARP,muster='zupf',st=1.1,bass=CB,v=66,vb=44,room=.9,lev=.88,leg=.96,intro=1,horn=.5)
def warte8():      # sie wartet auf das Geraeusch. 66
    s=Song(66); s.inst(0,TREM,70,64,112); s.inst(1,PIZ,100,64,70); s.inst(2,GLASS,50,64,124)
    for b in range(4): T=b*4; [s.n(0,T,p,4,hu(26+b*7)) for p in ((57,64),(57,63),(57,63,64),(56,57,63,64))[b]]; [s.n(1,T+q,33 if q<2 else 32,.4,hu(58-b*6)) for q in (0,2)]; s.n(2,T,76+b%2,4,26)
    s.save('warte8',.88,.84)
def bleibt8(): lied('bleibt8',118,'ABA',m='3',root=67,solo=KLA,ok=0,zwei=VIO,zok=1,beg=ACC,muster='tanz',st=1.,bass=CB,v=72,vb=34,room=.74,lev=.68,leg=.97,intro=1,ab=1,gegen=CLO,wach=.006)      # und dann blieb er
def sonntag8(): lied('sonntag8',76,'AB',m='3',root=65,solo=PNO,ok=0,beg=PNO,muster='wiege',st=.9,bass=None,v=58,vb=32,room=.9,lev=.87,leg=1.,intro=0,zwei=CLO,zok=-1,ab=1)      # wie Sonntagmorgen
# ------------------------------------------------ f-g: Schule, der Plan, das Mehl
def schule8(): lied('schule8',146,'ABAB',root=72,solo=REC,ok=0,zwei=XYL,zok=0,beg=GIT,muster='schrumm',bass=BASS,perc='tamb',v=74,vb=44,leg=.78,room=.48,lev=.4,ab=1)
def tuete8(): lied('tuete8',60,'A',m='3',sc='aeo',root=69,solo=PNO,ok=0,beg=PNO,muster='still',st=.7,bass=None,v=52,vb=28,room=.92,lev=.9,leg=1.,intro=0)      # du hast eine Papiertuete und einen Hut
def plan8(): lied('plan8',126,'ABAB',m='4',sc='hm',root=64,solo=FAG,ok=-1,zwei=PIC,zok=2,beg=PIZ,muster='schleich',bass=BASS,perc='klick',v=82,vb=54,leg=.55,room=.52,lev=.46,ab=1,wach=.012)      # Farbe, Dampf, Mehl
def mehl8(): lied('mehl8',70,'AB',m='3',root=65,solo=CELE,ok=1,beg=HARP,muster='zupf',st=1.3,bass=CB,chor=.8,v=60,vb=38,room=.92,lev=.9,leg=1.,intro=1)      # da steht dein Papa
# ------------------------------------------------ h-j: er ist blind; niemand weiss, wie jemand aussieht
def still8():      # er laechelt den Kuehlschrank an. 54
    s=Song(54); s.inst(0,PNO,84,60,112); s.inst(1,GLASS,54,64,124); s.inst(2,SLO,52,64,120)
    for b,(g,n) in enumerate(((0,4),(5,7),(3,5),(4,4),(0,2),(5,4),(1,1),(4,-1))): T=b*3; s.n(0,tj(T),deg(AEO,69,n),2.8,hu(48)); s.n(0,tj(T+.06),deg(AEO,45,tief(g)),2.8,hu(34)); b%2 and s.n(0,tj(T+2),deg(AEO,81,n+2),1.,hu(30)); s.n(1,T,deg(AEO,57,tief(g)+4),3,28); [s.n(2,T,p,2.98,hu(26,2)) for p in ch(AEO,57,tief(g))]
    s.save('still8',.92,.9)
def auge8(): lied('auge8',120,'AB',sc='dor',root=65,solo=VIB,ok=0,beg=MAR,muster='zupf',st=.5,bass=BASS,perc='klick',v=58,vb=44,room=.66,lev=.6,leg=.9,intro=1)      # wie Licht im Auge stehen bleibt
def versteh8(): lied('versteh8',80,'A',m='4',sc='aeo',root=62,solo=CLO,ok=0,beg=STR,muster='klopf',st=1.3,bass=CB,v=72,vb=34,room=.86,lev=.82,leg=.98,intro=1,wach=.045,horn=.9,chor=.6)      # die Zeitung. Das Licht. Die vierzehn Stufen.
def boden8(): lied('boden8',74,'AB',m='3',root=65,solo=CLO,ok=-1,beg=HARP,muster='wiege',st=1.,bass=None,v=68,vb=38,room=.9,lev=.87,leg=1.,intro=1,zwei=PNO,zok=1,ab=1)      # auf dem Kuechenboden im Mehl
def spiegel8(): lied('spiegel8',66,'AB',m='3',sc='aeo',root=64,solo=MBOX,ok=2,beg=GLASS,muster='trem',st=.6,bass=CB,perc='uhr',v=56,vb=34,room=.92,lev=.9,leg=1.,intro=1,ende=1)      # kein einziger Spiegel im Haus
# ------------------------------------------------ k-l: der Held, der das Buch gelesen hat
def drohn8():      # das Gartentor. 60
    s=Song(60); s.inst(0,TREM,78,64,108); s.inst(1,CB,108,64,70); s.inst(2,TIM,100,64,90); s.inst(3,DUL,70,84,110)
    for b in range(5): T=b*4; s.n(1,T,28,4,hu(62+b*5)); [s.n(0,T,p,4,hu(26+b*8)) for p in ((52,),(52,53),(52,53,59),(52,53,58,59),(52,53,58,59,64))[b]]; s.n(2,T,40,1.5,hu(44+b*8)); b>1 and [s.n(3,T+2+i*.12,p,.8,36+b*3) for i,p in enumerate((76,77,83))]
    s.save('drohn8',.84,.8)
def perseus8(): lied('perseus8',106,'AB',m='4',sc='hij',root=62,solo=TUB,ok=-2,zwei=OBO,zok=2,beg=PIZ,muster='marsch',bass=TUB,perc='snare',v=90,vb=46,leg=.7,room=.62,lev=.56,intro=1,ab=1,wach=.02)      # rueckwaerts durch den Garten
def schlaf8(): lied('schlaf8',70,'A',m='3',root=67,solo=CELE,ok=1,beg=HARP,muster='wiege',st=.7,bass=None,v=50,vb=30,room=.92,lev=.9,leg=1.,intro=0)      # sogar die Schlangen schlafen
def kampf8():      # Donnerstag: man sieht ihn. 144
    s=Song(144); s.inst(0,STR,108,64,64); s.inst(1,BR,94,70,70); s.inst(2,TAI,112,64,64); s.inst(3,CB,110,64,46); s.inst(4,TREM,80,64,92); s.inst(5,DUL,92,40,70); s.inst(9,0,84,64,50)
    for b in range(14):
        T=b*4; g=(0,0,1,0,3,3,1,0)[b%8]; u_=.74+b*.03; [s.n(0,tj(T+i*.5,.005),deg(HIJ,40,g+(0,0,4,0,2,0,1,0)[i]),.3,hu((90 if i%2==0 else 70)*u_)) for i in range(8)]; [s.n(3,T+q,deg(HIJ,28,g),.6,hu(92*u_)) for q in (0,1.5,3)]; [s.n(2,T+q,k_,.4,hu(u*u_)) for q,k_,u in ((0,48,106),(1.5,48,86),(2.5,52,70),(3,48,94))]; [s.n(4,T,p,3.98,hu(36+b*3)) for p in ch(HIJ,64,g)]
        b%2==0 and b>1 and [s.n(5,tj(T+a),deg(HIJ,64,k),d,hu(80)) for k,a,d in ((4,0,.9),(5,1,.4),(4,1.5,.9),(2,2.5,1.2))]; b%4==3 and [s.n(1,T+q,p,.5,hu(92)) for q in (0,.75) for p in ch(HIJ,52,g)]
    s.save('kampf8',.64,.58)
def dunkel8():      # jetzt sieht niemand etwas. Nur Bass, Finger und eine gestopfte Trompete. 100
    s=Song(100); s.inst(0,BASS,116,64,40); s.inst(1,MUTET,84,80,80); s.inst(2,VIB,62,40,90); s.inst(9,0,84,64,50); W_=[(0,0),(1,2),(2,4),(2.5,5),(3,4)]
    for b in range(10): T=b*4; g=(0,0,3,0,4,0,3,0,0,0)[b]; [s.n(0,tj(T+q),deg(DOR,38,tief(g)+k),.8 if q<2 else .45,hu(92 if q==0 else 74)) for q,k in W_]; [s.n(9,T+q,39,.1,hu(34)) for q in (1,3)]; [s.n(9,T+q,42,.1,hu(u,2)) for q,u in ((0,18),(.66,12),(1,22),(1.66,12),(2,18),(2.66,12),(3,22),(3.66,14))]; b%2==0 and b>1 and [s.n(1,tj(T+a),deg(DOR,62,k),d*.8,hu(66)) for k,a,d in ((4,0,1.5),(5,1.5,.5),(4,2,1.),(2,3,1.))]; b%4==1 and [s.n(2,T+2,p,2.5,36) for p in (65,69,72,76)]
    s.save('dunkel8',.6,.55)
# ------------------------------------------------ m-o: ihr Gesicht
def gesicht8(): lied('gesicht8',72,'ABA',m='3',root=65,solo=VIO,ok=0,zwei=FLO,zok=1,beg=HARP,muster='zupf',st=1.6,bass=CB,chor=1.3,horn=.8,v=72,vb=44,room=.92,lev=.89,leg=1.,intro=1,gegen=CLO,wach=.012)      # und da ist eine Frau
def wusste8(): lied('wusste8',116,'AB',root=65,solo=KLA,ok=-1,zwei=FLO,zok=1,beg=PIZ,muster='tanz',st=.6,bass=BASS,perc='klick',v=76,vb=46,leg=.84,room=.6,lev=.54,intro=0)      # sie wusste es
def erzaehl8(): lied('erzaehl8',132,'ABAB',root=67,solo=MAN_,ok=1,zwei=WHIS,zok=0,drei=ACC,dok=-1,beg=GIT,muster='schrumm',st=.6,bass=BASS,perc='tamb',v=78,vb=44,leg=.9,room=.58,lev=.5,ab=1,dab=2,wach=.008)      # du erzaehlst es ihnen; ihr Pfeifen
# ------------------------------------------------ p-q: du hast sie die ganze Zeit getragen
def beide8(): lied('beide8',92,'AB',m='3',root=65,solo=VIO,ok=0,zwei=HORN,zok=-1,drei=FLO,dok=1,beg=HARP,muster='zupf',st=1.6,bass=CB,chor=1.2,horn=.9,v=78,vb=46,room=.86,lev=.82,leg=.99,intro=0,ab=0,dab=1,wach=.018)
def suppe8(): lied('suppe8',112,'A',m='4',sc='mix',root=65,solo=TUB,ok=-2,zwei=KLA,zok=2,beg=PIZ,muster='marsch',bass=TUB,perc='klick',v=86,vb=46,leg=.6,room=.55,lev=.48,intro=0,ab=0)      # Suppe im Schirmstaender
def waechter8(): lied('waechter8',80,'AB',m='3',sc='dor',root=62,solo=OBO,ok=0,beg=HARP,muster='zupf',st=1.3,bass=CB,chor=1.1,v=70,vb=46,room=.9,lev=.88,leg=.98,intro=1,horn=.9,wach=.016)      # ihr Gesicht ueber der Tuer
def umkehr8(): lied('umkehr8',88,'AB',m='3',root=67,solo=CELE,ok=1,zwei=FLO,zok=0,beg=HARP,muster='zupf',st=1.2,bass=CB,chor=.8,v=64,vb=42,room=.9,lev=.87,leg=.98,intro=1,spiegel=1,ab=1,wach=.016)      # im Spiegel ist alles rueckwaerts: das Lied auch
def bus8(): lied('bus8',150,'ABAB',root=65,solo=KLA,ok=0,zwei=TRP,zok=0,beg=BR,muster='tanz',bass=TUB,perc='gross',v=84,vb=46,leg=.8,room=.55,lev=.48,ab=1,horn=.7)      # 31 verlegene Helden
def neu8(): lied('neu8',100,'AB',m='3',root=67,solo=VIO,ok=0,zwei=KLA,zok=0,drei=FLO,dok=1,beg=HARP,muster='zupf',st=1.7,bass=CB,chor=1.3,horn=1.,v=80,vb=48,room=.84,lev=.8,leg=.98,intro=0,ab=0,dab=0,gegen=CLO,wach=.014,perc=None)      # das neue Familienfoto
def ende8(): lied('ende8',146,'ABABA',root=67,solo=MAN_,ok=1,zwei=KLA,zok=-1,drei=WHIS,dok=0,beg=DUL,muster='schrumm',st=.9,bass=BASS,perc='gross',v=84,vb=46,leg=.86,room=.55,lev=.48,ab=0,dab=1,horn=.8,chor=.6,intro=0)
# ------------------------------------------------ kurze Einwuerfe
def x_titel8():      # Titel: Hackbrett-Lauf, Schlag
    s=Song(150); s.inst(0,DUL,110,50,80); s.inst(1,CFAG,110,74,60); s.inst(2,KLA,104,70,70); s.inst(3,TIM,108,64,80); s.inst(4,STR,98,64,80); s.inst(5,BR,94,64,70); s.inst(9,0,92,64,60)
    for i,k in enumerate((0,1,2,3,4,5,6,7,8,9,11)): s.n(0,i*.18,deg(HIJ,64,k),.5,62+i*4); i>4 and s.n(2,i*.18,deg(HIJ,64,k),.22,70+i*3)
    t=2.; [s.n(4,t,p,1.8,104) for p in (52,59,64,68,71,76)]; [s.n(5,t,p,1.5,96) for p in (40,47,52,56)]; s.n(3,t,40,1.6,110); s.n(1,t,40,1.6,104); [s.n(0,t+j*.02,p,2,96) for j,p in enumerate((64,68,71,76,80,83))]; [s.n(9,t,k,.3,98) for k in (49,36,54)]; s.save('x_titel8',.62,.56)
def x_pfiff8():      # ihre Zahnluecke: der Liedanfang, gepfiffen
    s=Song(132); s.inst(0,WHIS,118,64,84)
    for k,a,d in A_[0]+[(x,y+7,z) for x,y,z in A_[1]]: s.n(0,a*.5,deg(ION,79,k),d*.5*.92,92)
    s.save('x_pfiff8',.7,.6)
def x_idee8():
    s=Song(140); s.inst(0,CELE,110,60,90); s.inst(1,HARP,96,60,90); [s.n(0,i*.25,p,1.2,70+i*5) for i,p in enumerate((72,76,79,84,88))]; [s.n(1,i*.25,p-12,1.5,64) for i,p in enumerate((72,76,79,84,88))]; s.save('x_idee8',.8,.75)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and k in re.findall(r'^def (\w+8)\(',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
