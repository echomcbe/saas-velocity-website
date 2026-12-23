"""fairykit2.py: painted sheets for the fairy class 06 to 12. Petals, feathers, veils, water and light are thin sheets with a picture of their own (fairykit.py and plans.py do the solid parts).

    from fairykit2 import *
    S = Paper(K, dict(feather=('silk', 0, 0, .25, 1), water=('veil', 0, 0, 1, 1)), dict(silk=1024, veil=1024), blend=('veil',))
    S.paint['feather'] = fn          # fn(t, x) -> colour (n, m, 3), alpha, glow.  t: 0 root .. 1 tip (down the picture), x: -1 .. 1 across
    S.ribbon('feather', C, n, W, 'chest')            # C: points, n: which way it faces, W: half width along it, last: bone or [(bone, weight along t)]
    S.install()                      # directly before wonder(...) and K.save()
Materials in `blend` are see-through (soft alpha), the others solid."""
import json, struct
from plans import *
import kit as kit_
# faces thinner than one texel get the free texels they touch (no bright splinters), as in skykit2.py
import math, os
from numba import njit
@njit(cache=True)
def _own(uv, f, attr, S, O, M):
    """Second pass of the baker: faces thinner than a texel hit no texel centre, stay empty and are filled with the colour of any neighbour in the picture (bright splinters on feathers). Here every face gets the free texels it touches."""
    for t in range(f.shape[0]):
        a, b, c = f[t]; x0, y0 = uv[a, 0] * S - .5, uv[a, 1] * S - .5; x1, y1 = uv[b, 0] * S - .5, uv[b, 1] * S - .5; x2, y2 = uv[c, 0] * S - .5, uv[c, 1] * S - .5; D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        for j in range(max(0, int(min(y0, y1, y2)) - 1), min(S - 1, int(max(y0, y1, y2)) + 2) + 1):
            for i in range(max(0, int(min(x0, x1, x2)) - 1), min(S - 1, int(max(x0, x1, x2)) + 2) + 1):
                if M[j, i]: continue
                bd, bu, bw = 9., 0., 0.      # nearest point on the three edges
                for k in range(3):
                    px, py, qx, qy = (x0, y0, x1, y1) if k == 0 else (x0, y0, x2, y2) if k == 1 else (x1, y1, x2, y2); ex, ey = qx - px, qy - py; h = min(1., max(0., ((i - px) * ex + (j - py) * ey) / (ex * ex + ey * ey + 1e-12))); d = math.hypot(px + ex * h - i, py + ey * h - j)
                    if d < bd: bd = d; bu, bw = (h, 0.) if k == 0 else (0., h) if k == 1 else (1. - h, h)
                if bd < .80:
                    M[j, i] = 1
                    for k in range(attr.shape[1]): O[j, i, k] = attr[a, k] * (1 - bu - bw) + attr[b, k] * bu + attr[c, k] * bw
_raster = kit_.raster
def raster_all(uv, f, attr, S): O, M = _raster(uv, f, attr, S); _own(uv, f, attr, S, O, M); return O, M
if not os.environ.get('DRAFT'): kit_.raster = raster_all
TAU = 2 * np.pi; D = np.radians; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
def sm(a, b, x): return smooth(a, b, x)
def rampt(cs, t): t = np.asarray(t, float); return ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
def star(dx, dy, r): a, c = np.abs(dx) / r, np.abs(dy) / r; return np.clip(np.exp(-(a ** 2 + c ** 2) * 22) * 1.2 + .85 * np.exp(-a * 3.2 - (c * 16) ** 1.1) + .85 * np.exp(-c * 3.2 - (a * 16) ** 1.1) + .16 * np.exp(-(a ** 2 + c ** 2) * 1.6), 0, 1)
def bezier(p0, p1, p2, p3, n): t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = [np.asarray(q, float) for q in (p0, p1, p2, p3)]; return p0 * (1 - t) ** 3 + 3 * p1 * t * (1 - t) ** 2 + 3 * p2 * t * t * (1 - t) + p3 * t ** 3
def even(C, n, a=0., b=1.):
    """n points at even distance along a line, from part a to part b of its length."""
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q = np.linspace(a, b, n) * d[-1]; return np.stack([np.interp(q, d, C[:, k]) for k in range(3)], 1)
def hats(names, t, knots, soft=.08):
    """Soft hand-over from bone to bone along t."""
    o = []
    for i, q in enumerate(names): a = np.ones_like(t) if i == 0 else smooth(knots[i] - soft, knots[i] + soft, t); c = np.zeros_like(t) if i == len(names) - 1 else smooth(knots[i + 1] - soft, knots[i + 1] + soft, t); o.append((q, a * (1 - c)))
    return o
