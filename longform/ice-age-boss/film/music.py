# Eigene Musik fuer den Eiszeit-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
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
# Boss-Motiv in Stufen der fuenftoenigen Leiter (Moll oder Dur)
A=[(5,.75),(5,.25),(4,.5),(3,.5),(4,1),(3,.5),(2,.5),(3,1.5),(2,.5),(0,2),(0,.5),(2,.5),(3,1),(4,.5),(3,.5),(2,1),(3,3),(None,1)]
B=[(7,1),(6,.5),(5,.5),(6,1),(5,1),(4,1.5),(5,.5),(3,2),(5,.5),(4,.5),(3,.5),(2,.5),(3,1),(2,1),(0,3),(None,1)]
C=[(None,.5),(3,.5),(4,.5),(5,.5),(7,1),(5,1),(4,.5),(5,.5),(4,.5),(3,.5),(2,2),(None,.5),(2,.5),(3,.5),(4,.5),(5,1),(3,1),(2,.5),(3,.5),(2,.5),(0,2.5)]
KP=[(0,0),(.5,3),(1,5),(1.5,3),(2,2),(2.5,3),(3,4),(3.5,3)]
def boss():        # Hauptthema: frech, neugierig. d-Moll fuenftoenig, 104
    s=Song(104); s.inst(0,KAL,92,50,60); s.inst(1,PFL,70,80,80); s.inst(2,BASS,80,64,30); s.inst(3,MAR,54,40,60); s.inst(9,0,84,64,46); N=56; off=[0,0,-1,0,0,0,1,-1]; arp(s,0,MIN,62,off,N,KP,v=60,d=1.2)
    for b in range(N): g=deg(MIN,38,off[b%8]); s.n(2,b*4,g,1.3,72); s.n(2,b*4+2.5,g,.9,56); (b%2) and s.n(2,b*4+3.5,deg(MIN,38,off[b%8]+1),.4,48)
    for i,m in enumerate([None,A,B,None,C,A,None,B,C,None,A,B,C,A]):
        if m: mel(s,1,MIN,62,m,i*16,60); (i in (2,5,8,11,13)) and mel(s,3,MIN,62,m,i*16,44)
    drum(s,N,GR); drum(s,N,SH); drum(s,N//4,[(15,76,40),(15.25,77,36),(15.5,76,44)],16); s.save('boss')
def jagd():        # Jagd: treibend, geschlichen und dann schnell. e-Moll, 132
    s=Song(132); s.inst(0,MAR,84,46,46); s.inst(1,PIZ,74,80,50); s.inst(2,BASS,82,64,24); s.inst(3,PFL,62,74,70); s.inst(4,TAI,80,64,50); s.inst(9,0,86,64,40); N=60; off=[0,0,1,0,-1,-1,0,0]
    P=[(0,0),(.5,0),(1,3),(1.5,0),(2,4),(2.5,3),(3,2),(3.5,3)]; arp(s,0,MIN,52,off,N,P,v=58,d=.45); arp(s,1,MIN,64,off,N,[(0,0),(1.5,2),(3,3)],v=54,d=.3)
    for b in range(N): g=deg(MIN,40,off[b%8]); [s.n(2,b*4+q,g,.6,v) for q,v in ((0,74),(1.5,58),(2.5,62))]; s.n(4,b*4,40,1,70); (b%2) and [s.n(4,b*4+q,43,.5,v) for q,v in ((3,50),(3.5,60))]
    for i,m in enumerate([None,C,A,None,C,B,None,A,C,B,None,C,A,B,C]):
        if m: mel(s,3,MIN,64,m,i*16,58,.8)
    drum(s,N,[(0,41,60),(.75,64,30),(1.5,64,38),(2,43,50),(3,64,40),(3.5,63,34)]); drum(s,N,SH); drum(s,N//2,[(3,75,34),(7,75,34),(7.5,75,28)],8); s.save('jagd')
def feuer():       # Nacht am Feuer: warm, langsam. a-Moll, 72
    s=Song(72); s.inst(0,KAL,86,50,90); s.inst(1,SHA,56,78,100); s.inst(2,CEL,58,64,90); s.inst(3,STR,40,64,100); s.inst(9,0,56,64,70); N=44; off=[0,0,-1,-1,1,1,0,0]; arp(s,0,MIN,57,off,N,[(0,0),(1,3),(1.5,4),(2,5),(3,3)],v=50,d=2.4)
    M=[(5,3),(4,1),(3,3),(None,1),(4,1),(3,1),(2,2),(3,3),(None,1)]; M2=[(7,2),(6,1),(5,1),(6,3),(None,1),(5,1),(4,1),(3,1),(2,1),(0,3),(None,1)]
    for i,m in enumerate([None,M,M2,None,M,None,M2,M,None,M,M2]):
        if m: mel(s,1,MIN,57,m,i*16,52,1.0)
    for b in range(0,N,2): g=off[b%8]; s.n(2,b*4,deg(MIN,33,g),7.9,46); s.n(3,b*4,deg(MIN,45,g),7.9,34); s.n(3,b*4,deg(MIN,45,g+3),7.9,30)
    drum(s,N,[(0,41,40),(.5,41,22)]); s.save('feuer',.75,.7)
def perlen():      # Mutters Kette: fast nichts. Kalimba und Cello, d-Moll, 58
    s=Song(58); s.inst(0,KAL,96,56,110); s.inst(1,CEL,66,70,100); s.inst(2,STR,34,64,110); N=18; pr=[0,5,3,4,0,5,3,0]
    for b in range(N): g=pr[b%8]; [s.n(0,tj(b*4+q),deg(AEO,62,g+k),2.6,hu(v,4)) for q,k,v in ((0,0,54),(1,2,40),(2,4,46),(3,2,36))]; s.n(1,b*4,deg(AEO,38,g),3.95,46); s.n(2,b*4,deg(AEO,50,g+4),3.95,30)
    mel(s,1,AEO,50,[(7,3),(6,1),(5,3),(4,1),(2,2),(3,2),(4,4)],16,54,1.02); mel(s,1,AEO,50,[(9,3),(8,1),(7,2),(6,2),(5,2),(3,2),(2,1),(1,1),(0,2)],32,54,1.02); s.save('perlen',.8,.75)
def lauer():       # Gefahr in der Nacht: tiefer Ton, Herzschlag, hohe Zitterstreicher. d, 80
    s=Song(80); s.inst(0,TREM,52,64,90); s.inst(1,CEL,72,60,80); s.inst(2,TAI,84,64,70); s.inst(3,SHA,44,84,110); N=40
    for b in range(N): s.n(2,b*4,38,1,58); s.n(2,b*4+.5,38,1,38); (b%4==3) and s.n(2,b*4+3.5,41,.5,52)
    for b in range(0,N,2): s.n(1,b*4,38,7.95,60); s.n(1,b*4,45 if b%8<4 else 44,7.95,36); s.n(0,b*4,(74,75,74,72)[b//2%4],7.95,34); s.n(0,b*4,(69,68,69,68)[b//2%4],7.95,28)
    for b in range(2,N,8): mel(s,3,AEO,62,[(4,2),(5,.5),(4,1.5),(None,4)],b*4,46,1.)
    s.save('lauer',.8,.7)
def mammut():      # Staunen: riesig, langsam. d-dorisch mit Chor und Horn, 60
    s=Song(60); s.inst(0,CHO,62,64,110); s.inst(1,HORN,60,70,110); s.inst(2,TAI,100,64,80); s.inst(3,STR,58,54,100); s.inst(4,CEL,70,64,80); s.inst(5,KAL,58,80,110); N=20; pr=[(38,50,57,62),(36,48,55,64),(43,50,58,62),(38,50,57,65)]
    for b in range(0,N,2): c=pr[b//2%4]; s.n(4,b*4,c[0],8,64); s.n(4,b*4,c[0]+12,8,40); [s.n(3,b*4,x,8,44) for x in c[1:]]; [s.n(0,b*4,x,8,46) for x in c[1:3]]; s.n(2,b*4,33,3,84); s.n(2,b*4+4,33,3,66)
    mel(s,1,ION,50,[(None,8),(0,3),(4,5),(6,3),(5,1),(4,4),(3,3),(4,1),(1,4),(2,3),(1,1),(0,4)],0,60,1.02); mel(s,1,ION,50,[(4,3),(7,5),(6,3),(5,1),(4,4),(3,3),(2,1),(1,4),(0,8)],40,62,1.02); arp(s,5,MIN,74,[0],N,[(0,0),(1.5,3),(3,4)],v=34,d=2.); s.save('mammut',.85,.8)
def hunger():      # leerer Winter: eine Floete, viel Luft. e-Moll, 60
    s=Song(60); s.inst(0,SHA,70,70,115); s.inst(1,CEL,60,58,95); s.inst(2,HARP,60,48,105); s.inst(9,0,60,64,80); N=18; pr=[0,0,5,5,3,3,0,0]
    for b in range(N): (b%2==0) and s.n(1,b*4,deg(AEO,40,pr[b%8]),7.9,48); [s.n(2,tj(b*4+q),deg(AEO,64,pr[b%8]+k),2,hu(38,4)) for q,k in ((0,0),(2,4))]; (b%2==0) and s.n(9,b*4,41,.2,46)
    mel(s,0,MIN,64,[(5,3),(4,1),(3,4),(2,1),(3,1),(0,4),(None,2),(5,2),(7,2),(6,3),(5,1),(4,3),(None,1),(3,2),(2,2),(0,4)],8,58,1.02); s.save('hunger',.85,.8)
def sturm():       # Schneesturm: treibt immer weiter. d-Moll, 100
    s=Song(100); s.inst(0,CEL,86,58,60); s.inst(1,TREM,66,64,80); s.inst(2,TAI,96,64,60); s.inst(3,HORN,56,76,100); s.inst(4,CHO,50,64,110); N=44; pr=[38,38,34,36]
    s.sw(1,0,N*4,60,127,40); s.sw(4,0,N*4,30,127,40); s.sw(3,0,N*4,60,127,40)
    for b in range(N):
        g=pr[b//2%4]; u=b/N; [s.n(0,b*4+q*.5,g+(0,0,12,0,0,10,0,7)[q],.42,hu(54+22*u,4)) for q in range(8)]; [s.n(1,b*4,x,4,52+20*u) for x in (g+24,g+31,g+36 if b%4<2 else g+34)]
        for q,v in ((0,74),(.75,40),(1.5,54),(2.5,60),(3.5,44)): s.n(2,b*4+q,36 if q in (0,2.5) else 41,.6,hu(v*(.7+.4*u),4))
        if b>=12: [s.n(4,b*4,x,4,54) for x in (g+24,g+31)]
    for i in range(1,5): mel(s,3,AEO,50,[(0,3),(2,1),(4,4),(5,2),(4,2),(2,4)] if i%2 else [(7,4),(6,2),(5,2),(4,6),(None,2)],i*32,60,1.)
    s.save('sturm',.7,.6)
def warm():        # sie ist da: Klavier und Streicher, F-Dur, 66
    s=Song(66); s.inst(0,PNO,88,60,80); s.inst(1,STR,66,64,100); s.inst(2,CEL,70,70,90); s.inst(3,KAL,56,46,100); N=24; pr=[0,4,5,3,0,4,3,3]
    for b in range(N): g=pr[b%8]; [s.n(0,tj(b*4+q),deg(ION,53,g+k),1.8,hu(v,4)) for q,k,v in ((0,0,54),(1,4,40),(1.5,7,42),(2,9,46),(3,7,38))]; [s.n(1,b*4,deg(ION,53,g+k),4.05,40) for k in (0,2,4)]; s.n(2,b*4,deg(ION,41,g),4.02,46)
    M=[(4,1.5),(5,.5),(7,2),(8,1),(7,1),(6,2),(5,1.5),(4,.5),(2,2),(3,1),(2,1),(1,2)]; M2=[(9,2),(8,1),(7,1),(8,1.5),(7,.5),(4,2),(5,2),(4,1),(2,1),(0,4)]
    for i,m in enumerate([None,M,M2,M,M2]):
        if m: mel(s,0,ION,65,m,i*16,58,1.); (i>1) and mel(s,2,ION,53,m,i*16,50,1.02)
    s.save('warm',.8,.7)
def hoehle():      # die tiefe Hoehle: Chor, Tropfen aus Kalimba, Floete. d, 60, wird heller
    s=Song(60); s.inst(0,OOH,60,64,120); s.inst(1,KAL,78,50,120); s.inst(2,SHA,58,80,120); s.inst(3,STR,56,64,110); s.inst(4,CEL,64,60,100); s.inst(9,0,54,64,90); N=26; pr=[0,0,5,5,3,3,4,4]
    for b in range(N): g=pr[b%8]; [s.n(1,tj(b*4+q),deg(AEO,62,g+k),2.4,hu(v,4)) for q,k,v in ((0,0,46),(1.5,4,36),(2.5,7,40),(3.5,2,30))]; (b%2==0) and (s.n(0,b*4,deg(AEO,50,g),8,46),s.n(0,b*4,deg(AEO,50,g+4),8,40),s.n(4,b*4,deg(AEO,38,g),8,44)); (b>=10 and b%2==0) and [s.n(3,b*4,deg(AEO,50,g+k),8,46) for k in (2,4,7)]; s.n(9,b*4,41,.2,34)
    for t,m in ((8,[(4,3),(5,1),(4,2),(2,2)]),(24,[(7,3),(5,1),(4,4),(3,2),(4,2),(2,4)]),(48,[(7,2),(8,1),(9,1),(8,3),(7,1),(5,2),(4,2),(4,4)]),(72,[(9,3),(8,1),(7,4),(8,2),(6,2),(7,4)])): mel(s,2,AEO,62,m,t,54,1.02)
    s.save('hoehle',.9,.85)
def echt():        # was wirklich war: ruhiges Klavier, spaeter Streicher. C-Dur, 72
    s=Song(72); s.inst(0,PNO,92,60,80); s.inst(1,STR,62,64,100); s.inst(2,CEL,72,72,90); N=36; pr=[0,3,5,4,0,3,4,0]
    for b in range(N): g=pr[b%8]; [s.n(0,tj(b*4+q),deg(ION,48,g+k),2,hu(v,4)) for q,k,v in ((0,0,50),(.5,4,36),(1,7,42),(2,9,44),(3,7,34))]; (b>=8) and [s.n(1,b*4,deg(ION,48,g+k),4.05,38+min(14,b-8)) for k in (2,4,7)]; (b>=4) and s.n(2,b*4,deg(ION,36,g),4.02,44)
    M=[(4,2),(2,1),(4,1),(5,3),(None,1),(7,1.5),(5,.5),(4,2),(3,1),(1,3)]; M2=[(7,2),(8,1),(9,1),(8,3),(7,1),(4,2),(5,1),(4,1),(2,4)]; M3=[(9,1.5),(8,.5),(7,2),(5,3),(4,1),(4,1),(5,1),(3,2),(2,4)]
    for i,m in enumerate([None,M,None,M2,M3,M,M2,M3,None]):
        if m: mel(s,0,ION,60,m,i*16,56,1.); (i>2) and mel(s,2,ION,48,m,i*16,48,1.02)
    s.save('echt',.8,.7)
def ahnen():       # Schluss: das Boss-Motiv in Dur, die ganze Familie. D-Dur, 104
    s=Song(104); s.inst(0,KAL,86,48,60); s.inst(1,PFL,72,80,80); s.inst(2,BASS,84,64,30); s.inst(3,GIT,74,54,60); s.inst(4,STR,56,64,90); s.inst(5,OOH,50,64,100); s.inst(9,0,92,64,46); N=64; off=[0,0,3,4,0,0,4,0]; TR=[(0,),(0,),(3,),(4,),(0,),(0,),(4,),(0,)]
    CH=[[0,4,7],[0,4,7],[7,11,14],[9,12,16]]; pr=[0,5,3,4,0,5,4,0]
    for b in range(N):
        g=pr[b%8]; [s.n(0,tj(b*4+q),deg(ION,62,g+k),1.2,hu(58,5)) for q,k in ((0,0),(.5,4),(1,7),(1.5,4),(2,2),(2.5,4),(3,7),(3.5,4))]; [s.n(3,tj(b*4+q),deg(ION,50,g+k),1.2,hu(v,5)) for q,k,v in ((0,0,62),(1,2,48),(1.5,4,50),(2.5,2,52),(3,4,46),(3.5,7,44))]
        s.n(2,b*4,deg(ION,38,g),1.4,76); s.n(2,b*4+2.5,deg(ION,38,g),.9,60); s.n(2,b*4+3.5,deg(ION,38,g+4),.4,50)
        if b>=8: [s.n(4,b*4,deg(ION,50,g+k),4.02,46) for k in (2,4,7)]
        if b>=16: [s.n(5,b*4,deg(ION,62,g+k),4.02,44) for k in (0,2)]
    for i,m in enumerate([None,A,B,C,A,B,None,C,A,B,C,A,B,C,A,B]):
        if m: mel(s,1,MAJ,62,m,i*16,64); (i>3) and mel(s,1,MAJ,74,m,i*16,40)
    drum(s,N,GR); drum(s,N,SH); drum(s,N-8,[(1,39,44),(3,39,50),(1,64,34),(3,64,34)],4,32); s.save('ahnen')
def mode():        # Laufsteg-Witz: Boss-Motiv als Haus-Takt, d-Moll, 124
    s=Song(124); s.inst(0,90,64,64,40); s.inst(1,81,60,70,50); s.inst(2,38,92,64,10); s.inst(3,KAL,80,50,60); s.inst(9,0,112,64,20); N=12
    for b in range(N):
        for q in range(4): s.n(9,b*4+q,36,.2,112); s.n(9,b*4+q+.5,46 if q==3 else 42,.2,62); s.n(9,b*4+q+.25,42,.1,34); s.n(9,b*4+q+.75,42,.1,40)
        s.n(9,b*4+1,39,.2,92); s.n(9,b*4+3,39,.2,96); g=[0,0,-1,1][b%4]
        for q in (.5,1.5,2.5,3.25,3.75): s.n(2,b*4+q,deg(MIN,38,g),.35,92)
        for q in (0,.75,1.5,2.5): [s.n(0,b*4+q,deg(MIN,62,g+k),.22,58) for k in (0,2,3)]
    mel(s,3,MIN,74,A,0,72,.7); mel(s,1,MIN,62,A,16,60,.6); mel(s,3,MIN,74,B,32,70,.7); s.save('mode',.4,.3)
def essen():       # Die Beleidigungen und der gruene Brei: Fagott und gezupfte Saiten, schleicht und grinst. g-Moll/dorisch, 92, geswingt
    s=Song(92); FAG,KLA=70,71; s.inst(0,FAG,84,52,60); s.inst(1,PIZ,82,76,60); s.inst(2,BASS,82,64,24); s.inst(3,KLA,66,84,70); s.inst(4,MAR,60,44,60); s.inst(9,0,70,64,40); DOR=[0,2,3,5,7,9,10]; N=40; off=[0,0,3,3,0,0,4,0]; sw=lambda q: q+(.14 if abs(q%1-.5)<.01 else 0)
    for b in range(N):
        g=off[b%8]; s.n(2,b*4,deg(DOR,31,g),.8,72); s.n(2,b*4+2,deg(DOR,31,g+4),.8,60); (b%4==3) and [s.n(2,b*4+sw(q),deg(DOR,31,g+k),.4,54) for q,k in ((3,2),(3.5,1))]
        for q in (1,3): [s.n(1,tj(b*4+q),deg(DOR,55,g+k),.35,hu(58,4)) for k in (0,2,4)]
        (b%2) and [s.n(4,tj(b*4+sw(q)),deg(DOR,67,g+k),.3,hu(44,4)) for q,k in ((2.5,4),(3,2),(3.5,0))]
    X=[(0,1),(None,.5),(2,.5),(3,.5),(2,.5),(0,1),(4,1.5),(3,.5),(2,1),(1,1),(0,1),(None,.5),(2,.5),(3,.5),(4,.5),(6,1),(7,2),(None,2)]
    Y=[(7,1),(6,.5),(7,.5),(4,1.5),(None,.5),(6,1),(5,.5),(6,.5),(3,1.5),(None,.5),(4,.5),(3,.5),(2,.5),(1,.5),(2,1),(4,1),(0,2.5),(None,1.5)]
    for i,m in enumerate([None,X,Y,X,None,Y,X,Y,None,X]):
        if not m: continue
        t=i*16
        for k,d in m:
            if k is not None:
                q=sw(t); s.n(0,tj(q,.008),deg(DOR,43,k),d*.62,hu(74)); (i%3==0 or i>5) and s.n(3,tj(q,.008),deg(DOR,67,k),d*.55,hu(56))
            t+=d
    drum(s,N,[(0,41,46),(1,76,30),(1.64,70,24),(2,45,36),(3,77,30),(3.64,70,26)]); drum(s,N//4,[(14,60,34),(14.64,60,28),(15,61,40)],16); s.save('essen',.55,.45)
def schluss():     # richtiges Ende zu "ahnen": 6 Takte, dann der Schlussakkord klingt aus. D-Dur, 104
    s=Song(104); s.inst(0,KAL,86,48,60); s.inst(1,PFL,72,80,80); s.inst(2,BASS,84,64,30); s.inst(3,GIT,74,54,60); s.inst(4,STR,56,64,90); s.inst(5,OOH,50,64,100); s.inst(9,0,92,64,46); N=6; pr=[0,5,3,4,3,4]
    for b in range(N):
        g=pr[b]; [s.n(0,tj(b*4+q),deg(ION,62,g+k),1.2,hu(58,5)) for q,k in ((0,0),(.5,4),(1,7),(1.5,4),(2,2),(2.5,4),(3,7),(3.5,4))]; [s.n(3,tj(b*4+q),deg(ION,50,g+k),1.2,hu(v,5)) for q,k,v in ((0,0,62),(1,2,48),(1.5,4,50),(2.5,2,52),(3,4,46),(3.5,7,44))]
        s.n(2,b*4,deg(ION,38,g),1.4,76); s.n(2,b*4+2.5,deg(ION,38,g),.9,60); s.n(2,b*4+3.5,deg(ION,38,g+4),.4,50); [s.n(4,b*4,deg(ION,50,g+k),4.02,46+2*b) for k in (2,4,7)]; [s.n(5,b*4,deg(ION,62,g+k),4.02,44+2*b) for k in (0,2)]
    mel(s,1,MAJ,62,A,0,64); mel(s,1,MAJ,74,A,0,40); mel(s,1,MAJ,62,[(3,.5),(4,.5),(5,1),(4,.5),(5,.5),(7,1),(5,1),(4,.5),(3,.5),(2,.5),(3,.5),(4,1)],16,68); mel(s,1,MAJ,74,[(3,.5),(4,.5),(5,1),(4,.5),(5,.5),(7,1),(5,1),(4,.5),(3,.5),(2,.5),(3,.5),(4,1)],16,44)
    drum(s,N,GR); drum(s,N,SH); drum(s,N-1,[(1,39,44),(3,39,50)]); drum(s,1,[(2,45,40),(2.5,43,46),(3,41,54),(3.5,41,60)],4,20)
    e=N*4; [s.n(0,e+i*.16,deg(ION,62,k),5,64-2*i) for i,k in enumerate((0,2,4,7,9,11+3))]; [s.n(3,e+i*.05,p_,6,66) for i,p_ in enumerate((50,57,62,66,69))]; s.n(2,e,38,6,84); [s.n(4,e,p_,6.4,54) for p_ in (54,57,62,66)]; [s.n(5,e,p_,6.4,50) for p_ in (62,66)]; s.n(1,e,74,4.5,62); s.n(1,e,86,4.5,40); s.n(9,e,41,.4,84); s.n(9,e,49,2,38); s.n(9,e+2,41,.3,40); s.n(9,e+2.5,41,.3,54); s.save('schluss',.75,.6)
Q={f.__name__:f for f in (essen,schluss,mode,boss,jagd,feuer,perlen,lauer,mammut,hunger,sturm,warm,hoehle,echt,ahnen)}
if __name__=='__main__':
    for k in (sys.argv[1:] or Q): Q[k]()
