# Eigene Musik fuer den Eiszapfen-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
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
R=random.Random(1964); hu=lambda v,q=6: v+R.uniform(-q,q); tj=lambda t,q=.012: t+R.uniform(-q,q)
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
FAG,OBO,KLA,FLO,TIM,VIO,CB,BR,TRP,POS,TUB,AAH,XYL,SLO,MBOX,GLK,VIB,KOTO,CLO,PIC,RHO=70,68,71,73,47,40,43,61,56,57,58,52,13,49,10,9,11,107,42,72,4
INS=[0,1,5,7,10]; DOR=[0,2,3,5,7,9,10]; HM=[0,2,3,5,7,8,11]
def ch(sc,root,g,k=(0,2,4)): return [deg(sc,root,g+i) for i in k]
tief=lambda g: g if g<4 else g-7
def fuell(s,cz,sc,root,C,bars,bpb,t0=0,v=34,k=(0,2,4),bas=None,vb=46):      # liegende Akkorde
    for b in range(bars):
        g=tief(C[b%len(C)]); [s.n(cz,t0+b*bpb,p,bpb-.03,hu(v,2)) for p in ch(sc,root,g,k)]
        if bas is not None: s.n(bas,t0+b*bpb,deg(sc,root-12,g),bpb-.05,hu(vb,3))
# ------------------------------------------------ Hauptthema "Zehn Sekunden" (Mamas Schlaflied), fuenf Toene (Dur-Pentatonik)
TH1=[(3,1),(4,.5),(3,.5),(2,1),(1,1), (0,1.5),(1,.5),(2,2), (3,1),(4,.5),(5,.5),(4,1),(3,1), (1,3),(None,1)]
TH2=[(5,1),(6,.5),(5,.5),(4,1),(3,1), (2,1.5),(3,.5),(4,2), (3,1),(2,.5),(1,.5),(2,1),(1,1), (0,3),(None,1)]
CT1,CT2=[0,5,3,4],[5,0,4,0]                                 # Dur
CM1,CM2=[0,3,2,5],[5,2,6,0]                                 # dieselbe Melodie in Moll (Yuki)
W1=[(3,1),(4,1),(3,1), (2,2),(1,1), (0,1.5),(1,.5),(2,1), (2,3), (3,1),(4,1),(5,1), (4,2),(3,1), (2,1),(1,1),(2,1), (1,3)]
W2=[(5,1),(6,1),(5,1), (4,2),(3,1), (2,1.5),(3,.5),(4,1), (3,3), (3,1),(2,1),(1,1), (2,2),(1,1), (0,3),(0,2),(None,1)]
CW1,CW2=[0,0,5,5,3,3,0,4],[5,3,0,0,4,4,0,0]
def thema(name,bpm,form,root=62,voll=0,moll=0,intro=4,ende=1,solo=MBOX,room=.8,lev=.75):
    s=Song(bpm); sc,ps=(AEO,MIN) if moll else (ION,MAJ); s.inst(0,HARP,80,46,100); s.inst(1,solo,86,64,100); s.inst(2,SLO,50+10*voll,64,110); s.inst(3,FLO if not moll else SHA,58,82,110); s.inst(4,HORN,56,40,100); s.inst(5,AAH,44,70,120); s.inst(6,TIM,62,64,90); s.inst(7,VIO,54,86,100); s.inst(8,CEL,76,58,100)
    t=0; CC={'a':CM1 if moll else CT1,'b':CM2 if moll else CT2}; MM={'a':TH1,'b':TH2}
    def beg(C,t,st):
        for b in range(4):
            g=tief(C[b]); T=t+b*4
            for q,k in ((0,0),(.5,4),(1,7),(1.5,9),(2,11),(2.5,9),(3,7),(3.5,4)): s.n(0,tj(T+q,.01),deg(sc,root-24,g+k)+(12 if deg(sc,root-24,g+k)<36 else 0),1.8,hu(42+(9 if q==0 else 0),4))
            if st:
                [s.n(2,T,p,3.98,hu(34+8*voll,2)) for p in ch(sc,root-12,g)]; s.n(2,T,deg(sc,root-24,g),3.98,36+8*voll)
                if voll>1: s.n(6,T,deg(sc,root-24,g),1,42); [s.n(5,T,p,3.98,32) for p in ch(sc,root,g,(0,4))]
    if intro: beg((CC['a'] if intro==4 else CC['b'][2:]+CC['b'][2:]),0,0); t=16
    for i,f in enumerate(form):
        beg(CC[f],t,i>0 or voll); m=MM[f]
        mel(s,1,ps,root+(12 if solo in (MBOX,CEL) and not moll else 0),m,t,60+5*voll,1.02)
        if i>=2 or voll: mel(s,3,ps,root+(12 if voll>1 else 0),m,t,40+5*voll,1.0); mel(s,8,ps,root-12,m,t,38+6*voll,1.0)
        if voll: mel(s,7,ps,root+(12 if voll>1 else 0),m,t,44+5*voll,1.03)
        if voll>1: mel(s,4,ps,root,[(k-2 if k is not None else None,d) for k,d in m],t,40,1.0)
        t+=16
    if ende: s.n(0,t,deg(sc,root-24,0),6,44); [s.n(0,t+.1*i,p,6,40) for i,p in enumerate(ch(sc,root-12,0,(0,2,4,7)))]; [s.n(2,t,p,6,34) for p in ch(sc,root-12,0)]; s.n(1,t+.4,root+(12 if solo in (MBOX,CEL) else 0),4,40)
    s.save(name,room,lev)
