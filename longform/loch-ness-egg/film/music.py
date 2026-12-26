# Eigene Musik fuer den Nessie-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from mus_lib import *
DUD,GEI,WHI,AKK,KNZ,BAN,GDP,SYB,SAX,CLAV=109,110,78,21,23,105,59,38,65,80
MIX=[0,2,4,5,7,9,10]
# ------------------------------------------------ "Das Lied fuer Agnes" im 6/8-Takt (1 Schlag = 1 Achtel), Stufen in Dur, 0 = Grundton
LA=[(-3,1),(0,1),(1,1),(2,2),(1,1), (0,2),(-2,1),(-3,3), (-3,1),(0,1),(1,1),(2,2),(4,1), (1,5),(None,1), (4,2),(5,1),(4,2),(2,1), (1,1),(2,1),(1,1),(0,2),(-2,1), (-3,1),(0,1),(1,1),(2,2),(1,1), (0,5),(None,1)]
LB=[(4,2),(4,1),(5,2),(7,1), (5,2),(4,1),(2,3), (4,1),(2,1),(1,1),(0,2),(1,1), (1,5),(None,1), (4,2),(4,1),(5,2),(7,1), (8,1),(7,1),(5,1),(4,2),(2,1), (-3,1),(0,1),(1,1),(2,2),(1,1), (0,5),(None,1)]
CA,CB1=[0,3,0,4,0,3,4,0],[0,5,3,4,0,3,4,0]      # hell
CAm,CBm=[5,3,0,4,5,1,4,5],[5,3,1,4,5,3,4,5]      # dieselbe Melodie, traurig begleitet
def harfe6(s,c,root,g,t,v=44,p=(0,4,7,9,7,4)): [s.n(c,tj(t+i,.01),deg(ION,root,tief(g)+k),2.4,hu(v+(8 if i==0 else 0),4)) for i,k in enumerate(p)]
def lied(name,bpm,form,solo=WHI,root=62,intro=2,harfe=1,str_=0,voll=0,traurig=0,zwei=None,bass=0,pno=0,room=.82,lev=.75,ende=1,v=60,okt=0):
    s=Song(bpm); s.inst(0,HARP,82,44,100); s.inst(1,solo,88,64,100); s.inst(2,SLO,48+8*voll,64,115); s.inst(3,VIO if zwei is None else zwei,54,84,105); s.inst(4,HORN,58,42,100); s.inst(5,AAH,42,70,120); s.inst(6,TIM,60,64,90); s.inst(7,CLO,60,54,100); s.inst(8,PNO,74,60,100); t=0
    C={'a':CAm if traurig else CA,'b':CBm if traurig else CB1}; M={'a':LA,'b':LB}
    def takt(g,t,st):
        if harfe: harfe6(s,0,root-12,g,t,40+4*voll)
        if pno: [s.n(8,tj(t+q,.01),deg(ION,root-12,tief(g)+k),2.6,hu(36)) for q,k in ((0,0),(1,4),(2,7),(3,9),(4,7),(5,4))]
        if st: [s.n(2,t,p,5.96,hu(32+7*voll,2)) for p in ch(ION,root-12,tief(g))]; s.n(7 if bass else 2,t,deg(ION,root-24,tief(g)),5.96,38+6*voll)
        if voll>1: s.n(6,t,deg(ION,root-24,tief(g)),1,44); [s.n(5,t,p,5.96,34) for p in ch(ION,root,tief(g),(0,4))]
    for b in range(intro): takt(C['a'][-intro+b] if intro<8 else C['a'][b],t,str_); t+=6
    for i,f in enumerate(form):
        for b in range(8): takt(C[f][b],t+b*6,str_ or i>0)
        mel(s,1,ION,root+12*okt,M[f],t,v,1.02)
        if voll: mel(s,3,ION,root,M[f],t,42+4*voll,1.03)
        if voll>1: mel(s,4,ION,root-12,M[f],t,46,1.)
        t+=48
    if ende: g=5 if traurig else 0; s.n(0,t,deg(ION,root-24,tief(g)),6,44); [s.n(0,t+.14*i,p,6,40) for i,p in enumerate(ch(ION,root-12,tief(g),(0,2,4,7)))]; [s.n(2,t,p,7,30) for p in ch(ION,root-12,tief(g))]
    s.save(name,room,lev)
def l_harfe(): lied('l_harfe',168,'ab',solo=WHI,harfe=1,str_=0)               # Einstieg: Harfe und Blechfloete
def l_abend(): lied('l_abend',160,'abab',solo=WHI,str_=1,zwei=GEI,voll=1)      # jeden Abend um neun
def l_uhr(): lied('l_uhr',150,'ab',solo=MBOX,okt=1,str_=0,intro=1)             # Spieluhr: sie schlaeft mit einem Spielzeug
def l_floete(): lied('l_floete',138,'ab',solo=WHI,harfe=0,str_=0,intro=0,room=.9,lev=.9)      # ganz allein
def l_traurig(): lied('l_traurig',138,'abab',solo=PNO,harfe=0,pno=1,str_=1,bass=1,traurig=1,zwei=CLO,voll=0,intro=2,v=56,okt=1,room=.86,lev=.8)
def l_abschied(): lied('l_abschied',132,'abab',solo=CLO,harfe=1,pno=1,str_=1,traurig=1,voll=1,zwei=VIO,v=66,intro=2,room=.86,lev=.8)
def l_warten(): lied('l_warten',120,'a',solo=OBO,harfe=1,str_=1,traurig=1,intro=4,v=50,room=.9,lev=.85)
def l_gross(): lied('l_gross',150,'ab',solo=WHI,okt=1,harfe=1,str_=1,voll=2,intro=1,v=72,room=.8,lev=.75)       # Wiedersehen
def l_klavier(): lied('l_klavier',140,'ab',solo=PNO,okt=1,harfe=0,pno=1,str_=0,intro=1,v=54,room=.85,lev=.8)
# ------------------------------------------------ Dudelsack: schrecklich, alt und schrecklich, vierzig auf einmal
def _dudel(name,bpm,noten,start=1.2,falsch=(),dro=1,v=96,wackel=.10,room=.5,lev=.4,mehr=None):
    s=Song(bpm); s.inst(0,DUD,110,64,40); s.inst(1,DUD,84,50,40); s.inst(2,DUD,70,78,40)
    if dro: L_=sum(d for _,d in noten)+start+1.2; s.n(1,0,43,.5,70); s.n(1,.42,44,.42,76); s.n(1,.8,45,L_,80); s.n(2,.3,56,.5,60); s.n(2,.75,57,L_-.4,66)
    t=start
    for i,(k,d) in enumerate(noten):
        if k is not None:
            p=deg(ION,74,k)+(dict(falsch).get(i,0)); s.n(0,t+R.uniform(-wackel,wackel),p,d*R.uniform(.9,1.12),v)
            if i%3==1: s.n(0,t-.10,p+R.choice((2,3,5)),.12,v-10)
        t+=d
    if mehr: mehr(s,t)
    s.save(name,room,lev)
