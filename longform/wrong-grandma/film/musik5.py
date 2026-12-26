# Eigene Musik fuer den Oma-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  musik5.py [stueck ...]
# EIN Lied laeuft durch den ganzen Film ("Sit down"): in der Kueche als Swing aus dem Radio, donnerstags als Tango in Moll (der Tod),
# im Spiegel steht es auf dem Kopf (bis Oma dem Maedchen den Spiegel hinhaelt), und ganz am Ende ist es das Schlaflied, das er neun Jahre lang verschont hat.
import sys,os,re
from mus_lib import *
CELE,ACC,HRM,TANGO,CLEAN,JAZZG,MUTEG,ORG,TSAX,ASAX,GLASS,VOX,WHIS,SHAM,HARPS,BANJO,REC,MTR,FIDL,KCHOR,BSOLO=8,21,22,23,27,26,28,19,66,65,92,54,78,106,6,105,74,59,110,91,33
MIX=[0,2,4,5,7,9,10]
TA=[(4,1),(2,1.5),(3,.5),(4,1), (5,1),(4,1),(2,2), (3,1),(1,1.5),(2,.5),(3,1), (4,1),(2,1),(0,2), (4,1),(2,1.5),(3,.5),(4,1), (5,1),(6,1),(7,2), (6,1),(5,.5),(4,.5),(3,1),(1,1), (0,3),(None,1)]
TB=[(7,1.5),(6,.5),(5,1),(3,1), (4,1),(5,1),(4,2), (5,1.5),(4,.5),(3,1),(1,1), (2,1),(3,1),(2,2), (7,1.5),(6,.5),(5,1),(3,1), (4,1),(6,1),(7,1),(8,1), (9,2),(7,1),(5,1), (4,1),(6,1),(8,1),(None,1)]
TS=[(None if k is None else 4-k,d) for k,d in TA]      # auf den Kopf gestellt
CA,CB_,CS=[0,5,1,0,0,3,4,0],[3,0,1,5,3,4,5,4],[0,0,1,0,0,4,3,0]
TEIL=dict(a=(TA,CA),b=(TB,CB_),s=(TS,CS))
sw=lambda t,k=.16: t+(k if round(t*2)%2 and abs(t*2-round(t*2))<.02 else 0)
unt=lambda p,o=45: p if p<=o else p-12
def thema(name,bpm,form='ab',sc=ION,root=67,solo=PNO,okt=0,beg=HARP,muster='fluss',st=1,bass=None,zwei=None,intro=1,v=60,vb=38,room=.84,lev=.78,swing=0,perc=None,ende=1,wechsel=None,chor=0,leg=.97,oktav=0,frei=0,halt=0):
    s=Song(bpm); Q=sw if swing else (lambda t: t); s.inst(0,solo,102,58,86); beg is not None and s.inst(1,beg,82,44,86); s.inst(2,SLO,64,64,112); bass is not None and s.inst(3,bass,88,64,46)
    if zwei is not None: s.inst(4,zwei,72,84,92)
    if wechsel is not None: s.inst(7,wechsel,100,72,90)
    if chor: s.inst(5,CHO,50,64,122)
    if perc: s.inst(9,0,64,64,40)
    C=[TEIL[form[0]][1][0]]*intro; S_=[]
    for q in form: S_.append((len(C),q)); C+=TEIL[q][1]
    lo,mi=root-24,root-12
    for b,g in enumerate(C):
        T=b*4; g=tief(g); h=min(1,.72+b*.04); w=lambda q,k,d,u=1.,o=lo: s.n(1,tj(T+Q(q)),deg(sc,o,g+k),d,hu(vb*u*h))
        if beg is not None:
            if muster=='fluss': [w(i*.5,k,1.5,1.15 if i==0 else 1.) for i,k in enumerate((0,4,7,9,11,9,7,4))]
            elif muster=='wiege': [w(i,k,1.6,1.15 if i==0 else 1.) for i,k in enumerate((0,4,9,4))]
            elif muster=='still': [w(q,k,3.8) for q,k in ((0,0),(.10,4),(.2,9))]; (b%2) and [w(2,k,1.9,.7,mi) for k in (2,4)]
            elif muster=='pompe': [s.n(1,tj(T+q),p,.34,hu(vb*(1.1 if q in (1,3) else .72))) for q in range(4) for p in ch(sc,mi,g,(0,2,4,6) if sc is ION and g in (0,3,5) else (0,2,4))]
            elif muster=='tupf': [w(q,k,.4,u) for q,k,u in ((0,0,1.2),(1,4,.9),(1.5,7,.7),(2,2,1.),(3,4,.9),(3.5,7,.7))]
            elif muster=='haba': [w(q,k,d,u) for q,k,d,u in ((0,0,1.3,1.2),(1.5,4,.45,.9),(2,7,.9,1.),(3,4,.9,.95))]
        if muster=='marc': [s.n(1,tj(T+q),p,.30,hu(vb*u)) for q,u in ((0,1.2),(1,.8),(2,1.05),(3,.8),(3.5,.75)) for p in ch(sc,mi,g)]
        if st: a=(28+min(b,14)*.7)*st; [s.n(2,T,p,3.98,hu(a,2)) for p in ch(sc,mi,g)]
        if bass is not None: r=unt(deg(sc,lo,g)); s.n(3,tj(T),r,1.7,hu(64)); s.n(3,tj(T+2),unt(deg(sc,lo,g+4)),1.5,hu(56)) if muster in ('pompe','tupf','marc') else s.n(3,tj(T+2),r+(12 if r<34 else 0),1.6,hu(46))
        if zwei is not None and b>=intro+(8 if len(form)>1 else 0): s.n(4,tj(T),deg(sc,mi,g+(4 if b%2 else 2)),3.9,hu(46,3))
        if chor and b>=intro+4: [s.n(5,T,p,3.98,hu(36+min(b,16)*.8,2)) for p in ch(sc,root,g,(0,2))]
        if perc=='besen': [s.n(9,tj(T+Q(q),.006),k,.2,hu(u,4)) for q,k,u in ((0,36,36),(0,51,30),(1,51,38),(1,44,30),(1.5,51,20),(2,51,30),(3,51,38),(3,44,30),(3.5,51,20),(1,40,18),(3,40,20))]
        elif perc=='tango': [s.n(9,tj(T+q,.006),k,.2,hu(u,4)) for q,k,u in ((0,36,46),(2,36,34),(3.5,38,22),(1,37,20),(3,37,22))]
        elif perc=='klick': [s.n(9,tj(T+q,.006),k,.2,hu(u,4)) for q,k,u in ((0,76,34),(1,77,24),(2,76,30),(3,77,24),(3.5,77,16))]
        elif perc=='uhr': [s.n(9,T+q,(76,77)[q%2],.1,hu(20,2)) for q in range(4)]
    (not frei) and mel(s,0,sc,root+12*okt,[(2,.5),(3,.5)] if form[0]=='a' else [(5,.5),(6,.5)] if form[0]=='b' else [(2,.5),(1,.5)],intro*4-1,v-6,.95)
    for j,(b0,q) in enumerate(S_):
        N=list(TEIL[q][0]); k=7 if (wechsel is not None and j%2) else 0; last=j+1==len(S_)
        if q=='b' and last: N[-4:]=[(4,1),(1,1),(0,2)]
        if q=='b' and not last: N[-1]=(3,1)
        if q=='a' and not last: N[-1:]=[(2,.5),(3,.5)] if S_[j+1][1]!='b' else [(5,.5),(6,.5)]
        t=b0*4
        for x,d in N:
            if x is not None: a=Q(t-b0*4)+b0*4; e=Q(t+d-b0*4)+b0*4; s.n(k,tj(a,.008),deg(sc,root+12*okt,x),(e-a)*leg,hu(v+j*3)); oktav and s.n(k,tj(a,.008),deg(sc,root+12*okt-12,x),(e-a)*leg,hu(v-10))
            t+=d
    if ende: T=len(C)*4; [s.n(1 if beg is not None else 2,T+i*.12,p,5,44) for i,p in enumerate(deg(sc,lo,k) for k in (0,4,7,9,11,14))]; s.n(0,T,root+12*okt,4,v-10); st and [s.n(2,T,p,5,34) for p in ch(sc,mi,0)]; bass is not None and s.n(3,T,unt(lo),3,54)
    s.save(name,room,lev)
