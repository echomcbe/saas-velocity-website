"""FIRE 2. ONZARU, the Hot Spring Monk.
ONE IDEA: the hot spring itself, that sat down between two enemies one night and took the shape of a monkey to keep the peace.
Its story in its body: the pool everybody shared shines in his lap; the steam of that night is his mane, beard and shoulders and still rises from him; the coals he dropped in to keep the water hot circle him slowly, one lit after the other.
Impossible body: no fur anywhere. The mane is living flame, white gold at the root and clear at the edges, that ends in steam. The body is lava stone with the fire showing in its seams. Basalt columns grow out of the shoulders, with tiny pools on top.
Animal family: monkey: heart-shaped bare face, round ears, long arms, hands with thumbs, the way it sits.
FACE: calm and wise, big half-shut eyes; every iris is a ring of ripples on the spring.
HIS RING: the coals, a full circle floating round him. MOTIF: the scroll (ripple, curl, circle). COLOUR: gold and orange fire under white steam, warm black stone, ember skin; the one bright accent is the turquoise of the spring.
FLOW: everything rises from the water: light, steam, eyes.
Power: the boiling pool in his lap, two springs of scalding water leap out of it and fall back in drops and foam while his mane stands in flames and the coals race round him, Scalding Splash."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from eyes import alive
import kit as kit_, hero as hero_
GLOW = '#ff9a5a'; PI = np.pi; X_ = hexc; PAINT = {}
class Monk(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): f = PAINT.get(p.get('fn')); return f(p, t, x, P, N) if f else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(P, N)
K = Monk('fire_02'); b = K.b; B = b.bone; K.shade = (.60, .42, .46); R_ = np.random.default_rng(11)
for n in ('steam', 'wisp', 'coal', 'column', 'water', 'fall', 'trail', 'pud', 'foam', 'flame', 'fire', 'fur'): K.pal(n, ['#ffffff']); K.pals[n]['fn'] = n
K.pal('nail', ['#1d1014', '#2c1a1c', '#4a2c28'], rough=.45)
# ================= body of stone: broad shoulders, long heavy arms, small folded legs
H = K.H = 1.54; K.S, K.L = 1.2, .4; HC = K.hc = V(0, 1.262, .190); h = K.h
B('root', None, [0, 0, 0]); B('perch', 'root', [0, .30, .32]); B('hips', 'root', [0, .28, -.22]); B('spine', 'hips', [0, .52, -.20]); B('chest', 'spine', [0, .76, -.16]); B('neck', 'chest', [0, 1.00, -.06]); B('head', 'neck', HC + V(0, -.12, -.14) * H); B('jaw', 'head', HC + V(0, -.10, .02) * H)
for n, p, q in (('veilA', 'head', (0, 1.62, -.12)), ('veilB', 'veilA', (-.06, 1.98, -.22)), ('veilR', 'head', (.34, 1.34, -.02)), ('veilL', 'head', (-.34, 1.34, -.02)), ('veilC', 'jaw', (0, .92, .30)), ('veilD', 'chest', (0, 1.16, -.42))): B(n, p, q)
K.nk = [V(0, 1.0, -.06), HC]; K.nb = K.nk[0]; K.tail = [V(0, .2, -.5), V(0, .2, -.6)]
b.ell('hips', [0, .27, -.20], [.300, .270, .290], .08); b.ell('spine', [0, .54, -.18], [.265, .300, .245], .10); b.ell('chest', [0, .84, -.13], [.310, .235, .235], .10); b.ell('chest', [.205, .955, -.08], [.170, .135, .160], .08); b.cap('neck', [0, .98, -.08], HC + V(0, -.05, -.09), .180, .165, .10)
S_, E_, W_ = V(.325, .960, -.055), V(.590, .600, .030), V(.405, .455, .365); A_, N_, F_ = V(.175, .26, -.12), V(.500, .375, .185), V(.385, .105, .400)
for q, p, j in (('fa', 'chest', S_), ('fb', 'fa', E_), ('fc', 'fb', W_), ('ba', 'hips', A_), ('bb', 'ba', N_), ('bc', 'bb', F_)): K.pair(q, p, j)
b.cap('faR', S_, E_, .118, .092, .05); b.ell('faR', lerp(S_, E_, .40) + V(.015, 0, .01), [.115, .19, .118], .04, align(E_ - S_)); b.cap('fbR', E_, W_, .092, .070, .03); b.ell('fbR', lerp(E_, W_, .40), [.118, .185, .114], .04, align(W_ - E_))
b.cap('baR', A_, N_, .150, .112, .07); b.ell('baR', lerp(A_, N_, .5), [.140, .22, .140], .05, align(N_ - A_)); b.cap('bbR', N_, F_, .105, .068, .04); b.ell('bbR', lerp(N_, F_, .40), [.100, .15, .100], .04, align(F_ - N_))
NAILS = []
def ball(c, r, pal, bone, mirror=True, sq=(1, 1, 1), R=None, n=8, m=10):
    a, b_ = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 2 * PI; v = np.stack([np.outer(np.cos(a), np.cos(b_)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b_))], 2)[1:-1].reshape(-1, 3); v = np.vstack([v, [0, -1, 0], [0, 1, 0]]) * V(*sq) * r; v = v if R is None else v @ np.asarray(R).T; q = n - 2; f = [x for i in range(q - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, (i + 1) * m + j, i * m + k], [i * m + k, (i + 1) * m + j, (i + 1) * m + k])] + [[q * m, j, (j + 1) % m] for j in range(m)] + [[q * m + 1, (q - 1) * m + (j + 1) % m, (q - 1) * m + j] for j in range(m)]; f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where(((g * v[f].mean(1)).sum(1) > 0)[:, None], f, f[:, ::-1]); K.parts.append(((v + c, f, np.c_[np.clip((v[:, 1] / r / sq[1] + 1) / 2, 0, 1) * .9995 + 2 * K.T(pal), np.zeros(len(v))]), 8, bone, mirror))
def hand(bn, w, d, f, k=1., curls=(.30, .22, .26, .36), add=(.42, .36)):
    d = unit(d); f = unit(f - d * np.dot(f, d)); s = np.cross(d, f); s = s if s[1] > 0 else -s; q = lambda x, u, z: w + (s * x + d * u + f * z) * k; Q = np.stack([s, d, f], 1); fr = lambda a: d * np.cos(a) - f * np.sin(a)
    b.ell(bn, q(0, .010, 0), V(.050, .054, .044) * k, .03, Q); b.ell(bn, q(0, .078, .004), V(.066, .078, .036) * k, .03, Q)
    for i, (x, l, c0) in enumerate(zip((-.0525, -.0180, .0165, .0510), (.106, .122, .116, .098), curls)):
        p = q(x, .134 - .010 * abs(i - 1.3), .002); sp = s * (x * 3.4); a = c0; b.ell(bn, p + f * .007 * k, V(.0178, .024, .0195) * k, .008, Q)
        for j, (g, r0, r1) in enumerate(((.42, .0160, .0152), (.32, .0158, .0140), (.26, .0144, .0112))): e_ = p + (unit(fr(a) + sp * (1 if j == 0 else .3))) * l * g * k; b.cap(bn, p, e_, r0 * k, r1 * k, .004 if j == 0 else .0025); b.ell(bn, e_, V(1, 1, 1) * r1 * 1.12 * k, .003) if j < 2 else None; p = e_; a += (*add, 0)[j]
        NAILS.append((bn, p + f * np.cos(a) * .0100 * k + d * np.sin(a) * .0100 * k + fr(a) * .001, fr(a), unit(f * np.cos(a) + d * np.sin(a)), .0098 * k))
    t0, t1, t2, t3 = q(.044, .040, .000), q(.092, .078, .000), q(.108, .118, -.008), q(.099, .150, -.020); b.cap(bn, t0, t1, .027 * k, .0220 * k, .015); b.cap(bn, t1, t2, .0215 * k, .0195 * k, .004); b.cap(bn, t2, t3, .0195 * k, .0155 * k, .004); dt = unit(t3 - t2); NAILS.append((bn, t3 + s * .008 * k + f * .006 * k, dt, unit(f + s), .0125 * k))
hand('fcR', W_, V(-.66, -.30, .69), V(.62, .30, .73), 1.36)
def foot(j, yaw=16., k=1.):
    a = np.radians(yaw); fd = V(np.sin(a), 0, np.cos(a)); sd = V(np.cos(a), 0, -np.sin(a)); q = lambda x, y, z: V(j[0], 0, j[2]) + (sd * x + fd * z + V(0, y, 0)) * k; R = rot(0, yaw)
    b.ell('bcR', q(0, .050, -.040), V(.050, .050, .060) * k, .035, R); b.cap('bcR', q(0, .075, .010), q(.004, .050, .110), .058 * k, .048 * k, .04); b.ell('bcR', q(.006, .040, .125), V(.076, .040, .066) * k, .03, R)
    for i, (x, l, r) in enumerate(((-.036, .094, .0245), (-.002, .102, .0245), (.032, .094, .0230), (.062, .078, .0210))): p, m_, e_ = q(x, .038, .170), q(x * 1.12, .046, .170 + l * .5), q(x * 1.18, .025, .170 + l); b.cap('bcR', p, m_, r * k, r * .96 * k, .010); b.cap('bcR', m_, e_, r * .96 * k, r * .82 * k, .004); NAILS.append(('bcR', e_ + V(0, .015, 0) * k + fd * .009 * k, unit(fd - V(0, .45, 0)), unit(V(0, 1, 0) + fd * .5), .0138 * k))
    p, m_, e_ = q(-.045, .042, .050), q(-.096, .042, .106), q(-.108, .028, .164); b.cap('bcR', p, m_, .034 * k, .029 * k, .025); b.cap('bcR', m_, e_, .0285 * k, .0230 * k, .005); NAILS.append(('bcR', e_ + V(0, .016, 0) * k + fd * .009 * k, unit(fd - V(0, .45, 0)), unit(V(0, 1, 0) + fd * .5), .0155 * k))
foot(F_, 22., 1.12)
# ================= the pool in his lap: a stone bowl that the water itself has built up, one lip worn down where it runs over
PC, PR, PY = V(0, .335, .345), .265, .470
b.ell('perch', PC + V(0, .030, 0), [.285, .165, .260], .03)
for i in range(22):
    a = i / 22 * 2 * PI; r = 1 + .05 * np.cos(a * 11); lo = np.exp(-(np.angle(np.exp(1j * (a - PI / 2))) / .40) ** 2); b.ell('perch', PC + V(np.cos(a) * .262 * r, .128 - .035 * lo, np.sin(a) * .238 * r), [.040, .034, .040], .022)
b.cut('perch', PC + V(0, .205, 0), V(.235, .150, .212), .020)
# ================= the head: a designed monkey face, a heart of ember skin
c, e = K._c, K._e; K.nz = .30; K.nos = []
e('head', (0, .060, -.055), (.190, .172, .205), .06); e('head', (0, .008, .085), (.152, .150, .118), .06)
c('head', (0, .104, .165), (.120, .084, .110), .028, .022, .045); e('head', (.098, -.050, .105), (.062, .060, .075), .045)      # one soft brow arch, round cheeks
e('head', (0, -.088, .186), (.074, .054, .096), .040); e('head', (0, -.004, .205), (.018, .046, .036), .022); e('head', (.017, -.042, .266), (.022, .015, .022), .014); e('jaw', (0, -.150, .172), (.046, .024, .072), .030)
b.cut('head', h(.082, .014, .240), V(.086, .046, .046) * H, .026 * H, rot(0, 22, -4)); b.ell('head', h(.077, .010, .152), V(.066, .054, .044) * H, .012 * H)
LX, LY = [0, .014, .032, .050, .064, .080, .14], [-.1140, -.1165, -.1160, -.1095, -.1000, -.0880, -.075]; lipy = lambda x_: PchipInterpolator(LX, LY)(np.clip(np.abs(x_), 0, .14))
for x_ in np.linspace(.0, .062, 15): b.cut('jaw', h(x_, lipy(x_), .252 - x_ * .3), V(.0100, .0028 * (1 - .6 * (x_ / .062) ** 3), .100) * H, .005 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(0, x_ - .004)), .008))))
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.10, .36)
ER = rot(0, 26, -16); EO = h(.236, .044, .010); b.ell('head', EO, V(.066, .086, .030) * H, .016 * H, ER); b.cut('head', EO + ER @ V(.004, .002, .030) * H, V(.043, .060, .022) * H, .012 * H, ER)
EYES['monk'] = [(-1.04, -.30), (-.62, -.15), (.0, -.09), (.62, -.14), (1.12, -.34), (.80, -.58), (.26, -.70), (-.26, -.69), (-.76, -.54)]
RIP = V(-.06, -.34, .52)
def ripple_eye(x, y, shape, **k):
    """The iris is the pool seen from above: rings running out from the middle."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = RIP; r = np.hypot(x - ix, y - iy) / ir; w = .5 + .5 * np.cos((r - .10) * 6.283 * 3.3); I = ramp(['#9af0c8', '#38cfc0', '#128f98', '#0a5f6c', '#063f4b'], np.clip(r, 0, 1).ravel()).reshape(*n, 3); I = mix(I, X_('#a8f6e4'), smooth(.60, 1., w) * smooth(1., .3, r) * .16); I = I * (1 - .24 * smooth(.45, .0, w))[..., None]; I = mix(I, X_('#ffb45a'), smooth(.42, .26, r) * .45); pu = smooth(.275, .235, r); I = mix(I, X_('#041a20'), pu); e = I * (.55 * (1 - pu) * smooth(1., .75, r))[..., None]
    W = mix(np.broadcast_to(X_('#4a1016'), I.shape), I, smooth(1.03, .97, r)); c = mix(W, X_('#02161a'), smooth(.90, .98, r) * smooth(1.08, 1.0, r) * .9); e = e * smooth(1., .92, r)[..., None]; sh = smooth(-.34, .02, d) * smooth(-.15, .25, y); c = c * (1 - .55 * sh)[..., None]; e = e * (1 - .6 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#24070b'), c.shape), c, inn); e = e * inn[..., None]; up = .15 * (.45 + .85 * smooth(-.30, .15, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.26, .26), calm=.35, glow=.60)
hero_.eye_paint = ripple_eye
K.look('monk', at=(.077, .012, .208), look=(.24, -.04, .97), size=.0790, tilt=-1, lid=.0)
_ey = K._eyes; K._eyes = lambda *a, **k: (lambda q: {**q, 'v': q['v'] + q['n'] * .0055 * H})(_ey(*a, **k))      # the eye lies a touch in front of the skin
def lid(off, r, d_, k, up=True):
    q = K.dec[0]; pts = EYES['monk'][:5] if up else [EYES['monk'][i] for i in (0, 8, 7, 6, 5, 4)]; p = catmull([(x_, y_, 0) for x_, y_ in pts], 9)[:, :2]; o = q['o'] + (q['u'] * (p[:, :1] * 1.05) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * ((d_ - (.012 if up else .034) * smooth(.45, 1.15, p[:, :1])) * H)
    for i in range(8): b.cap('head', o[i], o[i + 1], r * H * (1 - .30 * abs(i - 4) / 4), r * H * (1 - .30 * abs(i - 3) / 4), k * H)
lid(.24, .0185, .021, .005); lid(.50, .0150, .010, .016); lid(-.27, .0095, .007, .010, up=False)
K.nline = catmull([V(0, .9, -.12), K.nk[0], HC], 40); K.bline = catmull([V(0, 1.0, -.1), V(0, .6, -.2), V(0, .25, -.3)], 40); K.freeze()
part = lambda *q: K.base[np.isin(K.base[:, 1], [b.names[z] for z in q])]; TORSO, SKULL = part('hips', 'spine', 'chest', 'neck'), part('head', 'jaw'); ARM = part('faR', 'fbR')
def hits(O, D, far=.9, A=None, n=180):
    A = K.base if A is None else A; O, D = [np.array(q) for q in np.broadcast_arrays(np.atleast_2d(np.asarray(O, float)), unit3(np.atleast_2d(np.asarray(D, float))))]; t = np.linspace(0, far, n); F = field(A, (O[:, None] + D[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), n); i = np.maximum(np.where((F > 0).any(1), np.argmax(F > 0, 1), n - 1), 1); q = np.arange(len(O)); f0, f1 = F[q, i - 1], F[q, i]; P = O + D * (t[i - 1] + (t[1] - t[0]) * np.clip(-f0 / (f1 - f0 + 1e-9), 0, 1))[:, None]; return P, grads(A, P)
# ================= steam: one flow. Flat, carved locks lie over each other like the clouds of a woodcut, sway together and roll up at the end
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
    lock(p, d0, go, L_, w * .74, side, curl * .62, cr=w * .80 if curl else None, bones=bones, pal=pal, thin=True, seg=12, **k); P, q, bs, W = LOCKS[-1]; W = W / .74; TON.append((P, W, bs, unit3(P - V(0, min(P[0][1], 1.45), -.10)), .95)); s_ = V(*side); g9 = R_.integers(2) * 2 - 1
    TON.append((P + (s_ * g9 * w * .95 + V(0, .05, 0)) * np.linspace(1, .4, len(P))[:, None], W * R_.uniform(.60, .80), bs, unit3(P - V(0, min(P[0][1], 1.45), -.10)), .75))
def onhead(x, y, z, o=(0, .02, -.03)): O = HC + V(*o) * H; P, N = hits(O, V(x, y, z), .8, SKULL); return P[0], N[0]
AX = lambda y: V(.02 + .34 * np.sin((y - 1.52) * 2.45), y, -.14 - .26 * (y - 1.4))                         # the axis of the great plume: a slow S
def crown(k, off): return lambda P, u: (AX(P[1] + .12) - AX(P[1])) / .12 + (AX(P[1]) + V(*off) * (1 + .45 * u) - P) * k
# the great plume over the head, drawn from the back to the front
for x, y, z, L_, w, sd, off, rl in ((.05, .9, -.8, 1.16, .200, -1, (.02, 0, -.12), .95), (-.45, .9, -.5, .96, .178, -1, (-.32, 0, -.06), .95), (.50, .9, -.5, 1.00, .180, 1, (.35, 0, -.06), 0), (-.16, 1, -.15, 1.02, .188, 1, (-.10, 0, .04), 0), (.28, 1, -.10, .78, .165, 1, (.21, 0, .08), .95), (-.46, 1, .02, .66, .150, -1, (-.36, 0, .10), 0), (.02, 1, .22, .66, .155, -1, (0, 0, .17), 0)):
    p, n = onhead(x, y, z); blaze(p, n + V(0, .35, -.12), crown(1.25, off), L_, w, (sd, 0, .08), rl, ('head', 'veilA', 'veilB'))
for sg in (1, -1):                                                                                    # the sides: out from the temples, then up
    for a, z, L_, w, up, rl in ((50, -.50, .82, .170, 1.45, 0), (80, -.45, .70, .160, .95, .95), (62, .0, .54, .138, 1.2, 0), (102, -.15, .46, .126, .62, 0)): a_ = np.radians(a); p, n = onhead(np.sin(a_) * sg, np.cos(a_), z); blaze(p, n * V(1, .7, .3) + V(sg * .5, .06, -.12), lambda P, u, up=up, sg=sg: V(sg * (.85 - .75 * u) - .10, up * (.25 + 1.3 * u), -.22), L_ * (1.06 if sg < 0 else .95), w, (sg * .9, .15, .1), rl, ('head', 'veilR' if sg > 0 else 'veilL'))
    for y, z, L_, w, up, rl in ((.36, .40, .38, .110, .95, 0), (.62, .05, .52, .132, 1.25, 0), (.10, -.42, .52, .134, .55, .95), (.70, -.50, .76, .152, 1.2, 0)): p, n = onhead(sg, y, z); blaze(p - n * .01, n * .7 + V(0, .25, -.45), lambda P, u, up=up, sg=sg: V(sg * (.42 - .30 * u), up * (.35 + 1.1 * u), -.95 + .35 * u), L_ * R_.uniform(.9, 1.12), w, (0, .35, -1), rl, ('head', 'veilR' if sg > 0 else 'veilL'))
def front(x, y): O = HC + V(x, y, .8) * H; t_ = np.linspace(0, 1.3, 420) * H; f_ = field(SKULL, O + V(0, 0, -1.) * t_[:, None]); i_ = np.nonzero(f_ < 0)[0]; return O - V(0, 0, 1.) * (t_[i_[0]] if len(i_) else .84 * H)
for a, L_, w, sg_ in ((0, .40, .098, -1), (27, .43, .100, 1), (-27, .38, .100, -1), (54, .42, .094, 1), (-54, .46, .094, -1)):      # the hairline: five tongues, combed back
    a_ = np.radians(a); p = front(np.sin(a_) * .150, np.cos(a_) * .126 - .002); blaze(p + V(0, -.004, -.030), V(np.sin(a_) * .9, np.cos(a_) * .9 + .1, .50), lambda P, u, a_=a_: V(np.sin(a_) * 1.05 + .12 * np.sin(u * 5), np.cos(a_) + .40 + .4 * u, -.62), L_, w, (sg_, .2, .1), 0, ('head', 'veilA' if abs(a) < 40 else 'veilR' if a > 0 else 'veilL'), bend=1.0, tk=.95)
p, n = onhead(0, .1, -1); blaze(p, n + V(0, .2, 0), V(.12, 1, -.62), .66, .150, (1, 0, -.5), 0, ('head', 'veilA'))
# down the back: rows of rolling locks, like the wave behind a wave
for y, xs, L_, w in ((.42, (-.14, .14), .46, .150), (.66, (-.24, .0, .24), .54, .160), (.90, (-.15, .15), .64, .165)):
    for x in xs: p, n = hits(V(x * .5, y, -.12), V(x * 1.2, .05, -1), .7, TORSO); p, n = p[0], n[0]; sd = np.sign(x + .01); blaze(p, n + V(0, .5, 0), V(x * 1.3 - .06, 1, -.30), L_ * R_.uniform(.85, 1.2), w, (sd, 0, -.4), .95 if x == 0 else 0, ('chest', 'veilD'))
# the beard: here the steam has cooled to water again. It runs down in waves to the pool
for x, y, L_, w, sd, tr, dx in ((0, -.152, .60, .092, -1, 1.1, .02), (.050, -.148, .50, .084, 1, 1.1, .16), (-.050, -.148, .51, .084, -1, 1.1, -.17), (.100, -.128, .36, .076, 1, 1.1, .42), (-.100, -.128, .37, .076, -1, 1.1, -.44)):
    O = HC + V(x, y, .05) * H; p, n = hits(O, V(x * 2, -.75, .55), .4, SKULL); p, n = p[0], n[0]; go = lambda P, u, dx=dx: V(dx + .24 * np.sin(u * 6.5) * (1 if dx >= 0 else -1), -1, .22 - .15 * u)
    lock(p, n + V(0, -.3, .25), go, L_, w, (sd, .2, .3), tr, bones=('jaw', 'veilC'), bend=1.2); lock(p + V(sd * .03, .015, -.02), n + V(sd * .15, -.3, .1), go, L_ * .84, w * .60, (sd, .2, .3), 0, bones=('jaw', 'veilC'))
# short fur on chin and cheeks: small flat tufts that run into the beard
for sg in (1, -1):
    for i, (x, y, L_, w) in enumerate(((.012, -.150, .085, .020), (.032, -.146, .090, .020), (.050, -.136, .095, .020), (.022, -.166, .080, .020), (.044, -.160, .085, .020), (.066, -.122, .100, .022), (.082, -.106, .105, .022), (.098, -.088, .105, .022), (.090, -.124, .095, .020), (.108, -.104, .095, .020))):
        q9 = front((x + .003 * np.sin(i * 7)) * sg, y); fl9 = field(SKULL, (q9 - V(0, 0, .004))[None])[0]
        if fl9 < .02: [lock(q9 + V(dx9 * sg, dy9, -.010), V(sg * (x * 5 + dx9 * 20), -.55, .55), V(sg * (.25 + x * 6 + dx9 * 22), -1, .06), L_ * k9, w * .50, (sg, 0, 0), 0, pal='fur', flat=.45, n=5, seg=5, bones=('jaw' if y < -.12 else 'head', 'veilC' if y < -.12 else 'head')) or LOCKS.pop() for dx9, dy9, k9 in ((0, 0, 1.), (.011, .006, .8), (-.010, .010, .7))]
for sg in (1, -1): p = front(.030 * sg, -.088); lock(p - V(0, 0, .006), V(sg * .8, -.10, .75), lambda P, u, sg=sg: V(sg * (1 - .3 * u), -.95 * np.cos(u * 2.6) - .1, .20 - .5 * u), .33, .0225, (sg * .3, 1, .1), 1.05, .028, bones=('jaw', 'veilC'), n=10, seg=8, flat=.7)
# ================= basalt: six-sided columns, the way lava cools, climbing out of the shoulders. Small springs stand on some of them
def column(p, d, r, L_, bone, water=False, sink=.05, mirror=True):
    d = unit(V(*d)); u = unit(np.cross(d, V(.3, .1, 1))); w_ = np.cross(d, u); a = np.arange(6) / 6 * 2 * PI + R_.uniform(0, .5); rr = r * R_.uniform(.90, 1.08, 6); ring_ = lambda k, o: p + d * o + (u * np.cos(a)[:, None] + w_ * np.sin(a)[:, None]) * (rr * k)[:, None]; tl = unit(u * R_.uniform(-1, 1) + w_ * R_.uniform(-1, 1)) * .10; top = lambda k, o: (lambda q: q + d * ((q - p) @ tl)[:, None])(ring_(k, o)); rows = [(ring_(1.04, -sink), 0.), (ring_(1., L_ * .5), .5), (top(1., L_ - r * .16), .92), (top(.90, L_), .97)] + ([(top(.74, L_), .985), (top(.70, L_ - r * .12), .99)] if water else [(top(.45, L_ + r * .02), .985)])
    v = np.vstack([q for q, _ in rows] + [rows[-1][0].mean(0)[None]]); tt = np.r_[np.repeat([t for _, t in rows], 6), .999]; m = len(rows); f = [x for i in range(m - 1) for j in range(6) for k in [(j + 1) % 6] for x in ([i * 6 + j, i * 6 + k, (i + 1) * 6 + j], [i * 6 + k, (i + 1) * 6 + k, (i + 1) * 6 + j])] + [[(m - 1) * 6 + j, (m - 1) * 6 + (j + 1) % 6, len(v) - 1] for j in range(6)]; f = np.array(f); z = v[f]; g = np.cross(z[:, 1] - z[:, 0], z[:, 2] - z[:, 0]); f = f if (g * (z.mean(1) - (p + d * L_ * .4))).sum() > 0 else f[:, ::-1]; v2 = v[f].reshape(-1, 3); K.parts.append(((v2, np.arange(len(v2)).reshape(-1, 3), np.c_[tt[f].ravel() + 2 * K.T('column'), np.full(len(v2), 1. if water else 0.)]), 8, bone, mirror))
CA_ = unit(V(.40, .90, -.04)); CU = unit(np.cross(CA_, V(0, 0, 1))); CW = np.cross(CA_, CU); CC = V(.365, .985, -.055)
for i in range(-3, 4):
    for j in range(-3, 4):
        u, w_ = (i + .5 * (j % 2)) * .088, j * .0765; d = np.hypot(u / 1.15, w_)
        if d > .200: continue
        p = CC + CU * u + CW * w_ - CA_ * (.10 + .55 * d * d / .2); L_ = max(.06, (.40 - 1.25 * d) * R_.uniform(.93, 1.07) + .02) + .06; dc = unit(CA_ + (CU * u + CW * w_) * .7); tp = p + dc * L_; q_, _n = hits(tp, -dc, .55, np.vstack([TORSO, ARM])); hd_ = np.linalg.norm(q_[0] - tp)
        if hd_ > .40: continue
        column(q_[0] - dc * .035, dc, .0455, hd_ + .035, 'chest' if u > .07 else 'faR', (i, j) in ((0, 0), (-1, 1), (0, -2), (1, 1), (-1, -1)), .04)
for t, y, L_ in ((.30, .75, .13), (.40, -.1, .11), (.44, .95, .10), (.54, .35, .10), (.58, -.45, .075), (.66, .95, .075), (.74, .3, .070), (.86, .7, .055)): o = lerp(S_, E_, t); n0 = unit(V(1, .72, 0) * 1. + V(0, 0, y * .8)); p, n = hits(o, n0, .3, ARM); column(p[0] - n0 * .035, unit(V(.62, .80, 0) + n0 * .35), .043 - .010 * t, L_ + .035, 'faR', False, .02)
# ================= water
def disc(c, r0, r1, bone, n=9, m=36, pal='water', mirror=False):
    rr, a = np.meshgrid(np.linspace(0, 1, n), np.arange(m) / m * 2 * PI, indexing='ij'); v = np.stack([c[0] + rr * r0 * np.cos(a), c[1] + .0045 * np.cos(rr * 20) * (1 - rr * .6), c[2] + rr * r1 * np.sin(a)], -1).reshape(-1, 3); f = np.array([x for i in range(n - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, i * m + k, (i + 1) * m + j], [i * m + k, (i + 1) * m + k, (i + 1) * m + j])]); g = np.cross(v[f[5, 1]] - v[f[5, 0]], v[f[5, 2]] - v[f[5, 0]]); f = f if g[1] > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[rr.ravel() * .9995 + 2 * K.T(pal), a.ravel() / (2 * PI)]), 8, bone, mirror))
