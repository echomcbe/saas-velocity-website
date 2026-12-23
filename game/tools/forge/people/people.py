"""People forge: the core that turns soft shapes, cloth and swept parts into one rigged, painted .glb. Built on forge.py.

A person is a list of parts. Every part is a mesh with bone weights and a painter; parts of one bucket share one picture and one
material (skin, cloth, hair, eyes, iris ...). Unlike the creature forge nothing here has to be left/right symmetrical.
Space: metres, y up, facing +z. Bones ending in R are on x > 0, exactly as in the creature rigs.
"""
import os, sys, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forge import *
from forge import _prim
import fast_simplification as fs
DRAFT = bool(os.environ.get('DRAFT'))
unit = lambda a: np.asarray(a, float) / (np.linalg.norm(a) + 1e-12)
unitn = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
lerp = lambda a, b, t: a + (b - a) * t

# ------------------------------------------------------------------ soft shapes, each may be mirrored or not
@njit(fastmath=True, inline='always')
def _p1(A, i, x, y, z):
    if A[i, 22] > .5: x = abs(x)
    if A[i, 0] > 2.5:  # rounded box
        X, Y, Z = x - A[i, 2], y - A[i, 3], z - A[i, 4]; r = A[i, 8]
        u = abs(A[i, 11] * X + A[i, 12] * Y + A[i, 13] * Z) - A[i, 5] + r; v = abs(A[i, 14] * X + A[i, 15] * Y + A[i, 16] * Z) - A[i, 6] + r; w = abs(A[i, 17] * X + A[i, 18] * Y + A[i, 19] * Z) - A[i, 7] + r
        return math.sqrt(max(u, 0.) ** 2 + max(v, 0.) ** 2 + max(w, 0.) ** 2) + min(max(u, v, w), 0.) - r
    return _prim(A, i, x, y, z)
@njit(parallel=True, fastmath=True, cache=True)
def _fld(A, P):
    o = np.empty(P.shape[0])
    for q in prange(P.shape[0]):
        d = 1e3
        for i in range(A.shape[0]):
            e = _p1(A, i, P[q, 0], P[q, 1], P[q, 2]); k = A[i, 20]
            if A[i, 21] > 0:
                if e > d + k: continue
                h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
            else:
                e = -e
                if e < d - k: continue
                h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
        o[q] = d
    return o
@njit(fastmath=True, cache=True)
def _fld1(A, P):
    o = np.empty(P.shape[0])
    for q in range(P.shape[0]):
        d = 1e3
        for i in range(A.shape[0]):
            e = _p1(A, i, P[q, 0], P[q, 1], P[q, 2]); k = A[i, 20]
            if A[i, 21] > 0:
                if e > d + k: continue
                h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
            else:
                e = -e
                if e < d - k: continue
                h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
        o[q] = d
    return o
@njit(parallel=True, fastmath=True, cache=True)
def _fldb(A, P, od, st):
    """The same as _fld, little block by little block: shapes that cannot reach a block are left out."""
    o = np.empty(P.shape[0]); m = A.shape[0]
    for b in prange(len(st) - 1):
        a, c = st[b], st[b + 1]; x = y = z = 0.
        for j in range(a, c): q = od[j]; x += P[q, 0]; y += P[q, 1]; z += P[q, 2]
        n = c - a; x /= n; y /= n; z /= n; r = 0.
        for j in range(a, c): q = od[j]; r = max(r, (P[q, 0] - x) ** 2 + (P[q, 1] - y) ** 2 + (P[q, 2] - z) ** 2)
        r = math.sqrt(r) * 2.8; es = np.empty(m); d = 1e3
        for i in range(m):
            e = _p1(A, i, x, y, z); es[i] = e
            if A[i, 21] > 0: d = min(d, e)
            else: d = max(d, -e)
        ix = np.empty(m, np.int64); l = 0
        for i in range(m):
            if A[i, 21] <= 0 or es[i] <= d + A[i, 20] * 1.5 + r + 1e-4: ix[l] = i; l += 1
        for j in range(a, c):
            q = od[j]; d = 1e3
            for u in range(l):
                i = ix[u]; e = _p1(A, i, P[q, 0], P[q, 1], P[q, 2]); k = A[i, 20]
                if A[i, 21] > 0:
                    if e > d + k: continue
                    h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
                else:
                    e = -e
                    if e < d - k: continue
                    h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
            o[q] = d
    return o
def blocks(P, s=.026):
    c = np.floor((P - P.min(0)) / s).astype(np.int64); n = c.max(0) + 1; k = (c[:, 0] * n[1] + c[:, 1]) * n[2] + c[:, 2]; o = np.argsort(k, kind='stable'); k = k[o]; return o, np.r_[0, np.nonzero(np.diff(k))[0] + 1, len(P)]
@njit(parallel=True, fastmath=True, cache=True)
def _grp(A, P, n):
    o = np.full((P.shape[0], n), 9.)
    for q in prange(P.shape[0]):
        for i in range(A.shape[0]):
            if A[i, 21] > 0: g = int(A[i, 1]); o[q, g] = min(o[q, g], _p1(A, i, P[q, 0], P[q, 1], P[q, 2]))
    return o

