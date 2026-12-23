"""DARK 5. ANGLOOM, the anglerfish who caught the moon.
One idea: a shy giant of the deep carries the drowned reflection of the moon in a hoop before its own face, like someone who carries a lamp through a house where everybody sleeps.
Real deep-sea angler: round leathery body, huge upturned jaw with glassy needle teeth, a fishing rod that is a fin ray grown out of the forehead, a living light at its end, torn fins, hardly any swimming.
Famous feature, exaggerated: the lure, as large as its own head is wide, and the jaw that is shut so carefully that no tooth touches.
Ring: the hoop at the end of the rod, with the pale green moon caught inside. The only light the creature has, and it lies painted on lips, teeth, brow and eyes.
Habitat: the deep, where sunlight never reaches (black blue skin, violet where any light still finds it; rows of tiny lights along the side like stars seen from below).
Motif: the round and the arc (moon, hoop, body, bend of the rod, mouth, the arcs torn into the fins).
Flow: from the torn tail over the round back into the rod, down its bend to the moon, and by the moon's light back to the eyes. Focus: the moon, then the eyes that look at it.
Colour: 60 black blue, 30 violet, 10 moon green.
Pose: drifting, nose a little up, moon lowered to its own face, tail swung aside, fins paddling."""
import sys, os, re; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
GLOW = '#6fae8a'
X = hexc
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
YC = 1.0; MOON, MR, HR = V(0, 1.300, 1.270), .125, .205          # the moon, its radius, the hoop round it
GREEN, PALE = X('#c5f0b8'), X('#e9f7dc')
def moonlight(P, N, k=1.):
    """What the little moon throws on a surface: soft, close, and only on what faces it."""
    d = MOON - P; r = np.linalg.norm(d, axis=1); l = np.clip(((d / r[:, None]) * N).sum(1) * .85 + .15, 0, 1); return k * l * np.clip(1.25 / (1 + (r / .36) ** 2.2), 0, 1)
