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
for n_, d_, l_ in (('c0', '#55701a', ['#7a9a2a', '#b8c83a', '#f0ea7a']), ('c1', '#8a7a1e', ['#b8a02e', '#e8d04a', '#fff2a0']), ('c2', '#9a4a62', ['#d8648a', '#f8b0c0', '#fff0ec'])): K.paint(n_, [d_, d_, l_[0]], lambda P, N, t, x, c, e: (c * (lambda a_, b_, q_: a_ + (b_ - a_) * q_)(.30, 1., smooth(-.55, .35, N[:, 1]))[:, None] * (.70 + .60 * noise3(P, 3.2, 2))[:, None], 0 * t, e), rough=.9); K.paint(n_ + 'l', l_, lambda P, N, t, x, c, e: ((lambda up, inn: (c * (.34 + .66 * up)[:, None] * (.86 + .28 * noise3(P, 1.1, 2))[:, None], 0 * t, mix(c, hexc('#ffc860'), .6) * (.42 * inn * (1.15 - up))[:, None]))(smooth(-.25, .30, N[:, 1]), smooth(.50, .0, t))), rough=.65)
K.paint('inner', ['#ffb040', '#ffd87a', '#f0e07a'], glow=(.85, .35), rough=.8); K.paint('ember', ['#c04a14', '#f08428', '#ffb050'], glow=.60, rough=.9); K.paint('lit', ['#ff9a2a', '#ffd070', '#fff0b0'], glow=.95, rough=.5); K.paint('hood', ['#2e1630', '#5a3044'], rough=.9); K.paint('shelf', ['#8a4a2a', '#e0a04a', '#fff0c8'], rough=.7); K.paint('claw', ['#2a1428', '#4a2a3a'], rough=.6)
def gaze(P, N, t, x, c, e):          # an eye as old as the tree: its iris is the wood's own growth rings, a dark heart, and one small fixed point of light high in the ring
    r = 1 - np.clip((t - .5) * 2, 0, 1); an = noise3(N * 2.6, 1., 3) - .5; q = r + .030 * an; ring = smooth(.45, .90, .5 + .5 * np.sin(q * 165 + 4 * an)); fine = noise3(N * 26., 1., 2)
    I = ramp(['#ffd070', '#ffbe4c', '#ffa02e', '#e86c18', '#98380e', '#3a120c', '#10060a', '#0c050c'], np.clip((q - .05) / .36, 0, 1)); I = mix(I, I * V(.62, .34, .22), .66 * ring * smooth(.36, .26, q)) * (.90 + .20 * fine)[:, None]
    h = smooth(.105, .050, q); I = mix(I, hexc('#34100a'), h); A = np.c_[np.abs(N[:, 0]), N[:, 1:]]; s_ = smooth(.9925, .9960, unit3(A) @ unit(ED + V(-.06, .11, 0))); I = mix(I, hexc('#fff3cc'), s_)
    gl = smooth(.36, .14, q) * (1 - h) * (1 - .55 * ring); return I, 0 * t, I * (.80 * gl)[:, None] + hexc('#fff0c0') * (s_ * .95)[:, None]
K.paint('knot', ['#ffffff'], gaze, rough=.55)
DW, DY0, DY1 = 1.55, .9, 6.7
def homeart(P, N, t, x, c, e):
    """Evening sky behind the hills; hills, path, house and sun stand before it as sheets of their own."""
    v = (P[:, 1] - DY0) / (DY1 - DY0); c = ramp(['#ffd27a', '#ffe08a', '#ffb468', '#f07a7a', '#9a4a98'], np.clip(v * 1.1 - .20 + .05 * (noise3(P * V(.4, 2., 1), 1., 3) - .5), 0, 1)); s_ = np.hypot(P[:, 0] / DW - .34, (v - .56) * 2.2); c = mix(c, hexc('#fff0a8'), .75 * smooth(1.0, .15, s_)); return c, 0 * t, c * .66
