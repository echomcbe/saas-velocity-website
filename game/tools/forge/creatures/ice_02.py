"""ICE 2. Mammoth. MORAINOTH, the Slow Glacier.
Power: the mountain on his back, cliffs of blue ice crack off it and hang in the air until he lets them go, Calving Wall.
ONE IDEA: a glacier that got up and walked. Part the wool, and there is no flesh behind it: his back is broken blue ice, block beside block, and where the summit broke off the oldest ice stands open, lit from inside, still growing.
WHAT CANNOT BE:
  * chest and hips are a mammoth, but between them stands a mountain of blue ice with a crown of glowing crystals, and new ones push out through the wool.
  * the summit breaks into pieces that float above it instead of falling.
  * the wool freezes as it falls and turns into mint light before it reaches the ground.
  * the crack in the glacier goes on through him: a line of light from the forehead down the trunk.
HIS RING: two tusks of old ice that go down, out, forward and cross. The trunk hangs through the ring.
SHAPE MOTIF: the falling drop (dome, trunk, wool, tusks) under the hewn crystal (mountain, floating pieces). OUTLINE: a mountain on four pillars.
FLOW: from the summit down over the flank to the floor; and down the forehead along the crack to the tip of the trunk. COLOUR: deep blue skin and ice / mint light / violet wool.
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
        if k == 'fall':      # a lock of violet wool, frost on the last of it. t: root to tip, x: round the lock
            st_ = noise3(np.c_[np.cos(x * 6.283) * 2.4 + P[:, 2] * 9, t * 1.2, np.sin(x * 6.283) * 2.4 + P[:, 0] * 9], 1., 3); a = p.get('a', .80); ha = (.5 + .5 * np.cos(x * 6.283 * 8 + 4. * np.sin(t * 3. + P[:, 2] * 5) + 5 * st_)) ** .7; c = ramp(['#22125a', '#4a2ab0', '#7a56e0', '#b49cff'], np.clip(.08 + t / a * .58 + .75 * (st_ - .5) + .18 * f, 0, 1)) * (.50 + .62 * ha)[:, None]; st2 = noise3(np.c_[x * 44, t * 1.6, P[:, 2] * 7], 1., 2); c = mix(c, X_('#d3c4ff'), smooth(.58, .76, st2) * .42 * smooth(0, .25, t))
            li = smooth(a - .10, a + .16, t + .30 * (st_ - .5)); hu = ends(np.clip((t - a) / (1.02 - a), 0, 1)); c = mix(c, hu * (.70 + .40 * ha)[:, None], li); return c, .007 * ha + .004 * st_, .80 - .40 * li, hu * (li * .38)[:, None]
        if k == 'icicle':      # a strand that froze through: wool only at the root, then clear ice with a light in it
            st_ = noise3(np.c_[x * 5, t * 4., P[:, 2] * 9], 1., 2); c = ramp(['#3a2292', '#4a6fe0', '#5fd0ee', '#9ffbe2', '#f0fffb'], np.clip(t * 1.05 + .30 * (st_ - .5) + .10 * f, 0, 1)); return c, .003 * st_, np.full(n, .20), c * (.10 + .42 * smooth(.2, .9, t))[:, None]
        if k == 'ice': c = ramp(p['c'], np.clip(t + .16 * f, 0, 1)) * (1 + .38 * f)[:, None]; c = mix(c, FOAM, .75 * smooth(.72, .98, x)); return c, 0 * t, np.full(n, .18), c * (p['glow'] * (1 - .6 * x))[:, None]
        if k == 'heart': c = ramp(['#1f7cf0', '#38c4ee', '#7dfbe0', '#dafff2'], np.clip(.92 - .80 * t + .45 * (x - .5) + .18 * f, 0, 1)); return c, 0 * t, np.full(n, .25), c * (1.05 - .55 * t)[:, None]
        if k == 'spike': c = ramp(['#1b3fae', '#2f8fe0', '#7fe6ec', '#f2fffb'], np.clip(.10 + .85 * t + .30 * (x - .5), 0, 1)); return c, 0 * t, np.full(n, .22), c * (.10 + .22 * t)[:, None]
        if k == 'crack': c = mix(MINT * np.ones((n, 3)), WHITE_, smooth(.45, 0., t)); return c, 0 * t, np.full(n, .3), c * (1.7 - 1.0 * t)[:, None]
        if k == 'edge': return FOAM * np.ones((n, 3)), 0 * t, np.full(n, .35), FOAM * np.full((n, 1), .16)
        if k == 'snow': b_ = noise3(P, 9., 3); c = mix(SNOWB * np.ones((n, 3)), SNOW, smooth(-.35, .45, N[:, 1] + .5 * (b_ - .5))); return c, .004 * (b_ - .5), np.full(n, .8), 0 * c
        if k == 'lamp': c = mix(X_('#3aa9c0') * np.ones((n, 3)), LAMP2, smooth(-.6, .7, f)); return c, 0 * t, np.full(n, .5), c * (.55 + .4 * smooth(-.2, .8, f))[:, None]
        if k == 'tusk':
            ln = noise3(np.c_[x * 7, t * 2.2, P[:, 0] * 0], 1., 3); c = ramp(['#f0fffb', '#b4f4ea', '#5fd6d6', '#2f8fd0', '#3a7fe0', '#86e6ea', '#f2fffb'], np.clip(t + .10 * (ln - .5), 0, 1)) * (1 + .40 * f)[:, None]; cr, r2, _ = cracks(P, .20, 7, .08, .030); cr = cr * smooth(.06, .16, t); c = c * (1 + .22 * (r2 - .5))[:, None]; c = mix(c, FOAM, cr * .60); co = np.exp(-((t - .52) / .30) ** 2) * smooth(.5, -.4, f); c = mix(c, MINT, co * .30); return c, -.001 * cr, np.full(n, .15), TURQ * (.22 * smooth(.05, .3, t) + .25 * co)[:, None]
        if k == 'brow': c = ramp(['#8f78e0', '#e6dcff'], t) * (1 + .3 * f)[:, None]; return c, 0 * t, np.full(n, .4), 0 * c
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Glacier('ice_02'); b = K.b; B = b.bone
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
pal('fall', 'fall'); pal('fall2', 'fall', a=.68); pal('hair', 'fall', a=.93); pal('icicle', 'icicle'); pal('ice', 'ice', ['#1a3f9a', '#3fb8d0', '#a6f7e2', '#f4fffb'], .10); pal('edge', 'edge'); pal('crack', 'crack'); pal('heart', 'heart'); pal('spike', 'spike'); pal('snow', 'snow'); pal('lamp', 'lamp'); pal('tusk', 'tusk'); pal('brow', 'brow'); K.pal('nail', ['#4fbfcf', '#dcfff6'])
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
e('head', (0, .100, .150), (.135, .100, .088), .06); e('head', (.158, -.108, .118), (.066, .070, .074), .040); e('head', (.150, -.100, .040), (.090, .165, .145), .07)                                                                       # forehead, long cheek
c('head', (.030, .072, .236), (.110, .114, .206), .034, .033, .030); c('head', (.110, .114, .206), (.206, .084, .108), .033, .022, .028); c('head', (.150, -.052, .172), (.196, -.020, .080), .026, .030, .040)                                            # brow, cheekbone
c('head', (.088, -.085, .170), (.150, -.262, .262), .092, .078, .06)                                                                                                          # sockets of the tusks
e('jaw', (0, -.300, .070), (.098, .095, .125), .05); e('jaw', (0, -.352, .175), (.060, .040, .085), .035)
tr_, ta_ = h(.150, -.250, .235), unit(V(.112, -.122, .095)); tu_ = unit(np.cross(ta_, V(0, 1, 0))); tw_ = np.cross(ta_, tu_); so_ = [tr_ + ta_ * (.012 + .006 * np.sin(a * 2)) + (tu_ * np.cos(a) + tw_ * np.sin(a)) * .078 for a in np.linspace(0, 6.283, 13)]
for i in range(12): b.cap('head', so_[i], so_[i + 1], .021, .021, .018)                                                                                                      # a fold of skin round the root of each tusk
MO = [h(.070, -.330, .270), h(.128, -.336, .185), h(.168, -.312, .100), h(.186, -.262, .040)]; mo_ = catmull(MO, 10)
for i in range(9): b.cap('jaw' if i < 7 else 'head', mo_[i] + V(-.012, -.026, 0), mo_[i + 1] + V(-.012, -.026, 0), .024 - .0012 * i, .024 - .0012 * (i + 1), .025)                 # lower lip, up into the cheek
TRK = [(0, .010, .205), (0, -.150, .325), (0, -.370, .400), (0, -.610, .420), (0, -.820, .470), (0, -.955, .600), (0, -.955, .770), (0, -.845, .885), (0, -.700, .900), (0, -.610, .825)]; TRR = (.106, .116, .106, .094, .083, .074, .065, .056, .048, .042)
TP = catmull([h(*q) for q in TRK], 43); TRAD = np.interp(np.linspace(0, 1, 43), np.linspace(0, 1, 10), TRR); NT = 7
for i in range(NT): B(f'trunk{i}', 'head' if i == 0 else f'trunk{i-1}', TP[i * 6])
for i in range(42): T = unit(TP[i + 1] - TP[i]); u = unit(V(0, 0, 1) - T * T[2]) if abs(T[2]) < .9 else unit(V(0, 1, 0) - T * T[1]); b.slab(f'trunk{min(NT - 1, i // 6)}', TP[i], TP[i + 1], TRAD[i], TRAD[i + 1], u, .90, .03)
tt_ = unit(TP[-1] - TP[-3]); fr_ = unit(np.cross(V(1, 0, 0), tt_)); b.ell(f'trunk{NT-1}', TP[-1] + tt_ * .030 - fr_ * .020, [.020, .036, .015], .018, align(tt_)); b.ell(f'trunk{NT-1}', TP[-1] + tt_ * .022 + fr_ * .024, [.024, .026, .014], .018, align(tt_)); b.cut(f'trunk{NT-1}', TP[-1] + tt_ * .036, [.024, .026, .018], .010, align(tt_))
ER = rot(-8, 38, -14); b.slab('head', h(.200, .075, -.050), h(.290, -.095, -.105), .092, .080, ER @ V(0, 0, 1), .20, .030); b.cut('head', h(.262, -.012, -.050), [.056, .086, .020], .012, ER)          # small ears, close to the head: they must not freeze
# eye: small, wise, a heavy lid half over it, a soft bag below
AT, LK = (.158, .012, .186), unit(V(.62, -.02, .78)); a_ = np.array(AT); yw = 38
b.cut('head', h(*(a_ + LK * .026)), [.074, .056, .036], .034, rot(0, yw, 6)); b.ell('head', h(*(a_ - LK * .040)), [.062, .058, .050], .012, rot(0, yw, 0))
EYES['elder'] = [(-1.10, -.30), (-.66, .18), (-.04, .36), (.58, .28), (1.12, -.14), (.70, -.52), (.04, -.72), (-.66, -.62)]
K.look('elder', at=AT, look=tuple(LK), size=.074, top='#ffae3c', low='#fff0b4', tilt=-2, lid=0, slit=.40, tall=.40, iris=(-.08, -.10, .66), glow=.6)
def lid(rng, off, r, d_, k, q0=0, q1=4):
    """Rolls of skin that follow the outline of the eye: the heavy upper lid, the crease above it, the bag below."""
    q = K.dec[0]; p = catmull([(*EYES['elder'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.10 + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .45 * abs(i - 4) / 4), r * (1 - .45 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .27, .0200, .013, .014); lid((0, 7, 6, 5, 4), -.18, .0090, -.004, .012)
K.nline = catmull([V(0, 1.14, .36), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, 1.06, .10), V(0, .92, -.45), TAIL[0]], 60)
AX = lambda z: V(0, np.interp(z, [-.90, -.5, 0, .3, .55], [.86, .86, .96, 1.08, 1.16]), z); AM = lambda z: np.interp(z, [-.92, -.75, -.3, .25, .50, .62], [30, 58, 72, 76, 62, 30])
for p0, p1 in (((.070, .104, .200), (.116, .120, .186)), ((.116, .120, .186), (.164, .108, .138)), ((.164, .108, .138), (.204, .078, .078))): b.cap('head', h(*p0), h(*p1), .022, .022, .030)      # bone of the brow
K.freeze()
from eyes import alive
def eye_paint(x, y, shape, top='', low='', pupil='', lash='', white=None, slit=.4, tall=.4, iris=(0, 0, .6), edge=.13, glow=.6, spark=1.):
    """Mint ice with a violet rim: old, calm, and lit from far inside."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir; a = np.arctan2(y - iy, x - ix); fib = noise3(np.c_[np.cos(a).ravel() * 5, np.sin(a).ravel() * 5, r.ravel() * .8], 1., 2).reshape(n)
    W = mix(np.broadcast_to(X_('#0b1040'), n + (3,)), X_('#4a3aa0'), smooth(.4, -.7, y)); g = mix(mix(np.broadcast_to(X_('#f4fffa'), n + (3,)), X_('#8dffd8'), smooth(.44, .62, r + .25 * (fib - .5))), X_('#25b9b4'), smooth(.62, .84, r + .25 * (fib - .5))); g = mix(g, X_('#5a3fc0'), smooth(.86, .95, r)); im = smooth(1.03, .97, r); c = mix(W, g, im); e = g * (im * glow)[..., None]; pm = smooth(1.10, .90, r / slit); c = mix(c, X_('#0a0a14'), pm); e = e * (1 - pm)[..., None]; sh = smooth(-.40, .02, d) * smooth(-.10, .25, y); c = c * (1 - .55 * sh)[..., None]; e = e * (1 - .55 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#050d16'), c.shape), c, inn); e = e * inn[..., None]; edge = .085; up = edge * (.55 + .75 * smooth(-.25, .25, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=iris, pupil=(slit, slit), calm=0.5, edge=edge)          # eyes.py: depth, soft pupil, shadow of the lid, wet rim
hero_.eye_paint = eye_paint
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
ICE_, FUR = ([0, .10, .35, .62, .82, .94, 1.], [.80, 1., .96, .86, .58, .26, .0]), ([0, .08, .28, .52, .76, 1.], [.55, 1., .90, .62, .30, .0])
def column(p, d, n, L_, w, bone, pal_, grav=.95, out=.0, mirror=True, m=12, seg=8, flat=.62, ph=0., soft=.8, amp=.09, end=None, prof=ICE_, t0=0., kids=0):
    """One column of the frozen waterfall: pours over an edge, falls, swells where it froze twice, ends in a point."""
    p = np.asarray(p, float); n = unit(np.asarray(n, float)); d = unit(V(*d)); t = np.linspace(0, 1, m); C = [p - n * .020]
    for i in range(1, m): g = unit(lerp(d, V(0, -1, 0) + n * out * (1 - t[i]), smooth(0, .40, t[i]) * grav)); C.append(C[-1] + g * L_ / (m - 1))
    C = np.array(C); C += (np.cross(n, V(0, 1, 0))[None] * np.sin(ph * 2.3 + t * 7.)[:, None] + n[None] * np.cos(ph * 1.7 + t * 6.)[:, None] * .6) * (w * .55 * smooth(.1, .5, t) * (prof is FUR))[:, None]; C[:, 1] = np.maximum(C[:, 1], .012); T = unit3(np.gradient(C, axis=0)); R = np.interp(t, *prof) * (1 + amp * np.sin(ph + t * 15.) * smooth(1., .7, t)) * w; an = np.arange(seg) / seg * 6.283; vv = []
    for i in range(m): nn = unit(n - T[i] * (n @ T[i])); q = np.cross(T[i], nn); vv.append(C[i] + q * (np.cos(an) * R[i])[:, None] + nn * (np.sin(an) * R[i] * flat)[:, None])
    v = np.concatenate(vv); f = np.array([q for i in range(m - 1) for j in range(seg) for q in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])]); g = v[f]; nr = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (nr * (g.mean(1) - np.repeat(C, seg, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(t0 + (1 - t0) * t, seg), np.tile(np.arange(seg) / seg, m), pal_, bone, mirror); so = np.repeat(soft * smooth(.30, .02, t), seg)[:, None]; SOFTV.append(np.c_[v, so]); SOFTV.append(np.c_[v * V(-1, 1, 1), so]) if mirror else None
    for q in range(kids):          # finer strands leave the lock halfway and end where they like
        i = int(m * K.r.uniform(.22, .50)); sg = 1 if (q + int(ph * 7)) % 2 else -1; nn = unit(n - T[i] * (n @ T[i])); e = np.cross(T[i], nn); column(C[i] + e * sg * w * .55 + nn * w * .25, T[i] + e * sg * K.r.uniform(.25, .55) + nn * .12, n, L_ * (1 - t[i]) * K.r.uniform(.70, 1.22), w * K.r.uniform(.36, .50), bone, pal_, grav * .8, out, mirror, 6, 4, .85, ph + q, 0, .05, None, FUR, t[i] * .85)
def wool(p, d, n, L_, w, bone, pal_, i, icy=4, **k):
    """A lock of wool of uneven length; every `icy`th one has frozen right through and hangs as an icicle."""
    k = dict(dict(m=10, seg=6, flat=.60), **k); z = K.r.uniform()
    if icy and (i * 7 + int(L_ * 100)) % icy == 0: k.update(m=9, seg=6, flat=.85); return column(p, d, n, L_ * lerp(.80, 1.18, z), w * .62, bone, 'icicle', ph=i * 1.9, prof=ICE_, amp=.14, **k)
    column(p, d, n, L_ * lerp(.62, 1.16, z), w * lerp(.80, 1.10, K.r.uniform()), bone, pal_, ph=i * 1.9, prof=FUR, kids=1 + (i % 2), **k)
def facet(V_, tt, xx, pal_, bone, mid):
    """Loose triangles with sharp edges, turned outward from `mid`."""
    v = np.array(V_); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - mid)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; add(v, f, tt, xx, pal_, bone)
bone_at = lambda z: 'chest' if z > .12 else 'spine' if z > -.32 else 'hips'
def tube(pts, r, pal_, bone, seg=6, closed=False):
    C = np.asarray(pts, float); m = len(C); T = unit3(np.gradient(C, axis=0)) if not closed else unit3(np.roll(C, -1, 0) - np.roll(C, 1, 0)); r = np.broadcast_to(r, m); a = np.arange(seg) / seg * 6.283; u = unit3(np.cross(T, V(.31, .52, .79))); w = np.cross(T, u); v = (C[:, None] + (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); M = m if closed else m - 1; f = np.array([q for i in range(M) for j in range(seg) for q in ([i * seg + j, (i + 1) % m * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) % m * seg + j, (i + 1) % m * seg + (j + 1) % seg])]); g = v[f]; nr = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (nr * (g.mean(1) - np.repeat(C, seg, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(np.linspace(0, 1, m), seg), np.zeros(m * seg), pal_, bone)
# ================= HIS RING: tusks of old ice. Down, out, forward, and across each other
TUSK = [(.150, -.250, .235), (.262, -.372, .330), (.450, -.545, .455), (.580, -.745, .650), (.560, -.900, .890), (.400, -.965, 1.090), (.170, -.910, 1.180), (-.050, -.770, 1.170), (-.185, -.600, 1.100)]; TK = [catmull([h(*q) for q in TUSK], 120)]
for sg, dy, L in ((1, 0, 9), (-1, -.075, 9)):
    pts = [h(*(np.array(q) * V(sg, 1, 1) + V(0, dy * smooth(3, 7, i), .03 * (sg < 0) * smooth(3, 7, i)))) for i, q in enumerate(TUSK)]; v, f, t = sweep(pts, np.array([.070, .074, .070, .062, .052, .041, .029, .016, .002]), n=52, seg=14, up=(0, 1, .2)); xx = np.r_[np.tile(np.arange(14) / 14, 52), 0]; g = v[f[0]]; add(v, f, t, xx, 'tusk', 'head')
# ================= the mountain: clear hewn ice, and what it has kept
def crystal(base, top, rb, rt, seed, m=7, broken=False):
    """A hewn block with a shoulder and a broken summit. Returns the hull: corner points of its flat triangles, outward."""
    r_ = np.random.default_rng(seed); base, top = V(*base), V(*top); q = []
    for y_, s_, k in ((0, 1., m), (.34, .97, m), (.68, .72, m - 1), (.97, .47, 6)) if broken else ((0, 1., m), (.34, .97, m), (.68, .66, m - 1), (.93, .26, 4), (1., .10, 3)): a = (np.arange(k) + r_.uniform(0, 1) + r_.uniform(-.22, .22, k)) / k * 6.283; R = lerp(np.array(rb), np.array(rt), y_) * s_; j = r_.uniform(.86, 1.10, k); q.append(lerp(base, top, y_) + np.c_[np.cos(a) * R[0] * j, r_.uniform(-.05, .05, k) * (y_ < .95) * np.linalg.norm(top - base) + (r_.uniform(-.10, .02, k) * (y_ > .95)) * np.linalg.norm(top - base) * .5, np.sin(a) * R[1] * j])
    q = np.vstack(q); H_ = ConvexHull(q); F_ = H_.simplices; v = q[F_]; nr = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); fl = (nr * (v.mean(1) - q.mean(0))).sum(1) < 0; v[fl] = v[fl][:, ::-1]; return v
HULL = []; BLK = [((0, .54, -.08), (-.03, 1.90, -.04), (.340, .330), (.36, .34), 4, 'spine'), ((0, .90, -.74), (-.02, 1.46, -.94), (.190, .160), (.17, .14), 23, 'hips')]
for sg in (-1, 1):          # they stand shoulder to shoulder, no two alike, and their feet are hidden in the wool
    for k_, (ba, to, r_, bn) in enumerate((((.215, .98, .27), (.330, 1.66, .27), .170, 'chest'), ((.275, .58, .11), (.420, 1.34, .13), .165, 'spine'), ((.265, .56, -.10), (.500, 1.62, -.10), .175, 'spine'), ((.285, .58, -.30), (.430, 1.22, -.36), .160, 'spine'), ((.205, .66, -.47), (.330, 1.72, -.56), .175, 'hips'), ((.190, .84, -.66), (.330, 1.30, -.78), .135, 'hips'))): g_ = np.random.default_rng(400 + k_ * 2 + (sg > 0)); q_ = g_.uniform(.90, 1.12, 3); BLK.append((V(*ba) * V(sg, 1, 1), V(to[0] * sg * q_[0], lerp(to[1], to[1] * q_[1], .7), to[2]), (r_ * q_[2], r_ * .92), (r_ * .92, r_ * .84 * q_[0]), 410 + k_ * 2 + (sg > 0), bn))
for ba, to, rb, rt, sd, bn in BLK: v = crystal(ba, to, rb, rt, sd, broken=sd == 4); HULL.append((v, bn))
for i, (c0, L_, w, lean) in enumerate((((.330, 2.50, .12), .27, .090, .35), ((-.330, 2.32, .06), .22, .072, -.40), ((-.100, 2.80, -.10), .16, .054, -.10), ((.400, 2.08, .22), .15, .048, .6), ((.0, 1.92, -.56), .19, .066, .2), ((.15, 1.94, -.46), .11, .040, -.2))):          # pieces of the summit that have come loose and stay in the air
    B(f'orb{i}', 'spine' if i < 4 else 'hips', V(*c0)); u = unit(V(lean, 1, rj(.2))); v = crystal(V(*c0) - u * L_ * .5, V(*c0) + u * L_ * .5, (w, w * .9), (w * .8, w * .8), 50 + i, 5); HULL.append((v, f'orb{i}'))
def cliff(c0, u, L_, w, sd, bn, m=6, edge=.0032):
    u = unit(V(*u)); c0 = V(*c0); v = crystal(c0 - u * L_ * .5, c0 + u * L_ * .5, (w, w * .62), (w * .86, w * .55), sd, m); HULL.append((v, bn))
# HIS POWER: whole cliffs have cracked off the mountain and hang there, leaning outward, with their splinters round them
for i, (c0, u, L_, w) in enumerate((((.60, 2.00, -.42), (.52, 1, -.10), .62, .150), ((.78, 1.66, -.86), (.80, 1, -.34), .50, .125), ((.40, 2.42, -.40), (.34, 1, -.20), .42, .095), ((-.62, 1.98, -.40), (-.52, 1, -.10), .60, .145), ((-.60, 2.42, .02), (-.40, 1, .10), .40, .090), ((.10, 2.04, -1.12), (.10, 1, -.62), .52, .130), ((-.46, 1.66, -1.16), (-.55, 1, -.60), .40, .100), ((.52, 1.50, -1.36), (.55, 1, -.85), .32, .080))):
    bn = f'orb{10 + i}'; B(bn, 'spine' if c0[2] > -.6 else 'hips', V(*c0)); cliff(c0, u, L_, w, 70 + i, bn); u_ = unit(V(*u)); e1 = unit(np.cross(u_, V(.2, .1, 1))); e2 = np.cross(u_, e1); g0 = V(*c0) - u_ * L_ * .40; tube([g0 + (e1 * K.r.uniform(-.8, .8) + e2 * K.r.uniform(-.5, .5)) * w * .6 + u_ * L_ * .14 * m for m in range(5)], [.007, .006, .0045, .003, .0008], 'crack', bn, 5)
    for k in range(3): o = unit(V(*u) + V(rj(.7), rj(.4), rj(.7))); cliff(V(*c0) + o * (L_ * K.r.uniform(.45, .72)) + V(0, .05, 0), o, L_ * K.r.uniform(.14, .30), w * K.r.uniform(.16, .30), 90 + i * 5 + k, bn, 4, 0)
# the source: the place on the summit where they broke off. Light runs down from it through fresh cracks, and shines out of the broken undersides
def skin_of(v, p, d): n_ = unit3(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])); q = n_ @ d; t = ((v[:, 0] - p) * n_).sum(1) / np.where(np.abs(q) < 1e-6, 1e-6, q); t = t[q > 1e-4].min(); return p + d * (t + .003)
V0 = HULL[0][0]; CX = V(-.03, 0, -.02)
for i, a in enumerate((.35, 1.35, 2.25, 3.40, 4.40, 5.50)):
    pts, aa = [], a
    for k in range(11): y = 1.82 - .050 * k * (1.20 if i % 2 else 1.); aa += K.r.choice([-1, 1]) * K.r.uniform(.03, .16); pts.append(skin_of(V0, CX + V(0, y, 0), V(np.sin(aa), 0, np.cos(aa))))
    n_ = len(pts); tube(np.array(pts), .0095 * (1 - np.linspace(0, 1, n_)) ** .8 + .0008, 'crack', 'spine', 5)
    for k in (4, 8): q = [pts[k]]; ab = np.arctan2(*(pts[k] - CX)[[0, 2]]); sg = 1 if (i + k) % 2 else -1; [q.append(skin_of(V0, CX + V(0, pts[k][1] - .035 * (m + 1), 0), V(np.sin(ab + sg * .10 * (m + 1)), 0, np.cos(ab + sg * .10 * (m + 1))))) for m in range(4)]; tube(np.array(q), .0045 * (1 - np.linspace(0, 1, 5)) + .0006, 'crack', 'spine', 4)
