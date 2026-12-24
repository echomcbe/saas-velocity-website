# The sea cave under the Head: a tunnel of six-sided columns the sea runs into, a room lit from under the water, old stairs, and the oil cellar.
# Metres, y up, 0 is low water, x runs inland. python grotto.py workdir outdir
import sys, json, struct, math, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates, distance_transform_edt, binary_erosion
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from PIL import Image
import bpy
from mathutils import Vector
W, OUT = sys.argv[1], sys.argv[2]; VOX = float(sys.argv[3]) if len(sys.argv) > 3 else .13; rng = np.random.default_rng(12)
LO, HI = np.array([-9., -7.2, -14.6]), np.array([63.4, 10.6, 12.4]); N = np.ceil((HI - LO) / VOX).astype(int); ax = [np.float32(LO[k] + np.arange(N[k]) * VOX) for k in range(3)]
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); hsh = lambda *k: (lambda s: np.float32(s - np.floor(s)))(np.sin(sum(np.asarray(q, np.float64) * w for q, w in zip(k, (127.1, 311.7, 74.7)))) * 43758.5453)
def field(s, seed, ani=(1, 1, 1)):
    q = np.random.default_rng(seed); n = [max(4, int(np.ceil((HI[k] - LO[k]) / (s * ani[k]))) + 4) for k in range(3)]; g = q.normal(size=n); g = gaussian_filter(g, .75, mode='wrap'); g /= g.std() * 1.6; X, Y, Z = np.meshgrid(*[(ax[k] - LO[k]) / (s * ani[k]) + 1 for k in range(3)], indexing='ij'); return map_coordinates(g, [X, Y, Z], order=1, mode='nearest').astype(np.float32)
# ---- the shape in plan: how far inside the open space a point is, and where floor and roof are there
mid = lambda x: 1.3 * np.sin(np.clip(x, -9, 22) * .13); R0 = (31., -1.4, 13.2, 10.4)
def plan(x, z):
    hw = 4.3 - .6 * sm(-4, 18, x) + .35 * np.sin(x * .7); tun = np.minimum(hw - np.abs(z - mid(x)), 24 - x); a = np.arctan2(z - R0[1], x - R0[0]); r = np.hypot((x - R0[0]) / R0[2], (z - R0[1]) / R0[3]); room = (1 + .05 * np.sin(a * 3 + 1) + .035 * np.sin(a * 5 + .4) - r) * R0[3]; return tun, room
def floors(x, z, q):
    t, m = plan(x, z); s = z - mid(x); hw = 4.3 - .6 * sm(-4, 18, x); f = np.full(len(x), -5.8); f = np.where((x < 19), -3.6 - q[0] * 1.2, f - q[0] * 1.1)
    edge = hw - 2.7 - .35 * np.sin(x * .9); led = s > edge; f = np.where(led & (x < 20.5), .62 + (q[1] - .5) * .16 + .5 * sm(hw - 1.1, hw - .2, s) * q[2], f)      # the way in, on broken column heads
    step = (s > edge - 1.5) & ~led & (x < 20.5); f = np.where(step, -1.5 + q[1] * 1.9, f); far = (s < -hw + 1.3) & (x < 17); f = np.where(far, -.9 + q[1] * 1.5, f)
    # a landing that runs a little way into the blue room, and steps down into the water
    d = np.hypot((x - 21.2) / 3.0, (z - 4.6) / 2.6); f = np.where(d < 1, np.maximum(f, .5 + (q[1] - .5) * .12), f); f = np.where((d >= 1) & (d < 1.45), np.maximum(f, -.15 - (d - 1) * 3.2 + (q[1] - .5) * .5), f)
    e = np.hypot((x - 42.3) / 2.7, (z - 1.1) / 2.5); f = np.where(e < 1, np.maximum(f, -1.25 + (q[1] - .5) * .2), f); f = np.where((e >= 1) & (e < 1.7), np.maximum(f, -1.3 - (e - 1) * 4 + (q[1] - .5) * .6), f)
    rim = sm(1.9, .3, m) * (x > 23); f = np.where((rim > .1) & (z > -9), np.maximum(f, -5 + rim * (4.7 + q[2] * 1.7) - (q[1] > .6) * 1.1), f); return f      # broken heads all round the edge
