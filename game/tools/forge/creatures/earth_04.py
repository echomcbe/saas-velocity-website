"""EARTH 4. STELLURROW, the Star Below. The miners said there are no stars underground. There are: this is a piece of that sky, and it came up through the floor.
Its velvet is not fur but depth. You look into it as into a night sky, only this one is wine red, with a drift of amber dust and a few big gems for stars; thin
gold lines join them, and they hang a finger above it and move when it digs. The star on its face opens into a throat of grown ruby: ledge below ledge, darker and darker, one ember far down.
Power: the star on its face, twenty-two splinters of ruby round a well of light. When all of them light up it shines one red line through the dark (attack: Ruby
Feelers). Gems answer it: the best ones have left the earth and hang over its back.
Everything else is a miner: two hands like shovels with a drill on each, clay dried on the wrists, and at the end of the tail a lamp so that you can follow it out.
Outline: a round hill, two enormous hands, a burst of twenty-two rays, a lamp held high. Eye: a small dark garnet, half hidden in fur.
Ring: the star is a ring of twenty-two rays. Motif: the ray (feelers, claws, gem facets, the lamp).
60 wine and aubergine / 25 ruby and rose / 15 amber, the light in gems and tips."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hero, earthkit as ek
from eyes import alive
from plans import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
GLOW = '#ff4a5e'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def well_eye(x, y, shape, lash='#12040f', edge=.07, **_):
    """Almost blind: a small round garnet deep in the fur. Straight facets round a dark table, a ruby fire low in the stone, three round lights."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); u, v = x / 1.02, y / 1.02; r = np.hypot(u, v); a = np.degrees(np.arctan2(u, v)); k = np.abs(((a / 36.) % 1) - .5) * 2      # ten mirrored facets
    c = mix(X('#14040f'), X('#4a0a26'), smooth(.42, .70, r)); fc = np.where(r + .10 * k > .74, .55 + .45 * k, .95 - .55 * k); low = smooth(.55, -.85, v); c = mix(c, X('#b01c3c'), smooth(.46, .52, r) * fc * (.30 + .60 * low)); c = mix(c, X('#ff6a4a'), smooth(.52, .80, r) * smooth(.35, .95, low) * fc * .85); ln = np.exp(-((r + .10 * k - .74) / .022) ** 2) + np.exp(-((r - .50) / .020) ** 2); c = mix(c, X('#ff9a80'), np.clip(ln, 0, 1) * (.10 + .35 * low)); c = c * (1 - .7 * smooth(.88, 1.02, r))[..., None]; e = c * (.35 * low * smooth(.5, .8, r))[..., None]
    sh = smooth(-.40, .0, d) * smooth(-.05, .5, y); c = c * (1 - .5 * sh)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X(lash), c.shape), c, inn); e = e * inn[..., None]; return np.dstack([c, smooth(.012, -.012, d - edge)]), e
hero.eye_paint = lambda x, y, shape, **k: alive(*well_eye(x, y, shape, **k), x, y, iris=(0.0, 0.0, 0.98), pupil=(0.5, 0.5), calm=1, edge=0.07)
def harden(v, f, ang=24.):
    """Splits the mesh along sharp edges, so flat faces stay flat and edges stay crisp."""
    n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; F = len(f); e = np.concatenate([np.c_[f[:, i], f[:, (i + 1) % 3]] for i in range(3)]); c0 = np.concatenate([np.arange(F) * 3 + i for i in range(3)]); c1 = np.concatenate([np.arange(F) * 3 + (i + 1) % 3 for i in range(3)]); fl = e[:, 0] > e[:, 1]; a, b = np.where(fl, e[:, 1], e[:, 0]), np.where(fl, e[:, 0], e[:, 1]); ca, cb = np.where(fl, c1, c0), np.where(fl, c0, c1)
    k = a.astype(np.int64) * len(v) + b; o = np.argsort(k, kind='stable'); k = k[o]; m = np.nonzero(k[1:] == k[:-1])[0]; i, j = o[m], o[m + 1]; sm = (n[i % F] * n[j % F]).sum(1) > np.cos(np.radians(ang)); i, j = i[sm], j[sm]; r = np.r_[ca[i], cb[i]]; c = np.r_[ca[j], cb[j]]
    N, lb = connected_components(coo_matrix((np.ones(len(r)), (r, c)), (F * 3, F * 3)), False); w = np.zeros((N, 3)); w[lb] = v[f.reshape(-1)]; return w, lb.reshape(-1, 3)