def band(name,bpm,form='aaba',root=67,sc=ION,voll=1,solo=KLA,zwei=TRP,intro=2,schluss=1,v=72,room=.5,lev=.42):      # die Kueche voller Leute: kleine Swing-Kapelle
    s=Song(bpm); s.inst(0,solo,104,56,50); s.inst(1,CLEAN if voll>1 else JAZZG,78,42,40); s.inst(2,BASS,104,64,36); s.inst(3,zwei,92,76,52); s.inst(4,POS,82,50,50); s.inst(5,TSAX,78,84,50); s.inst(6,PNO,74,40,46); s.inst(9,0,86,64,38)
    C=[0,4][:intro] if intro<3 else [0,5,1,4]; S_=[]
    for q in form: S_.append((len(C),q)); C+=TEIL[q][1]
    lo,mi=root-24,root-12; n_=len(C)
    for b,g in enumerate(C):
        T=b*4; g=tief(g); r=unt(deg(sc,lo,g),43); nx=unt(deg(sc,lo,tief(C[(b+1)%n_])),43); W=[r,unt(deg(sc,lo,g+2),46),unt(deg(sc,lo,g+4),48),nx+(1 if nx<=r else -1)]
        [s.n(2,tj(T+i),p,.92,hu(74 if i%2==0 else 66)) for i,p in enumerate(W)]
        [s.n(1,tj(T+q),p,.26,hu(50 if q%2 else 34)) for q in range(4) for p in ch(sc,mi,g,(2,4,6))]
        f=b%8==7; [s.n(9,tj(T+sw(q),.006),k,.2,hu(u,4)) for q,k,u in ((0,36,50),(0,51,40),(1,51,52),(1,44,40),(1.5,51,28),(2,36,36),(2,51,40),(3,51,52),(3,44,40),(3.5,51,28),(1,38,30 if voll<2 else 48),(3,38,34 if voll<2 else 52))]
        if f: [s.n(9,T+q,k,.2,hu(u,4)) for q,k,u in ((2,48,52),(2.33,48,48),(2.66,45,54),(3,45,56),(3.33,41,60),(3.66,41,64))]
        if voll>1 and b>=intro and b%4 in (1,3): [s.n(c_,tj(T+q),p,.30,hu(72)) for q in (1.66,3) for c_,p in zip((3,4,5),ch(sc,root,g,(2,0,-3)))]
        if voll and b%2==0: [s.n(6,tj(T+q),p,.3,hu(40)) for q in (1.66,) for p in ch(sc,root,g,(0,2,4))]
    if intro: [s.n(6,T_+sw(q),deg(sc,root,k),.3,hu(60)) for T_ in range(0,intro*4,4) for q,k in ((0,4),(.5,5),(1,4),(1.5,2),(2,4))]; [s.n(9,intro*4-1+i*.33,38,.15,40+i*10) for i in range(3)]
    for j,(b0,q) in enumerate(S_):
        N=list(TEIL[q][0]); last=j+1==len(S_); k=3 if q=='b' else 0; o=0 if q=='b' else (12 if j>=2 else 0)
        if not last: N[-1]=(3,1)
        t=b0*4
        for x,d in N:
            if x is not None:
                a=sw(t); e_=sw(t+d); p=deg(sc,root+o,x); s.n(k,tj(a,.008),p,(e_-a)*(.78 if d<=1 else .9),hu(v+(6 if d>=1.5 else 0)))
                if j>=1 and voll>1: s.n(5,tj(a,.01),deg(sc,root,x-2),(e_-a)*.8,hu(v-14))
                if d>=2 and q=='a': s.n(k,a+1.,deg(sc,root+o,x+1),.3,hu(v-14)); s.n(k,a+1.33,p,.5,hu(v-10))
            t+=d
    if schluss:
        T=n_*4; [s.n(c_,T+sw(q),p,.28 if q<3 else 2.2,hu(84)) for q in (0,.5,1.5,3) for c_,p in zip((0,3,4,5),(deg(sc,root+12,0),deg(sc,root,4),deg(sc,root,2)-12,deg(sc,root,0)))]; [s.n(9,T+sw(q),k,.2,u) for q,k,u in ((0,36,70),(.5,38,60),(1.5,38,64),(2,45,50),(2.33,45,56),(2.66,41,62),(3,36,84),(3,49,80))]; [s.n(2,T+sw(q),p,.4 if q<3 else 2,80) for q,p in ((0,unt(lo,43)),(1.5,unt(lo+7,43)),(3,unt(lo,43)))]; [s.n(1,T+3,p,2,60) for p in ch(sc,mi,0,(0,2,4,6))]
    s.save(name,room,lev)
# ------------------------------------------------ die Kueche, das Haus
def radio5(): band('radio5',138,'aaba',voll=1)      # Suppe um Mitternacht
def montage5(): band('montage5',152,'aabaa',voll=2,solo=KLA,zwei=TRP,intro=2,v=78)      # was aus allen wurde
def tusch5(): band('tusch5',168,'ba',voll=2,solo=TRP,zwei=TSAX,intro=1,v=80)      # SHOES!
def acht5():      # die Kuechentuer geht auf: acht in Hausschuhen. g-Moll, 132
    s=Song(132); s.inst(0,TRP,100,70,56); s.inst(1,POS,96,50,56); s.inst(2,TSAX,90,84,50); s.inst(3,BASS,104,64,36); s.inst(4,CLEAN,80,40,40); s.inst(5,TIM,96,64,70); s.inst(9,0,96,64,42)
    RI=[(0,.5),(0,.5),(2,.5),(3,1.),(2,.5),(0,1)]
    for b in range(10):
        T=b*4; f=min(1,.5+.07*b); g=(0,0,3,0,5,3,4,4,0,0)[b]; [s.n(9,T+q*.5,38,.1,hu((28+b*5)*(1.25 if q%2==0 else .8),3)) for q in range(8)]; [s.n(9,T+q,36,.2,hu(60*f)) for q in (0,2)]; [s.n(3,T+q,unt(deg(HM,43,tief(g)))+o,.7,hu(76)) for q,o in ((0,0),(1.5,0),(2,12 if g==0 else 0),(3,0))]
        if b>=2: t=T; [(s.n(c_,sw(T+sum(d for _,d in RI[:i])),deg(HM,p_,tief(g)+k),d*.8,hu((60+b*4)))) for i,(k,d) in enumerate(RI) for c_,p_ in ((1,55),(2,67))]
        if b>=4: [s.n(0,sw(T+q),deg(HM,67,tief(g)+k),d,hu(70+b*3)) for q,k,d in ((0,4,.9),(1.5,5,.4),(2,4,1.8))]
    [s.n(c_,40+q,p,.3 if q<1 else 2,96) for q in (0,.66,1.33) for c_,p in ((0,79),(1,58),(2,74),(0,82))]; [s.n(9,40+q,k,.2,96) for q,k in ((0,36),(.66,38),(1.33,49),(1.33,36))]; s.n(3,41.33,31,2,90); s.save('acht5',.55,.48)
def parade5():      # einer nach dem anderen gegen den Tod: Bass, Besen, Gitarre; darueber je ein Einwurf. g-Moll, 126
    s=Song(126); s.inst(0,BASS,108,64,36); s.inst(1,MUTEG,82,40,40); s.inst(2,JAZZG,70,86,50); s.inst(3,KLA,74,60,60); s.inst(9,0,92,64,40); C=[0,0,3,0,5,3,4,0]
    for b in range(36):
        g=tief(C[b%8]); T=b*4; r=unt(deg(HM,43,g),43); [s.n(0,tj(T+q),r+o,d,hu(u)) for q,o,d,u in ((0,0,.8,84),(1.5,7 if r<37 else 0,.4,66),(2,0,.8,78),(3,7 if r<37 else -5,.4,68),(3.5,10 if r<36 else -2,.4,62))]
        [s.n(1,tj(T+sw(q)),p,.18,hu(48)) for q in (1,2.5,3) for p in ch(HM,55,g)]; [s.n(9,tj(T+sw(q),.006),k,.2,hu(u,4)) for q,k,u in ((0,36,58),(1,38,40),(2,36,48),(2.5,36,30),(3,38,44),(0,42,34),(.5,42,22),(1,42,34),(1.5,42,22),(2,42,34),(2.5,42,22),(3,42,34),(3.5,46,24))]
        if b%8==7: [s.n(9,T+2+i*.25,(48,48,45,45,43,43,41,41)[i],.2,46+i*4) for i in range(8)]
        if b%4==3: [s.n(3,sw(T+q),deg(HM,67,g+k),.3,hu(56)) for q,k in ((0,0),(.5,2),(1,1))]
    s.save('parade5',.5,.42)
# ------------------------------------------------ das Lied als Schlaflied, als Klage, auf dem Kopf
def haus5(): thema('haus5',118,'ab',solo=KLA,beg=PIZ,muster='tupf',st=0,bass=BASS,zwei=FAG,v=64,vb=48,room=.55,lev=.48,swing=1,perc='klick',intro=1)      # drei Regeln
def wiege5(): thema('wiege5',66,'ab',solo=MBOX,okt=1,beg=HARP,muster='fluss',v=56,vb=34,zwei=CLO,room=.88,lev=.84)      # ein Baby
def krank5(): thema('krank5',60,'a',sc=HM,solo=MBOX,okt=1,beg=PNO,muster='still',v=52,vb=34,room=.9,lev=.88,ende=0,perc='uhr')      # es war ein Donnerstag
def spiegel5(): thema('spiegel5',76,'s',sc=HM,root=69,solo=CELE,okt=0,beg=GLASS,muster='still',v=56,vb=44,room=.9,lev=.9,ende=0,zwei=VOX)      # das Lied steht Kopf
def spiegelwarm5():      # erst verkehrt herum, dann (sie sieht sich zum ersten Mal selbst) richtig herum. A-Dur, 70
    s=Song(70); s.inst(0,CELE,100,60,110); s.inst(1,HARP,84,44,100); s.inst(2,SLO,78,64,112); s.inst(3,FLO,86,76,96); s.inst(4,CLO,76,84,96); C=[0,0,1,0]+CA+[0]
    for b,g in enumerate(C): g=tief(g); T=b*4; f=.5 if b<4 else min(1,.6+.05*b); [s.n(1,tj(T+i*.5),deg(ION,45,g+k),1.6,hu(40*f)) for i,k in enumerate((0,4,7,9,11,9,7,4) if b>=4 else (0,None,4,None,7,None,4,None)) if k is not None]; [s.n(2,T,p,3.98,hu(44*f,2)) for p in ch(ION,57,g)]; (b>=6) and s.n(4,T,deg(ION,45,g+4),3.9,hu(48))
    mel(s,0,ION,81,TS[:14],0,46,1.); mel(s,3,ION,69,TA,16,64,1.); mel(s,0,ION,81,TA[14:],32,50,1.); s.n(3,48,69,4,54); [s.n(1,48+i*.12,p,5,42) for i,p in enumerate((45,52,57,61,64,69,73))]; s.save('spiegelwarm5',.88,.85)
