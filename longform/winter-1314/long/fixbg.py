# Kleine Handausbesserungen an den gemalten Hintergruenden (Schornsteine und Glas weg).  Original bleibt in bg/, Ergebnis in bgfix/
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import os,sys,numpy as np; from PIL import Image,ImageDraw,ImageFilter
P=ROOT+'/long/'; os.makedirs(P+'bgfix',exist_ok=True); K=6
def load(n): return Image.open(P+f'bg/{n}.png').convert('RGB')
def mask(sz,poly,blur=.7): m=Image.new('L',(sz[0]*K//2,sz[1]*K//2)); ImageDraw.Draw(m).polygon([(x*K/2,y*K/2) for x,y in poly],fill=255); return m.resize(sz,Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
def clone(im,poly,dx,dy=0,blur=.7):        # Flaeche mit dem Bild bei (x+dx, y+dy) fuellen
    a=np.asarray(im); src=Image.fromarray(np.roll(np.roll(a,-dx,1),-dy,0)); return Image.composite(src,im,mask(im.size,poly,blur))
def ink(im,pts,w=1.7,col=(14,10,8)):
    x0=int(min(p[0] for p in pts))-6; y0=int(min(p[1] for p in pts))-6; x1=int(max(p[0] for p in pts))+7; y1=int(max(p[1] for p in pts))+7; L=Image.new('L',((x1-x0)*K,(y1-y0)*K)); d=ImageDraw.Draw(L); q=[((x-x0)*K,(y-y0)*K) for x,y in pts]; d.line(q,fill=255,width=int(w*K),joint='curve')
    for a,b in (q[0],q[-1]): d.ellipse([a-w*K/2,b-w*K/2,a+w*K/2,b+w*K/2],fill=255)
    L=L.resize((x1-x0,y1-y0),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.35)); im.paste(Image.new('RGB',L.size,col),(x0,y0),L); return im
def field(n):
    im=load(n); im=clone(im,[(703,220),(724,220),(724,236.6),(710.5,238.4),(706,243.5),(703,247)],-22); im=clone(im,[(707,245),(711,239.6),(723,238.2),(720,250),(708,249)],3,11); ink(im,[(703,248.6),(710.5,239.1)],1.9); return ink(im,[(710.5,239.1),(724,237.4)],1.9)
def meadow():
    im=load('meadow'); im=clone(im,[(639,233),(651,233),(651,247),(639,246)],-34); im=clone(im,[(620,232),(643,232),(643,249),(632,246.6),(622,260.5),(619,258)],-19); ink(im,[(620.5,262),(632,247.2)],1.9); return ink(im,[(632,247.2),(643,250.2)],1.9)
def wood(im,box,dark=(66,44,38),lit=(128,82,58),n=2,seed=3):      # geschlossener Laden aus Brettern
    r=np.random.default_rng(seed); x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; yy=np.linspace(0,1,h)[:,None]; g=np.repeat((yy**1.6),w,1); a=np.array(dark)[None,None]*(1-g[...,None])+np.array(lit)[None,None]*g[...,None]
    for i in range(n): a[:,int(i*w/n):int((i+1)*w/n)]*=(1.0,.9,1.06)[i%3]
    a+=r.normal(0,4.5,(h,w,1)); t=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5)); im.paste(t,(x0,y0))
    for i in range(1,n): ink(im,[(x0+i*w/n+r.uniform(-.6,.6),y0),(x0+i*w/n+r.uniform(-.8,.8),(y0+y1)/2),(x0+i*w/n,y1)],1.7)
    for i in range(n*3): x=x0+r.uniform(3,w-3); y=y0+r.uniform(5,h*.7); ink(im,[(x,y),(x+r.uniform(-.8,.8),y+r.uniform(10,h*.28))],.8,(44,28,24))
    return im
def hearth():
    im=load('hearth'); wood(im,(997,129,1024,287)); ink(im,[(996.5,132),(996.5,288)],2.0); ink(im,[(996,131.5),(1024,128.5)],2.2); ink(im,[(996,287),(1024,288.5)],1.8)
    for y in (160,248): a=Image.new('RGB',(27,11),(74,48,40)); im.paste(a,(997,y)); ink(im,[(997,y),(1024,y)],1.6); ink(im,[(997,y+11),(1024,y+11)],1.6)
    return im
def field_rain():
    im=load('field_rain'); im=clone(im,[(774.5,190),(793,190),(793,211.5),(775,209.8)],18,0,.5); im=clone(im,[(776,211),(793,212.5),(790,221),(781,219.5),(776.5,218)],15,1,.5); ink(im,[(774,209.8),(793,212)],1.9); return im
