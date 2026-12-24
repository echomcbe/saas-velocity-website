"""ELECTRIC 09, rough body C, my own. TEMPETREL as the night watchman: a small upright storm falcon in a dark cloak. The cloak is his folded wings, and its lining is the lightning; you see it only at the hem, until he opens it."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#ffcf6a'
H = 1.0; Y = .74; K, F = bones('electric_09_c', ('#ffc04a', '#fff4d6'), Y, (.20, .20, .34), 62, [(0, 1.02, .10), (0, 1.12, .13)], (0, 1.225, .165), H); b, h = K.b, K.h
b.ell('chest', (0, .82, .075), (.195, .235, .180), .08, rot(-12)); b.ell('spine', (0, .58, .010), (.165, .220, .160), .10); b.cap('hips', (0, .44, -.04), (0, .28, -.18), .12, .05, .08); b.cap('neck', (0, .96, .085), (0, 1.14, .140), .140, .118, .08); b.ell('head', K.hc, (.142, .130, .158), .05); b.cap('head', h(0, -.010, .10), h(0, -.024, .175), .070, .045, .04)
b.cap('head', h(.030, .058, .150), h(.120, .072, .040), .018, .024, .02)      # a soft brow, proud, no lump
for x in (.09,): b.ell('hips', (x, .42, .02), (.085, .13, .095), .06)
K.freeze(); F.fn('horn_', lambda p, t, x, P, N: (ramp(['#ffb23a', '#c8762a', '#2a2036'], t), 0 * t, 0 * t + .32, np.zeros((len(t), 3)))); bill(K, F, [(.000, .150), (.006, .205), (-.012, .245), (-.062, .250)], .034, 'horn_', flat=1.05)
kind_eye(K, F, h(0, .024, .06), (.76, .02, .65), .041, ('#7a3a0c', '#f0a024', '#ffe9ac'), lid=('#1c1838', '#383064', '#544a8c'), hi=32, lo=32, tilt=9, sink=.80, pupil=.60)
OUT = ('#26204c', '#3a3270', '#5a4f9c'); F.fn('cloak', feather(OUT, '#8f86d8', '#7a70c0')); F.fn('cloakl', feather(('#26204c', '#3a3270', '#5a4f9c', '#ffcf7a'), '#ffd98a', '#a498e0', .35, .85))
W0 = V(.185, 1.00, .06); K.pair('wa', 'chest', W0); K.pair('wb', 'wa', (.27, .72, .02))
def cl(ph, y, o=0.): s = (1.02 - y) / .80; rx, rz = np.interp(s, [0, .25, .7, 1], [.165, .225, .275, .300]) + o, np.interp(s, [0, .25, .7, 1], [.150, .200, .215, .235]) + o; a = np.radians(ph); return V(rx * np.sin(a), y, .055 - .10 * s + rz * np.cos(a))
for r, (y, l, w, nr) in enumerate(((.62, .44, .062, 9), (.76, .30, .058, 10), (.88, .22, .052, 10), (.975, .15, .046, 9))):      # four rows, long at the hem, short on the shoulder
    for i in range(nr): ph = lerp(38 + 6 * r, 172, (i + .5 * (r % 2)) / (nr - .5)); p = cl(ph, y, .004 * r + .006); q = cl(ph, y - l * .8, .004 * r + .006); a = np.radians(ph); n = unit(V(np.sin(a), .18, np.cos(a))); K.leaf(p, unit(q - p), n, l, w, 'cloakl' if r == 0 else 'cloak', 'wbR' if r < 2 else 'waR', 'feather', .03, 0, .10, thick=.005, m=11, grow=False)
def lining(p, t, x, P, N):   # sheet lightning kept inside
    a = P * V(1, 1, 1); n1 = noise3(a, 5., 3); v_ = np.minimum(np.abs(noise3(a * V(1, .55, 1), 7., 3) - .5), np.abs(noise3(a * V(1, .55, 1) + 9, 12., 3) - .5) * 1.6); k = np.exp(-(v_ / .012) ** 2); c = mix(ramp(['#ffb23a', '#ffd06a', '#fff0c0'], np.clip(n1 * 1.3 - .1, 0, 1)), hexc('#ffffff'), k); return c, 0 * t, 0 * t + .6, c * (.55 + .45 * k)[:, None]
F.fn('lining', lining); ph_, ys = np.linspace(34, 174, 22), np.linspace(.99, .24, 16); LV = np.array([[cl(a, y, -.008 + .010 * (a < 40)) for a in ph_] for y in ys]).reshape(-1, 3); LF = gridf(16, 22); LF = grid_out(LV, LF, V(0, .6, 0))[:, ::-1]; F.mesh(LV, LF, 'lining', np.repeat(np.linspace(0, 1, 16), 22), np.tile(np.linspace(0, 1, 22), 16), 'wbR', True); F.mesh(LV + unit3(LV - V(0, 1, 0) * LV[:, 1:2]) * .003, LF[:, ::-1], 'cloak', np.repeat(np.linspace(0, .5, 16), 22), np.full(16 * 22, .5), 'wbR', True)
for x, l in ((.0, .40), (.10, .42), (.22, .40)): K.leaf(V(.02 + x * .15, .34, -.16), unit(V(x, -.52, -.80)), (0, .8, -.5), l, .050, 'cloakl', 'tail0', 'feather', -.03, 0, .10, mirror=x > 0, thick=.004, grow=False)
F.fn('foot', lambda p, t, x, P, N: (ramp(['#c8762a', '#ffb23a', '#ffdf9a'], t), 0 * t, 0 * t + .45, ramp(['#c8762a', '#ffb23a', '#ffdf9a'], t) * .2)); feet(K, F, (.095, .33, .03), (.100, .032, .04), .115, 'foot', .021, knee=.015)
VN = np.vstack([lerp(V(*a), V(*c), q)[None] + V(.010 * np.sin(q * 17 + i * 2), .006 * np.sin(q * 23), 0) for i, (a, c) in enumerate((((0, .97, .2), (.012, .60, .2)), ((.0, .90, .2), (.085, .74, .2)), ((.004, .80, .2), (-.075, .66, .2)), ((.050, .80, .2), (.070, .64, .2)))) for q in np.linspace(0, 1, 90)]); VT = cKDTree(VN[:, :2])
vein = lambda A, N, q, P: (lambda d: (smooth(.0065, .0035, d) * (P[:, 2] > .08) * smooth(1.02, .95, P[:, 1]) * smooth(.55, .64, P[:, 1]), hexc('#ffffff'), .8))(VT.query(P[:, :2], workers=2)[0]); vg = lambda A, N, q, P: (lambda d: (np.exp(-(d / .022) ** 2) * (P[:, 2] > .08) * smooth(1.02, .95, P[:, 1]) * smooth(.55, .66, P[:, 1]) * .8, hexc('#ffc04a'), .5))(VT.query(P[:, :2], workers=2)[0])
ivory = lambda A, N, q, P: (smooth(-.10, .12, N[:, 2] - .15 * np.abs(P[:, 0]) * 4) * smooth(1.18, 1.12, P[:, 1]), hexc('#fff1d8'), .02); cheek = lambda A, N, q, P: (smooth(1.1, .8, np.linalg.norm((q - V(.07, -.055, .06)) / V(.10, .060, .11), axis=1)), hexc('#fff1d8'), .02)
K.coat('#3a3270', '#443a80', '#fff1d8', 'feather', .034, .5, marks=[ivory, cheek, vg, vein], bellyw=.7, legs='#fff1d8', tone=.20, gap=.40, mouthc='#5a2a30')
K.pose = {'chest': [0, .04, 0], 'neck': [0, .10, 0], 'head': [.02, .22, .10], 'waR': [.04, 0, .10], 'waL': [.02, 0, -.04]}
wonder(K, trace='sparks', power=(0, .8, .2), reach=.3)
from solid import solid; solid(K)
F.save(res=.0065, tris=42000)
