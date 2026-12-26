# Eigene Musik fuer den Riesenfuss-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  musik4.py [stueck ...]
# Ein Walzer (F-Dur) zieht sich durch: "Is the water too hot?" Beim ersten Waschen spielt ihn die Klarinette, ueber den Wolken das ganze Orchester.
# Die Dachdecker haben eine Polka; wenn alle 212 kommen, wird daraus ihr Heldenmarsch.
import sys,os,re,json
from mus_lib import *
CELE,ACC,HRM,OBOE,FLOE,WHIS,SHAM,WBL,STEEL,GTR,DUL,REC,MTR,BANJO,CALLI,TBL,FIDL,HARPS=8,21,22,68,73,78,106,115,114,24,15,74,59,105,82,14,110,6
_L={l['id']:l for l in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/web/timing.json'))['lines']}
def zeit(k): m=re.match(r'^([a-z]\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',k); l=_L[m[1]]; return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+float(m[4] or 0)
# ------------------------------------------------ der Fussbad-Walzer
TH_A=[(4,1),(5,1),(4,1), (7,2),(6,.5),(5,.5), (5,1.5),(4,.5),(3,1), (4,2),(2,.5),(3,.5), (4,1),(5,1),(4,1), (9,2),(8,.5),(7,.5), (8,1.5),(7,.5),(5,1), (6,2),(4,.5),(5,.5)]
TH_B=[(5,1),(6,1),(7,1), (9,2),(8,.5),(7,.5), (8,1),(5,1),(3,1), (4,2),(2,.5),(3,.5), (5,1.5),(4,.5),(3,1), (4,1),(1,1),(-1,1), (0,3), (None,2),(2,.5),(3,.5)]
CH_A,CH_B=[0,5,3,4,0,5,1,4],[3,0,1,2,3,4,0,0]; CT_A,CT_B=[5,3,1,2,5,3,1,2],[3,5,1,2,3,4,5,5]      # hell / traurig harmonisiert
def bad(name,bpm,form='ab',solo=OOH,okt=0,beg=HARP,muster='fluss',str_=0,voll=0,traurig=0,zwei=None,bass=0,intro=1,v=60,vb=40,room=.8,lev=.75,perc=None,ende=1,wechsel=None,frei=0):
    s=Song(bpm); s.inst(0,solo,100,58,90); beg is not None and s.inst(1,beg,82,46,86); s.inst(2,SLO,64,64,110); s.inst(3,BASS if bass==1 else BAS,86,64,50)
    if zwei is not None: s.inst(4,zwei,70,82,90)
    if voll: s.inst(5,CHO,48,64,120); s.inst(6,HORN,58,40,100)
    if perc is not None: s.inst(9,0,62,64,40)
    if wechsel is not None: s.inst(7,wechsel,98,70,90)
    A_,B_=(CT_A,CT_B) if traurig else (CH_A,CH_B); C=[(A_ if form[0]=='a' else B_)[0]]*intro; S_=[]
    for q in form: S_.append((len(C),q)); C+=A_ if q=='a' else B_
    for b,g in enumerate(C):
        T=b*3; h=min(1,.74+b*.03); g=tief(g); lo=deg(ION,41,g)
        if beg is not None:
            if muster=='fluss': [s.n(1,tj(T+i*.5),deg(ION,41,g+k),1.5,hu((vb+(8 if i==0 else 0))*h)) for i,k in enumerate((0,4,7,9,7,4))]
            elif muster=='walzer': (not bass) and s.n(1,tj(T),lo,1.2,hu(vb+8)); [s.n(1,tj(T+q),p,.45,hu(vb)) for q in (1,2) for p in ch(ION,53,g)]
            elif muster=='still': [s.n(1,tj(T+q),deg(ION,41,g+k),2.8,hu(vb*h)) for q,k in ((0,0),(.10,4),(.2,9))]; (b%2) and s.n(1,tj(T+2),deg(ION,53,g+4),1.4,hu(vb*h*.8))
            elif muster=='wiege': [s.n(1,tj(T+i),deg(ION,41,g+k),1.4,hu((vb+(6 if i==0 else 0))*h)) for i,k in enumerate((0,4,9))]
            elif muster=='tupf': [s.n(1,tj(T+q),deg(ION,53,g+k),.4,hu(vb+(6 if q==0 else 0))) for q,k in ((0,0),(1,2),(1.5,4),(2,7),(2.5,4))]
        if str_: a=30+min(b,12)*(1.5 if voll else .6)*str_; [s.n(2,T,p,2.98,hu(a,2)) for p in ch(ION,53,g,(0,2,4,7) if voll else (0,2,4))]
        if bass: s.n(3,tj(T),lo-(12 if lo>45 and bass==1 else 0),1.6,hu(62))
        if zwei is not None and b>=intro+(8 if len(form)>1 else 0): s.n(4,tj(T),deg(ION,53,g+(4 if b%2 else 2)),2.9,hu(44,3))
        if voll: [s.n(5,T,p,2.98,hu(34+min(b,20)*.6,2)) for p in ch(ION,65,g,(0,2))]; (b%2==0) and s.n(6,T,deg(ION,41,g+4),5.8,hu(46,3))
        if perc=='besen': [s.n(9,tj(T+q,.006),k,.2,hu(w_,4)) for q,k,w_ in ((0,36,40),(1,70,26),(2,70,24),(2.5,70,14))]
        elif perc=='topf': [s.n(9,tj(T+q,.006),k,.2,hu(w_,4)) for q,k,w_ in ((0,36,44),(1,76,30),(2,77,26),(2.5,69,22))]
    (not frei) and mel(s,0,ION,65+12*okt,[(2 if form[0]=='a' else 4,.5),(3 if form[0]=='a' else 5,.5)],intro*3-1,v-4,.96)
    for j,(b0,q) in enumerate(S_):
        N=list(TH_A if q=='a' else TH_B); k=7 if (wechsel is not None and j%2) else 0
        if q=='b' and j+1==len(S_): N=N[:-3]
        if q=='b' and j+1<len(S_) and S_[j+1][1]=='b': N[-2:]=[(4,.5),(5,.5)]
        if q=='a' and j+1<len(S_) and S_[j+1][1]=='a': N[-2:]=[(2,.5),(3,.5)]
        mel(s,k,ION,65+12*okt,N,b0*3,v+j*3,.97)
        if voll and j>=1: mel(s,k,ION,53+12*okt,N,b0*3,v-8,.97)
    if ende: T=len(C)*3; [s.n(1 if beg is not None else 2,T+i*.13,p,5,44) for i,p in enumerate((41,48,53,57,60,65))]; s.n(0,T,65+12*okt,4,v-8); str_ and [s.n(2,T,p,5,34) for p in (41,53,57,60)]
    s.save(name,room,lev)
def waschen(): bad('waschen',112,'ab',solo=KLA,beg=GTR,muster='walzer',str_=0,bass=1,intro=1,v=66,vb=42,room=.6,lev=.5,zwei=ACC)      # Papa waescht zum ersten Mal
def findel(): bad('findel',92,'ab',solo=CELE,okt=1,beg=HARP,muster='fluss',str_=1,intro=1,v=56,vb=38,room=.86,lev=.8)      # ein Baby zwischen den Zehen
def nudel(): bad('nudel',152,'ab',solo=MBOX,okt=1,beg=GTR,muster='walzer',bass=1,intro=1,v=64,vb=42,room=.6,lev=.5,zwei=FAG,perc='topf')      # erstes Bad in der Nudelschuessel
def strick(): bad('strick',156,'a',solo=REC,okt=1,beg=PIZ,muster='tupf',bass=1,intro=1,v=60,vb=44,room=.55,lev=.45,perc='topf',ende=0)      # vier Monate stricken
def dauerregen(): bad('dauerregen',88,'ab',solo=MBOX,okt=1,beg=PNO,muster='fluss',str_=1,traurig=1,intro=1,v=54,vb=34,room=.86,lev=.8,zwei=CLO)      # Geburtstag im Regen
def wisch(): bad('wisch',80,'ab',solo=PNO,okt=1,beg=PNO,muster='still',str_=0,traurig=1,intro=1,v=54,vb=36,room=.84,lev=.78,zwei=CLO)      # du wischst es wieder weg
def vier(): bad('vier',62,'a',solo=PNO,beg=PNO,muster='still',str_=1,traurig=1,intro=1,v=56,vb=36,room=.88,lev=.82,ende=0)      # vier Worte
def warten(): bad('warten',66,'b',solo=VIB,beg=PNO,muster='still',str_=1,traurig=1,intro=1,v=54,vb=34,room=.86,lev=.8,frei=1)      # Papa sitzt neben dem Eimer
def vater(): bad('vater',72,'ab',solo=OBOE,beg=HARP,muster='wiege',str_=1,intro=1,v=58,vb=38,room=.82,lev=.75,zwei=CLO)      # er ist nicht boese
def wahrheit4(): bad('wahrheit4',60,'ab',solo=CLO,okt=0,beg=PNO,muster='still',str_=1,traurig=1,zwei=VIO,intro=1,v=70,vb=40,room=.88,lev=.85)      # sie stand auf dem Dorn
def spuren(): bad('spuren',54,'b',solo=PNO,okt=1,beg=PNO,muster='still',str_=1,traurig=1,intro=1,v=50,vb=32,room=.9,lev=.88,zwei=OOH)      # jede Nacht bis hierher
def nochmal(): bad('nochmal',58,'a',solo=PNO,okt=1,beg=None,str_=0,intro=1,v=50,room=.9,lev=.88,ende=0)      # du faengst mit dem grossen Zeh an
def froh(): bad('froh',184,'aab',solo=ACC,okt=1,beg=GTR,muster='walzer',bass=1,intro=1,v=68,vb=46,room=.5,lev=.42,perc='topf',zwei=KLA,wechsel=FLOE)      # zwei Fuesse
def schlaf(): bad('schlaf',76,'b',solo=MBOX,okt=1,beg=HARP,muster='wiege',str_=1,intro=1,v=54,vb=36,room=.84,lev=.78)      # sie bleibt, bis du schlaefst
def gesicht():      # ueber den Wolken: A leise ab m3:14, B mit dem ganzen Orchester genau auf "There you are."
    bpm=min(84,max(58,24*60/(zeit('m6')-zeit('m3:14')))); s=Song(bpm); C=CH_A+CH_B
    s.inst(0,CELE,92,60,110); s.inst(1,HARP,84,40,100); s.inst(2,SLO,82,64,110); s.inst(3,CB,80,64,80); s.inst(4,STR,100,56,100); s.inst(5,CHO,70,64,125); s.inst(6,HORN,84,44,100); s.inst(7,CLO,78,82,100); s.inst(8,OOH,74,64,120); s.inst(9,0,70,64,90); s.inst(10,TIM,84,64,90); s.inst(11,VIO,92,50,100); s.inst(12,GLK,46,90,110); s.inst(13,CELE,80,60,110)
    for b,g in enumerate(C+[0,0]):
        g=tief(g); T=b*3; B=b>=8; f=.55+.045*b if not B else 1. if b<12 else .86 if b<14 else .55
        [s.n(1,tj(T+i*(.25 if B and b<14 else .5),.006),deg(ION,41,g+k),1.6,hu(46*f)) for i,k in enumerate((0,2,4,7,9,11,14,11,9,7,4,2) if B and b<14 else (0,4,7,9,7,4))]
        if b>=2: [s.n(2,T,p,2.98,hu(26+26*f,2)) for p in ch(ION,53,g,(0,2,4,7) if B else (0,2,4))]; s.n(3,T,deg(ION,29,g),2.95,34+30*f)
        if b>=4: s.n(7,T,deg(ION,41,g+(4 if b%2 else 2)),2.95,34+20*f)
        if B and b<15: [s.n(5,T,p,2.98,hu(52*f,2)) for p in ch(ION,65,g,(0,2,4))]; s.n(6,T,deg(ION,53,g),2.9,56*f)
    s.sw(2,18,24,70,122); s.sw(7,18,24,80,122); [s.n(10,21+i*.125,41,.14,26+i*2.4) for i in range(24)]; s.n(10,24,41,2,88); s.n(9,24,49,4,62); s.n(9,24,36,1,60); s.n(10,33,41,1.5,60); s.n(10,39,36,1.5,56)
    mel(s,0,ION,77,[(2,.5),(3,.5)],-1+0,44) if 0 else None; mel(s,0,ION,77,TH_A,0,56,1.); mel(s,8,ION,65,TH_A,0,50,1.); mel(s,11,ION,65,TH_A[11:],12,48,1.)
    mel(s,4,ION,77,TH_B[:-3],24,88,1.); mel(s,11,ION,65,TH_B[:-3],24,84,1.); mel(s,6,ION,53,TH_B[:-3],24,62,1.); [s.n(12,t,p,1.6,44) for t,p in ((24,89),(24.5,93),(25,96),(27,93),(27.5,96),(28,101))]
    [s.n(13,48+i*.5,p,1.8,44-i*3) for i,p in enumerate((77,81,84,89))]; s.save('gesicht',.9,.88)
# ------------------------------------------------ die Dachdecker
DP=[(4,.5),(4,.5),(5,.5),(4,.5),(2,1),(4,1), (3,.5),(3,.5),(4,.5),(3,.5),(1,1),(3,1), (2,.5),(3,.5),(4,.5),(5,.5),(7,1),(9,1), (8,2),(None,2), (9,.5),(9,.5),(8,.5),(7,.5),(5,1),(7,1), (6,.5),(6,.5),(5,.5),(4,.5),(2,1),(4,1), (3,.5),(4,.5),(5,.5),(3,.5),(4,1),(6,1), (7,1),(4,1),(0,1),(None,1)]
DC=[0,4,0,4,5,2,4,0]
def dach4():      # Mister Sato kommt jeden Morgen: Akkordeon-Polka mit Haemmerchen. C-Dur, 138
    s=Song(138); s.inst(0,ACC,92,56,46); s.inst(1,TUB,86,64,36); s.inst(2,PIZ,74,42,46); s.inst(3,XYL,66,86,46); s.inst(4,KLA,70,76,50); s.inst(9,0,76,64,36); N=24
    for b in range(N): g=tief(DC[b%8]); T=b*4; s.n(1,T,deg(ION,36,g)+(12 if deg(ION,36,g)<36 else 0),.8,66); s.n(1,T+2,deg(ION,36,g+4)-(12 if deg(ION,36,g+4)>45 else 0),.8,58); [s.n(2,tj(T+q),p,.25,hu(50)) for q in (1,3) for p in ch(ION,60,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,76,40),(2,36,36),(3,76,40),(3.5,77,30))]; (b%8==3) and [s.n(9,T+2+q,76,.2,44) for q in (0,.5,.75,1)]
    for i in range(3): mel(s,0,ION,67-7,DP,i*32,72,.75); i and mel(s,3,ION,72,DP,i*32,50,.5); (i==2) and mel(s,4,ION,60,DP,i*32,54,.75)
    s.save('dach4',.48,.42)
