"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.  ONE IDEA: a storm at night with a mouth and legs. A thundercloud breaks over his back like a wave: three big swirls that carry what he ran through.
Power: the night storm, its wind lies on him as a coat and flashes lilac inside, he attacks with jaws out of the middle of it. He never turns like a top: four legs on the ground.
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
B('orbA', 'chest', [0, 1.500, .000]); B('orbB', 'spine', [.200, 1.110, -.250]); B('orbC', 'hips', [0, .960, -.620])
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
e('head', (.122, .140, .140), (.098, .058, .092), .07)   # the heavy bone over the eye runs into the forehead
e('head', (.160, -.080, .105), (.070, .070, .095), .06); e('jaw', (.150, -.128, .085), (.066, .060, .095), .05)   # the cheek is full behind the corner of the mouth, no hollow
c('jaw', (0, -.175, .020), (0, -.160, .265), .118, .080, .07); c('jaw', (.140, -.135, .010), (.070, -.158, .220), .085, .058, .06); e('jaw', (0, -.182, .300), (.066, .042, .046), .035)
my_ = lambda z: -.122 + .046 * smooth(.30, .17, z)   # the line of the mouth
for z0_, z1_, r_ in ((.330, .46, .168), (.270, .330, .150)): b.slab('jaw', h(0, my_(z0_), z0_), h(0, my_(z1_), z1_), r_ * H, r_ * H, unit(V(0, z1_ - z0_, -(my_(z1_) - my_(z0_)))), .034, .006 * H, op=-1)
e('head', (.068, -.066, .292), (.080, .070, .098), .030); e('head', (0, .014, .398), (.056, .044, .052), .022)   # whisker pads, bridge of the nose
K.freeze(); LK = unit(V(.69, .10, .72)); q_ = h(.052, .070, .112); t_ = np.linspace(0, .4, 400); AT = tuple((q_ + LK * t_[np.argmax(field_(K.base, q_ + LK * t_[:, None]) > 0)] - K.hc) / H); print('eye at', AT)
_g = np.array([(-1.04, .00), (-.70, .48), (-.10, .66), (.56, .80), (.98, .30), (.74, -.48), (.06, -.76), (-.66, -.52)])
_c = catmull(np.c_[np.vstack([_g[-3:], _g, _g[:3]]), np.zeros(14)], 14 * 12 - 11)[:, :2]; EYES['guest'] = [tuple(q) for q in _c[36:36 + 96:4]]   # one round line without corners
ball_socket(K, AT, tuple(LK), .051, -14, ahead=.40)
from eyes import alive
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k):
    q, g = _ep0(x, y, shape, **{**k, 'spark': 0., 'edge': .10}); q, g = alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.75, fibre=1.2, edge=.10, glint=1., calm=.0); q = np.array(q)
    s2 = smooth(1.3, .5, np.hypot((x - .26) / .15, (y + .27) / .085)) * .38; inn = poly(x.ravel(), y.ravel(), np.array(shape, float)).reshape(x.shape); wet = smooth(.055, .02, np.abs(inn + .125)) * smooth(-.22, -.42, y) * smooth(.80, .25, np.abs(x)) * .24
    for a_, c_ in ((s2, V(1., .85, .45)), (wet, V(1., .93, .70))): q[..., :3] = q[..., :3] * (1 - a_[..., None]) + c_ * a_[..., None]; g = g * (1 - a_[..., None]) + c_ * .25 * a_[..., None]
    return q, g