def wartet5(): thema('wartet5',56,'ba',sc=HM,solo=PNO,okt=0,beg=PNO,muster='still',st=.9,v=56,vb=34,zwei=CLO,room=.88,lev=.86,frei=1)      # seit 1950
def jacke5(): thema('jacke5',60,'a',sc=ION,solo=CLO,okt=-1,beg=HARP,muster='wiege',v=66,vb=38,st=1.1,room=.88,lev=.86,frei=1)      # die Jacke geht bis zum Boden
def zwei5(): thema('zwei5',64,'ab',solo=GIT,okt=0,beg=HARP,muster='wiege',v=66,vb=34,st=1.1,zwei=CLO,wechsel=VIO,room=.88,lev=.85)      # eine kleine Hand nimmt eine grosse
def regen5(): thema('regen5',58,'a',sc=HM,solo=CLO,okt=-1,beg=PNO,muster='still',v=62,vb=34,st=.9,room=.88,lev=.86,frei=1)      # du bist ganz nass, komm rein
def schuerze5(): thema('schuerze5',58,'ab',solo=CLO,okt=-1,beg=HARP,muster='wiege',v=68,vb=36,st=1.,zwei=OBO,room=.88,lev=.85,frei=1)      # du haeltst dich an ihrer Schuerze fest
def oben5(): thema('oben5',54,'a',solo=PNO,okt=1,beg=PNO,muster='still',v=50,vb=30,st=.8,room=.9,lev=.88,ende=0,frei=1)      # ganz besonders heute
def verstehen5(): thema('verstehen5',72,'ba',solo=PNO,okt=0,beg=HARP,muster='fluss',v=66,vb=36,st=1.3,bass=CB,zwei=HORN,wechsel=STR,chor=1,room=.86,lev=.82)      # sie war donnerstags nie krank
def keiner5(): thema('keiner5',58,'a',sc=HM,solo=KLA,okt=-1,beg=HARP,muster='still',v=62,vb=34,st=.8,room=.86,lev=.84,ende=0,frei=1)      # und niemand hat Angst
def abgeholt5(): thema('abgeholt5',80,'ab',solo=REC,okt=0,beg=GIT,muster='wiege',v=62,vb=42,st=1.,bass=BASS,zwei=CELE,room=.78,lev=.7)      # jemand ist da. Jeden Tag.
def alt5(): thema('alt5',108,'ab',solo=PNO,okt=0,beg=JAZZG,muster='pompe',v=62,vb=34,st=0,bass=BASS,swing=1,perc='besen',zwei=KLA,room=.62,lev=.52)      # Oma ist 104
def schluss5(): thema('schluss5',60,'a',solo=MBOX,okt=1,beg=HARP,muster='wiege',v=54,vb=32,st=1.,room=.9,lev=.88,ende=0,frei=1)      # du bist zu duenn
# ------------------------------------------------ Donnerstag: der Tango
def tango(name,bpm,form='aab',sc=HM,root=67,solo=TANGO,wechsel=VIO,st=.6,v=74,perc='tango',schluss=1,intro=2,vb=46,room=.62,lev=.55,zwei=None,dicht=0):
    s=Song(bpm); s.inst(0,solo,102,56,64); s.inst(1,PNO,84,46,56); s.inst(2,SLO,70,64,90); s.inst(3,CB,96,64,50); s.inst(4,wechsel,98,78,74); s.inst(5,PIZ,72,36,56); zwei is not None and s.inst(6,zwei,80,84,70); s.inst(9,0,60,64,40)
    C=[0]*intro; S_=[]
    for q in form: S_.append((len(C),q)); C+=TEIL[q][1]
    lo,mi=root-24,root-12
    for b,g in enumerate(C):
        g=tief(g); T=b*4; r=unt(deg(sc,lo,g),43); u=min(1,.8+b*.02)
        [s.n(3,tj(T+q,.006),p,d,hu(w_*u)) for q,p,d,w_ in ((0,r,1.2,74),(1.5,r+7,.4,56),(2,r+(12 if r<36 else 0),.8,66),(3,r+7,.8,60))]; [s.n(1,tj(T+q,.006),p,.28,hu(vb*w_*u)) for q,w_ in ((0,1.2),(1.5,.8),(2,1.),(3,.9)) for p in ch(sc,mi,g)]
        if b%4==3: s.n(3,T+3.5,r-1 if r>29 else r+1,.4,60); s.n(1,T+3.5,deg(sc,mi,g)-1,.3,vb)
        if st: [s.n(2,T,p,3.98,hu(36*st*(1+.02*b),2)) for p in ch(sc,mi,g)]
        if dicht: [s.n(5,tj(T+i*.5,.006),deg(sc,mi,g+k),.3,hu(44)) for i,k in enumerate((0,4,2,4,7,4,2,4))]
        if perc: [s.n(9,tj(T+q,.006),k,.2,hu(w_,4)) for q,k,w_ in ((0,36,40),(1.5,37,26),(2,36,30),(3,37,30),(3.5,40,16))]
    for j,(b0,q) in enumerate(S_):
        N=list(TEIL[q][0]); k=4 if j%2 else 0; t=b0*4; j+1<len(S_) and N.__setitem__(-1,(3,1))
        for x,d in N:
            if x is not None:
                p=deg(sc,root,x); s.n(k,tj(t,.008),p,d*(.62 if d<=1 else .94),hu(v+(8 if d>=1.5 else 0))); zwei is not None and j>=1 and s.n(6,tj(t,.01),deg(sc,root-12,x),d*.9,hu(v-16))
                if d>=2: s.n(k,t+d-.25,deg(sc,root,x-1),.2,hu(v-14))
            t+=d
    if schluss: T=len(C)*4; [s.n(1,T+q,p,.3,hu(w_)) for q,w_ in ((0,60),(1,86)) for p in ch(sc,mi,0)]; [s.n(3,T+q,p,.4,86) for q,p in ((0,r+7 if r<36 else r-5),(1,unt(lo,43)))]; s.n(0,T,deg(sc,root,4),.4,v); s.n(0,T+1,root,.4,v+8)
    s.save(name,room,lev)
def tango5(): tango('tango5',112,'aabab')      # da sitzt er, in schwarzen Hausschuhen
def viele5():      # 468 Donnerstage: erst einer allein, dann alle; zuletzt Dur. g -> G, 132
    s=Song(132); s.inst(0,TANGO,104,56,64); s.inst(1,PNO,86,46,56); s.inst(2,STR,84,64,90); s.inst(3,CB,98,64,50); s.inst(4,VIO,98,78,74); s.inst(5,PIZ,74,36,56); s.inst(6,CHO,60,64,115); s.inst(9,0,72,64,40); s.inst(7,GLK,54,90,90)
    for z,(sc,st,pf) in enumerate(((HM,0,0),(HM,.8,1),(ION,1.3,2))):
        for b,g in enumerate(CA):
            g=tief(g); T=(z*8+b)*4; r=unt(deg(sc,43,g),43); [s.n(3,tj(T+q,.006),p,d,hu(56+z*10)) for q,p,d in ((0,r,1.2),(1.5,r+7,.4),(2,r,.8),(3,r+7,.8))]; [s.n(1,tj(T+q,.006),p,.28,hu(36+z*8)) for q in (0,1.5,2,3) for p in ch(sc,55,g)]
            if st: [s.n(2,T,p,3.98,hu(40*st,2)) for p in ch(sc,55,g)]
            if pf: [s.n(5,tj(T+i*.5,.006),deg(sc,55,g+k),.3,hu(40+pf*4)) for i,k in enumerate((0,4,2,4,7,4,2,4))]; [s.n(9,tj(T+q,.006),k,.2,hu(w_+pf*6,4)) for q,k,w_ in ((0,36,40),(1,38,18),(1.5,37,24),(2,36,34),(3,38,24),(3.5,38,18))]
            if pf==2: [s.n(6,T,p,3.98,hu(48,2)) for p in ch(sc,67,g,(0,2))]
        mel(s,0,sc,67,TA,z*32,70+z*6,.86); z and mel(s,4,sc,67+(12 if z==2 else 0),TA,z*32,66+z*8,.96); (z==2) and mel(s,7,sc,91,TA,z*32,44,.6)
    [s.n(2,96,p,4,66) for p in (43,55,59,62,67)]; [s.n(1,96+i*.1,p,4,64) for i,p in enumerate((43,50,55,59,62,67,71))]; s.n(3,96,31,3,80); s.save('viele5',.7,.62)
def koenig5(): thema('koenig5',72,'aba',solo=TANGO,okt=0,beg=GIT,muster='haba',v=66,vb=40,st=1.1,bass=CB,zwei=CLO,wechsel=VIO,room=.8,lev=.74)      # er hatte die ganze Zeit einen Koenig: derselbe Tango, in Dur
def vorsicht5(): thema('vorsicht5',144,'ab',sc=HM,solo=PIZ,okt=0,beg=MAR,muster='tupf',st=0,bass=FAG,v=84,vb=40,room=.5,lev=.42,perc='klick',zwei=KLA,leg=.5)      # heute darf sie gar nichts
def kirche5():      # ein altes Bild in einer Kirche in Schweden: derselbe Tango, 500 Jahre frueher. g-Moll, 100
    s=Song(100); s.inst(0,HARPS,104,58,90); s.inst(1,ORG,64,64,115); s.inst(2,CB,80,64,70); s.inst(3,REC,72,80,96)
    for b,g in enumerate(CA): g=tief(g); T=b*4; [s.n(1,T,p,3.95,40) for p in ch(HM,55,g)]; [s.n(0,tj(T+i*.25,.004),deg(HM,43,g+k),.24,hu(48)) for i,k in enumerate((0,2,4,2,7,4,2,4,0,2,4,2,7,8,9,8))]; [s.n(2,T+i,unt(deg(HM,43,g+k)),.9,56) for i,k in enumerate((0,2,4,2))]
    mel(s,0,HM,67,TA,0,82,.9); mel(s,3,HM,79,TA,0,48,.9); [s.n(1,32,p,4,46) for p in (43,55,59,62,67)]; s.n(0,32,67,2,80); s.save('kirche5',.92,.92)
