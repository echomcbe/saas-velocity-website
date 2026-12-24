"""SKY 2, stage 1. COLIBIT, the size of a bee, already faster than its own idea of where it is going.
One idea: one single ball of green fuzz with a face, hanging in the hum of its own wings. It has just noticed that it does not know how to stop.
Clear mark of the family: the sunrise at the throat (now only five small feathers), the needle from night to dawn (now a stub), the gold crown (now one quill), wings that are still where they were a moment ago.
Power: its wings; they hum so fast that three pairs of them are there at once, gold, coral and rose, and one small ring of air keeps it off the ground.
Child: no neck, no waist, eyes that take half the face, feet dangling apart, tilted, about to fall."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#8fd8ff'
G_ = globals(); K = Bird('sky_02_s1'); b, B, pal, AIR = start(K, ('#ffffff', '#e8f3ff', '#c6defc', '#b4c8f8'), .18); X_ = V(1, 0, 0); rg = np.random.default_rng(4)
pal('fz', ['#0a5a6c', '#18a890', '#6fe6c2'], rough=.8, fluff=.08); pal('fz_b', ['#063a56', '#0b7480', '#1fbfa2'], rough=.8, fluff=.05); pal('fz_u', ['#1f9f98', '#86eccf', '#dcfff0'], rough=.85, fluff=.12); pal('fz_f', ['#0d7a84', '#25c4a4', '#8ff0cc'], rough=.8, fluff=.08)
pal('dawn0', ['#ff8a4a', '#ffc04e', '#fff0a0'], glow=(.25, .60), rough=.6); pal('dawn1', ['#e8408c', '#ff6f62', '#ffb45a'], glow=(.15, .45), rough=.6); pal('dawn2', ['#8a3fc4', '#e8408c', '#ff7a6a'], glow=(.10, .30), rough=.6)
pal('beak', ['#3a2a9c', '#6a34b4', '#c8509c', '#ff8a5e', '#ffd07a'], horn=.8, rough=.62); pal('crown', ['#1cc0a0', '#ff8a4a', '#ffd468', '#fff3bd'], glow=(0, .5), rough=.6); pal('nectar', ['#ffb52e', '#ffcf5a', '#fff0b0'], glow=(.45, .55), rough=.35); pal('claw', ['#5a3a8c', '#c8509c'], rough=.6)
pal('prim', ['#7fc4ea', '#d6efff', '#ffffff'], barbs=.25, rib='#ffffff', rough=.6, glow=(.02, .12)); pal('wcov', ['#0b6c7c', '#1fbfa2', '#7fe8e0'], barbs=.2, under=.3, rough=.65)
for i, c_ in enumerate((['#ffe9a0', '#ffd468', '#fff0b4'], ['#ffb487', '#ff966c', '#ffcfa8'], ['#ff9cc0', '#f57ab4', '#ffc4dc'])): pal(f'hour{i}', c_, glow=(.35, .30), rough=.8)
for i, c_ in enumerate((['#ffffff', '#fff0cc', '#ffdf9a'], ['#ffffff', '#ffe0ea', '#f7b4d2'])): pal(f'air{i}', c_, glow=.22, rough=.8)
# ---- one ball
K.H = H = 2.05; K.hc = hc = V(0, .640, 0); K.S, K.L = .4, .2; h = K.h; K.nk = [V(0, .42, 0), hc]; K.nb = V(0, .42, 0); K.tail = [V(0, .46, -.26), V(0, .44, -.40)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .44, -.04]); B('spine', 'hips', [0, .50, 0]); B('chest', 'spine', [0, .55, 0]); B('head', 'chest', [0, .60, 0]); B('jaw', 'head', h(0, -.028, .10)); B('tail0', 'hips', [0, .45, -.22])
e, cc = K._e, K._c; K.nz = .5
e('head', (0, .006, -.010), (.158, .146, .152), .05); e('head', (.054, -.030, .040), (.094, .082, .098), .05); b.ell('chest', [0, .500, -.010], [.262, .215, .250], .10); b.ell('hips', [0, .430, -.050], [.170, .130, .180], .08); cc('head', (0, -.006, .120), (0, -.012, .168), .040, .026, .03)
K.eyeball((.108, .006, .092), (.72, .03, .69), 6, .0640, 1.36, [(-1.02, -.16), (-.82, .30), (-.34, .62), (.22, .68), (.76, .50), (1.02, .06), (.84, -.46), (.38, -.76), (-.20, -.80), (-.74, -.54)], sink=.0, hollow=(1.30, 1.22, .60), lift=.40, rim=(.0040, .0062), deep=1., paint=iris(['#fff3b0', '#ffd45e', '#ff9e54', '#f2688a', '#a044b0', '#4a2a90'], rim='#160a34', dark='#0a0620', pupil=.50, top=.40, size=1.10, window=.62))
# ---- feet: two little hooks that nobody told what to do
claws = legs(K, [V(.085, .345, .010), V(.112, .268, .046), V(.118, .205, .014), V(.128, .150, .034)], [.046, .024, .0135, .0115], ((-36, .058, .0098), (2, .068, .0104), (38, .058, .0098), (180, .044, .0092)), foot=.0150, base=.108, hang=.42)
K.freeze(); claws(1.)
# ---- the needle: still a stub, and there is honey on it
bz = lambda z, o: h(0, -.010 - .10 * max(z - .14, 0) ** 1.4 + o * lerp(1., .3, (z - .13) / .20), z); zz = np.linspace(.125, .315, 7)
K.hard2([bz(z, .0058) for z in zz], np.array([.0225, .0196, .0160, .0130, .0104, .0074, .0016]) * H, 'beak', 'head', mirror=False, n=30, seg=12, up=(1, 0, 0)); K.hard2([bz(z, -.0088) for z in zz * .975 + .002], np.array([.0185, .0160, .0132, .0108, .0086, .0060, .0012]) * H, 'beak', 'jaw', mirror=False, n=30, seg=12, up=(1, 0, 0))
borrow(G_, 'sky_02', 'drop'); TIP = bz(.315, 0); drop(TIP + V(0, -.020, .006), .034, 'jaw', V(0, 1, 0), 1.7, m=11, k=13)
for i, (p_, r_) in enumerate((((.11, .06, .10), .0150), ((-.09, .10, .07), .0110), ((.02, .15, .12), .0090))): o = TIP + V(*p_); drop(o, r_, B(f'orb{i}', 'head', o), V(*p_), 1.5, m=8, k=9)
# ---- throat: five small rows of first light
A0, A1 = h(0, -.030, .02), V(0, .425, .050); ax = unit(A1 - A0); F_ = unit(np.cross(X_, ax)); F_ = F_ if F_[2] > 0 else -F_
for r_, am in enumerate((.36, .58, .66, .52, .28)):
    o = lerp(A0, A1, .30 + .17 * r_); n_ = max(1, int(round(am / .16)))
    for j in range(n_ + 1):
        a = (j + .5 * (r_ % 2)) * am / n_
        if a > am + .05: continue
        p, n = K.hit(o, F_ * np.cos(a) + X_ * np.sin(a), .5); mid = a < .02; p[0] *= not mid; ed = max(a / .80, abs(r_ - 2.2) / 3.4); K.hug(p, ax + X_ * .5 * np.sin(a) * (not mid), n, .080, .0300, f'dawn{0 if ed < .50 else 1}', 'chest', 'petal', .012, .010, .22, mirror=not mid, m=8, nx=5)
# ---- one crown quill, standing for the whole crown
for a, L_, w_ in ((0, .120, .0195), (-30, .066, .0150), (30, .066, .0150)): p, _ = K.hit(h(0, .04, -.020), V(np.sin(rad(a * .5)), 1, 0), .5); d = unit(V(np.sin(rad(a)), np.cos(rad(a)), -.42)); K.quill(p - d * .015, d, (0, .42, 1), L_ * H, w_ * H, 'crown', 'head', 'drop', bend=-.14, camber=.40, mirror=False, m=11, nx=5)
for i, a in enumerate((-24, 0, 24)): d = unit(V(np.sin(rad(a)), .16, -np.cos(rad(a)))); K.quill(V(0, .455, -.225), d, (0, 1, .2), (.13, .16, .13)[i], .030, 'fz_b' if i != 1 else 'dawn2', 'tail0', 'petal', bend=.18, camber=.30, mirror=False, m=9, nx=5)
K.lay()
# ---- wings: one small pair is here, three pairs are only just gone
SH = V(.250, .640, -.060)
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'chest', SH * V(q, 1, 1))
def fan(o, an, dz, L_, w, cnt, sp, pn, bone, fade=None):
    D = unit(V(np.cos(rad(an)), np.sin(rad(an)), dz)); n = V(-.22, .06, 1); n = unit(n - D * (n @ D)); q = np.cross(D, n); q = q if q @ V(np.sin(rad(an)), -np.cos(rad(an)), 0) > 0 else -q
    for j in range(cnt):
        t = j / (cnt - 1); a = rad(sp * t); K.quill(o - n * .005 * j, D * np.cos(a) + q * np.sin(a), n, L_ * lerp(1., .55, t), w * lerp(1., .85, t), pn, bone, 'petal', bend=-.05, camber=.24, twist=-.10, m=11, nx=5)
        if fade: AIR.part(lambda t, x, v: np.clip(fade + (1.05 - fade) * smooth(.35, 1.0, t) + .5 * smooth(.30, .0, t) * (1 - fade) + .16 * x ** 2, 0, 1))
fan(SH, 40, -.20, .300, .050, 5, 62, 'prim', 'waR'); fan(SH + V(0, 0, .014), 34, -.20, .150, .040, 4, 60, 'wcov', 'waR')
for i, (an, L_) in enumerate(((66, .36), (8, .36), (-24, .31))): o = SH + V(0, 0, -.030 - .02 * i); bn = [B(f'veil{i + 1}{s_}', 'chest', o * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))][1]; fan(o, an, -.24, L_, .054, 4, 30, f'hour{i}', bn, fade=.16 + .07 * i)
# ---- the air that holds it, more or less: one ring and a half
AIR.ring(V(.02, .185, -.01), (.22, 1, .16), .235, .080, 'ring1', 'hips', flare=.75, e0=.20, e1=.36, edge=.25, streaks=0., nx=9, m=72, seed=.3, pal='air0')
# ---- fuzz
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; BK = h(0, -.010, .16); el = lambda P: (np.hypot((P - EO) @ eb['u'] / eb['z'] / 1.10, ((P - EO) @ eb['v'] / eb['z'] + .06) / np.where((P - EO) @ eb['v'] > 0, .98, .92)) - 1.) * eb['z']; near = lambda P: np.minimum(el(P), np.linalg.norm(P - BK, axis=1) - .028 * H)
def thr(P): q = (P - A0) @ ax / np.linalg.norm(A1 - A0); a = np.arctan2(P[:, 0], (P - A0) @ F_); return (np.abs(a) < .60 * np.sin(PI * np.clip(q * .9, 0, 1)) + .04) & (q > .20) & (q < 1.06)
def keep(P, N): return (near(P) > .03 * eb['z']) & ~thr(P) & (P[:, 1] > .300)
flow = lambda P, N: unit3(P - h(0, 0, .19)) + V(0, -.25, -.45)
down(K, keep, lambda P, N: lerp(.024, .060, smooth(.0, .26, near(P))), lambda P, N: lerp(.0125, .0245, smooth(.0, .20, near(P))), lambda P, N: np.where(near(P) < .07, 'fz_f', np.where(P[:, 1] < .46, 'fz_u', np.where((N[:, 1] > .45) | (N[:, 2] < -.35), 'fz_b', 'fz'))), lambda P, N: np.where(P[:, 1] < .44, 'hips', np.where(P[:, 1] < .58, 'chest', 'head')), (0, .26, -.36), (.40, 1.02, .36), flow=flow, lift=lambda P, N: np.where(near(P) < .05, .12, .32), width=.42)
# ---- skin: a dark stroke through the eye, like the grown one
def shanks(A, N, q, P): return smooth(.335, .30, A[:, 1]), ramp(['#c8509c', '#6a44b8', '#2a6a9c'], np.clip((A[:, 1] - .13) / .18, 0, 1)), .03
K.coat('#0a5a74', '#17a08e', '#7ce6c8', 'slick', .05, marks=[shanks, K.m_lid('#0a0830', .0014, .0036, .7)], tone=.10, gap=.2)
K.shade = (.72, .84, 1.); K.lift = .10; K.pose = dict(hips=[-.10, .0, .20], head=[.0, .08, -.06], waR=[0, 0, .10], waL=[0, 0, .14], baR=[-.35, 0, .16], baL=[.30, 0, .10]); K.alive = .06
from wonder import wonder
wonder(K, ends=[AIR.fade], into='light', trace='light', colors=['#5a3fd0', '#dcebff', '#fffaf0'], power=(0, .62, -.02), reach=.34)
from solid import solid
solid(K)
K.save(tris=16000)