def shutter(im,q,n=4,dark=(74,50,38),lit=(118,80,56),bat=(.2,.8),seed=1,crack=None,w=1.7):      # Viereck (ol,or,ur,ul) mit geschlossenem Bretterladen fuellen
    r=np.random.default_rng(seed); TL,TR,BR,BL=[np.array(p,float) for p in q]; f=lambda u,v:(TL*(1-u)+TR*u)*(1-v)+(BL*(1-u)+BR*u)*v; x0,y0=int(min(p[0] for p in q))-2,int(min(p[1] for p in q))-2; x1,y1=int(max(p[0] for p in q))+3,int(max(p[1] for p in q))+3; S=4; T=Image.new('RGB',((x1-x0)*S,(y1-y0)*S),dark); d=ImageDraw.Draw(T); loc=lambda p:((p[0]-x0)*S,(p[1]-y0)*S)
    for i in range(n):
        k=(1.0,.9,1.07,.95)[i%4]
        for j in range(12): c=tuple(int((dark[m]*(1-j/11)+lit[m]*(j/11))*k) for m in range(3)); d.polygon([loc(f(i/n,j/12)),loc(f((i+1)/n,j/12)),loc(f((i+1)/n,(j+1.3)/12)),loc(f(i/n,(j+1.3)/12))],fill=c)
    T=T.resize((x1-x0,y1-y0),Image.LANCZOS); a=np.asarray(T).astype(float)+r.normal(0,4.5,(y1-y0,x1-x0,1)); L=im.copy(); L.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.4)),(x0,y0)); im=Image.composite(L,im,mask(im.size,q,.4))
    for i in range(1,n): p=[tuple(f(i/n+r.uniform(-.006,.006),v)) for v in (0,.5,1)]; ink(im,p,w); crack and i in crack[1] and ink(im,[tuple(f(i/n+.012,v)) for v in (.04,.5,.96)],w*.75,crack[0])
    for i in range(n*2): u,v=r.uniform(.05,.95),r.uniform(.05,.6); ink(im,[tuple(f(u,v)),tuple(f(u+.004,v+r.uniform(.1,.25)))],.8,tuple(int(c*.45) for c in dark))
    for v in bat:
        h=.055; q2=[f(.02,v-h),f(.98,v-h),f(.98,v+h),f(.02,v+h)]; L=im.copy(); ImageDraw.Draw(L).polygon([tuple(p) for p in q2],fill=tuple(int(c*1.08) for c in lit)); im=Image.composite(L,im,mask(im.size,[tuple(p) for p in q2],.4)); ink(im,[tuple(q2[0]),tuple(q2[1])],w); ink(im,[tuple(q2[3]),tuple(q2[2])],w)
        for u in (.12,.5,.88): x,y=f(u,v); ink(im,[(x,y),(x+.1,y)],1.6)
    ink(im,[tuple(p) for p in (TL,TR)],w); ink(im,[tuple(p) for p in (TR,BR)],w); ink(im,[tuple(p) for p in (BL,BR)],w); ink(im,[tuple(p) for p in (TL,BL)],w); return im
def orchard(): return shutter(load('orchard'),[(941.5,237.5),(1030,230.2),(1030,307),(943,308)],5,(126,92,62),(168,124,84),seed=2)
def corner(): return shutter(load('corner'),[(660,110.5),(747,96.5),(747.5,222.5),(661.5,223.5)],5,(44,38,58),(66,54,70),seed=3,crack=((150,205,240),(1,2,3,4)))
def pantry():
    im=shutter(load('pantry'),[(41,-6),(157,-6),(161,55.5),(49,72)],6,(56,42,32),(92,66,48),bat=(.72,),seed=4); im=shutter(im,[(241,-6),(311,-6),(314,101),(247,116.5)],4,(54,40,32),(86,62,46),bat=(.3,.82),seed=5); im=shutter(im,[(751,-6),(841.5,-6),(842,53),(751.5,48)],4,(48,36,30),(72,53,41),bat=(.6,),seed=7); return shutter(im,[(1004.5,-6),(1032,-6),(1032,110),(1005.5,109.5)],2,(50,38,32),(74,54,42),bat=(.3,.82),seed=6)
