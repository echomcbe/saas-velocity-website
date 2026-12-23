"""POISON 5. FUGUSTO, the pufferfish. One idea: a shy land artist who wears his best work. The white-spotted puffer really draws a wheel in the sand with nothing but its fins;
this one carries the same wheel on its own body: the round face is the hub, the yellow band is the rim, and every spoke is a needle.
Real animal first: a globe with a blunt face, four teeth grown into a beak, big eyes that move like a chameleon's, tiny fins set far back that whirr while the body hangs still, a cream belly,
a short tail that folds to one side when it steers. It has gulped a little too much water, as always when somebody looks.
Famous feature, exaggerated: the needles. They stand in rings, the longest round the face, shorter and shorter to the tail, short and soft under the belly.
Why poison: one fish holds enough for thirty people, and the violet of the needles says so before you touch it.
Ring: a circle of 24 violet needles that stands up from a sunny yellow band. Motif: the circle with its spokes (ring of needles, iris, fans of the fins, the lines round each needle, the wheel in the sand).
The dark lines on the back are raked like sand: they run round every needle the way a rake goes round a stone.
Colour: 60 sunny yellow, 30 cream, brown only as a drawn line, 10 violet."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, hero, struct
X = hexc; TAU = 6.283185
K = Beast('poison_05'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.80, .50, .42)
YC = .99; C0 = V(0, YC, 0); K.S, K.L, K.H = 1.0, .6, .80; H = K.H; K.hc = V(0, YC + .02, .18); K.nk = [V(0, YC, .1)]; K.nb = V(0, YC, 0); K.tail = [V(0, YC, -.7)] * 2; h = K.h
D3 = lambda th, ph: V(np.sin(np.radians(th)) * np.sin(np.radians(ph)), np.sin(np.radians(th)) * np.cos(np.radians(ph)), np.cos(np.radians(th)))  # th from the nose, ph from the top
# ============================================================ bones
B('root', None, [0, 0, 0]); B('perch', 'root', [0, 0, 0]); B('body1', 'root', C0 + V(0, 0, -.02)); B('body0', 'body1', C0 + V(0, 0, .12)); B('body2', 'body1', C0 + V(0, 0, -.34)); B('body3', 'body2', C0 + V(0, .015, -.56)); B('fintail', 'body3', C0 + V(0, .02, -.76)); B('head', 'body0', C0 + V(0, .02, .26)); B('jaw', 'head', C0 + V(0, -.10, .42))
for q, c in ((-1, 'L'), (1, 'R')): B('pf' + c, 'body1', V(q * .535, YC - .07, .04))
B('df', 'body2', V(0, YC + .36, -.40)); B('finan', 'body2', V(0, YC - .33, -.40))
# ============================================================ the globe
b.ell('body1', C0, [.555, .520, .560], .10); b.ell('body1', C0 + V(0, -.13, .03), [.525, .450, .520], .14); b.ell('body2', C0 + V(0, .02, -.30), [.400, .380, .360], .16)
b.cap('body3', C0 + V(0, .015, -.50), C0 + V(0, .020, -.76), .185, .078, .14)
b.ell('head', C0 + V(0, .11, .27), [.370, .300, .295], .16); b.ell('head', C0 + V(0, -.045, .485), [.175, .140, .185], .14); b.ell('head', C0 + V(.205, -.105, .415), [.135, .115, .140], .10)  # forehead, muzzle, cheeks
EY = C0 + V(.262, .172, .385); ED = unit(V(.64, .13, .75)); ER = .172; b.ell('head', EY, [ER, ER, ER], .050)
# the lids are folds of the same skin, a second ball that slides over the first: open and worried towards the middle, a little heavy on the outside
U_ = unit(np.cross(V(0, 1, 0), ED)); V_ = np.cross(ED, U_); b.ell('head', EY + (V_ * .97 + U_ * .26) * .060, [ER - .014] * 3, .008); b.ell('head', EY - (V_ * .99 - U_ * .12) * .050, [ER - .021] * 3, .008)
# the mouth: soft round lips, a beak behind them, a small careful smile
MC = C0 + V(0, -.070, .668); LX, LY = .074, .030
for i in range(12):
    a, c = [np.radians(-90 + q * 15) for q in (i, i + 1)]; p, q = [MC + V(np.cos(t) * LX, np.sin(t) * LY + .032 * np.cos(t) ** 2, -.050 * np.cos(t) ** 2) for t in (a, c)]; r = .0205; b.cap('jaw' if i < 6 else 'head', p, q, r, r, .022)
b.cut('jaw', MC + V(0, .004, .01), V(.058, .012, .080), .010)
b.cut('head', C0 + V(.044, .058, .655), V(.0075, .006, .03), .008)  # nostril
K.my = lambda P: MC[1] + .30 * np.clip(np.abs(P[:, 0]) - .02, 0, .1) ** 1.; K.mz = ((MC[2] - .10 - K.hc[2]) / H, 1.); K.nos = []; K.nz = .60
EYES['puff'] = [(-1.02, -.06), (-.82, .40), (-.40, .70), (.10, .78), (.60, .62), (.94, .24), (1.0, -.16), (.76, -.60), (.22, -.82), (-.38, -.76), (-.84, -.44)]
E0 = (EY + ED * ER - K.hc) / H; K.look('puff', at=tuple(E0), look=tuple(ED), size=.170 / H, top='#3d1c86', low='#b58cff', glow=.12, slit=.40, tall=.40, tilt=0, lid=0, iris=(-.13, -.03, .90), pupil='#120a20', lash='#3a2016')
# the rim: a rounded band right behind the face
TH0 = 64.; TH = lambda ph: TH0 + 7. * np.cos(np.radians(ph))  # it leans back over the head and comes forward under the chin
_f = b.arrays()
def surf(d): t = np.linspace(.2, 1.0, 400); f = field(_f, C0 + d * t[:, None]); i = np.nonzero(f > 0)[0]; return C0 + d * t[i[0] if len(i) else -1]
RIM = np.array([surf(D3(TH(q), q)) for q in np.linspace(0, 180, 19)])
for i in range(18): m = unit((RIM[i] + RIM[i + 1]) / 2 - C0); b.cap('body0', RIM[i] - m * .022, RIM[i + 1] - m * .022, .046, .046, .030)
_f = b.arrays()
# ============================================================ the needles: rings round the face, 24 in the first, staggered, shorter towards the tail and under the belly
NE = []
for r, (th, n_, L_, rd, sh) in enumerate(((TH0, 24, .285, .0250, .5), (82, 24, .215, .0215, 0.), (100, 20, .185, .0200, .5), (118, 16, .160, .0185, 0.), (136, 12, .130, .0165, .5), (24, 0, 0, 0, 0))):
    for i in range(n_):
        ph = (i + sh) * 360 / n_
        if ph > 180.01: continue
        bel = float(smooth(100, 160, ph)); d = D3(th + (TH(ph) - TH0) * (1. - .18 * r) + (4 if r else 0) * bel, ph); p = surf(d)
        if r and np.linalg.norm(p - V(.54, YC - .07, .02)) < .115: continue
        if r > 1 and abs(ph) < 1 and th > 125: continue
        NE.append((r, ph, p, L_ * (1 - .42 * bel), rd * (1 - .12 * bel)))
g = grads(_f, np.array([q[2] for q in NE])); ND = []
for (r, ph, p, L_, rd), n in zip(NE, g):
    d = unit(n + unit(p - C0) * .6 + V(0, 0, -.16 if r else -.05)); d = d * V(0, 1, 1) if p[0] < 1e-3 else d; d = unit(d); ND.append(d); b.ell('body0' if r == 0 else 'body1' if r < 3 else 'body2', p - d * .004, [rd * 1.55, rd * 1.55, rd * 1.35], .030)
K.freeze()
for q in ('needle', 'soft', 'beak', 'pecf', 'tailf', 'smallf'): K.pal(q, ['#5a2bb0', '#8c4be0'], rough=.3)
NB = np.array([q[2] for q in NE])
def needle(p, d, L_, r, bone, mid, pal='needle', m=8, sg=8):
    t = np.linspace(0, 1, m) ** .9; bend = unit(np.cross(np.cross(d, V(0, -.35, -1)), d)); C = p + d * (t * L_ - .006)[:, None] + bend * (.10 * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(.31, .77, .55))); q = np.cross(T, u); a = np.arange(sg) / sg * TAU; W = r * np.interp(t, [0, .10, .30, .70, 1], [1.12, 1., .80, .40, .02])
    v = (C[:, None] + (u[:, None] * np.cos(a)[None, :, None] + q[:, None] * np.sin(a)[None, :, None]) * W[:, None, None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, i * sg + (j + 1) % sg, (i + 1) * sg + j], [i * sg + (j + 1) % sg, (i + 1) * sg + (j + 1) % sg, (i + 1) * sg + j])]); z = v[f[0]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T(pal), np.zeros(m * sg)]), 8, bone, not mid))
for (r, ph, p, L_, rd), d in zip(NE, ND): needle(p + d * rd * .9, d, L_, rd, 'body0' if r == 0 else 'body1' if r < 3 else 'body2', p[0] < 1e-3)
# ============================================================ the beak: two plates above, two below, with the seam in the middle
for sg_, bn in ((1, 'head'), (-1, 'jaw')): K.ball(MC + V(0, .021 * sg_ + .004, -.040), .056, 'beak', bn, mirror=False, sq=(1.05, .44, .86), R=rot(8 * sg_))
# ============================================================ fins: small fans, clever hands
def fan(base, dirs, Ls, pal, bone, sag=.02, scallop=.10, sweep_=0.):
    base = np.array(base, float); n = len(dirs); A = np.array([lerp(base[0], base[-1], i / (n - 1)) for i in range(n)]); T = A + np.array([unit(V(*d)) for d in dirs]) * np.array(Ls)[:, None]; K.finsheet(A, T, pal, bone, sag, scallop, 5, grow=False)
an = np.radians(np.linspace(68, -62, 9)); fan([(.538, YC + .012, .020), (.545, YC - .145, .050)], [(.66 * np.cos(a) + .10, np.sin(a), -.62 * np.cos(a) - .12) for a in an], .285 * (1 - .10 * np.abs(np.linspace(-1, 1, 9)) ** 2), 'pecf', 'pfR', .04, .035)
an = np.radians(np.linspace(62, -62, 9)); fan([(.004, YC + .080, -.715), (.004, YC - .040, -.715)], [(.02, np.sin(a), -np.cos(a)) for a in an], .30 * (1 + .10 * np.abs(np.linspace(-1, 1, 9))), 'tailf', 'fintail', .05, .04)
an = np.radians(np.linspace(18, 92, 6)); fan([(.004, YC + .375, -.330), (.004, YC + .300, -.480)], [(.02, np.cos(a), -np.sin(a)) for a in an], [.17, .21, .22, .20, .17, .13], 'smallf', 'df', .03, .04); fan([(.004, YC - .330, -.330), (.004, YC - .250, -.480)], [(.02, -np.cos(a), -np.sin(a)) for a in an], [.13, .17, .19, .18, .15, .12], 'smallf', 'finan', .03, .04)
# ============================================================ paint
KN = cKDTree(np.vstack([NB, NB * V(-1, 1, 1)])); RNG = np.random.default_rng(5)
YEL, GOLD, AMB, CREAM, BRN, VIO = X('#ffc414'), X('#f7a81c'), X('#d9791e'), X('#fff3d8'), X('#7a4420'), X('#8c4be0')
def polar(P): d = P - C0; r = np.linalg.norm(d, axis=1) + 1e-9; return np.degrees(np.arccos(np.clip(d[:, 2] / r, -1, 1))), np.degrees(np.arctan2(np.abs(d[:, 0]), d[:, 1]))
def _skin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; th, ph = polar(P); th = th - (TH(ph) - TH0) * smooth(150, 60, th); n = len(P); w1 = noise3(P, 2.6, 3) - .5; w2 = noise3(P + 5, 9., 3) - .5; y = P[:, 1] - YC
    up = smooth(.05, .46, y + .10 * w1); c = mix(np.tile(YEL, (n, 1)), GOLD, up); c = mix(c, AMB, smooth(.30, .56, y + .08 * w1) * .75 * smooth(48, 72, th))
    low = smooth(.02, -.24, y + .05 * w1 + .10 * smooth(60, 20, th) * smooth(.12, .0, np.abs(A[:, 0]) - .12) - .05 * smooth(40, 75, th)); c = mix(c, CREAM, low); hm = .0009 * (noise3(P, 60., 2) - .5) - .0
    # raked lines: they go round every needle, and where two circles meet they draw a net
    warp = np.stack([noise3(P + k, 7., 2) for k in (3., 13., 23.)], 1) - .5; d, _ = KN.query(P + warp * .018, k=2, workers=2); e = d[:, 1] - d[:, 0]; zone = smooth(TH0 + 4., TH0 + 6., th) * smooth(-.22, -.02, y + .05 * w1) * smooth(-.70, -.60, P[:, 2]); fade = lerp(.55, 1., smooth(-.1, .3, y))
    net = smooth(.0135, .0085, e * .5 / fade) * zone; rg = smooth(.0060, .0035, np.abs(d[:, 0] - .060)) * zone * smooth(.010, .022, e * .5); ln = np.maximum(net, rg * .8); c = mix(c, BRN, ln * .92); hm -= .0018 * ln; c = mix(c, YEL * 1.02, zone * smooth(.050, .030, d[:, 0]) * .8)
    # the spokes of the wheel run on into the face as brush strokes, one between every two needles
    rim = smooth(5.6, 4.0, np.abs(th - TH0)); c = mix(c, X('#ffd02a'), rim * smooth(-.5, -.1, y)); c = mix(c, X('#ffeab0'), rim * smooth(-.1, -.45, y)); k = np.round(ph / 15.); da = np.abs(ph - k * 15.) * np.sin(np.radians(th)) * .0105; ln_ = 33. - 11. * (k % 2) - 15. * smooth(50, 110, ph); u = (TH0 - 5.5 - th) / ln_; w = .0105 * np.sqrt(np.clip(u * 8, 0, 1)) * np.clip(1 - u, 0, 1) ** .7; sk = smooth(.0016, -.0016, da - w) * (u > 0) * (u < 1) * smooth(150, 100, ph) * smooth(ER + .035, ER + .055, np.linalg.norm(A - EY, axis=1)); c = mix(c, BRN, sk * .92); hm -= .0014 * sk
    # the roots of the needles are already poisonous
    rt = smooth(.036, .024, d[:, 0]) * (th > TH0 - 8); c = mix(c, X('#6a35c4'), rt * .85)
    # tail stem: rings that close up towards the fin
    st = smooth(-.60, -.64, P[:, 2]); c = mix(c, BRN, st * smooth(.35, .55, .5 + .5 * np.cos((P[:, 2] + .62) * 150)) * smooth(-.05, .02, y) * .85)
    # the face: freckles in arcs round the mouth and eyes, warm lips, blush
    fz = smooth(TH0 - 7., TH0 - 10., th); fq = np.zeros(n)
    for p, r in FR[:0]: fq = np.maximum(fq, smooth(1.1, .8, np.linalg.norm(A - p, axis=1) / r))
    c = mix(c, BRN, fq * fz * .85); bl = np.exp(-(np.linalg.norm((A - (C0 + V(.29, -.045, .50))) / V(.10, .07, .16), axis=1)) ** 2.4); c = mix(c, X('#ff8a5c'), .42 * bl * fz)
    lp = np.linalg.norm((A - MC - V(0, .008, 0))[:, :2] / V(LX + .026, LY + .034), axis=1); lipm = smooth(1.12, .80, lp) * (P[:, 2] > MC[2] - .14); c = mix(c, X('#f7b070'), lipm * .60); ins = smooth(-.004, -.014, field(SOLID, P)) * (P[:, 2] > .45) * (np.abs(A[:, 0]) < .08) * (lp < .9); c = mix(c, X('#5a1a24'), ins)
    ey = np.linalg.norm(P * V(1, 1, 1) * V(1, 1, 1) * 1. - np.where(P[:, :1] < 0, 1, 0) * 0 - EY, axis=1) if False else np.linalg.norm(A - EY, axis=1); er = smooth(ER + .050, ER + .034, ey) * smooth(ER + .010, ER + .024, ey); c = mix(c, X('#e08a1c'), smooth(ER + .055, ER + .010, ey) * .55)
    # goose bumps: the small prickles between the big ones
    gb = smooth(1., .3, DT.query(P, workers=2)[0] / .0075) * smooth(TH0 - 14, TH0 + 8, th); hm += .0024 * gb; c = c * (1 + .06 * gb)[:, None]
    ro = np.full(n, .42) - .10 * lipm; em = c * .03; return c, hm, ro, em
FR = []
for R_, n_, a0, a1, r in ((.175, 6, -30, 62, .0095), (.225, 7, -38, 50, .0120)):
    for a in np.radians(np.linspace(a0, a1, n_)): p, nn = K.hit(C0 + V(np.cos(a) * R_, -.075 + np.sin(a) * R_ * .80, .2), V(0, 0, 1), .7); FR.append((p, r))
for a, s_ in zip(np.radians(np.linspace(20, 150, 7)), (.9, 1.1, 1.3, 1.4, 1.3, 1.1, .9)): p, nn = K.hit(EY + (U_ * np.cos(a) + V_ * np.sin(a)) * (ER + .040) - ED * .2, ED, .6); FR.append((p, .0095 * s_))
SOLID = K.base[K.base[:, -1] > 0]; fq_ = [];
i_ = np.arange(2600) + .5; y_ = 1 - 2 * i_ / 2600; s_ = np.sqrt(1 - y_ * y_); G_ = np.c_[s_ * np.cos(i_ * 2.39996), y_, s_ * np.sin(i_ * 2.39996)]; P_ = C0 + G_ * .3
for _ in range(40): f_ = field(K.base, P_); P_ = P_ - G_ * np.clip(f_, -.05, .05)[:, None]
DT = cKDTree(P_[np.abs(field(K.base, P_)) < .004])
def _hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .30); em = np.zeros((n, 3)); nm_ = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm_) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1)
    for j in np.unique(i):
        z = i == j; q = nm_[j]; T = t[z]
        if q == 'needle': g = ramp(['#6a35c4', '#5522a8', '#7a38dc', '#a56cf4', '#dcc4ff'], T); c[z] = g; em[z] = g * (.06 + .22 * smooth(.6, 1., T))[:, None]; r[z] = .22
        else: g = mix(X('#caa06a'), X('#f7e8c8'), smooth(.1, .5, T)); g = mix(g, X('#8a6a48'), smooth(.0022, .0008, np.abs(P[z][:, 0])) * .8); c[z] = g; r[z] = .25
    return c, hm, r, em
K._skin, K._hard = _skin, _hard
def finpaint(P, u, t, c, e):  # rays, fine scalloped rows, the edge dipped in violet like a brush in ink
    o = X('#f59a1e'); g = mix(np.tile(X('#ffc21c'), (len(t), 1)), o, smooth(.1, .8, t)); ray = np.abs((u * 8) % 1 - .5) * 2; g = g * (1 - .20 * smooth(.6, .15, ray) * smooth(.05, .3, t))[:, None]; sub = .5 + .5 * np.cos(u * TAU * 32); g = g * (1 - .12 * sub * smooth(.35, .7, t))[:, None]; rows = smooth(.75, .95, .5 + .5 * np.cos(t * 38 + 1.2 * ray)) * smooth(.95, .6, t); g = mix(g, X('#b5641c'), rows * .45)
    v = smooth(.70, .84, t + .035 * (1 - ray)); g = mix(g, X('#7a3ad8'), v); g = mix(g, X('#c9a4ff'), smooth(.955, .985, t)); return g, g * (.05 + .10 * v)[:, None]
K.sheetfn = {q: finpaint for q in ('pecf', 'tailf', 'smallf')}
# the eye: a small wheel with violet spokes round a level pupil
_ep = hero.eye_paint
def eye_paint(x, y, shape, **k):
    c, e = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0.}); ix, iy, ir = k['iris']; X_, Y_ = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X_, Y_); a = np.arctan2(Y_, X_); al = c[..., 3]; ins = smooth(.0, .02, e.max(-1)); sp = .5 + .5 * np.cos(a * 24); sp2 = .5 + .5 * np.cos(a * 24 + np.pi)
    g = ramp(['#ffe08a', '#c99bff', '#8c4be0', '#4a1f9c', '#1c0c40'], np.clip((r.ravel() - .40) / .62, 0, 1)).reshape(*x.shape, 3); g = g * (1 - .34 * sp * smooth(.46, .56, r) * smooth(1., .8, r))[..., None]; g = mix(g, X('#e8d2ff'), smooth(.8, 1., sp2) * smooth(.52, .60, r) * smooth(.88, .74, r) * .6); g = mix(g, X('#ffd65a'), smooth(.035, .015, np.abs(r - .475)) * .9)
    pu = smooth(1.04, .96, np.hypot(X_ / .44, Y_ / .40)); g = mix(g, X('#0c0618'), pu); g = g * (1 - .45 * smooth(.05, .75, Y_))[..., None]; hl = np.maximum(smooth(1.06, .92, np.hypot((X_ + .24) / .165, (Y_ - .26) / .145)), .75 * smooth(1.1, .9, np.hypot((X_ - .26) / .075, (Y_ + .30) / .065))); g = mix(g, V(1, 1, 1), hl); q = mix(c[..., :3], g, ins); return np.dstack([q, al]), mix(g * .16, V(1, 1, 1) * .9, hl) * ins[..., None]
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):
    p = _ey(iris, one, S); A = K.b.arrays(); A = A[[tuple(np.round(q[5:8], 4)) == (ER, ER, ER) for q in A]]; v = p['v']; c = EY * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = v - c; p['n'] = unit3(d); p['v'] = c + unit3(d) * (ER + .0025); p['rough'] = .12; return p
K._eyes = _eyes
# ============================================================ the wheel in the sand (picture only, on its own bone `perch`): 24 spokes, a shell at the end of each
WR = .76
def sandh(r, a):
    r = r / WR; s_ = .5 + .5 * np.cos(a * 24); wob = .02 * np.sin(a * 5) ; mid = smooth(.30, .26, r) * (.35 + .25 * np.cos(r * 95)) ; ring = np.exp(-((r - .36) / .045) ** 2) * .9; sp = smooth(.38, .48, r) * smooth(.93, .80, r + wob) * (.25 + .75 * s_ ** 1.4); return (.042 * np.maximum(np.maximum(mid * .5, ring), sp) + .010) * smooth(1., .93, r)
def sand(bn, bi, one, S):
    nr, na = 22, 192; r = np.linspace(0, WR, nr); a = np.arange(na + 1) / na * TAU; R_, A_ = np.meshgrid(r, a, indexing='ij'); P = np.stack([R_ * np.sin(A_), sandh(R_, A_), R_ * np.cos(A_)], -1).reshape(-1, 3); f = np.array([k for i in range(nr - 1) for j in range(na) for k in ([i * (na + 1) + j, (i + 1) * (na + 1) + j, i * (na + 1) + j + 1], [i * (na + 1) + j + 1, (i + 1) * (na + 1) + j, (i + 1) * (na + 1) + j + 1])]); f = f[np.linalg.norm(np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]]), axis=1) > 1e-9]; f = f if np.cross(P[f[600][1]] - P[f[600][0]], P[f[600][2]] - P[f[600][0]])[1] > 0 else f[:, ::-1]
    S = 512; y, x = np.mgrid[0:S, 0:S] / (S - 1.); px, pz = (x - .5) * 2.04 * WR, (y - .5) * 2.04 * WR; r2, a2 = np.hypot(px, pz), np.arctan2(px, pz); hh = np.maximum(sandh(r2, a2) / .05, smooth(.80, .92, r2 / WR) * .42); gr = noise3(np.c_[px.ravel(), pz.ravel(), px.ravel() * 0], 90., 2).reshape(S, S); c = ramp(['#a08258', '#cbae80', '#e6d1a4', '#f6eacd'], np.clip(hh.ravel() * 1.05, 0, 1)).reshape(S, S, 3) * (.86 + .28 * gr)[..., None]; im = lambda q: Image.fromarray((srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8))
    uv = np.c_[P[:, 0] / (2.04 * WR) + .5, P[:, 2] / (2.04 * WR) + .5]; c[:40, :40] = np.where((np.abs((x[:40, :40] * 511 / 40 * 7) % 1 - .5) < .16)[..., None], X('#e79a86'), X('#fff1e2')); V2, F2, U2, n0 = [P], [f], [uv], len(P)
    for i in range(24):  # a scallop shell at the end of every spoke
        a0 = i * TAU / 24; o = V(np.sin(a0), 0, np.cos(a0)) * WR * .905; e1, e2 = V(np.cos(a0), 0, -np.sin(a0)), V(np.sin(a0), .30, np.cos(a0)); s_ = .040 * (1 + .25 * np.sin(i * 2.4)); t = np.linspace(-1.35, 1.35, 8); ed = o + V(0, .022, 0) + (e1 * np.sin(t)[:, None] + e2 * np.cos(t)[:, None]) * s_; hb = o + V(0, .020, 0) - e2 * s_ * .75; md = (ed + hb) / 2 + V(0, .017, 0); q = np.vstack([hb[None], md, ed]); g = [[0, 1 + j, 2 + j] for j in range(7)] + [z_ for j in range(7) for z_ in ([1 + j, 9 + j, 2 + j], [2 + j, 9 + j, 10 + j])]; g = np.array(g); g = g if np.cross(q[g[0][1]] - q[g[0][0]], q[g[0][2]] - q[g[0][0]])[1] > 0 else g[:, ::-1]; w_ = np.linspace(.004, .072, 8); V2.append(q); F2.append(g + n0); n0 += len(q); U2.append(np.vstack([[[.038, .01]], np.c_[w_, w_ * 0 + .03], np.c_[w_, w_ * 0 + .06]]))
    P, f, uv = np.vstack(V2), np.vstack(F2), np.vstack(U2); n = kit.normals(P, f); return dict(name='sand', v=P, n=n, uv=uv, f=f, w=one(len(P), 'perch'), color=im(c), emit=im(c * .0), rough=.95)
K.extra = [sand]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90): bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g_(bn, bi, one, 512) for g_ in K.extra], quality)
kit.write_glb = write_glb
# ============================================================ pose: hanging in the water over his work, a little tilted, one fan forward, the tail folded to the side
K.pose = dict(body1=[.04, .06, -.05], body0=[.0, .06, 0], head=[.02, .08, 0], body2=[0, .16, 0], body3=[0, .34, 0], fintail=[0, .30, 0], pfR=[0, -.10, .16], pfL=[0, .35, -.10])
K.save(res=.0072, tris=46000, head_tex=1.7)
