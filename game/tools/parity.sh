#!/bin/bash
# parity.sh ID [ID ...] : the picture every creature needs before it is shown to anybody. Same pose, same camera, same creature: studio render left, RUNNING GAME right, body and head.
#   Run it after packing. It writes ID_game.png and ID_game_face.png beside the render in work/final/, and ID_pair.png with numbers. Waits its turn in the browser queue.
#   AT=noon,evening,night,back,studio more light   Q=low|medium|high   everything else: node tools/parity.mjs (its first lines explain it)
S=${FORGE_DIR:-/tmp/claude-0/s/398885315569/scratchpad}; mkdir -p $S/slots; cd "$(dirname "$0")/.."; . tools/forge/queue.sh; . tools/forge/roomy.sh; IDS=$(echo "$*" | sed 's/ --.*//; s/ /,/g'); REST=(); on=; for a in "$@"; do [[ $a == --* ]] && on=1; [ -n "$on" ] && REST+=("$a"); done
T0=${FIRST:+2048}; if [ -n "$MAP" ]; then TEX=$T0 ticket web 2 7 web; else TEX=$T0 ticket webn 1 7 webn; fi; renice -n -12 -p $BASHPID >/dev/null 2>&1; roomy 1800 300
O=${OUT:-$S/work/final}; exec timeout ${LIMIT:-420} node tools/parity.mjs "$IDS" --at "${AT:-noon,evening}" --q "${Q:-medium}" --out "$O" "${REST[@]}"
