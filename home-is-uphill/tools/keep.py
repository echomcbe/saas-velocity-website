# Lantern Keep: a ruined castle, built from a scanned castle wall (Poly Haven "castle_wall_slates", CC0) whose real relief is pushed into the shape,
# with cut stones set one by one round the arches, windows and pillars. Local metres, y up, the gate looks along +z.
# python keep.py scandir outdir [picture]
import sys, json, struct, math, numpy as np
from PIL import Image
from skimage.measure import marching_cubes
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
SD, OUT = sys.argv[1:3]; rng = np.random.default_rng(11); TILE = 2.5; VOX = .085
disp = np.asarray(Image.open(SD + '/disp.jpg').convert('L').resize((1024, 1024), Image.LANCZOS), np.float32) / 255; disp = (disp - disp.mean()) / disp.std() * .22
def tex(u, v):
    a = np.mod(u / TILE, 1) * 1024; b = np.mod(1 - v / TILE, 1) * 1024; return disp[b.astype(int) % 1024, a.astype(int) % 1024]
def hsh(*k):
    s = np.sin(sum(np.asarray(q, np.float64) * w for q, w in zip(k, (127.1, 311.7, 74.7, 19.19)))) * 43758.5453; return s - np.floor(s)
def noise(x, y, s=0):
    i, j = np.floor(x), np.floor(y); f, g = x - i, y - j; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g); h = lambda a, b: hsh(i + a, j + b, s); return (h(0, 0) * (1 - f) + h(1, 0) * f) * (1 - g) + (h(0, 1) * (1 - f) + h(1, 1) * f) * g
LO, HI = np.array([-16., -1.5, -16.5]), np.array([16.5, 14.2, 14.5]); N = np.ceil((HI - LO) / VOX).astype(int); D = np.full(N, 9., np.float32); own = np.zeros(N, np.int16)
ax = [LO[k] + np.arange(N[k]) * VOX for k in range(3)]; ELS = []
def box(lo, hi):
    a = np.clip(((np.array(lo) - LO) / VOX).astype(int), 0, N - 1); b = np.clip(((np.array(hi) - LO) / VOX).astype(int) + 1, 1, N); S = tuple(slice(a[k], b[k]) for k in range(3)); return S, np.meshgrid(ax[0][S[0]], ax[1][S[1]], ax[2][S[2]], indexing='ij', sparse=False)
def join(S, d, k):
    q = D[S]; m = d < q; q[m] = d[m]; own[S][m] = k
def arch(du, y, W, sill, spring, r=.95):   # signed distance-like: inside the opening is negative. A pointed arch.
    R = W * r; c = R - W / 2; up = np.maximum(np.hypot(np.abs(du) + c, np.maximum(y - spring, 0)) - R, sill - y); return up
WALLS = []
def wall(a, b, th, top, holes=(), rough=.10, bed=0):
    WALLS.append((a, b, th, top, [(h['u'] - h['w'] / 2, h['u'] + h['w'] / 2) for h in holes if h['sill'] < 0]))
    a, b = np.float32(a), np.float32(b); L = float(np.hypot(*(b - a))); t = (b - a) / L; k = len(ELS); n = np.array([-t[1], t[0]]); ELS.append(dict(kind='wall', a=a, t=t, n=n, L=L, th=th)); hmax = max(q[1] for q in top) + 1.2; m = th + .6
    S, (X, Y, Z) = box([min(a[0], b[0]) - m, -1.5, min(a[1], b[1]) - m], [max(a[0], b[0]) + m, hmax, max(a[1], b[1]) + m]); U = (X - a[0]) * t[0] + (Z - a[1]) * t[1]; W = (X - a[0]) * n[0] + (Z - a[1]) * n[1]
    T = np.interp(U, [q[0] for q in top], [q[1] for q in top]); sx = np.floor(U / .42 + hsh(np.floor(W / .4), k)); T = T + (hsh(sx, np.floor(W / .4), k) - .5) * .55 + (noise(U * .9, W * .5, k) - .5) * .8 - np.clip(np.abs(W) / th, 0, .5) * .25; T = np.floor(T / .14) * .14
    rel = np.where(np.abs(W) > th / 2 - .3, tex(U + np.where(W > 0, 0, 7.3), Y), tex(W * 1. + 3.1, Y)); d = np.maximum.reduce([np.abs(W) - th / 2 - np.clip(.7 - Y, 0, .7) * .18, -U, U - L]) - rel * rough; d = np.maximum(d, (Y - T) * .8 - tex(U, W * 1.3 + 1) * .12)
    for h in holes:
        w = h['w'] + h.get('splay', 0) * np.clip(W * h.get('side', 1) / th + .5, 0, 1); o = arch(U - h['u'], Y, w, h['sill'], h['spring'], h.get('r', .95)); d = np.maximum(d, -(o + .02) - rel * .02)
    join(S, d, k); return k
def tower(c, R, r, top, holes, floors):
    k = len(ELS); ELS.append(dict(kind='tower', c=np.float32(c), R=R)); S, (X, Y, Z) = box([c[0] - R - .8, -1.5, c[1] - R - .8], [c[0] + R + .8, 14.2, c[1] + R + .8]); x, z = X - c[0], Z - c[1]; q = np.hypot(x, z); th = np.arctan2(x, z); U = th * R; T = np.interp(th, [p[0] for p in top], [p[1] for p in top]); sx = np.floor(U / .45); T = np.floor((T + (hsh(sx, np.floor(q / .42), 5) - .5) * .5 + (noise(U * .8, q, 9) - .5) * .5) / .14) * .14; T = np.where(q < r - .3, 0, T)
    mid = (R + r) / 2; rel = tex(U, Y); d = np.maximum(np.where(q > mid, q - R - np.clip(1.5 - Y, 0, 1.5) * .2, r - q) - rel * .10, (Y - T) * .8 - tex(U, q) * .1)
    for h in holes:
        e = (np.mod(th - h['a'] + math.pi, 2 * math.pi) - math.pi) * q; o = np.where(np.abs(np.mod(th - h['a'] + math.pi, 2 * math.pi) - math.pi) < 1.2, arch(e, Y, h['w'] + h.get('splay', 0) * np.clip((R - q) / (R - r), 0, 1), h['sill'], h['spring'], h.get('r', .95)), 9); d = np.maximum(d, -(o + .02) - rel * .02)
    for y0, y1, hx, hz, hr in floors: f = np.maximum(np.maximum(q - r - .2, y0 - Y), Y - y1 + tex(x, z) * .05); f = np.maximum(f, hr - np.maximum(np.abs(x - hx), np.abs(z - hz))); d = np.minimum(d, f)
    join(S, d, k); return k
