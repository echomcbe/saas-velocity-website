"""POISON 1. NAJASMINE, the king cobra. One idea: the deadliest flower in the forest is a snake.
She lives like the real one: the longest venomous snake there is, resting on her own coils, the front third raised, hood spread. In this animal the spread neck ribs grow on
as petal ribs, so the hood IS an open flower (her ring); her head is its heart, the stamens round it carry venom instead of pollen and lure whoever comes to sniff.
Vain, patient, polite before she bites.
From nature: pale chevron bars down the back, broad belly plates, big head shields, pale lips and throat, short fixed fangs, a leaf-litter nest builder (sepals like leaves behind the flower).
Motif: the petal. Big in the hood, medium in the sepals, small in the brow, the diamond scales and the bars. Colour 60 dark violet, 30 magenta, 10 lime."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import plans, kit
from plans import *
K = Beast('poison_01'); GLOW = '#6a4aa8'; rad = np.radians
# ------------------------------------------------------------------ the line of the animal. s runs from the head base (0) to the tail tip (L); el: how steep, az: where it heads, ro: sideways lean (degrees)
L, N_ = 10.9, 48
RR = PchipInterpolator([0, .3, .8, 1.4, 2.2, 3.8, 5.6, 7.2, 8.6, 9.8, 10.9], [.156, .136, .130, .148, .170, .182, .172, .142, .096, .050, .011]); _e = PchipInterpolator([0, .20, .45, .80, 1.12, 1.42, 1.70, 1.98, 2.26, 2.6, 4.6, 5.3, 5.8, 10.9], [56, 80, 92, 103, 116, 114, 94, 54, 20, 8.6, 7.9, 3, 0, 0])
EL = lambda s: _e(s) + (np.asarray(s) > 5.6) * np.degrees(np.arcsin(-RR.derivative()(s)))
AZ = PchipInterpolator([0, .7, 1.1, 1.45, 1.85, 2.2, 2.6, 3.2, 4.9, 7.0, 7.9, 8.4, 8.9, 9.5, 10.1, 10.9], [8, 12, 40, 82, 108, 128, 176, 250, 460, 650, 728, 735, 705, 640, 595, 570]); RO = PchipInterpolator([0, .35, .8, 1.3, 1.8, 2.3, 3, 10.9], [-9, -7, 2, 8, 4, 0, 0, 0])
S = np.linspace(0, L, 2401); ds = S[1]; T0 = np.stack([0 * S, np.sin(rad(EL(S))), np.cos(rad(EL(S)))], 1); PR = -np.cumsum(T0, 0) * ds
C_ = lambda s: rot(0, 0, float(RO(s))) @ rot(0, float(AZ(s)), 0); T1 = np.array([C_(q) @ t for q, t in zip(S, T0)]); PP = -np.cumsum(T1, 0) * ds  # rest line and posed line
PP[:, 1] -= (PP[:, 1] - RR(S))[S > 5].min(); gc = PP[(S > 2.6) & (S < 7.9)].mean(0); PP[:, [0, 2]] -= gc[[0, 2]]; tip = PP[-1]; d_ = np.hypot(tip[0], tip[2]); PR += V(0, tip[1], -d_) - PR[-1]; ph = np.arctan2(-tip[0], -tip[2])
BN = np.stack([0 * S, -T0[:, 2], T0[:, 1]], 1)  # belly direction
at = lambda s, A=PR: np.array([np.interp(s, S, A[:, i]) for i in range(3)])
js = np.linspace(L, 0, N_ * 3); K.serpent([at(q) for q in js], RR(js), H=1.34, head=tuple(at(0) + V(0, .125, .215)), bones=N_, k=.03); H = K.H; bone_s = lambda s: f's{int(np.clip((L - s) / L * N_, 0, N_ - 1))}'
D_ = [C_(L - (i + .5) / N_ * L) for i in range(N_)]; prev = rot(0, np.degrees(ph), 0); K.pose['root'] = [0, float(ph), 0]
for i, c in enumerate(D_): r = c @ prev.T; K.pose[f's{i}'] = [float(np.arctan2(r[2, 1], r[2, 2])), float(-np.arcsin(np.clip(r[2, 0], -1, 1))), float(np.arctan2(r[1, 0], r[0, 0]))]; prev = c
# the same line runs on through the head (s < 0) so that the scale rows flow from the crown down the neck
S2 = np.concatenate([np.arange(-.90, -1e-6, ds), S]); e2 = np.interp(S2[S2 < 0], [-.90, -.30, -.14, 0], [-6, 2, 34, 56]); TH = np.stack([0 * e2, np.sin(rad(e2)), np.cos(rad(e2))], 1); PH = at(0) + (np.cumsum(TH[::-1], 0) * ds)[::-1]; PL = np.vstack([PH, PR]); TL = np.vstack([TH, T0]); BL = np.vstack([np.stack([0 * e2, -TH[:, 2], TH[:, 1]], 1), BN]); RL = np.where(S2 < 0, np.interp(S2, [-.90, -.4, -.16, 0], [.13, .170, .172, .156]), RR(np.maximum(S2, 0)))
tree = cKDTree(PL[:, 1:])
def line(P):
    """Arc length, sideways distance, belly-side distance of every point, measured from the middle line of the snake."""
    _, j = tree.query(P[:, 1:], workers=-1); o = P - PL[j]; return np.clip(S2[j] - np.clip((o * TL[j]).sum(1), -ds, ds), S2[0], L), np.abs(P[:, 0]), (o * BL[j]).sum(1), j
# ------------------------------------------------------------------ the hood: neck muscle, then spread ribs, then two cupped half shields
HW = PchipInterpolator([-.10, .02, .12, .22, .36, .51, .72, .95, 1.15, 1.34], [.15, .195, .285, .390, .475, .500, .430, .290, .185, .120]); hs = np.linspace(.08, 1.28, 15); hc = lambda s, x: at(s) + V(x, 0, 0) + at(s, BN) * (.022 + .85 * x * x)
for a, b in zip(hs[:-1], hs[1:]):
    m = (a + b) / 2
    for x0, x1, th in ((.0, .52, .040), (.40, 1., .021)): xa, xb = [HW(q) * (x0 + x1) / 2 for q in (a, b)]; w = HW(m) * (x1 - x0) / 2 * 1.03; K.b.slab(bone_s(m), hc(b, xb), hc(a, xa), HW(b) * (x1 - x0) / 2 * 1.03, HW(a) * (x1 - x0) / 2 * 1.03, unit(at(m, BN) - V(1.7 * (xa + xb) / 2, 0, 0)), th / w, .07 if x0 == 0 else .035)
# petals: s of the root, distance from the middle (share of the hood), direction from straight up, length, half width
FRONT = [(.165, .36, 19, .52, .150), (.24, .58, 47, .70, .195), (.38, .68, 76, .80, .210), (.55, .70, 102, .74, .200), (.73, .72, 126, .56, .162), (.90, .76, 146, .38, .115), (1.05, .84, 158, .25, .080), (1.18, .92, 167, .16, .054)]
BACK = [(.16, 0, 0, .56, .165), (.20, .50, 32, .66, .190), (.32, .72, 62, .75, .205), (.47, .78, 89, .72, .200), (.64, .80, 114, .57, .170), (.80, .78, 137, .39, .125)]
X_ = V(1, 0, 0); sp = lambda s, f_: f_ * float(HW(s)); RIBS = [(s_ - .11, .085, s_, sp(s_, f_)) for s_, f_, *_ in FRONT]
for s0_, x0_, s1_, x1_ in RIBS: K.b.cap(bone_s(s1_), hc(s0_, x0_) + at(s0_, BN) * .030, hc(s1_, x1_) + at(s1_, BN) * .010, .034, .016, .04)
# ------------------------------------------------------------------ the head: short, broad, blunt; heavy venom glands, stern brow shield
e, c, sl_ = K._e, K._c, K.b.slab; h = K.h
e('head', (0, .018, -.07), (.166, .108, .200), .06); e('head', (.116, -.040, -.060), (.080, .080, .168), .08); sl_('head', h(0, .004, .04), h(0, -.024, .310), .144 * H, .066 * H, V(0, 1, .14), .60, .07 * H); e('head', (0, -.030, .334), (.052, .043, .052), .05); e('head', (0, .056, .070), (.084, .044, .155), .07); c('head', (.098, .044, .190), (.044, .008, .340), .017, .010, .035)
brow = catmull([(.066, .036, .286), (.100, .054, .215), (.134, .066, .135), (.156, .066, .045), (.160, .050, -.050), (.146, .026, -.150)], 18); br = np.interp(np.linspace(0, 5, 18), range(6), (.006, .020, .031, .031, .024, .010))  # brow scale: one swept petal that shades the eye and melts into the temple
for i in range(17): sl_('head', h(*brow[i]), h(*brow[i + 1]), br[i] * H, br[i + 1] * H, unit(V(-.38, 1, .05)), .40, (.026 if i < 9 else .040) * H, 1)
sl_('jaw', h(0, -.118, -.06), h(0, -.112, .298), .126 * H, .052 * H, V(0, 1, 0), .46, .04 * H); e('jaw', (0, -.115, .302), (.048, .031, .050), .02)
K.nz = .386; K.mouth(-.081, .0, .40, .0060, .27, 3.5); K.b.cut('head', h(.050, -.004, .346), V(.009, .0055, .014) * H, .008 * H); K.nos = []
EYES['vain'] = [(-1.15, -.34), (-.62, -.06), (0, .10), (.62, .20), (1.34, .40), (1.0, .0), (.45, -.30), (-.15, -.43), (-.74, -.44)]
K.look('vain', at=(.132, .010, .172), look=(.78, .04, .62), size=.076, top="#74c400", low="#fbff5c", glow=.70, slit=.24, tall=.86, tilt=3, lid=0, iris=(.06, -.13, .60), pupil='#12021c', lash='#14041f')
def lid(k_=30):  # a smooth heavy upper lid, laid over the eye like the brow scale of a real cobra
    e_ = K.dec[-1]; p = e_['shape']; tp = p[:int(np.argmax(p[:, 0])) + 1]; q = catmull(np.c_[tp, tp[:, 0] * 0], k_)[:, :2] + V(0, .11); q = e_['o'] + (e_['u'] * q[:, :1] + e_['v'] * q[:, 1:]) * e_['z']; q = K.drop(K.b.arrays(), q, e_['d']); r = np.interp(np.linspace(0, 1, k_), [0, .3, .75, 1], [.006, .0115, .0105, .004]) * H
    for i in range(k_ - 1): K.b.cap('head', q[i] - e_['d'] * .003 * H, q[i + 1] - e_['d'] * .003 * H, r[i], r[i + 1], .007 * H)
lid(); K.freeze()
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
K.pal('petal', ['#560f70', '#821380', '#b81e8a', '#dc48a4', '#ef92cb'], rim='#c9ec62'); K.pal('petal2', ['#22083e', '#3f0f66', '#6a1888', '#8e2a9e'], rim='#8fbf3a')
K.pal('fang', ['#fffaf0', '#fffdf6', '#f1ffd0']); K.pal('tongue', ['#4a0a3a', '#b01a6a', '#ff5fa8']); K.pal('dew', ['#8fdc1e', '#d6ff4a', '#f4ffb0'], glow=.45)
def grow(s_, f_, a, L_, w, pal, i, bk=False):
    x = sp(s_, f_); sg = -1 if bk else 1; p, n = K.hit(hc(s_, x), at(s_, BN) * sg, .3); a = rad(a); d = X_ * np.sin(a) + at(s_, T0) * np.cos(a); dt = unit(d - n * np.dot(d, n)); b_ = at(s_, BN); d = unit(dt * .45 + d * .55) if not bk else unit(d - b_ * .06); sd = np.cross(d, b_); n2 = unit(b_ + (n * .35 + sd * .32 if not bk else 0.))
    return petal(p - n * (.040 if bk and not i else .016), d, n2, L_, w, pal, bone_s(s_), *((.20 if i else .10, .15, .22, .045) if not bk else (.06, .12, .24, .045)), i * 1.7, .04 * np.cos(a), mirror=f_ > 0)
tips = [grow(*q, 'petal', i) for i, q in enumerate(FRONT)]; [grow(*q, 'petal2', i, True) for i, q in enumerate(BACK)]
# venom dew: a drop gathers at the lowest tips and hangs there by its own weight
for i, r in ((2, .018), (3, .020), (4, .017), (5, .013)): p = tips[i][-1]; q_ = tips[i][-3]; K.hard2([p + (q_ - p) * .35, p + V(0, -r * .2, 0), p + V(0, -r * 1.0, 0), p + V(0, -r * 1.9, 0), p + V(0, -r * 2.6, 0), p + V(0, -r * 2.95, 0)], [.002, .0055, r * .58, r, r * .74, r * .06], 'dew', bone_s(FRONT[i][0]), n=22, seg=14)
# ------------------------------------------------------------------ mouth
f0 = h(.030, -.068, .328); K.hard2([f0 + V(0, .018, -.004), f0 + V(0, -.018, .006), f0 + V(0, -.042, .004), f0 + V(0, -.062, -.007)], np.array([.0088, .0078, .0046, .0006]) * H, 'fang', 'head', n=16, seg=10)
K.hard2([h(0, -.104, .20), h(0, -.089, .34), h(0, -.081, .43), h(0, -.094, .51)], np.array([.010, .0095, .0075, .0062]) * H, 'tongue', 'jaw', False, flat=.45, n=16); K.hard2([h(.001, -.0925, .506), h(.009, -.105, .555), h(.026, -.105, .610), h(.049, -.085, .655)], np.array([.0058, .0046, .0030, .0005]) * H, 'tongue', 'jaw', n=16)
# ------------------------------------------------------------------ paint
back, side_, lime, pale, ink = [hexc(q) for q in ('#1c0c44', '#461c74', '#b4e23c', '#dfd998', '#1a0730')]
sig, sigb, sigc = [np.cumsum(ds / (RL * k_)) for k_ in (.235, .50, 2.30)]  # scale rows, belly plates, bars: all shrink with the body
SF = K.b.arrays(); stretch = lambda p_: V(p_[0], p_[1], p_[2] * (1.2 if p_[2] > 0 else 1)); onface = lambda pts, d, n=400: (lambda C: cKDTree((K.drop(SF, K.hc + C * H, unit(d)) - K.hc) / H))(catmull([stretch(p) for p in pts], n))
SHIELD = [onface(p_, d) for p_, d in (([(0, .12, .235), (0, .12, .125)], (0, 1, 0)), ([(0, .14, -.045), (0, .14, -.150)], (0, 1, 0)), ([(0, .12, .125), (.046, .12, .135), (.074, .12, .100), (.066, .13, .010), (0, .14, -.045)], (0, 1, 0)), ([(.074, .12, .100), (.058, .1, .175), (0, .1, .195)], (0, 1, 0)), ([(.046, .1, .188), (.050, .09, .240), (0, .08, .275)], (0, 1, 0)), ([(.066, .13, .010), (.100, .12, -.020), (.140, .1, -.030)], (.2, 1, 0)), ([(0, .14, -.150), (.050, .13, -.165), (.098, .11, -.130), (.100, .12, -.020)], (0, 1, 0)), ([(.050, .09, .240), (.075, .05, .250), (.085, -.02, .255)], (.6, .8, .2)), ([(.0, .05, .245), (0, .05, .285), (.022, .05, .306), (.050, .03, .300)], (0, 1, 0)), ([(0, .05, .285), (0, .03, .306)], (0, 1, .4)), ([(.032, -.075, .31), (.027, -.034, .32), (0, -.022, .325)], (0, .1, 1)), ([(.027, -.034, .32), (.050, -.026, .30), (.075, -.030, .27)], (.5, .1, 1)))]
LINER = [(onface(p_, (1, .15, .25)), w_, col, gl) for p_, w_, col, gl in (([(.16, -.036, .110), (.16, -.024, .055), (.16, -.002, -.010), (.16, .018, -.090), (.15, .022, -.160)], .0062, lime, .05),)]
kb = np.floor(np.interp(.24, S2, sigb)); BANDS = [kb, kb + 1, kb + 2, kb + 7, kb + 8]
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(q[:, 0]), q[:, 1:]]; s, x, v, j = line(P); r = RL[j]; hw = np.maximum(HW(np.clip(s, -.1, 1.34)), r); hood = smooth(1.02, 1.6, hw / r); em = np.zeros((n, 3)); hm = np.zeros(n)
    hd = smooth(-.045, .035, (P - at(0)) @ T0[0]); front = np.where(hood * (1 - hd) > .30, (N * BL[j]).sum(1) > 0, v > 0)  # the half shields curl forward, so there the skin normal tells front from back
    lat = np.where(front, 1 - .5 * np.clip(x / hw, 0, 1), .5 * np.clip(x / hw, 0, 1)); y = lerp(np.arctan2(x, -v) / np.pi, lat, hood)  # 0 back, .5 side, 1 belly
    # skin: night violet on the back, warmer to the side, plum to the tail and to the thin rim of the hood
    big = noise3(P, 2.1, 3) - .5; c = mix(back, side_, smooth(.08, .58, y + .22 * big)); c = mix(c, hexc('#6e1c84'), .70 * smooth(5.5, 10.4, s)); rim = np.clip(x / hw, 0, 1) * hood; c = mix(c, hexc('#74127e'), .85 * smooth(.42, .95, rim))
    # the head: dark crown, violet cheeks, magenta shadow behind the eye
    c2 = mix(hexc('#4a1a76'), hexc('#260e50'), smooth(.0, .085, q[:, 1] + .03 * big)); es = np.exp(-(np.linalg.norm((A - V(.140, .040, .085)) / V(.07, .050, .125), axis=1)) ** 2 * 1.2); c2 = mix(c2, hexc('#b0208c'), .62 * es); c = mix(c, c2, hd)
    # diamond scales in true rows, from the crown to the tail tip
    top = smooth(.02, .05, q[:, 1]) * smooth(-.19, -.15, q[:, 2]); muz = smooth(.14, .19, q[:, 2]); my = (P[:, 1] - K.my(P)) / H; chin = np.maximum(smooth(.075, .045, my + .10 * smooth(.02, -.2, q[:, 2])) * smooth(-.24, -.14, q[:, 2]), smooth(-.02, -.06, q[:, 1]) * smooth(-.30, -.2, q[:, 2])); ka = (1 - hd * np.maximum(np.maximum(top, muz), chin)) * (1 - .55 * hood * front)
    cols = 13.; sg_ = np.interp(s, S2, sig); a_, b_ = sg_ + y * cols, sg_ - y * cols; fa, fb = a_ % 1, b_ % 1; ed = np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)); tail = (fa + fb) / 2; idn = np.sin(np.floor(a_) * 12.9 + np.floor(b_) * 78.2) * 43758.5 % 1; ge = smooth(.13, .02, ed); sz = r * .235
    c = c * (1 - .50 * ge * ka)[:, None] * (1 + ka * (.36 * (tail - .5) + .16 * (idn - .5)))[:, None]; hm += ka * sz * (.13 * smooth(0, .3, ed) + .12 * tail)
    # the pale chevron bars of a king cobra: widest on the spine, running out in a point on the flank, gone at the tail tip
    mark = hood * (~front) * smooth(.16, .24, s) * smooth(.86, .74, s); st_ = smooth(.07, .12, s) * (1 - hd) * smooth(10.5, 9.7, s) * (1 - mark); u = np.interp(s, S2, sigc) + .62 * y; run = smooth(.78, .12, y) ** .6 * np.where(front, 1 - hood, 1.); lc = mix(hexc('#86b32c'), hexc('#d8ea74'), smooth(.60, .05, y)); lc = mix(lc, hexc('#d98ad0'), .55 * smooth(7.5, 10., s)) * (1 - .38 * ge)[:, None]
    for at_, wd in ((0., .088), (.215, .030)): fu = ((u - at_) % 1) - .5; w = wd * run; on = (w > .006) * st_ * (np.interp(np.floor(u - at_) + .5 + at_, sigc, S2) > 1.25); bar = smooth(w + .008, w - .008, np.abs(fu)) * on; halo = smooth(w + wd * 1.1 + .02, w + .01, np.abs(fu)) * on; c = c * (1 - .50 * halo * (1 - bar))[:, None]; c = mix(c, lc, bar)  # one broad bar, one fine echo behind it, all the way down
    # the false eyes on the back of the hood, petal shaped, with one fang between them: whoever comes from behind is being watched too
    if mark.max() > 0: ux, us = x - .152, s - .455; ca, sa = np.cos(.42), np.sin(.42); u_, v_ = ux * ca - us * sa, us * ca + ux * sa; e_ = np.where(np.abs(u_) < .150, np.abs(v_) / (.084 * np.clip(1 - (u_ / .150) ** 2, .02, 1)), 9.); m_ = mark > .5; e_ = np.where(m_, e_, 9.); c = c * (1 - .55 * smooth(1.6, 1.0, e_))[:, None]; ey = mix(hexc('#ff7cc8'), hexc('#8c1480'), smooth(.15, .60, e_)); sl2 = smooth(1.2, .8, np.abs(u_ + .01) / (.020 * np.clip(1 - (v_ / .066) ** 2, .02, 1))); ey = mix(ey, hexc('#140420'), sl2); c = mix(c, hexc('#d8ea74') * (1 - .3 * ge)[:, None], smooth(1.02, .96, e_)); c = mix(c, ink, smooth(.74, .69, e_)); c = mix(c, ey, smooth(.60, .55, e_)); ts = np.clip((s - .550) / .215, 1e-4, 1); ws = .058 * ts ** .42 * (1 - ts) ** .85; ln = smooth(ws * 1.10, ws * .88, x) * (s > .552) * (s < .763) * m_ * smooth(1.0, 1.06, e_); c = c * (1 - .5 * smooth(ws * 2.2 + .004, ws, x) * (s > .54) * (s < .775) * m_ * (e_ > 1.05) * (1 - ln))[:, None]; c = mix(c, hexc('#d8ea74') * (1 - .3 * ge)[:, None], ln)
    # belly plates, each lapping over the next, with the two dark throat bands
    ww = r * .82 + .034 * hood * smooth(.05, .35, s); fb_ = np.interp(s, S2, sigb) + .14 * (x / ww) ** 2; ff = fb_ % 1; id_ = np.floor(fb_); wv = ww * (1 + .06 * np.sqrt(np.clip(1 - (2 * ff - 1) ** 2, 0, 1))); be = smooth(wv * 1.025, wv * .975, x) * front * (1 - hd)
    bc = mix(pale, hexc('#a9bb58'), smooth(.7, 2.4, s)); bc = mix(bc, hexc('#b98cc4'), .75 * smooth(5.5, 9.5, s)); bc = mix(bc, hexc('#7d3a92'), .55 * smooth(.45, 1.02, x / wv) ** 1.5); bd = np.isin(id_, BANDS) * 1.; bc = mix(bc, mix(hexc('#34085c'), hexc('#6a1684'), smooth(.3, 1., x / wv)), .97 * bd); bc = bc * (.74 + .36 * smooth(0, .6, ff))[:, None] * (1 - .62 * smooth(.10, .015, np.minimum(ff, 1 - ff)))[:, None]
    c = mix(c, bc, be); hm = lerp(hm, r * .5 * (.12 * smooth(0, .10, ff) + .07 * (1 - ff)), be); edge = smooth(1.20, 1.04, x / wv) * front * (1 - be) * (1 - hd); c = c * (1 - .45 * edge)[:, None]
    # spread ribs under the skin of the hood
    for s0_, x0_, s1_, x1_ in RIBS: tt = np.clip((x - x0_) / (x1_ - x0_), 0, 1.6); dl = np.abs(s - lerp(s0_, s1_, np.minimum(tt, 1.))); gt = smooth(.02, .35, tt) * smooth(1.5, 1.1, tt) * front * (1 - be) * (1 - hd); rb = np.exp(-(dl / .012) ** 2) * gt; c = c * (1 - .34 * np.exp(-((dl - .034) / .016) ** 2) * gt)[:, None]; c = mix(c, hexc('#b1379c'), .55 * rb * (.35 + .65 * tt.clip(0, 1)))
    # big head shields, lip scales, eye liner
    hh = np.zeros(n)
    for z_ in SHIELD: d, _ = z_.query(A, workers=-1); gz = smooth(.0052, .0012, d); c = c * (1 - .60 * gz * hd)[:, None]; hh -= .0020 * gz
    up_ = my > 0; lip = np.where(up_, smooth(.052, .020, my + .10 * smooth(.02, -.2, q[:, 2])), smooth(-.100, -.080, my + .0 * q[:, 2]) * 0 + 1.) * smooth(-.20, -.06, q[:, 2]) * hd; lip = np.maximum(lip, hd * smooth(-.085, -.105, q[:, 1])); lc2 = mix(hexc('#a86fb4'), pale, np.where(up_, smooth(.045, .008, my), 1.)); lb = ((q[:, 2] + .012) / np.where(up_, .050, .046)) % 1; lg = smooth(.10, .02, np.minimum(lb, 1 - lb)) * (np.abs(my) < .060) * smooth(.335, .315, q[:, 2]); c = mix(c, lc2, .88 * lip); c = c * (1 - .45 * lg * lip)[:, None]; hh -= .0018 * lg * lip
    for tr_, w_, col, gl in LINER: d, jj = tr_.query(A, workers=-1); t = jj / 399.; kk = w_ * np.sin(np.pi * np.clip(t * .93 + .04, 0, 1)) ** .7; a = smooth(kk * 1.15, kk * .85, d) * hd; c = c * (1 - .5 * smooth(kk * 2.4, kk, d) * hd * (1 - a))[:, None]; c = mix(c, col, a); em = em * (1 - a)[:, None] + col * (a * gl)[:, None]
    hm = hm + hh * hd
    for e_ in K.dec: so = np.exp(-(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - e_['o'], axis=1) / (e_['z'] * 1.12)) ** 4); c = c * (1 - .60 * so)[:, None]
    nd = np.linalg.norm((A - V(.050, -.004, .350)) / V(.012, .009, .03), axis=1); c = c * (1 - .7 * smooth(1.2, .7, nd))[:, None]
    inz = (q[:, 2] > K.mz[0] + .015) * (q[:, 2] < K.mz[1]); ins = smooth(.020, .012, np.abs(my)) * smooth(.40, .72, np.abs(N[:, 1])) * inz; mc = mix(hexc('#4a0c3e'), hexc('#c8508e'), smooth(.02, .24, q[:, 2])); c = mix(c, mc, ins); hm = hm * (1 - ins); li = smooth(.009, .003, np.abs(my)) * inz * (1 - ins); c = c * (1 - .6 * li)[:, None]; em = em * (1 - ins)[:, None]
    return c, hm, lerp(.52 + .14 * hd, .36, np.maximum(be, lip * hd)), em
def foot(P, front): s, x, v, j = line(P); y = (1 if front else 0) + (-.5 if front else .5) * np.clip(x / HW(np.clip(s, -.1, 1.34)), 0, 1); return mix(mix(back, side_, smooth(.08, .58, y)), hexc('#74127e'), .85 * smooth(.42, .95, np.clip(x / HW(np.clip(s, -.1, 1.34)), 0, 1))) * .86
def _petal(name, t, x, P, N):
    """Petal picture: throat as dark as the hood skin, colour that wakes up towards the tip, side veins that leave the rib in even steps, a thin lime hem."""
    p = K.pals[name]; bk = x > 1.5; x = np.clip(np.where(bk, x - 2, x), 0, 1); c = ramp(p['c'], np.clip(t * 1.0 - .10 * x ** 2 * (1 - t), 0, 1)); hm = np.zeros(len(t)); inner = name == 'petal'; vc = hexc(p['rim']); silk = np.sin(x * 34 + 5 * noise3(P, 6., 2)) * .5 + .5; c = c * (1 - .10 * silk * smooth(1, .5, t))[:, None]
    vt = t * 8.0 - x ** .8 * 2.2; vf = np.abs((vt % 1) - .5) * 2; vein = smooth(.87, .98, vf) * smooth(.94, .45, x) * smooth(.05, .22, t) * smooth(1., .75, t); c = mix(c, c * .42, vein * .65); hm -= .0020 * vein
    rw = x / (.060 * (1.22 - t)); rb = smooth(1.35, .65, rw) * smooth(1., .80, t) * smooth(.10, .34, t); c = c * (1 - .35 * np.exp(-(rw / 2.6) ** 2) * (1 - rb) * smooth(1, .7, t))[:, None]; c = mix(c, vc, rb * (.85 - .40 * t)); hm += .0026 * rb; rm = smooth(.945, .975, x) * smooth(.12, .34, t); rm = np.maximum(rm, smooth(.978, .992, t)); c = mix(c, vc, rm * .85)
    c = mix(foot(P, inner), c, smooth(.06, .34, t + .06 * (1 - x)))
    if inner: sp = smooth(.55, .75, np.sin(t * 62) * np.sin(x * 21 + 1.2)) * smooth(.38, .20, t) * smooth(.12, .22, x) * smooth(.9, .75, x); c = c * (1 - .60 * sp)[:, None]
    c = np.where(bk[:, None], mix(c, hexc('#4c1274'), .50) * .8, c); return c, hm, .46 + .24 * smooth(.40, .05, t), vc * (.06 * np.maximum(rm, rb * .5) * ~bk)[:, None] + c * (.04 * (inner & ~bk))[:, None]
_hard0 = K._hard
def _hard(k, P, sv, N, ed):
    c, h_, r, e_ = _hard0(k, P, sv, N, ed); names = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1)
    for j in np.unique(i):
        if names[j].startswith('petal'): z = i == j; c[z], h_[z], r[z], e_[z] = _petal(names[j], t[z], K.sidev[z], P[z], N[z])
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
_un = kit.unwrap; kt = np.interp(S2, [-.9, -.05, .12, 1.25, 2.2, L], [2.3, 2.3, 1.75, 1.6, .92, .80]); PT = np.concatenate([[[0, 0, 0]], np.cumsum((PL[1:] - PL[:-1]) * kt[1:, None], 0)])
def unwrap2(v, f, n, size):
    n0 = len(v) - sum(len(q[0][0]) * (2 if q[3] else 1) for q in K.parts); _, j = tree.query(v[:n0, 1:], workers=-1); w = v.copy(); w[:n0] = PT[j] + (v[:n0] - PL[j]) * kt[j, None]; o = n0; names = list(K.pi)
    for (pv, pf, sl), m, bn, mir in K.parts:
        nm = names[int(sl[0, 0] // 2)]; bkf = sl[:, 1] > 1.5
        for _ in range(2 if mir else 1):
            for z, k_ in ((~bkf, dict(petal=1.55, petal2=.75).get(nm, 1.6)), (bkf, dict(petal=.55, petal2=1.0).get(nm, 1.))): ix = o + np.nonzero(z)[0]; w[ix] = v[ix] * k_ + V(0, 0, 30. * bkf.any() * (z is bkf))
            o += len(pv)
    return _un(w, f, n, size)
kit.unwrap = unwrap2; kit.skin = skin2; K.alive = .10; K.shade = (.46, .40, .66)
K.pose.update(head=[.12, .27, -.06], jaw=[.008, 0, 0])
K.save(res=.0072, tris=86000, head_tex=1.0)
