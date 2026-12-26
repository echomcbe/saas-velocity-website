"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.  ONE IDEA: a storm at night with a mouth and legs. His mane is a turning thunderstorm and carries what he ran through.
Power: the night storm, his head is its calm eye: his own mane turns round his face and streams down his back, he attacks with jaws out of the middle of it. He never turns like a top: four legs on the ground.
A FACE: broad jaw muscles, short blunt snout, mouth nearly closed, a grin from one raised corner, one short lower fang that never fits in, small bright eyes set wide, scarred nose, one torn ear.
LINE: a wedge: high at the neck, sloping down over a low rump into a thick carrot tail."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from darkkit2 import *
import darkkit as dk
GLOW = '#8f86e8'
K = use2(Pawed('dark_06')); b = K.b; K.alive = .05; K.shade = (.70, .70, .74); K.orn = 1.
B = b.bone; H = .90; HC = V(0, .625, .590); K.H, K.hc, K.S, K.L = H, HC, .5, .4
# ============================================================ skeleton
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .390, -.290]); B('spine', 'hips', [0, .470, -.090]); B('chest', 'spine', [0, .530, .110]); B('neck', 'chest', [0, .600, .300]); B('head', 'neck', HC + V(0, -.02, -.16) * H); B('jaw', 'head', HC + V(0, -.10, .02) * H)
TAIL = [(0, .385, -.440), (0, .315, -.560), (0, .250, -.680), (0, .225, -.800), (0, .250, -.910)]; K.tail = [V(*q) for q in TAIL]; q = 'hips'
for i in range(4): q = B(f'tail{i}', q, TAIL[i])
K.nk = [V(0, .600, .300)]; K.nb = K.nk[0]
B('orbA', 'chest', [0, 1.450, -.050]); B('orbB', 'chest', [-.600, 1.250, .100]); B('orbC', 'chest', [.660, 1.150, .150])
AR = [V(.200, .460, .190), V(.262, .255, .120), V(.240, .070, .200)]; LG = [V(.155, .350, -.290), V(.215, .215, -.190), V(.195, .070, -.310)]
for n_, par_, J_ in (('f', 'chest', AR), ('b', 'hips', LG)):
    q = par_
    for k, j in zip('abc', J_): K.pair(n_ + k, q, j); q = n_ + k
# ============================================================ body: a wedge
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('hips', (0, .370, -.300), (.170, .155, .165), .09); E_('spine', (0, .435, -.110), (.205, .195, .220), .12, rot(-22)); E_('chest', (0, .490, .110), (.265, .265, .230), .12)
E_('chest', (.110, .715, .120), (.140, .125, .170), .10, rot(-16)); E_('chest', (0, .360, .250), (.150, .130, .120), .10); b.cap('neck', V(0, .560, .180), V(0, .620, .430), .245, .235, .12)
E_('faR', (.215, .455, .170), (.095, .165, .125), .07); b.cap('faR', AR[0], AR[1], .098, .078, .06); b.cap('fbR', AR[1], AR[2], .080, .058, .05); E_('fbR', lerp(AR[1], AR[2], .30), (.080, .095, .078), .05)
E_('baR', (.158, .315, -.270), (.105, .150, .145), .06); b.cap('baR', LG[0], LG[1], .116, .092, .06); b.cap('bbR', LG[1], LG[2], .084, .062, .04)
TOE = []
for bn, W, s in (('fcR', AR[2], 1.), ('bcR', LG[2], .94)):
    b.ell(bn, W + V(0, -.022, .034), V(.078, .044, .082) * s, .035)
    for i, a in enumerate((-.62, -.20, .22, .64)): d = V(np.sin(a), 0, np.cos(a)); s0 = W + V(np.sin(a) * .070, -.018, .060 + .024 * np.cos(a)) * s; s1 = s0 + (d * .040 + V(0, .006, 0)) * s; s2 = s1 + (d * .026 + V(0, -.018, 0)) * s; b.cap(bn, s0, s1, .029 * s, .027 * s, .012); b.cap(bn, s1, s2, .027 * s, .021 * s, .006); TOE.append((bn, s2, unit(d + V(0, -.32, 0)), s))
TL, tb = smooth_tail(TAIL, (.084, .082, .066, .044, .014), n=50, root=((0, .385, -.370), .105))
# ============================================================ head: broad skull, thick cheeks, short deep muzzle with hanging whisker pads
from family import ball_socket
from forge import field as field_
h = K.h; e, c = K._e, K._c; K.nz = .40
e('head', (0, .045, -.050), (.250, .200, .235), .08); e('head', (.172, -.055, .035), (.122, .150, .150), .06); c('head', (0, .035, .120), (0, .006, .285), .155, .108, .10)
e('head', (.122, .140, .140), (.082, .048, .082), .08)   # the heavy bone over the eye runs into the forehead
e('head', (.160, -.085, .125), (.078, .075, .100), .075); e('head', (0, .100, -.060), (.190, .180, .190), .10); e('head', (.128, -.070, .050), (.138, .135, .140), .09); e('jaw', (.118, -.148, .075), (.108, .085, .125), .07); e('jaw', (.150, -.128, .085), (.066, .060, .095), .05)   # the cheek is full behind the corner of the mouth, no hollow
c('jaw', (0, -.175, .020), (0, -.160, .265), .118, .080, .07); c('jaw', (.140, -.135, .010), (.070, -.158, .220), .085, .058, .06); e('jaw', (0, -.182, .300), (.066, .042, .046), .035)
my_ = lambda z: -.122 + .046 * smooth(.30, .17, z)   # the line of the mouth
for z0_, z1_, r_ in ((.330, .46, .168), (.270, .330, .150)): b.slab('jaw', h(0, my_(z0_), z0_), h(0, my_(z1_), z1_), r_ * H, r_ * H, unit(V(0, z1_ - z0_, -(my_(z1_) - my_(z0_)))), .034, .006 * H, op=-1)
e('head', (.068, -.066, .292), (.080, .070, .098), .030); e('head', (0, .014, .398), (.056, .044, .052), .022)   # whisker pads, bridge of the nose
K.freeze(); LK = unit(V(.55, .10, .83)); q_ = h(.060, .074, .112); t_ = np.linspace(0, .4, 400); AT = tuple((q_ + LK * t_[np.argmax(field_(K.base, q_ + LK * t_[:, None]) > 0)] - K.hc) / H); print('eye at', AT)
_g = np.array([(-1.04, .00), (-.70, .42), (-.10, .64), (.56, .84), (.98, .34), (.74, -.48), (.06, -.76), (-.66, -.52)])
_c = catmull(np.c_[np.vstack([_g[-3:], _g, _g[:3]]), np.zeros(14)], 14 * 12 - 11)[:, :2]; EYES['guest'] = [tuple(q) for q in _c[36:36 + 96:4]]   # one round line without corners
ball_socket(K, AT, tuple(LK), .061, -14, ahead=.40)
from eyes import alive
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k):
    q, g = _ep0(x, y, shape, **{**k, 'spark': 0., 'edge': .10}); q, g = alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.75, fibre=1.2, edge=.10, glint=1., calm=.0); q = np.array(q)
    s2 = smooth(1.3, .5, np.hypot((x - .26) / .15, (y + .27) / .085)) * .38; inn = poly(x.ravel(), y.ravel(), np.array(shape, float)).reshape(x.shape); wet = smooth(.055, .02, np.abs(inn + .125)) * smooth(-.22, -.42, y) * smooth(.80, .25, np.abs(x)) * .24
    for a_, c_ in ((s2, V(1., .85, .45)), (wet, V(1., .93, .70))): q[..., :3] = q[..., :3] * (1 - a_[..., None]) + c_ * a_[..., None]; g = g * (1 - a_[..., None]) + c_ * .25 * a_[..., None]
    dot = smooth(1.15, .80, np.hypot((x - .27) / .10, (y + .22) / .095)); q[..., :3] = q[..., :3] * (1 - dot[..., None]) + dot[..., None]; g = g * (1 - dot[..., None]) + dot[..., None] * .8
    return q, g
hero.eye_paint = eye_paint
K.look('guest', at=AT, look=tuple(LK), size=.061, top='#9a4a06', low='#ffe066', tilt=-14, lid=.0085, slit=.62, tall=.66, iris=(.02, .0, .92), glow=.60, white='#2a1406', lash='#0a0812', pupil='#040308')
LIPS = []
for x_, r_ in ((.128, .026),): u_ = unit(V(x_, 0, .19)); q_ = K.hit(h(0, my_(.33) + .026, .20), u_, .4)[0]; LIPS.append(q_); b.ell('jaw', V(q_[0], K.hc[1] + (my_(.33) - .040) * H, q_[2]) - u_ * .058 * H, V(.050, .026, r_) * H, .045 * H)   # the lower lip swells in front of the roots of the teeth
b.cut('head', h(.027, .014, .440), V(.011, .009, .016) * H, .006 * H, rot(0, 30, -20))
e('head', (.184, .158, -.082), (.046, .048, .034), .045)   # thick root of the ear
K.my = lambda P: K.hc[1] + H * my_((P[:, 2] - K.hc[2]) / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .56, .15), V(0, .60, .30), HC], 60); BL = catmull([V(0, .58, .24), V(0, .50, .10), V(0, .44, -.16), V(0, .39, -.42), V(0, .39, -.52)], 80); K.nline, K.bline = NL, BL
# ============================================================ teeth, claws, ears
K.pal('tooth', ['#7a6f88', '#ddd5da', '#fbf6ee'], rough=.30); K.pal('claw', ['#241d38', '#8f86b8', '#f1edff'], glow=.06, rough=.30); K.pal('earin', ['#e8303a', '#8a1024', '#420a18', '#1e0712'], rim='#0b0512', rimw=.52, glow=.40, rough=.9); K.pal('ember', ['#ff5a24', '#ffb060', '#ff5a24'], glow=1., rough=.8); K.pal('earout', ['#15112a', '#241d44'], rough=.9); K.pal('white', ['#4a4278', '#8d85b8', '#b9b2dd'], glow=.0, rough=.5)
def fang(x, L_, r, out=.012, lean=0.):   # grows in the lower jaw behind the lip, comes out of the line of the mouth and lies over the upper lip. x: place along the lip, its sign = side; L_: how far it shows
    sd = np.sign(x); u = unit(V(x, 0, .19)); at = lambda y: K.hit(h(0, my_(.33) + y, .20), u, .4)[0]; hi, top = at(.026), at(max(.034, L_ * .9)); dn = unit(V(*u)); Y = lambda y: K.hc[1] + (my_(.33) + y) * H; S_ = V(sd * lean, 0, 0) * H
    B_ = lambda p, k, y: V((p + dn * k * H)[0], Y(y), (p + dn * k * H)[2]) + S_ * max(y, 0)
    K.hard2([B_(hi, -.060, -.040), B_(hi, -.034, -.014), B_(hi, out * .3, L_ * .26), B_(lerp(hi, top, .6), out, L_ * .64), B_(top, out * .6, L_)], [r * .9 * H, r * H, r * .92 * H, r * .54 * H, .0014], 'tooth', 'jaw', False, n=28, seg=16)
