"""ICE 2. Mammoth. MORAINOTH, the Slow Glacier.
Power: the mountain on his back, cliffs of blue ice crack off it and hang in the air until he lets them go, Calving Wall.
ONE IDEA: a glacier that got up and walked, to bring back those whom the cold has taken. Part the wool, and there is no flesh behind it: the flanks are clear ice, and deep inside a heart of old ice is lit and still grows.
WHAT CANNOT BE:
  * chest and hips are a mammoth, but between them stands a mountain of clear ice with a crown of glowing crystals in it, and new ones push out through the wool.
  * the summit breaks into pieces that float above it instead of falling.
  * the wool freezes as it falls and turns into mint light before it reaches the ground.
  * small footprints of light run up the trunk to the forehead: the way home of everybody he has brought back.
HIS RING: two tusks of old ice that go down, out, forward and cross. The trunk hangs through the ring, and a strip of dark wool with one small red boot is tied to it.
SHAPE MOTIF: the falling drop (dome, trunk, wool, tusks) under the hewn crystal (mountain, floating pieces). OUTLINE: a mountain on four pillars.
FLOW: from the summit down over the flank to the floor; and up the trunk along the footprints to the eyes. COLOUR: deep blue skin / mint ice / violet wool, and one red spark. Nothing else on him is warm.
WHY ICE: mammoths roamed the Ice Age steppe, and a glacier really does carry things for thousands of years and lay them down somewhere else."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import fsolve
from scipy.spatial import ConvexHull
import kit as kit_, hero as hero_
GLOW = '#7dffd8'; WHITE_ = np.ones(3)
X_ = hexc
SOFTV = []
def soft_normals(v, f, _n=kit_.normals):
    """The roots of the locks are lit like the body under them, so the wool starts in the coat instead of sitting on it."""
    n = _n(v, f)
    if SOFTV:
        q = np.vstack(SOFTV); d, j = cKDTree(q[:, :3]).query(v, workers=-1); m = d < 1e-7; g = grads(K.base, v[m]); w = (q[j[m], 3] * smooth(-.4, .3, (g * n[m]).sum(1)))[:, None]; q_ = g * w + n[m] * (1 - w); n[m] = q_ / (np.linalg.norm(q_, axis=1, keepdims=True) + 1e-9)
    return n
kit_.normals = soft_normals
INK, PETROL, SEA, TURQ, MINT, FOAM, ROSE, LILAC, LAMP, LAMP2, RED, SNOW, SNOWB = [X_(q) for q in ('#0a1038', '#152063', '#2a48a8', '#3fd0c4', '#8dffd2', '#effffb', '#c9fff0', '#9a7cf2', '#a9ffe0', '#f2fffa', '#ff2438', '#fbffff', '#c4d8f6')]
def dense_unwrap(groups):
    """Texture density by region. groups: (scale, test of the triangle centre), first hit counts. The library enlarges the head with one hard cut, which smears every triangle that crosses it; here each region is cut free and enlarged as a whole, so nothing is stretched. Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