# and the ground answers: ice stands up round his feet (only for the picture; in the game every step leaves frost)
B('perch', 'root', V(0, 0, 0))
for i in range(34):
    fx, fz = ((.30, .62), (-.30, .62), (.30, -.66), (-.30, -.66))[i % 4]; a = i * 2.4; R_ = .22 + .24 * K.r.uniform() ** 1.3; o = V(np.sin(a), 0, np.cos(a)); q = V(fx * 1.05, 0, fz) + o * R_
    if min(np.hypot(q[0] - x_, q[2] - z_) for x_, z_ in ((.30, .62), (-.30, .62), (.30, -.66), (-.30, -.66))) < .17: continue
    L_ = np.interp(R_, [.2, .3, .46], [.12, .26, .07]) * K.r.uniform(.6, 1.25); u = unit(V(o[0] * .45, 1, o[2] * .45)); c0 = q + V(0, L_ * .42, 0); w = L_ * .14 + .010; v = crystal(c0 - u * L_ * .5, c0 + u * L_ * .5, (w, w * .8), (w * .7, w * .6), 200 + i, 5); g = v.reshape(-1, 3); add(g, np.arange(len(g)).reshape(-1, 3), np.clip((g @ u - (c0 - u * L_ * .5) @ u) / L_, 0, 1), np.repeat(K.r.uniform(0, 1, len(v)), 3), 'ice', 'perch')
