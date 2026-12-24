"""ELECTRIC 09, rough body B. TEMPETREL as a small round storm petrel: down like a thundercloud with light flickering inside, short wings with bright edges, warm webbed feet for the rings of light on the water."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#8fb4ff'
H = 1.25; Y = .56; K, F = bones('electric_09_b', ('#5f8cff', '#eef4ff'), Y, (.33, .32, .34), 20, [(0, .74, .12), (0, .80, .16)], (0, .900, .190), H); b, h = K.b, K.h; g = np.random.default_rng(3)
b.ell('spine', (0, .50, -.02), (.315, .295, .335), .10); b.ell('spine', (0, .41, .0), (.285, .25, .30), .10); b.ell('chest', (0, .56, .10), (.285, .275, .270), .12); b.ell('head', K.hc, (.232, .212, .232), .10); b.cap('hips', (0, .50, -.22), (0, .52, -.42), .16, .07, .12); b.ell('head', h(0, -.015, .165), V(.070, .055, .05) * H, .05); K.freeze()
F.fn('horn_', lambda p, t, x, P, N: (ramp(['#4a4f78', '#2a2e50', '#181b34'], t), 0 * t, 0 * t + .32, np.zeros((len(t), 3)))); bill(K, F, [(-.008, .185), (.000, .232), (-.010, .268), (-.046, .286)], .034, 'horn_', flat=.95)
kind_eye(K, F, h(0, .024, .06), (.66, .06, .75), .056, ('#20308c', '#4a9cff', '#d6f0ff'), lid=('#1c2560', '#3a4eb0', '#6a82e0'), hi=48, lo=46, tilt=4, sink=.78, pupil=.68)
# thundercloud down: only on neck, back, flanks and seat; the face stays smooth and clear
Fl = Fleece(F, {'top': ('#34449c', '#5268c8', '#7f98ee', '#b9caff', '#f2f6ff'), 'low': ('#26327e', '#3a4ca6', '#5a70cc', '#8ea4ee', '#c4d2ff'), 'lit': ('#3a4aa8', '#5f78dc', '#93adfa', '#d4e2ff', '#fff4d0')}, hot='#fff0c0')
P, N = scatter_skin(K, 16000, (0, .20, -.50), (.45, 1.15, .50), .092, lambda P, N: (P[:, 1] < .80) & (P[:, 2] < .11 + .05 * np.sin(P[:, 1] * 21)) & (P[:, 1] > .17), 4); k = 0
for p, n in zip(P, N): m_ = p[0] < .03; p = p * V(not m_, 1, 1); k += 1; lit = k % 7 == 0; Fl.tuft(p, n * V(not m_, 1, 1), (0, 1, -.25), g.uniform(.19, .25), 'lit' if lit else 'top' if p[1] > .56 else 'low', 'chest' if p[2] > .02 else 'hips' if p[2] < -.2 else 'spine', mirror=not m_, dome=.30, stand=.60)
F.fn('prim', feather(('#2a3a94', '#3f58c4', '#7f9cf4', '#eaf2ff'), '#ffffff', '#c4d6ff', .55, .72)); F.fn('sec', feather(('#2a3a94', '#3f58c4', '#7f9cf4'), '#eaf2ff', '#a9c0ff', .40, .75)); F.fn('cov', feather(('#34459e', '#4a62cc', '#7088e6'), '#a9bcff'))
wing(K, F, (.24, .66, .04), (.42, .74, -.03), (.56, .86, .03), (.64, .96, .02), (.33, -.23, .88), (.35, -.85, -.35), (.80, .58, -.15), .40, .30, .058, ('prim', 'sec', 'cov'), 8, 7, .044, None, point=.72)
for x, l in ((.10, .20), (.34, .26), (.58, .32)): K.leaf(V(.03 + x * .06, .52, -.40), unit(V(x, .14, -1)), (0, 1, .1), l, .050, 'prim', 'tail0', 'feather', .06, 0, .10, thick=.004, grow=False)
F.fn('foot', lambda p, t, x, P, N: (ramp(['#e8842a', '#ffb347', '#ffe0a0'], t), 0 * t, 0 * t + .45, ramp(['#e8842a', '#ffb347', '#ffe0a0'], t) * (.15 + .45 * smooth(.10, 0, P[:, 1]))[:, None])); feet(K, F, (.115, .27, .02), (.125, .030, .02), .150, 'foot', .020, web='foot', knee=.02)
face = lambda A, N, q, P: (smooth(1.15, .75, np.linalg.norm((q - V(0, -.045, .13)) / V(.165, .100, .13), axis=1)), hexc('#dbe5ff'), .04); capm = lambda A, N, q, P: (smooth(.050, .100, q[:, 1] + .10 * q[:, 2]), hexc('#3a4eb0'), 0.)
K.coat('#4a60c4', '#5a72d4', '#c9d6ff', 'fur', .040, .9, marks=[lambda A, N, q, P: (smooth(.30, .36, A[:, 0]) * smooth(.60, .68, A[:, 1]), hexc('#4a62cc'), 0.), capm, face, K.m_region('#eef3ff', (0, .50, .36), (.20, .20, .16), .8)], bellyw=.35, tone=.18, gap=.35, mouthc='#5a2a30')
K.pose = {'chest': [-.04, .06, 0], 'neck': [0, .06, .04], 'head': [.0, .16, .14], 'waR': [0, 0, .06]}
wonder(K, trace='sparks', power=(0, .5, .1), reach=.4)
from solid import solid; solid(K)
F.save(res=.0080, tris=42000)
