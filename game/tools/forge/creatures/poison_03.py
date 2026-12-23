"""POISON 3. ORCHIDART, a being of flower glass that chose the shape of a dart frog. One idea: a very small father who became the vase for his nine children's flowers.
Real life behind it: dart frogs carry their tadpoles on the back, one by one, up to flowers that hold rain; their skin is one of the strongest poisons there is, so they sit out in the open by day.
The magic, in the body itself: it is a flower first. Five petals grow out of the rump, close round the body and open under the throat, and what they hold is no seed but a vase of clear blue flower glass with glowing nectar
turning slowly inside. Vines climb its arms and legs. From its brows grow living vines like antlers, thick at the root, and at the end of each branch hangs an orchid bell with one drop of rain, and in each drop a small light swims.
Eight children he can count. The ninth hangs just above his own forehead, where he never looks: it is the only golden one.
Orchid petals grow out of brow, shoulders, back and ankles and run together into one long cape. The toes are drops of light. Pupils like orchids; pale honey guides on the face, which in real flowers lead the way in. Here they lead to the mouth.
Its ring: nine hanging drops in a circle. Motif: the drop. Colour 60 cobalt to clear aqua, 30 orchid pink, 10 vine green; there is only one gold.
Power: the nine orchids, lanterns on antlers of living vine, out of which glowing drops fall in a loose rain and ring on the ground, Orchid Rain (and Nine Little Darts)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit, hero, forge, struct
from PIL import Image
from plans import *
X = hexc; rad = np.radians; PI = np.pi; TAU = 2 * PI
GLOW = '#8a4a9a'
K = Beast('poison_03'); b = K.b; B = b.bone; K.alive = .03; K.shade = (.42, .46, .86)
K.H = H = .475; K.hc = V(0, .638, .185); K.S, K.L = .40, .40; h = K.h; e, c = K._e, K._c
for n_, p_, at_ in (('root', None, (0, 0, 0)), ('hips', 'root', (0, .180, -.275)), ('spine', 'hips', (0, .285, -.140)), ('chest', 'spine', (0, .400, .0)), ('head', 'chest', (0, .560, .095)), ('jaw', 'head', (0, .555, .155))): B(n_, p_, at_)
K.nk = [K.hc]; K.nb = V(0, .50, .08); K.tail = [V(0, .20, -.44)] * 2
# ============================================================ the glass: throat, chest and belly
G = Body()
for q in b.bones: G.bone(*q)
G.ell('chest', (0, .395, .050), (.186, .172, .168), .07); G.ell('spine', (0, .305, -.080), (.200, .172, .172), .08); G.ell('hips', (0, .205, -.230), (.135, .115, .130), .07); G.ell('head', (0, .462, .190), (.150, .108, .128), .06); GA = G.arrays()
def push(P, D, A):
    """Moves points that lie outside down to the skin along -D."""
    P = np.array(P, float); D = unit3(np.array(D, float))
    for _ in range(40): P = P - D * field(A, P)[:, None] * .9
    return P, unit3(grads(A, P))
# ============================================================ the solid part: the glaze on the back, that runs down in drops
BK, BN = push([(0, y + .3, z) for y, z in ((.54, .09), (.54, .01), (.49, -.08), (.43, -.16), (.36, -.24))], [(0, 1, .1), (0, 1, 0), (0, 1, -.25), (0, 1, -.5), (0, 1, -.7)], GA)
for i, (r0, r1) in enumerate(((.112, .128), (.128, .134), (.134, .130), (.130, .116))): n = unit(BN[i] + BN[i + 1]); b.slab('chest' if i < 2 else 'spine', BK[i] - BN[i] * .012, BK[i + 1] - BN[i + 1] * .012, r0, r1, n, .30, .03)
b.ell('hips', (0, .205, -.300), (.128, .108, .118), .06); b.ell('hips', (0, .150, -.395), (.060, .046, .066), .06)
for z0, y1, r in ((.030, .335, .0175), (-.035, .285, .0215), (-.100, .325, .0165), (-.160, .235, .0190)):
    ang = np.linspace(38, 100, 9); P, N = push([V(np.sin(rad(a)), np.cos(rad(a)) * .9, 0) * .35 + V(0, .385 - (.04 - z0) * .75, z0) for a in ang], [V(np.sin(rad(a)), np.cos(rad(a)), 0) for a in ang], GA); k = P[:, 1] > y1; P, N = P[k], N[k]
    for i in range(len(P) - 1): b.cap('chest' if z0 > -.08 else 'spine', P[i], P[i + 1], r * lerp(1.5, .80, i / len(P)), r * lerp(1.5, .80, (i + 1) / len(P)), .022)
    b.ell('chest' if z0 > -.08 else 'spine', P[-1] + V(0, -.004, 0), (r * 1.12, r * 1.45, r * 1.12), .012)
# ============================================================ head: one clear shape, a drop lying on its side, with two domes
e('head', (0, .050, -.01), (.420, .262, .390), .09); b.slab('head', h(0, .016, .10), h(0, -.030, .318), .315 * H, .188 * H, V(0, 1, .32), .62, .07); e('jaw', (0, -.118, .075), (.365, .112, .330), .05); b.slab('jaw', h(0, -.112, .10), h(0, -.098, .285), .275 * H, .195 * H, V(0, 1, 0), .40, .05)
EC = V(.292, .200, .105); e('head', tuple(EC), (.192, .192, .192), .05); c('head', (.180, .130, .30), (.070, .045, .420), .055, .034, .06)
e('jaw', (0, -.205, .135), (.250, .090, .225), .07)  # the pouch of the throat
K.mouth(-.120, .15, .52, .0068, .43, 2., bow=-.130)
EYES['orchid'] = [(-1.08, -.16), (-.84, .06), (-.38, .27), (.12, .42), (.58, .48), (.95, .32), (1.05, -.02), (.84, -.46), (.28, -.72), (-.34, -.72), (-.84, -.48)]
K.look('orchid', at=(.336, .200, .180), look=(.72, .10, .68), size=.186, top='#7a1fa8', low='#ffd76a', glow=.2, slit=.5, tall=.5, tilt=-9, lid=0, iris=(-.20, -.14, .88), pupil='#170a2c', lash='#1a1048')
_d = K.dec[-1]; _D = K.b.arrays(); ECW, ERW = h(*EC), .192 * H; _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1  # lids: two soft folds above, a thin seam below; the lid hangs clearly over the eye
def lidrow(pts, up, r, out, n=17, k=.014):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.45 + .55 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(_S[:_i], .07, .034, .010, k=.010); lidrow(_S[:_i] * V(1.02, 1.04), .26, .042, -.012, k=.04); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.050, .014, .002, k=.028)
# ============================================================ arms, legs, toes
PADS, PAX = [], []
def digit(q, a, d, l, r, pad, arc=.016):
    d = unit(V(*d)); m = a + d * l * .52 + V(0, arc, 0); b_ = a + d * l; b_ = V(b_[0], pad * .92, b_[2]); b.cap(q, a, m, r * 1.12, r * .82, .014); b.cap(q, m, b_, r * .82, r * .55, .006); b.ell(q, b_, (pad, pad * .94, pad), .007); PADS.append(b_); PAX.append((a, m, b_))
A_ = [V(.138, .428, .040), V(.318, .275, -.010), V(.284, .044, .125)]; K.pair('fa', 'chest', A_[0]); K.pair('fb', 'fa', A_[1]); K.pair('fc', 'fb', A_[2]); K.fr = A_ + [A_[2]]
b.cap('faR', A_[0], A_[1], .058, .036, .05); m = lerp(A_[1], A_[2], .36) + V(.012, 0, -.008); b.cap('fbR', A_[1], m, .035, .046, .014); b.cap('fbR', m, A_[2], .046, .022, .02); b.ell('fcR', A_[2] + V(0, -.010, .012), (.032, .022, .032), .02)
for an, l in ((-40, .098), (-8, .130), (24, .138), (60, .104)): digit('fcR', A_[2] + V(np.sin(rad(an)) * .020, -.012, np.cos(rad(an)) * .022), (np.sin(rad(an)), 0, np.cos(rad(an))), l, .0112, .0270)
L_ = [V(.085, .195, -.320), V(.335, .300, -.190), V(.240, .058, -.480), V(.352, .036, -.300)]; K.pair('ba', 'hips', L_[0]); K.pair('bb', 'ba', L_[1]); K.pair('bc', 'bb', L_[2]); K.pair('bd', 'bc', L_[3])
m = lerp(L_[0], L_[1], .46) + V(.004, .012, -.006); b.cap('baR', L_[0], m, .086, .092, .05); b.cap('baR', m, L_[1], .092, .046, .03); m = lerp(L_[1], L_[2], .34) + V(.018, .004, .0); b.cap('bbR', L_[1], m, .042, .058, .012); b.cap('bbR', m, L_[2], .058, .025, .02); b.cap('bcR', L_[2], L_[3], .030, .025, .012); b.ell('bdR', L_[3], (.034, .024, .038), .02)
for an, l in ((-24, .100), (2, .142), (24, .176), (46, .158), (74, .118)): digit('bdR', L_[3] + V(np.sin(rad(an)) * .022, -.010, np.cos(rad(an)) * .024), (np.sin(rad(an)), 0, np.cos(rad(an))), l, .0118, .0285, .020)
K.freeze(); ARR = b.arrays()
# ============================================================ bones of everything that floats or flows
NV = 9; RT_ = [push([V(x, .97, z)], [(0, 1, 0)], ARR)[0][0] for x, z in ((.0, .085), (.128, .150))]; MR = lambda q, k=1., dy=0.: V(-q[0] * k, q[1] + dy, q[2])
BEAM = [RT_[1] - V(0, .030, 0), RT_[1] + V(.012, .035, -.010), V(.200, .985, .100), V(.290, 1.085, .055), V(.410, 1.155, .030), V(.535, 1.160, .040), V(.635, 1.110, .075)]  # the right antler; the left one is its brother, not its mirror
TWIG = {0: [RT_[0] - V(0, .025, 0), V(.012, .930, .020), V(-.030, 1.090, -.035), V(-.018, 1.265, .030), V(.022, 1.345, .150), V(.034, 1.315, .255)],
        1: [V(.215, 1.005, .094), V(.232, 1.105, .175), V(.275, 1.160, .280), V(.330, 1.135, .375)], 2: BEAM, 3: [V(.420, 1.157, .031), V(.462, 1.240, -.085), V(.530, 1.270, -.210), V(.600, 1.225, -.305)], 4: [V(.300, 1.092, .052), V(.302, 1.230, .020), V(.345, 1.350, .035), V(.425, 1.375, .080)]}
for a_, z_, dy, k in ((8, 1, .020, 1.05), (7, 2, .045, .98), (6, 3, -.010, .94), (5, 4, -.035, 1.02)): TWIG[a_] = [MR(q, lerp(1., k, smooth(.90, 1.1, q[1])), dy * smooth(.88, 1.1, q[1])) for q in TWIG[z_]]
TWIG = {i: catmull(q, 60) for i, q in TWIG.items()}; VE = [TWIG[i][-1] + unit(TWIG[i][-1] - TWIG[i][-4]) * .020 - V(0, .050, 0) for i in range(NV)]
for i in range(NV): B(f'vine{i}', 'head', TWIG[i][18 if i in (0, 2, 7) else 0]); B(f'orb{i}', f'vine{i}', VE[i])
CP = {'veil': [(0, .535, -.030), (0, .630, -.200), (0, .545, -.450), (0, .310, -.720), (0, .120, -.980), (0, .100, -1.200), (0, .235, -1.390)],
      'cov': [(.055, .530, -.020), (.170, .605, -.160), (.275, .500, -.400), (.350, .270, -.640), (.440, .100, -.850), (.560, .085, -1.020), (.660, .190, -1.140)],
      'el': [(.095, .520, .020), (.235, .580, -.060), (.385, .500, -.200), (.505, .355, -.360), (.600, .290, -.520), (.680, .330, -.660)]}
CC = {k: catmull(p, 200) for k, p in CP.items()}
for i in range(5): B(f'veil{i}', f'veil{i - 1}' if i else 'chest', CC['veil'][i * 40])
for i in range(4): K.pair(f'cov{i}', f'cov{i - 1}' if i else 'chest', CC['cov'][i * 50])
for i in range(3): K.pair(f'el{i}', f'el{i - 1}' if i else 'chest', CC['el'][i * 66])
K.pair('brow', 'head', h(.25, .32, .0))
# ============================================================ sheets: every petal, bell, vine and light is one mesh with one picture (columns of an atlas)
COL = dict(petal=(0, .27), bell=(.27, .40), lip=(.40, .47), calyx=(.47, .64), swirl=(.64, .76), venom=(.76, .82), leaf=(.82, .875), vine=(.875, .92), tad=(.92, .96), gold=(.96, 1.))
Mv, Mf, Mu, Mw = [], [], [], []; NB_ = 0
def put(v, f, u, w):
    global NB_
    Mv.append(np.asarray(v, float)); Mf.append(np.asarray(f) + NB_); Mu.append(u); Mw.append(w); NB_ += len(v)
def uvc(col, a, t): x0, x1 = COL[col]; return np.c_[x0 + (x1 - x0) * (.04 + .92 * np.asarray(a)), .01 + .98 * np.asarray(t)]
def grid_f(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def chainw(names, knots):  # weights that slide from bone to bone along t
    def fn(t): return [(n, np.interp(t, knots, np.eye(len(names))[i])) for i, n in enumerate(names)]
    return fn
SIDE = lambda: np.array([[b.names.get(q[:-1] + 'L', i) if q[-1] == 'R' and q[:-1] + 'L' in b.names else i, b.names.get(q[:-1] + 'R', i) if q[-1] == 'L' and q[:-1] + 'R' in b.names else i] for i, (q, _, _) in enumerate(b.bones)])
class ByPlace:
    def __init__(s, A): s.A = A  # weights taken from the solid that lies under each point
def petal(C, W, up, col, wfn, cup=.25, ruf=.05, waves=3., prof=(.72, .70, .16), na=11, nt=24, mirror=False, seed=0., twist=0.):
    """A long petal along the points C. up: the way its face looks. prof: where it is widest, how full, how wide at the root."""
    a, t = np.linspace(-1, 1, na), np.linspace(0, 1, nt); C = catmull(C, nt) if len(C) != nt else C; T = unit3(np.gradient(C, axis=0)); U = np.broadcast_to(np.array(up, float), T.shape); S_ = unit3(np.cross(T, U)); N = np.cross(S_, T); tw = (twist * t)[:, None]; S_, N = S_ * np.cos(tw) + N * np.sin(tw), N * np.cos(tw) - S_ * np.sin(tw)
    w = W * np.maximum(np.sin(PI * np.clip(t, 0, 1) ** prof[0]) ** prof[1], prof[2] * (1 - t) ** .5); w[-1] = 0; aa = a[None, :, None]; r = np.sin(t[:, None] * waves * TAU + np.sign(a)[None] * .9 + seed) * np.abs(a)[None] ** 2.2 * smooth(.08, .5, t)[:, None] * smooth(1., .8, t)[:, None]
    P = C[:, None] + S_[:, None] * aa * w[:, None, None] + N[:, None] * (-cup * w[:, None] * (np.abs(a)[None] ** 1.8) + ruf * W * 2 * r + .10 * w[:, None] * np.exp(-(a[None] / .16) ** 2))[..., None]; v = P.reshape(-1, 3); u = uvc(col, np.tile(a * .5 + .5, nt), np.repeat(t, na)); f = grid_f(nt, na); ws = wfn if isinstance(wfn, ByPlace) else [(n, np.repeat(q, na)) for n, q in wfn(t)]
    put(v, f, u, ws)
    if mirror: put(v * V(-1, 1, 1), f[:, ::-1], u, [(n[:-1] + 'L' if n[-1] == 'R' and n[:-1] + 'L' in b.names else n, q) for n, q in ws])
petal(CP['veil'], .170, (0, 1, -.25), 'petal', chainw([f'veil{i}' for i in range(5)], np.arange(5) / 5 + .06), .30, .085, 3.2, (.80, .62, .30), 13, 40)
petal(CP['cov'], .128, (.25, 1, -.2), 'petal', chainw([f'cov{i}R' for i in range(4)], np.arange(4) / 4 + .06), .30, .09, 3., (.78, .64, .30), 11, 34, True, 1.)
petal(CP['el'], .105, (.45, 1, -.1), 'petal', chainw([f'el{i}R' for i in range(3)], np.arange(3) / 3 + .06), .28, .08, 2.4, (.72, .66, .32), 11, 26, True, 2.)
only = lambda n: (lambda t: [(n, np.ones_like(t))])
petal([h(.250, .330, .02), h(.345, .440, -.14), h(.500, .500, -.40), h(.690, .500, -.72), h(.850, .640, -1.02)], .066, (.35, 1, .30), 'petal', only('browR'), .30, .07, 2.2, (.72, .66, .40), 11, 24, True, .5)
petal([h(.330, .240, -.06), h(.450, .300, -.20), h(.610, .300, -.40), h(.780, .380, -.60)], .046, (.55, 1, .35), 'petal', only('browR'), .30, .07, 1.6, (.72, .66, .40), 9, 16, True, 1.7)
petal([L_[2] + V(.010, .006, -.012), L_[2] + V(.045, .070, -.075), L_[2] + V(.095, .085, -.165), L_[2] + V(.130, .150, -.250)], .040, (.7, .8, .2), 'petal', only('bcR'), .25, .07, 1.5, (.72, .70, .34), 9, 14, True, 1.5)
petal([A_[1] + V(.006, .010, -.022), A_[1] + V(.050, .050, -.085), A_[1] + V(.095, .040, -.170), A_[1] + V(.135, .085, -.245)], .040, (.6, .9, .1), 'petal', only('fbR'), .25, .07, 1.5, (.72, .70, .34), 9, 14, True, 2.5)
AXG = catmull([(0, .200, -.300), (0, .250, -.170), (0, .320, -.040), (0, .390, .070), (0, .420, .170)], 60); AXT = unit3(np.gradient(AXG, axis=0)); AXU = unit3(np.cross(AXT, V(1, 0, 0)))
AXU = AXU if AXU[30][1] > 0 else -AXU
def calyx(ph, W, t1, flare, mirror, seed):
    """A petal that hugs the glass from the rump forward. ph: angle from the back, t1: how far it reaches, flare: how far the tip bends out."""
    t = np.linspace(.0, 1., 30); j = np.clip((t * t1 * 59).astype(int), 0, 59); D = AXU[j] * np.cos(rad(ph)) + V(1, 0, 0) * np.sin(rad(ph)); q, n_ = push(AXG[j] + D * .32, D, GA); off = .010 - .040 * smooth(.22, 0, t) + flare * smooth(.62, 1., t) ** 1.5; C = q + n_ * off[:, None]; C = np.array([kit.gaussian_filter(np.r_[2 * C[0, a] - C[3:0:-1, a], C[:, a], 2 * C[-1, a] - C[-2:-5:-1, a]], 1.6)[3:-3] for a in range(3)]).T
    if not mirror: C[:, 0] = 0; n_ = n_ * V(0, 1, 1)
    T = unit3(np.gradient(C, axis=0)); a = np.linspace(-1, 1, 13); S_ = unit3(np.cross(T, n_)); w = W * np.maximum(np.sin(PI * np.clip(t, 0, 1) ** .72) ** .62, .45 * (1 - t) ** .5); w[-1] = 0; P0 = (C[:, None] + S_[:, None] * (a[None] * w[:, None])[..., None]); f_ = field(GA, P0.reshape(-1, 3)).reshape(30, 13); g_ = unit3(grads(GA, P0.reshape(-1, 3))).reshape(30, 13, 3); hug = smooth(.95, .55, t)[:, None]; P0 = P0 + g_ * ((-f_ + off[:, None]) * hug)[..., None] + n_[:, None] * ((1 - hug) * (.35 * w[:, None] * np.abs(a[None]) ** 2 + .10 * w[:, None] * np.sin(a[None] * 5 + seed)))[..., None]
    if not mirror: P0 = (P0 + P0[:, ::-1] * V(-1, 1, 1)) / 2
    v = P0.reshape(-1, 3); u = uvc('calyx', np.tile(a * .5 + .5, 30), np.repeat(t, 13)); f = grid_f(30, 13); put(v, f, u, ByPlace(GA))
    if mirror: put(v * V(-1, 1, 1), f[:, ::-1], u, ByPlace(GA))
calyx(180, .088, .84, .060, False, 0.); calyx(133, .094, .93, .072, True, 1.); calyx(92, .066, .46, .044, True, 2.)
def tube(P, r, col, u0, u1, wfn, seg=6, tr=(0., 1.)):
    n = len(P); T = unit3(np.gradient(P, axis=0)); A2 = unit3(np.cross(T, V(.31, .27, .91))); B2 = np.cross(T, A2); a = np.arange(seg + 1) / seg * TAU; t = np.linspace(0, 1, n); r = np.broadcast_to(r, (n,)); v = (P[:, None] + (A2[:, None] * np.cos(a)[None, :, None] + B2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); put(v, grid_f(n, seg + 1), uvc(col, u0 + (u1 - u0) * np.tile(np.arange(seg + 1) / seg, n), np.repeat(lerp(tr[0], tr[1], t), seg + 1)), wfn if isinstance(wfn, ByPlace) else [(k, np.repeat(q, seg + 1)) for k, q in wfn(t)])
def bead(p, r, col, wn, t0=0., t1=1., n=7, m=9, sq=(1, 1, 1)): a, q = np.linspace(-PI / 2, PI / 2, n), np.arange(m + 1) / m * TAU; u = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3); put(p + u * r * np.array(sq), grid_f(n, m + 1), uvc(col, np.tile(np.arange(m + 1) / m, n), np.repeat(np.linspace(t0, t1, n), m + 1)), [(wn, np.ones(len(u)))])
def climber(J, turns, ph, r0, leaves, n=70):
    """A living vine that winds round a limb. J: joints, leaves: places (0..1) where a leaf or a bud sits."""
    C = catmull(J, n); T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(.2, .1, .97))); w = np.cross(T, u); t = np.linspace(0, 1, n); a = ph + turns * TAU * t; D = u * np.cos(a)[:, None] + w * np.sin(a)[:, None]; Q, N_ = push(C + D * .10, D, ARR); P = Q + N_ * r0 * .80
    P = np.array([kit.gaussian_filter(np.r_[2 * P[0, k] - P[3:0:-1, k], P[:, k], 2 * P[-1, k] - P[-2:-5:-1, k]], 1.2)[3:-3] for k in range(3)]).T
    for m in (1, -1):
        M_ = V(m, 1, 1); tube(P * M_, r0 * np.interp(t, [0, .08, .85, 1], [.4, 1, .75, .15]), 'vine', 0, 1, ByPlace(ARR), 5, (.20, .74))
        for k, (tl, L_) in enumerate(leaves):
            j = int(tl * (n - 1)); q, d_, o_ = P[j] * M_, unit(T[j] * .5 * (-1) ** k + N_[j] * .9 + V(0, .5, 0)) * M_, N_[j] * M_; petal([q, q + d_ * L_ * .45 + o_ * L_ * .10, q + d_ * L_ * .8 + V(0, .10, 0) * L_, q + d_ * L_ + V(0, -.12, 0) * L_], L_ * .30, o_ * .6 + V(0, .8, 0), 'leaf', ByPlace(ARR), .25, .03, 1., (.62, .75, .22), 7, 10)
climber(A_, 1.6, .4, .0074, ((.40, .092), (.60, .074), (.78, .056))); climber(L_[:3], 1.9, 2.2, .0078, ((.36, .100), (.56, .084), (.76, .062)))
# ------------------------------------------------------------ antlers of living vine, nine bells, nine drops of rain
RAIN_ = {0: 0, 1: 1, 2: 9, 3: 7, 4: 6, 5: 7, 6: 6, 7: 10, 8: 5}; DROPS, LIPS = [], []; RNG = np.random.default_rng(3)
for i in range(NV):
    E_ = VE[i]; o = unit(E_ * V(1, 0, 1) - V(0, 0, .02)); P = TWIG[i]; big = i in (2, 7); mid = i == 0; P = np.vstack([P[:-2], catmull([P[-2], P[-1], (P[-1] + E_) / 2 + unit(P[-1] - P[-4]) * .008, E_ + V(0, .004, 0)], 10)]); n = len(P); t = np.linspace(0, 1, n)
    r_ = np.interp(t, [0, .10, .30, .65, .90, 1], [.047, .037, .029, .019, .010, .0085] if big else [.034, .024, .0165, .0115, .0075, .0080] if mid else [.0185, .0160, .0125, .0095, .0072, .0080]) * (1 + .07 * np.sin(t * 23 + i) + .05 * np.sin(t * 57 + 2 * i)); on = (lambda t, i=i, k0=(.45 if big or mid else .02), k1=(.80 if big or mid else .30): (lambda a, b_: [('head', 1 - a), (f'vine{i}', a * (1 - b_)), (f'orb{i}', a * b_)])(np.clip((t - k0) / (k1 - k0), 0, 1), np.clip((t - .90) / .08, 0, 1)))
    tube(P, r_, 'vine', 0, 1, on, 12 if big else 9 if mid else 7, (0., .84) if big or mid else (.34, .86))
    if big or mid:  # a younger vine winds up round the old one
        T_ = unit3(np.gradient(P, axis=0)); u_ = unit3(np.cross(T_, V(.31, .27, .91))); w_ = np.cross(T_, u_); a = i + TAU * (3.2 if big else 2.4) * t ** .8; k = int(n * .80); tube((P + (u_ * np.cos(a)[:, None] + w_ * np.sin(a)[:, None]) * (r_ * 1.06)[:, None])[2:k], np.interp(t[2:k], [0, .1, .6, .8], [.0135, .0115, .0070, .0015]), 'vine', 0, 1, lambda tt, on=on, k=k, n=n: on(2 / n + tt * (k - 2) / n), 6, (.30, .95))
        S0 = P[4]
        for q_, L_ in ((.6, .105), (2.5, .085), (4.4, .095)): a = q_ + i; o_ = unit(V(np.sin(a), .35, np.cos(a))); petal([S0 + o_ * .020, S0 + o_ * (.020 + L_ * .4) + V(0, .018, 0), S0 + o_ * (.02 + L_ * .75) + V(0, .012, 0), S0 + o_ * (.02 + L_) - V(0, .014, 0)], L_ * .30, (o_[0] * -.3, 1, o_[2] * -.3), 'leaf', only('head'), .30, .03, 1., (.68, .62, .40), 7, 10, seed=q_)
    for t0, sg, L_ in (((.40, 1, .100), (.58, -1, .090), (.78, 1, .070)) if big else ((.45, 1, .080), (.70, -1, .066)) if mid else ((.52, 1 if i % 2 else -1, .066),)):  # single leaves that stand on the branches
        j = int(t0 * (n - 1)); T_ = unit(P[j + 1] - P[j - 1]); s_ = unit(np.cross(T_, V(0, 1, 0))) * sg; q = P[j]; dd = unit(s_ * .8 + T_ * .55 + V(0, .45, 0)); petal([q, q + dd * L_ * .42 + V(0, .012, 0), q + dd * L_ * .78 + V(0, .008, 0), q + dd * L_ - V(0, .012, 0)], L_ * .31, V(0, 1, 0) - s_ * .3, 'leaf', lambda tt, t0=t0, on=on: [(a, np.full(len(tt), float(b_[0]))) for a, b_ in on(np.array([t0]))], .28, .03, 1., (.66, .62, .34), 7, 10, seed=t0 * 9)
    if i in (0, 2, 5, 8):  # a tendril that curls like a watch spring
        j = int(.66 * n); q = P[j]; ax = unit(P[j + 2] - P[j]); s_ = unit(np.cross(ax, V(0, 1, 0))) * (1 if i % 2 else -1); th = np.linspace(0, 1, 22); R_ = .036 * (1 - .82 * th) + .002; cen = q + s_ * .040; tube(cen + (-s_[None] * np.cos(th * 9.2)[:, None] + V(0, 1, 0)[None] * np.sin(th * 9.2)[:, None]) * R_[:, None], np.linspace(.0042, .0018, 22), 'vine', 0, 1, only(f'vine{i}'), 5, (.55, .95))
    d = unit(V(0, -.95 if RAIN_[i] else -.55, 0) + o * .55 + V(.10, 0, .42)); LIPS.append((E_, d, o)); u = unit(V(0, 1, 0) - d * d[1]); w = np.cross(d, u); F0 = E_ + V(0, -.006, 0); D = F0 + d * .046 - u * .010; r = .044; DROPS.append((D, r, i)); wn = f'orb{i}'
    for an, L_o, wd, back, sd in ((0, .142, .041, .012, 1), (128, .136, .038, .010, 2), (-128, .136, .038, .010, 3), (66, .146, .074, .0, 4), (-66, .146, .074, .0, 5)):  # one roof, two feet, two broad arms
        q = u * np.cos(rad(an)) + w * np.sin(rad(an)); petal([F0 + q * .004 - d * back, F0 + q * L_o * .36 + d * (.016 - back), F0 + q * L_o * .72 + d * (.014 - back), F0 + q * L_o - d * .016], wd, d, 'bell', only(wn), .16, .07, 1.3, (.70, .60, .30), 9, 10, seed=sd + i)
    petal([F0 - u * .010, D - u * .052 + d * .002, D - u * .050 + d * .036, D - u * .030 + d * .062], .040, u * .9 + d * .4, 'lip', only(wn), -.75, .04, 1.2, (.62, .55, .5), 9, 9, seed=i)  # the lip: a cup that holds the rain
    col = 'gold' if i == 0 else 'tad'; s_ = unit(V(.8, .1, .3) * (1 if i % 2 else -1)); z = V(.25, 0, 1); q = D + V(0, -.004, 0); bead(q + s_ * .013, .0165, col, wn, .55, 1., 7, 8); th = np.linspace(0, 1, 11); tl = q + s_ * .010 + (-s_[None] * (np.sin(th * 2.6) * .026)[:, None] + V(0, 1, 0)[None] * ((1 - np.cos(th * 3.2)) * .013 - .012 * th)[:, None] - unit(z)[None] * (.012 * th)[:, None]); tube(tl, np.linspace(.0100, .0012, 11), col, 0, 1, only(wn), 5, (.6, .05))
# ------------------------------------------------------------ the nectar: three ribbons that turn round one line of light, as in a glass marble
QX = catmull([(0, .452, .285), (0, .432, .180), (0, .368, .050), (0, .292, -.075), (0, .228, -.170), (0, .198, -.240)], 46); QT = unit3(np.gradient(QX, axis=0)); QU = unit3(np.cross(QT, V(1, 0, 0))); QW = np.cross(QT, QU); qt = np.linspace(0, 1, 46); QR = np.interp(qt, [0, .08, .22, .45, .62, .80, 1], [.006, .072, .118, .142, .140, .090, .006])
Wt = lambda P: forge.skin(GA, np.asarray(P, float), len(b.bones), np.array([[i, i] for i in range(len(b.bones))]))
def inside(v, m=.012):  # keeps the blossom behind the glass
    v = v.copy()
    for _ in range(30): v = v - grads(GA, v) * np.maximum(field(GA, v) + m, 0)[:, None] * .8
    return v
BC, BN_ = V(0, .372, .140), unit(V(0, -.06, 1.)); BU = unit(V(0, 1, 0) - BN_ * BN_[1]); BW = np.cross(BU, BN_)
def tepal(an, L_, W, z0, z1, cup, sd, prof=(.72, .60, .34)): d = BU * np.cos(rad(an)) + BW * np.sin(rad(an)); petal([BC + d * .006 + BN_ * (z0 - .010), BC + d * L_ * .34 + BN_ * (z0 + .012), BC + d * L_ * .70 + BN_ * lerp(z0, z1, .6), BC + d * L_ + BN_ * z1], W, BN_, 'swirl', ByPlace(GA), cup, .07, 1.4, prof, 11, 18, seed=sd); Mv[-1] = inside(Mv[-1])
for an, sd in ((180, 9), (-94, 7), (94, 8)): tepal(an, .166, .064, -.052, -.090, .10, sd)  # the bed of darker petals behind
for an, sd in ((0, 1), (128, 2), (-128, 3)): tepal(an, .156, .058, -.020, -.040, .14, sd)  # three sepals
for an, sd in ((60, 4), (-60, 5)): tepal(an, .150, .084, .006, -.004, .16, sd, (.62, .52, .30))  # two broad petals that lie over them
for sg in (1, -1): petal([BC + BN_ * .012, BC + BW * sg * .030 - BU * .012 + BN_ * .042, BC + BW * sg * .044 + BU * .010 + BN_ * .066], .022, BN_ - BW * sg * .4, 'lip', ByPlace(GA), .35, .02, 1., (.80, .42, .55), 9, 12, seed=sg); Mv[-1] = inside(Mv[-1])
petal([BC + BN_ * .010, BC - BU * .034 + BN_ * .046, BC - BU * .076 + BN_ * .058, BC - BU * .118 + BN_ * .034], .054, BN_ * .8 + BU * .5, 'lip', ByPlace(GA), .30, .10, 2., (.62, .55, .45), 11, 14); Mv[-1] = inside(Mv[-1])
bead(BC + BN_ * .030 + BU * .006, .0190, 'venom', 'chest', .0, .35, 8, 10)  # the light in its throat
tube(catmull([BC - BN_ * .02, (0, .345, .040), (.012, .290, -.070), (0, .235, -.170), (0, .205, -.240)], 34), np.linspace(.0080, .0110, 34), 'vine', 0, 1, ByPlace(GA), 7, (.75, .10))
for q0, d_, L_ in (((.004, .320, -.020), (.55, .55, -.1), .120), ((.012, .285, -.080), (-.60, .50, .05), .125), ((.004, .245, -.150), (.60, .35, .1), .100)): q0, d_ = V(*q0), unit(V(*d_)); petal([q0, q0 + d_ * L_ * .4 + V(0, .012, 0), q0 + d_ * L_ * .75 + V(0, .006, 0), q0 + d_ * L_ - V(0, .012, 0)], .030, (0, 1, .3), 'leaf', ByPlace(GA), .25, .03, 1., (.70, .62, .30), 7, 11, seed=L_); Mv[-1] = inside(Mv[-1])
for i in range(34): t = RNG.uniform(.08, .80); j = int(t * 45); a = RNG.uniform(0, TAU); p = QX[j] + (QU[j] * np.cos(a) + QW[j] * np.sin(a)) * QR[j] * RNG.uniform(.75, 1.1); p = inside((p + V(0, .05 * RNG.uniform(0, 1), .02))[None], .016)[0]; bead(p, RNG.uniform(.0040, .0105), 'venom', 'chest' if t < .5 else 'spine', .0, .5, 6, 8)
# ============================================================ Orchid Rain: glowing drops fall out of the lanterns, big near the flower, small below, each on its own; where one lands, a ring runs out
B('perch', 'root', [0, 0, 0]); PUD, RR_ = [], np.random.default_rng(8)
def drop(p, r, wn, st=1.12, n=7, m=7): bead(p, r, 'venom', wn, .0, .62, n, m, (1, st, 1)); v = Mv[-1]; k = np.clip((v[:, 1] - p[1]) / (r * st), 0, 1); v[:, [0, 2]] = p[[0, 2]] + (v[:, [0, 2]] - p[[0, 2]]) * (1 - .30 * k ** 1.5)[:, None]
for i in range(NV):
    E_, d, o = LIPS[i]; q = E_ + d * .072 - V(0, .040, 0); drop(q, .0165 if RAIN_[i] else .0125, f'orb{i}', 1.25)
    y = q[1] - .070; k = 0; H_ = max(q[1] - .05, .1)
    while RAIN_[i] > 1 and y > .045 and k < RAIN_[i] + 3:
        f_ = np.clip((q[1] - y) / H_, 0, 1); a = RR_.uniform(0, TAU); w = (.022 + .120 * f_ ** .7) * RR_.uniform(.25, 1.); drop(V(q[0] + np.sin(a) * w, y, q[2] + np.cos(a) * w), lerp(.0170, .0066, f_ ** .7) * RR_.uniform(.70, 1.18), f'orb{i}', 1.10); y -= H_ / RAIN_[i] * RR_.uniform(.35, 1.65); k += 1
    if RAIN_[i] > 5: PUD.append((V(q[0], 0, q[2]), .088 + .009 * (RAIN_[i] - 6), i))
PUD += [(V(-.50, 0, .30), .052, 11), (V(.30, 0, .52), .058, 12)]
def glasspud(bn, bi, one, S):  # flat mirrors of nectar with a soft edge; a ring runs out in each
    v, f, u, o_ = [], [], [], 0
    for c0, R_, sd in PUD:
        m, g = 30, 8; a = np.arange(m + 1) / m * TAU; r = np.linspace(.0, 1., g); ed = 1 + .09 * np.cos(2 * a + sd) + .06 * np.cos(3 * a + 2 * sd) + .025 * np.cos(5 * a - sd); y = .0016 + .0028 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3); z = grid_f(g, m + 1); e = q[z[len(z) // 2]]; z = z if np.cross(e[1] - e[0], e[2] - e[0])[1] > 0 else z[:, ::-1]; v.append(q); f.append(z + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3))))); c = ramp(['#f2ff9a', '#b8f24a', '#63d85a', '#2fb890'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, X('#fbffd8'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.66 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
for c0, R_, sd in PUD:
    for k in range(4): a_ = sd + k * TAU / 4; drop(c0 + V(np.sin(a_) * R_ * .20, .020 + .016 * ((k * 3) % 4), np.cos(a_) * R_ * .20), .0044 + .0014 * (k % 2), 'perch', 1.2, 6, 6)
for x, z_, L_, sg in ((-.44, .30, .125, 1), (-.60, .05, .10, -1), (.60, .16, .13, -1), (.41, .215, .085, 1), (.58, -.34, .11, 1)):  # strange sprouts curl up beside them
    t = np.linspace(0, 1, 40); fi = PI / 2 + sg * TAU * 1.35 * np.clip((t - .30) / .70, 0, 1) ** 1.5; dx = np.cumsum(np.c_[np.cos(fi), np.sin(fi)] * (L_ * 2.6 / 40 * (1 - .78 * t))[:, None], 0); C = V(x, -.004, z_) + np.c_[dx[:, 0] * .83, dx[:, 1], -dx[:, 0] * .56]; tube(C, L_ * np.interp(t, [0, .2, .9, 1], [.075, .055, .030, .042]), 'vine', 0, 1, only('perch'), 6, (.25, 1.)); q = C[9]
    for s2 in (1, -1): d_ = unit(V(.8 * s2, .55, -.45 * s2)); petal([q, q + d_ * L_ * .28 + V(0, .006, 0), q + d_ * L_ * .52, q + d_ * L_ * .68 - V(0, .006, 0)], L_ * .15, (0, 1, .4), 'leaf', only('perch'), .25, .03, 1., (.70, .62, .30), 5, 8)
B('ring0', 'chest', V(0, .30, -.02))
def glassmist(bn, bi, one, S):  # the sweet vapour that puts everybody to sleep: two bands of it circle him, up from the puddles
    v, f, u, o = [], [], [], 0
    for az0, turn, r0, r1, y0, y1, w0, sd in ((52, -128, .60, .54, .070, .20, .085, 0.), (196, 112, .56, .46, .075, .40, .100, 5.)):
        n, m = 76, 9; t = np.linspace(0, 1, n); a = rad(az0 + turn * t); r = lerp(r0, r1, t) + .030 * np.sin(t * 17 + sd); y = lerp(y0, y1, t ** 1.25) + .026 * np.sin(t * 13 + sd); C = np.c_[r * np.sin(a), y, r * np.cos(a) - .02]; T = unit3(np.gradient(C, axis=0)); ou = unit3(C * V(1, 0, 1)); U = unit3(V(0, 1, 0) * .92 + ou * .38 * np.sin(t * 9 + sd)[:, None]); w = w0 * (.45 + .55 * np.sin(PI * t ** .8)) * (1 + .18 * np.sin(t * 23)); s_ = np.linspace(-1, 1, m); q = (C[:, None] + U[:, None] * (s_[None] * w[:, None])[..., None] + ou[:, None] * (.030 * np.cos(s_ * 2.2 + 5 * t[:, None]))[..., None]).reshape(-1, 3); v.append(q); f.append(grid_f(n, m) + o); o += len(q); u.append(np.c_[np.repeat(t, m) * .98 + .01, (np.tile(s_ * .5 + .5, n) + (sd > 0)) / 2])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 19 + 3 * k) + .06 * np.sin(x * 43 + 1); n1 = noise3(np.c_[x.ravel() * 13 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(T_, T_); st_ = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(T_, T_); al = smooth(0, .42, b_) * smooth(1, .58, b_) * smooth(0, .10, x) * smooth(1., .62, x) * smooth(.40, .74, .72 * n1 + .28 * st_) * .50 * smooth(1., .45, x)
    c = ramp(['#d8ff7a', '#a6f79a', '#ffb0ea', '#ff8ad8', '#c9a0ff'], np.clip(x * .95 + .25 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8); return dict(name='glassmist', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'ring0'), color=Image.fromarray(np.dstack([im(c), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * .30)), rough=.9, blend=True, double=True)
# ============================================================ the picture for the atlas
def atlas():
    W_, S_ = 1024, 1024; y, x = np.mgrid[0:S_, 0:W_]; x = (x + .5) / W_; t = np.clip(((y + .5) / S_ - .01) / .98, 0, 1); C = np.zeros((S_, W_, 3)); E = np.zeros((S_, W_, 3)); L = lambda col: (lambda x0, x1: ((x >= x0) & (x < x1), np.clip(((x - x0) / (x1 - x0) - .04) / .92, 0, 1)))(*COL[col]); R = lambda cs, q: ramp(cs, q.ravel()).reshape(*q.shape, 3)
    n = noise3(np.c_[x.ravel() * 3, t.ravel() * 6, t.ravel() * 0], 5., 3).reshape(S_, W_)
    for col, cs in (('petal', ['#6a2cf0', '#d048e0', '#ff66c4', '#ff9cdc', '#ffc4f0', '#c8b0ff', '#8fc8ff']), ('bell', ['#ffe6b0', '#ff62ac', '#ff7cc8', '#ffb0e4', '#ffe0f6']), ('lip', ['#ffe0a0', '#f0308a', '#d01a86', '#ff7ac8']), ('calyx', ['#2a4bff', '#5a3cf0', '#a044ec', '#f060d0', '#ff9ce0', '#ffe6fa']), ('swirl', ['#f2ffb0', '#ff8fdc', '#e44fe0', '#b45cf6', '#c79cff', '#ffd6f6']), ('leaf', ['#0f6f74', '#1fa07c', '#4fd080', '#c4f79a'])):
        m, a = L(col); a = np.abs(a * 2 - 1); g = R(cs, np.clip(t * 1.02 + .10 * a * t + .08 * (n - .5), 0, 1)); fan = a / (.30 + .70 * smooth(0, .45, t)); v = np.abs(((fan * 4.5 + t * 1.3) % 1) - .5) * 2; vn = smooth(.88, .99, v) * smooth(.95, .55, t) * smooth(.0, .08, t) * (a < .93); mid = smooth(.050, .018, a) * smooth(1., .5, t); g = mix(g, X('#1a9a8a' if col == 'leaf' else '#d03ab8'), .50 * vn); g = mix(g, X('#fff6c8'), .85 * mid); rim = smooth(.90, .97, a); g = mix(g, X('#fff0fb'), .60 * rim); root = smooth(.16, .0, t)
        C[m] = g[m]; E[m] = (g * (.10 + .55 * root + .40 * mid + .10 * rim)[..., None])[m]
    m, r = L('vine'); g = R(['#12605e', '#158a78', '#26b87c', '#74e07a', '#dcf79a'], t); g = mix(g, X('#2c1a9c'), smooth(.34, .02, t)); rb = np.cos(r * TAU * 5 + 14 * t + 1.2 * np.sin(t * 31)); g = g * (.80 + .20 * rb + .10 * np.sin(t * 160 + 3 * np.sin(r * TAU)))[..., None]; g = mix(g, X('#8ff0b0'), .30 * smooth(.80, 1., rb) * smooth(.10, .40, t)); no = sum(np.exp(-((t - q) / .009) ** 2) for q in (.22, .37, .52, .67, .81)); g = mix(g, X('#a6f0a0'), .55 * np.clip(no, 0, 1)); C[m] = g[m]; E[m] = (g * (.08 + .22 * np.clip(no, 0, 1) + .30 * smooth(.8, 1, t))[..., None])[m]
    m, r = L('venom'); g = R(['#f3ff8a', '#d4fb4c', '#98ee3a', '#48d468', '#1fa08a', '#0f5a78'], t); hl = np.exp(-((r - .30) / .09) ** 2) * smooth(.75, .5, t); g = mix(g, V(1, 1, 1), .75 * hl); C[m] = g[m] * .80; E[m] = (g * (.55 - .35 * t)[..., None])[m]
    for col, cs in (('tad', ['#2fb8ff', '#8af0ff', '#f2ffff']), ('gold', ['#ff9a1e', '#ffd84a', '#fffbe0'])): m, r = L(col); g = R(cs, t); C[m] = g[m]; E[m] = g[m] * .95
    im = lambda q: Image.fromarray((srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)); return im(C), im(E)
def bloom(bn, bi, one, S):
    v, f, u = np.vstack(Mv), np.vstack(Mf), np.vstack(Mu); w = []
    for q in Mw:
        if isinstance(q, np.ndarray): w.append(Wt(q)); continue
        if isinstance(q, ByPlace): w.append(forge.skin(q.A, v[sum(len(z) for z in w):][:len(Mv[len(w)])].astype(float), len(bn), SIDE())); continue
        z = np.zeros((len(q[0][1]), len(bn)), np.float32)
        for k, x in q: z[:, bi[k]] += x
        w.append(z)
    n = kit.normals(v, f); c_, e_ = atlas(); print('bloom', len(f), 'tris', {k: int(((u[f[:, 0], 0] >= a_) & (u[f[:, 0], 0] < b_)).sum()) for k, (a_, b_) in COL.items()}); return dict(name='bloom', v=v, n=n, uv=u, f=f, w=np.vstack(w), color=c_, emit=e_, rough=.48, double=True)
# ============================================================ clear glass: the body and the nine drops
def glassbody(bn, bi, one, S):
    from skimage.measure import marching_cubes
    s = .0085; lo, hi = V(-.24, .06, -.40), V(.24, .66, .38); n = np.ceil((hi - lo) / s).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * s for i in range(3)], indexing='ij'), -1).reshape(-1, 3); o = field(GA, g).reshape(n); v, f, _, _ = marching_cubes(o, 0.); v = v * s + lo; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=5200, agg=3); v = v.astype(float); f = f.astype(np.int64)
    fs_ = field(ARR, v); keep = (fs_[f] > -.006).any(1); f = f[keep]; us = np.unique(f); rm = np.full(len(v), -1); rm[us] = np.arange(len(us)); v, f = v[us], rm[f]; n = unit3(grads(GA, v)); z = f[0]; f = f if np.cross(v[z[1]] - v[z[0]], v[z[2]] - v[z[0]]) @ n[z[0]] > 0 else f[:, ::-1]; S = 768
    mi, f2, uv = kit.unwrap(v, f, n, S); v, n = v[mi], n[mi]; O, MK = kit.raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), unit3(O[m][:, 3:6].astype(float)); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = field(ARR, P)
    near = smooth(.050, .0, d); up = P[:, 1]; col = mix(np.tile(X('#7fdcff'), (len(P), 1)), X('#2a6bff'), near); low = smooth(.05, -.75, N[:, 1]); col = mix(col, X('#ffd0f0'), .45 * low * (1 - near)); al = .22 + .60 * near ** 1.5 + .14 * low
    # reflections as on blown glass: a tall window on the shoulder side, a small one low on the other
    def win(c0, r1, r2, t0): q = P - V(*c0); return smooth(1.15, .55, np.hypot(((q[:, 0]) * np.cos(t0) + q[:, 1] * np.sin(t0)) / r1, (q[:, 1] * np.cos(t0) - q[:, 0] * np.sin(t0)) / r2)) * (P[:, 2] > -.02)
    hi_ = np.maximum.reduce([win((.084, .492, 0), .015, .034, -.60), .8 * win((.116, .430, 0), .008, .014, -.45), .7 * win((-.100, .445, 0), .010, .030, .5)]); sd = .7 * smooth(1.2, .5, np.hypot((P[:, 2] + .075) / .050, (P[:, 1] - .290) / .013)) * (A[:, 0] > .1) * .75; hi_ = np.maximum(hi_, sd); col = mix(col, V(1, 1, 1), hi_); al = np.clip(np.maximum(al, hi_ * .62), 0, .95); em = col * (.05 + .10 * low + .30 * hi_ + .10 * near)[:, None]
    def im(a): z = np.zeros((S, S, 3)); z[m] = a; return kit.bleed(z, MK)
    pic = lambda a: (srgb(im(a)).clip(0, 1) * 255 + .5).astype(np.uint8); W = Wt(v); print('glass', len(f2), 'tris'); return dict(name='glassbody', v=v, n=n, uv=uv, f=f2, w=W, color=Image.fromarray(np.dstack([pic(col), (im(np.repeat(al[:, None], 3, 1))[..., 0].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(pic(em)), rough=.05, blend=True, double=True)
def glassdrops(bn, bi, one, S):
    v, n, uv, f, w, o = [], [], [], [], [], 0; nt, ns = 12, 18; t, a = np.linspace(0, PI, nt), np.linspace(0, TAU, ns + 1); T_, A2 = np.meshgrid(t, a, indexing='ij'); g0 = grid_f(nt, ns + 1); nn = unit(V(.55, .12, .83)); X_ = unit(np.cross(V(0, 1, 0), nn)); Y_ = np.cross(nn, X_)
    for D, r, i in DROPS: u = (nn * np.cos(T_)[..., None] + (X_ * np.cos(A2)[..., None] + Y_ * np.sin(A2)[..., None]) * np.sin(T_)[..., None]).reshape(-1, 3); p = D + u * r * (1 + .10 * np.clip(-u[:, 1:2], 0, 1) ** 3); z = g0[ns * 6]; g = g0 if np.cross(p[z[1]] - p[z[0]], p[z[2]] - p[z[0]]) @ u[z[0]] > 0 else g0[:, ::-1]; v.append(p); n.append(u); uv.append(np.c_[((.5 + T_ / PI * .49 * np.cos(A2)).ravel() + (i == 0)) / 2, (.5 - T_ / PI * .49 * np.sin(A2)).ravel()]); f.append(g + o); o += len(p); w.append(one(len(p), f'orb{i}'))
    y, x = np.mgrid[0:256, 0:256] / 255. * 2 - 1; r = np.hypot(x, y) / .98; rim = smooth(.26, .52, r) * smooth(1., .62, r); hi = np.maximum(smooth(1.05, .85, np.hypot((x + .13) / .10, (y + .22) / .07)), .6 * smooth(1.05, .85, np.hypot((x - .17) / .045, (y - .20) / .035))); al = np.clip(.16 + .40 * rim + .8 * hi, 0, 1); cs, es = [], []
    for c0, c1 in (('#c8f6ff', '#6fd6ff'), ('#fff3c0', '#ffc23a')): col = mix(np.broadcast_to(X(c0), (256, 256, 3)), X(c1), rim); col = mix(col, V(1, 1, 1), hi); cs.append(np.dstack([srgb(col), al])); es.append(srgb(col * (.14 + .22 * rim + hi * .6)[..., None]))
    U8 = lambda q: (np.concatenate(q, 1).clip(0, 1) * 255 + .5).astype(np.uint8); return dict(name='glassdrop', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(U8(cs), 'RGBA'), emit=Image.fromarray(U8(es)), rough=.06, blend=True)
def glassglow(bn, bi, one, S):  # the clear part of the nectar: long threads of colour that follow the turn of the ribbons
    from skimage.measure import marching_cubes
    s = .0110; lo, hi = V(-.24, .06, -.40), V(.24, .66, .38); n = np.ceil((hi - lo) / s).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * s for i in range(3)], indexing='ij'), -1).reshape(-1, 3); o = (field(GA, g) + .020).reshape(n); v, f, _, _ = marching_cubes(o, 0.); v = v * s + lo; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=2600, agg=3); v = v.astype(float); f = f.astype(np.int64); n = unit3(grads(GA, v)); z = f[0]; f = f if np.cross(v[z[1]] - v[z[0]], v[z[2]] - v[z[0]]) @ n[z[0]] > 0 else f[:, ::-1]; S = 512
    mi, f2, uv = kit.unwrap(v, f, n, S); v, n = v[mi], n[mi]; O, MK = kit.raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), S); m = MK.astype(bool); P = O[m][:, :3].astype(float); d, j = cKDTree(QX).query(P); r = P - QX[j]; a = np.arctan2((r * QW[j]).sum(1), (r * QU[j]).sum(1)); t = j / 45.; k = np.cos(9. * noise3(P * V(1, 1.6, .7), 5., 2) + 9. * P[:, 1]); k2 = np.cos(16. * noise3(P * V(1, 1.8, .6) + 3, 6., 2)); al = np.clip(.02 + .20 * smooth(.35, 1., k) + .10 * smooth(.6, 1., k2), 0, .30) * lerp(1., .35, smooth(.12, .22, P[:, 2])); c = mix(np.tile(X('#ff7fd0'), (len(P), 1)), X('#ffe0f4'), smooth(.2, .95, k)); c = mix(c, X('#9a6aff'), .6 * smooth(.35, -.3, k))
    def im(q): z = np.zeros((S, S, 3)); z[m] = q; return kit.bleed(z, MK)
    pic = lambda q: (srgb(im(q)).clip(0, 1) * 255 + .5).astype(np.uint8); return dict(name='glassglow', v=v, n=n, uv=uv, f=f2, w=Wt(v), color=Image.fromarray(np.dstack([pic(c), (im(np.repeat(al[:, None], 3, 1))[..., 0].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(pic(c * .20)), rough=.5, blend=True, double=True)
K.extra = [bloom, glassglow, glassbody, glassdrops, glassmist, glasspud]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'glass': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ paint of the living part
INDG, COB, ELE, AQ, ICE, GOLD = [X(q) for q in ('#2a148c', '#1c34d8', '#2f7bff', '#54dcff', '#d6fcff', '#ff9ae4')]
onhead = lambda pts: push(K.hc + H * np.array([(x, .60, z + .22) for x, z in pts]), np.tile(V(0, 1, .55), (len(pts), 1)), ARR)[0]
def stroke(p, n=40): return np.array([bez([V(x, 0, z) for x, z in p], q) for q in np.linspace(0, 1, n)])[:, [0, 2]]
BROW = push(K.hc + H * np.array([(x, .75, z_) for x, z_ in catmull([(.070, .300, 0), (.078, .200, 0), (.090, .080, 0), (.100, -.060, 0), (.140, -.200, 0), (.210, -.310, 0)], 240)[:, :2]]), np.tile(V(0, 1, .30), (240, 1)), ARR)[0]
NOSE = push(K.hc + H * np.array([(0, .02 + .9 * np.cos(a), .18 + .9 * np.sin(a)) for a in np.linspace(-.35, 1.44, 320)]), np.array([(0, np.cos(a), np.sin(a)) for a in np.linspace(-.35, 1.44, 320)]), ARR)[0]
GUIDE = [(cKDTree(NOSE), .0042)]
TEAR = push([h(.62 * np.sin(rad(a)) * 1., y_, .10 + .62 * np.cos(rad(a))) for a, y_ in ((37, -.020), (50, -.012), (63, .002))], [(np.sin(rad(a)), 0, np.cos(rad(a))) for a in (37, 50, 63)], ARR)[0]
PK = cKDTree(np.array(PADS)); PR = np.array([.0270] * 4 + [.0285] * 5)
def islands():
    """Places for the dark islands of the coat: spread evenly, big on back and thighs, small on the face, none on eyes, lips, throat and feet."""
    rg = np.random.default_rng(6); P = rg.uniform((0, .08, -.62), (.42, .92, .44), (52000, 3)); P = P[np.abs(field(ARR, P)) < .09]
    for _ in range(9): P = P - grads(ARR, P) * field(ARR, P)[:, None]
    ok = np.abs(field(ARR, P)) < .002; P = P[ok]; g = unit3(grads(ARR, P)); q = K.hp(P); hd = (q[:, 2] > -.34) & (q[:, 1] > -.30); r = np.where(hd, np.interp(q[:, 2], [-.30, .02, .22, .36], [.030, .023, .0135, .0088]), np.where(P[:, 0] > .15, np.interp(P[:, 1], [.10, .22, .34], [.013, .021, .025]), .031)) * rg.choice([.52, .80, 1.05, 1.34], len(P), p=[.22, .28, .30, .20]) * rg.uniform(.92, 1.08, len(P))
    ok = (g[:, 1] > np.where(hd, -.35, -.45)) & (P[:, 1] > .105) & ((P[:, 0] > r * 1.12)); lidp = hd & (q[:, 1] > EC[1] + .10) & (np.linalg.norm(q - EC, axis=1) < .36); r = np.where(lidp, r * .42, r); ok &= ~hd | ((lidp | (np.linalg.norm(q - EC, axis=1) > .262 + .55 * r / H)) & ((P[:, 1] - K.my(P)) / H > .082 + 1.1 * r / H)); ok &= cKDTree(NOSE).query(P)[0] > r + .011; ok &= cKDTree(TEAR).query(P)[0] > r + .017; ok &= np.linalg.norm((q - NOS) * H, axis=1) > r + .015; ok &= ~(hd & (q[:, 0] < NOS[0] * 1.5) & (q[:, 1] < NOS[1] + .07) & (q[:, 2] > .1)); P, r, out = P[ok], r[ok], []
    for i in range(len(P)):
        if not out or (np.linalg.norm(P[out] - P[i], axis=1) > 1.15 * (r[out] + r[i]) + .0025).all(): out.append(i)
        if len(out) > 420: break
    print('islands', len(out)); return P[out], r[out]
ISL = []
def _skin(P, N):
    if not ISL: a_, b_ = islands(); ISL.extend([cKDTree(a_), b_])
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); hm = np.zeros(n); ro = np.full(n, .40); big = noise3(P, 3.4, 3) - .5; hd = smooth(-.42, -.25, q[:, 2]) * smooth(-.36, -.26, q[:, 1])
    y = P[:, 1] + .05 * big; body = ramp([ICE, AQ, ELE, COB, INDG], np.clip((y - .015) / .46, 0, 1) ** .72); c = body
    fc = ramp([AQ, ELE, COB, INDG], np.clip((q[:, 1] + .22 + .10 * big + .16 * smooth(.35, -.35, q[:, 2])) / .56, 0, 1)); c = mix(c, fc, hd); c = mix(c, X('#5a2fe0'), .45 * smooth(.45, .85, N[:, 1] + .5 * big) * (1 - .4 * hd)); em += c * (.05 + .16 * smooth(.20, .03, P[:, 1]))[:, None] * (1 - hd)[:, None]
    # the glaze is thin where it ends: light from the nectar comes through
    g = field(GA, P); th = smooth(.022, .004, g) * (1 - hd) * (P[:, 1] > .2) * (A[:, 0] < .22) * (P[:, 2] > -.27); c = mix(c, X('#5fc8ff'), .55 * th * smooth(.45, -.2, N[:, 1])); em += X('#4aa8ff') * (.16 * th * smooth(.4, -.3, N[:, 1]))[:, None]; ch = smooth(-.12, -.21, q[:, 1]) * smooth(-.30, -.24, q[:, 1]) * smooth(-.12, .06, q[:, 2]); c = mix(c, X('#b9a8ff'), .60 * ch); em += X('#ff9ad0') * (.20 * ch)[:, None]
    bl = np.exp(-(np.linalg.norm((Q - V(.300, -.010, .230)) / V(.13, .085, .13), axis=1)) ** 2.2) * hd; c = mix(c, X('#ff7fd0'), .42 * bl); em += X('#ff6fb8') * (.10 * bl)[:, None]
    # living skin: veins of a petal fan out from the nose over the head and run down the limbs, between them fine pores
    fa = np.arctan2(Q[:, 0] + .05 * (noise3(P, 6., 3) - .5), .62 - q[:, 2]); vh = np.abs((fa * 6.2 + .5) % 1 - .5) * 2; vh = smooth(.22, .02, vh) * smooth(-.10, .20, q[:, 1]) * smooth(.62, .30, q[:, 2]) * hd; nv = np.abs(noise3(P * V(1, .5, .5) + 9., 9., 3) - .5); vb = smooth(.040, .0, nv) * (1 - hd); vv = np.maximum(vh, .8 * vb)
    c = mix(c, mix(c * 1.12, X('#9a7cff'), .50), .16 * vv); po = noise3(P, 170., 3); hm += .00042 * (po - .5) + .00030 * (noise3(P, 60., 2) - .5); c = c * (1 + .16 * (po - .5))[:, None]; ro += .14 * (po - .5)
    li = np.exp(-(np.linalg.norm((P - V(0, .34, .20)) / V(.30, .20, .24), axis=1)) ** 2) * smooth(.0, .5, -N[:, 2] * .2 + .3 + .5 * np.abs(N[:, 0])); em += X('#ff7ae0') * (.13 * li)[:, None]; em += X('#b8ff5a') * (.10 * smooth(.16, .02, P[:, 1]) * smooth(.2, -.5, N[:, 1]))[:, None]
    # the coat of a poison frog: dark violet islands with a light shore, a little raised and wetter than the rest
    fc_ = smooth(-.10, .22, q[:, 2]) * hd; amp = lerp(.0165, .0062, fc_)[:, None]; f_ = lerp(24., 46., fc_ > .5); Aw = A + amp * 2 * np.c_[[noise3(P * f_[:, None] + o_, 1., 2) - .5 for o_ in (3., 17., 31.)]].T; d, j = ISL[0].query(Aw, k=6, workers=-1); m_ = -.16 * np.log(np.exp(-d / ISL[1][j] / .16).sum(1)); il = smooth(1.03, .93, m_); sh = np.exp(-((m_ - 1.10) / .075) ** 2); c = mix(c, mix(X('#1c0a5e'), X('#35129a'), smooth(.0, .95, m_)), .92 * il); em = em * (1 - .8 * il)[:, None]; c = mix(c, mix(X('#7fe0ff'), X('#b79cff'), smooth(.25, .60, P[:, 1])), .72 * sh); hm += .0012 * smooth(1.05, .80, m_); ro = lerp(ro, .24, il)
    # lids are skin: fine grain, a wetness that is never even, two soft folds under the eye
    er_ = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - EC, axis=1); br_ = smooth(.40, .27, er_) * hd; g1, g2 = noise3(P, 105., 2) - .5, noise3(P, 34., 3) - .5; hm += .0011 * g1 * (.35 + .65 * br_) * hd; c = c * (1 + (.34 * g1 + .30 * g2) * br_)[:, None]; ro = lerp(ro, np.clip(.46 + .75 * g2 + .3 * g1, .24, .72), br_ * .85)
    fo_ = sum(k_ * np.exp(-((er_ - r_ - .020 * g2) / .0050) ** 2) for r_, k_ in ((.240, 1.), (.268, .7), (.292, .4))) * hd * smooth(.04, -.10, q[:, 1] - EC[1]); hm -= .0017 * fo_; c = c * (1 - .34 * fo_)[:, None]
    # goldwork of light: honey guides on the face, nectar veins down the limbs
    gd = np.zeros(n)
    for T_, w in GUIDE: d, j = T_.query(A, workers=-1); t = j / (T_.n - 1.); gd = np.maximum(gd, smooth(1.12, .88, d / (w * (np.sin(PI * np.clip(t * .80 + .20, 0, 1)) ** .5 * lerp(1., .45, t) + .02))))
    ex, ey, ez = (Q - EC).T; er = np.linalg.norm(Q - EC, axis=1); an = np.degrees(np.arctan2(Q[:, 1] - .17, Q[:, 2] - .16))
    for p0, r in zip(TEAR, (.0074, .0060, .0046)): dd = A - p0; yy = dd[:, 1] / r; w = np.where(yy > 0, np.clip(1 - yy / 2.4, 0, 1) ** .8, np.sqrt(np.clip(1 - yy * yy, 0, 1))); lat = np.hypot(dd[:, 0], dd[:, 2]) / r; gd = np.maximum(gd, smooth(1.1, .85, lat / (w + 1e-3)) * (yy > -1) * (yy < 2.4) * (lat < 3))
    gc = mix(GOLD, X('#ffe8fb'), .30) * .92; c = mix(c, gc, gd); em += np.asarray(gc) * (.20 * gd)[:, None]; hm += .0012 * gd
    # toes: drops of light, bright at the bottom where the light gathers
    D, j = PK.query(A, workers=-1); r = D / PR[j]; tb = smooth(1.45, 1.05, r); o = (A - np.array(PADS)[j]) / PR[j][:, None]; tc = ramp(['#ffffff', '#a8f6ff', '#4fd0ff', '#2f8cff'], np.clip(.42 + .50 * o[:, 1] + .10 * o[:, 2], 0, 1)); g9 = noise3(P, 230., 2) - .5; rl = np.sin(o[:, 1] * 21 + 3 * g9) * smooth(.75, .2, np.abs(o[:, 1])); tc = tc * (1 + .13 * rl + .24 * g9)[:, None]; c = mix(c, tc, tb); em = em * (1 - tb)[:, None] + tc * (tb * (.16 + .26 * smooth(.3, -.8, o[:, 1])))[:, None]; ro = lerp(ro, .66 + .2 * g9, tb); hm += (.0007 * rl + .0005 * g9) * tb
    # eye socket, lip, nostril
    so = smooth(.262, .205, er) * hd; c = mix(c, X('#1a1070'), .70 * so * smooth(.42, .05, Q[:, 1] - EC[1] + .12)); lipz = (P[:, 1] - K.my(P)) / H; fr = smooth(.0, .06, q[:, 2]) * (q[:, 2] < K.mz[1]) * hd; lw = lerp(1., .55, smooth(.18, .40, Q[:, 0])); fr = fr * smooth(.135, .185, q[:, 2]); lp = np.exp(-((np.abs(lipz) - .021) / .012) ** 2) * fr; c = mix(c, X('#a88cff'), .42 * lp); hm += .0022 * lp; ro = lerp(ro, .34, .8 * lp); c = mix(c, X('#3a1a86'), smooth(.0135, .0050, np.abs(lipz) / lw) * fr); no = np.linalg.norm((Q - NOS) / V(.017, .013, .017), axis=1); c = mix(c, X('#140a48'), smooth(1.25, .75, no)); hm -= .003 * smooth(1.2, .6, no)
    g8 = noise3(P, 88., 2) - .5; damp = smooth(.60, .72, noise3(P + 21., 19., 3)); dry = (1 - tb) * (1 - .75 * damp); ro = np.clip(ro + (.36 - .14 * il) * dry + .16 * g8 * (1 - tb), .08, .95); hm += .0009 * g8 * (1 - tb); c = c * (1 + .16 * g8 * (1 - tb))[:, None]; return c, hm, ro, em
NOS = (push([h(.060, .062, .95)], [(0, .1, 1)], ARR)[0][0] - K.hc) / H
K._skin = _skin; K._hard = lambda k, P, sv, N, ed: (np.ones((len(P), 3)), np.zeros(len(P)), np.full(len(P), .4), np.zeros((len(P), 3)))
# ============================================================ the eye: a sunrise iris with an orchid for a pupil
from eyes import alive; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k):
    ix, iy, ir = k['iris']; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .085}); a_ = c[..., 3]; ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); X_, Y_ = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X_, Y_); an = np.arctan2(X_, Y_); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
    g = R(['#fff0fc', '#ffc4f0', '#ff84d8', '#e04cd8', '#8a2ae0', '#2a1288'], (r - .36) / .66); ray = .5 + .5 * np.cos(an * 34 + 2 * np.sin(an * 5)); g = g * (1 - .16 * ray * smooth(.45, .62, r))[..., None]
    pet = .335 + .185 * np.abs(np.cos(an * 2.5)) ** .85 * (1 + .10 * np.cos(2 * an + PI)); pu = r / pet; g = mix(g, X('#ffe9f8'), .62 * smooth(1.26, 1.06, pu)); g = mix(g, X(k['pupil']), smooth(1.05, .97, pu)); g = mix(g, X('#3a1a86'), .60 * smooth(.95, .35, pu) * smooth(-.45, .55, -Y_))
    soft = .30 * smooth(1.25, .55, np.abs(r - .70) / .13) * smooth(.75, .2, np.abs(np.arctan2(Y_, X_) + 2.15)); em = g * .22; q = mix(c[..., :3], g, ins); return alive(np.dstack([q, a_]), em * ins[..., None], x, y, iris=(ix, iy, ir), calm=1, light=(-.33, .20), edge=.085, glint=.6)
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):  # the drawn eye lies exactly on the ball of the eye, so that lids cut it with a clean line
    p = _ey(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0022); p['rough'] = .85; return p
K._eyes = _eyes
K.pose = dict(chest=[-.03, .08, 0], head=[-.08, .20, .07], jaw=[-.028, 0, 0])
from wonder import wonder
wonder(K, ends=[lambda A, N, q, P: (smooth(-.58, -.98, P[:, 2]),)], into='petals', trace='blossoms', power=(0., 1.115, -.045), reach=.50, colors=['#2a148c', '#d048e0', '#ffc4f0'])  # the long cape comes loose at its tips; where it walks, flowers open. The glass belly is a real window already
K.save(res=.0052, tris=52000, head_tex=1.6)