PROFILE = {k: pch(*v) for k, v in dict(
    quill=([0, .06, .30, .62, .84, .94, .985, 1], [.16, .42, .84, 1., .90, .58, .24, .02]),
    covert=([0, .15, .45, .75, .92, .98, 1], [.50, .82, 1., .92, .56, .24, .02]),
    petal=([0, .20, .50, .74, .90, .97, 1], [.30, .66, 1., .80, .36, .12, .01]),
    round=([0, .20, .55, .80, .93, .985, 1], [.34, .66, 1., .96, .66, .30, .04]),
    veil=([0, .14, .42, .70, .87, .955, 1], [.26, .50, .86, 1., .80, .46, .0]),
    even=([0, .5, 1], [1., 1., 1.]), blade=([0, .2, .6, 1], [.6, 1., .7, .0])).items()}
class Paper:
    def __init__(s, K, rects, sizes, blend=(), rough={}, facing=(), mask=()):
        s.mask = mask; s.K, s.rects, s.sizes, s.blend, s.rough, s.facing = K, rects, sizes, blend, rough, facing; s.q, s.paint = [], {}
    # ------------------------------------------------------------ geometry
    def sheet(s, name, P, N, t, x, wt, mirror=False):
        """P, N: (m, n, 3) points and normals; t: 0..1 down the picture, x: -1..1 across; wt: bone or [(bone, weights)]."""
        mat, x0, y0, x1, y1 = s.rects[name]; m, n = P.shape[:2]; t = np.broadcast_to(t, (m, n)); x = np.broadcast_to(x, (m, n)); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); v = P.reshape(-1, 3); nn = unit3(np.broadcast_to(N, P.shape).reshape(-1, 3)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; pad = 1.6 / s.sizes[mat]
        uv = np.c_[lerp(x0 + pad, x1 - pad, x.ravel() * .5 + .5), lerp(y0 + pad, y1 - pad, t.ravel())]; wt = [(wt, 1.)] if isinstance(wt, str) else wt; W = [(q, np.broadcast_to(w, (m, n)).ravel()) for q, w in wt]; s.q.append((mat, v, nn, uv, f, W))
        if mirror: s.q.append((mat, v * V(-1, 1, 1), nn * V(-1, 1, 1), uv, f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, w) for q, w in W]))
    def ribbon(s, name, C, n, W, wt, cup=.2, twist=0., wave=0., ph=0., freq=9., k=5, mirror=False, t=(0., 1.), xr=(-1., 1.), keel=0., floor=None, off=None):
        """A strip along C facing n. W: profile name and width, or half widths. cup: edges bend towards n, wave: silk ripples at the edges. t, xr: which part of the picture."""
        C = np.asarray(C, float); m = len(C); u = np.linspace(0, 1, m); W = PROFILE[W[0]](u) * W[1] if isinstance(W, tuple) else np.asarray(W, float) * np.ones(m); T = unit3(np.gradient(C, axis=0)); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); a = (np.asarray(twist) * np.ones(m) if np.ndim(twist) else twist * u)[:, None]; nn, sd = nn * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - nn * np.sin(a); X = np.linspace(-1, 1, k)
        rp = wave * W[:, None] * (smooth(.08, .6, u))[:, None] * np.sin(ph + freq * u[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5; P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] - keel * W[:, None] * np.exp(-(X / .2) ** 2)[None] + rp)[..., None]
        if off is not None: P = P + nn[:, None] * (np.asarray(off) * np.ones(m))[:, None, None]
        if floor is not None: P[..., 1] = np.maximum(P[..., 1], floor)
        N = nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None] if not wave else None
        if N is None: N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N = N * np.sign((N * nn[:, None]).sum(-1, keepdims=True))
        w = [(q, (z[:, None] if np.ndim(z) else z)) for q, z in wt] if not isinstance(wt, str) else wt; s.sheet(name, P, N, lerp(*t, u)[:, None], lerp(*xr, X * .5 + .5)[None], w, mirror); return P
    def tube(s, name, C, R, wt, up=(0, 1, 0), seg=16, flat=1., mirror=False, t=(0., 1.)):
        """A closed tube. The middle of the picture (x = 0) lies on the side `up`, the seam opposite."""
        C = np.asarray(C, float); m = len(C); T = unit3(np.gradient(C, axis=0)); u = np.asarray(up, float); u = np.tile(u, (m, 1)) if u.ndim == 1 else u; U = unit3(u - T * (T * u).sum(1)[:, None]); S_ = np.cross(T, U); a = np.linspace(-np.pi, np.pi, seg + 1); d = U[:, None] * np.cos(a)[None, :, None] + S_[:, None] * (flat * np.sin(a))[None, :, None]; R = np.asarray(R, float) * np.ones(m); P = C[:, None] + d * R[:, None, None]; w = [(q, (z[:, None] if np.ndim(z) else z)) for q, z in wt] if not isinstance(wt, str) else wt
        sl = np.gradient(R) / np.maximum(np.linalg.norm(np.gradient(C, axis=0), axis=1), 1e-6); s.sheet(name, P, d - T[:, None] * np.clip(sl, -3, 3)[:, None, None], lerp(*t, np.linspace(0, 1, m))[:, None], (a / np.pi)[None], w, mirror); return P
    def disc(s, name, c, n, r, wt, k=4, seg=36, bowl=0., sx=1., mirror=False, turn_=0., r0=0.):
        """Flat round picture. bowl: rim raised (or lowered) by this part of r."""
        R = align(unit(V(*n)), (0, 0, 1) if abs(unit(V(*n))[2]) < .9 else (0, 1, 0)); a = np.linspace(0, TAU, seg + 1); q = np.linspace(r0, 1, k)[:, None]; d = R[:, 0] * np.cos(a)[None, :, None] * sx + R[:, 2] * np.sin(a)[None, :, None]; P = V(*c) + d * (q * r)[..., None] + R[:, 1] * (bowl * r * q ** 2.5)[..., None]; s.sheet(name, P, np.tile(R[:, 1], (k, seg + 1, 1)), .5 + .5 * q * np.sin(a + turn_)[None], q * np.cos(a + turn_)[None], wt, mirror); return P
    def card(s, name, p, r, wt, dirs=((.42, .1, .90), (.90, .1, -.42)), up=(0, 1, 0), ry=1.):
        """A small light or puff that can be seen from every side: crossed sheets."""
        for d in dirs: d = unit(V(*d)); e1 = unit(np.cross(V(*up), d)); e2 = np.cross(d, e1); t, x = np.mgrid[0:2, 0:2] / 1.; s.sheet(name, V(*p) + (e1 * (x[..., None] * 2 - 1) + e2 * (1 - 2 * t[..., None]) * ry) * r, np.tile(d, (2, 2, 1)), t, x * 2 - 1, wt)
    def flower(s, c, up, r, wt, pic='petal', heart='heart', rows=((8, 1., .36), (7, .84, .78), (5, .60, 1.10)), k0=0., w=.30, m=9, cup=.5, hr=.20):
        """A water lily. rows: (petals, length, how far they stand up in radians); a round heart of light in the middle."""
        R = align(unit(V(*up)), (0, 0, 1) if abs(unit(V(*up))[2]) < .9 else (0, 1, 0)); c = V(*c)
        for q, (n, l, a) in enumerate(rows):
            for i in range(n): g = i / n * TAU + k0 + q * .41; d = R[:, 0] * np.cos(g) + R[:, 2] * np.sin(g); f = lambda z, b: (d * np.cos(b) + R[:, 1] * np.sin(b)) * z * l * r; b0 = min(a + .35, 1.5); C = catmull([c + d * r * .06, c + f(.38, max(a - .30, 0)), c + f(.75, a), c + f(1., b0 if a > .9 else a + .12)], m); s.ribbon(pic, C, R[:, 1] - d * .25, ('petal', r * w * (.75 + .25 * l)), wt, cup=cup, k=5)
        if heart: s.tube(heart, c + R[:, 1] * (np.linspace(.02, .34, 6) * r)[:, None], np.array([.7, 1., 1.05, .9, .55, .02]) * hr * r, wt, up=R[:, 0], seg=10)
    # ------------------------------------------------------------ pictures and file
    def pictures(s):
        o = {}
        for mat, S in s.sizes.items():
            C, E, A = np.zeros((S, S, 3)), np.zeros((S, S, 3)), np.zeros((S, S))
            for name, (m_, x0, y0, x1, y1) in s.rects.items():
                if m_ != mat: continue
                a, b, c, d = [int(round(q * S)) for q in (x0, y0, x1, y1)]; t, x = np.mgrid[0:d - b, 0:c - a]; t, x = (t + .5) / (d - b), (x + .5) / (c - a) * 2 - 1; col, al, em = s.paint[name](t, x); C[b:d, a:c], A[b:d, a:c], E[b:d, a:c] = col, al, em
            u8 = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8); o[mat] = (Image.fromarray(np.dstack([u8(C), (np.clip(A, 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA') if mat in s.blend or mat in s.mask else Image.fromarray(u8(C)), Image.fromarray(u8(E)))
        return o
    def install(s):
        wg = kit_.write_glb
        def write(path, bones, parts, quality=90):
            bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; pic = s.pictures(); ex = []
            for mat in s.sizes:
                z = [q for q in s.q if q[0] == mat]; o, F, W_ = 0, [], []
                if not z: continue
                for _, v, nn, uv, f, wt in z:
                    F.append(f + o); o += len(v); w = np.zeros((len(v), len(bn)), np.float32)
                    for q, k in wt: w[:, bi[q]] += k
                    W_.append(w / np.maximum(w.sum(1, keepdims=True), 1e-6))
                ex.append(dict(name=mat, v=np.vstack([q[1] for q in z]), n=np.vstack([q[2] for q in z]), uv=np.vstack([q[3] for q in z]), f=np.vstack(F), w=np.vstack(W_), color=pic[mat][0], emit=pic[mat][1], rough=s.rough.get(mat, .72), double=mat not in s.facing, blend=mat in s.blend))
            print('sheets', {q['name']: len(q['f']) for q in ex}, 'solid', sum(len(q['f']) for q in parts), 'all', sum(len(q['f']) for q in ex + parts), 'tris'); wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            for m in j['materials']:
                if m['name'] in s.blend: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit_.write_glb = write
# ---------------------------------------------------------------- pose helpers: aim limbs, stand feet exactly where they should be
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); q, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (q * q + 1e-12))
def aim_limb(K, n, J, dirs, side):
    G = np.eye(3); F = V(side, 1, 1)
    for k, d in enumerate(dirs): R = turn(G @ ((J[k + 1] - J[k]) * F), V(*d)); K.pose[f'{n}{"abc"[k]}{"R" if side > 0 else "L"}'] = euler(R); G = R @ G
def lid_line(K, col, w0=.0040, w1=.0120, low=.25):
    """Dark lid line for a Plume.eyeball: it follows the drawn outline of the opening and nothing else."""
    e = K.ball; sh = e['shape']; sh = np.concatenate([sh + (np.roll(sh, -1, 0) - sh) * z for z in np.arange(8) / 8]); L = sh * e['z']; O = e['c'] + e['u'] * L[:, :1] + e['v'] * L[:, 1:] + e['d'] * np.sqrt(np.clip(e['R'] ** 2 - (L ** 2).sum(1, keepdims=True), 0, None)); T = cKDTree(O)
    def fn(A, N, q, P): d, i = T.query(A); up = smooth(-.55, .0, sh[i, 1]); w = lerp(w0, w1, up) * K.H; return smooth(1.12, .82, d / w) * lerp(low, 1., up), col, 0.
    return fn
