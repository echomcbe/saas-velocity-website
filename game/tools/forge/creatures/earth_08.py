"""EARTH 8. STRATUSK, the Canyon That Digs. A river cut this canyon, and when the river dried the canyon stood up and went to look for it. It found it: the water runs in it again, uphill, because here it goes where it is wanted.
ONE IDEA: a walking canyon with a natural arch right through its ribs; one looks through the giant and sees the sky on the other side.
Impossible body: banded walls instead of hide, two slabs of sandstone for ears, raw stone for tusks, and a window where the heart should be. What cannot be: a river that climbs the trunk, runs along the back and falls through the arch.
Power: the river and the ground it remembers (Dig the Well, Sixty Years of Memory); the bands light up turquoise from the feet when it calls water.
Outline: a high back over an open arch, two square ears, the trunk rolled round a stone ring. Ring: the pebble ring in the trunk. Motif: the level band that runs through every part.
60 terracotta rose and ochre / 20 violet shade / 15 turquoise / 5 cream. SIZE: small old eyes, legs like towers, juniper trees like moss on the shelves. Differs from all others: the only one with a hole through it; heavy, high and square."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#4ff0e0'; H = .78
K = Rock('earth_08'); K.shade = (.56, .42, .58); b = K.b; B = b.bone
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
K._e('head', (0, .10, -.06), (.27, .27, .28), .08); K._e('head', (.11, .27, -.02), (.14, .13, .17), .08); K._e('head', (0, .02, .18), (.17, .22, .17), .08); K._e('head', (.15, -.12, .10), (.11, .17, .15), .07); K._c('head', (.10, -.13, .20), (.14, -.21, .33), .085, .070, .05); K._e('jaw', (0, -.27, .13), (.095, .080, .16), .05); K.nz = .36; K.nos = []
TR = [(0, .02, .26), (0, -.20, .43), (0, -.48, .50), (0, -.76, .52), (0, -.98, .62), (0, -1.05, .82), (0, -.92, .98), (0, -.74, .96), (0, -.68, .82)]; K.trunk(TR, (.150, .128, .108, .094, .082, .072, .062, .052, .044), nb=8)
K.mouth(-.225, .06, .30, .012, .16, -6.)
K.freeze(); ED = unit(V(.86, .06, .50)); p, n = K.hit(h(0, .055, .155), ED, .6); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .010)), V(.056, .042, .020) * H, .020 * H, R_); b.ell('head', h(*(EO - ED * .028)), V(.054, .040, .033) * H, .010 * H); b.ell('head', h(*(EO + V(0, .052, -.005))), V(.060, .024, .080) * H, .03 * H, rot(4, 24, -10))
EYES['elder'] = [(-1.04, -.20), (-.60, .10), (.0, .22), (.60, .20), (1.06, .06), (.76, -.32), (.28, -.52), (-.26, -.54), (-.76, -.40)]
K.look('elder', at=tuple(EO - ED * .002), look=tuple(ED), size=.056, top='#6a2a18', low='#ffc860', tilt=0, lid=.014, glow=.5, lash='#2a141c', pupil='#0a0608')
K.freeze()
# ================================================================ the wall: level bands that run through the whole animal
BW = np.array([X(q) for q in ('#b04a34', '#d88a4e', '#c4603f', '#e8b47c', '#a8443a', '#cf7a48', '#bc5638', '#dca06a', '#8a3a48', '#c86a50')])
LV = np.cumsum(np.random.default_rng(12).choice([.022, .034, .05, .08, .12], 80, p=[.2, .25, .25, .2, .1]))
def strata(P, N, k=.075, seed=0):      # colour, height and how near the next joint is
    A = absx(P); w = noise3(A + seed, 1.9, 3) - .5; g = noise3(A * V(1, 3, 1), 14., 3) - .5; y = A[:, 1] + .10 * w + .03 * A[:, 2] + .2; i = np.clip(np.searchsorted(LV, y), 1, 78); u = (y - LV[i - 1]) / (LV[i] - LV[i - 1]); k = LV[i] - LV[i - 1]; h_ = (h01(i, 2) * 997).astype(int) % len(BW); c = BW[h_]; c = c * (1 + .8 * g + .5 * (noise3(A * V(1, .12, 1), 16., 3) - .5) + .20 * (noise3(A, 60., 2) - .5))[:, None]; j = np.exp(-((1 - u) * k / .006) ** 2); c = mix(c, X('#4a1f48'), j * .7); lo = smooth(.95, .25, A[:, 1]); c = mix(c, c * .45 + X('#6a2f7a') * .50, lo * .75); return c, .030 * (h01(i, 5) - .5) - .014 * j + .006 * g, j
def wallst(P, N, x):
    i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); c, hm, j = strata(P, N); g = noise3(P, 40., 2) - .5; ed = smooth(.30, .02, u + .3 * g); c = c * (1 + .22 * (h01(i, 3) - .5))[:, None]; c = mix(c, X('#ffd8a8'), ed * .4); m = smooth(.62, .85, N[:, 1] + .5 * g) * smooth(1.2, 1.5, P[:, 1]); c = mix(c, ramp(['#2f6a4a', '#7ab05a', '#d0dc80'], np.clip(.5 + g * 1.6, 0, 1)), m * .55); return c, hm * .5, np.full(len(P), .88), 0 * c
raw = stone(['#a8586a', '#f0c0a0', '#fff0dc', '#ffffff'], 6., .5, .6, .7, rim='#ffffff', strata=((.2, 1, .1), .05, ['#e89a7a', '#fff0dc', '#c8708a', '#ffe0b8'], .45), seed=4)
inarch = lambda P, m=1.0: (np.linalg.norm((P - AC) / (AS + V(0, .05, .05) * m) * V(0, 1, 1), axis=1) < 1.05 * m)
P, N, r = K.seeds((0, .80, -1.10), (.62, 2.0, .98), lambda P: .155 + .05 * noise3(P, 2., 2), lambda P, N: (P[:, 1] > .92) & ~inarch(P) & (N[:, 0] + np.maximum(N[:, 1], 0) > .30) & (np.abs(P[:, 0]) > .10 * (P[:, 1] > 1.6)) & (P[:, 2] < .80), seed=5); print('blocks', len(P)); TOPS = K.mosaic(P, N, r, wallst, lambda p: 'chest' if p[2] > .30 else 'spine' if p[2] > -.42 else 'hips', thick=lambda P, N: .045 + .050 * h01(np.round(P[:, 1] / .15), 3), gap=.012, bevel=.12, tilt=.10, sink=.03, most=1.0, seed=3)
MES = []
for i, (x, z, ht, rad) in enumerate(((.25, .42, .34, .13), (.27, .10, .25, .12), (.24, -.22, .46, .15), (.23, -.55, .30, .13), (.17, -.80, .20, .10), (.36, .26, .14, .08), (.35, -.40, .17, .08))):
    for sx in (1, -1):
        hh = ht * (1. if sx > 0 else (.72 if i % 2 else 1.18)); q, n = K.hit(V(x * sx * .7, 1.30, z + .06 * (sx < 0)), V(sx * .25, 1, 0), 1.); bn_ = 'chest' if z > .30 else 'spine' if z > -.42 else 'hips'; MES.append((K.crag(q - V(0, .07, 0), [(0, rad * 1.45), (hh * .18, rad * 1.22), (hh * .26, rad * .98), (hh * .52, rad * .92), (hh * .58, rad * .78), (hh * .93, rad * .74), (hh, rad * .66)], 9, 60 + i * 2 + (sx > 0), wallst, bn_), bn_))
for i, a in enumerate(np.linspace(.06, .94, 11)):      # voussoirs: the arch is framed with standing stones, inside and out
    q = np.pi * a; p0 = AC + V(0, np.sin(q) * (AS[1] + .035), -np.cos(q) * (AS[2] + .035)); o_, n_ = K.hit(p0 + V(.9, 0, 0), V(-1, 0, 0), 1.2) if False else (p0 + V(.40 + .02 * (i % 2), 0, 0), V(1, 0, 0)); K.poly_slab(np.array([(-.055, -.045), (.055, -.045), (.062, .050), (-.062, .050)]) * (1.05 if i % 2 else .92), -.10, .045 + .014 * (i % 3), wallst, 'spine', True, frame=np.stack([V(0, np.cos(q), np.sin(q)), V(1, 0, 0), V(0, np.sin(q), -np.cos(q))], 1), o=o_, bevel=.12, jag=.004, seed=i)
# ================================================================ ears: two broken slabs of layered sandstone
EA = h(.215, .16, -.14); K.pair('ear', 'head', EA)
EQ = np.array([(.0, .30), (.30, .44), (.62, .36), (.74, .06), (.66, -.30), (.44, -.62), (.22, -.70), (.10, -.36), (-.02, -.08)]) * H; eo_ = unit(V(.90, .0, -.42)); en = unit(V(.42, .05, .90)); EF = np.stack([eo_, en, np.cross(eo_, en)], 1); EF[:, 2] *= np.sign(EF[1, 2])
for i, (k, y0, y1) in enumerate(((1., -.040, -.008), (.86, -.006, .022), (.66, .024, .046))): q = EQ * k + V(.02, .02) * i * H * .6; q = q + np.random.default_rng(i).uniform(-.02, .02, q.shape); K.poly_slab(q, y0, y1, wallst, 'earR', True, frame=EF, o=EA, bevel=.05, jag=.006, seed=i)
# ================================================================ tusks: raw stone, three pieces each
TP = catmull([h(.135, -.20, .30), h(.185, -.36, .50), h(.200, -.38, .78), h(.150, -.22, 1.04)], 13)
for i, (a, c, r_) in enumerate(((0, 5, .056), (4, 9, .048), (8, 12, .036))): d = TP[c] - TP[a]; K.shard(TP[a] - unit(d) * .03, d, np.linalg.norm(d) * 1.22, r_, raw, 'head', True, sides=6, seed=20 + i, point=.30 if i < 2 else .75, base=.9)
# the ring in the curl of the trunk
RC_ = np.mean([h(*q) for q in TR[5:9]], 0) + V(0, .0, -.03); K.ringstone(h(0, -.865, .865), V(1, 0, 0), .040, .088, .070, raw, 'trunk7', n=7, gap=.06, mirror=False, seed=3)
# ================================================================ the river: up the trunk, over the brow, along the back, down through the arch
def river(P, N, x):      # x 0 at the bank, 1 in midstream
    w = noise3(P * V(1, .22, .22), 40., 3) - .5; g = noise3(P * V(1, .3, .3), 110., 3) - .5; u = np.clip(x, 0, 1); fo = np.clip(smooth(.34, .08, u + .8 * w) * .9 + smooth(.16, .30, w + .5 * g) * .8, 0, 1); c = ramp(['#06384e', '#0f7488', '#2fc4c0', '#a8fff0'], np.clip(.62 - .5 * u + 1.3 * w + .4 * g, 0, 1)); c = mix(c, X('#f0fffa'), fo * .75); return c, .014 * w + .006 * g, np.full(len(P), .16), c * (.08 + .20 * fo)[:, None]
def stream(C, U, W, bone, lift=.007):      # a strip that lies on the skin: C middles, U out directions, W half widths; bone: name for every row
    n = len(C); m = 7; q = np.linspace(-1, 1, m); T_ = unit3(np.gradient(C, axis=0)); S_ = unit3(np.cross(T_, U)); rows = []
    for i in range(n):
        wob = 1 + .16 * np.sin(i * .9) + .10 * np.sin(i * 2.3); Q = C[i] + S_[i] * (q * W[i] * wob)[:, None]; Q = K.skinpoint(Q, .05) if lift else Q; rows.append(Q + U[i] * lift * (1 - .75 * np.abs(q) ** 3)[:, None])
    G = np.array(rows); xs = 1 - np.abs(q)
    for bn_ in dict.fromkeys(bone):
        ii = [i for i in range(n) if bone[i] == bn_]; a, c = max(0, ii[0] - 1), min(n - 1, ii[-1] + 1); v = G[a:c + 1].reshape(-1, 3); f = np.array([t for i in range(c - a) for j in range(m - 1) for t in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j])]); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if nn @ U[a] > 0 else f[:, ::-1]; K.put(v, f, np.tile(xs, c - a + 1), river, bn_, hard=False)
tc = catmull([h(*q) for q in TR], 60); tt = np.linspace(0, 1, 60); tU = unit3(np.cross(np.gradient(tc, axis=0), np.tile(V(-1, 0, 0), (60, 1)))); tU = tU * (1 if tU[10, 2] > 0 else -1); pts, ups, bns = [], [], []
for i in range(46, -1, -1): p, n = K.hit(tc[i], tU[i], .4); pts.append(p); ups.append(n); bns.append(f'trunk{min(7, int(tt[i] * 8))}')
for y, z in ((.10, .26), (.20, .20), (.29, .10), (.335, -.02), (.33, -.14)): p, n = K.hit(h(0, y - .15, z * .5), unit(V(0, y, z * 1.0)), .8); pts.append(p); ups.append(n); bns.append('head')
for z in np.linspace(.98, -.10, 15): p, n = K.hit(V(0, 1.40, z), V(0, 1, 0), 1.); pts.append(p); ups.append(n); bns.append('neck' if z > .80 else 'chest' if z > .25 else 'spine')
C_ = np.array(pts); U_ = np.array(ups) * V(0, 1, 1); W_ = np.r_[np.linspace(.018, .036, 47), np.full(5, .040), np.linspace(.055, .125, 15)]; stream(C_, unit3(U_), W_, bns)
def fall(P, N, x):
    w = noise3(P * V(1, .10, 1), 46., 3); g = noise3(P * V(1, .25, 1), 18., 2) - .5; k = np.clip(w * 1.5 - .25 + .5 * g, 0, 1); c = ramp(['#1fb0c0', '#8ff4ea', '#ffffff'], k); al = np.clip(.50 + .6 * k - .55 * (1 - x) ** 2, .05, .96); return c, .004 * w, al, c * (.26 + .3 * k)[:, None]
for i, (dz, w0, w1) in enumerate(((0, .10, .15), (.12, .035, .06), (-.13, .04, .06))):      # from the ceiling of the arch down to its sill
    yt, yb = AC[1] + AS[1] * .99, AC[1] - .315; t = np.linspace(0, 1, 16); u = np.linspace(-1, 1, 7); v = np.array([V(.16 * np.sin(s_ * 1.4) * (1 - a * a) * .3 + .05, lerp(yt, yb, s_), AC[2] + dz + a * lerp(w0, w1, s_)) for s_ in t for a in u]); f = np.array([q for r_ in range(15) for c_ in range(6) for q in ([r_ * 7 + c_, r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_], [r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_ + 1, (r_ + 1) * 7 + c_])]); K.glass(np.vstack([v, v - V(.004, 0, 0)]), np.vstack([f, f[:, ::-1] + len(v)]), np.tile(1 - np.abs(u), 32), fall, 'spine', hard=False)
# ================================================================ little trees on the shelves
def leafp(P, N, x): g = noise3(P, 60., 2) - .5; return ramp(['#1f4a3a', '#3f8a52', '#a8cc6a'], np.clip(.45 + .4 * N[:, 1] + .8 * g, 0, 1)), .002 * g, np.full(len(P), .9), np.zeros((len(P), 3))
for i, (t_, bn_) in enumerate(MES): K.wood(t_, 4, bn_, .085, .05, 30 + i, needles, lambda P, N: P[:, 1] > t_[..., 1].min() + .1 * np.ptp(t_[..., 1]))
# ================================================================ painting
eo = V(*EO)
def skin(A, N, q, P):
    c, hm, j = strata(A, N); ia = smooth(1.12, 1.0, np.linalg.norm((A - AC) / AS * V(0, 1, 1), axis=1)) * (np.abs(A[:, 0]) < .42); c = mix(c, c * .75 + X('#2fc8c0') * .22, ia); return np.ones(len(A)), c, .06 * ia
K.pal('claw', ['#8a4a5a', '#f0c8a8', '#fff0dc'], rough=.7)
K.coat('#d8785a', '#c8603e', '#8a4070', tex='rock', size=.06, relief=1.2, tone=.18, gap=.4, mouthc='#5a2038', rough=.88, marks=[skin, K.m_line('#5a2038', [eo + V(-.02, -.042, .01), eo + V(.012, -.055, -.05), eo + V(.02, -.03, -.10)], .009, head=True), K.m_line('#5a2038', [eo + V(-.02, .042, .01), eo + V(.015, .052, -.05), eo + V(.03, .02, -.11)], .009, head=True)])
for bn, P in (('fcR', FL), ('bcR', BL)):
    for a in np.linspace(-1., 1., 5): K.shard(P[2] + V(np.sin(a) * .222, -.118, .02 + np.cos(a) * .222), V(np.sin(a), -.2, np.cos(a)), .055, .038, raw, bn, True, sides=5, seed=int(a * 9 + 20), flat=.75)
# ================================================================ pose: it walks, slowly, and has just turned its head
D = np.radians
K.pose = {'neck': [D(2), D(10), 0], 'head': [D(3), D(14), D(-3)], 'earR': [0, D(-8), D(4)], 'earL': [0, D(-14), D(-6)], 'faR': [D(-16), 0, 0], 'fbR': [D(14), 0, 0], 'fcR': [D(2), 0, 0], 'faL': [D(12), 0, 0], 'fbL': [D(-3), 0, 0], 'fcL': [D(-9), 0, 0], 'baR': [D(12), 0, 0], 'bbR': [D(2), 0, 0], 'bcR': [D(-14), 0, 0], 'baL': [D(-12), 0, 0], 'bbL': [D(10), 0, 0], 'bcL': [D(2), 0, 0], 'tail1': [0, D(-10), D(6)]}
from wonder import wonder
wonder(K, trace='ripples', power='spine', reach=.5)
K.save(res=.0095, tris=40000)
