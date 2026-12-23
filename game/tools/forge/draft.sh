#!/bin/bash
# draft.sh ID "views" AZIMUTH SIZE : quick build + clean studio render. Views: hero face side back. Result: work/ID_new/now.png. SKIP=1 only renders again.
cd "$(dirname "$0")"; DRAFT=1 BT=${BT:-420} TEX=${TEX:-1536} timeout 1200 ./show.sh $1 "${2:-hero face}" ${3:-30} ${4:-640} ${5:-6}
