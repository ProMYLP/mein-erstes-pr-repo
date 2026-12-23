#!/bin/bash
cd "$(dirname "$0")"
ffmpeg -hide_banner -loglevel error -y -i music.wav -i sfx.wav -i huss.wav -i hussvoice.wav -i voice.wav -filter_complex "[0]volume=0.5[m];[1]volume=0.62[s];[2]volume=0.55[h1];[3]volume=1.35[h2];[4]volume=1.5,asplit=3[v][k1][k2];[h1][h2]amix=2:normalize=0,asplit[h][k3];[m][k1]sidechaincompress=threshold=0.03:ratio=7:attack=6:release=170[m1];[m1][k3]sidechaincompress=threshold=0.08:ratio=4:attack=3:release=110[m2];[s][k2]sidechaincompress=threshold=0.04:ratio=4:attack=6:release=150[s1];[m2][s1][h][v]amix=4:normalize=0,anull[a]" -map "[a]" -c:a pcm_f32le premix.wav
lufs(){ ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | tail -12 | awk '/I:/{print $2}'; }
G=$(awk -v i=$(lufs premix.wav) 'BEGIN{print -14-i}')
for k in 1 2; do ffmpeg -hide_banner -loglevel error -y -i premix.wav -af "volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=false" -c:a pcm_s16le -ar 48000 mix_final.wav; G=$(awk -v g=$G -v i=$(lufs mix_final.wav) 'BEGIN{print g-14-i}'); done
