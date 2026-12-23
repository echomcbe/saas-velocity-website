"""ICE 2. Mammoth. MORAINOTH, the Slow Glacier.
ONE IDEA: a glacier that got up and walked. Old, heavy, kind; it carries what the cold has taken and brings it back.
Why he is ice: he roamed the Ice Age steppe. Every part comes from there:
  * the real mammoth line: a high domed head, a dip at the neck, high shoulders and a back that falls to a low rump. The glacier lies on it and flows down the same slope.
  * the glacier is a real one in small: curved rows of ice blocks with blue crevasses between them, snow on top, and down the middle a MORAINE, the dark line of stones every glacier carries. It ends in an icefall whose icicles run over into his wool.
  * floor-length wool in three heavy layers of locks (real mammoths had metre-long skirts), frozen clear at the tips.
  * tusks of old blue ice that go down, out, forward and cross: HIS RING. He sweeps snow aside with it, his trunk hangs right through it. Snow lies where it would really lie on them.
SHAPE MOTIF: the hanging drop, wide above and pointed below (dome, trunk, locks, icicles) under a soft cap of snow (dome, blocks, tusks).
FLOW: everything falls: from the summit at the shoulder down the back, over the flank, to the floor. COLOUR: dark blue-brown wool / snow white / glacier blue, the only thing that glows, deep in the crevasses."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import fsolve
import kit as kit_
GLOW = '#6fc4f0'
X_ = hexc
SOFTV = []
def soft_normals(v, f, _n=kit_.normals):
    """The roots of the locks are lit like the body under them, so the wool starts in the coat instead of sitting on it."""
    n = _n(v, f)
    if SOFTV:
        q = np.vstack(SOFTV); d, j = cKDTree(q[:, :3]).query(v, workers=-1); m = d < 1e-7; g = grads(K.base, v[m]); w = (q[j[m], 3] * smooth(-.4, .3, (g * n[m]).sum(1)))[:, None]; q_ = g * w + n[m] * (1 - w); n[m] = q_ / (np.linalg.norm(q_, axis=1, keepdims=True) + 1e-9)
    return n
kit_.normals = soft_normals
WOOL0, WOOL1, WOOL2, BROWN, FROST, SNOW, SNOWB, DEEP, MIDB, CLEAR = [X_(q) for q in ('#1d2236', '#333a54', '#4a5270', '#6d5340', '#c9dff0', '#fbfdff', '#c3d6ec', '#0d4f9e', '#3f9fdc', '#cdefff')]
def dense_unwrap(groups):
    """Texture density by region. groups: (scale, test of the triangle centre), first hit counts. The library enlarges the head with one hard cut, which smears every triangle that crosses it; here each region is cut free and enlarged as a whole, so nothing is stretched. Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