def roofs(x, z, q):
    t, m = plan(x, z); a = 6.7 - 1.7 * sm(-6, 17, x) + .5 * np.sin(x * .5) - .16 * np.clip(3.4 - t, 0, 9) ** 1.7; b = 2.7 + 6.3 * np.sqrt(np.clip(m / 10.4, 0, 1)) + .4 * np.sin(x * .35 + z * .3); c = np.maximum(np.where(t > 0, a, -9), np.where(m > 0, b, -9)); return c + (q[2] - .5) * .55 - (q[3] > .82) * q[0] * .8
# ---- columns
G = .74; i, j = np.meshgrid(np.arange(-16, 120), np.arange(-26, 26), indexing='ij'); sx = (i * G + (j % 2) * G / 2).ravel(); sz = (j * G * .866).ravel(); P = np.stack([sx, sz], 1) + rng.uniform(-.115, .115, (len(sx), 2)); P = P[(P[:, 0] > LO[0] - 2) & (P[:, 0] < HI[0] + 2) & (P[:, 1] > LO[2] - 2) & (P[:, 1] < HI[2] + 2)]; q = rng.uniform(size=(5, len(P))); F, C = floors(P[:, 0], P[:, 1], q), roofs(P[:, 0], P[:, 1], q); t, m = plan(P[:, 0], P[:, 1]); shut = np.maximum(t, m) < 0; F[shut], C[shut] = 40, -40
print('columns', len(P), 'open', int((~shut).sum())); XX, ZZ = np.meshgrid(ax[0], ax[2], indexing='ij'); n4, n1, n0 = field(3.4, 1), field(.9, 3), field(.4, 4); wob = field(1.7, 6, (1, 3, 1)); K = 7
D = np.empty(N, np.float32); tree = cKDTree(P); Y = ax[1]; IDX = np.empty(N, np.int32); EDG = np.empty(N, np.float32)
for ix in range(N[0]):
    pts = np.stack([np.repeat(ax[0][ix], N[1] * N[2]) + wob[ix].ravel() * .05, np.tile(ax[2], N[1]) + n1[ix].ravel() * .025], 1); y = np.repeat(Y, N[2]); dd, ii = tree.query(pts, k=K); s0 = P[ii[:, 0]]; seg = np.floor(y / .92 + q[4][ii] .T * 7); off = (hsh(ii.T, seg) - .5) * .085; act = np.minimum(y - F[ii].T, C[ii].T - y); e = (dd[:, 1:] ** 2 - dd[:, :1] ** 2) / (2 * np.linalg.norm(P[ii[:, 1:]] - s0[:, None], axis=2) + 1e-6); e = e.T; o = act[1:] > 0; far = np.full_like(e, 9.)
    pos = np.minimum(act[0], np.where(~o, e + off[1:], 9).min(0)); neg = np.maximum(act[0], -np.where(o, e - off[0], 9).min(0)); D[ix] = np.where(act[0] > 0, pos, neg).reshape(N[1], N[2]); IDX[ix] = ii[:, 0].reshape(N[1], N[2]); EDG[ix] = e.min(0).reshape(N[1], N[2])