for n_, c_, g_ in (('hil3', ['#d8707a', '#f09a7e', '#ffc890'], .52), ('hil2', ['#7a3f74', '#a8587c', '#e8887e'], .40), ('hil1', ['#3e2352', '#5e3564', '#a05a78'], .30), ('hil0', ['#24132e', '#38203e', '#7a4458'], .20), ('path', ['#f0a868', '#ffd890', '#fff0b8'], .60), ('sun', ['#fff6c8', '#fffbe4'], .98), ('hut', ['#2a1838', '#3a2246', '#5a3450'], .10)): K.paint(n_, c_, glow=g_, rough=.95)
K.paint('home', ['#ffffff'], homeart, rough=.9); K.paint('rib', ['#4a2638', '#2a1424', '#4a2638'], lambda P, N, t, x, c, e: (mix(c, hexc('#ff9a4a'), .75 * np.clip(-N[:, 2] * np.sign(P[:, 2]), 0, 1) ** .7), 0 * t, .5 * np.clip(-N[:, 2] * np.sign(P[:, 2]), 0, 1)[:, None] * hexc('#ff8a3a')), rough=.9)
# ---- the trunk is the body: broad, hollow, wrung like an old rope
H = 4.; hc = V(0, 9.0, .6); K.H, K.hc, K.S, K.L = H, hc, 6., 5.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, 7.6, .2), hc], V(0, 7.6, .2); K.tail = [V(0, 4, -3), V(0, 4, -4)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 2.6, 0]); B('spine', 'hips', [0, 4.6, 0]); B('chest', 'spine', [0, 6.8, 0]); B('neck', 'chest', [0, 7.6, 0]); B('head', 'neck', [0, 8.2, 0]); B('jaw', 'head', [0, 7.9, .6]); B('crown', 'head', [0, 11.2, -.1])
b.cap('hips', [1.9, 2.0, 0], [1.75, 4.6, 0], 2.05, 1.60, .8); b.cap('spine', [1.75, 4.6, 0], [.85, 7.4, 0], 1.60, 2.10, .8); b.cap('chest', [0, 7.6, 0], [0, 9.6, -.1], 2.85, 2.45, .8); b.cap('head', [0, 9.4, -.1], [0, 11.6, -.2], 2.50, 2.15, .8)
for i, (a0, tw, r0) in enumerate(((.35, .55, .60), (1.05, .45, .72), (1.75, .60, .58), (2.45, .45, .70), (2.95, .25, .55))):          # strands of wood, wrung round the trunk
    Q = [V(np.sin(a0 + tw * q) * R, y, np.cos(a0 + tw * q) * R * .92 - .05) for q, y, R in ((0, 1.2, 4.0), (.25, 3.4, 3.30), (.5, 5.6, 2.90), (.75, 8.0, 2.62), (1, 10.9, 2.25))]
    for k in range(4): Q[k][0] = max(Q[k][0], .1); b.cap(('hips', 'spine', 'chest', 'head')[k], Q[k], Q[k + 1], r0 * (1 - .1 * k), r0 * (.9 - .1 * k), .35)
# six root legs: they rise out of the trunk, bend over a high knee and grip the ground
ROOTS = []; RT = (('f', .50, 6.0), ('l1', 1.55, 6.2), ('b', 2.50, 5.3))
for nm, a, far in RT:
    d = V(np.sin(a), 0, np.cos(a)); P_ = [d * dict(b=1.9, l1=2.2).get(nm, 2.5) + V(0, dict(b=3.7, l1=3.3).get(nm, 2.6), 0), d * far * (.72 if nm == 'b' else .66) + V(0, 3.1 if nm == 'b' else 2.75, 0)          , d * far * .97 + V(0, .75, 0)]; K.legax = {**getattr(K, 'legax', {}), nm: P_}; K.column(nm, 'hips', P_, [1.55, .95, .62], swell=1.05); e_ = P_[2]; bn = nm + 'bR'
    for k in range(4): a2 = a + (-1.05 + .70 * k); g = V(np.sin(a2), 0, np.cos(a2)); b.cap(bn, e_ + V(0, -.05, 0), e_ + g * 1.05 + V(0, -.40, 0), .50, .27, .25); ROOTS.append((bn, e_ + g * .55 + V(0, -.22, 0), g, k))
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
K.paint('rootw', ['#8a5a4c', '#744a44', '#5a3a3c'], lambda P, N, t, x, c, e: ((lambda g: (mix(c, hexc('#2a1420'), .8 * smooth(.50, .64, g)) * (.80 + .45 * noise3(P, 5., 2))[:, None], -.03 * smooth(.50, .64, g), e))(noise3(P * V(1.6, 3., 1.6), 2.6, 3))), rough=.9); g6 = np.random.default_rng(6)
for bn, o, g0, k in ROOTS:          # each toe is a root: it winds, splits, thins out and lies on the ground
    t_ = g6.normal(0, .22); g = V(g0[0] * np.cos(t_) + g0[2] * np.sin(t_), 0, g0[2] * np.cos(t_) - g0[0] * np.sin(t_)); sd = V(g[2], 0, -g[0]); L = (1.5, 3.9, 2.4, 3.2)[(k + int(abs(o[2]) * 7)) % 4] * g6.uniform(.85, 1.15); w = g6.normal(0, .55); P_ = [o, o + g * L * .33 + sd * w * .5 + V(0, -.20, 0), o + g * L * .66 - sd * w * .8, o + g * L + sd * w]; P_[2][1], P_[3][1] = .13, .05; C = K.tube(P_, [.34, .25, .13, .025], 'rootw', bn, 13, 7, True, .16)
    for q, sg in ((4, 1), (7, -1), (9, 1)):
        L2 = L * g6.uniform(.28, .45) * (1.1 - q * .05); d = unit(g + sd * sg * g6.uniform(.7, 1.2)); e1 = C[q] + d * L2 * .5 + sd * g6.normal(0, .06); e2 = C[q] + d * L2 + g * L2 * .25; e1[1], e2[1] = min(C[q][1], .11), .035; K.tube([C[q], e1, e2], [.15 - .011 * q, .07, .012], 'rootw', bn, 6, 5, True, .15)
