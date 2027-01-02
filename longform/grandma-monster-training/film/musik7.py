# Eigene Musik fuer den Oma-Monster-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  musik7.py [stueck ...]
# EIN Lied laeuft durch den ganzen Film: das eine Lied, das sie auf der Blockfloete kann. Erst schief und nervig, dann besiegt es eine Sirene,
# dann hoert man, woher es kommt (Spieluhr, 1954: Rosie und Theo), und am Ende spielt es das ganze Orchester.
import sys,os,re
from mus_lib import *
CELE,ACC,HRM,CLEAN,ORG,GLASS,VOX,WHIS,HARPS,REC,STEEL,KALI,MUTEG,FID,DUL,MAN_,CFAG,BKL=8,21,22,27,19,92,54,78,6,74,114,108,28,110,15,25,70,71
A_=[(5,2),(4,1),(2,2),(4,1),(1,2),(2,1),(0,3),(0,1),(1,1),(2,1),(4,2),(2,1),(1,3),(0,3)]      # Achtel, 6/8, G-Dur
B_=[(7,2),(6,1),(5,2),(4,1),(5,2),(4,1),(2,3),(1,1),(2,1),(4,1),(5,2),(4,1),(2,3),(1,3)]
HA={'A':[0,0,5,5,3,0,4,0],'B':[5,3,3,0,4,3,0,4]}; MOLL={0:5,4:2,3:3,5:5,2:2}
unt=lambda p,o=45: p if p<=o else p-12
def vier_(N_):      # 6/8 -> 4/4: jede halbe Zeile (3 Achtel) wird 2 Schlaege
    o=[]; k=0; grp=[]
    for n,d in N_:
        grp.append((n,d)); k+=d
        if k==3:
            z={(2,1):(1.5,.5),(1,1,1):(.5,.5,1.),(3,):(2.,),(1,2):(.5,1.5)}[tuple(x[1] for x in grp)]; o+=[(g[0],y) for g,y in zip(grp,z)]; grp=[]; k=0
    return o