D = np.clip(D, -1.2, 1.2); D += n1 * .035 + n0 * .022; X, YY, Z = np.meshgrid(*ax, indexing='ij')
# the hole the light comes in by, low down in the far wall of the blue room
win = 1 - np.sqrt(((X - 31.5) / 5.4) ** 2 + ((YY + 3.6) / 1.75) ** 2); win = np.minimum(win * 1.7, np.minimum(-9.2 - Z, Z + 14.9)); D = np.maximum(D, win + n1 * .12 + n0 * .05)
# ---- stairs cut by hand, and the room somebody built at the top of them
SX0, SX1, SY0, SY1, SZ = 41.2, 51.4, -1.25, 3.3, 1.5; run = (SX1 - SX0) / 23; k = np.floor((X - SX0) / run); st = SY0 + np.clip(k + 1, 0, 23) * (SY1 - SY0) / 23; wear = .05 * np.exp(-((Z - SZ) / .45) ** 2) + n0 * .01; fl = st - wear; arch = fl + 1.75 + np.sqrt(np.clip(1.15 ** 2 - (Z - SZ) ** 2, 0, 9)) * .72; stair = np.minimum(np.minimum(YY - fl, arch - YY), np.minimum(1.08 - np.abs(Z - SZ) + n1 * .05, np.minimum(X - 43.6, SX1 + .5 - X)))
treads = np.minimum(np.minimum(YY - fl, 1.6 - YY), np.minimum(1.12 - np.abs(Z - SZ) + n1 * .05, np.minimum(X - SX0, 44.4 - X)))      # the lowest ones stand in the water: rock is added under them
low = np.minimum(np.minimum(fl - YY, 1.3 - np.abs(Z - SZ) + n1 * .08), np.minimum(X - SX0 + .1, 44.6 - X)); D = np.minimum(D, -low)
CX0, CX1, CZ0, CZ1, CY = 51.4, 60.6, -2.3, 5.3, 3.3; zc = (CZ0 + CZ1) / 2; hz = (CZ1 - CZ0) / 2; vault = CY + 1.55 + 1.75 * np.sqrt(np.clip(1 - ((Z - zc) / hz) ** 2, 0, 1)); course = .43; kk = np.floor((YY - CY) / course); br = np.abs(((np.where((X - CX0 < .2) | (CX1 - X < .2), Z, X) + (kk % 2) * .39) / .78) % 1 - .5) * 2; jy = np.abs(((YY - CY) / course) % 1 - .5) * 2; joint = np.clip((np.maximum(br * .78, jy * course + .78 - course) - .7) / .06, 0, 1); block = (hsh(kk, np.floor((X + (kk % 2) * .39) / .78), np.floor(Z / .78)) - .5) * .05
cel = np.minimum(np.minimum(YY - CY - n0 * .012, vault - YY), np.minimum(np.minimum(X - CX0, CX1 - X), np.minimum(Z - CZ0, CZ1 - Z))) + joint * .045 + block; cel = np.where(YY < CY + .06, np.minimum(cel, YY - CY - n0 * .012 + .02 * joint), cel)
nic = lambda x0, x1, y0, y1, side: np.minimum(np.minimum(np.minimum(X - x0, x1 - X), np.minimum(YY - y0, y1 + .16 * np.sqrt(np.clip(1 - ((X - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2, 0, 1)) - YY)), side)
cel = np.maximum(cel, nic(53.2, 55.4, CY + .85, CY + 1.55, np.minimum(CZ1 + .45 - Z, Z - 4)));  cel = np.maximum(cel, nic(56.6, 58.8, CY + .85, CY + 1.55, np.minimum(CZ1 + .45 - Z, Z - 4)))      # two alcoves in the wall for the lamps
door = np.minimum(np.minimum(YY - CY, CY + 2.05 - YY), np.minimum(.62 - np.abs(X - 58.6), np.minimum(CZ0 + .3 - Z, Z - CZ0 + .55))); cel = np.maximum(cel, door); built = np.maximum(cel, np.where(X > 49, stair, -9))
D = np.maximum(D, np.maximum(stair, np.maximum(cel, treads))); D = gaussian_filter(D, .5)
edge = np.minimum.reduce([X - LO[0] - .4, HI[0] - .4 - X, YY - LO[1] - .4, HI[1] - .4 - YY, Z - LO[2] - .4, HI[2] - .4 - Z]); D = np.minimum(D, edge * 1.); print('carved', D.shape, flush=True)
V, T, _, _ = marching_cubes(D, 0); V = np.float32(V * VOX + LO); c = V[T].mean(1); u = ((c - LO) / VOX).T; g = np.stack([map_coordinates(np.gradient(D, axis=a), u, order=1) for a in range(3)], 1); nf = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
if (nf * g).sum(1).mean() < 0: T = T[:, ::-1]
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
nc, lab = connected_components(coo_matrix((np.ones(len(T) * 2), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), shape=(len(V), len(V))), False); big = np.bincount(lab).argmax(); T = T[lab[T[:, 0]] == big]; c = V[T].mean(1); T = T[(c[:, 0] > LO[0] + .6) & (c[:, 2] > LO[2] + .55)]; print('surface', len(T), flush=True)
# ---- fewer triangles
B = lambda v: np.asarray(v, np.float32)[:, [0, 2, 1]] * np.float32([1, -1, 1]); BI = lambda v: np.asarray(v)[:, [0, 2, 1]] * np.array([1, 1, -1.]); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
def mesh(name, v, t):
    m = bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co', B(v).ravel()); m.loops.add(t.size); m.polygons.add(len(t)); m.loops.foreach_set('vertex_index', np.int32(t).ravel()); m.polygons.foreach_set('loop_start', np.arange(0, t.size, 3, dtype=np.int32)); m.polygons.foreach_set('loop_total', np.full(len(t), 3, np.int32)); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(t), bool)); o = bpy.data.objects.new(name, m); S.collection.objects.link(o); return o
def split(e):      # cut long edges, twice
    import bmesh; m = bpy.data.meshes.new('s'); b = bmesh.new(); b.from_mesh(e)
    for lim in (1.5, .95): bmesh.ops.subdivide_edges(b, edges=[k for k in b.edges if k.calc_length() > lim], cuts=1, use_grid_fill=False); bmesh.ops.triangulate(b, faces=b.faces[:])
    b.to_mesh(m); b.free(); m.update(); return m
def thin(V, F, n):
    u, i = np.unique(F, return_inverse=True); o = mesh('m', V[u], i.reshape(-1, 3)); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = n / len(F); d.use_collapse_triangulate = True; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e = split(e); v = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', v); t = np.empty(len(e.polygons) * 3, np.int32); e.polygons.foreach_get('vertices', t); bpy.data.objects.remove(o); return BI(v.reshape(-1, 3)), t.reshape(-1, 3)
def normals(v, f):
    k = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n = np.zeros_like(v)
    for a in range(3): np.add.at(n, f[:, a], k)
    return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-9)
at = lambda g, p, o=1: map_coordinates(np.float32(g), ((np.asarray(p) - LO) / VOX).T, order=o, mode='nearest')
def light(v, t, n):
    P3 = lambda x, y, z: Vector((x, -z, y)); S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.render.threads_mode = 'FIXED'; S.render.threads = 2; S.cycles.max_bounces = 6; S.cycles.diffuse_bounces = 6; S.cycles.sample_clamp_indirect = 8; w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0, 0, 0, 1); w.light_settings.distance = 2.4
    def mat(name, col, em=0): m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (col, col, col, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0; b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = em; return m
    o = mesh('cave', v + n * .012, t); o.data.materials.append(mat('rock', .42)); a = o.data.color_attributes.new('b', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a; o.select_set(True); bpy.context.view_layer.objects.active = o
    def area(p, to, size, e): l = bpy.data.lights.new('A', 'AREA'); l.shape = 'DISK'; l.size = size; l.energy = e; ob = bpy.data.objects.new('A', l); ob.location = P3(*p); ob.rotation_euler = (P3(*to) - P3(*p)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(ob); return ob
    day = [area((-8.2, 3.2, -1), (6, 1.4, 0), 6, 1500)]
    # the water glows: strongest where the hole lets the day in, less the further you are from it
    sea = []; gx, gz = np.meshgrid(np.arange(19.5, 44, 1.), np.arange(-11.5, 9, 1.)); ks = [.12, .22, .4, .7, 1.2, 2.1, 3.7, 6.5]; quads = {k: [] for k in ks}
    for x, z in zip(gx.ravel(), gz.ravel()):
        if max(plan(np.array([x]), np.array([z]))[1][0], 0) <= .2 or at(D, [[x, -.02, z]])[0] < .15: continue
        e = 7.5 * math.exp(-math.hypot((x - 31.5) / 1.25, z + 10) / 5.2) + .16; quads[min(ks, key=lambda k: abs(math.log(k / e)))].append((x, z))
    for k, L in quads.items():
        if not L: continue
        v4 = np.concatenate([[[x - .5, -.02, z - .5], [x - .5, -.02, z + .5], [x + .5, -.02, z + .5], [x + .5, -.02, z - .5]] for x, z in L]); f = np.arange(len(v4)).reshape(-1, 4); f3 = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); q_ = mesh('sea', v4, f3); q_.data.materials.append(mat('sea%g' % k, 0, k)); q_.select_set(False); sea.append(q_)
    sea.append(area((31.5, -3.6, -13.4), (31.5, -4.4, 0), 5, 2600)); 
    l = bpy.data.lights.new('p', 'SPOT'); l.energy = 2600; l.spot_size = .5; l.spot_blend = .5; l.shadow_soft_size = .05; pipe = bpy.data.objects.new('p', l); pipe.location = P3(60.3, CY + 1.95, 2.4); pipe.rotation_euler = (P3(57.2, CY, 1.9) - pipe.location).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(pipe); every = day + sea + [pipe]
    adj = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); cnt = np.bincount(adj.ravel(), minlength=len(v)) + 0.; even = lambda x: .4 * x + .6 * (np.bincount(adj[:, 0], x[adj[:, 1]], len(v)) + np.bincount(adj[:, 1], x[adj[:, 0]], len(v))) / np.maximum(cnt, 1); res = {}
    def get(): b = np.empty(len(v) * 4, np.float32); a.data.foreach_get('color', b); return b.reshape(-1, 4)[:, :3].mean(1)
    for name, on, spp in (('blue', sea, 90), ('day', day, 90)):
        for l in every: l.hide_render = l not in on
        S.cycles.samples = spp; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS'); x = get(); x = even(even(x)); res[name] = x; res['pipe'] = x * 0; print(name, [float(np.percentile(x, p).round(3)) for p in (50, 90, 99, 99.9)], flush=True)
    for l in every: l.hide_render = True
    S.cycles.samples = 64; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); res['ao'] = even(get()); print('ao', res['ao'].mean(), flush=True); bpy.data.objects.remove(o)
    for l in every: bpy.data.objects.remove(l)
    return res
