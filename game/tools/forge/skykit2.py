"""Tools for the sky creatures 06 to 12 and the two legends: feathers as fine sheets on any path, a real eyeball behind lids, spun thread, a pose helper.

    from skykit2 import *
    K = Sky('sky_12'); K.colour('prim', [...], art=f) ; K.vane(path, normal, ...) ; K.hug(...) + K.lay() ; K.eyeball(...) ; K.yarn(...)
    W = Pose(K); W.set('hips', forward, up) ; W.world('tail0', p)      # where a point of the resting model stands in the picture, W.rest() the way back
art(P, t, x, c, e) -> c, e paints one colour by place; P[:, 0] > 0 is the right side, so the two sides may differ. Feather and eyeball code grew out of sky_02."""
from plans import *
from skywind import Air
from eyes import alive
import kit as kit_
from numba import njit
import math, os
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
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); X_, Y_, Z_ = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); rad = np.radians
PROF = {k: pch(*v) for k, v in dict(
    prim=([0, .08, .30, .55, .80, .94, .985, 1], [.30, .62, .98, 1., .74, .42, .22, .02]), cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    petal=([0, .15, .45, .72, .90, .97, 1], [.40, .74, 1., .98, .66, .34, .03]), drop=([0, .15, .40, .66, .88, 1], [.30, .66, 1., .82, .34, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]), sickle=([0, .06, .25, .50, .75, .92, 1], [.35, .60, 1., .86, .52, .20, .01]), even=([0, .06, .5, .94, 1], [.5, .9, 1., .8, .05])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]
def paths(P, t, n=240): C = catmull([V(*p) for p in P], n); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; return np.stack([np.interp(np.asarray(t) * l[-1], l, C[:, k]) for k in range(3)], 1)
def turnto(f, up): f = unit(V(*f)); x = unit(np.cross(V(*up), f)); return np.stack([x, np.cross(f, x), f], 1)
class Pose:
    """Poses by direction instead of by angle: set(bone, forward, up) turns the bone (and all that hangs on it) until its rest axes +z, +y look that way in the picture."""
    def __init__(s, K): s.K, s.T = K, {}; s.bones = {n: (p, o) for n, p, o in K.b.bones}
    def at(s, n):
        if n is None: return np.eye(3), np.zeros(3)
        if n in s.T: return s.T[n]
        return s.at(s.bones[n][0])
    def set(s, n, f=(0, 0, 1), up=(0, 1, 0), R=None):
        Q, o = s.at(s.bones[n][0]); h = Q @ s.bones[n][1] + o; R = turnto(f, up) if R is None else R; D = R @ Q.T; a, b, c = np.arctan2(D[2, 1], D[2, 2]), -np.arcsin(np.clip(D[2, 0], -1, 1)), np.arctan2(D[1, 0], D[0, 0]); s.K.pose[n] = [float(a), float(b), float(c)]; s.T[n] = (R, h - R @ s.bones[n][1]); return s
    def world(s, n, p): Q, o = s.at(n); return np.asarray(p, float) @ Q.T + o
    def rest(s, n, p): Q, o = s.at(n); return (np.asarray(p, float) - o) @ Q
class Sky(Beast):
    def __init__(s, name): super().__init__(name); s.hugs, s.arts, s.headr, s.headtex, s.bodytex = [], {}, .30, 'fur', 'feather'
    def colour(s, n, c, art=None, under=0., edgec=None, **k): s.pal(n, c, **k); s.pals[n].update(under=under, edgec=edgec); s.arts[n] = art; return n
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('edgec'): c = mix(c, hexc(p['edgec']), np.clip(smooth(.35, .95, x) * .85 + smooth(.72, 1., t) * .8, 0, 1) * smooth(.15, .45, t))
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        for n, q in s.pals.items():
            if q is p and s.arts.get(n): c, e = s.arts[n](P, t, x, c, e)
        return c, h, r, e
    def _skin(s, P, N):
        hd = np.linalg.norm(P - s.hc, axis=1) < s.headr; out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        for m, tex in ((hd, s.headtex), (~hd, s.bodytex)):
            if m.any(): s.coatf['tex'] = tex; [o.__setitem__(m, q) for o, q in zip(out, super()._skin(P[m], N[m]))]
        return tuple(out)
    def finish(s, *a, **k):      # small bodies have fewer faces than a draft asks for
        k['res'] = k['res'] * .86 if os.environ.get('DRAFT') else k['res']; k['tris'] = min(k['tris'], 34000); return super().finish(*a, **k)
    # ------------------------------------------------------------ sheets
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.003):
        """G[across, along, 3]: a sheet with two sides. S: place from root to tip, X: -1 .. 1 across."""
        a, m = G.shape[:2]; nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(X) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * nn.reshape(-1, 3)[f[:, 0]]).sum() > 0 else f[:, ::-1]
        sv, xv = np.tile(S, a), np.repeat(np.abs(X), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def vane(s, path, n, w, pal, bone, prof='prim', camber=.16, twist=0., lead=1., trail=1., mirror=True, back=True, m=14, nx=5, th=.003, off=0.):
        """A feather along any path. n: which way its face looks (one vector or one per path point); lead / trail: width of the halves; twist: one edge up like a louvre."""
        t = along(m); C = paths(path, t); T = unit3(np.gradient(C, axis=0)); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else np.stack([np.interp(t, np.linspace(0, 1, len(n)), n[:, k]) for k in range(3)], 1); N_ = unit3(n - T * (T * n).sum(1)[:, None]); Q = np.cross(T, N_); W = (PROF[prof] if isinstance(prof, str) else prof)(t) * w; X = np.linspace(-1, 1, nx); C = C + N_ * off
        s.grid(np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]), t, X, N_.mean(0), pal, bone, mirror, back, th)
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., m=12, **k):
        d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); t = np.linspace(0, 1, 7)[:, None]; s.vane(np.asarray(p, float) + d * t * L_ + n * bend * L_ * t ** 2 + q * side * L_ * t ** 2, n, w, pal, bone, prof, m=m, **k)
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=5):
        """A feather that lies on the body and only lifts at its tip. Laid down all together in lay()."""
        t = along(m); X = np.linspace(-1, 1, nx); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n)
        W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in X]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .014 * (1 - smooth(0, .30, t)) for x in X]); s.hugs.append((G, O, t, X, pal, bone, mirror, s.base))
    def lay(s):
        if not s.hugs: return
        A = s.base; P = np.concatenate([g[0].reshape(-1, 3) for g in s.hugs]); O = np.concatenate([g[1].ravel() for g in s.hugs]); i = 0
        for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
        P = P + grads(A, P, .006) * O[:, None]
        for G, _, t, X, pal, bone, mir, _ in s.hugs: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; nn = grads(A, g[len(X) // 2, len(t) // 2][None])[0]; s.grid(g, t, X, nn, pal, bone, mir, False, 0.)
        s.hugs = []
    # ------------------------------------------------------------ thread: strands twisted round each other
    def yarn(s, C, r, pal, bone, plies=2, pitch=.16, seg=7, m=220, mirror=False):
        """C: path, r: radius of the whole cord as f(t). pitch: metres for one full twist."""
        t = np.linspace(0, 1, m); C = paths(C, t, 900); L = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); T = unit3(np.gradient(C, axis=0)); a = np.zeros((m, 3)); a[0] = unit(np.cross(T[0], (.3, .9, .2)))
        for i in range(1, m): a[i] = unit(a[i - 1] - T[i] * (a[i - 1] @ T[i]))
        b = np.cross(T, a); R = np.asarray(r(t), float); th = 2 * PI * L * t / pitch; g = np.arange(seg) / seg * 2 * PI
        for k in range(plies):
            ph = th + 2 * PI * k / plies; o = C + (a * np.cos(ph)[:, None] + b * np.sin(ph)[:, None]) * (R * .52)[:, None] * (plies > 1); q = R * (.60 if plies > 1 else 1.); v = o[:, None] + (a[:, None] * np.cos(g)[None, :, None] + b[:, None] * np.sin(g)[None, :, None]) * q[:, None, None]; f = np.array([z for i in range(m - 1) for j in range(seg) for z in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); v = v.reshape(-1, 3)
            if (np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ (v[f[0, 0]] - o[0])) < 0: f = f[:, ::-1]
            s.parts.append(((v, f, np.c_[np.repeat(t, seg) * .9995 + 2 * s.T(pal), np.tile(np.abs(np.sin(g + .4)), m)]), 8, bone, mirror))
        return C
    # ------------------------------------------------------------ a real eyeball behind lids
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        """at: point on the head, d: where the eye looks, z: half width of the opening, k: ball radius / z, lid: outline of the opening, all in head units."""
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(Y_, d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 30)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.15, shape=L, paint=None, bone='head'))
    def m_lid(s, col, w0=.0035, w1=.013, low=.25):
        """Dark lid line, exactly where the skin meets the ball: full on the upper lid, a breath on the lower one."""
        def fn(A, N, q, P): e = s.ball_; D = A - e['c']; g = np.linalg.norm(D, axis=1) - e['R']; up = smooth(-.75, .30, D @ e['v'] / e['z']); w = lerp(w0, w1, up) * s.H; near = smooth(1.75, 1.35, np.hypot(D @ e['u'], D @ e['v']) / e['z']) * (D @ e['d'] > 0); return smooth(1.12, .82, g / w) * near * lerp(low, 1., up), col, 0.
        return fn
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = e['u'] * X[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(X, Y, e['shape']) < getattr(s, 'eyerim', .10); g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.80)
