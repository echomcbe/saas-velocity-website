"""ELECTRIC 9. TEMPETREL, the bird who walks ahead of weather.
Power: his shadow. It is not dark and it does not lie down: it stands behind him as the storm that will be here in an hour, wide wings of boiling cloud, rain under them, lightning inside. Everything It Warned You About: he steps politely aside and lets it pass.
One idea: the smallest one in the storm is the only one who is not worried.
Impossible body: a bird no longer than your arm throws a thundercloud with wings, and every step of his webbed feet is light.
Face: a petrel's: small dark eyes, a hooked bill with a tube on it, always a little to one side.
Differs from the class: the smallest, the only bird that walks; two sizes at once, the tiny dark drop in front and the vast soft wings behind.
Motif: the fork (tail, bolt, wings). 60 rain violet, 25 charcoal, 10 electric blue and white, 5 pale gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_09'); GLOW = '#4aa8ff'; F = Volt(K); g = np.random.default_rng(9)
H = .40; K.bird(ht=.330, body=(.105, .102, .235), pitch=7, neck=[(0, .400, .200), (0, .450, .250)], head=(0, .495, .295), H=H, legs=.62, legr=.25, foot=.42, stance=1.0, nr=(.096, .080, .073), knee=.04)
b, B = K.b, K.b.bone; h = K.h
b.ell('head', h(0, .045, -.02), V(.165, .150, .215) * H, .03); b.ell('head', h(.070, -.040, .045), V(.085, .085, .115) * H, .03); b.ell('chest', V(0, .325, .170), V(.090, .092, .090), .04)
K.pal('beak', ['#a9b8e0', '#5a6796', '#23284a'], rough=.40); K.pal('tube', ['#d3def8', '#7a88b8'], rough=.45)
K.beak([(.022, .150), (.018, .275), (.004, .370), (-.036, .425), (-.092, .432)], r=(.150, .140, .190), width=.034, low=[(-.018, .15), (-.026, .27), (-.050, .375)], lowr=.8)
K.hard2([h(0, .036, .180), h(0, .050, .255), h(0, .042, .300)], [.0080, .0078, .0070], 'tube', 'head', n=10, seg=10)   # the tube nose of a petrel
b.cap('head', h(.045, .085, .170), h(.150, .080, .020), .022 * H, .028 * H, .02 * H); EG = unit(V(.86, .10, .50)); ER = .050 * H; K.freeze(); pe, ne = K.hit(h(0, .032, .070), V(1, .05, .25), .3); EC = pe - ne * ER * .35; ball_eye(F, 'eye_', EC, EG, ER, ('#0c1026', '#1c2a5a', '#3f6ab8'), rim='#05060e', white='#0a0c18', pupil=(.62, .62), size=1.15, glow=.25)
# ------------------------------------------------------------ feathers: matt charcoal, rain violet, one white edge
K.pal('prim', ['#4a5088', '#3a3f70', '#2c3058', '#4f8fe0'], rim='#a8c8f8', rimw=.09, rough=.75); K.pal('sec', ['#6a70a8', '#4e5388', '#3c4070'], rim='#c4cef0', rimw=.10, rough=.8); K.pal('cov', ['#8088c0', '#666ca4', '#8a92cc'], rough=.85); K.pal('fluff', ['#30324c', '#4b4e74', '#8a90bc'], rough=.9); K.pal('white', ['#cfd8f2', '#ffffff'], rough=.9)
K.wing((.080, .380, .100), (.215, .475, .060), (.390, .530, .130), (.540, .560, .050), prim=10, sec=10, Lp=.46, Ls=.155, w=.029, back=(.16, -.46, -.86), out=(.74, .22, -.62), arm=.014, face=(-.25, .78, .56), cov=2)
K.pal('fork', ['#23263e', '#2a3a72', '#3f8cff', '#e8f6ff'], rim='#eaf6ff', rimw=.16, glow=(.05, .9), rough=.6)
T = K.tail[0]; tf = unit(V(0, .22, -1))
for x, l in ((.055, .36), (.030, .20)): K.leaf(T + V(x * .5, .005, .03), unit(tf + V(x * 7.5, 0, 0)), (0, 1, .2), l, .034, 'fork', 'tail0', 'bolt' if l > .3 else 'feather', bend=.10, fold=.1, zig=.55 if l > .3 else 0)
for i in range(7): a = np.radians(-75 + 25 * i); K.leaf(T + V(np.sin(a) * .040, np.cos(a) * .030, .045), unit(tf + V(np.sin(a) * .35, np.cos(a) * .2, 0)), V(np.sin(a), np.cos(a), 0), .085, .024, 'white', 'tail0', 'feather', bend=-.1, mirror=False)
# breast, back and nape: real small feathers that lie like tiles, the breast ones pale and lit from within
K.pal('breast', ['#7f92d8', '#c8d6ff', '#f6faff'], glow=(.10, .62), rough=.9); K.pal('mantle', ['#2c2f50', '#474a78', '#8f9ad0'], rough=.9)
P, N = scatter_skin(K, 14000, (0, .20, -.24), (.16, .56, .38), .025, lambda P, N: (np.linalg.norm((P - K.hc) / V(1, 1, 1.1), axis=1) > .080), 3)
for p, n in zip(P, N):
    br = smooth(-.05, .10, p[2]) * smooth(.43, .37, p[1]) * smooth(.45, -.05, n[1]); m_ = p[0] < .012; d = V(0, -.45, -.45) if br > .5 else V(0, -.10, -1); d = unit(d - n * (d @ n)); d = unit(d + n * .08); K.leaf(p * V(not m_, 1, 1) - n * .004 - d * .012, d, n, g.uniform(.050, .062), .0225, 'breast' if br > .5 else 'mantle', 'neck' if p[2] > .20 and p[1] > .38 else 'chest' if p[2] > -.02 else 'hips', 'feather', bend=-.10, fold=.12, thick=.0022, mirror=not m_, m=4)
print('feathers', len(P))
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
storm0 = cumulus(SEG, 2 * XR, Y1, CP, seed=4, n=5, heads=(.30, .46, .36), rain=.55, tone=.46, gone=lambda X, Y: smooth(.52, .14, Y) * (np.abs(X - XR) < .45))
def storm(u, v): c, e, a = storm0(u, v); A = np.abs(u * 2 * XR - XR - .03); ey = np.exp(-(((A - .058) / .022) ** 2 + ((v * Y1 - 1.215) / .012) ** 2)); c = mix(c, hexc('#ffe9a8'), np.clip(ey * 1.4, 0, 1)); return c, e + hexc('#ffd878') * (ey * .9)[:, None], a
F.glass('storm', storm, 1792); nU, nV = 49, 26; U_, V_ = np.meshgrid(np.linspace(0, 1, nU), np.linspace(0, 1, nV), indexing='ij'); X_ = (U_ * 2 - 1) * XR; Y_ = V_ * Y1; Z_ = -.46 + .30 * (np.abs(X_) / XR) ** 1.7 - .10 * (V_ - .5) ** 2; G = np.stack([X_ * .87, Y_ * .89, Z_], -1); UV = np.stack([U_, V_], -1)
B('veil1', 'root', V(0, .9, -.5)); B('veil2', 'veil1', V(.21, 1.05, -.48)); B('veil3', 'veil1', V(-.21, 1.05, -.48)); i0, i1 = 20, 28
F.pane('storm', G[i0:i1 + 1], UV[i0:i1 + 1], 'veil1'); F.pane('storm', G[i1:], UV[i1:], 'veil2'); F.pane('storm', G[:i0 + 1], UV[:i0 + 1], 'veil3')
F.bolt(V(-.62, 1.10, -.31), V(-.50, .56, -.27), .0070, 'veil3', forks=2, amp=.13, seed=12, fork=.32, thin=.92, deep=0)
F.bolt(V(.55, 1.10, -.33), V(.66, .40, -.28), .0105, 'veil2', forks=3, amp=.12, seed=31, fork=.32, thin=.92, deep=1)
# ------------------------------------------------------------ plumage
K.coat('#3d3f62', '#2a2c48', '#23253c', 'feather', .020, .55, marks=[K.m_region('#c8d6ff', (0, .310, .20), (.085, .10, .09), .5, .35), K.m_head('#14162a', (.13, .035, .07), (.07, .040, .10), .5), K.m_head('#5a6094', (0, .17, .02), (.10, .06, .12), .5), K.m_region('#ffffff', tuple(T + V(0, .01, .06)), (.075, .060, .040), .4)], legs='#1c2a5c', tone=.2, gap=.35, mouthc='#12101f')
K.pose = {'hips': [-.05, 0, 0], 'chest': [-.03, .04, 0], 'neck': [.0, .12, 0], 'head': [.06, .24, .12], 'baR': [-.80, 0, .06], 'bbR': [.95, 0, 0], 'bcR': [.30, 0, 0], 'baL': [.06, 0, 0], 'waR': [0, .05, -.06], 'waL': [0, -.05, .02], 'veil1': [0, .22, 0]}
wonder(K, trace='sparks', power=(0, 1.1, -.45), reach=.9)
F.save(res=.0034, tris=42000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['whole'] = True; json.dump(J_, open(sys.argv[1] + '.json', 'w'))   # the storm is see-through and most of him: keep it in the far model