MAX = {'pipe': 14., 'blue': 9., 'day': 12.}; b8 = lambda x: np.uint8(np.clip(x, 0, 1) * 255 + .5)
def write(name, v, n, t, bake, mat, size):
    c = v[t].mean(1); key = (np.floor((c[:, 0] - LO[0]) / size)).astype(int); Bf = b''; J = {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': []}], 'nodes': [], 'meshes': [], 'accessors': [], 'bufferViews': []}
    def add(a, ty, ct, tg, mm=False, norm=False):
        nonlocal Bf; Bf += b'\0' * (-len(Bf) % 4); J['bufferViews'].append({'buffer': 0, 'byteOffset': len(Bf), 'byteLength': a.nbytes, 'target': tg}); Bf += a.tobytes(); d = {'bufferView': len(J['bufferViews']) - 1, 'componentType': ct, 'count': len(a), 'type': ty}
        if mm: d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        if norm: d['normalized'] = True
        J['accessors'].append(d); return len(J['accessors']) - 1
    for k in np.unique(key):
        f = t[key == k]; u, i = np.unique(f, return_inverse=True); p = add(np.float32(v[u]), 'VEC3', 5126, 34962, True); a = {'POSITION': p, 'NORMAL': add(np.float32(n[u]), 'VEC3', 5126, 34962), '_BAKE': add(bake[u], 'VEC4', 5121, 34962, norm=True), '_MAT': add(mat[u], 'VEC4', 5121, 34962, norm=True)}; ix = add(np.uint32(i.reshape(-1)), 'SCALAR', 5125, 34963); J['meshes'].append({'primitives': [{'attributes': a, 'indices': ix}]}); J['nodes'].append({'mesh': len(J['meshes']) - 1, 'name': 'c%d' % k}); J['scenes'][0]['nodes'].append(len(J['nodes']) - 1)
    Bf += b'\0' * (-len(Bf) % 4); J['buffers'] = [{'byteLength': len(Bf)}]; j = json.dumps(J).encode(); j += b' ' * (-len(j) % 4); open(f'{W}/{name}.glb', 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(Bf), len(j), 0x4E4F534A) + j + struct.pack('<II', len(Bf), 0x004E4942) + Bf)