def d_kind(): _dudel('d_kind',205,LA[:13],falsch=((3,1),(5,-1),(8,2),(11,1),(12,-1)))
def d_kurz(): _dudel('d_kurz',215,LA[:8],falsch=((3,1),(6,-1)))
def d_alt(): _dudel('d_alt',168,LA[:13],falsch=((3,-1),(7,1),(11,-1)),wackel=.16)
def d_alt2(): _dudel('d_alt2',150,LA,falsch=((3,-1),(19,1)),wackel=.12)
def d_vierzig():      # vierzig Dudelsaecke, keiner spielt gleich
    s=Song(200); 
    for c in range(8): s.inst(c,DUD,82,20+c*12,50)
    for c in range(8):
        t=R.uniform(0,2.2); s.n(c,t,45 if c%2 else 57,96,64)
        for r in range(2):
            for k,d in LA+LB:
                if k is not None: s.n(c,t+1+R.uniform(-.22,.22),deg(ION,74 if c%3 else 62,k)+(R.choice((-1,1)) if R.random()<.10 else 0),d*.98,72)
                t+=d
    s.save('d_vierzig',.6,.5)
def d_gross():      # du und sie zusammen: Dudelsack ueber Streichern, Harfe, Hoernern
    s=Song(150); s.inst(0,DUD,92,60,60); s.inst(1,DUD,60,50,60); s.inst(2,SLO,62,64,110); s.inst(3,HARP,84,44,100); s.inst(4,HORN,66,42,100); s.inst(5,AAH,56,72,120); s.inst(6,TIM,70,64,90); s.inst(7,CLO,66,54,100); s.inst(8,WHI,56,84,100); t=3; s.n(1,.4,57,24*6+4,52); s.n(1,.4,45,24*6+4,56)
    for f,C in (('a',CA),('b',CB1),('a',CA)):
        M=LA if f=='a' else LB; mel(s,0,ION,74,M,t,84,1.02); mel(s,8,ION,74,M,t,44,1.02); mel(s,4,ION,50,M,t,52,1.); mel(s,7,ION,50,[(k-2 if k is not None else None,d) for k,d in M],t,46,1.)
        for b in range(8): g=C[b]; T=t+b*6; harfe6(s,3,50,g,T,48); [s.n(2,T,p,5.96,46) for p in ch(ION,62,tief(g))]; s.n(2,T,deg(ION,38,tief(g)),5.96,50); [s.n(5,T,p,5.96,40) for p in ch(ION,62,tief(g),(0,4))]; s.n(6,T,deg(ION,38,tief(g)),1,56); (b%4==3) and [s.n(6,T+3+q*.5,deg(ION,38,tief(g)),.5,36+q*6) for q in range(6)]
        t+=48
    [s.n(2,t,p,7,48) for p in (50,57,62,66,69)]; s.n(6,t,38,3,64); [s.n(3,t+.12*i,p,6,46) for i,p in enumerate((50,57,62,66,69,74))]; s.save('d_gross',.78,.7)
# ------------------------------------------------ Dorf, Jig, Wachsen
def dorf():      # freches Dorf: Zupfgeigen, Fagott, Pikkolo. D-Mixolydisch, 6/8
    s=Song(236); s.inst(0,PIZ,90,46,40); s.inst(1,FAG,84,72,46); s.inst(2,PIC,50,84,60); s.inst(3,CB,78,64,40); s.inst(4,KLA,60,40,60); s.inst(9,0,76,64,40); C=[0,0,6,6,0,0,4,0]; N=40
    for b in range(N): g=C[b%8]; T=b*6; G=g if g<4 else g-7; [s.n(0,tj(T+q),p,.5,hu(48)) for q in (2,5) for p in ch(MIX,62,G)]; s.n(3,T,deg(MIX,38,G)+(12 if deg(MIX,38,G)<28 else 0),1.4,66); s.n(3,T+3,deg(MIX,38,G+4),1.2,52)
    A=[(0,2),(2,1),(4,2),(2,1), (4,1),(5,1),(4,1),(2,3), (6,2),(4,1),(3,2),(1,1), (3,1),(4,1),(3,1),(1,3), (0,2),(2,1),(4,2),(7,1), (6,1),(5,1),(4,1),(2,3), (1,2),(4,1),(3,1),(2,1),(1,1), (0,3),(None,3)]
    for i in range(1,5): mel(s,(1,4)[i%2==0],MIX,(50,62)[i%2==0],A,i*48,60,.7); (i>2) and mel(s,2,MIX,86,A,i*48,38,.6)
    for b in range(N): [s.n(9,b*6+q,k,.2,hu(v,4)) for q,k,v in ((0,41,44),(2,76,26),(3,41,30),(5,76,24))]
    s.save('dorf')