def heap(x0, z0, r, h, seed):
    k = len(ELS); ELS.append(dict(kind='heap')); S, (X, Y, Z) = box([x0 - r - .5, -.6, z0 - r - .5], [x0 + r + .5, h + .8, z0 + r + .5]); q = np.hypot(X - x0, Z - z0) / r; H = h * np.clip(1 - q ** 1.5, -.4, 1) * (.65 + .7 * noise(X * .9, Z * .9, seed)) + (noise(X * 2.6, Z * 2.6, seed + 3) - .5) * .34 + (hsh(np.floor(X / .34 + noise(Z, X, 1)), np.floor(Z / .3), seed) - .5) * .16; join(S, (Y - H) * .7 - tex(X, Z) * .10, k)
def chunk(c, half, rot, tilt, hole=None):      # a piece of wall that fell in one lump
    k = len(ELS); cr, sr, ct, st = math.cos(rot), math.sin(rot), math.cos(tilt), math.sin(tilt); m = max(half) + 1; S, (X, Y, Z) = box([c[0] - m, -.7, c[2] - m], [c[0] + m, c[1] + m, c[2] + m]); x, y, z = X - c[0], Y - c[1], Z - c[2]; u = x * cr - z * sr; w = x * sr + z * cr; v = y * ct - w * st; w = y * st + w * ct; ELS.append(dict(kind='chunk', c=c, cr=cr, sr=sr, ct=ct, st=st)); br = (noise(v * 1.4, w, 3) - .5) * 1.1 + (hsh(np.floor(v / .24), np.floor(w / .35), 7) - .5) * .3; bu = (noise(u * 1.3, w, 8) - .5) * .9 + (hsh(np.floor(u / .4), 3) - .5) * .25; d = np.maximum.reduce([np.abs(w) - half[2] - tex(u, v) * .1, np.abs(u) - half[0] + br, np.abs(v) - half[1] + bu])
    if hole: d = np.maximum(d, -arch(u - hole[0], v, hole[1], hole[2], hole[3]))
    join(S, d, k)

