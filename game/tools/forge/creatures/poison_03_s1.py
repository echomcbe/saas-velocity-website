"""POISON 3, stage 1. ORCHIDROP, the tadpole that has just climbed out. One idea: it takes its rain along. It hatched in an orchid full of rain, and because it cannot do without it yet, it wears one drop of it as a hat.
Almost all of it is head. Two back legs are already there and surprise it every time; behind them hangs the tail that it has not lost yet, a frilled petal with the veins of the orchid it was born in.
In the hat swims one small light. That is the whole of its magic, and it is careful not to nod.
The marks of the family: the drop of rain, and pupils like orchids."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit, hero, forge, struct
from PIL import Image
from plans import *
X = hexc; rad = np.radians; PI = np.pi; TAU = 2 * PI
GLOW = '#8a4a9a'
K = Beast('poison_03_s1'); b = K.b; B = b.bone; K.alive = .03; K.shade = (.42, .46, .86)
K.H = H = .475; K.hc = V(0, .270, .060); K.S, K.L = .26, .30; h = K.h; e, c = K._e, K._c
for n_, p_, at_ in (('root', None, (0, 0, 0)), ('hips', 'root', (0, .170, -.130)), ('spine', 'hips', (0, .185, -.070)), ('chest', 'spine', (0, .200, -.020)), ('head', 'chest', (0, .215, .010)), ('jaw', 'head', (0, .200, .040))): B(n_, p_, at_)
TA = [V(0, .185, -.190), V(0, .190, -.320), V(0, .235, -.450), V(0, .330, -.555), V(0, .450, -.600), V(0, .560, -.575)]; K.nk = [K.hc]; K.nb = V(0, .22, .0); K.tail = TA
for i in range(5): B(f'tail{i}', f'tail{i - 1}' if i else 'hips', TA[i])
# ============================================================ the glass: throat, chest and belly
G = Body()
for q in b.bones: G.bone(*q)
G.ell('hips', (0, .185, -.090), (.128, .110, .150), .07); GA = G.arrays()
def push(P, D, A):
    """Moves points that lie outside down to the skin along -D."""
    P = np.array(P, float); D = unit3(np.array(D, float))
    for _ in range(40): P = P - D * field(A, P)[:, None] * .9
    return P, unit3(grads(A, P))
# ============================================================ the little that is not head
b.ell('hips', (0, .185, -.090), (.128, .108, .150), .07); TC = catmull(TA, 26); TR = np.interp(np.linspace(0, 1, 26), [0, .25, .6, 1], [.082, .052, .026, .007])
for i in range(25): b.cap(f'tail{min(int(i / 5), 4)}', TC[i], TC[i + 1], TR[i], TR[i + 1], .05 if i < 4 else .02)
# ============================================================ head: one clear shape, a drop lying on its side, with two domes
e('head', (0, .050, -.01), (.420, .262, .390), .09); b.slab('head', h(0, .016, .10), h(0, -.030, .318), .315 * H, .188 * H, V(0, 1, .32), .62, .07); e('jaw', (0, -.118, .075), (.365, .112, .330), .05); b.slab('jaw', h(0, -.112, .10), h(0, -.098, .285), .275 * H, .195 * H, V(0, 1, 0), .40, .05)
EC = V(.272, .165, .150); e('head', tuple(EC), (.205, .205, .205), .05); c('head', (.150, .100, .30), (.060, .030, .385), .050, .034, .06)
e('jaw', (0, -.205, .135), (.250, .090, .225), .07)  # the pouch of the throat
K.mouth(-.125, .15, .52, .0068, .30, 2., bow=-.090)
EYES['orchid'] = [(-.96, -.10), (-.80, .34), (-.36, .66), (.16, .74), (.62, .60), (.92, .26), (.96, -.14), (.74, -.54), (.24, -.78), (-.34, -.76), (-.78, -.48)]
K.look('orchid', at=(.312, .170, .236), look=(.62, .10, .78), size=.202, top='#7a1fa8', low='#ffd76a', glow=.2, slit=.5, tall=.5, tilt=-9, lid=0, iris=(-.12, -.04, .96), pupil='#170a2c', lash='#1a1048')
_d = K.dec[-1]; _D = K.b.arrays(); ECW, ERW = h(*EC), .205 * H; _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1  # lids: two soft folds above, a thin seam below; the lid hangs clearly over the eye
def lidrow(pts, up, r, out, n=17, k=.014):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.45 + .55 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(_S[:_i], .05, .020, .006, k=.012); lidrow(_S[:_i] * V(1.02, 1.04), .18, .030, -.014, k=.04); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.050, .014, .002, k=.028)
# ============================================================ arms, legs, toes
PADS, PAX = [], []
def digit(q, a, d, l, r, pad, arc=.016):
    d = unit(V(*d)); m = a + d * l * .52 + V(0, arc, 0); b_ = a + d * l; b_ = V(b_[0], pad * .92, b_[2]); b.cap(q, a, m, r * 1.12, r * .82, .014); b.cap(q, m, b_, r * .82, r * .55, .006); b.ell(q, b_, (pad, pad * .94, pad), .007); PADS.append(b_); PAX.append((a, m, b_))
L_ = [V(.080, .150, -.105), V(.215, .190, -.015), V(.172, .046, -.135), V(.232, .028, -.035)]; K.pair('ba', 'hips', L_[0]); K.pair('bb', 'ba', L_[1]); K.pair('bc', 'bb', L_[2]); K.pair('bd', 'bc', L_[3])
m = lerp(L_[0], L_[1], .46) + V(.004, .008, -.004); b.cap('baR', L_[0], m, .056, .056, .04); b.cap('baR', m, L_[1], .056, .032, .02); m = lerp(L_[1], L_[2], .34) + V(.010, .003, .0); b.cap('bbR', L_[1], m, .030, .038, .010); b.cap('bbR', m, L_[2], .038, .020, .015); b.cap('bcR', L_[2], L_[3], .022, .020, .010); b.ell('bdR', L_[3], (.026, .019, .028), .015)
for an, l in ((-18, .060), (14, .082), (46, .078), (78, .060)): digit('bdR', L_[3] + V(np.sin(rad(an)) * .015, -.008, np.cos(rad(an)) * .016), (np.sin(rad(an)), 0, np.cos(rad(an))), l, .0098, .0205, .010)
K.fr = K.bk = L_
K.freeze(); ARR = b.arrays()
# ============================================================ bones of everything that floats or flows
NV = 1; HT = push([V(0, .8, .055)], [(0, 1, 0)], ARR)[0][0]; HR = .118; HAT = HT + V(.012, HR * .66, -.004); VE = [HAT]; B('orb0', 'head', HT)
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
only = lambda n: (lambda t: [(n, np.ones_like(t))])
tw = chainw([f'tail{i}' for i in range(5)], np.linspace(.06, .86, 5))
FT = catmull([V(0, .235, -.200), V(0, .275, -.330), V(0, .350, -.440), V(0, .460, -.505), V(0, .600, -.500), V(0, .735, -.430)], 40); petal(FT, .105, (1, 0, 0), 'petal', tw, .10, .10, 3.4, (.86, .62, .34), 13, 40)  # the tail: one long frilled petal above the line of the back ...
FB = catmull([V(0, .160, -.215), V(0, .130, -.340), V(0, .160, -.480), V(0, .260, -.620), V(0, .390, -.690)], 30); petal(FB, .066, (1, 0, 0), 'petal', tw, .10, .10, 2.6, (.80, .62, .30), 11, 30, False, 1.3)  # ... and a smaller one below
for q in (1, -1): petal([V(.03 * q, .27, -.18), V(.085 * q, .30, -.27), V(.150 * q, .28, -.37), V(.205 * q, .32, -.45)], .036, (.5 * q, .8, .2), 'petal', only('hips'), .30, .08, 1.5, (.72, .66, .34), 9, 14, False, 1. + q)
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
# ------------------------------------------------------------ the hat: one drop of rain, and in it swims a light
RNG = np.random.default_rng(3); DROPS, LIPS = [(HAT, HR, 1)], []; q = HAT + V(.012, -.020, .010); s_ = unit(V(.8, .1, .3)); bead(q + s_ * .026, .030, 'tad', 'orb0', .55, 1., 9, 12); th = np.linspace(0, 1, 15); tube(q + s_ * .020 + (-s_[None] * (np.sin(th * 2.6) * .056)[:, None] + V(0, 1, 0)[None] * ((1 - np.cos(th * 3.2)) * .024 - .020 * th)[:, None] - V(.2, 0, .8)[None] * (.022 * th)[:, None]), np.linspace(.018, .002, 15), 'tad', 0, 1, only('orb0'), 6, (.6, .05))
for k in range(9): a = RNG.uniform(0, TAU); rr = HR * RNG.uniform(.35, .78); bead(HAT + V(np.sin(a) * rr, HR * RNG.uniform(-.45, .35), np.cos(a) * rr), RNG.uniform(.003, .0075), 'venom', 'orb0', 0., .5, 5, 7)
for k in range(5): a = k * TAU / 5 + .3; o_ = V(np.sin(a), 0, np.cos(a)); petal([HT + o_ * .012 - V(0, .004, 0), HT + o_ * .062 + V(0, .004, 0), HT + o_ * .108 + V(0, .010, 0), HT + o_ * .150 + V(0, .034, 0)], .040, (0, 1, 0), 'bell', only('orb0'), -.20, .06, 1.2, (.72, .60, .34), 9, 11, seed=k)  # the hat sits in a small saucer of petals
Wt = lambda P: forge.skin(GA, np.asarray(P, float), len(b.bones), np.array([[i, i] for i in range(len(b.bones))]))
# ============================================================ Orchid Rain: glowing drops fall out of the lanterns, big near the flower, small below, each on its own; where one lands, a ring runs out
B('perch', 'root', [0, 0, 0]); PUD, RR_ = [], np.random.default_rng(8)
def drop(p, r, wn, st=1.12, n=7, m=7): bead(p, r, 'venom', wn, .0, .62, n, m, (1, st, 1)); v = Mv[-1]; k = np.clip((v[:, 1] - p[1]) / (r * st), 0, 1); v[:, [0, 2]] = p[[0, 2]] + (v[:, [0, 2]] - p[[0, 2]]) * (1 - .30 * k ** 1.5)[:, None]
for k, (x, y, z) in enumerate(((.105, .47, .085), (.128, .35, .115), (.120, .22, .130))): drop(V(x, y, z), .0105 - .0016 * k, 'orb0', 1.25)  # it spills a little
PUD += [(V(.135, 0, .150), .060, 11), (V(-.30, 0, .24), .034, 12)]
def glasspud(bn, bi, one, S):  # flat mirrors of nectar with a soft edge; a ring runs out in each
    v, f, u, o_ = [], [], [], 0
    for c0, R_, sd in PUD:
        m, g = 30, 8; a = np.arange(m + 1) / m * TAU; r = np.linspace(.0, 1., g); ed = 1 + .09 * np.cos(2 * a + sd) + .06 * np.cos(3 * a + 2 * sd) + .025 * np.cos(5 * a - sd); y = .0016 + .0028 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3); z = grid_f(g, m + 1); e = q[z[len(z) // 2]]; z = z if np.cross(e[1] - e[0], e[2] - e[0])[1] > 0 else z[:, ::-1]; v.append(q); f.append(z + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3))))); c = ramp(['#f2ff9a', '#b8f24a', '#63d85a', '#2fb890'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, X('#fbffd8'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.66 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
for c0, R_, sd in PUD:
    for k in range(4): a_ = sd + k * TAU / 4; drop(c0 + V(np.sin(a_) * R_ * .20, .020 + .016 * ((k * 3) % 4), np.cos(a_) * R_ * .20), .0044 + .0014 * (k % 2), 'perch', 1.2, 6, 6)
for x, z_, L_, sg in ((-.38, .10, .095, 1), (.42, -.10, .075, -1)):  # strange sprouts curl up beside them
    t = np.linspace(0, 1, 40); fi = PI / 2 + sg * TAU * 1.35 * np.clip((t - .30) / .70, 0, 1) ** 1.5; dx = np.cumsum(np.c_[np.cos(fi), np.sin(fi)] * (L_ * 2.6 / 40 * (1 - .78 * t))[:, None], 0); C = V(x, -.004, z_) + np.c_[dx[:, 0] * .83, dx[:, 1], -dx[:, 0] * .56]; tube(C, L_ * np.interp(t, [0, .2, .9, 1], [.075, .055, .030, .042]), 'vine', 0, 1, only('perch'), 6, (.25, 1.)); q = C[9]
    for s2 in (1, -1): d_ = unit(V(.8 * s2, .55, -.45 * s2)); petal([q, q + d_ * L_ * .28 + V(0, .006, 0), q + d_ * L_ * .52, q + d_ * L_ * .68 - V(0, .006, 0)], L_ * .15, (0, 1, .4), 'leaf', only('perch'), .25, .03, 1., (.70, .62, .30), 5, 8)
B('ring0', 'chest', V(0, .20, -.02))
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
    v, n, uv, f, w, o = [], [], [], [], [], 0; nt, ns = 26, 40; t, a = np.linspace(0, PI, nt), np.linspace(0, TAU, ns + 1); T_, A2 = np.meshgrid(t, a, indexing='ij'); g0 = grid_f(nt, ns + 1); nn = unit(V(.55, .12, .83)); X_ = unit(np.cross(V(0, 1, 0), nn)); Y_ = np.cross(nn, X_)
    for D, r, i in DROPS: u = (nn * np.cos(T_)[..., None] + (X_ * np.cos(A2)[..., None] + Y_ * np.sin(A2)[..., None]) * np.sin(T_)[..., None]).reshape(-1, 3); p = D + u * r * V(1, .92, 1); p[:, 1] += r * .62 * np.clip(u[:, 1], 0, 1) ** 5; p[:, [0, 2]] = D[[0, 2]] + (p[:, [0, 2]] - D[[0, 2]]) * (1 - .55 * np.clip(u[:, 1:2], 0, 1) ** 4); p[:, 1] = np.maximum(p[:, 1], D[1] - r * .70 + .10 * r * u[:, 1]); z = g0[ns * 6]; g = g0 if np.cross(p[z[1]] - p[z[0]], p[z[2]] - p[z[0]]) @ u[z[0]] > 0 else g0[:, ::-1]; v.append(p); n.append(u); uv.append(np.c_[((.5 + T_ / PI * .49 * np.cos(A2)).ravel() + (i == 0)) / 2, (.5 - T_ / PI * .49 * np.sin(A2)).ravel()]); f.append(g + o); o += len(p); w.append(one(len(p), f'orb{i}'))
    y, x = np.mgrid[0:256, 0:256] / 255. * 2 - 1; r = np.hypot(x, y) / .98; rim = smooth(.26, .52, r) * smooth(1., .62, r); hi = np.maximum(smooth(1.05, .85, np.hypot((x + .13) / .10, (y + .22) / .07)), .6 * smooth(1.05, .85, np.hypot((x - .17) / .045, (y - .20) / .035))); al = np.clip(.16 + .40 * rim + .8 * hi, 0, 1); cs, es = [], []
    for c0, c1 in (('#c8f6ff', '#6fd6ff'), ('#fff3c0', '#ffc23a')): col = mix(np.broadcast_to(X(c0), (256, 256, 3)), X(c1), rim); col = mix(col, V(1, 1, 1), hi); cs.append(np.dstack([srgb(col), al])); es.append(srgb(col * (.14 + .22 * rim + hi * .6)[..., None]))
    U8 = lambda q: (np.concatenate(q, 1).clip(0, 1) * 255 + .5).astype(np.uint8); return dict(name='glassdrop', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(U8(cs), 'RGBA'), emit=Image.fromarray(U8(es)), rough=.06, blend=True)
def glassglow(bn, bi, one, S):  # the clear part of the nectar: long threads of colour that follow the turn of the ribbons
    from skimage.measure import marching_cubes
    s = .0110; lo, hi = V(-.24, .06, -.40), V(.24, .66, .38); n = np.ceil((hi - lo) / s).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * s for i in range(3)], indexing='ij'), -1).reshape(-1, 3); o = (field(GA, g) + .020).reshape(n); v, f, _, _ = marching_cubes(o, 0.); v = v * s + lo; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=2600, agg=3); v = v.astype(float); f = f.astype(np.int64); n = unit3(grads(GA, v)); z = f[0]; f = f if np.cross(v[z[1]] - v[z[0]], v[z[2]] - v[z[0]]) @ n[z[0]] > 0 else f[:, ::-1]; S = 512
    mi, f2, uv = kit.unwrap(v, f, n, S); v, n = v[mi], n[mi]; O, MK = kit.raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), S); m = MK.astype(bool); P = O[m][:, :3].astype(float); d, j = cKDTree(QX).query(P); r = P - QX[j]; a = np.arctan2((r * QW[j]).sum(1), (r * QU[j]).sum(1)); t = j / 45.; k = np.cos(9. * noise3(P * V(1, 1.6, .7), 5., 2) + 9. * P[:, 1]); k2 = np.cos(16. * noise3(P * V(1, 1.8, .6) + 3, 6., 2)); al = np.clip(.02 + .20 * smooth(.35, 1., k) + .10 * smooth(.6, 1., k2), 0, .30) * lerp(1., .35, smooth(.12, .22, P[:, 2])); c = mix(np.tile(X('#ff7fd0'), (len(P), 1)), X('#ffe0f4'), smooth(.2, .95, k)); c = mix(c, X('#9a6aff'), .6 * smooth(.35, -.3, k))
    def im(q): z = np.zeros((S, S, 3)); z[m] = q; return kit.bleed(z, MK)
    pic = lambda q: (srgb(im(q)).clip(0, 1) * 255 + .5).astype(np.uint8); return dict(name='glassglow', v=v, n=n, uv=uv, f=f2, w=Wt(v), color=Image.fromarray(np.dstack([pic(c), (im(np.repeat(al[:, None], 3, 1))[..., 0].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(pic(c * .20)), rough=.5, blend=True, double=True)
K.extra = [bloom, glassdrops, glasspud]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'glass': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ paint of the living part
INDG, COB, ELE, AQ, ICE, GOLD = [X(q) for q in ('#2f3cd0', '#2f6cf4', '#4aa0ff', '#7fe6ff', '#e2fdff', '#ff9ae4')]
onhead = lambda pts: push(K.hc + H * np.array([(x, .60, z + .22) for x, z in pts]), np.tile(V(0, 1, .55), (len(pts), 1)), ARR)[0]
def stroke(p, n=40): return np.array([bez([V(x, 0, z) for x, z in p], q) for q in np.linspace(0, 1, n)])[:, [0, 2]]
BROW = push(K.hc + H * np.array([(x, .75, z_) for x, z_ in catmull([(.070, .300, 0), (.078, .200, 0), (.090, .080, 0), (.100, -.060, 0), (.140, -.200, 0), (.210, -.310, 0)], 240)[:, :2]]), np.tile(V(0, 1, .30), (240, 1)), ARR)[0]
NOSE = push(K.hc + H * np.array([(0, .02 + .9 * np.cos(a), .18 + .9 * np.sin(a)) for a in np.linspace(-.35, 1.44, 320)]), np.array([(0, np.cos(a), np.sin(a)) for a in np.linspace(-.35, 1.44, 320)]), ARR)[0]
GUIDE = [(cKDTree(NOSE), .0042)]
TEAR = push([h(.62 * np.sin(rad(a)) * 1., y_, .10 + .62 * np.cos(rad(a))) for a, y_ in ((37, -.020), (50, -.012), (63, .002))], [(np.sin(rad(a)), 0, np.cos(rad(a))) for a in (37, 50, 63)], ARR)[0]
PK = cKDTree(np.array(PADS)); PR = np.array([.0205] * 4)
def islands():
    """Places for the dark islands of the coat: spread evenly, big on back and thighs, small on the face, none on eyes, lips, throat and feet."""
    rg = np.random.default_rng(6); P = rg.uniform((0, .08, -.62), (.42, .92, .44), (52000, 3)); P = P[np.abs(field(ARR, P)) < .09]
    for _ in range(9): P = P - grads(ARR, P) * field(ARR, P)[:, None]
    ok = np.abs(field(ARR, P)) < .002; P = P[ok]; g = unit3(grads(ARR, P)); q = K.hp(P); hd = (q[:, 2] > -.34) & (q[:, 1] > -.30); r = np.where(hd, np.interp(q[:, 2], [-.30, .02, .22, .36], [.030, .023, .0135, .0088]), np.where(P[:, 0] > .15, np.interp(P[:, 1], [.10, .22, .34], [.013, .021, .025]), .031)) * rg.choice([.34, .50, .72], len(P), p=[.35, .40, .25]) * rg.uniform(.92, 1.08, len(P))
    ok = (g[:, 1] > np.where(hd, -.35, -.45)) & (P[:, 1] > .105) & ((P[:, 0] > r * 1.12)); lidp = hd & (q[:, 1] > EC[1] + .10) & (np.linalg.norm(q - EC, axis=1) < .36); r = np.where(lidp, r * .42, r); ok &= ~hd | ((lidp | (np.linalg.norm(q - EC, axis=1) > .262 + .55 * r / H)) & ((P[:, 1] - K.my(P)) / H > .082 + 1.1 * r / H)); ok &= cKDTree(NOSE).query(P)[0] > r + .011; ok &= cKDTree(TEAR).query(P)[0] > r + .017; ok &= np.linalg.norm((q - NOS) * H, axis=1) > r + .015; ok &= ~(hd & (q[:, 0] < NOS[0] * 1.5) & (q[:, 1] < NOS[1] + .07) & (q[:, 2] > .1)); P, r, out = P[ok], r[ok], []
    for i in range(len(P)):
        if not out or (np.linalg.norm(P[out] - P[i], axis=1) > 1.9 * (r[out] + r[i]) + .006).all(): out.append(i)
        if len(out) > 420: break
    print('islands', len(out)); return P[out], r[out]
ISL = []
def _skin(P, N):
    if not ISL: a_, b_ = islands(); ISL.extend([cKDTree(a_), b_])
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); hm = np.zeros(n); ro = np.full(n, .40); big = noise3(P, 3.4, 3) - .5; hd = smooth(-.42, -.25, q[:, 2]) * smooth(-.36, -.26, q[:, 1])
    y = P[:, 1] + .05 * big; body = ramp([ICE, AQ, ELE, COB, INDG], np.clip((y - .015) / .34, 0, 1) ** .72); c = body
    fc = ramp([AQ, ELE, COB, INDG], np.clip((q[:, 1] + .22 + .10 * big + .16 * smooth(.35, -.35, q[:, 2])) / .56, 0, 1)); c = mix(c, fc, hd); c = mix(c, X('#5a2fe0'), .45 * smooth(.45, .85, N[:, 1] + .5 * big) * (1 - .4 * hd)); em += c * (.05 + .16 * smooth(.20, .03, P[:, 1]))[:, None] * (1 - hd)[:, None]
    # the glaze is thin where it ends: light from the nectar comes through
    g = field(GA, P); th = smooth(.022, .004, g) * (1 - hd) * (P[:, 1] > .2) * (A[:, 0] < .22) * (P[:, 2] > -.27); c = mix(c, X('#5fc8ff'), .55 * th * smooth(.45, -.2, N[:, 1])); em += X('#4aa8ff') * (.16 * th * smooth(.4, -.3, N[:, 1]))[:, None]; ch = smooth(-.12, -.21, q[:, 1]) * smooth(-.30, -.24, q[:, 1]) * smooth(-.12, .06, q[:, 2]); c = mix(c, X('#b9a8ff'), .60 * ch); em += X('#ff9ad0') * (.20 * ch)[:, None]
    bl = np.exp(-(np.linalg.norm((Q - V(.300, -.010, .230)) / V(.13, .085, .13), axis=1)) ** 2.2) * hd; c = mix(c, X('#ff7fd0'), .42 * bl); em += X('#ff6fb8') * (.10 * bl)[:, None]
    # living skin: veins of a petal fan out from the nose over the head and run down the limbs, between them fine pores
    fa = np.arctan2(Q[:, 0] + .05 * (noise3(P, 6., 3) - .5), .62 - q[:, 2]); vh = np.abs((fa * 6.2 + .5) % 1 - .5) * 2; vh = smooth(.22, .02, vh) * smooth(-.10, .20, q[:, 1]) * smooth(.62, .30, q[:, 2]) * hd; nv = np.abs(noise3(P * V(1, .5, .5) + 9., 9., 3) - .5); vb = smooth(.040, .0, nv) * (1 - hd); vv = np.maximum(vh, .8 * vb)
    c = mix(c, mix(c * 1.12, X('#9a7cff'), .50), .16 * vv); po = noise3(P, 170., 3); hm += .00042 * (po - .5) + .00030 * (noise3(P, 60., 2) - .5); c = c * (1 + .16 * (po - .5))[:, None]; ro += .14 * (po - .5)
    li = np.exp(-(np.linalg.norm((P - V(0, .34, .20)) / V(.30, .20, .24), axis=1)) ** 2) * smooth(.0, .5, -N[:, 2] * .2 + .3 + .5 * np.abs(N[:, 0])); em += X('#b8ff5a') * (.10 * smooth(.16, .02, P[:, 1]) * smooth(.2, -.5, N[:, 1]))[:, None]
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
K.pose = dict(chest=[-.02, .06, 0], head=[-.06, .14, .09], jaw=[-.02, 0, 0], tail0=[0, .16, 0], tail1=[0, .20, 0], tail2=[0, .22, 0], tail3=[0, .18, 0])
from wonder import wonder
wonder(K, trace='blossoms', power='orb0', reach=.20, colors=['#2a148c', '#d048e0', '#ffc4f0'])  # the long cape comes loose at its tips; where it walks, flowers open. The glass belly is a real window already
K.save(res=.0042, tris=30000, head_tex=1.5)