def lied(name,bpm,form='ABA',solo=KLA,ok=0,zwei=None,zok=-1,beg=PIZ,muster='tupf',st=0.,bass=None,chor=0,horn=0,perc=None,v=66,vb=46,leg=.92,moll=0,root=67,room=.6,lev=.52,intro=1,ende=1,vier=0,wach=.0,drei=None,dok=0,ab=0,gegen=None,schluss=None):
    s=Song(bpm); Hb=2. if vier else 1.5; e=Hb/3 if not vier else .5; sc=ION
    solo is not None and s.inst(0,solo,104,56,74); beg is not None and s.inst(1,beg,86,44,72); s.inst(2,SLO,72,64,112); bass is not None and s.inst(3,bass,94,64,44); zwei is not None and s.inst(4,zwei,96,78,84); chor and s.inst(5,CHO,60,64,122); horn and s.inst(6,HORN,84,40,100); drei is not None and s.inst(7,drei,88,66,92); gegen is not None and s.inst(8,gegen,84,30,96); perc and s.inst(9,0,76,64,42)
    m_=(lambda g: MOLL.get(g,g)) if moll else (lambda g: g); C=[m_(0)]*(2*intro); S_=[]
    for q in form: S_.append((len(C),q)); C+=[m_(g) for g in HA[q]]
    if form and form[-1]=='B': C[-1]=m_(4)
    lo,mi=root-36,root-12
    for i,g in enumerate(C):
        T=i*Hb; g=tief(g); h=min(1.25,.78+i*wach) if wach else 1.; w=lambda q,k,d,u=1.,o=lo+12: s.n(1,tj(T+q),deg(sc,o,g+k),d,hu(vb*u*h)); one=i%2==0
        if beg is not None:
            if muster=='tupf': w(0,0,.35,1.15 if one else .95,lo+12); [s.n(1,tj(T+q),p,.25,hu(vb*.78*h)) for q in ((e,2*e) if not vier else (1.,)) for p in ch(sc,mi,g)]
            elif muster=='jig': [s.n(1,tj(T+q),p,.2,hu(vb*u*h)) for q,u in ((0,1.1),(2*e,.8)) for p in ch(sc,mi,g)]
            elif muster=='fluss': [w(k_*e*(1 if not vier else 1),k,1.5,1.12 if k_==0 else .95) for k_,k in enumerate(((0,4,7),(9,7,4))[i%2] if not vier else ((0,4,7,9),(11,9,7,4))[i%2])]
            elif muster=='wiege': [w(k_*e,k,1.7,1.1 if k_==0 else .9) for k_,k in enumerate((0,4,9) if not vier else (0,4,9,7))]
            elif muster=='still' and one: [w(q,k,2*Hb-.1) for q,k in ((0,0),(.08,4),(.16,9))]
            elif muster=='schleich': w(0,(0,4)[i%2],.3,1.1); w(2*e if not vier else 1.,(2,3)[i%2],.25,.8)
            elif muster=='marsch': w(0,0,.4,1.15); [s.n(1,tj(T+q),p,.18,hu(vb*u*h)) for q,u in (((e,.75),(2*e,.85)) if not vier else ((1.,.95),(1.5,.6))) for p in ch(sc,mi,g)]
            elif muster=='klopf': [s.n(1,tj(T+k_*e),p,.2,hu(vb*(1. if k_==0 else .62)*h)) for k_ in range(3 if not vier else 4) for p in ch(sc,mi,g)]
        if st and one: a=(30+min(i,24)*.5)*st*h; [s.n(2,T,p,2*Hb-.03,hu(a,2)) for p in ch(sc,mi,g)]
        if st and not one and C[i]!=C[i-1]: a=(26+min(i,24)*.5)*st*h; [s.n(2,T,p,Hb-.03,hu(a,2)) for p in ch(sc,mi,g)]
        if horn: s.n(6,T,deg(sc,mi,g+4),Hb-.04,hu((42+min(i,20)*.5)*horn*h,2)); s.n(6,T,deg(sc,mi,g+2),Hb-.04,hu((38+min(i,20)*.5)*horn*h,2))
        if chor and i>=2*intro: [s.n(5,T,p,Hb-.02,hu((36+min(i,24)*.6)*chor*h,2)) for p in ch(sc,root,g,(0,2))]
        if bass is not None: r=unt(deg(sc,lo,g)); s.n(3,tj(T),r,(Hb*.92 if muster in ('fluss','wiege','still') else .5),hu(70*h if muster not in ('fluss','wiege','still') else 58*h)); muster in ('marsch',) and vier and s.n(3,tj(T+1),unt(deg(sc,lo,g+4)),.45,hu(58*h))
        if perc:
            K_={'klick':((0,76,34),(2*e,77,22)),'uhr':((0,(76,77)[i%2],20),),'jig':((0,36,60),(e,42,22),(2*e,38,40)) if one else ((0,36,44),(e,42,22),(2*e,38,46)),'schellen':((0,70,30),(e,70,18),(2*e,70,24),(0,36,44) if one else (0,37,34)),
              'marsch':((0,36,64),(1.,38,58),(1.5,38,34)) if vier else ((0,36,60),(e,38,28),(2*e,38,44)),'gross':((0,36,58),)+(((0,49,44),) if i%16==0 else ()),'snare':((0,38,46),(.5,38,20),(.75,38,24),(1,38,38),(1.5,38,22),(1.75,38,26)),'klatsch':((0,36,54),(1. if vier else 2*e,39,58))}[perc]
            [s.n(9,tj(T+q,.005),k,.2,hu(u*h,3)) for q,k,u in K_]
    for j,(i0,q) in enumerate(S_):
        N_={'A':A_,'B':B_}[q]; N_=vier_(N_) if vier else [(n,d*.5) for n,d in N_]; t=i0*Hb; vv=v+j*2*(1 if wach else .6)
        for n,d in N_:
            solo is not None and s.n(0,tj(t,.008),deg(sc,root+12*ok,n),d*leg,hu(vv)); zwei is not None and j>=ab and s.n(4,tj(t,.012),deg(sc,root+12*ok+12*zok,n),d*leg,hu(vv-10)); drei is not None and j>=ab and s.n(7,tj(t,.012),deg(sc,root+12*ok+12*dok,n+2),d*leg,hu(vv-16)); t+=d
        if gegen is not None and j>=ab:      # Gegenstimme: haelt aus, wo das Lied laeuft
            for h_ in range(8): g=C[i0+h_]; s.n(8,i0*Hb+h_*Hb+(0 if h_%2 else e),deg(sc,root-12,tief(g)+(9,7,8,9,7,8,6,7)[h_]-2),Hb*.8,hu(vv-14))
    T=len(C)*Hb; g=m_(0)
    if ende: [s.n(1 if beg is not None else 2,T+i*.10,p,4.5,vb) for i,p in enumerate(deg(sc,lo+12,tief(g)+k) for k in (0,4,7,9,11))]; st and [s.n(2,T,p,4.5,34*st) for p in ch(sc,mi,tief(g))]; bass is not None and s.n(3,T,unt(deg(sc,lo,tief(g))),3,58); solo is not None and s.n(0,T,deg(sc,root+12*ok,7 if not moll else 5),3.2,v-8)
    schluss and schluss(s,T); s.save(name,room,lev)
