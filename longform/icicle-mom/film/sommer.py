# Wohnzimmer im Juli: aus dem Fruehlingsbild, rosa Kirschbaum wird gruen (nur im Fenster)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image,ImageFilter
exec(open(ROOT+'/film/fixfoto.py').read().split("rot=lambda")[0])
a=lade(B+'living_spring.png')
ro=lambda h,s,v: ((h>300)|(h<34))&(s>.09)&(v>.60)
gr=lambda h,s,v: (h*0+98+18*(1-v),np.clip(s*.95+.26,0,.78),np.clip(v*.98-.20,0,.86))
alt=a.copy()
for b in ((820,30,990,306),(1010,30,1131,300)): recolor(a,b,ro,gr,1.0)
yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; oben=((xx>=816)&(xx<992)&(yy<70-(xx-820)*.112))|((xx>=1005)&(xx<1135)&(yy<49-(xx-1010)*.075)); a[oben]=alt[oben]   # Fensterrahmen bleibt braun/grau
speichere(a,B+'living_sommer.png')