# ---- the plan
A, B, C, TW, DD, E = (-11, 10), (11, 10), (13, -4.6), (9, -8.5), (-2.5, -12.5), (-12.5, -5); DOOR = math.atan2(-.85, .53)
# where the light goes: in at the slit, to the first mirror, the second, the third, and the door
LIGHT = [(-7.4, 10), (-8.0, 3.1), (8.0, 4.8), (-3.5, -4.5), (TW[0] + math.sin(DOOR) * 3.5, TW[1] + math.cos(DOOR) * 3.5)]; PIC = [10.45, 8.3, 6.15, 4.0]
wall(A, (-3.1, 10), 1.35, [(0, 3.6), (2, 4.6), (4.5, 4.9), (7.9, 6)], [dict(u=3.6, w=.34, sill=1.6, spring=3, splay=.8, side=1)])
wall((3.1, 10), B, 1.35, [(0, 3.6), (2, 2.6), (4.2, 1.5), (6, 1.9), (7.9, 2.9)])
wall((-3.3, 10.1), (3.3, 10.1), 2.7, [(0, 7.9), (1.2, 8.3), (2.1, 7.4), (3.4, 6.1), (4.6, 5.4), (5.6, 4.7), (6.6, 3.7)], [dict(u=3.3, w=2.7, sill=-2, spring=2.35)])
wall(B, C, 1.3, [(0, 3.1), (2, 2.1), (4, .75), (7.6, .35), (10.4, .5), (12.4, 1.7), (14.8, 2.9)])
wall(C, TW, 1.3, [(0, 3), (2, 4.1), (5.6, 5.4)])
wall(TW, DD, 1.35, [(0, 8.6), (3.6, 8.2), (5.2, 7.6), (7.4, 7.9), (9.4, 6.3), (10.6, 6.6), (12.2, 5.4)], [dict(u=7.35, w=3.1, sill=1.35, spring=4.0, r=.9)])
wall(DD, E, 1.3, [(0, 5.4), (2.6, 4.9), (5, 4.4), (8, 4.7), (10.4, 5.3), (12.5, 5.6)])
wall(E, A, 1.3, [(0, 5.9), (2.6, 5.5), (5.4, 4.3), (8, 2.4), (11, 1.7), (13, 2.6), (15.1, 3.8)], [dict(u=2.35, w=.3, sill=2.55, spring=3.75, splay=.55, side=-1)])
wall((-4.6, -10.6), (-3.4, -8.1), .95, [(0, 4.6), (1.4, 3.2), (2.6, 1.5)])
for a, b in (((-7.9, -10.1), (-8.75, -11.55)), ((-11.1, -7.3), (-12.1, -8.6)), ((2.6, -12.1), (3.05, -13.7)), ((-13.0, 1.5), (-14.5, 1.3))): wall(a, b, 1.0, [(0, 3.7), (.7, 3.1), (1.7, 1.5)])
# the walls stop at the tower: clear its inside first
S, (X, Y, Z) = box([TW[0] - 3, -1.5, TW[1] - 3], [TW[0] + 3, 14, TW[1] + 3]); D[S] = np.maximum(D[S], np.minimum(2.95 - np.hypot(X - TW[0], Z - TW[1]), 9))
tower(TW, 3.9, 2.65, [(-3.1416, 11.3), (-2.4, 11.2), (-1.9, 11.35), (-1.2, 11.0), (-.6, 10.55), (0, 10.4), (.5, 10.6), (1.1, 11.2), (1.7, 11.9), (2.2, 12.3), (2.7, 11.6), (3.1416, 11.3)], [dict(a=DOOR, w=1.25, sill=-2, spring=1.55), dict(a=DOOR + 1.9, w=.28, sill=1.5, spring=2.5, splay=.5), dict(a=2.4, w=.32, sill=5.4, spring=6.6, splay=.5), dict(a=-.35, w=.32, sill=6.6, spring=7.8, splay=.5)], [(3.35, 3.65, .9, -1.5, .5), (9.95, 10.3, -1.1, 1.0, .42)])
chunk((.6, .75, 1.6), (1.75, 1.45, .62), -.68, -.36, (.5, 1.1, -3, -.1)); chunk((11.0, .5, 2.6), (1.3, .9, .6), 1.4, 1.25)
HEAPS = ((12.3, .6, 2.6, 1.15, 1), (10.4, -1.6, 1.7, .7, 2), (-1.1, 2.0, 1.2, .4, 3), (2.4, .3, 1.3, .5, 4), (8.4, 9.0, 2.0, .8, 5), (13.8, 4.2, 1.9, .7, 6), (-8.6, 8.6, 1.4, .5, 7), (-3.2, -7.4, 1.2, .5, 8), (-12.9, 6.4, 1.6, .5, 9))
for h in HEAPS: heap(*h)
print('sdf', D.shape); V, F, _, _ = marching_cubes(D, 0); V = V * VOX + LO; F = F[:, ::-1] if np.einsum('ij,ij->', np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), V[F].mean(1) - np.array([0, 5, 0])) < 0 else F; print('surface', len(V), len(F))
# drop crumbs that touch nothing
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
nc, lab = connected_components(coo_matrix((np.ones(len(F) * 2), (np.r_[F[:, 0], F[:, 1]], np.r_[F[:, 1], F[:, 2]])), shape=(len(V), len(V))), False); cnt = np.bincount(lab); keep = cnt[lab[F[:, 0]]] > 1500; F = F[keep]; F = F[(V[F][:, :, 1] > -1.3).any(1)]
Q = lambda a: np.asarray(a, np.float32)[:, [0, 2, 1]] * np.float32([1, -1, 1]); QI = lambda a: np.asarray(a)[:, [0, 2, 1]] * np.array([1, 1, -1.])
bpy.ops.wm.read_factory_settings(use_empty=True); S_ = bpy.context.scene
def thin(V, F, tris):
    u, i = np.unique(F, return_inverse=True); m = bpy.data.meshes.new('m'); m.from_pydata(Q(V[u]).tolist(), [], i.reshape(-1, 3).tolist()); m.update(); o = bpy.data.objects.new('m', m); S_.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = tris / len(F); d.use_collapse_triangulate = True; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', v); t = np.empty(len(e.polygons) * 3, np.int32); e.polygons.foreach_get('vertices', t); bpy.data.objects.remove(o); return QI(v.reshape(-1, 3)), t.reshape(-1, 3)
def smoothn(V, F):
    f = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); n = np.zeros_like(V)
    for k in range(3): np.add.at(n, F[:, k], f)
    return n / (np.linalg.norm(n, axis=1)[:, None] + 1e-9), f / (np.linalg.norm(f, axis=1)[:, None] + 1e-12)