def winshut():      # Fenster aus winopen mit geschlossenen Laeden, dunkler Raum, Licht nur durch die Ritzen
    im=load('winopen'); A=np.asarray(im).astype(float); r=np.random.default_rng(8); H,W=A.shape[:2]; o=im.copy(); bl=lambda a,s: np.asarray(Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(float)
    g=A[332:432,160:214]; g=(g-bl(g,5)).clip(-11,11); g=np.concatenate([g,g[::-1]],0); g=np.concatenate([g,g[:,::-1]],1); G=np.tile(g,(H//g.shape[0]+1,W//g.shape[1]+1,1))[:H,:W]
    yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-512)/620.,(yy-300)/420.)[...,None]; base=np.array([99,88,80.])*(1.04-.30*d**2)*(1+.03*np.sin(xx/43.+yy/57.)*np.sin(yy/39.))[...,None]
    hp=(A-bl(A,6)).mean(-1); line=np.minimum(0,hp+16)*1.5; keep=np.ones((H,W)); keep[56:452,212:806]=0; keep=bl(keep*255,2)/255; wall=Image.fromarray((base+G+(line*keep)[...,None]).clip(0,255).astype(np.uint8))
    room=[(82,86),(118,84),(122,50),(246,50),(312,54),(476,54),(548,54),(694,56),(764,56),(900,54),(912,86),(938,98),(944,200),(948,300),(952,420),(956,576),(78,576),(80,300)]; im=Image.composite(wall,im,mask(im.size,room,2.5))
    im=Image.composite(o,im,mask(im.size,[(313,71),(702,71),(702,112),(313,112)],.5)); im=Image.composite(o,im,mask(im.size,[(287,432),(744,432),(745,481),(287,481)],.6)); im=Image.composite(o,im,mask(im.size,[(371,105),(641,105),(641,436),(371,436)],.5))
    im=clone(im,[(318,87),(376,87),(376,112),(318,112)],62,0,.5); im=clone(im,[(640,87),(696.5,87),(696.5,112),(640,112)],-62,0,.5); ink(im,[(316.3,86),(316.8,103)],2.4); ink(im,[(698,88),(697.6,103)],2.4)
    for x0,x1,sd in ((318,374,3),(640,697,4)): im=wood(im,(x0,104,x1,434),(66,50,44),(104,80,63),1,sd); im=wood(im,(x0,104,x1,434),(66,50,44),(104,80,63),1,sd+9); ink(im,[(x0,103),(x0,435)],2.4); ink(im,[(x1,103),(x1,435)],2.2); ink(im,[(x0,104),(x1,104)],2.0); ink(im,[(x0,434.5),(x1,434.5)],2.0)
    im=shutter(im,[(383,124),(504,124),(504,403),(383,403)],4,(62,46,40),(98,72,56),bat=(.13,.87),seed=11,w=2.0); im=shutter(im,[(505,124),(627,124),(627,403),(505,403)],4,(62,46,40),(98,72,56),bat=(.13,.87),seed=12,w=2.0)
    for x in (384,626): ink(im,[(x,122),(x,405)],2.6)
    ink(im,[(382,123),(628,123)],2.6); ink(im,[(382,404),(628,404)],2.6); q=[(482,257),(528,257),(528,269),(482,269)]; L=im.copy(); ImageDraw.Draw(L).polygon(q,fill=(112,84,64)); im=Image.composite(L,im,mask(im.size,q,.4)); ink(im,q+[q[0]],2.0)
    jug=mask(im.size,[(388.4,393.4),(391,390.6),(423.5,390.6),(426.6,393),(426.4,396.4),(429.6,401),(430,415),(428,428),(422,440.5),(388,440.5),(381,430),(379,418),(383,407),(390.4,400),(388.4,396.6)],.35); im=Image.composite(o,im,jug)
    dd=np.hypot((xx-505)/300.,(yy-270)/230.); a=np.asarray(im).astype(float)*(.50+.22*np.clip(1-dd,0,1))[...,None]*np.array([.86,.84,1.0]); dark=a.copy()      # Nachtstimmung im Raum
    C=Image.new('L',(W*4,H*4)); dr=ImageDraw.Draw(C)                                  # Ritzen: Bretterfugen, Mitte, Rand
    for x,v in [(383+121*i/4,150+20*(i%2)) for i in (1,2,3)]+[(505+122*i/4,150+20*(i%2)) for i in (1,2,3)]+[(504.5,255)]:
        for y0,y1 in ((128,143),(177,349),(378,400)) if x!=504.5 else ((126,256),(270,402)): z=[(x+r.uniform(-.25,.25),y) for y in np.linspace(y0,y1,6)]; dr.line([(p*4,q*4) for p,q in z],fill=int(v),width=6 if x==504.5 else 4)
    dr.line([(388*4,125.6*4),(622*4,125.6*4)],fill=190,width=4); c1,c2,c3=[np.asarray(C.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(s))).astype(float)[...,None]/255 for s in (.4,5,22)]
    a=a*(1-c1)+np.array([222,240,255.])*c1+np.array([120,160,205.])*c2*1.6+np.array([90,120,165.])*c3*2.2; m=np.asarray(jug).astype(float)[...,None]/255; a=a*(1-m)+(dark*1.05+np.array([60,80,110.])*c3*1.6)*m; return Image.fromarray(a.clip(0,255).astype(np.uint8))
def fill(im,poly,col,blur=.6,seed=5,n=2.6):      # Flaeche mit Farbe (oder Verlauf oben/unten) und Papierkorn fuellen
    r=np.random.default_rng(seed); W,H=im.size; y0,y1=min(p[1] for p in poly),max(p[1] for p in poly); c=np.array(col,float); yy=((np.arange(H)-y0)/max(1,y1-y0)).clip(0,1)[:,None,None]; a=(c[0]*(1-yy)+c[1]*yy) if c.ndim==2 else c[None,None]; a=np.broadcast_to(a,(H,W,3))+r.normal(0,n,(H,W,1)); return Image.composite(Image.fromarray(a.clip(0,255).astype(np.uint8)),im,mask(im.size,poly,blur))