def _jig(name,bpm,N,root,lead,zwei,voll=1):      # Tanz im 6/8: Fiedel, Floete, Banjo, Rahmentrommel
    s=Song(bpm); s.inst(0,lead,84,54,50); s.inst(1,zwei,64,78,60); s.inst(2,BAN,66,40,40); s.inst(3,GIT,62,84,46); s.inst(4,CB,80,64,40); s.inst(5,TAI,86,64,40); s.inst(9,0,72,64,40); C=[0,0,3,4,0,3,4,0]+[5,3,0,4,5,3,4,0]
    A=[(4,1),(5,1),(4,1),(2,1),(3,1),(4,1), (7,2),(5,1),(4,3), (5,1),(7,1),(5,1),(3,1),(4,1),(5,1), (4,1),(2,1),(1,1),(1,2),(3,1), (4,1),(5,1),(4,1),(2,1),(3,1),(4,1), (7,1),(8,1),(9,1),(5,2),(4,1), (4,1),(3,1),(2,1),(1,1),(2,1),(-1,1), (0,3),(None,3)]
    B=[(9,2),(8,1),(7,2),(5,1), (7,1),(5,1),(3,1),(5,3), (4,1),(5,1),(7,1),(9,2),(7,1), (8,3),(6,2),(4,1), (9,2),(8,1),(7,2),(5,1), (7,1),(8,1),(9,1),(10,2),(9,1), (8,1),(7,1),(6,1),(4,1),(6,1),(8,1), (7,3),(None,3)]
    for b in range(N):
        g=tief(C[b%16]); T=b*6; s.n(4,T,deg(ION,root-24,g),1.6,64); s.n(4,T+3,deg(ION,root-24,g+4)-(12 if deg(ION,root-24,g+4)>47 else 0),1.2,50); [s.n(3,tj(T+q),p,1.,hu(40)) for q in (2,5) for p in ch(ION,root-12,g)]; [s.n(2,tj(T+q),deg(ION,root,g+(0,2,4,7,4,2)[q]),.8,hu(36+(6 if q%3==0 else 0))) for q in range(6)]
        [s.n(5,T+q,38,.6,v) for q,v in ((0,54),(2,30),(3,42),(5,32))]
    for i in range(1,N//8): m=(A,B)[(i-1)%2]; mel(s,0,ION,root,m,i*48,60,.86); (voll and i>1) and mel(s,1,ION,root+12*(zwei!=GEI),m,i*48,42,.86)
    s.save(name,.55,.45)
def jig(): _jig('jig',330,48,67,GEI,WHI)
def wachs(): _jig('wachs',290,40,62,WHI,KLA)
def see():      # der tiefe schwarze See: tiefe Streicher, Harfe, Chor, Horn. d-Moll, 70
    s=Song(70); s.inst(0,SLO,60,64,110); s.inst(1,HARP,76,44,110); s.inst(2,OOH,48,72,120); s.inst(3,HORN,66,42,100); s.inst(4,TIM,62,64,90); s.inst(5,CLO,70,54,90); N=20; C=[0,5,2,6,0,3,5,4]
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(0,T,p,3.98,hu(36,2)) for p in ch(AEO,50,g)]; s.n(5,T,deg(AEO,38,g),3.95,46); [s.n(1,tj(T+q),deg(AEO,50,g+k),2,hu(40)) for q,k in ((0,0),(.5,4),(1,7),(1.5,9),(2,11),(2.5,9),(3,7),(3.5,4))]; (b>3) and [s.n(2,T,p,3.98,32) for p in ch(AEO,62,g,(0,4))]; (b%4==0) and s.n(4,T,38,2,44)
    M=[(0,2),(2,1),(4,1), (3,3),(2,1), (4,2),(6,1),(4,1), (3,4), (4,2),(7,2), (6,2),(4,1),(3,1), (2,2),(1,1),(3,1), (1,4)]; mel(s,3,AEO,50,M,16,48,1.); mel(s,3,AEO,50,M,48,50,1.); s.save('see',.85,.8)
# ------------------------------------------------ 1933: Strasse, Wal, Zeitung, Reporter, Jaeger
def strasse():      # Autofahrt 1933: Swing mit Klarinette und gestopfter Trompete. F-Dur, 184
    s=Song(184); s.inst(0,KLA,78,46,50); s.inst(1,GDP,70,82,50); s.inst(2,BAN,72,40,40); s.inst(3,BASS,86,64,30); s.inst(4,PNO,58,76,40); s.inst(9,0,70,64,40); C=[0,5,1,4,0,5,1,4,3,3,0,5,1,4,0,4]; N=32
    for b in range(N): g=tief(C[b%16]); T=b*4; [s.n(3,T+q,deg(ION,41,g+k)-(12 if deg(ION,41,g+k)>50 else 0),.9,62) for q,k in ((0,0),(1,2),(2,4),(3,2))]; [s.n(2,tj(T+q),p,.35,hu(46)) for q in (1,3) for p in ch(ION,60,g,(0,2,4))]; [s.n(4,tj(T+q),p,.3,hu(34)) for q in (1.66,3.66) for p in ch(ION,65,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,42,30),(1,38,30),(1.66,42,22),(2,42,30),(3,38,32),(3.66,42,24))]
    A=[(4,1),(5,.66),(4,.34),(2,1),(4,1), (7,1.66),(5,.34),(4,2), (3,1),(4,.66),(3,.34),(1,1),(3,1), (4,3),(None,1), (4,1),(5,.66),(4,.34),(2,1),(4,1), (7,1.66),(9,.34),(7,2), (8,.66),(7,.34),(5,.66),(4,.34),(3,.66),(4,.34),(1,1), (0,3),(None,1)]
    mel(s,0,ION,65,A,0,60,.8); mel(s,1,ION,65,A,32,56,.8); mel(s,0,ION,65,A,64,62,.8); mel(s,1,ION,65,A,96,58,.8); mel(s,0,ION,77,A,96,40,.8); s.save('strasse',.45,.4)
