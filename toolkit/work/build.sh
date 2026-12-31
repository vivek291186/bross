#!/bin/bash
# build.sh N : spec+props -> timeline -> blend -> ship parts (outputs/shipN)
set -e; N=$1
cd /home/claude/song && python3.11 build_song2.py specs/spec_song$N.py
cd /home/claude/eng2 && timeout 1500 python3.11 build9.py -- /mnt/user-data/outputs/song$N /home/claude/eng2/props_song$N.py > /tmp/b$N.log 2>&1 || { tail -20 /tmp/b$N.log; exit 1; }
grep -E "props$N|SUBST|SAVED" /tmp/b$N.log | head
cd /mnt/user-data/outputs && rm -rf ship$N && mkdir ship$N && tar --exclude='*.blend1' --exclude='frames_sd' --exclude='tex' --exclude='audio*.wav' --exclude='voice.wav' --exclude='vox16.wav' -czf - song$N 2>/dev/null | split -b 10m - ship$N/s${N}_p_
cd ship$N && md5sum s${N}_p_* | awk '{print $1, $2}' > k$N.md5 && cat s${N}_p_* | gunzip | tar -t > /dev/null && ls | wc -l && du -sh .
