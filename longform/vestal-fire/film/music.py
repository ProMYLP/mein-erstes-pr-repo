# Eigene Musik fuer den Rom-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
import sys,os,struct,subprocess,random,json,re
D=os.path.dirname(os.path.abspath(__file__))+'/mus/'; TPB=480
def vlq(n):
    b=[n&127]; n>>=7
    while n: b.insert(0,(n&127)|128); n>>=7
    return bytes(b)
class Song:
    def __init__(s,bpm): s.bpm=bpm; s.tr={}; s.pr={}; s.cc={}
    def inst(s,ch,prog,vol=90,pan=64,rev=60): s.pr[ch]=(prog,vol,pan,rev)
    def n(s,ch,t,p,d,v=70): s.tr.setdefault(ch,[]).append((t,p,d,v))       # Zeit/Dauer in Schlaegen
    def sw(s,ch,t0,t1,a,b,k=12):       # Lautstaerke-Verlauf (Expression)
        for i in range(k+1): s.cc.setdefault(ch,[]).append((t0+(t1-t0)*i/k,int(a+(b-a)*i/k)))
    def save(s,name,room=.62,lev=.55):
        tk=[b'\x00\xff\x51\x03'+struct.pack('>I',int(6e7/s.bpm))[1:]+b'\x00\xff\x2f\x00']
        for ch,ns in s.tr.items():
            pr,vol,pan,rev=s.pr[ch]; e=[(0,0,bytes([0xC0|ch,pr])),(0,0,bytes([0xB0|ch,7,vol])),(0,0,bytes([0xB0|ch,10,pan])),(0,0,bytes([0xB0|ch,91,rev]))]
            if ch==9: e=[(0,0,bytes([0xB9,7,vol])),(0,0,bytes([0xB9,91,rev]))]
            for t,v in s.cc.get(ch,[]): e.append((max(0,int(t*TPB)),0,bytes([0xB0|ch,11,max(0,min(127,v))])))
            for t,p,d,v in ns: a=max(0,int(t*TPB)); b=max(a+30,int((t+d)*TPB)); e+=[(a,2,bytes([0x90|ch,p,max(1,min(127,int(v)))])),(b,1,bytes([0x80|ch,p,0]))]
            e.sort(key=lambda x:(x[0],x[1])); o=b''; last=0
            for a,_,m in e: o+=vlq(a-last)+m; last=a
            tk.append(o+b'\x00\xff\x2f\x00')
        with open(D+name+'.mid','wb') as f:
            f.write(b'MThd'+struct.pack('>IHHH',6,1,len(tk),TPB)); [f.write(b'MTrk'+struct.pack('>I',len(t))+t) for t in tk]
        subprocess.run(['fluidsynth','-ni','-g','0.6','-r','48000','-o','synth.reverb.active=1','-o',f'synth.reverb.room-size={room}','-o',f'synth.reverb.level={lev}','-F',D+name+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',D+name+'.mid'],check=True,capture_output=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',D+name+'.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; lu=float(re.search(r'I:\s+(-?[\d.]+)',r)[1]); J=D+'lu.json'; L=json.load(open(J)) if os.path.exists(J) else {}; L[name]=lu; json.dump(L,open(J,'w')); print(name,lu,'LUFS',s.bpm,'bpm',flush=True)
MIN=[0,3,5,7,10]; MAJ=[0,2,4,7,9]; ION=[0,2,4,5,7,9,11]; AEO=[0,2,3,5,7,8,10]
deg=lambda sc,root,k: root+12*(k//len(sc))+sc[k%len(sc)]
R=random.Random(20000); hu=lambda v,q=6: v+R.uniform(-q,q); tj=lambda t,q=.012: t+R.uniform(-q,q)
KAL,PFL,OCA,SHA,MAR,HARP,CEL,BAS,STR,TREM,PIZ,CHO,OOH,HORN,PNO,GIT,TAI,TOM,BASS=108,75,79,77,12,46,42,43,48,44,45,52,53,60,0,24,116,117,32
def mel(s,ch,sc,root,notes,t0,v=66,leg=.95):               # notes=[(Stufe|None,Dauer)]
    t=t0
    for k,d in notes:
        if k is not None: s.n(ch,tj(t,.008),deg(sc,root,k),d*leg,hu(v))
        t+=d
    return t
def arp(s,ch,sc,root,off,bars,pat,t0=0,v=62,bpb=4,d=1.5):  # Muster (Schlag, Stufe) auf Grundstufen je Takt
    for b in range(bars):
        for q,i in pat: s.n(ch,tj(t0+b*bpb+q),deg(sc,root,off[b%len(off)]+i),d,hu(v+(7 if q==0 else 0)))
def drum(s,bars,pat,bpb=4,t0=0,ch=9):
    for b in range(bars):
        for q,k,v in pat: s.n(ch,tj(t0+b*bpb+q,.006),k,.2,hu(v,5))
# Rahmentrommel und Rasseln (GM-Schlagzeug): 41/43/45 Toms, 64/63 Conga, 70 Maracas, 82 Shaker, 75 Claves, 76/77 Holz, 39 Klatschen
SH=[(q*.5,70,(34 if q%2==0 else 22)) for q in range(8)]
GR=[(0,41,62),(1.5,45,34),(2,64,40),(2.5,41,42),(3,45,30),(3.5,64,26)]
DOR=[0,2,3,5,7,9,10]; PHR=[0,1,3,5,7,8,10]; MIX=[0,2,4,5,7,9,10]
FAG,OBO,KLA,FLO,BLO,TIM,VIO,CB,BR,TRP,POS,TUB,AAH,GLO,XYL,SLO=70,68,71,73,74,47,40,43,61,56,57,58,52,14,13,49
def ch(sc,root,g,k=(0,2,4)): return [deg(sc,root,g+i) for i in k]
def oom(s,bs,ac,sc,rb,ra,off,bars,bpb=4,vb=66,va=46,t0=0,fifth=4):      # Humtata: Bass auf 1 und 3, Akkord auf 2 und 4
    for b in range(bars):
        g=off[b%len(off)]; T=t0+b*bpb
        for q in range(bpb):
            if q%2==0: s.n(bs,tj(T+q),deg(sc,rb,g+(fifth if q%4==2 else 0)),.8,hu(vb-(8 if q%4==2 else 0)))
            else: [s.n(ac,tj(T+q,.008),p,.4,hu(va)) for p in ch(sc,ra,g)]
# Hauptthema "Rom": frech, stolzierend. d-dorisch
RA=[(0,.5),(2,.5),(4,1),(4,.5),(5,.5),(4,1), (3,.5),(2,.5),(1,.5),(2,.5),(0,2), (0,.5),(2,.5),(4,1),(6,.5),(5,.5),(4,1), (3,.5),(4,.5),(3,.5),(2,.5),(1,1.5),(None,.5),
    (0,.5),(2,.5),(4,1),(4,.5),(5,.5),(4,1), (7,1),(6,.5),(5,.5),(4,2), (3,.5),(4,.5),(3,.5),(2,.5),(1,.5),(2,.5),(1,.5),(-1,.5), (0,3),(None,1)]
RB=[(4,1.5),(5,.5),(4,1),(2,1), (3,1.5),(4,.5),(3,1),(1,1), (2,1),(3,.5),(2,.5),(1,1),(0,1), (1,3),(None,1), (4,1.5),(5,.5),(6,1),(7,1), (8,1),(7,.5),(6,.5),(5,1),(4,1), (3,.5),(4,.5),(5,.5),(3,.5),(2,1),(1,1), (0,3),(None,1)]
OA=[0,0,0,4,0,3,-1,0]; OB=[0,-1,0,4,0,3,-1,0]
def rom():
    s=Song(108); s.inst(0,HARP,78,46,60); s.inst(1,FAG,78,74,50); s.inst(2,PIZ,86,60,40); s.inst(3,OBO,56,84,70); s.inst(4,KLA,60,40,60); s.inst(5,TUB,58,64,40); s.inst(9,0,78,64,46)
    F=[None,RA,RB,None,RA,RB,RA,None,RB,RA]
    for i,m in enumerate(F):
        o=OB if m is RB else OA; t=i*32; oom(s,2,0,DOR,38,62,o,8,t0=t,vb=68,va=44)
        if m: mel(s,(1,4,3)[i%3],DOR,(50,62,62)[i%3],m,t,(66,56,52)[i%3],.8)
        else: [s.n(0,tj(t+b*4+q),deg(DOR,62,o[b]+k),1.2,hu(50)) for b in range(8) for q,k in ((0,0),(.5,2),(1,4),(1.5,2),(2.5,4),(3,2))]
        if i in (5,6,9): [s.n(5,t+b*4,deg(DOR,38,o[b]),.6,58) for b in range(8)]
    N=len(F)*8; drum(s,N,[(0,41,58),(1,54,30),(1.5,45,30),(2,41,40),(2.5,54,24),(3,54,34)]); drum(s,N//2,[(7,45,36),(7.5,45,42)],8); s.save('rom')
def aufgabe():      # seltsame Pflichten: huepfend, neugierig. a-Moll, 124
    s=Song(124); s.inst(0,MAR,80,46,46); s.inst(1,PIZ,78,78,40); s.inst(2,FAG,70,58,40); s.inst(3,KLA,64,70,60); s.inst(4,XYL,44,84,50); s.inst(9,0,76,64,40); off=[0,0,-1,-1,1,1,0,0]; N=72
    arp(s,0,MIN,57,off,N,[(0,0),(.5,2),(1.5,3),(2,0),(2.5,4),(3.5,3)],v=56,d=.4); arp(s,1,MIN,45,off,N,[(0,0),(2,2),(3,3)],v=62,d=.4)
    M=[(5,.5),(None,.5),(4,.5),(3,.5),(4,1),(2,1),(None,.5),(2,.5),(3,.5),(4,.5),(3,1),(0,1),(5,.5),(None,.5),(6,.5),(5,.5),(7,1),(5,1),(4,.5),(3,.5),(2,.5),(3,.5),(0,2)]
    M2=[(0,.5),(2,.5),(3,1),(None,.5),(3,.5),(2,.5),(0,.5),(2,2),(None,2),(3,.5),(4,.5),(5,1),(None,.5),(5,.5),(4,.5),(3,.5),(4,2),(None,2)]
    for i,m in enumerate([None,M,None,M2,M,None,M2,M,None,M,M2,None,M,M2,M,None,M,M2]):
        if m: mel(s,3 if i%4!=2 else 2,MIN,69 if i%4!=2 else 45,m,i*16,56,.55); (i%5==4) and mel(s,4,MIN,81,m,i*16,34,.4)
    drum(s,N,[(0,76,42),(1,77,26),(1.5,76,28),(2,77,38),(3,76,28),(3.5,77,22)]); drum(s,N,[(0,41,50),(2.5,41,34)]); s.save('aufgabe')
def pomp():         # Triumph mit Augenzwinkern: Blech und Pauken. g-mixolydisch, 104
    s=Song(104); s.inst(0,TRP,70,44,70); s.inst(1,POS,66,84,70); s.inst(2,TUB,78,64,50); s.inst(3,TIM,88,64,60); s.inst(4,BR,46,64,70); s.inst(9,0,72,64,50); off=[0,0,3,0,-1,3,4,0]; N=24
    P=[(0,.75),(0,.25),(0,1),(4,2), (2,.75),(1,.25),(0,1),(2,1),(None,1), (3,.75),(3,.25),(3,1),(5,2), (4,.5),(3,.5),(2,.5),(1,.5),(2,2), (6,1),(5,.5),(4,.5),(3,1),(1,1), (5,1.5),(4,.5),(3,2), (4,.5),(4,.5),(5,.5),(4,.5),(3,.5),(2,.5),(1,1), (0,3),(None,1)]
    for b in range(N): g=off[b%8]; s.n(2,b*4,deg(MIX,31,g),.7,72); s.n(2,b*4+2,deg(MIX,31,g+4),.7,60); s.n(3,b*4,43 if g in (0,3) else 38,.8,66); s.n(3,b*4+3.5,38,.3,44); [s.n(4,b*4+q,p,.4,40) for q in (1,3) for p in ch(MIX,55,g)]
    for i in range(3): mel(s,0,MIX,67,P,i*32,60,.85); i and mel(s,1,MIX,55,P,i*32,52,.85)
    drum(s,N,[(0,41,56),(1,38,28),(1.5,38,24),(2,41,46),(3,38,34),(3.25,38,22),(3.5,38,26),(3.75,38,30)]); s.save('pomp')
def nacht():        # Feuer aus: fast nichts, Herzschlag, hohe Zitterstreicher. d-phrygisch, 66
    s=Song(66); s.inst(0,TREM,50,64,100); s.inst(1,CEL,74,58,90); s.inst(2,TAI,86,64,80); s.inst(3,HARP,64,80,110); s.inst(4,CB,70,64,70); N=36
    for b in range(N): s.n(2,b*4,38,1,60); s.n(2,b*4+.45,38,1,40); s.n(2,b*4+2,38,1,46); s.n(2,b*4+2.45,38,1,30)
    for b in range(0,N,2): s.n(4,b*4,26+12,7.9,54); s.n(1,b*4,(50,51,50,48)[b//2%4],7.9,46); s.n(0,b*4,(74,75,74,77)[b//2%4],7.9,34); s.n(0,b*4,(69,70,69,72)[b//2%4],7.9,28)
    for b in range(1,N,4): mel(s,3,PHR,62,[(7,1.5),(8,.5),(7,1),(4,2),(5,1),(4,2)],b*4,44,1.4)
    s.save('nacht',.8,.75)
# Wiegenlied "Ich wache": das Herz des Films. Dreivierteltakt, F-Dur
W1=[(2,1.5),(3,.5),(4,1),(2,2),(0,1),(1,1.5),(2,.5),(3,1),(1,3),(2,1.5),(3,.5),(4,1),(5,2),(4,1),(3,1),(2,1),(1,1),(0,3)]
W2=[(4,1),(7,1),(6,1),(5,2),(4,1),(3,1),(5,1),(4,1),(2,3),(3,1),(4,1),(5,1),(4,2),(2,1),(1,1),(2,1),(1,1),(0,3)]
C1=[0,5,1,4,0,3,4,0]; C2=[0,3,1,5,3,0,4,0]
def lied(name,bpm,form,sc=ION,root=65,voll=0,intro=1):
    s=Song(bpm); s.inst(0,HARP,84,48,100); s.inst(1,CEL,84,60,100); s.inst(2,SLO,52+10*voll,64,110); s.inst(3,FLO,58,80,100); s.inst(4,HORN,56,40,100); s.inst(5,AAH,44,70,120); s.inst(6,TIM,64,64,90); s.inst(7,VIO,54,86,100)
    t=0
    def beg(C,t,st):
        for b in range(8):
            g=C[b]; T=t+b*3; lo=g if g<4 else g-7
            for q,k in ((0,0),(.5,4),(1,7),(1.5,9),(2,7),(2.5,4)): s.n(0,tj(T+q,.01),deg(sc,root-24,lo+k),1.6,hu(46+(8 if q==0 else 0),4))
            if st: [s.n(2,T,deg(sc,root-12,lo+k),2.98,hu(36+8*voll,3)) for k in (0,2,4)]; s.n(2,T,deg(sc,root-24,lo),2.98,38+8*voll)
            if voll>1: s.n(6,T,deg(sc,root-36,lo)+(12 if deg(sc,root-36,lo)<36 else 0),1,44); [s.n(5,T,deg(sc,root,lo+k),2.98,34) for k in (0,4)]
    if intro: beg(C1[4:]+C1[4:],0,0); t=12; s.tr[0]=[x for x in s.tr[0] if x[0]<12-.1]
    for i,f in enumerate(form):
        m,C=(W1,C1) if f=='a' else (W2,C2); beg(C,t,i>0 or voll)
        mel(s,1,sc,root-12,m,t,60+4*voll,1.03)
        if i%2 or voll: mel(s,3,sc,root+(12 if voll>1 else 0),m,t,40+4*voll,1.0)
        if voll: mel(s,7,sc,root,m,t,48+4*voll,1.03)
        if voll>1: mel(s,4,sc,root-12,[(k+2 if k is not None else None,d) for k,d in m],t,42,1.0)
        t+=24
    s.n(0,t,deg(sc,root-24,0),6,44); s.n(0,t+.1,deg(sc,root-12,2),6,40); s.n(0,t+.2,deg(sc,root,0),6,40); s.n(1,t,deg(sc,root-24,0),6,44); [s.n(2,t,deg(sc,root-12,k),6,34) for k in (0,2,4)]; s.save(name,.8,.75)
def wache1(): lied('wache1',74,'abab')
def wache2(): lied('wache2',74,'abab',voll=1)
def wache3(): lied('wache3',72,'ababab',voll=2)
def grab(): lied('grab',56,'abab',sc=AEO,root=62)      # dasselbe Lied in Moll
def prozess():      # Gericht: schleichend, spoettisch. e-Moll, 100
    s=Song(100); s.inst(0,PIZ,86,46,40); s.inst(1,FAG,78,70,50); s.inst(2,CB,78,64,40); s.inst(3,TIM,74,64,60); s.inst(4,KLA,62,82,60); s.inst(5,STR,34,64,80); s.inst(9,0,74,64,40); HM=[0,2,3,5,7,8,11]; off=[0,0,3,3,0,0,4,0]; N=64
    arp(s,0,HM,52,off,N,[(0,0),(.5,2),(1,4),(1.5,2),(2,3),(2.5,2),(3,1),(3.5,2)],v=54,d=.35)
    for b in range(N): g=off[b%8]; s.n(2,b*4,deg(HM,28,g),1.2,70); s.n(2,b*4+2.5,deg(HM,28,g),.8,50); (b%4==3) and [s.n(3,b*4+q,40,.4,v) for q,v in ((3,46),(3.5,54))]; (b%2==0) and [s.n(5,b*4,deg(HM,52,g+k),7.9,32) for k in (0,2,4)]
    M=[(4,1),(None,.5),(4,.5),(5,.5),(4,.5),(3,1), (2,1),(1,.5),(2,.5),(0,2), (3,1),(None,.5),(3,.5),(5,.5),(4,.5),(3,1), (4,3),(None,1)]; M2=[(7,1.5),(6,.5),(7,1),(4,1), (5,1),(4,.5),(3,.5),(4,2), (3,.5),(4,.5),(5,.5),(3,.5),(4,1),(1,1), (0,3),(None,1)]
    for i,m in enumerate([None,M,M2,None,M,M2,None,M2,M,None,M,M2,None,M,M2,M]):
        if m: mel(s,(1,4)[i%2],HM,(40,64)[i%2],m,i*16,60 if i%2==0 else 52,.8)
    drum(s,N,[(q,(76 if q%2==0 else 77),34 if q%2==0 else 24) for q in range(4)]); s.save('prozess')
def jahre():        # die Zeit vergeht: hell, leicht. G-Dur, 92
    s=Song(92); s.inst(0,GIT,78,46,70); s.inst(1,BLO,58,78,90); s.inst(2,BASS,70,64,40); s.inst(3,SLO,44,64,100); s.inst(4,HARP,54,84,90); s.inst(9,0,60,64,50); off=[0,4,5,3,0,4,3,0]; N=40; lo=lambda g: g if g<4 else g-7
    for b in range(N): g=lo(off[b%8]); [s.n(0,tj(b*4+q),deg(ION,55,g+k),1.2,hu(52+(8 if q==0 else 0))) for q,k in ((0,0),(.5,2),(1,4),(1.5,7),(2,4),(2.5,2),(3,4),(3.5,2))]; s.n(2,b*4,deg(ION,31,g)+(12 if deg(ION,31,g)<31 else 0),2.6,62); s.n(2,b*4+3,deg(ION,31,g+4),.8,46); [s.n(3,b*4,deg(ION,55,g+k),3.95,32) for k in (0,2,4)]
    M=[(4,1.5),(5,.5),(4,1),(2,1), (1,1.5),(2,.5),(1,1),(-1,1), (0,1),(2,1),(4,1),(5,1), (3,3),(None,1), (4,1.5),(5,.5),(7,1),(4,1), (6,1),(5,.5),(4,.5),(1,2), (3,1),(2,1),(1,1),(2,.5),(1,.5), (0,3),(None,1)]
    for i in (1,2,4): mel(s,1,ION,67 if i!=2 else 79,M,i*32,54,1.)
    drum(s,N,[(0,41,36),(1.5,70,20),(2,70,26),(3,70,20),(3.5,70,18)]); s.save('jahre',.7,.6)
def tausend():      # tausend Jahre: feierlich, waechst. d-Moll, 72
    s=Song(72); s.inst(0,CEL,76,54,90); s.inst(1,HORN,70,44,100); s.inst(2,SLO,58,64,110); s.inst(3,TAI,86,64,80); s.inst(4,HARP,62,82,90); s.inst(5,AAH,44,70,120); s.inst(6,TIM,70,64,80); off=[0,0,5,5,3,3,4,4]; N=32
    HM=[0,2,3,5,7,8,10]; M=[(0,1.5),(2,.5),(4,2), (5,1),(4,1),(3,1),(2,1), (3,1.5),(4,.5),(5,2), (4,3),(None,1), (7,1.5),(6,.5),(5,2), (5,1),(4,1),(3,2), (2,1),(3,1),(1,1),(-1,1), (0,3),(None,1)]
    lo=lambda g: g if g<4 else g-7
    for b in range(N): g=lo(off[b%8]); v=32+b*.5; [s.n(2,b*4,deg(AEO,50,g+k),3.98,v) for k in (0,2,4)]; s.n(0,b*4,deg(AEO,38,g),3.98,50); s.n(3,b*4,38,1,46+b*.6); (b%2) and [s.n(3,b*4+q,38,.6,v2) for q,v2 in ((2.5,34),(3,40),(3.5,48))]; [s.n(4,tj(b*4+q),deg(AEO,50,g+k),1.4,hu(44)) for q,k in ((0,0),(1,4),(2,7),(3,4))]; (b>=16) and [s.n(5,b*4,deg(AEO,62,g+k),3.98,34) for k in (0,4)]
    mel(s,1,AEO,50,M,32,54,1.); mel(s,1,AEO,62,M,64,56,1.); mel(s,0,AEO,50,M,64,50,1.); mel(s,1,AEO,62,M,96,60,1.); s.save('tausend',.8,.7)
def still():        # Rom faellt: nur tiefe Streicher und ein paar Harfentoene. d-Moll, 60
    s=Song(60); s.inst(0,SLO,60,64,110); s.inst(1,HARP,74,76,110); s.inst(2,CEL,70,54,100); N=20
    for b in range(0,N,2): g=(0,-2,-4,-3)[b//2%4]; [s.n(0,b*4,deg(AEO,50,g+k),7.95,36) for k in (0,2,4)]; s.n(2,b*4,deg(AEO,38,g),7.95,50); [s.n(1,tj(b*4+q),deg(AEO,62,g+k),3,hu(46)) for q,k in ((0,4),(2,2),(3,1),(4,2))]
    s.save('still',.8,.75)
def schluss():      # Abspann: Hauptthema, voll besetzt
    s=Song(118); s.inst(0,HARP,74,46,60); s.inst(1,FAG,76,74,50); s.inst(2,PIZ,88,60,40); s.inst(3,OBO,60,84,70); s.inst(4,TRP,48,40,70); s.inst(5,TUB,62,64,40); s.inst(9,0,84,64,46)
    for i,m in enumerate([RA,RB,RA]): o=OB if m is RB else OA; oom(s,2,0,DOR,38,62,o,8,t0=i*32,vb=70,va=48); mel(s,1,DOR,50,m,i*32,64,.8); mel(s,3,DOR,62,m,i*32,54,.8); i and mel(s,4,DOR,62,m,i*32,44,.7); [s.n(5,i*32+b*4,deg(DOR,38,o[b]),.6,60) for b in range(8)]
    drum(s,24,[(0,41,60),(1,54,36),(1,39,34),(1.5,45,34),(2,41,46),(2.5,54,28),(3,54,38),(3,39,40)]); s.save('schluss')
G_={k:v for k,v in globals().items() if k in ('rom','aufgabe','pomp','nacht','wache1','wache2','wache3','grab','prozess','jahre','tausend','still','schluss')}
for k in (sys.argv[1:] or G_): G_[k]()