disc(PC + V(0, .118, 0), .250, .226, 'perch')
def fall(pts, w0, w1, bone, n=22, m=11, bow=.022):
    C = catmull([V(*q) for q in pts], n); T = unit3(np.gradient(C, axis=0)); S = V(1, 0, 0); NN = unit3(np.cross(T, np.tile(S, (n, 1)))); NN = NN * np.sign(NN[n // 2] @ V(0, .2, 1)); x = np.linspace(-1, 1, m); t = np.linspace(0, 1, n); w = lerp(w0, w1, t ** .7); rib = .5 + .5 * np.cos(x * 9.5); top = C[:, None] + S * (x[None] * w[:, None])[..., None] + NN[:, None] * ((1 - x ** 2) * bow + .010 * rib * smooth(0, .3, t)[:, None])[..., None]; back = C[:, None] + S * (x[None] * w[:, None] * .96)[..., None] - NN[:, None] * .012; v = np.vstack([top.reshape(-1, 3), back.reshape(-1, 3)]); o = n * m; q = [x_ for i in range(n - 1) for j in range(m - 1) for a in [i * m + j] for x_ in ([a, a + 1, a + m], [a + 1, a + m + 1, a + m])]; q = np.array(q); g = v[q]; q = q if (np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]) @ V(0, .3, 1)).sum() > 0 else q[:, ::-1]; sidef = [x_ for i in range(n - 1) for j in (0, m - 1) for a in [i * m + j] for x_ in (([a, a + m, a + o], [a + m, a + m + o, a + o]) if j == 0 else ([a, a + o, a + m], [a + m, a + o, a + m + o]))]; f = np.vstack([q, q[:, ::-1] + o, sidef]); K.parts.append(((v, f, np.c_[np.tile(np.repeat(t, m), 2) * .9995 + 2 * K.T('fall'), np.tile(np.tile((x + 1) / 2, n), 2)]), 8, bone, False))
fall([(0, .452, .50), (0, .452, .585), (0, .39, .650), (0, .22, .690), (0, .035, .715)], .085, .150, 'perch')
disc(V(0, .012, .78), .30, .20, 'perch', 11, 44, 'pud')
for i in range(30): a = R_.uniform(-1.7, 1.7); r_ = R_.uniform(.008, .021); ball(V(np.sin(a) * R_.uniform(.14, .19), r_ * .5, .725 + R_.uniform(.03, .085) * np.cos(a)), r_, 'foam', 'perch', False, (1.15, .70, 1), n=6, m=9)
# ================= his power: two jets of boiling water shoot out of his palms and burst. Clear water, so that arms and stone stay visible
B('veilP', 'perch', V(.42, .72, .46)); B('veilQ', 'perch', V(-.40, .66, .46)); JET = []; DR = np.random.default_rng(9)
for sg, k in ((1, 1.), (-1, .84)):
    bn = 'veilP' if sg > 0 else 'veilQ'; root = V(.186 * sg, .452, .415)
    for hh, dx, dz, r9 in ((.40, .055, .045, .0125), (.32, .010, .070, .0105), (.29, .075, -.030, .0100), (.22, .020, .085, .0090), (.17, .090, .040, .0085), (.14, -.045, .040, .0080)):
        fly = lambda u: root + V(sg * dx * (.25 + 1.5 * u), 4 * hh * k * u * (1 - u) * (1.0 + .25 * u), dz * (.25 + 1.5 * u)); us = np.linspace(-.02, .90, 13); JET.append(([fly(u) for u in us], r9 * np.interp(us, [0, .15, .5, .75, .90], [1.7, 1.15, 1., .72, .10]), bn))
        for i in range(7): u = DR.uniform(.50, 1.0); q = fly(u) + DR.normal(0, .011, 3) * (.4 + u); r_ = DR.uniform(.0045, .0105); ball(q, r_, 'foam', bn, False, (1, 1.45 if u > .6 else 1.1, 1), n=5, m=6)
    for i in range(11): a9 = DR.uniform(0, 6.28); u = DR.uniform(0, 1) ** .5; r_ = DR.uniform(.008, .019) * (1.15 - .4 * u); ball(root + V(np.cos(a9) * .050 * u, .010 + .012 * (1 - u), np.sin(a9) * .050 * u), r_, 'foam', bn, False, (1, .75, 1), n=6, m=8)
for i in range(26): a9 = DR.uniform(0, 6.28); u = DR.uniform(0, .90) ** .5; r_ = DR.uniform(.005, .014); ball(PC + V(np.cos(a9) * .235 * u, .120 + r_ * .2, np.sin(a9) * .21 * u), r_, 'foam', 'perch', False, (1, .70, 1), n=6, m=8)      # it boils
# ================= the ground answers: scorched plates with fire between them
GC, GR = V(0, 0, .26), 1.12
# ================= the coals: a slow circle, every one on a bone of its own
RC, RN, RR = V(-.02, .800, .06), unit(V(.20, 1, .52)), 1.04; B('ring', 'chest', RC); ru = unit(np.cross(RN, V(0, 0, 1))); rw = np.cross(ru, RN); NB = 11; BC, BR, LEV = [], [], []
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
    c = ramp(['#120101', '#350502', '#700c02', '#ac1e02', '#d83a02', '#f05602', '#fb7404', '#ff9c12'], np.clip(tt * 1.0, 0, 1)); c = mix(c, ramp(['#ff9420', '#ffcc6c', '#f6eed8', '#f4fbfa'], np.clip(t * 1.3 - .3, 0, 1)), cold * .92); cb = ramp(['#e07a3c', '#f0cdb4', '#e6eef2', '#a9ece8', '#5fdcd6', '#35c9c8', '#9af3e8'], np.clip(t + .10 * n1, 0, 1)); c = np.where(bd[:, None], cb, c)
    q = x * 2.6 + .26 * np.sin(t * 6 + 1.) * smooth(0, .2, t) + .10 * n1; li = smooth(.30, .46, np.abs((q % 1) - .5)); fine = smooth(.30, .48, np.abs(((q * 3 + .3) % 1) - .5)); dk = np.where(bd[:, None], ramp(['#c8602e', '#3fa9b4', '#0f8f9a'], t), mix(ramp(['#160101', '#5a0a02', '#a82a04', '#d85a08', '#e88a1c'], t), X_('#b0bfbd'), cold)); c = mix(c, dk, li * .78 * smooth(1.05, .8, t)); c = mix(c, dk, fine * .16 * smooth(.9, .3, t))
    hot = (1 - cold) * ~bd; core = smooth(.40, .12, np.abs(x - .5)) * smooth(.12, .40, t) * smooth(1.0, .55, t); c = mix(c, X_('#ff9a14'), core * hot * .26 * (1 - li)); em = X_('#ff2602') * (smooth(.50, .05, t) * hot * .26)[:, None] + c * (hot * (.12 + .22 * smooth(.15, .6, t)))[:, None] + c * (cold * .10)[:, None] + (V(.030, .034, .040) + X_('#1fc8c0') * (smooth(.3, .9, t) * .16)[:, None]) * bd[:, None]; return c, -.0065 * li - .0015 * fine, np.where(bd, .35, .74), em
def p_fire(p, t, x, P, N):
    """The heart of a tongue of fire: white gold at the root, orange, red tip. No drawn lines, only soft streaks that flow with it."""
    n1 = noise3(P * V(2.2, .8, 2.2), 5., 3) - .5; tt = np.clip(t * 1.08 + .24 * n1 + .16 * (np.abs(x - .5) - .15), 0, 1); c = ramp(['#ffe89a', '#ffcf3e', '#ff9c16', '#ff6a08', '#ea4004', '#c21a06', '#8a1006'], tt) * .84; return c, 0 * t, np.full(len(t), .72), c * lerp(.42, .26, smooth(0, .9, tt))[:, None]
def p_fur(p, t, x, P, N): c = ramp(['#b04a1c', '#cc6226', '#e58a48', '#f2cda8'], np.clip(t + .25 * (noise3(P, 40., 2) - .5), 0, 1)); return c, 0 * t, np.full(len(t), .82), c * .04
def p_coal(p, t, x, P, N):
    d, j = cKDTree(BC).query(P); u = (P - BC[j]) / BR[j][:, None]; lv = LEV[j]; Q = u + BC[j] * 37; _, i, e = cracks(Q, 1.35, 3, .7); w_ = lerp(.05, .13, lv); v = smooth(w_ * 1.5, w_ * .2, e); ha = smooth(w_ * 4.5, w_ * .6, e); c = mix(X_('#1b1416'), X_('#3d3031'), smooth(.2, .9, i)) * (1 + .7 * (noise3(Q, 8., 3) - .5))[:, None]; H_ = ramp(['#a82a0a', '#ff5a14', '#ffa040', '#ffe6a0'], v * lerp(.55, 1., lv)); c = mix(c, X_('#8a200a'), ha * lerp(.25, .9, lv)); c = mix(c, H_, smooth(.05, .5, v)); return c, -.005 * v, np.full(len(P), .7), X_('#ff4a0e') * (ha * lerp(.03, .55, lv))[:, None] + H_ * (smooth(.1, .6, v) * lerp(.35, 1.3, lv))[:, None]
STONE = ['#1d1619', '#2b2126', '#3b2e33', '#54434a']
def stone(P, N, cell, glow, seed=2):
    l, i, e = cracks(P, cell, seed, .55, .06); n1, n2 = noise3(P, 9., 3) - .5, noise3(P, 34., 3) - .5; c = ramp(STONE, np.clip(.42 + .60 * (i - .5) + .40 * n1 + .34 * N[:, 1], 0, 1)); g = np.clip(glow, 0, 1); hot = smooth(.055, .015, e); ha = smooth(.26, .02, e); c = mix(c, X_('#120b0d'), hot * (1 - g)); c = mix(c, X_('#8f2408'), ha * g * .75); c = mix(c, X_('#ff8a30'), hot * g); em = X_('#ff4a10') * (ha * g * .30)[:, None] + X_('#ff9238') * (hot * g * .95)[:, None]; return c, -.013 * smooth(.16, .0, e) + .004 * n1 + .002 * n2, np.full(len(P), .62), em
def p_column(p, t, x, P, N):
    n1, n2 = noise3(P, 12., 3) - .5, noise3(P, 50., 2) - .5; c = ramp(['#1a1417', '#2c2328', '#47393f', '#6b575c'], np.clip(t * .75 + .5 * n1 + .15 * N[:, 1], 0, 1)); bd = smooth(.42, .5, np.abs(((P[:, 1] * 17 + 1.2 * n1) % 1) - .5)); c = c * (1 - .35 * bd * (t < .9))[:, None]; lo = smooth(.42, .06, t); c = mix(c, X_('#d6420f'), lo * .8); em = X_('#ff5a18') * (lo * .60)[:, None]; wt = x > .5; rim = wt * smooth(.955, .972, t) * smooth(.992, .984, t); c = mix(c, X_('#f3d9a6'), rim * .95); wa = wt * smooth(.985, .989, t); wc = mix(X_('#1fbfbe'), X_('#b9fff0'), smooth(.990, .999, t)); c = mix(c, wc, wa); em = em * (1 - np.clip(rim + wa, 0, 1))[:, None] + X_('#22d8cf') * (wa * .55)[:, None]; dr = wt * smooth(.20, .55, t) * smooth(.955, .90, t) * smooth(.60, .72, noise3(np.c_[np.arctan2(N[:, 0], N[:, 2]) * 1.2, P[:, 1] * .8, P[:, 0] * 3], 1.5, 2)); c = mix(c, X_('#59e6d8'), dr); em = em + X_('#1fc8c0') * (dr * .35)[:, None]; return c, .003 * n2 - .002 * bd, np.where(wa > .5, .12, .66), em
def p_water(p, t, x, P, N):
    th = x * 2 * PI; w = .5 + .5 * np.cos((t + .02 * np.sin(th * 5)) * 6.283 * 5.5); c = ramp(['#dcfff6', '#5cf0de', '#1fc9c4', '#12a3aa', '#1b9a94', '#f2c05a', '#ff8a34'], np.clip(t, 0, 1)); c = mix(c, X_('#e6fffa'), smooth(.72, .98, w) * smooth(.85, .5, t) * .75); return c, .003 * w, np.full(len(t), .10), c * lerp(.60, .30, t)[:, None]
def p_fall(p, t, x, P, N):
    s = noise3(np.c_[x * 9, t * 1.3, 0 * x], 1.3, 3); st_ = noise3(np.c_[x * 26, t * 2.2 + 4, 0 * x], 1.2, 2); c = ramp(['#0fa3a8', '#28d6cb', '#8ff5e6', '#eafffb'], np.clip(.38 + 1.1 * (s - .5) + .9 * (st_ - .5) + .55 * smooth(.62, 1., t) + .35 * smooth(.12, .0, t) + .35 * smooth(.40, .5, np.abs(x - .5)), 0, 1)); return c, .003 * st_, np.full(len(t), .16), c * .42
def p_trail(p, t, x, P, N): c = ramp(['#fff0b8', '#ff9a34', '#c2380c', '#3a120a'], t ** .7); return c, 0 * t, np.full(len(t), .6), c * lerp(1.1, .15, t ** .6)[:, None]
def p_pud(p, t, x, P, N): th = x * 2 * PI; w = .5 + .5 * np.cos((t + .03 * np.sin(th * 3)) * 6.283 * 4.); c = ramp(['#dcfff6', '#4fe4d6', '#17b0b2', '#0d7f8c', '#0b5a68'], t); c = mix(c, X_('#c9fff2'), smooth(.80, .98, w) * smooth(1., .6, t) * .7); return c, .003 * w, np.full(len(t), .08), c * lerp(.40, .05, t)[:, None]
def p_flame(p, t, x, P, N): tt = np.clip(t + .20 * (noise3(P, 24., 2) - .5), 0, 1); c = ramp(['#ffd860', '#ffb02c', '#ff7a14', '#f4430a', '#b81c06', '#5a0c06'], tt); return c, 0 * t, np.full(len(t), .7), c * lerp(.85, .50, tt)[:, None]
def p_scorch(p, t, x, P, N):
    l, i, e = cracks(P * V(1, 0, 1), .27, 4, .6, .05); _, i2, e2 = cracks(P * V(1, 0, 1), .13, 9, .55, .05); n1, n2 = noise3(P, 7., 3) - .5, noise3(P, 40., 3) - .5; c = ramp(['#0e090b', '#1c1315', '#2e2023', '#463236'], np.clip(.40 + .55 * (i - .5) + .5 * n1 + .5 * n2, 0, 1)); h_ = smooth(1.0, .25, t + .35 * n1); w_ = lerp(.008, .042, h_); hot = smooth(w_, w_ * .3, e); ha = smooth(w_ * 4.5, w_, e) * h_; s2 = smooth(.03, .010, e2) * h_ * .45; c = mix(c, X_('#7a1c08'), ha * .8); hc_ = ramp(['#8a1a06', '#ff5410', '#ffb040'], h_); g_ = np.maximum(hot * smooth(.02, .20, h_), s2 * .6); c = mix(c, hc_, g_); return c, -.010 * smooth(.10, .0, e) + .004 * n2, np.full(len(t), .78), X_('#ff4a10') * (ha * .35)[:, None] + hc_ * (g_ * .95)[:, None]
PAINT.update(flame=p_flame, fire=p_fire, fur=p_fur, wisp=p_steam, pud=p_pud, foam=lambda p, t, x, P, N: (ramp(['#7fe9de', '#e9fffb', '#ffffff'], t), 0 * t, np.full(len(t), .6), np.tile(V(.10, .16, .16), (len(t), 1))), steam=p_steam, coal=p_coal, column=p_column, water=p_water, fall=p_fall, trail=p_trail)
def curve(pts, w0): C = catmull([V(*p) for p in pts], 400); W = w0 * np.sin(PI * np.clip(np.linspace(.04, .97, 400), 0, 1)) ** .6; T = cKDTree(C[:, :2]); return lambda q: (lambda d, j: d / W[j])(*T.query(q[:, :2], workers=-1))
def scroll(c0, r0, turns, start, sg=1): a = np.linspace(0, turns * 2 * PI, 26); return [(c0[0] + sg * np.cos(start + q) * r0 * (1 - .80 * q / (turns * 2 * PI)), c0[1] + np.sin(start + q) * r0 * (1 - .80 * q / (turns * 2 * PI)), 0) for q in a]
MK = [curve([(.030, -.012, 0), (.034, -.040, 0), (.050, -.068, 0), (.078, -.086, 0)] + scroll((.092, -.060), .0265, 1.15, -PI / 2 - .2), .0066), curve([(.028, .070, 0), (.020, .092, 0), (.028, .118, 0), (.050, .132, 0)], .0050)]
FACE = [(-.01, .19), (.060, .19), (.120, .165), (.156, .110), (.166, .034), (.150, -.030), (.130, -.092), (.096, -.146), (.050, -.184), (-.01, -.194), (-.01, .19)]
def paint(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; n1, n2 = noise3(P, 5., 3) - .5, noise3(P, 38., 3) - .5; hd = np.linalg.norm(P - HC, axis=1) < .30 * H; up_ = P[:, 1]
    gl = .02 + .95 * np.maximum(np.exp(-(np.linalg.norm((A - V(.36, .98, -.05)) / V(.20, .17, .20), axis=1)) ** 2), np.exp(-(np.linalg.norm((A - lerp(E_, W_, .95)) / V(.17, .17, .20), axis=1)) ** 2)) * smooth(.30, .62, noise3(P + 7, 3.2, 2)); c, hm, ro, em = stone(P, N, .185, gl)
    # hands and feet: the stone gets hotter towards the fingers
    dh = np.linalg.norm(A - W_, axis=1); hot = np.where((A[:, 2] > .30) & (A[:, 1] > .25) & (dh < .46) & (np.linalg.norm(A - PC, axis=1) > .10), smooth(.02, .26, (A - W_) @ unit(V(-.66, -.30, .69)) + .02 * n1), 0); df = (A[:, 1] < .16) & (A[:, 2] > .30) & (A[:, 0] > .10); hf = np.where(df, smooth(.40, .66, A[:, 2]), 0)
    ho = np.maximum(hot, hf); ec = ramp(['#2c1214', '#541a14', '#8e2a14', '#c8481a', '#ee7a30'], ho); c = mix(c, ec, smooth(.0, .30, ho)); em = em * (1 - smooth(.0, .4, ho))[:, None] + ec * (smooth(.25, 1., ho) * .10)[:, None]; hm = hm * (1 - .85 * smooth(0, .3, ho))
    # the bowl: warm mineral crust, brightest where the water runs over
    pd = np.linalg.norm((P - PC) / V(.37, .33, .36), axis=1); bw = smooth(1.03, .98, pd) * (P[:, 1] > .10) * (np.abs(P[:, 0]) < .31); rr = np.hypot(P[:, 0] / .262, (P[:, 2] - PC[2]) / .238); ter = .5 + .5 * np.cos((P[:, 1] + .012 * n1) * 150); mc = ramp(['#3a2a2a', '#6f5850', '#ab9684', '#dccfb8', '#f7f0de'], np.clip((P[:, 1] - .26) / .22 + .15 * n1, 0, 1)) * (1 - .22 * ter)[:, None]; BW_ = bw * (field(BOWL, P) < .012) * smooth(.007, .012, field(NOBOWL, P)); c = mix(c, mc, BW_); hm = hm * (1 - BW_) - .003 * ter * BW_; em = em * (1 - BW_)[:, None]; ins = BW_ * smooth(.99, .90, rr) * (P[:, 1] > .38); c = mix(c, X_('#17a7a6'), ins); em = em + X_('#1fd0c8') * (ins * .35)[:, None]
    # face: a heart of ember skin, darker round the eyes so that the ripples shine
    face = smooth(.005, -.005, poly(x, y, FACE)) * (z > .0) * hd; ear = smooth(1.15, .98, np.linalg.norm(((A - EO) @ ER) / (V(.070, .090, .038) * H), axis=1)); s = ramp(['#3a1024', '#7a1a2a', '#c9382c', '#f36a38', '#ff9a58'], np.clip(.52 - 3.1 * y + .30 * n1 + .9 * np.clip(z - .16, 0, .1) , 0, 1)); dk = lambda c0, r: smooth(1.25, .35, np.linalg.norm((Q - V(*c0)) / V(*r), axis=1))
    s = mix(s, X_('#4a1018'), dk((.076, .020, .20), (.085, .052, .08)) * .88); s = mix(s, X_('#ff9e5e'), np.clip(dk((.0, -.012, .24), (.018, .060, .06), ) * .55 + dk((.098, -.055, .17), (.050, .034, .06)) * .55 + dk((0, -.085, .26), (.060, .040, .05)) * .50 + dk((0, .100, .19), (.09, .018, .05)) * .35, 0, 1)); rt = np.clip(smooth(.128, .160, x) * smooth(-.02, .05, y) + smooth(.128, .160, y), 0, 1); s = mix(s, X_('#5e151a'), smooth(.115, .140, x) * .55); s = mix(s, X_('#ee5526'), rt); st9 = noise3(np.c_[P[:, 0] * 95, P[:, 1] * 24, P[:, 2] * 24], 1., 3) - .5; fz = smooth(-.035, -.075, y) * smooth(.03, .12, z); s = s * (1 + .55 * st9 * lerp(.35, 1., fz))[:, None]
    dy = q[:, 1] - lipy(q[:, 0]); lip = smooth(1., .35, np.abs(dy) / (.0062 * (1 - .75 * smooth(.042, .078, x)))) * (z > .1) * (x < .078); nost = smooth(1.15, .75, np.linalg.norm((Q - V(.0168, -.0465, .282)) / V(.0082, .0062, .03), axis=1)); wr = np.min([g(Q) for g in MK], 0); mk_ = smooth(1.05, .55, wr); s = mix(s, X_('#ffd58a'), mk_ * .95); hm2 = -.0030 * smooth(2., .4, wr); s = mix(s, X_('#3d0b12'), np.clip(lip + nost, 0, 1) * .95)
    # the drop on his forehead: one drop of the spring and the ring it makes
    fx, fy = q[:, 0], q[:, 1] - .104; dr = np.hypot(fx / .0110, (fy + .003) / lerp(.0125, .024, smooth(-.002, .012, fy)) ); dp = smooth(1.1, .9, dr + .55 * np.abs(fx) / .011 * smooth(.0, .02, fy)) ; s = mix(s, X_('#7ffbe8'), dp); fr = np.maximum(face, ear * .999); em = em * (1 - fr)[:, None] + (X_('#ff8a34') * (mk_ * .55)[:, None] + X_('#2ff0e0') * (dp * .75)[:, None] + s * .05) * fr[:, None]; c = mix(c, s, fr); hm = lerp(hm, .0010 * n2 + hm2 - .002 * lip, fr); ro = lerp(ro, .48, fr); li = ear * smooth(.6, .2, np.linalg.norm(((A - EO) @ ER) / V(.075, .100, .08), axis=1)); c = mix(c, X_('#ff9a5a'), li * .7); ed_ = hd * (1 - fr); c = mix(c, X_('#ee5526'), ed_ * .95); hm = hm * (1 - ed_); em = em * (1 - ed_)[:, None] + X_('#ff4a18') * (ed_ * .35)[:, None]
    for e_ in K.dec: d = A - e_['o']; so = np.exp(-(np.linalg.norm(d, axis=1) / (e_['z'] * 1.10)) ** 4); c = mix(c, X_('#30080e'), so * .55 * fr)
    lg = np.exp(-(np.linalg.norm((P - V(0, .52, .34)) / V(.52, .42, .42), axis=1)) ** 2) * smooth(-.2, .8, ((V(0, .50, .36) - P) * N).sum(1) / (np.linalg.norm(P - V(0, .50, .36), axis=1) + .05)); em = em + (c * .5 + .12) * X_('#ff7a2a') * (lg * .55)[:, None]; return c, hm, ro, em
BOWL = part('perch'); NOBOWL = K.base[~np.isin(K.base[:, 1], [b.names['perch']])]
for bn, p, d, u, k in NAILS: Q = np.stack([unit(np.cross(d, u)), d, u], 1); ball(p, k, 'nail', bn, True, (.80, 1.15, .42), Q)
K.coat('#2b2126', '#2b2126', '#2b2126')
# ================= soft skinning: a lock leaves the head stiff and gets looser towards its scroll
def reweigh(v, w, bn):
    bi = {q: i for i, q in enumerate(bn)}; Q = np.vstack([l[0] for l in LOCKS]); tq = np.concatenate([l[1] for l in LOCKS]); W_l = np.concatenate([l[3] for l in LOCKS]); li = np.repeat(np.arange(len(LOCKS)), [len(l[0]) for l in LOCKS]); d, j = cKDTree(Q).query(v); own = w[:, [bi[q] for q in ('head', 'jaw', 'chest', 'perch')]].max(1) > .999; m = own & (d < W_l[j] * 1.25) ; w = w.copy()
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
for x, y, z, L_, w, off in ((.0, 1.70, .05, .95, .30, (.05, 0, .2)), (-.20, 1.62, .06, .85, .26, (-.30, 0, .15)), (.24, 1.60, .08, .80, .26, (.32, 0, .15)), (.10, 1.85, -.42, .95, .34, (.1, 0, -.2)), (-.22, 1.80, -.42, .90, .30, (-.32, 0, -.2)), (.34, 1.70, -.40, .85, .30, (.4, 0, -.2))): ribbon((x + AX(y)[0] * .7, y, z), crown(.8, off), L_, w * .7, w, ('veilA', 'veilB'))
for sg in (1, -1):
    for x, y, z, L_, w, dx in ((.42, 1.60, .02, .62, .15, .35), (.56, 1.48, -.10, .58, .16, .55), (.50, 1.72, -.30, .75, .19, .30), (.46, 1.25, .06, .50, .12, .6)): ribbon((x * sg, y, z), V(dx * sg - .1, 1, -.12), L_, w * .7, w, ('veilR' if sg > 0 else 'veilL',) * 2)
    ribbon((.30 * sg, .70, -.42), V(.4 * sg, 1, -.4), .8, .16, .22, ('chest', 'veilD'))
for x, z, L_, w, dx in ((-.13, .38, .52, .10, -.35), (.14, .42, .46, .10, .30), (.02, .50, .40, .09, .05)): ribbon((x, .47, z), V(dx, 1, .10), L_, w, w * 1.3, ('perch', 'perch'), face=(.5, 0, 1))
for q, d_, L_, r in ((V(.24, .72, .42), (.55, 1, -.1), .50, .11), (V(-.24, .68, .42), (-.55, 1, -.1), .46, .10)): ribbon(q, V(*d_), L_, r * .7, r, ('veilP' if q[0] > 0 else 'veilQ',) * 2, face=(.5, 0, 1))
for q, r in ((V(.06, 2.15, -.30), .26), (V(-.30, 2.05, -.25), .22)): ribbon(q, V(-.1, 1, -.1), .5, r * .7, r, ('veilB', 'veilB'))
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
def ground_card(bn, bi, one, S=640, m=9):
    """The ground under him has cracked and glows. A flat card with a soft edge, so it lies in the floor instead of on it."""
    x, z = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); P = np.stack([GC[0] + x * GR, 0 * x, GC[2] + z * GR], -1).reshape(-1, 3); r = np.hypot(x, z).ravel(); n = noise3(P, 3.2, 4) - .5; c, _, _, e = p_scorch(None, np.clip(r * 1.05, 0, 1), 0 * r, P, P); a = smooth(.96, .42, r + .55 * n) * .94; g = np.linspace(-1, 1, m); gx, gz = np.meshgrid(g, g); v = np.stack([GC[0] + gx * GR, 0 * gx + .004, GC[2] + gz * GR], -1).reshape(-1, 3); f = np.array([t for i in range(m - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + m, o + 1], [o + 1, o + m, o + m + 1])]); uv = np.stack([(gx + 1) / 2, (gz + 1) / 2], -1).reshape(-1, 2); q = lambda z_: (np.clip(z_, 0, 1).reshape(S, S, -1) * 255 + .5).astype(np.uint8)
    return dict(name='steam_ground', v=v, n=np.tile(V(0, 1, 0), (len(v), 1)), uv=uv, f=f, w=one(len(v), 'perch'), color=Image.fromarray(q(np.c_[srgb(c), a]), 'RGBA'), emit=Image.fromarray(q(srgb(e))), rough=.9, double=False)
def water_card(bn, bi, one, S=256):
    """Clear water with bright threads: you see his arms through it."""
    y, x = np.mgrid[0:2 * S, 0:S] / S; an = x * 2 * PI; Q = np.stack([np.cos(an) * 1.3, np.sin(an) * 1.3, y * 1.1], -1).reshape(-1, 3); s1, s2 = noise3(Q * V(1, 1, .45), 3.2, 3).reshape(x.shape), noise3(Q * V(1, 1, .3) + 4, 8., 2).reshape(x.shape); v = y / 2; th = smooth(.52, .72, .6 * s1 + .4 * s2 + .22 * smooth(.6, 1, v)); c = mix(ramp(['#0f9aa4', '#33d3c9', '#a5f6ea'], np.clip(s1.ravel() * 1.2 - .1, 0, 1)).reshape(*x.shape, 3), V(.95, 1, 1), th * .9); a = np.clip(.40 + .50 * th, 0, .92) * smooth(0, .05, v); q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8); V_, F_, U_, W_ = [], [], [], []; k = 0
    for pts, rad, bone in JET: n, sg = 16, 6; v3, f, t = kit_.sweep(pts, rad, n=n, seg=sg, up=(0, 0, 1)); uv = np.c_[np.r_[np.tile(np.abs(np.arange(sg) / sg * 2 - 1), n), .5] * .96 + .02, np.clip(t, .002, .998)]; V_.append(v3); F_.append(np.asarray(f) + k); U_.append(uv); W_.append(one(len(v3), bone)); k += len(v3)
    v3, f = np.vstack(V_), np.vstack(F_); return dict(name='steam_water', v=v3, n=kit_.normals(v3, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=Image.fromarray(np.dstack([q(srgb(c)), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb(c * .22))), rough=.12, double=True)
K.extra = [ground_card, water_card, fire_card, steam]
import struct, json
_wg = kit_.write_glb
def write_glb(path, bones, parts, *a, **k):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), np.asarray(parts[0]['w'], float), bn).astype(np.float32); _wg(path, bones, parts + [g(bn, bi, one) for g in K.extra], *a, **k); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'steam': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
K.pose = dict(neck=[.02, .17, 0], head=[.04, .32, .04])
from wonder import wonder
wonder(K, ends=[('wisp', .45)], into='mist', shed=[('fire', .82)], flow=[('fire', .35), ('steam', .2)], trace='ripples', power=(0, .56, .37), reach=.32)      # the wisps go up in mist, his steps leave rings on wet ground
K.alive = .10; K.save(tris=60000)
