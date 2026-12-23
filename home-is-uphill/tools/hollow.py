# The hollow where the old pine stands: a round sink in the ground with layered walls, a pillar of rock in the middle and a pool at the bottom.
# Local metres, y up, 0 is the ground round it. python hollow.py outdir [picture]
import sys, json, struct, math, base64, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from skimage.measure import marching_cubes
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
OUT = sys.argv[1]; rng = np.random.default_rng(23); VOX = .15; R0 = 18.9
LO, HI = np.array([-19.4, -11.6, -19.4]), np.array([19.4, 2.4, 19.4]); N = np.ceil((HI - LO) / VOX).astype(int); ax = [np.float32(LO[k] + np.arange(N[k]) * VOX) for k in range(3)]; X, Y, Z = np.meshgrid(*ax, indexing='ij')
r, a = np.hypot(X, Z), np.arctan2(X, Z); NEAR = -math.pi / 2; near = np.abs(np.mod(a - NEAR + math.pi, 2 * math.pi) - math.pi)
def field(s, seed, ani=(1, 1, 1)):      # smooth noise, about -1..1, with lumps of s metres
    q = np.random.default_rng(seed); n = [max(4, int(np.ceil((HI[k] - LO[k]) / (s * ani[k]))) + 4) for k in range(3)]; g = q.normal(size=n); g = gaussian_filter(g, .75, mode='wrap'); g /= g.std() * 1.6; c = [(v - LO[k]) / (s * ani[k]) + 1 for k, v in enumerate((X, Y, Z))]; return map_coordinates(g, c, order=1, mode='nearest').astype(np.float32)
def hsh(*k):
    s = np.sin(sum(np.asarray(q, np.float64) * w for q, w in zip(k, (127.1, 311.7, 74.7)))) * 43758.5453; return np.float32(s - np.floor(s))
n4, n2, n1, n0 = field(4.2, 1), field(1.9, 2), field(.8, 3), field(.36, 4)
# beds of rock, a little tilted, each one standing out or lying back
bed = Y + X * .045 - Z * .03 + n4 * .28; EDGE = [-13]
while EDGE[-1] < 3: EDGE.append(EDGE[-1] + rng.choice([.42, .6, .85, 1.25, 1.7], p=[.2, .28, .26, .18, .08]))
EDGE = np.array(EDGE); L = np.clip(np.searchsorted(EDGE, bed) - 1, 0, len(EDGE) - 2); th = EDGE[L + 1] - EDGE[L]; mid = np.abs((bed - EDGE[L]) / th - .5) * 2      # 1 at the joint between two beds
inset = np.random.default_rng(5).uniform(-.42, .42, len(EDGE))[L]; groove = np.clip((mid - (1 - .11 / th)) / (.11 / th), 0, 1) * .22
def blocks(rad, w):      # upright cracks: every bed is broken into blocks of its own width
    u = a * rad + hsh(L, 3) * 9 + n2 * .22; W = w * (.7 + hsh(L, 8)); k = np.floor(u / W); f = np.abs(u / W - k - .5) * 2; return (hsh(L, k, 1) - .5) * .46 - np.clip((f - (1 - .13 / W)) / (.13 / W), 0, 1) * .24
