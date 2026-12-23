"""EARTH L1. CAIRNATHOR, the Mountain's Promise. Everyone who passed left one stone and one wish. When the road fell, the pile stood up to catch it, and since then it carries the wishes instead of the mountain.
ONE IDEA: a giant that is only a promise: hundreds of stones that do not touch, held together by a golden heart one can look into.
Impossible body: no skin, no joint, no legs; from the waist down it is a slow fall of stones that never lands. What cannot be: the light. Every stone is lit on the side that looks towards the heart, for that is where its wish is.
Power: the heart, a turning ring of twelve stones round a small sun (Dawn Marks, Orbit of Stones); the crooked arm that once held the road gathers them into a fist.
Outline: a leaning triangle, broad shoulders, a tree on one of them, one long arm bent under a load that is no longer there. Ring: the twelve stones of the heart. Motif: the stone with a small light in it.
40 dove violet and warm grey / 20 moss / 25 amber and gold light / 15 rose and turquoise stones. SIZE: small deep eyes, pebbles beside boulders, a full-grown tree no bigger than its thumb. Differs from all others: the only one made of separate pieces, the only light from inside."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffc04a'; H = .72
K = Rock('earth_L1'); K.shade = (.52, .48, .66); b = K.b; B = b.bone
eyes_with(iris=(.0, -.02, .72), pupil=(.30, .60), edge=.08)
# ================================================================ bones: a torso that leans, two arms, a fall of stones below
K.S, K.L, K.H = 2.2, .4, H; K.hc = V(0, 2.62, .52); hc = K.hc; h = K.h; N_ = [V(0, 2.34, .20), V(0, 2.44, .32)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.10]); B('spine', 'hips', [0, 1.36, -.08]); B('chest', 'spine', [0, 1.80, .0]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.10, -.20)); B('jaw', 'head', h(0, -.16, .04))
T = K.tail = [V(0, 1.00, -.12), V(0, .78, -.20), V(0, .58, -.32), V(0, .40, -.48), V(0, .26, -.68), V(0, .16, -.92)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
AR = [V(.72, 2.12, .02), V(1.10, 1.52, .02), V(1.16, .92, .28), V(1.16, .62, .40)]; K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1]); K.pair('fc', 'fb', AR[2])
# the head alone is one stone: a wide old boulder with a heavy brow; its jaw is another
K._e('head', (0, .02, -.02), (.27, .22, .25), .04); K._c('head', (.03, .105, .20), (.20, .090, .10), .060, .060, .05); K._e('head', (.13, -.09, .12), (.10, .09, .12), .05); K._e('head', (0, -.055, .22), (.095, .080, .085), .05); K._e('jaw', (0, -.20, .10), (.175, .075, .15), .03); K.nz = .3; K.nos = []; K.mouth(-.145, .02, .30, .010, .24, 0., bow=.03)
K.freeze(); ED = unit(V(.46, -.02, .88)); p, n = K.hit(h(.115, .022, .02), ED, .6); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .004)), V(.080, .050, .036) * H, .020 * H, R_); b.ell('head', h(*(EO - ED * .052)), V(.074, .050, .040) * H, .010 * H)
EYES['promise'] = [(-1.04, -.22), (-.60, .16), (.0, .30), (.60, .26), (1.06, .04), (.76, -.36), (.28, -.54), (-.26, -.56), (-.76, -.42)]
K.look('promise', at=tuple(EO - ED * .020), look=tuple(ED), size=.066, top='#c86a10', low='#fff0a0', tilt=2, lid=.012, glow=1.2, lash='#2a1c34', pupil='#5a2408')
K.freeze()
# ================================================================ stones: every one left by somebody else
HC = V(0, 1.80, .16)      # the heart
KINDS = [['#4a4258', '#8a7e92', '#c0b2b8', '#efe4da'], ['#5a4a6e', '#a08ab4', '#d4c0d8', '#f6ecf2'], ['#54504a', '#96908a', '#c8c0b0', '#f2ead8'], ['#7a4456', '#c88a90', '#f0c0b4', '#ffe8dc'], ['#2f5a62', '#68a09e', '#a8d0c4', '#e4f4e8']]
MOSS_ = ['#2a5a34', '#5f9a3e', '#b4d85a']
def wish(cols, seed, moss):
    base = stone(cols, 5., .55, .52, .6, rim='#fff0dc', moss=(MOSS_, moss) if moss else None, seed=seed)
    def fn(P, N, x):      # lit where it faces the heart, and in a hairline crack where the wish sits
        c, hm, r, e = base(P, N, x); d = HC - P; l = np.linalg.norm(d, axis=1); k = smooth(.05, .85, (N * d).sum(1) / (l + 1e-6)) * smooth(2.3, .3, l); cr, _, _ = cracks(P + seed, .16, 5 + seed, .5, .035); i = np.floor(x / 2 + 1e-4); cr = cr * (h01(i, 8) > .55); g = X('#ffb23c'); c = mix(c, X('#ffd68a'), np.clip(k * .8 + cr * .9, 0, 1)); return c, hm - .004 * cr, r, e + g * (k * .75 + cr * 1.2)[:, None]
    return fn
W = [wish(c, i, m) for i, (c, m) in enumerate([(k, m) for k in KINDS for m in (0, .75)])]
rg = np.random.default_rng(5); ALL = []; cnt = 0
def heap(a, c, ra, rc, bone, gap, sz=(.5, .5), hollow=.0, avoid=None, seed=0, sq=(1, 1), top=False, mirror=False):
    """Stones that fill the space round the line a-c without touching. gap(t): distance between middles; sz: how much of it is stone."""
    global cnt
    g = np.random.default_rng(seed); a, c = V(*a), V(*c); d = c - a; L = np.linalg.norm(d); R = align(d, (0, 0, 1)); n = 5000; t = g.uniform(-.04, 1.04, n); q = np.sqrt(g.uniform(hollow, 1, n)); an = g.uniform(0, 6.283, n); r_ = lerp(ra, rc, t) * q; P = a + d * t[:, None] + (R[:, 0] * (np.cos(an) * r_ * sq[0])[:, None] + R[:, 2] * (np.sin(an) * r_ * sq[1])[:, None]); G = np.array([gap(z) for z in t]) * np.where(g.uniform(size=n) < .30, .58, 1.); o = np.argsort(-G + g.uniform(0, .02, n))
    for i in o:
        p, s_ = P[i], G[i]
        if avoid is not None and avoid(p, s_ * .5): continue
        if any(np.linalg.norm(p - z) < (s_ + w) * .5 for z, w in ALL): continue
        ALL.append((p, s_)); mossy = p[1] > 1.9 and g.uniform() < .6; k = g.choice(5, p=[.32, .26, .22, .12, .08]); K.chunk(p, s_ * g.uniform(*sz) if sz[0] != sz[1] else s_ * sz[0], W[k * 2 + mossy], bone(p) if callable(bone) else bone, 1000 + cnt, (1.08, g.uniform(.72, .95), 1.), int(g.integers(9, 13)), rot(g.uniform(-25, 25), g.uniform(0, 360), g.uniform(-25, 25)), mirror); cnt += 1
heart = lambda p, r: np.linalg.norm((p - HC - V(0, 0, .10)) / V(1, 1, 1.5)) < .40 + r * .8 or (p[2] > HC[2] and np.linalg.norm((p - HC)[:2]) < .36 + r)
SZ = (.50, .56)
heap((-.74, 2.10, -.02), (.74, 2.10, -.02), .30, .30, 'chest', lambda t: .34, SZ, 0, heart, 1, (1, 1.05)); heap((0, 2.20, -.06), (0, 1.42, -.06), .56, .42, 'chest', lambda t: .27, SZ, .15, heart, 2, (1.15, .85)); heap((0, 1.42, -.06), (0, .98, -.12), .40, .28, 'spine', lambda t: .22, SZ, 0, heart, 3)
heap((0, 2.22, .08), (0, 2.46, .30), .19, .17, 'neck', lambda t: .17, SZ, 0, None, 4)
for i in range(5): heap(T[i], T[i + 1], .27 - .045 * i, .23 - .045 * i, f'tail{i}', lambda t, i=i: .19 - .026 * i, (.44, .52), 0, None, 10 + i)
for s_, c in ((1, 'R'), (-1, 'L')):      # two arms: the camera side hangs, the other one is the crooked arm; both a little different
    m = V(s_, 1, 1); heap(AR[0] * m + V(s_ * .06, .02, 0), AR[1] * m, .25, .19, 'fa' + c, lambda t: .26 - .03 * t, SZ, 0, None, 20 + s_); heap(AR[1] * m, AR[2] * m, .19, .23, 'fb' + c, lambda t: .22, SZ, 0, None, 30 + s_)
    q = AR[2] * m + V(0, -.10, .06); K.chunk(q, .175, W[0 if s_ > 0 else 2], 'fc' + c, 50 + s_, (1.1, .85, 1.0), 13); ALL.append((q, .36))      # palm
    for i in range(4):      # fingers, three stones each
        x = (i - 1.5) * .105; p0 = q + V(s_ * 0 + x, -.15, .10 + .03 * (1 - abs(i - 1.5)))
        for j in range(3): K.chunk(p0 + V(x * .12 * j, -.125 * j, .035 * j + .030 * j * j), .068 - .010 * j, W[(i + j * 2) % 6 // 2 * 2], 'fc' + c, 60 + i * 5 + j, (.85, 1.05, .9), 10)
    for j in range(2): K.chunk(q + V(-s_ * (.20 + .03 * j), -.05 - .11 * j, .10 + .05 * j), .070 - .012 * j, W[2], 'fc' + c, 90 + j, (.9, 1., .9), 10)
print('stones', cnt)
# pebbles that drift between, on their own bones
for i, q in enumerate(((.52, 2.62, .30), (-.40, 2.86, -.10), (.98, 2.52, .10))): B(f'orb{i}', 'chest', V(*q)); K.chunk(q, .060 - .008 * i, W[[1, 6, 3][i]], f'orb{i}', 200 + i, n=10)
# ================================================================ the heart: a small sun, twelve stones turning round it
def sunp(P, N, x): w = noise3(P, 12., 3); c = ramp(['#ff9a2a', '#ffd060', '#fff6cc'], np.clip(w * 1.4 - .1, 0, 1)); return c, .004 * w, np.full(len(P), .5), c * 1.7
v, f = ek.blob(np.random.default_rng(3), 3); K.b.bone('heart', 'chest', HC); K.put(unit3(v) * .135 + HC + V(0, 0, .06), f, .5, sunp, 'heart', hard=False)
def halo(P, N, x): c = ramp(['#ff9a30', '#ffd67a'], x); return c, 0 * x, .02 + .34 * x ** 2, c * (.5 * x)[:, None]
B('ring0', 'chest', HC + V(0, 0, .06))
for i in range(12): a = i / 12 * 6.283; rr = .255 + .015 * np.sin(i * 5); K.chunk(HC + V(np.cos(a) * rr, np.sin(a) * rr, .06 + .02 * np.sin(i * 3)), .046 + .012 * np.sin(i * 2.6), W[[0, 2, 6, 4, 8, 2][i % 6]], 'ring0', 300 + i, n=10)
# ================================================================ the tree on its shoulder
K.pal('bark', ['#3a2434', '#7a5048', '#b88a68'], rough=.9); TB = max((q for q in ALL if q[0][0] > .45 and q[0][1] > 2.1), key=lambda q: q[0][1]); tp = TB[0] + V(0, TB[1] * .40, 0); K.hard2([tp - V(0, .06, 0), tp + V(.02, .12, .01), tp + V(-.02, .25, -.01), tp + V(.03, .40, .0)], [.040, .030, .024, .012], 'bark', 'chest', False, n=16, seg=8)
for i, (x, y, z) in enumerate(((.12, .30, .05), (-.13, .34, -.02), (.05, .33, -.13))): K.hard2([tp + V(0, .20, 0), tp + V(x * .5, y * .85, z * .5), tp + V(x, y, z)], [.018, .013, .006], 'bark', 'chest', False, n=10, seg=6)
def crown(P, N, x): g = noise3(P, 34., 3) - .5; return ramp(['#2a5a3a', '#6a9a3a', '#c8d850', '#ffe890'], np.clip(.42 + .45 * N[:, 1] + 1.1 * g, 0, 1)), .010 * g, np.full(len(P), .9), np.tile(X('#ffd060') * .05, (len(P), 1))
for i, (x, y, z, r_) in enumerate(((.03, .47, 0, .150), (.16, .37, .06, .115), (-.16, .41, -.02, .120), (.06, .40, -.16, .11), (-.02, .38, .14, .10))): v, f = ek.blob(np.random.default_rng(40 + i), 3); K.put(v * r_ * V(1.1, .85, 1.1) / np.linalg.norm(v, axis=1).mean() + tp + V(x, y, z), f, .5, crown, 'chest', hard=False)
for i in range(5): a = i * 1.3; e = V(np.cos(a), 0, np.sin(a)); K.hard2([tp + V(0, .01, 0), tp + e * .07 + V(0, -.01, 0), tp + e * .12 + V(0, -.10, 0), tp + e * .15 + V(0, -.24, .01)], [.020, .015, .010, .002], 'bark', 'chest', False, n=12, seg=6)
# ================================================================ head: cut faces over the boulder, moss like a cap
P, N, r = K.seeds(tuple(hc + V(0, -.25, -.25) * 1), tuple(hc + V(.25, .22, .25)), .105, lambda P, N: (np.linalg.norm((P - h(*EO)) / V(1.25, 1, 1), axis=1) > .105 * H * 1.15) & ~((np.abs(P[:, 1] - (hc[1] - .145 * H)) < .03 * H) & (P[:, 2] > hc[2])) & (P[:, 1] > hc[1] - .13 * H), seed=3); hd1, hd2 = W[0], W[1]; pk = lambda p: hd2 if p[1] > hc[1] + .06 else hd1; pk.pick = 1; K.mosaic(P, N, r, pk, 'head', thick=.030, gap=.008, bevel=.18, tilt=.12, sink=.02, seed=3)
eo = V(*EO)
K.coat('#8a7e92', '#6a5e78', '#4a4258', tex='rock', size=.05, relief=1., tone=.2, gap=.4, mouthc='#3a2434', mouthglow=.0, rough=.9, marks=[lambda A, N, q, P: (np.ones(len(A)), ramp(KINDS[0], np.clip(.42 + .3 * N[:, 1] + .9 * (noise3(A, 9., 3) - .5), 0, 1)), 0), K.m_head('#241a30', eo, (.092, .064, .09), .3)])
# ================================================================ pose: it bends down to look at you; the crooked arm is still held as if the road lay in it
D = np.radians
K.pose = {'spine': [D(6), D(6), D(-3)], 'chest': [D(8), D(6), D(-4)], 'neck': [D(10), D(6), 0], 'head': [D(6), D(8), D(-5)], 'faR': [D(-10), 0, D(6)], 'fbR': [D(-16), 0, D(-8)], 'fcR': [D(-6), 0, 0], 'faL': [D(-38), D(12), D(-16)], 'fbL': [D(-78), D(24), 0], 'fcL': [D(-64), 0, D(10)], 'tail1': [D(-6), D(-8), 0], 'tail2': [D(-6), D(-10), 0], 'tail3': [D(-8), D(-10), 0]}
K.lift = .30
from wonder import wonder
wonder(K, trace='light', power='heart', reach=.7)
K.save(res=.0095, tris=14000)
