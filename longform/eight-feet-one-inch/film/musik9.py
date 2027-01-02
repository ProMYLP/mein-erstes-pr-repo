# Eigene Musik fuer Film 9 (Mama 8 Fuss, Papa 1 Zoll): selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  musik9.py [stueck ...]
# EIN Lied im ganzen Film: der Walzer "One Dance". Er beginnt mit zwei Toenen (One - dance). Papa ist immer die Celesta ganz oben, Mama immer Fagott/Cello ganz unten.
# Erst wenn beide gleich gross sind, spielen sie dieselben Toene in derselben Lage. Und dann kommst du als dritte Stimme dazu.
import sys,os,re
from mus_lib import *
CELE,ACC,CLEAN,GLASS,WHIS,HARPS,REC,MUTEG,FID,DUL,MAN_,CFAG,BKL,MUTET,HRM=8,21,27,92,78,6,74,28,110,15,25,70,71,59,22
SKA=dict(ion=ION,aeo=AEO,dor=DOR,hm=HM,mix=[0,2,4,5,7,9,10])
# Melodie: (Stufe, Beginn in Achteln 0-6, Dauer) je Dreivierteltakt. In Moll ergibt sie genau die japanische Koto-Leiter (Hirajoshi).
A_=[[(7,0,4),(4,4,2)],[(5,0,6)],[(4,0,2),(5,2,2),(2,4,2)],[(1,0,6)],[(2,0,4),(4,4,2)],[(8,0,4),(7,4,2)],[(5,0,2),(4,2,2),(2,4,2)],[(4,0,6)]]
C_=[[(7,0,4),(4,4,2)],[(5,0,4),(8,4,2)],[(9,0,3),(8,3,1),(7,4,2)],[(8,0,6)],[(9,0,4),(11,4,2)],[(8,0,2),(7,2,2),(5,4,2)],[(4,0,2),(5,2,2),(8,4,2)],[(7,0,6)]]
B_=[[(2,0,2),(4,2,2),(5,4,2)],[(7,0,4),(5,4,2)],[(4,0,2),(2,2,2),(1,4,2)],[(2,0,6)],[(5,0,2),(7,2,2),(8,4,2)],[(9,0,4),(8,4,2)],[(7,0,2),(5,2,2),(7,4,2)],[(8,0,6)]]
HA={'A':[0,5,0,4,0,1,3,4],'C':[0,5,0,4,0,1,4,0],'B':[5,3,4,0,3,5,3,4]}; HH={}
rueck=lambda M:[[(k,6-a-d,d) for k,a,d in reversed(b)] for b in reversed(M)]
unt=lambda p,o=45: p if p<=o else p-12
POSI={'3':lambda p:p*.5,'4':lambda p:(0,1,1.5,2,3,3.5,4)[p]}; TAKT={'3':3.,'4':4.}; GRU={'3':(0,1.,2.),'4':(0,2.,3.)}
def lied(name,bpm,form='A',m='3',sc='ion',root=67,solo=MAN_,ok=0,zwei=None,zok=-1,drei=None,dok=0,beg=PIZ,muster='tanz',st=0.,bass=BASS,chor=0,horn=0,perc=None,v=70,vb=46,leg=.9,room=.6,lev=.52,intro=1,ende=1,wach=0.,ab=1,dab=1,gegen=None,loch=0,spiegel=0,schluss=None,vib=0,spalt=0,sbis=99,neun=0,taiko=0):
    s=Song(bpm); S_=SKA[sc]; Hb=TAKT[m]; G3=GRU[m]; X=POSI[m]; hij=sc=='hij'; cm=(lambda g: HH.get(g,g)) if hij else (lambda g:g)
    solo is not None and s.inst(0,solo,106,54,74); beg is not None and s.inst(1,beg,88,42,70); s.inst(2,SLO,74,64,112); bass is not None and s.inst(3,bass,96,64,44); zwei is not None and s.inst(4,zwei,96,80,80); chor and s.inst(5,CHO,62,64,122); horn and s.inst(6,HORN,84,40,100); drei is not None and s.inst(7,drei,88,68,90); gegen is not None and s.inst(8,gegen,84,30,96); perc and s.inst(9,0,80,64,42); taiko and s.inst(10,TAI,116,64,74); neun and s.inst(11,XYL,88,86,50)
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
        if taiko: [s.n(10,tj(T+q),k_,.5,hu(u*taiko*h)) for q,k_,u in (((0,43,106),(1.5,43,68),(2.,50,84),(3.,43,94),(3.5,50,58)) if m=='4' else ((0,43,102),(1.,50,52),(2.,50,64)))]
        if neun: [s.n(11,T+i_/3,deg(S_,root,tief(g)+(0,1,2,3,4,3,2,1,2)[i_]),.25,hu((66 if i_%3==0 else 52))) for i_ in range(9)]      # ein Schritt fuer sie, neun fuer dich
        if perc:
            a,b,c_=G3; K_={'klick':((0,76,34),(b,77,22),(c_,77,18)),'uhr':tuple((q,(76,77)[int(q)%2],20) for q in range(int(Hb))),'tamb':((0,54,46),(.5,54,16),(1.,54,22),(b,54,38),(b+.5,54,16),(c_,54,34),(c_+.5,54,18)),'daff':((0,64,66),(1.,62,34),(b,63,52),(c_,63,46),(c_+.5,62,30),(0,54,30),(b,54,24),(c_,54,24)),
              'gross':((0,36,66),(b,38,40),(c_,38,46),(0,54,36),(b,54,30),(c_,54,30),(.5,42,18),(1.,42,24),(b+.5,42,18),(c_+.5,42,22))+(((0,49,48),) if i%16==intro else ()),'marsch':((0,36,64),(1.,38,54),(2.,36,54),(3.,38,58),(3.5,38,34)),'snare':((0,38,48),(.5,38,20),(.75,38,24),(1.,38,38),(1.5,38,22),(2.,38,44),(2.75,38,24),(3.,38,40),(3.5,38,26)),'finger':((1.,39,20),(3.,39,24)),'winzig':((0,76,46),(.5,77,18),(1.,77,26),(2.,76,36),(2.5,76,18),(3.,77,32),(3.5,77,20),(0,81,16)),'schelle':((0,54,34),(.5,54,14),(1.,54,24),(1.5,54,14),(2.,54,26),(2.5,54,16)),'besen':((0,38,16),(1.,42,24),(2.,42,20),(1.5,42,10))}[perc]
            [s.n(9,tj(T+q,.005),k,.2,hu(u*h,3)) for q,k,u in K_]
    z=0
    for j,(i0,q) in enumerate(F_):
        N_={'A':A_,'B':B_,'C':C_}[q]; N_=rueck(N_) if spiegel else N_; vv=v+j*2*(1.6 if wach else .6)
        for b,takt in enumerate(N_):
            for k,a,d in takt:
                t=(i0+b)*Hb+X(a); D=(X(a+d)-X(a))*leg; z+=1; weg=(loch and z%loch==0) or (spalt and j<sbis and (b//spalt)%2==1)
                if solo is not None and not weg: s.n(0,tj(t,.007),deg(S_,root+12*ok,k),D,hu(vv)); vib and d>=3 and s.n(0,t+D*.5,deg(S_,root+12*ok,k+1),.07,vv-22)
                zwei is not None and ((j>=sbis or (b//spalt)%2==1) if spalt else j>=ab) and s.n(4,tj(t,.012),deg(S_,root+12*ok+12*zok,k),D,hu(vv-10)); drei is not None and j>=dab and s.n(7,tj(t,.012),deg(S_,root+12*ok+12*dok,k+2),D,hu(vv-16))
            gegen is not None and j>=ab and s.n(8,(i0+b)*Hb+(0 if b%2 else G3[1]),deg(S_,root-12,tief(C[i0+b])+(9,7,11,9,7,9,11,7)[b]),Hb*.8,hu(vv-14))
    T=len(C)*Hb
    if ende: beg is not None and [s.n(1,T+i*.07,p,4.5,vb) for i,p in enumerate(deg(S_,lo+12,k) for k in (0,4,7,9,11))]; st and [s.n(2,T,p,4.5,34*st) for p in ch(S_,mi,0)]; bass is not None and s.n(3,T,unt(deg(S_,lo,0)),3,58); solo is not None and s.n(0,T,deg(S_,root+12*ok,7),3.2,v-8)
    schluss and schluss(s,T); s.save(name,room,lev)
# ------------------------------------------------ a-c: die Familie, in der du die falsche Groesse hast
def haus9(): lied('haus9',172,'ACBC',root=65,solo=FAG,ok=-1,zwei=CELE,zok=2,spalt=2,beg=PIZ,muster='tanz',bass=TUB,perc='klick',v=88,vb=46,leg=.72,room=.5,lev=.42,intro=0)      # Mama (Fagott) und Papa (Celesta) abwechselnd
def such9(): lied('such9',104,'AB',m='4',sc='aeo',root=62,solo=BKL,ok=-1,beg=PIZ,muster='schleich',bass=PIZ,perc='uhr',v=70,vb=50,leg=.42,room=.56,lev=.5,intro=1,ende=0)      # niemand bewegt sich
def mitter9():      # Freitag, Mitternacht: Uhr, tiefe Saiten, die zwei ersten Toene des Lieds in Moll. 108
    s=Song(108); s.inst(0,BKL,106,56,72); s.inst(1,TREM,80,64,104); s.inst(2,CB,104,64,60); s.inst(3,KOTO,92,80,88); s.inst(4,TIM,96,64,90); s.inst(9,0,76,64,46)
    for b in range(6):
        T=b*4; s.n(2,T,(38,38,39,38,39,40)[b]-12,3.9,hu(58+b*5)); [s.n(1,T,p,3.98,hu(30+b*8)) for p in ((50,57),(50,57),(51,58),(50,57,62),(51,58,63),(52,56,58,62))[b]]; [s.n(9,T+q,(76,77)[int(q)%2],.1,hu(22+b*4,2)) for q in range(4)]
        b%2==0 and (s.n(0,tj(T),deg(AEO,50,7),1.6,hu(80)),s.n(0,tj(T+2),deg(AEO,50,4),1.4,hu(72))); b%2==1 and [s.n(3,T+1+i*.25,deg(AEO,74,k),.6,44+b*4) for i,k in enumerate((9,8,7,5,4,2))]; b>2 and [s.n(4,T+q*.5,38,.4,20+b*6+q*3) for q in range(8)]
    s.save('mitter9',.68,.62)
def taka9(): lied('taka9',92,'AB',sc='aeo',root=69,solo=SHA,ok=0,beg=KOTO,muster='zupf',st=1.,bass=CB,v=84,vb=54,room=.88,lev=.84,leg=.98,intro=1,horn=.4,vib=1)      # die Grosse Frau am Fenster
def mama9(): lied('mama9',160,'ACB',root=65,solo=FAG,ok=-1,zwei=KLA,zok=1,beg=PIZ,muster='tanz',st=.4,bass=TUB,perc='klick',v=84,vb=44,leg=.84,room=.55,lev=.48,ab=1,intro=0)      # der netteste Mensch der Welt
def samurai9(): lied('samurai9',150,'ACB',m='4',sc='aeo',root=69,solo=PIC,ok=1,zwei=KOTO,zok=-1,beg=KOTO,muster='klopf',bass=None,perc='winzig',v=78,vb=50,leg=.66,room=.52,lev=.46,ab=0,intro=0)      # Issun-boshi
def motte9(): lied('motte9',164,'B',m='4',sc='aeo',root=69,solo=VIO,ok=0,zwei=PIC,zok=1,beg=STR,muster='klopf',st=.6,bass=CB,perc='winzig',taiko=.8,v=84,vb=44,leg=.7,room=.6,lev=.55,ab=0,intro=0)      # er kaempfte mit einer Motte
def du9(): lied('du9',132,'ACB',root=67,solo=REC,ok=0,beg=GIT,muster='schrumm',bass=BASS,v=74,vb=42,leg=.86,room=.56,lev=.48,intro=0)      # du: genau in der Mitte
def allein9(): lied('allein9',84,'A',root=67,solo=REC,ok=0,beg=PNO,muster='still',st=.5,bass=None,v=62,vb=30,leg=.98,room=.88,lev=.84,intro=0)      # die falsche Groesse
def tasse9(): lied('tasse9',182,'AC',root=65,solo=XYL,ok=1,zwei=FAG,zok=-2,spalt=1,beg=PIZ,muster='tanz',bass=TUB,perc='klick',v=82,vb=44,leg=.6,room=.46,lev=.38,intro=0)
def herz9(): lied('herz9',80,'A',root=65,solo=CLO,ok=-1,beg=HARP,muster='wiege',st=1.3,bass=CB,v=72,vb=40,room=.9,lev=.87,leg=1.,intro=0,horn=.5)      # in ihrer Umarmung
def geburt9(): lied('geburt9',100,'AC',root=65,solo=MBOX,ok=1,beg=PNO,muster='wiege',st=.7,bass=None,v=64,vb=34,room=.86,lev=.82,leg=1.,intro=0)      # jeder Geburtstag
# ------------------------------------------------ d-e: wie sie sich kennengelernt haben (papaw/mamaw/beidew passen Takt fuer Takt aneinander)
def nacht9(): lied('nacht9',78,'AB',sc='aeo',root=69,solo=SHA,ok=0,beg=KOTO,muster='wiege',st=1.2,bass=CB,v=78,vb=50,room=.92,lev=.9,leg=1.,intro=1)
def winzig9(): lied('winzig9',138,'A',m='4',root=65,solo=CELE,ok=1,zwei=PIC,zok=0,beg=KOTO,muster='marsch',bass=None,perc='winzig',v=86,vb=46,leg=.6,room=.55,lev=.48,ab=0,intro=0)      # Halt!
def papaw9(): lied('papaw9',100,'ACB',root=65,solo=CELE,ok=1,beg=HARP,muster='wiege',st=.6,bass=None,v=72,vb=36,room=.88,lev=.85,leg=1.,intro=0)
def mamaw9(): lied('mamaw9',100,'ACB',root=65,solo=CLO,ok=-1,beg=HARP,muster='wiege',st=1.,bass=CB,v=78,vb=36,room=.88,lev=.85,leg=1.,intro=0)
def beidew9(): lied('beidew9',100,'ACB',root=65,solo=CELE,ok=1,zwei=CLO,zok=-2,beg=HARP,muster='wiege',st=1.3,bass=CB,horn=.6,v=76,vb=38,room=.88,lev=.85,leg=1.,intro=0,ab=0)
def warte9(): lied('warte9',100,'AC',root=65,solo=None,beg=HARP,muster='wiege',st=.7,bass=None,vb=38,room=.88,lev=.85,intro=0)      # nur die Begleitung: das Lied kommt erst mit dem Wunsch
def hammer9():      # der goldene Hammer: alles glitzert, nichts kommt zur Ruhe. 76
    s=Song(76); s.inst(0,CELE,104,76,104); s.inst(1,HARP,92,50,100); s.inst(2,SLO,66,64,120); s.inst(3,GLASS,56,64,124); s.inst(4,VIB,84,44,110); s.inst(5,CB,80,64,90)
    LY=[0,2,4,6,7,9,11]
    for b in range(14):
        T=b*3; g=(0,0,1,1,0,0,4,1)[b%8]; [s.n(1,tj(T+i*.25),deg(LY,53,g+k),1.2,hu(40+(i==0)*10)) for i,k in enumerate((0,4,7,9,11,14,16,14,11,9,7,4))]; [s.n(2,T,p,3.05,hu(30,2)) for p in ch(LY,65,g)]; s.n(3,T,deg(LY,77,g+4),3,28); s.n(5,T,deg(LY,29,g),2.9,hu(44))
        if b%2==0: s.n(0,tj(T+1),deg(LY,77,7),1.2,hu(70)); s.n(0,tj(T+2),deg(LY,77,4),1.6,hu(62))
        else: [s.n(0,T+1+i*.125,deg(LY,89,k),.8,hu(44)) for i,k in enumerate((0,2,4,7))]; s.n(4,tj(T+2),deg(LY,65,g+4),2,hu(54))
    s.save('hammer9',.92,.9)
def oger9(): lied('oger9',92,'AB',m='4',sc='aeo',root=57,solo=TUB,ok=-1,zwei=POS,zok=0,beg=STR,muster='marsch',bass=CB,taiko=1.,v=104,vb=54,leg=.78,room=.66,lev=.6,ab=0,intro=0,wach=.01)      # schwer, wuetend, ein bisschen dumm
def hof9(): lied('hof9',120,'A',root=65,solo=TRP,ok=0,zwei=HORN,zok=-1,beg=HARPS,muster='schrumm',st=.7,bass=CB,perc='schelle',v=82,vb=46,leg=.84,room=.72,lev=.66,ab=0,intro=0)      # in den Buechern heiratet er eine Prinzessin
# ------------------------------------------------ f-g: zwei Geheimnisse, ein Hammer
def gang9(): lied('gang9',116,'AC',root=65,solo=TUB,ok=-2,beg=PIZ,muster='tanz',bass=TUB,taiko=.7,neun=1,v=100,vb=34,leg=.9,room=.56,lev=.48,intro=0)      # ein Schritt fuer sie, neun fuer dich
def mathe9(): lied('mathe9',126,'A',m='4',sc='hm',root=62,solo=CELE,ok=1,zwei=FAG,zok=-2,spalt=1,beg=PIZ,muster='schleich',bass=PIZ,perc='klick',v=86,vb=52,leg=.5,room=.52,lev=.46,intro=0,ende=0)
def versteck9(): lied('versteck9',136,'ACBA',m='4',sc='dor',root=62,solo=KLA,ok=0,beg=PIZ,muster='schleich',bass=BASS,perc='finger',v=82,vb=54,leg=.55,room=.5,lev=.44,intro=1)      # wo versteckt man einen Hammer
def eis9(): lied('eis9',186,'AC',root=72,solo=GLK,ok=0,zwei=FLO,zok=0,beg=PIZ,muster='tanz',st=.5,bass=CB,perc='schelle',v=74,vb=42,leg=.9,room=.72,lev=.68,ab=0,intro=0)      # Papa laeuft Schlittschuh
def vorfreude9(): lied('vorfreude9',176,'ACBC',root=65,solo=CELE,ok=1,zwei=FAG,zok=-2,spalt=4,sbis=2,drei=VIO,dok=-1,beg=PIZ,muster='tanz',st=.6,bass=CB,perc='besen',v=86,vb=44,leg=.84,room=.56,lev=.5,dab=1,intro=0,wach=.006)      # beide putzen sich heraus
def leer9():      # "You can't do it.": wenige Klaviertoene. 56
    s=Song(56); s.inst(0,PNO,86,60,112); s.inst(1,SLO,54,64,120)
    for b,(g,n) in enumerate(((0,7),(5,4),(3,5),(4,1))): T=b*2; s.n(0,tj(T),deg(AEO,62,n),1.9,hu(52)); s.n(0,tj(T+1),deg(AEO,62,n-3),1.4,hu(40)); s.n(0,tj(T+.05),deg(AEO,38,tief(g)),2.,hu(36)); [s.n(1,T,p,2.,hu(28,2)) for p in ch(AEO,62,tief(g))]
    s.save('leer9',.92,.9)
# ------------------------------------------------ h-i: Mitternacht; andersherum
def coup9(): lied('coup9',112,'AB',m='4',sc='hm',root=62,solo=CELE,ok=1,zwei=TUB,zok=-3,spalt=2,beg=PIZ,muster='schleich',bass=PIZ,perc='uhr',st=.5,v=84,vb=54,leg=.46,room=.6,lev=.55,intro=1,wach=.018)
def griff9():      # beide greifen zu: alles steigt bis zum Glockenschlag. 96, 12 Schlaege = 7,5 s
    s=Song(96); s.inst(0,TREM,98,64,104); s.inst(1,TIM,104,64,90); s.inst(2,HARP,96,50,96); s.inst(3,CELE,100,84,96); s.inst(4,CB,104,64,80); s.inst(5,HORN,86,40,100)
    for b in range(6): T=b*2; [s.n(0,T,p+b,2.02,hu(40+b*11)) for p in (50,57,62)]; s.n(4,T,26+b,2,hu(62+b*6)); s.n(5,T,62+b,1.95,hu(38+b*10)); [s.n(1,T+q*.25,38+b,.3,26+b*10+q) for q in range(8)]; [s.n(2,T+i*.25,deg(AEO,62+b,(0,2,4,5,7,9,11,12)[i]),.6,hu(48+b*7)) for i in range(8)]; b>1 and [s.n(3,T+i*.5,deg(AEO,74+b,(7,4,7,9)[i]),.6,hu(50+b*7)) for i in range(4)]
    s.save('griff9',.74,.68)
def verkehrt9(): lied('verkehrt9',166,'ACB',root=65,solo=TUB,ok=-2,zwei=GLK,zok=3,spalt=2,beg=PIZ,muster='tanz',bass=TUB,perc='klick',v=98,vb=44,leg=.74,room=.5,lev=.42,intro=0)      # jetzt ist Papa die Tuba und Mama das Gloeckchen
def dunkel9(): lied('dunkel9',66,'A',sc='aeo',root=62,solo=CLO,ok=-1,beg=TREM,muster='trem',st=.8,bass=CB,v=70,vb=34,room=.9,lev=.87,leg=1.,intro=0)      # der Hammer ist leer
def lacht9(): lied('lacht9',112,'AC',root=65,solo=GLK,ok=1,beg=HARP,muster='wiege',st=1.,bass=None,v=52,vb=36,room=.9,lev=.87,leg=1.,intro=0)      # das ist deine Mama, sie lacht
def puppe9(): lied('puppe9',104,'ACB',root=65,solo=MBOX,ok=1,beg=MBOX,muster='wiege',bass=None,v=76,vb=44,room=.66,lev=.6,leg=1.,intro=0)      # im Puppenhaus
def puppes9(): lied('puppes9',104,'ACB',root=65,solo=MBOX,ok=1,zwei=VIO,zok=-1,beg=MBOX,muster='wiege',st=1.5,bass=CB,horn=.6,v=76,vb=44,room=.8,lev=.76,leg=1.,intro=0,ab=0)
# ------------------------------------------------ j-k: der Oger
def held9(): lied('held9',138,'A',m='4',sc='aeo',root=57,solo=TRP,ok=1,zwei=POS,zok=-1,beg=STR,muster='klopf',st=.9,bass=CB,horn=1.,perc='marsch',taiko=.9,v=100,vb=56,leg=.84,room=.66,lev=.6,ab=0,intro=0,ende=0)      # Papa, jetzt in gross
def drohn9():      # sie ist einen Zoll gross, mit einer Naehnadel. 63
    s=Song(63); s.inst(0,TREM,80,64,108); s.inst(1,CB,110,64,70); s.inst(2,KOTO,88,84,100); s.inst(3,GLK,84,90,104); s.inst(4,TAI,112,64,90)
    for b in range(5):
        T=b*4; s.n(1,T,33-(b%2),4,hu(66+b*4)); [s.n(0,T,p,4,hu(28+b*7)) for p in ((57,),(57,58),(57,64),(57,58,64),(57,63,64))[b]]; s.n(4,T,38,1.5,hu(70+b*6)); b and s.n(4,T+2.5,38,1,hu(50+b*6))
        [s.n(2,T+2+i*.25,deg(AEO,69,k),.8,40+b*3) for i,k in enumerate((7,5,4,2))]; b in (2,3) and (s.n(3,tj(T+.5),deg(AEO,81,7),1.4,64),s.n(3,tj(T+1.5),deg(AEO,81,4),1.6,58))
    s.save('drohn9',.84,.8)
def bauch9(): lied('bauch9',124,'A',m='4',root=65,solo=VIB,ok=0,beg=CLEAN,muster='tanz',st=.5,bass=BASS,perc='finger',v=72,vb=40,leg=.9,room=.8,lev=.78,intro=0)      # schoen hier drin: Fahrstuhlmusik im Oger
def kitzel9(): lied('kitzel9',176,'ACB',m='4',root=67,solo=PIC,ok=1,zwei=FAG,zok=-2,spalt=1,beg=PIZ,muster='tanz',bass=TUB,perc='klick',v=86,vb=46,leg=.42,room=.5,lev=.42,intro=0)      # er ist kitzlig
def erzaehl9(): lied('erzaehl9',126,'ACB',root=65,solo=KLA,ok=0,zwei=REC,zok=0,beg=GIT,muster='schrumm',st=.7,bass=BASS,v=76,vb=42,leg=.92,room=.62,lev=.56,ab=1,intro=0)      # du erzaehlst ihm alles
def passt9(): lied('passt9',100,'AC',root=65,solo=REC,ok=0,zwei=VIO,zok=0,beg=HARP,muster='zupf',st=1.6,bass=CB,horn=1.,chor=1.,v=84,vb=48,room=.84,lev=.8,leg=1.,intro=0,ab=0,wach=.03)      # er passt
# ------------------------------------------------ l: ein Tanz
def leise9(): lied('leise9',76,'AC',root=65,solo=PNO,ok=0,beg=PNO,muster='wiege',st=.8,bass=None,v=60,vb=32,room=.9,lev=.87,leg=1.,intro=0)      # dann schaust du die beiden an
def werden9():      # sie ist nicht mehr 8 Fuss gross und nicht mehr 1 Zoll: hoch und tief wandern aufeinander zu. 84
    s=Song(84); s.inst(0,SLO,98,64,112); s.inst(1,CELE,104,84,100); s.inst(2,CLO,106,44,90); s.inst(3,HARP,90,54,100); s.inst(4,HORN,84,40,104); s.inst(5,CHO,70,64,120)
    for i in range(7): T=i; s.n(1,tj(T),(101,98,96,93,89,84,77)[i],1.1,hu(58+i*3)); s.n(2,tj(T),(41,43,45,48,53,57,65)[i],1.05,hu(66+i*3))
    for b,(g,d) in enumerate(((0,2),(3,2),(4,3),(0,4))): T=(0,2,4,7)[b]; [s.n(0,T,p,d+.05,hu(46+b*9)) for p in ch(ION,53,tief(g))+ch(ION,65,tief(g))]; [s.n(3,T+i*.25,deg(ION,53,tief(g)+k),1.2,hu(46+b*4)) for i,k in enumerate((0,4,7,9,11,9,7,4)[:int(d*4)])]; b>1 and [s.n(5,T,p,d,hu(44+b*6)) for p in ch(ION,65,tief(g),(0,2))]; b>1 and s.n(4,T,deg(ION,53,tief(g)+4),d,hu(60))
    s.n(1,7,77,3,76); s.n(2,7,65,3.6,80); s.save('werden9',.88,.85)
def augen9():      # niemand muss hochschauen, niemand muss runterschauen: dieselben zwei Toene in derselben Hoehe. 60
    s=Song(60); s.inst(0,SLO,70,64,122); s.inst(1,CELE,98,80,110); s.inst(2,CLO,98,48,110); s.inst(3,HARP,76,64,110)
    for b in range(4): T=b*3; g=(0,5,3,4)[b]; [s.n(0,T,p,3.03,hu(34+b*3,2)) for p in ch(ION,53,tief(g))+[deg(ION,65,tief(g)+2)]]; s.n(3,T,deg(ION,41,tief(g)),2.8,hu(40)); s.n(3,tj(T+1),deg(ION,53,tief(g)+4),2,hu(34))
    for T,k,d in ((0,7,1.9),(2,4,1.),(3,5,2.8),(6,4,1.),(7,5,1.),(8,2,1.),(9,1,3.)): s.n(1,tj(T,.02),deg(ION,65,k),d,hu(60)); s.n(2,tj(T+.04,.02),deg(ION,65,k),d,hu(62))
    s.save('augen9',.92,.9)
def tanz9(): lied('tanz9',124,'AC',root=65,solo=VIO,ok=0,zwei=KLA,zok=0,drei=REC,dok=0,beg=HARP,muster='tanz',st=1.5,bass=CB,chor=1.1,horn=1.,v=88,vb=40,room=.8,lev=.76,leg=.98,intro=0,ab=0,dab=1,gegen=CLO,wach=.016,perc='besen')      # ein Tanz. Dann kommst du dazu.
# ------------------------------------------------ m: Montag
def ogerl9(): lied('ogerl9',150,'AC',root=65,solo=TUB,ok=-2,zwei=ACC,zok=2,beg=ACC,muster='tanz',bass=TUB,perc='klick',v=96,vb=40,leg=.8,room=.5,lev=.42,ab=0,intro=0)      # der Oger bleibt zum Fruehstueck
def marken9(): lied('marken9',100,'AC',root=65,solo=CLO,ok=-1,zwei=CELE,zok=2,drei=REC,dok=1,beg=PNO,muster='wiege',st=1.5,bass=CB,chor=.8,horn=.8,v=78,vb=40,room=.86,lev=.82,leg=1.,intro=0,ab=0,dab=0,wach=.02)      # drei neue Striche, alle gleich hoch
def kueche9(): lied('kueche9',172,'CBC',root=65,solo=FAG,ok=-1,zwei=CELE,zok=2,drei=VIO,dok=1,beg=PIZ,muster='tanz',st=1.,bass=CB,perc='besen',horn=.8,v=90,vb=46,leg=.86,room=.58,lev=.52,ab=0,dab=0,intro=0)      # quer durch die Kueche
def ende9(): lied('ende9',160,'C',root=65,solo=VIO,ok=0,zwei=CELE,zok=1,drei=KLA,dok=0,beg=GIT,muster='schrumm',st=1.1,bass=CB,perc='schelle',horn=.9,chor=.6,v=90,vb=46,leg=.9,room=.6,lev=.54,ab=0,dab=0,intro=0)
# ------------------------------------------------ kurze Einwuerfe
def x_titel9():      # Titel: riesig, winzig, beide zusammen
    s=Song(60); s.inst(0,TAI,120,64,90); s.inst(1,TUB,112,64,80); s.inst(2,CB,108,64,80); s.inst(3,CELE,112,84,90); s.inst(4,PIC,92,84,90); s.inst(5,KOTO,106,54,90); s.inst(6,STR,104,64,90); s.inst(7,BR,96,64,80); s.inst(8,TIM,108,64,80); s.inst(9,0,92,64,60)
    s.n(0,.0,43,.5,118); s.n(1,.0,29,.34,112); s.n(2,.0,29,.34,110); s.n(8,0,41,.4,100); s.n(3,.40,101,.3,112); s.n(4,.40,89,.14,84); [s.n(5,.46+i*.030,deg(AEO,62,k),.5,70+i*4) for i,k in enumerate((0,2,4,5,7,9,11,12))]
    t=.72; [s.n(6,t,p,1.1,106) for p in (53,60,65,69,72,77)]; [s.n(7,t,p,.9,98) for p in (41,48,53,57)]; [s.n(5,t+j*.014,p,1.6,104) for j,p in enumerate((65,69,72,77,81))]; s.n(8,t,41,1.2,112); s.n(0,t,43,1,120); s.n(1,t,29,.9,108); s.n(3,t,89,1.2,104); [s.n(9,t,k,.3,98) for k in (49,36,54)]; s.save('x_titel9',.64,.58)
def x_foto9():      # das letzte Foto: die zwei ersten Toene, tief und hoch zugleich
    s=Song(60); s.inst(0,HARP,100,56,104); s.inst(1,CELE,106,84,104); s.inst(2,CLO,98,44,104); s.inst(3,SLO,84,64,116)
    [s.n(0,i*.05,p,2.6,70+i*2) for i,p in enumerate((41,48,53,57,60,65,69))]; [s.n(3,0,p,2.6,56) for p in (53,57,60,65)]; s.n(1,.0,89,1.1,80); s.n(1,.9,84,1.8,74); s.n(2,.0,65,.9,80); s.n(2,.9,60,1.8,76); s.save('x_foto9',.86,.82)
def platte(quelle,ziel,hin=.35):      # dieselbe Aufnahme, wie sie aus einem alten Grammofon klingt: schmal, leicht eiernd, mit Knistern
    import numpy as np; from scipy.io import wavfile as wf; from scipy.signal import butter,sosfiltfilt
    r,x=wf.read(D+quelle+'.wav'); x=x.astype(np.float64).mean(1)/32768; n=len(x); t=np.arange(n)/r; w=t+.0016*np.sin(2*np.pi*.72*t)+.00022*np.sin(2*np.pi*5.1*t); y=np.interp(w,t,x)
    y=sosfiltfilt(butter(3,[330,3300],'band',fs=r,output='sos'),y); y=np.tanh(y/np.abs(y).max()*2.1)/2.1; g=np.random.default_rng(9); kn=np.zeros(n); k=g.integers(0,n-400,int(t[-1]*16)); [kn.__setitem__(slice(i,i+60),kn[i:i+60]+g.uniform(.1,1.)*np.exp(-np.arange(60)/g.uniform(4,16))*g.choice((-1,1))) for i in k]
    kn=sosfiltfilt(butter(2,[700,7000],'band',fs=r,output='sos'),kn); ra=sosfiltfilt(butter(2,[1200,6000],'band',fs=r,output='sos'),g.standard_normal(n))*(.7+.3*np.sin(2*np.pi*1.3*t)); y=y+kn*.045+ra*.0045
    y=y/np.abs(y).max()*.7; wf.write(D+ziel+'.wav',r,(np.stack([y,y],1)*32767).astype(np.int16)); o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',D+ziel+'.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; lu=float(re.search(r'I:\s+(-?[\d.]+)',o)[1]); J=D+'lu.json'; L=json.load(open(J)); L[ziel]=lu; json.dump(L,open(J,'w')); print(ziel,lu,'LUFS (Grammofon)')
def platte9(): platte('tanz9','platte9')
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and k in re.findall(r'^def (\w+9)\(',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
