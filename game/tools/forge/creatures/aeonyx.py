"""AEONYX, the First Ring. The oldest being there is, and the last one you meet.

One idea: the first animal, from which every other animal was cut, so everything about it bends around the place where its middle used to be.
  the hole      its chest IS a ring: two shoulders, a breastbone and a spine that part and close again round an empty circle you can see the sky through.
                The inside is still warm. That is the part it gave away last, and it became people.
  the twelve    twelve pieces, each curved like the ring it was cut from, blunt where the cut went through, thin where they tore. The cut faces show
                what was inside: one class each. They hang in the air round the hole, in the order it cut them, open at the top, six on each side.
  the scars     on the breast, one thin line in the colour of each piece, exactly where that piece came out.
  the crown     twelve slender horns, six on each side, opened like a rising sun. Grown, not worn: ivory with yearly rings.
  the wings     twelve great feathers, six on each wing. Dusk behind the pale breast, so that the empty ring reads from far away.
  the body      two long forelegs that stand like pillars, four toes with small hooves (the foot from which paw, hoof and hand all came), and instead
                of hind legs one long tail that lies round it on the ground: the largest ring of all.
  the face      long, narrow, calm: something of deer, of hound and of heron. Heavy lids. The eye is a thin ring of gold in the dark. One dusk line runs
                down from it, as it does on a cheetah; on this face it looks like the mark of an old tear.
Traces: fire in the warm rim, water in the tail fluke, ice in the clear horn tips, earth in the hooves, leaf in the branching crown, magic in the ring eyes,
sky in the wings, electric in the fine forked lines, fairy in the plumes of the brow, poison in the serpent's tail, light in the mane, dark in the night on its back.
Motif: the open ring. Eye, crown, chest, the twelve, wings, tail. Colour: 60 moonstone and ivory, 30 dusk blue, 10 light.

STAGE is the phase here, not the age: 1 The Circle (asleep, closed), 2 The Twelve (parts spread, each awake), 3 The Whole (everything home)."""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import plans; PHASE = plans.STAGE; plans.STAGE = 3  # the body has the same size in all three phases
from plans import *
GLOW = '#8fa0dc'; K = Beast('aeonyx'); b = K.b; X = hexc; pi = np.pi; ph = lambda a, c, d: (a, c, d)[PHASE - 1]
CLS = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'poison', 'light', 'dark']
MAIN = dict(fire='#ff5a1c', water='#1d8fd6', ice='#86d6ff', earth='#b0733a', leaf='#4cae35', magic='#8a4aff', sky='#78b6ff', electric='#ffcf1f', fairy='#ff78b8', dark='#4b43bf', light='#ffb52e', poison='#8fcf16')
HOT = dict(fire='#ffc05a', water='#a8f0ff', ice='#f0fbff', earth='#ffd592', leaf='#d6ff86', magic='#d9b0ff', sky='#f2f9ff', electric='#fff6b4', fairy='#ffe0ee', dark='#a9a4ff', light='#fff3cf', poison='#e8ff8c')
DEEP = dict(fire='#a3160a', water='#0a4690', ice='#3b7fd0', earth='#5d4028', leaf='#1d6330', magic='#3c1aa8', sky='#3d78cf', electric='#2b2d92', fairy='#c43c8e', dark='#15103c', light='#c9690e', poison='#521a94')
MOON, PEARL, IVORY, WARM, DUSK, NIGHT = '#ced7e9', '#e4e7f0', '#ebddbf', '#ffe2a6', '#3a4878', '#1b2347'
# ------------------------------------------------------------------ the ring of the chest: its own little space
C0 = V(0, 1.92, .06); TILT = np.radians(9); U_, F_ = V(0, np.cos(TILT), -np.sin(TILT)), V(0, np.sin(TILT), np.cos(TILT)); X_ = V(1, 0, 0); RM = .520; RS = .565; AN = [(-75 + 30. * (i % 6)) if i < 6 else 180 - (-75 + 30. * (i % 6)) for i in range(12)]  # RS, AN: where on the ring the twelve were cut out
def rg(a, r=RM, d=0.): a = np.radians(a); return C0 + (X_ * np.cos(a) + U_ * np.sin(a)) * r + F_ * d
def rc(P): q = P - C0; x, u, d = q @ X_, q @ U_, q @ F_; return np.hypot(x, u), np.degrees(np.arctan2(u, x)), d  # radius, angle, depth
# ------------------------------------------------------------------ bones
H = 1.18; K.H, K.S, K.L, K.leg = H, 1.60, .4, 1.6; B = b.bone
NB = rg(90, .54, -.03); NK = [lerp(NB, V(0, 2.80, -.20), .42), V(0, 2.80, -.20), V(0, 3.12, -.20), V(0, 3.37, .00)]; K.nk = NK; K.nb = NK[0]; K.hc = V(0, 3.55, .27)
WS = [rg(-90, .52, -.08), V(0, 1.06, -.26), V(0, .64, -.58), V(0, .31, -.98)]; NT = 14; TL = 5.3
tz = np.linspace(0, 1, NT + 1); TP = [V(0, np.interp(t, [0, .10, 1], [.31, .205, .045]), -.98 - t * TL) for t in tz]; TR = lambda t: np.interp(t, [0, .12, .4, .75, 1], [.225, .205, .155, .085, .030]); K.tail = TP
B('root', None, [0, 0, 0]); B('hips', 'root', WS[2]); B('spine', 'hips', WS[1]); B('chest', 'spine', C0 - V(0, .40, .05)); p_ = 'chest'
for i, q in enumerate(('neck', 'neck1', 'neck2')): p_ = B(q, p_, NK[i])
B('head', p_, K.hc + V(0, -.06, -.17) * H); B('jaw', 'head', K.hc + V(0, -.11, .02) * H); p_ = 'hips'
for i in range(NT): p_ = B(f'tail{i}', p_, TP[i])
# ------------------------------------------------------------------ body: a ring that opens into two shoulders
A = np.linspace(-90, 90, 13); tube = np.interp(A, [-90, -55, -15, 25, 60, 90], [.135, .130, .150, .155, .140, .145])
for i in range(12): b.slab('chest', rg(A[i]), rg(A[i + 1]), tube[i], tube[i + 1], F_, .98, .07)
b.ell('chest', rg(4, .66, -.09), [.110, .215, .125], .08, rot(-6, 0, -8)); b.ell('chest', rg(50, .60, -.10), [.120, .110, .110], .08); b.ell('chest', rg(-46, .56, .0), [.095, .150, .120], .07, rot(0, 0, 40))  # shoulder, trapezius, breast
b.ell('chest', rg(-90, .56, -.05), [.150, .090, .135], .09); b.chain(['spine', 'spine', 'hips'], WS, [.165, .190, .220, .225], .12)
b.cap('chest', NB, NK[0], .205, .188, .16); b.cap('neck', NK[0], NK[1], .188, .168, .05); b.cap('neck1', NK[1], NK[2], .168, .146, .08); b.cap('neck2', NK[2], NK[3], .146, .134, .07); b.cap('neck2', NK[3], K.hc + V(0, -.02, -.08) * H, .134, .125, .06)
for i in range(NT): b.cap(f'tail{i}', TP[i], TP[i + 1], TR(tz[i]), TR(tz[i + 1]), .06)
b.ell('chest', C0 + F_ * .275, V(.665, .665, .265), .03, np.stack([X_, U_, F_], 1), -1); b.ell('chest', C0, V(.392, .392, 1.2), .035, np.stack([X_, U_, F_], 1), -1)  # the empty middle
# ------------------------------------------------------------------ the pillars
LG = [rg(-3, .66, -.10), V(.715, 1.27, -.18), V(.645, .70, .030), V(.615, .165, -.01)]
K.pair('fa', 'chest', LG[0]); K.pair('fb', 'fa', LG[1]); K.pair('fc', 'fb', LG[2])
b.cap('faR', LG[0], LG[1], .125, .100, .08); b.ell('faR', lerp(LG[0], LG[1], .42) + V(.018, 0, -.03), [.115, .240, .160], .06, rot(-8, 0, -6)); b.ell('faR', lerp(LG[0], LG[1], .66) + V(0, 0, .060), [.080, .190, .080], .05, rot(-8))
b.ell('fbR', LG[1] + V(.004, .0, -.040), [.080, .085, .085], .04); b.cap('fbR', LG[1], LG[2], .096, .060, .06); b.ell('fbR', lerp(LG[1], LG[2], .30) + V(.012, 0, .014), [.096, .200, .112], .06, rot(-14)); b.ell('fcR', LG[2] + V(0, .01, .006), [.063, .090, .068], .05)
b.cap('fcR', LG[2], LG[3], .056, .056, .05); b.cap('fcR', LG[2] + V(0, -.04, -.034), LG[3] + V(0, .05, -.046), .024, .024, .03); b.ell('fcR', LG[3], [.066, .060, .070], .03)
def foot(bone, j, k=1.):
    """Four toes on a short pad, each ending in its own small hoof."""
    c = V(j[0], .075 * k, j[2] + .050 * k); b.cap(bone, j, c, .054 * k, .062 * k, .03); b.ell(bone, c + V(0, -.018, .004), V(.082, .050, .088) * k, .03)
    for i in range(4):
        a = (i - 1.5) / 1.5; s_ = 1.10 if abs(a) < .5 else .92; d = unit(V(a * .52, 0, 1.)); p = c + V(a * .060, -.008, .036 - .022 * abs(a)) * k; q = p + d * .112 * k * s_ + V(0, -.030, 0) * k; b.cap(bone, p, q, .033 * k * s_, .025 * k * s_, .010); e = q + d * .004 * k   # a knuckled toe, then a small pointed hoof
        K.hard2([e + V(0, .020, -.012) * k, e + d * .022 * k + V(0, .006, 0) * k, e + d * .058 * k + V(0, -.020, 0) * k, e + d * .088 * k - V(0, .036, 0) * k], np.array([.026, .031, .025, .004]) * k * s_, 'hoof', bone, n=10, seg=12, up=(1, 0, 0))