K.orb(EC - ED * .42, (.66, .40, .62), 'knot', 'head', ED, 21, 26, mirror=True)
# another place stands in the gate, seen from both sides
n, m = 16, 9; G = []
for v in np.linspace(0, 1, n): y = lerp(DY0 - .6, DY1, v); w = DW * 1.10 * (1 if y < 4.9 else np.sqrt(max(.0, 1 - ((y - 4.9) / 1.85) ** 2))); G += [[u * w, y, .0] for u in np.linspace(-1, 1, m)]
G = np.array(G); F = np.array([q for i in range(n - 1) for j in range(m - 1) for q in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [(i + 1) * m + j, i * m + j + 1, (i + 1) * m + j + 1])]); T_, X2 = np.repeat(np.linspace(0, 1, n), m), np.tile(np.abs(np.linspace(-1, 1, m)), n)
for sg in (1, -1): K.mesh(G + V(0, 0, .12 * sg), F[:, ::sg], T_, X2, 'home', 'spine', False)
def sheet(z, sg, top, pal, y0=.30, m=26):
    u = np.linspace(-1.08, 1.08, m) * DW; h = np.array([top(q) for q in u]); v = np.concatenate([np.c_[u, np.full(m, y0), np.full(m, z * sg)], np.c_[u, lerp(y0, h, .62), np.full(m, z * sg)], np.c_[u, h, np.full(m, (z - .05) * sg)]]); f = np.array([q for a in range(2) for k in range(m - 1) for q in ([a * m + k, a * m + k + 1, (a + 1) * m + k], [(a + 1) * m + k, a * m + k + 1, (a + 1) * m + k + 1])]); K.mesh(v, f[:, ::sg], np.repeat([0., .62, 1.], m), np.zeros(3 * m), pal, 'spine')
def road(z, sg, x, y0, top, w0, w1, sw):
    q = np.linspace(0, 1, 12); cx = x + sw * np.sin(q * 4.4); y = lerp(y0, top(cx[-1]) - .01, q); w = lerp(w0, w1, q ** .7); v = np.concatenate([np.c_[cx - w, y, np.full(12, z * sg)], np.c_[cx + w, y, np.full(12, z * sg)]]); f = np.array([g for k in range(11) for g in ([k, k + 12, k + 1], [k + 1, k + 12, k + 13])]); K.mesh(v, f[:, ::sg], np.tile(q, 2), np.zeros(24), 'path', 'spine')
