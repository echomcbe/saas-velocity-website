"""LEAF 5, stage 1. SECADOT, who thinks that he is carrying the leaf.
One idea: his first scrap of leaf is three times too big for him. He holds his chin high and is very proud of how light it is. He has not noticed that its stalk has hooked itself round his waist, and that the leaf is carrying him.
Clear mark of the family: the leaf over him (here a scrap, then a torn flag, at last the banner), and the first little lamp of the garden in his round back.
Power: along the bite the leaf shines and rises by itself; the round bits he cut out of it do not fall down either (Cutting Disc, still an accident)
Child: a head as big as the rest, round eyes, stubs for jaws, thick short legs, two of them in the air. Cinnamon brown with golden fluff."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
from scipy.spatial import Delaunay
from skimage.measure import find_contours
from fairykit import borrow, stretch
import hero, kit
G_ = globals(); K = Beast('leaf_05_s1'); GLOW = '#b9dc62'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(51)
stretch(G_, 'leaf_05', "K.pal('jaw'", '# ------------------------------------------------------------------ body')
K.pal('jaw', ['#5a1c30', '#7c2c30', '#b04a2e', '#ffa03c', '#ffeeb0'], glow=(0., .20), rough=.5)
# ------------------------------------------------------------------ body: head, crumb, drop
K.S, K.L, K.H = .38, .2, .62; H = K.H; K.hc = V(0, .655, .350); K.nz = .3; K.nos = []; K.tc = V(0, .50, .06); K.nk = [K.hc]; K.nb = K.tc
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .47, .02]); B('head', 'chest', [0, .57, .19]); B('jaw', 'head', K.hc + V(0, -.13, .08)); B('tail0', 'chest', [0, .45, -.11]); B('tail1', 'tail0', [0, .46, -.205]); K.tail = [V(0, .45, -.15), V(0, .55, -.55)]
b.ell('chest', [0, .500, .070], [.136, .130, .140], .05, rot(-10)); b.ell('chest', [0, .470, -.045], [.096, .100, .100], .05); b.cap('chest', [0, .53, .13], [0, .60, .25], .086, .080, .05)
WC = V(0, .455, -.160); b.ell('tail0', WC, [.056, .070, .044], .02); b.cap('tail0', [0, .45, -.10], [0, .475, -.26], .040, .046, .03)
GC, GR = V(0, .550, -.475), V(.264, .260, .285); b.ell('tail1', GC, GR, .03, rot(8)); b.ell('tail1', GC + V(0, -.05, -.21), [.150, .140, .150], .10); b.ell('tail1', GC + V(0, -.095, -.335), [.036, .034, .055], .05, rot(-20)); inG = lambda P, k=1.18: np.linalg.norm((P - GC) / GR, axis=-1) < k
h, c, e = K.h, K._c, K._e; U = 1 / H; q_ = lambda x, y, z: (x * U, y * U, z * U)
e('head', q_(0, 0, 0), q_(.258, .232, .212), .06); e('head', q_(.120, .095, -.035), q_(.168, .160, .165), .06); e('head', q_(.128, -.070, .025), q_(.150, .150, .158), .05); e('head', q_(0, -.140, .080), q_(.150, .085, .115), .05)
b.cut('head', h(*q_(0, .300, -.02)), V(.040, .110, .26), .07); e('head', q_(.095, -.160, .105), q_(.056, .048, .062), .03); e('head', q_(0, -.158, .160), q_(.074, .040, .036), .045)
b.cut('head', h(*q_(.160, .006, .205)), V(.122, .100, .056), .035, rot(0, 32)); b.ell('head', h(*q_(.153, .000, .088)), V(.114, .104, .080), .015)
LEG = [[V(.075, .465, .135), V(.215, .490, .270), V(.300, .190, .375), V(.340, .026, .430)], [V(.085, .450, .030), V(.285, .500, .040), V(.385, .190, .050), V(.435, .026, .058)], [V(.075, .445, -.060), V(.255, .500, -.190), V(.350, .190, -.315), V(.395, .026, -.385)]]
for i, P in enumerate(LEG):
    pa = 'chest'
    for j in range(3): K.pair(f'l{i}' + 'abc'[j], pa, P[j]); pa = f'l{i}' + 'abc'[j]
    b.ell(f'l{i}aR', P[0] + V(.010, -.008, 0), [.046, .048, .048], .03); b.cap(f'l{i}aR', P[0], P[1], .028, .021, .016); T_ = P[1] - P[0]; b.ell(f'l{i}aR', lerp(P[0], P[1], .50), [.040, .52 * np.linalg.norm(T_), .038], .018, align(T_)); b.ell(f'l{i}bR', P[1], [.031, .031, .031], .006)   # thigh, knee, shin: each part swells and draws in again
    b.cap(f'l{i}bR', P[1], P[2], .018, .022, .010); T_ = P[2] - P[1]; b.ell(f'l{i}bR', lerp(P[1], P[2], .64), [.032, .110, .031], .016, align(T_)); T = P[3] - P[2]
    for k_, r_ in enumerate((.024, .021, .020)): b.cap(f'l{i}cR', P[2] + T * (k_ / 3 + .06), P[2] + T * ((k_ + 1) / 3 - .04), r_ * .80, r_, .005)
K.freeze()
# ------------------------------------------------------------------ eyes: as round as they go, he does not want to miss anything
EY_ = [(-.98, -.12), (-.68, .44), (-.04, .72), (.60, .62), (1.00, .14), (.92, -.38), (.50, -.76), (-.10, -.86), (-.66, -.67), (-.91, -.40)]
K.decal(q_(.156, .000, .150), (.50, .03, .86), .116 * U, EY_, 4, .010, dict(top='#0c8068', low='#d8ff8a', pupil='#14081e', lash='#2a0830', slit=.46, tall=.50, iris=(.02, -.09, 1.02), edge=.030, glow=.14))
borrow(G_, 'leaf_05', 'soft_eye'); hero.eye_paint = soft_eye; eyes0 = K._eyes; borrow(G_, 'leaf_05', 'eyes'); K._eyes = eyes
borrow(G_, 'leaf_05', 'mesh', 'tube', 'egg', 'thorn', 'blade', 'bristle', 'saw', change={'saw': [('== 0, 1.13, .90)', '== 0, 1.02, .98)')], 'bristle': [('r = .0022', 'r = .0015')]})
# ------------------------------------------------------------------ stubs for jaws, elbowed feelers with a button at the end
K.pair('pin', 'head', h(*q_(.095, -.150, .115)))
tube([h(*q_(.078, -.150, .100)), h(*q_(.124, -.190, .160)), h(*q_(.132, -.236, .196)), h(*q_(.104, -.278, .218)), h(*q_(.060, -.300, .230))], [.026, .031, .027, .019, .003], 'jaw', 'pinR', 20, 12, True, .03, 1., (0, 1, 0), .80)
for x, y, z in ((.112, -.236, .200), (.092, -.268, .214)): tube([h(*q_(x + .006, y, z)), h(*q_(x - .012, y - .004, z + .004)), h(*q_(x - .026, y - .010, z + .006))], [.010, .007, .001], 'tooth', 'pinR', 5, 7, True)
K.pair('ana', 'head', h(*q_(.052, .060, .175))); F0 = K.hit(h(*q_(.052, .060, .05)), V(0, 0, 1), .5)[0]; F1 = V(.135, .985, .520); K.pair('anb', 'ana', F1); egg(F0, V(.024, .024, .018), 'feeler', 'anaR', True, (0, 0, 1), 7, 10)
tube([F0 - V(0, 0, .01), F0 + V(.014, .080, .050), lerp(F0, F1, .62) + V(.004, .012, .030), F1], [.0125, .0115, .0120, .0155], 'feeler', 'anaR', 16, 8, True)
F2 = F1 + V(.120, .010, .140); tube([F1, F1 + V(.045, .030, .040), F1 + V(.090, .028, .095), F2], [.0130, .0115, .0120, .0150], 'feeler', 'anbR', 14, 8, True); egg(F2 + V(.010, -.002, .014), V(.027, .036, .027), 'feeler', 'anbR', True, F2 - F1, 9, 12)
# ------------------------------------------------------------------ two tiny claws on every foot
for i, P in enumerate(LEG):
    for sg in (-1, 1): f_ = unit(V(P[3][0], 0, P[3][2] - .06)); q = np.cross(f_, V(0, 1, 0)) * sg; tube([P[3] - f_ * .004, P[3] + f_ * .022 + q * .012 + V(0, .002, 0), P[3] + f_ * .046 + q * .024 + V(0, -.022, 0)], [.012, .0085, .0015], 'claw', f'l{i}cR', 6, 6, True)
# ------------------------------------------------------------------ the scrap: half a leaf, cut in one long bow. It stands in the air
TI = np.radians(9); BO, BU, BN, BL, BW = V(-.030, .835, -.120), V(0, np.cos(TI), -np.sin(TI)), V(0, np.sin(TI), np.cos(TI)), 1.16, .60; B('veil0', 'chest', BO)
wid = lambda t: BW * np.interp(t, [0, .05, .14, .28, .42, .60, .76, .88, .96, 1.], [.0, .42, .78, .97, 1., .90, .66, .36, .10, .0]); CUTS = [(-1.46, .50, 1.20), (.30, 1.36, .66), (.62, .32, .110), (.60, .52, .080)]
stretch(G_, 'leaf_05', 'gx, gy = np.meshgrid', 'MR = np.array(')
MR = np.array([sail(np.zeros(1), np.array([y]))[0] for y in np.linspace(.0, BL * .78, 14)]); tube(MR, [.020, .017, .014, .011, .008], 'stem', 'veil0', 24, 7, False)
q = np.linspace(pi / 2 - .25, pi / 2 - .25 - 2 * pi * 1.45, 30); RW = np.interp(np.arange(30), [0, 29], [.092, .084])   # the stalk has hold of him
tube(np.vstack([catmull([BO + BU * .02, BO + V(.012, -.090, .006), V(.004, WC[1] + .175, -.135), V(.012, WC[1] + .115, -.138)], 14), np.c_[WC[0] + np.cos(q) * RW * .92, WC[1] + np.sin(q) * RW, np.linspace(-.142, -.186, 30)], catmull([V(.090, .500, -.192), V(.135, .530, -.190), V(.165, .570, -.170), V(.160, .604, -.150), V(.136, .598, -.146)], 10)]), [.021, .018, .017, .016, .015, .014, .012, .010, .006], 'stem', 'chest', 0, 8, False)
for sx, sy, l in ((.10, .02, .15), (-.13, .06, .12)): blade([(BO + V(0, -.030, .0), (sx * 6, .55, .25), (0, .4, 1.), l, l * .30)], 'leafg', 'veil0', 7)   # two small leaves where the stalk begins
for i in range(5): t = (i + .5) / 5; f = i * 2.4; egg(BO + V(.10 + np.sin(f) * .10, -.02 - .26 * t, .02 + np.cos(f) * .09), V(.7, 1.5, .7) * np.interp(t, [0, 1], [.011, .006]), 'seed', 'veil0', False, (0, 1, 0), 5, 7)
# ------------------------------------------------------------------ the bits he cut out stay up as well
for i, (o, r, nn) in enumerate(((V(.660, 1.150, .180), .078, (.35, .35, .85)), (V(.735, .930, .330), .052, (.55, .60, .55)))): B(f'orb{i}', 'chest', o); saw(o, nn, r, f'orb{i}', i * .7)
# ------------------------------------------------------------------ the garden begins with three guests
def gas(a, f_): return K.hit(GC, V(np.sin(a) * np.cos(f_), np.cos(a) * np.cos(f_), np.sin(f_)), .5)
for a, f_, s_ in ((.22, .12, .92), (-.04, .30, .66), (.10, -.18, .56)): p, n = gas(a, f_); u_ = unit(n + V(.10, .5, -.05)); t_ = p + u_ * .080 * s_; egg(p, V(.030, .022, .030) * s_, 'fung', 'tail1', False, n, 6, 9, None, .35); tube([p, lerp(p, t_, .55) + V(.005, 0, .003), t_], [.014 * s_, .010 * s_, .011 * s_], 'fung', 'tail1', 7, 8, False); egg(t_ + u_ * .003, V(.040, .032, .040) * s_, 'cap', 'tail1', False, u_, 9, 13, [.55, .98, 1., .93, .74, .45])
# ------------------------------------------------------------------ golden fluff
BR = {}
def fluff(m, o, ds, d, l0, l1, bone, far=.5, skip=lambda p: False):
    for k in range(m):
        r = K.hit(o() if callable(o) else o, ds(), far)
        if r is None or skip(r[0]) or r[0][0] < .001: continue
        bristle(r[0], r[1], d, rr.uniform(l0, l1), bone)
sph = lambda x0=0.: unit(V(abs(rr.normal()) + x0, rr.normal(), rr.normal())); eyc = h(*q_(.156, 0, .150)); far_eye = lambda p: np.linalg.norm((p - eyc) * V(1, 1, .8)) < .135 or (p[2] > K.hc[2] + .12 and p[1] < K.hc[1] - .03)
fluff(980, h(0, .02, -.02), sph, (.1, .1, -1.), .026, .046, 'head', .5, far_eye); fluff(620, V(0, .49, .04), sph, (0, -.4, -1.), .030, .055, 'chest', .4); fluff(820, GC, sph, (0, -.25, -1.), .020, .036, 'tail1', .5, lambda p: p[2] > -.24 or unit((p - GC) / GR) @ unit(V(1., -.04, .04)) > .86)
for i, P in enumerate(LEG):
    for j, m in ((0, 44), (1, 56), (2, 16)):
        for k in range(m): t = (k + rr.uniform(.1, .9)) / m; T = unit(P[j + 1] - P[j]); u_ = unit(np.cross(T, V(0, 0, 1.))); w_ = np.cross(T, u_); f = rr.uniform(0, 6.28); p, n = K.hit(lerp(P[j], P[j + 1], t), u_ * np.cos(f) + w_ * np.sin(f), .12); bristle(p, n, T, rr.uniform(.014, .028), f'l{i}' + 'abc'[j] + 'R')
for (bone, mir), L in BR.items(): o = np.cumsum([0] + [4] * len(L)); mesh(np.vstack([z[0] for z in L]), np.vstack([z[1] + a for z, a in zip(L, o)]), np.tile([0, 0, 0, 1.], len(L)), np.zeros(4 * len(L)), 'hair', bone, mir)
# ------------------------------------------------------------------ paint: cinnamon, a lighter face, one round window with a lamp behind it
borrow(G_, 'leaf_05', 'hq', 'm_face', 'm_eye', 'm_groove', 'rG', 'm_joint', 'PANE', change={'m_face': [('V(0, -.09, .16)) / V(.24, .16, .16)', 'V(0, -.10, .15)) / V(.25, .13, .16)'), ('* .60', '* .50'), ("'#e8446a'", "'#ff9a5c'")],
    'm_eye': [("'#5e0f40'", "'#4a1a30'")], 'm_groove': [("'#3a0a3c'", "'#64243a'"), ('* .7', '* .5')], 'm_joint': [('.062, .034', '.044, .026'), ('.85', '.70')]})
def m_clyp(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.160, .175)) / np.c_[.074 + .9 * (a[:, 1] + .160), 0 * a[:, 0] + .040, 0 * a[:, 0] + .07], axis=1); return smooth(1.16, .84, d) * .7, mix(X('#a84e32'), X('#d88a48'), smooth(.0, .9, N[:, 1] + .4)), 0.
def m_back(A, N, q, P):   # the round back: cinnamon with darker rings, like the skin of a chestnut
    r = rG(P); g = noise3(P * V(1, 1.6, 1), 6., 3); ang = np.arccos(np.clip(rG(A) @ PANE, -1, 1)); u = np.clip(.50 + .42 * r[:, 1] + .5 * (g - .5), 0, 1); w = smooth(.10, .0, np.abs(((P[:, 2] - GC[2]) / GR[2] * 2.6 + .1 * r[:, 1]) % 1 - .5) - .02); c = mix(ramp(['#ffb05a', '#d8743a', '#b04a2e', '#7c2c30'], u), X('#5a1c30'), w * .55); gl = np.exp(-((ang - .45) / .36) ** 2) * (ang > .1); thin = (1 - w) * smooth(.55, -.55, r[:, 1]) * (.6 + .8 * g); return inG(P) * (P[:, 2] < -.225) * 1., mix(c, X('#ffc04a'), np.clip(gl * .60 + thin * .30, 0, 1)), .55 * gl + .26 * thin   # the first garden shines warm through the stretched skin between the rings
def m_pane(A, N, q, P): return smooth(np.cos(np.radians(27)), np.cos(np.radians(24)), rG(A) @ PANE) * inG(P) * (P[:, 2] < -.225), '#4a1238', 0.
def m_rim(A, N, q, P): d = np.degrees(np.arccos(np.clip(rG(A) @ PANE, -1, 1))); return smooth(3.0, 1.2, np.abs(d - 28.)) * inG(P) * (P[:, 2] < -.225), '#ffd46a', .7
K.coat('#c4623a', '#9a3f30', '#64243a', 'bare', .05, 1., tone=.30, gap=.3, nose=None, bellyw=.45, legs='#8a3440', marks=[m_face, m_clyp, m_groove, m_joint, m_eye, m_back, m_pane, m_rim], rough=.60)
skin0, pal0 = K._skin, K._pal; borrow(G_, 'leaf_05', 'skin', 'pal', change={'skin': [('< -.47', '< -.225')]})
K._skin, K._pal = skin, pal; K.shade = (.56, .55, .48); K.alive = .06
# ------------------------------------------------------------------ pose: chin up. The front feet have been walking on air for a while
K.pose = dict(chest=[-.13, 0, .02], head=[-.02, .10, .12], tail0=[.10, .06, 0], veil0=[.10, .20, -.10], l0aR=[-.72, 0, .10], l0bR=[.25, 0, 0], l0aL=[-.36, 0, -.08], l0bL=[-.15, 0, 0], l2aR=[.13, 0, 0], l2aL=[.13, 0, 0], l1aR=[.13, 0, -.02], l1aL=[.13, 0, -.02], anaR=[0, 0, -.10], anaL=[-.10, 0, .16], root=[0, .06, 0])
from wonder import wonder
wonder(K, sky='grove', window=[m_pane], colors=['#2a0f4a', '#f08a2e', '#b8ffd0'], heart=tuple(GC), into='light', flow=[('banner', .30)], trace='blossoms', power='banner', reach=.22)
K.save(res=.0048, tris=22000, head_tex=2.4)