def gross():      # etwas Grosses im Wasser: Tremolo, tiefe Schritte. 80
    s=Song(80); s.inst(0,TREM,58,64,90); s.inst(1,CLO,80,54,80); s.inst(2,TIM,80,64,80); s.inst(3,TUB,66,64,70); N=14
    for b in range(N): h=min(b,8); s.n(0,b*4,62+h//2,3.98,32+h*3); s.n(0,b*4,69+h//2,3.98,28+h*3); [s.n(1,b*4+q,p,.9,56+h*2) for q,p in ((0,38),(1,39),(2,38),(3,41-(b%2)*2))]; s.n(2,b*4,38,1,46+h*3); (b>2) and s.n(3,b*4+2,33,1.6,50+h*2)
    s.save('gross',.7,.6)
def zirkus():      # Reporter, Netze, Geld: Marsch mit Humtata. B-Dur, 126 (2/4 als 4 Schlaege)
    s=Song(230); s.inst(0,TUB,86,64,36); s.inst(1,BR,56,48,40); s.inst(2,KLA,74,80,46); s.inst(3,PIC,56,40,50); s.inst(4,POS,72,72,46); s.inst(9,0,86,64,40); C=[0,0,4,4,4,4,0,0,0,0,3,3,1,4,0,0]; N=48
    for b in range(N): g=tief(C[b%16]); T=b*4; s.n(0,T,deg(ION,46,g)-(12 if deg(ION,46,g)>50 else 0),1.2,66); s.n(0,T+2,deg(ION,46,g+4)-12,1.,56); [s.n(1,tj(T+q),p,.5,hu(50)) for q in (1,3) for p in ch(ION,58,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,50),(1,38,34),(2,36,42),(3,38,36),(3.5,38,22))]
    A=[(4,1),(3,.5),(4,.5),(5,1),(4,1), (2,2),(4,2), (3,1),(2,.5),(3,.5),(4,1),(3,1), (1,4), (6,1),(5,.5),(6,.5),(7,1),(6,1), (4,2),(3,2), (2,1),(4,1),(3,1),(1,1), (0,3),(None,1), (4,1),(3,.5),(4,.5),(5,1),(4,1), (7,2),(4,2), (5,1),(4,.5),(5,.5),(7,1),(5,1), (3,4), (8,1),(7,1),(5,1),(3,1), (4,1),(6,1),(8,1),(6,1), (7,1),(4,1),(2,1),(1,1), (0,3),(None,1)]
    for i in range(3): mel(s,2,ION,70,A,i*64,58,.7); (i>0) and mel(s,3,ION,82,A,i*64,42,.6); (i==2) and mel(s,4,ION,58,A,i*64,54,.8)
    s.save('zirkus',.5,.4)
def jaeger():      # der grosse Jaeger: Heldenblech, das sich zu ernst nimmt. c-Moll/Es-Dur, 104
    s=Song(104); s.inst(0,TRP,82,50,60); s.inst(1,HORN,84,72,70); s.inst(2,POS,76,84,60); s.inst(3,TIM,90,64,70); s.inst(4,BR,60,64,60); s.inst(5,TUB,76,64,46); s.inst(9,0,80,64,50); C=[0,5,3,4,0,5,4,0]; N=16
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(4,T+q,p,.6,50) for q in (0,1.5,2) for p in ch(AEO,60,g)]; s.n(5,T,deg(AEO,36,g),1.6,62); s.n(5,T+2,deg(AEO,36,g),1.2,54); s.n(3,T,deg(AEO,36,g),.8,66); [s.n(9,T+q,38,.1,v) for q,v in ((0,46),(.5,24),(.75,28),(1,40),(2,46),(2.5,24),(2.75,28),(3,40),(3.5,30))]
    M=[(0,1),(0,.5),(2,.5),(4,2), (7,1.5),(6,.5),(5,2), (3,1),(3,.5),(5,.5),(7,2), (6,1.5),(5,.5),(4,2), (0,1),(0,.5),(2,.5),(4,2), (7,1.5),(8,.5),(9,2), (8,1),(7,1),(6,1),(4,1), (7,3),(None,1)]
    mel(s,0,AEO,60,M,0,70,.9); mel(s,1,AEO,48,M,0,62,.95); mel(s,0,AEO,60,M,32,72,.9); mel(s,2,AEO,48,M,32,64,.95); s.save('jaeger',.6,.5)
