# srt.py  Untertitel aus den Wortzeiten -> out/captions-en.srt (hoechstens 2 Zeilen zu 42 Zeichen)
import json,os,re,sys; P=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,P); from script import S
T={l['id']:l for l in json.load(open(P+'web/timing.json'))['lines']}; C=[]
def wrap(t):
    if len(t)<=42: return t
    b=min((abs(len(t[:m.start()])-len(t[m.end():]))+(0 if t[m.start()-1] in ',.?!' else 6),m.start()) for m in re.finditer(' ',t)); return t[:b[1]]+'\n'+t[b[1]+1:]
for s in S:
    l=T[s[0]]; W=[w for w in s[2].split()]; w=l['w']; assert len(W)==len(w),(s[0],len(W),len(w)); cur=[]; k0=0
    for k,x in enumerate(W):
        cur.append(x); t=' '.join(cur); rest=' '.join(W[k+1:]); end=x[-1] in '.?!'
        m=re.match(r'.*?[.?!](?= |$)',rest); satz=len(m.group(0)) if m else len(rest); passt=len(t)+1+satz<=78; kurz=w[k][2]-w[k0][1]<1.15
        if not rest or (end and len(t)>=18 and len(rest)>=12 and not (kurz and passt)) or (x[-1]==',' and len(t)>=38 and not (passt and satz<24)) or len(t)+1+len(W[k+1])>78: C.append([w[k0][1],w[k][2] if k+1<len(W) else l['t1'],t]); cur=[]; k0=k+1
for i,c in enumerate(C):
    n=C[i+1][0] if i+1<len(C) else c[1]+1.5; c[1]=min(max(c[1]+.15,c[0]+1.0),n-.04) if n-c[1]>.6 else n-.04
f=lambda t: f'{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(round(t%1*1000))%1000:03}'
os.makedirs(P+'out',exist_ok=True)
for c in C:
    for x,y in (('nineteen twenty-three','1923'),('nineteen thirty-three','1933'),('nineteen thirty-four','1934'),('nineteen thirty-eight','1938'),('nineteen sixty-nine','1969'),('nineteen eighty-seven','1987'),('nineteen ninety-four','1994'),('twenty-first of April','21st of April'),('twenty thousand pounds','20,000 pounds'),('fifty-three years','53 years'),('seventy-two','72'),('seventy-nine','79'),('forty-two to one','42 to 1')): c[2]=c[2].replace(x,y)
open(P+'out/captions-en.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{wrap(t)}\n' for i,(a,b,t) in enumerate(C)))
print(len(C),'Untertitel, laengste Zeile',max(len(z) for *_,t in C for z in wrap(t).split('\n')),'kuerzeste',round(min(b-a for a,b,_ in C),2),'s, schnellste',round(max(len(t)/(b-a) for a,b,t in C),1),'Zeichen/s')
