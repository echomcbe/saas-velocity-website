"""SKY 2, stage 2. COLIBUZZ, which can start like lightning and has never once stopped on purpose.
One idea: the moment of braking. It leans back, both feet out in front, wings thrown forward, and the air it runs into is pushed in like a tin wall: a dent that stands in front of it for a second.
Clear mark of the family: the sunrise at the throat (now one bright magenta patch with the first gold in it), the needle from night to dawn (half long, a little bent from the last wall), the gold crown (three quills, one hangs over its eye), wings that are still where they were.
Power: its beat; two pairs of older wings hang in the air behind it, and a skid of three crooked rings of wind.
The restless one: half fuzz, half jewel, everything is ruffled, and it is already looking at the next flower."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#8fd8ff'
G_ = globals(); K = Bird('sky_02_s2'); b, B, pal, AIR = start(K, ('#ffffff', '#e8f3ff', '#c6defc', '#b4c8f8'), .18); X_ = V(1, 0, 0); rg = np.random.default_rng(14)
pal('fz', ['#0a5a6c', '#18a890', '#6fe6c2'], rough=.8, fluff=.08); pal('fz_u', ['#1f9f98', '#86eccf', '#dcfff0'], rough=.85, fluff=.12)
pal('back', ['#06304a', '#0b6c7c', '#18b79a'], barbs=.35, under=.30, sheen=.40, rough=.6); pal('flank', ['#0b6c7c', '#1fbfa2', '#8cf0cf'], barbs=.3, under=.22, edgec='#4ec3e8', rough=.6); pal('belly', ['#2fb8a4', '#7eeccd', '#c4ffe6'], barbs=.15, under=.12, glow=(.02, .10), rough=.7); pal('hind', ['#0b6c7c', '#3f6fe0', '#8a50e0', '#e050b8'], barbs=.2, rough=.6)
pal('dawn0', ['#ff8a4a', '#ffc04e', '#fff0a0'], glow=(.25, .60), rough=.6); pal('dawn1', ['#d42c88', '#ff4f78', '#ff9a5e'], glow=(.15, .45), rough=.6); pal('dawn2', ['#7a34c0', '#d42c9c', '#ff5a8a'], glow=(.10, .35), rough=.6)
pal('beak', ['#241a66', '#5a2ca8', '#b444a4', '#ff8a5e', '#ffd88a'], horn=.8, rough=.62); pal('crown', ['#1cc0a0', '#ff6a56', '#ffb04a', '#fff3bd'], glow=(0, .5), rough=.6); pal('claw', ['#5a3a8c', '#c8509c'], rough=.6)
pal('prim', ['#7fb4ea', '#cfe9ff', '#f6fcff', '#ffffff'], barbs=.3, under=.20, rib='#ffffff', rough=.6, glow=(.02, .12)); pal('wcov', ['#0b6c7c', '#1fbfa2', '#7fe8e0', '#d9f6ff'], barbs=.25, under=.36, rough=.65); pal('ribb', ['#8a50e0', '#e050b8', '#ff8a74', '#ffd07a'], barbs=.15, glow=(.05, .35), rough=.6)
for i, c_ in enumerate((['#ffe9a0', '#ffd468', '#fff0b4'], ['#ffae90', '#ff8a78', '#ffcfc0'])): pal(f'hour{i}', c_, glow=(.35, .30), rough=.8)
for i, c_ in enumerate((['#ffffff', '#fff0cc', '#ffdf9a'], ['#ffffff', '#ffd6d0', '#ffb2a6'], ['#ffffff', '#f0d2f4', '#d9a2ea'], ['#ffffff', '#d8e8ff', '#a8ccfa'])): pal(f'air{i}', c_, glow=.22, rough=.8)
# ---- body leaning back against its own speed
PIT = 74; R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); c = V(0, .960, 0); K.H = H = 1.34; K.hc = hc = V(0, 1.365, .060); K.S, K.L = .8, .3; h = K.h; N0 = c + fw * .24; T0 = c - fw * .31 + up * .02; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .16); B('spine', 'hips', c - fw * .02); B('chest', 'spine', c + fw * .10); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.09, -.05) * H); B('jaw', 'head', h(0, -.03, .10)); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .02, [.150, .146, .250], .08, R_); b.ell('chest', c + fw * .11 - up * .020, [.168, .164, .180], .08, R_); b.ell('hips', c - fw * .20, [.112, .110, .150], .08, R_); b.chain('neck', [N0 - fw * .06, hc + V(0, -.07, -.03)], [.130, .118], .09)
e, cc = K._e, K._c; K.nz = .45
e('head', (0, .010, -.024), (.138, .128, .158), .05); e('head', (.050, -.030, .036), (.082, .074, .098), .05); cc('head', (0, .000, .100), (0, -.010, .190), .062, .028, .04); e('jaw', (0, -.034, .100), (.040, .022, .070), .03)
K.eyeball((.110, .010, .078), (.82, .03, .57), 7, .0660, 1.40, [(-1.02, -.14), (-.82, .32), (-.34, .60), (.22, .64), (.76, .46), (1.05, .04), (.86, -.46), (.38, -.79), (-.20, -.82), (-.74, -.56)], sink=.0, hollow=(1.55, 1.42, .74), lift=.40, rim=(.0050, .0092), paint=iris(['#fff3b0', '#ffd45e', '#ff9e54', '#f2688a', '#a044b0', '#4a2a90'], rim='#160a34', dark='#0a0620', pupil=.45, top=.44))
# ---- both feet out in front, as if that ever helped
claws = legs(K, [c - fw * .17 + up * .035 + X_ * .080, V(.108, .705, .175), V(.112, .640, .290), V(.122, .660, .400)], [.050, .030, .0170, .0145], ((-34, .084, .0120), (3, .098, .0126), (36, .084, .0120), (180, .060, .0110)), foot=.0190)
K.freeze(); claws(1.1)
# ---- the needle: half long, with one small kink
bz = lambda z, o: h(0, -.008 - .10 * (max(z - .14, 0) / .50) ** 2 + .010 * np.exp(-((z - .40) / .045) ** 2) + o * lerp(1., .2, (z - .12) / .46), z); zz = np.linspace(.12, .58, 12)
rr_ = np.interp(np.linspace(0, 1, 12), np.linspace(0, 1, 7), [.0240, .0205, .0160, .0128, .0104, .0074, .0016]) * H
K.hard2([bz(z, .0052) for z in zz], rr_, 'beak', 'head', mirror=False, n=44, seg=12, up=(1, 0, 0)); K.hard2([bz(z, -.0094) for z in zz * .982 + .002], rr_ * .80, 'beak', 'jaw', mirror=False, n=44, seg=12, up=(1, 0, 0))
# ---- one magenta patch, with the first gold in it
A0, A1 = hc + V(0, -.075, .050) * H, c + fw * .02 - up * .02; ax = unit(A1 - A0); F_ = unit(np.cross(X_, ax)); F_ = F_ if F_[2] > 0 else -F_; wide = pch([0, .25, .5, .75, 1.], [.62, 1.02, .98, .62, .10])
for r_ in range(9):
    q = r_ / 8; am = float(wide(q)); n_ = max(1, int(round(am / .19)))
    for j in range(n_ + 1):
        a = (j + .5 * (r_ % 2)) * am / n_
        if a > am + .04: continue
        p, n = K.hit(lerp(A0, A1, q * .86), F_ * np.cos(a) + X_ * np.sin(a), .5); mid = a < .02; p[0] *= not mid; ed = np.hypot(a / 1.0, (q - .55) / .62); K.hug(p, ax + X_ * .45 * np.sin(a) * (not mid), n, .078, .0330, f'dawn{0 if ed < .36 else 1 if ed < .74 else 2}', 'neck' if q < .4 else 'chest', 'petal', .008, .010, .30, mirror=not mid, m=8, nx=5)
# ---- body feathers, not quite in rows; behind the hips they already turn into evening
BL = catmull([c + fw * .30, c + fw * .10, c - fw * .12, T0 - fw * .02], 100); NP = lambda p: noise3(np.array([p]), 6., 2)[0]
for i in range(17):
    q = i / 16; k = int(q * 99); o = BL[k]; T_ = -unit(BL[min(99, k + 1)] - BL[max(0, k - 1)]); u_ = unit(np.cross(T_, X_)); u_ = u_ if u_ @ up > 0 else -u_; ho = smooth(.55, .95, q); m_ = 13 if q < .62 else 9
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        dr = u_ * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid; th = a / PI; gq = (p - A0) @ ax / np.linalg.norm(A1 - A0) / .86
        if -.1 < gq < 1.02 and PI - a < float(wide(np.clip(gq, 0, 1))) * .82: continue
        pn = 'hind' if ho > .10 else 'back' if th < .50 else 'flank' if th < .74 else 'belly'; L_ = .112 * lerp(1., 1.9, ho) * rg.uniform(.85, 1.18); lf = .010 + .030 * (NP(p) > .56) * rg.uniform(.3, 1.)
        if ho > .70: K.quill(p - n * .012, -T_ + n * .05 + X_ * rg.uniform(-.12, .12), n, L_, .028, pn, 'tail0', 'drop', bend=.10, side=rg.uniform(-.10, .10), camber=.30, mirror=not mid, m=9, nx=3)
        else: K.hug(p, -T_ + X_ * rg.uniform(-.20, .20), n, L_, .0350, pn, 'chest' if q < .30 else 'spine' if q < .55 else 'hips', 'cov', .004, lf, .20, mirror=not mid, m=8, nx=3)
# ---- two short ribbons where the long ones will grow; one of them already has its curl
for sg, L_, bd in ((1, .46, .42), (-1, .34, .12)):
    o = T0 - fw * .06; P_ = [o + X_ * sg * .02, o + V(sg * .06, -.14, -.06), o + V(sg * .15, -.26, -.12), o + V(sg * (.24 + .10 * bd), -.33, -.15), o + V(sg * (.33 + .16 * bd), -.33 + .10 * bd, -.16)] + ([o + V(.440, -.22, -.17), o + V(.400, -.15, -.17), o + V(.350, -.185, -.17)] if sg > 0 else [])
    K.quill(None, None, ((.0, .4, 1.), (.0, .4, 1.)), 1., .024, 'ribb', 'tail0', 'plume', camber=.3, mirror=False, m=26, path=P_) if 'path' in K.quill.__code__.co_varnames else K.hard2(P_, np.interp(np.linspace(0, 1, len(P_)), [0, .15, .7, 1.], [.010, .017, .013, .003]), 'ribb', 'tail0', mirror=False, n=54, seg=8, flat=.45)
# ---- crown: three quills, one of them in front of its eye
for a, z, L_, w_, dd in ((-10, -.040, .175, .0200, (.0, .92, -.40)), (22, -.030, .150, .0185, (.45, .80, -.35)), (30, .040, .120, .0165, (.80, .34, .46))): p, n = K.hit(h(0, .03, z), V(np.sin(rad(a)), np.cos(rad(a)), 0), .5); d = unit(V(*dd)); K.quill(p - n * .015, d, (0, .5, 1), L_ * H, w_ * H, 'crown', 'head', 'drop', bend=-.22 if a < 28 else -.45, camber=.40, mirror=False, m=11, nx=5)
K.lay()
# ---- wings thrown forward
SH = c + fw * .14 + up * .06 + X_ * .125
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'chest', SH * V(q, 1, 1))
def fan(o, an, dz, L_, w, cnt, sp, pn, bone, r0=0., fade=None, prof='prim', sw=.14, back=0.):
    D = unit(V(np.cos(rad(an)), np.sin(rad(an)), dz)); n = V(-.22, .06, 1); n = unit(n - D * (n @ D)); q = np.cross(D, n); q = q if q @ V(np.sin(rad(an)), -np.cos(rad(an)), 0) > 0 else -q; sd = 1. if np.cross(D, n) @ q > 0 else -1.
    for j in range(cnt):
        t = j / (cnt - 1); a = rad(sp * t ** 1.1); d = D * np.cos(a) + q * np.sin(a); K.quill(o + d * r0 - n * (.005 * j + back), d, n, L_ * lerp(1., .50, t) * rg.uniform(.95, 1.05), w * lerp(1., .85, t), pn, bone, prof, bend=-.06, side=sd * sw, camber=.22, twist=-sd * .16, m=13, nx=5)
        if fade: AIR.part(lambda t, x, v: np.clip(fade + (1.05 - fade) * smooth(.35, 1.0, t) + .5 * smooth(.25, .0, t) * (1 - fade) + .16 * x ** 2, 0, 1))
b.slab('waR', SH - X_ * .05, SH + unit(V(.62, .72, .22)) * .20, .060, .028, V(-.2, .1, 1), .55, .05)
D0 = unit(V(.62, .72, .22)); fan(SH + D0 * .16, 49, .22, .760, .052, 8, 46, 'prim', 'waR'); fan(SH + D0 * .13, 40, .20, .300, .040, 7, 66, 'wcov', 'waR', prof='petal', sw=.05, back=-.016); fan(SH + D0 * .06, 34, .20, .180, .036, 7, 80, 'wcov', 'waR', prof='petal', sw=.05, back=-.030); fan(SH + D0 * .12, 44, .20, .300, .040, 6, 62, 'wcov', 'waR', prof='petal', sw=.05, back=.034)
for i, (an, L_, cnt) in enumerate(((16, .62, 5), (-14, .50, 4))): o = SH + V(0, 0, -.08 - .05 * i); bn = [B(f'veil{i + 1}{s_}', 'chest', (o + X_ * .2) * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))][1]; fan(o, an, -.26, L_, .054, cnt, 26, f'hour{i}', bn, r0=.20, fade=.14 + .08 * i)
# ---- the skid: three crooked rings behind and under it; and the dent in front, where the air was in the way
for i, (o, ax_, R, w) in enumerate(((V(.02, .520, -.16), (.25, 1, .60), .300, .058), (V(-.05, .340, -.20), (-.30, 1, .35), .215, .048), (V(.05, .190, -.18), (.28, 1, .10), .135, .038))): AIR.ring(o, ax_, R, w, f'ring{i + 1}', 'hips' if i < 1 else 'root', flare=.30, e0=.05, e1=.40, edge=.6, streaks=2., nx=9, m=int(90 - 20 * i), seed=.3 + .4 * i, pal=f'air{i}')
DO = V(.0, .920, .640); DN = unit(V(0, .10, 1)); [AIR.ring(DO + DN * z, DN, R, w, f'ringD{i}', 'root', flare=fl, turn=.92, start=st, e0=e_, e1=e_ + .30, edge=.5, streaks=2., nx=7, m=56, seed=.9 + i, pal='air3', ends=(.30, .30)) for i, (z, R, w, fl, e_, st) in enumerate(((.10, .330, .044, .75, .16, .4), (.02, .205, .034, .85, .24, 2.2)))]
# ---- fuzz: face, nape and what is left of the ball it was
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; BK = h(0, -.010, .165); near = lambda P: np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'] * 1.02, np.linalg.norm(P - BK, axis=1) - .036 * H); hd = lambda P: np.linalg.norm((P - hc) / V(1, 1, 1.12), axis=1) < .178 * H
def kf(P, N): return hd(P) & (near(P) > .16 * eb['z']) & ~((P[:, 1] < hc[1] - .050 * H) & (P[:, 2] > hc[2] - .01))
down(K, kf, lambda P, N: lerp(.022, .056, smooth(.0, .15, near(P))), lambda P, N: lerp(.0135, .0260, smooth(.0, .12, near(P))), lambda P, N: np.where(P[:, 1] > hc[1] + .02, 'back', np.where(near(P) < .04, 'flank', 'fz')), 'head', (0, 1.12, -.25), (.32, 1.65, .40), flow=lambda P, N: unit3(P - h(0, 0, .19)) + V(0, -.10, -.60), lift=.16, width=.46)
def kd(P, N): return ~hd(P) & (noise3(P + 1.7, 5.4, 2) > .60) & (P[:, 1] > .74) & (P[:, 1] < 1.24) & (P[:, 0] < .24) & (P[:, 2] < .10)
down(K, kd, .070, .028, lambda P, N: np.where(noise3(P, 9., 2) > .5, 'fz', 'fz_u'), lambda P, N: np.where(P[:, 1] > 1.10, 'chest', np.where(P[:, 1] > .90, 'spine', 'hips')), (0, .70, -.32), (.30, 1.28, .20), lift=.55, width=.42, name='rest of the fuzz')
def shanks(A, N, q, P): return smooth(.150, .185, A[:, 2]) * (A[:, 1] < .74), ramp(['#2a6a9c', '#6a44b8', '#c8509c'], np.clip((A[:, 2] - .16) / .22, 0, 1)), .03
K.coat('#06304a', '#0f8a8c', '#7ce6c8', 'feather', .035, marks=[shanks, K.m_lid('#0a0830', .004, .013, .65)], tone=.10, gap=.2)
K.shade = (.72, .84, 1.); K.lift = .12; K.pose = dict(spine=[.0, .06, .04], neck=[.10, -.06, 0], head=[.12, .16, .14], waR=[0, -.10, .06], waL=[0, .14, -.12], baR=[-.12, 0, .06], baL=[.16, 0, -.02]); K.alive = .06
from wonder import wonder
wonder(K, ends=[AIR.fade], into='light', trace='light', colors=['#5a3fd0', '#dcebff', '#fffaf0'], power='ringD0', reach=.34)
K.save(tris=18000)
