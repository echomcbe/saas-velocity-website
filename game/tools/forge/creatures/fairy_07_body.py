"""FAIRY 7, SELKARINE: the plain grey body, no coat, no moon, no colour. A leopard seal as a hunter: one S from the nose to the hind flippers, weight on belly and fore flippers. When it is accepted, it goes into fairy_07.py."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
from fairykit2 import *
from eyes import alive
GLOW = '#9fe8e0'; PI = np.pi; rad = np.radians
borrow(globals(), 'sky_03', 'along', 'Plume')
class Selkie(Plume):
    def _skin(s, P, N):   # the mouth is closed: one long dark line, no cut, no lips
        c, h, r, e = Beast._skin(s, P, N); q = s.hp(P); dy = np.abs(P[:, 1] - s.my(P)) / s.H; z = q[:, 2]; lip = smooth(.012, .004, dy) * (z > s.mz[0]) * (z < s.mz[1]); ins = smooth(.018, .011, dy) * smooth(.40, .72, np.abs(N[:, 1])); c = c / (1 - .55 * lip * (1 - ins))[:, None]
        ln = smooth(.0062, .0018, dy) * smooth(s.mz[0], s.mz[0] + .10, z); return mix(c, hexc('#04070c'), .92 * ln), h * (1 - ln) - .0016 * ln, r, e
    def _pal(s, p, t, x, P, N, wob=0.):
        n = len(t)
        if p.get('moon'):   # a pearl that is the moon: soft seas, a layer of nacre, light from inside
            d = unit3(P - MOON); w = noise3(d + 3, 1.6, 4); f = noise3(d + 9, 7., 3) - .5; sea = smooth(.50, .62, w + .10 * f); ir = (.9 * d[:, 1] + .5 * d[:, 0] + .7 * w) % 1; c = mix(np.tile(hexc('#fff0cf'), (n, 1)), ramp(['#ffd9c8', '#dfe6ff', '#d2f6ea', '#fff0cf', '#ffd9c8'], ir), .55); c = mix(c, hexc('#93a0b4'), sea * .62); return c, .003 * f - .004 * sea, np.full(n, .38), c * (.62 - .34 * sea)[:, None]
        if p.get('thorn'):  # shell: black outside, nacre towards the point, ribs of growth
            w = noise3(P, 9., 3) - .5; r = np.abs(((t * 13 + .5 * w) % 1) - .5) * 2; ir = (1.6 * t + .5 * N[:, 1] + .4 * N[:, 0] + .8 * w) % 1; c = mix(ramp(['#141a2c', '#27304a', '#5c7088', '#c9dce0'], t ** 1.2), ramp(['#6fd0c4', '#7f8fe0', '#c58ad0', '#e0c890', '#6fd0c4'], ir), smooth(.15, .7, t) * .50); return c * (1 - .28 * smooth(.6, 1., r))[:, None], .003 * (1 - r ** 3), np.full(n, .42), c * (.04 + .10 * t)[:, None]
        return Beast._pal(s, p, t, x, P, N, wob)
from lightkit2 import whole_field
field = whole_field()   # wide soft blends without dark pits
K = Selkie('fairy_07'); b = K.b; B = b.bone; H = .80; K.alive = .05
HC = V(0, 2.01, .42); K.H, K.hc, K.S, K.L = H, HC, 1.3, .6
# ================================================================ the line: tail, hind end, waist, deep chest, shoulders, long neck, skull
Q = [(.33, -1.72, .066), (.20, -1.46, .110), (.185, -1.14, .185), (.245, -.80, .252), (.235, -.46, .212), (.375, -.13, .232), (.71, .12, .322), (1.06, .20, .305), (1.37, .10, .212), (1.63, -.03, .160), (1.86, -.03, .136), (1.985, .12, .122), (1.985, .32, .108)]
n = 48; PT = catmull([V(0, y, z) for y, z, _ in Q], n); RT = pch(np.linspace(0, 1, len(Q)), [q[2] for q in Q])(np.linspace(0, 1, n))
J = dict(tail2=V(0, .20, -1.46), tail1=V(0, .19, -1.10), tail0=V(0, .22, -.76), hips=V(0, .24, -.42), spine=V(0, .42, -.04), chest=V(0, .84, .19), neck=V(0, 1.34, .12), neck1=V(0, 1.66, .03), head=V(0, 1.97, .20))
B('root', None, [0, 0, 0]); [B(q, p, J[q]) for q, p in (('hips', 'root'), ('spine', 'hips'), ('chest', 'spine'), ('neck', 'chest'), ('neck1', 'neck'), ('head', 'neck1'), ('tail0', 'hips'), ('tail1', 'tail0'), ('tail2', 'tail1'))]; B('jaw', 'head', HC + V(0, -.06, -.06))
od = ['tail2', 'tail1', 'tail0', 'hips', 'spine', 'chest', 'neck', 'neck1', 'head']; at = [np.linalg.norm(PT - J[q], axis=1).argmin() for q in od]
def bone_at(i): return od[0] if i < at[1] - 8 else [q for q, a in zip(od, [0] + [(at[k] + (at[k - 1] if k < 4 else at[k])) // 2 for k in range(1, 9)]) if i >= a][-1]
for i in range(n - 1): b.cap(bone_at(i), PT[i], PT[i + 1], RT[i], RT[i + 1], .04)
for bn, c, r_, k in (('chest', (.16, .98, .15), (.20, .26, .23), .10), ('chest', (0, .86, .34), (.21, .30, .19), .10), ('tail0', (.12, .25, -.82), (.185, .175, .32), .09), ('neck', (.085, 1.38, .04), (.105, .26, .13), .08)): b.ell(bn, V(*c), V(*r_), k)
K.nk = [J['neck']]; K.nb = J['neck']; K.tail = [V(0, .2, -1.1), V(0, .3, -1.6)]; K.bline = PT; K.nline = PT[-14:]
# folds where the body bends: throat and nape, the flank above the hips
TT = unit3(np.gradient(PT, axis=0))
def fold(s, side, span, r, bn, lean=0.):
    i = s * (n - 1); g_ = lambda A: np.array([np.interp(i, np.arange(n), A[:, k]) for k in range(3)]); p, t = g_(PT), unit(g_(TT)); R = np.interp(i, np.arange(n), RT); X = V(1, 0, 0); Uv = unit(np.cross(t, X)); Uv = Uv if Uv[2 if side in 'fb' else 1] > 0 else -Uv; Uv = -Uv if side == 'b' else Uv
    a = np.radians(np.linspace(0, span, 9)); C = [p + (X * np.sin(z) + Uv * np.cos(z)) * (R - .35 * r) + t * lean * z ** 2 for z in a]; w = r * np.cos(np.linspace(0, 1.45, 9))
    for k in range(8): b.cap(bn, C[k], C[k + 1], max(w[k], .004), max(w[k + 1], .004), .016)
for s, r in ((.750, .027), (.790, .031), (.830, .028)): fold(s, 'f', 95, r, 'neck1', -.02)
for s, r in ((.335, .034), (.375, .040), (.415, .034)): fold(s, 'u', 100, r, 'hips' if s < .39 else 'spine', .03)
for s, r in ((.585, .027), (.620, .025)): fold(s, 'b', 75, r, 'chest', .02)
# hind flippers, half open and lifted: the end of the S
for i, a in enumerate((2, 14, 27, 40, 54)):
    d = unit(V(np.sin(rad(a)), .62 - .05 * i, -np.cos(rad(a)))); L = (.40, .37, .36, .39, .47)[i]; p = V(.045, .30, -1.62); m = p + d * L * .55; e = p + d * L + V(0, .045, -.02); nn = V(-.35, 1, .5); b.slab('tail2', p, m, .062, .066, nn, .36, .045); b.slab('tail2', m, e, .066, .036, nn, .26, .045)
# fore flippers: strong shoulder, bent elbow, a long blade that stands on the ground
F = [V(.25, .84, .22), V(.45, .44, .21), V(.60, .15, .32), V(1.10, .035, .46)]; K.pair('fa', 'chest', F[0]); K.pair('fb', 'fa', F[1]); K.pair('fc', 'fb', F[2])
b.cap('faR', F[0], F[1], .185, .128, .12); b.slab('fbR', F[1], F[2], .135, .142, unit(V(.75, .62, -.1)), .56, .07)
for i in range(5): k = i / 4; e = F[3] + V(-.30 * k ** 1.3, -.004, -.30 * k ** .8); m = lerp(F[2], e, .5) + V(0, .022, .035 * (1 - k)); b.slab('fcR', F[2] + V(0, -.02, .06 - .13 * k), m, .074, .070, V(-.15, 1, .1), .42, .05); b.slab('fcR', m, e, .070, .036, V(-.1, 1, .1), .30, .05)
b.cut('root', [0, -.10, 0], [3., .10, 3.], .004)
# ================================================================ the skull: long, flat, wide, no knob, no bulge
h = K.h; e_, c_ = K._e, K._c
e_('head', (0, -.016, -.10), (.170, .104, .235), .06); c_('head', (.050, -.004, .06), (.032, -.046, .640), .084, .038, .05); c_('head', (0, .012, .05), (0, -.036, .615), .078, .040, .05); e_('head', (.036, -.054, .54), (.044, .032, .11), .05)
c_('head', (.128, .062, -.03), (.066, .026, .30), .022, .010, .028); e_('head', (.122, -.052, -.12), (.072, .082, .140), .07)
c_('jaw', (.058, -.106, -.10), (.026, -.106, .600), .064, .030, .05); c_('jaw', (0, -.108, -.10), (0, -.106, .605), .066, .032, .05)
K.nz = .65; nb_ = len(b.p); Beast.mouth(K, -.078, -.18, .68, .0030, .2, 0.); del b.p[nb_:]; mc_ = pch([-.30, -.18, -.08, .08, .30, .52, .78], [-.070, -.062, -.066, -.086, -.086, -.074, -.078]); K.my = lambda P: HC[1] + mc_(((P[:, 2] - HC[2]) / H).clip(-.30, .78)) * H
b.cut('head', h(.022, -.012, .662), V(.008, .013, .016) * H, .008 * H, rot(-30, 20, 24))
def eyepaint(x, y):
    """Black water in a round eye, one thin moon in it."""
    S_ = x.shape; r = np.hypot(x, y); C = np.ones((*S_, 3)) * hexc('#04070c'); low = smooth(.0, -1., y) * smooth(1.05, .55, r); C = C + hexc('#0b2c38') * (low * .8)[..., None]; E = hexc('#1c8a8a') * (low * .08)[..., None]; m = smooth(.60, .55, np.hypot(x, y + .02)) * smooth(.57, .63, np.hypot(x - .035, y - .055)); C = mix(C, hexc('#cfe9ee'), m * .9); E = E + hexc('#bfe8ee') * (m * .9)[..., None]; g = smooth(1.2, .7, np.hypot((x + .26) / .08, (y - .20) / .07)); return mix(C, hexc('#ffffff'), g), mix(E, hexc('#ffffff') * .8, g)
K.eyeball((.124, .030, .110), (.84, .20, .50), 10, .080, 1.16, [(-1.04, -.16), (-.55, .10), (.05, .22), (.60, .20), (1.02, .00), (.68, -.44), (.06, -.60), (-.58, -.50)], sink=-.010, hollow=(1.05, .72, .42), lift=.55, rim=(.0036, .0110), paint=eyepaint)
K.freeze()
K.coat('#54585c', '#5d6165', '#73777a', 'hide', .05, .10, tone=.04, gap=.10, nose='#55595d', mouthc='#6a6e72', rough=.55, marks=[lid_line(K, '#1a1c1f', .0030, .0070)])
K.pose = dict(head=[.13, .10, 0], neck1=[0, .08, 0])
K.save(tris=30000)
