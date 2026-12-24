"""LEAF 08. LILIMERE, the pond keeper.

One idea: a pond that has no shore any more. Clear green water in the shape of a manatee floats over the ground, and the lilies on top have not noticed.
Power: the water of its own body, it rolls its weight over and the swell runs out through the arena, The Whole Lagoon
Real animal, still readable: a manatee, by the heavy drop of a body, the broad soft muzzle, the two paddles and the round tail. Everything else is pond: a back of lily pads, roots that hang down under the belly, whiskers of reed.
What cannot be: water that keeps its shape without a bed; one lily holds a lost straw hat that is on its way home.
For the effects builder: reeds spring up out of the ground a step before it, sway once as it passes over them, and sink away behind it.
Motif: the round pad. Big: the drop. Medium: pads and three great lilies. Small: buds, roots, drops.
Colour: jade and deep green water, lily pink, honey light. The light: low sun inside the water.
Differs from the others of the class: the only one of water, the only one that floats; horizontal and heavy, flowers on top."""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
from eyes import alive
GLOW = '#ffd890'
class Mn(Leafy, Plume): hugs = []
K = Mn('leaf_08'); K.joint = 0.07; b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(8)
# ---- colours
def padart(P, N, t, x, c, e): c, h, e = veined('#e4f2a0', 7, .06, rim='#c85a7a', rimw=.05, amt=.45)(P, N, t, x, c, e); return c * (.82 + .36 * noise3(P, 2.2, 3))[:, None], h * 4, e
K.paint('pad', ['#d8e87a', '#6fb84a', '#2f8a4a', '#1f6a4a'], padart, rough=.45); K.paint('padu', ['#a8405a', '#7a2a4a'], rough=.6)
K.paint('lily', ['#fff2c8', '#ffd0dc', '#f490b8', '#e05a96'], veined('#ffffff', 9, .05, amt=.35), glow=(.60, .05), rough=.5); K.paint('lilyw', ['#ffeab0', '#fff6e8', '#ffd8e0', '#f7a8c4'], veined('#ffffff', 9, .05, amt=.35), glow=(.60, .05), rough=.5)
K.paint('gold', ['#f0982a', '#ffd05a', '#fff4b0'], glow=(.55, 1.), rough=.5); K.paint('stem', ['#8ac83a', '#3f9a4a', '#1f6a5a'], rough=.5); K.paint('root', ['#8ad8a0', '#3f9a7a', '#c8f0c0'], glow=(.04, .20), rough=.5); K.paint('reed', ['#4a8a6a', '#a8d8a8', '#e8f0c8'], rough=.6)
K.paint('drop', ['#1f9a7a', '#7af0c0', '#e8fff0'], glow=(.10, .20), rough=.12); K.paint('straw', ['#d89a3a', '#f4cc6a', '#fff0b0'], lambda P, N, t, x, c, e: (c * (.8 + .3 * np.cos(P[:, 1] * 160))[:, None], 0 * t, e), rough=.8); K.paint('band', ['#c8324a', '#f0607a'], rough=.6)
# ---- body: one heavy drop of water, a hand above the grass
H = 1.25; Y0 = 1.72; hc = V(0, Y0 - .10, 1.78); K.H, K.hc, K.S, K.L = H, hc, 2., 5.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, Y0 - .02, 1.20), hc], V(0, Y0 - .02, 1.20)
ZS = [-2.05, -1.55, -1.0, -.4, .25, .85, 1.35]; YS = [Y0 - .02, Y0 - .02, Y0, Y0 + .02, Y0 + .02, Y0, Y0 - .04]; RS = [.23, .37, .62, .85, .92, .78, .58]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, Y0, -.7]); B('spine', 'hips', [0, Y0, -.1]); B('chest', 'spine', [0, Y0, .55]); B('neck', 'chest', [0, Y0 - .02, 1.15]); B('head', 'neck', M(0, .0, -.34)); B('jaw', 'head', M(0, -.22, .05)); B('tail0', 'hips', [0, Y0, -1.25]); B('tail1', 'tail0', [0, Y0 - .02, -1.75]); B('tail2', 'tail1', [0, Y0 - .02, -2.15]); K.tail = [V(0, Y0, -1.25), V(0, Y0, -2.7)]
SB = ['tail1', 'tail0', 'hips', 'spine', 'chest', 'chest', 'neck']
for i in range(6): b.cap(SB[i], [0, YS[i], ZS[i]], [0, YS[i + 1], ZS[i + 1]], RS[i], RS[i + 1], .16)
b.ell('spine', [0, Y0 - .16, .05], [.94, .80, 1.20], .25)
TP = V(0, Y0 - .03, -2.45); b.ell('tail2', TP, [.62, .105, .56], .12); b.ell('tail2', TP + V(.26, 0, -.10), [.36, .085, .40], .08)          # the round paddle
AR = [V(.62, Y0 - .42, .92), V(1.02, Y0 - .80, .84), V(1.20, Y0 - 1.12, .62)]; K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1])
b.slab('faR', AR[0], AR[1], .23, .22, unit(V(.75, .55, .15)), .48, .10); b.slab('fbR', AR[1], AR[2], .22, .17, unit(V(.85, .40, .15)), .40, .05)
# ---- head: broad soft muzzle, small wise eyes
b.ell('head', hc, [.50, .46, .52], .12); b.ell('head', M(.17, -.14, .36), [.27, .25, .28], .14); b.ell('head', M(.145, -.20, .55), [.185, .235, .165], .05); b.ell('head', M(0, .015, .54), [.17, .12, .13], .08); b.ell('jaw', M(0, -.34, .30), [.24, .12, .28], .08); b.cap('jaw', M(0, -.24, .0), [0, Y0 - .35, 1.05], .34, .55, .2)
b.cap('head', M(.20, .23, .30), M(.40, .17, .10), .085, .075, .10); b.cut('head', M(.075, .10, .630), [.034, .026, .05], .015); K.nz = .55; K.mouth(-.292, .26, .52, .0055, .17, 0., .018); K.nos = [M(.075, .10, .64)]
b.cap('head', M(.440, .172, .275), M(.462, .182, .125), .020, .018, .045); b.cap('head', M(.452, -.004, .260), M(.462, .000, .150), .013, .012, .035)          # soft folds of skin above and below, no line, no colour
K.freeze()
EYP, EYN = K.hit(M(0, .086, .200), V(1, 0, .0), 1.2); EYD = unit(EYN + V(0, -.02, .16)); EYC = EYP - EYN * .040
def eyeb(P, N, t, x, c, e):          # a small dark wise eye: warm brown ring, wide pupil, wet
    N = N * np.c_[np.where(P[:, :1] < 0, -1., 1.), np.ones((len(P), 2))]          # the other eye is a mirror picture
    f = np.clip((t - .5) * 2, 0, 1) ** 1.3; an = noise3(N * 9., 1., 3); c = ramp(['#08201c', '#08201c', '#0a241e', '#4a2a12', '#a8702a', '#e0b05a', '#7a4a1e', '#0a0c0c', '#040606', '#040606'], f); iris = smooth(.26, .34, f) * smooth(.72, .66, f); c = c * (1 - .35 * iris * smooth(.45, .62, an))[:, None]; sp = smooth(.980, .989, N @ unit(EYD + V(.05, .42, .24))); return mix(c, hexc('#f4fff4'), sp), 0 * t, c * (.18 * iris)[:, None] + sp[:, None] * .8
