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
    g = ramp(['#1f7a4a', '#68b82a', '#a8d02c', '#d8d448'], np.clip(core * 1.05 + .30 * n, 0, 1)); sh = np.zeros(len(t))
    for x0, t0, h, s_ in ((.36, .16, .24, 1.), (.62, .30, .15, .7), (.22, .46, .17, .75)):          # seedlings: a stalk and two leaves, as shadows
        u, v = (x - x0) * .42, t - t0; st_ = smooth(.007, .003, np.abs(u - .02 * np.sin(v / h * 2.5))) * (v > 0) * (v < h); lf = 0
        for sg in (-1, 1): a, b_ = u - .02 * np.sin(2.5) - sg * .030 * s_, v - h - .016 * s_; ca, sa = np.cos(.6 * sg), np.sin(.6 * sg); lf = np.maximum(lf, smooth(1.15, .85, ((a * ca + b_ * sa) / (.036 * s_)) ** 2 + ((-a * sa + b_ * ca) / (.017 * s_)) ** 2))
        sh = np.maximum(sh, np.maximum(st_, lf))
    c = mix(g, hexc('#0f3a3a'), np.maximum(bar, sh * .92)); rim = smooth(.885, .935, np.maximum(x, smooth(.80, 1.02, t) * 1.0) + .16 * (noise3(P, 2.6, 3) - .5)); c = mix(c, hexc('#d6378f'), rim); lit = (1 - np.maximum(bar, sh)) * (1 - rim); return c, .03 * bar, c * (.12 + .62 * core * lit)[:, None]
K.paint('win', ['#ffffff'], pane, rough=.55); K.paint('thorn', ['#2a3a4c', '#d6378f', '#ff7ac0', '#ffd8ec'], glow=(.05, .75), rough=.4); K.paint('bark', ['#2a1c22', '#5a3a30', '#9a6a44', '#c89a62'], lambda P, N, t, x, c, e: (c * (.62 + .60 * noise3(np.c_[P[:, 0] * 9, P[:, 1] * 9, P[:, 2] * 1.6], 2.2, 3))[:, None], .012 * noise3(np.c_[P[:, 0] * 9, P[:, 1] * 9, P[:, 2] * 1.6], 2.2, 3), e), rough=.8); K.paint('fan', ['#2f7a3a', '#8ccc3a', '#e8f47a', '#f07ab0'], veined('#fffad0', 7, .07, amt=.5), glow=(.03, .28), rough=.55); K.paint('claw', ['#5a5a3a', '#c8b87a', '#efe2b0'], rough=.55); K.paint('moss', ['#24523c', '#5f9a3a', '#c8dc4a'], veined('#e8f0a0', 5, .1, amt=.3), rough=.7); K.paint('bloom', ['#ffe0a0', '#f07ab0', '#d6378f'], rough=.5); K.paint('heart', ['#ffd45a', '#fff0a0'], glow=.3)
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
b.ell('head', hc, V(.24, .235, .34) * H, .08 * H); b.cap('head', M(0, .02, .15), M(0, -.045, .43), .215 * H, .128 * H, .07 * H); b.ell('head', M(.115, -.09, .10), V(.13, .15, .26) * H, .08 * H); b.cap('head', M(.08, .12, .24), M(.13, .13, -.10), .070 * H, .080 * H, .08 * H); b.ell('jaw', M(0, -.205, .245), V(.115, .062, .265) * H, .05 * H); b.cap('jaw', M(0, -.200, .40), M(0, -.182, .560), .066 * H, .030 * H, .035 * H); b.cap('head', M(0, -.050, .42), M(0, -.098, .570), .112 * H, .058 * H, .035 * H); b.cap('head', M(.135, .118, .27), M(.215, .118, -.02), .034 * H, .040 * H, .05 * H); b.cap('head', M(.0, .110, .30), M(0, -.030, .580), .034 * H, .020 * H, .022 * H); b.cut('head', M(.112, -.006, .464), V(.034, .013, .034) * H, .010 * H, rot(32, 0, 0))
K.nz = .30; K.mouth(-.150, .24, .60, .013, .16, 4.); K.nos = []
from eyes import alive
import hero
from hero import eye_paint
EY = [(-1.02, -.10), (-.70, .32), (-.10, .50), (.52, .46), (1.02, .12), (.90, -.32), (.40, -.60), (-.24, -.62), (-.78, -.44)]
b.cut('head', M(.335, .030, .145), V(.110, .106, .160) * H, .035 * H)          # a clean shallow socket, or the cheek swallows half the eye
b.cap('head', M(.216, .096, .240), M(.232, .092, .060), .019 * H, .019 * H, .022 * H); b.cap('head', M(.215, -.060, .215), M(.228, -.058, .080), .014 * H, .014 * H, .020 * H)          # heavy lids of scale above and below
def eyefn(x, y, shape, **k): c, e = eye_paint(x, y, shape, top='#a85a1a', low='#ffe08a', slit=.01, tall=.01, iris=k['iris'], edge=k['edge'], glow=.1, spark=0., lash='#0a2026'); return alive(c, e, x, y, iris=k['iris'], pupil=(.42, .42), calm=.3, edge=k['edge'], glow=.6)
hero.eye_paint = eyefn
for p_, q_, r_, s_, k_ in ((M(0, .034, .37), M(0, .000, .490), .052, .066, .040), (M(0, .000, .490), M(0, -.050, .575), .066, .055, .030), (M(0, -.050, .575), M(0, -.112, .616), .055, .035, .018), (M(0, -.112, .616), M(0, -.176, .624), .035, .011, .010)): b.cap('head', p_, q_, r_ * H, s_ * H, k_ * H)          # the ridge of the beak runs from the brow to the hook in one curve, one skin with the muzzle
K.freeze()
EYC, EYD = M(.207, .020, .150), unit(V(.90, .04, .40))
E1 = unit(np.cross(V(0, 1, 0), EYD)); E2 = np.cross(EYD, E1)
def eyeb(P, N, t, x, c, e):
    """The iris is a young leaf held against the sun: a midrib, side veins, light between them; the pupil is the gap of a bud."""
    N = N * np.c_[np.where(P[:, :1] < 0, -1., 1.), np.ones((len(P), 2))]          # the other eye is a mirror picture
    u, v, w = N @ E1, N @ E2, N @ EYD; r_ = np.arccos(np.clip(w, -1, 1)); ir = smooth(1.30, 1.18, r_); n = noise3(N * 6., 1., 3) - .5
    I = ramp(['#fff6a0', '#e6f050', '#a4d832', '#4f9a2a', '#143c24', '#08201c'], np.clip(r_ / 1.16 + .10 * n, 0, 1)); k = (v * 5.2 - np.abs(u) * 3.0 + .15 * n) % 1; rib = np.maximum(smooth(.050, .018, np.abs(u)), .85 * smooth(.13, .04, np.minimum(k, 1 - k))); I = mix(I, hexc('#2a6a20'), .75 * rib)
    pu = smooth(1.08, .92, (np.abs(u) / .20) ** 1.35 + (np.abs(v) / .40) ** 1.35); c = mix(np.tile(hexc('#08181a'), (len(P), 1)), I, ir); c = mix(c, hexc('#04080a'), pu); sp = smooth(.986, .993, N @ unit(EYD + V(.0, .27, .22)))
    return mix(c, hexc('#fffbe8'), sp), 0 * t, c * (.62 * ir * (1 - pu) * (1 - .6 * rib))[:, None] + sp[:, None] * .8