def ends(t): return mix(mix(X_('#6fe8dc') * np.ones((len(t), 3)), MINT, smooth(.10, .55, t)), ROSE, smooth(.60, 1., t))          # the light the water turns into
class Glacier(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t); f = N @ unit(V(.45, .65, .60))
        if k == 'fall':      # a lock of violet wool that freezes on its way down. t: root to tip, x: round the lock
            st_ = noise3(np.c_[np.cos(x * 6.283) * 2.4 + P[:, 2] * 9, t * 1.2, np.sin(x * 6.283) * 2.4 + P[:, 0] * 9], 1., 3); a = p.get('a', .60); ha = .5 + .5 * np.cos(x * 6.283 * 5 + 2. * np.sin(t * 4.)); c = ramp(['#241552', '#4a2c9a', '#7a56d8', '#a98cff'], np.clip(.12 + t / a * .62 + .60 * (st_ - .5) + .16 * f, 0, 1)) * (.62 + .46 * ha)[:, None]; st2 = noise3(np.c_[x * 30, t * 2.0, P[:, 2] * 7], 1., 2); c = mix(c, X_('#d3c4ff'), smooth(.60, .74, st2) * .40 * smooth(0, .2, t)); li = smooth(a - .08, a + .20, t + .16 * (st_ - .5)); hu = ends(np.clip((t - a) / (1 - a), 0, 1)); c = mix(c, hu * (.75 + .35 * ha)[:, None], li); return c, .004 * ha + .003 * st_, .62 - .42 * li, hu * (li * .50)[:, None]
        if k == 'ice': c = ramp(p['c'], np.clip(t + .16 * f, 0, 1)) * (1 + .38 * f)[:, None]; c = mix(c, FOAM, .75 * smooth(.72, .98, x)); return c, 0 * t, np.full(n, .18), c * (p['glow'] * (1 - .6 * x))[:, None]
        if k == 'heart': c = ramp(['#2f8fff', '#5fe6f0', '#c8fff2', '#ffffff'], np.clip(.95 - .85 * t + .35 * (x - .5), 0, 1)); return c, 0 * t, np.full(n, .25), c * (.95 - .45 * t)[:, None]
        if k == 'spike': c = ramp(['#1b3fae', '#2f8fe0', '#7fe6ec', '#f2fffb'], np.clip(.10 + .85 * t + .30 * (x - .5), 0, 1)); return c, 0 * t, np.full(n, .22), c * (.10 + .22 * t)[:, None]
        if k == 'crack': c = mix(MINT * np.ones((n, 3)), WHITE_, smooth(.45, 0., t)); return c, 0 * t, np.full(n, .3), c * (1.7 - 1.0 * t)[:, None]
        if k == 'edge': return FOAM * np.ones((n, 3)), 0 * t, np.full(n, .35), FOAM * np.full((n, 1), .16)
        if k == 'snow': b_ = noise3(P, 9., 3); c = mix(SNOWB * np.ones((n, 3)), SNOW, smooth(-.35, .45, N[:, 1] + .5 * (b_ - .5))); return c, .004 * (b_ - .5), np.full(n, .8), 0 * c
        if k == 'lamp': c = mix(X_('#3aa9c0') * np.ones((n, 3)), LAMP2, smooth(-.6, .7, f)); return c, 0 * t, np.full(n, .5), c * (.55 + .4 * smooth(-.2, .8, f))[:, None]
        if k == 'boot': cu = smooth(.80, .84, t); c = mix(X_('#a30d24') * np.ones((n, 3)), X_('#ff3b48'), smooth(-.5, .7, f)); so = smooth(.055, .04, t); c = mix(c, X_('#5a1420'), so); c = mix(c, SNOW, cu); return c, 0 * t, np.full(n, .45), c * (.80 - .3 * cu)[:, None]
        if k == 'tusk':
            ln = noise3(np.c_[x * 7, t * 2.2, P[:, 0] * 0], 1., 3); c = ramp(['#f0fffb', '#b4f4ea', '#5fd6d6', '#2f8fd0', '#3a7fe0', '#86e6ea', '#f2fffb'], np.clip(t + .10 * (ln - .5), 0, 1)) * (1 + .40 * f)[:, None]; cr, r2, _ = cracks(P, .20, 7, .08, .030); cr = cr * smooth(.06, .16, t); c = c * (1 + .22 * (r2 - .5))[:, None]; c = mix(c, FOAM, cr * .60); co = np.exp(-((t - .52) / .30) ** 2) * smooth(.5, -.4, f); c = mix(c, MINT, co * .30); return c, -.001 * cr, np.full(n, .15), TURQ * (.22 * smooth(.05, .3, t) + .25 * co)[:, None]
        if k == 'brow': c = ramp(['#8f78e0', '#e6dcff'], t) * (1 + .3 * f)[:, None]; return c, 0 * t, np.full(n, .4), 0 * c
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Glacier('ice_02'); b = K.b; B = b.bone
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
pal('fall', 'fall'); pal('fall2', 'fall', a=.48); pal('hair', 'fall', a=.86); pal('ice', 'ice', ['#1a3f9a', '#3fb8d0', '#a6f7e2', '#f4fffb'], .10); pal('edge', 'edge'); pal('crack', 'crack'); pal('heart', 'heart'); pal('spike', 'spike'); K.pal('wool', ['#2c1580', '#5a3bc4']); pal('snow', 'snow'); pal('lamp', 'lamp'); pal('boot', 'boot'); pal('tusk', 'tusk'); pal('brow', 'brow'); K.pal('nail', ['#4fbfcf', '#dcfff6'])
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
b.ell('chest', [0, 1.00, .37], [.315, .400, .265], .10); b.ell('chest', [0, 1.20, .30], [.225, .230, .220], .12); b.cap('spine', [0, 1.02, .20], [0, .92, -.48], .165, .150, .12); b.ell('spine', [0, .78, -.08], [.120, .150, .400], .10); b.ell('hips', [0, .85, -.58], [.300, .345, .275], .12); b.ell('hips', [0, 1.02, -.70], [.200, .175, .180], .12)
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
b.cut('head', h(*(a_ + LK * .026)), [.074, .056, .036], .034, rot(0, yw, 6)); b.ell('head', h(*(a_ - LK * .040)), [.062, .058, .050], .012, rot(0, yw, 0))
EYES['elder'] = [(-1.10, -.30), (-.66, .18), (-.04, .36), (.58, .28), (1.12, -.14), (.70, -.52), (.04, -.72), (-.66, -.62)]
K.look('elder', at=AT, look=tuple(LK), size=.074, top='#ffae3c', low='#fff0b4', tilt=-2, lid=0, slit=.40, tall=.40, iris=(-.02, -.12, .64), glow=.6)
def lid(rng, off, r, d_, k, q0=0, q1=4):
    """Rolls of skin that follow the outline of the eye: the heavy upper lid, the crease above it, the bag below."""
    q = K.dec[0]; p = catmull([(*EYES['elder'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.10 + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .45 * abs(i - 4) / 4), r * (1 - .45 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .24, .0180, .004, .016); lid((0, 7, 6, 5, 4), -.18, .0090, -.004, .012)
K.nline = catmull([V(0, 1.14, .36), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, 1.06, .10), V(0, .92, -.45), TAIL[0]], 60)
AX = lambda z: V(0, np.interp(z, [-.90, -.5, 0, .3, .55], [.86, .86, .96, 1.08, 1.16]), z); AM = lambda z: np.interp(z, [-.92, -.75, -.3, .25, .50, .62], [30, 58, 72, 76, 62, 30])
for p0, p1 in (((.070, .100, .200), (.116, .112, .186)), ((.116, .112, .186), (.164, .094, .138)), ((.164, .094, .138), (.200, .052, .078))): b.cap('head', h(*p0), h(*p1), .022, .022, .030)      # bone of the brow
K.freeze()
from eyes import alive
def eye_paint(x, y, shape, top='', low='', pupil='', lash='', white=None, slit=.4, tall=.4, iris=(0, 0, .6), edge=.13, glow=.6, spark=1.):
    """Mint ice with a violet rim, and in the lower corner one red spark: he is still looking for the owner of the boot."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir; a = np.arctan2(y - iy, x - ix); fib = noise3(np.c_[np.cos(a).ravel() * 5, np.sin(a).ravel() * 5, r.ravel() * .8], 1., 2).reshape(n)
    W = mix(np.broadcast_to(X_('#0b1040'), n + (3,)), X_('#4a3aa0'), smooth(.4, -.7, y)); g = mix(mix(np.broadcast_to(X_('#f4fffa'), n + (3,)), X_('#8dffd8'), smooth(.44, .62, r + .25 * (fib - .5))), X_('#25b9b4'), smooth(.62, .84, r + .25 * (fib - .5))); g = mix(g, X_('#5a3fc0'), smooth(.86, .95, r)); im = smooth(1.03, .97, r); c = mix(W, g, im); e = g * (im * glow)[..., None]; pm = smooth(1.10, .90, r / slit); c = mix(c, X_('#0a0a14'), pm); e = e * (1 - pm)[..., None]; sh = smooth(-.40, .02, d) * smooth(-.10, .25, y); c = c * (1 - .55 * sh)[..., None]; e = e * (1 - .55 * sh)[..., None]
    rs = np.exp(-(((x - ix - .40 * ir) / (.20 * ir)) ** 2 + ((y - iy + .50 * ir) / (.15 * ir)) ** 2)) * (r < .92); c = mix(c, c * X_('#ff7a86') + X_('#ff3040') * .12, rs * .75); e = e * (1 - .5 * rs)[..., None]          # a breath of red, no dot: the boot reflected in the ice
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#050d16'), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.55 + .75 * smooth(-.25, .25, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=iris, pupil=(slit, slit), calm=0.5, edge=edge)          # eyes.py: depth, soft pupil, shadow of the lid, wet rim
hero_.eye_paint = eye_paint
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def column(p, d, n, L_, w, bone, pal_, grav=.95, out=.0, mirror=True, m=12, seg=8, flat=.62, ph=0., soft=.8, amp=.09, end=None):
    """One column of the frozen waterfall: pours over an edge, falls, swells where it froze twice, ends in a point."""
    p = np.asarray(p, float); n = unit(np.asarray(n, float)); d = unit(V(*d)); t = np.linspace(0, 1, m); C = [p - n * .020]
    for i in range(1, m): g = unit(lerp(d, V(0, -1, 0) + n * out * (1 - t[i]), smooth(0, .40, t[i]) * grav)); C.append(C[-1] + g * L_ / (m - 1))
    C = np.array(C); C[:, 1] = np.maximum(C[:, 1], .012); T = unit3(np.gradient(C, axis=0)); R = np.interp(t, [0, .10, .35, .62, .82, .94, 1.], [.80, 1., .96, .86, .58, .26, .0]) * (1 + amp * np.sin(ph + t * 15.) * smooth(1., .7, t)) * w; an = np.arange(seg) / seg * 6.283; vv = []
    for i in range(m): nn = unit(n - T[i] * (n @ T[i])); q = np.cross(T[i], nn); vv.append(C[i] + q * (np.cos(an) * R[i])[:, None] + nn * (np.sin(an) * R[i] * flat)[:, None])
    v = np.concatenate(vv); f = np.array([q for i in range(m - 1) for j in range(seg) for q in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])]); g = v[f]; nr = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (nr * (g.mean(1) - np.repeat(C, seg, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(t, seg), np.tile(np.arange(seg) / seg, m), pal_, bone, mirror); so = np.repeat(soft * smooth(.30, .02, t), seg)[:, None]; SOFTV.append(np.c_[v, so]); SOFTV.append(np.c_[v * V(-1, 1, 1), so]) if mirror else None
def facet(V_, tt, xx, pal_, bone, mid):
    """Loose triangles with sharp edges, turned outward from `mid`."""
    v = np.array(V_); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - mid)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; add(v, f, tt, xx, pal_, bone)
bone_at = lambda z: 'chest' if z > .12 else 'spine' if z > -.32 else 'hips'
def tube(pts, r, pal_, bone, seg=6, closed=False):
    C = np.asarray(pts, float); m = len(C); T = unit3(np.gradient(C, axis=0)) if not closed else unit3(np.roll(C, -1, 0) - np.roll(C, 1, 0)); r = np.broadcast_to(r, m); a = np.arange(seg) / seg * 6.283; u = unit3(np.cross(T, V(.31, .52, .79))); w = np.cross(T, u); v = (C[:, None] + (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); M = m if closed else m - 1; f = np.array([q for i in range(M) for j in range(seg) for q in ([i * seg + j, (i + 1) % m * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) % m * seg + j, (i + 1) % m * seg + (j + 1) % seg])]); g = v[f]; nr = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (nr * (g.mean(1) - np.repeat(C, seg, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(np.linspace(0, 1, m), seg), np.zeros(m * seg), pal_, bone)
# ================= HIS RING: tusks of old ice. Down, out, forward, and across each other
TUSK = [(.150, -.250, .235), (.262, -.372, .330), (.450, -.545, .455), (.580, -.745, .650), (.560, -.900, .890), (.400, -.965, 1.090), (.170, -.910, 1.180), (-.050, -.770, 1.170), (-.185, -.600, 1.100)]; TK = [catmull([h(*q) for q in TUSK], 120)]
for sg, dy, L in ((1, 0, 9), (-1, -.075, 9)):
    pts = [h(*(np.array(q) * V(sg, 1, 1) + V(0, dy * smooth(3, 7, i), .03 * (sg < 0) * smooth(3, 7, i)))) for i, q in enumerate(TUSK)]; v, f, t = sweep(pts, np.array([.074, .078, .077, .074, .068, .058, .045, .028, .003]), n=52, seg=14, up=(0, 1, .2)); xx = np.r_[np.tile(np.arange(14) / 14, 52), 0]; g = v[f[0]]; add(v, f, t, xx, 'tusk', 'head')
    ax = unit(h(*TUSK[1]) - h(*TUSK[0])) * V(sg, 1, 1); Q = align(ax); o = h(*(np.array(TUSK[0]) * V(sg, 1, 1)))
    for i in range(11): a = i / 11 * 6.283; d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); column(o + d * .080, ax + d * .10, d, .105 * K.r.uniform(.8, 1.2), .024, 'head', 'brow', .15, 0, False, 6, 6, .7, i)          # foam round the root of each tusk
# ================= the mountain: clear hewn ice, and what it has kept
def crystal(base, top, rb, rt, seed, m=7):
    """A hewn block with a shoulder and a broken summit. Returns the hull: corner points of its flat triangles, outward."""
    r_ = np.random.default_rng(seed); base, top = V(*base), V(*top); q = []
    for y_, s_, k in ((0, 1., m), (.34, .97, m), (.68, .66, m - 1), (.93, .26, 4), (1., .10, 3)): a = (np.arange(k) + r_.uniform(0, 1) + r_.uniform(-.22, .22, k)) / k * 6.283; R = lerp(np.array(rb), np.array(rt), y_) * s_; j = r_.uniform(.86, 1.10, k); q.append(lerp(base, top, y_) + np.c_[np.cos(a) * R[0] * j, r_.uniform(-.05, .05, k) * (y_ < .95) * np.linalg.norm(top - base) + (r_.uniform(-.10, .02, k) * (y_ > .95)) * np.linalg.norm(top - base) * .5, np.sin(a) * R[1] * j])
    q = np.vstack(q); H_ = ConvexHull(q); F_ = H_.simplices; v = q[F_]; nr = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); fl = (nr * (v.mean(1) - q.mean(0))).sum(1) < 0; v[fl] = v[fl][:, ::-1]; return v
HULL = []; BLK = [((0, .54, -.08), (-.03, 2.16, -.02), (.470, .430), (.50, .46), 4, 'spine'), ((.02, .96, -.52), (.06, 1.74, -.50), (.330, .300), (.32, .28), 11, 'hips'), ((-.02, .98, -.82), (-.04, 1.36, -.84), (.220, .170), (.18, .15), 23, 'hips'), ((.250, 1.18, .30), (.350, 1.72, .26), (.180, .200), (.13, .17), 31, 'chest'), ((-.260, 1.16, .26), (-.360, 1.60, .22), (.180, .200), (.13, .17), 37, 'chest')]
def dress(v, bn, r=.0036, snow=True):
    """White chipped edges and a little snow where it would lie."""
    key = lambda p: tuple(np.round(p, 4)); E = {}; nr = unit3(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]))
    for i, t in enumerate(v):
        for a in range(3): E.setdefault(tuple(sorted((key(t[a]), key(t[(a + 1) % 3])))), []).append(i)
    for (p, q), i in E.items():
        if len(i) == 2 and nr[i[0]] @ nr[i[1]] < .80 and max(p[1], q[1]) > .95: p, q = np.array(p), np.array(q); k = r * K.r.uniform(.6, 1.2); tube(np.array([lerp(p, q, s_) for s_ in (0, .5, 1)]), np.array([k, k * .7, k]), 'edge', bn, 5)
for ba, to, rb, rt, sd, bn in BLK: v = crystal(ba, to, rb, rt, sd); HULL.append((v, bn)); dress(v, bn)
for i, (c0, L_, w, lean) in enumerate((((.050, 2.34, .02), .28, .105, .25), ((-.160, 2.24, -.08), .20, .072, -.30), ((-.030, 2.56, -.04), .17, .058, .10), ((.230, 2.10, -.04), .14, .048, .5), ((.0, 1.92, -.56), .19, .066, .2), ((.15, 1.94, -.46), .11, .040, -.2))):          # pieces of the summit that have come loose and stay in the air
    B(f'orb{i}', 'spine' if i < 4 else 'hips', V(*c0)); u = unit(V(lean, 1, rj(.2))); v = crystal(V(*c0) - u * L_ * .5, V(*c0) + u * L_ * .5, (w, w * .9), (w * .8, w * .8), 50 + i, 5); HULL.append((v, f'orb{i}')); dress(v, f'orb{i}', .0024)
def cliff(c0, u, L_, w, sd, bn, m=6, edge=.0032):
    u = unit(V(*u)); c0 = V(*c0); v = crystal(c0 - u * L_ * .5, c0 + u * L_ * .5, (w, w * .62), (w * .86, w * .55), sd, m); HULL.append((v, bn)); return dress(v, bn, edge) if edge else None
# HIS POWER: whole cliffs have cracked off the mountain and hang there, leaning outward, with their splinters round them
for i, (c0, u, L_, w) in enumerate((((.60, 2.00, -.42), (.52, 1, -.10), .62, .150), ((.78, 1.66, -.86), (.80, 1, -.34), .50, .125), ((.40, 2.42, -.40), (.34, 1, -.20), .42, .095), ((-.62, 1.98, -.40), (-.52, 1, -.10), .60, .145), ((-.60, 2.42, .02), (-.40, 1, .10), .40, .090), ((.10, 2.04, -1.12), (.10, 1, -.62), .52, .130), ((-.46, 1.66, -1.16), (-.55, 1, -.60), .40, .100), ((.52, 1.50, -1.36), (.55, 1, -.85), .32, .080))):
    bn = f'orb{10 + i}'; B(bn, 'spine' if c0[2] > -.6 else 'hips', V(*c0)); cliff(c0, u, L_, w, 70 + i, bn); u_ = unit(V(*u)); e1 = unit(np.cross(u_, V(.2, .1, 1))); e2 = np.cross(u_, e1); g0 = V(*c0) - u_ * L_ * .40; tube([g0 + (e1 * K.r.uniform(-.8, .8) + e2 * K.r.uniform(-.5, .5)) * w * .6 + u_ * L_ * .14 * m for m in range(5)], [.007, .006, .0045, .003, .0008], 'crack', bn, 5)
    for k in range(3): o = unit(V(*u) + V(rj(.7), rj(.4), rj(.7))); cliff(V(*c0) + o * (L_ * K.r.uniform(.45, .72)) + V(0, .05, 0), o, L_ * K.r.uniform(.14, .30), w * K.r.uniform(.16, .30), 90 + i * 5 + k, bn, 4, 0)
# the source: the place on the summit where they broke off. Light runs down from it through fresh cracks, and shines out of the broken undersides
def skin_of(v, p, d): n_ = unit3(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])); q = n_ @ d; t = ((v[:, 0] - p) * n_).sum(1) / np.where(np.abs(q) < 1e-6, 1e-6, q); t = t[q > 1e-4].min(); return p + d * (t + .003)
V0 = HULL[0][0]; CX = V(-.03, 0, -.02)
for i, a in enumerate((.35, 1.35, 2.25, 3.40, 4.40, 5.50)):
    pts, aa = [], a
    for k in range(15): y = 2.12 - .060 * k * (1.25 if i % 2 else 1.); aa += K.r.choice([-1, 1]) * K.r.uniform(.03, .16); pts.append(skin_of(V0, CX + V(0, y, 0), V(np.sin(aa), 0, np.cos(aa))))
    n_ = len(pts); tube(np.array(pts), .0095 * (1 - np.linspace(0, 1, n_)) ** .8 + .0008, 'crack', 'spine', 5)
    for k in (4, 8): q = [pts[k]]; ab = np.arctan2(*(pts[k] - CX)[[0, 2]]); sg = 1 if (i + k) % 2 else -1; [q.append(skin_of(V0, CX + V(0, pts[k][1] - .035 * (m + 1), 0), V(np.sin(ab + sg * .10 * (m + 1)), 0, np.cos(ab + sg * .10 * (m + 1))))) for m in range(4)]; tube(np.array(q), .0045 * (1 - np.linspace(0, 1, 5)) + .0006, 'crack', 'spine', 4)
# and the ground answers: ice stands up round his feet (only for the picture; in the game every step leaves frost)
B('perch', 'root', V(0, 0, 0))
for i in range(34):
    fx, fz = ((.30, .62), (-.30, .62), (.30, -.66), (-.30, -.66))[i % 4]; a = i * 2.4; R_ = .22 + .24 * K.r.uniform() ** 1.3; o = V(np.sin(a), 0, np.cos(a)); q = V(fx * 1.05, 0, fz) + o * R_
    if min(np.hypot(q[0] - x_, q[2] - z_) for x_, z_ in ((.30, .62), (-.30, .62), (.30, -.66), (-.30, -.66))) < .17: continue
    L_ = np.interp(R_, [.2, .3, .46], [.12, .26, .07]) * K.r.uniform(.6, 1.25); u = unit(V(o[0] * .45, 1, o[2] * .45)); c0 = q + V(0, L_ * .42, 0); w = L_ * .14 + .010; v = crystal(c0 - u * L_ * .5, c0 + u * L_ * .5, (w, w * .8), (w * .7, w * .6), 200 + i, 5); g = v.reshape(-1, 3); add(g, np.arange(len(g)).reshape(-1, 3), np.clip((g @ u - (c0 - u * L_ * .5) @ u) / L_, 0, 1), np.repeat(K.r.uniform(0, 1, len(v)), 3), 'ice', 'perch')
def frame(f_, up=(0, 1, 0)): z = unit(V(*f_)); x = unit(np.cross(V(*up), z)); return np.stack([x, np.cross(z, x), z], 1)
WC, SC, DC = V(0, 1.28, -.05), V(0, 1.78, -.03), V(0, .98, -.34)
def grow(base, d, L_, w, sd, bn, pal_='heart', m=6):
    """One opaque crystal with a lit root."""
    d = unit(V(*d)); base = V(*base); v = crystal(base, base + d * L_, (w, w * .8), (w * .86, w * .70), sd, m); g = v.reshape(-1, 3); add(g, np.arange(len(g)).reshape(-1, 3), np.clip((g - base) @ d / L_, 0, 1), np.repeat(K.r.uniform(0, 1, len(v)), 3), pal_, bn)
# THE SOURCE: the heart of the glacier. Deep in the clear mountain old ice still grows, and it is lit from inside: one tall spire and a crown of smaller ones that all lean away from it
grow((0, .74, -.05), (0, 1, .01), 1.16, .125, 300, 'spine', m=7)
for i in range(13): a = i * 2.39996 + .4; el = np.radians((22, 40, 58, 70)[i % 4]); grow((np.sin(a) * .05, .92 + .040 * i, -.05 + np.cos(a) * .05), (np.sin(a) * np.cos(el), np.sin(el), np.cos(a) * np.cos(el)), (.27, .36, .44, .46)[i % 4] * K.r.uniform(.85, 1.1) * (1 - .022 * i), (.046, .056, .064, .058)[i % 4], 301 + i, 'spine')
# and it breaks out: along the edge where the ice leaves the wool new crystals push through, bigger towards the shoulder
for i in range(9):
    z = lerp(.30, -.62, i / 8); g_ = (.30, .20, .38, .24, .33, .18, .30, .22, .26)[i]
    for sg in (-1, 1): p_, n_ = K.hit(V(0, 1.02 + .05 * np.sin(i * 2.3), z), V(sg, .10, 0), .8); grow(p_ - n_ * .06, n_ * .78 + V(0, .80, -.25) + V(0, rj(.15), rj(.25)), (g_ + .06) * K.r.uniform(.85, 1.15), .030 + .070 * g_, 330 + 2 * i + (sg > 0), 'chest' if z > .1 else 'spine' if z > -.45 else 'hips', 'spike', 6)
TB = TK[0][46]; B('veil5', 'head', TB)                                                                                                       # his token: a strip of dark wool tied round the ring, and on it the small red boot of the last child he brought home
aw = np.linspace(0, 6.283 * 3.4, 60); ax_ = unit(TK[0][45] - TK[0][41]); w1 = unit(np.cross(ax_, V(0, 1, .1))); w2 = np.cross(ax_, w1); tube(TB + ax_ * (np.linspace(-.030, .030, 60))[:, None] + (w1 * np.cos(aw)[:, None] + w2 * np.sin(aw)[:, None]) * .083, .0125, 'wool', 'head', 6)
for sx in (-.010, .010): tube(catmull([TB + V(sx, -.075, 0), TB + V(sx * 1.8, -.115, .010), TB + V(sx * .4, -.170, .002)], 9), .0062, 'wool', 'veil5', 5)
BC, BM = TB + V(0, -.240, 0), frame((-.50, .05, .86), (.06, 1, .04)); rings = []; bt = []                                                                                 # the small red boot
for t_, (y_, z_, rx, rz) in zip(np.linspace(0, 1, 12), ((-.0, .034, .0, .0), (.0, .034, .030, .066), (.014, .036, .034, .072), (.034, .030, .034, .068), (.052, .014, .031, .048), (.068, -.004, .028, .034), (.095, -.010, .028, .030), (.130, -.012, .031, .032), (.150, -.012, .034, .035), (.153, -.012, .042, .043), (.176, -.012, .042, .043), (.180, -.012, .0, .0))): a = np.arange(12) / 12 * 6.283; rings.append(np.array([BC + BM @ (1.08 * V(np.cos(q) * rx, y_ - .08, z_ + np.sin(q) * rz)) for q in a])); bt.append(t_)
v = np.concatenate(rings); f = np.array([q for i in range(11) for j in range(12) for q in ([i * 12 + j, (i + 1) * 12 + j, i * 12 + (j + 1) % 12], [i * 12 + (j + 1) % 12, (i + 1) * 12 + j, (i + 1) * 12 + (j + 1) % 12])]); g = v[f]; nr = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (nr * (g.mean(1) - np.repeat([q.mean(0) for q in rings], 12, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(bt, 12), np.zeros(144), 'boot', 'veil5')
for i in range(46):                                                                                                                             # the snow that fell with them, stopped in the air
    q = V(K.r.choice([-1, 1]) * K.r.uniform(.17, .34), K.r.uniform(.72, 1.75), K.r.uniform(-.36, .22)); K.ball(q, K.r.uniform(.0045, .0110), 'edge', 'spine', False)
# ================= the waterfall: pours out from under the ice, freezes, turns into light
def skinpt(z, a): r = np.radians(a * AM(z)); return K.hit(AX(z), V(np.sin(r), np.cos(r), 0), .7)
def rim(s_):
    """s_: 0 middle of the breast, 1 middle of the rump. Returns centre and direction for K.hit."""
    a, b_ = .27, .75
    if s_ < a: q = s_ / a * np.pi / 2; return .30, V(np.sin(q), 0, np.cos(q))
    if s_ < b_: return lerp(.30, -.50, (s_ - a) / (b_ - a)), V(1, 0, 0)
    q = (1 - s_) / (1 - b_) * np.pi / 2; return -.50, V(np.sin(q), 0, -np.cos(q))
def lock(z, y, dx, dz, L_, w, bn, pal_, i, out=.35, cx=0.):
    p, n = K.hit(V(cx, y, z), unit(V(dx, .0, dz)), .8); n = unit(n * V(1, .25, 1)); column(p, n * .8 + V(0, .10, 0), n, min(L_, p[1] - .03), w, bn, pal_, ph=i * 1.9, out=out, mirror=abs(dx) > .06, m=13, flat=.70)
for r_, (y, L_, w, m_) in enumerate(((.78, .56, .046, 11), (.98, .62, .050, 10), (1.18, .60, .050, 9), (1.33, .50, .044, 8))):                                    # in front: over breast, shoulder and foreleg
    for i in range(m_): a = lerp(.0 if r_ < 3 else .5, 1.62 - .10 * (r_ > 1), (i + .5 * (r_ % 2)) / m_); lock(.36 - .02 * r_, y + .02 * np.sin(i * 2.1), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.7 + r_)), w, 'chest', 'fall2' if r_ == 0 else 'fall', i + r_)
for r_, (y, L_, w, m_) in enumerate(((.72, .50, .046, 10), (.90, .56, .050, 9), (1.07, .54, .048, 8))):                                                                 # behind: over rump and hind leg
    for i in range(m_): a = lerp(1.30, np.pi, (i + .5 + .5 * (r_ % 2)) / m_); lock(-.60, y + .02 * np.sin(i * 1.7), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.3 + r_)), w, 'hips', 'fall2' if r_ == 0 else 'fall', i + r_)
for i in range(9): z = lerp(.24, -.40, i / 8); column(V(.250 + .05 * np.sin(np.pi * i / 8), .640, z), V(.5, -.4, 0), V(1, 0, 0), .30 + .06 * np.sin(i * 2.4), .036, 'spine', 'fall2', ph=i, out=.2, m=9)                     # a fringe under the ice
for i in range(9): r = np.radians(lerp(-66, 66, i / 8)); p, n = K.hit(V(0, 1.05, .34), V(np.sin(r), 1., -.30 + .25 * abs(np.sin(r))), .7); K.ball(p + n * .015, .080 + .014 * np.sin(i * 1.9), 'snow', 'chest', False, (1.2, .50, 1.1), align(n))          # snow where the ice comes out of the shoulders
for r_, (t, L_, w) in enumerate(((.10, .66, .052), (.40, .56, .048), (.70, .42, .042))):                                                                                    # neck and throat
    for i in range(8):
        a = lerp(.55, np.pi, (i + .5 * (r_ % 2)) / 7.5)
        if a <= np.pi: p, T, n = K.aim(K.nline, t, a, .8); column(p, -T * .4 + V(0, -.6, 0) + n * .45, n, L_ * np.interp(a, [.4, 1.2, 2.2, 3.14], [.8, 1., 1.1, 1.]) * K.r.uniform(.92, 1.08), w, 'neck' if t > .3 else 'chest', 'hair', ph=a * 5, out=.25, mirror=np.sin(a) > .05, m=10)
DO = h(0, .30, -.075)
for r_, (el, L_, w, m_) in enumerate(((62, .34, .034, 9), (34, .40, .036, 11), (6, .40, .036, 8))):                                                                          # the head: water that runs off the dome to both sides of the face
    for i in range(m_):
        a = np.radians(lerp((16, 26, 62)[r_], 180, (i + .5 * (r_ % 2)) / (m_ - .5))); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)); p, n = K.hit(DO, d, .5); column(p, V(d[0] * 1.2 + .25, -.30, d[2] * .7), n, L_ * np.interp(a, [.3, 1., 3.14], [.62, 1., 1.]) * K.r.uniform(.9, 1.1), w, 'head', 'hair', ph=a * 4, out=.30, mirror=np.sin(a) > .05, m=9, seg=7, flat=.6)
for r_, (y_, L_, w) in enumerate(((-.16, .30, .034), (-.03, .28, .032))):
    for i in range(5): z = lerp(.10, -.16, i / 4) - .02 * r_; p, n = K.hit(h(0, y_, z), V(1, -.12, 0), .5); column(p, V(.35, -1, -.25), n, L_ * K.r.uniform(.9, 1.1), w, 'head', 'hair', ph=i, out=.1, m=8, seg=7)
for i in range(5): p, n = K.hit(h(0, -.26, .16 - i * .050), V(.75, -.6, 0), .4); column(p, V(.1, -1, -.05), n, .26 - .014 * i, .030, 'jaw', 'fall', ph=i, m=8, seg=7)
BR = catmull([h(.062, .100, .240), h(.112, .128, .204), h(.166, .122, .150), h(.208, .086, .086)], 12)                                                          # brows of rime
for i in range(8): j = i / 7.6; o = BR[int(min(1, j) * 11)]; d_ = unit(V(.40 + .7 * j, .10, 1 - .75 * j)); p, n = K.hit(o - d_ * .08, d_, .3); column(p + n * .004, V(.75 + .3 * j, .16 - .40 * j, .30 - .5 * j), n, .105 + .050 * np.sin(np.pi * min(1, j * .7 + .2)), .0150, 'head', 'brow', .45, 0, True, 7, 6, .7, i)
for i, t in enumerate(np.linspace(0, .92, 7)):                                                                                                         # tail
    o = catmull(TAIL, 60)[int(t * 59)]
    for a in np.linspace(0, np.pi, 4): d = V(np.sin(a), 0, -np.cos(a)); column(o + d * .035, V(0, -1, 0) + d * .5, d, .30, .030, f'tail{min(3, int(t * 4))}', 'fall', ph=i, mirror=np.sin(a) > .05, m=8, seg=6)
# ================= clear ice and light: two see-through skins
def cloths(ix, nb):
    side = lambda q, c: ix[q[:-1] + c] if q[-1] in 'RL' else ix[q]; T = np.concatenate([v for v, _ in HULL]); bi = np.concatenate([np.full(len(v), ix[bn]) for v, bn in HULL]); m = len(T); g = int(np.ceil(np.sqrt(m))); S = 2048; c_ = S // g; pad = 3 / c_; lo, hi = pad, 1 - pad
    order = np.argsort([0 if bn.startswith('orb') else 1 for v, bn in HULL for _ in v], kind='stable'); T, bi = T[order], bi[order]; cn = np.array([(lo, lo), (hi, lo), (lo, hi)]); cell = np.stack([np.arange(m) % g, np.arange(m) // g], 1); uv = ((cell[:, None] + cn[None]) * c_ / S).reshape(-1, 2)
    yy, xx = np.mgrid[0:S, 0:S]; ci = np.clip(xx // c_, 0, g - 1) + np.clip(yy // c_, 0, g - 1) * g; ok = (ci < m) & (xx // c_ < g) & (yy // c_ < g); fu, fv = ((xx % c_) + .5) / c_, ((yy % c_) + .5) / c_; a = np.clip((fu - lo) / (hi - lo), -.03, 1.03); b_ = np.clip((fv - lo) / (hi - lo), -.03, 1.03); i_ = ci[ok]; A, B_ = a[ok][:, None], b_[ok][:, None]; P = T[i_, 0] * (1 - A - B_) + T[i_, 1] * A + T[i_, 2] * B_; nr = unit3(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])); N = nr[i_]
    f = N @ unit(V(.45, .65, .60)); h_ = np.clip((P[:, 1] - .60) / 1.55, 0, 1); c = ramp(['#12309c', '#1c5fe0', '#2fa6f0', '#8eeaf2'], np.clip(h_ * .72 + .28 * f + .06, 0, 1)); v1, v2, e = cracks(P, .20, 3, .08); cr = smooth(.012, .002, e) * smooth(.42, .56, noise3(P, 5., 2)); mi = noise3(P * V(1, .5, 1), 7., 3); milk = smooth(.52, .72, mi); fa = noise3(np.round(N * 40.) * 1.37 + .5, 1., 1); c = c * (.55 + .95 * fa)[:, None]; al = .24 + .16 * smooth(.55, 1., h_) + .12 * milk + .34 * (fa - .5); c = mix(c, FOAM, .55 * milk); c = mix(c, FOAM, cr * .8); al = al + .45 * cr; em = X_('#2f8fff') * (.10 + .14 * milk)[:, None]
    for L_, col, r_ in ((WC, LAMP, .46), (SC, LAMP2, .36), (DC, LAMP, .30)): gl = np.exp(-(np.linalg.norm(P - L_, axis=1) / r_) ** 2); c = mix(c, col, gl * .42); em += col * (gl * .40)[:, None]; al = al - .10 * gl
    al = np.clip(al, 0, .94); sn = smooth(.55, .72, N[:, 1] + .25 * (noise3(P, 12., 2) - .5)); c = mix(c, SNOW, sn * .85); al = lerp(al, .90, sn * .8); em *= (1 - sn)[:, None]
    I = np.zeros((S, S, 4)); E = np.zeros((S, S, 3)); I[ok] = np.c_[srgb(c.clip(0, 1)), al]; E[ok] = srgb(em.clip(0, 1)); im = lambda q, *a_: Image.fromarray((q.clip(0, 1) * 255 + .5).astype(np.uint8), *a_); W = np.zeros((3 * m, nb), np.float32); W[np.arange(3 * m), np.repeat(bi, 3)] = 1; clear = dict(name='ice', v=T.reshape(-1, 3), n=np.repeat(nr, 3, 0), uv=uv, f=np.arange(3 * m).reshape(-1, 3), w=W, color=im(I, 'RGBA'), emit=im(E), rough=.10, double=True, blend=True)
    n_, k_ = 90, 9; s_ = np.linspace(.0, 1., n_); top = []; nn = []; wv = np.zeros((n_, nb), np.float32)
    for j, q in enumerate(s_): z, d = rim(q); n = d; r0 = .40 if .27 < q < .75 else .36; top.append(V(0, .40 + .05 * np.sin(q * 40), z) + d * V(.40, 1, .36) + 0 * n); nn.append(n); z_ = p[2]; a1, a2 = smooth(.02, .22, z_), smooth(-.22, -.42, z_); wv[j, ix['chest']] = a1; wv[j, ix['hips']] = a2; wv[j, ix['spine']] = 1 - a1 - a2
    r = np.linspace(0, 1, k_); top, nn = np.array(top), np.array(nn); G = top[:, None] + V(0, -.40, 0) * r[None, :, None] + nn[:, None] * (.05 * r[None] + .028 * r[None] * np.sin(s_[:, None] * 85 + r[None] * 2.))[..., None]; f = np.array([q for i in range(n_ - 1) for j in range(k_ - 1) for q in ([i * k_ + j, (i + 1) * k_ + j, i * k_ + j + 1], [i * k_ + j + 1, (i + 1) * k_ + j, (i + 1) * k_ + j + 1])]); uu, vv = np.meshgrid(np.linspace(.002, .998, n_), np.linspace(.004, .996, k_), indexing='ij'); v = G.reshape(-1, 3); Sw, Sh = 1536, 256; u, w = np.meshgrid((np.arange(Sw) + .5) / Sw, (np.arange(Sh) + .5) / Sh); q = np.c_[u.ravel() * 95, w.ravel() * .9, 0 * u.ravel() + 3]; a = noise3(q, 1., 3).reshape(Sh, Sw); a2 = noise3(q * V(.22, .5, 1), 1., 2).reshape(Sh, Sw); ln = .50 + .75 * smooth(.35, .62, a2); al = np.clip((.10 + 1.05 * smooth(.42, .68, a)) * smooth(0, .22, w) * smooth(1., .30, w / ln), 0, .85); co = ends(np.clip(w / ln * .95 + .2 * (a2 - .5), 0, 1).ravel()).reshape(Sh, Sw, 3)
    light = dict(name='veil', v=np.vstack([v, v * V(-1, 1, 1)]), uv=np.vstack([np.c_[uu.ravel(), vv.ravel()]] * 2), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([np.repeat(wv, k_, 0)] * 2), color=im(np.dstack([srgb(co), al]), 'RGBA'), emit=im(srgb(co * .85)), rough=.6, double=True, blend=True); light['n'] = kit_.normals(light['v'], light['f']); return [clear, light]
K.cloths = cloths; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k):
    names = [q[0] for q in bones]; M = cloths({q: i for i, q in enumerate(names)}, len(names)); [m.pop('blend') for m in M]; write_(path, bones, parts + M, **k)
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n])          # the writer only knows cut-out edges; clear ice needs real transparency
    for m in J['materials']:
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85; m['extras'] = {'alive': 1}          # matt: the light on the eye is painted, gloss on top looks like plastic
        if m['name'] in ('veil', 'ice'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit_.write_glb = write_glb_
# ================= paint
TT = cKDTree(TP)
MP = np.vstack([catmull([h(0, .37, .02), h(0, .26, .095), h(0, .14, .185), h(0, .03, .235)], 24)[:-1], TP[3:]]); ML = np.r_[0, np.cumsum(np.linalg.norm(np.diff(MP, axis=0), axis=1))]; MT = cKDTree(MP); MG = unit3(np.gradient(MP, axis=0)); MF = np.cross(V(1, 0, 0), MG); MF = MF * np.sign(MF[30] @ V(0, 0, 1))
def steps(P):
    """Small footprints of light, left and right in turn, from the tip of the trunk up to the forehead."""
    _, j = MT.query(P); w = P - MP[j]; l = ML[j] + (w * MG[j]).sum(1); fr = (w * MF[j]).sum(1); o = 0 * l; g = .098
    for k in range(2, 18): sg = 1 if k % 2 else -1; sz = lerp(1.75, 1.05, k / 18); a = (P[:, 0] - sg * .021 * sz) / sz; b_ = (l - k * g) / sz; so = np.hypot((a + sg * .003) / .0125, (b_ + .008) / .0175); he = np.hypot(a / .0095, (b_ - .0195) / .0085); o = np.maximum(o, np.maximum(smooth(1.10, .85, so), smooth(1.12, .85, he)) * (fr > .0))
    return o, l
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .55); big = noise3(P, 3., 3); c = mix(INK * np.ones((n, 3)), PETROL, smooth(-.4, .7, N[:, 1] + (big - .5)))
    D, J = TT.query(P, workers=-1); TG = unit3(np.gradient(TP, axis=0)); sl_ = np.linalg.norm(np.diff(TP, axis=0), axis=1).mean(); tr = np.clip(J + ((P - TP[J]) * TG[J]).sum(1) / sl_, 0, 42) / 42.; hd = np.linalg.norm(P - HC, axis=1) < .62; tm = smooth(.05, .0, D - TRAD[J]) * smooth(.02, .12, tr); face = np.maximum(hd * smooth(.02, .12, z) * smooth(.40, .20, y), tm)
    sk = ramp(['#1d2f86', '#223a98', '#2f5cc0', '#4f9fdc', '#8fe6e0', '#dcfff2'], np.clip(tr * tm + .0, 0, 1)); sk = sk * (1 + .30 * (noise3(P, 9., 3) - .5) + .26 * (N[:, 1]))[:, None]; c = mix(c, sk, face); wr = .5 + .5 * np.cos(tr * 6.283 * 34 + 3.5 * noise3(P, 7., 2)); wr = wr ** 5 * (.4 + .6 * smooth(.35, .55, noise3(P, 13., 2))); c = c * (1 - .34 * wr * tm * smooth(.05, .2, tr))[:, None]; hm -= .0045 * wr * tm * smooth(.05, .2, tr); tip = smooth(.86, 1., tr) * tm; em += LAMP * (tip * .30)[:, None]
    ear = hd * smooth(.215, .235, x) * smooth(.03, -.02, z) * (y < .11) * (y > -.20); c = mix(c, mix(X_('#16226a'), X_('#3a5cc4'), smooth(.215, .30, x) * smooth(.12, -.18, y)), ear)
    for e_ in s.dec: A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = A - e_['o']; u, v = d @ e_['u'] / e_['z'], d @ e_['v'] / e_['z']; r = np.hypot(u * .8, v); near = (np.linalg.norm(d, axis=1) < e_['z'] * 4) * 1.; c = mix(c, X_('#5f8cf0'), smooth(2.7, 1.3, r) * near * .55); c = mix(c, X_('#080a26'), smooth(1.24, .95, np.hypot(u * .85, (v + .1) * 1.25)) * near * .85); ln = lambda f_, w_: smooth(w_, w_ * .25, np.abs(f_)); w_ = np.maximum.reduce([ln(np.hypot(u * .72, v + .1) - k_, .055) * smooth(-.15, -.5, v) * smooth(1.7, .9, np.abs(u)) for k_ in (1.16, 1.52)]) * near; c = c * (1 - .42 * w_)[:, None]; hm -= .0030 * w_
    st, l_ = steps(P); st = st * np.maximum(face, hd * (z > 0)); c = mix(c, LAMP2, st); em = em * (1 - st)[:, None] + mix(LAMP, LAMP2, .4) * (st * .95)[:, None]; hm -= .003 * st
    cap = smooth(.33, .38, y + .06 * (noise3(P, 13., 2) - .5) - .25 * np.maximum(0, z)) * hd * (1 - st); c = mix(c, mix(SNOWB, SNOW, smooth(-.2, .6, N[:, 1])), cap); hm = hm * (1 - cap) + .006 * cap
    bd = smooth(.27, .20, np.abs(P[:, 0])) * smooth(.30, .22, P[:, 2] + .10 * (noise3(P, 9., 2) - .5)) * smooth(-.46, -.36, P[:, 2] + .10 * (noise3(P, 9., 2) - .5)); ice_ = mix(X_('#10246e'), X_('#2f7fd0'), smooth(.3, .8, noise3(P * V(1, .6, 1), 7., 3))); em2 = X_('#2a6fd8') * np.full((n, 1), .30)
    for L_, col, r_ in ((WC, LAMP, .36), (DC, LAMP, .30)): g = np.exp(-(np.linalg.norm(P - L_, axis=1) / r_) ** 2); ice_ = mix(ice_, col, g * .22); em2 = em2 + col * (g * .20)[:, None]
    c = mix(c, ice_, bd); em = em * (1 - bd)[:, None] + em2 * bd[:, None]; hm *= 1 - bd; ro = lerp(ro, .25, bd)
    low = smooth(.75, .05, P[:, 1]) * (1 - face); c = mix(c, ramp(['#152063', '#2a54b4', '#6fd8dc'], low), low * .85); ri = smooth(.60, .70, noise3(P * V(1, .35, 1), 22., 2)) * smooth(.45, .10, P[:, 1]) * (1 - face); c = mix(c, FOAM, ri * .5); return c, hm, ro, em
K.coat('#152063', '#152063', '#2a48a8')
# ================= pose: he walks. One foot tests the snow before it gets the weight
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the foot dz along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(neck=[.03, .10, 0], head=[.02, .16, .03], trunk1=[0, 0, -.03], trunk2=[0, 0, -.05], trunk3=[0, -.06, -.04], trunk4=[0, -.10, 0], trunk5=[0, -.10, 0], trunk6=[0, -.10, 0], tail1=[0, 0, .10])
step(FR, 'fR', .12); step(FR, 'fL', -.10); step(BK, 'bR', -.10); step(BK, 'bL', .10)
dense_unwrap([(2.1, lambda c: (c[:, 2] > .80) & (c[:, 1] > 1.02) & (np.linalg.norm(c - HC, axis=1) < .62)), (1.7, lambda c: TT.query(c)[0] < .20), (.62, lambda c: (c[:, 1] > .45) & (c[:, 1] < 1.25) & (np.abs(c[:, 0]) < .33) & (c[:, 2] < .7) & (c[:, 2] > -.8))])
from wonder import wonder
wonder(K, trace='frost', power=(0, 2.10, -.05), reach=.80)
K.save(tris=27000, head_tex=1.)