# ============================================================ fins like old sails: two faces, bent rays, a hem that the sea has torn into arcs
class Angler(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e  # the highlight is painted; a glossy shell would lay a grey patch over the dark part of the eye
    silks = []
    def sail(s, curves, bones, out, cols=17, rows=15, seed=3, sag=.05, mid=False, deep=1., ray=.0135):
        C = [catmull(np.array(q, float), 60) for q in curves]; r = np.random.default_rng(seed); V_, U_, T_, H_, W_, F_ = [], [], [], [], [], []; base = 0; tt = np.linspace(0, 1, 60); t = np.linspace(0, 1, rows) ** .85
        at_ = lambda c, q: np.stack([np.interp(q, tt, c[:, a]) for a in range(3)], -1)
        D_ = []; X0 = np.array([0, .45, .80, 1.12])
        for i in range(len(C) - 1):
            k0 = np.r_[0, .03, .06, .10, np.linspace(.10, .90, cols - 5)[1:-1], .90, .94, .97, 1]; nc = len(k0) - 1; dp = deep * (r.uniform(.12, .20) if r.random() > .3 else r.uniform(.26, .36)); c0 = r.uniform(.38, .62); x = np.where(k0 < c0, k0 / c0 * .5, .5 + (k0 - c0) / (1 - c0) * .5); e = 1 - dp * (1 - np.abs(2 * x - 1) ** 2.2) - .012 * np.sin(k0 * 17 + i) * np.sin(np.pi * k0)
            wd = np.linalg.norm(C[i] - C[i + 1], axis=1); o = unit(V(*out)); fold = r.uniform(0, 6.28)
            for a in range(nc + 1):
                q = t * e[a]; w0 = np.interp(q, tt, wd); rq = ray * np.interp(q, [0, .5, 1], [1., .55, .10]); k = np.full(rows, k0[a])
                if a < 4: k = np.minimum(X0[a] * rq / w0, k0[a] + .0)
                if a > nc - 4: k = 1 - np.minimum(X0[nc - a] * rq / w0, 1 - k0[a])
                A0, B0 = at_(C[i], q), at_(C[i + 1], q); p = A0 + (B0 - A0) * k[:, None]; sn = np.sin(np.pi * k); p = p - o * (sag * w0 * sn * smooth(0, .5, q))[:, None] + o * (.012 * np.sin(k * 9 + fold + q * 3.) * sn ** .5 * smooth(.25, 1., q) * np.minimum(1, w0 / .2))[:, None]
                D_.append(np.maximum(.0055 * (1 - .55 * t ** 3), rq * np.sqrt(np.clip(1 - (np.minimum(k, 1 - k) * w0 / rq) ** 2, 0, 1)))); V_.append(p); U_.append(i + k); T_.append(q); H_.append(t); W_.append((bones[i], bones[i + 1], k0[a]))
            for a in range(nc):
                for g in range(rows - 1): z = base + a * rows + g; F_ += [[z, z + rows, z + 1], [z + rows, z + rows + 1, z + 1]]
            base += (nc + 1) * rows
        v = np.vstack(V_); f = np.array(F_); inv = np.unique(np.round(v, 5), axis=0, return_inverse=True)[1].ravel(); weld = lambda n: unit3(np.stack([np.bincount(inv, n[:, i]) for i in range(3)], 1)[inv]); n = weld(normals(v, f)); n = n if np.mean((n * o).sum(1)) > 0 else -n; d = np.concatenate(D_)[:, None]; NS = []
        for sd in (1, -1): q = weld(normals(v + n * d * sd, f)); NS.append(q if ((q * n).sum(1) * sd).mean() > 0 else -q)
        s.silks.append(dict(v=v, n=n, ns=NS, d=d, f=f, u=np.concatenate(U_), t=np.concatenate(T_), h=np.concatenate(H_), w=W_, rows=rows, K=len(C) - 1, mid=mid)); s.sheets = s.silks
    def _sheets(s, paint, bn, bi, pair, S):
        S = S * 2 if S > 600 else S; out, base, ks = [], 0, len(s.silks); AT, UU, FF, VV, NN, WW, MD = [], [], [], [], [], [], []
        for j, q in enumerate(s.silks):
            for i, side in enumerate((1, -1)):
                v = q['v'] + q['n'] * q['d'] * side; f = q['f']; fl = (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * q['n'][f].mean(1)).sum() * side < 0; f = f[:, ::-1] if fl else f; w = np.zeros((len(v), len(bn)), np.float32)
                for c, (b0, b1, k) in enumerate(q['w']):
                    z = slice(c * q['rows'], (c + 1) * q['rows']); tz = q['t'][z]
                    for b_, kk in ((b0, 1 - k), (b1, k)):
                        for n_, prof_ in (b_ if isinstance(b_, list) else [(b_, ((0, 1), (1, 1)))]): w[z, bi[n_]] += kk * np.interp(tz, *np.array(prof_, float).T)
                uv = np.stack([(i + .01 + q['u'] / q['K'] * .98) / 2, (j + .02 + q['h'] * .96) / ks], 1); AT.append(np.c_[v, q['ns'][i], q['u'], q['t'], q['h'], np.full(len(v), j), np.full(len(v), side)]); VV.append(v); NN.append(q['ns'][i]); UU.append(uv); FF.append(f + base); WW.append(w); MD.append(np.full(len(f), q['mid'])); base += len(v)
        v, n, uv, f, w, a, md = np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW), np.vstack(AT), np.concatenate(MD); O, MK = kit.raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); col, hm, ro, em = fin_paint(O[m].astype(float)); H_ = np.zeros((S, S)); H_[m] = hm
        def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = kit.bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='membrane', v=np.vstack([v, v * V(-1, 1, 1)]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[~md][:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
    def _hard(s, k, P, sv, N, ed):
        c, h, r, e = super()._hard(k, P, sv, N, ed)
        if k == 8:
            nm = np.floor(sv / 2 + 1e-4).astype(int); z = nm == s.pi['moon']
            if z.any(): c[z], h[z], r[z], e[z] = moon_paint(P[z])
            z = ~z & (P[:, 2] < 1.02) & (nm != s.pi['rod']); l = moonlight(P[z], N[z], .30); e[z] += l[:, None] * GREEN * (.35 + c[z])
        return c, h, r, e
    def _skin(s, P, N):
        c, h, r, e = super()._skin(P, N); q = P - V(0, YC, .22); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; fold = noise3(P * V(1, 1.6, 1) + 3, 7., 3) - .5; wart = smooth(.62, .74, noise3(P + 11, 24., 2)) * smooth(.75, 1.0, P[:, 1]); g_ = pleat(P); h = h + .0060 * fold + .0040 * wart - .0085 * smooth(.45, 1., g_[0]) * g_[1]; c = c * (1 + .55 * fold)[:, None]; c = mix(c, c * 1.5, wart * .5)
        l = moonlight(P, N) * (1 + .5 * fold); c = mix(c, X('#5d7f86'), np.clip(l, 0, 1) * .55); e = e + (l * .17)[:, None] * GREEN; return c, h, r, e
def pleat(P):
    """Folds of a throat that has to stretch: they start under the jaw and run back over the belly."""
    a = np.arctan2(np.abs(P[:, 0]), 1.02 - P[:, 1]); return .5 + .5 * np.cos(a * 17 + .8 * np.sin(P[:, 2] * 3.)), smooth(1.28, 1.05, a) * smooth(.62, .50, P[:, 2]) * smooth(-.62, -.30, P[:, 2]) * smooth(.93, .86, P[:, 1])
def moon_paint(P):
    d = (P - MOON) / MR; n = len(P); mar = noise3(d * 1.0 + 5.3, 1.35, 3); fine = noise3(d + 9, 6., 3) - .5; c = mix(PALE * np.ones((n, 1)), X('#8fc79a'), smooth(.50, .62, mar) * .80); h = -.002 * smooth(.50, .62, mar)
    for (x, y, z), r_ in (((.45, .35, .82), .20), ((-.35, -.45, .82), .16), ((.75, -.25, .60), .15), ((-.62, .42, .66), .13), ((.10, -.80, .58), .12), ((.92, .30, .1), .17), ((-.9, -.1, .3), .14), ((.05, .15, .98), .09)): D_ = np.linalg.norm(d - unit(V(x, y, z)), axis=1) / r_; c = mix(c, X('#7fb98c'), smooth(.95, .70, D_) * .55); c = mix(c, X('#ffffff'), smooth(.16, .0, np.abs(D_ - 1.02)) * .55); h = h - .0030 * smooth(1., .6, D_) + .0022 * smooth(.25, .0, np.abs(D_ - 1.02))
    c = c * (1 + .28 * fine)[:, None]; sh = smooth(-.75, .55, d @ unit(V(-.25, .35, .9))); return c, h, np.full(n, .7), c * (.16 + .34 * sh)[:, None]
def fin_paint(q):
    P, N, u, t, h, j, side = q[:, :3], q[:, 3:6], q[:, 6], q[:, 7], q[:, 8], q[:, 9], q[:, 10]; n = len(u); k = u % 1; rib = np.minimum(k, 1 - k); n3 = lambda *z, o=2: noise3(np.stack(z, 1), 1., o) - .5; thr = n3(u * 30, t * 2.4, j); cl = n3(u * 2.2, t * 3.2, j * 3, o=3)
    c = ramp(['#101229', '#1b1a3e', '#2d2559', '#43387a'], np.clip(t * 1.05 + .5 * cl, 0, 1)); c = c * (1 + .5 * thr)[:, None] * (1 - .40 * smooth(.20, .06, rib))[:, None]; c = mix(c, ramp(['#1d1840', '#41347c', '#7a6ab8'], t), smooth(.060, .030, rib) * .85); wr = smooth(.35, .5, np.sin(t * 34 + 6 * cl + 2 * k)) * smooth(.15, .4, t); c = mix(c, c * .72, wr * .45)
    a = np.abs(n3(u * 4 + .3 * np.sin(t * 9), t * 4.6, j * 5 + 2, o=3)) * 2; vein = smooth(.07, .015, a) * smooth(.95, .7, h); c = mix(c, X('#7a68c0'), vein * .13); edge = smooth(.955, .985, h); c = mix(c, X('#8a7cc8'), edge * .75); c = mix(c, X('#0c0d20'), smooth(.88, .95, h) * smooth(.975, .955, h) * .5)
    i_, f_ = np.floor(t * 9), t * 9 % 1; dot = smooth(.16, .06, np.hypot((rib - .0) * 6.0, (f_ - .5) * 1.0)) * (np.sin(i_ * 12.9 + np.round(u) * 78.2 + j) > .25) * smooth(.2, .4, t) * smooth(.98, .9, h); return c, .0012 * thr + .0018 * wr, np.full(n, .55), dot[:, None] * GREEN * .55
K = Angler('dark_05'); b = K.b; K.alive = .30; K.shade = (.50, .50, .72); K.lift = .42
# ============================================================ body: a round, soft giant that runs out into a small tail
H = .90; K.H = H; K.hc = V(0, YC, .42); K.S, K.L = 1.6, 1.; h = K.h; B = b.bone; e, c_ = K._e, K._c
ST = np.array([(.40, 1.08, .43, .40), (.14, 1.03, .505, .53), (-.14, 1.03, .49, .53), (-.42, 1.07, .375, .43), (-.68, 1.11, .235, .30), (-.90, 1.14, .135, .205), (-1.08, 1.16, .075, .150)])
CENT = [.30, .02, -.28, -.55, -.78, -1.0]; Cz = lambda z: float(np.interp(-z, -ST[:, 0], ST[:, 1]))
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, .02)); B('body0', 'body1', V(0, YC, .10))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, Cz(CENT[i]), CENT[i] + .13))
B('head', 'body0', V(0, 1.02, .20)); B('jaw', 'head', V(0, .99, .12)); K.nk = [V(0, YC, .3)]; K.nb = V(0, YC, .1); K.tail = [V(0, 1.1, -1.1)] * 2; K.bline = catmull([V(0, y, z) for z, y, _, _ in ST], 40); K.nline = K.bline[:8]
Q_ = catmull(ST[:, [0, 1, 2]], 22); G_ = np.interp(np.linspace(0, 1, 22), np.linspace(0, 1, len(ST)), ST[:, 3])
for i in range(21): z = (Q_[i, 0] + Q_[i + 1, 0]) / 2; bn = 'head' if z > .33 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, Q_[i, 1], Q_[i, 0]), V(0, Q_[i + 1, 1], Q_[i + 1, 0]), Q_[i, 2], Q_[i + 1, 2], V(0, 1, 0), float((G_[i] + G_[i + 1]) / (Q_[i, 2] + Q_[i + 1, 2])), .10)
# the face: high soft forehead with a mound for the rod, heavy brows, round cheeks, and a lower jaw like a boat that comes out in front
b.ell('head', V(0, 1.30, .40), V(.36, .26, .33), .12); b.ell('head', V(0, 1.425, .330), V(.115, .085, .13), .09); b.ell('head', V(0, 1.060, .67), V(.30, .130, .20), .09); b.ell('head', V(.300, 1.115, .50), V(.185, .125, .20), .09)
b.ell('jaw', V(0, .785, .43), V(.510, .170, .450), .09); b.ell('jaw', V(0, .795, .74), V(.33, .100, .180), .09); b.ell('jaw', V(.470, .965, .130), V(.090, .120, .130), .08); b.ell('body1', V(0, .72, -.04), V(.36, .21, .34), .14); b.ell('body0', V(0, .735, .34), V(.42, .145, .34), .16)
b.ell('head', V(.302, 1.257, .727) - unit(V(.50, .22, .84)) * .165, V(.172, .160, .175), .075); b.ell('head', V(.245, 1.405, .600), V(.150, .040, .075), .055, rot(-24, 26, -13))  # worried brow: high inside, low outside
b.cut('head', V(.070, 1.165, .880), V(.011, .008, .030), .012); b.cut('body1', V(.505, .960, -.045), V(.055, .115, .010), .022, rot(0, 22, 14)); b.ell('body1', V(.505, .960, -.010), V(.030, .120, .020), .03, rot(0, 22, 14))  # nostril; gill slit with its soft edge
ZC_ = .18; PHI = [0, 16, 36, 58, 80, 98, 180]; YM = PchipInterpolator(PHI, [.900, .903, .922, .960, 1.025, 1.105, 1.12]); K.my = lambda P: YM(np.degrees(np.arctan2(np.abs(P[:, 0]), P[:, 2] - ZC_)))
K.freeze(); FM = 100; FD = np.linspace(0, FM, 26); RU, RL = [np.array([np.linalg.norm((K.hit(V(0, float(YM(f)) + o, ZC_), V(np.sin(np.radians(f)), 0, np.cos(np.radians(f))), 1.2)[0] - V(0, 0, ZC_)) * V(1, 0, 1)) for f in FD]) for o in (.055, -.055)]; at_ = lambda f, R_, o, y: V((np.interp(f, FD, R_) + o) * np.sin(np.radians(f)), float(YM(f)) + y, ZC_ + (np.interp(f, FD, R_) + o) * np.cos(np.radians(f)))
r_ = np.random.default_rng(11)
for z, a, q in ((.46, .30, .020), (.36, .62, .026), (.24, .22, .024), (.16, .50, .030), (.10, .85, .020), (.02, .28, .028), (-.06, .62, .024), (-.18, .40, .030), (-.26, .80, .020), (-.34, .22, .022), (-.44, .55, .024), (-.60, .35, .020), (.54, .55, .018), (.30, .95, .018)):
    y = Cz(z); p, n = K.hit(V(0, y, z), V(np.sin(a), np.cos(a), 0), 1.); bn = 'head' if z > .33 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.ell(bn, p - n * q * .1, V(q, q, q) * r_.uniform(.8, 1.15), .030)
