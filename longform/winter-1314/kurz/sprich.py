import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,time,os,torch,soundfile as sf,warnings,logging; warnings.filterwarnings('ignore'); logging.disable(logging.WARNING)
sys.path.insert(0,ROOT+'/kurz'); from zeilen import N; from qwen_tts import Qwen3TTSModel
O=ROOT+'/kurz/vo/'; torch.set_num_threads(4)
T="It's November, thirteen fourteen. And you have just done the most dangerous math of your life. The food in your house has to last nine months. You have enough for seven."
m=Qwen3TTSModel.from_pretrained('qbase',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa'); R=m.create_voice_clone_prompt(ref_audio='../long/voice/d1a.wav',ref_text=T)
J=[(i,k,t) for i,t in N.items() if not sys.argv[1:] or i in sys.argv[1:] for k in range(int(os.environ.get('K','3')))]; J.sort(key=lambda x:len(x[2])); t0=time.time(); S0=int(os.environ.get('SEED','900'))
for q in range(0,len(J),12):
    B=J[q:q+12]; torch.manual_seed(S0+q); a,sr=m.generate_voice_clone(text=[x[2] for x in B],language=['English']*len(B),voice_clone_prompt=R,max_new_tokens=int(60+len(B[-1][2])*1.5),temperature=.85,subtalker_temperature=.8)
    for (i,k,_),w in zip(B,a): sf.write(f'{O}{i}_{k+int(os.environ.get("K0","0"))}.wav',w,sr); print(i,k,round(len(w)/sr,2),flush=True)
    print('Stapel',round(time.time()-t0),flush=True)
print('FERTIG',flush=True)
