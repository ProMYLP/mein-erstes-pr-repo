# kleine Reparaturen an gemalten Bildern (nur eigene Bilder): unsichtbarer Papa ohne Kopf, Tuete mit Kreidegesicht, Mehlwolke ohne fremdes Gesicht
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np, math, random, sys
from scipy.ndimage import binary_dilation,gaussian_filter
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
import os; P=os.path.dirname(os.path.abspath(__file__))+'/voll/'; K=4
def lad(n): return Image.open(P+n+'.png').convert('RGB')
def spl(pts,zu=False,n=14):
    # weiche Kurve (Catmull-Rom) durch die Punkte
    p=list(pts); N=len(p); o=[]
    for i in range(N if zu else N-1):
        a=p[(i-1)%N] if zu or i>0 else p[0]; b=p[i]; c=p[(i+1)%N]; d=p[(i+2)%N] if zu or i+2<N else p[-1]
        for j in range(n):
            t=j/n; o.append(tuple(.5*((2*b[k])+(-a[k]+c[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(-a[k]+3*b[k]-3*c[k]+d[k])*t**3) for k in (0,1)))
    if not zu: o.append(tuple(p[-1]))
    return o
def maske(size,formen):
    m=Image.new('L',(size[0]*K,size[1]*K),0); d=ImageDraw.Draw(m)
    for f in formen: d.polygon([(x*K,y*K) for x,y in f],fill=255)
    return m.resize(size,Image.LANCZOS)
def ell(cx,cy,a,b,rot=0,n=72): return [(cx+a*math.cos(t)*math.cos(rot)-b*math.sin(t)*math.sin(rot),cy+a*math.cos(t)*math.sin(rot)+b*math.sin(t)*math.cos(rot)) for t in (2*math.pi*i/n for i in range(n))]
def harm(im,form,weit=2,sperr=None):
    # Loch weich aus den Raendern fuellen (Laplace); sperr = Maske von Nachbarn, die keine Farbe abgeben duerfen
    A=np.asarray(im).astype(float); h,w=A.shape[:2]; m=np.asarray(maske(im.size,form))>20; m=binary_dilation(m,iterations=weit); s=np.zeros_like(m) if sperr is None else sperr&~m
    idx=-np.ones((h,w),int); ys,xs=np.nonzero(m); idx[ys,xs]=np.arange(len(ys)); R=[];C=[];V=[]; B=np.zeros((len(ys),3)); dia=np.zeros(len(ys))
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
        yy=np.clip(ys+dy,0,h-1); xx=np.clip(xs+dx,0,w-1); j=idx[yy,xx]; inn=j>=0; rand=(~inn)&(~s[yy,xx]); k=np.arange(len(ys))
        dia+=inn|rand; R+=list(k[inn]); C+=list(j[inn]); V+=[-1]*int(inn.sum()); B[rand]+=A[yy[rand],xx[rand]]
    k=np.arange(len(ys)); dia=np.maximum(dia,1e-6); M=coo_matrix((np.r_[V,dia],(np.r_[R,k],np.r_[C,k])),shape=(len(ys),)*2).tocsc(); A[ys,xs]=np.stack([spsolve(M,B[:,c]) for c in range(3)],1); return Image.fromarray(np.clip(A,0,255).astype('uint8'))
class Mal:
    def __init__(s,im): s.im=im.copy(); s.w,s.h=im.size
    def _lay(s): s.l=Image.new('RGBA',(s.w*K,s.h*K),(0,0,0,0)); return ImageDraw.Draw(s.l)
    def _zu(s,clip=None):
        l=s.l.resize((s.w,s.h),Image.LANCZOS)
        if clip is not None: l.putalpha(ImageChops.multiply(l.getchannel('A'),clip))
        s.im.paste(l.convert('RGB'),(0,0),l.getchannel('A'))
    def form(s,pts,col,rand=0,rc=(12,8,8),clip=None):
        d=s._lay(); q=[(x*K,y*K) for x,y in pts]; d.polygon(q,fill=col+(255,)); s._zu(clip)
        if rand: s.linie(list(pts)+[pts[0]],rand,rc,clip)
    def linie(s,pts,b,col=(12,8,8),clip=None):
        d=s._lay(); q=[(x*K,y*K) for x,y in pts]; d.line(q,fill=col+(255,),width=int(b*K),joint='curve'); r=b*K/2
        for x,y in (q[0],q[-1]): d.ellipse([x-r,y-r,x+r,y+r],fill=col+(255,))
        s._zu(clip)
    def kreide(s,pts,b,col=(206,44,40),seed=1,deck=.9):
        # Wachsmalstrich: viele Tupfen, raue Kante
        r=random.Random(seed); m=Image.new('L',(s.w*2,s.h*2),0); d=ImageDraw.Draw(m); L=0
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            n=max(1,int(math.hypot(x1-x0,y1-y0)*2.2))
            for i in range(n):
                t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
                for _ in range(3):
                    a=r.random()*6.28; q=(r.random()**.6)*b/2; X=(x+math.cos(a)*q)*2; Y=(y+math.sin(a)*q)*2; g=.8+r.random()*1.7; d.ellipse([X-g,Y-g,X+g,Y+g],fill=255)
        rs=np.random.RandomState(seed); korn=gaussian_filter(rs.rand(s.h*2,s.w*2),1.0); korn=(korn-korn.mean())/korn.std(); M=np.asarray(m.filter(ImageFilter.GaussianBlur(.8))).astype(float)/255*np.clip(.86+korn*.20,.25,1)*deck
        M=Image.fromarray((M*255).astype('uint8')).resize((s.w,s.h),Image.LANCZOS); s.im.paste(Image.new('RGB',s.im.size,col),(0,0),M)
def unsicht():
    o=lad('p_unsicht_7'); size=o.size
    oben=spl([(112,249),(136,238),(168,230),(220,223),(270,221),(325,224),(368,231),(405,241),(430,254)]); unten=spl([(441,244),(432,256),(408,268),(378,275),(330,281.5),(272,283),(215,280),(166,271),(128,259),(106,247)])
    rueck=spl([(207,347),(230,346),(262,350),(292,358),(314,371)]); vorn=spl([(316,398),(306,412),(290,421),(266,421),(238,409),(214,390),(203,375)])
    kopf=[(160,262),(160,300),(200,304),(204,350)]+rueck+[(345,345),(356,306),(384,300),(384,262)]
    brille=[ell(259,261.5,35.5,35.5),ell(347,268.5,32.5,34.8),spl([(287,262),(290,252),(298,248),(308,247),(316,250),(321,256)])+[(318,263),(309,256),(300,256),(292,264)],[(172,235),(186,234.5),(202,240),(228,247),(228,259),(206,255),(190,248),(178,242)]]
    bm=maske(size,brille); sp=binary_dilation(np.asarray(o).astype(int).sum(2)<610,iterations=3)
    im=harm(o,[kopf],2,sp); m=Mal(im)
    m.form(oben+unten,(92,54,30)); m.form(ell(270,249,98,20,.02),(38,20,12)); hat=maske(size,[oben+unten]); m.linie(ell(270,249,98,20,.02)+[ell(270,249,98,20,.02)[0]],2.5,(20,10,6),hat); m.linie(oben,3.2); m.linie(unten,5.2)
    # alte Hutteile links/rechts behalten
    alt=maske(size,[[(96,225),(160,225),(160,272),(96,272)],[(384,225),(444,225),(444,277),(384,277)]]); m.im.paste(o,(0,0),alt.filter(ImageFilter.GaussianBlur(1)))
    innen=rueck+vorn; m.form(innen,(118,16,30)); m.form(spl([(214,372),(250,372),(290,384),(310,396)])+vorn,(88,10,22)); m.linie(rueck,5); m.linie(vorn,4.2)
    d=Image.fromarray((binary_dilation(np.asarray(bm)>110,iterations=4)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.9)); m.im.paste(Image.new('RGB',size,(10,8,10)),(0,0),d); m.im.paste(o,(0,0),bm)
    for cx,cy in ((247,250),(336,256)): m.linie([(cx-7,cy+11),(cx+8,cy-9)],6,(120,128,140)); m.linie([(cx+6,cy+12),(cx+15,cy+1)],3,(92,98,108))
    m.im.save(P+'p_unsicht.png')
def blick():
    o=lad('p_blick_7'); size=o.size
    oben=spl([(407,383),(425,372),(450,365),(480,361.5),(530,361),(580,364.5),(620,374),(655,385),(686,400),(703,412)]); unten=spl([(706,411),(697,419),(676,425),(648,428.5),(610,433),(560,433),(505,425),(448,411),(420,399),(404,387)])
    rueck=spl([(503,518),(520,503),(548,491),(580,484),(612,482)]); vorn=spl([(628,492),(606,511),(576,527),(545,545),(528,547),(512,541),(503,530),(500,520)])
    gl=[ell(471.5,415,23.5,28),ell(538.5,411,28.5,32),[(488,403),(512,401),(512,412),(488,415)],[(564,400),(618,402),(624,405),(618,410),(564,411.5)]]
    bm=maske(size,gl); kopf=[(466,405),(466,470),(478,500),(500,520)]+rueck+[(630,470),(654,432),(652,400),(600,380),(480,380)]
    a_=np.asarray(o).astype(int); sp=binary_dilation((a_.sum(2)<600)|((a_[...,0]-a_[...,2])>105),iterations=3); im=harm(o,[kopf],3,sp); m=Mal(im)
    m.form(oben+unten,(104,64,38)); op=ell(553,395,92,21,.10); m.form(op,(42,23,14)); hat=maske(size,[oben+unten]); m.linie(op+[op[0]],2.5,(22,12,8),hat); m.linie(oben,3.2); m.linie(unten,5)
    alt=maske(size,[[(396,362),(444,362),(444,414),(396,414)],[(664,380),(712,380),(712,430),(664,430)]]); m.im.paste(o,(0,0),alt.filter(ImageFilter.GaussianBlur(1)))
    m.form(rueck+vorn,(122,16,30)); m.form(spl([(512,530),(540,516),(580,504),(618,494)])+vorn,(92,11,23)); m.linie(rueck,5); m.linie(vorn,4)
    d=Image.fromarray((binary_dilation(np.asarray(bm)>110,iterations=2)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)); m.im.paste(Image.new('RGB',size,(10,8,10)),(0,0),d); m.im.paste(o,(0,0),bm)
    m.im.save(P+'p_blick.png')
def tuete():
    o=lad('p_tuete_7'); a_=np.asarray(o).astype(int); sp=binary_dilation(np.abs(a_-np.array([219,160,105])).sum(2)>75,iterations=1); R=lambda y:408-(y-218)*43/282-11
    kr=[(min(x,R(y)),y) for x,y in ell(288,391,92,88)]; im=harm(o,[kr,[(262,258),(286,258),(286,288),(262,288)],[(326,262),(350,262),(350,296),(326,296)],[(338,300),(366,318),(356,334),(330,318)]],2,sp); m=Mal(im)
    for i,(cx,cy) in enumerate(((247,318),(331,327))):
        for k in range(7): x=cx-9+k*3; m.kreide([(x,cy-24+abs(k-3)*3.2),(x+1.2,cy+24-abs(k-3)*3.2)],5,seed=11+i*9+k)
        m.kreide(ell(cx,cy,12,25,.03)+[ell(cx,cy,12,25,.03)[0]],5,seed=40+i)
    for k,dy in enumerate((0,2.5,-2)): m.kreide(spl([(222,378+dy),(236,408+dy),(262,430+dy),(290,437+dy),(318,431+dy),(341,411+dy),(352,386+dy)]),8,seed=60+k,deck=.8)
    for s,(x,y) in enumerate(((222,376),(352,384))): m.kreide([(x-9,y+5),(x+9,y-6)],7,seed=70+s)
    m.im.save(P+'p_tuete.png')
def mehl():
    o=lad('p_mehl_7'); size=o.size; oben=spl([(163,240),(190,227),(220,215),(250,206),(285,198),(315,194),(335,192),(352,193)])
    unten=spl([(372,196),(362,210),(338,222),(300,234),(262,244),(222,250),(190,251),(168,249),(163,243)]); im=o.copy()
    weg=maske(size,[[(146,232),(200,212),(235,213),(330,188),(352,216),(380,212),(385,300),(362,330),(350,425),(340,436),(300,440),(240,440),(160,478),(166,440),(206,330),(146,300)]]); hut=maske(size,[spl([(163,243),(176,231),(190,208),(194,176),(212,150),(236,138),(262,138),(284,131),(300,146),(318,178),(345,182),(366,186),(373,196)])+unten])
    ohne=ImageChops.subtract(weg,hut); im.paste(Image.new('RGB',size,(255,255,255)),(0,0),ohne.point(lambda v:255 if v>90 else v)); m=Mal(im)
    m.form(oben+unten,(92,52,30)); op=ell(262,221,84,15,-.19); cl=maske(size,[oben+unten]); m.form(op,(38,20,12),clip=cl); m.linie(op+[op[0]],2.2,(20,10,6),cl); m.linie(oben,3.2); m.linie(unten,4.6)
    w=Image.new('L',size,0); d=ImageDraw.Draw(w); d.rectangle([150,560,372,622],fill=255); hell=np.asarray(o).astype(int).sum(2); strich=Image.fromarray(((hell<745)*255).astype('uint8')); w=ImageChops.multiply(w,strich).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1)); k_=maske(size,[[(345,560),(380,520),(380,625),(350,625)]]); w=ImageChops.subtract(w,k_); m.im.paste(Image.new('RGB',size,(252,252,254)),(0,0),w)
    # weiche Wolkenschatten (keine Striche) + glatte linke Hutspitze
    for pts,a in (([(120,360),(170,330),(230,338),(262,372),(220,392),(150,392)],26),([(250,300),(300,286),(350,306),(352,344),(300,340),(262,330)],22),([(140,500),(200,470),(270,476),(330,500),(300,536),(200,540)],30)):
        f=Image.new('L',size,0); ImageDraw.Draw(f).polygon(spl(pts,True),fill=int(255*a/100)); m.im.paste(Image.new('RGB',size,(214,218,236)),(0,0),f.filter(ImageFilter.GaussianBlur(13)))
    r=random.Random(4)
    for _ in range(70):
        x=150+r.random()*230; y=255+r.random()*230; g=.8+r.random()*2; m.form(ell(x,y,g,g,n=10),(206,209,224))
    # Papas Brille schwebt unter dem Hut (aus dem Fruehstuecksbild)
    b=lad('p_blick_7'); gl=[ell(471.5,415,23.5,28),ell(538.5,411,28.5,32),[(488,403),(512,401),(512,412),(488,415)],[(564,400),(618,402),(624,405),(618,410),(564,411.5)]]; bm=maske(b.size,gl); bo=Image.fromarray((binary_dilation(np.asarray(bm)>110,iterations=2)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)); B=Image.new('RGBA',b.size,(10,8,10,0)); B.paste((10,8,10,255),(0,0),bo); B.paste(b.convert('RGBA'),(0,0),bm); B=B.crop((430,370,640,455)); B=B.rotate(14,Image.BICUBIC,expand=True); B=B.resize((int(B.width*.72),int(B.height*.72)),Image.LANCZOS); m.im.paste(B.convert('RGB'),(236-B.width//2,243-B.height//2),B.getchannel('A'))
    m.im.save(P+'p_mehl.png')
def gross():
    o=lad('p_gross_8'); im=harm(o,[[(552,606),(587,606),(587,621),(552,621)]],1); im=harm(im,[[(574,519),(598,519),(598,528),(574,528)]],1); im.save(P+'p_gross.png')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