def frame(f_, up=(0, 1, 0)): z = unit(V(*f_)); x = unit(np.cross(V(*up), z)); return np.stack([x, np.cross(z, x), z], 1)
WC, SC, DC = V(0, 1.28, -.05), V(0, 1.86, -.03), V(0, .98, -.34)
def grow(base, d, L_, w, sd, bn, pal_='heart', m=6):
    """One opaque crystal with a lit root."""
    d = unit(V(*d)); base = V(*base); v = crystal(base, base + d * L_, (w, w * .8), (w * .86, w * .70), sd, m); g = v.reshape(-1, 3); add(g, np.arange(len(g)).reshape(-1, 3), np.clip((g - base) @ d / L_, 0, 1), np.repeat(K.r.uniform(0, 1, len(v)), 3), pal_, bn)
# THE SOURCE: the heart of the glacier. Where the summit broke off, the oldest ice stands open: one tall spire and a crown of smaller ones, lit from inside, still growing
grow((0, 1.30, -.04), (.04, 1, .03), 1.08, .118, 300, 'spine', m=7)
for i in range(11): a = i * 2.39996 + .4; el = np.radians((74, 60, 48, 66)[i % 4]); grow((np.sin(a) * .06, 1.58 - .012 * i, -.04 + np.cos(a) * .06), (np.sin(a) * np.cos(el), np.sin(el), np.cos(a) * np.cos(el)), (.62, .52, .40, .46)[i % 4] * K.r.uniform(.88, 1.1), (.066, .058, .050, .054)[i % 4], 301 + i, 'spine')
for i in range(6): a = i * 1.0472 + .3; grow((np.sin(a) * .05, .92 + .05 * (i % 3), -.05 + np.cos(a) * .05), (np.sin(a) * .8, .75, np.cos(a) * .8), .42, .060, 320 + i, 'spine')
# and it breaks out: along the edge where the ice leaves the wool new crystals push through, bigger towards the shoulder
for i in range(9):
    z = lerp(.30, -.62, i / 8); g_ = (.30, .20, .38, .24, .33, .18, .30, .22, .26)[i]
    for sg in (-1, 1): p_, n_ = K.hit(V(0, 1.02 + .05 * np.sin(i * 2.3), z), V(sg, .10, 0), .8); grow(p_ - n_ * .06, n_ * .78 + V(0, .80, -.25) + V(0, rj(.15), rj(.25)), (g_ + .06) * K.r.uniform(.85, 1.15), .030 + .070 * g_, 330 + 2 * i + (sg > 0), 'chest' if z > .1 else 'spine' if z > -.45 else 'hips', 'spike', 6)
