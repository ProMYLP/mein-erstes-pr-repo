# ersatz.py  baut vier fehlende Hintergruende rein rechnerisch aus fertigen Bildern
import sys; from nacht import *
import os; from PIL import ImageDraw
S=1.6   # Koordinaten unten in 800x450-Einheiten
def poly(*p,r=6):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in p],fill=255); return blur(np.asarray(m).astype(np.float32)/255,r)[...,None]
def flicken(a,m,dx,dy=0): return a*(1-m)+np.roll(a,(int(dy*S),int(dx*S)),(0,1))*m
want=sys.argv[1:] or ['skin','highwall','kalnight','stormcome']
if 'skin' in want:
    a=np.asarray(Image.open('bgalt/skin.png').convert('RGB').resize((W,H))).astype(np.float32)/255
    a=flicken(a,poly((512,-20),(646,-20),(630,44),(603,72),(588,96),(556,122),(520,122),r=9),124)     # Messer oben: Fell von links
    a=flicken(a,poly((532,340),(598,362),(626,410),(664,470),(560,490),(536,420),r=9),128)               # Messer unten
    a=flicken(a,poly((656,236),(704,238),(764,262),(761,312),(730,314),(656,286),r=7),118)               # Klinge rechts
    b=a[::-1,::-1].copy(); k=1/(1+np.exp(-(xx-W*.5)/34))[...,None]; o=b*(1-k)+a*k; r=np.random.default_rng(5); o=o+(blur(r.random((H,W)).astype(np.float32),.7)[...,None]-.5)*.10*np.exp(-((xx-W*.5)/170)**2)[...,None]; wr('skin',o)
if 'highwall' in want:
    a=np.asarray(Image.open('bgalt/highwall.png').convert('RGB').resize((W,H))).astype(np.float32)/255; t=rd('blankwall'); l=lum(t)[...,0]
    im=Image.fromarray((l[int(20*S):int(395*S),int(45*S):int(760*S)]*255).astype(np.uint8)).resize((W,H),Image.LANCZOS); l=np.asarray(im)[:,::-1].astype(np.float32)/255; d=np.clip(l/(blur(l,26)+.02),.25,1.12)
    d2=lum(rd('gap'))[...,0]*0+1; hell=lum(a)[...,0]; sat=a.max(-1)-a.min(-1); m=((blur(hell,1.0)>.70)&(sat<.34)).astype(np.float32); 
    q=Image.fromarray((m*255).astype(np.uint8)); ImageDraw.Draw(q); n=np.asarray(q)>0; pass
    # nur die grosse helle Flaeche (vom Mittelpunkt aus fuellen)
    f=Image.fromarray((n*255).astype(np.uint8)).copy(); ImageDraw.floodfill(f,(W//2,H//2),128); print('gefuellt',(np.asarray(f)==128).mean()); n=blur((np.asarray(f)==128).astype(np.float32),1.2)[...,None]
    r=np.random.default_rng(8); big=blur(np.asarray(Image.fromarray((r.random((9,16))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)/255,20); wall=C(.80,.73,.63)*(.90+.22*big[...,None])*d[...,None]; wall=wall*(.80+.30*blob(420,430,420,330)[...,None]); wall=wall*(1-.30*np.clip(((xx-640)/760)**2+((yy-330)/430)**2,0,1))[...,None]; g=np.clip(1-a[...,2:3],0,1)*C(.55,.30,.05)
    wr('highwall',a*(1-n)+(wall+g*.5)*n)
if 'kalnight' in want:
    a=rd('kalahari'); r,g,b=a[...,0],a[...,1],a[...,2]; sky=((b>r+.02)&(yy<249*S)).astype(np.float32); sky=blur(sky,1.0)[...,None]; q=np.random.default_rng(11)
    grad=(1-yy/(250*S))[...,None]; N=C(.16,.18,.36)*(1-grad)+C(.055,.075,.20)*grad; st=np.zeros((H,W),np.float32)
    for _ in range(420):
        x,y=q.integers(2,W-2),int(q.random()**1.25*245*S)+1; v=q.random()**2.2; st[y,x]=max(st[y,x],.55+.45*v)
        if v>.45: st[y,x-1]=st[y,x+1]=st[y-1,x]=st[y+1,x]=max(st[y,x-1],.35*v)
        if v>.86: st[y-1:y+2,x-1:x+2]=np.maximum(st[y-1:y+2,x-1:x+2],.8)
    band=np.exp(-((yy-(70*S+(xx-W/2)*.16))/(38*S))**2)[...,None]*.10*(.6+.8*blur(q.random((H,W)).astype(np.float32),18)[...,None]*1.2); N=N+band*C(.75,.8,1.)+st[...,None]*C(1,.97,.9); L=blob(850,650,330,210)*1.0+blob(850,600,520,330)*.35
    land=tint(a,C(.24,.24,.44),C(1.12,.86,.62),L); wr('kalnight',land*(1-sky)+N*sky)
if 'stormcome' in want:
    a=rd('steppe'); t=np.asarray(Image.open('bg/rocktop.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)/255; r,g,b=a[...,0],a[...,1],a[...,2]; edge=np.interp(np.arange(W)/S,[0,60,110,190,260,330,440,500,620,700,800],[156,164,170,176,186,192,192,180,162,154,148])*S
    sky=blur((yy<edge[None,:]-1).astype(np.float32),1.0)[...,None]; im=Image.fromarray((t[:int(216*S)]*255).astype(np.uint8)).resize((W,int(200*S)),Image.LANCZOS); s=np.zeros_like(a); s[:int(200*S)]=np.asarray(im).astype(np.float32)/255; s=s[:,::-1]*C(.92,.94,.98); l=lum(a); G=(l*.55+a*.45)*C(.66,.70,.80); sh=(1-.35*np.clip((xx-W*.35)/(W*.65),0,1))[...,None]; wr('stormcome',(G*sh)*(1-sky)+s*sky)
if __name__=='__main__':
    n=['skin','highwall','kalnight','stormcome']; O=Image.new('RGB',(1600,900))
    for i,x in enumerate(n):
        if os.path.exists(f'bg/{x}.png'): O.paste(Image.open(f'bg/{x}.png').convert('RGB').resize((800,450)),((i%2)*800,(i//2)*450))
    O.save('n6.jpg',quality=88)