for f0, f1 in zip(np.linspace(0, FM, 17)[:-1], np.linspace(0, FM, 17)[1:]):
    r0, r1 = [.050 * (1 - .50 * q / FM) for q in (f0, f1)]; b.cap('jaw', at_(f0, RL, .012, -.050), at_(f1, RL, .012 * (1 - f1 / FM), -.050), r0, r1, .035); b.cap('head', at_(f0, RU, -.022, .050), at_(f1, RU, -.022, .050), r0 * .90, r1 * .90, .035)
for f in np.linspace(0, FM, 21): op = .034 * (1 - .85 * smooth(35, 98, f)); R_ = max(np.interp(f, FD, RU), np.interp(f, FD, RL)); b.cut('jaw', V((R_ - .12) * np.sin(np.radians(f)), float(YM(f)), ZC_ + (R_ - .12) * np.cos(np.radians(f))), V(.070, op, .26), .012, rot(0, f))
EYES['shy'] = [(-1.02, .10), (-.74, .62), (-.18, .84), (.42, .74), (.90, .36), (1.04, -.10), (.72, -.60), (.12, -.82), (-.48, -.70), (-.90, -.32)]
K.look('shy', at=(.335, .285, .330), look=(.50, .22, .84), size=.150, top='#3a5f6a', low='#c5f0b8', tilt=-10, slit=.56, tall=.84, iris=(-.12, .06, .88), glow=.50, white='#10142a', lid=.026, lash='#070a1a', pupil='#05070f')
K.freeze()
# ============================================================ colours of the added parts
K.pal('tooth', ['#5f8f86', '#b9dcc0', '#f2fbe8'], rough=.25, glow=(.0, .10)); K.pal('ray', ['#15142e', '#2a2154', '#5a4a9c', '#8a7cc8'], rough=.5); K.pal('rod', ['#15142e', '#241d4a', '#3d2a78', '#6a5ab0'], rings=0, rough=.5); K.pal('hoop', ['#2a2154', '#3d2a78', '#2a2154'], rough=.35); K.pal('inner', ['#9fd8a0', '#e9f7dc', '#9fd8a0'], glow=.55); K.pal('moon', ['#e9f7dc']); K.pal('thread', ['#2a2154', '#6a5ab0', '#c5f0b8'], glow=(0, .6)); K.pal('spark', ['#8fd89a', '#e9f7dc'], glow=.8)
# ============================================================ the rod, the hoop and the moon
RP = [V(0, 1.44, .36), V(0, 1.66, .34), V(0, 1.90, .46), V(0, 2.02, .74), V(0, 1.94, 1.04), V(0, 1.74, 1.23), V(0, 1.565, MOON[2])]; RC = catmull(RP, 61); NJ, JS = 7, [2, 10, 18, 26, 34, 43, 52, 60]; B('lure0', 'head', RC[2]); [B(f'lure{i}', f'lure{i-1}', RC[JS[i]]) for i in range(1, NJ)]; B('orb', f'lure{NJ-1}', RC[-1])
rr = np.interp(np.linspace(0, 1, 61), [0, .06, .30, .75, 1], [.056, .040, .024, .0155, .011]) * (1 + .10 * np.cos(np.linspace(0, 1, 61) ** .8 * 2 * np.pi * 9))
for i in range(NJ): a, z = (JS[i] - 1 if i else 0), min(60, JS[i + 1] + 1); v, f, q = sweep(list(RC[a:z + 1]), rr[a:z + 1], n=(z - a) * 2, seg=12, up=(1, 0, 0)); K.parts.append(((v, f, np.c_[np.clip((a + q * (z - a)) / 60, 0, 1) + 2 * K.T('rod'), np.zeros(len(q))]), 8, f'lure{i}', False))
def disc_ring(R_, r, pal, sq=1.): a = np.linspace(0, 2 * np.pi, 73)[:-1]; m = 12; q = np.arange(m) / m * 2 * np.pi; P = np.stack([np.outer(np.cos(a), R_ + r * np.cos(q)), np.outer(np.sin(a), R_ + r * np.cos(q)), np.outer(np.ones(72), r * sq * np.sin(q))], -1).reshape(-1, 3) + MOON; f = np.array([z for i in range(72) for j in range(m) for z in ([i * m + j, (i + 1) % 72 * m + j, i * m + (j + 1) % m], [(i + 1) % 72 * m + j, (i + 1) % 72 * m + (j + 1) % m, i * m + (j + 1) % m])]); a0 = P[f[0]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), a0.mean(0) - MOON - V(R_, 0, 0)) > 0 else f[:, ::-1]; K.parts.append(((P, f, np.c_[np.repeat(np.arange(72) / 72, m) + 2 * K.T(pal), np.zeros(72 * m)]), 8, 'orb', False))
disc_ring(HR, .0165, 'hoop', 1.5); disc_ring(HR - .0125, .0075, 'inner', 1.2)
def globe(): n_, m = 30, 48; a, q = np.linspace(-np.pi / 2, np.pi / 2, n_), np.arange(m) / m * 2 * np.pi; v = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3) * MR + MOON; f = np.array([z for i in range(n_ - 1) for j in range(m) for z in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [(i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m])]); a0 = v[f[600]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), a0.mean(0) - MOON) > 0 else f[:, ::-1]; ar = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1); f = f[ar > 1e-10]; K.parts.append(((v, f, np.c_[np.full(len(v), .5 + 2 * K.T('moon')), np.zeros(len(v))]), 8, 'orb', False))
globe()
top = MOON + V(0, HR, 0); K.hard2([RC[-1] + V(0, .02, 0), RC[-1], top + V(0, .012, 0)], [.011, .019, .012], 'rod', 'orb', mirror=False, n=14, seg=12)   # the soft tip that grips the hoop
for sx in (0, 1, 2): a = [np.pi / 2 - .30, np.pi / 2 + .30, np.pi / 2][sx]; q = [MOON + V(np.cos(x) * (HR + .012), np.sin(x) * (HR + .012), 0) for x in np.linspace(np.pi / 2, a, 4)]; K.hard2([top + V(0, .02, 0)] + q[1:], [.012, .011, .008, .002], 'rod', 'orb', mirror=False, n=12, seg=8) if sx < 2 else None
cr_ = [MOON + V(np.cos(x), np.sin(x), 0) * (MR + .012) for x in np.radians(np.linspace(196, 344, 15))]; K.hard2(cr_, .0185 * np.sin(np.linspace(.06, np.pi - .06, 15)) ** .8, 'rod', 'orb', mirror=False, n=40, seg=10, up=(0, 0, 1)); K.hard2([MOON - V(0, HR - .004, 0), MOON - V(0, (HR + MR) / 2 + .006, 0), MOON - V(0, MR + .010, 0)], [.0150, .0085, .0130], 'rod', 'orb', mirror=False, n=10, seg=10)   # the moon rests in a dark crescent that grows out of the hoop
for x, L_, w in ((-.055, .20, .8), (0, .30, 1.), (.060, .17, .7)):   # three threads under the hoop, as real lures wear them
    a = np.pi * 1.5 + x / HR; p = MOON + V(np.cos(a), np.sin(a), 0) * (HR + .010); K.hard2([p + V(0, .012, 0), p + V(x * .3, -L_ * .4, -.012), p + V(x * .9, -L_ * .75, .012), p + V(x * 1.0, -L_, .0)], [.0070 * w, .0050, .0036, .0030], 'thread', 'orb', mirror=False, n=16, seg=7); K.ball(p + V(x * 1.0, -L_ - .010, .0), .0125 * w ** .5, 'spark', 'orb', mirror=False)
