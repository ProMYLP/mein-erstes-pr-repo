# vcheck.py <video>  Zeitstempel, Dekodierung, schwarze/eingefrorene Stellen, Lautheit (parallel)
import sys,subprocess as sp,json,re
from concurrent.futures import ThreadPoolExecutor as T
f=sys.argv[1]
def run(*a): return sp.run(a,capture_output=True,text=True)
def pts():
    r=run('ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,dts_time,flags','-of','csv=p=0',f).stdout.split('\n'); P=sorted(float(x.split(',')[0]) for x in r if x and x.split(',')[0]!='N/A'); d=[round((b-a)*30,3) for a,b in zip(P,P[1:])]; bad=[(i,x) for i,x in enumerate(d) if abs(x-1)>.02]; return f'Bilder {len(P)}, erstes {P[0]:.3f}, letztes {P[-1]:.3f}, falsche Abstaende {len(bad)} {bad[:5]}'
def dec():
    r=run('ffmpeg','-hide_banner','-nostats','-xerror','-threads','2','-i',f,'-an','-vf','scale=480:-2,blackdetect=d=0.4:pix_th=0.08,freezedetect=n=0.0004:d=0.7','-f','null','-'); e=r.stderr; return f'Dekodierung Code {r.returncode}; schwarz: '+' '.join(re.findall(r'black_start:[\d.]+ black_end:[\d.]+',e))[:600]+'; eingefroren: '+' '.join(f'{a}s({b})' for a,b in zip(re.findall(r'freeze_start: ([\d.]+)',e),re.findall(r'freeze_duration: ([\d.]+)',e)))[:900]
def loud():
    e=run('ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-').stderr[-900:]; return 'Ton: '+' '.join(re.findall(r'(?:I|LRA|Peak):\s+-?[\d.]+ \w+',e))
with T(3) as x:
    for r in [x.submit(q) for q in (pts,dec,loud)]: print(r.result())
