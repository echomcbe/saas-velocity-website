"""LEAF L2. TRILLIMAW, the three polite mouths.

One idea: three great toothed blooms on one braid of vines, and each opens on a different evening sky: gold sunset, blue dusk, the first stars.
Power: the three skies, they turn to the same spot and close, One Polite Moment
Real animal, still readable: a many-headed snake dragon, by the swaying necks and the low prowling body; each head is a flytrap. Everything else is vine: braided necks, thorn feet, a collar of rose-red leaves.
What cannot be: behind every mouth lies a whole sky, deeper than the neck that carries it.
For the effects builder: fireflies fly into one mouth and come out of another; loose vines tie themselves into knots behind it.
Motif: the toothed round. Big: three blooms. Medium: braided necks, collar. Small: teeth, thorns.
Colour: chartreuse vines, crimson and candy pink petals, night blue. The light: the skies.
Differs from the others of the class: three heads, round open blooms, a low prowling body; no fur, no bark."""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#ffd890'
K = Leafy('leaf_L2'); K.joint = 0.14; b = K.b; B = b.bone; rr = np.random.default_rng(22)
# ---- the three blooms: centre of the opening, where it looks, radius, sky
HD = [(V(-.2, 8.75, 1.60), unit(V(.10, -.12, 1)), 1.70, 'dusk'), (V(3.45, 6.05, 1.90), unit(V(.45, .0, 1)), 1.50, 'gold'), (V(-3.35, 5.45, 3.40), unit(V(.05, .06, 1)), 1.45, 'stars')]
def frame(d): x = unit(np.cross(V(0, 1, 0), d)); return x, np.cross(d, x)
def skyart(i):
    c0, d, R, kind = HD[i]; ux, uy = frame(d)
    def f(P, N, t, x, c, e):
        u, v = (P - c0) @ ux / R, (P - c0) @ uy / R; n = noise3(np.c_[u * 1.2, v * 3.4, 0 * u + i * 5], 1.6, 4) - .5
        cols = dict(gold=['#c8324a', '#f0703a', '#ffb83a', '#ffe88a', '#f8a05a', '#a8407a'], dusk=['#f7b0a0', '#c88ac8', '#6a7ae0', '#2f4ab0', '#1a2a7a', '#121a52'], stars=['#4a3a8a', '#2a2a78', '#181c5a', '#0e1240', '#0a0c30', '#080a26'])[kind]
        c = ramp(cols, np.clip((v + .95) / 1.9 + .10 * n, 0, 1)); g = np.full(len(P), .55)
        if kind == 'gold': s_ = np.hypot(u - .15, v + .18); c = mix(c, hexc('#fff4c0'), smooth(.26, .20, s_)); c = mix(c, hexc('#ffe08a'), .55 * smooth(.75, .2, s_)); c = mix(c, hexc('#d8506a'), .75 * smooth(.06, .16, n) * (s_ > .22))
        if kind == 'dusk': c = mix(c, hexc('#ffd0c0'), .7 * smooth(.08, .18, n) * smooth(.4, -.4, v)); m = smooth(.21, .19, np.hypot(u + .25, v - .30)) * smooth(.17, .20, np.hypot(u + .16, v - .35)); c = mix(c, hexc('#fff8e0'), m); g = g + .4 * m
        if kind == 'stars':
            c = mix(c, hexc('#8a6ad0'), .55 * smooth(.30, .0, np.abs(v - .5 * u + .6 * n))); X = np.random.default_rng(5).uniform(-.95, .95, (46, 2)); q, j = cKDTree(X).query(np.c_[u, v]); r_ = .016 + .022 * ((j * 7) % 5 == 0); m = smooth(r_ * 1.5, r_ * .7, q); c = mix(c, hexc('#fff6d8'), m); g = g + .4 * m
        for k, (h, col) in enumerate(((-.42, .35), (-.60, 0.))): c = mix(c, mix(hexc('#0c1030')[None], c, col), smooth(.02, -.02, v - h - .10 * np.sin(u * (4 + 2 * k) + i * 2 + k)))
        return c, 0 * t, c * g[:, None]
    return f