hero.eye_paint = eye_paint
K.look('guest', at=AT, look=tuple(LK), size=.051, top='#9a4a06', low='#ffe066', tilt=-14, lid=.0085, slit=.46, tall=.58, iris=(.02, .0, .92), glow=.60, white='#2a1406', lash='#0a0812', pupil='#040308')
LIPS = []
for x_, r_ in ((.128, .026),): u_ = unit(V(x_, 0, .19)); q_ = K.hit(h(0, my_(.33) + .026, .20), u_, .4)[0]; LIPS.append(q_); b.ell('jaw', V(q_[0], K.hc[1] + (my_(.33) - .040) * H, q_[2]) - u_ * .058 * H, V(.050, .026, r_) * H, .045 * H)   # the lower lip swells in front of the roots of the teeth
b.cut('head', h(.027, .014, .440), V(.011, .009, .016) * H, .006 * H, rot(0, 30, -20))
e('head', (.184, .158, -.082), (.046, .048, .034), .045)   # thick root of the ear
K.my = lambda P: K.hc[1] + H * my_((P[:, 2] - K.hc[2]) / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .56, .15), V(0, .60, .30), HC], 60); BL = catmull([V(0, .58, .24), V(0, .50, .10), V(0, .44, -.16), V(0, .39, -.42), V(0, .39, -.52)], 80); K.nline, K.bline = NL, BL
# ============================================================ teeth, claws, ears
K.pal('tooth', ['#7a6f88', '#ddd5da', '#fbf6ee'], rough=.30); K.pal('claw', ['#241d38', '#8f86b8', '#f1edff'], glow=.06, rough=.30); K.pal('earin', ['#2a0614', '#8c1426', '#d4303a', '#7a1228'], rim='#160a1c', rimw=.34, glow=.26, rough=.9); K.pal('ember', ['#ff5a24', '#ffb060', '#ff5a24'], glow=1., rough=.8); K.pal('earout', ['#15112a', '#241d44'], rough=.9); K.pal('white', ['#4a4278', '#8d85b8', '#b9b2dd'], glow=.0, rough=.5)
def fang(x, L_, r, out=.012, lean=0.):   # grows in the lower jaw behind the lip, comes out of the line of the mouth and lies over the upper lip. x: place along the lip, its sign = side; L_: how far it shows
    sd = np.sign(x); u = unit(V(x, 0, .19)); at = lambda y: K.hit(h(0, my_(.33) + y, .20), u, .4)[0]; hi, top = at(.026), at(max(.034, L_ * .9)); dn = unit(V(*u)); Y = lambda y: K.hc[1] + (my_(.33) + y) * H; S_ = V(sd * lean, 0, 0) * H
    B_ = lambda p, k, y: V((p + dn * k * H)[0], Y(y), (p + dn * k * H)[2]) + S_ * max(y, 0)
    K.hard2([B_(hi, -.060, -.040), B_(hi, -.034, -.014), B_(hi, out * .3, L_ * .26), B_(lerp(hi, top, .6), out, L_ * .64), B_(top, out * .6, L_)], [r * .9 * H, r * H, r * .92 * H, r * .54 * H, .0014], 'tooth', 'jaw', False, n=28, seg=16)
fang(.132, .084, .0165, out=.012, lean=.22); fang(-.118, .048, .0125, out=.010, lean=.16); fang(.078, .036, .0074, out=.004); fang(.188, .042, .0082, out=.004)
K.pal('tongue', ['#5a1626', '#9c3246', '#b8485a', '#a83c4e'], rough=.30)
K.hard2([h(0, -.112, .075), h(0, -.120, .150), h(0, -.128, .230), h(0, -.134, .290), h(0, -.136, .322)], [.050 * H, .066 * H, .068 * H, .054 * H, .012 * H], 'tongue', 'jaw', False, flat=.26, up=(0, 1, 0), n=22, seg=18)
for bn, p, d, s in TOE: K.hard2([p - d * .014, p + d * .014 * s + V(0, .003, 0), p + d * .042 * s + V(0, -.002, 0), p + d * .064 * s + V(0, -.012, 0)], [.0130 * s, .0135 * s, .0085 * s, .0010], 'claw', bn, n=12, seg=10)
EB, ET = (.168, .150, -.050), (.318, .385, -.105)
EC, EW, EF, ES = dish(EB, ET, .122, (.42, .05, 1.), cup=.36, m=40, n=25, prof=([0, .15, .4, .68, .88, 1], [.80, .95, 1., .90, .62, .0]))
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
CP = np.array([K.hit(V(x, y, .10), V(x * .8, -.10, 1), .5)[0] for x, y, _ in CR]); CT = cKDTree(CP); CWD = lambda j: .064 * np.sin(np.pi * (j + 1) / 42) ** .6; moonw = lambda P: (lambda d, j: d - CWD(j) * (1 + 1.1 * (noise3(P, 34., 2) - .5) + .55 * np.maximum(0, np.abs(j / 40. - .5) * 2 - .45) * np.sign(np.sin(j * 2.1))))(*CT.query(P))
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
crescent = lambda A, N, q, P: (smooth(.008, -.010, moonw(P)) * (P[:, 2] > .15), '#eeebff', .42)
lipe = lambda A, N, q, P: (smooth(.034, .016, np.abs(q[:, 1] - my_(q[:, 2]) - .010)) * smooth(.195, .260, q[:, 2]) * .60, '#7d6f9e', .0)   # a paler lip, so that the grin can be read in the dark
K.coat('#1f1b34', '#1e1a32', '#352e50', 'fur', .018, .5, tone=.40, bellyw=.35, nose=None, mouthc='#2a0f1c', rough=.86, flow=comb, marks=[rimv, throat, muz, chk, brow, paw, crescent, lipe, slit, nose, scarl, scar])
_sk = K._skin
def skin_(P, N): c_, hm, ro, em = _sk(P, N); q = K.hp(P); o = smooth(1.12, .96, ns_(q)); hm = hm * (1 - .75 * smooth(.012, -.006, moonw(P)) * (P[:, 2] > .15)); hm = hm * (1 - o) * (1 - smooth(2.2, 1.2, groove(q))) - .004 * smooth(1.5, .2, groove(q)) - .005 * o * smooth(.0055, .001, np.abs(q[:, 0])) * (q[:, 1] < .012); return c_, hm, lerp(ro, .22, o), em
K._skin = skin_
# the crooked grin: after painting, one corner of the mouth is drawn up and the lip swells over the fang. Works on every part, so nothing comes apart
def grin(v):
    u = (v - K.hc) / H; g = lambda c0, r: np.exp(-(((u - V(*c0)) / V(*r)) ** 2).sum(1)); a = g((.150, -.082, .205), (.075, .050, .080)); f = g((.112, -.095, .330), (.055, .040, .050)); l = g((-.150, -.085, .200), (.075, .050, .080))
    return v + H * (V(.014, .050, -.014) * a[:, None] + V(.012, .012, .010) * f[:, None] + V(0, -.010, 0) * l[:, None])
