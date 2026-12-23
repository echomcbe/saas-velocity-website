"""ICE L2. YETHARON, the King Who Walks Alone.
ONE IDEA: a snow mountain that stood up. Peaks for shoulders, a pine wood on them, a frozen waterfall for a beard, and at its hip a few windows still have light.
CANNOT BE: over its raised arm hangs an avalanche that never falls.
Power: the held avalanche above the raised hand, Hold Up the Mountain and Half a Mountain.
ANIMAL: great ape of snow. Long arms, short legs, small low head with a shy look.
MOTIF: the peak (shoulders, crown, knuckles). FLOW: down from the peaks through the beard.
COLOUR: white snow, indigo skin, aqua ice, window gold.
DIFFERS: the only one upright on two legs, a triangle with its broad side up; its magic is a landscape."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_L2'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(22); K.shade = (.55, .56, .92)
tn('aqua', ['#1f7fb8', '#54d0ea', '#c4f8ff', '#ffffff'], glow=(.03, .35), rough=.25); tn('rock', ['#2f2c62', '#4f4f94', '#e9f1ff', '#ffffff'], rough=.7); tn('pine', ['#123a44', '#1f5a5a', '#e4f2f4'], barbs=.3); tn('furl', ['#aebcf0', '#eaf1ff', '#ffffff'], barbs=.3); tn('win', ['#ffd070', '#ffe9a8'], glow=.9); tn('hut', ['#4a3560', '#6a4c74']); tn('lid', ['#201c4c', '#3c3878', '#5a56a0'])
H = .92; hc = V(0, 2.02, .50); K.H, K.hc, K.S, K.L = H, hc, 1.8, .4; h = K.h; K.nb = V(0, 1.92, .20); K.nk = [K.nb, hc]; K.tail = [V(0, .9, -.4), V(0, .8, -.5)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .92, -.05)); B('spine', 'hips', V(0, 1.20, 0)); B('chest', 'spine', V(0, 1.55, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.08, -.14)); B('jaw', 'head', h(0, -.12, .02))
b.ell('hips', V(0, .92, -.05), [.46, .32, .38], .1); b.ell('spine', V(0, 1.24, .02), [.54, .38, .44], .1); b.ell('chest', V(0, 1.66, .0), [.74, .46, .48], .12); b.ell('chest', V(.60, 1.98, -.08), [.36, .30, .34], .08); b.cap('neck', V(0, 1.86, .10), h(0, -.02, -.08), .30, .20, .1)
K.limb('b', 'hips', [(.28, .88, -.02), (.40, .48, .10), (.40, .12, .0)], [.27, .20, .17], None, bulge=(1.15, 1.1)); b.ell('bbR', V(.41, .09, .12), [.20, .10, .30], .05)
AR = [(.80, 1.86, .0), (1.12, 1.26, .10), (1.18, .66, .26)]; K.limb('f', 'chest', AR, [.24, .19, .20], None, bulge=(1.2, 1.35)); K.pair('fc', 'fb', V(*AR[2])); b.ell('fcR', V(1.19, .52, .30), [.20, .20, .21], .06)
for i in range(4): x = 1.05 + .095 * i; b.cap('fcR', V(x, .46, .44), V(x, .33, .43), .070, .062, .02); b.cap('fcR', V(x, .33, .43), V(x - .01, .27, .34), .060, .050, .02)
b.cap('fcR', V(1.02, .54, .36), V(1.00, .38, .50), .064, .050, .03)
e, cc = K._e, K._c; e('head', (0, .05, -.04), (.205, .215, .22), .06); e('head', (0, -.060, .110), (.170, .150, .120), .06); cc('head', (.03, .095, .160), (.170, .085, .100), .046, .038, .05); e('head', (0, -.035, .215), (.060, .040, .040), .04); e('head', (0, -.130, .165), (.110, .070, .080), .05); b.ell('head', h(.026, -.040, .252), V(.014, .012, .020) * H, .008, None, -1); b.cut('jaw', h(0, -.140, .23), np.array([.080, .0045, .08]) * H, .008, rot(4))
orb(K, (.092, .030, .170), (.42, -.02, .91), .0430, ['#d4fbff', '#62dcf0', '#2a7fc0', '#1f1c58'], pupil=.46)
# ================================================================ the mountain: peaks on the shoulders, one range from left to right, higher behind the head
def peak(c, d, L_, r, sd, bn, mirror=False):
    """A rocky summit: a cone with ridges, white where snow lies."""
    d = unit(d); Q = align(d); m, n = 9, 25; t = np.linspace(0, 1, m); a = np.linspace(0, TAU, n); rd = np.array([(1 + .24 * np.sin(5 * a + sd) + .13 * np.sin(11 * a + 2 * sd)) * r * (1 - q) ** 1.25 + .004 for q in t]); G = np.array([V(*c) + d * L_ * q + (Q[:, 0] * np.cos(a)[:, None] + Q[:, 2] * np.sin(a)[:, None]) * rd[i][:, None] for i, q in enumerate(t)]); N = unit3((Q[:, 0] * np.cos(a)[:, None] + Q[:, 2] * np.sin(a)[:, None]))[None] + d * .5; S.grid('peak', G, np.broadcast_to(N, G.shape), np.tile(t[:, None], (1, n)), np.tile(a[None] / TAU, (m, 1)), bn, mirror)
def pk(t, x): a = x * PI; n_ = noise3(np.c_[(np.cos(a) * 2.5).ravel(), (np.sin(a) * 2.5).ravel(), (t * 3).ravel()], 1., 4).reshape(t.shape) - .5; rd = np.sin(5 * a) * .5 + n_ * 1.6; sn = smooth(-.12, .10, rd + 1.1 * (t - .42)); c = mix(R3(['#2c2a60', '#5450a0', '#7f86cc'], .5 + n_), R3(['#dfe8ff', '#ffffff'], .5 + n_), sn); return c, np.ones(t.shape), c * .04
S.tex('peak', 512, 768, pk, blend=False, rough=.85)
for i, (x, y, z, L_, r, tl) in enumerate(((.52, 2.08, -.16, .78, .34, .10), (.86, 2.04, -.10, .56, .30, .34), (.22, 2.06, -.28, .98, .36, .02), (1.02, 1.88, .04, .30, .20, .60), (.68, 2.06, .12, .34, .20, .15))):
    for s_ in (1, -1): peak((x * s_, y - .04, z), V(tl * s_, 1, -.10), L_ * (1. if s_ > 0 else .84 + .1 * (i % 2)), r, i * 2.7 + s_, 'chest')
def pine(p, s, bn):
    for k in range(3): q = p + V(0, s * (.18 + .27 * k), 0); K.hard2([q, q + V(0, s * .10, 0), q + V(0, s * .42, 0)], np.array([.24 - .055 * k, .19 - .05 * k, .004]) * s, 'pine', bn, mirror=False, n=7, seg=9)
for i in range(34):
    s_ = 1 if i % 2 else -1; x = rg.uniform(.42, 1.06) * s_; z = rg.uniform(.02, .36); o = V(x, 2.7, z); p, n = K.rays(V(.60 * s_, 1.95, -.02), o - V(0, .35, 0) - V(.60 * s_, 1.95, -.02), 1.2); pine(p[0] - V(0, .04, 0), rg.uniform(.20, .34), 'chest')
for i, (x, l) in enumerate(((0, .30), (.075, .24), (.140, .20), (.190, .13))): K.crystal(h(x, .21 - x * .35, .06 - x * .5), V(x * 1.8, 1, .05), l * H, .040, 'aqua', 'head', mirror=x > 0, twist=i)
# ================================================================ the beard: a frozen waterfall, and long snow for a coat
S.tex('fall', 1024, 384, torn(['#ffffff', '#d4fbff', '#8fe6f6', '#4fb8e0', '#bfeaff'], 4.4, .86, .16, .5), blend=False, rough=.4)
for i in range(17):
    u = lerp(-1, 1, i / 16.); p = h(.165 * np.sin(u * 1.5), -.135 + .16 * abs(u) ** 2, .235 * np.cos(u * 1.25)); l = lerp(1.15, .45, abs(u) ** 1.3) * rg.uniform(.9, 1.1); S.ribbon('fall', line([p, p + V(u * .06, -.10, .12), p + V(u * .14, -l * .55, .14), p + V(u * .17, -l, .05)], 14), X_ + V(0, 0, -.5 * u), [.045, .075, .075, .05], 'jaw', n=5, cup=.35, wave=.10, ph=i)
for i in range(13): u = lerp(-1, 1, i / 12.); p = h(.15 * np.sin(u * 1.4), -.17, .24 * np.cos(u * 1.2)); K.hard2([p, p + V(u * .10, -.35 * (1 - .5 * abs(u)), .16), p + V(u * .15, -(1.05 - .55 * abs(u)) * rg.uniform(.75, 1.05), .13)], [.028, .032, .002], 'aqua', 'jaw', mirror=False, n=12, seg=7)
def f_keep(P, N): return (P[:, 1] > .24) & ~((P[:, 1] < .74) & (P[:, 0] > .85)) & (np.linalg.norm((P - hc) / H - V(0, -.02, .16), axis=1) > .24)
pelt(K, (0, .1, -.7), (1.6, 2.4, .8), f_keep, lambda P, N: np.tile(V(0, -1, .05), (len(P), 1)) + N * .1, lambda P, N: np.where(P[:, 1] > 1.8, .15, .24), lambda P, N: np.where(P[:, 1] > 1.8, .055, .072), lambda P, N: np.select([P[:, 0] > .74 + .10 * smooth(1.9, 1.3, P[:, 1]), P[:, 1] > 1.42, P[:, 1] > 1.05, P[:, 1] > .78], [np.where(P[:, 1] > 1.26, 'faR', 'fbR'), 'chest', 'spine', 'hips'], np.where(P[:, 1] > .48, 'baR', 'bbR')), lambda P, N: np.where(noise3(P, 6., 2) > .60, 'furl', 'furl'), lift=.14, width=.24, sag=.05)
# ================================================================ lit windows at the hip: three small houses in a fold of the snow
for x, y, s in ((.36, .98, .12), (.20, .90, .095), (.50, .84, .085)):
    p, n = K.rays(V(x, y, .0), V(0, 0, 1.), 1.2); p = p[0]; S.tex('hut', 128, 128, lambda t, x: (lambda w, rf: (mix(mix(np.broadcast_to(hexc('#4a3868'), (*t.shape, 3)), hexc('#ffd878'), w), V(1, 1, 1), rf), ((t > .5) | (np.abs(x) < 1.7 * t)).astype(float) * 1., mix(np.zeros((*t.shape, 3)), hexc('#ffc860') * .95, w)))(((np.abs(np.abs(x) - .42) < .20) & (np.abs(t - .74) < .11)).astype(float), (t < .52).astype(float)), blend=False); S.card('hut', p + V(0, s * .5, .11), s, 'hips', face=unit(V(.35, .05, 1)))
# ================================================================ the avalanche that never falls: over the raised right-hand side of the picture
S.tex('ava', 1024, 512, torn(['#ffffff', '#f1f6ff', '#c9d9ff', '#93a4f2', '#6f66d8'], 9.4, .70, .08), blend=False); B('veil0', 'chest', V(1.1, 3.4, .1))
AC = line([V(.10, 3.30, -.45), V(.62, 3.72, -.20), V(1.35, 3.78, .10), V(2.00, 3.30, .35)], 40)
for i in range(64): u = rg.random(); p = AC[int(u * 39)] + V(*rg.normal(0, .10, 3)); l = rg.uniform(.45, .85); d = V(rg.uniform(-.15, .5), -.35, rg.uniform(.1, .7)); S.ribbon('ava', line([p + V(-.18, .10, -.22), p, p + V(.16, .02, .16) + d * .2, p + V(.22, -.22, .24) + d * l * .6], 13), V(1, .15, -.6), [.09, .17, .18, .13], 'veil0', n=5, cup=.55, wave=.12, ph=i)
for i in range(16): u = rg.random(); K.crystal(AC[int(u * 39)] + V(*rg.normal(0, .16, 3)), V(*rg.normal(0, 1, 3)), rg.uniform(.10, .22), rg.uniform(.05, .09), 'aqua' if i % 3 else 'rock', 'veil0', mirror=False, twist=i)
def skin(A, N, q, P): f = smooth(1.1, .95, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.02, .18)) / V(.20, .19, .16), axis=1)); return f, '#3f3a8c', .0
def fist(A, N, q, P): return smooth(.74, .62, A[:, 1]) * smooth(.80, .90, A[:, 0]), mix(np.broadcast_to(hexc('#4fc4e6'), (len(P), 3)), hexc('#d9fbff'), smooth(.4, .65, noise3(P, 5., 3))), .16
K.coat('#e9f0ff', '#d4e0ff', '#aab8f0', 'fur', .05, .6, tone=.10, gap=.2, nose='#2a2560', mouthc='#1c1846', marks=[skin, fist])
K.pose = dict(chest=[.04, .0, .0], neck=[.10, 0, 0], head=[.06, .22, .12], spine=[.02, 0, 0]); G = eulerm(*K.pose['chest']) @ eulerm(*K.pose['spine']); aim_chain(K, ['faR', 'fbR'], [V(*q) for q in AR], [V(.55, .80, .15), V(.10, 1, .08)], G); aim_chain(K, ['faL', 'fbL'], [V(*q) * V(-1, 1, 1) for q in AR], [V(-.30, -1, .10), V(.02, -1, .30)], G); K.extra = dict(lid='#5a56a0')
from wonder import wonder
wonder(K, trace='frost', power=(1.2, 3.5, .1), reach=.50)
K.save(res=.0110, tris=36000)