K.paint('eyeb', ['#ffffff'], eyeb, rough=.12); K.orb(EYC, (.082, .062, .078), 'eyeb', 'head', EYD, 25, 36, mirror=True)
WZ, WY, WA, WB = -.18, Y0 - .06, 1.22, .62; b.cut('spine', [.74, WY, WZ], [.69, WB, WA], .05)          # a deep basin of clear water in each flank, a wall of dark water between them
top = lambda x, z: K.hit(V(x * .3, Y0, z), V(x * .9, 1, 0), 1.6)
# ---- lily pads: real discs with a notch, a turned-up rim and a red underside
def pad(o, n, R, spin, bone, mirror=False, rim=.10, dish=.05, notch=.34):
    n = unit(V(*n)); u = unit(np.cross(n, V(np.sin(spin), 0, np.cos(spin)))); w = np.cross(n, u); m, k = 9, 36; T = np.array([.03, .16, .34, .52, .70, .84, .93, .98, 1.]); A = np.linspace(notch, 2 * PI - notch, k); G = []
    for t in T:
        for a in A: wob = 1 + .025 * np.sin(a * 7 + spin); G.append(V(*o) + (u * np.cos(a) + w * np.sin(a)) * R * t * wob + n * R * (dish * t * t + rim * smooth(.80, 1., t) + .022 * np.sin(a * 5 + spin) * t * t))
    G = np.array(G); F = np.array([q for i in range(m - 1) for j in range(k - 1) for q in ([i * k + j, (i + 1) * k + j, i * k + j + 1], [i * k + j + 1, (i + 1) * k + j, (i + 1) * k + j + 1])]); q = np.cross(G[F[:, 1]] - G[F[:, 0]], G[F[:, 2]] - G[F[:, 0]]).sum(0); F = F if q @ n > 0 else F[:, ::-1]; x_ = np.tile(np.abs((A / (2 * PI) * 11) % 1 - .5) * 2, m)
    K.mesh(G, F, np.repeat(T, k), x_ * np.repeat(smooth(0, .3, T), k), 'pad', bone, mirror); K.mesh(G - n * R * .022, F[:, ::-1], np.repeat(T, k), x_ * 0, 'padu', bone, mirror)