def vs2(im=None):
    im=Image.open(P+'bg_vs2_original.png').convert('RGB'); px=lambda x,y,k=3: np.asarray(im.crop((x-k,y-k,x+k+1,y+k+1))).reshape(-1,3).mean(0)
    sky,roof,snow2,smoke,hill=px(232,176),px(176,214),px(222,198),px(204,165,2),np.median(np.asarray(im.crop((697,241,708,248))).reshape(-1,3),0)
    im=fill(im,[(187,172),(217,172),(217,192),(205,188),(194,183),(188,178)],sky); im=fill(im,[(198.5,171),(209,171),(207.5,188),(198,188)],smoke,.5); im=fill(im,[(193,181.5),(214,190.5),(219,196),(217.5,216),(210,207)],snow2); im=fill(im,[(182,181),(190,179),(197,187.5),(206,198.5),(214.5,210),(214,216),(196,216),(181,193)],roof)
    ink(im,[(193,181),(203,185.4),(214,189.8)],1.7); ink(im,[(188,176.6),(197,187.5),(206,198.5),(215,210.5)],2.3); ink(im,[(198.3,172),(198.2,180),(198.9,187.6)],.9,(150,146,142)); ink(im,[(210,171),(207.4,179),(207.2,186)],.9,(150,146,142))
    im=fill(im,[(666.5,241.5),(694.5,241.5),(694.5,255.5),(683,267),(673,276),(669,276)],hill,.5)
    for q in ([(683.5,240),(683,254),(685.5,263)],[(674,240),(677,254),(683,265)],[(690.6,240),(688,252),(687.5,261)],[(666.4,262),(670,268),(674,275)]): ink(im,q,.9,(60,54,54))
    ink(im,[(671.5,277),(682,267.4),(692,257.6),(696,256)],1.7); return im
def bread(im,poly,c,g,seed):      # weisse Oberseite wird goldene Kruste mit Kreuzschnitt
    A=np.asarray(im).astype(float); H,W=A.shape[:2]; m=np.asarray(mask(im.size,poly,.6)).astype(float)[...,None]/255; yy,xx=np.mgrid[0:H,0:W]; r=np.hypot((xx-c[0])/c[2],(yy-c[1])/c[3]).clip(0,1.1); R=np.random.default_rng(seed)
    n=np.asarray(Image.fromarray(R.integers(0,255,(H,W),dtype=np.uint8)).filter(ImageFilter.GaussianBlur(7))).astype(float); n=((n-n.mean())/(n.std()+1e-6)).clip(-2,2)[...,None]; t=((r**2.4)[...,None]*.95+.09*n).clip(0,1); col=np.array((248,206,132.))*(1-t)+np.array((208,142,78.))*t
    B=(A/np.array((252,250,242.))*col+R.normal(0,2.6,(H,W,1))).clip(0,255); im=Image.fromarray((A*(1-m)+B*m).astype(np.uint8)); L=[]
    for sx in (1,-1):
        u=np.linspace(-1,1,25); w=(1-u**2)**.8*c[3]*.115; bx,by=c[0]+u*g[0]*sx,c[1]+u*g[1]-(1-u**2)*3; L.append([(x+q*.35*sx,y-q) for x,y,q in zip(bx,by,w)]+[(x-q*.35*sx,y+q) for x,y,q in zip(bx[::-1],by[::-1],w[::-1])])
    for q in L: ink(im,q+[q[0]],2.6,(58,32,18))
    for q in L: im=Image.composite(Image.new('RGB',im.size,(255,238,200)),im,mask(im.size,q,.5))
    for q,sx in zip(L,(1,-1)):
        k=q[25:][::-1]; ink(im,[(x+.4*sx,y-1.6) for x,y in k[3:-3]],1.6,(232,190,128))
        for i in (5,8,16,19): ink(im,[(q[i][0],q[i][1]+2.2),(k[i][0]+1.2*sx,k[i][1]-2.4)],.8,(206,154,96))
    return im