K.paint('eyeb', ['#ffffff'], eyeb, rough=.15); K.orb(EYC, (.072 * H, .078 * H, .083 * H), 'eyeb', 'head', EYD, 29, 40, mirror=True)
K.paint('lidp', ['#6d9478', '#7fa685', '#6d9478'], lambda P, N, t, x, c, e: (c * (.80 + .35 * noise3(P, 6., 2))[:, None], 0 * t, e), rough=.7)
for up_, r_ in ((1, .013), (-1, .006)): K.tube([EYC + (E1 * a_ + E2 * b_ * up_ + EYD * c_) * H for a_, b_, c_ in ((-.074, .020, .010), (-.050, .056, .040), (0, .068, .052), (.050, .054, .040), (.074, .014, .010))], [.004 * H, r_ * .8 * H, r_ * H, r_ * .8 * H, .004 * H], 'lidp', 'head', 14, 9, True)          # lids of skin hold the eye: it sits in the skull, not on it
# ---- the point of the beak: a nut's tip, drawn down over the lower half; it is hard and stays with the skull
def nutc(P):          # polished nut: warm brown, a little lighter to the tip, fine lines that run from the root to the tip
    z = (P[:, 2] - hc[2]) / H; y = (P[:, 1] - hc[1]) / H - np.interp(z, [.40, .56, .63], [-.045, -.090, -.140]); th = np.arctan2(P[:, 0] / H, y); ln = noise3(np.c_[np.cos(th) * 11, np.sin(th) * 11, z * 2.6], 1.6, 3); f = smooth(.47, .60, ln) * .34 + smooth(.52, .57, noise3(np.c_[np.cos(th) * 26, np.sin(th) * 26, z * 3.2], 1.6, 2)) * .16
    return ramp(['#74401f', '#94572a', '#b27434', '#c48c48'], np.clip(.12 + .75 * smooth(.38, .66, z) + .10 * (noise3(P, 1.2, 2) - .5), 0, 1)) * (1 - f)[:, None]