def dachleer():      # das Dach ist ganz, und er weint: dieselbe Polka, langsam, in Moll. a-Moll, 66
    s=Song(66); s.inst(0,FAG,90,58,70); s.inst(1,ACC,54,76,90); s.inst(2,CB,72,64,70); s.inst(9,0,50,64,60); N=9; M=[0,4,0,4,5,2,4,0,0]
    for b in range(N): g=tief(M[b]); T=b*4; [s.n(1,T,p,3.9,34) for p in ch(AEO,57,g)]; s.n(2,T,deg(AEO,33,g)+(12 if deg(AEO,33,g)<33 else 0),1.8,50); s.n(2,T+2,deg(AEO,33,g+4)-(12 if deg(AEO,33,g+4)>45 else 0),1.6,42); s.n(9,T+3,76,.2,20)
    mel(s,0,AEO,45,DP,0,64,.96); s.save('dachleer',.8,.72)
def alle212():      # alle kommen: aus der Polka wird ein Heldenmarsch, endet genau auf dem POP
    t0,t1=zeit('l2')-.25,zeit('l4')-.85; bpm=min(132,max(96,48*60/(t1-t0))); s=Song(bpm); s.inst(0,HORN,96,50,80); s.inst(1,TUB,90,64,50); s.inst(2,STR,88,60,80); s.inst(3,TRP,90,76,70); s.inst(4,TAI,96,64,70); s.inst(5,CB,86,64,60); s.inst(6,TREM,70,64,90); s.inst(7,POS,82,84,60); s.inst(8,CHO,70,64,110); s.inst(9,0,92,64,46); C=[0,0,0,4]+DC; N=12
    for b in range(N):
        g=tief(C[b]); T=b*4; f=.62+.034*b; [s.n(4,T+q,k,.5,v*f) for q,k,v in ((0,43,92),(1.5,48,50),(2,45,72),(3,48,56),(3.5,48,60))]; s.n(5,T,deg(ION,36,g),1.8,66*f+10); s.n(5,T+2,deg(ION,36,g+4)-(12 if deg(ION,36,g+4)>45 else 0),1.8,58*f+10)
        [s.n(9,T+q,38,.1,v*f) for q,v in ((0,54),(.5,34),(.75,34),(1,52),(1.5,36),(2,54),(2.5,34),(2.75,34),(3,52),(3.25,30),(3.5,40),(3.75,32))]
        (b>=2) and [s.n(2,T+q*.5,p,.34,hu(56*f)) for q in range(8) for p in ch(ION,60,g,(0,2))]; (b>=8) and [s.n(8,T,p,3.95,58*f) for p in ch(ION,60,g,(0,2,4))]
        if b>=10: s.n(6,T,deg(ION,60,g),3.98,50*f); s.n(6,T,deg(ION,67,g),3.98,46*f)
    mel(s,0,ION,48,[(None,4),(None,4),(4,1),(5,1),(4,1),(2,1),(4,3),(None,1)],0,70,.95); mel(s,0,ION,48,DP,16,84,.9); mel(s,3,ION,60,DP[21:],32,80,.85); mel(s,7,ION,36,DP[21:],32,70,.85)
    s.n(9,0,49,3,50); s.n(9,32,49,3,76); [s.n(9,44+i*.125,38,.1,40+i*1.6) for i in range(32)]; s.save('alle212',.7,.6)