def feast():      # Kerze aus dem Bierkrug nehmen: Wand, Tischkante, Krugrand und Schaum neu
    im=load('feast'); A=np.asarray(im).astype(float); H,W=A.shape[:2]; med=lambda x0,y0,x1,y1: np.median(A[y0:y1,x0:x1].reshape(-1,3),0); T=A.copy()
    g=A[70:112,905:960]; g=(g-np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(float)).clip(-12,12); g=np.concatenate([g,g[::-1]],0); g=np.concatenate([g,g[:,::-1]],1); G=np.tile(g,(H//g.shape[0]+1,W//g.shape[1]+1,1))[:H,:W]
    for y in range(62,232):
        l,rr=med(806,max(62,min(y-6,166)),818,max(70,min(y+7,178))),med(944,y-6,972,y+7); t=((np.arange(W)-812)/146.).clip(0,1)[:,None]; T[y]=l*(1-t)+rr*t
    c=[(886+76*np.cos(v),150+76*np.sin(v)) for v in np.linspace(0,2*np.pi,40)]; e=lambda x:180.6+(x-782)*.262; yy,xx=np.mgrid[0:H,0:W]; m=np.asarray(mask(im.size,c,5)).astype(float); m[yy>e(xx)-1.5]=0; m=np.maximum(m,np.asarray(mask(im.size,[(862,150),(903,150),(903,e(903)),(862,e(862))],.6)))
    im=Image.composite(Image.fromarray((T+G).clip(0,255).astype(np.uint8)),im,Image.fromarray(m.astype(np.uint8))); ink(im,[(892,78),(888.5,106),(886.5,122)],1.0,(52,40,36))
    tb,rim,ins,foam=med(905,222,925,232),med(836,215,848,219),med(806,236,811,246),med(818,238,836,250)
    im=fill(im,[(857,e(857)),(901,e(901)),(901,224.2),(890,218),(878,213.6),(866,211.6),(857,211.3)],tb,.5,n=5); ink(im,[(853,200.4),(880,207.2),(911,214)],3.0)
    im=fill(im,[(856.5,220),(866,220.5),(878,223),(890,227.4),(901,233.5),(898,235.4),(856.5,238)],ins,.5,n=4); im=fill(im,[(857,211.4),(866,211.6),(878,213.6),(890,218),(901.5,224.3),(901,233.4),(890,227.2),(878,222.8),(866,220.4),(857,220)],rim,.4,n=5)
    ink(im,[(854,211.3),(866,211.6),(878,213.6),(890,218),(902,224.6)],2.7); ink(im,[(853,220),(866,220.5),(878,222.9),(890,227.3),(901.5,233.8)],2.1)
    top=[(855,225.4),(859,223.6),(864,224.2),(868,228),(872,226),(878,226.4),(882,230.6),(887,229.4),(892,231.4),(896,235.6)]; im=fill(im,top+[(898,247),(899,262),(897,274),(850,274),(849,254),(853,238)],foam,.6,n=2.5); ink(im,top,1.9)
    ink(im,[(872,236),(876,234.6),(880,237)],1.0,(120,104,92))
    im=bread(im,[(203,134),(206,122),(215,110),(231,96),(251,84.6),(275,77),(300,74.4),(325,75.4),(350,81.4),(373,92.4),(391,106.4),(403,122.6),(407,138),(405,151.5),(396,167.6),(381.5,181.4),(359,192.6),(331,199.2),(300,198.2),(285,193.8),(268,189.4),(262,184),(245,175),(228,168.6),(213,154.4),(204,143)],(305,136,102,62),(55,33),3)
    return bread(im,[(75.6,232),(79,218),(87,204),(103,188),(127,174.6),(155,166),(184,163.4),(212,166.4),(238,175.4),(263,189.4),(281,206.6),(292,223.6),(296.4,239),(292,253),(277,269),(253,282.6),(227,292),(198,296.6),(170,293.8),(150,288.8),(130,280.8),(108,268.8),(90,254.8),(78,243.6)],(185,229,110,66),(64,38),5)
def belltower():      # kleine Schornsteine im Dorf weg, Dachlinien schliessen
    im=load('belltower'); A=np.asarray(im).astype(float); med=lambda x0,y0,x1,y1: np.median(A[y0:y1,x0:x1].reshape(-1,3),0)
    sky,hill,roof=med(340,392,354,401),med(384,412,398,424),med(330,416,352,424); im=fill(im,[(354.5,389),(379,389),(379,406),(354.5,405)],sky,.5); im=fill(im,[(355.5,406.5),(379,407.5),(379,434),(375,430),(365,413.5),(355.5,412.5)],hill,.5); im=fill(im,[(355.5,414.6),(365,415.5),(376,432),(377,436),(362,436),(355.5,424)],roof,.5)
    ink(im,[(352,405.2),(366,406.2),(381,406.8)],1.7); ink(im,[(352,413.3),(365,414.6),(371,423),(378,433.5)],2.0)
    big,small=med(444,434,456,444),med(424,449,432,454); im=fill(im,[(431,439),(443,439),(443,452),(437,446),(431,445.4)],big,.5); im=fill(im,[(431,447),(436.6,447.2),(442,453),(443,461),(431,461)],small,.5); ink(im,[(429,446.2),(436.8,446.8),(443,454)],1.7)
    h2=med(596,408,612,416); im=fill(im,[(612.5,412.5),(624,412.5),(624,423),(612.5,422.6)],h2,.5); ink(im,[(609,422.8),(624.5,423.8)],1.8); h3=med(772,402,790,412); im=fill(im,[(754,403.5),(769,403.5),(769,420),(761,421),(754,424)],h3,.5); ink(im,[(770,420.4),(760.5,422),(752,431)],1.8)
    im=fill(im,[(283,420),(294,420),(294,428),(283,428)],med(296,418,303,426),.5); return im
def grave():      # Schornsteine im fernen Dorf weg, der Rauch kommt aus den Daechern
    im=load('grave'); A=np.asarray(im).astype(float); med=lambda x0,y0,x1,y1: np.median(A[y0:y1,x0:x1].reshape(-1,3),0); f=lambda q,c,b=.5: fill(im,q,c,b,n=4)
    tA,tree,hill,hill2,sC,sF,roof,rf2=med(682,340,690,351),med(784,325,794,335),med(820,334,830,340),med(870,320,885,330),med(775,322,779,331),med(851,302,856,312),med(748,352,765,358),med(806,347,822,356)
    im=f([(663,342),(681,342),(681,356.5),(663,358)],tA); im=f([(668,360),(670,359),(673,361.5),(669,363)],med(668,364,672,368)); ink(im,[(661,358.7),(670,358.2),(682,356.9)],1.7); ink(im,[(664.5,364),(670,358.6),(676,366)],1.7)
    im=f([(753.5,337),(762,337),(762,348.4),(753.5,348)],tree); ink(im,[(753.6,337.4),(755.4,348.6)],1.1,(70,60,70)); ink(im,[(750,349),(764,349.4)],1.6)
    im=f([(768.5,333),(783.5,333),(783.5,358),(781,362),(772,349),(768.5,348.6)],tree); im=f([(768.5,350.4),(772,350.6),(782,365),(780,366),(768.5,364)],roof); im=f([(773.6,331),(780,331),(778.6,349),(774.4,349)],sC); ink(im,[(766,349.5),(772.4,350),(783,366.5)],1.8); ink(im,[(781.6,361.5),(787,352)],1.8)
    im=f([(796,329),(807.5,329),(807.5,342.6),(796,342.8)],tree); im=f([(796,344.6),(807.5,344.4),(807.5,349),(796,349)],rf2); ink(im,[(793,343.7),(810,343.3)],1.7)
    im=f([(831.5,319),(846.5,319),(846.5,341),(840.4,351),(834.4,342.4),(831.5,341)],hill); ink(im,[(829,342.9),(833.4,343.2),(840,353)],1.8); ink(im,[(830,325.6),(838,321.6),(849,318.2)],1.0,(58,54,70)); ink(im,[(846.5,341.5),(839,354)],1.8)
    im=f([(848.5,314.5),(868,314.5),(868,332.4),(855,332.6),(848.5,339)],hill2); im=f([(849.6,308),(859,309),(857.4,332.6),(852.4,333.6)],sF); ink(im,[(858,318.4),(867,315.8)],1.2,(58,54,70)); ink(im,[(848,342),(854.5,333.6),(870,333.6)],1.9); ink(im,[(854.5,333.8),(860,341)],1.9)
    return im
def tint(im,polys,col,lo=150,hi=200,blur=1.2):      # helle (verschneite) Stellen in den Flaechen einfaerben, Linien bleiben
    A=np.asarray(im).astype(float); w=((A.min(-1)-lo)/(hi-lo)).clip(0,1); m=np.zeros(A.shape[:2]); 
    for q in polys: m=np.maximum(m,np.asarray(mask(im.size,q,blur)).astype(float)/255)
    w=np.asarray(Image.fromarray((w*m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))).astype(float)[...,None]/255; L=(A.mean(-1,keepdims=True)/238.).clip(0,1.05); return Image.fromarray((A*(1-w)+np.array(col,float)*L*w).clip(0,255).astype(np.uint8))
def village_rain():      # Restschnee aus dem Regenbild nehmen
    im=load('village_rain'); R=[[(1024,104),(1003,117),(960,139),(918,157),(888,181),(850,214),(800,264),(736,320),(745,330),(800,330),(860,312),(930,300),(1024,296)],[(188,176),(262,205),(330,240),(420,300),(420,330),(330,270),(236,262),(214,214)],[(724,214),(748,202),(884,208),(884,226),(800,268),(770,262)],[(600,372),(668,290),(716,262),(712,300),(640,384),(604,384)],[(376,276),(420,274),(470,350),(470,372),(440,372)]]
    im=tint(im,R,(174,128,88)); return tint(im,[[(828,440),(1024,410),(1024,576),(852,576)],[(0,436),(60,426),(110,436),(110,450),(0,462)],[(0,440),(400,384),(400,410),(0,576)]],(134,112,80))
def yard_nov():      # aus yard2: letzte Schornsteine im Nebel weg
    im=load('yard2'); A=np.asarray(im).astype(float); med=lambda x0,y0,x1,y1: np.median(A[y0:y1,x0:x1].reshape(-1,3),0); mist=med(606,216,616,232); m2=med(362,232,372,244); g=(172,174,175)
    im=fill(im,[(623,231),(647,231),(648.5,243.5),(626.5,263.5),(623,262)],mist,.6); ink(im,[(630,233),(631,245),(632,258)],3.2,g); ink(im,[(646.6,232),(646,238),(646.4,244)],1.6,g); ink(im,[(622,259.6),(626,263.4)],2.0,(168,168,168)); ink(im,[(625.6,264.6),(640,250.8),(650,242.4)],1.4,(104,92,92))
    im=fill(im,[(310.5,227),(321,227),(328.6,236.5),(334.4,247),(336.4,262),(336.8,274),(311,241.6)],m2,.6); im=fill(im,[(369,259),(385.5,259),(385.5,292.6),(372.4,275.6),(369,271.4)],med(388,262,400,274),.6); ink(im,[(366,270.4),(376,283.4),(387,297.6)],.9,(190,180,174)); return im
def well():      # aus well2: Schornsteine weg, Fenster mit Brettern zu
    im=load('well2'); A=np.asarray(im).astype(float); med=lambda x0,y0,x1,y1: np.median(A[y0:y1,x0:x1].reshape(-1,3),0); thin=(104,134,166)
    im=fill(im,[(245.5,33),(302.5,33),(302.5,55.6),(284,61),(262,65.6),(245.5,69)],[med(226,30,242,40),med(226,54,238,62)],.6); im=fill(im,[(238,74),(250,69),(262,66.6),(284,62.4),(303,57),(302,63),(284,78),(272,98),(238,109)],med(233,88,240,96),.8); ink(im,[(246,69.8),(262,65.8),(282,61.8),(304,56)],3.0)
    im=fill(im,[(456,136),(489,136),(489,174.5),(472,169.8),(456,165.6)],med(494,140,512,156),.6); im=fill(im,[(456,168),(472,172),(489,177),(489,190),(474,187),(456,172)],med(490,190,506,198),.6); ink(im,[(454,166.2),(472,170.6),(490,176.6)],1.1,thin)
    im=fill(im,[(532,172),(561,172),(561,204),(544,242),(537,233.4),(532,225)],med(512,176,528,196),.6); ink(im,[(542.6,245),(552,225),(563,200)],1.1,(128,152,180)); ink(im,[(529,223),(543.4,245)],1.1,thin)
    im=fill(im,[(603,126),(639,126),(639,160.4),(620,157),(603,153.6)],med(641,138,656,154),.6); im=fill(im,[(603,156),(620,159),(639,163),(639,178),(622,177),(603,161)],med(640,172,656,186),.6); ink(im,[(601,154.2),(620,157.8),(641,162.4)],1.1,thin)
    im=shutter(im,[(58.5,247),(101.5,250.4),(102.5,302.4),(58.5,302.4)],3,(122,86,58),(158,112,76),bat=(.2,.8),seed=21); im=shutter(im,[(956,239),(968.6,238),(968.6,300.6),(956,300.6)],2,(104,70,46),(138,94,62),bat=(.13,.87),seed=22,w=1.4); return shutter(im,[(975,237),(996.6,235),(997,300.6),(975,300.6)],3,(104,70,46),(138,94,62),bat=(.13,.87),seed=23,w=1.4)
def flood():      # Schornsteine im Regendorf weg
    im=load('flood'); A=np.asarray(im).astype(float); med=lambda x0,y0,x1,y1: np.median(A[y0:y1,x0:x1].reshape(-1,3),0); sky,hill,roof=med(318,160,338,190),med(556,236,574,250),med(560,268,576,280)
    im=fill(im,[(269.5,157),(315,157),(315,221),(311,219),(303,211),(287,196),(269.5,193)],[med(256,158,266,166),med(318,206,332,220)],.7,n=5)
    ink(im,[(268,193.4),(277,195.4),(286,197.4),(294,204),(301,212.5),(309,220)],2.6); ink(im,[(262,192),(272,194.2)],2.2)
    for q in ([(292,150),(281,178)],[(309,176),(299,203)]): ink(im,q,.9,(150,166,182))
    im=fill(im,[(533,243),(552,243),(552,256.4),(545,262.8),(538,263),(533,267)],hill,.6,n=4); im=fill(im,[(546,264),(552,258),(560,260),(556,272),(546,272)],roof,.6,n=4); ink(im,[(529,270.4),(535,266.4),(543,260.6),(550,257.4),(558,258.6)],1.9)
    im=fill(im,[(379,262),(386,262),(386,272),(379,272)],med(388,262,396,270),.5,n=4); ink(im,[(379,273),(388,272.6)],1.7); return im
def eggs():      # Glasfenster wird offene Fensteroeffnung (Kreuzstreben und Griff weg)
    im=load('eggs'); im=clone(im,[(37,53),(59.5,53),(59.5,120),(37,120)],0,72,1.2); A=np.asarray(im).astype(float); R=np.random.default_rng(4); sm=lambda v,n:np.stack([np.convolve(np.pad(v[:,c],n,'edge'),np.ones(2*n+1)/(2*n+1),'valid') for c in range(3)],1)
    hz=[y for y in range(0,249) if not 84<=y<=116]; L=sm(np.median(A[0:252,136:145],1),3); G=sm(np.median(A[0:252,176:185],1),3); u=np.linspace(0,1,27); u=(u*u*(3-2*u))[:,None]
    for y in hz: A[y,147:174]=L[y]*(1-u)+G[y]*u
    o=sm(np.median(A[74:82,60:248],0),2); q=sm(np.median(A[118:126,60:248],0),2)
    for x in range(64,246):
        w=np.linspace(0,1,33)[:,None]; A[84:117,x]=o[x-60]*(1-w)+q[x-60]*w
    n=R.normal(0,2.2,A.shape[:2]+(1,)); B=np.asarray(im).astype(float); m=np.zeros(A.shape[:2],bool); m[0:249,147:174]=1; m[84:117,64:246]=1; A=np.where(m[...,None],A+n,B); im=Image.fromarray(A.clip(0,255).astype(np.uint8))
    lit=tuple(np.median(np.asarray(im)[60:80,234:241].reshape(-1,3),0)); im=fill(im,[(232.6,82),(243,82),(244,147),(233.4,131)],lit,.6,n=3); M=lambda x0,y0,x1,y1:tuple(np.median(np.asarray(im)[y0:y1,x0:x1].reshape(-1,3),0)); ye,gr,lf=M(176,176,188,194),M(178,224,196,236),M(136,212,145,222)
    im=fill(im,[(130,247.4),(136,226),(142,212),(147,204),(176,204),(176,244.4)],lf,1.2,n=3); im=fill(im,[(142.4,184),(144,175),(148.4,168.8),(155,165.4),(163,165.8),(169,169.6),(172.6,167.8),(176.5,166),(176.5,214),(163,220),(150,206),(146.4,197),(143.6,191)],ye,.6,n=3); im=fill(im,[(177,213),(170,215.6),(164.6,221),(161,229),(158,238),(156,246.6),(177,244)],gr,.9,n=3)
    ink(im,[(146.6,196.6),(143.4,190.6),(142.2,184),(143.8,175.4),(148.4,168.8),(155,165.4),(163,165.8),(169,169.6)],1.0,(196,184,142)); ink(im,[(169,169.6),(172.6,167.6),(176,166)],1.0,(196,184,142)); ink(im,[(146.6,203.6),(152,205.4),(156.5,209.6)],1.0,(196,184,142)); im=fill(im,[(146,247),(175,244.4),(175,246.6),(146,249.6)],lit,.4,n=2); im=fill(im,[(146,250.6),(175,247.6),(175,256),(146,258)],tuple(np.median(np.asarray(im)[258:263,120:140].reshape(-1,3),0)),.5,n=3)
    im=fill(im,[(225.5,82),(230.4,82),(231,119),(225.5,119)],M(216,92,224,108),.5,n=2.2); im=fill(im,[(62.7,82),(67,82),(67,120),(62.9,120)],M(69,92,76,108),.5,n=2.2)
    for q,w in (([(61.7,82),(61.9,118)],1.9),([(230.6,80),(231.2,120)],1.4),([(243.5,80),(244.2,120)],1.5),([(144,246.6),(160,245.2),(176,243.4)],1.4),([(144,250.8),(160,249.2),(176,246.8)],1.7)): ink(im,q,w)
    return im
def emptyseat():      # Glasfenster wird offene Fensteroeffnung in den Wintermorgen
    im=load('emptyseat'); A=np.asarray(im).astype(float); R=np.random.default_rng(6); sm=lambda v,n:np.stack([np.convolve(np.pad(v[:,c],n,'edge'),np.ones(2*n+1)/(2*n+1),'valid') for c in range(3)],1)
    L=np.median(A[0:200,137:147],1); G=np.median(A[0:200,186:196],1); up=lambda v,a,b:np.concatenate([np.repeat(v[max(0,a-2):a].mean(0)[None],0,0),v],0)
    for v,a,b in ((L,13,46),(G,20,52)): w=np.linspace(0,1,b-a)[:,None]; v[a:b]=np.median(v[max(0,a-9):a-1],0)*(1-w)+np.median(v[b+1:b+9],0)*w
    L,G=sm(L,4),sm(G,4); m=np.zeros(A.shape[:2],bool)
    for y in range(0,197):
        a,b=int(150+y*.045),int(179+y*.03); u=np.linspace(0,1,b-a); u=(u*u*(3-2*u))[:,None]; A[y,a:b]=L[y]*(1-u)+G[y]*u; m[y,a:b]=1
    o=sm(np.median(np.concatenate([A[1:6,66:150],A[2:7,66:150]]),0),3); o2=sm(np.median(A[8:15,176:252],0),3); q=sm(np.median(A[56:64,66:252],0),3)
    top=np.concatenate([o,np.linspace(o[-1],o2[0],26),o2],0)
    for x in range(68,252): w=np.linspace(0,1,48)[:,None]; A[8:56,x]=top[x-66]*(1-w)+q[x-66]*w; m[8:56,x]=1
    A=np.where(m[...,None],A+R.normal(0,2.6,A.shape[:2]+(1,)),A); im=Image.fromarray(A.clip(0,255).astype(np.uint8)); M=lambda x0,y0,x1,y1:tuple(np.median(np.asarray(im)[y0:y1,x0:x1].reshape(-1,3),0))
    im=fill(im,[(249.2,18),(259,20),(261,62),(251.8,62)],M(253,90,257,120),.5,n=3); im=fill(im,[(66.6,5),(73,5),(74.5,58),(68.4,58)],M(76,14,86,50),.6,n=2.6); im=fill(im,[(242,5),(248.8,5),(251.2,58),(243.5,58)],M(228,14,240,50),.6,n=2.6)
    B=np.asarray(im).astype(float); ys=np.arange(183,209.); l=np.median(B[180:212,142:149],1); g=np.median(B[180:212,188:194],1); f=lambda v,y:np.stack([np.interp(y,np.arange(180,212.),v[:,c]) for c in range(3)],1)
    for x in range(148,189): t=(x-148)/40.; B[183:209,x]=f(l,ys+2*t)*(1-t)+f(g,ys-2*(1-t))*t+R.normal(0,2.4,(26,1))
    im=Image.fromarray(B.clip(0,255).astype(np.uint8))
    for q,w in (([(65.8,6),(66.6,30),(67.8,46)],2.2),([(248.3,2),(250,40),(251.6,64)],1.8),([(256.6,14),(258,40),(259.4,64)],1.3)): ink(im,q,w)
    return im
J=dict(emptyseat=emptyseat,eggs=eggs,winshut=winshut,flood=flood,well=well,yard_nov=yard_nov,village_rain=village_rain,grave=grave,belltower=belltower,feast=feast,vs2=vs2,orchard=orchard,corner=corner,pantry=pantry,field_rain=field_rain,field_may=lambda:field('field_may'),field_storm=lambda:field('field_storm'),meadow=meadow,hearth=hearth)
for n in (sys.argv[1:] or J):
    if n=='winshut' or os.path.exists(P+f'bg/{n}.png'): J[n]().save(P+f'bgfix/{n}.png'); print(n,'ausgebessert')
