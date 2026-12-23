"""Hair: thick tapered locks that grow from the scalp, fall with gravity and lie on the head and shoulders, over a close cap.
All locks share one small picture of strands, so hair colour is only the material tint. K.hair('bob', node='hair_1')."""
from folk import *
from people import _grp
DOWN = V(0, -1, 0)
def strands(S=512, seed=3, streak=None):
    """The picture: 4 bands from light top locks to dark under-locks, each running root (top) to tip."""
    r = np.random.default_rng(seed); B = S // 4; x = np.arange(S) / S; f = lambda a, b, p: sum(np.sin(2 * np.pi * (k * x + r.random())) * r.normal() / k ** p for k in range(a, b)); lo, mid, hi = f(3, 14, .3), f(14, 60, .3), f(60, 170, .4); lo, mid, hi = lo / lo.std(), mid / mid.std(), hi / hi.std(); C, H_ = np.zeros((S, S, 3)), np.zeros((S, S))
    for b, lum in enumerate((.92, .74, .56, .40)):
        v = (np.arange(B) / (B - 1))[:, None]; wob = np.stack([np.roll(lo, int(q)) for q in np.sin(np.linspace(0, 3, B)) * 9]); g = 1 + .11 * wob + .055 * mid[None] + .018 * hi[None]; sheen = np.exp(-((v - .34 - .02 * wob) / .13) ** 2); L = lum * g * lerp(.50, 1., smooth(0., .34, v)) * lerp(1., 1.12, smooth(.6, 1., v)) * (1 + .34 * sheen); hue = V(1., .985, .97) + (v[..., None] - .5) * V(.03, .0, -.05); C[b * B:(b + 1) * B] = np.clip(L, .02, 1.)[..., None] * hue; H_[b * B:(b + 1) * B] = wob * 1.1 + mid[None] * .42 + hi[None] * .08
    gx = (np.roll(H_, -1, 1) - np.roll(H_, 1, 1)) * .30; n = np.stack([-gx, gx * 0, np.ones_like(gx)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True); im = lambda q: Image.fromarray(((q).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(color=im(srgb(C)), normal=im(n * .5 + .5))
SEC = np.array([(-1., 0.), (-.55, .62), (0., .92), (.55, .62), (1., 0.), (0., -.45)])
class Hair(Folk):
    fuse = None
    def melt(s, node, tris=5200, res=.0024, k=.0035, capth=.030, fat=1.25, body=False):
        """All locks of a style become one sculpted piece: smooth outline, clear clumps, soft grooves. Each clump keeps its own strand picture and bones."""
        L, s.fuse = s.fuse, None; B = Sdf(g='0', mir=False, k=k * 1.); Q = []
        for i, l in enumerate(L):
            C = catmull(l['C'], l['n'] or len(l['C'])); n = len(C); t = np.linspace(0, 1, n); T = unitn(np.gradient(C, axis=0)); U = grad(s.hs, C) if l['up'] is None else np.broadcast_to(l['up'], C.shape); A = unitn(np.cross(T, U)); N = np.cross(A, T); W = np.maximum(np.interp(t, np.linspace(0, 1, len(l['prof'])), l['prof']) * l['w'] * s.H, .0028); th = min(1., l['th'] * fat)
            for j in range(n - 1): B.slab(C[j], C[j + 1], W[j], W[j + 1], unit(N[j] + N[j + 1]), th, k, str(i))
            Q.append((C, W, A, t))
        cp = s.capf; h_ = s.hs; f = (lambda P: smin(B(P), cp(P), .010)) if cp else B; allc = np.vstack([q[0] for q in Q] + ([s.h(0, .13, -.05) + V(*o) * .43 * s.H for o in ((1, 1, 1), (-1, -.8, -1.05))] if cp else [])); lo, hi = allc.min(0) - .03, allc.max(0) + .03
        q = s.solid('hair', f, lo, hi, res, tris, 'head', None, node=node, ao=False, keep=(lambda P: h_(P) - .0005) if cp else None); v, F = q['v'], q['f']; c = v[F].mean(1); G = np.concatenate([_grp(B.arr(), np.ascontiguousarray(c[i:i + 4000]), len(L)) for i in range(0, len(c), 4000)]); own = G.argmin(1); free = (G.min(1) > .006) if cp else np.zeros(len(c), bool)  # which lock a face belongs to; the bare cap keeps the nearest lock's flow
        for _ in range(2):  # smooth the borders between clumps
            e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); fi = np.tile(np.arange(len(F)), 3); o = np.lexsort((e[:, 1], e[:, 0])); e, fi = e[o], fi[o]; same = np.nonzero((e[1:] == e[:-1]).all(1))[0]; a, b = fi[same], fi[same + 1]; nb = [[] for _ in F]; [(nb[x].append(own[y]), nb[y].append(own[x])) for x, y in zip(a, b)]; own = np.array([max(set(z), key=z.count) if len(z) == 3 and z.count(own[i]) == 0 else own[i] for i, z in enumerate(nb)])
        key = F.ravel().astype(np.int64) * len(L) + np.repeat(own, 3); u, j = np.unique(key, return_inverse=True); vi, li = u // len(L), u % len(L); V_, N_ = v[vi], q['n'][vi]; uv = np.zeros((len(u), 2)); w = np.zeros((len(u), len(s.bones)), np.float32)
        for i in np.unique(li):
            m = li == i; C, W, A, t = Q[i]; P = V_[m]; a, b = C[:-1], C[1:]; d = b - a; x = np.clip(((P[:, None] - a) * d).sum(2) / (d * d).sum(1), 0, 1); near = np.linalg.norm(P[:, None] - (a + d * x[..., None]), axis=2); g = near.argmin(1); x = x[np.arange(len(P)), g]; tt = lerp(t[g], t[g + 1], x); cr = ((P - (a[g] + d[g] * x[:, None])) * A[g]).sum(1); l = L[i]; uv[m] = np.c_[l['off'] + cr / s.H * 1.5, (np.clip(l['band'], 0, 3) + .06 + .88 * tt) / 4]; w[m] = l['bone'](P) if callable(l['bone']) else s.one(len(P), l['bone'])
        oc = np.zeros(len(u)); ww = 0
        for d, k_ in ((.004, 1.), (.010, 1.), (.022, .8)): oc += k_ * np.clip(np.minimum(f(V_ + N_ * d), 9) / d, 0, 1); ww += k_
        oc = oc / ww; q.update(v=V_, f=j.reshape(-1, 3), n=N_, uv=uv, w=w, a=np.zeros((len(u), 2)), col=(lerp(.42, 1.04, smooth(.12, .85, oc))[:, None] * np.ones(3)).clip(0, 1)); return q
    def hairline(s, ph):
        """Lowest height of the hair for an angle round the head, 0 front, pi back, in head units."""
        o = s.__dict__.get('hl', {}); return np.interp(np.abs(ph), np.radians([0, 30, 52, 70, 84, 97, 120, 150, 180]), [.315 + o.get('front', 0), .290 + o.get('temple', 0), .17 + o.get('temple', 0), .02 + o.get('burn', 0), .00 + o.get('burn', 0), .085, -.12 + o.get('nape', 0), -.29 + o.get('nape', 0), -.33 + o.get('nape', 0)])
    def scalp(s, ph, el):
        """Point on the head for an angle round (0 front, + towards +x) and a height angle in degrees, with its normal."""
        ph, el = np.radians(np.atleast_1d(ph) * 1.), np.radians(np.atleast_1d(el) * 1.); ph, el = np.broadcast_arrays(ph, el); o = s.h(0, .13, -.05); d = np.stack([np.cos(el) * np.sin(ph), np.sin(el), np.cos(el) * np.cos(ph)], 1); t = np.full(len(d), .6 * s.H)
        for _ in range(14): t -= s.hs(o + d * t[:, None]) * .9
        p = o + d * t[:, None]; return p, grad(s.hs, p)
    def cap(s, node, th=.030, tris=1500, shade=.62, low=None):
        """Close layer that covers the scalp and fades out at the hairline."""
        s.hs.arr(); yl = low or s.hairline
        if s.fuse is not None: s.capf = lambda P: s.hs(P) - (min(th, .032) * smooth(-.005, .085, ((P - s.hc) / s.H)[:, 1] - yl(np.arctan2(*((P - s.hc) / s.H)[:, [0, 2]].T))) - .006) * s.H; return
        def f(P): q = (P - s.hc) / s.H; return s.hs(P) - (th * smooth(-.005, .085, q[:, 1] - yl(np.arctan2(q[:, 0], q[:, 2]))) - .006) * s.H
        q = s.solid('hair', f, s.h(-.42, -.44, -.52), s.h(.42, .62, .42), .0042, tris, 'head', None, node=node, ao=False); p = (q['v'] - s.hc) / s.H; ph = np.arctan2(p[:, 0], p[:, 2]); q['uv'] = np.c_[np.abs(ph) * .55, np.interp(shade, [.40, .56, .74, .92], [.875, .625, .375, .125]) + (.06 - .10 * np.clip(p[:, 1] - yl(ph), 0, .6)) * 1.]; keep = ((p[:, 1] > yl(ph) - .035))[q['f']].all(1); q['f'] = q['f'][keep]; return q
    def grow(s, P0, D0, L, n=9, grav=.35, clear=.030, stick=0., bias=None, tipc=None, body=None, start=-.012, turn=3.2):
        """Follow every lock from its root: gravity bends it, the head (and shoulders) push it out. Lengths in head units."""
        P0, D0 = np.atleast_2d(P0), np.atleast_2d(D0); L = np.broadcast_to(np.asarray(L, float), (len(P0),)) * s.H; st = (L / (n - 1))[:, None]; f = body or s.hs; N = grad(s.hs, P0); p = P0 + N * start * s.H; d = unitn(D0); out = [p]; cl = np.broadcast_to(np.asarray(clear, float), (len(P0),)) * s.H; tc = cl if tipc is None else np.broadcast_to(np.asarray(tipc, float), (len(P0),)) * s.H
        for i in range(1, n):
            t = i / (n - 1); b = bias(t, p) if bias else 0; d = unitn(d + (DOWN * grav + b) * (turn / (n - 1))); q = p + d * st
            for _ in range(2): g = grad(f, q); e = f(q); c = lerp(cl, tc, t) * min(1, t * 3.5); q = q + g * (np.maximum(c - e, 0) - stick * float(smooth(.85, .35, t)) * np.maximum(e - c, 0))[:, None]
            v = q - p; q = p + unitn(v) * st; d = unitn(lerp(d, unitn(q - p), .8)); out.append(q); p = q
        return np.stack(out, 1)
    def lock(s, C, w, th=.45, band=0, node='hair_0', bone='head', prof=(.62, 1., 1., .84, .52, .0), up=None, twist=0., off=None, n=None, sec=SEC):
        """C: centre line. w: half width in head units. Lies flat on the head."""
        if s.fuse is not None: s.fuse.append(dict(C=np.asarray(C, float), w=w, th=th, band=band, bone=bone, prof=prof, up=up, twist=twist, off=s.r.random() if off is None else off, n=n)); return
        C = np.asarray(C, float); C = catmull(C, n or len(C)); n = len(C); t = np.linspace(0, 1, n); T = unitn(np.gradient(C, axis=0)); U = grad(s.hs, C) if up is None else np.broadcast_to(up, C.shape); A = unitn(np.cross(T, U)); B = np.cross(A, T)
        if twist: a = (twist * t)[:, None]; A, B = A * np.cos(a) + B * np.sin(a), B * np.cos(a) - A * np.sin(a)
        W = np.interp(t, np.linspace(0, 1, len(prof)), prof) * w * s.H; m = len(sec); v = C[:, None] + A[:, None] * (sec[:, :1] * W[:, None, None]) + B[:, None] * (sec[:, 1:] * th * np.maximum(W, w * s.H * .06 * (t < .98))[:, None, None]); v = v.reshape(-1, 3); f = []
        for i in range(n - 1):
            for j in range(m): k = (j + 1) % m; a, b, c, e = i * m + j, i * m + k, (i + 1) * m + j, (i + 1) * m + k; f += [[a, b, c], [b, e, c]]
        c_ = len(v); v = np.vstack([v, C[:1]]); f += [[c_, (j + 1) % m, j] for j in range(m)]; f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        if (nn[m] @ (v[f[m]].mean(0) - C[0])) < 0: f = f[:, ::-1]
        o = s.r.random() if off is None else off; uu = np.r_[np.tile(o + sec[:, 0] * min(.15, 1.35 * w), n), o]; tt = np.r_[np.repeat(t, m), 0.]; uv = np.c_[uu, (np.clip(band, 0, 3) + .05 + .90 * tt) / 4]; W_ = bone(v) if callable(bone) else bone; nr = normals(v, f); nr = nr * (1 if (nr[:m] * (v[:m] - C[0])).sum() > 0 else -1)
        return s.add('hair', v, f, W_, None, node=node, n=nr, uv=uv)
    def locks(s, P, w, band=0, **k):
        for i, C in enumerate(P): s.lock(C, w[i] if np.ndim(w) else w, band=band[i] if np.ndim(band) else band, **k)
    def comb(s, P, N, whorl, bias=(0, 0, 0), lift=.0): d = P - s.h(*whorl) + np.array(bias, float) * s.H; d = d - N * (d * N).sum(1)[:, None]; return unitn(unitn(d) + N * lift)
    def tint_hair(s, c): s.mats['hair'] = dict(tint=hexc(c) if isinstance(c, str) else c, rough=.66, pic=s.mats.get('hair', {}).get('pic') or strands())
    # -------------------------------------------------------- styles
    def hair(s, style, node='hair_0', **k): s.node = node; s.r = np.random.default_rng(7); s.fuse, s.capf = ([] if style not in ('bald', 'curly') else None), None; o = {q: k.pop(q) for q in ('tris', 'res') if q in k}; getattr(s, 'st_' + style)(node, **k); s.fuse and s.melt(node, **o); s.fuse = None; s.say('hair', style, sum(len(p['f']) for p in s.parts if p['mat'] == 'hair' and p['node'] == node))
    def st_bald(s, node): pass
    def st_tousled(s, node, L=1., w=.060, up=.5, sweep=1., wild=1.):
        """Short and windblown: a whorl at the crown, layers that lift at the tips, a fringe swept to one side."""
        s.cap(node, .040); r = s.r; J = lambda n, a: r.uniform(-a, a, n); wh = (-.05 * sweep, .50, -.24)
        for el, m, l, cl, b, tip, a0, a1 in ((-18, 7, .17, .022, 3, .020, 126, 234), (-2, 10, .21, .030, 2, .034, 104, 256), (16, 13, .27, .042, 2, .052, 78, 282), (34, 13, .33, .056, 1, .072, 60, 300), (52, 11, .36, .064, 0, .066, 52, 308), (70, 7, .40, .070, 0, .060, 60, 300)):
            ph = np.linspace(a0, a1, m) + J(m, 5); P, N = s.scalp(ph, el + J(m, 4)); D = s.comb(P, N, wh, (sweep * .06, 0, 0), .10); tw = r.normal(size=(m, 3)) * .22 * wild; s.locks(s.grow(P, D, l * L * r.uniform(.9, 1.15, m), 8, .30, cl, stick=.75, tipc=np.full(m, tip * up * 2) * r.uniform(.6, 1.3, m), bias=lambda t, p: tw * t), w * r.uniform(.9, 1.2, m), np.clip(b + r.integers(-1, 2, m) * (r.random(m) < .35), 0, 3), node=node, th=.40)
        for x, e, l, cl, tx, b in ((-60, 40, .30, .034, -.10, 2), (-44, 50, .33, .044, .05, 1), (56, 40, .30, .034, .25, 2), (40, 50, .34, .046, .35, 1), (-28, 58, .37, .056, .30, 0), (22, 58, .37, .058, .45, 0), (-10, 63, .40, .066, .42, 1), (6, 66, .41, .072, .50, 0)):  # fringe, swept to one side
            P, N = s.scalp(x - 10 * sweep, e); D = unitn(N * .30 + V(.35 * sweep, .12, .80)); C = s.grow(P, D, l * L, 9, .55, cl, stick=.5, tipc=cl * .55, bias=lambda t, p: V(tx * sweep * 1.4, 0, -.1)); s.lock(C[0], w * 1.10, band=b, node=node, th=.40)
    def st_short(s, node, L=1., w=.070, X=-.12, recede=0., vol=1., sides=True):
        """Neat short cut: close at the sides, the top combed across from the parting with a lift at the brow."""
        s.hl = dict(front=.05 * recede, temple=.10 * recede); s.cap(node, .024 * vol); r = s.r; v = vol; sg = 1 if X <= 0 else -1
        for el, m, a0, a1, l in ((26, 12, 78, 282, 26), (6, 9, 98, 262, 24), (-14, 6, 124, 236, 18)):  # sides and back, brushed down and back
            for i, ph in enumerate(np.linspace(a0, a1, m)): d = np.sign(ph - 180) * -1; e = el + (i % 2) * 5; s.kl([(ph, e + 6, .004), (ph + d * 4, e - l * .35, .020 * v), (ph + d * 9, e - l * 1.0, .012)], w * .92, 1 + (i % 2), prof=(.5, 1., 1., .6, .12))
        for i, ph in enumerate(np.linspace(100, 260, 9)): s.kl([(ph, 74, .030 * v), (ph, 50, .046 * v), (ph, 24, .028 * v)], w * 1.05, i % 2, prof=(.5, 1., 1.05, .7, .12))
        for i, z in enumerate((.225, .14, .04, -.07, -.18)):  # top, from the parting over
            f = recede * .06; s.kl([('p', X, z - f, .018 * v), (sg * (6 + 22 * i), 66 + 2 * i, .062 * v), (sg * (34 + 19 * i), 50, .070 * v), (sg * (54 + 17 * i), 32, .040 * v), (sg * (62 + 17 * i), 22, .014)], w * 1.12, i % 2, prof=(.6, 1., 1.08, .9, .15)); s.kl([('p', X - sg * .01, z - f, .018 * v), (-sg * (40 + 16 * i), 48, .036 * v), (-sg * (56 + 16 * i), 28, .014)], w * .95, 1 - i % 2, prof=(.6, 1., .95, .6, .12))
        s.kl([('p', X, .235 - .06 * recede, .012), (sg * -2, 57 + 5 * recede, .058 * v), (sg * 20, 49 + 5 * recede, .078 * v), (sg * 42, 40, .052 * v), (sg * 56, 28, .016)], w * 1.0, 0, prof=(.6, 1., 1.1, .8, .12))
    def key(s, *k):
        """A point for a lock. (ph, el, off): angle round the head (0 front, 90 = +x), height angle (90 crown, 0 temple; below 0 it hangs: -45 mouth, -70 chin, -110 collar), distance off the head. ('p', x, z, off): on top of the head."""
        if k[0] == 'p': q = ray(s.hs, s.h(k[1], .10, k[2]), (0, 1, 0), .6 * s.H); return q + grad(s.hs, q[None])[0] * k[3] * s.H
        ph, el, off = k
        if el >= 0: P, N = s.scalp(ph, el); return P[0] + N[0] * off * s.H
        P, N = s.scalp(ph, 0); o = s.h(0, .13, -.05); d = (P[0] - o) * V(1, 0, 1); r = np.linalg.norm(d); d = d / r; y = .0072 * el; r = r + (off - .055 * smooth(-.25, -.62, y) + .012 * smooth(0, -.2, y)) * s.H; return o + d * r + V(0, y * s.H, 0)
    def kl(s, keys, w, band=0, node=None, th=.34, n=None, prof=(.70, 1., 1.05, 1., .86, .5, .1), jit=1., **o):
        """A lock through hand-placed points."""
        P = np.array([k if len(k) == 3 and isinstance(k, np.ndarray) else s.key(*k) for k in keys]); w = w * s.r.uniform(1 - .08 * jit, 1 + .08 * jit); s.lock(P, w, th, band, node or s.node, prof=prof, n=n or 3 * len(keys), **o)
    def st_bob(s, node, L=1., w=.092, X=-.09, fringe=True, tip=.030):
        """Chin-length, parted on one side; the long side sweeps over the brow and tucks behind the cheek, tips turn in."""
        s.cap(node, .036); r = s.r; D = lambda e: e * L
        for i, ph in enumerate(np.linspace(100, 260, 8)): s.kl([(ph, 24, .02), (ph, -8, .036), (ph, D(-50), .030), (ph, D(-88), .0)], w * .95, 3)  # nape
        for i, ph in enumerate(np.linspace(88, 272, 9)): a = 180 + (ph - 180) * .8; s.kl([(a, 80, .046), (ph, 46, .062), (ph, 12, .070), (ph, D(-26), .066), (ph + r.uniform(-3, 3), D(-72 - 5 * (i % 2)), tip)], w * 1.08, i % 2)
        for sg, xs in ((-1, (-60, -78, -98)), (1, (66, 82, 100))):
            for i, ph in enumerate(xs): z = (.17, .03, -.12)[i]; s.kl([('p', X + sg * .012, z, .040), (ph * (.80, .95, 1.)[i], 48, .064), (ph, 18, .076), (ph * (1, 1, 1)[i], D(-22), .070), (ph * (.90, .97, 1)[i], D((-66, -70, -72)[i]), tip)], w * (1., 1.08, 1.1)[i], (0, 1, 0)[i])
        if fringe:
            s.kl([('p', X, .245, .034), (12, 50, .062), (36, 33, .074), (56, 14, .078), (64, D(-20), .066), (57, D(-60), tip)], w * .98, 0); s.kl([('p', X + .01, .20, .040), (24, 54, .066), (48, 38, .080), (68, 14, .084), (74, D(-24), .070), (66, D(-66), tip)], w * .9, 1)
            s.kl([('p', X, .245, .034), (-34, 46, .052), (-52, 24, .066), (-60, -2, .068), (-56, D(-34), .050), (-50, D(-56), tip)], w * .84, 1)
    def fringe(s, node, X=-.09, w=.066, n=3, sg=1, drop=0., band=0):
        """Locks swept across the forehead from the parting and tucked away at the temple."""
        for i in range(n): k = i / max(n - 1, 1); s.kl([('p', X - sg * .004, .250 - .05 * i, .030), (sg * (10 + 9 * i), 50 + 4 * i - drop, .056), (sg * (30 + 9 * i), 34 + 3 * i - drop, .066), (sg * (50 + 8 * i), 16 + 2 * i - drop, .062), (sg * (66 + 7 * i), -2 - drop, .040)], w * (1 - .06 * i), band + i % 2, node, prof=(.6, 1., 1.08, .95, .6, .12))
        s.kl([('p', X, .245, .030), (-sg * 34, 47, .046), (-sg * 54, 26 - drop, .056), (-sg * 66, 2 - drop, .040)], w * .85, band + 1, node, prof=(.6, 1., 1.05, .9, .5, .12))
    def combback(s, node, tie, w=.050, el0=-18, front=True, clear=.030, lift=.10, band0=2):
        """All hair combed back to a tie point on the head."""
        r = s.r; J = lambda n, a: r.uniform(-a, a, n); T = s.h(*tie); s.cap(node, .030)
        for ph, el in [(p, e) for e, ps in ((-20, np.linspace(140, 220, 5)), (0, np.linspace(104, 256, 9)), (14, np.linspace(76, 284, 14)), (34, np.linspace(-66, 66, 9)), (52, np.linspace(-44, 44, 7))) for p in ps]:
            P, N = s.scalp(ph + J(1, 2)[0], el + J(1, 2)[0]); d = np.linalg.norm(T - P[0]) / s.H; P1 = lerp(P[0], T, .5); D = T - P[0]; D = D - N[0] * (D @ N[0]); C = s.grow(P, unitn(D[None]) + N * lift, d * 1.12 + .03, 9, .0, clear, bias=lambda t, p: unitn(T - p) * 1.3); C = C[0]; C[-3:] = lerp(C[-3:], T, np.array([.15, .5, .9])[:, None]); s.lock(C, w * r.uniform(.9, 1.15), band=0 if el > 30 else 1 if el > 5 else 2, node=node, th=.30, prof=(.40, .95, 1.05, 1.0, .8, .45))
    def st_ponytail(s, node, tie=(0, .36, -.44), L=1., w=.05, fringe=True, bones=None, ring='#d8a23f', n=9, wave=.05):
        s.combback(node, tie, w); T = s.h(*tie); bn = s.tailbones(node, tie, L) if bones is None else bones; r = s.r; ax = unit(V(0, .45, -1.)); X = V(1, 0, 0); Y = np.cross(ax, X)
        for i in range(n):
            a = i / n * 2 * np.pi; o = X * np.cos(a) + Y * np.sin(a); c = i == n - 1; rr = 0. if c else .062; D = unit(ax * 1.2 + o * (0 if c else .22)); C = s.grow(T + o * rr * s.H * .7, D, L * r.uniform(.90, 1.04), 12, .78, .06, body=lambda P: s.dist(P), bias=lambda t, p: (T + V(0, 0, -.16) * s.H - p) * V(1, 0, .4) / s.H * 1.1 * smooth(.35, .9, t) + V(np.sin(t * 6 + a) * .10, 0, 0)); s.lock(C[0], .074 if not c else .10, band=(0, 1, 0, 2, 1, 0, 1, 0, 2)[i % 9], node=node, bone=bn, th=.55, up=o + V(0, .3, -.4), prof=(.45, .9, 1.15, 1.2, 1.05, .7, .1))
        s.tie(node, T + ax * .035 * s.H, ax, .070, ring); fringe and s.fringe(node, -.09)
    def tie(s, node, c, ax, R, col, r=.018): m = torus(c, ax, R * s.H, r * s.H, 18, 7); s.swept('cloth', m, 'head', lambda P, N, a: (np.tile(hexc(col), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .38), None, np.full(len(P), .5)), node=node)
    def tailbones(s, node, tie, L, n=3):
        """Swinging bones for a tail of hair; shared by every style that has one."""
        if 'hair0' not in s.bi:
            p = s.h(*tie); q = [p + V(0, .02, -.10) * s.H, p + V(0, -.32, -.20) * s.H, p + V(0, -.68, -.17) * s.H]
            for i in range(n): s.bone(f'hair{i}', 'head' if i == 0 else f'hair{i - 1}', q[i])
        return lambda v: s.chainw(v, ['head', 'hair0', 'hair1', 'hair2'], [0, .015, .035, .035])
    def st_braid(s, node, tie=(0, -.02, -.46), L=1.35, w=.05, fringe=True, ring='#d8a23f', front=0., size=1.):
        """Combed back into one thick plait. front pulls it forward over a shoulder (+1 to +x)."""
        s.combback(node, tie, w); T = s.h(*tie); C = s.grow(T, unit(V(front * .6, -.25, -.7)), L, 15, .9, .075, body=lambda P: s.dist(P), bias=lambda t, p: V(front * .9, 0, front and 1.0 * smooth(.12, .5, t)))[0]; bn = s.tailbones(node, tie, L) if not front else 'head'; s.plait(node, C, .088 * size, bn); s.tie(node, C[-1] + V(0, .01, 0), unit(C[-1] - C[-2]), .042, ring); fringe and s.fringe(node, .09, sg=-1)
        for i in range(4): a = i * 1.6; s.lock([C[-1] + V(0, .01, 0), C[-1] + V(np.cos(a) * .014, -.022, np.sin(a) * .014), C[-1] + V(np.cos(a) * .010, -.062, np.sin(a) * .010)], .030, band=i % 2, node=node, bone=bn, th=.6, n=6)
    def plait(s, node, C, R, bone, pitch=.62):
        """Three-strand plait along a line: plump leaves that cross left over right."""
        C = np.asarray(C); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; at = lambda q: np.array([np.interp(q, L, C[:, i]) for i in range(3)]); st = R * s.H * pitch; k = int(L[-1] / st)
        for i in range(k):
            q = (i + .2) * st; g = 1 - .50 * (q / L[-1]) ** 1.6; p, p2 = at(q), at(min(q + st * 1.9, L[-1])); d = unit(at(min(q + .01, L[-1])) - at(max(q - .01, 0))); nrm = unit(grad(s.dist, p[None])[0] * V(1, 0, 1) + V(0, 0, -.6)); sd = np.cross(d, nrm); sg = 1 if i % 2 else -1; r = R * s.H * g
            for face in (1, -1): A = p + sd * sg * r * .95 + nrm * r * .10 * face; B = lerp(p, p2, .45) + sd * sg * r * .55 + nrm * r * .62 * face; D = p2 - sd * sg * r * .10 + nrm * r * .45 * face; E = p2 + d * r * .5 - sd * sg * r * .55 + nrm * r * .05 * face; s.lock([A, B, D, E], R * g * .56, band=(i % 2) if face > 0 else 2, node=node, bone=bone, th=.72, up=nrm * face + sd * sg * .35, n=6, prof=(.35, 1., 1.05, .8, .2))
    def st_bun(s, node, tie=(0, .30, -.45), R=.150, w=.05, fringe=True, ring='#d8a23f', low=False):
        s.combback(node, tie, w); T = s.h(*tie); ax = unit(V(0, .35, -1.)); c = T + ax * R * .55 * s.H; X = V(1, 0, 0); Y = np.cross(ax, X)
        for i in range(9):  # locks wound round into a knot
            a0 = i / 9 * 2 * np.pi; k = np.linspace(0, 1, 7); a = a0 + k * 2.4; rr = R * s.H * (.98 - .62 * k); C = c + (X * np.cos(a)[:, None] + Y * np.sin(a)[:, None]) * rr[:, None] + ax * (R * s.H * (-.30 + .85 * np.sin(k * 1.6)))[:, None]; s.lock(C, R * .46, band=i % 3 % 2, node=node, th=.60, up=(C - c), prof=(.5, 1., 1.1, .9, .4), n=7)
        s.tie(node, T + ax * .02 * s.H, ax, R * .72, ring, .020); fringe and s.fringe(node, -.09)
    def st_long(s, node, L=1., w=.092, X=0., fringe=False, tip=.03, tied=False):
        """Falls past the shoulders and rests on them; two front pieces frame the face."""
        s.cap(node, .036); r = s.r; body = lambda P: s.dist(P); bn = s.tailbones(node, (0, -.10, -.40), 1.)
        def hang(ph, w_, band, l, top, fwd=0., bone='head'):  # combed down to the ear, then grown over neck and shoulders
            K = np.array([s.key(*k) for k in top]); K = catmull(K, 9); D = unit(K[-1] - K[-2]); C = s.grow(K[-1], D[None], l * L, 11, .95, .022, stick=0., tipc=.016, body=body, turn=4.5, start=0., bias=lambda t, p: V(-np.sign(p[0, 0]) * .35 * smooth(.2, .8, t), 0, fwd)[None])[0]; s.lock(np.vstack([K[:-1], C]), w_, .32, band, node, bone, prof=(.70, 1., 1.05, 1.05, 1., .85, .5, .1), n=18)
        for i, ph in enumerate(np.linspace(104, 256, 8)): hang(ph, w, 3, .62, [(ph, 24, .02), (ph, 0, .034), (ph, -24, .032)], -.15, bn)
        for i, ph in enumerate(np.linspace(92, 268, 9)): a = 180 + (ph - 180) * .8; hang(ph, w * 1.06, i % 2, .86 + .06 * (i % 3), [(a, 80, .046), (ph, 46, .060), (ph, 12, .066), (ph, -20, .056)], -.12, bn)
        for sg in (-1, 1):
            for i, ph in enumerate((56, 72, 90)): z = (.20, .06, -.10)[i]; hang(sg * ph, w * (.86, 1., 1.05)[i], (0, 1, 0)[i], (.66, .80, .88)[i], [('p', X + sg * .012, z, .038), (sg * ph * .74, 48, .056), (sg * ph * .98, 18, .068), (sg * ph, -16, .064)], (.10, .05, -.05)[i])
        fringe and s.fringe(node, X or -.09, w=.066)
    def st_curly(s, node, R=.085, L=1., n=150, tris=4200, low=-.10):
        """A soft cloud of springy curls, every clump its own coil."""
        r = np.random.default_rng(11); m = n * 5; i = np.arange(m) + .5; y = 1 - 2 * i / m; a = i * 2.399963; d = np.stack([np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)], 1); ph, el = np.degrees(np.arctan2(d[:, 0], d[:, 2])), np.degrees(np.arcsin(y)); P, N = s.scalp(ph, el); q = (P - s.hc) / s.H; ok = q[:, 1] > s.hairline(np.radians(ph)) + .035; P, N, q = P[ok], N[ok], q[ok]; k = r.permutation(len(P)); keep = _thin(P[k], np.full(len(k), R * s.H * 1.5), R * s.H * 1.5)[0]; B = s.curlf = Sdf(g='head', mir=False, k=.004); st = []
        for p in keep:
            nn = grad(s.hs, p[None])[0]; h_ = (p - s.hc) / s.H; g = L * (.62 + .55 * smooth(-.1, .45, h_[1])) * r.uniform(.85, 1.15); rr = R * s.H * r.uniform(.85, 1.12); c = p + nn * rr * .55 * g; ax = unit(nn + r.normal(size=3) * .55); X = unit(np.cross(ax, V(.3, 1, .2))); Y = np.cross(ax, X); B.ell(c, [rr * .92] * 3, .006)
            for t0 in (0, 1): t = np.linspace(0, 1, 7); an = t * 4.6 + t0 * 3.1 + r.random(); C = c + (X * np.cos(an)[:, None] + Y * np.sin(an)[:, None]) * (rr * (1.02 - .55 * t))[:, None] + ax * (rr * (-.15 + 1.05 * t))[:, None]; B.chain(C, np.linspace(.36, .24, 7) * rr, .0035)
            st.append((c, ax))
        s.cap(node, .05, 900, .40); q = s.solid('hair', B, s.h(-.75, -.60, -.85), s.h(.75, .95, .75), .0034, tris, 'head', None, node=node, ao=False, agg=4); v = q['v']; cc = np.array([c for c, _ in st]); aa = np.array([a for _, a in st]); j = cKDTree(cc).query(v)[1]; e = v - cc[j]; X = unitn(np.cross(aa[j], V(.3, 1, .2))); Y = np.cross(aa[j], X); up_ = (e * aa[j]).sum(1) / (R * s.H); u = np.arctan2((e * Y).sum(1), (e * X).sum(1)) / (2 * np.pi); hd = (B.groups(v)[:, 0]); dist = np.linalg.norm(e, axis=1) / (R * s.H); q['uv'] = np.c_[up_ * .35 + j * .37, (np.clip(1.7 - 1.15 * smooth(.55, 1.35, dist) - .9 * smooth(-.4, .8, up_), 0, 2.9) // 1 + .30 + .5 * np.clip(dist - .6, 0, .9)) / 4]
from forge import _thin