def unwrap(V, F):      # each part gets the scan laid along its own wall; tops and broken ends get it from the side they face
    n, fn = smoothn(V, F); c = V[F].mean(1); ij = np.clip(((c - LO) / VOX).astype(int), 0, N - 1); o = own[ij[:, 0], ij[:, 1], ij[:, 2]]; ch = np.zeros(len(F), int); uv = np.zeros((len(F), 3, 2)); P = V[F]
    for k, e in enumerate(ELS):
        s = o == k
        if not s.any(): continue
        p, f = P[s], fn[s]; up = np.abs(f[:, 1]) > .74
        if e['kind'] == 'wall': U = (p[..., 0] - e['a'][0]) * e['t'][0] + (p[..., 2] - e['a'][1]) * e['t'][1]; W = (p[..., 0] - e['a'][0]) * e['n'][0] + (p[..., 2] - e['a'][1]) * e['n'][1]; fw = f[:, 0] * e['n'][0] + f[:, 2] * e['n'][1]; ft = f[:, 0] * e['t'][0] + f[:, 2] * e['t'][1]; end = np.abs(ft) > np.abs(fw) * 1.3; c0 = np.where(up, 0, np.where(end, 1 + (ft > 0), 3 + (fw > 0))); u = np.where(end[:, None], np.where(ft > 0, -1, 1)[:, None] * W + 3.1, np.where(fw > 0, 1, -1)[:, None] * U + np.where(fw > 0, 0, 7.3)[:, None]); v = p[..., 1]; u = np.where(up[:, None], U, u); v = np.where(up[:, None], W * 1.3 + 1, v)
        elif e['kind'] == 'tower': x, z = p[..., 0] - e['c'][0], p[..., 2] - e['c'][1]; a = np.arctan2(x, z); a = a + 2 * np.pi * ((a[:, :1] - a) > np.pi) - 2 * np.pi * ((a[:, :1] - a) < -np.pi); m = np.arctan2(x.mean(1), z.mean(1)); out = f[:, 0] * np.sin(m) + f[:, 2] * np.cos(m); tan = f[:, 0] * np.cos(m) - f[:, 2] * np.sin(m); end = np.abs(tan) > np.abs(out) * 1.3; c0 = np.where(up, 0, np.where(end, 1 + (tan > 0), 3 + (out > 0))); u = np.where(end[:, None], np.hypot(x, z), a * e['R'] * np.where(out > 0, 1, -1)[:, None]); v = p[..., 1]; u = np.where(up[:, None], x, u); v = np.where(up[:, None], z, v); c0 = c0 + 5 * (a[:, 0] > 2.6) * (~up)
        if e['kind'] == 'chunk':      # a fallen piece keeps its courses: measure in its own turned frame
            def own_(q, o): x, y, z = q[..., 0] - o[0], q[..., 1] - o[1], q[..., 2] - o[2]; w1 = x * e['sr'] + z * e['cr']; return np.stack([x * e['cr'] - z * e['sr'], y * e['ct'] - w1 * e['st'], y * e['st'] + w1 * e['ct']], -1)
            p, f = own_(p, e['c']), own_(f, (0, 0, 0))
        if e['kind'] in ('heap', 'chunk'): ax_ = np.abs(f).argmax(1); c0 = ax_; u = np.where(ax_ == 0, p[..., 2].T, p[..., 0].T).T; v = np.where(ax_ == 1, p[..., 2].T, p[..., 1].T).T
        uv[s] = np.stack([u, v], -1) / TILE; ch[s] = k * 16 + c0
    key = F.reshape(-1).astype(np.int64) * 4096 + np.repeat(ch, 3); q, first, inv = np.unique(key, return_index=True, return_inverse=True); return V[q // 4096], n[q // 4096], uv.reshape(-1, 2)[first], inv.reshape(-1, 3)
# ---- cut stones
bV, bN, bU, bF, bR = [], [], [], [], []; nb = 0
CUBE = [];
def _cube():
    g = [-1, -.999, .999, 1]; vs, idx = [], {}
    pts = [(i, j, k) for i in range(4) for j in range(4) for k in range(4) if (i in (0, 3)) + (j in (0, 3)) + (k in (0, 3)) == 1]
    for p in pts: idx[p] = len(vs); vs.append(p)
    fs = []
    for a in range(3):
        b, c = [q for q in range(3) if q != a]
        for s in (0, 3):
            def P(i, j): p = [0, 0, 0]; p[a] = s; p[b] = i; p[c] = j; return idx[tuple(p)]
            q = [P(1, 1), P(2, 1), P(2, 2), P(1, 2)]; fs += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
    for a in range(3):       # the rounded edges
        b, c = [q for q in range(3) if q != a]
        for s in (0, 3):
            for t in (0, 3):
                def P(i, on): p = [0, 0, 0]; p[a] = i; p[b] = s if on else (1 if s == 0 else 2); p[c] = (1 if t == 0 else 2) if on else t; return idx[tuple(p)]
                q = [P(1, 1), P(2, 1), P(2, 0), P(1, 0)]; fs += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
    for i in (0, 3):
        for j in (0, 3):
            for k in (0, 3): I, J, K = [1 if q == 0 else 2 for q in (i, j, k)]; fs.append([idx[(i, J, K)], idx[(I, j, K)], idx[(I, J, k)]])
    v = np.array(vs, float); f = np.array(fs); s = np.where(v == 0, -1, np.where(v == 3, 1, np.where(v == 1, -1, 1))); inner = (v == 1) | (v == 2); c = s * np.where(inner, .8, 1.); nn = np.cross(c[f[:, 1]] - c[f[:, 0]], c[f[:, 2]] - c[f[:, 0]]); fl = np.einsum('ij,ij->i', nn, c[f].mean(1)) < 0; f[fl] = f[fl][:, ::-1]; return s.astype(float), inner, f
CS, CI, CF = _cube()
def block(M, half, bev=.022, jit=.012, warp=None):      # M: 3x3 axes in columns and a middle point
    global nb; ax_, c = M; half = np.asarray(half, float); b = np.minimum(bev * (.7 + rng.random() * .7), half * .45); p = CS * (half - CI * b); cor = rng.normal(0, jit, (2, 2, 2, 3)); w = (CS + 1).astype(int) // 2; p = p + cor[w[:, 0], w[:, 1], w[:, 2]]
    if warp: p = warp(p)
    v = p @ np.asarray(ax_).T + np.asarray(c); n, _ = smoothn(v, CF); off = rng.random(2) * 7; uv = np.zeros((len(v), 2)); a = np.abs(CS * (1 - CI)).argmax(1); uv[:, 0] = np.where(a == 0, p[:, 2], p[:, 0]); uv[:, 1] = np.where(a == 1, p[:, 2], p[:, 1]); bV.append(v); bN.append(n); bU.append(uv / 1.3 + off); bF.append(CF + nb); bR.append(np.full(len(v), rng.random())); nb += len(v)
def frame(yaw, pitch=0, roll=0):
    cy, sy, cp, sp, cr, sr = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch), math.cos(roll), math.sin(roll); R = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]]); return R
def surround(p, yaw, W, sill, spring, r=.95, face=0, dep=.34, size=.3, n=9, jamb=True, miss=()):      # stones round an opening. p: its middle on the ground, yaw: which way it looks, face: how far out
    R = frame(yaw); at = lambda u, y, o: np.array([p[0], 0, p[1]]) + R @ np.array([u, y, face + o]); rad = W * r; c = rad - W / 2; top = math.acos(c / rad); k = 0
    for s in (-1, 1):
        if jamb:
            y = max(sill, -.3); j = 0
            while y < spring - .08: h = min(.26 + rng.random() * .16, spring - y); l = (.17, .27)[j % 2]; j += 1; block((R, at(s * (W / 2 + l - .03), y + h / 2, 0)), (l, h / 2 - .008, dep / 2 + rng.random() * .03)); y += h
        for i in range(n):
            a0, a1 = top * i / n, top * (i + 1) / n; a = (a0 + a1) / 2; k += 1
            if k in miss: continue
            m = rad + size / 2 - .02; u = s * (-c + m * math.cos(a)); y = spring + m * math.sin(a); rot = R @ frame(0, 0, s * a if s > 0 else -a); block((rot, at(u, y, 0)), (size / 2, m * (a1 - a0) / 2 - .007, dep / 2 + rng.random() * .025))