# ------------------------------------------------ acht Uhr
def _acht(name,froh=0):      # Zupfgeigen-Uhr. c-Moll / C-Dur, 120
    s=Song(120); s.inst(0,FAG,92,54,46); s.inst(1,PIZ,90,70,50); s.inst(2,CB,74,64,50); s.inst(3,GLK,58,90,70); s.inst(4,TREM,46,64,90); s.inst(9,0,80,64,40); sc=ION if froh else HM; N=8
    for b in range(N): T=b*4; [s.n(1,tj(T+q,.006),deg(sc,60,k),.2,hu(56+(8 if q==0 else 0),3)) for q,k in ((0,0),(.5,2),(1,4),(1.5,2),(2,0),(2.5,2),(3,4 if b%2==0 else 5),(3.5,2))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,76,44),(1,77,34),(2,76,42),(3,77,34))]; s.n(2,T,48 if b%2==0 else 43,1.8,54); [s.n(4,T,p+(b//2)*(0 if froh else 1),3.98,26+b*3) for p in (60,67)]
    mel(s,0,sc,48,[(0,.5),(0,.5),(2,1),(4,1),(2,1), (5,1.5),(4,.5),(2,1),(None,1), (0,.5),(0,.5),(2,1),(4,1),(7,1), (6 if not froh else 9,2),(None,2)]*2,0,68,.7); froh and mel(s,3,sc,84,[(None,2),(4,.5),(5,.5),(7,1), (None,4), (None,2),(7,.5),(8,.5),(9,1), (None,4)],0,54); s.save(name,.55,.5)
def acht(): _acht('acht')
def achtfroh(): _acht('achtfroh',1)
def zehn():      # der Fuss ist da, zehn Minuten Zeit: Tuba, grosse Trommel, kichernde Klarinette. g-Moll, 126
    s=Song(126); s.inst(0,TUB,96,60,46); s.inst(1,PIZ,86,42,46); s.inst(2,KLA,84,82,56); s.inst(3,FAG,82,70,50); s.inst(4,TAI,88,64,60); s.inst(9,0,72,64,40); N=16; rt=[43,43,48,50,43,43,50,43]
    for b in range(N): r=rt[b%8]; T=b*4; s.n(0,T,r-12+(12 if r<41 else 0),.9,72); s.n(0,T+2,r-5,.8,60); s.n(4,T,40,.6,58); [s.n(1,tj(T+q),p,.22,hu(54)) for q in (1,3) for p in ((r+12,r+15,r+19) if r==43 else (r+12,r+15,r+19) if r==48 else (r+12,r+16,r+19))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((1,76,30),(3,76,30),(3.5,77,22))]
    A=[(0,.5),(2,.5),(4,1),(None,.5),(4,.5),(5,.5),(4,.5), (2,1),(0,1),(None,2), (3,.5),(5,.5),(7,1),(None,.5),(7,.5),(8,.5),(7,.5), (6,1),(4,1),(None,2), (0,.5),(2,.5),(4,1),(None,.5),(7,.5),(6,.5),(4,.5), (5,1),(2,1),(None,2), (1,.5),(2,.5),(3,.5),(4,.5),(6,1),(4,1), (7,1),(None,3)]
    mel(s,3,HM,43,A,0,72,.7); mel(s,2,HM,67,A,32,64,.7); [s.n(2,t+i*.25,p,.18,50) for t in (6,14,22) for i,p in enumerate((86,85,86,82))]; s.save('zehn',.55,.48)
# ------------------------------------------------ die alte Geschichte, das billige Haus
def edo4():      # altes Tokio: Shamisen, Trommel, Bambusfloete. Insen auf D, 116
    s=Song(116); s.inst(0,SHAM,100,50,56); s.inst(1,SHA,92,76,110); s.inst(2,TAI,92,64,70); s.inst(3,KOTO,70,88,80); s.inst(4,CB,76,64,50); s.inst(9,0,60,64,46); N=24
    for b in range(N): T=b*4; [s.n(0,tj(T+q),deg(INS,50,k),.34,hu(64+(8 if q==0 else 0))) for q,k in (((0,0),(.75,0),(1.5,3),(2,4),(2.5,3),(3,1),(3.5,0)) if b%2==0 else ((0,0),(.75,2),(1.5,3),(2,5),(2.5,4),(3,3),(3.5,2)))]; [s.n(2,T+q,k,.5,v) for q,k,v in ((0,41,74),(1.5,48,34),(2.5,48,40),(3,45,52))]; s.n(4,T,38,3.6,50); [s.n(9,T+q,76,.2,v) for q,v in ((1,24),(3.5,30))]
    A=[(5,2),(6,1),(5,1), (3,3),(None,1), (4,1),(3,1),(1,1),(2,1), (0,3),(None,1), (5,1.5),(7,.5),(8,1),(7,1), (5,3),(None,1), (6,1),(5,1),(3,1),(1,1), (2,4)]; mel(s,1,INS,62,A,16,74,1.); mel(s,1,INS,62,A,56,76,1.); mel(s,3,INS,74,A,56,46,.9); s.save('edo4',.66,.6)
def licht():      # viel Licht, wenig Geld: Zupfbass, Vibraphon, Besen. F-Dur, 138
    s=Song(138); s.inst(0,VIB,86,56,70); s.inst(1,BASS,94,64,36); s.inst(2,RHO,58,44,56); s.inst(3,FLOE,74,82,66); s.inst(9,0,66,64,36); C=[0,5,1,4,0,5,1,4]; N=16; sw=.62
    for b in range(N): g=tief(C[b%8]); r=deg(ION,41,g); r-=12 if r>45 else 0; T=b*4; [s.n(1,tj(T+q),p,.9,hu(64)) for q,p in ((0,r),(1,deg(ION,41,g+2)-(12 if deg(ION,41,g+2)>50 else 0)),(2,deg(ION,41,g+4)-12),(3,r+(-1 if b%2 else 1)*2))]; [s.n(2,T+q,p,.5,hu(44)) for q in (1+sw,3) for p in ch(ION,53,g,(1,2,4,6))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,51,34),(1,51,30),(1+sw,51,20),(2,51,34),(3,51,30),(3+sw,51,20),(1,44,28),(3,44,28))]
    A=[(4,sw),(5,1-sw),(7,1),(5,sw),(4,1-sw),(2,1), (0,1),(None,1),(2,sw),(3,1-sw),(4,1), (5,sw),(4,1-sw),(3,1),(1,1),(3,1), (6,2),(None,2), (7,sw),(8,1-sw),(9,1),(8,sw),(7,1-sw),(5,1), (4,1),(None,1),(5,sw),(7,1-sw),(9,1), (8,1),(7,sw),(5,1-sw),(3,1),(1,1), (4,2),(None,2)]; mel(s,0,ION,65,A,0,66,.85); mel(s,3,ION,65,A,32,60,.85); s.save('licht',.55,.5)
def spalt4():      # im Mai bleibt der Fuss oben stehen: Tremolo, Harfe, tickende Holzbloecke. 84
    s=Song(84); s.inst(0,TREM,60,64,100); s.inst(1,HARP,82,44,100); s.inst(2,CLO,72,76,90); s.inst(3,CELE,60,90,110); s.inst(9,0,56,64,60); N=8
    for b in range(N): T=b*4; [s.n(0,T,p,3.98,30+b*4) for p in ((57,60,65),(58,61,65),(57,60,67),(58,62,67))[b%4]]; [s.n(9,T+q,76 if q%2==0 else 77,.2,22+b*2) for q in range(4)]; s.n(2,T,(41,46,45,43)[b%4],3.9,46+b*2); [s.n(1,T+2+i*.16,p,1.8,40+b*2) for i,p in enumerate((65,69,72,77) if b%2==0 else (65,70,74,77))]; (b%2) and s.n(3,T+3,89+b,2,36)
    s.save('spalt4',.82,.75)
# ------------------------------------------------ Versicherung, guten Morgen, Zehensprache
def amt4():      # Ursache des Schadens: Cembalo, Fagott, Stempel-Rhythmus. e-Moll, 108
    s=Song(108); s.inst(0,FAG,94,58,46); s.inst(1,HARPS,72,40,50); s.inst(2,PIZ,78,80,46); s.inst(9,0,72,64,36); N=12; rt=[40,40,45,47,40,40,47,40]
    for b in range(N): r=rt[b%8]; T=b*4; s.n(2,T,r,.3,62); s.n(2,T+2,r+7,.3,52); [s.n(1,tj(T+q),p,.3,hu(50)) for q in (1,3) for p in (r+12,r+15 if r!=47 else r+16,r+19)]; [s.n(9,T+q,k,.15,v) for q,k,v in ((0,37,36),(.5,37,16),(.75,37,16),(1,37,28),(2,37,34),(2.5,37,18),(3,37,30))]
    A=[(0,.5),(None,.5),(0,.5),(None,.5),(2,1),(1,1), (0,1),(None,3), (3,.5),(None,.5),(3,.5),(None,.5),(5,1),(4,1), (6,1),(None,3), (7,1),(6,.5),(5,.5),(4,1),(2,1), (3,1),(1,1),(None,2), (4,.5),(4,.5),(5,.5),(6,.5),(4,1),(-1,1), (0,1),(None,3)]; mel(s,0,HM,40,A,0,70,.6); s.save('amt4',.5,.45)
def morgen4():      # guten Morgen: Floete und Oboe im Sonnenaufgang. G-Dur, 84
    s=Song(84); s.inst(0,FLOE,92,56,90); s.inst(1,OBOE,78,76,90); s.inst(2,SLO,66,64,110); s.inst(3,HARP,74,42,100); N=6
    for b in range(N): g=(0,0,3,0,4,0)[b]; T=b*3; [s.n(2,T,p,2.98,34+b*5) for p in ch(ION,55,g)]; [s.n(3,tj(T+i*.5),deg(ION,43,g+k),1.4,42) for i,k in enumerate((0,4,7,9,7,4))]
    mel(s,0,MAJ,79,[(4,.5),(3,.5),(2,.5),(1,.5),(2,.5),(3,.5), (4,1.5),(5,1),(3,.5), (4,3)],0,66,.95); mel(s,1,MAJ,67,[(5,.5),(4,.5),(3,.5),(2,.5),(3,.5),(4,.5), (5,3), (4,3)],9,60,.95); s.save('morgen4',.82,.75)
def zehen4():      # ein Zeh heisst ja: Marimba fragt, Fagott antwortet. G-Dur, 116
    s=Song(116); s.inst(0,MAR,100,54,50); s.inst(1,FAG,88,72,46); s.inst(2,BASS,86,64,36); s.inst(3,KAL,70,88,60); s.inst(9,0,68,64,40); C=[0,0,3,0,5,1,4,0]; N=16
    for b in range(N): g=tief(C[b%8]); T=b*4; r=deg(ION,43,g); s.n(2,T,r,.8,64); s.n(2,T+2,deg(ION,43,g+4)-12,.7,54); [s.n(3,tj(T+q),p,.4,hu(40)) for q in (1,3) for p in ch(ION,67,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,36),(1,70,24),(2,36,28),(2.5,70,16),(3,70,24))]
    A=[(4,.5),(5,.5),(7,.5),(5,.5),(4,1),(None,1)]; B=[(3,.5),(4,.5),(5,.5),(7,.5),(8,1),(None,1)]; D=[(5,.5),(7,.5),(8,.5),(9,.5),(7,1),(None,1)]; E=[(8,.5),(7,.5),(5,.5),(4,.5),(3,1),(None,1)]
    for i,x in enumerate((A,B,D,E)*2): mel(s,0,ION,67,x,i*8,70,.6); a={0:(0,),1:(3,3),2:(4,),3:(4,4,4,4,0)}[i%4]; [s.n(1,i*8+4+j*(.5 if len(a)>2 else 1),deg(ION,43,k),.4 if len(a)>2 else .8,70) for j,k in enumerate(a)]
    s.save('zehen4',.5,.45)
