"""LEAF 11. CHISELM, the river carpenter.

One idea: a canal runs through the carpenter: in at the shoulder, down three little lock gates along its flank, out round the ringed tail.
Power: the water in the top lock, it piles up behind the gates, the gates let go and the whole river arrives with the timber, The Dam Lets Go
Real animal, still readable: a beaver, by the chisel teeth, the low square head and the paddle tail. Everything else is built: log gauntlets, quay walls, a tail that is the slice of an old tree with a moat in its bark.
What cannot be: the water climbs the steps upward; barges as small as acorns wait at the gates of a living flank.
For the effects builder: the water in the locks runs up the steps, tail to shoulder.
Motif: the step. Big: square body, round tail. Medium: three locks, gauntlets. Small: gates, barges.
Colour: walnut plum body, tangerine teeth, gates and barges, moss, bright turquoise water. The light: the water.
Differs from the others of the class: the only squared one, the only one built with tools; low and heavy, water in straight steps."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
from eyes import alive
GLOW = '#4af0e4'
class Bv(Leafy, Plume): hugs = []
K = Bv('leaf_11'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(11)
# ---- colours
def grain(P, N, t, x, c, e): n = noise3(P * V(60, 9, 60), 1., 2); return c * (1 - .35 * smooth(.45, .7, n))[:, None], -.0015 * smooth(.5, .7, n), e
def rings(P, N, t, x, c, e): r = x if np.ptp(x) > .1 else t; q = .5 + .5 * np.cos(t * 60); return c * (.72 + .28 * q)[:, None], .001 * q, e
K.paint('log', ['#4a2436', '#8a4a3a', '#6a3440'], grain, rough=.85); K.paint('plank', ['#a8501e', '#e8832b', '#ffb45a'], grain, rough=.7); K.paint('beam', ['#5a2a3a', '#a85a34'], grain, rough=.8); K.paint('cut', ['#e8b070', '#ffdca0', '#d08a4a'], rings, rough=.8)
def waterart(P, N, t, x, c, e): n = noise3(P * V(1, 2.2, 1), 26., 3); w = smooth(.09, .02, np.abs(n - .5)); return mix(c, hexc('#e8fffa'), w * .65), .001 * w, c * (.42 + .35 * w)[:, None]
K.paint('water', ['#0fa8b8', '#28dcd8', '#7af6e4'], waterart, rough=.25); K.paint('foam', ['#a8fff4', '#f4fffc'], glow=(.3, .35), rough=.6)
K.paint('moss', ['#3a5a22', '#7d9a45', '#c8d86a'], veined('#eaf2a0', 4, .14, amt=.3), rough=.8); K.paint('tooth', ['#c8501e', '#ff9a3a', '#ffd890'], rough=.4); K.paint('claw', ['#3a1a2e', '#1c0e1c'], rough=.5); K.paint('lamp', ['#ffe08a', '#fff6cc'], glow=.9, rough=.5); K.paint('hull', ['#c84a2a', '#f08a3a'], grain, rough=.6); K.paint('fruit', ['#f0506a', '#ffc04a'], rough=.5)
# ---- the body: a chest of drawers on four short legs
H = .60; hc = V(0, .565, .600); K.H, K.hc, K.S, K.L = H, hc, .6, 1.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, .55, .30), hc], V(0, .55, .30); K.tail = [V(0, .34, -.52), V(0, .36, -.70)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .44, -.36]); B('spine', 'hips', [0, .50, -.05]); B('chest', 'spine', [0, .52, .20]); B('neck', 'chest', [0, .55, .34]); B('head', 'neck', M(0, -.02, -.12)); B('jaw', 'head', M(0, -.08, .0))
for bn, z0, z1, h in (('hips', -.40, -.16, .0), ('spine', -.16, .08, .01), ('chest', .08, .30, .03)):
    b.cap(bn, [.165, .30, z0], [.165, .30 + h, z1], .150, .150, .05); b.cap(bn, [.150, .585 + h * .5, z0], [.150, .600 + h, z1], .135, .140, .05); b.cap(bn, [0, .44, z0], [0, .45 + h, z1], .245, .255, .06)
b.cap('neck', [0, .53, .28], M(0, -.01, -.08), .215, .190, .10)
K.fleg = K.limb('f', 'chest', [(.215, .36, .27), (.262, .20, .31), (.262, .065, .33)], [.115, .092, .080], 'paw', 1.15, 4, (1.2, 1.1)); K.bleg = K.limb('b', 'hips', [(.225, .33, -.34), (.268, .19, -.28), (.262, .060, -.33)], [.140, .100, .080], 'paw', 1.25, 4, (1.3, 1.1))
# ---- head: a square block with a broad muzzle
b.ell('head', hc, [.190, .160, .185], .05); b.cap('head', M(.095, .055, -.06), M(.085, .035, .11), .095, .085, .05); b.cap('head', M(.055, -.030, .10), M(.052, -.045, .180), .098, .080, .05); b.ell('head', M(.135, -.045, .035), [.090, .100, .110], .05); b.ell('jaw', M(0, -.125, .12), [.095, .050, .115], .05); b.cap('jaw', M(0, -.10, -.02), [0, .43, .40], .10, .15, .08); b.ell('head', M(0, .014, .245), [.056, .038, .030], .015)
for a in (0, 1): b.ell('head', M(.158, .148, -.075), [.040, .046, .024], .02) if a == 0 else b.cut('head', M(.164, .152, -.052), [.024, .028, .016], .008)
K.nz = .50; K.mouth(-.150, .18, .45, .008, .20, 2.); K.nos = [M(.028, .016, .272)]
def eyepaint(x, y):
    S = x.shape; ix, iy, ir = -.02, .0, .92; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; an = np.arctan2(dy, dx); st = (noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, r * 1.2], 2).reshape(-1, 3), 3., 3) - .5).reshape(S)
    C = ramp(['#b8fff0', '#3ae0d8', '#148a9a', '#0c3a50', '#140a1e'], np.clip((r.ravel() - .40) / .58 + .14 * st.ravel(), 0, 1)).reshape(*S, 3); C = mix(C, hexc('#10081a'), smooth(.48, .44, r)); E = C * (.22 * smooth(.46, .56, r) * smooth(1., .8, r) * smooth(.4, -.6, y))[..., None]
    return alive(C, E, x, y, iris=(ix, iy, ir), pupil=(.46, .46), calm=.35, glow=.6, top=.5, light=(-.28, .30))
K.eyeball((.26, .11, .16), (.86, .10, .50), 6, .072, 1.40, [(-1.02, -.05), (-.72, .32), (-.15, .48), (.45, .46), (1.00, .20), (.95, -.30), (.42, -.66), (-.24, -.70), (-.80, -.44)], sink=-.004, hollow=(1.5, 1.4, .8), lift=.38, rim=(.0080, .0130), paint=eyepaint)
# ---- the locks: three stone-built steps along the flank
LK = [(.255, .055, .600), (.025, -.175, .485), (-.205, -.405, .370)]; X0, X1 = .235, .430          # (z front, z back, water level), inner and outer wall
for i, (z0, z1, y) in enumerate(LK):
    bn = ('chest', 'spine', 'hips')[i]; ym = y - .055
    for xx in (.30, .345, .390): b.cap(bn, [xx, ym, z0 - .03], [xx, ym, z1 + .03], .062, .062, .012)
    b.cap(bn, [.36, ym - .03, (z0 + z1) / 2], [.26, ym - .16, (z0 + z1) / 2], .070, .05, .05); b.cap(bn, [.432, y + .010, z0 + .004], [.432, y + .010, z1 - .004], .022, .022, .010)          # a bracket, the outer quay
    for dz in (0, 1): b.cap(bn, [.445, ym - .07, lerp(z0, z1, dz)], [.445, y + .055, lerp(z0, z1, dz)], .024, .024, .008)
    for xx in np.linspace(.285, .392, 5): b.cap(bn, [xx, y + .020, z0 - .030], [xx, y + .020, z1 + .030], .032, .032, .003) if False else b.slab(bn, [xx, y + .014, z0 - .030], [xx, y + .014, z1 + .030], .028, .028, V(0, 1, 0), 1., .004, -1)
# ---- the tail: the slice of an old tree, with a moat in its bark
TB_ = [V(0, .36, -.46), V(0, .33, -.62), V(0, .36, -.76)]; B('tail0', 'hips', TB_[0]); B('tail1', 'tail0', TB_[2]); b.cap('tail0', TB_[0], TB_[1], .150, .095, .08); b.cap('tail0', TB_[1], TB_[2], .095, .075, .05)
TC, TN = V(0, .575, -1.02), unit(V(0, .80, .62)); TU = unit(np.cross(X_, TN)); TU = TU if TU[2] < 0 else -TU; RX, RZ, TH_ = .300, .345, .060; tq = lambda a, k=1., h=0.: TC + X_ * np.sin(a) * RX * k + TU * np.cos(a) * RZ * k + TN * h
b.ell('tail1', TC, [RX * .97, RZ * .97, .052], .02, np.stack([X_, TU, TN], 1))
for i in range(26): a0, a1 = [PI * q / 26 for q in (i, i + 1)]; b.cap('tail1', tq(a0, .97), tq(a1, .97), .060, .060, .012)
for i in range(40): a0, a1 = [PI * q / 40 for q in (i, i + 1)]; b.slab('tail1', tq(a0, .90, .062), tq(a1, .90, .062), .034, .034, TN, 1., .004, -1)
K.freeze()
K.paint('shake', ['#3a1a30', '#6a3040', '#a85a4a'], grain, rough=.85); K.paint('shakel', ['#5a2838', '#9a4c40', '#d88a5a'], grain, rough=.85)          # the coat: cedar shakes, split by hand, each a little different
def coatrow(o0, o1, cnt, amax, sz, bones, skip=lambda p: False):
    o0, o1 = V(*o0), V(*o1); ax = unit(o0 - o1)
    for i in range(cnt):
        o = lerp(o0, o1, (i + .5) / cnt); m_ = int(amax * 5.2)
        for j in range(m_ + 1):
            a = amax * (j + .5 * (i % 2)) / m_
            if a > PI: continue
            p, n = K.hit(o, V(np.sin(a), np.cos(a), 0), .6); p[0] = max(p[0], 0)
            if skip(p): continue
            K.hug(p, -ax + V(0, -.55 * np.sin(a), 0) + V(0, rr.normal(0, .10), 0), n, sz * rr.uniform(.85, 1.3), sz * rr.uniform(.30, .40), 'shakel' if rr.random() < .4 else 'shake', bones(p), 'cov', .004, rr.uniform(.008, .022), .10, mirror=a > .02, m=6, nx=3)
inlock = lambda p: p[0] > .20 and any(z1 - .05 < p[2] < z0 + .05 and y - .20 < p[1] < y + .06 for z0, z1, y in LK)
coatrow((0, .44, .34), (0, .42, -.52), 15, 2.5, .098, lambda p: 'chest' if p[2] > .08 else 'spine' if p[2] > -.16 else 'hips', inlock)
coatrow(M(0, .0, .02), M(0, -.02, -.22), 5, 2.3, .070, lambda p: 'head' if p[2] > hc[2] - .13 else 'neck', lambda p: np.linalg.norm(p - K.ball['c']) < .10 or p[2] > hc[2] + .02)
K.lay()
# ---- water: level pools, falls over the gates, the moat
def pool(z0, z1, y, bone):          # filled to the brim: the water stands above the outer quay and curls over it
    n, xs, ys = 11, [.262, .30, .345, .390, .425, .448, .462, .466], [.030, .031, .031, .031, .032, .027, .006, -.030]; m = len(xs); Z = np.linspace(z0 - .010, z1 + .010, n); G = np.array([[x + (.003 * np.sin(z * 90) if i > 5 else 0), y + h + .002 * np.sin(z * 70 + x * 40) - (.014 * (.5 + .5 * np.sin(z * 61)) if i == m - 1 else 0), z] for i, (x, h) in enumerate(zip(xs, ys)) for z in Z]); F = np.array([q for i in range(m - 1) for j in range(n - 1) for q in ([i * n + j, i * n + j + 1, (i + 1) * n + j], [(i + 1) * n + j, i * n + j + 1, (i + 1) * n + j + 1])]); q = np.cross(G[F[0, 1]] - G[F[0, 0]], G[F[0, 2]] - G[F[0, 0]]); F = F if q[1] > 0 else F[:, ::-1]
    K.mesh(G, F, np.tile(np.linspace(0, 1, n), m), np.repeat(np.linspace(0, 1, m), n), 'water', bone, True)
BNS = ('chest', 'spine', 'hips')
for i, (z0, z1, y) in enumerate(LK): pool(z0, z1, y, BNS[i])
def fall(P, w, bone, wx=X_): K.tube(P, w, 'water', bone, 14, 9, True, 0., flat=.35, up=wx)
for i, (z0, z1, y) in enumerate(LK):
    y2 = LK[i + 1][2] if i < 2 else .36; z = z1
    for xx in (.300, .340, .380): fall([V(xx, y + .001, z + .03), V(xx, y + .004, z - .010), V(xx, y - .045, z - .030), V(xx, y2 - .004, z - .036)], [.018, .020, .021, .024], BNS[i])
    for k in range(7): K.orb(V(.285 + .017 * k, y2 + .004, z - .046 + .006 * (k % 2)), .0115 + .004 * (k % 3 == 0), 'foam', BNS[min(2, i + 1)] if i < 2 else 'hips', (0, 1, 0), 5, 7, True)
# from the last lock round to the tail root, and the moat
fall([V(.34, .335, -.440), V(.30, .30, -.505), V(.18, .335, -.585), V(.075, .420, -.700), tq(PI - .20, .90, .048)], [.040, .036, .032, .028, .026], 'tail0', V(0, 1, 0))
MO = np.array([tq(a, .90, .046) for a in np.linspace(0, 2 * PI, 61)]); K.tube(MO, [.030, .030], 'water', 'tail1', seg=8, raw=True, closed=False)
# ---- gates: two leaves that meet in a point, long balance beams, a lamp on the post
for i, (z0, z1, y) in enumerate(LK):
    bn = BNS[i]; z = z1 + .012
    for sx, xh in ((1, .262), (-1, .420)):
        P0, P1 = V(xh, y, z), V(.341, y, z + .034)
        for k in range(4): p = lerp(P0, P1, (k + .5) / 4); K.tube([p - V(0, .055, 0), p + V(0, .050, 0)], [.0115, .0115], 'plank', bn, 4, 5, True)
        K.tube([P0 + V(-sx * .035, .058, -.008), P1 + V(0, .058, 0)], [.0125, .0095], 'beam', bn, 4, 6, True)
    for zz in (z1,): p = V(.445, y + .080, zz); K.orb(p, (.017, .022, .017), 'lamp', bn, (0, 1, 0), 6, 8, True); K.orb(p + V(0, .024, 0), (.024, .012, .024), 'beam', bn, (0, 1, 0), 5, 8, True)
def barge(o, L, bone, cargo):
    C = [o + V(0, .022, L * .62), o + V(0, .004, L * .42), o + V(0, .0, 0), o + V(0, .004, -L * .42), o + V(0, .020, -L * .58)]; K.tube(C, [.006, .024, .030, .025, .010], 'hull', bone, 12, 9, True, flat=.7, up=(1, 0, 0)); K.tube([o + V(0, .02, L * .1), o + V(0, .082, L * .1)], [.0045, .003], 'beam', bone, 3, 5, True); K.blades([(o + V(0, .080, L * .1), V(0, -.72, -.55), V(1, .1, 0), .062, .026, .2)], cargo, bone, 'broad', 7, 5, fold=.1, mirror=True)
    for k in range(4): K.orb(o + V(.010 * (-1) ** k, .026, -L * (.05 + .09 * k)), .0125, 'fruit', bone, (0, 1, 0), 5, 7, True)
for i, zz in ((0, .165), (1, -.085), (2, -.300)): z0, z1, y = LK[i]; barge(V(.342, y + .008, zz), .088, B(f'orb{i}', BNS[i], V(.342, y, zz)) if False else BNS[i], 'moss')
# ---- log gauntlets, the tail's face, teeth
for q, k in (('f', K.fleg), ('b', K.bleg)):
    a, c_ = V(*k[1]), V(*k[2]); ax = unit(c_ - a); o1, o2 = (V(0, .245, 0) if q == 'f' else V(0, .225, 0)), V(0, .085, 0); u = unit(np.cross(ax, V(0, 0, 1))); w = np.cross(ax, u); bn = q + 'bR'
    for i in range(9): an = i / 9 * 2 * PI; d = u * np.cos(an) + w * np.sin(an); R_ = .100 if q == 'f' else .108; p = lerp(a, c_, .10) + d * R_; e = lerp(a, c_, .82) + d * R_ * 1.02; K.tube([p, (p + e) / 2 + d * .004, e], [.034, .036, .034], 'log', bn, 5, 7, True, .06); K.orb(p, (.034, .006, .034), 'cut', bn, -ax, 4, 9, True)
def slab_face(): n, m = 12, 48; T = np.linspace(.01, 1, n); A = np.linspace(0, 2 * PI, m + 1); G = np.array([tq(a, .80 * t, .054 * np.sqrt(max(.0, 1 - (.80 * t) ** 2 * .55)) + .006) for t in T for a in A]); M_ = m + 1; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * M_ + j, i * M_ + j + 1, (i + 1) * M_ + j], [(i + 1) * M_ + j, i * M_ + j + 1, (i + 1) * M_ + j + 1])]); q = np.cross(G[F[M_, 1]] - G[F[M_, 0]], G[F[M_, 2]] - G[F[M_, 0]]); F = F if q @ TN > 0 else F[:, ::-1]; K.mesh(G, F, np.repeat(T, M_), np.repeat(T, M_), 'cut', 'tail1', False)
slab_face()
for x, w in ((.029, .028),): K.tube([M(x, -.060, .222), M(x, -.125, .240), M(x, -.215, .222)], [w, w * 1.05, w * .75], 'tooth', 'head', 7, 8, True, flat=.55, up=(1, 0, 0))
# ---- moss on the shoulders and along the back, leaf scales for the coat
it = {}
for i in range(120):
    x, z = rr.uniform(0, .25), rr.uniform(-.44, .34); o = V(x, .40, z); p, n = K.hit(o, V(x * .8, 1, 0), .5); d = unit(V(rr.normal(0, .5) + x * 2, 0, -1 + rr.normal(0, .5))); it.setdefault('hips' if z < -.16 else 'spine' if z < .08 else 'chest', []).append((p - n * .006, d + n * .55, n, rr.uniform(.05, .095), .019, -.3))
for bn, q in it.items(): K.blades(q, 'moss', bn, 'mango', 6, 3, fold=.25, thick=.05, mirror=True, back=False)
for i in range(7): a = -1.1 + i * .37; p, n = K.hit(M(0, .02, -.06), V(np.sin(a) * .8, 1, -.35), .4); p[0] = abs(p[0]); K.blades([(p - n * .008, V(p[0], .45, -1), n, .13, .030, -.25)], 'moss', 'head', 'mango', 9, 5, fold=.3, thick=.05, mirror=True) if a > -.05 else None
K.claw(1.1)
# ---- skin
def quay(A, N, q, P):
    m = np.zeros(len(P))
    for z0, z1, y in LK: m = np.maximum(m, smooth(.270, .292, A[:, 0]) * smooth(y - .235, y - .18, A[:, 1]) * smooth(y + .085, y + .06, A[:, 1]) * smooth(z1 - .075, z1 - .05, A[:, 2]) * smooth(z0 + .075, z0 + .05, A[:, 2]))
    r_, cc, _ = [None] * 3; h = np.floor(P[:, 1] / .034); u = (P[:, 2] + .5 * (h % 2) * .07 + P[:, 0] * .4) / .07; jo = np.minimum(np.abs((P[:, 1] / .034) % 1 - .5), np.abs(u % 1 - .5) * 2); v = np.sin(np.floor(u) * 12.9 + h * 78.2) * 43758.5; v = v - np.floor(v); c = ramp(['#7a4a5a', '#c08a72', '#e8b48a'], v); c = mix(c, hexc('#7d9a45'), .35 * smooth(.6, .75, noise3(P, 13., 2))); c = mix(c, hexc('#3a1a30'), smooth(.42, .47, .5 - jo + .0) * .7); return m, c, 0.
def wet(A, N, q, P):
    m = np.zeros(len(P))
    for z0, z1, y in LK: m = np.maximum(m, smooth(.250, .262, A[:, 0]) * smooth(y + .03, y + .01, A[:, 1]) * smooth(y - .05, y - .03, A[:, 1]) * (A[:, 0] < .425) * (A[:, 2] > z1 - .01) * (A[:, 2] < z0 + .01))
    return m, '#0f7a8a', .15
def tail(A, N, q, P): d = (A - TC) @ TN; m = smooth(-.80, -.84, A[:, 2]); g = noise3(P * V(1, 1, 1), 34., 2); return m, ramp(['#33182a', '#6a3a3a', '#a8684a'], np.clip(g * 1.2 - .1, 0, 1)), 0.
def muzz(A, N, q, P): D = (A - M(.05, -.05, .20)) / V(.12, .085, .13); return smooth(1.2, .8, np.linalg.norm(D, axis=1)) * .7, '#c88a6a', 0.
K.coat('#4a2036', '#7a3a44', '#c07a5a', 'fur', .045, marks=[muzz, quay, wet, tail, K.m_lid('#1a0a18', .003, .008, .7)], nose='#2a1020', mouthc='#5a1a2a', tone=.18, gap=.42); K.shade = (.62, .46, .66)
K.pose = dict(chest=[.0, .06, 0], neck=[-.04, .14, 0], head=[-.10, .22, .06], tail0=[-.05, -.16, 0], tail1=[.10, -.10, -.34], root=[0, -.50, 0], faL=[-.18, 0, 0], baL=[.14, 0, 0])
from wonder import wonder
wonder(K, flow=['water', 'foam'], trace='ripples', power=(0, .60, .16), reach=.25, colors=['#0f7a8a', '#28dcd8', '#e8fffa'])
K.save(res=.0072, tris=46000)
