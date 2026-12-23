"""Real light for the light class (creatures 06 to 12): painted see-through sheets with soft falloff, fur that takes the colour of the skin under it, seated eyes, poses by direction.

    from plans import *; from lightkit2 import *
    K = Lit('light_08'); G = Glow(K)
    G.tex('beam', 256, 1024, fn)                     fn(t, x) -> colour, alpha, glow. t: 0 top to 1 bottom, x: -1 to 1 across
    G.sheet('beam', P, bone)                         P (m, n, 3) points down and across, any number of sheets per picture
    G.band / G.disc / G.sprite / G.tube / G.petal / G.lathe
    K.coatfn = f(A, N, q, P) -> colour, glow         one function paints skin and fur blades alike
Call G.install() directly before K.save()."""
import json, struct
import numpy as np
import kit as kit_, hero as hero_
from plans import *
from fairykit import pelt
from PIL import Image
TAU = 2 * np.pi; D = np.radians; X_ = V(1, 0, 0); Y_ = V(0, 1, 0); Z_ = V(0, 0, 1)
hx = lambda c: '#%02x%02x%02x' % tuple(int(round(q)) for q in np.clip(c, 0, 255))
def ramp2(cs, t): return ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*np.shape(t), 3)
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
def rays(dx, dy, r, n=8, thin=16.):
    """A small light: round soft heart and n fine straight rays, every second one shorter."""
    d = np.hypot(dx, dy) / r; a = np.arctan2(dy, dx); o = np.exp(-(d * 4.2) ** 2) * 1.2 + .18 * np.exp(-(d * 1.5) ** 2)
    for i in range(n // 2):
        b = np.pi * i / (n // 2); u, v = (dx * np.cos(b) + dy * np.sin(b)) / r, (dy * np.cos(b) - dx * np.sin(b)) / r; k = 1. if i % 2 == 0 else .55; o = o + .8 * k * np.exp(-np.abs(u) * 3.4 / k - (np.abs(v) * thin) ** 1.15)
    return np.clip(o, 0, 1)
class Lit(Beast):
    """A Beast whose skin and fur blades are painted by one function K.coatfn(A, N, q, P) -> colour, glow."""
    coatfn = None; furv = None; furtip = .10
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('coat'):
            g = grads(s.base, P); c, e = s.coatfn(np.c_[np.abs(P[:, 0]), P[:, 1:]], g, s.hp(P), P); k = (1 - s.furtip * 1.1 + 2.2 * s.furtip * smooth(.0, 1., t)); return c * k[:, None], 0 * t, np.full(len(t), .8), e
        return super()._pal(p, t, x, P, N, wob)
    def _eyes(s, iris, one, S=512):
        q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0016; return q
    def furpal(s, name='fur'): s.pal(name, ['#ffffff']); s.pals[name]['coat'] = 1; return name
    def pelt(s, *a, **k):
        """fairykit.pelt, lit like the body under it, so it reads as one soft coat."""
        n = len(s.parts); r = pelt(s, *a, **k); s.furv = (s.furv or []) + [q[0][0] for q in s.parts[n:]]; return r
    def seat_eye(s, at, look, tilt, size, shape, ball=(.099, .086, .0665), sink=.0730, socket=(.104, .080, .034), so=.032):
        """A socket, a flat eyeball in it and the drawn eye on the ball. Returns the point on the skin and the eye axes."""
        H, h, b = s.H, s.h, s.b; d = unit(V(*look)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); a = D(tilt); u, v = u * np.cos(a) + v * np.sin(a), v * np.cos(a) - u * np.sin(a); R = np.stack([u, v, d], 1)
        p = s.drop(b.arrays(), [h(*at)], d)[0]; b.ell('head', p + (d * so + v * .006) * H, V(*socket) * H, .050 * H, R, -1); b.ell('head', p - d * sink * H, V(*ball) * H, .008 * H, R)
        EYES['_own'] = shape; s.look('_own', at=at, look=look, size=size, tilt=tilt, lid=0); s.ep, s.ed, s.eshape = p, d, shape; return p, u, v, d
    def eyelid(s, ks, off, r, d_=0., k=.012, n=12):
        """A soft roll of skin along the outline points ks, r thick, off above it (eye units)."""
        q = s.dec[0]; H = s.H; p = catmull([(*s.eshape[i], 0) for i in ks], n)[:, :2]; o = s.ep + (q['u'] * (p[:, :1] * 1.03) + q['v'] * (p[:, 1:] + off)) * q['z']; o = s.drop(s.b.arrays(), o, s.ed) + s.ed * d_ * H; w = np.sin(np.pi * np.linspace(.10, .93, n)) ** .9
        for i in range(n - 1): s.b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
    def onskin(s, x, y):
        """Eye units to head units, dropped on the face: for lines that start at the eye."""
        e = s.dec[0]; p = s.ep + (e['u'] * x + e['v'] * y) * e['z']; q, _ = s.hit(p - s.ed * .09 * s.H, s.ed, .3); return tuple((q - s.hc) / s.H)
def soft_normals(K):
    base = kit_.normals
    def f_(v, f):
        n = base(v, f)
        if K.furv:
            m = cKDTree(np.vstack(K.furv + [q * V(-1, 1, 1) for q in K.furv])).query(v, workers=-1)[0] < 1e-7; g = grads(K.base, v[m]); w = smooth(-.35, .35, (g * n[m]).sum(1))[:, None]; q = g * .84 * w + n[m] * (1 - .82 * w); n[m] = q / (np.linalg.norm(q, axis=1, keepdims=True) + 1e-9)
        return n
    kit_.normals = f_
class Glow:
    rough = .8        # of the painted solid sheets; water may take .3
    def __init__(s, K, size=2048): s.K, s.size, s.t, s.sh = K, size, {}, []; soft_normals(K)
    def tex(s, name, w, h, fn, solid=False, group=None):
        """group: the material the picture goes to: 'painted' (solid), 'glow' or any other name for see-through ones; names in s.cut are hard-edged hair, drawn without blending."""
        s.t[name] = [w, h, fn, solid, group or ('painted' if solid else 'glow')]
    cut = ('hair',)
    # ------------------------------------------------------------ see-through (or painted solid) sheets
    def sheet(s, name, P, bone, N=None, t=None, x=None, mirror=False):
        """P: (m, n, 3). bone: a name or [(bone, weight array m x n)]."""
        P = np.asarray(P, float); m, n = P.shape[:2]; t = np.tile(np.linspace(0, 1, m)[:, None], (1, n)) if t is None else t; x = np.tile(np.linspace(-1, 1, n)[None], (m, 1)) if x is None else x
        N2 = unit3(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)) + 1e-12)
        if N is None: N = N2
        elif np.ndim(N) == 1: N = N2 * np.where((N2 @ np.asarray(N, float)) < 0, -1., 1.)[..., None]
        i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); v, nn = P.reshape(-1, 3), unit3(np.broadcast_to(N, P.shape).reshape(-1, 3)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]
        W = [(bone, np.ones(m * n))] if isinstance(bone, str) else [(q, np.broadcast_to(w, (m, n)).ravel()) for q, w in bone]; uv = np.c_[np.clip(x * .5 + .5, 0, 1).ravel(), np.clip(t, 0, 1).ravel()]; s.sh.append((name, v, nn, uv, f, W))
        if mirror: s.sh.append((name, v * V(-1, 1, 1), nn * V(-1, 1, 1), uv, f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, w) for q, w in W]))
    def band(s, name, C, width, side, bone, n=5, m=None, hollow=0., wave=0., ph=0., mirror=False, ymin=None):
        """A ribbon along the points C. side: which way its width lies. wave: ripple across the face."""
        C = np.asarray(C, float); m = m or max(12, len(C)); C = C if len(C) == m else catmull(C, m); T = unit3(np.gradient(C, axis=0)); S = np.asarray(side, float); S = np.tile(S, (m, 1)) if S.ndim == 1 else S; S = unit3(S - T * (T * S).sum(1)[:, None]); Q = np.cross(T, S); u = np.linspace(0, 1, m); w = np.full(m, float(width)) if np.isscalar(width) else PchipInterpolator(np.linspace(0, 1, len(width)), width)(u); x = np.linspace(-1, 1, n)
        P = C[:, None] + S[:, None] * (w[:, None] * x)[..., None] + Q[:, None] * (w[:, None] * (hollow * x ** 2)[None] + wave * w[:, None] * np.sin(u[:, None] * 11 + ph + 1.4 * x[None]))[..., None]
        if ymin is not None: P[..., 1] = np.maximum(P[..., 1], ymin)
        s.sheet(name, P, bone if isinstance(bone, str) else [(q, np.tile(np.asarray(k)[:, None], (1, n))) for q, k in bone], mirror=mirror); return C
    def disc(s, name, c, nrm, r, bone, k=4, seg=28, sq=1., up=None, mirror=False):
        R = align(unit(V(*nrm))); e1, e2 = (R[:, 0], R[:, 2]) if up is None else (lambda e: (np.cross(e, R[:, 1]), e))(unit(V(*up) - R[:, 1] * (V(*up) @ R[:, 1]))); a = np.linspace(0, TAU, seg + 1); q = np.linspace(0, 1, k)[:, None]; P = V(*c) + (e1 * np.cos(a)[None, :, None] + e2 * sq * np.sin(a)[None, :, None]) * (q * r)[..., None]; s.sheet(name, P, bone, R[:, 1], .5 - .5 * q * np.sin(a)[None], q * np.cos(a)[None], mirror)
    def sprite(s, name, p, r, bone, cam=V(.5, .15, .85), cross=True, mirror=False):
        """A small light seen from every side: crossed sheets."""
        cam = unit(cam)
        for d in (cam, unit(np.cross(cam, Y_)))[:2 if cross else 1]: e1 = unit(np.cross(Y_, d)); e2 = np.cross(d, e1); t, x = np.mgrid[0:2, 0:2] * 1.; s.sheet(name, V(*p) + (e1 * (x[..., None] * 2 - 1) + e2 * (1 - 2 * t[..., None])) * r, bone, d, t, x * 2 - 1, mirror)
    # ------------------------------------------------------------ solid added parts in K.pal colours
    def _part(s, v, f, t, x, pal, bone, mirror): s.K.parts.append(((v, f, np.c_[np.clip(t, 0, 1) * .9995 + 2 * s.K.T(pal), x]), 8, bone, mirror))
    PW = dict(leaf=([0, .15, .45, .70, .88, .96, 1], [.16, .52, .98, .86, .44, .20, .01]), lance=([0, .12, .40, .68, .88, .96, 1], [.40, .62, .95, .82, .44, .20, .01]), round=([0, .20, .55, .80, .92, .98, 1], [.30, .62, 1., .95, .70, .36, .06]), lock=([0, .2, .5, .8, 1], [.45, .92, 1., .55, .02]))
    def petal(s, C, n, w, pal, bone, shape='lance', cup=.28, m=12, q=5, mirror=False, th=.0022, wave=0., ph=0.):
        """Two-sided curved blade along C, its face towards n."""
        C = catmull([V(*p) for p in C], m); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); W = PchipInterpolator(*s.PW[shape])(t) * w; x = np.linspace(-1, 1, q)
        P = C[:, None] + sd[:, None] * (W[:, None] * x)[..., None] + nn[:, None] * ((cup * W)[:, None] * (x ** 2 - .35)[None] + wave * w * np.sin(ph + 8 * t[:, None] + x[None]) * np.abs(x)[None])[..., None]; N = unit3(nn[:, None] - sd[:, None] * (2 * cup * x)[None, :, None]); o = N * (th * (1.08 - np.abs(x)))[None, :, None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [z.ravel() for z in np.meshgrid(np.arange(m - 1), np.arange(q - 1), indexing='ij')]; a = i * q + j; f = np.concatenate([np.c_[a, a + q, a + 1], np.c_[a + 1, a + q, a + q + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; s._part(v, np.concatenate([f, f[:, ::-1] + m * q]), np.tile(np.repeat(t, q), 2), np.tile(np.abs(x), 2 * m), pal, bone, mirror)
    def tube(s, C, r, pal, bone, n=None, seg=8, mirror=False, t=None, closed=False):
        n = n or len(C); C = catmull(C, n) if len(C) != n else np.asarray(C, float); T = np.gradient(C, axis=0)
        if closed: T[0] = T[-1] = C[1] - C[-2]
        T = unit3(T); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r) if np.ndim(r) else np.full(n, r); u = V(.2, .1, 1.) if abs(T[0] @ unit(V(.2, .1, 1))) < .9 else X_; O = np.zeros((n, 3))
        for i in range(n): u = unit(u - T[i] * (u @ T[i])); O[i] = u
        if closed: O = unit3(C - C[:-1].mean(0)); O = unit3(O - T * (O * T).sum(1)[:, None])
        Q = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; k = (j + 1) % seg; f = np.concatenate([np.c_[i * seg + j, i * seg + k, (i + 1) * seg + j], np.c_[i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (c * (v[f].mean(1) - C[i[0] if 0 else np.r_[i, i]])).sum() > 0 else f[:, ::-1]
        s._part(v, f, np.repeat(np.linspace(0, 1, n) if t is None else t, seg), np.zeros(n * seg), pal, bone, mirror)
    def lathe(s, p, axis, prof, ts, pal, bone, seg=14, mirror=False):
        R = align(unit(V(*axis))); n = len(prof); a = np.arange(seg) / seg * TAU; v = np.concatenate([V(*p) + (R[:, :1] * np.cos(a) * r + R[:, 1:2] * y + R[:, 2:] * np.sin(a) * r).T for r, y in prof]); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; k = (j + 1) % seg; f = np.concatenate([np.c_[i * seg + j, i * seg + k, (i + 1) * seg + j], np.c_[i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (c * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]; s._part(v, f, np.repeat(ts, seg), np.zeros(n * seg), pal, bone, mirror)
    def ball(s, c, r, pal, bone, mirror=False, seg=20, n=13): a = np.linspace(-np.pi / 2, np.pi / 2, n); s.lathe(c, (0, 1, 0), [(max(np.cos(q), 1e-4) * r, np.sin(q) * r) for q in a], np.linspace(0, 1, n), pal, bone, seg, mirror)
    # ------------------------------------------------------------ into the file
    def _atlas(s):
        """Shelves, tallest first. One picture for solid sheets, one for see-through ones."""
        out = {}
        for grp in sorted({q[4] for q in s.t.values()}, key=lambda g: (g != 'painted', g)):
            use = sorted([(q[1], q[0], n) for n, q in s.t.items() if q[4] == grp and any(z[0] == n for z in s.sh)], reverse=True); solid = grp == 'painted'
            if not use: continue
            S = s.size
            while True:
                x = y = row = 0; ok = True; pl = {}
                for h, w, n in use:
                    if x + w > S: x, y, row = 0, y + row, 0
                    if y + h > S or w > S: ok = False; break
                    pl[n] = (x, y, w, h); x += w; row = max(row, h)
                if ok: break
                S *= 2
            C, A, E = np.zeros((S, S, 3)), np.zeros((S, S)), np.zeros((S, S, 3))
            for n, (x0, y0, w, h) in pl.items():
                t, x = np.mgrid[0:h, 0:w]; t, x = (t + .5) / h, (x + .5) / w * 2 - 1; c, a, e = s.t[n][2](t, x); C[y0:y0 + h, x0:x0 + w] = c; A[y0:y0 + h, x0:x0 + w] = a; E[y0:y0 + h, x0:x0 + w] = e
            U = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8); col = Image.fromarray(U(C)) if solid else Image.fromarray(np.dstack([U(C), (np.clip(A, 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'); out[grp] = (S, pl, col, Image.fromarray(U(E)))
        return out
    def install(s):
        wg = kit_.write_glb
        def write_glb(path, bones, parts, quality=90):
            bi = {q[0]: i for i, q in enumerate(bones)}; ex = []
            for grp, (S, pl, col, em) in s._atlas().items():
                z = [q for q in s.sh if q[0] in pl]; o, F, UV, W = 0, [], [], []
                for n, v, nn, uv, f, wt in z:
                    x0, y0, w, h = pl[n]; UV.append(np.c_[(x0 + 1.5 + uv[:, 0] * (w - 3)) / S, (y0 + 1.5 + uv[:, 1] * (h - 3)) / S]); F.append(f + o); o += len(v); k = np.zeros((len(v), len(bones)), np.float32)
                    for q, g in wt: k[:, bi[q]] += g
                    W.append(k / np.maximum(k.sum(1, keepdims=True), 1e-6))
                ex.append(dict(name=grp, v=np.vstack([q[1] for q in z]), n=np.vstack([q[2] for q in z]), uv=np.vstack(UV), f=np.vstack(F), w=np.vstack(W), color=col, emit=em, rough=s.rough if grp == 'painted' else .8, double=True))
            print('sheets', sum(len(q['f']) for q in ex), 'tris'); wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            blend = {q['name'] for q in ex} - {'painted', *s.cut}
            for m in j['materials']:
                if m['name'] in blend: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit_.write_glb = write_glb
def whole_field():
    """Few parts with wide soft blends: ask every part for every point. The quick neighbourhoods of forge.field leave a part out at the border of a 45 mm cell, and the normals there show a small dark pit. Only for this run, no file is changed."""
    import sys, forge as f_
    old = f_.field; new = lambda A, P, cell=.045: f_._field_all(A, np.ascontiguousarray(P, np.float64))
    for m in list(sys.modules.values()):
        if getattr(m, 'field', None) is old: m.field = new
    return new
# ------------------------------------------------------------ poses by direction (rest joints J on the right side)
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def rmat(r): cx, sx, cy, sy, cz, sz = np.cos(r[0]), np.sin(r[0]), np.cos(r[1]), np.sin(r[1]), np.cos(r[2]), np.sin(r[2]); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; Q = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + Q + Q @ Q * ((1 - k) / (s_ * s_ + 1e-12))
def aim(K, n, J, dirs, side, G=None):
    """Points the bones of leg n (joints J) along dirs, whatever the body above them does. G: rotation the parent already has."""
    G = np.eye(3) if G is None else G; F = V(side, 1, 1)
    for k, d in enumerate(dirs): R = turn(G @ ((J[k + 1] - J[k]) * F), V(*d)); K.pose[f'{n}{"abcd"[k]}{"R" if side > 0 else "L"}'] = euler(R); G = R @ G
    return G
def world(K, chain, p):
    """Where a rest point ends up: chain = [(bone, its rest place)] from the root down."""
    M, t = np.eye(3), np.zeros(3)
    for n, o in chain: R = rmat(K.pose.get(n, [0, 0, 0])); c = M @ V(*o) + t; M, t = R @ M, R @ t + c - R @ c
    return M @ V(*p) + t, M
def plant(K, n, J, foot, side, chain=(), toe=(0, -1, .18)):
    """Puts the last joint of a three-bone leg on `foot`; knee keeps bending the way it does at rest."""
    F = V(side, 1, 1); a, k_, w_, t_ = [q * F for q in J]; a2, G = world(K, chain, a); la, lc, lt = np.linalg.norm(k_ - a), np.linalg.norm(w_ - k_), np.linalg.norm(t_ - w_); t2 = V(*foot); w2 = t2 - unit(V(*toe)) * lt; g = w2 - a2; r = np.linalg.norm(g) / (la + lc); lg = min(np.linalg.norm(g), (la + lc) * .998); e = unit(g); x = (la ** 2 + lg ** 2 - lc ** 2) / (2 * lg); y = np.sqrt(max(la ** 2 - x * x, 0)); o = G @ (k_ - a); o = o - e * (o @ e); k2 = a2 + e * x + unit(o) * y; print(n, side, 'reach', round(r, 3)); aim(K, n, J, [k2 - a2, w2 - k2, t2 - w2], side, G)
# ------------------------------------------------------------ after wonder(K, ...): corners of the body skin that must neither dissolve nor flow
def solid(K, where=None):
    """The one connected body skin stays whole. where(P) -> mask limits it to a part of the body (P in metres, rest shape); without it all of the skin is cleared."""
    done = K.done
    def finished(out, *a, **k):
        import scipy.sparse as sp
        from scipy.sparse.csgraph import connected_components
        from wonder import load, store, arr
        r = done(out, *a, **k); g, Vw = load(out); best = None
        for p in g['meshes'][0]['primitives']:
            if g['materials'][p['material']]['name'] != 'skin' or '_WONDER' not in p['attributes']: continue
            P = arr(g, Vw, p['attributes']['POSITION']).astype(float); f = arr(g, Vw, p['indices']).reshape(-1, 3).astype(np.int64); ix = np.unique(np.round(P * 20000).astype(np.int64), axis=0, return_inverse=True)[1].ravel(); T = ix[f]; n = int(ix.max()) + 1
            lab = connected_components(sp.coo_matrix((np.ones(2 * len(T)), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), (n, n)), False)[1]; c = lab[T[:, 0]]; big = np.bincount(c).argmax(); body = lab[ix] == big
            if best is None or (c == big).sum() > best[0]: best = ((c == big).sum(), p, body, P)
        if best is None: return r
        _, p, body, P = best; m = body if where is None else body & where(P); w = arr(g, Vw, p['attributes']['_WONDER']).astype(np.float32).copy(); hit = int((m & (w > .002).any(1)).sum()); w[m] = 0.; i = g['accessors'][p['attributes']['_WONDER']]; Vw[i['bufferView']] = w.tobytes(); i.pop('byteOffset', None); store(out, g, Vw); print('solid:', hit, 'corners of the skin cleared', flush=True); return r
    K.done = finished