class Glacier(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t)
        if k == 'wool':      # x: 0..1 across the lock, t: root to tip
            u = x * 2 - 1; cell = noise3(P * V(7., 1.1, 7.), 1., 2); st_ = (.5 + .5 * np.cos(u * 9.4 + 1.2 * np.sin(t * 5.))) ** .8; fine = noise3(np.c_[P[:, 0] * 60 + P[:, 2] * 60, P[:, 1] * 5, P[:, 2] * 60], 1., 2); c = mix(WOOL0 * np.ones((n, 3)), WOOL1, smooth(.0, .30, t)); c = mix(c, BROWN, smooth(.46, .68, cell + .06 * t) * .62); c = mix(c, WOOL2, .35 * st_ * smooth(.1, .5, t))
            c = c * (.40 + .62 * st_ + .85 * (fine - .5) + .16 * smooth(1., .55, np.abs(u)))[:, None]; fr = p['frost']; a, b = p['ice']
            if fr: c = mix(c, SNOW, smooth(fr + .10, fr - .10, t + .16 * (noise3(P, 24., 2) - .5) + .05 * st_))
            c = mix(c, mix(X_('#3f3e52'), X_('#d3dfee'), smooth(.22, 1., t)) * (.80 + .22 * st_)[:, None], .92 * p.get('pale', 0.)); i_ = smooth(a, b, t + .10 * (st_ - .5) + .10 * (fine - .5)); fz = smooth(a - .22, a + .06, t + .22 * (fine - .5)) * (1 - i_); c = mix(c, FROST, fz * .55); ic = mix(mix(MIDB, CLEAR, smooth(b - .1, 1., t)), SNOW, .35 * smooth(.6, 1., np.abs(u))); c = mix(c, ic, i_ * .92)
            return c, .0050 * st_ + .0040 * (fine - .5), .72 - .45 * i_, c * (i_ * .06)[:, None]
        if k == 'ice':
            f = N @ unit(V(.45, .65, .60)); c = ramp(p['c'], np.clip(t + .10 * f, 0, 1)) * (1 + .38 * f)[:, None]; c = mix(c, X_('#e8f8ff'), .75 * smooth(.72, .98, x)); return c, 0 * t, np.full(n, .18), c * (p['glow'] * (1 - .6 * x))[:, None]
        if k == 'wall':      # the cut side of a block: year layers, darker and glowing towards the bottom of the crevasse
            la = noise3(np.c_[P[:, 0] * 1.5, P[:, 1] * 26, P[:, 2] * 1.5], 1., 3); f = N @ unit(V(.5, .5, .7)); c = ramp(['#0a3f8c', '#1a6fc2', '#4eaee6', '#a9def6'], np.clip(t * .95 + .30 * (la - .5), 0, 1)) * (1 + .34 * f)[:, None]; c = mix(c, X_('#e3f6ff'), .55 * smooth(.90, 1., x) * smooth(.1, .5, t)); sn = smooth(.27, .40, N[:, 1] + .34 * (noise3(P, 11., 3) - .5) + .12 * t) * smooth(.12, .35, t); dirt = smooth(.64, .70, la) * smooth(.95, .6, t); c = mix(c, X_('#4d5f7c'), dirt * .30); c = mix(c, SNOW, sn); g = smooth(.75, .0, t) * (1 - sn); return c, .002 * la + .004 * sn, .22 + .5 * sn, X_('#1f8fe8') * (g * .42)[:, None]
        if k == 'snow':
            b = noise3(P, 9., 3); c = mix(SNOWB * np.ones((n, 3)), SNOW, smooth(-.35, .45, N[:, 1] + .5 * (b - .5))); m = moraine(P); c = mix(c, X_('#4b4a58'), m * .88); return c, .004 * (b - .5) + .003 * m * noise3(P, 90., 2), np.full(n, .8), 0 * c
        if k == 'tusk':
            C = TK[0] if P[:, 0].mean() * 0 == 0 else TK[0]; up = N[:, 1]; ln = noise3(np.c_[x * 7, t * 2.2, P[:, 0] * 0], 1., 3); f = N @ unit(V(.45, .65, .60)); c = ramp(['#c3e0f1', '#74b6e4', '#3f93d6', '#2a7fcb', '#4fb0e6', '#a8e2f8', '#eefbff'], t); gr = noise3(np.c_[x * 34, t * 1.6, P[:, 0] * 0 + 5], 1., 2) - .5; c = c * (1 + .34 * f + .50 * (ln - .5) + .55 * gr)[:, None]
            W_ = P + .03 * (noise3(P, 9., 2) - .5)[:, None]; cr, r2, _ = cracks(W_, .17, 7, .5, .035); cr = cr * smooth(.42, .62, noise3(P, 5., 2)) * smooth(.06, .16, t); c = c * (1 + .22 * (r2 - .5))[:, None]; c = mix(c, X_('#e4f7ff'), cr * .75); yr = (.5 + .5 * np.cos(t * 6.283 * 26 + 3. * (ln - .5))) ** 3; c = c * (1 - .17 * yr * smooth(.9, .5, t))[:, None]; sn = .82 * smooth(.64, .90, up + .30 * (noise3(P, 12., 2) - .5)) * smooth(.10, .20, t) * smooth(.90, .76, t); c = mix(c, SNOW, sn); return c, .006 * sn - .0022 * yr, .20 + .6 * sn, c * (.10 * (1 - sn) * smooth(.05, .3, t))[:, None]
        if k == 'rock': b = noise3(P, 40., 3); c = mix(X_('#2f3040'), X_('#6a6672'), smooth(.3, .7, b)) * (1 + .35 * N[:, 1])[:, None]; c = mix(c, SNOW, smooth(.72, .92, N[:, 1] + .3 * (b - .5)) * .8); return c, .002 * b, np.full(n, .85), 0 * c
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Glacier('ice_02'); b = K.b; B = b.bone
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
pal('wool', 'wool', frost=0., ice=(.74, .90)); pal('woollow', 'wool', frost=0., ice=(.52, .74)); pal('woolsnow', 'wool', frost=.24, ice=(.86, 1.0)); pal('wooldry', 'wool', frost=0., ice=(.92, 1.06)); pal('ice', 'ice', ['#eaf6fc', '#8fcdf0', '#4aa7e2', '#c2ecfb', '#f2fcff'], .08); pal('wall', 'wall'); pal('snow', 'snow'); pal('tusk', 'tusk'); pal('rock', 'rock'); pal('brow', 'wool', frost=0., ice=(1.3, 1.5)); K.pals['brow']['pale'] = 1.; K.pal('nail', ['#3e465c', '#9aa8bb']); pal('lash', 'lash', ['#15131d', '#5a6078', '#eef6fc'])
rj = lambda a: K.r.uniform(-a, a)
# ================= body: dome, dip, summit, long slope down to the rump
H = K.H = 1.; K.S, K.L, K.G, K.leg = 1.5, .5, .2, 1.; HC = K.hc = V(0, 1.36, .98); NK = [V(0, 1.18, .50), V(0, 1.27, .74)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(*q) for q in ((0, 1.00, -.84), (0, .90, -.93), (0, .74, -.985), (0, .56, -1.00), (0, .42, -.98))]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .88, -.50]); B('spine', 'hips', [0, .98, -.10]); B('chest', 'spine', [0, 1.06, .28]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.10, -.18)); B('jaw', 'head', HC + V(0, -.22, .02))
for i in range(4): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TAIL[i])
FR = [V(.215, .98, .36), V(.255, .60, .29), V(.250, .30, .35), V(.250, .085, .37)]; BK = [V(.180, .86, -.50), V(.250, .54, -.40), V(.245, .27, -.54), V(.245, .085, -.51)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, 1.02, .30], [.345, .430, .370], .10); b.ell('chest', [0, 1.33, .17], [.205, .235, .270], .16); b.cap('spine', [0, 1.04, .12], [0, .92, -.42], .345, .310, .14); b.ell('spine', [0, .80, -.08], [.330, .280, .420], .12); b.ell('hips', [0, .85, -.52], [.310, .345, .330], .12); b.ell('hips', [0, 1.02, -.66], [.200, .175, .200], .12)
b.chain(['chest', 'neck', 'neck'], [V(0, 1.12, .34), NK[0], NK[1], HC + V(0, -.02, -.12)], (.31, .270, .245, .225), .12)
def pillar(n, J, r):
    """A leg like a pillar: heavy above, clear joint, narrower shin, round flat foot that spreads under the weight."""
    b.cap(n + 'aR', J[0], J[1], r[0], r[1], .08); b.ell(n + 'aR', lerp(J[0], J[1], .40) + V(.012, 0, -.02), [r[0] * .98, .26, r[0] * 1.22], .06, align(J[1] - J[0])); b.ell(n + 'bR', J[1] + V(0, 0, .02 if n == 'f' else .03), [r[1] * 1.02, .085, r[1] * 1.05], .04); b.cap(n + 'bR', J[1], J[2], r[1] * .95, r[2], .05); b.cap(n + 'cR', J[2], J[3], r[2], r[2] * 1.10, .05)
    f = V(J[3][0], .055, J[3][2] + .012); b.ell(n + 'cR', f, [r[2] * 1.32, .062, r[2] * 1.40], .035); b.ell(n + 'cR', f + V(0, .045, .02), [r[2] * 1.18, .075, r[2] * 1.22], .03)
    for a in (-62, -22, 18, 56): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); K.ball(f + d * V(r[2] * 1.27, 0, r[2] * 1.35) + V(0, -.008, 0), .034, 'nail', n + 'cR', True, (1.05, 1.0, .55), rot(0, a))
