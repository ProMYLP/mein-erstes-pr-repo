# Real-ESRGAN anime 6B (BSD-3) als OpenVINO-Netz: schneller ohne AMX.   upov.py [namen]  -> web/bgx/<name>.jpg (2560x1440)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,time,glob,numpy as np,openvino as ov,openvino.opset13 as op; from safetensors import safe_open; from PIL import Image
P=ROOT+'/'; TILE=int(os.environ.get('TILE','120')); PAD=12
f=safe_open(glob.glob(P+'ml/up6/*.safetensors')[0],'pt'); sd={}
for k in f.keys():
    t=f.get_tensor(k).float(); t=t.permute(0,3,1,2) if t.ndim==4 and t.shape[1]==3 and t.shape[2]==3 else t; sd[k]=t.contiguous().numpy()
def build(H,W=1280):
    x=op.parameter([1,3,H,W],np.float32); K=lambda v: op.constant(np.asarray(v,np.float32))
    def C(n,a): return op.add(op.convolution(a,K(sd[n+'.weight']),[1,1],[1,1],[1,1],[1,1]),K(sd[n+'.bias'].reshape(1,-1,1,1)))
    L=lambda a: op.prelu(a,K([.2])); cat=lambda *a: op.concat(list(a),1)
    def rdb(p,z):
        a=L(C(p+'.conv1',z)); b=L(C(p+'.conv2',cat(z,a))); c=L(C(p+'.conv3',cat(z,a,b))); d=L(C(p+'.conv4',cat(z,a,b,c))); return op.add(op.multiply(C(p+'.conv5',cat(z,a,b,c,d)),K(.2)),z)
    up2=lambda a: op.interpolate(a,op.constant(np.array([2.,2.],np.float32)),'nearest','scales',axes=op.constant(np.array([2,3],np.int64)),coordinate_transformation_mode='asymmetric',nearest_mode='floor')
    q=C('conv_first',x); y=q
    for i in range(6):
        z=y
        for j in (1,2,3): z=rdb(f'body.{i}.rdb{j}',z)
        y=op.add(op.multiply(z,K(.2)),y)
    q=op.add(q,C('conv_body',y)); q=L(C('conv_up1',up2(q))); q=L(C('conv_up2',up2(q))); return ov.Model([C('conv_last',L(C('conv_hr',q)))],[x])
core=ov.Core(); H=TILE+2*PAD; net=core.compile_model(build(H),'CPU',{'PERFORMANCE_HINT':'LATENCY','INFERENCE_PRECISION_HINT':'f32'}); rq=net.create_infer_request()
def up(src,dst,W=2560,HH=1440):
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32).transpose(2,0,1)[None]/255; h=im.shape[2]; pad=np.pad(im,((0,0),(0,0),(PAD,PAD+TILE),(0,0)),mode='reflect' if h>PAD+TILE else 'edge'); o=[]
    for y in range(0,h,TILE): r=rq.infer([pad[:,:,y:y+H]])[0]; n=min(TILE,h-y); o.append(r[:,:,PAD*4:PAD*4+n*4].copy())
    r=np.clip(np.concatenate(o,2)[0],0,1).transpose(1,2,0); Image.fromarray((r*255+.5).astype(np.uint8)).resize((W,HH),Image.LANCZOS).save(dst,quality=95,subsampling=0)
if __name__=='__main__':
    O=P+'film/web/bgx/'; S=P+'film/bg/'; W=sys.argv[1:] or [x[:-4] for x in sorted(os.listdir(S)) if x.endswith('.png') and x[:-4] not in ('skin','earth','highwall')]
    for x in W:
        if os.path.exists(O+x+'.jpg') and os.path.getmtime(O+x+'.jpg')>os.path.getmtime(S+x+'.png') and not sys.argv[1:]: continue
        t=time.time(); up(S+x+'.png',O+x+'.tmp.jpg'); os.replace(O+x+'.tmp.jpg',O+x+'.jpg'); print(x,round(time.time()-t,1),flush=True)
    print('fertig',flush=True)
