# Eigene Musik fuer den Herbst-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  musik6.py [stueck ...]
# Zwei Lieder laufen durch den Film: Mama (Floete, hell, laeuft nach oben) und Papa (Fagott, langsam, geht nach unten).
# Man hoert sie zwoelf Minuten lang nur einzeln. Erst wenn die Haende sich beruehren, spielen beide zusammen - und passen genau.
import sys,os,re
from mus_lib import *
CELE,ACC,HRM,CLEAN,JAZZG,ORG,GLASS,VOX,WHIS,HARPS,REC,STEEL,KALI,ASAX,MUTEG,TSAX=8,21,22,27,26,19,92,54,78,6,74,114,108,65,28,66
MA=[(4,1),(2,.5),(4,.5),(7,2), (6,1),(4,.5),(6,.5),(8,2), (9,1.5),(8,.5),(7,1),(5,1), (5,1),(7,1),(5,1),(4,1), (4,1),(2,.5),(4,.5),(7,2), (8,1),(6,.5),(8,.5),(11,2), (10,1),(9,.5),(7,.5),(8,1),(6,1), (7,3),(None,1)]
MB=[(5,1),(7,.5),(9,.5),(10,2), (11,1),(10,.5),(8,.5),(6,2), (9,1.5),(8,.5),(6,2), (7,1),(9,1),(7,2), (5,1),(7,.5),(9,.5),(10,2), (8,1),(9,.5),(10,.5),(11,2), (11,1),(9,1),(7,1),(4,1), (7,3),(None,1)]
PA=[(2,2),(0,2), (-1,2),(-3,2), (0,2),(2,1),(1,1), (3,2),(2,1),(0,1), (2,2),(0,2), (-1,2),(-3,2), (-2,2),(-1,2), (0,3),(None,1)]
PB=[(-2,2),(0,2), (-1,2),(1,2), (2,2),(-1,2), (0,2),(-2,2), (-2,2),(0,2), (-1,2),(-3,2), (0,1),(2,1),(4,2), (0,3),(None,1)]
CA,CB_=[0,4,5,3,0,4,3,0],[3,4,2,5,3,4,0,0]
DUNKEL={0:5,4:2,3:1,5:5,2:2,1:1}      # dieselben Toene, dunklere Begleitung: Papa allein klingt nach Moll
TEIL=dict(a=(MA,PA,CA),b=(MB,PB,CB_))
sw=lambda t,k=.16: t+(k if round(t*2)%2 and abs(t*2-round(t*2))<.02 else 0)
unt=lambda p,o=45: p if p<=o else p-12
def duo(name,bpm,form='ab',ma=None,pa=None,root=62,okM=1,okP=0,moll=0,beg=HARP,muster='fluss',st=1.,bass=None,chor=0,perc=None,v=62,vp=66,vb=38,room=.84,lev=.78,intro=1,ende=1,swing=0,leg=.95,legp=.97,sc=ION,ma2=None,pa2=None,horn=0,wach=.05,schluss=None):
    s=Song(bpm); Q=sw if swing else (lambda t: t)
    ma is not None and s.inst(0,ma,102,50,86); beg is not None and s.inst(1,beg,82,44,84); s.inst(2,SLO,66,64,112); bass is not None and s.inst(3,bass,90,64,46); pa is not None and s.inst(4,pa,104,78,80)
    chor and s.inst(5,CHO,54,64,122); horn and s.inst(6,HORN,80,40,100); ma2 is not None and s.inst(7,ma2,84,66,92); pa2 is not None and s.inst(8,pa2,88,88,92); perc and s.inst(9,0,70,64,42)
    m_=(lambda g: DUNKEL[g]) if moll else (lambda g: g); C=[m_(TEIL[form[0]][2][0])]*intro; S_=[]
    for q in form: S_.append((len(C),q)); C+=[m_(g) for g in TEIL[q][2]]
    lo,mi=root-24,root-12
    for b,g in enumerate(C):
        T=b*4; g=tief(g); h=min(1,.7+b*wach); w=lambda q,k,d,u=1.,o=lo: s.n(1,tj(T+Q(q)),deg(sc,o,g+k),d,hu(vb*u*h))
        if beg is not None:
            if muster=='fluss': [w(i*.5,k,1.5,1.15 if i==0 else 1.) for i,k in enumerate((0,4,7,9,11,9,7,4))]
            elif muster=='wiege': [w(i,k,1.6,1.15 if i==0 else 1.) for i,k in enumerate((0,4,9,4))]
            elif muster=='still': [w(q,k,3.8) for q,k in ((0,0),(.10,4),(.2,9))]; (b%2) and [w(2,k,1.9,.7,mi) for k in (2,4)]
            elif muster=='pompe': [s.n(1,tj(T+Q(q)),p,.32,hu(vb*(1.1 if q in (1,3) else .72))) for q in range(4) for p in ch(sc,mi,g)]
            elif muster=='tupf': [w(q,k,.4,u) for q,k,u in ((0,0,1.2),(1,4,.9),(1.5,7,.7),(2,2,1.),(3,4,.9),(3.5,7,.7))]
            elif muster=='schleich': [w(q,k,.3,u) for q,k,u in ((0,0,1.2),(1,2,.8),(2,4,1.),(3,2,.8))]
            elif muster=='off': [s.n(1,tj(T+q),p,.22,hu(vb*u)) for q,u in ((.5,.9),(1.5,1.1),(2.5,.9),(3.5,1.1)) for p in ch(sc,mi,g)]
            elif muster=='lauf': [w(i*.5,k,.45,1.2 if i%4==0 else .85) for i,k in enumerate((0,2,4,7,9,7,4,2))]
        if st: a=(28+min(b,14)*.8)*st; [s.n(2,T,p,3.98,hu(a,2)) for p in ch(sc,mi,g)]
        if horn: s.n(6,T,deg(sc,mi,g+4),3.9,hu(40+min(b,12),2)); s.n(6,T,deg(sc,mi,g+2),3.9,hu(36+min(b,12),2))
        if chor and b>=intro: [s.n(5,T,p,3.98,hu((34+min(b,16)*.9)*chor,2)) for p in ch(sc,root,g,(0,2))]
        if bass is not None:
            r=unt(deg(sc,lo,g)); 
            if muster in ('pompe','tupf','off','lauf','schleich'): s.n(3,tj(T),r,1.2,hu(70)); s.n(3,tj(T+2),unt(deg(sc,lo,g+4)),1.1,hu(60))
            else: s.n(3,tj(T),r,3.7,hu(56))
        if perc=='besen': [s.n(9,tj(T+Q(q),.006),k,.2,hu(u,4)) for q,k,u in ((0,36,36),(0,51,30),(1,51,38),(1,44,30),(1.5,51,20),(2,51,30),(3,51,38),(3,44,30),(3.5,51,20),(1,40,18),(3,40,20))]
        elif perc=='klick': [s.n(9,tj(T+q,.006),k,.2,hu(u,4)) for q,k,u in ((0,76,34),(1,77,24),(2,76,30),(3,77,24),(3.5,77,16))]
        elif perc=='uhr': [s.n(9,T+q,(76,77)[q%2],.1,hu(20,2)) for q in range(4)]
        elif perc=='strand': [s.n(9,tj(T+q,.006),k,.2,hu(u,4)) for q,k,u in ((0,36,58),(2,36,50),(2.5,36,36),(1,37,46),(3,37,48),(0,70,26),(.5,70,18),(1,70,26),(1.5,70,18),(2,70,26),(2.5,70,18),(3,70,26),(3.5,70,18),(1.5,63,28),(3.5,64,30))]
        elif perc=='surf': [s.n(9,tj(T+q*.5,.006),42,.1,hu(40 if q%2==0 else 26,4)) for q in range(8)]; [s.n(9,tj(T+q,.006),k,.2,hu(u,4)) for q,k,u in ((0,36,72),(1,38,64),(1.5,38,46),(2,36,66),(2.5,36,50),(3,38,68))]; b%4==3 and [s.n(9,T+3+i*.25,(50,48,45,41)[i],.2,62+i*5) for i in range(4)]
        elif perc=='gross': b%2==0 and s.n(9,T,49 if b%8==0 else 51,1.5,hu(44,4)); s.n(9,T,36,.4,hu(56,3)); s.n(9,T+2,36,.4,hu(44,3))
    for j,(b0,q) in enumerate(S_):
        for chs,nr,ok,L_,vv in (((0,7),0,okM,leg,v),((4,8),1,okP,legp,vp)):
            if (ma if nr==0 else pa) is None: continue
            t=b0*4
            for x,d in TEIL[q][nr]:
                if x is not None:
                    a=Q(t-b0*4)+b0*4; e=Q(t+d-b0*4)+b0*4; s.n(chs[0],tj(a,.008),deg(sc,root+12*ok-(12 if nr==0 else 12),x),(e-a)*L_,hu(vv+j*2))
                    if (ma2 if nr==0 else pa2) is not None: s.n(chs[1],tj(a,.012),deg(sc,root+12*ok-(0 if nr==0 else 24),x),(e-a)*L_,hu(vv-12))
                t+=d
    if ende:
        T=len(C)*4; g=5 if moll else 0; [s.n(1 if beg is not None else 2,T+i*.12,p,5,44) for i,p in enumerate(deg(sc,lo,g-(7 if moll else 0)+k) for k in (0,4,7,9,11,14))]; st and [s.n(2,T,p,5,36) for p in ch(sc,mi,tief(g))]; bass is not None and s.n(3,T,unt(deg(sc,lo,tief(g))),3,56); ma is not None and s.n(0,T,deg(sc,root+12*okM-12,7 if not moll else 9),3.5,v-8)
    schluss and schluss(s,len(C)*4); s.save(name,room,lev)
