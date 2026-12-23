"""ICE 4. Polar bear. ARKTOROS, the Breaker of Floes.
ONE IDEA: he waited eleven hours at a breathing hole, then came up THROUGH it, and he still wears the ice. The rim of the hole sits round his neck, the floe that broke around it lies on his shoulders.
Why he is ice: he lives on the frozen Arctic sea and nowhere else. Every part comes from there:
  * the collar is the rim of a seal's breathing hole: a thick smooth ring of old blue ice. HIS RING. It broke once and froze together again, with a tuft of his fur caught in the join.
  * the armour is a pressure ridge: flat slabs of sea ice, white with snow on top, blue where they broke, pushed over each other in rings around the hole. The biggest stand on the shoulders.
  * a real polar bear under it: long low neck, small flat wedge of a head, small round ears, high rump, forepaws as wide as snowshoes with the toes turned in, long hair behind the forelegs, still frozen into spikes from the swim.
  * the scar over one eye is frosted shut like the join in the collar, on the same side: what broke once froze together stronger.
SHAPE MOTIF: the broken slab: flat top, straight edges, one corner missing (floes, collar, flat head). FLOW: a wedge. Low nose, long neck, through the ring, up over the slabs, down the smooth back.
COLOUR: cream white / slate and deep blue ice / the pale cyan of the join, the only thing that glows. Black only on nose, lips, eyelids, claws."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import fsolve
import kit as kit_
GLOW = '#8fe6ff'
X_ = hexc
SOFTV = []
def soft_normals(v, f, _n=kit_.normals):
    """The roots of the locks are lit like the body under them, so the long hair starts in the coat instead of sitting on it."""
    n = _n(v, f)
    if SOFTV:
        q = np.vstack(SOFTV); d, j = cKDTree(q[:, :3]).query(v, workers=-1); m = d < 1e-7; g = grads(K.base, v[m]); w = (q[j[m], 3] * smooth(-.4, .3, (g * n[m]).sum(1)))[:, None]; q_ = g * w + n[m] * (1 - w); n[m] = q_ / (np.linalg.norm(q_, axis=1, keepdims=True) + 1e-9)
    return n
kit_.normals = soft_normals
CREAM, WARM, COOL, SHADE, SNOW, SNOWB, INK = [X_(q) for q in ('#eee5d0', '#c9b184', '#90a9cd', '#7f93b4', '#fbfdff', '#c3d6ec', '#14161d')]
def dense_unwrap(groups):
    """Texture density by region, each region cut free as a whole (the library enlarges the head with one hard cut that smears the triangles on it). Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
def furcol(P, N):
    """Cream above, warm in the folds, cool blue where the snow throws its light back from below."""
    b = noise3(P, 3.2, 3); c = mix(CREAM * np.ones((len(P), 3)), WARM, smooth(.40, .70, b) * .50); c = mix(c, COOL, smooth(.25, -.75, N[:, 1]) * .62); return mix(c, COOL, smooth(.42, .05, P[:, 1]) * .34)