# ================= the waterfall: pours out from under the ice, freezes, turns into light
def skinpt(z, a): r = np.radians(a * AM(z)); return K.hit(AX(z), V(np.sin(r), np.cos(r), 0), .7)
def rim(s_):
    """s_: 0 middle of the breast, 1 middle of the rump. Returns centre and direction for K.hit."""
    a, b_ = .27, .75
    if s_ < a: q = s_ / a * np.pi / 2; return .30, V(np.sin(q), 0, np.cos(q))
    if s_ < b_: return lerp(.30, -.50, (s_ - a) / (b_ - a)), V(1, 0, 0)
    q = (1 - s_) / (1 - b_) * np.pi / 2; return -.50, V(np.sin(q), 0, -np.cos(q))
def lock(z, y, dx, dz, L_, w, bn, pal_, i, out=.35, cx=0.):
    p, n = K.hit(V(cx, y, z), unit(V(dx, .0, dz)), .8); n = unit(n * V(1, .25, 1)); wool(p, n * .8 + V(0, .10, 0), n, min(L_, p[1] - .03), w, bn, pal_, i, out=out, mirror=abs(dx) > .06)
for r_, (y, L_, w, m_) in enumerate(((.76, .58, .040, 14), (.93, .60, .042, 13), (1.09, .60, .043, 12), (1.24, .56, .042, 11), (1.35, .46, .038, 9))):                                    # in front: over breast, shoulder and foreleg
    for i in range(m_): a = lerp(.0 if r_ < 4 else .5, 1.62 - .10 * (r_ > 1), (i + .5 * (r_ % 2)) / m_); lock(.36 - .02 * r_, y + .02 * np.sin(i * 2.1), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.7 + r_)), w, 'chest', 'fall2' if r_ == 0 else 'fall', i + r_)
