# Hintergruende scharf vergroessern (hochkant 1440x2560); fertige Bilder bleiben liegen
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,glob,time; sys.path.insert(0,ROOT+'/ml'); K=ROOT+'/kurz/'
L=[f for f in sorted(glob.glob(K+'bg/*.png')) if not os.path.exists(K+'bgx/'+os.path.basename(f)[:-4]+'.jpg') or os.path.getmtime(K+'bgx/'+os.path.basename(f)[:-4]+'.jpg')<os.path.getmtime(f)]
if L:
    from up import up
    for f in L: t=time.time(); up(f,K+'bgx/'+os.path.basename(f)[:-4]+'.jpg',1440,2560); print(os.path.basename(f),round(time.time()-t,1),flush=True)
print('hoch fertig',len(L),flush=True)