bz = lambda z: 'neck' if z > 1.1 else 'chest' if z > .3 else 'spine' if z > -.4 else 'hips' if z > -1.2 else 'tail0' if z > -1.7 else 'tail1'
PADS = [(0, .98, .40, .3), (0, .22, .52, 2.2), (0, -.62, .50, 4.), (0, -1.30, .30, 1.), (.52, .66, .42, 1.2), (.60, -.14, .46, 3.4), (.46, -.92, .36, 5.), (.92, .30, .30, .4), (.88, -.52, .26, 2.6), (.30, 1.28, .22, 5.2)]
for i, (x, z, R, sp) in enumerate(PADS): p, n = top(x, z); p[0] *= x > 0; n = unit(n * V(x > 0, 1, 1) + V(0, .55, 0)); pad(p + n * (.035 + .018 * (i % 3)), n, R, sp, bz(z), x > 0)
# ---- three great lilies: open, half open, and one that closes round a hat
def lily(o, n, R, pal, bone, open_, layers=4, mirror=False, seed=0):
    n = unit(V(*n)); u = unit(np.cross(n, V(.2, .1, 1))); w = np.cross(n, u)
    for l in range(layers):
        q = l / max(1, layers - 1); lean = lerp(open_[0], open_[1], q); L = R * lerp(1., .62, q); k = 9 if l < 2 else 7; K.blades([(V(*o) + (u * np.cos(a) + w * np.sin(a)) * R * .10 * (1 - .5 * q) + n * R * (.02 + .05 * l), (u * np.cos(a) + w * np.sin(a)) * np.cos(lean) + n * np.sin(lean), n * np.cos(lean) - (u * np.cos(a) + w * np.sin(a)) * np.sin(lean), L * (1 + .05 * np.sin(a * 5 + l)), L * .235, .24) for a in np.arange(k) / k * 2 * PI + l * .37 + seed], pal, bone, 'petal', 9, 5, fold=.10, cup=.30, thick=.05, mirror=mirror)