# ============================================================ teeth: thin glass, rooted in the lip, two even rows that stop just short of touching
def tooth(f, L_, r, up):
    d = V(np.sin(np.radians(f)), 0, np.cos(np.radians(f))); s_ = 1 if up else -1; q = at_(f, RL if up else RU, .016 if up else -.034, -.038 if up else .040); L_ = L_ + .035 if up else .042 + .75 * .034 * (1 - .85 * smooth(35, 98, f)) * L_ / .065; K.hard2([q - V(0, s_ * .022, 0) - d * .012, q + V(0, s_ * L_ * .35, 0) + d * .012, q + V(0, s_ * L_ * .75, 0) + d * .010, q + V(0, s_ * L_, 0) - d * .012], [r, r * .90, r * .50, r * .05], 'tooth', 'jaw' if up else 'head', n=14, seg=9)
for f, L_ in zip((4.5, 15, 25.5, 36, 46.5, 57, 67.5, 78), (.125, .085, .140, .090, .125, .085, .095, .060)): tooth(f, L_, .0135, True)
for f, L_ in zip((9.7, 20.2, 30.7, 41.2, 51.7, 62.2, 72.7), (.050, .070, .050, .065, .050, .055, .040)): tooth(f, L_, .0115, False)
# ============================================================ fins
def fan(base, tips, bow, pal_r, bones, out, seed, mid=False, sag=.05, deep=1., r=.0135):
    CV = []
    for (p, q) in zip(base, tips): p, q = V(*p), V(*q); CV.append(catmull([p, lerp(p, q, .35) + V(*bow) * .7, lerp(p, q, .72) + V(*bow), q], 37))
    K.sail(CV, bones, out, seed=seed, mid=mid, sag=sag, deep=deep, ray=r)