CLOUD = ('cloud', 'sign', 'leaves', 'veilrim', 'wisps', 'storm', 'air')
def shorten(v, jw):
    """the muzzle pushed back (the lower jaw less: an under-bite), the whole head broader, the jaws deeper. jw: share of the jaw bone at every point"""
    u = (v - K.hc) / H; w = smooth(-.24, -.06, u[:, 2]) * smooth(-.46, -.30, u[:, 1]); o = u.copy()
    d = np.maximum(u[:, 2] - .165, 0); d = np.where(d < .05, d * d / .10, d - .025); k = .36 - .15 * jw
    low = np.maximum(-.075 - u[:, 1], 0)
    o[:, 0] = u[:, 0] * (1 + w * (.17 + .07 * smooth(.0, -.14, u[:, 1]) + .10 * smooth(.19, .30, u[:, 2])))
    o[:, 1] = u[:, 1] - w * low * .20 * smooth(.02, .16, u[:, 2]) + w * .018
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
for a, L_, r, l in ((-58, .062, .0165, .3), (57, .055, .0155, -.4), (-34, .026, .0085, 0), (-20, .032, .0090, .5), (-7, .024, .0080, 0), (9, .030, .0090, -.3), (24, .024, .0080, 0), (37, .030, .0090, .4), (-76, .034, .0120, 0), (76, .032, .0120, 0)): inner(a, True, L_, r, l)
for a, L_, r, l in ((-66, .042, .0130, .4), (-46, .056, .0145, -.3), (-27, .026, .0085, .3), (-12, .032, .0090, 0), (3, .022, .0080, .4), (15, .028, .0085, 0), (66, .036, .0120, 0)): inner(a, False, L_, r, l)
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
for k in range(220):   # the white crescent: smooth and shining, a short fringe only at its edge. Not a hair of it moves
    s_ = .06 + .88 * (k + .5) / 300; j = int(s_ * 40); x, y, _ = CR[j]; T = unit(CR[min(40, j + 1)] - CR[max(0, j - 1)]); N2 = V(-T[1], T[0], 0); o = (1 if k % 2 else -1) * U(.70, .92); q_, n = K.hit(V(x, y, .10) + N2 * CWD(j) * o, V(x * .8, -.10, 1), .5)
    hair(q_, n, T * .7 + N2 * np.sign(o) * .9, .048 * J(.45) * (.5 + .5 * np.sin(np.pi * s_)), .0062, 'chest', to=HC_, sink=.002, lift=.001, m=4, prof=([0, .2, .5, 1], [.7, 1., .7, .05]))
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
def grid_(P):   # P (n, m, 3), closed round m (first column = last). Faces outwards, normals
    n, m = P.shape[:2]; d_ = unit3((P - P[:, :-1].mean(1, keepdims=True)).reshape(-1, 3)).reshape(P.shape); Q_ = P.reshape(-1, 3); P = P + d_ * ((noise3(Q_, 19., 2) - .5) * .050 + (noise3(Q_ + 3.1, 41., 2) - .5) * .022).reshape(n, m, 1); P[:, -1] = P[:, 0]
    f = np.array([t for i in range(n - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + 1, o + m], [o + 1, o + m + 1, o + m])])
    du = np.gradient(P, axis=0); dv = np.gradient(P, axis=1); dv[:, 0] = dv[:, -1] = (P[:, 1] - P[:, -2]) / 2; N = np.cross(du, dv); c = P[:, :-1].mean(1, keepdims=True)
    if (N * (P - c)).sum() < 0: N = -N
    N = unit3(N.reshape(-1, 3)); v = P.reshape(-1, 3); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    if (g * N[f].mean(1)).sum() < 0: f = f[:, ::-1]
    return v, N, f
