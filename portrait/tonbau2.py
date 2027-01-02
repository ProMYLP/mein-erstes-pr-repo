# Tonmischung fuer Hochkant-Shorts aus den Filmen fuss, gold, wald:  python3 tonbau2.py <short> <film>
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,re,os
P=ROOT+'/'; k,film=sys.argv[1:3]; Z=P+f'portrait/{k}/'; Q=P+'longform/'+film+'/film/'
def neu(n,t): open(Z+n,'w').write(t)
l=open(Q+'mixlib.py').read(); a=f"P='{P}{film}/'"; assert a in l,'Pfad in mixlib'; neu('mixlib.py',l.replace(a,f"P='{Z}'"))
z=[]
for s in open(Q+'mix.py').read().splitlines():
    if re.match(r"^\s*(mw\('x_titel|TITEL_=at|\[zehe\(at\()",s): s=re.match(r'^\s*',s).group(0)+'pass      # Titelkarte entfaellt'
    if s.startswith('dbv=lambda'): s='exec(open(P+"mix_abo.py").read())\n'+s
    z.append(s)
neu('mix.py','\n'.join(z)+'\n')
A=open(Q+'mix_amb.py').read()
A=re.sub(r"(?m)^(LEISE|ABEND|REGEN)=\[.*$",r"\1=[]",A); A=A.replace("s_['t0']>at('n9>1')","False").replace("ORT[s_['bg']]","ORT.get(s_['bg'],_vor)").replace("ORT.get(s_['bg'],[])","ORT.get(s_['bg'],_vor)")
assert '\nART=dict(' in A; A=A.replace('\nART=dict(',"\nexec(open(P+'mix_ort.py').read())\nART=dict(",1); assert "w_=set(q_)" in A; A=A.replace("w_=set(q_)","q_=AB.get(s_['at'],q_); w_=set(q_)"); neu('mix_amb.py',A)
for n in ('mix_end.py','tonart.py','klang_g.py','klang_w.py','mus_lib.py'):
    if os.path.exists(Q+n): neu(n,open(Q+n).read())
abo=open(P+'portrait/e1/mix_abo.py').read(); neu('mix_abo.py',abo)
os.makedirs(Z+'audio',exist_ok=True)
if not os.path.islink(Z+'mus'): os.symlink(Q+'mus',Z+'mus')
for n,t in (('mix_ort.py',"# ORT.update(...): Umgebung je Hintergrund; AB={...}: einzelne Einstellungen\nAB={}\n"),('mix_m.py','# Musik je Szene\nO=-19.6; ph=lambda bpm,beats: beats*60/bpm\n')):
    if not os.path.exists(Z+n) or 'ph(' not in open(Z+n).read() and n=='mix_m.py': neu(n,t)
if 'AB=' not in open(Z+'mix_ort.py').read(): open(Z+'mix_ort.py','a').write('AB={}\n')
# welche Klangnamen fehlen?
import subprocess,json
subprocess.run(['node','snds.js'],cwd=Z+'web',capture_output=True)
S=json.load(open(Z+'web/snds.json')); src=open(Z+'mix.py').read()+open(Z+'mix_abo.py').read()+''.join(open(Z+n).read() for n in ('klang_g.py','klang_w.py') if os.path.exists(Z+n))
sf={x['name'] for x in S['sounds']}; bd={x['name'] for x in S['beds']}
hat=lambda n: re.search(r"(?<![\w.])"+re.escape(n)+r"\s*=\s*lambda t",src); hatb=lambda n: re.search(r"(?<![\w.])"+re.escape(n)+r"\s*=\s*(lambda a|\w+_\b)",src)
print(k,film,'Klaenge',len(S['sounds']),'fehlen:',sorted(n for n in sf if not hat(n)),'| Betten',len(S['beds']),'fehlen:',sorted(n for n in bd if not hatb(n)))
