#!/bin/bash
# final.sh ID AZIMUTH : full quality build and the two final pictures (hero, face) in work/final/ID_hero.png, ID_face.png
S=/tmp/claude-0/s/398885315569/scratchpad/work; cd "$(dirname "$0")"; mkdir -p $S/final; BT=420 RT=420 TEX=2048 timeout 595 ./show.sh $1 "hero face" ${2:-30} 1000 12; for v in hero face; do cp $S/$1_new/$v.png $S/final/$1_$v.png; done; ls -la $S/final/$1_*.png | awk '{print $5,$9}'