# ------------------------------------------------------------------ colours of added parts
SH = dict(great=([0, .06, .25, .58, .80, .92, .975, 1], [.20, .42, .82, 1., .80, .48, .24, .01]), cov=([0, .15, .5, .8, .93, 1], [.4, .8, 1., .8, .5, .05])); SH['fluke'] = ([0, .10, .32, .62, .86, 1], [.22, .62, 1., .72, .32, .01]); SH['lockf'] = ([0, .12, .35, .65, .88, 1], [.30, .72, 1., .78, .34, .02]); K.SHAPES = dict(K.SHAPES, **SH)
K.pal('hoof', ['#1b2347', '#4a5684', '#b9a98c', '#f0e2c4'], rough=.45); K.pal('horn', ['#7d7690', '#d9c7a4', '#f4e9d0', '#ffffff'], rings=13, rough=.5); K.pal('mane', ['#a98c5c', '#dcc391', '#eedfba', '#f8f0dc'], rib='#c09f62', barbs=.35, rough=.7); K.pal('mane2', ['#7484b6', '#b3c1df', '#e2e3e4', '#f5f2ea'], rib='#d3bf92', barbs=.35, rough=.7)
K.pal('plume', ['#f0dfba', '#fbf4e4', '#ffffff'], rough=.7); K.pal('ruff', ['#7f90c0', '#ccd6ea', '#f3f0e8'], rib='#d8c598', barbs=.22, rim='#ffffff', rimw=.08, rough=.66); K.pal('ruff2', ['#1b2347', '#33406f', '#6b7db4', '#b8c5e4'], rib='#8fa0d0', barbs=.25, rim='#c4cfe9', rimw=.08, rough=.66); K.pal('beard', ['#d9dfee', '#f7efdc', '#ffffff'], rough=.7); K.pal('petal', ['#5a6796', '#aab7d8', '#eef1f8', '#ffffff'], rim='#ffffff', rimw=.10, rough=.62); K.pal('petal2', ['#8f9cc4', '#dfe5f2', '#fbf6ea'], rim='#ffffff', rimw=.10, rough=.62)
K.pal('wreath3', ['#5a6ba5', '#aebddd', '#e6e4de', '#f7f3ea'], rib='#d3bf92', barbs=.22, rim='#ffffff', rimw=.08, rough=.66); K.pal('wreath4', ['#8797c4', '#c5d0e6', '#e8e6df', '#f7f3ea'], rib='#d3bf92', barbs=.22, rim='#ffffff', rimw=.08, rough=.66); K.pal('wreath', ['#a08763', '#dcc597', '#efe2c4', '#f8f1e0'], rib='#c2a56e', barbs=.22, rim='#ffffff', rimw=.08, rough=.66); K.pal('wreath2', ['#1b2347', '#33427a', '#7f92c6', '#dfe6f4'], rib='#a9b8dc', barbs=.3, rim='#eef2fa', rimw=.08, rough=.66); K.pal('back', ['#1b2347', '#2c3868', '#56669c', '#a9b8dc'], rib='#7f90c4', rough=.6); K.pal('great', ['#222c58', '#33427a', '#7f92c6', '#d3ddf0', '#fbfaf6'], barbs=.45, rim='#f4f1ea', rimw=.05, rough=.6); K.pal('sec', ['#222c58', '#3a4a84', '#8fa2d2', '#dfe6f4'], barbs=.40, rib='#e9dfc6', rough=.6); K.pal('cov', ['#1b2347', '#2c3868', '#5b6ca6'], barbs=.3, rib='#8fa0d0', rim='#8c9dcc', rimw=.08, rough=.62); K.pal('cov2', ['#2c3868', '#5b6ca6', '#b4c2e2'], barbs=.3, rib='#dfe4f2', rim='#e4e9f5', rimw=.08, rough=.62); K.pal('bone', ['#33406f', '#4a5a90', '#33406f'], rough=.65); K.pal('fluke', ['#1b2347', '#2f3d74', '#6f82ba', '#cfd9ee'], rib='#a9b8dc', rim='#f4f1ea', rimw=.06, barbs=.4, rough=.55)
for i in range(6): K.pal(f'great{i}', ['#222c58', '#33427a', '#7f92c6', '#d3ddf0', '#fbfaf6'], barbs=.45, rim='#f4f1ea', rimw=.05, rough=.6); K.pal(f'horn{i}', MOON)
GL = [1.36, 1.46, 1.48, 1.40, 1.26, 1.06]
for c_ in CLS: K.pal('piece_' + c_, MOON); K.pal('cut_' + c_, MAIN[c_])
foot('fcR', LG[3], 1.36)
# ------------------------------------------------------------------ the face: a long quiet mask, high at the brow, fine at the nose
h, c, e = K.h, K._c, K._e; K.nz = .62
e('head', (0, .028, -.050), (.142, .150, .200), .06); e('head', (0, .088, .070), (.098, .066, .160), .08)                                      # skull, brow
c('head', (0, .048, .12), (0, -.044, .530), .068, .032, .08); b.slab('head', h(0, .088, .15), h(0, -.010, .540), .042 * H, .020 * H, V(0, .97, .24), .42, .045 * H)   # muzzle, and the flat high bridge along it
c('head', (.018, -.062, .28), (.010, -.078, .545), .044, .029, .05); e('head', (0, -.046, .570), (.033, .028, .030), .030)                    # upper lip, nose
e('head', (.080, -.062, .015), (.056, .108, .140), .06); e('head', (.092, .030, .178), (.052, .060, .074), .045)                             # cheek; the round orbit, set wide so that both eyes meet you
c('head', (.112, -.040, .120), (.044, -.056, .370), .020, .012, .06); c('head', (.036, .100, .225), (.142, .080, .080), .014, .024, .045)     # the long cheekbone, brow ridge
c('jaw', (0, -.122, .02), (0, -.136, .455), .064, .030, .05); e('jaw', (0, -.138, .492), (.030, .024, .046), .03); b.cut('head', h(.104, -.112, .235), V(.026, .034, .080) * H, .040 * H)
b.cut('head', h(.029, -.038, .588), V(.008, .013, .024) * H, .007 * H, rot(20, 34, 30)); K.mouth(-.118, .26, .64, .0038, .2, 5.); K.nos = []
K.ear((.118, .050, -.110), (.360, .050, -.400), .064, face=(.45, .15, 1), flat=.32, inner=.64)
EYE = [(-1.12, -.26), (-.70, .16), (-.14, .28), (.46, .19), (1.04, -.07), (.86, -.23), (.42, -.41), (-.18, -.47), (-.74, -.40)]
if PHASE == 1: EYE = [(x, y if y < -.1 or abs(x) > 1 else y * .30 - .10) for x, y in EYE]  # heavy with sleep
K.decal((.112, .030, .222), (.62, .03, .78), .104, EYE, -3, .016, dict(lash='#10162e', edge=.12))
import hero
def ring_eye(x, y, shape, base=hero.eye_paint, lash='#10162e', edge=.12, **k):
    """The night inside a thin ring of gold."""
    ix, iy, R0 = .03, -.03, .37; c, e = base(x, y, shape, top=lash, low=lash, pupil=lash, lash=lash, slit=0, iris=(ix, iy, R0), edge=edge, glow=0., spark=0.); ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); r = np.hypot(x - ix, y - iy)
    lidv = ph(.55, 1., 1.15); C = mix(X('#1a2350'), X('#51639f'), smooth(.25, -.45, y)); C = mix(C, X('#0a0e22'), smooth(R0 + .02, R0 - .10, r)); C = mix(C, X('#273468'), smooth(.10, -.34, y - iy) * (r < R0) * .75); rg_ = np.exp(-(np.abs(r - R0) / .052) ** 3); gold = mix(X('#dcae62'), X('#fff4d2'), smooth(.30, -.30, y - iy)); C = mix(C, gold, rg_); halo = np.exp(-((r - R0) / .13) ** 2) * .35; C = C + gold * halo[..., None] * .5; E = gold * ((rg_ + halo * .6) * lidv)[..., None]
    for sx, sy, sr in ((.10, -.16, .017), (-.09, -.20, .012), (.19, -.02, .012), (.0, -.27, .010), (-.17, -.08, .010)): a = smooth(sr * 1.5, sr * .6, np.hypot(x - ix - sx, y - iy - sy)); C = mix(C, V(1, .97, .9), a); E = E + V(1, .97, .9) * a[..., None] * .8
    for sx, sy, a_, b_ in ((-.12, .13, .056, .046), (.16, -.19, .024, .018)): a = smooth(1.15, .85, np.hypot((x - ix - sx) / a_, (y - iy - sy) / b_)); C = mix(C, V(1, 1, 1), a); E = mix(E, V(.9, .9, .9), a)
    sh = smooth(.02, .30, y) * .5; C = C * (1 - sh)[..., None]; return np.dstack([mix(c[..., :3], C, ins), c[..., 3:]]), E * ins[..., None]
