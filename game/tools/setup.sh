#!/bin/bash
# setup.sh: makes a fresh machine ready to build creatures and test the game. Run once per machine: game/tools/setup.sh   (safe to run again)
# All tools look in one work folder outside the repository. It has the same path on every machine, so no script needs changing. ROOT=/other/folder tries it elsewhere.
set -e; S=${ROOT:-/tmp/claude-0/s/398885315569/scratchpad}; mkdir -p $S/slots $S/board/read $S/work/final $S/npm; touch $S/board/posts.txt
py() { [ -x $S/bl/bin/python ] || { P=$(command -v python3.13 || true); if [ -n "$P" ]; then $P -m venv $S/bl; else uv venv --seed --python 3.13 $S/bl; fi; }
  $S/bl/bin/python -m pip install -q --disable-pip-version-check bpy==5.3.1 numpy==2.5.5 scipy==1.18.1 numba==0.68.1 scikit-image==0.26.0 pillow==13.0.0 fast_simplification==0.2.0 xatlas==0.0.11 zstandard==0.26.0
  $S/bl/bin/python -I -c "import bpy, numba, scipy, skimage, PIL, fast_simplification, xatlas; print('python ok, blender', bpy.app.version_string)"; }
js() { cd $S/npm; [ -f package.json ] || echo '{"name":"tools","private":true}' > package.json
  npm install --silent --no-audit --no-fund @gltf-transform/core@4.5.1 @gltf-transform/extensions@4.5.1 @gltf-transform/functions@4.5.1 meshoptimizer@1.3.0 sharp@0.35.6 three@0.180.0 eslint@9 globals@16
  node -e "require('sharp'); require('@gltf-transform/core'); console.log('node ok')"; }
py & a=$!; js & b=$!; r=0; wait $a || { echo PYTHON SETUP FAILED; r=1; }; wait $b || { echo NODE SETUP FAILED; r=1; }
[ $r = 0 ] && echo "ready: $S"; exit $r
