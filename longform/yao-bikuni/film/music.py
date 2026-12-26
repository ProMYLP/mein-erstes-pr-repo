# Eigene Musik fuer den 800-Jahre-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
# Ein Schlaflied (G-Dur) zieht sich durch: Mama summt es an der Tuer, am Ende spielt es das ganze Orchester.
import sys,os,re
from mus_lib import *
CELE,ORG,ACC,HRM,OBOE,FLOE,WHIS,SHAM,WBL,STEEL,GTR,DUL,REC,MTR=8,20,21,22,68,73,78,106,115,114,24,15,74,59
MP=[0,2,5,7,9]      # Yo-Leiter: D E G A H
TA=[(3,1.5),(4,.5),(3,1),(2,1), (1,3),(None,1), (2,1.5),(3,.5),(4,1),(5,1), (3,4), (5,1.5),(6,.5),(5,1),(4,1), (3,2),(2,1),(1,1), (2,1.5),(3,.5),(2,1),(1,1), (0,3),(None,1)]
TB=[(4,1),(5,1),(6,2), (5,1),(4,1),(3,2), (2,1),(3,1),(4,2), (3,3),(None,1), (4,1),(5,1),(7,2), (6,1.5),(5,.5),(4,2), (3,1.5),(4,.5),(3,1),(1,1), (2,4)]
CA,CBh=[0,5,0,4,0,3,1,0],[5,4,0,4,0,5,1,0]; CAt,CBt=[5,5,3,4,5,3,1,2],[5,4,3,4,0,5,1,5]      # hell / traurig harmonisiert
def wieg(name,bpm,form='ab',solo=OOH,okt=0,beg=HARP,muster='fluss',str_=0,voll=0,traurig=0,zwei=None,bass=0,intro=2,v=60,vb=40,room=.8,lev=.75,perc=None,ende=1,wechsel=None,soloab=0):
    s=Song(bpm); s.inst(0,solo,100,58,90); beg is not None and s.inst(1,beg,82,46,86); s.inst(2,SLO,64,64,110); s.inst(3,BASS if bass==1 else BAS,84,64,50)
    if zwei is not None: s.inst(4,zwei,70,82,90)
    if voll: s.inst(5,CHO,46,64,120); s.inst(6,HORN,56,40,100)
    if perc is not None: s.inst(9,0,62,64,40)
    if wechsel is not None: s.inst(7,wechsel,98,70,90)
    T=0.; C=[(CAt if traurig else CA)[0]]*intro; S_=[]
    for q in form: S_.append((intro+len(S_)*8,q)); C+=(CAt if traurig else CA) if q=='a' else (CBt if traurig else CBh)
    for b,g in enumerate(C):
        T=b*4; h=min(1,.72+b*.03)
        if beg is not None:
            if muster=='fluss': [s.n(1,tj(T+i*.5),deg(ION,43,tief(g)+k),1.6,hu((vb+(8 if i==0 else 0))*h)) for i,k in enumerate((0,4,7,9,11,9,7,4))]
            elif muster=='wiege': [s.n(1,tj(T+i),deg(ION,43,tief(g)+k),1.5,hu((vb+(8 if i==0 else 0))*h)) for i,k in enumerate((0,4,9,4))]
            elif muster=='still': [s.n(1,tj(T+q),deg(ION,43,tief(g)+k),3.4,hu(vb*h)) for q,k in ((0,0),(.10,4),(.2,7),(2,9))]
            elif muster=='hopp': [s.n(1,tj(T+q),p,.42,hu(vb)) for q in (1,3) for p in ch(ION,55,tief(g))]; s.n(1,tj(T+3.5),deg(ION,55,tief(g)+4),.3,hu(vb-10))
            elif muster=='zupf': [s.n(1,tj(T+q),deg(ION,55,tief(g)+k),.9,hu(vb+(6 if q==0 else 0))) for q,k in ((0,0),(1,4),(1.5,2),(2.5,4),(3,7))]
        if str_: a=30+min(b,10)*(1.6 if voll else .6)*str_; [s.n(2,T,p,3.98,hu(a,2)) for p in ch(ION,55,tief(g),(0,2,4,7) if voll else (0,2,4))]
        if bass: s.n(3,tj(T),deg(ION,31,tief(g))+(12 if deg(ION,31,tief(g))<33 else 0),1.8,hu(60)); (muster in ('hopp','zupf')) and s.n(3,tj(T+2),deg(ION,31,tief(g)+4)+(12 if deg(ION,31,tief(g)+4)<33 else 0),1.,hu(52))
        if zwei is not None and b>=intro+(8 if len(form)>2 else 0): s.n(4,tj(T),deg(ION,55,g if g>1 else g+7)+(0 if g>1 else -0),2.,hu(44,3)); s.n(4,tj(T+2),deg(ION,55,(g if g>1 else g+7)+(1 if b%2 else 2)),1.95,hu(42,3))
        if voll and b>=intro+8: [s.n(5,T,p,3.98,hu(34+min(b,24)*.5,2)) for p in ch(ION,67,tief(g),(0,2))]; (b%2==0) and s.n(6,T,deg(ION,43,tief(g)+4),7.8,hu(44,3))
        if perc=='besen': [s.n(9,tj(T+q,.006),k,.2,hu(w_,4)) for q,k,w_ in ((0,36,40),(1,70,26),(1.5,70,16),(2,36,30),(2.5,70,14),(3,70,26),(3.5,70,18))]
    for j,(b0,q) in enumerate(S_):
        N=TA if q=='a' else TB; k=7 if (wechsel is not None and j%2) else 0; mel(s,k,MP,62+12*okt,N,b0*4,v+j*3,.98)
        if voll and j>=2: mel(s,4 if zwei is not None else 0,MP,62+12*okt-12,N,b0*4,v-10,.98)
    if ende: T=len(C)*4; [s.n(1 if beg is not None else 2,T+i*.13,p,5,46) for i,p in enumerate((43,50,55,59,62,67))]; s.n(0,T,67+12*okt,4,v-8); str_ and [s.n(2,T,p,5,36) for p in (43,55,59,62)]
    s.save(name,room,lev)
