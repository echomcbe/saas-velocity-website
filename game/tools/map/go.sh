#!/bin/bash
# go.sh OUTDIR PLACE QUALITY view view ...   pictures of one place in one browser run (waits its turn). The form of a view: views.mjs. Pictures land in work/map/shots/OUTDIR.
#   tools/map/go.sh leaf elderwood medium above@10 "street:4,2.2,30>-2,6,-10@19" room:baker@13
D=$1; P=$2; Q=$3; shift 3; H="$(cd "$(dirname "$0")/../.." && pwd)"; O=/tmp/claude-0/s/398885315569/scratchpad/work/map/shots/$D; mkdir -p $O; JS=$(node $H/tools/map/views.mjs "$P" "$@") || exit 1
cd $H; MAP=1 LIMIT=${LIMIT:-900} BOOT=400 tools/play.sh "?new=1&skip=1&q=$Q" $O/_end.png "$JS" ${WH:-1280 720}; rm -f $O/_end.png; ls -t $O | head -20