K.paint('nut', ['#ffffff'], lambda P, N, t, x, c, e: (nutc(P) * .86, 0 * t, e), rough=.30)
# ---- bark: one line from the root of the beak over the brow and the skull to the first leaf of the sail, moss between the plates
mid_y = lambda z: np.interp(z, [-6.6, -5.9, -5., -4., -2.9, -1.8, -.95, .25, 1.3, 3.], [2.95, 2.55, 2.35, 2.55, 2.95, 3.15, 3.1, 2.75, 2.35, 1.8])
it, mo = {}, {}; mid = lambda z: M(0, .02, z) if z > -.22 else V(0, mid_y(hc[2] + z * H), hc[2] + z * H); bnz = lambda z: 'head' if z > -.24 else 'neck1' if hc[2] + z * H > 2.9 else 'neck'
for k, (x0, n_, L, z0, z1) in enumerate(((.20, 16, .165, .385, -.52), (.60, 14, .160, .340, -.42), (1.15, 9, .140, .02, -.32))):
    for i in range(n_):
        u = i / (n_ - 1); z = lerp(z0, z1, u); p, n = K.hit(mid(z), V(x0, 1, 0), .6 * H); g_ = np.sin(PI * (.18 + .74 * u)); d = unit(V(.30 * x0, .10, -1)); d = unit(d - n * (d @ n) * .74); it.setdefault(bnz(z), []).append((p - d * .045 * H - n * .004 * H, d, n, L * H * (.62 + .45 * g_), .062 * H * (.45 + .65 * g_), .06, rr.normal(0, .06)))
        if i % 2 == k % 2 and bnz(z) != 'head': q, m_ = K.hit(mid(z - .03), V(x0 + .24, 1, 0), .6 * H); [mo.setdefault(bnz(z), []).append((q - m_ * .02, m_ + V(rr.normal(0, .7), .1, rr.normal(-.4, .6)), unit(V(.3, 1, .2)), rr.uniform(.13, .24), rr.uniform(.030, .050), -.3)) for _ in range(3)]
K.tube([M(.120, .112, .372), M(.180, .112, .290), M(.224, .104, .175), M(.226, .098, .060), M(.190, .100, -.050)], [.004 * H, .036 * H, .052 * H, .040 * H, .004 * H], 'bark', 'head', 16, 10, True, .10, flat=.46, up=(0, 1, 0))          # one ledge of bark, grown out of the skull and thin at both ends: it shades the eye
for bn, q in it.items(): K.blades(q, 'bark', bn, 'broad', 6, 3, fold=.22, wave=.05, waves=3, thick=.20, mirror=True)
for bn, q in mo.items(): K.leaflets(q, 'moss', bn, mirror=True)
for q, (L, w) in enumerate(((.21, .040), (.27, .050), (.31, .056), (.29, .052), (.22, .044))):
    a = lerp(-.75, .95, q / 4); p, n = K.hit(M(0, -.075 + .030 * q, -.045 - .014 * q), X_, .6 * H); d = unit(V(.62, np.sin(a), -.72 * np.cos(a))); K.blades([(p - n * .02 * H, d, unit(V(.75, .1, .65)), L * H, w * H, .12, 0.)], 'fan', 'head', 'mango', 13, 7, fold=.22, wave=.04, waves=3, thick=.04, mirror=True)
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
for bn, q in it.items(): K.leaflets(q, 'moss', bn, mirror=True)
for q_, a, L in ((9.2, .35, 1.95), (11.0, .20, 1.70)): j = int(q_); p = lerp(TL[j], TL[j + 1], q_ - j); K.tube([p + V(.10, .05, -.02), p + V(.24, .12, -.05), p + V(.55, .30, -.12) * L * .55, p + V(.80, .62, -.40) * L], [.10, .185, .150, .008], 'thorn', 'tail3', 12, 9, True)
K.claw(1.6)
# ---- hide: big pebbles, light from the leaves falls on the back
def light(A, N, q, P): top_ = smooth(.15, .95, N[:, 1]) * smooth(1.2, .2, A[:, 0]) * smooth(3.4, 2.2, A[:, 2]) * smooth(-5., -3.8, A[:, 2]); return top_ * .75, ramp(['#4f9a3a', '#b8dc4a'], noise3(P, 2.2, 2)), .16 * top_
def dark(A, N, q, P): return smooth(.50, .05, A[:, 1]) * .55, '#2a3a30', 0.
def dapple(A, N, q, P): n = noise3(P, 1.15, 3); return smooth(.48, .70, n) * smooth(1.2, 2.4, A[:, 1]) * .40, '#3f9a80', 0.
def warm(A, N, q, P):
    """Belly and legs stand in the light of the sail: warm olive gold below, soft edges."""
    n = noise3(P, 1.3, 3) - .5; lo = smooth(2.5, 1.2, A[:, 1] + .5 * n); un = smooth(.25, -.6, N[:, 1] + .3 * n) * smooth(3.0, 2.0, A[:, 1]); return np.maximum(lo * .62, un * .85), ramp(['#6f9a5a', '#a8b868', '#dccf88'], np.clip(.35 + .5 * un + .8 * n, 0, 1)), .02
