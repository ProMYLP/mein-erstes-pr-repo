# finalasr.py [tondatei]  Fertige Mischung Zeile fuer Zeile mit Spracherkennung anhoeren und mit dem Text vergleichen
import sys,os,json,numpy as np,scipy.io.wavfile as wf; from scipy.signal import resample_poly
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; f=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else P+'film/audio/mix_final.wav'; TEIL=[int(z) for z in (sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')]; sys.argv=[sys.argv[0],'zz']; os.chdir(P+'tts'); sys.path[:0]=[P+'film',P+'tts']; import align as A; from script import S; import asr
sr,x=wf.read(f); x=(x.astype(np.float32)/32768).mean(1) if x.ndim>1 else x.astype(np.float32)/32768; T={l['id']:l for l in json.load(open(P+'film/web/timing.json'))['lines']}; bad=n=0
tk=lambda s: [a for a,_,_ in A.expand([(w,0,1) for w in s.split()])]
for s in S[TEIL[0]::TEIL[1]]:
    i,t=s[0],s[2]; l=T[i]; q=x[int(max(0,l['t0']-.25)*sr):int((l['t1']+.35)*sr)]; h=' '.join(z.text.strip() for z in asr.hear(resample_poly(q,1,2),24000)); a,b=tk(t),tk(h); d=A.lev(a,b); n+=len(a)
    if d: bad+=d; print(i,d,'|',h,flush=True)
print('Worte',n,'abweichend',bad,flush=True)
