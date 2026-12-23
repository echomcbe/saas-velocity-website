"""ELECTRIC 8. GAUSSMAW, the compass of the trench.
Power: the gap between his poles. His head is a horseshoe magnet, one tip red, one white, and the lines that jump from tip to tip carry True North: when he turns, all iron in the arena turns with him.
One idea: a giant who is embarrassed that everything loose comes sliding towards him, and so he made himself useful as a compass.
Impossible body: he has no fins. Black iron sand stands up along his field lines as crest, wings and tail, blade beside blade, always ordered, and lets go of its grains at the tips.
Face: broad calm brow, two eyes set far apart in the curve, a shy mouth under it.
Differs from the class: the only swimmer, the widest head, all long parallel curves; no lightning at all, only lines.
Motif: the field line, big (head), medium (sand blades), small (lines in the skin). 60 deep blue, 25 iron black with violet, 10 white, 5 red."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_08'); GLOW = '#8f7bff'; F = Volt(K); g = np.random.default_rng(8); K.lift = .62
H = .90; Y = .55
K.swimmer([(1.10, Y, .26, .16), (.85, Y + .01, .38, .29), (.40, Y + .02, .46, .43), (-.10, Y + .02, .43, .42), (-.65, Y + .03, .30, .31), (-1.20, Y + .04, .155, .180), (-1.65, Y + .06, .055, .080), (-1.95, Y + .08, .030, .055)], H=H, head=(0, Y, 1.05), bones=6)
b, B = K.b, K.b.bone; h = K.h
ARC = catmull([V(0, Y + .02, 1.16), V(.32, Y + .025, 1.17), V(.66, Y + .03, 1.25), V(.94, Y + .035, 1.47), V(1.06, Y + .04, 1.80), V(1.02, Y + .045, 2.06)], 40); AT = np.linspace(0, 1, 40); AW = PchipInterpolator([0, .25, .6, .85, 1], [.310, .275, .225, .180, .135])(AT)
for i in range(0, 38, 2): b.slab('head', ARC[i], ARC[i + 2], AW[i], AW[i + 2], V(0, 1, 0), .56, .05)
b.ell('head', V(0, Y + .10, 1.02), V(.30, .13, .30), .10); b.cap('head', V(.10, Y + .125, 1.24), V(.56, Y + .115, 1.27), .050, .060, .05); b.ell('head', V(.52, Y + .045, 1.27), V(.19, .150, .165), .07)
b.ell('jaw', V(0, Y - .12, 1.05), V(.23, .09, .24), .06); K.nos = []; K.nz = .40
for i in range(5): z = .72 - i * .085; p = V(.60, Y + .02, z); b.slab('body0', V(.470 - .004 * i, Y + .16, z + .02), V(.480 - .004 * i, Y - .14, z - .02), .014, .010, V(0, 0, 1), 1.6, .012, -1)
K.look('big', at=(.590, .075, .36), look=(.30, .10, .94), size=.118, top='#1a2f8a', low='#8fd8ff', tilt=4, lid=.016, pupil='#060818', lash='#0a1230', slit=.55, tall=.60, iris=(-.10, .02, .74), glow=.3)
F.eyes(pupil=(.50, .54), glow=.35); K.freeze()
# ------------------------------------------------------------ iron sand: blade beside blade along the field lines
def p_sand(p, t, x, P, N): n = noise3(P, 60., 2) - .5; c = ramp(['#151226', '#201b3a', '#3a3270', '#8f7bff'], np.clip(.10 + .62 * t ** 1.6 + .25 * (1 - np.abs(x * 2 - 1)) * .6 + .35 * n, 0, 1)); e = hexc('#8f7bff')[None] * (smooth(.62, 1., t) * .55 + smooth(.10, 0, t) * .35)[:, None]; return c, .0018 * n, np.full(len(t), .62), e
F.fn('sand', p_sand); F.fn('grain', lambda p, t, x, P, N: (np.tile(hexc('#5a4cb0'), (len(t), 1)), 0 * t, 0 * t + .6, np.tile(hexc('#8f7bff') * .5, (len(t), 1))))
def blade(P, w, bone, up, mirror, grains=4, flat=.30):
    C = even(catmull([V(*q) for q in P], 60), 16); t = np.linspace(0, 1, 16); W = np.interp(t, [0, .15, .55, .85, 1], [.75, 1., .80, .40, .06]) * w; F.tube(C, W, 'sand', bone, seg=16, m=8, mirror=mirror, up=up, flat=flat, raw=True); d = unit(C[-1] - C[-2]); cv = unit(C[-1] - 2 * C[-4] + C[-7] + 1e-9) * .25; p = C[-1]; st_ = np.linalg.norm(C[-1] - C[0]) * .07
    for k in range(grains): d = unit(d + cv * .25); p = p + d * st_ * (1 + .22 * k); r_ = w * (.42 - .075 * k); F.tube([p - d * r_ * 1.5, p, p + d * r_ * 1.5], [.0008, r_, .0008], 'grain', bone, seg=4, m=5, mirror=mirror)
skin = lambda o, d: K.hit(V(*o), unit(V(*d)), 1.2)[0]
N1 = 11   # the crest
for i in range(N1): t = i / (N1 - 1); z = lerp(.42, -.42, t); L_ = 1.05 * np.sin(np.pi * (.16 + .80 * t ** .75)) ** .9 * (1 - .15 * t); p = skin((0, Y, z), (0, 1, 0)); blade([p - V(0, .04, 0), p + V(0, .42 * L_, -.10 * L_), p + V(0, .82 * L_, -.42 * L_), p + V(0, .95 * L_, -.86 * L_)], .040, 'body2' if z > -.1 else 'body3', (1, 0, 0), False)
for i in range(5): t = i / 4; z = lerp(-1.02, -1.26, t); L_ = .27 * np.sin(np.pi * (.25 + .6 * t)); p = skin((0, Y + .03, z), (0, 1, 0)); blade([p - V(0, .02, 0), p + V(0, .5 * L_, -.2 * L_), p + V(0, .8 * L_, -.8 * L_)], .022, 'body4', (1, 0, 0), False, 2)
N2 = 10; K.pair('pf', 'body1', V(.28, Y - .10, .25))   # the wings
for i in range(N2): t = i / (N2 - 1); z = lerp(.46, .04, t); L_ = 1.16 * (1 - .50 * t ** 1.2) * (.86 + .14 * np.sin(np.pi * min(1, t * 3))); p = skin((0, Y - .10, z), (1, -.28, 0)); blade([p - V(.05, 0, 0), p + V(.44 * L_, -.10 * L_, -.10 * L_), p + V(.80 * L_, -.10 * L_, -.40 * L_), p + V(.93 * L_, -.04 * L_, -.78 * L_)], .040, 'pfR', (0, 1, 0), True)
for s_, n_, k_ in ((1, 9, 1.), (-1, 7, .66)):   # the tail: two sheaves of lines that part
    for i in range(n_): t = i / (n_ - 1); L_ = k_ * lerp(1.02, .42, t ** .8); o = V(0, Y + .08 + s_ * .012, -1.84 - .012 * i); blade([o + V(0, 0, .12), o + V(0, s_ * .16 * L_, -.16 * L_ - .02 * i), o + V(0, s_ * .58 * L_, -.42 * L_ - .03 * i), o + V(0, s_ * 1.0 * L_, -.62 * L_ - .035 * i)], .034, 'body5', (1, 0, 0), False, 3)
# ------------------------------------------------------------ the lines from pole to pole, and two that run back along him
tip = ARC[-1]; dr = unit(ARC[-1] - ARC[-6]); B('ring1', 'head', V(0, Y + .045, 2.05))
def fld(u, v): x = np.abs(u * 2 - 1); c = ramp(['#ff3a3e', '#ff7a7a', '#a48cff', '#d8dcff', '#ffffff'], v); a = np.exp(-(x / .30) ** 2) * .55 + np.exp(-(x / .10) ** 2) * .45; return c, c, a * smooth(0, .04, v) * smooth(1, .96, v)
F.glass('field', fld, 512)
for i in range(5):
    q = i / 4; hgt = lerp(-.24, .34, q); a, b_ = tip * V(-1, 1, 1), tip; m_ = V(0, Y + .045 + hgt * 1.0, 2.20 + .16 * np.sin(np.pi * q)); C = catmull([a, a + dr * V(-1, 1, 1) * .16 + V(0, hgt * .30, 0), V(-.55, Y + .045 + hgt * .82, lerp(tip[2], m_[2], .82)), m_, V(.55, Y + .045 + hgt * .82, lerp(tip[2], m_[2], .82)), b_ + dr * .16 + V(0, hgt * .30, 0), b_], 60); F.ribbon('field', C, .026, 'ring1', cross=2)
    E_ = even(C, 23)
    for j in range(2, 21): k = np.sin(np.pi * j / 22) ** .6; d = unit(E_[j + 1] - E_[j - 1]); F.tube([E_[j] - d * .026, E_[j], E_[j] + d * .026], [.001, .0125 * k, .001], 'grain', 'ring1', seg=5, m=6)
def back(u, v): x = np.abs(u * 2 - 1); c = mix(np.tile(hexc('#c9c4ff'), (len(u), 1)), hexc('#7d68ff'), v); return c, c, (np.exp(-(x / .28) ** 2) * .55) * smooth(0, .05, v) * smooth(1, .55, v)
F.glass('back', back, 384); B('ring2', 'body1', V(0, Y, .3))
for k, (y1, y2, x1) in enumerate(((.42, .34, 1.16),)): F.ribbon('back', catmull([tip + V(.02, .02 * (1 - k), .02), tip + V(.22, y1 * .5, -.10), V(x1 + .10, Y + y1, 1.05), V(x1 * .92, Y + y2 * 1.2, .15), V(.60, Y + y2, -.70), V(.40, Y + .30, -1.25)], 60), .030, 'ring2', cross=2, mirror=True)
# ------------------------------------------------------------ skin
yb = lambda P: (P[:, 1] - Y - .03) / np.interp(P[:, 2], [-1.95, -1.2, -.65, -.1, .4, .85, 1.1], [.055, .18, .31, .42, .43, .31, .18])
belly = lambda A, N, q, P: (smooth(-.12, -.50, yb(P) + .10 * np.sin(P[:, 2] * 3.2)) * (P[:, 2] < 1.6), hexc('#dfe8f4'), 0.)
def lines(A, N, q, P): v = yb(P); w = v * 3.4 + .25 * np.sin(P[:, 2] * 1.7); d = np.abs((w % 1) - .5); return smooth(.10, .045, d) * smooth(-.35, -.10, v) * smooth(.95, .75, v) * smooth(1.0, .7, P[:, 2]) * smooth(-1.9, -1.5, P[:, 2]) * .55, hexc('#79a6d8'), 0.
pol = lambda A, N, q, P: (smooth(1.42, 1.86, P[:, 2] + .10 * (noise3(P, 6., 3) - .5)) * (A[:, 0] > .6), np.where(P[:, :1] > 0, hexc('#f3f5f7')[None], hexc('#d8343a')[None]), 0.)
polg = lambda A, N, q, P: (smooth(1.84, 2.12, P[:, 2]) * (A[:, 0] > .6), np.where(P[:, :1] > 0, hexc('#ffffff')[None], hexc('#ff5a4e')[None]), .8)
MO = [K.hit(V(0, Y - .02, 1.0), V(np.sin(a), -.085 + .20 * a * a, np.cos(a)), 1.)[0] for a in np.linspace(-.62, .62, 25)]; smile = lambda A, N, q, P: (smooth(.0150, .009, cKDTree(even(np.array(MO), 160)).query(P, workers=2)[0]), hexc('#16122c'), 0.)
K.coat('#2f5f92', '#1d3f74', '#152c5a', 'smooth', .02, .5, marks=[lines, belly, K.m_head('#173264', (0, .16, .05), (.50, .10, .36), .5), K.m_region('#8fb8dc', (.34, Y + .02, 1.36), (.30, .035, .10), .5), pol, polg, smile, K.m_region('#ff9a9a', (.40, Y - .055, 1.32), (.08, .045, .12), .6)], tone=.24, gap=.2, mouthc='#2a1424')
K.pose = {'body1': [.17, .02, -.34], 'head': [.16, .14, .02], 'body2': [0, -.10, 0], 'body3': [.02, -.20, 0], 'body4': [.03, -.26, 0], 'body5': [.02, -.24, 0], 'pfR': [0, 0, .22], 'pfL': [0, 0, .14]}
wonder(K, trace='sparks', power=(0, Y + .05, 2.2), reach=.75)
F.save(res=.0125, tris=52000)