ZT = np.array([-6.6, -5.9, -5., -4., -3., -2., -1., .2, 1.6, 2.75, 3.6]); YT = np.array([3.08, 2.8, 2.75, 3.1, 3.55, 4.1, 4.5, 4.24, 3.52, 2.7, 2.35]); LN_ = np.array([.3, .5, .9, 1.4, 2.2, 3.5, 4.2, 3.6, 3.2, 1.6, .8])
def veins(A, N, q, P):
    """Under every leaf of the sail one main vein runs down the flank and sends side veins out at an angle, like the veins of the leaf itself; bright at the back, almost gone at the feet."""
    core = np.zeros(len(P)); halo = np.zeros(len(P)); wob = .16 * (noise3(P, 1.2, 2) - .5)
    for i, (z, L_) in enumerate(LFS):
        yt, ln, sp = np.interp(z, ZT, YT), np.interp(z, ZT, LN_) * (.80 + .20 * np.sin(i * 2.4)), .30 + .05 * L_ ** .5; dn = np.maximum(yt - A[:, 1], 0); u = np.clip(dn / ln, 0, 1); dz = A[:, 2] - z + .16 * dn + .07 * np.sin(dn * 2.2 + i * 1.7) * dn ** .5 + wob * (.3 + dn); a = np.abs(dz); f = (1 - u) ** 1.25 * (u < 1); st = .26 + .04 * L_
        mv = smooth(1., .35, a / (.050 * f + .003)) * f; e = (dn - a * .95 + .10 * np.sign(dz) * st) / st; k = np.abs(e - np.round(e)) * st; sv = smooth(1., .3, k / (.034 * f ** .7 * np.clip(1.10 - a / sp, 0, 1) + .002)) * f ** .8 * smooth(sp, sp * .70, a) * (e > .4) * .9; core = np.maximum(core, np.maximum(mv, sv)); halo = np.maximum(halo, np.exp(-(a / .20) ** 2) * f * .30)
    return np.maximum(core * .92, halo), ramp(['#a8d85a', '#d8f46a', '#f0ffa0'], core), .75 * core + .22 * halo
def muzz(A, N, q, P):          # the beak is a nut: smooth, with long grain; its fibres run out between the scales, no hard line; the nostril is cut into it
    z = (A[:, 2] - hc[2]) / H; th = np.arctan2(A[:, 0], A[:, 1] - (hc[1] - .06 * H)); fb = noise3(np.c_[np.cos(th) * 7, np.sin(th) * 7, z * 1.5], 1.5, 3) - .5; f2 = noise3(np.c_[np.cos(th) * 22, np.sin(th) * 22, z * 2.5], 1.5, 2) - .5; ed = z - (.412 + .10 * fb + .055 * f2); k = smooth(-.022, .016, ed); sm = .55 * smooth(.045, .0, ed) * k; no = smooth(1.35, .75, np.linalg.norm((A - M(.112, -.006, .464)) / (V(.030, .017, .034) * H), axis=1)); sm = np.maximum(sm, no * 1.2); return np.maximum(k, no), nutc(P + V(0, 0, .11 * H) * smooth(-.14 * H, -.17 * H, A[:, 1] - hc[1])[:, None]) * (1 - .70 * sm)[:, None], .01
K.coat('#2a7a74', '#23665f', '#a8b070', 'scales', .16, marks=[warm, dark, dapple, light, veins, muzz], nose='#3a1c14', mouthc='#10262a', tone=.20, gap=.45, sizef=lambda p: .16 * np.where(np.linalg.norm(p - hc, axis=1) < .55 * H, .55, 1.) * np.where(p[:, 1] < 1.4, .7, 1.) * np.where(p[:, 2] > hc[2] + .43 * H, 9., 1.)); K.shade = (.45, .60, .72)
K.pose = dict(spine=[-.02, .03, 0], chest=[.0, .06, 0], neck=[.02, .16, 0], neck1=[-.06, .16, 0], head=[.02, .20, .06], jaw=[-.078, 0, 0], tail0=[.0, .06, 0], tail1=[-.04, .10, 0], tail2=[-.06, .12, 0], faR=[-.20, 0, 0], faL=[.16, 0, 0], baR=[.12, 0, 0], baL=[-.14, 0, 0], root=[0, -.62, 0])
from wonder import wonder
wonder(K, flow=[('win', .5), ('moss', .3)], trace='leaves', power='leaf5', reach=2.2, colors=['#0f3a3a', '#a8dc3a', '#fff6a8'])
from solid import solid; solid(K)
K.save(res=.046, tris=92000)