class Sdf:
    """Ordered soft shapes; each melts into what is there (k = melt width) or is carved away. mir repeats it on the other side. g = body group for the bones."""
    def __init__(s, k=.02, g='torso', mir=True): s.p, s.gn, s.k, s.g, s.mir = [], [], k, g, mir; s.a = None
    def _add(s, t, a, k, op, mir, g):
        g = g or s.g; s.a = None
        if g not in s.gn: s.gn.append(g)
        s.p.append([t, s.gn.index(g), *a, max(k if k is not None else s.k, 1e-5), op, 1. if (s.mir if mir is None else mir) else 0.]); return s
    def cap(s, a, c, ra, rb=None, k=None, g=None, mir=None, op=1): return s._add(0, [*a, *c, ra, ra if rb is None else rb, 0, *np.eye(3).ravel()], k, op, mir, g)
    def slab(s, a, c, ra, rb, n, flat=.5, k=None, g=None, mir=None, op=1, sharp=0): return s._add(2, [*a, *c, ra, rb, flat, *unit(n), sharp, 0, 0, 0, 0, 0], k, op, mir, g)
    def ell(s, c, r, k=None, R=None, g=None, mir=None, op=1): return s._add(1, [*c, *r, 0, 0, 0, *(np.eye(3) if R is None else R.T).ravel()], k, op, mir, g)
    def box(s, c, h, r, k=None, R=None, g=None, mir=None, op=1): return s._add(3, [*c, *h, r, 0, 0, *(np.eye(3) if R is None else R.T).ravel()], k, op, mir, g)
    def cut(s, c, r, k=.01, R=None, mir=None): return s.ell(c, r, k, R, None, mir, -1)
    def chain(s, pts, rad, k=None, g=None, mir=None, flat=None, n=(0, 0, 1)):
        for i in range(len(pts) - 1): s.cap(pts[i], pts[i + 1], rad[i], rad[i + 1], k, g, mir) if flat is None else s.slab(pts[i], pts[i + 1], rad[i], rad[i + 1], n, flat, k, g, mir)
        return s
    def fold(s, pts, r, k=.012, n=9, g=None, mir=None, op=1, taper=.25):
        """One sculpted wrinkle: a soft ridge (op=1) or groove (op=-1) that fades out at both ends."""
        C = catmull(pts, n); w = np.sin(np.linspace(.12, 1, n) * np.pi * .96) ** .8 * (1 - taper) + taper * .4
        for i in range(n - 1): s.cap(C[i], C[i + 1], r * w[i], r * w[i + 1], k, g, mir, op)
        return s
    def arr(s):
        if s.a is None: s.a = np.array(s.p, np.float64)
        return s.a
    def __call__(s, P):
        P = np.ascontiguousarray(P, np.float64); A = s.arr()
        if len(P) > 4000 and len(A) > 14: return _fldb(A, P, *blocks(P))
        return (_fld if len(P) > 6000 else _fld1)(A, P)
    def groups(s, P): return _grp(s.arr(), np.ascontiguousarray(P, np.float64), len(s.gn))
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
def grad(f, P, e=.0012): return unitn(np.stack([f(P + np.eye(3)[i] * e) - f(P - np.eye(3)[i] * e) for i in range(3)], 1))
def onto(f, p, off=0., it=8):
    """Slide points onto a surface, then raise them by off."""
    p = np.atleast_2d(np.asarray(p, float)).copy()
    for _ in range(it): p -= (f(p) * .9)[:, None] * grad(f, p)
    return p + grad(f, p) * np.reshape(off, (-1, 1))
def ray(f, o, d, far=.6, back=False):
    """Where a ray leaves the solid (starting inside), or with back=True where it first enters from outside."""
    o = np.asarray(o, float); d = unit(d); t = np.linspace(0, far, 900); q = f(o + d * t[:, None]); i = np.nonzero(q < 0)[0] if back else np.nonzero(q > 0)[0]; return o + d * t[i[0] if len(i) else -1]

def polygonise2(f, lo, hi, s):
    """Marching cubes that only looks closely where the surface is."""
    from skimage.measure import marching_cubes
    lo, hi = np.array(lo, float), np.array(hi, float); c = 4; n = np.ceil((hi - lo) / s / c).astype(int) + 1; ax = [lo[i] + np.arange(n[i]) * s * c for i in range(3)]; G = f(np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)).reshape(n)
    N = (n - 1) * c + 1; from scipy.ndimage import zoom, minimum_filter; g = np.empty(N, np.float32); w = np.arange(c) / c; T = G
    for a in range(3): T = np.moveaxis(T, a, 0); T = np.concatenate([np.concatenate([(T[:-1] * (1 - q) + T[1:] * q)[:, None] for q in w], 1).reshape(-1, *T.shape[1:]), T[-1:]], 0); T = np.moveaxis(T, 0, a)
    g[:] = T; m = np.abs(G) < c * s * 1.9; cell = np.zeros(n - 1, bool)
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1): cell |= m[i:n[0] - 1 + i, j:n[1] - 1 + j, k:n[2] - 1 + k]
    M = np.zeros(N, bool); M[:-1, :-1, :-1] = np.repeat(np.repeat(np.repeat(cell, c, 0), c, 1), c, 2); M[1:] |= M[:-1]; M[:, 1:] |= M[:, :-1]; M[:, :, 1:] |= M[:, :, :-1]; q = np.argwhere(M); g[M] = f(lo + q * s); polygonise2.last = Near(lo, s, g); v, t, _, _ = marching_cubes(g, 0.); return v * s + lo, t[:, ::-1]

