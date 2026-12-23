#!/bin/bash
# finish.sh <audio.wav> <ziel.mp4>   (hoechstens 7,5 Mbit/s, damit die Datei handytauglich bleibt)
set -e; cd "$(dirname "$0")"
ffmpeg -hide_banner -loglevel error -y -framerate 30 -i frames/%05d.jpg -i "$1" -c:v libx264 -preset medium -crf 18 -maxrate 7500k -bufsize 15000k -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest "$2"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -show_entries format=size,duration -of compact "$2"
