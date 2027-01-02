# Passt die Musik? Laengen, Ueberschneidungen:  python3 musikpruef.py s1
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,json,wave
for k in sys.argv[1:]:
    K=ROOT+'/portrait/'+k+'/'; T=json.load(open(K+'web/timing.json')); END=T['end']; import re
    L={l['id']:l for l in T['lines']}
    def at(s):
        m=re.match(r'^([a-z]+\d+)(?::(\d+)|(>))?([+-]?\d*\.?\d+)?$',s); l=L[m[1]]; t=l['w'][int(m[2])][1] if m[2] else l['t1'] if m[3] else l['t0']; return t+float(m[4] or 0)
    S=[]
    def music(n,a,b,off,lu,fi=.05,fo=.6): S.append((a,b,n,off,lu))
    exec(open(K+'mix_m.py').read()); S.sort(); e=0; lu=json.load(open(K+'mus/lu.json'))
    for a,b,n,off,l in S:
        w=wave.open(K+f'mus/{n}.wav'); d=w.getnframes()/w.getframerate(); p=[]
        if off+b-a>d-.3: p.append(f'ZU KURZ ({d:.1f}s, gebraucht {off+b-a:.1f})')
        if a<e-.12: p.append('UEBERSCHNEIDUNG')
        if n not in lu: p.append('fehlt in lu.json')
        print(f'{k} {a:6.1f}-{b:6.1f} {n:10s} ab {off:5.1f}',*p); e=b