def nachtw():      # sie wartet unten auf das Lied: Liegetoene, einzelne Harfentoene. d-Moll, 56
    s=Song(56); s.inst(0,SLO,44,64,120); s.inst(1,HARP,72,80,120); s.inst(2,CLO,58,50,110); s.inst(3,OOH,36,70,120); N=16
    for b in range(0,N,2): g=tief((0,5,3,4)[b//2%4]); [s.n(0,b*4,p,7.95,30) for p in ch(AEO,50,g)]; s.n(2,b*4,deg(AEO,38,g),7.9,38); [s.n(3,b*4,p,7.95,26) for p in ch(AEO,62,g,(0,4))]; [s.n(1,tj(b*4+q),deg(AEO,74,k),3,hu(38)) for q,k in ((1,(4,2,3,1)[b//2%4]),(3,(2,0,1,-1)[b//2%4]),(5.5,(0,-1,0,1)[b//2%4]))]
    s.save('nachtw',.88,.85)
# ------------------------------------------------ Buergermeister, Oma, Schleichen, Museum
def buerger():      # wichtigtuerisch: Tuba, Fagott, Oboe. B-Dur, 100
    s=Song(100); s.inst(0,TUB,84,58,40); s.inst(1,FAG,78,74,46); s.inst(2,OBO,66,48,56); s.inst(3,PIZ,76,80,40); s.inst(9,0,66,64,40); C=[0,4,0,4,3,0,4,0]; N=16
    for b in range(N): g=tief(C[b%8]); T=b*4; s.n(0,T,deg(ION,46,g)-(12 if deg(ION,46,g)>50 else 0),.9,64); s.n(0,T+2,deg(ION,46,g+4)-12,.8,54); [s.n(3,tj(T+q),p,.3,hu(44)) for q in (1,3) for p in ch(ION,58,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,41,40),(2,41,32),(3,76,24))]
    M=[(0,1),(2,.5),(4,.5),(7,1),(4,1), (6,.75),(5,.25),(4,1),(1,1),(None,1), (0,1),(2,.5),(4,.5),(7,1),(9,1), (8,1),(6,1),(4,1),(None,1), (5,.75),(4,.25),(3,1),(5,1),(7,1), (4,.75),(3,.25),(2,1),(4,1),(None,1), (3,.5),(2,.5),(1,.5),(3,.5),(6,1),(4,1), (0,2),(None,2)]
    mel(s,1,ION,46,M,0,60,.7); mel(s,1,ION,46,M,32,58,.7); mel(s,2,ION,70,M,32,46,.7); s.save('buerger',.5,.4)
def oma():      # Omas Heldentat: Streicher treiben, Hoerner, Chor. d-Moll nach D-Dur, 140
    s=Song(140); s.inst(0,STR,72,64,80); s.inst(1,HORN,90,46,90); s.inst(2,TRP,74,80,80); s.inst(3,TIM,92,64,80); s.inst(4,AAH,66,64,110); s.inst(5,CLO,82,54,70); s.inst(6,TAI,94,64,70); C=[0,5,2,6,0,5,3,4]; N=24
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(5,T+q*.5,deg(AEO,38,g),.45,58+(12 if q%4==0 else 0)) for q in range(8)]; [s.n(0,T+q*.5,deg(AEO,62,g+(0,2,4,2)[q%4]),.45,46+min(b,12)) for q in range(8)]; s.n(3,T,deg(AEO,38,g),1,60); [s.n(6,T+q,38,.6,v) for q,v in ((0,64),(1.5,44),(2.5,48),(3,40))]; (b>7) and [s.n(4,T,p,3.98,44) for p in ch(AEO,62,g)]
    M=[(0,2),(2,1),(4,1), (5,3),(4,1), (6,2),(4,1),(2,1), (6,3),(None,1), (7,2),(9,1),(8,1), (7,2),(5,2), (3,1),(5,1),(7,1),(8,1), (8,2),(6,2)]; mel(s,1,AEO,50,M,0,64,1.); mel(s,1,AEO,62,M,32,66,1.); mel(s,2,AEO,62,M,32,58,.95); mel(s,1,AEO,62,M,64,68,1.); mel(s,2,AEO,74,M,64,58,.95); s.save('oma',.65,.55)
def schleich():      # nachts um drei: Kontrabass, Zupfgeigen, Bassklarinette, Triangel. c-Moll, 104
    s=Song(104); s.inst(0,BASS,94,64,30); s.inst(1,PIZ,84,46,46); s.inst(2,KLA,72,78,60); s.inst(3,VIB,58,84,70); s.inst(9,0,70,64,46); N=28; off=[0,0,3,3,0,0,4,0]
    for b in range(N): g=off[b%8]; T=b*4; [s.n(0,tj(T+q),deg(DOR,36,g+k),.4,hu(66)) for q,k in ((0,0),(1,4),(2,6),(3,4))]; [s.n(1,tj(T+q),p,.25,hu(46)) for q in (.5,2.5) for p in ch(DOR,60,g,(0,2,6))]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,42,24),(1,42,30),(1.66,42,18),(2,42,24),(3,42,30),(3.66,81 if b%4==3 else 42,26))]
    A=[(None,.66),(0,.34),(2,.66),(3,.34),(4,1),(None,1), (6,.66),(4,.34),(3,1),(None,2), (None,.66),(3,.34),(5,.66),(6,.34),(7,1),(None,1), (6,.66),(5,.34),(3,1),(None,2), (None,.66),(0,.34),(2,.66),(3,.34),(4,1),(6,1), (7,.66),(6,.34),(4,1),(None,2), (8,.66),(7,.34),(6,.66),(4,.34),(3,.66),(2,.34),(1,1), (0,1),(None,3)]
    for i in range(1,4): mel(s,2,DOR,48,A,i*32-16,62,.7); (i>1) and mel(s,3,DOR,72,A,i*32-16,40,.8)
    s.save('schleich',.55,.5)
def museum():      # sehr wichtig: Streicher im Schreitschritt. G-Dur, 76
    s=Song(76); s.inst(0,STR,70,50,90); s.inst(1,CLO,76,70,80); s.inst(2,OBO,66,80,80); s.inst(3,HARP,56,40,80); C=[0,4,5,3,0,3,4,0]; N=16
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(1,T+q,deg(ION,43,g+k),.95,54) for q,k in ((0,0),(1,-1),(2,-2),(3,-3 if b%2 else 0))]; [s.n(0,T+q,p,1.9,44) for q in (0,2) for p in ch(ION,55,g)]; [s.n(3,tj(T+q*.5),deg(ION,67,g+(0,2,4,7)[q%4]),.5,34) for q in range(8)]
    M=[(4,1.5),(3,.5),(2,1),(4,1), (3,1),(1,1),(4,2), (5,1.5),(4,.5),(2,1),(5,1), (3,1),(4,.5),(3,.5),(2,2), (4,1.5),(5,.5),(7,1),(4,1), (5,1),(3,1),(5,2), (4,.5),(3,.5),(2,.5),(1,.5),(4,1),(-1,1), (0,3),(None,1)]; mel(s,2,ION,67,M,0,54,.95); mel(s,2,ION,67,M,32,54,.95); s.save('museum',.8,.7)
def bus():      # und dann kommen die Busse: dicker Marsch, der immer voller wird. 132
    s=Song(132); s.inst(0,TUB,88,64,40); s.inst(1,AKK,70,46,40); s.inst(2,POS,74,80,46); s.inst(3,PIZ,76,80,40); s.inst(9,0,80,64,40); C=[0,0,3,4]; N=16
    for b in range(N): g=tief(C[b%4]); T=b*4; s.n(0,T,deg(ION,43,g)-(12 if deg(ION,43,g)>47 else 0),.8,66); s.n(0,T+2,deg(ION,43,g+4)-12,.7,54); [s.n(1,tj(T+q),p,.3,hu(46)) for q in (1,3) for p in ch(ION,60,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,48),(1,38,34),(2,36,42),(3,38,36))]
    mel(s,2,ION,55,[(0,.5),(0,.5),(4,1),(2,1),(0,1), (4,1.5),(5,.5),(4,2), (5,.5),(5,.5),(7,1),(5,1),(3,1), (4,3),(None,1)]*3,16,60,.8); s.save('bus',.5,.4)