for i in range(3): K.paint(f'sky{i}', ['#ffffff'], skyart(i), rough=.8)
stripe = lambda P, N, t, x, c, e: (c * (.78 + .42 * noise3(P * V(1, .5, 1), 2.4, 3))[:, None], .02 * noise3(P, 5., 2), e)
K.paint('vine', ['#3a6a1e', '#7ab02e', '#9ad23a'], stripe, rough=.6); K.paint('vined', ['#24421c', '#3f7a2a', '#6aa034'], stripe, rough=.65)
for i, L in enumerate((['#5a1030', '#c2193f', '#f0507a', '#ffb0c8'], ['#7a1a2a', '#d8342f', '#ff7a5a', '#ffd08a'], ['#3a1048', '#8a1a5a', '#d8488a', '#f8a0d0'])): K.paint(f'pet{i}', L, veined('#ffe0e8', 9, .06, amt=.35), rough=.5)
K.paint('tooth', ['#7aa02e', '#d8e08a', '#f0a0a0', '#d83a5a'], rough=.35); K.paint('thorn', ['#3f6a24', '#c2193f', '#ffc0d0'], rough=.4); K.paint('claw', ['#5a1a2a', '#c2193f'], rough=.45); K.paint('leaf', ['#7a1030', '#c2193f', '#ff6a8a'], veined('#ffd0d8', 8, .07, amt=.35), rough=.55)
K.paint('spark', ['#fff6e0'], glow=.95, rough=.4); K.paint('seed', ['#0c0610', '#1a0a18', '#5a2a4a'], rough=.12); K.paint('dew', ['#c2193f', '#ff8aa0', '#fff0e0'], glow=(.1, .2), rough=.1); K.paint('eye', ['#ffd86a'], lambda P, N, t, x, c, e: (ramp(['#2a3a10', '#7a8a1e', '#f0c83a', '#fff0a0', '#14100a', '#14100a'], np.clip(t * 1.0, 0, 1)), 0 * t, e), rough=.15)
# ---- the body: low, long, on four thorn feet
H = 2.2; hc = HD[0][0] - HD[0][1] * 1.75; K.H, K.hc, K.S, K.L = H, hc, 2.6, 4.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, 4.2, .9), hc], V(0, 4.2, .9)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 3.0, -2.0]); B('spine', 'hips', [0, 3.2, -.7]); B('chest', 'spine', [0, 3.5, .7]); B('neck', 'chest', [0, 4.4, .9]); B('neck1', 'neck', [0, 6.0, .4]); B('head', 'neck1', hc); B('jaw', 'head', hc + V(0, -.5, .3))
b.ell('hips', [0, 3.0, -2.1], [1.72, 1.42, 1.78], .5); b.cap('spine', [0, 3.0, -1.6], [0, 3.35, .3], 1.35, 1.60, .5); b.ell('chest', [0, 3.55, .75], [1.95, 1.75, 1.65], .5)
TL = catmull([V(0, 2.9, -3.0), V(.0, 2.35, -4.6), V(0, 1.55, -6.2), V(0, 1.45, -7.7), V(0, 2.3, -8.8)], 13); TR = np.interp(np.linspace(0, 1, 13), [0, .4, 1], [1.20, .66, .10])
for i in range(4): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TL[i * 3])
for i in range(12): b.cap(f'tail{i // 3}', TL[i], TL[i + 1], TR[i], TR[i + 1], .25 if i < 3 else .08)
K.tail = [TL[0], TL[-1]]
def roots(nm, parent, P_, rad, a0):          # a leg of three wrung roots that grips with five toes
    P_ = K.column(nm, parent, P_, rad, k=.45, swell=1.08); e_ = P_[2]; bn = nm + 'bR'
    for k in range(5): a = a0 + (-1.25 + .62 * k); g = V(np.sin(a), 0, np.cos(a)); sd = V(g[2], 0, -g[0]) * .35 * np.sin(k * 2.3); b.cap(bn, e_ + V(0, .0, 0), e_ + g * .85 + V(0, -.32, 0), rad[2] * .80, .25, .18); b.cap(bn, e_ + g * .85 + V(0, -.32, 0), e_ + g * 1.75 + V(0, -.50, 0) + sd, .25, .05, .10)
    for k in range(3):
        L_ = [lerp(P_[0], P_[1], .25), P_[1], lerp(P_[1], P_[2], .9)]; o = [V(np.sin(k * 2.1 + j * 1.2), .15, np.cos(k * 2.1 + j * 1.2)) for j in range(3)]; [b.cap(nm + 'aR' if j == 0 else bn, L_[j] + o[j] * rad[j] * .82, L_[j + 1] + o[j + 1] * rad[j + 1] * .82, rad[j] * .34, rad[j + 1] * .34, .12) for j in range(2)]
    return P_