class Floe(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t)
        if k == 'hair':      # x: 0..1 across the lock, t: root to tip
            u = x * 2 - 1; st_ = (.5 + .5 * np.cos(u * 9.4 + 1.2 * np.sin(t * 5.))) ** .8; fine = noise3(np.c_[P[:, 0] * 60 + P[:, 2] * 60, P[:, 1] * 5, P[:, 2] * 60], 1., 2); g = grads(K.base, P); c = furcol(P, g); c = mix(c * X_('#dcd2bd'), c, smooth(-.10, .42, t)); c = mix(c, CREAM, .55 * smooth(.4, 1., t)); c = c * (.86 + .15 * st_ + .30 * (fine - .5) - .10 * smooth(.55, 1., np.abs(u)))[:, None]
            a, b = p['ice']; i_ = smooth(a, b, t + .10 * (st_ - .5) + .10 * (fine - .5)); ic = mix(X_('#7fb9e2'), X_('#d9f2ff'), smooth(b - .1, 1., t)); c = mix(c, ic, i_ * .85); fr = p.get('frost', 0.); c = mix(c, SNOW, fr * smooth(.2, .8, t)); return c, .0012 * st_ + .0012 * (fine - .5), .80 - .45 * i_, 0 * c
        if k == 'wall':      # broken edge of a floe: white and grainy above, blue below, one thin line for every winter
            la = noise3(np.c_[P[:, 0] * 1.2, t * 7, P[:, 2] * 1.2], 1., 3); f = N @ unit(V(.45, .60, .65)); c = ramp(['#0d3f86', '#1f68b8', '#4b9fda', '#a5d7f1', '#eaf6fc'], np.clip(t * .94 + .24 * (la - .5), 0, 1)) * (1 + .28 * f)[:, None]; ln = smooth(.78, .96, .5 + .5 * np.cos(t * 30 + 4 * la)); c = mix(c, X_('#d3ecf9'), ln * .28); c = mix(c, X_('#eaf7ff'), .75 * smooth(.80, 1., x)); sn = smooth(.62, .78, N[:, 1] + .3 * (noise3(P, 13., 3) - .5)); c = mix(c, SNOW, sn)
            return c, .0025 * (la - .5), .24 + .5 * sn, X_('#1f7fd8') * (.16 * smooth(.6, .0, t) * (1 - sn))[:, None]
        if k == 'deck':      # the old top of the floe, swept clean by the wind: milky ice, long straight healed cracks. t: 0 at the root, 1 at the broken end
            f = N @ unit(V(.45, .60, .65)); ic = ramp(['#1f5fae', '#3d8bd0', '#78bce8', '#c3e6f7'], np.clip(t * .80 + .55 * (noise3(P, 3.5, 3) - .5), 0, 1)) * (1 + .28 * f)[:, None]; cr, r2, _ = cracks(P, .24, 9, .06, .020); ic = ic * (1 + .20 * (r2 - .5))[:, None]; ic = mix(ic, X_('#eef9ff'), cr * .75); bu = smooth(.62, .70, noise3(P, 80., 2)) * smooth(.5, .62, noise3(P, 9., 2)); ic = mix(ic, X_('#e2f4ff'), bu * .45); du = smooth(.60, .72, noise3(P, 6., 3) + .10 * N[:, 1]); c = mix(ic, SNOW, du * .60); c = mix(c, X_('#f2fbff'), .80 * smooth(.86, 1., x)); return c, .003 * du - .0015 * cr, .20 + .5 * du, 0 * c
        if k == 'snow': w = noise3(P, 9., 3); c = mix(SNOWB * np.ones((n, 3)), SNOW, smooth(-.45, .45, N[:, 1] + .5 * (w - .5))); return c, .004 * (w - .5) + .0012 * noise3(P, 90., 2), np.full(n, .82), 0 * c
        if k == 'rim':       # x: distance from the join, 0..1. Water-worn: glassy and dark inside, milky outside
            f = N @ unit(V(.45, .60, .65)); la = noise3(P, 4., 3); c = ramp(['#154e9c', '#2f80cc', '#6db6e6', '#b9e0f5'], np.clip(.08 + .55 * t + .70 * (la - .5) + .30 * f, 0, 1)) * (1 + .34 * f)[:, None]; cr, r2, _ = cracks(P, .22, 3, .08, .022); c = c * (1 + .16 * (r2 - .5))[:, None]; c = mix(c, X_('#eaf8ff'), cr * .85); br = smooth(.055, .0, x + .02 * (noise3(P, 30., 2) - .5)); c = mix(c, X_('#d8f7ff'), .8 * br)
            sn = smooth(.52, .70, N[:, 1] + .5 * (noise3(P, 9., 3) - .5)); c = mix(c, SNOW, sn); return c, .007 * sn - .002 * cr + .004 * (noise3(P, 16., 3) - .5), .16 + .62 * sn, X_(GLOW) * (.55 * br * (1 - sn))[:, None]
        if k == 'join': c = mix(X_('#8fe0fb'), X_('#f4feff'), smooth(.1, .9, t)); return c, 0 * t, np.full(n, .14), X_(GLOW) * (p['glow'] * (1 - .55 * t))[:, None]
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Floe('ice_04'); b = K.b; B = b.bone
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
pal('hair', 'hair', ice=(1.3, 1.5)); pal('wet', 'hair', ice=(.56, .86)); pal('breath', 'hair', ice=(.70, 1.), frost=.8); pal('wall', 'wall'); pal('deck', 'deck'); pal('rim', 'rim'); pal('snow', 'snow'); pal('join', 'join', glow=.75); K.pal('claw', ['#0f1420', '#2b3c58', '#7f9fc4'])
rj = lambda a: K.r.uniform(-a, a)
# ================= body: everything weighs on the forehand; long low neck, huge shoulders, high round rump
H = K.H = 1.16; K.S, K.L, K.G, K.leg = 1.1, .5, .2, 1.; HC = K.hc = V(0, .83, 1.13); NK = [V(0, .96, .60), V(0, .91, .86)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(0, .98, -.92), V(0, .90, -1.03), V(0, .80, -1.08)]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .88, -.58]); B('spine', 'hips', [0, .92, -.16]); B('chest', 'spine', [0, .92, .24]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, .02, -.16)); B('jaw', 'head', HC + V(0, -.09, .02) * H); B('tail0', 'hips', TAIL[0]); B('tail1', 'tail0', TAIL[1])
FR = [V(.270, .92, .32), V(.345, .56, .20), V(.325, .22, .37), V(.315, .085, .40)]; BK = [V(.200, .84, -.62), V(.300, .52, -.42), V(.275, .19, -.76), V(.280, .080, -.62)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .88, .26], [.375, .390, .400], .10); b.ell('chest', [0, 1.13, .12], [.235, .205, .330], .14); b.ell('chest', [.205, 1.06, .22], [.150, .240, .230], .10, rot(-14, 0, 18))                    # barrel, hump, shoulder blades
b.cap('spine', [0, .91, .12], [0, .90, -.44], .345, .335, .14); b.ell('spine', [0, .70, -.10], [.320, .250, .460], .12); b.ell('hips', [0, .88, -.60], [.335, .340, .335], .12); b.ell('hips', [0, 1.02, -.62], [.235, .200, .270], .14)
b.chain(['chest', 'neck', 'neck'], [V(0, .97, .34), NK[0], NK[1], HC + V(0, .005, -.10)], (.330, .258, .204, .170), .12); b.ell('chest', [0, .74, .52], [.225, .235, .185], .12)
# foreleg: round shoulder, thick upper arm, elbow, a forearm like a post, wrist bent a little inwards
b.ell('faR', [.300, .84, .32], [.175, .275, .235], .09, rot(-10, 0, 8)); b.cap('faR', FR[0], FR[1], .190, .142, .07); b.ell('faR', lerp(FR[0], FR[1], .62) + V(.004, 0, -.055), [.118, .180, .125], .06); b.ell('fbR', FR[1] + V(.010, .0, -.045), [.085, .085, .085], .05)
b.cap('fbR', FR[1], FR[2], .140, .112, .05); b.ell('fbR', lerp(FR[1], FR[2], .30) + V(.012, 0, .015), [.135, .170, .145], .05, align(FR[2] - FR[1])); b.cap('fcR', FR[2], FR[3], .112, .118, .05)
# hind leg: heavy thigh, low knee, short shin, the heel almost on the ground
b.ell('baR', [.235, .73, -.55], [.170, .290, .260], .09, rot(12, 0, 6)); b.cap('baR', BK[0], BK[1], .200, .135, .08); b.ell('bbR', BK[1] + V(.0, .0, .010), [.112, .110, .112], .05); b.cap('bbR', BK[1], BK[2], .130, .092, .05); b.ell('bbR', lerp(BK[1], BK[2], .35) + V(.004, -.02, -.02), [.112, .165, .118], .05, align(BK[2] - BK[1])); b.cap('bcR', BK[2], BK[3], .092, .100, .05)
def bearpaw(bone, j, k, turn, long_):
    """A snowshoe: one wide pad, five short toes in a shallow arc, turned inwards; blunt black claws that hold on ice."""
    R = rot(0, turn); c = V(j[0], .064 * k, j[2] + .045 * long_); b.ell(bone, c, V(.132, .070, .150 * long_) * k, .035, R); b.ell(bone, c + V(0, .040, -.035) * k, V(.104, .070, .118 * long_) * k, .040, R)
    for i in range(5):
        a = (i - 2) / 2; d = R @ unit(V(a * .30, 0, 1)); p = c + R @ (V(a * .108, -.004, (.118 - .036 * a * a) * long_) * k); b.ell(bone, p, V(.0305, .050, .058) * k, .007, rot(0, turn + a * 15)); q = p + (d * .040 + V(0, -.018, 0)) * k; b.ell(bone, q, V(.0300, .038, .038) * k, .007, rot(0, turn + a * 15)); q = q + (d * .024 + V(0, .012, 0)) * k; K.hard2([q - d * .014 * k, q + (d * .012 + V(0, .003, 0)) * k, q + (d * .026 - V(0, .009, 0)) * k, q + (d * .034 - V(0, .024, 0)) * k], np.array([.0165, .0155, .0110, .0030]) * k, 'claw', bone, n=10, seg=10)
    for i in range(4): a = (i - 1.5) / 2; b.cut(bone, c + R @ (V(a * .110, .040, (.150 - .030 * a * a) * long_) * k), V(.0050, .034, .058) * k, .012, rot(22, turn + a * 15))
