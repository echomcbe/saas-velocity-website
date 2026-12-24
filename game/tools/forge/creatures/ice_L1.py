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
# the thick body once round in an open spiral that dips and lifts, the thin end inside it, out under the lifted front and round into a hook with its tuft
MC = V(0, 1.53, .04); PT = line([(.06, 2.66, -.12), (.03, 2.80, -.62), (-.12, 2.62, -1.12), (-.58, 2.14, -1.40), (-1.20, 1.60, -1.08), (-1.58, 1.14, -.20), (-1.46, .74, .74), (-.80, .46, 1.44), (.10, .52, 1.66), (.92, .68, 1.48), (1.62, .56, .92), (1.98, .33, .06), (1.82, .33, -.90), (1.02, .32, -1.66), (-.06, .30, -1.92), (-1.12, .26, -1.62), (-1.62, .22, -.78), (-1.44, .18, .12), (-.80, .15, .74), (.02, .13, .98), (.72, .12, 1.36), (1.14, .11, 1.94), (1.00, .11, 2.50), (.50, .13, 2.70), (.0, .20, 2.52)], 1800)      # the tip ends in the middle (x = 0): the chain starts there, as the game wants its snakes
sP = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PT, axis=0), axis=1))]; LEN = sP[-1]
N_L = 260; aL = np.linspace(0, LEN, N_L); L = np.stack([0 * aL, 0 * aL + PT[-1][1], PT[-1][2] + LEN - aL], 1); at_ = lambda q: np.array([np.interp(q, sP, PT[:, k]) for k in range(3)])
NR = pch([0, .05, .15, .28, .40, .52, .64, .76, .88, .96, 1], [.190, .192, .225, .290, .240, .330, .285, .185, .110, .062, .030])(np.linspace(0, 1, N_L)); nB = 27; NB = [f's{i}' for i in range(nB)]; J_ = np.round(N_L - 1 - (N_L - 10) * np.linspace(0, 1, nB) ** 1.22).astype(int); B('root', None, [0, 0, 0])      # s0 at the tip of the tail, the last one carries the head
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
GH = aimed(V(.36, -.44, .84), V(.06, 1, 0)); put('head', NB[-1], GH); PS['head'] = PS[NB[-1]] + G[NB[-1]] @ (h(0, 0, -.14) - L[J_[-1]]); toW = lambda q: PS['head'] + GH @ (np.asarray(q, float) - h(0, 0, -.14)); toR = lambda q: h(0, 0, -.14) + GH.T @ (np.asarray(q, float) - PS['head'])
print('coil', round(LEN, 2), 'head at', toW(hc).round(2), 'nose', toW(h(0, -.05, .5)).round(2), 'tail', PS[NB[0]].round(2))
for j in range(0, N_L - 2, 3): b.cap(nb(j + 1), L[j], L[min(N_L - 1, j + 3)], NR[j], NR[min(N_L - 1, j + 3)], .05)
e, cc = K._e, K._c; e('head', (0, .02, -.02), (.170, .150, .22), .06); cc('head', (0, .0, .10), (0, -.070, .43), .100, .052, .07); e('head', (0, -.058, .455), (.058, .040, .078), .05); e('jaw', (0, -.130, .22), (.075, .042, .22), .05); cc('head', (.045, .134, .12), (.158, .116, -.02), .032, .038, .06); e('head', (.105, -.045, .02), (.080, .080, .12), .05); b.cut('jaw', h(0, -.100, .34), np.array([.10, .0045, .24]) * H, .008, rot(4))
cc('head', (.062, .148, .200), (.176, .108, .040), .018, .028, .05); cc('head', (.110, -.020, .225), (.180, .000, .080), .026, .032, .035)
orb(K, (.124, .046, .148), (.70, .09, .71), .0740, ['#fff4c4', '#ffc070', '#ff7a58', '#a83050'], pupil=.30, top=.06, tilt=-15, opn=1.45, lit=1.9, sink=-.006, hol=.62)
tn('noz', ['#0a1238', '#101c52'], rough=.8); tn('bell', ['#6fb6f0', '#bfe6ff', '#ecfaff', '#ffffff'], rough=.35, glow=(.05, .12)); EY_ = V(.128, .044, .155); NO = V(.036, -.030, .492)
for k in range(33):      # scales of clear ice over the whole head, as fine as sand at the nose, long at the nape
    q = k / 32.; z = lerp(.522, -.20, q); c_ = h(0, lerp(-.058, .02, q), z); n_ = int(lerp(8, 20, min(1, q * 1.25)))
    for i in range(n_):
        a = lerp(.05, 2.5, (i + .5 * (k % 2)) / n_); p, n = K.rays(c_, V(np.sin(a), np.cos(a), 0), .6); p, n = p[0], n[0]; u_ = (p - hc) / H
        if np.linalg.norm((u_ - EY_) * V(1, 1.20, .95)) < .060 or np.linalg.norm(u_ - NO) < .026: continue
        K.hug(p, V(.10, .02, -1), n, lerp(.034, .100, q) * rg.uniform(.9, 1.15), lerp(.0085, .0240, min(1, q * 1.15)), 'scal' if (i + k) % 4 else 'ice', 'head', 'cov', .004, .008, .22, m=6 if q > .3 else 5, nx=5 if q > .3 else 3)
