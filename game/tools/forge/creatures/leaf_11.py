"""LEAF 11. CHISELM, the river carpenter.

One idea: his whole flank is a stair of water: broad steps of wood from tail to shoulder, a full bright pool on each, and the water falls up from step to step.
Power: the water in the top lock, it piles up behind the gates, the gates let go and the whole river arrives with the timber, The Dam Lets Go
Real animal, still readable: a beaver sitting up on its haunches, by the chisel teeth, the broad head and the paddle tail. Everything else is built: a stair of water with three gates, a tail that is the slice of an old tree with a moat in its bark.
What cannot be: the water climbs the steps upward; barges as small as acorns wait at the gates of a living flank.
For the effects builder: the water in the locks runs up the steps, tail to shoulder.
Motif: the step. Big: square body, round tail. Medium: three locks. Small: gates, barges, wet strands.
Colour: walnut plum body, tangerine belly, teeth, gates and barges, moss, bright turquoise water. The light: the water.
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
# ---- the body: a square strong builder, sitting up on its haunches
H = .62; hc = V(0, 1.075, .245); K.H, K.hc, K.S, K.L = H, hc, .7, .8; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, .92, .13), hc], V(0, .92, .13); K.tail = [V(0, .26, -.38), V(0, .24, -.60)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .28, -.20]); B('spine', 'hips', [0, .50, -.10]); B('chest', 'spine', [0, .74, .02]); B('neck', 'chest', [0, .92, .12]); B('head', 'neck', M(0, -.06, -.09)); B('jaw', 'head', M(0, -.10, .02))
b.cap('hips', [.15, .22, -.30], [.15, .24, -.06], .185, .185, .06); b.cap('hips', [0, .25, -.30], [0, .27, -.02], .215, .215, .08); b.cap('spine', [.135, .40, -.20], [.145, .64, -.08], .165, .160, .08); b.cap('spine', [.120, .40, -.02], [.130, .64, .08], .160, .160, .08); b.cap('spine', [0, .40, -.08], [0, .66, .02], .230, .230, .08)
b.cap('chest', [.150, .68, -.04], [.160, .84, .06], .155, .140, .08); b.cap('chest', [.120, .68, .10], [.120, .83, .15], .140, .130, .08); b.cap('chest', [0, .68, .03], [0, .86, .10], .210, .200, .08); b.cap('neck', [0, .86, .09], M(0, -.03, -.05), .205, .185, .10)
K.bleg = [V(.21, .26, -.06), V(.275, .27, .20), V(.265, .075, .10), V(.270, .045, .34)]
for q, p in zip(('ba', 'bb', 'bc'), K.bleg): K.pair(q, {'ba': 'hips', 'bb': 'ba', 'bc': 'bb'}[q], p)
b.ell('baR', [.225, .235, .060], [.120, .175, .205], .07, rot(-20, 8, 0)); b.cap('bbR', [.275, .20, .19], [.262, .085, .09], .080, .060, .05); b.cap('bcR', [.262, .058, .10], [.275, .046, .34], .058, .056, .04)
for i, a in enumerate((-.50, -.24, .02, .28, .52)): p = V(.275 + a * .13, .042, .345 + .03 * (1 - abs(a) * 1.6)); d = V(np.sin(a), 0, np.cos(a)); b.cap('bcR', p, p + d * .060, .030, .024, .016); K.claws.append(('bcR', p + d * .078, d, .9))
AR = [V(.215, .80, .14), V(.315, .605, .235), V(.185, .655, .450)]; K.limb('f', 'chest', AR, [.110, .080, .056], None, bulge=(1.3, 1.25), k=.06); b.ell('fbR', AR[2] + V(-.010, .0, .030), [.056, .044, .056], .03)
for i in range(4): p = AR[2] + V(.030 - .030 * i, .012 - .004 * i, .070); d = unit(V(-.10 - .08 * i, -.25, 1.)); b.cap('fbR', p, p + d * .045, .0205, .0170, .010); b.cap('fbR', p + d * .045, p + d * .045 + unit(d + V(-.1, -.9, 0)) * .030, .0170, .0140, .005); K.claws.append(('fbR', p + d * .045 + unit(d + V(-.1, -.9, 0)) * .042, unit(d + V(-.1, -.9, 0)), .8))
# ---- head: broad and square, eyes deep under the bone, two chisels under a closed lip
b.ell('head', hc, [.205, .165, .185], .05); b.cap('head', M(.100, .070, -.07), M(.095, .055, .10), .092, .078, .05); b.ell('head', M(.150, -.050, .020), [.092, .105, .115], .05); b.cap('head', M(.058, -.025, .10), M(.056, -.045, .180), .100, .082, .05); b.ell('jaw', M(0, -.130, .085), [.105, .052, .105], .05); b.cap('jaw', M(0, -.09, -.02), [0, .84, .16], .11, .16, .08); b.ell('head', M(0, .020, .245), [.058, .038, .030], .015)
b.ell('head', M(.165, .150, -.085), [.040, .046, .024], .02); b.cut('head', M(.171, .154, -.062), [.024, .028, .016], .008)
K.nz = .42; K.mouth(-.170, .22, .42, .004, .16, 2.); K.nos = [M(.028, .022, .272)]
b.cap('head', M(.080, .124, .135), M(.182, .112, .060), .030, .026, .030)          # the bone over the eye
# ---- the canal: one broad stair of water down the flank, in over the shoulder, out to the tail
ZG, YL, HW, SK = [.030, -.155, -.345], [.900, .705, .510, .325], .165, .060          # where the gates stand, height of the locks, half width, how far the gates lie slanted
ZA, ZE = .225, -.545; XC = lambda z: np.interp(z, [-.505, -.355, -.10, .10, .215], [.415, .400, .365, .325, .250])
def level(z, w): z = z - SK * w; return YL[0] + sum((YL[i + 1] - YL[i]) * smooth(ZG[i] + .012, ZG[i] - .026, z) for i in range(3))
def canal(z, w, h=0.): return V(XC(z) + w * HW * .84, level(z, w) - w * HW * .55, z) + V(.55, .84, 0) * h
LB = lambda z: 'chest' if z > ZG[0] else 'spine' if z > ZG[1] else 'hips'
for i in range(4):
    z0, z1 = ([ZA] + ZG)[i], (ZG + [ZE])[i]
    for w in (-1.1, -.55, 0, .55, 1.1): zz = [np.clip(z + SK * w, ZE, ZA) for z in (z0 + .0, z1 - .0)]; P_ = [V(XC(z) + w * HW * .84, YL[i] - w * HW * .55, z) - V(.55, .84, 0) * .072 for z in zz]; b.cap(('chest', 'spine', 'hips', 'hips')[i], P_[0], P_[1], .056, .056, .022)
# ---- the tail: the slice of an old tree, with a moat in its bark
TB_ = [V(0, .26, -.36), V(0, .22, -.54), V(0, .26, -.68)]; B('tail0', 'hips', TB_[0]); B('tail1', 'tail0', TB_[2]); b.cap('tail0', TB_[0], TB_[1], .165, .105, .08); b.cap('tail0', TB_[1], TB_[2], .105, .080, .05)
TC, TN = V(0, .490, -.935), unit(V(0, .80, .62)); TU = unit(np.cross(X_, TN)); TU = TU if TU[2] < 0 else -TU; RX, RZ, TH_ = .330, .370, .060; tq = lambda a, k=1., h=0.: TC + X_ * np.sin(a) * RX * k + TU * np.cos(a) * RZ * k + TN * h
b.ell('tail1', TC, [RX * .97, RZ * .97, .052], .02, np.stack([X_, TU, TN], 1))
for i in range(26): a0, a1 = [PI * q / 26 for q in (i, i + 1)]; b.cap('tail1', tq(a0, .97), tq(a1, .97), .060, .060, .012)
for i in range(40): a0, a1 = [PI * q / 40 for q in (i, i + 1)]; b.slab('tail1', tq(a0, .88, .062), tq(a1, .88, .062), .046, .046, TN, 1., .004, -1)
K.freeze()
EYP, EYN = K.hit(M(.10, .070, .08), V(.80, .05, .60), .4); EYD = unit(EYN + V(0, .0, .25)); EYC = EYP - EYN * .012
def eyeb(P, N, t, x, c, e):          # round, dark, beaver; one fixed light
    N = N * np.c_[np.where(P[:, :1] < 0, -1., 1.), np.ones((len(P), 2))]          # the other eye is a mirror picture
    f = np.clip((t - .5) * 2, 0, 1) ** 1.3; c = ramp(['#0c060a', '#0c060a', '#160c10', '#4a2a16', '#8a5a2a', '#5a3418', '#080508', '#040304', '#040304'], f); sp = smooth(.976, .988, N @ unit(EYD + V(.0, .42, .20))); return mix(c, hexc('#fff8ec'), sp), 0 * t, sp[:, None] * .9 + c * .12
K.paint('eyeb', ['#ffffff'], eyeb, rough=.1); K.orb(EYC, (.031, .031, .026), 'eyeb', 'head', EYD, 19, 26, mirror=True)
# ---- the coat: long wet strands, plum on the back, tangerine down the belly
def strandart(P, N, t, x, c, e):
    fr = smooth(-.10, .55, N[:, 2] * .7 - .3 * N[:, 1]) * smooth(.26, .10, np.abs(P[:, 0])) * smooth(1.02, .85, P[:, 1]); back = ramp(['#2e1226', '#5a2438', '#8a3e46', '#c0705a'], np.clip(t * 1.0 + .25 * (noise3(P, 9., 2) - .5), 0, 1)); fro = ramp(['#8a3428', '#d8642a', '#f59a3c', '#ffd08a'], np.clip(t + .2 * (noise3(P, 9., 2) - .5), 0, 1)); c = mix(back, fro, fr); wet_ = smooth(.30, .05, x) * smooth(.15, .4, t); fine = noise3(np.c_[x * 9, t * 1.2, P[:, 1] * 3], 1.5, 2) - .5; return c * (1 + .5 * fine)[:, None] + .10 * wet_[:, None], .0014 * wet_, e
K.paint('strand', ['#ffffff'], strandart, rough=.48)
WP = np.array([canal(z, w) for z in np.linspace(ZE, ZA, 60) for w in np.linspace(-1.15, 1.15, 9)]); WT = cKDTree(WP)
def rows(o0, o1, cnt, a0, a1, m_, sz, bones, down=V(0, -1, 0), skip=lambda p: False, near=.05):
    for i in range(cnt):
        o = lerp(V(*o0), V(*o1), i / (cnt - 1))
        for j in range(m_ + 1):
            a = lerp(a0, a1, (j + .5 * (i % 2)) / m_) + rr.normal(0, .03)
            if a > PI or a < 0: continue
            mid = a < .04 or a > 3.10; p, n = K.hit(o, V(np.sin(a), .0, np.cos(a)), .6); p[0] *= not mid
            if skip(p) or WT.query(p)[0] < near: continue
            K.hug(p, down + V(rr.normal(0, .10) * (not mid), 0, rr.normal(0, .10)), n, sz * rr.uniform(.8, 1.35), sz * rr.uniform(.13, .18), 'strand', bones(p), 'petal', .004, rr.uniform(.008, .024), .22, side=rr.normal(0, .12) * (not mid), mirror=not mid, m=8, nx=3)
rows((0, .90, .08), (0, .20, -.18), 11, .55, PI, 10, .135, lambda p: 'chest' if p[1] > .68 else 'spine' if p[1] > .42 else 'hips', skip=lambda p: np.linalg.norm(p - V(.225, .235, .06)) < .13 or (p[2] > .16 and p[0] > .15 and p[1] > .55))
rows((.215, .36, .04), (.225, .14, .06), 5, .35, 2.6, 7, .120, lambda p: 'baR')
rows(tuple(M(0, .06, -.04)), tuple(M(0, -.12, -.02)), 6, .95, PI, 8, .105, lambda p: 'head', down=V(0, -.8, -.5), skip=lambda p: np.linalg.norm(p - EYC) < .11 or p[2] > hc[2] + .05)
for i in range(6): p, n = K.hit(lerp(AR[0], AR[1], .15 + .16 * i), V(.9, .2, .3), .3); [K.hug(p + V(0, 0, dz), AR[1] - AR[0] + V(0, 0, rr.normal(0, .05)), n, .110, .017, 'strand', 'faR', 'petal', .004, .012, .22, mirror=True, m=7, nx=3) for dz in (-.045, 0, .045)]
K.lay()
# ---- water: one bright sheet over three steps, white where it falls
def canalart(P, N, t, x, c, e):
    n = noise3(P * V(1, .8, 1), 17., 3); th = smooth(.07, .015, np.abs(n - .5)); c = ramp(['#0a94b0', '#16c8d0', '#4cf0e4', '#b0fff2'], np.clip(.42 + .9 * (n - .5) + .30 * smooth(.75, .2, N[:, 1]), 0, 1)); fo = smooth(.62, .30, N[:, 1]) * smooth(.42, .58, noise3(P * V(1, .25, 1), 60., 2)); c = mix(c, hexc('#f0fffb'), np.maximum(.45 * th, .85 * fo)); return c, .001 * th, c * (.40 + .30 * fo)[:, None]
K.paint('canal', ['#ffffff'], canalart, rough=.25)
def sheet_(zs, ws, bone):
    G = np.array([canal(z, w, .004 + .003 * np.sin(z * 60 + w * 5)) - V(0, 0, .030 * abs(np.sin(PI * np.clip((level(z, w) - min(YL)) / .2, 0, 1))) * 0) for w in ws for z in zs]); n, m = len(zs), len(ws); F = np.array([q for i in range(m - 1) for j in range(n - 1) for q in ([i * n + j, i * n + j + 1, (i + 1) * n + j], [(i + 1) * n + j, i * n + j + 1, (i + 1) * n + j + 1])]); q = np.cross(G[F[:, 1]] - G[F[:, 0]], G[F[:, 2]] - G[F[:, 0]]).sum(0); F = F if q @ V(.5, 1, 0) > 0 else F[:, ::-1]; K.mesh(G, F, np.tile(np.linspace(0, 1, n), m), np.repeat(np.linspace(0, 1, m), n), 'canal', bone, True)
WS = np.linspace(-1.0, 1.0, 11)
for z0, z1, bn in ((ZA, ZG[0] + .09, 'chest'), (ZG[0] + .09, ZG[1] + .09, 'spine'), (ZG[1] + .09, ZE, 'hips')): sheet_(np.linspace(z0, z1, int(abs(z0 - z1) / .0075)), WS, bn)
for i, zg in enumerate(ZG):          # foam where it lands
    for k in range(13): w = lerp(-.92, .98, k / 12); K.orb(canal(zg + SK * w - .040 - .010 * (k % 2), w, .006), .014 + .007 * ((k * 7) % 3 == 0), 'foam', LB(zg - .03), (0, 1, 0), 5, 7, True)
def fall(P, w, bone, wx=X_): K.tube(P, w, 'canal', bone, 20, 11, True, 0., flat=.34, up=wx)
fall([tq(PI - .42, .86, .050), tq(PI - .20, .98, .10), V(.255, .43, -.66), canal(ZE - .02, 0, .05), canal(ZE + .05, 0, .010)], [.050, .066, .088, .110, .105], 'tail0', V(0, 1, 0))
MO = np.array([tq(a, .88, .044) for a in np.linspace(0, 2 * PI, 61)]); K.tube(MO, [.042, .042], 'canal', 'tail1', seg=10, raw=True)
# ---- quays of split logs along both edges, three gates that meet in a point
for w, h, rad_ in ((-1.13, .014, .020), (1.13, .012, .022)):
    for i in range(4):
        z0, z1 = ([ZA] + ZG)[i] + SK * w, (ZG + [ZE])[i] + SK * w; z0, z1 = min(z0, ZA + .02) - .004, max(z1, ZE - .01) + .004
        if z0 - z1 > .03: K.tube([V(XC(z) + w * HW * .84, YL[i] - w * HW * .55, z) + V(.55, .84, 0) * h for z in np.linspace(z0, z1, 5)], [rad_, rad_], 'plank', LB((z0 + z1) / 2 - SK * w), 7, 7, True, .06)
def upfall(p0, p1, bone, wx, w0, w1, rise=.085, out=.05, m=15, nx=9):          # the water leaves the lower pool, climbs in one smooth sheet and lies down in the upper one
    q = np.linspace(0, 1, m); C = lerp(p0, p1, q ** 1.5) if False else np.array([p0 * (1 - k) + p1 * k + V(0, rise * np.sin(PI * k) ** .8 * (.35 + .65 * k), 0) + V(1, 0, -.4) * out * np.sin(PI * k) for k in q]); W = lerp(w0, w1, q); X = np.linspace(-1, 1, nx); v = np.concatenate([C + wx * (W * x_)[:, None] + V(0, .010, 0) * np.sin(x_ * 6 + q * 5)[:, None] - V(0, .030, 0) * x_ ** 2 for x_ in X]); f = np.array([g for i in range(nx - 1) for j in range(m - 1) for g in ([i * m + j, i * m + j + 1, i * m + m + j], [i * m + m + j, i * m + j + 1, i * m + m + j + 1])])
    for k in (1, -1): K.mesh(v, f[:, ::k], np.tile(q, nx), np.repeat(np.abs(X), m), 'up', bone, True)
K.paint('up', ['#12b4cc', '#4af0e4', '#c8fff6', '#ffffff'], lambda P, N, t, x, c, e: (mix(c, hexc('#ffffff'), .75 * smooth(.52, .66, noise3(np.c_[x * 9, t * 1.6, 0 * t], 1.4, 2))), 0 * t, c * .55), rough=.25)
for i, zg in enumerate(ZG):
    wx = V(HW * .84, -HW * .55, SK); p0 = canal(zg - .075, 0, .004); p0[1] = YL[i + 1] + .004; p1 = canal(zg + .070, 0, .010); p1[1] = YL[i] + .008; upfall(p0, p1, LB(zg - .03), wx, .84, .72)
def barge(o, L, bone, cargo, d=V(0, 0, 1)):
    u_ = V(0, 1, 0); K.tube([o + d * L * .62 + u_ * .026, o + d * L * .42 + u_ * .005, o, o - d * L * .42 + u_ * .005, o - d * L * .58 + u_ * .024], [.007, .028, .035, .029, .011], 'hull', bone, 12, 9, True, flat=.7, up=(1, 0, 0)); 
    for k in range(4): K.orb(o - d * L * (.06 + .10 * k) + V(.011 * (-1) ** k, .032, 0), .0145, 'fruit', bone, (0, 1, 0), 5, 7, True)
barge(canal(.120, .0, .012), .095, 'chest', 'moss'); barge(canal(-.060, .25, .012), .085, 'spine', 'moss'); barge(canal(-.250, .10, .012), .085, 'hips', 'moss')
def slab_face(): n, m = 12, 48; T = np.linspace(.01, 1, n); A = np.linspace(0, 2 * PI, m + 1); G = np.array([tq(a, .80 * t, .054 * np.sqrt(max(.0, 1 - (.80 * t) ** 2 * .55)) + .006) for t in T for a in A]); M_ = m + 1; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * M_ + j, i * M_ + j + 1, (i + 1) * M_ + j], [(i + 1) * M_ + j, i * M_ + j + 1, (i + 1) * M_ + j + 1])]); q = np.cross(G[F[M_, 1]] - G[F[M_, 0]], G[F[M_, 2]] - G[F[M_, 0]]); F = F if q @ TN > 0 else F[:, ::-1]; K.mesh(G, F, np.repeat(T, M_), np.repeat(T, M_), 'cut', 'tail1', False)
slab_face()
K.tube([M(.027, -.080, .222), M(.027, -.140, .236), M(.027, -.196, .222)], [.024, .026, .019], 'tooth', 'head', 7, 8, True, flat=.55, up=(1, 0, 0))
# ---- moss on the shoulders and along the back, leaf scales for the coat
it = {}
for i in range(150):
    y, a = rr.uniform(.30, .96), rr.uniform(2.1, PI); p, n = K.hit(V(0, y, lerp(-.18, .08, (y - .3) / .66)), V(np.sin(a), .25, np.cos(a)), .6)
    if WT.query(p)[0] < .055: continue
    it.setdefault('chest' if y > .68 else 'spine' if y > .42 else 'hips', []).append((p - n * .004, V(rr.normal(0, .5), -1, rr.normal(0, .3)) + n * .75, n, rr.uniform(.055, .100), .020, -.3))
for bn, q in it.items(): K.blades(q, 'moss', bn, 'mango', 6, 3, fold=.25, thick=.05, mirror=True, back=False)
for i in range(7): a = -1.1 + i * .37; p, n = K.hit(M(0, .02, -.06), V(np.sin(a) * .8, 1, -.35), .4); p[0] = abs(p[0]); K.blades([(p - n * .008, V(p[0], .10, -1), n, .12, .028, -.25)], 'moss', 'head', 'mango', 9, 5, fold=.3, thick=.05, mirror=True) if a > -.05 else None
K.claw(1.1)
# ---- skin
def quay(A, N, q, P):
    d = WT.query(A)[0]; h = P[:, 1] / .040; u = P[:, 2] / .11 + .5 * (np.floor(h) % 2); v = np.sin(np.floor(u) * 12.9 + np.floor(h) * 78.2) * 43758.5; v = v - np.floor(v); jo = np.minimum(h % 1, 1 - h % 1); c = ramp(['#5a2a3a', '#8a4a3a', '#b8703e'], v * .7 + .3 * noise3(P * V(1, 6, 1), 30., 2)); return smooth(.110, .085, d) * smooth(.20, .23, A[:, 0]), mix(c, hexc('#2a1020'), smooth(.12, .04, jo) * .8), 0.
def wet(A, N, q, P): return smooth(.030, .018, WT.query(A)[0]) * smooth(.3, .6, N[:, 1] + .4 * N[:, 0]), '#0a94b0', .2
def tail(A, N, q, P): d = (A - TC) @ TN; m = smooth(-.68, -.74, A[:, 2]); g = noise3(P * V(1, 1, 1), 34., 2); return m, ramp(['#33182a', '#6a3a3a', '#a8684a'], np.clip(g * 1.2 - .1, 0, 1)), 0.
def belly(A, N, q, P): return smooth(.24, .13, A[:, 0]) * smooth(.0, .5, N[:, 2]) * smooth(.98, .85, A[:, 1]) * (A[:, 2] > -.05), ramp(['#a8442a', '#e8832b'], noise3(P, 8., 2)), 0.
def paws(A, N, q, P): return np.maximum(smooth(.10, .05, A[:, 1]), smooth(.13, .07, np.linalg.norm(A - AR[2] - V(0, 0, .05), axis=1))) * .9, '#3a1628', 0.
def muzz(A, N, q, P): D = (A - M(.05, -.06, .19)) / V(.13, .085, .12); return smooth(1.2, .8, np.linalg.norm(D, axis=1)) * .7, '#c88a6a', 0.
K.coat('#4a2036', '#7a3a44', '#c07a5a', 'fur', .045, marks=[belly, paws, muzz, quay, wet, tail], nose='#2a1020', mouthc='#5a1a2a', tone=.18, gap=.42); K.shade = (.62, .46, .66)
K.pose = dict(spine=[.02, .04, 0], chest=[.02, .05, 0], neck=[.0, .12, 0], head=[.04, .20, .04], tail0=[-.05, -.20, 0], tail1=[.10, -.12, -.36], root=[0, -.56, 0], faL=[-.22, 0, 0], faR=[.06, 0, 0])
from wonder import wonder
wonder(K, flow=['canal', 'foam'], trace='ripples', power=tuple(canal(.10, 0)), reach=.28, colors=['#0f7a8a', '#28dcd8', '#e8fffa'])
from solid import solid; solid(K)
K.save(res=.0076, tris=42000)
