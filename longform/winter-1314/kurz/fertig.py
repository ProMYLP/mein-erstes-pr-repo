# Stuecke zusammensetzen, Ton dazu:  python3 fertig.py <a|b|c> <ziel.mp4>
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,subprocess,sys
K=ROOT+'/kurz/'; k,out=sys.argv[1:3]; I=sorted(json.load(open(K+f'web/shots_{k}.json')),key=lambda s:s['f0']); D=K+f'web/seg_{k}/'
nm=lambda a:a.replace(':','_').replace('>','n').replace('+','p').replace('-','m'); L=[]; e=0
for s in I:
    f=D+nm(s['at'])+'.mp4'; m=json.load(open(f[:-4]+'.json')); assert m['f0']==s['f0'] and m['len']==s['f1']-s['f0'] and s['f0']==e,(s,m,e); e=s['f1']; L.append(f"file '{f}'")
open(K+f'liste_{k}.txt','w').write('\n'.join(L)); T=json.load(open(K+f'web/timing_{k}.json'))['end']; print('Stuecke',len(L),'Bilder',e,'soll',round(T*30))
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',K+f'liste_{k}.txt','-i',K+f'mix_{k}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-t',f'{e/30:.4f}','-movflags','+faststart',out],check=True)
q=subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration,color_space,pix_fmt,sample_rate,channels','-show_entries','format=duration,size,bit_rate','-of','compact',out],capture_output=True,text=True).stdout; print(q)