# ------------------------------------------------ die neun Legenden
def gasse5():      # Mitternacht, eine dunkle Strasse. Japanische Leiter auf d, 84
    s=Song(84); s.inst(0,KOTO,104,54,100); s.inst(1,TREM,70,64,110); s.inst(2,SHA,96,72,115); s.inst(3,TAI,100,64,100); s.inst(4,CB,84,64,90); N=12
    for b in range(N):
        T=b*4; [s.n(1,T,p,3.98,24+b*2.4) for p in ((50,57,62) if b%4<2 else (50,51,57))]; s.n(4,T,26,3.9,46); [s.n(3,T+q,40,.6,u) for q,u in ((0,62),(.42,40))] if b%2==0 else None
        [s.n(0,tj(T+q),deg(INS,62,k),1.8,hu(60)) for q,k in ((.0,0),(.5,1),(1.,0),(2.5,-1)) ] if b%2 else [s.n(0,tj(T+q),deg(INS,50,k),2.4,hu(66)) for q,k in ((0,0),(1.5,2),(3,1))]
    mel(s,2,INS,62,[(None,8),(5,3),(4,.5),(3,.5),(2,4),(None,4),(5,2),(6,1),(5,1),(3,4)],0,66,.98); s.save('gasse5',.86,.84)
def schere5():      # die Frau mit der Schere: Koto-Muster, Klick-klick, Floete. d, 116
    s=Song(116); s.inst(0,KOTO,108,48,70); s.inst(1,SHAM,96,76,60); s.inst(2,SHA,98,64,96); s.inst(3,CB,84,64,60); s.inst(9,0,84,64,50); N=20
    for b in range(N):
        T=b*4; g=(0,0,1,0,2,2,1,0)[b%8]; [s.n(0,tj(T+q),deg(INS,50+12*(k>3),g+k),.9,hu(62 if q%2==0 else 50)) for q,k in ((0,0),(.5,2),(1,3),(1.5,2),(2,5),(2.5,3),(3,2),(3.5,3))]; [s.n(1,tj(T+q),deg(INS,38,g),.4,hu(74)) for q in (0,1.5,3)]; s.n(3,T,deg(INS,26,g),1.8,60)
        [s.n(9,tj(T+q,.004),k,.1,hu(u,4)) for q,k,u in ((0,41,44),(1,75,46),(1.25,75,34),(2,41,30),(3,75,46),(3.25,75,34))]
    M=[(5,1.5),(6,.5),(5,1),(3,1), (2,3),(None,1), (3,1),(5,1),(3,.5),(2,.5),(1,1), (0,3),(None,1)]; mel(s,2,INS,62,M,16,70,.96); mel(s,2,INS,62,M,48,74,.96); s.save('schere5',.62,.55)
def papier5():      # drei Uhr nachts, kein Papier: Zehenspitzen und Tropfen. e-Moll, 92
    s=Song(92); s.inst(0,FAG,104,56,70); s.inst(1,PIZ,92,44,60); s.inst(2,GLK,62,90,110); s.inst(3,VOX,54,64,120); s.inst(4,CB,80,64,60); C=[0,0,3,4,0,5,4,0]
    for b in range(16):
        g=tief(C[b%8]); T=b*4; [s.n(1,tj(T+q),deg(HM,40,g+k),.4,hu(66)) for q,k in ((0,0),(1,4),(2,2),(3,4))]; s.n(4,T,unt(deg(HM,40,g),43)-0,.8,54); (b%2==0) and [s.n(2,T+q,deg(HM,88,k),1.2,hu(40)) for q,k in ((1.5,0),(3.25,4))]
        if b>=8: [s.n(3,T,p,3.98,38) for p in ch(HM,64,g,(0,2))]
    M=[(0,.5),(None,.5),(1,.5),(2,.5),(3,1),(2,1), (1,.5),(None,.5),(0,.5),(-1,.5),(0,2), (3,.5),(None,.5),(4,.5),(5,.5),(6,1),(5,1), (4,3),(None,1), (4,.5),(None,.5),(5,.5),(4,.5),(2,1),(0,1), (5,1),(4,.5),(3,.5),(2,2), (1,.5),(2,.5),(1,.5),(-1,.5),(-3,1),(-1,1), (0,3),(None,1)]
    mel(s,0,HM,52,M,0,78,.7); mel(s,0,HM,52,M,32,82,.7); s.save('papier5',.72,.66)
def verkauf5():      # zweilagig oder dreilagig? Musik wie im Aufzug. C-Dur, 132
    s=Song(132); s.inst(0,VIB,100,58,70); s.inst(1,GIT,90,42,50); s.inst(2,BASS,98,64,40); s.inst(3,FLO,84,82,72); s.inst(4,RHO,56,50,70); s.inst(9,0,70,64,40); C=[0,5,1,4,0,5,1,4,3,3,2,5,1,4,0,4]; N=24
    for b in range(N):
        g=tief(C[b%16]); T=b*4; r=unt(deg(ION,36,g),45); [s.n(2,tj(T+q),p,d,hu(66)) for q,p,d in ((0,r,1.3),(1.5,r+7,.4),(2,r+7,1.3),(3.5,r,.4))]; [s.n(1,tj(T+q),p,.5,hu(46)) for q in ((0,1,2.5) if b%2==0 else (.5,1.5,3)) for p in ch(ION,60,g-7 if g>3 else g,(0,2,4,6))]; [s.n(4,T,p,3.9,28) for p in ch(ION,60,g-7 if g>3 else g,(2,4,6))]
        [s.n(9,tj(T+q*.5,.004),42,.1,hu(30 if q%2==0 else 20,3)) for q in range(8)]; [s.n(9,tj(T+q,.004),37,.1,hu(34)) for q in ((0,1.5,3) if b%2==0 else (1,2))]; s.n(9,T,36,.2,34); s.n(9,T+2,36,.2,30)
    M=[(4,1.5),(6,.5),(8,2), (7,1.5),(6,.5),(4,2), (5,1.5),(4,.5),(3,1),(1,1), (4,3),(None,1), (4,1.5),(6,.5),(8,2), (9,1.5),(8,.5),(6,2), (5,1),(3,1),(1,1),(3,1), (2,3),(None,1)]; mel(s,0,ION,72,M,0,66,.9); mel(s,3,ION,72,[(7,2),(5,1),(3,1), (7,1.5),(8,.5),(7,2), (6,2),(4,1),(2,1), (5,3),(None,1), (5,1.5),(4,.5),(3,1),(1,1), (4,2),(6,2), (7,3),(None,1), (None,4)],32,62,.92); mel(s,0,ION,72,M,64,68,.9); s.save('verkauf5',.6,.55)
PM=[(4,.5),(4,.5),(5,.5),(4,.5),(2,1),(None,1), (4,.5),(4,.5),(5,.5),(4,.5),(1,1),(None,1), (2,.5),(3,.5),(4,.5),(5,.5),(7,1),(5,1), (4,3),(None,1), (7,.5),(7,.5),(8,.5),(7,.5),(5,1),(None,1), (4,.5),(4,.5),(5,.5),(4,.5),(2,1),(None,1), (3,.5),(2,.5),(1,.5),(-1,.5),(0,1),(1,1), (0,3),(None,1)]
def _puppe(k):      # Mary ruft an und ist jedes Mal ein Stueck naeher: jedes Mal eine Schicht mehr. a-Moll, 100
    s=Song(100); s.inst(0,CELE,104,60,70); s.inst(1,MBOX,70,72,80); s.inst(2,PIZ,88,44,60); s.inst(3,SLO,76,64,105); s.inst(4,TREM,86,64,100); s.inst(5,CB,96,64,70); s.inst(6,CHO,70,64,122); s.inst(7,TAI,96,64,90); C=[0,4,3,0,5,0,4,0]
    for b in range(9):
        g=tief(C[b%8]); T=b*4
        if k>=2: [s.n(2,tj(T+q),deg(HM,45,g+o),.4,hu(58)) for q,o in ((0,0),(1,4),(2,2),(3,4))]
        if k>=3: [s.n(3,T,p,3.98,30+b*2) for p in ch(HM,57,g)]; s.n(5,T,unt(deg(HM,45,g),40),3.8,54); [s.n(7,T+q,41,.5,u) for q,u in ((0,56),(.4,36))]
        if k>=4: [s.n(4,T+i*2,p+i,1.98,34+b*7) for i in (0,1) for p in ((57,58,64) if b%2 else (57,63,64))]; [s.n(6,T,p,3.98,24+b*7) for p in (69,70)]
    N=PM if k<4 else [(x,d) for x,d in PM]; mel(s,0,HM,81,N,0,70,.7); mel(s,1,HM,81,N,.03,50,.7); k>=3 and mel(s,0,HM,69,N,0,52,.7); s.save(f'puppe5_{k}',(.5,.6,.72,.84)[k-1],(.45,.5,.62,.8)[k-1])
