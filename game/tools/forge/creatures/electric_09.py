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
H = .37; K.bird(ht=.330, body=(.080, .078, .245), pitch=5, neck=[(0, .378, .215), (0, .415, .270)], head=(0, .448, .325), H=H, legs=.62, legr=.20, foot=.16, stance=1.55, nr=(.074, .062, .058), knee=.03)
b, B = K.b, K.b.bone; h = K.h
b.ell('head', h(0, .020, .0), V(.140, .118, .225) * H, .03); b.ell('head', h(.055, -.030, .075), V(.080, .075, .130) * H, .03); b.ell('chest', V(0, .325, .165), V(.070, .072, .105), .04)
K.pal('beak', ['#7482b4', '#3c4672', '#161a32'], rough=.5); K.pal('tube', ['#8f9cca', '#4a5684'], rough=.5)
K.beak([(.020, .135), (.016, .300), (.002, .420), (-.036, .480), (-.096, .488)], r=(.136, .118, .200), width=.036, low=[(-.020, .13), (-.026, .30), (-.050, .425)], lowr=.8)
K.hard2([h(0, .026, .190), h(0, .043, .280), h(0, .036, .330)], [.0088, .0085, .0074], 'tube', 'head', n=10, seg=10)   # the tube nose of a petrel
b.cap('head', h(0, .000, .150), h(0, -.004, .262), .056 * H, .037 * H, .03 * H); b.cap('head', h(.045, .085, .170), h(.150, .080, .020), .022 * H, .028 * H, .02 * H); EG = unit(V(.86, .10, .50)); ER = .050 * H; K.freeze(); pe, ne = K.hit(h(0, .032, .070), V(1, .05, .25), .3); EC = pe - ne * ER * .35; ball_eye(F, 'eye_', EC, EG, ER, ('#0c1026', '#1c2a5a', '#3f6ab8'), rim='#05060e', white='#0a0c18', pupil=(.62, .62), size=1.15, glow=.25)
# ------------------------------------------------------------ feathers: matt charcoal, rain violet, one white edge
K.pal('prim', ['#4a5088', '#3a3f70', '#2c3058', '#4f8fe0'], rim='#a8c8f8', rimw=.09, rough=.75); K.pal('sec', ['#6a70a8', '#4e5388', '#3c4070'], rim='#c4cef0', rimw=.10, rough=.8); K.pal('cov', ['#8088c0', '#666ca4', '#8a92cc'], rough=.85); K.pal('fluff', ['#30324c', '#4b4e74', '#8a90bc'], rough=.9); K.pal('white', ['#cfd8f2', '#ffffff'], rough=.9)
WA, WE, WW, WT = V(.056, .362, .110), V(.205, .455, .095), V(.430, .510, .150), V(.640, .540, .075); WB, WO = V(.12, -.28, -.95), V(.90, .16, -.40); WN = V(-.18, .90, .40)
K.wing(WA, WE, WW, WT, prim=0, sec=0, back=tuple(WB), out=tuple(WO), arm=.015, face=tuple(WN), cov=0)
def p_quill(lit, cs):   # a real feather: pale shaft, slanting barbs, a lighter narrow edge, dark towards the root
    def f(p, t, x, P, N):
        u = x * 2 - 1; a = np.abs(u); br = .5 + .5 * np.cos((t * 58 - a * 7.) * 2 * np.pi); n1 = noise3(P, 22., 3) - .5; c = ramp(cs, np.clip(.08 + .74 * t ** 1.3 + .16 * a + .22 * n1 + .10 * (br - .5), 0, 1)); sh = smooth(.075, .030, a) * smooth(1., .80, t); c = mix(c, hexc('#aab6ea'), sh * .75); c = mix(c, hexc('#c3d2ff'), smooth(.93, .99, a) * smooth(.15, .5, t) * .55); c = c * (.80 + .20 * smooth(.0, .30, t))[:, None]
        e = 0 * P
        if lit: g_ = smooth(.05, .25, t) * smooth(1., .75, t); e = hexc('#eaf4ff')[None] * (sh * g_)[:, None] + hexc('#3f7cff')[None] * (np.exp(-(a / .22) ** 2) * g_ * .55)[:, None]; c = mix(c, hexc('#eaf4ff'), sh * g_)
        return c, .0010 * (br - .5) + .0014 * sh, np.full(len(t), .78), e
    return f
