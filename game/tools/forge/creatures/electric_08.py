"""ELECTRIC 8. GAUSSMAW, the compass of the trench.
Power: the gap between his poles. His head is a horseshoe magnet, one tip red, one white, and the lines that jump from tip to tip carry True North: when he turns, all iron in the arena turns with him.
One idea: a giant who is embarrassed that everything loose comes sliding towards him, and so he made himself useful as a compass.
Impossible body: he has no fins. Black iron sand stands up along his field lines as crest, wings and tail, blade beside blade, always ordered, and lets go of its grains at the tips.
Face: a shark's: small eyes at the two ends of the bar, the mouth far under it.
Differs from the class: the only swimmer, the widest head, all long parallel curves; no lightning at all, only lines.
Motif: the field line, big (head), medium (sand blades), small (lines in the skin). 60 deep blue, 25 iron black with violet, 10 white, 5 red."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_08'); GLOW = '#8f7bff'; F = Volt(K); g = np.random.default_rng(8); K.lift = .62
H = .90; Y = .55
K.swimmer([(1.02, Y, .30, .13), (.80, Y + .01, .36, .22), (.40, Y + .02, .43, .32), (-.10, Y + .02, .40, .32), (-.65, Y + .03, .28, .26), (-1.20, Y + .04, .150, .165), (-1.65, Y + .06, .065, .090), (-1.95, Y + .08, .030, .055)], H=H, head=(0, Y, 1.05), bones=6)
b, B = K.b, K.b.bone; h = K.h
# the horseshoe is the whole head: a broad flat bar of one thickness, bent like a magnet, cut straight at both ends
ARC = even(catmull([V(0, Y + .02, 1.02), V(.36, Y + .022, 1.05), V(.72, Y + .026, 1.19), V(.96, Y + .03, 1.47), V(1.03, Y + .034, 1.82), V(1.00, Y + .038, 2.16)], 100), 40); AW = np.interp(np.linspace(0, 1, 40), [0, .5, 1], [.255, .235, .225])
for i in range(0, 38, 2): b.slab('head', ARC[i], ARC[i + 2], AW[i], AW[i + 2], V(0, 1, 0), .44, .035)
b.cut('head', V(1.0, Y + .04, 2.50), V(.42, .42, .19), .03); b.ell('body0', V(0, Y + .07, .86), V(.33, .17, .30), .12); b.cap('head', V(.62, Y + .115, 1.25), V(.94, Y + .105, 1.66), .050, .060, .05); b.cap('head', V(.0, Y + .120, 1.10), V(.60, Y + .115, 1.22), .045, .050, .05)
b.ell('jaw', V(0, Y - .135, .93), V(.33, .100, .27), .06); K.nos = []; K.nz = .40
for i in range(5): z = .66 - i * .085; b.slab('body0', V(.440 - .006 * i, Y + .17, z + .03), V(.450 - .006 * i, Y - .15, z - .03), .021, .015, V(0, 0, 1), 1.8, .010, -1)
for i in range(12): a, a2 = np.linspace(-1.25, 1.25, 13)[i:i + 2]; q_ = lambda a: V(.300 * np.sin(a), Y - .165 + .030 * np.cos(a), .93 + .262 * np.cos(a)); b.slab('jaw', q_(a), q_(a2), .024, .024, V(0, 1, 0), .9, .010, -1)   # the mouth lies under the head
b.ell('head', V(1.055, Y + .105, 1.86), V(.125, .085, .150), .05); EG = unit(V(.46, .60, .66)); ER = .090; EC = V(1.085, Y + .150, 1.925); socket(K, 'head', EC, EG, ER, (1.0, .74), lid=1.30, k=.03)
K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#12306e', '#3a8fe0', '#c8f0ff'), rim='#070c22', white='#0c1024', pupil=(.60, .30), size=.95, glow=.35)
# ------------------------------------------------------------ iron sand: blade beside blade along the field lines
def p_sand(p, t, x, P, N): n = noise3(P, 60., 2) - .5; c = ramp(['#151226', '#201b3a', '#3a3270', '#8f7bff'], np.clip(.10 + .62 * t ** 1.6 + .25 * (1 - np.abs(x * 2 - 1)) * .6 + .35 * n, 0, 1)); e = hexc('#8f7bff')[None] * (smooth(.62, 1., t) * .55 + smooth(.10, 0, t) * .35)[:, None]; return c, .0018 * n, np.full(len(t), .62), e
F.fn('sand', p_sand); F.fn('grain', lambda p, t, x, P, N: (np.tile(hexc('#5a4cb0'), (len(t), 1)), 0 * t, 0 * t + .6, np.tile(hexc('#8f7bff') * .5, (len(t), 1))))
def blade(P, w, bone, up, mirror, grains=4, flat=.30):
    P = [V(*q) for q in P]; P[-1] = P[-1] + (P[-1] - P[-2]) * .30; C = even(catmull(P, 60), 16); t = np.linspace(0, 1, 16); W = np.interp(t, [0, .15, .50, .80, 1], [.75, 1., .74, .30, .012]) * w; F.tube(C, W, 'sand', bone, seg=16, m=8, mirror=mirror, up=up, flat=flat, raw=True); d = unit(C[-1] - C[-2]); cv = unit(C[-1] - 2 * C[-4] + C[-7] + 1e-9) * .25; p = C[-1]; st_ = np.linalg.norm(C[-1] - C[0]) * .07
skin = lambda o, d: K.hit(V(*o), unit(V(*d)), 1.2)[0]
N1 = 11   # the crest
for i in range(N1): t = i / (N1 - 1); z = lerp(.42, -.42, t); L_ = 1.05 * np.sin(np.pi * (.16 + .80 * t ** .75)) ** .9 * (1 - .15 * t); p = skin((0, Y, z), (0, 1, 0)); blade([p - V(0, .04, 0), p + V(0, .42 * L_, -.10 * L_), p + V(0, .82 * L_, -.42 * L_), p + V(0, .95 * L_, -.86 * L_)], .040, 'body2' if z > -.1 else 'body3', (1, 0, 0), False)
for i in range(5): t = i / 4; z = lerp(-1.02, -1.26, t); L_ = .27 * np.sin(np.pi * (.25 + .6 * t)); p = skin((0, Y + .03, z), (0, 1, 0)); blade([p - V(0, .02, 0), p + V(0, .5 * L_, -.2 * L_), p + V(0, .8 * L_, -.8 * L_)], .022, 'body4', (1, 0, 0), False, 2)
N2 = 10; K.pair('pf', 'body1', V(.28, Y - .10, .25))   # the wings
for i in range(N2): t = i / (N2 - 1); z = lerp(.46, .04, t); L_ = 1.16 * (1 - .50 * t ** 1.2) * (.86 + .14 * np.sin(np.pi * min(1, t * 3))); p = skin((0, Y - .10, z), (1, -.28, 0)); blade([p - V(.05, 0, 0), p + V(.44 * L_, -.10 * L_, -.10 * L_), p + V(.80 * L_, -.10 * L_, -.40 * L_), p + V(.93 * L_, -.04 * L_, -.78 * L_)], .040, 'pfR', (0, 1, 0), True)
for s_, n_, k_ in ((1, 9, 1.), (-1, 7, .66)):   # the tail: two sheaves of lines that part
    for i in range(n_): t = i / (n_ - 1); L_ = k_ * lerp(1.02, .42, t ** .8); o = V(0, Y + .08 + s_ * .012, -1.84 - .012 * i); blade([o + V(0, 0, .12), o + V(0, s_ * .16 * L_, -.16 * L_ - .02 * i), o + V(0, s_ * .58 * L_, -.42 * L_ - .03 * i), o + V(0, s_ * 1.0 * L_, -.62 * L_ - .035 * i)], .034, 'body5', (1, 0, 0), False, 3)
# dense combs of iron filings: they begin at the horseshoe, follow its lines over the back and thin out to the tail
def bristle(p, n, d, l, r, bone, mirror): p = p - n * .012; e = unit(n * .80 + d * .60); F.tube([p, p + e * l * .55, p + e * l * .85 + d * l * .22], [r, r * .8, r * .1], 'sand', bone, seg=3, m=4, mirror=mirror)
bz = lambda z: 'body0' if z > .62 else 'body1' if z > .18 else 'body2' if z > -.28 else 'body3' if z > -.85 else 'body4'
for k, a in enumerate((14, 30, 46, 62)):
    zs = np.linspace(.92 - .05 * k, -1.35 + .16 * k, 58 - 4 * k)
    for i, z in enumerate(zs): t = i / (len(zs) - 1); p, n = K.hit(V(0, Y + .02, z), V(np.sin(np.radians(a)), np.cos(np.radians(a)), 0), 1.); bristle(p, n, V(0, .05, -1), (.034 + .070 * np.sin(np.pi * min(1, t * 1.05 + .05)) ** .8) * (1 + .22 * np.sin(i * .55)) * (1.25 - .14 * k), .0100, bz(z), True)
ta = unit3(np.gradient(ARC, axis=0)); at = lambda Q, i: np.array([np.interp(i, np.arange(40), Q[:, q]) for q in range(3)])
for k, off in enumerate((-.62, -.22, .18, .56)):
    for i in np.linspace(1, 30 if k != 3 else 25, 38):
        p0, t0 = at(ARC, i), at(ta, i); sd = unit(np.cross(V(0, 1, 0), t0)); p, n = K.hit(p0 + sd * np.interp(i, np.arange(40), AW) * off, V(0, 1, 0), .6)
        if np.linalg.norm(p - EC) > .19: bristle(p, n, unit(-t0 * .7 - V(0, 0, .5)), .052 * (1 + .25 * np.sin(i * .9)) * (.35 + .65 * smooth(31, 24, i)), .0088, 'head', True)
# the mane of iron: a dense tall crest from the bar of the head over nape and back, filing beside filing, highest at the shoulders
for k, a in enumerate((0, 6.5, 13)):
    zs = np.linspace(.98, -1.30, 104 - 14 * k)
    for i, z in enumerate(zs): t = i / (len(zs) - 1); p, n = K.hit(V(0, Y + .02, z), V(np.sin(np.radians(a)), np.cos(np.radians(a)), 0), 1.); l = np.interp(t, [0, .10, .30, .62, .85, 1], [.18, .36, .58, .42, .20, .06]) * (1 - .22 * k) * (1 + .20 * np.sin(i * .52 + k) + .10 * np.sin(i * 1.7)); bristle(p, n, V(.05 * k, .03, -1), l, .0135, bz(z), k > 0)
for i in np.linspace(.5, 27, 46): p0, t0 = at(ARC, i), at(ta, i); p, n = K.hit(p0, V(0, 1, 0), .6); bristle(p, n, unit(-t0 * .7 - V(0, 0, .6)), (.24 * smooth(29, 8, i) + .06) * (1 + .22 * np.sin(i * 1.9)), .0125, 'head', True)
# ------------------------------------------------------------ the field between the poles, drawn in iron: filings that stand on end along its lines, with a breath of light behind them
tip = ARC[-1] - V(0, 0, .14); B('ring1', 'head', V(0, Y + .045, 2.05))
def fld(u, v): x = np.abs(u * 2 - 1); c = ramp(['#ff5a50', '#ff9a90', '#b9a4ff', '#e6e8ff', '#ffffff'], v); return c, c * .5, np.exp(-(x / .40) ** 2) * .30 * smooth(0, .05, v) * smooth(1, .95, v) * smooth(1, .8, x)
F.glass('field', fld, 512)
def p_file(p, t, x, P, N): w_ = np.clip(P[:, 0] / 1.9 + .5, 0, 1); c = ramp(['#5a2430', '#3a2c4e', '#38356a', '#565a86', '#7c84a0'], w_); hot = ramp(['#ff5a50', '#ff8f9a', '#a48cff', '#c9ccff', '#ffffff'], w_); q = smooth(.55, 1., np.abs(t * 2 - 1)); return mix(c, hot, q * .85), 0 * t, 0 * t + .45, hot * (q * .55)[:, None]
F.fn('file', p_file); rf = np.random.default_rng(5)
for hg, zf, x1, nf in ((-.16, 2.16, .52, 25), (.02, 2.30, .56, 27), (.20, 2.42, .60, 29), (.40, 2.46, .63, 31), (.62, 2.42, .66, 33)):
    C = catmull([tip * V(-1, 1, 1), V(-.93, Y + .06 + hg * .25, 2.20), V(-x1, Y + .05 + hg * .82, lerp(2.2, zf, .75)), V(0, Y + .05 + hg, zf), V(x1, Y + .05 + hg * .82, lerp(2.2, zf, .75)), V(.93, Y + .06 + hg * .25, 2.20), tip], 120); C = even(C, 240); T_ = unit3(np.gradient(C, axis=0))
    if hg in (.02, .40): F.ribbon('field', C[::4], .075, 'ring1', cross=2)
    for i in range(nf):
        j = int(lerp(14, 225, (i + rf.uniform(.30, .70)) / nf)); d = unit(T_[j] + rf.normal(size=3) * .10); c = C[j] + rf.normal(size=3) * .012; l = .034 * rf.uniform(.8, 1.25); r_ = .0092 * rf.uniform(.8, 1.2); F.tube([c - d * l, c - d * l * .35, c + d * l * .35, c + d * l], [r_ * .08, r_, r_ * .9, r_ * .08], 'file', 'ring1', seg=4, raw=True)
# ------------------------------------------------------------ skin
yb = lambda P: (P[:, 1] - Y - .03) / np.interp(P[:, 2], [-1.95, -1.2, -.65, -.1, .4, .85, 1.1], [.055, .165, .26, .32, .32, .22, .13])
belly = lambda A, N, q, P: (smooth(-.12, -.50, yb(P) + .10 * np.sin(P[:, 2] * 3.2)) * (P[:, 2] < 1.6), hexc('#dfe8f4'), 0.)
def lines(A, N, q, P): v = yb(P); w = v * 3.4 + .25 * np.sin(P[:, 2] * 1.7); d = np.abs((w % 1) - .5); return smooth(.10, .045, d) * smooth(-.35, -.10, v) * smooth(.95, .75, v) * smooth(1.0, .7, P[:, 2]) * smooth(-1.9, -1.5, P[:, 2]) * .55, hexc('#79a6d8'), 0.
def pol(A, N, q, P):   # worn enamel: thick paint that has chipped off along its edge and on the corners, bare iron under it, a dark line where the paint breaks
    on = smooth(1.62, 1.66, P[:, 2] + .16 * (noise3(P, 7., 3) - .5)) * (A[:, 0] > .6); n1 = noise3(P, 5., 3); n2 = noise3(P, 13., 3); edge = smooth(1.95, 1.64, P[:, 2]); face = smooth(2.10, 2.17, P[:, 2]); w = n2 * .62 + n1 * .38 + .15 * edge + .10 * face; chip = smooth(.605, .620, w); lip = smooth(.575, .600, w) * (1 - chip); scr = smooth(.030, .010, np.abs(noise3(P * V(1, 1, .22), 26., 2) - .5)) * smooth(.52, .62, n1)
    c = np.where(P[:, :1] > 0, ramp(['#a9b2c4', '#dfe5ee', '#fbfcff'], n1), ramp(['#6e1220', '#b8222e', '#e0444a'], n1)); c = c * (1 - .35 * smooth(.45, .60, noise3(P + 9., 3.2, 3)))[:, None]; iron = ramp(['#1d2130', '#454c62', '#8c95aa'], np.clip(.10 + noise3(P, 30., 3) * .9, 0, 1)); iron = mix(iron, hexc('#7a4a34'), smooth(.55, .70, noise3(P + 4., 11., 3)) * .55); c = mix(c, hexc('#2a1a28'), lip * .60); c = mix(c, iron, np.clip(chip + scr * .7, 0, 1)); return on, c, .04
speck = lambda A, N, q, P: (smooth(.66, .74, noise3(P, 48., 2)) * smooth(-.2, .3, yb(P)) * smooth(1.6, 1.4, P[:, 2]) * .40, hexc('#8fb4d6'), 0.); rough_ = lambda A, N, q, P: (smooth(.60, .72, noise3(P, 9., 3)) * .5, hexc('#14284e'), 0.)
K.coat('#2c537f', '#1d3b66', '#152a50', 'hide', .034, 1.7, marks=[rough_, speck, lines, belly, pol], tone=.42, gap=.65, mouthc='#2a1424')
K.pose = {'body1': [.20, .04, -.20], 'head': [.10, .06, .02], 'body2': [0, -.10, 0], 'body3': [.02, -.20, 0], 'body4': [.03, -.26, 0], 'body5': [.02, -.24, 0], 'pfR': [0, 0, .22], 'pfL': [0, 0, .14]}
wonder(K, trace='sparks', power=(0, Y + .25, 2.35), reach=.75)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0125, tris=52000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['H'] = 1.9; J_['hc'] = [0., Y, 1.55]; json.dump(J_, open(sys.argv[1] + '.json', 'w'))   # his head is the whole horseshoe