fang(.132, .112, .0195, out=.012, lean=.22); fang(-.112, .024, .0085, out=.004, lean=.10); fang(-.160, .018, .0065, out=.004); fang(.078, .036, .0074, out=.004); fang(.188, .042, .0082, out=.004)
K.pal('tongue', ['#5a1626', '#9c3246', '#b8485a', '#a83c4e'], rough=.30)
K.hard2([h(0, -.112, .075), h(0, -.120, .150), h(0, -.128, .230), h(0, -.134, .290), h(0, -.136, .322)], [.050 * H, .066 * H, .068 * H, .054 * H, .012 * H], 'tongue', 'jaw', False, flat=.26, up=(0, 1, 0), n=22, seg=18)
for bn, p, d, s in TOE: K.hard2([p - d * .014, p + d * .014 * s + V(0, .003, 0), p + d * .042 * s + V(0, -.002, 0), p + d * .064 * s + V(0, -.012, 0)], [.0130 * s, .0135 * s, .0085 * s, .0010], 'claw', bn, n=12, seg=10)
EB, ET = (.168, .150, -.050), (.318, .385, -.105)
EC, EW, EF, ES = dish(EB, ET, .122, (.42, .05, 1.), cup=.95, m=40, n=25, prof=([0, .15, .4, .68, .88, 1], [.80, .95, 1., .90, .62, .0]))
(v_, f_, uv_), i8, bone_, _ = K.parts.pop(); K.parts.append(((v_, f_, uv_), i8, bone_, False))
ax_ = unit(h(*ET) - h(*EB)); fc_ = unit(V(.42, .05, 1.) - ax_ * (V(.42, .05, 1.) @ ax_)); sx_ = np.cross(ax_, fc_); sx_ = sx_ * np.sign(sx_[0]); u_ = (v_ - h(*EB)) / H; X2, Y2 = u_ @ sx_, u_ @ ax_   # the torn ear: one clean old notch, the edge drawn in towards the middle
NOTCH = ((.085, .030, .55), (.150, .034, .66), (.222, .026, .50)); k_ = np.max([np.clip(1 - np.abs(Y2 - y_) / r_, 0, 1) * d_ for y_, r_, d_ in NOTCH], 0); EYL = (EC - h(*EB)) @ ax_ / H; lim = np.interp(Y2, EYL, EW / H) * 1.02 * (1 - k_); X3 = np.where(k_ > 0, np.minimum(X2, lim), X2); w_ = (v_ + sx_ * ((X3 - X2) * H)[:, None]) * V(-1, 1, 1); K.parts.append(((w_, f_[:, ::-1], uv_), i8, bone_, False))
# ============================================================ paint; scars and the notch of the nose are sunk in
SCAR = [((-.052, .262), (.022, .330)), ((-.012, .222), (.050, .270))]
def groove(q):
    o = np.full(len(q), 9.)
    for (x0, z0), (x1, z1) in SCAR: a_, d_ = V(x0, z0), V(x1 - x0, z1 - z0); g = q[:, [0, 2]] - a_; t = np.clip(g @ d_ / (d_ @ d_), 0, 1); r = np.linalg.norm(g - t[:, None] * d_ + (np.sin(t * np.pi) * .005)[:, None] * V(1, -1), axis=1) / (.0016 + .0044 * np.sin(np.pi * np.clip(t, .02, .98)) ** .7); o = np.minimum(o, r)
    return np.where(q[:, 1] > -.01, o, 9.)
ns_ = lambda q: np.linalg.norm((q - V(0, .012, .420)) / V(.058, .046, .050), axis=1)
nose = lambda A, N, q, P: (smooth(1.12, .96, ns_(q)), '#1a1424', 0.)
scar = lambda A, N, q, P: (smooth(1.3, .5, groove(q)) * .85, '#7a5a86', .04)
scarl = lambda A, N, q, P: (smooth(2.6, 1.6, groove(q)) * .45, '#4a4076', 0.)
slit = lambda A, N, q, P: (smooth(.014, .004, np.abs(q[:, 1] - my_(q[:, 2]))) * smooth(.165, .195, q[:, 2]) * (ns_(q) > 1.2), '#0b0510', 0.)
CR = catmull([V(-.250, .540, 0), V(-.232, .490, 0), V(-.178, .392, 0), V(-.068, .322, 0), V(.068, .322, 0), V(.178, .392, 0), V(.232, .490, 0), V(.250, .540, 0)], 41)   # the crescent on the breast, a young moon lying on its back
CP = np.array([K.hit(V(x, y, .10), V(x * .8, -.10, 1), .5)[0] for x, y, _ in CR]); CT = cKDTree(CP); CWD = lambda j: .046 * np.sin(np.pi * (j + 1) / 42) ** .6; moonw = lambda P: (lambda d, j: d - CWD(j) * (1 + 1.1 * (noise3(P, 34., 2) - .5) + .55 * np.maximum(0, np.abs(j / 40. - .5) * 2 - .45) * np.sign(np.sin(j * 2.1))))(*CT.query(P))
AXL = np.vstack([BL[::-1], NL[30:], HC + V(0, 0, .3)]); AXT = cKDTree(AXL); AXD = unit3(np.gradient(np.vstack([catmull([V(*q) for q in TAIL[::-1]], 40), AXL]), axis=0)); AXL = np.vstack([catmull([V(*q) for q in TAIL[::-1]], 40), AXL]); AXT = cKDTree(AXL)
C0 = K.hit(V(0, .400, .10), V(0, -.05, 1), .5)[0]   # the still point: the middle of the crescent
def whirl(P, N):   # one turn for the whole coat, always the same way round: up over his left shoulder, across the hump, down and back on the other side. In front it turns round the crescent
    j = AXT.query(P)[1]; r = P - AXL[j]; T = AXD[j].copy(); k = (smooth(.12, .34, P[:, 2]) * smooth(.66, .50, P[:, 1]))[:, None]; r = r * (1 - k) + (P - C0) * k; T = T * (1 - k) + V(0, 0, 1) * k; o = np.cross(T, r); o /= np.linalg.norm(o, axis=1, keepdims=True) + 1e-6; return o, T
def flow(P, N):   # back from the nose on the head, then into the turn
    o, T = whirl(P, N); hz = (P[:, 2] - HC[2]) / H; w = (smooth(.10, -.16, hz) * smooth(.16, .36, P[:, 1]))[:, None]; low = (1 - smooth(.18, .36, P[:, 1]))[:, None]; q = P - HC - V(0, .01, .43) * H; nb = q / (np.linalg.norm(q, axis=1, keepdims=True) + 1e-6)
    on = smooth(-.12, .06, hz)[:, None]; f = (o * 1.0 - T * .85) * w + (-T * .8) * (1 - w) * (1 - on) + V(0, -1., .1) * low + nb * on * 1.2; f = f - N * (f * N).sum(1, keepdims=True); return f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-6)
comb = flow
throat = lambda A, N, q, P: (smooth(-.15, -.75, N[:, 1]) * smooth(.12, .20, P[:, 1]) * .8, '#3a3258', .0)
muz = lambda A, N, q, P: (smooth(.16, .36, q[:, 2] - .3 * np.maximum(0, q[:, 1] - .10)) * .80, '#5b5080', .0)
chk = lambda A, N, q, P: (smooth(1.1, .5, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.20, -.06, .10)) / V(.12, .12, .14), axis=1)) * .45, '#443a68', .0)
brow = lambda A, N, q, P: (smooth(1.1, .4, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.095, .165, .17)) / V(.050, .032, .06), axis=1)) * .45, '#6e62a0', .02)   # a pale spot over the inner corner of the eye: warmth
VW = unit(V(.50, .15, .85)); rimv = lambda A, N, q, P: (np.clip(smooth(.55, .08, np.abs(N @ VW)) * .40, 0, 1) * (q[:, 2] < .10), '#4f4596', .02)
paw = lambda A, N, q, P: (smooth(.20, .06, P[:, 1]) * .65, '#3a3264', .0)
crescent = lambda A, N, q, P: (smooth(.026, -.018, moonw(P)) * (P[:, 2] > .15), '#c4c6dc', .16)
lipe = lambda A, N, q, P: (smooth(.034, .016, np.abs(q[:, 1] - my_(q[:, 2]) - .010)) * smooth(.195, .260, q[:, 2]) * .60, '#7d6f9e', .0)   # a paler lip, so that the grin can be read in the dark
K.coat('#1f1b34', '#1e1a32', '#352e50', 'fur', .018, .5, tone=.40, bellyw=.35, nose=None, mouthc='#2a0f1c', rough=.86, flow=comb, marks=[rimv, throat, muz, chk, brow, paw, crescent, lipe, slit, nose, scarl, scar])
_sk = K._skin
def skin_(P, N): c_, hm, ro, em = _sk(P, N); q = K.hp(P); o = smooth(1.12, .96, ns_(q)); hm = hm * (1 - .75 * smooth(.012, -.006, moonw(P)) * (P[:, 2] > .15)); hm = hm * (1 - o) * (1 - smooth(2.2, 1.2, groove(q))) - .004 * smooth(1.5, .2, groove(q)) - .005 * o * smooth(.0055, .001, np.abs(q[:, 0])) * (q[:, 1] < .012); return c_, hm, lerp(ro, .22, o), em
K._skin = skin_
# the crooked grin: after painting, one corner of the mouth is drawn up and the lip swells over the fang. Works on every part, so nothing comes apart
def grin(v):
    u = (v - K.hc) / H; g = lambda c0, r: np.exp(-(((u - V(*c0)) / V(*r)) ** 2).sum(1)); a = g((.150, -.082, .205), (.075, .050, .080)); f = g((.112, -.095, .330), (.055, .040, .050)); l = g((-.150, -.085, .200), (.075, .050, .080))
    return v + H * (V(.006, .020, -.004) * a[:, None] + V(.012, .012, .010) * f[:, None] + V(0, -.010, 0) * l[:, None])
CLOUD = ('ruff', 'mane', 'bolt', 'sign', 'leaves', 'veilrim', 'wisps', 'storm', 'air')
def shorten(v, jw):
    """the muzzle pushed back (the lower jaw less: an under-bite), the whole head broader, the jaws deeper. jw: share of the jaw bone at every point"""
    u = (v - K.hc) / H; w = smooth(-.24, -.06, u[:, 2]) * smooth(-.46, -.30, u[:, 1]); o = u.copy()
    d = np.maximum(u[:, 2] - .165, 0); d = np.where(d < .05, d * d / .10, d - .025); k = .36 - .15 * jw
    low = np.maximum(-.075 - u[:, 1], 0)
    o[:, 0] = u[:, 0] * (1 + w * (.11 + .09 * smooth(.0, -.14, u[:, 1]) + .10 * smooth(.19, .30, u[:, 2]) + .13 * np.exp(-((u[:, 1] + .055) / .065) ** 2)))
    o[:, 1] = u[:, 1] - w * low * (.20 * smooth(.02, .16, u[:, 2]) + .08)
    o[:, 2] = u[:, 2] - w * d * k
    return o * H + K.hc