hero.eye_paint = ring_eye
for i in range(6): a = AN[i]; O = unit(rg(a, 1.) - rg(a, 0.)); b.cut('chest', rg(a, RS - .035, .118), V(.040, .112, .040), .016, np.stack([O, unit(np.cross(F_, O)), F_], 1))
K.freeze(); K.nline = catmull([rg(90, .40)] + NK[1:] + [K.hc], 60)
# ------------------------------------------------------------------ one feather, laid along the skin
def quill(p, d, n, L_, w, pal, bone, shape='cov', bend=-.10, side=0., fold=-.22, two=False, mirror=True, m=8, wave=0., tip=1.):
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); tt, ww = K.SHAPES[shape]; t = 1 - (1 - np.linspace(0, 1, m)) ** tip; W = PchipInterpolator(tt, ww)(t) * w; C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2 + wave * L_ * np.sin(t * 5.2) * t)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = unit3(q - T * (T @ q)[:, None]); Nn = np.cross(Q, T); Nn = Nn * np.sign((Nn @ n).sum() + 1e-9); x = np.linspace(-1, 1, 5); v, f, sv, xv = [], [], [], []
    for g in ((1, -1) if two else (1,)):
        o = len(v) * m
        for a in x: v.append(C + Q * (W * a)[:, None] + Nn * (fold * W * abs(a) ** 1.5 + g * .0035 * (1.02 - abs(a)))[:, None]); sv.append(t); xv.append(np.full(m, abs(a)))
        for i in range(4):
            for j in range(m - 1): a, b_ = o + i * m + j, o + (i + 1) * m + j; f += [[a, b_, a + 1], [b_, b_ + 1, a + 1]] if g > 0 else [[a, a + 1, b_], [b_, a + 1, b_ + 1]]
    v = np.concatenate(v); f = np.array(f); e_ = v[f[m]]; f = f if np.cross(e_[1] - e_[0], e_[2] - e_[0]) @ n > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.concatenate(sv) * .999 + 2 * K.T(pal), np.concatenate(xv)]), 8, bone, mirror))
def lay(o, dr, d, L_, w, pal, bone, lift=.10, far=.6, **k):
    """Find the skin from o towards dr and lay a feather on it that runs along d."""
    p, n = K.hit(V(*o), V(*dr), far); d = unit(V(*d)); d = unit(d - n * np.dot(d, n)) + n * lift; mid = abs(o[0]) < 1e-6 and abs(dr[0]) < 1e-6
    if mid: p[0] = 0; n = unit(n * V(0, 1, 1)); d = d * V(0, 1, 1)
    if bone in ('neck', 'chest'):  # nothing hangs into the empty middle
        if rc(p)[0] < .655 and rc(p)[2] > -.12: return
        for _ in range(9):
            tip = p + unit(d) * L_ + n * k.get('bend', -.1) * L_
            if min(rc(tip)[0], rc(lerp(p, tip, .7))[0]) > .60: break
            L_ *= .86
        if L_ < .10: return
    quill(p - n * .007 - unit(d) * L_ * .06, d, n, L_, w, pal, bone, mirror=not mid, **k)
# ------------------------------------------------------------------ crown: twelve horns
CR = [(8, .86), (23, .84), (39, .78), (56, .67), (74, .54), (93, .40)]
for i, (a, L_) in enumerate(CR):
    a = np.radians(a); t = i / 5; root = V(lerp(.032, .116, t ** .85), lerp(.128, .098, t ** 1.6), lerp(.070, -.095, t)); d = unit(V(np.sin(a), np.cos(a) * .92, -.62 + .20 * t)); s_ = V(np.cos(a), -np.sin(a), 0); bk = V(0, 0, -1.)
    P = [root - d * .05, root + d * .22 * L_ + bk * .03 * L_, root + d * .60 * L_ + bk * .16 * L_ + s_ * .05 * L_, root + d * L_ + bk * .06 * L_ + V(0, .10, 0) * L_ - s_ * .05 * L_]; K.pair(f'crown{i}', 'head', h(*root)); r_ = lerp(.029, .018, t); K.horn(P, [r_, r_ * .98, r_ * .70, .0015], f'horn{i}', f'crown{i}R', n=30, seg=10, ridge=.017, rn=int(26 * L_ + 3), up=(.1, .2, 1))
