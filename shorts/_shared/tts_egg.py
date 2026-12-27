import json, re, numpy as np, onnxruntime as ort, espeakng_loader, os
from phonemizer.backend import EspeakBackend
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kokoro'); VOC=json.load(open(K+'/tokenizer.json'))['model']['vocab']
_g=EspeakBackend('en-us',preserve_punctuation=True,with_stress=True); _s=None
def ph(text):
    p=_g.phonemize([text],strip=True)[0]
    for a,b in (('ʲ','j'),('r','ɹ'),('x','k'),('ɬ','l'),('ɐ','ə'),('ɚ','əɹ'),('oʊ','O'),('eɪ','A'),('aɪ','I'),('aʊ','W'),('ɔɪ','Y'),('tʃ','ʧ'),('dʒ','ʤ'),('ɜːɹ','ɜɹ'),('ɜː','ɜɹ'),('ː','')): p=p.replace(a,b)
    p=re.sub(r'(^|[.?!] )I ',r'\1ˌI ',p)      # ein "I" am Satzanfang wird sonst verschluckt
    return ''.join(c for c in p if c in VOC)
def say(text,voice='am_michael',speed=1.0,phon=None):
    global _s
    if _s is None: o=ort.SessionOptions(); o.intra_op_num_threads=4; _s=ort.InferenceSession(K+'/model.onnx',o,providers=['CPUExecutionProvider'])
    ids=[VOC[c] for c in (phon or ph(text))]; v=np.fromfile(f'{K}/{voice}.bin',np.float32).reshape(-1,1,256)
    w=_s.run(None,{'input_ids':np.array([[0,*ids,0]],np.int64),'style':v[len(ids)],'speed':np.array([speed],np.float32)})[0].squeeze()
    return w
def trim(w,th=.012,pad=.012,sr=24000):
    e=np.convolve(np.abs(w),np.ones(240)/240,'same'); i=np.where(e>th*max(1e-6,e.max())*3)[0]; a=max(0,i[0]-int(pad*sr)); b=min(len(w),i[-1]+int((pad+.03)*sr)); return w[a:b]