# ------------------------------------------------ Fruehstueck, die Eltern
def fruh6(): duo('fruh6',124,'ab',ma=KLA,beg=PIZ,muster='tupf',st=0,bass=BASS,perc='klick',v=66,vb=50,room=.55,lev=.48,swing=1,leg=.8)      # Toast mit der rechten Hand
def papa6(): duo('papa6',88,'ab',pa=FAG,okP=1,moll=1,beg=HARPS,muster='pompe',st=0,bass=PIZ,perc='uhr',vp=78,vb=34,room=.62,lev=.56,legp=.86)      # sehr gross, sehr duenn, sehr still
def mama6(): duo('mama6',104,'ab',ma=FLO,okM=2,beg=HARP,muster='fluss',st=1.1,bass=CB,v=66,vb=44,room=.8,lev=.72,ma2=VIO)      # die Blumen, die Voegel, die Bienen
def zwei6():      # sie faengt an, er hoert auf: abwechselnd. 104
    s=Song(104); s.inst(0,FLO,100,40,80); s.inst(1,FAG,108,88,70); s.inst(2,PIZ,86,50,60); s.inst(3,HARPS,70,80,60); s.inst(4,BASS,90,64,40); s.inst(9,0,64,64,40)
    for r in range(3):
        for b in range(8):
            T=(r*8+b)*4; hell=b%4<2; g=(0,4,5,2,3,4,1,5)[b]; [s.n(2 if hell else 3,tj(T+q),p,.3,hu(46)) for q in (1,3) for p in ch(ION,50,tief(g))]; s.n(4,tj(T),unt(deg(ION,38,tief(g))),1.2,hu(68)); s.n(4,tj(T+2),unt(deg(ION,38,tief(g)+4)),1.,hu(56)); [s.n(9,T+q,76 if q%2==0 else 77,.1,hu(26,3)) for q in range(4)]
            for q,k,d in (((0,4,.9),(1,2,.45),(1.5,4,.45),(2,7,1.8)) if b%4==0 else ((0,6,.9),(1,4,.45),(1.5,6,.45),(2,8,1.8)) if b%4==1 else ((0,2,1.7),(2,0,1.7)) if b%4==2 else ((0,-1,1.7),(2,-3,1.7))): s.n(0 if hell else 1,tj(T+q),deg(ION,74 if hell else 50,k),d,hu(70 if hell else 80))
    s.save('zwei6',.6,.52)
