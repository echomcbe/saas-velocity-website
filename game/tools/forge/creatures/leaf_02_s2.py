"""LEAF 2, stage 2. TARROWEN, the youngster whose twig has taken root.
One idea: he laid his twig on his shoulder for a moment. Now it is a young tree, it does not want to come down again, and round it the first piece of meadow has started.
Clear mark of the family: the tree with the lanterns (a twig in the paw, a sapling on the shoulder, a grove on the hill), the evening in his eyes, the fern (one has unrolled out of his ear, the other has not yet).
Power: sap runs down into the long root claws and wakes whatever they touch; two pebbles have grown moss and hop along behind him (Branch Hook, still an accident)
The restless one: pear shaped, shaggy, arms too long, claws that he keeps tripping over."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
import hero
G_ = globals(); K = Beast('leaf_02_s2'); b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(15); HON = X('#ffc65a')
MOSS = ['#0a4a44', '#166e50', '#3aa04a', '#94cf44', '#e2f284']
for n in ('moss', 'hood', 'beard', 'grass', 'fern', 'crown', 'inner', 'trunk', 'root', 'sproutl', 'stone', 'claw'): K.pal(n, ['#2f8f45', '#8cc63c'], rough=.7)
K.pal('petal', ['#fff0f4', '#f6b2cc', '#e87aa8', '#d95c94'], rough=.55); K.pal('lip', ['#ffd24a', '#c2286c', '#e64d8c'], rough=.5); K.pal('lamp', ['#ff7a3a', '#ffd76a', '#ff7a3a'], glow=.9); K.pal('moth', ['#eaffc0', '#a8f0a0', '#5fd0a0'], glow=.5)
# ------------------------------------------------------------------ body: a pear on two short legs, propped on arms that have grown too fast
K.S, K.L, K.H = .86, .4, .82; H = K.H; h = K.h; HC = K.hc = V(0, 1.045, .300); NK = V(0, .900, .150); K.nk = [NK, HC]; K.nb = NK
S_, E_, W_ = V(.215, .830, .090), V(.430, .540, .150), V(.350, .185, .500); A_, N_, F_ = V(.225, .300, -.200), V(.430, .290, .010), V(.445, .090, .000)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .36, -.22]); B('spine', 'hips', [0, .60, -.15]); B('chest', 'spine', [0, .78, .00]); B('neck', 'chest', NK); B('head', 'neck', HC + V(0, -.06, -.13)); B('jaw', 'head', HC + V(0, -.09, .02))
TL = [V(0, .22, -.52), V(0, .15, -.62), V(0, .10, -.72)]; K.tail = TL; p_ = 'hips'
for i in range(2): p_ = B(f'tail{i}', p_, TL[i])
for n, par, js in (('f', 'chest', (S_, E_, W_)), ('b', 'hips', (A_, N_, F_))):
    for i, p in enumerate(js): K.pair(n + 'abc'[i], par if i == 0 else n + 'abc'[i - 1], p)
b.ell('hips', [0, .335, -.215], [.350, .315, .335], .10); b.ell('hips', [.20, .270, -.150], [.190, .230, .240], .08); b.ell('spine', [0, .610, -.140], [.292, .330, .290], .12, rot(8)); b.ell('chest', [0, .800, .010], [.225, .215, .190], .10); b.cap('neck', [0, .86, .08], HC + V(0, -.03, -.10), .150, .130, .08); b.chain(['tail0', 'tail1'], [V(0, .28, -.46)] + TL[1:], (.13, .08, .045), .06)
b.cap('faR', S_, E_, .098, .068, .05); b.ell('faR', lerp(S_, E_, .40), [.090, .150, .096], .04, align(E_ - S_)); b.cap('fbR', E_, W_, .066, .044, .03); b.ell('fbR', lerp(E_, W_, .28), [.076, .115, .076], .03, align(W_ - E_))
b.cap('baR', A_, N_, .150, .104, .06); b.cap('bbR', N_, F_, .094, .068, .04)
# hands of root: three strands, three hooks that are far too long for him
CL = []; borrow(G_, 'leaf_02', 'hook')
hd = unit(V(-.16, 0, 1.)); hs = V(hd[2], 0, -hd[0]); at = lambda o, x, y, z: V(o[0], 0, o[2]) + hs * x + hd * z + V(0, y, 0)
b.ell('fcR', at(W_, .0, .080, .025), [.072, .054, .070], .03); b.cap('fcR', W_, at(W_, 0, .088, .035), .047, .054, .03)
for x, l, r in ((-.055, .300, .0265), (.003, .345, .0300), (.060, .290, .0265)): a, c_ = at(W_, x, .080, .045), at(W_, x * 1.12, .072, .115); b.cap('fcR', a, c_, .037, .032, .010); b.cap('fcR', E_ * .30 + W_ * .70 + V(x * .5, 0, .01), a + V(0, .010, 0), .024, .030, .008); hook(c_ + hd * .012, hd + hs * x * 1.4, (0, 1, 0), l, r, 'fcR')
hd = unit(V(.50, 0, 1.)); hs = V(hd[2], 0, -hd[0])
b.cap('bcR', F_, at(F_, 0, .058, .06), .068, .060, .03); b.ell('bcR', at(F_, .0, .046, .055), [.076, .046, .118], .03, rot(0, 26))
for x, l, r in ((-.048, .125, .0190), (.0, .145, .0210), (.048, .125, .0190)): a, c_ = at(F_, x, .048, .13), at(F_, x * 1.1, .042, .170); b.cap('bcR', a, c_, .030, .026, .012); hook(c_ + hd * .010, hd + hs * x * .9, (0, 1, 0), l, r, 'bcR')
# ------------------------------------------------------------------ head: no longer a ball, not yet a stone
c, e = K._c, K._e; K.nz = .27; K.nos = []
e('head', (0, .052, -.036), (.216, .206, .220), .06); e('head', (0, -.020, .098), (.184, .150, .126), .06); e('head', (.110, -.076, .092), (.082, .084, .092), .05); c('head', (.024, .116, .190), (.154, .062, .138), .026, .028, .050); e('head', (0, .014, .200), (.034, .066, .044), .04)
e('head', (0, -.074, .222), (.090, .060, .102), .045); e('head', (0, -.049, .320), (.040, .028, .022), .014); e('head', (.024, -.054, .316), (.022, .020, .022), .010); b.cut('head', h(.0225, -.056, .342), V(.0092, .0076, .012) * H, .007 * H, rot(0, 0, -24))
borrow(G_, 'leaf_02', 'mouthy'); MY0, MZ0, MZ1, PHT = -.106, .195, .312, -.066; K.my = lambda P: mouthy(P) - H * .016 * smooth(MZ1 - .05, MZ0 + .02, (P[:, 2] - K.hc[2]) / H)   # level, its ends fall a little
e('jaw', (0, -.140, .160), (.086, .041, .098), .045); e('jaw', (0, -.133, .245), (.050, .024, .050), .022)
b.cut('head', h(.100, .006, .258), V(.066, .050, .040) * H, .030 * H, rot(0, 26)); b.ell('head', h(.096, .004, .166), V(.072, .064, .054) * H, .012 * H)
K.decal((.099, .003, .222), (.43, -.02, .90), .073, [(-1.00, -.12), (-.72, .28), (-.12, .47), (.48, .36), (1.00, -.06), (.88, -.44), (.42, -.70), (-.18, -.76), (-.78, -.52)], -14, .014, dict(top='#e0568c', low='#ffc850', pupil='#0a2a30', lash='#123a3c', slit=.54, tall=.56, iris=(.0, -.15, .71), edge=.024, glow=.25))
borrow(G_, 'leaf_02', 'evening_eye', 'eyes'); eyes_ = eyes; eyes0 = K._eyes; hero.eye_paint = evening_eye; K._eyes = eyes_
K.freeze()
borrow(G_, 'leaf_02', 'mesh', 'turnout', 'LP', 'leafg', 'tube', 'egg', 'flats', 'blades', 'flower', 'frond', 'settle', 'lay', 'RB', 'lock', 'drape', 'fringe', 'pod', 'moth', 'hq', change={'fringe': [('- .6 * off * abs(X_[j]) ** 4', '- .5 * off * abs(X_[j]) ** 4')]})
wet_ = lambda Q: False; SUN = unit(V(.80, .34, -.10)); VR = V(.866, 0, -.5)
def ground(x, z): return K.hit(V(x, .50, z), V(x * .55, 1., (z + .10) * .35), 1.0)
# ------------------------------------------------------------------ the shag: moss in loose rows, it has never been combed
for row, (el, L_, W, cnt, off) in enumerate(((40, .190, .056, 9, .036), (26, .205, .058, 10, .032), (12, .215, .060, 10, .027), (-2, .215, .060, 10, .022), (-16, .205, .060, 10, .017), (-30, .190, .060, 9, .012))):
    for i in range(cnt):
        ph = np.interp(i + (.5 if row % 2 else .12), [0, cnt], [40, 180]); q, g = np.radians(ph), np.radians(el + rr.uniform(-5, 5)); p, n = K.hit(V(0, .60, -.12), V(np.sin(q) * np.cos(g), np.sin(g), np.cos(q) * np.cos(g)), .8); p[0] = max(p[0], .02); bn = 'chest' if p[1] > .74 and p[2] > -.12 else 'spine' if p[1] > .46 else 'hips'
        fringe(p, n, V(n[0] * .35, -1, -.22), L_ * rr.uniform(.85, 1.2), W * rr.uniform(.85, 1.15), bn, off, True, rr.uniform(-1, 1) * .022, .024, 7, 5)
for i, (y, z, L_) in enumerate(((.30, .06, .16), (.42, .10, .19), (.55, .13, .20), (.68, .16, .20), (.80, .18, .19))):   # belly and breast
    for k in range(4): x = (k + .5 * (i % 2)) * .085; p, n = K.hit(V(x, y, 0), V(x * .6, 0, 1.), .7); fringe(p, n, (x * .5, -1., .05), L_, .056, 'chest' if y > .6 else 'spine' if y > .40 else 'hips', .010 + .006 * i, p[0] > .012, rr.uniform(-1, 1) * .016 * (k > 0), .018, 7, 5)
def sleeve(a, c_, ts, angs, L_, W, bone, off=.010):
    T = unit(c_ - a); u = unit(np.cross(T, V(0, 0, 1.))); u = u if u[0] > 0 else -u; f_ = np.cross(u, T); f_ = f_ if f_[2] > 0 else -f_
    for i, t in enumerate(ts):
        for an in angs:
            an = np.radians(an + (25 if i % 2 else 0)); d = u * np.cos(an) + f_ * np.sin(an); o = lerp(a, c_, t); p, n = K.hit(o, d, .4)
            if np.linalg.norm(p - o) > .20: continue
            rear = smooth(.2, -.9, np.sin(an)); fringe(p, n, T * .7 + V(0, -.7, -.35 * rear), L_ * (1 + .6 * rear) * rr.uniform(.85, 1.15), W, bone, off + .007 * (len(ts) - i), True, rr.uniform(-1, 1) * .012, .014, 7, 5)
sleeve(S_, E_, (.80, .50, .20), (-115, -65, -15, 35, 85), .165, .046, 'faR'); sleeve(E_, W_, (.40, .04), (-120, -66, -12, 42, 96), .140, .040, 'fbR'); sleeve(N_, F_, (.02,), (-60, -10, 40, 90, 140), .150, .046, 'bbR'); sleeve(A_, N_, (.55,), (-30, 20, 70, 120), .160, .054, 'baR')
for t, r_ in ((.70, .15), (.15, .20)):
    for k in range(4): a = (k + .5 * (t > .5)) * .9; o = lerp(TL[0] + V(0, .03, .06), TL[2], t); p, n = K.hit(o, V(np.sin(a), np.cos(a), 0), .3); fringe(p, n, V(0, -.25, -1.), r_, .046, 'tail1' if t > .5 else 'tail0', .008, p[0] > .01, 0., .014, 7, 5)
for i, (zq, L_, w, off) in enumerate(((-.16, .300, .058, .018), (-.04, .270, .050, .026), (.060, .185, .036, .030))):   # hood
    for an in np.linspace(24 + 9 * (i % 2), 150, 7 - i): a = np.radians(an); p, n = K.hit(h(0, -.01, zq), V(np.sin(a), np.cos(a), 0), .4); drape(p, n, (np.sin(a) * .55, -1., -.35 + .35 * (i == 2)), L_ * .82 * (1 + .25 * (an > 110)) * rr.uniform(.85, 1.15), w * .82, 'hood', 'head', off * .5, True, rr.uniform(-1, 1) * .018, .018)
for k, (x, z, L_, W) in enumerate(((.0, .225, .17, .024), (.026, .215, .13, .016), (.046, .200, .16, .020), (.072, .175, .12, .016), (.096, .140, .15, .022), (.118, .10, .13, .018), (.0, .16, .20, .028), (.05, .12, .18, .028))): p, n = K.hit(h(x * 1.2, -.12, .045 + (z - .05) * .42), V(x * 3, -1, .02), .4); w = rr.uniform(-.03, .03); lock([p - n * .014, p + V(x * .3 + w * .3, -L_ * .30, .022), p + V(x * .5 - w, -L_ * .64, .010 + w * .5), p + V(x * .35 + w, -L_, -.018)], V(x * 5, .1, 1), W, 'beard', 'head', x > 0, .50, 8, 5, ([0, .15, .4, .7, .9, 1], [.7, 1., .9, .52, .22, .06]))
its = []
for i in range(70): a = np.radians(lerp(24, 152, (i + .5) / 70) + rr.uniform(-2, 2)); o_ = V(np.sin(a), np.cos(a), 0); z_ = rr.uniform(.35, .75); p, n = K.hit(h(0, -.03, .10 + rr.uniform(-.02, .03)), o_ + V(0, 0, z_ - .55 * smooth(1.35, 1.05, a)), .5); its.append((p - n * .004, unit(o_ * .8 + n * .35 + V(0, -.45, .15) + rr.normal(size=3) * .22), n, rr.uniform(.030, .058), rr.uniform(.004, .007)))
flats(its, 'hood', 'head', True)
for i in range(12): a = i * 2.4; r_ = .014 * np.sqrt(i); p, n = K.hit(h(np.sin(a) * r_ * 1.6, .10, -.02 + np.cos(a) * r_), V(np.sin(a) * .1, 1, np.cos(a) * .1), .4); g = unit(V(np.sin(a) * .7 + .25, 1., np.cos(a) * .6)); l = .105 * rr.uniform(.6, 1.2); lock([p - n * .010, p + g * l * .4, p + g * l * .8, p + g * l + V(.022, -.016, .010)], V(np.cos(a), .1, -np.sin(a)), .0105, 'hood', 'head', False, .4, 7, 5)   # hair that knows no comb
# ------------------------------------------------------------------ the fern out of one ear; the other has not unrolled yet
p, n = K.hit(h(.10, .070, .010), V(1, .25, .15), .4)
for d, L_, w in ((V(.72, .92, .10), .340, .078), (V(1., .28, .16), .235, .058), (V(.35, 1., -.12), .180, .046)): frond(p - n * .010, d, V(-.35, .10, 1.), L_, w, 'head', False, -.34, 12, 'fern', -.16)
p, n = K.hit(h(-.10, .080, .020), V(-1, .30, .20), .4); up = unit(V(-.62, 1., .10)); out = V(-1, 0, .10); l, cr = .115, .034; top = p + up * l; ce = top + out * cr; a = np.linspace(pi, pi - 2.5 * pi, 18); tube([p - n * .012, p + up * l * .5 + V(.006, 0, 0), p + up * l * .85 + V(.004, 0, 0)] + [ce + out * np.cos(q) * r_ + V(0, 1, 0) * np.sin(q) * r_ for q, r_ in zip(a, cr * np.linspace(1, .16, 18))], [.0125, .0110, .0090, .0080, .0070, .0085], 'sproutl', 'head', 38, 7)
# ------------------------------------------------------------------ the first piece of meadow, on the shoulders
its = []
for i in range(520):
    a, r = i * 2.39996, np.sqrt((i + .5) / 520); p, n = ground(np.sin(a) * r * .30, -.10 + np.cos(a) * r * .27); ed = smooth(.6, 1., r)
    if p[1] < .72 or np.linalg.norm(p - HC) < .20: continue
    for k in range(3): d = unit(n + V(0, .5, 0) + VR * .35 + V(rr.uniform(-.5, .5), 0, rr.uniform(-.5, .5)) * (.6 + ed)); its.append((p - n * .01, d, unit(np.cross(d, V(rr.uniform(-1, 1), .1, rr.uniform(-1, 1)))), rr.uniform(.030, .062), .0042))
blades(its, 'grass', 'chest')
for i in range(20):
    x, z = ((.17, .02), (-.16, -.02), (.02, -.24), (-.20, -.14))[i % 4]; p, n = ground(x + rr.normal() * .045, z + rr.normal() * .045)
    if p[1] > .74 and np.linalg.norm(p - HC) > .22: flower(p + n * .024, n + V(x * .6 + .2, .1, .5) * .6, rr.uniform(.018, .030), 'chest', 'petal' if i % 3 else 'lip')
for x, z, s_, a0 in ((-.17, .02, 1., -.8), (.22, -.10, .9, 1.5), (-.06, -.28, .9, 3.)):
    p, n = ground(x, z)
    for k in range(3): a = a0 + (k - 1.) * 1.05; frond(p, V(np.sin(a), 0, np.cos(a)) * .8 + n * .9, n, .110 * s_, .036 * s_, 'chest', False, -.55, 6)
# ------------------------------------------------------------------ the sapling: his twig, now with a will of its own
tp, tn = ground(.105, -.120); TR = [tp - V(0, .04, 0), tp + V(0, .12, 0) - VR * .030, tp + V(0, .25, .01) - VR * .012, tp + V(0, .355, .015) + VR * .050, tp + V(0, .42, .02) + VR * .130]; TT_, _, _ = tube(TR, [.036, .026, .021, .017, .009], 'trunk', 'chest', 28, 9, False, 0., 1., .10, 1.4)
for a, l in ((.4, .11), (1.7, .13), (2.9, .10), (4.2, .13), (5.4, .10)): q = [(lambda g: g[0] + g[1] * (.024 * (1 - t) ** 2 + .004 - .008 * t))(ground(tp[0] + np.sin(a + .5 * t) * (l * t + .01), tp[2] + np.cos(a + .5 * t) * (l * t + .01))) for t in (0., .3, .6, 1.)]; tube(q, [.017, .013, .009, .002], 'trunk', 'chest', 9, 6)   # its roots hold on to his shoulder
PF = [(VR * .02 + V(0, .455, .00), .108), (VR * .145 + V(0, .450, .02), .098), (VR * .255 + V(0, .405, .03), .074), (VR * -.085 + V(0, .390, .05), .072), (VR * .10 + V(0, .385, .11), .070)]; its = []
for o, r in PF[2:]: tube([TT_[17], lerp(TT_[21], tp + o, .55) + V(0, -.01, 0), tp + o - V(0, r * .3, 0)], [.010, .0075, .004], 'trunk', 'chest', 8, 5, False)
for o, r in PF:
    c_ = tp + o; egg(c_, V(1, .74, 1) * r * .88, 'inner', 'chest', False, (0, 1, 0), 6, 9, .12); m = int(6500 * r * r + 26)
    for i in range(m): y = 1 - 1.80 * (i + .5) / m; a = i * 2.39996; n = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)); its.append((c_ + n * V(1, .78, 1) * r * rr.uniform(.84, .98), VR * .9 + V(n[0], -.35 + .3 * (y < 0), n[2]) * .45 + n * .25 + rr.normal(size=3) * .22, n + V(0, .3, 0), rr.uniform(.040, .060), rr.uniform(.013, .018)))
flats(its, 'crown', 'chest', one=True); PDS = []
for o, l, s_ in ((VR * .200 + V(0, .385, .05), .055, .030), (VR * .055 + V(0, .370, .13), .080, .034), (VR * -.095 + V(0, .360, .05), .045, .026)): pod(tp + o, l, s_, 'chest'); PDS.append(tp + o - V(0, l + s_, 0))
# ------------------------------------------------------------------ two pebbles that hop along, moths round the light
borrow(G_, 'leaf_02', 'stone')
for i in range(3): f = -i * 2 * pi / 3; B(f'orb{i}', 'root', V(np.sin(f) * .5, .6, np.cos(f) * .5))
stone(V(-.62, .42, .52), .072, 'orb0', .6); stone(V(-.76, .24, .30), .046, 'orb1', 2.4)
for i in range(7): f = i * 2.39996; r = rr.uniform(.10, .26); moth(tp + V(np.sin(f) * r, rr.uniform(.30, .62), np.cos(f) * r + .06), rr.uniform(.024, .038), f'orb{i % 3}', V(-.3, .3, .9) + rr.normal(size=3) * .8, .4 + .25 * (i % 3))
# ------------------------------------------------------------------ paint
borrow(G_, 'leaf_02', 'sun', 'mossc', 'hgt', 'dots', 'mask', 'ST', 'stripe', 'lidm', 'lipline', 'nose', 'nostril', 'hand', 'at_h', 'rootm', 'sapm', 'furface', change={
    'sun': [('smooth(1.05, 1.75, P[:, 1])', 'smooth(.62, .98, P[:, 1])')], 'hgt': [('[.1, .6, 1.1, 1.6, 2.1], [.20, .32, .46, .62, .72]', '[.05, .35, .62, .90, 1.2], [.26, .36, .48, .62, .72]')],
    'dots': [('smooth(1.5, 1.62, P[:, 1])', 'smooth(.80, .88, P[:, 1])'), ('> .5)', '> .30)')], 'nose': [('V(0, -.050, .384)) / V(.054, .037, .044)', 'V(0, -.049, .326)) / V(.050, .034, .042)')], 'nostril': [('V(.025, -.058, .402)', 'V(.0225, -.056, .341)')],
    'hand': [('smooth(.30, .22,', 'smooth(.185, .135,'), ('(A[:, 2] > .55)', '(A[:, 2] > .34)'), ('smooth(.17, .11, A[:, 1])', 'smooth(.105, .070, A[:, 1])'), ('(A[:, 2] > -.2)', '(A[:, 2] > -.12)'), ('(A[:, 0] > .4)', '(A[:, 0] > .26)'), ('smooth(.24, .20,', 'smooth(.150, .125,')], 'at_h': [('V(0, -.10, .08)', 'V(0, -.06, .05)'), ('V(.06, -.05, .12)', 'V(.04, -.03, .07)')], 'sapm': [('(A[:, 2] > .4)', '(A[:, 2] > .25)')]})
def base(A, N, q, P): g = noise3(P, 64., 3); big = noise3(P, 8., 2); return np.ones(len(P)), mossc(P, N, hgt(P) + .42 * (g - .5) + .30 * (big - .5) + .10 * N[:, 1]), 0.
K._st = cKDTree(np.array([(K.hit(h(*(s_ * .3)), unit(s_ * .7), .5)[0] - K.hc) / H for s_ in ST]))
K.coat('#2f8f45', '#2f8f45', '#2f8f45', 'bare', .05, .8, tone=.10, gap=.3, nose=None, mouthc='#5a2a30', marks=[base, dots, rootm, sapm, mask, stripe, lidm, lipline, nose, nostril])
skin0, pal0 = K._skin, K._pal; borrow(G_, 'leaf_02', 'skin', 'pal', change={'skin': [('smooth(.24, .20,', 'smooth(.220, .183,')], 'pal': [('(P[:, 1] > 1.2)', '(P[:, 1] > .62)')]}); pal_ = pal
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal_(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p)
    if nm != 'lamp': lg = sum(np.exp(-(np.linalg.norm(P - q, axis=1) / .10) ** 2) for q in PDS); lg = np.clip(lg, 0, 1); c_ = mix(c_, HON, lg * .28); em = em + HON * (lg * .16)[:, None]
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.56, .64, .66); K.alive = .08
# ------------------------------------------------------------------ pose: one hand has just stepped on the claws of the other
from scipy.spatial.transform import Rotation
borrow(G_, 'leaf_02', 'step'); PO = {}
step('L', (S_, E_, W_), ('fa', 'fb', 'fc'), (.215, .050, .040), (.10, -.34, .06)); step('R', (S_, E_, W_), ('fa', 'fb', 'fc'), (-.030, 0, -.020), (0, -.16, 0))
K.pose = dict(chest=[.06, .02, 0], neck=[.06, .02, 0], head=[.16, .06, -.16], **PO)
from wonder import wonder
wonder(K, flow=['moss', 'beard', 'grass', 'crown', 'fern'], trace='blossoms', power='fcL', reach=.26)
K.save(res=.0068, tris=25000, head_tex=2.4)
