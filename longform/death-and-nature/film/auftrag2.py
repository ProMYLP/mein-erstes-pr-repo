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
vb('t_a',7); vb('t_b',7); vb('v_schluss',7); aend('laden_dschungel'); aend('laden_gold'); aend('strasse_schnee'); aend('haus_dschungel'); aend('huegel_gold'); aend('haus_schnee')
vb('v_tanz',7); vb('v_hamster',7)
for n in 'v_klatsch v_hund v_sommer v_urzeit v_weizen v_welle'.split(): vb(n,7,1024,576)
vb('t_b',21,1024,576); vb('t_a',21,1024,576)
J=[j for j in J if not os.path.exists(j['aus'])]; json.dump(J,open(P+'auftrag2.json','w'),indent=0); print(len(J),'Auftraege')