# the three swirls: middle of the spiral (x, y, z), radius, angle where it leaves the back, how far it winds, turn of its plane (degrees), thickness, root, bone
SWIRL = [dict(c=(-.02, 1.175, .050), R=.335, a0=212, a1=-178, yaw=-30, th=.140, root=(0, .620, -.250), bone='orbA', par='chest'),
         dict(c=(.27, .960, -.430), R=.235, a0=208, a1=-170, yaw=-40, th=.108, root=(.02, .480, -.340), bone='orbB', par='hips'),
         dict(c=(.14, .710, -.670), R=.170, a0=222, a1=-160, yaw=-24, th=.078, root=(0, .400, -.480), bone='orbC', par='hips')]
def spiral(S_, n=62):
    y_ = np.radians(S_['yaw']); F = V(np.sin(y_), 0, np.cos(y_)); U_ = V(0, 1, 0); C = V(*S_['c']); P = []
    for t in np.linspace(0, 1, 60): a = np.radians(lerp(S_['a0'], S_['a1'], t)); r = S_['R'] * (1 - .80 * t ** .92); P.append(C + (F * np.cos(a) + U_ * np.sin(a)) * r)
    stem = lerp(V(*S_['root']), P[0], .55) - F * .05; return line([V(*S_['root']), stem] + P[::3] + [P[-1]], n), F, np.cross(F, U_), C
PIECES, EDGE = [], []
def bodyw(v, bn, bi):   # the storm stands firm on the body: chest in front, spine, hips behind, softly from one to the next
    w = np.zeros((len(v), len(bn)), np.float32); f = smooth(-.16, .08, v[:, 2]); h_ = smooth(-.14, -.40, v[:, 2])
    w[:, bi['chest']] = f; w[:, bi['hips']] = h_ * (1 - f); w[:, bi['spine']] = 1 - f - h_ * (1 - f); return w   # (points, normals, faces, weights(bone name, parent name, share), outer-ness)
for k_, S_ in enumerate(SWIRL):
    C, F, side, cen = spiral(S_); n = len(C); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); out = np.cross(T, side)
    out = unit3(out * np.sign(((C - cen) * out).sum(1) + 1e-9)[:, None]); out[:14] = unit3(np.cross(T[:14], side) * np.sign((np.cross(T[:14], side) @ (V(0, 1, -.6)))[:, None]))
    for i in range(1, n):
        if out[i] @ out[i - 1] < 0: out[i] = -out[i]
    r = S_['th'] * (np.interp(t, [0, .10, .30, .55, .80, 1], [.62, 1., 1., .86, .66, .34])); arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    bump = np.abs(np.sin(arc / (S_['th'] * 1.05) * np.pi + k_)) ** .7   # round bellies of cloud along the outer edge
    an = np.linspace(0, 2 * np.pi, 21); ca, sa = np.cos(an), np.sin(an); sa[-1], ca[-1] = sa[0], ca[0]
    ro = r[:, None] * (1 + np.maximum(ca, 0)[None] * (.62 * bump - .12)[:, None] * smooth(1., .7, t)[:, None]); P = C[:, None] + out[:, None] * (ro * ca[None])[..., None] + side[None, None] * (r[:, None] * sa[None] * 1.08)[..., None]
    share = smooth(.02, .22, t); PIECES.append((*grid_(P), (S_['bone'], S_['par'], np.repeat(share, len(an))), np.repeat(t, len(an)), np.tile(np.maximum(ca, 0), n)))
    EDGE.append((C, out, side, r * (1 + .5 * bump * smooth(1., .7, t)), share, S_))
def puff(c, rad, bone, par, share=1., m=15, n=11, tt_=.15):
    a = np.linspace(0, 2 * np.pi, m); b_ = np.linspace(-np.pi / 2, np.pi / 2, n); d = np.stack([np.cos(b_)[:, None] * np.cos(a)[None], np.sin(b_)[:, None] * np.ones(m)[None], np.cos(b_)[:, None] * np.sin(a)[None]], 2); d[:, -1] = d[:, 0]
    P = V(*c) + d * V(*rad) * (1 + .55 * (noise3(d.reshape(-1, 3) * 1.0 + V(*c) * 7, 2.3, 2).reshape(n, m, 1) - .5)); P[:, -1] = P[:, 0]; k = m * n
    PIECES.append((*grid_(P), (bone, par, np.full(k, share)), np.full(k, tt_), np.clip(d.reshape(-1, 3)[:, 1], 0, 1)))
for k_, (C, out, side, r, share, S_) in enumerate(EDGE):   # billows: round heads of cloud swell out of the back of every swirl, and one closes its inner end
    n = len(C)
    for j_, t in enumerate(np.linspace(.12, .74, (8, 8, 6)[k_])):
        i = int(t * (n - 1)); rr = r[i] * R1.uniform(.62, .84); sd = (1 if j_ % 2 else -1) * R1.uniform(.25, .55)
        puff(C[i] + out[i] * r[i] * .72 + side * r[i] * sd, (rr, rr, rr), S_['bone'], S_['par'], float(share[i]), 13, 9, t)
    puff(C[-1], (r[-1] * 1.25,) * 3, S_['bone'], S_['par'], 1., 13, 9, .9)