def heart(o, n, R, bone):
    n = unit(V(*n)); u = unit(np.cross(n, V(.2, .1, 1))); w = np.cross(n, u); K.orb(V(*o) + n * R * .16, (R * .13, R * .10, R * .13), 'gold', bone, n, 7, 12)
    K.blades([(V(*o) + n * R * .12 + (u * np.cos(a) + w * np.sin(a)) * R * .10, n + (u * np.cos(a) + w * np.sin(a)) * .65, -(u * np.cos(a) + w * np.sin(a)), R * .30, R * .028, .5) for a in np.arange(16) / 16 * 2 * PI], 'gold', bone, 'lance', 6, 3)
LB_ = []
for i, (z, R, pal, op, hat) in enumerate(((.62, .74, 'lily', (.30, 1.05), False), (-.36, .60, 'lilyw', (.75, 1.10), True), (-1.12, .40, 'lily', (.60, 1.25), False))):
    p, n = top(0, z); p[0] = 0; n = unit(V(0, n[1], n[2]) + V(0, .6, 0)); o = p + n * .10; bn = B(f'lily{i}', bz(z), p); lily(o, n, R, pal, bn, op, 4 if not hat else 2, seed=i)
    if not hat: heart(o, n, R, bn)
    else:          # the lost hat: brim, crown and a red band
        ho = o + n * R * .50; K.orb(ho, (R * .46, R * .035, R * .46), 'straw', bn, n + V(.25, 0, .15), 7, 24); a_ = unit(n + V(.25, 0, .15)); K.orb(ho + a_ * R * .10, (R * .23, R * .19, R * .23), 'straw', bn, a_, 9, 20); K.orb(ho + a_ * R * .065, (R * .245, R * .055, R * .245), 'band', bn, a_, 6, 20); heart(o, n, R * .8, bn)
for x, z, L in ((.70, .98, .36), (.98, -.05, .30), (.66, -1.02, .30)):          # buds on bent stalks
    p, n = top(x, z); t_ = p + n * L + V(.10, .10, -.05); C = K.tube([p - n * .03, p + n * L * .6, t_], [.022, .018, .015], 'stem', bz(z), 9, 7, True); K.blades([(C[-1], n + V(np.cos(a), .1, np.sin(a)) * .18, V(np.cos(a), 0, np.sin(a)), .20, .050, -.25) for a in np.arange(5) * 1.257], 'lily', bz(z), 'petal', 8, 5, fold=.1, cup=.3, mirror=True)
# ---- inside: roots that hang down through the water, fish of light and petals among them, light that falls from the lilies
import types, struct, kit, earth_a_kit as EK
K.GL = []; K.glass_rough = .45; K.glass = types.MethodType(EK.Rock.glass, K); K._glass = types.MethodType(EK.Rock._glass, K)
g9 = np.random.default_rng(9)
for i in range(22):
    z = lerp(WZ - WA * .92, WZ + WA * .92, (i + .5) / 22) + g9.normal(0, .03); x = g9.uniform(.14, .56) * (1 if i % 2 else -1); yt = WY + WB * np.sqrt(max(.05, 1 - ((z - WZ) / WA) ** 2)) + .10; n_ = g9.uniform(.45, 1.); y1 = lerp(yt, WY - WB, n_); sw = g9.uniform(-.10, .10); r_ = g9.uniform(.014, .028); bn = bz(z)
    P_ = [V(x, yt, z), V(x + sw * .5, lerp(yt, y1, .35), z + sw), V(x - sw * .4, lerp(yt, y1, .7), z - sw * .6), V(x + sw, y1, z + sw)]; C = K.tube(P_, [r_, r_ * .8, r_ * .5, .002], 'root', bn, 16, 6)
    for k in (5, 8, 11): a = g9.uniform(0, 6.28); d = V(np.cos(a), -.9, np.sin(a)); K.tube([C[k], C[k] + d * .07, C[k] + d * .12 + V(0, -.07, 0)], [r_ * .45, r_ * .3, .001], 'root', bn, 5, 4)
    if i % 3 == 1: K.blades([(C[q], V(np.cos(q * 2.), .35, np.sin(q * 2.)), V(0, 1, 0), .16, .035, .2) for q in (4, 7, 10, 13)], 'pad', bn, 'petal', 6, 3, fold=.2, thick=.05)
