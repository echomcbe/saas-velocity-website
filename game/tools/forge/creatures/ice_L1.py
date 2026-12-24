"""ICE L1. FIMBULORN, the Winter Asleep.
ONE IDEA: a glacier that learned to coil. It has lain in loose coils round a small fallen moon for nine thousand years, and where its breath falls on the moon one spot has begun to glow.
Power: the moon in the middle of the ring, Swung Moon and The Moon Wakes.
ANIMAL: wingless dragon, long as a river, antlers like frozen lightning, mane of standing snow.
MOTIF: the coil. FLOW: from the tail before the moon once and a half round it, up behind it, over it and into the breath.
COLOUR: deep glacier blue with violet, moon silver, and one ember rose.
DIFFERS: a heavy body that lies in loose coils at many heights, like a snake round its egg; the largest; its magic is a moon it keeps."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_L1'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(21); K.shade = (.50, .52, .95)
K.lean = 5
tn('ice', ['#2a48c0', '#5f9cec', '#bfe9ff', '#ffffff'], glow=(.02, .35), rough=.25); tn('bolt', ['#5a4ad0', '#9fb4ff', '#eaf6ff', '#ffffff'], glow=(.10, .75), rough=.25); tn('scal', ['#153a9c', '#2f74d4', '#7cc4f0', '#dff6ff'], rough=.35, glow=(0, .08)); tn('snow', ['#8fa0f0', '#dfeaff', '#ffffff'], barbs=.3); tn('sil', ['#7f8ab8', '#c9d3ea', '#f4f8ff'], rough=.4); tn('lid', ['#2f74d4', '#6fbcee', '#bfeafb']); tn('lock', ['#7f8cf0', '#cbd8ff', '#ffffff', '#ffffff'], barbs=.45); tn('claw', ['#dff2ff', '#7f9ae0'])
# The body is built straight (the solid of the forge is the same left and right) and laid into its coil by the bones. PT is the coil in the world, from the neck to the tail: head over the moon from behind, neck down behind it,
# the thick body once round at falling heights, the tail once more before it all, over the front coil
MC = V(0, 1.53, .04); PT = line([(.06, 2.66, -.12), (.03, 2.80, -.62), (-.12, 2.62, -1.12), (-.58, 2.14, -1.36), (-1.16, 1.60, -1.00), (-1.46, 1.16, -.12), (-1.22, .82, .86), (-.42, .58, 1.40), (.62, .42, 1.30), (1.36, .33, .56), (1.38, .31, -.50), (.80, .31, -1.26), (.0, .31, -1.50), (-.90, .30, -1.40), (-1.72, .26, -.74), (-2.00, .20, .30), (-1.60, .24, 1.34), (-.62, .60, 2.00), (.34, .80, 2.06), (.86, 1.02, 1.82), (.62, 1.30, 1.62), (.0, 1.36, 1.72)], 1600)      # the tip ends in the middle (x = 0): the chain starts there, as the game wants its snakes
sP = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PT, axis=0), axis=1))]; LEN = sP[-1]
N_L = 260; aL = np.linspace(0, LEN, N_L); L = np.stack([0 * aL, 0 * aL + PT[-1][1], PT[-1][2] + LEN - aL], 1); at_ = lambda q: np.array([np.interp(q, sP, PT[:, k]) for k in range(3)])
NR = pch([0, .05, .16, .36, .58, .78, .92, 1], [.190, .195, .235, .285, .255, .160, .070, .008])(np.linspace(0, 1, N_L)); nB = 25; NB = [f's{i}' for i in range(nB)]; J_ = np.round(np.linspace(N_L - 1, 9, nB)).astype(int); B('root', None, [0, 0, 0])      # s0 at the tip of the tail, the last one carries the head
for i in range(nB): B(NB[i], NB[i - 1] if i else 'root', L[J_[i]])
def nb(j): return NB[int(np.clip(np.searchsorted(-J_, -j, 'right') - 1, 0, nB - 1))]      # each bone carries the piece between its own joint and the next one towards the head
H = 1.42; T0 = V(0, 0, 1.); hc = L[0] + T0 * .24 + V(0, .05, 0); K.H, K.hc, K.S, K.L = H, hc, 2., 1.; h = K.h; K.nb = L[8]; K.nk = [L[8], hc]; K.tail = [L[N_L - 10], L[N_L - 1]]
B('head', NB[-1], h(0, 0, -.14)); B('jaw', 'head', h(0, -.08, .02))
# ---- the coil as turns of the bones: each piece is aimed along the curve, its back is up and outwards
def aimed(F, D): F = unit(F); X = unit(np.cross(D, F)); return np.stack([X, np.cross(F, X), F], 1)
def back(p, F): o = unit(V(p[0], 0, p[2])) if np.hypot(p[0], p[2]) > .3 else V(0, 0, 0); return unit(o * .75 + Y_)
G, PS, q_ = {'root': np.eye(3)}, {NB[0]: L[N_L - 1] * 1.}, LEN; K.pose = {}
def put(n, p, g): G[n] = g; K.pose[n] = euler(g @ G[p].T)      # turns are given in the axes of the world, on top of what the parents have done
for i in range(nB):
    if i: PS[NB[i]] = PS[NB[i - 1]] + G[NB[i - 1]] @ (L[J_[i]] - L[J_[i - 1]])
    step = aL[J_[i]] - (aL[J_[i + 1]] if i < nB - 1 else aL[0]); u = q_; p0 = PS[NB[i]]
    while u > 0 and np.linalg.norm(at_(u) - p0) < step: u -= .004
    F = at_(u) - p0; put(NB[i], NB[i - 1] if i else 'root', aimed(F, back(at_((u + q_) / 2), F))); q_ = u
GH = aimed(V(.16, -.50, .86), V(.10, 1, 0)); put('head', NB[-1], GH); PS['head'] = PS[NB[-1]] + G[NB[-1]] @ (h(0, 0, -.14) - L[J_[-1]]); toW = lambda q: PS['head'] + GH @ (np.asarray(q, float) - h(0, 0, -.14)); toR = lambda q: h(0, 0, -.14) + GH.T @ (np.asarray(q, float) - PS['head'])
print('coil', round(LEN, 2), 'head at', toW(hc).round(2), 'nose', toW(h(0, -.05, .5)).round(2), 'tail', PS[NB[0]].round(2))
for j in range(0, N_L - 2, 3): b.cap(nb(j + 1), L[j], L[min(N_L - 1, j + 3)], NR[j], NR[min(N_L - 1, j + 3)], .05)
e, cc = K._e, K._c; e('head', (0, .02, -.02), (.170, .150, .22), .06); cc('head', (0, .0, .10), (0, -.070, .43), .125, .056, .07); e('head', (0, -.058, .455), (.058, .040, .078), .05); e('jaw', (0, -.130, .22), (.075, .042, .22), .05); cc('head', (.045, .122, .14), (.160, .118, -.02), .036, .040, .05); e('head', (.105, -.045, .02), (.080, .080, .12), .05); b.cut('jaw', h(0, -.100, .34), np.array([.10, .0045, .24]) * H, .008, rot(4))
cc('head', (.050, .120, .235), (.182, .134, .050), .026, .038, .035); cc('head', (.110, -.020, .225), (.180, .000, .080), .026, .032, .035)
orb(K, (.124, .046, .148), (.70, .09, .71), .0740, ['#fff4c4', '#ffc070', '#ff7a58', '#a83050'], pupil=.30, top=.10, opn=1.35, lit=1.9, sink=-.006, deep=1.)
tn('noz', ['#0a1238', '#101c52'], rough=.8); tn('bell', ['#6fb6f0', '#bfe6ff', '#ecfaff', '#ffffff'], rough=.35, glow=(.05, .12)); EY_ = V(.128, .044, .155); NO = V(.036, -.030, .492)
for k in range(33):      # scales of clear ice over the whole head, as fine as sand at the nose, long at the nape
    q = k / 32.; z = lerp(.522, -.20, q); c_ = h(0, lerp(-.058, .02, q), z); n_ = int(lerp(8, 20, min(1, q * 1.25)))
    for i in range(n_):
        a = lerp(.05, 2.5, (i + .5 * (k % 2)) / n_); p, n = K.rays(c_, V(np.sin(a), np.cos(a), 0), .6); p, n = p[0], n[0]; u_ = (p - hc) / H
        if np.linalg.norm((u_ - EY_) * V(1, 1.20, .90)) < .070 or np.linalg.norm(u_ - NO) < .026: continue
        K.hug(p, V(.10, .02, -1), n, lerp(.034, .100, q) * rg.uniform(.9, 1.15), lerp(.0085, .0240, min(1, q * 1.15)), 'scal' if (i + k) % 4 else 'ice', 'head', 'cov', .004, .008, .22, m=6 if q > .3 else 5, nx=5 if q > .3 else 3)
p, n = K.snug(h(*NO), 6); p, n = p[0], n[0]; d = unit(V(.35, .30, -1) - n * (V(.35, .30, -1) @ n)); w_ = np.cross(n, d); K.hug(p - d * .019, d, n, .044, .0125, 'noz', 'head', 'cov', .003, .0, .0, m=7, nx=5)      # one nostril, drawn out backwards like a comma, with a raised rim
K.rope(np.array([p + n * .001 + d * (.024 * np.cos(a) + .004) + w_ * .0135 * np.sin(a) * (1 - .25 * np.cos(a)) for a in np.linspace(.35, TAU - .75, 18)]), [.002, .0062, .0078, .0070, .0055, .0015], 'scal', 'head', seg=7, up=n, mirror=True)
for k in range(13):      # the lower jaw: small scales at the side, plates under the chin
    z = lerp(.385, .0, k / 12.); c_ = h(0, -.125, z)
    for i in range(5):
        a = lerp(1.35, 2.45, (i + .5 * (k % 2)) / 5.); p, n = K.rays(c_, V(np.sin(a), np.cos(a), 0), .5); K.hug(p[0], V(.05, 0, -1), n[0], .058, .0165, 'bell' if (i + k) % 3 else 'scal', 'jaw', 'cov', .004, .006, .22, m=5, nx=3)
    p, n = K.rays(c_, V(0, -1, 0), .5); K.hug(p[0], V(0, 0, -1), n[0], .060, .050, 'bell', 'jaw', 'cov', .006, .006, .06, mirror=False, m=5, nx=7)
# the same scales run on down the neck and over the back: larger and sparser with the girth, gone towards the belly
tn('scalv', ['#1b2f94', '#3f58cc', '#7f9cf0', '#d9e4ff'], rough=.35, glow=(0, .08)); LT = unit3(np.gradient(L, axis=0)); OUT = np.tile(Y_, (N_L, 1)); arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; s_, k = .02, 0
while s_ < arc[N_L - 14]:
    j = int(np.searchsorted(arc, s_)); r_ = NR[j]; l_ = max(.050, .62 * r_) * lerp(.80, 1.08, smooth(0, .9, s_)); da = lerp(.24, .33, smooth(0, 1.2, s_)); bn = nb(j)
    for i in range(int(2.35 / da)):
        a = (i + .5 * (k % 2)) * da + .03
        if rg.random() < smooth(1.35, 2.7, a) * .75 + .03: continue
        p, n = K.rays(L[j], OUT[j] * np.cos(a) + X_ * np.sin(a), r_ * 1.8)
        if np.linalg.norm(p[0] - L[j]) > 1.45 * r_: continue
        K.hug(p[0], LT[j], n[0], l_ * rg.uniform(.88, 1.12) * lerp(1, .68, smooth(1.0, 2.2, a)), r_ * da * .56 * lerp(1, .70, smooth(1.0, 2.2, a)), ('scal', 'scalv', 'scal', 'ice', 'scalv')[int(rg.integers(5))], bn, 'cov', .004, .010, .25, m=5, nx=3)
    s_ += l_ * .66; k += 1
s_ = .0      # one row of broad plates along the belly, like a snake's
while s_ < arc[N_L - 11]:
    j = int(np.searchsorted(arc, s_)); r_ = NR[j]; p, n = K.rays(L[j], -OUT[j], r_ * 1.8); s_ += .40 * r_ + .008
    if np.linalg.norm(p[0] - L[j]) > 1.35 * r_ or r_ < .04: continue
    K.hug(p[0], LT[j], n[0], .70 * r_ + .02, .98 * r_ * lerp(.70, 1, smooth(.08, .20, r_)), 'bell', nb(j), 'cov', .006, .012, .05, mirror=False, m=5, nx=9)
K.lay()
# antlers: two forks of frozen lightning
def bolt(p, d, L_, r, dep, sd):
    g = np.random.default_rng(sd); P = [np.asarray(p, float)]; d = unit(d)
    for k in range(5): P.append(P[-1] + unit(d + V(*g.normal(0, .26, 3)) * (1 if k % 2 else -1)) * L_ / 5)
    C = catmull(np.array(P), 16); K.rope(C, [r, r * .84, r * .62, r * .36, .001], 'bolt', 'head', seg=6, mirror=True)
    if dep:
        for k in (1, 2, 3): o = unit(d * .7 + V(*g.normal(0, .75, 3)) + V(.30, .15, 0)); bolt(P[k], o, L_ * (.62 - .10 * k), r * .62, dep - 1, sd * 3 + k)
bolt(h(.085, .125, -.02), V(.45, 1.0, -.30), 1.25, .056, 2, 5); bolt(h(.110, .085, -.06), V(.80, .45, -.60), .75, .040, 1, 9)
# mane of standing snow and a crest of ice down the outer side of the ring
S.tex('w', 1024, 384, comb(['#ffffff', '#eef4ff', '#c9d6ff', '#9fb0fa', '#7f7cf0'], 3.1, .60, .10), blend=False); S.tex('u', 1024, 384, comb(['#cfe0ff', '#8fa8f8', '#5a66e6', '#4a3fc8'], 8.2, .58, .07), blend=False)
for i in range(14, 64):
    j = int(2 + 44 * (i / 64.)); a = rg.uniform(-1.5, 1.5); o = OUT[j] * np.cos(a) + X_ * np.sin(a); p = L[j] + o * NR[j] * .62; q = i / 64.; C = line([p, p + o * .20 + LT[j] * .14, p + o * .30 + LT[j] * .42, p + o * .26 + LT[j] * .75], 12); S.ribbon('w' if i % 3 else 'u', C, np.cross(LT[j], o), np.array([.004, .045, .105, .10, .07]) * lerp(.10, 1, min(1, (i - 14) / 30.)), nb(j), n=4, cup=.25, wave=.08, ph=i)
for i in range(400):      # near the head the mane is single locks that run out to points
    j = int(1 + 30 * rg.random() ** 1.2); a = rg.uniform(-1.35, 1.35); o = OUT[j] * np.cos(a) + X_ * np.sin(a); p = L[j] + o * NR[j] * .80; l = rg.uniform(.34, .66); K.rope(line([p, p + o * .10 + LT[j] * l * .25, p + o * .15 + LT[j] * l * .65, p + o * .09 + LT[j] * l], 9), np.array([.0085, .0088, .0060, .0032, .0004]) * rg.uniform(.6, 1.1), 'lock', nb(j), seg=4, up=o, flat=.5, mirror=False)
for j in range(46, N_L - 12, 6): r = NR[j]; bn = nb(j); K.crystal(L[j] + OUT[j] * r * .8, unit(OUT[j] * .8 + LT[j]), .09 + .62 * r * (1.25 if j % 4 else .85), .02 + .20 * r, 'ice', bn, mirror=False, twist=j); K.crystal(L[j + 2] + (OUT[j + 2] * .8 + X_ * .6) * r * .8, unit(OUT[j + 2] * .8 + X_ * .7 + LT[j]), .06 + .38 * r, .015 + .12 * r, 'ice', bn, twist=j)
# the moon: old, pitted, silver, and one spot of ember rose where the breath lands
B('orb0', 'root', MC); MW = toW(h(0, -.10, .50)); BD = unit(MW - MC)
def moonp(t, x):
    a = x * PI; N = np.stack([np.sin(PI * t) * np.sin(a + PI), np.cos(PI * t), np.sin(PI * t) * np.cos(a + PI)], -1); n_ = noise3((N * 3.2).reshape(-1, 3), 1., 4).reshape(t.shape) - .5; g = np.random.default_rng(4); c = R3(['#7a86b4', '#b9c4e0', '#eef3fd', '#ffffff'], .55 + 1.3 * n_)
    for _ in range(46): u = unit(g.normal(size=3)); r = .06 + .20 * g.random() ** 3; d = np.arccos(np.clip(N @ u, -1, 1)) / r; c = mix(c, c * .70, smooth(1., .75, d) * .8); c = mix(c, V(1, 1, 1), .6 * bump(d - 1.02, .10))
    w = np.arccos(np.clip(N @ SPOT, -1, 1)); em = np.exp(-(w / .36) ** 2); c = mix(c, hexc('#ff8f86'), .9 * em); return c, np.ones(t.shape), c * (.16 + .75 * em)[..., None]
SPOT = unit(BD + V(.10, -.35, .55)); S.tex('moon', 768, 1536, moonp, blend=False, rough=.8); S.shell('moon', MC, .66, 'orb0', n=33, m=64); S.tex('rose', 256, 256, halo('#ffb0a0', '#ff6f86', .55, .40)); S.card('rose', MC + SPOT * .70, .48, 'orb0', face=SPOT)
def mistp(t, x):      # breath: broad soft wisps, nothing finer than a pixel of the game; warm where it lands
    ax = np.abs(x); th = nz(t, x, 2., 5., 7, 2); al = smooth(1., .15, ax + .5 * (nz(t, x, 2.5, 1.5, 12, 2) - .5)) * smooth(0, .10, t) * smooth(1., .60, t) * (.22 + .55 * smooth(.35, .68, th)); c = R3(['#ffffff', '#e4eeff', '#d9dcff', '#ffd3cf'], t); return c, al, c * (al * .25)[..., None]
S.tex('breath', 512, 256, mistp); MO = h(0, -.10, .50)
B('veil0', 'head', MO)
for i in range(4): p1 = MC + unit(SPOT + V(*rg.normal(0, .25, 3))) * .70; S.ribbon('breath', line([MO, toR(lerp(MW, p1, .5) + V(.10, .02, .10) * (i - 1.5) + V(0, 0, .10)), toR(p1)], 12), X_ if i % 2 else Y_, [.02, .09, .16], 'veil0', n=4, cup=.2)
LK = cKDTree(L)
HM = lambda P: smooth(hc[2] - .05, hc[2] - .35, P[:, 2])      # the marks of the back end at the head
def glac(A, N, q, P): j = LK.query(P)[1]; o = ((P - L[j]) * OUT[j]).sum(1) / NR[j]; return smooth(-.1, -.75, o) * .85 * HM(P), '#c4e8ff', .05
def lights(A, N, q, P): j = LK.query(P)[1]; n_ = np.abs(noise3(np.c_[P * 1.6, j / 40.][:, :3], 1., 4) - .5) * 2; return smooth(.16, .0, n_) * .85, '#8ff0ff', .55
def viol(A, N, q, P): return smooth(.50, .72, noise3(P, 1.5, 3)) * .6, '#5a48cc', .0
def crack(A, N, q, P): v = cracks(P, .20, 5, .5, .035)[0]; return v * .9, '#bff6ff', .55
def crack2(A, N, q, P): v = cracks(P, .075, 9, .4, .06)[0]; return v * .35, '#2a62c8', .0
def layer(A, N, q, P): j = LK.query(P)[1]; o = ((P - L[j]) * OUT[j]).sum(1) / NR[j]; w = np.sin(o * 13 + 5 * noise3(P, 2.2, 3)); return smooth(.35, .9, w) * smooth(-.7, -.2, o) * .60 * HM(P), '#0d2f96', .0
def frostc(A, N, q, P): j = LK.query(P)[1]; o = ((P - L[j]) * OUT[j]).sum(1) / NR[j]; return smooth(.45, .85, o + .5 * (noise3(P, 7., 3) - .5)) * .8 * HM(P), '#eef7ff', .03
K.coat('#174098', '#2f78d4', '#a9d4f6', 'rock', .055, .9, tone=.20, gap=.25, rough=.32, nose='#dfeeff', mouthc='#1c2a6a', marks=[viol, glac, crack, frostc, K.m_head('#cfe4fa', (0, -.05, .42), (.12, .10, .16), .5)])
K.lift = .15; K.extra = dict(lid='#4f7cc8')
from wonder import wonder
wonder(K, trace='frost', power=tuple(MC), reach=.60)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.joint = .16; K.save(res=.0100, tris=18000)