for c, rad, b_, p_, w_ in (((.000, .775, -.085), (.190, .135, .170), 'orbA', 'chest', .35), ((.135, .715, -.190), (.130, .120, .150), 'orbA', 'spine', .25), ((-.140, .720, -.170), (.130, .125, .150), 'orbA', 'spine', .25),
                        ((.020, .665, -.340), (.170, .140, .160), 'orbB', 'hips', .30), ((.150, .545, -.375), (.105, .105, .140), 'orbB', 'hips', .10), ((-.150, .545, -.375), (.105, .105, .140), 'orbB', 'hips', .10),
                        ((.000, .540, -.500), (.150, .120, .135), 'orbC', 'hips', .30), ((.075, .930, -.165), (.110, .100, .120), 'orbA', 'chest', .9), ((-.085, .870, -.250), (.120, .110, .130), 'orbB', 'hips', .7)): puff(c, rad, b_, p_, w_)
# lightning: a few thin branching lines of lilac inside the cloud, each one stem with side arms
FL = []
for (C, out, side, r, share, S_), starts in zip(EDGE, ((14, 34), (18,), (24,))):
    for i0 in starts:
        for sg in (1,):
            p = C[i0] + side * sg * r[i0] * .86; path = [p]
            for i in range(1, 6): j = min(len(C) - 1, i0 + i * 4); path.append(C[j] + side * sg * r[j] * .86 + out[j] * r[j] * R1.uniform(-.45, .45))
            FL.append((np.array(path), .0031, side, S_['c'])); b0 = path[2]; j = min(len(C) - 1, i0 + 14); FL.append((np.array([b0, lerp(b0, C[j] + side * sg * r[j] * .86 - out[j] * r[j] * .5, .55) + out[i0] * R1.uniform(-.02, .02), C[j] + side * sg * r[j] * .86 - out[j] * r[j] * .7]), .0020, side, S_['c']))
def segd(A, P, w):   # nearness to a broken line
    o = np.zeros(len(A))
    for i in range(len(P) - 1):
        a, d = P[i], P[i + 1] - P[i]; t = np.clip((A - a) @ d / (d @ d), 0, 1); q = np.linalg.norm(A - a - t[:, None] * d, axis=1); k = w * (1 - .75 * (i + t) / (len(P) - 1)); o = np.maximum(o, smooth(k * 1.6, k * .5, q) + .28 * smooth(k * 9, k, q))
    return o