def block(c, sz, pal, roof=0.):          # a small box, its top drawn up to a ridge
    X, Y, Z = np.array(sz) / 2; v = np.array([[a * X, b_ * Y, d * Z] for b_ in (-1, 1) for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [[-X, Y + roof, 0], [X, Y + roof, 0]]) + V(*c); f = np.array([[0, 1, 5], [0, 5, 4], [2, 3, 7], [2, 7, 6], [1, 2, 6], [1, 6, 5], [3, 0, 4], [3, 4, 7], [4, 5, 9], [4, 9, 8], [6, 7, 8], [6, 8, 9], [5, 6, 9], [7, 4, 8]]); o = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where((np.einsum('ij,ij->i', o, v[f].mean(1) - V(*c)) < 0)[:, None], f[:, ::-1], f); K.mesh(v, f, np.r_[np.zeros(4), np.full(4, .5), 1, 1], np.zeros(10), pal, 'spine')
T3, T2, T1, T0 = lambda u: 3.35 + .34 * np.sin(u * 1.5 + .6), lambda u: 2.62 + .30 * np.sin(u * 1.9 + 2.4), lambda u: 1.92 + .22 * np.sin(u * 1.6 + 4.2), lambda u: 1.02 + .16 * np.sin(u * 2.2 + 1.) + .05 * np.sin(u * 17)
for sg in (1, -1):
    sheet(.34, sg, T3, 'hil3'); sheet(.66, sg, T2, 'hil2'); sheet(1.00, sg, T1, 'hil1'); sheet(1.42, sg, T0, 'hil0', .12); a = np.linspace(0, 2 * PI, 25)[:-1]; K.mesh(np.vstack([[.34 * DW, 4.05, .20 * sg], np.c_[.34 * DW + .46 * np.cos(a), 4.05 + .46 * np.sin(a), np.full(24, .20 * sg)]]), np.array([[0, 1 + k, 1 + (k + 1) % 24] for k in range(24)])[:, ::sg], np.r_[1, np.zeros(24)], np.zeros(25), 'sun', 'spine')
    road(1.46, sg, .18, .16, T0, .52, .30, .10); road(1.04, sg, .05, .60, T1, .27, .13, -.22); road(.70, sg, -.30, 1.6, T2, .10, .05, .16)
    hx = -.62; hy = T1(hx); block((hx, hy + .13, .98 * sg), (.52, .34, .26), 'hut', .26); block((hx + .15, hy + .52, .98 * sg), (.08, .26, .08), 'hut'); [block((hx + q, hy + .15, 1.115 * sg), (.10, .14, .015), 'lit') for q in (-.12, .10)]
    for tx, ty, tz, h_ in ((.80, T2(.80), .64, .42), (1.05, T2(1.05), .64, .30), (.95, T1(.95), .98, .55)): K.orb((tx, ty + h_ * .55, tz * sg), (h_ * .30, h_ * .55, h_ * .12), 'hil1', 'spine', (0, 1, 0), 7, 9)
for sg in (1, -1):          # ribs of root stand one behind the other in the passage, each a little narrower: depth
    for z, k, r_ in ((1.80, 1.0, .20), (1.22, .97, .15)):
        w = DW * k; P_ = [V(-w, .3, z * sg), V(-w * 1.02, 2.4, z * sg), V(-w * .98, 4.7, z * sg)] + [V(w * np.cos(a), 4.9 + 1.72 * k * np.sin(a), z * sg) for a in np.linspace(PI - .45, .45, 5)] + [V(w * .98, 4.7, z * sg), V(w * 1.02, 2.4, z * sg), V(w, .3, z * sg)]; K.tube(P_, [r_ * 1.5, r_, r_ * .8, r_ * .9, r_ * .8, r_, r_ * 1.5], 'rib', 'spine', 34, 8, False, .12)
# ---- the crown: clouds of leaves in tilted, ragged tiers with air between them; twigs carry each tier, a warm light sits inside
CL = [(0, 18.3, -.6, 3.3, 'c0'), (3.7, 17.4, 1.5, 2.9, 'c1'), (-3.6, 17.7, 1.2, 3.0, 'c0'), (6.9, 15.5, 1.4, 2.8, 'c0'), (-6.9, 15.8, 1.2, 2.8, 'c1'), (9.2, 13.9, .3, 1.9, 'c2'), (-9.2, 14.2, .2, 2.0, 'c0'), (.6, 16.2, 3.9, 2.5, 'c1'), (4.9, 16.3, -4.0, 2.9, 'c1'), (-4.9, 16.5, -4.0, 2.9, 'c0'), (0, 16.9, -5.1, 2.7, 'c0'), (-3.5, 14.9, 4.2, 1.9, 'c0'), (4.2, 14.7, 4.3, 1.8, 'c0')]
for i, (x, y, z, r, p) in enumerate(CL):
    bn = B(f'cr{i}', 'crown', V(x * .5, 13.6, z * .5)); ST = catmull([V(x * .30, 12.4, z * .30), V(x * .62, lerp(12.4, y, .5) - .3, z * .62), V(x * .96, y - r * .40, z * .96), V(x, y + r * .42, z)], 12); K.tube(ST, [.40, .32, .20, .05], 'hood', bn, 12, 6); it = []
    for k, (h, q_) in enumerate(((-.42, .74), (-.10, 1.06), (.22, .84), (.50, .50))):
        R_ = r * q_; c0 = V(x, y + r * h, z) + V(rr.normal(0, .10), 0, rr.normal(0, .10)) * r; up = unit(V(rr.normal(0, .13) + .10 * x / 9, 1, rr.normal(0, .13) + .05 * z / 4)); e1 = unit(np.cross(up, V(.3, 0, 1))); e2 = np.cross(up, e1); ph = rr.uniform(0, 6.28); pt = lambda a, q: c0 + (e1 * np.cos(a) + e2 * np.sin(a)) * R_ * q + up * (r * .20 * (1 - q * q) - .05 * r * q)
        for ring, (q, nl) in enumerate(((.95, 23), (.72, 17), (.46, 11), (.20, 6))):
            nl = max(4, int(nl * (.45 + .55 * q_)))
            for j in range(nl):
                a = ph + (j + .5 * ring + rr.uniform(-.22, .22)) / nl * 2 * PI; rg = 1 + .16 * np.sin(3 * a + ph) + .10 * np.sin(5 * a + 2 * ph)
                if ring < 2 and np.sin(2 * a + 3 * ph) > .88: continue          # a gap now and then
                o = pt(a, q * rg); out = e1 * np.cos(a) + e2 * np.sin(a); L = r * .33 * rr.uniform(.80, 1.20); it.append((o - out * L * .45, out + up * (.10 - .42 * q) + rr.normal(size=3) * .12, up + out * .35 * q + rr.normal(size=3) * .14, L, L * .37, -.10))
        for j in range(4): a = ph + j * 1.57 + .5; s0 = V(x, y + r * (h - .16), z); K.tube([s0, lerp(s0, pt(a, .5), .6) - up * .10 * r, pt(a, .78) - up * .05 * r], [.075, .05, .015], 'hood', bn, 4, 4)
    lt = []          # the light inside: young leaves round the stalk that glow, seen only through the gaps
    for h in (-.26, .06, .34):
        for j in range(9): a = j * 2.4 + h * 9; d = V(np.cos(a), rr.uniform(.0, .5), np.sin(a)); lt.append((V(x, y + r * h, z) + d * r * .06, d, V(0, 1, 0) + d * .2, r * rr.uniform(.24, .36), r * .085))
    K.leaflets(lt, 'inner', bn, fold=.3)
    K.leaflets(it, p + 'l', bn, fold=.22)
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
    a, y = q[0] / 2.6, q[1]; p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), 5.); L = g5.uniform(.45, 1.85); L = min(L, max(.0, (p[1] - 6.95) * 2)) if p[0] < DW + .35 else L
    if np.linalg.norm((p - EC) * V(1, 1, .5)) < .92 or np.linalg.norm((p - V(0, L * .5, 0) - EC) * V(1, 1, .5)) < .80 or L < .34 or any(np.hypot(p[0] * k_ - w_[0], p[2] - w_[2]) < .34 and abs(p[1] - w_[1]) < L * .5 + .42 for w_ in WN for k_ in (1, -1)) or (abs(p[1] - 9.70) < .40 and p[0] < 2.5 and p[2] > 1.4) or p[0] < .04 or (p[0] < 1.25 and p[2] > 1.2 and p[1] - L * .5 < 8.45 and p[1] + L * .5 > 7.15): continue
    PL.setdefault('chest' if y < 8 else 'head', []).append((p + V(0, L * .5, 0) - n * .065, V(g5.normal(0, .09) + (.20 * (p[0] - 1.1) if p[2] > .8 and y < 9.4 else 0), -1, 0) + n * (.13 / L), n, L, g5.uniform(.06, .125), g5.uniform(-.07, .0), g5.normal(0, .08)))
