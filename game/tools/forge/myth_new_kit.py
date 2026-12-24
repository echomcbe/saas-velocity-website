"""Own clay for the three new studies of Vastaryn (myth_space_n1..3): smooth-union solids meshed finely in parts, parametric feathers, skins and eyes, written straight to a GLB.
Units free, y up, +z forward. Colour: every corner carries (tone, shade) and reads it from a small ramp picture."""
import os, sys, json
import numpy as np
from numba import njit, prange
from PIL import Image
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates, gaussian_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forge import write_glb
V = lambda *a: np.array(a, float)
unit = lambda v: np.asarray(v, float) / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
lerp = lambda a, b, t: a + (b - a) * t
def rot(x=0, y=0, z=0):
    x, y, z = np.radians([x, y, z]); Rx = np.array([[1, 0, 0], [0, np.cos(x), -np.sin(x)], [0, np.sin(x), np.cos(x)]]); Ry = np.array([[np.cos(y), 0, np.sin(y)], [0, 1, 0], [-np.sin(y), 0, np.cos(y)]]); Rz = np.array([[np.cos(z), -np.sin(z), 0], [np.sin(z), np.cos(z), 0], [0, 0, 1]]); return Ry @ Rx @ Rz
def catmull(P, n):
    P = np.asarray(P, float)
    if len(P) < 3: return P[0] + (P[-1] - P[0]) * np.linspace(0, 1, n)[:, None]
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 1 - 1e-9, n); i = t.astype(int); u = (t - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
_vol = np.random.default_rng(4).random((32, 32, 32))
def noise(p, f=1., o=3, seed=0.):
    s, a, r = 0., .5, 0.
    for i in range(o): r = r + a * map_coordinates(_vol, (p * f * 2 ** i + seed * 7.3 + i * 5.1).T, order=1, mode='grid-wrap'); s += a; a *= .5
    return r / s

@njit(parallel=True, fastmath=True, cache=False)
def _chain(out, lo, res, A, R, N, flat):
    nx, ny, nz = out.shape
    for i in prange(nx):
        for j in range(ny):
            for k in range(nz):
                px = lo[0] + i * res; py = lo[1] + j * res; pz = lo[2] + k * res; best = 1e9
                for s in range(len(A) - 1):
                    dx = A[s + 1, 0] - A[s, 0]; dy = A[s + 1, 1] - A[s, 1]; dz = A[s + 1, 2] - A[s, 2]; vx = px - A[s, 0]; vy = py - A[s, 1]; vz = pz - A[s, 2]
                    h = (vx * dx + vy * dy + vz * dz) / (dx * dx + dy * dy + dz * dz + 1e-12); h = min(1.0, max(0.0, h)); ex = vx - h * dx; ey = vy - h * dy; ez = vz - h * dz
                    rr = R[s] + (R[s + 1] - R[s]) * h
                    if flat == 1.0: d = np.sqrt(ex * ex + ey * ey + ez * ez) - rr
                    else:
                        a = ex * N[0] + ey * N[1] + ez * N[2]; b2 = max(0.0, ex * ex + ey * ey + ez * ez - a * a); d = (np.sqrt(b2 + (a / flat) * (a / flat)) - rr) * (0.5 + 0.5 * min(flat, 1.0))
                    if d < best: best = d
                out[i, j, k] = best
@njit(parallel=True, fastmath=True, cache=False)
def _ell(out, lo, res, c, r, M):
    nx, ny, nz = out.shape
    for i in prange(nx):
        for j in range(ny):
            for k in range(nz):
                x = lo[0] + i * res - c[0]; y = lo[1] + j * res - c[1]; z = lo[2] + k * res - c[2]
                a = (x * M[0, 0] + y * M[1, 0] + z * M[2, 0]) / r[0]; b = (x * M[0, 1] + y * M[1, 1] + z * M[2, 1]) / r[1]; e = (x * M[0, 2] + y * M[1, 2] + z * M[2, 2]) / r[2]
                k0 = np.sqrt(a * a + b * b + e * e); k1 = np.sqrt((a / r[0]) ** 2 + (b / r[1]) ** 2 + (e / r[2]) ** 2) + 1e-9
                out[i, j, k] = k0 * (k0 - 1.0) / k1 if k0 > 0.3 else (k0 - 1.0) * min(r[0], min(r[1], r[2]))

class Clay:
    def __init__(s): s.p, s.o, s.M, s.s = [], np.zeros(3), np.eye(3), 1.
    def at(s, o=(0, 0, 0), M=None, size=1.): s.o, s.M, s.s = V(*o), np.eye(3) if M is None else M, size; return s
    def w(s, P): return s.o + (np.atleast_2d(np.asarray(P, float)) * s.s) @ s.M.T
    def chain(s, P, r, k=.2, flat=1., nrm=(1, 0, 0), cut=False, n=None, tone=0.):
        P = s.w(P); n = n or max(2, 6 * (len(P) - 1) + 1); C = catmull(P, n) if len(P) > 2 else np.linspace(P[0], P[1], n)
        t = np.linspace(0, 1, len(r)) if len(r) > 1 else [0, 1]; R = np.interp(np.linspace(0, 1, n), t, r) * s.s
        s.p.append(('c', C, R, unit(s.M @ V(*nrm)), flat, k * s.s, cut, tone)); return s
    def ell(s, c, r, k=.2, R=None, cut=False, tone=0.):
        s.p.append(('e', s.w(c)[0], V(*r) * s.s, s.M @ (np.eye(3) if R is None else R), 1., k * s.s, cut, tone)); return s
    def box(s, q):
        if q[0] == 'c': r = q[2].max() * max(1., q[4]); return q[1].min(0) - r - q[5], q[1].max(0) + r + q[5]
        r = q[2].max() + q[5]; return q[1] - r, q[1] + r
    def field(s, res, lo=None, hi=None, blur=.6):
        B = [s.box(q) for q in s.p]
        if lo is None: lo = np.min([b[0] for b, q in zip(B, s.p) if not q[6]], 0) - 3 * res; hi = np.max([b[1] for b, q in zip(B, s.p) if not q[6]], 0) + 3 * res
        lo, hi = V(*lo), V(*hi); n = np.ceil((hi - lo) / res).astype(int) + 1; F = np.full(n, 1., np.float32); T = np.zeros(n, np.float32)
        for q, (a, b) in zip(s.p, B):
            i0 = np.maximum(((a - lo) / res).astype(int) - 4, 0); i1 = np.minimum(((b - lo) / res).astype(int) + 6, n)
            if np.any(i1 - i0 < 1): continue
            d = np.empty(i1 - i0, np.float32); o = lo + i0 * res; sl = tuple(slice(x, y) for x, y in zip(i0, i1))
            if q[0] == 'c': _chain(d, o, res, q[1], q[2], q[3], float(q[4]))
            else: _ell(d, o, res, q[1], q[2], q[3])
            f = F[sl]; k = max(q[5], res); t = q[7]
            if q[6]:
                h = np.maximum(k - np.abs(-d - f), 0) / k; T[sl] = np.where(d < res * 1.6, max(t, 0.), T[sl]); F[sl] = np.maximum(f, -d) + h * h * k * .25
            else:
                h = np.maximum(k - np.abs(d - f), 0) / k; T[sl] = np.where(d < f, t, T[sl]); F[sl] = np.minimum(f, d) - h * h * k * .25
        if blur: F = gaussian_filter(F, blur)
        return F, T, lo
    def mesh(s, res, lo=None, hi=None, blur=.6, disp=None, keep=None, ao=1.):
        """-> v, f, n, tone, shade. disp(v, n) -> metres along the normal; keep(v) -> mask of corners"""
        F, T, lo = s.field(res, lo, hi, blur); v, f, _, _ = marching_cubes(F, 0.); at = lambda A, p: map_coordinates(A, p.T, order=1, mode='nearest')
        g = np.stack([at(np.gradient(F, axis=j), v) for j in range(3)], 1); n = unit(g); tone = at(T, v); W = v * res + lo
        sh = np.ones(len(v))
        for d_, w_ in ((.07 * ao, .34), (.22 * ao, .30), (.55 * ao, .18)): sh -= w_ * np.clip(1 - at(F, v + n * d_ / res) / d_, 0, 1)
        a, b, c = W[f[:, 0]], W[f[:, 1]], W[f[:, 2]]
        if np.einsum('ij,ij->i', np.cross(b - a, c - a), n[f[:, 0]]).sum() < 0: f = f[:, ::-1]
        if disp is not None: W = W + n * disp(W, n)[:, None]; n = normals(W, f)
        if keep is not None:
            m = keep(W); f = f[m[f].any(1)]; used = np.unique(f); ix = np.zeros(len(W), int); ix[used] = np.arange(len(used)); W, n, tone, sh, f = W[used], n[used], tone[used], sh[used], ix[f]
        return W, f, n, tone, np.clip(sh, 0, 1)

def normals(v, f):
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n = np.zeros_like(v)
    for i in range(3): np.add.at(n, f[:, i], fn)
    return unit(n)
def grid_faces(n, m):
    i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); return np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]])
