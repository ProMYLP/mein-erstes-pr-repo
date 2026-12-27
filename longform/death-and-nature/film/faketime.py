# Vorlaeufige Zeiten (geschaetzt), damit Szenen schon gebaut werden koennen, bevor die Stimme fertig ist
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,re,sys; sys.path.insert(0,ROOT+'/gold'); from script import S; from pausen import PAD,ENDE
t=.35; L=[]
for i,p,x in S:
    p=PAD.get(i,p); t+=p; W=x.split(); w=[]; t0=t
    for q in W:
        d=.10+.052*len(re.sub(r'\W','',q)); w.append([q,round(t,2),round(t+d,2)]); t+=d+(.28 if q[-1] in '.?!' else .16 if q[-1]==',' else .02)
    t=w[-1][2]; L.append(dict(id=i,p=p,t0=round(t0,2),t1=round(t,2),w=w))
json.dump(dict(lines=L,end=round(t+ENDE,2)),open(ROOT+'/film/web/timing.json','w')); print(len(L),'Zeilen, Ende',round(t+ENDE),'s')