K.fleg = roots('f', 'chest', [(1.55, 3.25, 1.10), (3.05, 2.35, 1.35), (3.20, .62, 2.35)], [1.05, .66, .50], .45); K.bleg = roots('b', 'hips', [(1.08, 2.72, -2.15), (2.75, 2.10, -2.0), (2.85, .62, -3.05)], [1.08, .72, .50], 2.6)
b.ell('head', hc, [.62, .60, .50], .1); b.cap('neck', [0, 3.9, .8], [0, 5.0, .75], 1.0, .60, .5)
K.nos = []; K.freeze()
# ---- necks: three vines braided into one
def neck(i, P_, bones):
    C = catmull([V(*p) for p in P_], 60); T = unit3(np.gradient(C, axis=0)); x = unit3(np.cross(T, V(0, 0, 1) + 1e-3)); y = np.cross(T, x); s_ = np.linspace(0, 1, 60); n_ = len(bones); E_ = []
    for k in range(3):
        a = s_ * 13 + k * 2 * PI / 3; r = np.interp(s_, [0, .5, 1], [.60, .40, .34]); D = C + (x * np.cos(a)[:, None] + y * np.sin(a)[:, None]) * r[:, None]; w = np.interp(s_, [0, .5, 1], [.56, .38, .30])
        for j, bn in enumerate(bones): a0, a1 = int(j * 59 / n_), int((j + 1) * 59 / n_) + 1; K.tube(D[max(0, a0 - 1):a1 + 1], list((w * np.where(np.arange(60) == a0 - 1, .82, np.where((np.arange(60) == a0) & (a0 > 0), .94, 1.)))[max(0, a0 - 1):a1 + 1]), 'vine' if k else 'vined', bn, seg=9, raw=True)
        for q in range(8 + k, 56, 9): o = unit(D[q] - C[q]); bn = bones[min(n_ - 1, int(q * n_ / 59))]; K.tube([D[q] + o * w[q] * .7, D[q] + o * (w[q] + .22), D[q] + o * (w[q] + .40) + T[q] * .16], [.10, .06, .004], 'thorn', bn, 6, 6)
    return C
def bloom(i, bone):
    c, d, R, kind = HD[i]; ux, uy = frame(d); rad_ = lambda a: ux * np.cos(a) + uy * np.sin(a)
    n, m = 14, 41; TT = np.linspace(0, 1, n); A = np.linspace(0, 2 * PI, m); G = np.array([c + rad_(a) * R * t - d * R * .55 * (1 - t ** 2.2) for t in TT for a in A]); F = np.array([q for p in range(n - 1) for j in range(m - 1) for q in ([p * m + j, (p + 1) * m + j, p * m + j + 1], [p * m + j + 1, (p + 1) * m + j, (p + 1) * m + j + 1])]); q = np.cross(G[F[:, 1]] - G[F[:, 0]], G[F[:, 2]] - G[F[:, 0]]).sum(0); F = F if q @ d > 0 else F[:, ::-1]; K.mesh(G, F, np.repeat(TT, m), np.zeros(n * m), f'sky{i}', bone)
    K.mesh(G - d * R * (.05 + .52 * (1 - np.repeat(TT, m) ** 3))[:, None], F[:, ::-1], np.repeat(TT, m), np.zeros(n * m), 'vined', bone); K.orb(c - d * R * 1.19, (R * .74, R * .47, R * .74), 'vine', bone, d, 9, 20)          # the green cup behind
    AA = np.linspace(0, 2 * PI, 49); K.tube(np.array([c + rad_(a) * R * 1.0 + d * .02 for a in AA]), [R * .085] * 2, f'pet{i}', bone, seg=8, raw=True, t0=.30, t1=.45)          # the lip
    for ring, (k, L, w, lean, off) in enumerate(((7, .62, .36, .75, 0.), (7, .86, .42, .10, .45))): K.blades([(c + rad_(a) * R * .95 - d * R * (.03 + .10 * ring), rad_(a) + d * lean, d - rad_(a) * lean, R * L * (1 + .10 * np.sin(a) + .05 * np.sin(a * 5)), R * w, -.22) for a in np.arange(k) / k * 2 * PI + off + PI / 2], f'pet{i}', bone, 'broad', 11, 7, fold=.12, cup=.22, wave=.05, thick=.035)
    g = np.random.default_rng(40 + i)
    for j in range(26):
        a = j / 26 * 2 * PI + g.normal(0, .06); L = R * g.uniform(.20, .56); o = c + rad_(a) * R * .97 + d * R * .03; sw = (ux * -np.sin(a) + uy * np.cos(a)) * g.normal(0, .22) * L; P3 = [o, o - rad_(a) * L * .30 + d * L * .50 + sw * .3, o - rad_(a) * L * .80 + d * L * .62 + sw, o - rad_(a) * L * 1.12 + d * L * .34 + sw * 1.6]; r0 = R * (.030 + .040 * L / R); K.tube(P3, [r0, r0 * .62, r0 * .36, r0 * .16], 'tooth', bone, 12, 10)
        if L > R * .36: K.orb(P3[-1], r0 * .70, 'dew', bone, (0, 1, 0), 9, 14)
    for s_ in (-1, 1): e_ = c + ux * s_ * R * .40 + uy * R * 1.03 + d * R * .02; K.orb(e_, (R * .096, R * .080, R * .118), 'seed', bone, d + uy * .3, 11, 15); K.orb(e_ + unit(d + uy * .55 + ux * .10) * R * .083, R * .020, 'spark', bone, d, 4, 6)