for r_, (y, L_, w, m_) in enumerate(((.70, .52, .040, 12), (.86, .56, .042, 12), (1.02, .54, .042, 10), (1.13, .44, .038, 7))):                                                                 # behind: over rump and hind leg
    for i in range(m_): a = lerp(1.30, np.pi, (i + .5 + .5 * (r_ % 2)) / m_); lock(-.60, y + .02 * np.sin(i * 1.7), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.3 + r_)), w, 'hips', 'fall2' if r_ == 0 else 'fall', i + r_)
for i in range(14): z = lerp(.26, -.44, i / 13); wool(V(.270 + .05 * np.sin(np.pi * i / 13), .690, z), V(.6, -.2, 0), V(1, 0, 0), .36 + .06 * np.sin(i * 2.4), .034, 'spine', 'fall2', i, 3, out=.2, m=9)                     # a fringe under the ice
for i in range(9): r = np.radians(lerp(-66, 66, i / 8)); p, n = K.hit(V(0, 1.05, .34), V(np.sin(r), 1., -.30 + .25 * abs(np.sin(r))), .7); K.ball(p + n * .015, .080 + .014 * np.sin(i * 1.9), 'snow', 'chest', False, (1.2, .50, 1.1), align(n))          # snow where the ice comes out of the shoulders
for r_, (t, L_, w) in enumerate(((.10, .66, .042), (.38, .56, .040), (.66, .42, .036))):                                                                                    # neck and throat
    for i in range(10):
        a = lerp(.55, np.pi, (i + .5 * (r_ % 2)) / 9.5)
        if a <= np.pi: p, T, n = K.aim(K.nline, t, a, .8); wool(p, -T * .4 + V(0, -.6, 0) + n * .45, n, L_ * np.interp(a, [.4, 1.2, 2.2, 3.14], [.8, 1., 1.1, 1.]) * K.r.uniform(.92, 1.08), w, 'neck' if t > .3 else 'chest', 'hair', i, 6, out=.25, mirror=np.sin(a) > .05)