def wiege6(): duo('wiege6',66,'ab',ma=MBOX,okM=2,beg=HARP,muster='fluss',st=.9,v=58,vb=34,room=.88,lev=.84)      # ein Baby mit zwei Haenden
def wiegep6(): duo('wiegep6',62,'a',pa=CLO,okP=1,moll=1,beg=HARP,muster='still',st=.9,vp=64,vb=36,room=.9,lev=.86)      # sein Finger, durch den Handschuh
# ------------------------------------------------ zu Hause, die zwei Haende
def garten6(): duo('garten6',136,'aba',ma=MAR,ma2=FLO,okM=1,beg=PIZ,muster='lauf',st=0,bass=BASS,perc='klick',v=76,vb=44,room=.5,lev=.42,leg=.75)      # alles waechst
def sechs6(): duo('sechs6',100,'ab',pa=FAG,okP=1,moll=1,beg=ACC,muster='pompe',st=0,bass=TUB,perc='besen',vp=82,vb=34,room=.5,lev=.44,legp=.8,swing=1)      # er kommt um sechs nach Hause
def kalt6(): duo('kalt6',58,'a',pa=PNO,okP=1,moll=1,beg=PNO,muster='still',st=1.,vp=56,vb=30,room=.9,lev=.88,pa2=CLO)      # "My hands are cold."
def kuchen6(): duo('kuchen6',150,'ab',ma=PIC,okM=1,beg=BAN_,muster='off',st=0,bass=TUB,perc='besen',v=66,vb=42,room=.45,lev=.38,leg=.7)      # Kuchen fuer alle
def hand6(): duo('hand6',92,'ab',pa=PIZ,okP=1,moll=1,beg=MAR,muster='schleich',st=0,bass=PIZ,perc='uhr',vp=78,vb=44,room=.6,lev=.52,legp=.4,pa2=FAG)      # der schwarze Handschuh
def kinder6():      # Kinder singen ein Klatschlied (eigene Melodie, ohne Worte). 120
    s=Song(120); s.inst(0,OOH,104,56,70); s.inst(1,AAH,84,76,70); s.inst(2,PNO,80,64,50); C=[0,3,4,0]; L_=[(0,.5),(2,.5),(4,1),(4,.5),(5,.5),(4,1), (5,.5),(5,.5),(7,1),(5,2), (4,.5),(4,.5),(6,1),(8,.5),(6,.5),(4,1), (7,1),(4,1),(7,2)]
    for r in range(3):
        for b in range(4): T=(r*4+b)*4; [s.n(2,tj(T+q),p,.4,hu(52)) for q in (0,1,2,3) for p in ch(ION,48,tief(C[b]))]
        t=r*16
        for k,d in L_: s.n(0,tj(t,.02),deg(ION,60,k),d*.86,hu(74)); s.n(1,tj(t,.03),deg(ION,60,k-2),d*.86,hu(60)); t+=d
    s.save('kinder6',.7,.6)