for i, s_ in ((1, 'r'), (2, 'l')): c, d, R, _ = HD[i]; o = c - d * R * 1.05; q = V(np.sign(c[0]) * .9, 4.0, 1.0); B(f'n{s_}0', 'chest', q); B(f'n{s_}1', f'n{s_}0', lerp(q, o, .5)); B(f'h{s_}', f'n{s_}1', o)
bk = lambda c, d, R: c - d * R * 1.42
neck(0, [V(0, 3.8, .7), V(0, 5.2, .45), V(.15, 6.6, -.10), V(0, 7.8, -.30), bk(*HD[0][:3])], ['neck', 'neck1', 'neck1']); neck(1, [V(.7, 3.6, .8), V(2.0, 4.5, .35), V(2.7, 5.4, .05), bk(*HD[1][:3])], ['nr0', 'nr1']); neck(2, [V(-.7, 3.6, .8), V(-2.1, 4.1, .8), V(-3.0, 4.8, 1.2), bk(*HD[2][:3])], ['nl0', 'nl1'])
for i, bn in enumerate(('head', 'hr', 'hl')): bloom(i, bn)
# ---- the collar, a braid along the back, thorns on the tail
K.blades([(V(0, 4.45, .70) + V(np.sin(a) * 1.25, .12 * np.cos(a * 2), np.cos(a) * 1.10), V(np.sin(a), .35 - .30 * (j % 2), np.cos(a)), V(0, 1, 0) - V(np.sin(a), 0, np.cos(a)) * .3, 1.75 + .35 * (j % 2), .56, -.45) for j, a in enumerate(np.arange(16) / 16 * 2 * PI)], 'leaf', 'chest', 'broad', 11, 5, fold=.22, cup=.1, thick=.04)
for k in range(2):
    P_ = []
    for z in np.linspace(.2, -3.0, 16): p, n = K.hit(V(0, 3.0, z), V((.55 * np.sin(z * 4 + k * PI)), 1, 0) if k == 0 else V(1.1 + .4 * np.sin(z * 4), .7, 0), 2.); P_.append(p + n * .05)
    K.tube(P_, [.30, .33, .20], 'vined' if k == 0 else 'vine', 'spine', 30, 9, bool(k))
for q in range(2, 12): p = TL[q]; [K.tube([p + V(0, TR[q] * .7, 0), p + V(.12 * sx, TR[q] + .25, -.08), p + V(.22 * sx, TR[q] + .48, -.30)], [.12, .07, .004], 'thorn', f'tail{min(3, q // 3)}', 6, 6) for sx in (-1, 1)]
K.blades([(TL[-1] - V(0, .05, 0), V(np.sin(a) * .8, .8, -.5 + .5 * np.cos(a)), V(0, .3, 1), .75, .20, -.2) for a in np.arange(5) * 1.257], 'leaf', 'tail3', 'broad', 9, 5, fold=.2, thick=.05)
K.claw(1.6)
def braid(A, N, q, P): w = (A[:, 2] * 1.6 + 1.2 * np.arctan2(A[:, 0], A[:, 1] - 2.1) + .25 * noise3(P, 1.5, 2)) % 1; f = np.minimum(w, 1 - w); return smooth(.10, .02, f), '#2f5a22', 0.
def feet(A, N, q, P): return smooth(1.3, .3, A[:, 1]) * .9, ramp(['#8a1a3a', '#c2193f'], noise3(P, 3., 2)), 0.
def under(A, N, q, P): return smooth(.1, -.7, N[:, 1]) * smooth(1.2, 1.8, A[:, 1]) * .8, '#e8e88a', 0.
K.coat('#8ac432', '#5f9a2a', '#d8e07a', 'hide', .30, marks=[under, feet, braid], mouthc='#7a1030', tone=.2, gap=.4); K.shade = (.52, .62, .50)
K.pose = dict(chest=[.02, .04, 0], neck=[.0, .04, .02], neck1=[.03, .05, -.03], head=[.03, .06, .06], nr0=[0, .05, 0], hr=[0, .08, -.10], nl0=[0, -.05, 0], hl=[-.05, .16, .10], tail0=[0, .12, 0], tail1=[0, .20, 0], tail2=[0, .20, 0], faR=[-.18, 0, 0], faL=[.20, 0, 0], baR=[.16, 0, 0], baL=[-.16, 0, 0], root=[0, -.40, 0])
from wonder import wonder
wonder(K, flow=[('leaf', .4)] + [(f'pet{i}', .3) for i in range(3)], trace='light', power='head', reach=2., colors=['#1a2a7a', '#f0703a', '#ffe88a'])
from solid import solid; solid(K)
K.save(res=.070, tris=36000)