STONE = []; rng = np.random.default_rng(4)
class Mole(Beast):
    def drop(s, A, q, d):
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .15), np.zeros((n, 3)); i = np.round(sv).astype(int); o = np.argsort(i, kind='stable'); cut = np.r_[0, np.nonzero(np.diff(i[o]))[0] + 1, n]
        for a, z in zip(cut[:-1], cut[1:]):
            if z > a: q = o[a:z]; c[q], h[q], r[q], e[q] = STONE[i[q[0]]](P[q], N[q])
        return c, h, r, e
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('ray'): b = np.sin(t * 120) * np.sin(np.arctan2(P[:, 0], P[:, 1]) * 90 + t * 40); c = c * (1 + .13 * b * smooth(.05, .2, t))[:, None]; h = h + .0012 * b * smooth(.05, .2, t)
        if p.get('drill'): w = smooth(.50, .95, x); c = mix(c, X('#7a1f2a'), w * .8)
        return c, h, r, e
    def _skin(s, P, N):
        """The sky below the ground. Bare rose skin only on nose, hands and feet, with dried clay where it dug."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); bare = np.clip(BARE(A, q) + s.keep(q), 0, 1); f = 1 - bare; g = hem(A, q); wn = WIN(A, q); sk, es = sky(P, N); w = noise3(P, 2.2, 3) - .5; hd = smooth(-.25, .10, q[:, 2]); v = np.clip(.30 + .50 * w + .22 * N[:, 1] + .20 * hd - .16 * smooth(.40, .15, A[:, 1]) * (1 - hd), 0, 1); vl = ramp(['#210a22', '#431031', '#7a1b42', '#b93650', '#e06a62'], v); fw_ = noise3(P, 7., 2) - .5; Pn = P + np.stack([.030 * fw_, .022 * fw_, 0 * fw_], 1); nap = .55 * (noise3(Pn * V(1, 1, .20), 95., 2) - .5) + .75 * (noise3(Pn * V(1, 1, .13), 210., 2) - .5); br = noise3(P * V(1, .8, .45), 4.2, 3) - .5; vl = mix(vl, X('#e8788a'), smooth(.02, .20, br) * .20 * smooth(-.4, .5, N[:, 1])); vl = mix(vl, X('#1c0820'), smooth(-.04, -.20, br) * .30); vl = vl * (1 + .55 * nap)[:, None]; h = h + .0040 * nap * f * (1 - wn); r = lerp(r, .96, f); face = smooth(-.30, -.10, q[:, 2]); lie = noise3(P * V(1, 1.3, 1) + 21, 5.2, 3) - .5; shm = smooth(.03, .16, lie) * smooth(-.1, .6, nap + .3) * f; vl = mix(vl, X('#ff86a8'), shm * (.16 + .20 * face)); vl = mix(vl, X('#3a0a34'), smooth(-.05, -.18, lie) * .34 * face); vl = mix(vl, X('#ffc0b4'), smooth(.24, .42, nap) * smooth(.0, .14, lie) * .45 * face); sh = np.clip(1 - np.abs(N @ unit(V(.2, .5, .85))), 0, 1) ** 3; vl = mix(vl, X('#d8485a'), sh * .35)
        fl = np.zeros(len(P))
        for a_ in range(0, len(P), 200000): fl[a_:a_ + 200000] = field(FULLB, P[a_:a_ + 200000])
        lk = smooth(.005, .012, fl) * f; wn = wn * (1 - lk); vl = mix(vl, c * (1 + .5 * nap)[:, None], lk); ho = mix(vl, sk, wn); c = mix(c, ho, f); e = e * bare[:, None] + es * (f * wn)[:, None]; hm = np.exp(-((g + .003) / .0062) ** 2) * f * (1 - lk); c = mix(c, X('#ffc070'), hm); e = np.maximum(e, X('#ffae58') * (hm * .55)[:, None]); d2 = np.exp(-((g + .024) / .0030) ** 2) * f * .8 * (1 - lk); c = mix(c, X('#d98a4a'), d2)
        clay = BARE(A, q) * smooth(.62, .30, noise3(A, 9., 3) + .25 * (A[:, 0] > .3) * smooth(.0, .06, (A - F_[2]) @ unit(F_[3] - F_[2]))) * (A[:, 2] < .75) * (q[:, 1] < -.35); l, i, d_ = cracks(A, .040, 9, .3, .10); c = mix(c, mix(X('#8d5038'), X('#d99a6a'), i) * (1 - .45 * l)[:, None], clay * .9); h = h + clay * (.0035 * smooth(0, .4, d_) - .001 * l)
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(.17, .21, q[:, 2]) * smooth(.50, .45, q[:, 2]); ln = np.exp(-(dy / .0075) ** 2) * on; c = mix(c, X('#23061a'), ln * .92); h = h - .0032 * ln
        w = np.linalg.norm(np.cross(P - SC, AX), axis=1); hole = smooth(.122, .100, w / s.H) * (q[:, 2] > .30); c = mix(c, X('#5a0a24'), hole); e = mix(e, X('#a01230') * .06, hole); return c, h, lerp(.92, .50, bare), e
def sky(P, N):
    """Wine red, never blue. Dark at the edges, a river of amber dust from tail to shoulder, light far down in it."""
    w = noise3(P, 1.9, 4) - .5; w2 = noise3(P + 4, 5., 4) - .5; g = noise3(P + 9, 16., 3) - .5; A = abx(P); band = np.abs(A[:, 1] - (.50 + .28 * A[:, 2] + .30 * w)); bd = np.exp(-(band / .115) ** 2) * smooth(-.85, -.35, A[:, 2]); v = np.clip(.34 + .95 * w + .40 * w2 + .20 * N[:, 1], 0, 1); c = ramp(['#1c0720', '#3b0b2e', '#74123a', '#b32346'], v); du = np.clip(bd * (.62 + 1.5 * w2 + .8 * g), 0, 1); c = mix(c, X('#c92a52'), smooth(.10, .50, du) * .9); c = mix(c, X('#ff7f78'), smooth(.38, .78, du) * .9); c = mix(c, X('#ffd09a'), smooth(.70, 1.0, du)); c = mix(c, X('#1c0720'), smooth(.12, .22, w2) * bd * .55); e = c * (.10 + .34 * smooth(.35, .95, du) + .12 * smooth(.5, .9, v))[:, None]
    g3 = np.floor(P / .055); hs = lambda k: ((g3 * V(73.1, 19.7, 83.3)).sum(1) * (1.37 + .61 * k) % 7.919) / 7.919; ct = (g3 + .5 + .32 * np.stack([np.abs(hs(k)) * 2 - 1 for k in (1, 2, 3)], 1)) * .055; st = smooth(1., .45, np.linalg.norm(P - ct, axis=1) / (.0022 + .0036 * np.abs(hs(5)) ** 3)) * (np.abs(hs(4)) > .52); c = mix(c, X('#ffd9b4'), st * .9); e = e + X('#ffc490') * (st * .7)[:, None]
    if len(GEMS):      # light round every gem, and a gold thread from one to the next
        G = np.array([q[0] for q in GEMS]); R = np.array([q[2] for q in GEMS]); Q = A if 1 else P; d, j = cKDTree(G).query(Q); k = np.exp(-(d / (R[j] * 1.55)) ** 2); c = mix(c, X('#ff7a5a'), k * .55); e = e + X('#ff5a48') * (k * .55)[:, None]
        t, dl = threads(Q); li = smooth(.0052, .0022, dl) * smooth(.0, .02, d - R[j] * 1.1); c = mix(c, X('#ffcf86'), li); e = e + X('#ffb45e') * (li * .75)[:, None]
    return c, e
def threads(Q):
    best = np.full(len(Q), 9.)
    for T_ in THREAD: d, _ = T_.query(Q); best = np.minimum(best, d)
    return None, best
GEMS, THREAD = [], []
HEMY = PchipInterpolator([-1.2, -.80, -.62, -.44, -.26, -.06, .10, .22, .34, .60], [.30, .30, .36, .455, .40, .285, .36, .52, .66, .74])
def hem(A, q):      # metres inside the edge of the window: one smooth line from behind the eyes along the flank, over the hip and round the root of the tail
    g1, g2, g3 = (A[:, 1] - HEMY(np.clip(A[:, 2], -1.2, .6))) * .8, (-.105 - q[:, 2] + .16 * np.clip(q[:, 1], -.3, .4)) * H, A[:, 2] + .735; sm = lambda a, b_, k=.07: np.minimum(a, b_) - np.clip(k - np.abs(a - b_), 0, None) ** 2 / (4 * k); return sm(sm(g1, g2), g3)
def WIN(A, q): return smooth(-.006, .006, hem(A, q))      # 1 where you look into the sky
K = Mole('earth_04'); b = K.b; B = b.bone; K.shade = (.52, .36, .48); K.alive = .5
# ================================================================ body: a round hill. All the strength is in front
H = K.H = .76; K.S, K.L, K.G, K.leg = .55, .5, .2, .4; K.hc = V(0, .610, .56); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .55, .34), V(0, .58, .44)]; K.nk = N; K.nb = N[0]; NT = 6
T = K.tail = [V(0, .36, -.66), V(0, .33, -.84), V(0, .32, -1.02), V(0, .33, -1.19), V(0, .34, -1.35), V(0, .35, -1.50), V(0, .36, -1.64)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .38, -.42]); B('spine', 'hips', [0, .43, -.10]); B('chest', 'spine', [0, .47, .16]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.04, -.18)); B('jaw', 'head', h(0, -.15, .02)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
F_ = [V(.25, .46, .26), V(.44, .370, .22), V(.560, .185, .37), V(.590, .100, .47)]; R_ = [V(.22, .32, -.42), V(.365, .255, -.30), V(.350, .100, -.44), V(.365, .045, -.39)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('hips', [0, .430, -.38], [.385, .375, .345], .12); b.ell('spine', [0, .535, -.14], [.445, .490, .41], .14); b.ell('chest', [0, .500, .17], [.405, .395, .320], .12); b.slab('neck', V(0, .54, .26), h(0, .01, -.05), .345, .290, V(0, 1, 0), .98, .12)
TR = [.100, .084, .070, .058, .048, .040, .034]
for i in range(NT): b.cap(f'tail{i}', T[i], T[i + 1], TR[i], TR[i + 1], .05)
b.cap('hips', V(0, .37, -.56), T[0], .16, .100, .08)
# ================================================================ head: a soft wedge that ends in the star
c_, e_ = K._c, K._e
e_('head', (0, .030, -.05), (.320, .275, .285), .08); e_('head', (.150, -.075, .090), (.140, .125, .165), .08); c_('head', (0, .000, .10), (0, -.030, .33), .205, .140, .10); c_('head', (0, -.030, .32), (0, -.032, .500), .132, .140, .05)
b.chain('jaw', [h(0, -.145, .02), h(0, -.165, .20)], [.120 * H, .078 * H], .06 * H); c_('jaw', (0, -.165, .20), (0, -.172, .370), .078, .046, .008); K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.0, .18, .30, .45], [-.110, -.122, -.138, -.140]); K.nz = .52; K.freeze()
ED = unit(V(.70, .22, .68)); p, n = K.hit(h(0, .080, .150), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .012)), V(.084, .022, .084) * H, .030 * H, align(ED)); b.ell('head', h(*(EO - ED * .048)), V(.080, .048, .080) * H, .012 * H, align(ED)); K.freeze()
EYES['well'] = [(np.sin(t), np.cos(t) * (.97 if np.cos(t) < 0 else .60)) for t in np.linspace(0, 6.283, 13)[:-1]]
K.look('well', at=tuple(EO - ED * .002), look=tuple(ED), size=.074, tilt=0, lid=.012, lash='#12040f'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#12040f', edge=.07)
# ================================================================ limbs: short strong arms, hands like shovels
b.ell('chest', [.245, .475, .22], [.180, .190, .200], .08); b.cap('faR', F_[0], F_[1], .145, .120, .07); b.cap('fbR', F_[1], F_[2], .120, .088, .05)
fw = unit(V(.42, 0, .90)); sd = unit(np.cross(V(0, 1, 0), fw)); sd = sd if sd[0] > 0 else -sd; HR = np.stack([sd, np.cross(fw, sd), fw], 1); HC = F_[3]; HS = 1.42
b.cap('fcR', F_[2], HC - fw * .02, .086, .080, .04); b.ell('fcR', HC + fw * .045, V(.140, .046, .120) * HS, .04, HR); FG = []
for a, L_, r in ((-1.02, .062, .030), (-.52, .088, .036), (.02, .100, .046), (.56, .088, .036), (1.08, .064, .030)): d = fw * np.cos(a) + sd * np.sin(a); r *= HS; L_ *= HS; p0 = HC + fw * .035 + d * .080 * HS; p1 = p0 + d * L_ + V(0, .008, 0); b.cap('fcR', p0, p1, r * 1.10, r * 1.0, .018); FG.append((p1, d, r))
b.ell('hips', [.235, .320, -.38], [.155, .175, .200], .08); b.cap('baR', R_[0], R_[1], .130, .098, .06); b.cap('bbR', R_[1], R_[2], .090, .058, .04); b.cap('bcR', R_[2], R_[3], .058, .052, .03); b.ell('bcR', R_[3] + V(.01, 0, .050), [.076, .036, .105], .03, rot(0, 14)); FT = []
for a in (-.55, .05, .62): d = V(np.sin(a + .22), 0, np.cos(a + .22)); q = R_[3] + V(.01, -.008, .060) + d * V(.058, 0, .080); b.cap('bcR', q, q + d * .038, .026, .021, .008); FT.append((q + d * .038, d))
K.freeze()
BARE = lambda A, q: np.clip(smooth(.012, -.012, (A - F_[2]) @ unit(F_[1] - F_[2]) - .030 + .03 * (noise3(A, 16., 2) - .5)) * (A[:, 0] > .36) * (A[:, 2] > .12) + smooth(.012, -.012, (A - R_[2]) @ unit(R_[1] - R_[2]) - .020 + .02 * (noise3(A, 20., 2) - .5)) * (A[:, 0] > .22) * (A[:, 2] < -.12) * (A[:, 1] < .18), 0, 1)
# ================================================================ the star: twenty-two rays round a well without a floor
SC = h(0, -.032, .575); AX = unit(V(0, -.02, 1)); UP = unit(V(0, 1, 0) - AX * AX[1]); b.cut('head', SC + AX * .02, V(.110, .110, .165) * H, .02 * H); K.freeze(); FULL = K.base
def splinter(P_, r, bone, big):
    """A long six-sided crystal, thickest a third of the way out, cut to a point at both ends."""
    P_ = np.array(P_); C = catmull(P_, 7); T_ = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T_, AX)); w = np.cross(u, T_); prof = np.array([.62, .86, 1., .96, .82, .56, .02]) * r; a = np.arange(6) / 6 * 6.283; v = np.concatenate([C[i] + (u[i] * np.cos(a)[:, None] + w[i] * np.sin(a)[:, None] * .80) * prof[i] for i in range(7)]); f = []
    for i in range(6):
        for j in range(6): m = (j + 1) % 6; f += [[i * 6 + j, i * 6 + m, (i + 1) * 6 + j], [i * 6 + m, (i + 1) * 6 + m, (i + 1) * 6 + j]]
    f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - C[f[:, 0] // 6])).sum() > 0 else f[:, ::-1]; v2, f2 = harden(v, f, 8.); kt = cKDTree(C)
    def fn(P, N):
        d, i = kt.query(P); t = np.clip((i + np.clip(((P - C[i]) * T_[i]).sum(1) / (np.linalg.norm(C[-1] - C[0]) / 6), -.5, .5)) / 6, 0, 1); fc = hash3(N); c = ramp(['#4a0720', '#a30f36', '#e52a4c', '#ff6a62', '#ffb79a'] if big else ['#3a0620', '#84103a', '#c8203f', '#f4524e', '#ff9a7c'], np.clip(t + .16 * (fc - .5), 0, 1)); hot = smooth(.26, .0, t); c = mix(c, X('#ffb46a'), hot * .85); return c * (.80 + .42 * fc)[:, None], 0 * t, np.full(len(P), .16), c * (.10 + .20 * t + .22 * fc * smooth(.1, .5, t) + .9 * hot)[:, None]
    STONE.append(fn); K.parts.append(((v2, f2, np.full(len(v2), len(STONE) - 1.)), 7, bone, False))
for i in range(22):
    a = np.radians((i + .5) * 360 / 22); rd = V(np.sin(a), 0, 0) + UP * np.cos(a); lg = i % 2 == 0; ey_ = max(np.exp(-((np.degrees(a) - q) / 24) ** 2) for q in (52, 308)); L_ = (.295 + .035 * np.sin(i * 2.4) if lg else .185 + .025 * np.sin(i * 1.7)) * H * (1 - .42 * ey_); q0 = .136 * H; z = .000 if lg else .026 * H; sw = smooth(.72, .97, abs(np.sin(a))) * (1 - ey_)
    splinter([SC + rd * q0 + AX * z, SC + rd * (q0 + L_ * .33) + AX * (z + lerp(.030, -.012, sw) * H), SC + rd * (q0 + L_ * lerp(.68, .60, sw)) + AX * (z + lerp(.085, -.085, sw) * H), SC + rd * (q0 + L_ * lerp(1., .84, sw)) + AX * (z + lerp(.165, -.215, sw) * H + .05 * H * ey_)], (.0310 if lg else .0250) * H, 'head', lg)
K.pal('lip', ['#ff8a5a', '#e8344e', '#8a1236', '#e8344e', '#ff8a5a'], glow=(.7, .7), rough=.4)
LOBE = lambda a: np.exp(-(((a * 22 / 6.2832) % 1 - .5) / .27) ** 2)      # one finger of flesh to every ray
def throat(n=176):
    """The well: a lip of moist skin that has grown over the edge, and behind it ledges of ruby stone, no two alike, each darker than the one before."""
    a = np.arange(n) / n * 6.2832; per = lambda q, f: noise3(np.c_[np.cos(a) * f + q * 3.7, np.sin(a) * f - q * 1.9, np.full(n, q * 5.3)], 1., 3) - .5; rows = []      # (place on the axis, radius, how deep, unevenness of radius and depth)
    for i, (r_, z_) in enumerate(((.126, -.040), (.141, -.020), (.146, .002), (.138, .019), (.124, .024), (.112, .014))): wt = (.80, 1., .92, .55, .12, 0.)[i]; ln = LOBE(a); od = np.floor(a * 22 / 6.2832) % 2; rows.append((np.zeros(3), r_ * (1 + .08 * per(1.3, 1.6) + .04 * per(2.1, 5.)) - .012 * (wt > .5) + wt * ln * (.062 + .016 * per(6.4, 7.)), z_ + .012 * per(3.2, 2.2) + wt * ln * (.026 * od - .002)))      # the lip runs out into twenty-two short fingers, and out of each one grows a ray
    L_ = ((.106, .000, .012), (.088, -.030, .016), (.075, -.047, .010), (.056, -.080, .017), (.043, -.097, .010), (.027, -.128, .012))      # radius, depth, width of the ledge: the steps are not equal
    for k, (r_, z_, st) in enumerate(L_):
        c = (V(1, 0, 0) * .010 * np.sin(k * 1.9 + .4) + UP * .010 * np.sin(k * 2.7 + 1.)) * min(1, k / 2); wr = 1 + (.13 + .035 * k) * per(4. + k, 1.5) + .16 * per(9. + k, 5.5); wz = .022 * per(14. + k, 2.) + .012 * per(20. + k, 6.)
        rows += [(c, r_ * wr, z_ + wz), (c, (r_ - .004) * wr, z_ - st + wz), (c * 1.1, (r_ - .001) * wr * 1.02, (z_ - st + wz) * .55 + .45 * (L_[k + 1][1] if k < 5 else -.150))]
    rows.append((c, .012 * np.ones(n), -.152 * np.ones(n))); m = len(rows); v = np.concatenate([SC + (cc + np.outer(np.sin(a), V(1, 0, 0)) * r_[:, None] + np.outer(np.cos(a), UP) * r_[:, None] + np.outer(z_, AX)) * H for cc, r_, z_ in rows]); f = np.array([x for i in range(m - 1) for j in range(n) for q in [(j + 1) % n] for x in ([i * n + j, i * n + q, (i + 1) * n + j], [i * n + q, (i + 1) * n + q, (i + 1) * n + j])])
    t0 = v[f[4 * 2 * n]]; f = f if np.dot(np.cross(t0[1] - t0[0], t0[2] - t0[0]), AX) > 0 else f[:, ::-1]; soft_ = f[:5 * 2 * n]; hard_ = f[5 * 2 * n:]
    def skin(P, N):      # the lip: wet rose skin with fine folds that run into the well, paler where it is stretched
        d = P - SC; x, y, w = d @ V(1, 0, 0), d @ UP, (d @ AX) / H; an = np.arctan2(x, y); r_ = np.hypot(x, y) / H; g = noise3(P, 34., 3) - .5; fo = np.sin(an * 46 + 5 * noise3(P, 14., 2)) * smooth(.150, .118, r_); c = ramp(['#7a1636', '#c23a58', '#f07a7c', '#ffb0a0'], np.clip(.50 + 11 * w + .9 * g, 0, 1)); lo_ = LOBE(an % 6.2832); c = mix(c, X('#6a1034'), smooth(.128, .150, r_) * (1 - lo_) * .75); c = mix(c, X('#ffc2a4'), smooth(.165, .200, r_) * lo_ * .6); c = mix(c, X('#5a0a2a'), smooth(.124, .108, r_) * .75); c = c * (1 + .10 * fo)[:, None]
        return c, .0016 * fo + .0012 * g, .30 - .10 * smooth(.0, .02, w) + .25 * np.abs(g), X('#ff5a58') * (.12 * smooth(.128, .108, r_))[:, None]
    def stone(P, N):      # ruby grown in layers: thin uneven bands, sugar crystals on the edges, darkness that deepens
        d = P - SC; w = -(d @ AX) / H; fc = hash3(N); g = noise3(P, 60., 2) - .5; w2 = noise3(P, 13., 3) - .5; t = np.clip(w / .150, 0, 1); c = ramp(['#ff8a6e', '#e0385a', '#a01440', '#5c0a2e', '#2a0619', '#17030f'], np.clip(t * 1.06 + .10 * w2, 0, 1)); bd = np.abs(((w / .0105 + 2.6 * w2 + .5 * g) % 1) - .5) * 2; c = mix(c, c * 1.55 + .03, smooth(.72, .95, bd) * .55); c = c * (.72 + .52 * fc)[:, None]
        sp = smooth(.27, .36, g) * (1 - .6 * t); c = mix(c, X('#ffd0b8'), sp * .6); em = smooth(.80, 1.0, t); c = mix(c, X('#ff9a62'), em); return c, .0014 * g, np.clip(.22 + .3 * np.abs(g), .1, .6), c * ((.42 * (1 - t) ** 2.2 + .05) * (.6 + .8 * fc) + .30 * sp + 1.1 * em)[:, None]
    for fs_, fn, an in ((soft_, skin, 180.), (hard_, stone, 16.)): u, iv = np.unique(fs_, return_inverse=True); vv, ff = harden(v[u], iv.reshape(-1, 3), an); STONE.append(fn); K.parts.append(((vv, ff, np.full(len(vv), len(STONE) - 1.)), 7, 'head', False))
throat()
K.pal('deep', ['#ffb070', '#fff6e0'], glow=(1.2, 1.5), rough=.5); K.ball(SC - AX * .150 * H, .014 * H, 'deep', 'head', mirror=False)
# ================================================================ the stars: big gems that hang a finger above the velvet
def gem(p, n, r, cols, bone, k=7, mirror=True, up=(0, 1, 0), tall=.62, seed=0):
    """A cut stone: table, crown, girdle, pavilion."""
    n = unit(V(*n)); u = unit(np.cross(V(*up), n)) if abs(np.dot(V(*up), n)) < .95 else V(1, 0, 0); w = np.cross(n, u); a = np.arange(k) / k * 6.283 + seed; a2 = a + np.pi / k; ring = lambda rr, z, q: np.array([p + (u * np.cos(t) + w * np.sin(t)) * rr * r + n * z * r for t in q]); vv = np.vstack([ring(.52, tall, a), ring(.86, tall * .62, a2), ring(1., tall * .12, a), ring(.86, -tall * .20, a2), (p - n * tall * .75 * r)[None], (p + n * tall * r)[None]]); f = []
    for j in range(k): j1 = (j + 1) % k; f += [[5 * k - k - 0 + 1 + j * 0, 0, 0]][:0] + [[4 * k + 1, j, j1], [j, k + j, j1], [j1, k + j, k + j1], [k + j, 2 * k + j1, k + j1], [k + j, 2 * k + j, 2 * k + j1], [2 * k + j, 3 * k + j, 2 * k + j1], [2 * k + j1, 3 * k + j, 3 * k + j1], [3 * k + j, 4 * k, 3 * k + j1]]
    f = np.array(f); nn = np.cross(vv[f[:, 1]] - vv[f[:, 0]], vv[f[:, 2]] - vv[f[:, 0]]); fl = (nn * (vv[f].mean(1) - p - n * tall * .1 * r)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; v2, f2 = harden(vv, f, 8.)
    def fn(P, N):
        Q = abx(P) if mirror else P; M = N * np.c_[np.where(P[:, :1] < 0, -1, 1), np.ones((len(P), 2))] if mirror else N; d = Q - p; x, y, z = d @ u / r, d @ w / r, d @ n / r; fc = hash3(M); c = ramp(cols, np.clip(.30 + .42 * fc + .30 * smooth(-.4, .7, z) - .15 * np.hypot(x, y), 0, 1)); co = np.exp(-((x + .1) ** 2 + (y - .1) ** 2) / .10) * smooth(.2, .5, z); c = mix(c, X(cols[-1]), co * .6); return c, 0 * x, np.full(len(P), .08), c * (.30 + .55 * fc * smooth(-.2, .5, z) + .5 * co)[:, None]
    STONE.append(fn); K.parts.append(((v2, f2, np.full(len(v2), len(STONE) - 1.)), 7, bone, mirror))
def hash3(M): i = np.round(M * 6).astype(int); return ((i[:, 0] * 7349 + i[:, 1] * 1931 + i[:, 2] * 8317) % 97) / 97.
RUBY, AMB, PEA = ['#5a0720', '#b5123a', '#ff3f58', '#ffb0a0'], ['#8a2a0e', '#e2701c', '#ffb23e', '#fff0b8'], ['#a83a44', '#ea7a6a', '#ffb89a', '#fff2e2']
K.pal('gold', ['#c8842e', '#ffcf7a', '#c8842e'], glow=(.55, .55), rough=.35); B('veil0', 'spine', V(0, .95, -.10))
SKYG = [(-.02, .98, .14, .075, RUBY, .085), (.17, .92, -.06, .050, AMB, .110), (-.21, .90, -.04, .062, PEA, .090), (.05, 1.0, -.30, .100, AMB, .120), (-.17, .82, -.42, .055, RUBY, .110), (.25, .78, -.36, .066, RUBY, .090), (.02, .74, -.66, .044, PEA, .130), (.36, .70, .14, .042, PEA, .100), (-.37, .68, .16, .050, AMB, .090)]; SP = []
for i, (x, y, z, r, cols, up_) in enumerate(SKYG): o = V(0, .46, z * .7); d = unit(V(x, y, z) - o); p, n = K.hit(o, d, 1.2); p = p + n * (up_ + r * .5); SP.append((p, r)); gem(p, unit(n * .75 + V(.35, .25, .55) * V(np.sign(x) if x else 1, 1, 1)), r, cols, 'veil0', mirror=False, seed=i * .7)
for a_, c_ in ((8, 2), (2, 0), (0, 1), (1, 7), (0, 3), (3, 4), (3, 5), (4, 6), (2, 4)):
    (p, r), (q, r2) = SP[a_], SP[c_]; d = unit(q - p); K.hard2([p + d * r * .3, p + d * r * 1.05, (p + q) / 2, q - d * r2 * 1.05, q - d * r2 * .3], [.0085, .0068, .0042, .0068, .0085], 'gold', 'veil0', mirror=False, n=5, seg=5)
p, n = K.hit(h(0, .04, .02), V(0, 1, .35), .6); HL = p + n * .040; gem(HL, unit(n + V(0, 0, .8)), .058, AMB, 'head', mirror=False, up=(0, 1, 0)); FULLB = K.base
# ================================================================ the lamp at the end of the tail: an amber star in a claw of clay
LP = T[-1] + V(0, .0, -.105); gem(LP, V(0, 0, -1), .108, AMB, f'tail{NT - 1}', k=6, mirror=False, tall=1.0); gem(LP, V(0, 0, 1), .108, AMB, f'tail{NT - 1}', k=6, mirror=False, tall=.55)
K.pal('claw', ['#6b1230', '#c8323e', '#ff8a4a', '#ffd590'], glow=(.03, .28), rough=.32); K.pal('drill', ['#7a1a30', '#d8442e', '#ffa03e', '#ffe9b0'], glow=(.05, .40), rough=.28); K.pals['drill']['drill'] = 1
for i in range(4): a = i / 4 * 6.283 + .785; d = V(np.sin(a), np.cos(a), 0); q = T[-1]; K.hard2([q + d * .018 + V(0, 0, .03), q + d * .082 - V(0, 0, .030), q + d * .124 - V(0, 0, .105), q + d * .092 - V(0, 0, .195)], [.024, .023, .016, .001], 'claw', f'tail{NT - 1}', mirror=False, flat=.7, n=14, seg=8)
# ================================================================ claws: four digging nails and one drill to each hand
def drill(p, d, L_, r, bone, bend=(0, -1, 0), turns=4.4, n=64, seg=24):
    """A claw grown like an auger shell: a cone with one deep spiral groove, gently curved."""
    n = 44 if QK or DR else n; t = np.linspace(0, 1, n); C = np.asarray(p) + d * (t * L_)[:, None] + V(*bend) * (.12 * L_ * t ** 2)[:, None]; T_ = unit3(np.gradient(C, axis=0)); u = unit(np.cross(T_[0], V(0, 1, 0))); w = np.cross(u, T_); a = np.arange(seg) / seg * 6.283; ph = (turns * (1 - (1 - t) ** 1.5))[:, None] + a[None] / 6.283; g = np.abs((ph % 1) - .5) * 2; gr = smooth(.62, 1., g); k = smooth(.02, .16, t)[:, None] * smooth(1., .93, t)[:, None]; Rr = (r * (1 - t) ** .78 + .0012)[:, None] * (1 + k * (.12 * (1 - g) - .26 * gr)); v = C[:, None] + (u[None, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]) * Rr[..., None]; v = v.reshape(-1, 3)
    f = np.array([x for i in range(n - 1) for j in range(seg) for m in [(j + 1) % seg] for x in ([i * seg + j, i * seg + m, (i + 1) * seg + j], [i * seg + m, (i + 1) * seg + m, (i + 1) * seg + j])]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - C[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(t, seg) + 2 * K.T('drill'), (gr * k).reshape(-1)]), 8, bone, True))
for i, (p, d, r) in enumerate(FG):
    if i == 2: drill(p - d * .040 + V(0, .004, 0), unit(d + V(0, -.03, 0)), .400, .062, 'fcR')
    else: L_ = (.150, .205, 0, .205, .150)[i] * 1.18; K.hard2([p - d * .030, p + d * L_ * .28 + V(0, .014, 0), p + d * L_ * .70 + V(0, .006, 0), p + d * L_ - V(0, .020, 0)], [r * .86, r * .96, r * .64, r * .06], 'claw', 'fcR', flat=.62, n=16, seg=12, up=(0, 1, 0))
for q, d in FT: K.hard2([q - d * .010, q + d * .020 + V(0, .004, 0), q + d * .052 - V(0, .014, 0)], [.0190, .0185, .001], 'claw', 'bcR', n=9, seg=8)
# ================================================================ velvet: thousands of short blades that lie close, longer where the coat ends over the sky, over the wrists and on the throat
from fairykit import pelt
for i, c_ in enumerate((['#1c0820', '#43122f', '#6a1b3c'], ['#2c0c28', '#6a1a3a', '#93294a'], ['#3e0f2c', '#8c2646', '#c04a5c'], ['#521632', '#b03c50', '#ee8a80'])): K.pal(f'v{i}', c_, glow=(.0, .10), rough=.95)
_far = lambda P: np.linalg.norm(abx(P) - SC, axis=1) / H; U3 = lambda v: v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9); eo = h(*EO); SW, SH = F_[1], F_[2]; HW, HH = R_[1], R_[2]
_edge = lambda P: hem(abx(P), hq(P))      # 0 on the edge of the window, negative outside in metres
_cuf = lambda P: np.minimum((abx(P) - SH) @ unit(SW - SH), np.where(P[:, 2] < -.12, (abx(P) - HH) @ unit(HW - HH), 9.)) * (P[:, 1] < .60)
def _velvet(P, N):
    A, q = abx(P), hq(P); d = A - eo; ok = (_edge(P) < -.004) & (BARE(A, q) < .30) & (_far(P) > .175) & (P[:, 1] > .06) & (np.linalg.norm(d * V(1, 1.1, 1), axis=1) > .066 * H)
    for e in K.dec: dd = A - e['o']; ok &= ~((poly(dd @ e['u'] / e['z'], dd @ e['v'] / e['z'], e['shape']) < .10) & (np.abs(dd @ e['d']) < .09))
    return ok & ~((np.abs(P[:, 0]) > .30) & (P[:, 1] < .30) & (P[:, 2] > .30) & (_cuf(P) < .0))
def _lie(P, N):      # away from the star, over the head to the back, down the flanks, along the arms
    A = abx(P); f = U3(A - SC); t = smooth(.25, .75, _far(P))[:, None]; body = np.c_[np.full(len(P), .10), np.full(len(P), -.55) * smooth(.80, .45, A[:, 1]), np.full(len(P), -1.)]; d = f * (1 - t) + U3(body) * t; arm = ((A[:, 0] > .28) & (A[:, 2] > .10))[:, None]; d = np.where(arm, unit(SH - SW), d); leg = ((A[:, 1] < .30) & (A[:, 2] < -.12))[:, None]; return np.where(leg, unit(HH - HW) + V(0, -.2, 0), d)
def _len(P, N): e = _edge(P); th = smooth(-.05, -.22, hq(P)[:, 1]) * smooth(.10, .35, _far(P)) * smooth(.62, .35, P[:, 2] * 0 + np.abs(P[:, 0]) / .5); return lerp(.018, .044, smooth(.16, .52, _far(P))) + .040 * smooth(-.060, -.012, e) + .026 * th + .030 * smooth(.10, .02, np.abs(_cuf(P)))
def _gap(P, N): return lerp(.0088, .0180, smooth(.16, .60, _far(P))) - .0035 * smooth(-.060, -.012, _edge(P))
def _tone(P, N): v = .40 + 1.5 * (noise3(P, 5.5, 3) - .5) + .9 * (noise3(P, 60., 1) - .5) + .34 * N[:, 1] + .24 * smooth(.50, .20, _far(P)); return np.array(['v0', 'v1', 'v2', 'v3'])[np.clip(np.searchsorted([.26, .56, .90], v), 0, 3)]
def _bone(P, N): A = abx(P); q = hq(P); z = P[:, 2]; return np.select([(A[:, 0] > .28) & (z > .10) & (_cuf(P) < .13), (A[:, 0] > .28) & (z > .10), (A[:, 1] < .34) & (z < -.12) & (A[:, 0] > .14), q[:, 2] > -.10, q[:, 2] > -.28, z > .04, z > -.26], ['fbR', 'faR', 'baR', 'head', 'neck', 'chest', 'spine'], 'hips')
pelt(K, (0, .0, -1.0), (.85, 1.25, 1.25), _velvet, _lie, _len, _gap, _bone, _tone, lift=lambda P, N: .05 + .16 * smooth(-.050, -.012, _edge(P)), width=.135, sag=.05, m=3, sway=.13, n0=260000)
# the brow: one fringe of longer hair, it looks out from under it
for r_, (rr, L_, m) in enumerate(((.086, .046, 9), (.108, .056, 11))):
    ex = unit(np.cross(V(0, 1, 0), ED)); ey = np.cross(ED, ex); rf = np.random.default_rng(6 + r_)
    for a in np.linspace(-1.05, 1.10, m): o_ = eo + (ex * np.sin(a) + ey * np.cos(a)) * rr * H; p, n = K.hit(h(0, .02, .02), o_ - h(0, .02, .02), .6); d = unit(unit(eo - o_) * .45 + ex * np.sin(a) * .9 + V(0, .10, -.35)); d = unit(d - n * np.dot(d, n)); l = L_ * rf.uniform(.8, 1.25); K.hard2([p - n * .004, p + d * l * .5 + n * .012, p + d * l + n * .008], [.0052, .0042, .0004], ('v1', 'v2', 'v3')[rf.integers(3)], 'head', n=6, seg=4, flat=.45, up=tuple(n))
# ================================================================ colour that is skin, and the pose: it has just come up and feels the air towards you
K.keep = lambda q: np.clip(smooth(1.05, .80, np.linalg.norm((q - V(*EO)) / V(.112, .104, .112), axis=1)) * .95 + smooth(.42, .49, q[:, 2]) + smooth(1.2, .8, np.linalg.norm((q - V(0, -.17, .24)) / V(.12, .07, .20), axis=1)) * .6, 0, 1)
K.coat('#7a1a3a', '#8f2442', '#c65a5a', 'plain', .040, 1., tone=.10, rough=.6, marks=[K.m_head('#3a0826', tuple(EO), (.150, .130, .150), .95), K.m_head('#e8566a', (0, -.03, .50), (.21, .20, .17), .9), K.m_head('#c23a58', (.10, .03, .36), (.13, .16, .15), .55), (lambda A, N, q, P: (BARE(A, q), '#a8264a', 0.)), (lambda A, N, q, P: (BARE(A, q) * smooth(-.04, .17, (A - F_[3]) @ fw) * (A[:, 0] > .4), '#ff7a66', 0.)), (lambda A, N, q, P: (BARE(A, q) * smooth(.12, .22, (A - F_[3]) @ fw) * (A[:, 0] > .4), '#ffb38c', 0.))])
K.pose = dict(spine=[-.05, .04, 0], chest=[-.14, .05, 0], neck=[.02, -.02, 0], head=[.12, -.04, -.08], tail0=[.30, -.10, 0], tail1=[.34, -.16, 0], tail2=[.30, -.18, 0], tail3=[.20, -.16, 0], tail4=[.05, -.12, 0], tail5=[-.15, -.06, 0], faL=[-.42, -.42, -.10], fbL=[-.50, -.05, 0], fcL=[.62, -.10, .10], faR=[.05, .12, 0], fcR=[-.05, .05, 0])
print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
def velvet(A, N, q, P):
    m = WIN(A, q); i = np.nonzero(m > .01)[0]; on = np.zeros(len(P))
    for a in range(0, len(i), 200000): j = i[a:a + 200000]; on[j] = smooth(.016, .006, np.abs(field(FULLB, P[j])))
    return m * on, 0
wonder(K, sky='night', window=[velvet], colors=['#2b0620', '#a5203f', '#ffb98a'], zoom=.62, trace='stars', power=tuple(SC + AX * .16), reach=.34)
K.save(res=.0062, tris=40000)