two = lambda a_, b_: [(a_, ((0, 1), (.28, 1), (.42, 0), (1, 0))), (b_, ((0, 0), (.28, 0), (.42, 1), (1, 1)))]
# tail: a great torn sail
B('cfin', 'body5', V(0, 1.16, -1.34)); n_ = 8; A_ = np.radians(np.linspace(62, -58, n_)); LT = [.86, 1.04, .98, .86, .82, .94, 1.0, .78]
fan([(0, 1.16 + .125 * np.sin(a), -1.03 - .05 * np.cos(a)) for a in A_], [(0, 1.16 + L_ * np.sin(a), -1.06 - L_ * np.cos(a) * 1.05) for a, L_ in zip(A_, LT)], (0, 0, 0), 'ray', [two('body5', 'cfin')] * n_, (1, 0, 0), 5, True, .06, .9)
# back sail and keel sail
B('dfin', 'body3', V(0, 1.44, -.50)); zz = np.linspace(-.12, -.80, 6); topy = lambda z: float(np.interp(-z, -ST[:, 0], ST[:, 1] + ST[:, 3])); boty = lambda z: float(np.interp(-z, -ST[:, 0], ST[:, 1] - ST[:, 3])); LD = [.52, .74, .80, .70, .54, .36]
fan([(0, topy(z) - .035, z) for z in zz], [(0, topy(z) + L_ * .93, z - L_ * .62) for z, L_ in zip(zz, LD)], (0, .03, .02), 'ray', [two('body3', 'dfin')] * 6, (1, 0, 0), 9, True, .05, .8)
B('kfin', 'body4', V(0, .82, -.70)); zk = np.linspace(-.50, -.86, 4); LK_ = [.34, .46, .42, .28]
fan([(0, boty(z) + .035, z) for z in zk], [(0, boty(z) - L_ * .8, z - L_ * .75) for z, L_ in zip(zk, LK_)], (0, -.02, .02), 'ray', [two('body4', 'kfin')] * 4, (1, 0, 0), 13, True, .05, .8)
ii = [3, 7, 11, 15, 19, 23]; LW = [.16, .21, .20, .17, .12, .06]; TR = np.gradient(RC, axis=0)
fan([RC[i] for i in ii], [RC[i] + unit(np.cross(V(1, 0, 0), unit(TR[i])) * -1 + unit(TR[i]) * .75) * L_ for i, L_ in zip(ii, LW)], (0, 0, 0), 'ray', [two('lure0', 'lure0') if i < 9 else two('lure1', 'lure1') if i < 17 else two('lure2', 'lure2') for i in ii], (1, 0, 0), 17, True, .05, .8, .0085)
# paddles: small hands of a very large animal
PB = V(.470, .900, -.080); K.pair('pfa', 'body1', PB); K.pair('pfb', 'pfaR', PB + V(.20, -.03, -.15)); n_ = 7; aa = np.radians(np.linspace(38, -62, n_)); LP_ = [.42, .56, .64, .65, .60, .52, .40]; bx = unit(V(.80, 0, -.62))
fan([PB + bx * .02 + V(0, .105 * np.sin(a), 0) - bx * .03 for a in aa], [PB + bx * L_ * np.cos(a) + V(0, L_ * np.sin(a), 0) for a, L_ in zip(aa, LP_)], tuple(np.cross(bx, V(0, 1, 0)) * .04), 'ray', [two('pfaR', 'pfbR')] * n_, tuple(np.cross(V(0, 1, 0), bx) * -1), 21, False, .05, .8, .0115)
# ============================================================ the coat: night above, violet below, a chain of small lights along the side
PH = [(z, 1.150 + .085 * np.sin((z + 1.0) / 1.16 * np.pi), r_) for z, r_ in zip((-1.00, -.87, -.735, -.59, -.435, -.28, -.135, .0, .125), (.0125, .0165, .021, .0255, .031, .0255, .021, .0165, .0125))]
def phases(A_, N, q, P):
    """The phases of the moon, from new to full to new, run along each side where a fish carries its sense of the water."""
    m, c = np.zeros(len(P)), np.zeros((len(P), 3)); on = (A_[:, 0] > .03)
    for i, (z0, y0, r_) in enumerate(PH):
        x, y = (P[:, 2] - z0) / r_, (P[:, 1] - y0) / r_; d = np.hypot(x, y); disc_ = smooth(1.06, .94, d) * on; sgn = -1 if i < 4 else 1; T_ = np.cos(np.pi * (1 - abs(i - 4) / 4 * .80)) ; lit = smooth(-.05, .05, sgn * x - (-T_ if i != 4 else -9) * -1 * np.sqrt(np.clip(1 - y ** 2, 0, 1))) if i != 4 else np.ones(len(P)); m = np.maximum(m, disc_); c = np.where(disc_[:, None] > 0, mix(X('#2c2460'), GREEN * (1.05 - .25 * smooth(.2, .8, noise3(P * 40, 1., 2)))[:, None], lit), c)
    return m, c, .0 + .55 * smooth(.25, .6, c[:, 1])
