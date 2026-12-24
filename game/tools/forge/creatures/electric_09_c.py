"""ELECTRIC 09, TEMPETREL, grown: the bird who walks ahead of weather. A storm falcon in a cloak of night violet. The cloak is his folded wings, and inside it he carries the storm; he lifts one side, and you look into it. The spark he had on his breast as a chick has become a whole bolt."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#8fbcff'; g = np.random.default_rng(9)
H = 1.24; Y = .74; K, F = bones('electric_09', ('#4f8cff', '#eaf4ff'), Y, (.20, .20, .34), 62, [(0, .99, .085), (0, 1.07, .115)], (0, 1.150, .165), H); b, h = K.b, K.h
# chest thrown forward, a real neck, the back falls in one line into the tail
b.ell('chest', (0, .800, .098), (.188, .205, .185), .07, rot(-20)); b.ell('chest', (0, .885, .010), (.178, .120, .135), .07); b.ell('spine', (0, .620, .000), (.158, .200, .150), .09); b.cap('hips', (0, .480, -.070), (0, .345, -.230), .118, .040, .08); b.cap('neck', (0, .930, .050), (0, 1.080, .125), .138, .112, .07); b.ell('head', K.hc, (.158, .143, .186), .05); b.cap('head', h(0, -.012, .09), h(0, -.030, .170), .080, .050, .04)
b.cap('head', h(.030, .066, .118), h(.098, .050, .030), .026, .016, .022)      # the heavy brow, it ends inside the skull
b.ell('hips', (.088, .375, .015), (.086, .150, .100), .06); K.freeze()
F.fn('horn_', lambda p, t, x, P, N: (ramp(['#ffd070', '#ffb23a', '#e08a22', '#4a3040'], t), 0 * t, 0 * t + .30, ramp(['#ffd070', '#ffb23a', '#000000', '#000000'], t) * .10)); bill(K, F, [(.006, .148), (.010, .200), (-.012, .238), (-.060, .240)], .043, 'horn_', low=[(-.020, .146), (-.026, .186), (-.036, .212)], flat=1.0)
kind_eye(K, F, h(0, .020, .06), (.72, .0, .69), .054, ('#16307c', '#3f8cff', '#c8ecff'), lid=('#1c1a55', '#2e2c80', '#4048a8'), hi=35, lo=44, tilt=11, sink=.80, pupil=.58, look=(.60, .0, .80), glow=.4)
# ------------------------------------------------------------ the cloak
OUT = ('#241f68', '#34349a', '#4c5cd0'); F.fn('cloak', feather(OUT, '#7f9cf0', '#6a78d8')); F.fn('cloakl', feather(('#241f68', '#3438a0', '#4a6ae0', '#8fc0ff'), '#a9d0ff', '#8fb4ff', .30, .80))
def cl(ph, y, o=0.): s = np.clip((1.02 - y) / .80, 0, 1.1); rx, rz = np.interp(s, [0, .25, .7, 1], [.128, .200, .226, .232]) + o, np.interp(s, [0, .25, .7, 1], [.125, .176, .186, .198]) + o; a = np.radians(ph); return V(rx * np.sin(a), y, .050 - .13 * s + rz * np.cos(a))
CUT = [170, 133, 99, 66]; BN = ['wa', 'wb', 'wc', 'wd']; pr = 'chest'      # four bones round the body: opened, they unroll the cloak like a curtain
for q, a in zip(BN, CUT): K.pair(q, pr, cl(a, .985)); pr = q
bone_of = lambda ph: BN[int(np.sum(ph < np.array(CUT[1:])))] + 'R'
CE = [152, 116, 82, 50]; WT = lambda ph: {q + 'R': np.interp(-ph, -np.array(CE, float), np.eye(4)[i]) for i, q in enumerate(BN)}
for j in range(3): F.glass(f'tip{j}', bolt_tip(20 + j), 512, .6)
ROWS = ((.615, .43, .064, 12, 10), (.745, .30, .062, 12, 8), (.850, .23, .056, 12, 7), (.930, .175, .050, 11, 7), (.990, .125, .044, 10, 6))      # long at the hem, short on the shoulder
for r, (y, l, w, nr, m) in enumerate(ROWS):
    for i in range(nr):
        t = (i + .5 * (r % 2) + .15) / (nr - .2); ph = lerp(42, 172, t); l_ = l * g.uniform(.93, 1.07) * (1 - .10 * np.sin(np.pi * t) * (r == 0)); y_ = y + g.uniform(-.008, .008); o = .005 + .005 * r; p = cl(ph, y_, o); a = np.radians(ph); n = unit(V(np.sin(a), .22, np.cos(a))); tg = V(np.cos(a), 0, -np.sin(a)); d = unit(cl(ph, y_ - l_ * .8, o + .004) - p + tg * l_ * g.uniform(.06, .16)); sd = g.uniform(-.05, .05); bn = bone_of(ph)
        K.leaf(p, d, n, l_, w * g.uniform(.95, 1.05), 'cloakl' if r == 0 else 'cloak', bn, 'feather', .045, sd, .12, thick=.0028, m=m, grow=False)
        if r == 0: tip(K, F, f'tip{i % 3}', p, d, n, l_, w * .98, bn, .66, 1.22, .045, sd)
for i in range(10): y = lerp(.965, .40, i / 9); p = cl(40, y, .004); a = np.radians(30); K.leaf(p, (.03, -1, -.08), (np.sin(a), .15, np.cos(a)), .125, .030, 'cloak', 'wdR', 'feather', .02, 0, .15, thick=.003, m=6, grow=False)      # small feathers over the front edge
# the lining: a night storm. Clouds at the back, lit from the bolts; the bolts hang on a second sheet before them
SW, SH = .60, .78; BT = storm_tree(5, (.10, -.01), (.27, .77), .0062, 6, .060, .44, 2) + storm_tree(11, (.33, .02), (.50, .62), .0036, 5, .07, .42, 1); LT = light_of(BT, .001)
def clouds(u, v):
    x, y = u * SW, v * SH; Q = np.stack([x * 6, y * 9, 0 * x], 1); wx, wy = noise3(Q, 1., 3) - .5, noise3(Q + 7, 1., 3) - .5; n = noise3(np.stack([x * 7 + wx * 2.6, y * 11 + wy * 2.6, 0 * x + 3], 1), 1., 5); n2 = noise3(np.stack([x * 7 + wx * 2.6 + .10, y * 11 + wy * 2.6 - .22, 0 * x + 3], 1), 1., 5); puff = np.clip((n - .30) * 2.3, 0, 1); lit = np.clip(.5 + (n - n2) * 5.5, 0, 1)      # light from above right
    core, d, w = LT(np.c_[x, y]); gl = np.exp(-d / .075); c = ramp(['#17175a', '#2a2a8c', '#4147bc', '#6d7ee6'], np.clip(.10 + puff * .46 + (lit - .5) * .55 * puff + .16 * v, 0, 1)); c = mix(c, ramp(['#4a68e8', '#9cc4ff', '#f2f8ff'], np.clip(puff * .55 + lit * .45, 0, 1)), np.clip(gl * (.30 + .85 * puff), 0, 1)); st_ = smooth(.80, .86, noise3(np.stack([x * 95, y * 95, 0 * x], 1), 1., 1)) * smooth(.30, .10, puff) * smooth(.5, .1, v); c = mix(c, hexc('#ffffff'), st_); hem = smooth(.90, .99, v) + smooth(.06, .0, u); c = mix(c, hexc('#7fb0ff'), np.clip(hem, 0, 1) * .5)
    return c, c * (.42 + .75 * gl * puff)[:, None], smooth(1.0, .975, v + .02 * np.sin(u * 75)) * smooth(0, .004, u)
def bolts(u, v): core, d, w = LT(np.c_[u * SW, v * SH]); near = np.exp(-(d / (w * 2.4 + .0025)) ** 1.3); far = np.exp(-d / .022) * .30; c = mix(ramp(['#5f9cff', '#a9d0ff', '#ffffff'], np.clip(near, 0, 1)), hexc('#ffffff'), core); return c, c * np.max([core, near * .8, far], 0)[:, None], np.max([core, near * .8, far], 0) * smooth(1., .94, v) * smooth(0, .02, u)
F.glass('storm', clouds, 1024, .8, cull=.0); F.glass('bolts', bolts, 1024, .8, cull=.004); PH, YS = np.linspace(38, 174, 25), np.linspace(.990, .205, 19)
F.pane('storm', np.array([[cl(a, y, -.004) for a in PH] for y in YS]), None, WT(np.tile(PH, 19)), True); F.pane('bolts', np.array([[cl(a, y, -.022) for a in PH] for y in YS]), None, WT(np.tile(PH, 19)), True)
# ------------------------------------------------------------ the forked tail of the story: two long swept tails that end in lightning
F.fn('tailf', feather(('#241f68', '#2f3498', '#4668dc', '#9cc8ff'), '#8fb8ff', '#7f9cf0', .3, .78)); K.pair('tfa', 'tail0', (.028, .345, -.235))
for x, l, w, sd in ((.10, .24, .044, 0.), (.20, .33, .044, .02), (.31, .43, .042, .10), (.40, .56, .038, .20)): p = V(.012 + x * .07, .350 - x * .02, -.215); d = unit(V(x, -.36, -.93)); K.leaf(p, d, (0, .93, -.36), l, w, 'tailf', 'tfaR', 'feather', .10, -sd, .12, thick=.003, m=11, grow=False); tip(K, F, f'tip{int(x * 10) % 3}', p, d, (0, .93, -.36), l, w, 'tfaR', .66, 1.30, .10, -sd)
F.fn('foot', lambda p, t, x, P, N: (ramp(['#e8942a', '#ffb23a', '#ffe0a0'], t), .0006 * np.sin(P[:, 1] * 420), 0 * t + .42, ramp(['#e8942a', '#ffb23a', '#ffe0a0'], t) * (.12 + .5 * smooth(.03, 0, P[:, 1]))[:, None])); feet(K, F, (.092, .330, .015), (.098, .034, .025), .122, 'foot', .021, knee=.015)
# ------------------------------------------------------------ the breast: pale feathers, and the bolt burns under them
B3 = light_of(storm_tree(8, (-.004, -.985), (.030, -.560), .0070, 4, .075, .42, 1), .001); bl = lambda P: B3(np.c_[P[:, 0], -P[:, 1]])
def breast(p, t, x, P, N): core, d, w = bl(P); nr = np.exp(-(d / .030) ** 1.3); a = np.clip(x, 0, 1); c = ramp(['#8f9ee0', '#cdd8fc', '#f2f5ff'], np.clip(t * 1.25, 0, 1)); hem = np.maximum(smooth(.78, .98, a), smooth(.90, .99, t)); c = c * (1 - .10 * hem)[:, None]; c = mix(c, hexc('#d4e8ff'), nr * .8); thin = np.clip(core * smooth(1., .55, t) * 1.1, 0, 1); c = mix(c, hexc('#ffffff'), thin); return c, 0 * t, 0 * t + .6, hexc('#6fa8ff')[None] * (nr * (.30 + .55 * hem))[:, None] + hexc('#f0f8ff')[None] * (thin * .9)[:, None]
F.fn('breast', breast); k = 0; K.SHAPES['scale'] = ([0, .25, .6, .85, 1], [.45, .9, 1., .74, .12])
for r, y in enumerate(np.arange(1.015, .47, -.036)):
    na = 9 if y > .6 else 7
    for i in range(na):
        az = np.radians(lerp(-64, 64, (i + .5 * (r % 2)) / (na - .5)) + g.uniform(-2, 2)); dr = V(np.sin(az), 0, np.cos(az)); z0 = np.interp(y, [.45, .62, .85, 1.05], [-.02, .0, .05, .10]); q = K.hit(V(0, y + g.uniform(-.006, .006), z0), dr, .5)[0]; n = unit(grads(K.base, q[None])[0]); dn = V(0, -1, 0) - n * (n @ V(0, -1, 0)); _, d_, _ = bl(q[None]); up = np.exp(-(d_[0] / .035) ** 2); k += 1
        K.leaf(q - n * .001, unit(dn + V(np.sin(az) * .12, 0, 0)), n, .078 * g.uniform(.92, 1.08), .031, 'breast', 'neck' if y > .96 else 'chest' if y > .66 else 'spine', 'scale', .06 + .13 * up, 0, .10, mirror=False, thick=.0016, m=7, grow=False)
under = lambda A, N, q, P: (lambda z: (np.maximum(z[0], np.exp(-(z[1] / .020) ** 1.3)) * (N[:, 2] > .1), hexc('#dcecff'), .9))(bl(P))
pale = lambda A, N, q, P: (smooth(-.05, .16, N[:, 2]) * smooth(1.06, 1.00, P[:, 1]), hexc('#dfe7ff'), .0)
cheek = lambda A, N, q, P: (smooth(.004, -.018, q[:, 1] - .10 * np.clip(-q[:, 2], 0, 1)) * smooth(-.085, -.045, q[:, 2]) * smooth(.96, 1.01, P[:, 1]), hexc('#eaf0ff'), .03)
def tear(A, N, q, P): X = np.c_[np.abs(q[:, 0]), q[:, 1:]]; a, e = V(.105, .010, .085), V(.088, -.088, .070); t = np.clip((X - a) @ (e - a) / ((e - a) @ (e - a)), 0, 1); return smooth(1.1, .85, np.linalg.norm(X - a - (e - a) * t[:, None], axis=1) / lerp(.032, .012, t)), hexc('#2a2878'), 0.      # the falcon's dark tear
lore = lambda A, N, q, P: (smooth(1.1, .7, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.035, .030, .150)) / V(.030, .016, .035), axis=1)) * .8, hexc('#7fa4ff'), .1)
K.coat('#2c2a80', '#3538a0', '#dfe7ff', 'feather', .030, .5, marks=[pale, cheek, tear, lore, under], bellyw=.8, legs='#dfe7ff', tone=.20, gap=.35, mouthc='#5a2a30')
K.pose = {'hips': [-.03, -.05, .05], 'spine': [0, 0, -.02], 'chest': [-.06, -.03, -.05], 'neck': [.05, .10, .02], 'head': [.09, .24, .05], 'waR': [.0, .30, .34], 'wbR': [0, .30, .05], 'wcR': [0, .28, .08], 'wdR': [0, .22, .10], 'waL': [0, -.05, -.05], 'wbL': [0, -.03, 0], 'tfaR': [0, .08, 0], 'tfaL': [0, -.02, 0]}
R_ = Rig(K); R_.leg(('baL', 'bbL', 'bcL'), (-.098, 0, .025), (-.060, 0, .020), (0, -.10, 0)); R_.leg(('baR', 'bbR', 'bcR'), (.098, 0, .025), (.130, 0, .125), (0, .25, 0))
wonder(K, trace='sparks', power=(0, .8, .2), reach=.3)
from solid import solid; solid(K)
F.save(res=.0060, tris=46000)
