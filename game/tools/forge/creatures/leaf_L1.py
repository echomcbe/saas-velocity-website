"""LEAF L1. THRESHOLM, the door in the wood.

One idea: an oak as big as a town goes for a walk, with a lit village in its crown and an open doorway grown right through its trunk.
Power: the evening light in the doorway, it swings wide and the light of every home there ever was comes out, Everybody Home
Real animal, still readable: an old owl, by the face over the door, the round shoulders and the way it leans down to look. Everything else is tree: root feet, bough arms, a crown that carries houses.
What cannot be: behind the door lies evening, at any hour of the day; people live up there and have grown used to the walking.
For the effects builder: whoever stands before the door sees their own home in it; evening light falls out over the ground.
Motif: the arch. Big: the crown. Medium: door, roots, arms. Small: houses, lamps.
Colour: bark plum, lime gold crown with blossom, hearth orange. The light: door and windows.
Differs from the others of the class: leaf_01 is a deer with a tree; this is a tree with a town, taller than all of them, upright, on roots."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#ffb04a'
K = Leafy('leaf_L1'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(21)
barkart = lambda P, N, t, x, c, e: (c * (1.1 - .55 * smooth(.40, .62, noise3(P * V(1, .28, 1), 2.6, 3)))[:, None], -.06 * noise3(P * V(1, .28, 1), 2.6, 3), e)
K.paint('bark', ['#3a1c34', '#6a3a4a', '#8a5a4a'], barkart, rough=.9)
for n_, d_, l_ in (('c0', '#4a6a1a', ['#7a9a2a', '#b8c83a', '#f0ea7a']), ('c1', '#7a6a1a', ['#b8a02e', '#e8d04a', '#fff2a0']), ('c2', '#8a3a5a', ['#d8648a', '#f8b0c0', '#fff0ec'])): K.paint(n_, [d_, d_, l_[0]], rough=.9); K.paint(n_ + 'l', l_, veined('#fffbe0', 5, .12, amt=.3), rough=.65)
K.paint('wall', ['#e8c898', '#fbe8c4'], rough=.8); K.paint('roof', ['#7a2a3a', '#c8543a', '#e88a4a'], rough=.8); K.paint('lit', ['#ffb03a', '#ffe08a'], glow=.95, rough=.5); K.paint('claw', ['#2a1428', '#4a2a3a'], rough=.6)
def homeart(P, N, t, x, c, e):
    """Evening: a low sun, hills, a path to one small house with a lit window."""
    u, v = P[:, 0] / DW, (P[:, 1] - DY0) / (DY1 - DY0); c = ramp(['#ffb04a', '#ffd07a', '#ff9a5a', '#e0607a', '#7a3a8a'], np.clip(v * 1.15 - .12 + .06 * (noise3(P * V(.4, 2., 1), 1., 3) - .5), 0, 1)); s_ = np.hypot(u - .30, (v - .46) * 2.2); c = mix(c, hexc('#fff6c8'), smooth(.26, .16, s_)); c = mix(c, hexc('#ffe49a'), .6 * smooth(.9, .2, s_))
    for k, (h, a, col) in enumerate(((.36, .05, '#b85a7a'), (.27, .06, '#7a3a6a'), (.16, .05, '#3f2450'))): c = mix(c, hexc(col), smooth(.008, -.008, v - h - a * np.sin(u * (3 + k) + k * 2)))
    path_ = np.abs(u + .25 - .5 * v * np.sin(v * 9)) - .22 * (1 - v * 2.6); c = mix(c, hexc('#ffc87a'), smooth(.02, -.02, path_) * (v < .30)); hs = (np.abs(u + .34) < .17) & (v > .24) & (v < .34); rf = (v >= .34) & (np.abs(u + .34) < .22 * (1 - (v - .34) / .09)); c = np.where((hs | rf)[:, None], hexc('#2a1838'), c); w_ = (np.abs(u + .34) < .055) & (np.abs(v - .29) < .022); c = np.where(w_[:, None], hexc('#fff0a0'), c); return c, 0 * t, c * (.70 + .5 * w_)[:, None]
DW, DY0, DY1 = 1.15, 4.1, 8.3; K.paint('home', ['#ffffff'], homeart, rough=.9)
# ---- trunk on four root legs, the door stands in the middle
H = 4.6; hc = V(0, 11.0, .95); K.H, K.hc, K.S, K.L = H, hc, 6., 5.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, 9.6, .3), hc], V(0, 9.6, .3); K.tail = [V(0, 4, -2), V(0, 4, -3)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 4.6, 0]); B('spine', 'hips', [0, 6.6, 0]); B('chest', 'spine', [0, 8.8, 0]); B('neck', 'chest', [0, 9.7, .2]); B('head', 'neck', [0, 10.2, .3]); B('jaw', 'head', M(0, -1., .4)); B('crown', 'head', [0, 12.6, -.2])
b.cap('hips', [.95, 3.9, 0], [1.05, 6.6, 0], 1.35, 1.15, .5); b.cap('spine', [1.05, 6.6, 0], [.85, 9.0, .1], 1.15, 1.35, .5); b.ell('chest', [0, 9.6, .05], [2.35, 1.6, 1.75], .6); b.ell('head', [0, 11.2, .1], [2.05, 1.75, 1.65], .5); b.cap('head', [0, 12.0, -.1], [0, 13.8, -.4], 1.5, 1.0, .6)
for i in range(9): a0, a1 = [PI / 2 * q / 9 for q in (i, i + 1)]; p0, p1 = [V(1.30 * np.cos(a), 6.95 + 1.55 * np.sin(a), .95) for a in (a0, a1)]; b.cap('spine', p0, p1, .30, .30, .10)          # the grown frame of the door
b.cap('hips', [1.32, 3.7, .95], [1.30, 6.95, .95], .36, .30, .12)
for nm, P_, r_ in (('f', [V(1.35, 4.6, .55), V(2.55, 3.0, 1.75), V(2.75, 1.0, 2.55)], (1.05, .78, .56)), ('b', [V(1.35, 4.6, -.55), V(2.50, 2.9, -1.60), V(2.95, .9, -2.35)], (1.05, .80, .58))):
    K.limb(nm, 'hips', P_, list(r_), None, bulge=(1.15, 1.1), k=.40); e_ = P_[2]
    for k in range(5): a = (.0 if nm == 'f' else PI) + (-1.15 + .55 * k); d = V(np.sin(a) * (1 if nm == 'f' else -1), 0, np.cos(a)); b.cap(nm + 'bR', e_ + V(0, -.25, 0), e_ + d * .85 + V(0, -.70, 0), .40, .26, .15); b.cap(nm + 'bR', e_ + d * .85 + V(0, -.70, 0), e_ + d * 1.75 + V(0, -.90, 0) + V(d[2], 0, -d[0]) * .25, .26, .07, .10)
AR = [V(1.75, 9.6, .30), V(4.05, 8.3, 1.0), V(4.35, 5.4, 2.5)]; K.limb('fr', 'chest', AR, [.85, .52, .36], None, bulge=(1.1, 1.1), k=.40)
for k in range(4): d = unit(V(-.55 + .36 * k, -.85, .55)); p = AR[2]; q_ = p + d * .95; b.cap('frbR', p, q_, .24, .17, .10); b.cap('frbR', q_, q_ + unit(d + V(0, -.5, -.7)) * .85, .17, .05, .06)
# ---- the face of an old owl in the bark: two rings of bark round the eyes, a beak of knotwood
for i in range(10): a0, a1 = [2 * PI * q / 10 for q in (i, i + 1)]; b.cap('head', V(.86 + .60 * np.cos(a0), 11.35 + .60 * np.sin(a0), 1.50 - .16 * np.cos(a0)), V(.86 + .60 * np.cos(a1), 11.35 + .60 * np.sin(a1), 1.50 - .16 * np.cos(a1)), .17, .17, .10)
b.cap('head', [.10, 11.75, 1.62], [1.85, 12.35, 1.05], .30, .20, .15); b.cap('head', [0, 11.35, 1.65], [0, 10.55, 2.05], .30, .08, .10); b.cut('head', [.86, 11.35, 1.62], [.44, .44, .30], .08)
K.nz = .40; K.mz = (.9, .9); K.my = lambda P: P[:, 1] * 0 - 9; K.nos = []
from eyes import alive
import hero
from hero import eye_paint
EY = [(np.cos(a) * 1.0, np.sin(a) * (.82 if np.sin(a) > 0 else .95)) for a in np.linspace(PI, -PI, 13)[:-1]]
K.decal(((.86) / H, .35 / H, .10), (.16, -.06, 1.), .42 / H, EY, 0, .0, dict(iris=(.0, .0, .80), edge=.06))
def eyefn(x, y, shape, **k): c, e = eye_paint(x, y, shape, top='#e87a1e', low='#ffe08a', slit=.01, tall=.01, iris=k['iris'], edge=k['edge'], glow=.5, spark=0., lash='#1a0a18'); return alive(c, e, x, y, iris=k['iris'], pupil=(.40, .40), calm=.3, edge=k['edge'], glow=.9)
hero.eye_paint = eyefn
K.freeze()
# evening behind the door
n, m = 16, 9; G = []
for v in np.linspace(0, 1, n):
    y = lerp(DY0, DY1, v); w = DW * (1 if y < 6.95 else np.sqrt(max(.0, 1 - ((y - 6.95) / 1.40) ** 2))); G += [[u * w, y, .78] for u in np.linspace(-1, 1, m)]
K.mesh(np.array(G), np.array([q for i in range(n - 1) for j in range(m - 1) for q in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [(i + 1) * m + j, i * m + j + 1, (i + 1) * m + j + 1])]), np.repeat(np.linspace(0, 1, n), m), np.tile(np.abs(np.linspace(-1, 1, m)), n), 'home', 'spine', False)
# ---- the crown: boughs, clouds of leaves, and the village on them
CL = [(0, 16.6, -.9, 3.0, 'c1'), (3.0, 15.4, .2, 2.5, 'c0'), (-3.1, 15.7, -.2, 2.6, 'c0'), (1.6, 18.6, -.6, 2.3, 'c2'), (-1.7, 18.8, -.9, 2.4, 'c1'), (5.3, 14.0, .5, 1.9, 'c2'), (-5.4, 14.3, .1, 2.0, 'c1'), (0, 20.0, -.9, 1.7, 'c0'), (.4, 15.4, -3.4, 2.5, 'c0'), (4.6, 16.9, -1.0, 1.7, 'c1'), (-4.7, 17.1, -1.2, 1.8, 'c2')]
for i, (x, y, z, r, p) in enumerate(CL): bn = B(f'cr{i}', 'crown', V(x * .4, 13.8, z * .4)); K.tube([V(x * .12, 12.8, z * .1 - .2), V(x * .55, lerp(13., y, .45), z * .5), V(x, y - r * .3, z)], [.62, .42, .26], 'bark', bn, 12, 8, False, .12); K.crown(V(x, y, z), (r, r * .74, r), p, p + 'l', bn, (0, 1, 0), 62, r * .36, seed=i, ball=(9, 14), prof='broad', w=.40, low=-.6, bump=.30)
def box(o, R, s_, pal, bone, roof=False):
    x, y, z = s_; C = np.array([[a * x, b_ * y, c * z] for a in (-1, 1) for b_ in (0, 1) for c in (-1, 1)]); Q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    if roof: C[2], C[3], C[6], C[7] = [0, y, -z], [0, y, z], [0, y, -z], [0, y, z]
    v, f = [], []
    for q in Q:
        P_ = C[list(q)]; nn = np.cross(P_[1] - P_[0], P_[3] - P_[0]); nn = nn if np.linalg.norm(nn) > 1e-9 else np.cross(P_[2] - P_[1], P_[3] - P_[1]); k = len(v); v += list(P_); F_ = [[k, k + 1, k + 2], [k, k + 2, k + 3]]; f += F_ if nn @ (P_.mean(0) - V(0, y * .5, 0)) > 0 else [t[::-1] for t in F_]
    v = np.array(v); K.mesh(v @ R.T + V(*o), np.array(f), np.clip(v[:, 1] / max(y, 1e-6), 0, 1), np.ones(len(v)) * .5, pal, bone, False)
def house(x, y, z, s_, yaw, bone):
    R = rot(0, yaw, 0); o = V(x, y, z); box(o, R, (.42 * s_, .75 * s_, .50 * s_), 'wall', bone); box(o + V(0, .72 * s_, 0), R, (.62 * s_, .70 * s_, .66 * s_), 'roof', bone, True); K.orb(o - V(0, .05, 0), (.75 * s_, .14 * s_, .75 * s_), 'bark', bone, (0, 1, 0), 5, 9)
    for q in ((-.17, .28, .505), (.17, .28, .505), (0, .88, .665)): box(o + R @ (V(*q) * s_), R, (.085 * s_, .20 * s_, .02 * s_), 'lit', bone)
    for sx in (-1, 1): box(o + R @ (V(.425 * sx, .30, .05) * s_), R, (.02 * s_, .20 * s_, .10 * s_), 'lit', bone)
for x, y, z, s_, yw, c_ in ((1.75, 13.75, 2.35, 1.25, 15, 1), (-1.75, 14.0, 2.45, 1.35, -10, 2), (.1, 16.0, 2.35, 1.40, 5, 0), (3.6, 16.6, 2.0, 1.15, 30, 1), (-3.4, 17.0, 1.9, 1.20, -25, 2), (.3, 19.0, 1.3, 1.15, 8, 3), (5.4, 15.4, 1.6, 1.0, 35, 5), (-5.2, 15.8, 1.5, 1.05, -30, 6)): house(x, y, z, s_, yw, f'cr{c_}')
for i in range(16): c_ = CL[i % 9]; a = i * 2.4; o = V(c_[0] + np.sin(a) * c_[3] * .8, c_[1] - c_[3] * .70, c_[2] + abs(np.cos(a)) * c_[3] * .85); K.tube([o + V(0, .55, 0), o], [.02, .02], 'bark', f'cr{i % 9}', 3, 4); K.orb(o, (.13, .17, .13), 'lit', f'cr{i % 9}', (0, 1, 0), 6, 8)
# ---- skin: bark in long plates, moss on what faces up, hearth light round the door
def barkm(A, N, q, P): g = noise3(P * V(1, .25, 1), 1.5, 4); f = smooth(.10, .02, np.abs(g - .5)); c = ramp(['#4a2640', '#7a4452', '#a06a5a'], np.clip(g * 1.5 - .25, 0, 1)); return np.ones(len(P)), mix(c, hexc('#2a1228'), f * .8), 0.
def mossm(A, N, q, P): return smooth(.35, .8, N[:, 1] + .5 * (noise3(P, .9, 3) - .5)) * .85, ramp(['#4a6a1e', '#a9b83c'], noise3(P, 2.5, 2)), 0.
def hearth(A, N, q, P): d = np.maximum(np.abs(A[:, 0]) - 1.1, 0); y = np.maximum(np.maximum(DY0 - A[:, 1], A[:, 1] - DY1), 0); m = np.exp(-(np.hypot(d, y) / .75) ** 2) * (A[:, 2] > .2); return m * .75, '#ffa04a', .45
def eyel(A, N, q, P): d = np.linalg.norm(A - V(.86, 11.35, 1.55), axis=1); return smooth(.95, .5, d) * .7, '#e8a04a', .25
K.coat('#6a3a4a', '#5a3044', '#4a2640', 'hide', .5, marks=[barkm, mossm, hearth, eyel], nose='#4a2640', mouthc='#2a1228', tone=.1, gap=.2); K.shade = (.58, .46, .62)
K.pose = dict(spine=[.03, 0, .02], chest=[.04, .05, 0], neck=[.04, .06, 0], head=[.05, .10, .03], faR=[-.28, 0, 0], faL=[.18, 0, 0], baR=[.16, 0, 0], baL=[-.12, 0, 0], fraR=[-.35, 0, .10], fraL=[.12, 0, 0], root=[0, -.18, 0])
from wonder import wonder
wonder(K, flow=[('c0l', .4), ('c1l', .4), ('c2l', .4)], trace='leaves', power=(0, 6.2, .9), reach=2.9, colors=['#4a2640', '#ff9a4a', '#ffe49a'])
K.save(res=.11, tris=40000)
