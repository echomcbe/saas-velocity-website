"""FIRE 2. ONZARU, the Hot Spring Monk: a snow monkey so old that a volcano has grown on its back.
ONE IDEA: the hot spring itself, that sat down between two enemies one night to keep the peace. The pool everybody shared now stands in the basalt of its own shoulders and back, turquoise against the fire.
Impossible body: a true snow monkey, long arms, knuckles on the ground, short ash grey fur with embers at the tips over a skin of lava. The mane is living flame. Where other monkeys have shoulders, columns of basalt climb up and hold three pools that boil, spill over and steam.
Face: a naked heart of glowing lava skin, a heavy ridge of bone, deep round amber eyes with the rings of a pool in them, flat nose, long upper muzzle. Round the cheeks the steam of its own springs has frozen to a ruff of frost.
HIS RING: the coals it dropped in to keep the water hot, a circle that floats round him, one lit after the other. COLOUR: ash grey and black stone, orange fire, white frost; the one bright accent is the turquoise of the springs.
Power: the springs in his back; when he presses his knuckles into the ground they rise to domes, boil over his shoulders and scald whatever comes near, Scalding Splash."""
from plans import *
from eyes import alive
import kit as kit_, hero as hero_
from firekit import eyeball
from fairykit import pelt
GLOW = '#ff9a5a'; PI = np.pi; X_ = hexc; PAINT = {}
class Monk(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): f = PAINT.get(p.get('fn')); return f(p, t, x, P, N) if f else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(P, N)
K = Monk('fire_02'); b = K.b; B = b.bone; K.shade = (.60, .42, .46); R_ = np.random.default_rng(11)
for n in ('steam', 'wisp', 'coal', 'column', 'water', 'foam', 'flame', 'fire'): K.pal(n, ['#ffffff']); K.pals[n]['fn'] = n
K.pal('ice', ['#bfe9f4', '#e9fbff', '#ffffff'], rough=.35, glow=.06)
K.pal('nail', ['#1d1014', '#2c1a1c', '#4a2c28'], rough=.45)
K.pal('ash', ['#6a5f5c', '#857c79', '#a69e9a', '#c9c2bc'], rough=.92); K.pal('ashd', ['#4a4141', '#605858', '#7f7875', '#a39b96'], rough=.92); K.pal('ashe', ['#6a5c58', '#857872', '#a88e80', '#ff8a32'], rough=.90, glow=(0., .55))
# ================= the body of a macaque: heavy shoulders, sloping back, arms longer than the legs
H = K.H = 1.54; K.S, K.L = 1.0, .6; HC = K.hc = V(0, 1.085, .375); h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .37, -.36]); B('spine', 'hips', [0, .59, -.27]); B('chest', 'spine', [0, .80, -.10]); B('neck', 'chest', [0, .93, .09]); B('head', 'neck', HC + V(0, -.10, -.13) * H); B('jaw', 'head', HC + V(0, -.10, .02) * H)
for n, p, q in (('veilA', 'head', (0, 1.45, .06)), ('veilB', 'veilA', (-.06, 1.81, -.04)), ('veilR', 'head', (.34, 1.17, .15)), ('veilL', 'head', (-.34, 1.17, .15)), ('veilC', 'jaw', (0, .82, .50)), ('veilD', 'chest', (0, 1.12, -.36))): B(n, p, q)
K.nk = [V(0, .93, .09), HC]; K.nb = K.nk[0]; K.tail = [V(0, .42, -.60), V(0, .46, -.70)]
b.ell('hips', [0, .365, -.36], [.262, .240, .262], .08); b.ell('spine', [0, .60, -.27], [.252, .262, .252], .10); b.ell('spine', [0, .545, -.08], [.205, .205, .190], .08); b.ell('chest', [0, .810, -.05], [.292, .245, .270], .10); b.ell('chest', [.205, .905, .03], [.160, .140, .155], .08); b.cap('neck', [0, .93, .07], HC + V(0, -.045, -.09) * H, .180, .150, .10); b.cap('hips', [0, .43, -.58], [0, .475, -.675], .052, .036, .04)
S_, E_, W_ = V(.320, .885, .060), V(.490, .555, -.020), V(.455, .262, .250); A_, N_, F_ = V(.165, .37, -.30), V(.400, .430, .020), V(.330, .085, -.200)
for q, p, j in (('fa', 'chest', S_), ('fb', 'fa', E_), ('fc', 'fb', W_), ('ba', 'hips', A_), ('bb', 'ba', N_), ('bc', 'bb', F_)): K.pair(q, p, j)
b.cap('faR', S_, E_, .112, .084, .05); b.ell('faR', lerp(S_, E_, .42) + V(.012, 0, .012), [.108, .18, .112], .04, align(E_ - S_)); b.cap('fbR', E_, W_, .084, .058, .03); b.ell('fbR', lerp(E_, W_, .36), [.096, .160, .098], .04, align(W_ - E_))
b.cap('baR', A_, N_, .150, .100, .07); b.ell('baR', lerp(A_, N_, .45), [.135, .21, .140], .05, align(N_ - A_)); b.cap('bbR', N_, F_, .094, .056, .04); b.ell('bbR', lerp(N_, F_, .36), [.088, .14, .092], .04, align(F_ - N_))
# the ground the pools stand on
b.ell('chest', [0, .835, -.29], [.285, .200, .235], .07); b.ell('chest', [.410, .845, -.050], [.250, .140, .240], .07); b.ell('spine', [0, .640, -.50], [.200, .125, .130], .07)
NAILS = []
def ball(c, r, pal, bone, mirror=True, sq=(1, 1, 1), R=None, n=8, m=10):
    a, b_ = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 2 * PI; v = np.stack([np.outer(np.cos(a), np.cos(b_)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b_))], 2)[1:-1].reshape(-1, 3); v = np.vstack([v, [0, -1, 0], [0, 1, 0]]) * V(*sq) * r; v = v if R is None else v @ np.asarray(R).T; q = n - 2; f = [x for i in range(q - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, (i + 1) * m + j, i * m + k], [i * m + k, (i + 1) * m + j, (i + 1) * m + k])] + [[q * m, j, (j + 1) % m] for j in range(m)] + [[q * m + 1, (q - 1) * m + (j + 1) % m, (q - 1) * m + j] for j in range(m)]; f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where(((g * v[f].mean(1)).sum(1) > 0)[:, None], f, f[:, ::-1]); K.parts.append(((v + c, f, np.c_[np.clip((v[:, 1] / r / sq[1] + 1) / 2, 0, 1) * .9995 + 2 * K.T(pal), np.zeros(len(v))]), 8, bone, mirror))
def hand(bn, w, d, f, k=1., curls=(.30, .22, .26, .36), add=(.42, .36)):
    d = unit(d); f = unit(f - d * np.dot(f, d)); s = np.cross(d, f); s = s if s[1] > 0 else -s; q = lambda x, u, z: w + (s * x + d * u + f * z) * k; Q = np.stack([s, d, f], 1); fr = lambda a: d * np.cos(a) - f * np.sin(a)
    b.ell(bn, q(0, .010, 0), V(.050, .054, .044) * k, .03, Q); b.ell(bn, q(0, .084, .004), V(.064, .090, .035) * k, .03, Q)
    for i, (x, l, c0) in enumerate(zip((-.0525, -.0180, .0165, .0510), (.106, .122, .116, .098), curls)):
        p = q(x, .150 - .010 * abs(i - 1.3), .002); sp = s * (x * 3.4); a = c0; b.ell(bn, p + f * .007 * k, V(.0178, .024, .0195) * k, .008, Q)
        for j, (g, r0, r1) in enumerate(((.42, .0160, .0152), (.32, .0158, .0140), (.26, .0144, .0112))): e_ = p + (unit(fr(a) + sp * (1 if j == 0 else .3))) * l * g * k; b.cap(bn, p, e_, r0 * k, r1 * k, .004 if j == 0 else .0025); b.ell(bn, e_, V(1, 1, 1) * r1 * 1.12 * k, .003) if j < 2 else None; p = e_; a += (*add, 0)[j]
        NAILS.append((bn, p + f * np.cos(a) * .0100 * k + d * np.sin(a) * .0100 * k + fr(a) * .001, fr(a), unit(f * np.cos(a) + d * np.sin(a)), .0098 * k))
    t0, t1, t2, t3 = q(.044, .040, .000), q(.092, .078, .000), q(.108, .118, -.008), q(.099, .150, -.020); b.cap(bn, t0, t1, .027 * k, .0220 * k, .015); b.cap(bn, t1, t2, .0215 * k, .0195 * k, .004); b.cap(bn, t2, t3, .0195 * k, .0155 * k, .004); dt = unit(t3 - t2); NAILS.append((bn, t3 + s * .008 * k + f * .006 * k, dt, unit(f + s), .0125 * k))