def petalfish(o, d, L, bone, seed, pal):
    """No fish of our world: a small lantern of light that swims, in a dress of petals: long veils for a tail, a petal on the back, two for wings."""
    d = unit(V(*d)); u = V(0, 1, 0); s_ = unit(np.cross(u, d)); C = [V(*o) + d * L * (.30 - .52 * t) + (s_ * .07 + u * .05) * L * np.sin(t * 4.5 + seed) for t in np.linspace(0, 1, 8)]; K.tube(C, [L * q for q in (.012, .062, .092, .098, .082, .058, .036, .020)], 'lamp', bone, 14, 9, flat=1.25, up=s_); e = C[-1]
    K.blades([(e + d * L * .05, -d + u * q + s_ * w * .4, s_ + u * w * .3, L * l_, L * l_ * .17, b_) for q, w, l_, b_ in ((.70, .2, .50, -.30), (.24, -.3, .66, .22), (-.24, .3, .62, -.22), (-.72, -.2, .44, .30))] + [(C[3] + u * L * .07, -d + u * .75, s_, L * .36, L * .085, -.35), (C[4] - u * L * .06, -d - u * .8, s_, L * .24, L * .055, .35)] + [(C[2] + s_ * q * L * .06, -d * .8 + s_ * q * .9 - u * .25, u, L * .34, L * .080, .30) for q in (-1, 1)], pal, bone, 'petal', 8, 5, fold=.12, cup=.2, wave=.10, thick=.03)
    for q in (-1, 1): K.orb(C[1] + s_ * q * L * .058 + u * L * .012, L * .017, 'bead', bone, s_ * q, 5, 7)
K.paint('lamp', ['#fffbe0', '#ffe89a', '#ffc46a', '#ff9ab0'], glow=(1., .75), rough=.4); K.paint('bead', ['#1a1420'], rough=.1)
K.paint('pfa', ['#ffe08a', '#ff9ab8', '#f06ac0', '#c89aff'], veined('#fff6e0', 8, .07, amt=.6), glow=(.75, .35), rough=.4); K.paint('pfb', ['#fff2a8', '#a8f4d0', '#5ad0e8', '#9ab0ff'], veined('#ffffff', 8, .07, amt=.6), glow=(.75, .35), rough=.4)
for sd in (1, -1):          # near ones large and clear, far ones small, plants before and behind them
    for x_, y_, z_, d_, L_, bn_, q_, pl_ in ((.60, .10, -.40, (.10, .16, 1), .58, 'hips', 0., 'pfa'), (.56, -.16, .42, (-.05, .10, 1), .46, 'spine', 2., 'pfb'), (.36, .26, .22, (.05, -.12, 1), .32, 'spine', 4., 'pfa'), (.30, -.04, -.78, (.1, .2, 1), .30, 'hips', 1., 'pfb'), (.40, -.32, -.10, (0, .3, -1), .27, 'spine', 5., 'pfa')): petalfish((x_ * sd, WY + y_, WZ + z_), V(*d_) * V(sd, 1, 1), L_, bn_, q_ + sd, pl_)
    for z_, y0, y1, q_ in ((-.72, -.56, .02, .3), (-.60, -.58, -.20, 1.), (.10, -.60, -.12, 2.), (.70, -.52, .06, 3.), (.60, -.54, -.22, 4.)):          # waterweed close behind the pane, it grows from the ground of the pond
        r0 = np.sqrt(max(0., 1 - (y0 / WB) ** 2 * .8)); x_ = lerp(.56, .70, .5 + .5 * np.sin(q_ * 9)); C = K.tube([V(x_ * sd, WY + y0, WZ + z_), V((x_ + .03) * sd, WY + lerp(y0, y1, .5), WZ + z_ + .05), V(x_ * sd, WY + y1, WZ + z_ - .03)], [.012, .009, .002], 'root', bz(WZ + z_), 9, 5); K.leaflets([(C[k], V(.3 * sd * (-1) ** k, .8, (-1) ** k), V(sd, .2, 0), .13, .022, .3) for k in range(1, 8)], 'stem', bz(WZ + z_))
