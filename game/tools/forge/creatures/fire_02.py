"""FIRE 2. ONZARU, the Hot Spring Monk.
ONE IDEA: an old snow monkey who has sat in the hot spring for so long that he owns its calm: the heat stays in his skin, the steam stays in his fur.
Real animal: Japanese macaque of Jigokudani: bare red face, heavy brow bar, close-set amber eyes, long upper lip, long arms, short tail, sitting on his rump with the forearms on his knees.
Exaggerated feature: the winter coat. It falls in big soft tiers from the neck, over the arms and down to the floor, the way a bathing robe falls; but every tier is hair that grows there (a cape as on a gelada, long fringes under the forearms).
Habitat in the design: steam (the hair on crown and shoulders thins out and curls up into it), coals from the volcanic vents, water-smoothed locks.
HIS RING: a full string of coal beads across the chest, strung on a cord twisted from his own hair. He counts them: one burns bright, the ones already counted cool down behind it.
MOTIF: the drop / bead. Big: head, body and robe tiers. Medium: locks and beads. Small: nails, wrinkles.
FLOW: brow, ruff, cape, sleeves, hem. COLOUR: 60 steam white, 30 ember red skin, 10 coal and glow. The heat glows softly where the skin folds: wrinkles, knuckles, partings of the fur."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_
GLOW = '#ffb27a'; PI = np.pi; X_ = hexc
FP, FN = [], []
def soft_normals(v, f, _n=kit_.normals):
    """Every lock is lit mostly like the body under it, so the coat reads as soft layers and not as chips."""
    n = _n(v, f)
    if FP: d, j = cKDTree(np.vstack(FP)).query(v, workers=-1); m = d < 1e-7; n[m] = np.vstack(FN)[j[m]]
    return n
kit_.normals = soft_normals
class Monk(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return furpaint(p, t, x, P) if p.get('fur') else coalpaint(P, N) if p.get('coal') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(P, N)
K = Monk('fire_02'); b = K.b; B = b.bone; K.shade = (.74, .52, .50)
for n, k, w in (('fur', 1., 0.), ('fur1', .95, .3), ('fur2', 1.03, -.2), ('deep', .86, .7), ('deep1', .80, .9), ('short', .97, .35)): K.pal(n, ['#ffffff']); K.pals[n]['fur'] = (k, w)
K.pal('coal', ['#2b2726']); K.pals['coal']['coal'] = 1; K.pal('cord', ['#e9d9c8', '#fff8ee']); K.pal('nail', ['#3a1512', '#4d211b', '#8a4a3c'], rough=.4); K.pal('steam', ['#fff6ec', '#ffffff', '#ffffff'], glow=(.02, .10))
# ================= body: a pear that sits. Rump on the floor, round back, knees up, forearms resting on them
H = K.H = 1.20; K.S, K.L = 1.2, .4; HC = K.hc = V(0, 1.52, .17); h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .34, -.26]); B('spine', 'hips', [0, .62, -.22]); B('chest', 'spine', [0, .92, -.16]); B('neck', 'chest', [0, 1.20, -.03]); B('head', 'neck', HC + V(0, -.14, -.12) * H); B('jaw', 'head', HC + V(0, -.11, .04) * H); B('tail0', 'hips', [0, .22, -.52])
K.nk = [V(0, 1.20, -.03), HC]; K.nb = K.nk[0]; K.tail = [V(0, .22, -.52), V(0, .2, -.72)]
b.ell('hips', [0, .29, -.24], [.330, .295, .330], .10); b.ell('spine', [0, .56, -.19], [.325, .33, .295], .12); b.ell('chest', [0, .92, -.13], [.295, .30, .245], .12); b.ell('chest', [.19, 1.10, -.09], [.175, .150, .165], .09); b.cap('neck', [0, 1.14, -.07], HC + V(0, -.02, -.10), .200, .170, .10)
S_, E_, W_ = V(.335, 1.10, -.07), V(.585, .735, .055), V(.452, .755, .470); A_, N_, F_ = V(.175, .30, -.14), V(.425, .555, .265), V(.375, .105, .315)
for q, p, j in (('fa', 'chest', S_), ('fb', 'fa', E_), ('fc', 'fb', W_), ('ba', 'hips', A_), ('bb', 'ba', N_), ('bc', 'bb', F_)): K.pair(q, p, j)
b.cap('faR', S_, E_, .115, .080, .06); b.ell('faR', lerp(S_, E_, .42) + V(0, 0, .02), [.105, .19, .110], .05, align(E_ - S_)); b.cap('fbR', E_, W_, .080, .050, .04); b.ell('fbR', lerp(E_, W_, .32), [.088, .16, .088], .04, align(W_ - E_))
b.cap('baR', A_, N_, .165, .105, .08); b.ell('baR', lerp(A_, N_, .45), [.145, .24, .150], .06, align(N_ - A_)); b.cap('bbR', N_, F_, .100, .056, .05); b.ell('bbR', lerp(N_, F_, .34) + V(.004, 0, -.030), [.088, .15, .096], .05, align(F_ - N_))
b.cap('tail0', [0, .24, -.48], [0, .17, -.66], .085, .040, .06)
NAILS = []
def hand(bn, w, d, f, k=1.):
    """Relaxed macaque hand: flat back, long thin fingers that curl in on their own, a short thumb. d: from wrist to fingers, f: where the back of the hand looks."""
    d = unit(d); f = unit(f - d * np.dot(f, d)); s = np.cross(d, f); s = s if s[0] > 0 else -s; q = lambda x, u, z: w + (s * x + d * u + f * z) * k; Q = np.stack([s, d, f], 1); fr = lambda a: d * np.cos(a) - f * np.sin(a)
    b.ell(bn, q(0, .010, 0), V(.044, .050, .038) * k, .03, Q); b.ell(bn, q(0, .078, .004), V(.058, .074, .030) * k, .03, Q); b.ell(bn, q(-.034, .062, -.014), V(.026, .046, .024) * k, .02, Q)
    for i, (x, l, c0) in enumerate(((-.044, .104, .30), (-.0155, .120, .22), (.0150, .114, .26), (.043, .092, .36))):
        p = q(x, .134 - .010 * abs(i - 1.3), .002); sp = s * (x * 1.6); a = c0
        b.ell(bn, p + f * .006 * k, V(.0190, .022, .0185) * k, .012, Q)
        for j, (g, r0, r1) in enumerate(((.42, .0175, .0155), (.32, .0160, .0140), (.26, .0142, .0118))): e_ = p + (unit(fr(a) + sp * (1 if j == 0 else .3))) * l * g * k; b.cap(bn, p, e_, r0 * k, r1 * k, .008 if j == 0 else .004); p = e_; a += (.42, .36, 0)[j]
        NAILS.append((bn, p + f * np.cos(a) * .0085 * k + d * np.sin(a) * .0085 * k + fr(a) * .001, fr(a), unit(f * np.cos(a) + d * np.sin(a)), .0105 * k))
    t0, t1, t2, t3 = q(-.040, .040, -.004), q(-.070, .082, -.008), q(-.078, .118, -.018), q(-.072, .146, -.032); b.cap(bn, t0, t1, .023 * k, .0185 * k, .015); b.cap(bn, t1, t2, .0180 * k, .0165 * k, .004); b.cap(bn, t2, t3, .0165 * k, .0130 * k, .004); dt = unit(t3 - t2); NAILS.append((bn, t3 - s * .006 * k + f * .006 * k, dt, unit(f - s), .0110 * k))
hand('fcR', W_, V(-.10, -.74, .66), V(.05, .70, .74), 1.22)
def foot(j, yaw=16., k=1.):
    """Flat grasping foot: long heel, long toes, the big toe set apart like a thumb."""
    a = np.radians(yaw); fd = V(np.sin(a), 0, np.cos(a)); sd = V(np.cos(a), 0, -np.sin(a)); q = lambda x, y, z: V(j[0], 0, j[2]) + (sd * x + fd * z + V(0, y, 0)) * k; R = rot(0, yaw)
    b.ell('bcR', q(0, .050, -.040), V(.048, .050, .060) * k, .035, R); b.cap('bcR', q(0, .075, .010), q(.004, .050, .120), .055 * k, .046 * k, .04); b.ell('bcR', q(.006, .040, .135), V(.074, .038, .066) * k, .03, R)
    for i, (x, l, r) in enumerate(((-.036, .108, .0215), (-.004, .118, .0215), (.028, .110, .0205), (.057, .090, .0190))): p, m_, e_ = q(x, .036, .180), q(x * 1.12, .046, .180 + l * .5), q(x * 1.18, .022, .180 + l); b.cap('bcR', p, m_, r * k, r * .96 * k, .010); b.cap('bcR', m_, e_, r * .96 * k, r * .80 * k, .004); NAILS.append(('bcR', e_ + V(0, .013, 0) * k + fd * .008 * k, unit(fd - V(0, .45, 0)), unit(V(0, 1, 0) + fd * .5), .0125 * k))
    p, m_, e_ = q(-.045, .042, .050), q(-.100, .042, .112), q(-.112, .026, .176); b.cap('bcR', p, m_, .032 * k, .026 * k, .025); b.cap('bcR', m_, e_, .0255 * k, .0205 * k, .005); NAILS.append(('bcR', e_ + V(0, .014, 0) * k + fd * .008 * k, unit(fd - V(0, .45, 0)), unit(V(0, 1, 0) + fd * .5), .0145 * k))
foot(F_, 14., 1.10)
# ================= head of a macaque: low round skull, straight brow bar, close-set sunken eyes, narrow nose, long full upper lip, small chin
c, e = K._c, K._e; K.nz = .33; K.nos = []
e('head', (0, .065, -.045), (.188, .180, .215), .06); e('head', (.098, -.055, .040), (.082, .105, .125), .07)
e('head', (0, .035, .130), (.140, .090, .085), .06)                                                                           # the flat plate of the face
c('head', (0, .092, .196), (.080, .094, .186), .030, .031, .030); c('head', (.080, .094, .186), (.150, .062, .112), .031, .020, .035)      # one straight brow bar, dropping at the temples
e('head', (0, -.080, .165), (.092, .082, .112), .05); e('head', (0, -.098, .232), (.080, .052, .062), .035)                                 # the square muzzle
c('head', (0, .060, .196), (0, -.040, .284), .024, .020, .035); e('head', (.012, -.052, .284), (.017, .013, .016), .012)      # narrow nose
c('head', (.052, -.012, .186), (.122, .008, .140), .022, .028, .035)                                                         # cheekbone under the eye
b.cut('head', h(.070, .036, .236), V(.050, .030, .034) * H, .026 * H, rot(0, 18, -4))
b.ell('head', h(.0665, .032, .176), V(.044, .040, .040) * H, .010 * H)
b.cut('head', h(.0125, -.066, .300), V(.0060, .0075, .012) * H, .005 * H, rot(20, 0, 28))
b.cut('head', h(0, -.088, .300), V(.0035, .020, .010) * H, .010 * H)
e('jaw', (0, -.168, .150), (.080, .042, .098), .045); e('jaw', (0, -.166, .212), (.048, .030, .038), .03)
LX, LY = [0, .018, .040, .064, .086, .104, .14], [-.1335, -.1385, -.1410, -.1365, -.1235, -.1060, -.090]; lipy = lambda x_: PchipInterpolator(LX, LY)(np.clip(np.abs(x_), 0, .14))      # closed lips, corners just lifted
for x_ in np.linspace(.004, .096, 12): b.cut('jaw', h(x_, lipy(x_), .240 - x_ * .3), V(.0062, .0026, .110) * H, .006 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(0, x_ - .004)), .008 if x_ > .004 else .008))))
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.10, .40)
ER = rot(0, 38, -14); b.ell('head', h(.196, .040, -.035), V(.036, .056, .030) * H, .012 * H, ER); b.cut('head', h(.208, .042, -.012), V(.021, .038, .018) * H, .008 * H, ER)
EYES['monk'] = [(-1.04, -.14), (-.62, .055), (-.10, .135), (.46, .110), (1.06, -.06), (.74, -.27), (.26, -.40), (-.26, -.41), (-.76, -.31)]
K.look('monk', at=(.068, .030, .214), look=(.24, -.04, .97), size=.048, top='#c0560c', low='#ffc24a', tilt=2, lid=.0, slit=.46, tall=.46, iris=(.02, -.10, .46), white='#3a1412', lash='#2a0c0c', glow=.35)
def lid(off, r, d_, k, i0=0, i1=8, up=True):
    """A soft fold of skin that follows the rim of the eye."""
    q = K.dec[0]; pts = EYES['monk'][:5] if up else [EYES['monk'][i] for i in (0, 8, 7, 6, 5, 4)]; p = catmull([(x_, y_, 0) for x_, y_ in pts], 9)[:, :2]; o = q['o'] + (q['u'] * (p[:, :1] * 1.05) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H
    for i in range(i0, i1): b.cap('head', o[i], o[i + 1], r * H * (1 - .30 * abs(i - 4) / 4), r * H * (1 - .30 * abs(i - 3) / 4), k * H)
lid(.36, .0135, -.002, .010); lid(-.30, .0075, -.004, .012, up=False)
K.nline = catmull([V(0, 1.05, -.10), K.nk[0], HC], 40); K.bline = catmull([V(0, 1.10, -.1), V(0, .6, -.2), V(0, .25, -.3)], 40); K.freeze()
part = lambda *q: K.base[np.isin(K.base[:, 1], [b.names[z] for z in q])]; TORSO, ARMS, LEGS, SKULL = part('hips', 'spine', 'chest', 'neck'), part('faR', 'fbR'), part('baR', 'bbR'), part('head', 'jaw')
# ================= hair tools: thousands of small decisions made together. hits(): where rays leave the body. drape(): lets every hair run over the body and fall with its weight
R_ = np.random.default_rng(7); jit = lambda n, a: R_.uniform(1 - a, 1 + a, n)
def hits(O, D, far=.7, A=None, n=150):
    A = K.base if A is None else A; O, D = [np.array(q) for q in np.broadcast_arrays(np.atleast_2d(np.asarray(O, float)), unit3(np.atleast_2d(np.asarray(D, float))))]; t = np.linspace(0, far, n); F = field(A, (O[:, None] + D[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), n); ok = (F > 0).any(1); i = np.where(ok, np.argmax(F > 0, 1), n - 1); i = np.maximum(i, 1); q = np.arange(len(O)); f0, f1 = F[q, i - 1], F[q, i]; T_ = t[i - 1] + (t[1] - t[0]) * np.clip(-f0 / (f1 - f0 + 1e-9), 0, 1); return O + D * T_[:, None], ok
def drape(P, N, D, L, m, off0, off, grav, cling, A, floor=.014):
    n = len(P); C, NN = np.zeros((n, m, 3)), np.zeros((n, m, 3)); t = np.linspace(0, 1, m); D = unit3(D - N * np.minimum((D * N).sum(1), 0)[:, None]); p = P - N * .012; C[:, 0], NN[:, 0] = p, N; st_ = (L / (m - 1))[:, None]; up = V(0, 1, 0)
    for j in range(1, m):
        D = unit3(D - up * grav[:, None] * (.35 + t[j])); q = p + D * st_; o = off0 + (off - off0) * t[j]; f = field(A, q); g = grads(A, q, .003); dv = o - f; q = q + g * np.where(dv > 0, dv, dv * cling)[:, None]; q[:, 1] = np.maximum(q[:, 1], floor + .010 * t[j]); D = unit3(q - p); p = p + D * st_; C[:, j] = p; NN[:, j] = unit3(g + NN[:, j - 1] * .6)
    return C, NN
WP = PchipInterpolator([0, .14, .36, .62, .82, .94, 1], [.55, .88, 1., .84, .50, .20, .0])
def locks(C, NN, w, bone, pal, ridge=.30, back=False, soft=.80, curl=0.):
    """Turns hair lines into locks: a soft ridge in the middle, a clean point. x runs 0..1 across the lock."""
    n, m = C.shape[:2]; t = np.linspace(0, 1, m); W = WP(t); T = unit3(np.gradient(C, axis=1)); Q = unit3(np.cross(T, NN)); M_ = np.cross(Q, T); curl = np.broadcast_to(curl, (n,)); C = C + Q * (curl[:, None] * (t ** 2 * .5 + .10 * np.sin(t * 6.283)))[..., None] * (np.linalg.norm(C[:, -1] - C[:, 0], axis=1)[:, None, None])
    for i in range(n):
        mid = abs(C[i, :, 0]).max() < .012; k = (W * w[i])[:, None]; Ci = C[i] * V(0, 1, 1) if mid else C[i]; Qi = np.tile(V(1, 0, 0), (m, 1)) * np.sign(Q[i, m // 2, 0] or 1) if mid else Q[i]; Mi = M_[i] * V(0, 1, 1) if mid else M_[i]; l, r, c_ = Ci - Qi * k - Mi * k * ridge * .3, Ci + Qi * k - Mi * k * ridge * .3, Ci + Mi * k * ridge; v = np.stack([l, c_, r], 1)[:-1].reshape(-1, 3); v = np.vstack([v, Ci[-1]]); e_ = (m - 1) * 3; f = []
        for j in range(m - 2):
            a = j * 3
            for s in (0, 1): f += [[a + s, a + s + 1, a + s + 3], [a + s + 1, a + s + 4, a + s + 3]]
        a = (m - 2) * 3; f += [[a, a + 1, e_], [a + 1, a + 2, e_]]; f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if g @ Mi.sum(0) > 0 else f[:, ::-1]
        nb = NN[i] * V(0, 1, 1) if mid else NN[i]; gn = np.stack([Mi - Qi * .75, Mi, Mi + Qi * .75], 1)[:-1].reshape(-1, 3); gn = np.vstack([gn, Mi[-1]]); nn = unit3(np.vstack([np.repeat(nb[:-1], 3, 0), nb[-1]]) * soft + unit3(gn) * (1 - soft)); tt, xx = np.r_[np.repeat(t[:-1], 3), 1.] * .9995, np.r_[np.tile([0., .5, 1.], m - 1), .5]
        if back: o = len(v); v = np.vstack([v, v - np.r_[np.repeat(Mi[:-1], 3, 0), Mi[-1:]] * 4e-4]); f = np.vstack([f, f[:, ::-1] + o]); nn = np.vstack([nn, -nn]); tt, xx = np.r_[tt, tt], np.r_[xx, xx]
        K.parts.append(((v, f, np.c_[tt + 2 * K.T(pal[i] if not isinstance(pal, str) else pal), xx]), 8, bone if isinstance(bone, str) else bone[i], not mid)); FP.extend([v] if mid else [v, v * V(-1, 1, 1)]); FN.extend([nn] if mid else [nn, nn * V(-1, 1, 1)])
def coat(P, N, D, L, w, bone, pal=('fur', 'fur1', 'fur2'), m=9, off0=.012, off=.030, grav=.10, cling=.5, ridge=.30, back=False, soft=.80, curl=.10, A=None, jl=.12, floor=.014):
    n = len(P); ar = lambda q: np.broadcast_to(np.asarray(q, float), (n,)).copy(); mid = np.abs(P[:, 0]) < .012; P, N, D = [np.where(mid[:, None], q * V(0, 1, 1), q) for q in (P, N, D)]; L = ar(L) * jit(n, jl); C, NN = drape(P, unit3(N), unit3(D), L, m, ar(off0), ar(off), ar(grav), ar(cling), K.base if A is None else A, floor)
    locks(C, NN, ar(w) * jit(n, .10), bone, [pal[i] for i in R_.integers(0, len(pal), n)] if not isinstance(pal, str) else pal, ridge, back, soft, R_.uniform(-1, 1, n) * curl * ~mid)
def keep(m, *a): return [q[m] if not isinstance(q, (str, float)) and np.ndim(q) else q for q in a]
def ring(line, ts, count, a0, a1, A, far=.7, up=None):
    """Staggered rows round a line. Angle 0 looks to the front (+z) or to `up`, 180 to the back. Returns points, normals, line direction, t, angle."""
    line = catmull([V(*p) for p in line], 80); O, D, TT, AA, TN = [], [], [], [], []
    for i, t in enumerate(ts):
        j = int(np.clip(t, 0, 1) * 79); T = unit(line[min(79, j + 1)] - line[max(0, j - 1)]); u = V(0, 0, 1) if up is None else V(*up); u = unit(u - T * np.dot(u, T)); s = np.cross(T, u); s = s if s[0] > 0 else -s; k = count(t) if callable(count) else count
        for q in range(k + 1):
            a = a0 + (a1 - a0) * (q + .5 * (i % 2)) / k
            if a > a1 + 1e-6: continue
            a = np.radians(a); O.append(line[j]); D.append(u * np.cos(a) + s * np.sin(a)); TT.append(t); AA.append(np.degrees(a)); TN.append(T)
    O, D, TT, AA, TN = map(np.array, (O, D, TT, AA, TN)); P, ok = hits(O, D, far, A); N = grads(A, P); ok &= field(K.base, P) > -.022; return P[ok], N[ok], TN[ok], TT[ok], AA[ok]
FURS = ('fur', 'fur1', 'fur2'); DEEP = ('deep', 'deep1', 'fur1')
if not os.environ.get('NOFUR'):
    AX = [(0, .10, -.24), (0, .34, -.24), (0, .62, -.19), (0, .92, -.13), (0, 1.12, -.08)]
    # ---- the robe, from the hem upwards. 1: skirt and body
    P, N, T, t, a = ring(AX, np.linspace(.10, .92, 9), lambda t: int(np.interp(t, [0, .5, 1], [19, 19, 15])), 0, 180, TORSO); g = smooth(60, 120, a); coat(P, N, V(0, -1, 0) + N * .15, lerp(.22, .38, g), lerp(.026, .034, g), np.where(t < .33, 'hips', np.where(t < .66, 'spine', 'chest')), DEEP if False else FURS, off=lerp(.026, .045, g), grav=.06, cling=lerp(.5, .15, g))
    # 2: thighs and shins
    P, N, T, t, a = ring([A_, N_], np.linspace(.30, 1.02, 5), 13, 0, 360, LEGS, up=(0, 1, 0)); coat(P, N, T * .5 + V(.1, -1, 0), .22, .026, 'baR', FURS, off=.030, grav=.20, cling=.4)
    P, N, T, t, a = ring([N_, F_], np.linspace(.02, .72, 6), 12, 0, 360, LEGS); coat(P, N, T + N * .10, .19 - .05 * t, .024, 'bbR', FURS, off=.034, grav=.10, cling=.3)
    # 3: arms, then the sleeves: long fringes that hang from under the forearm
    P, N, T, t, a = ring([S_, E_], np.linspace(.10, 1.0, 7), 13, 0, 360, ARMS); coat(P, N, T + V(0, -.3, -.1), .26, .027, 'faR', FURS, off=.036, grav=.12, cling=.3)
    P, N, T, t, a = ring([E_, W_], np.linspace(.04, .90, 7), 12, 0, 360, ARMS, up=(0, 1, 0)); dn = smooth(70, 130, np.minimum(a, 360 - a)); coat(P, N, T * lerp(1., .5, dn)[:, None] + V(0, -1, 0) * (.25 + .75 * dn)[:, None], lerp(.17, .33, dn), lerp(.023, .028, dn), 'fbR', FURS, off=lerp(.026, .05, dn), grav=lerp(.12, .20, dn), cling=lerp(.3, .0, dn), back=False)
    # 4: the cape: big soft locks from the neck over chest, shoulders and back
    P, N, T, t, a = ring([(0, 1.02, -.11), (0, 1.16, -.06), (0, 1.32, .03)], np.linspace(.18, .95, 5), 21, 0, 180, TORSO); g = smooth(40, 85, a); coat(P, N, N * V(1, 0, 1) * .9 + V(0, -1., 0), lerp(.26, .50, g) * (1 - .15 * t), lerp(.028, .040, g), 'chest', FURS, m=11, off0=.02, off=lerp(.04, .06, g), grav=lerp(.10, .16, g), cling=.12, ridge=.34)
    # ---- the head: rows start at the edge of the bare face and run back over the skull
    EDGE = catmull([(0, .126, 0), (.05, .132, 0), (.100, .122, 0), (.142, .088, 0), (.156, .035, 0), (.150, -.030, 0), (.130, -.095, 0), (.104, -.150, 0), (.062, -.192, 0), (0, -.204, 0)], 200)
    P0 = None
    ac = np.r_[0, np.cumsum(np.linalg.norm(np.diff(EDGE, axis=0), axis=1))]; ac /= ac[-1]
    for r in range(10):
        k = 25; u = (np.arange(k + 1) + .5 * (r % 2)) / k; u = u[u <= 1 + 1e-6]; ed = np.stack([np.interp(u, ac, EDGE[:, i]) for i in range(2)], 1); rad = unit3(np.c_[ed - V(0, -.02), np.zeros(len(u))]); O = np.c_[ed, np.full(len(u), .9)] * H + HC; f_t = np.linspace(0, 1.25 * H, 300); F = field(SKULL, (O[:, None] + V(0, 0, -1.) * f_t[None, :, None]).reshape(-1, 3)).reshape(len(u), -1); i = np.argmax(F < 0, 1); p = O - V(0, 0, 1) * f_t[i][:, None]; n = grads(SKULL, p); d = unit3(rad * .55 + V(0, 0, -1.) + V(0, -.12, 0))
        for _ in range(r * 2): d = unit3(d - n * (d * n).sum(1)[:, None]); p = p + d * .026 * H; p = p - n * field(SKULL, p)[:, None]; n = grads(SKULL, p); d = unit3(d * .8 + (unit3((p - HC) * V(1, 1, 0)) * .30 + V(0, 0, -.8)) * .2)
        ang = np.degrees(np.arctan2(np.abs(ed[:, 0]), ed[:, 1] + .02)); chk = smooth(55, 110, ang); ok = p[:, 1] > HC[1] - .235 * H; L_ = lerp(lerp(.075, .15, min(1, r / 5)), lerp(.10, .25, min(1, r / 3)), chk) * H; D = rad * lerp(.35, .9, chk)[:, None] + V(0, 0, -1.) * lerp(1., .55, chk)[:, None] + V(0, -1, 0) * (.55 * chk)[:, None]
        coat(*keep(ok, p, n, D, L_), lerp(.012, .022, min(1, r / 4)) * H, 'head', ('short', 'fur', 'fur2') if r < 2 else FURS, m=8, off0=.006, off=.014 + .003 * min(r, 6), grav=(.04 + .10 * chk)[ok], cling=.35, ridge=.32, A=SKULL)
# ================= colours
def furpaint(p, t, x, P):
    """Steam-white hair. Ember-warm where it leaves the skin, cream along the lock, pure white at the tip; fine strands run its whole length."""
    k, w = p['fur']; e_ = np.abs(2 * x - 1); nz = noise3(P, 7., 2) - .5; ts = [0, .16, .40, .72, 1]; cs = np.array([X_(q) for q in ('#a8523d', '#d99b80', '#eedccb', '#fbf4ea', '#ffffff')]); T_ = np.clip(t + nz * .16 - .06 * w, 0, 1); c = np.stack([np.interp(T_, ts, cs[:, i]) for i in range(3)], 1); c = mix(c, c * X_('#f0dcd0'), np.full(len(t), .5 * max(w, 0)))
    st_ = .5 + .5 * np.sin(x * 30 + nz * 14); s2 = .5 + .5 * np.sin(x * 13 + nz * 9 + 1); c = c * (k * (1 - .10 * st_ * smooth(1, .8, t) - .09 * s2))[:, None]; c = c * (1 - V(.16, .26, .30) * (e_ ** 3 * smooth(1., .5, t))[:, None]); return c, -.0008 * st_, np.full(len(t), .80), c * (V(1., .35, .12) * (smooth(.22, .0, t) * .18)[:, None])
def coalpaint(P, N): return np.tile(X_('#2b2726'), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .8), np.zeros((len(P), 3))
def fpt(x, y, z0=.9): o = h(x, y, z0); t = np.linspace(0, 1.2 * H, 500); f = field(K.base, o + V(0, 0, -1.) * t[:, None]); i = np.nonzero(f < 0)[0]; return (o - V(0, 0, 1.) * t[i[0] if len(i) else -1] - HC) / H
def fline(pts, w0):
    C = catmull([fpt(*p) for p in pts], 60); W = w0 * np.sin(PI * np.clip(np.linspace(.05, .95, 60), 0, 1)) ** .6; T = cKDTree(C); return lambda q: (lambda d, j: smooth(1.25, .55, d / W[j]))(*T.query(q, workers=-1))
WR = [fline(p, w) for p, w in (([(-.085, .116), (-.04, .122), (0, .118), (.04, .122), (.085, .116)], .0040), ([(.012, .058), (.016, .074), (.012, .090)], .0036),
    ([(.028, .000), (.060, -.012), (.094, -.002), (.120, .020)], .0044), ([(.040, -.016), (.074, -.030), (.108, -.018), (.134, .002)], .0034), ([(.122, .040), (.146, .050)], .0030), ([(.124, .030), (.150, .032)], .0030),
    ([(.030, -.036), (.062, -.058), (.088, -.090), (.100, -.120)], .0046), ([(.060, -.034), (.094, -.058), (.116, -.092)], .0032), ([(-.030, -.166), (0, -.160), (.030, -.166)], .0030))]
SHIELD = [(0, .128), (.05, .134), (.102, .124), (.146, .090), (.160, .035), (.154, -.030), (.134, -.097), (.107, -.153), (.064, -.196), (-.01, -.208), (-.01, .128)]
def paint(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .72); n1, n2 = noise3(P, 5., 3) - .5, noise3(P, 38., 3) - .5
    c = mix(X_('#c98a72'), X_('#e6cdbb'), smooth(.2, .7, noise3(P, 9., 3)))                                                     # skin under the coat, warm
    face = smooth(.006, -.006, poly(x, y, SHIELD)) * (z > .02); d_ = (A - W_) @ unit(V(-.10, -.74, .66)); hnd = smooth(-.004, .012, d_ + .010 * n2) * (np.linalg.norm(A - W_, axis=1) < .42) * (A[:, 2] > .40) * (A[:, 1] > .30); ft = smooth(.115, .095, A[:, 1] + .03 * n2) * (A[:, 2] > .16) * (A[:, 0] > .12); ear = smooth(1.2, 1.0, np.linalg.norm(((A - h(.196, .040, -.035)) @ ER) / (V(.040, .060, .036) * H), axis=1)); bare = np.maximum.reduce([face, hnd, ft, ear])
    s = mix(X_('#c33c2a'), X_('#d9543a'), smooth(-.2, .25, n1 + .35 * N[:, 1])); s = s * (1 + .22 * n2)[:, None]
    F = face > .01; dk = lambda c0, r, k: k * smooth(1.25, .45, np.linalg.norm((Q - V(*c0)) / V(*r), axis=1)) * F
    s = mix(s, X_('#7d1f1c'), np.clip(dk((.066, .036, .215), (.062, .036, .06), .75) + dk((0, -.10, .29), (.012, .02, .03), .3), 0, 1)); s = mix(s, X_('#ee7a55'), np.clip(dk((.098, -.012, .165), (.042, .026, .05), .55) + dk((0, .010, .25), (.016, .055, .06), .50) + dk((.035, -.105, .28), (.036, .022, .04), .35) + dk((.05, .104, .20), (.07, .018, .05), .35), 0, 1)); s = mix(s, X_('#9c2a22'), smooth(.085, .150, x) * F * .45 + smooth(-.150, -.200, y) * F * .3)
    w = np.max([g(q if i in (0, 8) else Q) for i, g in enumerate(WR)], 0) * F; kn = np.zeros(n)
    dy = q[:, 1] - lipy(q[:, 0]); lip = smooth(.0062, .0018, np.abs(dy)) * (z > .12) * (x < .102) * F; nost = smooth(1.15, .8, np.linalg.norm((Q - V(.0125, -.066, .292)) / V(.0085, .0095, .02), axis=1)) * F
    s = mix(s, X_('#ff9348'), w * .85); em = em + X_('#ff6a20') * (w * .42)[:, None]; hm = hm - .0022 * w; s = mix(s, X_('#3d0d10'), np.clip(lip + nost, 0, 1) * .95); hm = hm - .002 * lip
    c = mix(c, s, bare); ro = lerp(ro, .52, bare); hm = hm + bare * .0012 * n2; em = em * bare[:, None]
    for e_ in K.dec: d = A - e_['o']; so = np.exp(-(np.linalg.norm(d, axis=1) / (e_['z'] * 1.15)) ** 4); c = mix(c, X_('#5c1517'), so * .45 * bare)
    return c, hm, ro, em
for bn, p, d, u, k in NAILS: Q = np.stack([unit(np.cross(d, u)), d, u], 1); K.ball(p, k, 'nail', bn, True, (.78, 1.15, .42), Q)
K.coat('#e6cdbb', '#e6cdbb', '#e6cdbb')
K.pose = dict(neck=[.0, .10, 0], head=[.03, .16, .03])
K.alive = .10; K.save(tris=46000)
