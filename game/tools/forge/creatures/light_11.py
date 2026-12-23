"""LIGHT 11. MIRORYX, the Horns on the Horizon.  Size 3 m
ONE IDEA: an oryx in full gallop whose hindquarters are a mirage: behind the shoulder the coat tears into level bands, and between and behind them there is only shimmering air that still has the shape of haunch and hind legs and runs out in long flat waves, with a far oasis hanging in them upside down.
Power: the small sun hung between two endless horns of light; white fire runs up the horns into it, and its light lies on brow, crest and back; Between the Horns, then Once a Year, the Lake.
STORY: once a year the lake it runs on is real, and nobody has ever caught it on that day.
IMPOSSIBLE: you can see through the half of it that does the running.
MOTIF: the level band of shimmering air (coat edge, legs, waves). COLOUR: warm cream and sand, dark brown, sky blue with one apricot glow."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
K = Lit('light_11'); G = Glow(K); G.rough = .42; b = K.b; B = b.bone; h = K.h; rg = np.random.default_rng(11)
# ================================================================ the solid half: head, crest, shoulders
H = K.H = 1.0; K.S, K.L = 1.2, .8; K.alive = .05; K.shade = (.90, .78, .74); HC = K.hc = V(0, 1.99, .98); K.lift = .16
NK = [V(0, 1.46, .26), V(0, 1.68, .50), V(0, 1.87, .74)]; K.nk = NK; K.nb = NK[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.70]); B('spine', 'hips', [0, 1.18, -.30]); B('chest', 'spine', [0, 1.22, .12]); B('neck', 'chest', NK[0]); B('neck2', 'neck', NK[1]); B('head', 'neck2', h(0, -.04, -.13)); B('jaw', 'head', h(0, -.09, .04))
b.ell('chest', [0, 1.20, .14], [.205, .310, .330], .10, rot(-18)); b.ell('chest', [0, 1.40, .10], [.100, .140, .260], .10, rot(-10)); b.cap('spine', [0, 1.185, .00], [0, 1.185, -.50], .238, .218, .12); b.ell('hips', [0, 1.17, -.74], [.180, .215, .280], .10, rot(12))
b.ell('chest', [.082, 1.150, .400], [.082, .150, .100], .035, rot(-22, 14)); b.ell('chest', [.128, 1.300, .215], [.070, .250, .115], .040, rot(22, 0, 6)); b.ell('chest', [.150, 1.080, .150], [.070, .165, .125], .040, rot(-24))      # breast, shoulder blade, the long muscle above the elbow
b.chain(['chest', 'neck', 'neck2', 'neck2'], [V(0, 1.33, .20), NK[0] + V(0, -.01, .02), NK[1], NK[2], h(0, -.02, -.05)], (.215, .165, .128, .112, .118), .09); b.ell('neck', [0, 1.52, .33], [.105, .290, .200], .09, rot(38)); b.cap('neck', [0, 1.30, .44], [0, 1.62, .60], .095, .075, .08); b.chain(['neck', 'neck', 'neck2'], [V(.100, 1.30, .42), V(.092, 1.50, .52), V(.078, 1.72, .68), h(.070, -.090, .000)], (.062, .050, .044, .040), .035)
FR = [V(.130, 1.14, .30), V(.150, .74, .38), V(.140, .36, .38), V(.140, .17, .44)]; K.fr = FR; p_ = 'chest'
for q, j in zip('abc', FR): K.pair('f' + q, p_, j); p_ = 'f' + q
al = lambda a, c: align(c - a)
b.ell('faR', lerp(FR[0], FR[1], .30), [.090, .235, .125], .06, al(FR[0], FR[1])); b.cap('faR', lerp(FR[0], FR[1], .4), FR[1], .078, .050, .05); b.ell('fbR', FR[1] + V(0, .004, .010), [.050, .066, .056], .03); b.cap('fbR', FR[1], FR[2], .044, .034, .03); b.ell('fbR', lerp(FR[1], FR[2], .45) + V(0, 0, -.016), [.026, .130, .028], .02); b.ell('fcR', FR[2], [.040, .050, .050], .02); b.cap('fcR', FR[2], FR[3], .034, .036, .02)
for x_ in (-.018, .018): b.ell('fcR', FR[3] + V(x_, -.046, .034), [.022, .040, .078], .008, rot(-30, 5 * np.sign(x_)))
HOCK = [V(.120, 1.12, -.78), V(.155, .82, -.62), V(.145, .53, -1.00), V(.145, .18, -.92)]; BK = HOCK; K.bk = BK; p_ = 'hips'
for q, j in zip(('ba', 'bb', 'bc'), BK): K.pair(q, p_, j); p_ = q
TORSO = len(b.p)      # up to here: head end, breast and trunk. The hind legs are made of air only
def hind(b):
    b.ell('baR', lerp(BK[0], BK[1], .40) + V(-.010, .03, -.05), [.100, .235, .185], .08, al(BK[0], BK[1])); b.cap('baR', lerp(BK[0], BK[1], .5), BK[1], .100, .070, .06); b.cap('bbR', BK[1], BK[2], .076, .038, .05); b.ell('bbR', lerp(BK[1], BK[2], .30) + V(0, .02, -.03), [.052, .150, .074], .04, al(BK[1], BK[2])); b.ell('bcR', BK[2] + V(0, .012, -.018), [.034, .055, .046], .025); b.cap('bcR', BK[2], BK[3], .031, .033, .02)
    for x_ in (-.018, .018): b.ell('bcR', BK[3] + V(x_, -.050, .034), [.022, .040, .078], .008, rot(-30, 5 * np.sign(x_)))
K.claws = []
K.mouth = lambda *a, **k: None      # no lips: the mouth is one short drawn line
K.long(1.0, .62, .80, .82, .70, .80); K.nos = []; K.nz = .66
SHAPE = [(-1.04, -.04), (-.62, .32), (-.04, .46), (.52, .38), (1.04, .06), (.74, -.28), (.22, -.44), (-.34, -.44), (-.82, -.34)]; EA, EL = (.106, .040, .165), (.86, .10, .50)
K.seat_eye(EA, EL, 1, .068, SHAPE); K.eyelid((0, 1, 2, 3, 4), .10, .0150, .0020, .016)
K.pair('ea', 'head', h(.135, .100, -.085))
b.cap('eaR', h(.105, .085, -.075), h(.180, .120, -.100), .048 * H, .034 * H, .03)
LZ = [V(0, .86, -.50), V(0, .68, -.92), V(0, .55, -1.32), V(0, .46, -1.72), V(0, .42, -2.12)]; p_ = 'hips'
for i, q in enumerate(LZ): p_ = B(f'tail{i}', p_, q)
VZ = [V(.20, .74, -1.00), V(.32, .58, -1.42), V(.42, .52, -1.90)]; p_ = 'hips'
for i, q in enumerate(VZ): K.pair(f'veil{i}', p_, q); p_ = f'veil{i}'
K.nline = catmull([V(0, 1.36, .10), *NK, h(0, .02, -.08)], 80); K.bline = catmull([NK[0], V(0, 1.30, -.3), V(0, 1.20, -.8), V(0, 1.05, -1.02)], 60); K.freeze()
WHOLE = b.arrays().copy()      # the animal before the air takes it
GAPS = [(.850, .050, .10), (.930, .046, -.13), (1.005, .044, .02), (1.080, .047, -.27), (1.155, .043, -.06), (1.225, .046, -.36), (1.300, .044, -.17), (1.375, .050, -.45), (1.460, .060, -.30)]      # level tears: height, half thickness, how far forward
for y_, h_, z_ in GAPS: b.ell('spine' if z_ > -.3 else 'hips', V(0, y_, -1.40), [.9, h_, z_ + 1.40], .010, None, -1)
b.ell('hips', V(0, 1.10, -1.45), [.9, .9, .82], .02, None, -1)
def torn(y, z):
    """0 on the coat that is left, above 0 where only air is."""
    o = 1 - np.sqrt(((y - 1.10) / .9) ** 2 + ((z + 1.45) / .82) ** 2)
    for y_, h_, z_ in GAPS: o = np.maximum(o, (1 - np.sqrt(((y - y_) / h_) ** 2 + ((z + 1.40) / (z_ + 1.40)) ** 2)) * .35)
    return o
# ================================================================ colour
SUN = h(0, .880, -.300); BLUE = ['#ffffff', '#dff4ff', '#a6dcff', '#6cc0fb', '#4ba6f3', '#4798ea']
ML = [cKDTree(catmull([V(*p) for p in q], 160)) for q in (((.128, .118, .020), (.122, .085, .095), (.112, .040, .165), (.096, -.030, .250), (.080, -.080, .310)), ((0, .205, .050), (0, .180, .120), (0, .142, .200), (0, .110, .270)), ((0, .110, .270), (0, .072, .360), (0, .030, .450), (0, -.008, .540), (0, -.030, .590)))]
def strands(P, N, f, ln, n=7):
    """Short smooth hair: noise drawn out along the way the hair lies."""
    d = flow(P, N); d = unit3(d - N * (d * N).sum(1)[:, None]); return sum(noise3(P + d * (ln * q), f, 2) for q in np.linspace(-1, 1, n)) / n - .5
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 3., 3) - .5; hr = strands(P, N, 95., .024); hr2 = strands(P, N, 34., .055); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; Q = np.c_[x, y, z]; hd = smooth(.46, .40, np.linalg.norm((q - V(0, -.03, .25)) * V(1.2, 1.2, .62), axis=1)); e = np.zeros((n, 3))
    up = N[:, 1] * .50 + .56 + .16 * w + .30 * hr + .22 * hr2; c = ramp(['#a57f70', '#cfa684', '#ecd2a8', '#f8e8cb', '#fdf2dc'], up); c = mix(c, hexc('#e3b985'), np.clip(smooth(.45, .75, noise3(P, 2.1, 2) + .6 * hr2) * .45 * (1 - hd), 0, 1)); c = c * (1 + .55 * hr + .20 * hr2)[:, None]
    # dark face marks that grow out of the hair
    ink = ramp(['#2a1a1a', '#3d2824', '#5a3c30'], .4 + 1.6 * hr); ed_ = 1.1 * hr + .9 * hr2; mk = np.zeros(n)
    for k, (tw, ww, st) in enumerate((([0, .25, .45, .8, 1], [.004, .024, .046, .026, .002], .97), ([0, .30, .55, .85, 1], [.026, .046, .038, .012, .008], .97), ([0, .2, .5, .85, 1], [.008, .020, .038, .044, .030], .97))): d, j = ML[k].query(Q); mk = np.maximum(mk, st * smooth(1.50, .92, d / np.interp(j / 159., tw, ww) + ed_))
    mk = np.clip(mk * hd, 0, 1); c = mix(c, ink, mk)
    c = mix(c, hexc('#332d36'), smooth(1.35, .75, np.linalg.norm((Q - V(0, -.062, .672)) / V(.040, .034, .046), axis=1) + .5 * hr) * hd); nl = np.linalg.norm((Q - V(.021, -.066, .668)) / V(.0085, .012, .022), axis=1); c = mix(c, hexc('#141016'), smooth(1.2, .8, nl) * hd); c = mix(c, hexc('#d8bfa6'), smooth(.10, .0, np.abs(z - .575)) * smooth(-.06, -.12, y) * hd * .2)
    s = np.abs(y + .112 + .12 * (.66 - z)); c = mix(c, hexc('#4a3638'), np.exp(-(s / .0032) ** 2) * smooth(.575, .60, z) * hd * .35)
    fr = (A[:, 2] > .20) & (A[:, 0] > .04); leg = smooth(.86, .46, A[:, 1] + .5 * hr2) * fr; c = mix(c, ramp(['#4a3024', '#5c3c2b', '#7a5238'], .3 + (A[:, 1] - .3) * 1.4 + 1.4 * hr), leg * .96); c = mix(c, hexc('#1f1618'), smooth(.215, .150, A[:, 1]) * fr)
    # the coat pales into air towards the ends of the bands; where the skin is torn open one looks into bright air
    inn = smooth(-.004, -.016, field(WHOLE, P)) * (P[:, 2] < .16); tn = smooth(-.20, -.72, P[:, 2] + .16 * w) * (1 - hd); wc = ramp(['#fdf2dc', '#e6f3fb', '#a9dcff'], tn * 1.1); c = mix(c, wc, tn * .85); e += wc * (.28 * tn)[:, None]; ac = ramp(['#ffd9ae', '#eaf7ff', '#9ed8ff', '#7cc4fb'], (.20 - P[:, 2]) * 1.3); c = mix(c, ac, inn * .9); e = mix(e, ac * .55, inn)
    e += c * (.10 * (1 - mk) * (1 - leg) * (1 - inn))[:, None]; L = SUN - P; r = np.linalg.norm(L, axis=1); lt = np.clip((L / r[:, None] * N).sum(1) * .8 + .2, 0, 1) * np.exp(-(r / 1.0) ** 2) * (1 - .8 * mk); c = mix(c, hexc('#ffdca0'), lt * .55); e += hexc('#ffb258') * (.30 * lt)[:, None]; return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#ffffff', '#ffffff', '#ffffff', 'fur', .046, .85, tone=.04, gap=.22, flow=lambda P, N: flow(P, N), nose=None, mouthc='#6a5048', marks=[paint])
K.furpal('fur'); EDX = K.dec[0]; NOSE = h(0, -.050, .665)
def headed(P): q = (P - HC) / H; return smooth(.46, .34, np.linalg.norm((q - V(0, -.02, .24)) * V(1, 1, .72), axis=1))
def flow(P, N): f = headed(P)[:, None]; dn = unit3(P - NOSE) + V(0, -.12, -.1); nk = smooth(.10, .45, P[:, 2] + .4 * (P[:, 1] - 1.4))[:, None]; lg = (smooth(.95, .75, P[:, 1]) * (P[:, 2] > .1))[:, None]; bd = V(0, -.35, -1.) * (1 - nk) + V(0, -.8, -.75) * nk; bd = bd * (1 - lg) + V(0, -1., -.10) * lg; return dn * f + bd * (1 - f)
# ================================================================ crest, ears
K.pal('crest', ['#33211d', '#4a3028', '#5d4048', '#6d5a86'], glow=(0, .06)); K.pal('ear', ['#f6e2c4', '#fbeed8', '#ecd2b4', '#3a2622'], rib='#d8a48c'); K.pal('white', ['#f3dcb8', '#e8caa0', '#4a3028'], glow=(0, .05))
for i in range(300):      # a short upright brush of real hair, thick at its foot
    t = .20 + .79 * (i + rg.uniform(0, 1)) / 300; j = int(t * 79); T = unit(K.nline[min(79, j + 1)] - K.nline[max(0, j - 1)]); u = unit(np.cross(T, X_)); u = u if u[1] > 0 else -u; x = rg.uniform(-.026, .026); p, nn = K.hit(K.nline[j] + X_ * x, u, .5); L_ = np.interp(t, [.20, .32, .85, 1], [.05, .115, .125, .09]) * rg.uniform(.75, 1.15); d = unit(nn * 1. - T * rg.uniform(.35, .65) + X_ * (x * 9 + rg.normal(0, .06))); G.petal([p - nn * .015, p + d * L_ * .55, p + d * L_ - T * L_ * .10], unit(X_ * (1 if rg.random() > .5 else -1) + nn * rg.uniform(-.2, .5)), .0105, 'crest', 'neck' if t < .5 else 'neck2' if t < .93 else 'head', 'lock', m=3, q=3)
ea = [h(.150, .105, -.090), h(.270, .165, -.120), h(.390, .200, -.165), h(.480, .200, -.215)]; en = unit(V(.05, .15, 1.)); G.petal(ea, en, .056 * H, 'ear', 'eaR', 'leaf', cup=.75, m=16, q=9, mirror=True, th=.006); G.petal([q - en * .012 for q in ea], en, .060 * H, 'white', 'eaR', 'leaf', cup=.80, m=14, q=7, mirror=True, th=.004)
# ================================================================ two endless horns of light, and the sun they carry
B('orb0', 'head', SUN); K.pal('horn', ['#3a2450', '#a8683c', '#ffc46a', '#ffe9b0', '#fffbe8', '#ffffff', '#ffffff'], glow=(.12, 1.)); HNP = catmull([h(*p) for p in ((.050, .140, .000), (.072, .360, -.170), (.125, .750, -.500), (.190, 1.150, -.850), (.262, 1.560, -1.200))], 90); u = np.linspace(0, 1, 90)
G.tube(HNP, (np.interp(u, [0, .1, .5, .85, 1], [.040, .035, .025, .013, .002]) * (1 + .13 * np.cos(u * TAU * 40) * smooth(.27, .16, u))) * H, 'horn', 'head', seg=12, mirror=True, t=np.clip(u * 1.5, 0, 1))
def sheath(t, x): ax = np.abs(x); a = (.75 * np.exp(-(x / .16) ** 2) + .42 * np.exp(-ax / .30)) * smooth(1., .6, ax) * smooth(0., .22, t) * smooth(1., .93, t) * (.92 + .08 * np.sin(t * 60)); return ramp2(['#fffdf0', '#ffe9b0', '#ffc46a', '#ff9e58'], ax * 1.1), a, ramp2(['#fff6d8', '#ffdc90', '#ffae4c', '#ff8a48'], ax * 1.1)
G.tex('sheath', 96, 1024, sheath)
for a_ in (0, 60, 120): G.band('sheath', HNP, np.interp(np.linspace(0, 1, 9), [0, .2, .7, 1], [.07, .12, .13, .07]), V(np.cos(D(a_)), 0, np.sin(D(a_))), 'head', n=5, m=24, mirror=True)
def corona(t, x):
    r = np.hypot(x, 2 * t - 1); an = np.arctan2(2 * t - 1, x); ry = .5 + .3 * np.sin(an * 9 + .6) + .2 * np.sin(an * 16 + 2.1); a = .95 * smooth(.24, .16, r) + .85 * np.exp(-np.clip(r - .18, 0, 9) / .13) + .34 * ry * np.exp(-np.clip(r - .20, 0, 9) / .26); return ramp2(['#ffffff', '#ffe9a8', '#ffb850', '#ff8a3c', '#ff7450'], r * 1.5), np.clip(a, 0, 1) * smooth(1., .75, r), ramp2(['#fffdf0', '#ffdc80', '#ffa83c', '#ff7c30', '#ff6a48'], r * 1.5)
G.tex('corona', 384, 384, corona); K.pal('sun', ['#ffe08a', '#fff0b8', '#ffe9a0'], glow=1.); G.ball(SUN, .125, 'sun', 'orb0', seg=18, n=11)
for d in (V(.45, .1, .88), V(1, .1, -.2)): G.disc('corona', SUN, d, .62, 'orb0', k=4, seg=28)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffc870', '#fff6d0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 192, 192, star)
# ================================================================ the running half: haunch and hind legs as clear air, bent in level bands
import forge as forge_, kit as kit2_
GB = forge_.Body(); GB.bones, GB.names = b.bones, b.names; GB.p = [q for q in b.p[:TORSO] if q[-1] > 0]; hind(GB); GA = GB.arrays()
gv, gf = forge_.polygonise(GA, [-.6, -.05, -1.6], [.6, 1.75, .35], .0125); gv, gf = kit2_.fs.simplify(gv.astype(np.float32), gf.astype(np.int32), target_count=15000, agg=3); gv = gv.astype(float); gf = gf[(gv[gf][:, :, 2] < .14).all(1)]; use, gf = np.unique(gf, return_inverse=True); gf = gf.reshape(-1, 3); gv = gv[use]; gn = grads(GA, gv); fn = np.cross(gv[gf[:, 1]] - gv[gf[:, 0]], gv[gf[:, 2]] - gv[gf[:, 0]]); gf = gf if (fn * gn[gf].mean(1)).sum() > 0 else gf[:, ::-1]
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pr_ = lambda q, c: bi_[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]; GW = forge_.skin(GA, gv, len(bn_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in bn_]))
GY, GZ = (0., 1.62), (-1.70, .20); BD = lambda y, z: y * 34 + 1.5 * np.sin(z * 3.1 + 1.) + .8 * np.sin(z * 7.3 + y * 5)
def ghost(t, x):
    """Seen from the side: height and length. Level bands, clear between them, a bright line where the light breaks."""
    y = GY[1] + (GY[0] - GY[1]) * t; z = GZ[0] + (GZ[1] - GZ[0]) * (x + 1) / 2; a_ = BD(y, z); st = .5 + .5 * np.sin(a_); br = np.exp(-((((a_ / TAU) % 1) - .02) / .055) ** 2) + np.exp(-((((a_ / TAU) % 1) - .98) / .055) ** 2); s1 = nz(t, x, 22., 3., 5, 3); lo_ = smooth(1.15, .10, y)
    c = ramp2(['#f7e6c8', '#d9efff', '#93d0fb', '#5fb2f4', '#6fc4f6', '#c9ecff'], .10 + .85 * lo_ + .22 * (st - .5) + .2 * (s1 - .5)); c = mix(c, hexc('#ffc795'), np.exp(-((((a_ / TAU) % 1) - .60) / .10) ** 2) * .42 * smooth(1.2, .5, y)); c = mix(c, hexc('#ffffff'), np.clip(br, 0, 1) * .65)
    im = smooth(.22, .62, st + .7 * (s1 - .5)); ic = ramp2(['#2a1a18', '#5a3a2a', '#a9764e', '#ecd0a4', '#fbeed4'], (y - .10) / .85); k_ = im * lerp(.95, .60, smooth(.75, 1.2, y)); c = mix(c, ic, k_)      # every second band still holds the picture of coat and leg
    a = .30 + .52 * im + .25 * np.clip(br, 0, 1) * (1 - im); a = a * smooth(-.004, .022, torn(y, z)) * lerp(1., .85, smooth(.35, .05, y)); return c, np.clip(a, 0, .92), c * (.30 + .28 * np.clip(br, 0, 1) - .10 * k_)[..., None]
G.tex('ghost', 1024, 1024, ghost)
gu = np.c_[(gv[:, 2] - GZ[0]) / (GZ[1] - GZ[0]), (gv[:, 1] - GY[1]) / (GY[0] - GY[1])]; gv = gv + gn * .003; gv[:, 2] += (.030 * np.sin(BD(gv[:, 1], gv[:, 2])) + .014 * np.sin(gv[:, 1] * 71)) * smooth(-.05, -.75, gv[:, 2]); G.sh.append(('ghost', gv, gn, np.clip(gu, 0, 1), gf, [(n_, GW[:, i]) for i, n_ in enumerate(bn_) if GW[:, i].max() > .001]))
# ================================================================ three long flat waves, and in them the desert sky and a far oasis, upside down
ML_ = 2.5; WV = .30
def palm(u, v, u0, hg, lean, sd=0.):
    """A palm that hangs from the horizon (v downwards)."""
    r_ = v / hg; tr = np.abs(u - u0 - lean * r_ ** 2) - (.0095 - .004 * r_); o = smooth(.004, -.004, tr) * (r_ > 0) * (r_ < 1); du, dv = u - u0 - lean, v - hg
    for k in range(8): a_ = -2.75 + k * .79 + sd; fl = .105 * (1 - .18 * (k % 2)); q = np.clip((du * np.cos(a_) + dv * np.sin(a_)) / fl, 0, 1); px, py = q * fl * np.cos(a_), q * fl * np.sin(a_) - .055 * q ** 2; o = np.maximum(o, smooth(1.2, .5, np.hypot(du - px, dv - py) / (.003 + .0065 * np.sin(np.pi * np.clip(q, .05, .97)))))
    return o
def mirage(t, x):
    u = t * ML_; v = x * WV; dis = .020 * np.sin(v * 95 + 2 * np.sin(u * 3)) + .010 * np.sin(v * 210 + u * 5); u2 = u + dis; hz_ = .165 + .006 * np.sin(u2 * 5); dw = hz_ - v      # dw: how far below the horizon
    dune = .040 + .030 * np.sin(u2 * 2.3 + .8) + .018 * np.sin(u2 * 5.1); c = ramp2(['#ffd2a0', '#ffdcb8', '#dcefff', '#8fcffb', '#4fa8f2', '#4496ea'], np.clip(dw / .42, 0, 1)); sand = smooth(.008, -.008, dw - dune); c = mix(c, ramp2(['#f0b070', '#e39a62', '#c98468'], np.clip(dw / .07, 0, 1)), sand * .9)
    pl = 0 * t
    for q in ((1.18, .20, .05, 0.), (1.30, .15, -.03, .3), (1.40, .23, .04, .2), (1.52, .13, .03, .5), (.70, .12, .02, .1), (2.05, .15, -.04, .4)): pl = np.maximum(pl, palm(u2, dw - dune * .8, *q))
    bush = smooth(.010, -.006, dw - dune - .050 * np.exp(-((u2 - 1.36) / .26) ** 2) * (.7 + .3 * np.sin(u2 * 60))); pl = np.maximum(pl, bush * np.exp(-((u2 - 1.36) / .34) ** 4)); c = mix(c, hexc('#3a6f8c'), pl * .62)
    gl = np.exp(-(dw / .010) ** 2); c = mix(c, hexc('#ffffff'), gl * .8); s1 = nz(t, x, 4., 9., 3, 3); s2 = nz(t, x, 9., 26., 8, 3); fine = np.exp(-((((x * 7.5 + .7 * np.sin(t * 9)) % 1) - .5) / .09) ** 2); c = mix(c, hexc('#ffffff'), fine * .22 * (1 - pl))
    ed_ = np.abs(x) + .42 * (s1 - .5) + .22 * (s2 - .5); a = smooth(1.0, .55, ed_) * smooth(1., .86, np.abs(x)) * smooth(.02, .34, t + .16 * (s1 - .5)) * smooth(1., .66, t + .38 * (s1 - .5) + .1 * (s2 - .5)); a = a * (.50 + .22 * smooth(.35, .7, s2) + .20 * np.maximum(pl, sand * .7) + .25 * gl + .10 * fine); return c, np.clip(a, 0, .92), c * (.46 - .25 * pl)[..., None]
G.tex('mirage', 512, 2048, mirage)
def wts(Z_, k):
    o = []
    for i, (n_, z0) in enumerate(k): a = np.ones_like(Z_) if i == 0 else smooth(k[i - 1][1], z0, Z_); c = np.zeros_like(Z_) if i == len(k) - 1 else smooth(z0, k[i + 1][1], Z_); o.append((n_, a * (1 - c)))
    return o
def wave(C, wd, lean, k, amp, ph, mirror=False, m=54, n=9):
    """A long level sheet that stands in the air like a strip of far horizon and rolls slowly."""
    C = catmull([V(*q) for q in C], m); u_ = np.linspace(0, 1, m)[:, None]; x = np.linspace(-1, 1, n)[None]; W = PchipInterpolator(np.linspace(0, 1, len(wd)), wd)(u_); T = unit3(np.gradient(C, axis=0)); S = V(lean, 1., 0.); S = unit3(S - T * (T @ S)[:, None]); Q = np.cross(T, S); P_ = C[:, None] + S[:, None] * (W * x)[..., None] + Q[:, None] * (amp * smooth(.05, .4, u_) * np.sin(u_ * 13 + ph + 1.1 * x) + W * .30 * x ** 2)[..., None]; N_ = unit3(np.cross(np.gradient(P_, axis=0), np.gradient(P_, axis=1))); G.sheet('mirage', P_, wts(P_[..., 2], k), N_ * (np.sign(N_[..., :1] + 1e-9) if mirror else 1), mirror=mirror)
KC = [('hips', -.55), ('tail0', -.92), ('tail1', -1.32), ('tail2', -1.72), ('tail3', -2.12), ('tail4', -2.6)]; KS = [('hips', -.70), ('veil0R', -1.10), ('veil1R', -1.55), ('veil2R', -2.05)]
wave([(0, .98, -.30), (0, .92, -.90), (0, .82, -1.50), (0, .74, -2.10), (0, .78, -2.80)], [.12, .24, .29, .26, .10], .15, KC, .05, 0.)
wave([(.16, .66, -.45), (.24, .60, -.95), (.36, .50, -1.50), (.44, .44, -2.10), (.40, .50, -2.70)], [.10, .24, .30, .27, .10], -.55, KS, .045, 1.4, True)
# ================================================================ the eye: dark and deep, one ember of dusk at the bottom
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .0, -.01, .80; r = np.hypot(x - ix, y - iy) / ir; dy = (y - iy) / ir
    c = ramp2(['#8a5230', '#5a3226', '#341d24', '#1f1220', '#140b18'], .42 + .55 * dy); c = mix(c, hexc('#160a20'), smooth(.88, 1.02, r) * .95); e = c * (.42 * smooth(.3, -.9, dy) * smooth(1., .85, r))[..., None]; p = smooth(1.10, .88, np.sqrt(((x - ix) / (.60 * ir)) ** 2 + ((y - iy) / (.44 * ir)) ** 2)); c = mix(c, hexc('#0c0516'), p); e = e * (1 - p)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1a0f2c'), c.shape), c, inn); e = e * inn[..., None]; up = .03 + .07 * smooth(-.10, .30, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.60, .44), calm=.6, edge=.08, glow=.8)
hero_.eye_paint = eye
# ================================================================ the pose: neck thrown forward, one water leg folded, one reaching
K.pose = dict(hips=[D(5), 0, 0], spine=[D(-4), 0, 0], chest=[D(-6), 0, 0], neck=[D(5), .10, 0], neck2=[D(3), .24, D(2)], head=[D(16), .58, D(4)], eaR=[0, D(18), D(-8)], eaL=[0, D(-24), D(10)], tail1=[0, D(-7), 0], tail2=[0, D(-9), 0], tail3=[0, D(4), 0], tail4=[0, D(12), 0], veil0R=[0, D(-5), 0], veil0L=[0, D(-8), 0], veil1L=[0, D(-8), 0], veil2R=[0, D(8), 0])
PB = lambda n: (n, b.bones[b.names[n]][2]); _, Gc = world(K, [PB('hips'), PB('spine'), PB('chest')], V(0, 0, 0)); aim(K, 'f', FR, [(.08, -.34, .94), (.02, -.80, -.60), (0, -.10, -.99)], 1, Gc); aim(K, 'f', FR, [(-.10, -.30, .95), (-.03, -.26, .96), (0, -.52, .85)], -1, Gc)      # one folded, one reaching
_, Gh = world(K, [PB('hips')], V(0, 0, 0)); aim(K, 'b', BK, [(.05, -.90, -.10), (.02, -.52, -.85), (0, -.50, -.86)], 1, Gh); aim(K, 'b', BK, [(-.05, -.88, .28), (-.02, -.62, -.78), (0, -.70, -.71)], -1, Gh)      # both hind legs push off
from wonder import wonder
wonder(K, trace='ripples', power='orb0', reach=.30)
_done = K.done
def done_(out, *a, **k):      # the far model keeps the see-through half, or only half an animal would be left
    r = _done(out, *a, **k); f = out + '.json'; j = json.load(open(f)) if os.path.exists(f) else {}; j['whole'] = True; json.dump(j, open(f, 'w')); return r
K.done = done_
G.install(); K.save(res=.0080, tris=34000)
