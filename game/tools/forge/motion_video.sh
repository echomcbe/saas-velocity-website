#!/bin/bash
# motion_video.sh ID [FILE.glb] [OUT.mp4]: a short film of ONE creature in the running game: idle, walk or fly, one attack, special.
# 960x540, 30 pictures a second, h264 yuv420p. Every picture is one fixed step of 1/30 s of the game, so the film runs evenly however slow the machine is.
# The body is a real one (creatures.spawn, its own shaders, animator, walking and flying) on the goldgrass meadow under a clear sky; the camera stays
# at its eye height and turns 40 degrees round it during the film.
#   tools/forge/motion_video.sh electric_09_s2                                        the model in the game
#   tools/forge/motion_video.sh fire_L2 /path/trial/assets/creatures/fire_L2.glb x.mp4   any glb (a trial too; its models.json or .glb.json is read)
# Environment: ATTACK=bite (slash slam charge cast roar tail)  SPECIAL=special  MOVE=walk|fly  HOUR=10  Q=medium  SECS=12  AZ=35  KEEP=DIR keeps the pictures.
[ -n "$1" ] || { sed -n 2,9p "$0"; exit 2; }
export ROOT=$(cd "$(dirname "$0")/../.." && pwd); S=/tmp/claude-0/s/398885315569/scratchpad; mkdir -p $S/slots; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}
export ID=$1 FILE= OUT=
for a in "${@:2}"; do case $a in *.glb) FILE=$(realpath "$a");; *.mp4) OUT=$(realpath -m "$a");; *) echo "what is $a?"; exit 2;; esac; done
[ -z "$FILE" ] || [ -f "$FILE" ] || { echo "no such file $FILE"; exit 2; }
OUT=${OUT:-$PWD/$ID.mp4}; mkdir -p "$(dirname "$OUT")"
TMP=$(mktemp -d $S/slots/video.XXXXXX); export FRAMES=${KEEP:-$TMP/frames}; mkdir -p "$FRAMES"; rm -f "$FRAMES"/f[0-9]*.jpg
child=; trap 'rm -rf "$TMP"' EXIT; trap '[ -n "$child" ] && kill $child; exit 143' TERM INT
cat > $TMP/film.mjs <<'JS'
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const E = process.env, ROOT = E.ROOT, require = createRequire(path.join(ROOT, 'tools/x.js')), { chromium } = require('playwright'), ID = E.ID, FILE = E.FILE || '', OUT = E.FRAMES;
const models = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/models.json'))), extra = {}; let entry = null;
if (FILE) { /* a trial copy lies as R/assets/creatures/ID.glb beside R/data/models.json; a source lies beside ID.glb.json */
  const mj = path.resolve(path.dirname(FILE), '../../data/models.json'), J = fs.existsSync(FILE + '.json') ? JSON.parse(fs.readFileSync(FILE + '.json')) : null, T = fs.existsSync(mj) ? JSON.parse(fs.readFileSync(mj))[ID] : null;
  entry = { ...(models[ID] || {}), ...(T || J || {}), file: '__f/near.glb' }; extra['/__f/near.glb'] = FILE; const far = FILE.replace(/\.glb$/, '_far.glb'); if (fs.existsSync(far)) { entry.far = '__f/far.glb'; extra['/__f/far.glb'] = far; } else entry.far = entry.file;
} else if (!models[ID]) { console.log(ID + ': no such model in data/models.json (give the glb file)'); process.exit(2); }
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), none = () => { r.writeHead(404); r.end(); }; if (u.includes('..') || u === '/js/world/places/places.js') return none(); const f = extra[u] || path.join(ROOT, u.endsWith('/') ? u + 'index.html' : u); fs.readFile(f, (e, d) => { if (e) return none(); r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
await new Promise((a) => srv.listen(0, '127.0.0.1', a));
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await b.newPage({ viewport: { width: 960, height: 540 } }), log = []; let code = 0;
const bye = async () => { try { await b.close(); } catch (e) { /* gone */ } process.exit(143); }; process.on('SIGTERM', bye); process.on('SIGINT', bye);
pg.on('console', (m) => { if (m.type() === 'error') log.push(m.text().slice(0, 500)); }); pg.on('pageerror', (e) => log.push('pageerror: ' + String(e).slice(0, 500))); pg.on('crash', () => log.push('the page crashed (memory?)'));
function pageCode() {
  window.film = async ({ ID, entry, ATTACK, SPECIAL, MOVE, HOUR, SECS, AZ }) => {
    const g = window.game, T = g.THREE, w = g.world, CR = g.creatures, r = g.renderer, nap = () => new Promise((a) => setTimeout(a, 0)), W = 960, H = 540, FPS = 30; g.manual = true;
    const lib = await import('./js/creatures/model.js'), TB = await lib.creatureTables(), young = /^(.*)_s([12])$/.exec(ID), risen = /^(.*)_r$/.exec(ID), base = young?.[1] || risen?.[1] || ID, form = { stage: young ? +young[2] : 3, risen: !!risen };
    if (!TB.byId[base]) throw new Error(base + ' is not in the dex'); if (entry) TB.models[ID] = entry;
    const st = w.layout.STAGES.find((q) => q.id === 'goldgrass_stage1'), home = new T.Vector3(st.x, w.groundAt(st.x, 900, st.z), st.z);
    document.querySelectorAll('#ui,.hud,#boot').forEach((e) => (e.style.display = 'none')); CR.spawner.enabled = false; CR.clear(); g.player.update = () => {}; if (g.player.root) g.player.root.visible = false; w.setWeather?.('clear', true);
    r.setPixelRatio(1); r.setSize(W, H, false); w.post.adapt = () => {}; w.post.scale = 1; w.post.size(W, H); g.player.pos.copy(home); g.camera.position.copy(home).add(new T.Vector3(0, 3, 8)); g.camera.updateMatrixWorld(true); w.hour = HOUR; await w.teleport?.(g.player.pos);
    const c = await CR.spawn(base, { ...form, level: 30, wild: true, pos: home.clone() }); c.wild = false; c.team = 'show'; c.mind = null; c.brain = null; await c.ready(); c.view.shadows(true);
    const A = c.view.anim, info = c.view.info; if (!A || info.placeholder) throw new Error('the model did not load');
    const fly = MOVE ? MOVE === 'fly' : !!c.nature.flies, box = info.box, k = c.size / c.view.native, tall = (box.max.y - Math.min(0, box.min.y)) * k, wide = Math.max(box.max.x - box.min.x, box.max.z - box.min.z) * k, tan = 2 * Math.tan(14 * Math.PI / 180);
    const D = Math.max(tall * 1.55 / tan, wide * 1.12 / (tan * W / H), 1.6), yaw0 = 0.6; c.yaw = c.heading = yaw0; c.root.rotation.set(0, yaw0, 0);
    const step = (dt) => { g.player.pos.copy(c.pos); w.hour = HOUR; const F = w.flora, R = Math.min(18, 4 + c.size * 2.6); F?.clearing?.(c.pos, R); if (F?.mow) { F.mow.k = 1; F.mow.r = R; } g.step(dt); };
    const head = new T.Vector3(), eye = new T.Vector3(), aim = new T.Vector3(), mid = new T.Vector3(); let first = true;
    const camera = (u) => { c.bonePos('head', head); const floor = w.groundAt(c.pos.x, 900, c.pos.z); mid.set(c.pos.x, c.pos.y + tall * 0.48, c.pos.z); const eyeY = Math.max(head.y, floor + Math.min(0.55, tall * 0.9));
      if (first) { aim.copy(mid); eye.y = eyeY; first = false; } else { aim.lerp(mid, 0.14); eye.y += (eyeY - eye.y) * 0.05; }
      const a = yaw0 + (AZ - 20 + 40 * u * u * (3 - 2 * u) * 0.6 + 40 * u * 0.4) * Math.PI / 180; const C = g.camera; C.position.set(aim.x + Math.sin(a) * D, eye.y, aim.z + Math.cos(a) * D); const gy = w.groundAt(C.position.x, 900, C.position.z) + 0.25; if (C.position.y < gy) C.position.y = gy;
      C.fov = 28; C.aspect = W / H; C.near = Math.min(0.2, D * 0.1); C.up.set(0, 1, 0); C.lookAt(aim); C.updateProjectionMatrix(); C.updateMatrixWorld(true); };
    for (let i = 0; i < 90; i++) { step(1 / FPS); if (i % 10 === 0) await nap(); } /* stands, grass lies, shaders and textures arrive */
    camera(0); g.draw(); g.draw(); first = true;
    const N = Math.round(SECS * FPS), at = (s) => Math.round(s / 12 * N), GO = at(2.6), HIT = at(6.8), SPEC = at(9.2), ahead = new T.Vector3(), took = [], t0 = performance.now();
    const onward = () => { ahead.set(c.pos.x + Math.sin(yaw0) * 40, c.pos.y, c.pos.z + Math.cos(yaw0) * 40); c.moveTo(ahead, fly ? Math.max(c.cruise, 3) : c.cruise, { near: 0.5 }); };
    for (let i = 0; i < N; i++) {
      if (i === GO && fly) c.fly(Math.max(1.2, c.size * 0.8));
      if (i >= GO && i < HIT && (i - GO) % 15 === 0) onward();
      if (i === HIT) { c.stop(); c.vel.x *= 0.2; c.vel.z *= 0.2; }
      if (i === HIT + 6) took.push('attack ' + ATTACK + ' ' + c.play(ATTACK).toFixed(2) + ' s');
      if (i === SPEC) took.push('special ' + SPECIAL + ' ' + c.play(SPECIAL).toFixed(2) + ' s');
      step(1 / FPS); camera(i / (N - 1)); g.draw(); await window.__frame(i, r.domElement.toDataURL('image/jpeg', 0.94)); await nap();
      if (i % 60 === 59) await window.__say(`picture ${i + 1} of ${N}, ${((performance.now() - t0) / (i + 1) / 1000).toFixed(2)} s each, ${c.medium}, speed ${(c.speedNow || 0).toFixed(1)} m/s`);
    }
    return `${ID}: ${c.size.toFixed(2)} m, ${fly ? 'flies' : 'walks'}, ${took.join(', ')}, model ${info.rec?.file || entry?.file}`;
  };
}
try {
  await pg.exposeFunction('__frame', (i, data) => fs.writeFileSync(path.join(OUT, 'f' + String(i).padStart(4, '0') + '.jpg'), Buffer.from(data.slice(data.indexOf(',') + 1), 'base64'))); await pg.exposeFunction('__say', (t) => console.log(t));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/index.html?new=1&skip=1&wild=0&q=${E.Q || 'medium'}&only=world,fx,creatures`, { waitUntil: 'load' }); await pg.waitForFunction(() => window.game?.ready, null, { timeout: 420000, polling: 500 }); console.log('game stands');
  await pg.evaluate(pageCode); console.log(await pg.evaluate((o) => window.film(o), { ID, entry, ATTACK: E.ATTACK || 'bite', SPECIAL: E.SPECIAL || 'special', MOVE: E.MOVE || '', HOUR: +(E.HOUR || 10), SECS: +(E.SECS || 12), AZ: +(E.AZ || 35) }));
} catch (e) { code = 1; console.log('FAILED', String(e).slice(0, 1200)); }
const er = await pg.evaluate(() => window.__errors || []).catch(() => []); for (const l of new Set([...er, ...log])) console.log('  ' + l.slice(0, 500)); await b.close(); srv.close(); process.exit(code);
JS
. $ROOT/tools/forge/queue.sh; . $ROOT/tools/forge/roomy.sh; TEX= ticket web 2 7 web; renice -n -6 -p $BASHPID >/dev/null 2>&1; roomy 1800 300
cd $ROOT; node $TMP/film.mjs & child=$!; wait $child || exit 1
ffmpeg -loglevel error -y -framerate 30 -i "$FRAMES/f%04d.jpg" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -movflags +faststart "$OUT" || exit 1
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=codec_name,pix_fmt,width,height,r_frame_rate,nb_read_frames:format=duration -of default=nw=1 "$OUT" | tr '\n' ' '; echo; echo "VIDEO $OUT"
