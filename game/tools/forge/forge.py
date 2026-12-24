import os
"""Creature forge: sculpts anatomy from code and bakes film-style texture maps. Free tools only.

sculpt (signed-distance muscles) -> mesh -> simplify -> unwrap -> bake scales, wrinkles, colour -> rigged .glb
Space: metres, y up, facing +z, left/right symmetrical about x = 0.
"""
import io, json, math, struct
import numpy as np
from numba import njit, prange
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt, gaussian_filter
from PIL import Image

V = lambda *a: np.array(a, float)
def rot(rx=0, ry=0, rz=0):
    a, b, c = np.radians([rx, ry, rz]); X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Z @ Y @ X

class Body:
    """Ordered list of soft muscles. Each blends into what is already there, or carves it away."""
    def __init__(self): self.p, self.bones, self.names = [], [], {}
    def bone(self, n, parent, at): self.names[n] = len(self.bones); self.bones.append((n, parent, np.array(at, float))); return n
    def cap(self, b, a, c, ra, rb=None, k=.05): self.p.append((0, b, *a, *c, ra, ra if rb is None else rb, 0, *np.eye(3).ravel(), k, 1))
    def slab(self, b, a, c, ra, rb, n, flat=.45, k=.004, op=1, sharp=0): self.p.append((2, b, *a, *c, ra, rb, flat, *n, sharp, 0, 0, 0, 0, 0, k, op))
    def ell(self, b, c, r, k=.05, R=None, op=1): self.p.append((1, b, *c, *r, 0, 0, 0, *(np.eye(3) if R is None else R.T).ravel(), k, op))
    def cut(self, b, c, r, k=.01, R=None): self.ell(b, c, r, k, R, -1)
    def chain(self, b, pts, rad, k=.05):
        for i in range(len(pts) - 1): self.cap(b[i] if isinstance(b, (list, tuple)) else b, pts[i], pts[i + 1], rad[i], rad[i + 1], k)
    def arrays(self):
        A = np.array([[q[0], self._bi(q[1], q[2]), *q[2:]] for q in self.p], np.float64); return A
    def _bi(self, b, x): return self.names.get(b, self.names.get(b + 'R', 0))

@njit(fastmath=True, inline='always')
def _prim(A, i, x, y, z):
    if A[i, 0] < .5:
        ax, ay, az = x - A[i, 2], y - A[i, 3], z - A[i, 4]; bx, by, bz = A[i, 5] - A[i, 2], A[i, 6] - A[i, 3], A[i, 7] - A[i, 4]
        t = (ax * bx + ay * by + az * bz) / (bx * bx + by * by + bz * bz + 1e-12); t = min(1., max(0., t))
        return math.sqrt((ax - bx * t) ** 2 + (ay - by * t) ** 2 + (az - bz * t) ** 2) - (A[i, 8] + (A[i, 9] - A[i, 8]) * t)
    if A[i, 0] > 1.5:
        ax, ay, az = x - A[i, 2], y - A[i, 3], z - A[i, 4]; bx, by, bz = A[i, 5] - A[i, 2], A[i, 6] - A[i, 3], A[i, 7] - A[i, 4]
        t = (ax * bx + ay * by + az * bz) / (bx * bx + by * by + bz * bz + 1e-12); t = min(1., max(0., t)); ax -= bx * t; ay -= by * t; az -= bz * t
        n = ax * A[i, 11] + ay * A[i, 12] + az * A[i, 13]; q = max(ax * ax + ay * ay + az * az - n * n, 0.); g = 1. / A[i, 10]
        if A[i, 14] > .5:  # sharp edges, like a blade of fur or a feather
            a, b = math.sqrt(q), abs(n) * g; l = (a * math.sqrt(a) + b * math.sqrt(b)) ** .6666667 + 1e-9; r = A[i, 8] + (A[i, 9] - A[i, 8]) * t
            return (l - r) / math.sqrt(a / l + b / l * g * g + 1e-6) if l > r * .2 else -r * A[i, 10] * .8
        l = math.sqrt(q + n * n * g * g) + 1e-9; r = A[i, 8] + (A[i, 9] - A[i, 8]) * t
        return (l - r) * l / (math.sqrt(q + n * n * g ** 4) + 1e-9) if l > r * .2 else -r * A[i, 10] * .8
    X, Y, Z = x - A[i, 2], y - A[i, 3], z - A[i, 4]
    u = A[i, 11] * X + A[i, 12] * Y + A[i, 13] * Z; v = A[i, 14] * X + A[i, 15] * Y + A[i, 16] * Z; w = A[i, 17] * X + A[i, 18] * Y + A[i, 19] * Z
    a, b, c = A[i, 5], A[i, 6], A[i, 7]; k0 = math.sqrt((u / a) ** 2 + (v / b) ** 2 + (w / c) ** 2); k1 = math.sqrt((u / a / a) ** 2 + (v / b / b) ** 2 + (w / c / c) ** 2)
    return -min(a, b, c) if k1 < 1e-9 else k0 * (k0 - 1) / k1