# ------------------------------------------------ Career Day
def beruf6():      # auf Zehenspitzen: Papa hat Kaertchen. h-Moll, 92
    s=Song(92); s.inst(0,FAG,104,60,56); s.inst(1,PIZ,92,44,54); s.inst(2,KLA,76,80,60); s.inst(3,CB,90,64,46); s.inst(9,0,60,64,40)
    for b in range(28):
        T=b*4; g=(0,0,3,4,0,5,3,4)[b%8]; [s.n(1,tj(T+q),deg(HM,47,tief(g)+k),.25,hu(58*u)) for q,k,u in ((0,0,1.),(1,2,.7),(2,4,.9),(3,2,.7))]; s.n(3,tj(T),unt(deg(HM,35,tief(g)),43),.6,hu(62)); b%2 and [s.n(9,T+q,77,.1,hu(24,3)) for q in (1,3)]
        if b%4 in (1,2): [s.n(0,tj(T+q),deg(HM,47,tief(g)+k),d,hu(74)) for q,k,d in (((0,4,.4),(.5,5,.4),(1,4,.9),(2.5,2,.4),(3,3,.8)) if b%4==1 else ((0,2,1.4),(2,0,1.4)))]
        if b%4==3: [s.n(2,tj(T+q),deg(HM,71,tief(g)+k),.25,hu(50)) for q,k in ((2,2),(2.5,1),(3,0))]
    s.save('beruf6',.55,.48)
def hamster6():      # ein kleiner Trauermarsch fuer einen Hamster. h-Moll, 52
    s=Song(52); s.inst(0,CELE,96,60,100); s.inst(1,CLO,84,70,100); s.inst(2,SLO,60,64,112)
    for b,g in enumerate((0,3,4,0,5,3,4,0)): T=b*4; [s.n(2,T,p,3.95,hu(40,2)) for p in ch(HM,47,tief(g))]; s.n(1,T,deg(HM,35,tief(g)),3.8,hu(52))
    mel(s,0,HM,71,[(0,1.5),(0,.5),(0,1),(2,1),(1,1.5),(0,.5),(-1,2),(0,1),(1,1),(2,1),(4,1),(2,3),(None,1),(5,1.5),(4,.5),(2,2),(3,1.5),(2,.5),(1,2),(1,1),(2,1),(-1,2),(0,4)],0,56,.95); s.save('hamster6',.88,.84)
def leer6(): duo('leer6',56,'a',pa=CLO,okP=1,moll=1,beg=PNO,muster='still',st=.9,vp=60,vb=30,room=.9,lev=.88,ende=0)      # der Wunsch; der leere Stuhl
# ------------------------------------------------ ein Sommer ohne Ende
def ferien6(): duo('ferien6',126,'abab',ma=STEEL,okM=1,beg=CLEAN,muster='off',st=0,bass=BASS,perc='strand',v=84,vb=38,room=.5,lev=.42,leg=.8,ma2=KALI)      # niemand stirbt; der beste Tag im Krankenhaus
def milch6(): duo('milch6',112,'ab',pa=ASAX,okP=1,moll=0,beg=JAZZG,muster='pompe',st=0,bass=BASS,perc='besen',vp=76,vb=34,room=.55,lev=.46,swing=1,legp=.85)      # Papa im Milchladen (zum ersten Mal in Dur)
def surf6(): duo('surf6',168,'aba',ma=CLEAN,okM=0,beg=MUTEG,muster='off',st=0,bass=BASS,perc='surf',v=88,vb=40,room=.55,lev=.46,leg=.8,ma2=TSAX)      # bester Sommer aller Zeiten
def zuviel6():      # nichts hoert mehr auf: dasselbe Lied haengt fest, wird schiefer und schneller. 176
    s=Song(176); s.inst(0,STEEL,96,44,46); s.inst(1,CLEAN,80,84,46); s.inst(2,TUB,98,64,40); s.inst(3,XYL,88,70,46); s.inst(4,BR,82,50,50); s.inst(9,0,92,64,36)
    for b in range(44):
        T=b*4; u=min(1,b/36); g=(0,4,5,3)[b%4]; k=b//8; r=unt(deg(ION,38,tief(g)))+k; s.n(2,T,r,.6,hu(80)); s.n(2,T+2,r+7 if r<36 else r-5,.6,hu(72)); [s.n(1,tj(T+q),p+k,.2,hu(46+20*u)) for q in (.5,1.5,2.5,3.5) for p in ch(ION,50,tief(g))]
        L_=[(0,4),(1,2),(1.5,4),(2,7),(2.5,4),(3,2),(3.5,4)] if b%2==0 else [(0,6),(1,4),(1.5,6),(2,8),(2.5,6),(3,4),(3.5,6)]
        for q,x in L_: p=deg(ION,62,x)+k; s.n(0,tj(T+q,.01+.03*u),p,.3,hu(82)); b>=12 and s.n(3,tj(T+q,.02),p+12+(1 if b>=28 and int(q*2)%3==0 else 0),.2,hu(50+30*u))
        if b>=20: [s.n(4,tj(T+q),p+k+(1 if b>=32 else 0),.25,hu(70+20*u)) for q in (1,2.5) for p in ch(ION,62,tief(g))]
        [s.n(9,T+q*.5,42,.1,hu(44,4)) for q in range(8)]; [s.n(9,T+q,c_,.2,hu(w_,4)) for q,c_,w_ in ((0,36,78),(1,38,70),(2,36,72),(3,38,74))]; b%8==7 and [s.n(9,T+2+i*.25,(50,50,48,48,45,45,41,41)[i],.2,70+i*4) for i in range(8)]
    s.save('zuviel6',.45,.4)