def shaft(P, N, x): t = np.clip((WY + WB + .1 - P[:, 1]) / 1.15, 0, 1); a = (1 - t) ** 1.2 * smooth(1., .1, np.abs(x)) * .46; return np.tile(hexc('#f4ffc0'), (len(P), 1)), 0 * t, a, np.tile(hexc('#f4f6a0'), (len(P), 1)) * (.95 * (1 - .6 * t))[:, None]
for z, x, w0, w1 in [(z_, x_ * q_, a_, b_) for q_ in (1, -1) for z_, x_, a_, b_ in ((WZ + .55, .24, .05, .20), (WZ + .05, .20, .07, .26), (WZ - .50, .26, .05, .18))]: u = np.linspace(-1, 1, 7); t = np.linspace(0, 1, 9); v = np.array([V(x, lerp(WY + WB * .97, WY - WB * .75, q), z - .22 * q + a * lerp(w0, w1, q)) for q in t for a in u]); f = np.array([q for r0 in range(8) for c0_ in range(6) for q in ([r0 * 7 + c0_, r0 * 7 + c0_ + 1, r0 * 7 + 7 + c0_], [r0 * 7 + c0_ + 1, r0 * 7 + 8 + c0_, r0 * 7 + 7 + c0_])]); xs = np.tile(u, 9); K.glass(v, f, xs, shaft, 'spine', hard=False); K.glass(v, f[:, ::-1], xs, shaft, 'spine', hard=False)
def pane(P, N, x):
    w = P + .10 * np.stack([noise3(P + k, 2.4, 2) for k in (0, 7, 13)], 1); g = cracks(w * V(1, 1.3, 1), .27, 3, .45)[2]; y = np.clip((P[:, 1] - WY + WB) / (2 * WB), 0, 1); li = smooth(.060, .012, g) * smooth(.45, 1., y); ed = smooth(.38, .92, x + .22 * (noise3(P, 2.6, 3) - .5)); c = ramp(['#0f6a5a', '#2fa880', '#a8f0c0'], y); c = mix(c, hexc('#f4ffd8'), np.maximum(li, 0)); _, sk, _g = deep(P, N, P, P); c = mix(c, sk, np.clip(ed * 1.6, 0, 1))          # at the rim the water has the colour of the skin: no edge
    return c, .002 * li, np.clip(.10 + .10 * (1 - y) + .40 * li + .95 * ed ** 1.3, 0, 1.) * smooth(1.28, .98, x + .30 * (noise3(P, 2.1, 2) - .5)) * smooth(1.30, 1.18, x), c * (.12 + .30 * li)[:, None] + hexc('#e8f8a0') * (.55 * np.exp(-((x + .22 * (noise3(P, 2.6, 3) - .5) - .90) / .10) ** 2) * (.45 + .55 * y))[:, None]          # the edge glows softly, as shallow water does
nr, na = 17, 56; PN = []; QN = np.linspace(0, 1.30, nr)
for q in QN:
    for a in np.linspace(0, 2 * PI, na + 1)[:-1]: qy = min(q, 1 + (q - 1) * .3); y, z = WY + WB * qy * np.sin(a), WZ + WA * q * np.cos(a); p, n = K.hit(V(0, y, z), X_, 1.6); PN.append(p + n * .007)