def warp_part(q, bi):
    if q['name'] in CLOUD: return
    v = np.asarray(q['v'], float); jw = np.asarray(q['w'])[:, bi['jaw']].astype(float); v2 = shorten(v, jw)
    if 'n' in q:
        n = np.asarray(q['n'], float); e = .002; J_ = np.stack([(shorten(v + V(*t) * e, jw) - v2) / e for t in np.eye(3)], 2)
        n = np.linalg.solve(np.swapaxes(J_, 1, 2), n[..., None])[..., 0]; q['n'] = n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
    q['v'] = v2.astype(np.float32)

# ============================================================ a real mouth: the skin is cut along the line of the lips, the lower jaw is a closed piece of its own, and a red bag lies between
ZC = .188; CB = V(0, -.120, .035)   # corner of the mouth, back of the throat (head units)
def jawpart(u, side):   # share of the jaw at a place u (head units). side: +1 above the cut, -1 below, 0 = look for yourself. Behind the corner a short soft fold
    d = my_(u[:, 2]) - u[:, 1]; sd = np.where(side == 0, np.where(d > 0, -1, 1), side); s_ = np.clip((u[:, 2] - ZC) / .045, 0, 1); wd = .022 + 1.0 * np.maximum(0, ZC - u[:, 2]); return np.clip(.5 - .5 * sd * np.maximum(np.clip(np.abs(d) / wd, 0, 1), s_), 0, 1)
def lips():   # how far the skin reaches from the middle of the mouth, above and below the cut, all round the muzzle
    an = np.radians(np.linspace(-115, 115, 139)); o = []
    for sg in (1, -1):
        r = []
        for a in an:
            z = .33
            for _ in range(3): t_ = np.linspace(.36, .02, 341); q = V(0, my_(z) + sg * .017, .150) + V(np.sin(a), 0, np.cos(a)) * t_[:, None]; i_ = int(np.argmax(field_(K.base, q * H + K.hc) < 0)); z = q[i_, 2]   # from outside inwards: the slit inside does not count
            r.append(t_[i_])
        o.append(np.array(r))
    return an, o[0], o[1]
LA, RU, RL = lips(); ang_ = lambda u: np.arctan2(u[:, 0], u[:, 2] - .150); rad_ = lambda u: np.hypot(u[:, 0], u[:, 2] - .150)
def inner(a, up, L_, r, lean=0.):   # a tooth inside the lips. a: angle round the muzzle in degrees
    a = np.radians(a); D_ = V(np.sin(a), 0, np.cos(a)); g = (np.interp(a, LA, RU), np.interp(a, LA, RL))
    x, z = (np.array([D_[0], D_[2]]) * (min(g) - .034)) + np.array([0, .150]); y = my_(z); s_ = -1. if up else 1.; o = V(np.cos(a), 0, -np.sin(a)) * lean; P_ = lambda k, i=0.: h(*(V(x, y + s_ * k, z) - D_ * i + o * max(k, 0) / .05 * .012)); K.hard2([P_(-.028), P_(-.004), P_(L_ * .55, .002), P_(L_, .010)], [r * .9 * H, r * H, r * .72 * H, .0014], 'tooth', 'head' if up else 'jaw', False, n=11, seg=10)
for a, L_, r, l in ((-58, .028, .0095, .3), (57, .055, .0155, -.4), (-34, .026, .0085, 0), (-20, .032, .0090, .5), (-7, .024, .0080, 0), (9, .030, .0090, -.3), (24, .024, .0080, 0), (37, .030, .0090, .4), (-76, .022, .0085, 0), (76, .032, .0120, 0)): inner(a, True, L_, r, l)
for a, L_, r, l in ((-66, .022, .0078, .4), (-46, .030, .0088, -.3), (-27, .026, .0085, .3), (-12, .032, .0090, 0), (3, .022, .0080, .4), (15, .028, .0085, 0), (66, .036, .0120, 0)): inner(a, False, L_, r, l)
def cutskin(q, bi):   # q: the skin part before the grin. Cuts triangles on the line, takes the old inner walls out, gives every side its own points
    v, f = np.asarray(q['v'], float), np.asarray(q['f']); own = np.zeros(len(v), bool); own[np.unique(K.mesh[1])] = True; assert len(K.mesh[0]) == len(v)
    u = (v - K.hc) / H; d = u[:, 1] - my_(u[:, 2]); near = own & (u[:, 2] > -.12) & (u[:, 1] < .12); sk = own[f].all(1); reg = sk & (u[f][:, :, 2] > ZC).all(1); dv = d[f]; up = reg & (dv >= 0).all(1); lo = reg & (dv < 0).all(1); cr = np.nonzero(reg & ~up & ~lo)[0]
    keys = ['v', 'n', 'uv', 'w']; A_ = [np.asarray(q[k], float) for k in keys]; new = [[] for _ in keys]; NF, NS = [], []; n0 = len(v); sidev = np.zeros(len(v)); memo = {}; split = {}
    def cutpt(a, b, sg):
        k = (min(a, b), max(a, b), sg)
        if k not in memo:
            a, b = k[:2]; t = d[a] / (d[a] - d[b]); memo[k] = n0 + len(new[0])
            for x, l in zip(A_, new): l.append(x[a] * (1 - t) + x[b] * t)
            new[0][-1] = new[0][-1] + V(0, sg * .0004, 0); NS.append(sg)
        return memo[k]
    for i in cr:
        t = f[i]; sg = d[t] >= 0; k = int(np.nonzero(sg == (sg.sum() == 1))[0][0]); a, b, c_ = t[k], t[(k + 1) % 3], t[(k + 2) % 3]; s1 = 1 if sg[k] else -1; NF += [(a, cutpt(a, b, s1), cutpt(a, c_, s1)), (cutpt(a, b, -s1), b, c_), (cutpt(a, b, -s1), c_, cutpt(a, c_, -s1))]
    keepf = np.ones(len(f), bool); keepf[cr] = False; f = np.vstack([f[keepf], np.array(NF, int)]); V2, N2, U2, W2 = [np.vstack([a, np.array(b)]) for a, b in zip(A_, new)]; sidev = np.r_[np.where(near & (u[:, 2] > ZC), np.where(d >= 0, 1, -1), 0), NS]; near = np.r_[near, np.ones(len(NS), bool)]
    u = (V2 - K.hc) / H; own2 = np.r_[own, np.ones(len(NS), bool)]; dd = u[:, 1] - my_(u[:, 2]); inset = np.where(sidev >= 0, np.interp(ang_(u), LA, RU), np.interp(ang_(u), LA, RL)) - rad_(u); inn = own2 & (np.abs(dd) < .045) & (inset > .016) & (u[:, 2] > .04) & ((u[:, 2] > .17) | (np.abs(u[:, 0]) < .20)); f = f[~inn[f].all(1)]
    j_, hd = bi['jaw'], bi['head']; t = W2[:, j_] + W2[:, hd]; fr = smooth(-.10, .05, u[:, 2]) * near * (u[:, 1] < .10); g = jawpart(u, sidev); W2[near, hd] = lerp(W2[:, hd], t * (1 - g), fr)[near]; W2[near, j_] = lerp(W2[:, j_], t * g, fr)[near]; hard_jaw = None
    q.update(v=V2, n=N2 / (np.linalg.norm(N2, axis=1, keepdims=True) + 1e-9), uv=U2, w=W2.astype(np.float32), f=f); print('mouth cut:', len(cr), 'triangles cut,', int(inn.sum()), 'inner points out')
def bag(bi, nb):   # palate and floor in one: both start behind their lip and meet in the throat
    ok = np.nonzero(.150 + np.minimum(RU, RL) * np.cos(LA) > ZC - .012)[0]; a0, a1 = LA[ok[0]], LA[ok[-1]]; A = np.linspace(a0, a1, 53); T = np.array([0, .05, .13, .26, .42, .58, .74, .88, 1.]); VV, UU, WW, FF = [], [], [], []; m, n = len(A), len(T); k = smooth(0, .22, 1 - np.abs(A) / max(abs(a0), a1))
    for sg in (1, -1):
        r = np.interp(A, LA, RU if sg > 0 else RL) - .007
        for t in T:
            x, z = np.sin(A) * r * (1 - t), lerp(.150 + np.cos(A) * r, CB[2], t); arch = sg * (.0040 + (.052 if sg > 0 else .046) * np.sin(np.pi * min(1, t ** .60)) * k); y = my_(z) * (1 - t) + CB[1] * t + arch * (1 - t ** 6); s_ = np.clip((z - ZC) / .045, 0, 1) if t == 0 else s0; s0 = s_ if t == 0 else s0; w = .5 - .5 * sg * s0 * (1 - smooth(.55, 1., t)); g = np.zeros((m, nb), np.float32); g[:, bi['jaw']] = w; g[:, bi['head']] = 1 - w
            VV.append(np.c_[x, y, z] * H + K.hc); WW.append(g); UU.append(np.c_[np.linspace(.01, .99, m), np.full(m, (.25 if sg > 0 else .75) + (t - .5) * .48)])
    for p0 in (0, m * n):
        for i in range(n - 1):
            for j in range(m - 1): o = p0 + i * m + j; FF += [[o, o + 1, o + m], [o + 1, o + m + 1, o + m]] if p0 else [[o, o + m, o + 1], [o + 1, o + m, o + m + 1]]
    v, f, w = np.vstack(VV), np.array(FF), np.vstack(WW); S = 512; y, x = np.mgrid[0:S, 0:S] / (S - 1.); t = (y % .5) * 2; t = np.clip((t - .02) / .96, 0, 1); ns = noise3(np.stack([x * 14, y * 14, 0 * x], -1).reshape(-1, 3), 1., 3).reshape(S, S) - .5; rid = np.sin(t * 46 + 5 * np.abs(x - .5) + ns * 2) * (y < .5) * smooth(.12, .25, t) * smooth(.75, .5, t)
    c_ = np.zeros((S, S, 3))
    for a, b_, p_, q_ in ((0., .05, '#0b0510', '#3a0d18'), (.05, .40, '#3a0d18', '#7a1a22'), (.40, 1.01, '#7a1a22', '#a8241c')): z = (t >= a) & (t < b_); c_[z] = lerp(hexc(p_), hexc(q_), ((t - a) / (b_ - a))[..., None])[z]
    c_ = c_ * (1 + .35 * ns + .16 * rid)[..., None]; e_ = hexc('#ff4a1e') * (smooth(.42, .98, t) ** 1.6 * .55 * (1 + .6 * ns))[..., None]; nn = unit3(V(0, -1, 0) * np.r_[np.ones(m * n), -np.ones(m * n)][:, None] + (V(0, .02, .20) - (v - K.hc) / H) * V(4, 0, 4)); return dict(name='mouth', v=v, n=nn, uv=np.vstack(UU), f=f, w=w, color=dk.img_(c_), emit=dk.img_(e_), rough=.38, double=True)
