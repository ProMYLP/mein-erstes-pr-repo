#!/bin/bash
# finish.sh <ziel.mp4>  Stuecke in Reihenfolge verbinden (ohne neu zu kodieren) und Ton dazu
set -e; cd "$(dirname "$0")"
node -e '
const fs=require("fs"),{execFileSync}=require("child_process"); const I=JSON.parse(fs.readFileSync("web/shots.json")); const nm=a=>a.replace(":","_").replace(">","n").replace("+","p"); let bad=0,t=0; const L=["ffconcat version 1.0"];
for(const s of I){ const f=`web/seg/${nm(s.at)}`; let m; try{ m=JSON.parse(fs.readFileSync(f+".json")); }catch(e){} if(!m||!fs.existsSync(f+".mp4")){ console.log("fehlt",s.at); bad++; continue; } if(m.f0!==s.f0||m.len!==s.f1-s.f0){ console.log("veraltet",s.at,m.f0,m.len,"soll",s.f0,s.f1-s.f0); bad++; } L.push(`file ${process.cwd()}/${f}.mp4`,`duration ${((s.f1-s.f0)/30).toFixed(6)}`); t+=s.f1-s.f0; }
if(bad) process.exit(1); fs.writeFileSync("concat.txt",L.join("\n")+"\n"); console.log(I.length,"Stuecke",t,"Bilder",(t/30).toFixed(2),"s");'
ffmpeg -hide_banner -loglevel warning -y -f concat -safe 0 -i concat.txt -i audio/mix_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart -video_track_timescale 15360 "$1"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration -show_entries format=size,duration,bit_rate -of compact "$1"