F_ = np.array([q for i in range(nr - 1) for j in range(na) for q in ([i * na + j, i * na + (j + 1) % na, (i + 1) * na + j], [i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j])]); PN = np.array(PN); q = np.cross(PN[F_[:, 1]] - PN[F_[:, 0]], PN[F_[:, 2]] - PN[F_[:, 0]]).sum(0); F_ = F_ if q[0] > 0 else F_[:, ::-1]
K.glass(PN, F_, np.repeat(QN, na), pane, 'spine', mirror=True, hard=False)
# ---- and roots that hang out below
for i, (z, dr) in enumerate(((.92, .50), (.50, .80), (.10, .95), (-.28, .75), (-.66, .90), (-1.02, .60))):
    for a in (2.55, 2.95): p, n = K.hit(V(0, Y0, z + .1 * (a > 2.7)), V(np.sin(a), np.cos(a), 0), 1.6); L = dr * (1 if a < 2.7 else .7); K.tube([p - n * .03, p + V(.02, -L * .35, -.10), p + V(-.02, -L * .7, -.26), p + V(.03, -L, -.46)], [.020, .014, .008, .002], 'root', bz(z), 14, 5, True)
for x, y, z, r_ in ((.35, .60, .75, .050), (.10, .46, -.30, .040), (.55, .72, -.85, .045), (.66, .40, -.10, .036), (.22, .30, .30, .028)): K.orb(V(x, y, z), (r_, r_ * 1.45, r_), 'drop', bz(z), (0, 1, 0), 9, 12, True, prof=[.55, .95, 1., .62, .16])
# ---- whiskers of reed
K.paint('whisk', ['#5fa67a', '#c4e6b0', '#f4ffe6', '#ffffff'], rough=.5)
g8 = np.random.default_rng(8)
for r_ in range(3):          # three rows on each pad, from dot to dot: fine, pale at the tip, outwards and back, bent softly down
    for k in range(5):
        u = lerp(-.62, 1.05, (k + .25 * (r_ % 2)) / 4.2); v = (.50, .06, -.36)[r_] + g8.normal(0, .03); p, n = K.hit(M(.145, -.17, .48), V(u, v * .8, 1.05), .6); L = lerp(.13, .20, k / 4) * g8.uniform(.92, 1.08); d = unit(n * .9 + V(.35 + .25 * k / 4, .06, -.30 - .35 * k / 4))
        K.tube([p - n * .02, p + d * L * .33, p + d * L * .68 + V(0, -.022, -.008), p + d * L + V(0, -.066, -.020)], [.0056, .0050, .0036, .0010], 'whisk', 'head', 6, 3, True)
# ---- skin: water. Light net near the top, deep below; the flank is a window into the pond
def deep(A, N, q, P):
    """Water: light at the top, deep green below."""
    y = (A[:, 1] - (Y0 - .92)) / 1.80; n = noise3(P, 1.5, 3) - .5; c = ramp(['#0b4a48', '#0c5c50', '#1a8064', '#4fb884', '#a8e8a8', '#e8f8b8'], np.clip(y + .16 * n, 0, 1)); g = np.full(len(P), .05)
    return np.ones(len(P)), c, g