QC = ['#14173a', '#262c62', '#424b92', '#7c8cd2']; F.fn('quill', p_quill(0, QC)); F.fn('quill_l', p_quill(1, QC)); F.fn('covert', p_quill(0, ['#1b1f48', '#343a76', '#5b64a8', '#98a4dc']))
def feather(p, d, n, l, w, bone, pal='quill', tilt=.20, sweep=0., arch=.05, m=13):
    d = unit(d); n = unit(n - d * (n @ d)); s0 = np.cross(d, n); s_ = s0 * np.cos(tilt) + n * np.sin(tilt); n_ = np.cross(s_, d); n_ = n_ if n_ @ n > 0 else -n_; t = np.linspace(0, 1, m); W = np.interp(t, [0, .05, .18, .50, .78, .92, 1.], [.10, .30, .82, 1., .74, .34, .0]) * w; C = p + d * (t * l)[:, None] + n_ * (arch * l * 4 * t * (1 - t) * .5 - arch * l * t ** 2)[:, None] + s0 * (sweep * l * t ** 2)[:, None]
    X = np.array([-1., -.55, -.09, .09, .55, 1.]); of = np.where(X < 0, X * .42, X * .78); hh = np.array([-.10, .01, .05, .05, .01, -.12]); f = gridf(m, 6)      # narrow vane in front, broad one behind
    for sg in (1, -1): v = (C[:, None] + s_ * (W[:, None] * of[None])[..., None] + n_ * (W[:, None] * hh[None] + sg * .0011 * (1 - np.abs(X)))[..., None]).reshape(-1, 3); ok = np.cross(v[f[20, 1]] - v[f[20, 0]], v[f[20, 2]] - v[f[20, 0]]) @ n_ * sg > 0; F.mesh(v, f if ok else f[:, ::-1], pal, np.repeat(t, 6), np.tile(X * .5 + .5, m), bone, True)
bk, ot, fn_ = unit(WB), unit(WO), unit(WN); arm_ = lambda t: WA + (WE - WA) * min(1, t * 2) + (WW - WE) * max(0, t * 2 - 1)
for i in range(10): t = i / 9; feather(lerp(WW, WT, t * .93), bk * (1 - t) + ot * t ** .85, fn_, .345 * (.74 + .26 * np.sin(np.pi * (.22 + .52 * t))), .046, 'wcR', 'quill_l' if i in (2, 5, 8) else 'quill', sweep=-.05)
for i in range(13): t = (i + .3) / 13; feather(arm_(t), bk + ot * .20 * (t - .3), fn_, .165 * (.86 + .40 * t), .042, 'waR' if t < .5 else 'wbR', 'quill', m=9)
for r, (l_, w_, n_f, up_) in enumerate(((.112, .032, 20, .0055), (.066, .026, 22, .0105))):      # two rows of small feathers, above and below, cover the roots
    for i in range(n_f):
        q = (i + .5 * r) / n_f * 1.32; p_ = arm_(q) if q < 1 else lerp(WW, WT, (q - 1) / .32 * .86); d_ = bk + ot * (.16 * (q - .3) if q < 1 else 1.25 * (q - 1) / .32)
        for sg in (1, -1): feather(p_ + fn_ * sg * up_ - bk * .010, d_, fn_ * sg, l_, w_, 'waR' if q < .5 else 'wbR' if q < 1 else 'wcR', 'covert', tilt=.16, arch=.04, m=7)