# ------------------------------------------------ was zwischen den Zehen steckt
def woche():      # Montag Sand, Dienstag Schnee: Banjo, Pfeifen, Zupfbass. G-Dur, 144
    s=Song(144); s.inst(0,WHIS,84,60,60); s.inst(1,BANJO,82,44,40); s.inst(2,BASS,92,64,34); s.inst(3,HRM,58,82,56); s.inst(9,0,72,64,36); C=[0,0,3,0,4,4,0,4,0,0,3,0,4,4,0,0]; N=32
    for b in range(N): g=tief(C[b%16]); T=b*4; r=deg(ION,43,g); s.n(2,T,r-(12 if r>47 else 0),.8,66); s.n(2,T+2,deg(ION,43,g+4)-12,.8,58); [s.n(1,tj(T+i*.5,.006),deg(ION,55,g+k),.4,hu(50+(8 if i%4==0 else 0))) for i,k in enumerate((0,2,4,7,2,4,7,4))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,38,28),(2,36,40),(3,38,30),(3.5,38,16))]; (b>=16) and [s.n(3,T,p,3.6,36) for p in ch(ION,55,g)]
    A=[(4,1),(5,.5),(7,.5),(8,1),(7,1), (5,1.5),(4,.5),(2,2), (3,1),(4,.5),(5,.5),(7,1),(5,1), (4,3),(None,1), (6,1),(7,.5),(8,.5),(10,1),(8,1), (7,1.5),(6,.5),(4,2), (2,.5),(3,.5),(4,1),(5,1),(2,1), (1,3),(None,1), (4,1),(5,.5),(7,.5),(8,1),(7,1), (9,1.5),(7,.5),(5,2), (3,.5),(4,.5),(5,1),(7,1),(8,1), (7,3),(None,1), (10,1),(8,.5),(7,.5),(6,1),(4,1), (5,1),(3,1),(1,1),(6,1), (7,1),(4,1),(0,1),(None,5)]
    mel(s,0,ION,67,A,0,64,.85); mel(s,0,ION,67,A,64,66,.85); s.save('woche',.48,.42)
def rache():      # du schreibst seinen Namen auf den Fuss: Klarinetten auf Zehenspitzen. d-Moll, 104
    s=Song(104); s.inst(0,KLA,94,56,50); s.inst(1,PIZ,86,72,50); s.inst(2,FAG,78,44,46); s.inst(3,TREM,50,64,90); s.inst(9,0,62,64,46); N=8; rt=[38,38,43,45,38,38,45,38]
    for b in range(N): r=rt[b]; T=b*4; [s.n(1,tj(T+q),p,.2,hu(56)) for q,p in ((0,r),(1,r+12),(2,r+7),(3,r+12))]; [s.n(9,T+q,76,.2,v) for q,v in ((.5,20),(1.5,20),(2.5,20),(3.5,24))]; [s.n(3,T,p,3.98,24+b*4) for p in (62,69 if b%4<2 else 67)]
    A=[(0,.5),(None,.5),(2,.5),(None,.5),(4,.5),(5,.5),(4,1), (6,.5),(7,.5),(6,1),(None,2), (3,.5),(None,.5),(5,.5),(None,.5),(7,.5),(8,.5),(7,1), (6,1),(4,1),(None,2), (0,.5),(None,.5),(2,.5),(None,.5),(4,.5),(7,.5),(6,1), (4,.5),(5,.5),(4,1),(None,2), (1,.5),(2,.5),(3,.5),(4,.5),(5,.5),(6,.5),(8,1), (7,1),(None,3)]; mel(s,0,HM,50,A,0,68,.7); mel(s,2,HM,38,[(x if x is None else x,d) for x,d in A[:12]],16,56,.7); s.save('rache',.6,.52)
