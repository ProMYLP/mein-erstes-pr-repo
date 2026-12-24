#!/bin/bash
# nur der letzte Schritt von ton.py: Lautheit -14, Spitzen begrenzen (viermal feiner abgetastet)
K="$(cd "$(dirname "$0")" && pwd)"; k=$1; L(){ ffmpeg -hide_banner -nostats -i $1 -af ebur128=peak=true -f null - 2>&1 | tail -14; }
G=$(L $K/pre_$k.wav | awk '/I:/{print -14-$2}')
for i in 1 2 3; do ffmpeg -hide_banner -loglevel error -y -i $K/pre_$k.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=70:level=false,aresample=48000" -c:a pcm_s16le -ar 48000 $K/mix_$k.wav; G=$(awk -v g=$G -v i=$(L $K/mix_$k.wav | awk '/I:/{print $2}') 'BEGIN{print g-14-i}'); done
echo $k $(L $K/mix_$k.wav | grep -E "I:|LRA:|Peak:")
