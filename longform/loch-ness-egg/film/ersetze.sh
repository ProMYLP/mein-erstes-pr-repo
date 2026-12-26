#!/bin/bash
# ersetze.sh <fertig.mp4> <szene>   eine Szene im fertigen Film austauschen, ohne alles neu zu kodieren:
# geschnitten wird nur an Schluesselbildern, der Rest bleibt Bit fuer Bit gleich.  Ton kommt neu aus audio/mix_final.wav
set -e; F="$(realpath "$1")"; cd "$(dirname "$0")"; mkdir -p teile
python3 - "$F" "$2" <<'P'
import json,sys,subprocess
F,at=sys.argv[1:]; S=json.load(open('web/shots.json')); s=[x for x in S if x['at']==at][0]; nm=lambda a:a.replace(':','_').replace('>','n').replace('+','p')
o=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,flags','-of','default=nw=1',F],capture_output=True,text=True).stdout.split('\n'); K=[]; n=0
for l in o:
    k,_,v=l.partition('=')
    if k=='pts': p=int(v); n+=1
    elif k=='flags' and 'K' in v: K.append(p//512)
a=max(k for k in K if k<=s['f0']); b=min([k for k in K if k>=s['f1']]+[n]); M=[x for x in S if x['f1']>a and x['f0']<b]
open('teile/mitte.txt','w').write('ffconcat version 1.0\n'+''.join(f"file ../web/seg/{nm(x['at'])}.mp4\nduration {(x['f1']-x['f0'])/30:.6f}\n" for x in M))
open('teile/werte','w').write(f"A={a}\nB={b}\nN={n}\nV={a-M[0]['f0']}\nW={b-M[0]['f0']}\n"); print('neu kodiert werden die Bilder',a,'bis',b,'von',n,'aus',[x['at'] for x in M])
P
. teile/werte
ffmpeg -v error -y -i "$F" -map 0:v -c copy -f segment -segment_frames $A,$B -reset_timestamps 1 -segment_format_options video_track_timescale=15360 teile/alt%d.mp4
ffmpeg -v error -y -f concat -safe 0 -i teile/mitte.txt -an -vf "trim=start_frame=$V:end_frame=$W,setpts=PTS-STARTPTS" -c:v libx264 -preset faster -tune animation -crf ${KLEIN:-26} -maxrate 6000k -bufsize 12000k -g 150 -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -video_track_timescale 15360 teile/neu.mp4
for f in alt0 neu alt2; do ffprobe -v error -show_data_hash md5 -show_entries stream=extradata_hash,nb_frames -of csv=p=0 teile/$f.mp4; done
python3 - $A $B $N > teile/alles.txt <<'P'
import sys; a,b,n=map(int,sys.argv[1:]); print('ffconcat version 1.0'); [print(f'file {f}.mp4\nduration {k/30:.6f}') for f,k in (('alt0',a),('neu',b-a),('alt2',n-b)) if k]
P
TP="aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000"
ffmpeg -v error -y -f concat -safe 0 -i teile/alles.txt -i audio/mix_final.wav -map 0:v -map 1:a -c:v copy -af "$TP" -c:a aac -b:a 224k -ar 48000 -movflags +faststart -video_track_timescale 15360 teile/fertig.mp4
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -show_entries format=size,duration -of compact teile/fertig.mp4