def zirkus4():      # der Zirkus sucht sein Zelt: Dampforgel, Tuba, kleine Trommel. B-Dur, 152
    s=Song(152); s.inst(0,CALLI,80,58,50); s.inst(1,TUB,90,64,36); s.inst(2,ACC,60,42,46); s.inst(3,PIC,56,84,50); s.inst(9,0,84,64,36); C=[0,0,4,4,4,4,0,0,0,0,3,3,1,4,0,0]; N=16
    for b in range(N): g=tief(C[b]); T=b*4; r=deg(ION,34,g); s.n(1,T,r+(12 if r<34 else 0),.8,68); s.n(1,T+2,deg(ION,34,g+4)-(12 if deg(ION,34,g+4)>44 else 0),.8,60); [s.n(2,tj(T+q),p,.3,hu(50)) for q in (1,3) for p in ch(ION,58,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,54),(1,38,36),(2,36,46),(3,38,38),(3.5,38,24))]; (b%8==0) and s.n(9,T,49,1,44)
    A=[(7,.5),(6,.5),(7,.5),(6,.5),(5,.5),(4,.5),(2,1), (4,.5),(3,.5),(4,.5),(3,.5),(2,1),(0,1), (6,.5),(5,.5),(6,.5),(5,.5),(4,.5),(3,.5),(1,1), (3,.5),(2,.5),(3,.5),(2,.5),(1,2), (4,.5),(4,.5),(5,.5),(6,.5),(8,1),(6,1), (4,.5),(4,.5),(5,.5),(6,.5),(8,1),(10,1), (9,1),(7,1),(4,1),(2,1), (0,2),(None,2)]
    mel(s,0,ION,70,A,0,66,.7); mel(s,0,ION,70,A,32,68,.7); mel(s,3,ION,82,A,32,44,.7); s.save('zirkus4',.5,.42)
# ------------------------------------------------ Schule, Karte, Sporttag
def schule():      # dritte Klasse: Blockfloete (fast richtig), Spielzeugklavier, Triangel. C-Dur, 126
    s=Song(126); s.inst(0,REC,86,58,46); s.inst(1,MBOX,66,44,46); s.inst(2,PIZ,80,72,40); s.inst(9,0,60,64,40); C=[0,3,4,0,5,1,4,0]; N=16
    for b in range(N): g=tief(C[b%8]); T=b*4; s.n(2,T,deg(ION,48,g),.4,60); s.n(2,T+2,deg(ION,48,g+4),.4,52); [s.n(1,tj(T+q),p,.5,hu(50)) for q in (1,3) for p in ch(ION,72,g)]; (b%2==0) and s.n(9,T,81,1,34); [s.n(9,T+q,75,.2,24) for q in (1,3)]
    A=[(4,1),(4,.5),(3,.5),(2,1),(4,1), (5,1),(7,1),(5,2), (4,1),(3,1),(1,1),(3,1), (2,3),(None,1), (7,1),(7,.5),(6,.5),(5,1),(4,1), (3,1),(5,1),(3,1),(1,1), (4,.5),(4,.5),(3,1),(1,1),(-1,1), (0,3),(None,1)]; mel(s,0,ION,72,A,0,64,.85); mel(s,0,ION,72,A,32,64,.85); s.save('schule',.5,.45)
def suche4():      # 365 rote Punkte: Marimba-Kreise, Zupfbass, Klarinette, immer dichter. d-Moll, 112
    s=Song(112); s.inst(0,MAR,92,48,60); s.inst(1,PIZ,80,74,50); s.inst(2,KLA,84,60,70); s.inst(3,VIB,64,88,90); s.inst(4,TREM,50,64,100); s.inst(5,CB,80,64,60); s.inst(9,0,58,64,46); N=16; C=[0,0,5,5,3,3,4,4,0,0,5,5,3,4,4,4]
    for b in range(N): g=tief(C[b]); T=b*4; [s.n(0,tj(T+i*.5,.006),deg(AEO,62,g+k),.4,hu(46+b)) for i,k in enumerate((0,2,4,7,4,2,4,2))]; s.n(5,T,deg(AEO,38,g)-(12 if deg(AEO,38,g)>46 else 0),1.8,58); [s.n(1,T+q,deg(AEO,50,g+4),.2,46) for q in (1.5,3)]; (b>=6) and [s.n(4,T,p,3.98,20+b*3) for p in ch(AEO,62,g,(0,2))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,76,26),(1.5,77,18),(2.5,77,20))]; (b%2) and s.n(3,T+3,deg(AEO,74,g+4),1.8,40+b)
    mel(s,2,AEO,62,[(None,4),(None,4),(4,1.5),(5,.5),(4,1),(2,1), (3,3),(None,1), (4,1.5),(5,.5),(7,1),(5,1), (4,3),(None,1), (7,1.5),(8,.5),(7,1),(4,1), (6,3),(None,1), (7,1),(8,1),(9,1),(7,1), (8,3),(None,1), (9,1),(7,1),(5,1),(7,1), (9,2),(8,2), (7,1),(5,1),(3,1),(5,1), (6,2),(4,2), (6,2),(8,2), (10,4)],0,60,.95); s.save('suche4',.68,.6)
def kreis():      # sie geht im Kreis um dich herum: Harfe und Celesta drehen sich, Cello. d-Moll, 72
    s=Song(72); s.inst(0,HARP,86,44,100); s.inst(1,CELE,60,88,110); s.inst(2,CLO,88,62,90); s.inst(3,SLO,54,64,110); N=5
    for b in range(N): T=b*3; g=(0,5,3,4,0)[b]; g=tief(g); [s.n(0,tj(T+i*.25,.005),deg(AEO,50,g+k),1.2,hu(40)) for i,k in enumerate((0,2,4,7,9,11,9,7,4,2,4,7))]; [s.n(3,T,p,2.98,32) for p in ch(AEO,62,g)]; s.n(1,T+2,deg(AEO,86,g),1.8,36)
    mel(s,2,AEO,50,[(4,1),(5,1),(4,1), (7,2),(6,1), (5,1.5),(4,.5),(3,1), (4,3), (0,3)],0,66,1.); s.save('kreis',.85,.8)
MA=[(4,.75),(4,.25),(4,1),(7,1),(4,1), (5,.75),(5,.25),(4,1),(2,2), (3,.75),(3,.25),(3,1),(5,1),(3,1), (4,.75),(4,.25),(2,1),(0,2), (4,.75),(4,.25),(4,1),(7,1),(9,1), (8,.75),(7,.25),(6,1),(5,2), (6,.75),(6,.25),(4,1),(5,1),(6,1), (7,2),(7,1),(None,1)]; MC=[0,3,1,0,0,1,4,0]
def _marsch(name,voll=1,bpm=126):      # Sporttag: Schulkapelle. B-Dur
    s=Song(bpm); s.inst(0,TRP if voll else KLA,86,56,46); s.inst(1,TUB,88,64,36); s.inst(2,POS,66,42,46); s.inst(3,PIC,60,86,46); s.inst(4,GLK,54,90,50); s.inst(9,0,90,64,36); N=16
    for b in range(N): g=tief(MC[b%8]); T=b*4; r=deg(ION,34,g); voll and s.n(1,T,r+(12 if r<34 else 0),.8,68); voll and s.n(1,T+2,deg(ION,34,g+4)-(12 if deg(ION,34,g+4)>44 else 0),.8,60); voll and [s.n(2,T+q,p,.3,hu(50)) for q in (1,3) for p in ch(ION,58,g,(0,2))]; [s.n(9,T+q,38,.1,v*(1 if voll else .7)) for q,v in ((0,46),(.75,24),(1,40),(1.75,24),(2,46),(2.5,26),(2.75,26),(3,42),(3.5,30))]; voll and [s.n(9,T+q,36,.2,50) for q in (0,2)]; (voll and b%8==0) and s.n(9,T,49,1,50)
    mel(s,0,ION,58,MA,0,70,.8); mel(s,0,ION,58,MA,32,72,.8); voll and mel(s,3,ION,82,MA,32,46,.8); (voll>1) and mel(s,4,ION,82,MA,0,48,.6); s.save(name,.5,.42)
def marsch4(): _marsch('marsch4')
def marschleer(): _marsch('marschleer',0,112)      # alle Kinder haben ihre Mama dabei
def marschvoll(): _marsch('marschvoll',2,132)
def dunkel4():      # und dann wird es dunkel: tiefes Tremolo, Trommel. 80
    s=Song(80); s.inst(0,TREM,84,64,90); s.inst(1,TAI,96,64,80); s.inst(2,TUB,84,54,70); s.inst(3,CB,86,64,70); s.inst(4,STR,64,64,90); N=4
    for b in range(N): T=b*4; [s.n(0,T,p+b,3.98,40+b*12) for p in (38,45,50)]; s.n(3,T,38+b,3.95,60+b*8); s.n(2,T,38+b,3.6,56+b*10); [s.n(1,T+q,k,.6,v+b*8) for q,k,v in ((0,40,60),(2,43,46),(3,43,40))]
    s.save('dunkel4',.75,.65)