def along(a, b, u, w=0): a, b = np.array(a, float), np.array(b, float); t = (b - a) / np.hypot(*(b - a)); return a + t * u + np.array([-t[1], t[0]]) * w, math.atan2(-t[1], t[0])
surround((0, 10.1), 0, 2.7, 0, 2.35, face=1.36, dep=.42, size=.42, n=8); surround((0, 10.1), math.pi, 2.7, 0, 2.35, face=1.36, dep=.4, size=.4, n=8)
dx, dz = math.sin(DOOR), math.cos(DOOR); surround((TW[0], TW[1]), DOOR, 1.25, 0, 1.55, face=3.86, dep=.36, size=.3, n=6)
p, y = along(TW, DD, 7.35); surround(p, y, 3.1, 1.35, 4.0, r=.9, face=.66, dep=.3, size=.28, n=9, miss=(4,)); surround(p, y + math.pi, 3.1, 1.35, 4.0, r=.9, face=.66, dep=.3, size=.28, n=9, miss=(12, 13)); R = frame(y)
for i in range(6): block((R, np.array([p[0], 1.27, p[1]]) + R @ np.array([-1.35 + i * .54, 0, 0])), (.265, .085, .86))      # the sill
for u, h in ((-.52, 2.4), (.52, 1.25)):      # what is left of the bars of the window
    yy = 1.36
    while yy < 1.36 + h: q = min(.42, 1.36 + h - yy); block((R, np.array([p[0], yy + q / 2, p[1]]) + R @ np.array([u, 0, .05])), (.075, q / 2 - .004, .13), .03, .006); yy += .42
for i in range(5): a = i / 5 * 1.0; block((R @ frame(0, 0, a), np.array([p[0], 3.95, p[1]]) + R @ np.array([-1.55 + .52 + .52 * (1 - math.cos(a)) - .52 + .5 * (1 - math.cos(a)), .55 * math.sin(a), .05])), (.07, .1, .12), .03, .004) if False else None
PICS = []
for u in PIC:
    p, y = along(DD, E, u, .66); y += math.pi; y = y if math.sin(y) * .6 + math.cos(y) * .8 > 0 else y + math.pi; q = np.array(along(DD, E, u)[0]); o = np.array([math.sin(y), math.cos(y)]); p = q + o * .74; R = frame(y); PICS.append([round(float(v), 3) for v in (*p, y)]); at = lambda a, b, c=0: np.array([p[0], 0, p[1]]) + R @ np.array([a, b, c])
    block((R, at(0, 1.02, .02)), (1.02, .13, .22)); block((R, at(0, 2.52, .0)), (.98, .12, .18))
    for g in (-1, 1):
        for j in range(3): block((R, at(g * .89, 1.15 + .21 + j * .42, -.02)), (.13, .204, .16))
    block((R, at(0, 1.77, -.16)), (.84, .66, .12), .01, .004)
p, y = along(E, A, 2.35); surround(p, y + math.pi, .85, 2.5, 3.75, face=.64, dep=.24, size=.2, n=4); surround(p, y, .3, 2.55, 3.75, face=.62, dep=.22, size=.2, n=3)
p, y = along(A, (-3.1, 10), 3.6); surround(p, y, .34, 1.6, 3, face=.66, dep=.24, size=.2, n=3)
def quoin(x, z, yaw, h, w=.36):      # big stones up a corner, long and short by turns
    y = -.3; i = 0; R = frame(yaw)
    while y < h: q = .3 + rng.random() * .14; l = (w, w * .6)[i % 2]; s = (w * .6, w)[i % 2]; block((R, np.array([x, y + q / 2, z]) + R @ np.array([-l + .07, 0, -s + .07])), (l, q / 2 - .008, s)); y += q; i += 1
for x, h in ((-3.3, 7.4), (3.3, 3.3)):
    for zz, ya in ((11.45, 0), (8.75, math.pi)): quoin(x, zz, {(1, 0): 0, (-1, 0): -math.pi / 2, (1, 1): math.pi / 2, (-1, 1): math.pi}[(1 if x > 0 else -1, 0 if ya == 0 else 1)], h)
def pillar(x, z, h, r=.42, cap=False):
    y = -.2; n = 14; k = 0; block((frame(.2), (x, .06, z)), (r * 1.45, .13, r * 1.45), .04)
    while y < h: q = min(.42 + rng.random() * .1, h - y + .05); a0 = rng.random(); lean = rng.normal(0, .012, 2); ring(x + lean[0], z + lean[1], y, q, r * (1.0 if k else 1.12), n, a0); y += q; k += 1
    if cap: ring(x, z, y, .1, r * 1.1, n, .2); ring(x, z, y + .1, .2, r * 1.22, n, .5, 1.28); block((frame(.2), (x, y + .37, z)), (r * 1.42, .08, r * 1.42), .03)