def follow(q, bi):   # a hair of the face goes with the lip or cheek it is rooted in, whole and unbent
    j_, hd = bi['jaw'], bi['head']; w = np.asarray(q['w']).copy(); v = np.asarray(q['v'], float); F2, G2, n2 = [], [], 0
    for a, b_ in q.get('groups', []):
        ix = np.unique(q['f'][a:b_])
        if len(ix):   # nothing grows on the inside of the lips
            u = ((v[ix[:2]].mean(0) - K.hc) / H)[None]
            if u[0, 2] > .06 and abs(u[0, 1] - my_(u[0, 2])) < .055 and min(np.interp(ang_(u), LA, RU)[0], np.interp(ang_(u), LA, RL)[0]) - rad_(u)[0] > .022: continue
        F2.append(q['f'][a:b_]); G2.append((n2, n2 + b_ - a)); n2 += b_ - a
        if not len(ix) or (w[ix, j_] + w[ix, hd]).min() < .99: continue
        u = ((v[ix[:2]].mean(0) - K.hc) / H)[None]; g = float(jawpart(u, np.zeros(1))[0]) if u[0, 1] < .10 and u[0, 2] > -.18 else 0.; g *= float(smooth(-.10, .05, u[0, 2])); w[ix] = 0; w[ix, j_] = g; w[ix, hd] = 1 - g
    q['w'] = w; q['f'] = np.vstack(F2); q['groups'] = G2
_wg0 = kit.write_glb
def write_grin(path, bones, body, quality=90):
    bi = {q[0]: i for i, q in enumerate(bones)}; cutskin(body[0], bi)
    for q in body[1:]:
        if q['name'] in ('facefur', 'midfur', 'palefur'): follow(q, bi)
    body = list(body) + [bag(bi, len(bones))]
    for q in body: q['v'] = grin(np.asarray(q['v'], float)).astype(np.float32); warp_part(q, bi)
    _wg0(path, bones, body, quality)
kit.write_glb = write_grin
# ============================================================ the coat: spikes that all rise in one turning direction
import forge as forge_
R0 = np.random.default_rng(6); J = lambda k=.15: 1 + R0.uniform(-k, k); U = R0.uniform; HA, HR, HC_, HE = [], [], [], []
def hair(q, n, d, L_, w, bone, d2=None, to=None, sink=.008, m=5, prof=([0, .15, .45, .8, 1], [.70, 1., .92, .50, .06]), lift=.010, nc=2):
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * lift * .6, q + lerp(d, d2, .6) * L_ * .68 + n * lift, q + lerp(d, d2, .9) * L_], w, n, bone, False, prof=prof, cross=0., kind=int(R0.integers(4)), m=m, cup=.12, nc=nc); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
A0 = K.base; pos_ = np.nonzero(A0[:, 21] > 0)[0]; bnm = [t[0] for t in b.bones]; HM, HX, HD, WSP = [], [], [], []
def onskin(P, n=4):
    for _ in range(n): P = P - forge_.grads(A0, P) * field_(A0, P)[:, None] * .9
    return P
def owner(P):   # the bone under each place, with its side
    i = pos_[np.argmin(np.stack([field_(A0[i:i + 1], P) for i in pos_], 1), 1)]; o = []
    for k, x in zip(i, P[:, 0]): n = bnm[int(A0[k, 1])]; n = 'head' if n == 'jaw' else n; o.append(n[:-1] + ('R' if x > 0 else 'L') if len(n) == 3 and n[0] in 'fb' else n)
    return o
P = np.vstack([R0.uniform((-.48, .10, -1.0), (.48, 1.0, .50), (260000, 3)), R0.uniform((-.36, .34, .40), (.36, .92, 1.0), (330000, 3))]); P = onskin(P[np.abs(field_(A0, P)) < .03]); P = P[np.abs(field_(A0, P)) < .003]; P = P[R0.permutation(len(P))]; N = forge_.grads(A0, P); q = (P - HC) / H; HZ = q[:, 2]; up_ = N[:, 1]
EY = np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - K.dec[0]['o'], axis=1) / H; MD = moonw(P); aq = np.c_[np.abs(q[:, 0]), q[:, 1:]]; mouth_ = (HZ > .13) & (np.abs(q[:, 1] - my_(HZ)) < .022); ear_ = np.linalg.norm(aq - V(*EB), axis=1) < .05
ok = (P[:, 1] > .13) & (MD > .010) & (EY > .058) & ~mouth_ & (ns_(q) > 1.25) & ~ear_ & ((HZ < .20) | (field_(A0, P + V(0, .02, 0)) < 1)); P, N, q, HZ, up_, MD, aq = [t[ok] for t in (P, N, q, HZ, up_, MD, aq)]
def spread(idx, gap):   # places that keep their distance
    G, out = {}, []; g0 = float(gap[idx].max())
    for i in idx:
        c = tuple((P[i] / g0).astype(int)); near = [j for a in (-1, 0, 1) for b_ in (-1, 0, 1) for c_ in (-1, 0, 1) for j in G.get((c[0] + a, c[1] + b_, c[2] + c_), ())]
        if near and np.min(np.linalg.norm(P[near] - P[i], axis=1)) < gap[i]: continue
        G.setdefault(c, []).append(i); out.append(i)
    return np.array(out)
def combed(idx, L, m, lift, pw=1.7, bend=0.):   # lines that run along the turn over the skin and rise from it
    p = P[idx].copy(); n = N[idx]; C = [p - n * .006]; NN = [n]; hist = p; dirs = []
    for k in range(1, m):
        f = flow(p, n); step = (L / (m - 1))[:, None]; p = onskin(p + f * step, 2); n = forge_.grads(A0, p); t = k / (m - 1); C.append(p + n * (lift * t ** pw)[:, None] + V(0, 1, 0) * (bend * L * t ** 2)[:, None]); NN.append(n); dirs.append(f)
    return np.stack(C, 1), np.stack(NN, 1)
def lay_(C, NN, w, bones, to, prof, nc): n0 = len(ST); m = len(C); stroke(C, w, lambda t: NN[min(m - 1, int(round(t * (m - 1))))], bones, False, prof=prof, cross=0., kind=int(R0.integers(4)), along=True, cup=.14, nc=nc); to.extend(ST[n0:]); del ST[n0:]
PL = ([0, .12, .40, .75, 1], [.55, 1., .85, .40, .03]); PS = ([0, .2, .5, 1], [.7, 1., .8, .05])
# the arms: places where the long spikes stand, bands that wind round the body with the turn
jx = AXT.query(P)[1]; rx = P - AXL[jx]; phi = np.arctan2(rx[:, 1], rx[:, 0]); sx = P[:, 2]; rad = np.linalg.norm(rx, axis=1); ARM = .5 + .5 * np.cos(phi - .70 + (sx - .10) * 3.4 + .35 * np.sin(sx * 9 + phi))
trunk = (HZ < -.13) & (P[:, 1] > .28); hump = smooth(-.75, -.25, P[:, 2]) * smooth(-.35, .35, up_)
# 1. a short even coat everywhere on the body
body = np.nonzero(HZ < -.10)[0]; i1 = spread(body, np.full(len(P), .037)); L1 = np.array([.062 * J(.35) for _ in i1]) * lerp(.65, 1., smooth(.18, .40, P[i1, 1])); C, NN = combed(i1, L1, 5, .010 + .10 * L1); o0, o1 = owner(C[:, 0]), owner(C[:, -1])
under_ = smooth(.0, -.6, up_[i1])
for k in range(len(i1)):
    if moonw(C[k]).min() < .006: continue
    lay_(C[k], NN[k], .0135 * J(.2), [o0[k], o1[k]] if o0[k] != o1[k] else o0[k], HD if R0.random() < under_[k] else HA, PL, 2)
# 2. the arms of the storm: long, very uneven spikes, 1 to 5
i2 = spread(np.nonzero(trunk & (up_ > -.50) & (P[:, 1] > .34) & (P[:, 2] > -.72))[0], 0.027 + .028 * (1 - ARM)); i2 = i2[R0.random(len(i2)) < .30 + .70 * ARM[i2]]; g = R0.random(len(i2)); L2 = (.060 + .060 * g + .130 * g ** 2.6 * (.45 + .55 * hump[i2]) + .05 * ARM[i2]) * lerp(.55, 1., smooth(-.72, -.45, P[i2, 2])); L2 = L2 * lerp(.6, 1., smooth(.0, .10, MD[i2]))
C, NN = combed(i2, L2, 9, L2 * (.12 + .22 * hump[i2]), 1.8, .10 * 1); o0, o1, o2 = owner(C[:, 0]), owner(C[:, 4]), owner(C[:, -1]); n2 = 0
for k in range(len(i2)):
    if moonw(C[k]).min() < .012 or C[k][:, 1].min() < .20: continue
    lay_(C[k], NN[k], (.0110 + .042 * L2[k]) * J(.15), o0[k] if o0[k] == o1[k] == o2[k] else [o0[k], o1[k], o2[k]], HR if ARM[i2[k]] > .35 else HA, PL, 3); n2 += 1
    if L2[k] > 9 and hump[i2[k]] > .35 and up_[i2[k]] > .15 and C[k, -1, 1] > .45 and P[i2[k], 2] > -.34:   # the outer tips let go: loose streaks of shadow lift off the hump
        a, d = C[k, -3], unit(C[k, -1] - C[k, -3]); l = L2[k] * U(.7, 1.3); f = flow(C[k, -1:], NN[k, -1:])[0]; S3 = line([a, a + d * l * .35, a + d * l * .70 + (f * .10 + V(0, .10, 0)) * l, a + d * l * 1.0 + (f * .28 + V(0, .14, -.10)) * l], 9)
        lay_(S3, np.tile(NN[k, -1], (9, 1)), (.008 + .040 * l) * J(.3), 'chest' if P[i2[k], 2] > -.05 else 'spine', WSP, ([0, .2, .45, .7, 1], [.25, 1., .55, .75, .03]), 2)
CREST = []; rk = np.argsort(-L2 * (.4 + hump[i2])); took = []
for k in rk:
    if len(took) >= 16: break
    if moonw(C[k]).min() < .03 or C[k][:, 1].min() < .30 or (took and np.min(np.linalg.norm(C[took, 0] - C[k, 0], axis=1)) < .072): continue
    took.append(k); n0 = len(ST); Q_ = C[k][[0, 2, 4, 6, 8]] - NN[k][[0, 2, 4, 6, 8]] * .004; Q_[-1] = lerp(Q_[-2], Q_[-1], .8); stroke(Q_, .012 + .075 * L2[k], lambda t: NN[k][min(8, int(round(t * 8)))], [o0[k], o1[k], o2[k]] if len({o0[k], o1[k], o2[k]}) > 1 else o0[k], False, prof=([0, .25, .5, .75, 1], [.6, 1., .8, .45, .02]), cross=0., kind=k % 4, along=True, cup=.12, nc=2); CREST.extend(ST[n0:]); del ST[n0:]
