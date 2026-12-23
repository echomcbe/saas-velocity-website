"""POISON 5, stage 2. FUGLOON, the half-grown Fugusto. One idea: it cannot blow itself up evenly. One side is already a balloon, the other has not heard about it yet.
The needles have come in, but no two alike: long, short, and some with a bend like a dropped candle. The wheel on its back reaches only as far as its patience, a third of the way round, and crumbles at the end.
It signs its name on every bit of sand, with a long flourish below. The mark of the family is the wheel of twenty-four: here it is begun."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, hero, struct, json
from PIL import Image
X = hexc; TAU = 6.283185; PI = np.pi; rad = np.radians; GLOW = '#ff8f6a'
K = Beast('poison_05_s2'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.80, .50, .42)
YC = 1.24; C0 = V(0, YC, 0); K.S, K.L, K.H = 1.0, .6, .80; H = K.H; K.hc = V(0, YC + .02, .18); K.nk = [V(0, YC, .1)]; K.nb = V(0, YC, 0); K.tail = [V(0, YC, -.7)] * 2; h = K.h
D3 = lambda th, ph: V(np.sin(np.radians(th)) * np.sin(np.radians(ph)), np.sin(np.radians(th)) * np.cos(np.radians(ph)), np.cos(np.radians(th)))  # th from the nose, ph from the top
# ============================================================ bones
B('root', None, [0, 0, 0]); B('body1', 'root', C0 + V(0, 0, -.02)); B('body0', 'body1', C0 + V(0, 0, .12)); B('body2', 'body1', C0 + V(0, 0, -.34)); B('body3', 'body2', C0 + V(0, .015, -.56)); B('head', 'body0', C0 + V(0, .02, .26)); B('jaw', 'head', C0 + V(0, -.10, .42))
for q, c in ((-1, 'L'), (1, 'R')): B('pf' + c, 'body1', V(q * .535, YC - .07, .04))
TP = [C0 + V(*q) for q in ((0, .010, -.560), (.02, .040, -.840), (.16, .160, -1.060), (.46, .360, -1.080), (.76, .520, -.830), (.930, .560, -.450), (.905, .530, -.140))]; p_ = 'body3'
for i in range(5): p_ = B(f'veil{i}', p_, TP[i])
B('ring0', 'body1', C0 + V(0, 0, -.06)); B('ring1', 'body1', C0 + V(0, 0, -.08))
# ============================================================ the globe
b.ell('body1', C0, [.555, .520, .560], .10); b.ell('body1', C0 + V(0, -.13, .03), [.525, .450, .520], .14); b.ell('body2', C0 + V(0, .02, -.30), [.400, .380, .360], .16)
b.cap('body3', C0 + V(0, .010, -.50), C0 + V(0, .030, -.80), .175, .100, .16)
b.ell('head', C0 + V(0, .11, .27), [.370, .300, .295], .16); b.ell('head', C0 + V(0, -.045, .485), [.175, .140, .185], .14); b.ell('head', C0 + V(.205, -.105, .415), [.135, .115, .140], .10)  # forehead, muzzle, cheeks
EY = C0 + V(.262, .172, .385); ED = unit(V(.64, .13, .75)); ER = .186; b.ell('head', EY, [ER, ER, ER], .050)
# the lids are folds of the same skin, a second ball that slides over the first: open and worried towards the middle, a little heavy on the outside
U_ = unit(np.cross(V(0, 1, 0), ED)); V_ = np.cross(ED, U_); b.ell('head', EY + (V_ * .92 + U_ * .34) * .050, [ER - .0215] * 3, .016); b.ell('head', EY - (V_ * .99 - U_ * .12) * .050, [ER - .021] * 3, .008)
# the mouth: soft round lips, a beak behind them, a small careful smile
MC = C0 + V(0, -.078, .668); LX, LY = .060, .036
for i in range(12):
    a, c = [np.radians(-90 + q * 15) for q in (i, i + 1)]; p, q = [MC + V(np.cos(t) * LX, np.sin(t) * LY + .032 * np.cos(t) ** 2, -.050 * np.cos(t) ** 2) for t in (a, c)]; r = .0205; b.cap('jaw' if i < 6 else 'head', p, q, r, r, .022)
b.cut('jaw', MC + V(0, .004, .01), V(.058, .012, .080), .010)
b.cut('head', C0 + V(.044, .058, .655), V(.0075, .006, .03), .008)  # nostril
K.my = lambda P: MC[1] + .30 * np.clip(np.abs(P[:, 0]) - .02, 0, .1) ** 1.; K.mz = ((MC[2] - .10 - K.hc[2]) / H, 1.); K.nos = []; K.nz = .60
EYES['puff'] = [(-1.02, -.06), (-.82, .40), (-.40, .70), (.10, .78), (.60, .62), (.94, .24), (1.0, -.16), (.76, -.60), (.22, -.82), (-.38, -.76), (-.84, -.44)]
E0 = (EY + ED * ER - K.hc) / H; K.look('puff', at=tuple(E0), look=tuple(ED), size=.184 / H, top='#3d1c86', low='#b58cff', glow=.12, slit=.40, tall=.40, tilt=0, lid=0, iris=(-.13, -.03, .90), pupil='#120a20', lash='#2a1060')
# the rim: a rounded band right behind the face
TH0 = 64.; TH = lambda ph: TH0 + 7. * np.cos(np.radians(ph))  # it leans back over the head and comes forward under the chin
_f = b.arrays()
def surf(d): t = np.linspace(.2, 1.0, 400); f = field(_f, C0 + d * t[:, None]); i = np.nonzero(f > 0)[0]; return C0 + d * t[i[0] if len(i) else -1]
RIM = np.array([surf(D3(TH(q), q)) for q in np.linspace(0, 180, 19)])
for i in range(18): m = unit((RIM[i] + RIM[i + 1]) / 2 - C0); b.cap('body0', RIM[i] - m * .022, RIM[i + 1] - m * .022, .046, .046, .030)
_f = b.arrays()
# ============================================================ the needles: one ring of 24 round the face, where the ring of the wearer has them too
NE = []
for i in range(24):
    ph = (i + .5) * 15.
    if ph > 180.01: continue
    bel = float(smooth(100, 160, ph)); p = surf(D3(TH(ph), ph)); NE.append((0, ph, p, .270 * (1 - .25 * bel) * (1.10 if i % 2 else .92), .0250))
g = grads(_f, np.array([q[2] for q in NE])); ND = []
for (r, ph, p, L_, rd), n in zip(NE, g): d = unit(n + unit(p - C0) * .6 + V(0, 0, .10)); ND.append(d); b.ell('body0', p - d * .004, [rd * 1.55, rd * 1.55, rd * 1.35], .030)
K.freeze()
for q in ('needle', 'soft', 'beak', 'pecf', 'tailf', 'smallf'): K.pal(q, ['#5a2bb0', '#8c4be0'], rough=.3)
NB = np.array([q[2] for q in NE])
TIPS = []
def needle(p, d, L_, r, bone, mid, pal='needle', m=8, sg=8, kink=None):
    t = np.linspace(0, 1, m) ** .9; bend = unit(np.cross(np.cross(d, V(0, -.35, -1)), d)); C = p + d * (t * L_ - .006)[:, None] + bend * (.10 * L_ * t ** 2)[:, None]; C = C if kink is None else C + kink * (L_ * np.clip(t - .46, 0, 1))[:, None]; TIPS.append((C[-1], d)); T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(.31, .77, .55))); q = np.cross(T, u); a = np.arange(sg) / sg * TAU; W = r * np.interp(t, [0, .10, .30, .70, 1], [1.12, 1., .80, .40, .02])
    v = (C[:, None] + (u[:, None] * np.cos(a)[None, :, None] + q[:, None] * np.sin(a)[None, :, None]) * W[:, None, None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, i * sg + (j + 1) % sg, (i + 1) * sg + j], [i * sg + (j + 1) % sg, (i + 1) * sg + (j + 1) % sg, (i + 1) * sg + j])]); z = v[f[0]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T(pal), np.zeros(m * sg)]), 8, bone, not mid))
rn = np.random.default_rng(41)
for i, ((r, ph, p, L_, rd), d) in enumerate(zip(NE, ND)):
    for sx in (1, -1):
        s_ = V(sx, 1, 1); k_ = rn.choice([.52, .74, .95, 1.12], p=[.24, .28, .28, .20]); q = unit(np.cross(d * s_, V(.2, .3, 1))) * (1 if rn.random() < .5 else -1); d2 = unit(d * s_ + q * rn.normal() * .16); needle(p * s_ + d2 * rd * .9, d2, L_ * k_, rd * (.86 + .16 * k_), 'body0', True, kink=(q * 1.35 - d2 * .75) if (i * 2 + (sx > 0)) % 7 in (2, 5) else None)
# ============================================================ the beak: two plates above, two below, with the seam in the middle
for sg_, bn in ((1, 'head'), (-1, 'jaw')): K.ball(MC + V(0, .021 * sg_ + .004, -.040), .056, 'beak', bn, mirror=False, sq=(1.05, .44, .86), R=rot(8 * sg_))
# ============================================================ fins: small fans, clever hands
def fan(base, dirs, Ls, pal, bone, sag=.02, scallop=.10, sweep_=0.):
    base = np.array(base, float); n = len(dirs); A = np.array([lerp(base[0], base[-1], i / (n - 1)) for i in range(n)]); T = A + np.array([unit(V(*d)) for d in dirs]) * np.array(Ls)[:, None]; K.finsheet(A, T, pal, bone, sag, scallop, 5, grow=False)
an = np.radians(np.linspace(68, -62, 9)); fan([(.538, YC + .012, .020), (.545, YC - .145, .050)], [(.66 * np.cos(a) + .10, np.sin(a), -.62 * np.cos(a) - .12) for a in an], .330 * (1 - .10 * np.abs(np.linspace(-1, 1, 9)) ** 2), 'pecf', 'pfR', .04, .035)
# ============================================================ paint: a lemon face with coral rays, and behind it raked sand
YEL, GOLD, COR, CREAM, VIO = X('#ffd21e'), X('#ffb21a'), X('#ff6f52'), X('#fff4da'), X('#7a3cf0')
def polar(P): d = P - C0; r = np.linalg.norm(d, axis=1) + 1e-9; return np.degrees(np.arccos(np.clip(d[:, 2] / r, -1, 1))), np.degrees(np.arctan2(np.abs(d[:, 0]), d[:, 1]))
NB = np.array([q[2] for q in NE]); KN = cKDTree(np.vstack([NB, NB * V(-1, 1, 1)]))
FK = []
def freckles():  # the painted spots of a real puffer: many small ones on the brow, fewer down the cheeks, none on lips and lids
    rg = np.random.default_rng(12); d = unit3(rg.normal(size=(9000, 3)) * V(1, 1, 1)); d = d[(d[:, 2] > .30) & (d[:, 1] > -.28)]; d[:, 0] = np.abs(d[:, 0]); q = C0 + d * .46; f = lambda p: field(SOLID, p)
    for _ in range(12): q = q - d * np.clip(f(q), -.05, .05)[:, None]
    th, ph = polar(q); r = rg.choice([.0075, .0115, .0160], len(q), p=[.45, .35, .20]) * np.interp(q[:, 1] - YC, [-.10, .12, .36], [.62, .85, 1.15]); ok = (np.linalg.norm(q - EY, axis=1) > ER + .062 + r) & (np.linalg.norm((q - MC) * V(1, 1, .5), axis=1) > .150) & (th < TH0 - 8) & (rg.random(len(q)) < np.interp(q[:, 1] - YC, [-.12, .02, .20], [.10, .35, 1.])) & (np.abs(f(q)) < .004); q, r, o = q[ok], r[ok], []
    for i in range(len(q)):
        if not o or (np.linalg.norm(q[o] - q[i], axis=1) > 1.35 * (r[o] + r[i]) + .006).all(): o.append(i)
        if len(o) > 95: break
    print('freckles', len(o)); FK.extend([cKDTree(q[o]), r[o]])
def _skin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; th, ph = polar(P); th = th - (TH(ph) - TH0) * smooth(150, 60, th); n = len(P); w1 = noise3(P, 2.6, 3) - .5; y = P[:, 1] - YC; gr = noise3(P, 150., 2) - .5
    c = mix(np.tile(YEL, (n, 1)), GOLD, smooth(.10, .50, y + .10 * w1)); low = smooth(-.02, -.30, y + .05 * w1 + .10 * smooth(60, 20, th) * smooth(.12, .0, np.abs(A[:, 0]) - .12)); c = mix(c, CREAM, low * .9); hm = np.zeros(n); em = c * .05
    # rays of the wheel: from every needle one coral petal of colour runs into the face
    k = np.round((ph - 7.5) / 15.); da = np.abs(ph - 7.5 - k * 15.) / 7.5; Ln = 20. + 7. * (k % 2) + 5. * smooth(110, 40, ph); u = (TH0 - 3. - th) / Ln; pet = smooth(.10, -.10, da - .80 * np.sqrt(np.clip(1 - u, 0, 1)) * (1 - .25 * np.clip(u, 0, 1))) * smooth(1., .75, u) * (u > -1); rim = smooth(TH0 - 9., TH0 - 1., th); ey = np.linalg.norm(A - EY, axis=1); clear = smooth(ER + .030, ER + .070, ey); hot = np.maximum(pet * .80, rim) * clear; c = mix(c, mix(COR, X('#ffb08a'), low * .8), hot * .92); hm += .0012 * pet * clear; em = mix(em, c * .10, hot)
    ln = smooth(.10, .02, da) * smooth(0., .2, u) * smooth(.80, .45, u) * clear; c = mix(c, VIO, ln * .75)
    # skin, not lacquer: painted spots, fine grain, a wetness that is never even
    if not FK: freckles()
    fz0 = smooth(TH0 - 3., TH0 - 9., th) * clear; dk, jk = FK[0].query(A + .006 * np.c_[[noise3(P * 30. + o_, 1., 2) - .5 for o_ in (3., 17., 31.)]].T, k=3, workers=-1); sp_ = smooth(1.12, .72, (dk / FK[1][jk]).min(1)) * fz0; c = mix(c, mix(X('#e0701c'), X('#c2521e'), smooth(0, .35, y)), .72 * sp_); hm += .0008 * sp_; g3 = noise3(P, 42., 3) - .5; fzg = smooth(TH0 - 3., TH0 - 9., th) * smooth(ER + .004, ER + .016, ey); c = c * (1 + (.16 * gr + .18 * g3) * fzg)[:, None]; hm += .0009 * gr * fzg
    # behind the needles: sand, raked in rings that close up towards the tail
    zt = -P[:, 2] + .045 * np.sin(np.radians(ph) * 6) * smooth(-.1, .3, -P[:, 2]); bk = smooth(TH0 + 2., TH0 + 8., th); rk = .5 + .5 * np.cos(zt * 88.); sd = ramp(['#ffe9b8', '#ffd860', '#ff9a5c', '#ff6f52', '#b04ad0'], np.clip(.10 + 1.05 * smooth(-.30, .80, zt) + .10 * w1, 0, 1)); sd = sd * (1 - .30 * (1 - rk) ** 2)[:, None] * (1 + .55 * gr)[:, None]; sd = mix(sd, X('#fff6e0'), .55 * smooth(.75, 1., rk)); c = mix(c, sd, bk); hm += (.0060 * rk + .0014 * gr) * bk; em = mix(em, sd * .10, bk)
    # the roots of the needles are already poisonous
    d, _ = KN.query(P, k=1, workers=2); rt = smooth(.044, .026, d); c = mix(c, X('#5a22d0'), rt * .9); em = mix(em, X('#5a22d0') * .25, rt)
    # the face: warm lips, blush, a soft shadow round the eyes, three freckles of sand under each
    fz = smooth(TH0 - 7., TH0 - 10., th); bl = np.exp(-(np.linalg.norm((A - (C0 + V(.29, -.060, .50))) / V(.095, .062, .16), axis=1)) ** 2.4); c = mix(c, X('#ff7a66'), .50 * bl * fz)
    lp = np.linalg.norm((A - MC - V(0, .008, 0))[:, :2] / V(LX + .026, LY + .034), axis=1); lipm = smooth(1.12, .80, lp) * (P[:, 2] > MC[2] - .14); c = mix(c, X('#ff8a70'), lipm * .85); ins = smooth(-.004, -.014, field(SOLID, P)) * (P[:, 2] > .45) * (np.abs(A[:, 0]) < .08) * (lp < .9); c = mix(c, X('#5a1a3a'), ins); c = mix(c, X('#ff9a3a'), smooth(ER + .050, ER + .008, ey) * .60)
    fq = np.zeros(n)
    for p, r in FR: fq = np.maximum(fq, smooth(1.1, .8, np.linalg.norm(A - p, axis=1) / r))
    c = mix(c, X('#fffbe8'), fq); em = mix(em, X('#fffbe8') * .25, fq); hm += .0014 * fq
    ro = np.clip(np.full(n, .76) + .60 * g3 * fzg + .25 * gr * fzg, .50, .92) - .16 * lipm + .15 * bk; return c, hm, ro, em
FR = []
for a, r in ((22, .0085), (4, .0115), (-14, .0135), (-32, .0115), (-50, .0085)): a = rad(a - 78); p, nn = K.hit(EY + (U_ * np.cos(a) + V_ * np.sin(a)) * (ER + .045) - ED * .2, ED, .6); FR.append((p, r))
SOLID = K.base[K.base[:, -1] > 0]
def _hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .30); em = np.zeros((n, 3)); nm_ = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm_) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1)
    for j in np.unique(i):
        z = i == j; q = nm_[j]; T = t[z]
        if q == 'needle': g = ramp(['#4a18c0', '#3a12b0', '#6a2cf4', '#c04aff', '#ff8af0'], T); n0 = noise3(P[z], 20., 2) - .5; gl = np.sin(T * 62 + 5 * n0) * smooth(.95, .6, T); g = g * (1 + .20 * gl + .30 * n0)[:, None]; hm[z] = .0009 * gl; c[z] = g; em[z] = g * (.10 + .60 * smooth(.35, 1., T))[:, None]; r[z] = .66 + .2 * n0  # horn with rings of growth
        else: g = mix(X('#caa06a'), X('#f7e8c8'), smooth(.1, .5, T)); g = mix(g, X('#8a6a48'), smooth(.0022, .0008, np.abs(P[z][:, 0])) * .8); n0 = noise3(P[z], 40., 2) - .5; c[z] = g * (1 + .3 * n0)[:, None]; hm[z] = .0008 * n0; r[z] = .52
    return c, hm, r, em
K._skin, K._hard = _skin, _hard
def finpaint(P, u, t, c, e):  # two brushes: coral hairs dipped in ultraviolet
    ray = np.abs((u * 8) % 1 - .5) * 2; g = ramp(['#ffd21e', '#ff9a4a', '#ff6f52', '#ff5f8a'], np.clip(t * 1.25, 0, 1)); g = g * (1 - .16 * smooth(.6, .15, ray) * smooth(.05, .3, t))[:, None] * (1 - .10 * (.5 + .5 * np.cos(u * TAU * 32)) * smooth(.35, .7, t))[:, None]; v = smooth(.66, .82, t + .05 * (1 - ray)); g = mix(g, X('#6a2cf4'), v); g = mix(g, X('#d8c0ff'), smooth(.945, .985, t)); return g, g * (.08 + .22 * v)[:, None]
K.sheetfn = {'pecf': finpaint}
# the eye: a small wheel with violet spokes round a level pupil
from eyes import alive; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k):
    c, e = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0.}); ix, iy, ir = k['iris']; X_, Y_ = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X_, Y_); a = np.arctan2(Y_, X_); al = c[..., 3]; ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); sp = .5 + .5 * np.cos(a * 24); sp2 = .5 + .5 * np.cos(a * 24 + np.pi)
    g = ramp(['#ffe08a', '#c99bff', '#8c4be0', '#4a1f9c', '#1c0c40'], np.clip((r.ravel() - .40) / .62, 0, 1)).reshape(*x.shape, 3); g = g * (1 - .34 * sp * smooth(.46, .56, r) * smooth(1., .8, r))[..., None]; g = mix(g, X('#e8d2ff'), smooth(.8, 1., sp2) * smooth(.52, .60, r) * smooth(.88, .74, r) * .6); g = mix(g, X('#ffd65a'), smooth(.035, .015, np.abs(r - .475)) * .9)
    pu = smooth(1.04, .96, np.hypot(X_ / .44, Y_ / .40)); g = mix(g, X('#0c0618'), pu); q = mix(c[..., :3], g, ins); return alive(np.dstack([q, al]), g * .16 * ins[..., None], x, y, iris=(ix, iy, ir), pupil=(.44, .40), light=(-.30, .30), calm=.6)
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):
    p = _ey(iris, one, S); A = K.b.arrays(); A = A[[tuple(np.round(q[5:8], 4)) == (ER, ER, ER) for q in A]]; v = p['v']; c = EY * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = v - c; p['n'] = unit3(d); p['v'] = c + unit3(d) * (ER + .0025); p['rough'] = .85; return p
K._eyes = _eyes
# ============================================================ the wheel: sand that hangs in the air. It has 24 spokes, each one the way of a needle, and one place where it is not finished yet
WB = rad(7); E1, E2, E3 = V(1, 0, 0), V(0, np.cos(WB), -np.sin(WB)), V(0, np.sin(WB), np.cos(WB)); DC = C0 + V(0, 0, -.06); R0, R1 = .45, 1.02; RNG = np.random.default_rng(12); OFF = .5
def spoke(a): x = np.asarray(a) / TAU * 24 - OFF; i = np.round(x); return i.astype(int) % 24, x - i
DRAWN = {**{i: -.3 for i in range(24)}, 2: .20, 3: .44, 4: .78, **{i: 1.2 for i in range(5, 12)}, 12: .84, 13: .52, 14: .24}
def drawn(a):  # how far the sand is laid at this angle, 0 at the hub, 1 at the rim
    x = (np.asarray(a) / TAU * 24 - OFF) % 24; xs = np.arange(25); L = np.array([DRAWN.get(i % 24, 1.2) for i in xs]); return np.interp(x, xs, L) - .16 * np.abs(x - np.round(x)) * 2 * (np.interp(x, xs, L) < 1.1)
def rim(a): return 1 + .045 * np.cos(np.asarray(a) * 24 - OFF * TAU)
def relief(s, a):  # the height of the sand
    q = .5 + .5 * np.cos(a * 24 - OFF * TAU + .5 * np.sin(s * 9)); mid = smooth(.20, .30, s) * smooth(.97, .86, s); rope = np.exp(-((s - .20) / .045) ** 2) * (.80 + .20 * np.cos(a * 72 + s * 60)); chev = .10 * np.cos(s * 70 + 5 * q) * (1 - q) * mid; edge = np.exp(-((s - .93) / .05) ** 2) * (.45 + .55 * q); return .058 * np.maximum(np.maximum(rope, mid * (.06 + .94 * q ** 1.8) + chev), edge) + .008
def place(s, a, z): r = (R0 + (R1 - R0) * s * rim(a)); dish = -.085 * np.clip(s, 0, 2) ** 1.7; return DC + (E1 * (r * np.sin(a))[..., None] + E2 * (r * np.cos(a))[..., None] + E3 * (dish + z)[..., None])
MV, MF, MU, MW, nb_ = [], [], [], [], 0
def add(v, f, u, w):
    global nb_
    MV.append(np.asarray(v, float)); MF.append(np.asarray(f, int) + nb_); MU.append(u); MW.append(w); nb_ += len(v)
def grid_f(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
PUV = .88  # the lower strip of the picture is for the grains
def disc():
    ns, na = 27, 24 * 9; s = np.linspace(0, 1, ns) ** .92; a = np.arange(na + 1) / na * TAU; S_, A_ = np.meshgrid(s, a, indexing='ij'); h_ = relief(S_, A_) * smooth(1.0, .95, S_); f = grid_f(ns, na + 1); sc, ac = S_.ravel()[f].mean(1), A_.ravel()[f].mean(1); pc = place(sc, ac, sc * 0); nz = noise3(pc, 26., 2) - .5; ok = (sc < drawn(ac) + .16 * nz) & (sc < .985 + .10 * nz); f = f[ok]
    for sd in (1, -1):
        v = place(S_, A_, h_ * sd * (1. if sd > 0 else .7)).reshape(-1, 3); g = f if sd > 0 else f[:, ::-1]; z = g[0]; g = g if np.cross(v[z[1]] - v[z[0]], v[z[2]] - v[z[0]]) @ E3 * sd > 0 else g[:, ::-1]; us = np.unique(g); rm = np.full(len(v), -1); rm[us] = np.arange(len(us)); rr = .485 * S_.ravel() + .0; r_ = (R0 + (R1 - R0) * S_ * rim(A_)).ravel() / (2.2 * R1); u = np.c_[.5 + r_ * np.sin(A_.ravel()), (.5 - r_ * np.cos(A_.ravel())) * PUV]; add(v[us], rm[g], u[us], 'ring0')
disc()
OCT = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.]]); OF = np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]])
def grain(p, r, col, w):
    q = RNG.normal(size=(3, 3)); q, _ = np.linalg.qr(q); q = q * np.sign(np.linalg.det(q)); add(p + (OCT * r * RNG.uniform(.75, 1.2, 3)) @ q.T, OF, np.tile([(col + .5) / 5 * 1., PUV + (1 - PUV) * .55], (6, 1)), w)
PICK = lambda s: int(RNG.choice(5, p=[.30, .30, .22, .10, .08] if s < .6 else [.16, .34, .22, .18, .10]))
for i, L in DRAWN.items():  # grains that run along into the new spokes
    s = L - .02 if 0 < L < 1 else 9.
    while s < 1.06:
        for _ in range(int(RNG.integers(4, 7) * (1.20 - .60 * s))): a = (i + OFF) / 24 * TAU + RNG.normal() * (.011 + .05 * max(0, s - L)); grain(place(np.array(s + RNG.uniform(-.02, .02)), np.array(a), np.array(RNG.uniform(.0, .045) + RNG.normal() * .02 * (s - L + .2))), RNG.uniform(.008, .0165), PICK(s), 'ring0')
        s += .030
for _ in range(330):  # and grains that the wheel loses on its way: a thin veil behind the rim, always blown the same way
    a = RNG.uniform(0, TAU); q = RNG.exponential(.055); i, x = spoke(np.array(a)); 
    if q > .28 or drawn(np.array(a)) < 1: continue
    grain(place(np.array(.985 + q * 1.5), np.array(a + q * .9), np.array(RNG.normal() * (.012 + .10 * q))), RNG.uniform(.0065, .0150) * (1 - 1.6 * q), PICK(1.), 'ring1')
def shell(a, k, big=1.):  # a scallop on the crest of a spoke
    o = place(np.array(.90), np.array(a), relief(np.array(.90), np.array(a)) + .012); up = unit(E1 * np.sin(a) + E2 * np.cos(a) + E3 * .30); sd = unit(np.cross(up, E3)); nn = unit(np.cross(sd, up)); nn = nn * np.sign(nn @ E3); s_ = .050 * (1 + .18 * np.sin(k * 2.4)) * big; t = np.linspace(-1.30, 1.30, 11); sc = 1 + .07 * np.cos(np.arange(11) * PI); ed = o + (sd * np.sin(t)[:, None] + up * np.cos(t)[:, None]) * (s_ * sc)[:, None]; hb = o - up * s_ * .80; md = (ed + hb) / 2 + nn * (s_ * (.42 + .10 * np.cos(np.arange(11) * PI)))[:, None]; bk = o - nn * s_ * .10
    v = np.vstack([hb[None], md, ed, bk[None]]); g = [[0, 1 + j, 2 + j] for j in range(10)] + [z for j in range(10) for z in ([1 + j, 12 + j, 2 + j], [2 + j, 12 + j, 13 + j])] + [[12 + j, 23, 13 + j] for j in range(10)] + [[0, 23, 12], [0, 22, 23]]; g = np.array(g); g = g if np.cross(v[g[3][1]] - v[g[3][0]], v[g[3][2]] - v[g[3][0]]) @ nn > 0 else g[:, ::-1]; cu = (3.5 if k % 2 else 4.5) / 5; u = np.c_[np.full(24, cu), np.r_[PUV + .01, np.full(11, PUV + .05), np.full(11, PUV + .11), PUV + .06]]; add(v, g, u, 'ring0')
for i in range(24):
    if DRAWN.get(i, 1.2) > .8: shell((i + OFF) / 24 * TAU, i)
shell((13 + OFF) / 24 * TAU, 4, 1.35)  # number twenty-five waits for its spoke
# ============================================================ the tail: running sand, three twisted strands that thin out and pour into the gap
def sandtail():
    n, m = 72, 10; C = catmull(TP, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); u = [unit(np.cross(T[0], V(1, 0, 0)))]
    for q in T[1:]: u.append(unit(u[-1] - q * (u[-1] @ q)))
    u = np.array(u); w = np.cross(T, u); R_ = np.interp(t, [0, .10, .35, .65, .88, 1], [.118, .115, .112, .098, .076, .055]); s_ = np.interp(t, [0, .16, .34, .55, .76, 1], [0, 1, 2, 3, 4, 4.0])
    for k in range(3):  # each strand winds round the others and thins out at its own pace
        fi = TAU * (k / 3 + 1.75 * t ** .9); L = (1., .90, .80)[k]; q = np.clip(t / L, 0, 1); of = np.interp(t, [0, .15, .5, 1], [.040, .055, .066, .050]); c = C + (u * np.cos(fi)[:, None] + w * np.sin(fi)[:, None]) * of[:, None]; r = np.interp(q, [0, .12, .45, .80, 1], [.094, .078, .056, .030, .002]) * (1 + .05 * np.cos(q * 90)); T2 = unit3(np.gradient(c, axis=0)); u2 = unit3(np.cross(T2, u + .3 * w)); w2 = np.cross(T2, u2); a = np.arange(m) / (m - 1) * TAU; v = (c[:, None] + (u2[:, None] * np.cos(a)[None, :, None] + w2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); f = grid_f(n, m); tc = np.repeat(q, m)[f].mean(1); f = f[tc < .999]; nz = noise3(v[f].mean(1), 30., 2); f = f[nz > .52 * smooth(.62, 1., tc[tc < .999])]; z = f[40]; f = f if np.cross(v[z[1]] - v[z[0]], v[z[2]] - v[z[0]]) @ (v[z[0]] - c[z[0] // m]) > 0 else f[:, ::-1]; add(v, f, ('tail', k, np.repeat(q, m), np.tile(np.arange(m) / (m - 1), n)), np.repeat(s_, m))
    for _ in range(420):
        q = RNG.uniform(.05, 1) ** .55; j = int(q * (n - 1)); aa = RNG.uniform(0, TAU); p = C[j] + (u[j] * np.cos(aa) + w[j] * np.sin(aa)) * R_[j] * RNG.uniform(.95, 1.35 + 1.1 * q ** 3); grain(p, RNG.uniform(.0070, .0160), PICK(q), np.full(6, s_[j]))
    e = C[-1]; tip = place(np.array(.55), np.array((3.6 + OFF) / 24 * TAU), np.array(.05))  # and the last grains fall over the rim into the lines
    for _ in range(110): q = RNG.uniform(0, 1); p = lerp(e, tip, q) + V(0, .10, .10) * np.sin(PI * q) + RNG.normal(size=3) * (.018 + .040 * q); grain(p, RNG.uniform(.0070, .0150), PICK(q), np.full(6, 4.))
sandtail()
def sand(bn, bi, one, S):
    S = 1024; y, x = np.mgrid[0:S, 0:S] / (S - 1.); c = np.zeros((S, S, 3)); e = np.zeros((S, S, 3)); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
    px, py = (x - .5) * 2.2 * R1, (.5 - y / PUV) * 2.2 * R1; r = np.hypot(px, py); a = np.arctan2(px, py) % TAU; s = (r - R0) / ((R1 - R0) * rim(a)); hh = relief(np.clip(s, 0, 1), a) / .066; gr = noise3(np.c_[px.ravel(), py.ravel(), px.ravel() * 0], 95., 2).reshape(S, S) - .5; q = .5 + .5 * np.cos(a * 24 - OFF * TAU + .5 * np.sin(s * 9))
    g = R(['#ffe08a', '#ffd02a', '#ffb030', '#ff8a4e', '#ff6f5a', '#ffb890'], s); val = R(['#fff0c4', '#ffe2a4', '#f8cf92', '#f0bf8e'], s); rip = .5 + .5 * np.cos(s * 78 + 5 * q); val = val * (.80 + .24 * rip)[..., None]; g = mix(val, g, smooth(.30, .66, hh)); g = mix(g, X('#fff9e6'), .60 * smooth(.86, 1., hh)); spk = np.random.default_rng(8).random((S // 2, S // 2)).repeat(2, 0).repeat(2, 1); g = mix(g, X('#8a4cff'), .55 * (spk < .022)); g = mix(g, X('#ff5f4a'), .55 * ((spk > .03) & (spk < .065))); g = mix(g, X('#ffffff'), .65 * (spk > .93)); g = mix(g, X('#b8743a'), .35 * ((spk > .10) & (spk < .15))); ln = smooth(.055, .012, q) * smooth(.26, .32, s) * smooth(.88, .80, s); g = mix(g, X('#6a2cf4'), ln * .9); rl = np.maximum(np.exp(-((s - .125) / .012) ** 2), np.exp(-((s - .275) / .010) ** 2)); g = mix(g, X('#6a2cf4'), rl * .8); g = g * (1 + .62 * gr)[..., None]; g = g.clip(0, 1); c[:] = g; co = smooth(.030, .004, q) * smooth(.28, .36, s) * smooth(.86, .74, s) * (.55 + .45 * np.cos(s * 40)); c[:] = mix(g, X('#ff7af0'), .85 * co); e[:] = c * (.06 + .55 * np.maximum(ln, rl) + .5 * co)[..., None]
    lo = y > PUV; cells = ['#ffd836', '#ff7a4e', '#fff4d8', '#8a4cff', '#ff9ab8']; k = np.clip((x * 5).astype(int), 0, 4); g = np.array([X(q) for q in cells])[k]; yy = (y - PUV) / (1 - PUV); top = np.exp(-((yy - .9) / .10) ** 2); g = mix(g, X('#ffffff'), .75 * top); g = g * (1 - .35 * smooth(.35, .10, yy))[..., None]; c[lo] = g[lo]; e[lo] = (g * .30)[lo]; c, e = c.clip(0, 1), e.clip(0, 1); im = lambda q: Image.fromarray((srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8))
    main = [i for i, q in enumerate(MU) if not isinstance(q, tuple)]; tl = [i for i, q in enumerate(MU) if isinstance(q, tuple)]
    def wts(w, n):
        if isinstance(w, str): return one(n, w)
        z = np.zeros((n, len(bn)), np.float32); i = np.minimum(w.astype(int), 3); f_ = w - i
        for k_ in range(5): z[:, bi[f'veil{k_}']] = np.where(i == k_, 1 - f_, 0) + np.where(i + 1 == k_, f_, 0)
        return z
    V_all, off, n0 = [], {}, 0
    for i in main: off[i] = n0; n0 += len(MV[i]); V_all.append(MV[i])
    st = np.cumsum([0] + [len(q) for q in MV]); v = np.vstack(V_all); f = np.vstack([MF[i] - st[i] + off[i] for i in main]); print('sand', len(f), 'tail', sum(len(MF[i]) for i in tl)); P1 = dict(name='sand', v=v, n=kit.normals(v, f), uv=np.vstack([MU[i] for i in main]), f=f, w=np.vstack([wts(MW[i], len(MV[i])) for i in main]), color=im(c), emit=im(e), rough=.92)
    o2 = np.cumsum([0] + [len(MV[i]) for i in tl]); v = np.vstack([MV[i] for i in tl]); f = np.vstack([MF[i] - st[i] + o2[j] for j, i in enumerate(tl)]); uv = np.vstack([np.c_[(MU[i][1] + .04 + .92 * MU[i][3]) / 3, MU[i][2] * .98 + .01] for i in tl]); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); k = np.clip((x * 3).astype(int), 0, 2); gr = gaussian_filter(np.random.default_rng(3).normal(size=(T_, T_)), 1.0, mode='wrap') * 2.2; g = np.zeros((T_, T_, 3))
    for j, cs in enumerate((['#8a34c8', '#ff6f52', '#ffb42a', '#ffd836', '#fff0b0'], ['#9a3cc8', '#ff8a5a', '#ffd0a0', '#fff4da', '#ffffff'], ['#7a30d0', '#c04ac0', '#ff6f8a', '#ff9a5a', '#ffd836'])): z = k == j; g[z] = R(cs, y * 1.05)[z]
    g = (g * (.84 + .16 * np.cos(y * 210 + 5 * np.sin(x * 19)) + .22 * gr)[..., None]).clip(0, 1); P2 = dict(name='sandtail', v=v, n=kit.normals(v, f), uv=uv, f=f, w=np.vstack([wts(MW[i], len(MV[i])) for i in tl]), color=im(g), emit=im(g * .12), rough=.92, double=True); return [P1, P2]
# ============================================================ venom: a drop on each point, drops that fall, and the circle on the ground that stands up needle by needle
B('perch', 'root', [0, 0, 0]); QV, QF, QU, QW, nq_ = [], [], [], [], 0; RV = np.random.default_rng(31)
def putv(v, f, u, w):
    global nq_
    QV.append(np.asarray(v, float)); QF.append(np.asarray(f, int) + nq_); QU.append(u); QW.append((w, len(v))); nq_ += len(v)
def vdrop(p, r, w, st=1.5, t0=0., t1=.9, n=8, m=9):  # round below, drawn out to a point above
    a, q = np.linspace(-PI / 2, PI / 2, n), np.arange(m + 1) / m * TAU; k = np.sin(a); wd = np.cos(a) * np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1) if st > 1.05 else np.cos(a); v = np.stack([np.outer(wd, np.cos(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3) * r + p; putv(v, grid_f(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .28 + .02, np.repeat(np.linspace(t0, t1, n), m + 1)], w)
def spine(p, d, L_, r, w, m=6, sg=7): t = np.linspace(0, 1, m); d = unit(d); u = unit(np.cross(d, V(.3, .2, .9))); q = np.cross(d, u); a = np.arange(sg + 1) / sg * TAU; W = r * np.interp(t, [0, .12, .4, .8, 1], [1.5, 1., .72, .30, .02]); v = ((p + d * (t * L_)[:, None])[:, None] + (u * np.cos(a)[:, None] + q * np.sin(a)[:, None])[None] * W[:, None, None]).reshape(-1, 3); putv(v, grid_f(m, sg + 1), np.c_[np.tile(a / TAU, m) * .14 + .33, np.repeat(t, sg + 1) * .96 + .02], w)
for (r, ph, p, L_, rd), d in zip(NE, ND):
    pass
for q, d in TIPS:
    low = smooth(.2, -.6, d[1]); R_ = lerp(.0165, .0235, low); vdrop(q - V(0, R_ * .8, 0), R_, 'body0', 1.45); y = q[1] - .085; k = 0
    while low > .35 and y > .10 and k < 1: vdrop(V(q[0], y, q[2]), R_ * .8, 'body0', 1.7, n=6, m=7); y -= .1; k += 1
GC, G0, G1, AG = V(0, 0, .02), .44, .80, 2.30  # the circle on the ground is laid from the back over his left to his right; at its end it is still loose sand
def ground(r, a): lay = smooth(AG + .10, AG - .35, a); x = (r - G0) / (G1 - G0); rk = .5 + .5 * np.cos(x * TAU * 4 + .5 * np.sin(a * 24)); sp_ = (.5 + .5 * np.cos(a * 24)) ** 3; return (.006 + .030 * np.maximum(rk * .75, sp_ * smooth(.05, .2, x) * smooth(.95, .8, x))) * smooth(0, .10, x) * smooth(1, .90, x) * lay
nr, na = 19, 90; rr_, aa_ = np.linspace(G0, G1, nr), np.linspace(.0, AG + .05, na); R0_, A0_ = np.meshgrid(rr_, aa_, indexing='ij'); wv = lambda r, a: r + (.012 * np.sin(a * 24) + .010 * np.sin(a * 11 + 1)) * np.where(r > .62, 1, -1) * np.clip(np.abs(r - .62) / .18, 0, 1); GP = lambda r, a, y: np.stack([GC[0] + r * np.sin(a + PI), y, GC[2] + r * np.cos(a + PI)], -1); v = GP(wv(R0_, A0_), A0_, ground(R0_, A0_) + .001).reshape(-1, 3); f = grid_f(nr, na); am_ = np.repeat(A0_.ravel()[f].mean(1).reshape(-1, 2).mean(1), 2); nq2 = np.repeat(noise3(v[f].mean(1).reshape(-1, 2, 3).mean(1), 20., 2), 2); f = f[nq2 < .25 + 1.6 * smooth(AG + .02, AG - .30, am_)]; z = v[f[300]]; f = f if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else f[:, ::-1]; us = np.unique(f); rm_ = np.full(len(v), -1); rm_[us] = np.arange(len(us)); putv(v[us], rm_[f], np.c_[.52 + .46 * (R0_.ravel()[us] - G0) / (G1 - G0), ((A0_.ravel()[us] / TAU * 24) % 2) / 2 * .0 + A0_.ravel()[us] / (AG + .05) * .98 + .01], 'perch')
for i in range(7):  # the lines stand up, one after the other
    a = (i + 1) / 24 * TAU; k = smooth(7.5, 1., i); L_ = .030 + .130 * k; o = GP(np.array(.62), np.array(a), np.array(.008)); out = unit(V(np.sin(a + PI), 0, np.cos(a + PI))); spine(o, V(0, 1, 0) + out * .28, L_, .016 + .008 * k, 'perch')
    if k > .5: vdrop(o + unit(V(0, 1, 0) + out * .28) * L_ + V(0, -.004, 0), .0125, 'perch', 1.4, n=6, m=7)
for _ in range(170):  # loose grains along both rims
    a = RV.uniform(0, AG - .1); o = GP(np.array(RV.choice([G0 - .004, G1 + .004]) + RV.normal() * .016), np.array(a), np.array(.006)); g_, _ = np.linalg.qr(RV.normal(size=(3, 3))); g_ = g_ * np.sign(np.linalg.det(g_)); putv(o + (OCT * RV.uniform(.006, .0125)) @ g_.T, OF, np.tile([.52 + .46 * RV.uniform(.0, .8), .5], (6, 1)), 'perch')
for _ in range(150):  # grains that rise from the end of the line: it is being drawn
    q = RV.uniform(0, 1) ** 1.6; a = AG + RV.normal() * .10 + .18 * q; o = GP(np.array(.62 + RV.normal() * (.10 - .06 * q)), np.array(a), np.array(.01 + .50 * q)); g_ = RV.normal(size=(3, 3)); g_, _ = np.linalg.qr(g_); g_ = g_ * np.sign(np.linalg.det(g_)); putv(o + (OCT * RV.uniform(.0075, .0150) * RV.uniform(.75, 1.2, 3)) @ g_.T, OF, np.tile([.52 + .46 * RV.uniform(.1, .9), .5], (6, 1)), 'perch')
def rope(C, r, w='perch', sg=8):  # a raised line of sand
    C = np.asarray(C, float); n = len(C); T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(0, 1, 0))); a = np.arange(sg + 1) / sg * TAU; r = np.broadcast_to(r, (n,)); v = (C[:, None] + (u[:, None] * np.cos(a)[None, :, None] + V(0, .95, 0) * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); v[:, 1] = np.maximum(v[:, 1], .0015); f = grid_f(n, sg + 1); g = v[f[(sg + 1) * 4 + 4]]; f = f if np.cross(g[1] - g[0], g[2] - g[0])[1] > 0 else f[:, ::-1]; putv(v, f, np.c_[np.tile(.750 + .016 * np.cos(a), n), np.repeat(np.linspace(.04, .94, n), sg + 1)], w)
tt = np.linspace(0, 1, 210); lo = np.interp(tt, [0, .10, .22, .34, .46, .58, .72, .86, 1], [.105, .125, .060, .050, .100, .058, .054, .050, .012]); wf = 6.4 * TAU; SX = -.60 + 1.06 * tt - lo * .95 * np.sin(wf * tt); SZ = .92 - .10 * tt - lo * np.cos(wf * tt); rope(np.c_[SX, 0 * tt + .004, SZ], np.interp(tt, [0, .03, .5, .97, 1], [.004, .019, .016, .015, .003]))  # its name, in one go ...
tt = np.linspace(0, 1, 60); rope(np.c_[.52 - 1.12 * tt, 0 * tt + .004, 1.09 - .10 * tt + .045 * np.sin(tt * 5.2)], .017 * np.interp(tt, [0, .06, .6, 1], [.2, 1., .8, .1]))  # ... and the flourish below
PUDS = []
def glasspud(bn, bi, one, S):  # flat shining puddles: a soft edge that runs out into nothing, and rings that spread where a drop has landed
    v, f, u, o_ = [], [], [], 0; m, g = 32, 8; tau = 2 * np.pi; a = np.arange(m + 1) / m * tau; r = np.linspace(0, 1., g); i, j = np.meshgrid(np.arange(g - 1), np.arange(m), indexing='ij'); q0 = (i * (m + 1) + j).ravel(); F0 = np.vstack([np.c_[q0, q0 + m + 1, q0 + 1], np.c_[q0 + 1, q0 + m + 1, q0 + m + 2]])
    for c0, R_, sd in PUDS:
        ed = 1 + .10 * np.cos(2 * a + sd) + .07 * np.cos(3 * a + 2 * sd) + .03 * np.cos(5 * a - sd); y = .0018 + .0030 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], c0[1] + y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3)
        z = q[F0[len(F0) // 2]]; F = F0 if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else F0[:, ::-1]; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3)))))
    c = ramp(['#ffd0fb', '#ff7af0', '#c83cff', '#6a24e4'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, hexc('#fff0ff'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.68 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
for x, z_, R_, sd in ((.10, .26, .080, 1), (-.22, .06, .050, 4)):  # where drops fall it hisses
    y0_ = float(ground(np.array(np.hypot(x, z_ - .06)), np.array(1.))) * .8; PUDS.append((V(x, y0_, z_), R_, sd))
    for k in range(5 if R_ > .06 else 3): a_ = sd + k * TAU / 5; vdrop(V(x, y0_ + .026 + .020 * ((k * 3) % 5), z_) + V(np.sin(a_), 0, np.cos(a_)) * R_ * (.20 + .10 * (k % 2)), .0054 + .0016 * (k % 3), 'perch', 1.25, n=6, m=7)
def venom(bn, bi, one, S):
    v, f, u = np.vstack(QV), np.vstack(QF), np.vstack(QU); S = 1024; y, x = np.mgrid[0:S, 0:S] / (S - 1.); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3); hl = np.exp(-((x - .10) / .022) ** 2 - ((y - .62) / .10) ** 2); g = R(['#ffd0fb', '#ff7af0', '#d83cff', '#7a24f4', '#4a18c0', '#2c0c78'], y); g = mix(g, V(1, 1, 1), .85 * hl); c, e = g * .85, g * (.46 - .28 * y)[..., None]
    L = (x >= .31) & (x < .5); g = R(['#4a18c0', '#3a12b0', '#6a2cf4', '#c04aff', '#ff9af4'], y); c[L] = g[L]; e[L] = (g * (.12 + .55 * smooth(.35, 1., y))[..., None])[L]
    L = x >= .5; xs = np.clip((x - .52) / .46, 0, 1); a = y / .98 * (AG + .05); rk = .5 + .5 * np.cos(xs * TAU * 4 + .5 * np.sin(a * 24)); sp_ = .5 + .5 * np.cos(a * 24); g = R(['#f0b03a', '#f79a3e', '#f26f4c', '#f2935a', '#f0b878'], xs + .12 * (rk - .5)); g = g * (.60 + .34 * np.maximum(rk, sp_ ** 3))[..., None]; g = g * (1 + .30 * gaussian_filter(np.random.default_rng(5).normal(size=(S, S)), 1.0) * 1.6)[..., None]; ln = smooth(.93, .985, sp_) * smooth(.10, .25, xs) * smooth(.92, .75, xs); ln = np.maximum(ln, np.exp(-((xs - .5) / .022) ** 2)); g = mix(g, X('#8a2cff'), .9 * ln).clip(0, 1); c[L] = g[L]; e[L] = (g * (.05 + .55 * ln)[..., None])[L]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).clip(0, 255).astype(np.uint8)); print('venom', len(f)); return dict(name='venom', v=v, n=kit.normals(v, f), uv=u, f=f, w=np.vstack([one(n, w) for w, n in QW]), color=im(c), emit=im(e), rough=.35, double=True)
_pt = []
def part(i):
    def g(*q):
        if not _pt: _pt.extend(sand(*q))
        return _pt[i]
    return g
def warp(p):  # one side blown up, the other a little sunk in; the ground stays where it is
    p = np.asarray(p, float); o = p - C0; m = smooth(.34, .52, p[:, 1]); bal = smooth(-.02, .42, -o[:, 0]) * smooth(1.0, .30, o[:, 2]); s_ = 1 + m * (.30 * bal - .13 * smooth(.02, .42, o[:, 0]) * smooth(.9, .3, o[:, 2])); return C0 + o * np.c_[s_, 1 + (s_ - 1) * .72, 1 + (s_ - 1) * .55] + V(0, 1, 0) * (m * .05 * bal)[:, None]
def warpn(p, n): h_ = 1e-4; J = np.stack([(warp(p + V(*e)) - warp(p - V(*e))) / (2 * h_) for e in np.eye(3) * h_], 2); return unit3(np.einsum('ijk,ik->ij', np.linalg.inv(J).transpose(0, 2, 1), n))
K.warp = (warp, warpn); K.extra = [part(0), part(1), venom, glasspud]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); parts = [{**q, 'n': warpn(np.asarray(q['v'], float), np.asarray(q['n'], float)), 'v': warp(q['v'])} for q in parts + [g_(bn, bi, one, 512) for g_ in K.extra[:4]]]; _wg(path, bones, parts, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l]); r = d[20 + l:]
    for m in j['materials']:
        if m['name'] == 'glasspud': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: it hangs in the air and looks up at you: do you like it?
K.pose = dict(body1=[-.02, .06, .15], body0=[.0, .04, 0], head=[.02, .10, -.06], body2=[0, 0, 0], jaw=[-.04, 0, 0], pfR=[0, -.15, .16], pfL=[0, .35, -.10])
from wonder import wonder
wonder(K, power=(0., 1.24, .15), reach=.62, trace='dust', colors=['#7a24f4', '#ff7af0', '#ffd86a'])  # sand and one spark of venom stay in the air where it swam
K.save(res=.0072, tris=40000, head_tex=1.6)
