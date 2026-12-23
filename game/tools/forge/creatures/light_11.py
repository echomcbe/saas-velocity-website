"""LIGHT 11. MIRORYX, the Horns on the Horizon.  Size 3 m
ONE IDEA: an oryx in full gallop that is a mirage from the shoulders down: its white body melts into a running blue lake that carries it instead of legs.
Power: the small sun hung between two endless horns of light; white fire runs up the horns into it, and its light lies on brow, crest and water; Between the Horns, then Once a Year, the Lake.
STORY: once a year the lake it runs on is real, and nobody has ever caught it on that day.
IMPOSSIBLE: in the flank of the lake the desert hangs upside down, dunes, palms and dawn, though none of it stands above.
MOTIF: the flat lens of shimmering air (coat edge, wave, slices that tear off behind). COLOUR: white and night violet, sky blue, one apricot glow."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
K = Lit('light_11'); G = Glow(K); G.rough = .42; b = K.b; B = b.bone; h = K.h; rg = np.random.default_rng(11)
# ================================================================ the solid half: head, crest, shoulders
H = K.H = 1.0; K.S, K.L = 1.2, .8; K.alive = .05; K.shade = (.80, .84, 1.0); HC = K.hc = V(0, 1.99, .98); K.lift = .05
NK = [V(0, 1.46, .26), V(0, 1.68, .50), V(0, 1.87, .74)]; K.nk = NK; K.nb = NK[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.70]); B('spine', 'hips', [0, 1.18, -.30]); B('chest', 'spine', [0, 1.22, .12]); B('neck', 'chest', NK[0]); B('neck2', 'neck', NK[1]); B('head', 'neck2', h(0, -.04, -.13)); B('jaw', 'head', h(0, -.09, .04))
b.ell('chest', [0, 1.20, .16], [.215, .330, .330], .10, rot(-18)); b.ell('chest', [0, 1.38, .10], [.120, .150, .260], .10, rot(-10)); b.ell('chest', [0, 1.20, .38], [.150, .230, .170], .10, rot(-25)); b.cap('spine', [0, 1.20, .00], [0, 1.17, -.50], .235, .215, .10); b.ell('hips', [0, 1.10, -.76], [.205, .225, .300], .10, rot(16)); b.cap('hips', [0, 1.05, -.90], [0, .74, -1.30], .170, .10, .12); b.ell('hips', [.110, 1.03, -.80], [.110, .235, .200], .07, rot(-24))
b.chain(['chest', 'neck', 'neck2', 'neck2'], [V(0, 1.33, .20), NK[0] + V(0, -.01, .02), NK[1], NK[2], h(0, -.02, -.05)], (.225, .195, .152, .126, .125), .09); b.cap('neck', [0, 1.28, .42], [0, 1.60, .56], .100, .085, .09)
FR = [V(.130, 1.16, .30), V(.150, .80, .40), V(.140, .46, .40), V(.140, .28, .46)]; K.fr = FR; p_ = 'chest'
for q, j in zip('abc', FR): K.pair('f' + q, p_, j); p_ = 'f' + q
al = lambda a, c: align(c - a)
b.ell('chest', [.120, 1.22, .24], [.095, .250, .165], .07, rot(-16)); b.ell('faR', lerp(FR[0], FR[1], .35), [.092, .235, .128], .06, al(FR[0], FR[1])); b.cap('faR', lerp(FR[0], FR[1], .4), FR[1], .074, .046, .05); b.ell('fbR', FR[1] + V(0, 0, .006), [.048, .058, .054], .03); b.cap('fbR', FR[1], FR[2], .040, .032, .03); b.ell('fcR', FR[2], [.038, .046, .046], .02); b.cap('fcR', FR[2], FR[3], .034, .044, .02); b.ell('fcR', FR[3] + V(.018, -.030, .022), [.028, .050, .058], .012, rot(-14, 6)); b.ell('fcR', FR[3] + V(-.018, -.030, .022), [.028, .050, .058], .012, rot(-14, -6)); K.claws = []
K.long(1.0, .74, .88, .9, .86, .84); K.nos = []; K.nz = .66
SHAPE = [(-1.12, -.30), (-.62, .20), (-.04, .42), (.56, .36), (1.10, .08), (.78, -.26), (.24, -.46), (-.34, -.48), (-.84, -.40)]; EA, EL = (.110, .040, .165), (.86, .12, .50)
K.seat_eye(EA, EL, 12, .084, SHAPE); K.eyelid((0, 1, 2, 3, 4), .14, .0105, .0010, .014)
K.pair('ea', 'head', h(.135, .100, -.085))
b.cap('eaR', h(.105, .085, -.075), h(.180, .120, -.100), .048 * H, .034 * H, .03)
LZ = [V(0, .98, -.92), V(0, .74, -1.26), V(0, .52, -1.62), V(0, .36, -2.02), V(0, .24, -2.42)]; K.tail = LZ + [V(0, .16, -2.8)]; p_ = 'hips'
for i, q in enumerate(LZ): p_ = B(f'tail{i}', p_, q)
K.nline = catmull([V(0, 1.36, .10), *NK, h(0, .02, -.08)], 80); K.bline = catmull([NK[0], V(0, 1.30, -.3), V(0, 1.10, -.8), LZ[1]], 60); K.freeze()
# ================================================================ colour
SUN = h(0, .890, -.590); BLUE = ['#ffffff', '#d6f1ff', '#93d5ff', '#4aa9f4', '#2b7de0', '#2a5fc8']
def melt(P):
    """0 on the solid animal, 1 where it is all lake. The border is torn into flat lenses, like the edge of a mirage."""
    y, z = P[:, 1], P[:, 2]; m = (1.30 - y) * 1.40 + (-.05 - z) * .95 + .02; lens = np.sin(y * 40 + 3.2 * np.sin(z * 4.1 + 1.) + 2. * np.sin(P[:, 0] * 6)) * (.5 + .5 * np.sin(z * 9 + y * 5)); return smooth(.0, .95, m + .20 * lens), m + .12 * lens
ML = [cKDTree(catmull([V(*p) for p in q], 160)) for q in (((.128, .118, .020), (.122, .085, .095), (.112, .040, .165), (.096, -.030, .250), (.074, -.090, .330), (.050, -.125, .410)), ((0, .205, .050), (0, .180, .120), (0, .142, .200), (0, .110, .270)), ((0, .110, .270), (0, .072, .360), (0, .030, .450), (0, -.008, .540), (0, -.030, .590)))]
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 3., 3) - .5; c = ramp(['#dfe6fb', '#fbf7f2', '#ffffff', '#fffdf6'], N[:, 1] * .45 + .55 + .25 * w); e = np.zeros((n, 3)); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hd = (np.linalg.norm((q - V(0, -.03, .25)) * V(1.2, 1.2, .62), axis=1) < .42); Q = np.c_[x, y, z]; ink = hexc('#1d1230'); wob = 1 + .12 * (noise3(P, 40., 2) - .5)
    d, j = ML[0].query(Q); wd = np.interp(j / 159., [0, .25, .45, .8, 1], [.006, .030, .058, .034, .003]); mk = smooth(1.06, .94, d / wd * wob); d, j = ML[1].query(Q); wd = np.interp(j / 159., [0, .30, .55, .85, 1], [.034, .056, .046, .013, .009]); mk = np.maximum(mk, smooth(1.06, .94, d / wd * wob)); d, j = ML[2].query(Q); wd = np.interp(j / 159., [0, .2, .5, .85, 1], [.010, .024, .048, .056, .040]); mk = np.maximum(mk, smooth(1.05, .95, d / wd * wob)); mk = mk * hd; c = mix(c, ink, mk)
    c = mix(c, hexc('#54386a'), smooth(1.25, .7, np.linalg.norm((Q - V(0, -.058, .668)) / V(.040, .024, .040), axis=1)) * hd * .85); nl = np.linalg.norm((Q - V(.030 + .0 * 1, -.066, .664)) / V(.011, .013, .026), axis=1); c = mix(c, ink, smooth(1.15, .8, nl) * hd)
    s = np.abs(P[:, 1] - K.my(P)) / H if hasattr(K, 'my') else np.full(n, 9.); c = mix(c, hexc('#6a4a80'), np.exp(-(s / .0040) ** 2) * (z > .46) * hd * .6)
    m, md = melt(P); m = m * (1 - hd); wc = ramp(BLUE, np.clip(md * .72, 0, 1)); li = np.exp(-((np.sin(P[:, 1] * 40 + 3.2 * np.sin(P[:, 2] * 4.1 + 1.) + 2. * np.sin(P[:, 0] * 6)) - .8) / .22) ** 2) * m * smooth(1.6, .3, md); wc = mix(wc, hexc('#eaf9ff'), li * .35); c = mix(c, wc, m); e += wc * (.42 * m * (1 + .5 * li))[:, None]
    gt = np.exp(-(((A[:, 1] - .800 ) / .050) ** 4)) * (A[:, 2] > .20) * (A[:, 0] > .05); leg = smooth(.86, .66, A[:, 1]) * (A[:, 2] > .20) * (A[:, 0] > .05); lc = ramp(['#ffffff', '#a9dfff', '#4fb0f8', '#2f86e8', '#8fdcff'], (.92 - A[:, 1]) / .60); c = mix(c, lc, leg); e = mix(e, lc * .42, leg); c = mix(c, ink, gt * .92 * (1 - .0 * leg)); e = e * (1 - gt)[:, None]; hf = smooth(.345, .325, A[:, 1]) * (A[:, 2] > .20) * (A[:, 0] > .05); c = mix(c, hexc('#f2fbff'), hf); e = mix(e, hexc('#a8e2ff') * .7, hf)
    L = SUN - P; r = np.linalg.norm(L, axis=1); lt = np.clip((L / r[:, None] * N).sum(1) * .8 + .2, 0, 1) * np.exp(-(r / 1.0) ** 2) * (1 - mk); c = mix(c, hexc('#ffe3b4'), lt * .60); e += hexc('#ffb258') * (.42 * lt)[:, None]; return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#ffffff', '#ffffff', '#ffffff', 'fur', .040, .22, tone=.03, gap=.05, nose=None, mouthc='#a98ab0', marks=[paint])
# ================================================================ crest, ears
K.pal('crest', ['#1d1230', '#2a1a46', '#45357e', '#6d7fd8'], glow=(0, .18)); K.pal('ear', ['#fdf8f2', '#fff4e4', '#f6e2dc', '#2a1a40'], rib='#f0b8a8'); K.pal('white', ['#ffffff', '#fbf7f2', '#ffffff'], glow=(0, .10))
for i in range(46):
    t = .16 + .83 * i / 45; j = int(t * 79); T = unit(K.nline[min(79, j + 1)] - K.nline[max(0, j - 1)]); u = unit(np.cross(T, X_)); u = u if u[1] > 0 else -u; p, nn = K.hit(K.nline[j], u, .5); L = np.interp(t, [.16, .45, .85, 1], [.09, .17, .17, .10]) * rg.uniform(.85, 1.15)
    for x in (-.018, 0, .018): d = unit(nn * .75 - T * .85 + X_ * x * 9); G.petal([p + X_ * x - nn * .02, p + X_ * x + d * L * .5 + nn * L * .10, p + X_ * x * 1.6 + d * L - T * L * .22], X_ if x == 0 else unit(X_ * np.sign(x) + nn * .4), .024, 'crest', 'neck' if t < .5 else 'neck2' if t < .93 else 'head', 'lock', m=6, q=3)
ea = [h(.150, .105, -.090), h(.270, .165, -.120), h(.390, .200, -.165), h(.480, .200, -.215)]; en = unit(V(.05, .15, 1.)); G.petal(ea, en, .056 * H, 'ear', 'eaR', 'leaf', cup=.75, m=16, q=9, mirror=True, th=.006); G.petal([q - en * .012 for q in ea], en, .060 * H, 'white', 'eaR', 'leaf', cup=.80, m=14, q=7, mirror=True, th=.004)
# ================================================================ two endless horns of light, and the sun they carry
B('orb0', 'head', SUN); K.pal('horn', ['#3a2450', '#a8683c', '#ffc46a', '#ffe9b0', '#fffbe8', '#ffffff', '#ffffff'], glow=(.12, 1.)); HNP = catmull([h(*p) for p in ((.050, .140, .000), (.072, .360, -.170), (.125, .750, -.500), (.190, 1.150, -.850), (.262, 1.560, -1.200))], 90); u = np.linspace(0, 1, 90)
G.tube(HNP, (np.interp(u, [0, .1, .5, .85, 1], [.040, .035, .025, .013, .002]) * (1 + .10 * np.cos(u * TAU * 34) * smooth(.62, .1, u))) * H, 'horn', 'head', seg=12, mirror=True, t=np.clip(u * 1.5, 0, 1))
def sheath(t, x): ax = np.abs(x); a = (.75 * np.exp(-(x / .16) ** 2) + .42 * np.exp(-ax / .30)) * smooth(1., .6, ax) * smooth(0., .22, t) * smooth(1., .93, t) * (.92 + .08 * np.sin(t * 60)); return ramp2(['#fffdf0', '#ffe9b0', '#ffc46a', '#ff9e58'], ax * 1.1), a, ramp2(['#fff6d8', '#ffdc90', '#ffae4c', '#ff8a48'], ax * 1.1)
G.tex('sheath', 96, 1024, sheath)
for a_ in (0, 60, 120): G.band('sheath', HNP, np.interp(np.linspace(0, 1, 9), [0, .2, .7, 1], [.07, .12, .13, .07]), V(np.cos(D(a_)), 0, np.sin(D(a_))), 'head', n=5, m=24, mirror=True)
def corona(t, x):
    r = np.hypot(x, 2 * t - 1); an = np.arctan2(2 * t - 1, x); ry = .5 + .3 * np.sin(an * 9 + .6) + .2 * np.sin(an * 16 + 2.1); a = .95 * smooth(.24, .16, r) + .85 * np.exp(-np.clip(r - .18, 0, 9) / .13) + .34 * ry * np.exp(-np.clip(r - .20, 0, 9) / .26); return ramp2(['#ffffff', '#ffe9a8', '#ffb850', '#ff8a3c', '#ff7450'], r * 1.5), np.clip(a, 0, 1) * smooth(1., .75, r), ramp2(['#fffdf0', '#ffdc80', '#ffa83c', '#ff7c30', '#ff6a48'], r * 1.5)
G.tex('corona', 384, 384, corona); K.pal('sun', ['#ffe08a', '#fff0b8', '#ffe9a0'], glow=1.); G.ball(SUN, .125, 'sun', 'orb0', seg=18, n=11)
for d in (V(.45, .1, .88), V(1, .1, -.2)): G.disc('corona', SUN, d, .62, 'orb0', k=4, seg=28)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffc870', '#fff6d0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 192, 192, star)
for t_ in (.42, .66, .86, .985): p = HNP[int(t_ * 89)]; G.sprite('star', p + V(0, 0, .02), .05 + .10 * (t_ > .95), 'head', mirror=True)
# ================================================================ the lake: a running wave whose crest became the animal
M, Nn = 120, 61; tz = np.linspace(0, 1, M); Z = np.interp(tz, [0, .25, 1], [.62, .10, -3.05]); kz = lambda zz, vv: PchipInterpolator(zz, vv)(Z); xz = np.linspace(-1, 1, Nn)
TOP = kz([-3.05, -2.6, -2.1, -1.6, -1.2, -.85, -.5, -.2, .05, .25, .45, .62], [.12, .26, .50, .82, 1.08, 1.22, 1.12, .84, .54, .34, .20, .10]); WD = kz([-3.05, -2.6, -2.1, -1.6, -1.2, -.85, -.5, -.2, .05, .25, .45, .62], [.03, .62, .96, 1.02, .92, .80, .70, .64, .57, .47, .30, .02]); CORE = kz([-3.05, -2.1, -1.3, -.7, -.2, .2, .62], [.62, .50, .36, .27, .28, .40, .5])
def bell(u, k): g = 1 / (1 + (u / k) ** 2.6); g1 = 1 / (1 + (1 / k) ** 2.6); return (g - g1) / (1 - g1)
def lake(z_, T, W, k, x, lift=0.):
    """Point of the wave: x -1 to 1 across. Wake lines run out and back; each has a steep side and a soft one."""
    u = np.abs(x); f = (z_ * 1.55 + u * W * 1.25 + .06 * np.sin(z_ * 5)) % 1; saw = np.where(f < .72, f / .72, (1 - f) / .28); saw = saw * saw * (3 - 2 * saw); am = smooth(.12, .55, u) * .120 * smooth(0, .35, W); y = .035 + (T - .035) * bell(u, k) + am * saw * (1 - .35 * u) + lift; s = 1 + .07 * saw * smooth(.5, 1, u); return np.stack([x * W * s, y, np.broadcast_to(z_, x.shape)], -1), saw
XX, ZZ = np.meshgrid(np.sign(xz) * np.abs(xz) ** .85, Z); PL, SAW = lake(ZZ, TOP[:, None], WD[:, None], CORE[:, None], XX); TI = np.tile(tz[:, None], (1, Nn))
def zw(Zg):
    """Which bones carry the water at z: chest, spine, hips, then the tail chain."""
    k = [('chest', .22), ('spine', -.25), ('hips', -.72), ('tail0', -1.08), ('tail1', -1.44), ('tail2', -1.82), ('tail3', -2.22), ('tail4', -2.65)]; o = []
    for i, (n_, z0) in enumerate(k): a = np.ones_like(Zg) if i == 0 else smooth(k[i - 1][1], z0, Zg); c = np.zeros_like(Zg) if i == len(k) - 1 else smooth(z0, k[i + 1][1], Zg); o.append((n_, a * (1 - c)))
    return o
Zt = lambda t: np.interp(t, tz, Z)
def palm(px, py, s, dx=0.):
    """Upside down: the trunk hangs from the horizon, the crown opens below. px, py from the foot, metres of picture; returns cover 0 to 1."""
    v = py / s; tr = smooth(.064, .046, np.abs(px / s - .16 * v ** 2 * (1 + dx))) * (v > -.02) * (v < 1.); cx, cy = px / s - .16 * (1 + dx), v - 1.; r = np.hypot(cx, cy); a = np.arctan2(cx, cy); o = tr
    for k in range(9): a0 = (k - 4) * .52; da = (a - a0 + np.pi) % TAU - np.pi; bend = da + np.sign(a0) * .55 * r / .5; L = .52 + .05 * (k % 2); o = np.maximum(o, smooth(.095, .055, np.abs(bend) * r / np.maximum(.10, np.sin(np.pi * np.clip(r / L, 0, 1)) ** .7 + .02)) * (r < L))
    return o * smooth(0, .01, py + .02)
def lakepic(t, x):
    z_ = Zt(t); xs = np.sign(x) * np.abs(x) ** .85; W = np.interp(t, tz, WD); T = np.interp(t, tz, TOP); k = np.interp(t, tz, CORE); u = np.abs(xs); P_, saw = lake(z_, T, W, k, xs); y = P_[..., 1]
    hz = .54 + .30 * smooth(-.1, -.8, z_) - .46 * smooth(-1.4, -2.8, z_) + .018 * np.sin(z_ * 5.) ; v = (hz - y)      # metres under the hanging horizon
    sky = ramp2(['#fff0c8', '#ffc482', '#c59ad0', '#5f8fe6', '#2f78e0', '#1f62cc', '#2474da', '#3f9ff2', '#9fdcff'], np.clip(v / .74, 0, 1)); up = ramp2(['#d4f1ff', '#7cc8fc', '#3f97f0', '#2b7de0', '#2b7de0'], np.clip(-v / .42, 0, 1)); c = np.where((v > 0)[..., None], sky, up)
    du = .050 + .034 * np.sin(z_ * 3.1 + 1.) + .022 * np.sin(z_ * 7.7); dn = smooth(.006, -.006, v - du * .8) * (v > 0); c = mix(c, ramp2(['#2c2a80', '#4a3c9a', '#7a5cb0'], np.clip(v / .1, 0, 1)), dn * .92); d2 = .10 + .03 * np.sin(z_ * 2.2 + 4) ; far = smooth(.01, -.01, v - d2) * (v > 0) * (1 - dn); c = mix(c, hexc('#8a78cc'), far * .45)
    body = smooth(.62, .74, u / 1.0) * 0
    pall = 0 * v
    for i, (z0, s) in enumerate(((-.22, .24), (-.55, .40), (-.88, .28), (-1.22, .46), (-1.62, .32))): wv = .004 * np.sin(v * 50); pm = palm((z_ - z0 + wv) * (1 if i % 2 else -1), v - .03, s, .3 * (i % 3 - 1)); c = mix(c, hexc('#1c1a62'), pm * .95); pall = np.maximum(pall, smooth(.0, .3, pm))
    cn = np.minimum(np.abs(nz(z_ + .3 * xs, xs * W, 5.2, 4.4, 41, 2) - .5), np.abs(nz(z_, xs * W + .2 * z_, 6.1, 5.2, 57, 2) - .5)); net = np.exp(-(cn / .014) ** 2) * smooth(.16, .34, v) * (1 - .8 * (dn > .5)); c = mix(c, hexc('#bfeaff'), net * .22 * (1 - pall))
    ln = np.exp(-(v / .007) ** 2); c = mix(c, hexc('#fff4d8'), ln * .9)
    bnd = np.exp(-(((v * 13 + .35 * np.sin(z_ * 6 + 1) + .2 * np.sin(z_ * 17)) % 1 - .5) / .075) ** 2) * (.5 + .5 * np.sin(z_ * 8 + v * 30)) * smooth(.10, .28, v); c = mix(c, hexc('#e8f8ff'), bnd * .55); bn2 = np.exp(-(((-v * 11 + .4 * np.sin(z_ * 5)) % 1 - .5) / .09) ** 2) * (.5 + .5 * np.sin(z_ * 7 - v * 22)) * (v < 0); c = mix(c, hexc('#e8f8ff'), bn2 * .55)
    cr = smooth(.80, .985, saw) * smooth(.42, .70, u); fo = nz(t, x, 60, 9, 5, 4); c = mix(c, hexc('#ffffff'), np.clip(cr * (.55 + 1.2 * (fo - .3)), 0, 1) * .9); rim = smooth(.90, .985, u + .03 * (fo - .5)); c = mix(c, hexc('#f4fcff'), rim * .95)
    e = c * (.30 + .25 * (cr + rim) + .30 * np.exp(-(v / .10) ** 2) * (v > 0))[..., None]; return c, 1. + 0 * t, e
G.tex('lake', 1024, 2048, lakepic, True); G.sheet('lake', PL, zw(ZZ), V(0, 1, 0), TI, np.tile(np.sign(xz) * np.abs(xz), (M, 1)))
# the lip of the wave: thin water that curls out and lets go of its edge
def lip(t, x): s = (x + 1) / 2; fo = nz(t, x, 46, 2.2, 9, 4); a = smooth(0, .12, s) * (.80 * smooth(1., .25, s + .75 * (fo - .5)) + .5 * np.exp(-((s - .30) / .10) ** 2)); a = a * smooth(0, .03, t) * smooth(1, .97, t); c = mix(ramp2(['#dff6ff', '#8fd4ff', '#58b4fa', '#a8e2ff'], s), hexc('#ffffff'), np.clip(np.exp(-((s - .32 - .2 * (fo - .5)) / .10) ** 2) + smooth(.62, .8, fo), 0, 1) * .85); return c, np.clip(a, 0, .95), c * .62
G.tex('lip', 192, 2048, lip); sl = np.linspace(0, 1, 7); BM = np.zeros((M, 7, 3)); SA = np.zeros((M, 7))
E0, sw0 = lake(Z[:, None], TOP[:, None], WD[:, None], CORE[:, None], np.full((M, 1), .93)); dz = np.gradient(E0[:, 0, 2]); dx = np.gradient(E0[:, 0, 0]); ou = unit3(np.c_[-dz, 0 * dz, dx])
for i, s in enumerate(sl): wl = .13 + .09 * sw0[:, 0]; BM[:, i] = E0[:, 0] + ou * (wl * (s * 1.0))[:, None] + Y_ * (np.maximum(0, .10 * np.sin(s * 2.4) * (.4 + sw0[:, 0])) - .02)[:, None]
G.sheet('lip', BM, zw(BM[..., 2]), V(0, 1, 0), np.tile(tz[:, None], (1, 7)), np.tile((sl * 2 - 1)[None], (M, 1)), mirror=True)
# breakers: the wave rears up beside the chest and again behind, curls over and tears
def surf(t, x):
    s = 1 - t; fo = nz(t, x, 5, 16, 13, 4); st = nz(t, x, 1.6, 34, 17, 3); ed_ = s + .34 * (fo - .5) + .10 * (nz(t, x, .5, 40, 29, 2) - .5); c = ramp2(['#1f5cc6', '#2470d8', '#3f9cf2', '#7fd0fc', '#c8f0ff'], s * 1.05 + .22 * (st - .5)); c = mix(c, hexc('#ffffff'), np.clip(smooth(.74, .90, ed_) + smooth(.62, .74, st) * smooth(.35, .8, s) * .6, 0, 1)); hl = smooth(.60, .72, nz(t, x, 11, 30, 23, 3)) * smooth(.80, .95, s); a = smooth(0, .16, s) * smooth(1.03, .96, ed_) * smooth(1., .88, np.abs(x)) * (1 - .85 * hl); return c, np.clip(a, 0, 1) * .97, c * (.30 + .52 * smooth(.45, .85, s))[..., None]
G.tex('surf', 1024, 384, surf); CUR = catmull([V(0, -.12, 0), V(.10, .30, 0), V(.13, .66, 0), V(.30, .95, 0), V(.56, .98, 0), V(.76, .78, 0), V(.78, .56, 0)], 15)
def NS_(P_, O_): n = unit3(np.cross(np.gradient(P_, axis=0), np.gradient(P_, axis=1)) + 1e-12); n = n * np.where((n * (O_[None] + V(0, .3, 0))).sum(-1) < 0, -1., 1.)[..., None]; return unit3(n * .40 + O_[None] * .35 + Y_ * .75)
def breaker(C, ht, out, env=(0, .55, 1., .8, .35, 0), m=44, finger=.09, ph=0.):
    """A curling crest along C, up to ht high, falling over towards out."""
    C = catmull([V(*q) for q in C], m); u_ = np.linspace(0, 1, m); E = PchipInterpolator(np.linspace(0, 1, len(env)), env)(u_) * ht * (1 + finger * np.sin(u_ * 13 + ph) + .4 * finger * np.sin(u_ * 29 + ph)); T = unit3(np.gradient(C, axis=0)); O_ = np.array(out, float); O_ = np.tile(O_, (m, 1)) if O_.ndim == 1 else np.array([lerp(O_[0], O_[1], q) for q in u_]); O_ = unit3(O_ - T * (O_ * T).sum(1)[:, None]); cu = 1 + .18 * np.sin(u_ * 17 + ph)
    P_ = C[None] + O_[None] * (CUR[:, :1] * (E * cu)[None])[..., None] + Y_ * (CUR[:, 1:2] * E[None])[..., None]; P_[..., 1] = np.maximum(P_[..., 1], .02); t2 = np.tile((1 - np.linspace(0, 1, 15))[:, None], (1, m)); G.sheet('surf', P_, zw(np.tile(C[None, :, 2], (15, 1))), NS_(P_, O_), t2, np.tile((u_ * 2 - 1)[None], (15, 1)), mirror=True)
breaker([(.05, .13, .66), (.26, .16, .50), (.46, .20, .16), (.62, .22, -.28), (.78, .20, -.74)], .40, [(.6, 0, .8), (1, 0, .1)], (.62, 1., .90, .62, .34, 0)); breaker([(.66, .24, -.78), (.82, .24, -1.16), (.96, .22, -1.62), (.98, .16, -2.16)], .36, [(1, 0, .1), (.9, 0, -.4)], (0, .6, 1., .75, .35, 0), ph=2.); breaker([(.10, .84, -1.24), (.30, .60, -1.70), (.52, .38, -2.20), (.62, .22, -2.70), (.50, .12, -3.10)], .52, [(.9, 0, -.4), (.7, 0, -.7)], (0, .45, .85, 1., .72, 0), ph=4., finger=.06)
# slices of mirage that tear off beside and behind
def lens(t, x): y = 2 * t - 1; w = np.sqrt(np.clip(1 - x * x, 0, 1)) ** 1.4 * .85; d = np.abs(y) / (w + 1e-3); fo = nz(t, x, 2, 9, 4, 3); a = smooth(1., .55, d) * (.35 + .5 * np.exp(-((d - .75) / .18) ** 2)) * smooth(1, .7, np.abs(x)); c = ramp2(['#4aa9f4', '#8ad4ff', '#e8f9ff'], d); c = mix(c, hexc('#ffc890'), smooth(.3, .7, fo) * smooth(.6, .1, d) * .6); return c, a * .95, c * .75
G.tex('lens', 384, 96, lens)
for i in range(18):
    f_ = i / 17; s = -1 if i % 2 else 1; z0 = lerp(.10, -3.0, f_) + rg.uniform(-.1, .1); L = rg.uniform(.22, .42) * (1.15 - .3 * f_); w = L * rg.uniform(.10, .16); W0 = np.interp(-z0, -Z, WD); p = V(s * (W0 + rg.uniform(.06, .20)) if f_ < .86 else rg.uniform(-.3, .3), rg.uniform(.10, .46), z0); t2, x2 = np.meshgrid(np.linspace(0, 1, 3), np.linspace(-1, 1, 9), indexing='ij'); P_ = p + np.stack([x2 * 0 + s * .10 * x2 ** 2 * L * -1, (t2 - .5) * -2 * w, x2 * L], -1); G.sheet('lens', P_, zw(P_[..., 2]), V(s, .1, .2), t2, x2)
# hooves are already water: each step leaves a short burst
def burst(t, x): ax = np.abs(x); s = nz(t, x, 2.2, 4, 31, 4); a = smooth(1, .3, ax) * smooth(0, .10, t) * smooth(1., .1, t) * (.35 + .9 * smooth(.40, .62, s)); c = ramp2(['#8fdcff', '#c8eeff', '#ffffff'], t + .5 * (s - .4)); return c, np.clip(a, 0, .95), c * .7
G.tex('burst', 192, 384, burst)
for k in range(5): a_ = k / 5 * np.pi; o = V(np.cos(a_), 0, np.sin(a_) * .3); G.band('burst', [FR[2] + V(0, .02, 0), FR[3] + V(0, -.02, -.10), FR[3] + V(o[0] * .06, .02 + .03 * k, -.42)], [.05, .10, .16], o + V(0, .6 * np.sin(a_), 0), 'fcR', m=9, n=5, mirror=True)
def drop_(t, x): r = np.hypot(x, 2 * t - 1); return ramp2(['#ffffff', '#c8efff', '#6fc4fb'], r), smooth(.95, .70, r) * (.55 + .45 * smooth(.35, .8, r)), ramp2(['#ffffff', '#c8efff', '#6fc4fb'], r) * .6
G.tex('drop', 64, 64, drop_)
for (x0, y0, z0), n_, sp in (((.42, .60, .34), 16, (.30, .16, .30)), ((.98, .60, -1.45), 14, (.16, .14, .45)), ((.72, 1.00, -2.25), 20, (.26, .22, .50))):
    for i in range(n_): q = V(x0, y0, z0) + V(*sp) * rg.normal(0, .55, 3); G.sprite('drop', q, rg.choice([.006, .008, .011, .017]), ('chest', 'tail1', 'tail3')[int(z0 < 0) + int(z0 < -2)], mirror=True)
for i in range(22): f_ = rg.uniform(0, 1); s = rg.choice([-1, 1]); z0 = lerp(.2, -2.8, f_); W0 = np.interp(-z0, -Z, WD); G.sprite('star', V(s * W0 * rg.uniform(.75, 1.15), rg.uniform(.16, .60), z0), rg.choice([.022, .03, .045]), zw(np.array([z0]))[int(np.argmax([q[1][0] for q in zw(np.array([z0]))]))][0])
# ================================================================ the eye: apricot dusk over a line of blue water
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = -.02, -.02, .66; r = np.hypot(x - ix, y - iy) / ir; dy = (y - iy) / ir
    c = ramp2(['#8fdcff', '#4aa9f4', '#fff0c8', '#ffb060', '#c0603c', '#4a2450'], .5 + .52 * dy); c = mix(c, hexc('#2a1440'), smooth(.90, 1.02, r) * .9); c = np.where((r > 1.03)[..., None], hexc('#efe4ee') * .8, c); e = c * (.40 * smooth(.6, -.9, dy) * smooth(1., .9, r))[..., None]; p = smooth(1.08, .92, np.sqrt(((x - ix) / (.40 * ir)) ** 2 + ((y - iy) / (.46 * ir)) ** 2)); c = mix(c, hexc('#120820'), p); e = e * (1 - p)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1a0f2c'), c.shape), c, inn); e = e * inn[..., None]; up = .03 + .07 * smooth(-.10, .30, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.40, .46), calm=.6, edge=.08, glow=.8)
hero_.eye_paint = eye
# ================================================================ the pose: neck thrown forward, one water leg folded, one reaching
K.pose = dict(chest=[D(-4), 0, 0], neck=[D(4), .06, 0], neck2=[D(2), .10, D(2)], head=[D(20), .12, D(5)], eaR=[0, D(18), D(-8)], eaL=[0, D(-24), D(10)], tail0=[0, D(-10), 0], tail1=[0, D(-14), 0], tail2=[0, D(-10), 0], tail3=[0, D(6), 0], tail4=[0, D(14), 0])
_, Gc = world(K, [('chest', b.bones[b.names['chest']][2])], V(0, 0, 0)); aim(K, 'f', FR, [(.10, -.12, .99), (.02, -.86, -.50), (0, -.60, -.80)], 1, Gc); aim(K, 'f', FR, [(-.12, -.52, .85), (-.02, -.30, .95), (0, -.55, .83)], -1, Gc)
from wonder import wonder
wonder(K, flow=['crest'], trace='ripples', power='orb0', reach=.30)
G.install(); K.save(res=.0080, tris=36000)
