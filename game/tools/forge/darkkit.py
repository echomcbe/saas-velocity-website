"""darkkit.py: the shared brushes of the dark class, so that a young stage needs only its own shape and its own idea.
use(K) first. lk() + grow(): fur blades that follow the skin. ear(): two pricked shells. flame() + night(): tongues of living shadow. ball(): a round thing with a picture.
fitted(): cuts a floor picture to its outline. floorshadow(): the shadow on the ground that has a will of its own (picture only, bone perch). extras(): adds see-through parts to the file.
plant(): puts a foot down after the pose. Made from creatures/dark_01.py; other classes may import it, please do not edit it without telling `dark`."""
import os, struct, json
from plans import *
import kit, hero
from eyes import alive
X = hexc; K = None; par, at = {}, {}
def use(k):
    global K, LK, SM; K = k; LK, SM = [], []; return k
class Pawed(Beast):
    def paw(s, bone, j, k=1., toes=4):
        """Long wolf paw: narrow heel, four arched toes, the middle pair leading."""
        c = V(j[0], .047 * k, j[2] + .032 * k); s.b.cap(bone, j, c, .031 * k, .036 * k, .025); s.b.ell(bone, c + V(0, -.004, .006) * k, V(.043, .034, .054) * k, .025)
        for a in (-1, -.34, .34, 1): p = c + V(a * .030, .008, .032 - .012 * a * a) * k; q = c + V(a * .042, -.022, .080 - .024 * abs(a) ** 1.5) * k; s.b.cap(bone, p, lerp(p, q, .5) + V(0, .006, 0) * k, .0200 * k, .0205 * k, .007); s.b.cap(bone, lerp(p, q, .5) + V(0, .006, 0) * k, q, .0205 * k, .0175 * k, .004); s.claws.append((bone, q + V(a * .002, .002, .013) * k, V(a * .22, -.16, 1.), k))
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77  # cell and strip in texels
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X, T[:, 2] - T[:, 0]), X)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); den = np.sqrt((np.abs((uv[i[:, 1]] - uv[i[:, 0]]) @ V(1, 0) * ((uv[i[:, 2]] - uv[i[:, 0]]) @ V(0, 1)) - (uv[i[:, 2]] - uv[i[:, 0]]) @ V(1, 0) * ((uv[i[:, 1]] - uv[i[:, 0]]) @ V(0, 1))).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); spin = PchipInterpolator([0, .16, .40, .62, .82, 1], [.04, .52, 1., .78, .38, .0]); XF = np.array([-1, -.68, -.36, 0, .36, .68, 1.]); CF = np.array([0, .60, .52, 1., .52, .60, 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.012, thick=.42, mid=None, bare=False, solo=False):
    """p, n: root on the skin and its normal. d: where the lock starts to flow, d2: where its tip points. free: part of the length that hugs the skin. solo: only on this side, not mirrored."""
    p = np.asarray(p, float); mid = (abs(p[0]) < .004 and not solo) if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid, bare, solo))
def grow(m=10):
    """Trace all locks over the skin at once and turn them into clean two-sided blades."""
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); BA = np.array([q[13] for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy()
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** np.where(BA, 2.2, 1.15) + .004)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; c_ = np.array([gaussian_filter(np.r_[2 * c_[0, a] - c_[2:0:-1, a], c_[:, a], 2 * c_[-1, a] - c_[-2:-4:-1, a]], .8)[2:-2] for a in range(3)]).T if m > 4 else c_; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B = np.cross(T, n); t = np.linspace(0, 1, m); w = (spin if q[13] else prof)(t) * W[i]
        F = (c_[:, None] + B[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2))[..., None]).reshape(-1, 3); X3 = np.array([-1, 1.]); G = (c_[:, None] + B[:, None] * (w[:, None] * X3)[..., None] + n[:, None] * (w[:, None] * (-.10 - .12 * X3 ** 2))[..., None]).reshape(-1, 3); fc = []
        for k, o, r in ((7, 0, 1), (2, len(F), 0)):
            for a in range(m - 1):
                for x in range(k - 1): j = o + a * k + x; z = [[j, j + 1, j + k], [j + 1, j + k + 1, j + k]]; fc += [y[::-1] for y in z] if r else z
        v = np.vstack([F, G]); fc = np.array(fc); a0 = v[fc[0]]; nn = np.cross(a0[1] - a0[0], a0[2] - a0[0]); fc = fc if np.dot(nn, n[0]) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.r_[np.repeat(t, 7), np.repeat(t, 2)] + 2 * K.T(q[6]), np.r_[np.tile(XF, m), np.tile(X3, m)] * .5 + .5]), 8, q[7] if not q[12] else q[7].replace('R', ''), not q[12] and not q[14]))