def puppe5_1(): _puppe(1)
def puppe5_2(): _puppe(2)
def puppe5_3(): _puppe(3)
def puppe5_4(): _puppe(4)
def auto5():      # Oma glaubt nicht an Bremsen: Rockabilly in E, 188
    s=Song(188); s.inst(0,CLEAN,104,54,46); s.inst(1,BASS,108,64,30); s.inst(2,TSAX,92,80,46); s.inst(3,JAZZG,76,40,40); s.inst(9,0,92,64,36); C=[0,0,0,0,3,3,0,0,4,3,0,4]
    for b in range(36):
        g=C[b%12]; T=b*4; r=deg(MIX,40,g); [s.n(1,tj(T+i,.006),r-12+o if r-12+o>=28 else r+o,.8,hu(80)) for i,o in enumerate((0,4,7,9))]; [s.n(0,tj(T+sw(i*.5,.1)),r+o,.42,hu(66 if i%2==0 else 54)) for i,o in enumerate((0,4,7,9,10,9,7,4))]; [s.n(3,tj(T+q),p,.2,hu(58)) for q in (1,3) for p in (r+12,r+16,r+22)]
        [s.n(9,tj(T+sw(q*.5,.1),.004),38,.1,hu(60 if q in (2,6) else 26,4)) for q in range(8)]; [s.n(9,T+q,36,.2,hu(60)) for q in (0,2)]; (b%12==11) and [s.n(9,T+2+i*.25,45,.2,56+i*5) for i in range(8)]
    for z in (12,24): [mel(s,2,MIX,64+(12 if z==24 else 0),[(None,.5),(4,.5),(6,.5),(7,1.),(6,.5),(4,1), (5,.5),(4,.5),(2,.5),(0,1.5),(None,1)],(z+q)*4,76,.8) for q in (0,2,6,10)]; mel(s,2,MIX,64,[(None,.5),(7,.5),(6,.5),(5,1.),(3,.5),(5,1), (3,3),(None,1)],(z+4)*4,76,.8); mel(s,2,MIX,64,[(8,1),(8,.5),(6,1),(4,.5),(8,1), (7,1),(7,.5),(5,1),(3,.5),(None,1)],(z+8)*4,80,.8)
    s.save('auto5',.45,.38)
def anhalterin5():      # das Maedchen im weissen Kleid: langsames Lied aus einem alten Autoradio. C, 66 (Triolen)
    s=Song(66); s.inst(0,VOX,92,64,115); s.inst(1,PNO,76,48,70); s.inst(2,BASS,92,64,50); s.inst(3,OOH,74,72,115); s.inst(4,VIB,72,84,100); s.inst(9,0,60,64,60); C=[0,5,3,4,0,5,3,4]; J=1/3
    for b in range(16):
        g=tief(C[b%8]); g=g-7 if g>3 else g; m=b%8==6; T=b*4; K=[p-(1 if m and i==1 else 0) for i,p in enumerate(ch(ION,60,g))]      # im 7. Takt wird es kurz Moll
        [s.n(1,tj(T+i*J,.006),p,.3,hu(44 if i%3==0 else 32)) for i in range(12) for p in K]; r=unt(deg(ION,36,g),44); [s.n(2,tj(T+q),p,d,hu(66)) for q,p,d in ((0,r,1.6),(1.67,r+7,.3),(2,r,1.6),(3.67,r+4,.3))]; [s.n(3,T,p,3.95,hu(44,2)) for p in K]; [s.n(9,tj(T+q),k,.2,hu(u,3)) for q,k,u in ((0,36,36),(1,40,28),(2,36,30),(3,40,30))]
    mel(s,0,ION,72,[(4,2),(2,1),(4,1), (5,2+2*J),(4,J),(2,1), (3,2),(5,1),(3,1), (4,3),(None,1), (7,2),(4,1),(5,1), (5,1+2*J),(4,J),(2,2), (3,2),(5,1),(7,1), (6,2),(4,2)],0,66,.98); mel(s,4,ION,72,[(4,2),(2,1),(4,1), (5,2+2*J),(4,J),(2,1), (3,2),(5,1),(3,1), (4,3),(None,1), (7,2),(4,1),(5,1), (9,2),(7,2), (7,2),(5,1),(3,1), (0,4)],32,62,.9); s.save('anhalterin5',.82,.78)
def konzert5():      # Schulkonzert: Blockfloeten, fast richtig. C-Dur, 100
    s=Song(100); s.inst(0,REC,100,50,70); s.inst(1,REC,88,80,70); s.inst(2,TUB,88,64,50); s.inst(3,GLK,70,92,80); s.inst(4,VIO,72,40,66); s.inst(9,0,80,64,60)
    for b,g in enumerate(CA): g=tief(g); T=b*4; r=unt(deg(ION,36,g),47); s.n(2,tj(T,.03),r,.8,64); s.n(2,tj(T+2,.03),r+7 if r<41 else r-5,.8,58); [s.n(9,tj(T+q,.03),81,1.,u) for q,u in ((0,60),)]; s.n(9,tj(T+1,.03),38,.2,26); s.n(9,tj(T+3,.03),38,.2,28)
    mel(s,0,ION,72,TA,0,70,.86); FA=[(x-2 if x is not None else None,d) for x,d in TA]; [s.n(1,.05+sum(d for _,d in FA[:i])+R.uniform(-.03,.06),deg(ION,72,x)+(1 if i in (6,17) else 0),d*.8,hu(58)) for i,(x,d) in enumerate(FA) if x is not None]; mel(s,4,ION,60,TA,.06,46,.9); [s.n(3,32+i*.5,p,1.5,56) for i,p in enumerate((84,88,91,96))]; [s.n(0,32,p,3,60) for p in (72,76)]; s.n(2,32,36,2,60); s.save('konzert5',.72,.66)
def dritte5():      # dritter Stock, dritte Tuer: dreimal derselbe Ton. e-Moll, 88
    s=Song(88); s.inst(0,REC,96,60,110); s.inst(1,VIB,72,44,110); s.inst(2,PIZ,84,76,80); s.inst(3,SLO,58,64,115); s.inst(4,CB,80,64,80); s.inst(9,0,76,64,90); C=[0,0,5,4,0,3,4,0]
    for b in range(16): g=tief(C[b%8]); T=b*4; [s.n(9,T+q,76,.1,hu(u,3)) for q,u in ((0,44),(.5,38),(1,46))] if b%2==0 else None; [s.n(1,tj(T+q),deg(HM,52,g+k),2.,hu(44)) for q,k in ((0,0),(1.5,4),(2.5,2))]; [s.n(3,T,p,3.98,30+b) for p in ch(HM,52,g)]; s.n(4,T,unt(deg(HM,40,g),43),2,50); (b%2) and [s.n(2,T+q,deg(HM,64,g),.3,56) for q in (0,.5,1)]
    M=[(4,.5),(4,.5),(4,1),(None,2), (3,.5),(2,.5),(3,1),(2,2), (5,.5),(5,.5),(5,1),(None,2), (4,3),(None,1), (4,.5),(4,.5),(4,1),(5,1),(4,1), (3,1),(2,1),(1,2), (-1,.5),(-1,.5),(-1,1),(1,2), (0,3),(None,1)]; mel(s,0,HM,64,M,0,64,.9); mel(s,0,HM,76,M,32,60,.9); s.save('dritte5',.86,.84)
def seife5():      # zwei Geburtstagslieder lang Haende waschen: hopsender Walzer mit Blubber. F-Dur, 200
    s=Song(200); s.inst(0,MBOX,104,60,70); s.inst(1,PIZ,84,44,50); s.inst(2,XYL,64,84,60); s.inst(3,FAG,72,64,50); s.inst(4,PIC,60,90,70); C=[0,4,4,0,0,3,4,0]
    for b in range(17): g=tief(C[b%8]); T=1+b*3; s.n(3,T,unt(deg(ION,41,g),48),.8,58); [s.n(1,tj(T+q),p,.3,hu(50)) for q in (1,2) for p in ch(ION,53,g)]; R.random()<.6 and s.n(2,T+R.choice((.5,1.5,2.5)),R.choice((89,93,96,98)),.2,40)
    M=[(2,.75),(2,.25),(3,1),(2,1),(5,1), (4,2),(1,.75),(1,.25), (3,1),(1,1),(6,1), (4,2),(2,.75),(2,.25), (7,1),(5,1),(4,1), (3,1),(5,1),(3,.75),(4,.25), (6,1),(4,1),(1,1), (0,2)]; mel(s,0,ION,77,M,0,74,.85); mel(s,0,ION,77,M,24,76,.85); mel(s,4,ION,89,M,24,52,.7); s.save('seife5',.6,.52)
def fluss5():      # die Weinende am Fluss: Gitarre im Dreivierteltakt, Geige. e-Moll, 104
    s=Song(104); s.inst(0,VIO,96,60,110); s.inst(1,GIT,100,44,86); s.inst(2,CB,78,64,70); s.inst(3,MTR,72,86,115); s.inst(4,SLO,54,64,115); C=[0,0,3,3,4,4,0,0,5,5,3,3,4,4,0,0]
    for b in range(24):
        g=tief(C[b%16]); T=b*3; r=deg(HM,40,g); s.n(2,T,unt(r,43),2.6,56); [s.n(1,tj(T+i*.5),p,1.4,hu(58 if i==0 else 44)) for i,p in enumerate((r,deg(HM,52,g),deg(HM,52,g+2),deg(HM,52,g+4),deg(HM,52,g+2),deg(HM,52,g)))]; (b>=8) and [s.n(4,T,p,2.98,34) for p in ch(HM,52,g)]
    M=[(4,2),(5,1), (4,1),(3,.5),(2,.5),(1,1), (3,3), (3,1),(4,1),(5,1), (6,2),(5,.5),(4,.5), (3,1),(1,1),(-1,1), (2,3), (0,2),(None,1), (7,2),(6,1), (5,1),(4,.5),(5,.5),(7,1), (5,2),(3,1), (3,1),(5,1),(3,1), (4,1),(6,1),(8,1), (6,1),(4,1),(1,1), (0,3), (0,2),(None,1)]; mel(s,0,HM,64,M,0,66,.98); mel(s,3,HM,64,[(None,2),(4,.5),(5,.5), (7,3), (None,2),(7,.5),(6,.5), (5,3), (None,2),(5,.5),(4,.5), (3,3), (2,1),(1,1),(-1,1), (0,3)],48,58,.96); s.save('fluss5',.86,.84)
