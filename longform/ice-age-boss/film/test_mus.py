# Nur die Musik legen und pruefen: Ueberlaeufe, Pegel, Reste.  test_mus.py
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; P=ROOT+'/film/'; sys.path.insert(0,P); sys.argv=['x']
import mixlib; from mixlib import *
seg=[]; m0=mixlib.music
def music(n,t0,t1,off,lu,fi=.05,fo=.6):
    ln=wf.read(P+f'mus/{n}.wav',mmap=True)[1].shape[0]/SR; seg.append((t0,t1,n,off,off+t1-t0,ln,lu)); m0(n,t0,t1,off,lu,fi,fo)
exec(open(P+'mix_m.py').read())
for a,b,n,o0,o1,ln,lu in seg: print(f'{a:7.1f}-{b:7.1f} {b-a:5.1f}s {n:8s} {o0:5.1f}..{o1:5.1f}/{ln:.0f} {lu:.1f}', '!!! zu lang' if o1>ln else '')
b=int(5*SR); x=M.b[:N].mean(1); print(' '.join(f'{20*np.log10(np.sqrt((x[i:i+b]**2).mean())+1e-9):.0f}' for i in range(0,N-b//2,b)))