def thema1(): thema('thema1',70,'abab')
def thema2(): thema('thema2',70,'abab',voll=1)
def thema3(): thema('thema3',68,'ababab',voll=2)
def yuki(): thema('yuki',58,'abab',moll=1,voll=1,solo=SHA)
def wiege():      # im Bett: nur Spieluhr und ganz leise Streicher, bleibt am Ende offen
    s=Song(60); s.inst(0,MBOX,88,60,110); s.inst(1,SLO,44,64,120); s.inst(2,HARP,60,80,110)
    for i,(m,C) in enumerate(((TH1,CT1),(TH2,CT2),(TH1,CT1),(TH2,CT2))): mel(s,0,MAJ,74,m,i*16,52,1.1); fuell(s,1,ION,50,C,4,4,i*16,28); [s.n(2,tj(i*16+b*4+q),deg(ION,50,tief(C[b])+k),3,hu(34)) for b in range(4) for q,k in ((0,0),(2,4))]
    s.save('wiege',.85,.8)
# ------------------------------------------------ Kapitel 0/1: Limonade und Regeln
def limo():      # schleichend, frech: Pizzicato, Fagott, Xylofon. d-Moll, 126
    s=Song(126); s.inst(0,PIZ,88,50,40); s.inst(1,FAG,78,74,46); s.inst(2,XYL,54,86,50); s.inst(3,KLA,60,44,60); s.inst(4,CB,74,64,40); s.inst(9,0,78,64,40); N=48; off=[0,0,3,3,0,0,4,0]
    arp(s,0,DOR,50,off,N,[(0,0),(.5,2),(1,4),(1.5,2),(2,5),(2.5,4),(3,2),(3.5,1)],v=54,d=.35)
    for b in range(N): g=off[b%8]; s.n(4,b*4,deg(DOR,38,g),.8,64); s.n(4,b*4+2,deg(DOR,38,g+4)-12*(deg(DOR,38,g+4)>47),.6,50)
    A=[(4,.5),(None,.5),(4,.5),(3,.5),(2,.5),(None,.5),(0,1), (2,.5),(3,.5),(4,1),(None,1),(6,1), (5,.5),(None,.5),(5,.5),(4,.5),(3,.5),(None,.5),(1,1), (2,1.5),(1,.5),(0,1),(None,1)]
    B=[(7,.5),(6,.5),(4,1),(None,.5),(4,.5),(6,1), (5,.5),(4,.5),(3,1),(None,2), (3,.5),(4,.5),(5,.5),(None,.5),(5,.5),(4,.5),(3,.5),(2,.5), (1,1),(4,1),(0,1),(None,1)]
    for i,m in enumerate([None,A,B,None,A,B,A,B,None,A,B,A]):
        if m: mel(s,(1,3)[i%2],DOR,(50,62)[i%2],m,i*16,60 if i%2==0 else 52,.6); (i%3==2) and mel(s,2,DOR,74,m,i*16,38,.4)
    drum(s,N,[(0,76,34),(1,77,24),(1.5,76,22),(2,76,30),(3,77,26),(3.5,77,18)]); drum(s,N,[(0,41,46),(2.5,41,30)]); s.save('limo')
