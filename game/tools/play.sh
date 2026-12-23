#!/bin/bash
# play.sh: same as play.mjs, but waits its turn so that at most two browsers run at once on this small machine.
# MAP=1 tools/play.sh ... may also use a third place that is kept for work on the map.
S=/tmp/claude-0/s/398885315569/scratchpad/slots; mkdir -p $S; while :; do for i in ${MAP:+3} 1 2; do exec 7>$S/web$i; flock -n 7 && break 2; done; sleep 1; done; cd "$(dirname "$0")/.." && . tools/forge/roomy.sh && roomy $([ -n "$MAP" ] && echo 1500 || echo 2200) 300 && exec timeout ${LIMIT:-280} node tools/play.mjs "$@"