# 3. real short fur on the head, from the nose back
face = np.nonzero(HZ > -.18)[0]; g3 = lerp(.0135, .0210, smooth(.20, -.12, HZ)); i3 = spread(face, g3); L3 = lerp(.024, .066, smooth(.26, -.16, HZ[i3])) * np.array([J(.25) for _ in i3]); near_ = np.clip((np.linalg.norm(np.c_[np.abs(P[i3, 0]), P[i3, 1:]] - K.dec[0]['o'], axis=1) / H - .05) / .05, .35, 1); L3 = L3 * near_; C, NN = combed(i3, L3, 4, .0012 + .035 * L3, 1.2)
tone = np.maximum(muz(None, None, q[i3], None)[0], brow(None, None, q[i3], None)[0] * 1.3); lipk = lipe(None, None, q[i3], None)[0]; sc = groove(q[i3])
for k in range(len(i3)):
    e_ = np.linalg.norm(np.c_[np.abs(C[k][:, 0]), C[k][:, 1:]] - K.dec[0]['o'], axis=1).min() / H; cq = (C[k] - HC) / H
    if e_ < .052 or groove(cq).min() < 1.3 or (np.abs(cq[:, 1] - my_(cq[:, 2]))[cq[:, 2] > .15] < .014).any(): continue
    lay_(C[k], NN[k], lerp(.0044, .0088, smooth(.26, -.16, HZ[i3[k]])) * J(.2), 'jaw' if q[i3[k], 1] < my_(HZ[i3[k]]) - .01 and HZ[i3[k]] > .16 else 'head', (lambda t: HD if t < .28 else HX if t < .60 else HM)(tone[k] + U(-.10, .10)), PS, 2)
print('coat', len(i1), 'arms', n2, 'streaks', len(WSP), 'head', len(i3))
for k in range(620):   # the white crescent: smooth and shining, a short fringe only at its edge. Not a hair of it moves
    s_ = .03 + .94 * (k + .5) / 620; j = int(s_ * 40); x, y, _ = CR[j]; T = unit(CR[min(40, j + 1)] - CR[max(0, j - 1)]); N2 = V(-T[1], T[0], 0); o = U(-1.12, 1.12); q_, n = K.hit(V(x, y, .10) + N2 * CWD(j) * o, V(x * .8, -.10, 1), .5)
    hair(q_, n, T * np.sign(x + 1e-6) + V(0, -.30, -.30) + N2 * o * .18, .030 * J(.3) * (.7 + .3 * np.sin(np.pi * s_)), .0026, 'chest', to=HC_, sink=.0015, lift=.0012, m=4, prof=([0, .2, .5, 1], [.6, 1., .7, .03]))
for sg in (1, -1):   # a thin edge of fur on the ears, a tuft at their root
    M_ = V(sg, 1, 1); so_ = np.sign(ES[0])
    for j in range(1, 40):
        for sd in (1, -1):
            yy = (EC[j] - h(*EB)) @ ax_ / H; out_ = sd * so_ > 0
            if out_ and any(abs(yy - y_) < r_ * .8 for y_, r_, d_ in NOTCH): continue
            o = EC[j] + ES * sd * EW[j] * .97 + EF * .17 * EW[j]; hair(o * M_, EF * M_, (ES * sd * (.9 - .7 * j / 40) + ax_ * (.35 + (j / 40) ** 2) - EF * .15) * M_, (.062 if j % 7 == 3 else .030) * J(.35), .0068, 'head', to=HE, sink=.0, lift=.001, m=4)
    for x in np.linspace(-.8, .8, 7): hair((EC[2] + ES * EW[2] * x - EF * EW[2] * (.16 - .36 * x * x)) * M_, EF * M_, (ax_ - ES * x * .35 + EF * .25) * M_, .040 * J(.35), .0085, 'head', to=HE, lift=.002)
    for i, (y, z) in enumerate(((-.045, .335), (-.062, .310), (-.050, .285), (-.078, .345))):   # whiskers
        q_, n = K.hit(h(.02 * sg, y, z), V(sg, 0, .2), .3); l = (.13, .17, .19, .12)[i]; u1 = (.10, -.06, .16, -.16)[i]; K.hard2([q_ - n * .004, q_ + V(.5 * sg, u1 * .5, .10) * l, q_ + V(.95 * sg, u1 - .04, -.10) * l, q_ + V(1.25 * sg, u1 * 1.2 - .14, -.40) * l], [.0013, .0011, .0007, .0002], 'white', 'head', False, n=12, seg=6)
# ============================================================ the shadow turns slowly round his feet: torn curls, never a closed circle, a few climb the legs
FT = [V(.290, 0, .255), V(-.290, 0, .220), V(.225, 0, -.250), V(-.225, 0, -.330)]; STB, STV, THR = [], [], []
for i, f in enumerate(FT): B(f'ring{i}', 'root', f + V(0, .03, 0))
def ink(C, w, bone, to, cc, nc=4):   # lies almost flat, thick and thin in turn
    n0 = len(ST); m = len(C); a1, a2 = U(.35, .60), U(.6, 1.); stroke(C, w, lambda t: unit(unit((C[int(t * (m - 1))] - cc) * V(1, 0, 1)) * .55 + V(0, 1, 0)), bone, prof=([0, .16, .34, .52, .72, 1], [.04, .80, a1, 1., a2 * .5, .03]), cross=0., kind=int(R0.integers(4)), along=True, cup=.30, nc=nc); to += ST[n0:]; del ST[n0:]
def curl(f, r, th, ln, y0, rise, flare, n=22): t = np.linspace(0, 1, n); e_ = np.where(f @ f > .01, 1., 1.25); a = th + ln * t; k = r * (1 + flare * t ** 2); return np.c_[f[0] + np.cos(a) * k, y0 + rise * t ** 2 + .006 * np.sin(a * 3), f[2] - np.sin(a) * k * e_]
for i, f in enumerate(FT):
    for k in range(7): ink(curl(f, U(.115, .175), k * .898 + U(-.35, .35), U(1.5, 2.6), U(.016, .040), U(.0, .055), U(.10, .55)), U(.046, .076), f'ring{i}', STB if k % 5 != 2 else STV, f)
# ============================================================ THE STORM ON HIS BACK: a thundercloud that breaks over him like a wave
R1 = np.random.default_rng(31)
# the storm is his mane: broad flat locks in three rings round neck and shoulders, all bent the same way round, clockwise seen from the front; behind it the whirl flows out over back and flanks
def bodyw(v, bn, bi):   # ring on neck base and chest, the rest on spine and hips, softly blended
    w = np.zeros((len(v), len(bn)), np.float32); f = smooth(-.16, .08, v[:, 2]); h_ = smooth(-.14, -.40, v[:, 2])
    w[:, bi['chest']] = f; w[:, bi['hips']] = h_ * (1 - f); w[:, bi['spine']] = 1 - f - h_ * (1 - f); return w
TILT = np.radians(75); RC = V(0, .640, .468)   # THE CURVE: middle of the neck right behind the ears, axis forward and 15 degrees up
WH = .84   # width of the head with its ears
RN = V(0, np.cos(TILT), np.sin(TILT)); RGU, RGW = V(1, 0, 0), V(0, np.sin(TILT), -np.cos(TILT))
def ring(th, r, n=0.): a = np.radians(th); return RC + (RGU * np.cos(a) + RGW * np.sin(a)) * r + RN * n
LOCKS, TIPS, RINGS = [], [], []
R2 = np.random.default_rng(77); UNCUT, BOLTS0 = {}, []
def cut_last(cut):   # end the newest lock where it sinks below this height, drawn to a point there
    C, side, F, w, col = LOCKS[-1]; n = len(C); low = [i for i in range(1, n) if C[i, 1] < cut <= C[i - 1, 1]]
    if not low: return
    UNCUT[len(LOCKS) - 1] = LOCKS[-1]; i = low[0]; end = (i - 1 + (C[i - 1, 1] - cut) / (C[i - 1, 1] - C[i, 1])) / (n - 1); old = np.linspace(0, 1, n); new = np.linspace(0, end, n); at = lambda A: np.stack([np.interp(new, old, A[:, k]) for k in range(3)], 1)
    LOCKS[-1] = (at(C), unit3(at(side)), unit3(at(F)), np.interp(new, old, w) * np.interp(new / end, [0, .68, .86, 1], [1, 1, .55, .04]), col)   # (path, side, face, half widths, colour column)
def bez(P, n): P = np.array(P, float); t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * P[0] + 3 * t * (1 - t) ** 2 * P[1] + 3 * t * t * (1 - t) * P[2] + t ** 3 * P[3]
def lock(C, face, w, col, prof=([0, .16, .40, .68, .86, 1], [.55, 1., .94, .55, .26, .015])):
    n = len(C); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); F = np.tile(face, (n, 1)); F = unit3(F - T * (F * T).sum(1, keepdims=True)); side = np.cross(T, F)
    LOCKS.append((C, side, F, w * PchipInterpolator(*prof)(t), col))