def cloud_part(bn, bi, one, S, Z=1024):
    cols = int(np.ceil(np.sqrt(len(PIECES)))); vv, nn, uv, ff, ww, at = [], [], [], [], [], []; o = 0
    for k, (v, n, f, (bone, par, sh), tt, ou) in enumerate(PIECES):
        m = 21 if k < len(SWIRL) else next(q for q in (15, 13) if len(v) == q * {15: 11, 13: 9}[q]); nr = len(v) // m; j, i = np.meshgrid(np.linspace(.02, .98, m), np.linspace(.02, .98, nr))
        uv.append(np.c_[(k % cols + j.ravel()) / cols, (k // cols + i.ravel()) / cols]); vv.append(v); nn.append(n); ff.append(f + o); o += len(v)
        ww.append(bodyw(v, bn, bi)); at.append(np.c_[v, n, tt, ou])
    vv, nn, uv, ff, ww, at = map(np.vstack, (vv, nn, uv, ff, ww, at))
    O, MK = kit.raster(uv, ff.astype(np.int64), at.astype(np.float32), Z); M = MK.astype(bool); q = O[M].astype(float); P, N, tt, ou = q[:, :3], q[:, 3:6], q[:, 6], q[:, 7]
    N = unit3(N); roll = noise3(P, 8., 4) - .5; fine = noise3(P, 30., 3) - .5; up_ = np.clip(.5 + .55 * N[:, 1] + .25 * N[:, 2] + roll * 1.3 + fine * .8, 0, 1)
    c = ramp(['#030208', '#090616', '#150e30', '#2c2058', '#54428a'], up_)
    lip = smooth(.55, 1.0, ou + roll * .7 + fine * .5) * smooth(.06, .30, tt)
    c = mix(c, hexc('#8a70cc'), lip * .70 * smooth(-.3, .5, N[:, 1] + roll))
    low = smooth(.66, .48, P[:, 1]); c = mix(c, hexc('#181332'), low)   # low on the body it is the colour of the fur
    bolt = np.zeros(len(P))
    for path, w_, side, cen in FL:
        flat = lambda X_: X_ - ((X_ - cen) @ side)[..., None] * side
        z = np.nonzero(np.abs((P - cen) @ side) < .24)[0]; bolt[z] = np.maximum(bolt[z], segd(flat(P[z]), flat(path), w_) * smooth(.25, .65, np.abs(N[z] @ side)))
    c = mix(c, hexc('#d9c6ff'), np.clip(bolt * 1.15, 0, 1)); em = hexc('#9a72ff') * np.clip(bolt, 0, 1.2)[:, None] * .9 + c * (.02 + .14 * lip)[:, None]
    def im(a_): z = np.zeros((Z, Z, 3)); z[M] = a_; return dk.img_(kit.bleed(z, MK))
    return dict(name='cloud', v=vv, n=nn, uv=uv, f=ff, w=ww, color=im(c), emit=im(em), rough=.98, double=True)
def veil_part(bn, bi, one, S):   # the thin soft edge: see-through only here, it writes no depth
    vv, nn, uv, ff, ww = [], [], [], [], []; o = 0
    for k, (C, out, side, r, share, S_) in enumerate(EDGE):
        n = len(C); t = np.linspace(0, 1, n); arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
        for dx in (-.35, .35):
            a = C + out * (r * .80)[:, None] + side * (r * dx)[:, None]; wd = (.055 + .75 * r) * smooth(0, .12, t) * smooth(1., .85, t); b_ = a + out * wd[:, None] - unit3(np.gradient(C, axis=0)) * (wd * .7)[:, None]
            v = np.stack([a, b_], 1).reshape(-1, 3); uv.append(np.stack([np.repeat(arc * 1.6, 2), np.tile((0., 1.), n)], 1)); vv.append(v); nn.append(np.repeat(np.tile(side, (n, 1)), 2, 0))
            f = np.array([z for i in range(n - 1) for p in [2 * i] for z in ([p, p + 2, p + 1], [p + 1, p + 2, p + 3])]); ff.append(f + o); o += len(v)
            ww.append(bodyw(v, bn, bi))
    Z = 512; y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); N3 = lambda a, b_: noise3(np.stack([a, b_, 0 * a], -1).reshape(-1, 3), 1., 3).reshape(Z, Z) - .5
    u = np.vstack(uv); umax = u[:, 0].max(); u[:, 0] /= umax; q = N3(x * umax * 9, y * 2.5); al = np.clip((1 - y) ** 1.1 * (.85 + q * 2.6), 0, 1) * .85; c = mix(np.broadcast_to(hexc('#2b2056'), (Z, Z, 3)).copy(), hexc('#8a74d8'), smooth(.1, .8, y + q))
    return dict(name='veilrim', v=np.vstack(vv), n=np.vstack(nn), uv=u, f=np.vstack(ff), w=np.vstack(ww), color=dk.rgba_(c, al), emit=dk.img_(c * .18), rough=1., double=True, blend=True)
def sign_part(bn, bi, one, S):   # a signpost board he has bitten off: one pointed end, one end with the marks of his teeth, no letters
    na, nb = 36, 9; L_, Hh = .205, .075; bb = np.linspace(-1, 1, nb)
    bite = lambda b0, r, d: d * np.sqrt(np.maximum(0, 1 - ((bb - b0) / r) ** 2))
    left = -L_ + bite(.45, .55, .080) + bite(-.45, .50, .055) + .012 * (np.arange(nb) % 2); right = L_ - .072 * np.abs(bb)
    a = left[None] + (right - left)[None] * np.linspace(0, 1, na)[:, None]; b_ = np.tile(bb * Hh, (na, 1)); b_[:, -1] -= .030 * np.sqrt(np.maximum(0, 1 - ((a[:, -1] + .02) / .045) ** 2))
    ex = unit(V(.62, .42, -.66)); ez = unit(V(.72, .02, .70) - ex * (V(.72, .02, .70) @ ex)); ey = np.cross(ez, ex); ey = ey * np.sign(ey[1]); O_ = V(.300, .985, -.080)
    vv, nn, uv, ff = [], [], [], []; o = 0
    def add(P, uvw, out):
        nonlocal o; n_, m_ = P.shape[:2]; f = np.array([t for i in range(n_ - 1) for j in range(m_ - 1) for p in [i * m_ + j] for t in ([p, p + 1, p + m_], [p + 1, p + m_ + 1, p + m_])]); v = P.reshape(-1, 3); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0)
        if g @ out < 0: f = f[:, ::-1]
        vv.append(v); nn.append(np.tile(unit(out), (len(v), 1))); uv.append(uvw.reshape(-1, 2)); ff.append(f + o); o += len(v)
    pt = lambda a_, b2, d: O_ + ex * a_[..., None] + ey * b2[..., None] + ez * d
    U_ = np.stack([(a + L_) / (2 * L_), b_ / (2 * Hh) + .5], 2)
    for sd in (1, -1): add(pt(a, b_, sd * .016), U_ * V(1, .8), ez * sd)
    for i, j, out in (((slice(None)), 0, -ey), ((slice(None)), -1, ey), (0, slice(None), -ex), (-1, slice(None), ex)):
        ar, br = a[i, j], b_[i, j]; P = np.stack([pt(ar, br, .016), pt(ar, br, -.016)], 0); add(P, np.stack([np.tile(np.linspace(0, 1, len(ar)), (2, 1)), np.tile(np.array([[.9], [.96]]), (1, len(ar)))], 2), out)
    Z = 512; y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); ns = noise3(np.stack([x * 4, y * 30, 0 * x], -1).reshape(-1, 3), 1., 3).reshape(Z, Z) - .5
    c = ramp(['#3a251c', '#6b4a34', '#96714c'], np.clip(.55 + ns * 1.6 + .2 * np.sin(y * 90 + ns * 9), 0, 1).ravel()).reshape(Z, Z, 3); c = mix(c, hexc('#c39a68'), smooth(.86, .90, y)); c = c * (1 - .45 * smooth(.035, .0, np.abs(y - .06)) - .45 * smooth(.035, .0, np.abs(y - .74)))[..., None]
    w = one(o, 'orbB'); return dict(name='sign', v=np.vstack(vv), n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(ff), w=w, color=dk.img_(c * .72), emit=dk.img_(c * .04), rough=.95, double=True)