def ring(x, z, y, h, r, n, a0, flare=1.):
    global nb; hh = [0, .03, h - .03, h]; rr = [r * .95, r, r * flare, r * flare * .95]; v = [(x + math.sin(a0 + i / n * 2 * math.pi) * rr[j] * (1 + rng.normal(0, .008)), y + hh[j], z + math.cos(a0 + i / n * 2 * math.pi) * rr[j]) for j in range(4) for i in range(n)]; v += [(x, y, z), (x, y + h + rng.normal(0, .015), z)]; v = np.array(v); f = []
    for j in range(3):
        for i in range(n): a, b, c, d = j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i; f += [[a, b, c], [a, c, d]]
    for i in range(n): f += [[4 * n, (i + 1) % n, i], [4 * n + 1, 3 * n + i, 3 * n + (i + 1) % n]]
    f = np.array(f); nn, _ = smoothn(v, f); th = np.array([a0 + i / n * 2 * math.pi for j in range(4) for i in range(n)] + [0, 0]); uv = np.c_[np.abs(((th * r) % (2 * math.pi * r)) - math.pi * r), v[:, 1]]; uv[-n - 2:-2] += (0, .1); bV.append(v); bN.append(nn); bU.append(uv / 1.3 + rng.random(2) * 5); bF.append(f + nb); bR.append(np.full(len(v), rng.random())); nb += len(v)
PILLARS = [(4.65, .2, 3.2), (-.9, -7.7, 2.1), (-4.6, 7.0, .75), (4.9, 7.6, .5)]
for i, q in enumerate(PILLARS): pillar(*q, cap=not i)
for x, z in LIGHT[1:4]:      # the round stones under the mirrors
    ring(x, z, -.2, .42, .78, 20, .1); ring(x, z, .22, .34, .56, 20, .3)
def drum(x, z, yaw, r=.42, l=.5): global nb; n0 = len(bV); ring(0, 0, -l / 2, l, r, 14, 0); v = bV[-1]; v = v[:, [0, 2, 1]] * [1, -1, 1]; R = frame(yaw); bV[-1] = v @ R.T + [x, r - .06, z]; bN[-1] = (bN[-1][:, [0, 2, 1]] * [1, -1, 1]) @ R.T
for q in ((1.4, -8.6, .5), (.5, -9.3, .9), (-5.6, 7.9, 1.9), (6.2, 8.2, 2.6)): drum(*q)
# rings of stone round the tower, and the stones that carried its walk
for y0, n, dep, h in ((5.0, 44, .15, .16), (9.55, 44, .2, .18)):
    for i in range(n):
        a = i / n * 2 * math.pi
        if rng.random() < .06: continue
        block((frame(a), np.array([TW[0] + math.sin(a) * 3.92, y0, TW[1] + math.cos(a) * 3.92])), (3.95 * math.pi / n - .008, h / 2, dep), .03)
for i in range(22): a = i / 22 * 2 * math.pi; block((frame(a), np.array([TW[0] + math.sin(a) * 4.0, 9.28, TW[1] + math.cos(a) * 4.0])), (.13, .17, .2), .04) if rng.random() > .1 else None
# the floor: big flat stones, some gone
gx = np.arange(-10.5, 11.6, .98)
for i, x in enumerate(gx):
    for j, z in enumerate(np.arange(-9.5, 9.4, .86)):
        X, Z = x + (j % 2) * .47 + rng.normal(0, .04), z + rng.normal(0, .03); gone = noise(np.float64(X * .34), np.float64(Z * .34), 21)
        if gone > .55 - .12 * (abs(X) < 2 and Z > -1) * -1 or np.hypot(X - TW[0], Z - TW[1]) < 4.3: continue
        ins = all(((q[1][0] - q[0][0]) * (Z - q[0][1]) - (q[1][1] - q[0][1]) * (X - q[0][0])) / math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) < -1.15 for q in ((A, B), (B, C), (C, TW), (TW, DD), (DD, E), (E, A)))
        if ins: block((frame(rng.normal(0, .03), rng.normal(0, .018), rng.normal(0, .018)), (X, -.055 + rng.random() * .035, Z)), (.47, .1, .41), .03, .018)
for i in range(4): block((frame(0), (0 + rng.normal(0, .05), -.05, 9.1 + i * .72)), (1.25, .1, .34), .03, .02)      # the threshold
for x in np.arange(-2.6, 2.7, .84):      # the floor of the round room
    for j, z in enumerate(np.arange(-2.4, 2.5, .74)):
        X, Z = x + (j % 2) * .4 + rng.normal(0, .02), z
        if np.hypot(X, Z) < 2.72: block((frame(rng.normal(0, .02), rng.normal(0, .009), rng.normal(0, .009)), (TW[0] + X, -.05 + rng.random() * .016, TW[1] + Z)), (.412, .1, .362), .025, .012)
for i in range(3): q = 2.95 + i * .56; block((frame(DOOR), (TW[0] + math.sin(DOOR) * q, -.052 + rng.random() * .012, TW[1] + math.cos(DOOR) * q)), (.62, .1, .27), .03, .014)
FLOOR = nb
for c, r, m in (((12.3, .6), 3.2, 80), ((10.4, -1.6), 2.2, 40), ((.8, 1.4), 2.6, 60), ((8.4, 9), 2.4, 45), ((13.8, 4.2), 2.8, 45), ((-8.6, 8.6), 1.8, 25), ((-3.2, -7.2), 1.8, 22), ((-13.4, 6.4), 2.4, 28), ((1, 13.2), 3.4, 26), ((-6, -9), 3, 14), ((1, -2), 8, 26)):      # stones that lie about
    for i in range(m):
        a, q = rng.random() * 6.28, r * math.sqrt(rng.random()); x, z = c[0] + math.sin(a) * q, c[1] + math.cos(a) * q; s = .07 + rng.random() ** 2.2 * .22
        if np.hypot(x - TW[0], z - TW[1]) < 4.4: continue
        hz = np.array(D[min(int((x - LO[0]) / VOX), N[0] - 1), :, min(int((z - LO[2]) / VOX), N[2] - 1)]); y = LO[1] + np.nonzero(hz < 0)[0].max() * VOX if (hz < 0).any() else 0
        if y > 1.9 or min(np.hypot(x - q[0], z - q[1]) for q in LIGHT[1:4]) < 1.6: continue
        block((frame(rng.random() * 6, rng.normal(0, .3), rng.normal(0, .3)), (x, max(y, 0) + s * .28, z)), (s * (1.1 + rng.random() * .7), s * (.45 + rng.random() * .35), s * (.7 + rng.random() * .4)), .03, .03)
