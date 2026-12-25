#!/bin/bash
# finish.sh <ziel.mp4>  Stuecke in Reihenfolge verbinden (ohne neu zu kodieren) und Ton dazu
set -e; cd "$(dirname "$0")"
node -e '
const fs=require("fs"),{execFileSync}=require("child_process"); const I=JSON.parse(fs.readFileSync("web/shots.json")); const nm=a=>a.replace(":","_").replace(">","n").replace("+","p"); let bad=0,t=0; const L=["ffconcat version 1.0"];
for(const s of I){ const f=`web/seg/${nm(s.at)}`; let m; try{ m=JSON.parse(fs.readFileSync(f+".json")); }catch(e){} if(!m||!fs.existsSync(f+".mp4")){ console.log("fehlt",s.at); bad++; continue; } if(m.f0!==s.f0||m.len!==s.f1-s.f0){ console.log("veraltet",s.at,m.f0,m.len,"soll",s.f0,s.f1-s.f0); bad++; } L.push(`file ${process.cwd()}/${f}.mp4`,`duration ${((s.f1-s.f0)/30).toFixed(6)}`); t+=s.f1-s.f0; }
if(bad) process.exit(1); fs.writeFileSync("concat.txt",L.join("\n")+"\n"); console.log(I.length,"Stuecke",t,"Bilder",(t/30).toFixed(2),"s");'
# KLEIN=26: mit CRF 26 neu kodieren (kleinere Datei), sonst Stuecke unveraendert uebernehmen.  TP begrenzt echte Spitzen auf etwa -1.5 dB
TP="aresample=192000,alimiter=limit=0.76:attack=3:release=60:level=false,aresample=48000"; V="-c:v copy"
[ -n "$KLEIN" ] && V="-c:v libx264 -preset faster -tune animation -crf $KLEIN -maxrate 6000k -bufsize 12000k -g 150 -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -stats_period 5"
ffmpeg -hide_banner -loglevel warning -y -f concat -safe 0 -i concat.txt -i audio/mix_final.wav -map 0:v -map 1:a $V -af "$TP" -c:a aac -b:a 224k -ar 48000 -movflags +faststart -video_track_timescale 15360 "$1"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration -show_entries format=size,duration,bit_rate -of compact "$1"
