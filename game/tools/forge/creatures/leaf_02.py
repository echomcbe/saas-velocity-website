"""LEAF 2. TARROWMOSS, the hill that woke up.

One idea: a giant ground sloth lay down for a nap after lunch and slept so long that it became a hill. Now it has half sat up, sleepy, wise and kind.

Why each part is there (real animal -> what it became)
  the hill     giant sloths were as big as elephants, with a huge arched back on heavy haunches. From far away its outline IS a hill with one tree.
  the meadow   real sloths move so little that green algae and moths live in their fur. This one has slept for two hundred years: moss, grass, ferns, orchids.
  the tree     one small oak that took root on the highest point, bent by the wind; its roots hold the back like a hand.
  the shag     long coarse sloth hair in big soft locks. It falls the way rain runs off a hill: brown below, turning to moss near the meadow.
  the claws    the famous hooks of a ground sloth, which pulled down whole branches. They have the grain and the curve of old roots.
  the tail     thick and short: ground sloths sat on it like on a stool.
  the face     small in all that fur: cream mask, dark stripes through the eyes, half closed lids, a quiet smile.
  the ring     a wreath of moss, ferns and orchids that somebody put on its head at a picnic and forgot. It has slipped down on the brow and kept growing.
Motif: the round hill curve, big (back), medium (tree crowns, haunch, brow), small (moss cushions, orchids).
Colour: 60 moss and brown, 30 cream and bark, 10 orchid pink; only the hearts of the orchids glow."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero
K = Beast('leaf_02'); GLOW = '#a9d678'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(22)
# ------------------------------------------------------------------ colours
K.pal('shagb', ['#2a1a0f', '#4a311d', '#6e4d2e', '#96703f', '#c9a469'], rough=.8); K.pal('shagm', ['#2e1f10', '#553c20', '#7c5e33', '#a08244', '#d0b272'], rough=.8); K.pal('shagg', ['#2f2a12', '#4c5120', '#68782e', '#8aa040', '#bccb6c'], rough=.8); K.pal('fine', ['#5a3e24', '#8a6840', '#b8965c', '#e2cb96'], rough=.8); K.pal('shagc', ['#6b4a2f', '#a88660', '#dcc39a', '#f6e8ca'], rough=.8)
K.pal('grass', ['#2c5a1e', '#4f8a2c', '#8fbf44', '#d6e47c'], rough=.7); K.pal('fern', ['#1f5226', '#3b8a34', '#8cc84a'], rough=.7); K.pal('vine', ['#46562a', '#5f7a34', '#8fae48'], rough=.7); K.pal('crown', ['#3b7a28', '#67a834', '#b0d44e'], rib='#d6ea8c', rough=.65); K.pal('crownl', ['#5a9a30', '#9ccb40', '#e4f08a'], rib='#f4f8b8', rough=.65); K.pal('inner', ['#234a1a', '#336322', '#4c862c'], rough=.8)
K.pal('petal', ['#fff0f4', '#f6b2cc', '#e87aa8', '#d95c94'], rim='#ffd6e4', rimw=.08, rough=.55); K.pal('lip', ['#ffd24a', '#c2286c', '#e64d8c'], rough=.5); K.pal('heart', ['#ff9d1f', '#ffd24a', '#fff0a0'], glow=(.35, .8)); K.pal('white', ['#fff7dc', '#ffffff'], rough=.6)
K.pal('trunk', ['#3b2a1c', '#5b432b', '#7d6040', '#a08458'], rough=.85); K.pal('claw', ['#2f2115', '#5a3f27', '#94734a', '#d9c08c', '#f4e6bf'], rings=0, rough=.5)
KIND = dict(fine='hair', shagb='hair', shagm='hair', shagg='hair', shagc='hair', trunk='bark', claw='claw', crown='leaf', crownl='leaf')
K.SHAPES = dict(K.SHAPES, orchid=([0, .18, .5, .8, 1], [.16, .60, 1., .78, .06]), broad=([0, .2, .55, .82, 1], [.14, .74, 1., .80, .22]))
# ------------------------------------------------------------------ body: a hill on heavy haunches, propped on two long arms
K.S, K.L, K.H = 1.3, .6, .90; H = K.H; K.hc = V(0, 1.40, .90); NK = V(0, 1.34, .48); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .52, -.52]); B('spine', 'hips', [0, .86, -.34]); B('chest', 'spine', [0, 1.18, .12]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.06, -.16)); B('jaw', 'head', K.hc + V(0, -.10, .02) * H)
TL = [V(0, .32, -.94), V(0, .19, -1.14), V(0, .11, -1.32), V(0, .10, -1.48)]; K.tail = TL; p_ = 'hips'
for i in range(3): p_ = B(f'tail{i}', p_, TL[i])
b.ell('hips', [0, .47, -.52], [.50, .43, .50], .18); b.ell('hips', [.32, .42, -.40], [.29, .39, .42], .12); b.ell('spine', [0, 1.06, -.26], [.60, .86, .66], .20, rot(16)); b.ell('chest', [0, 1.10, .22], [.45, .54, .40], .18); b.ell('chest', [.33, 1.24, .28], [.21, .30, .26], .12, rot(-10, 0, 14))
b.cap('neck', [0, 1.32, .36], K.hc + V(0, -.02, -.14), .30, .20, .12); b.chain(['tail0', 'tail1', 'tail2'], [V(0, .40, -.80)] + TL[1:], (.26, .17, .12, .07), .12)
DC, DR = V(0, 1.06, -.24), V(.62, .86, .74)
S_, E_, W_ = V(.43, 1.30, .32), V(.78, .84, .42), V(.60, .27, .84); K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('fc', 'fb', W_)
b.cap('faR', S_, E_, .185, .125, .08); b.ell('faR', lerp(S_, E_, .40) + V(.02, 0, .01), [.165, .25, .175], .06, align(E_ - S_)); b.cap('fbR', E_, W_, .125, .080, .06); b.ell('fbR', lerp(E_, W_, .30) + V(.01, 0, 0), [.145, .20, .145], .05, align(W_ - E_)); b.ell('fbR', E_ + V(.02, .0, -.03), [.10, .10, .10], .05)
A_, N_, F_ = V(.34, .44, -.44), V(.66, .44, .00), V(.70, .15, -.02); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_)
b.cap('baR', A_, N_, .24, .165, .10); b.ell('baR', lerp(A_, N_, .5) + V(.02, 0, 0), [.20, .27, .21], .07, align(N_ - A_)); b.cap('bbR', N_, F_, .150, .100, .06)
# hands and feet: broad pads and three great hooks each; the hand stands on the outer pad and the claws roll over onto the ground
CL = []
def hook(p, d, up, L_, r, bone):
    """A sloth claw: rises out of the toe, arcs forward and comes down to the ground in a point."""
    d = unit(V(*d)); p = np.asarray(p, float); u = V(*up); P = [p - d * r * 1.4 - u * r * .4, p + d * L_ * .22 + u * L_ * .15, p + d * L_ * .55 + u * L_ * .16, p + d * L_ * .84 - u * L_ * .06, p + d * L_ * .97 - u * L_ * .40]; P[-1][1] = max(P[-1][1], .004); K.hard2(P, np.array([1., 1.02, .84, .52, .03]) * r, 'claw', bone, n=15, seg=8, flat=1., up=(1, 0, 0)); CL.append((p, d))
hd = unit(V(-.10, 0, 1.)); hs = V(hd[2], 0, -hd[0]); at = lambda o, x, y, z: V(o[0], 0, o[2]) + hs * x + hd * z + V(0, y, 0)
b.ell('fcR', at(W_, .0, .125, .055), [.135, .098, .135], .06); b.cap('fcR', W_, at(W_, 0, .14, .06), .085, .10, .05)
for x, l, r in ((-.088, .38, .040), (.004, .43, .046), (.094, .36, .040)): a, c = at(W_, x, .125, .11), at(W_, x * 1.10, .115, .195); b.cap('fcR', a, c, .060, .053, .02); hook(c + hd * .02, hd + hs * x * .8, (0, 1, 0), l, r, 'fcR')
fd = unit(V(.56, 0, 1.)); hs = V(fd[2], 0, -fd[0]); hd = fd
b.cap('bcR', F_, at(F_, 0, .095, .10), .105, .095, .05); b.ell('bcR', at(F_, .0, .075, .10), [.125, .075, .20], .05, rot(0, 29)); b.ell('bcR', at(F_, 0, .07, -.08), [.10, .07, .10], .05)
for x, l, r in ((-.080, .20, .029), (.0, .235, .033), (.080, .20, .029)): a, c = at(F_, x, .080, .22), at(F_, x * 1.1, .070, .285); b.cap('bcR', a, c, .050, .043, .02); hook(c + hd * .015, hd + hs * x * .9, (0, 1, 0), l, r, 'bcR')
# ------------------------------------------------------------------ head: small, round and flat in front, a soft broad nose, heavy brows
h, c, e = K.h, K._c, K._e; K.nz = .27; K.nos = []
e('head', (0, .050, -.040), (.205, .200, .220), .06); e('head', (0, -.015, .100), (.170, .150, .125), .06); e('head', (.108, -.070, .095), (.080, .085, .095), .05); c('head', (.020, .088, .205), (.140, .040, .150), .034, .034, .045); e('head', (0, .020, .205), (.036, .070, .045), .04)
e('head', (0, -.066, .205), (.100, .064, .085), .045); e('head', (0, -.036, .278), (.046, .032, .030), .018); e('head', (.030, -.044, .274), (.028, .026, .028), .012); b.cut('head', h(.026, -.046, .306), V(.011, .009, .014) * H, .008 * H, rot(0, 0, -24))
e('jaw', (0, -.138, .165), (.092, .044, .098), .045); K.mouth(-.114, .13, .36, .0015, .13, 0., -.030); b.p[-5:] = []  # the lips stay closed: only the drawn line, corners lifted
b.cut('head', h(.092, .012, .262), V(.056, .036, .040) * H, .030 * H, rot(0, 28)); b.ell('head', h(.088, .010, .185), V(.050, .042, .046) * H, .012 * H)
EY_ = [(-1.00, -.08), (-.64, .14), (-.08, .21), (.50, .12), (1.04, -.16), (.80, -.36), (.32, -.49), (-.26, -.49), (-.76, -.32)]
K.decal((.090, .014, .230), (.42, -.02, .90), .064, EY_, -13, .019, dict(top='#2b1709', low='#8a5522', pupil='#140904', lash='#24140a', slit=.52, tall=.52, iris=(.0, -.12, .60), edge=.07, glow=.05))
def soft_eye(x, y, shape, base=hero.eye_paint, **k):  # sleepy amber eye under a heavy lid: a soft pupil, the shade of the lid, one small light
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir)
    I = mix(hexc(k['low']), hexc(k['top']), smooth(-.36, .14, y)); I = I * (1 + .18 * np.sin(np.arctan2(y - iy, x - ix) * 30) * smooth(.45, .8, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, hexc('#2a1a0a'), smooth(.90, 1.10, r) * .9); I = mix(I, hexc(k['pupil']), smooth(1.14, .82, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir)))); I = I * (1 - .50 * smooth(-.10, .12, y))[..., None]; rgb = mix(c[..., :3], I, ins)
    g = smooth(1.45, .35, np.hypot((x + .15) / .11, (y + .015) / .085)) * .8 * ins; rgb = mix(rgb, V(1, .95, .86), g); return np.dstack([rgb, c[..., 3:]]), mix(e * .5, V(.55, .52, .47), g)
hero.eye_paint = soft_eye; eyes0 = K._eyes; K._eyes = lambda *a, **k: dict(eyes0(*a, **k), rough=.55)
# moss cushions: the ground of the meadow is not flat
def dome(a, z): p, n = K.hit(V(0, DC[1] - .10, z), V(np.sin(a), np.cos(a), 0), 1.); return p, n
K.freeze()
for i in range(16):
    z = lerp(-.78, .34, (i + .5) / 16) + rr.uniform(-.03, .03); a = (.12, .62, .34, .86)[i % 4] + rr.uniform(-.06, .06); p, n = dome(a, z); b.ell('spine' if z < .1 else 'chest', p - n * .030, V(.135, .062, .125) * rr.uniform(.75, 1.15), .05, align(n))
K.freeze()
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.asarray(t) * .98 + 2 * K.T(pal), x]), 8, bone, mir))
def tube(pts, rad, pal, bone, n=36, seg=10, mirror=False, gnarl=0., tw=3., up=(0, 0, 1)):
    C = catmull(pts, n); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(*up)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); Q = np.cross(A, T); a = np.linspace(0, 2 * pi, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1; F = []
    for i in range(n - 1):
        for j in range(seg): F += [[i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1]]
    F = np.array(F); q = v[F[seg]]; F = F if np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) - C[0]) > 0 else F[:, ::-1]; mesh(v, F, np.repeat(t, m), np.tile(a / (2 * pi), n), pal, bone, mirror); return C, T, R
def egg(c_, r_, pal, bone, mirror=False, ax=(0, 1, 0), n=9, m=12, lump=0.):
    a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(t))], 2).reshape(-1, 3); v = v * (1 + lump * np.sin(v[:, 0] * 5 + 1) * np.sin(v[:, 1] * 4.3) * np.sin(v[:, 2] * 5.2 + 2))[:, None] * r_ @ align(ax).T; f_ = [q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]; mesh(v + c_, np.array(f_), np.repeat(np.linspace(0, 1, n), m), np.zeros(n * m), pal, bone, mirror)
def flats(items, pal, bone, mirror=False, thick=.0022):
    """Many small pointed leaves as one light mesh: (root, direction, normal, length, half width)."""
    vv, ff, tt, xx = [], [], [], []
    for k, (o, d, n, l, w) in enumerate(items):
        d = unit(d); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); pts = np.array([o, o + d * l * .40 + q * w, o + d * l * .44 + n * w * .40, o + d * l * .40 - q * w, o + d * l - n * l * .12]); vv.append(np.vstack([pts, pts - n * thick])); g = np.array([[0, 2, 1], [0, 3, 2], [1, 2, 4], [2, 3, 4]]); g2 = np.vstack([g, g[:, ::-1] + 5]); z = pts[g[0]]; g2 = g2 if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else g2[:, ::-1]; ff.append(g2 + 10 * k); tt.append(np.tile([.05, .45, .40, .45, 1.], 2)); xx.append(np.tile([0, 1, 0, 1, .5], 2))
    mesh(np.vstack(vv), np.vstack(ff), np.concatenate(tt), np.concatenate(xx), pal, bone, mirror)
def frond(p, d, n, L_, w, bone, mirror=False, bend=-.45, pairs=9, pal='fern'):
    """A fern: arched rib with two rows of pointed leaflets that grow and shrink along it."""
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); s_ = np.cross(d, n); t = np.linspace(0, 1, 40); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2.2)[:, None]; T = unit3(np.gradient(C, axis=0)); NN = unit3(np.cross(s_, T)); NN = NN * np.sign((NN @ n).mean()); it = []
    for i in range(pairs):
        ti = .12 + .82 * (i / (pairs - 1)) ** .92; j = int(ti * 39); l = w * np.interp(ti, [0, .28, .6, 1], [.55, 1., .74, .18])
        for sg in (-1, 1): it.append((C[j], s_ * sg + T[j] * (.45 + .5 * ti) - NN[j] * .12, NN[j], l, l * .21))
    it.append((C[36], T[36], NN[36], w * .30, w * .05)); flats(it, pal, bone, mirror); K.hard2([C[0] - d * .02, C[12], C[25], C[38]], np.array([.010, .008, .005, .001]) * (L_ / .4) ** .5, 'vine', bone, mirror, n=9, seg=5)
def orchid(p, face, R_, bone, mirror=False, spin=0.):
    """Three narrow sepals, two broad petals, a dark lip and a glowing heart."""
    n = unit(V(*face)); u = np.cross(V(0, 1, 0), n); u = unit(u) if np.linalg.norm(u) > .1 else V(1, 0, 0); w = np.cross(n, u); p = np.asarray(p, float); dr = lambda a: u * np.sin(a + spin) + w * np.cos(a + spin)
    for a in (0., 2.25, -2.25): K.leaf(p, dr(a) + n * .10, n, R_, R_ * .25, 'petal', bone, 'orchid', -.10, 0., .15, mirror, thick=.003, m=5)
    for a in (1.18, -1.18): K.leaf(p + n * .06 * R_, dr(a) + n * .16, n, R_ * 1.02, R_ * .46, 'petal', bone, 'broad', .06, 0., .12, mirror, thick=.003, m=6)
    K.leaf(p + n * .10 * R_, dr(pi) + n * .55, n - dr(pi) * .4, R_ * .55, R_ * .24, 'lip', bone, 'broad', -.35, 0., -.3, mirror, thick=.003, m=6); egg(p + n * R_ * .16, V(1, .9, 1) * R_ * .13, 'heart', bone, mirror, n, 5, 7)
# ------------------------------------------------------------------ the shag: big soft locks, laid on the finished body in rows that fall like rain off a hill
LK = []
def lock(p, n, d, L_, w, pal, bone, mir=True, curl=0., sag=.25, lift=.045, prongs=True):
    """One soft clump: a broad rounded lock with two thinner ones splitting off its sides."""
    n = unit(np.asarray(n, float)); d = unit(V(*d) - n * np.dot(V(*d), n)); sd = np.cross(d, n)
    def one(L1, w1, off, ang, m, top, ph):
        t = np.linspace(0, 1, m); f = unit(d * np.cos(ang) + sd * np.sin(ang)); E = p + sd * off + f * (t * L1)[:, None] + V(0, -1, 0) * (sag * L1 * t ** 2)[:, None] + sd * (curl * L1 * .11 * np.sin(t * 4.4 + ph))[:, None] + n * (L1 * .05 * np.sin(t * 6. + ph))[:, None]
        LK.append((E, np.interp(t, [0, .15, .38, .64, .85, 1], [.55, .92, 1., .78, .42, .015]) * w1, n, pal, bone, mir, lerp(-.010, lift, smooth(0, .85, t)) + top))
    def fine(L1, w1, off, ang, ph): one(L1, w1, off, ang, 5, .022, ph); q = list(LK.pop()); q[3] = {'shagb': 'fine', 'shagm': 'fine', 'shagg': 'shagg', 'shagc': 'shagc'}.get(pal, pal); LK.append(tuple(q))
    one(L_, w, 0., 0., 6, 0., 0.)
    if prongs: one(L_ * rr.uniform(.72, 1.05), w * .72, w * .80, rr.uniform(.0, .14), 6, .008, 1.4); one(L_ * rr.uniform(.80, 1.18), w * .52, -w * .78, -rr.uniform(.0, .14), 5, .012, 3.); rr.random() < .55 and fine(L_ * rr.uniform(.86, 1.2), w * .24, rr.uniform(-.5, .5) * w, rr.uniform(-.08, .08), 2.)
HAIR = {}
def lay():
    """Pushes every lock out of the body so that it lies on the fur below; what hangs free keeps hanging."""
    A = b.arrays(); n_ = [len(l[0]) for l in LK]; E = np.vstack([l[0] for l in LK]); W = np.concatenate([l[6] for l in LK]); NN = np.vstack([np.tile(l[2], (len(l[0]), 1)) for l in LK]); idx = np.cumsum([0] + n_)
    for _ in range(6):
        gp = W - field(A, E); m = gp > 0; G = unit3(grads(A, E[m]) + .35 * NN[m]); E[m] += G * gp[m][:, None] * .85
        low = np.clip(.030 - E[:, 1], 0, .5); E[:, 1] += low; E += unit3(NN * V(1, 0, 1)) * (low * .55)[:, None]  # what reaches the ground spreads out on it
        for a, c_ in zip(idx[:-1], idx[1:]): E[a + 1:c_ - 1] = E[a + 1:c_ - 1] * .76 + (E[a:c_ - 2] + E[a + 2:c_]) * .12
    for (E0, R, n, pal, bone, mir, _), a, c_ in zip(LK, idx[:-1], idx[1:]):
        P = E[a:c_]; m = len(P); thin = R.max() < .016; T = unit3(np.gradient(P, axis=0)); N = grads(A, P); N = unit3(N * .6 + n); N = unit3(N - T * (T * N).sum(1)[:, None]); Q = np.cross(T, N); R = R[:, None]; P[:, 1] = np.maximum(P[:, 1], .012); v = np.stack([P - Q * R, P - Q * R * .5 + N * R * .46, P + Q * R * .5 + N * R * .46, P + Q * R], 1).reshape(-1, 3)
        if thin: v = np.stack([P - Q * R, P + N * R * .6, P + Q * R], 1).reshape(-1, 3)
        w_ = 3 if thin else 4
        f_ = np.array([q for i in range(m - 1) for k in range(w_) for q in ([i * w_ + k, i * w_ + (k + 1) % w_, (i + 1) * w_ + k], [i * w_ + (k + 1) % w_, (i + 1) * w_ + (k + 1) % w_, (i + 1) * w_ + k])]); z = v[f_[0 if thin else 2]]; f_ = f_ if np.cross(z[1] - z[0], z[2] - z[0]) @ N[0] > 0 else f_[:, ::-1]
        mesh(v, f_, np.repeat(np.linspace(0, 1, m), w_), np.tile([0., .5, 1.] if thin else [0., .28, .72, 1.], m), pal, bone, mir); HAIR[len(K.parts) - 1] = (m, w_)
tone = lambda y, r=.08: (lambda q: 'shagb' if q < 1.12 else 'shagm')(y + rr.uniform(-r, r))
def fall(n, back=.18): return V(0, -1., -back) + V(n[0], 0, n[2]) * .25
cols = [(.34, 36.), (.36, 62.)] + [(z, 90.) for z in np.linspace(.42, -.52, 10)] + [(-.55, a) for a in (106, 122, 138, 154, 170)]
for i, el in enumerate((-38, -18, 2, 21, 39, 56, 72)):
    for k, (z, ph) in enumerate(cols):
        z = z - .05 * (i % 2); ph = ph + (8 if ph > 95 else 0) * (i % 2); 
        if ph > 179 or (el > 60 and ((z < .12 and ph < 95) or ph < 60)) or (el < -10 and ph < 50): continue
        q = np.radians(ph); g = np.radians(el + rr.uniform(-3, 3)); p, n = K.hit(V(0, .84, z), V(np.sin(q) * np.cos(g), np.sin(g), np.cos(q) * np.cos(g)), 1.2)
        if p[0] < .02: continue
        s_ = (1 - .22 * (ph > 110 or ph < 80)) * np.interp(el, [-34, 6, 44, 72], [.86, 1.12, 1., .8]); lock(p, n, fall(n), .44 * s_ * rr.uniform(.86, 1.14), .056 * rr.uniform(.85, 1.25), tone(p[1]), 'chest' if z > .10 else 'spine' if z > -.40 else 'hips', True, rr.uniform(-1, 1) * (.4 if el > 30 else 1), .22, .050)
for el in (74, 58, 42, 24, 6, -12):  # the middle of the back, so the two halves never leave a parting
    g = np.radians(el); p, n = K.hit(V(0, .84, -.55), V(0, np.sin(g), -np.cos(g)), 1.2); p[0] = 0; n[0] = 0; lock(p, unit(n), V(0, -1., -.2), .42, .070, tone(p[1]), 'hips' if el < 50 else 'spine', False, 0., .22, .058)
for x, zs in ((.30, (.22, .36, .48)), (.42, (.08, .22, .36, .50)), (.54, (-.02, .13, .28, .42))):
    for z in zs:
        z = z + rr.uniform(-.02, .02); p, n = K.hit(V(x, .95, z), V(.12, 1, 0), 1.); lock(p, n, V(n[0] + .55, -.75, (z - .28) * 1.5), .30 * rr.uniform(.88, 1.12), .052 * rr.uniform(.9, 1.15), 'shagm', 'chest', True, rr.uniform(-.5, .5), .30, .045 - .05 * (x - .3))
# arms: rings of locks round upper arm and forearm, longest at the back, down to the wrist
def sleeve(a, c_, ts, angs, L_, w, bone, dn=.8, bk=.2):
    T = unit(c_ - a); u = unit(np.cross(T, V(0, 0, 1.))); u = u if u[0] > 0 else -u; f_ = np.cross(u, T); f_ = f_ if f_[2] > 0 else -f_
    for i, t in enumerate(ts):
        for k, an in enumerate(angs):
            an = np.radians(an + (18 if i % 2 else 0)); d = u * np.cos(an) + f_ * np.sin(an); o = lerp(a, c_, t); p, n = K.hit(o, d, .5)
            if np.linalg.norm(p - o) > .30: continue
            rear = smooth(.2, -.9, np.sin(an)); lock(p, n, T * .55 + V(0, -dn, -bk * rear), L_ * (1 + .45 * rear) * rr.uniform(.88, 1.12), w * rr.uniform(.9, 1.12), tone(p[1] + .06), bone, True, rr.uniform(-1, 1), .22, .038)
sleeve(E_, W_, (.72, .42, .12), (-120, -78, -36, 6, 48, 90, 132), .20, .036, 'fbR'); sleeve(S_, E_, (.78, .46, .14), (-110, -66, -22, 22, 66, 110), .27, .044, 'faR')
sleeve(N_, F_, (.45, .05), (-60, -10, 40, 90, 140), .22, .036, 'bbR')
for o_, q_, bn, L_ in ((W_, V(-.10, 0, 1.), 'fcR', .19), (F_, V(.56, 0, 1.), 'bcR', .15)):
    q_ = unit(q_); s_ = V(q_[2], 0, -q_[0])
    for i, z in enumerate((.055, -.005, -.06)):
        for x in (-.09, -.03, .03, .09): a = V(o_[0], .10, o_[2]) + q_ * (z + .06) + s_ * (x + .03 * (i % 2) - .015); p, n = K.hit(a, V(0, 1, 0), .4); lock(p, n, q_ + s_ * x * 3 + V(0, -.3, 0), L_ * rr.uniform(.85, 1.15), .027, 'shagb', bn, True, rr.uniform(-1, 1), .15, .012 + .006 * i, i < 2)
for t, r_ in ((.94, .13), (.70, .24), (.40, .30), (.10, .32)):  # tail
    for k in range(5): a = (k + .5 * (.3 < t < .5)) * .70; o = lerp(TL[0] + V(0, .05, .10), TL[3], t); p, n = K.hit(o, V(np.sin(a), np.cos(a), 0), .5); lock(p, n, V(0, -.35, -1.), r_, .046, tone(p[1]), 'tail1' if t > .3 else 'hips', p[0] > .01, rr.uniform(-1, 1), .1, .03)
# breast: long bib from the throat; ruff: hair falls round the face like a hood
for i, (y, z) in enumerate(((.62, .60), (.80, .68), (.98, .74))):
    for k in range(5):
        x = (k + .5 * (i % 2)) * .105; o = V(x, y, .15); p, n = K.hit(o, V(x * .5, 0, 1.), .9); lock(p, n, (x * .3, -1., .05), .30, .046, 'shagm' if i == 2 else tone(p[1]), 'chest', p[0] > .02, rr.uniform(-1, 1) * (k > 0), .15, .05)
for i, (zq, L_, w) in enumerate(((-.16, .30, .050), (-.05, .27, .044), (.045, .20, .034))):
    for k, an in enumerate(np.linspace(28 + 10 * (i % 2), 168, 9 - i)):
        a = np.radians(an); p, n = K.hit(h(0, -.01, zq), V(np.sin(a), np.cos(a), 0), .4); lock(p, n, (np.sin(a) * .35, -1. , -.45 + .3 * (i == 2)), L_ * (1 + .25 * (an > 120)), w, ('shagm', 'shagc', 'shagc')[i] if an < 150 else 'shagc', 'head', True, rr.uniform(-.8, .8), .2, .028)
for x, z, l in ((.018, .10, .085), (.06, .10, .12), (.105, .08, .17), (.03, .02, .13), (.09, -.02, .18), (.14, -.03, .22), (.04, -.07, .15), (.10, -.10, .18), (.04, -.15, .17)): p, n = K.hit(h(x, .06, z), V(x * 2.2, 1, .1), .4); lock(p, n, (x * 9, -.25, .75) if z > .05 else (x * 9, -.4, .2), l, .026, 'shagc' if x > .1 else 'shagm', 'head', True, rr.uniform(-.8, .8), .30, .016)
for k in range(7): a = (k + .5) / 7 * pi; q = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(h(q[0] * .035, .06, -.035 + q[2] * .035), V(q[0] * .3, 1, q[2] * .3), .4); lock(p, n, q + V(0, -.12, 0), .17, .036, 'shagc' if k % 2 else 'shagm', 'head', True, rr.uniform(-.6, .6), .22, .014)
lay()
# ------------------------------------------------------------------ the forgotten wreath: moss, small ferns and orchids, slipped down on the brow
RC, RR, RA = h(0, .245, -.030), .235 * H, unit(V(0, .85, .53)); RU = unit(V(0, 0, 1.) - RA * RA[2]); ringp = lambda a, r=1.: RC + (V(1, 0, 0) * np.sin(a) + RU * np.cos(a)) * RR * r
rn_ = 26; tube([ringp(a) for a in np.linspace(0, 2 * pi, rn_)], [.044] * 5, 'vine', 'head', 60, 9, False, .18, 6.)
its = [[], []]
for i in range(230):
    a = i / 230 * 2 * pi; o = unit(ringp(a) - RC); q = i * 2.4; n = o * np.cos(q) + RA * np.sin(q); T = np.cross(RA, o) * (1 if i % 2 else 1); its[i % 2].append((ringp(a) + n * .034, T * .8 + n * .55, n, rr.uniform(.055, .085), rr.uniform(.017, .024)))
flats(its[0], 'crown', 'head'); flats(its[1], 'crownl', 'head')
for a in (.80, 1.42, 2.4, 3.2, 4.0, 4.9, 5.45): o = unit(ringp(a) - RC); frond(ringp(a) + RA * .03, o * .6 + RA * .8, o * -.3 + RA, .19, .060, 'head', False, -.35, 7)
for a, s_, tw in ((.52, .088, .2), (.02, .064, -.3), (1.10, .066, .5), (1.70, .056, .1), (4.5, .058, .2), (5.20, .070, -.4), (5.72, .078, .3)): o = unit(ringp(a) - RC); fc = o * .8 + RA * .55; orchid(ringp(a) + unit(fc) * .045, fc, s_, 'head', False, tw)
# ------------------------------------------------------------------ the meadow
def ground(x, z):
    p, n = K.hit(V(x, .75, z), V(x * .55, 1., (z + .24) * .35), 1.5); return p, n
its = []
for i in range(340):
    a, r = i * 2.39996, np.sqrt((i + .5) / 340); x, z = np.sin(a) * r * .55, -.26 + np.cos(a) * r * .74; p, n = ground(x, z); ed = smooth(.6, 1., r); 
    for k in range(3): d = unit(n * 1. + V(0, .5, 0) + V(rr.uniform(-.5, .5), 0, rr.uniform(-.5, .5)) * (.6 + ed) + V(n[0], -.3, n[2]) * ed); its.append((p - n * .01, d, unit(np.cross(d, V(rr.uniform(-1, 1), .1, rr.uniform(-1, 1)))), rr.uniform(.055, .115) * (1 + .35 * ed), .0085))
flats(its, 'grass', 'spine')
for x, z, s_, a0 in ((.30, .16, 1., .6), (-.26, .20, .8, -.5), (.40, -.40, 1.1, 1.5), (-.38, -.36, .9, -1.6), (.18, -.80, 1., 2.8), (-.14, -.76, .8, 3.5), (.44, -.08, .8, 1.3)):
    p, n = ground(x, z)
    for k in range(4): a = a0 + (k - 1.5) * .75; frond(p, V(np.sin(a), 0, np.cos(a)) * .8 + n * .9, n, .27 * s_ * (1 - .12 * abs(k - 1.5)), .085 * s_, 'spine', False, -.55, 8)
for x, z, s_ in ((.20, .24, .066), (.12, .30, .052), (.34, .02, .058), (.43, -.24, .062), (.33, -.56, .056), (-.18, .28, .056), (-.34, -.04, .056), (-.05, .36, .046)):
    p, n = ground(x, z); t_ = p + n * rr.uniform(.09, .14) + V(0, .02, 0); K.hard2([p, lerp(p, t_, .6) + V(.01, 0, .01), t_], [.006, .005, .004], 'vine', 'spine', False, n=6, seg=5); orchid(t_, n * .4 + V(x * .6, .15, .8), s_, 'spine', False, rr.uniform(-.4, .4))
# the little oak, bent by the wind, its roots hold the hill
tp, tn = ground(-.02, -.30); TR = [tp - V(0, .06, 0), tp + V(.02, .12, .0), tp + V(.05, .27, -.03), tp + V(.01, .42, -.09), tp + V(-.04, .54, -.12)]; tube(TR, [.092, .060, .050, .044, .030], 'trunk', 'spine', 34, 12, False, .10, 1.4)
for a, l, r in ((.5, .30, .034), (1.5, .34, .038), (2.6, .28, .032), (3.7, .30, .032), (4.7, .34, .036), (5.7, .26, .030)):
    q = []
    for t in (0., .25, .5, .78, 1.): d = l * t; x, z = tp[0] + np.sin(a + .5 * t) * (d + .03), tp[2] + np.cos(a + .5 * t) * (d + .03); g, n = ground(x, z); q.append(g + n * (.075 * (1 - t) ** 2 + .008 - .02 * t))
    tube(q, [r * 1.25, r, r * .74, r * .46, r * .10], 'trunk', 'spine', 16, 8, False, .06)
PF = [(V(-.05, .66, -.14), .215), (V(.17, .55, -.05), .165), (V(-.25, .54, -.12), .160), (V(.02, .56, .06), .150), (V(-.02, .55, -.33), .165), (V(.20, .47, -.24), .125)]
for (o, r), k in zip(PF[1:], range(9)): tube([tp + V(.03, .30, -.04), lerp(tp + V(.02, .38, -.06), tp + o, .55) + V(0, -.03, 0), tp + o - V(0, r * .3, 0)], [.028, .020, .012], 'trunk', 'spine', 10, 7, False, .06)
its = [[], []]
for o, r in PF:
    c_ = tp + o; egg(c_, V(1, .80, 1) * r * .90, 'inner', 'spine', False, (0, 1, 0), 9, 13, .12); m = int(1500 * r * r + 30)
    for i in range(m):
        y = 1 - 1.75 * (i + .5) / m; a = i * 2.39996; n = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)); p = c_ + n * V(1, .82, 1) * r * rr.uniform(.86, .98); d = V(n[0], -.55 + .5 * (y < 0), n[2]) * .7 + n * .35 + V(rr.uniform(-.4, .4), 0, rr.uniform(-.4, .4)); its[int(y + rr.uniform(-.35, .35) > .42)].append((p, d, n + V(0, .3, 0), rr.uniform(.070, .100), rr.uniform(.022, .030)))
flats(its[0], 'crown', 'spine'); flats(its[1], 'crownl', 'spine')
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
def meadow(P): u = (P - DC) / DR; return smooth(.55, .68, u[:, 1] / (np.linalg.norm(u, axis=1) + 1e-6) + (noise3(P, 6., 2) - .5) * .18) * smooth(.62, .40, P[:, 2]) * smooth(1.2, 1.3, P[:, 1])
def m_moss(A, N, q, P): g = noise3(P, 55., 3); return meadow(P), mix(X('#2f5a1e'), X('#8fb540'), np.clip(smooth(.25, .8, g) * .7 + .3 * noise3(P, 7., 2), 0, 1)), 0.
def mask(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.035, .150)) / V(.172, .150, .200), axis=1); return smooth(1.10, .92, d) * smooth(-.02, .05, q[:, 2]), mix(X('#f3e4c8'), X('#d9b98c'), smooth(.55, 1.05, d)), 0.
ST = catmull([V(.048, .046, .250), V(.080, .030, .230), V(.124, -.004, .195), V(.160, -.060, .130), V(.176, -.125, .070)], 120)
def stripe(A, N, q, P): d, i = K._st.query(hq(q), workers=-1); t = i / 119.; w = np.interp(t, [0, .22, .45, .75, 1], [.018, .040, .042, .030, .006]); return smooth(1.14, .88, d / w), '#3c2817', 0.
K._st = cKDTree(np.array([(K.hit(h(*(s_ * .3)), unit(s_ * .7), .5)[0] - K.hc) / H for s_ in ST]))
def lidm(A, N, q, P):
    e_ = K.dec[0]; r = (A - e_['o']) / e_['z']; x, y = r @ e_['u'], r @ e_['v']; near = np.linalg.norm(r, axis=1) < 2.2; d = np.full(len(A), 9.); sh = catmull(np.c_[np.vstack([e_['shape'], e_['shape'][:1]]), np.zeros(len(e_['shape']) + 1)], 90)[:-1, :2]
    if near.any(): d[near] = poly(x[near], y[near], sh)
    up = smooth(-.24, .02, y) * smooth(1.35, .85, np.abs(x)); w = .06 + .07 * up; m = np.maximum(smooth(.03, -.03, d - w), smooth(.12, -.06, d - .50) * up * .92); return m, mix(X('#8a6844'), X('#1f120a'), smooth(.03, -.03, d - w)), 0.
def lipline(A, N, q, P): a = np.abs(q[:, 0]); return smooth(.0085, .0025, np.abs(P[:, 1] - K.my(P)) / H / np.interp(a, [0, .05, .085, .102], [1., .95, .7, .2])) * smooth(.106, .096, a) * (q[:, 2] > .13), '#3a2015', 0.
def nose(A, N, q, P): d = np.linalg.norm((hq(q) - V(0, -.034, .285)) / V(.055, .037, .044), axis=1); return smooth(1.06, .94, d), mix(X('#2a1b16'), X('#573c33'), smooth(.2, .9, N[:, 1])), 0.
def nostril(A, N, q, P): return smooth(1.15, .8, np.linalg.norm((hq(q) - V(.026, -.046, .306)) / V(.014, .012, .022), axis=1)), '#0d0706', 0.
def pads(A, N, q, P): return smooth(.24, .10, A[:, 1]) * .85, '#4a3524', 0.
K.coat('#3b2a17', '#46331d', '#5a4128', 'fur', .05, .8, tone=.16, gap=.3, nose=None, mouthc='#3a2015', marks=[pads, m_moss, K.m_head('#c9a87c', (0, -.075, .230), (.110, .066, .110), .3), mask, K.m_head('#e6cfa6', (0, -.080, .230), (.100, .060, .100), .35), stripe, lidm, lipline, nose, nostril], sizef=lambda p: .05 * np.where(np.linalg.norm(p - K.hc, axis=1) < .40 * H, .45, 1.))
skin0, pal0 = K._skin, K._pal
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); m = meadow(P); hm = lerp(hm, (noise3(P, 80., 3) - .5) * .012, m); return c_, hm, lerp(ro, .92, m), em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); kind = KIND.get(next(k for k, v in K.pals.items() if v is p))
    if p is K.pals['shagb'] or p is K.pals['shagm'] or p is K.pals['fine']: g_ = smooth(1.02, 1.74, P[:, 1] + .16 * (noise3(P, 5., 2) - .5) + .10 * t) * .92; c_ = mix(c_, ramp(['#33300f', '#52581f', '#758436', '#9fae50', '#cdd488'], t), g_)
    if kind == 'hair':  # four or five clear strands per lock, bundled, with dark gaps that open towards the tip
        u = x * 4.6 + 1.5 * (noise3(P, 3.2, 2) - .5) + .35 * np.sin(t * 5 + P[:, 0] * 9); k_ = np.floor(u); f_ = np.abs(u - k_ - .5) * 2; st = np.sqrt(np.clip(1 - f_ ** 2, 0, 1)); id_ = noise3(np.c_[k_ * 3.71, P[:, 0] * 1.3 + k_ * 1.9, P[:, 2] * 1.3], 1.7, 2); id_ = smooth(.30, .70, id_); Q = np.c_[x * 14 + P[:, 2] * 3, t * 1.3 + P[:, 1] * 2., P[:, 0] * 5]; s_ = smooth(.28, .72, noise3(Q, 1.9, 3))
        c_ = c_ * (.50 + .58 * st)[:, None] * (.80 + .42 * id_)[:, None] * (.90 + .20 * s_)[:, None] * (1 - .34 * smooth(.28, .50, np.abs(x - .5)) * (1 - t))[:, None]; hm = hm + (.0048 * st + .0010 * s_) * (1 - .75 * t)
    elif kind == 'leaf': v = (t * 6 - x * 1.4) % 1; ln = smooth(.18, .05, np.abs(v - .5)) * smooth(1., .7, x) * smooth(.05, .15, t); c_ = mix(c_, X(p['rib']), ln * .22)
    elif kind == 'bark': a = x * 2 * pi; Q = np.c_[np.cos(a) * 1.1, np.sin(a) * 1.1, t * 7.]; g = noise3(Q, 2.6, 3); q = np.abs(noise3(Q * V(1, 1, .4) + 9, 3.6, 2) - .5); cr = smooth(.06, .010, q); c_ = c_ * (.78 + .44 * smooth(.3, .7, g))[:, None] * (1 - .55 * cr)[:, None]; hm = hm - .004 * cr + .002 * (g - .5); ms = smooth(.30, .75, N[:, 1]) * smooth(.46, .60, noise3(P, 13., 3) + .05); c_ = mix(c_, X('#7f9c3a'), ms * .85)
    elif kind == 'claw': g = noise3(np.c_[P[:, 0] * 9 + P[:, 2] * 2, t * 1.2, P[:, 1] * 9], 5., 3); ln = smooth(.10, .02, np.abs(g - .5)); c_ = c_ * (1 - .38 * ln * smooth(1., .55, t))[:, None] * (.86 + .28 * g)[:, None]; hm = hm - .0016 * ln * smooth(1., .5, t); c_ = mix(c_, X('#6f8f3a'), smooth(.35, .05, t) * smooth(.45, .62, noise3(P, 24., 2)) * .7)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.58, .56, .46); K.alive = .08
# ------------------------------------------------------------------ texture space: every lock gets one straight strip (its hidden underside only a sliver) and left and right share it, so that single strands stay sharp
import kit
unwrap0, raster0, KEEP = kit.unwrap, kit.raster, []
def strips(v, f, n, size):
    if os.environ.get('DRAFT'): return unwrap0(v, f, n, size)
    lens = [len(q[0][0]) * (2 if q[3] else 1) for q in K.parts]; off = len(v) - sum(lens) + np.cumsum([0] + lens[:-1]); own = np.zeros(len(v), bool); L_ = []
    for i, (m, w) in HAIR.items():
        own[off[i]:off[i] + lens[i]] = True; q = v[off[i]:off[i] + m * w].reshape(m, w, 3); L_.append((i, m, w, np.linalg.norm(np.diff(q.mean(1), axis=0), axis=1).sum(), np.linalg.norm(np.diff(q, axis=1), axis=2).sum(1).max()))
    g = f[~own[f].any(1)]; ids, inv = np.unique(g, return_inverse=True); g = inv.reshape(-1, 3); ar = lambda v_, f_: np.linalg.norm(np.cross(v_[f_[:, 1]] - v_[f_[:, 0]], v_[f_[:, 2]] - v_[f_[:, 0]]), axis=1).sum() / 2
    An, Ah = ar(v[ids], g) / .45, sum(l * w for _, _, _, l, w in L_) / .85; Q = float(np.clip(np.sqrt(An / (An + 1.3 * Ah)), .45, .78)); mi, f2, uv = unwrap0(v[ids], g, n[ids], int(size * Q)); mi = ids[mi]; uv = uv * (Q - 4 / size); q0 = int(size * Q) + 2
    L_.sort(key=lambda q: -q[3])
    def pack(d):
        out, regs = {}, [[q0, 0, size, size], [0, q0, q0, size]]; r = 0; x, y, y1 = regs[0][0], regs[0][1], 0
        for (i, m, w, l, wd) in L_:
            a, h_ = max(4, int(np.ceil(wd * d))), max(6, int(np.ceil(l * d))); W = a + 10
            while True:
                X0, Y0, X1, Y1 = regs[r]; y1 = y1 or h_ + 4
                if x + W > X1: x, y, y1 = X0, y + y1, 0; continue
                if y + h_ + 4 > Y1:
                    r += 1
                    if r > 1: return None
                    x, y, y1 = regs[r][0], regs[r][1], 0; continue
                break
            out[i] = (x + 2, y + 2, a, h_); x += W
        return out
    lo, hi = 20., 3000.
    for _ in range(26): d = (lo * hi) ** .5; lo, hi = (d, hi) if pack(d) else (lo, d)
    pos = pack(lo); M_, F_, U_ = [mi], [f2], [uv]; base = len(mi); keep = [np.ones(len(f2), bool)]
    for (i, m, w, l, wd) in L_:
        x, y, a, h_ = pos[i]; X_ = np.asarray(K.parts[i][0][2])[:w, 1]; fr = np.asarray(K.parts[i][0][1]); t = np.linspace(0, 1, m); un = np.repeat((np.arange(len(fr)) // 2) % w == w - 1, 1); fr = fr.copy()
        u1 = np.stack([np.tile(x + X_ * a, m), np.repeat(y + t * h_, w)], 1); u2 = np.stack([np.tile([x + a + 6., x + a + 3.], m), np.repeat(y + t * h_, 2)], 1); src = np.r_[np.arange(m * w), (np.arange(m)[:, None] * w + [0, w - 1]).ravel()]; rd = np.full(m * w, -1); rd[np.arange(m) * w] = m * w + np.arange(m) * 2; rd[np.arange(m) * w + w - 1] = m * w + np.arange(m) * 2 + 1; fr[un] = rd[fr[un]]
        for c in range(2 if K.parts[i][3] else 1): M_.append(off[i] + c * m * w + src); U_.append(np.vstack([u1, u2]) / size); F_.append((fr[:, ::-1] if c else fr) + base); base += len(src); keep.append(np.full(len(fr), c == 0))
    KEEP[:] = [np.concatenate(keep)]; print('hair strips', len(L_), 'texels per metre', round(lo), 'rest of the picture', round(Q, 2)); return np.concatenate(M_), np.vstack(F_), np.vstack(U_)
kit.unwrap = strips; kit.raster = lambda uv, f, a, S: raster0(uv, f[KEEP[0]] if KEEP and len(f) == len(KEEP[0]) else f, a, S)
# ------------------------------------------------------------------ pose: it has just woken up and turned its head to see who is there. All its weight stays on haunches, tail and arms
PO = {}
def leg(side, J, names, d):
    """Moves hand or foot by d = (dy, dz) over the ground; elbow and wrist follow, the pad stays flat."""
    A, B_, C = [V(0, q[1], q[2]) for q in J]; T = C + V(0, *d); l1, l2 = np.linalg.norm(B_ - A), np.linalg.norm(C - B_); D = min(np.linalg.norm(T - A), (l1 + l2) * .999); u = unit(T - A); a = np.arccos(np.clip((l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), -1, 1)); th = lambda v: np.arctan2(v[2], -v[1]); sg = np.sign(np.cross(C - A, B_ - A)[0]); q = th(u); best = None
    for s_ in (1, -1):
        E = A + l1 * V(0, -np.cos(q + s_ * a), np.sin(q + s_ * a)); best = E if np.sign(np.cross(T - A, E - A)[0]) == sg else best
    r1 = th(B_ - A) - th(best - A); r2 = th(C - B_) - th(T - best) - r1; PO[names[0] + side] = [r1, 0, 0]; PO[names[1] + side] = [r2, 0, 0]; PO[names[2] + side] = [-r1 - r2, 0, 0]
leg('L', (S_, E_, W_), ('fa', 'fb', 'fc'), (0., -.20))
K.pose = dict(neck=[.02, .24, 0], head=[.02, .36, .10], **PO, root=[0, -.14, 0])
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
K.save(res=.0092, tris=17500, head_tex=2.4)