pillar('f', FR, (.175, .130, .105)); pillar('b', BK, (.190, .130, .104)); b.cap('hips', [0, .98, -.72], TAIL[0], .12, .075, .08); b.chain([f'tail{i}' for i in range(4)], TAIL, (.070, .055, .042, .034, .024), .04)
# ================= head: a tall dome, heavy brow, tusk sockets, a trunk with weight
c, e = K._c, K._e; h = K.h; K.nz = .40
e('head', (0, .010, -.030), (.215, .225, .240), .06); e('head', (0, .240, -.070), (.150, .205, .165), .10); e('head', (0, .395, -.080), (.085, .075, .090), .07)                # skull, dome, peak
e('head', (0, .075, .135), (.125, .135, .095), .08); e('head', (.150, -.100, .040), (.090, .165, .145), .07)                                                                       # forehead, long cheek
c('head', (.060, .078, .218), (.178, .052, .128), .030, .030, .040); c('head', (.150, -.052, .172), (.196, -.020, .080), .026, .030, .040)                                            # brow, cheekbone
c('head', (.088, -.085, .170), (.150, -.262, .262), .092, .078, .06)                                                                                                          # sockets of the tusks
e('jaw', (0, -.290, .070), (.088, .105, .120), .06); e('jaw', (0, -.360, .150), (.044, .046, .080), .04)
TRK = [(0, .010, .205), (0, -.150, .325), (0, -.370, .400), (0, -.610, .420), (0, -.820, .470), (0, -.955, .600), (0, -.955, .770), (0, -.845, .885), (0, -.700, .900), (0, -.610, .825)]; TRR = (.128, .132, .114, .098, .086, .077, .068, .059, .051, .045)
TP = catmull([h(*q) for q in TRK], 43); TRAD = np.interp(np.linspace(0, 1, 43), np.linspace(0, 1, 10), TRR); NT = 7
for i in range(NT): B(f'trunk{i}', 'head' if i == 0 else f'trunk{i-1}', TP[i * 6])
for i in range(42): T = unit(TP[i + 1] - TP[i]); u = unit(V(0, 0, 1) - T * T[2]) if abs(T[2]) < .9 else unit(V(0, 1, 0) - T * T[1]); b.slab(f'trunk{min(NT - 1, i // 6)}', TP[i], TP[i + 1], TRAD[i], TRAD[i + 1], u, .90, .03)
tt_ = unit(TP[-1] - TP[-3]); fr_ = unit(np.cross(V(1, 0, 0), tt_)); b.ell(f'trunk{NT-1}', TP[-1] + tt_ * .030 - fr_ * .020, [.020, .036, .015], .018, align(tt_)); b.ell(f'trunk{NT-1}', TP[-1] + tt_ * .022 + fr_ * .024, [.024, .026, .014], .018, align(tt_)); b.cut(f'trunk{NT-1}', TP[-1] + tt_ * .036, [.024, .026, .018], .010, align(tt_))
ER = rot(-8, 38, -14); b.slab('head', h(.200, .075, -.050), h(.290, -.095, -.105), .092, .080, ER @ V(0, 0, 1), .20, .030); b.cut('head', h(.262, -.012, -.050), [.056, .086, .020], .012, ER)          # small ears, close to the head: they must not freeze
# eye: small, wise, a heavy lid half over it, a soft bag below
AT, LK = (.158, .012, .186), unit(V(.62, -.02, .78)); a_ = np.array(AT); yw = 38
b.cut('head', h(*(a_ + LK * .026)), [.060, .042, .034], .034, rot(0, yw, 6)); b.ell('head', h(*(a_ - LK * .040)), [.054, .048, .048], .012, rot(0, yw, 0))
EYES['elder'] = [(-1.16, -.36), (-.66, -.06), (-.02, .07), (.60, .00), (1.20, -.32), (.68, -.56), (.02, -.68), (-.66, -.60)]
K.look('elder', at=AT, look=tuple(LK), size=.060, top='#2c1409', low='#96602c', tilt=-3, lid=0, pupil='#0a0608', lash='#0d0c16', slit=.54, tall=.54, iris=(-.02, -.20, .60), glow=.05, white='#241b24')
def lid(rng, off, r, d_, k, q0=0, q1=4):
    """Rolls of skin that follow the outline of the eye: the heavy upper lid, the crease above it, the bag below."""
    q = K.dec[0]; p = catmull([(*EYES['elder'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.10 + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .45 * abs(i - 4) / 4), r * (1 - .45 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .34, .0190, .004, .016); lid((0, 7, 6, 5, 4), -.30, .0090, -.004, .012); lid((0, 7, 6, 5, 4), -.85, .0080, -.010, .014)
K.nline = catmull([V(0, 1.14, .36), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, 1.06, .10), V(0, .92, -.45), TAIL[0]], 60)
# the bed of the glacier: a thick shield of ice that follows the back
AX = lambda z: V(0, np.interp(z, [-.90, -.5, 0, .3, .55], [.86, .86, .96, 1.08, 1.16]), z); AM = lambda z: np.interp(z, [-.92, -.75, -.3, .25, .50, .62], [30, 58, 72, 76, 62, 30])
for p0, p1 in (((.070, .100, .200), (.116, .112, .186)), ((.116, .112, .186), (.164, .094, .138)), ((.164, .094, .138), (.200, .052, .078))): b.cap('head', h(*p0), h(*p1), .022, .022, .030)      # bone of the brow, so that the shaggy hair lies on something
K.freeze()
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def hank(p, d, n, L_, w, bone, pal_, sway=.0, ph=0., lift=.05, grav=.9, th=.34, mirror=True, m=9, soft=.9, W_=(.72, 1., .94, .64, .32, .0)):
    """One heavy lock of wool: three strands side by side, wide at the root, hanging to a point."""
    p = np.asarray(p, float); n = unit(np.asarray(n, float)); d = unit(V(*d)); C = [p - n * .022 - d * .02]; t = np.linspace(0, 1, m); q0 = unit(np.cross(d, n))
    for i in range(1, m): g = unit(lerp(d, V(0, -1, 0), smooth(0, .55, t[i]) * grav)); C.append(C[-1] + g * L_ / (m - 1))
    C = np.array(C) + n * (lift * L_ * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) ** .8)[:, None] + q0 * (sway * L_ * np.sin(ph + t * 3.6) * t ** .8)[:, None]; C[:, 1] = np.maximum(C[:, 1], .012); T = unit3(np.gradient(C, axis=0)); R = np.interp(t, [0, .14, .38, .70, .90, 1.], W_) * w
    X = np.array([-1, -.64, -.32, 0, .32, .64, 1.]); Y = np.array([0, .66, .46, 1., .46, .66, 0]); v, tt, xx, so = [], [], [], []
    for i in range(m - 1):
        nn = unit(n - T[i] * np.dot(n, T[i])); q = np.cross(T[i], nn)
        for x_, y_ in zip(X, Y): v.append(C[i] + q * x_ * R[i] + nn * y_ * R[i] * th); xx.append(x_ * .5 + .5)
        for x_, y_ in ((-1, 0), (0, -.25), (1, 0)): v.append(C[i] + q * x_ * R[i] + nn * (y_ * R[i] * th - 2e-5)); xx.append(.10)
        tt += [t[i]] * 10; so += [soft * smooth(.42, .02, t[i])] * 10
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
def icicle(p, d, L_, w, bone, mirror=False, seg=6):
    d = unit(V(*d)); Q = align(d); a = np.arange(seg) / seg * 6.283; t = np.array([0, .12, .45, .75, 1.]); R = np.array([.9, 1., .60, .30, .0]) * w; C = np.asarray(p, float) + d * (t * L_)[:, None]; v = np.concatenate([C[i] + (Q[:, :1] * np.cos(a) + Q[:, 2:] * np.sin(a)).T * R[i] for i in range(5)]); f = [q for i in range(4) for j in range(seg) for q in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])]
    f = np.array(f); g = v[f[0]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), g.mean(0) - C[0]) > 0 else f[:, ::-1]; add(v, f, np.repeat(t, seg), np.zeros(5 * seg), 'ice', bone, mirror)