# ------------------------------------------------------------------ mane, ruff, plumes, beard
for i in range(12):  # the mane: long soft plumes from the crown down the neck; at the shoulders it parts and streams to both sides, never over the hole
    t = lerp(.96, .12, i / 11); j = int(t * 59); T = unit(K.nline[min(59, j + 1)] - K.nline[max(0, j - 1)]); u_ = unit(np.cross(T, X_)); u_ = u_ if u_[2] < 0 or u_[1] > .5 else -u_; pt = smooth(.50, .20, t)
    for a in ((0., .50, 1.02, 1.55) if i % 2 == 0 else (.25, .76, 1.28, 1.82)):
        L_ = (.46 + .034 * i) * (1 - .13 * a); L_ = L_ if a > .4 else min(L_, max(.14, (K.nline[j][1] - 2.44) * 1.10)); lay(K.nline[j], u_ * np.cos(a) + X_ * np.sin(a), -T * (1 - .55 * pt * (a > .4)) + V((.16 + .42 * pt) * min(a, 1.1), .05, -.26), L_, .078 + .002 * i, ('mane2', 'mane', 'mane2', 'mane')[int(a / .5)], 'chest' if t < .19 else 'neck' if t < .40 else 'neck1' if t < .66 else 'neck2', lerp(.10, .24, smooth(.15, .5, t)), bend=-.16, side=(-.06, .07, .0)[i % 3], shape='lockf', two=True, m=10, wave=.030 * (1 if i % 2 else -1))
for i, (y, z, L_, w) in enumerate(((.075, -.025, .19, .036), (.024, -.016, .23, .040), (-.032, -.004, .25, .042), (-.086, .034, .24, .040), (-.124, .100, .19, .034), (-.140, .180, .14, .027))):  # the ruff that frames the face, two rows
    dy = (.42, .14, -.12, -.42, -.66, -.70)[i]; lay(h(0, y, z - .085), (1, 0, -.05), (.62, dy, -1.), L_ * H * 1.55, w * H * 1.25, 'ruff2', 'head', .42, bend=-.10, two=True); lay(h(0, y + .020, z), (1, 0, 0), (.66, dy, -.90), L_ * H * 1.1, w * H, 'ruff', 'head', .46, bend=-.10, two=True)
for x, z, L_ in ((0., .118, .135), (.034, .112, .098), (.066, .090, .120), (.098, .055, .100), (.122, .005, .122), (.134, -.050, .105)): lay(h(x * .5, .02, z), (x * 4.2, 1, .10), (x * 5.5, .85, -.85), L_ * H, .026 * H, 'ruff', 'head', .55, bend=-.12, two=True, m=6)   # the small collar from which the horns grow
p, nn = K.hit(h(.05, .02, .070), V(1, .55, 0), .5); K.leaf(p - nn * .012, V(.62, .34, -1.), V(-.3, 1, .1), .60 * H, .034 * H, 'plume', 'head', 'great', -.24, .16, .22, thick=.004, m=14)   # one long plume behind each eye, as on an old heron
for x, z, L_, w in ((0, .47, .34, .030), (.014, .40, .27, .026), (0, .32, .22, .026), (.018, .25, .18, .024)): lay(h(x, -.10, z), (x * 3, -1, 0), (x * 6, -1, -.55), L_ * H, w * H, 'beard', 'jaw', .75, shape='lockf', bend=.16, two=True, m=9)
# ------------------------------------------------------------------ the mane parts at the top of the ring and streams down round it on both sides
for d0, m, L_, w, pal, turn, r0, off, fr in ((-.10, 13, .74, .112, 'wreath2', 52, .635, .5, .35), (.02, 14, .56, .098, 'wreath3', 44, .640, 0., .75), (.095, 15, .37, .076, 'wreath', 36, .612, .5, 1.), (-.17, 12, .60, .110, 'wreath2', 58, .60, 0., -1.)):
    for i in range(m):  # three rows in front and one behind, rooted on the lip of the ring, all turning the same way round it
        t = (i + off) / (m - .5); a = lerp(86, -86, t)
        if fr < 0 and a > 62: continue
        O = unit(rg(a, 1.) - rg(a, 0.)); T = unit(rg(a - 1, 1.) - rg(a, 1.)); be = np.radians(turn * smooth(1.02, .72, t) + 26 * smooth(.30, 0., t)); k = np.interp(t, [0, .22, .5, .8, 1], [.50, .88, 1., .80, .56]); d = O * np.cos(be) + T * np.sin(be) - F_ * .10 * np.sign(fr); n = F_ * fr + O * .55
        quill(rg(a, r0, d0), d, n, L_ * k, w * k ** .5, pal, 'chest', bend=-.22, side=-.10, fold=-.18, two=d0 < 0 and fr > 0, m=9)
for i in range(21):  # and one row of small ones that covers the lip itself
    a = lerp(87, -86, i / 20); O = unit(rg(a, 1.) - rg(a, 0.)); T = unit(rg(a - 1, 1.) - rg(a, 1.)); quill(rg(a, .592, .118), O * .75 + T * .66 - F_ * .06, F_ + O * .45, .20, .050, 'wreath3', 'chest', bend=-.30, side=-.08, fold=-.16, m=6)
for i in range(10):  # the throat: small close feathers that grow towards the breast and stop at the edge of the ring
    t = lerp(.93, .045, i / 9); j = int(t * 59); T = unit(K.nline[min(59, j + 1)] - K.nline[max(0, j - 1)]); fr = unit(np.cross(X_, T)); fr = fr if fr[2] > 0 else -fr; g_ = i / 9
    for a in ((0., .50, 1.0, 1.5) if i % 2 == 0 else (.25, .75, 1.25)): lay(K.nline[j], fr * np.cos(a) + X_ * np.sin(a), -T + V(.55 * g_ * a, 0, 0), lerp(.18, .26, g_), lerp(.054, .080, g_), 'wreath' if a < .6 else 'wreath4', 'neck2' if t > .66 else 'neck1' if t > .40 else 'neck' if t > .20 else 'chest', lerp(.20, .30, g_), bend=-.05, m=6)
for i, t in enumerate((.12, .34, .56, .78, .98)):  # and down the back of the upper arm, so that it is dressed from behind too
    o = lerp(LG[0], LG[1], t)
    for x in ((-.75, 0., .75) if i % 2 == 0 else (-.38, .38, 1.15)): lay(o, (x, 0, -1), (.06 * x, -1, -.10), .36 - .02 * i, .078, 'cov2' if i < 3 else 'mane2', 'faR', .12, bend=-.05, m=6)
for t, L_ in ((.00, .36), (.16, .33), (.33, .28), (.50, .22), (.66, .16)):  # feathering behind the forearm
    o = lerp(LG[1], LG[2], t)
    for x, k in ((.18, 1.), (.75, .8)): lay(o, (x, 0, -1), (.10 + .2 * x, -.72, -.62), L_ * k, .052 * k ** .5, 'mane2' if x < .5 else 'ruff2', 'fbR', .20, bend=-.12, two=True)
for r_, (t, L_, w, pal) in enumerate(((.20, .27, .060, 'ruff2'), (.42, .27, .062, 'ruff'), (.02, .24, .054, 'wreath4'))):  # feathered boots, as on a snow owl
    o = lerp(LG[2], LG[3], t)
    for i in range(9): q = (i + .5 * (r_ % 2)) / 9 * 2 * pi; dr = V(np.cos(q), 0, np.sin(q)); p, n = K.hit(o, dr, .3); d = V(0, -1, 0) + dr * (.34 if r_ == 1 else .26); quill(p - n * .006, d, n, L_ * (1 + .12 * np.sin(-q)), w, pal, 'fcR', bend=-.05, fold=-.18, m=5)
tl = catmull([rg(-90, .30, -.3), WS[2] + V(0, .02, 0), WS[3]] + TP[1:], 200); K.tl = tl
for i in range(44):
    t = .030 + .885 * (i / 43) ** 1.06; z_ = np.interp(t, np.linspace(0, 1, 200), tl[:, 2]); k = np.interp(t, [.03, .10, .25, .5, .9], [.80, .92, 1., .8, .40]); ti = int(np.clip((-.98 - z_) / TL * NT, -1, NT - 1)); bn = f'tail{ti}' if z_ < -.98 else 'hips' if z_ < -.55 else 'spine'
    for a in ((0., .62, 1.24) if i % 2 == 0 else (.31, .93)): p, T, n = K.aim(tl, t, a, .5); K.lock(p, T, n, .27 * k, .080 * k * (1.08 if a < .1 else .92), bn, .10 + .16 * smooth(.20, .05, t), .05, 0, 0, .28, K.T('back'))