def sieg4():      # ein Schritt, und du hast gewonnen: Fanfare. B-Dur, 126
    s=Song(126); s.inst(0,TRP,100,50,60); s.inst(1,POS,84,78,60); s.inst(2,TIM,96,64,60); s.inst(3,STR,80,64,70); s.inst(4,TUB,88,64,46); s.inst(5,GLK,60,88,70); s.inst(9,0,88,64,46)
    [(s.n(0,t,p,d*.92,86),s.n(1,t,p-12,d*.92,72)) for t,p,d in ((0,65,.33),(.33,65,.33),(.66,65,.34),(1,70,1),(2,74,.5),(2.5,72,.5),(3,77,2),(5,74,.5),(5.5,75,.5),(6,77,1),(7,79,1),(8,82,3))]; [s.n(3,t,p,d,62) for t,d,c in ((1,2,(58,62,65)),(3,3,(58,62,65)),(6,2,(57,60,65)),(8,3.5,(58,62,65,70))) for p in c]; [s.n(4,t,p,.9,76) for t,p in ((0,41),(1,34+12),(3,46),(5,43),(6,41),(7,41),(8,46))]; [s.n(2,t,p,.6,84) for t,p in ((0,41),(1,46),(3,46),(6,41),(7,41),(8,46))]; [s.n(9,t,49,2,64) for t in (1,8)]; [s.n(9,7+i*.125,38,.1,40+i*4) for i in range(8)]; [s.n(5,8+i*.12,p,1,56) for i,p in enumerate((82,86,89,94))]; s.save('sieg4',.6,.5)
def besterTag(): _marsch('besterTag',2,138)
def haeme():      # alle lachen: tiefe Streicher rutschen ab. 66
    s=Song(66); s.inst(0,CLO,88,56,90); s.inst(1,TREM,60,64,100); s.inst(2,CB,80,64,80); s.inst(3,PNO,60,60,110); N=4
    for b in range(N): T=b*4; [s.n(1,T,p-b,3.98,44-b*3) for p in (58,62,65)]; s.n(2,T,46-b if 46-b>40 else 41,3.9,52); s.n(3,T+2,70-b*2,3,40)
    mel(s,0,AEO,46,[(4,1.5),(3,.5),(2,1),(0,1), (3,2),(1,2), (2,1),(1,1),(0,1),(-1,1), (0,4)],0,64,1.); s.save('haeme',.84,.78)
# ------------------------------------------------ sie kommt nicht mehr, ihr sucht sie
def leer4():      # kein Zeh. Nicht einer: Cello allein, ein Klavierton. f-Moll, 54
    s=Song(54); s.inst(0,CLO,92,60,110); s.inst(1,PNO,62,60,120); s.inst(2,SLO,40,64,120); N=4
    for b in range(N): T=b*4; s.n(1,tj(T+1),(77,72,73,72)[b],3,34); [s.n(2,T,p,3.98,24) for p in ((53,60),(53,61),(51,60),(53,56))[b]]
    mel(s,0,AEO,41,[(4,3),(5,1), (4,2),(2,2), (3,1.5),(2,.5),(1,2), (0,4)],0,58,1.); s.save('leer4',.9,.88)
def fahrt4():      # alle in einem Lastwagen: Mundharmonika, Banjo, Zupfbass, Hufeklappern. G mixolydisch, 132
    MIX=[0,2,4,5,7,9,10]; s=Song(132); s.inst(0,HRM,88,56,56); s.inst(1,BANJO,86,42,40); s.inst(2,BASS,94,64,34); s.inst(3,FIDL,70,84,56); s.inst(4,GTR,62,72,40); s.inst(9,0,80,64,36); C=[0,0,6,3,0,0,4,0,3,3,0,0,6,3,0,0]; N=32
    for b in range(N): g=tief(C[b%16]); T=b*4; r=deg(MIX,43,g); r-=12 if r>47 else 0; s.n(2,T,r,.8,68); s.n(2,T+2,r+7 if r<41 else r-5,.8,58); [s.n(1,tj(T+i*.5,.006),deg(MIX,55,g+k),.4,hu(50+(8 if i%4==0 else 0))) for i,k in enumerate((0,4,2,4,7,4,2,4))]; [s.n(4,tj(T+q),p,.3,hu(46)) for q in (1,3) for p in ch(MIX,55,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,50),(1,38,30),(2,36,42),(3,38,32),(.5,76,22),(1.5,77,18),(2.5,76,22),(3.5,77,18))]
    A=[(4,1.5),(5,.5),(7,1),(4,1), (2,1),(4,1),(2,1),(0,1), (1,1),(3,1),(6,1),(5,1), (5,2),(3,2), (4,1.5),(5,.5),(7,1),(9,1), (8,.5),(7,.5),(5,1),(4,2), (4,1),(3,1),(1,1),(4,1), (7,3),(None,1), (7,1),(7,.5),(8,.5),(10,1),(7,1), (5,1),(7,1),(5,1),(3,1), (4,1.5),(5,.5),(4,1),(2,1), (0,2),(4,2), (6,1),(5,1),(3,1),(1,1), (3,1),(5,1),(7,2), (4,.5),(5,.5),(4,1),(2,1),(1,1), (0,3),(None,1)]
    mel(s,0,MIX,55+12,A,0,66,.9); mel(s,0,MIX,67,A,64,66,.9); mel(s,3,MIX,67,A,64,54,.9); s.save('fahrt4',.48,.42)
def spur4():      # schwarzer Sand, rote Blaetter: Marimba, tiefe Streicher, am Ende geht der Blick auf. d-Dorisch, 104
    s=Song(104); s.inst(0,MAR,90,50,70); s.inst(1,CB,84,64,60); s.inst(2,FLOE,80,72,90); s.inst(3,TREM,56,64,100); s.inst(9,0,58,64,46); N=6
    for b in range(N): T=b*4; g=tief((0,0,3,3,5,4)[b]); [s.n(0,tj(T+q),deg(DOR,62,g+k),.35,hu(48+b*3)) for q,k in ((0,0),(.5,4),(1,7),(1.75,4),(2.5,2),(3,4),(3.5,7))]; s.n(1,T,deg(DOR,38,g),3.6,58); [s.n(3,T,p,3.98,24+b*6) for p in ch(DOR,62,g,(0,4))]; [s.n(9,T+q,76,.2,24) for q in (0,1.5,3)]
    mel(s,2,DOR,74,[(None,4),(4,1.5),(5,.5),(4,1),(2,1), (3,3),(None,1), (4,1),(5,1),(6,1),(7,1), (9,2),(8,1),(7,1), (8,4)],0,58,.95); s.save('spur4',.72,.65)
def riese4():      # der Riese, der die Seen gemacht hat: Koto, Bambusfloete, Harfe, Wasser. G-Dur-Pentatonik, 88
    s=Song(88); s.inst(0,KOTO,96,48,90); s.inst(1,SHA,84,72,120); s.inst(2,SLO,56,64,110); s.inst(3,HARP,62,88,100); s.inst(4,BAS,72,64,60); s.inst(5,TAI,56,64,90); YO=[0,2,5,7,9]; N=8; rt=[43,43,48,50,43,40,48,43]
    for b in range(N): T=b*4; r=rt[b]; [s.n(0,tj(T+q),deg(MAJ,55,k),1.6,hu(56)) for q,k in (((0,0),(1,2),(1.5,3),(2.5,5),(3,3)) if b%2==0 else ((0,5),(.5,4),(1,3),(2,2),(3,1)))]; s.n(4,T,r-(12 if r>47 else 0),3.6,54); [s.n(2,T,p,3.98,30) for p in (r+12,r+19)]; (b%4==0) and s.n(5,T,41,1,54); (b%2) and [s.n(3,T+2+i*.12,deg(MAJ,67,i),1.4,38) for i in range(7)]
    mel(s,1,MAJ,67,[(None,4),(3,1.5),(4,.5),(5,2), (3,1),(2,1),(1,2), (2,3),(None,1), (3,1.5),(4,.5),(6,2), (5,1),(4,1),(3,2), (4,1),(3,1),(2,1),(1,1), (0,4)],0,66,1.); s.save('riese4',.78,.7)