rough = n1 * .12 + n0 * .045
wob = np.sin(a * 2 + .6) * .5 + np.sin(a * 3 + 2.2) * .45 + np.sin(a * 5 + .4) * .22; wob = wob * np.clip(near / .7, 0, 1)
Rw = 14.0 + wob + n4 * .35 - np.clip(-6 - Y, 0, 5) * .32 - inset * .8 - blocks(14, 1.9) - groove * -1 - rough; top = .34 + n4 * .26 + n2 * .16 + n1 * .07 + n0 * .03 - np.clip(r - 15.7, 0, 9) * .33 - np.clip(14.6 - r, 0, 2) * .1; flat = np.clip(1 - (near * 14.5 - 1.7) / 1.3, 0, 1); top = top * (1 - flat) + (.13 + n1 * .03 + n0 * .015 - np.clip(r - 15.6, 0, 9) * .12) * flat; Rw = Rw - flat * .75 * np.clip(1 + Y / 2.4, 0, 1)
outer = np.maximum(Rw - r, (Y - top) * .8)
Rs = 4.75 + np.sin(a * 2 + 2) * .22 + np.sin(a * 3 + .3) * .2 + n4 * .22 - .55 * np.exp(-((Y + 4.2) / 2.2) ** 2) + np.clip(-6.2 - Y, 0, 6) ** 1.3 * .42 + inset * .55 + blocks(4.8, 1.5) * .8 - groove + rough; stop = .3 + n2 * .1 + n1 * .05 + n0 * .02 + np.exp(-(r / 1.3) ** 2) * .3 - np.clip(r - 3.6, 0, 3) * .22
stack = np.maximum(r - Rs, (Y - stop) * .8); D = np.minimum(outer, stack); D = np.minimum(D, (Y + 10.4 - n2 * .3 - n1 * .1) * .8)
for _ in range(34):      # fallen blocks round the foot of the walls, some of them standing out of the water
    A = rng.uniform(0, 2 * math.pi); q = rng.choice([rng.uniform(11.2, 12.8), rng.uniform(6.2, 7.4)], p=[.72, .28]); s = rng.uniform(.5, 1.35); c = (math.sin(A) * q, -10.2 + s * .55 + rng.uniform(0, .9), math.cos(A) * q); i = tuple(slice(max(0, int((c[k] - s * 1.6 - LO[k]) / VOX)), int((c[k] + s * 1.6 - LO[k]) / VOX) + 1) for k in range(3)); M = np.linalg.qr(rng.normal(size=(3, 3)))[0]; P = np.stack([X[i] - c[0], Y[i] - c[1], Z[i] - c[2]], -1) @ M; h = s * np.array([1, .72, .85]); e = np.abs(P) / h; D[i] = np.minimum(D[i], ((e ** 5).sum(-1) ** .2 - 1) * s * .75 - n1[i] * .1 - n0[i] * .04)
D = np.maximum(D, r - R0); D = gaussian_filter(D, .55); print('sdf', D.shape, 'beds', len(EDGE))
V, F, _, _ = marching_cubes(D.astype(np.float32), 0); V = V * VOX + LO
if np.einsum('ij,ij->i', np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])[:, 1:2], np.ones((len(F), 1)))[V[F].mean(1)[:, 1] > .1].sum() < 0: F = F[:, ::-1]
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
nc, lab = connected_components(coo_matrix((np.ones(len(F) * 2), (np.r_[F[:, 0], F[:, 1]], np.r_[F[:, 1], F[:, 2]])), shape=(len(V), len(V))), False); cnt = np.bincount(lab); F = F[cnt[lab[F[:, 0]]] > 4000]; c = V[F].mean(1); F = F[(np.hypot(c[:, 0], c[:, 2]) < R0 - .12) & (c[:, 1] > -11)]; print('surface', len(F))
Q = lambda v: np.asarray(v, np.float32)[:, [0, 2, 1]] * np.float32([1, -1, 1]); QI = lambda v: np.asarray(v)[:, [0, 2, 1]] * np.array([1, 1, -1.]); bpy.ops.wm.read_factory_settings(use_empty=True); S_ = bpy.context.scene
def thin(V, F, tris):
    u, i = np.unique(F, return_inverse=True); m = bpy.data.meshes.new('m'); m.from_pydata(Q(V[u]).tolist(), [], i.reshape(-1, 3).tolist()); m.update(); o = bpy.data.objects.new('m', m); S_.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = tris / len(F); d.use_collapse_triangulate = True; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', v); t = np.empty(len(e.polygons) * 3, np.int32); e.polygons.foreach_get('vertices', t); bpy.data.objects.remove(o); return QI(v.reshape(-1, 3)), t.reshape(-1, 3)
def smoothn(V, F):
    f = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); n = np.zeros_like(V)
    for k in range(3): np.add.at(n, F[:, k], f)
    return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-9), f / (np.linalg.norm(f, axis=1)[:, None] + 1e-12)
