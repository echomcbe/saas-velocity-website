"""LEAF 4, stage 1. HUTKIN, who has found the best roof in the forest.
One idea: he holds a ginkgo leaf over his own head, and where his hand touches the stalk the autumn runs backwards: the gold leaf turns young again from the stalk outwards.
Clear mark of the family: the ginkgo leaf (here a roof, then the first one on each cheek and one on the stick, at last two great fans round the face), and autumn that turns into spring.
Power: the green light in the stalk; on his crown stands one tuft that will not lie down, its tip is already spring (Long Call, so far only a squeak)
Child: a head as big as his belly, round eyes, long thin arms on a ball of orange fluff, feet that are hands."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
from fairykit import borrow, stretch, pelt
import hero
G_ = globals(); K = Beast('leaf_04_s1'); b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(41)
K.pal('fuzz', ['#c8451e', '#ff9a3c'], rough=.75); K.pal('tuft', ['#c8451e', '#ffb84a', '#a8e84a'], rough=.7); K.pal('gink', ['#8ce04a', '#ffd23c'], rough=.6); K.pal('stem', ['#2fbf5a', '#c8ff8a'], glow=.4, rough=.5); K.pal('fly', ['#ffc83c', '#8ce04a'], rough=.6); K.pal('nail', ['#4a3070', '#b49ae0', '#efe4ff'], rough=.5)
# ------------------------------------------------------------------ body: a ball that sits, a rounder ball on top
K.S, K.L, K.H = .46, .2, .86; H = K.H; h = K.h; HC = K.hc = V(0, .735, .110); NK = V(0, .560, .030); K.nk = [NK, HC]; K.nb = NK
S_, E_, W_ = V(.150, .505, .000), V(.348, .356, .000), V(.546, .240, .040); A_, N_, F_ = V(.095, .190, -.050), V(.245, .165, .095), V(.205, .060, .030)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .200, -.080]); B('spine', 'hips', [0, .320, -.060]); B('chest', 'spine', [0, .440, -.030]); B('neck', 'chest', NK); B('head', 'neck', HC + V(0, -.07, -.09)); B('jaw', 'head', HC + V(0, -.11, .01)); K.tail = [V(0, .18, -.22), V(0, .16, -.25)]
for n, par, js in (('f', 'chest', (S_, E_, W_)), ('b', 'hips', (A_, N_, F_))):
    for i, p in enumerate(js): K.pair(n + 'abc'[i], par if i == 0 else n + 'abc'[i - 1], p)
b.ell('hips', [0, .200, -.075], [.185, .172, .180], .08); b.ell('spine', [0, .330, -.045], [.192, .185, .182], .08); b.ell('chest', [0, .470, -.015], [.168, .130, .146], .07); b.cap('neck', NK, HC + V(0, -.05, -.05), .120, .125, .07)
b.ell('faR', S_ + V(-.01, -.01, 0), [.070, .074, .072], .04); b.cap('faR', S_, E_, .056, .044, .03); b.cap('fbR', E_, W_, .046, .034, .025); b.ell('fbR', lerp(E_, W_, .3), [.050, .080, .050], .02, align(W_ - E_))
b.cap('baR', A_, N_, .088, .066, .05); b.cap('bbR', N_, F_, .058, .038, .03)
class Small:   # the hands of the grown one, drawn smaller round a point
    def __init__(s, at, k): s.at, s.k = np.asarray(at, float), k
    def ell(s, bn, p, r, sm, R=None): b_.ell(bn, s.at + (np.asarray(p, float) - s.at) * s.k, np.asarray(r, float) * s.k, sm * s.k, *(() if R is None else (R,)))
    def cap(s, bn, p, q, r0, r1, sm): b_.cap(bn, s.at + (np.asarray(p, float) - s.at) * s.k, s.at + (np.asarray(q, float) - s.at) * s.k, r0 * s.k, r1 * s.k, sm * s.k)
def shrink(at, k, i0): K.nail[i0:] = [(bn, at + (p - at) * k, d, n, r * k) for bn, p, d, n, r in K.nail[i0:]]
K.nail = []; borrow(G_, 'leaf_04', 'fist'); b_ = b; b = Small(W_, .50); HS, HD, HF, GRIP = fist('fcR', W_, V(-.04, -1, .04), V(.06, .1, 1.)); GRIP = W_ + (GRIP - W_) * .50; shrink(W_, .50, 0); i0 = len(K.nail); FP = V(F_[0], 0, F_[2]); b = Small(FP, .56); stretch(G_, 'leaf_04', 'fd = unit(V(.50, 0, 1.))', '# ------------------------------------------------------------------ head'); shrink(FP, .56, i0); b = b_
# ------------------------------------------------------------------ head: a high round skull, a small face low in it, a short soft muzzle
c, e = K._c, K._e; K.nz = .22; K.nos = []
e('head', (0, .065, -.040), (.232, .222, .222), .06); e('head', (0, -.010, .085), (.172, .150, .112), .06); c('head', (.050, .080, .170), (.142, .056, .136), .016, .024, .050); e('head', (.105, -.078, .085), (.066, .066, .072), .045)
e('head', (0, -.106, .158), (.096, .062, .082), .045); e('head', (0, -.050, .208), (.024, .017, .020), .012); e('head', (.020, -.056, .204), (.018, .015, .020), .010); e('jaw', (0, -.158, .138), (.074, .034, .080), .040); e('jaw', (0, -.150, .196), (.046, .020, .034), .020)
b.cut('head', h(.019, -.064, .230), V(.0082, .0050, .014) * H, .005 * H, rot(20, 0, 26)); b.cut('head', h(.098, .002, .232), V(.070, .058, .040) * H, .028 * H, rot(0, 22)); b.ell('head', h(.095, .000, .146), V(.078, .070, .052) * H, .012 * H)
K.my = lambda P: K.hc[1] + H * (-.134 - .006 * smooth(.02, .08, np.abs(P[:, 0]) / H))
K.decal((.098, -.002, .200), (.34, -.02, .94), .076, [(-.94, -.08), (-.68, .40), (-.06, .63), (.56, .52), (.94, .0), (.83, -.44), (.42, -.75), (-.16, -.84), (-.65, -.65), (-.88, -.38)], -12, .013, dict(top='#c8381e', low='#ffc83c', pupil='#160a24', lash='#24123c', slit=.46, tall=.50, iris=(.0, -.10, .96), edge=.026, glow=.10))
borrow(G_, 'leaf_04', 'soft_eye'); hero.eye_paint = soft_eye; eyes0 = K._eyes; borrow(G_, 'leaf_04', 'eyes'); K._eyes = eyes
K.freeze()
for bn, p, d, n, r in K.nail: K.hard2([p - d * r * .6, p + d * r * .5, p + d * r * 1.15 - n * r * .25], np.array([1.0, .95, .25]) * r, 'nail', bn, n=5, seg=7, flat=.45, up=n)
borrow(G_, 'leaf_04', 'mesh', 'tube', 'blade', 'under', 'turn', 'short', 'reach', 'eul', 'at_', 'frame')
# ------------------------------------------------------------------ pose first: the right hand holds the roof, the left holds his own foot
HEADS = {q[0]: np.array(q[2], float) for q in b.bones}; PAR = {q[0]: q[1] for q in b.bones}; G = {q: np.eye(4) for q in HEADS}; POSE = {}
turn('spine', eul(.02, .03, -.03)); turn('neck', eul(.0, .05, .03)); turn('head', eul(-.03, .05, .12))
UPR = unit(V(-.30, 1., -.10)); OUT = unit(V(-.35, .0, 1.)); hand = frame(UPR, OUT) @ frame(-HS, HD).T; WR = V(.330, .895, .150); reach('R', WR, V(.9, -.6, -.3), hand); GP = at_('fcR', GRIP)
reach('L', V(-.300, .150, .170), V(-.8, .1, -.8), eul(0, -.25, 0)); K.pose = dict(POSE, root=[0, .02, 0])
INH = lambda v: (np.c_[v, np.ones(len(v))] @ np.linalg.inv(G['fcR']).T)[:, :3]
# ------------------------------------------------------------------ the roof: one ginkgo leaf, a fan with a notch, pleated like a paper fan, the light shines through it
AP = GP + V(-.060, .225, -.015); D_ = unit(V(-.66, .73, .10)); N_L = unit(V(-.10, -.62, .78)); N_L = unit(N_L - D_ * (N_L @ D_)); SD = np.cross(N_L, D_); SD = SD if SD[1] > 0 else -SD; R0 = .50
tube([GP - UPR * .115 + V(.006, 0, .004), GP, GP + UPR * .085, lerp(GP, AP, .75) + V(-.004, .01, 0), AP + D_ * .03], [.0085, .0105, .0105, .0100, .0085], 'stem', 'fcR', 22, 8, False, 0., 3., (0, 0, 1), INH)
def roof(nr=16, na=73):
    th = np.radians(np.linspace(-80, 80, na)); t = np.linspace(0, 1, nr)[:, None]; ed = 1 - .30 * np.exp(-((th + .06) / .085) ** 2) - .06 * np.exp(-((th - .75) / .06) ** 2) - .05 * np.exp(-((th + .85) / .05) ** 2) + .018 * np.sin(th * 23) + .010 * np.sin(th * 41 + 1); r = R0 * ed[None] * np.clip(np.cos(th * .62), .1, 1)[None] ** .5 * (.05 + .95 * t)
    z = .30 * (r / R0) ** 2 * R0 * -1 + .011 * np.sin(th * 26)[None] * smooth(.1, .8, t) * (r / R0) + .030 * np.sin(th * 3.1 + .6)[None] * t ** 2; return AP + D_ * (r * np.cos(th))[..., None] + SD * (r * np.sin(th))[..., None] + N_L * (z * -1)[..., None], np.repeat(t, na), np.tile(np.linspace(0, 1, na), nr)
gv, gt, gx = roof(); nr, na = gv.shape[:2]; gv = INH(gv.reshape(-1, 3)); i_, j_ = np.meshgrid(np.arange(nr - 1), np.arange(na - 1), indexing='ij'); a = (i_ * na + j_).ravel(); F = np.vstack([np.c_[a, a + na, a + 1], np.c_[a + 1, a + na, a + na + 1]]); NV = np.cross(gv[F[:, 1]] - gv[F[:, 0]], gv[F[:, 2]] - gv[F[:, 0]]).mean(0); NV = unit(NV); mesh(np.vstack([gv, gv - NV * .004]), np.vstack([F, F[:, ::-1] + nr * na]), np.tile(gt, 2), np.tile(gx, 2), 'gink', 'fcR', False)
APB = INH(AP[None])[0]
# three leaves that were autumn a moment ago
for i in range(3): f = 2 * pi * i / 3; B(f'orb{i}', 'spine', V(np.sin(-f) * .42, .55, np.cos(-f) * .42))
for p, d, n, l, bn in ((V(-.450, .930, .120), (-.5, -.8, .2), (.4, .2, .9), .085, 'orb0'), (V(-.520, .640, .200), (.3, -.9, .1), (.6, .1, .8), .075, 'orb1'), (V(.470, .560, .260), (.2, .9, .1), (-.2, .3, .9), .070, 'orb2')): blade([(p, d, n, l, l * .26)], 'fly', bn, None, 7, .30, .25)
# ------------------------------------------------------------------ fluff
NEAR = [('faR', S_, E_, .066), ('fbR', E_, W_, .055), ('baR', A_, N_, .088), ('bbR', N_, F_, .060)]
def seg(P, a, c_): d = c_ - a; u = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - u[:, None] * d, axis=1)
SK = HC + V(0, .055, -.03) * H; ishead = lambda P: (np.linalg.norm(P - SK, axis=1) < .245 * H) | ((np.linalg.norm(P - HC, axis=1) < .24 * H) & (P[:, 1] > .60))
def boneat(P, N):
    o = np.where(P[:, 1] < .255, 'hips', np.where(P[:, 1] < .395, 'spine', 'chest')).astype(object); bd = np.full(len(P), 1.12)
    for n, a, c_, r in NEAR: d = seg(P, a, c_) / r; m = (d < bd) & (P[:, 0] > .09); o[m] = n; bd = np.where(m, d, bd)
    far = np.stack([seg(P, a, c_) / r for _, a, c_, r in NEAR], 1); out = (P[:, 0] > .205) & (bd >= 1.12); o[out] = np.array([q[0] for q in NEAR], object)[far[out].argmin(1)]; o[ishead(P)] = 'head'; return o.astype(str)
def facearea(P): q = (P - HC) / H; return np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.045, .140)) / V(.170, .150, .20), axis=1)
def keep(P, N): return ((facearea(P) > 1.0 + .20 * (P[:, 1] > HC[1] - .03 * H)) | (P[:, 2] < HC[2] - .02)) & (seg(P, W_, W_ + HD * .12) > .078) & (np.linalg.norm((P - FP - V(.035, .035, .07)) * V(1, 1, .72), axis=1) > .104) & (P[:, 1] > .030) & ~((np.linalg.norm((P - V(0, .315, .13)) / V(.085, .115, .10), axis=1) < 1.) & (P[:, 2] > .08))
def flow(P, N):
    q = P - HC; hd = ishead(P); d = np.c_[P[:, 0] * .9, -1. + 0 * P[:, 0], P[:, 2] * .8]; r_ = np.c_[q[:, 0] * 1.2, q[:, 1] * 1.0 - .02, q[:, 2] * .4 - .10]; d = np.where(hd[:, None], r_ * 5, d); arm = (seg(P, S_, E_) < .075) | (seg(P, E_, W_) < .062); return np.where((arm & ~hd)[:, None], (W_ - S_) * 3 + V(.1, -.2, 0), d)
pelt(K, [0, .02, -.32], [.66, 1.05, .36], keep, flow, lambda P, N: np.where(ishead(P), .050 + .020 * smooth(1.0, 1.4, facearea(P)), .058), lambda P, N: np.where(ishead(P), .0205, .0225 - .0105 * smooth(.17, .06, np.linalg.norm((P - V(.165, .420, .0)) * V(1, .8, .8), axis=1))), boneat, lambda P, N: np.full(len(P), 'fuzz'), lift=.42, width=.150, sag=.10)
def hair(p, d, l, r, bend, pal, bone): d = unit(V(*d)); tube([p - d * .012, p + d * l * .35, p + d * l * .72 + V(*bend) * l * .20, p + d * l + V(*bend) * l * .55], [r * .8, r, r * .72, r * .06], pal, bone, 9, 6, False)
CR = K.hit(h(0, .10, -.02), V(.05, 1, .05), .4)[0]
for a, l, r, k in ((0., .185, .0115, 0), (.9, .135, .0095, 1), (2.4, .125, .0095, 1), (3.7, .145, .0100, 1), (5.2, .120, .0090, 1), (1.7, .100, .0085, 1), (4.5, .095, .0085, 1)): hair(CR + V(np.sin(a), 0, np.cos(a)) * .012 * k, (np.sin(a) * .38 * k + .06, 1., np.cos(a) * .34 * k - .05), l, r, (np.sin(a) * .5 + .30 * (1 - k), -.15, np.cos(a) * .4 + .25 * (1 - k)), 'tuft', 'head')   # the tuft
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
def furc(P):
    g = noise3(P, 46., 3); big = noise3(P, 6., 2); v = .26 + .40 * smooth(.05, 1.0, P[:, 1]) + .36 * (g - .5) + .30 * (big - .5); c_ = ramp(['#8a1f2a', '#d8481e', '#ff8024', '#ffb03c', '#ffe08a'], np.clip(v, 0, 1)); un = smooth(.24, .12, np.linalg.norm((P - V(0, .33, .16)) * V(1, .8, 1), axis=1)); return mix(c_, X('#ffd89a'), un * .55), g
def base(A, N, q, P): c_, g = furc(P); return np.ones(len(P)), c_ * .92, 0.
def m_belly(A, N, q, P): d = np.linalg.norm((A - V(0, .315, .13)) / V(.090, .120, .12), axis=1) + .16 * (noise3(P, 30., 2) - .5); return smooth(1.08, .92, d) * (P[:, 2] > .05), mix(X('#7a5ab8'), X('#a88ae0'), noise3(P, 18., 3)), 0.
def m_face(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.045, .140)) / V(.176, .154, .20), axis=1) + .06 * (noise3(P, 30., 2) - .5); return smooth(1.08, .94, d) * (q[:, 2] > -.02), mix(X('#6a48ac'), X('#8a68d0'), noise3(P, 18., 3)), 0.
def m_ring(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(.092, .004, .16)) / V(.100, .082, .12), axis=1) + .10 * (noise3(P, 24., 2) - .5); return smooth(1.12, .84, d) * .55, mix(X('#a68ae4'), X('#c0a8f0'), noise3(P, 30., 2)), 0.   # the pale skin that all young ones of his kind have round eyes and muzzle
def m_muz(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.112, .170)) / V(.100, .066, .110), axis=1); return smooth(1.14, .82, d) * .75, mix(X('#a58ae0'), X('#c8b0f4'), smooth(.3, .8, noise3(P, 24., 3))), 0.
def m_mouth(A, N, q, P): a = np.abs(q[:, 0]); return smooth(.0052, .0018, np.abs(P[:, 1] - K.my(P)) / H / np.interp(a, [0, .035, .058], [1., .85, .25])) * smooth(.064, .052, a) * (q[:, 2] > .09), '#2c1650', 0.
def nostril(A, N, q, P): return smooth(1.15, .75, np.linalg.norm((hq(q) - V(.019, -.063, .224)) / V(.0092, .0066, .020), axis=1)), '#241040', 0.
def m_hand(A, N, q, P): d = np.minimum(seg(A, W_, W_ + HD * .12) - .058, np.linalg.norm((A - FP - V(.035, .035, .07)) * V(1, 1, .72), axis=1) - .102); return smooth(.012, -.008, d + .02 * (noise3(P, 40., 2) - .5)), mix(X('#4a2f88'), X('#7a5abc'), smooth(.2, .8, noise3(P, 22., 3))), 0.
K.coat('#e8641e', '#e8641e', '#e8641e', 'bare', .05, .8, tone=.06, gap=.3, nose=None, mouthc='#2c1650', marks=[base, m_belly, m_hand, m_face, m_ring, m_muz, m_mouth, nostril])
skin0, pal0 = K._skin, K._pal
def skin(P, N): c_, hm, ro, em = skin0(P, N); g = noise3(P, 90., 3) - .5; return c_ * (1 + .22 * g)[:, None], hm + .0022 * g, ro * 0 + .70, em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p); s_ = np.abs(x - .5) * 2; one = np.ones(len(t)); dh = np.linalg.norm(P - INH(GP[None])[0], axis=1)
    if nm == 'fuzz': c_, g = furc(P); c_ = c_ * (.82 + .32 * smooth(.0, .8, t))[:, None]; c_ = mix(c_, X('#ffe6a0'), smooth(.5, 1., t) * .34); c_ = mix(c_, ramp(['#2fae4a', '#a8e84a', '#ecffa0'], t), smooth(.26, .10, dh) * (P[:, 0] > 0) * .85); em = c_ * (.06 + .08 * t)[:, None]; ro = one * .82
    elif nm == 'tuft': c_ = ramp(['#c8401e', '#ff8a28', '#ffc84a', '#c8ee5a', '#6fd84a'], np.clip(t * 1.05, 0, 1)); em = c_ * (.06 + .30 * smooth(.6, 1., t))[:, None]
    elif nm == 'gink':   # veins that fan out and fork; green light runs from the stalk, the rim is still gold with a breath of red
        th = (x - .5) * 160 / 13.; f1 = smooth(.20, .05, np.abs(((x * 21) % 1) - .5)); f2 = smooth(.22, .06, np.abs(((x * 42 + .5) % 1) - .5)) * smooth(.42, .55, t); vn = np.maximum(f1, f2 * .8) * smooth(.04, .16, t); g = noise3(P, 12., 3); u = np.clip(t * .98 + .34 * (g - .5) + .05 * np.sin(x * 60), 0, 1); c_ = ramp(['#1fa84e', '#4fd25a', '#b4ee54', '#ffe04a', '#ffb62e', '#ff8a2a'], u); c_ = mix(c_, X('#fbffc8'), vn * .55); em = c_ * (.16 + .10 * vn)[:, None] + X('#7aff8a') * (vn * .50 * smooth(.75, .1, t))[:, None]; hm = hm - .0010 * vn; ro = one * .55
    elif nm == 'fly': u = (P[:, 1] < .70) * .5 + (P[:, 0] > 0) * .5; mid = smooth(.18, .05, np.minimum(x, 1)); c_ = ramp(['#ff7a24', '#ffc83c', '#8ce04a'], u); c_ = mix(c_, X('#fff6c0'), mid * .7); em = c_ * .14
    if nm != 'stem': k_ = np.exp(-(dh / .10) ** 2) * (P[:, 0] > 0); em = em + X('#9aff7a') * (k_ * .16)[:, None]
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.60, .58, .54); K.alive = .08
from wonder import wonder
from fairykit import follow; follow(K)   # the fur bends with the skin
wonder(K, flow=[('fuzz', .25), ('gink', .20)], trace='leaves', power='fcR', reach=.16)
K.save(res=.0050, tris=24000, head_tex=2.4)
