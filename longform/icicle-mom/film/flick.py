# flick.py  behebt kleine Malfehler per Rechnung (Lichtschalter, Klinken, Lampenglas, Leiter ausschneiden ...)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import os,sys,shutil,numpy as np; from PIL import Image,ImageDraw,ImageFilter
D=ROOT+'/film/bg/'; O=ROOT+'/film/bg0/'; W=sys.argv[1:]
def lade(n):
    if not os.path.exists(O+n+'.png') or os.path.getmtime(D+n+'.png')>os.path.getmtime(O+n+'.png')+3600*9: shutil.copy2(D+n+'.png',O+n+'.png')
    return np.asarray(Image.open(O+n+'.png').convert('RGB')).astype(np.float32)
def weich(h,w,r=2):
    m=np.zeros((h,w),np.float32); m[r:h-r,r:w-r]=1; return np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r*.7))).astype(np.float32)[...,None]/255
rs=np.random.RandomState(3)
def korn(a,h,w,s=4): return rs.normal(0,s,(h,w,1)).astype(np.float32)
def senk(a,x0,x1,y0,y1,n=4,s=3):   # Spalten von oben und unten auffuellen
    h,w=y1-y0,x1-x0; o=np.median(a[y0-n:y0,x0:x1],0); u=np.median(a[y1:y1+n,x0:x1],0); t=np.linspace(0,1,h)[:,None,None]; f=o[None]*(1-t)+u[None]*t+korn(a,h,w,s); m=weich(h,w,1); a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+f*m