def pieces(p):
    """Connected pieces of a part: welded index per vertex, piece per vertex, faces per piece."""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    _, u = np.unique(np.round(p['v'], 5), axis=0, return_inverse=True); u = u.ravel(); f = u[p['f']]; n = u.max() + 1; e = np.vstack([f[:, :2], f[:, 1:]]); _, l = connected_components(coo_matrix((np.ones(len(e)), e.T), (n, n)), False); return u, l[u], np.bincount(l[f[:, 0]], minlength=l.max() + 1)
def outward(p):
    """Turns pieces right side out: the game draws front faces only."""
    if not len(p['f']): return 0
    u, l, c = pieces(p); k = len(c); L = l[p['f'][:, 0]]; v = p['v']; ctr = np.stack([np.bincount(l, v[:, i], k) / np.maximum(np.bincount(l, minlength=k), 1) for i in range(3)], 1); q = v[p['f']] - ctr[L][:, None]; vol = np.bincount(L, np.einsum('ij,ij->i', np.cross(q[:, 0], q[:, 1]), q[:, 2]), k)
    f = u[p['f']]; e = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); _, inv, cnt = np.unique(e, axis=0, return_inverse=True, return_counts=True); op = np.bincount(np.tile(L, 3), cnt[inv.ravel()] == 1, k); bad = (vol < 0) & (op < .25 * c) & (c > 0)
    if bad.any(): t = bad[L]; p['f'] = np.where(t[:, None], p['f'][:, ::-1], p['f']); p['n'] = np.where(bad[l][:, None], -p['n'], p['n'])
    return int(bad.sum())
class Near:
    """A finished shape as a grid of distances: stands in for a costly function once a garment is cut. hull() leaves out sleeves and gloves, for belts, bags and straps."""
    def __init__(s, lo, h, g): s.lo, s.h, s.g, s.arm = lo, h, g, None
    def look(s, G, h, P):
        from scipy.ndimage import map_coordinates
        c = (P - s.lo) / h; q = np.clip(c, 0, np.array(G.shape) - 1.001); return map_coordinates(G, q.T, order=1, mode='nearest') + np.linalg.norm(c - q, axis=1) * h
    def __call__(s, P): return s.look(s.g, s.h, np.atleast_2d(P))
    def sleeves(s, f):
        """f(P): positive where a point belongs to the body rather than to an arm."""
        n = (np.array(s.g.shape) - 1) // 4 + 1; A = np.stack(np.meshgrid(*[np.arange(k) * s.h * 4 for k in n], indexing='ij'), -1).reshape(-1, 3) + s.lo; s.arm = f(A).reshape(n).astype(np.float32)
    def hull(s, P): P = np.atleast_2d(P); d = s(P); return d if s.arm is None else np.maximum(d, -s.look(s.arm, s.h * 4, P))
# ------------------------------------------------------------------ swept parts with their own clean mesh
def frame(C, up):
    T = unitn(np.gradient(C, axis=0)); up = np.broadcast_to(np.asarray(up, float), C.shape); A = unitn(np.cross(T, up)); return T, A, np.cross(A, T)
def sweep2(pts, prof, n=16, up=(0, 1, 0), w=1., h=1., closed=False, smooth_=True, twist=0., cap=True):
    """Push a cross section along a curve. prof: (m,2) outline (across, up), counter clockwise. w, h: number, list along the length or function of t. Returns v, f, along 0..1, around 0..1."""
    P = np.asarray(pts, float)
    if closed: Q = np.vstack([P[-2:], P, P[:3]]); C = catmull(Q, (len(Q) - 1) * 24 + 1); a = 2 * 24; b = a + len(P) * 24; C = C[a:b + 1]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; C = np.stack([np.interp(np.linspace(0, L[-1], n + 1), L, C[:, i]) for i in range(3)], 1); t = np.linspace(0, 1, n + 1); T = unitn(np.roll(C[:-1], -1, 0) - np.roll(C[:-1], 1, 0)); T = np.vstack([T, T[:1]])
    else: C = catmull(P, n) if smooth_ else P; n = len(C); t = np.linspace(0, 1, n); T = unitn(np.gradient(C, axis=0))
    U = np.asarray(up(t, C) if callable(up) else up, float); U = np.broadcast_to(U, C.shape); A = unitn(np.cross(T, U)); B = np.cross(A, T); an = np.asarray(twist(t) if callable(twist) else twist * t); A, B = A * np.cos(an)[:, None] + B * np.sin(an)[:, None], B * np.cos(an)[:, None] - A * np.sin(an)[:, None]
    ev = lambda z: np.asarray(z(t) if callable(z) else np.interp(t, np.linspace(0, 1, len(z)), z) if np.ndim(z) else np.full(len(t), z), float); W, H = ev(w), ev(h); p = np.asarray(prof, float); m = len(p); v = (C[:, None] + A[:, None] * (p[:, 0] * W[:, None])[..., None] + B[:, None] * (p[:, 1] * H[:, None])[..., None]).reshape(-1, 3); r = len(C); f = []
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([p, p[:1]]), axis=0), axis=1))]
    for i in range(r - 1):
        for j in range(m): k = (j + 1) % m; a, b, c, d = i * m + j, i * m + k, (i + 1) * m + j, (i + 1) * m + k; f += [[a, b, c], [b, d, c]]
    s = np.repeat(t, m); u = np.tile(L[:-1] / L[-1], r)
    if cap and not closed:
        for e, o in ((0, 1), (r - 1, 0)): c = len(v); v = np.vstack([v, C[e]]); s = np.r_[s, t[e]]; u = np.r_[u, 0.]; f += [[c, e * m + (j + 1) % m, e * m + j] if o else [c, e * m + j, e * m + (j + 1) % m] for j in range(m)]
    return v, np.array(f), s, u
