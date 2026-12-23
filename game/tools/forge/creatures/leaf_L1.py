"""LEAF L1. THRESHOLM, the door in the wood.

One idea: an oak as big as a town goes for a walk, with a lit village in its crown and an open doorway grown right through its trunk.
Power: the evening light in the doorway, it swings wide and the light of every home there ever was comes out, Everybody Home
Real thing, still readable: an old hollow oak. It is a creature by its walk on six root legs and by two deep knots in the bark that look at you.
What cannot be: behind the door lies evening, at any hour of the day; people live up there and have grown used to the walking.
For the effects builder: whoever stands before the door sees their own home in it; evening light falls out over the ground.
Motif: the arch. Big: the crown. Medium: gate, root legs, boughs. Small: windows in the wood, shelf mushrooms as stairs.
Colour: bark plum, lime gold crown with blossom, hearth orange. The light: door and windows.
Differs from the others of the class: leaf_01 is a deer with a tree; this is a tree with a town, taller than all of them, upright, on roots."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#ffb04a'
K = Leafy('leaf_L1'); K.joint = 0.24; b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(21)
for n_, d_, l_ in (('c0', '#55701a', ['#7a9a2a', '#b8c83a', '#f0ea7a']), ('c1', '#8a7a1e', ['#b8a02e', '#e8d04a', '#fff2a0']), ('c2', '#9a4a62', ['#d8648a', '#f8b0c0', '#fff0ec'])): K.paint(n_, [d_, d_, l_[0]], lambda P, N, t, x, c, e: (c * (lambda a_, b_, q_: a_ + (b_ - a_) * q_)(.30, 1., smooth(-.55, .35, N[:, 1]))[:, None] * (.70 + .60 * noise3(P, 3.2, 2))[:, None], 0 * t, e), rough=.9); K.paint(n_ + 'l', l_, rough=.65)
K.paint('lit', ['#ff9a2a', '#ffd070', '#fff0b0'], glow=.95, rough=.5); K.paint('hood', ['#2e1630', '#5a3044'], rough=.9); K.paint('shelf', ['#8a4a2a', '#e0a04a', '#fff0c8'], rough=.7); K.paint('claw', ['#2a1428', '#4a2a3a'], rough=.6)
def gaze(P, N, t, x, c, e):          # an eye as old as the tree: its iris is the wood's own growth rings, a dark heart, and one point of light deep inside
    r = 1 - np.clip((t - .5) * 2, 0, 1); an = noise3(N * 2.6, 1., 3) - .5; q = r + .030 * an; ring = smooth(.45, .90, .5 + .5 * np.sin(q * 165 + 4 * an)); fine = noise3(N * 26., 1., 2)
    I = ramp(['#ffd070', '#ffbe4c', '#ffa02e', '#e86c18', '#98380e', '#3a120c', '#10060a', '#0c050c'], np.clip((q - .05) / .36, 0, 1)); I = mix(I, I * V(.62, .34, .22), .66 * ring * smooth(.36, .26, q)) * (.90 + .20 * fine)[:, None]
    h = smooth(.105, .050, q); I = mix(I, hexc('#34100a'), h); A = np.c_[np.abs(N[:, 0]), N[:, 1:]]; s_ = smooth(.0125, .0045, r); I = mix(I, hexc('#fff3cc'), s_)
    gl = smooth(.36, .14, q) * (1 - h) * (1 - .55 * ring); return I, 0 * t, I * (.80 * gl)[:, None] + hexc('#fff0c0') * (s_ * .95)[:, None]
K.paint('knot', ['#ffffff'], gaze, rough=.55)
DW, DY0, DY1 = 1.55, .9, 6.7
def homeart(P, N, t, x, c, e):
    """Another place, always at evening: a low sun, hills, a path to one small house with a lit window."""
    u, v = P[:, 0] / DW, (P[:, 1] - DY0) / (DY1 - DY0); c = ramp(['#ffc060', '#ffe08a', '#ffb066', '#f07a7a', '#9a4a98'], np.clip(v * 1.1 - .12 + .06 * (noise3(P * V(.4, 2., 1), 1., 3) - .5), 0, 1)); s_ = np.hypot(u - .30, (v - .50) * 2.0); c = mix(c, hexc('#fff0a8'), .7 * smooth(.95, .2, s_)); c = mix(c, hexc('#fffbe0'), smooth(.27, .20, s_))
    for k, (h, a, col) in enumerate(((.40, .05, '#d87a7a'), (.30, .06, '#8a4a7a'), (.18, .05, '#4a2a5a'))): c = mix(c, hexc(col), smooth(.008, -.008, v - h - a * np.sin(u * (3 + k) + k * 2)))
    c = mix(c, hexc('#ffd890'), smooth(.02, -.02, np.abs(u + .25 - .5 * v * np.sin(v * 9)) - .24 * (1 - v * 2.4)) * (v < .33)); hs = (np.abs(u + .34) < .17) & (v > .26) & (v < .36); rf = (v >= .36) & (np.abs(u + .34) < .22 * (1 - (v - .36) / .08)); c = np.where((hs | rf)[:, None], hexc('#2a1838'), c); w_ = (np.abs(u + .34) < .055) & (np.abs(v - .31) < .022); c = np.where(w_[:, None], hexc('#fff0a0'), c); return c, 0 * t, c * (.62 + .5 * w_)[:, None]
K.paint('home', ['#ffffff'], homeart, rough=.9); K.paint('rib', ['#4a2638', '#2a1424', '#4a2638'], lambda P, N, t, x, c, e: (mix(c, hexc('#ff9a4a'), .75 * np.clip(-N[:, 2] * np.sign(P[:, 2]), 0, 1) ** .7), 0 * t, .5 * np.clip(-N[:, 2] * np.sign(P[:, 2]), 0, 1)[:, None] * hexc('#ff8a3a')), rough=.9)
# ---- the trunk is the body: broad, hollow, wrung like an old rope
H = 4.; hc = V(0, 9.0, .6); K.H, K.hc, K.S, K.L = H, hc, 6., 5.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, 7.6, .2), hc], V(0, 7.6, .2); K.tail = [V(0, 4, -3), V(0, 4, -4)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 2.6, 0]); B('spine', 'hips', [0, 4.6, 0]); B('chest', 'spine', [0, 6.8, 0]); B('neck', 'chest', [0, 7.6, 0]); B('head', 'neck', [0, 8.2, 0]); B('jaw', 'head', [0, 7.9, .6]); B('crown', 'head', [0, 11.2, -.1])
b.cap('hips', [1.9, 2.0, 0], [1.75, 4.6, 0], 2.05, 1.60, .8); b.cap('spine', [1.75, 4.6, 0], [.85, 7.4, 0], 1.60, 2.10, .8); b.cap('chest', [0, 7.6, 0], [0, 9.6, -.1], 2.85, 2.45, .8); b.cap('head', [0, 9.4, -.1], [0, 11.6, -.2], 2.50, 2.15, .8)
for i, (a0, tw, r0) in enumerate(((.35, .55, .60), (1.05, .45, .72), (1.75, .60, .58), (2.45, .45, .70), (2.95, .25, .55))):          # strands of wood, wrung round the trunk
    Q = [V(np.sin(a0 + tw * q) * R, y, np.cos(a0 + tw * q) * R * .92 - .05) for q, y, R in ((0, 1.2, 4.0), (.25, 3.4, 3.30), (.5, 5.6, 2.90), (.75, 8.0, 2.62), (1, 10.9, 2.25))]
    for k in range(4): Q[k][0] = max(Q[k][0], .1); b.cap(('hips', 'spine', 'chest', 'head')[k], Q[k], Q[k + 1], r0 * (1 - .1 * k), r0 * (.9 - .1 * k), .35)
# six root legs: they rise out of the trunk, bend over a high knee and grip the ground
RT = (('f', .50, 6.0), ('l1', 1.55, 6.2), ('b', 2.50, 5.3))
for nm, a, far in RT:
    d = V(np.sin(a), 0, np.cos(a)); P_ = [d * dict(b=1.9, l1=2.2).get(nm, 2.5) + V(0, dict(b=3.7, l1=3.3).get(nm, 2.6), 0), d * far * (.72 if nm == 'b' else .66) + V(0, 3.1 if nm == 'b' else 2.75, 0)          , d * far * .97 + V(0, .75, 0)]; K.column(nm, 'hips', P_, [1.55, .95, .62], swell=1.05); e_ = P_[2]; bn = nm + 'bR'
    for k in range(4): a2 = a + (-1.05 + .70 * k); g = V(np.sin(a2), 0, np.cos(a2)); sd = V(g[2], 0, -g[0]) * .55 * np.sin(k * 2.3 + a); b.cap(bn, e_ + V(0, -.05, 0), e_ + g * 1.15 + V(0, -.42, 0), .50, .33, .25); b.cap(bn, e_ + g * 1.15 + V(0, -.42, 0), e_ + g * 2.35 + V(0, -.66, 0) + sd, .33, .07, .15)
for y in (1.6, 2.8, 4.0, 4.9): b.cut('spine', [0, y, 0], [DW, 1.75, 12.], .14)          # the gate goes straight through
for z in (1, -1):
    for i in range(10): a0, a1 = [PI / 2 * q / 10 for q in (i, i + 1)]; p0, p1 = [V((DW + .16) * np.cos(a), 4.9 + 1.95 * np.sin(a), z * (2.30 + .10 * np.sin(a))) for a in (a0, a1)]; b.cap('spine', p0, p1, .30 + .10 * np.sin(i * 1.9), .30 + .10 * np.sin((i + 1) * 1.9), .22)
    b.cap('hips', [DW + .42, .7, z * 2.5], [DW + .16, 4.9, z * 2.30], .52, .30, .25)
# boughs
BG = [(V(1.3, 10.6, .4), V(4.6, 12.8, 1.4), V(6.7, 14.3, 1.6)), (V(1.0, 11.0, -.8), V(3.6, 13.0, -3.0), V(4.8, 14.8, -4.6)), (V(.5, 11.4, .5), V(1.8, 13.8, 1.8), V(2.4, 16.4, 2.2)), (V(.2, 11.5, -.3), V(.7, 14.2, -.8), V(.9, 17.4, -1.0))]
for q in BG: b.cap('crown', q[0], q[1], 1.05, .66, .5); b.cap('crown', q[1], q[2], .66, .34, .25)
# the face: two knots, grown deep into the bark, under one heavy fold of wood
EC = V(1.28, 9.05, 2.02); ED = unit(V(.16, -.05, 1)); b.ell('head', EC - ED * .20, [.98, .92, .50], .35, np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1)); b.cut('head', EC + ED * .10, [.66, .60, .74], .16); BRW = [V(.10, 9.36, 2.86), V(.62, 9.76, 2.80), V(1.30, 10.20, 2.48), V(1.95, 10.12, 2.06), V(2.44, 9.66, 1.64)]; [b.cap('head', p_, q_, .33 - .03 * i, .30 - .03 * i, .20) for i, (p_, q_) in enumerate(zip(BRW[:-1], BRW[1:]))]; b.cap('head', [0, 9.4, 2.50], [0, 7.9, 2.62], .36, .52, .35)
K.nz = .60; K.nos = []; K.freeze()
K.orb(EC - ED * .42, (.66, .40, .62), 'knot', 'head', ED, 21, 26, mirror=True)
# another place stands in the gate, seen from both sides
n, m = 16, 9; G = []
for v in np.linspace(0, 1, n): y = lerp(DY0 - .6, DY1, v); w = DW * 1.10 * (1 if y < 4.9 else np.sqrt(max(.0, 1 - ((y - 4.9) / 1.85) ** 2))); G += [[u * w, y, .0] for u in np.linspace(-1, 1, m)]
G = np.array(G); F = np.array([q for i in range(n - 1) for j in range(m - 1) for q in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [(i + 1) * m + j, i * m + j + 1, (i + 1) * m + j + 1])]); T_, X2 = np.repeat(np.linspace(0, 1, n), m), np.tile(np.abs(np.linspace(-1, 1, m)), n)
for sg in (1, -1): K.mesh(G + V(0, 0, .12 * sg), F[:, ::sg], T_, X2, 'home', 'spine', False)
for sg in (1, -1):          # ribs of root stand one behind the other in the passage, each a little narrower: depth
    for z, k, r_ in ((1.75, 1.0, .20), (1.15, .93, .17), (.60, .85, .14)):
        w = DW * k; P_ = [V(-w, .3, z * sg), V(-w * 1.02, 2.4, z * sg), V(-w * .98, 4.7, z * sg)] + [V(w * np.cos(a), 4.9 + 1.72 * k * np.sin(a), z * sg) for a in np.linspace(PI - .45, .45, 5)] + [V(w * .98, 4.7, z * sg), V(w * 1.02, 2.4, z * sg), V(w, .3, z * sg)]; K.tube(P_, [r_ * 1.5, r_, r_ * .8, r_ * .9, r_ * .8, r_, r_ * 1.5], 'rib', 'spine', 34, 8, False, .12)
# ---- the crown: broad and low, many cushions of small leaves
CL = [(0, 18.6, -.6, 3.3, 'c0'), (3.6, 17.6, 1.5, 2.9, 'c1'), (-3.5, 17.9, 1.2, 3.0, 'c0'), (6.9, 15.6, 1.4, 2.8, 'c0'), (-6.9, 15.9, 1.2, 2.8, 'c1'), (9.0, 13.9, .3, 1.9, 'c2'), (-9.1, 14.2, .2, 2.0, 'c0'), (.6, 16.6, 3.6, 2.5, 'c1'), (4.8, 16.4, -4.0, 2.9, 'c1'), (-4.8, 16.6, -4.0, 2.9, 'c0'), (0, 17.0, -5.0, 2.7, 'c0'), (-3.2, 15.2, 3.9, 1.9, 'c0'), (4.0, 14.9, 4.0, 1.8, 'c0')]
for i, (x, y, z, r, p) in enumerate(CL):
    bn = B(f'cr{i}', 'crown', V(x * .5, 13.6, z * .5)); K.tube([V(x * .30, 12.4, z * .30), V(x * .62, lerp(12.4, y, .5) - .3, z * .62), V(x, y - r * .2, z)], [.40, .30, .18], 'hood', bn, 10, 7); o, R = V(x, y, z), V(r, r * .66, r); K.orb(o, R * .92, p, bn, (0, 1, 0), 9, 14, bump=.22, freq=7.); N_ = 172; it = []
    for k in range(N_):
        h = lerp(-.93, 1., (k + .5) / N_); a = k * 2.39996 + rr.normal(0, .15); q = np.sqrt(max(0, 1 - h * h)); nl = V(q * np.cos(a), h, q * np.sin(a)); nn = unit(nl / R); d = unit(-V(0, 1, 0) + nn * nn[1] + V(1e-3, 0, 0)); L = r * .27 * rr.uniform(.75, 1.25); it.append((o + nl * R * .95 - d * L * .45, d + nn * .5 + rr.normal(size=3) * .25, nn, L, L * .44, .2))
    K.blades(it, p + 'l', bn, 'broad', 5, 3, fold=.2, thick=.05)
# roots and a few leaves hang over the arch, front and back
g7 = np.random.default_rng(7)
for z in (1, -1):
    for i in range(5):
        a = lerp(.10, PI - .10, (i + .5) / 5) + g7.normal(0, .06); o = V((DW + .25) * np.cos(a), 4.9 + 2.25 * np.sin(a), z * 2.55); L = g7.uniform(.5, 1.5) * (.6 + .4 * abs(np.cos(a))); sx = np.sign(np.cos(a)) * .22; P_ = [o + V(sx, .5, -.05 * z), o + V(0, 0, .16 * z), o + V(-sx * .3, -L * .5, .20 * z), o + V(sx * .3, -L, .10 * z)]; C = K.tube(P_, [.13, .11, .07, .008], 'hood', 'spine', 14, 7, False, .15); K.blades([(C[q], V(g7.normal(0, .6), -.7, z), V(0, 0, z), .34, .12, -.1) for q in (7, 10, 12)], 'c0l', 'spine', 'broad', 6, 3, fold=.2, thick=.05)
# ---- lives in the wood: windows no bigger than a hand on this giant, mushrooms as stairs
def window(p, n, bone, h=.40, mirror=False):
    n = unit(n * V(1, .25, 1)); u = unit(np.cross(V(0, 1, 0), n)); v = np.cross(n, u); o = p + n * .11; w = h * .30; O = [(-w, -h * .5), (w, -h * .5), (w, h * .18)] + [(w * np.cos(a), h * .18 + w * 1.1 * np.sin(a)) for a in np.linspace(.4, PI - .4, 4)] + [(-w, h * .18)]; P_ = np.array([o] + [o + u * a + v * c for a, c in O]); k = len(O); K.mesh(P_, np.array([[0, 1 + i, 1 + (i + 1) % k] for i in range(k)]), np.r_[1., np.full(k, .35)], np.zeros(k + 1), 'lit', bone, mirror); K.tube([o + u * w * 1.35 - v * h * .05, o + u * w * .9 + v * h * .42 + n * .05, o + v * h * .62 + n * .09, o - u * w * .9 + v * h * .42 + n * .05, o - u * w * 1.35 - v * h * .05], [h * .09, h * .11, h * .09], 'hood', bone, 13, 7, mirror); K.tube([o - n * .10 - v * h * .56 - u * w * 1.55, o + n * .05 - v * h * .58, o - n * .10 - v * h * .56 + u * w * 1.55], [h * .08, h * .11, h * .08], 'hood', bone, 7, 7, mirror); WN.append(p)
WI = np.random.default_rng(4); WN = []
for a, y, h_ in ((.98, 7.35, .50), (1.22, 6.75, .36), (1.12, 8.35, .40), (-1.02, 7.0, .46), (-1.30, 7.75, .36), (.22, 11.0, .44), (-.42, 10.75, .34), (2.3, 8.2, .46), (2.75, 7.5, .36), (-2.4, 8.6, .44)): p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), 5.); window(p, n, 'chest' if y < 8 else 'head', h_)          # in twos and threes, as people live
for i in range(9): a = lerp(.72, 2.5, i / 8); y = lerp(1.9, 7.0, i / 8); p, n = K.hit(V(0, y, 0) if y > 6.8 else V(np.sin(a) * 1.9, y, np.cos(a) * .6), V(np.sin(a), 0, np.cos(a)), 5.); k_ = 1 + .25 * np.sin(i * 2.3); K.orb(p + n * .20, (.80 * k_, .17, .66 * k_), 'shelf', 'hips' if y < 3.6 else 'spine' if y < 6 else 'chest', (0, 1, 0), 5, 11)
# ---- bark that can be touched: long plates in broken rows round the face, wrinkles round the eyes, small leaves on the moss ridge
import leaf_a_kit; leaf_a_kit.LEAFS['plank'] = pch([0, .04, .20, .55, .86, .96, 1], [.45, .78, 1., .92, .98, .66, .22])
K.paint('plate', ['#6e4642', '#8a5648', '#74463e'], lambda P, N, t, x, c, e: ((lambda g: (mix(c, hexc('#321a1e'), .75 * smooth(.50, .66, g))  * (.80 + .35 * noise3(P, 9., 2))[:, None], -.05 * smooth(.50, .66, g), e))(noise3(P * V(1, .16, 1), 7.5, 3))), rough=.9)
K.paint('mossl', ['#4a6a1e', '#94ac34', '#dce070'], veined('#f4f0a8', 5, .12, amt=.35), rough=.7); g5 = np.random.default_rng(5); PL = {}
SP = []                                        # ridges of bark, packed close and uneven: never in rows
for _ in range(9000):
    a, y = g5.uniform(.02, 1.80), g5.uniform(6.9, 12.0); q = V(a * 2.6, y, 0); r_ = .78 if y < 8.0 and a < 1.3 else 1. if a < 1.15 else 1.7
    if SP and min(((q[0] - o[0]) / (.135 * r_)) ** 2 + ((q[1] - o[1]) / (.40 * r_)) ** 2 for o in SP) < 1: continue
    SP.append(q)
for q in SP:
    a, y = q[0] / 2.6, q[1]; p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), 5.); L = g5.uniform(.70, 1.50); L = min(L, max(.0, (p[1] - 6.95) * 2)) if p[0] < DW + .35 else L
    if np.linalg.norm((p - EC) * V(1, 1, .5)) < .92 or np.linalg.norm((p - V(0, L * .5, 0) - EC) * V(1, 1, .5)) < .80 or L < .34 or any(np.hypot(p[0] * k_ - w_[0], p[2] - w_[2]) < .34 and abs(p[1] - w_[1]) < L * .5 + .42 for w_ in WN for k_ in (1, -1)) or (abs(p[1] - 9.70) < .40 and p[0] < 2.5 and p[2] > 1.4) or p[0] < .04: continue
    PL.setdefault('chest' if y < 8 else 'head', []).append((p + V(0, L * .5, 0) - n * .065, V(g5.normal(0, .09), -1, 0) + n * (.13 / L), n, L, g5.uniform(.06, .125), g5.uniform(-.07, .0), g5.normal(0, .08)))
EU = unit(np.cross(V(0, 1, 0), ED)); EV = np.cross(ED, EU)
for ring, (r0_, k_, L_) in enumerate(((.74, 13, .42), (.96, 12, .52))):
    for i in range(k_):
        a = (i + .5 * ring) / k_ * 2 * PI; rd = EU * np.cos(a) + EV * np.sin(a)
        if rd[1] > .45: continue
        p, n = K.hit(EC + rd * r0_ - ED * .9, ED, 2.6)
        if p[0] < .12: continue
        PL['head'].append((p - n * .05, rd + V(0, -.35, 0) + n * .22, n, L_ * g5.uniform(.8, 1.2), .085 + .03 * ring, -.18, g5.normal(0, .1)))
for bn, q in PL.items(): K.blades(q, 'plate', bn, 'plank', 6, 3, fold=-.55, cup=.0, wave=.07, thick=.20, mirror=True)
RL = []
BRC = catmull(BRW, 17)
for t in range(17):
    for k_ in range(3): o = BRC[t] + V(0, g5.normal(0, .04), 0); d = V(g5.normal(0, .15), (1., .55, .05)[k_], (.2, .85, 1.)[k_]); p, n = K.hit(o, d, 1.5); RL.append((p - n * .04, n * .5 + V(g5.normal(0, .5), (.5, .0, -.75)[k_], .5), n, g5.uniform(.22, .50), g5.uniform(.06, .11), -.3, g5.normal(0, .15)))
K.blades(RL, 'mossl', 'head', 'broad', 7, 3, fold=.2, thick=.06, mirror=True)
# ---- skin: bark in long plates, moss on what faces up, evening light out of the gate
def barkm(A, N, q, P): an = np.arctan2(P[:, 0], P[:, 2]); w = P[:, 1] * .16; Q = np.c_[P[:, 0] + w, P[:, 1] * .20, P[:, 2] - w]; g = noise3(Q, 1.5, 4); f = smooth(.09, .015, np.abs(g - .5)); f2 = smooth(.06, .01, np.abs(noise3(Q, 3.6, 3) - .5)); c = ramp(['#46223e', '#6e3c4c', '#96604e', '#b88a66'], np.clip(g * 1.7 - .35, 0, 1)); g3 = noise3(np.c_[Q[:, 0], P[:, 1] * .10, Q[:, 2]], 7.0, 3); f3 = smooth(.05, .008, np.abs(g3 - .5)); c = c * (.72 + .56 * noise3(np.c_[Q[:, 0], P[:, 1] * .16, Q[:, 2]], 16., 3))[:, None]; return np.ones(len(P)), mix(c, hexc('#241022'), np.maximum(np.maximum(f * .9, f2 * .65), f3 * .7)), 0.
def mossm(A, N, q, P): return smooth(.30, .75, N[:, 1] + .7 * (noise3(P, .9, 3) - .5)) * .9, ramp(['#4a6a1e', '#a9b83c', '#d8d860'], noise3(P, 2.5, 2)), 0.
def hearth(A, N, q, P): d = np.maximum(np.abs(A[:, 0]) - DW, 0); y = np.maximum(A[:, 1] - DY1, 0); inn = (np.abs(A[:, 0]) < DW + .12) * (A[:, 1] < DY1); m = np.exp(-(np.hypot(d, y) / .30) ** 2) * smooth(1.0, 2.0, np.abs(A[:, 2])) * .16; dp = smooth(2.1, .5, np.abs(A[:, 2])); m = np.maximum(m, inn * dp * .92); return m, ramp(['#c85a30', '#ff9a48', '#ffd080'], dp), .42 * dp + .05
def hollow(A, N, q, P): d = np.linalg.norm((A - EC) / V(1, .95, 1), axis=1); return smooth(.95, .55, d) * .9, '#1e0c1c', 0.
K.coat('#6a3a4a', '#5a3044', '#4a2640', 'hide', .6, marks=[barkm, mossm, hearth, hollow], nose='#4a2640', mouthc='#2a1228', tone=.1, gap=.2); K.shade = (.58, .46, .62)
K.pose = dict(spine=[.02, 0, .03], chest=[.03, .04, -.03], neck=[.03, .04, 0], head=[.05, .06, .03], faR=[-.10, .10, 0], l1aL=[0, .12, 0], baR=[0, -.10, 0], root=[0, .30, 0])
from wonder import wonder
wonder(K, flow=[('c0l', .4), ('c1l', .4), ('c2l', .4)], trace='leaves', power=(0, 3.6, .5), reach=2.9, colors=['#4a2640', '#ff9a4a', '#ffe49a'])
from solid import solid; solid(K)
K.save(res=.10, tris=52000, head_tex=2.6)