LEAVES = []   # (middle, long axis, normal, size, colour, bone)
def on_swirl(k, t, lift, sd):
    C, out, side, r, share, S_ = EDGE[k]; i = int(t * (len(C) - 1)); return C[i] + out[i] * r[i] * lift + side * r[i] * sd, out[i], side, S_['bone']
for k, t, lift, sd in ((0, .24, 1.45, .8), (0, .40, 1.85, -.5), (0, .52, 1.6, 1.0), (0, .70, 2.0, .8), (0, .90, 3.2, .3), (0, .33, .2, 1.05), (1, .30, 1.8, .9), (1, .55, 1.7, -.7), (1, .78, 2.6, .8), (2, .45, 1.9, .9), (2, .75, 2.4, -.5), (2, .28, 1.3, 1.1)):
    p, o_, sd_, b_ = on_swirl(k, t, lift, sd); LEAVES.append((p, unit(np.cross(o_, sd_) + R1.normal(size=3) * .7), unit(sd_ + R1.normal(size=3) * .5), R1.uniform(.048, .066), int(R1.integers(4)), b_))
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
for k, t, lift, sd, d in ((0, .30, 1.1, .9, (.5, .6, -.6)), (0, .62, 1.0, -.8, (-.3, .8, .5)), (1, .62, 1.2, .9, (.4, .5, -.8)), (2, .55, 1.2, .8, (.3, .7, -.7))):
    p, o_, sd_, b_ = on_swirl(k, t, lift, sd); d = unit(V(*d)); e_ = p + d * .14; m_ = p + d * .075 + o_ * .018
    K.hard2([p - d * .05, p + d * .02, m_, e_], [.011, .010, .007, .0022], 'twig', b_, False, n=10, seg=6)
    for q_, dd in ((m_, unit(d + o_ * 1.4)), (lerp(p, m_, .5), unit(d + sd_ * 1.2))): K.hard2([q_, q_ + dd * .035, q_ + dd * .062 + V(0, .012, 0)], [.0055, .004, .0014], 'twig', b_, False, n=8, seg=5)
# thin wisps torn off the backs of the waves: the only part of the cloud that trembles, on the loose bones
for (C, out, side, r, share, S_), ts in zip(EDGE, ((.36, .50, .63), (.40, .60), (.45, .66))):
    for t in ts:
        i = int(t * (len(C) - 1)); T = unit(C[i + 3] - C[i - 3]); a = C[i] + out[i] * r[i] * 1.25 + side * r[i] * R1.uniform(-.4, .4); l = R1.uniform(.14, .24)
        S3 = line([a - out[i] * r[i] * .4, a + (out[i] * .25 - T * .45) * l, a + (out[i] * .35 - T * 1.0) * l, a + (out[i] * .28 - T * 1.45) * l + V(0, .03, 0)], 9)
        lay_(S3, np.tile(side, (9, 1)), .018 * J(.3), S_['bone'], WSP, ([0, .2, .45, .7, 1], [.25, 1., .55, .7, .03]), 2)
