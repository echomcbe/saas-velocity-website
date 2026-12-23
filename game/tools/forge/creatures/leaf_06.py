"""LEAF 06. FRONDAGON, the garden wall.

One idea: a long arch of towering leaves on its back, lit from inside like the windows of a street at night, with the shadows of seedlings growing behind the green.
Power: the light in the greatest leaf over the hips, it runs from leaf to leaf until all stand open like half a sun, Green Half Sun
Real animal, still readable: a stegosaur, by the high hips, the small head near the ground and the thorned tail. Everything else is garden: leaves for plates, a hide like the bark of an old hedge, moss on the shoulders.
What cannot be: rooms full of light behind leaves no thicker than a hand; something is growing in them.
For the effects builder: the wind stops dead beside it, seeds hang waiting in the air and only fall when it has passed.
Motif: the pointed arch of a leaf. Big: the leaves. Medium: hips, legs like gate posts. Small: panes, buds.
Colour: midnight teal body, lime light, magenta rims. The light: behind the leaves.
Differs from the others of the class: the longest, one great arch from nose to tail; light in tall standing windows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#d8f05a'
K = Leafy('leaf_06'); K.joint = 0.16; b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(6)
# ---- a leaf like a lit window: dark ribs as glazing bars, warm lime behind, shadows of seedlings, a magenta rim
def pane(P, N, t, x, c, e):
    n = noise3(P, 1.3, 3) - .5; mid = smooth(.055, .025, x); f = (t * 7.5 - x * 2.3) % 1; side = smooth(.075, .035, np.minimum(f, 1 - f)) * smooth(1., .9, x); bar = np.maximum(mid, side * .85); core = np.exp(-((t - .40) / .36) ** 2) * smooth(1.05, .15, x)
    g = ramp(['#1f7a4a', '#7ac832', '#d6ee4a', '#fff6a8'], np.clip(core * 1.05 + .30 * n, 0, 1)); sh = np.zeros(len(t))
    for x0, t0, h, s_ in ((.36, .16, .24, 1.), (.62, .30, .15, .7), (.22, .46, .17, .75)):          # seedlings: a stalk and two leaves, as shadows
        u, v = (x - x0) * .42, t - t0; st_ = smooth(.007, .003, np.abs(u - .02 * np.sin(v / h * 2.5))) * (v > 0) * (v < h); lf = 0
        for sg in (-1, 1): a, b_ = u - .02 * np.sin(2.5) - sg * .030 * s_, v - h - .016 * s_; ca, sa = np.cos(.6 * sg), np.sin(.6 * sg); lf = np.maximum(lf, smooth(1.15, .85, ((a * ca + b_ * sa) / (.036 * s_)) ** 2 + ((-a * sa + b_ * ca) / (.017 * s_)) ** 2))
        sh = np.maximum(sh, np.maximum(st_, lf))
    c = mix(g, hexc('#0f3a3a'), np.maximum(bar, sh * .92)); rim = smooth(.80, .90, np.maximum(x, smooth(.80, 1.02, t) * 1.0)); c = mix(c, hexc('#d6378f'), rim); lit = (1 - np.maximum(bar, sh)) * (1 - rim); return c, .03 * bar, c * (.12 + .62 * core * lit)[:, None]
K.paint('win', ['#ffffff'], pane, rough=.55); K.paint('thorn', ['#1a3a44', '#d6378f', '#ffd0e0'], rough=.45); K.paint('claw', ['#5a5a3a', '#c8b87a', '#efe2b0'], rough=.55); K.paint('moss', ['#24523c', '#5f9a3a', '#c8dc4a'], veined('#e8f0a0', 5, .1, amt=.3), rough=.7); K.paint('bloom', ['#ffe0a0', '#f07ab0', '#d6378f'], rough=.5); K.paint('heart', ['#ffd45a', '#fff0a0'], glow=.3)
# ---- a long low hill of an animal
H = 2.45; hc = V(0, 1.78, 4.30); K.H, K.hc, K.S, K.L = H, hc, 4., 11.; M = lambda x, y, z: hc + V(x, y, z) * H; K.nk, K.nb = [V(0, 2.05, 2.55), hc], V(0, 2.05, 2.55)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 3.20, -.95]); B('spine', 'hips', [0, 3.05, .05]); B('chest', 'spine', [0, 2.65, 1.15]); B('neck', 'chest', [0, 2.20, 2.20]); B('neck1', 'neck', [0, 1.80, 3.05]); B('head', 'neck1', M(0, .02, -.32)); B('jaw', 'head', M(0, -.12, .0))
LN = [(1.62, 3.55, .50), (1.95, 2.75, .74), (2.42, 1.60, 1.10), (2.86, .20, 1.38), (3.02, -1.10, 1.44), (2.98, -2.10, 1.14)]; LC = catmull([V(0, y, z) for y, z, r in LN], 26); LR = np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, 6), [r for y, z, r in LN])
for i in range(25): z = LC[i][2]; b.cap('neck1' if z > 2.9 else 'neck' if z > 1.9 else 'chest' if z > .7 else 'spine' if z > -.4 else 'hips', LC[i], LC[i + 1], LR[i], LR[i + 1], .16)
b.ell('hips', [0, 3.0, -1.0], [1.30, 1.50, 1.70], .3)          # also tells the grid how high the back is, it only knows the radius of ellipsoids
b.cap('neck1', [0, 1.66, 3.4], M(0, .0, -.12), .54, .50, .24)
TL = catmull([V(0, 2.98, -2.0), V(0, 2.82, -3.0), V(0, 2.55, -4.0), V(0, 2.35, -5.0), V(0, 2.55, -5.9), V(0, 2.95, -6.6)], 13); TR = np.interp(np.linspace(0, 1, 13), [0, .3, .6, 1], [1.18, .72, .38, .13])
for i in range(4): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TL[i * 3])
for i in range(12): b.cap(f'tail{i // 3}', TL[i], TL[i + 1], TR[i], TR[i + 1], .20 if i < 3 else .06)
K.tail = [TL[0], TL[-1]]
K.fleg = K.column('f', 'chest', [(.72, 1.95, 1.40), (1.00, 1.10, 1.28), (.98, .34, 1.50)], [.70, .43, .33], 1.12); b.ell('faR', [.80, 2.05, 1.35], [.46, .80, .62], .30, rot(-14)); b.ell('fbR', [1.04, 1.12, 1.46], [.45, .33, .42], .10); K.bleg = K.column('b', 'hips', [(.70, 2.65, -.95), (1.08, 1.55, -.66), (1.02, .38, -1.05)], [1.02, .55, .36], 1.12); b.ell('bbR', [1.12, 1.58, -.40], [.56, .42, .52], .12)
for bn, P_, n_, w_ in (('fbR', K.fleg[-1], 4, .30), ('bbR', K.bleg[-1], 3, .33)):          # broad feet with real toes, each with a blunt nail of horn
    b.ell(bn, P_ + V(0, -.14, .10), [.46, .24, .48], .12)
    for i in range(n_): a = lerp(-.85, .85, i / (n_ - 1)); d = V(np.sin(a), 0, np.cos(a)); q = P_ + V(0, -.17, .10) + d * V(.40, 0, .46); b.ell(bn, q, [.135, .165, .19], .035, rot(0, np.degrees(a), 0)); K.claws.append((bn, q + d * .11 + V(0, .0, 0), unit(d + V(0, -.30, 0)), 3.6))
# ---- head: long, narrow, a beak of horn, cheeks; the bone runs out over the eye
b.ell('head', hc, V(.24, .235, .34) * H, .08 * H); b.cap('head', M(0, .02, .15), M(0, -.10, .62), .215 * H, .130 * H, .08 * H); b.ell('head', M(.115, -.09, .10), V(.13, .15, .26) * H, .08 * H); b.cap('head', M(.08, .12, .24), M(.13, .13, -.10), .070 * H, .080 * H, .08 * H); b.ell('jaw', M(0, -.20, .30), V(.13, .075, .30) * H, .06 * H); b.cap('head', M(0, -.06, .56), M(0, -.20, .735), .125 * H, .050 * H, .04 * H); b.cap('head', M(.135, .118, .27), M(.215, .118, -.02), .034 * H, .040 * H, .05 * H); b.cap('head', M(.0, .13, .30), M(0, -.01, .60), .050 * H, .045 * H, .05 * H); b.ell('head', M(.090, -.004, .535), V(.058, .050, .066) * H, .035 * H); b.cut('head', M(.098, -.004, .565), V(.044, .032, .050) * H, .020 * H)
K.nz = .65; K.mouth(-.155, .30, .74, .013, .16, 4.); K.nos = [(.085, -.010, .56)]
from eyes import alive
import hero
from hero import eye_paint
EY = [(-1.02, -.10), (-.70, .32), (-.10, .50), (.52, .46), (1.02, .12), (.90, -.32), (.40, -.60), (-.24, -.62), (-.78, -.44)]
b.cut('head', M(.335, .030, .145), V(.105, .085, .140) * H, .035 * H)          # a clean shallow socket, or the cheek swallows half the eye
b.cap('head', M(.222, .094, .225), M(.236, .092, .070), .021 * H, .021 * H, .022 * H); b.cap('head', M(.215, -.036, .205), M(.226, -.034, .085), .014 * H, .014 * H, .020 * H)          # heavy lids of scale above and below
def eyefn(x, y, shape, **k): c, e = eye_paint(x, y, shape, top='#a85a1a', low='#ffe08a', slit=.01, tall=.01, iris=k['iris'], edge=k['edge'], glow=.1, spark=0., lash='#0a2026'); return alive(c, e, x, y, iris=k['iris'], pupil=(.42, .42), calm=.3, edge=k['edge'], glow=.6)
hero.eye_paint = eyefn
K.freeze()
EYC, EYD = M(.205, .028, .150), unit(V(.90, .04, .40))
def eyeb(P, N, t, x, c, e):
    """A calm old eye: brown gold with fine spokes, a round dark pupil, one small light."""
    f = np.clip((t - .5) * 2, 0, 1) ** 1.45; an = noise3(N * 9., 1., 3); c = ramp(['#0a1c20', '#0a1c20', '#0a1c20', '#7a4416', '#d8902a', '#ffd070', '#ffb83a', '#0a0c0e', '#050608', '#050608'], f); iris = smooth(.28, .36, f) * smooth(.76, .70, f); c = c * (1 - .35 * iris * smooth(.45, .62, an))[:, None]; sp = smooth(.984, .992, N @ unit(EYD + V(.05, .42, .22))); return mix(c, hexc('#fffbe8'), sp), 0 * t, c * (.25 * iris)[:, None] + sp[:, None] * .8
K.paint('eyeb', ['#ffffff'], eyeb, rough=.15); K.orb(EYC, (.070 * H, .058 * H, .070 * H), 'eyeb', 'head', EYD, 25, 36, mirror=True)
# ---- the street of leaves
SP = catmull([V(0, 0, 3.05), V(0, 0, 2.2), V(0, 0, 1.2), V(0, 0, .1), V(0, 0, -1.0), V(0, 0, -2.2), V(0, 0, -3.5), V(0, 0, -4.8)], 80); LFS = [(2.75, .80), (2.25, 1.25), (1.65, 1.85), (.95, 2.55), (.15, 3.25), (-.72, 3.75), (-1.62, 3.55), (-2.45, 2.85), (-3.20, 2.10), (-3.88, 1.45), (-4.50, .95)]
seg = lambda z: 'neck1' if z > 2.9 else 'neck' if z > 2. else 'chest' if z > .7 else 'spine' if z > -.4 else 'hips' if z > -1.9 else 'tail0' if z > -2.9 else 'tail1' if z > -4. else 'tail2'
mid_y = lambda z: np.interp(z, [-6.6, -5.9, -5., -4., -2.9, -1.8, -.95, .25, 1.3, 3.], [2.95, 2.55, 2.35, 2.55, 2.95, 3.15, 3.1, 2.75, 2.35, 1.8])
for i, (z, L) in enumerate(LFS):
    s_ = 1 if i % 2 else -1; p, n = K.hit(V(0, mid_y(z), z), V(.16 * s_, 1, 0), 2.2); lean = np.interp(z, [-4.5, -.7, 2.75], [-.62, -.10, .50]); d = unit(V(.13 * s_, 1, lean)); bn = B(f'leaf{i}', seg(z), p)
    K.blades([(p - d * L * .045, d, V(1, -.10 * s_, 0), L, L * .335, .05 * s_, .0, .10 * s_)], 'win', bn, 'broad', 30, 13, fold=.16, wave=.05, waves=4, thick=.022)
# smaller leaves crowd round every root, thorns on the tail
it = {}
for z in np.arange(-4.6, 2.9, .17): x = rr.uniform(.0, .42); p, n = K.hit(V(0, mid_y(z), z), V(x * np.interp(abs(z + .7), [0, 4], [1.6, .9]), 1, 0), 2.2); it.setdefault(seg(z), []).append((p - n * .03, n + V(rr.uniform(-.1, .8), .1, rr.normal(0, .6)), unit(V(.4, 1, 0)), rr.uniform(.35, .65), rr.uniform(.09, .14), -.35))
for bn, q in it.items(): K.blades(q, 'moss', bn, 'mango', 9, 5, fold=.25, thick=.05, mirror=True)
for q_, a, L in ((9.4, .35, 1.25), (11.0, .20, 1.10)): j = int(q_); p = lerp(TL[j], TL[j + 1], q_ - j); K.tube([p, p + V(.55, .30, -.12) * L * .55, p + V(.80, .62, -.40) * L], [.150, .100, .006], 'thorn', 'tail3', 12, 9, True)
K.claw(1.6)
# ---- hide: big pebbles, light from the leaves falls on the back
def light(A, N, q, P): top_ = smooth(.15, .95, N[:, 1]) * smooth(1.2, .2, A[:, 0]) * smooth(3.4, 2.2, A[:, 2]) * smooth(-5., -3.8, A[:, 2]); return top_ * .75, ramp(['#4f9a3a', '#b8dc4a'], noise3(P, 2.2, 2)), .16 * top_
def dark(A, N, q, P): return smooth(1.5, .2, A[:, 1]) * .8, '#10262e', 0.
def dapple(A, N, q, P): n = noise3(P, 1.15, 3); return smooth(.48, .70, n) * smooth(1.2, 2.4, A[:, 1]) * .40, '#2f7a6c', 0.
def muzz(A, N, q, P): return smooth(.50, .62, (A[:, 2] - hc[2]) / H + .05 * noise3(P, 8., 2)), ramp(['#1c3a38', '#3f5a48', '#8f9060', '#b8ac78'], np.clip(.15 + .75 * smooth(.55, .80, (A[:, 2] - hc[2]) / H) + .5 * (noise3(P * V(3.5, 3.5, .7), 2.2, 3) - .5), 0, 1)), 0.
K.coat('#1f5a5e', '#17424c', '#3f7a62', 'scales', .16, marks=[dark, dapple, light, muzz], nose='#2a3a3a', mouthc='#10262a', tone=.20, gap=.45); K.shade = (.45, .60, .72)
K.pose = dict(spine=[-.02, .03, 0], chest=[.0, .06, 0], neck=[.02, .16, 0], neck1=[-.06, .16, 0], head=[.02, .20, .06], jaw=[-.046, 0, 0], tail0=[.0, .06, 0], tail1=[-.04, .10, 0], tail2=[-.06, .12, 0], faR=[-.20, 0, 0], faL=[.16, 0, 0], baR=[.12, 0, 0], baL=[-.14, 0, 0], root=[0, -.62, 0])
from wonder import wonder
wonder(K, flow=[('win', .5), ('moss', .3)], trace='leaves', power='leaf5', reach=2.2, colors=['#0f3a3a', '#a8dc3a', '#fff6a8'])
from solid import solid; solid(K)
K.save(res=.046, tris=92000)