p, n = K.snug(h(*NO), 6); p, n = p[0], n[0]; d = unit(V(.35, .30, -1) - n * (V(.35, .30, -1) @ n)); w_ = np.cross(n, d); K.hug(p - d * .019, d, n, .044, .0125, 'noz', 'head', 'cov', .003, .0, .0, m=7, nx=5)      # one nostril, drawn out backwards like a comma, with a raised rim
K.rope(np.array([p + n * .001 + d * (.024 * np.cos(a) + .004) + w_ * .0135 * np.sin(a) * (1 - .25 * np.cos(a)) for a in np.linspace(.35, TAU - .75, 18)]), [.002, .0062, .0078, .0070, .0055, .0015], 'scal', 'head', seg=7, up=n, mirror=True)
for k in range(13):      # the lower jaw: small scales at the side, plates under the chin
    z = lerp(.385, .0, k / 12.); c_ = h(0, -.125, z)
    for i in range(5):
        a = lerp(1.35, 2.45, (i + .5 * (k % 2)) / 5.); p, n = K.rays(c_, V(np.sin(a), np.cos(a), 0), .5); K.hug(p[0], V(.05, 0, -1), n[0], .058, .0165, 'bell' if (i + k) % 3 else 'scal', 'jaw', 'cov', .004, .006, .22, m=5, nx=3)
    p, n = K.rays(c_, V(0, -1, 0), .5); K.hug(p[0], V(0, 0, -1), n[0], .060, .050, 'bell', 'jaw', 'cov', .006, .006, .06, mirror=False, m=5, nx=7)
# the same scales run on down the neck and over the back: larger and sparser with the girth, gone towards the belly
tn('scalv', ['#1b2f94', '#3f58cc', '#7f9cf0', '#d9e4ff'], rough=.35, glow=(0, .08)); LT = unit3(np.gradient(L, axis=0)); OUT = np.tile(Y_, (N_L, 1)); arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; s_, k = .02, 0; LC = lambda q: np.array([np.interp(q, arc, L[:, i]) for i in range(3)])      # rows sit exactly where they belong, not on the coarse points of the line
while s_ < arc[N_L - 4]:
    j = int(np.searchsorted(arc, s_)); r_ = NR[j]; thin = smooth(.17, .11, r_); l_ = max(.056, .62 * r_) * lerp(.80, 1.08, smooth(0, .9, s_)); da = lerp(.24, .33, smooth(0, 1.2, s_)); bn = nb(j)
    da = lerp(da, .50, thin)
    for i in range(int(lerp(2.35, PI, thin) / da)):
        a = (i + .5 * (k % 2)) * da + .03
        if rg.random() < (smooth(1.35, 2.7, a) * .75 + .03) * (1 - thin): continue
        p, n = K.rays(LC(s_), OUT[j] * np.cos(a) + X_ * np.sin(a), r_ * 1.8)
        if np.linalg.norm(p[0] - LC(s_)) > 1.45 * r_: continue
        K.hug(p[0], LT[j], n[0], l_ * rg.uniform(.88, 1.12) * lerp(1, .68, smooth(1.0, 2.2, a)), max(.014, r_ * da * lerp(.56, .54, thin)) * lerp(1, .70, smooth(1.0, 2.2, a) * (1 - thin)), ('scal', 'scalv', 'scal', 'ice', 'scalv')[int(rg.integers(5))], bn, 'cov', lerp(.004, .012, thin), .010, lerp(.25, .42, thin), m=5, nx=3)
    s_ += l_ * lerp(.66, .54, thin); k += 1
