"""POISON 10. FUMERAL, the Gentle Undertaker, 2.8 m.
Power: the clear dark breast, where swallowed sickness sinks as green threads and lies down as gold; the fume stands round its neck as a high collar, "Four Thousand Wreaths" (and "Take It Away").

ONE IDEA   A gentleman bows to you, and in his breast you can see what he did for you today: sickness going in green, and turning to gold.
STORY      It has been to four thousand funerals and still hopes to be asked to a birthday. It keeps its collar brushed and its feathers neat.
IMPOSSIBLE The breast is a clear dark vessel with moving fume in it. The collar is standing smoke.
SHAPE      High shoulders, a collar twice as high as the head, the head carried low in front of it: a bow. Long worn wings that hang like a mourning cape, tail feathers like the tails of a coat.
FACE       Bald and mild, old lids that slope outwards, white brows, an honest heavy beak.
MOTIF      The falling drop: breast, cape feathers, coat tails, brows.
COLOUR     60 plum black, 25 lime fume, 10 ivory and lilac, 5 gold (the only warm thing, and it lies in the breast).
IN THE GAME (not in the model): white lilies come up where its shadow lies, open, and fade after it has gone."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from poisonkit2 import *
K = Plumes('poison_10'); b = K.b; B = b.bone; K.alive = .04; K.thin = .66; ex = K.ex = Extra(K); rn = np.random.default_rng(10); J = lambda k: rn.uniform(1 - k, 1 + k)
# ------------------------------------------------------------------ colours
K.vane('co0', ['#160e1c', '#24172b', '#35253f', '#4b3658'], shaft='#6d5a86', barb=.34, fine=270, sheen=.17, rim='#795f88', rimw=.35); K.vane('co1', ['#130c17', '#1d1322', '#2d1e36', '#402d4a'], shaft='#6d5a86', barb=.34, fine=270, sheen=.17, rim='#604a6e', rimw=.3); K.vane('co2', ['#0e0a12', '#170f1c', '#24182b', '#33243c'], shaft='#6d5a86', barb=.34, fine=270, sheen=.17, rim='#4e3a59', rimw=.3)
K.vane('lap', ['#1f1426', '#3b2747', '#5e4668', '#8a9a62'], barb=.24, fine=330, sheen=.07, rim='#b8e86a', rimw=.42, rimglow=.45, shaft='#8fa060'); K.vane('lap2', ['#1a111f', '#30203a', '#4e3859', '#795f88'], barb=.24, fine=330, sheen=.07, rim='#af95ba', rimw=.35)
K.vane('cape', ['#110b15', '#1c1321', '#2d1e36', '#473254', '#765a88', '#a389b1'], barb=.24, fine=330, sheen=.07, rim='#bfaaca', rimw=.22, shaft='#866d95'); K.vane('cape2', ['#110b15', '#201527', '#372541', '#573f65', '#886c98', '#af95ba'], barb=.24, fine=330, sheen=.07, rim='#cbb7d5', rimw=.22, shaft='#977da7')
K.vane('lin', ['#1e1325', '#32213b', '#4e3659', '#775a84', '#9d7fa9'], barb=.24, fine=330, sheen=.07, rim='#ccb8ea', rimw=.34, rimglow=.24, shaft='#977da7'); K.vane('linl', ['#1e1325', '#32243c', '#4a3e54', '#66706a', '#90a474'], barb=.24, fine=330, sheen=.07, rim='#b4e070', rimw=.30, rimglow=.40, shaft='#8fa870')
K.vane('cov', ['#0f0a12', '#18101e', '#271a2c', '#3d2b44'], shaft='#6d5a86', barb=.34, fine=270, sheen=.17, rim='#685076', rimw=.30); K.vane('cov2', ['#110b15', '#1f1526', '#35253f', '#533b60'], shaft='#6d5a86', barb=.34, fine=270, sheen=.17, rim='#896f98', rimw=.30)
K.vane('brist', ['#b9c48c', '#e2e6c4'], dark=0.); K.vane('ruff', ['#a28eae', '#d5c9d9', '#ece4da', '#f8f2e6'], rim='#fffaf0', rimw=.4, dark=.35, glow=.03); K.vane('brow', ['#c8d0b8', '#ece8da', '#fbf6ea'], dark=.1, glow=.05)
pals(K, 'beak', ['#8f7aa6', '#e2d2bc', '#f2e6cc', '#6a4c80', '#3a2450'], rough=.5); pals(K, 'cere', ['#b9b478', '#d6cf98', '#e4dcb4'], rough=.62); pals(K, 'slit', ['#120a14', '#1c0f1c'], rough=.95); pals(K, 'rim', ['#1a1022', '#2c1a36'], rough=.9); pals(K, 'claw', ['#8a76a4', '#4c3860', '#2a1c3c'], rough=.5)
# ------------------------------------------------------------------ body: high shoulders, a bowed neck
H = 1.26; hc = V(0, 1.470, .735); K.H, K.hc, K.S, K.L = H, hc, 1.2, .4; h = K.h
NP = [V(0, 1.540, .060), V(0, 1.665, .290), V(0, 1.630, .500), hc + V(0, .030, -.10)]; K.nk, K.nb, K.tail = NP[1:3], NP[0], [V(0, .87, -.30), V(0, .6, -.5)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .97, -.06]); B('spine', 'hips', [0, 1.11, -.02]); B('chest', 'spine', [0, 1.29, .0]); B('neck', 'chest', NP[0]); B('neck1', 'neck', NP[1]); B('head', 'neck1', hc + V(0, .02, -.13)); B('jaw', 'head', hc + V(0, -.05, .06)); B('tail0', 'hips', [0, .89, -.24]); B('veil0', 'chest', [0, 1.56, -.13]); B('veil1', 'veil0', [0, 1.86, -.20]); B('veil2', 'veil1', [0, 2.16, -.25])
b.ell('chest', [0, 1.26, .035], [.290, .330, .285], .08); b.ell('spine', [0, 1.01, .045], [.255, .270, .250], .12); b.ell('chest', [0, 1.540, -.075], [.285, .175, .225], .12); b.cap('hips', [0, .99, -.12], [0, .79, -.31], .180, .090, .12)
b.chain(['neck', 'neck', 'neck1'], NP, [.160, .088, .074, .080], .10)
TRUNK = b.arrays()
nk_ = catmull(NP, 80); nT, nu, nw = frame(nk_, V(1, 0, 0)); RINGS = []      # real folds: uneven rolls of loose skin, thick on one side and running out on the other
for i, t in enumerate((.33, .385, .43, .49, .535, .59, .635, .69, .735)):
    k = int(t * 79); c0, T, A1 = nk_[k], nT[k], V(1, 0, 0); A2 = unit(np.cross(T, A1)); A2 = A2 * np.sign(A2[1] or 1); tl = rn.uniform(-.30, .30); of = rn.uniform(-1, 1); th = np.linspace(-PI / 2, PI / 2, 8); pts = []
    for a in th:
        o = c0 + T * (tl * .09 * np.sin(a) + .010 * np.sin(2.3 * a + i * 1.9)); d = A1 * np.cos(a) + A2 * np.sin(a); q_ = np.linspace(0, .24, 480); hit = np.nonzero(field(TRUNK, o + d * q_[:, None]) > 0)[0]; pts.append(o + d * ((q_[hit[0]] if len(hit) else .11) - .0005))
    rr_ = [max(.0015, 0.0190 * (.62 + .38 * np.sin(a * 1.1 + of * 2.4)) * (1. if i % 3 else .72)) for a in th]; pts = [V(max(q[0], 0.), q[1], q[2]) for q in pts]; RINGS.append(np.array(pts))
    for q in range(7): b.cap('neck' if t < .5 else 'neck1', pts[q], pts[q + 1], rr_[q], rr_[q + 1], .011)
VC, VR = V(0, 1.150, .330), V(.192, .285, .215); b.cut('chest', VC, VR, .030)      # the vessel
# ------------------------------------------------------------------ legs
LEG = [V(.140, .92, .000), V(.182, .640, .120), V(.170, .350, -.040), V(.182, .080, .060)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    p_ = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): p_ = B(n_ + s_, p_, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .140, .098, .07); b.cap('bbR', LEG[1], LEG[2], .092, .046, .05); b.ell('bcR', LEG[2], [.046, .050, .052], .025); b.cap('bcR', LEG[2], LEG[3] + V(0, .02, 0), .040, .040, .025)
CLAW, TOES = [], []; borrow(globals(), 'light_03', 'foot'); foot(LEG[3], 1.12)
# ------------------------------------------------------------------ head: bald, broad between the eyes, a heavy honest beak
e, cc = K._e, K._c; K.nz = .35
e('head', (0, .014, -.030), (.112, .112, .150), .05); e('head', (0, .012, .058), (.078, .076, .080), .05); e('head', (.052, -.042, .010), (.052, .054, .090), .045); e('jaw', (0, -.056, .062), (.050, .028, .080), .03); cc('head', (0, .022, .085), (0, .016, .125), .062, .052, .03)
K.eyeball((.092, .012, .062), (.86, .02, .51), -7, .066, 1.26, [(-1.18, -.20), (-.78, .12), (-.25, .28), (.30, .27), (.80, .08), (1.18, -.24), (.78, -.52), (.15, -.66), (-.50, -.56)], sink=.003, hollow=(1.36, 1.15, .66), lift=.36, rim=(.0036, .0115),
    paint=lambda x, y: eyepaint(x, y))
def eyepaint(x, y):
    """old gold with a green rim, a wide soft pupil: it has seen everything and is not angry"""
    S = x.shape; dx, dy = x - .02, y + .10; r = np.hypot(dx, dy) / .74; C = ramp2(['#fff2b0', '#ffd860', '#f0ae34', '#a4b03a', '#3f6a2c', '#1a2a1c'], (r - .30) / .72); C = C * (1 - .25 * smooth(.05, .5, y))[..., None]; pu = smooth(.44, .39, r); C = mix(C, X('#140a1c'), pu)
    return alive(C, C * (.05 + .22 * smooth(.98, .5, r) * (1 - pu))[..., None], x, y, iris=(.02, -.10, .74), pupil=(.42, .42), top=.27)
for p_, q_, r0, r1 in (((.040, .070, .112), (.082, .072, .070), .006, .013), ((.082, .072, .070), (.112, .050, .000), .013, .009), ((.112, .050, .0), (.112, .022, -.055), .009, .002)): b.cap('head', h(*p_), h(*q_), r0 * H, r1 * H, .020 * H)   # the brow bone slopes outwards
K.freeze(); FULL = K.base
K.loft([(.064, .080), (.072, .135), (.066, .195), (.038, .252), (-.018, .286), (-.074, .288)], [(-.024, .080), (-.026, .140), (-.027, .195), (-.036, .232), (-.058, .262), (-.078, .284)], [.056, .052, .044, .032, .019, .002], 'beak', 'head', ridge=.30, seg=24, n=30); K.loft([(-.020, .080), (-.026, .140), (-.032, .190), (-.044, .226)], [(-.062, .080), (-.064, .140), (-.058, .190), (-.050, .226)], [.047, .041, .028, .004], 'beak', 'jaw', ridge=-.30, seg=18)
K.loft([(.076, .098), (.0845, .125), (.0810, .147), (.0735, .159)], [(-.024, .098), (-.036, .125), (-.035, .147), (-.029, .157)], [.071, .072, .064, .053], 'cere', 'head', ridge=.02, seg=24, n=14)      # the waxy step between skin and beak
K.hard2([h(.0440, .036, .130), h(.0410, .044, .141), h(.0325, .0525, .152)], [.0035, .0078, .0035], 'slit', 'head', n=16, seg=14)      # nostril slits
for J_, d, l in CLAW: K.hard2([J_ - d * .014 + V(0, .003, 0), J_ + d * .028 + V(0, .014, 0), J_ + d * .068 + V(0, .002, 0), J_ + d * .090 - V(0, .024, 0)], [.0185, .0175, .0110, .0012], 'claw', 'bdR', n=9, seg=8)
for i in range(17):   # white brows: loose thin locks, brushed outwards, none like the next
    u = i / 16; x0, z0 = lerp(.044, .104, u) + rn.normal() * .004, lerp(.100, .020, u ** 1.3) + rn.normal() * .004; p, n = K.hit(h(x0, .03, z0), V(.35, 1, .25), .3); K.quill(p - n * .008, V(.70, lerp(.42, .0, u) + rn.normal() * .16, -.60 + rn.normal() * .14), n, H * .150 * (.55 + .75 * np.sin(PI * (.15 + .75 * u))) * rn.uniform(.55, 1.25), H * rn.uniform(.0050, .0078), 'brow', 'head', 'lock', bend=rn.uniform(-.55, -.15), side=rn.normal() * .22, camber=.5, m=8, nx=3)
for i in range(16):   # a few dark bristles on the crown
    a, zz = rn.uniform(.0, .055), rn.uniform(-.13, .045); p, n = K.hit(h(a, .02, zz), V(a * 6, 1, rn.normal() * .1), .3); K.quill(p - n * .003, n + V(rn.normal() * .25, .1, -.75 + rn.normal() * .2), n, H * rn.uniform(.020, .046), H * .0011, 'brist', 'head', 'lance', bend=-.3, side=rn.normal() * .15, camber=.2, m=5, nx=3)
# ------------------------------------------------------------------ in the breast: green threads sink, gold lies below
A_ = TRUNK
def front(x, y):
    z = np.linspace(.345, -.10, 281); f = field(A_, np.c_[np.full(281, x), np.full(281, y), z]); i = np.nonzero(f < 0)[0]; return z[i[0]] if len(i) else 0.
HRT = V(0, 1.002, .235)
gs, gt = np.linspace(-1, 1, 21), np.linspace(-1, 1, 25); G = np.zeros((21, 25, 3))
for i, s_ in enumerate(gs):
    for j, t_ in enumerate(gt): x, y = VC[0] + .222 * s_ * np.sqrt(1 - .45 * t_ * t_), VC[1] + .315 * t_ * np.sqrt(1 - .35 * s_ * s_); G[i, j] = (x, y, front(x, y) + .003)
ex.sheet('glass', G, 'chest', look=V(0, 0, 1))
S = 512; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); gx, gy = xx * 2 - 1, 1 - 2 * yy; rr = np.hypot(gx, gy); hl = np.exp(-(((gx + .46 + .22 * gy ** 2) / .055) ** 2)) * smooth(.75, .1, np.abs(gy - .22)) + .5 * np.exp(-(((gx - .52) / .05) ** 2 + ((gy + .35) / .20) ** 2))
C_ = mix(ramp2(['#2a1a44', '#1a1030'], rr), X('#efe6ff'), np.clip(hl, 0, 1)); ex.picture('glass', C_, C_ * (.35 * hl)[..., None], np.clip(.05 + .50 * smooth(.55, 1.05, rr) + .34 * hl, 0, 1), rough=.35)
# one closed, soft flame: two quiet sheets one behind the other that follow the hollow and nowhere cut the wall, the gold or each other; every edge fades out
S = 768; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); gx, vv = xx * 2 - 1, 1 - yy
from scipy.ndimage import gaussian_filter
def wall(x, y): z = np.linspace(.36, -.12, 385); f = field(K.base, np.c_[np.full(385, x), np.full(385, y), z]); i = np.nonzero(f < 0)[0]; return z[i[0]] if len(i) else 0.
for q, (sd, w_, y0, y1, dz) in enumerate(((3., .150, .955, 1.440, .010), (14., .120, .965, 1.400, .028))):
    G = np.zeros((13, 19, 3)); Zz = np.array([[wall(w_ * a, y) for y in np.linspace(y0, y1, 19)] for a in np.linspace(-1, 1, 13)]); mid = np.median(Zz[4:9, 3:16]); Zz = gaussian_filter(np.minimum(Zz, mid + .05), 1.5)
    for i, a in enumerate(np.linspace(-1, 1, 13)):
        for j, y in enumerate(np.linspace(y0, y1, 19)): G[i, j] = (w_ * a, y, Zz[i, j] + dz)
    ex.sheet(f'sink{q}', G, 'chest', look=V(0, 0, 1), n=V(0, .1, 1), soft=1.)
    w0 = n2(xx * 2.2, vv * 2.2, 1., 3, sd) - .5; tw = gx + .42 * np.sin(vv * 6.2 + sd) * smooth(.05, .6, vv) + .35 * w0; st = n2(tw * 3.2, vv * 1.7 + w0, 1., 3, sd + 9); fi = n2(tw * 9., vv * 2.6, 1., 3, sd + 4); bd = .62 * st + .38 * fi
    wd = pch([0, .10, .30, .55, .80, 1.], [.30, .52, .74, .70, .46, .14])(vv); a = smooth(1., .35, np.abs(gx + .10 * np.sin(vv * 5 + sd) * vv) / wd) * smooth(0, .12, vv) * smooth(.98, .62, vv + .10 * w0); a = a * (1. if q == 0 else smooth(.38, .62, bd)); a = a * smooth(1., .86, np.abs(gx))
    c = ramp2(['#ffb52e', '#ffd34a', '#e6ee4e', '#a6ea3e', '#7ad838', '#58b43a'], vv * .92 + .55 * (bd - .5)); c = c * (.76 + .50 * smooth(.32, .70, bd))[..., None]; ex.picture(f'sink{q}', c.clip(0, 1), (c * (.45 + .55 * smooth(.3, .75, bd))[..., None]).clip(0, 1), np.clip(a, 0, .95), rough=1.)
S = 512; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); gx, gy = xx * 2 - 1, 1 - 2 * yy; rr = np.hypot(gx, gy)
def orb(c, r, name, bone, m=20): a, q = np.linspace(-PI / 2, PI / 2, 14), np.linspace(0, TAU, m + 1); d = np.stack([np.outer(np.cos(a), np.sin(q)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.cos(q))], 2).reshape(-1, 3); ex.mesh(name, V(*c) + d * r * V(1.25, .85, 1), gridf(14, m + 1), np.c_[np.tile(np.linspace(0, 1, m + 1), 14), 1 - np.repeat(np.linspace(0, 1, 14), m + 1)], bone, d, look=d)
orb(HRT, .058, 'gold', 'chest'); c = ramp2(['#ff9a1e', '#ffc23a', '#ffe88a', '#fffbe0'], (1 - yy) * .9 + .25 * (n2(xx * 5, yy * 4) - .5)); ex.picture('gold', c, c * .95, rough=1., double=False)
q = np.linspace(-1, 1, 5); ex.sheet('halo', np.stack([np.stack([HRT + V(x * .19, y * .16, .045) for y in q]) for x in q]), 'chest', look=V(0, 0, 1), n=V(0, 0, 1), soft=1.); c = ramp2(['#fff3b4', '#ffd04a', '#ffa42a'], rr); ex.picture('halo', c, c * .9, .80 * np.clip(1 - rr, 0, 1) ** 1.8, rough=1.)
# ------------------------------------------------------------------ the coat
K.base = TRUNK
def inwin(p, k=1.): return ((p[0] / (VR[0] * k)) ** 2 + ((p[1] - VC[1]) / (VR[1] * k)) ** 2 < 1) and p[2] > .10
for i, y in enumerate(np.linspace(1.62, .77, 14)):
    r = float(np.interp(y, [.77, .98, 1.23, 1.43, 1.60], [.20, .27, .31, .29, .22])); k = max(8, int(PI * r / .072)); o = V(0, y, float(np.interp(y, [.77, 1.03, 1.55], [-.16, .0, -.02])))
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        p, n = K.hit(o, V(np.sin(a), 0, np.cos(a)), .6); mid = np.sin(a) < .03; p[0] *= not mid
        if inwin(p, 1.06) or np.linalg.norm(p - o) > .5: continue
        fr = smooth(1.9, 1.0, a); K.hug(p, V(.25 * np.sin(a) * fr, -1, -.25 * np.sin(a)), n, .215 * J(.08), .062 * J(.06), 'co0' if a < 1.3 else 'co1' if a < 2.2 else 'co2', 'chest' if y > 1.18 else 'spine' if y > .91 else 'hips', 'cov', .004 + .003 * (j % 2), .022, .30, mirror=not mid)
for i, el in enumerate((16, 30, 44, 58, 72, 86)):   # over the hump of the shoulders
    k = max(3, int(PI * .27 * np.cos(rad(el)) / .062)); o = V(0, 1.52, -.075)
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        d = V(np.sin(a) * np.cos(rad(el)), np.sin(rad(el)), np.cos(a) * np.cos(rad(el))); p, n = K.hit(o, d, .5); mid = np.sin(a) < .03; p[0] *= not mid
        if p[2] < (.03 if p[1] > 1.64 else .20): K.hug(p, V(d[0], -.55, d[2] - .25), n, .19 * J(.08), .060, 'co1' if a > 1.3 else 'co0', 'chest', 'cov', .004 + .003 * (j % 2), .020, .30, mirror=not mid)
rim = []
for a in np.linspace(.02, PI, 40): x, y = VR[0] * np.sin(a) * (1 + .16 * np.cos(a)), VC[1] + VR[1] * np.cos(a); rim.append(V(max(x, 0), y, front(x, y) + .002))
K.hard2(rim, [.019] * 40, 'rim', 'chest', n=60, seg=9)      # a soft rim round the vessel, the lapels lie over it
for r_, (kk, L_, w) in enumerate(((1.12, .185, .040), (1.06, .150, .036))):   # lapels: a double row along the edge of the vessel, from the throat to a point below
    for j in range(17):
        a = lerp(.10, PI - .01, min(1, (j + .5 * r_) / 16)); x, y = VR[0] * kk * np.sin(a) * (1 + .16 * np.cos(a)), VC[1] + VR[1] * kk * np.cos(a)
        z = front(x, y); p = V(x, y, z); n = grads(TRUNK, p[None])[0]; out = V(np.sin(a), .75 * np.cos(a), 0); K.hug(p - out * .012, out * .80 + V(0, -.95, 0), n, L_ * J(.05), w, 'lap2' if r_ == 0 else 'lap', 'chest' if y > 1.13 else 'spine', 'lance', .010 + .004 * (j % 2) + .006 * r_, .030, .40, m=9)
for j in range(27):      # small soft feathers that run along the rim and lie over it
    a = lerp(.12, PI - .05, j / 26); x, y = VR[0] * 1.03 * np.sin(a) * (1 + .16 * np.cos(a)), VC[1] + VR[1] * 1.03 * np.cos(a); tx = V(VR[0] * np.cos(a), -VR[1] * np.sin(a), 0); p = V(x, y, front(x, y) + .010); K.hug(p, unit(tx) + V(.10 * np.sin(a), -.25, 0), V(.25 * np.sin(a), 0, 1), .105, .024, 'lap', 'chest' if y > 1.13 else 'spine', 'cov', .012 + .003 * (j % 2), .012, .30, m=7)
K.lay()
for i in range(3):   # tails of the coat
    for j in range(4):
        a = .14 + .26 * j; K.quill(V(.030 + .050 * j, .93 - .045 * i, -.235 - .02 * i + .025 * j), V(.22 * np.sin(a) + .05, -.72, -.62 * np.cos(a)), V(0, .5, -.9), (.84 - .16 * i) * (1 - .10 * j) * J(.05), .062, ('cape', 'cape2', 'cov')[i], 'tail0', 'plume', bend=.10, side=.05, camber=.24, m=15, nx=5)
# ------------------------------------------------------------------ wings: a mourning cape that hangs from high shoulders and opens in front of the breast
AR = np.array([V(.215, 1.590, -.060), V(.560, 1.515, -.070), V(.690, 1.410, .125), V(.640, 1.300, .330)]); AU = [0, .36, .72, 1.]; at = lambda u: np.array([np.interp(u, AU, AR[:, k]) for k in range(3)])
OD = np.array([V(.30, .30, -.90), V(.72, .10, -.68), V(.98, .06, .10), V(.86, .04, .50)]); ou = lambda u: unit(np.array([np.interp(u, [0, .36, .75, 1.], OD[:, k]) for k in range(3)])); di = lambda u: unit(V(0, -1, 0) + ou(u) * V(1, 0, 1) * float(np.interp(u, [0, .4, .8, 1], [.04, .16, .18, .10])) + V(.17, 0, .0) * float(np.interp(u, [0, .13, .16, .28, .46], [0, .0, 1, 1, 0])))
def bn(u):      # every feather hangs stiff on one bone; the innermost stay on the body as shoulder feathers, only the four at the wrist share two bones and close the gap between hand and forearm
    if u < .15: return 'chest'
    if u < .37: return 'waR'
    if u < .64: return 'wbR'
    k = float(np.clip((u - .62) / .22, 0, 1)); return 'wcR' if k > .99 else [('wbR', 1 - k), ('wcR', k)]
FL = lambda u: float(np.interp(u, [0, .36, .72, .9, 1], [.92, 1.02, 1.20, 1.16, .98]))
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', AR[0] * m_); B('wb' + s_, 'wa' + s_, AR[1] * m_); B('wc' + s_, 'wb' + s_, AR[2] * m_)
for (i0, i1), r0, r1, n_ in (((0, 1), .115, .070, 'waR'), ((1, 2), .068, .050, 'wbR'), ((2, 3), .048, .018, 'wcR')): b.cap(n_, AR[i0], AR[i1], r0, r1, .07 if i0 == 0 else .03)
K.freeze(); FULL = K.base
NF = 23
for i in range(NF):
    u = i / (NF - 1); O = ou(u); L_ = FL(u) * (1.0, .88, .96, .82)[i % 4]
    if u > .15: K.quill(at(u) + O * (.012 + .004 * (i % 2)), di(u), O, L_, .078, 'cape' if i % 2 else 'cape2', bn(u), 'plume', bend=.10, side=.03, camber=.30, m=15, nx=5)
    if 3 <= i < NF - 1: u = (i + .5) / (NF - 1); O = ou(u); K.quill(at(u) - O * .020, di(u), -O, FL(u) * (.70, .80)[i % 2], .074, 'linl' if u < .16 or u > .93 else 'lin', 'waR' if u < .2 else bn(u), 'plume', bend=-.08, side=.02, camber=.26, m=13, nx=5)
for rw, (n_, f_, w, off) in enumerate(((17, .50, .070, .034), (16, .33, .064, .052), (15, .20, .056, .066))):
    for i in range(n_): u = lerp(.0, .99, (i + .5 * (rw % 2)) / n_); O = ou(u); (rw or u > .15) and K.quill(at(u) + O * off * lerp(1, .7, u), di(u) + O * .05, O, FL(u) * f_ * J(.05), w, ('cov2', 'cov', 'cov')[rw], bn(u), 'plume', bend=.02, camber=.34, m=9, nx=5)
for i in range(13):
    u = .03 + .95 * i / 12; o = at(u); T = unit(at(min(1, u + .04)) - at(max(0, u - .04))); f1 = unit(-di(u) + T * (di(u) @ T)); f2 = np.cross(T, f1)
    for j in range(7): a = (j - 3 + .5 * (i % 2)) * .58; p, n = K.hit(o, f1 * np.cos(a) + f2 * np.sin(a), .22); ok = np.linalg.norm(p - o) < .17 and n[1] > -.35; ok and K.hug(p, di(u) * .9 + T * .35, n, .15, .052, 'cov', 'chest' if field(TRUNK, p[None])[0] < .030 else [('chest', .52), ('waR', .48)] if u < .26 else bn(u), 'cov', .004 + .002 * (j % 2), .014, .30, m=6, nx=5)
# ------------------------------------------------------------------ trousers
AX = catmull([LEG[0] + V(.01, .02, 0), LEG[1], LEG[2] + V(0, .010, 0), lerp(LEG[2], LEG[3], .60)], 60); AT = unit3(np.gradient(AX, axis=0))
for i in range(12):
    t = .10 + .72 * i / 11; o = AX[int(t * 59)]; T = AT[int(t * 59)]; s0 = unit(V(1, 0, 0) - T * T[0]); s1 = np.cross(T, s0); r = float(np.interp(t, [0, .36, .60, .75, 1], [.14, .105, .068, .052, .044])); k = max(7, int(TAU * r / .060))
    for j in range(k):
        a = TAU * (j + .5 * (i % 2)) / k; p, n = K.hit(o, s0 * np.cos(a) + s1 * np.sin(a), .25)
        if field(TRUNK, p[None])[0] < .012 or np.linalg.norm(p - o) > r * 1.9 or p[0] < .010: continue
        K.hug(p, T + V(0, -.3, -.1), n, .165, .044, 'co0' if n[2] > .1 else 'co1', 'baR' if t < .36 else 'bbR', 'cov', .004 + .003 * (j % 2), .024, .34)
for i in range(34):   # the trousers run out in uneven tips over the foot
    a = TAU * (i * .618 % 1); d = V(np.sin(a), 0, np.cos(a)); y0 = rn.uniform(.285, .370); p = LEG[3] + V(0, y0, -.012 - .10 * (y0 - .1)) + d * .030; K.quill(p, d * rn.uniform(.10, .30) + V(0, -1, .10 * d[2]), d + V(0, .3, 0), rn.uniform(.070, .125) * (1.15 if d[2] > .3 else .9), rn.uniform(.011, .022), 'co0' if i % 2 else 'cov2', 'bcR', 'lance', bend=rn.uniform(.0, .22), side=rn.normal() * .12, camber=.35, m=8, nx=3)
# ------------------------------------------------------------------ the ruff: ivory down round the root of the bare neck, longest in front like a cravat
along_ = lambda C, t: C[int(np.clip(t, 0, 1) * (len(C) - 1))]
nl = catmull([NP[0] - V(0, .04, .05)] + NP[1:], 60)
for i, t in enumerate((.15, .18, .21, .24, .27, .30, .33, .36)):
    nk = 34 - 2 * i
    for j in range(nk):
        a = PI * (j + rn.uniform(.1, .9)) / nk; p, T, n = K.aim(nl, t + rn.normal() * .010, a); fr = smooth(1.7, PI, a)
        if np.linalg.norm(p - along_(nl, t)) > .19: continue
        K.quill(p - n * .012, -T * .8 + n * (.60 - .22 * fr + rn.normal() * .16) + V(rn.normal() * .12, -.40 * fr, 0), n, lerp(.165, .300, fr) * rn.uniform(.50, 1.30), rn.uniform(.0085, .0150), 'ruff', 'neck', 'lock', bend=rn.uniform(-.50, -.10), camber=.5, side=rn.normal() * .26, m=8, nx=3)
K.lay()
# ------------------------------------------------------------------ the collar: standing smoke, brushed and high, dark behind the head, pale green above, and thinning into nothing
FC = ['#130b1e', '#1f1a30', '#33503c', '#5f9a4c', '#9ad070', '#cdefa4', '#eefbd6']; S = 768; v_ = 1 - np.mgrid[0:S, 0:S][0] / (S - 1.); u_ = np.mgrid[0:S, 0:S][1] / (S - 1.)
for i in range(3):
    sd = 3. + 7 * i; w0 = n2(u_ * 3, v_ * 2., 1., 3, sd) - .5; w1 = n2(u_ * 6 + 2, v_ * 4., 1., 3, sd + 3) - .5; uu, vv = u_ + .14 * w0 + .05 * w1, v_ + .16 * w1; st = n2(uu * 11, vv * 2.6, 1., 4, sd + 9); br = n2(uu * 5, vv * 1.6, 1., 3, sd + 4)
    a = smooth(1.02 - .04 * i, .58, v_ + .95 * (br - .5) + .40 * (st - .5)) ** 1.35; a = a * lerp(1., .35 + 1.2 * st, smooth(.1, .6, v_)); a = np.clip(a * .95, 0, .95) * smooth(0, .20, u_ + .10 * w0) * smooth(1, .80, u_ + .10 * w0) * smooth(0, .06, u_) * smooth(1, .94, u_); a = a * smooth(.0, .12, a)
    c = ramp2(FC, v_ * 1.55 - .04 + .30 * (st - .5) + .20 * (br - .5)); c = c * (.80 + .42 * st)[..., None]; ex.picture(f'fume{i}', c, c * (.12 + .34 * smooth(.2, .7, v_))[..., None], a, rough=1.)
def collar(rx, rz, ht, fl, amax, name, seed):
    a = np.linspace(-amax, amax, 61); v = np.linspace(0, 1, 17); G = np.zeros((61, 17, 3))
    for i, q in enumerate(a):
        k = abs(q); hh = ht * float(np.interp(k, [0, .5, 1.0, 1.5, 2.0, 2.5], [.92, 1.0, 1.14, 1.18, .95, .50])); kk = min(k, 1.05) + .10 * max(0, k - 1.05); ex_ = max(0, k - 1.05); d = V(np.sin(kk) * np.sign(q), 0, -np.cos(kk)); o = V(d[0] * rx + np.sign(q) * ex_ * .15, 1.575 - .13 * float(smooth(1.1, 2.5, k)), -.02 + d[2] * rz + .05 * ex_ ** 2)
        G[i] = o + d * (fl * (.55 * v + .45 * v ** 2.5) + .012 * np.sin(q * 9 + seed) * v)[:, None] + V(0, 1, 0) * (hh * (v - .10 * v ** 4))[:, None]
    ex.sheet(name, G, 'veil0', n=V(0, .5, .85), soft=.6)
for i in range(3):   # a wisp of fume: strands that part and drift; nothing has an outline, the end is only thinner and thinner
    w0 = n2(u_ * 1.3, v_ * 2.0, 1., 3, 80 + i * 5) - .5; w1 = n2(u_ * 3., v_ * 4.5, 1., 3, 60 + i * 5) - .5; x = (u_ - .5) * 2 + (.75 * w0 + .30 * w1) * smooth(0, .5, v_); st = n2(x * 2.2 + 1.2 * w1, v_ * 1.5, 1., 4, 90 + i * 3); e0 = np.exp(-(np.abs(x) / (.46 - .10 * v_)) ** 2.4); a = e0 * smooth(.98, .18, v_ + .22 * (st - .5)) ** 2. * lerp(1., .30 + 1.5 * st, smooth(.05, .6, v_)) * 1.25; a = a * smooth(0, .16, u_) * smooth(1, .84, u_) * smooth(.96, .84, v_) * smooth(.0, .06, v_)
    c = ramp2(['#170d22', '#2a2438', '#4c6848', '#86ae68', '#b8dc90', '#cfe8b0', '#bcd2a2'], v_ * 1.30 + .06 + .34 * (st - .5)); c = c * (.80 + .40 * st)[..., None]; ex.picture(f'fume{i}', c, c * (.12 + .42 * smooth(.15, .45, v_) * smooth(1., .55, v_))[..., None], np.clip(a, 0, .92), rough=1.)
for i, (x, z, ht, dx, dz, w, cu) in enumerate(((.02, -.225, .92, .10, -.16, .26, .16), (.165, -.185, .98, .05, -.15, .20, -.15), (-.160, -.190, 1.00, -.16, -.15, .26, -.20), (.300, -.060, .74, .56, -.08, .21, .20), (-.275, -.070, .74, -.30, -.08, .25, .14), (.330, -.045, .40, .50, .00, .13, .16), (-.320, -.045, .50, -.36, .00, .15, -.20))):
    dz = dz * 2.3 - .06; w = w * .90; sg = np.sign(x); o = V(x, 1.545 - .05 * (abs(x) > .3), z)
    ht_ = lambda k: 1.545 + ht * np.tile(np.linspace(0, 1, 26), 9) * k; vb = lambda y: [('veil0', smooth(2.00, 1.72, y)), ('veil1', smooth(1.72, 2.00, y) * smooth(2.30, 2.02, y)), ('veil2', smooth(2.02, 2.30, y))]
    for q in range(2): p_ = V(-.03 * sg, .0, -.045) * q; k = 1 - .20 * q; m_ = 1 - 1.6 * q; ex.ribbon(f'fume{(i + q) % 3}', [o + p_, o + p_ + V(dx * .30 - cu * .25 * m_, ht * .30, dz * .5), o + p_ + V(dx * .60 - cu * .10 * m_, ht * .62 * k, dz * .9), o + p_ + V(dx * .85 + cu * .55 * m_, ht * .88 * k, dz), o + p_ + V(dx * .85 + cu * 1.35 * m_, ht * .98 * k, dz * .9)], [w * .9, w * 1.15, w * 1.1, w * .95, w * .7], vb(ht_(k)), side=unit(V(.95, 0, -.30 * sg)), nx=9, m=26, u=(.03, .97), v=(.03, .96), curl=.32 * (1 - 2 * q), n=V(0, .5, .85), soft=.6)
for r_, (el, L_, n_) in enumerate(((.75, .30, 11), (.35, .25, 12))):      # the collar itself: long dark feathers that stand up behind the head, the fume rises out of them
    for j in range(n_ + 1):
        a = 2.15 * j / n_; d = V(np.sin(a), 0, -np.cos(a)); K.quill(V(d[0] * .245, 1.555 - .05 * a / 2, -.03 + d[2] * .205), d * (.45 + .30 * r_) + V(0, 1, 0), -d + V(0, .4, 0), L_ * J(.10) * (1 - .10 * a), .058, 'cape2' if r_ == 0 else 'lap2', 'chest', 'plume', bend=.12, camber=.35, m=10, nx=5, mirror=j > 0)
# ------------------------------------------------------------------ skin
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); fine = noise3(P, 80., 3) - .5; big = noise3(P, 6., 3) - .5; c = ramp(['#120b1c', '#241736', '#3a2856'], np.clip(.5 + .4 * N[:, 1] + .4 * big, 0, 1)); hm = .001 * fine; ro = np.full(n, .8); em = np.zeros((n, 3)); x, y, z = q.T
    d = field(TRUNK, P); ins = smooth(-.004, -.016, d) * (P[:, 2] > .02) * (np.linalg.norm((P - VC) / VR, axis=1) < 1.15)      # inside the vessel: dark, lit from below by gold and from above by green
    gl = np.exp(-(np.linalg.norm((P - HRT) * V(1, .9, 1), axis=1) / .15) ** 1.6); gr = np.exp(-(np.linalg.norm((P - V(0, 1.37, .2)) * V(1, .8, 1), axis=1) / .16) ** 2); cv = mix(np.tile(X('#100820'), (n, 1)), X('#c87a1e'), .75 * gl); cv = mix(cv, X('#3f7a22'), .55 * gr); c = mix(c, cv, ins); em = em + (X('#ffa62a') * (.55 * gl)[:, None] + X('#6ab82a') * (.20 * gr)[:, None]) * ins[:, None]
    t_, dn = kit.seg_d(A, NP[1], NP[3]); hd = np.maximum(smooth(.34, .29, np.linalg.norm(q, axis=1)) * smooth(-.24, -.18, z), smooth(.17, .15, dn) * (P[:, 2] > .16) * (P[:, 1] > 1.50))
    pt, po = pebbles(P, .0088, on=hd > .01); from scipy.spatial import cKDTree
    fc = ramp(['#62735a', '#7f9468', '#9db372', '#b4c86c', '#a8c25c'], np.clip(.40 + .20 * N[:, 1] + 1.3 * (y - .01) + .34 * big + .55 * smooth(.02, -.16, z), 0, 1)); fc = mix(fc, X('#8f9c86'), .45 * smooth(.02, -.07, y) * smooth(-.10, .02, z)); wr = np.abs(noise3(P * V(1.2, 1.2, 4.5), 9., 3) - .5) * 2; wk = smooth(.10, .0, wr) * smooth(.02, -.08, z) * .6
    rg = np.concatenate([catmull(q, 40) for q in RINGS]); dr = cKDTree(rg).query(A)[0]; nk = smooth(.13, .10, dn) * smooth(-.10, -.16, z); cr = nk * smooth(.006, .020, dr); fc = fc * (1 - .20 * wk - .50 * cr + .12 * fine)[:, None]; fc = fc * (.80 + .20 * pt + .16 * (po - .5))[:, None]; hm = hm + (.0014 * smooth(0, 1, pt) - .0016 * wk) * hd; c = mix(c, fc, hd); em = em * (1 - hd)[:, None] + fc * (.04 * hd)[:, None]
    bk = np.exp(-(((z - .066 + .012 * np.sin(y * 60)) / .006) ** 2)) + np.exp(-(((z - .050 + .010 * np.sin(y * 48 + 1)) / .005) ** 2)); bk = np.clip(bk, 0, 1) * hd * (np.abs(y - .02) < .06); hm = hm - .0024 * bk; c = mix(c, c * .70, .8 * bk)      # soft folds where the beak begins
    ce = smooth(.074, .095, z) * hd; c = mix(c, X('#b9ba84'), .6 * ce); cw = smooth(.104, .116, z) * smooth(-.040, -.030, y) * hd; c = mix(c, X('#d2cc98'), cw); hm = hm * (1 - cw)      # a soft cere
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; u2, vv = D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z']; r2 = np.hypot(u2, vv); f_ = D @ ey['d'] > .40 * ey['R']; sh = np.exp(-(np.hypot(u2 / 1.75, (vv + .05) / 1.35)) ** 3) * hd * (D @ ey['d'] > 0); ew = r2 * .30 + .03 * big + .010 * np.sin(np.arctan2(vv, u2) * 3); wf = np.exp(-(((ew - .400) / .022) ** 2)) + .8 * np.exp(-(((ew - .485) / .020) ** 2)) + .6 * np.exp(-(((ew - .565) / .018) ** 2)); wf = wf * hd * (D @ ey['d'] > 0) * lerp(.35, 1., smooth(.2, -.5, vv)); hm = hm - .0030 * wf; c = mix(c, X('#4d5c46'), .42 * sh); c = mix(c, c * .66, np.clip(.8 * wf, 0, 1)); ld = smooth(1.15, .8, g / (.0105 * H)) * smooth(1.26, 1.10, r2) * f_; c = mix(c, mix(X('#9cb878'), X('#5c7850'), smooth(-.4, .2, vv)), ld); iv = poly(u2, vv, ey['shape']); c = mix(c, X('#1c1028'), smooth(.016, .004, iv) * ld * lerp(.30, .85, smooth(-.35, .0, vv)))
    lg = smooth(.27, .22, A[:, 1]) * (A[:, 0] < .4); sc = np.zeros(n); yl = ramp(['#5c4678', '#8c76a6', '#c6b4d2'], np.clip(.5 + .4 * N[:, 1] + .4 * big, 0, 1))
    for a_, e_ in TOES: tt, dd = kit.seg_d(A, a_, e_); ln = np.linalg.norm(e_ - a_); s_ = np.abs((tt * ln / .028) % 1 - .5) * 2; sc = np.maximum(sc, smooth(.78, .98, s_) * smooth(.040, .032, dd) * (N[:, 1] > .1) * (A[:, 1] < .11))
    fp, fo = pebbles(P, .013, 5, lg > .01)
    c = mix(c, yl * (1 - .35 * sc)[:, None] * (.72 + .28 * fp + .14 * (fo - .5))[:, None], lg); hm = lerp(hm, -.0022 * sc + .0016 * fp, lg); return c, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ the bow
K.pose = dict(chest=[.10, .0, 0], neck=[.03, .08, 0], neck1=[.03, .10, 0], head=[.02, .14, -.06], baR=[.12, 0, .05], bbR=[-.12, 0, 0], baL=[-.20, 0, -.05], bbL=[.20, 0, 0])
Lx = V(-1, 1, 1); s0, s1, s2 = [AR[i + 1] - AR[i] for i in range(3)]; f0, f1, f2 = di(.18), di(.54), di(.9); RC = euR(K.pose['chest'])
carry(K, [('waL', s0 * Lx, f0 * Lx, V(-.74, -.60, .14), V(-.10, -.8, -.40)), ('wbL', s1 * Lx, f1 * Lx, V(-.30, -.30, .85), V(-.34, -1., .02)), ('wcL', s2 * Lx, f2 * Lx, V(.30, -.12, .85), V(-.22, -1., .16))], RC)      # one half of the cape held to the breast
carry(K, [('waR', s0, f0, V(.86, -.36, -.02), V(.10, -1., -.20)), ('wbR', s1, f1, V(.74, -.30, .16), V(.24, -1., -.04)), ('wcR', s2, f2, V(.74, -.42, .24), V(.42, -1., .06))], RC)      # the other swept aside, as one does with a coat when one bows
K.vanes(); ex.done()
from wonder import wonder
wonder(K, shed=[K.m_region(0, (.12, 1.66, -.16), (.30, .20, .20))], into='smoke', trace='none', power=(0, 1.05, .30), reach=.40, colors=['#24103c', '#8fd63a', '#ffd85a'])
K.save(res=.0066, tris=30000, head_tex=2.0)