for name, tris, size in (('grotto', 120000, 12.), ('grottolow', 34000, 18.)):
    v, f = thin(V, T, tris); n = normals(v, f); L = light(v, f, n); bake = np.stack([b8(np.sqrt(np.clip(L[k] / m, 0, 1))) for k, m in MAX.items()] + [b8(L['ao'])], 1); near = np.clip(np.rint((v - LO) / VOX).astype(int), 0, N - 1); cid = IDX[near[:, 0], near[:, 1], near[:, 2]]; ed = EDG[near[:, 0], near[:, 1], near[:, 2]]; blt = np.clip(at(built, v) * 6 + 1, 0, 1); mat = np.stack([b8(q[4][cid]), b8(ed / .37), b8(blt), b8(np.clip((v[:, 1] + 7) / 18, 0, 1))], 1); write(name, v, n, f, bake, mat, size); print(name, len(v), len(f), flush=True)
# ---- the floor he walks on: 20 cm squares
fc = .2; nx, nz = int((HI[0] - LO[0]) / fc), int((HI[2] - LO[2]) / fc); wx, wz = LO[0] + (np.arange(nx) + .5) * fc, LO[2] + (np.arange(nz) + .5) * fc; H = np.full((nx, nz), -30.); TOP = np.zeros((nx, nz)); ys = np.arange(LO[1] + .3, HI[1] - .3, .04)
for a, x in enumerate(wx):
    p = np.stack(np.broadcast_arrays(x, ys[:, None], wz[None]), -1).reshape(-1, 3); o = at(D, p).reshape(len(ys), nz) > 0
    for b in range(nz):
        c = o[:, b]
        if not c.any(): continue
        e = np.flatnonzero(np.diff(np.r_[0, c.astype(int), 0])); r = [(e[2 * i], e[2 * i + 1]) for i in range(len(e) // 2)]; s = max(r, key=lambda k: k[1] - k[0]); H[a, b] = ys[s[0]] - .02; TOP[a, b] = (s[1] - s[0]) * .04
Hs = H.copy(); bad = H < -29; idx = distance_transform_edt(bad, return_distances=False, return_indices=True); Hf = H[idx[0], idx[1]]; Hs = gaussian_filter(Hf, .7); ok = (H > -1.3) & (TOP > 1.72); gx = np.abs(np.gradient(Hs, fc)).max(0); ok &= gx < 2.2; ok = binary_erosion(ok, np.ones((3, 3)))
hi = np.uint32(np.clip((Hs + 30) / 60 * 65535, 0, 65535)); im = np.stack([hi >> 8, hi & 255, np.uint8(np.clip(TOP, 0, 25) * 5) * 2 + ok], 2).astype(np.uint8); Image.fromarray(im.transpose(1, 0, 2)).save(OUT + '/grotto.png', optimize=True)
json.dump({'lo': [LO[0], LO[2]], 'cell': fc, 'n': [nx, nz], 'max': MAX}, open(OUT + '/grotto.json', 'w')); print('floor', nx, nz, 'walk', int(ok.sum())); np.savez_compressed(W + '/floor.npz', H=Hs, TOP=TOP, ok=ok)
for r_ in range(0, nz, 4): print(''.join('#' if TOP[a, r_] < .3 else 'o' if ok[a, r_] and Hs[a, r_] > -.1 else 'w' if ok[a, r_] else '~' if Hs[a, r_] < 0 else '^' for a in range(0, nx, 3)))