bearpaw('fcR', FR[3], 1.24, -13, 1.); bearpaw('bcR', BK[3], 1.08, -10, 1.22)
b.chain(['tail0', 'tail1'], TAIL, (.085, .062, .034), .06)
# ================= head: a long flat wedge, small for him. Straight line from the forehead to the nose
c, e = K._c, K._e; h = K.h; K.nz = .37
e('head', (0, .022, -.050), (.142, .122, .168), .05); e('head', (0, .070, .040), (.098, .056, .120), .06); e('head', (.092, -.030, .000), (.074, .092, .112), .06)                                       # skull, flat forehead, cheek muscle
c('head', (0, .008, .090), (0, -.026, .262), .108, .078, .05); c('head', (0, .058, .090), (0, .012, .290), .050, .042, .04); e('head', (.044, -.046, .258), (.048, .042, .078), .025); e('head', (0, -.018, .312), (.058, .048, .044), .022)   # muzzle, nose bridge, lips
e('jaw', (0, -.108, .080), (.078, .048, .130), .05); c('jaw', (0, -.106, .140), (0, -.102, .258), .056, .042, .03)
c('head', (.050, .066, .140), (.112, .070, .058), .020, .022, .030); c('head', (.062, .000, .150), (.112, -.006, .075), .016, .020, .030)                                                               # bone of the brow, cheekbone: the eye lies between them
AT, LK = (.0870, .0330, .1180), unit(V(.60, .02, .80)); a_ = np.array(AT); yw = 37
b.cut('head', h(*(a_ + LK * .024)), V(.052, .036, .030) * H, .024 * H, rot(0, yw, 6)); b.ell('head', h(*(a_ - LK * .034)), V(.044, .040, .040) * H, .010 * H, rot(0, yw, 0))
EYES['nanuq'] = [(-1.02, -.40), (-.60, -.02), (-.02, .19), (.54, .25), (1.00, .04), (.64, -.40), (.04, -.56), (-.58, -.54)]
K.look('nanuq', at=AT, look=tuple(LK), size=.0400, top='#0e2f60', low='#5fb0e2', tilt=6, lid=0, pupil='#04060b', lash='#0c0d14', slit=.50, tall=.50, iris=(.00, -.10, .62), glow=.12, white='#141a28')
def lid(rng, off, r, d_, k):
    """Rolls of skin that follow the outline of the eye."""
    q = K.dec[0]; p = catmull([(*EYES['nanuq'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.08 + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .40 * abs(i - 4) / 4), r * (1 - .40 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .30, .0140, .002, .014); lid((0, 7, 6, 5, 4), -.26, .0075, -.003, .010)
MX, MY = [0, .018, .040, .066, .095, .130], [-.068, -.076, -.084, -.090, -.093, -.095]; lipy = lambda x_: np.interp(np.abs(x_), MX, MY)
for x_ in np.linspace(.004, .080, 9): b.cut('jaw', h(x_, lipy(x_), .215), V(.0066, .0032, .140) * H, .006 * H, rot(3, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(x_ - .004, 0)), .008))))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.10, .36)
b.ell('head', h(0, .002, .352), V(.0480, .0330, .0240) * H, .008 * H, rot(-14)); b.cut('head', h(.0205, -.002, .377), V(.0100, .0080, .0140) * H, .005 * H, rot(0, 26, -26)); b.cut('head', h(0, -.040, .368), V(.0022, .024, .016) * H, .006 * H)      # broad black nose, nostrils, the split of the lip
ER = rot(-8, 24, -26); b.ell('head', h(.136, .138, -.092), V(.054, .060, .034) * H, .018 * H, ER); b.cut('head', h(.147, .147, -.058), V(.034, .038, .026) * H, .010 * H, ER)                          # small round ears
K.nline = catmull([V(0, .97, .34), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, .95, .10), V(0, .92, -.45), TAIL[0]], 60)
K.freeze()
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def hank(p, d, n, L_, w, bone, pal_, sway=.0, ph=0., lift=.04, grav=.9, th=.22, mirror=True, m=8, soft=.95, W_=(.66, 1., .94, .64, .32, .0)):
    """One lock of long hair: three strands side by side, wide at the root, running to a point."""
    p = np.asarray(p, float); n = unit(np.asarray(n, float)); d = unit(V(*d)); C = [p - n * .020 - d * .02]; t = np.linspace(0, 1, m); q0 = unit(np.cross(d, n))
    for i in range(1, m): g = unit(lerp(d, V(0, -1, 0), smooth(0, .55, t[i]) * grav)); C.append(C[-1] + g * L_ / (m - 1))
    C = np.array(C) + n * (lift * L_ * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) ** .8)[:, None] + q0 * (sway * L_ * np.sin(ph + t * 3.6) * t ** .8)[:, None]; C[:, 1] = np.maximum(C[:, 1], .012); T = unit3(np.gradient(C, axis=0)); R = np.interp(t, [0, .14, .38, .70, .90, 1.], W_) * w
    X = np.array([-1, -.64, -.32, 0, .32, .64, 1.]); Y = np.array([0, .66, .46, 1., .46, .66, 0]); v, tt, xx, so = [], [], [], []
    for i in range(m - 1):
        nn = unit(n - T[i] * np.dot(n, T[i])); q = np.cross(T[i], nn)
        for x_, y_ in zip(X, Y): v.append(C[i] + q * x_ * R[i] + nn * y_ * R[i] * th); xx.append(x_ * .5 + .5)
        for x_, y_ in ((-1, 0), (0, -.25), (1, 0)): v.append(C[i] + q * x_ * R[i] + nn * (y_ * R[i] * th - 2e-5)); xx.append(.10)
        tt += [t[i]] * 10; so += [soft * smooth(.95, .25, t[i])] * 10
    v += [C[-1], C[-1] - n * 2e-5]; tt += [1., 1.]; xx += [.5, .1]; so += [0, 0]; f = []; E_ = (m - 1) * 10
    for i in range(m - 2):
        o = i * 10
        for j in range(6): f += [[o + j, o + 10 + j, o + j + 1], [o + j + 1, o + 10 + j, o + 11 + j]]
        for j in (7, 8): f += [[o + j, o + j + 1, o + 10 + j], [o + j + 1, o + 11 + j, o + 10 + j]]
    o = (m - 2) * 10; f += [[o + j, E_, o + j + 1] for j in range(6)] + [[o + j, o + j + 1, E_ + 1] for j in (7, 8)]; v, f = np.array(v), np.array(f); g = v[f[6]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), n) > 0 else f[:, ::-1]
    add(v, f, tt, xx, pal_, bone, mirror); so = np.array(so)[:, None]; SOFTV.append(np.c_[v, so]); SOFTV.append(np.c_[v * V(-1, 1, 1), so]) if mirror else None