# ------------------------------------------------ Zug, Plan, Basteln
def zug():      # Zugrhythmus: Besen, Gitarre, Klarinette. G-Dur, 176
    s=Song(176); s.inst(0,GIT,76,46,40); s.inst(1,CB,82,64,40); s.inst(2,KLA,72,78,60); s.inst(3,AKK,50,84,60); s.inst(9,0,78,64,40); C=[0,0,3,3,4,4,0,0]; N=24
    for b in range(N): g=tief(C[b%8]); T=b*4; s.n(1,T,deg(ION,31,g)+(12 if deg(ION,31,g)<28 else 0),.9,62); s.n(1,T+2,deg(ION,31,g+4),.9,52); [s.n(0,tj(T+q),p,.4,hu(46)) for q in (1,3) for p in ch(ION,55,g)]; [s.n(9,T+q*.5,38,.1,(42,16,30,18)[q%4]) for q in range(8)]; [s.n(3,T,p,3.9,28) for p in ch(ION,67,g,(0,2))]
    A=[(2,1.5),(3,.5),(4,2), (2,1),(1,1),(0,2), (3,1.5),(4,.5),(5,2), (7,1),(5,1),(4,2), (4,1.5),(5,.5),(6,1),(4,1), (3,1),(1,1),(4,2), (2,1),(1,1),(0,1),(1,1), (0,3),(None,1)]; mel(s,2,ION,67,A,0,58,.85); mel(s,2,ION,67,A,32,58,.85); mel(s,2,ION,79,A,64,46,.85); s.save('zug',.5,.4)
def plan():      # zwei Verschwoerer: leise, warm, mit Augenzwinkern. a-Moll/C-Dur, 92
    s=Song(92); s.inst(0,PIZ,84,46,50); s.inst(1,CLO,74,58,80); s.inst(2,KLA,66,78,70); s.inst(3,VIB,54,84,80); s.inst(4,SLO,40,64,100); N=20; C=[0,0,5,5,3,3,4,4]
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(0,tj(T+q),deg(AEO,57,g+k),.35,hu(46)) for q,k in ((0,0),(1,2),(1.5,4),(2.5,2),(3,4))]; s.n(1,T,deg(AEO,45,g)-(12 if deg(AEO,45,g)>50 else 0),2.6,52); (b>7) and [s.n(4,T,p,3.95,30) for p in ch(AEO,57,g)]
    A=[(None,1),(4,.5),(5,.5),(4,1),(2,1), (3,1.5),(2,.5),(0,2), (None,1),(5,.5),(7,.5),(5,1),(4,1), (2,3),(None,1), (None,1),(3,.5),(5,.5),(7,1),(9,1), (8,1.5),(7,.5),(5,2), (4,1),(6,1),(4,1),(2,1), (1,1),(-1,1),(1,2)]; mel(s,2,AEO,69,A,0,52,.9); mel(s,2,AEO,69,A,32,52,.9); mel(s,3,AEO,81,A,32,34,.9); s.save('plan',.65,.55)
def bau():      # Basteln: Xylofon, Uhrwerk, Holzblock. C-Dur, 144
    s=Song(144); s.inst(0,XYL,80,46,40); s.inst(1,PIZ,78,80,40); s.inst(2,FAG,74,64,46); s.inst(3,CEL,60,84,60); s.inst(9,0,84,64,40); N=24; C=[0,4,5,3,0,3,4,0]
    for b in range(N): g=tief(C[b%8]); T=b*4; [s.n(1,tj(T+q),deg(ION,60,g+k),.3,hu(46)) for q,k in ((0,0),(.5,2),(1,4),(1.5,2),(2,7),(2.5,4),(3,2),(3.5,4))]; s.n(2,T,deg(ION,36,g)+(12 if deg(ION,36,g)<34 else 0),.5,60); s.n(2,T+2,deg(ION,36,g+4),.5,50); [s.n(9,T+q,k,.1,v) for q,k,v in ((0,76,40),(.5,77,22),(1,76,28),(1.5,77,22),(2,76,36),(2.5,77,22),(3,76,28),(3.5,75,34))]
    A=[(4,.5),(5,.5),(4,.5),(2,.5),(4,1),(7,1), (6,.5),(5,.5),(4,1),(1,1),(None,1), (5,.5),(4,.5),(5,.5),(7,.5),(9,1),(7,1), (5,.5),(4,.5),(3,1),(None,2), (4,.5),(5,.5),(4,.5),(2,.5),(4,1),(9,1), (7,.5),(5,.5),(3,1),(5,1),(None,1), (6,.5),(5,.5),(4,.5),(3,.5),(2,.5),(1,.5),(-1,1), (0,1),(None,3)]; mel(s,0,ION,72,A,32,56,.5); mel(s,0,ION,72,A,64,58,.5); mel(s,3,ION,84,A,64,40,.6); s.save('bau',.5,.4)