def kinder(): wieg('kinder',80,'a',solo=PNO,beg=PNO,muster='wiege',traurig=1,intro=1,v=58,vb=36,room=.8,lev=.7)      # die Kinder, die keiner wollte
def regen(): wieg('regen',76,'ab',solo=PNO,okt=1,beg=PNO,muster='wiege',str_=1,intro=1,v=54,vb=38,zwei=CLO,room=.82,lev=.75)      # Bahnhof 1952
def summen(): wieg('summen',63,'ab',solo=OOH,beg=None,str_=1,intro=0,v=74,room=.9,lev=.9,ende=0)      # sie summt die ganze Nacht
def dose(): wieg('dose',112,'aab',solo=MBOX,okt=1,beg=GTR,muster='zupf',str_=1,intro=1,v=62,vb=44,bass=1,room=.7,lev=.6)      # jeden Morgen eine Brotdose
def wahrheit(): wieg('wahrheit',66,'ab',solo=PNO,beg=PNO,muster='still',str_=1,traurig=1,zwei=CLO,intro=1,v=58,vb=40,bass=2,room=.86,lev=.8)      # nie fuer Tomaten
def leid(): wieg('leid',60,'abab',solo=CLO,okt=0,beg=HARP,muster='fluss',str_=1,traurig=1,voll=1,zwei=VIO,bass=2,intro=1,v=74,vb=40,room=.88,lev=.85,wechsel=VIO)      # Entschuldigung nach 800 Jahren
def heim(): wieg('heim',72,'b',solo=SHA,okt=0,beg=HARP,muster='fluss',str_=1,intro=0,v=66,vb=44,room=.88,lev=.85)      # sie nimmt das Meer mit
def kirsch(): wieg('kirsch',96,'abab',solo=FLOE,okt=1,beg=GTR,muster='fluss',str_=1,voll=1,zwei=VIO,bass=1,intro=2,v=66,vb=42,room=.78,lev=.7,perc='besen')      # im Park unter den Kirschbaeumen
def mama(): wieg('mama',184,'aaba',solo=OCA,okt=1,beg=GTR,muster='hopp',str_=0,bass=1,intro=2,v=70,vb=46,room=.5,lev=.42,perc='besen',zwei=KLA)      # Alltag mit Mama
def schluss(): wieg('schluss',92,'aab',solo=MBOX,okt=1,beg=HARP,muster='wiege',str_=1,intro=1,v=60,vb=42,bass=2,zwei=FLOE,room=.8,lev=.72)      # Iss.
# ------------------------------------------------ die Suppe: Koto, Zupfbass, Klarinette. Insen auf E, 104
SU=[(5,.5),(6,.5),(5,1),(4,.5),(3,.5),(2,1), (3,2),(None,2), (2,.5),(3,.5),(4,1),(3,.5),(2,.5),(1,1), (0,2),(None,2), (5,.5),(6,.5),(5,1),(7,1),(6,1), (5,2),(None,2), (4,.5),(3,.5),(2,1),(1,1),(2,1), (3,3),(None,1)]
def _suppe(name,bpm,lead,zwei,N=28,dunkel=0):
    s=Song(bpm); s.inst(0,lead,100,52,80); s.inst(1,BASS if not dunkel else CB,94,64,40); s.inst(2,zwei,68,82,70); s.inst(3,CELE,58,92,90); s.inst(4,PIZ,76,40,56); s.inst(5,TREM,46,64,110); s.inst(9,0,62,64,46); rt=[40,40,45,45,40,40,47,47]
    for b in range(N):
        r=rt[b%8]; T=b*4; [s.n(1,tj(T+q),p,.8,hu(66)) for q,p in ((0,r),(1.5,r+7),(2.5,r+12 if r<45 else r),(3.5,r+7))]
        if not dunkel: [s.n(4,tj(T+q),p,.22,hu(48)) for q in (1,3) for p in (r+12,r+19)]
        [s.n(5,T,p,3.98,30+min(b,14)) for p in ((52,59) if dunkel else (64,))]; (b%4==3) and [s.n(3,T+2+i*.25,p,.6,44) for i,p in enumerate((88,89,93,95))]; (not dunkel) and [s.n(9,T+q,k,.2,v) for q,k,v in ((1,76,24),(3,77,22),(3.5,76,14))]
    for i in range(N*4//32): mel(s,0,INS,64 if not dunkel else 52,SU,i*32+8,76,.9); (i>0) and mel(s,2,INS,52,SU,i*32+8,56,.95)
    s.save(name,.66,.6)
def suppe(): _suppe('suppe',104,KOTO,KLA)
def suppe2(): _suppe('suppe2',84,SHA,FAG,20,1)
# ------------------------------------------------ damals
def fest():      # das seltsame Fest: Schlagtrommel, Bambusfloete, Koto. Insen auf D, 66
    s=Song(66); s.inst(0,SHA,96,70,120); s.inst(1,KOTO,84,46,100); s.inst(2,TAI,88,64,90); s.inst(3,TREM,46,64,110); s.inst(4,ORG,34,64,120); N=16
    for b in range(N):
        T=b*4; s.n(2,T,45,1.5,62); (b%2) and [s.n(2,T+q,48,.6,v) for q,v in ((2.5,40),(3,46),(3.5,52))]; s.n(3,T,38,3.98,34); s.n(3,T,45,3.98,28); [s.n(4,T,p,3.98,30) for p in ((69,70,74) if b%4<2 else (67,69,72))]; [s.n(1,tj(T+1+i*.12),deg(INS,50,k),2.4,hu(50)) for i,k in enumerate((0,2,3,5,6) if b%2==0 else (6,5,3,2,1))]
    A=[(5,3),(6,.5),(5,.5), (3,4), (4,2),(3,1),(1,1), (0,4), (2,2),(3,2), (5,3),(6,1), (7,1.5),(6,.5),(5,1),(3,1), (2,4)]; mel(s,0,INS,62,A,8,70,1.); mel(s,0,INS,62,A,40,74,1.); s.save('fest',.85,.8)
def hunger():      # Hunger um Mitternacht: Zupfgeigen, Fagott, Holzblock. a-Moll, 112
    s=Song(112); s.inst(0,FAG,90,54,46); s.inst(1,PIZ,88,70,46); s.inst(2,KLA,70,84,56); s.inst(9,0,72,64,40); N=20; rt=[45,45,50,50,45,45,52,52]
    for b in range(N): r=rt[b%8]; T=b*4; [s.n(1,tj(T+q),p,.24,hu(56)) for q,p in ((0,r),(1,r+15),(1,r+19),(2,r+7),(3,r+15),(3,r+19))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,76,30),(1.5,77,20),(2,76,26),(3.5,77,22))]
    A=[(None,.5),(0,.5),(2,.5),(3,.5),(4,1),(3,.5),(2,.5), (3,1),(0,1),(None,2), (None,.5),(1,.5),(3,.5),(4,.5),(5,1),(4,.5),(3,.5), (4,2),(None,2), (None,.5),(5,.5),(4,.5),(3,.5),(4,.5),(3,.5),(2,.5),(1,.5), (2,1),(0,1),(None,2), (1,1),(1,.5),(2,.5),(3,1),(4,1), (3,3),(None,1)]
    for i in range(2): mel(s,0,MIN,45,A,8+i*32,70,.7); i and mel(s,2,MIN,69,A,8+i*32,50,.7)
    s.save('hunger',.5,.45)