def facet(V_, tt, xx, pal_, bone, mid):
    """Loose triangles with sharp edges, turned outward from `mid`."""
    v = np.array(V_); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - mid)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; add(v, f, tt, xx, pal_, bone)
bone_at = lambda z: 'chest' if z > .02 else 'spine' if z > -.36 else 'hips'
# ================= THE FLOE: rings of broken slabs around the hole he came up through
SHAPES = [[(-.36, -.1), (-.50, .55), (-.24, 1.0), (.08, .80), (.54, .94), (.44, -.1)], [(-.42, -.1), (-.54, .78), (.0, 1.04), (.50, .52), (.36, -.1)], [(-.40, -.1), (-.48, .44), (-.32, .60), (-.12, 1.05), (.48, .74), (.42, -.1)], [(-.34, -.1), (-.54, .40), (-.42, 1.0), (.26, .88), (.32, .54), (.54, .44), (.40, -.1)]]
def slab_(O, up, y0, y1, bone, tf):
    """A flat piece of ice with chamfered edges. O: outline, tf: position along the slab for the colour of the top."""
    mid = O.mean(0); m = len(O); jt = 1 + K.r.uniform(-.04, .04, (4, m)); ring_ = lambda i, q, y: mid + (O - mid) * (q * jt[i])[:, None] + up * (y0 + (y1 - y0) * y); R = [ring_(0, .84, 0.), ring_(1, .97, .26), ring_(2, 1.0, .80), ring_(3, .91, 1.)]; tv = (0., .30, .84, 1.); vv, tt, xx = [], [], []
    for i in range(3):
        for j in range(m):
            g = (j + 1) % m; A0, A1, B0, B1 = R[i][j], R[i][g], R[i + 1][j], R[i + 1][g]; cs = (0., .5, 1.) if i < 2 else (0., 1.)      # light runs along the corners and along the upper edge
            for q0, q1 in zip(cs[:-1], cs[1:]):
                ex = lambda q: 1. if i == 2 else (.86 if q in (0., 1.) else 0.); a0, a1, b0, b1 = lerp(A0, A1, q0), lerp(A0, A1, q1), lerp(B0, B1, q0), lerp(B0, B1, q1); vv += [a0, a1, b1, a0, b1, b0]; tt += [tv[i], tv[i], tv[i + 1], tv[i], tv[i + 1], tv[i + 1]]; xx += [ex(q0), ex(q1), ex(q1), ex(q0), ex(q1), ex(q0)]
    lo = R[0].mean(0)
    for j in range(m): vv += [R[0][j], R[0][(j + 1) % m], lo]; tt += [0, 0, 0]; xx += [0, 0, 0]
    facet(vv, tt, xx, 'wall', bone, mid + up * (y0 + y1) / 2); vv, xx = [], []; hi = R[3].mean(0) + up * .02 * (y1 - y0); R1 = hi + (R[3] - hi) * .80
    for j in range(m): g = (j + 1) % m; vv += [R[3][j], R[3][g], R1[g], R[3][j], R1[g], R1[j], R1[j], R1[g], hi]; xx += [1, 1, 0, 1, 0, 0, 0, 0, 0]
    facet(vv, [tf(q) for q in vv], xx, 'deck', bone, mid - up * .5)
