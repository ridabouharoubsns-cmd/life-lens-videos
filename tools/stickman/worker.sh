#!/bin/bash
cd /home/claude/life-lens-videos/tools/stickman
mkdir -p /tmp/q /tmp/vids
while true; do f=$(ls /tmp/q/*.job 2>/dev/null | head -1); if [ -n "$f" ]; then m=$(cat $f); s=$(date +%s); CRF=${CRF:-21} python3 $m.py > /tmp/q/$m.log 2>&1 && mv $(grep -oP "Film\('\K[^']+" $m.py) /tmp/vids/ && echo "$m ok $(( $(date +%s)-s ))s" >> /tmp/q/done.txt || echo "$m FAIL" >> /tmp/q/done.txt; rm -f $f; else sleep 2; fi; done
