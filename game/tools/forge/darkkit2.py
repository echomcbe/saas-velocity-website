"""darkkit2.py: brushes of the dark class 06 to 12, on top of darkkit.py (which stays as it is). use2(K) first.
stroke() + strokes(): brush strokes of living ink along any line, dry at the end. smooth_tail(): a tail without corners. rows(): places on the skin in ordered rows.
rosettes(): moonlit rings painted into a coat. droplet(): a drop that hangs in the air. bones2(): weights along a chain."""
from darkkit import *
import darkkit as dk
K = None; ST = []; NS = 4
def use2(k):
    global K; K = dk.use(k); ST.clear(); return k
def arclen(C): q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; return q / q[-1]
def line(pts, n=60): C = catmull([V(*p) for p in pts], n * 4); t = arclen(C); return np.stack([np.interp(np.linspace(0, 1, n), t, C[:, i]) for i in range(3)], 1)
def smooth_tail(T, tr, n=44, k=.05, root=None):
    """replaces the corners of the library tail by one flowing line. T: points, tr: radii along it"""
    b = K.b; b.p = [q for q in b.p if not str(q[1]).startswith('tail')]; C = line(T, n); R = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(tr)), tr); m = [int(np.argmin(np.linalg.norm(C - V(*p), axis=1))) for p in T[:5]]
    bn = lambda i: f'tail{max(j for j in range(5) if m[j] <= i)}'
    for i in range(n - 1): b.cap(bn(i), C[i], C[i + 1], R[i], R[i + 1], k)
    if root: b.cap('hips', V(*root[0]), C[0], root[1], R[0], .10)
    return C, bn
def bones2(names, bi, nb, t):
    """weights along a list of bones, softly from one to the next"""
    w = np.zeros((len(t), nb), np.float32); m = len(names); x = np.clip(np.asarray(t) * m - .5, 0, m - 1); i = np.minimum(x.astype(int), max(0, m - 2)); f = np.clip(x - i, 0, 1) if m > 1 else x * 0
    for q in range(len(t)): w[q, bi[names[i[q]]]] += 1 - f[q]; w[q, bi[names[min(m - 1, i[q] + 1)]]] += f[q]
    return w