def clip(S_, yc, sl):
    """The part of an outline that is snowed over: everything below the line y = yc + sl * x."""
    o = []; g = lambda q: q[1] - yc - sl * q[0]
    for a, c_ in zip(S_, S_[1:] + S_[:1]):
        if g(a) <= 0: o.append(a)
        if g(a) * g(c_) < 0: u_ = g(a) / (g(a) - g(c_)); o.append((lerp(a[0], c_[0], u_), lerp(a[1], c_[1], u_)))
    return o
def pillow(O, up, k, bone, S_=20):
    """Snow lying on a flat piece: soft, thicker in the middle, hanging a little over the edge."""
    m = len(O); cl = catmull(np.vstack([O, O[:1]]), S_ + 1)[:-1]; lin = np.array([lerp(O[int(q / S_ * m)], O[(int(q / S_ * m) + 1) % m], q / S_ * m % 1) for q in range(S_)]); R = lerp(lin, cl, .55); o = R.mean(0); sg = K.r.uniform(.5, 1.5, S_); sg = (sg + np.roll(sg, 1)) / 2; v = np.vstack([o + (R - o) * .90 - up * k * .5, o + (R - o) * 1.0 - up * (k * .35 * sg)[:, None], o + (R - o) * 1.01 + up * k * .25, o + (R - o) * .93 + up * k * .75, o + (R - o) * .60 + up * k * 1.05, [o + up * k * 1.15]])
    f = np.array([q for a in range(4) for j in range(S_) for q in ([a * S_ + j, a * S_ + (j + 1) % S_, a * S_ + S_ + j], [a * S_ + (j + 1) % S_, a * S_ + S_ + (j + 1) % S_, a * S_ + S_ + j])] + [[4 * S_ + j, 4 * S_ + (j + 1) % S_, 5 * S_] for j in range(S_)]); g = v[f[-1]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), up) > 0 else f[:, ::-1]; add(v, f, np.zeros(len(v)), np.zeros(len(v)), 'snow', bone)
def floe(p, n, w, l_, th, lift, roll, bone, k, turn=0.):
    """One slab. Its front end is frozen into the coat, its broken end is pushed up (lift, degrees). Big ones carry a second, thinner layer: floes that slid over each other."""
    n = unit(np.asarray(n, float)); bk = V(p[0] * .60, .34, -1.); bk = unit(bk - n * np.dot(bk, n)); s_ = np.cross(n, bk); a = np.radians(turn); bk, s_ = bk * np.cos(a) + s_ * np.sin(a), s_ * np.cos(a) - bk * np.sin(a); a = np.radians(lift); al, up = bk * np.cos(a) + n * np.sin(a), n * np.cos(a) - bk * np.sin(a); a = np.radians(roll); s_, up = s_ * np.cos(a) + up * np.sin(a), up * np.cos(a) - s_ * np.sin(a)
    sg = -1 if k % 2 else 1; out = lambda S_, w_, l__: np.array([p + s_ * sg * (x_ + rj(.03)) * w_ + al * (y_ + rj(.03)) * l__ for x_, y_ in S_]); tf = lambda q: float(np.clip(np.dot(q - p, al) / l_, 0, 1)); slab_(out(SHAPES[k % 4], w, l_), up, -.62 * th, .42 * th, bone, tf)
    two = w > .36; S2 = SHAPES[(k + 1) % 4] if two else SHAPES[k % 4]
    if two: slab_(out(S2, w * .82, l_ * .66) + s_ * rj(.05) * w, up, .36 * th, .84 * th, bone, lambda q: tf(q) * .8)
    q_ = np.array([p + s_ * sg * x_ * w * (.80 if two else .97) + al * y_ * l_ * (.66 if two else .98) for x_, y_ in clip(S2, K.r.uniform(.24, .50), rj(.7))]); pillow(q_ + up * (.86 if two else .44) * th, up, .020 * (w / .3) ** .5, bone)
    return p, up, al, s_
AX = lambda z: V(0, np.interp(z, [-.7, -.3, .1, .5], [.92, .92, .93, .95]), z)
def skinpt(z, a): r = np.radians(a); return K.hit(AX(z), V(np.sin(r), np.cos(r), 0), .8)
#        z    [(angle, width, length, lift, roll, shape)...]
ROWS = [(.46, .080, [(-80, .28, .28, 13, 4, 3), (-54, .28, .33, 32, -4, 2), (-20, .29, .30, 42, 4, 0), (18, .28, .36, 40, -4, 2), (52, .29, .31, 32, 4, 3), (80, .28, .30, 13, -4, 1)]),
        (.20, .120, [(-88, .32, .36, 20, 4, 2), (-50, .46, .60, 36, -5, 3), (-8, .32, .42, 46, 4, 1), (42, .50, .70, 38, 5, 2), (90, .34, .38, 20, -4, 0)]),
        (-.08, .092, [(-66, .34, .36, 24, 4, 0), (-24, .34, .42, 38, -5, 2), (22, .34, .38, 38, 5, 3), (68, .34, .40, 26, -4, 1)]),
        (-.32, .062, [(-26, .25, .27, 24, 5, 1), (14, .27, .30, 28, -4, 2), (50, .20, .21, 18, -6, 0)]), (-.50, .044, [(-8, .16, .17, 18, 4, 2), (24, .13, .13, 14, -6, 1)])]
TIPS = []
for i, (z, th, row) in enumerate(ROWS):
    for a, w, l_, lf, ro, k in row: p, n = skinpt(z, a); TIPS.append((w, l_, bone_at(z), floe(p - n * .010, n, w, l_, th * K.r.uniform(.9, 1.12), lf, ro, bone_at(z), k, turn=rj(9))))
for w, l_, bn, (p, up, al, s_) in TIPS:                                                                                            # his fur closes over the front end of every slab: the ice is frozen into the coat
    for j in (-.8, -.3, .3, .8): q = p + s_ * j * w * .46; g_, m_ = K.hit(AX(q[2] + .050), unit(q - AX(q[2])), .8); hank(g_, al + s_ * j * .20, m_, .125 * K.r.uniform(.85, 1.15), .042, bn, 'hair', .05, j * 3, .04, .0, .34, False, 5)