s_ = .0      # one row of broad plates along the belly, like a snake's
while s_ < arc[N_L - 11]:
    j = int(np.searchsorted(arc, s_)); r_ = NR[j]; o_ = LC(s_); p, n = K.rays(o_, -OUT[j], r_ * 1.8); s_ += .40 * r_ + .008
    if np.linalg.norm(p[0] - o_) > 1.35 * r_ or r_ < .14: continue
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
# the tuft at the end of the tail: soft feathers of ice in a loose fan, small ones over their roots
TE = L[N_L - 1]
for i in range(34):
    a = i * 2.39996; f_ = np.sqrt((i + .5) / 34.); o = V(np.cos(a), np.sin(a), 0); p = L[N_L - 1 - int(7 * f_)] + o * .012; l = lerp(.62, .28, f_) * rg.uniform(.88, 1.1); d = LT[-1]
    S.ribbon('w' if i % 3 else 'u', line([p, p + o * l * .16 * (.3 + f_) + d * l * .34, p + o * l * .30 * (.3 + f_) + d * l * .72, p + o * l * .26 * (.3 + f_) + d * l], 9), np.cross(d, o), [.012, .050, .058, .034, .003], NB[0], n=4, cup=.3, wave=.05, ph=i)
# the moon: old, pitted, silver, and one spot of ember rose where the breath lands
OB = 's22'; GM = G[OB]; MR = L[J_[22]] + GM.T @ (MC - PS[OB]); B('orb0', OB, MR)      # it hangs on the body where he rises from the ground: so it lies in the coil and comes along beside him when he crawls (on the root it stayed at the tail)
 MW = toW(h(0, -.10, .50)); BD = unit(MW - MC)
def moonp(t, x):
    a = x * PI; N = np.stack([np.sin(PI * t) * np.sin(a + PI), np.cos(PI * t), np.sin(PI * t) * np.cos(a + PI)], -1) @ GM.T; n_ = noise3((N * 3.2).reshape(-1, 3), 1., 4).reshape(t.shape) - .5; g = np.random.default_rng(4); c = R3(['#7a86b4', '#b9c4e0', '#eef3fd', '#ffffff'], .55 + 1.3 * n_)
    for _ in range(46): u = unit(g.normal(size=3)); r = .06 + .20 * g.random() ** 3; d = np.arccos(np.clip(N @ u, -1, 1)) / r; c = mix(c, c * .70, smooth(1., .75, d) * .8); c = mix(c, V(1, 1, 1), .6 * bump(d - 1.02, .10))
    w = np.arccos(np.clip(N @ SPOT, -1, 1)); w = w * (1 + .5 * n_); em = np.exp(-(w / .50) ** 2); co = np.exp(-(w / .22) ** 2); c = mix(c, hexc('#ffb79c'), .72 * em); c = mix(c, hexc('#ffe2bd'), .75 * co); return c, np.ones(t.shape), c * (.16 + .34 * em + .30 * co)[..., None]
SPOT = unit(BD + V(.10, -.35, .55)); S.tex('moon', 768, 1536, moonp, blend=False, rough=.8); S.shell('moon', MR, .66, 'orb0', n=33, m=64);
def mistp(t, x):      # breath: a soft cloud in one puff, dense in the middle, melting away well inside its edge
    v = t * 2 - 1; d = np.hypot(v, x); n1 = nz(t, x, 2.2, 1.6, 7, 3) - .5; al = smooth(.92, .10, d + .75 * n1) * smooth(.95, .50, d) * .36; c = R3(['#ffffff', '#eef3ff', '#dfe6ff'], np.clip(d + n1, 0, 1)); return c, al, c * (al * .22)[..., None]
S.tex('breath', 256, 256, mistp); MO = h(0, -.10, .50); B('veil0', 'head', MO); PE = MC + SPOT * .74
for i in range(6):      # puffs that grow from the mouth to the moon
    u = i / 5.; p = lerp(MW, PE, u) + V(*rg.normal(0, .03, 3)); fa = GH.T @ unit((V(.55, .10, .85), V(.95, .15, .20), V(-.35, .20, .90))[i % 3]); S.card('breath', toR(p), lerp(.13, .36, u), 'veil0', face=fa)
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
wonder(K, trace='frost', power='orb0', reach=.60)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.joint = .16; K.save(res=.0100, tris=18000)