def circle(m=10, r=1., a0=0.): a = np.arange(m) / m * 2 * np.pi + a0; return np.stack([np.cos(a), np.sin(a)], 1) * r
def flatp(w, t, r=.3): return np.array([(-w, -t), (w, -t), (w + 0, t * (1 - r * 0)), (w * (1 - r), t), (-w * (1 - r), t), (-w, t * (1 - r * 0))])[[0, 1, 2, 5]] if r == 0 else np.array([(-w, -t), (w, -t), (w, t * .4), (w * .86, t), (-w * .86, t), (-w, t * .4)])
def torus(c, axis, R, r, n=32, m=10, flat=1., x=None): y = unit(axis); x = unit(np.cross(y, x if x is not None else (V(0, 0, 1) if abs(y[2]) < .9 else V(1, 0, 0)))); z = np.cross(x, y); a = np.arange(n) / n * 2 * np.pi; P = np.asarray(c, float) + (x * np.cos(a)[:, None] + z * np.sin(a)[:, None]) * R; return sweep2(P, circle(m) * [r, r * flat], n, y, closed=True)
def lathe(c, axis, prof, n=24, x=None):
    """Turned form. prof: (radius, height) along the axis."""
    y = unit(axis); x = unit(np.cross(y, x if x is not None else (V(0, 0, 1) if abs(y[2]) < .9 else V(1, 0, 0)))); z = np.cross(x, y); p = np.asarray(prof, float); a = np.arange(n + 1) / n * 2 * np.pi; v = (np.asarray(c, float) + (x * np.cos(a)[:, None] + z * np.sin(a)[:, None])[None] * p[:, None, :1] + y * p[:, None, 1:]).reshape(-1, 3); f = []; m = n + 1
    for i in range(len(p) - 1):
        for j in range(n): a_, b, c_, d = i * m + j, i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1; f += [[a_, b, c_], [b, d, c_]]
    return v, np.array(f), np.repeat(np.linspace(0, 1, len(p)), m), np.tile(np.arange(m) / n, len(p))
def weld(v, f, eps=1e-6): _, i, j = np.unique(np.round(v / eps).astype(np.int64), axis=0, return_index=True, return_inverse=True); f = j.reshape(-1)[f]; k = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2]); return v[i], f[k], i
def seamless(v, f):
    """Normals that ignore the seam of a turned form."""
    _, j = np.unique(np.round(v / 1e-6).astype(np.int64), axis=0, return_inverse=True); j = j.reshape(-1); n = normals(v, f); w = np.zeros((j.max() + 1, 3)); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); [np.add.at(w, j[f[:, i]], c) for i in range(3)]; w = w[j]; l = np.linalg.norm(w, axis=1, keepdims=True); return np.where(l > 1e-14, w / np.maximum(l, 1e-14), n)