def quer(a,x0,x1,y0,y1,n=5,s=3,gl=0):   # Zeilen von links und rechts auffuellen
    h,w=y1-y0,x1-x0; l=np.median(a[y0:y1,x0-n:x0],1); r=np.median(a[y0:y1,x1:x1+n],1)
    if gl:
        k=np.ones(gl)/gl; g=lambda q: np.stack([np.convolve(np.pad(q[:,c],gl//2,mode='edge'),k,'valid')[:h] for c in range(3)],1); l,r=g(l),g(r)
    t=np.linspace(0,1,w)[None,:,None]; f=l[:,None]*(1-t)+r[:,None]*t+korn(a,h,w,s); m=weich(h,w,1); a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+f*m
def mal(a,fn,s=4):   # mit Kantenglaettung hineinzeichnen; fn(draw, massstab)
    h,w=a.shape[:2]; im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); fn(ImageDraw.Draw(im),s); im=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(np.float32); al=im[...,3:]/255; return a*(1-al)+im[...,:3]*al
def ring(cx,cy,r=8):
    def f(d,s):
        q=lambda x: x*s
        d.ellipse([q(cx-5),q(cy-12),q(cx+5),q(cy-2)],fill=(150,112,60,255),outline=(16,10,16,255),width=int(1.6*s))
        d.ellipse([q(cx-r-1.8),q(cy-r+4-1.8),q(cx+r+1.8),q(cy+r+4+1.8)],outline=(16,10,16,255),width=int(6.6*s)); d.ellipse([q(cx-r),q(cy-r+4),q(cx+r),q(cy+r+4)],outline=(176,132,70,255),width=int(3.2*s))
    return f
def sichern(n,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(D+n+'.png'); print(n,'ok')
def corridor():
    a=lade('corridor'); quer(a,491,517,307,339,3,4)
    for x0,x1,l0,l1 in [(447,466,424,451),(706,725,686,710),(824,842,836,863)]: senk(a,l0,l1,352,367); senk(a,x0,x1,342,391)
    for c in (456,715,833): a=mal(a,ring(c,362))
    sichern('corridor',a)
def bedroom_v():
    a=lade('bedroom_v'); senk(a,530,547,188,220)
    quer(a,612,684,344,382,4,3,5); quer(a,628,668,326,388,4,3,5)
    def flamme(d,s):
        cx,cy=648,384; P=[(0,-34),(5,-22),(9,-12),(8,-4),(3,1),(-3,1),(-8,-4),(-9,-12),(-4,-22)]; Q=[(0,-20),(4,-10),(4,-4),(0,0),(-4,-4),(-4,-10)]
        d.polygon([((cx+x)*s,(cy+y)*s) for x,y in P],fill=(255,206,92,255),outline=(24,12,14,255)); d.line([((cx+x)*s,(cy+y)*s) for x,y in P+P[:1]],fill=(24,12,14,255),width=int(1.8*s),joint='curve'); d.polygon([((cx+x)*s,(cy+y)*s) for x,y in Q],fill=(255,246,206,255))
    a=mal(a,flamme); sichern('bedroom_v',a)
def atrium():
    a=lade('atrium'); quer(a,151,180,158,171); quer(a,1136,1171,139,160)
    def bez(P,n=14):
        o=[]
        for k in range(len(P)-1):
            p0=P[max(0,k-1)]; p1=P[k]; p2=P[k+1]; p3=P[min(len(P)-1,k+2)]
            for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*((2*p1[c])+(-p0[c]+p2[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t*t+(-p0[c]+3*p1[c]-3*p2[c]+p3[c])*t**3) for c in (0,1)))
        return o+[P[-1]]
    def tuch(d,s):
        K=(30,24,28,255); F=(238,235,230,255); q=lambda L:[(x*s,y*s) for x,y in L]
        A=bez([(1121,313),(1132,317),(1146,314),(1160,317),(1171,330),(1176,352),(1177,378),(1168,388),(1150,383),(1130,379),(1114,372),(1109,350),(1112,328),(1121,313)]); d.polygon(q(A),fill=F); d.polygon(q(bez([(1160,317),(1171,330),(1176,352),(1177,378),(1168,388),(1164,360),(1156,336),(1160,317)])),fill=(206,203,208,255)); d.line(q(A),fill=K,width=int(2.1*s),joint='curve')
        for L in ([(1124,318),(1136,334),(1152,350),(1172,366)],[(1118,326),(1130,348),(1148,366),(1168,380)],[(1113,342),(1124,360),(1140,374)],[(1138,318),(1150,328),(1162,342),(1173,352)]): d.line(q(bez(L)),fill=(104,98,108,255),width=int(1.3*s),joint='curve')
    a=mal(a,tuch); sichern('atrium',a)
def room():
    a=lade('room'); s=4; h,w=a.shape[:2]; m=Image.new('L',(w*s,h*s),0); d=ImageDraw.Draw(m); q=lambda L:[(x*s,y*s) for x,y in L]
    d.polygon(q([(568.8,237.4),(587.6,237.4),(580.8,607),(556.4,607)]),fill=255); d.polygon(q([(694.4,236.8),(717.4,236.8),(735,607),(708.4,607)]),fill=255)
    for y0,y1 in [(279.4,295.4),(334,350.8),(398,416.2),(465,484.2),(534,555.8)]: d.polygon(q([(576,y0+.6),(704,y0-.4),(706,y1-.6),(574,y1+.4)]),fill=255)
    m=m.resize((w,h),Image.LANCZOS); im=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); im.putalpha(m); im.save(D+'leiter.png')
    b=a.copy(); quer(b,550,743,254,570,7,4,9); quer(b,550,743,232,262,7,3,0); quer(b,550,743,556,612,7,3,0); sichern('room0',b); 
def night():
    a=lade('night'); quer(a,1079,1149,240,317,3,3,11)
    def gie(d,s):
        w=tuple(int(v) for v in np.median(a[319:323,1092:1138].reshape(-1,3),0))+(255,); K=(14,12,24,255); T=[(1077,319),(1113,297),(1149,319)]; U=[(1088,316.4),(1113,301.4),(1138,316.4)]
        d.polygon([(x*s,y*s) for x,y in T],fill=w); d.line([(x*s,y*s) for x,y in T+T[:2]],fill=K,width=int(1.9*s),joint='curve'); d.polygon([(x*s,y*s) for x,y in U],fill=(140,142,164,255)); d.line([(x*s,y*s) for x,y in U+U[:2]],fill=(70,70,92,255),width=int(1.1*s),joint='curve')
    a=mal(a,gie); sichern('night',a)
def gate():
    a=lade('gate')
    for x0,x1,y0,y1 in [(506,529,338,382),(778,803,338,383),(480,504,312,393),(806,831,326,393)]: senk(a,x0,x1,y0,y1,3,2)
    for c in (518,791): a=mal(a,ring(c,356,7))
    sichern('gate',a)
F=dict(night=night,gate=gate,corridor=corridor,bedroom_v=bedroom_v,atrium=atrium,room=room)
for n in (W or F): F[n]()