hand('fcR', W_, V(-.10, -.90, .42), V(.0, .42, .90), 1.24, curls=(.86, .80, .84, .92), add=(.84, .74))      # knuckles on the ground
def foot(j, yaw=16., k=1.):
    a = np.radians(yaw); fd = V(np.sin(a), 0, np.cos(a)); sd = V(np.cos(a), 0, -np.sin(a)); q = lambda x, y, z: V(j[0], 0, j[2]) + (sd * x + fd * z + V(0, y, 0)) * k; R = rot(0, yaw)
    b.ell('bcR', q(0, .050, -.040), V(.050, .050, .060) * k, .035, R); b.cap('bcR', q(0, .075, .010), q(.004, .050, .135), .058 * k, .048 * k, .04); b.ell('bcR', q(.006, .040, .150), V(.076, .040, .066) * k, .03, R)
    for i, (x, l, r) in enumerate(((-.036, .094, .0245), (-.002, .102, .0245), (.032, .094, .0230), (.062, .078, .0210))): p, m_, e_ = q(x, .038, .200), q(x * 1.12, .046, .200 + l * .5), q(x * 1.18, .025, .200 + l); b.cap('bcR', p, m_, r * k, r * .96 * k, .010); b.cap('bcR', m_, e_, r * .96 * k, r * .82 * k, .004); NAILS.append(('bcR', e_ + V(0, .015, 0) * k + fd * .009 * k, unit(fd - V(0, .45, 0)), unit(V(0, 1, 0) + fd * .5), .0138 * k))
    p, m_, e_ = q(-.045, .042, .050), q(-.096, .042, .106), q(-.108, .028, .164); b.cap('bcR', p, m_, .034 * k, .029 * k, .025); b.cap('bcR', m_, e_, .0285 * k, .0230 * k, .005); NAILS.append(('bcR', e_ + V(0, .016, 0) * k + fd * .009 * k, unit(fd - V(0, .45, 0)), unit(V(0, 1, 0) + fd * .5), .0155 * k))