DO = h(0, .30, -.075)
for r_, (el, L_, w, m_) in enumerate(((76, .30, .026, 11), (44, .36, .028, 13), (12, .36, .028, 11))):                                                                          # the head: wool runs off the dome to both sides of the face
    for i in range(m_):
        a = np.radians(lerp((20, 30, 64)[r_], 180, (i + .5 * (r_ % 2)) / (m_ - .5))); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)); p, n = K.hit(DO, d, .5); wool(p, V(d[0] * 1.2 + .25, -.30, d[2] * .7), n, L_ * np.interp(a, [.3, 1., 3.14], [.60, 1., 1.]), w, 'head', 'hair', i, 7, out=.30, mirror=np.sin(a) > .05, m=8, seg=6)
for i in range(7): a = np.radians(lerp(-46, 46, i / 6)); p, n = K.hit(h(0, .36, -.04), V(np.sin(a) * .7, .75, np.cos(a) * .55), .4); wool(p, V(np.sin(a) * .9, .25, .8), n, (.16, .22, .19, .26, .20, .23, .15)[i], .022, 'head', 'hair', i + 1, 0, out=.25, mirror=False, m=8, seg=6)          # forelock
for r_, (y_, L_, w) in enumerate(((-.17, .30, .028), (-.04, .30, .028))):
    for i in range(6): z = lerp(.015, -.17, i / 5) - .012 * r_; p, n = K.hit(h(0, y_, z), V(1, -.12, 0), .5); wool(p, V(.35, -1, -.25), n, L_, w, 'head', 'hair', i, 5, out=.1, m=8, seg=6)
for i in range(9): z_ = .15 - i * .028; p, n = K.hit(h(0, -.27, z_), V((.15, .75, .35)[i % 3], -.7, 0), .4); wool(p, V(.1, -1, -.05), n, .25 - .010 * i, .022, 'jaw', 'hair', i, 4, m=8, seg=6)          # beard
BR = catmull([h(.050, .098, .262), h(.112, .132, .235), h(.166, .124, .172), h(.214, .092, .100)], 14)                                                          # brows of rime
for i, t in enumerate(np.linspace(0, .92, 7)):                                                                                                         # tail
    o = catmull(TAIL, 60)[int(t * 59)]
    for a in np.linspace(0, np.pi, 4): d = V(np.sin(a), 0, -np.cos(a)); wool(o + d * .035, V(0, -1, 0) + d * .5, d, .32, .026, f'tail{min(3, int(t * 4))}', 'fall', i, 6, mirror=np.sin(a) > .05, m=8)
# ================= clear ice and light: two see-through skins
def cloths(ix, nb):
    side = lambda q, c: ix[q[:-1] + c] if q[-1] in 'RL' else ix[q]; T = np.concatenate([v for v, _ in HULL]); bi = np.concatenate([np.full(len(v), ix[bn]) for v, bn in HULL]); m = len(T); S = 2048
    ar = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); order = np.argsort(-ar); T, bi, ar = T[order], bi[order], ar[order]; m1, m2 = min(m, 112), min(m, 368); uv = np.zeros((m, 3, 2)); px, tri_, A, B_ = [], [], [], []
    for i0, i1, c_, y0 in ((0, m1, 128, 0), (m1, m2, 64, 7 * 128), (m2, m, 26, 7 * 128 + 8 * 64)):
        per = S // c_; pad = 3 / c_; lo, hi = pad, 1 - pad; k_ = np.arange(i1 - i0); ox, oy = (k_ % per) * c_, y0 + (k_ // per) * c_; assert oy.max(initial=0) + c_ <= S, (m, oy.max()); uv[i0:i1] = (np.stack([ox, oy], 1)[:, None] + np.array([(lo, lo), (hi, lo), (lo, hi)])[None] * c_) / S; yy, xx = np.mgrid[0:c_, 0:c_]; a = np.clip(((xx + .5) / c_ - lo) / (hi - lo), -.03, 1.03).ravel(); b_ = np.clip(((yy + .5) / c_ - lo) / (hi - lo), -.03, 1.03).ravel()
        px.append(((oy[:, None] + yy.ravel()) * S + ox[:, None] + xx.ravel()).ravel()); tri_.append(np.repeat(i0 + k_, c_ * c_)); A.append(np.tile(a, i1 - i0)); B_.append(np.tile(b_, i1 - i0))
    ok, i_, A, B_ = np.concatenate(px), np.concatenate(tri_), np.concatenate(A)[:, None], np.concatenate(B_)[:, None]; uv = uv.reshape(-1, 2); P = T[i_, 0] * (1 - A - B_) + T[i_, 1] * A + T[i_, 2] * B_; nr = unit3(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])); N = nr[i_]
    hg = lambda a, b__, c__: (ar / np.maximum(1e-6, np.linalg.norm(T[:, c__] - T[:, b__], axis=1)))[i_] * a; de = np.minimum(np.minimum(hg((1 - A - B_)[:, 0].clip(0), 1, 2), hg(A[:, 0].clip(0), 0, 2)), hg(B_[:, 0].clip(0), 0, 1)); lo_ = np.minimum(1., np.sqrt(ar)[i_] / .20); ch = noise3(P, 17., 3); chip = smooth(.013, .0, de / (.30 + .70 * lo_) + .030 * (.60 - ch).clip(0)) * smooth(.44, .66, ch)          # distance to the edge of the face: chipped, broken, never a ruled line
    f = N @ unit(V(.45, .65, .60)); h_ = np.clip((P[:, 1] - .60) / 1.55, 0, 1); c = ramp(['#071a8c', '#0c3fe0', '#1590ff', '#5fe0ff'], np.clip(h_ * .66 + .30 * f + .02, 0, 1)); v1, v2, e = cracks(P, .20, 3, .08); cr = smooth(.008, .001, e) * smooth(.55, .70, noise3(P, 5., 2)) * .5; mi = noise3(P * V(1, .5, 1), 7., 3); milk = smooth(.52, .72, mi); fa = noise3(np.round(N * 40.) * 1.37 + .5, 1., 1); c = c * (.66 + .70 * fa)[:, None]; strat = smooth(.60, .72, noise3(P * V(.6, 9., .6), 1., 2)); c = mix(c, c * V(.45, .65, .95), strat * .45); al = .90 + .06 * milk + .16 * (fa - .5); c = mix(c, X_('#4fb4ff'), .28 * milk); c = mix(c, FOAM, cr * .8); al = al + .2 * cr; em = c * (.20 + .10 * milk)[:, None]
    for L_, col, r_ in ((WC, LAMP, .46), (SC, LAMP2, .36), (DC, LAMP, .30)): gl = np.exp(-(np.linalg.norm(P - L_, axis=1) / r_) ** 2); c = mix(c, col, gl * .34); em += col * (gl * .46)[:, None]; al = al - .16 * gl
    tips = np.array([bn_.startswith('orb') for v_, bn_ in HULL for _ in v_])[order][i_]; al = np.where(tips, al - .16, al); c = mix(c, X_('#c9f6ff'), chip * .75); em = em + X_('#8fe8ff') * (chip * .16)[:, None]; al = np.clip(al + .2 * chip, 0, .97); sn = smooth(.55, .72, N[:, 1] + .25 * (noise3(P, 12., 2) - .5)); c = mix(c, SNOW, sn * .85); al = lerp(al, .90, sn * .8); em *= (1 - sn)[:, None]
    I = np.zeros((S, S, 4)); E = np.zeros((S, S, 3)); I.reshape(-1, 4)[ok] = np.c_[srgb(c.clip(0, 1)), al]; E.reshape(-1, 3)[ok] = srgb(em.clip(0, 1)); im = lambda q, *a_: Image.fromarray((q.clip(0, 1) * 255 + .5).astype(np.uint8), *a_); W = np.zeros((3 * m, nb), np.float32); W[np.arange(3 * m), np.repeat(bi, 3)] = 1; clear = dict(name='ice', v=T.reshape(-1, 3), n=np.repeat(nr, 3, 0), uv=uv, f=np.arange(3 * m).reshape(-1, 3), w=W, color=im(I, 'RGBA'), emit=im(E), rough=.42, double=True, blend=True)
    n_, k_ = 90, 9; s_ = np.linspace(.0, 1., n_); top = []; nn = []; wv = np.zeros((n_, nb), np.float32)
    for j, q in enumerate(s_): z, d = rim(q); n = d; r0 = .40 if .27 < q < .75 else .36; top.append(V(0, .40 + .05 * np.sin(q * 40), z) + d * V(.40, 1, .36) + 0 * n); nn.append(n); z_ = p[2]; a1, a2 = smooth(.02, .22, z_), smooth(-.22, -.42, z_); wv[j, ix['chest']] = a1; wv[j, ix['hips']] = a2; wv[j, ix['spine']] = 1 - a1 - a2
    r = np.linspace(0, 1, k_); top, nn = np.array(top), np.array(nn); G = top[:, None] + V(0, -.40, 0) * r[None, :, None] + nn[:, None] * (.05 * r[None] + .028 * r[None] * np.sin(s_[:, None] * 85 + r[None] * 2.))[..., None]; f = np.array([q for i in range(n_ - 1) for j in range(k_ - 1) for q in ([i * k_ + j, (i + 1) * k_ + j, i * k_ + j + 1], [i * k_ + j + 1, (i + 1) * k_ + j, (i + 1) * k_ + j + 1])]); uu, vv = np.meshgrid(np.linspace(.002, .998, n_), np.linspace(.004, .996, k_), indexing='ij'); v = G.reshape(-1, 3); Sw, Sh = 1536, 256; u, w = np.meshgrid((np.arange(Sw) + .5) / Sw, (np.arange(Sh) + .5) / Sh); q = np.c_[u.ravel() * 95, w.ravel() * .9, 0 * u.ravel() + 3]; a = noise3(q, 1., 3).reshape(Sh, Sw); a2 = noise3(q * V(.22, .5, 1), 1., 2).reshape(Sh, Sw); ln = .50 + .75 * smooth(.35, .62, a2); al = np.clip((.10 + 1.05 * smooth(.42, .68, a)) * smooth(0, .22, w) * smooth(1., .30, w / ln), 0, .85); co = ends(np.clip(w / ln * .95 + .2 * (a2 - .5), 0, 1).ravel()).reshape(Sh, Sw, 3)
    light = dict(name='veil', v=np.vstack([v, v * V(-1, 1, 1)]), uv=np.vstack([np.c_[uu.ravel(), vv.ravel()]] * 2), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([np.repeat(wv, k_, 0)] * 2), color=im(np.dstack([srgb(co), al]), 'RGBA'), emit=im(srgb(co * .85)), rough=.6, double=True, blend=True); light['n'] = kit_.normals(light['v'], light['f']); return [clear]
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
MP = np.vstack([catmull([h(0, .34, .03), h(0, .24, .12), h(0, .13, .225), h(0, .03, .280)], 24)[:-1], TP[3:]]); ML = np.r_[0, np.cumsum(np.linalg.norm(np.diff(MP, axis=0), axis=1))]; MT = cKDTree(MP); MG = unit3(np.gradient(MP, axis=0)); MF = np.cross(V(1, 0, 0), MG); MF = MF * np.sign(MF[30] @ V(0, 0, 1))
def along(tree, L, X, G, P, k=16, sg=.045):
    """Length along a bent line for points on the skin round it, blended over the nearest pieces so that it never jumps."""
    d, j = tree.query(P, k=k, workers=-1); w = np.exp(-(d ** 2 - d[:, :1] ** 2) / (2 * sg ** 2)); return (w * (L[j] + ((P[:, None] - X[j]) * G[j]).sum(2))).sum(1) / w.sum(1), j[:, 0]