def strands(C, side, F, w, n_, to, bone, lift=.008, wd=.0085):   # hairs lying on a lock and running out past its edge
    for k in range(n_):
        x = R1.uniform(-.85, .85); i0 = int(R1.integers(0, len(C) // 3)); i1 = int(R1.integers(2 * len(C) // 3, len(C))); idx = np.linspace(i0, i1, 7).astype(int)
        Q = C[idx] + side[idx] * (w[idx] * x * np.linspace(1., 1.35, 7))[:, None] + F[idx] * lift * np.linspace(.3, 1.6, 7)[:, None]
        if Q[:, 1].min() < (.55 if Q[:, 2].mean() > .1 else .42): continue
        stroke(Q, wd * J(.3), F[idx[3]], bone, False, prof=([0, .2, .55, 1], [.5, 1., .6, .03]), cross=0., kind=int(R1.integers(4)), along=True, cup=.1, nc=2); to.extend(ST[-1:]); del ST[-1:]
# three rings of standing vanes, each over the whole circle; lock k: R(s) = .42 W + s L, b = a + 55 s (+25 on the last fifth), a cone of .30 L s^2 backwards
def reach(a):   # length factor by the root angle (0 = one side, 90 = top, 270 = under the chin)
    a = a % 360
    if 220 < a < 320: return 0.
    return 1. if a <= 180 else 1. - .65 * min(1., (a - 180) / 40.) if a <= 220 else 1. - .65 * min(1., (360 - a) / 40.)
for k_, (num, Lw, back) in enumerate(((26, .22, 0.), (24, .40, .08), (20, .55, .16))):
    for j in range(num):
        a0 = 360. * (j + .5 * k_) / num + R1.uniform(-4, 4); f_ = reach(a0) * (1. - .55 * min(1., max(0., (a0 % 360 - 135.) / 45.)) * (a0 % 360 <= 220))   # those on his left end under the chin: shorter
        if not f_: continue
        L = .93 * Lw * WH * f_ * R1.uniform(.88, 1.12); t_ = np.linspace(0, 1, 17); bb = a0 + 55 * t_ + 25 * np.clip((t_ - .8) / .2, 0, 1); zz = -back * WH - .60 * L * t_ ** 2
        C = np.array([ring(180 - b_, .42 * WH + q * L, z_) for b_, q, z_ in zip(bb, t_, zz)])
        low_ = np.clip((.66 - C[:, 1]) / .24, 0, 1) * np.clip((np.abs(C[:, 0]) - .20) / .20, 0, 1); C = C - V(0, 0, .04) * (low_ * t_ ** 2)[:, None]; C[:, 1] = np.where(C[:, 1] < .27, .27 - (.27 - C[:, 1]) * .5, C[:, 1])
        if k_ == 2: C = C + V(0, .045, -.22) * (np.clip((C[:, 1] - .80) / .30, 0, 1) * t_ ** 3 * R1.uniform(.3, 1.4))[:, None]
        lock(C, RN, .085 * WH, k_, ([0, .33, .62, .84, 1], [.72, 1., .66, .34, .01])); RINGS.append(len(LOCKS) - 1); cut_last(R2.uniform(.29, .40))
        if k_ == 2 and f_ > .9: TIPS.append((C, RN, 180 - bb[-1], .42 * WH + L, zz[-1]))
for j in range(11):   # short black locks behind the crown: no daylight between head and ring
    a0 = 30 + 12 * j + R1.uniform(-3, 3); L = .17 * WH * R1.uniform(.9, 1.1); t_ = np.linspace(0, 1, 13); bb = a0 + 33 * t_
    lock(np.array([ring(180 - b_, .25 + q * L, -.07 * WH - .45 * L * q * q) for b_, q in zip(bb, t_)]), RN, .10 * WH, 0, ([0, .33, .62, .84, 1], [.72, 1., .66, .34, .01])); RINGS.append(len(LOCKS) - 1)
# behind the ring the whirl flows out: a coat blown backwards, longest at the withers, short at the rump
for z, a_list, L_, wd, rise in ((.20, (-66, -40, -13, 13, 40, 66), .58, .072, .30), (.06, (-84, -56, -28, 0, 28, 56, 84), .50, .068, .25), (-.08, (-84, -56, -28, 0, 28, 56, 84), .42, .062, .15),
                             (-.21, (-82, -54, -27, 0, 27, 54, 82), .34, .054, .055), (-.32, (-70, -42, -14, 14, 42, 70), .27, .046, .025), (-.41, (-52, -17, 18, 50), .19, .040, .0)):
    for a in a_list:
        a = np.radians(a + R1.uniform(-9, 9)); d = V(np.sin(a), np.cos(a), 0); o = V(0, .42, z + R1.uniform(-.03, .03)); s_ = np.linspace(.60, 0, 300); P_ = o + d * s_[:, None]; i = int(np.argmax(field_(K.base, P_) < 0))
        if not i: continue
        p = P_[i]; n_ = forge_.grads(A0, p[None])[0]; l = L_ * R1.uniform(.85, 1.15); tw = V(np.cos(a), -np.sin(a), 0)   # tw: the way of the turning, round the body
        up = rise * max(0., n_[1]) ** 2
        C = bez([p - n_ * .012, p + n_ * .022 + V(0, up * .8, -.28 * l) + tw * .04 * l, p + n_ * .022 + V(0, up, -.64 * l) + tw * .12 * l, p + n_ * .018 + V(0, up * .72 - .03, -1.0 * l) + tw * .22 * l], 11)
        face = unit(n_ + V(0, .2, 0))
        if C[:, 1].min() < .40: continue
        lock(C, face, wd * R1.uniform(.85, 1.15), 2 if (z > -.2 and n_[1] > .55 and R1.random() < .55) else 1)
for x, l in ((0, .24), (.04, .17), (-.04, .18)):   # the last wisp on the tail
    p = V(x, .34, -.84); lock(bez([p + V(0, -.02, .08), p + V(x, .03, -.03), p + V(x * 2.2, .02, -l * .65), p + V(x * .5 - .05, .07, -l)], 10), V(0, 1, .2), .030, 1)
# lightning deep between the middle and the outer ring
BOLTS = []
zb = lambda r: .030 - .075 * np.clip((r - .48) / .20, 0, 1)   # in front of the locks, seen from the front too
for path, w0 in ((((78, .430), (66, .485), (70, .520), (52, .565), (50, .615), (36, .650)), .0260), (((118, .440), (104, .495), (108, .540), (92, .580), (94, .625), (82, .665)), .0230),
                 (((172, .450), (158, .490), (162, .530), (146, .570), (144, .620), (132, .655)), .0250)):
    p = []
    for i in range(len(path) - 1):
        for t in np.linspace(0, 1, 4)[:-1]: q = lerp(V(*path[i], 0), V(*path[i + 1], 0), t) + (R1.uniform(-1, 1, 3) * V(3., .012, 0) if t else 0); p.append(ring(q[0], (q[1] + .08) * .84, zb(q[1] + .08))); BOLTS0.append(ring(q[0], q[1] + .08, -.10 * WH - .60 * .40 * WH * np.clip((q[1] + .08 - .42 * WH) / (.40 * WH), 0, 1) ** 2 + .005))
    BOLTS.append((np.array(p + [ring(path[-1][0], (path[-1][1] + .08) * .84, zb(path[-1][1] + .08))]), w0))
BT_ = cKDTree(np.array(BOLTS0))
for k, (C, side, F, w, col) in enumerate(LOCKS):
    C, side, F, w, col = UNCUT.get(k, (C, side, F, w, col))
    lit_ = BT_.query(C[len(C) // 2])[0] < .075
    if lit_ and col > 0: LOCKS[k] = LOCKS[k][:4] + (3,)
    strands(C, side, F, w, (2, 3, 4, 4)[col] if len(C) != 13 else 1, HA if col < 2 else HR, 'chest' if C[0, 2] > -.04 else 'spine' if C[0, 2] > -.24 else 'hips', wd=(.0075, .0085, .0095, .0085)[col])
print('locks', len(LOCKS))
TIPS = [t for t in TIPS if t[0][-1][1] > .60]
def ringw(v, bn, bi):   # the wheel sits on neck base and chest so that the head turns inside it; the coat lies on spine and hips
    w = bodyw(v, bn, bi); n = 0
    for i, l_ in enumerate(LOCKS):
        m = 5 * len(l_[0])
        if i in RINGS: w[n:n + m] = 0; w[n:n + m, bi['chest']] = 1
        n += m
    return w
def mane_part(bn, bi, one, S, Z=1024):
    vv, nn, uv, ff = [], [], [], []; o = 0; X5 = np.array([-1, -.5, 0, .5, 1.])
    for C, side, F, w, col in LOCKS:
        n = len(C); t = np.linspace(0, 1, n); jag = 1 + .16 * np.sin(t * 17 + o) * smooth(.15, .4, t)
        v = C[:, None] + side[:, None] * (w * jag)[:, None, None] * X5[None, :, None] + F[:, None] * (w[:, None] * (.34 * (1 - X5 ** 2) - .12))[..., None]
        v = v.reshape(-1, 3); nr = unit3(F[:, None] + side[:, None] * X5[None, :, None] * .55).reshape(-1, 3)
        f = np.array([z for i in range(n - 1) for j in range(4) for a in [5 * i + j] for z in ([a, a + 1, a + 5], [a + 1, a + 6, a + 5])]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        if (g * nr[f[:, 0]]).sum() < 0: f = f[:, ::-1]
        vv.append(v); nn.append(nr); uv.append(np.stack([np.tile((col + .015 + .97 * (X5 * .5 + .5)) / 4, n), np.repeat(t * .99 + .005, 5)], 1)); ff.append(f + o); o += 5 * n
    v = np.vstack(vv); y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); j = np.minimum((x * 4).astype(int), 3); u = (x * 4 % 1) * 2 - 1
    N3 = lambda a, b_, s, o_=3: noise3(np.stack([a, b_, a * 0 + s], -1).reshape(-1, 3), 1., o_).reshape(Z, Z) - .5
    hair_ = N3(u * 17 + j * 7 + N3(u * 2, y * 3, 5.) * 3, y * 2.6, 1.); fine = N3(u * 46 + j * 3, y * 6., 2., 2); soft = N3(u * 2 + j * 5, y * 4, 3.)
    c = np.zeros((Z, Z, 3))
    for k, cols in enumerate((['#100b22', '#21174a', '#40307a'], ['#05030a', '#160e2c', '#33245e'], ['#0b0717', '#2f2450', '#877ba8'], ['#0d081c', '#2c1c58', '#7d68c0'])):
        z = j == k; c[z] = ramp(cols, np.clip(y + soft * .35 + hair_ * .5, 0, 1)[z])
    c = c * (1 + hair_ * 1.1 + fine * .7)[..., None]; c = c * (1 - .45 * smooth(.20, .0, np.abs(u + soft * .5)) * smooth(.9, .2, y))[..., None]   # a dark parting down the middle
    edge = smooth(.55, .97, np.abs(u) + hair_ * .6) * smooth(.10, .5, y); c = mix(c, hexc('#4d3a86'), edge * np.where(j == 3, .0, np.where(j == 2, .35, .14))); c = mix(c, hexc('#8b6ee6'), edge * (j == 3) * .85)
    c = np.clip(c, 0, 1); em = c * .03 + hexc('#6a48d8') * (edge * (j == 3) * .30)[..., None]
    return dict(name='mane', v=v, n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(ff), w=ringw(v, bn, bi), color=dk.img_(c), emit=dk.img_(em), rough=1., double=True)
def bolt_part(bn, bi, one, S):
    vv, nn, uv, ff = [], [], [], []; o = 0
    for p, w0 in BOLTS:
        n = len(p); T = unit3(np.gradient(p, axis=0)); s_ = unit3(np.cross(T, np.tile(RN, (n, 1)))); wd = w0 * (1 - .8 * np.linspace(0, 1, n)) * np.minimum(1, .12 + np.linspace(0, 1, n) * 3.5)
        vv.append(np.stack([p - s_ * wd[:, None], p + RN * (wd * .5)[:, None], p + s_ * wd[:, None]], 1).reshape(-1, 3)); nn.append(np.tile(RN, (3 * n, 1))); uv.append(np.tile((.5, .5), (3 * n, 1)))
        ff.append(np.array([z for i in range(n - 1) for j in (0, 1) for a in [3 * i + j] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]) + o); o += 3 * n
    v = np.vstack(vv); c = np.ones((4, 4, 3)) * hexc('#d9ccff'); return dict(name='bolt', v=v, n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(ff), w=bodyw(v, bn, bi), color=dk.img_(c), emit=dk.img_(c * .8), rough=1., double=True)
def veil_part(bn, bi, one, S, Z=512):   # the outer tips dissolve into torn vapour, and loose shreds fly on round the same circle
    vv, nn, uv, ff = [], [], [], []; o = 0; g = np.random.default_rng(8); paths = []
    for C, face, th, ra, sb in TIPS:
        paths.append((bez([C[-4], C[-1], ring(th - 7, ra * 1.0, sb - .02), ring(th - 17, ra * .97, sb - .04)], 8), face, g.uniform(.026, .040)))
    for th in (20, 74, 128, 160):
        r = g.uniform(.80, .86) * (.82 if th < 0 or th > 185 else 1.); paths.append((bez([ring(th, r, -.34), ring(th - 6, r * 1.02, -.36), ring(th - 12, r, -.38), ring(th - 19, r * .96, -.40)], 8), RN, g.uniform(.030, .046)))
    for p, face, w0 in paths:
        m = len(p); t = np.linspace(0, 1, m); T = unit3(np.gradient(p, axis=0)); side = unit3(np.cross(np.tile(face, (m, 1)), T)); wd = w0 * np.sin(np.pi * (t * .86 + .10)); v = np.stack([p - side * wd[:, None], p + side * wd[:, None]], 1).reshape(-1, 3); j = int(g.integers(4))
        vv.append(v); nn.append(np.tile(face, (2 * m, 1))); uv.append(np.stack([np.tile((j + .03, j + .97), m) / 4, np.repeat(t * .99 + .005, 2)], 1)); ff.append(np.array([z for q in range(m - 1) for b_ in [2 * q] for z in ([b_, b_ + 2, b_ + 1], [b_ + 1, b_ + 2, b_ + 3])]) + o); o += 2 * m
    y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); N3 = lambda a, b_, s: noise3(np.stack([a, b_, a * 0 + s], -1).reshape(-1, 3), 1., 4).reshape(Z, Z) - .5
    u = (x * 4 % 1) * 2 - 1; q = np.abs(u + N3(x * 9, y * 4, 1.) * .9); al = smooth(1., .2, q) * np.clip(.80 + N3(x * 46, y * 7, 2.) * 2.2, 0, 1) * smooth(1., .35, y) * smooth(0, .12, y) * .85
    c = mix(np.broadcast_to(hexc('#231a40'), (Z, Z, 3)).copy(), hexc('#6f6394'), np.clip(.45 + N3(x * 12, y * 5, 3.) * 1.8, 0, 1)); v = np.vstack(vv)
    return dict(name='veilrim', v=v, n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(ff), w=bodyw(v, bn, bi), color=dk.rgba_(c, al), emit=dk.img_(c * .06), rough=1., double=True, blend=True)
SGO = ring(30, .80, -.32); SGX = unit(ring(-60, 1.) - RC); SGZ = unit(RN - SGX * (RN @ SGX)); SGY = np.cross(SGZ, SGX); SGY = SGY * np.sign(SGY[1])
def sign_part(bn, bi, one, S):
    vv, nn, uv, ff = [], [], [], []; o = 0; g = np.random.default_rng(12); nb = 7; bb = np.linspace(-1, 1, nb)
    def add(P, U, out):
        nonlocal o; n_, m_ = P.shape[:2]; f = np.array([t for i in range(n_ - 1) for j in range(m_ - 1) for p in [i * m_ + j] for t in ([p, p + 1, p + m_], [p + 1, p + m_ + 1, p + m_])]); v = P.reshape(-1, 3); gn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0)
        if gn @ out < 0: f = f[:, ::-1]
        vv.append(v); nn.append(np.tile(unit(out), (len(v), 1))); uv.append(U.reshape(-1, 2)); ff.append(f + o); o += len(v)
    for dy, dx, tilt, L_, Hh, k in ((.050, .0, .05, .170, .046, 0), (-.052, .030, -.17, .135, .040, 1)):
        ex = unit(SGX * np.cos(tilt) + SGY * np.sin(tilt)); ey = unit(np.cross(SGZ, ex)); ey = ey * np.sign(ey @ SGY); O_ = SGO + SGY * dy + SGX * dx
        teeth = lambda amp: amp * np.abs((np.arange(nb) % 2) - g.uniform(.0, .5, nb)) * g.uniform(.4, 1.5, nb)
        left = -L_ + teeth(.040); right = L_ - teeth(.036); a_ = left[None] + (right - left)[None] * np.linspace(0, 1, 12)[:, None]; b_ = np.tile(bb * Hh, (12, 1))
        pt = lambda p, q, d: O_ + ex * p[..., None] + ey * q[..., None] + SGZ * d
        U = np.stack([(a_ + .19) / .38, b_ / .09 + .5 + .1 * k], 2)
        for sd in (1, -1): add(pt(a_, b_, sd * .0065), U * V(1, .8), SGZ * sd)
        for i, j, out in ((slice(None), 0, -ey), (slice(None), -1, ey), (0, slice(None), -ex), (-1, slice(None), ex)):
            ar, br = a_[i, j], b_[i, j]; add(np.stack([pt(ar, br, .0065), pt(ar, br, -.0065)], 0), np.stack([np.tile(np.linspace(0, 1, len(ar)), (2, 1)), np.tile(np.array([[.91], [.97]]), (1, len(ar)))], 2), out)
    Z = 512; y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); ns = noise3(np.stack([x * 4, y * 34, 0 * x], -1).reshape(-1, 3), 1., 3).reshape(Z, Z) - .5
    c = ramp(['#3a251c', '#6b4a34', '#96714c'], np.clip(.55 + ns * 1.6 + .2 * np.sin(y * 110 + ns * 9), 0, 1).ravel()).reshape(Z, Z, 3); c = mix(c, hexc('#c39a68'), smooth(.89, .92, y))
    v = np.vstack(vv); return dict(name='sign', v=v, n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(ff), w=one(o, 'orbB'), color=dk.img_(c * .72), emit=dk.img_(c * .04), rough=.95, double=True)
K.pal('nail', ['#2a2730', '#777382', '#c9c6d4'], rough=.35)
np_ = SGO + SGY * .050 - SGX * .085
K.hard2([np_ - SGZ * .020, np_ + SGZ * .030, np_ + SGZ * .052 + SGY * .012, np_ + SGZ * .052 + SGY * .040], [.0052, .0052, .0048, .0016], 'nail', 'orbB', False, n=10, seg=6)
LEAVES = []   # (middle, long axis, normal, size, colour, bone)
def on_swirl(k, t, lift, sd):
    C, out, side, r, share, S_ = EDGE[k]; i = int(t * (len(C) - 1)); return C[i] + out[i] * r[i] * lift + side * r[i] * sd, out[i], side, S_['bone']
for th, r in ((92, .83), (118, .82), (66, .80), (146, .84), (178, .80), (204, .66), (6, .81), (-20, .66), (222, .62), (44, .86), (162, .76)):
    T_ = unit(ring(th - 8, r) - ring(th, r)); p = ring(th, r, -.32 + R1.uniform(-.02, .04)); LEAVES.append((p, unit(T_ + R1.normal(size=3) * .25), unit(RN + R1.normal(size=3) * .45), R1.uniform(.040, .056), int(R1.integers(4)), 'orbA' if 45 < th < 135 else 'orbB' if th >= 135 else 'orbC'))
def leaf_part(bn, bi, one, S):
    vv, nn, uv, ff, ww = [], [], [], [], []; o = 0; s_ = np.linspace(0, 1, 9); wd = np.sin(np.pi * s_ ** .75) * (1 - .15 * (np.arange(9) % 2))
    for p, a, n, L_, col, b_ in LEAVES:
        a = unit(a - n * (a @ n)); t = np.cross(n, a); v = np.stack([p + a * ((s_ - .5) * 2 * L_)[:, None] + t * (wd * L_ * .55 * x)[:, None] + n * (L_ * (.25 * abs(x) + .35 * (s_ - .5) ** 2))[:, None] for x in (-1, 0, 1)], 1).reshape(-1, 3)
        f = np.array([z for i in range(8) for j in range(2) for q in [i * 3 + j] for z in ([q, q + 3, q + 1], [q + 1, q + 3, q + 4])]); vv.append(v); nn.append(np.tile(n, (27, 1))); ff.append(f + o); o += 27; ww.append(one(27, b_))
        uv.append(np.stack([np.tile((col + np.array([.05, .5, .95])) / 4, 9), np.repeat(s_ * .96 + .02, 3)], 1))
    Z = 256; y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); c = np.zeros((Z, Z, 3)); j = np.minimum((x * 4).astype(int), 3)
    for i, h_ in enumerate(('#b07a2c', '#8d8a35', '#a8492a', '#c9a046')): c[j == i] = hexc(h_)
    u = (x * 4 % 1) * 2 - 1; c = c * (1 - .45 * smooth(.10, .0, np.abs(u)) - .25 * smooth(.14, .0, np.abs(((y * 6 - np.abs(u) * 1.3) % 1) - .5)))[..., None]
    return dict(name='leaves', v=np.vstack(vv), n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(ff), w=np.vstack(ww), color=dk.img_(c), emit=dk.img_(c * .18), rough=.85, double=True)
