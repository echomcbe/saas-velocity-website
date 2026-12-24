"""ELECTRIC 09, stage 1, TEMPEEP: a ball of thundercloud on two webbed feet. The light sits deep in his down, one toe glows, and on the breast there is the first spark of the bolt that grows with him."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#8fb4ff'
H = 1.25; Y = .56; K, F = bones('electric_09_s1', ('#5f8cff', '#eef4ff'), Y, (.33, .32, .34), 20, [(0, .74, .12), (0, .80, .16)], (0, .900, .190), H); b, h = K.b, K.h; g = np.random.default_rng(3)
b.ell('spine', (0, .50, -.02), (.315, .295, .335), .10); b.ell('spine', (0, .41, .0), (.285, .25, .30), .10); b.ell('chest', (0, .56, .10), (.285, .275, .270), .12); b.ell('head', K.hc, (.232, .212, .232), .10); b.cap('hips', (0, .50, -.22), (0, .52, -.42), .16, .07, .12); b.ell('head', h(0, -.015, .165), V(.070, .055, .05) * H, .05); K.freeze()
F.fn('horn_', lambda p, t, x, P, N: (ramp(['#4a4f78', '#2a2e50', '#181b34'], t), 0 * t, 0 * t + .32, np.zeros((len(t), 3)))); bill(K, F, [(-.008, .185), (.000, .232), (-.010, .264), (-.040, .280)], .032, 'horn_', low=[(-.024, .182), (-.028, .226), (-.036, .256)], flat=.95)
ER = .056; EC, EG = kind_eye(K, F, h(0, .024, .06), (.66, .06, .75), ER, ('#20308c', '#4a9cff', '#d6f0ff'), lid=('#1c2560', '#3a4eb0', '#6a82e0'), hi=48, lo=46, tilt=4, sink=.78, pupil=.56, look=(.52, .04, .85))
# thundercloud down: only on neck, back, flanks and seat; the face stays smooth and clear
Fl = Fleece(F, {'top': ('#34449c', '#5268c8', '#7f98ee', '#b9caff', '#f2f6ff'), 'low': ('#26327e', '#3a4ca6', '#5a70cc', '#8ea4ee', '#c4d2ff'), 'lit': ('#4460cc', '#5f86f0', '#7fa8ff', '#a4c6ff', '#c8deff')}, hot='#cfe6ff')
LC = np.array([(.27, .58, -.12), (.16, .30, .14), (.10, .62, -.30), (.24, .33, -.18)]); inner = lambda P: np.exp(-(np.min(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]][:, None] - LC, axis=2), 1) / .13) ** 2)      # where the light sits, deep in the down
P, N = scatter_skin(K, 16000, (0, .20, -.50), (.45, 1.15, .50), .092, lambda P, N: (P[:, 1] < .80) & ((P[:, 2] < .11 + .05 * np.sin(P[:, 1] * 21)) | (P[:, 1] < .43 + .025 * np.sin(P[:, 0] * 25))) & (P[:, 1] > .17), 4); k = 0
for p, n in zip(P, N): m_ = p[0] < .03; p = p * V(not m_, 1, 1); k += 1; lit = inner(p[None])[0] > .55; Fl.tuft(p, n * V(not m_, 1, 1), (0, 1, -.25), g.uniform(.19, .25), 'lit' if lit else 'top' if p[1] > .56 else 'low', 'chest' if p[2] > .02 else 'hips' if p[2] < -.2 else 'spine', mirror=not m_, dome=.30, stand=.60)
F.fn('prim', feather(('#2a3a94', '#3f58c4', '#7f9cf4', '#eaf2ff'), '#ffffff', '#c4d6ff', .55, .72)); F.fn('sec', feather(('#2a3a94', '#3f58c4', '#7f9cf4'), '#eaf2ff', '#a9c0ff', .40, .75)); F.fn('cov', feather(('#34459e', '#4a62cc', '#7088e6'), '#a9bcff'))
wing(K, F, (.24, .66, .04), (.39, .72, -.02), (.50, .81, .03), (.57, .89, .02), (.33, -.23, .88), (.35, -.85, -.35), (.80, .58, -.15), .33, .25, .050, ('prim', 'sec', 'cov'), 8, 7, .044, None, point=.72)
for x, l in ((.10, .20), (.34, .26), (.58, .32)): K.leaf(V(.03 + x * .06, .52, -.40), unit(V(x, .14, -1)), (0, 1, .1), l, .050, 'prim', 'tail0', 'feather', .06, 0, .10, thick=.004, grow=False)
F.fn('foot', lambda p, t, x, P, N: (ramp(['#e8842a', '#ffb347', '#ffe0a0'], t), 0 * t, 0 * t + .45, ramp(['#e8842a', '#ffb347', '#ffe0a0'], t) * (.15 + .45 * smooth(.10, 0, P[:, 1]))[:, None])); feet(K, F, (.115, .27, .02), (.125, .030, .02), .150, 'foot', .020, web='foot', knee=.02)
F.fn('toe', lambda p, t, x, P, N: (ramp(['#ffb347', '#ffe9b0', '#ffffff'], t), 0 * t, 0 * t + .5, ramp(['#ffb347', '#ffe9b0', '#ffffff'], t) * smooth(0, .5, t)[:, None])); a_ = np.radians(8); td = V(np.sin(a_), 0, np.cos(a_)); F.tube([V(.125, .022, .02) + td * q for q in (.055, .095, .130, .152)], [.0165, .0185, .017, .007], 'toe', 'bcR', seg=10, m=10)      # one toe glows
SP = light_of(storm_tree(6, (-.012, -.665), (.016, -.530), .0080, 3, .12, .50, 0), .001)
def spark(P): c, d, w = SP(np.c_[P[:, 0], -P[:, 1]]); on = (P[:, 2] > .15) * 1.; return c * on, np.exp(-(d / .016) ** 1.2) * on
def plume(P):
    q = K.hp(P); w = noise3(P, 24., 2) - .5; dark = ramp(['#34449c', '#4660c4', '#6f88e6'], np.clip(.4 + 1.6 * (P[:, 1] - .6) + .7 * w, 0, 1)); pale = ramp(['#c3d0fb', '#e4ebff', '#f6f8ff'], np.clip(.55 + w, 0, 1)); f_ = smooth(1.12, .80, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.045, .13)) / V(.165, .100, .13), axis=1) + .3 * w); br = smooth(1.1, .75, np.linalg.norm((P - V(0, .54, .34)) / V(.25, .25, .22), axis=1) + .3 * w); return mix(dark, pale, np.maximum(f_, br))
F.fn('coat_', living(plume, .13, .12, lambda P, t, a: (lambda z: hexc('#5f9cff')[None] * (z[1] * .6)[:, None] + hexc('#f0f8ff')[None] * z[0][:, None])(spark(P)))); BP = h(0, -.012, .20)
def flow(p): d = unit(p - BP); k = smooth(.42, .24, np.linalg.norm(p - K.hc)); return unit(d * k + V(0, -.9, -.35))
Ps, Ns = scatter_skin(K, 40000, (0, .40, -.40), (.45, 1.30, .60), lambda P: np.interp(P[:, 1], [.45, .75, .9], [.029, .023, .019]), lambda P, N: (np.linalg.norm(P - EC, axis=1) > ER * 1.12) & ~((np.abs(P[:, 0]) < .042) & (P[:, 2] > BP[2] - .025) & (np.abs(P[:, 1] - BP[1]) < .045)) & ((P[:, 1] > .74) | ((P[:, 2] > .08) & (P[:, 1] > .43))), 4); print('feathers', lay(K, F, Ps, Ns, flow, lambda p: np.interp(p[1], [.45, .75, .9], [.056, .046, .037]), 'coat_', lambda p: 'head' if p[1] > .76 else 'chest', 2, wide=.40))
K.coat('#4a60c4', '#5a72d4', '#c9d6ff', 'fur', .040, .6, marks=[lambda A, N, q, P: (np.ones(len(P)), plume(P) * .92, 0.), lambda A, N, q, P: (smooth(.30, .36, A[:, 0]) * smooth(.60, .68, A[:, 1]), hexc('#4a62cc'), 0.), lambda A, N, q, P: (inner(P) * (P[:, 1] < .82), hexc('#9cc4ff'), .9), lambda A, N, q, P: (lambda z: (np.maximum(z[0], z[1]), hexc('#a9d4ff'), .9))(spark(P))], bellyw=.35, tone=.14, gap=.30, mouthc='#5a2a30')
K.pose = {'chest': [-.04, .06, 0], 'neck': [0, .06, .0], 'head': [.02, .16, .0], 'waR': [0, 0, .04]}
wonder(K, trace='sparks', power=(0, .5, .1), reach=.4)
from solid import solid; solid(K)
F.save(res=.0080, tris=28000)
