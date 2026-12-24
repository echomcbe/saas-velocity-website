"""POISON 1, stage 1. NAJABUD, the child of Najasmine. One idea: a thin violet ribbon of a snake that carries its flower still shut, a tight green bud, behind its head like a bonnet.
Big head, big round eyes, a neck that is too thin for both, so everything wobbles. It hisses, and what comes out is one small puff, like from a very small kettle.
The mark of the family is the flower: here a bud with one drop of light at its point. That drop is the whole of its magic. Everything else is a child."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import plans, kit
from plans import *
K = Beast('poison_01_s1'); GLOW = '#6a4aa8'; rad = np.radians
# ------------------------------------------------------------------ the line of the animal. s runs from the head base (0) to the tail tip (L); el: how steep, az: where it heads, ro: sideways lean (degrees)
L, N_ = 3.9, 22
RR = PchipInterpolator([0, .2, .5, 1.0, 1.7, 2.4, 3.1, 3.6, 3.9], [.122, .096, .086, .098, .108, .096, .064, .032, .009]); _e = PchipInterpolator([0, .13, .30, .55, .80, 1.00, 1.18, 1.38, 1.6, 2.0, 3.9], [56, 78, 92, 112, 116, 92, 50, 16, 4, 0, 0])
EL = lambda s: _e(s) + (np.asarray(s) > 1.75) * np.degrees(np.arcsin(-RR.derivative()(s)))
AZ = PchipInterpolator([0, .33, .66, .92, 1.17, 1.5, 1.9, 2.33, 2.66, 3.0, 3.32, 3.65, 3.9], [10, 14, 34, 62, 92, 136, 214, 282, 300, 268, 214, 196, 230]); RO = PchipInterpolator([0, .2, .5, .85, 1.2, 1.5, 3.9], [-13, -10, 4, 11, 6, 0, 0])
S = np.linspace(0, L, 2401); ds = S[1]; T0 = np.stack([0 * S, np.sin(rad(EL(S))), np.cos(rad(EL(S)))], 1); PR = -np.cumsum(T0, 0) * ds
C_ = lambda s: rot(0, 0, float(RO(s))) @ rot(0, float(AZ(s)), 0); T1 = np.array([C_(q) @ t for q, t in zip(S, T0)]); PP = -np.cumsum(T1, 0) * ds  # rest line and posed line
PP[:, 1] -= (PP[:, 1] - RR(S))[S > 1.62].min(); gc = PP[(S > .85) & (S < 3.2)].mean(0); PP[:, [0, 2]] -= gc[[0, 2]]; tip = PP[-1]; d_ = np.hypot(tip[0], tip[2]); PR += V(0, tip[1], -d_) - PR[-1]; ph = np.arctan2(-tip[0], -tip[2])
BN = np.stack([0 * S, -T0[:, 2], T0[:, 1]], 1)  # belly direction
at = lambda s, A=PR: np.array([np.interp(s, S, A[:, i]) for i in range(3)])
js = np.linspace(L, 0, N_ * 3); K.serpent([at(q) for q in js], RR(js), H=1.62, head=tuple(at(0) + V(0, .170, .190)), bones=N_, k=.03); H = K.H; bone_s = lambda s: f's{int(np.clip((L - s) / L * N_, 0, N_ - 1))}'
D_ = [C_(L - (i + .5) / N_ * L) for i in range(N_)]; prev = rot(0, np.degrees(ph), 0); K.pose['root'] = [0, float(ph), 0]
for i, c in enumerate(D_): r = c @ prev.T; K.pose[f's{i}'] = [float(np.arctan2(r[2, 1], r[2, 2])), float(-np.arcsin(np.clip(r[2, 0], -1, 1))), float(np.arctan2(r[1, 0], r[0, 0]))]; prev = c
# the same line runs on through the head (s < 0) so that the scale rows flow from the crown down the neck
S2 = np.concatenate([np.arange(-.90, -1e-6, ds), S]); e2 = np.interp(S2[S2 < 0], [-.90, -.30, -.14, 0], [-6, 2, 34, 56]); TH = np.stack([0 * e2, np.sin(rad(e2)), np.cos(rad(e2))], 1); PH = at(0) + (np.cumsum(TH[::-1], 0) * ds)[::-1]; PL = np.vstack([PH, PR]); TL = np.vstack([TH, T0]); BL = np.vstack([np.stack([0 * e2, -TH[:, 2], TH[:, 1]], 1), BN]); RL = np.where(S2 < 0, np.interp(S2, [-.90, -.4, -.16, 0], [.15, .200, .170, .118]), RR(np.maximum(S2, 0)))
tree = cKDTree(PL[:, 1:])
def line(P):
    """Arc length, sideways distance, belly-side distance of every point, measured from the middle line of the snake."""
    _, j = tree.query(P[:, 1:], workers=-1); o = P - PL[j]; return np.clip(S2[j] - np.clip((o * TL[j]).sum(1), -ds, ds), S2[0], L), np.abs(P[:, 0]), (o * BL[j]).sum(1), j
# ------------------------------------------------------------------ the hood: neck muscle, then spread ribs, then two cupped half shields
HW = PchipInterpolator([-.10, .02, .12, .22, .36, .51, .72, .95, 1.15, 1.34], [.03] * 10); hs = []; hc = lambda s, x: at(s) + V(x, 0, 0) + at(s, BN) * (.022 + .85 * x * x)
for a, b in zip(hs[:-1], hs[1:]):
    m = (a + b) / 2
    for x0, x1, th in ((.0, .52, .040), (.40, 1., .021)): xa, xb = [HW(q) * (x0 + x1) / 2 for q in (a, b)]; w = HW(m) * (x1 - x0) / 2 * 1.03; K.b.slab(bone_s(m), hc(b, xb), hc(a, xa), HW(b) * (x1 - x0) / 2 * 1.03, HW(a) * (x1 - x0) / 2 * 1.03, unit(at(m, BN) - V(1.7 * (xa + xb) / 2, 0, 0)), th / w, .07 if x0 == 0 else .035)
# petals: s of the root, distance from the middle (share of the hood), direction from straight up, length, half width
FRONT, BACK = [], []
X_ = V(1, 0, 0); sp = lambda s, f_: f_ * float(HW(s)); RIBS = [(s_ - .11, .085, s_, sp(s_, f_)) for s_, f_, *_ in FRONT]
for s0_, x0_, s1_, x1_ in RIBS: K.b.cap(bone_s(s1_), hc(s0_, x0_) + at(s0_, BN) * .030, hc(s1_, x1_) + at(s1_, BN) * .010, .034, .016, .04)
ax_ = unit(V(0, .70, -.72)); b0_ = at(.20) - at(.20, BN) * .060; K.b.cap(bone_s(.20), at(.20) - at(.20, BN) * .020, b0_ + ax_ * .072, .088, .110, .055)
# ------------------------------------------------------------------ the head: short, broad, blunt; heavy venom glands, stern brow shield
e, c, sl_ = K._e, K._c, K.b.slab; h = K.h
e('head', (0, .040, -.045), (.182, .150, .185), .06); e('head', (.104, -.034, -.010), (.086, .086, .130), .08); sl_('head', h(0, .000, .04), h(0, -.030, .206), .134 * H, .074 * H, V(0, 1, .14), .62, .07 * H); e('head', (0, -.032, .224), (.054, .042, .050), .05); e('head', (.098, .034, .062), (.116, .116, .116), .030)
sl_('jaw', h(0, -.112, -.05), h(0, -.108, .190), .128 * H, .066 * H, V(0, 1, 0), .46, .04 * H); e('jaw', (0, -.110, .198), (.058, .031, .048), .02)
K.nz = .278; K.mouth(-.084, .0, .30, .0060, .235, 2., -.030); K.b.cut('head', h(.030, -.012, .268), V(.0060, .0045, .012) * H, .006 * H); K.nos = []
EYES['kid'] = [(-1.0, -.16), (-.78, .34), (-.24, .70), (.40, .74), (.90, .40), (1.0, -.10), (.70, -.56), (.10, -.78), (-.56, -.62)]
K.look('kid', at=(.1676, .0433, .1548), look=(.60, .08, .80), size=.093, top="#6cb800", low="#f6ff6a", glow=.55, slit=.40, tall=.74, tilt=0, lid=0, iris=(-.06, -.04, .88), pupil='#14041f', lash='#14041f')
def lid(k_=30):  # a smooth heavy upper lid, laid over the eye like the brow scale of a real cobra
    e_ = K.dec[-1]; p = e_['shape']; tp = p[:int(np.argmax(p[:, 0])) + 1]; q = catmull(np.c_[tp, tp[:, 0] * 0], k_)[:, :2] + V(0, .11); q = e_['o'] + (e_['u'] * q[:, :1] + e_['v'] * q[:, 1:]) * e_['z']; q = K.drop(K.b.arrays(), q, e_['d']); r = np.interp(np.linspace(0, 1, k_), [0, .3, .75, 1], [.003, .0066, .0062, .003]) * H
    for i in range(k_ - 1): K.b.cap('head', q[i] - e_['d'] * .003 * H, q[i + 1] - e_['d'] * .003 * H, r[i], r[i + 1], .007 * H)
_d = K.dec[-1]; _D = K.b.arrays(); ECW, ERW = h(.098, .034, .062), .116 * H; _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1
def lidrow(pts, up, r, out, n=17, k=.012):  # lids of soft skin that lie on the ball of the eye
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; R_ = r * H * (.55 + .45 * np.sin(np.pi * np.clip(np.linspace(0, 1, n) * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): K.b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(_S[:_i], .05, .013, .003); lidrow(_S[:_i], .17, .011, -.003, k=.02); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.05, .010, .002, k=.016); K.freeze(); _ey1 = K._eyes
def _eyes(iris, one, S=512):  # the drawn eye lies exactly on the ball of the eye
    p = _ey1(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0018); p['rough'] = .85; return p
K._eyes = _eyes
# ------------------------------------------------------------------ petals
def petal(p, d, n, L_, w, pal, bone, lift=.16, rec=.30, cup=.32, wave=.05, ph_=0., side=0., mirror=True, m=26, nx=9, prof=([0, .07, .17, .44, .66, .84, .94, 1], [.12, .46, .75, 1., .84, .45, .17, .0]), th=.006):
    """One living petal: rises from the skin, opens, and its tip rolls back. Cupped at the foot, wavy at the edge. The back side is marked with x + 2 for the painter."""
    d = unit(d); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); t = np.linspace(0, 1, m) ** .92; W = PchipInterpolator(*prof)(t) * w; C = p + d * (t * L_)[:, None] + n * (L_ * (lift * t * (1.25 - t) * 1.6 - rec * t ** 2.6))[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); M = unit3(np.cross(np.tile(q, (m, 1)), T)); M = M * np.sign((M @ n).sum()); X = np.linspace(-1, 1, nx); v, sv, xv = [], [], []
    for sg in (1, -1):
        for x in X: z = cup * W * (abs(x) ** 1.8) * (1 - .75 * t) * smooth(.0, .28, t) + wave * w * abs(x) ** 2 * np.sin(t * 13 + ph_ + 1.6 * np.sign(x)) * smooth(.15, .6, t) - .05 * W * np.exp(-(x / .16) ** 2) + sg * th * (1.02 - abs(x) ** 3) * (1 - .6 * t); v.append(C + q * (W * x)[:, None] + M * z[:, None]); sv.append(np.clip(t, 0, .999)); xv.append(np.full(m, abs(x) + (0 if sg > 0 else 2)))
    f = []
    for g in range(2):
        for i in range(nx - 1):
            for j in range(m - 1): a, b = (g * nx + i) * m + j, (g * nx + i + 1) * m + j; f += [[a, b, a + 1], [b, b + 1, a + 1]] if g == 0 else [[a, a + 1, b], [b, a + 1, b + 1]]
    v = np.concatenate(v); f = np.array(f); mid = f[len(f) // 4]; nn = np.cross(v[mid[1]] - v[mid[0]], v[mid[2]] - v[mid[0]]); f = f if np.dot(nn, n) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.concatenate(sv) + 2 * K.T(pal), np.concatenate(xv)]), 8, bone, mirror)); return C
K.pal('petal', ['#560f70', '#821380', '#b81e8a', '#dc48a4', '#ef92cb'], rim='#c9ec62'); K.pal('sepal', ['#143a22', '#2f7428', '#6fb030', '#b4dc4e'], rim='#d6f07a'); K.pal('petal2', ['#22083e', '#3f0f66', '#6a1888', '#8e2a9e'], rim='#8fbf3a')
K.pal('fang', ['#fffaf0', '#fffdf6', '#f1ffd0']); K.pal('tongue', ['#4a0a3a', '#b01a6a', '#ff5fa8']); K.pal('bud', ['#2a6a26', '#5aa02c', '#e0489e']); K.pal('dew', ['#8fdc1e', '#d6ff4a', '#f4ffb0'], glow=.45)
def grow(s_, f_, a, L_, w, pal, i, bk=False):
    x = sp(s_, f_); sg = -1 if bk else 1; p, n = K.hit(hc(s_, x), at(s_, BN) * sg, .3); a = rad(a); d = X_ * np.sin(a) + at(s_, T0) * np.cos(a); dt = unit(d - n * np.dot(d, n)); b_ = at(s_, BN); d = unit(dt * .45 + d * .55) if not bk else unit(d - b_ * .06); sd = np.cross(d, b_); n2 = unit(b_ + (n * .35 + sd * .32 if not bk else 0.))
    return petal(p - n * (.040 if bk and not i else .016), d, n2, L_, w, pal, bone_s(s_), *((.20 if i else .10, .15, .22, .045) if not bk else (.06, .12, .24, .045)), i * 1.7, .04 * np.cos(a), mirror=f_ > 0)
def bud(p, ax, L_, R_, bone, pal='bud', turn=1.15, k=5, mirror=False, n=30, m=45, bend=V(0, 0, 0)):
    """A furled flower: k petals wound round each other, each lies over the next with a clear edge. The side channel says how far it is across one petal."""
    ax = unit(ax); u = unit(np.cross(ax, V(1, .1, .05))); w = np.cross(ax, u); t = np.linspace(0, 1, n) ** .9; W = PchipInterpolator([0, .06, .26, .50, .76, .93, 1], [.30, .62, 1., .93, .56, .19, .012])(t) * R_; a = np.arange(m + 1) / m * 6.283185; sw = ((a[None] * k / 6.283185 + turn * k / 5 * t[:, None] * 1.6) % 1); r = W[:, None] * (1 + .17 * smooth(.03, .30, t)[:, None] * (sw ** .7 - .45)); C = p + ax * (t * L_)[:, None] + np.asarray(bend) * (t ** 2)[:, None]
    v = (C[:, None] + (u * np.cos(a)[:, None] + w * np.sin(a)[:, None])[None] * r[..., None]).reshape(-1, 3); f = np.array([z for i in range(n - 1) for j in range(m) for z in ([i * (m + 1) + j, (i + 1) * (m + 1) + j, i * (m + 1) + j + 1], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1])]); g = v[f[m * 8]]; f = f if np.cross(g[1] - g[0], g[2] - g[0]) @ (g.mean(0) - C[4]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.clip(t, 0, .999), m + 1) + 2 * K.T(pal), sw.ravel()]), 8, bone, mirror)); return C
tips = []; GRN = .54; s_b = .20; b0 = at(s_b) - at(s_b, BN) * .060; ax_b = unit(V(0, .70, -.72)); C_b = bud(b0, ax_b, .80, .185, bone_s(s_b), bend=V(0, .16, .05))
for k in range(5):  # the leaves that hold it: small, a little too big for their job, curled out at the points
    a = 1.2566 * k + .4; u_ = unit(np.cross(ax_b, X_)); rd = u_ * np.cos(a) + np.cross(ax_b, u_) * np.sin(a); petal(b0 + ax_b * .020 + rd * .050, unit(ax_b * .75 + rd * .80), rd, .270, .086, 'sepal', bone_s(s_b), .10, .42, .30, .03, k * 1.3, .0, mirror=False, m=14, nx=7, th=.005)
q_ = C_b[-1]; r = .040; K.ball(q_ + ax_b * r * .55, r, 'dew', bone_s(s_b), mirror=False)  # the one drop of light
# ------------------------------------------------------------------ mouth
f0 = h(.030, -.072, .228); K.hard2([f0 + V(0, .012, -.004), f0 + V(0, -.012, .004), f0 + V(0, -.024, .003), f0 + V(0, -.034, -.002)], np.array([.0070, .0062, .0040, .0008]) * H, 'fang', 'head', n=16, seg=10)
K.hard2([h(0, -.104, .10), h(0, -.092, .22), h(0, -.086, .30), h(.010, -.098, .355)], np.array([.010, .0095, .0078, .0064]) * H, 'tongue', 'jaw', False, flat=.45, n=16)
for sx in (1, -1): K.hard2([h(.010, -.0965, .350), h(.010 + .008 * sx, -.108, .385), h(.010 + .026 * sx, -.104, .420), h(.010 + .040 * sx, -.086, .445)], np.array([.0056, .0046, .0032, .0006]) * H, 'tongue', 'jaw', False, n=12)
# ------------------------------------------------------------------ paint
back, side_, lime, pale, ink = [hexc(q) for q in ('#3a1c78', '#7238ac', '#b4e23c', '#dfd998', '#1a0730')]
sig, sigb, sigc = [np.cumsum(ds / (RL * k_)) for k_ in (.235, .50, 2.30)]  # scale rows, belly plates, bars: all shrink with the body
SF = K.b.arrays(); stretch = lambda p_: V(p_[0], p_[1], p_[2] * (.80 if p_[2] > 0 else 1)); onface = lambda pts, d, n=400: (lambda C: cKDTree((K.drop(SF, K.hc + C * H, unit(d)) - K.hc) / H))(catmull([stretch(p) for p in pts], n))
SHIELD = [onface(p_, d) for p_, d in (([(0, .2, .095), (.050, .2, .050), (.062, .2, -.030), (0, .2, -.125)], (0, 1, 0)), ([(.050, .2, .050), (.112, .2, .010), (.128, .18, -.080), (.040, .2, -.080)], (.1, 1, 0)), ([(0, .2, .095), (.030, .16, .150)], (0, 1, .2)))]  # the crown is drawn like a bud
LINER = []
kb = np.floor(np.interp(.24, S2, sigb)); BANDS = [-99]; BEAD = None
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(q[:, 0]), q[:, 1:]]; s, x, v, j = line(P); r = RL[j]; hw = np.maximum(HW(np.clip(s, -.1, 1.34)), r); hood = smooth(1.02, 1.6, hw / r); em = np.zeros((n, 3)); hm = np.zeros(n)
    hd = smooth(-.045, .035, (P - at(0)) @ T0[0]); front = np.where(hood * (1 - hd) > .30, (N * BL[j]).sum(1) > 0, v > 0)  # the half shields curl forward, so there the skin normal tells front from back
    lat = np.where(front, 1 - .5 * np.clip(x / hw, 0, 1), .5 * np.clip(x / hw, 0, 1)); y = lerp(np.arctan2(x, -v) / np.pi, lat, hood)  # 0 back, .5 side, 1 belly
    # skin: night violet on the back, warmer to the side, plum to the tail and to the thin rim of the hood
    big = noise3(P, 2.1, 3) - .5; c = mix(back, side_, smooth(.08, .58, y + .22 * big)); c = mix(c, hexc('#6e1c84'), .70 * smooth(1.98, 3.74, s)); rim = np.clip(x / hw, 0, 1) * hood; c = mix(c, hexc('#74127e'), .85 * smooth(.42, .95, rim))
    # the head: dark crown, violet cheeks, magenta shadow behind the eye
    c2 = mix(hexc('#8a4cc0'), hexc('#4a2292'), smooth(.0, .085, q[:, 1] + .03 * big)); es = np.exp(-(np.linalg.norm((A - V(.150, -.040, .090)) / V(.05, .035, .055), axis=1)) ** 2 * 1.2); c2 = mix(c2, hexc('#f06ab8'), .70 * es); c = mix(c, c2, hd)
    # diamond scales in true rows, from the crown to the tail tip
    top = smooth(.02, .05, q[:, 1]) * smooth(-.19, -.15, q[:, 2]); muz = smooth(.14, .19, q[:, 2]); my = (P[:, 1] - K.my(P)) / H; chin = np.maximum(smooth(.075, .045, my + .10 * smooth(.02, -.2, q[:, 2])) * smooth(-.24, -.14, q[:, 2]), smooth(-.02, -.06, q[:, 1]) * smooth(-.30, -.2, q[:, 2])); ka = (1 - hd * np.maximum(np.maximum(top, muz), chin)) * (1 - .55 * hood * front)
    cols = 13.; sg_ = np.interp(s, S2, sig); a_, b_ = sg_ + y * cols, sg_ - y * cols; fa, fb = a_ % 1, b_ % 1; ed = np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)); tail = (fa + fb) / 2; idn = np.sin(np.floor(a_) * 12.9 + np.floor(b_) * 78.2) * 43758.5 % 1; ge = smooth(.13, .02, ed); sz = r * .235
    c = c * (1 - .50 * ge * ka)[:, None] * (1 + ka * (.36 * (tail - .5) + .16 * (idn - .5)))[:, None]; hm += ka * sz * (.13 * smooth(0, .3, ed) + .12 * tail)
    # the pale chevron bars of a king cobra: widest on the spine, running out in a point on the flank, gone at the tail tip
    mark = hood * (~front) * smooth(.16, .24, s) * smooth(.86, .74, s); st_ = smooth(.07, .12, s) * (1 - hd) * smooth(3.78, 3.49, s) * (1 - mark); u = np.interp(s, S2, sigc) + .62 * y; run = smooth(.78, .12, y) ** .6 * np.where(front, 1 - hood, 1.); lc = mix(hexc('#a884d8'), hexc('#dcd4a0'), smooth(.60, .05, y)); lc = mix(lc, hexc('#d98ad0'), .55 * smooth(2.70, 3.60, s)) * (1 - .38 * ge)[:, None]
    for at_, wd in ((0., .088), (.215, .030)): fu = ((u - at_) % 1) - .5; w = wd * run; on = (w > .006) * st_ * (np.interp(np.floor(u - at_) + .5, sigc, S2) > .42); bar = smooth(w + .008, w - .008, np.abs(fu)) * on; halo = smooth(w + wd * 1.1 + .02, w + .01, np.abs(fu)) * on; c = c * (1 - .50 * halo * (1 - bar))[:, None]; c = mix(c, lc, bar); rise = .04 + .96 * smooth(3.24, 0.32, s) ** 1.7; core = np.exp(-(fu / (.62 * w + 1e-4)) ** 2) * bar; em = em + mix(lc, hexc('#eaff8a'), .5 * core) * ((.05 * bar + .10 * core) * rise * (1 - .5 * ge))[:, None] + hexc('#7ee83a') * (.02 * halo * (1 - bar) * rise)[:, None]  # the poison glows inside the bands and rises to the bite: bright at the neck, asleep at the tail; one broad bar, one fine echo behind it, all the way down
    # the false eyes on the back of the hood, petal shaped, with one fang between them: whoever comes from behind is being watched too
    if mark.max() > 0: ux, us = x - .152, s - .455; ca, sa = np.cos(.42), np.sin(.42); u_, v_ = ux * ca - us * sa, us * ca + ux * sa; e_ = np.where(np.abs(u_) < .150, np.abs(v_) / (.084 * np.clip(1 - (u_ / .150) ** 2, .02, 1)), 9.); m_ = mark > .5; e_ = np.where(m_, e_, 9.); c = c * (1 - .55 * smooth(1.6, 1.0, e_))[:, None]; ey = mix(hexc('#ff7cc8'), hexc('#8c1480'), smooth(.15, .60, e_)); sl2 = smooth(1.2, .8, np.abs(u_ + .01) / (.020 * np.clip(1 - (v_ / .066) ** 2, .02, 1))); ey = mix(ey, hexc('#140420'), sl2); c = mix(c, hexc('#d8ea74') * (1 - .3 * ge)[:, None], smooth(1.02, .96, e_)); c = mix(c, ink, smooth(.74, .69, e_)); c = mix(c, ey, smooth(.60, .55, e_)); ts = np.clip((s - .550) / .215, 1e-4, .9999); ws = .058 * ts ** .42 * (1 - ts) ** .85; ln = smooth(ws * 1.10, ws * .88, x) * (s > .552) * (s < .763) * m_ * smooth(1.0, 1.06, e_); c = c * (1 - .5 * smooth(ws * 2.2 + .004, ws, x) * (s > .54) * (s < .775) * m_ * (e_ > 1.05) * (1 - ln))[:, None]; c = mix(c, hexc('#d8ea74') * (1 - .3 * ge)[:, None], ln)
    # belly plates, each lapping over the next, with the two dark throat bands
    ww = r * .82 + .034 * hood * smooth(.05, .35, s); fb_ = np.interp(s, S2, sigb) + .14 * (x / ww) ** 2; ff = fb_ % 1; id_ = np.floor(fb_); wv = ww * (1 + .06 * np.sqrt(np.clip(1 - (2 * ff - 1) ** 2, 0, 1))); be = smooth(wv * 1.025, wv * .975, x) * front * (1 - hd)
    bc = mix(pale, hexc('#a9bb58'), smooth(.7, 2.4, s)); bc = mix(bc, hexc('#b98cc4'), .75 * smooth(1.98, 3.42, s)); bc = mix(bc, hexc('#7d3a92'), .55 * smooth(.45, 1.02, x / wv) ** 1.5); bd = np.isin(id_, BANDS) * 1.; bc = mix(bc, mix(hexc('#34085c'), hexc('#6a1684'), smooth(.3, 1., x / wv)), .97 * bd); bc = bc * (.74 + .36 * smooth(0, .6, ff))[:, None] * (1 - .62 * smooth(.10, .015, np.minimum(ff, 1 - ff)))[:, None]
    c = mix(c, bc, be); hm = lerp(hm, r * .5 * (.12 * smooth(0, .10, ff) + .07 * (1 - ff)), be); edge = smooth(1.20, 1.04, x / wv) * front * (1 - be) * (1 - hd); c = c * (1 - .45 * edge)[:, None]
    # spread ribs under the skin of the hood
    for s0_, x0_, s1_, x1_ in RIBS: tt = np.clip((x - x0_) / (x1_ - x0_), 0, 1.6); dl = np.abs(s - lerp(s0_, s1_, np.minimum(tt, 1.))); gt = smooth(.02, .35, tt) * smooth(1.5, 1.1, tt) * front * (1 - be) * (1 - hd); rb = np.exp(-(dl / .012) ** 2) * gt; c = c * (1 - .34 * np.exp(-((dl - .034) / .016) ** 2) * gt)[:, None]; c = mix(c, hexc('#b1379c'), .55 * rb * (.35 + .65 * tt.clip(0, 1)))
    lv = np.zeros(n); vv = y * np.pi * .104; nl = noise3(P + 7., 22., 3) - .5
    for s1, y1, w_, bow in ((.60, .56, .050, .030), (.40, .80, .040, .024), (.04, .66, .040, -.020), (.80, .0, .036, 0.)):
        ex, ey = s1 - .20, y1 * np.pi * .104; Ln = np.hypot(ex, ey); t = ((s - .20) * ex + vv * ey) / Ln ** 2; d = np.abs(((s - .20) * ey - vv * ex) / Ln + bow * np.sin(np.pi * np.clip(t, 0, 1))); w = w_ * (np.interp(t, [-.2, .0, .30, .55, .80, 1.], [.9, .85, 1., .80, .42, .0])); own = smooth(1.02, .66, t + .42 * (idn - .5)); m = smooth(w + .004, w - .003, d) * (t > -.2) * own
        gl = ramp(['#143a22', '#1f5a28', '#3f8a2c', '#8cc63c'], np.clip(t * 1.05 + .5 * nl, 0, 1)); gl = mix(gl, hexc('#c9ec62'), .55 * smooth(w - .011, w - .004, d) + .40 * np.exp(-(d / .0045) ** 2) * smooth(.9, .5, t)); gl = gl * (1 - .45 * ge)[:, None] * (1 + .30 * (tail - .5) + .22 * (idn - .5))[:, None]; sh = smooth(w + .034, w, d) * (t > -.2) * (t < 1) * own; c = c * (1 - .34 * sh * (1 - m) * (1 - hd))[:, None]; m = m * (1 - lv) * (1 - .9 * hd); c = mix(c, gl, m); lv = np.maximum(lv, m)
    cup = smooth(.030, .066, (P - b0_) @ ax_) * smooth(.23, .17, np.linalg.norm(P - b0_, axis=1)) * (1 - hd); cg = ramp(['#1f5a28', '#2f7428', '#5aa02c'], np.clip(.4 + .6 * nl + 3. * ((P - b0_) @ ax_), 0, 1)) * (1 - .40 * ge)[:, None]; c = mix(c, cg, cup); lv = np.maximum(lv, cup); hm = hm + .0030 * lv; em = em * (1 - lv)[:, None]
    # big head shields, lip scales, eye liner
    hh = np.zeros(n); global BEAD
    if BEAD is None: g_ = np.stack(np.meshgrid(*[np.arange(-22, 23)] * 3, indexing='ij'), -1).reshape(-1, 3); BEAD = cKDTree(g_ + np.random.default_rng(5).uniform(-.30, .30, g_.shape))
    g1, g3 = noise3(P + 3., 120., 2) - .5, noise3(P + 11., 10., 3) - .5; D2, _ = BEAD.query(A / .0215, k=2, workers=-1); cel = D2[:, 1] - D2[:, 0]; bd_ = hd * smooth(.32, .27, q[:, 2]) * smooth(-.085, -.05, q[:, 1]); c = c * (1 + (-.34 * smooth(.22, .05, cel) + .16 * smooth(.2, .7, cel)) * bd_ + hd * (.22 * g1 + .40 * g3))[:, None]; hh += .0022 * smooth(.02, .5, cel) * bd_  # small round scales of a young skin, all the way down to the nose
    for z_ in SHIELD: d, _ = z_.query(A, workers=-1); gz = smooth(.0052, .0012, d); c = c * (1 - .60 * gz * hd)[:, None]; hh -= .0020 * gz
    up_ = my > 0; lip = np.where(up_, smooth(.052, .020, my + .10 * smooth(.02, -.2, q[:, 2])), smooth(-.100, -.080, my + .0 * q[:, 2]) * 0 + 1.) * smooth(-.20, -.06, q[:, 2]) * hd; lip = np.maximum(lip, hd * smooth(-.085, -.105, q[:, 1])); lc2 = mix(hexc('#a86fb4'), pale, np.where(up_, smooth(.045, .008, my), 1.)); lb = ((q[:, 2] + .012) / np.where(up_, .050, .046)) % 1; lg = smooth(.10, .02, np.minimum(lb, 1 - lb)) * (np.abs(my) < .060) * smooth(.235, .215, q[:, 2]); c = mix(c, lc2, .88 * lip); c = c * (1 - .45 * lg * lip)[:, None]; hh -= .0018 * lg * lip
    for tr_, w_, col, gl in LINER: d, jj = tr_.query(A, workers=-1); t = jj / 399.; kk = w_ * np.sin(np.pi * np.clip(t * .93 + .04, 0, 1)) ** .7; a = smooth(kk * 1.15, kk * .85, d) * hd; c = c * (1 - .5 * smooth(kk * 2.4, kk, d) * hd * (1 - a))[:, None]; c = mix(c, col, a); em = em * (1 - a)[:, None] + col * (a * gl)[:, None]
    hm = hm + hh * hd
    for e_ in K.dec: so = np.exp(-(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - e_['o'], axis=1) / (e_['z'] * 1.12)) ** 4); c = c * (1 - .60 * so)[:, None]
    nd = np.linalg.norm((A - V(.030, -.012, .272)) / V(.009, .0075, .03), axis=1); c = c * (1 - .7 * smooth(1.2, .7, nd))[:, None]
    inz = (q[:, 2] > K.mz[0] + .015) * (q[:, 2] < K.mz[1]); ins = smooth(.020, .012, np.abs(my)) * smooth(.40, .72, np.abs(N[:, 1])) * inz; mc = mix(hexc('#4a0c3e'), hexc('#c8508e'), smooth(.02, .24, q[:, 2])); c = mix(c, mc, ins); hm = hm * (1 - ins); li = smooth(.009, .003, np.abs(my)) * inz * (1 - ins); c = c * (1 - .6 * li)[:, None]; em = em * (1 - ins)[:, None]
    return c, hm, np.clip(lerp(.74 + .08 * hd, .60, np.maximum(be, lip * hd)) + .25 * (noise3(P, 40., 2) - .5), .5, .95), em
def foot(P, front): s, x, v, j = line(P); y = (1 if front else 0) + (-.5 if front else .5) * np.clip(x / HW(np.clip(s, -.1, 1.34)), 0, 1); return mix(mix(back, side_, smooth(.08, .58, y)), hexc('#74127e'), .85 * smooth(.42, .95, np.clip(x / HW(np.clip(s, -.1, 1.34)), 0, 1))) * .86
def _petal(name, t, x, P, N):
    """Petal picture: throat as dark as the hood skin, colour that wakes up towards the tip, side veins that leave the rib in even steps, a thin lime hem."""
    p = K.pals[name]; bk = x > 1.5; x = np.clip(np.where(bk, x - 2, x), 0, 1); c = ramp(p['c'], np.clip(t * 1.0 - .10 * x ** 2 * (1 - t), 0, 1)); hm = np.zeros(len(t)); inner = name == 'petal'; vc = hexc(p['rim']); silk = np.sin(x * 34 + 5 * noise3(P, 6., 2)) * .5 + .5; c = c * (1 - .10 * silk * smooth(1, .5, t))[:, None]
    vt = t * 8.0 - x ** .8 * 2.2; vf = np.abs((vt % 1) - .5) * 2; vein = smooth(.87, .98, vf) * smooth(.94, .45, x) * smooth(.05, .22, t) * smooth(1., .75, t); c = mix(c, c * .42, vein * .65); hm -= .0020 * vein
    rw = x / (.060 * (1.22 - t)); rb = smooth(1.35, .65, rw) * smooth(1., .80, t) * smooth(.10, .34, t); c = c * (1 - .35 * np.exp(-(rw / 2.6) ** 2) * (1 - rb) * smooth(1, .7, t))[:, None]; c = mix(c, vc, rb * (.85 - .40 * t)); hm += .0026 * rb; rm = smooth(.945, .975, x) * smooth(.12, .34, t); rm = np.maximum(rm, smooth(.978, .992, t)); c = mix(c, vc, rm * .85)
    c = mix(foot(P, inner), c, smooth(.06, .34, t + .06 * (1 - x)))
    if inner: sp = smooth(.55, .75, np.sin(t * 62) * np.sin(x * 21 + 1.2)) * smooth(.38, .20, t) * smooth(.12, .22, x) * smooth(.9, .75, x); c = c * (1 - .60 * sp)[:, None]
    c = np.where(bk[:, None], mix(c, hexc('#4c1274'), .50) * .8, c); return c, hm, .72 + .16 * smooth(.40, .05, t), vc * (.06 * np.maximum(rm, rb * .5) * ~bk)[:, None] + c * (.04 * (inner & ~bk))[:, None]
def _budp(name, t, x, P):
    """The furled flower: green leaves with a pale edge hold it below, above them the colour wakes up; the edge of every petal is a fine lime line."""
    n0 = noise3(P, 22., 3) - .5; n1 = noise3(P, 95., 2) - .5; fv = np.sin(x * 40 + 6 * n0) * .5 + .5; ed = smooth(.10, .02, np.minimum(x, 1 - x)); hm = -.0016 * fv * .5 - .0020 * smooth(.05, .0, x)
    g = ramp(['#143a22', '#2a6a26', '#5aa02c', '#a8d64a'], np.clip(t * 1.25 + .30 * n0, 0, 1)); q = ramp(['#560f70', '#a01c88', '#e0489e', '#ff9fd0'], np.clip((t - GRN) / (1 - GRN) + .25 * n0, 0, 1)); tip = GRN + .20 * (1 - np.abs(2 * x - 1)) ** .8 - .06; up = smooth(-.012, .012, t - tip); c = mix(g, q, up); c = mix(c, hexc('#c9ec62'), .65 * np.exp(-((t - tip) / .014) ** 2)); c = c * (1 - .16 * fv + .30 * n1)[:, None]; c = c * (1 - .50 * smooth(.0, .16, x) * smooth(.34, .16, x) * .5)[:, None]; c = mix(c, hexc('#cdf06a'), .55 * ed * smooth(.1, .3, t)); lit = smooth(.55, 1., t); return c, hm, .84 + .1 * n0, c * (.05 + .42 * lit ** 2)[:, None]
_hard0 = K._hard
def _hard(k, P, sv, N, ed):
    c, h_, r, e_ = _hard0(k, P, sv, N, ed); names = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1)
    for j in np.unique(i):
        if names[j].startswith('petal'): z = i == j; c[z], h_[z], r[z], e_[z] = _petal(names[j], t[z], K.sidev[z], P[z], N[z])
        elif names[j] == 'bud': z = i == j; c[z], h_[z], r[z], e_[z] = _budp('bud', t[z], np.clip(K.sidev[z], 0, 1), P[z])
        elif names[j] == 'sepal': z = i == j; c[z], h_[z], r[z], e_[z] = _petal('sepal', t[z], K.sidev[z], P[z], N[z])
        elif names[j] == 'dew': r[i == j] = .20
    return c, h_, r, e_
K._skin, K._hard = _skin, _hard
# ------------------------------------------------------------------ smooth skinning: the coil bends like a hose, not like a folding ruler
_sk = kit.skin
def skin2(A, P, nb, side):
    W = _sk(A, P, nb, side); s, x, v, j = line(P); si = np.array([K.b.names[f's{i}'] for i in range(N_)]); hi, ji = K.b.names['head'], K.b.names['jaw']; q = K.hp(P); f = smooth(-.07, .05, (P - at(0)) @ T0[0]); jw = np.where(W[:, hi] + W[:, ji] > 1e-6, W[:, ji] / (W[:, hi] + W[:, ji] + 1e-9), 0); u = np.clip((L - s) / L * N_ - .5, 0, N_ - 1); c = np.clip(np.round(u), 0, N_ - 1).astype(int); t = u - c; W[:] = 0; r = np.arange(len(P))
    for o, w in ((-1, .5 * (.5 - t) ** 2), (0, .75 - t * t), (1, .5 * (.5 + t) ** 2)): np.add.at(W, (r, si[np.clip(c + o, 0, N_ - 1)]), w * (1 - f))
    W[:, hi] += f * (1 - jw); W[:, ji] += f * jw; return W
# texture budget: sharp face, sharp hood front, less for the coil and the hidden petal backs
_un = kit.unwrap; kt = np.interp(S2, [-.9, -.05, .12, .5, 1.0, L], [2.3, 2.3, 1.75, 1.6, .92, .80]); PT = np.concatenate([[[0, 0, 0]], np.cumsum((PL[1:] - PL[:-1]) * kt[1:, None], 0)])
def unwrap2(v, f, n, size):
    n0 = len(v) - sum(len(q[0][0]) * (2 if q[3] else 1) for q in K.parts); _, j = tree.query(v[:n0, 1:], workers=-1); w = v.copy(); w[:n0] = PT[j] + (v[:n0] - PL[j]) * kt[j, None]; o = n0; names = list(K.pi)
    for (pv, pf, sl), m, bn, mir in K.parts:
        nm = names[int(sl[0, 0] // 2)]; bkf = sl[:, 1] > 1.5
        for _ in range(2 if mir else 1):
            for z, k_ in ((~bkf, dict(petal=1.55, petal2=.75).get(nm, 1.6)), (bkf, dict(petal=.55, petal2=1.0).get(nm, 1.))): ix = o + np.nonzero(z)[0]; w[ix] = v[ix] * k_ + V(0, 0, 30. * bkf.any() * (z is bkf))
            o += len(pv)
    return _un(w, f, n, size)
kit.unwrap = unwrap2; kit.skin = skin2; K.alive = .10; K.shade = (.46, .40, .66)
K.pose.update(head=[.10, .20, .16], jaw=[.022, 0, 0])
# ============================================================ the power at work: venom that glows, runs and hisses, and the breath that rises from it
import struct
from PIL import Image
import hero; from eyes import alive; _ep = hero.eye_paint
hero.eye_paint = lambda x, y, shape, **k: alive(*_ep(x, y, shape, **{**k, 'spark': 0.}), x, y, iris=(.03, .0, .62), pupil=(.20, .86), light=(-.30, .20), glint=.45)  # a living eye: threads, depth, the shadow of the lid
_ye = K._eyes; K._eyes = lambda *a, **k: {**_ye(*a, **k), 'rough': .85}
PI2 = 6.283185; SOL, MIS = [[], [], [], [], 0], [[], [], [], [], 0]; K.b.bone('perch', 'root', [0, 0, 0]); RX = np.random.default_rng(17)
def putx(M, v, f, u, w): M[0].append(np.asarray(v, float)); M[1].append(np.asarray(f, int) + M[4]); M[2].append(u); M[3].append((w, len(v))); M[4] += len(v)
def gridx(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def dropx(p, r, w, st=1.5, t0=0., t1=.9, n=8, m=9): a, q = np.linspace(-PI2 / 4, PI2 / 4, n), np.arange(m + 1) / m * PI2; k = np.sin(a); wd = np.cos(a) * (np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1) if st > 1.05 else 1.); putx(SOL, np.stack([np.outer(wd, np.cos(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3) * r + p, gridx(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .34 + .02, np.repeat(np.linspace(t0, t1, n), m + 1)], w)
def tubex(P, r, w, u0=.42, u1=.66, seg=6): n = len(P); T = unit3(np.gradient(P, axis=0)); A2 = unit3(np.cross(T, V(.31, .27, .91))); B2 = np.cross(T, A2); a = np.arange(seg + 1) / seg * PI2; r = np.broadcast_to(r, (n,)); putx(SOL, (P[:, None] + (A2[:, None] * np.cos(a)[None, :, None] + B2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3), gridx(n, seg + 1), np.c_[np.tile(lerp(u0, u1, np.arange(seg + 1) / seg), n), np.repeat(np.linspace(.01, .99, n), seg + 1)], w)
def leafx(q, d, L_, w_, up, w, n=9): C = q + d * (np.linspace(0, 1, n) * L_)[:, None] + V(0, 1, 0) * (.10 * L_ * np.sin(PI2 / 2 * np.linspace(0, 1, n)))[:, None]; s_ = unit(np.cross(d, up)); x = np.linspace(-1, 1, 5); W_ = w_ * np.sin(PI2 / 2 * np.linspace(.03, 1, n) ** .8); nn = np.cross(s_, d); putx(SOL, (C[:, None] + s_ * (x[None] * W_[:, None])[..., None] + nn * (.35 * W_[:, None] * np.abs(x)[None] ** 1.6)[..., None]).reshape(-1, 3), gridx(n, 5), np.c_[np.tile(.70 + .28 * (x * .5 + .5), n), np.repeat(np.linspace(.01, .99, n), 5)], w)
PUDS = []
def glasspud(bn, bi, one, S):  # flat shining puddles: a soft edge that runs out into nothing, and rings that spread where a drop has landed
    v, f, u, o_ = [], [], [], 0; m, g = 32, 8; tau = 2 * np.pi; a = np.arange(m + 1) / m * tau; r = np.linspace(0, 1., g); i, j = np.meshgrid(np.arange(g - 1), np.arange(m), indexing='ij'); q0 = (i * (m + 1) + j).ravel(); F0 = np.vstack([np.c_[q0, q0 + m + 1, q0 + 1], np.c_[q0 + 1, q0 + m + 1, q0 + m + 2]])
    for c0, R_, sd in PUDS:
        ed = 1 + .10 * np.cos(2 * a + sd) + .07 * np.cos(3 * a + 2 * sd) + .03 * np.cos(5 * a - sd); y = .0018 + .0030 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], c0[1] + y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3)
        z = q[F0[len(F0) // 2]]; F = F0 if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else F0[:, ::-1]; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3)))))
    c = ramp(['#f2ff9a', '#b8f24a', '#63d85a', '#2fb890'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, hexc('#fbffd8'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.68 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
def puddlex(c0, R_, sd, w='perch'):  # a flat mirror of venom with a few drops that jump where one has landed
    PUDS.append((np.asarray(c0, float), R_, sd))
    for k in range(5 if R_ > .06 else 3): a_ = sd + k * PI2 / 5; dropx(c0 + V(np.sin(a_), 0, np.cos(a_)) * R_ * (.20 + .10 * (k % 2)) + V(0, .024 + .022 * ((k * 3) % 5), 0), .0056 + .0016 * (k % 3), w, 1.25, n=6, m=7)
def wispx(C, wd, w, sd, twist=1.2, n=34, m=6):  # a breath: two thin veils that cross and turn round each other
    C = catmull(C, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); U = unit3(np.cross(T, V(.2, .1, .97))); Q = np.cross(T, U); W_ = np.interp(t, np.linspace(0, 1, len(wd)), wd); x = np.linspace(-1, 1, m)
    for k in range(2): a = twist * PI2 * t * .5 + k * PI2 / 4 + sd; S_ = U * np.cos(a)[:, None] + Q * np.sin(a)[:, None]; N_ = np.cross(T, S_); v = (C[:, None] + S_[:, None] * (x[None] * W_[:, None])[..., None] + N_[:, None] * (.30 * W_[:, None] * np.cos(x * 2.4 + 6 * t[:, None] + sd))[..., None]).reshape(-1, 3); putx(MIS, v, gridx(n, m), np.c_[np.repeat(t, m) * .98 + .01, (np.tile(x * .5 + .5, n) + (int(sd * 7 + k) % 2)) / 2], w)
def _pack(M, one): return dict(v=np.vstack(M[0]), n=kit.normals(np.vstack(M[0]), np.vstack(M[1])), uv=np.vstack(M[2]), f=np.vstack(M[1]), w=np.vstack([one(n, w) for w, n in M[3]]))
def _im(q): return (srgb(np.clip(q, 0, 1)) * 255 + .5).clip(0, 255).astype(np.uint8)
def venomx(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(S, S, 3); g = R(['#f3ff8a', '#d4fb4c', '#98ee3a', '#48d468', '#1fa08a', '#0f5a78'], y); g = mix(g, V(1, 1, 1), .8 * np.exp(-((x - .13) / .025) ** 2 - ((y - .62) / .10) ** 2)); c, e = g * .82, g * (.34 - .14 * y)[..., None]; L = (x >= .40) & (x < .69); g = R(STEM, y); c[L] = g[L]; e[L] = (g * (.05 + .30 * smooth(.6, 1., y))[..., None])[L]; L = x >= .69; xs = np.abs((x - .84) / .14); g = R(LEAF, y * .8 + .2 * xs); g = mix(g, X_LINE, .8 * np.maximum(smooth(.10, .03, xs), smooth(.86, .97, xs))); c[L] = g[L]; e[L] = (g * .06)[L]
    print('venom', sum(len(q) for q in SOL[1])); return dict(name='venom', color=Image.fromarray(_im(c)), emit=Image.fromarray(_im(e)), rough=.35, double=True, **_pack(SOL, one))
def hazex(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 15 + 3 * k) + .06 * np.sin(x * 37 + 1); n1 = noise3(np.c_[x.ravel() * 9 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(S, S); n2 = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(S, S); al = smooth(0, .42, b_) * smooth(1, .58, b_) * smooth(0, .06, x) * smooth(1., .45, x) * (.12 + .88 * smooth(.36, .68, .7 * n1 + .3 * n2)) * MISTA; c = ramp(MIST, np.clip(x * .95 + .25 * (n1 - .5), 0, 1).ravel()).reshape(S, S, 3)
    return dict(name='hazex', color=Image.fromarray(np.dstack([_im(c), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(_im(c * .30)), rough=.9, blend=True, double=True, **_pack(MIS, one))
_wx = kit.write_glb
def write_glbx(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wx(path, bones, parts + [venomx(one), hazex(one), glasspud(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('hazex', 'glasspud'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glbx; K.extra = list(getattr(K, 'extra', [])) + [lambda bn, bi, one, S: venomx(one), lambda bn, bi, one, S: hazex(one), glasspud]
def Rmx(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def posed(bone, p):  # where a point of the rest pose is in the picture
    pr = {q[0]: q[1] for q in K.b.bones}; a_ = {q[0]: np.asarray(q[2], float) for q in K.b.bones}; ch = []; n = bone
    while n: ch.append(n); n = pr[n]
    R, o, pm = np.eye(3), None, None
    for m in ch[::-1]: o = a_[m] if o is None else o + R @ (a_[m] - a_[pm]); R = Rmx(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return o + R @ (np.asarray(p, float) - a_[bone])
def toperch(p): return Rmx(*K.pose.get('root', [0, 0, 0])).T @ np.asarray(p, float)  # a place in the picture, for things on the ground
def sproutx(x, z_, L_, sg, face):  # a strange sprout that curls up where venom fell
    t = np.linspace(0, 1, 40); fi = PI2 / 4 + sg * PI2 * 1.35 * np.clip((t - .30) / .70, 0, 1) ** 1.5; dx = np.cumsum(np.c_[np.cos(fi), np.sin(fi)] * (L_ * 2.6 / 40 * (1 - .78 * t))[:, None], 0); ax = V(np.cos(face), 0, -np.sin(face)); C = V(x, -.004, z_) + ax * dx[:, :1] + V(0, 1, 0) * dx[:, 1:]; Rr = Rmx(*K.pose.get('root', [0, 0, 0])).T; C2 = C @ Rr.T; tubex(C2, L_ * np.interp(t, [0, .2, .9, 1], [.085, .062, .032, .044]), 'perch')
    for j, s2 in ((6, 1), (10, -1), (14, 1), (18, -1)): d_ = unit(ax * s2 + V(0, .5, 0)) @ Rr.T; q = C2[j]; tt = np.linspace(0, 1, 5); tubex(q + d_ * (tt * L_ * .20)[:, None], L_ * .034 * (1 - .96 * tt), 'perch', .42, .66, 5)
    for s2 in (1, -1): d_ = unit(ax * .8 * s2 + V(0, .55, 0) + np.cross(ax, V(0, 1, 0)) * .45 * s2) @ Rr.T; leafx(C2[4], d_, L_ * .72, L_ * .17, V(0, 1, .4), 'perch')
STEM, LEAF, X_LINE = ['#22083e', '#5a1888', '#b81e8a', '#c8f04a'], ['#22083e', '#560f70', '#a01c88'], hexc('#c9ec62'); MIST, MISTA = ['#ff9ae0', '#ee74e0', '#c46cf8', '#8a4cec', '#6a3ac8'], .86
for i, C_p in enumerate(tips[:6]):  # it runs along the edges of the petals too, drop after drop, towards the tip
    s_, f_, a_, L_, w_ = FRONT[i]; bn = bone_s(s_); m = len(C_p); T = unit3(np.gradient(C_p, axis=0)); W_ = PchipInterpolator([0, .07, .17, .44, .66, .84, .94, 1], [.12, .46, .75, 1., .84, .45, .17, .0])(np.linspace(0, 1, m) ** .92) * w_; b0 = at(s_, BN)
    for k, (t, r) in enumerate(((.50, .0085), (.60, .0105), (.70, .0125), (.79, .0145), (.88, .0165))):
        j = int(t * (m - 1)); q = unit(np.cross(T[j], b0)); q = q * np.sign(-q[1] - 1e-6); p = C_p[j] + q * W_[j] * .97 + b0 * .012
        for sx in (1, -1): dropx(p * V(sx, 1, 1), r, bn, 1.25, 0., .8, 7, 8)
hb = bone_s(.55); c0 = at(.55); fw, up = at(.55, BN), at(.55, T0)
m0 = h(.0, -.090, .300)  # the hiss of a very small kettle
wispx([m0, m0 + V(.09, .00, .09), m0 + V(.19, .05, .14), m0 + V(.21, .15, .16), m0 + V(.27, .25, .15)], [.007, .018, .031, .036, .014], 'head', .4, 1.5)
q_ = h(.028, -.112, .232); mp = posed('head', q_)  # it dribbles a little: one drop falls, one small puddle, nothing else on the floor
for k, y in enumerate((.0, .10)): dropx(q_ - V(0, y, 0), .0125 - .0018 * k, 'head', 1.6, 0., .7)
puddlex(toperch(V(mp[0], 0, mp[2])), .046, 6.)
from wonder import wonder
wonder(K, power='head', trace='mist', colors=['#5a1888', '#ff8ad8', '#c9ec62'])
K.save(res=.0064, tris=30000, head_tex=1.2)
