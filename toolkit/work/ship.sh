#!/bin/bash
# ship.sh N : push outputs/shipN parts to temporary branch shipN of vivek291186/bross (Mac fetch1.sh pulls them)
set -e; N=$1; URL=$(git -C /home/claude/bross config remote.origin.url)
W=/tmp/shipwt$N; rm -rf $W; mkdir -p $W; cd $W; git init -q; cp /mnt/user-data/outputs/ship$N/* .
git add -A; git -c user.name=vivek291186 -c user.email=vivek291186@gmail.com commit -qm "ship$N parts

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01NDZkTyn5BmuixDRGUqPKSZ"
git push -qf $URL HEAD:refs/heads/ship$N && echo pushed ship$N; cd /; rm -rf $W
