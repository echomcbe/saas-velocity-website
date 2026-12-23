"""EARTH 12. BOULDEROO, the Champion of the Red Dust. It is a gust of red desert that learned to box. Where it means something, in the face, the feet and the fists, the dust has set hard; everywhere else it is still blowing.
ONE IDEA: a boxer whose back, ears and thighs stream off into the wind and whose tail is a whirl of dust standing on the ground.
Impossible body: solid in front, storm behind; the wind lines run through the whole coat. What cannot be: it leans its full weight on a tail that is only turning sand; three stones ride round in it and never fall out.
Power: the two boulder fists, cracked with sunset light (Boulder Jab, One-Two Rocks, Third Round).
Ring: the champion's belt, a ring of fitted grey-violet stones with a round plate and three scratches, one for each round. Motif: the long blown curve.
50 red ochre and coral / 20 cream / 20 dusk violet / 10 gold in the cracks. Differs from all others: the only one standing on two legs, the only soft moving one; tall and open where Ratelgar is low and closed."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffb060'; H = .58
K = Rock('earth_12'); K.shade = (.60, .40, .50); b = K.b; B = b.bone
eyes_with(iris=(.02, -.04, .72), pupil=(.44, .56), edge=.075)
# ================================================================ body: spring legs, narrow waist, a fighter's shoulders
K.S, K.L, K.H = 1.3, .3, H; K.hc = V(0, 1.755, .360); hc = K.hc; h = K.h; N_ = [V(0, 1.46, .10), V(0, 1.62, .18)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .84, -.10]); B('spine', 'hips', [0, 1.00, -.04]); B('chest', 'spine', [0, 1.18, .02]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.10, -.14)); B('jaw', 'head', h(0, -.12, .02))
T = K.tail = [V(0, .78, -.28), V(0, .58, -.52), V(0, .36, -.78), V(0, .20, -1.05), V(0, .22, -1.32), V(0, .42, -1.52)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('hips', [0, .82, -.10], [.215, .230, .245], .10); b.cap('spine', [0, .90, -.06], [0, 1.10, .0], .205, .165, .12); b.ell('chest', [0, 1.27, .050], [.185, .215, .180], .10, rot(12)); b.ell('chest', [0, 1.40, .02], [.140, .11, .125], .08); b.chain(['neck', 'neck', 'head'], [V(0, 1.38, .06)] + N_ + [h(0, -.02, -.08)], [.140, .115, .100, .090], .08)
b.chain([f'tail{i}' for i in range(4)], T[:5], [.175, .135, .098, .060, .012], .09)
L_ = [V(.130, .84, -.08), V(.235, .60, .20), V(.215, .190, -.205), V(.220, .060, .110)]; A_ = [V(.180, 1.360, .070), V(.310, 1.130, .055), V(.310, 1.110, .330)]
for n, P, par in (('b', L_, 'hips'), ('f', A_, 'chest')): K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2])
b.ell('baR', lerp(L_[0], L_[1], .42) + V(.012, .0, -.02), [.135, .265, .200], .08, align(L_[1] - L_[0], (0, 1, 0))); b.cap('baR', L_[0], L_[1], .125, .078, .07); b.ell('bbR', lerp(L_[1], L_[2], .28) + V(0, -.01, -.02), [.062, .150, .078], .05, align(L_[2] - L_[1])); b.cap('bbR', L_[1], L_[2], .072, .040, .04); b.ell('bcR', L_[2] + V(0, 0, -.015), [.042, .050, .046], .02)
b.cap('bcR', L_[2] + V(0, -.03, .02), L_[3], .042, .050, .03); b.ell('bcR', L_[3] + V(0, -.012, .05), [.068, .046, .090], .03)
for x, z, r in ((.004, .330, .038), (.052, .235, .028), (-.040, .200, .022)): b.cap('bcR', L_[3] + V(x * .6, -.012, .06), V(L_[3][0] + x, r * .95, z), r * 1.1, r, .015); K.claws.append(('bcR', V(L_[3][0] + x, r * .9, z + r * .7), V(x * .6, -.08, 1), 2.0 * r / .03))
b.ell('faR', A_[0] + V(.018, -.012, 0), [.085, .105, .100], .07); b.cap('faR', A_[0], A_[1], .082, .062, .05); b.ell('faR', lerp(A_[0], A_[1], .55) + V(0, 0, .025), [.062, .100, .062], .04, align(A_[1] - A_[0])); b.ell('fbR', lerp(A_[1], A_[2], .30), [.076, .125, .078], .04, align(A_[2] - A_[1])); b.cap('fbR', A_[1], A_[2], .064, .052, .04)
K.long(ml=.80, mw=1.0, deep=1.05, brow=1.2, nose=1.12, cheek=1.0); K._e('head', (.0, .10, .02), (.12, .09, .16), .06); K._c('head', (0, .09, .14), (0, .0, .42), .055, .050, .05); K.nos = []
K.freeze(); ED = unit(V(.78, .08, .62)); p, n = K.hit(h(0, .040, .125), ED, .5); EO = (p - hc) / H
RE = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.100, .080, .030) * H, .030 * H, RE); b.ell('head', h(*(EO - ED * .046)), V(.094, .076, .054) * H, .012 * H, RE)
EYES['champ'] = [(-1.04, -.36), (-.56, .10), (.02, .34), (.60, .42), (1.10, .38), (.92, -.10), (.44, -.52), (-.16, -.62), (-.74, -.50)]
K.look('champ', at=tuple(EO - ED * .004), look=tuple(ED), size=.112, top='#5a2414', low='#ffae3a', tilt=2, lid=.024, glow=.25, lash='#2a0f1c', pupil='#0c0508')
K.ear((.085, .165, -.060), (.190, .600, -.200), .105, face=(.45, .1, 1), mid=.06)
K.freeze()
# ================================================================ dust
RD = ['#7a2a5a', '#d8452c', '#f4784a', '#ffc08a']
K.pal('stream', ['#d8452c', '#ee6a44', '#ff9c78', '#c86a9a', '#7a4aa0'], rough=.95, rib='#ffd0a0'); K.pal('whirl', ['#e0502e', '#f8865a', '#ffb890', '#d87a9c', '#8a56a8'], rough=.95); K.pal('fringe', ['#c23a2a', '#ee6f48', '#ffc490'], rough=.9); K.pal('claw', ['#4a2a4a', '#c8b0a8', '#fff0dc'], rough=.6)
wind = lambda p: unit(V(.10 * np.sign(p[0]) * (abs(p[0]) > .05), .10, -1))
rg = np.random.default_rng(3)
def stream(p, n, L, w, bone, rise=.12, out=.10, pal='stream', mirror=True, sway=0.):
    """A blown strip of dust that leaves the body along the wind."""
    s_ = 0 if p[0] < 1e-3 else 1; q = [p - n * w * .5 + V(0, 0, w), p + n * w * .5 + V(0, .02, -.16) * L, p + V(s_ * out * .5, rise * .3 + sway * .10, -.48) * L + n * .03, p + V(s_ * out, rise * .9 - sway * .08, -.78) * L + n * .03, p + V(s_ * out * 1.1, rise * 1.5 + sway * .06, -1.05) * L]; K.hard2(q, [w * .55, w, w * .85, w * .5, w * .02], pal, bone, mirror, flat=.34, n=18, seg=8, up=(0, 1, 0) if abs(n[1]) < .7 else (1, 0, 0))
K.pal('cream', ['#e8b48c', '#ffe6c8', '#fff8ea'], rough=.9); K.pal('red', ['#8a2030', '#dc4a2c', '#ff8a58'], rough=.9); K.pal('coral', ['#c23a2a', '#f4784a', '#ffc08a'], rough=.9); K.pal('dusk', ['#3a1c4e', '#7a3a86', '#d87a9c'], rough=.9)
h1 = lambda P, k: h01(np.round(P[:, 0] * 911) + 17 * np.round(P[:, 1] * 733) + 5 * np.round(P[:, 2] * 577), k); nz = lambda P, k: h1(P, k) - .5
def eyefar(P): d = np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(*EO); return np.hypot((d @ RE[:, 0]) / (.150 * H), (d @ RE[:, 1]) / (.095 * H)) + 9 * ((d @ ED) < -.09 * H)
def inhead(P): return (P[:, 1] > hc[1] - .16) & (P[:, 2] > hc[2] - .16)
def pale(P, N): q = (P - hc) / H; hd = inhead(P); bl = (P[:, 0] + .05 * nz(P, 1) < .115) & (N[:, 2] > .25) & (P[:, 1] > .74); th = (q[:, 1] < -.08 + .05 * nz(P, 2)) & (q[:, 2] < .30); mz = (q[:, 2] > .34 + .1 * nz(P, 3)) & (q[:, 1] < .0); return np.where(hd, th | mz, bl)
def coatpal(P, N): y = P[:, 1] + .25 * nz(P, 4) + .3 * P[:, 2]; w = noise3(P * V(3, 9, 2), 1., 3) + .5 * nz(P, 5); return np.where(pale(P, N), 'cream', np.where(y < .42, 'dusk', np.where((P[:, 2] < -.12) & (w > .60), 'dusk', np.where(w > .52, 'coral', 'red'))))
def blow(P, N): back = smooth(.10, -.15, P[:, 2] - .1 * (P[:, 1] - 1.)); lg = smooth(.80, .55, P[:, 1]); return np.c_[N[:, 0] * .35, lerp(lerp(-.9, -.12, back), -.9, lg), lerp(lerp(-.35, -1., back), -.5, lg)]
def long_(P, N): back = smooth(-.2, .7, -N[:, 2]) * smooth(.45, .75, P[:, 1]); return np.where(np.linalg.norm(P - A_[2], axis=1) < .32, .055, .070 + .150 * back) * np.where(P[:, 1] < .45, .65, 1.)
K.pelt((0, .22, -.75), (.55, 1.72, .55), lambda P, N: ~inhead(P) & ~((np.abs(P[:, 1] - .985) < .055) & (P[:, 0] < .26)) & (np.linalg.norm(P - A_[2], axis=1) > .05), blow, long_, lambda P, N: np.where(P[:, 1] < .5, .030, .037), coatpal, lift=.20, width=.20, m=4, sway=.22, name='coat')
def hflow(P, N): d = unit3(P - h(0, .02, .74)); return d * V(1, .8, 1) + V(0, -.15, -.7)
K.pelt((0, hc[1] - .16, hc[2] - .16), (.30, hc[1] + .28, hc[2] + .45), lambda P, N: inhead(P) & (eyefar(P) > 1.) & (((P - hc)[:, 2] / H) < .54) & (np.abs((P[:, 1] - K.my(P)) / H) > .024) & (((P - hc)[:, 1] / H) < .22), hflow, lambda P, N: lerp(.060, .020, smooth(.0, .45, (P[:, 2] - hc[2]) / H)), lambda P, N: lerp(.020, .0100, smooth(.0, .40, (P[:, 2] - hc[2]) / H)), coatpal, lift=.12, width=.20, m=3, name='head fur')
for i, (t, a) in enumerate([(t, a) for t in (.15, .42, .70) for a in (0., .85)]):      # and in long strands that thin out into nothing
    y = lerp(1.50, .84, t); c = V(0, y, np.interp(y, [.78, 1.1, 1.3, 1.56], [-.08, -.02, .02, .13])); p, n = K.hit(c, V(np.sin(a), .1, -np.cos(a)), .5); p = p if a else p * V(0, 1, 1); stream(p, n if a else unit(n * V(0, 1, 1)), (.46 + .1 * np.sin(i * 2.)) * (1 - .2 * a), .026, 'neck' if y > 1.44 else 'chest' if y > 1.15 else 'spine' if y > .98 else 'hips', .16 - .10 * t, .10, mirror=a > 0, sway=rg.uniform(-1, 1))
# ================================================================ the tail: skin, then strands, then a whirl that stands on the ground
AX = catmull([T[2], T[3], T[4], V(0, .50, -1.56), V(0, .92, -1.62), V(0, 1.36, -1.50)], 120); TX = unit3(np.gradient(AX, axis=0))
def helix(k, t0, t1, turns, r0, r1, w, ph):
    tt = np.linspace(t0, t1, 46); j = (tt * 119).astype(int); T_ = TX[j]; u = np.tile(V(1, 0, 0), (46, 1)); v_ = unit3(np.cross(T_, u)); e = (tt - t0) / (t1 - t0); a = ph + turns * 6.283 * e; R = r0 + (r1 - r0) * e ** 1.3; C = AX[j] + (u * np.cos(a)[:, None] + v_ * np.sin(a)[:, None]) * R[:, None]; O = unit3(C - AX[j]); W = w * np.sin(np.pi * np.clip(e * .86 + .10, 0, 1)) ** .7; Tn = unit3(np.gradient(C, axis=0)); S_ = unit3(np.cross(Tn, O)); m = 9; q = np.linspace(-1, 1, m); vv, sv, xv = [], [], []      # a wide blown ribbon, thicker in the middle
    for sg in (1, -1): vv.append((C[:, None] + S_[:, None] * (W[:, None] * q)[..., None] + O[:, None] * (sg * .012 * (1.05 - np.abs(q))[None] - .10 * W[:, None] * q ** 2)[..., None]).reshape(-1, 3)); sv.append(np.repeat(e, m)); xv.append(np.tile(np.abs(q), 46))
    f = [];
    for g in range(2):
        for i in range(45):
            for l in range(m - 1): a_, b_ = (g * 46 + i) * m + l, (g * 46 + i + 1) * m + l; f += [[a_, b_, a_ + 1], [b_, b_ + 1, a_ + 1]] if g else [[a_, a_ + 1, b_], [b_, a_ + 1, b_ + 1]]
    vv = np.vstack(vv); f = np.array(f); nn = np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]]); f = f if nn @ O[0] > 0 else f[:, ::-1]; K.parts.append(((vv, f, np.c_[np.concatenate(sv) * .999 + 2 * K.T('whirl'), np.concatenate(xv)]), 8, 'tail3', False))
for k in range(5): helix(k, .02 + .05 * k, 1. - .05 * (k % 3), 1.9 + .15 * k, .085, .30 - .03 * (k % 2), .085 - .008 * k, k * 1.257)
grey = stone(['#4a3a5e', '#8a7a96', '#c2b2b8', '#f0e2d6'], 6., .55, .55, .7, rim='#fff2e4', seed=3); crack = stone(['#4a3a5e', '#8a7a96', '#c2b2b8', '#f0e2d6'], 6., .55, .55, .65, rim='#fff2e4', crack=(.085, '#ffa03a', 1.3), seed=6)
for i in range(3): a = i * 2.09 + .4; c = AX[88] + V(np.cos(a) * .37, .05 * i, np.sin(a) * .37); B(f'orb{i}', 'tail4', c); K.chunk(c, .050 - .008 * i, grey, f'orb{i}', seed=30 + i, n=10)
# ================================================================ fists: boulders, cut and cracked
W_ = unit(A_[2] - A_[1]); FC = A_[2] + W_ * .125; R = align(W_, (0, 1, 0)); K.chunk(FC, .150, crack, 'fcR', 4, (1.02, .98, .92), 13, R, True, .10)
for i, x in enumerate((-.080, -.027, .027, .080)): K.chunk(FC + R @ V(x, .105 - abs(x) * .25, .045), .052, crack, 'fcR', 10 + i, (.80, .85, 1.1), 9, R, True)
K.chunk(FC + R @ V(-.115, .02, .055), .058, crack, 'fcR', 20, (.75, 1.2, .8), 9, R, True); K.ringstone(A_[2] + W_ * .012, W_, .044, .078, .046, grey, 'fbR', n=7, seed=3, up=(1, 0, 0))
# ================================================================ the belt
BC = V(0, .985, -.030); ax_ = unit(V(0, 1, -.10)); K.ringstone(BC, ax_, .150, .196, .080, grey, 'spine', n=13, gap=.08, mirror=False, seed=5)
def plate(P, N, x):
    c, hm, r, e = grey(P, N, x); q = (P - PO) @ PR; s_ = np.zeros(len(P))
    for i in (-1, 0, 1): s_ = np.maximum(s_, smooth(.0085, .005, np.abs(q[:, 0] - i * .026 - .12 * q[:, 2])) * smooth(.052, .044, np.abs(q[:, 2])))
    s_ = s_ * (N @ PR[:, 1] > .7); rr = np.hypot(q[:, 0], q[:, 2]); g = np.exp(-((rr - .078) / .005) ** 2) * (N @ PR[:, 1] > .7); s_ = np.maximum(s_, g * .7); c = mix(c, X('#ffb840'), s_); return c, hm - .004 * s_, r, e + X('#ffa030') * (s_ * 1.2)[:, None]
PO = BC + V(0, .0, .182); PR = align(V(0, .10, 1), (0, 1, 0)); a = np.arange(10) / 10 * 6.283; K.poly_slab(np.c_[np.cos(a), np.sin(a)] * .108, -.030, .030, plate, 'spine', frame=PR, o=PO, bevel=.14)
# ================================================================ painting: the wind lines run through everything
def dust(A, N, q, P):
    w = noise3(A * V(1, 1, .6), 2.6, 3) - .5; y = A[:, 1] + .28 * A[:, 2] + .22 * w; ln = noise3(np.c_[A[:, 0] * 10, y * 34, A[:, 2] * 3.0 + A[:, 0]], 1., 3) - .5; fr = smooth(-.45, .25, A[:, 2] + .15 * w); v = np.clip(.40 + .30 * N[:, 1] + 1.0 * ln + .20 * (A[:, 1] - .9), 0, 1); c = ramp(RD, v); c = mix(c, X('#7a3a86'), smooth(.55, .08, A[:, 1]) * .60 + .25 * (1 - fr)); return np.ones(len(A)), c, 0
def cream(A, N, q, P):
    n = .05 * (noise3(A, 9., 3) - .5); bl = smooth(.135, .095, A[:, 0] + n + .10 * smooth(1.05, .8, A[:, 1]) * .3) * smooth(.15, .5, N[:, 2]) * smooth(.74, .82, A[:, 1]) * (A[:, 1] < 1.52); th = smooth(-.10, -.17, q[:, 1]) * smooth(-.25, -.1, q[:, 2]); mz = smooth(.26, .42, q[:, 2]) * smooth(.05, -.03, q[:, 1]); return np.maximum(bl, np.maximum(th, mz)), '#ffe8cc', 0
eo = V(*EO)
K.coat('#f4784a', '#d8452c', '#ffe0c0', tex='fur', size=.045, relief=.6, tone=.14, gap=.3, mouthc='#5a1a2a', rough=.9, marks=[dust, cream, K.m_head('#4a1a2a', eo, (.120, .092, .11), .4), K.m_line('#4a1a2a', [eo + V(-.01, -.05, .06), (.095, -.02, .28), (.075, -.05, .42)], .017, head=True), K.m_head('#3a1430', (0, -.040, .585), (.062, .044, .050), .25), K.m_line('#3a1430', [(0, -.07, .60), (0, -.12, .58)], .008, head=True), K.m_region('#5a2a6a', (.36, .10, .2), (.0, .0, .0))][:-1])
K.claw(1.5)
# ================================================================ pose: orthodox stance, left leading, right hand home at the chin
D = np.radians
K.pose = {'hips': [D(6), D(16), 0], 'spine': [D(4), D(4), D(2)], 'chest': [D(8), D(6), D(3)], 'neck': [D(-4), D(-4), 0], 'head': [D(6), D(6), D(-6)], 'tail0': [D(-4), D(-12), 0], 'tail1': [0, D(-10), 0]}
ft = V(.22, 0, .11); K.reach(['baR', 'bbR', 'bcR'], ft, (.30, 0, -.10), (0, 22, 0)); K.reach(['baL', 'bbL', 'bcL'], ft * V(-1, 1, 1), (-.20, 0, .34), (0, 6, 0))
K.reach(['faL', 'fbL', 'fcL'], (FC) * V(-1, 1, 1), (-.20, 1.42, .92), (-4, 6, 0), start=[(-.9, 0, 0), (-.2, 0, 0)]); K.reach(['faR', 'fbR', 'fcR'], FC, (.36, 1.50, .50), (-50, -14, 0), start=[(-.3, 0, 0), (-1.2, 0, 0)])
from wonder import wonder
wonder(K, ends=[('stream', .25, 1.05), ('whirl', .45, 1.1)], into='mist', colors=['#7a2a5a', '#e8603c', '#ffc896'], flow=[('stream', .1), ('whirl', .1)], trace='dust', power='fcL', reach=.35)
K.save(res=.0064, tris=44000)