bone_at = lambda z: 'chest' if z > .12 else 'spine' if z > -.32 else 'hips'
# ================= HIS RING: tusks of old ice. Down, out, forward, and across each other
TUSK = [(.150, -.250, .235), (.262, -.372, .330), (.450, -.545, .455), (.580, -.745, .650), (.560, -.900, .890), (.400, -.965, 1.090), (.170, -.910, 1.180), (-.050, -.770, 1.170), (-.185, -.600, 1.100)]; TK = [catmull([h(*q) for q in TUSK], 120)]
for sg, dy, L in ((1, 0, 9), (-1, -.075, 9)):
    pts = [h(*(np.array(q) * V(sg, 1, 1) + V(0, dy * smooth(3, 7, i), .03 * (sg < 0) * smooth(3, 7, i)))) for i, q in enumerate(TUSK)]; v, f, t = sweep(pts, np.array([.074, .078, .077, .074, .068, .058, .045, .028, .003]), n=52, seg=14, up=(0, 1, .2)); xx = np.r_[np.tile(np.arange(14) / 14, 52), 0]; g = v[f[0]]; add(v, f, t, xx, 'tusk', 'head')
    for r_, (R_, m_, L_, w_) in enumerate(((.082, 13, .150, .021), (.098, 14, .125, .020))):                                                             # wool pushed up round the root of each tusk
        ax = unit(h(*TUSK[1]) - h(*TUSK[0])) * V(sg, 1, 1); Q = align(ax); o = h(*(np.array(TUSK[0]) * V(sg, 1, 1)))
        for i in range(m_): a = (i + .5 * r_) / m_ * 6.283; d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); hank(o + d * R_ + ax * (.035 - .035 * r_), ax + d * .22, d, L_ * K.r.uniform(.85, 1.15), w_, 'head', 'woolsnow' if r_ else 'wooldry', .05, i, .16, .35, mirror=False, m=6)
