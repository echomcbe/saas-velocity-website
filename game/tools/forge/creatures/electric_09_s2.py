"""ELECTRIC 09, stage 2, TEMPADDLE: a young storm swallow. Flight feathers that turn from blue plumage into clear lightning over their last third, a tail of two forked bolts, a lamp-gold throat. On the breast the spark of the chick has grown into a branch."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#6fa8ff'
H = .80; Y = 1.0; K, F = bones('electric_09_s2', ('#4f8cff', '#e6f2ff'), Y, (.15, .15, .42), 2, [(0, Y + .05, .38), (0, Y + .07, .46)], (0, Y + .078, .560), H); K.lift = .55; b, h = K.b, K.h
b.ell('chest', (0, Y - .005, .16), (.156, .154, .27), .05); b.ell('spine', (0, Y + .008, -.08), (.122, .116, .30), .05); b.cap('hips', (0, Y + .015, -.18), (0, Y + .030, -.48), .088, .032, .06); b.ell('neck', (0, Y + .030, .38), (.132, .120, .24), .08); b.ell('head', K.hc, (.104, .080, .136), .06); b.cap('head', h(0, -.012, .06), h(0, -.030, .205), .076, .030, .05); K.freeze()
F.fn('horn_', lambda p, t, x, P, N: (ramp(['#3a4060', '#232844', '#15182c'], t), 0 * t, 0 * t + .32, np.zeros((len(t), 3)))); bill(K, F, [(-.024, .190), (-.022, .255), (-.030, .310), (-.050, .338)], .027, 'horn_', low=[(-.038, .190), (-.040, .248), (-.048, .304)], flat=.60)
ER = .034; EC, EG = kind_eye(K, F, h(0, .016, .080), (.80, .10, .60), ER, ('#1b2f8c', '#3f8cff', '#bfe6ff'), sink=.80, tilt=6, pupil=.45, look=(.60, .04, .80), iris_=.95, hi=31)
F.fn('prim', feather(('#22389c', '#2f51c8', '#4a7cf0', '#a9d0ff'), '#7fb0ff', '#9cc4ff', .25, .7)); F.fn('sec', feather(('#22389c', '#2f51c8', '#3f6cea'), '#7fa8ff', '#86aef8')); F.fn('cov', feather(('#2a45b4', '#3a60da', '#5583f0'), '#86acff')); TP = [F.glass(f'tips{j}', bolt_tip(30 + j, asp=.32), 512, .6) for j in range(3)]
wing(K, F, (.09, Y + .070, .24), (.31, Y + .165, .12), (.54, Y + .250, .31), (.76, Y + .315, .27), (-.38, .92, 0), (.05, 0, -1), (.70, .22, -.68), .72, .40, .086, ('prim', 'sec', 'cov'), 10, 9, .040, TP, long_=1.68, start=.66)
# the tail: a short fan of feathers, and the fork as two soft ribbons of light
for x, l, w in ((.05, .24, .040), (.16, .30, .040), (.30, .38, .036)): K.leaf(V(.012 + x * .06, Y + .030, -.41), unit(V(x, .03, -1)), (0, 1, 0), l, w * 1.25, 'prim', 'tail0', 'feather', .02, 0, .08, thick=.004, grow=False)
RL = light_of(storm_tree(3, (0, 0), (.062, 1.27), .0085, 5, .030, .20, 1) + storm_tree(9, (.012, .50), (-.070, 1.10), .0062, 3, .040, .24, 1), .002)
def ribbon(u, v): core, d, w = RL(np.c_[(u * 2 - 1) * .11, v * 1.3]); near = np.exp(-(d / .013) ** 1.2); vane = np.exp(-(d / .030) ** 2) * .55; ed_ = smooth(1., .9, np.abs(u * 2 - 1)) * smooth(0, .05, v) * smooth(1., .985, v); c = mix(mix(np.tile(hexc('#3f74ff'), (len(u), 1)), hexc('#cfe4ff'), near), hexc('#ffffff'), core); return c, c * np.max([core, near * .6, vane * .35], 0)[:, None], np.max([core, near * .75, vane], 0) * ed_
F.glass('ribbon', ribbon, 1024); R_ = even(catmull([V(.040, Y + .030, -.46), V(.10, Y + .040, -.78), V(.17, Y + .000, -1.06), V(.16, Y + .050, -1.36), V(.25, Y + .020, -1.66)], 100), 34); K.pair('tha', 'tail0', R_[0]); K.pair('thb', 'tha', R_[11]); K.pair('thc', 'thb', R_[22]); X = np.linspace(-1, 1, 5); wd = np.interp(np.linspace(0, 1, 34), [0, .2, .7, 1], [.11, .11, .11, .11])
for nm, a, e in (('thaR', 0, 12), ('thbR', 11, 23), ('thcR', 22, 34)): F.pane('ribbon', R_[a:e, None] + V(.94, .34, 0) * (X[None] * wd[a:e, None])[..., None], np.stack(np.meshgrid(np.linspace(a / 33, (e - 1) / 33, e - a), X * .5 + .5, indexing='ij')[::-1], -1), nm, True)
K.pair('ba', 'hips', (.05, Y - .08, -.18))      # small feet tucked into the belly
F.fn('foot', lambda p, t, x, P, N: (ramp(['#ffb347', '#ffd98a'], t), 0 * t, 0 * t + .5, ramp(['#ffb347', '#ffd98a'], t) * .3))
for a in (-16, 0, 16): F.tube([V(.045, Y - .088, -.16), V(.047 + .0006 * a, Y - .118, -.21), V(.047 + .0011 * a, Y - .112, -.265)], [.011, .009, .003], 'foot', 'baR', seg=8, m=8, mirror=True)
# ------------------------------------------------------------ plumage: one colour map for skin and small lying feathers
BR = light_of(storm_tree(4, (-.44, -.022), (-.02, -.050), .0060, 5, .07, .40, 1), .001)
def branch(P): c, d, w = BR(np.c_[-P[:, 2], P[:, 1] - Y]); on = smooth(.03, .06, np.abs(P[:, 0])) * smooth(-.02, .06, P[:, 2]) * smooth(.47, .42, P[:, 2]); return c * on, np.exp(-(d / .013) ** 1.2) * on
def plume(P):
    q = K.hp(P); w = noise3(P, 34., 2) - .5; y = P[:, 1] - Y; dark = ramp(['#2a3fa8', '#3152cc', '#4a72ea'], np.clip(.45 + 2.2 * y + .6 * w, 0, 1)); pale = ramp(['#c9d6fc', '#eaf0ff', '#f6f9ff'], np.clip(.5 + w, 0, 1)); line = np.interp(P[:, 2], [-.5, .1, .45, .56, .70], [-.06, -.045, -.01, .058, .060]); c = mix(dark, pale, smooth(.012, -.014, y - line + .03 * w))
    eye_ = np.exp(-((q[:, 1] - .016) / .024) ** 2) * smooth(-.14, .0, q[:, 2]); c = mix(c, hexc('#1f2f8c'), eye_ * .8 * (q[:, 2] > -.2)); gold = ramp(['#ffa03a', '#ffc05c', '#ffdc9a'], np.clip(.5 + 1.4 * w, 0, 1)); g1 = smooth(1.15, .80, np.linalg.norm((P - V(0, Y - .035, .53)) / V(.115, .085, .15), axis=1) + .5 * w); g2 = smooth(1.2, .7, np.linalg.norm((q - V(0, .045, .125)) / V(.050, .050, .070), axis=1) + .7 * w); return mix(c, gold, g1)
F.fn('coat_', living(plume, .08, .18, lambda P, t, a: (lambda z: hexc('#5f9cff')[None] * (z[1] * .6)[:, None] + hexc('#f0f8ff')[None] * z[0][:, None])(branch(P)))); BP = h(0, -.030, .20)
def flow(p): d = unit(p - BP); k = smooth(.30, .16, np.linalg.norm(p - K.hc)); return unit(d * k + V(0, -.05, -1))
Ps, Ns = scatter_skin(K, 40000, (0, .75, -.22), (.30, 1.30, .80), lambda P: np.interp(P[:, 2], [-.2, .2, .45, .62], [.022, .017, .0140, .0120]), lambda P, N: (np.linalg.norm(P - EC, axis=1) > ER * 1.12) & ~((np.abs(P[:, 0]) < .036) & (P[:, 2] > BP[2] - .012)) & ~((P[:, 0] > .10) & (P[:, 1] > Y + .06) & (P[:, 2] < .30)), 4); print('feathers', lay(K, F, Ps, Ns, flow, lambda p: np.interp(p[2], [-.2, .2, .45, .62], [.052, .042, .034, .027]), 'coat_', lambda p: 'head' if p[2] > .47 else 'neck' if p[2] > .36 else 'chest' if p[2] > .03 else 'spine', 2, eye=(EC, ER)))
CT = storm_tree(12, (.10, .03), (.62, .30), .0050, 5, .08, .40, 1); F.glass('cloud', cloud_paint(2, CT, .70, .36), 768, .8)      # thundercloud hangs under the wings
AR = catmull([V(.11, Y + .045, .22), V(.31, Y + .135, .10), V(.54, Y + .220, .27), V(.78, Y + .280, .20)], 13); vv = np.linspace(0, 1, 6)
for bn, a, e in (('waR', 0, 5), ('wbR', 4, 9), ('wcR', 8, 13)): G = AR[a:e][None] + V(.10, -.02, -1.) * (vv * .40)[:, None, None] - V(-.34, .92, 0) * (.030 + .05 * np.sin(np.pi * vv))[:, None, None]; F.pane('cloud', G, np.stack(np.meshgrid(vv, np.linspace(a / 12, (e - 1) / 12, e - a), indexing='ij')[::-1], -1), bn, True)
drops(K, F, ((.34, Y - .30, .30, 1.), (-.46, Y + .30, .16, .8), (.55, Y - .30, -.05, .9), (-.28, Y - .34, .10, 1.), (.10, Y + .36, -.30, .7)), .015, 'chest')
K.coat('#3553cc', '#3049bc', '#eaf0ff', 'feather', .030, .3, marks=[lambda A, N, q, P: (np.ones(len(P)), plume(P) * .9, 0.), lambda A, N, q, P: (lambda z: (np.maximum(z[0], z[1]), hexc('#a9d4ff'), .9))(branch(P)), lambda A, N, q, P: (smooth(.115, .16, A[:, 0]), hexc('#3355c6'), 0.)], bellyw=.10, tone=.12, gap=.30, mouthc='#3a1a20')
K.pose = {'hips': [-.06, .12, -.72], 'chest': [-.04, 0, 0], 'neck': [.02, .06, .14], 'head': [.04, .16, .24], 'tail0': [-.05, -.06, 0]}
wonder(K, trace='sparks', power=(0, Y, .3), reach=.3)
from solid import solid; solid(K)
F.save(res=.0065, tris=30000)
