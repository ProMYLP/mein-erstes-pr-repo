# nacht.py  macht aus fertigen Bildern Nacht-, Grau- und Daemmerungsfassungen (rein rechnerisch, ohne Malprogramm)
import sys,numpy as np; from PIL import Image,ImageFilter
D='bg/'; H,W=720,1280; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def rd(n): return np.asarray(Image.open(D+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)/255
def wr(n,a): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(D+n+'.png')
def blob(x,y,sx,sy=None): sy=sy or sx; return np.exp(-(((xx-x)/sx)**2+((yy-y)/sy)**2)/2)
def lum(a): return (a@np.array([.3,.59,.11],np.float32))[...,None]
def blur(m,r): return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
C=lambda *v: np.array(v,np.float32)
def flame(a,spots):   # leuchtende Flammen heraussuchen (gelb-orange und hell, nur bei den Feuerstellen)
    r,g,b=a[...,0],a[...,1],a[...,2]; m=((r>.80)&(g>.42)&(r-b>.30)).astype(np.float32); near=np.zeros((H,W),np.float32)
    for x,y,rx,ry in spots: near=np.maximum(near,(((xx-x)/rx)**2+((yy-y)/ry)**2<1).astype(np.float32))
    return blur(m*near,1.6)[...,None]
def tint(a,dark,warm,L,keep=None):
    L=np.clip(L,0,1)[...,None]; o=a*(dark*(1-L)+warm*L); o=o if keep is None else o*(1-keep)+a*keep; return o
def leer(a):   # Fleisch von der Stange nehmen: Wand von links nach rechts ueberbruecken und koernen
    from PIL import ImageDraw
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); T=lambda *p:[(780+x/2,150+y/2) for x,y in p]
    d.polygon(T((484,104),(522,104),(552,300),(545,425),(478,425),(456,330),(456,250)),fill=255)
    d.polygon(T((640,86),(676,86),(722,205),(700,345),(636,345),(600,215),(622,120)),fill=255)
    d.polygon(T((722,82),(752,82),(760,250),(780,340),(752,430),(712,430),(698,345),(722,270)),fill=255)
    d.polygon(T((806,200),(836,200),(856,300),(840,330),(806,330)),fill=255)
    M=np.asarray(m)>0; o=a.copy(); r=np.random.default_rng(3)
    for y in range(H):
        xs=np.flatnonzero(M[y]); 
        if not len(xs): continue
        for seg in np.split(xs,np.flatnonzero(np.diff(xs)>1)+1):
            l,rr=seg[0]-1,seg[-1]+1; cl=np.median(a[max(0,y-2):y+3,max(0,l-5):l+1],axis=(0,1)); cr=np.median(a[max(0,y-2):y+3,rr:rr+6],axis=(0,1)); k=((seg-l)/(rr-l))[:,None]; o[y,seg]=cl*(1-k)+cr*k
    b=np.stack([blur(o[...,i],4) for i in range(3)],-1); g=blur(r.random((H,W)).astype(np.float32),.6)[...,None]; mm=blur(M.astype(np.float32),1.0)[...,None]
    return o*(1-mm)+(b+(g-.5)*.11)*mm
if __name__=='__main__':
    want=sys.argv[1:] or ['shelter_night','shelter_grey','shelter_dusk','cavedark']
    if 'shelter_night' in want:
        a=rd('shelter_in'); F=[(724,400,48,56),(1052,430,66,80)]; f=flame(a,F)
        L=.95*blob(1052,440,330,250)+.72*blob(724,410,250,200)+.20*blob(860,120,420,140)
        o=tint(a,C(.30,.32,.52),C(1.02,.80,.58),L,f); g=(.42*blob(1052,420,120)+.30*blob(724,392,84))[...,None]*C(1,.55,.2); wr('shelter_night',1-(1-o)*(1-g*.75))
    if 'shelter_grey' in want:
        a=leer(rd('shelter_in')); l=lum(a); o=l*.62+a*.38; o=o*C(.84,.90,1.0); o=(o-.5)*.94+.47; f=flame(a,[(724,400,48,56),(1052,430,66,80)]); o=o*(1-f*.8)+a*.86*f*.8; wr('shelter_grey',o)
    if 'shelter_dusk' in want:
        a=rd('shelter_out'); l=lum(a); o=(l*.35+a*.65)*C(.62,.70,.95); o*= (1-.22*np.clip(1-yy/300,0,1))[...,None]
        door=blur(((lum(a)[...,0]<.09)&(xx>600)&(xx<740)&(yy>420)&(yy<620)).astype(np.float32),1.2)[...,None]; g=np.clip((yy-430)/180,0,1)[...,None]
        o=o*(1-door)+(C(.20,.07,.03)*(1-g)+C(.98,.50,.17)*g)*door; h=(.40*blob(668,560,120,90))[...,None]*C(1,.5,.18); wr('shelter_dusk',1-(1-o)*(1-h*.7))
    if 'cavedark' in want:
        a=rd('cavewall'); L=.8*blob(640,470,230,170); o=tint(a,C(.17,.13,.13),C(.98,.80,.60),L); wr('cavedark',o)
