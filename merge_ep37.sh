#!/bin/bash
# merge the three speak segments into the episode mp3 (mono 44.1k 80kbps, same as ep033-ep036)
set -e
ffmpeg -y -loglevel error -i "$1" -i "$2" -i "$3" \
  -filter_complex "[0:a][1:a][2:a]concat=n=3:v=0:a=1[out]" -map "[out]" \
  -ac 1 -ar 44100 -c:a libmp3lame -b:a 80k /downloads/ifrs6-ep037.mp3
ffprobe -v error -show_entries format=duration,size -of default=nw=1 /downloads/ifrs6-ep037.mp3
