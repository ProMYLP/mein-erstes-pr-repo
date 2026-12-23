# Bilder scharf vergroessern (Real-ESRGAN anime 6B, BSD-3), Ergebnis 2560x1440 JPEG.   up.py bild.png ziel.jpg ...
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,glob,time,numpy as np,torch,torch.nn as nn,torch.nn.functional as F; from safetensors import safe_open; from PIL import Image
import os; torch.set_num_threads(int(os.environ.get("TH","4"))); C=lambda a,b: nn.Conv2d(a,b,3,1,1); L=lambda x: F.leaky_relu(x,.2)
class RDB(nn.Module):
    def __init__(s,n=64,g=32): super().__init__(); s.conv1=C(n,g); s.conv2=C(n+g,g); s.conv3=C(n+2*g,g); s.conv4=C(n+3*g,g); s.conv5=C(n+4*g,n)
    def forward(s,x):
        a=L(s.conv1(x)); b=L(s.conv2(torch.cat((x,a),1))); c=L(s.conv3(torch.cat((x,a,b),1))); d=L(s.conv4(torch.cat((x,a,b,c),1))); return s.conv5(torch.cat((x,a,b,c,d),1))*.2+x
class RRDB(nn.Module):
    def __init__(s): super().__init__(); s.rdb1=RDB(); s.rdb2=RDB(); s.rdb3=RDB()
    def forward(s,x): return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class Net(nn.Module):
    def __init__(s): super().__init__(); s.conv_first=C(3,64); s.body=nn.ModuleList([RRDB() for _ in range(6)]); s.conv_body=C(64,64); s.conv_up1=C(64,64); s.conv_up2=C(64,64); s.conv_hr=C(64,64); s.conv_last=C(64,3)
    def forward(s,x):
        f=s.conv_first(x); y=f
        for b in s.body: y=b(y)
        f=f+s.conv_body(y); f=L(s.conv_up1(F.interpolate(f,scale_factor=2))); f=L(s.conv_up2(F.interpolate(f,scale_factor=2))); return s.conv_last(L(s.conv_hr(f)))
n=Net().eval(); f=safe_open(glob.glob(ROOT+'/ml/up6/*.safetensors')[0],'pt'); sd={}
for k in f.keys():
    t=f.get_tensor(k).float(); sd[k]=t.permute(0,3,1,2).contiguous() if t.ndim==4 and t.shape[1]==3 and t.shape[2]==3 else t
miss=n.load_state_dict(sd,strict=False); assert not miss.missing_keys, miss; n=n.to(memory_format=torch.channels_last)
def up(src,dst,W=2560,H=1440):
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255; x=torch.tensor(im).permute(2,0,1)[None].to(memory_format=torch.channels_last); h=x.shape[2]; T=int(os.environ.get("TILE","240")); o=[]
    with torch.inference_mode(), torch.autocast('cpu',dtype=torch.bfloat16):
        for y in range(0,h,T):
            a,b=max(0,y-12),min(h,y+T+12); r=n(x[:,:,a:b]).float(); o.append(r[:,:,(y-a)*4:(y-a)*4+4*(min(h,y+T)-y)])
    r=torch.cat(o,2)[0].clamp(0,1).permute(1,2,0).numpy(); Image.fromarray((r*255+.5).astype(np.uint8)).resize((W,H),Image.LANCZOS).save(dst,quality=95,subsampling=0)
if __name__=='__main__':
    for a,b in zip(sys.argv[1::2],sys.argv[2::2]): t=time.time(); up(a,b); print(b,round(time.time()-t,1),flush=True)