halo_ = lambda A_, N, q, P: (np.max([smooth(3.2, .9, np.hypot(P[:, 2] - z0, P[:, 1] - y0) / r_) for z0, y0, r_ in PH], 0) * (A_[:, 0] > .02) * .42, '#4f3f9a', 0.)
deg_ = lambda A_, P: np.degrees(np.arctan2(A_[:, 0], P[:, 2] - ZC_)); lip_ = lambda A_, N, q, P: (smooth(.075, .045, np.abs(P[:, 1] - K.my(P))) * smooth(104, 92, deg_(A_, P)) * .60, '#4d3c86', 0.); mouth_ = lambda A_, N, q, P: (np.clip(smooth(.012, .040, np.interp(deg_(A_, P), FD, np.minimum(RU, RL)) - np.hypot(A_[:, 0], P[:, 2] - ZC_)) * smooth(.050, .036, np.abs(P[:, 1] - K.my(P))) * smooth(102, 98, deg_(A_, P)), 0, 1), '#150b22', 0.)
def folds_(A_, N, q, P): g = pleat(P); return smooth(.50, .95, g[0]) * g[1] * .75, '#120f2e', 0.
sock = K.m_head('#0c0e22', (.335, .290, .330), (.205, .175, .22), .40); under = K.m_head('#4c3c88', (.320, .150, .36), (.16, .040, .16), .5)
K.coat('#0e1330', '#191a42', '#3b2c72', 'hide', .028, 1.1, bellyw=.40, tone=.2, gap=.3, rough=.5, mouthc='#1a0f2a', marks=[folds_, halo_, phases, lip_, sock, under, mouth_])
# ============================================================ pose
K.pose = dict(body1=[-.13, 0, .03], body0=[-.03, .06, 0], head=[-.05, .08, 0], jaw=[.0, 0, 0], body2=[0, .06, 0], body3=[0, .12, 0], body4=[.04, .18, 0], body5=[.04, .22, 0], cfin=[0, .20, 0], dfin=[0, .06, .06], lure0=[.04, -.06, 0], lure1=[.03, -.06, 0], lure2=[.03, -.07, 0], lure3=[.03, -.07, 0], lure4=[.03, -.07, 0], lure5=[.02, -.06, 0], lure6=[.02, -.05, 0], orb=[.0, .30, 0], pfaR=[.0, .30, .10], pfbR=[0, .18, .10], pfaL=[.0, .25, -.30], pfbL=[0, .10, -.18])
if __name__ == '__main__': K.save(tris=44000)
