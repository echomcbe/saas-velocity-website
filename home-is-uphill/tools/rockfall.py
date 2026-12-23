# The rockfall on the middle trail and the two cave mouths. A scanned cliff is set into the hillside, a hole is opened in its natural crack,
# and scanned boulders are dropped with real physics so they lie the way fallen rock lies.
# python rockfall.py land.json scansdir workdir outdir
import bpy, sys, json, struct, base64, math, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
LJ, SD, W, OUT_ = sys.argv[1:5]; J = json.load(open(LJ)); LH = np.float32(J['h']).reshape(J['nx'], J['nz']); tr = np.array(J['t']); i0 = J['i0']; O = np.array([13., 176., 348.]); rng = np.random.default_rng(11)
def land(x, z):
    u = np.clip((np.asarray(x, float) - J['x0']) / J['s'], 0, J['nx'] - 1.001); v = np.clip((np.asarray(z, float) - J['z0']) / J['s'], 0, J['nz'] - 1.001); i, j = u.astype(int), v.astype(int); f, g = u - i, v - j; return (LH[i, j] * (1 - f) + LH[i + 1, j] * f) * (1 - g) + (LH[i, j + 1] * (1 - f) + LH[i + 1, j + 1] * f) * g
def side(i, d): a = int(i) - i0; f = i - int(i); p = tr[a] + (tr[a + 1] - tr[a]) * f; v = tr[a + 2] - tr[a - 1]; v = v / np.hypot(*v); return np.array([p[0] - v[1] * d, p[1] + v[0] * d]), v      # d > 0 is downhill
IN, OUT, A, B = 176.6, 189., 179., 186.
def glb(f):
    b = open(f, 'rb').read(); n = struct.unpack_from('<I', b, 12)[0]; j = json.loads(b[20:20 + n]); D = b[28 + n:]; T = { 5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8, 5122: np.int16, 5120: np.int8 }; S = { 'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4 }
    def acc(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; t = np.dtype(T[a['componentType']]); c = S[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride', 0) or t.itemsize * c; r = np.ndarray((a['count'], c), t, D, o, (st, t.itemsize)).copy(); r = r.astype(np.float32) / np.iinfo(t).max if a.get('normalized') else r; return r
    o = {}
    for q in j['nodes']:
        if 'mesh' not in q: continue
        p = j['meshes'][q['mesh']]['primitives'][0]; M = np.eye(4)
        if 'matrix' in q: M = np.array(q['matrix']).reshape(4, 4).T
        else: M = np.array(Matrix.LocRotScale(Vector(q.get('translation', (0, 0, 0))), __import__('mathutils').Quaternion([q.get('rotation', (0, 0, 0, 1))[k] for k in (3, 0, 1, 2)]), Vector(q.get('scale', (1, 1, 1)))))
        v = acc(p['attributes']['POSITION']) @ M[:3, :3].T + M[:3, 3]; nn = acc(p['attributes']['NORMAL']) @ np.linalg.inv(M[:3, :3]); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9; o[q['name']] = [np.float32(v), np.float32(nn), np.float32(acc(p['attributes']['TEXCOORD_0'])), acc(p['indices']).reshape(-1, 3).astype(np.int64)]
    return o
Q = lambda a: np.asarray(a, np.float32)[:, [0, 2, 1]] * np.float32([1, -1, 1]); QI = lambda a: np.asarray(a)[:, [0, 2, 1]] * np.array([1, 1, -1.])
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
def mesh(name, v, t): m = bpy.data.meshes.new(name); m.from_pydata(Q(v).tolist(), [], np.asarray(t).tolist()); m.update(); o = bpy.data.objects.new(name, m); S.collection.objects.link(o); return o
OUTV, OUTN, OUTU, OUTT, GRP, DEEP = [], [], [], [], [], []; base = 0
def emit(v, n, u, t, g, deep=None):
    global base; OUTV.append(np.float32(v)); OUTN.append(np.float32(n)); OUTU.append(np.float32(u)); OUTT.append(np.asarray(t) + base); GRP.append(np.full(len(t), g)); DEEP.append(np.zeros(len(v), np.float32) if deep is None else np.float32(deep)); base += len(v)
# ---- the cliff, once for each mouth
C = glb(SD + '/namaqualand_cliff_02.glb'); cv, cn, cu, ct = next(iter(C.values())); RX, RY, SC = -5.3, 1.05, 1.08; info = []; solid = []
print('scan', cv.min(0), cv.max(0)); pit = cv[(np.abs(cv[:, 0] - RX) < .5) & (cv[:, 1] > 1.5) & (cv[:, 1] < 2.6)]; print('depth in the crack', np.percentile(pit[:, 2], [5, 50, 95]).round(2)); fr = cv[(np.abs(cv[:, 0] - RX) < 4) & (cv[:, 1] > 1.2) & (cv[:, 1] < 3)]; FZ = np.percentile(fr[:, 2], 88)
def inside(P, poly): x, y = P[:, 0], P[:, 1]; c = np.zeros(len(P), bool); n = len(poly); [c.__ixor__((((poly[i][1] > y) != (poly[i - 1][1] > y)) & (x < (poly[i - 1][0] - poly[i][0]) * (y - poly[i][1]) / (poly[i - 1][1] - poly[i][1] + 1e-12) + poly[i][0]))) for i in range(n)]; return c
MOUTH = [(-6.35, .6), (-6.25, 1.7), (-6.02, 2.35), (-5.85, 2.95), (-5.5, 3.1), (-5.2, 2.7), (-4.75, 2.35), (-4.42, 1.75), (-4.3, .6)]
for k, mir, tilt, dface in ((IN, 1, .05, -3.1), (OUT, -1, -.05, -3.1)):
    p, v = side(k, dface); out = np.array([-v[1], v[0]]); gy = float(land(*side(k, -2.3)[0])); ct_ = np.cos(tilt), np.sin(tilt); X = np.array([v[0] * mir, 0, v[1] * mir]); Z = np.array([out[0], 0, out[1]]); Y = np.array([0, 1., 0]); lean = .06; R = np.stack([X * ct_[0] + Y * ct_[1] * mir * 0 + Y * ct_[1], Y * ct_[0] - X * ct_[1], Z], 1); R = R @ np.array([[1, 0, 0], [0, np.cos(lean), np.sin(lean)], [0, -np.sin(lean), np.cos(lean)]]); org = np.array([p[0], gy, p[1]]); place = lambda q: (q - np.array([RX, RY, FZ])) * SC @ R.T + org
    c = cv[ct].mean(1); cut = inside(c[:, :2], MOUTH) & (c[:, 2] < FZ + .2); keep = ct[~cut]; hole = ct[cut]
    # keep the one big piece
    par = np.arange(len(cv)); 
    def root(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    # welding by place, so seams in the picture do not count as edges
    key = np.unique(np.round(cv * 500).astype(np.int64), axis=0, return_inverse=True)[1].reshape(-1); wt = key[keep]; ed = np.sort(np.concatenate([wt[:, [0, 1]], wt[:, [1, 2]], wt[:, [2, 0]]]), 1); ue, cnt = np.unique(ed, axis=0, return_counts=True); rim = ue[cnt == 1]; rep = np.zeros(key.max() + 1, np.int64); rep[key] = np.arange(len(cv)); hk = np.unique(key[hole]); rimh = rim[np.isin(rim, hk).all(1)]
    v0 = place(cv); n0 = cn @ R.T; t0 = keep if mir > 0 else keep[:, ::-1]; use = np.unique(t0); re = np.zeros(len(cv), np.int64); re[use] = np.arange(len(use)); emit(v0[use], n0[use], cu[use], re[t0], 0); solid.append((v0[use], re[t0]))
    # the throat: the ring of broken edge, drawn back into the hill until it is black. Order the ring first
    nb = {}; [nb.setdefault(a, []).append(b) or nb.setdefault(b, []).append(a) for a, b in rimh]; loops = []; seen = set()
    for s in nb:
        if s in seen: continue
        L = [s]; seen.add(s); cur = s
        while True:
            nx = [q for q in nb[cur] if q not in seen]
            if not nx: break
            cur = nx[0]; seen.add(cur); L.append(cur)
        loops.append(L)
    L = max(loops, key=len); ring = place(cv[rep[np.array(L)]]); print('mouth', k, 'cut', cut.sum(), 'ring', len(L), 'loops', [len(q) for q in loops], 'size', np.ptp(cv[rep[np.array(L)]][:, :2], axis=0).round(2)); inn = -Z; cen = ring.mean(0); N = len(L); steps = [0, .1, .35, .7, 1.1, 1.6, 2.2, 3., 4.]; V, DP = [], []
    fl = gy + .02
    for a, s in enumerate(steps):
        g = 1 - .05 * min(1, s / .3) + .2 * np.clip((s - .3) / .8, 0, 1) - .12 * s / 4; q = ring - cen; q = q - np.outer(q @ inn, inn) * min(1, s / 1.1); r = cen + q * np.array([g, g, g]) + inn * s + Y * .12 * s * 0 + X * .16 * s * np.sin(s * .9); r += rng.normal(0, .05 if s > .2 else 0, r.shape) + (np.sin(np.arange(N) * 2.1 + a * 1.7)[:, None] * .07 * min(1, s)) * (q / (np.linalg.norm(q, axis=1)[:, None] + .01)); r[:, 1] = np.maximum(r[:, 1], fl - .1 - .03 * s + rng.normal(0, .03, N)) if s else r[:, 1]; V.append(r); DP.append(np.full(N, min(1, s / 2.4)))
    V.append(np.repeat((cen + inn * 4.2)[None], 1, 0)); DP.append(np.ones(1)); V = np.concatenate(V); DP = np.concatenate(DP); T = []
    for a in range(len(steps) - 1):
        for i in range(N): b = (i + 1) % N; T += [[a * N + i, a * N + b, (a + 1) * N + i], [a * N + b, (a + 1) * N + b, (a + 1) * N + i]]
    e = (len(steps) - 1) * N; T += [[e + i, e + (i + 1) % N, len(V) - 1] for i in range(N)]; T = np.array(T); fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); ax = cen + inn * 2; T = T if ((ax - V[T].mean(1)) * fn).sum() > 0 else T[:, ::-1]; fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); vn = np.zeros_like(V); [np.add.at(vn, T[:, i], fn) for i in range(3)]; vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-9; emit(V, vn, np.zeros((len(V), 2)), T, 2, DP); solid.append((V, T))
    # skirt: the outer edge of the scan goes on back into the hill
    outer = rim[~np.isin(rim, hk).all(1)]; q = place(cv[rep[outer.ravel()]]); m = len(q); mid = q.mean(0); hang = (q[:, 1] < mid[1] + 1.2) | (np.abs((q - org) @ X) > 6.5 * SC); low = np.where(hang[:, None], np.c_[q[:, 0], np.minimum(land(q[:, 0], q[:, 2]) - .5, q[:, 1] - .1), q[:, 2]] - Z * .35, q - Z * 2.4 - Y * .6); vv = np.concatenate([q, low]); i = np.arange(0, m, 2); tt = np.concatenate([np.stack([i, i + 1, i + m], 1), np.stack([i + 1, i + 1 + m, i + m], 1)]); fn = np.cross(vv[tt[:, 1]] - vv[tt[:, 0]], vv[tt[:, 2]] - vv[tt[:, 0]]); c0 = place(cv).mean(0) - Z; fl_ = ((vv[tt].mean(1) - c0) * fn).sum(1) < 0; tt[fl_] = tt[fl_][:, ::-1]; fn[fl_] *= -1; sn = np.zeros_like(vv); [np.add.at(sn, tt[:, a], fn) for a in range(3)]; sn /= np.linalg.norm(sn, axis=1)[:, None] + 1e-9; emit(vv, sn, np.zeros((len(vv), 2)), tt, 2, np.zeros(len(vv)))
    info.append({ 'c': [*(cen - O).round(3).tolist()], 'out': out.round(4).tolist(), 'y': round(gy - O[1], 3) })
# ---- physics
bpy.ops.rigidbody.world_add(); RW = S.rigidbody_world; RW.collection = bpy.data.collections.new('rb'); RW.substeps_per_frame = 12; RW.solver_iterations = 24
def body(o, kind, shape, fr=.95, mass=1):
    RW.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True)
    if o.rigid_body is None: bpy.ops.rigidbody.object_add()
    b = o.rigid_body; b.type = kind; b.collision_shape = shape; b.friction = fr; b.restitution = .05; b.mass = mass; b.collision_margin = .008; b.use_margin = True; b.angular_damping = .5; b.linear_damping = .12; o.select_set(False)
nx, nz = LH.shape; gx, gz = np.meshgrid(J['x0'] + np.arange(nx) * J['s'], J['z0'] + np.arange(nz) * J['s'], indexing='ij'); G = np.c_[gx.ravel(), LH.ravel(), gz.ravel()]; i = (np.arange(nx - 1)[:, None] * nz + np.arange(nz - 1)).ravel(); GT = np.r_[np.c_[i, i + 1, i + nz], np.c_[i + 1, i + nz + 1, i + nz]]; go = mesh('land', G - O, GT); body(go, 'PASSIVE', 'MESH', 1.2)
for a, (v, t) in enumerate(solid): body(mesh('s%d' % a, v - O, t), 'PASSIVE', 'MESH', 1.)
def guard(k, d0, d1, th=.15):
    p, v = side(k, (d0 + d1) / 2); o = np.array([-v[1], v[0]]); h = float(land(*p)); c = []; 
    for a in (-th, th):
        for b in ((d0 - d1) / 2, (d1 - d0) / 2):
            for y in (-3, 24): c.append([p[0] + v[0] * a + o[0] * b, h + y, p[1] + v[1] * a + o[1] * b])
    m = mesh('g', np.array(c) - O, [[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [1, 5, 7], [1, 7, 3], [0, 2, 6], [0, 6, 4]]); body(m, 'PASSIVE', 'CONVEX_HULL', .2); return m
guards = [guard(178.35, -7, 4.5), guard(186.75, -7, 4.5)]
RK = glb(SD + '/rock_moss_set_01.glb'); KIND = []
for nm, (v, n, u, t) in RK.items():
    c = (v.min(0) + v.max(0)) / 2; v = v - c; size = np.ptp(v, axis=0).max(); full = (v / size, n, u, t); o = mesh('lo' + nm, v / size, t); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .3; dg = bpy.context.evaluated_depsgraph_get(); lm = o.evaluated_get(dg).to_mesh(); lv = QI(np.array([q.co for q in lm.vertices])); lt = np.array([list(p.vertices) for p in lm.polygons]); from scipy.spatial import cKDTree; near = cKDTree(full[0]).query(lv)[1]; KIND.append((full, (np.float32(lv), full[1][near], full[2][near], lt), size)); bpy.data.objects.remove(o)
rocks = []
def drop(k, d, h, s, big, yaw=None):
    p, v = side(k, d); i = rng.integers(len(KIND)); f = KIND[i][0 if big else 1]; st = np.array([rng.uniform(.8, 1.15), rng.uniform(.75, 1.2), rng.uniform(.8, 1.15)]) * s; vv = f[0] * st; o = mesh('r', vv, f[3]); o.location = Vector(Q(np.array([[p[0] - O[0], float(land(*p)) - O[1] + h, p[1] - O[2]]]))[0].tolist()); o.rotation_euler = rng.uniform(-3.14, 3.14, 3).tolist() if yaw is None else (rng.uniform(-.3, .3), rng.uniform(-.3, .3), yaw); body(o, 'ACTIVE', 'CONVEX_HULL', .95, float(s ** 3 * 2)); rocks.append((o, i, big, st, vv))
for a in range(13): drop(A + .55 + (B - A - 1.1) * a / 12, [-1.6, .3, 1.7][a % 3] + rng.uniform(-.4, .4), 1.5 + (a % 3) * .9, rng.uniform(2.3, 3.5), True, rng.uniform(-3, 3))
for a in range(48): drop(rng.uniform(A + .4, B - .4), rng.uniform(-3, 2), 5 + a * .22, rng.uniform(1.2, 2.7), True)
for a in range(95): drop(rng.uniform(A + .2, B - .2), rng.uniform(-3, 3.4), 9 + a * .12, rng.uniform(.45, 1.1), a < 30)
for a in range(170): drop(rng.uniform(A, B), rng.uniform(-3, 4), 12 + a * .06, rng.uniform(.16, .42), False)
for k in (IN, OUT):      # what came to rest beside each mouth, leaving a way in
    for a in range(34):
        s = rng.uniform(.14, .5) if a > 7 else rng.uniform(.7, 1.35); q = rng.choice([-1, 1]) * rng.uniform(1.0 + s * .45, 3.6); drop(k + q / 3, rng.uniform(-2.7, -1.7 + .4 * (abs(q) > 2)), .7 + (a % 6) * .45 + s, s, s > .6)
S.frame_start, S.frame_end = 1, 420; RW.point_cache.frame_start, RW.point_cache.frame_end = 1, 420
for f in range(1, 421): S.frame_set(f)
dg = bpy.context.evaluated_depsgraph_get(); gone = 0; low = []
for o, i, big, st, vv in rocks:
    M = np.array(o.evaluated_get(dg).matrix_world); K = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float); Rg = K.T @ M[:3, :3] @ K; loc = QI(M[:3, 3][None])[0] + O; d = np.min(np.hypot(tr[:, 0] - loc[0], tr[:, 1] - loc[2])); al = i0 + np.argmin(np.hypot(tr[:, 0] - loc[0], tr[:, 1] - loc[2])); f = KIND[i][0 if big else 1]
    if d > 16 or loc[1] < float(land(loc[0], loc[2])) - 1.5: gone += 1; continue
    size = st.max(); v = vv @ Rg.T + loc - np.array([0, .05 * size, 0]); n = (f[1] / st) @ Rg.T; n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; emit(v, n, f[2], f[3], 1); low.append((base - len(v), size))
print('rocks', len(rocks), 'rolled away', gone)
V, N, U, T, g, dp = np.concatenate(OUTV), np.concatenate(OUTN), np.concatenate(OUTU), np.concatenate(OUTT), np.concatenate(GRP), np.concatenate(DEEP); print('points', len(V), 'faces', len(T), [int((g == a).sum()) for a in range(3)])
# ---- how high it all stands above the ground
bv = BVHTree.FromPolygons(Q(V - O).tolist(), T.tolist()); s = .4; lo = np.array([-8., 326.]); n = (108, 112); ov = np.zeros(n, np.float32)
for a in range(n[0]):
    for b in range(n[1]):
        x, z = lo[0] + a * s, lo[1] + b * s; h = float(land(x, z)); hit = bv.ray_cast(Vector((x - O[0], -(z - O[2]), 40)), Vector((0, 0, -1)))
        if hit[0] is not None: ov[a, b] = max(0, hit[0].z + O[1] - h)
al = np.linspace(A - 2, B + 2, 60); cov = [round(float(max(ov[tuple(np.round((side(q, d)[0] - lo) / s).astype(int))] for d in (-1, -.5, 0, .5, 1))), 1) for q in al]; print('height along the trail', cov)
# ---- where things grow: on ledges of the cliff, and at the foot of the stones
fc = V[T].mean(1); nf = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); ar = np.linalg.norm(nf, axis=1); nf /= ar[:, None] + 1e-9; hh = fc[:, 1] - land(fc[:, 0], fc[:, 2]); ok = np.flatnonzero((g == 0) & (nf[:, 1] > .5) & (hh > .5) & (hh < 6)); plants = []; mo = [np.array(m['c'])[[0, 2]] + O[[0, 2]] for m in info]; near = lambda x, z: min(np.hypot(x - m[0], z - m[1]) for m in mo)
for i in rng.choice(ok, 70, replace=False, p=(lambda w: w / w.sum())(ar[ok] * np.array([3. if near(fc[a, 0], fc[a, 2]) < 4 else 1. for a in ok]))): plants.append([int(rng.random() < .72) and int(rng.random() < .75) + 0, *fc[i].round(2).tolist(), round(float(rng.uniform(.35, .75)), 2)])
while len(plants) < 190:
    k = rng.uniform(173, 192.5); (x, z), _ = side(k, rng.uniform(-4, 7)); a, b = np.round((np.array([x, z]) - lo) / s).astype(int); d = np.min(np.hypot(tr[:, 0] - x, tr[:, 1] - z))
    if not (2 < a < n[0] - 3 and 2 < b < n[1] - 3) or ov[a, b] > .06 or ov[a - 2:a + 3, b - 2:b + 3].max() < .3 or (d < 1.6 and not A < k < B) or any(abs((np.array([x, z]) - np.array(m['c'])[[0, 2]] - O[[0, 2]]) @ np.array([-m['out'][1], m['out'][0]])) < .75 and near(x, z) < 3 for m in info): continue
    plants.append([1 if rng.random() < .6 else 2 if rng.random() < .5 else 0, round(x, 2), round(float(land(x, z)), 2), round(z, 2), round(float(rng.uniform(.6, 1.25)), 2)])
