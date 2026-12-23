"""ELECTRIC 3, stage 2. CERVISPARK, the beetle that could not wait.
Power: a small crooked spark between two pincers that do not match. It always leans to the short one and falls out when it sneezes.
ONE IDEA: it climbed out of the oak a year too early. The shell is still soft as wax, the violet of the bark comes in from the middle, and the light of the grub shines through wherever it has not hardened yet.
CLEAR MARK of the family: the oak leaf with a vein of lightning. The grub wears one, here a handful sticks out of crumpled wings, the grown one carries ninety-one.
Real animal behind it: a freshly hatched stag beetle. For days it is pale and soft, its wing cases stand open like a coat with the wrong buttons, and the wings hang out until they are dry.
OUTLINE: low on six root legs, one wing case up, one half shut, one big pincer, one stump. COLOUR: wax and amber at the edges, violet in the middle, cyan only where the spark is."""
import os; os.environ['STAGE'] = '2'
import sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
from fairykit import borrow
from eyes import alive
G_ = globals(); GP = 'electric_03'; GLOW = '#8a7fd0'
borrow(G_, GP, '_ray', 'owner'); _ray = njit(fastmath=True)(_ray); owner = njit(parallel=True, fastmath=True)(owner)
K = Beast('electric_03_s2'); b = K.b; B = b.bone; UP = V(0, 1, 0); K.shade = (.74, .70, .90)
K.pal('horn', ['#3a2220', '#7a4a24', '#c9964a', '#f6e2ac'], rough=.55); K.pal('root', ['#33244c', '#6a4350', '#b0763c', '#eac184'], rough=.62); K.pal('stalk', ['#4a3048', '#8a5a48', '#c0905a'], rough=.6); K.pal('comb', ['#8a5a34', '#dba85a', '#4fe6ff'], glow=(0, .50), rough=.55); K.pal('bolt', ['#ffffff']); K.pal('oak', ['#ffffff']); K.pal('ball', ['#ffffff'])
K.pal('core', ['#d6fbff', '#f6ffff', '#f6ffff'], glow=1.); K.pal('halo', ['#9ff0ff', '#2fb8ff', '#2a4fe0'], glow=.85); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
# ------------------------------------------------------------ body: low, round, soft. Big head, short collar, a belly of four rolls (the grub had ten)
K.bug(head=((0, .545, .385), (.150, .125, .130), 4), thorax=((0, .440, .110), (.200, .150, .175), 8), abdomen=[((0, .430, -.120), (.222, .168, .150), 6), ((0, .425, -.290), (.222, .170, .140), 0), ((0, .410, -.445), (.186, .146, .118), -6), ((0, .390, -.560), (.118, .098, .086), -12)], legs=[], H=.43, neck=.115, k=.03)
b.cap('tail0', V(0, .435, -.02), V(0, .43, -.20), .150, .165, .03); b.cap('tail1', V(0, .43, -.20), V(0, .42, -.37), .165, .150, .03); b.cap('tail2', V(0, .42, -.36), V(0, .40, -.51), .140, .085, .03); GR['body'] = list(range(len(b.p))); H = K.H; h = K.h; c, e = K._c, K._e; K.nz = .30; K.nos = []
i0 = len(b.p); b.ell('chest', V(0, .505, .110), V(.215, .092, .165), .05, rot(10))  # collar with a lobed edge, an oak leaf in the making
for x, y, z, r in ((.150, .500, .240, .060), (.218, .480, .150, .066), (.226, .470, .040, .062), (.150, .515, -.030, .056)): b.ell('chest', V(x, y, z), V(r, r * .62, r), .014, rot(8, 0, -24))
mark('shield', i0)
# ------------------------------------------------------------ head: the golden capsule of the grub, now with a ridge, a brow and a short wedge of a mouth
i0 = len(b.p); e('head', (0, .040, -.010), (.350, .310, .320), .05); e('head', (.200, -.095, .110), (.180, .170, .180), .07); e('head', (0, -.105, .255), (.165, .110, .135), .06); e('head', (0, -.150, .330), (.105, .042, .070), .03); e('jaw', (0, -.205, .235), (.100, .045, .110), .03)
c('head', (0, .305, -.120), (.200, .300, -.130), .046, .048, .05); c('head', (.200, .300, -.130), (.375, .205, -.150), .048, .034, .05); c('head', (.375, .205, -.150), (.455, .230, -.215), .032, .012, .02); c('head', (0, .0, .330), (0, .24, .10), .024, .040, .06)
EY, ER = V(.222, .015, .215), .1300; LK = ER / .092; D0 = unit(V(.48, .02, .88)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0); borrow(G_, GP, 'onball', 'lid')
c('head', (.050, .105, .315), (.170, .165, .300), .024, .030, .06); c('head', (.170, .165, .300), (.330, .185, .170), .030, .024, .06)
b.cut('head', h(*(EY + D0 * .085)), V(.118, .108, .070) * H, .022 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
lid([(-.083, .012), (-.048, .043), (-.004, .063), (.044, .062), (.086, .030)], .0165, 1.03, .012); lid([(-.083, -.018), (-.045, -.050), (.004, -.063), (.050, -.053), (.086, -.018)], .0145, 1.02, .012)
e('head', (.205, -.140, .225), (.100, .085, .100), .05); mark('head', i0)
# ------------------------------------------------------------ six short legs: roots that have not found their length yet
LEG = [[V(.115, .400, .215), V(.285, .455, .335), V(.350, .235, .455)], [V(.150, .385, .080), V(.375, .455, .085), V(.480, .215, .110)], [V(.145, .385, -.060), V(.355, .450, -.170), V(.455, .215, -.300)]]; TIP = [V(.385, .062, .530), V(.545, .062, .135), V(.530, .062, -.400)]; i0 = len(b.p)
for i in range(3):
    A_, B_, C_ = LEG[i]; T_ = TIP[i]; par = 'chest'
    for q, p in zip('abc', (A_, B_, C_)): K.pair(f'l{i}{q}', par, p); par = f'l{i}{q}'
    b.ell('chest', A_, V(.066, .062, .062), .035); d = unit(B_ - A_); s_ = unit(np.cross(d, V(0, .3, 1))); w = lambda P0, P1, a, n: [lerp(P0, P1, t) + s_ * a * np.sin(np.pi * t * 2 + i) * np.sin(np.pi * t) for t in np.linspace(0, 1, n)]
    for bn_, P0, P1, r0, r1, a in ((f'l{i}aR', A_, B_, .044, .038, .012), (f'l{i}bR', B_, C_, .038, .027, .014), (f'l{i}cR', C_, T_, .027, .017, .009)):
        Q = w(P0, P1, a, 6); R = np.linspace(r0, r1, 6) * (1 + .09 * np.sin(np.arange(6) * 2.1 + i))
        for j in range(5): b.cap(bn_, Q[j], Q[j + 1], R[j], R[j + 1], .012)
    b.ell(f'l{i}bR', B_, V(.045, .043, .044), .02); b.ell(f'l{i}bR', C_, V(.033, .032, .032), .02)
mark('legs', i0)
# ------------------------------------------------------------ wing cases: two soft shells on a hinge. In rest both stand open the same way, the pose spoils it
E0, Ed, EL = V(.088, .572, -.030), unit(V(.34, .62, -.72)), .60; K.pair('ec', 'chest', E0); En = unit(V(.20, 1., .40)); En = unit(En - Ed * (En @ Ed)); Eq = np.cross(En, Ed); Eq = Eq * np.sign(Eq[0]); EF = np.stack([Ed, Eq, En], 1); ec = lambda t, w, n=0.: E0 + Ed * (t * EL) + Eq * w + En * n; i0 = len(b.p)
b.ell('ecR', ec(.03, .0, .0), V(.075, .055, .042), .03, EF); b.ell('ecR', ec(.48, .015, .0), V(.300, .150, .078), .03, EF)
for t, w, l, r_ in ((.84, -.070, .13, .026), (.88, -.010, .19, .030), (.86, .060, .15, .028), (.78, .110, .16, .022)): a_, c_ = ec(t, w, -.004), ec(t + l, w * 1.05, .010); b.cap('ecR', a_, c_, r_, .008, .02)  # soft scallops where the old one has broken wood
b.cut('ecR', ec(.50, .015, -.060), V(.285, .128, .086), .012, EF); mark('case', i0)
K.my = lambda P: np.full(len(P), K.hc[1] - .180 * H); K.mz = (.18, .50); K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.075 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("RI, PU = 44., 15.", "RI, PU = 74., 31."), ("rough=.16", "rough=.5"), ("g = unit(V(.30 * m, -.05, .94))", "g = unit(V(.34 * m, .02, .94))")]})
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for i, n in enumerate(('body', 'shield', 'head', 'legs', 'case')): LAB[GR[n]] = i
# ------------------------------------------------------------ pincers: one is nearly there, the other has only begun
K.pair('pin', 'head', h(.215, -.140, .250)); hh = lambda Q: [h(*q) for q in Q]
K.hard2(hh([(.170, -.130, .190), (.300, -.165, .370), (.500, -.070, .520), (.625, .160, .600), (.625, .440, .640), (.500, .680, .650), (.300, .800, .630)]), np.array([.098, .106, .096, .080, .062, .042, .004]) * H, 'horn', 'pinR', False, n=40, seg=14)
K.hard2(hh([(.625, .270, .615), (.520, .345, .640), (.435, .400, .645), (.385, .480, .635)]), np.array([.060, .046, .028, .003]) * H, 'horn', 'pinR', False, n=14, seg=11); K.hard2(hh([(.545, .610, .650), (.590, .715, .640), (.600, .810, .615)]), np.array([.040, .026, .003]) * H, 'horn', 'pinR', False, n=10, seg=9)
K.hard2(hh([(-.170, -.130, .190), (-.275, -.160, .350), (-.390, -.090, .460), (-.440, .035, .520), (-.400, .150, .550), (-.310, .215, .550)]), np.array([.090, .094, .080, .062, .040, .004]) * H, 'horn', 'pinL', False, n=26, seg=13); K.hard2(hh([(-.435, .020, .515), (-.350, .055, .550), (-.300, .095, .560)]), np.array([.040, .026, .003]) * H, 'horn', 'pinL', False, n=8, seg=9)
# feelers: one listens, the other one hangs
for sg, Q in ((1, [(.300, .080, .180), (.470, .210, .150), (.620, .340, .150), (.740, .430, .200)]), (-1, [(-.300, .080, .180), (-.480, .150, .170), (-.650, .130, .210), (-.780, .030, .270)])):
    K.hard2(hh(Q), np.array([.022, .018, .018, .024]) * H, 'stalk', 'head', False, n=16, seg=8); p0, d = V(*Q[-1]), unit(V(*Q[-1]) - V(*Q[-2]))
    for i in range(3): q = p0 + d * (.012 + .050 * i); K.hard2([h(*q), h(*(q + V(.028 * sg, -.050, .040))), h(*(q + V(.050 * sg, -.112 - .012 * i, .076)))], np.array([.018, .030, .015]) * H, 'comb', 'head', False, n=8, seg=8)