# ================= the glacier on his back
def moraine(P): x0 = .030 * np.sin(P[:, 2] * 7.) + .02 * np.sin(P[:, 2] * 17.); return smooth(.050, .022, np.abs(P[:, 0] - x0) + .035 * (noise3(P, 30., 2) - .5)) * smooth(-.95, -.85, P[:, 2]) * (P[:, 2] < .60) * smooth(1.0, 1.05, P[:, 1] + .2 * (P[:, 2] < -.4))
def skinpt(z, a): r = np.radians(a * AM(z)); return K.hit(AX(z), V(np.sin(r), np.cos(r), 0), .7)
ROWS = [(.570, .425, (-1, -.24, .44, 1), 'low'), (.425, .250, (-1, -.55, .02, .60, 1), 'peak'), (.250, .040, (-1, -.62, -.16, .52, 1), 'peak'), (.040, -.090, (-1, -.30, .38, 1), 'block'), (-.090, -.250, (-1, -.62, .20, 1), 'block'), (-.250, -.330, (-1, -.05, .66, 1), 'block'), (-.330, -.520, (-1, -.48, .34, 1), 'field'), (-.520, -.600, (-1, .58, 1), 'field'), (-.600, -.770, (-1, -.22, 1), 'field'), (-.770, -.870, (-1, .34, 1), 'field')]
arc = lambda i, a: -.080 * (1 - a * a) + .014 * np.sin(a * 5 + i * 2.1)                       # ice moves fastest in the middle, so every crevasse bows down the valley
STONES = []
for i, (z0, z1, ae, kind) in enumerate(ROWS):
    for j in range(len(ae) - 1):
        a0, a1 = ae[j], ae[j + 1]; s0, s1 = (0 if j == 0 else rj(.06)), (0 if j == len(ae) - 2 else rj(.06)); gz, ga = K.r.choice([.05, .10, .19]), K.r.choice([.018, .035, .055])
        ed = [(z0, a) for a in (lerp(a0, a1, .10), lerp(a0, a1, .5), lerp(a0, a1, .90))] + [(lerp(z0, z1, .5), a1)] + [(z1, a) for a in (lerp(a0 + s0, a1 + s1, .90), lerp(a0 + s0, a1 + s1, .5), lerp(a0 + s0, a1 + s1, .10))] + [(lerp(z0, z1, .5), a0)]
        row = lambda z: i if abs(z - z0) < 1e-6 else i + 1
        pz = np.array([(z + arc(row(z), a) if abs(z - lerp(z0, z1, .5)) > 1e-6 else z + (arc(i, a) + arc(i + 1, a)) / 2, a) for z, a in ed]); ctr = pz.mean(0); pz = ctr + (pz - ctr) * V(1 - gz * (.16 / (z0 - z1)) ** .5, 1 - ga / (a1 - a0) * 1.2); m_ = len(pz); pc, nc = skinpt(*ctr); bn = bone_at(ctr[0]); side_ = abs(ctr[1])
        hz = np.interp(ctr[0], [-.90, -.70, -.40, -.10, .10, .26, .40, .52], [.030, .045, .070, .125, .270, .310, .120, .060]); cf = np.interp(side_, [0, .35, .80], [1., .84, .40]); ht = hz * cf * K.r.uniform(.72, 1.30); up = unit(nc * .40 + V(0, .85, -.04)); P0 = np.array([skinpt(*s_)[0] for s_ in pz]); tilt = V(0, 0, K.r.uniform(.05, .25)) + V(-np.sign(ctr[1]) * K.r.uniform(.05, .25) * side_, 0, 0)
        rg = lambda s_, y_, jt=0., off=V(0, 0, 0): np.array([pc + (p_ - pc) * s_ * (1 + rj(jt)) + off + up * (y_ * ht + np.dot((p_ - pc), tilt) * y_) for p_ in P0]); mid = pc + up * ht * .35; vv, tt, xx = [], [], []; peak = kind == 'peak' and side_ < .72
        if peak: ax_ = V(rj(.03), 0, rj(.03) - .02); R_ = [rg(1., 0.) - up * .035, rg(.90, .36, .06, ax_ * .3), rg(.62, .62, .14, ax_ * .8), rg(.34, .90, .22, ax_ * 1.6)]; tv = (0., .38, .70, .90); apex = R_[3].mean(0) + up * ht * .22 + V(rj(.02), 0, .03)
        else: R_ = [rg(1., 0.) - up * .035, rg(.965, .52, .02), rg(.925, 1.)]; tv = (0., .55, 1.)
        for k0 in range(len(R_) - 1):
            ra, rb = R_[k0], R_[k0 + 1]
            for k_ in range(m_): l_ = (k_ + 1) % m_; vv += [ra[k_], ra[l_], rb[l_], ra[k_], rb[l_], rb[k_]]; ta, tb = tv[k0], tv[k0 + 1]; tt += [ta, ta, tb, ta, tb, tb]; e0, e1 = 1. * (k_ in (0, 2, 4, 6)), 1. * (l_ in (0, 2, 4, 6)); xx += [e0, e1, e1, e0, e1, e0]
        if peak:
            for k_ in range(m_): vv += [R_[3][k_], R_[3][(k_ + 1) % m_], apex]; tt += [.93, .93, 1.]; xx += [1., 1., 1.]
            facet(vv, tt, xx, 'wall', bn, mid); continue
        facet(vv, tt, xx, 'wall', bn, mid); r2 = R_[-1]; o = r2.mean(0); s0_ = np.linalg.norm(r2 - o, axis=1).mean(); S_ = 16; cl = np.vstack([r2[-1:], r2, r2[:2]]); fine = np.array([catmull(np.vstack([r2, r2[:1]]), S_ + 1)[k_] for k_ in range(S_)]); lin = np.array([lerp(r2[int(k_ / S_ * m_)], r2[(int(k_ / S_ * m_) + 1) % m_], k_ / S_ * m_ % 1) for k_ in range(S_)]); R = lerp(lin, fine, .45); k = {'low': .030, 'peak': .026, 'block': .024, 'field': .020}[kind] * K.r.uniform(.8, 1.25); sag = K.r.uniform(.5, 1.5, S_); sag = (sag + np.roll(sag, 1)) / 2        # snow lies on every block that is flat enough to hold it
        rings = [o + (R - o) * .92 - up * k * .5, o + (R - o) * 1.030 - up * (k * .80 * sag)[:, None], o + (R - o) * 1.035 + up * k * .15, o + (R - o) * .95 + up * k * .80, o + (R - o) * .55 + up * k * 1.05]; v = np.vstack(rings + [o + up * k * 1.1]); f = [q_ for a_1 in range(4) for k_ in range(S_) for q_ in ([a_1 * S_ + k_, a_1 * S_ + (k_ + 1) % S_, a_1 * S_ + S_ + k_], [a_1 * S_ + (k_ + 1) % S_, a_1 * S_ + S_ + (k_ + 1) % S_, a_1 * S_ + S_ + k_])] + [[4 * S_ + k_, 4 * S_ + (k_ + 1) % S_, 5 * S_] for k_ in range(S_)]; f = np.array(f); g = v[f[-1]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), up) > 0 else f[:, ::-1]; add(v, f, np.zeros(len(v)), np.zeros(len(v)), 'snow', bn)
        if a0 < 0 < a1 and i < len(ROWS) - 1: STONES += [(o + (np.array([skinpt(lerp(z0, z1, u_) - .08, .0)[0]])[0] - pc) * V(0, 0, 1) + up * k * 1.0, bn) for u_ in ((.3, .75) if z0 - z1 > .15 else (.5,))]