class Person:
    """Collects parts, then bakes and writes them. mats: bucket name -> dict(size, tint, rough, ...)."""
    def __init__(s, name, seed=None): s.name = name; s.parts, s.solids, s.bones, s.bi, s.pose = [], [], [], {}, {}; s.r = np.random.default_rng(sum(map(ord, name)) if seed is None else seed); s.t0 = time.time(); s.mats = {}; s.info = {}
    def say(s, *a): print(f'[{time.time() - s.t0:5.1f}s]', *a, flush=True)
    def bone(s, n, parent, at): s.bi[n] = len(s.bones); s.bones.append((n, parent, np.array(at, float))); return n
    def pair(s, n, parent, at):
        for q, c in ((-1, 'L'), (1, 'R')): s.bone(n + c, parent + c if parent + 'R' in s.bi else parent, V(*at) * V(q, 1, 1))
    def at(s, n): return s.bones[s.bi[n]][2]
    # -------------------------------------------------------- weights
    def one(s, n, b): return np.tile(np.eye(len(s.bones), dtype=np.float32)[s.bi[b]], (n, 1))
    def chainw(s, P, names, wid):
        """Weights along a chain of bones: each joint blends over its own width, measured along the bend direction."""
        J = [s.at(n) for n in names]; n = len(names); W = np.zeros((len(P), len(s.bones)), np.float32); rest = np.ones(len(P))
        for i in range(1, n): d = unit(unit(J[i] - J[i - 1]) + unit((J[i + 1] if i + 1 < n else 2 * J[i] - J[i - 1]) - J[i])); t = smooth(-wid[i], wid[i], (P - J[i]) @ d); W[:, s.bi[names[i - 1]]] += rest * (1 - t); rest = rest * t
        W[:, s.bi[names[-1]]] += rest; return W
    def weigh(s, P, G, gn, wd=.012):
        """G: distance of every point to each body group."""
        w = np.exp(-(G - G.min(1, keepdims=True)) / wd); w /= w.sum(1, keepdims=True); W = np.zeros((len(P), len(s.bones)), np.float32); X = P[:, 0]
        for i, g in enumerate(gn):
            q = w[:, i] > .002
            if q.any(): W[q] += w[q, i, None] * s.group(P[q], g)
        W[W < .015] = 0; return W / W.sum(1, keepdims=True)
    def group(s, P, g):
        n = len(P)
        if g in s.bi: return s.one(n, g)
        if g + 'R' in s.bi: r = (P[:, 0] > 0)[:, None]; return np.where(r, s.one(n, g + 'R'), s.one(n, g + 'L'))
        if g == 'torso': return s.chainw(P, ['hips', 'spine', 'chest', 'neck', 'head'], [0, .055, .075, .035, .025])
        if g == 'head': return s.one(n, 'head')
        side = lambda f, k=1e-4: (lambda t: f('R') * t[:, None] + f('L') * (1 - t)[:, None])(smooth(-k, k, P[:, 0]))
        if g == 'arm': return side(lambda c: s.chainw(P, ['chest', 'fa' + c, 'fb' + c, 'fc' + c], [0, .050, .042, .022]))
        if g == 'leg': return side(lambda c: s.chainw(P, ['hips', 'ba' + c, 'bb' + c, 'bc' + c], [0, .085, .055, .035]), .022)
        if g == 'skirt': a = s.group(P, 'leg'); h = s.one(n, 'hips'); t = smooth(.95, .72, P[:, 1])[:, None] * .88; return h * (1 - t) + a * t
        raise KeyError(g)
    # -------------------------------------------------------- parts
    def add(s, mat, v, f, w, paint, a=None, tex=1., node='body', n=None, uv=None):
        """a: extra numbers per point handed to the painter (n, 2). tex: picture detail compared with the rest."""
        v = np.asarray(v, float); f = np.asarray(f, np.int64); a = np.zeros((len(v), 2)) if a is None else np.asarray(a, float)
        w = s.one(len(v), w) if isinstance(w, str) else w; s.parts.append(dict(mat=mat, v=v, f=f, w=np.asarray(w, np.float32), n=seamless(v, f) if n is None else n, paint=paint, a=a, tex=tex, node=node, uv=uv)); return s.parts[-1]
    def both(s, mat, m, bone, paint, **k):
        """A swept part and its mirror image. bone: 'fb' style name without the side."""
        v, f, a, b = m; s.add(mat, v, f, bone + 'R' if isinstance(bone, str) and bone + 'R' in s.bi else bone, paint, np.c_[a, b], **k); s.add(mat, v * V(-1, 1, 1), f[:, ::-1], bone + 'L' if isinstance(bone, str) and bone + 'L' in s.bi else bone, paint, np.c_[a, b], **k)
    def swept(s, mat, m, w, paint, **k): v, f, a, b = m; return s.add(mat, v, f, w(v) if callable(w) else w, paint, np.c_[a, b], **k)
    def solid(s, mat, f, lo, hi, res, tris, w, paint, tex=1., node='body', ao=True, agg=2, keep=None, focus=None):
        """Mesh a soft shape. f: Sdf or any function(P). w: bone name, or function(P) -> weights, or None to use the groups of the Sdf. keep(P): drop triangles where it is negative (hidden under other clothes)."""
        res = res * (1.35 if DRAFT and focus is None else 1.); v, t = polygonise2(f, lo, hi, res); n0 = len(t)
        if keep is not None: k = keep(v[t].mean(1)) > 0; t = t[k]; u, j = np.unique(t, return_inverse=True); v, t = v[u], j.reshape(-1, 3)
        s.dense = dn_ = polygonise2.last
        if focus is None:
            for ag in (agg, 4, 6, 8):  # gentle first, firmer until the budget is met
                v, t = fs.simplify(v.astype(np.float32), t.astype(np.int32), target_count=min(tris, len(t) - 2), agg=ag); v = v.astype(float)
                if len(t) < tris * 1.12: break
        else:
            o_ = focus(v); u = o_
            for ag in (agg, 4, 6):
                u, t = fs.simplify(u.astype(np.float32), t.astype(np.int32), target_count=min(tris, len(t) - 2), agg=ag)
                if len(t) < tris * 1.12: break
            D, J = cKDTree(o_).query(u, k=4); wq = 1 / (D + 1e-5) ** 2; v = (v[J] * wq[..., None]).sum(1) / wq.sum(1)[:, None]  # enlarge what matters before simplifying, so it keeps more triangles
        v0 = v.copy(); fnm = lambda q: np.cross(q[t[:, 1]] - q[t[:, 0]], q[t[:, 2]] - q[t[:, 0]]); sg = np.sign((fnm(v) * grad(f, v)[t].mean(1)).sum())
        for _ in range(2): e_ = f(v); v = v - grad(f, v) * np.clip(e_, -.6 * res, .6 * res)[:, None]
        for i_ in range(14):  # undo any nudge that folded a triangle over; relax what is still folded
            bad = (unitn(fnm(v)) * grad(f, v)[t].mean(1)).sum(1) * sg < .05
            if not bad.any(): break
            if i_ == 13: s.say('folded', bad.sum())
            j_ = np.unique(t[bad])
            if i_ == 0: v[j_] = v0[j_]
            else: ac = np.zeros_like(v); cn = np.zeros(len(v)); [(np.add.at(ac, t[:, a_], v[t[:, b_]]), np.add.at(cn, t[:, a_], 1)) for a_, b_ in ((0, 1), (1, 2), (2, 0), (1, 0), (2, 1), (0, 2))]; v[j_] = lerp(v[j_], ac[j_] / cn[j_, None], .6)
        n = grad(f, v); fn = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
        if (fn * n[t].mean(1)).sum() < 0: t = t[:, ::-1]
        if w is None: sd = f if isinstance(f, Sdf) else f.sdf; w = s.weigh(v, sd.groups(v), sd.gn)
        elif callable(w): w = w(v)
        s.add(mat, v, t, w, paint, None, tex, node, n); ao and s.solids.append((dn_, np.array(lo) - .02, np.array(hi) + .02)); s.say(f'{mat}/{getattr(paint, "__name__", "")}: {n0} -> {len(t)}'); return s.parts[-1]
    # -------------------------------------------------------- baking
    def dist(s, P):
        o = np.full(len(P), .5)
        for f, lo, hi in s.solids:
            m = ((P > lo - .0) & (P < hi + .0)).all(1)
            if m.any(): o[m] = np.minimum(o[m], f(P[m]))
        return o
    def occl(s, P, N):
        o = np.zeros(len(P)); w = 0.
        for d, k in ((.006, .8), (.016, 1.), (.04, .9), (.09, .8), (.17, .5)): o += k * np.clip(s.dist(P + N * d) / d, 0, 1); w += k
        return o / w
    def bake(s, mat, parts, S, shade=(.55, .50, .62), relief=1., nmap=True):
        v = np.vstack([p['v'] for p in parts]); n = np.vstack([p['n'] for p in parts]); a = np.vstack([p['a'] for p in parts]); w = np.vstack([p['w'] for p in parts]); o = np.cumsum([0] + [len(p['v']) for p in parts]); f = np.vstack([p['f'] + o[i] for i, p in enumerate(parts)]); pid = np.concatenate([np.full(len(p['v']), i) for i, p in enumerate(parts)]); tx = np.concatenate([p['tex'](p['v']) if callable(p['tex']) else np.full(len(p['v']), p['tex']) for p in parts])
        nd = np.concatenate([np.full(len(p['f']), i) for i, p in enumerate(parts)]); cen = np.zeros_like(v)
        for i, p in enumerate(parts): m = pid == i; c = v[m].mean(0) + V(i * 9., 0, 0) * 0; cen[m] = c + (v[m] - c) * tx[m][:, None] + V((i % 40) * 6., (i // 40) * 6., 0)  # detail: enlarge a part before unwrapping; keep parts apart
        import xatlas
        at = xatlas.Atlas(); at.add_mesh(cen.astype(np.float32), f.astype(np.uint32), n.astype(np.float32)); co = xatlas.ChartOptions(); co.max_iterations = 1 if DRAFT else 2; co.normal_deviation_weight = 1.6; co.max_cost = 6. if not DRAFT else 4.; po = xatlas.PackOptions(); po.resolution = S; po.padding = 3; po.bruteForce = False; po.create_image = False; at.generate(co, po); mi, f, uv = at[0]; f = f.astype(np.int64)
        s.say(mat, 'atlas', at.width, at.height, 'fill', round(at.utilization, 2), 'charts', at.chart_count); uv = uv * V(at.width, at.height) / max(at.width, at.height); v, n, a, w, pid = v[mi], n[mi], a[mi], w[mi], pid[mi]
        At = np.concatenate([v, n, a, pid[:, None]], 1).astype(np.float32); O, MK = raster(uv, f, At, S)
        for b_ in ((1 / 3, 1 / 3, 1 / 3), (.8, .1, .1), (.1, .8, .1), (.1, .1, .8)):  # tiny triangles that no texel centre falls into still get their own texel
            c_ = sum(b_[i] * uv[f[:, i]] for i in range(3)) * S; x_, y_ = np.clip(c_.astype(int), 0, S - 1).T; e_ = MK[y_, x_] == 0; O[y_[e_], x_[e_]] = sum(b_[i] * At[f[e_, i]] for i in range(3)); MK[y_[e_], x_[e_]] = 1
        m = MK.astype(bool); P = O[m][:, :3].astype(float); N = unitn(O[m][:, 3:6].astype(float)); A = O[m][:, 6:8]; I = np.round(O[m][:, 8]).astype(int)
        rgb, hm, ro, em, me = np.zeros((len(P), 3)), np.zeros(len(P)), np.full(len(P), .75), np.zeros((len(P), 3)), np.zeros(len(P))
        for i, p in enumerate(parts):
            q = I == i
            if q.any(): z = p['paint'](P[q], N[q], A[q]); rgb[q] = z[0]; hm[q] = z[1]; ro[q] = z[2]; em[q] = z[3] if len(z) > 3 and z[3] is not None else 0; me[q] = z[4] if len(z) > 4 else 0
        # soft shadow where parts meet, looked up on every other point and spread
        yy, xx = np.nonzero(m); st = 3 if DRAFT else 2; pick = (yy % st == 0) & (xx % st == 0); ao = np.zeros((S, S)); wt = np.zeros((S, S)); av = s.occl(P[pick], N[pick]); ao[yy[pick], xx[pick]] = av; wt[yy[pick], xx[pick]] = 1; full = bleed(ao, wt); g = lambda q: gaussian_filter(q, st * .55); ao = (g(full * m) / np.maximum(g(m.astype(float)), 1e-3))[m]; H_ = np.zeros((S, S)); H_[m] = hm; bl = gaussian_filter(H_, S / 300.) / np.maximum(gaussian_filter(m.astype(float), S / 300.), .05); cv = np.clip((hm - bl[m]) * 170 * relief, -1, 1)
        ao = np.where(np.array([p.get('noao', False) for p in parts])[I], 1., ao); rgb = rgb * (1 + .25 * cv)[:, None]; sh = np.array([p.get('shade', shade) for p in parts])[I]; rgb = rgb * (1 - (1 - sh) * smooth(.98, .10, ao)[:, None])
        def img(q, lin=False): z = np.zeros((S, S, 3)); z[m] = q; z = bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        d = dict(color=img(rgb), orm=img(np.stack([smooth(-.1, .9, ao), ro.clip(.05, 1), me], 1), True))
        if nmap: d['normal'] = Image.fromarray(((bleed(height_normal(H_ * relief, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8))
        if em.max() > .02: d['emit'] = img(em)
        s.say(mat, 'painted'); node = np.array([p['node'] for p in parts])[pid]; return v, n, uv, f, w, node, d
    def census(s, n=14): L = sorted(((len(p['f']), p['mat'], p['node'], getattr(p['paint'], '__qualname__', '')) for p in s.parts), reverse=True); s.say('biggest', [(a, b, c) for a, b, c, d in L[:n]], 'rest', sum(a for a, *_ in L[n:]), 'in', len(L) - n)
    def build(s, only=None):
        """Bakes every bucket. Returns primitives: one per bucket and node."""
        out = []; nb = len(s.bones)
        for p in s.parts: p['w'] = p['w'] if p['w'].shape[1] == nb else np.pad(p['w'], ((0, 0), (0, nb - p['w'].shape[1])))  # bones added later
        for p in s.parts: outward(p)
        for mat in dict.fromkeys(p['mat'] for p in s.parts):
            ps = [p for p in s.parts if p['mat'] == mat]; M = dict(size=1024); M.update(s.mats.get(mat, {}))
            if 'pic' in M:  # parts that already carry picture coordinates
                for nd in dict.fromkeys(p['node'] for p in ps):
                    q = [p for p in ps if p['node'] == nd]; o = np.cumsum([0] + [len(p['v']) for p in q]); out.append(dict(mat=mat, node=nd, v=np.vstack([p['v'] for p in q]), n=np.vstack([p['n'] for p in q]), uv=np.vstack([p['uv'] for p in q]), f=np.vstack([p['f'] + o[i] for i, p in enumerate(q)]), w=np.vstack([p['w'] for p in q]), col=np.vstack([p.get('col') if p.get('col') is not None else np.ones((len(p['v']), 3)) for p in q]) if any(p.get('col') is not None for p in q) else None))
                M.update(M.pop('pic'))
            else:
                v, n, uv, f, w, node, d = s.bake(mat, ps, max(512, int(M['size'] * (.5 if DRAFT else 1))), **M.get('bake', {})); M.update(d); fn = node[f[:, 0]]
                for nd in dict.fromkeys(node): t = f[fn == nd]; u, j = np.unique(t, return_inverse=True); out.append(dict(mat=mat, node=nd, v=v[u], n=n[u], uv=uv[u], f=j.reshape(-1, 3), w=w[u]))
            s.mats[mat] = M
        s.prims = out; return out
    def write(s, path, nodes=None):
        """nodes: which nodes to keep (default all)."""
        P = [dict(p, v=p['v'] * SCALE) for p in s.prims if nodes is None or p['node'] in nodes]; write_people(path, [(n, q, np.asarray(b) * SCALE) for n, q, b in s.bones], P, s.mats); s.say('saved', os.path.basename(path), os.path.getsize(path) // 1024, 'KB', sum(len(p['f']) for p in P), 'tris', {f"{p['node']}:{p['mat']}": len(p['f']) for p in P})

SCALE = 1.75 / 1.695  # the game wears every body at 1.75 m and scales it to the person's height
def write_people(path, bones, prims, mats, quality=92):
    buf, views, acc, imgs, texs, ml, seen, mi = bytearray(), [], [], [], [], [], {}, {}
    def view(b, target=None):
        while len(buf) % 4: buf.append(0)
        views.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': len(b), **({'target': target} if target else {})}); buf.extend(b); return len(views) - 1
    def accessor(a, ct, ty, target=None, mm=False): acc.append({'bufferView': view(a.tobytes(), target), 'componentType': ct, 'count': len(a), 'type': ty, **({'min': a.min(0).tolist(), 'max': a.max(0).tolist()} if mm else {})}); return len(acc) - 1
    def tex(im):
        if id(im) not in seen: b = io.BytesIO(); im.save(b, 'WEBP', quality=quality, method=4); imgs.append({'bufferView': view(b.getvalue()), 'mimeType': 'image/webp'}); texs.append({'sampler': 0, 'extensions': {'EXT_texture_webp': {'source': len(imgs) - 1}}}); seen[id(im)] = len(texs) - 1
        return {'index': seen[id(im)]}
    for k in dict.fromkeys(p['mat'] for p in prims):
        p = mats[k]; m = {'name': k, 'doubleSided': bool(p.get('double')), 'pbrMetallicRoughness': {'baseColorFactor': [*[float(q) for q in p.get('tint', (1, 1, 1))], 1.], 'metallicFactor': float(p.get('metal', 0)), 'roughnessFactor': p.get('rough', 1)}}
        if 'color' in p: m['pbrMetallicRoughness']['baseColorTexture'] = tex(p['color'])
        if 'orm' in p: t = tex(p['orm']); m['pbrMetallicRoughness']['metallicRoughnessTexture'] = t; m['occlusionTexture'] = {**t, 'strength': .6}
        if 'normal' in p: m['normalTexture'] = tex(p['normal'])
        if 'emit' in p: m['emissiveTexture'] = tex(p['emit']); m['emissiveFactor'] = [1, 1, 1]
        if 'color' in p and p['color'].mode == 'RGBA': m['alphaMode'] = 'MASK'; m['alphaCutoff'] = .5
        mi[k] = len(ml); ml.append(m)
    meshes = {}
    for p in prims:
        o = np.argsort(-p['w'], 1)[:, :4]; w = np.take_along_axis(p['w'], o, 1); w = w / w.sum(1, keepdims=True); meshes.setdefault(p['node'], []).append({'attributes': {'POSITION': accessor(p['v'].astype(np.float32), 5126, 'VEC3', 34962, True), 'NORMAL': accessor(p['n'].astype(np.float32), 5126, 'VEC3', 34962), 'TEXCOORD_0': accessor(p['uv'].astype(np.float32), 5126, 'VEC2', 34962), 'JOINTS_0': accessor(np.where(w > 0, o, 0).astype(np.uint8), 5121, 'VEC4', 34962), 'WEIGHTS_0': accessor(w.astype(np.float32), 5126, 'VEC4', 34962), **({'COLOR_0': accessor(np.c_[p['col'], np.ones(len(p['col']))].astype(np.float32), 5126, 'VEC4', 34962)} if p.get('col') is not None else {})}, 'indices': accessor(p['f'].astype(np.uint32).ravel(), 5125, 'SCALAR', 34963), 'material': mi[p['mat']]})
    names = [b[0] for b in bones]; at = {b[0]: b[2] for b in bones}; nodes = [{'name': n, 'translation': (p - (at[q] if q else 0)).tolist()} for n, q, p in bones]
    for i, (n, q, p) in enumerate(bones):
        if q: nodes[names.index(q)].setdefault('children', []).append(i)
    ib = np.tile(np.eye(4, dtype=np.float32), (len(bones), 1, 1)); ib[:, 3, :3] = -np.array([b[2] for b in bones]); ibm = accessor(ib.reshape(len(bones), 16), 5126, 'MAT4'); top = [0]
    for i, k in enumerate(meshes): top.append(len(nodes)); nodes.append({'name': k, 'mesh': i, 'skin': 0})
    skins = [{'joints': list(range(len(bones))), 'inverseBindMatrices': ibm, 'skeleton': 0}]
    if len(bones) == 1:  # a thing, not a person: plain meshes without a skeleton
        for q in meshes.values(): [(p['attributes'].pop('JOINTS_0'), p['attributes'].pop('WEIGHTS_0')) for p in q]
        nodes = [{'name': k, 'mesh': i} for i, k in enumerate(meshes)]; top = list(range(len(nodes))); skins = None
    while len(buf) % 4: buf.append(0)
    g = {'asset': {'version': '2.0', 'generator': 'people forge'}, 'extensionsUsed': ['EXT_texture_webp'], 'extensionsRequired': ['EXT_texture_webp'], 'scene': 0, 'scenes': [{'nodes': top}], 'nodes': nodes, 'meshes': [{'name': k, 'primitives': q} for k, q in meshes.items()], **({'skins': skins} if skins else {}), 'materials': ml, 'textures': texs, 'images': imgs, 'samplers': [{'magFilter': 9729, 'minFilter': 9987}], 'accessors': acc, 'bufferViews': views, 'buffers': [{'byteLength': len(buf)}]}
    j = json.dumps(g).encode(); j += b' ' * (-len(j) % 4)
    with open(path, 'wb') as fh: fh.write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(buf)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(buf), 0x004E4942) + bytes(buf))
