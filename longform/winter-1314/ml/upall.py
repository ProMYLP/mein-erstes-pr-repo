# upall.py  vergroessert alle fertigen Bilder, die noch fehlen (Ausbesserungen aus bgfix/ zuerst), wartet auf neue bis STOP
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import up
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/long/'; WAIT=set('belltower feast house_snow village_snow corner yard_nov well grave orchard pantry skates'.split())   # warten auf Ersatzbild
O=P+'web/bgx/'
def src(n): f=P+f'bgfix/{n}.png'; return f if os.path.exists(f) else P+f'bg/{n}.png'
while True:
    w=[f[:-4] for f in os.listdir(P+'bg') if f.endswith('.png')]; hold={n for n in ('yard_nov','well') if not os.path.exists(P+f'bgfix/{n}.png')} if os.path.exists(P+'upall.go') else WAIT
    todo=[n for n in sorted(w) if n not in hold and not(n.endswith('2') or n=='field_storm' and not os.path.exists(P+'bgfix/field_storm.png')) and (not os.path.exists(O+n+'.jpg') or os.path.getmtime(O+n+'.jpg')<os.path.getmtime(src(n)))]
    if not todo:
        if os.path.exists(P+'upall.stop'): break
        time.sleep(5); continue
    n=todo[0]; f=src(n)
    if time.time()-os.path.getmtime(f)<3: time.sleep(3); continue
    t=time.time(); up.up(f,O+n+'.tmp.jpg'); os.replace(O+n+'.tmp.jpg',O+n+'.jpg'); print(n,'aus bgfix' if 'bgfix' in f else '',round(time.time()-t,1),flush=True)
