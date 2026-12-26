# Eigene Musik fuer den Eiszapfen-Film: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,struct,subprocess,random,json,re
D=ROOT+'/film/mus/'; TPB=480; os.makedirs(D,exist_ok=True)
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