# ------------------------------------------------------------------ wings: a dark sky with twelve great feathers
A_, E_, W_, T_ = V(.44, 2.28, -.20), V(.98, 2.66, -.42), V(1.36, 3.24, -.50), V(1.56, 3.66, -.55); K.pair('wa', 'chest', A_); K.pair('wb', 'wa', E_); K.pair('wc', 'wb', W_)
e1, e2 = unit(V(1, 0, -.28)), V(0, 1, 0); fn = unit(np.cross(e1, e2)); fn = fn if fn[2] > 0 else -fn; arm = catmull([A_, E_, W_, T_], 121); la = np.array([0, 40, 80, 120]) / 120.
def wat(s): s = np.clip(s, 0, 1); return np.array([np.interp(s, np.linspace(0, 1, 121), arm[:, i]) for i in range(3)])
wb_ = lambda s: ('wa' if s < 1 / 3 else 'wb' if s < 2 / 3 else 'wc') + 'R'; wd = lambda deg: e1 * np.cos(np.radians(deg)) + e2 * np.sin(np.radians(deg))
K.hard2([A_ - V(.06, .05, 0), lerp(A_, E_, .5) + V(-.01, .03, 0), E_], [.090, .078, .062], 'bone', 'waR', up=(0, 0, 1)); K.hard2([E_, lerp(E_, W_, .45) + V(.02, -.02, 0), W_], [.066, .066, .046], 'bone', 'wbR', up=(0, 0, 1)); K.hard2([W_, lerp(W_, T_, .5), T_], [.046, .034, .008], 'bone', 'wcR', up=(0, 0, 1))
for i in range(6):  # the great ones
    s_ = lerp(.60, .99, i / 5); a = lerp(-50, 74, (i / 5) ** .95); quill(wat(s_) - fn * .006 * i, wd(a), fn, GL[i], .158, f'great{i}', wb_(s_), 'great', .05, -.26, -.10, two=True, m=15, tip=1.7)
for i in range(9): s_ = lerp(.05, .58, i / 8); a = lerp(-100, -58, i / 8); quill(wat(s_) + fn * .006, wd(a), fn, lerp(.74, 1.30, (i / 8) ** .9), .115, 'sec', wb_(s_), 'great', .05, -.16, -.10, two=True, m=10, tip=1.5)
for r_, (m, k, w, pal) in enumerate(((13, .50, .098, 'cov2'), (14, .30, .082, 'cov'))):
    for sg in (1, -1):
        for i in range(m): s_ = lerp(.02, .97, (i + .35 * r_) / (m - .5)); a = np.interp(s_, [0, .58, .62, .99], [-100, -58, -48, 72]); L_ = np.interp(s_, [0, .5, .8, 1], [.80, 1.24, 1.4, 1.05]) * k; quill(wat(s_) + fn * sg * (.026 + .020 * r_) + e2 * .03, wd(a) + fn * sg * .04, fn * sg, L_, w, pal, wb_(s_), bend=-.05, side=-.10 * sg, fold=-.12, m=8)
for i in range(15):  # small feathers that dress the arm itself, front and back
    for j, ang in enumerate((-64, -28, 12, 52, 92, 130, 168, 206, 242)):
        s_ = lerp(-.02, .97, (i + .5 * (j % 2)) / 14.5)
        if ang in (-64, 242) and s_ > .45: continue
        T = unit(wat(s_ + .03) - wat(s_ - .03)); up = unit(np.cross(fn, T)); r_ = np.interp(s_, [0, .33, .66, 1], [.104, .076, .054, .014]); q = np.radians(ang); nn = up * np.sin(q) + fn * np.cos(q); quill(wat(s_) + nn * r_, T * .9 - up * .55 * abs(np.cos(q)) + nn * .12, nn, lerp(.30, .17, s_), lerp(.074, .046, s_), 'cov' if ang in (52, 92, 130) else 'cov2', wb_(s_), bend=-.03, m=5)
# ------------------------------------------------------------------ the twelve pieces
def seat(i, phase=PHASE):
    """Where piece i is in each phase: angle on the ring, radius, depth in front of the ring, turn round its own length, pitch out of the tangent, size, side."""
    side = 1 if i < 6 else -1; j = i % 6; a = (-75 + (30. if phase != 2 else 26.) * j); a = a if i < 6 else 180 - a
    if phase == 1: return a, .665, .265, -66., 0., .80, side     # one closed ring of pale stone: only the seams show what is inside
    if phase == 3: return a, .556, .160, 52., 9., .67, side      # home: each lies in its own socket and the ring is whole
    return a, (1.00, .98, .97, .97, .99, 1.03)[j], (.40, .36, .30, .30, .34, .40)[j], 22., 0., 1., side
def crest(cl, u):
    """How the torn outer edge of each piece grew on: its height along the piece, in half-widths."""
    sw = lambda f, sh: (np.clip((u * f + sh) % 1, 0, 1)); e = np.sin(pi * np.clip(u, 0, 1)) ** .6
    return e * dict(fire=lambda: 1.25 * sw(3.2, .1) ** 1.6 * (.5 + u), water=lambda: 1.15 * np.exp(-((u - .62) / .16) ** 2) + .50 * np.exp(-((u - .27) / .11) ** 2), ice=lambda: 1.2 * np.interp(u, [0, .18, .24, .52, .58, .82, .86, 1], [0, .55, .20, 1., .30, .72, .1, 0]), earth=lambda: .85 * np.interp(u, [0, .12, .16, .36, .39, .62, .65, .84, .88, 1], [0, .1, .55, .6, 1., 1., .6, .5, .1, 0]),
        leaf=lambda: .55 + .55 * sw(6.5, 0.) ** 1.3, magic=lambda: 1.35 * np.exp(-((u - .72) / .11) ** 2) + .25, sky=lambda: .95 * sw(3., .35) ** .6, electric=lambda: 1.25 * np.interp(u, [0, .30, .33, .60, .63, .92, 1], [0, 1., .15, 1.1, .2, .9, 0]), fairy=lambda: 1.0 * np.abs(np.sin(u * pi * 3)) ** .55, poison=lambda: 1.1 * np.abs(np.sin(u * pi * 4.)) ** 3 + .1, light=lambda: 1.3 * (1 - np.abs(sw(4., 0.) * 2 - 1)) ** 1.8, dark=lambda: -.42 * np.exp(-((u - .5) / .22) ** 2))[cl]()
