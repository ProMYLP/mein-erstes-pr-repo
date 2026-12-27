import numpy as np, scipy.io.wavfile as wf, json, sys; from scipy.signal import resample_poly; from faster_whisper import WhisperModel
m=WhisperModel('whisper',device='cpu',compute_type='int8',cpu_threads=int(__import__('os').environ.get('ASRT','4')))
def hear(x,sr=24000,**k):
    x=np.pad(resample_poly(x,16000//8000,sr//8000).astype(np.float32),(3200,6400)); return list(m.transcribe(x,beam_size=3,language='en',word_timestamps=True,condition_on_previous_text=False,**k)[0])
if __name__=='__main__':
    for v in ('am_michael','am_fenrir','am_puck'): print(v,'|',' / '.join(' '.join(s.text.strip() for s in hear(wf.read(f'out/{v}_{i}.wav')[1])) for i in range(10)))
    for v in ('am_fenrir','am_santa'):
        for n in ('huss','ho'): print(v,n,' '.join(s.text.strip() for s in hear(wf.read(f'out/{v}_{n}.wav')[1])))
    x=[[ (w.word.strip(),round(w.start-.2,2),round(w.end-.2,2)) for s in hear(wf.read(f'out/am_fenrir_{i}.wav')[1]) for w in s.words] for i in range(10)]; json.dump(x,open('words.json','w')); print(x[0]); print(x[9])