# the last bristles of the shoulders grow long and lead up into the cloud: fur, then strands, then storm
for k in range(70):
    t = R1.uniform(0, 1); x = R1.uniform(-.21, .21); o = V(x, 1.3, lerp(.16, -.46, t)); ys = np.linspace(1.3, .2, 440); P_ = np.c_[np.full(440, x), ys, np.full(440, o[2])]; i = int(np.argmax(field_(K.base, P_) < 0))
    if not i: continue
    p = P_[i]; n = forge_.grads(A0, p[None])[0]; l = R1.uniform(.14, .27); C_, out, side, r, share, S_ = EDGE[0 if t < .55 else 1]; tgt = C_[int(R1.integers(4, 22))] + V(x * .5, 0, 0); d = unit(tgt - p)
    stroke([p - n * .012, p + unit(d * .5 + n * .6 + V(0, 0, -.5)) * l * .4, p + unit(d + n * .2 + V(0, 0, -.3)) * l * .75, p + unit(d + V(0, .35, -.5)) * l], .011 * J(.3), n, 'chest' if p[2] > -.12 else 'spine' if p[2] > -.28 else 'hips', False, prof=([0, .2, .5, 1], [.7, 1., .7, .03]), cross=0., kind=k % 4, m=10, nc=2)
    HR.extend(ST[-1:]); del ST[-1:]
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
PARTS = [cloud_part, sign_part, leaf_part, veil_part]
extras(PARTS if os.environ.get('GREY') else PARTS + [board(strokes(lst=CREST, edge=.18, root=.6, deep='#100c20', main='#231e3b', rim='#584b9c', hot='#8175c4', glow=.05, dry=.8, name='crest', strong=1., seed=12.)), strokes(lst=WSP, thread=True, main='#231d3e', rim='#40367c', hot='#8175c4', glow=.12, fade=.10, name='wisps', strong=.92, seed=5.), strokes(lst=STV, thread=True, main='#0b0a18', rim='#221b50', hot='#4a3ca0', glow=.08, fade=.45, name='air', strong=.55, seed=7.), strokes(lst=STB, thread=True, main='#0d0b1c', rim='#2a2258', hot='#6355b0', glow=.12, fade=.35, name='storm', strong=.88, seed=2.),
        solid(strokes(lst=HA, edge=.18, root=.7, deep='#100c20', main='#1f1a34', rim='#453c80', hot='#7468b0', glow=.03, dry=.80, name='fur', strong=1., seed=9.)), solid(strokes(lst=HR, edge=.38, root=.7, deep='#100c20', main='#2b2549', rim='#7565c8', hot='#b3a6f2', glow=.10, dry=.62, name='furrim', strong=1., seed=12.)), solid(strokes(lst=HC_, edge=.05, root=0., deep='#8f86bc', main='#e4e0fa', rim='#f6f4ff', hot='#ffffff', glow=.22, dry=.9, name='moonfur', strong=1., seed=31.)), solid(strokes(lst=HE, edge=.30, root=.4, deep='#120d22', main='#2a2350', rim='#6a58c8', hot='#a394ee', glow=.05, dry=.70, name='earfur', strong=1., seed=3.)), solid(strokes(lst=HD, edge=.05, root=0., deep='#1d1932', main='#28223f', rim='#332c50', hot='#3e365c', glow=.0, dry=.95, name='facefur', strong=1., seed=21.)), solid(strokes(lst=HX, edge=.05, root=0., deep='#322a4b', main='#3e3559', rim='#4a4066', hot='#544a70', glow=.0, dry=.95, name='midfur', strong=1., seed=22.)), solid(strokes(lst=HM, edge=.05, root=0., deep='#443b62', main='#554a74', rim='#62577f', hot='#6d6289', glow=.0, dry=.95, name='palefur', strong=1., seed=23.))])
from wonder import wonder
wonder(K, trace='shadow', heart=tuple(C0), pulse=1.0, power='chest', reach=.35)
def greyed(path):   # first step of a design round: plain clay, only the shapes speak
    d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'].startswith('eye') or m['name'] == 'mouth': continue
        g = .20 if m['name'] == 'cloud' else .42 if m['name'] == 'skin' else .30
        for k in ('normalTexture', 'emissiveTexture', 'occlusionTexture', 'emissiveFactor', 'extensions'): m.pop(k, None)
        m['pbrMetallicRoughness'] = dict(baseColorFactor=[g, g, g, 1], metallicFactor=0, roughnessFactor=.9)
        if m['name'] == 'veilrim': m['pbrMetallicRoughness']['baseColorFactor'] = [g, g, g, 0]; m['alphaMode'] = 'BLEND'
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
import struct, json
if __name__ == '__main__':
    K.save(res=.0060, tris=23000); import json; p_ = sys.argv[1] + '.json'; J_ = json.load(open(p_)); J_['whole'] = ['storm']; J_['lid'] = '#262040'; json.dump(J_, open(p_, 'w'))
    if os.environ.get('GREY'): greyed(sys.argv[1])