from scipy.spatial import ConvexHull
for o, bn in STONES:                                                                                                                            # the moraine: stones it has picked up and carries home
    c_ = o + V(rj(.012), 0, rj(.012)); r_ = K.r.uniform(.022, .040); d = K.r.normal(size=(12, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); q_ = d * r_ * V(1.15, .70, 1.) + c_ - V(0, r_ * .2, 0); F_ = ConvexHull(q_).simplices; facet(q_[F_].reshape(-1, 3), [.5] * (len(F_) * 3), [0.] * (len(F_) * 3), 'rock', bn, c_)
for sg in (-1, 1):                                                                                                                              # the icefall: icicles along both edges, in even waves
    for i in range(44):
        z = lerp(.52, -.80, i / 43) + rj(.006); p, n = skinpt(z, sg * (1.02 + .02 * np.sin(i * 1.3))); L_ = (.17 + .10 * np.sin(i * .95)) * np.interp(z, [-.8, -.4, .3, .55], [.60, .9, 1.1, .7]) * K.r.uniform(.8, 1.15); icicle(p + n * .030 + V(0, .03, 0), n * .10 + V(0, -1, 0), L_, .0135 + .012 * L_, bone_at(z))
# ================= wool: a skirt in three heavy layers that runs once round the body
def rim(s_):
    """s_: 0 middle of the breast, 1 middle of the rump. Returns centre and direction for K.hit."""
    a, b_ = .27, .75
    if s_ < a: q = s_ / a * np.pi / 2; return .30, V(np.sin(q), 0, np.cos(q))
    if s_ < b_: return lerp(.30, -.50, (s_ - a) / (b_ - a)), V(1, 0, 0)
    q = (1 - s_) / (1 - b_) * np.pi / 2; return -.50, V(np.sin(q), 0, -np.cos(q))
for r_, (y0, L0, m_, w, pal_, li) in enumerate(((.66, .60, 21, .062, 'woollow', .03), (.82, .56, 20, .064, 'woollow', .06), (.98, .52, 19, .062, 'wool', .09), (1.12, .44, 17, .056, 'woolsnow', .12))):
    for i in range(m_ + (r_ % 2 == 0)):
        s_ = (i + .5 * (r_ % 2)) / m_; s_ = min(s_, 1.); z, d = rim(s_); y = y0 + np.interp(s_, [0, .2, .4, .75, 1.], [-.02, .03, .04, -.05, -.08]); p, n = K.hit(V(0, y, z), d, .8); L_ = L0 * np.interp(s_, [0, .10, .20, .30, .75, .9, 1.], [.86, .74, .66, 1., 1., .92, .80]) * (1. if i % 2 else .90) * K.r.uniform(.95, 1.05); mir = s_ > .02 and s_ < .985
        if r_ == 0 and s_ < .24: continue
        n = unit(n * V(1, .3, 1)); hank(p, V(0, -1, 0) + n * .25, n, min(L_, p[1] - .02), w * (1. if i % 2 else .88), bone_at(p[2] if s_ > .27 else .3), pal_, .05, 1.6 + s_ * 26, li, .9, .36, mir, 8)
for r_, (t, L_, w) in enumerate(((.12, .40, .054), (.36, .36, .050), (.60, .32, .046), (.80, .26, .040))):                                                            # neck and throat: the same layers, shorter towards the face
    for i in range(9):
        a = lerp(.42, np.pi, (i + .5 * (r_ % 2)) / 8.5)
        if a > np.pi: continue
        p, T, n = K.aim(K.nline, t, a, .8); mir = np.sin(a) > .05; hank(p, -T * .35 + V(0, -.9, 0) + n * .2, n, L_ * np.interp(a, [.4, 1.2, 2.2, 3.14], [.75, 1., 1.05, .95]) * K.r.uniform(.92, 1.08), w, 'neck' if t > .3 else 'chest', 'woolsnow' if a < .9 else 'wooldry', .05, a * 5 + r_, .08, .85, .36, mir, 7)
for J, bn, k_ in ((FR, 'f', 1.), (BK, 'b', 1.)):                                                                                                      # legs: two rows of feathering down to the nails
    for r_, (a0, a1, t, L_) in enumerate(((1, 2, .10, .24), (1, 2, .62, .20), (2, 3, .15, .17), (2, 3, .62, .11))):
        for i in range(11): a = (i + .5 * (r_ % 2)) / 11 * 6.283; p, n = K.hit(lerp(J[a0], J[a1], t), V(np.sin(a), 0, np.cos(a)), .3); hank(p, V(0, -1, 0) + n * .25, n, L_ * K.r.uniform(.88, 1.12), .036, bn + ('b' if a0 == 1 else 'c') + 'R', 'woollow' if r_ == 3 else 'wooldry', .04, i * 1.3, .05, .8, .34, True, 6)
for i, t in enumerate(np.linspace(0, .92, 10)):                                                                                                         # tail: one long tassel
    o = catmull(TAIL, 60)[int(t * 59)]
    for a in np.linspace(0, np.pi, 5) + (.3 if i % 2 else 0): 
        if a <= np.pi: d = V(np.sin(a), 0, -np.cos(a)); hank(o + d * .04, V(0, -1, 0) + d * .30, d, .30, .034, f'tail{min(3, int(t * 4))}', 'wool', .05, i, .06, .8, .36, np.sin(a) > .05, 6)
# head: snow on the dome, wool falling away from it to both sides, a beard under the jaw. The face stays calm
DO = h(0, .30, -.075)
for r_, (el, L_, w, m_) in enumerate(((80, .27, .032, 11), (58, .29, .036, 17), (34, .31, .038, 17), (8, .30, .040, 13))):
    for i in range(m_):
        a = np.radians(lerp((0, 4, 0, 58)[r_], 180, (i + .5 * (r_ % 2)) / (m_ - .5))); fr_ = smooth(.55, 1.1, a); e_ = np.radians(el - (6 if a < .7 else 0)); d = V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)); p, n = K.hit(DO, d, .5); f_ = unit(V(d[0] * .9 + (1 - fr_) * (.5 + .4 * np.sin(a)), -.55, d[2] * .9)); hank(p, f_, n, L_ * lerp((.80, .66, .46, 1.)[r_], 1., fr_) * K.r.uniform(.88, 1.12), w, 'head', 'woolsnow' if r_ < 2 else 'wooldry', .07, a * 4 + r_, .11, .8, .36, np.sin(a) > .05, 7)