def shade(v, n, full, rays=40):
    t = BVHTree.FromPolygons([Vector(p) for p in full[0].tolist()], full[1].tolist()); d = rng.normal(size=(rays, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; o = np.zeros(len(v))
    for i, (p, m) in enumerate(zip(v, n)):
        q = d + m * 1.02; q /= np.linalg.norm(q, axis=1)[:, None]; b = Vector((p + m * .05).tolist()); s = 0.
        for k in q: h = t.ray_cast(b, Vector(k.tolist()), 16)[3]; s += 1 if h is None else min(1, h / 16) ** .8 * (.55 if k[1] > 0 else .4)
        o[i] = s / rays
    return np.clip(o * 1.12, 0, 1)
def write(name, parts):
    B_ = b''; J = {'asset': {'version': '2.0'}, 'buffers': [], 'bufferViews': [], 'accessors': [], 'meshes': [], 'nodes': [], 'scenes': [{'nodes': []}], 'scene': 0}
    def add(a, ty, ct, tg, mm=False, norm=False):
        nonlocal B_; B_ += b'\0' * (-len(B_) % 4); J['bufferViews'].append({'buffer': 0, 'byteOffset': len(B_), 'byteLength': a.nbytes, 'target': tg}); B_ += a.tobytes(); d = {'bufferView': len(J['bufferViews']) - 1, 'componentType': ct, 'count': len(a), 'type': ty}
        if mm: d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        if norm: d['normalized'] = True
        J['accessors'].append(d); return len(J['accessors']) - 1
    for k, (nm, v, n, b, f) in enumerate(parts): J['meshes'].append({'primitives': [{'attributes': {'POSITION': add(np.float32(v), 'VEC3', 5126, 34962, True), 'NORMAL': add(np.float32(n), 'VEC3', 5126, 34962), '_BAKE': add(np.uint8(np.clip(b, 0, 1) * 255), 'VEC4', 5121, 34962, norm=True)}, 'indices': add(np.uint32(np.asarray(f).reshape(-1, 1)), 'SCALAR', 5125, 34963)}]}); J['nodes'].append({'mesh': k, 'name': nm}); J['scenes'][0]['nodes'].append(k)
    B_ += b'\0' * (-len(B_) % 4); J['buffers'] = [{'byteLength': len(B_)}]; j = json.dumps(J).encode(); j += b' ' * (-len(j) % 4); open(f'{OUT}/{name}.glb', 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B_), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B_), 0x004E4942) + B_)
def at(g, p): return map_coordinates(g, ((np.asarray(p) - LO) / VOX).T, order=1, mode='nearest')
best = None
for name, tris in (('hollow', 78000), ('hollowlow', 20000)):
    v, f = thin(V, F, tris); n, fn = smoothn(v, f); o = shade(v, n, (v, f)); b = np.stack([o, hsh(at(L.astype(np.float32), v).round(), 4), np.clip(at(n2, v) * .5 + .5, 0, 1), np.clip(at(mid.astype(np.float32), v), 0, 1)], 1); write(name, [('rock', v, n, b, f)]); print(name, len(v), len(f), 'shade', round(float(o.mean()), 3), flush=True)
    if best is None: best = (v, f, n, fn, o)