def crack_line(P):
    """The crack in the glacier goes on through him: from the forehead down the trunk, thinner and thinner, with side cracks. Returns the crack and the light under the skin round it."""
    l, j = along(MT, ML, MP, MG, P); fr = ((P - MP[j]) * MF[j]).sum(1) > -.01; x = P[:, 0]; nz = lambda q, s_: noise3(np.c_[q * s_, 0 * q + 3.7, 0 * q], 1., 2) - .5; tri = lambda q: 2 * np.abs(2 * (q % 1) - 1) - 1; way = lambda q: .070 * nz(q, 4.5) + .034 * nz(q, 13.) + .0035 * tri(q * 17 + 3 * nz(q, 6.)); L_ = 1.42; k = np.clip(l / L_, 0, 1); open_ = .35 + 1.5 * smooth(.35, .75, nz(l + 5, 7.) + .5)
    d = np.abs(x - way(l)) - lerp(.0066, .0010, k ** .7) * open_; d = np.where((l > .02) & (l < L_), d, 9.)          # a cleft that opens and closes, no lightning
    for i, l0 in enumerate((.10, .16, .21, .28, .34, .43, .52, .63, .76, .92)): sg = 1 if (i * 3) % 4 < 2 else -1; Lb = lerp(.10, .05, l0) * (.7 + .6 * (i * .618 % 1)); q = (l - l0) / Lb; d = np.minimum(d, np.where((q > 0) & (q < 1), np.abs(x - way(l0) - sg * Lb * (.95 * q - .30 * q * q) - .018 * (nz(l + i, 16.))) - .0026 * (1 - q), 9.))
    return smooth(.0018, -.0010, d) * fr, np.exp(-(np.maximum(d, 0) / .015) ** 2) * fr * lerp(1., .5, k)
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .55); big = noise3(P, 3., 3); c = mix(INK * np.ones((n, 3)), PETROL, smooth(-.4, .7, N[:, 1] + (big - .5)))
    D, J = TT.query(P, workers=-1); TG = unit3(np.gradient(TP, axis=0)); sl_ = np.linalg.norm(np.diff(TP, axis=0), axis=1).mean(); tr = np.clip(along(TT, np.arange(43.), TP, TG / sl_, P, 10)[0], 0, 42) / 42.; hd = np.linalg.norm(P - HC, axis=1) < .62; tm = smooth(.05, .0, D - TRAD[J]) * smooth(.02, .12, tr); face = np.maximum(hd * smooth(.02, .12, z) * smooth(.40, .20, y), tm)
    sk = ramp(['#1d2f86', '#223a98', '#2f5cc0', '#4f9fdc', '#8fe6e0', '#dcfff2'], np.clip(tr * tm + .0, 0, 1)); sk = sk * (1 + .30 * (noise3(P, 9., 3) - .5) + .26 * (N[:, 1]))[:, None]; c = mix(c, sk, face); wr = .5 + .5 * np.cos(tr * 6.283 * 27 + 2.2 * noise3(P, 6., 2)); wr = wr ** 4 * smooth(.25, .65, noise3(P, 9., 2)); c = c * (1 - .34 * wr * tm * smooth(.05, .2, tr))[:, None]; hm -= .0045 * wr * tm * smooth(.05, .2, tr); tip = smooth(.86, 1., tr) * tm; em += LAMP * (tip * .30)[:, None]
    ear = hd * smooth(.215, .235, x) * smooth(.03, -.02, z) * (y < .11) * (y > -.20); c = mix(c, mix(X_('#16226a'), X_('#3a5cc4'), smooth(.215, .30, x) * smooth(.12, -.18, y)), ear)
    for e_ in s.dec: A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = A - e_['o']; u, v = d @ e_['u'] / e_['z'], d @ e_['v'] / e_['z']; r = np.hypot(u * .8, v); near = (np.linalg.norm(d, axis=1) < e_['z'] * 4) * 1.; c = mix(c, X_('#5f8cf0'), smooth(2.7, 1.3, r) * near * .55); c = mix(c, X_('#080a26'), smooth(1.24, .95, np.hypot(u * .85, (v + .1) * 1.25)) * near * .85); ln = lambda f_, w_: smooth(w_, w_ * .25, np.abs(f_)); w_ = np.maximum.reduce([ln(np.hypot(u * .72, v + .1) - k_, .055) * smooth(-.15, -.5, v) * smooth(1.7, .9, np.abs(u)) for k_ in (1.16, 1.52)]) * near; c = c * (1 - .42 * w_)[:, None]; hm -= .0030 * w_
    qb = np.min([np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - q - V(0, .012, 0), axis=1) for q in BR[::1]], 0); sb = noise3(np.c_[P[:, 0] * 26, P[:, 1] * 70, P[:, 2] * 26], 1., 3); br_ = smooth(.036, .008, qb + .040 * (sb - .5)) * hd; c = mix(c, X_('#d8f2ff'), br_ * .80); hm += .0035 * br_ * sb          # rime on the bone of the brow
    st, ha_ = crack_line(P); on = np.maximum(face, hd * (z > 0)); st, ha_ = st * on, ha_ * on; c = mix(c, X_('#2f8ff0'), ha_ * .38); c = mix(c, X_('#0b1c66'), smooth(.45, .92, ha_) * (1 - st) * .70); c = mix(c, X_('#8ff5e2'), st); em = em * (1 - st)[:, None] + LAMP * (st * .80)[:, None] + X_('#3aa8ff') * (ha_ * (1 - st) * .10)[:, None]; hm -= .0055 * st
    dm = np.min([np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - q, axis=1) for q in catmull(MO, 40)], 0); ml = smooth(.0095, .0025, dm); c = mix(c, X_('#070a2c'), ml * .92); em = em * (1 - ml)[:, None]; hm -= .007 * ml; c = mix(c, X_('#6f9cf4'), smooth(.055, .025, np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(.186, -.112, .160), axis=1)) * .25)          # mouth line, light on the cheek
    cap = smooth(.36, .43, y + .10 * (noise3(P, 13., 3) - .5) - .25 * np.maximum(0, z)) * hd * (1 - st); c = mix(c, mix(SNOWB, SNOW, smooth(-.2, .6, N[:, 1])), cap); hm = hm * (1 - cap) + .006 * cap
    bd = smooth(.27, .20, np.abs(P[:, 0])) * smooth(.30, .22, P[:, 2] + .10 * (noise3(P, 9., 2) - .5)) * smooth(-.46, -.36, P[:, 2] + .10 * (noise3(P, 9., 2) - .5)); ice_ = mix(X_('#10246e'), X_('#2f7fd0'), smooth(.3, .8, noise3(P * V(1, .6, 1), 7., 3))); em2 = X_('#2a6fd8') * np.full((n, 1), .30)
    for L_, col, r_ in ((WC, LAMP, .36), (DC, LAMP, .30)): g = np.exp(-(np.linalg.norm(P - L_, axis=1) / r_) ** 2); ice_ = mix(ice_, col, g * .22); em2 = em2 + col * (g * .20)[:, None]
    c = mix(c, ice_, bd); em = em * (1 - bd)[:, None] + em2 * bd[:, None]; hm *= 1 - bd; ro = lerp(ro, .25, bd)
    low = smooth(.75, .05, P[:, 1]) * (1 - face); c = mix(c, ramp(['#152063', '#2a54b4', '#6fd8dc'], low), low * .85); ri = smooth(.60, .70, noise3(P * V(1, .35, 1), 22., 2)) * smooth(.45, .10, P[:, 1]) * (1 - face); c = mix(c, FOAM, ri * .5); return c, hm, ro, em