foot(F_, 20., 1.10)
# ================= the head: heart of lava skin under a ridge of bone, a flat nose, a long upper muzzle
c, e = K._c, K._e; K.nz = .30; K.nos = []
e('head', (0, .055, -.045), (.172, .155, .190), .06); e('head', (0, .008, .080), (.140, .122, .105), .05)
c('head', (0, .070, .168), (.104, .050, .128), .033, .026, .022); e('head', (.090, -.034, .108), (.058, .062, .066), .04)                   # the ridge, the cheeks
e('head', (0, -.086, .160), (.078, .062, .102), .035); c('head', (0, .018, .178), (0, -.036, .222), .020, .023, .020); e('head', (.012, -.050, .238), (.017, .0135, .017), .010); e('jaw', (0, -.152, .138), (.062, .030, .088), .028)
b.cut('head', h(.0125, -.0585, .256), V(.0068, .0044, .012) * H, .003 * H, rot(20, 24, 24))
LX, LY = [0, .02, .04, .06, .08, .14], [-.1290, -.1290, -.1285, -.1280, -.1290, -.133]; lipy = lambda x_: PchipInterpolator(LX, LY)(np.clip(np.abs(x_), 0, .14))
for x_ in np.linspace(.0, .064, 15): b.cut('jaw', h(x_, lipy(x_), .262 - x_ * .42), V(.0100, .0017 * (1 - .7 * (x_ / .064) ** 2), .060) * H, .004 * H)
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.10, .36)
ER = rot(0, 30, -10); EO = h(.182, .034, .000); b.ell('head', EO, V(.040, .054, .022) * H, .014 * H, ER); b.cut('head', EO + ER @ V(.002, .000, .022) * H, V(.025, .036, .016) * H, .008 * H, ER)
EYES['monk'] = [(-1., -.02), (-.80, .42), (-.32, .66), (.28, .66), (.78, .40), (1., -.06), (.80, -.50), (.32, -.76), (-.28, -.76), (-.78, -.50)]
RIP = V(-.04, -.10, .70)
def ripple_eye(x, y, shape, **k):
    """The iris is the pool seen from above: rings running out from the middle."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = RIP; r = np.hypot(x - ix, y - iy) / ir; w = .5 + .5 * np.cos((r - .10) * 6.283 * 3.3); I = ramp(['#ffe28a', '#ffb82e', '#ee8212', '#b04c0a', '#5e220a'], np.clip(r, 0, 1).ravel()).reshape(*n, 3); I = mix(I, X_('#fff0b4'), smooth(.60, 1., w) * smooth(1., .3, r) * .16); I = I * (1 - .24 * smooth(.45, .0, w))[..., None]; I = mix(I, X_('#ffe9a0'), smooth(.50, .30, r) * .40); pu = smooth(.36, .32, r); I = mix(I, X_('#140503'), pu); e = I * (.55 * (1 - pu) * smooth(1., .75, r))[..., None]
    W = mix(np.broadcast_to(X_('#3a0c0c'), I.shape), I, smooth(1.03, .97, r)); c = mix(W, X_('#1c0604'), smooth(.90, .98, r) * smooth(1.08, 1.0, r) * .9); e = e * smooth(1., .92, r)[..., None]; sh = smooth(-.34, .02, d) * smooth(-.15, .25, y); c = c * (1 - .55 * sh)[..., None]; e = e * (1 - .6 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#24070b'), c.shape), c, inn); e = e * inn[..., None]; up = .15 * (.45 + .85 * smooth(-.30, .15, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.34, .34), calm=.35, glow=.60)
hero_.eye_paint = ripple_eye
eyeball(K, 'monk', at=(.066, .008, .190), look=(.20, -.03, .98), size=.055, tilt=-3, k=1.22, lift=.42, rim=(.0060, .0165))
K.nline = catmull([V(0, .82, -.05), K.nk[0], HC], 40); K.bline = catmull([V(0, .93, .05), V(0, .62, -.26), V(0, .36, -.38)], 40); K.freeze()
part = lambda *q: K.base[np.isin(K.base[:, 1], [b.names[z] for z in q])]; TORSO, SKULL, ARM = part('hips', 'spine', 'chest', 'neck'), part('head', 'jaw'), part('faR', 'fbR'); HULL = TORSO      # the stone stands on the shoulders, not on the arms: they move
def hits(O, D, far=.9, A=None, n=180):
    A = K.base if A is None else A; O, D = [np.array(q) for q in np.broadcast_arrays(np.atleast_2d(np.asarray(O, float)), unit3(np.atleast_2d(np.asarray(D, float))))]; t = np.linspace(0, far, n); F = field(A, (O[:, None] + D[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), n); i = np.maximum(np.where((F > 0).any(1), np.argmax(F > 0, 1), n - 1), 1); q = np.arange(len(O)); f0, f1 = F[q, i - 1], F[q, i]; P = O + D * (t[i - 1] + (t[1] - t[0]) * np.clip(-f0 / (f1 - f0 + 1e-9), 0, 1))[:, None]; return P, grads(A, P)
TON = []; LOCKS = []                                                       # centre line, weight bones, for the soft skinning
def lock(p, d0, go, L_, w, side, roll=1.1, cr=None, bones=('head', 'veilA'), bend=1.2, flat=.40, n=12, seg=12, tk=1., tip=.10, pal=None, thin=False):
    """p root, d0 first direction, go: vector or function(P, u) where the steam wants to go, side: towards which it rolls up, roll: turns (0: a pointed wisp), cr: radius of the scroll."""
    p, d0, side = V(*p), unit(V(*d0)), unit(V(*side)); g_ = go if callable(go) else (lambda P, u, q=unit(V(*go)): q); cr = w * 1.05 if cr is None else cr; C = [p - d0 * w * .35, p]
    ph = R_.uniform(0, 6.28); wv = .75 if thin else 0 if roll else .62
    for i in range(n): u = (i + .5) / n; d = unit(d0 * (1 - u) ** bend + unit(g_(C[-1], u)) * min(1, u * 1.5) ** .9 + side * wv * np.sin(u * 6.2 + ph) * smooth(.05, .5, u)); C.append(C[-1] + d * L_ / n)
    T = unit(C[-1] - C[-3]); S = unit(side - T * np.dot(side, T)); nb = len(C)
    if roll:
        c0 = C[-1] + S * cr
        for a in np.linspace(0, roll * 2 * PI, int(10 * roll) + 3)[1:]: k = np.exp(-a * .235); C.append(c0 + (-S * np.cos(a) + T * np.sin(a) * 1.08) * cr * k)
    C = np.array(C); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; tb = s_[nb - 1] / s_[-1]; na, nr = (10, 17) if roll and w > .055 else (8, 13) if roll else (11, 0); q = np.r_[np.linspace(0, tb, na, endpoint=False), np.linspace(0, 1, nr) ** .85 * (1 - tb) + tb] if roll else np.linspace(0, 1, na); P = catmull(C, 240); sp = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; sp /= sp[-1]; P = np.array([np.interp(q, sp, P[:, i]) for i in range(3)]).T
    W = w * (np.interp(q, [0, tb * .22, tb * .50, tb * .80, tb, lerp(tb, 1, .35), lerp(tb, 1, .8), 1], [.62, 1., .98, .66, .46, .33, .20, .02] if thin else [.70, .97, 1., .74, .52, .36, .20, tip]) if roll else np.interp(q, [0, .25, .5, .75, .92, 1], [.70, 1., .92, .56, .20, .02]))
    T_ = unit3(np.gradient(P, axis=0)); B_ = unit(np.cross(T, S)); A_x = unit3(np.cross(T_, B_)); B2 = unit3(np.cross(A_x, T_)); fl = lerp(flat, .85, smooth(tb * .7, 1., q)) if roll else np.full(len(q), flat); an = np.linspace(0, 2 * PI, seg + 1); rg = 1 + .10 * np.cos(4 * an); v = (P[:, None] + A_x[:, None] * (np.cos(an)[None] * W[:, None])[..., None] + B2[:, None] * (np.sin(an)[None] * rg[None] * (W * fl)[:, None])[..., None]).reshape(-1, 3); g = seg + 1; N_ = len(q)
    f = np.array([x for i in range(N_ - 1) for j in range(seg) for a in [i * g + j] for x in ([a, a + g, a + 1], [a + 1, a + g, a + g + 1])]); v = np.vstack([v, P[-1] + T_[-1] * W[-1] * .8]); f = np.vstack([f, [[(N_ - 1) * g + j, len(v) - 1, (N_ - 1) * g + j + 1] for j in range(seg)]]); z = v[f]; m_ = np.cross(z[:, 1] - z[:, 0], z[:, 2] - z[:, 0]); f = f if (m_ * (z.mean(1) - P[np.minimum(f[:, 0] // g, N_ - 1)])).sum() > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.r_[np.repeat(q, g), 1.] * .9995 * tk + 2 * K.T(pal or ('steam' if roll else 'wisp')), np.r_[np.tile(np.abs(1 - an / PI), N_), .5]]), 8, bones[0], False)); LOCKS.append((P, q, bones, W))
def blaze(p, d0, go, L_, w, side, curl=0., bones=('head', 'veilA'), pal='fire', **k):
    """One large tongue of fire: a smooth solid heart, in one long swing to a thin tip. The clear fire round it is laid over it by fire_card."""
    L_ = L_ * .86
    lock(p, d0, go, L_, w * .74, side, curl * .62, cr=w * .80 if curl else None, bones=bones, pal=pal, thin=True, seg=12, **k); P, q, bs, W = LOCKS[-1]; W = W / .74; TON.append((P, W, bs, unit3(P - V(0, min(P[0][1], 1.29), .08)), .95)); s_ = V(*side); g9 = R_.integers(2) * 2 - 1
    TON.append((P + (s_ * g9 * w * .95 + V(0, .05, 0)) * np.linspace(1, .4, len(P))[:, None], W * R_.uniform(.60, .80), bs, unit3(P - V(0, min(P[0][1], 1.29), .08)), .75))
def onhead(x, y, z, o=(0, .02, -.03)): O = HC + V(*o) * H; P, N = hits(O, V(x, y, z), .8, SKULL); return P[0], N[0]
AX = lambda y: V(.02 + .30 * np.sin((y - 1.34) * 2.45), y, .05 - .30 * (y - 1.22))                         # the axis of the great plume: a slow S
def crown(k, off): return lambda P, u: (AX(P[1] + .12) - AX(P[1])) / .12 + (AX(P[1]) + V(*off) * (1 + .45 * u) - P) * k
# the great plume over the head, drawn from the back to the front
for x, y, z, L_, w, sd, off, rl in ((.05, .9, -.8, 1.16, .200, -1, (.02, 0, -.12), .95), (-.45, .9, -.5, .96, .178, -1, (-.32, 0, -.06), .95), (.50, .9, -.5, 1.00, .180, 1, (.35, 0, -.06), 0), (-.16, 1, -.15, 1.02, .188, 1, (-.10, 0, .04), 0), (.28, 1, -.10, .78, .165, 1, (.21, 0, .08), .95), (-.46, 1, .02, .66, .150, -1, (-.36, 0, .10), 0), (.02, 1, .22, .66, .155, -1, (0, 0, .17), 0)):
    p, n = onhead(x, y, z); blaze(p, n + V(0, .35, -.12), crown(1.25, off), L_, w, (sd, 0, .08), rl, ('head', 'veilA', 'veilB'))
for sg in (1, -1):                                                                                    # the sides: out from the temples, then up
    for a, z, L_, w, up, rl in ((50, -.50, .82, .170, 1.45, 0), (80, -.45, .70, .160, .95, .95), (62, .0, .54, .138, 1.2, 0)): a_ = np.radians(a); p, n = onhead(np.sin(a_) * sg, np.cos(a_), z); blaze(p, n * V(1, .7, .3) + V(sg * .5, .06, -.12), lambda P, u, up=up, sg=sg: V(sg * (.85 - .75 * u) - .10, up * (.25 + 1.3 * u), -.22), L_ * (1.06 if sg < 0 else .95), w, (sg * .9, .15, .1), rl, ('head', 'veilR' if sg > 0 else 'veilL'))
    for y, z, L_, w, up, rl in ((.36, .40, .38, .110, .95, 0), (.62, .05, .52, .132, 1.25, 0), (.70, -.50, .76, .152, 1.2, 0)): p, n = onhead(sg, y, z); blaze(p - n * .01, n * .7 + V(0, .25, -.45), lambda P, u, up=up, sg=sg: V(sg * (.42 - .30 * u), up * (.35 + 1.1 * u), -.95 + .35 * u), L_ * R_.uniform(.9, 1.12), w, (0, .35, -1), rl, ('head', 'veilR' if sg > 0 else 'veilL'))
def front(x, y): O = HC + V(x, y, .8) * H; t_ = np.linspace(0, 1.3, 420) * H; f_ = field(SKULL, O + V(0, 0, -1.) * t_[:, None]); i_ = np.nonzero(f_ < 0)[0]; return O - V(0, 0, 1.) * (t_[i_[0]] if len(i_) else .84 * H)
for a, L_, w, sg_ in ((0, .40, .098, -1), (27, .43, .100, 1), (-27, .38, .100, -1), (54, .42, .094, 1), (-54, .46, .094, -1)):      # the hairline: five tongues, combed back
    a_ = np.radians(a); p = front(np.sin(a_) * .150, np.cos(a_) * .126 - .002); blaze(p + V(0, -.004, -.030), V(np.sin(a_) * .9, np.cos(a_) * .9 + .1, .50), lambda P, u, a_=a_: V(np.sin(a_) * 1.05 + .12 * np.sin(u * 5), np.cos(a_) + .40 + .4 * u, -.62), L_, w, (sg_, .2, .1), 0, ('head', 'veilA' if abs(a) < 40 else 'veilR' if a > 0 else 'veilL'), bend=1.0, tk=.95)
p, n = onhead(0, .1, -1); blaze(p, n + V(0, .2, 0), V(.12, 1, -.62), .66, .150, (1, 0, -.5), 0, ('head', 'veilA'))
# ================= the ruff: steam of his own springs that froze on his cheeks. It grows out all round the heart, longest under the chin
RFQ = catmull([V(.090, .104, 0), V(.120, .076, 0), V(.133, .028, 0), V(.127, -.030, 0), V(.108, -.086, 0), V(.078, -.136, 0), V(.040, -.170, 0), V(.006, -.183, 0)], 40); RG = np.random.default_rng(31)
for sg in (1, -1):
    for row, (k_, dz, l0, m_) in enumerate(((1.12, -.050, .185, 17), (1.05, -.026, .150, 17), (.98, -.006, .100, 15))):      # three rows, short and dense, like the breath of a hot pool in frost
        for i in range(m_):
            q0 = RFQ[int(np.clip((i + .5 + RG.uniform(-.25, .25)) / m_, 0, .999) * 40)]; q_ = unit(V(q0[0] * sg, q0[1] * 1.05 + .010, 0) + V(*RG.normal(0, .010, 3))); y = q0[1] * k_; low = smooth(.0, -.16, q0[1]); bn = ('jaw', 'veilC') if q0[1] < -.12 else ('head', 'veilR' if sg > 0 else 'veilL')
            p = front(q0[0] * k_ * sg, max(y, -.186)); lock(p + V(0, 0, dz), q_ * .75 + V(0, 0, .60), lambda P, u, q_=q_: q_ + V(0, .10 - .55 * u, -.40 - .75 * u), l0 * lerp(1., 1.18, low) * RG.uniform(.80, 1.15), .034 * RG.uniform(.85, 1.2) * (1.1 if row < 2 else .80), (sg * .3, .2, 1), 0, bones=bn, bend=1.0, n=7, seg=6, flat=.60)
# ================= basalt: six-sided columns, the way lava cools. They hold the pools
def column(p, d, r, L_, bone, water=False, sink=.05, mirror=True):
    d = unit(V(*d)); u = unit(np.cross(d, V(.3, .1, 1))); w_ = np.cross(d, u); a = np.arange(6) / 6 * 2 * PI + R_.uniform(0, .5); rr = r * R_.uniform(.90, 1.08, 6); ring_ = lambda k, o: p + d * o + (u * np.cos(a)[:, None] + w_ * np.sin(a)[:, None]) * (rr * k)[:, None]; tl = unit(u * R_.uniform(-1, 1) + w_ * R_.uniform(-1, 1)) * .10; top = lambda k, o: (lambda q: q + d * ((q - p) @ tl)[:, None])(ring_(k, o)); rows = [(ring_(1.04, -sink), 0.), (ring_(1., L_ * .5), .5), (top(1., L_ - r * .16), .92), (top(.90, L_), .97)] + ([(top(.74, L_), .985), (top(.70, L_ - r * .12), .99)] if water else [(top(.45, L_ + r * .02), .985)])
    v = np.vstack([q for q, _ in rows] + [rows[-1][0].mean(0)[None]]); tt = np.r_[np.repeat([t for _, t in rows], 6), .999]; m = len(rows); f = [x for i in range(m - 1) for j in range(6) for k in [(j + 1) % 6] for x in ([i * 6 + j, i * 6 + k, (i + 1) * 6 + j], [i * 6 + k, (i + 1) * 6 + k, (i + 1) * 6 + j])] + [[(m - 1) * 6 + j, (m - 1) * 6 + (j + 1) % 6, len(v) - 1] for j in range(6)]; f = np.array(f); z = v[f]; g = np.cross(z[:, 1] - z[:, 0], z[:, 2] - z[:, 0]); f = f if (g * (z.mean(1) - (p + d * L_ * .4))).sum() > 0 else f[:, ::-1]; v2 = v[f].reshape(-1, 3); K.parts.append(((v2, np.arange(len(v2)).reshape(-1, 3), np.c_[tt[f].ravel() + 2 * K.T('column'), np.full(len(v2), 1. if water else 0.)]), 8, bone, mirror))
DM = .016, .020      # how high the water stands where it wells up: a flat hot pool in a rim of stone
LOW = {0: (66, 14), 1: (-40, 220), 2: (-62, 242)}
POOLS = [(V(.405, 1.000, -.050), .124, .136, True, 11), (V(0, 1.035, -.330), .235, .175, False, 16), (V(0, .800, -.600), .165, .100, False, 13)]      # shoulders, back, and the lowest terrace
def dig(top, d, far, A):
    """How far it is from this point down to the body."""
    t = np.linspace(0, far, 160); i = np.nonzero(field(A, top - d * t[:, None]) < 0)[0]; return float(t[i[0]]) if len(i) else None
def grow(top, d, r, water=False, mirror=True, far=.50):
    """A column from the body up to this point."""
    L_ = dig(top, d, far, HULL)
    if L_ is not None: column(top - d * (L_ + .10), d, r, L_ + .10, 'chest' if top[2] > -.48 else 'spine', water, .04, mirror)
for q9, (c_, rx, rz, mir, n_) in enumerate(POOLS):
    for ring_, (k, dr, r_) in enumerate(((1., .028, .040), (1., .088, .042), (1., .142, .037)) if mir else ((1., .030, .043), (1., .100, .046), (1., .168, .040))):
        m_ = n_ + ring_ * (3 if mir else 4)
        for i in range(m_):
            a = (i + .5 * (ring_ % 2) + .25) / m_ * 2 * PI; o = V(np.cos(a), 0, np.sin(a))
            if not mir and o[0] < -.02: continue
            top = c_ + o * V(rx + dr, 0, rz + dr) + V(0, ((.034 - .014 * o[2] if mir else .046), -.018, -.080)[ring_] + R_.uniform(-.020, .026) * (1 if ring_ else 1.3), 0)
            if ring_ == 0 and any(abs((np.degrees(a) - l9 + 180) % 360 - 180) < 200 / m_ for l9 in LOW[q9]): top = top * V(1, 0, 1) + V(0, c_[1] - .012, 0)      # here the rim is low and lets the water out
            if ring_ == 1 and any(abs((np.degrees(a) - l9 + 180) % 360 - 180) < 200 / m_ for l9 in LOW[q9]): top = top * V(1, 0, 1) + V(0, c_[1] - .050, 0)
            if top[0] < .17 and top[2] > .02 or np.linalg.norm((top - HC) * V(1, 1, 1)) < .27: continue                          # not into neck and head
            if any(np.hypot(*((top - c2) / V(r2 + .015, 1, z2 + .015))[[0, 2]]) < 1 for c2, r2, z2, _, _ in POOLS if c2 is not c_): continue
            grow(top, unit(V(o[0] * (.10 + .12 * ring_), 1, o[2] * (.10 + .12 * ring_))), r_ * R_.uniform(.94, 1.06), ring_ > 0 and R_.uniform() < .22, True)
for t, y, L_ in ((.34, .75, .10), (.42, -.1, .09), (.48, .95, .08), (.58, .35, .075), (.66, -.45, .055), (.74, .8, .050)): o = lerp(S_, E_, t); n0 = unit(V(1, .72, 0) + V(0, 0, y * .8)); p, n = hits(o, n0, .3, ARM); column(p[0] - n0 * .035, unit(V(.62, .80, 0) + n0 * .35), .040 - .010 * t, L_ + .035, 'faR', False, .02)
# ================= the springs: they well up to a dome, boil and spill over his shoulders
def disc(c, r0, r1, bone, n=9, m=36, pal='water', mirror=False, dome=0.):
    rr, a = np.meshgrid(np.linspace(0, 1, n), np.arange(m) / m * 2 * PI, indexing='ij'); v = np.stack([c[0] + rr * r0 * np.cos(a), c[1] + .0045 * np.cos(rr * 20) * (1 - rr * .6) + dome * (1 - rr ** 2) ** 1.5, c[2] + rr * r1 * np.sin(a)], -1).reshape(-1, 3); f = np.array([x for i in range(n - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, i * m + k, (i + 1) * m + j], [i * m + k, (i + 1) * m + k, (i + 1) * m + j])]); g = np.cross(v[f[5, 1]] - v[f[5, 0]], v[f[5, 2]] - v[f[5, 0]]); f = f if g[1] > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[rr.ravel() * .9995 + 2 * K.T(pal), a.ravel() / (2 * PI)]), 8, bone, mirror))
DR = np.random.default_rng(9); JET = []
def run(c, rx, rz, a, M_, L_, r, bone):
    """Hot water finds the lowest stone of the rim, slides over it and climbs down the steps of the basalt, always close to the rock. Only its last drops are ice."""
    o = V(np.cos(a), 0, np.sin(a)); sd = V(-o[2], 0, o[0]); R9 = V(rx, 0, rz); at = lambda dr, y, w=0.: (c + o * R9 + o * dr + sd * w + V(0, y, 0)) * M_; w9 = DR.uniform(-.012, .012, 5)
    k = .84 if c[0] > .2 else .55 if c[2] < -.5 else 1.; C = [at(-.030, .004), at(.012, .010), at(.052 * k, .006, w9[0]), at(.082 * k, -.022, w9[0]), at(.118 * k, -.032, w9[1]), at(.146 * k, -.054, w9[1]), at(.170 * k, -.090, w9[2]), at(.198 * k, -.100, w9[2]), at(.214 * k, -.140, w9[3]), at(.215 * k, -.140 - L_ * .5, w9[3]), at(.206 * k, -.140 - L_, w9[4])]
    JET.append((C, r * np.array([.55, 1., 1.15, .95, 1.10, 1.10, .85, 1.05, .85, .70, .20]), bone))
    for i in range(6): q = C[4 + i] + DR.normal(0, .010, 3); ball(q, DR.uniform(.004, .009), 'foam', bone, False, (1, 1.2, 1), n=5, m=6)
    for x9, l9 in ((-.030, .050), (-.008, .085), (.016, .060), (.036, .036)): p = C[-1] + sd * M_ * x9 + V(0, .030 - .2 * abs(x9), 0); K.hard2([p, p - V(0, l9 * .5, 0) + o * M_ * .003, p - V(0, l9, 0)], [.0105, .0070, .0008], 'ice', bone, False, n=7, seg=7)
SPILL = {0: ((66, .040, .036), (14, .060, .030)), 1: ((-40, .050, .026),), 2: ((-62, .090, .026),)}      # where the rim is low: angle, how far it falls, how broad it is
for c_, rx, rz, mir, n_ in POOLS:
    disc(c_ - V(0, .004, 0), rx + .020, rz + .020, 'chest' if c_[2] > -.5 else 'spine', 9, 30, mirror=mir, dome=DM[0] if mir else DM[1])
    for i in range(16 if mir else 26): a9 = DR.uniform(0, 6.28); u = DR.uniform(0, .80) ** .5; r_ = DR.uniform(.005, .015); ball(c_ + V(np.cos(a9) * rx * u, (DM[0] if mir else DM[1]) * (1 - u * u) ** 1.5 + r_ * .1, np.sin(a9) * rz * u), r_, 'foam', 'chest' if c_[2] > -.5 else 'spine', mir, (1, .60, 1), n=5, m=7)
for sg in (1, -1):
    for q9, (c_, rx, rz, _, _) in enumerate(POOLS):
        for a, L_, r_ in SPILL[q9]: run(c_, rx, rz, np.radians(a), V(sg, 1, 1), L_, r_, 'chest' if c_[2] > -.5 else 'spine')
# ================= the coals: a slow circle, every one on a bone of its own
RC, RN, RR = V(-.02, .790, .02), unit(V(.20, 1, .52)), 1.04; B('ring', 'chest', RC); ru = unit(np.cross(RN, V(0, 0, 1))); rw = np.cross(ru, RN); NB = 11; BC, BR, LEV = [], [], []
aa9 = np.linspace(0, 2 * PI, 720, endpoint=False); az9 = np.degrees(np.arctan2(*[(ru * np.cos(aa9)[:, None] + rw * np.sin(aa9)[:, None])[:, q] for q in (0, 2)])); A0 = aa9[np.argmin(np.abs(az9 - 12))]; GAP = np.radians(138); ANG = A0 - np.radians(2) + GAP / 2 + np.arange(NB) / (NB - 1) * (2 * PI - GAP)
for i in range(NB):
    a = ANG[i]; q = RC + (ru * np.cos(a) + rw * np.sin(a)) * RR; k = (NB - i) % NB; BC.append(q); BR.append(.068 if i == 0 else lerp(.060, .048, k / NB)); LEV.append(1. if i == 0 else .22 + .75 * np.exp(-(NB - k) / 3.2) if k else 1.); B(f'orb{i}', 'ring', q)
FA = np.array([(q - RC) @ V(np.sin(np.radians(30)), 0, np.cos(np.radians(30))) for q in BC]); i0 = int(np.argmax(FA)); ORD = (np.arange(NB) - i0) % NB; LEV = np.where(ORD == 0, .80, .20 + .60 * np.exp(-ORD / 3.)); BC, BR = np.array(BC), np.where(ORD == 0, .084, .080 - .026 * ORD / NB); CR_ = np.random.default_rng(21)
for i, (c_, r_) in enumerate(zip(BC, BR)):
    ball(c_, r_, 'coal', f'orb{i}', False, n=12, m=18); (v, f, t), *q = K.parts.pop(); u = unit3(v - c_); pl = unit3(CR_.normal(size=(16, 3))); pd = CR_.uniform(.80, 1.0, 16); rr_ = np.min(np.where(u @ pl.T > .05, pd / np.maximum(u @ pl.T, .05), 9), 1); K.parts.append(((c_ + u * (np.minimum(rr_, 1.06) * r_)[:, None], f, t), *q))
for i, (c_, r_) in enumerate(zip(BC, BR)):                       # each coal burns on its way: tongues of flame blown back along the circle
    tg = unit(np.cross(RN, c_ - RC)); bk = unit(-tg + V(0, .75, 0)); o_ = unit(c_ - RC)
    for j, (a9, L_, w, up9) in enumerate(((0., 8.6, 1.22, .75), (1.57, 7.6, 1.18, .75), (.78, 5.4, 1.05, 1.15), (2.36, 6.0, 1.05, .50))):      # sheets of flame round the stone, each turned a little further
        e1 = unit(np.cross(bk, V(0, 1, 0))); e2 = np.cross(bk, e1); nr = e1 * np.cos(a9) + e2 * np.sin(a9); C = [c_ - bk * r_ * 1.30]
        for z9 in range(13): u = z9 / 13; d9 = unit(-tg * (1 - .3 * u) + V(0, up9 * (.4 + u), 0) + e1 * .22 * np.sin(u * 5 + j * 1.7 + i)); C.append(C[-1] + d9 * L_ * r_ * (.62 + .30 * LEV[i]) / 13)
        TON.append((np.array(C), np.interp(np.linspace(0, 1, 14), [0, .12, .30, .6, 1], [.80, 1.15, 1.18, .80, .40]) * w * r_ * 1.30, (f'orb{i}',), np.tile(nr, (14, 1)), 1.))
# ================= colours
def p_steam(p, t, x, P, N):
    """Fire that ends as steam: dark ember at the root, orange and gold flame, and only the outermost curls cool to white. The beard is water. Carved lines follow the flow."""
    n1 = noise3(P, 3., 3) - .5; n4 = noise3(P * V(1.6, .6, 1.6), 7., 3) - .5; tt = np.clip(t * 1.0 + .16 * n1 + .16 * n4, 0, 1); bd = np.ones(len(P), bool); far = np.linalg.norm((P - V(.02, 1.42, -.06)) / V(.92, 1.0, .95), axis=1); cold = smooth(.78, 1.08, far + .30 * n1) * smooth(.42, .85, t) * ~bd
    c = ramp(['#120101', '#350502', '#700c02', '#ac1e02', '#d83a02', '#f05602', '#fb7404', '#ff9c12'], np.clip(tt * 1.0, 0, 1)); c = mix(c, ramp(['#ff9420', '#ffcc6c', '#f6eed8', '#f4fbfa'], np.clip(t * 1.3 - .3, 0, 1)), cold * .92); cb = ramp(['#a8543a', '#d8c6c0', '#eef1f3', '#f4f8f9', '#dff2f4', '#bfe8ec', '#e8fafa'], np.clip(t + .10 * n1, 0, 1)); c = np.where(bd[:, None], cb, c)
    q = x * 2.6 + .26 * np.sin(t * 6 + 1.) * smooth(0, .2, t) + .10 * n1; li = smooth(.30, .46, np.abs((q % 1) - .5)); fine = smooth(.30, .48, np.abs(((q * 3 + .3) % 1) - .5)); dk = np.where(bd[:, None], ramp(['#7e4a40', '#a9c0c8', '#8fbac6'], t), mix(ramp(['#160101', '#5a0a02', '#a82a04', '#d85a08', '#e88a1c'], t), X_('#b0bfbd'), cold)); c = mix(c, dk, li * np.where(bd, .30, .78) * smooth(1.05, .8, t)); c = mix(c, dk, fine * .16 * smooth(.9, .3, t))
    hot = (1 - cold) * ~bd; core = smooth(.40, .12, np.abs(x - .5)) * smooth(.12, .40, t) * smooth(1.0, .55, t); c = mix(c, X_('#ff9a14'), core * hot * .26 * (1 - li)); em = X_('#ff2602') * (smooth(.50, .05, t) * hot * .26)[:, None] + c * (hot * (.12 + .22 * smooth(.15, .6, t)))[:, None] + c * (cold * .10)[:, None] + (V(.030, .034, .040) + X_('#8fdcea') * (smooth(.3, .9, t) * .07)[:, None]) * bd[:, None]; return c, -.0065 * li - .0015 * fine, np.where(bd, .35, .74), em
def p_fire(p, t, x, P, N):
    """The heart of a tongue of fire: white gold at the root, orange, red tip. No drawn lines, only soft streaks that flow with it."""
    n1 = noise3(P * V(2.2, .8, 2.2), 5., 3) - .5; tt = np.clip(t * 1.08 + .24 * n1 + .16 * (np.abs(x - .5) - .15), 0, 1); c = ramp(['#ffe89a', '#ffcf3e', '#ff9c16', '#ff6a08', '#ea4004', '#c21a06', '#8a1006'], tt) * .84; return c, 0 * t, np.full(len(t), .72), c * lerp(.42, .26, smooth(0, .9, tt))[:, None]
def p_coal(p, t, x, P, N):
    d, j = cKDTree(BC).query(P); u = (P - BC[j]) / BR[j][:, None]; lv = LEV[j]; Q = u + BC[j] * 37; _, i, e = cracks(Q, 1.35, 3, .7); w_ = lerp(.05, .13, lv); v = smooth(w_ * 1.5, w_ * .2, e); ha = smooth(w_ * 4.5, w_ * .6, e); c = mix(X_('#1b1416'), X_('#3d3031'), smooth(.2, .9, i)) * (1 + .7 * (noise3(Q, 8., 3) - .5))[:, None]; H_ = ramp(['#a82a0a', '#ff5a14', '#ffa040', '#ffe6a0'], v * lerp(.55, 1., lv)); c = mix(c, X_('#8a200a'), ha * lerp(.25, .9, lv)); c = mix(c, H_, smooth(.05, .5, v)); return c, -.005 * v, np.full(len(P), .7), X_('#ff4a0e') * (ha * lerp(.03, .55, lv))[:, None] + H_ * (smooth(.1, .6, v) * lerp(.35, 1.3, lv))[:, None]
STONE = ['#1d1619', '#2b2126', '#3b2e33', '#54434a']
def stone(P, N, cell, glow, seed=2):
    l, i, e = cracks(P, cell, seed, .55, .06); n1, n2 = noise3(P, 9., 3) - .5, noise3(P, 34., 3) - .5; c = ramp(STONE, np.clip(.42 + .60 * (i - .5) + .40 * n1 + .34 * N[:, 1], 0, 1)); g = np.clip(glow, 0, 1); hot = smooth(.055, .015, e); ha = smooth(.26, .02, e); c = mix(c, X_('#120b0d'), hot * (1 - g)); c = mix(c, X_('#8f2408'), ha * g * .75); c = mix(c, X_('#ff8a30'), hot * g); em = X_('#ff4a10') * (ha * g * .30)[:, None] + X_('#ff9238') * (hot * g * .95)[:, None]; return c, -.013 * smooth(.16, .0, e) + .004 * n1 + .002 * n2, np.full(len(P), .62), em
def p_column(p, t, x, P, N):
    n1, n2 = noise3(P, 12., 3) - .5, noise3(P, 50., 2) - .5; c = ramp(['#1a1417', '#2c2328', '#47393f', '#6b575c'], np.clip(t * .75 + .5 * n1 + .15 * N[:, 1], 0, 1)); bd = smooth(.42, .5, np.abs(((P[:, 1] * 17 + 1.2 * n1) % 1) - .5)); c = c * (1 - .35 * bd * (t < .9))[:, None]; lo = smooth(.24, .02, t); c = mix(c, X_('#b8360c'), lo * .7); em = X_('#ff5a18') * (lo * .40)[:, None]; wt = x > .5; rim = wt * smooth(.955, .972, t) * smooth(.992, .984, t); c = mix(c, X_('#f3d9a6'), rim * .95); wa = wt * smooth(.985, .989, t); wc = mix(X_('#1fbfbe'), X_('#b9fff0'), smooth(.990, .999, t)); c = mix(c, wc, wa); em = em * (1 - np.clip(rim + wa, 0, 1))[:, None] + X_('#22d8cf') * (wa * .55)[:, None]; dr = wt * smooth(.20, .55, t) * smooth(.955, .90, t) * smooth(.60, .72, noise3(np.c_[np.arctan2(N[:, 0], N[:, 2]) * 1.2, P[:, 1] * .8, P[:, 0] * 3], 1.5, 2)); c = mix(c, X_('#59e6d8'), dr); em = em + X_('#1fc8c0') * (dr * .35)[:, None]; return c, .003 * n2 - .002 * bd, np.where(wa > .5, .12, .66), em
def p_water(p, t, x, P, N):
    th = x * 2 * PI; w = .5 + .5 * np.cos((t + .02 * np.sin(th * 5)) * 6.283 * 5.5); c = ramp(['#8ff2e4', '#2fd2ca', '#12a0a8', '#0d8490', '#1a9a98', '#7fd8b8', '#d8a050', '#a8481c'], np.clip(t, 0, 1)); c = mix(c, X_('#e6fffa'), smooth(.72, .98, w) * smooth(.85, .5, t) * .75); return c, .003 * w, np.full(len(t), .10), c * lerp(.60, .30, t)[:, None]
PAINT.update(fire=p_fire, wisp=p_steam, foam=lambda p, t, x, P, N: (ramp(['#7fe9de', '#e9fffb', '#ffffff'], t), 0 * t, np.full(len(t), .6), np.tile(V(.10, .16, .16), (len(t), 1))), steam=p_steam, coal=p_coal, column=p_column, water=p_water)
FACE = [(-.10, .086), (.0, .086), (.034, .110), (.078, .112), (.116, .084), (.130, .030), (.124, -.030), (.106, -.085), (.076, -.135), (.040, -.168), (.0, -.182), (-.10, -.182)]
SG_ = [('faR', S_, E_, .112), ('fbR', E_, W_, .085), ('baR', A_, N_, .135), ('bbR', N_, F_, .085)]
def seg(A):
    """Which part of the body a point belongs to: 0 to 3 the limbs, 4 trunk. And the direction the fur lies in."""
    D = []; T = []
    for _, p, q, r in SG_: d = q - p; t = np.clip((A - p) @ d / (d @ d), 0, 1); D.append(np.linalg.norm(A - p - t[:, None] * d, axis=1) / r); T.append(unit(d))
    tr = np.min(np.linalg.norm(A[:, None] - np.array([[0, .36, -.36], [0, .60, -.26], [0, .80, -.08], [0, .92, .06]])[None], axis=2) / V(.262, .262, .285, .20), 1); D.append(tr); return np.argmin(np.array(D), 0), np.array(T + [V(0, -1., -.35)])
def region(A):
    """hands, feet, belly: here the lava skin is naked"""
    hand_ = (A[:, 1] < W_[1] + .015) & (A[:, 2] > .135); foot_ = (A[:, 1] < .115) & ~hand_; be = np.linalg.norm((A - V(0, .60, .10)) / V(.150, .30, .16), axis=1); return hand_, foot_, be
def paint(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; n1, n2 = noise3(P, 5., 3) - .5, noise3(P, 38., 3) - .5; hd = np.linalg.norm(P - HC, axis=1) < .30 * H; ha_, fo_, be = region(A)
    gl = np.clip(.16 + .9 * smooth(1.25, .55, be) + .5 * smooth(.50, .26, A[:, 1]) * (ha_ | fo_ | (A[:, 2] > .1)), 0, 1) * smooth(.24, .52, noise3(P + 7, 3.2, 2)); c, hm, ro, em = stone(P, N, .165, gl * .75); fm = smooth(1.0, 1.25, be) * ~ha_ * ~fo_ * ~hd; c = mix(c, X_('#4a4140'), fm * .62); hm = hm * (1 - .6 * fm)
    # naked palms and soles: the stone gets hotter towards the knuckles
    ho = np.where(ha_, smooth(W_[1], .02, A[:, 1] + .05 * n1), np.where(fo_, smooth(-.10, .16, A[:, 2] + .05 * n1), 0)); ec = ramp(['#2c1214', '#541a14', '#8e2a14', '#c8481a', '#ee7a30'], ho * .92); c = mix(c, ec, smooth(.0, .30, ho)); em = em * (1 - .6 * smooth(.0, .4, ho))[:, None] + ec * (smooth(.25, 1., ho) * .10)[:, None]; hm = hm * (1 - .55 * smooth(0, .3, ho)) - .0022 * smooth(.5, .9, .5 + .5 * np.cos(noise3(P, 9., 2) * 60)) * smooth(.1, .4, ho)
    # face: a naked heart of lava skin. Calm in the middle, at the rim it cools and cracks
    fd = poly(x, y, FACE); face = smooth(.006, -.004, fd + .006 * n2) * (z > .0) * hd; ear = smooth(1.15, .98, np.linalg.norm(((A - EO) @ ER) / (V(.044, .058, .030) * H), axis=1)) * hd; s = ramp(['#4a0e10', '#8a1a12', '#c6341a', '#e85a24', '#f47c38'], np.clip(.50 - 1.2 * (y + .02) + .42 * n1 + 1.1 * np.clip(z - .17, -.04, .1), 0, 1)); dk = lambda c0, r: smooth(1.25, .35, np.linalg.norm((Q - V(*c0)) / V(*r), axis=1))
    s = mix(s, X_('#4a0f0c'), dk((.066, .008, .185), (.060, .036, .08)) * .55); s = mix(s, X_('#a8280f'), dk((.0, -.052, .24), (.030, .020, .05)) * .55); s = mix(s, X_('#f0783a'), np.clip(dk((.094, -.046, .16), (.040, .034, .06)) * .45 + dk((0, -.092, .25), (.056, .026, .05)) * .40 + dk((.045, .078, .185), (.050, .014, .05)) * .45, 0, 1))
    _, ic, ce = cracks(P, .052, 5, .6, .05); rim = smooth(-.034, -.004, fd) * (z > 0); cr = smooth(.10, .02, ce) * rim; s = mix(s, X_('#3a0c0c'), rim * .55 * smooth(.25, .75, ic)); s = mix(s, X_('#ff8a30'), cr * .55); fold = smooth(.55, .95, np.cos((y - .55 * np.abs(x - .02)) * 330 + 3 * n1)) * dk((.062, -.034, .19), (.050, .026, .05)); s = s * (1 - .28 * fold)[:, None]
    dy = q[:, 1] - lipy(q[:, 0]); lip = smooth(1., .30, np.abs(dy) / (.0034 * (1 - .75 * smooth(.046, .070, x)))) * (z > .1) * (x < .072); nost = smooth(1.2, .8, np.linalg.norm((Q - V(.0125, -.0585, .250)) / V(.0085, .0055, .03), axis=1)); s = mix(s, X_('#2a0608'), np.clip(lip * .85 + nost, 0, 1) * .95); s = s * (1 + .5 * n2)[:, None]
    fr = np.maximum(face, ear * .999); em = em * (1 - fr)[:, None] + (s * (.10 + .10 * smooth(.2, .8, n1 + .5))[:, None] + X_('#ff7a20') * (cr * .40)[:, None]) * fr[:, None]; c = mix(c, s, fr); hm = lerp(hm, .0011 * n2 - .0030 * cr - .0018 * fold - .0016 * lip, fr); ro = lerp(ro, .62, fr); ed_ = hd * (1 - fr); c = mix(c, X_('#5a2018'), ed_ * .9); em = em * (1 - ed_)[:, None] + X_('#ff4a18') * (ed_ * smooth(.0, .12, y) * .30)[:, None]
    # light of the springs on stone and fur round them
    for c_, rx, rz, _, _ in POOLS: d = np.linalg.norm((A - c_ - V(0, .02, 0)) / V(rx * 1.7, .16, rz * 1.7), axis=1); g = np.exp(-d ** 2) * ~hd; c = mix(c, X_('#2b272c'), np.clip(g * 1.5, 0, .92)); em = em * (1 - np.clip(g * 1.3, 0, .85))[:, None] + X_('#1fc8c0') * (g * .035)[:, None]      # wet dark basalt between the columns, only a breath of the water's light
    return c, hm, ro, em
for bn, p, d, u, k in NAILS: Q = np.stack([unit(np.cross(d, u)), d, u], 1); ball(p, k, 'nail', bn, True, (.80, 1.15, .42), Q)
K.coat('#2b2126', '#2b2126', '#2b2126')
# ================= short thick fur, ash grey, embers at the tips where the light catches it
def _keep(P, N):
    ha_, fo_, be = region(P); hd = np.linalg.norm(P - HC, axis=1) < .285 * H; dry = np.ones(len(P), bool)
    for c_, rx, rz, _, _ in POOLS: dry &= ~((np.hypot((P[:, 0] - c_[0]) / (rx + .17), (P[:, 2] - c_[2]) / (rz + .17)) < 1) & (P[:, 1] > c_[1] - .22))
    return dry & ~hd & ~ha_ & ~fo_ & (be > 1.05) & (P[:, 0] > .012)
def _flow(P, N): i, T = seg(P); f = T[i]; f = np.where((i == 4)[:, None], V(0, -1, -.30) + N * V(.55, 0, .25), f); return f
def _pal(P, N): i, _ = seg(P); z = noise3(P, 7., 2); return np.where((N[:, 1] < -.25) | (i == 3), 'ashd', np.where(((i == 1) | (i == 0) & (P[:, 1] < .72)) & (z > .42) | (z > .62), 'ashe', 'ash'))
def _bone(P, N): i, _ = seg(P); return np.where(i < 4, np.array(['faR', 'fbR', 'baR', 'bbR', ''])[i], np.where(P[:, 1] > .86, 'neck', np.where(P[:, 1] > .70, 'chest', np.where(P[:, 1] > .48, 'spine', 'hips'))))
pelt(K, (0, .06, -.80), (.72, 1.25, .62), _keep, _flow, lambda P, N: np.where(seg(P)[0] < 4, .080, .110), lambda P, N: np.where(seg(P)[0] < 4, .0160, .0190), _bone, _pal, lift=.30, width=.125, sag=.12, m=3, sway=.18, name='ash fur', n0=90000)
# ================= soft skinning: a lock leaves the head stiff and gets looser towards its scroll
def reweigh(v, w, bn):
    bi = {q: i for i, q in enumerate(bn)}; Q = np.vstack([l[0] for l in LOCKS]); tq = np.concatenate([l[1] for l in LOCKS]); W_l = np.concatenate([l[3] for l in LOCKS]); li = np.repeat(np.arange(len(LOCKS)), [len(l[0]) for l in LOCKS]); d, j = cKDTree(Q).query(v); own = w[:, [bi[q] for q in ('head', 'jaw', 'chest')]].max(1) > .999; m = own & (d < W_l[j] * 1.25) ; w = w.copy()
    for i in np.unique(li[j[m]]):
        z = np.nonzero(m & (li[j] == i))[0]; bs = LOCKS[i][2]; t = np.clip(tq[j[z]], 0, 1)
        if w[z][:, bi[bs[0]]].min() < .5: z2 = w[z, bi[bs[0]]] > .5; z, t = z[z2], t[z2]
        w[z] = 0
        if len(bs) == 2: k = smooth(.08, .60, t); w[z, bi[bs[0]]] += 1 - k; w[z, bi[bs[1]]] += k
        else: k, k2 = smooth(.05, .40, t), smooth(.42, .80, t); w[z, bi[bs[0]]] += 1 - k; w[z, bi[bs[1]]] += k * (1 - k2); w[z, bi[bs[2]]] += k * k2
    return w
SAGE = 512
def steamtex():
    """Four strips of vapour, side by side: soft streams that split and thin out upwards."""
    y, x = np.mgrid[0:SAGE, 0:SAGE] / SAGE; c_ = np.minimum((x * 4).astype(int), 3); u = x * 4 - c_; v = 1 - y; P = lambda k, a, b_, o: noise3(np.stack([u * a + o + c_ * 7.7, v * b_ - o, c_ * 3.3 + 0 * u], -1).reshape(-1, 3), k, 3).reshape(x.shape); sw = .16 * np.sin(v * 5.2 + c_ * 1.9) * v + .20 * (P(1., 1.5, 3., 2.) - .5); q = (u - .5 - sw) / lerp(.17, .30, v); core = np.exp(-(np.abs(q) ** 2.2) * 1.1); st_ = P(1., 5.5, 2.6, 5.); a = core * smooth(.18, .74, .45 * core + st_ * .75 - .30 * v); a = a * smooth(.02, .42, v) * smooth(.97, .40, v) * smooth(.03, .34, u) * smooth(.97, .66, u); a = np.clip(a * 1.0, 0, .32); c = ramp(['#ffd9a0', '#f8e9d2', '#eef3ee', '#e4f5f5', '#dffaf8'], np.clip(v * 1.2 + .25 * (st_ - .5), 0, 1).ravel()).reshape(*x.shape, 3); return Image.fromarray((np.dstack([srgb(c), a]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), Image.fromarray((srgb(c * .16).clip(0, 1) * 255 + .5).astype(np.uint8))
VR = np.random.default_rng(5); RIB = []
def ribbon(p, go, L_, w0, w1, bones, face=None, tw=.9, n=12):
    """p root, go flow, w0/w1 half width at the foot and at the top, face: which way it looks."""
    p = V(*p); C = [p]; ph = VR.uniform(0, 6.28); g_ = go if callable(go) else (lambda P, u, q=unit(V(*go)): q)
    for i in range(n - 1): u = (i + .5) / n; d = unit(g_(C[-1], u) + V(.35 * np.sin(u * 6 + ph), 0, .25 * np.cos(u * 5 + ph)) * u); C.append(C[-1] + d * L_ / (n - 1))
    C = np.array(C); T = unit3(np.gradient(C, axis=0)); F0 = unit(V(*face) if face is not None else V(p[0], .0, p[2] + .35)); t = np.linspace(0, 1, n); A0 = unit3(np.cross(T, F0)); N0 = unit3(np.cross(A0, T)); a = tw * np.sin(t * 3. + ph) * t; S_a = A0 * np.cos(a)[:, None] + N0 * np.sin(a)[:, None]; w = lerp(w0, w1, t ** .8); k = np.linspace(-1, 1, 5); v = (C[:, None] + S_a[:, None] * (k[None] * w[:, None])[..., None] + N0[:, None] * ((1 - k ** 2)[None] * w[:, None] * .30)[..., None]).reshape(-1, 3); c = VR.integers(4); fl = VR.integers(2); uv = np.stack([(c + .02 + .96 * np.tile((1 - k if fl else k + 1) / 2, n)) / 4, 1 - np.repeat(t, 5) * .996 - .002], 1); f = np.array([x for i in range(n - 1) for j in range(4) for o in [i * 5 + j] for x in ([o, o + 1, o + 5], [o + 1, o + 6, o + 5])]); f = f if (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) @ F0).sum() > 0 else f[:, ::-1]; RIB.append((v, f, uv, np.repeat(t, 5), bones)); Cm = np.repeat(C, 5, 0); o9 = v - Cm; Tm = np.repeat(T, 5, 0); RIB.append((Cm + np.cross(Tm, o9), f, np.c_[(np.floor(uv[:, 0] * 4) + 1 - (uv[:, 0] * 4) % 1) / 4, uv[:, 1]], np.repeat(t, 5), bones))
HD = ('head', 'veilA', 'veilB')
for x, y, z, L_, w, off in ((.0, 1.54, .22, .95, .30, (.05, 0, .2)), (-.20, 1.46, .23, .85, .26, (-.30, 0, .15)), (.24, 1.44, .25, .80, .26, (.32, 0, .15))): ribbon((x + AX(y)[0] * .7, y, z), crown(.8, off), L_, w * .7, w, ('veilA', 'veilB'))
for sg in (1, -1):
    c_ = POOLS[0][0]
    for dx, dz, L_, w, sx in ((.02, .05, .52, .105, .35), (.07, -.05, .66, .120, .55), (-.05, -.08, .60, .100, .12)): ribbon((c_ + V(dx, .02, dz)) * V(sg, 1, 1), V(sx * sg, 1, -.10), L_, w * .8, w * 1.3, ('chest', 'chest'), face=(.3 * sg, 0, 1))
for x, z, L_, w, dx in ((-.12, -.36, .85, .15, -.25), (.13, -.32, .90, .16, .28), (.0, -.44, .75, .15, .02)): ribbon((x, 1.05, z), V(dx, 1, -.30), L_, w, w * 1.4, ('chest', 'veilD'), face=(.4, 0, -1 if x == 0 else 1))
ribbon((.02, .82, -.62), V(.05, 1, -.45), .50, .10, .15, ('spine', 'spine'), face=(.3, 0, -1))
def steam(bn, bi, one):
    V_, F_, U_, W_ = [], [], [], []; m = 0
    for v, f, uv, t, bs in RIB:
        w = np.zeros((len(v), len(bn)), np.float32); k = smooth(0, .7, t); w[:, bi[bs[0]]] += 1 - k; w[:, bi[bs[-1]]] += k; V_.append(v); F_.append(f + m); U_.append(uv); W_.append(w); m += len(v)
    v, f = np.vstack(V_), np.vstack(F_); c, e = steamtex(); return dict(name='steam', v=v, n=kit_.normals(v, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=c, emit=e, rough=.95, double=True)
def fire_card(bn, bi, one, S=512):
    """Clear fire: sheets with soft edges that wrap round the solid hearts, reach further than they do and fray at the tip. The same sheets burn on the coals."""
    V_, F_, U_, W_ = [], [], [], []; k = 0; Z_ = np.random.default_rng(31)
    for P, wd, bs, nr, st in TON:
        C = catmull(np.vstack([P, P[-1:] + (P[-1:] - P[-3:-2]) * 1.4]) if bs[0][:3] != 'orb' else P, 20); n = len(C); u = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); w9 = np.maximum(np.interp(u, np.linspace(0, 1, len(wd)), wd), wd.max() * .40) * 1.62 if bs[0][:3] != 'orb' else np.interp(u, np.linspace(0, 1, len(wd)), wd); N0 = unit3(np.array([np.interp(u, np.linspace(0, 1, len(nr)), nr[:, i]) for i in range(3)]).T + 1e-6); A0 = unit3(np.cross(T, N0)); N0 = np.cross(A0, T); x = np.linspace(-1, 1, 5); co, fl = Z_.integers(4), Z_.integers(2)
        bow = .62 if bs[0][:3] != 'orb' else 0.; v = (C[:, None] + A0[:, None] * (x[None] * w9[:, None])[..., None] + N0[:, None] * ((bow * (1 - x[None] ** 2) - .12 * bow) * w9[:, None] * .8)[..., None]).reshape(-1, 3); f = np.array([t for i in range(n - 1) for j in range(4) for o in [i * 5 + j] for t in ([o, o + 1, o + 5], [o + 1, o + 6, o + 5])]); xx = np.tile((1 - x if fl else x + 1) / 2, n); w = np.zeros((len(v), len(bn)), np.float32); t9 = np.repeat(u, 5)
        if len(bs) == 1: w[:, bi[bs[0]]] = 1
        elif len(bs) == 2: q = smooth(.08, .60, t9); w[:, bi[bs[0]]] += 1 - q; w[:, bi[bs[1]]] += q
        else: q, q2 = smooth(.05, .40, t9), smooth(.42, .80, t9); w[:, bi[bs[0]]] += 1 - q; w[:, bi[bs[1]]] += q * (1 - q2); w[:, bi[bs[2]]] += q * q2
        V_.append(v); F_.append(f + k); U_.append(np.c_[(co + .02 + .96 * xx) / 4, .003 + .994 * t9]); W_.append(w); k += len(v)
    y, x = np.mgrid[0:S, 0:S] / S; ci = np.minimum((x * 4).astype(int), 3); x = (x * 4 - ci) * 2 - 1; ph = np.array([.3, 2.1, 4.0, 5.2])[ci]; fq = np.array([1.1, 1.4, 1.2, .9])[ci]; ns = lambda a, b_, o: noise3(np.stack([x * a + ci * 7.3, y * b_, 0 * x + o], -1).reshape(-1, 3), 2.4, 3).reshape(S, S) - .5
    n1, n2 = ns(1.4, 2.4, 0.), ns(4.5, 1.8, 3.); c0 = .22 * np.sin(y * 6.283 * fq + ph) * y + .18 * n1; w0 = .86 * np.clip(y / .12, 0, 1) ** .4 * np.clip(1 - y, 0, 1) ** .60 + .004; d = np.abs(x - c0) / w0; w2 = .42 * smooth(.35, .50, y) * np.clip((.90 - y) / .4, 0, 1) ** .7 + .003; d2 = np.abs(x - c0 - (.36 + .5 * (y - .4)) * np.where(ci % 2 == 0, 1, -1)) / w2; d = np.minimum(d, d2) + .75 * n2 * smooth(.05, .5, y)
    c = ramp(['#ffeeb0', '#ffd24a', '#ff9e1a', '#ff6c08', '#ec4204', '#c41c06', '#9a1206'], np.clip(y * 1.06 + .36 * np.clip(d, 0, 1) - .07, 0, 1).ravel()).reshape(S, S, 3); a = smooth(1.0, .30, d) * smooth(.03, .26, y) * smooth(1., .62, y) * smooth(1., .84, np.abs(x)) * lerp(.80, .92, y); q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8); v, f = np.vstack(V_), np.vstack(F_)
    return dict(name='steam_fire', v=v, n=kit_.normals(v, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=Image.fromarray(np.dstack([q(srgb(c * .24)), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb(c * .60))), rough=.9, double=True)
SEE = 'steam_' if sys.argv[1].endswith('x.glb') else ''      # my preview only knows see-through things by this name; in the game fall_ and film_ move by themselves
def water_card(bn, bi, one, S=256):
    """Clear water with bright threads: you see his arms through it."""
    y, x = np.mgrid[0:2 * S, 0:S] / S; an = x * 2 * PI; Q = np.stack([np.cos(an) * 1.3, np.sin(an) * 1.3, y * 1.1], -1).reshape(-1, 3); s1, s2 = noise3(Q * V(1, 1, .45), 3.2, 3).reshape(x.shape), noise3(Q * V(1, 1, .3) + 4, 8., 2).reshape(x.shape); v = y / 2; th = smooth(.52, .72, .6 * s1 + .4 * s2 + .22 * smooth(.6, 1, v)); c = mix(ramp(['#0f9aa4', '#33d3c9', '#a5f6ea'], np.clip(s1.ravel() * 1.2 - .1, 0, 1)).reshape(*x.shape, 3), V(.95, 1, 1), th * .9); a = np.clip(.40 + .50 * th, 0, .92) * smooth(0, .16, v); q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8); V_, F_, U_, W_ = [], [], [], []; k = 0
    for pts, rad, bone in JET: n, sg = 26, 8; v3, f, t = kit_.sweep(pts, rad, n=n, seg=sg, up=tuple(np.cross(unit((np.array(pts[-1]) - np.array(pts[0])) * V(1, 0, 1)), V(0, 1, 0))), flat=.34); uv = np.c_[np.r_[np.tile(np.abs(np.arange(sg) / sg * 2 - 1), n), .5] * .96 + .02, np.clip(t, .002, .998)]; V_.append(v3); F_.append(np.asarray(f) + k); U_.append(uv); W_.append(one(len(v3), bone)); k += len(v3)
    v3, f = np.vstack(V_), np.vstack(F_); return dict(name=SEE + 'fall_spring', v=v3, n=kit_.normals(v3, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=Image.fromarray(np.dstack([q(srgb(c)), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb(c * .22))), rough=.12, double=True)
def pool_card(bn, bi, one, S=256):
    """The skin of the boiling pools: rings that run outward, clear in the middle, white where they touch the stone."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1.) * 2 - 1; r = np.hypot(x, y); an = np.arctan2(y, x); n1 = noise3(np.stack([x * 1.6, y * 1.6, 0 * x], -1).reshape(-1, 3), 1.8, 3).reshape(S, S) - .5; w9 = .5 + .5 * np.cos((r + .10 * n1) * 6.283 * 4.); wh = np.clip(smooth(.75, .98, w9) * .55 + smooth(.80, .98, r + .12 * n1), 0, 1); c = mix(ramp(['#8ff5e6', '#33d3c9', '#12a3aa'], r.ravel().clip(0, 1)).reshape(S, S, 3), V(.95, 1, 1), wh); a = np.clip(.22 + .70 * wh, 0, .92) * smooth(1.0, .96, r); q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8); V_, F_, U_, W_ = [], [], [], []; k = 0
    for c_, rx, rz, mir, _ in POOLS:
        for sg in ((1, -1) if mir else (1,)):
            R9, A9 = np.meshgrid(np.linspace(0, 1, 9), np.arange(33) / 32 * 2 * PI, indexing='ij'); v = np.stack([c_[0] * sg + R9 * (rx + .010) * np.cos(A9), c_[1] + .004 + (DM[0] if mir else DM[1]) * (1 - R9 ** 2) ** 1.5, c_[2] + R9 * (rz + .010) * np.sin(A9)], -1).reshape(-1, 3); f = np.array([t for i in range(8) for j in range(32) for o in [i * 33 + j] for t in ([o, o + 1, o + 33], [o + 1, o + 34, o + 33])]); f = f if np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])[:, 1].sum() > 0 else f[:, ::-1]
            V_.append(v); F_.append(f + k); U_.append(np.c_[.5 + .49 * (R9 * np.cos(A9)).ravel(), .5 + .49 * (R9 * np.sin(A9)).ravel()]); W_.append(one(len(v), 'chest' if c_[2] > -.5 else 'spine')); k += len(v)
    v, f = np.vstack(V_), np.vstack(F_); return dict(name=SEE + 'film_pool', v=v, n=kit_.normals(v, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=Image.fromarray(np.dstack([q(srgb(c)), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb(c * .22))), rough=.10, double=True)
K.extra = [pool_card, water_card, fire_card, steam]
import struct, json
_wg = kit_.write_glb
def write_glb(path, bones, parts, *a, **k):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), np.asarray(parts[0]['w'], float), bn).astype(np.float32); _wg(path, bones, parts + [g(bn, bi, one) for g in K.extra], *a, **k); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] in ('steam', 'fall_', 'film_'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
K.pose = dict(neck=[.02, .10, 0], head=[.02, .22, .04], faL=[-.22, .0, .06], fbL=[.10, 0, 0])
from wonder import wonder
wonder(K, ends=[('wisp', .45)], into='mist', shed=[('fire', .82)], flow=[('fire', .35), ('steam', .2)], trace='ripples', power=(0, 1.08, -.30), reach=.30)
K.alive = .10; K.save(tris=42000)