# ---- soft shade where things touch
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.render.threads_mode = 'FIXED'; S.render.threads = 4; w = bpy.data.worlds.new('w'); S.world = w; w.light_settings.distance = 3; mesh('land', G - O - np.array([0, .04, 0]), GT)
o = mesh('fall', V - O, T); o.data.shade_smooth(); a = o.data.color_attributes.new('b', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; S.cycles.samples = 64; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); b = np.empty(len(V) * 4, np.float32); o.data.color_attributes['b'].data.foreach_get('color', b); ao = b.reshape(-1, 4)[:, 0]; print('ao', ao.mean())
b8 = lambda x: np.uint8(np.clip(x, 0, 1) * 255 + .5); at = np.stack([b8(ao), b8(dp), b8(g[np.searchsorted(np.arange(len(T)), 0)] * 0 + 0 * ao), b8((V[:, 1] - land(V[:, 0], V[:, 2])) / 4)], 1)
def write(name, sel):
    B_ = b''; Jn = { 'asset': { 'version': '2.0' }, 'scene': 0, 'scenes': [{ 'nodes': [] }], 'nodes': [], 'meshes': [], 'accessors': [], 'bufferViews': [] }
    def add(a, ty, ct, target, mm=False, norm=False):
        nonlocal B_; B_ += b'\0' * (-len(B_) % 4); Jn['bufferViews'].append({ 'buffer': 0, 'byteOffset': len(B_), 'byteLength': a.nbytes, 'target': target }); B_ += a.tobytes(); d = { 'bufferView': len(Jn['bufferViews']) - 1, 'componentType': ct, 'count': len(a), 'type': ty }
        if mm: d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        if norm: d['normalized'] = True
        Jn['accessors'].append(d); return len(Jn['accessors']) - 1
    for k, nm in enumerate(('cliff', 'moss', 'dark')):
        f = T[(g == k) & sel]; u, i = np.unique(f, return_inverse=True); Jn['meshes'].append({ 'primitives': [{ 'attributes': { 'POSITION': add(np.float32(V[u] - O), 'VEC3', 5126, 34962, True), 'NORMAL': add(np.float32(N[u]), 'VEC3', 5126, 34962), 'TEXCOORD_0': add(np.float32(U[u]), 'VEC2', 5126, 34962), '_BAKE': add(at[u], 'VEC4', 5121, 34962, norm=True) }, 'indices': add(np.uint32(i.reshape(-1)), 'SCALAR', 5125, 34963) }] }); Jn['nodes'].append({ 'mesh': k, 'name': nm }); Jn['scenes'][0]['nodes'].append(k)
    B_ += b'\0' * (-len(B_) % 4); Jn['buffers'] = [{ 'byteLength': len(B_) }]; j = json.dumps(Jn).encode(); j += b' ' * (-len(j) % 4); open(f'{W}/{name}.glb', 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B_), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B_), 0x004E4942) + B_)