bV, bN, bU, bF, bR = map(np.concatenate, (bV, bN, bU, bF, bR)); print('cut stones', len(bV), len(bF))
# ---- shade where stones meet, worked out with rays
def shade(V, Nn, full, rays=36, far=3.2):
    tree = BVHTree.FromPolygons(full[0].tolist(), full[1].tolist()); g = rng.normal(size=(rays, 3)); g /= np.linalg.norm(g, axis=1)[:, None]; o = np.zeros(len(V), np.float32)
    for i in range(len(V)):
        n = Nn[i]; d = g + n; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-6; p = Vector((V[i] + n * .03).tolist()); s = 0.
        for q in d:
            if p.y + q[1] * .3 < -.02 and p.y > 0: s += 1; continue
            h = tree.ray_cast(p, Vector(q.tolist()), far)[3]
            if h is not None: s += 1 - (h / far) ** .7
        o[i] = 1 - s / rays
    return o
def write(name, parts):
    B_ = b''; J = {'asset': {'version': '2.0'}, 'buffers': [], 'bufferViews': [], 'accessors': [], 'meshes': [], 'nodes': [], 'scenes': [{'nodes': []}], 'scene': 0}
    def add(a, ty, ct, tg, mm=False, norm=False):
        nonlocal B_; B_ += b'\0' * (-len(B_) % 4); J['bufferViews'].append({'buffer': 0, 'byteOffset': len(B_), 'byteLength': a.nbytes, 'target': tg}); B_ += a.tobytes(); d = {'bufferView': len(J['bufferViews']) - 1, 'componentType': ct, 'count': len(a), 'type': ty}
        if mm: d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        if norm: d['normalized'] = True
        J['accessors'].append(d); return len(J['accessors']) - 1
    for k, (nm, v, n, u, b, f) in enumerate(parts): J['meshes'].append({'primitives': [{'attributes': {'POSITION': add(np.float32(v), 'VEC3', 5126, 34962, True), 'NORMAL': add(np.float32(n), 'VEC3', 5126, 34962), 'TEXCOORD_0': add(np.float32(u), 'VEC2', 5126, 34962), '_BAKE': add(np.uint8(np.clip(b, 0, 1) * 255), 'VEC4', 5121, 34962, norm=True)}, 'indices': add(np.uint32(np.asarray(f).reshape(-1, 1)), 'SCALAR', 5125, 34963)}]}); J['nodes'].append({'mesh': k, 'name': nm}); J['scenes'][0]['nodes'].append(k)
    B_ += b'\0' * (-len(B_) % 4); J['buffers'] = [{'byteLength': len(B_)}]; j = json.dumps(J).encode(); j += b' ' * (-len(j) % 4); open(f'{OUT}/{name}.glb', 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B_), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B_), 0x004E4942) + B_)
ivy = None
for name, tris in (('keep', 96000), ('keeplow', 21000)):
    v, f = thin(V, F, tris); vv, vn, vu, vf = unwrap(v, f); full = (np.r_[Q(v), Q(bV)], np.r_[f, bF + len(v)]) if False else (np.r_[v, bV], np.r_[f, bF + len(v)])
    a = shade(vv, vn, full); b = shade(bV, bN, full, 24); r1 = noise(vv[:, 0] * .5 + vv[:, 1] * .3, vv[:, 2] * .5 + vv[:, 1] * .4, 2)
    st = np.stack([a, np.exp(-np.clip(vv[:, 1], 0, 9) / 1.2), r1, np.zeros(len(vv))], 1); sb = np.stack([b, np.exp(-np.clip(bV[:, 1], 0, 9) / 1.2), bR, np.ones(len(bV))], 1); write(name, [('wall', vv, vn, vu, st, vf), ('cut', bV, bN, bU, sb, bF)]); print(name, len(vv), len(vf), 'shade', a.mean(), b.mean(), flush=True)
    if ivy is None: ivy = (v, f, a)
# ---- where the ivy holds on
v, f, _ = ivy; n, fn = smoothn(v, f); ar = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) / 2; ce = v[f].mean(1); GROW = [((-12.6, -4.6), 4.2, 6.2), ((-6.4, -9.6), 4.6, 5.2), ((-3.3, 9.6), 3.3, 8.4), ((11.8, -11.6), 3.6, 9.5), ((6.4, -11.4), 2.6, 5.2), ((-10.8, 9.8), 2.8, 4.4), ((3.6, 10.6), 1.7, 3.4), ((4.65, .75), .9, 3.4), ((12.8, 7.6), 2.2, 2.8), ((9.6, -4.4), 1.5, 4.2)]
def thick(p): return np.max([np.clip(1.15 - np.hypot(p[:, 0] - x, p[:, 2] - z) / R - np.clip(p[:, 1] / H, 0, 2) ** 2 * .7 + (noise(p[:, 0] * .8 + p[:, 1] * .7, p[:, 2] * .8 + p[:, 1] * .5, 31) - .5) * 1.3, 0, 1) for (x, z), R, H in GROW], 0)
openp = np.ones(len(ce))
for q in PICS: openp *= 1 - (np.hypot(ce[:, 0] - q[0], ce[:, 2] - q[1]) < 1.25) * (ce[:, 1] < 2.75)
for q, d in ((LIGHT[0], 1.0), (LIGHT[4], 1.9)): openp *= np.hypot(ce[:, 0] - q[0], ce[:, 2] - q[1]) > d
openp *= ~((np.hypot(ce[:, 0] - TW[0], ce[:, 2] - TW[1]) < 3.4) & (ce[:, 1] < 10.2)) * (np.hypot(ce[:, 0] - TW[0] - math.sin(DOOR) * 3.4, ce[:, 2] - TW[1] - math.cos(DOOR) * 3.4) > .95)
w = ar * thick(ce) * (ce[:, 1] > .1) * (fn[:, 1] > -.6) * openp; pick = rng.choice(len(f), 2300, p=w / w.sum()); bc = rng.dirichlet((1, 1, 1), len(pick)); P = np.einsum('ij,ijk->ik', bc, v[f[pick]]); Nn = np.einsum('ij,ijk->ik', bc, n[f[pick]]); Nn /= np.linalg.norm(Nn, axis=1)[:, None]; th = thick(P)
CELL = .15; gx, gz = np.meshgrid(np.arange(LO[0], HI[0], CELL), np.arange(LO[2], HI[2], CELL), indexing='ij'); ii = np.clip(((gx - LO[0]) / VOX).astype(int), 0, N[0] - 1); kk = np.clip(((gz - LO[2]) / VOX).astype(int), 0, N[2] - 1); sol = np.zeros(gx.shape, bool)
for yy in (1.2, 1.3, 1.4): sol |= D[ii, int((yy - LO[1]) / VOX), kk] < 0
for x, z, h in PILLARS: sol |= (np.hypot(gx - x, gz - z) < .46) & (h > 1.2)
def ray(a, b):
    a, b = np.array(a), np.array(b); n = int(np.hypot(*(b - a)) / .05); w = 9
    for k in range(n): p = a + (b - a) * k / n; d = np.hypot(gx - p[0], gz - p[1])[sol].min(); w = min(w, d) if .8 < k * .05 < np.hypot(*(b - a)) - .8 else w
    return round(float(w), 2)