def nichts():      # nichts passiert: Marimba-Uhr, immer gleich. C-Dur sus, 120
    s=Song(120); s.inst(0,MAR,96,54,50); s.inst(1,KAL,66,84,60); s.inst(2,FAG,76,64,50); s.inst(9,0,74,64,40); N=32
    for b in range(N): T=b*4; [s.n(0,tj(T+i*.5,.006),p,.4,hu(52+(8 if i==0 else 0),3)) for i,p in enumerate((60,67,62,67,60,67,62,67))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,76,36),(1,77,24),(2,76,30),(3,77,24))]; (b%4==2) and [s.n(1,T+i*.5,p,.8,46) for i,p in enumerate((79,76,74,72))]; (b%8==6) and (s.n(2,T,48,1.5,66),s.n(2,T+2,43,1.8,64))
    s.save('nichts',.5,.45)
def wandern():      # Jahrhunderte zu Fuss: Shamisen, Trommel, Bambusfloete, spaeter Streicher und Horn. d-Moll, 96
    s=Song(96); s.inst(0,SHA,104,60,110); s.inst(1,SHAM,82,42,60); s.inst(2,TAI,84,64,70); s.inst(3,SLO,66,64,110); s.inst(4,HORN,72,84,100); s.inst(5,KOTO,72,88,80); s.inst(6,BASS,80,64,40); N=28; C=[0,0,5,6,0,3,4,0]
    for b in range(N):
        g=tief(C[b%8]); T=b*4; [s.n(1,tj(T+q),deg(AEO,50,g+k),.4,hu(54)) for q,k in ((0,0),(.75,4),(1.5,7),(2,4),(2.75,7),(3.5,4))]; [s.n(2,T+q,k,.4,v) for q,k,v in ((0,43,58),(1.5,48,34),(2.5,45,46),(3.5,48,30))]; s.n(6,tj(T),deg(AEO,38,g)-(12 if deg(AEO,38,g)>45 else 0),1.8,60)
        if b>=8: [s.n(3,T,p,3.98,30+min(b,20)) for p in ch(AEO,62,g)]
        if b>=8 and b%2: [s.n(5,tj(T+i*.25),deg(AEO,62,g+k),1.2,hu(44)) for i,k in enumerate((0,2,4,7,9,11))]
    A=[(4,2),(5,.5),(4,.5),(3,1), (4,3),(2,1), (3,1.5),(4,.5),(5,1),(7,1), (6,3),(None,1), (7,1.5),(8,.5),(7,1),(5,1), (4,2),(3,1),(2,1), (3,1),(2,1),(1,1),(3,1), (0,4)]
    mel(s,0,AEO,62,A,16,74,1.); mel(s,0,AEO,62,A,48,78,1.); mel(s,4,AEO,50,A,48,56,1.); mel(s,0,AEO,62,A,80,80,1.); mel(s,4,AEO,50,A,80,62,1.); s.save('wandern',.75,.7)
def kyoto():      # Eintritt fuer eine Nonne: Hofmusik mit Humor. Insen/Dur gemischt, 132
    s=Song(132); s.inst(0,PIC,72,70,60); s.inst(1,ORG,48,40,80); s.inst(2,SHAM,96,50,46); s.inst(3,TUB,82,64,40); s.inst(9,0,78,64,46); s.inst(4,FAG,76,84,50); N=32; rt=[38,38,43,43,38,38,45,38]
    for b in range(N): r=rt[b%8]; T=b*4; s.n(3,T,r,.8,64); s.n(3,T+2,r+7 if r<43 else r-5,.8,56); [s.n(1,T,p,3.9,34) for p in (r+36,r+38,r+43)]; [s.n(2,tj(T+q),r+p,.3,hu(58)) for q,p in ((.0,12),(.5,24),(1,19),(1.5,24),(2.5,24),(3,19),(3.5,26))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,41,60),(2,41,46),(3,75,40),(3.5,75,30))]
    A=[(3,.5),(4,.5),(5,1),(5,.5),(6,.5),(5,1), (4,.5),(3,.5),(4,1),(3,2), (2,.5),(3,.5),(4,1),(4,.5),(5,.5),(4,1), (3,.5),(2,.5),(1,1),(0,2), (3,.5),(4,.5),(5,1),(7,.5),(6,.5),(5,1), (4,1),(5,1),(6,2), (5,.5),(4,.5),(3,.5),(2,.5),(1,1),(2,1), (0,2),(None,2)]
    for i in range(1,4): mel(s,0,MP,74,A,i*32-24,58,.6); mel(s,4,MP,50,A,i*32-24,52,.6)
    s.save('kyoto',.55,.5)