def suche5():      # unter jeder Bruecke, mit einer Taschenlampe: sucht weiter, hoert nicht auf. d-dorisch, 108
    s=Song(108); s.inst(0,MAR,98,46,76); s.inst(1,CLO,92,72,86); s.inst(2,SLO,66,64,110); s.inst(3,BASS,86,64,50); s.inst(4,FLO,82,84,100); s.inst(9,0,66,64,46); C=[0,0,3,3,5,5,4,4,0,0,3,3,5,4,0,0]; N=20
    for b in range(N): g=tief(C[b%16]); T=b*4; u=min(1,.7+b*.03); [s.n(0,tj(T+i*.5,.006),deg(DOR,50,g+k),.6,hu((58 if i%3==0 else 44)*u)) for i,k in enumerate((0,4,7,4,9,7,4,2))]; [s.n(3,tj(T+q),unt(deg(DOR,38,g),45),d,hu(60*u)) for q,d in ((0,1.3),(1.5,.4),(2,1.2))]; [s.n(9,tj(T+q*.5,.004),82,.1,hu(28 if q%2 else 18,3)) for q in range(8)]; (b>=4) and [s.n(2,T,p,3.98,30+b) for p in ch(DOR,50,g)]
    M=[(4,3),(5,1), (4,1),(2,1),(1,2), (3,3),(4,1), (5,4), (7,3),(6,1), (5,1),(4,1),(2,2), (3,2),(4,1),(1,1), (4,4)]; mel(s,1,DOR,50,M,16,66,.98); mel(s,4,DOR,74,M,48,56,.96); s.save('suche5',.76,.7)
def heim5():      # Oma faehrt langsam. Das einzige Mal. Dasselbe Lied wie vorher, halb so schnell. E-Dur, 72
    s=Song(72); s.inst(0,CLEAN,92,54,90); s.inst(1,BASS,92,64,50); s.inst(2,SLO,58,64,115); s.inst(3,VIB,64,86,100); s.inst(9,0,54,64,60); C=[0,0,3,0,3,4,0,0]
    for b in range(8): g=C[b]; T=b*4; r=deg(ION,40,g); [s.n(0,tj(T+sw(i*.5,.1)),r+o,1.1,hu(52 if i%2==0 else 42)) for i,o in enumerate((0,7,12,16,19,16,12,7))]; s.n(1,T,r-12 if r-12>=28 else r,1.8,62); s.n(1,T+2,r-5 if r-5>=28 else r+7,1.6,52); [s.n(2,T,p,3.98,34) for p in (r+12,r+16,r+19)]; [s.n(9,T+q,k,.2,u) for q,k,u in ((0,36,30),(1,40,20),(2,36,24),(3,40,22))]
    mel(s,3,ION,76,[(None,8),(4,1),(2,1),(4,2), (5,1),(4,1),(2,2), (3,1),(5,1),(4,1),(1,1), (4,1),(6,1),(4,2), (2,4),(0,4)],0,52,.96); s.save('heim5',.84,.8)
def feuer5():      # die Monster erzaehlen sich am Feuer von Oma. c-Moll, 84
    s=Song(84); s.inst(0,FAG,104,58,70); s.inst(1,TUB,96,64,60); s.inst(2,PIZ,86,40,66); s.inst(3,CELE,72,86,96); s.inst(4,OOH,70,64,122); s.inst(5,TIM,90,64,90); s.inst(6,XYL,74,76,60); s.inst(7,KLA,84,46,70); C=[0,0,5,4,0,3,4,0]
    for b in range(20):
        g=tief(C[b%8]); T=b*4; r=unt(deg(HM,36,g),43); s.n(1,tj(T),r,.7,72); s.n(1,tj(T+2),r+7 if r<37 else r-5,.7,62); [s.n(2,tj(T+q),p,.3,hu(52)) for q in (1,3) for p in ch(HM,48,g)]; (b%4==3) and [s.n(6,T+2+i*.25,deg(HM,72,7-i),.2,56) for i in range(8)]; (b%2) and [s.n(4,T,p,3.9,36+b) for p in ch(HM,60,g,(0,2))]; (b%4==0) and [s.n(5,T+q,36,.6,u) for q,u in ((0,64),(.5,44))]
    M=[(0,.75),(1,.25),(2,1),(0,.5),(-1,.5),(0,1), (2,.75),(3,.25),(4,1),(2,1),(None,1), (5,.75),(4,.25),(3,1),(1,.5),(2,.5),(3,1), (4,2),(1,.5),(-1,.5),(None,1), (0,.75),(1,.25),(2,1),(4,.5),(3,.5),(2,1), (3,.75),(4,.25),(5,1),(3,1),(None,1), (4,.5),(3,.5),(1,.5),(-1,.5),(-2,1),(-1,1), (0,2),(None,2)]; mel(s,0,HM,48,M,0,82,.7); mel(s,0,HM,48,M,32,84,.7); mel(s,7,HM,60,M,32,62,.7); mel(s,3,HM,84,M[:22],64,48,.6); mel(s,0,HM,48,M[:22],64,84,.7); s.save('feuer5',.74,.68)
def banshee5():      # Irland: Blechfloete und Harfe im Regen. a-dorisch, Sechsachtel
    s=Song(156); s.inst(0,WHIS,92,60,118); s.inst(1,HARP,92,42,100); s.inst(2,SLO,68,64,115); s.inst(3,CLO,80,80,96); s.inst(4,VOX,46,64,122); C=[0,0,6,6,0,2,4,4,0,0,6,6,2,6,0,0]; D_=[0,2,3,5,7,9,10]
    for b in range(16): g=tief(C[b]); T=b*6; [s.n(1,tj(T+i),deg(D_,45,g+k),2.2,hu(52 if i%3==0 else 40)) for i,k in enumerate((0,4,7,9,7,4))]; [s.n(2,T,p,5.95,34+b) for p in ch(D_,57,g)]; s.n(3,T,deg(D_,45,g),5.8,44); (b>=8) and s.n(4,T,deg(D_,69,g+4),5.9,40)
    M=[(4,3),(5,1),(4,1),(2,1), (4,3),(7,3), (6,2),(5,1),(4,1),(3,1),(1,1), (3,5),(None,1), (4,3),(5,1),(4,1),(2,1), (4,2),(5,1),(7,3), (8,2),(7,1),(5,1),(4,1),(2,1), (4,5),(None,1)]; mel(s,0,D_,69,M,0,64,.98); mel(s,0,D_,69,[(7,3),(8,1),(9,1),(8,1), (7,3),(4,3), (6,2),(5,1),(4,1),(3,1),(1,1), (3,5),(None,1), (4,2),(5,1),(4,1),(2,1),(1,1), (3,2),(1,1),(-1,3), (0,6),(0,5),(None,1)],48,68,.98); s.save('banshee5',.9,.88)
def donner5():      # Donnerstag, seit drei Stunden: ein tiefer Puls, eine Uhr. d-Moll, 60
    s=Song(60); s.inst(0,PNO,96,56,96); s.inst(1,SLO,66,64,118); s.inst(2,CB,88,64,90); s.inst(3,CLO,84,78,100); s.inst(4,TREM,60,64,110)
    for b in range(12): T=b*4; [s.n(0,T+q,p,2.4,u) for q,u in ((0,46),(.45,30)) for p in (26,38)]; [s.n(1,T,p,3.98,28+b) for p in ((50,57,62),(50,58,62),(50,55,62),(49,57,61))[b%4]]; s.n(2,T,26,3.9,44); (b>=6) and [s.n(4,T,p,3.98,24+b*2) for p in (62,65)]; s.n(0,T+2.5,(74,77,76,73)[b%4],2,34)
    mel(s,3,HM,50,[(None,8),(4,3),(5,1), (4,2),(3,2), (2,3),(1,1), (1,4), (4,3),(5,1), (7,2),(5,2), (4,3),(3,1), (1,4)],0,58,.99); s.save('donner5',.9,.9)
def treppe5():      # Regel Nummer drei wird gebrochen: Stufe fuer Stufe. g-Moll, 84
    s=Song(84); s.inst(0,PIZ,98,56,90); s.inst(1,KLA,82,72,90); s.inst(2,CB,82,64,80); s.inst(3,TREM,60,64,110); s.inst(9,0,60,64,90)
    for b in range(8): T=b*4; [s.n(0,tj(T+q),deg(HM,55,7-(b*4+q)%8),.4,hu(62)) for q in range(4)]; [s.n(3,T,p,3.98,24+b*3) for p in ((55,58),(55,57),(54,58),(55,60))[b%4]]; s.n(2,T,31,3.8,46); s.n(9,T+3.5,76,.1,26)
    mel(s,1,HM,55,[(None,4),(0,.5),(1,.5),(2,1),(1,2), (None,4),(2,.5),(3,.5),(4,1),(3,2), (None,4),(4,.5),(5,.5),(6,3), (6,4),(5,4)],0,54,.9); s.save('treppe5',.84,.82)
def enthuellt5():      # "He came for you."  (Schlag auf 8 = 2 Takte Anlauf). g-Moll, 60
    s=Song(60); s.inst(0,TREM,92,64,110); s.inst(1,CB,104,64,90); s.inst(2,CHO,92,64,122); s.inst(3,TIM,108,64,90); s.inst(4,HORN,86,50,100); s.inst(5,CELE,66,84,110); s.inst(6,CLO,96,76,100); [s.n(0,i*2,p,1.98,34+i*14) for i in range(4) for p in ((55,58),(55,60),(56,61),(57,62))[i]]; s.sw(0,0,8,50,127); [s.n(3,6+i*.125,43,.14,20+i*4) for i in range(16)]
    s.n(3,8,31,2,112); s.n(1,8,31,8,100); [s.n(2,8,p,8,84) for p in (55,58,62,67)]; [s.n(4,8,p,6,76) for p in (43,50)]; [s.n(0,8,p,7.9,60) for p in (55,62)]; [s.n(1,16,p,8,70) for p in (27,)]; [s.n(2,16,p,8,56) for p in (51,55,58)]
    mel(s,5,HM,79,[(4,1),(2,1.5),(3,.5),(4,1), (5,1),(4,1),(2,2)],16,44,1.); mel(s,6,HM,43,[(7,4),(5,4)],16,62,1.); [s.n(1,24,p,6,54) for p in (31,)]; [s.n(2,24,p,6,40) for p in (55,58,62)]; s.save('enthuellt5',.9,.88)