write('fall', np.ones(len(T), bool)); json.dump({ 'o': O.tolist(), 'lo': lo.tolist(), 's': s, 'n': list(n), 'mouths': info, 'plants': plants, 'h': base64.b64encode(np.uint8(np.clip(ov * 20, 0, 255)).tobytes()).decode() }, open(OUT_ + '/fall.json', 'w'), separators=(',', ':'))
if len(sys.argv) > 5:      # a quick picture to judge the shapes by
    m = bpy.data.materials.new('m'); m.use_nodes = True; o.data.materials.append(m); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.7, .8, 1, 1); l = bpy.data.lights.new('s', 'SUN'); l.energy = 2.5; q = bpy.data.objects.new('s', l); q.rotation_euler = (.7, .4, 1); S.collection.objects.link(q); c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); S.collection.objects.link(co); S.camera = co; c.lens = 28; S.cycles.samples = 16; S.render.resolution_x, S.render.resolution_y = 900, 560
    for nm, (k0, d0, h0), (k1, d1, h1) in (('m1', (IN - .5, 4.5, 2.2), (IN + .2, -3, 1.3)), ('m2', (OUT + .5, 4.5, 2.2), (OUT, -3, 1.3)), ('m3', (172, .5, 3), (182, 0, 1.5))):
        p = [np.r_[side(k, d)[0], 0] for k, d in ((k0, d0), (k1, d1))]; e = [np.array([q[0], float(land(q[0], q[1])) + h, q[1]]) - O for q, h in zip(p, (h0, h1))]; e = [Vector(Q(x[None])[0].tolist()) for x in e]; co.location = e[0]; co.rotation_euler = (e[1] - e[0]).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = W + '/' + nm + '.png'; bpy.ops.render.render(write_still=True)