def ear(base, tip, w, face, cup=.42, th=.10, m=15, H=None, bone='head', droop=0., mirror=True):
    H = H or K.H; h = K.h
    a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = np.linspace(0, 1, m); W = PchipInterpolator([0, .22, .55, .82, 1], [.78, 1., .80, .40, 0.])(t) * w * H; C = a + d * (t * Le - .03)[:, None] - f * (.10 * Le * t * (1 - t) * 2)[:, None] + f * (droop * Le * t ** 2.4)[:, None] - d * (droop * .45 * Le * t ** 2.6)[:, None]; X = np.linspace(-1, 1, 9); v, tt, xx, fc = [], [], [], []
    for sd in (1, 0):
        for x in X: dep = -cup * W * (1 - np.abs(x) ** 2.2) if sd else -(cup + .30) * W * (1 - np.abs(x) ** 2.4) - .0; v.append(C + s_[None] * (W * x)[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(8):
            for j in range(m - 1): q, r = (sd * 9 + i) * m + j, (sd * 9 + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[8 * 4]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, bone, mirror)); return C, W, f, s_
img_ = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); rgba_ = lambda c, a: Image.fromarray(np.dstack([np.asarray(img_(c)), (a.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
SM = []; NC = 4
def flame(p, d, n, L_, w, bone, turn=.6, seed=0., mirror=True, tilt=0., m=18):
    """one tongue of living shadow, like ink or a cold flame: dark in the middle, violet along the edge, thin at the end. Two sheets cross in it, so that it has a body"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.6 + .30 * np.sin(t * 5.2 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.07 * L_ * np.sin(4. * t + seed * 1.7) * t)[:, None]; w_ = w * np.interp(t, [0, .22, .55, .82, 1], [.62, 1., .84, .46, .10])
    for q, k in ((tilt, 1.), (tilt + 1.25, .62)):
        S_ = np.cross(n, T) * np.cos(q) + n * np.sin(q); M_ = np.cross(T, S_); W_ = w_ * k; v = np.stack([C - S_ * W_[:, None], C + M_ * (W_ * .22)[:, None], C + S_ * W_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(SM) % NC; uv = np.stack([np.tile((j + np.array([.02, .5, .98])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for i in range(2) for a in [r * 3 + i] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); SM.append((v, nn, uv, f, bone, mirror))
def night(bn, bi, one, S, stars=3, cols=('#03030c', '#070818', '#10123c', '#2c2a86'), edge='#5a48d8', hot='#b4a8ff'):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in SM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g: one(len(a), q[0]) * (1 - g) + one(len(a), q[1]) * g)(smooth(q[2], q[3], c_[:, 1])[:, None].astype(np.float32))); o += len(a)
    cw = S // 4; Wd = cw * NC; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; N3 = lambda a, b_, h_, o_=3: noise3(np.stack([a, b_, h_], -1).reshape(-1, 3), 1., o_).reshape(S, Wd) - .5; n1 = N3(u * 1.2 + j * 7.1, t * 2.6, j * 3.3 + 0 * t); n2 = N3(u * 4.2 + j * 5.3 + 1.2 * n1, t * 1.7, j * 1.7 + 0 * t); q = np.abs(u + .55 * n1 * smooth(.05, .6, t)); lick = q + 1.4 * n2 * smooth(.12, .8, t); a = smooth(1.0, .78, lick) * smooth(.0, .12, t) * smooth(1.0, .64, t + .30 * n2) * (np.abs(u) < .97) * .92; rim = smooth(.38, .84, lick) * smooth(.04, .30, t)
    c = mix(ramp(list(cols), np.clip(t * .8 + .7 * n2, 0, 1).ravel()).reshape(S, Wd, 3), X(edge), rim * .72); c = mix(c, X(hot), smooth(.72, .95, lick) * .45 * smooth(.1, .4, t)); em = c * (.05 + .55 * rim)[..., None]; rs_ = np.random.default_rng(3)  # stars in the night
    for jj in range(NC):
        for z in range(stars): x0, y0, s0 = (jj + .5 + rs_.uniform(-.26, .26)) * cw, S * rs_.uniform(.24, .84), S / 512 * rs_.uniform(1.6, 3.0); d = np.exp(-((x - x0) ** 2 + (y - y0) ** 2) / (2 * s0 ** 2)); c = mix(c, X('#eaf2ff'), d); em = mix(em, X('#d4e4ff'), d); a = np.maximum(a, d * .95)
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='night', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
def fitted(fn, n=52, thr=.07):
    """a floor picture cut to its own outline: a see-through sheet hides the soft shadow of the studio under it, so nothing may lie where the picture is empty"""
    def g(*a):
        out = []; res = fn(*a)
        for d in (res if isinstance(res, list) else [res]):
            A = np.asarray(d['color'])[..., 3] / 255.; M = np.linalg.lstsq(np.c_[d['uv'], np.ones(len(d['uv']))], d['v'], rcond=None)[0]; S = len(A); k = lambda i: int(i * S / n); on = np.array([[A[k(i):k(i + 1) + 1, k(j):k(j + 1) + 1].max() > thr for j in range(n)] for i in range(n)]); gx, gy = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)); uv = np.c_[gx.ravel(), gy.ravel()]; v = np.c_[uv, np.ones(len(uv))] @ M
            f = np.array([t for i in range(n) for j in range(n) if on[i, j] for o in [i * (n + 1) + j] for t in ([o, o + 1, o + n + 1], [o + 1, o + n + 2, o + n + 1])]); a0 = v[f[0]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0])[1] > 0 else f[:, ::-1]; use = np.unique(f); ix = np.full(len(v), -1); ix[use] = np.arange(len(use)); f = ix[f]
            out.append({**d, 'v': v[use], 'uv': uv[use], 'n': np.tile(d['n'][:1], (len(use), 1)), 'w': np.tile(d['w'][:1], (len(use), 1)), 'f': f, 'groups': [(0, len(f))]})
        return out if isinstance(res, list) else out[0]
    return g
def Rm(p, y, r): return rot(np.degrees(p)) * 0 + (lambda cx, sx, cy, sy, cz, sz: np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy.real]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))(np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r))
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_ = np.linalg.norm(v); w = a @ c; k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + k + k @ k * ((1 - w) / max(s_ * s_, 1e-12))
def ready():
    """call when all bones are there, before plant()"""
    par.update({q[0]: q[1] for q in K.b.bones}); at.update({q[0]: q[2] for q in K.b.bones})
def world(n):  # rotation and position of a bone after the pose so far
    ch = []; 
    while n: ch.append(n); n = par[n]
    R, p = np.eye(3), None
    for m in ch[::-1]: p = at[m] if p is None else p + R @ (at[m] - at[pm]); R = Rm(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return R, p
def plant(leg, sd, dz=0., dx=0., up=0., tip=0.):
    """Put a foot down dz ahead of its rest place; tip: heel up (radians) with the toes on the ground; up: lifted into the air."""
    m = V(1 if sd == 'R' else -1, 1, 1); J = (K.fr if leg == 'f' else K.bk); A0, B0, C0 = [q * m for q in J[:3]]; toe = V(J[3][0], .0, J[3][2] + .13) * m; F = Rm(tip, 0, 0); W = toe + F @ (C0 - toe) + V(dx, up, dz); Rp, _ = world('chest' if leg == 'f' else 'hips'); S0 = world(leg + 'a' + sd)[1]; la, lb = np.linalg.norm(B0 - A0), np.linalg.norm(C0 - B0); v = W - S0; d = min(np.linalg.norm(v), (la + lb) * .995); v = unit(v); ca = (la * la + d * d - lb * lb) / (2 * la * d); pole = Rp @ (B0 - A0); pole = unit(pole - v * (pole @ v)); E = S0 + v * la * ca + pole * la * np.sqrt(max(0, 1 - ca * ca)); Ra = turn(Rp @ (B0 - A0), E - S0); K.pose[leg + 'a' + sd] = eul(Ra); R1 = Ra @ Rp; Rb = turn(R1 @ (C0 - B0), S0 + v * d - E); K.pose[leg + 'b' + sd] = eul(Rb); K.pose[leg + 'c' + sd] = eul(F @ (Rb @ R1).T)
def ball(name, c0, r, bone, paint, Z=256, n=20, m=36, rough=.9):
    """a round thing with a picture. paint(D) gets directions (N, 3) and returns colour and glow (N, 3)"""
    a, q = np.linspace(-np.pi / 2, np.pi / 2, n), np.linspace(0, 2 * np.pi, m + 1); d = np.stack([np.outer(np.cos(a), np.sin(q)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.cos(q))], 2).reshape(-1, 3); uv = np.stack([np.tile(np.linspace(0, 1, m + 1), n), np.repeat(np.linspace(0, 1, n), m + 1)], 1); f = np.array([z for i in range(n - 1) for j in range(m) for z in ([i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j])]); f = f[np.linalg.norm(np.cross(d[f[:, 1]] - d[f[:, 0]], d[f[:, 2]] - d[f[:, 0]]), axis=1) > 1e-8]; a0 = d[f[len(f) // 2]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ a0.mean(0) > 0 else f[:, ::-1]
    gy, gx = np.mgrid[0:Z, 0:Z]; A, Q = ((gy + .5) / Z - .5) * np.pi, (gx + .5) / Z * 2 * np.pi; c, e = paint(np.stack([np.cos(A) * np.sin(Q), np.sin(A), np.cos(A) * np.cos(Q)], -1).reshape(-1, 3))
    return lambda bn, bi, one, S: dict(name=name, v=d * r + V(*c0), n=d, uv=uv, f=f, w=one(len(d), bone), color=img_(c.reshape(Z, Z, 3)), emit=img_(e.reshape(Z, Z, 3)), rough=rough)
def disc(name, c0, r, bone, paint, axis=(0, 0, 1), Z=512, up=(0, 1, 0)):
    """a flat round light that faces `axis`. paint(x, y) with x, y -1..1 returns colour, glow and alpha as pictures; alpha has to be 0 at the edge"""
    ax = unit(V(*axis)); u_ = unit(V(*up) - ax * (V(*up) @ ax)); rx = np.cross(u_, ax); q = np.linspace(-1, 1, 5); v = np.array([V(*c0) + rx * x * r + u_ * y * r for y in q for x in q]); uv = np.array([((x + 1) / 2, (y + 1) / 2) for y in q for x in q]); f = np.array([z for i in range(4) for k in range(4) for z in ([i * 5 + k, i * 5 + k + 1, (i + 1) * 5 + k], [i * 5 + k + 1, (i + 1) * 5 + k + 1, (i + 1) * 5 + k])]); a0 = v[f[0]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ ax > 0 else f[:, ::-1]
    gy, gx = np.mgrid[0:Z, 0:Z]; c, e, a = paint((gx + .5) / Z * 2 - 1, (gy + .5) / Z * 2 - 1)
    return lambda bn, bi, one, S: dict(name=name, v=v, n=np.tile(ax, (len(v), 1)), uv=uv, f=f, w=one(len(v), bone), color=rgba_(c, a), emit=img_(e), rough=1., double=True, blend=True, groups=[(0, len(f))])
def risen(pose, haz=42., size=1.2, right=.5, back=.6, eyes=None, half=(-1.2, 1.2), fade=(.10, .40), strong=.95, skip=None, smoke=1., stars=18, warp=None, Z=720, seed=8):
    """the living shadow behind it, for the picture (bone perch): its own body in another pose, out of dark violet night with a violet rim, burning upwards at the edge, gone before it reaches the floor.
    right, back: where it stands, in metres from the creature. eyes: (x, y, z, half width, half height) in head units. skip(v): True for what the shadow does not have. fade: heights where the legs dissolve. warp(v): changes the resting body first"""
    def fn(bn, bi, one, S):
        a_ = np.radians(haz); vw, rt = V(np.sin(a_), 0, np.cos(a_)), V(np.cos(a_), 0, -np.sin(a_)); keep = dict(K.pose); LO, HI = half; ctr = rt * right - vw * back; K.pose = dict(pose); WD = {q: world(q) for q in bn if q in par}; P_, N_, F_, o = [], [], [], 0
        for d in K.BODY:
            if d['name'] not in ('skin', 'hard'): continue
            R9 = np.stack([WD.get(q, (np.eye(3), np.zeros(3)))[0] for q in bn]); p9 = np.stack([WD[q][1] - WD[q][0] @ at[q] if q in WD else np.zeros(3) for q in bn]); w = d['w'] / d['w'].sum(1, keepdims=True); M9 = np.einsum('ij,jkl->ikl', w, R9); v0 = warp(d['v'].copy()) if warp else d['v']; f = d['f']
            if skip is not None: f = f[~skip(d['v'])[f].any(1)]
            P_.append(np.einsum('ikl,il->ik', M9, v0) + w @ p9); N_.append(unit3(np.einsum('ikl,il->ik', M9, d['n']))); F_.append(f + o); o += len(v0)
        P, N, F = np.vstack(P_), np.vstack(N_), np.vstack(F_); r_ = np.random.default_rng(1); ar = np.linalg.norm(np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]), axis=1); j = r_.choice(len(F), 1600000, p=ar / ar.sum()); u1, u2 = r_.random(len(j)), r_.random(len(j)); fl = u1 + u2 > 1; u1[fl], u2[fl] = 1 - u1[fl], 1 - u2[fl]; pick = lambda A: A[F[j, 0]] * (1 - u1 - u2)[:, None] + A[F[j, 1]] * u1[:, None] + A[F[j, 2]] * u2[:, None]; q, m = pick(P), pick(N)
        gx, gy = ((q @ rt - LO) / (HI - LO) * Z).astype(int), (q[:, 1] / (HI - LO) * Z).astype(int); ok = (gx >= 0) & (gx < Z) & (gy >= 0) & (gy < Z); dp = q @ vw; o_ = np.argsort(dp[ok]); im = np.zeros((Z, Z, 5)); im[gy[ok][o_], gx[ok][o_]] = np.c_[unit3(m[ok][o_]), np.ones(len(o_)), dp[ok][o_]]; on = im[..., 3] > 0; dz = np.where(on, im[..., 4], -9.); step = np.max([np.roll(dz, q_, ax) - dz for q_, ax in ((2, 0), (-2, 0), (2, 1), (-2, 1))], 0); k_ = (HI - LO) / 3.3; cont = gaussian_filter(smooth(.05 * k_, .13 * k_, step) * on, 1.1)
        cov = gaussian_filter(im[..., 3], 1.6); nr = np.stack([gaussian_filter(im[..., i], 2.2) for i in range(3)], -1) / np.maximum(gaussian_filter(im[..., 3], 2.2), .02)[..., None]; fac = np.clip(np.abs(nr @ vw), 0, 1); yy, xx = np.mgrid[0:Z, 0:Z]; Y, X_ = (yy + .5) / Z * (HI - LO), (xx + .5) / Z * (HI - LO) + LO; N3 = lambda a, b_, c_, o=3: noise3(np.stack([a, b_, c_ + 0 * a], -1).reshape(-1, 3), 1., o).reshape(Z, Z); n1, n2 = N3((X_ * 8. - Y * 3.6) / k_, (Y * 2.2 + X_) / k_, 1.), N3((X_ * 17. - Y * 7.) / k_, Y * 4. / k_, 5., 2); lk_ = .65 * n1 + .35 * n2; sm = cov.copy(); Rh, ph = world('head'); hc_ = ph + Rh @ (K.hc - at['head']); calm = smooth(.22 * K.H / .5, .40 * K.H / .5, np.hypot(X_ - hc_ @ rt, (Y - hc_[1]) * .85))
        for k in range(1, 27): e_ = k / 27.; sm = np.maximum(sm, np.roll(np.roll(cov, int(k * 3. * smoke), 0), int(k * 1.5 * smoke), 1) * (1 - e_) ** 1.1 * smooth(.36 + .22 * e_, .50 + .22 * e_, lk_) * (.06 + .94 * calm))
        sm = gaussian_filter(sm, 1.3); key = np.clip(nr @ unit(vw * .35 - rt * .75 + V(0, .70, 0)), 0, 1); rim = (1 - fac) ** 1.5 * cov; edge = np.exp(-((sm - .42) / .20) ** 2); c = ramp(['#04030e', '#0e0a2c', '#2a1f74', '#5443c0', '#9d8ff6'], np.clip(.12 + .42 * rim + .46 * key ** 2.2 * cov + .10 * (n1 - .5), 0, 1).ravel()).reshape(Z, Z, 3); c = mix(c, X('#5b48d6'), np.clip(edge * .60 + cont * .55, 0, .85)); em = c * (.18 + .55 * edge + .45 * rim + .45 * cont)[..., None]; a = smooth(.10, .70, sm) * strong * smooth(fade[0], fade[1], Y + .5 * (fade[1] - fade[0]) * (n1 - .5)); rs = np.random.default_rng(seed); iy, ix = np.nonzero((cov > .97) & (Y > fade[1])); st = np.zeros((Z, Z))
        for i in rs.choice(len(iy), stars, replace=False): s0 = rs.uniform(.7, 1.6); y0, x0 = iy[i], ix[i]; w_ = slice(max(0, y0 - 9), y0 + 10), slice(max(0, x0 - 9), x0 + 10); st[w_] = np.maximum(st[w_], np.exp(-((yy[w_] - y0) ** 2 + (xx[w_] - x0) ** 2) / (2 * s0 ** 2)) * rs.uniform(.5, 1.))
        c = mix(c, X('#dfe8ff'), st); em = mix(em, X('#c8d8ff'), st)
        for sx in (1, -1) if eyes else ():
            ex_, ey_, ez_, ew, eh = eyes; e_ = ph + Rh @ (K.h(ex_ * sx, ey_, ez_) - at['head']); si, up_ = Rh @ V(sx, 0, 0), Rh @ V(0, 1, 0)
            if (Rh @ unit(V(.55 * sx, .04, .84))) @ vw < .10: continue
            ax_ = V(si @ rt, si[1], 0)[:2]; ln = np.linalg.norm(ax_); ax_ = ax_ / ln; dx, dy = (X_ - e_ @ rt) * ax_[0] + (Y - e_[1]) * ax_[1], -(X_ - e_ @ rt) * ax_[1] + (Y - e_[1]) * ax_[0]; d = np.hypot(dx / (ew * min(1., ln + .2)), dy / eh); k = smooth(1.12, .80, d); h_ = np.exp(-(np.maximum(d - 1, 0) / .55) ** 1.4) * (1 - k); c = mix(c, X('#7fb4ff'), h_ * .42); em = mix(em, X('#6ea8ff') * .55, h_ * .5); ir = np.clip(.5 + .5 * dy / eh, 0, 1); c = mix(c, mix(X('#eef6ff'), X('#9fc4ff'), ir), k); em = mix(em, mix(X('#dcebff'), X('#7fa8f0'), ir) * .8, k); a = np.maximum(a, k)
        v = np.array([ctr + rt * (LO + (HI - LO) * p) * size + V(0, (HI - LO) * q_ * size, 0) for q_ in (0, 1) for p in (0, 1)]); f = np.array([[0, 1, 2], [1, 3, 2]]); f = f if np.cross(v[1] - v[0], v[2] - v[0]) @ vw > 0 else f[:, ::-1]; K.pose = keep; d = dict(name='risen', v=v, n=np.tile(vw, (4, 1)), uv=np.array([(p, q_) for q_ in (0, 1) for p in (0, 1)], float), f=f, w=one(4, 'perch'), color=rgba_(c, a), emit=img_(em), rough=1., double=True, blend=True, groups=[(0, 2)]); A = np.asarray(d['color'])[..., 3] / 255.
        xr, yr = np.nonzero((A > .02).any(0))[0], np.nonzero((A > .02).any(1))[0]; x0, x1, y0, y1 = xr[0] / Z, (xr[-1] + 1) / Z, yr[0] / Z, (yr[-1] + 1) / Z; uv = np.array([(p, q_) for q_ in (y0, y1) for p in (x0, x1)]); d['uv'] = uv; d['v'] = np.array([ctr + rt * (LO + (HI - LO) * p) * size + V(0, (HI - LO) * q_ * size, 0) for p, q_ in uv]); return d
    return fn
def extras(parts):
    """more parts for the file: functions (bn, bi, one, S) -> dict or list of dicts; those with blend=True become see-through"""
    K.extra = parts; _wg = kit.write_glb
    def write_glb(path, bones, body, quality=90):
        bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); K.BODY = list(body); ex = sum([q if isinstance(q, list) else [q] for q in (g(bn, bi, one, 512) for g in K.extra)], []); see = {q['name'] for q in ex if q.get('blend')}; _wg(path, bones, body + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
        for m in j['materials']:
            if m['name'] in see: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85
        j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
    kit.write_glb = write_glb
def cloth(name, P, uvw, paint, w, thick=.005, Z=512, seams=(), rough=.75):
    """a thin cloth or wing skin from a grid of points P (n, m, 3) with an outside and an inside. uvw: values (n, m, k) handed to paint(side, values, points) -> colour, height, glow. w: weights (n, m, bones)"""
    n, m = P.shape[:2]; du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); N = unit3(np.cross(du, dv).reshape(-1, 3)); c = P.reshape(-1, 3).mean(0); V_, F_, UV, A9 = [], [], [], []; f = np.array([z for i in range(n - 1) for j in range(m - 1) for z in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j])]); p = P.reshape(-1, 3); g = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]); f = f if (g * N[f].mean(1)).sum() > 0 else f[:, ::-1]
    ed = np.minimum(np.minimum(np.arange(n), np.arange(n)[::-1])[:, None], np.minimum(np.arange(m), np.arange(m)[::-1])[None]).reshape(-1); t_ = thick * smooth(-.5, 1.5, ed)[:, None]; gx, gy = np.meshgrid(np.linspace(.01, .99, n), np.linspace(.01, .49, m), indexing='ij'); val = uvw.reshape(n * m, -1); k = n * m
    v = np.vstack([p + N * t_, p - N * t_]); nn = np.vstack([N, -N]); uv = np.vstack([np.c_[gx.ravel(), gy.ravel()], np.c_[gx.ravel(), gy.ravel() + .5]]); ff = np.vstack([f, f[:, ::-1] + k]); O, MK = kit.raster(uv, ff.astype(np.int64), np.c_[v, np.vstack([val, val]), np.r_[np.ones(k), -np.ones(k)]].astype(np.float32), Z * 2); M = MK.astype(bool); q = O[M].astype(float); col, hm, em = paint(q[:, -1], q[:, 3:-1], q[:, :3]); H_ = np.zeros((Z * 2, Z * 2)); H_[M] = hm
    def im(a_): z = np.zeros((Z * 2, Z * 2, 3)); z[M] = a_; return img_(kit.bleed(z, MK))
    nO, _ = kit.raster(uv, ff.astype(np.int64), nn.astype(np.float32), Z * 2); nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], nO, MK), MK) * .5 + .5) * 255 + .5).clip(0, 255).astype(np.uint8)); w2 = w.reshape(k, -1).astype(np.float32); return dict(name=name, v=v, n=nn, uv=uv, f=ff, w=np.vstack([w2, w2]), color=im(col), emit=im(em), normal=nm, rough=rough, double=True)
def smoke_mask(a, b_, k=1.):
    """for wonder(shed=, flow=): the part of the flames between a and b_ along their length"""
    P = np.vstack([q[0] for q in SM]); T = cKDTree(np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)); s_ = np.concatenate([q[2][:, 1] for q in SM])
    def f(A, N, q, P): d, i = T.query(A); return k * (d < .003) * smooth(a, b_, s_[i]), '#000000', 0.
    return f
def facefur(nose, keep, comb, lo, hi, L=(.010, .024), gap=(.0050, .0072), width=.18, lift=.03, sag=.01, reach=(.02, .22), rim=.075, mouth=.010, tint=None, mixt=(.30, .38), m=2, sway=.10, seed=77, name='facefur', bone=None):
    """Short fur as real blades over a face, so that brow, cheeks and muzzle are never bare and smooth. Call after K.freeze() and K.look(), before K._hard is wrapped again.
    nose: point from which the fur runs. keep(P, N, q) -> where it grows (q: head coordinates). comb(P, N, q) -> direction, added to 'away from the nose'. L, gap: near the nose and far from it. rim: free edge round the eyes in eye sizes.
    mouth: free strip along the split of the mouth in head sizes (None: this head has no mouth line). tint: colours root to tip that are mixed in by mixt (at the root, more towards the tip). Blades take the painted colour of the place, so marks keep their shape."""
    from fairykit import pelt
    K.pal(name, ['#808080', '#ffffff']); NO = V(*nose); far_ = lambda P: smooth(reach[0], reach[1], np.linalg.norm(P - NO, axis=1)); un = lambda v: v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
    def ok(P, N):
        q = K.hp(P); o = np.asarray(keep(P, N, q), bool)
        if mouth and getattr(K, 'my', None) is not None: o &= (np.abs(P[:, 1] - K.my(P)) > mouth * K.H) | (q[:, 2] < .10)
        for e in K.dec: d = P - e['o']; o &= ~((poly(d @ e['u'] / e['z'], d @ e['v'] / e['z'], e['shape']) < rim) & (np.abs(d @ e['d']) < 1.1 * e['z']))
        return o
    bone = bone or (lambda P, N, q: np.where((P[:, 1] < K.my(P)) & (q[:, 2] > .02), 'jaw', 'head') if getattr(K, 'my', None) is not None else np.full(len(P), 'head')); n0 = len(K.parts)
    pelt(K, lo, hi, ok, lambda P, N: un(P - NO) + comb(P, N, K.hp(P)), lambda P, N: lerp(L[0], L[1], far_(P)), lambda P, N: lerp(gap[0], gap[1], far_(P)), lambda P, N: bone(P, N, K.hp(P)), lambda P, N: np.full(len(P), name), lift=lift, width=width, sag=sag, m=m, sway=sway, seed=seed, n0=130000, name=name)
    BV, BR = [], []
    for (v_, f_, _s), _k, _b, _m in K.parts[n0:]:
        q_ = v_.reshape(-1, m, 3, 3); g_ = np.concatenate([lerp(q_[:, a], q_[:, a + 1], k) for a in range(m - 1) for k in (.0, .35, .7)] + [q_[:, m - 1]], 1); BV.append(g_.reshape(-1, 3)); BR.append(np.repeat(q_[:, 0].mean(1), g_.shape[1], 0))
    BV, BR = cKDTree(np.vstack(BV)), np.vstack(BR); hd = K._hard
    def hard(k, P, sv, N, ed):
        c, hm, r, e_ = hd(k, P, sv, N, ed); i = np.floor(sv / 2 + 1e-4).astype(int); z = i == K.pi[name]
        if z.any():
            Pz, T, x1 = P[z], np.clip(sv - 2 * i, 0, 1)[z], np.clip(K.sidev, 0, 1)[z]; Rt = BR[BV.query(np.c_[np.abs(Pz[:, 0]), Pz[:, 1:]])[1]] * np.c_[np.where(Pz[:, 0] < 0, -1., 1.), np.ones((len(Pz), 2))]; cs, _, _, es = K._skin(Pz, grads(K.base, Rt)); id_ = (np.sin(np.round(np.abs(Rt), 5) @ V(1291., 783., 377.)) * 43758.5453) % 1; st_ = .5 + .5 * np.cos(x1 * 9. + id_ * 6); q = cs if tint is None else mix(cs, ramp(tint, T), mixt[0] + mixt[1] * T)
            c[z] = q * ((.78 + .32 * smooth(0, .9, T)) * (.92 + .16 * id_) * (1 - .12 * (1 - st_)))[:, None]; e_[z] = es * .6; hm[z] = .0010 * st_; r[z] = .86
        return c, hm, r, e_
    K._hard = hard