K.pal('twig', ['#2a1b18', '#5a4030', '#8a6a48'], rough=.95)
for th, r, bone in ((106, .79, 'orbA'), (164, .80, 'orbB'), (-4, .78, 'orbC')):
    T_ = unit(ring(th - 10, r) - ring(th, r)); p = ring(th, r, -.33); o_ = unit(p - RC); m_ = p + T_ * .085 + o_ * .012
    K.hard2([p - T_ * .03, p + T_ * .03, m_, p + T_ * .15 + o_ * .02], [.012, .011, .008, .0022], 'twig', bone, False, n=10, seg=6)
    for q_, dd in ((m_, unit(T_ + o_ * 1.2)), (lerp(p, m_, .5), unit(T_ - o_ * .9 + RN * .4))): K.hard2([q_, q_ + dd * .038, q_ + dd * .070], [.0060, .0042, .0014], 'twig', bone, False, n=8, seg=5)
# the fur between the ears and the shoulders grows into long dark strands that run up into the cloud
def strand(p, tgt, l, w, bone, to):
    n = forge_.grads(A0, p[None])[0]; d = unit(tgt - p); stroke([p - n * .012, p + unit(d * .4 + n * .5 + V(0, 0, -.7)) * l * .4, p + unit(d + n * .15 + V(0, 0, -.6)) * l * .75, p + unit(d + V(0, .25, -.6)) * l], w, n, bone, False, prof=([0, .2, .5, 1], [.7, 1., .7, .03]), cross=0., kind=int(R1.integers(4)), m=8, nc=2)
    to.extend(ST[-1:]); del ST[-1:]
under = lambda p: 'chest' if p[2] > -.04 else 'spine' if p[2] > -.24 else 'hips'
def neck_at(th, q):   # a thick neck from the back of the skull into the ring
    a = np.radians(th); under_ = max(0., -np.sin(a)) ** 3; return ring(th, lerp(.22, .43 - .12 * under_ - .04 * max(0., -np.sin(a)), q ** .8), lerp(.05, -.18, q))
for k in range(300):
    th = 360. * k / 300 + R1.uniform(-6, 6); q0 = R1.uniform(.10, .55); tu = R1.uniform(18, 34); l = R1.uniform(.40, .65)
    P = [neck_at(th - tu * j / 3, min(.98, q0 + l * j / 3)) + RN * (.004 + .016 * np.sin(np.pi * j / 3.4)) for j in range(4)]
    stroke(P, .013 * J(.3), RN, ['head', 'neck', 'chest'], False, prof=([0, .2, .55, 1], [.6, 1., .65, .03]), cross=0., kind=int(R1.integers(4)), m=7, nc=2); (HR if k % 3 == 0 else HA).extend(ST[-1:]); del ST[-1:]