# ------------------------------------------------ der Wald, die Regeln
def wald7(bpm=108,name='wald7',v=72):      # auf Zehenspitzen durch den Wald. e-Moll
    s=Song(bpm); s.inst(0,FAG,108,54,60); s.inst(1,PIZ,94,46,54); s.inst(2,TREM,60,64,100); s.inst(3,BASS,96,64,36); s.inst(4,CELE,72,84,110); s.inst(5,BKL,92,76,60); s.inst(9,0,72,64,40); C=[0,0,3,0,5,4,0,4]
    M1=[(0,.5),(None,.5),(2,.5),(None,.5),(4,.5),(3,.5),(2,.5),(None,.5), (1,.5),(None,.5),(-1,.5),(None,.5),(1,1.),(None,1.)]; M2=[(5,.5),(None,.5),(4,.5),(None,.5),(3,.5),(4,.5),(2,.5),(None,.5), (1,.5),(2,.5),(1,.5),(-1,.5),(0,1.),(None,1.)]
    for b in range(24):
        T=b*4; g=tief(C[b%8]); r=unt(deg(HM,28,g)+0,43); [s.n(3,tj(T+q),r+o_,.4,hu(u)) for q,o_,u in ((0,0,76),(1,7 if r<36 else -5,58),(2,0,70),(3,7 if r<36 else -5,56))]; [s.n(1,tj(T+q),p,.2,hu(44)) for q in (.5,1.5,2.5,3.5) for p in ch(HM,52,g,(0,2))]; [s.n(9,tj(T+q,.005),k,.1,hu(u,3)) for q,k,u in ((0,76,30),(1,77,20),(1.5,77,14),(2,76,26),(3,77,20),(3.5,76,16))]
        if b%8==7: [s.n(4,tj(T+2+i*.25),deg(HM,76,k),.6,40) for i,k in enumerate((7,6,4,2,1,0))]
        if b%4==0: s.n(2,T,deg(HM,64,g),7.8,hu(34)); s.n(2,T,deg(HM,64,g+2),7.8,hu(30))
        if b%4 in (0,2): mel(s,(0,5)[(b//8)%2],HM,(52,64)[(b//8)%2],M1 if b%4==0 else M2,T,v,.8)
    s.save(name,.62,.55)
def regel7(): lied('regel7',150,'ABAABA',solo=KLA,ok=0,beg=PIZ,muster='tupf',bass=BASS,perc='klick',v=74,vb=48,leg=.78,room=.5,lev=.42,drei=None,ende=1)      # Omas Regeln: lustig, trocken
def regelb7(): lied('regelb7',158,'BABAB',solo=FAG,ok=-1,zwei=PIC,zok=2,beg=MAR,muster='tupf',bass=TUB,perc='schellen',v=80,vb=44,leg=.7,room=.45,lev=.38)      # noch mehr Regeln
def nacht7(): lied('nacht7',72,'AB',solo=CELE,ok=1,beg=HARP,muster='wiege',st=.8,v=56,vb=34,moll=1,room=.88,lev=.84)      # jede Nacht: "Not yet."
def sorge7(): lied('sorge7',66,'AB',solo=CLO,ok=-1,beg=PNO,muster='still',st=1.1,bass=CB,v=68,vb=34,moll=1,leg=.98,room=.85,lev=.78)      # Oma liegt auf dem Boden
def mantel7(): lied('mantel7',92,'ABA',solo=HORN,ok=-1,zwei=CLO,zok=0,beg=STR,muster='klopf',st=.6,bass=CB,perc='snare',v=74,vb=40,moll=1,vier=1,wach=.018,room=.7,lev=.62,leg=.94)      # der rote Mantel
# ------------------------------------------------ sieben Monster
YO=[0,2,5,7,9]      # halbtonlose Fuenftonleiter
def kappa7():      # der hoefliche gruene Herr: Koto, Floete, Holz. 104
    s=Song(104); s.inst(0,PFL,104,60,84); s.inst(1,KOTO,104,44,70); s.inst(2,SLO,56,64,110); s.inst(3,PIZ,96,64,50); s.inst(4,MAR,88,80,60); s.inst(9,0,70,64,50); C=[0,0,2,1,0,3,2,0]
    m1=[(3,1),(4,.5),(3,.5),(2,1),(1,1),(2,.5),(1,.5),(0,1),(None,2)]; m2=[(5,1),(4,.5),(3,.5),(4,1),(2,1),(1,.5),(2,.5),(1,1),(0,1.),(None,1)]; m3=[(3,.5),(4,.5),(5,1),(7,1),(5,1),(4,.5),(3,.5),(2,1),(1,2)]
    for b in range(24):
        T=b*4; g=C[b%8]; [s.n(1,tj(T+q),deg(YO,50,g+k),1.1,hu(u)) for q,k,u in ((0,0,72),(1,3,52),(1.5,5,46),(2,2,60),(3,5,50),(3.5,3,44))]; s.n(3,tj(T),deg(YO,38,g),.8,hu(72)); s.n(3,tj(T+2),deg(YO,38,g+3),.6,hu(58)); [s.n(9,tj(T+q,.005),k_,.1,hu(u,3)) for q,k_,u in ((0,76,30),(1.5,77,18),(2,76,24),(3,77,22))]
        b%2==0 and [s.n(2,T,deg(YO,62,g+k),7.9,hu(26,2)) for k in (0,2)]
        if b%8==0: mel(s,0,YO,74,m1,T,70,.92)
        if b%8==2: mel(s,0,YO,74,m2,T,72,.92)
        if b%8==4: mel(s,4,YO,62,m3,T,70,.6)
        if b%8==6: mel(s,0,YO,74,m1,T,72,.92)
    s.save('kappa7',.7,.62)
def huepf7():      # huepf. huepf. (Pause.) Tuba und Holzblock. c-Moll, 96
    s=Song(96); s.inst(0,TUB,110,60,50); s.inst(1,FAG,104,76,56); s.inst(2,TREM,64,64,104); s.inst(3,XYL,84,46,56); s.inst(4,GLASS,50,64,120); s.inst(9,0,84,64,46)
    for b in range(16):
        T=b*4; g=(0,0,-1,0,2,1,0,-1)[b%8]
        for q in (0,2): s.n(0,T+q,deg(HM,36,g),.35,hu(96)); s.n(0,T+q+.62,deg(HM,48,g),.20,hu(66)); s.n(9,T+q,36,.2,72); s.n(9,T+q+.62,76,.1,44); s.n(3,T+q+.62,deg(HM,72,g+(4 if q else 2)),.2,hu(60))
        b%2==0 and [s.n(2,T,p,7.8,hu(30,2)) for p in ch(HM,60,g,(0,2))]
        if b%4==2: mel(s,1,HM,48,[(4,.5),(None,.5),(3,.5),(None,.5),(2,.5),(1,.5),(0,.5),(None,.5),(-1,.5),(None,.5),(0,1),(None,2)],T,84,.6)
        if b%8==7: [s.n(3,T+2+i*.25,deg(HM,72,k),.2,54) for i,k in enumerate((4,3,2,1))]
    s.save('huepf7',.6,.55)
JIG=[[7,4,4,5,4,2],[3,4,5,4,2,0],[7,4,4,5,4,2],[1,3,1,0,None,None],[7,8,9,9,8,7],[8,7,5,5,4,2],[3,4,5,4,2,1],[0,0,1,0,None,None]]; JIC=[0,0,0,6,0,3,4,0]
def jig(name,bpm,laeufe,solo=FID,zwei=None,ok=0,perc=1,v=86,horn=1,room=.55,lev=.48):      # Galopp in 6/8 (eigene Weise, d-Dorisch)
    s=Song(bpm); s.inst(0,solo,104,54,56); zwei is not None and s.inst(1,zwei,96,80,60); s.inst(2,GIT,84,40,50); s.inst(3,BASS if not horn else CB,100,64,40); s.inst(4,HORN,92,72,84); s.inst(5,TOM,100,64,56); s.inst(9,0,80,64,40)
    for r in range(laeufe):
        for b,z in enumerate(JIG):
            T=(r*8+b)*3; g=tief(JIC[b]); [s.n(2,tj(T+q),p,.22,hu(u)) for q,u in ((0,58),(1,40),(1.5,54),(2.5,40)) for p in ch(DOR,50,g)]; [s.n(3,tj(T+q),unt(deg(DOR,38,g),44),.6,hu(u)) for q,u in ((0,84),(1.5,70))]
            horn and s.n(4,T,deg(DOR,50,g+4),2.7,hu(54)); perc and [s.n(5,tj(T+q,.005),k_,.2,hu(u)) for q,k_,u in ((0,45,92),(.5,52,34),(1,52,48),(1.5,47,78),(2,52,34),(2.5,52,52))]; perc and [s.n(9,tj(T+q,.005),42,.1,hu(u,3)) for q,u in ((0,30),(1,22),(1.5,28),(2.5,22))]
            for i,k in enumerate(z):
                if k is not None: s.n(0,tj(T+i*.5,.006),deg(DOR,62+12*ok,k),.42 if i<5 and z[i+1] is not None else 1.3,hu(v+(8 if i%3==0 else 0))); zwei is not None and r%2==1 and s.n(1,tj(T+i*.5,.008),deg(DOR,62+12*ok-12,k),.4,hu(v-10))
    T=laeufe*24; [s.n(c,T,p,2.5,u) for c,p,u in ((0,62+12*ok,86),(3,38,88),(2,50,60),(2,57,56),(2,62,56),(5,45,96))]; s.save(name,room,lev)
def reiter7(): jig('reiter7',188,4,solo=FID,zwei=FLO,ok=0)      # der kopflose Reiter kommt
def zurueck7(): jig('zurueck7',232,4,solo=PIC,zwei=FAG,ok=1,horn=0,v=78)      # ein Pferd, das rueckwaerts geht
def sirene7():      # der See, der Mond, sie singt (ihre Stimme ist im Geraeusch). a-Moll, 72
    s=Song(72); s.inst(0,HARP,96,44,104); s.inst(1,CHO,62,64,124); s.inst(2,SLO,76,64,118); s.inst(3,CB,80,64,80); s.inst(4,CELE,56,84,118)
    for b,g in enumerate((0,5,2,6,0,5,3,4,0,5,2,6)): T=b*4; g=tief(g); [s.n(0,tj(T+i*.5),deg(AEO,45,g+k),1.8,hu(46)) for i,k in enumerate((0,4,7,9,11,9,7,4))]; [s.n(1,T,p,3.98,hu(36,2)) for p in ch(AEO,69,g,(0,2))]; [s.n(2,T,p,3.98,hu(34,2)) for p in ch(AEO,57,g)]; s.n(3,T,unt(deg(AEO,33,g)),3.8,hu(56)); s.n(4,tj(T+2.5),deg(AEO,81,g+4),1.5,30)
    s.save('sirene7',.92,.9)
def orph7():      # Orpheus. Er war wirklich, wirklich gut. 76
    s=Song(76); s.inst(0,HARP,108,54,96); s.inst(1,STR,70,64,110); s.inst(2,CLO,84,80,90); s.inst(3,HORN,70,40,100)
    for b,g in enumerate((0,3,4,0,5,3,4,0)): T=b*4; g=tief(g); [s.n(0,tj(T+i*.25),deg(DOR,45,g+k),1.2,hu(58 if i%4==0 else 44)) for i,k in enumerate((0,4,7,9,11,14,11,9,7,9,11,14,16,14,11,9))]; [s.n(1,T,p,3.98,hu(40+b*2,2)) for p in ch(DOR,57,g)]; s.n(3,T,deg(DOR,57,g+4),3.9,hu(44))
    mel(s,2,DOR,57,[(4,1.5),(5,.5),(7,2),(8,1.5),(7,.5),(5,2),(4,1),(5,1),(8,2),(7,4)],0,72,.98); s.save('orph7',.86,.84)
def boot7(): lied('boot7',92,'AB',solo=MAN_,ok=1,zwei=ACC,zok=-1,beg=HARP,muster='wiege',st=.9,bass=CB,v=64,vb=38,room=.82,lev=.76,leg=.95)      # im Boot: ihr Lied als Schaukellied
YG=[(4,.5),(4,.5),(5,.5),(4,.5),(7,1),(4,1),(3,.5),(3,.5),(4,.5),(3,.5),(2,1),(0,1), (2,.5),(3,.5),(4,.5),(5,.5),(4,.5),(2,.5),(1,1),(0,.5),(1,.5),(2,.5),(-1,.5),(0,1),(None,1)]
def polka(name,bpm,laeufe,ok=0,v=84,zwei=1,steig=0):      # die Huette auf Huehnerbeinen: Akkordeon und Hackbrett. a-Moll
    s=Song(bpm); s.inst(0,ACC,104,50,50); s.inst(1,DUL,92,82,60); s.inst(2,TUB,108,64,44); s.inst(3,PIZ,92,40,44); s.inst(4,KLA,92,74,54); s.inst(9,0,88,64,40); C=[0,0,3,0,4,4,0,0]
    for r in range(laeufe):
        o=(r//2)*2*steig
        for i in range(8):
            T=(r*8+i)*2; g=tief(C[i]) if i not in (4,5) else -3; [s.n(2,tj(T+q),unt(deg(HM,33+o,g+k)),.4,hu(u)) for q,k,u in ((0,0,92),(1,4,74))]; [s.n(3,tj(T+q),p,.18,hu(58)) for q in (.5,1.5) for p in ch(HM,57+o,g)]; [s.n(9,tj(T+q,.004),k_,.1,hu(u,3)) for q,k_,u in ((0,36,64),(.5,42,34),(1,38,48),(1.5,42,34))]
        mel(s,0,HM,69+o+12*ok,YG,r*16,v,.72); zwei and r%2==1 and mel(s,1,HM,81+o,YG,r*16,v-14,.6); zwei and r%4==3 and mel(s,4,HM,57+o,YG,r*16,v-8,.7)
    T=laeufe*16; [s.n(c,T,p,1.2,u) for c,p,u in ((0,69,88),(2,33,96),(3,57,70),(3,60,70),(3,64,70))]; s.save(name,.5,.42)
def yaga7(): polka('yaga7',128,4,v=78)      # eine Aufgabe bis Sonnenaufgang
def sortier7(): polka('sortier7',176,6,ok=0,v=80,steig=1)      # elf Minuten
def misch7():      # sie mischt sie. Ganz langsam. 54
    s=Song(54); s.inst(0,TREM,84,64,104); s.inst(1,CB,96,64,80); s.inst(2,DUL,70,80,110); s.inst(9,0,60,64,60)
    for b in range(6): T=b*4; [s.n(0,T,p,4,hu(38+b*7)) for p in ((57,60),(57,60,63),(56,59,62),(57,60,63),(56,59,62,65),(56,59,62,65,68))[b]]; s.n(1,T,33 if b%2==0 else 32,3.9,hu(62+b*3)); [s.n(2,T+q,p,1.4,hu(34+b*3)) for q,p in ((1,69),(2,68),(3,65))]
    s.save('misch7',.8,.74)
def troll7():      # so gross wie eine Scheune. 58
    s=Song(58); s.inst(0,TUB,116,60,64); s.inst(1,CFAG,104,72,60); s.inst(2,CB,108,64,60); s.inst(3,TIM,104,64,80); s.inst(4,TREM,58,64,104)
    for b in range(10): T=b*4; g=(0,0,-1,0,1)[b%5]; [s.n(2,tj(T+q),deg(HM,27,g)+3,.9,hu(86)) for q in (0,2)]; [s.n(3,T+q,39 if g>=0 else 38,.6,hu(u)) for q,u in ((0,84),(2,62))]; [s.n(4,T,p,3.98,hu(32,2)) for p in ch(HM,54,g,(0,2))]
    [mel(s,0,HM,42,[(0,1),(1,.5),(0,.5),(2,2),(1,1),(0,.5),(-1,.5),(0,2)],k*8+4,96,.86) for k in range(5)]; [mel(s,1,HM,42,[(4,.5),(None,.5),(3,.5),(None,.5),(2,1),(None,1)],k*8+12,82,.6) for k in range(4)]; s.save('troll7',.72,.66)
def wolf7():      # etwas springt aus dem Dunkeln. 168
    s=Song(168); s.inst(0,STR,104,64,60); s.inst(1,BR,96,64,64); s.inst(2,TAI,116,64,60); s.inst(3,CB,110,64,44); s.inst(4,TREM,80,64,90); s.inst(9,0,84,64,50)
    for b in range(20): T=b*4; g=(0,0,1,0)[b%4]; [s.n(0,tj(T+i*.5,.005),40+(0,0,3,0,5,0,3,1)[i]+(1 if g else 0),.3,hu(88 if i%2==0 else 68)) for i in range(8)]; [s.n(3,T+q,28+(1 if g else 0),.6,hu(96)) for q in (0,1.5,3)]; [s.n(2,T+q,k_,.4,hu(u)) for q,k_,u in ((0,48,110),(1.5,48,92),(2.5,52,74),(3,48,98),(3.5,55,70))]; [s.n(4,T,p,3.98,hu(50+min(b,10)*3)) for p in (64,67,70)]; b%4==3 and [s.n(1,T+q,p,.5,104) for q in (0,.75) for p in (40,46,52,58,64)]
    s.save('wolf7',.62,.56)
def sitz7(): lied('sitz7',120,'A',solo=FAG,ok=-1,beg=PIZ,muster='schleich',bass=PIZ,perc='klick',v=80,vb=46,leg=.5,room=.5,lev=.42,intro=1)      # er sitzt. Er weiss nicht, warum.
def doktor7():      # ein sehr hoeflicher Walzer fuer einen sehr blassen Arzt. g-Moll, 138
    s=Song(138); s.inst(0,KLA,104,54,64); s.inst(1,PIZ,92,44,54); s.inst(2,BASS,98,64,40); s.inst(3,VIB,84,80,90); s.inst(4,VIO,84,30,80); C=[0,0,4,4,3,0,4,0]; W1=[(4,2),(5,.5),(4,.5),(2,3),(1,2),(2,.5),(1,.5),(-1,3),(3,2),(4,.5),(3,.5),(2,1),(0,1),(2,1),(1,2),(-1,1),(0,2),(None,1)]
    for b in range(32): T=b*3; g=tief(C[b%8]); s.n(2,tj(T),unt(deg(HM,31,g)),.9,hu(82)); [s.n(1,tj(T+q),p,.25,hu(50)) for q in (1,2) for p in ch(HM,55,g)]; b%2==1 and s.n(3,tj(T+1.5),deg(HM,79,g+4),1.4,38)
    mel(s,0,HM,67,W1,0,72,.86); mel(s,4,HM,79,W1,24,62,.95); mel(s,0,HM,67,W1,48,74,.86); mel(s,3,HM,79,W1,48,44,.9); mel(s,4,HM,79,W1,72,66,.95); s.save('doktor7',.66,.6)
# ------------------------------------------------ wieder zu Hause; 1954; die Reise
def sofa7(): lied('sofa7',100,'ABA',solo=GIT,ok=0,beg=GIT,muster='wiege',st=.7,bass=BASS,v=70,vb=36,room=.72,lev=.64,leg=.95,zwei=HRM,zok=0,ab=1)      # warm: zwei Wochen auf dem Sofa
def magnet7():      # einundsechzig Magnete. 66
    s=Song(66); s.inst(0,CELE,96,60,112); s.inst(1,SLO,84,64,118); s.inst(2,CB,84,64,80); s.inst(3,GLASS,46,64,122)
    for b,g in enumerate((5,5,3,3,5,5,2,2,3,3,4,4)): T=b*4; g=tief(g); [s.n(1,T,p,3.98,hu(34+b*2,2)) for p in ch(ION,55,g)]; s.n(2,T,unt(deg(ION,31,g)),3.8,hu(50+b)); [s.n(0,tj(T+q),deg(ION,79,k),1.6,hu(48)) for q,k in (((0,5),(1,4),(1.5,2),(2.5,4)) if b%4==0 else ((0,1),(1,2),(1.5,0)) if b%4==1 else ((0,0),(.5,1),(1,2),(1.5,4),(2.5,2)) if b%4==2 else ((0,1),(1.5,0)))]; b%2==0 and s.n(3,T,deg(ION,67,g+4),7.8,30)
    s.save('magnet7',.9,.86)
def buch7(): lied('buch7',76,'AB',solo=VIO,ok=0,zwei=CLO,zok=-1,beg=HARP,muster='fluss',st=1.4,bass=CB,chor=.9,v=72,vb=46,room=.88,lev=.84,leg=.98,wach=.02,intro=0)      # "It was never for the hiccups."
def theo7(): lied('theo7',84,'ABA',solo=MBOX,ok=2,beg=MBOX,muster='wiege',st=0.,v=62,vb=30,room=.9,lev=.88,leg=1.,intro=0,ende=1)      # 1954: das Lied kommt aus einer Spieluhr
def theos7(): lied('theos7',80,'AB',solo=MBOX,ok=2,zwei=CLO,zok=-3,beg=HARP,muster='wiege',st=1.,v=62,vb=32,room=.9,lev=.88,leg=1.,intro=0,ab=1)      # Theo ist wieder da
def leer7(): lied('leer7',54,'A',solo=PNO,ok=0,beg=PNO,muster='still',st=.6,v=52,vb=28,moll=1,room=.92,lev=.9,leg=1.,intro=0)      # Toes to the wall.
def warten7(): lied('warten7',60,'AB',solo=CLO,ok=-1,beg=PNO,muster='still',st=1.,bass=CB,v=64,vb=30,moll=1,room=.88,lev=.84,leg=1.,intro=0)      # sie ist nie weggezogen
def sackm(name,laut,chor=0,takte=10,uhr_=1):      # der Mann mit dem Sack: vier Toene, tief. 56
    s=Song(56); s.inst(0,CFAG,112,70,74); s.inst(1,CB,108,64,70); s.inst(2,TREM,74,64,108); s.inst(3,BKL,96,54,80); s.inst(4,OOH,66,64,122); s.inst(5,TIM,96,64,90); s.inst(9,0,60,64,70)
    for b in range(takte):
        T=b*4; s.n(1,T,28,3.9,hu(66*laut)); s.n(1,T,35 if b%4<3 else 34,3.9,hu(50*laut)); [s.n(2,T,p,3.98,hu((30+b*1.6)*laut)) for p in ((52,59) if b%4<2 else (52,58) if b%4==2 else (53,58))]; uhr_ and [s.n(9,T+q,(76,77)[q%2],.1,hu(18,2)) for q in range(4)]; chor and b>1 and [s.n(4,T,p,3.98,hu(34+b*2.4,2)) for p in ((64,71) if b%4<2 else (64,70))]; b%2==0 and s.n(5,T,40,1.5,hu(52*laut))
        if b%2==0: [s.n(c,tj(T+q),p+o,d,hu(u*laut)) for c,o,u in ((0,0,84),(3,12,58)) for q,p,d in ((0,40,1.4),(1.5,41,.9),(2.5,40,.9),(3.5,34,3.6))]
    s.save(name,.82,.76)
def sack7(): sackm('sack7',.92)
def mann7(): sackm('mann7',1.12,1,14)
def reise7(): lied('reise7',128,'ABABA',solo=CLEAN,ok=0,zwei=FLO,zok=1,beg=ACC,muster='marsch',st=.4,bass=BASS,perc='klatsch',v=76,vb=46,vier=1,leg=.86,room=.52,lev=.44,ab=1,wach=.006)      # fuenfzig Jahre, einundsechzig Laender
def frage7():      # der Teebecher bleibt stehen. 60
    s=Song(60); s.inst(0,TREM,74,64,110); s.inst(1,CB,100,64,84); s.inst(2,PNO,70,56,118); s.inst(9,0,60,64,66)
    for b in range(9): T=b*4; [s.n(0,T,p,4,hu(24+b*5)) for p in ((64,),(64,71),(64,70),(64,65,71),(64,65,70),(64,65,70,71),(63,64,70,71),(63,64,65,70,71),(63,64,65,70,71))[b]]; s.n(1,T,28,4,hu(50+b*4)); s.n(2,T+2,deg(ION,79,(5,4,2,4,1,2,0,0,0)[b]),2.4,hu(40)); [s.n(9,T+q,(76,77)[q%2],.1,hu(16+b,2)) for q in range(4)]
    s.save('frage7',.88,.84)
# ------------------------------------------------ in den Sack und heraus
def mut7():      # sie steigt freiwillig hinein: dasselbe Lied, erst Cello, dann Hoerner. 84
    lied('mut7',84,'AAB',solo=CLO,ok=-1,zwei=HORN,zok=0,beg=STR,muster='klopf',st=1.,bass=CB,perc='snare',v=72,vb=38,moll=1,vier=1,wach=.03,room=.78,lev=.72,leg=.96,ab=1,horn=.8,intro=1)
def dunkel7():      # der dunkelste Ort der Welt: fast nichts. 50
    s=Song(50); s.inst(0,GLASS,60,64,124); s.inst(1,CB,84,64,96); s.inst(2,CELE,60,76,122); s.inst(3,OOH,48,64,124)
    for b in range(8): T=b*4; s.n(1,T,28,4,hu(50)); s.n(0,T,64 if b%2 else 59,4,hu(34)); s.n(3,T,71 if b%2 else 67,4,hu(26)); b%2==1 and s.n(2,T+1,deg(ION,79,(5,2,1,0)[b//2]),2.6,36)
    s.save('dunkel7',.94,.92)
def haende7():      # erst eine kleine Hand, dann noch eine, dann Hunderte: jede Zeile kommen Stimmen dazu. 76
    lied('haende7',76,'AABA',solo=CELE,ok=1,zwei=VIO,zok=-1,beg=HARP,muster='fluss',st=1.5,bass=CB,chor=1.35,horn=.8,v=64,vb=42,room=.9,lev=.87,leg=.98,wach=.022,ab=1,intro=0,drei=FLO,dok=0)
def knotenq7():      # sie fuehlt den Knoten. 60
    s=Song(60); s.inst(0,TREM,70,64,112); s.inst(1,HARP,80,50,112); s.inst(2,CB,80,64,90); s.inst(9,0,56,64,70)
    for b in range(8): T=b*4; g=(5,5,3,3,1,1,4,4)[b]; [s.n(0,T,p,4,hu(32+b*3)) for p in ch(ION,67,tief(g))]; s.n(2,T,unt(deg(ION,31,tief(g))),4,hu(54)); [s.n(1,tj(T+i),deg(ION,55,g+k),2,hu(42)) for i,k in enumerate((0,2,4,7))]; [s.n(9,T+q,(76,77)[q%2],.1,hu(16,2)) for q in range(4)]
    s.save('knotenq7',.88,.84)
def raus7(): lied('raus7',172,'ABABA',solo=FID,ok=0,zwei=PIC,zok=1,beg=ACC,muster='jig',st=.6,bass=BASS,perc='jig',v=84,vb=50,leg=.84,room=.55,lev=.48,horn=.9,ab=1,intro=0,chor=.7)      # dreihundertelf Kinder
def steht7(): lied('steht7',72,'A',solo=HORN,ok=-1,beg=TREM,muster='still',st=.8,bass=CB,perc='snare',v=82,vb=50,moll=1,vier=1,room=.8,lev=.74,wach=.05,intro=1,ende=0)      # vier Fuss zehn
def knoten7(): lied('knoten7',104,'AB',solo=TRP,ok=0,zwei=POS,zok=-1,beg=BR,muster='marsch',st=1.,bass=TUB,perc='marsch',v=84,vb=50,vier=1,leg=.84,room=.6,lev=.54,intro=0,horn=.9)      # It's a granny knot.
# ------------------------------------------------ Theo, die Busse, Schluss
def bruder7(): lied('bruder7',58,'AB',solo=PNO,ok=0,zwei=CLO,zok=-1,beg=PNO,muster='wiege',st=1.,v=56,vb=30,room=.9,lev=.87,leg=1.,ab=1,intro=0)      # Where's Rosie?
def decke7(): lied('decke7',66,'ABA',solo=VIO,ok=0,zwei=FLO,zok=1,beg=HARP,muster='fluss',st=1.6,bass=CB,chor=1.2,horn=.9,v=74,vb=44,room=.9,lev=.86,leg=.99,wach=.02,intro=0,gegen=CLO)      # Like she always did, when there was a storm.
def brief7(): lied('brief7',104,'AA',solo=CLO,ok=-1,zwei=VIO,zok=1,beg=PNO,muster='fluss',st=1.1,bass=CB,v=66,vb=40,moll=1,room=.78,lev=.72,wach=.03,leg=.95,ab=1,intro=1)      # einundsechzig Briefe
def busse7():      # neun Busse voller Omas: eine Blaskapelle mit Handtaschen. 116
    lied('busse7',116,'ABABA',solo=TRP,ok=0,zwei=PIC,zok=1,beg=BR,muster='marsch',st=.8,bass=TUB,perc='marsch',v=88,vb=54,vier=1,leg=.82,room=.62,lev=.56,intro=1,horn=1.,ab=0,chor=.6)
def rund7(): lied('rund7',140,'ABABA',solo=FLO,ok=1,beg=PIZ,muster='tupf',st=.5,bass=BASS,perc='schellen',v=68,vb=46,leg=.84,room=.6,lev=.52,zwei=KLA,zok=-1,ab=1)      # was aus allen wurde
def bereit7(): lied('bereit7',60,'A',solo=CELE,ok=1,zwei=PNO,zok=-1,beg=PNO,muster='still',st=1.1,v=56,vb=30,room=.92,lev=.9,leg=1.,intro=0,ab=0)      # zwei Woerter streichen, eins schreiben
def ende7(): lied('ende7',156,'ABABA',solo=KLA,ok=0,zwei=FID,zok=0,beg=PIZ,muster='tupf',st=.6,bass=BASS,perc='jig',v=78,vb=50,leg=.84,room=.55,lev=.48,drei=PIC,dok=1,ab=1,intro=0,horn=.7,chor=.6)      # Because I said so.
# ------------------------------------------------ kurze Einwuerfe
def x_titel7():      # der Titel: Floete, Pauke, und etwas brummt
    s=Song(144); s.inst(0,FLO,104,50,70); s.inst(1,CFAG,112,74,60); s.inst(2,HARP,90,50,80); s.inst(3,TIM,106,64,80); s.inst(4,STR,96,64,80); s.inst(5,BR,92,64,70); s.inst(9,0,90,64,60)
    t=0
    for k,d in A_[:7]: s.n(0,t,deg(ION,79,k),d*.30,84); s.n(2,t,deg(ION,67,k),.6,58); t+=d/3
    [s.n(4,4,p,1.7,104) for p in (52,59,64,67,71,76)]; [s.n(5,4,p,1.4,94) for p in (40,47,52,56-1)]; s.n(3,4,40,1.6,108); s.n(1,4,40,1.6,104); [s.n(9,4,k,.3,96) for k in (49,36)]; s.save('x_titel7',.62,.56)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and k in re.findall(r'^def (\w+7)\(',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
