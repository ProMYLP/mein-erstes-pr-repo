# Erzaehler: eine Stimme (aus d1a) spricht alle Zeilen in Stapeln.  narr.py [id ...]  (ohne ids: alle fehlenden)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,time,os,torch,numpy as np,soundfile as sf,warnings,logging; warnings.filterwarnings('ignore'); logging.disable(logging.WARNING)
sys.path.insert(0,ROOT+'/long'); from script import S
from qwen_tts import Qwen3TTSModel
O=ROOT+'/long/vo/'; torch.set_num_threads(4); seed=int(os.environ.get('SEED','11')); want=sys.argv[1:]
T="It's November, thirteen fourteen. And you have just done the most dangerous math of your life. The food in your house has to last nine months. You have enough for seven."
m=Qwen3TTSModel.from_pretrained('qbase',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa'); R=m.create_voice_clone_prompt(ref_audio='../long/voice/d1a.wav',ref_text=T)
J=[(i,t) for i,p,t in S if (i in want if want else not os.path.exists(O+i+'.wav'))]; J.sort(key=lambda x:len(x[1])); N=int(os.environ.get('N','9')); t0=time.time(); tot=0
for k in range(0,len(J),N):
    B=J[k:k+N]; torch.manual_seed(seed+k); t=time.time()
    a,sr=m.generate_voice_clone(text=[x[1] for x in B],language=['English']*len(B),voice_clone_prompt=R,max_new_tokens=int(60+len(B[-1][1])*1.5),temperature=.8,subtalker_temperature=.8)
    for (i,_),w in zip(B,a): sf.write(O+i+'.wav',w,sr); tot+=len(w)/sr
    print(f'{k+len(B)}/{len(J)} Stapel {time.time()-t:.0f}s, Ton gesamt {tot:.0f}s, vergangen {time.time()-t0:.0f}s',flush=True)