def muede6(): duo('muede6',52,'ab',ma=REC,okM=1,moll=1,beg=CELE,muster='wiege',st=1.,v=54,vb=34,room=.9,lev=.88,ma2=GLASS)      # sie kann nicht schlafen
# ------------------------------------------------ Mrs. Pepper: ein Walzer, der wartet
WZ=[(2,1),(4,1),(7,1),(9,2),(8,1),(8,1),(6,1),(4,1),(8,3),(1,1),(4,1),(6,1),(8,2),(6,1),(6,1),(7,1),(9,1),(7,3),(2,1),(4,1),(7,1),(11,2),(9,1),(9,1),(10,1),(12,1),(10,3),(8,1),(10,1),(9,1),(8,1),(6,1),(4,1),(7,3),(7,2),(None,1)]; WC=[0,0,4,4,4,4,0,0,0,0,3,3,4,4,0,0]
def walzer(name,bpm,rep=1,solo=PNO,zwei=None,dritt=None,beg=PNO,bass=None,st=.8,root=65,v=60,vb=34,room=.8,lev=.74,intro=2,ende=1,chor=0,perc=0,steig=0,okt=0):
    s=Song(bpm); s.inst(0,solo,102,56,84); s.inst(1,beg,80,46,74); s.inst(2,SLO,66,64,110); bass is not None and s.inst(3,bass,92,64,50); zwei is not None and s.inst(4,zwei,90,78,92); dritt is not None and s.inst(5,dritt,86,40,92); chor and s.inst(6,CHO,56,64,122); perc and s.inst(9,0,64,64,44)
    n_=intro+16*rep
    for b in range(n_):
        r=max(0,(b-intro)//16); g=tief(WC[(b-intro)%16] if b>=intro else 0); o=root+steig*r; T=b*3; s.n(3 if bass is not None else 1,tj(T),unt(deg(ION,o-24,g),45),.95 if bass is not None else 1.4,hu(vb*1.5 if bass is not None else vb*1.15)); [s.n(1,tj(T+q),p,.5,hu(vb)) for q in (1,2) for p in ch(ION,o-12,g)]
        if st: [s.n(2,T,p,2.96,hu((30+min(b,40)*.5)*st,2)) for p in ch(ION,o-12,g)]
        if chor and r>=chor-1 and b>=intro: [s.n(6,T,p,2.96,hu(44,2)) for p in ch(ION,o,g,(0,2))]
        if perc and b>=intro: s.n(9,T,36,.3,hu(44,3)); [s.n(9,T+q,42 if r<2 else 51,.2,hu(28,3)) for q in (1,2)]
    for r in range(rep):
        t=(intro+16*r)*3; o=root+steig*r+12*okt
        for k,d in WZ:
            if k is not None:
                s.n(0,tj(t,.01),deg(ION,o,k),d*.94,hu(v+r*4)); (zwei is not None and r>=1) and s.n(4,tj(t,.015),deg(ION,o,k-2),d*.94,hu(v-6+r*4)); (dritt is not None and r>=2) and s.n(5,tj(t,.015),deg(ION,o+12,k),d*.94,hu(v-4+r*3))
            t+=d
    if ende: T=n_*3; o=root+steig*(rep-1); [s.n(1,T+i*.14,p,4,hu(44)) for i,p in enumerate(deg(ION,o-24,k) for k in (0,4,7,9,11,14))]; st and [s.n(2,T,p,4,36) for p in ch(ION,o-12,0)]
    s.save(name,room,lev)
def pfeffer6(): walzer('pfeffer6',92,1,solo=PNO,beg=PNO,st=.7,v=58,room=.82,lev=.76)      # hunderteins, ein Koffer, ein Tennisball
def bus6(): walzer('bus6',76,1,solo=ACC,beg=GIT,st=.7,v=52,vb=34,room=.85,lev=.8,ende=1)      # der letzte Bus nach Hause
def schnee6(): walzer('schnee6',84,1,solo=CELE,okt=1,beg=HARP,st=1.,v=54,vb=36,room=.88,lev=.84,ende=0)      # die Veranda im Schnee
def jung6():      # mit jedem Schritt ein bisschen juenger: derselbe Walzer, erst sehr langsam, dann immer schneller; Klavier, dann Geige, dann Floete und Chor
    import math; D_=JUNG
    B=36; v0,v1=1.45,3.35; k=(v1-v0)/B      # Schlaege je Sekunde: von langsam nach schnell
    roh=lambda b: math.log((v0+k*b)/v0)/k if b<=B else math.log(v1/v0)/k+(b-B)/v1
    W=lambda b: roh(b)*D_/roh(B)
    s=Song(60); s.inst(0,PNO,104,52,84); s.inst(1,PIZ,84,46,70); s.inst(2,SLO,68,64,108); s.inst(3,CB,94,64,50); s.inst(4,VIO,96,78,90); s.inst(5,FLO,92,40,92); s.inst(6,CHO,58,64,120); s.inst(7,HARP,78,50,90); s.inst(9,0,66,64,44); o=lambda b: 65+(2 if b>=6 else 0)
    for b in range(12):
        g=tief(WC[b]); r=o(b); u=.72+b*.028; [s.n(3 if b>=2 else 0,W(b*3),unt(deg(ION,r-24,g),45),W(b*3+1)-W(b*3),hu(64*u))]; [s.n(1 if b>=2 else 0,W(b*3+q),p,.3,hu(46*u)) for q in (1,2) for p in ch(ION,r-12,g)]; [s.n(2,W(b*3),p,W(b*3+3)-W(b*3)-.02,hu(30+b*2.4,2)) for p in ch(ION,r-12,g)]
        if b>=8: [s.n(6,W(b*3),p,W(b*3+3)-W(b*3)-.02,hu(44,2)) for p in ch(ION,r,g,(0,2))]
        if b>=4: s.n(9,W(b*3),36,.3,hu(38+b*2,3)); [s.n(9,W(b*3+q),51 if b>=8 else 42,.2,hu(26+b,3)) for q in (1,2)]
        if b>=6: [s.n(7,W(b*3+i*.5),deg(ION,r-12,g+k_),.6,hu(40)) for i,k_ in enumerate((0,2,4,7,4,2))]
    t=0
    for x,d in WZ:
        if t>=36: break
        r=o(t//3); e=W(min(36,t+d))-W(t)
        if x is not None: s.n(0,W(t),deg(ION,r,x),e*.94,hu(64+t*.4)); t>=12 and s.n(4,W(t),deg(ION,r,x-2),e*.94,hu(58+t*.5)); t>=24 and s.n(5,W(t),deg(ION,r+12,x),e*.94,hu(70))
        t+=d
    [s.n(c,W(36),p,3.4,v_) for c,p,v_ in ((3,31,64),(2,50,46),(2,55,46),(2,59,46),(2,62,46),(6,67,44),(6,71,44),(0,79,60),(4,74,56),(5,91,54))]; s.save('jung6',.78,.7)
def ball6(): walzer('ball6',116,2,solo=VIO,zwei=HORN,dritt=FLO,beg=HARP,bass=CB,st=1.5,v=74,vb=48,room=.86,lev=.82,intro=1,chor=1,steig=2)      # ein Hund und ein Tennisball
# ------------------------------------------------ was Herbst ist
def blatt6():      # Papa hebt ein Blatt auf; nach acht Takten kommt ihr Lied dazu. 72
    s=Song(72); s.inst(0,FLO,104,48,90); s.inst(1,HARP,84,44,92); s.inst(2,SLO,72,64,112); s.inst(3,CB,80,64,60); s.inst(4,CLO,108,78,88); s.inst(5,CHO,50,64,122); s.inst(6,GLK,60,70,100)
    C=[5,5]+[DUNKEL[g] for g in CA]+CA+CB_
    for b,g in enumerate(C): T=b*4; g=tief(g); h=min(1,.6+b*.035); [s.n(1,tj(T+i*.5),deg(ION,38,g+k),1.6,hu(42*h)) for i,k in enumerate((0,4,7,9,11,9,7,4))]; [s.n(2,T,p,3.98,hu(28+b*1.4,2)) for p in ch(ION,50,g)]; b>=10 and (s.n(3,T,unt(deg(ION,38,g)),3.8,hu(56)),[s.n(5,T,p,3.98,hu(26+b,2)) for p in ch(ION,62,g,(0,2))])
    mel(s,4,ION,50,PA,8,72,.98); mel(s,4,ION,50,PA,40,70,.98); mel(s,4,ION,50,PB,72,72,.98); mel(s,0,ION,74,MA,40,70,.97); mel(s,0,ION,74,MB,72,74,.97); [s.n(6,40+i*4,deg(ION,86,k),2,34) for i,k in enumerate((0,4,2,3,0,4,3,0))]
    T=104; [s.n(1,T+i*.12,p,5,46) for i,p in enumerate(deg(ION,38,k) for k in (0,4,7,9,11,14))]; [s.n(2,T,p,5,40) for p in ch(ION,50,0)]; s.save('blatt6',.86,.82)
def gefahr6():      # die Haende kommen naeher: tiefer Ton, eine Uhr, zwei Lieder, die sich fast beruehren. 60
    s=Song(60); s.inst(0,CB,96,64,80); s.inst(1,TREM,70,64,100); s.inst(2,FLO,70,36,110); s.inst(3,FAG,76,92,90); s.inst(9,0,60,64,60)
    for b in range(8): T=b*4; s.n(0,T,26,4,hu(56+b*4)); s.n(0,T,33,4,hu(44+b*4)); [s.n(1,T,p,4,hu(26+b*6)) for p in ((57,62) if b<4 else (57,62,63) if b<6 else (57,58,62,63))]; [s.n(9,T+q*.5,76,.1,hu(14+b*3,2)) for q in range(8)]
    [s.n(2,t,deg(ION,74,k),d,46) for t,k,d in ((2,4,.9),(3,2,.45),(3.5,4,.45),(4,7,2),(14,4,.9),(15,2,.45),(15.5,4,.45),(16,7,2))]; [s.n(3,t,deg(ION,50,k),d,54) for t,k,d in ((8,2,1.8),(10,0,1.8),(20,2,1.8),(22,0,1.8))]; s.save('gefahr6',.85,.8)
def gold6():      # nach dem Klatschen: beide Lieder zusammen, zum ersten Mal ganz. 76; der erste Schlag ist der Klatscher
    duo('gold6',76,'ab',ma=VIO,ma2=FLO,pa=CLO,pa2=HORN,okM=1,okP=1,beg=HARP,muster='fluss',st=1.5,bass=CB,chor=1.1,perc='gross',v=76,vp=80,vb=50,room=.88,lev=.84,intro=1,horn=1)
def seinrot6(): duo('seinrot6',60,'a',ma=CLO,okM=0,beg=HARP,muster='wiege',st=.9,v=62,vb=36,room=.9,lev=.87,ende=1)      # "That's her red.": Papa spielt IHR Lied
def halt6(): duo('halt6',66,'ab',ma=GIT,pa=CLO,okM=1,okP=1,beg=GIT,muster='wiege',st=1.,v=60,vp=58,vb=34,room=.86,lev=.82)      # eine Hand. Ein bisschen kalt.
def alles6():      # die Welt wird golden: volles Orchester. 88
    duo('alles6',88,'ab',ma=VIO,ma2=FLO,pa=HORN,pa2=CLO,okM=1,okP=1,beg=HARP,muster='fluss',st=1.7,bass=CB,chor=1.3,perc='gross',v=84,vp=90,vb=54,room=.88,lev=.84,intro=0,horn=1)
def nacht6(): duo('nacht6',58,'ab',ma=MBOX,pa=CLO,okM=2,okP=1,beg=HARP,muster='wiege',st=1.,v=52,vp=52,vb=32,room=.9,lev=.88)      # ein ganzer Herbst in einer Nacht
def arbeit6(): duo('arbeit6',80,'a',pa=FAG,okP=1,moll=1,beg=PIZ,muster='schleich',st=.5,bass=CB,vp=68,vb=40,room=.75,lev=.68,legp=.9,ende=1)      # Mantel, Sense, Schlitten
def licht6():      # am Ende der Strasse ist ein Licht. ein Akkord, der nicht aufhoert. 60
    s=Song(60); s.inst(0,SLO,86,64,120); s.inst(1,CHO,60,64,122); s.inst(2,CELE,70,70,110)
    for b,g in enumerate((3,3,0,0,3,3,4,4)): T=b*4; [s.n(0,T,p,4,hu(38+b*3,2)) for p in ch(ION,53,tief(g),(0,2,4,8))]; [s.n(1,T,p,4,hu(30+b*3,2)) for p in ch(ION,65,tief(g),(0,2))]; [s.n(2,tj(T+i),deg(ION,77,g+k),1.6,hu(34)) for i,k in enumerate((0,4,2,7))]
    s.save('licht6',.92,.9)
def beide6(): duo('beide6',58,'a',ma=PNO,pa=CLO,okM=1,okP=1,beg=PNO,muster='still',st=1.,v=52,vp=58,vb=30,room=.9,lev=.87,ende=1)      # "The best part of the job."
def ende6(): duo('ende6',126,'abab',ma=KLA,pa=FAG,okM=1,okP=1,beg=PIZ,muster='tupf',st=0,bass=BASS,perc='besen',v=74,vp=82,vb=50,room=.55,lev=.48,swing=1,leg=.82,legp=.85,ma2=None)      # Klarinette und Fagott: beide Lieder als ein lustiges Stueck
def name6():      # zwei Dinge zusammen gemacht; ihr Name. 84
    duo('name6',84,'ab',ma=FLO,ma2=VIO,pa=CLO,pa2=HORN,okM=1,okP=1,beg=HARP,muster='fluss',st=1.4,bass=CB,chor=.9,v=72,vp=72,vb=46,room=.86,lev=.82,intro=1)
# ------------------------------------------------ kurze Einwuerfe
def x_titel():      # NEVER CLAP: sie, er - und KLATSCH
    s=Song(160); s.inst(0,FLO,104,40,70); s.inst(1,FAG,112,88,60); s.inst(2,HARP,90,50,80); s.inst(3,TIM,104,64,80); s.inst(4,STR,96,64,80); s.inst(5,BR,90,64,70); s.inst(9,0,90,64,60)
    [s.n(0,q,deg(ION,74,k),d,84) for q,k,d in ((0,4,.45),(.5,2,.22),(.75,4,.22),(1,7,.9))]; [s.n(2,q,deg(ION,62,k),.6,60) for q,k in ((0,0),(.25,2),(.5,4),(.75,7),(1,9))]; [s.n(1,q,deg(ION,50,k),d,92) for q,k,d in ((2,2,.9),(3,0,.9))]
    [s.n(4,4,p,1.6,104) for p in (50,57,62,66,69,74)]; [s.n(5,4,p,1.2,92) for p in (38,45,50,54)]; s.n(3,4,38,1.5,104); [s.n(9,4,k,.3,96) for k in (39,49,36)]; s.save('x_titel',.6,.55)
def x_blatt():      # gelb, orange, rot: drei Stufen
    s=Song(72); s.inst(0,GLK,96,64,110); s.inst(1,HARP,90,64,110); [(s.n(0,i*1.3,p,2,70),[s.n(1,i*1.3+j*.06,q,2,56) for j,q in enumerate((p-24,p-12,p-5,p))]) for i,p in enumerate((86,90,93))]; s.save('x_blatt',.9,.88)
def qualle6():      # eine kleine Qualle, die schummelt. D-Lydisch, schwebend, 84
    s=Song(84); s.inst(0,VIB,100,56,110); s.inst(1,CELE,82,76,110); s.inst(2,SLO,62,64,118); s.inst(3,CB,70,64,60); LY=[0,2,4,6,7,9,11]
    for b,g in enumerate((0,0,1,1,0,0,1,0)): T=b*4; [s.n(2,T,p,3.98,hu(32,2)) for p in ch(LY,50,g)]; s.n(3,T,deg(LY,38,g),3.6,hu(48)); [s.n(1,tj(T+i*.5),deg(LY,74,g+k),1.2,hu(40)) for i,k in enumerate((0,2,4,6,7,6,4,2))]
    mel(s,0,LY,62,[(4,1.5),(3,.5),(4,1),(7,1),(6,1.5),(5,.5),(4,2),(3,1.5),(4,.5),(5,1),(8,1),(7,3),(None,1),(4,1.5),(3,.5),(4,1),(7,1),(9,1.5),(8,.5),(7,2),(5,1),(3,1),(1,1),(3,1),(4,4)],0,64,.96); s.save('qualle6',.9,.88)
def katze6():      # kein sehr vorsichtiger Kater. a-Moll, 104
    s=Song(104); s.inst(0,KLA,104,58,54); s.inst(1,PIZ,92,44,52); s.inst(2,BASS,100,64,36); s.inst(9,0,70,64,40); C=[0,0,3,0,5,4,0,4]
    for b in range(16):
        g=tief(C[b%8]); T=b*4; r=unt(deg(HM,33,g),43); [s.n(2,tj(T+sw(q)),r+o_,.5,hu(72)) for q,o_ in ((0,0),(1.5,7 if r<37 else -5),(2,0),(3.5,-1 if r>30 else 1))]; [s.n(1,tj(T+q),p,.2,hu(46)) for q in (1,3) for p in ch(HM,57,g)]; [s.n(9,T+sw(q),k_,.1,hu(v_,3)) for q,k_,v_ in ((0,36,38),(1,37,30),(1.5,42,20),(2,42,28),(3,37,32),(3.5,42,20))]
        if b%4 in (0,1): [s.n(0,sw(T+q),deg(HM,69,g+k),d,hu(70)) for q,k,d in (((0,0,.4),(.5,1,.3),(1,2,.4),(1.5,4,.9),(3,3,.4),(3.5,2,.4)) if b%4==0 else ((0,1,.4),(.5,0,.3),(1,-1,.9),(2.5,0,.3),(3,0,.6)))]
        if b%4==3: [s.n(0,T+2+i*.25,69+12-i,.2,hu(56)) for i in range(6)]
    s.save('katze6',.5,.42)
def hunde6(): walzer('hunde6',138,2,solo=FLO,zwei=KLA,beg=PIZ,bass=CB,st=.6,v=70,vb=44,room=.6,lev=.52,intro=1,perc=1,steig=2)      # die Hunde kommen angerannt
def x_kino():      # im Film rettet der Held die Welt. Zum vierhundertsten Mal: immer dieselben zwei Takte
    s=Song(132); s.inst(0,BR,104,64,60); s.inst(1,TRP,100,76,60); s.inst(2,STR,86,50,70); s.inst(3,TIM,100,64,60); s.inst(4,TUB,96,64,50); s.inst(9,0,90,64,50)
    for r in range(5):
        T=r*8; [(s.n(0,T+q,deg(ION,58,k),d*.9,92),s.n(1,T+q,deg(ION,70,k),d*.9,88)) for q,k,d in ((0,0,.75),(.75,0,.25),(1,4,1.),(2,7,1.5),(3.5,6,.5),(4,8,1.),(5,7,.5),(5.5,5,.5),(6,4,2.))]; [s.n(2,T+q*.5,p,.3,74) for q in range(16) for p in ch(ION,58,0 if q<8 else 3 if q<12 else 4)]; [s.n(3,T+q,46 if q<4 else 41,.4,88) for q in (0,1.5,2,4,5.5,6,7)]; [s.n(4,T+q,p,1.8,84) for q,p in ((0,34),(2,41),(4,39),(6,41))]; [s.n(9,T+q,k_,.3,v_) for q,k_,v_ in ((0,49,80),(0,36,80),(2,38,64),(4,36,72),(6,38,70),(7,38,58),(7.5,38,66))]
    s.save('x_kino',.55,.5)
def dumpf(name,neu,filt_):      # dasselbe Stueck hinter einer Tuer
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',D+name+'.wav','-af',filt_,D+neu+'.wav'],check=True); r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',D+neu+'.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; lu=float(re.search(r'I:\s+(-?[\d.]+)',r)[1]); J=D+'lu.json'; L=json.load(open(J)); L[neu]=lu; json.dump(L,open(J,'w')); print(neu,lu)
def kinder6_d(): dumpf('kinder6','kinder6_d','highpass=f=90,lowpass=f=620,lowpass=f=900,aecho=0.8:0.5:60:0.25')
BAN_=105; JUNG=13.70      # Laenge der Strasse im Schnee (p5)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and v.__code__.co_argcount==0 and k in re.findall(r'^def (\w+)\(\):',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