K.coat('#152063', '#152063', '#2a48a8')
# ================= pose: he walks. One foot tests the snow before it gets the weight
def step(J, n, dz, dy=0.):
    """Two-bone leg: moves the foot dz along the ground and keeps it flat."""
    r = lambda v, a: V(0, v[1] * np.cos(a) - v[2] * np.sin(a), v[1] * np.sin(a) + v[2] * np.cos(a)); g = lambda q: (lambda w: [w[1] - dy, w[2] - dz])(r(J[1] - J[0], q[0]) + r(J[2] - J[1], q[0] + q[1]) - (J[2] - J[0])); a, c_ = fsolve(g, [0., 0.]); K.pose[n[0] + 'a' + n[1]] = [a, 0, 0]; K.pose[n[0] + 'b' + n[1]] = [c_, 0, 0]; K.pose[n[0] + 'c' + n[1]] = [-a - c_, 0, 0]
K.pose = dict(neck=[.03, .14, 0], head=[.0, .24, .03], trunk1=[0, 0, -.03], trunk2=[0, 0, -.05], trunk3=[0, -.06, -.04], trunk4=[0, -.10, 0], trunk5=[0, -.10, 0], trunk6=[0, -.10, 0], tail1=[0, 0, .10])
step(FR, 'fR', .12); step(FR, 'fL', -.10); step(BK, 'bR', -.10); step(BK, 'bL', .10)
dense_unwrap([(2.1, lambda c: (c[:, 2] > .80) & (c[:, 1] > 1.02) & (np.linalg.norm(c - HC, axis=1) < .62)), (1.7, lambda c: TT.query(c)[0] < .20), (.62, lambda c: (c[:, 1] > .45) & (c[:, 1] < 1.25) & (np.abs(c[:, 0]) < .33) & (c[:, 2] < .7) & (c[:, 2] > -.8))])
from wonder import wonder
wonder(K, trace='frost', power=(0, 2.10, -.05), reach=.80)
K.save(tris=38000, head_tex=1.)
