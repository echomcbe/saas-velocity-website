#!/bin/bash
# show.sh CLASS "views" AZIMUTH SIZE SAMPLES : builds creatures/CLASS.py, renders each view (hero face side back) in daylight and joins them in now.png
# DRAFT=1 quick coarse build, SKIP=1 only render again (pose or camera change), TEX=2048 final. Builds and renders wait their turn, so several artists can work at once.
S=/tmp/claude-0/s/398885315569/scratchpad; W=$S/work/${DIR:-$1_new}; mkdir -p $W $S/slots; cd "$(dirname "$0")"; V=${2:-hero face}; Z=${4:-620}
[ -z "$ARENA" ] && case $1 in *_*) export ARENA=${1%%_*};; esac; [ "$ARENA" = none ] && unset ARENA
pri() { [ "${TEX:-0}" -ge 2048 ] && renice -n -9 -p $BASHPID >/dev/null 2>&1 || renice -n -4 -p $BASHPID >/dev/null 2>&1; } # final pictures get their place first, but short previews run faster
pri
if [ -z "$SKIP" ]; then
  . ./queue.sh; . ./roomy.sh; ticket build 2 8 b; roomy 2600 300
  rm -f $W/$1.glb; NUMBA_NUM_THREADS=2 OMP_NUM_THREADS=2 timeout ${BT:-170} $S/bl/bin/python creatures/$1.py $W/$1.glb ${TEX:-1536} > $W/build.log 2>&1; exec 8>&-; tail -1 $W/build.log | cut -c1-300; [ -f $W/$1.glb ] || { tail -12 $W/build.log | cut -c1-400; echo BUILD FAILED; exit 1; }
fi
[ -f $W/pose.json ] || POSE=$(python3 -c "import json,sys; print(json.dumps(json.load(open(sys.argv[1])).get('pose',{})))" $W/$1.glb.json)
for v in $V; do rm -f $W/$v.png; done; SKIP=1 ./run.sh $1 $W "$V" "${POSE:-$(cat $W/pose.json)}" ${3:-36} $Z ${5:-10} > $W/render.log 2>&1; f=""; for v in $V; do [ -f $W/$v.png ] && f="$f $W/$v.png" || { echo "$v did not render"; tail -3 $W/$v.log; }; done
$S/bl/bin/python -I - $W/now.png $Z $f <<'PY'
import sys; from PIL import Image
o, z, f = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; s = Image.new('RGB', (z * len(f), z)); [s.paste(Image.open(p).convert('RGB').resize((z, z)), (i * z, 0)) for i, p in enumerate(f)]; s.save(o); print(o)
PY