# ================= HIS RING: the rim of the breathing hole
CC, CF = V(0, .955, .600), unit(V(0, -.18, 1.)); CU = unit(np.cross(CF, V(1, 0, 0))); CU = CU if CU[1] > 0 else -CU; GAP = 128.                                   # the join is low on his right-hand side, below the scar
def rim(a): d = V(1, 0, 0) * np.sin(np.radians(a)) + CU * np.cos(np.radians(a)); p, _ = K.hit(CC, d, .8); return np.linalg.norm(p - CC), d
AN = np.linspace(0, 360, 61)[:-1]; RD = np.array([rim(a)[0] for a in AN]); RD = np.array([np.mean(RD[(i + np.arange(-3, 4)) % 60]) for i in range(60)]) + .026
RN = np.random.default_rng(11).uniform(0, 6.283, 6); thick = lambda a: .092 * (1 + .12 * np.sin(np.radians(a) * 2 + RN[0]) + .09 * np.sin(np.radians(a) * 5 + RN[1]) + .05 * np.sin(np.radians(a) * 9 + RN[2]) - .10 * np.cos(np.radians(a)))
def rimring(a, n_=14, q=None, off=0.):
    """Cross-section of the rim: rounded by the water inside, thicker and rougher outside."""
    r = np.interp(a % 360, np.r_[AN, 360], np.r_[RD, RD[0]]); d = V(1, 0, 0) * np.sin(np.radians(a)) + CU * np.cos(np.radians(a)); q = thick(a) if q is None else q; u = np.arange(n_) / n_ * 6.283; cs, sn = np.cos(u), np.sin(u); X_r = np.sign(cs) * np.abs(cs) ** .72 * (.86 + .14 * cs); Y_r = np.sign(sn) * np.abs(sn) ** .72 * (1.0 + .10 * cs); w_ = 1 + .16 * (noise3(np.c_[np.full(n_, a * .05), cs * 1.3, sn * 1.3 + 3], 1., 2) - .5)
    return CC + d * (r + off) + d[None] * (q * X_r * w_)[:, None] + CF * (q * .98 * Y_r * w_)[:, None], (cs + 1) / 2
NA, NS = 25, 6; AS = GAP + 3 + 354 * np.clip(np.linspace(0, 1, NA) + np.r_[0, K.r.uniform(-.013, .013, NA - 2), 0], 0, 1); RR = []                 # hewn, not turned: big flat breaks, every one catches the light in its own way
for i, a in enumerate(AS):
    e_ = min(i, NA - 1 - i); R_, t_ = rimring(a, 48, off=.030 * np.exp(-((GAP + 360 - a) / 30) ** 2), q=thick(a) * (.86 if e_ == 0 else 1.)); j = (np.arange(NS) * 8 + K.r.integers(-3, 4, NS)) % 48; o = R_.mean(0); k_ = 1 + K.r.uniform(-.10, .10, NS) + .11 * K.r.uniform(-.5, 1., NS) * (t_[j] > .55); RR.append((o + (R_[j] - o) * k_[:, None], t_[j], o))
vv, tt, xx, MM = [], [], [], []
for i in range(NA - 1):
    (A_, ta, oa), (B_, tb, ob) = RR[i], RR[i + 1]; o = (oa + ob) / 2; xa, xb = (min(AS[q] - GAP, 360 - AS[q] + GAP) / 180 for q in (i, i + 1))
    for j in range(NS):
        g = (j + 1) % NS; T_ = ((A_, j, B_, j, A_, g), (A_, g, B_, j, B_, g)) if i % 2 else ((A_, j, B_, j, B_, g), (A_, j, B_, g, A_, g))
        for q in T_:
            for S_, l in (q[:2], q[2:4], q[4:]): vv.append(S_[l]); tt.append((ta if S_ is A_ else tb)[l]); xx.append(xa if S_ is A_ else xb)
            MM.append(o)
for (A_, ta, oa), o in ((RR[0], RR[1][2]), (RR[-1], RR[-2][2])):
    for j in range(NS): vv += [A_[j], A_[(j + 1) % NS], A_.mean(0)]; tt += [.5] * 3; xx += [0] * 3; MM.append(o)
facet(vv, tt, xx, 'rim', 'chest', np.array(MM))
def crystal(p, d, L_, w, pal_, bone, seg=5):
    """A small blunt crystal of ice."""
    d = unit(V(*d)); Q = align(d); a = np.arange(seg) / seg * 6.283 + K.r.uniform(0, 1); t = (0., .55, .80); r = (1., .92, .60); C = [p + d * L_ * q for q in t]; R_ = [C[i] + (Q[:, :1] * np.cos(a) + Q[:, 2:] * np.sin(a)).T * w * r[i] for i in range(3)]; vv, tt = [], []; tip = p + d * L_ + Q[:, 0] * w * .3
    for i in range(2):
        for j in range(seg): g = (j + 1) % seg; vv += [R_[i][j], R_[i][g], R_[i + 1][g], R_[i][j], R_[i + 1][g], R_[i + 1][j]]; tt += [t[i], t[i], t[i + 1], t[i], t[i + 1], t[i + 1]]
    for j in range(seg): vv += [R_[2][j], R_[2][(j + 1) % seg], tip]; tt += [.8, .8, 1.]
    facet(vv, tt, [0.] * len(tt), pal_, bone, p + d * L_ * .4)
jo = rimring(GAP)[0]; jc = jo.mean(0); jd = unit(V(1, 0, 0) * np.sin(np.radians(GAP)) + CU * np.cos(np.radians(GAP))); jt = np.cross(CF, jd)
for i in range(22):                                                                                                                  # the join: new clear ice that has grown across the break
    a = i * 2.4; r = .074 + rj(.014); q = jc + (jd * np.cos(a) + CF * np.sin(a)) * r + jt * rj(.040); crystal(q - (q - jc) * .5, unit(q - jc) + jt * rj(.8), K.r.uniform(.050, .080), K.r.uniform(.014, .022), 'join', 'chest')
