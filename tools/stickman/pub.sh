#!/bin/bash
# pub.sh file... : add to branch media (one commit), push, check links
set -e
R=/home/claude/life-lens-videos
if [ ! -d /tmp/media ]; then cd $R; git fetch -q --depth 1 origin media; git worktree add -q --detach /tmp/media FETCH_HEAD; cd /tmp/media; ls; git checkout -q --orphan media-new; git rm -rfq --cached .; fi
cd /tmp/media; cp "$@" .; git add -A; if git rev-parse -q --verify HEAD >/dev/null; then git commit -q --amend -m "Current videos"; else git commit -qm "Current videos"; fi
git push -qf origin media-new:media
for f in "$@"; do b=$(basename $f); for i in 1 2 3 4 5 6; do code=$(curl -s -o /dev/null -w '%{http_code}' -r 0-100 https://raw.githubusercontent.com/ridabouharoubsns-cmd/life-lens-videos/media/$b); [ $code = 206 -o $code = 200 ] && break; sleep 4; done; echo $b $code; done