def karte5():      # eine Sekunde. Sie legt die falsche Karte hin. g-Moll, 96
    s=Song(96); s.inst(0,PIZ,92,50,80); s.inst(1,TREM,80,64,105); s.inst(2,CB,90,64,80); s.inst(3,CELE,70,80,100); s.inst(4,TAI,80,64,90)
    for b in range(12): T=b*4; [s.n(0,tj(T+q*.5,.005),(55,62,58,62,55,62,57,62)[q],.3,hu(42+b*2)) for q in range(8)]; [s.n(1,T,p,3.98,26+b*4) for p in ((55,58,62),(54,57,62),(56,60,63),(54,57,61))[b%4]]; s.n(2,T,(31,30,32,30)[b%4],3.8,54); [s.n(4,T+q,40,.4,u) for q,u in ((0,46),(.5,30))]; (b%2) and s.n(3,T+1,(86,85,87,85)[(b//2)%4],2,46)
    s.save('karte5',.82,.78)
def loeffel5():      # einsfuenfzig klein, mit einem Loeffel: ganz kleine Heldenmusik. G-Dur, 100
    s=Song(100); s.inst(0,HORN,104,48,86); s.inst(1,STR,86,64,96); s.inst(2,TIM,90,64,80); s.inst(3,TREM,72,64,96); s.inst(4,PIC,70,86,80); s.inst(9,0,78,64,60); s.inst(5,CB,88,64,70); C=CA[:6]+[4,4]
    for b,g in enumerate(C): g=tief(g); T=b*4; [s.n(9,T+q,38,.1,hu(u*(.6+.05*b),3)) for q,u in ((0,62),(.5,30),(.75,30),(1,50),(2,58),(2.5,30),(2.75,30),(3,46),(3.25,32),(3.5,34),(3.75,38))]; [s.n(1,T,p,3.98,46+b*4) for p in ch(ION,55,g)]; s.n(5,T,unt(deg(ION,43,g),43),3.9,60); (b%2==0) and s.n(2,T,43 if g==0 else 38,1,64)
    N=TA[:20]+[(6,2),(5,1),(6,1),(8,4)]; mel(s,0,ION,55,N,0,78,.95); mel(s,4,ION,79,N,0,46,.6); s.save('loeffel5',.74,.68)
def riese5():      # so gross wie das Haus, viel zu viele Zaehne. Und es zittert. c-Moll, 76
    s=Song(76); s.inst(0,TUB,108,60,80); s.inst(1,CHO,84,64,122); s.inst(2,TIM,110,64,90); s.inst(3,CB,104,64,80); s.inst(4,POS,90,50,80); s.inst(5,TREM,76,64,105); s.inst(6,PIC,66,88,90); C=[0,0,5,4,0,3,4,0]
    for b in range(8): g=tief(C[b]); T=b*4; r=unt(deg(HM,36,g),40); [s.n(k,tj(T+q),r,1.1,hu(80)) for k in (0,3) for q in (0,2)]; [s.n(2,T+q,36,.8,u) for q,u in ((0,86),(2,66),(2.5,50))]; [s.n(1,T,p,3.95,60) for p in ch(HM,48,g)]; [s.n(4,T,deg(HM,48,g+k),1.6,64) for k in (0,4)]; [s.n(5,T,p,3.98,44) for p in ch(HM,60,g)]
    mel(s,6,HM,84,[(None,16),(4,.5),(4,.5),(5,.5),(4,.5),(2,1),(None,1), (3,.5),(3,.5),(4,.5),(3,.5),(1,1),(None,1), (2,.5),(1,.5),(0,.5),(-1,.5),(1,1),(None,1), (0,2)],0,50,.6); s.save('riese5',.8,.76)
# ------------------------------------------------ Einwuerfe
def x_titel(): s=Song(138); s.inst(0,KLA,100,56,56); s.inst(1,TRP,92,76,56); s.inst(2,POS,88,46,56); s.inst(3,TSAX,86,86,56); s.inst(4,BASS,100,64,40); s.inst(5,JAZZG,80,40,44); s.inst(9,0,86,64,40); [s.n(0,sw(i*.5),deg(ION,67,k),.34,72+i*2) for i,k in enumerate((4,2,3,4,5,6))]; [s.n(c_,q,p,.26 if q<4.6 else 2.4,88) for q in (3.,3.66,4.66) for c_,p in ((0,83),(1,74),(2,55),(3,67),(1,71))]; [s.n(4,q,p,.4 if q<4.6 else 2,84) for q,p in ((3,38),(3.66,38),(4.66,31))]; [s.n(5,q,p,.26,64) for q in (3.,3.66,4.66) for p in (55,59,62,66)]; [s.n(9,q,k,.2,u) for q,k,u in ((3,36,70),(3.66,38,66),(4,45,60),(4.33,41,66),(4.66,49,80),(4.66,36,84))]; s.save('x_titel',.55,.48)
def x_fail(): s=Song(120); s.inst(0,MTR,96,60,40); s.inst(1,TUB,86,64,40); [s.n(0,i*.55,p,.5 if i<3 else 1.6,80) for i,p in enumerate((67,66,65,64))]; [s.n(1,i*.55,p,.45 if i<3 else 1.4,70) for i,p in enumerate((43,42,41,40))]; s.save('x_fail',.45,.4)
def x_schock(): s=Song(120); s.inst(0,STR,110,64,60); s.inst(1,BR,100,64,60); s.inst(2,TIM,110,64,60); s.inst(3,TREM,90,64,80); [s.n(0,0,p,.35,112) for p in (50,56,62,68,75)]; [s.n(1,0,p,.35,104) for p in (38,44,50,57)]; s.n(2,0,38,1.2,110); [s.n(3,.3,p,3.0,62-i*6) for i,p in enumerate((62,63,69))]; s.save('x_schock',.6,.5)
def x_stich(): s=Song(100); s.inst(0,TUB,104,60,60); s.inst(1,CB,100,64,70); s.inst(2,TREM,84,64,90); s.inst(3,TIM,96,64,80); [s.n(0,0,p,1.6,96) for p in (36,43)]; s.n(1,0,36,3,90); [s.n(2,0,p,3.4,60) for p in (48,51,54)]; s.n(3,0,36,1.4,100); s.save('x_stich',.75,.65)      # tiefer Orchesterstoss
def x_warm(): s=Song(72); s.inst(0,HARP,100,48,110); s.inst(1,STR,86,64,110); s.inst(2,HORN,80,44,100); s.inst(3,CHO,66,64,125); [s.n(0,i*.07,deg(ION,43,i),2.4,54+i) for i in range(18)]; [s.n(1,.9,p,4,62) for p in (43,55,59,62,67)]; s.n(2,.9,62,4,60); [s.n(3,.9,p,4,54) for p in (67,71,74)]; s.save('x_warm',.88,.85)
def x_seufz(): s=Song(76); s.inst(0,CLO,96,58,90); s.inst(1,PIZ,74,72,70); mel(s,0,HM,43,[(7,1),(5,2)],0,66,1.); [s.n(1,t,p,.4,56) for t,p in ((0,55),(1,51),(1,39))]; s.save('x_seufz',.75,.7)
def x_schwan():      # zwei Uhr morgens, die Hecke ist ein Schwan (eigene Melodie)
    s=Song(84); s.inst(0,OBO,100,64,105); s.inst(1,HARP,84,44,110); s.inst(2,TREM,74,64,112); s.inst(3,GLK,50,88,110); [s.n(1,i*.166,(47,54,59,62,66,71,74,78,74,71,66,62)[i%12],1.4,46) for i in range(48)]; [s.n(2,b*4,p,3.98,46) for b in range(2) for p in ((59,62,66),(59,64,67))[b]]; mel(s,0,AEO,71,[(4,1.5),(5,.25),(6,.25),(7,1),(4,1), (5,2),(3,1),(2,1), (4,3)],0,74,1.); [s.n(2,8,p,3,40) for p in (59,62,66)]; [s.n(3,8+i*.1,p,2,46) for i,p in enumerate((83,90,95))]; s.save('x_schwan',.88,.86)
def x_ona(): s=Song(126); s.inst(0,KOTO,112,60,80); [s.n(0,i*.12,deg(INS,62,k),1.2,70+i*2) for i,k in enumerate((0,1,2,3,4,5,6,7))]; [s.n(0,1.15,p,1.6,84) for p in (74,79,62)]; s.save('x_ona',.7,.62)
def x_rot(): s=Song(126); s.inst(0,FAG,112,60,60); s.inst(1,PIZ,90,64,60); [s.n(0,q,p,.4,86) for q,p in ((0,43),(.66,46),(1.33,50),(2,49),(2.66,43))]; [s.n(1,q,p,.3,76) for q,p in ((0,55),(1.33,62),(2.66,55))]; s.save('x_rot',.6,.52)
def x_mary(): s=Song(126); s.inst(0,CELE,112,60,66); s.inst(1,MBOX,86,64,70); [(s.n(0,q,p,.4,80),s.n(1,q+.03,p,.4,60)) for q,p in ((0,86),(.5,86),(1,87),(1.5,86),(2,82))]; s.save('x_mary',.6,.52)
def x_mira(): s=Song(126); s.inst(0,CELE,100,60,110); s.inst(1,GLASS,80,64,110); [s.n(0,i*.25,deg(HM,79,k),1.6,66) for i,k in enumerate((0,2,1,0,-1))]; [s.n(1,0,p,3,60) for p in (67,74)]; s.save('x_mira',.86,.84)
def x_tramp(): s=Song(126); s.inst(0,CLEAN,112,60,70); [s.n(0,sw(i*.5,.1),p,.5,80) for i,p in enumerate((43,46,50,52,53,52))]; [s.n(0,3,p,1.6,76) for p in (55,58,62,65)]; s.save('x_tramp',.6,.55)
def x_hana(): s=Song(126); s.inst(0,REC,108,60,90); s.inst(9,0,90,64,70); [s.n(0,q,p,d,80) for q,p,d in ((0,74,.4),(.5,74,.4),(1,74,.8),(2,79,1.4))]; [s.n(9,q,76,.1,70) for q in (0,.5,1)]; s.save('x_hana',.76,.7)
def x_llo(): s=Song(84); s.inst(0,GIT,110,56,90); s.inst(1,STR,80,68,105); s.inst(2,VIO,92,76,105); [s.n(0,i*.05,p,2.6,72) for i,p in enumerate((43,50,55,59,62,67))]; [s.n(1,.1,p,4,52) for p in (55,59,62)]; mel(s,2,ION,67,[(4,1),(2,1.5),(3,.5),(4,2)],.2,68,1.); s.save('x_llo',.86,.82)      # der bleibt hier: Dur
def x_ban(): s=Song(84); s.inst(0,WHIS,96,60,118); s.inst(1,HARP,86,44,105); [s.n(1,i*.12,p,2.,56) for i,p in enumerate((45,52,57,60,64,69))]; mel(s,0,DOR,69,[(4,1),(5,.5),(4,.5),(7,3)],.3,70,1.); s.save('x_ban',.9,.88)
def x_strom(): s=Song(60); s.inst(0,SLO,90,64,120); s.inst(1,TREM,80,64,115); s.inst(2,GLASS,86,64,118); [s.n(0,0,p,4,50) for p in (45,46,51)]; [s.n(1,.4,p,3.6,44) for p in (69,70)]; [s.n(2,.1,p,4,64) for p in (57,64,69)]; s.save('x_strom',.92,.9)      # alle Lichter gehen aus
def x_ja(): s=Song(96); s.inst(0,GLK,90,64,100); s.inst(1,HARP,84,60,100); s.inst(2,CELE,80,70,100); [(s.n(0,t,p,2.4,70),s.n(1,t,p-12,2.4,60),s.n(2,t,p,2.,56)) for t,p in ((0,86),(.9,91))]; s.save('x_ja',.88,.85)
def x_tada():      # zwei Schlaege, fertig: ta-daa. G-Dur
    s=Song(150); s.inst(0,TRP,100,56,56); s.inst(1,POS,94,76,56); s.inst(2,TSAX,88,84,56); s.inst(3,PNO,84,44,50); s.inst(4,BASS,100,64,40); s.inst(9,0,90,64,50)
    [s.n(c_,q,p,.22 if q<.4 else 2.4,90) for q in (0,.5) for c_,p in ((0,74),(0,79),(1,55),(1,62),(2,71),(3,67),(3,71),(3,74))]; [s.n(4,q,p,.3 if q<.4 else 1.8,88) for q,p in ((0,38),(.5,43))]; [s.n(9,q,k,.2,u) for q,k,u in ((0,38,70),(.5,36,88),(.5,49,82))]; s.save('x_tada',.55,.48)
def x_tusch():      # ein einziger Schlag der ganzen Kapelle: acht Monster in der Kueche. g-Moll
    s=Song(120); s.inst(0,TRP,104,52,60); s.inst(1,POS,100,78,60); s.inst(2,TSAX,90,86,60); s.inst(3,PNO,92,44,56); s.inst(4,CB,104,64,56); s.inst(5,TIM,104,64,64); s.inst(6,STR,92,64,70); s.inst(9,0,92,64,60)
    [s.n(c_,0,p,.5,104) for c_,p in ((0,74),(0,79),(0,82),(1,55),(1,58),(2,70),(3,43),(3,55),(3,62),(3,67),(3,70))]; [s.n(6,0,p,1.6,84) for p in (55,62,67,70,76)]; s.n(4,0,31,1.4,100); s.n(5,0,43,1.4,108); [s.n(9,0,k,.3,u) for k,u in ((36,100),(49,92),(57,80))]; s.save('x_tusch',.62,.55)
def _grusel(name,P_,lauf,lang=2.6):      # Streicher: ein schneller Lauf nach oben, dann zittert ein enger Akkord
    s=Song(120); s.inst(0,VIO,104,52,84); s.inst(1,TREM,104,72,90); s.inst(2,CB,92,64,80); s.inst(3,STR,92,60,84); n=len(lauf)
    [s.n(0,i*.09,p,.12,66+i*4) for i,p in enumerate(lauf)]; q=n*.09; [s.n(3,q,p,.3,104) for p in P_]; [s.n(1,q+.1,p,lang*2-.2,78-i*5) for i,p in enumerate(P_)]; s.n(2,q,min(P_)-24,lang*1.6,80); s.sw(1,q,q+lang*2,112,40); s.save(name,.8,.72)
def x_grusel1(): _grusel('x_grusel1',(69,70,75),(60,63,66,69,72))      # hinter Oma: eine Puppe, dreissig Zentimeter
def x_grusel2(): _grusel('x_grusel2',(67,73,74,78),(61,64,67,70,73,76),2.)      # die falsche Mary
def x_grusel3(): _grusel('x_grusel3',(62,63,68),(56,59,62,65),1.8)      # zuerst nimmt sie deine Schuhe
def x_lang():      # sehr, sehr lange Hausschuhe: Fagott und Cello klettern
    s=Song(120); s.inst(0,FAG,108,56,60); s.inst(1,CLO,96,76,64); s.inst(2,PIZ,80,64,60); [(s.n(0,i*.2,43+i,.16,70+i),s.n(2,i*.2,43+i,.12,60)) for i in range(16)]; [s.n(1,3.2,p,1.6,72) for p in (43,55)]; s.n(0,3.2,59,1.4,86); s.save('x_lang',.6,.5)
def x_leise():      # ganz hohe Streicher: du verstehst es
    s=Song(60); s.inst(0,SLO,96,58,120); s.inst(1,GLASS,70,72,120); s.inst(2,TREM,70,64,115); [s.n(0,0,p,5,54) for p in (79,86)]; s.n(0,2,87,3,46); [s.n(2,1,p,4,36) for p in (74,75)]; s.n(1,.5,91,4,40); s.sw(0,0,3,40,110); s.save('x_leise',.92,.9)
def x_tief():      # da sitzt er
    s=Song(60); s.inst(0,CB,112,60,90); s.inst(1,TUB,96,68,84); s.inst(2,TREM,84,64,96); s.inst(3,TIM,104,64,90); s.inst(4,VOX,70,64,120); s.n(0,0,31,4,96); s.n(0,0,43,4,84); s.n(1,0,31,2.6,84); [s.n(2,0,p,4,56) for p in (43,50,51)]; s.n(3,0,31,2,108); [s.n(3,2+i*.11,31,.1,50-i*2) for i in range(12)]; [s.n(4,.2,p,4,46) for p in (55,62)]; s.save('x_tief',.86,.8)
def x_chor6():      # sie singt im Kirchenchor: "Sit down", mit Orgel. G-Dur, 100
    s=Song(100); s.inst(0,CHO,112,52,110); s.inst(1,KCHOR,80,76,110); s.inst(2,ORG,84,64,110); C=[0,5,1,0]
    mel(s,0,ION,67,TA[:11]+[(0,3)],0,84,1.); mel(s,1,ION,79,TA[:11]+[(0,3)],0,56,1.)
    for b in range(4): g=tief(C[b]); [s.n(2,b*4,p,3.96 if b<3 else 5,58) for p in ch(ION,55,g)]; s.n(2,b*4,deg(ION,43,g),3.96 if b<3 else 5,62); [s.n(0,b*4,p,3.96 if b<3 else 5,54) for p in ch(ION,60 if g<3 else 48,g)]
    s.save('x_chor6',.95,.95)
def x_altchor():      # ein altes Bild in einer Kirche: zwei leere Quinten, nur Maenner
    s=Song(60); s.inst(0,CHO,110,56,120); s.inst(1,OOH,84,72,120); [s.n(0,q,p,d,66) for q,d,P_ in ((0,1.7,(43,50,55)),(1.7,3.2,(41,48,53)),(4.9,.1,())) for p in P_]; [s.n(1,q,p,d,54) for q,d,p in ((0,1.7,50),(1.7,3.2,48))]; s.save('x_altchor',.95,.95)
def x_klav(): s=Song(60); s.inst(0,PNO,104,64,110); [s.n(0,i*.05,p,4,46-i*2) for i,p in enumerate((43,50,59,62,69))]; s.save('x_klav',.92,.9)      # ein Koenig, neun Jahre lang
def tango5_d():      # derselbe Tango, durch den Fussboden gehoert (tango5 muss schon da sein)
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',D+'tango5.wav','-af','highpass=f=70,lowpass=f=560,lowpass=f=900,aecho=0.8:0.5:55:0.25',D+'tango5_d.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',D+'tango5_d.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; lu=float(re.search(r'I:\s+(-?[\d.]+)',r)[1]); J=D+'lu.json'; L=json.load(open(J)); L['tango5_d']=lu; json.dump(L,open(J,'w')); print('tango5_d',lu)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and v.__code__.co_argcount==0 and k in re.findall(r'^def (\w+)\(\):',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