# ------------------------------------------------ Mama im Alltag
def witz():      # Hausaufgaben, Fernsehen, Torte: Ragtime mit Klarinette und Akkordeon. C-Dur, 176
    s=Song(176); s.inst(0,KLA,96,54,46); s.inst(1,ACC,54,84,46); s.inst(2,BASS,90,64,30); s.inst(3,PNO,62,44,40); s.inst(4,XYL,60,90,40); s.inst(9,0,70,64,36); C=[0,5,1,4,0,5,1,4,3,3,0,5,1,4,0,0]; N=48
    for b in range(N): g=tief(C[b%16]); T=b*4; s.n(2,T,deg(ION,36,g),.8,68); s.n(2,T+2,deg(ION,36,g+4)-(12 if deg(ION,36,g+4)>45 else 0),.8,60); [s.n(3,tj(T+q),p,.35,hu(48)) for q in (1,3) for p in ch(ION,60,g,(0,2,4,6 if g in (1,4) else 5))]; [s.n(1,T+q,p,.3,hu(36)) for q in (1,3) for p in ch(ION,72,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,44),(1,38,30),(2,36,36),(3,38,32),(3.5,42,18))]
    A=[(4,.5),(5,.5),(4,.5),(2,1),(4,1.5), (5,.5),(6,.5),(5,.5),(2,1),(0,1.5), (1,.5),(2,.5),(3,.5),(5,1),(4,1.5), (3,.5),(2,.5),(1,.5),(None,.5),(4,1),(None,1), (4,.5),(5,.5),(4,.5),(2,1),(4,1.5), (7,.5),(8,.5),(7,.5),(5,1),(4,1.5), (3,.5),(4,.5),(5,.5),(3,1),(1,1.5), (0,1),(None,1),(4,.5),(4,.5),(None,1),
       (7,1),(5,.5),(3,1),(5,1.5), (7,.5),(8,.5),(9,.5),(7,1),(5,1.5), (7,1),(4,.5),(2,1),(4,1.5), (5,.5),(4,.5),(2,.5),(0,1),(2,1.5), (3,.5),(3,.5),(5,.5),(8,1),(7,1.5), (6,.5),(5,.5),(4,.5),(3,.5),(4,1),(5,1), (7,1),(4,1),(2,1),(1,1), (0,1.5),(None,2.5)]
    for i in range(N//16): mel(s,0,ION,60 if i==0 else 72,A,i*64,68,.7); (i>0) and mel(s,4,ION,72,A,i*64,44,.5)
    s.save('witz',.45,.4)
def baeume():      # vierzehn Baeume: Harfe, Vibraphon, Streicher. e-Dorisch, 76
    s=Song(76); s.inst(0,HARP,92,46,100); s.inst(1,VIB,66,84,100); s.inst(2,SLO,58,64,110); s.inst(3,OBOE,74,60,90); s.inst(4,OOH,44,64,120); N=20; C=[0,3,0,6,0,3,4,0]
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(0,tj(T+i*.5),deg(DOR,40,g+k),2,hu(44)) for i,k in enumerate((0,4,7,9,11,9,7,4))]; [s.n(2,T,p,3.98,30) for p in ch(DOR,52,g)]; (b%2==1) and s.n(1,tj(T+2.5),deg(DOR,76,g+4),2.4,40); (b>=8) and [s.n(4,T,p,3.98,30) for p in ch(DOR,64,g,(0,4))]
    A=[(7,2),(6,1),(4,1), (5,3),(4,1), (4,1),(2,1),(1,1),(2,1), (3,4), (7,2),(8,1),(7,1), (5,2),(6,1),(7,1), (4,1.5),(3,.5),(2,1),(1,1), (0,4)]; mel(s,3,DOR,64,A,16,56,1.); mel(s,3,DOR,64,A,48,58,1.); s.save('baeume',.82,.75)
def baer():      # eine Ohrfeige fuer den Baeren: kleiner Heldenmarsch. C-Dur, 132
    s=Song(132); s.inst(0,TRP,92,54,50); s.inst(1,HORN,78,80,60); s.inst(2,TUB,88,64,40); s.inst(3,TAI,84,64,50); s.inst(9,0,76,64,40); N=12; C=[0,0,3,4,0,0,4,0]
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(2,T+q,deg(ION,36,g+k),.7,66) for q,k in ((0,0),(2,4))]; [s.n(1,T+q,p,.4,54) for q in (0,1,1.5,2,3,3.5) for p in ch(ION,55,g)]; [s.n(3,T+q,43,.4,v) for q,v in ((0,70),(2,56),(3,44),(3.5,48))]; [s.n(9,T+q,38,.2,v) for q,v in ((1,34),(1.5,20),(3,36),(3.25,20),(3.5,26))]
    A=[(0,1),(2,.5),(3,.5),(4,1.5),(4,.5), (7,2),(4,1),(2,1), (5,1.5),(5,.5),(4,1),(3,1), (4,3),(None,1), (4,1),(4,.5),(5,.5),(6,1),(7,1), (9,2),(7,2), (6,1),(5,1),(4,1),(6,1), (7,3),(None,1)]; mel(s,0,ION,60,A,0,78,.85); s.save('baer',.55,.5)
def angst():      # Angst vorm Meer / es klopft: tiefe Streicher, einzelne Koto-Toene, Herzschlag. Insen auf D, 60
    s=Song(60); s.inst(0,TREM,54,64,110); s.inst(1,CB,84,64,80); s.inst(2,KOTO,84,48,120); s.inst(3,TIM,72,64,90); s.inst(4,CHO,34,64,125); s.inst(5,CELE,46,92,120); N=22
    for b in range(N): T=b*4; h=min(b,12); [s.n(0,T,p,3.98,30+h) for p in ((50,57) if b%4<2 else (51,57))]; s.n(1,T,38 if b%4<2 else 39,3.9,54); [s.n(3,T+q,38,.4,v+h) for q,v in ((0,40),(.45,28))]; [s.n(2,tj(T+q),p,3,hu(52)) for q,p in ([(1.5,74),(3,75)],[(2,69)],[(1.5,75),(2.5,79)],[(3,74)])[b%4]]; (b%4==3) and s.n(5,T+1,86,2,34); (b>=6) and [s.n(4,T,p,3.98,24+h) for p in ((62,69) if b%4<2 else (63,69))]
    s.save('angst',.88,.85)