print('room round the light', [ray(LIGHT[i], LIGHT[i + 1]) for i in range(4)])
SOL = []      # boxes along the walls: x, z, yaw, length, thickness, top
for a, b, tk, top, skip in WALLS:
    L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, round(L / 1.9)); skip = [*skip, *([(0, 3.4)] if a == TW else []), *([(L - 3.4, L)] if b == TW else [])]; cut = sorted({0, L, *[L * i / n for i in range(1, n)], *[q for s in skip for q in s]}); 
    for u0, u1 in zip(cut[:-1], cut[1:]):
        m = (u0 + u1) / 2
        if u1 - u0 < .05 or any(s[0] - .01 <= m <= s[1] + .01 for s in skip): continue
        p, y = along(a, b, m); SOL.append([round(float(v), 2) for v in (*p, y, u1 - u0, tk, np.interp(m, [q[0] for q in top], [q[1] for q in top]))])
import base64; json.dump({'light': LIGHT, 'door': DOOR, 'tower': [*TW, 3.9, 2.65], 'pics': PICS, 'walls': SOL, 'pillars': PILLARS, 'heaps': [list(q[:4]) for q in HEAPS], 'cell': CELL, 'lo': [LO[0], LO[2]], 'n': list(sol.shape), 'stop': base64.b64encode(np.packbits(sol.reshape(-1)).tobytes()).decode(), 'ivy': [[round(float(q), 2) for q in (*p, *m, t)] for p, m, t in zip(P, Nn, th)]}, open(OUT + '/keep.json', 'w'), separators=(',', ':')); print('ivy', len(P))
if len(sys.argv) > 3:      # quick pictures to judge the shape by
    o_ = []
    for nm, vv, uu, ff, fl in (('w', *(lambda q: (q[0], q[2], q[3]))(unwrap(v, f)), 'diff.jpg'), ('c', bV, bU, bF, None)):
        m = bpy.data.meshes.new(nm); m.from_pydata(Q(vv).tolist(), [], np.asarray(ff).tolist()); m.update(); l = m.uv_layers.new(); l.data.foreach_set('uv', np.float32(uu[np.asarray(ff).reshape(-1)]).reshape(-1)); m.polygons.foreach_set('use_smooth', np.ones(len(ff), bool)); o = bpy.data.objects.new(nm, m); S_.collection.objects.link(o); M = bpy.data.materials.new(nm); M.use_nodes = True; bs = M.node_tree.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = .95
        if fl: t = M.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(SD + '/' + fl); M.node_tree.links.new(t.outputs[0], bs.inputs['Base Color'])
        else: bs.inputs['Base Color'].default_value = (.33, .31, .27, 1)
        o.data.materials.append(M)
    bpy.ops.mesh.primitive_plane_add(size=90); g = bpy.context.object; M = bpy.data.materials.new('g'); M.use_nodes = True; M.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.09, .14, .04, 1); g.data.materials.append(M)
    w = bpy.data.worlds.new('w'); S_.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.6, .75, 1, 1); l = bpy.data.lights.new('s', 'SUN'); l.energy = 4; l.angle = .01; q = bpy.data.objects.new('s', l); q.rotation_euler = (.9, .1, -.9); S_.collection.objects.link(q); c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); S_.collection.objects.link(co); S_.camera = co; c.lens = 24; S_.render.engine = 'CYCLES'; S_.cycles.samples = 12; S_.cycles.use_denoising = False; S_.render.resolution_x, S_.render.resolution_y = 960, 600; S_.view_settings.view_transform = 'Standard'; S_.render.threads_mode = 'FIXED'; S_.render.threads = 2
    for nm, e, t in (('k1', (-14, 3.5, 30), (0, 4, 0)), ('k2', (0, 1.7, 8), (4, 2.6, -8)), ('k3', (6, 1.7, 5), (-8, 2.2, -8)), ('k4', (-26, 14, -18), (0, 2, 0))): a, b = Vector(Q(np.array([e]))[0].tolist()), Vector(Q(np.array([t]))[0].tolist()); co.location = a; co.rotation_euler = (b - a).to_track_quat('-Z', 'Y').to_euler(); S_.render.filepath = sys.argv[3] + '/' + nm + '.png'; bpy.ops.render.render(write_still=True)