def punkte():      # sie sind alle links: Zupfgeigen zaehlen, Vibraphon fragt. a-Moll, 108
    s=Song(108); s.inst(0,PIZ,90,48,56); s.inst(1,VIB,78,78,90); s.inst(2,CB,78,64,56); s.inst(3,TREM,50,64,100); s.inst(9,0,62,64,46); N=7; rt=[45,45,41,41,43,43,40]
    for b in range(N): r=rt[b]; T=b*4; [s.n(0,tj(T+q),r+k,.22,hu(54+b*2)) for q,k in ((0,0),(1,12),(1.5,15 if r in (45,40) else 16),(2,19),(3,12),(3.5,7))]; s.n(2,T,r-(12 if r>44 else 0),1.8,54); (b>=3) and [s.n(3,T,p,3.98,22+b*5) for p in (r+24,r+31)]; [s.n(9,T+q,76,.2,24) for q in (0,2)]
    mel(s,1,AEO,69,[(None,4),(4,1),(5,1),(4,2), (None,4), (5,1),(7,1),(5,2), (None,4), (6,1),(7,1),(8,2), (9,4)],0,58,1.); s.save('punkte',.65,.58)
def hinkt():      # BUMM, tipp, BUMM, tipp: Cello und Klavier im Humpelschritt. g-Moll, 60
    s=Song(60); s.inst(0,CLO,92,58,100); s.inst(1,PNO,74,66,110); s.inst(2,SLO,52,64,115); s.inst(3,CB,76,64,90); N=8; C=[0,5,3,4,0,5,1,4]
    for b in range(N): g=tief(C[b]); T=b*3; s.n(3,T,deg(AEO,31,g)+(12 if deg(AEO,31,g)<33 else 0),1.6,54); s.n(1,T,deg(AEO,43,g),1.6,48); s.n(1,T+1.75,deg(AEO,67,g+2),.9,30); [s.n(2,T,p,2.98,26+b) for p in ch(AEO,55,g)]
    mel(s,0,AEO,43,[(None,3),(4,1.5),(5,.5),(4,1), (7,2),(5,1), (4,3), (4,1.5),(5,.5),(7,1), (9,2),(7,1), (8,1),(5,1),(3,1), (4,3)],0,62,1.); s.save('hinkt',.88,.84)
# ------------------------------------------------ der Berg
def berg4():      # Nebel, und der Berg hat Streifen: hohle Quinten, Bambusfloete, Horn. 60
    s=Song(60); s.inst(0,TREM,54,64,115); s.inst(1,SHA,86,70,125); s.inst(2,CB,80,64,90); s.inst(3,HORN,70,44,115); s.inst(4,CELE,50,90,120); s.inst(5,FAG,80,56,70); N=5
    for b in range(N): T=b*4; [s.n(0,T,p,3.98,28+b*3) for p in ((50,57),(48,55),(50,57),(53,60),(50,57))[b]]; s.n(2,T,(38,36,38,41,38)[b],3.9,50); (b%2) and s.n(4,T+2,(86,89,84,88,86)[b],2,32)
    mel(s,1,DOR,62,[(4,2),(5,1),(4,1), (2,3),(None,1), (3,1.5),(4,.5),(6,2), (4,4)],0,60,1.); mel(s,3,DOR,50,[(0,2),(4,2)],12,46,1.); s.save('berg4',.9,.86)
def socke4():      # der Berg traegt eine Socke: der Walzer in den Hoernern, breit. F-Dur, 72
    s=Song(72); s.inst(0,HORN,100,52,100); s.inst(1,SLO,78,64,110); s.inst(2,HARP,84,42,100); s.inst(3,CB,86,64,80); s.inst(4,TIM,84,64,90); s.inst(5,CHO,60,64,120); s.inst(6,VIO,84,74,100); s.inst(9,0,60,64,80); C=CH_A+[0]
    for b,g in enumerate(C): g=tief(g); T=b*3; f=1. if b<2 else .74; [s.n(1,T,p,2.98,hu(54*f,2)) for p in ch(ION,53,g,(0,2,4,7))]; [s.n(2,tj(T+i*.25,.006),deg(ION,41,g+k),1.3,hu(44*f)) for i,k in enumerate((0,2,4,7,9,11,14,11,9,7,4,2))]; s.n(3,T,deg(ION,29,g),2.95,60*f); [s.n(5,T,p,2.98,44*f) for p in ch(ION,65,g,(0,2))]
    s.n(4,0,41,2,84); s.n(9,0,49,4,56); mel(s,0,ION,53,TH_A,0,76,1.); mel(s,6,ION,65,TH_A[11:],12,58,1.); s.n(0,24,53,3,60); s.save('socke4',.88,.84)
def tempel4():      # im Dorn sind Fenster: Gong, Koto-Tropfen, Fagott wundert sich. Insen auf D, 76
    s=Song(76); s.inst(0,KOTO,92,48,110); s.inst(1,TREM,52,64,115); s.inst(2,FAG,86,64,70); s.inst(3,TBL,54,70,120); s.inst(4,CB,76,64,80); s.inst(5,SHA,78,76,120); N=5
    for b in range(N): T=b*4; [s.n(1,T,p,3.98,26+b*3) for p in ((50,57),(51,57),(50,57),(51,58),(50,57))[b]]; [s.n(0,tj(T+q),deg(INS,62,k),2.2,hu(54)) for q,k in (((0,0),(.5,1),(1.5,3)),((.5,4),(2,3)),((0,5),(1,4),(1.5,3),(3,1)),((1,2),(2.5,1)),((0,0),(2,0)))[b]]; s.n(4,T,38,3.8,48); (b%2==0) and s.n(3,T,62,3,40)
    mel(s,2,INS,38,[(None,4),(5,1),(6,.5),(5,.5),(3,2), (None,4), (4,.5),(3,.5),(1,1),(2,2), (0,4)],0,62,.9); mel(s,5,INS,62,[(5,3),(6,1),(5,4)],8,54,1.); s.save('tempel4',.88,.84)
def korken():      # der Turm fliegt: Galopp, Rutsche, Landung. C-Dur, 168
    s=Song(168); s.inst(0,PIC,78,64,50); s.inst(1,TUB,90,64,36); s.inst(2,ACC,62,42,46); s.inst(3,XYL,74,84,46); s.inst(9,0,86,64,36); C=[0,0,4,4,0,0,4,0]; N=8
    for b in range(N): g=tief(C[b]); T=b*4; s.n(1,T,deg(ION,36,g)+(12 if deg(ION,36,g)<34 else 0),.7,70); s.n(1,T+2,deg(ION,36,g+4)-(12 if deg(ION,36,g+4)>45 else 0),.7,60); [s.n(2,T+q,p,.25,52) for q in (1,3) for p in ch(ION,60,g)]; [s.n(9,T+i*.5,38 if i%2 else 36,.1,44 if i%2 else 50) for i in range(8)]
    mel(s,0,ION,84,[(0,.5),(1,.5),(2,.5),(3,.5),(4,1),(4,1), (5,.5),(4,.5),(3,.5),(2,.5),(4,2), (4,.5),(3,.5),(4,.5),(5,.5),(6,1),(4,1), (3,.5),(2,.5),(1,.5),(0,.5),(1,2), (0,.5),(1,.5),(2,.5),(3,.5),(4,1),(7,1), (9,.5),(7,.5),(5,.5),(4,.5),(7,2), (6,.5),(5,.5),(4,.5),(3,.5),(1,1),(4,1), (0,2),(None,2)],0,66,.75); mel(s,3,ION,72,[(0,.5),(1,.5),(2,.5),(3,.5),(4,1),(4,1), (5,.5),(4,.5),(3,.5),(2,.5),(4,2)]*2,0,50,.5); s.save('korken',.5,.42)
def andenken():      # mit Andenkenladen: Shamisen-Schlager. Insen/Dur, 132
    s=Song(132); s.inst(0,SHAM,96,54,46); s.inst(1,BASS,88,64,34); s.inst(2,GLK,56,86,60); s.inst(9,0,74,64,36); N=4; C=[0,3,4,0]
    for b in range(N): g=tief(C[b]); T=b*4; s.n(1,T,deg(ION,38,g),.8,64); s.n(1,T+2,deg(ION,38,g+4)-(12 if deg(ION,38,g+4)>45 else 0),.8,56); [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,44),(1,39,30),(2,36,36),(3,39,32))]
    mel(s,0,MAJ,62,[(3,.5),(3,.5),(4,.5),(3,.5),(2,1),(3,1), (5,.5),(5,.5),(6,.5),(5,.5),(4,2), (3,.5),(4,.5),(3,.5),(2,.5),(1,1),(2,1), (0,2),(None,2)],0,74,.6); mel(s,2,MAJ,86,[(3,.5),(3,.5),(4,.5),(3,.5),(2,1),(3,1), (5,.5),(5,.5),(6,.5),(5,.5),(4,2), (3,.5),(4,.5),(3,.5),(2,.5),(1,1),(2,1), (0,2),(None,2)],0,46,.5); s.save('andenken',.5,.44)