def carry(T, u0):
    u = unit(V(*u0) - T[0] * (V(*u0) @ T[0])); U = [u]
    for c in T[1:]: u = unit(u - c * (u @ c)); U.append(u)
    return np.array(U)
def tube(pts, rad, seg=12, n=24):
    """closed tapered tube (claws, quills)"""
    C = catmull(pts, n); T = unit(np.gradient(C, axis=0)); S = carry(T, (1, 0, 0) if abs(T[0][0]) < .9 else (0, 1, 0)); N = np.cross(T, S); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad); a = np.linspace(0, 2 * np.pi, seg + 1)
    P = C[:, None] + (S[:, None] * np.cos(a)[None, :, None] + N[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]; v = P.reshape(-1, 3); f = grid_faces(n, seg + 1)
    nn = (P - C[:, None]).reshape(-1, 3)
    if np.einsum('ij,ij->i', np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), nn[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    return v, f
def feather(pts, width, face, thick=.035, cup=.25, grooves=.006, n=70, m=21, split=0., seed=0.):
    """one clean leaf of plumage along pts. width: greatest half width; face: the side its broad face looks to. Raised shaft, fine barbs, a point at the end"""
    C = catmull(pts, n); T = unit(np.gradient(C, axis=0)); S = carry(T, np.cross(T[0], unit(V(*face)))); N = np.cross(S, T); N *= np.sign(N[n // 3] @ V(*face) + 1e-9)
    t = np.linspace(0, 1, n); w = width * np.clip(t / .18, .0, 1) ** .5 * np.clip((1 - t) / .55, 0, 1) ** .75 + width * .06 * (1 - t); q = np.linspace(-1, 1, m)
    w_ = w[:, None] * (1 - split * np.clip(np.sin(t[:, None] * 23 + seed + 2.5 * np.sign(q[None])), .8, 1) * np.abs(q[None]) ** 3 * 2.2)
    base = C[:, None] + S[:, None] * (q[None] * w_)[..., None] + N[:, None] * (cup * w[:, None] * q[None] ** 2)[..., None]
    barb = grooves * np.sin((t[:, None] * np.linalg.norm(np.diff(C, axis=0), axis=1).sum() - np.abs(q[None]) * width * .9) * 2 * np.pi / max(width * .32, .05)) * smooth(.08, .3, np.abs(q[None])) * (1 - np.abs(q[None]) ** 4)
    shaft = thick * .55 * np.exp(-(q[None] / .11) ** 2) * (1 - t[:, None])
    th = thick * (1 - np.abs(q[None]) ** 2.2) * (1 - t[:, None] ** 3) * .5 + .002
    top = base + N[:, None] * (th + shaft + barb * np.ones((n, 1)))[..., None]; bot = base - N[:, None] * th[..., None]
    v = np.vstack([top.reshape(-1, 3), bot.reshape(-1, 3)]); f1 = grid_faces(n, m); a = f1[0]
    if np.cross(v[f1[m * 5, 1]] - v[f1[m * 5, 0]], v[f1[m * 5, 2]] - v[f1[m * 5, 0]]) @ N[5] < 0: f1 = f1[:, ::-1]
    f = np.vstack([f1, f1[:, ::-1] + n * m])
    shade = np.r_[np.tile(.62 + .38 * smooth(0, .35, t), (m, 1)).T.ravel() * (.93 + .07 * np.abs(np.tile(q, n))), np.tile(.55 + .3 * smooth(0, .35, t), (m, 1)).T.ravel()]
    return v, f, shade

class Scene:
    def __init__(s): s.parts, s.mats = {}, {}
    def ramp(s, name, rows, shade_dark=.45, rough=.7, emit=0.):
        """a material: rows = colours picked by tone 0..1; shade 0..1 darkens"""
        C = np.array([[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)] for h in rows]); u = np.linspace(0, 1, 128) * (len(C) - 1); col = np.stack([np.interp(u, np.arange(len(C)), C[:, j]) for j in range(3)], 1) if len(C) > 1 else np.tile(C[0], (128, 1))
        k = lerp(shade_dark, 1., np.linspace(0, 1, 64))[:, None, None]; im = np.clip(col[None] * k * V(1, 1, 1), 0, 1); s.mats[name] = dict(color=Image.fromarray((im * 255 + .5).astype(np.uint8)), rough=rough, emit=Image.fromarray((np.clip(col[None] * emit * np.ones((64, 1, 1)), 0, 1) * 255).astype(np.uint8)) if emit else None)
    def picture(s, name, color, emit=.0, rough=.8):
        a = (np.clip(color, 0, 1) * 255 + .5).astype(np.uint8); s.mats[name] = dict(color=Image.fromarray(a), rough=rough, emit=Image.fromarray((a * emit).astype(np.uint8)) if emit else None)
    def add(s, mat, v, f, shade=1., tone=0., n=None, uv=None, bone='root'):
        if n is None: n = normals(v, f)
        if uv is None: uv = np.c_[np.clip(np.ones(len(v)) * tone, 0, 1) * (127 / 128) + .5 / 128, np.clip(np.ones(len(v)) * shade, 0, 1) * (63 / 64) + .5 / 64]
        s.parts.setdefault((mat, bone), []).append((v, f, n, uv))
    def solid(s, mat, mesh, bone='root'):
        v, f, n, tone, sh = mesh; s.add(mat, v, f, sh, tone, n, bone=bone); return mesh
    def save(s, out, head, H, hc):
        bones = [('root', None, V(0, 0, 0)), ('head', 'root', V(*head))]; P = []; tri = 0
        for (mat, bone), L in s.parts.items():
            o = np.cumsum([0] + [len(q[0]) for q in L[:-1]]); v = np.vstack([q[0] for q in L]); m = s.mats[mat]; w = np.zeros((len(v), 2), np.float32); w[:, 1 if bone == 'head' else 0] = 1
            d = dict(name=mat, v=v, n=np.vstack([q[2] for q in L]), uv=np.vstack([q[3] for q in L]), f=np.vstack([q[1] + k for q, k in zip(L, o)]), w=np.c_[w, np.zeros((len(v), 2), np.float32)], color=m['color'], rough=m['rough'], double=False)
            if m['emit'] is not None: d['emit'] = m['emit']
            tri += len(d['f']); P.append(d)
        write_glb(out, bones, P, quality=92); json.dump(dict(H=float(H), hc=[float(x) for x in hc]), open(out + '.json', 'w')); print('written', tri, 'triangles', os.path.getsize(out) // 1024, 'KB')

def person(S, at, h):
    C = Clay().at((at[0], 0, at[1]), size=h / 1.75)
    for s in (-1, 1): C.chain([(.10 * s, .90, 0), (.13 * s, .48, .02), (.15 * s, .05, 0)], [.085, .062, .05], .04); C.ell((.15 * s, .04, .05), (.06, .045, .12), .03); C.chain([(.19 * s, 1.40, 0), (.27 * s, 1.10, -.02), (.29 * s, .82, .02)], [.06, .046, .035], .04)
    C.chain([(0, .92, 0), (0, 1.15, 0), (0, 1.38, 0)], [.15, .13, .17], .08); C.ell((0, 1.62, 0), (.105, .125, .11), .03); C.chain([(0, 1.45, 0), (0, 1.55, 0)], [.05, .05], .05)
    S.ramp('person', ['#4a3a30'], .7); S.solid('person', C.mesh(h / 1.75 * .014, blur=.5))

def eyeball(c, R, look, up=(0, 1, 0), iris=.62, pup=(.20, .30), glint=True):
    """-> v, f, uv for a picture of 256x256 painted by eye_picture"""
    g = unit(V(*look)); r = unit(np.cross(V(*up), g)); u = np.cross(g, r)
    n, m = 48, 72; th = np.linspace(0, np.pi, n)[:, None]; ph = np.linspace(0, 2 * np.pi, m)[None]
    d = g * np.cos(th)[..., None] + (r * np.cos(ph)[..., None] + u * np.sin(ph)[..., None]) * np.sin(th)[..., None]; v = (V(*c) + R * d).reshape(-1, 3); f = grid_faces(n, m); nn = d.reshape(-1, 3)
    if np.einsum('ij,ij->i', np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), nn[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    uv = np.c_[(.5 + (d @ r) * .5).ravel(), (.5 - (d @ u) * .5).ravel()]; uv[(d @ g).ravel() < 0] = (.01, .01)
    return v, f, uv
def eye_picture(S, name, iris_in, iris_out, white, pupil=(.21, .29), ir=.78, N=512):
    y, x = np.mgrid[0:N, 0:N] / (N - 1) * 2 - 1; y = -y; rr = np.hypot(x, y) / ir; hx = lambda h: V(*[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    fib = noise(np.stack([np.arctan2(y, x) * 6, rr * 2, 0 * x], -1).reshape(-1, 3), 1., 3).reshape(x.shape)
    col = lerp(hx(iris_in), hx(iris_out), smooth(.25, .9, rr)[..., None]) * (.65 + .7 * fib)[..., None]; col = lerp(col, hx('#100c10'), smooth(.78, 1.0, rr)[..., None]); col = lerp(col, hx(white), smooth(1.02, 1.12, rr)[..., None])
    p = np.hypot(x / (pupil[0]), y / (pupil[1])); col = lerp(hx('#08060a'), col, smooth(.9, 1.1, p)[..., None])
    col = col * (1 - .45 * smooth(.0, .45, y))[..., None]      # the upper lid throws its shadow
    for gx, gy, gr in ((-.22, .20, .10), (.20, -.22, .045)): col = lerp(col, V(1, 1, 1), smooth(1.15, .75, np.hypot(x - gx, y - gy) / gr)[..., None])
    S.picture(name, col, emit=.10, rough=.25)

def lock(pts, width, face, thick=.10, strands=5, depth=.018, n=60, m=29, seed=0., curl=0.):
    """one thick lock of hair along pts: lens cross-section, strands running along it, a point at the end. -> v, f, shade"""
    C = catmull(pts, n); T = unit(np.gradient(C, axis=0)); S = carry(T, np.cross(T[0], unit(V(*face)))); N = np.cross(S, T); N *= np.sign(N[n // 4] @ V(*face) + 1e-9)
    t = np.linspace(0, 1, n)[:, None]; q = np.linspace(-1, 1, m)[None]; w = width * np.clip(t / .22, .12, 1) ** .6 * np.clip(1 - t, 0, 1) ** .7
    a = t * curl; S, N = S * np.cos(a) + N * np.sin(a), N * np.cos(a) - S * np.sin(a)
    ph = q * strands * np.pi + 1.3 * np.sin(t * 4.2 + seed) + seed; groove = depth * (np.abs(np.sin(ph)) ** .6 - .7) + depth * .35 * np.sin(q * strands * 2.7 * np.pi + t * 5 + seed)
    lens = np.clip(1 - q ** 2, 0, 1) ** .6 * np.clip(1 - t, 0, 1) ** .5 * np.clip(t / .15, .35, 1)
    base = C[:, None] + S[:, None] * (q * w)[..., None]
    top = base + N[:, None] * (thick * lens + groove * (1 - q ** 4) * np.clip(2.5 * (1 - t), 0, 1))[..., None]; bot = base - N[:, None] * (thick * .55 * lens)[..., None]
    v = np.vstack([top.reshape(-1, 3), bot.reshape(-1, 3)]); f1 = grid_faces(n, m)
    if np.cross(v[f1[m * 8, 1]] - v[f1[m * 8, 0]], v[f1[m * 8, 2]] - v[f1[m * 8, 0]]) @ N[8] < 0: f1 = f1[:, ::-1]
    f = np.vstack([f1, f1[:, ::-1] + n * m])
    sh = (.66 + .34 * smooth(0, .4, t)) * (.84 + .16 * np.abs(np.sin(ph)) ** .5) * np.ones((n, m)); shade = np.r_[sh.ravel(), (sh * .8).ravel()]
    return v, f, shade

def worley(P, cell, seed=1):
    q = P / cell; i = np.floor(q).astype(np.int64); d1 = np.full(len(P), 9.); d2 = np.full(len(P), 9.)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for c in (-1, 0, 1):
                j = i + np.array([a, b, c]); h_ = (j[:, 0] * 73856093) ^ (j[:, 1] * 19349663) ^ (j[:, 2] * 83492791) ^ (seed * 1234567); r = np.stack([(h_ >> k) & 1023 for k in (0, 7, 14)], 1) / 1023.
                d = np.linalg.norm(q - j - .1 - .8 * r, axis=1); new2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d); d2 = new2
    return d1, d2

def fur(P, n, flow, cell, amp, stretch=5.):
    """short coat: fine ridges that run along flow (metres of relief)"""
    d = unit(flow - n * (n * flow).sum(1)[:, None]); Q = P - d * ((P * d).sum(1) * (1 - 1 / stretch))[:, None]
    a = noise(Q, 1 / (cell * 8), 2, 1.); b = noise(Q, 1 / (cell * 17), 1, 5.)
    return amp * ((1 - 2 * np.abs(a - .5) * 3) * .7 + (b - .5) * 1.4)

def patch_glb(path, mats):
    """mats: name -> dict of extra glTF material fields (transmission and the like)"""
    import struct
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); used = set(J.get('extensionsUsed', []))
    for m in J['materials']:
        if m['name'] in mats: m.setdefault('extensions', {}).update(mats[m['name']]); used.update(mats[m['name']])
    J['extensionsUsed'] = sorted(used); j = json.dumps(J).encode(); j += b' ' * (-len(j) % 4); r = d[20 + n:]
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)

def facet(S, mat, v, f):
    """flat-shaded solid: every face its own corners"""
    f = np.asarray(f); c = v.mean(0); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); flip = ((v[f].mean(1) - c) * g).sum(1) < 0; f = np.where(flip[:, None], f[:, ::-1], f)
    w = v[f].reshape(-1, 3); S.add(mat, w, np.arange(len(w)).reshape(-1, 3), np.linspace(.75, 1, len(w)), 0.)

def prism(S, mat, base, tip, r, sides=6, twist=0.):
    a, b = V(*base), V(*tip); d = unit(b - a); x = unit(np.cross(d, V(.3, .1, 1))); y = np.cross(d, x); an = np.arange(sides) / sides * 2 * np.pi + twist
    ring = lambda c, k: c + (x * np.cos(an)[:, None] + y * np.sin(an)[:, None]) * r * k
    v = np.vstack([ring(a, .75), ring(lerp(a, b, .72), 1.0), [b], [a - d * r * .4]]); f = []
    for i in range(sides):
        j = (i + 1) % sides; f += [[i, j, sides + j], [i, sides + j, sides + i], [sides + i, sides + j, 2 * sides], [j, i, 2 * sides + 1]]
    facet(S, mat, v, f)

def silk(S, name, rows, shadow='#8c86b4', rough=.5, emit=0.):
    """a coloured soft coat: rows = colours picked by u; v = shade, and shadows turn toward a colour instead of grey"""
    hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); C = np.array([hx(h) for h in rows]); u = np.linspace(0, 1, 256) * (len(C) - 1); col = np.stack([np.interp(u, np.arange(len(C)), C[:, j]) for j in range(3)], 1)
    k = np.linspace(0, 1, 64)[:, None, None]; dark = col[None] * hx(shadow) ; im = lerp(dark, col[None], k)
    to = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); S.mats[name] = dict(color=to(im), rough=rough, emit=to(im * emit) if emit else None)
def paint(S, mat, fn):
    """give every corner of a material its colour place: u = fn(v, n, old_u); the shade stays"""
    for key, L in S.parts.items():
        if key[0] != mat: continue
        for i, (v, f, n, uv) in enumerate(L):
            uv = uv.copy(); uv[:, 0] = np.clip(fn(v, n, uv[:, 0]), 0, 1) * (255 / 256) + .5 / 256; L[i] = (v, f, n, uv)