def schuppe():      # am Morgen: eine Schuppe wie ein Teller. Floete, Zupfgeigen, Glockenspiel. D, 100
    s=Song(100); s.inst(0,FLOE,84,58,80); s.inst(1,PIZ,80,44,60); s.inst(2,GLK,52,88,80); s.inst(3,SLO,46,64,100); N=20; rt=[50,50,55,57,50,50,57,50]
    for b in range(N): r=rt[b%8]; T=b*4; [s.n(1,tj(T+q),p,.25,hu(52)) for q,p in ((0,r),(1,r+7),(2,r+12),(3,r+7))]; [s.n(3,T,p,3.98,28) for p in (r+12,r+19)]; (b%4==2) and [s.n(2,T+2+i*.5,p,.9,40) for i,p in enumerate((93,94,98))]
    A=[(5,1.5),(6,.5),(5,1),(3,1), (4,2),(None,2), (3,1.5),(4,.5),(3,1),(2,1), (3,3),(None,1), (5,1.5),(6,.5),(7,1),(6,1), (5,2),(None,2), (4,1),(3,1),(2,1),(1,1), (0,3),(None,1)]; mel(s,0,INS,74,A,8,56,.92); mel(s,0,INS,74,A,40,58,.92); s.save('schuppe',.7,.6)
# ------------------------------------------------ aelter werden
def alter():      # du wirst aelter, sie nicht: Walzer mit Akkordeon und Marimba. G-Dur, 3/4, 186
    s=Song(186); s.inst(0,ACC,84,56,56); s.inst(1,MAR,78,84,50); s.inst(2,BASS,88,64,34); s.inst(3,GTR,66,42,46); s.inst(4,KLA,74,76,56); s.inst(9,0,58,64,36); C=[0,0,1,4,1,4,0,0,0,0,3,3,1,4,0,0]; N=64
    for b in range(N): g=tief(C[b%16]); T=b*3; s.n(2,T,deg(ION,43,g)-(12 if deg(ION,43,g)>46 else 0),1.4,66); [s.n(3,tj(T+q),p,.5,hu(46)) for q in (1,2) for p in ch(ION,55,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,36),(1,70,24),(2,70,22))]; (b>=16) and [s.n(1,tj(T+q),deg(ION,67,g+k),.4,hu(42)) for q,k in ((0,0),(.5,2),(1,4),(1.5,7),(2,4),(2.5,2))]
    A=[(2,1.5),(3,.5),(4,1), (7,2),(4,1), (5,1.5),(4,.5),(3,1), (1,3), (1,1.5),(2,.5),(3,1), (6,2),(5,1), (4,1),(3,1),(2,1), (4,2),(None,1), (2,1.5),(3,.5),(4,1), (7,2),(9,1), (8,1.5),(7,.5),(5,1), (3,3), (5,1),(4,1),(3,1), (1,1),(3,1),(6,1), (7,3), (None,3)]
    for i in range(4): mel(s,0 if i%2==0 else 4,ION,67,A,i*48,62+i*2,.95); (i==3) and mel(s,0,ION,67,A,i*48,52,.95)
    s.save('alter',.55,.5)
def treppe():      # vier Stufen: Tuba, Fagott, Holzblock. F-Dur, 88
    s=Song(88); s.inst(0,FAG,94,58,46); s.inst(1,TUB,86,64,40); s.inst(2,PIZ,72,84,46); s.inst(9,0,72,64,40); N=12; rt=[41,41,46,48,41,41,48,41]
    for b in range(N): r=rt[b%8]; T=b*4; s.n(1,T,r-12 if r>43 else r,1.,64); s.n(1,T+2,r-5 if r>43 else r-5,1.,56); [s.n(2,T+q,p,.25,46) for q in (1,3) for p in (r+16 if r!=46 else r+16,r+19)]; [s.n(9,T+q,76,.2,v) for q,v in ((0,30),(2,24))]
    A=[(0,1),(2,1),(4,1),(5,1), (4,2),(None,2), (3,1),(5,1),(4,1),(2,1), (1,2),(None,2), (0,1),(2,1),(4,1),(7,1), (5,2),(None,2), (4,.5),(4,.5),(3,1),(2,1),(1,1), (0,2),(None,2)]; mel(s,0,ION,41,A,0,68,.75); s.save('treppe',.5,.45)
def herz():      # beim Arzt: hohe Streicher, ein Klavierton, sehr leise. e-Moll, 56
    s=Song(56); s.inst(0,PNO,78,60,110); s.inst(1,SLO,46,64,115); s.inst(2,CLO,60,50,100); N=14
    for b in range(N): T=b*4; [s.n(1,T,p,3.98,30) for p in ((76,83) if b%4<2 else (74,83))]; [s.n(0,tj(T+q),p,3,hu(44,3)) for q,p in ([(0,64),(2,71)],[(1,67)],[(0,62),(2,71)],[(1,66)])[b%4]]; (b>=4) and s.n(2,T,(40,40,43,47)[b%4],3.9,40)
    s.save('herz',.88,.85)
def deckel():      # vierzehn Namen: Celesta, Harfe, leiser Chor. a-Moll, 84
    s=Song(84); s.inst(0,CELE,92,60,110); s.inst(1,HARP,74,42,100); s.inst(2,OOH,50,64,125); s.inst(3,SLO,52,64,110); s.inst(4,CB,70,64,80); N=28; C=[0,5,3,4,0,5,6,4]
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(1,tj(T+q),deg(AEO,45,g+k),2.4,hu(38)) for q,k in ((0,0),(1,4),(2,7),(3,9))]; [s.n(3,T,p,3.98,28) for p in ch(AEO,57,g)]; s.n(4,T,deg(AEO,33,g),3.9,42); (b>=8) and [s.n(2,T,p,3.98,28+min(b,20)*.6) for p in ch(AEO,69,g,(0,2))]
    A=[(4,1),(7,1),(6,1),(4,1), (5,3),(None,1), (3,1),(5,1),(4,1),(2,1), (1,3),(None,1), (4,1),(7,1),(8,1),(7,1), (9,2),(7,2), (6,1),(5,1),(4,1),(3,1), (4,3),(None,1)]
    for i in range(3): mel(s,0,AEO,69,A,8+i*32,52,.98)
    s.save('deckel',.86,.8)