def piece(i):
    """One slice of the first ring: moonstone outside, and inside, where it was cut, what it is made of."""
    a0, R_, dp, tw, pt, sz, sg = seat(i); cl = CLS[i]; o = rg(a0, R_, dp); O = unit(o - rg(0, 0, dp)); T0 = unit(rg(a0 + 1, R_, dp) - o) * sg; pt = np.radians(pt); O, T0 = O * np.cos(pt) - T0 * np.sin(pt), T0 * np.cos(pt) + O * np.sin(pt); n = 40; u = np.linspace(0, 1, n); L_, RC, W_ = .46 * sz, .50 * sz, .082 * sz; th = (u - .5) * L_ / RC
    C = o - O * RC + (O * np.cos(th)[:, None] + T0 * np.sin(th)[:, None]) * RC + O * (.34 * L_ * np.clip(u - .60, 0, 1) ** 2 * 2.6)[:, None]; T = unit3(np.gradient(C, axis=0)); Oo = unit3(O - T * (T @ O)[:, None]); w = PchipInterpolator([0, .07, .22, .44, .68, .88, 1], [.02, .46, .90, 1.05, .78, .34, .015])(u) * W_
    c_, s_ = np.cos(np.radians(30 + tw)), np.sin(np.radians(30 + tw)); Nf = -Oo * c_ + F_ * s_; Bf = Oo * s_ + F_ * c_; bn = f'part{i}'; B(bn, 'chest', o); cr = crest(cl, u)
    def grid_(V3, sv, xv, pal, cen):
        a, m = V3.shape[:2]; v = V3.reshape(-1, 3); f = np.array([q for r in range(a - 1) for j in range(m - 1) for q in ([r * m + j, r * m + j + 1, (r + 1) * m + j], [r * m + j + 1, (r + 1) * m + j + 1, (r + 1) * m + j])]); t = v[f[(a // 2) * (m - 1) * 2 + m - 1]]; f = f if np.cross(t[1] - t[0], t[2] - t[0]) @ (t.mean(0) - cen) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[sv.ravel() * .999 + 2 * K.T(pal), xv.ravel()]), 8, bn, False))
    m = 9; y = np.linspace(-1, 1, m); fc = C[:, None] + Bf[:, None] * (w[:, None] * y)[..., None] + Nf[:, None] * (-w[:, None] * .22 * (1 - y ** 2) ** .7)[..., None]; grid_(fc, np.repeat(u[:, None], m, 1), np.repeat((y[None] + 1) / 2, n, 0), 'cut_' + cl, C[n // 2] - Nf[n // 2] * .05)
    m = 11; q = np.linspace(0, pi, m); rd = np.sin(q); bk = C[:, None] + Bf[:, None] * (w[:, None] * -np.cos(q))[..., None] - Nf[:, None] * (w[:, None] * (rd ** .8 * .95 + cr[:, None] * rd ** 5))[..., None] + T[:, None] * (w[:, None] * .5 * cr[:, None] * rd ** 5)[..., None]; grid_(bk, np.repeat(u[:, None], m, 1), np.repeat((q / pi)[None], n, 0), 'piece_' + cl, C[n // 2] + Nf[n // 2] * .02)
for i in range(12): piece(i)
# ------------------------------------------------------------------ tail fluke: an open ring
a = np.radians(48); quill(TP[-1] + V(-.012, .0, .14), V(np.sin(a), .10, -np.cos(a)), V(0, 1, 0), .66, .185, 'fluke', f'tail{NT-1}', 'fluke', .26, .55, -.12, two=True, m=17, tip=1.4)
a = np.radians(20); quill(TP[-1] + V(-.004, .01, .10), V(np.sin(a), .16, -np.cos(a)), V(0, 1, 0), .34, .080, 'fluke', f'tail{NT-1}', 'fluke', .20, .30, -.12, two=True, m=10)
# ------------------------------------------------------------------ paint
base_pal = K._pal
def my_pal(p, t, x, P, N, wob=0.):
    nm = next(q for q, z in K.pals.items() if z is p)
    if nm.startswith('piece_'):  # moonstone skin with fine growth lines; the class only shows where the edge is torn
        cl = nm[6:]; g = noise3(P, 7., 3); gr = .5 + .5 * np.cos(t * 95 + g * 5); c = mix(X('#aebbdb'), X('#f7f1e6'), smooth(.20, .70, g + .35 * (1 - np.abs(x - .5) * 2))) * (1 - .07 * gr)[:, None]; e_ = np.minimum(x, 1 - x); ln = smooth(.045, .018, e_); rd = np.exp(-((x - .5) / .13) ** 2) * smooth(.15, .7, crest(cl, t)) * (cl != 'dark'); a = np.maximum(ln, rd * .85); col = mix(X(MAIN[cl]), X(HOT[cl]), rd * .35); return mix(c, col, a), -.0006 * gr, np.full(len(t), .55), col * (a * ph(.10, .42, .8))[:, None]
    if nm[:4] == 'horn' and len(nm) == 5:  # ivory with yearly rings; in The Whole every tip burns in its own class
        k = 5 - int(nm[4]); gr = (.5 + .5 * np.cos(t ** .8 * 100)) ** 2 * smooth(.92, .2, t); c = ramp(['#6f6a8c', '#c9b48e', '#efe0bf', '#f8f1e0', '#ffffff'], t ** .8) * (1 - .20 * gr)[:, None]; r_ = (P[:, 0] > 0)[:, None]; col = np.where(r_, X(MAIN[CLS[k]]), X(MAIN[CLS[k + 6]])); hot = np.where(r_, X(HOT[CLS[k]]), X(HOT[CLS[k + 6]])); a = smooth(.62, .97, t) * ph(0., .12, .95); c = mix(c, mix(col, hot, .35), a); return c, -.0016 * gr, np.full(len(t), .5), c * (smooth(.6, 1., t) * ph(.0, .10, .9))[:, None]
    if nm[:5] == 'great' and len(nm) == 6:  # each of the twelve great feathers carries one ring: asleep, awake, whole
        k = int(nm[5]); c, hm, ro, em = base_pal(p, t, x, P, N, wob); r_ = (P[:, 0] > 0)[:, None]; col = np.where(r_, X(MAIN[CLS[k]]), X(MAIN[CLS[k + 6]])); hot = np.where(r_, X(HOT[CLS[k]]), X(HOT[CLS[k + 6]])); q = np.hypot((t - .735) * GL[k], x * .158 * PchipInterpolator(*K.SHAPES['great'])(t)); ring = smooth(.020, .011, np.abs(q - .072)); ins = smooth(.072, .060, q); star = smooth(.020, .010, q); aura = np.exp(-(np.maximum(q - .072, 0) / .055) ** 2) * (1 - ins)
        c = mix(c, col, aura * ph(0., .12, .55)); c = mix(c, X(NIGHT), ins * ph(.08, .75, .85)); c = mix(c, mix(X('#e9dfc6') * np.ones_like(c), mix(col, hot, .45), ph(0., .55, 1.)), ring * ph(.45, .9, 1.)); c = mix(c, hot, star * ph(0., .8, 1.)); return c, hm * (1 - ring), ro, em + mix(col, hot, .4) * (ring * ph(0., .30, .95) + star * ph(0., .4, 1.) + aura * ph(0., 0., .22))[:, None]
    if PHASE == 3 and nm in ('wreath', 'wreath3', 'wreath4', 'mane', 'plume', 'beard'): c, hm, ro, em = base_pal(p, t, x, P, N, wob); c = mix(c, X('#fff6e0'), .35 * t); return c, hm, ro, em + X('#ffe9bd') * (.22 * smooth(.25, 1., t))[:, None]
    if nm.startswith('cut_'):
        cl = nm[4:]; y = x * 2 - 1; ay = np.abs(y); D, M_, H_ = X(DEEP[cl]), X(MAIN[cl]), X(HOT[cl]); g = noise3(P, 18., 3) - .5; saw = lambda z: z - np.floor(z); tri = lambda z: np.abs(saw(z) * 2 - 1); ln = lambda d, w_: smooth(w_, w_ * .4, np.abs(d)); v = x  # v: 0 inner edge, 1 outer edge
        if cl == 'fire': k = smooth(.10, -.04, np.abs(saw(t * 5 + v * .5) - .5) - .5 * (1 - v) ** .8); a, hot = k, k * smooth(.75, .1, v)
        elif cl == 'water': k = .5 + .5 * np.sin((y + .30 * np.sin(t * 15)) * 11); a, hot = .35 + .65 * k, k ** 6
        elif cl == 'ice': _, id_, e_ = cracks(P, .050 * seat(0)[5], 5, .15); a, hot = .25 + .75 * id_, np.maximum(smooth(.10, .02, e_), .4 * id_)
        elif cl == 'earth': k = .5 + .5 * np.cos((t * 13 + y * 1.2 + g * 2.2) * 2); a, hot = .2 + .8 * k, k ** 10 * .8
        elif cl == 'leaf': vn = np.maximum(ln(y, .10), ln(saw(t * 7 - ay * 1.3) - .5, .13) * smooth(1., .6, ay)); a, hot = .55 + .45 * (1 - ay), vn
        elif cl == 'magic': r_ = np.hypot((t - .42) * 3.4, y); k = .5 + .5 * np.cos(np.arctan2(y, (t - .42) * 3.4) - r_ * 9); a, hot = .25 + .6 * smooth(1.3, .2, r_), smooth(.72, .95, k) * smooth(1.5, .9, r_)
        elif cl == 'sky': k = noise3(P * 1. + t[:, None] * V(0, .3, 0), 16. / seat(0)[5], 4); a, hot = .45 + .5 * t, smooth(.48, .66, k)
        elif cl == 'electric': z = y - (tri(t * 3.5) * 2 - 1) * .48; z = z + g * .5; z2 = y + .55 - 1.3 * saw(t * 3.5 + .2) + g * .5; a, hot = np.exp(-(z / .42) ** 2) * .55, np.maximum(ln(z, .13), ln(z2, .05) * .8)
        elif cl == 'fairy': fl = lambda f_, sh, w_: smooth(w_, .0, np.abs(saw(t * f_ + sh + .16 * np.cos(y * 2.6)) - .5)); a, hot = .35 + .65 * smooth(1.05, .1, saw(t * 3.2 + .16 * np.cos(y * 2.6))), np.maximum(fl(3.2, .5, .07) * .85, smooth(.80, .95, noise3(P, 60., 2)) * .8)
        elif cl == 'poison': rr = np.min([np.hypot((t - c0) * 5.2, y - y0) / r0 for c0, y0, r0 in ((.20, -.1, .22), (.35, .35, .26), (.46, -.35, .30), (.62, .2, .24), (.78, -.1, .16))], axis=0); rr = rr + g * .6; a, hot = smooth(1.25, .55, rr) * .85 + .12 * noise3(P, 30., 2), smooth(.22, .05, np.abs(rr - .80)) * .75
        elif cl == 'light': an = np.arctan2(v + .15, (t - .45) * 2.6); a, hot = .35 + .4 * (1 - v), smooth(.25, .75, .5 + .5 * np.cos(an * 14)) * smooth(1.05, .3, v)
        else: r1 = np.hypot((t - .46) * 5.0, y); st_ = np.max([smooth(1.2, .5, np.hypot((t - c0) * 5.2, y - y0) / r0) for c0, y0, r0 in ((.18, .1, .06), (.27, -.4, .045), (.66, .45, .05), (.72, -.25, .07), (.83, .05, .05), (.58, -.72, .04), (.33, .6, .045))], axis=0); nb = noise3(P, 13., 4); a, hot = .10 + .75 * smooth(.42, .70, nb) * smooth(.40, .62, r1), np.maximum(smooth(.10, .02, np.abs(r1 - .52)) * (.35 + .65 * smooth(-.5, .5, y + (t - .46) * 4)), st_)
        c = mix(mix(D, M_, np.clip(a, 0, 1)), H_, np.clip(hot, 0, 1)); dp_ = smooth(1.05, .15, np.hypot((t - .46) * 1.9, ay * .95)); c = mix(D * .75, c, .25 + .75 * dp_) * (1 + .35 * g)[:, None]; rim = smooth(.955, .985, ay); c = mix(c, X('#fdf3dd'), rim * .9); return c, .003 * hot * (1 - rim), np.full(len(t), .5), c * (ph(.10, .50, .85) * (.35 + .65 * np.clip(hot + .35 * a, 0, 1)) * (1 - rim * .5))[:, None]
    return base_pal(p, t, x, P, N, wob)
K._pal = my_pal
def m_rim(A_, N, q, P): r, a, d = rc(P); return smooth(.440, .404, r) * (np.abs(d) < .32), mix(X('#ffedc4'), X('#e39a50'), .85 * smooth(.09, -.10, d) + .25 * (noise3(P, 7., 3) - .5)), ph(.30, .62, .9)
def m_dish(A_, N, q, P): r, a, d = rc(P); w = noise3(P, 9., 2) - .5; return smooth(.640, .575, r + .02 * w) * (np.abs(d) < .30) * (d > -.02), X(NIGHT) + (X('#2f3d74') - X(NIGHT)) * smooth(.50, .62, r)[:, None], 0.
def m_glim(A_, N, q, P): r, a, d = rc(P); return smooth(.47, .405, r) ** 2 * (d > -.05) * (d < .3) * .8, X('#c9a06a'), ph(.10, .30, .45)
def m_sock(cl, a0):
    def f(A_, N, q, P): r, a, d = rc(P); da = ((a - a0 + 180) % 360 - 180) / 11.6; on = (np.abs(da) < 1.) * (d > .02); mid = RS + .040 * (1 - da ** 2) - .006; w = .0100 * np.clip(1 - da ** 2, 0, 1) ** .7 + 1e-5; return smooth(1.2, .75, np.abs(r - mid) / w) * on, X(MAIN[cl]) * .5 + X(HOT[cl]) * .5, ph(.18, .60, 1.)
    return f
def tailt(P): return (-.98 - P[:, 2]) / TL
def m_dusk(A_, N, q, P):  # night on the back: nape, back of the ring, top of the tail
    r, a, d = rc(P); w = noise3(P, 3., 3) - .5; bk = smooth(.0, .5, -N[:, 2] + .5 * w) * (P[:, 2] < .1) * (P[:, 1] > .9) * (np.linalg.norm(P - K.hc, axis=1) > .5 * H); tl_ = smooth(.15, .60, N[:, 1] + .3 * w) * (P[:, 2] < -.35) * (P[:, 1] < 1.1); return np.maximum(bk, tl_) * .92, X(DUSK), 0.
def m_leg(A_, N, q, P): return smooth(.86, .20, P[:, 1] + .10 * (noise3(P, 5., 3) - .5)) * (P[:, 2] > -.35) * .92, X(DUSK), 0.
def flow(p, n_):
    d = np.zeros_like(p); d[:] = V(0, -1., -.25); z = p[:, 2] < -.45; d[z] = V(0, 0, -1.); r, a, dd = rc(p); m = (r < .85) & (p[:, 1] > 1.) & (p[:, 1] < 2.5); d[m] = (p[m] - C0) + V(0, 0, -.12); return unit3(d)
def m_bands(A_, N, q, P):  # broad soft bands under the waist and tail, as on a serpent
    z = P[:, 2]; un = smooth(.30, .55, -N[:, 1]) * (z < -.25) * (P[:, 1] < 1.15); w = np.interp(-z, [.2, 1., 4., 6.3], [0, 7, 34, 62]); f_ = w - np.floor(w); return un * smooth(.16, .04, np.minimum(f_, 1 - f_)) * .55, X('#8794bd'), 0.
def under(A_, N): return smooth(.35, .75, -N[:, 1]) * (A_[:, 2] < -.2)
marks = [m_dusk, m_leg, m_bands, K.m_stars('#dfe8ff', .11, .0085, .5, lambda A_, N: smooth(.2, .7, N[:, 1]) * (A_[:, 2] < -.5) + smooth(.3, .8, -N[:, 2]) * (A_[:, 1] > 1.2) * (A_[:, 2] < 0)), m_dish, K.m_stars('#dfe8ff', .055, .0050, .7, lambda A_, N: (np.hypot(A_[:, 0], (A_ - C0) @ U_) < .60) * (N @ F_ > .2)), m_glim, m_rim] + [m_sock(cl, a) for cl, a in zip(CLS, AN)]
def on_face(pts): o = [K.hit(h(0, y * .5, z), V(x, y * .5, 0), .5)[0] for x, y, z in pts]; return [tuple((q - K.hc) / H) for q in o]
def m_brow(A_, N, q, P):  # one open ring on the forehead: the mark it later gave to every circle keeper
    x, z = q[:, 0], (q[:, 2] - .172) * 1.15; r = np.hypot(x, z); g_ = np.abs(np.degrees(np.arctan2(x, -z))); return smooth(.0070, .0045, np.abs(r - .036)) * (q[:, 1] > .06) * smooth(24, 32, g_), X(WARM), ph(.12, .50, 1.)
def m_thread(A_, N, q, P):  # a gold thread from the ring down the bridge, and three fine strokes under each eye
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; a = smooth(.0042, .0022, x) * smooth(.212, .230, z) * smooth(.50, .36, z) * (y > -.02)
    return a, X('#c9a06a'), ph(0., .10, .7)
def m_hollow(A_, N, q, P):  # the hollow round the eye and the end of the nose are dusk, softly
    e_ = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.125, .020, .200)) / V(.115, .098, .150), axis=1); ck = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.125, -.075, .06)) / V(.10, .12, .16), axis=1); nz = smooth(.500, .610, q[:, 2] - .25 * q[:, 1]); return np.maximum.reduce([smooth(1.15, .45, e_) * .74, smooth(1.2, .5, ck) * .6, nz * .55]), X('#6c79a8'), 0.
def m_fleck(A_, N, q, P):  # rows of small dots where whiskers once grew
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; o = np.zeros(len(q))
    for j in range(3):
        for i in range(4 - j % 2): cz, cy = .545 - i * .030 - .012 * (j % 2), -.030 - .017 * j - .004 * i; o = np.maximum(o, smooth(.0052, .0030, np.hypot(z - cz, y - cy)))
    return o * (x > .02) * .8, X('#56618f'), 0.
def m_mask(A_, N, q, P): x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; w = np.interp(z, [-.02, .06, .14, .24, .34, .48, .62], [.03, .10, .142, .128, .092, .064, .060]); a = smooth(.012, -.012, x - w - .10 * np.clip(-.02 - y, 0, .1) * -1) * (z > -.03) * (y > -.112 - .02) * smooth(-.04, .03, z); return a, X(IVORY), 0.
marks += [K.m_head(PEARL, (0, -.02, .20), (.22, .24, .50), .3), m_mask, m_hollow, m_fleck, m_thread, K.m_line(DUSK, on_face([(.086, .002, .275), (.070, -.018, .335), (.060, -.036, .385), (.054, -.046, .425)]), .0085, head=True), m_brow]
K.coat(PEARL, MOON, IVORY, tex='slick', size=.050, relief=.6, under=under, marks=marks, tone=.10, gap=.22, mouthc='#6d6478', rough=.6)
base_skin, base_map = K._skin, K.furmap
def keep_map(P): K.lastmap = base_map(P); return K.lastmap
def my_skin(P, N):
    c, hm, ro, em = base_skin(P, N); bare = 1 - K.lastmap['on']; hd = np.linalg.norm((P - K.hc) / H - V(0, 0, .15), axis=1); r, a, d = rc(P); dish = smooth(.62, .56, r) * (d > 0); ax = np.abs(P[:, 0]) / H; hy = (P[:, 1] - K.hc[1]) / H; hz = (P[:, 2] - K.hc[2]) / H; fine = smooth(.060, .100, ax) * smooth(.36, .27, hz) * (1 - np.exp(-(np.linalg.norm((np.c_[ax, hy, hz] - V(.118, .03, .222)) / V(.05, .075, .11), axis=1)) ** 4)); fade = bare * np.maximum(smooth(.30, .55, hd), .85 * fine * (hd < .6)) * (1 - dish) * smooth(.35, .75, np.where(P[:, 2] > -.4, P[:, 1], 9.)) * (1 - np.clip(em.max(1) * 3, 0, 1))
    size = lambda p: np.where(np.linalg.norm((p - K.hc) / H - V(0, 0, .15), axis=1) < .50, .021, np.where(p[:, 1] > 2.45, .030, np.where(p[:, 2] < -.6, .055, .040))); hh, rr, ee = plates(K, P, N, size, lambda p, n_: np.ones(len(p)), flow, .036, 1.7, .22, 3); c = c * (1 + .13 * (rr - .5) * fade)[:, None] * (1 - .17 * ee * fade)[:, None]; return c, hm + hh * fade, ro, em
K.furmap, K._skin = keep_map, my_skin
K.shade = (.52, .56, .74); K.alive = .10
# ------------------------------------------------------------------ pose
K.pose = ph({'neck': [.12, .02, -.04], 'neck1': [.32, .06, 0], 'neck2': [.28, .06, .04], 'head': [.10, .06, .06], 'faR': [-.06, 0, .02], 'fbR': [.04, 0, 0], 'faL': [.02, 0, -.02], 'waR': [0, -.18, .34], 'waL': [0, .18, -.34], 'wbR': [0, -.10, .16], 'wbL': [0, .10, -.16], 'wcR': [0, 0, .14], 'wcL': [0, 0, -.14], 'hips': [0, .05, 0]},
    {'neck': [-.04, .02, -.09], 'neck1': [.10, .10, -.05], 'neck2': [.16, .12, .07], 'head': [.26, .12, .12], 'faR': [-.16, 0, .02], 'fbR': [.10, 0, 0], 'faL': [.10, 0, -.02], 'fbL': [-.06, 0, 0], 'waR': [0, .06, .04], 'waL': [0, -.02, -.10], 'hips': [0, .05, 0]},
    {'neck': [-.16, .02, .05], 'neck1': [-.02, .08, .03], 'neck2': [.14, .10, -.03], 'head': [.32, .10, -.06], 'faR': [.08, 0, .02], 'fbR': [-.04, 0, 0], 'faL': [-.18, 0, -.02], 'fbL': [.10, 0, 0], 'waR': [0, .10, -.26], 'waL': [0, -.10, .26], 'wbR': [0, 0, -.10], 'wbL': [0, 0, .10], 'hips': [0, .05, 0]})
K.pose['jaw'] = [-.045, 0, 0]
for i in range(NT): K.pose[f'tail{i}'] = [0, -np.interp(i, [0, 1, 3, 9, 13], ph([.18, .36, .38, .334, .114], [.12, .28, .34, .34, .20], [.12, .28, .335, .33, .16])), 0]
def frame(i, phase):
    """Position, axes and size of piece i in a phase (the same axes as in piece())."""
    a0, R_, dp, tw, pt, sz, sg = seat(i, phase); o = rg(a0, R_, dp); O = unit(o - rg(0, 0, dp)); T0 = unit(rg(a0 + 1, R_, dp) - o) * sg; pt = np.radians(pt); O, T0 = O * np.cos(pt) - T0 * np.sin(pt), T0 * np.cos(pt) + O * np.sin(pt); c_, s_ = np.cos(np.radians(30 + tw)), np.sin(np.radians(30 + tw)); return o, np.stack([O * s_ + F_ * c_, T0, -O * c_ + F_ * s_], 1), sz
def seats():
    """For the game: where part0..part11 belong in every phase, as position (from the chest bone), turn (x y z w) and size, seen from the phase this file was built in."""
    from scipy.spatial.transform import Rotation
    out = {}
    for p in (1, 2, 3):
        out[('circle', 'twelve', 'whole')[p - 1]] = q_ = []
        for i in range(12): (o, A1, z1), (_, A0, z0) = frame(i, p), frame(i, PHASE); q_.append(dict(bone=f'part{i}', cls=CLS[i], pos=[round(float(x), 5) for x in o - (C0 - V(0, .40, .05))], quat=[round(float(x), 5) for x in Rotation.from_matrix(A1 @ A0.T).as_quat()], scale=round(z1 / z0, 4)))
    return out
if __name__ == '__main__':
    K.save(res=.0075, tris=36500); J = json.load(open(sys.argv[1] + '.json')); J.update(phase=PHASE, seats=seats()); json.dump(J, open(sys.argv[1] + '.json', 'w'))
