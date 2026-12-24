# Liest aus den Szenen, wann Schilder, Schriften, Blasen und Stempel aufspringen -> einblend.json [[zeit, art, text, einstellung]]
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,json; P=ROOT+'/film/'; T=json.load(open(P+'web/timing.json')); L={l['id']:l for l in T['lines']}; SH={s['at']:s for s in json.load(open(P+'web/shots.json'))}
def at(a):
    m=re.match(r"^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$",a); l=L[m[1]]; o=float(m[4] or 0); return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+o
out=[]
def zu(s,i):      # passende Klammer
    d=0; q=None
    for k in range(i,len(s)):
        c=s[k]
        if q:
            if c==q and s[k-1]!='\\': q=None
            continue
        if c in '\'"`': q=c
        elif c in '([{': d+=1
        elif c in ')]}':
            d-=1
            if d==0: return k
    return len(s)-1
for n in range(1,6):
    for l in open(P+f'web/shots{n}.js'):
        m=re.match(r"sh\('([^']+)',",l)
        if not m or m[1] not in SH: continue
        a=m[1]; S=SH[a]
        for f in re.finditer(r"\b(tag|txt|Z\.bubble|R\.talk|K\.stamp|card|R\.name|K\.arrow|K\.cross|X\.think|K\.tick|M\.marmor|M\.latein|Q\.gauge)\(c,",l):
            j=zu(l,f.end()-3); body=l[f.end():j]; tx=re.match(r"\s*(?:'((?:[^'\\]|\\.)*)'|\"([^\"]*)\")",body); tx=(tx[1] or tx[2] or '') if tx else ''
            k=re.search(r"q\.(on\('([^']+)'\)|t)\s*([+-]\s*\d*\.?\d+)?",body)
            if not k: t=S['t0']; w='?'
            else: t=(at(k[2]) if k[2] else S['t0'])-float((k[3] or '0').replace(' ','')); w=(k[2] or 't')+(k[3] or '')
            out.append([round(t,2),f[1].split('.')[-1],tx[:30],a,w])
out.sort(key=lambda x:x[0]); json.dump(out,open(P+'einblend.json','w'))
for o in out: print(*o,sep='|')
