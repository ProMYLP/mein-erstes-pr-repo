# v_ziehen: die vordere Kuh schwarz-weiss machen wie im ganzen Film
import numpy as np; from PIL import Image, ImageDraw, ImageFilter
im=Image.open('voll/p_v_ziehen_7.png').convert('RGB'); W,H=im.size; f=W/1920; a=np.asarray(im).astype(np.float32); b=a.copy()
# 2 Kuh: braun -> schwarz (nur vordere Kuh, ohne Seil)
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); d.polygon([(x*f,y*f) for x,y in [(556,640),(600,600),(760,590),(900,600),(960,625),(1010,640),(1060,625),(1085,800),(1000,850),(960,900),(900,1080),(560,1080)]],fill=255)
r,g,l=b[...,0],b[...,1],b[...,2]; br=(r-l>32)&(r<205)&(r>g*1.28)&(g<128)&(np.asarray(m)>0)
# Seil ueber dem Ruecken bleibt
s=Image.new('L',(W,H),0); ImageDraw.Draw(s).line([(x*f,y*f) for x,y in [(380,745),(560,690),(700,650),(800,615),(900,592),(1000,560)]],fill=255,width=int(19*f)); br&=~(np.asarray(s)>0)
k=np.asarray(Image.fromarray((br*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))).astype(np.float32)[...,None]/255
g0=(b*np.array([.3,.59,.11])).sum(-1,keepdims=True); z=np.concatenate([g0*.42+10,g0*.40+8,g0*.46+14],-1); b=b*(1-k)+z*k
Image.fromarray(b.clip(0,255).astype(np.uint8)).save('bg/v_ziehen.png'); print('ok',W,H,int(br.sum()))
