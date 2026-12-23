"""Wear: clothes over the body of a Folk. Every garment is a soft shape (turned torso forms, sleeves, folds) with its own painter.
All cloth, leather and metal of a person share one picture (bucket 'cloth'); hands and face are in 'skin'."""
from hair import *
from scipy.interpolate import PchipInterpolator
C_ = lambda c: hexc(c) if isinstance(c, str) else np.asarray(c, float)
BUILDS = {  # shoulder x, chest half width, waist, hip, depth, limb, belly, hip joint x
    'medium': dict(sh=.165, ch=.150, wa=.122, hi=.146, dp=1.00, limb=1.00, belly=0.), 'slim': dict(sh=.156, ch=.138, wa=.110, hi=.136, dp=.93, limb=.90, belly=0.),
    'broad': dict(sh=.186, ch=.172, wa=.146, hi=.158, dp=1.12, limb=1.18, belly=.012), 'round': dict(sh=.168, ch=.164, wa=.182, hi=.182, dp=1.18, limb=1.12, belly=.060),
    'woman': dict(sh=.150, ch=.138, wa=.106, hi=.152, dp=.95, limb=.90, belly=0., bust=.018), 'old': dict(sh=.152, ch=.140, wa=.132, hi=.146, dp=1.02, limb=.92, belly=.020)}
class Mix:
    """Garment = parts melted together, minus cuts, plus folds. Knows which body part each region follows."""
    def __init__(s, k=.02): s.op, s.gn, s.fo, s.k = [], [], [], k
    def add(s, f, g='torso', k=None):
        if g not in s.gn: s.gn.append(g)
        s.op.append((1, f, g, s.k if k is None else k)); return s
    def cut(s, f, k=.006): s.op.append((-1, f, None, k)); return s
    def also(s, f): s.fo.append(f); return s
    def __call__(s, P):
        P = np.atleast_2d(P); d = None
        for o, f, g, k in s.op: e = f(P); d = e if d is None else smin(d, e, k) if o > 0 else smax(d, -e, k)
        for f in s.fo: d = d - f(P)
        return d
    def groups(s, P):
        G = np.full((len(P), len(s.gn)), 9.)
        for o, f, g, k in s.op:
            if o > 0: j = s.gn.index(g); G[:, j] = np.minimum(G[:, j], f(P))
        return G
def loft(T, n=2.3, k=.012, flat=0.):
    """Turned form. T rows: y, half width, half depth, z middle (and optional roundness)."""
    T = np.array(sorted(T), float); y = T[:, 0]; F = [PchipInterpolator(y, T[:, i], extrapolate=False) for i in range(1, T.shape[1])]
    def f(P):
        q = np.clip(P[:, 1], y[0], y[-1]); w, d, z = F[0](q), F[1](q), F[2](q); m = F[3](q) if len(F) > 3 else n; r = (np.abs(P[:, 0] / w) ** m + np.abs((P[:, 2] - z) / d) ** m) ** (1 / m); e = (r - 1) * np.minimum(w, d) * .92; c = np.maximum(y[0] - P[:, 1], P[:, 1] - y[-1]); return smax(e, c, k)
    f.at = lambda q: tuple(float(g(np.clip(q, y[0], y[-1]))) for g in F); f.T = T; return f