def spann():      # Spannung: Herzschlag, Zittern, steigt an. 90
    s=Song(90); s.inst(0,TREM,60,64,90); s.inst(1,CLO,74,54,80); s.inst(2,TAI,88,64,70); s.inst(3,PIZ,70,80,50); N=16
    for b in range(N):
        h=min(b,11); s.n(0,b*4,62+h,3.98,34+h*2); s.n(0,b*4,68+h,3.98,28+h*2); s.n(1,b*4,38+(b%2),3.9,52); s.n(2,b*4,38,1,58+h); s.n(2,b*4+.5,38,1,40+h); s.n(2,b*4+2,38,1,48+h); s.n(2,b*4+2.5,38,1,32+h); [s.n(3,b*4+q*.5,(62,63)[q%2]+(h//4)*3,.3,30+h*2) for q in range(8)]
    s.save('spann',.7,.6)
def regeln():      # Hausregeln: huepfend, freundlich. G-Dur, 112
    s=Song(112); s.inst(0,MAR,84,46,46); s.inst(1,PIZ,80,78,40); s.inst(2,KLA,66,70,60); s.inst(3,PIC,46,84,60); s.inst(4,CB,70,64,40); s.inst(9,0,72,64,40); N=40; off=[0,5,3,4,0,5,1,4]
    for b in range(N): g=tief(off[b%8]); [s.n(0,tj(b*4+q),deg(ION,55,g+k),.4,hu(54+(8 if q==0 else 0))) for q,k in ((0,0),(.5,4),(1.5,2),(2,4),(3,7),(3.5,4))]; s.n(4,b*4,deg(ION,31,g)+(12 if deg(ION,31,g)<31 else 0),.8,62); s.n(4,b*4+2,deg(ION,31,g+4),.6,48); [s.n(1,tj(b*4+q),p,.35,hu(42)) for q in (1,3) for p in ch(ION,55,g)]
    A=[(2,.5),(3,.5),(4,1),(2,.5),(None,.5),(4,1), (5,.5),(4,.5),(2,1),(None,2), (3,.5),(4,.5),(5,1),(7,.5),(None,.5),(5,1), (4,1),(1,1),(4,1),(None,1), (2,.5),(3,.5),(4,1),(2,.5),(None,.5),(7,1), (5,.5),(7,.5),(5,.5),(4,.5),(2,2), (3,.5),(2,.5),(1,1),(3,.5),(5,.5),(4,.5),(3,.5), (1,1),(None,.5),(1,.5),(4,1),(None,1)]
    for i in (1,2,4): mel(s,2,ION,67,A,i*32,54,.7); (i%2==0) and mel(s,3,ION,79,A,i*32,34,.6)
    drum(s,N,[(0,41,46),(1,76,28),(1.5,77,20),(2,41,34),(3,76,28),(3.5,76,18)]); s.save('regeln')
# ------------------------------------------------ Kapitel 2: Dad und der Eiszapfen
def einsam():      # Dad und sein Toaster: Spieluhr-Walzer. F-Dur, 104
    s=Song(104); s.inst(0,MBOX,84,54,90); s.inst(1,PIZ,78,64,60); s.inst(2,KLA,64,78,80); s.inst(3,SLO,40,64,110); s.inst(4,CLO,62,50,90); N=64; C=[0,0,5,5,3,1,4,4]+[0,0,5,5,3,4,0,0]
    for b in range(N):
        g=tief(C[b%16]); s.n(1,b*3,deg(ION,41,g),1,58); [s.n(1,tj(b*3+q),p,.5,hu(38)) for q in (1,2) for p in ch(ION,53,g)]; (b>=16) and [s.n(3,b*3,p,2.98,28) for p in ch(ION,53,g)]
    A=[(4,1),(2,1),(4,1),(5,2),(4,1),(2,1.5),(1,.5),(0,1),(2,3), (3,1),(5,1),(7,1),(5,2),(3,1),(1,1),(3,1),(2,1),(1,3)]; B=[(4,1),(2,1),(4,1),(5,2),(7,1),(9,1.5),(8,.5),(7,1),(5,3), (3,1),(4,1),(5,1),(4,2),(1,1),(0,3),(0,2),(None,1)]
    for i in range(1,4): mel(s,0,ION,77,A,i*48,50,1.); mel(s,0,ION,77,B,i*48+24,50,1.); (i==2) and (mel(s,2,ION,65,A,i*48,46,.95),mel(s,2,ION,65,B,i*48+24,46,.95)); (i==3) and (mel(s,4,ION,53,A,i*48,44,1.),mel(s,4,ION,53,B,i*48+24,44,1.))
    mel(s,0,ION,77,[(0,1),(2,1),(4,1),(5,2),(4,1),(2,3),(None,3)]*2,0,46,1.); s.save('einsam',.8,.7)
def geist():      # kalte Nacht, jemand steht draussen: Bambusfloete, Koto, tiefer Ton. D-In-Sen, 58
    s=Song(58); s.inst(0,SHA,78,70,120); s.inst(1,KOTO,80,46,100); s.inst(2,CB,66,64,80); s.inst(3,TREM,40,64,110); s.inst(4,TAI,80,64,100); s.inst(5,CHO,34,64,120); N=28
    for b in range(0,N,2): s.n(2,b*4,38,7.9,48); s.n(2,b*4,45,7.9,34); s.n(3,b*4,(74,75,74,72)[b//2%4],7.9,28); (b%4==0) and s.n(4,b*4,38,2,46); s.n(5,b*4,(62,63,62,57)[b//2%4],7.9,26)
    F=[[(3,2),(4,.5),(3,.5),(2,1),(1,2),(0,2)],[(2,1),(3,1),(5,3),(4,1),(3,2)],[(5,1.5),(6,.5),(5,2),(3,1),(1,1),(0,2)],[(1,1),(0,3),(None,4)]]
    for i in range(6): mel(s,0,INS,62,F[i%4],i*16+4+16*(i>3)*0,46,1.05)
    for b in range(0,N): r=[(0,0),(.5,2),(1,3)] if b%2==0 else [(1.5,5),(2,4),(2.25,3),(3,2)]; [s.n(1,tj(b*4+q),deg(INS,50 if b%2==0 else 62,k),2.4,hu(46)) for q,k in r]
    s.save('geist',.85,.8)
def koto():      # die Sage und der hoefliche Tee: Koto und Holzblock. 84
    s=Song(84); s.inst(0,KOTO,92,50,80); s.inst(1,KOTO,66,84,80); s.inst(2,SHA,54,74,110); s.inst(3,CLO,56,60,80); s.inst(9,0,72,64,60); N=36; off=[0,0,3,3,0,0,-1,0]; MP=[0,2,5,7,9]
    for b in range(N): g=off[b%8]; [s.n(1,tj(b*4+q),deg(MP,50,g+k),1.6,hu(48)) for q,k in ((0,0),(1,2),(2,3),(3,2))]; s.n(3,b*4,deg(MP,38,g),3.9,40)
    A=[(5,1),(4,.5),(3,.5),(2,1),(3,1), (5,.5),(6,.5),(7,1),(5,2), (4,1),(3,.5),(2,.5),(3,1),(1,1), (0,2),(None,2)]; B=[(7,1.5),(6,.5),(5,1),(4,1), (3,1),(5,1),(4,2), (3,.5),(4,.5),(3,.5),(2,.5),(1,1),(2,1), (0,3),(None,1)]
    for i,m in enumerate([None,A,B,None,A,B,A,B,None]):
        if m: mel(s,0,MP,62,m,i*16,62,1.4); (i>4) and mel(s,2,MP,74,m,i*16,36,1.)
    drum(s,N,[(0,76,36),(2.5,77,22),(3,76,24)]); s.save('koto',.75,.65)
# ------------------------------------------------ Kapitel 3: der beste Winter
def winter():      # Schlittenfahrt: Schellen, Xylofon, Blech-Humtata. G-Dur, 148
    s=Song(148); s.inst(0,XYL,66,46,50); s.inst(1,PIZ,82,78,40); s.inst(2,TUB,74,64,40); s.inst(3,PIC,54,84,60); s.inst(4,BR,48,54,60); s.inst(5,GLK,52,40,60); s.inst(9,0,88,64,46); N=56; C=[0,0,3,3,4,4,0,4]+[0,5,1,4,0,5,4,0]
    for b in range(N): g=tief(C[b%16]); s.n(2,b*4,deg(ION,43,g)-12*(g>2),.6,66); s.n(2,b*4+2,deg(ION,43,g+4)-12,.6,54); [s.n(1,tj(b*4+q),p,.35,hu(48)) for q in (1,3) for p in ch(ION,55,g)]; (b%8==7) and [s.n(4,b*4+q,p,.4,50) for q in (0,1,1.5,2) for p in ch(ION,55,4)]
    A=[(4,.5),(4,.5),(5,.5),(4,.5),(2,1),(4,1), (7,.5),(7,.5),(8,.5),(7,.5),(4,2), (5,.5),(5,.5),(7,.5),(5,.5),(3,1),(5,1), (7,.5),(6,.5),(5,.5),(3,.5),(5,2), (6,.5),(6,.5),(8,.5),(6,.5),(4,1),(6,1), (8,.5),(7,.5),(6,.5),(5,.5),(4,1),(6,1), (7,1),(4,1),(2,1),(4,1), (1,1),(2,.5),(3,.5),(4,2)]
    B=[(2,1.5),(3,.5),(4,1),(7,1), (5,1.5),(4,.5),(2,2), (3,1.5),(4,.5),(5,1),(3,1), (4,1),(6,1),(8,2), (9,1.5),(8,.5),(7,1),(4,1), (5,1),(7,1),(5,1),(4,1), (3,1),(4,.5),(5,.5),(6,1),(8,1), (7,3),(None,1)]
    for i in range(7): m=(A,B)[i%2]; (i>0) and mel(s,0,ION,67,m,i*32,60,.6); (i%2 or i>3) and mel(s,3,ION,67,m,i*32,44,.8); (i>2) and mel(s,5,ION,79,m,i*32,38,.8)
    drum(s,N,[(q*.5,83,(56 if q%2==0 else 36)) for q in range(8)]); drum(s,N,[(0,36,52),(1,38,34),(2,36,42),(3,38,36),(3.5,38,24)]); s.save('winter')
# ------------------------------------------------ Kapitel 4: die Frau am Fenster
def fenster():      # Yukis Melodie, verstimmte Spieluhr ueber tiefem Brummen. 54
    s=Song(54); s.inst(0,MBOX,74,50,120); s.inst(1,TREM,48,64,110); s.inst(2,CLO,78,60,90); s.inst(3,CB,74,64,80); s.inst(4,TAI,84,64,90); s.inst(5,CHO,46,64,120); s.inst(6,HARP,50,84,120); N=28
    for b in range(0,N,2): s.n(3,b*4,38,7.9,54); s.n(2,b*4,(50,51,50,46)[b//2%4],7.9,46); s.n(1,b*4,(81,82,81,84)[b//2%4],7.9,26+b%8); s.n(1,b*4,(74,75,77,74)[b//2%4],7.9,24); s.n(5,b*4,(62,63,65,62)[b//2%4],7.9,30); s.n(4,b*4,38,1,50); s.n(4,b*4+.4,38,1,34)
    for i,m in enumerate((TH1,TH2,TH1)): mel(s,0,MIN,86,m,8+i*28,36,1.2)
    for b in range(3,N,4): [s.n(6,b*4+q,p,3,34) for q,p in ((0,75),(.12,74),(.24,69))]
    s.save('fenster',.9,.85)
def schock():      # ein Stich: hohe Streicher, Pauke
    s=Song(60); s.inst(0,STR,90,64,90); s.inst(1,TIM,96,64,80); s.inst(2,TREM,70,64,100); [s.n(0,0,p,.35,96) for p in (74,75,80,81,86,87)]; s.n(1,0,38,2,96); [s.n(2,.3,p,5,44) for p in (62,63,69)]; s.save('schock',.85,.8)
# ------------------------------------------------ Kapitel 5: Fruehling
def fruehling():      # Abschiedswalzer: Floete, Harfe, warme Streicher. D-Dur, 92
    s=Song(92); s.inst(0,HARP,82,46,90); s.inst(1,FLO,66,74,90); s.inst(2,SLO,52,64,110); s.inst(3,CLO,62,50,90); s.inst(4,MBOX,58,86,100); s.inst(5,PIZ,58,64,60); t=0
    for i,f in enumerate('xababab'):
        m,C=(None,CW2) if f=='x' else (W1,CW1) if f=='a' else (W2,CW2)
        for b in range(8): g=tief(C[b]); T=t+b*3; [s.n(0,tj(T+q),deg(ION,50,g+k)-(12 if q==0 else 0),1.5,hu(44+(8 if q==0 else 0))) for q,k in ((0,0),(.5,2),(1,4),(1.5,7),(2,4),(2.5,2))]; (i>0) and [s.n(2,T,p,2.98,32) for p in ch(ION,50,g)]; (i>2) and s.n(5,T,deg(ION,38,g),.8,46)
        if m: mel(s,1 if i%4<3 else 4,MAJ,74,m,t,52,1.); (i>2) and mel(s,3,MAJ,50,m,t,42,1.); (i>4) and mel(s,4,MAJ,86,m,t,34,1.)
        t+=24
    s.save('fruehling',.8,.7)
# ------------------------------------------------ Kapitel 6: Juli, Stromausfall, Eiswagen
def hitze():      # traege Hitze: Bass, Vibrafon, Rassel. A-Dorisch, 86
    s=Song(86); s.inst(0,BASS,84,64,40); s.inst(1,VIB,70,48,80); s.inst(2,GIT,56,82,60); s.inst(3,KLA,54,72,80); s.inst(9,0,70,64,40); N=20; off=[0,0,3,0]
    for b in range(N): g=off[b%4]; [s.n(0,tj(b*4+q),deg(DOR,33,g+k),d,hu(62)) for q,k,d in ((0,0,1.4),(1.5,4,.5),(2.5,6,.5),(3,4,.9))]; [s.n(1,tj(b*4+q),p,1.6,hu(40)) for q in (1,2.5) for p in ch(DOR,57,g,(0,2,4,6))]; [s.n(2,tj(b*4+q),deg(DOR,57,g+k),.5,hu(34)) for q,k in ((.5,4),(1.5,2),(3.5,0))]
    M=[(4,1.5),(6,.5),(4,2), (3,1),(2,1),(0,2), (3,1.5),(5,.5),(6,1),(5,1), (4,3),(None,1)]; mel(s,3,DOR,69,M,16,44,.95); mel(s,3,DOR,69,M,48,44,.95); drum(s,N,[(q*.5,82,(30 if q%2==0 else 20)) for q in range(8)]); drum(s,N,[(0,36,40),(2,37,30),(3.5,36,26)]); s.save('hitze',.7,.6)
def jagd():      # Rennen gegen die Hitze: Taiko, Pizzicato, Xylofon, Blech. a-Moll, 168
    s=Song(168); s.inst(0,PIZ,90,46,36); s.inst(1,XYL,64,82,40); s.inst(2,TUB,78,64,36); s.inst(3,BR,60,54,50); s.inst(4,TAI,96,64,50); s.inst(5,STR,46,64,70); s.inst(6,KLA,58,74,50); s.inst(9,0,84,64,40); N=80; C=[0,0,5,6,0,0,3,4]
    for b in range(N): g=tief(C[b%8]); [s.n(0,tj(b*4+q*.5,.006),deg(HM,57,g+(0,2,4,2,7,4,2,4)[q]),.25,hu(54+(10 if q%4==0 else 0))) for q in range(8)]; s.n(2,b*4,deg(HM,33,g)+(12 if deg(HM,33,g)<31 else 0),.5,70); s.n(2,b*4+2,deg(HM,33,g+4),.4,56); [s.n(4,b*4+q,p,.5,v) for q,p,v in ((0,38,72),(1.5,38,46),(2,43,58),(3,38,50),(3.5,38,42))]; (b%4==3) and [s.n(3,b*4+q,p,.35,56) for q in (0,1.5,3) for p in ch(HM,57,g)]; (b%16>7) and [s.n(5,b*4,p,3.9,34) for p in ch(HM,57,g)]
    A=[(4,.5),(4,.5),(5,.5),(4,.5),(2,1),(0,1), (4,.5),(4,.5),(5,.5),(4,.5),(7,2), (7,.5),(6,.5),(5,.5),(4,.5),(5,1),(2,1), (6,.5),(5,.5),(4,.5),(3,.5),(4,2), (7,.5),(7,.5),(8,.5),(7,.5),(4,1),(2,1), (9,.5),(8,.5),(7,.5),(6,.5),(7,2), (5,.5),(4,.5),(3,.5),(5,.5),(4,.5),(3,.5),(2,.5),(1,.5), (4,1),(6,1),(4,1),(None,1)]
    for i in range(1,10): mel(s,1,HM,69,A,i*32,52,.4); (i%2==0) and mel(s,6,HM,69,A,i*32,48,.6)
    drum(s,N,[(0,36,56),(.5,42,26),(1,38,40),(1.5,42,26),(2,36,46),(2.5,42,26),(3,38,42),(3.5,42,30)]); s.save('jagd',.55,.5)
JI=[(4,.5),(2,.5),(4,.5),(2,.5),(5,1),(4,1), (3,.5),(1,.5),(3,.5),(1,.5),(4,1),(3,1), (2,.5),(4,.5),(7,.5),(4,.5),(5,.5),(4,.5),(3,.5),(2,.5), (1,1),(4,1),(4,1),(None,1), (4,.5),(2,.5),(4,.5),(2,.5),(5,1),(4,1), (3,.5),(1,.5),(3,.5),(1,.5),(4,1),(3,1), (2,.5),(4,.5),(3,.5),(1,.5),(2,.5),(0,.5),(1,.5),(-3,.5), (0,1),(4,.5),(4,.5),(7,1),(None,1)]; CJ=[0,4,0,4,0,4,0,0]
def eiswagen():      # die Melodie des Eiswagens (eigene): nur Glockenspiel und Spieluhr. C-Dur, 132
    s=Song(132); s.inst(0,MBOX,96,64,30); s.inst(1,GLK,70,64,30); s.inst(2,MBOX,60,64,30)
    for i in range(5): mel(s,0,ION,84,JI,i*32,70,.9); mel(s,1,ION,84,JI,i*32,44,.7); [s.n(2,i*32+b*4+q,p,.5,46) for b in range(8) for q,p in ((0,deg(ION,60,tief(CJ[b]))),(1,deg(ION,60,tief(CJ[b])+2)),(2,deg(ION,60,tief(CJ[b])+4)),(3,deg(ION,60,tief(CJ[b])+2)))]
    s.save('eiswagen',.3,.2)
def flucht():      # dieselbe Melodie als wilde Verfolgungsjagd. C-Dur, 156
    s=Song(156); s.inst(0,XYL,74,46,40); s.inst(1,KLA,66,78,50); s.inst(2,TUB,82,64,36); s.inst(3,PIZ,82,60,40); s.inst(4,TRP,54,40,50); s.inst(5,PIC,48,86,50); s.inst(6,POS,58,84,50); s.inst(9,0,92,64,40); N=56
    for b in range(N): g=tief(CJ[b%8]); s.n(2,b*4,deg(ION,36,g)+(12 if deg(ION,36,g)<31 else 0),.5,70); s.n(2,b*4+2,deg(ION,36,g+4)-(12 if deg(ION,36,g+4)>45 else 0),.4,58); [s.n(3,tj(b*4+q),p,.3,hu(50)) for q in (1,3) for p in ch(ION,60,g)]
    for i in range(7): mel(s,0,ION,72,JI,i*32,60,.5); (i>0) and mel(s,1,ION,60,JI,i*32,52,.7); (i%2==1) and mel(s,4,ION,72,JI,i*32,46,.6); (i>2) and mel(s,5,ION,84,JI,i*32,40,.6); s.n(6,i*32+27,55,.4,60); s.n(6,i*32+27.5,57,.4,60); s.n(6,i*32+28,59,.4,62); s.n(6,i*32+28.5,60,.8,66)
    drum(s,N,[(0,36,58),(.5,38,24),(1,38,48),(1.5,38,24),(2,36,48),(2.5,38,24),(3,38,50),(3.25,38,26),(3.5,38,34)]); s.save('flucht',.5,.45)
def berg():      # hinauf zum Schnee: Streicher steigen, Taiko-Herzschlag. d-Moll nach D-Dur, 84
    s=Song(84); s.inst(0,SLO,64,64,100); s.inst(1,HORN,70,46,90); s.inst(2,TAI,92,64,80); s.inst(3,HARP,66,84,90); s.inst(4,CLO,72,54,80); s.inst(5,AAH,46,70,120); N=24; C=[0,5,2,6,0,3,5,6]
    for b in range(N): g=tief(C[b%8]); v=32+min(b,16); [s.n(0,b*4,p,3.98,v) for p in ch(AEO,50,g)]; s.n(4,b*4,deg(AEO,38,g),3.9,50); [s.n(2,b*4+q,38,.7,vv+b*.5) for q,vv in ((0,56),(.5,36),(2,48),(2.5,32))]; [s.n(3,tj(b*4+q),deg(AEO,50,g+k),1.2,hu(40)) for q,k in ((0,0),(.5,2),(1,4),(1.5,7),(2,9),(2.5,7),(3,4),(3.5,2))]; (b>7) and [s.n(5,b*4,p,3.98,34) for p in ch(AEO,62,g,(0,4))]
    M=[(0,1),(4,2),(3,1), (2,1.5),(1,.5),(0,2), (2,1),(4,2),(5,1), (4,3),(None,1), (7,1.5),(6,.5),(4,2), (5,1),(4,1),(3,2), (2,1),(3,1),(5,2), (6,3),(None,1)]; mel(s,1,AEO,50,M,0,52,1.); mel(s,1,AEO,62,M,32,56,1.); mel(s,1,AEO,62,M,64,58,1.); s.save('berg',.75,.65)
def opfer():      # der schwerste Satz: Klavier allein, dann Streicher. Dieselbe Melodie, langsam. D-Dur, 56
    s=Song(56); s.inst(0,PNO,90,60,90); s.inst(1,SLO,52,64,120); s.inst(2,CLO,66,50,110); s.inst(3,VIO,50,80,110); s.inst(4,HARP,56,84,110); s.inst(5,AAH,40,64,120)
    for i,(m,C) in enumerate(((TH1,[5,3,0,4]),(TH2,[5,3,1,4]),(TH1,[5,3,0,4]),(TH2,[5,3,4,0]))):
        t=i*16; mel(s,0,MAJ,74,m,t,50,1.1)
        for b in range(4): g=tief(C[b]); [s.n(0,tj(t+b*4+q),deg(ION,50,g+k),2.4,hu(34)) for q,k in ((0,0),(1,2),(2,4),(3,2))]; s.n(0,t+b*4,deg(ION,38,g),3.9,38); (i>0) and [s.n(1,t+b*4,p,3.98,30+3*i) for p in ch(ION,50,g)]; (i>2) and [s.n(5,t+b*4,p,3.98,30) for p in ch(ION,62,g,(0,4))]
        (i>0) and mel(s,2,MAJ,50,m,t,40+3*i,1.); (i>1) and mel(s,3,MAJ,74,m,t,42+3*i,1.)
    s.save('opfer',.85,.75)
# ------------------------------------------------ Kapitel 8/9: ohne sie, und dann
def leer():      # Winter ohne Klopfen: Klavier, lauter Pausen. h-Moll-Stimmung, 54
    s=Song(54); s.inst(0,PNO,88,60,110); s.inst(1,SLO,36,64,120); s.inst(2,CLO,54,50,110); N=20
    F=[[(3,2),(4,1),(3,1),(2,3),(None,1)],[(1,2),(2,1),(1,1),(0,3),(None,1)],[(3,2),(4,1),(5,1),(4,3),(None,1)],[(1,4),(None,4)]]
    for i in range(5): mel(s,0,MAJ,74,F[i%4],i*16+(8 if i else 0)*0,44,1.3)
    for b in range(0,N,2): g=tief((5,3,1,5)[b//2%4]); [s.n(1,b*4,p,7.95,26) for p in ch(ION,50,g)]; s.n(0,b*4,deg(ION,38,g),7,36); s.n(0,b*4+4,deg(ION,50,g+2),4,30); (b>7) and s.n(2,b*4,deg(ION,38,g),7.9,36)
    s.save('leer',.88,.8)
def sturm():      # Fieber und Schneesturm: tiefes Grollen, Zittern. 72
    s=Song(72); s.inst(0,TREM,60,64,90); s.inst(1,CB,84,64,60); s.inst(2,TIM,80,64,80); s.inst(3,CLO,72,54,80); s.inst(4,SHA,60,76,120); N=20
    for b in range(N): g=(0,0,5,4)[b%4]; [s.n(0,b*4,p,3.98,hu(36)) for p in ch(AEO,62,tief(g))]; s.n(1,b*4,deg(AEO,38,tief(g)),3.9,60); s.n(3,b*4,deg(AEO,38,tief(g))+12,1.9,48); s.n(3,b*4+2,deg(AEO,50,tief(g)+1),1.9,44); [s.n(2,b*4+q*.25,38,.24,24+q*2.4) for q in range(8,16)] if b%4==3 else s.n(2,b*4,38,1,50)
    mel(s,4,MIN,74,TH1,16,40,1.05); mel(s,4,MIN,74,TH2,48,40,1.05); s.save('sturm',.8,.7)
def still():      # nur Wasser: einzelne Toene, viel Luft. 50
    s=Song(50); s.inst(0,PNO,84,60,120); s.inst(1,SLO,34,64,120); N=20
    for b in range(0,N,2): g=tief((5,3,0,4,5)[b//2%5]); [s.n(1,b*4,p,7.95,26) for p in ch(ION,50,g,(0,4))]; [s.n(0,tj(b*4+q),deg(MAJ,74,k),4,hu(36,3)) for q,k in ((0,(3,2,2,1,0)[b//2%5]),(4.5,(4,1,0,2,2)[b//2%5]))]
    s.save('still',.9,.85)
def hoffnung():      # Auswringen und warten: Pizzicato und Harfe, waechst, bleibt auf der Dominante. D-Dur, 100
    s=Song(100); s.inst(0,PIZ,80,46,50); s.inst(1,HARP,72,80,80); s.inst(2,CLO,66,54,80); s.inst(3,SLO,46,64,100); s.inst(4,GLK,46,84,80); s.inst(5,KLA,54,72,80); N=40; C=[5,3,0,4,5,3,1,4]
    for b in range(N): g=tief(C[b%8]); v=min(b,24); [s.n(0,tj(b*4+q*.5),deg(ION,50,g+(0,4,2,4,7,4,2,4)[q]),.3,hu(38+v*.6+(6 if q==0 else 0))) for q in range(8)]; s.n(2,b*4,deg(ION,38,g),3.6,44+v*.4); (b>7) and [s.n(3,b*4,p,3.98,26+v*.5) for p in ch(ION,50,g)]; (b>15) and [s.n(1,tj(b*4+q),deg(ION,62,g+k),1.2,hu(38)) for q,k in ((0,0),(1,2),(2,4),(3,7))]
    H=[(3,1),(4,.5),(3,.5),(2,2), (None,4), (3,1),(4,.5),(5,.5),(4,2), (None,4)]; [mel(s,5 if i%2 else 4,MAJ,74 if i%2==0 else 62,H,16+i*16,42,1.) for i in range(9)]; s.save('hoffnung',.75,.65)
def schluss():      # neue Familie, neuer Sommer: das Schlaflied als froehlicher Marsch. D-Dur, 116
    s=Song(116); s.inst(0,PIZ,86,46,46); s.inst(1,KLA,68,74,60); s.inst(2,TUB,68,64,40); s.inst(3,MBOX,64,40,80); s.inst(4,FLO,56,84,70); s.inst(5,SLO,42,64,90); s.inst(9,0,82,64,46)
    CC=CT1+CT2; t=0
    for i in range(4):
        for b in range(8): g=tief(CC[b]); T=t+b*4; s.n(2,T,deg(ION,38,g),.6,62); s.n(2,T+2,deg(ION,38,g+4)-(12 if deg(ION,38,g+4)>47 else 0),.5,50); [s.n(0,tj(T+q),p,.35,hu(48)) for q in (1,3) for p in ch(ION,62,g)]; [s.n(0,tj(T+q),deg(ION,62,g+k),.3,hu(38)) for q,k in ((.5,4),(2.5,4),(3.5,2))]; (i>1) and [s.n(5,T,p,3.95,30) for p in ch(ION,50,g)]
        for j,m in enumerate((TH1,TH2)): (i>0) and mel(s,1 if i!=2 else 4,MAJ,62 if i!=2 else 74,m,t+j*16,56,.8); (i in (0,3)) and mel(s,3,MAJ,74,m,t+j*16,50,.9); (i==3) and mel(s,4,MAJ,74,m,t+j*16,44,.9)
        t+=32
    drum(s,32,[(0,36,44),(1,76,30),(1.5,77,20),(2,36,34),(3,76,30),(3.5,83,24)]); s.n(0,t,62,1,60); s.n(0,t,66,1,60); s.n(0,t,69,1,60); s.n(2,t,38,1,66); s.n(3,t,86,2,56); s.save('schluss')
def ende():      # letztes Bild: Album zu
    s=Song(118); s.inst(0,MBOX,90,60,100); s.inst(1,HARP,80,70,100); s.inst(2,SLO,50,64,120); mel(s,0,MAJ,74,TH2,0,54,1.1)
    for b,g in enumerate(CT2): g=tief(g); [s.n(1,tj(b*4+q),deg(ION,50,g+k),1.8,hu(44)) for q,k in ((0,0),(.5,2),(1,4),(1.5,7),(2,4),(2.5,2))]; [s.n(2,b*4,p,3.98,32) for p in ch(ION,50,g)]
    s.n(1,16,38,5,50); [s.n(1,16+.12*i,p,5,46) for i,p in enumerate((50,57,62,66,69,74))]; s.n(0,16.8,86,4,50); s.save('ende',.8,.75)
# ------------------------------------------------ kurze Einwuerfe
def x_titel():      # Titelkarte: Glockenspiel-Aufgang und Schlussakkord mit Schellen
    s=Song(132); s.inst(0,GLK,84,54,70); s.inst(1,PIZ,92,64,50); s.inst(2,MBOX,80,74,70); s.inst(3,TUB,70,64,50); s.inst(4,FLO,60,80,80); s.inst(9,0,92,64,60)
    for i,p in enumerate((74,78,81,86)): s.n(0,i*.5,p,.5,66+i*4); s.n(1,i*.5,p-24,.4,70); s.n(2,i*.5,p,.5,60)
    [s.n(9,q*.5,83,.2,50+q*4) for q in range(5)]
    for p in (62,66,69,74,78): s.n(1,2.25,p,.8,80)
    for p in (86,90,93): s.n(0,2.25,p,2.5,74); s.n(2,2.25,p,2.5,60)
    s.n(3,2.25,38,.8,76); s.n(4,2.25,86,1.6,60); s.n(9,2.25,83,.2,84); s.n(9,2.25,49,1,40); s.save('x_titel',.6,.5)
def x_fail():      # Posaune: waa waa waaa
    s=Song(112); s.inst(0,57,104,64,60); s.inst(1,TUB,80,64,50)
    for t,p,d in ((0,58,.7),(.8,57,.7),(1.6,56,.7),(2.4,55,2.2)): s.n(0,t,p,d,86); s.n(1,t,p-24,d,64)
    s.save('x_fail',.6,.5)
def x_traurig():      # der Toaster weint: einzelne Geige
    s=Song(72); s.inst(0,VIO,100,64,90); mel(s,0,AEO,74,[(4,.7),(3,.35),(2,.7),(1,.35),(0,1.6)],0,80,1.05); s.save('x_traurig',.7,.6)
def x_geige():      # Kratzer: Geigen rutschen in die Hoehe
    s=Song(120); s.inst(0,TREM,104,64,80); s.inst(1,STR,90,64,80); [s.n(0,i*.09,74+i,.12,60+i*4) for i in range(12)]; [s.n(1,1.1,p,.9,92) for p in (86,87,92)]; s.save('x_geige',.7,.6)
def x_grusel():      # tiefer Schreck: Celli, Pauke, Chor
    s=Song(60); s.inst(0,CLO,104,54,90); s.inst(1,TIM,100,64,90); s.inst(2,CHO,80,64,120); s.inst(3,PNO,96,64,90); [s.n(0,0,p,3.4,84) for p in (38,39,45)]; s.n(1,0,38,2,92); [s.n(2,0,p,3.2,60) for p in (57,58,62)]; [s.n(3,0,p,3.4,84) for p in (26,27,38)]; s.sw(2,0,3,127,50); s.save('x_grusel',.85,.8)
def x_chor():      # Engelschor: der Eiswagen erscheint
    s=Song(80); s.inst(0,AAH,108,64,120); s.inst(1,HARP,84,70,100); s.inst(2,GLK,60,50,90); [s.n(0,0,p,3.6,84) for p in (60,64,67,72,76)]; [s.n(1,i*.09,p,2,60) for i,p in enumerate((60,64,67,72,76,79,84,88))]; [s.n(2,.8+i*.12,p,1.5,50) for i,p in enumerate((84,88,91,96))]; s.save('x_chor',.85,.8)
def x_chor2():      # leiser Chor: Mama ist wieder da
    s=Song(70); s.inst(0,OOH,96,64,120); s.inst(1,MBOX,84,64,110); [s.n(0,0,p,4,64) for p in (62,66,69,74)]; mel(s,1,MAJ,74,[(3,1),(4,.5),(3,.5),(2,1),(1,1),(0,2)],0,56,1.1); s.save('x_chor2',.85,.8)
def x_koto():      # Koto-Lauf: die Sage beginnt
    s=Song(100); s.inst(0,KOTO,110,64,90); [s.n(0,i*.085,deg([0,2,5,7,9],50,i),2.2,60+i*3) for i in range(11)]; s.n(0,1.15,74,2.4,90); s.n(0,1.15,62,2.4,70); s.save('x_koto',.75,.7)
def x_held():      # Heldenmusik fuers Eisessen: "to save it"
    s=Song(108); s.inst(0,TRP,104,50,70); s.inst(1,POS,84,78,70); s.inst(2,TIM,96,64,70); s.inst(3,BR,80,64,70)
    for t,p,d in ((0,67,.33),(.33,67,.33),(.66,67,.34),(1,72,1.),(2,76,.5),(2.5,72,.5),(3,79,2)): s.n(0,t,p,d*.95,88); s.n(1,t,p-12,d*.95,70)
    [s.n(3,3,p,2,74) for p in (60,64,67)]; s.n(2,1,48,.8,84); s.n(2,3,48,1.5,90); s.save('x_held',.7,.6)
G_={k:v for k,v in list(globals().items()) if callable(v) and getattr(v,'__code__',None) and v.__code__.co_argcount==0 and k in re.findall(r'^def (\w+)\(\):',open(os.path.abspath(__file__)).read(),re.M)}
for k in (sys.argv[1:] or G_): G_[k]()
