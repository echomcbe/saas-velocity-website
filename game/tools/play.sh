#!/bin/bash
# play.sh: same as play.mjs, but waits its turn (first come, first served), because this machine is small: two browsers for the map (MAP=1), one for everything else.
S=/tmp/claude-0/s/398885315569/scratchpad; mkdir -p $S/slots; cd "$(dirname "$0")/.."; . tools/forge/queue.sh; . tools/forge/roomy.sh
if [ -n "$MAP" ]; then TEX= ticket web 2 7 web; else TEX= ticket webn 1 7 webn; fi
renice -n -12 -p $BASHPID >/dev/null 2>&1; roomy 1800 300
# The machine sometimes stops the browser because memory ran out. That says nothing about the game, so such a run starts once more by itself.
out=$(mktemp $S/slots/out.XXXXXX); child=; trap '[ -n "$child" ] && kill $child; exit 143' TERM INT
go() { timeout ${LIMIT:-280} node tools/play.mjs "$@" > >(tee "$out") 2>&1 & child=$!; wait $child; }
go "$@"; code=$?; sleep 0.3
if grep -q 'the page crashed' "$out"; then echo '== memory of the MACHINE ran out (not a fault of the game): once more'; roomy 2600 450; go "$@"; code=$?; sleep 0.3; fi
rm -f "$out"; exit $code