EU = unit(np.cross(V(0, 1, 0), ED)); EV = np.cross(ED, EU)
for ring, (r0_, k_, L_) in enumerate(((.74, 13, .42), (.96, 12, .52))):
    for i in range(k_):
        a = (i + .5 * ring) / k_ * 2 * PI; rd = EU * np.cos(a) + EV * np.sin(a)
        if rd[1] > .45: continue
        p, n = K.hit(EC + rd * r0_ - ED * .9, ED, 2.6)
        if p[0] < .12: continue
        PL['head'].append((p - n * .05, rd + V(0, -.35, 0) + (EV * np.cos(a) - EU * np.sin(a)) * (.30 if rd[0] > 0 else -.30) + n * .06, n, L_ * g5.uniform(.45, 1.75), g5.uniform(.05, .13), -.18, g5.normal(0, .1)))
for nm, a, far in RT:          # bark runs down the root legs too
    A_ = K.legax[nm]
    for _ in range(46):
        u = g5.uniform(.10, 1.75); k = int(u); c_ = lerp(A_[k], A_[k + 1], u - k); ax = unit(A_[k + 1] - A_[k]); w = unit(np.cross(ax, V(0, 1, 0))); v = np.cross(w, ax); v = v if v[1] > 0 else -v; th = g5.uniform(-1.9, 1.9); d = v * np.cos(th) + w * np.sin(th); p, n = K.hit(c_, d, 2.6)
        if p[0] < .3 or (p[0] < DW + .3 and abs(p[2]) < 3.2): continue
        PL.setdefault(nm + ('a' if k == 0 else 'b') + 'R', []).append((p - ax * .35 - n * .05, ax + n * .04, n, g5.uniform(.7, 1.5), g5.uniform(.07, .14), 0.))
