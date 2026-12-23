"""ICE 7. YAKARILLON, the Walking Bell Tower.
ONE IDEA: a bell tent of frozen sound. Every lock of the floor-long hair is a string, and ice bells grow on it in rows like fruit.
Power: the bells, All Thirty Bells and Low Toll.
ANIMAL: yak. High shoulder hump, low broad head, crescent horns, hair to the floor.
MOTIF: the bell (whole body, thirty bells). FLOW: from the back line down to the floor.
COLOUR: snow blue, turquoise, violet shade at the floor, warm bell gold inside the bells.
DIFFERS: the widest and calmest outline, a tent that touches the floor all round; magic is sound."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_07'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(7); K.shade = (.60, .62, .90)
tn('l0', ['#f6fbff', '#d8ecff', '#a9dcee'], barbs=.35); tn('l1', ['#eaf5ff', '#a6dcec', '#5fbcd2'], barbs=.35); tn('l2', ['#bfe4f4', '#6fb4dc', '#7a78dc', '#5a48b4'], barbs=.35); tn('fr', ['#ffffff', '#e4f2ff', '#b4dcf2'], barbs=.3); tn('horn', ['#2a2350', '#4a4486', '#9fb6e6', '#f2f8ff'], rings=9, rough=.4); tn('bell', ['#7ad8e4', '#c9f6fb', '#8fe6ee', '#ffd98a', '#ffbe4a'], glow=(.05, .60), rough=.3); tn('clap', ['#ffcf6a', '#fff0c0'], glow=.7); tn('lid', ['#3a3560', '#6d6a9c', '#8f93c0'])
H = 1.02; hc = V(0, 1.20, 1.20); K.H, K.hc, K.S, K.L = H, hc, 1.7, .7; h = K.h; K.nb = V(0, 1.30, .70); K.nk = [K.nb, hc]; K.tail = [V(0, 1.2, -.95), V(0, .8, -1.1)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, 1.1, -.5)); B('spine', 'hips', V(0, 1.2, 0)); B('chest', 'spine', V(0, 1.25, .4)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, .02, -.16)); B('jaw', 'head', h(0, -.12, .04))
b.ell('hips', V(0, 1.10, -.55), [.40, .40, .44], .1); b.ell('spine', V(0, 1.24, -.05), [.42, .42, .56], .1); b.ell('chest', V(0, 1.28, .42), [.42, .46, .44], .1); b.ell('chest', V(0, 1.55, .22), [.24, .22, .34], .12); b.cap('neck', V(0, 1.34, .62), h(0, .02, -.10), .34, .22, .1)
K.limb('f', 'chest', [(.24, .95, .50), (.25, .48, .50), (.25, .10, .54)], [.15, .10, .09], 'hoof'); K.limb('b', 'hips', [(.24, .95, -.60), (.25, .50, -.66), (.25, .10, -.60)], [.17, .10, .09], 'hoof')
e, cc = K._e, K._c; e('head', (0, .05, .0), (.165, .165, .20), .06); cc('head', (0, .04, .08), (0, -.15, .33), .135, .100, .07); e('head', (0, -.185, .355), (.122, .080, .080), .05); e('jaw', (0, -.215, .22), (.078, .050, .15), .05); cc('head', (.045, .110, .10), (.150, .085, .06), .030, .030, .05); b.ell('head', h(.062, -.170, .432), V(.030, .020, .030) * H, .012, rot(0, 30, 25), -1); b.cut('jaw', h(0, -.222, .36), np.array([.105, .004, .10]) * H, .006, rot(4))
b.slab('head', h(.16, .08, -.04), h(.32, .02, -.06), .040, .050, unit(V(.1, -.4, 1)), .35, .03)
orb(K, (.130, .030, .130), (.80, .02, .60), .0520, ['#ffe9b0', '#f0b24a', '#7a4a3a', '#2a1a3a'], pupil=.50)
K.hard2([h(.11, .17, -.03), h(.30, .20, -.04), h(.55, .30, .02), h(.70, .56, .08), h(.64, .86, .14), h(.50, 1.02, .18)], np.array([.080, .078, .066, .048, .024, .003]) * H, 'horn', 'head', n=34, seg=14)
Q = pch([0, .40, .80, 1.20, 1.52, 1.76, 1.90], [1.06, .93, .80, .68, .54, .36, .02])
def tent(a, y, off=0.): q = float(Q(np.clip(y, 0, 1.90))) + off; return V(.86 * q * np.sin(a), y, 1.10 * q * np.cos(a) - .06)
bone_ = lambda a: 'chest' if np.cos(a) > .35 else 'spine' if np.cos(a) > -.45 else 'hips'
for k, (n_, y0, y1, off, r0, pl) in enumerate(((58, 1.12, .035, -.02, .062, 'l2'), (48, 1.56, .52, .03, .062, 'l1'), (40, 1.90, .98, .07, .070, 'l0'))):
    for i in range(n_):
        a = TAU * (i + .5) / n_; f = np.cos(a)
        if f > .965 and y0 > 1.2: continue
        y1_ = y1 + .05 * np.sin(a * 7 + k); t = np.linspace(0, 1, 13); C = np.array([tent(a + .10 * np.sin(q * 5 + a * 3) * q * .35, lerp(y0, y1_, q ** .92), off + .05 * q ** 3) for q in t]); K.rope(C, [.030, r0, r0 * 1.05, r0 * .8, .004], pl, bone_(a), seg=7, up=V(np.sin(a), .1, np.cos(a)), flat=.55)
def bell(p, s, bn):
    pts = [p + V(0, .9, 0) * s, p + V(0, .75, 0) * s, p + V(0, .35, 0) * s, p - V(0, .25, 0) * s, p - V(0, .75, 0) * s, p - V(0, .90, 0) * s]; K.hard2(pts, np.array([.10, .34, .46, .52, .72, .86]) * s, 'bell', bn, mirror=False, n=16, seg=14); K.ball(p - V(0, .95, 0) * s, .30 * s, 'clap', bn, mirror=False) if not isinstance(K.ball, dict) else Beast.ball(K, p - V(0, .98, 0) * s, .30 * s, 'clap', bn, mirror=False)
for n_, y, s, off in ((13, .36, .076, .10), (11, .88, .060, .13), (7, 1.34, .048, .13)):
    for i in range(n_):
        a = TAU * (i + .5 + .28 * np.sin(i * 5.3 + y * 9)) / n_; bell(tent(a, y + .13 * np.sin(i * 2.4 + y * 7), off), s * (1 + .28 * np.sin(i * 3.7 + y)), bone_(a)) if np.cos(a) < .86 or y < .6 else None
for x, l, z in ((0, .16, .10), (.05, .20, .10), (.10, .24, .07), (.15, .34, .02), (.19, .44, -.04)):
    p = h(x, .215, z - .05); C = line([p, p + V(x * .5 + .01, -.02, .10) * H, p + V(x * .9 + .02, -l * .55, .14 - x * .4) * H, p + V(x * 1.0 + .02, -l, .10 - x * .5) * H], 11); [K.rope(C + V(.022 * j + .004, -.01 * j * j, .008 * (j % 2)) * (1 if x > 0 or j else 0), [.010, .015, .011, .001], 'fr', 'head', seg=5, up=V(x * 3, .4, 1), mirror=x > 0 or j != 0, flat=.5) for j in range(-1, 2)]
EY = V(.130, .030, .130); hq = lambda P: (P - hc) / H
def y_keep(P, N): q = hq(P); hd = q[:, 2] > -.22; return np.where(hd, (np.linalg.norm((q - EY) / V(.075, .07, .09), axis=1) > 1) & (q[:, 2] < .34) & (q[:, 1] > -.30), P[:, 1] > 1.15)
def y_flow(P, N):
    q = hq(P); hd = (q[:, 2] > -.22)[:, None]; face = V(0, -.75, -.65) * (q[:, 1:2] < .0) + V(.35, .15, -.9) * (q[:, 1:2] >= .0); back = np.c_[np.sign(P[:, 0]) * .9 + 0 * P[:, 0], np.full(len(P), -.9), np.full(len(P), -.25)]; return np.where(hd, face, back)
y_len = lambda P, N: np.where(hq(P)[:, 2] > -.22, lerp(.034, .085, smooth(.22, -.15, hq(P)[:, 2])), .26)
pelt(K, (0, .7, -1.3), (.75, 2.0, 1.75), y_keep, y_flow, y_len, lambda P, N: y_len(P, N) * np.where(hq(P)[:, 2] > -.22, .36, .19), lambda P, N: np.select([hq(P)[:, 2] > -.10, P[:, 2] > .55, P[:, 2] > .2, P[:, 2] > -.4], ['head', 'neck', 'chest', 'spine'], 'hips'), lambda P, N: np.where(noise3(P * V(2, 1, 1), 7., 2) > .56, 'fr', 'l0'), lift=.12, width=.15, sag=.06)
K.coat('#8fa4d8', '#b4c6ec', '#cfe0f6', 'fur', .04, .5, tone=.10, gap=.25, nose='#3a3560', mouthc='#2a2350', marks=[K.m_head('#cfdcf4', (0, -.18, .38), (.15, .10, .10), .8)])
K.pose = dict(head=[.04, .16, .05]); K.extra = dict(lid='#7f86bc')
from wonder import wonder
wonder(K, flow=[('l0', .2)], trace='frost', power='bell', reach=.4)
K.save(res=.0090, tris=30000)