def tuer():      # du gehst zur Tuer: Pauke, Tremolo, tiefes Blech, immer hoeher. 92
    s=Song(92); s.inst(0,TREM,64,64,90); s.inst(1,TIM,86,64,80); s.inst(2,TUB,72,54,70); s.inst(3,HORN,70,82,80); s.inst(4,TAI,80,64,80); N=16
    for b in range(N): T=b*4; h=min(b,14); [s.n(0,T,p+h//3,3.98,34+h*3) for p in (50,57,62)]; [s.n(1,T+q,38+(0 if q<2 else 0),.5,40+h*3-(8 if q%1 else 0)) for q in (0,1,2,3)+((1.5,3.5) if b>6 else ())]; (b>2) and s.n(2,T,38+h//3-12+12,3.6,46+h*2); (b>5) and s.n(3,T+2,50+h//3+(1 if b%2 else 0),1.9,46+h*2); (b%2==0) and s.n(4,T,40,.8,50+h*2)
    s.save('tuer',.75,.65)
def meer():      # das Meer steht im Garten: ganzes Orchester. D-Dur/lydisch, 72
    s=Song(72); s.inst(0,HORN,96,50,100); s.inst(1,STR,86,64,100); s.inst(2,CHO,80,64,120); s.inst(3,HARP,88,40,100); s.inst(4,TAI,92,64,90); s.inst(5,TUB,78,64,80); s.inst(6,TRP,70,84,90); s.inst(7,CB,86,64,70); s.inst(9,0,70,64,80); N=24; C=[0,1,0,5,3,0,1,4]
    LYD=[0,2,4,6,7,9,11]
    for b in range(N):
        g=tief(C[b%8]); T=b*4; f=1. if b<8 else .72; [s.n(1,T,p,3.98,hu(58*f,2)) for p in ch(LYD,62,g)]; [s.n(2,T,p,3.98,hu(54*f,2)) for p in ch(LYD,62,g,(0,2,4,7))]; s.n(7,T,deg(LYD,38,g),3.95,62*f); s.n(5,T,deg(LYD,38,g)-12 if deg(LYD,38,g)>42 else deg(LYD,38,g),3.6,52*f)
        [s.n(3,tj(T+i*.25,.006),deg(LYD,50,g+k),1.4,hu(46*f)) for i,k in enumerate((0,2,4,7,9,11,14,16,18,16,14,11,9,7,4,2))]; [s.n(4,T+q,k,.6,v*f) for q,k,v in ((0,43,84),(2,45,58),(3,48,46),(3.5,48,54))]; (b%8==0) and s.n(9,T,49,3,70*f)
    A=[(4,2),(5,1),(7,1), (8,3),(7,1), (9,2),(8,1),(7,1), (5,4), (4,1),(5,1),(7,2), (9,2),(11,2), (8,1),(7,1),(5,1),(4,1), (5,4)]; mel(s,0,LYD,50,A,0,82,1.); mel(s,6,LYD,62,A,0,60,1.); mel(s,0,LYD,50,A,32,66,1.); mel(s,0,LYD,50,A,64,66,1.); s.save('meer',.85,.8)
def biss():      # ein Bissen: Koto zupft das Schlaflied, dazwischen Pausen. G-Dur, 84
    s=Song(84); s.inst(0,KOTO,96,56,90); s.inst(1,PIZ,74,80,70); s.inst(2,SLO,46,64,110); s.inst(3,CELE,54,90,100); N=18
    for b in range(N): g=tief(CA[b%8]); T=b*4; s.n(1,tj(T),deg(ION,43,g),.4,50); s.n(1,tj(T+2),deg(ION,43,g+4),.4,44); [s.n(2,T,p,3.98,26) for p in ch(ION,55,g)]; (b%4==3) and [s.n(3,T+1+i*.5,p,1.,38) for i,p in enumerate((86,91,93))]
    mel(s,0,MP,62,TA,4,66,1.); mel(s,0,MP,62,TB,36,66,1.); s.save('biss',.78,.7)
# ------------------------------------------------ endlich alt
def lauf():      # du rennst ins Bad (es dauert): Galopp in Zeitlupe. a-Moll, 96
    s=Song(96); s.inst(0,TUB,92,60,40); s.inst(1,PIZ,82,84,46); s.inst(2,FAG,76,46,46); s.inst(9,0,74,64,40); N=10
    for b in range(N): r=(45,45,40,40,45,45,40,45)[b%8]; T=b*4; [s.n(0,T+q,p,.8,64) for q,p in ((0,r-12+(12 if r<41 else 0)),(2,r-5))]; [s.n(1,T+q,p,.2,50) for q in (1,1.5,3,3.5) for p in (r+15 if r==45 else r+16,r+19)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,42,24),(1.5,42,18),(2,38,34),(3,42,24),(3.5,42,18))]
    A=[(0,1),(0,.5),(0,.5),(2,1),(0,1), (4,2),(3,1),(2,1), (1,1),(1,.5),(1,.5),(3,1),(1,1), (6,2),(4,2), (7,1),(7,.5),(7,.5),(5,1),(4,1), (3,1),(4,1),(5,1),(3,1), (2,1),(4,1),(1,1),(6,1), (7,2),(None,2)]; mel(s,2,HM,45,A,0,66,.7); s.save('lauf',.5,.42)