# ------------------------------------------------ Laden, Brief, Film, Sonar, Nachrichten
def laden():      # kitschiger Andenkenladen: Akkordeon-Polka. A-Dur, 208
    s=Song(208); s.inst(0,AKK,84,50,40); s.inst(1,TUB,80,64,36); s.inst(2,BAN,66,82,36); s.inst(3,GLK,46,40,50); s.inst(9,0,80,64,40); C=[0,0,4,4,4,4,0,0,0,0,3,3,4,4,0,0]; N=48
    for b in range(N): g=tief(C[b%16]); T=b*4; s.n(1,T,deg(ION,45,g)-(12 if deg(ION,45,g)>49 else 0),1.,62); s.n(1,T+2,deg(ION,45,g+4)-12,.9,54); [s.n(2,tj(T+q),p,.4,hu(44)) for q in (1,3) for p in ch(ION,57,g)]; [s.n(9,T+q,k,.2,v) for q,k,v in ((0,36,46),(1,42,34),(2,36,40),(3,42,34),(3.5,54,20))]
    A=[(2,1),(3,1),(4,1),(5,1), (4,2),(2,2), (3,1),(4,1),(5,1),(6,1), (4,4), (6,1),(5,1),(4,1),(3,1), (5,2),(3,2), (4,1),(3,1),(2,1),(1,1), (0,3),(None,1), (2,1),(3,1),(4,1),(5,1), (7,2),(4,2), (5,1),(7,1),(9,1),(7,1), (5,4), (8,1),(7,1),(6,1),(5,1), (4,1),(3,1),(1,1),(3,1), (2,1),(4,1),(1,1),(4,1), (0,3),(None,1)]
    for i in range(3): mel(s,0,ION,69,A,i*64,58,.8); mel(s,0,ION,69,[(k-2 if k is not None else None,d) for k,d in A],i*64,42,.8); (i>0) and mel(s,3,ION,81,A,i*64,34,.6)
    s.save('laden',.5,.4)
def brief():      # der Polizeichef schreibt: Trommel und Querfloeten. G-Dur, 108
    s=Song(108); s.inst(0,PIC,74,50,56); s.inst(1,FLO,70,76,56); s.inst(2,TUB,60,64,40); s.inst(9,0,86,64,46); N=16; C=[0,3,4,0]
    for b in range(N): g=tief(C[b%4]); T=b*4; s.n(2,T,deg(ION,43,g)-(12 if deg(ION,43,g)>47 else 0),.8,54); s.n(2,T+2,deg(ION,43,g+4)-12,.7,46); [s.n(9,T+q,38,.1,v) for q,v in ((0,54),(.5,26),(.75,30),(1,42),(1.5,28),(2,50),(2.25,26),(2.5,30),(2.75,30),(3,44),(3.5,32))]
    A=[(4,.75),(5,.25),(4,.5),(2,.5),(0,1),(2,1), (3,.75),(4,.25),(5,1),(3,1),(None,1), (4,.5),(3,.5),(2,.5),(1,.5),(6,1),(4,1), (7,2),(4,1),(None,1)]; [mel(s,0,ION,79,A,i*16,54,.8) for i in (1,3)]; [mel(s,1,ION,67,A,i*16,58,.8) for i in (0,1,2,3)]; s.save('brief',.5,.4)
def film():      # grosses Kino 1969: Streicherwelle, Becken, Blech. E-Dur, 92
    s=Song(92); s.inst(0,STR,84,60,90); s.inst(1,HORN,78,44,90); s.inst(2,HARP,80,84,90); s.inst(3,TRP,66,76,80); s.inst(4,TIM,84,64,80); s.inst(9,0,76,64,80); C=[0,5,3,4]; N=12
    for b in range(N): g=tief(C[b%4]); T=b*4; [s.n(0,T,p,3.96,48) for p in ch(ION,52,g)]; [s.n(2,T+q*.25,deg(ION,52,g+q),1,42) for q in range(8)]; s.n(4,T,deg(ION,40,g),1,56); (b%4==0) and s.n(9,T,49,3,50)
    M=[(4,3),(5,.5),(6,.5), (7,3),(4,1), (5,2),(4,1),(3,1), (4,4), (4,3),(5,.5),(6,.5), (9,3),(7,1), (8,1),(7,1),(5,1),(8,1), (7,4)]; mel(s,0,ION,76,M,0,66,1.); mel(s,1,ION,52,M,0,56,1.); mel(s,3,ION,64,M,16,50,.95); s.save('film',.8,.7)