W0 = ([0, .10, .30, .60, .85, 1], [.55, .86, 1., .86, .55, .16])
def stroke(pts, w, nrm, bones, mirror=False, prof=W0, kind=None, cross=.55, m=40, twist=0., cup=.18, along=False, nc=5):
    """one stroke of the brush. pts: line, w: half width, nrm: which way its flat side looks (point or f(t)), bones: name or list along the stroke. cross: width of a second sheet across it, 0 = none"""
    C = line(pts, m) if not along else pts; m = len(C); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N = np.array([nrm(x) for x in t]) if callable(nrm) else np.tile(V(*nrm), (m, 1)); N = unit3(N - T * (N * T).sum(1, keepdims=True)); S_ = np.cross(N, T); q = twist * t; N, S_ = N * np.cos(q)[:, None] + S_ * np.sin(q)[:, None], S_ * np.cos(q)[:, None] - N * np.sin(q)[:, None]
    W = w * PchipInterpolator(*prof)(t); j = len(ST) % NS if kind is None else kind; X5 = np.linspace(-1, 1, nc)
    for a, k in ((0., 1.), (1.45, cross)):
        if k <= 0: continue
        s = S_ * np.cos(a) + N * np.sin(a); n = np.cross(T, s); v = (C[:, None] + s[:, None] * (W * k)[:, None, None] * X5[None, :, None] - n[:, None] * (W * k * cup)[:, None, None] * (X5 ** 2)[None, :, None]).reshape(-1, 3); nn = np.repeat(n, nc, 0); uv = np.stack([np.tile((j + .02 + .96 * (X5 * .5 + .5)) / NS, m), np.repeat(t * .996 + .002, nc)], 1); f = np.array([z for r in range(m - 1) for i in range(nc - 1) for o in [r * nc + i] for z in ([o, o + 1, o + nc], [o + 1, o + nc + 1, o + nc])]); g = v[f[len(f) // 2]]; f = f if np.cross(g[1] - g[0], g[2] - g[0]) @ n[m // 2] > 0 else f[:, ::-1]; ST.append((v, nn, uv, f, [bones] if isinstance(bones, str) else list(bones), mirror, np.repeat(t, nc)))
        if len(ST) % NS == 0 and kind is None: pass
def strokes(deep='#05050f', main='#14123a', rim='#6a50e0', hot='#c9b8ff', glow=.35, dry=.42, Z=1024, name='ink', strong=.97, seed=2., broad=(1., 1., 1., 1.), lst=None, thread=False, edge=1., root=0., fade=.03):
    """turns all strokes so far into one see-through part"""
    def fn(bn, bi, one, S):
        pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o, nf = [], [], [], [], [], [], 0, 0
        for a, b_, c_, d, q, mi, t in (ST if lst is None else lst):
            for k in range(2 if mi else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((nf, nf + len(d))); nf += len(d); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(bones2([pr(x) if k else x for x in q], bi, len(bn), t)); o += len(a)
        Wd = Z; y, x = np.mgrid[0:Z, 0:Wd]; cw = Wd // NS; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; u = u / .96; t = (y + .5) / Z; N3 = lambda a, b_, h_, o_=3: noise3(np.stack([a, b_, h_], -1).reshape(-1, 3), 1., o_).reshape(Z, Wd) - .5
        wob = N3(t * 5. + j * 9., 0 * t + seed, j * 2.7, 2); fq = np.array(broad)[np.minimum(j, NS - 1)]; br = N3((u + .25 * wob) * 7. * fq + j * 11., t * 1.5 + seed, j * 3.1, 3); fine = N3((u + .25 * wob) * 24. * fq + j * 5., t * 2.2, j * 1.9 + seed, 2); b_ = .5 + br * .95 + fine * .75; q = np.abs(u) + (.40 * wob + .30 * br * smooth(.1, .8, t)) / fq ** .5; th = lerp(-.35, .74, smooth(dry, 1.04, t)); a = smooth(1.0, .90, q) * smooth(th - .07, th + .07, b_) * smooth(.0, max(.05, fade), t) * smooth(1., .97, t) * strong
        if thread: a = smooth(1., .45, np.abs(u) + .25 * wob) * smooth(1., .35, t) ** .8 * smooth(.0, fade, t) * strong
        ed = smooth(.45, .96, q) * edge; c = ramp([deep, main, deep, main], np.clip(.5 + br * 1.3 + .2 * wob, 0, 1).ravel()).reshape(Z, Wd, 3); k = np.clip(ed * .85 + smooth(.50, 1., t) * .45 * smooth(-.1, .3, br + fine), 0, 1); c = mix(c, X(rim), k); c = mix(c, X(hot), np.clip(smooth(.80, 1., q) * .55 * edge + smooth(.12, .34, fine) * smooth(.35, .95, t) * .55, 0, 1)); c = mix(c, X(deep), root * smooth(.45, .0, t)); em = c * (glow * (.10 + k))[..., None]
        if thread: c = ramp([main, main, rim, hot], t.ravel()).reshape(Z, Wd, 3); em = c * (glow * smooth(.1, .8, t))[..., None]
        return dict(name=name, v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=rgba_(c, a), emit=img_(em), rough=.95, double=True, blend=True, groups=gr)
    return fn
def rows(C, ts, angles, far=.8, stag=True):
    """places (point, flow, normal) on the skin in rows round a line"""
    o = []
    for i, t in enumerate(ts):
        for k, a in enumerate(angles): q = a + (angles[1] - angles[0]) * .5 * (i % 2) if stag and len(angles) > 1 else a; o.append(K.aim(C, t, q, far))
    return o
def rosettes(L, col='#b7a2ff', core='#5a35c8', glow=.85, seed=4):
    """L: (point, flow, normal, radius, strength). Broken rings, thick on one side like a young moon, a breath of light inside"""
    g = np.random.default_rng(seed); Q = [(p, unit(T - n * (T @ n)), unit(n), r, s, g.uniform(0, 6.28), g.integers(1, 3)) for p, T, n, r, s in L]
    def fn(A, N, q, P):
        o, inn = np.zeros(len(A)), np.zeros(len(A)); wb = noise3(A, 26., 2) - .5
        for p, T, n, r, s, ph, m in Q:
            d = A - p; z = np.nonzero((np.abs(d) < r * 1.9).all(1))[0]
            if not len(z): continue
            d = d[z]; h = d @ n; S_ = np.cross(n, T); a, b_ = d @ T / 1.22, d @ S_; e = np.hypot(a, b_) / r + wb[z] * .16; an = np.arctan2(b_, a); near = smooth(r * 1.5, r * 1.0, np.abs(h)); m = m + 2; u = (an / 6.2832 + ph) % 1 * m; j = u.astype(int) % m
            rnd = lambda s0: np.modf(np.abs(np.sin((j + 1) * 12.99 + ph * 78.2 + s0) * 43758.5))[0]; e0 = .66 + .26 * rnd(1.); du = (u - np.floor(u) - .5) * 6.2832 / m * .8; k = smooth(1.12, .80, np.hypot(du / (.24 + .22 * rnd(2.)), (e - e0 + .10 * (du / .5) ** 2) / (.11 + .08 * rnd(3.)))) * (.45 + .55 * rnd(4.)) * near * s * (.14 + .86 * smooth(-.7, .8, np.cos(an - ph * 5.))); o[z] = np.maximum(o[z], k); inn[z] = np.maximum(inn[z], .16 * np.exp(-np.abs(e - .74) / .13) * smooth(.52, .66, e) * (.35 + .65 * smooth(-.8, .8, np.cos(an - ph * 5.))) * near * s)      # small eclipses: a black disc, and round it a broken crown of light, stronger on one side
        return o, inn
    memo = {}
    def get(A, N, q, P):
        if memo.get('n') is not A: memo['n'] = A; memo['r'] = fn(A, N, q, P)
        return memo['r']
    return [lambda A, N, q, P: (get(A, N, q, P)[1] * .62, core, glow * .30), lambda A, N, q, P: (get(A, N, q, P)[0], col, glow)]
def droplet(p, d, L_, r, pal, bone, mirror=False, bend=(0, 0, 0)):
    """a drop: round head towards d, fine tail behind"""
    d = unit(V(*d)); p = V(*p); b_ = V(*bend) * L_; K.hard2([p - d * L_ * .62 + b_, p - d * L_ * .25 + b_ * .25, p + d * L_ * .08, p + d * L_ * .30, p + d * L_ * .385], [r * .05, r * .42, r * 1.0, r * .72, r * .05], pal, bone, mirror, n=18, seg=12)
def dish(base, tip, w, face, cup=.42, m=18, prof=([0, .14, .38, .66, .88, 1], [.42, .80, 1., .90, .52, 0.]), bend=0., bone='head', n=11):
    """a big round ear like a dish. Colours 'earin' and 'earout'. Returns middle line, half width, direction it looks, side"""
    H, h = K.H, K.h; a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = 1 - (1 - np.linspace(0, 1, m)) ** 1.35; W = PchipInterpolator(*prof)(t) * w * H; C = a + d * (t * Le - .02)[:, None] + f * (bend * Le * t ** 2)[:, None]; X_ = np.linspace(-1, 1, n); v, tt, xx, fc = [], [], [], []
    for sd in (1, 0):
        for x in X_: dep = -cup * W * (1 - np.abs(x) ** 2.) * (1 if sd else 1.16) - (0 if sd else .012 * H * (1 - abs(x) ** 3)); v.append(C + s_[None] * (W * x)[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t * .995 + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(n - 1):
            for j in range(m - 1): q, r = (sd * n + i) * m + j, (sd * n + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[(n // 2) * (m - 1) * 2 + 8]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, bone, True)); return C, W, f, s_
def rest(bone, p):
    """from a place in the finished pose back to the resting body, for parts that hang on `bone`"""
    R, o = dk.world(bone); return R.T @ (V(*p) - o) + dk.at[bone]
def limb_to(names, target, pole):
    """bends a two-part limb (bones a, b, c) so that c lands on `target`; the middle joint points to `pole`"""
    a, b_, c = names; Rp, _ = dk.world(dk.par[a]); S0 = dk.world(a)[1]; u0, v0 = dk.at[b_] - dk.at[a], dk.at[c] - dk.at[b_]; la, lb = np.linalg.norm(u0), np.linalg.norm(v0); v = V(*target) - S0; d = min(np.linalg.norm(v), (la + lb) * .995); v = unit(v); ca = (la * la + d * d - lb * lb) / (2 * la * d); q = unit(V(*pole) - v * (V(*pole) @ v)); E_ = S0 + v * la * ca + q * la * np.sqrt(max(0, 1 - ca * ca)); Ra = dk.turn(Rp @ u0, E_ - S0); K.pose[a] = dk.eul(Ra); R1 = Ra @ Rp; K.pose[b_] = dk.eul(dk.turn(R1 @ v0, S0 + v * d - E_)); return E_
