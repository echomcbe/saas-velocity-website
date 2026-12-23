"""EARTH L2. BRACHIERRA, the Range That Breathes. It only wanted the highest leaf. On the way up its neck grew through the sky, and the weather stayed with it.
ONE IDEA: a whole mountain range walks, and every valley of it has its own weather.
Impossible body: from shoulder to tail real peaks with snow, forest on the flanks, rivers in the folds; the neck is the last ridge and goes up through its own cloud. What cannot be: storm at the hip, a rainbow at the shoulder, sun on the head, all at the same time.
Power: the collar of cloud. When the plains are dry it bows and lets it rain (Collar of Cloud, Snowcap Slide, The Horizon Stands Up).
Outline: a long sawtooth ridge that falls to the tail and one endless neck, crossed by a flat ring of cloud. Ring: the cloud collar. Motif: the triangle of a peak, large, small, smallest.
45 jade and forest / 20 rose rock / 20 snow and cloud / 15 storm violet. SIZE: the smallest head and eyes of all, trees like moss, peaks behind peaks. Differs from Montestudo (one tall peak floating over a flat walker) and Stratusk (square, open): the longest and highest line of the class."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
import earth_a_kit as ea
GLOW = '#c8f0ff'; H = .44
K = Rock('earth_L2'); K.shade = (.46, .52, .66); b = K.b; B = b.bone
eyes_with(iris=(.0, -.04, .70), pupil=(.50, .60), edge=.08)
# ================================================================ body
K.S, K.L, K.H = 1.35, .9, H; K.hc = V(0, 3.12, 2.34); hc = K.hc; h = K.h; N_ = [V(0, 1.52, .98), V(0, 1.88, 1.36), V(0, 2.32, 1.62), V(0, 2.72, 1.80), V(0, 3.00, 2.04)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.26, -.62]); B('spine', 'hips', [0, 1.36, -.05]); B('chest', 'spine', [0, 1.36, .48]); B('neck', 'chest', N_[0]); B('neck1', 'neck', N_[1]); B('neck2', 'neck1', N_[2]); B('neck3', 'neck2', N_[3]); B('head', 'neck3', h(0, -.05, -.22)); B('jaw', 'head', h(0, -.10, .0))
T = K.tail = [V(0, 1.20, -1.02), V(0, 1.10, -1.42), V(0, .98, -1.86), V(0, .92, -2.30), V(0, .98, -2.72), V(0, 1.14, -3.08)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('spine', [0, 1.18, -.05], [.46, .42, .78], .10); b.ell('chest', [0, 1.20, .52], [.42, .40, .44], .14); b.ell('hips', [0, 1.14, -.62], [.42, .38, .46], .14); b.chain(['neck', 'neck', 'neck1', 'neck2', 'neck3', 'head'], [V(0, 1.34, .62)] + N_ + [h(0, 0, -.12)], [.36, .290, .215, .165, .130, .105, .080], .12); b.chain([f'tail{i}' for i in range(5)], T, [.27, .20, .145, .100, .062, .016], .10)
rs = np.random.default_rng(3)
for z in np.linspace(.74, -1.0, 12):
    bn_ = 'chest' if z > .26 else 'spine' if z > -.40 else 'hips'; w = np.interp(z, [-1., -.6, .5, .8], [.25, .44, .46, .32]); z1, z2 = z + rs.uniform(-.07, .07), z + rs.uniform(-.13, .13); r0 = rs.uniform(.050, .075); b.cap(bn_, [.10, 1.58, z], [w * .80, 1.38, z1], r0 * 1.2, r0, .035); b.cap(bn_, [w * .80, 1.38, z1], [w * 1.03, 1.08, z2], r0, r0 * .7, .03)
    for sg in (-1, 1): b.cap(bn_, [w * .84, 1.34, z1], [w * 1.01, 1.12 - .06 * sg, z1 + sg * .085], r0 * .62, r0 * .35, .02)
for i, z in enumerate((-1.2, -1.42, -1.66, -1.92, -2.2)): q = .24 - .033 * i; b.cap(f'tail{min(4, i)}', [0, 1.22 - .05 * i, z], [q, 1.02 - .03 * i, z - .05], .06 - .007 * i, .035 - .005 * i, .03)
FL = [V(.29, 1.10, .58), V(.33, .62, .62), V(.33, .15, .62)]; BL = [V(.29, 1.06, -.60), V(.33, .62, -.54), V(.33, .15, -.64)]
for n, P, par in (('f', FL, 'chest'), ('b', BL, 'hips')):
    K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], .225, .172, .09); b.cap(n + 'bR', P[1], P[2], .168, .158, .05); b.cap(n + 'cR', P[2] + V(0, .0, 0), P[2] + V(0, -.055, .02), .175, .192, .05)
    for a in (-1.2, -.4, .5, 1.3, 2.4): b.cap(n + 'aR', P[0] + V(np.sin(a) * .19, -.02, np.cos(a) * .19), P[1] + V(np.sin(a + .2) * .165, .05, np.cos(a + .2) * .165), .052, .036, .03); b.cap(n + 'bR', P[1] + V(np.sin(a + .2) * .160, .05, np.cos(a + .2) * .160), P[2] + V(np.sin(a) * .155, .02, np.cos(a) * .155), .036, .030, .025)
    for a in np.linspace(-1., 1., 5): b.ell(n + 'cR', P[2] + V(np.sin(a) * .182, -.098, .02 + np.cos(a) * .182), [.046, .050, .042], .015, rot(0, np.degrees(a)))
K.long(ml=.62, mw=1.25, deep=1.0, brow=1.4, nose=1.15, cheek=1.0); K._e('head', (0, .12, .02), (.09, .09, .13), .06); K.nos = []
K.freeze(); ED = unit(V(.88, .10, .46)); p, n = K.hit(h(0, .040, .10), ED, .6); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .010)), V(.070, .052, .022) * H, .020 * H, R_); b.ell('head', h(*(EO - ED * .030)), V(.066, .048, .036) * H, .010 * H); b.ell('head', h(*(EO + V(0, .058, -.005))), V(.050, .022, .085) * H, .03 * H, rot(4, 24, -10))
EYES['far'] = [(-1.04, -.20), (-.60, .12), (.0, .26), (.60, .24), (1.06, .08), (.76, -.32), (.28, -.52), (-.26, -.54), (-.76, -.40)]
K.look('far', at=tuple(EO - ED * .002), look=tuple(ED), size=.070, top='#2a4a8a', low='#c8f4ff', tilt=0, lid=.016, glow=.5, lash='#1a1a34', pupil='#0a0c1c')
K.freeze()
# ================================================================ rock, forest, snow
ROSE = ['#d88a94', '#a85a70', '#f0b4a8', '#7a5088', '#c87888', '#8a7ab0', '#f4d0bc']
base_ = stone(['#2e2440', '#6a4a66', '#a87480', '#e0b0a4'], 3., 1.3, .36, .55, rim='#c49c98', strata=((.1, 1, .16), .080, ROSE, .32, 1.6), seed=7)
def peak(y0, ht):      # snow lies on the upper part of every peak, moss and grass at its foot
    def fn(P, N, x):
        c, hm, r, e = base_(P, N, x); t = (P[:, 1] - y0) / ht; w = noise3(P, 3.4, 3) - .5; g = noise3(P, 28., 2) - .5; m = smooth(.35, .62, N[:, 1] + .5 * w + .2 * g) * smooth(.62, .30, t + .3 * w); c = mix(c, ramp(['#123c34', '#2a6a40', '#7fa850'], np.clip(.42 + 1.2 * g + .6 * w, 0, 1)), m); s_ = smooth(.44, .62, t + .40 * w + .16 * g + .20 * (N[:, 1] - .3)); c = mix(c, mix(X('#b4c4f0'), X('#ffffff'), np.clip(.55 + N[:, 1] * .7, 0, 1)), s_); return c, hm + .004 * m, r - .2 * s_, e + X('#c8dcff') * (s_ * .05)[:, None]
    return fn
TRI = []; bl = K.bline = catmull([N_[2], N_[1], N_[0], V(0, 1.56, .30), V(0, 1.58, -.20), V(0, 1.46, -.70)] + T[:5], 200); rg = np.random.default_rng(4)
def zb(z): return 'neck1' if z > 1.18 else 'neck' if z > .84 else 'chest' if z > .26 else 'spine' if z > -.40 else 'hips' if z > -1.05 else 'tail0' if z > -1.42 else 'tail1' if z > -1.86 else 'tail2' if z > -2.30 else 'tail3'
MAIN = [(1.06, .20, .10, .05), (.82, .36, .19, -.05), (.52, .62, .30, .05), (.18, .84, .36, -.06), (-.18, 1.04, .42, .04), (-.55, .76, .34, -.06), (-.86, .80, .31, .05), (-1.18, .52, .23, -.03), (-1.48, .44, .18, .02), (-1.78, .31, .135, -.01), (-2.06, .24, .100, .01), (-2.32, .17, .072, 0), (-2.56, .12, .050, 0)]
PRF = lambda ht, rad: [(0, rad * 1.25), (ht * .14, rad * 1.02), (ht * .27, rad * .80), (ht * .41, rad * .60), (ht * .55, rad * .44), (ht * .68, rad * .30), (ht * .81, rad * .185), (ht * .92, rad * .085), (ht, rad * .012)]
for i, (z, ht, rad, x) in enumerate(MAIN):      # the ridge
    p, n = K.hit(V(0, 1.1 if z > -1.2 else .95, z), V(0, 1, 0), 1.6); y0 = p[1] - .10; pr = PRF(ht, rad); TRI.append((K.crag((x, y0, z), pr, 11 if ht > .3 else 8, 20 + i, peak(y0, ht), zb(z), (.95, 1.0), (x * .6 / max(ht, .1) * .3, -.06)), zb(z)))
for i, (x, z, ht, rad) in enumerate(((.27, .40, .36, .15), (-.27, .30, .40, .16), (.30, .02, .44, .17), (-.29, -.14, .40, .16), (.28, -.40, .40, .16), (-.27, -.56, .38, .15), (.25, -.74, .34, .14), (-.22, -.92, .30, .12), (.18, -1.10, .24, .10), (.34, .20, .20, .10), (.37, -.20, .22, .11), (-.36, .08, .22, .11), (.31, -.60, .20, .10))):      # foothills
    p, n = K.hit(V(x * .6, 1.15, z), V(x * .9, 1, 0), 1.2); y0 = p[1] - .06; up = unit(V(x * .55, 1, 0)); pr = PRF(ht, rad * 1.15); TRI.append((K.crag(p - up * .06, pr, 8, 50 + i, peak(y0, ht * 1.25), zb(z), up=tuple(up)), zb(z)))
for i, t in enumerate(np.linspace(.06, .66, 9)):      # the neck is the last ridge: small crags climb it as far as the cloud
    nl = catmull([V(0, 1.50, .74)] + N_, 60); c = nl[int(t * 59)]; T_ = unit(nl[min(59, int(t * 59) + 1)] - nl[int(t * 59) - 1]); up = unit(np.cross(V(1, 0, 0), T_) * V(0, 1, 1)); up = up if up[1] > 0 or up[2] < 0 else -up; up = up if up[2] < 0 else -up; q, n = K.hit(c, up, .8); ht = .26 - .20 * t; x_ = .035 * (-1) ** i; bn_ = 'neck' if c[1] < 1.88 else 'neck1' if c[1] < 2.32 else 'neck2'; TRI.append((K.crag(q + V(x_, 0, 0) - up * .05, PRF(ht, ht * .52), 8, 150 + i, peak(q[1] - .2, .75), bn_, up=tuple(unit(up + V(0, .7, 0)))), bn_))
nw = 0
for i, (t_, bn_) in enumerate(TRI): nw += K.wood(t_, 9 if i < 7 else 5, bn_, .070, .038, 7 + i, ea.needles, lambda P, N: P[:, 1] < t_[..., 1].min() + .55 * (t_[..., 1].max() - t_[..., 1].min()))
P, N, r = K.seeds((0, .62, -1.9), (.66, 2.1, 1.5), .043, lambda P, N: (N[:, 1] > -.12) & (N[:, 1] < .95) & (noise3(P, 2.6, 2) + .12 * N[:, 1] > .50 + .12 * smooth(1.0, .7, P[:, 1]) + .15 * smooth(1.7, 2.1, P[:, 1])), seed=6); print('trees on ridge', nw, 'on flanks', len(P)); bn_ = K.nearbone(P)
for i in np.random.default_rng(1).permutation(len(P))[:330]: K.fir(P[i] - V(0, .016, 0), .055 + .050 * h01(np.array([float(i)]), 2)[0], bn_[i], 900 + int(i), ea.needles, True)
# ================================================================ weather
cl = lambda dark, glow: (lambda P, N, x: (lambda w: (mix(ramp(dark, np.clip(.45 + .42 * N[:, 1] + .7 * w, 0, 1)), X('#ffffff'), 0 * w), .008 * w, np.full(len(P), 1.), ramp(dark, np.clip(.45 + .42 * N[:, 1] + .7 * w, 0, 1)) * glow))(noise3(P, 9., 3) - .5))
CN = V(0, 2.34, 1.63); white, storm = cl(['#7f8cb8', '#c4cfe8', '#ffffff'], .10), cl(['#1c1a34', '#454468', '#8f8fb4'], .10)
def puff(c, r_, bone, paint, seed): v, f = ek.blob(np.random.default_rng(seed), 2); K.put(v / np.linalg.norm(v, axis=1).mean() * r_ * V(1.15, .72, 1.15) + V(*c), f, .5, paint, bone, hard=False)
B('ring0', 'neck2', CN); rg = np.random.default_rng(9)
for i in range(30):      # the collar: a flat ring of cloud, thick in front, thin behind
    a = i / 30 * 6.283 + rg.uniform(-.06, .06); k = .72 + .34 * np.cos(a - .5); R0 = .40 + .05 * np.sin(a * 3); puff(CN + V(np.sin(a) * R0, rg.uniform(-.02, .03) + .02 * np.sin(a * 2), np.cos(a) * R0), (.090 + .035 * rg.uniform()) * k, 'ring0', white, 100 + i)
    if i % 3 == 0: puff(CN + V(np.sin(a) * R0 * 1.30, -.02, np.cos(a) * R0 * 1.30), .050 * k, 'ring0', white, 160 + i)
SC = V(.43, 1.66, -.84); B('orb0', 'hips', SC)      # the storm at the hip
for i, (x, y, z, r_) in enumerate(((0, 0, 0, .15), (.10, .02, .14, .115), (-.06, .02, -.16, .12), (.04, .08, .02, .12), (.02, -.02, .26, .075), (-.03, -.01, -.28, .08))): puff(SC + V(x, y, z), r_, 'orb0', storm, 200 + i)
bolt = lambda P, N, x: (np.tile(X('#fff2b0'), (len(P), 1)), 0 * P[:, 0], np.full(len(P), .5), np.tile(X('#ffe070') * 2., (len(P), 1)))
for (z0, k) in ((.02, 1.), (-.17, .7)): Z = [SC + V(.03, -.08, z0), SC + V(.05, -.20 * k, z0 + .05), SC + V(.05, -.21 * k, z0 - .02), SC + V(.08, -.40 * k, z0 + .02)]; q = sweep(Z, [.012, .012, .010, .001], n=14, seg=5, up=(1, 0, 0)); K.put(q[0], q[1], .5, bolt, 'orb0', hard=False)
rainp = lambda P, N, x: (np.tile(X('#a8c8ff'), (len(P), 1)), 0 * x, np.full(len(P), .55), np.tile(X('#a8c8ff') * .15, (len(P), 1)))
rg = np.random.default_rng(2)
for i in range(26): p = SC + V(rg.uniform(-.06, .14), -.09 - rg.uniform(0, .16), rg.uniform(-.26, .28)); q = sweep([p, p + V(.012, -.07, -.008)], [.0028, .0006], n=3, seg=4, up=(1, 0, 0)); K.glass(q[0], q[1], .5, rainp, 'orb0', hard=False)
RB = V(.30, 1.52, .62); t = np.linspace(0, np.pi, 40); u = np.linspace(0, 1, 13)      # the rainbow at the shoulder, from one valley to the next
G = np.array([RB + V(.13 * np.sin(a), 0, 0) + V(0, np.sin(a), -np.cos(a)) * (.50 + .055 * q) for a in t for q in u]); f = np.array([z for i in range(39) for j in range(12) for z in ([i * 13 + j, i * 13 + j + 1, (i + 1) * 13 + j], [i * 13 + j + 1, (i + 1) * 13 + j + 1, (i + 1) * 13 + j])]); RX_ = np.clip(np.tile(u, 40), 0, 1)
def bow(P, N, x): q = P - RB; rr = (np.hypot(q[:, 1], q[:, 2]) - .50) / .055; a = np.arctan2(q[:, 1], -q[:, 2]) / np.pi; c = ramp(['#8a5af0', '#4a9af8', '#4ae0a0', '#fff07a', '#ff9a4a', '#ff5a7a'], np.clip(rr, 0, 1)); al = np.sin(np.pi * np.clip(rr, 0, 1)) ** .6 * .34 * smooth(.0, .30, a) * smooth(1., .78, a); return c, 0 * x, al, c * .22
B('veil0', 'chest', RB); K.glass(np.vstack([G, G + V(.002, 0, 0)]), np.vstack([f, f[:, ::-1] + len(G)]), np.r_[RX_, RX_], bow, 'veil0', hard=False)
# ================================================================ painting: meadow above, storm violet in the shade below
eo = V(*EO)
def land(A, N, q, P):
    w = noise3(A, 2.4, 3) - .5; g = noise3(A, 16., 3) - .5; g2 = noise3(A, 60., 2) - .5; f_ = np.abs(noise3(A, 34., 2) - .5); v = np.clip(.36 + .34 * N[:, 1] + .6 * w + .7 * g + .9 * g2, 0, 1); c = ramp(['#0f3030', '#23573c', '#5a8a48', '#b4c06a'], v); rk = ramp(['#30263f', '#6d5468', '#a98a8c', '#dcc4b0'], np.clip(.45 + .35 * N[:, 1] + 1.2 * (noise3(A * V(1, .25, 1), 14., 3) - .5) + .8 * g2, 0, 1)); st = smooth(.35, .05, N[:, 1] + .9 * w + .3 * g); lo = smooth(.95, .55, A[:, 1] + .3 * w); c = mix(c, rk, np.clip(st * .75 + lo * .9, 0, 1)); y = A[:, 1] + .35 * w + .10 * g; ny = smooth(2.0, 2.7, y); c = mix(c, mix(rk, X('#8f9cc0'), .35), smooth(1.75, 2.05, y) * .8); c = mix(c, ramp(['#8797bc', '#c6d2ea', '#ffffff'], np.clip(.5 + .5 * N[:, 1] + .8 * g, 0, 1)), ny * smooth(-.35, .25, N[:, 1] + .6 * w)); mist = smooth(.10, .0, np.abs(A[:, 1] - 1.02 - .12 * w)) * smooth(.3, -.2, N[:, 1]) * .30; return np.ones(len(A)), mix(c, X('#a9b8d8'), mist), 0
K.pal('claw', ['#5a4a70', '#c8b0b8', '#f4ead8'], rough=.7); K.pal('leaf', ['#b87a1a', '#ffcf4a', '#fff2a8'], rough=.6)
K.coat('#4a9a70', '#3a7a78', '#5a4a88', tex='smooth', size=.03, relief=2., tone=.2, gap=0., mouthc='#4a2a4a', rough=.9, marks=[land, K.m_head('#e8ecfa', (0, -.05, .40), (.10, .06, .12), .6)])
for bn, P in (('fcR', FL), ('bcR', BL)):
    for a in np.linspace(-1., 1., 5): K.shard(P[2] + V(np.sin(a) * .208, -.108, .02 + np.cos(a) * .208), V(np.sin(a), -.2, np.cos(a)), .050, .034, base_, bn, True, sides=5, seed=int(a * 9 + 20), flat=.75)
for i in range(6): K.chunk(h(.0 + .05 * (i % 2), .215 - .03 * i, -.02 - .10 * i), .034 - .003 * i, peak(3.1, .4), 'head', 70 + i, n=9, mirror=True)      # the last small peaks, on its brow
# ================================================================ pose: one slow step; the head comes down out of the sky to see who is there
D = np.radians
K.pose = {'neck': [D(-4), D(6), 0], 'neck1': [D(2), D(6), 0], 'neck2': [D(6), D(8), D(-2)], 'neck3': [D(14), D(8), 0], 'head': [D(16), D(16), D(-4)], 'faR': [D(8), 0, 0], 'fbR': [D(-3), 0, 0], 'fcR': [D(-5), 0, 0], 'faL': [D(-30), 0, 0], 'fbL': [D(46), 0, 0], 'fcL': [D(16), 0, 0], 'baR': [D(12), 0, 0], 'bbR': [D(2), 0, 0], 'bcR': [D(-14), 0, 0], 'baL': [D(-12), 0, 0], 'bbL': [D(10), 0, 0], 'bcL': [D(2), 0, 0], 'tail0': [0, D(8), 0], 'tail1': [0, D(12), 0], 'tail2': [D(-3), D(12), 0], 'tail3': [D(-4), D(10), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='ring0', reach=.6)
K.save(res=.0105, tris=36000)