def aufsteh():      # der Berg steht auf: Pauken, tiefes Blech, Hoerner, Chor. d nach F, 76
    s=Song(76); s.inst(0,HORN,100,50,90); s.inst(1,TUB,90,60,80); s.inst(2,TIM,100,64,90); s.inst(3,STR,92,64,90); s.inst(4,TAI,100,64,90); s.inst(5,CHO,78,64,120); s.inst(6,CB,92,64,70); s.inst(7,HARP,70,40,100); s.inst(9,0,76,64,90); C=[5,5,3,4,0,0]; N=6
    for b in range(N): g=tief(C[b]); T=b*4; f=(.5,.7,.86,1.,1.,.7)[b]; [s.n(3,T,p,3.98,72*f) for p in ch(ION,53,g,(0,2,4,7))]; s.n(6,T,deg(ION,29,g)+(12 if deg(ION,29,g)<29 else 0),3.95,76*f); s.n(1,T,deg(ION,41,g)-(12 if deg(ION,41,g)>46 else 0),3.7,66*f); [s.n(4,T+q,k,.7,v*f) for q,k,v in ((0,40,96),(2,43,66),(3,43,56),(3.5,45,60))]; (b>=2) and [s.n(5,T,p,3.98,62*f) for p in ch(ION,65,g,(0,2,4))]; (b>=4) and [s.n(7,tj(T+i*.25,.006),deg(ION,41,g+k),1.4,44) for i,k in enumerate((0,2,4,7,9,11,14,16,18,16,14,11,9,7,4,2))]
    [s.n(2,i*.125,38,.14,22+i*1.5) for i in range(64)]; s.n(2,8,46,1,80); s.n(2,12,36,1,84); s.n(2,16,41,2,96); s.n(9,16,49,4,76); mel(s,0,ION,53,[(-2,2),(0,2), (2,3),(3,1), (5,2),(4,1),(3,1), (4,2),(6,2), (7,3),(6,.5),(5,.5), (4,4)],0,78,1.); s.save('aufsteh',.85,.8)
def hinauf4():      # hinauf, an den Baeumen, den Voegeln, den Wolken vorbei: alles laeuft nach oben. F-Dur, 104
    s=Song(104); s.inst(0,HARP,92,44,100); s.inst(1,FLOE,80,78,90); s.inst(2,SLO,76,64,110); s.inst(3,GLK,54,90,110); s.inst(4,CHO,64,64,125); s.inst(5,CB,80,64,80); N=5; C=[3,4,0,3,4]
    for b in range(N): g=tief(C[b]); T=b*4; [s.n(0,tj(T+i*.25,.005),deg(ION,41+(12 if b>2 else 0),g+i+(i//4)),1.2,hu(42+b*3)) for i in range(16)]; [s.n(2,T,p+(12 if b>3 else 0),3.98,38+b*7) for p in ch(ION,65,g)]; s.n(5,T,deg(ION,41,g),3.9,50); (b>=2) and [s.n(4,T,p,3.98,34+b*6) for p in ch(ION,65,g,(0,2,4))]; [s.n(3,T+2+i*.25,deg(ION,89,g+i),.8,34+b*3) for i in range(4)]
    mel(s,1,ION,77,[(0,1),(1,1),(2,1),(3,1), (4,2),(5,1),(6,1), (7,2),(8,1),(9,1), (10,2),(9,1),(10,1), (11,4)],0,56,.95); s.save('hinauf4',.86,.82)
# ------------------------------------------------ Einwuerfe
def x_titel(): s=Song(96); s.inst(0,HARP,100,50,100); s.inst(1,SLO,70,64,110); s.inst(2,GLK,64,80,90); s.inst(3,SHAM,92,60,80); [s.n(3,i*.10,deg(MAJ,53,i),1.4,60+i*2) for i in range(10)]; [s.n(1,.95,p,3.2,56) for p in (41,53,57,60,65)]; [s.n(2,1.05+i*.12,p,1.6,54) for i,p in enumerate((89,93,96))]; s.save('x_titel',.8,.75)
def x_fail(): s=Song(120); s.inst(0,MTR,96,60,40); s.inst(1,TUB,86,64,40); [s.n(0,i*.55,p,.5 if i<3 else 1.6,80) for i,p in enumerate((67,66,65,64))]; [s.n(1,i*.55,p,.45 if i<3 else 1.4,70) for i,p in enumerate((43,42,41,40))]; s.save('x_fail',.45,.4)
def x_schock(): s=Song(120); s.inst(0,STR,110,64,60); s.inst(1,BR,100,64,60); s.inst(2,TIM,110,64,60); s.inst(3,TREM,90,64,80); [s.n(0,0,p,.35,112) for p in (50,56,62,68,75)]; [s.n(1,0,p,.35,104) for p in (38,44,50,57)]; s.n(2,0,38,1.2,110); [s.n(3,.3,p,3.0,62-i*6) for i,p in enumerate((62,63,69))]; s.save('x_schock',.6,.5)
def x_chor(): s=Song(60); s.inst(0,CHO,112,64,120); s.inst(1,HARP,84,64,110); s.inst(2,SLO,66,64,110); [s.n(0,0,p,4.5,78) for p in (53,60,65,69,72,77)]; [s.n(2,0,p,4.5,56) for p in (41,53,60)]; [s.n(1,.1+i*.08,deg(ION,53,i),2,60) for i in range(0,18)]; s.save('x_chor',.9,.9)
def x_stich(): s=Song(100); s.inst(0,TUB,104,60,60); s.inst(1,CB,100,64,70); s.inst(2,TREM,84,64,90); s.inst(3,TIM,96,64,80); [s.n(0,0,p,1.6,96) for p in (36,43)]; s.n(1,0,36,3,90); [s.n(2,0,p,3.4,60) for p in (48,51,54)]; s.n(3,0,36,1.4,100); s.save('x_stich',.75,.65)      # tiefer Orchesterstoss
def x_warm(): s=Song(72); s.inst(0,HARP,100,48,110); s.inst(1,STR,86,64,110); s.inst(2,HORN,80,44,100); s.inst(3,CHO,66,64,125); [s.n(0,i*.07,deg(ION,41,i),2.4,54+i) for i in range(18)]; [s.n(1,.9,p,4,62) for p in (41,53,57,60,65)]; s.n(2,.9,60,4,60); [s.n(3,.9,p,4,54) for p in (65,69,72)]; s.save('x_warm',.88,.85)
def x_seufz(): s=Song(76); s.inst(0,CLO,96,58,90); s.inst(1,PIZ,74,72,70); mel(s,0,AEO,41,[(7,1),(5,2)],0,66,1.); [s.n(1,t,p,.4,56) for t,p in ((0,53),(1,49),(1,37))]; s.save('x_seufz',.75,.7)      # zwei fallende Toene
def x_ja(): s=Song(96); s.inst(0,GLK,90,64,100); s.inst(1,HARP,84,60,100); s.inst(2,CELE,80,70,100); [(s.n(0,t,p,2.4,70),s.n(1,t,p-12,2.4,60),s.n(2,t,p,2.,56)) for t,p in ((0,84),(.9,89))]; s.save('x_ja',.88,.85)      # zwei Zehen
def tusch4():      # Album und Frage: der Walzer als Tusch. F-Dur, 192
    s=Song(192); s.inst(0,TRP,88,50,50); s.inst(1,FLOE,86,84,56); s.inst(2,TUB,84,64,40); s.inst(3,GTR,66,42,40); s.inst(4,GLK,66,90,60); s.inst(5,STR,62,64,70); s.inst(9,0,76,64,36); C=CH_A+CH_B
    for b,g in enumerate(C): g=tief(g); T=b*3; r=deg(ION,41,g); s.n(2,T,r-(12 if r>46 else 0),.9,66); [s.n(3,tj(T+q),p,.4,hu(48)) for q in (1,2) for p in ch(ION,53,g)]; [s.n(5,T,p,2.95,36) for p in ch(ION,53,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,38,28),(2,38,30))]
    mel(s,1,ION,77,TH_A,0,70,.85); mel(s,0,ION,65,TH_B[:-3],24,70,.85); mel(s,4,ION,89,TH_B[:-3],24,46,.6); [s.n(0,48,p,2,80) for p in (60,65,69)]; [s.n(5,48,p,3,60) for p in (41,53,60,65)]; s.n(9,48,49,2,64); s.n(9,48,36,.5,70); s.n(2,48,41,1.5,80); s.save('tusch4',.55,.5)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and v.__code__.co_argcount==0 and k in re.findall(r'^def (\w+)\(\):',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
