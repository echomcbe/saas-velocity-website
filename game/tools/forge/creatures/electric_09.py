"""ELECTRIC 09, TEMPETREL, grown: the bird who walks ahead of weather. A storm falcon in a cloak of night violet. The cloak is his folded wings, and inside it he carries the storm; he lifts one side, and you look into it. The spark he had on his breast as a chick has become a whole bolt."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#8fbcff'; g = np.random.default_rng(9)
H = 1.24; K, F = bones('electric_09', ('#4f8cff', '#eaf4ff'), .66, (.20, .20, .34), 52, [(0, .93, .135), (0, .98, .170)], (0, 1.030, .212), H); b, h = K.b, K.h; GREY = os.environ.get('GREY')
AX = rot(38); fw = AX @ V(0, 1, 0); C0 = V(0, .655, .0)      # the body leans 38 degrees: one egg, breast forward, the back runs in one line into the tail
b.ell('spine', C0, (.188, .315, .182), .08, AX); b.ell('chest', C0 + fw * .115 + V(0, -.012, .012), (.218, .215, .204), .09, AX); b.ell('chest', C0 + fw * .235, (.188, .130, .168), .09, AX); b.cap('hips', C0 - fw * .16, C0 - fw * .40, .135, .050, .10)
b.cap('neck', (0, .885, .125), (0, 1.000, .188), .164, .150, .10); b.ell('neck', (0, .960, .140), (.158, .115, .160), .12); b.ell('head', K.hc, (.146, .122, .176), .08); b.cap('head', h(0, .040, -.06), h(0, .030, .085), .088, .066, .05); b.cap('head', h(0, -.028, .08), h(0, -.036, .155), .082, .052, .045)
b.cap('hips', (.095, .520, -.030), (.102, .262, .016), .118, .058, .07); K.freeze()      # full trousers
CR = ['#fff0cc', '#ffdc96', '#f2a030', '#c8742c', '#38305c', '#201c40']; F.fn('horn_', lambda p, t, x, P, N: (ramp(CR, t), .0005 * np.sin(t * 60) * (t < .2), 0 * t + np.where(t < .2, .5, .24), ramp(CR, t) * .05))
F.tube([h(0, *q) for q in ((-.016, .128), (-.004, .172), (-.018, .206), (-.050, .222), (-.078, .212))], np.array([1.14, 1.10, .82, .42, .03]) * .035, 'horn_', 'head', seg=18, m=26, up=(0, 1, 0), flat=.92); F.tube([h(0, *q) for q in ((-.036, .128), (-.042, .166), (-.050, .192))], np.array([.95, .74, .10]) * .030, 'horn_', 'jaw', seg=14, m=12, up=(0, 1, 0), flat=.6, t=(0, .55)); F.fn('nos', lambda p, t, x, P, N: (np.tile(hexc('#5a3820'), (len(t), 1)), 0 * t, 0 * t + .6, np.zeros((len(t), 3)))); K.ball(h(.0235, .006, .156), .0060, 'nos', 'head', True, (.6, .8, 1.3))
LOOK = (.60, .0, .80); ER = .050; BX = storm_eye(F, LOOK, size=.86, pupil=.47); EC, EG = kind_eye(K, F, h(0, .020, .055), (.74, .0, .67), ER, ('#1a3a94', '#3f8cff', '#d0f0ff'), lid=('#1c1a55', '#2e2c80', '#4048a8'), hi=29, lo=42, tilt=12, sink=.72, pupil=.47, look=LOOK, glow=.45, box=BX, iris_=.86)
talons(K, F, (.098, .430, .010), (.100, .262, -.022), (.102, .046, .022), .118)
if GREY: K.coat('#a4a8b0', '#a4a8b0', '#a4a8b0', 'hide', .05, .1); K.pose = {}; from solid import solid; solid(K); F.save(res=.008, tris=20000); sys.exit()
# ------------------------------------------------------------ colours of the plumage: one map for skin and feathers
PF = AX @ V(0, 0, 1); hp = lambda P: K.hp(P) * V(np.sign(1), 1, 1); B3 = light_of(storm_tree(8, (.010, -.850), (.004, -.470), .0072, 5, .075, .42, 1), .001)
def front(P): X = P - C0; return np.degrees(np.arctan2(np.abs(X[:, 0]), X @ PF))
def bolt_at(P): c, d, w = B3(np.c_[P[:, 0], -P[:, 1]]); on = smooth(75, 55, front(P)) * smooth(.19, .235, np.linalg.norm(P - K.hc, axis=1)); return c * on, np.exp(-(d / .015) ** 1.2) * on
def plume(P):
    q = K.hp(P); ax = np.abs(q[:, 0]); w = .5 * (noise3(P, 30., 2) - .5); hd = smooth(.265, .205, np.linalg.norm(P - K.hc, axis=1)); s_ = (P - C0) @ fw
    dark = ramp(['#241f68', '#2e2e8e', '#3f49b4'], np.clip(.35 + .9 * s_ + w, 0, 1)); pale = ramp(['#c3cffa', '#e2e9ff', '#f3f6ff'], np.clip(.35 + 1.1 * s_ + w, 0, 1)); body = smooth(80, 58, front(P) + 22 * w); body = np.maximum(body, smooth(.40, .32, P[:, 1]) * smooth(-.16, -.10, P[:, 2])); c = mix(dark, pale, body)
    fa = smooth(.008, -.012, q[:, 1] - .05 * q[:, 2] + .06 * w) * smooth(-.10, -.055, q[:, 2]); a, e = V(.105, .005, .080), V(.086, -.092, .062); X = np.c_[ax, q[:, 1:]]; t = np.clip((X - a) @ (e - a) / ((e - a) @ (e - a)), 0, 1); t = np.clip(((X - a) @ ((e - a) * V(0, 1, 1))) / ((e - a)[1:] @ (e - a)[1:]), 0, 1); tear = smooth(1.15, .8, np.linalg.norm((X - a - (e - a) * t[:, None])[:, 1:], axis=1) / lerp(.034, .012, t) + .5 * w) * (ax > .04); hc_ = mix(ramp(['#262270', '#3436a0', '#4a56c4'], np.clip(.35 + 1.6 * q[:, 1] + 1.2 * q[:, 2] + w, 0, 1)), hexc('#eff4ff'), fa * (1 - tear)); return mix(c, hc_, np.maximum(hd, 0))
F.fn('coat_', living(plume, .09, .22, lambda P, t, a: (lambda z: hexc('#4f9cff')[None] * (z[1] * (.40 + .45 * smooth(.6, 1, a)))[:, None] + hexc('#f0f8ff')[None] * (z[0] * smooth(1.05, .7, t))[:, None])(bolt_at(P))))
BP = h(0, -.012, .165)
def size(p): q = K.hp(p[None])[0]; r_ = np.linalg.norm(p - K.hc); s_ = (p - C0) @ fw; return lerp(.024, .036, np.clip((.15 - q[2]) / .22, 0, 1)) if r_ < .17 else np.interp(s_, [-.25, -.05, .15, .30], [.084, .072, .054, .044]) * (1.12 if r_ < .26 else 1.)
def flow(p):
    k = smooth(.29, .13, np.linalg.norm(p - K.hc)); a = unit(unit(p - BP) + V(0, -.30, -.55)); b_ = unit(V(0, -1, -.05)) if p[1] < .42 and p[2] > -.12 else -fw + V(np.sign(p[0]) * .06, 0, 0); return unit(a * k + b_ * (1 - k))
def bone(p): s_ = (p - C0) @ fw; return 'head' if np.linalg.norm(p - K.hc) < .168 or p[1] > 1.02 else 'neck' if s_ > .25 else 'chest' if s_ > .05 else 'spine' if s_ > -.12 and p[1] > .42 else 'hips'
def keep(P, N): q = K.hp(P); return (np.linalg.norm(P - EC, axis=1) > ER * 1.12) & ~((np.abs(q[:, 0]) < .042) & (q[:, 2] > .125) & (np.abs(q[:, 1] + .020) < .045)) & (N[:, 1] > -.93)
Ps, Ns = scatter_skin(K, 60000, (0, .20, -.42), (.36, 1.20, .46), lambda P: np.array([size(p) for p in P]) * np.interp(np.linalg.norm(P - K.hc, axis=1), [.12, .16, .24, .30], [.47, .40, .37, .43]), keep, 4); hd_ = np.linalg.norm(Ps - K.hc, axis=1) < .175; print('feathers', lay(K, F, Ps[hd_], Ns[hd_], flow, size, 'coat_', bone, 2, wide=.44, eye=(EC, ER * 1.32)), lay(K, F, Ps[~hd_], Ns[~hd_], flow, size, 'coat_', bone, 3, wide=.38, sit=.020, eye=(EC, ER * 1.10)))
ex = unit(np.cross(V(0, 1, 0), EG)); ex = ex if ex[0] > 0 else -ex; ey = unit(np.cross(EG, ex)); ey = ey if ey[1] > 0 else -ey; F.fn('brow', living(lambda P: np.tile(hexc('#2c2a86'), (len(P), 1)), .18, .1))
for k_ in range(2):
    for i in range(7): z = lerp(-1.05, .50, i / 6); K.leaf(EC + ER * (ex * z * .95 + ey * (.70 - .26 * z * z + .20 * k_) + EG * (.80 - .20 * k_ - .22 * abs(z))), unit(ex * 1. + ey * (.06 - .30 * z) - EG * (.18 + .30 * max(z, 0))), unit(ey * .7 + EG * .7), .044 - .012 * max(z, 0), .0125, 'brow', 'head', 'feather', -.10, 0, .14, thick=.0016, m=5, grow=False)      # the heavy brow is made of feathers that lie over the eye
# ------------------------------------------------------------ the cloak
OUT = ('#241f68', '#34349a', '#4c5cd0'); F.fn('cloak', feather(OUT, '#7f9cf0', '#6a78d8')); F.fn('cloakl', feather(('#241f68', '#3438a0', '#4a6ae0', '#8fc0ff'), '#a9d0ff', '#8fb4ff', .30, .80))
from hero import field
def cl(ph, y, o=0.): s = np.clip((.96 - y) / .76, 0, 1.25); rx, rz = np.interp(s, [0, .22, .7, 1], [.165, .226, .222, .205]) + o, np.interp(s, [0, .22, .7, 1], [.150, .205, .200, .190]) + o; a = np.radians(ph); y = y + .065 * np.exp(-((ph - 64) / 30) ** 2) * smooth(.45, .93, y); p = V(rx * np.sin(a), y, .105 - .44 * s + rz * np.cos(a)); q = p - V(np.sin(a), 0, np.cos(a)) * o; k = smooth(104, 128, ph) * smooth(.93, .86, y); return p + V(np.sin(a), 0, np.cos(a)) * k * np.clip(.048 + 1.05 * lerp(.050, .012, smooth(.70, .88, y)) - field(K.base, q[None])[0], 0, .09)      # it lies along the leaning back
CUT = [152, 126, 96, 66]; BN = ['wa', 'wb', 'wc', 'wd']; pr = 'chest'      # four bones round the body: opened, they unroll the cloak like a curtain
for q, a in zip(BN, CUT): K.pair(q, pr, cl(a, .925)); pr = q
bone_of = lambda ph: 'chest' if ph > 150 else BN[int(np.sum(ph < np.array(CUT[1:])))] + 'R'      # the middle of the back is a mantle that stays, only what lies before the shoulder opens
CE = [152, 128.5, 123.5, 98.5, 93.5, 68.5, 63.5]; WT = lambda ph: {q + 'R': np.interp(-ph, -np.array(CE, float), np.eye(4)[i][[0, 0, 1, 1, 2, 2, 3]]) for i, q in enumerate(BN)}      # the lining turns with the very feathers it lies on, so it can never slip behind them
for j in range(3): F.glass(f'tip{j}', bolt_tip(20 + j), 512, .6)
ROWS = ((.560, .46, .062, 13, 10), (.685, .29, .058, 13, 8), (.785, .21, .050, 14, 7), (.862, .155, .042, 14, 6), (.922, .110, .035, 14, 6))      # long at the hem, short on the shoulder
for r, (y, l, w, nr, m) in enumerate(ROWS):
    for i in range(nr):
        t = (i + .5 * (r % 2) + .15) / (nr - .2); ph = lerp(42, 172, t); l_ = l * g.uniform(.93, 1.07) * (1 - .10 * np.sin(np.pi * t) * (r == 0)) * (1 - .35 * smooth(.82, 1., t) * (r == 0)); y_ = y + g.uniform(-.008, .008); o = .005 + .005 * r; p = cl(ph, y_, o); a = np.radians(ph); n = unit(V(np.sin(a), .22, np.cos(a))); tg = V(np.cos(a), 0, -np.sin(a)); d = unit(cl(ph, y_ - l_ * .8, o + .004) - p + tg * l_ * g.uniform(.06, .16)); sd = g.uniform(-.05, .05); bn = bone_of(ph)
        K.leaf(p, d, n, l_, w * g.uniform(.95, 1.05), 'cloakl' if r == 0 else 'cloak', bn, 'feather', .045, sd, .12, thick=.0028, m=m, grow=False)
        if r == 0: tip(K, F, f'tip{i % 3}', p, d, n, l_, w * .98, bn, .56, 1.36, .045, sd)
for i in range(10): y = lerp(.905, .36, i / 9); p = cl(40, y, .004); a = np.radians(30); K.leaf(p, (.03, -1, -.08), (np.sin(a), .15, np.cos(a)), .125, .030, 'cloak', 'wdR', 'feather', .02, 0, .15, thick=.003, m=6, grow=False)      # small feathers over the front edge
for r in range(4):
    for i in range(7): ph = lerp(78, 176, (i + .5 * (r % 2)) / 6.5); y = .985 - .034 * r; a = np.radians(ph); q = K.hit(V(0, y, .09), V(np.sin(a), 0, np.cos(a)), .5)[0]; K.leaf(q, unit(V(np.sin(a) * .5, -1, np.cos(a) * .4)), V(np.sin(a), .3, np.cos(a)), .10, .026, 'cloak', 'chest', 'feather', .02, 0, .14, thick=.002, m=6, grow=False)      # shoulder feathers bridge body and wing
# the lining: a night storm. Clouds at the back, lit from the bolts; the bolts hang on a second sheet before them
SW, SH = .60, .88; BT = storm_tree(5, (.10, -.01), (.28, .85), .0062, 6, .060, .44, 2) + storm_tree(11, (.33, .02), (.48, .78), .0036, 5, .07, .42, 1); LT = light_of(BT, .001)
def clouds(u, v):
    x, y = u * SW, v * SH; Q = np.stack([x * 6, y * 9, 0 * x], 1); wx, wy = noise3(Q, 1., 3) - .5, noise3(Q + 7, 1., 3) - .5; n = noise3(np.stack([x * 7 + wx * 2.6, y * 11 + wy * 2.6, 0 * x + 3], 1), 1., 5); n2 = noise3(np.stack([x * 7 + wx * 2.6 + .10, y * 11 + wy * 2.6 - .22, 0 * x + 3], 1), 1., 5); puff = np.clip((n - .30) * 2.3, 0, 1); lit = np.clip(.5 + (n - n2) * 5.5, 0, 1)      # light from above right
    core, d, w = LT(np.c_[x, y]); gl = np.exp(-d / .055); c = ramp(['#121048', '#1f1c74', '#3435a4', '#5c68d8'], np.clip(.10 + puff * .46 + (lit - .5) * .55 * puff + .16 * v, 0, 1)); c = mix(c, ramp(['#4a68e8', '#9cc4ff', '#f2f8ff'], np.clip(puff * .55 + lit * .45, 0, 1)), np.clip(gl * (.30 + .85 * puff), 0, 1)); st_ = smooth(.80, .86, noise3(np.stack([x * 95, y * 95, 0 * x], 1), 1., 1)) * smooth(.30, .10, puff) * smooth(.5, .1, v); c = mix(c, hexc('#ffffff'), st_); hem = smooth(.72, .95, v) + smooth(.06, .0, u); c = mix(c, hexc('#7fb0ff'), np.clip(hem, 0, 1) * .5)
    return c, c * (.50 + .95 * gl * puff)[:, None], smooth(.93, .70, v + .34 * (noise3(np.stack([x * 13, y * 9, 0 * x + 1], 1), 1., 4) - .42)) * smooth(0, .004, u) * smooth(1., .97, v)
def bolts(u, v): core, d, w = LT(np.c_[u * SW, v * SH]); near = np.exp(-(d / (w * 2.4 + .0025)) ** 1.3); far = np.exp(-d / .022) * .30; c = mix(ramp(['#5f9cff', '#a9d0ff', '#ffffff'], np.clip(near, 0, 1)), hexc('#ffffff'), core); return c, c * np.max([core, near * .8, far], 0)[:, None], np.max([core, near * .8, far], 0) * smooth(1., .93, v) * smooth(0, .02, u)
F.glass('storm', clouds, 1024, .8, cull=.0); F.glass('bolts', bolts, 1024, .8, cull=.004); PH, YS = np.unique(np.r_[np.linspace(38, 151, 18), 63.5, 68.5, 93.5, 98.5, 123.5, 128.5]), np.linspace(.880, .062, 19); OF = lambda y: lerp(.050, .012, smooth(.70, .88, y))
UV_ = np.stack(np.meshgrid((PH - 38) / 113, np.linspace(0, 1, 19)), -1)
F.pane('storm', np.array([[cl(a, y, -OF(y) * .72) for a in PH] for y in YS]), UV_, WT(np.tile(PH, 19)), True); F.pane('bolts', np.array([[cl(a, y, -OF(y) * 1.05) for a in PH] for y in YS]), UV_, WT(np.tile(PH, 19)), True)
# ------------------------------------------------------------ the forked tail of the story: two long swept tails that end in lightning
F.fn('tailf', feather(('#241f68', '#2f3498', '#4668dc', '#9cc8ff'), '#8fb8ff', '#7f9cf0', .3, .78)); K.pair('tfa', 'tail0', (.028, .435, -.200))
for x, l, w, sd in ((.10, .24, .046, 0.), (.22, .34, .050, .02), (.33, .46, .052, .08), (.43, .60, .052, .16)): p = V(.012 + x * .07, .440 - x * .02, -.185); d = unit(V(x * 1.25, -.50, -.82)); K.leaf(p, d, (.90, .42, -.10), l, w, 'tailf', 'tfaR', 'feather', .10, -sd, .12, thick=.003, m=11, grow=False); tip(K, F, f'tip{int(x * 10) % 3}', p, d, (.90, .42, -.10), l, w, 'tfaR', .56, 1.42, .10, -sd)
drops(K, F, ((.34, 1.13, .30, 1.), (-.62, .72, .0, .8), (.62, .70, .22, .9), (-.42, .55, .34, 1.1), (.40, .36, .46, .7), (-.24, 1.24, -.05, .7)))
K.coat('#2c2a80', '#3538a0', '#dfe7ff', 'feather', .030, .3, marks=[lambda A, N, q, P: (np.ones(len(P)), plume(P) * .82, 0.), lambda A, N, q, P: (lambda z: (np.maximum(z[0], z[1]), hexc('#a9d4ff'), .9))(bolt_at(P))], bellyw=.8, tone=.10, gap=.25, mouthc='#5a2a30')
K.pose = {'hips': [0, -.04, .05], 'spine': [0, 0, -.02], 'chest': [0, -.03, -.04], 'neck': [.0, .19, .03], 'head': [.06, .18, .05], 'waR': [-.12, .92, .58], 'wbR': [0, .24, .10], 'wcR': [0, .20, .14], 'wdR': [0, .12, .18], 'waL': [0, -.05, -.05], 'wbL': [0, -.03, 0], 'tail0': [0, -.42, 0], 'tfaR': [.17, -.05, 0], 'tfaL': [-.03, -.58, 0]}
R_ = Rig(K); R_.leg(('baL', 'bbL', 'bcL'), (-.102, 0, .022), (-.050, 0, .055), (0, -.10, 0)); R_.leg(('baR', 'bbR', 'bcR'), (.102, 0, .022), (.172, .080, .035), (.50, .30, 0))      # weight on one leg, the other half lifted
wonder(K, trace='sparks', power=(0, .8, .2), reach=.3)
from solid import solid; solid(K)
F.save(res=.0060, tris=36000)