# a mouth, only hinted: one crooked seam in the bark, with a glimmer at three uneven spots; its lower edge hangs on the jaw and opens when he calls
YC = lambda x: 7.78 + .10 * np.sin(x * 2.3 + 2.6) + .055 * np.sin(x * 8.3 + 1.) + .030 * np.sin(x * 17. + 2.) - .06 * abs(x) ** 1.5
def face(x, y): return K.hit(V(0, y, 0), unit(V(x, 0, 2.75)), 5.)
K.paint('seam', ['#1c0a16', '#7a2c14', '#f0a040'], lambda P, N, t, x, c, e: (c, 0 * t, c * (1.1 * smooth(.3, 1., t))[:, None]), rough=.9)
u_ = np.linspace(-.98, 1.06, 41); w_ = .036 * np.sqrt(np.clip(1 - ((u_ - .04) / 1.02) ** 2, 0, 1)) + .004; gl = np.clip(sum(a_ * np.exp(-((u_ - c_) / s_) ** 2) for c_, s_, a_ in ((-.60, .07, .75), (.16, .11, 1.), (.71, .045, .6))), 0, 1)
PV = np.array([face(q, YC(q) + k_ * h_)[0] + V(0, 0, .030) for k_ in (-1, 1) for q, h_ in zip(u_, w_)]); K.mesh(PV, np.array([g for k in range(40) for g in ([k, k + 1, k + 41], [k + 41, k + 1, k + 42])]), np.tile(gl, 2), np.zeros(82), 'seam', 'head')
for k_, bn in ((1, 'head'), (-1, 'jaw')): q_ = np.linspace(-1.08, 1.16, 15); K.tube([face(q, YC(q) + k_ * (.055 + .018 * np.sin(q * 9 + k_)))[0] - V(0, 0, .01) for q in q_], [.008] + [.026 + .016 * np.sin(q * 7.3 + k_ * 1.3) for q in q_[1:-1]] + [.008], 'rootw', bn, 40, 7, flat=.8)          # the two swollen edges of an old crack
FR = []
for k_ in (1, -1):          # broken ridges above and below, every one of its own length, none of them ends in a row
    for i in range(17):
        x = lerp(-1.28, 1.30, (i + g5.uniform(.15, .85)) / 17); yc = YC(x); a_ = yc + g5.uniform(.07, .40) if k_ > 0 else yc - g5.uniform(.07, .26); L = g5.uniform(.28, .95) if k_ > 0 else g5.uniform(.18, .42); tp, bt = (a_ + L, a_) if k_ > 0 else (a_, a_ - L); p, n = face(x * .94, tp); q, m_ = face(x * 1.04, bt); FR.append(('head' if k_ > 0 else 'jaw', (p - n * .035, q - p, n, np.linalg.norm(q - p), g5.uniform(.05, .11), 0.)))
