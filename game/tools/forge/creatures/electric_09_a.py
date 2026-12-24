"""ELECTRIC 09, rough body A. TEMPETREL as a storm swallow: sleek, long pointed wings, blue plumage that turns into clear lightning only at the very tips, two soft ribbons of light as tail. Lamp-gold throat."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#6fa8ff'
H = .80; Y = 1.0; K, F = bones('electric_09_a', ('#4f8cff', '#e6f2ff'), Y, (.15, .15, .42), 2, [(0, Y + .05, .38), (0, Y + .07, .46)], (0, Y + .090, .555), H); K.lift = .55; b, h = K.b, K.h
b.ell('chest', (0, Y - .005, .16), (.156, .154, .27), .05); b.ell('spine', (0, Y + .008, -.08), (.122, .116, .30), .05); b.cap('hips', (0, Y + .015, -.18), (0, Y + .030, -.48), .088, .032, .06); b.ell('neck', (0, Y + .045, .40), (.118, .120, .17), .06); b.ell('head', K.hc, (.122, .112, .148), .04); b.cap('head', h(0, -.012, .09), h(0, -.020, .195), .062, .036, .035); K.freeze()
F.fn('horn_', lambda p, t, x, P, N: (ramp(['#3a4060', '#232844', '#15182c'], t), 0 * t, 0 * t + .32, np.zeros((len(t), 3)))); bill(K, F, [(-.012, .170), (-.010, .222), (-.020, .262), (-.044, .284)], .029, 'horn_')
kind_eye(K, F, h(0, .030, .075), (.84, .10, .53), .037, ('#1b2f8c', '#3f8cff', '#bfe6ff'), sink=.80, tilt=6, pupil=.70)
F.fn('prim', feather(('#22389c', '#2f51c8', '#4a7cf0', '#a9d0ff'), '#7fb0ff', '#9cc4ff', .25, .7)); F.fn('sec', feather(('#22389c', '#2f51c8', '#3f6cea'), '#7fa8ff', '#86aef8')); F.fn('cov', feather(('#2a45b4', '#3a60da', '#5583f0'), '#86acff')); F.glass('tips', tip_paint(), 512, .6)
wing(K, F, (.09, Y + .070, .24), (.31, Y + .165, .12), (.54, Y + .250, .31), (.76, Y + .315, .27), (-.38, .92, 0), (.05, 0, -1), (.70, .22, -.68), .90, .42, .098, ('prim', 'sec', 'cov'), 9, 8, .040, 'tips', long_=1.36)
# the tail: a short fan of feathers, and the fork as two soft ribbons of light
for x, l, w in ((.05, .24, .040), (.16, .30, .040), (.30, .38, .036)): K.leaf(V(.012 + x * .06, Y + .030, -.41), unit(V(x, .03, -1)), (0, 1, 0), l, w * 1.25, 'prim', 'tail0', 'feather', .02, 0, .08, thick=.004, grow=False)
def ribbon(u, v): x = np.abs(u * 2 - 1); pr = np.interp(v, [0, .1, .6, 1], [.6, 1, .8, .1]); q = x / pr; a = smooth(1., .25, q) * smooth(1., .55, v) * .85; hot = np.exp(-(q / .22) ** 2); c = mix(ramp(['#2f5cf0', '#5f9cff', '#bfe0ff', '#ffe2a0'], v), hexc('#ffffff'), hot * .9); return c, c * (.35 + .6 * hot)[:, None], np.maximum(a * .62, hot * smooth(1., .8, v)) * smooth(0, .05, v)
F.glass('ribbon', ribbon, 512); R_ = even(catmull([V(.040, Y + .030, -.46), V(.10, Y + .040, -.78), V(.17, Y + .000, -1.06), V(.16, Y + .050, -1.36), V(.25, Y + .020, -1.66)], 100), 34); K.pair('tha', 'tail0', R_[0]); K.pair('thb', 'tha', R_[11]); K.pair('thc', 'thb', R_[22]); X = np.linspace(-1, 1, 5); wd = np.interp(np.linspace(0, 1, 34), [0, .2, .7, 1], [.030, .072, .060, .012])
for nm, a, e in (('thaR', 0, 12), ('thbR', 11, 23), ('thcR', 22, 34)): F.pane('ribbon', R_[a:e, None] + V(.94, .34, 0) * (X[None] * wd[a:e, None])[..., None], np.stack(np.meshgrid(np.linspace(a / 33, (e - 1) / 33, e - a), X * .5 + .5, indexing='ij')[::-1], -1), nm, True)
K.pair('ba', 'hips', (.05, Y - .08, -.18))      # small feet tucked into the belly
F.fn('foot', lambda p, t, x, P, N: (ramp(['#ffb347', '#ffd98a'], t), 0 * t, 0 * t + .5, ramp(['#ffb347', '#ffd98a'], t) * .3))
for a in (-16, 0, 16): F.tube([V(.045, Y - .088, -.16), V(.047 + .0006 * a, Y - .118, -.21), V(.047 + .0011 * a, Y - .112, -.265)], [.011, .009, .003], 'foot', 'baR', seg=8, m=8, mirror=True)
cap = lambda A, N, q, P: (smooth(-.030, .010, q[:, 1] - .10 * (q[:, 2] - .10)) * smooth(-.30, -.18, q[:, 2]), hexc('#2a48bc'), 0.); mask = lambda A, N, q, P: (np.exp(-((q[:, 1] - .022) / .030) ** 2) * smooth(-.12, .02, q[:, 2]) * .75, hexc('#1c2c80'), 0.)
throat = lambda A, N, q, P: (smooth(1.1, .75, np.linalg.norm((P - V(0, Y - .02, .56)) / V(.12, .105, .17), axis=1)) * smooth(.012, -.03, q[:, 1]), ramp(['#ff9a2e', '#ffc45e'], np.clip(.5 - .5 * N[:, 1], 0, 1)), .22); brow = lambda A, N, q, P: (smooth(1.1, .7, np.linalg.norm((q - V(0, .030, .175)) / V(.042, .034, .040), axis=1)), hexc('#ffb54a'), .2)
K.coat('#3a5fd8', '#3355c6', '#f1f5ff', 'feather', .030, .5, marks=[cap, mask, throat, brow, lambda A, N, q, P: (smooth(.115, .16, A[:, 0]), hexc('#3355c6'), 0.)], bellyw=.10, tone=.20, gap=.40, mouthc='#3a1a20')
K.pose = {'hips': [-.06, .12, -.72], 'chest': [-.04, 0, 0], 'neck': [.04, .10, .18], 'head': [.04, .18, .34], 'tail0': [-.05, -.06, 0]}
wonder(K, trace='sparks', power=(0, Y, .3), reach=.3)
from solid import solid; solid(K)
F.save(res=.0065, tris=42000)
