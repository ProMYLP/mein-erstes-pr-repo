import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,time,os,numpy as np,gc; from PIL import Image
P=ROOT+'/'; sys.path.insert(0,P+'film'); sys.path.insert(0,P+'ml'); O=P+'film/bg/'
from bgs import B,ST
W,H=int(os.environ.get('W',1280)),int(os.environ.get('H',720)); seed=int(os.environ.get('SEED',7)); want=sys.argv[1:] or list(B)
import openvino_genai as g, openvino as ov
base=[n for n in want if isinstance(B[n],str) and (sys.argv[1:] or not os.path.exists(O+n+'.png'))]; ed=[n for n in want if not isinstance(B[n],str) and (sys.argv[1:] or not os.path.exists(O+n+'.png'))]
t0=time.time()
if base:
    p=g.Text2ImagePipeline(P+'ml/klein8','CPU'); print('geladen',round(time.time()-t0),flush=True)
    for n in base:
        t=time.time(); a=p.generate(B[n]+ST,width=W,height=H,num_inference_steps=4,rng_seed=seed).data[0]; Image.fromarray(a).save(O+n+'.png'); print(n,round(time.time()-t),'s, gesamt',round(time.time()-t0),flush=True)
    del p; gc.collect()
if ed:
    p=g.Image2ImagePipeline(P+'ml/klein8','CPU')
    for n in ed:
        if os.path.exists(O+n+'.png') and not sys.argv[1:]: continue
        s,q=B[n]; t=time.time(); im=np.asarray(Image.open(O+s+'.png').convert('RGB').resize((W,H)),dtype=np.uint8)[None].copy(); a=p.generate(q+ST,ov.Tensor(im),width=W,height=H,num_inference_steps=4,rng_seed=seed).data[0]; Image.fromarray(a).resize((1280,720),Image.LANCZOS).save(O+n+'.png'); print(n,'(aus',s+')',round(time.time()-t),'s, gesamt',round(time.time()-t0),flush=True)
print('FERTIG',round(time.time()-t0),flush=True)
print('SPITZE',[l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0],'kB',flush=True)
