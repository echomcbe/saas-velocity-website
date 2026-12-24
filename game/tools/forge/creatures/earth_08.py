"""EARTH 8. STRATUSK, the Canyon That Digs. A river cut this canyon, and when the river dried the canyon stood up and went to look for it. It found it: the water runs in it again, uphill, because here it goes where it is wanted.
ONE IDEA: a walking canyon with a natural arch right through its ribs; one looks through the giant and sees the sky on the other side.
Impossible body: banded walls instead of hide, two slabs of sandstone for ears, raw stone for tusks, and a window where the heart should be. What cannot be: a river that climbs the trunk, runs along the back and falls through the arch.
Power: the river and the ground it remembers (Dig the Well, Sixty Years of Memory); the bands light up turquoise from the feet when it calls water.
Outline: a high back over an open arch, two square ears, the trunk rolled round a stone ring. Ring: the pebble ring in the trunk. Motif: the level band that runs through every part.
60 terracotta rose and ochre / 20 violet shade / 15 turquoise / 5 cream. SIZE: small old eyes, legs like towers, juniper trees like moss on the shelves. Differs from all others: the only one with a hole through it; heavy, high and square."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
import collections, sys as sy_; TC = collections.Counter(); put0 = Rock.put
def put_(s, v, f, *a, **k): fr = sy_._getframe(1); fr = fr if fr.f_code.co_name == '<module>' else fr.f_back; TC[fr.f_lineno] += len(f); return put0(s, v, f, *a, **k)
Rock.put = put_
GLOW = '#4ff0e0'; H = .78
K = Rock('earth_08'); K.joint = .12; K.shade = (.56, .42, .58); b = K.b; B = b.bone
eyes_with(iris=(.0, -.04, .70), pupil=(.50, .60), edge=.08)
# ================================================================ body: a high wall on four towers, open in the middle
K.S, K.L, K.H = 1.5, .8, H; K.hc = V(0, 1.62, 1.36); hc = K.hc; h = K.h; N_ = [V(0, 1.52, .78), V(0, 1.60, 1.06)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.36, -.66]); B('spine', 'hips', [0, 1.56, -.05]); B('chest', 'spine', [0, 1.42, .48]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.02, -.24)); B('jaw', 'head', h(0, -.24, .06)); T = K.tail = [V(0, 1.42, -1.08), V(0, 1.24, -1.20), V(0, 1.02, -1.27), V(0, .80, -1.31), V(0, .62, -1.33), V(0, .50, -1.34)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('spine', [0, 1.36, -.06], [.44, .54, .80], .10); b.ell('chest', [0, 1.30, .56], [.45, .50, .42], .14); b.ell('hips', [0, 1.28, -.66], [.43, .47, .44], .14); b.ell('spine', [0, 1.02, -.06], [.40, .36, .66], .10); b.ell('chest', [0, 1.72, .36], [.26, .22, .40], .14); b.cap('neck', [0, 1.46, .70], h(0, -.02, -.10), .36, .27, .12); b.chain([f'tail{i}' for i in range(5)], T, [.075, .055, .042, .034, .028, .02], .06)
AC, AS = V(0, 1.17, -.06), V(1.2, .315, .40); b.cut('spine', AC, AS, .04); b.cut('spine', AC + V(0, -.16, .02), V(1.2, .16, .43), .04)      # the arch
FL = [V(.30, 1.16, .56), V(.34, .66, .60), V(.34, .16, .60)]; BL = [V(.29, 1.14, -.64), V(.33, .66, -.58), V(.33, .16, -.66)]
for n, P, par in (('f', FL, 'chest'), ('b', BL, 'hips')):
    K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], .235, .185, .09); b.cap(n + 'bR', P[1], P[2], .178, .168, .05); b.cap(n + 'cR', P[2] + V(0, .0, 0), P[2] + V(0, -.06, .02), .188, .205, .05)
    for a in np.linspace(-1., 1., 5): b.ell(n + 'cR', P[2] + V(np.sin(a) * .195, -.105, .02 + np.cos(a) * .195), [.050, .055, .045], .015, rot(0, np.degrees(a)))
# head: a high double brow, deep temples, heavy cheeks; the trunk rolls in, up and round its ring
K._e('head', (0, .10, -.06), (.27, .27, .28), .08); [K._e('head', (.095, y, -.02 - .012 * i), (rx, .030, rz), .010) for i, (y, rx, rz) in enumerate(((.185, .200, .235), (.245, .168, .200), (.302, .130, .158), (.352, .084, .108)))]; K._e('head', (0, .02, .18), (.17, .22, .17), .08); K._e('head', (.15, -.12, .10), (.11, .17, .15), .07); K._c('head', (.10, -.13, .20), (.14, -.21, .33), .085, .070, .05); K._e('jaw', (0, -.27, .13), (.095, .080, .16), .05); K.nz = .36; K.nos = []
TR = [(0, .02, .26), (0, -.20, .43), (0, -.48, .50), (0, -.78, .53), (0, -1.03, .59), (0, -1.18, .73), (0, -1.17, .90), (0, -1.04, 1.02), (0, -.88, 1.07)]; K.trunk(TR, (.150, .128, .108, .092, .076, .062, .050, .040, .030), nb=8); tp, td = h(*TR[-1]), unit(V(*TR[-1]) - V(*TR[-2])); [b.cap('trunk7', tp - td * .02, tp + td * .055 + o, .024, .010, .010) for o in (V(0, .012, .030), V(0, .004, -.034))]      # an open bow, thinner all the way, two finger tips
for i, q in enumerate(((0, .37, -.12), (0, .345, .02), (0, .27, .13), (0, .18, .20), (0, .07, .27))): b.cut('head', h(*q), V(.050, .045, .085) * H, .035 * H)
K.freeze()
for z in np.linspace(.86, -.05, 9): q_, n_ = K.hit(V(0, 1.42, z), V(0, 1, 0), 1.); b.cut('neck' if z > .80 else 'chest' if z > .25 else 'spine', q_ + V(0, .015, 0), V(.105, .055, .10), .04)
def front(x, y):      # the skin of the forehead seen from in front
    q = np.array([h(x, y, z) for z in np.linspace(.7, .0, 500)]); return q[np.argmax(forge.field(K.b.arrays(), q) < 0)]
tc = catmull([h(*q) for q in TR], 60); tt = np.linspace(0, 1, 60); tU = unit3(np.cross(np.gradient(tc, axis=0), np.tile(V(-1, 0, 0), (60, 1)))); tU = tU * (1 if tU[10, 2] > 0 else -1); RV = [front(0, y) for y in (.150, .095, .040)] + [K.hit(tc[i], tU[i], .4)[0] for i in range(5, 58)]
for i in range(0, len(RV) - 1, 2): d_ = unit(RV[min(i + 1, len(RV) - 1)] - RV[max(i - 1, 0)]); o_ = unit(np.cross(d_, V(1, 0, 0))); q_ = 1 - .6 * i / len(RV); b.cut('head' if i < 4 else f'trunk{min(7, int(tt[min(59, i + 2)] * 8))}', RV[i] + o_ * 0, V(.050 * q_, .022 * q_ + .004, .050), .012, np.stack([V(1, 0, 0), o_, d_], 1))      # the bed the river has cut
for i in range(1, len(RV) - 3, 2): q_ = 1 - .6 * i / len(RV); wb = .062 * q_ * (1 + .16 * np.sin(i * 2.1)); b.cap('head' if i < 4 else f'trunk{min(7, int(tt[min(59, i + 2)] * 8))}', RV[i] + V(wb, 0, 0), RV[i + 2] + V(.062 * (q_ - 1.2 / len(RV)) * (1 + .16 * np.sin((i + 2) * 2.1)), 0, 0), .014 * q_ * (1 + .3 * np.sin(i * 1.3)), .013 * q_, .012)      # and its raised banks
RT = cKDTree(catmull(RV, 300)); b.cut('jaw', h(0, -.225, .08), V(.16, .010, .12) * H, .008 * H, rot(-6)); K.my = lambda P: hc[1] - .225 * H + np.tan(np.radians(6)) * (P[:, 2] - hc[2] - .08 * H); K.mz = (.0, .16)      # the mouth lies behind the trunk and never cuts it
K.freeze(); ED = unit(V(.86, .06, .50)); p, n = K.hit(h(0, .055, .155) + ED * .085 * H, ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.ell('head', h(*(EO - ED * .026)), V(.080, .066, .036) * H, .024 * H, R_); b.cut('head', h(*(EO + ED * .012)), V(.052, .044, .032) * H, .008 * H, R_); b.ell('head', h(*(EO - ED * .040)), V(.050, .044, .036) * H, .005 * H)      # a low soft rim all round
EYES['elder'] = [(-1.04, -.10), (-.62, .30), (.0, .46), (.60, .44), (1.08, .20), (.80, -.26), (.28, -.52), (-.26, -.54), (-.76, -.40)]
K.look('elder', at=tuple(EO - ED * .002), look=tuple(ED), size=.056, top='#6a2a18', low='#ffc860', tilt=0, lid=.014, glow=.5, lash='#2a141c', pupil='#0a0608')
K.freeze()
# ================================================================ the wall: level bands that run through the whole animal
BW = np.array([X(q) for q in ('#b04a34', '#d88a4e', '#c4603f', '#e8b47c', '#a8443a', '#cf7a48', '#bc5638', '#dca06a', '#8a3a48', '#c86a50')])
LV = np.cumsum(np.random.default_rng(12).choice([.022, .034, .05, .08, .12], 80, p=[.2, .25, .25, .2, .1]))
def strata(P, N, k=.075, seed=0):      # colour, height and how near the next joint is
    A = absx(P); w = noise3(A + seed, 1.9, 3) - .5; g = noise3(A * V(1, 3, 1), 14., 3) - .5; y = A[:, 1] + .10 * w + .03 * A[:, 2] + .2; i = np.clip(np.searchsorted(LV, y), 1, 78); u = (y - LV[i - 1]) / (LV[i] - LV[i - 1]); k = LV[i] - LV[i - 1]; h_ = (h01(i, 2) * 997).astype(int) % len(BW); c = BW[h_]; nx = BW[(h01(i + 1, 2) * 997).astype(int) % len(BW)]; pv = BW[(h01(i - 1, 2) * 997).astype(int) % len(BW)]; c = mix(mix(c, nx, .5 * smooth(.012, 0, (1 - u) * k)), pv, .5 * smooth(.012, 0, u * k)); c = c * (1 + .8 * g + .5 * (noise3(A * V(1, .12, 1), 16., 3) - .5) + .20 * (noise3(A, 60., 2) - .5))[:, None]; j = np.exp(-((1 - u) * k / .009) ** 2); c = mix(c, X('#6a2c48'), j * .5); lo = smooth(.80, .10, A[:, 1]); c = mix(c, c * .55 + X('#6a3a68') * .40, lo * .60); return c, .030 * (h01(i, 5) - .5) - .014 * j + .006 * g, j
def wallst(P, N, x):
    i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); c, hm, j = strata(P, N); g = noise3(P, 40., 2) - .5; ed = smooth(.30, .02, u + .3 * g); c = c * (1 + .22 * (h01(i, 3) - .5))[:, None]; c = mix(c, X('#ffd8a8'), ed * .4); m = smooth(.62, .85, N[:, 1] + .5 * g) * smooth(1.2, 1.5, P[:, 1]); c = mix(c, ramp(['#2f6a4a', '#7ab05a', '#d0dc80'], np.clip(.5 + g * 1.6, 0, 1)), m * .55); return c, hm * .5, np.full(len(P), .88), 0 * c
raw = stone(['#a8586a', '#f0c0a0', '#fff0dc', '#ffffff'], 6., .5, .6, .7, rim='#ffffff', strata=((.2, 1, .1), .05, ['#e89a7a', '#fff0dc', '#c8708a', '#ffe0b8'], .45), seed=4)
inarch = lambda P, m=1.0: (np.linalg.norm((P - AC) / (AS + V(0, .05, .05) * m) * V(0, 1, 1), axis=1) < 1.05 * m)
P, N, r = K.seeds((0, .80, -1.10), (.62, 2.0, .98), lambda P: .155 + .05 * noise3(P, 2., 2), lambda P, N: (P[:, 1] > .92) & ~inarch(P) & (N[:, 0] + np.maximum(N[:, 1], 0) > .30) & (np.abs(P[:, 0]) > .10 * (P[:, 1] > 1.6)) & (P[:, 2] < .80), seed=5); print('blocks', len(P)); TOPS = K.mosaic(P, N, r, wallst, lambda p: 'chest' if p[2] > .30 else 'spine' if p[2] > -.42 else 'hips', thick=lambda P, N: .045 + .050 * h01(np.round(P[:, 1] / .15), 3), gap=.004, bevel=.07, tilt=.05, sink=.045, most=1.05, seed=3)
MES = []
for i, (x, z, ht, rad) in enumerate(((.25, .42, .34, .13), (.27, .10, .25, .12), (.24, -.22, .46, .15), (.23, -.55, .30, .13), (.17, -.80, .20, .10), (.36, .26, .14, .08), (.35, -.40, .17, .08))):
    for sx in (1, -1):
        hh = ht * (1. if sx > 0 else (.72 if i % 2 else 1.18)); q, n = K.hit(V(x * sx * .7, 1.30, z + .06 * (sx < 0)), V(sx * .25, 1, 0), 1.); bn_ = 'chest' if z > .30 else 'spine' if z > -.42 else 'hips'; MES.append((K.crag(q - V(0, .07, 0), [(0, rad * 1.45), (hh * .18, rad * 1.22), (hh * .26, rad * .98), (hh * .52, rad * .92), (hh * .58, rad * .78), (hh * .93, rad * .74), (hh, rad * .66)], 9, 60 + i * 2 + (sx > 0), wallst, bn_), bn_))
for i, a in enumerate(np.linspace(.06, .94, 11)):      # voussoirs: the arch is framed with standing stones, inside and out
    q = np.pi * a; p0 = AC + V(0, np.sin(q) * (AS[1] + .035), -np.cos(q) * (AS[2] + .035)); o_, n_ = K.hit(p0 + V(.9, 0, 0), V(-1, 0, 0), 1.2) if False else (p0 + V(.40 + .02 * (i % 2), 0, 0), V(1, 0, 0)); K.poly_slab(np.array([(-.055, -.045), (.055, -.045), (.062, .050), (-.062, .050)]) * (1.05 if i % 2 else .92), -.10, .045 + .014 * (i % 3), wallst, 'spine', True, frame=np.stack([V(0, np.cos(q), np.sin(q)), V(1, 0, 0), V(0, np.sin(q), -np.cos(q))], 1), o=o_, bevel=.12, jag=.004, seed=i)
# ledges: the hard layers stand out from the soft ones as broken rims, on the legs, breast and haunches
rg = np.random.default_rng(21)
def ledge(c, ax, bone, n, out, th, a0=0., a1=360., seed=0, rough=.55, far=.9, mirror=True, inner=-9.):
    R = align(ax, (0, 0, 1)); g = np.random.default_rng(seed); st = np.radians(a1 - a0) / n
    for i in range(n):
        if g.uniform() < rough * .45: continue      # here the rim has fallen off
        aa = np.radians(a0) + st * (i + np.linspace(.02, .98, 4)); P_ = []
        for a in aa: d = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); q, nn = K.hit(V(*c), d, far); P_.append((q, d))
        if min(q[0] for q, d in P_) < inner: continue      # a rim of the leg never lies under the belly
        o_ = out * g.uniform(.55, 1.25); t_ = th * g.uniform(.8, 1.2); dy_ = g.uniform(-.018, .018); P_ = [(q + R[:, 1] * dy_, d) for q, d in P_]; inn = [q - d * .045 for q, d in P_]; ou = [q + d * o_ * (1 if 0 < k < 3 else .8) * g.uniform(.85, 1.1) for k, (q, d) in enumerate(P_)]; U = R[:, 1]; bv = min(.35 * t_, .012)
        lo = inn + ou[::-1]; ctr = np.mean(lo, 0); rows = [np.array(lo) - U * t_ * .5, np.array(lo) + U * (t_ * .5 - bv), np.array([ctr + (z - ctr) * (1 - bv * 1.2 / max(.03, np.linalg.norm(z - ctr))) for z in lo]) + U * t_ * .5]; k = 8; v = np.vstack(rows + [ctr[None] - U * t_ * .5, ctr[None] + U * t_ * .5]); f = [t for l in (0, 1) for j in range(k) for t in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])] + [[24, (j + 1) % k, j] for j in range(k)] + [[25, 16 + j, 16 + (j + 1) % k] for j in range(k)]
        K.put(v, ek.outer(v, np.array(f), ctr), np.r_[np.full(8, .3), np.full(8, .05), np.full(8, .12), .9, .95], wallst, bone, mirror)
for bn, P, ys in (('f', FL, (.24, .335, .455, .54, .70, .82)), ('b', BL, (.25, .35, .43, .58, .68, .80))):
    for i, y in enumerate(ys): t = np.clip((P[0][1] - y) / (P[0][1] - P[2][1]), 0, 1); c = lerp(P[0], P[1], np.clip((P[0][1] - y) / (P[0][1] - P[1][1]), 0, 1)) if y > P[1][1] else lerp(P[1], P[2], (P[1][1] - y) / (P[1][1] - P[2][1])); ledge(c, (.05 * np.sin(i * 2), 1, .05 * np.cos(i * 3)), bn + ('aR' if y > P[1][1] + .02 else 'bR'), 6, (.014, .036, .010, .026)[(i * 3) % 4], (.024, .060, .018, .040)[(i * 3) % 4], seed=i * 7 + (bn == 'b') * 50, far=.42, inner=.15, rough=1.15, a0=i * 47., a1=i * 47. + 360)
# ================================================================ ears: thin sheets of weathered sandstone, layers running through, the rim broken
EA = h(.215, .16, -.14); K.pair('ear', 'head', EA)
eo_ = unit(V(.90, .0, -.42)); en = unit(V(.42, .05, .90)); EF = np.stack([eo_, en, np.cross(eo_, en)], 1); EF[:, 2] *= np.sign(EF[1, 2]); RIM = catmull([V(.0, .28, 0), V(.22, .42, 0), V(.52, .42, 0), (.74, .22, 0), V(.80, -.10, 0), V(.68, -.42, 0), V(.46, -.70, 0), V(.24, -.80, 0), V(.12, -.52, 0), V(.0, -.14, 0)], 58)[:, :2] * H; g = np.random.default_rng(5); no_ = noise3(np.c_[np.arange(58) * .23, np.zeros(58), np.zeros(58)], 1., 2) - .5; RIM = RIM - (RIM - V(.05, -.05) * H) * (np.maximum(no_, 0) * .60 + .010 * g.uniform(size=58))[:, None]
def earp(P, N, x):      # layers of the sheet: soft ones are worn back, hard ones stand
    A = absx(P); q = (A - EA) @ EF; w = noise3(A, 3., 3) - .5; y = q[:, 2] + .06 * w + .10 * q[:, 0] + 2.; i = np.clip(np.searchsorted(LV, y * 1.6 % 3.6), 1, 78); g = noise3(A @ EF * V(2, 2, 14), 5., 3) - .5; c = BW[(h01(i, 2) * 997).astype(int) % len(BW)] * (1.05 + .7 * g)[:, None]; r_ = np.linalg.norm(q[:, [0, 2]], axis=1) / (.75 * H); c = mix(c, X('#ffd2a0'), smooth(.55, 1., x) * .55); c = mix(c, X('#6a2a50'), smooth(.45, .05, r_) * .5); th = smooth(.4, 1., r_); return c, .016 * (h01(i, 5) - .5) + .008 * g, np.full(len(P), .9), X('#ff8a4a') * (.10 * th)[:, None]
nr = 9; vv, xs = [], []
for sg in (1, -1):
    for k in np.linspace(0, 1, nr): q = V(.05, -.05) * H + (RIM - V(.05, -.05) * H) * k; bend = .10 * H * np.sin(np.clip(q[:, 0] / (.8 * H), 0, 1) * 2.6) + .045 * H * np.sin(q[:, 1] / H * 7 + 1) * k ** 2; vv.append(EA + q[:, :1] * EF[:, 0] + q[:, 1:] * EF[:, 2] + EF[:, 1] * (bend + sg * lerp(.042, .024, k ** 3))[:, None]); xs.append(np.full(58, k))
vv = np.vstack(vv); f = np.array([t for s_ in (0, 1) for i in range(nr - 1) for j in range(58) for t in ((lambda a, b_, c, d: ([a, b_, c], [b_, d, c]) if s_ else ([a, c, b_], [b_, c, d]))(*(s_ * nr * 58 + z for z in (i * 58 + j, i * 58 + (j + 1) % 58, (i + 1) * 58 + j, (i + 1) * 58 + (j + 1) % 58))))] + [t for j in range(58) for t in ((lambda a, b_, c, d: ([a, b_, c], [b_, d, c]))((nr - 1) * 58 + j, (nr - 1) * 58 + (j + 1) % 58, (2 * nr - 1) * 58 + j, (2 * nr - 1) * 58 + (j + 1) % 58))]); nn = np.cross(vv[f[60, 1]] - vv[f[60, 0]], vv[f[60, 2]] - vv[f[60, 0]]); f = f if nn @ EF[:, 1] > 0 else f[:, ::-1]; K.put(vv, f, np.concatenate(xs), earp, 'earR', True, hard=False)
# ================================================================ tusks: raw stone, three pieces each
TP = catmull([h(.080, -.085, .07), h(.136, -.21, .30), h(.185, -.36, .50), h(.200, -.38, .78), h(.150, -.22, 1.04)], 13)
q = sweep([TP[0] - unit(TP[1] - TP[0]) * .05] + list(TP), np.r_[.056, np.interp(np.linspace(0, 1, 13), [0, .3, .7, 1], [.056, .050, .034, .005])], n=48, seg=12, up=(0, 1, 0)); g_ = np.random.default_rng(4); K.put(q[0], q[1], .5, raw, 'head', True, hard=False)      # one raw splinter each, chipped along its length
# the ring in the curl of the trunk
RC_ = np.mean([h(*q) for q in TR[5:9]], 0) + V(0, .0, -.03); K.ringstone(h(0, -1.035, .815), V(1, 0, 0), .036, .080, .060, raw, 'trunk5', n=7, gap=.06, mirror=False, seed=3)
# ================================================================ the river: up the trunk, over the brow, along the back, down through the arch
def river(P, N, x):      # x 0 at the bank, 1 in midstream
    w = noise3(P * V(1, .22, .22), 40., 3) - .5; g = noise3(P * V(1, .3, .3), 110., 3) - .5; u = np.clip(x, 0, 1); fo = np.clip(smooth(.40, .10, u + .9 * w) * .95 + smooth(.10, .24, w + .6 * g) * .9, 0, 1); c = ramp(['#0a5468', '#16929c', '#48d8cc', '#c0fff4'], np.clip(.74 - .36 * u + 1.3 * w + .4 * g, 0, 1)); c = mix(c, X('#f0fffa'), fo * .85); return c, .014 * w + .006 * g, np.full(len(P), .42), c * (.16 + .20 * fo)[:, None]
def stream(C, U, W, bone, lift=.007):      # a strip that lies on the skin: C middles, U out directions, W half widths; bone: name for every row
    n = len(C); m = 7; q = np.linspace(-1, 1, m); T_ = unit3(np.gradient(C, axis=0)); S_ = unit3(np.cross(T_, U)); rows = []
    for i in range(n):
        wob = 1 + .16 * np.sin(i * .9) + .10 * np.sin(i * 2.3); Q = C[i] + S_[i] * (q * W[i] * wob)[:, None]; Q = K.skinpoint(Q, .05) if lift else Q; rows.append(Q + U[i] * lift * (1 - .75 * np.abs(q) ** 3)[:, None])
    G = np.array(rows); xs = 1 - np.abs(q)
    for bn_ in dict.fromkeys(bone):
        ii = [i for i in range(n) if bone[i] == bn_]; a, c = max(0, ii[0] - 1), min(n - 1, ii[-1] + 1); v = G[a:c + 1].reshape(-1, 3); f = np.array([t for i in range(c - a) for j in range(m - 1) for t in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j])]); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if nn @ U[a] > 0 else f[:, ::-1]; K.put(v, f, np.tile(xs, c - a + 1), river, bn_, hard=False)
def fall(P, N, x):
    w = noise3(P * V(1, .10, 1), 46., 3); g = noise3(P * V(1, .25, 1), 18., 2) - .5; k = np.clip(w * 1.5 - .25 + .5 * g, 0, 1); c = ramp(['#1fb0c0', '#8ff4ea', '#ffffff'], k); al = np.clip(.50 + .6 * k - .55 * (1 - x) ** 2, .05, .96); return c, .004 * w, al, c * (.26 + .3 * k)[:, None]
for i, (dz, w0, w1) in enumerate(((0, .10, .15), (.12, .035, .06), (-.13, .04, .06))):      # from the ceiling of the arch down to its sill
    yt, yb = AC[1] + AS[1] * .99, AC[1] - .315; t = np.linspace(0, 1, 16); u = np.linspace(-1, 1, 7); v = np.array([V(.16 * np.sin(s_ * 1.4) * (1 - a * a) * .3 + .05, lerp(yt, yb, s_), AC[2] + dz + a * lerp(w0, w1, s_)) for s_ in t for a in u]); f = np.array([q for r_ in range(15) for c_ in range(6) for q in ([r_ * 7 + c_, r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_], [r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_ + 1, (r_ + 1) * 7 + c_])]); K.glass(np.vstack([v, v - V(.004, 0, 0)]), np.vstack([f, f[:, ::-1] + len(v)]), np.tile(1 - np.abs(u), 32), fall, 'spine', hard=False)
# ================================================================ little trees on the shelves
def leafp(P, N, x): g = noise3(P, 60., 2) - .5; return ramp(['#1f4a3a', '#3f8a52', '#a8cc6a'], np.clip(.45 + .4 * N[:, 1] + .8 * g, 0, 1)), .002 * g, np.full(len(P), .9), np.zeros((len(P), 3))
for i, (t_, bn_) in enumerate(MES): K.wood(t_, 4, bn_, .085, .05, 30 + i, needles, lambda P, N: P[:, 1] > t_[..., 1].min() + .1 * np.ptp(t_[..., 1]))
def fall2(P, N, x): c, hm, al, e = fall(P, N, x); k = smooth(PF[-1, 1] - .10, PF[-1, 1] + .22, P[:, 1] + .20 * (noise3(P * V(1, .12, 1), 60., 2) - .5)); return c, hm, np.clip(al * k, 0, .96), e * k[:, None]      # breaks up into nothing
t = np.linspace(0, 1, 28); PF = np.array([tp + td * .03 + V(0, .10 * a - (tp[1] + .16) * .46 * a * a, .24 * a) for a in t])      # and off the tip it falls free, two strands that thin out
for sx, w_ in ((.0, .040), (.030, .022), (-.028, .020)):
    u = np.linspace(-1, 1, 7); WF = w_ * (.55 + 1.1 * t) * np.clip((1 - t) / .22, 0, 1) ** .5; v = np.array([p + V(1, 0, .2) * w * q + V(sx * a, 0, 0) + V(0, 0, .4) * w * (1 - q * q) for p, w, a in zip(PF, WF, t) for q in u]); f = np.array([z for r_ in range(27) for c_ in range(6) for z in ([r_ * 7 + c_, r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_], [r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_ + 1, (r_ + 1) * 7 + c_])]); K.glass(np.vstack([v, v - V(0, 0, .004)]), np.vstack([f, f[:, ::-1] + len(v)]), np.tile(1 - np.abs(u), 56), fall2, 'trunk7', hard=False)
gf = np.random.default_rng(6)
def foam(P, N, x): g = noise3(P, 50., 2) - .5; c = ramp(['#8fd8e0', '#e8ffff', '#ffffff'], np.clip(.55 + .4 * N[:, 1] + g, 0, 1)); return c, .004 * g, np.full(len(P), .5), c * .10
for i in range(11): v_, f_ = ek.blob(np.random.default_rng(300 + i), 1); k_ = i / 10; K.put(v_ / np.linalg.norm(v_, axis=1).mean() * lerp(.013, .005, k_) * V(1, 1.35, 1) + PF[-6] + V(gf.uniform(-.045, .045), -.03 - .16 * k_, .02 + .05 * k_ + gf.uniform(-.03, .03)), f_, .5, foam, 'trunk7', hard=False)      # the last of it falls as drops, never touching a ground that is not there
for i in range(9):      # the spring: a small basin of rocks, open where the water leaves
    a = np.radians(-50 + i * 35); q = front(.104 * np.cos(a), .138 + .070 * np.sin(a)); print('EO', EO.round(3), 'RV', ((RV[:4] - hc) / H).round(3).tolist()) if i == 4 else 0
    K.chunk(q, (.027 + .008 * np.sin(i * 2.3)), wallst, 'head', 500 + i, (1.15, .9, 1.), 10)
# ================================================================ painting
eo = V(*EO)
def skin(A, N, q, P):
    c, hm, j = strata(A, N); RD, ri = RT.query(P); ri = ri / 299.; bw = lerp(.044, .015, ri) * (.9 + .9 * (noise3(P * V(0, 1, 1), 9., 2) - .5)) * smooth(-.01, .05, ri + .01); fl = noise3(np.c_[P[:, 0] * 13. + .5 * np.sin(ri * 26), ri * 1.5, 0 * ri], 9., 3) - .5; g_ = noise3(P, 80., 2) - .5; wt = smooth(bw + .004, bw - .002, RD); bank = smooth(bw + .026, bw + .004, RD) * (1 - wt); u_ = np.clip(1 - RD / bw, 0, 1); fo = np.clip(smooth(.26, .02, u_ + 1.5 * fl) * .8 + smooth(.10, .20, fl + .5 * g_), 0, 1); wc = mix(ramp(['#0a5468', '#16929c', '#48d8cc', '#c0fff4'], np.clip(.66 - .30 * u_ + 1.4 * fl, 0, 1)), X('#f4fffc'), fo * .85); c = mix(c, c * .45 + X('#24505a') * .25, bank * .8); c = mix(c, wc, wt); ia = smooth(1.12, 1.0, np.linalg.norm((A - AC) / AS * V(0, 1, 1), axis=1)) * (np.abs(A[:, 0]) < .42); c = mix(c, c * .75 + X('#2fc8c0') * .22, ia); return np.ones(len(A)), c, .06 * ia + .16 * wt
K.pal('claw', ['#8a4a5a', '#f0c8a8', '#fff0dc'], rough=.7)
K.coat('#d8785a', '#c8603e', '#8a4070', tex='smooth', size=.06, relief=.6, tone=.05, gap=.0, mouthc='#5a2038', rough=.88, marks=[skin, K.m_head('#7a3030', eo, (.070, .052, .07), .35)])
for bn, P in (('fcR', FL), ('bcR', BL)):
    for a in np.linspace(-1., 1., 5): K.shard(P[2] + V(np.sin(a) * .222, -.118, .02 + np.cos(a) * .222), V(np.sin(a), -.2, np.cos(a)), .055, .038, raw, bn, True, sides=5, seed=int(a * 9 + 20), flat=.75)
# ================================================================ pose: it walks, slowly, and has just turned its head
D = np.radians
K.pose = {'hips': [0, 0, D(-3)], 'chest': [0, D(4), D(2)], 'neck': [D(2), D(10), 0], 'head': [D(3), D(12), D(-5)], 'earR': [0, D(-10), D(4)], 'earL': [0, D(-16), D(-6)], 'trunk1': [0, D(6), D(5)], 'trunk2': [0, D(6), D(7)], 'trunk3': [0, D(4), D(7)], 'faR': [D(6), 0, D(2)], 'fbR': [D(-2), 0, 0], 'fcR': [D(-4), 0, 0], 'faL': [D(-34), 0, D(3)], 'fbL': [D(52), 0, 0], 'fcL': [D(18), 0, 0], 'baR': [D(-12), 0, 0], 'bbR': [D(10), 0, 0], 'bcR': [D(2), 0, 0], 'baL': [D(14), 0, 0], 'bbL': [D(2), 0, 0], 'bcL': [D(-16), 0, 0], 'tail1': [0, D(-10), D(6)]}
from wonder import wonder
wonder(K, trace='ripples', power='spine', reach=.5)
from solid import solid; solid(K)
print('TRI', TC.most_common(16)); K.save(res=.0095, tris=40000, head_tex=3.0)
