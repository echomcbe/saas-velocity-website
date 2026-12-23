"""LEAF 2, stage 1. TARRIT, the moss cushion that yawned.
One idea: he will not sleep without his twig. The twig has noticed, and has hung a small lantern on itself for the night.
Clear mark of the family: the tree with the lanterns (a twig in his paw, a sapling on the shoulder, a whole grove on the hill), the evening in his eyes, the fern of his brows (here still two rolled up curls).
Power: whatever he holds goes on growing. So far it is one twig, three leaves and one light.
Child: a round ball of green fuzz with a big heavy head, short arms, three soft claws, eyes that fall shut."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow, pelt
import hero
G_ = globals(); K = Beast('leaf_02_s1'); b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(6); HON = X('#ffc65a')
MOSS = ['#1c6a50', '#3a9a4e', '#79c850', '#bfe86c', '#f2f9b8']
for n in ('fuzz', 'sproutl', 'trunk', 'claw', 'leafy', 'curl', 'stalk'): K.pal(n, ['#2f8f45', '#8cc63c'], rough=.7)
K.pal('lamp', ['#ff7a3a', '#ffd76a', '#ff7a3a'], glow=.9); K.pal('moth', ['#eaffc0', '#a8f0a0', '#5fd0a0'], glow=.5); K.pal('bead', ['#ff9a4a', '#ffe08a'], glow=.35)
# ------------------------------------------------------------------ body: a cushion that has put out four short legs
K.S, K.L, K.H = .52, .2, 1.06; H = K.H; h = K.h; HC = K.hc = V(0, .600, .250); NK = V(0, .440, .150); K.nk = [NK, HC]; K.nb = NK
S_, E_, W_ = V(.185, .360, .130), V(.275, .210, .185), V(.232, .078, .330); A_, N_, F_ = V(.160, .215, -.185), V(.285, .175, -.060), V(.290, .064, .055)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .300, -.16]); B('spine', 'hips', [0, .350, -.05]); B('chest', 'spine', [0, .380, .07]); B('neck', 'chest', NK); B('head', 'neck', HC + V(0, -.08, -.10)); B('jaw', 'head', HC + V(0, -.10, .02))
K.tail = [V(0, .20, -.36), V(0, .17, -.42)]; B('tail0', 'hips', K.tail[0])
for n, par, js in (('f', 'chest', (S_, E_, W_)), ('b', 'hips', (A_, N_, F_))):
    for i, p in enumerate(js): K.pair(n + 'abc'[i], par if i == 0 else n + 'abc'[i - 1], p)
b.ell('spine', [0, .350, -.085], [.285, .305, .300], .08); b.ell('hips', [.110, .200, -.150], [.170, .165, .200], .08); b.ell('chest', [0, .345, .070], [.225, .235, .185], .08); b.cap('neck', NK, HC + V(0, -.03, -.06), .185, .190, .10); b.ell('hips', [0, .185, -.350], [.060, .055, .060], .05)
b.cap('faR', S_, E_, .092, .078, .05); b.cap('fbR', E_, W_ + V(0, .010, 0), .076, .060, .03); b.ell('fcR', W_ + V(0, -.026, .020), [.068, .048, .066], .025)
b.cap('baR', A_, N_, .120, .092, .06); b.cap('bbR', N_, F_, .086, .066, .04); b.ell('bcR', F_ + V(.006, -.020, .030), [.064, .042, .076], .025, rot(0, 18))
for x in (-.036, .002, .040): b.cap('fcR', W_ + V(x, -.020, .045), W_ + V(x * 1.1, -.036, .078), .030, .026, .012)
for x in (-.032, .002, .036): b.cap('bcR', F_ + V(.018 + x, -.022, .070), F_ + V(.028 + x * 1.1, -.036, .098), .026, .022, .010)
# ------------------------------------------------------------------ head: a round stone in moss, the face sits low, a small smile
c, e = K._c, K._e; K.nz = .25; K.nos = []
e('head', (0, .055, -.030), (.226, .212, .222), .06); e('head', (0, -.030, .090), (.188, .146, .130), .06); e('head', (.108, -.084, .088), (.082, .080, .088), .05); e('head', (0, -.078, .188), (.084, .054, .068), .045); e('head', (0, -.050, .243), (.034, .024, .022), .016)
b.cut('head', h(.0185, -.056, .264), V(.0075, .0062, .010) * H, .005 * H, rot(0, 0, -24)); e('jaw', (0, -.136, .150), (.078, .036, .084), .045); e('jaw', (0, -.134, .212), (.036, .014, .018), .014)
K.my = lambda P: K.hc[1] + H * (-.116 + .030 * np.clip(np.abs(P[:, 0]) / H / .082, 0, 1.15) ** 2)
K.decal((.104, -.004, .205), (.44, -.02, .89), .082, [(-1.02, -.16), (-.70, .08), (-.10, .17), (.50, .08), (1.04, -.22), (.92, -.48), (.44, -.74), (-.18, -.80), (-.78, -.54)], -12, .016, dict(top='#e0568c', low='#ffc850', pupil='#0a2a30', lash='#123a3c', slit=.52, tall=.54, iris=(.0, -.20, .72), edge=.026, glow=.25))
borrow(G_, 'leaf_02', 'evening_eye', 'eyes'); eyes_ = eyes; eyes0 = K._eyes; hero.eye_paint = evening_eye; K._eyes = eyes_
K.freeze()
borrow(G_, 'leaf_02', 'mesh', 'turnout', 'LP', 'leafg', 'tube', 'egg', 'pod', 'moth', 'hq')
# ------------------------------------------------------------------ three soft claws on every paw; on the left they close round the twig
def claws(bone, sg, w, items, r):
    for (x0, x1, l, cu) in items:
        p = w * V(sg, 1, 1) + V(sg * x0, -.034, .078); P = [p - V(0, 0, .030), p + V(sg * (x1 - x0) * .35, .008, l * .42), p + V(sg * (x1 - x0) * .85, .004, l * .84), p + V(sg * (x1 + cu - x0), -.010, l)]; P[-1][1] = max(P[-1][1], .008); K.hard2(P, np.array([.90, 1.02, .82, .42]) * r, 'claw', bone, False, n=14, seg=9, up=(1, 0, 0))
claws('fcR', 1, W_, ((-.036, -.040, .090, .004), (.002, .003, .102, .002), (.040, .046, .088, .000)), .0215); [claws('bc' + s_, sg, F_, ((-.004, -.008, .066, .0), (.030, .034, .074, .0), (.062, .074, .064, .0)), .0180) for s_, sg in (('R', 1), ('L', -1))]
claws('fcL', -1, W_, ((-.036, -.030, .074, .034), (.002, .002, .046, .0), (.040, .036, .074, -.034)), .0215)
# ------------------------------------------------------------------ the twig: crooked, three leaves, one light
TW0 = W_ * V(-1, 0, 1) + V(-.002, .012, .140); TWP = [TW0, TW0 + V(.004, .100, .002), TW0 + V(-.018, .235, -.004), TW0 + V(.010, .370, -.004), TW0 + V(-.014, .500, .004)]; CT, TT, _ = tube(TWP, [.0165, .0155, .0135, .0110, .0050], 'trunk', 'fcL', 26, 8, False, 0., 1., .10, 1.4)
def side(j, d, l, r): d = unit(V(*d)); return tube([CT[j], CT[j] + d * l * .5 + V(0, .006, 0), CT[j] + d * l], [r, r * .75, r * .35], 'trunk', 'fcL', 8, 6, False, .5, 1.)[0][-1]
q1 = side(17, (-.95, .62, .25), .125, .0085); q2 = side(12, (.85, .75, .20), .060, .0070)
OAK = ([0, .10, .22, .34, .46, .58, .72, .84, .94, 1.], [.10, .34, .74, .62, 1., .84, 1.02, .78, .52, .0])
for o, d, l, w, n in ((CT[-1], (-.35, .90, .25), .150, .052, (.25, .30, 1.)), (CT[-1], (.80, .42, .30), .125, .044, (-.2, .55, 1.)), (q2, (.80, .62, .15), .110, .040, (-.1, .4, 1.)), (q1, (-.62, .75, .20), .088, .032, (.3, .5, 1.))): d = unit(V(*d)); leafg([o - d * .006, o + d * l * .35 + V(0, .006, .008), o + d * l * .72 + V(0, .004, .008), o + d * l + V(0, -.010, .002)], V(*n), w, 'leafy', 'fcL', False, .26, .22, .05, 5, 15, 7, OAK, .003)
PDP = q1 + V(0, -.050 - .040, 0); pod(q1 + V(0, -.002, 0), .050, .040, 'fcL')
B('orb0', 'fcL', PDP); moth(PDP + V(-.050, .062, .060), .044, 'orb0', V(.5, .3, .6), .55); moth(PDP + V(.074, -.020, .040), .030, 'orb0', V(-.4, .5, .5), .8)
# ------------------------------------------------------------------ brows: two ferns that have not unrolled yet
for sg, l, tn in ((1, .110, 1.), (-1, .088, 1.)):
    p, n = K.hit(h(sg * .100, .115, .06), V(sg * .30, .80, .75), .4); up = unit(V(sg * .42, 1., .22)); out = V(sg, 0, .15); cr = .030 * l / .11; top = p + up * l; ce = top + out * cr; a = np.linspace(pi, pi - 2.5 * pi, 18); P = [p - n * .012, p + up * l * .45 - out * .008, p + up * l * .82 - out * .004] + [ce + out * np.cos(q) * r_ + V(0, 1, 0) * np.sin(q) * r_ for q, r_ in zip(a, cr * np.linspace(1, .16, 18))]; tube(P, [.0125, .0110, .0090, .0080, .0072, .0090], 'curl', 'head', 38, 7)
    for i, u in enumerate((.35, .62, .86)): o = p + up * l * u; d = unit(-out * (1 if i % 2 else -.7) + up * .7); leafg([o, o + d * .016, o + d * .034], V(0, .2, 1), .0085, 'curl', 'head', False, .3, .2, .0, 2, 5, 3, LP, .002)
# ------------------------------------------------------------------ moss sets fruit: fine stalks with amber beads on his back
SP = []
for i in range(60):
    a = i * 2.39996; r_ = np.sqrt((i + .5) / 60); d = V(np.sin(a) * r_, 1, np.cos(a) * r_ * 1.1 - .25); p, n = K.hit(V(0, .34, -.10), d, .6)
    if p[2] > .02 or any(np.linalg.norm(p - q) < .085 for q in SP) or len(SP) > 15: continue
    SP.append(p); l = rr.uniform(.075, .120); g = unit(n + V(0, .7, 0) + rr.normal(size=3) * .20); t_ = p + g * l; tube([p - n * .006, p + g * l * .55 + V(.004, 0, 0), t_], [.0030, .0026, .0024], 'stalk', 'spine', 6, 5); egg(t_ + g * .008, V(.0085, .0140, .0085), 'bead', 'spine', False, g + V(.4, -.2, .2), 5, 7)
# ------------------------------------------------------------------ the fuzz: soft and short, away from the face
NEAR = [('faR', S_, E_, .115), ('fbR', E_, W_, .100), ('baR', A_, N_, .145), ('bbR', N_, F_, .110)]
def seg(P, a, c_): d = c_ - a; u = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - u[:, None] * d, axis=1)
def boneat(P, N):
    o = np.where(P[:, 2] < -.18, 'hips', np.where(P[:, 2] < .04, 'spine', 'chest')).astype(object); bd = np.ones(len(P))
    for n, a, c_, r in NEAR: d = seg(P, a, c_) / r; m = (d < bd) & (P[:, 0] > .13); o[m] = n; bd = np.where(m, d, bd)
    o[(np.linalg.norm((P - HC) / V(1, .92, 1), axis=1) < .27) & (P[:, 1] > .40)] = 'head'; return o.astype(str)
def facearea(P): q = (P - HC) / H; return np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.040, .150)) / V(.178, .142, .20), axis=1)
def keep(P, N): f = facearea(P); return ((f > 1.07) | (P[:, 2] < HC[2])) & (np.linalg.norm(P - W_ - V(0, -.03, .03), axis=1) > .100) & (np.linalg.norm(P - F_ - V(0, -.03, .04), axis=1) > .102) & (P[:, 1] > .045 + .045 * (P[:, 0] > .16))
def flow(P, N):
    q = P - HC; hd = (np.linalg.norm(q / V(1, .92, 1), axis=1) < .27) & (P[:, 1] > .42); d = np.c_[P[:, 0] * .8, -.75 - .4 * (P[:, 1] < .3), -.9 + 0 * P[:, 0]]; r_ = np.c_[q[:, 0] * 1.0, q[:, 1] * .8 + .02, -.13 + 0 * q[:, 0]]; d = np.where(hd[:, None], r_ * 6, d); arm = (seg(P, S_, E_) < .12) | (seg(P, E_, W_) < .10); return np.where((arm & ~hd)[:, None], (W_ - S_) * 3 + V(0, -.2, -.3), d)
pelt(K, [0, .03, -.50], [.42, .92, .52], keep, flow, lambda P, N: np.where(np.linalg.norm((P - HC) / V(1, .92, 1), axis=1) < .27, .046 + .022 * smooth(.98, 1.3, facearea(P)), .070), lambda P, N: np.where(np.linalg.norm(P - HC, axis=1) < .27, .0220, .0265), boneat, lambda P, N: np.full(len(P), 'fuzz'), lift=.30, width=.150, sag=.12)
for i in range(9):   # the tuft on his crown, it stands
    a = i * 2.4; r_ = .012 + .010 * np.sqrt(i); p, n = K.hit(h(np.sin(a) * r_ * 1.6, .10, -.02 + np.cos(a) * r_), V(np.sin(a) * .1, 1, np.cos(a) * .1), .4); g = unit(V(np.sin(a) * .50, 1., np.cos(a) * .45 + .15)); l = .085 * rr.uniform(.75, 1.15); leafg([p - n * .008, p + g * l * .4, p + g * l * .8 + V(0, -.004, .006), p + g * l + V(np.sin(a) * .012, -.010, .012)], V(np.cos(a), .1, -np.sin(a)), .0085, 'fuzz', 'head', False, .3, .1, .0, 2, 6, 3, LP, .002)
# ------------------------------------------------------------------ paint
def furc(P, N):
    """fresh moss: deep between the blades, lime in the light, a milky belly, one dark line down the back where the hill will be"""
    g = noise3(P, 52., 3); big = noise3(P, 7., 2); v = .20 + .52 * smooth(.08, .80, P[:, 1]) + .34 * (g - .5) + .34 * (big - .5) + .08 * N[:, 1]; c_ = ramp(MOSS, np.clip(v, 0, 1)); un = smooth(.0, -.65, N[:, 1]) * smooth(.40, .20, P[:, 1]) + smooth(.35, .9, N[:, 2]) * smooth(.42, .34, P[:, 1]) * smooth(.17, .08, np.abs(P[:, 0])) * (P[:, 2] > .1); c_ = mix(c_, X('#f1f2bc'), np.clip(un, 0, 1) * .75)
    ln = smooth(.034, .014, np.abs(P[:, 0]) + .018 * (noise3(P, 24., 2) - .5)) * smooth(-.1, .3, N[:, 1] - 1.2 * N[:, 2]) * (P[:, 1] > .30); return mix(c_, X('#1f7a56'), ln * .70), g
def base(A, N, q, P): c_, g = furc(P, N); return np.ones(len(P)), c_ * .90, 0.
borrow(G_, 'leaf_02', 'mask', 'blush', 'stripe', 'lidm', 'lipline', 'nose', 'nostril', 'furface', change={
    'mask': [('V(0, -.030, .150)) / V(.190, .165, .200)', 'V(0, -.040, .150)) / V(.186, .150, .200)')], 'blush': [('V(.118, -.095, .19)', 'V(.122, -.100, .165)'), ('* .30', '* .55')],
    'stripe': [('[.008, .038, .050, .038, .006]', '[.0005, .002, .036, .044, .014]'), ("['#0a3f46', '#0f6a60', '#1f9068']", "['#14605a', '#1f8a62', '#4fb45c']")],
    'lidm': [('smooth(.16, -.06, d - .52) * up * .95', 'smooth(.10, -.06, d - .30) * up * .80'), ("X('#2f9a72'), X('#14625a')", "X('#a8c878'), X('#4c9a64')")],
    'lipline': [('smooth(.096, .080, a)', 'smooth(.088, .070, a)'), ('[0, .04, .070, .094], [.0066, .0056, .0036, .0014]', '[0, .04, .065, .086], [.0062, .0052, .0034, .0014]')],
    'nose': [('V(0, -.034, .285)) / V(.056, .038, .046)', 'V(0, -.047, .250)) / V(.046, .030, .040)')], 'nostril': [('V(.024, -.044, .304)) / V(.013, .011, .020)', 'V(.0185, -.056, .264)) / V(.0105, .0085, .016)')]})
ST = catmull([V(.044, .036, .232), V(.082, .010, .216), V(.140, -.022, .176), V(.178, -.080, .110), V(.190, -.150, .040)], 120); K._st = cKDTree(np.array([(K.hit(h(*(s_ * .3)), unit(s_ * .7), .5)[0] - K.hc) / H for s_ in ST]))
def paws(A, N, q, P): d = np.minimum(np.linalg.norm(A - W_ - V(0, -.03, .035), axis=1) - .082, np.linalg.norm(A - F_ - V(.008, -.03, .045), axis=1) - .088); return smooth(.012, -.010, d + .022 * (noise3(P, 40., 2) - .5)), mix(X('#7a5a50'), X('#c09a78'), np.clip(.45 + 1.1 * (noise3(P * V(1, 1, .3), 60., 2) - .5) + .3 * N[:, 1], 0, 1)), 0.
K.coat('#2f8f45', '#2f8f45', '#2f8f45', 'bare', .05, .8, tone=.06, gap=.3, nose=None, mouthc='#5a2a30', marks=[base, paws, mask, blush, stripe, lidm, lipline, nose, nostril])
skin0, pal0 = K._skin, K._pal
def skin(P, N): c_, hm, ro, em = skin0(P, N); fc = smooth(.25, .21, np.linalg.norm((P - K.hc - V(0, -.04, .16) * H), axis=1)); fu = furface(P) * fc; return np.clip(c_ * (1 + .75 * fu)[:, None], 0, 1), hm + .0060 * fu + .006 * (noise3(P, 110., 3) - .5) * (1 - fc), ro * 0 + .84, em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p); s_ = np.abs(x - .5) * 2; one = np.ones(len(t))
    if nm == 'fuzz': c_, g = furc(P, N); c_ = c_ * (.84 + .30 * smooth(.0, .8, t))[:, None]; c_ = mix(c_, X('#eaf9a8'), smooth(.55, 1., t) * .32); em = c_ * (.07 + .07 * t)[:, None]; ro = one * .80
    elif nm == 'leafy': vn = np.maximum(smooth(.11, .03, s_), smooth(.10, .03, np.abs(((t - s_ * .20) * 5 % 1) - .5)) * .7 * smooth(1., .7, s_)); c_ = ramp(['#1f8a4a', '#5cc84a', '#c4ee62'], np.clip(t * .75 + .30 * s_ + .3 * (noise3(P, 30., 2) - .5), 0, 1)); c_ = mix(c_, X('#f6ffc0'), vn * .75); em = c_ * (.07 + .16 * vn)[:, None]
    elif nm == 'curl': c_ = ramp(['#1f7a48', '#4fb848', '#a8e25a', '#f0fba0'], np.clip(t * 1.05 + .25 * (noise3(P, 40., 2) - .5), 0, 1)); em = c_ * (.06 + .14 * t)[:, None]
    elif nm == 'stalk': c_ = ramp(['#4f9a3c', '#c86a4a', '#ff9a5a'], t); em = c_ * .10
    elif nm == 'sproutl': c_ = ramp(['#4fb848', '#b4e65a'], t); em = c_ * .06
    elif nm == 'trunk': a = x * 2 * pi; g = noise3(np.c_[np.cos(a) * 1.6, np.sin(a) * 1.6, t * 9.], 2.4, 3); c_ = ramp(['#3a2636', '#6e4a4a', '#a87a5c', '#8fc05a'], np.clip(.15 + .62 * t + 1.0 * (g - .5), 0, 1)); hm = hm + .003 * (g - .5); ro = one * .7
    elif nm == 'claw': a = x * 2 * pi; g = noise3(np.c_[P[:, 0] * 9, t * 2., P[:, 1] * 9], 4.6, 3); c_ = ramp(['#8a6250', '#c89a74', '#f2d8a8', '#fff4d4'], np.clip(t * .95 + .30 * (g - .5) + .06, 0, 1)); ro = one * .55
    elif nm == 'lamp': q = x * 5; rb = smooth(.10, .02, np.abs((q + .5) % 1 - .5)); nt = smooth(.075, .02, np.abs(noise3(P, 60., 2) - .5)); k = smooth(.0, .30, t) * smooth(1., .62, t); c_ = ramp(['#ff7a2e', '#ffa63c', '#ffd766', '#fff3b4'], np.clip(.12 + k * .95 - .12 * noise3(P, 9., 2), 0, 1)); c_ = mix(c_, X('#e2541e'), np.maximum(rb, nt * .5) * .60); em = c_ * (.40 + .70 * k ** 2)[:, None]
    elif nm == 'moth': k = np.hypot((x - .5) * 2.2, (t - .62) * 2.6); c_ = ramp(['#d4ffd0', '#8fe8b0', '#3fb898'], np.clip(t * .8 + .3 * s_, 0, 1)); c_ = mix(c_, X('#fff6c0'), smooth(.42, .30, k)); c_ = mix(c_, X('#f07aa8'), smooth(.22, .12, k)); em = c_ * .55
    if nm != 'lamp': lg = np.exp(-(np.linalg.norm(P - PDP, axis=1) / .13) ** 2); c_ = mix(c_, HON, lg * .28); em = em + HON * (lg * .16)[:, None]
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.66, .72, .74); K.alive = .08
# ------------------------------------------------------------------ pose: half asleep, the light held up beside his cheek
from scipy.spatial.transform import Rotation
borrow(G_, 'leaf_02', 'step'); PO = {}
step('L', (S_, E_, W_), ('fa', 'fb', 'fc'), (-.050, .105, .020), (-.10, .10, .16)); step('R', (S_, E_, W_), ('fa', 'fb', 'fc'), (.010, 0, .015))
K.pose = dict(neck=[.04, .06, 0], head=[.05, .02, .20], root=[0, -.10, 0], **PO)
from wonder import wonder
wonder(K, flow=[('fuzz', .25), ('leafy', .5)], trace='blossoms', power=tuple(PDP), reach=.10)
K.save(res=.0052, tris=24000, head_tex=2.4)
