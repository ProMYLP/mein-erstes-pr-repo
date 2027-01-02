# Legt fuer einen Hochkant-Short die Tonmischung an (Werkzeug und Klangnamen aus dem Film, eigene Musikliste mix_m.py und Orte mix_amb2.py)
#   python3 tonbau.py <short> <film>      danach: cd <short>; python3 mix.py
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,re,os
P=ROOT+'/'; k,film=sys.argv[1:3]; Z=P+f'portrait/{k}/'; Q=P+'longform/'+film+'/film/'
def neu(n,t): open(Z+n,'w').write(t)
l=open(Q+'mixlib.py').read(); a=f"P='{P}{film}/'"; assert a in l,'Pfad in mixlib'; neu('mixlib.py',l.replace(a,f"P='{Z}'"))
m=open(Q+'mix.py').read(); z=[]
for s in m.splitlines():
    if re.match(r"^mw\('x_titel",s): s='# Titelkarte entfaellt'
    if s.startswith('dbv=lambda'): s='exec(open(P+"mix_abo.py").read())\n'+s
    z.append(s)
neu('mix.py','\n'.join(z)+'\n')
A=open(Q+'mix_amb.py').read(); A=re.sub(r"(?m)^AB=\{.*\}$","AB={}; exec(open(P+'mix_ort.py').read())",A); assert 'mix_ort' in A; neu('mix_amb.py',A)
e=open(Q+'mix_end.py').read(); neu('mix_end.py',e)
if os.path.exists(Q+'mix_cut.py'): neu('mix_cut.py',open(Q+'mix_cut.py').read())
neu('mix_abo.py','''# Klaenge nur fuer Shorts: Abo-Knopf und Schluss-Karte
SF.update(
 klickabo=lambda t,v,n: (V(364922 if '364922' in ALL else 264154,-18+v,t-.01,*((0,.2) if '364922' in ALL else (.05,.36))),play(t,thud(.18,110),-16+v),play(t+.02,tick(1700),-16+v),play(t+.09,bell(passend(88,t),1.8),-17+v,0,.25),play(t+.21,bell(passend(93,t),1.8),-19+v,0,.25),play(t+.10,shimmer(.9,86),-24+v)),
 karte_ende=lambda t,v,n: (play(t-.05,whoosh(.4),-26+v),play(t+.10,thud(.3,70),-21+v),hit(t+.16,-23+v)),
 tippen=lambda t,v,n: (play(t-.02,whoosh(.25),-28+v),pp(t+.05,5,-22+v),play(t+.35,tick(1500),-21+v),play(t+.36,thud(.16,120),-23+v),play(t+.4,shimmer(1.2,86),-27+v)))
''')
for n,t in (('mix_ort.py',"# ORT.update(...): Umgebung je Hintergrund; AB={...}: einzelne Einstellungen\n"),('mix_m.py','# Musik je Szene\nO=-21.6; ph=lambda bpm,beats: beats*60/bpm\n')):
    if not os.path.exists(Z+n): neu(n,t)
print('Ton fuer',k,'angelegt:',' '.join(sorted(f for f in os.listdir(Z) if f.endswith('.py'))))