def net(A, N, q, P): w = V(1, 1.3, 1) * (P + .10 * np.stack([noise3(P + k, 2.4, 2) for k in (0, 7, 13)], 1)); g = cracks(w, .27, 3, .45)[2]; return smooth(.070, .012, g) * smooth(Y0 - .1, Y0 + .6, A[:, 1]) * .60, '#eaffc8', .30
def pads(A, N, q, P): D = (A - M(.145, -.20, .55)) / V(.20, .25, .20); m = smooth(1.15, .8, np.linalg.norm(D, axis=1)); f = smooth(.030, .018, np.linalg.norm((P / .055) - np.round(P / .055), axis=1) * .055); return m * f * .55, '#1f6a58', 0.
def pale(A, N, q, P): D = (A - M(.12, -.17, .46)) / V(.34, .26, .30); return smooth(1.2, .6, np.linalg.norm(D, axis=1)) * .7, '#c8f0c0', .05
def edge(A, N, q, P): return smooth(.40, .70, np.abs(np.hypot(A[:, 0], A[:, 2] + 2.45) / .60)) * smooth(-2.15, -2.3, A[:, 2]) * .7, '#a8f0c0', .12
def cave(A, N, q, P):
    """Back wall of the basin: deep water, light falling through it, the shadows of far stems, a little sand below."""
    d = np.sqrt(((A[:, 0] - .74) / .69) ** 2 + ((A[:, 1] - WY) / WB) ** 2 + ((A[:, 2] - WZ) / WA) ** 2); y = np.clip((A[:, 1] - WY + WB) / (2 * WB), 0, 1); z = A[:, 2] + .25 * (1 - y); c = ramp(['#0a3a3e', '#0e5a58', '#2a9a80', '#b8f0b0'], y ** 1.3); sh = smooth(.52, .70, noise3(np.c_[z * 4.2, 0 * z, 0 * z], 1.4, 2)) * y; c = mix(c, hexc('#d8ffc0'), .50 * sh); st_ = smooth(.62, .68, noise3(np.c_[A[:, 2] * 11 + np.sin(A[:, 1] * 5) * .5, 0 * z + 4, 0 * z], 1.2, 2)); c = mix(c, hexc('#0a3034'), .45 * st_); c = mix(c, hexc('#c8b480'), .7 * smooth(.16, .05, y + .06 * noise3(P, 5., 2)))
    a_ = np.arctan2(A[:, 2] - WZ - .15, WY + WB * 1.9 - A[:, 1]); ray = smooth(.50, .68, noise3(np.c_[a_ * 7., 0 * z + 9, 0 * z], 1.4, 2)) * smooth(.05, .75, y); c = mix(c, hexc('#f6ffc0'), .75 * ray); return smooth(.09, .03, np.abs(d - 1)) * smooth(.98, .80, A[:, 0]), c, (.16 + .50 * y ** 1.4 + .15 * sh + .55 * ray)          # the sun stands over the pond: rays fan down through it
K.coat('#2f9a70', '#1f7a60', '#0f5a4e', 'hide', .10, marks=[deep, net, pale, pads, edge, cave], nose='#0a3a36', mouthc='#2a7a62', tone=.10, gap=.10); K.shade = (.45, .72, .66)
K.pose = dict(spine=[-.03, .03, 0], chest=[-.03, .05, 0], neck=[.04, .10, 0], head=[.06, .14, .05], tail0=[.05, -.05, 0], tail1=[.10, -.08, 0], tail2=[.20, -.08, .10], faR=[.10, 0, -.05], faL=[-.15, 0, .05], root=[-.03, -.56, .03])
from wonder import wonder
wonder(K, flow=['root', ('lily', .5), ('lilyw', .5)], trace='ripples', power=(0, Y0, .30), reach=1.2, colors=['#0a3f3a', '#2f9a6a', '#fff0a8'])
from scipy.spatial import cKDTree
def fit(G0, B0):          # the water skin of the window bends with the body under it (it hung on one bone, so its front edge stood off the turning chest)
    k = np.abs(G0['v'][:, 0]) > .42; d, j = cKDTree(B0['v']).query(G0['v'][k], 16); w = 1 / (d + .02) ** 2; W = np.einsum('ij,ijk->ik', w / w.sum(1, keepdims=True), B0['w'][j]); np.put_along_axis(W, np.argsort(-W, axis=1)[:, 4:], 0., 1); G0['w'][k] = W / W.sum(1, keepdims=True); print('window fitted', k.sum()); return G0
W0 = kit.write_glb
def write(path, bones, parts, **q):
    W0(path, bones, parts + [fit(K._glass(bones), next(p for p in parts if p['name'] == 'skin'))], **q); d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit.write_glb = write
K.save(res=.024, tris=40000)
J = json.load(open(sys.argv[1] + '.json')); J['whole'] = True; json.dump(J, open(sys.argv[1] + '.json', 'w'))