# ---- the ground he can stand on, and where plants hold on
CELL = .25; g = np.arange(-19, 19.01, CELL); GX, GZ = np.meshgrid(g, g, indexing='ij'); solid = D < 0; ys = ax[1]; ti = N[1] - 1 - np.argmax(solid[:, ::-1, :], axis=1); H = ys[ti].astype(np.float32)
fr = np.clip(np.take_along_axis(D, ti[:, None, :], 1)[:, 0] / (np.take_along_axis(D, ti[:, None, :], 1)[:, 0] - np.take_along_axis(D, np.minimum(ti + 1, N[1] - 1)[:, None, :], 1)[:, 0] - 1e-6), 0, 1); H = H + fr * VOX; hh = map_coordinates(H, [(GX - LO[0]) / VOX, (GZ - LO[2]) / VOX], order=1); q8 = np.uint8(np.clip((hh + 1) / 2.4 * 255, 0, 255).round())
v, f, n, fn, o = best; ar = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) / 2; ce = v[f].mean(1); rr, aa = np.hypot(ce[:, 0], ce[:, 2]), np.arctan2(ce[:, 0], ce[:, 2]); nr = np.abs(np.mod(aa - NEAR + math.pi, 2 * math.pi) - math.pi)
def pick(w, k): i = rng.choice(len(f), k, p=w / w.sum()); bc = rng.dirichlet((1, 1, 1), k); p = np.einsum('ij,ijk->ik', bc, v[f[i]]); m = np.einsum('ij,ijk->ik', bc, n[f[i]]); return p, m / np.linalg.norm(m, axis=1)[:, None]
clear = (nr * 14.5 > 1.9) | (rr < 13); w = ar * (fn[:, 1] > .72) * clear * (((rr > 13.6) & (rr < 18.2)) * 1. + ((rr < 4.9) & (rr > 1.6)) * 1.3 + ((ce[:, 1] < -.8) & (ce[:, 1] > -8)) * 2.6); P1, _ = pick(w, 420)
den = np.clip(.15 + at(n4, ce) * .9 + at(n2, ce) * .4, 0, 1); w = ar * (np.abs(fn[:, 1]) < .55) * den * np.clip((ce[:, 1] + 6.5) / 5, 0, 1) * ((nr * 14 > 1.4) | (rr < 9)); P2, N2 = pick(w, 1300); T2 = np.clip(at(n4, P2) * .5 + .5 + P2[:, 1] * .03, 0, 1)
json.dump({'near': NEAR, 'cell': CELL, 'n': len(g), 'lo': -19, 'h': base64.b64encode(q8.tobytes()).decode(), 'ferns': [[round(float(c), 2) for c in p] for p in P1], 'ivy': [[round(float(c), 2) for c in (*p, *m, t)] for p, m, t in zip(P2, N2, T2)]}, open(OUT + '/hollow.json', 'w'), separators=(',', ':')); print('near platform', [round(float(hh[int((-q + 19) / CELL), int(19 / CELL)]), 2) for q in (13, 13.5, 14, 15, 16, 17, 18)], 'pillar', [round(float(hh[int((-q + 19) / CELL), int(19 / CELL)]), 2) for q in (0, 1, 2, 3, 4, 4.5, 5)])
if len(sys.argv) > 2:
    m = bpy.data.meshes.new('w'); m.from_pydata(Q(v).tolist(), [], f.tolist()); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); ob = bpy.data.objects.new('w', m); S_.collection.objects.link(ob); w_ = bpy.data.worlds.new('w'); S_.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = (.6, .75, 1, 1); l = bpy.data.lights.new('s', 'SUN'); l.energy = 4; q = bpy.data.objects.new('s', l); q.rotation_euler = (.8, .1, -.9); S_.collection.objects.link(q); c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); S_.collection.objects.link(co); S_.camera = co; c.lens = 22; S_.render.engine = 'CYCLES'; S_.cycles.samples = 10; S_.cycles.use_denoising = False; S_.render.resolution_x, S_.render.resolution_y = 960, 600; S_.view_settings.view_transform = 'Standard'; S_.render.threads_mode = 'FIXED'; S_.render.threads = 2
    for nm, e, t in (('h1', (-19, 4.5, 3), (0, -2.5, 0)), ('h2', (-15.5, 1.8, 0), (0, .2, 0)), ('h3', (-3, 16, 22), (0, -3, 0))): A_, B2 = Vector(Q(np.array([e]))[0].tolist()), Vector(Q(np.array([t]))[0].tolist()); co.location = A_; co.rotation_euler = (B2 - A_).to_track_quat('-Z', 'Y').to_euler(); S_.render.filepath = sys.argv[2] + '/' + nm + '.png'; bpy.ops.render.render(write_still=True)