for bn in ('head', 'jaw'): K.ridges([z_ for b_, z_ in FR if b_ == bn], 'plate', bn, high=.80)
for bn, q in PL.items(): K.ridges([z_[:6] for z_ in q], 'plate', bn, high=.80, mirror=True)
K.tube([EC + EU * x_ + EV * y_ + ED * z_ for x_, y_, z_ in ((-.80, .20, -.16), (-.44, .35, .06), (0, .37, .13), (.42, .28, .07), (.82, .04, -.16))], [.05, .17, .21, .18, .05], 'rootw', 'head', 16, 9, True, .16)          # a heavy old lid of bark, lower at the outer corner: he looks, he does not stare
RL = []
BRC = catmull(BRW, 17)
for t in range(3, 17):
    for k_ in range(3 if t > 6 else 2): o = BRC[t] + V(0, g5.normal(0, .04), 0); d = V(g5.normal(0, .15), (1., .55, .05)[k_], (.2, .85, 1.)[k_]); p, n = K.hit(o, d, 1.5); RL.append((p - n * .04, n * .5 + V(g5.normal(0, .5), (.5, .0, -.75)[k_], .5), n, g5.uniform(.22, .50), g5.uniform(.06, .11), -.3, g5.normal(0, .15)))
K.blades(RL, 'mossl', 'head', 'broad', 7, 3, fold=.2, thick=.06, mirror=True)
# ---- skin: bark in long plates, moss on what faces up, evening light out of the gate
def barkm(A, N, q, P): an = np.arctan2(P[:, 0], P[:, 2]); w = P[:, 1] * .16; Q = np.c_[P[:, 0] + w, P[:, 1] * .20, P[:, 2] - w]; g = noise3(Q, 1.5, 4); f = smooth(.09, .015, np.abs(g - .5)); f2 = smooth(.06, .01, np.abs(noise3(Q, 3.6, 3) - .5)); c = ramp(['#46223e', '#6e3c4c', '#96604e', '#b88a66'], np.clip(g * 1.7 - .35, 0, 1)); g3 = noise3(np.c_[Q[:, 0], P[:, 1] * .10, Q[:, 2]], 7.0, 3); f3 = smooth(.05, .008, np.abs(g3 - .5)); c = c * (.72 + .56 * noise3(np.c_[Q[:, 0], P[:, 1] * .16, Q[:, 2]], 16., 3))[:, None]; return np.ones(len(P)), mix(c, hexc('#241022'), np.maximum(np.maximum(f * .9, f2 * .65), f3 * .7)), 0.
def mossm(A, N, q, P): return smooth(.30, .75, N[:, 1] + .7 * (noise3(P, .9, 3) - .5)) * .9 * lerp(.25, 1., smooth(.7, 2.2, A[:, 1])), ramp(['#4a6a1e', '#a9b83c', '#d8d860'], noise3(P, 2.5, 2)), 0.
def hearth(A, N, q, P): d = np.maximum(np.abs(A[:, 0]) - DW, 0); y = np.maximum(A[:, 1] - DY1, 0); inn = (np.abs(A[:, 0]) < DW + .12) * (A[:, 1] < DY1); m = np.exp(-(np.hypot(d, y) / .30) ** 2) * smooth(1.0, 2.0, np.abs(A[:, 2])) * .16; dp = smooth(2.1, .5, np.abs(A[:, 2])); m = np.maximum(m, inn * dp * .92); return m, ramp(['#c85a30', '#ff9a48', '#ffd080'], dp), .42 * dp + .05
def hollow(A, N, q, P): d = np.linalg.norm((A - EC) / V(1, .95, 1), axis=1); return smooth(.95, .55, d) * .9, '#1e0c1c', 0.
K.coat('#6a3a4a', '#5a3044', '#4a2640', 'hide', .6, marks=[barkm, mossm, hearth, hollow], nose='#4a2640', mouthc='#2a1228', tone=.1, gap=.2); K.shade = (.58, .46, .62)
K.pose = dict(spine=[.02, 0, .03], chest=[.03, .04, -.03], neck=[.03, .04, 0], head=[.05, .06, .03], faR=[-.10, .10, 0], l1aL=[0, .12, 0], baR=[0, -.10, 0], root=[0, .30, 0])
from wonder import wonder
wonder(K, flow=[('c0l', .4), ('c1l', .4), ('c2l', .4)], trace='leaves', power=(0, 3.6, .5), reach=2.9, colors=['#4a2640', '#ff9a4a', '#ffe49a'])
from solid import solid; solid(K)
K.save(res=.10, tris=52000, head_tex=2.6)