@njit(fastmath=True)
def _field(A, x, y, z):
    d = 1e9; x = abs(x)
    for i in range(A.shape[0]):
        e = _prim(A, i, x, y, z); k = A[i, 20]
        if A[i, 21] > 0:
            if e > d + k: continue
            h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
        else:
            e = -e
            if e < d - k: continue
            h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
    return d

@njit(fastmath=True, inline='always')
def _near(A, x, y, z, rho, out):
    """Which muscles can matter anywhere within rho of a point, in their original order."""
    n = A.shape[0]; best = 1e9; d = np.empty(n)
    for i in range(n):
        d[i] = _prim(A, i, x, y, z)
        if A[i, 21] > 0 and d[i] < best: best = d[i]
    m = 0
    for i in range(n):
        if (d[i] < best + 2.6 * rho + A[i, 20]) if A[i, 21] > 0 else (d[i] < 2.6 * rho - best + A[i, 20] + .06): out[m] = i; m += 1
    return m, best
@njit(fastmath=True, inline='always')
def _fieldn(A, L, m, x, y, z):
    d = 1e9; x = abs(x)
    for q in range(m):
        i = L[q]; e = _prim(A, i, x, y, z); k = A[i, 20]
        if A[i, 21] > 0:
            if e > d + k: continue
            h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
        else:
            e = -e
            if e < d - k: continue
            h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
    return d
@njit(parallel=True, fastmath=True, cache=True)
def _field_all(A, P):
    o = np.empty(P.shape[0], np.float32)
    for i in prange(P.shape[0]): o[i] = _field(A, P[i, 0], P[i, 1], P[i, 2])
    return o
@njit(parallel=True, fastmath=True, cache=True)
def _field_cells(A, P, od, st):
    o = np.empty(P.shape[0], np.float32)
    for c in prange(len(st) - 1):
        lo0 = lo1 = lo2 = 1e9; hi0 = hi1 = hi2 = -1e9; L = np.empty(A.shape[0], np.int64)
        for q in range(st[c], st[c + 1]):
            p = P[od[q]]; x = abs(p[0]); lo0 = min(lo0, x); hi0 = max(hi0, x); lo1 = min(lo1, p[1]); hi1 = max(hi1, p[1]); lo2 = min(lo2, p[2]); hi2 = max(hi2, p[2])
        m, _ = _near(A, (lo0 + hi0) / 2, (lo1 + hi1) / 2, (lo2 + hi2) / 2, .5 * math.sqrt((hi0 - lo0) ** 2 + (hi1 - lo1) ** 2 + (hi2 - lo2) ** 2) + 1e-4, L)
        for q in range(st[c], st[c + 1]): i = od[q]; o[i] = _fieldn(A, L, m, P[i, 0], P[i, 1], P[i, 2])
    return o
