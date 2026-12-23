# Eigene, leise mittelalterliche Musik: selbst komponiert, gespielt mit FluidSynth (FluidR3_GM, MIT).  music.py [stueck ...]
import sys,os,struct,subprocess,random
D=os.path.dirname(os.path.abspath(__file__))+'/mus/'; TPB=480
def vlq(n):
    b=[n&127]; n>>=7
    while n: b.insert(0,(n&127)|128); n>>=7
    return bytes(b)
class Song:
    def __init__(s,bpm): s.bpm=bpm; s.tr={}; s.pr={}
    def inst(s,ch,prog,vol=90,pan=64,rev=60): s.pr[ch]=(prog,vol,pan,rev)
    def n(s,ch,t,p,d,v=70): s.tr.setdefault(ch,[]).append((t,p,d,v))       # Zeit/Dauer in Schlaegen
    def save(s,name):
        tk=[b'\x00\xff\x51\x03'+struct.pack('>I',int(6e7/s.bpm))[1:]+b'\x00\xff\x2f\x00']
        for ch,ns in s.tr.items():
            pr,vol,pan,rev=s.pr[ch]; e=[(0,0,bytes([0xC0|ch,pr])),(0,0,bytes([0xB0|ch,7,vol])),(0,0,bytes([0xB0|ch,10,pan])),(0,0,bytes([0xB0|ch,91,rev]))]
            if ch==9: e=[(0,0,bytes([0xB9,7,vol])),(0,0,bytes([0xB9,91,rev]))]
            for t,p,d,v in ns: a=max(0,int(t*TPB)); b=max(a+30,int((t+d)*TPB)); e+=[(a,2,bytes([0x90|ch,p,max(1,min(127,int(v)))])),(b,1,bytes([0x80|ch,p,0]))]
            e.sort(key=lambda x:(x[0],x[1])); o=b''; last=0
            for a,_,m in e: o+=vlq(a-last)+m; last=a
            tk.append(o+b'\x00\xff\x2f\x00')
        with open(D+name+'.mid','wb') as f:
            f.write(b'MThd'+struct.pack('>IHHH',6,1,len(tk),TPB)); [f.write(b'MTrk'+struct.pack('>I',len(t))+t) for t in tk]
        subprocess.run(['fluidsynth','-ni','-g','0.6','-r','48000','-o','synth.reverb.active=1','-o','synth.reverb.room-size=0.62','-o','synth.reverb.level=0.55','-F',D+name+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',D+name+'.mid'],check=True,capture_output=True); print(name,flush=True)
DOR=[0,2,3,5,7,9,10]; MIX=[0,2,4,5,7,9,10]; AEO=[0,2,3,5,7,8,10]; ION=[0,2,4,5,7,9,11]
deg=lambda sc,root,k: root+12*(k//7)+sc[k%7]
R=random.Random(1314); hum=lambda v,q=7: v+R.uniform(-q,q); tj=lambda t,q=.012: t+R.uniform(-q,q)
GIT,HARP,REC,DUL,FID,BAG,CELLO,OBOE,PAN=24,46,74,15,110,109,42,68,75
def pluck(s,ch,sc,root,prog,bars,pat,t0=0,v=62,bpb=4):     # Akkordzupfen: prog = Stufen je Takt, pat = [(Schlag, Akkordton)]
    for b in range(bars):
        g=prog[b%len(prog)]; ct=[g,g+2,g+4,g+7,g+9,g+11]
        for q,i in pat:
            if q<bpb: s.n(ch,tj(t0+b*bpb+q),deg(sc,root,ct[i]),1.6,hum(v+(8 if q==0 else 0)))
def mel(s,ch,sc,root,notes,t0,v=66,leg=.95):               # notes=[(Stufe|None,Dauer)]
    t=t0
    for k,d in notes:
        if k is not None: s.n(ch,tj(t,.008),deg(sc,root,k),d*leg,hum(v))
        t+=d
    return t
P8=[(0,0),(.5,2),(1,3),(1.5,2),(2,1),(2.5,2),(3,3),(3.5,2)]; P6=[(0,0),(.5,2),(1,3),(1.5,4),(2,3),(2.5,2)]; PS=[(0,0),(1,2),(2,3),(3,2)]
def drum(s,bars,pat,bpb=4,t0=0):
    for b in range(bars):
        for q,k,v in pat: s.n(9,tj(t0+b*bpb+q,.006),k,.2,hum(v,5))
def schelm():      # neugierig, schelmisch: Laute + Blockfloete, d-dorisch, 3/4
    s=Song(112); s.inst(0,GIT,88,50); s.inst(1,REC,66,80,80); s.inst(2,CELLO,58,64); s.inst(9,0,56,64,40); N=48; prog=[0,0,6,6,0,0,4,4]; pluck(s,0,DOR,50,prog,N,P6,v=60,bpb=3)
    A=[(7,1),(8,.5),(9,.5),(8,1),(7,1),(6,1),(4,1),(6,1.5),(5,.5),(6,1),(4,3)]; B=[(11,1),(10,.5),(9,.5),(8,1),(9,1.5),(8,.5),(7,1),(8,1),(6,1),(4,1),(7,3)]; C=[(4,.5),(5,.5),(6,1),(7,1),(8,1),(9,2),(8,.5),(7,.5),(6,1),(5,1),(4,3)]
    for i,m in enumerate([None,A,B,None,C,B,None,A,B,None,C,A]):
        if m: mel(s,1,DOR,62,m,i*12,58)
    for b in range(N): s.n(2,b*3,deg(DOR,38,prog[b%8]),2.7,46)
    drum(s,N,[(0,41,38),(2,64,24)],3); s.save('schelm')
def martin():      # froehlicher Dorftanz, g-mixolydisch
    s=Song(126); s.inst(0,DUL,72,46); s.inst(1,REC,70,82,70); s.inst(2,GIT,84,60); s.inst(3,BAG,18,64); s.inst(9,0,66,64,40); N=36; prog=[0,0,3,0,0,6,3,0]; pluck(s,2,MIX,43,prog,N,[(0,0),(1,3),(1.5,2),(2,1),(3,3),(3.5,2)],v=62)
    A=[(7,.5),(8,.5),(9,1),(9,.5),(8,.5),(7,1),(10,.5),(9,.5),(8,1),(8,.5),(7,.5),(6,1)]; B=[(11,1),(9,.5),(10,.5),(11,1),(9,1),(10,.5),(9,.5),(8,.5),(6,.5),(7,2)]; C=[(4,.5),(4,.5),(5,.5),(6,.5),(7,1),(9,1),(8,.5),(7,.5),(6,.5),(5,.5),(7,2)]
    for i,m in enumerate([None,A,B,A,B,None,C,B,A,B,C,B,None,A,B,A,B]): 
        if m: mel(s,1,MIX,67,m,i*8,60); mel(s,0,MIX,55,m,i*8,34)
    drum(s,N,[(0,41,46),(1.5,41,28),(2,43,38),(1,54,20),(3,54,22)]); s.save('martin')
def haus():        # gemuetlich, langsam gezupft, c-ionisch
    s=Song(84); s.inst(0,HARP,80,54); s.inst(1,OBOE,40,78,80); s.inst(2,CELLO,52,60,80); N=36; prog=[0,4,5,3,0,4,3,4]; pluck(s,0,ION,48,prog,N,P8,v=52)
    A=[(4,2),(5,1),(4,1),(2,3),(None,1),(7,2),(6,1),(5,1),(4,4)]; B=[(9,2),(8,1),(7,1),(5,3),(None,1),(5,1),(4,1),(2,1),(1,1),(0,4)]
    for i,m in enumerate([None,A,B,None,A,B,None,A,B]): 
        if m: mel(s,1,ION,60,m,i*16,54)
    for b in range(N): s.n(2,b*4,deg(ION,36,prog[b%8]),3.8,44)
    s.save('haus')
def nacht():       # still, Nacht: Harfe, tiefe Liegetoene, a-aeolisch
    s=Song(66); s.inst(0,HARP,78,50,90); s.inst(1,PAN,44,80,100); s.inst(2,CELLO,56,64,90); N=26; prog=[0,5,3,4,0,2,5,4]; pluck(s,0,AEO,45,prog,N,[(0,0),(1,2),(2,3),(2.5,4),(3,3)],v=46)
    A=[(7,3),(8,1),(9,2),(7,2),(5,3),(4,1),(4,4)]; B=[(11,3),(9,1),(8,2),(7,2),(6,1),(7,1),(4,2),(7,4)]
    for i,m in enumerate([None,A,B,None,A,B]): 
        if m: mel(s,1,AEO,57,m,i*16,48)
    for b in range(N): s.n(2,b*4,deg(AEO,33,prog[b%8]),3.9,40); s.n(2,b*4,deg(AEO,33,prog[b%8]+4),3.9,30)
    s.save('nacht')
def fest():        # Weihnachtstanz, d-dorisch, 6/8, Dudelsack, Fidel, Trommel
    s=Song(150); s.inst(0,GIT,82,50); s.inst(1,REC,72,84,70); s.inst(2,FID,54,40,70); s.inst(3,BAG,26,64,60); s.inst(9,0,84,64,50); N=72; prog=[0,0,6,6,0,0,4,0]; pluck(s,0,DOR,50,prog,N,[(0,0),(1,3),(1.5,2),(2,3),(2.5,2)],v=64,bpb=3)
    A=[(7,1),(7,.5),(8,.5),(9,1),(9,.5),(8,.5),(7,.5),(8,.5),(9,1),(8,.5),(7,.5),(6,1),(4,1),(6,1.5),(5,.5),(4,1)]; A=[(7,1),(7,.5),(8,.5),(9,1),(8,1),(8,.5),(7,.5),(6,1),(6,1),(6,.5),(7,.5),(8,1),(7,2),(None,1)]; B=[(11,1),(11,.5),(10,.5),(9,1),(10,1),(10,.5),(9,.5),(8,1),(9,1),(8,.5),(7,.5),(6,1),(7,2),(None,1)]
    L=[None,A,A,B,B,A,A,B,B,A,A,B,B,A,A,B,B,A]
    for i,m in enumerate(L):
        if m: mel(s,1,DOR,62,m,i*12,64,.9); (i>2) and mel(s,2,DOR,50,m,i*12,46,.95)
    for b in range(0,N,4): s.n(3,b*3,50,11.6,40); s.n(3,b*3,57,11.6,34)
    drum(s,N,[(0,41,58),(1,54,26),(2,43,42),(2.5,54,24)],3); s.save('fest')
def frost():       # Januar: duenn, kalt, e-dorisch, Hackbrett hoch
    s=Song(92); s.inst(0,DUL,62,46,90); s.inst(1,REC,46,82,95); s.inst(2,CELLO,60,64,80); s.inst(9,0,44,64,50); N=40; prog=[0,0,3,6,0,2,6,0]; pluck(s,0,DOR,64,prog,N,[(0,0),(1,2),(1.5,3),(2.5,2),(3,1)],v=40)
    A=[(4,2),(5,1),(6,1),(7,3),(6,1),(5,2),(3,2),(4,4)]; B=[(8,2),(7,1),(6,1),(4,3),(5,1),(6,1),(5,1),(3,1),(1,1),(4,4)]
    for i,m in enumerate([None,A,None,B,None,A,B,None,A,B]): 
        if m: mel(s,1,DOR,64,m,i*16,46)
    for b in range(N): s.n(2,b*4,deg(DOR,40,prog[b%8]),3.9,46)
    drum(s,N,[(0,41,36),(2.5,41,22)]); s.save('frost')
def joan():        # Abschied: sehr sparsam, Harfe und Cello, d-aeolisch
    s=Song(56); s.inst(0,HARP,84,56,105); s.inst(1,CELLO,74,70,95); N=20; prog=[0,5,2,6,0,3,4,4]; pluck(s,0,AEO,50,prog,N,[(0,0),(1,2),(2,3),(3,2)],v=46)
    A=[(7,3),(6,1),(5,3),(4,1),(2,2),(3,2),(4,4)]; B=[(9,3),(8,1),(7,2),(6,2),(5,2),(3,2),(4,2),(1,2)]; C=[(2,3),(3,1),(4,2),(5,2),(4,3),(3,1),(0,4)]
    for i,m in enumerate([None,A,B,C,A]): 
        if m: mel(s,1,AEO,50,m,i*16,52,1.02)
    s.save('joan')
def lenz():        # Fruehling: hell, steigert sich, d-ionisch
    s=Song(108); s.inst(0,GIT,88,50); s.inst(1,REC,72,80,80); s.inst(2,HARP,66,70,80); s.inst(3,FID,46,44,80); s.inst(4,CELLO,60,64); s.inst(9,0,60,64,40); N=52; prog=[0,4,5,3,0,4,3,0]; pluck(s,0,ION,50,prog,N,P8,v=60); pluck(s,2,ION,62,prog,N-8,[(0,0),(1,2),(2,3),(3,4)],32,v=44)
    A=[(4,1),(5,.5),(6,.5),(7,2),(8,1),(7,.5),(6,.5),(4,2),(5,1),(6,.5),(7,.5),(8,1),(6,1),(7,4)]; B=[(9,1),(9,.5),(10,.5),(11,2),(9,1),(8,.5),(7,.5),(8,2),(7,1),(5,.5),(6,.5),(7,1),(8,1),(7,4)]
    for i,m in enumerate([None,A,B,A,B,None,A,B,A,B,A,B,A]): 
        if m: mel(s,1,ION,62,m,i*16,62); (i>2) and mel(s,3,ION,50,m,i*16,40)
    for b in range(N): s.n(4,b*4,deg(ION,38,prog[b%8]),3.8,48)
    drum(s,N-12,[(0,41,44),(2,43,34),(1,54,18),(3,54,20),(3.5,54,16)],4,48); s.save('lenz')
def regen():       # Schluss: drohend, tiefer Bordun, d-phrygisch angehaucht
    s=Song(72); s.inst(0,CELLO,78,58,85); s.inst(1,CELLO,64,72,85); s.inst(2,HARP,60,50,95); s.inst(9,0,76,64,60); N=30; prog=[0,0,5,5,3,3,4,4]
    for b in range(N): g=prog[b%8]; s.n(0,b*4,deg(AEO,38,g),4.02,50); s.n(1,b*4,deg(AEO,50,g+2),4.02,34); s.n(1,b*4+2,deg(AEO,50,g+4),2.02,32); [s.n(2,tj(b*4+q),deg(AEO,62,g+k),1.4,hum(36)) for q,k in ((0,0),(1.5,4),(3,2))]
    drum(s,N,[(0,41,54),(.5,41,28),(2.5,41,34)]); s.save('regen')
A={f.__name__:f for f in (schelm,martin,haus,nacht,fest,frost,joan,lenz,regen)}
if __name__=='__main__':
    for k in (sys.argv[1:] or A): A[k]()
