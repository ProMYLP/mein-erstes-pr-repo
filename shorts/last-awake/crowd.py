# Jubelnde Stadt: viele Kokoro-Stimmen rufen kurz "Yay!", "Woohoo!", "Yeah!" -> crowd.npz (24 kHz)
import numpy as np, sys; from fractions import Fraction; from scipy.signal import resample_poly
import tts_egg as tts; from tts_egg import *
V=['af_heart','af_bella','af_nicole','af_sarah','af_sky','am_adam','am_eric','am_puck','am_onyx','bf_emma','bm_george','bm_lewis']
W=['Yay!','Woo hoo!','Yeah!','Hooray!']; o={}
for i,v in enumerate(V):
    for j,s in enumerate(W):
        if (i+j)%2 and j: continue
        try: x=trim(say(s,v,.92),th=.01,pad=.01)
        except Exception as e: print(v,s,repr(e)[:80]); continue
        k=[1.0,1.12,1.28,.94,1.2,1.0,1.1,1.3,.92,1.1,1.0,.95][i]; q=Fraction(1/k).limit_denominator(40); y=resample_poly(x,q.numerator,q.denominator); o[f'{v}_{j}']=(y/abs(y).max()).astype(np.float32)
np.savez('./crowd.npz',**o); print(len(o),'Rufe; Laengen',[round(len(x)/24000,2) for x in o.values()])