for i in range(9): a = lerp(-1.1, 1.1, i / 8); q = jc + (jd * np.cos(a) + CF * np.sin(a)) * .070 + jt * rj(.014); d = jd * np.cos(a) + CF * np.sin(a); hank(q, d + V(0, -.55, 0) + jt * rj(.3), unit(jt * rj(1.) + d * .2 + V(0, .3, .5)), K.r.uniform(.13, .19), .019, 'chest', 'hair', .12, i * 2., .04, .75, .55, False, 7, soft=0.)      # and the tuft of fur caught in it
# ================= the scar: frost has grown along it, the same ice as in the join
SCAR = catmull([h(*q) for q in ((.036, .150, .060), (.056, .100, .105), (.084, .036, .135), (.106, -.010, .110), (.126, -.052, .075), (.138, -.088, .030))], 40)
for i in list(range(1, 13)) + list(range(23, 39)):
    o = SCAR[i]; dn = unit(V(.62, .10 if i < 14 else -.05, .72)); p, n = K.hit(o - dn * .09, dn, .25); w = .0055 * np.sin(np.pi * np.clip((i - .5) / 39, .08, .92)) ** .5
    for q in (0, 1): crystal(p - n * .004 + V(rj(.004), rj(.004), 0), n + V(rj(.7), rj(.7), 0), K.r.uniform(.010, .020), w * K.r.uniform(.7, 1.2), 'join', 'head', 4)
# ================= long hair, only where a polar bear has it: cheeks, throat, belly, behind the forelegs, breeches, feet
for r_, (t, L_, w) in enumerate(((.50, .21, .030), (.64, .19, .027))):                                                                # only the throat; cheeks and neck stay smooth
    for i in range(9):
        a = lerp(2.05, np.pi, (i + .5 * (r_ % 2)) / 8.5)
        if a > np.pi: continue
        p, T, n = K.aim(K.nline, t, a, .8); mir = np.sin(a) > .05; hank(p, -T + V(0, -.55, 0) + n * .10, n, L_ * np.interp(a, [2.0, 3.14], [.75, 1.15]) * K.r.uniform(.90, 1.10), w, 'neck', 'hair', .05, a * 5 + r_, .06, .55, .26, mir, 6)
for i in range(7): z = lerp(.245, .020, i / 6); p, n = K.hit(h(0, -.10, z), V(.42, -1, 0), .4); hank(p, V(.10, -.8, -.55), n, .060 + .008 * i, .017, 'jaw', 'breath' if i < 4 else 'hair', .05, i, .06, .6, .36, True, 6)       # his breath has frozen in the beard
for r_, (y0, L0, w) in enumerate(((.58, .17, .034), (.66, .17, .034), (.73, .16, .032))):
    for i in range(16): z = lerp(.18, -.30, (i + .5 * (r_ % 2)) / 15.5) + rj(.008); p, n = K.hit(V(0, y0 + rj(.018), z), V(1, -.42, 0), .8); hank(p, V(.05, -1, -.60), n, L0 * K.r.uniform(.80, 1.15) * (1. - .25 * (r_ == 2)), w * K.r.uniform(.85, 1.1), bone_at(z), 'hair', .06, i * 1.2, .03, .7, .22, True, 6)
for i in range(12): z = lerp(.30, -.34, i / 11); p, n = K.hit(V(0, .80, z), V(.12 + .05 * (i % 2), -1, 0), .8); hank(p, V(.08, -1, -.45), n, .17 * K.r.uniform(.8, 1.15), .040, bone_at(z), 'wet', .05, i * 1.7, .03, .9, .24, True, 6)
for r_, (a0, a1, t, L_, arc_) in enumerate(((0, 1, .80, .19, 1.0), (1, 2, .02, .19, 1.2), (1, 2, .30, .18, 1.3), (1, 2, .58, .16, 1.5), (1, 2, .86, .12, 1.8))):          # behind the forelegs: long, and still frozen from the swim
    for i in range(9): a = np.pi + lerp(-arc_, arc_, (i + .5 * (r_ % 2)) / 8.5) + rj(.05); p, n = K.hit(lerp(FR[a0], FR[a1], t) + V(0, rj(.014), 0), V(np.sin(a), 0, np.cos(a)), .4); hank(p, V(np.sin(a) * .25, -1, np.cos(a) * .45), n, min(L_ * K.r.uniform(.82, 1.15) * np.interp(abs(a - np.pi), [0, arc_], [1.1, .7]), p[1] - .02), .030 - .002 * r_, 'faR' if a0 == 0 else 'fbR', 'hair' if r_ < 3 else 'wet', .05, i * 1.4 + r_, .04, .8, .24, True, 6)
for r_, (a0, a1, t, L_, arc_) in enumerate(((1, 2, .30, .15, 1.1), (1, 2, .60, .14, 1.3), (1, 2, .88, .11, 1.6))):                                                                         # and a little above the heels
    for i in range(9): a = np.pi + lerp(-arc_, arc_, (i + .5 * (r_ % 2)) / 8.5) + rj(.05); p, n = K.hit(lerp(BK[a0], BK[a1], t) + V(0, rj(.012), 0), V(np.sin(a), 0, np.cos(a)), .5); hank(p, V(np.sin(a) * .25, -1, np.cos(a) * .45), n, min(L_ * K.r.uniform(.82, 1.15) * np.interp(abs(a - np.pi), [0, arc_], [1.1, .7]), p[1] - .02), .029 - .002 * r_, 'bbR', 'hair' if r_ < 2 else 'wet', .05, i * 1.4 + r_, .04, .8, .24, True, 6)