def jubel():      # ein graues Haar! Samba mit Pfeife, Blech, Steeldrums. G-Dur, 208
    s=Song(208); s.inst(0,TRP,88,50,46); s.inst(1,STEEL,84,84,46); s.inst(2,BASS,92,64,30); s.inst(3,GTR,62,40,36); s.inst(4,WHIS,62,70,50); s.inst(5,POS,74,76,46); s.inst(9,0,84,64,36); N=32; C=[0,0,1,4,1,4,0,0,3,3,0,5,1,4,0,0]
    for b in range(N): g=tief(C[b%16]); T=b*4; [s.n(2,T+q,deg(ION,43,g+k)-12,.8,68) for q,k in ((0,0),(1.5,4),(2,4),(3.5,0))]; [s.n(3,tj(T+q),p,.3,hu(46)) for q in (.5,1,2,2.5,3.5) for p in ch(ION,55,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,60),(1.5,36,40),(2,36,62),(3.5,36,40),(1,38,30),(2.5,38,34),(3,38,28))]; [s.n(9,T+i*.5,70,.1,26+(8 if i%2 else 0)) for i in range(8)]; [s.n(9,T+q,62+(i%2),.2,44) for i,q in enumerate((0,.75,1.5,2.5,3.25))]
    A=[(7,1),(7,.5),(9,1),(7,.5),(5,1), (4,1.5),(5,.5),(7,2), (8,1),(8,.5),(10,1),(8,.5),(7,1), (6,3),(None,1), (8,1),(7,.5),(6,1),(5,.5),(6,1), (8,1.5),(7,.5),(6,2), (7,.5),(6,.5),(5,.5),(4,.5),(2,1),(4,1), (7,3),(None,1)]
    for i in range(4): mel(s,(0,1)[i%2],ION,67,A,i*32,72,.8); mel(s,5,ION,43,A,i*32,56,.7)
    [s.n(4,t,p,.18,70) for i in range(4) for t,p in ((i*32+28,91),(i*32+28.5,91),(i*32+29,91),(i*32+30,91),(i*32+30.5,91))]; s.save('jubel',.5,.42)
def winter():      # 800 Jahre in einem Winter: Polka, wird immer wackliger. G-Dur, 176
    s=Song(176); s.inst(0,ACC,88,54,46); s.inst(1,TUB,88,64,36); s.inst(2,KLA,84,80,50); s.inst(3,PIZ,68,42,46); s.inst(4,GLK,48,92,60); s.inst(9,0,74,64,36); C=[0,0,4,4,4,4,0,0,3,3,0,0,4,4,0,0]; N=48
    for b in range(N): g=tief(C[b%16]); T=b*4; s.n(1,T,deg(ION,43,g)-12 if g>0 else 43,.8,68); s.n(1,T+2,deg(ION,43,g+4)-12,.8,60); [s.n(3,tj(T+q),p,.25,hu(48)) for q in (1,3) for p in ch(ION,55,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,38,30),(2,36,38),(3,38,34),(3.5,38,20))]; (b%8==7) and [s.n(4,T+i*.5,p,.6,44) for i,p in enumerate((91,86,83,79))]
    A=[(4,.5),(3,.5),(4,.5),(5,.5),(4,1),(2,1), (0,1),(2,1),(4,2), (3,.5),(2,.5),(3,.5),(4,.5),(3,1),(1,1), (-1,1),(1,1),(3,2), (3,.5),(4,.5),(5,.5),(6,.5),(5,1),(3,1), (6,1),(5,1),(3,2), (4,.5),(5,.5),(4,.5),(3,.5),(2,1),(1,1), (0,2),(None,2),
       (7,1),(5,1),(3,1),(5,1), (7,.5),(8,.5),(7,.5),(5,.5),(3,2), (4,1),(2,1),(0,1),(2,1), (4,.5),(5,.5),(4,.5),(2,.5),(0,2), (1,.5),(2,.5),(3,.5),(4,.5),(5,1),(6,1), (8,1),(6,1),(4,1),(3,1), (2,1),(4,1),(1,1),(3,1), (0,2),(None,2)]
    for i in range(3): mel(s,(0,2,0)[i],ION,67,A,i*64,70,.75); (i==2) and mel(s,2,ION,79-12,A,i*64,54,.75)
    s.save('winter',.48,.42)
def ernst():      # der leere Platz: sehr ernst (falscher Alarm). g-Moll, 60
    s=Song(60); s.inst(0,CLO,90,54,90); s.inst(1,SLO,60,64,110); s.inst(2,CB,80,64,80); s.inst(3,PNO,64,60,100); N=12; C=[0,5,3,4]
    for b in range(N): g=tief(C[b%4]); T=b*4; [s.n(1,T,p,3.98,36+b) for p in ch(AEO,55,g)]; s.n(2,T,deg(AEO,31,g)+(12 if deg(AEO,31,g)<33 else 0),3.9,54); [s.n(3,T+q,p,2,34) for q,p in ((0,deg(AEO,43,g)),(2,deg(AEO,67,g+2)))]
    mel(s,0,AEO,43,[(7,2),(6,1),(4,1), (5,3),(4,1), (3,2),(2,1),(1,1), (4,4), (7,2),(8,1),(9,1), (9,3),(7,1), (5,1),(4,1),(3,1),(2,1), (1,4)],0,64,1.); s.save('ernst',.85,.8)
def tomaten():      # Tarantella fuer schlechte Tomaten: Akkordeon, Klarinette, Mandolinen-Zittern. d-Moll/F-Dur, 6/8 als 3er, 372
    s=Song(372); s.inst(0,ACC,90,54,46); s.inst(1,KLA,82,82,50); s.inst(2,BASS,92,64,34); s.inst(3,GTR,66,42,40); s.inst(4,DUL,64,88,50); s.inst(9,0,78,64,36); C=[0,0,4,4,4,4,0,0,2,2,6,6,4,4,0,0]; N=64
    for b in range(N): g=tief(C[b%16]); T=b*6; s.n(2,T,deg(HM,38,g)-(12 if deg(HM,38,g)>45 else 0),2,68); s.n(2,T+3,deg(HM,38,g+4)-12,2,60); [s.n(3,tj(T+q),p,.8,hu(48)) for q in (1,2,4,5) for p in ch(HM,50,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,54,50),(1,54,22),(2,54,28),(3,54,44),(4,54,22),(5,54,28),(0,36,44),(3,36,30))]
    A=[(4,1),(5,1),(4,1),(2,2),(4,1), (7,3),(4,3), (4,1),(5,1),(4,1),(3,2),(1,1), (6,3),(4,3), (3,1),(4,1),(3,1),(1,2),(3,1), (6,2),(5,1),(4,2),(3,1), (2,1),(3,1),(4,1),(2,1),(1,1),(0,1), (0,3),(None,3),
       (9,2),(8,1),(7,2),(6,1), (7,1),(8,1),(9,1),(7,3), (8,2),(7,1),(5,2),(4,1), (5,1),(6,1),(8,1),(5,3), (4,1),(5,1),(6,1),(8,2),(6,1), (9,2),(8,1),(6,2),(4,1), (7,1),(6,1),(5,1),(4,1),(3,1),(1,1), (0,3),(None,3)]
    for i in range(4): mel(s,(0,1,0,1)[i],HM,62,A,i*96,70,.8); (i>=2) and mel(s,4,HM,74,A,i*96,48,.7)
    s.save('tomaten',.45,.4)
