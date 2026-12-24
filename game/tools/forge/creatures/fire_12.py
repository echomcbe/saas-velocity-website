"""FIRE 12. RODACOMET, the Desert Courier.
ONE IDEA: a letter that got legs. It is made of the paper it was sent to carry, and it runs so fast that the paper burns.
Impossible body: every feather is a page with a flowing line of gold on it, its edge glowing and charred; the tail is one long stroke of a pen, thick and thin, drawn into the air in fire.
Animal family: roadrunner: long legs, straight bill, swept crest, flat out in a sprint.
FACE: sharp, bright, keen; looks for a door.
HIS RING: the great swing of the tail, that comes round over the back. MOTIF: the pen stroke. Big: tail. Medium: crest and wing pages. Small: gold lines.
COLOUR: cream, tangerine, crimson.
DIFFERS from the class: the only sprinter, body flat like an arrow, paper and ink, one open line behind instead of a mass of flame.
Power: the burning stroke of the tail, Dust Wheel / Before the Ink Dries."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff8a3c'
K = Beast('fire_12'); b = K.b; B = b.bone; K.alive = .08; K.shade = (.56, .46, .58)
H = K.H = .46; K.S, K.L = .7, .3; HC = K.hc = V(0, 1.020, .600); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .690, -.12]); B('spine', 'hips', [0, .72, .0]); B('chest', 'spine', [0, .755, .13]); B('neck', 'chest', [0, .82, .28]); B('neck2', 'neck', [0, .91, .42]); B('head', 'neck2', HC + V(0, -.03, -.07)); B('jaw', 'head', HC + V(0, -.03, .02))
b.ell('spine', [0, .720, .0], [.130, .142, .240], .07, rot(-12)); b.ell('chest', [0, .755, .140], [.128, .142, .165], .07, rot(-18)); b.cap('hips', [0, .700, -.12], [0, .690, -.30], .114, .034, .08); b.ell('hips', [.062, .700, -.060], [.100, .118, .150], .06)
NL = catmull([V(0, .77, .18), V(0, .83, .31), V(0, .91, .43), V(0, .985, .53), HC], 30); NR = np.interp(np.linspace(0, 1, 30), [0, .3, .6, 1], [.118, .086, .068, .068]); K.nline = NL; K.bline = catmull([V(0, .80, .24), V(0, .73, .0), V(0, .69, -.26)], 40); K.nk = [NL[0], HC]; K.nb = NL[0]; K.tail = [V(0, .69, -.3), V(0, .69, -.4)]
for i in range(29): b.cap('chest' if i < 8 else 'neck' if i < 18 else 'neck2', NL[i], NL[i + 1], NR[i], NR[i + 1], .05)
# ================= head: narrow and quick, long straight bill with a hooked tip
e('head', (0, .015, -.02), (.150, .150, .200), .06); e('head', (0, .060, .080), (.105, .090, .130), .05); e('head', (.080, -.04, .04), (.070, .080, .110), .05); c('head', (.040, .088, .185), (.134, .076, .105), .018, .025, .028); c('head', (.134, .076, .105), (.132, .066, -.030), .025, .008, .04)      # a ridge of bone roofs the eye
K.pal('beak', ['#e88a4a', '#a8502c', '#5a2a2a', '#2c1820'], rough=.55); K.beak([(.070, .145), (.062, .270), (.035, .420), (.000, .545), (-.045, .590)], r=(.150, .145, .195), width=.056, low=[(-.022, .130), (-.024, .300), (-.031, .440), (-.034, .520)], lowr=.80)
EYES['keen'] = [(np.cos(a), np.sin(a) * (.36 if np.sin(a) > 0 else .76)) for a in np.radians(np.arange(180, -180, -30))]; K.look('keen', at=(.112, .036, .118), look=(.80, .02, .60), size=.054, top='#5a1410', low='#ffb23c', pupil='#12060c', lash='#2a1018', slit=.40, tall=.50, iris=(.0, .02, .74), tilt=8, lid=0, glow=1.); K.dec[-1]['paint']['edge'] = .04
# ================= long legs in armour of cracked earth, in full stride
K.limb('b', 'hips', [(.094, .688, -.040), (.134, .520, .110), (.130, .285, -.085), (.138, .045, -.010)], [.078, .056, .026, .022], 'talon', 1.0, 3, (1.35, 1.1), k=.04)
K.freeze(); F = FireA(K); F.eyes(glow=.70, calm=0., fibre=1.5, glint=.45, shadow=.45, edge=.04)
# ================= paper: cream, a pen line in gold, a charred and glowing edge
def page(p, t, x, P, N, dark=0.):
    fib = noise3(P * V(3, 3, 3), 30., 2) - .5; c = ramp(['#ffd9a0', '#fff1d4', '#ffe9c0', '#ffb25a', '#f2602a'], np.clip(t * .96 + .10 * x * t, 0, 1)) * (1 + .10 * fib)[:, None]; ln = np.abs(x - .34 - .22 * np.sin(t * 15)); w = .045 + .035 * np.sin(t * 15 + 1.2); li = smooth(w + .03, w, ln) * smooth(.08, .16, t) * smooth(.84, .74, t); c = mix(c, X_('#c8801c'), li * .95); rib = smooth(.05, .02, x) * smooth(.95, .6, t); c = mix(c, X_('#d8622c'), rib * .7)
    d = np.maximum(x * lerp(.86, 1.02, t), .72 + .30 * (t - .0) * smooth(.3, 1, t)) + .10 * (noise3(P, 40., 2) - .5) * smooth(.1, .4, t); d = np.where(t > .55, np.maximum(d, t * 1.0), d); ch = smooth(.90, .95, d); gl = smooth(.80, .89, d) * (1 - ch); c = mix(c, X_('#ff8a24'), gl); c = mix(c, X_('#4a1420'), ch * .85); return c, .001 * fib + .001 * rib, np.full(len(t), .85), X_('#ff7a1c') * (gl * .85)[:, None] + X_('#ffb84a') * (li * .35)[:, None] + X_('#c22a14') * (ch * .30)[:, None]
F.fn('page', page); 
def small(p, t, x, P, N):      # small body pages: cream at the root, saffron, a rim that is just catching fire
    fib = noise3(P, 40., 2) - .5; d = np.maximum(x * lerp(.80, 1.02, t), t) + .10 * fib; c = ramp(['#7a2416', '#d8521e', '#ff9a30', '#ffc860'], np.clip(t * 1.05 + .1 * fib, 0, 1)); rib = smooth(.08, .02, x) * smooth(.9, .4, t); c = mix(c, X_('#c8641c'), rib * .6); gl = smooth(.74, .88, d) * smooth(1.0, .93, d); ch = smooth(.93, .99, d); c = mix(mix(c, X_('#ff8a24'), gl), X_('#6a1a1c'), ch * .8); return c, .001 * rib, np.full(len(t), .85), X_('#ff7a1c') * (gl * .80)[:, None]
F.fn('cov', small); F.fn('covd', lambda p, t, x, P, N: (lambda r: (mix(r[0] * .45, X_('#3a1420'), .55), r[1], r[2], r[3] * .7))(small(p, t, x, P, N))); F.fn('pageb', lambda p, t, x, P, N: (lambda r: (mix(r[0], X_('#e2401c'), .75 * smooth(.9, .05, t) + .35 * smooth(.3, .9, t)), *r[1:]))(page(p, t, x, P, N)))
# wings: swept back and a little open, like a cloak in the wind
K.wing((.085, .800, .150), (.300, .980, -.030), (.470, 1.130, .070), (.640, 1.250, -.080), pals=('page', 'pageb', 'cov'), prim=9, sec=8, Lp=.78, Ls=.46, w=.092, back=(.12, .10, -1), out=(.45, .55, -.85), arm=.040, face=(-.64, .77, .0), cov=3)      # the feathers lie in the plane of the arm, or the folded wing falls into strips
# crest: five long pages laid back by the wind
B('crest', 'head', h(0, .13, -.06))
for k, (x9, y9, L_, up) in enumerate(((0, .16, .44, .62), (.16, .16, .38, .50), (.34, .15, .42, .36), (.55, .13, .32, .26), (.80, .10, .34, .12))): p, n = K.hit(h(0, .05, -.05), V(x9, 1, -.15), .3); K.leaf(p - n * .014, V(x9 * .35, up, -1), V(.75 if x9 == 0 else .9, .5, .1), L_ * 1.1, .024, 'covd' if k % 2 else 'cov', 'crest', 'leaf', bend=.16, side=.10, fold=.22, mirror=x9 > 0, m=12)
F.fn('hdk', strand(['#1c0a12', '#4a1620', '#8a3024'], lines=3)); F.fn('hlt', strand(['#8a2c14', '#e0702a', '#ffb458'], lines=3)); EYE = h(.118, .034, .114)
def hk(P, N): q = K.hp(P); return (q[:, 1] > -.24) & (np.linalg.norm((P - EYE) / (V(.066, .040, .064) * H), axis=1) > 1) & ~((q[:, 0] < .058) & (q[:, 2] > .150))
def ff(P): return np.clip((.20 - K.hp(P)[:, 2]) / .36, 0, 1)
pelt(K, h(0, -.24, -.30), h(.24, .24, .22), hk, lambda P, N: unit3(P - h(0, .02, .32)) + V(0, -.03, -.4), lambda P, N: lerp(.0110, .0420, ff(P)), lambda P, N: lerp(.0050, .0125, ff(P)), lambda P, N: np.where((K.hp(P)[:, 1] < -.080) & (K.hp(P)[:, 2] > .02), 'jaw', 'head'), lambda P, N: np.where(K.hp(P)[:, 1] < -.055 - .10 * K.hp(P)[:, 2], 'hlt', 'hdk'), lift=.03, width=.30, sag=.02, m=2, sway=.08, n0=200000, name='head')
RG = np.random.default_rng(12)
# body pages: three ordered rows over the back, small ones down the neck
n9 = len(K.parts)
for r, (t0, L_, w) in enumerate(((.04, .15, .040), (.20, .19, .046), (.36, .22, .050), (.52, .24, .052), (.68, .25, .052), (.84, .24, .046))):
    for a in np.radians((0, 34, 68, 102, 136) if r % 2 == 0 else (17, 51, 85, 119)): p, T, n = K.aim(K.bline, t0, a); (r < 2 or a < 1.8) and K.leaf(p - n * .008, T + n * .16, n, L_, w, 'cov' if r < 2 else 'page', 'chest' if r < 2 else 'spine' if r < 4 else 'hips', 'feather', bend=.10, fold=.14, mirror=a > .01, m=8)
for r, t0 in enumerate(np.linspace(.08, .36, 4)):
    for a in np.radians((0, 40, 80, 120) if r % 2 == 0 else (20, 60, 100, 140)): p, T, n = K.aim(NL, t0, a, .3); K.leaf(p - n * .006, -T + n * .14, n, .105 - .035 * t0, .028 - .008 * t0, 'cov' if t0 < .55 else 'covd', 'chest' if t0 < .27 else 'neck' if t0 < .6 else 'neck2', 'feather', bend=.08, fold=.14, mirror=a > .01, m=6)
soften(K, n9)
n9 = len(K.parts)
for i, z in enumerate(np.linspace(.22, 1., 4)):      # trousers of pages on the thighs
    for a in np.radians((20, 65, 110, 155, 200, 245) if i % 2 else (42, 87, 132, 177, 222)): o = lerp(V(.080, .690, -.040), V(.120, .540, .095), z); p, n = K.hit(o, V(np.cos(a), .1, np.sin(a)), .3); np.linalg.norm(p - o) < .125 and K.leaf(p - n * .006, V(0, -1, .15) + n * .22, n, .135, .032, 'cov', 'baR', 'feather', bend=.08, fold=.14, m=6)
soften(K, n9)
# a close coat under the big pages, so that breast, belly and thighs are feathered too: it runs backwards over the body and down the leg to the first plate
def bc(P, N): return (P[:, 1] > .435) & (K.hp(P)[:, 1] < -.12) & (P[:, 2] > -.40)
def bd(P, N): z = smooth(.64, .54, P[:, 1])[:, None]; return lerp(V(0, -.25, -1.) + 0 * P, V(0, -1., -.10) + 0 * P, z) + N * .03
F.fn('hla', strand(['#a83a14', '#ee7c28', '#ffb850'], hot='#ffd890', lines=3)); F.fn('hlb', strand(['#c8641e', '#f8a844', '#ffe0a0'], hot='#fff0c8', lines=3))
pelt(K, (0, .43, -.42), (.30, 1.02, .62), bc, bd, lambda P, N: np.interp(P[:, 1], [.44, .56, .72, .95], [.034, .060, .078, .050]), lambda P, N: np.interp(P[:, 1], [.44, .56, .72, .95], [.0110, .0170, .0215, .0145]), lambda P, N: nearbone(K, P), lambda P, N: np.where(N[:, 1] + .5 * (noise3(P, 14., 2) - .5) < -.30, 'hlb', 'hla'), lift=.035, width=.36, sag=.02, m=3, sway=.10, n0=200000, name='coat')
# ================= the tail: one stroke of the pen, drawn from the hip into the air
TP = catmull([V(0, .690, -.24), V(.02, .690, -.48), V(.08, .660, -.80), V(.20, .720, -1.14), V(.30, .960, -1.40), V(.28, 1.300, -1.42), V(.14, 1.560, -1.18), V(.0, 1.640, -.84), V(-.10, 1.560, -.52)], 72); TT = unit3(np.gradient(TP, axis=0)); TW = np.interp(np.linspace(0, 1, 72), [0, .07, .20, .36, .50, .62, .78, .92, 1], [.020, .034, .085, .120, .070, .060, .110, .050, .003]); p_ = 'hips'; TN = 9
for i in range(TN): p_ = B(f'tail{i}', p_, TP[int(i / TN * 71)])
side = unit3(np.cross(TT, unit3(np.cross(TT, np.tile(V(1, .15, .1), (72, 1)))))) ; bi_ = unit3(np.cross(side, TT)); an = np.interp(np.linspace(0, 1, 72), [0, .3, .5, .7, 1], [.2, .75, 1.35, .9, .5])[:, None]; WD = side * np.cos(an) + bi_ * np.sin(an); NN = np.cross(WD, TT); GX = np.linspace(-1, 1, 9)
SP = TP[:, None] + WD[:, None] * (GX[None] * TW[:, None])[..., None] + NN[:, None] * (.22 * TW[:, None] * (1 - GX[None] ** 2))[..., None]; TPT = cKDTree(TP)
def stroke(p, t, x, P, N):
    d, j = TPT.query(P); s_ = (((P - TP[j]) * WD[j]).sum(1)) / np.maximum(TW[j], 1e-3); u = j / 71.; fib = noise3(np.c_[s_ * 2.2, u * 5, 0 * u], 5., 3) - .5; c = ramp(['#fff0d0', '#ffdc9a', '#ffae48', '#ff7422', '#e2381a', '#ff8a2a', '#ffd070'], np.clip(u + .12 * fib, 0, 1)); y = .42 * np.sin(u * 22); w = .10 + .07 * np.sin(u * 22 + 1.); li = smooth(w + .06, w, np.abs(s_ - y)) * smooth(.06, .12, u) * smooth(.80, .66, u); c = mix(c, ramp(['#c8801c', '#ffe08a'], smooth(.3, .6, u)), li * .9); ed = smooth(.74, .84, np.abs(s_) + .5 * fib * .3); ch = smooth(.90, .95, np.abs(s_) + .15 * fib) * smooth(.75, .5, u); c = mix(c, X_('#ff9a2c'), ed); c = mix(c, X_('#5a1620'), ch * .8); g = lerp(.10, .75, smooth(.15, .75, u)); return c, .001 * fib, np.full(len(t), .8), c * g[:, None] + X_('#ff7a1c') * (ed * (1 - ch) * .5)[:, None]
F.fn('stroke', stroke)
for i in range(TN): a, z = int(i / TN * 71), min(71, int((i + 1) / TN * 71)); K.pal('stroke', ['#ffffff']); 
def ribbon():      # one skin over all tail bones: rows of quads, each hung on its own bone, sharing the same points
    G = SP; n, m = G.shape[:2]; I = np.arange(n * m).reshape(n, m); o = I[:-1, :-1].ravel(); f = np.vstack([np.c_[o, o + m, o + 1], np.c_[o + 1, o + m, o + m + 1]]); N_ = NN[:, None] * np.ones((1, m, 1)); k = n * m; v = np.vstack([(G + N_ * .005).reshape(-1, 3), (G - N_ * .005).reshape(-1, 3)]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ NN[0] > 0 else f[:, ::-1]
    K.parts.append(((v, np.vstack([f, f[:, ::-1] + k]), np.c_[np.full(2 * k, .5) + 2 * K.T('stroke'), np.zeros(2 * k)]), 8, 'tail0', False)); along(K, v, [f'tail{i}' for i in range(TN)], np.tile(np.repeat(np.arange(n) / 71. * TN, m), 2))
ribbon()
# the fire that runs along the outer edge of the stroke, longest where the pen lifts off
for k, u in enumerate(np.linspace(.40, .97, 9)): j = int(u * 71); o = WD[j] * (1 if (WD[j] @ (TP[j] - V(.1, 1.15, -1.0))) > 0 else -1); F.lick(TP[j] + o * TW[j] * .80, o * .55 + TT[j] * 1., np.interp(u, [.4, .8, 1], [.16, .26, .34]), np.interp(u, [.4, .8, 1], [.030, .044, .040]), f'tail{min(TN - 1, int(u * TN))}', .08, .25, phase=k * 1.8)
K.pal('claw', ['#4a2420', '#2c1820'], rough=.5); K.claw(.9)
# ================= paint
def plates(P):      # a bird's leg: one row of broad plates down the shin and over each toe; returns the place in the plate 0..1 and its number
    y = P[:, 1]; u = np.where(y > .070, y / .024, 40 + np.hypot(np.abs(P[:, 0]) - .138, P[:, 2] + .010) / .0165); return u % 1, np.floor(u)
def armour(A, N, q, P):
    f, k = plates(A); tone = .5 + .5 * np.sin(k * 2.4); return smooth(.42, .30, A[:, 1]), ramp(['#8a4a24', '#c88444', '#efc07c'], np.clip(.25 + .55 * smooth(.0, .8, f) + .20 * tone, 0, 1)), 0.
def seams(A, N, q, P): f, k = plates(A); return smooth(.17, .05, np.minimum(f, 1 - f)) * smooth(.40, .30, A[:, 1]) * .85, ramp(['#6a2414', '#8a3418'], smooth(.05, .4, A[:, 1])), .12
K.coat('#b83a18', '#e8702a', '#ffb458', tex='feather', size=.028, relief=.6, rough=.86, tone=.22, gap=.40, bellyw=.35, mouthc='#5a1a20', marks=[
    K.m_region('#ff8a3a', (0, .62, -.06), (.16, .10, .20), .5), armour, seams, K.m_head('#3a1420', (0, .10, .02), (.30, .17, .34), .35),
    ])
K.pose = dict(root=[.0, -.30, 0], hips=[.02, 0, .06], chest=[-.02, .06, 0], neck=[-.04, .08, 0], neck2=[0, .10, 0], head=[.02, .14, .06], baR=[-.95, 0, .02], bbR=[.35, 0, 0], bcR=[.10, 0, 0], baL=[.62, 0, 0], bbL=[.42, 0, 0], bcL=[.35, 0, 0], waR=[0, .05, .10], waL=[0, -.05, .05], crest=[-.05, 0, 0])
from wonder import wonder
wonder(K, flow=[('fire', .3), ('stroke', .1)], shed=[('fire', .85)], into='paper', trace='embers', power=tuple(TP[60]), reach=.28)
from solid import solid; solid(K)
F.save(tris=46000)