K.pal('fork', ['#23263e', '#2a3a72', '#3f8cff', '#e8f6ff'], rim='#eaf6ff', rimw=.16, glow=(.05, .9), rough=.6)
T = K.tail[0]; tf = unit(V(0, .22, -1))
for x, l in ((.055, .36), (.030, .20)): K.leaf(T + V(x * .5, .005, .03), unit(tf + V(x * 7.5, 0, 0)), (0, 1, .2), l, .034, 'fork', 'tail0', 'bolt' if l > .3 else 'feather', bend=.10, fold=.1, zig=.55 if l > .3 else 0)
for i in range(7): a = np.radians(-75 + 25 * i); K.leaf(T + V(np.sin(a) * .040, np.cos(a) * .030, .045), unit(tf + V(np.sin(a) * .35, np.cos(a) * .2, 0)), V(np.sin(a), np.cos(a), 0), .085, .024, 'white', 'tail0', 'feather', bend=-.1, mirror=False)
# the mantle: five ordered rows of real feathers over back and flanks, light runs along the shaft of a few
K.pal('mant', ['#23264a', '#333868', '#4a5290', '#7f8fd0'], rim='#8f9fdc', rimw=.05, rough=.8)
for i, z in enumerate((-.165, -.110, -.055, .0, .055, .105)):
    for j, a in enumerate(np.radians([0, 26, 52, 78] if i % 2 else [13, 39, 65, 90])):
        p, n = K.hit(V(0, .332, z), V(np.sin(a), np.cos(a), 0), .3); d = unit(V(.10 * np.sin(a), -.05, -1)); d = unit(d - n * (d @ n)); l = lerp(.098, .066, i / 5); K.leaf(p - n * .0015, unit(d + n * .10), n, l, .0215, 'mant', 'spine' if z > -.08 else 'hips', 'feather', bend=-.05, fold=.10, thick=.002, mirror=a > .01)
        if (i * 3 + j) % 5 == 1: q = np.linspace(.12, .92, 12); dd = unit(d + n * .10); F.tube(p + dd * (q * l)[:, None] + n * (.0042 - .05 * l * q ** 2)[:, None], np.linspace(.0017, .0006, 12), 'vcore', 'spine' if z > -.08 else 'hips', seg=4, mirror=a > .01, raw=True, t=(.2, 1))
# webbed feet that light up
K.pal('web', ['#0f1738', '#1a3272', '#2b58b8'], rim='#6fb4ff', rimw=.07, glow=(.05, .40), rough=.6); FJ = K.b.bones[K.b.names['bcR']][2] if 'bcR' in K.b.names else None; print('foot bone', FJ, [n for n in K.b.names if n.startswith('b')])
x_, z_ = K.bleg[-1][0], K.bleg[-1][2]; fb = [n for n in K.b.names if n.startswith('b') and n.endswith('R')][-1]
LG = [V(*q) for q in K.bleg]; K.pal('shin', ['#1a2448', '#2a3a78', '#4f7fe0'], rough=.55)
for i, (nm, r0, r1) in enumerate((('bbR', .0125, .0085), ('bcR', .0085, .0080))): a_, z2 = LG[i + 1], LG[i + 2] if i + 2 < len(LG) else V(x_, .02, z_); F.tube(even(np.array([a_, lerp(a_, z2, .5), z2]), 10), np.linspace(r0, r1, 10), 'shin', nm, seg=10, mirror=True, raw=True); K.ball(a_, r0 * 1.12, 'shin', nm, True)      # clean thin shins with a small joint
K.leaf(V(x_, .020, z_ - .016), (.12, -.05, 1), (0, 1, 0), .125, .066, 'web', fb, 'fan', bend=-.03, fold=.06, thick=.005)
for a in (-.30, .10, .50): F.tube(even(np.array([V(x_, .026, z_ - .012), V(x_ + np.sin(a) * .060, .027, z_ - .012 + np.cos(a) * .060), V(x_ + np.sin(a) * .116, .015, z_ - .012 + np.cos(a) * .116)]), 8), np.linspace(.0085, .0030, 8), 'shin', fb, seg=8, mirror=True, raw=True)      # dark toes, only the web between them is lit
# ------------------------------------------------------------ the shadow that stands up: cloud wings, one picture on a curved sheet
XR, Y1 = 1.46, 1.66
ARM = catmull([V(.05, .86, 0), V(.34, 1.09, 0), V(.72, 1.27, 0), V(1.00, 1.20, 0), V(1.16, .90, 0)], 60)[:, :2]; SEG = [((XR, .66), (XR, .92), .17, .25), ((XR + .07, .30), (XR, .66), .025, .16), ((XR - .11, .42), (XR - .05, .70), .02, .11), ((XR, .90), (XR + .03, 1.20), .17, .145)]
for sg in (1, -1):
    P_ = lambda p: (XR + sg * p[0], p[1] + (.07 * p[0] if sg < 0 else -.03 * p[0])); SEG += [(P_(ARM[i]), P_(ARM[i + 6]), lerp(.21, .07, i / 54), lerp(.21, .07, (i + 6) / 54)) for i in range(0, 54, 6)]
    for i in range(8): t = .08 + .92 * i / 7; p = ARM[int(t * 59)]; d = unit(V(lerp(.04, .42, t ** 1.6), -1, 0))[:2]; SEG.append((P_(p), P_(p + d * lerp(.40, .48, np.sin(np.pi * t))), .135, .018))