# ------------------------------------------------ Einwuerfe
def x_titel(): s=Song(96); s.inst(0,HARP,100,50,100); s.inst(1,SLO,70,64,110); s.inst(2,GLK,64,80,90); s.inst(3,KOTO,92,60,90); [s.n(3,i*.09,deg(MP,50,i),2.4,58+i*2) for i in range(11)]; [s.n(1,.9,p,3.2,56) for p in (43,55,59,62,67)]; [s.n(2,1.0+i*.12,p,1.6,54) for i,p in enumerate((91,95,98))]; s.save('x_titel',.8,.75)
def x_fail(): s=Song(120); s.inst(0,MTR,96,60,40); s.inst(1,TUB,86,64,40); [s.n(0,i*.55,p,.5 if i<3 else 1.6,80) for i,p in enumerate((67,66,65,64))]; [s.n(1,i*.55,p,.45 if i<3 else 1.4,70) for i,p in enumerate((43,42,41,40))]; s.save('x_fail',.45,.4)
def x_schock(): s=Song(120); s.inst(0,STR,110,64,60); s.inst(1,BR,100,64,60); s.inst(2,TIM,110,64,60); s.inst(3,TREM,90,64,80); [s.n(0,0,p,.35,112) for p in (50,56,62,68,75)]; [s.n(1,0,p,.35,104) for p in (38,44,50,57)]; s.n(2,0,38,1.2,110); [s.n(3,.3,p,3.0,62-i*6) for i,p in enumerate((62,63,69))]; s.save('x_schock',.6,.5)
def x_chor(): s=Song(60); s.inst(0,CHO,112,64,120); s.inst(1,HARP,84,64,110); s.inst(2,SLO,66,64,110); [s.n(0,0,p,4.5,78) for p in (55,62,67,71,74,79)]; [s.n(2,0,p,4.5,56) for p in (43,55,62)]; [s.n(1,.1+i*.08,deg(ION,55,i),2,60) for i in range(0,18)]; s.save('x_chor',.9,.9)
def x_held(): s=Song(108); s.inst(0,TRP,104,50,70); s.inst(1,POS,84,78,70); s.inst(2,TIM,96,64,70); s.inst(3,BR,80,64,70); [(s.n(0,t,p,d*.95,88),s.n(1,t,p-12,d*.95,70)) for t,p,d in ((0,62,.33),(.33,62,.33),(.66,62,.34),(1,67,1.),(2,71,.5),(2.5,69,.5),(3,74,2))]; [s.n(3,3,p,2,74) for p in (55,59,62)]; s.n(2,1,43,.8,84); s.n(2,3,43,1.5,90); s.save('x_held',.7,.6)
def x_koto(): s=Song(100); s.inst(0,KOTO,110,64,90); [s.n(0,i*.085,deg(INS,52,i),2.2,60+i*3) for i in range(11)]; s.n(0,1.15,76,2.4,90); s.n(0,1.15,64,2.4,70); s.save('x_koto',.75,.7)
def x_ganz(): s=Song(72); s.inst(0,HARP,108,50,110); s.inst(1,CHO,92,64,125); s.inst(2,GLK,80,84,110); s.inst(3,STR,80,64,110); [s.n(0,i*.055,deg(ION,43,i),2.4,56+i) for i in range(24)]; [s.n(1,1.2,p,4,74) for p in (55,62,67,71,79)]; [s.n(3,1.2,p,4,64) for p in (43,55,59,62,67)]; [s.n(2,1.25+i*.14,p,1.8,62) for i,p in enumerate((91,95,98,103))]; s.save('x_ganz',.88,.85)      # das Stueck passt
def tusch():      # Album und Frage: das Schlaflied als kleiner Tusch. G-Dur, 168
    s=Song(168); s.inst(0,TRP,88,50,50); s.inst(1,FLOE,86,84,56); s.inst(2,TUB,84,64,40); s.inst(3,GTR,66,42,40); s.inst(4,GLK,66,90,60); s.inst(5,STR,62,64,70); s.inst(9,0,76,64,36); C=[0,5,0,4,0,3,1,0]*2; N=16
    for b in range(N): g=tief(C[b]); T=b*4; s.n(2,T,deg(ION,43,g)-(12 if deg(ION,43,g)>46 else 0),.9,66); s.n(2,T+2,deg(ION,43,g+4)-12,.9,58); [s.n(3,tj(T+q),p,.4,hu(48)) for q in (1,3) for p in ch(ION,55,g)]; [s.n(5,T,p,3.95,36) for p in ch(ION,55,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,38,28),(2,36,38),(3,38,32))]
    mel(s,1,MP,74,TA,0,70,.85); mel(s,0,MP,62,TA,32,70,.85); mel(s,4,MP,86,TA,32,46,.6); [s.n(0,64,p,2,80) for p in (62,67,71)]; [s.n(5,64,p,3,60) for p in (43,55,62,67)]; s.n(9,64,49,2,64); s.n(9,64,36,.5,70); s.n(2,64,43,1.5,80); s.save('tusch',.55,.5)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and v.__code__.co_argcount==0 and k in re.findall(r'^def (\w+)\(\):',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