for r_, (y_, L_, w) in enumerate(((-.16, .27, .036), (-.03, .24, .034))):
    for i in range(7): z = lerp(.12, -.16, i / 6) - .02 * r_; p, n = K.hit(h(0, y_, z), V(1, -.12, 0), .5); hank(p, V(.10, -1, -.25), n, L_ * K.r.uniform(.9, 1.1), w, 'head', 'wooldry', .05, i * 1.1, .08, .85, .36, True, 7)
for i in range(6): p, n = K.hit(h(0, -.26, .16 - i * .045), V(.75, -.6, 0), .4); hank(p, V(.1, -1, -.05), n, .24 - .012 * i, .032, 'jaw', 'wool', .05, i, .05, .9, .36)
BR = catmull([h(.062, .112, .236), h(.112, .128, .200), h(.166, .108, .146), h(.206, .062, .082)], 12)                                                          # shaggy brows with frost in them: he is very old
for r_ in range(2):
    for i in range(8): j = (i + .5 * r_) / 7.6; o = BR[int(min(1, j) * 11)]; d_ = unit(V(.40 + .7 * j, .10, 1 - .75 * j)); p, n = K.hit(o + V(0, .022 - .018 * r_, 0) - d_ * .08, d_, .3); hank(p + n * .004, V(.75 + .3 * j, .02 - .62 * j, .30 - .5 * j) - n * .22 * j, n, (.105 + .050 * np.sin(np.pi * min(1, j * .7 + .2))) * K.r.uniform(.92, 1.1), .0165, 'head', 'brow', .06, i, .27, .50, .42, True, 6)
q = K.dec[0]; pl = catmull([(*EYES['elder'][i], 0) for i in (1, 2, 3, 4)], 9)
for i in range(2, 8): x_, y_ = pl[i][:2]; o = q['o'] + (q['u'] * x_ * 1.04 + q['v'] * (y_ + .06)) * q['z'] + q['d'] * .017; d = q['u'] * (.05 + .30 * x_) + q['v'] * -.95 + q['d'] * .55; K.hard2([o, o + unit(d) * .012, o + unit(d) * .023 + q['v'] * .004], [.0021, .0015, .0003], 'lash', 'head', n=6, seg=5)      # long lashes, lowered, frost at the tips
# ================= paint
def bedmask(P):
    """1 where the glacier lies on the skin."""
    z = P[:, 2]; ay = np.interp(z, [-.90, -.5, 0, .3, .55], [.86, .86, .96, 1.08, 1.16]); a = np.degrees(np.arctan2(np.abs(P[:, 0]), P[:, 1] - ay)); am = np.interp(z, [-.92, -.75, -.3, .25, .50, .62], [30, 58, 72, 76, 62, 30]); return smooth(5, -4, a - am * 1.03 + 7 * (noise3(P, 14., 2) - .5)) * (z > -.93) * (z < .60) * (np.linalg.norm(P - HC, axis=1) > .30)
