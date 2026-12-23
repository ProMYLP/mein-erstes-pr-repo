#!/bin/bash
# Stimme + Geraeusche (ohne Musik) auf -14 LUFS
cd "$(dirname "$0")"
ffmpeg -hide_banner -loglevel error -y -i sfx.wav -i voice_cut.wav -filter_complex "[0]volume=${SFX:-0.8}[s];[1]volume=1.5,asplit[v][k];[s][k]sidechaincompress=threshold=0.05:ratio=2.6:attack=8:release=140[s1];[s1][v]amix=2:normalize=0[a]" -map "[a]" -c:a pcm_f32le premix.wav
lufs(){ ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | tail -12 | awk '/I:/{print $2}'; }
G=$(awk -v i=$(lufs premix.wav) 'BEGIN{print -14-i}')
for k in 1 2; do ffmpeg -hide_banner -loglevel error -y -i premix.wav -af "volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=false" -c:a pcm_s16le -ar 48000 mix_final.wav; G=$(awk -v g=$G -v i=$(lufs mix_final.wav) 'BEGIN{print g-14-i}'); done
ffmpeg -hide_banner -nostats -i mix_final.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:"
