# Erfundene Steinzeit-Sprache: jede Silbe gehoert zu einem Zeichen in den Sprechblasen.  -> stim/<name>.wav (48 kHz)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,numpy as np,scipy.io.wavfile as wf; P=ROOT+'/'; os.chdir(P+'tts'); sys.path.insert(0,P+'tts'); from tts_egg import say,trim,VOC
SI={0:'mˈɑ',1:'nɑ',2:'sˈO',3:'kˈɑ',4:'tˈɛ',5:'lˈi',6:'ɡlˈʌk',7:'ʃɑ'}
g=lambda *k,e='!': ' '.join(SI[i] for i in k)+e
VO=dict(boss=('af_sky',1.30),boss2=('af_heart',1.27),mom=('af_sarah',.98),dad=('am_onyx',.86),nana=('af_bella',.84),bro=('am_puck',1.04),du=('am_liam',1.04))
L=[('name_lang','boss',g(1,4,6,2,0,5,3,7,e='.'),1.12),('name_du','du','kˈə… pətˈk… ɡˈəl…?',.8),('frage_dad','dad',g(1,4,e='?'),1.),('frage_nana','nana',g(6,2,0,e='?'),1.),('frage_mom','mom',g(3,7,e='?'),1.),('frage_bro','bro',g(5,1,e='?'),1.),('frage_boss','boss',g(0,6,e='?'),1.),
 ('behalten','boss',g(4,1,6,e='?'),.92),('behalten2','boss2',g(4,1,6,e='?'),.92),('nein','boss',g(3,7),1.05),('sorry','du',g(2,5,e='…'),.85),('mama','boss','mˈɑmɑ!',.9),('schimpf','boss',g(3,7,1)+' '+g(3,7),1.05),('ruf_dad','dad','ɡlˈʌk nɑ ɡlˈʌk!',.8),('ruf_bro','bro','ɡlˈʌk nɑ ɡlˈʌk!',.82),('ruf_nana','nana','ɡlˈʌk nɑ ɡlˈʌk!',.8),('ruf_mom','mom','ɡlˈʌk nɑ ɡlˈʌk!',.78),('wow','dad','ˈoʊ!'.replace('oʊ','O'),.8)]
want=sys.argv[1:]
for n,v,p,s in L:
    if want and n not in want: continue
    bad=[c for c in p if c not in VOC]; vo,pi=VO[v]; w=trim(say('',vo,s/pi,phon=''.join(c for c in p if c in VOC))); x=np.interp(np.arange(0,len(w)-1,pi/2),np.arange(len(w)),w); x=x/np.abs(x).max()*.8; wf.write(P+f'film/stim/{n}.wav',48000,(x*32767).astype(np.int16)); print(n,v,p,round(len(x)/48000,2),'s',('fehlt '+' '.join(bad)) if bad else '',flush=True)