TT = cKDTree(TP)
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .74); big = noise3(P, 3., 3); c = mix(WOOL0 * np.ones((n, 3)), WOOL1, smooth(-.4, .7, N[:, 1] + (big - .5))); c = mix(c, BROWN * .8, smooth(.45, .65, big) * .55)
    D, J = TT.query(P, workers=-1); TG = unit3(np.gradient(TP, axis=0)); sl_ = np.linalg.norm(np.diff(TP, axis=0), axis=1).mean(); tr = np.clip(J + ((P - TP[J]) * TG[J]).sum(1) / sl_, 0, 42) / 42.; hd = np.linalg.norm(P - HC, axis=1) < .62; tm = smooth(.05, .0, D - TRAD[J]) * smooth(.02, .12, tr)
    face = hd * smooth(.02, .12, z) * smooth(.36, .20, y); c = mix(c, X_('#454459'), face * (1 - smooth(.10, .3, tr) * tm) * .75)                                                                         # short fur on the face, lighter than the wool
    fl = lambda p, n_: unit3(np.where((np.linalg.norm(p - HC, axis=1) < .5)[:, None], np.c_[np.sign(p[:, 0]) * .5 * smooth(.02, .10, np.abs(p[:, 0])), np.full(len(p), -.9), np.full(len(p), -.15)], V(0, -1, -.15))); hh, rr, sh = fur(s, P, N, lambda p: np.where(np.linalg.norm(p - HC, axis=1) < .5, .019, .045), fl, 1 - tm * smooth(.12, .30, tr), .055, 5, 5.0); c = c * (1 + .40 * (rr - .5))[:, None] * (1 - .30 * sh)[:, None]; hm += hh
    sk = mix(X_('#4a4754'), X_('#62545c'), smooth(.6, 1., tr)); wr = .5 + .5 * np.cos(tr * 6.283 * 40 + 5.0 * noise3(P, 7., 2)); wr = wr ** 5 * (.45 + .55 * smooth(.35, .55, noise3(P, 13., 2))); cr_, _, _ = cracks(P * V(1, 1.7, 1), .026, 4, .5, .10); wr = np.maximum(wr, .30 * cr_); sk = sk * (1 - .46 * wr * smooth(.05, .2, tr))[:, None] * (.86 + .5 * (noise3(P, 30., 2) - .5) + .10)[:, None]; c = mix(c, sk, tm * smooth(.10, .30, tr + .22 * (noise3(P * V(1, .25, 1), 26., 2) - .5))); hm -= .0052 * wr * tm * smooth(.05, .2, tr)                        # trunk: bare, wrinkled, rosy at the finger
    for e_ in s.dec: A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = A - e_['o']; u, v = d @ e_['u'] / e_['z'], d @ e_['v'] / e_['z']; r = np.hypot(u * .8, v); near = (np.linalg.norm(d, axis=1) < e_['z'] * 4) * 1.; c = mix(c, X_('#7a6f86'), smooth(3.0, 1.2, r) * near * .55); an = np.arctan2(v, u); ln = lambda f_, w_: smooth(w_, w_ * .25, np.abs(f_)); w_ = np.maximum.reduce([ln(np.hypot(u * .72, v + .1) - k_, .055) * smooth(-.15, -.5, v) * smooth(1.7, .9, np.abs(u)) for k_ in (1.02, 1.42)] + [ln(np.hypot(u * .70, v - .1) - 1.62, .06) * smooth(.3, .8, v) * smooth(1.8, 1., np.abs(u))] + [ln(an - a_1 - .10 * (np.hypot(u, v) - 1.5), .055) * smooth(1.45, 1.65, np.hypot(u, v)) * smooth(2.7, 2.1, np.hypot(u, v)) for a_1 in (-.52, -.14, .24)]) * near; c = c * (1 - .50 * w_)[:, None]; hm -= .0030 * w_; c = mix(c, X_('#14121c'), smooth(1.10, .85, np.hypot(u * .85, (v + .2) * 1.7)) * near * .7)
    cap = smooth(.41, .44, y + .05 * (noise3(P, 13., 2) - .5) - .25 * np.maximum(0, z)) * hd; c = mix(c, mix(SNOWB, SNOW, smooth(-.2, .6, N[:, 1])), cap); hm = hm * (1 - cap) + .006 * cap                                                         # snow on the dome
    bd = bedmask(P); ice_ = mix(X_('#0b478f'), X_('#3d97da'), noise3(P, 6., 3)); c = mix(c, ice_, bd); em += X_('#1f8fe8') * (bd * .40)[:, None]; hm *= 1 - bd; ro = lerp(ro, .25, bd)
    ed = smooth(0, .4, bd) * smooth(1, .6, bd); c = mix(c, SNOW, ed * .9); em *= (1 - ed)[:, None]
    ft = smooth(.12, .02, P[:, 1]) * ~hd; c = mix(c, X_('#23263a'), ft * .6)
    return c, hm, ro, em
K.coat('#3a3f52', '#3a3f52', '#6b5647')
# ================= pose: he walks. One foot tests the snow before it gets the weight
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the foot dz along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(neck=[.03, .10, 0], head=[.02, .16, .03], trunk1=[0, 0, -.03], trunk2=[0, 0, -.05], trunk3=[0, -.06, -.04], trunk4=[0, -.10, 0], trunk5=[0, -.10, 0], trunk6=[0, -.10, 0], tail1=[0, 0, .10])
step(FR, 'fR', .12); step(FR, 'fL', -.10); step(BK, 'bR', -.10); step(BK, 'bL', .10)
dense_unwrap([(2.1, lambda c: (c[:, 2] > .80) & (c[:, 1] > 1.02) & (np.linalg.norm(c - HC, axis=1) < .62)), (1.7, lambda c: TT.query(c)[0] < .20), (.62, lambda c: (c[:, 1] > .45) & (c[:, 1] < 1.25) & (np.abs(c[:, 0]) < .33) & (c[:, 2] < .7) & (c[:, 2] > -.8))])
K.save(tris=40000, head_tex=1.)
