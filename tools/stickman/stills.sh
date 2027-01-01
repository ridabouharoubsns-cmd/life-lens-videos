#!/bin/bash
# stills.sh file out n : contact sheet plus numbers
f=$1; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate -of csv=p=0 $f; ls -lh $f | awk '{print $5}'; echo dur $D
ffmpeg -v error -y -i $f -vf "fps=12/$D,scale=216:-1,tile=6x2" -frames:v 1 $2
ffmpeg -nostats -i $f -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I:|Peak:)"
