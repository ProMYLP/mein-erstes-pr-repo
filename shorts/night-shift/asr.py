import numpy as np, scipy.io.wavfile as wf, json, sys; from scipy.signal import resample_poly; from faster_whisper import WhisperModel
m=WhisperModel('whisper',device='cpu',compute_type='int8',cpu_threads=4)
def hear(x,sr=24000,**k):
    x=np.pad(resample_poly(x,16000//8000,sr//8000).astype(np.float32),(3200,6400)); return list(m.transcribe(x,beam_size=3,language='en',word_timestamps=True,condition_on_previous_text=False,**k)[0])