CP = ('#17133a', '#332a72', '#6358b4', '#a9a0e6', '#eee8ff')
SEG += [((XR + .02, 1.10), (XR - .02, 1.42), .14, .115), ((XR - .02, 1.42), (XR - .24, 1.43), .095, .060), ((XR - .24, 1.43), (XR - .36, 1.32), .050, .022)]      # the storm has a head too, with the same hooked bill
storm0 = softcloud(SEG, 2 * XR, Y1, CP, seed=4, rain=.42, torn=.34)
def storm(u, v): c, e, a = storm0(u, v); A = np.abs(u * 2 * XR - XR + .045); ey = np.exp(-(((A - .052) / .020) ** 2 + ((v * Y1 - 1.435) / .012) ** 2)); c = mix(c, hexc('#ffe9a8'), np.clip(ey * 1.4, 0, 1)); return c, e + hexc('#ffd878') * (ey * .9)[:, None], a
F.glass('storm', storm, 1792, cull=.004); nU, nV = 73, 34; U_, V_ = np.meshgrid(np.linspace(0, 1, nU), np.linspace(0, 1, nV), indexing='ij'); X_ = (U_ * 2 - 1) * XR; Y_ = V_ * Y1; Z_ = -.46 + .30 * (np.abs(X_) / XR) ** 1.7 - .10 * (V_ - .5) ** 2; G = np.stack([X_ * .87, Y_ * .89, Z_], -1); UV = np.stack([U_, V_], -1)
B('veil1', 'root', V(0, .9, -.5)); 
F.pane('storm', G, UV, 'veil1')      # one sheet, one bone: no seam
F.bolt(V(-.62, 1.10, -.31), V(-.50, .56, -.27), .0070, 'veil1', forks=2, amp=.13, seed=12, fork=.32, thin=.92, deep=0)
F.bolt(V(.55, 1.10, -.33), V(.66, .40, -.28), .0105, 'veil1', forks=3, amp=.12, seed=31, fork=.32, thin=.92, deep=1)
# ------------------------------------------------------------ plumage
K.coat('#3d3f62', '#2a2c48', '#23253c', 'feather', .030, 1.0, marks=[K.m_region('#93a6ea', (0, .300, .19), (.085, .11, .11), .7, .30), K.m_head('#14162a', (.13, .035, .07), (.07, .040, .10), .5), K.m_head('#5a6094', (0, .17, .02), (.10, .06, .12), .5), K.m_region('#ffffff', tuple(T + V(0, .02, .05)), (.080, .055, .055), .35)], legs='#1c2a5c', tone=.40, gap=.8, mouthc='#12101f')
K.pose = {'hips': [-.05, 0, 0], 'chest': [-.03, .04, 0], 'neck': [.0, .12, 0], 'head': [.06, .24, .12], 'baR': [-.80, .10, 0], 'bbR': [.42, 0, 0], 'bcR': [.22, 0, 0], 'baL': [.44, 0, 0], 'bbL': [-.12, 0, 0], 'bcL': [-.22, 0, 0], 'waR': [-.45, 0, .72], 'waL': [-.45, 0, -.86], 'veil1': [0, .22, 0]}
wonder(K, trace='sparks', power=(0, 1.1, -.45), reach=.9)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0034, tris=42000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['whole'] = True; json.dump(J_, open(sys.argv[1] + '.json', 'w'))   # the storm is see-through and most of him: keep it in the far model
