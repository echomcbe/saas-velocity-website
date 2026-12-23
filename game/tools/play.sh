#!/bin/bash
# play.sh: same as play.mjs, but waits its turn (first come, first served), because this machine is small: two browsers for the map (MAP=1), one for everything else.
S=/tmp/claude-0/s/398885315569/scratchpad; mkdir -p $S/slots; cd "$(dirname "$0")/.."; . tools/forge/queue.sh; . tools/forge/roomy.sh
if [ -n "$MAP" ]; then TEX= ticket web 2 7 web; else TEX= ticket webn 1 7 webn; fi
renice -n -12 -p $BASHPID >/dev/null 2>&1; roomy 1600 90; exec timeout ${LIMIT:-280} node tools/play.mjs "$@"