def field(A, P, cell=.045):
    """Distance to the sculpture. Points are handled in small neighbourhoods, so hundreds of locks of fur stay fast."""
    P = np.ascontiguousarray(P, np.float64)
    if len(P) < 3000 or len(A) < 40: return _field_all(A, P)
    c = np.floor(np.c_[np.abs(P[:, 0]), P[:, 1:]] / cell).astype(np.int64) + 1000; k = (c[:, 0] * 4096 + c[:, 1]) * 4096 + c[:, 2]; od = np.argsort(k, kind='stable'); ks = k[od]; st = np.r_[0, np.nonzero(np.diff(ks))[0] + 1, len(ks)]; return _field_cells(A, P, od, st)

@njit(parallel=True, fastmath=True, cache=True)
def grid(A, lo, n, s):
    G = np.full((n[0], n[1], n[2]), 1., np.float32); B = 8; rho = B * s * .5 * 1.7321
    for bi in prange((n[0] + B - 1) // B):
        L = np.empty(A.shape[0], np.int64)
        for bj in range((n[1] + B - 1) // B):
            for bk in range((n[2] + B - 1) // B):
                x, y, z = lo[0] + (bi * B + 3.5) * s, lo[1] + (bj * B + 3.5) * s, lo[2] + (bk * B + 3.5) * s; m, _ = _near(A, abs(x), y, z, rho, L); d = _fieldn(A, L, m, x, y, z); far = abs(d) > B * s * 1.35
                for i in range(bi * B, min(n[0], bi * B + B)):
                    for j in range(bj * B, min(n[1], bj * B + B)):
                        for k in range(bk * B, min(n[2], bk * B + B)):
                            G[i, j, k] = d if far else _fieldn(A, L, m, lo[0] + i * s, lo[1] + j * s, lo[2] + k * s)
    return G

def grads(A, P, e=.0015):
    """Directions of the skin. Every shape is asked: in the fast cells of field() the value jumps between neighbours where a giant's wide blends meet, and single directions pointed anywhere (specks of belly colour on the shoulder)."""
    P = np.ascontiguousarray(P, np.float64); g = np.stack([_field_all(A, P + np.eye(3)[i] * e) - _field_all(A, P - np.eye(3)[i] * e) for i in range(3)], 1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-12)

def polygonise(A, lo, hi, s):
    from skimage.measure import marching_cubes
    lo = np.array(lo, float); lo[0] = -s * 2; n = np.ceil((np.array(hi) - lo) / s).astype(np.int64) + 2
    G = grid(A, lo, n, s); G = np.concatenate([G[:4:-1], G], 0) if False else G
    half = G[2:]; full = np.concatenate([half[:0:-1], half], 0); v, f, _, _ = marching_cubes(full, 0.)
    v = v * s; v[:, 0] -= (half.shape[0] - 1) * s; v[:, 1] += lo[1]; v[:, 2] += lo[2]; return v, f[:, ::-1]

@njit(parallel=True, fastmath=True, cache=True)
def _skin(A, P, nb, side):
    """Bone weights from how close each point is to the muscles owned by each bone."""
    W = np.zeros((P.shape[0], nb), np.float32)
    for q in prange(P.shape[0]):
        m = np.full(nb, 1e3); lk = 1e3
        for i in range(A.shape[0]):
            if A[i, 21] < 0: continue
            b = int(A[i, 1]); r = side[b, 0 if P[q, 0] < 0 else 1]; e = _prim(A, i, abs(P[q, 0]), P[q, 1], P[q, 2]); m[r] = min(m[r], e)
            if A[i, 0] > 1.5 and A[i, 14] > .5: lk = min(lk, e)
        mm = m.min(); t = 0.; wd = .005 if lk <= mm + .002 else .022  # fur stays with its own bone instead of stretching with the leg below it
        for b in range(nb): w = math.exp(-(m[b] - mm) / wd) if m[b] < 1e2 else 0.; W[q, b] = w; t += w
        for b in range(nb): W[q, b] /= t
    return W
JOINT = [.022, ()]  # how wide the skin passes from one bone to the next (metres), and the bones that keep a sharp border (head, jaw). kit.finish sets it to fit the size of the triangles
def skin(A, P, nb, side):
    W = _skin(A, P, nb, side); w, hd = JOINT
    if w <= .0221: return W
    m = np.clip((.30 - W[:, list(hd)].sum(1)) / .25, 0, 1); m = (m * m * (3 - 2 * m))[:, None]; U = W.astype(float) ** (.022 / w); U /= U.sum(1, keepdims=True); np.put_along_axis(U, np.argsort(-U, axis=1)[:, 4:], 0., 1); U /= U.sum(1, keepdims=True); return (W * (1 - m) + U * m).astype(np.float32)

# ---- Hard parts: horns, claws, teeth, spines and wing fingers as swept tubes ----
def catmull(P, n):
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for t in np.linspace(0, len(P) - 1 - 1e-9, n):
        i = int(t); u = t - i; a, b, c, d = Q[i:i + 4]; o.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(o)
def sweep(pts, rad, n=14, seg=9, flat=1., ridge=0., rn=9, up=(0, 1, 0), power=1.):
    C = catmull(pts, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); up = np.array(up, float); t = np.linspace(0, 1, n)
    r = np.interp(t ** power, np.linspace(0, 1, len(rad)), rad) if len(rad) > 2 else rad[0] + (rad[-1] - rad[0]) * t ** power
    r = r * (1 + ridge * np.sin(t * rn * 6.283)); A = np.cross(T, up); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(A, T); a = np.arange(seg) / seg * 6.283
    v = C[:, None] + (A[:, None] * np.cos(a)[None, :, None] * flat + B[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]; v = v.reshape(-1, 3); f = []
    for i in range(n - 1):
        for j in range(seg): k = (j + 1) % seg; p, q, m, o = i * seg + j, i * seg + k, (i + 1) * seg + j, (i + 1) * seg + k; f += [[p, m, q], [q, m, o]]
    c = len(v); v = np.vstack([v, C[-1]]); f += [[(n - 1) * seg + j, c, (n - 1) * seg + (j + 1) % seg] for j in range(seg)]
    return v, np.array(f), np.concatenate([np.repeat(t, seg), [1.]])

class Mesh:
    def __init__(self): self.v, self.f, self.m, self.s, self.w, self.n = [], [], [], [], [], 0
    def add(self, v, f, mat, s=None, w=None): self.v.append(v); self.f.append(np.asarray(f) + self.n); self.m.append(np.full(len(v), mat)); self.s.append(np.zeros(len(v)) if s is None else s); self.w.append(w); self.n += len(v)
    def mirror(self, v, f, mat, s, wR, wL): self.add(v, f, mat, s, wR); q = v.copy(); q[:, 0] *= -1; self.add(q, np.asarray(f)[:, ::-1], mat, s, wL)
    def done(self): return np.vstack(self.v), np.vstack(self.f), np.concatenate(self.m), np.concatenate(self.s), np.vstack(self.w)

def normals(v, f):
    n = np.zeros_like(v); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); [np.add.at(n, f[:, i], c) for i in range(3)]; l = np.linalg.norm(n, axis=1); ca = np.linalg.norm(c, axis=1); bad = l <= 1e-6 * sum(np.bincount(f[:, i], ca, len(v)) for i in range(3)); n = n / (l[:, None] + 1e-12)
    return _mend(n, f, c, ca, bad) if bad.any() else n

def _mend(n, f, c, ca, bad):
    """Thin blades, leaves and fur: where front and back share a point their directions cancel out, and a normal of length zero is a division by zero in the game (black and white blocks). Such a point takes the direction of its neighbours, else of its own largest face, else straight up."""
    g = f[bad[f].any(1)]
    for _ in range(3):
        s = np.zeros_like(n); [np.add.at(s, g[m, i], n[g[m, j]]) for i in range(3) for j in range(3) if i != j for m in [bad[g[:, i]] & ~bad[g[:, j]]]]; k = np.linalg.norm(s, axis=1); ok = bad & (k > .1); n[ok] = s[ok] / k[ok][:, None]; bad = bad & ~ok
        if not ok.any() or not bad.any(): break
    if bad.any(): n[bad] = (0, 1, 0); o = np.argsort(ca); o = o[(ca[o] > 0) & bad[f[o]].any(1)]; [n.__setitem__(f[o, i][bad[f[o, i]]], (c[o] / ca[o][:, None])[bad[f[o, i]]]) for i in range(3)]
    return n

def quick_unwrap(v, f, size):
    """Draft only: every pair of triangles gets its own little square of the picture. Instant, no seams to look for."""
    F = len(f); k = int(np.ceil(np.sqrt((F + 1) // 2))); c = np.arange(F) // 2; o = np.stack([c % k, c // k], 1).astype(np.float64); px = 1. / (size / k); a, b = 1.1 * px, 1 - 1.1 * px; g = 1.3 * px
    lo = np.array([[a, a], [b - g, a], [a, b - g]]); hi = np.array([[b, b], [a + g, b], [b, a + g]]); uv = (o[:, None] + np.where((np.arange(F) % 2 == 0)[:, None, None], lo, hi)) / k; print('quick atlas', k); return np.asarray(f).reshape(-1), np.arange(F * 3).reshape(-1, 3), uv.reshape(-1, 2)

def unwrap(v, f, n, size):
    if os.environ.get('DRAFT'): return quick_unwrap(v, f, size)
    import xatlas
    at = xatlas.Atlas(); at.add_mesh(v.astype(np.float32), f.astype(np.uint32), n.astype(np.float32)); co = xatlas.ChartOptions(); co.max_iterations = 1; co.normal_deviation_weight = 1.2; co.max_cost = 9.
    po = xatlas.PackOptions(); po.resolution = size; po.padding = 3; po.bruteForce = False; po.create_image = False; at.generate(co, po); m, i, uv = at[0]; print('atlases', at.atlas_count, 'uv max', uv.max(0), 'charts', at.chart_count, 'atlas', at.width, at.height, 'fill', round(at.utilization, 2)); return m, i, uv

@njit(parallel=True, cache=True)
def _centres(uv, f, attr, S):
    K = attr.shape[1]; O = np.zeros((S, S, K), np.float32); M = np.zeros((S, S), np.uint8)
    for t in prange(f.shape[0]):
        a, b, c = f[t]; x0, y0 = uv[a, 0] * S - .5, uv[a, 1] * S - .5; x1, y1 = uv[b, 0] * S - .5, uv[b, 1] * S - .5; x2, y2 = uv[c, 0] * S - .5, uv[c, 1] * S - .5
        D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(D) < 1e-12: continue
        for j in range(max(0, int(min(y0, y1, y2)) - 1), min(S - 1, int(max(y0, y1, y2)) + 2) + 1):
            for i in range(max(0, int(min(x0, x1, x2)) - 1), min(S - 1, int(max(x0, x1, x2)) + 2) + 1):
                u = ((i - x0) * (y2 - y0) - (x2 - x0) * (j - y0)) / D; w = ((x1 - x0) * (j - y0) - (i - x0) * (y1 - y0)) / D; e = -.02
                if u >= e and w >= e and u + w <= 1 - e:
                    M[j, i] = 1
                    for k in range(K): O[j, i, k] = attr[a, k] * (1 - u - w) + attr[b, k] * u + attr[c, k] * w
    return O, M
@njit(cache=True)
def _thinfaces(uv, f, attr, S, O, M):
    """Second pass: a face thinner than a texel holds no texel centre and stayed empty, so it was filled with the colour of any neighbour in the picture (bright splinters on feathers, hairs, threads). Here every face gets the free texels it touches; texels painted by the first pass are never changed."""
    for t in range(f.shape[0]):
        a, b, c = f[t]; x0, y0 = uv[a, 0] * S - .5, uv[a, 1] * S - .5; x1, y1 = uv[b, 0] * S - .5, uv[b, 1] * S - .5; x2, y2 = uv[c, 0] * S - .5, uv[c, 1] * S - .5
        for j in range(max(0, int(min(y0, y1, y2)) - 1), min(S - 1, int(max(y0, y1, y2)) + 2) + 1):
            for i in range(max(0, int(min(x0, x1, x2)) - 1), min(S - 1, int(max(x0, x1, x2)) + 2) + 1):
                if M[j, i]: continue
                bd, bu, bw = 9., 0., 0.  # nearest point on the three edges
                for k in range(3):
                    px, py, qx, qy = (x0, y0, x1, y1) if k == 0 else (x0, y0, x2, y2) if k == 1 else (x1, y1, x2, y2); ex, ey = qx - px, qy - py; h = min(1., max(0., ((i - px) * ex + (j - py) * ey) / (ex * ex + ey * ey + 1e-12))); d = np.hypot(px + ex * h - i, py + ey * h - j)
                    if d < bd: bd = d; bu, bw = (h, 0.) if k == 0 else (0., h) if k == 1 else (1. - h, h)
                if bd < .80:
                    M[j, i] = 1
                    for k in range(attr.shape[1]): O[j, i, k] = attr[a, k] * (1 - bu - bw) + attr[b, k] * bu + attr[c, k] * bw
def raster(uv, f, attr, S):
    """Paints every face into the picture. Finals also get the pass for thin faces; THIN=0 in front of the command switches it off."""
    O, M = _centres(uv, f, attr, S)
    if not os.environ.get('DRAFT') and os.environ.get('THIN') != '0': _thinfaces(uv, f, attr, S, O, M)
    return O, M

# ---- Procedural detail fields ----
@njit(fastmath=True)
def _h(i, j, k): n = (i * 374761393 + j * 668265263 + k * 2147483647) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffff) / 65535.
@njit(parallel=True, fastmath=True, cache=True)
def noise3(P, f, octv=4, gain=.5):
    o = np.empty(P.shape[0], np.float32)
    for q in prange(P.shape[0]):
        s, a, t, F = 0., 1., 0., f
        for _ in range(octv):
            x, y, z = P[q, 0] * F + 31.7, P[q, 1] * F + 17.3, P[q, 2] * F + 71.1; i, j, k = math.floor(x), math.floor(y), math.floor(z); u, v, w = x - i, y - j, z - k; i, j, k = int(i), int(j), int(k); u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); w = w * w * (3 - 2 * w)
            e = (_h(i, j, k) * (1 - u) + _h(i + 1, j, k) * u) * (1 - v) + (_h(i, j + 1, k) * (1 - u) + _h(i + 1, j + 1, k) * u) * v; g = (_h(i, j, k + 1) * (1 - u) + _h(i + 1, j, k + 1) * u) * (1 - v) + (_h(i, j + 1, k + 1) * (1 - u) + _h(i + 1, j + 1, k + 1) * u) * v
            s += a * (e * (1 - w) + g * w); t += a; a *= gain; F *= 2.03
        o[q] = s / t
    return o

def scatter(v, f, size_fn, seed=1, tries=9):
    """Seed points spread evenly over the surface, closer together where size_fn is small."""
    r = np.random.default_rng(seed); a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; cen = (a + b + c) / 3; sz = size_fn(cen); d = ar / (sz ** 2 * .72)
    N = int(d.sum() * tries * .55); t = r.choice(len(f), N, p=d / d.sum()); u, w = r.random(N), r.random(N); m = u + w > 1; u[m], w[m] = 1 - u[m], 1 - w[m]; P = a[t] + (b[t] - a[t]) * u[:, None] + (c[t] - a[t]) * w[:, None]; S = size_fn(P)
    order = r.permutation(N); return _thin(P[order], S[order], float(S.max()))
def _thin(P, S, big):
    keep = _thin_nb(P, S, big); return P[keep], S[keep]
@njit(cache=True)
def _thin_nb(P, S, big):
    lo = np.array([P[:, i].min() for i in range(3)]); n = np.array([int((P[:, i].max() - lo[i]) / big) + 3 for i in range(3)]); head = np.full(n[0] * n[1] * n[2], -1); nxt = np.full(P.shape[0], -1); keep = np.zeros(P.shape[0], np.bool_)
    for i in range(P.shape[0]):
        a, b, c = int((P[i, 0] - lo[0]) / big) + 1, int((P[i, 1] - lo[1]) / big) + 1, int((P[i, 2] - lo[2]) / big) + 1; ok = True
        for x in range(a - 1, a + 2):
            for y in range(b - 1, b + 2):
                for z in range(c - 1, min(n[2], c + 2)):
                    if x >= n[0] or y >= n[1]: continue
                    j = head[(x * n[1] + y) * n[2] + z]
                    while ok and j >= 0:
                        if (P[i, 0] - P[j, 0]) ** 2 + (P[i, 1] - P[j, 1]) ** 2 + (P[i, 2] - P[j, 2]) ** 2 < (.42 * (S[i] + S[j])) ** 2: ok = False
                        j = nxt[j]
        if ok: k = (a * n[1] + b) * n[2] + c; nxt[i] = head[k]; head[k] = i; keep[i] = True
    return np.nonzero(keep)[0]

def shingles(P, N, seeds, ssz, flow, long=1.35, k=9, keel=.18, tap=.35):
    """Overlapping scales. Every seed owns a tilted rounded plate; the highest plate at a point wins."""
    tree = cKDTree(seeds); D, I = tree.query(P, k=k, workers=-1); best = np.full(len(P), -9., np.float32); who = np.zeros(len(P), np.int64); edge = np.zeros(len(P), np.float32)
    for c in range(k):
        i = I[:, c]; d = P - seeds[i]; F = flow[i]; s = ssz[i]; F = F - N * np.sum(F * N, 1, keepdims=True); F /= np.linalg.norm(F, axis=1, keepdims=True) + 1e-9; B = np.cross(N, F)
        x = np.sum(d * F, 1) / (s * long * .78); y = np.sum(d * B, 1) / (s * .70); taper = 1 + tap * np.clip(x, -1, 1); q = np.sqrt(np.clip(x, -2, 2) ** 2 + (y * taper) ** 2)
        h = np.where(q < 1, .42 + .42 * x + .22 * np.sqrt(np.clip(1 - q ** 2, 0, 1)) + keel * np.exp(-(y / .13) ** 2) * (1 - q), -9.); m = h > best; best[m] = h[m]; who[m] = i[m]; edge[m] = q[m]
    miss = best < -5; best[miss] = 0.; edge[miss] = 1.; return best, who, edge

def height_normal(h, P, N, M):
    """Tangent-space normal map from a height image (metres), using the real size of each texel."""
    def d(a, ax): return (np.roll(a, -1, ax) - np.roll(a, 1, ax))
    ok = M.astype(bool); okx = ok & np.roll(ok, -1, 1) & np.roll(ok, 1, 1); oky = ok & np.roll(ok, -1, 0) & np.roll(ok, 1, 0); lx = np.linalg.norm(d(P, 1), axis=2) + 1e-9; ly = np.linalg.norm(d(P, 0), axis=2) + 1e-9
    okx &= lx < .03; oky &= ly < .03; gx = np.where(okx, d(h, 1) / lx, 0); gy = np.where(oky, d(h, 0) / ly, 0); gx, gy = np.clip(gx, -2.2, 2.2), np.clip(gy, -2.2, 2.2); n = np.stack([-gx, -gy, np.ones_like(gx)], 2); return n / np.linalg.norm(n, axis=2, keepdims=True)

def occlusion(A, P, N):
    o = np.zeros(len(P), np.float32); w = 0.
    for d, k in ((.012, 1.), (.03, .9), (.07, .8), (.15, .7), (.28, .5)): o += k * np.clip(field(A, P + N * d) / d, 0, 1); w += k
    return o / w
def bleed(img, M):
    i = distance_transform_edt(M == 0, return_distances=False, return_indices=True); return img[i[0], i[1]]
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): return a + (b - a) * (t[..., None] if np.ndim(t) else t)
def hexc(h): c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def srgb(c): c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)

# ---- glb writer: rest pose bones carry only positions, so any engine can drive them ----
def write_glb(path, bones, parts, quality=90):
    buf, views, acc, imgs, texs, mats, prims = bytearray(), [], [], [], [], [], []
    def view(b, target=None):
        while len(buf) % 4: buf.append(0)
        views.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': len(b), **({'target': target} if target else {})}); buf.extend(b); return len(views) - 1
    def accessor(a, ct, ty, target=None, mm=False, norm=False): acc.append({'bufferView': view(a.tobytes(), target), 'componentType': ct, 'count': len(a), 'type': ty, **({'normalized': True} if norm else {}), **({'min': a.min(0).tolist(), 'max': a.max(0).tolist()} if mm else {})}); return len(acc) - 1
    def tex(im):
        b = io.BytesIO(); im.save(b, 'WEBP', quality=quality, method=4); imgs.append({'bufferView': view(b.getvalue()), 'mimeType': 'image/webp'}); texs.append({'sampler': 0, 'extensions': {'EXT_texture_webp': {'source': len(imgs) - 1}}}); return {'index': len(texs) - 1}
    for p in parts:
        o = np.argsort(-p['w'], 1)[:, :4]; w = np.take_along_axis(p['w'], o, 1); w /= w.sum(1, keepdims=True); m = {'name': p['name'], 'doubleSided': p.get('double', False), 'pbrMetallicRoughness': {'baseColorTexture': tex(p['color']), 'metallicFactor': 0, 'roughnessFactor': p.get('rough', 1)}}
        if 'orm' in p: t = tex(p['orm']); m['pbrMetallicRoughness']['metallicRoughnessTexture'] = t; m['occlusionTexture'] = t
        if 'normal' in p: m['normalTexture'] = tex(p['normal'])
        if 'emit' in p: m['emissiveTexture'] = tex(p['emit']); m['emissiveFactor'] = [1, 1, 1]
        if p['color'].mode == 'RGBA': m['alphaMode'] = 'MASK'; m['alphaCutoff'] = .5
        mats.append(m); prims.append({'attributes': {'POSITION': accessor(p['v'].astype(np.float32), 5126, 'VEC3', 34962, True), 'NORMAL': accessor(p['n'].astype(np.float32), 5126, 'VEC3', 34962), 'TEXCOORD_0': accessor(p['uv'].astype(np.float32), 5126, 'VEC2', 34962), 'JOINTS_0': accessor(np.where(w > 0, o, 0).astype(np.uint8), 5121, 'VEC4', 34962), 'WEIGHTS_0': accessor(w.astype(np.float32), 5126, 'VEC4', 34962)}, 'indices': accessor(p['f'].astype(np.uint32).ravel(), 5125, 'SCALAR', 34963), 'material': len(mats) - 1})
    names = [b[0] for b in bones]; at = {b[0]: b[2] for b in bones}; nodes = [{'name': n, 'translation': (p - (at[q] if q else 0)).tolist()} for n, q, p in bones]
    for i, (n, q, p) in enumerate(bones):
        if q: nodes[names.index(q)].setdefault('children', []).append(i)
    ib = np.tile(np.eye(4, dtype=np.float32), (len(bones), 1, 1)); ib[:, 3, :3] = -np.array([b[2] for b in bones]); ibm = accessor(ib.reshape(len(bones), 16), 5126, 'MAT4'); nodes.append({'name': 'creature', 'mesh': 0, 'skin': 0})
    while len(buf) % 4: buf.append(0)
    g = {'asset': {'version': '2.0', 'generator': 'creature forge'}, 'extensionsUsed': ['EXT_texture_webp'], 'extensionsRequired': ['EXT_texture_webp'], 'scene': 0, 'scenes': [{'nodes': [0, len(nodes) - 1]}], 'nodes': nodes, 'meshes': [{'primitives': prims}], 'skins': [{'joints': list(range(len(bones))), 'inverseBindMatrices': ibm, 'skeleton': 0}], 'materials': mats, 'textures': texs, 'images': imgs, 'samplers': [{'magFilter': 9729, 'minFilter': 9987}], 'accessors': acc, 'bufferViews': views, 'buffers': [{'byteLength': len(buf)}]}
    j = json.dumps(g).encode(); j += b' ' * (-len(j) % 4)
    with open(path, 'wb') as fh: fh.write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(buf)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(buf), 0x004E4942) + bytes(buf))
