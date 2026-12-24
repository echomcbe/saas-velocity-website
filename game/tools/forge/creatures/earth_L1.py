"""EARTH L1. CAIRNATHOR, the Mountain's Promise. Everyone who passed left one stone and one wish. When the road fell, the pile stood up to catch it, and since then it carries the wishes instead of the mountain.
ONE IDEA: a giant that is only a promise: hundreds of stones that do not touch, held together by a golden heart one can look into.
Impossible body: no skin, no joint, no legs; from the waist down it is a slow fall of stones that never lands. What cannot be: the light. Every stone is lit on the side that looks towards the heart, for that is where its wish is.
Power: the heart, a turning ring of twelve stones round a small sun (Dawn Marks, Orbit of Stones); the crooked arm that once held the road gathers them into a fist.
Outline: a leaning triangle, broad shoulders, a tree on one of them, one long arm bent under a load that is no longer there. Ring: the twelve stones of the heart. Motif: the stone with a small light in it.
40 dove violet and warm grey / 20 moss / 25 amber and gold light / 15 rose and turquoise stones. SIZE: small deep eyes, pebbles beside boulders, a full-grown tree no bigger than its thumb. Differs from all others: the only one made of separate pieces, the only light from inside."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffc04a'; H = .98
K = Rock('earth_L1'); K.shade = (.52, .48, .66); b = K.b; B = b.bone
eyes_with(iris=(.0, .0, .98), pupil=(.20, .42), edge=.08, glint=.15)
# ================================================================ bones: a torso that leans, two arms, a fall of stones below
K.S, K.L, K.H = 2.2, .4, H; K.hc = V(0, 2.70, .56); hc = K.hc; h = K.h; N_ = [V(0, 2.34, .20), V(0, 2.44, .32)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.10]); B('spine', 'hips', [0, 1.36, -.08]); B('chest', 'spine', [0, 1.80, .0]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.10, -.20)); B('jaw', 'head', h(0, -.16, .04))
T = K.tail = [V(0, 1.00, -.12), V(0, .78, -.20), V(0, .58, -.32), V(0, .40, -.48), V(0, .26, -.68), V(0, .16, -.92)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
AR = [V(.72, 2.12, .02), V(1.10, 1.52, .02), V(1.16, .92, .28), V(1.16, .62, .40)]; K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1]); K.pair('fc', 'fb', AR[2])
# the head alone is one stone: a wide old boulder with a heavy brow; its jaw is another
K._e('head', (0, .02, -.02), (.27, .22, .25), .04); K._c('head', (.03, .105, .20), (.20, .090, .10), .060, .060, .05); K._e('head', (.10, -.07, .06), (.11, .10, .13), .08); K._e('jaw', (0, -.20, .10), (.175, .075, .15), .03); K.nz = .3; K.nos = []; K.mouth(-.145, .02, .30, .010, .24, 0., bow=.03)
K.freeze(); ED = unit(V(.46, -.02, .88)); p, n = K.hit(h(.115, .022, .02), ED, .6); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .004)), V(.080, .050, .036) * H, .020 * H, R_); b.ell('head', h(*(EO - ED * .052)), V(.074, .050, .040) * H, .010 * H)
EYES['promise'] = [(-1.04, -.22), (-.60, .24), (.0, .42), (.60, .36), (1.06, .06), (.76, -.36), (.28, -.54), (-.26, -.56), (-.76, -.42)]
K.look('promise', at=tuple(EO - ED * .020), look=tuple(ED), size=.078, white='#c8660e', top='#b84c08', low='#ffb428', tilt=-3, lid=.012, glow=1.7, lash='#2a1c34', pupil='#5a2408')
K.freeze()
# ================================================================ stones: every one left by somebody else
HC = V(0, 1.80, .16)      # the heart
KINDS = [['#2c2738', '#5a5164', '#8c8088', '#c8bcb0'], ['#382e4a', '#6c5a84', '#a08ab0', '#d8c8d8'], ['#36322e', '#6a645c', '#9c9484', '#d8ccb4'], ['#4a2a38', '#8e5660', '#c08c84', '#ecc8b4'], ['#1c3c44', '#3f7274', '#7aa8a0', '#c4dccc']]
MOSS_ = ['#1c3f2a', '#40732f', '#92b048']
def wish(cols, seed, moss):
    base = stone(cols, 4., 1.5, .44, .22, rim=cols[3], moss=(MOSS_, moss) if moss else None, seed=seed, rough=.97, strata=((.2, 1, .3), .050, [cols[1], cols[2], cols[1], cols[3]], .30, 1.4))
    def fn(P, N, x):      # lit where it faces the heart, and in a hairline crack where the wish sits
        c, hm, r, e = base(P, N, x); pit = smooth(.60, .72, noise3(P, 30., 3)); c = c * (1 - .38 * pit)[:, None]; hm = hm * 1.6 - .005 * pit; r = np.full(len(P), .97); d = HC - P; l = np.linalg.norm(d, axis=1); k = smooth(.05, .85, (N * d).sum(1) / (l + 1e-6)) * smooth(1.25, .20, l); cr, _, _ = cracks(P + seed, .26, 5 + seed, .5, .018); i = np.floor(x / 2 + 1e-4); cr = cr * (h01(i, 8) > .72) * smooth(.40, .56, noise3(P + seed, 7., 2)) * (1 - smooth(.25, .5, N[:, 1]) * (moss > 0)); g = X('#ffb23c'); c = mix(c, X('#e89a4a'), np.clip(k * .30 + cr * .9, 0, 1)); return c, hm - .004 * cr, r, e + g * (k ** 1.5 * .42 + cr * 1.3)[:, None]
    return fn
W = [wish(c, i, m) for i, (c, m) in enumerate([(k, m) for k in KINDS for m in (0, .75)])]
rg = np.random.default_rng(5); ALL = []; cnt = 0
MP = {}
def carpet(bn_):      # the faces of the stone just laid that look up
    (v, f, _), *_ = K.parts[-1]; v = np.asarray(v); a_ = v[f]; n_ = np.cross(a_[:, 1] - a_[:, 0], a_[:, 2] - a_[:, 0]); ar = np.linalg.norm(n_, axis=1) / 2 + 1e-12; n_ = n_ / ar[:, None] / 2; ok = n_[:, 1] > .45
    if not ok.any(): return
    g = np.random.default_rng(len(v) + int(1e4 * abs(v[0, 0]))); a_, n_, ar = a_[ok], n_[ok], ar[ok]; k = min(170, int(ar.sum() / .00034)); i = g.choice(len(ar), k, p=ar / ar.sum()); u, w = g.uniform(size=(2, k)); fl = u + w > 1; u, w = np.where(fl, 1 - u, u), np.where(fl, 1 - w, w); q = a_[i, 0] + (a_[i, 1] - a_[i, 0]) * u[:, None] + (a_[i, 2] - a_[i, 0]) * w[:, None]; ok = noise3(q, 6., 2) > .40; MP.setdefault(bn_, []).append((q[ok], n_[i][ok]))
def heap(a, c, ra, rc, bone, gap, sz=(.5, .5), hollow=.0, avoid=None, seed=0, sq=(1, 1), top=False, mirror=False):
    """Stones that fill the space round the line a-c without touching. gap(t): distance between middles; sz: how much of it is stone."""
    global cnt
    g = np.random.default_rng(seed); a, c = V(*a), V(*c); d = c - a; L = np.linalg.norm(d); R = align(d, (0, 0, 1)); n = 5000; t = g.uniform(-.04, 1.04, n); q = np.sqrt(g.uniform(hollow, 1, n)); an = g.uniform(0, 6.283, n); r_ = lerp(ra, rc, t) * q; P = a + d * t[:, None] + (R[:, 0] * (np.cos(an) * r_ * sq[0])[:, None] + R[:, 2] * (np.sin(an) * r_ * sq[1])[:, None]); G = np.array([gap(z) for z in t]) * np.where(g.uniform(size=n) < .30, .58, 1.); o = np.argsort(-G + g.uniform(0, .02, n))
    for i in o:
        p, s_ = P[i], G[i]
        if avoid is not None and avoid(p, s_ * .5): continue
        if any(np.linalg.norm(p - z) < (s_ + w) * .5 for z, w in ALL): continue
        ALL.append((p, s_)); mossy = p[1] > 1.9 and g.uniform() < .75; k = g.choice(5, p=[.34, .26, .28, .08, .04]); K.chunk(p, s_ * g.uniform(*sz) if sz[0] != sz[1] else s_ * sz[0], W[k * 2 + mossy], bone(p) if callable(bone) else bone, 1000 + cnt, (1.08, g.uniform(.72, .95), 1.), int(g.integers(9, 13)), rot(g.uniform(-25, 25), g.uniform(0, 360), g.uniform(-25, 25)), mirror); cnt += 1
        if mossy: carpet(bone(p) if callable(bone) else bone)
heart = lambda p, r: np.linalg.norm((p - HC - V(0, 0, .10)) / V(1, 1, 1.4)) < .42 + r * .8 or (p[2] > HC[2] - .12 and np.linalg.norm((p - HC)[:2]) < .47 + r + .3 * max(0., p[2] - HC[2]))
SZ = (.50, .56)
heap((-.74, 2.10, -.02), (.74, 2.10, -.02), .30, .30, 'chest', lambda t: .34, SZ, 0, heart, 1, (1, 1.05)); heap((0, 2.20, -.06), (0, 1.42, -.06), .56, .42, 'chest', lambda t: .27, SZ, .15, heart, 2, (1.15, .85)); heap((0, 1.42, -.06), (0, .98, -.12), .40, .28, 'spine', lambda t: .27 - .02 * t, SZ, 0, heart, 3)
heap((0, 2.22, .08), (0, 2.46, .30), .19, .17, 'neck', lambda t: .17, SZ, 0, None, 4)
for i in range(5): heap(T[i], T[i + 1], .27 - .045 * i, .23 - .045 * i, f'tail{i}', lambda t, i=i: .245 - .034 * i - .034 * t, (.50, .53), 0, None, 10 + i)
for s_, c in ((1, 'R'), (-1, 'L')):      # two arms: the camera side hangs, the other one is the crooked arm; both a little different
    m = V(s_, 1, 1); heap(AR[0] * m + V(s_ * .06, .02, 0), AR[1] * m, .25, .19, 'fa' + c, lambda t: .34 - .08 * t, SZ, 0, None, 20 + s_); heap(AR[1] * m, AR[2] * m, .20, .15, 'fb' + c, lambda t: .25 - .07 * t, SZ, 0, None, 30 + s_)
    q = AR[2] * m + V(0, -.10, .06); K.chunk(q, .185, W[0 if s_ > 0 else 2], 'fc' + c, 50 + s_, (1.1, .85, 1.0), 13); ALL.append((q, .36))      # palm
    for i in range(4):      # fingers, three stones each
        x = (i - 1.5) * .118; p0 = q + V(s_ * 0 + x, -.15, .10 + .03 * (1 - abs(i - 1.5)))
        for j in range(3): K.chunk(p0 + V(x * .12 * j, -.140 * j, .035 * j + .030 * j * j), .078 - .012 * j, W[2 if s_ > 0 else 0], 'fc' + c, 60 + i * 5 + j, (.85, 1.05, .9), 10)
    for j in range(2): K.chunk(q + V(-s_ * (.20 + .03 * j), -.05 - .11 * j, .10 + .05 * j), .070 - .012 * j, W[2], 'fc' + c, 90 + j, (.9, 1., .9), 10)
print('stones', cnt)
# pebbles that drift between, on their own bones
for i, q in enumerate(((.52, 2.62, .30), (-.40, 2.86, -.10), (.98, 2.52, .10))): B(f'orb{i}', 'chest', V(*q)); K.chunk(q, .060 - .008 * i, W[[1, 6, 3][i]], f'orb{i}', 200 + i, n=10)
# ================================================================ the heart: a small sun, twelve stones turning round it
def sunp(P, N, x): w = noise3(P, 12., 3); cr, _, _ = cracks(P, .07, 3, .5, .10); c = ramp(['#c8481a', '#ff9a2a', '#ffd878'], np.clip(w * 1.5 - .25, 0, 1)); c = mix(c, X('#fff6d0'), cr); return c, .004 * w - .006 * cr, np.full(len(P), .5), c * (.75 + 1.4 * cr)[:, None]
v, f = ek.blob(np.random.default_rng(3), 3); K.b.bone('heart', 'chest', HC); K.put(unit3(v) * (.150 + .02 * noise3(v, 2., 2)[:, None]) + HC + V(0, 0, .16), f, .5, sunp, 'heart', hard=False)
def halo(P, N, x): c = ramp(['#ff9a30', '#ffd67a'], x); return c, 0 * x, .02 + .34 * x ** 2, c * (.5 * x)[:, None]
def truewish(P, N, x): c, hm, r_, e = W[0](P, N, x); cr, _, _ = cracks(P + 3, .045, 8, .5, .08); g = .5 + .5 * N[:, 1]; c = mix(ramp(['#b8621a', '#ffb53a', '#ffe9a0'], np.clip(.35 + .5 * g + .6 * (noise3(P, 20., 2) - .5), 0, 1)), X('#fff8dc'), cr); return c, hm - .003 * cr, r_, c * (.55 + 1.2 * cr)[:, None]
B('ring0', 'chest', HC + V(0, 0, .16))
for i in range(12): a = i / 12 * 6.283; rr = .335 + .010 * np.sin(i * 5); K.chunk(HC + V(np.cos(a) * rr, np.sin(a) * rr, .16 + .015 * np.sin(i * 3)), .064 + .016 * np.sin(i * 2.6), truewish, 'ring0', 300 + i, n=10)
# ================================================================ the tree on its shoulder
K.pal('bark', ['#3a2434', '#7a5048', '#b88a68'], rough=.9); TB = max((q for q in ALL if q[0][0] > .45 and q[0][1] > 2.1), key=lambda q: q[0][1]); tp = TB[0] + V(0, TB[1] * .40, 0); K.hard2([tp - V(0, .06, 0), tp + V(.02, .12, .01), tp + V(-.02, .25, -.01), tp + V(.03, .40, .0)], [.040, .030, .024, .012], 'bark', 'chest', False, n=16, seg=8)
for i, (x, y, z) in enumerate(((.12, .30, .05), (-.13, .34, -.02), (.05, .33, -.13))): K.hard2([tp + V(0, .20, 0), tp + V(x * .5, y * .85, z * .5), tp + V(x, y, z)], [.018, .013, .006], 'bark', 'chest', False, n=10, seg=6)
def crown(P, N, x): g = noise3(P, 34., 3) - .5; return ramp(['#122e26', '#2c5630', '#5f7e34', '#a8a04a'], np.clip(.24 + .40 * N[:, 1] + 1.6 * g + .8 * (noise3(P, 90., 2) - .5), 0, 1)), .016 * g, np.full(len(P), .9), np.tile(X('#ffd060') * .05, (len(P), 1))
g_ = np.random.default_rng(77); LV = []
for i in range(19):      # a crown combed by the wind, many small heads of leaves
    a = i * 2.4; q_ = np.sqrt((i + .5) / 19); e = V(np.cos(a) * .23 * q_ + .03, .33 + .13 * np.sqrt(1 - q_ * q_ * .9) + g_.uniform(-.02, .02), np.sin(a) * .20 * q_ - .05); r_ = g_.uniform(.052, .082); v, f = ek.blob(np.random.default_rng(40 + i), 2); v = v / np.linalg.norm(v, axis=1).mean(); v = v * (1 + .30 * (noise3(v * 2.2 + i, 1.6, 2) - .5))[:, None]; v = v * r_ * V(1.2, .72, 1.2) + tp + e; K.put(v, f, .5, crown, 'chest', hard=False); q = v[g_.choice(len(v), 34, replace=False)]; q = q[q[:, 1] > tp[1] + e[1] - .02]; LV.append((q, unit3(q - tp - e)))
def leaves(P, N, x): x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); g = noise3(P, 12., 2) - .5; return ramp(['#1c4028', '#4a7634', '#93a044', '#e0cc6c'], np.clip(.15 + .6 * x + .8 * g, 0, 1)), 0 * x, np.full(len(P), .95), np.tile(X('#ffd060') * .03, (len(P), 1))
K.grass(np.vstack([a for a, _ in LV]), np.vstack([a for _, a in LV]), 'chest', .045, leaves, seed=6, n=3)
for i in range(5): a = i * 1.3; e = V(np.cos(a), 0, np.sin(a)); K.hard2([tp + V(0, .01, 0), tp + e * .07 + V(0, -.01, 0), tp + e * .12 + V(0, -.10, 0), tp + e * .15 + V(0, -.24, .01)], [.020, .015, .010, .002], 'bark', 'chest', False, n=12, seg=6)
# ================================================================ head: cut faces over the boulder, moss like a cap
for j, (q, sz_, sc, m_, bn_, mir) in enumerate((((0, .215, -.06), .250, (1.15, .60, 1.05), 1, 'head', False), ((0, .0, -.19), .245, (1.12, 1.1, .8), 0, 'head', False), ((0, .172, .110), .205, (1.36, .34, .92), 2, 'head', False), ((.225, -.055, .040), .120, (.75, 1.20, 1.25), 2, 'head', True), ((0, -.140, .115), .200, (1.0, .66, 1.0), 2, 'head', False), ((0, -.300, .070), .165, (1.15, .48, 1.0), 0, 'jaw', False))): (K.chunk(h(*q), sz_ * H, W[m_], bn_, 400 + j, sc, 13, rot((-6, 0, 8, 0, -14, -8)[j], (20, 0, 0, 12, 0, 0)[j], (4, 0, -3, 8, 3, -4)[j]), mir), carpet('head') if j == 0 else None)
for bn_, q_ in MP.items(): P_, N_g = np.vstack([a for a, _ in q_]), np.vstack([a for _, a in q_]); K.grass(P_, N_g, bn_, .036, meadow, seed=len(P_), n=3); print('moss', bn_, len(P_))
maskp = stone(['#120e18', '#2a2430', '#4a4048', '#7a6a68'], 6., 1.6, .40, .45, rim='#8a7470', rough=.97, seed=9)
for j, (q, sz_, sc, mir) in enumerate((((0, .045, .200), .078, (.80, 1.15, .75), False), ((.150, -.082, .165), .082, (1.10, .62, .80), True), ((.235, .045, .110), .070, (.62, 1.15, .95), True), ((.068, -.060, .215), .058, (.9, .8, .7), True))): K.chunk(h(*q), sz_ * H, maskp, 'head', 440 + j, sc, 12, rot((8, -14, 0, 10)[j], (0, 30, 60, 10)[j], (0, -8, 6, 14)[j]), mir)      # the dark face is broken rock too
eo = V(*EO)
K.coat('#8a7e92', '#6a5e78', '#4a4258', tex='smooth', size=.05, relief=1., tone=.2, gap=.4, mouthc='#3a2434', mouthglow=.0, rough=.9, marks=[lambda A, N, q, P: (np.ones(len(A)), ramp(['#120e18', '#2a2430', '#4a4048', '#7a6a68'], np.clip(.40 + .3 * N[:, 1] + 1.1 * (noise3(A, 14., 3) - .5) + 1.3 * (noise3(A, 60., 2) - .5), 0, 1)), 0), K.m_head('#241a30', eo, (.092, .064, .09), .3)])
# ================================================================ pose: it bends down to look at you; the crooked arm is still held as if the road lay in it
D = np.radians
K.pose = {'spine': [D(6), D(6), D(-3)], 'chest': [D(8), D(6), D(-4)], 'neck': [D(10), D(6), 0], 'head': [D(6), D(8), D(-5)], 'faR': [D(-10), 0, D(6)], 'fbR': [D(-16), 0, D(-8)], 'fcR': [D(-6), 0, 0], 'faL': [D(-26), D(10), D(-8)], 'fbL': [D(-66), D(34), 0], 'fcL': [D(-30), 0, D(10)], 'tail1': [D(-6), D(-8), 0], 'tail2': [D(-6), D(-10), 0], 'tail3': [D(-8), D(-10), 0]}
K.lift = .30
from wonder import wonder
wonder(K, trace='light', power='heart', reach=.7)
from solid import solid; solid(K)
K.save(res=.0060, tris=14000, head_tex=2.8)
