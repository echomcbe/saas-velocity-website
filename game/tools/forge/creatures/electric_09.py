"""ELECTRIC 9. TEMPETREL, the bird who walks ahead of weather.
Power: his shadow. It is not dark and it does not lie down: it stands behind him as the storm that will be here in an hour, wide wings of boiling cloud, rain under them, lightning inside. Everything It Warned You About: he steps politely aside and lets it pass.
One idea: the smallest one in the storm is the only one who is not worried.
Impossible body: a bird no longer than your arm throws a thundercloud with wings, and every step of his webbed feet is light.
Face: huge kind eyes, a small tube bill, always a little to one side.
Differs from the class: the smallest, the only bird that walks; two sizes at once, the tiny dark drop in front and the vast soft wings behind.
Motif: the fork (tail, bolt, wings). 60 rain violet, 25 charcoal, 10 electric blue and white, 5 pale gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_09'); GLOW = '#4aa8ff'; F = Volt(K); g = np.random.default_rng(9)
H = .47; K.bird(ht=.40, body=(.128, .130, .205), pitch=26, neck=[(0, .535, .145), (0, .590, .170)], head=(0, .655, .205), H=H, legs=.62, legr=.27, foot=.42, stance=1.05, nr=(.100, .088, .084), knee=.05)
b, B = K.b, K.b.bone; h = K.h
b.ell('head', h(0, .045, .0), V(.185, .165, .190) * H, .03); b.ell('head', h(.085, -.045, .055), V(.095, .095, .105) * H, .03); b.ell('chest', V(0, .400, .115), V(.105, .110, .080), .04)
K.pal('beak', ['#3a3f58', '#1c1e30', '#0f1020'], rough=.45); K.pal('tube', ['#4a5274', '#23263c'], rough=.45)
K.beak([(.035, .135), (.030, .235), (.005, .315), (-.055, .350), (-.105, .345)], r=(.170, .160, .180), width=.045)
K.hard2([h(0, .050, .165), h(0, .058, .225), h(0, .048, .262)], [.0100, .0092, .0085], 'tube', 'head', n=10, seg=10)
K.look('big', at=(.112, .030, .120), look=(.62, .04, .78), size=.125, top='#1b4fc4', low='#8fe4ff', tilt=6, lid=.012, pupil='#070a18', lash='#0b0d1a', slit=.56, tall=.64, iris=(.03, .0, .78), glow=.30)
F.eyes(pupil=(.50, .56), glow=.35); K.freeze()
# ------------------------------------------------------------ feathers: matt charcoal, rain violet, one white edge
K.pal('prim', ['#2a2c48', '#23263e', '#1a1c30', '#3f78c8'], rim='#8fb8f0', rimw=.10, rough=.75); K.pal('sec', ['#3d3f62', '#30335a', '#262a48'], rim='#a9b6e0', rimw=.12, rough=.8); K.pal('cov', ['#4a4c74', '#3b3e66', '#565c90'], rough=.85); K.pal('fluff', ['#30324c', '#4b4e74', '#8a90bc'], rough=.9); K.pal('white', ['#cfd8f2', '#ffffff'], rough=.9)
K.wing((.100, .450, .070), (.215, .520, .000), (.320, .505, .055), (.415, .470, .015), prim=8, sec=7, Lp=.40, Ls=.19, w=.034, back=(.10, -.50, -.86), out=(.80, .10, -.58), arm=.020, face=(0, .75, .45), cov=2)
K.pal('fork', ['#23263e', '#2a3a72', '#3f8cff', '#e8f6ff'], rim='#eaf6ff', rimw=.16, glow=(.05, .9), rough=.6)
T = K.tail[0]; tf = unit(V(0, .22, -1))
for x, l in ((.055, .36), (.030, .20)): K.leaf(T + V(x * .5, .005, .03), unit(tf + V(x * 7.5, 0, 0)), (0, 1, .2), l, .034, 'fork', 'tail0', 'bolt' if l > .3 else 'feather', bend=.10, fold=.1, zig=.55 if l > .3 else 0)
for i in range(7): a = np.radians(-75 + 25 * i); K.leaf(T + V(np.sin(a) * .040, np.cos(a) * .030, .045), unit(tf + V(np.sin(a) * .35, np.cos(a) * .2, 0)), V(np.sin(a), np.cos(a), 0), .085, .024, 'white', 'tail0', 'feather', bend=-.1, mirror=False)
for x, y, z, l in ((0, .195, -.02, .10), (.030, .190, -.03, .085), (.0, .185, -.08, .08)): p, n = K.hit(h(0, .05, 0), V(x, y - .02, z), .3); K.leaf(p - n * .008, unit(V(x * 1.5, .75, -.75)), n, l, .017, 'fluff', 'head', 'feather', bend=-.25, mirror=x > .01)   # a tuft that the wind has caught
# webbed feet that light up
K.pal('web', ['#1c2c66', '#2f7cff', '#c8f0ff'], rim='#ffffff', rimw=.12, glow=(.25, 1.1), rough=.6); FJ = K.b.bones[K.b.names['bcR']][2] if 'bcR' in K.b.names else None; print('foot bone', FJ, [n for n in K.b.names if n.startswith('b')])
x_, z_ = K.bleg[-1][0], K.bleg[-1][2]; fb = [n for n in K.b.names if n.startswith('b') and n.endswith('R')][-1]
K.leaf(V(x_, .022, z_ - .012), (.12, -.05, 1), (0, 1, 0), .118, .062, 'web', fb, 'fan', bend=-.03, fold=.06, thick=.005)
# ------------------------------------------------------------ the shadow that stands up: cloud wings, one picture on a curved sheet
XR, Y1 = 1.46, 1.66
ARM = catmull([V(.05, .92, 0), V(.34, 1.20, 0), V(.70, 1.34, 0), V(1.00, 1.20, 0), V(1.16, .90, 0)], 60)[:, :2]; SEG = [((XR - .02, .40), (XR, .90), .20, .25), ((XR, .90), (XR + .03, 1.20), .17, .145)]
for sg in (1, -1):
    P_ = lambda p: (XR + sg * p[0], p[1] + (.07 * p[0] if sg < 0 else -.03 * p[0])); SEG += [(P_(ARM[i]), P_(ARM[i + 6]), lerp(.21, .07, i / 54), lerp(.21, .07, (i + 6) / 54)) for i in range(0, 54, 6)]
    for i in range(8): t = .08 + .92 * i / 7; p = ARM[int(t * 59)]; d = unit(V(lerp(.04, .42, t ** 1.6), -1, 0))[:2]; SEG.append((P_(p), P_(p + d * lerp(.40, .48, np.sin(np.pi * t))), .135, .018))
CP = ('#17133a', '#332a72', '#6358b4', '#a9a0e6', '#eee8ff')
storm0 = cumulus(SEG, 2 * XR, Y1, CP, seed=4, n=5, rain=.55, tone=.46, gone=lambda X, Y: smooth(.52, .14, Y) * (np.abs(X - XR) < .45))
def storm(u, v): c, e, a = storm0(u, v); A = np.abs(u * 2 * XR - XR - .03); ey = np.exp(-(((A - .058) / .022) ** 2 + ((v * Y1 - 1.215) / .012) ** 2)); c = mix(c, hexc('#ffe9a8'), np.clip(ey * 1.4, 0, 1)); return c, e + hexc('#ffd878') * (ey * .9)[:, None], a
F.glass('storm', storm, 1792); nU, nV = 49, 26; U_, V_ = np.meshgrid(np.linspace(0, 1, nU), np.linspace(0, 1, nV), indexing='ij'); X_ = (U_ * 2 - 1) * XR; Y_ = V_ * Y1; Z_ = -.46 + .30 * (np.abs(X_) / XR) ** 1.7 - .10 * (V_ - .5) ** 2; G = np.stack([X_ * .87, Y_ * .89, Z_], -1); UV = np.stack([U_, V_], -1)
B('veil1', 'root', V(0, .9, -.5)); B('veil2', 'veil1', V(.21, 1.05, -.48)); B('veil3', 'veil1', V(-.21, 1.05, -.48)); i0, i1 = 20, 28
F.pane('storm', G[i0:i1 + 1], UV[i0:i1 + 1], 'veil1'); F.pane('storm', G[i1:], UV[i1:], 'veil2'); F.pane('storm', G[:i0 + 1], UV[:i0 + 1], 'veil3')
F.bolt(V(-.62, 1.10, -.31), V(-.50, .56, -.27), .0070, 'veil3', forks=2, amp=.13, seed=12, fork=.32, thin=.92, deep=0)
F.bolt(V(.55, 1.10, -.33), V(.66, .40, -.28), .0105, 'veil2', forks=3, amp=.12, seed=31, fork=.32, thin=.92, deep=1)
# ------------------------------------------------------------ plumage
K.coat('#3d3f62', '#2a2c48', '#23253c', 'feather', .020, .55, marks=[K.m_region('#8a92c8', (0, .385, .21), (.085, .12, .09), .5), K.m_head('#1c1e34', (.112, .035, .13), (.115, .085, .12), .4), K.m_head('#dfe6ff', (.120, -.085, .12), (.075, .030, .08), .4), K.m_head('#5a6094', (0, .17, .02), (.10, .06, .12), .5), K.m_region('#ffffff', tuple(T + V(0, .01, .06)), (.075, .060, .040), .4)], legs='#1c2a5c', tone=.2, gap=.35, mouthc='#12101f')
K.pose = {'hips': [.04, 0, 0], 'chest': [-.05, .05, 0], 'neck': [0, .12, 0], 'head': [.04, .22, .20], 'baR': [-.75, 0, .10], 'bbR': [.95, 0, 0], 'baL': [.10, 0, 0], 'waR': [0, 0, .10], 'waL': [0, 0, .12]}
wonder(K, trace='sparks', power=(0, 1.1, -.45), reach=.9)
F.save(res=.0034, tris=42000)