class Wear(Hair):
    def __init__(s, name, build='medium', kid=0., **k):
        b = s.b = {**BUILDS[build], 'bust': 0., **k.pop('body', {})}; s.build_ = build; k.setdefault('sh', b['sh']); k.setdefault('hip', .088 + (b['hi'] - .146) * .4); k.setdefault('legw', .106 + (b['hi'] - .146) * .3); super().__init__(name, **k); s.mats.setdefault('cloth', dict(size=2048, rough=1.)); s.layers = []
    # ---------------------------------------------------------------- body forms every garment is measured from
    def torso(s, e=0., y0=.86, y1=1.405, rows=(), drop=0.):
        """The trunk grown by e. rows: extra or replaced rows (y, w, d, z)."""
        b = s.b; D = b['dp']; T = {.86: (b['hi'] * .99, .112 * D, -.006), .94: (b['hi'], .116 * D, -.006), 1.02: (lerp(b['hi'], b['wa'], .62), .104 * D + b['belly'] * .8, b['belly'] * .55 + .000), 1.09: (b['wa'], .098 * D + b['belly'], b['belly'] * .62 + .002), 1.18: (lerp(b['wa'], b['ch'], .72), .106 * D + b['belly'] * .45 + b['bust'] * .6, b['belly'] * .25 + b['bust'] * .5 - .002), 1.265: (b['ch'] + .012, .112 * D + b['bust'] * .7, -.008 + b['bust'] * .6), 1.325: (b['ch'] + .008, .098 * D, -.018), 1.365: (b['sh'] * .74, .078 * D, -.026), 1.395: (b['sh'] * .50, .064, -.028), 1.425: (.062, .054, -.024)}
        R = [(y, w + e, d + e, z) for y, (w, d, z) in T.items() if y0 + .015 < y < y1 - .008]; at = lambda q, i: float(np.interp(q, sorted(T), [T[y][i] for y in sorted(T)])); R += [(q, at(q, 0) + e, at(q, 1) + e, at(q, 2)) for q in (y0, y1)]; o = {r[0]: r for r in R}; o.update({r[0]: r for r in rows}); return loft(o.values())
    def sleeve(s, r0=.060, r1=.047, r2=.042, end=.94, k=.03, cap=.066, drop=0.):
        """Shoulder to wrist. end: 1 = wrist, .5 = elbow is at arm share .53."""
        L1, L2 = np.linalg.norm(s.E - s.S), np.linalg.norm(s.W - s.E); m = s.b['limb']; u = end * (L1 + L2); B = Sdf(g='arm', k=.02); B.ell(s.S + V(-.012, -.004, 0), np.array([.066, .064, .066]) * cap / .066 * (1 + (m - 1) * .5), .02); q = s.S - V(.020, -.012, 0)
        if u <= L1: B.cap(q, lerp(s.S, s.E, u / L1), r0 * m, lerp(r0, r1, u / L1) * m, .025)
        else: B.cap(q, s.E, r0 * m, r1 * m, .025); B.cap(s.E, lerp(s.E, s.W, (u - L1) / L2), r1 * m, r2 * m, .02)
        return B
    def armt(s, P):
        """Length along the arm in metres from the shoulder, distance from its axis and the angle round it (0 = front)."""
        Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; L1 = np.linalg.norm(s.E - s.S); o = []
        for a, b, l0 in ((s.S, s.E, 0), (s.E, s.W, L1)): d = b - a; L = np.linalg.norm(d); d = d / L; t = (Q - a) @ d; c = np.clip(t, -.2 if l0 == 0 else 0, L if l0 == 0 else L + .1); r = Q - a - c[:, None] * d; o.append((l0 + t, np.linalg.norm(r, axis=1), np.arctan2(r[:, 0], r[:, 2])))
        k = o[1][1] < o[0][1]; return tuple(np.where(k, o[1][i], o[0][i]) for i in range(3))
    def legt(s, P):
        Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; y = P[:, 1]; ax = np.stack([np.interp(-y, [-s.Hj[1], -s.K[1], -s.A[1]], [p[i] for p in (s.Hj, s.K, s.A)]) for i in (0, 2)], 1); d = np.stack([Q[:, 0] - ax[:, 0], Q[:, 2] - ax[:, 1]], 1); return y, np.linalg.norm(d, axis=1), np.arctan2(d[:, 0], d[:, 1])
    # ---------------------------------------------------------------- folds
    def elbow_folds(s, amp=.0045, at=None, wl=.021, width=.050, seed=1.):
        c = np.linalg.norm(s.E - s.S) if at is None else at
        def f(P): t, r, a = s.armt(P); n = noise3(P + seed, 14., 2) - .5; x = t - c; near = r < .10; return near * amp * np.exp(-(x / width) ** 2) * np.sin((x + n * .030 + .010 * np.cos(a)) / wl * 2 * np.pi) * (.45 + .55 * np.cos(a * .5) ** 2)
        return f
    def leg_folds(s, y, amp=.005, wl=.026, width=.055, seed=2., back=.5):
        def f(P): _, r, a = s.legt(P); n = noise3(P + seed, 11., 2) - .5; x = P[:, 1] - y; return amp * np.exp(-(x / width) ** 2) * np.sin((x + n * .035 + .010 * np.cos(a * 1.)) / wl * 2 * np.pi) * lerp(1., .5 + .5 * -np.cos(a), back)
        return f
    def pleats(s, y0, y1, n, amp, seed=3., sharp=1.5, zc=-.005):
        """Folds that hang down: they grow from y0 to y1."""
        def f(P): a = np.arctan2(P[:, 0], P[:, 2] - zc); q = noise3(P * V(1, .35, 1) + seed, 7., 2) - .5; w = .5 + .5 * np.cos(a * n + q * 4.); return amp * smooth(y0, y1, P[:, 1]) * (w ** sharp - .4)
        return f
    def gather(s, y, amp=.004, n=26, width=.035, seed=4., zc=-.005):
        def f(P): a = np.arctan2(P[:, 0], P[:, 2] - zc); q = noise3(P + seed, 9., 2) - .5; return amp * np.exp(-((P[:, 1] - y) / width) ** 2) * np.sin(a * n + q * 7)
        return f
    # ---------------------------------------------------------------- garments
    def garment(s, m, paint, lo, hi, tris, res=.0042, tex=1., node='body', w=None, keep=None, mat='cloth', wd=.014, name=None):
        P_ = s.solid(mat, m, lo, hi, res, tris, w or (lambda P: s.weigh(P, m.groups(P), m.gn, wd)), paint, tex, node, keep=keep); ar = [i for i, n in enumerate(m.gn) if n.startswith(('arm', 'fb', 'fc'))]; dn = s.dense; s.dense = None
        if len(ar) == len(m.gn): dn.arm = np.full((2, 2, 2), -9., np.float32)
        elif ar: rs = [i for i in range(len(m.gn)) if i not in ar]; dn.sleeves(lambda P: (lambda G: G[:, ar].min(1) - G[:, rs].min(1))(m.groups(P)))
        s.layers.append(dn); return P_
    def hull(s, P): return np.min([m.hull(P) if hasattr(m, 'hull') else m(P) for m in s.layers], 0)
    def trousers(s, paint, ease=.0, r=(.086, .064, .050), y1=1.02, y0=.10, tris=2200, folds=1., flare=0., low=None, keep=None, knee=0.):
        b = s.b; m = Mix(.03); L = b['limb'] ** .7; B = Sdf(g='leg', k=.022); r0, r1, r2 = [q * L + ease for q in r]; B.cap(s.Hj + V(.002, -.005, -.004), s.K, r0, r1, .02); end = s.K + (s.A - s.K) * ((s.K[1] - y0) / (s.K[1] - s.A[1])); B.cap(s.K, end, r1, r2 + flare, .018); B.ell(s.K + V(0, .004, .012), [r1 * .92, .055, r1 * .92], .02); B.ell(lerp(s.K, s.A, .30) + V(.004, 0, -.018), [r1 * .85, .10, r1 * .85], .02)
        m.add(B, 'leg'); m.add(s.torso(ease + .004, .90, y1), 'hips', .035); m.also(s.leg_folds(s.K[1], .0045 * folds)); m.also(s.leg_folds(s.Hj[1] - .075, .0040 * folds, .030, .05, 5., 0.)); low and m.also(s.leg_folds(low, .0060 * folds, .024, .045, 7., 0.)); s.legm = m; X = s.legw + .13
        if y0 > .12: m.cut(lambda P: P[:, 1] - y0, .006)
        return s.garment(m, paint, (-X, y0 - .03, -.17), (X, y1 + .02, .19), tris, keep=keep)
    def boots(s, paint, top=.36, r=.060, tris=2400, cuff=.012, cuffh=.050, toe=1., sole=.022, slouch=1., heel=.010, tex=1.1):
        """Sturdy boots with a real sole, a toe cap and a turned-down cuff."""
        ax, ay, az = s.A; yaw = np.radians(8); fw = V(np.sin(yaw), 0, np.cos(yaw)); sd = V(np.cos(yaw), 0, -np.sin(yaw)); R = np.stack([sd, V(0, 1, 0), fw], 1); g = lambda x, y, z: V(ax, 0, az) + sd * x + V(0, y, 0) + fw * z; m = Mix(.02); L = s.b['limb'] ** .6; B = Sdf(g='leg', k=.022); t = lerp(s.A, s.K, (top - ay) / (s.K[1] - ay))
        B.cap(s.A + V(0, .012, .0), t, .047 * L, r * L, .02); B.ell(lerp(s.A, s.K, .55) + V(.002, 0, -.014), [r * .92 * L, .095, r * .92 * L], .02); F = Sdf(g='bc', k=.022); F.ell(g(0, .048, -.030), [.042 * L ** .5, .050, .050], .02, R); F.cap(g(0, .086, .008), g(.003, .052, .085), .044 * L ** .5, .042, .025); F.ell(g(.006, .043, .098), np.array([.050, .036, .062]) * toe, .022, R); F.cap(g(0, .046, -.02), g(.004, .042, .08), .042, .046, .02)
        O = Sdf(g='bc', k=.012); O.slab(g(0, sole * .5, -.040), g(.004, sole * .5, .040), .047, .049, V(0, 1, 0), .30, .01); O.slab(g(.004, sole * .5, .040), g(.007, sole * .5, .108), .049, .0545 * toe, V(0, 1, 0), .27, .01); s.solef = O; fl = lambda P: P[:, 1] - 0.
        m.add(B, 'leg'); m.add(F, 'bc'); m.cut(lambda P: P[:, 1] - sole * .55, .003); O2 = lambda P: smax(O(np.c_[np.abs(P[:, 0]), P[:, 1:]]) - .004, np.maximum(-P[:, 1], P[:, 1] - sole), .004); m.add(O2, 'bc', .002)
        if cuff: U = Sdf(g='leg', k=.008); a, b_ = t, lerp(t, s.A, cuffh / np.linalg.norm(t - s.A)); U.cap(a, b_, r * L + cuff * .5, r * L + cuff, .006); lim = lambda P: smax(U(np.c_[np.abs(P[:, 0]), P[:, 1:]]), np.abs(P[:, 1] - (top - cuffh * .5)) - cuffh * .5, .008); m.add(lim, 'leg', .003)
        m.also(s.leg_folds(ay + .055, .0042 * slouch, .022, .035, 8., 0.)); m.cut(lambda P: np.linalg.norm(np.c_[np.abs(P[:, 0]) - t[0], (P[:, 1] - top - .012) * 1.5, P[:, 2] - t[2]], axis=1) - r * L * .86, .006); s.bt = dict(top=top, sole=sole, g=g, cuffh=cuffh, cuff=cuff)
        lo, hi = V(ax - .095, -.004, az - .115), V(ax + .115, top + .03, az + .205)
        for sg in (1, -1): a, b_ = lo * V(sg, 1, 1), hi * V(sg, 1, 1); s.garment(m, paint, np.minimum(a, b_), np.maximum(a, b_), tris // 2, .0036, tex)
        s.bootm = lambda P, L=tuple(s.layers[-2:]): np.minimum(L[0](P), L[1](P))
    def footxy(s, P): ax, ay, az = s.A; yaw = np.radians(8); q = np.c_[np.abs(P[:, 0]) - ax, P[:, 1], P[:, 2] - az]; return q[:, 0] * np.cos(yaw) - q[:, 2] * np.sin(yaw), q[:, 1], q[:, 0] * np.sin(yaw) + q[:, 2] * np.cos(yaw)
    # ---------------------------------------------------------------- bands laid on what is already worn
    def skinline(s, y, n=40, tilt=0., off=.004, z0=-.006, f=None, ytab=None, wide=0.):
        """Points round the body at height y, on the outside of all layers so far."""
        a = np.arange(n) / n * 2 * np.pi; d = np.stack([np.sin(a), 0 * a, np.cos(a)], 1); f = f or s.hull; yy = (y + tilt * np.cos(a)) if ytab is None else ytab(a); o = np.c_[0 * a, yy, z0 + 0 * a]; t = np.full(n, .34)
        if wide:  # a broad band rests on the fullest place it crosses
            T_ = []
            for dy in (-wide, 0, wide):
                t = np.full(n, .34); q = o + V(0, dy, 0)
                for _ in range(26): t = np.maximum(t - np.maximum(f(q + d * t[:, None]), 0) * .8, .02)
                T_.append(t)
            t = np.max(T_, 0)
        else:
            for _ in range(26): t = np.maximum(t - np.maximum(f(o + d * t[:, None]), 0) * .8, .02)
        return o + d * (t + off)[:, None], d
    def band(s, C, D, w, t, wt, paint, n=None, tex=1.2, node='body', r=.4, prof=None):
        """Belt, strap or hem along closed points C with outward directions D."""
        k = len(C); m = sweep2(C, prof if prof is not None else [(-1, -1), (1, -1), (.86, 1), (-.86, 1)], n or k, lambda t_, Q: D[cKDTree(C).query(Q)[1]], w=w, h=t, closed=True); return s.swept('cloth', m, wt, paint, tex=tex, node=node)
    def strap(s, pts, w, t, wt, paint, n=24, off=.004, tex=1.2, node='body', f=None, lay=True):
        """Strap through points that are pushed onto the clothes."""
        f = f or s.hull; C = catmull(np.asarray(pts, float), n); C = onto(f, C, off) if lay else C; from scipy.ndimage import gaussian_filter1d as gf
        if lay:  # leather lies calm: bridges hollows, never sinks in, never twists
            for _ in range(3): e = C[[0, -1]].copy(); C = gf(C, 1.1, axis=0, mode='nearest'); C[[0, -1]] = e; C = C + grad(f, C) * np.maximum(off - f(C), 0)[:, None]
        up_ = gf(grad(f, C), 1.6, axis=0, mode='nearest'); m = sweep2(C, [(-1, -1), (1, -1), (.86, 1), (-.86, 1)], n, lambda t_, Q: up_[cKDTree(C).query(Q)[1]], w=w, h=t); return s.swept('cloth', m, wt, paint, tex=tex, node=node)
    def follow(s, g='torso'): return lambda v: s.group(v, g)
    def near(s, v):
        """Bone weights copied from the closest point already made."""
        P = np.vstack([p['v'] for p in s.parts if p['mat'] in ('cloth', 'skin')]); W = np.vstack([np.pad(p['w'], ((0, 0), (0, len(s.bones) - p['w'].shape[1]))) for p in s.parts if p['mat'] in ('cloth', 'skin')]); d, j = cKDTree(P).query(v, k=4); q = 1 / (d + 1e-4) ** 2; return (W[j] * q[..., None]).sum(1) / q.sum(1)[:, None]
    def front(s, x, y, f=None, off=0., back=False):
        """The point of the clothes straight in front of (x, y), and its normal."""
        f = f or s.hull; p = ray(f, V(x, y, -.5 if back else .5), V(0, 0, 1 if back else -1), .55, True); n = grad(f, p[None])[0]; return p + n * off, n
    def ringclasp(s, c, n, R=.016, r=.0038, paint=None, wt='chest', up=None, node='body', seg=16): s.swept('cloth', torus(c, n, R, r, seg, 6), wt, paint or brass(), tex=1.3, node=node)
    def ball(s, c, r, wt, paint, node='body', n=7, sq=(1, 1, 1)): m = lathe(c, (0, 1, 0), [(max(np.sin(a), 1e-4) * r, -np.cos(a) * r) for a in np.linspace(0, np.pi, 5)], n); s.swept('cloth', m, wt, paint, node=node)

# -------------------------------------------------------------------- painters
def fabric(col, vary=.10, weave=1., rough=.86, fade=.12, dirt=0., dirty=.0, trims=(), scale=1., warm=None, metal=None):
    """Cloth with a soft hand-painted feel: broad tone changes, worn light folds, a fine weave. trims: (function(P, N) -> 0..1, colour or painter, raise in m)."""
    c0 = C_(col); w = C_(warm) if warm is not None else c0 * V(1.10, 1.0, .88)
    def paint(P, N, a):
        n1, n2, n3 = noise3(P, 9. * scale, 3), noise3(P + 5, 46. * scale, 2), noise3(P * V(1, 1, 1) + 9, 300., 2); c = mix(np.tile(c0, (len(P), 1)), np.tile(w, (len(P), 1)), smooth(.35, .75, n1) * .55) * (1 + vary * 2 * (n1 - .5) + vary * (n2 - .5) + .10 * weave * (n3 - .5))[:, None]; c = c * (1 + fade * smooth(.0, .9, N[:, 1]) - fade * .8 * smooth(.2, -.8, N[:, 1]))[:, None]; h = (n3 - .5) * .00035 * weave + (n2 - .5) * .0003; r = np.full(len(P), rough) + .06 * (n2 - .5); me = np.zeros(len(P))
        if dirt: k = smooth(dirt, dirt * .3, P[:, 1] + .05 * (n1 - .5)) * dirty; c = mix(c, V(.23, .165, .105), k)
        for t in trims:
            k = np.clip(t[0](P, N), 0, 1); z = t[1]
            if callable(z): q = z(P, N, a); c = mix(c, q[0], k); r = lerp(r, q[2], k); h = lerp(h, q[1], k); me = lerp(me, q[4] if len(q) > 4 else 0, k)
            else: z = C_(z); c = mix(c, z * (1 + .10 * (n1 - .5) + .08 * (n3 - .5))[:, None], k)
            if len(t) > 2: h = h + k * t[2]
        return c.clip(0, 1), h, r, None, me
    return paint
def leather(col, rough=.56, vary=.16, wear=.35, trims=(), edge=None):
    c0 = C_(col); lt = mix(c0, V(.62, .42, .24), .38)
    def paint(P, N, a):
        n1, n2, n3 = noise3(P, 12., 3), noise3(P + 5, 70., 3), noise3(P + 9, 260., 2); c = c0 * (1 + vary * 2 * (n1 - .5) + vary * (n2 - .5))[:, None]; c = mix(c, np.tile(lt, (len(P), 1)), wear * smooth(.56, .80, n1 * .6 + n2 * .4)); h = (n2 - .5) * .0009 + (n3 - .5) * .0004; r = rough + .16 * (n2 - .5) + .1 * (n1 - .5); me = np.zeros(len(P)); c = c * (1 + .10 * N[:, 1])[:, None]
        for t in trims:
            k = np.clip(t[0](P, N), 0, 1); z = t[1]
            if callable(z): q = z(P, N, a); c = mix(c, q[0], k); r = lerp(r, q[2], k); h = lerp(h, q[1], k); me = lerp(me, q[4] if len(q) > 4 else 0, k)
            else: c = mix(c, C_(z) * (1 + .12 * (n1 - .5))[:, None], k)
            if len(t) > 2: h = h + k * t[2]
        return c.clip(0, 1), h, r, None, me
    return paint
def brass(col='#d9a441', rough=.34, metal=.85, glow=None):
    c0 = C_(col)
    def paint(P, N, a): n1, n2 = noise3(P, 40., 3), noise3(P + 5, 200., 2); c = c0 * (1 + .22 * (n1 - .5))[:, None] * lerp(.72, 1.08, smooth(-.7, .6, N[:, 1]))[:, None]; e = None if glow is None else np.tile(C_(glow[0]) * glow[1], (len(P), 1)); return c.clip(0, 1), (n2 - .5) * .0002, np.clip(rough + .22 * (n1 - .5), .1, 1), e, np.full(len(P), metal)
    return paint
def fleece(col, rough=.95):
    c0 = C_(col)
    def paint(P, N, a): n1, n2 = noise3(P, 70., 2), noise3(P + 4, 160., 2); q = n1 * .65 + n2 * .35; return (c0 * lerp(.72, 1.10, smooth(.28, .68, q))[:, None]).clip(0, 1), (q - .5) * .0042, np.full(len(P), rough)
    return paint
def wood(col, rough=.62, ax=(0, 1, 0), f=1.):
    c0 = C_(col); ax = unit(ax)
    def paint(P, N, a): Q = P - (P @ ax)[:, None] * ax * .86; n1, n2 = noise3(Q, 60. * f, 3), noise3(P + 3, 10., 2); g = smooth(.35, .7, n1); return (c0 * lerp(.70, 1.16, g)[:, None] * (1 + .2 * (n2 - .5))[:, None]).clip(0, 1), (n1 - .5) * .0010, np.full(len(P), rough)
    return paint
def flat_(col, rough=.6, metal=0., emit=None): c = C_(col); return lambda P, N, a: (np.tile(c, (len(P), 1)) * (1 + .12 * (noise3(P, 30., 2) - .5))[:, None], np.zeros(len(P)), np.full(len(P), rough), None if emit is None else np.tile(C_(emit), (len(P), 1)), np.full(len(P), metal))
line = lambda d, w=.0012: np.exp(-(d / w) ** 2)  # a soft line where the distance d crosses zero
def stitch(d, u, w=.0011, L=.0075): return line(d, w) * smooth(.30, .44, np.abs((u / L) % 1 - .5) + .12)
