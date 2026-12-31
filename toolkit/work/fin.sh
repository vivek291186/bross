#!/bin/bash
# fin.sh N "THUMB WORDS" "SHORT TOP" "REEL TITLE" [thumb_sec=20] [short_start=8]
# needs /mnt/user-data/uploads/Downloads/.bbf/frN.tar (tar of songN/frames_sd, dir name frames_sd)
set -e; N=$1; TH=$2; ST=$3; TI=$4; TS=${5:-20}; SS=${6:-8}
U=/mnt/user-data/uploads/Downloads/.bbf; O=/mnt/user-data/outputs/song$N; W=/home/claude/work/song$N
mkdir -p $W && cd $W && rm -rf frames_sd && tar xf $U/fr$N.tar && cp $O/timeline.json $O/lines.json .
n=$(ls frames_sd | wc -l); echo "frames $n"
python3 /home/claude/tools/ov_song2.py $W
python3 /home/claude/tools/compose_song.py $W ${W}ov/ $O/audio_full.wav $W/out.mp4
python3 /home/claude/tools/make_short2.py $W/out.mp4 $SS 14 $W/short.mp4 "$ST" "FULL SONG"
python3 /home/claude/tools/make_reel.py $W/out.mp4 $W/reel.mp4 "$TI" "Bro Bros Fun"
ffmpeg -y -loglevel error -ss $TS -i $W/out.mp4 -frames:v 1 $W/fth_raw.jpg
python3 /home/claude/tools/thumb.py $W/fth_raw.jpg 0 0 854 "$TH" $W/thumb.jpg
ffmpeg -y -loglevel error -i $W/out.mp4 -vf "fps=1/6,scale=284:160,tile=5x4" -frames:v 1 $W/qa.jpg
for f in out short reel; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/$f.mp4)"; done