for i in range(3):  # three root toes on every foot, one spur on the shin
    A_, B_, C_ = LEG[i]; T_ = TIP[i]; d = unit(T_ - C_); s_ = unit(np.cross(d, V(0, .2, 1) if i else V(1, .2, 0))); f_ = unit(V(d[0], 0, d[2]) + V(.2, 0, .1 - .2 * (i == 2)))
    for g, l in ((1, 1.), (-.1, 1.2), (-1, .9)): K.hard2([T_ - d * .016, T_ + d * .018 + s_ * g * .014, T_ + d * .036 + s_ * g * .030 * l + f_ * .022 * l, T_ + d * .050 + s_ * g * .040 * l + f_ * .056 * l], [.0165, .0140, .0090, .0010], 'root', f'l{i}cR', n=11, seg=8)
    q = lerp(B_, C_, .62); o_ = unit(V(.5, .1, 0) + V(0, 0, .5 - .5 * i)); d2 = unit(C_ - B_); K.hard2([q, q + o_ * .040 + d2 * .014, q + o_ * .056 + d2 * .046], [.0150, .0100, .0008], 'root', f'l{i}bR', n=9, seg=8)
# ------------------------------------------------------------ crumpled wings: short lightning with a handful of leaves, still folded from the way out
borrow(G_, GP, 'jag', 'crosses', 'GAP_', 'fork', 'oakleaf', 'strike', 'lightning'); K.pair('wa', 'chest', (.070, .560, -.060)); W0 = V(.066, .566, -.070); W1 = unit(V(.60, .40, -.68)); WN = unit(V(-.10, .85, .45)); WN = unit(WN - W1 * (WN @ W1)); W2 = np.cross(WN, W1); W2 = W2 * np.sign(W2[1] - W2[0])
WQ = lambda q: W0 + W1 * q[:, :1] + W2 * q[:, 1:2] + WN * (.030 * np.sin(q[:, 0] * 15) + .034 * np.sin(q[:, 1] * 13 + q[:, 0] * 6))[:, None]
VE = []; g_ = np.random.default_rng(26); GAP_[0] = .036
for a, l, r_ in ((4, .66, .0125), (36, .54, .0105), (-30, .50, .0095)): a = np.radians(a); fork(V(np.cos(a), np.sin(a)) * .04, V(np.cos(a), np.sin(a)), l, r_, 1, g_, VE)
ANCH = []
for P, R in VE: Q = WQ(np.asarray(P)[:, :2]); K.hard2(jag(list(Q), 3), np.interp(np.linspace(0, 1, 8), np.linspace(0, 1, len(R)), R), 'bolt', 'waR', n=20, seg=5); T_ = unit3(np.gradient(Q, axis=0)); ANCH.append((Q[-1], T_[-1], 0)); ANCH.append((Q[len(Q) // 2], T_[len(Q) // 2], 1))
got = []
for Q, T_, sd in sorted(ANCH, key=lambda q: q[2]):
    L_ = .125 * g_.uniform(.85, 1.15); d = unit(T_ + W2 * sd * g_.choice([-1, 1]) * .9 + V(0, g_.uniform(-.1, .35), 0)); ce = Q + d * L_ * .5
    if len(got) == 6 or np.linalg.norm(Q - W0) < .26 or any(np.linalg.norm(ce - c2) < .095 for c2 in got): continue
    got.append(ce); oakleaf(Q - d * .004, d, unit(WN + V(g_.uniform(-.4, .4), 0, .3)), L_, 'waR', True, 13)
print('leaves', len(got) * 2)
# ------------------------------------------------------------ the crooked spark
BC = h(.030, .330, .640); BR = .118 * H; b.bone('orb1', 'head', BC); th_ = np.linspace(-np.pi / 2, np.pi / 2, 13); v = np.array([V(np.cos(a) * np.cos(q), np.sin(a), np.cos(a) * np.sin(q)) for a in th_ for q in np.arange(20) / 20 * 6.2832]); f = np.array([t for i in range(12) for j in range(20) for t in ([i * 20 + j, (i + 1) * 20 + j, i * 20 + (j + 1) % 20], [i * 20 + (j + 1) % 20, (i + 1) * 20 + j, (i + 1) * 20 + (j + 1) % 20])]); w = v[f[len(f) // 2]]; f = f if np.cross(w[1] - w[0], w[2] - w[0]) @ w.mean(0) > 0 else f[:, ::-1]; v = v * V(1.12, .92, 1.) @ rot(0, 0, 20).T
K.parts.append(((BC + v * BR, f, np.c_[np.full(len(v), 2 * K.T('ball') + .5), np.zeros(len(v))]), 8, 'orb1', False)); LIT = [BC + v * BR]
for sd, (q, rad, br) in enumerate((((.385, .480, .635), .0070, 1), ((.300, .800, .630), .0062, 1), ((-.310, .215, .550), .0088, 2))): q = h(*q); d = unit(BC - q); s_ = strike(q, BC - d * BR * .8, UP * .012, .075, rad, 620 + sd, br, 0, (.6, .7)); lightning(s_, 'head'); LIT.append(s_[0][0])
for i, d in enumerate((V(-.5, -.9, .3), V(.7, -.6, .4))): d = unit(d); lightning(strike(BC + d * BR * .9, BC + d * BR * 2.1, (0, 0, 0), .13, .0040, 640 + i, 1, 0, (1., .08)), 'orb1')
LTR = cKDTree(np.vstack(LIT))
# ------------------------------------------------------------ paint: wax at the edges, violet from the middle, light from inside
CY = hexc('#4fe6ff'); SI = []; GAP_[0] = .016; fork(np.array([.03, .010]), [1., .02], .46, .0046, 2, np.random.default_rng(14), SI); ip = lambda P, m=160: np.c_[[np.interp(np.linspace(0, len(P) - 1, m), np.arange(len(P)), np.asarray(P)[:, k]) for k in (0, 1)]].T
IT = cKDTree(np.vstack([ip(P) for P, _ in SI])); IW = np.concatenate([np.interp(np.linspace(0, len(R) - 1, 160), np.arange(len(R)), R) for _, R in SI]); SOFT = ['#f8e6c4', '#eebf86', '#c97f6e', '#7d4a86', '#3f2a68', '#2a1c4c']
K.coat('#e8d8d0', '#b9a5cc', '#fff0dc', 'slick', .05, nose=None, mouthc='#2a1420', rough=.6); skin0 = K._skin
def skin(P, N):
    c0, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2, n3 = noise3(P, 7., 4) - .5, noise3(P, 30., 3) - .5, noise3(P, 80., 2) - .5; Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; ao = np.clip(field(BASE, A + Nm * .035) / .035, 0, 1); em = np.zeros((len(P), 3)); up = np.clip(N[:, 1] * .5 + .5, 0, 1)
    # belly: the skin of the grub, the light still goes round in it
    li = np.clip(.14 + .30 * N[:, 1] + .46 * ao + .26 * n1 + .05 * n2, 0, 1); c_ = ramp(['#4a3a7e', '#8670b4', '#c4aecb', '#ecdccf', '#fff3df'], li); hm = .0010 * n2 + .0006 * n3; ro = np.full(len(P), .62)
    bd = lb == 0; fold = bd * smooth(.80, .25, ao) * smooth(.05, -.10, P[:, 2]); wm = bd * np.exp(-(np.linalg.norm((P - V(0, .50, -.22)) / V(.26, .20, .26), axis=1)) ** 3); c_ = mix(c_, hexc('#6fa8ff'), wm * .30); c_ = mix(c_, hexc('#7fe6ff'), fold * .70); em = em + hexc('#4a8cff') * (wm * .16)[:, None] + CY * (fold * .40)[:, None]
    for z_, y_ in ((-.120, .400), (-.290, .395), (-.440, .385)): p_ = V(.215 if z_ > -.4 else .180, y_, z_); dd = np.linalg.norm(A - p_, axis=1) - .012; m = bd * smooth(.012, .006, dd); rg = bd * np.exp(-((dd - .014) / .006) ** 2); c_ = mix(c_, hexc('#7a4a3a'), rg * .7); c_ = mix(c_, hexc('#ffc060'), m); em = mix(em, hexc('#ffa030') * .55, m); hm = hm + .003 * rg
    gr = noise3(np.c_[P[:, 0] * 30, P[:, 1] * 9, P[:, 2] * 6], 1., 3) - .5
    # collar: violet in the middle, amber and wax at the lobes
    z = lb == 1; r = np.hypot(A[:, 0] / .235, (P[:, 2] - .10) / .200); k = np.clip(1.12 - r * .92 + .55 * n1 + .20 * gr, 0, 1) * np.clip(.55 + .6 * up, 0, 1); cc = ramp(SOFT, k) * (.72 + .40 * ao)[:, None] * (1 + .45 * gr)[:, None]; c_ = np.where(z[:, None], cc, c_); hm = np.where(z, .0014 * gr + .0008 * n2, hm); ro = np.where(z, .55, ro); em = np.where(z[:, None], hexc('#ff9a50') * (.05 * smooth(.45, .1, k))[:, None], em)
    # head: the golden capsule darkens from the ridge
    z = lb == 2; g2 = noise3(np.c_[q[:, 0] * 18, q[:, 1] * 4, q[:, 2] * 5], 1., 3) - .5; k = np.clip(.10 + 1.5 * (q[:, 1] - .02) - .9 * np.clip(q[:, 2] - .1, 0, 1) + .55 * n1 + .30 * g2, 0, 1); hc = ramp(['#e9b765', '#c98544', '#8a4a5e', '#50327a', '#2f2056'], k) * (.62 + .30 * up + .22 * ao)[:, None] * (1 + .40 * g2)[:, None]; sd_ = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; hc = hc * (1 - .62 * np.exp(-np.clip(sd_, 0, None) / .018))[:, None]; hc = mix(hc, hexc('#3a2040'), np.exp(-(np.clip(sd_ - .01, 0, None) / .05) ** 2) * .38); mz = smooth(-.10, -.18, q[:, 1]) * smooth(.24, .36, q[:, 2]); hc = mix(hc, hexc('#4a2320'), mz * .50); c_ = np.where(z[:, None], hc, c_); em = np.where(z[:, None], 0., em); hm = np.where(z, .0014 * g2, hm); ro = np.where(z, .54, ro)
    # legs: young roots, pale at the feet
    z = lb == 3; bk = noise3(np.c_[P[:, 0] * 30, P[:, 1] * 8, P[:, 2] * 30], 1., 3) - .5; k = np.clip(smooth(.03, .44, P[:, 1]) * 1.02 + .35 * bk + .3 * n1, 0, 1); lc = ramp(['#f0cf96', '#c98f4a', '#8a5450', '#55386e', '#2c1f4a'], k) * (.62 + .34 * up + .18 * ao)[:, None] * (1 + .6 * bk)[:, None]; c_ = np.where(z[:, None], lc, c_); em = np.where(z[:, None], 0., em); hm = np.where(z, .0030 * bk, hm); ro = np.where(z, .66, ro)
    # wing cases: soft horn. Veins of light run through it, the edge is still see-through wax
    z = lb == 4; r = A - E0; w = r @ Eq; t = (r @ Ed) / EL; dn = r @ En; ins = smooth(-.10, -.45, Nm @ En) * smooth(1.10, .96, np.hypot((t - .50) * EL / .285, (w - .015) / .128)); g3 = noise3(np.c_[w * 60, t * 5., dn * 20], 1., 3) - .5; rm_ = np.hypot((t - .40) / .62, (w - .015) / .165); k = np.clip(1.10 - rm_ * .95 + .5 * n1 + .25 * g3, 0, 1); oc = ramp(SOFT, k) * (.70 + .22 * up + .20 * ao)[:, None] * (1 + .55 * g3)[:, None]; ic = ramp(['#7a4a78', '#d08a6a', '#f3c88c', '#ffe9c0'], np.clip(.75 - .5 * rm_ + .4 * n1 + .25 * np.sin(rm_ * 42), 0, 1)); cc = mix(oc, ic, ins); c_ = np.where(z[:, None], cc, c_); em = np.where(z[:, None], hexc('#ff9a50') * (.07 * smooth(.40, .05, k))[:, None], em); hm = np.where(z, .0016 * g3 * (1 - ins), hm); ro = np.where(z, .56, ro)
    d, j = IT.query(np.c_[t * EL, w], workers=-1); a = z * smooth(1.2, .7, d / IW[j]); g = z * np.exp(-np.clip(d - IW[j], 0, None) / .016); c_ = mix(c_, hexc('#4f86e0'), g * .55 * (1 - a)); c_ = mix(c_, hexc('#d8fcff'), a * .92); em = em + CY * (g * .15)[:, None]; em = mix(em, hexc('#9ff2ff') * .75, a)
    dl = LTR.query(P, workers=-1)[0]; lt = np.exp(-(dl / .075) ** 1.3) * (1 - .4 * (lb == 2)); c_ = mix(c_, hexc('#a8eaff'), lt * .28); em = em + hexc('#2fa8ff') * (lt * .20)[:, None]; return c_, hm, np.clip(ro, .3, 1.), em
K._skin = skin; _pal0 = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['oak']: n = noise3(P, 14., 3) - .5; f = np.abs(((t * 5.2 - x * .9) % 1) - .5) * 2; vn = np.maximum(smooth(.16, .02, x), smooth(.80, .97, f) * (x < .8) * .8); c_ = ramp(['#ffd97a', '#f29a3f', '#d9583f', '#9a3a8a'], np.clip(.05 + .75 * t + .4 * n + .20 * x, 0, 1)); c_ = mix(c_, hexc('#d6fbff'), vn * .80); return c_, .001 * vn, np.full(len(P), .75), c_ * .14 + CY * (vn * .50)[:, None]
    if p is K.pals['bolt']: k = smooth(.05, .70, np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - W0, axis=1)); c_ = mix(hexc('#f0ffff'), mix(CY, hexc('#6a7cff'), smooth(.4, 1., k)), smooth(.0, .5, k)); return c_, np.zeros(len(P)), np.full(len(P), .5), c_ * (.92 - .45 * k)[:, None]
    if p is K.pals['ball']: u_ = unit3(P - BC); w1, w2 = noise3(u_ * 1.7 + 4, 1.3, 3) - .5, noise3(u_ * 3.1 + 11, 1.3, 3) - .5; fl_ = np.maximum(smooth(.085, .012, np.abs(w1)), .75 * smooth(.055, .010, np.abs(w2))); c_ = mix(mix(hexc('#2466ff'), hexc('#4fd8ff'), smooth(-.25, .30, w1)), hexc('#f8ffff'), fl_); return c_, np.zeros(len(P)), np.full(len(P), .5), c_ * (.72 + .28 * fl_)[:, None]
    return _pal0(p, t, x, P, N, wob)
K._pal = palpaint
# ------------------------------------------------------------ pose: one case up, one stuck half way, one foot lifted, the head tilted under the heavy pincer
K.pose = dict(chest=[0, 0, 0], head=[-.04, .16, -.16], jaw=[.06, 0, 0], tail0=[.03, .04, 0], tail1=[.04, .06, 0], tail2=[.05, .06, 0], tail3=[.06, .06, 0], ecR=[.12, -.30, -.10], ecL=[-.44, -.10, .22], waR=[.02, -.12, 0], waL=[-.20, .0, .10], l0aL=[-.42, .10, 0], l0bL=[.22, 0, 0], l0cL=[.30, 0, 0])
from wonder import wonder
wonder(K, colors=['#241a4a', '#c97f6e', '#7df0ff'], ends=[('halo', -.10, 1.)], into='sparks', trace='sparks', heart=(0., .44, -.20), power=tuple(map(float, BC)), reach=.22)
K.save(res=.0048, tris=48000)