for J, bn in ((FR, 'fcR'), (BK, 'bcR')):                                                                                            # hair over the feet, between the toes
    for i in range(14): a = (i + .5) / 14 * 6.283; p, n = K.hit(lerp(J[2], J[3], .55), V(np.sin(a), 0, np.cos(a)), .3); hank(p, V(np.sin(a) * .5, -1, np.cos(a) * .6), n, .090 * K.r.uniform(.85, 1.12), .027, bn, 'wet' if np.cos(a) < .3 else 'hair', .04, i * 1.3, .06, .5, .24, True, 5)
for i in range(9): a = lerp(0, np.pi, i / 8); p, n = K.hit(lerp(TAIL[0], TAIL[2], .74), V(np.sin(a), np.cos(a) * .5, -abs(np.cos(a)) * .8 - .2), .4); hank(p, V(np.sin(a) * .1, -.9, -.4), n, .12, .024, 'tail1', 'hair', .05, i, .04, .6, .24, np.sin(a) > .05, 6)
# ================= paint
EY = K.dec[0]
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; Q = np.c_[x, y, z]; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .76); c = furcol(P, N); hd = np.linalg.norm(P - HC, axis=1) < .52
    sf = lambda p: np.where(np.linalg.norm(p - HC, axis=1) < .34, .017, np.where(p[:, 1] < .60, .027, .036))
    def fl(p, n_):
        nk = smooth(.45, .75, p[:, 2])[:, None]; leg = smooth(.62, .45, p[:, 1])[:, None]; f_ = np.c_[p[:, 0] * .3, np.full(len(p), -.25), np.full(len(p), -1.)] * (1 - leg) + np.c_[p[:, 0] * 0, np.full(len(p), -1.), np.full(len(p), -.15)] * leg; r_ = (p - h(0, -.03, .42)) * V(1.2, .8, 1.); return unit3(f_ * (1 - nk) + r_ / (np.linalg.norm(r_, axis=1, keepdims=True) + 1e-6) * nk)
    hh, rr, sh = fur(s, P, N, sf, fl, None, .055, 5, 5.0); c = c * (1 + .13 * (rr - .5))[:, None]; c = mix(c, c * X_('#b9bfce'), sh * .42); hm += hh
    F = hd & (z > -.02) & (P[:, 1] > .5); mz = F * smooth(.12, .24, z); c = mix(c, mix(X_('#e9e2d6'), X_('#b9bcc6'), smooth(-.02, -.10, y)), mz * .55); hm *= 1 - .75 * mz                                                                       # short fur on the muzzle, grey towards the lips
    c = mix(c, c * X_('#c9d3e6'), F * smooth(.040, .012, x) * smooth(.02, .06, y) * smooth(.26, .16, z) * .5)
    d = np.c_[np.abs(P[:, 0]), P[:, 1:]] - EY['o']; u, v = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; near = (np.linalg.norm(d, axis=1) < EY['z'] * 3.6) & hd; r = np.hypot(u * .80, v + .06)
    c = mix(c, X_('#9c9aa6'), smooth(2.5, 1.2, r) * near * .60); c = mix(c, INK, smooth(1.06, .92, np.hypot(u * .92, (v + .13) * 1.60)) * near);                           # black lids, a soft shadow in the socket
    nose = smooth(1.06, .96, np.linalg.norm((Q - V(0, .000, .356)) / V(.0520, .0365, .0350), axis=1)) * hd; nl = smooth(.0045, .0020, x) * smooth(-.076, -.066, y) * smooth(-.012, -.024, y) * smooth(.30, .33, z) * hd; ly = lipy(x); lip = smooth(.0090, .0055, np.abs(y - ly + .0005)) * smooth(.090, .115, z) * hd
    dk = np.clip(nose + nl + lip, 0, 1); c = mix(c, INK, dk * .96); ro = lerp(ro, .34, dk); hm = hm * (1 - dk) + nose * .0010 * noise3(P, 160., 2)
    fz = nose * smooth(.55, .85, N[:, 1]) * smooth(.48, .62, noise3(P, 60., 3)); c = mix(c, X_('#dfeaf5'), fz * .5)                                                                                                                         # rime on the nose
    er = hd * smooth(1.05, .75, np.linalg.norm((Q - V(.145, .144, -.068)) / V(.034, .038, .026), axis=1)) * smooth(-.2, .2, N[:, 2]); c = mix(c, X_('#5f5c66'), er * .85)
    D, J = cKDTree(SCAR).query(P, workers=-1); jg = .0050 * (noise3(P, 60., 2) - .5) * 2; t_ = J / 39.; w_ = .0150 * np.sin(np.pi * np.clip(t_, .04, .96)) ** .55; sc = smooth(w_ * 1.75, w_ * 1.15, D + jg) * (P[:, 0] > 0); in_ = smooth(w_ * .85, w_ * .45, D + jg) * (P[:, 0] > 0); c = mix(c, X_('#47638f'), sc * .85); c = mix(c, X_('#d5f3ff'), in_); em += X_(GLOW) * (in_ * .22)[:, None]; hm = hm * (1 - sc) - .004 * sc + .003 * in_; ro = lerp(ro, .3, in_)          # the scar: only on one side
    ft = smooth(.055, .015, P[:, 1]) * ~hd; c = mix(c, X_('#5b6480'), ft * .7)
    return c, hm, ro, em
K.coat('#f3efe4', '#f3efe4', '#a9bcd6')
# ================= pose: head low, one heavy forepaw put down in front of him, eyes on you
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the foot dz along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(neck=[.20, .12, 0], head=[-.16, .20, .05])
step(FR, 'fR', .17); step(FR, 'fL', -.13); step(BK, 'bR', -.12); step(BK, 'bL', .13)
dense_unwrap([(2.4, lambda c: (c[:, 2] > 1.12) & (np.linalg.norm(c - HC, axis=1) < .52)), (1.25, lambda c: (c[:, 2] > .52)), (1.1, lambda c: c[:, 1] < .22)])
K.save(tris=40000, head_tex=1.)
