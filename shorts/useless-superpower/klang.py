# sucht laengere Halbton-Reibungen (moegliche falsche Toene) in noten.json
import json; S=json.load(open('st/noten.json')); N='C C# D Eb E F F# G Ab A Bb B'.split(); nm=lambda p:N[p%12]+str(p//12-1)
ev=[(t,t+d,p,s) for s,v in S.items() if s not in('kit',) for t,p,d,_ in v if d>=.22]; out={}
for i,a in enumerate(ev):
    for b in ev[i+1:]:
        if abs(a[2]-b[2]) in (1,13,25) :
            o=min(a[1],b[1])-max(a[0],b[0])
            if o>.2: out.setdefault((round(max(a[0],b[0]),1),nm(a[2]),nm(b[2])),[]).append((a[3],b[3],round(o,2)))
for k in sorted(out): print(k,out[k])
print(len(out),'Stellen')