for sg in (1, -1):   # cheek and jaw tufts, already drawn round with the storm
    for k in range(24):
        y_, z_ = R1.uniform(-.19, -.02), R1.uniform(-.05, .08)
        p0, n = K.hit(h(0, y_, z_), V(sg, -.1, 0), .6); th0 = float(np.degrees(np.arctan2((p0 - RC) @ RGW, p0[0]))); e_ = ring(th0 - R1.uniform(20, 46), R1.uniform(.39, .45), R1.uniform(-.14, -.08))
        stroke([p0 - n * .014, p0 + n * .050 + V(0, 0, -.05), lerp(p0, e_, .66) + n * .045, e_], (.021 if k % 3 == 0 else .013) * J(.25), unit(RN + n * .4), ['head', 'head', 'neck', 'chest'], False, prof=([0, .18, .5, 1], [.75, 1., .62, .02]), cross=0., kind=int(R1.integers(4)), m=11, nc=3); (HR if k % 2 else HA).extend(ST[-1:]); del ST[-1:]
def swept(p):   # the way of the whirl at this point, seen from the front
    th = np.arctan2((p - RC) @ RGW, p[0]); return V(np.sin(th), 0, 0) - RGW * np.cos(th)
for sg in (1, -1):
    for k in range(7):   # 14 tufts, on the edge only, never on the face
        y_ = lerp(-.195, -.005, (k + R2.uniform(.2, .8)) / 7); p0, n = K.hit(h(0, y_, R2.uniform(-.02, .03)), V(sg, 0, 0), .6); out = unit(n * V(1, 1, 0)); t_ = swept(p0); L = R2.uniform(.125, .180)
        for q in range(4):
            d = V(*R2.uniform(-1, 1, 3)) * .012; l = L * (1. if q == 0 else R2.uniform(.55, .85))
            stroke([p0 - n * .016 + d, p0 + out * l * .45 + t_ * l * .15 + d, p0 + out * l * .72 + t_ * l * .55 + V(0, 0, -.25 * l) + d * 1.6, p0 + out * l * .78 + t_ * l * 1.0 + V(0, 0, -.6 * l) + d * 2], .019 if q == 0 else .012, unit(V(0, .2, 1) + out * .3), 'head', False,
                   prof=([0, .2, .55, 1], [.8, 1., .6, .02]), cross=0., kind=int(R2.integers(4)), m=8, nc=2); HR.extend(ST[-1:]); del ST[-1:]
for k in range(26):   # the crown line
    x_ = lerp(-.12, .12, (k + R2.uniform(.1, .9)) / 26); p0, n = K.hit(h(x_, .02, R2.uniform(-.04, .01)), V(0, 1, 0), .6); l = R2.uniform(.040, .095); t_ = swept(p0)
    stroke([p0 - n * .010, p0 + n * l * .6 + t_ * l * .15, p0 + n * l * .85 + t_ * l * .55 + V(0, 0, -.3 * l), p0 + n * l * .9 + t_ * l * .9 + V(0, 0, -.6 * l)], .012 * R2.uniform(.8, 1.2), V(0, .25, 1), 'head', False,
           prof=([0, .2, .55, 1], [.9, 1., .55, .02]), cross=0., kind=int(R2.integers(4)), m=6, nc=2); HA.extend(ST[-1:]); del ST[-1:]
def ruff_part(bn, bi, one, S, Z=512):
    na, nq = 37, 6; v = np.array([neck_at(360. * i / (na - 1), q) for q in np.linspace(0, 1, nq) for i in range(na)])
    f = np.array([z for r in range(nq - 1) for i in range(na - 1) for o in [r * na + i] for z in ([o, o + 1, o + na], [o + 1, o + na + 1, o + na])])
    n = unit3(RN * 1. - unit3(v - RC - RN * ((v - RC) @ RN)[:, None]) * .5); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    if (g * n[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    uv = np.array([(i / (na - 1) * .996 + .002, q * .996 + .002) for q in np.linspace(0, 1, nq) for i in range(na)])
    q = np.repeat(np.linspace(0, 1, nq), na); w = np.zeros((len(v), len(bn)), np.float32); h_ = np.clip(1 - q / .5, 0, 1); c_ = np.clip((q - .5) / .5, 0, 1); w[:, bi['head']] = h_; w[:, bi['neck']] = 1 - h_ - c_; w[:, bi['chest']] = c_
    y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); N3 = lambda a, b_, s_: noise3(np.stack([a, b_, a * 0 + s_], -1).reshape(-1, 3), 1., 3).reshape(Z, Z) - .5
    hr = N3(x * 90 + y * 14 + N3(x * 12, y * 4, 5.) * 3, y * 5, 1.); soft = N3(x * 14, y * 4, 3.)
    col = ramp(['#130d28', '#241a50', '#43337f'], np.clip(.15 + y * .6 + hr * 1.5 + soft * .5, 0, 1).ravel()).reshape(Z, Z, 3)
    return dict(name='ruff', v=v, n=n, uv=uv, f=f, w=w, color=dk.img_(col), emit=dk.img_(col * .10), rough=1., double=True)
for lst in (HA, HR, CREST):
    mid = np.array([e[0].mean(0) for e in lst]); keep_ = ~((mid[:, 1] < .34) & (np.abs(mid[:, 0]) < .12) & (mid[:, 2] > -.34) & (mid[:, 2] < .18)); lst[:] = [e for e, k_ in zip(lst, keep_) if k_]
for C, face, th, ra, sb in TIPS:   # thin threads off the hooks
    for k in range(2):
        a_ = R1.uniform(-4, 4); stroke([C[-3], C[-1] + RN * .006, ring(th - 6 + a_, ra * R1.uniform(.97, 1.04), sb - .02), ring(th - 18 + a_, ra * R1.uniform(.92, 1.0), sb - .04)], .0042 * J(.3), RN, 'chest', False, prof=([0, .2, .55, 1], [.4, 1., .6, .03]), cross=0., kind=int(R1.integers(4)), m=8, nc=2); WSP.extend(ST[-1:]); del ST[-1:]
print('strands', len(HA), len(HR))
dk.ready()
# ============================================================ stance: four feet planted wide, front paws a little inwards, the head pushed forward and tilted
K.pose = dict(spine=[.02, .0, .0], chest=[.03, .0, .0], neck=[.02, .0, .0], head=[.0, .06, -.17], jaw=[.0, .0, .0], tail0=[.05, .10, 0], tail1=[-.10, .16, 0], tail2=[-.16, .20, 0], tail3=[-.2, .20, 0])
for n_, T_, p_, a_ in (('faR', (.290, .070, .235), (.9, .1, -.6), -.24), ('faL', (-.290, .070, .200), (-.9, .1, -.6), .24), ('baR', (.225, .070, -.270), (.5, 0, 1.), .10), ('baL', (-.225, .070, -.350), (-.5, 0, 1.), -.10)):
    t3 = [n_[0] + k + n_[2] for k in 'abc']; limb_to(tuple(t3), V(*T_), p_); K.pose[t3[2]] = dk.eul(rot(0, np.degrees(a_), 0) @ dk.world(t3[1])[0].T)
def solid(fn):   # fur is cut out, not see-through: it writes depth and stays dense in the running game
    def g(*a): o = fn(*a); o['blend'] = False; return o
    return g
def board(fn):   # no holes at all: these blades are for the far model
    def g(*a): o = fn(*a); o['blend'] = False; o['color'] = o['color'].convert('RGB'); return o
    return g
PARTS = [ruff_part, mane_part, bolt_part, veil_part, sign_part, leaf_part]
extras(PARTS if os.environ.get('GREY') else PARTS + [board(strokes(lst=CREST, edge=.18, root=.6, deep='#100c20', main='#231e3b', rim='#584b9c', hot='#8175c4', glow=.05, dry=.8, name='crest', strong=1., seed=12.)), strokes(lst=WSP, thread=True, main='#231d3e', rim='#40367c', hot='#8175c4', glow=.12, fade=.10, name='wisps', strong=.92, seed=5.), strokes(lst=STV, thread=True, main='#0b0a18', rim='#221b50', hot='#4a3ca0', glow=.08, fade=.45, name='air', strong=.55, seed=7.), strokes(lst=STB, thread=True, main='#0d0b1c', rim='#2a2258', hot='#6355b0', glow=.12, fade=.35, name='storm', strong=.88, seed=2.),
        solid(strokes(lst=HA, edge=.18, root=.7, deep='#100c20', main='#1f1a34', rim='#453c80', hot='#7468b0', glow=.03, dry=.80, name='fur', strong=1., seed=9.)), solid(strokes(lst=HR, edge=.38, root=.7, deep='#100c20', main='#2b2549', rim='#7565c8', hot='#b3a6f2', glow=.10, dry=.62, name='furrim', strong=1., seed=12.)), solid(strokes(lst=HC_, edge=.05, root=0., deep='#777893', main='#c6c7da', rim='#e4e5f2', hot='#f4f5ff', glow=.06, dry=.9, name='moonfur', strong=1., seed=31.)), solid(strokes(lst=HE, edge=.30, root=.4, deep='#090611', main='#140f28', rim='#2b2252', hot='#4a3d86', glow=.02, dry=.70, name='earfur', strong=1., seed=3.)), solid(strokes(lst=HD, edge=.05, root=0., deep='#1d1932', main='#28223f', rim='#332c50', hot='#3e365c', glow=.0, dry=.95, name='facefur', strong=1., seed=21.)), solid(strokes(lst=HX, edge=.05, root=0., deep='#322a4b', main='#3e3559', rim='#4a4066', hot='#544a70', glow=.0, dry=.95, name='midfur', strong=1., seed=22.)), solid(strokes(lst=HM, edge=.05, root=0., deep='#443b62', main='#554a74', rim='#62577f', hot='#6d6289', glow=.0, dry=.95, name='palefur', strong=1., seed=23.))])
from wonder import wonder
wonder(K, trace='shadow', heart=tuple(C0), pulse=1.0, power='chest', reach=.35)
def greyed(path):   # first step of a design round: plain clay, only the shapes speak
    d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'].startswith('eye') or m['name'] == 'mouth': continue
        g = .20 if m['name'] in ('mane', 'bolt') else .42 if m['name'] == 'skin' else .30
        for k in ('normalTexture', 'emissiveTexture', 'occlusionTexture', 'emissiveFactor', 'extensions'): m.pop(k, None)
        m['pbrMetallicRoughness'] = dict(baseColorFactor=[g, g, g, 1], metallicFactor=0, roughnessFactor=.9)
        if m['name'] == 'veilrim': m['pbrMetallicRoughness']['baseColorFactor'] = [g, g, g, 0]; m['alphaMode'] = 'BLEND'
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
def matt(path):
    d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('mane', 'veilrim', 'ruff'): m.setdefault('extensions', {})['KHR_materials_specular'] = dict(specularFactor=0.); j['extensionsUsed'] = sorted(set(j.get('extensionsUsed', []) + ['KHR_materials_specular']))
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
import struct, json
if __name__ == '__main__':
    K.save(res=.0060, tris=14900); import json; p_ = sys.argv[1] + '.json'; J_ = json.load(open(p_)); J_['whole'] = ['mane', 'storm']; J_['lid'] = '#262040'; json.dump(J_, open(p_, 'w'))
    matt(sys.argv[1])
    if os.environ.get('GREY'): greyed(sys.argv[1])