def sonar():      # 1987: Synthesizer-Bass, Ping, Spannung. e-Moll, 104
    s=Song(104); s.inst(0,SYB,88,64,20); s.inst(1,CLAV,40,80,60); s.inst(2,TREM,48,64,90); s.inst(3,VIB,66,40,110); s.inst(9,0,78,64,30); N=28
    for b in range(N): g=(0,0,5,6)[b//2%4]; g=tief(g); T=b*4; [s.n(0,T+q*.5,deg(AEO,28,g)+(12 if q%4==2 else 0),.4,58+(8 if q%4==0 else 0)) for q in range(8)]; (b>3) and [s.n(2,T,p,3.98,30+min(b,16)) for p in ch(AEO,64,g)]; [s.n(9,T+q,k,.1,v) for q,k,v in ((0,36,52),(1,42,24),(1.5,42,20),(2,38,36),(3,42,24),(3.5,42,22))]; (b>7) and [s.n(1,T+q*.5,deg(AEO,76,g+(0,2,4,2)[q%4]),.2,30) for q in range(8)]
    s.save('sonar',.6,.5)
def news():      # Fernsehnachrichten 1994: treibende Streicher, Blech-Signal. 124
    s=Song(124); s.inst(0,STR,70,60,50); s.inst(1,BR,78,64,50); s.inst(2,TIM,80,64,60); s.inst(3,XYL,60,84,40); s.inst(9,0,70,64,40); C=[0,0,5,4]; N=16
    for b in range(N): g=tief(C[b%4]); T=b*4; [s.n(0,T+q*.5,deg(AEO,57,g+(0,2,4,2)[q%4]),.4,48) for q in range(8)]; [s.n(3,T+q*.25,deg(AEO,81,g),.1,(34,20,26,20)[q%4]) for q in range(16)]; s.n(2,T,deg(AEO,33,g)+12*(deg(AEO,33,g)<36),1,54); [s.n(9,T+q,42,.1,26) for q in (0,1,2,3)]; (b%4==0) and [s.n(1,T+q,p,.4 if q<1 else 1.6,60) for q in (0,.5,1) for p in ch(AEO,57,g)]
    s.save('news',.45,.4)
def leerl():      # Abend, niemand mehr am See: Gitarre und Liegeton. D-Dur, 72
    s=Song(72); s.inst(0,GIT,84,54,90); s.inst(1,SLO,42,64,120); s.inst(2,WHI,52,80,110); N=16; C=[0,5,3,4]
    for b in range(N): g=tief(C[b%4]); T=b*4; [s.n(0,tj(T+q),deg(ION,50,g+k),2,hu(42)) for q,k in ((0,0),(.5,4),(1,7),(1.5,9),(2.5,7),(3,4))]; [s.n(1,T,p,3.98,28) for p in ch(ION,50,g)]
    mel(s,2,ION,74,[(4,2),(2,2), (1,1),(0,1),(-2,2), (0,2),(1,2), (1,4)],32,38,1.); s.save('leerl',.82,.75)
def tusch():      # Schluss: noch ein Ei!  Schneller Tanz und Schlussakkord
    _jig('tusch',340,24,62,GEI,WHI)
# ------------------------------------------------ kurze Einwuerfe
def x_titel():      # Titelkarte: Harfenlauf, Blechfloete, Schlussakkord mit Trommel
    s=Song(150); s.inst(0,HARP,92,54,80); s.inst(1,WHI,84,72,80); s.inst(2,STR,78,64,80); s.inst(3,TIM,92,64,70); s.inst(4,HORN,78,46,80); s.inst(9,0,80,64,60)
    [s.n(0,i*.25,deg(ION,50,i),1.6,50+i*3) for i in range(12)]; mel(s,1,ION,74,[(-3,.5),(0,.5),(1,.5),(2,1),(4,.5)],0,72,.95); [s.n(3,2+i*.25,38,.25,40+i*8) for i in range(4)]
    [s.n(2,3,p,2.4,72) for p in (50,57,62,66,69,74)]; [s.n(4,3,p,2.2,64) for p in (50,57,62)]; s.n(1,3,86,2.2,66); s.n(3,3,38,1.5,88); s.n(9,3,49,2,54); s.save('x_titel',.7,.6)
def x_fail(): s=Song(112); s.inst(0,57,104,64,60); s.inst(1,TUB,80,64,50); [(s.n(0,t,p,d,86),s.n(1,t,p-24,d,64)) for t,p,d in ((0,58,.7),(.8,57,.7),(1.6,56,.7),(2.4,55,2.2))]; s.save('x_fail',.6,.5)
def x_schock(): s=Song(60); s.inst(0,STR,90,64,90); s.inst(1,TIM,96,64,80); s.inst(2,TREM,70,64,100); [s.n(0,0,p,.35,96) for p in (74,75,80,81,86,87)]; s.n(1,0,38,2,96); [s.n(2,.3,p,4,44) for p in (62,63,69)]; s.save('x_schock',.85,.8)
def x_zeitung():      # Zeitung dreht sich ins Bild
    s=Song(140); s.inst(0,TRP,92,54,60); s.inst(1,POS,84,76,60); s.inst(2,TIM,92,64,60); s.inst(9,0,84,64,50); [s.n(9,i*.125,38,.1,40+i*5) for i in range(8)]
    for t,ps,d in ((1,(60,63,67),.3),(1.5,(60,63,67),.3),(2,(62,66,69,74),1.6)): [s.n(0,t,p,d,84) for p in ps]; [s.n(1,t,p-12,d,70) for p in ps]
    s.n(2,2,38,1.5,90); s.n(9,2,49,1.5,60); s.save('x_zeitung',.55,.45)
def x_chor(): s=Song(80); s.inst(0,AAH,108,64,120); s.inst(1,HARP,84,70,100); s.inst(2,GLK,60,50,90); [s.n(0,0,p,3.6,84) for p in (62,66,69,74,78)]; [s.n(1,i*.09,p,2,60) for i,p in enumerate((62,66,69,74,78,81,86,90))]; [s.n(2,.8+i*.12,p,1.5,50) for i,p in enumerate((86,90,93,98))]; s.save('x_chor',.85,.8)
def x_ping(): s=Song(60); s.inst(0,VIB,110,64,120); s.inst(1,CEL,84,64,120); s.n(0,0,88,2,84); s.n(1,0,88,2,60); s.save('x_ping',.9,.9)
def x_hupf(): s=Song(150); s.inst(0,XYL,96,64,40); s.inst(1,PIZ,90,64,40); [(s.n(0,i*.25,p,.2,70),s.n(1,i*.25,p-12,.2,70)) for i,p in enumerate((74,78,81,86,81,86))]; s.save('x_hupf',.5,.4)
def x_kuh():      # die Kuh faellt die Treppe hinunter: Posaune rutscht, Pauken poltern
    s=Song(150); s.inst(0,POS,100,64,40); s.inst(1,TUB,96,64,40); s.inst(9,0,96,64,40); [s.n(0,i*.22,58-i*1,.24,80) for i in range(12)]; [s.n(9,i*.36,(47,45,43,41,36)[min(4,i//2)],.2,70+i*3) for i in range(9)]; s.n(1,3.2,31,1.2,96); s.n(9,3.2,36,.5,100); s.n(9,3.2,49,1.2,60); s.save('x_kuh',.5,.4)
def x_held(): s=Song(108); s.inst(0,TRP,104,50,70); s.inst(1,POS,84,78,70); s.inst(2,TIM,96,64,70); s.inst(3,BR,80,64,70); [(s.n(0,t,p,d*.95,88),s.n(1,t,p-12,d*.95,70)) for t,p,d in ((0,67,.33),(.33,67,.33),(.66,67,.34),(1,72,1.),(2,76,.5),(2.5,72,.5),(3,79,2))]; [s.n(3,3,p,2,74) for p in (60,64,67)]; s.n(2,1,48,.8,84); s.n(2,3,48,1.5,90); s.save('x_held',.7,.6)
if __name__=='__main__':
    G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and v.__code__.co_argcount==0 and k in re.findall(r'^def (\w+)\(\):',open(os.path.abspath(__file__)).read(),re.M)}
    for k in (sys.argv[1:] or G_): G_[k]()
