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
FP, FN, TREE = [], [], []
def soft_normals(v, f, _n=kit_.normals):
    """Every lock is lit mostly like the body under it, so the coat reads as soft layers and not as chips."""
    n = _n(v, f)
    if FP:
        if not TREE: TREE.extend([cKDTree(np.vstack(FP)), np.vstack(FN)])
        d, j = TREE[0].query(v); m = d < 1e-7; n[m] = TREE[1][j[m]]
    return n
kit_.normals = soft_normals
class Monk(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return furpaint(p, t, x, P) if p.get('fur') else coalpaint(P, N) if p.get('coal') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(P, N)
K = Monk('fire_02'); b = K.b; B = b.bone; K.shade = (.74, .52, .50)
for n, k, w in (('fur', 1., 0.), ('fur1', .95, .3), ('fur2', 1.03, -.2), ('deep', .86, .7), ('deep1', .80, .9), ('short', .97, .35)): K.pal(n, ['#ffffff']); K.pals[n]['fur'] = (k, w)
K.pal('coal', ['#2b2726']); K.pals['coal']['coal'] = 1; K.pal('cord', ['#e9d9c8', '#fff8ee']); K.pal('nail', ['#3a1512', '#4d211b', '#8a4a3c'], rough=.4); K.pal('steam', ['#ffe9d8', '#fff8f2', '#ffffff'], glow=(.10, .42))
# ================= body: a pear that sits. Rump on the floor, round back, knees up, forearms resting on them
H = K.H = 1.20; K.S, K.L = 1.2, .4; HC = K.hc = V(0, 1.395, .235); h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .32, -.26]); B('spine', 'hips', [0, .58, -.22]); B('chest', 'spine', [0, .84, -.16]); B('neck', 'chest', [0, 1.10, -.03]); B('head', 'neck', HC + V(0, -.12, -.14) * H); B('jaw', 'head', HC + V(0, -.11, .04) * H); B('tail0', 'hips', [0, .22, -.54])
K.nk = [V(0, 1.10, -.03), HC]; K.nb = K.nk[0]; K.tail = [V(0, .22, -.54), V(0, .2, -.72)]
b.ell('hips', [0, .29, -.24], [.350, .295, .345], .10); b.ell('spine', [0, .53, -.18], [.345, .34, .315], .12); b.ell('chest', [0, .84, -.13], [.275, .28, .245], .12); b.ell('chest', [0, .98, -.20], [.235, .20, .185], .10); b.ell('chest', [.155, 1.02, -.09], [.150, .130, .155], .09); b.cap('neck', [0, 1.02, -.08], HC + V(0, -.03, -.11), .215, .190, .12)
S_, E_, W_ = V(.275, 1.03, -.06), V(.505, .655, .030), V(.420, .690, .450); A_, N_, F_ = V(.175, .28, -.14), V(.400, .495, .245), V(.360, .105, .300)
for q, p, j in (('fa', 'chest', S_), ('fb', 'fa', E_), ('fc', 'fb', W_), ('ba', 'hips', A_), ('bb', 'ba', N_), ('bc', 'bb', F_)): K.pair(q, p, j)
b.cap('faR', S_, E_, .115, .080, .06); b.ell('faR', lerp(S_, E_, .42) + V(0, 0, .02), [.105, .19, .110], .05, align(E_ - S_)); b.cap('fbR', E_, W_, .080, .050, .04); b.ell('fbR', lerp(E_, W_, .32), [.088, .16, .088], .04, align(W_ - E_))
b.cap('baR', A_, N_, .165, .105, .08); b.ell('baR', lerp(A_, N_, .45), [.145, .24, .150], .06, align(N_ - A_)); b.cap('bbR', N_, F_, .100, .056, .05); b.ell('bbR', lerp(N_, F_, .34) + V(.004, 0, -.030), [.088, .15, .096], .05, align(F_ - N_))
b.cap('tail0', [0, .24, -.48], [0, .17, -.66], .085, .040, .06)
NAILS = []
def ball(c, r, pal, bone, mirror=True, sq=(1, 1, 1), R=None, n=8, m=10):
    a, b_ = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 2 * PI; v = np.stack([np.outer(np.cos(a), np.cos(b_)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b_))], 2)[1:-1].reshape(-1, 3); v = np.vstack([v, [0, -1, 0], [0, 1, 0]]) * V(*sq) * r; v = v if R is None else v @ np.asarray(R).T; q = n - 2; f = [x for i in range(q - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, (i + 1) * m + j, i * m + k], [i * m + k, (i + 1) * m + j, (i + 1) * m + k])] + [[q * m, j, (j + 1) % m] for j in range(m)] + [[q * m + 1, (q - 1) * m + (j + 1) % m, (q - 1) * m + j] for j in range(m)]; f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where(((g * v[f].mean(1)).sum(1) > 0)[:, None], f, f[:, ::-1]); K.parts.append(((v + c, f, np.c_[np.clip((v[:, 1] / r / sq[1] + 1) / 2, 0, 1) * .9995 + 2 * K.T(pal), np.zeros(len(v))]), 8, bone, mirror))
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
e('head', (0, .055, -.045), (.188, .168, .215), .06); e('head', (.098, -.055, .035), (.080, .100, .125), .07)
e('head', (0, .025, .130), (.136, .085, .088), .06)                                                                           # the flat plate of the face
c('head', (0, .080, .202), (.078, .083, .190), .028, .030, .028); c('head', (.078, .083, .190), (.146, .052, .116), .030, .019, .035)      # one straight brow bar, dropping at the temples
e('head', (0, -.078, .185), (.088, .080, .125), .05); e('head', (0, -.092, .270), (.076, .050, .062), .035)                                 # the long square muzzle of a macaque
c('head', (0, .056, .200), (0, -.048, .318), .024, .017, .030); e('head', (.0105, -.058, .322), (.0150, .0115, .0130), .010)      # flat nose that runs down to the lip
c('head', (.052, -.014, .192), (.120, .004, .145), .021, .027, .035)                                                         # cheekbone under the eye
b.cut('head', h(.066, .031, .240), V(.047, .027, .034) * H, .024 * H, rot(0, 18, -4))
b.ell('head', h(.0625, .028, .182), V(.042, .038, .038) * H, .010 * H)
b.cut('head', h(.0110, -.070, .336), V(.0048, .0080, .012) * H, .004 * H, rot(20, 0, 32))
b.cut('head', h(0, -.094, .338), V(.0030, .018, .010) * H, .009 * H)
e('jaw', (0, -.160, .150), (.078, .042, .110), .045); e('jaw', (0, -.158, .232), (.046, .029, .040), .03)
LX, LY = [0, .018, .040, .064, .086, .104, .14], [-.1290, -.1330, -.1350, -.1300, -.1165, -.0985, -.084]; lipy = lambda x_: PchipInterpolator(LX, LY)(np.clip(np.abs(x_), 0, .14))      # closed lips, corners just lifted
for x_ in np.linspace(.0, .080, 17): b.cut('jaw', h(x_, lipy(x_), .262 - x_ * .3), V(.0100, .0030 * (1 - .6 * (x_ / .08) ** 3), .110) * H, .005 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(0, x_ - .004)), .008 if x_ > .004 else .008))))
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.10, .40)
E0 = len(b.p); ER = rot(0, 38, -14); b.ell('head', h(.205, .030, -.030), V(.036, .056, .030) * H, .012 * H, ER); b.cut('head', h(.217, .032, -.007), V(.021, .038, .018) * H, .008 * H, ER); E1 = len(b.p)
EYES['monk'] = [(-1.06, -.20), (-.62, -.02), (-.08, .045), (.48, .015), (1.10, -.16), (.76, -.32), (.26, -.43), (-.26, -.43), (-.78, -.35)]
K.look('monk', at=(.064, .027, .218), look=(.22, -.05, .97), size=.046, top='#c0560c', low='#ffc24a', tilt=1, lid=.0, slit=.44, tall=.44, iris=(.0, -.07, .47), white='#421714', lash='#2a0c0c', glow=.35)
def lid(off, r, d_, k, i0=0, i1=8, up=True):
    """A soft fold of skin that follows the rim of the eye."""
    q = K.dec[0]; pts = EYES['monk'][:5] if up else [EYES['monk'][i] for i in (0, 8, 7, 6, 5, 4)]; p = catmull([(x_, y_, 0) for x_, y_ in pts], 9)[:, :2]; o = q['o'] + (q['u'] * (p[:, :1] * 1.05) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H
    for i in range(i0, i1): b.cap('head', o[i], o[i + 1], r * H * (1 - .30 * abs(i - 4) / 4), r * H * (1 - .30 * abs(i - 3) / 4), k * H)
lid(.34, .0135, .000, .012); lid(.72, .0150, -.004, .020); lid(-.32, .0080, -.004, .012, up=False)
K.nline = catmull([V(0, .98, -.12), K.nk[0], HC], 40); K.bline = catmull([V(0, 1.10, -.1), V(0, .6, -.2), V(0, .25, -.3)], 40); K.freeze()
part = lambda *q: K.base[np.isin(K.base[:, 1], [b.names[z] for z in q])]; TORSO, ARMS, LEGS = part('hips', 'spine', 'chest', 'neck'), part('faR', 'fbR'), part('baR', 'bbR'); SKULL = K.base[np.isin(K.base[:, 1], [b.names['head'], b.names['jaw']]) & ~np.isin(np.arange(len(K.base)), np.arange(E0, E1))]
# ================= hair tools: thousands of small decisions made together. hits(): where rays leave the body. drape(): lets every hair run over the body and fall with its weight
R_ = np.random.default_rng(7); jit = lambda n, a: R_.uniform(1 - a, 1 + a, n)
def hits(O, D, far=.7, A=None, n=150):
    A = K.base if A is None else A; O, D = [np.array(q) for q in np.broadcast_arrays(np.atleast_2d(np.asarray(O, float)), unit3(np.atleast_2d(np.asarray(D, float))))]; t = np.linspace(0, far, n); F = field(A, (O[:, None] + D[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), n); ok = (F > 0).any(1); i = np.where(ok, np.argmax(F > 0, 1), n - 1); i = np.maximum(i, 1); q = np.arange(len(O)); f0, f1 = F[q, i - 1], F[q, i]; T_ = t[i - 1] + (t[1] - t[0]) * np.clip(-f0 / (f1 - f0 + 1e-9), 0, 1); return O + D * T_[:, None], ok
def drape(P, N, D, L, m, off0, off, grav, cling, A, floor=.014):
    n = len(P); C, NN = np.zeros((n, m, 3)), np.zeros((n, m, 3)); t = np.linspace(0, 1, m); D = unit3(D - N * np.minimum((D * N).sum(1), 0)[:, None]); p = P - N * .012; C[:, 0], NN[:, 0] = p, N; st_ = (L / (m - 1))[:, None]; up = V(0, 1, 0)
    for j in range(1, m):
        D = unit3(D - up * grav[:, None] * (.35 + t[j])); q = p + D * st_; o = off0 + (off - off0) * t[j]; f = field(A, q); g = grads(A, q, .003); dv = o - f; q = q + g * np.where(dv > 0, dv, dv * cling)[:, None]; q[:, 1] = np.maximum(q[:, 1], floor + .010 * t[j]); D = unit3(q - p); p = p + D * st_; free = smooth(.03, .10, field(A, p))[:, None]; C[:, j] = p; NN[:, j] = unit3(unit3(g + NN[:, j - 1] * .6) * (1 - free) + unit3(p * V(1, 0, 1) - V(0, -.30, -.16)) * free)
    return C, NN
TA_, WA_ = np.array([0, .14, .31, .50]), np.array([.50, .88, 1., .96])
def locks(C, NN, w, bone, pal, ridge=.30, back=False, soft=.80, curl=0., mir=None):
    """Turns hair lines into locks: a rounded bundle that comes apart into three uneven, hair-thin tips. x runs 0..1 across the lock."""
    n, m = C.shape[:2]; t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=1)); Q = unit3(np.cross(T, NN)); mids = (np.abs(C[..., 0]).max(1) < .012) & (mir is None); Q[mids] = V(1, 0, 0) * np.where(Q[mids][:, m // 2, :1] < 0, -1, 1)[:, None]; M_ = np.cross(Q, T); curl = np.broadcast_to(curl, (n,)); ln = np.linalg.norm(C[:, -1] - C[:, 0], axis=1); wv = R_.uniform(0, 6.28, n)[:, None]; C = C + Q * ((curl[:, None] * (t ** 2 * .5 + .10 * np.sin(t * 6.283)) + .018 * np.sin(t[None] * 7.5 + wv) * t[None] * ~mids[:, None]) * ln[:, None])[..., None]
    X = np.array([-1, -1 / 3, 1 / 3, 1.]); rd = np.broadcast_to(np.asarray(ridge, float), (n,))
    for i in range(n):
        ridge = rd[i]; ht = np.array([-.25, .85, .85, -.25]) * ridge
        at = lambda A, q: np.stack([np.interp(q, t, A[i][:, j]) for j in range(3)], -1); g = V(0, 1, 1) if mids[i] else V(1, 1, 1); wi = w[i]
        c_, q_, h_, n_ = at(C, TA_) * g, at(Q, TA_), at(M_, TA_), at(NN, TA_) * g; v = [(c_[:, None] + q_[:, None] * (WA_ * wi)[:, None, None] * X[None, :, None] + h_[:, None] * (WA_ * wi)[:, None, None] * ht[None, :, None]).reshape(-1, 3)]; nb = [np.repeat(n_, 4, 0)]; gn = [(h_[:, None] + q_[:, None] * (X * .8)[None, :, None]).reshape(-1, 3)]; tt, xx = [np.repeat(TA_, 4)], [np.tile((X + 1) / 2, 4)]; f = [x for r in range(3) for k in range(3) for a in [r * 4 + k] for x in ([a, a + 1, a + 4], [a + 1, a + 5, a + 4])]; o = 16; le = R_.permutation([1., R_.uniform(.84, .95), R_.uniform(.74, .88)]) if R_.random() < .6 else np.array([R_.uniform(.80, .92), 1., R_.uniform(.80, .92)]); sw = R_.uniform(-.45, .45, 3)
        for k in range(3):
            tq = .5 + (le[k] - .5) * np.array([.36, .70, 1.]); u = np.array([.36, .70, 1.]); hw = wi * .33 * np.array([.80, .44, 0]); xc = wi * (X[k] + X[k + 1]) / 2 * (1 + .10 * u - .55 * u ** 2) + wi * sw[k] * u ** 2; cc, qq, hh, nn_ = at(C, tq) * g, at(Q, tq), at(M_, tq), at(NN, tq) * g; cc = cc + qq * xc[:, None] + hh * (wi * ridge * np.array([.62, .45, .2]) * (1 if k == 1 else .65))[:, None]
            for r in (0, 1): v += [cc[r] - qq[r] * hw[r], cc[r] + qq[r] * hw[r]]; nb += [nn_[r], nn_[r]]; gn += [hh[r] - qq[r] * .5, hh[r] + qq[r] * .5]; tt.append([tq[r]] * 2); xx.append([k / 3 + .04, (k + 1) / 3 - .04])
            v.append(cc[2]); nb.append(nn_[2]); gn.append(hh[2]); tt.append([1.]); xx.append([(k + .5) / 3]); a = 12 + k; f += [[a, a + 1, o], [a + 1, o + 1, o], [o, o + 1, o + 2], [o + 1, o + 3, o + 2], [o + 2, o + 3, o + 4]]; o += 5
        v, nb, gn = np.vstack(v), np.vstack(nb), np.vstack(gn); f = np.array(f); e_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if e_ @ h_.sum(0) > 0 else f[:, ::-1]; nn = unit3(unit3(nb) * soft + unit3(gn) * (1 - soft)); tt, xx = np.concatenate(tt) * .9995, np.concatenate(xx)
        if back: o = len(v); v = np.vstack([v, v - gn * 4e-4]); f = np.vstack([f, f[:, ::-1] + o]); nn = np.vstack([nn, -nn]); tt, xx = np.r_[tt, tt], np.r_[xx, xx]
        mid = mids[i]; K.parts.append(((v, f, np.c_[tt + 2 * K.T(pal[i] if not isinstance(pal, str) else pal), xx]), 8, bone if isinstance(bone, str) else bone[i], not mid if mir is None else mir)); FP.extend([v] if mid else [v, v * V(-1, 1, 1)]); FN.extend([nn] if mid else [nn, nn * V(-1, 1, 1)])
def coat(P, N, D, L, w, bone, pal=('fur', 'fur1', 'fur2'), m=8, off0=.012, off=.030, grav=.10, cling=.5, ridge=.42, back=False, soft=.72, curl=.10, A=None, jl=.12, floor=.014):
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
            a = np.radians(a + (0 if a < a0 + 1e-6 or a > a1 - 1e-6 else R_.uniform(-.24, .24) * (a1 - a0) / k)); O.append(line[int(np.clip(j + R_.uniform(-.30, .30) * 80 / max(3, len(ts) + 2), 0, 79))]); D.append(u * np.cos(a) + s * np.sin(a)); TT.append(t); AA.append(np.degrees(a)); TN.append(T)
    O, D, TT, AA, TN = map(np.array, (O, D, TT, AA, TN)); P, ok = hits(O, D, far, A); N = grads(A, P); ok &= field(K.base, P) > -.022; return P[ok], N[ok], TN[ok], TT[ok], AA[ok]
def fpt(x, y, z0=.9): o = h(x, y, z0); t = np.linspace(0, 1.2 * H, 500); f = field(K.base, o + V(0, 0, -1.) * t[:, None]); i = np.nonzero(f < 0)[0]; return (o - V(0, 0, 1.) * t[i[0] if len(i) else -1] - HC) / H
FURS = ('fur', 'fur1', 'fur2'); DEEP = ('deep', 'deep1', 'fur1')
if not os.environ.get('NOFUR'):
    AX = [(0, .10, -.24), (0, .34, -.24), (0, .60, -.18), (0, .86, -.13), (0, 1.02, -.10)]
    # ---- the robe, from the hem upwards. 1: skirt and body
    P, N, T, t, a = ring(AX, np.linspace(.08, .94, 9), lambda t: int(np.interp(t, [0, .5, 1], [25, 25, 18])), 0, 180, TORSO); g = smooth(55, 110, a); coat(P, N, V(0, -1, 0) + N * (.12 + .5 * smooth(.45, .1, P[:, 1]))[:, None], np.minimum(lerp(.24, .46, g), P[:, 1] * .95 + .12), lerp(.024, .031, g), np.where(t < .33, 'hips', np.where(t < .66, 'spine', 'chest')), off=lerp(.030, .060, g), grav=.05, cling=lerp(.4, .10, g), jl=.2, curl=.14)
    # 2: thighs and shins
    P, N, T, t, a = ring([A_, N_], np.linspace(.24, 1.02, 7), 16, 0, 360, LEGS, up=(0, 1, 0)); coat(P, N, T * .55 + V(.1, -.9, 0), .29, .025, 'baR', off=.036, grav=.22, cling=.3, jl=.2, curl=.14)
    P, N, T, t, a = ring([N_, F_], np.linspace(.0, .68, 6), 14, 0, 360, LEGS); coat(P, N, T + N * .10, .24 - .07 * t, .0235, 'bbR', off=.036, grav=.10, cling=.2, jl=.2, curl=.14)
    # 3: arms, then the sleeves: long fringes that hang from under the forearm
    P, N, T, t, a = ring([S_, E_], np.linspace(.28, 1.0, 6), 15, 0, 360, ARMS); coat(P, N, T + V(0, -.3, -.1), .30, .026, 'faR', off=.036, grav=.12, cling=.3, jl=.2, curl=.14)
    P, N, T, t, a = ring([E_, W_], np.linspace(.04, .90, 8), 15, 0, 360, ARMS, up=(0, 1, 0)); dn = smooth(60, 120, np.minimum(a, 360 - a)); coat(P, N, T * lerp(1., .45, dn)[:, None] + V(0, -1, 0) * (.25 + .75 * dn)[:, None], lerp(.20, .36, dn), lerp(.021, .028, dn), 'fbR', off=lerp(.026, .05, dn), grav=lerp(.14, .16, dn), cling=lerp(.3, .0, dn), jl=.22, curl=.16)
    # 4: the cape: big soft locks from the neck over shoulders and back, and two broad falls that meet on the chest
    for ts, k, L_, w_, o_ in (((.08, .24, .36), 17, .62, .046, .066), ((.50, .62, .74), 17, .50, .042, .080), ((.86, .94, 1.), 15, .36, .036, .092)):
        P, N, T, t, a = ring([(0, .92, -.13), (0, 1.02, -.10), (0, 1.16, -.02), (0, 1.24, .06)], ts, k, 0, 180, TORSO); g = smooth(35, 80, a); coat(P, N, N * V(1, 0, 1) * lerp(.2, 1.1, g)[:, None] + V(0, -1., 0) + V(-.35, 0, 0) * ((1 - g) * (a > 8))[:, None], lerp(.55, 1., g) * L_, lerp(.75, 1., g) * w_, 'chest', m=12, off0=.02, off=lerp(.55, 1., g) * o_, grav=lerp(.08, .15, g), cling=.10, ridge=.46, jl=.2, curl=.16)
    # throat: fills the space between chin and ruff
    P, N, T, t, a = ring([(0, 1.02, -.02), (0, 1.26, .12)], (.45, .62, .80, .96), 13, 0, 120, np.vstack([TORSO, SKULL]), up=(0, 0, 1)); coat(P, N, V(0, -1, 0) + N * V(.5, 0, .35), .26, .026, 'neck', m=9, off0=.008, off=.05, grav=.10, cling=.1, jl=.2, curl=.14, A=np.vstack([TORSO, SKULL]))
    # ---- the head: rows start at the edge of the bare face and run back over the skull
    EDGE = catmull([(0, .108, 0), (.05, .116, 0), (.100, .106, 0), (.138, .074, 0), (.150, .028, 0), (.142, -.030, 0), (.122, -.090, 0), (.098, -.142, 0), (.058, -.180, 0), (0, -.190, 0)], 200)
    P0 = None
    ac = np.r_[0, np.cumsum(np.linalg.norm(np.diff(EDGE, axis=0), axis=1))]; ac /= ac[-1]
    for r in range(12):
        k = 34 if r < 3 else 27; u = (np.arange(k + 1) + .5 * (r % 2)) / k; u = u + (u > .01) * (u < .99) * R_.uniform(-.26, .26, len(u)) / k; u = u[u <= 1 + 1e-6]; ed = np.stack([np.interp(u, ac, EDGE[:, i]) for i in range(2)], 1); rad = unit3(np.c_[ed - V(0, -.02), np.zeros(len(u))]); O = np.c_[ed, np.full(len(u), .9)] * H + HC; f_t = np.linspace(0, 1.25 * H, 300); F = field(SKULL, (O[:, None] + V(0, 0, -1.) * f_t[None, :, None]).reshape(-1, 3)).reshape(len(u), -1); i = np.argmax(F < 0, 1); hitok = (F < 0).any(1); p = O - V(0, 0, 1) * f_t[i][:, None]; n = grads(SKULL, p); d = unit3(rad * .55 + V(0, 0, -1.) + V(0, -.12, 0))
        st_ = np.r_[0, .55, 1.15, np.arange(1, 14) + 1.0][r] * 1.75 * (1 + .10 * np.sin(np.arange(len(u)) * 2.4)); sn = int(np.ceil(st_.max())) if r else 0
        for z_ in range(sn): d = unit3(d - n * (d * n).sum(1)[:, None]); p = p + d * (.027 * H * np.clip(st_ - z_, 0, 1))[:, None]; p = p - n * field(SKULL, p)[:, None]; n = grads(SKULL, p); d = unit3(d * .8 + (unit3((p - HC) * V(1, 1, 0)) * .30 + V(0, 0, -.8)) * .2)
        ang = np.degrees(np.arctan2(np.abs(ed[:, 0]), ed[:, 1] + .02)); chk = smooth(55, 105, ang); chin = smooth(150, 175, ang); ok = (p[:, 1] > HC[1] - .25 * H) & hitok & (np.linalg.norm((p - h(.205, .030, -.030)) / V(.040, .055, .040) / H, axis=1) > 1.) & ~((ang > 125) & (r > 7)); L_ = lerp(lerp(.085, .34, min(1, r / 6)), lerp(.10, .31, min(1, r / 4)) * (1 - .35 * chin), chk) * H; D = rad * lerp(.35, 1.0, chk)[:, None] + V(0, 0, -1.) * (lerp(1., .50, chk) * (1 - .7 * chin))[:, None] + V(0, -1, 0) * (.65 * chk)[:, None]
        coat(*keep(ok, p, n, D, L_), lerp(.0085, .0215, min(1, r / 6)) * H, 'head', ('short', 'fur', 'fur2') if r < 2 else FURS, m=9, off0=.006, off=((.007 + .004 * min(r, 7)) * lerp(.50, 1., chk))[ok], grav=(.04 + .12 * chk)[ok], cling=(.75 * (1 - chk))[ok], ridge=lerp(.16, .44, chk)[ok], A=SKULL, jl=.18, curl=.14)
    # back of the skull: falls from the crown into the cape
    el, az = [q.ravel() for q in np.meshgrid(np.radians([-12, 6, 24, 42, 60, 76]), np.linspace(0, 1, 9), indexing='ij')]; az = np.radians(180 - (az * 88 + (np.arange(54) // 9 % 2) * 5) + (az > 0) * R_.uniform(-3, 3, 54)); O = np.tile(HC + V(0, .02, -.05) * H, (54, 1)); P, ok = hits(O, np.c_[np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)], .6, SKULL); N = grads(SKULL, P); ok &= (np.linalg.norm((P - h(.205, .030, -.030)) / V(.045, .065, .050) / H, axis=1) > 1.) & (P[:, 2] < HC[2] - .06 * H); D = np.c_[P[:, 0] * .8, -np.ones(54), np.full(54, -.35)]; coat(*keep(ok, P, N, D), .30 * H, .0205 * H, 'head', FURS, m=9, off0=.012, off=.034, grav=.06, cling=.45, ridge=.32, A=SKULL, jl=.18, curl=.12)
    # brow tufts of an old one: long pale hairs that fan out over the temples
    bx = np.r_[.082, .094, .105, .115, .124, .132, .138, .090, .102, .113, .123]; by = np.r_[.106, .103, .098, .091, .082, .071, .058, .096, .091, .083, .073]; P, ok = hits(np.c_[bx, by, np.full(11, .9)] * H + HC, np.tile(V(0, 0, -1.), (11, 1)), 1.); P = np.array([HC + H * fpt(x, y) for x, y in zip(bx, by)]); N = grads(K.base, P); g = (bx - .082) / .056; coat(P, N, np.c_[.25 + 1.1 * g, .75 - .75 * g, .55 + 0 * g], (.050 + .070 * g) * H, .0072 * H, 'head', ('short', 'fur'), m=8, off0=.004, off=.020, grav=.10 + .16 * g, cling=0., ridge=.46, curl=.10, A=SKULL)
# ================= pose: one forearm rests on the knee, the other hand counts a bead in front of the belly
from scipy.optimize import least_squares
M_ = V(-1, 1, 1); eul = lambda q: rot(*np.degrees(q)); K.pose = dict(neck=[.0, .10, 0], head=[.03, .16, .03])
G_ = V(-.105, .665, .330); d1, f1 = unit(V(.92, -.22, .22)), unit(V(.18, -.12, .97)); HDR, HFR = unit(V(-.10, -.74, .66)), V(.05, .70, .74); fr3 = lambda d, f: (lambda d, f: np.stack([np.cross(d, f), d, f], 1))(unit(d), unit(f - unit(d) * np.dot(f, unit(d)))); R0 = fr3(HDR * M_, HFR * M_); RT = fr3(d1, f1) @ R0.T; TIP = ((NAILS[0][1] + NAILS[4][1]) / 2 + (NAILS[0][1] - NAILS[0][3] * .02 + NAILS[4][1] - NAILS[4][3] * .02) / 2) / 2; WT = G_ - RT @ ((TIP - W_) * M_); Sl, El, Wl = S_ * M_, E_ * M_, W_ * M_
def arm(q): Ra, Rb = eul(q[:3]), eul(q[3:]); e1 = Sl + Ra @ (El - Sl); return e1, e1 + Rb @ (Ra @ (Wl - El)), Rb @ Ra
q_ = least_squares(lambda q: np.r_[(arm(q)[1] - WT) * 20, q * .25, (arm(q)[0] - V(-.50, .66, .02)) * 2], np.zeros(6)).x; print('arm', q_.round(2), np.linalg.norm(arm(q_)[1] - WT).round(3)); Rc = RT @ arm(q_)[2].T
K.pose.update(faL=list(q_[:3]), fbL=list(q_[3:]), fcL=[float(np.arctan2(Rc[2, 1], Rc[2, 2])), float(-np.arcsin(Rc[2, 0])), float(np.arctan2(Rc[1, 0], Rc[0, 0]))])
# ================= HIS RING: the string of coals, a full loop round the neck
def onfur(a, y, o): P, _ = hits(V(0, y, -.12), V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))), .7, TORSO); n = grads(TORSO, P)[0]; return P[0] + n * o
LOW = V(.035, .590, .285); RI = [onfur(a, y, o) for a, y, o in ((8, .70, .110), (22, .79, .115), (38, .89, .150), (58, .985, .165), (88, 1.05, .160), (125, 1.09, .13), (180, 1.10, .11))]; LE = [onfur(-a, y, o) for a, y, o in ((27, .82, .115), (42, .91, .145), (60, .99, .160), (88, 1.05, .160), (125, 1.09, .13), (180, 1.10, .11))]; BEADS = []
def string(pts, r0, r1, first=True):
    """Beads touch each other along the cord and grow towards the middle of the chest."""
    C = catmull(pts, 600); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; at = lambda q: np.array([np.interp(q, s_, C[:, i]) for i in range(3)]); rad = lambda q: lerp(r0, r1, min(1, q / s_[-1])); q = 0.; o = []
    while q < s_[-1]: o.append((at(q), rad(q))); q += rad(q) * 2.06
    return C, o
CA, OA = string([LOW] + RI, .055, .036); CB, OB = string([LOW, lerp(LOW, G_, .5) + V(0, -.012, .012), G_, lerp(G_, LE[0], .5) + V(0, -.01, .03)] + LE, .055, .036)
BEADS = [(LOW, .070)] + [q for q in OA[1:] if np.linalg.norm(q[0] - LOW) > .070 + q[1] * .9] + [q for q in OB[1:] if np.linalg.norm(q[0] - LOW) > .070 + q[1] * .9]; BC, BR = np.array([q[0] for q in BEADS]), np.array([q[1] for q in BEADS]); HOLD = int(np.argmin(np.linalg.norm(BC - G_, axis=1))); BC[HOLD] = G_; NA = len(BEADS) - sum(1 for q in OB[1:] if np.linalg.norm(q[0] - LOW) > .070 + q[1] * .9)
ORD = np.r_[0, -np.arange(1, NA), np.arange(1, len(BEADS) - NA + 1)] - (HOLD - NA + 1); LEV = np.where(ORD == 0, 1., np.where(ORD < 0, .30 + .62 * np.exp(ORD / 4.5), .34))      # the bead in his fingers burns, the counted ones cool down behind it
for c_, r_ in zip(BC, BR): K.ball(c_, r_, 'coal', 'chest', False); (v, f, t), *q = K.parts.pop(); u = (v - c_) / r_; v = c_ + u * (r_ * (1 + .16 * (noise3(u * .9 + c_ * 40, 1.6, 2) - .5) + .05 * (noise3(u + c_ * 60, 4., 2) - .5)))[:, None]; K.parts.append(((v, f, t), *q))
for C_ in (CA, CB): K.hard2(C_[::12], [.0095, .0095], 'cord', 'chest', False, n=90, seg=6, ridge=.22, rn=60)
kn = LOW - V(0, .078, 0); tC = np.stack([np.stack([kn + V(np.sin(a) * r, 0, np.cos(a) * r) + V(np.sin(a) * o, -1, np.cos(a) * o + .05) * .19 * t for t in np.linspace(0, 1, 7)]) for r, o, k in ((.010, .10, 6), (.016, .26, 9)) for a in np.arange(k) / k * 6.283]); tN = unit3((tC - kn) * V(1, 0, 1) + V(0, .02, 0)); locks(tC, tN, np.full(len(tC), .013), 'chest', 'fur', .4, True, .6, 0., False); K.ball(kn + V(0, .008, 0), .017, 'cord', 'chest', False, (1, .8, 1))
# ================= steam: thin brushed wisps that lift off the coat, thicken, and roll up like the clouds on an old screen
def wisp(p, L_, side, w, bone, lean=(0, 0, 0), turns=1.25, amp=.13):
    p = V(*p); L_ = L_ * 1.30; w = w * .50; t = np.linspace(0, 1, 26); X = V(side, 0, 0); body = [p + (X * (amp * 1.15 * np.sin(q * 6.6 - .3) * (1 - .3 * q)) + V(0, q * .74, 0) + V(*lean) * q ** 1.5) * L_ for q in t[:17]]; e_ = body[-1]; d_ = unit(body[-1] - body[-2]); s_ = X if side * d_[0] > -2 else -X; r0 = .125 * L_; c_ = e_ + np.cross(V(0, 0, -side), d_) * r0; u0 = e_ - c_; curl = [c_ + rot(0, 0, -side * np.degrees(a)) @ u0 * (1 - .80 * (a / (turns * 2 * PI)) ** .8) for a in np.linspace(0, turns * 2 * PI, 22)[1:]]; C = catmull(body + curl, 46); T = unit3(np.gradient(C, axis=0)); q = np.linspace(0, 1, 46); W = w * np.interp(q, [0, .10, .30, .55, .80, 1], [.10, .60, 1., .66, .34, .03]); N_ = np.cross(T, V(0, 0, 1)); N_ = unit3(N_); f = []; v = np.stack([C + N_ * W[:, None], C + V(0, 0, 1) * (W * .42)[:, None], C - N_ * W[:, None], C - V(0, 0, 1) * (W * .42)[:, None]], 1).reshape(-1, 3)
    for i in range(45):
        for j in range(4): k = (j + 1) % 4; f += [[i * 4 + j, (i + 1) * 4 + j, i * 4 + k], [i * 4 + k, (i + 1) * 4 + j, (i + 1) * 4 + k]]
    f = np.array(f); g = v[f]; nn = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); m_ = g.mean(1) - C[np.clip(f[:, 0] // 4, 0, 45)]; f = f if (nn * m_).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(q, 4) * .9995 + 2 * K.T('steam'), np.tile([1., 0., 1., 0.], 46)]), 8, bone, False))
top = HC + V(0, .19, -.17) * H
for o, L_, sd, w, ln, tr, am in ((V(.015, 0, 0), .46, 1, .0125, (.16, 0, -.60), 1.15, .13), (V(-.02, .004, .01), .33, -1, .0110, (-.20, 0, -.55), 1.05, .13), (V(.05, -.012, .0), .22, 1, .0095, (.46, 0, -.50), .95, .10)): wisp(top + o, L_, sd, w, 'head', ln, tr, am)      # hairs that never decided to be hair
for a_, y, L_, sd, w, ln in ((112, 1.04, .33, 1, .0115, (.42, 0, -.30)), (-104, 1.04, .40, -1, .0125, (-.40, 0, -.25)), (-114, 1.01, .24, -1, .0095, (-.70, -.05, -.30))): wisp(onfur(a_, y, .04), L_, sd, w, 'chest', ln, 1.1, .12)
wisp(G_ + V(-.01, .03, .02), .18, 1, .0085, 'chest', (.10, 0, .10), 1.0)
# ================= colours
def furpaint(p, t, x, P):
    """Steam-white hair. Ember-warm where it leaves the skin, cream along the lock, pure white at the tip; grooves between the strands run its whole length."""
    k, w = p['fur']; nz = noise3(P, 7., 2) - .5; ts = [0, .14, .32, .58, 1]; cs = np.array([X_(q) for q in ('#9c4632', '#d58f72', '#f1ddcb', '#fcf6ee', '#ffffff')]); T_ = np.clip(t + nz * .16 - .06 * w, 0, 1); c = np.stack([np.interp(T_, ts, cs[:, i]) for i in range(3)], 1); c = mix(c, c * X_('#f3e2d8'), np.full(len(t), .4 * max(w, 0)))
    gr = np.exp(-((x - 1 / 3) / .055) ** 2) + np.exp(-((x - 2 / 3) / .055) ** 2) + .7 * np.exp(-(np.minimum(x, 1 - x) / .06) ** 2); fi = .5 + .5 * np.sin(x * 56 + nz * 9); s2 = .5 + .5 * np.sin(x * 21 + nz * 12 + 1); fa = smooth(1., .45, t); c = c * (1 - V(.24, .36, .40) * (gr * fa)[:, None]) * (k * (1 - .12 * fi * fa - .10 * s2))[:, None]; return c, -.0010 * gr * fa - .0005 * fi, np.full(len(t), .85), c * (V(1., .35, .12) * (smooth(.22, .0, t) * .18)[:, None] + V(.075, .068, .064))
def coalpaint(P, N):
    """Water-rounded coal: black crust dusted with ash, a few thin cracks, and the fire inside it."""
    d, j = cKDTree(BC).query(P); u = (P - BC[j]) / BR[j][:, None]; lv = LEV[j]; Q = u + BC[j] * 37 + .10 * (np.stack([noise3(u + BC[j] * 9 + o, 3.2, 2) for o in (0, 5, 11)], 1) - .5); _, i, e = cracks(Q, 1.05, 3, .8); w_ = lerp(.030, .085, lv) * (.55 + .9 * noise3(Q + 3, 2.4, 2)); v = smooth(w_ * 1.6, w_ * .15, e); ha = smooth(w_ * 6, w_ * .8, e)
    c = mix(X_('#151110'), X_('#332b29'), smooth(.2, .9, i)) * (1 + .9 * (noise3(Q, 9., 3) - .5))[:, None]; c = mix(c, X_('#8d837d'), smooth(.25, .95, N[:, 1] + .9 * (noise3(Q, 5., 3) - .5)) * (.55 - .40 * lv)); H_ = ramp(['#7d1a08', '#e8480f', '#ff9238', '#ffdc8e'], v * lerp(.55, 1., lv)); c = mix(c, X_('#5a1408'), ha * lerp(.25, .8, lv)); em = X_('#e8400c') * (ha * lerp(.03, .30, lv))[:, None] + H_ * (smooth(.1, .6, v) * lerp(.45, 1.35, lv))[:, None]; return mix(c, H_, smooth(.05, .5, v)), -.006 * v, np.full(len(P), .75), em
def fline(pts, w0):
    C = catmull([fpt(*p) for p in pts], 60); W = w0 * np.sin(PI * np.clip(np.linspace(.05, .95, 60), 0, 1)) ** .6; T = cKDTree(C); return lambda q: (lambda d, j: d / W[j])(*T.query(q, workers=-1))
WR = [fline(p, w) for p, w in (([(-.080, .101), (-.04, .107), (0, .102), (.04, .107), (.080, .101)], .0030), ([(.011, .046), (.016, .064), (.012, .082)], .0032),
    ([(.026, .000), (.044, -.012), (.070, -.017), (.097, -.008), (.120, .014)], .0040), ([(.036, -.018), (.056, -.031), (.080, -.034), (.106, -.023), (.129, -.002)], .0034), ([(.052, -.038), (.074, -.049), (.098, -.047), (.121, -.032)], .0026),
    ([(.026, -.038), (.044, -.050), (.062, -.066), (.075, -.084), (.081, -.100)], .0036), ([(-.030, -.157), (0, -.151), (.030, -.157)], .0030))]
SHIELD = [(0, .110), (.05, .118), (.102, .108), (.142, .076), (.154, .028), (.146, -.030), (.126, -.092), (.101, -.145), (.060, -.184), (-.01, -.194), (-.01, .110)]
def paint(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .72); n1, n2 = noise3(P, 5., 3) - .5, noise3(P, 38., 3) - .5
    c = mix(X_('#c98a72'), X_('#e6cdbb'), smooth(.2, .7, noise3(P, 9., 3)))                                                     # skin under the coat, warm
    face = smooth(.006, -.006, poly(x, y, SHIELD)) * (z > .02); d_ = (A - W_) @ unit(V(-.10, -.74, .66)); hnd = smooth(-.004, .012, d_ + .010 * n2) * (np.linalg.norm(A - W_, axis=1) < .42) * (A[:, 2] > .40) * (A[:, 1] > .30); ft = smooth(.115, .095, A[:, 1] + .03 * n2) * (A[:, 2] > .16) * (A[:, 0] > .12); ear = smooth(1.2, 1.0, np.linalg.norm(((A - h(.205, .030, -.030)) @ ER) / (V(.040, .060, .036) * H), axis=1)); bare = np.maximum.reduce([face, hnd, ft, ear])
    s = mix(X_('#c33c2a'), X_('#d9543a'), smooth(-.2, .25, n1 + .35 * N[:, 1])); s = s * (1 + .22 * n2)[:, None]
    F = face > .01; dk = lambda c0, r, k: k * smooth(1.25, .45, np.linalg.norm((Q - V(*c0)) / V(*r), axis=1)) * F
    s = mix(s, X_('#7d1f1c'), np.clip(dk((.063, .034, .218), (.058, .032, .06), .75) + dk((0, -.094, .325), (.012, .02, .03), .3), 0, 1)); s = mix(s, X_('#ee7a55'), np.clip(dk((.095, -.014, .17), (.040, .024, .05), .55) + dk((0, .004, .26), (.015, .052, .07), .50) + dk((.035, -.100, .31), (.036, .022, .04), .40) + dk((.05, .090, .21), (.07, .016, .05), .35), 0, 1)); s = mix(s, X_('#9c2a22'), smooth(.085, .150, x) * F * .45 + smooth(-.142, -.190, y) * F * .3)
    wr = np.min([g(q if i in (0, 6) else Q) for i, g in enumerate(WR)], 0); w = smooth(1.05, .30, wr) * F; wh = smooth(3.6, .7, wr) * F; kn = np.zeros(n)
    dy = q[:, 1] - lipy(q[:, 0]); lip = smooth(1., .35, np.abs(dy) / (.0066 * (1 - .75 * smooth(.055, .104, x)))) * (z > .12) * (x < .102) * F; nost = smooth(1.15, .8, np.linalg.norm((Q - V(.0110, -.070, .330)) / V(.0075, .0098, .02), axis=1)) * F
    s = mix(s, X_('#8a1c18'), wh * .55 * (1 - w)); s = mix(s, X_('#ff8a3c'), w * .9); em = em + X_('#ff6a20') * (w * .40)[:, None] + X_('#c8280c') * (wh * .10)[:, None]; hm = hm - .0045 * smooth(2.4, .3, wr) * F; s = mix(s, X_('#3d0d10'), np.clip(lip + nost, 0, 1) * .95); hm = hm - .002 * lip
    c = mix(c, s, bare); ro = lerp(ro, .52, bare); hm = hm + bare * .0012 * n2; em = em * bare[:, None]
    for e_ in K.dec: d = A - e_['o']; so = np.exp(-(np.linalg.norm(d, axis=1) / (e_['z'] * 1.15)) ** 4); c = mix(c, X_('#5c1517'), so * .45 * bare)
    return c, hm, ro, em
for bn, p, d, u, k in NAILS: Q = np.stack([unit(np.cross(d, u)), d, u], 1); ball(p, k, 'nail', bn, True, (.78, 1.15, .42), Q)
K.coat('#e6cdbb', '#e6cdbb', '#e6cdbb')
K.alive = .10; K.save(tris=27500)
