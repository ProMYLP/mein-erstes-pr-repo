# Prueft: liegt jeder Ausloeser q.on('zeile:wort') innerhalb seiner Szene?  Meldet alle, die davor oder danach liegen
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,json; P=ROOT+'/film/'; T=json.load(open(P+'web/timing.json')); L={l['id']:l for l in T['lines']}; S=json.load(open(P+'web/shots.json')); E={s['at']:(s['t0'],(S[i+1]['t0'] if i+1<len(S) else T['end'])) for i,s in enumerate(S)}
def at(a):
    m=re.match(r"^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$",a); l=L[m[1]]; o=float(m[4] or 0)
    if m[2] and int(m[2])>=len(l['w']): return None
    return (l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0'])+o
n=0
for k in range(1,6):
    for z in open(P+f'web/shots{k}.js'):
        m=re.match(r"(?:sh|intro|insult|lesson|tally)\('([^']+)',",z)
        if not m: continue
        if m[1] not in E: print('nicht in Liste',m[1]); continue
        a,b=E[m[1]]
        for w in sorted(set(re.findall(r"'([a-z]\d+:\d+)'",z))|set(re.findall(r"on\('([^']+)'\)",z))):
            if w==m[1]: continue
            t=at(w); n+=1
            if t is None: print('!!',m[1],w,'Wort fehlt'); continue
            if t<a-.36 or t>b-.02:
                i=w.split(':'); word=L[i[0]]['w'][int(i[1])][0] if len(i)>1 else ''
                print(f"{m[1]} ({a:.2f}-{b:.2f})  {w} '{word}' {t:.2f}  {'zu frueh' if t<a else 'zu spaet'} {t-a:+.2f}")
print(n,'Ausloeser')
