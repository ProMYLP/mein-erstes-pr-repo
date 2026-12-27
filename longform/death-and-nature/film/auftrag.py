import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,sys
P=ROOT+'/film/'; sys.path.insert(0,P)
from bgs import B,ST
import voll
O=P+'bg/'; J=[]
def ort(n,w=1280,h=720): J.append(dict(aus=O+n+'.png',text=B[n]+ST,w=w,h=h,seed=7))
def aend(n,w=1024,h=576): s,q=B[n]; J.append(dict(aus=O+n+'.png',text=q+ST,w=w,h=h,seed=7,von=O+s+'.png'))
def vb(n,s=7,w=1280,h=720): J.append(dict(aus=P+f'voll/{n}_{s}.png',text=voll.Q[n]+voll.S,w=w,h=h,seed=s))
W,H=[int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '1280x720').split('x')]
for n in 'kueche haus veranda urwelt weg huegel strand keller'.split(): ort(n,W,H)
for n in 't_a v_klatsch v_hund v_tanz v_weizen v_welle v_schluss v_urzeit v_hamster v_sommer'.split(): vb(n,7,W,H)
for n in 'laden_dschungel laden_gold strasse_schnee haus_dschungel haus_gold huegel_gold haus_schnee'.split(): aend(n)
vb('t_b',7,W,H); vb('t_a',21,W,H); vb('t_b',21,W,H)
J=[j for j in J if not os.path.exists(j['aus'])]; json.dump(J,open(P+'auftrag.json','w'),indent=0); print(len(J),'Auftraege')
