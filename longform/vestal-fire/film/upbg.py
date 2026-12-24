# upbg.py <teil> <teile> [namen]  vergroessert fehlende/veraltete Hintergruende -> web/bgx
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import os,sys,time; P=ROOT+'/'; sys.path.insert(0,P+'rom'); k,n=int(sys.argv[1]),int(sys.argv[2]); import upf as up
O=P+'film/web/bgx/'; S=P+'film/bg/'; W=sys.argv[3:] or [f[:-4] for f in sorted(os.listdir(S)) if f.endswith('.png') and f[:-4] not in ('leiter','skin','earth','highwall','forest')]
W=[x for x in W if not os.path.exists(O+x+'.jpg') or os.path.getmtime(O+x+'.jpg')<os.path.getmtime(S+x+'.png')]
for x in W[k::n]: t=time.time(); up.up(S+x+'.png',O+x+'.tmp.jpg'); os.replace(O+x+'.tmp.jpg',O+x+'.jpg'); print(x,round(time.time()-t,1),flush=True)
print('fertig',k)
