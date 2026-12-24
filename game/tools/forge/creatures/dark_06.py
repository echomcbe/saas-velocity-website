"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.  ONE STORM: the whole coat is one turning arm of a galaxy; it starts at the white crescent, which stays still.
ONE IDEA: a whole, heavy, low animal, nearly half of it head and shoulders, planted on four short legs, with a grin that is crooked on purpose. The storm comes later and only AROUND him.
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
e('head', (.118, .128, .135), (.080, .050, .085), .08)   # the soft bone over the eye runs into the forehead
c('jaw', (0, -.175, .020), (0, -.160, .265), .118, .080, .07); c('jaw', (.140, -.135, .010), (.070, -.158, .220), .085, .058, .06); e('jaw', (0, -.182, .300), (.066, .042, .046), .035)
my_ = lambda z: -.122 + .046 * smooth(.30, .17, z)   # the line of the mouth
for z0_, z1_, r_ in ((.330, .46, .168), (.270, .330, .150)): b.slab('jaw', h(0, my_(z0_), z0_), h(0, my_(z1_), z1_), r_ * H, r_ * H, unit(V(0, z1_ - z0_, -(my_(z1_) - my_(z0_)))), .034, .006 * H, op=-1)
e('head', (.068, -.066, .292), (.080, .070, .098), .030); e('head', (0, .012, .372), (.046, .034, .034), .022)   # whisker pads, bridge of the nose
K.freeze(); LK = unit(V(.69, .10, .72)); q_ = h(.050, .070, .110); t_ = np.linspace(0, .4, 400); AT = tuple((q_ + LK * t_[np.argmax(field_(K.base, q_ + LK * t_[:, None]) > 0)] - K.hc) / H); print('eye at', AT)
_g = np.array([(-1.04, .02), (-.70, .50), (-.10, .74), (.52, .64), (.90, .14), (.68, -.46), (.06, -.72), (-.62, -.50)])
_c = catmull(np.c_[np.vstack([_g[-3:], _g, _g[:3]]), np.zeros(14)], 14 * 12 - 11)[:, :2]; EYES['guest'] = [tuple(q) for q in _c[36:36 + 96:4]]   # one round line without corners
ball_socket(K, AT, tuple(LK), .036, -10, ahead=.40)
from eyes import alive
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k):
    q, g = _ep0(x, y, shape, **{**k, 'spark': 0., 'edge': .10}); q, g = alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.45, fibre=1.2, edge=.10, glint=1., calm=.0); q = np.array(q)
    s2 = smooth(1.3, .5, np.hypot((x - .26) / .15, (y + .27) / .085)) * .38; inn = poly(x.ravel(), y.ravel(), np.array(shape, float)).reshape(x.shape); wet = smooth(.055, .02, np.abs(inn + .125)) * smooth(-.22, -.42, y) * smooth(.80, .25, np.abs(x)) * .24
    for a_, c_ in ((s2, V(.62, .60, .95)), (wet, V(.80, .78, .95))): q[..., :3] = q[..., :3] * (1 - a_[..., None]) + c_ * a_[..., None]; g = g * (1 - a_[..., None]) + c_ * .25 * a_[..., None]
    return q, g
hero.eye_paint = eye_paint
K.look('guest', at=AT, look=tuple(LK), size=.036, top='#1c1238', low='#5038a8', tilt=-10, lid=.0085, slit=.64, tall=.64, iris=(.0, .0, .90), glow=.22, white='#120d1e', lash='#0a0812', pupil='#040308')
LIPS = []
for x_, r_ in ((.128, .026),): u_ = unit(V(x_, 0, .19)); q_ = K.hit(h(0, my_(.33) + .026, .20), u_, .4)[0]; LIPS.append(q_); b.ell('jaw', V(q_[0], K.hc[1] + (my_(.33) - .040) * H, q_[2]) - u_ * .058 * H, V(.050, .026, r_) * H, .045 * H)   # the lower lip swells in front of the roots of the teeth
b.cut('head', h(.021, .010, .404), V(.011, .009, .016) * H, .006 * H, rot(0, 30, -20))
e('head', (.184, .158, -.082), (.046, .048, .034), .045)   # thick root of the ear
K.my = lambda P: K.hc[1] + H * my_((P[:, 2] - K.hc[2]) / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .56, .15), V(0, .60, .30), HC], 60); BL = catmull([V(0, .58, .24), V(0, .50, .10), V(0, .44, -.16), V(0, .39, -.42), V(0, .39, -.52)], 80); K.nline, K.bline = NL, BL
# ============================================================ teeth, claws, ears
K.pal('tooth', ['#7a6f88', '#ddd5da', '#fbf6ee'], rough=.30); K.pal('claw', ['#241d38', '#8f86b8', '#f1edff'], glow=.06, rough=.30); K.pal('earin', ['#12060c', '#4c0c16', '#8a151b', '#7a1219'], rim='#1e0a16', rimw=.20, glow=.16, rough=.9); K.pal('ember', ['#ff5a24', '#ffb060', '#ff5a24'], glow=1., rough=.8); K.pal('earout', ['#15112a', '#241d44'], rough=.9); K.pal('white', ['#8a80c0', '#d9d4f2', '#f2f0ff'], glow=.05, rough=.5)
def fang(x, L_, r, out=.012, lean=0.):   # grows in the lower jaw behind the lip, comes out of the line of the mouth and lies over the upper lip. x: place along the lip, its sign = side; L_: how far it shows
    sd = np.sign(x); u = unit(V(x, 0, .19)); at = lambda y: K.hit(h(0, my_(.33) + y, .20), u, .4)[0]; hi, top = at(.026), at(max(.034, L_ * .9)); dn = unit(V(*u)); Y = lambda y: K.hc[1] + (my_(.33) + y) * H; S_ = V(sd * lean, 0, 0) * H
    B_ = lambda p, k, y: V((p + dn * k * H)[0], Y(y), (p + dn * k * H)[2]) + S_ * max(y, 0)
    K.hard2([B_(hi, -.060, -.040), B_(hi, -.034, -.014), B_(hi, out * .3, L_ * .26), B_(lerp(hi, top, .6), out, L_ * .64), B_(top, out * .6, L_)], [r * .9 * H, r * H, r * .92 * H, r * .54 * H, .0014], 'tooth', 'jaw', False, n=28, seg=16)
fang(.130, .098, .0165, out=.010, lean=.22); fang(.078, .036, .0074, out=.004); fang(.188, .042, .0082, out=.004)
K.pal('tongue', ['#5a1626', '#9c3246', '#b8485a', '#a83c4e'], rough=.30)
K.hard2([h(0, -.112, .075), h(0, -.120, .150), h(0, -.128, .230), h(0, -.134, .290), h(0, -.136, .322)], [.050 * H, .066 * H, .068 * H, .054 * H, .012 * H], 'tongue', 'jaw', False, flat=.26, up=(0, 1, 0), n=22, seg=18)
for bn, p, d, s in TOE: K.hard2([p - d * .014, p + d * .014 * s + V(0, .003, 0), p + d * .042 * s + V(0, -.002, 0), p + d * .064 * s + V(0, -.012, 0)], [.0130 * s, .0135 * s, .0085 * s, .0010], 'claw', bn, n=12, seg=10)
EB, ET = (.172, .160, -.048), (.252, .296, -.085)
EC, EW, EF, ES = dish(EB, ET, .082, (.42, .05, 1.), cup=.36, m=40, n=25, prof=([0, .15, .4, .68, .88, 1], [.80, .95, 1., .90, .62, .0]))
(v_, f_, uv_), i8, bone_, _ = K.parts.pop(); K.parts.append(((v_, f_, uv_), i8, bone_, False))
ax_ = unit(h(*ET) - h(*EB)); fc_ = unit(V(.42, .05, 1.) - ax_ * (V(.42, .05, 1.) @ ax_)); sx_ = np.cross(ax_, fc_); sx_ = sx_ * np.sign(sx_[0]); u_ = (v_ - h(*EB)) / H; X2, Y2 = u_ @ sx_, u_ @ ax_   # the torn ear: one clean old notch, the edge drawn in towards the middle
ny_, nr_ = .100, .046; k_ = np.clip(1 - np.abs(Y2 - ny_) / nr_, 0, 1); k_ = .5 - .5 * np.cos(np.pi * k_); EYL = (EC - h(*EB)) @ ax_ / H; lim = np.interp(Y2, EYL, EW / H) * 1.02 * (1 - .72 * k_); X3 = np.where(k_ > 0, np.minimum(X2, lim), X2); w_ = (v_ + sx_ * ((X3 - X2) * H)[:, None]) * V(-1, 1, 1); K.parts.append(((w_, f_[:, ::-1], uv_), i8, bone_, False))
# ============================================================ paint; scars and the notch of the nose are sunk in
SCAR = [((-.052, .262), (.022, .330)), ((-.012, .222), (.050, .270))]
def groove(q):
    o = np.full(len(q), 9.)
    for (x0, z0), (x1, z1) in SCAR: a_, d_ = V(x0, z0), V(x1 - x0, z1 - z0); g = q[:, [0, 2]] - a_; t = np.clip(g @ d_ / (d_ @ d_), 0, 1); r = np.linalg.norm(g - t[:, None] * d_ + (np.sin(t * np.pi) * .005)[:, None] * V(1, -1), axis=1) / (.0016 + .0044 * np.sin(np.pi * np.clip(t, .02, .98)) ** .7); o = np.minimum(o, r)
    return np.where(q[:, 1] > -.01, o, 9.)
ns_ = lambda q: np.linalg.norm((q - V(0, .006, .392)) / V(.044, .034, .034), axis=1)
nose = lambda A, N, q, P: (smooth(1.12, .96, ns_(q)), '#1a1424', 0.)
scar = lambda A, N, q, P: (smooth(1.3, .5, groove(q)) * .85, '#7a5a86', .04)
scarl = lambda A, N, q, P: (smooth(2.6, 1.6, groove(q)) * .45, '#4a4076', 0.)
slit = lambda A, N, q, P: (smooth(.014, .004, np.abs(q[:, 1] - my_(q[:, 2]))) * smooth(.165, .195, q[:, 2]) * (ns_(q) > 1.2), '#0b0510', 0.)
CR = catmull([V(-.232, .500, 0), V(-.178, .392, 0), V(-.068, .322, 0), V(.068, .322, 0), V(.178, .392, 0), V(.232, .500, 0)], 41)   # the crescent on the breast, a young moon lying on its back
CP = np.array([K.hit(V(x, y, .10), V(x * .8, -.10, 1), .5)[0] for x, y, _ in CR]); CT = cKDTree(CP); CWD = lambda j: .062 * np.sin(np.pi * (j + 1) / 42) ** .6; moonw = lambda P: (lambda d, j: d - CWD(j))(*CT.query(P))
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
crescent = lambda A, N, q, P: (smooth(.008, -.010, moonw(P)) * (P[:, 2] > .15), '#ebe6fb', .30)
lipe = lambda A, N, q, P: (smooth(.034, .016, np.abs(q[:, 1] - my_(q[:, 2]) - .010)) * smooth(.195, .260, q[:, 2]) * .60, '#7d6f9e', .0)   # a paler lip, so that the grin can be read in the dark
K.coat('#1f1b34', '#1e1a32', '#352e50', 'fur', .018, .5, tone=.40, bellyw=.35, nose=None, mouthc='#2a0f1c', rough=.86, flow=comb, marks=[rimv, throat, muz, chk, brow, paw, crescent, lipe, slit, nose, scarl, scar])
_sk = K._skin
def skin_(P, N): c_, hm, ro, em = _sk(P, N); q = K.hp(P); o = smooth(1.12, .96, ns_(q)); hm = hm * (1 - .75 * smooth(.012, -.006, moonw(P)) * (P[:, 2] > .15)); hm = hm * (1 - o) * (1 - smooth(2.2, 1.2, groove(q))) - .004 * smooth(1.5, .2, groove(q)) - .005 * o * smooth(.0055, .001, np.abs(q[:, 0])) * (q[:, 1] < .012); return c_, hm, lerp(ro, .22, o), em
K._skin = skin_
# the crooked grin: after painting, one corner of the mouth is drawn up and the lip swells over the fang. Works on every part, so nothing comes apart
def grin(v):
    u = (v - K.hc) / H; g = lambda c0, r: np.exp(-(((u - V(*c0)) / V(*r)) ** 2).sum(1)); a = g((.150, -.082, .205), (.075, .050, .080)); f = g((.112, -.095, .330), (.055, .040, .050)); l = g((-.150, -.085, .200), (.075, .050, .080))
    return v + H * (V(.014, .050, -.014) * a[:, None] + V(.012, .012, .010) * f[:, None] + V(0, -.010, 0) * l[:, None])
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
    for q in body: q['v'] = grin(np.asarray(q['v'], float)).astype(np.float32)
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
body = np.nonzero(HZ < -.10)[0]; i1 = spread(body, np.full(len(P), .034)); L1 = np.array([.062 * J(.35) for _ in i1]) * lerp(.65, 1., smooth(.18, .40, P[i1, 1])); C, NN = combed(i1, L1, 5, .010 + .10 * L1); o0, o1 = owner(C[:, 0]), owner(C[:, -1])
under_ = smooth(.0, -.6, up_[i1])
for k in range(len(i1)):
    if moonw(C[k]).min() < .006: continue
    lay_(C[k], NN[k], .0135 * J(.2), [o0[k], o1[k]] if o0[k] != o1[k] else o0[k], HD if R0.random() < under_[k] else HA, PL, 2)
# 2. the arms of the storm: long, very uneven spikes, 1 to 5
i2 = spread(np.nonzero(trunk & (up_ > -.50) & (P[:, 1] > .34) & (P[:, 2] > -.72))[0], .021 + .024 * (1 - ARM)); i2 = i2[R0.random(len(i2)) < .30 + .70 * ARM[i2]]; g = R0.random(len(i2)); L2 = (.070 + .070 * g + .235 * g ** 2.6 * (.45 + .55 * hump[i2]) + .07 * ARM[i2]) * lerp(.55, 1., smooth(-.72, -.45, P[i2, 2])); L2 = L2 * lerp(.6, 1., smooth(.0, .10, MD[i2]))
C, NN = combed(i2, L2, 9, L2 * (.12 + .22 * hump[i2]), 1.8, .10 * 1); o0, o1, o2 = owner(C[:, 0]), owner(C[:, 4]), owner(C[:, -1]); n2 = 0
for k in range(len(i2)):
    if moonw(C[k]).min() < .012 or C[k][:, 1].min() < .20: continue
    lay_(C[k], NN[k], (.0110 + .042 * L2[k]) * J(.15), o0[k] if o0[k] == o1[k] == o2[k] else [o0[k], o1[k], o2[k]], HR if ARM[i2[k]] > .35 else HA, PL, 3); n2 += 1
    if L2[k] > .17 and hump[i2[k]] > .35 and up_[i2[k]] > .15 and C[k, -1, 1] > .45 and P[i2[k], 2] > -.34:   # the outer tips let go: loose streaks of shadow lift off the hump
        a, d = C[k, -3], unit(C[k, -1] - C[k, -3]); l = L2[k] * U(.7, 1.3); f = flow(C[k, -1:], NN[k, -1:])[0]; S3 = line([a, a + d * l * .35, a + d * l * .70 + (f * .10 + V(0, .10, 0)) * l, a + d * l * 1.0 + (f * .28 + V(0, .14, -.10)) * l], 9)
        lay_(S3, np.tile(NN[k, -1], (9, 1)), (.008 + .040 * l) * J(.3), 'chest' if P[i2[k], 2] > -.05 else 'spine', WSP, ([0, .2, .45, .7, 1], [.25, 1., .55, .75, .03]), 2)
CREST = []; rk = np.argsort(-L2 * (.4 + hump[i2])); took = []
for k in rk:
    if len(took) >= 46: break
    if moonw(C[k]).min() < .03 or C[k][:, 1].min() < .30 or (took and np.min(np.linalg.norm(C[took, 0] - C[k, 0], axis=1)) < .072): continue
    took.append(k); n0 = len(ST); Q_ = C[k][[0, 2, 4, 6, 8]] - NN[k][[0, 2, 4, 6, 8]] * .004; Q_[-1] = lerp(Q_[-2], Q_[-1], .8); stroke(Q_, .012 + .075 * L2[k], lambda t: NN[k][min(8, int(round(t * 8)))], [o0[k], o1[k], o2[k]] if len({o0[k], o1[k], o2[k]}) > 1 else o0[k], False, prof=([0, .25, .5, .75, 1], [.6, 1., .8, .45, .02]), cross=0., kind=k % 4, along=True, cup=.12, nc=2); CREST.extend(ST[n0:]); del ST[n0:]
# 3. real short fur on the head, from the nose back
face = np.nonzero(HZ > -.18)[0]; g3 = lerp(.0098, .0165, smooth(.20, -.12, HZ)); i3 = spread(face, g3); L3 = lerp(.024, .066, smooth(.26, -.16, HZ[i3])) * np.array([J(.25) for _ in i3]); near_ = np.clip((np.linalg.norm(np.c_[np.abs(P[i3, 0]), P[i3, 1:]] - K.dec[0]['o'], axis=1) / H - .05) / .05, .35, 1); L3 = L3 * near_; C, NN = combed(i3, L3, 4, .0012 + .035 * L3, 1.2)
tone = np.maximum(muz(None, None, q[i3], None)[0], brow(None, None, q[i3], None)[0] * 1.3); lipk = lipe(None, None, q[i3], None)[0]; sc = groove(q[i3])
for k in range(len(i3)):
    e_ = np.linalg.norm(np.c_[np.abs(C[k][:, 0]), C[k][:, 1:]] - K.dec[0]['o'], axis=1).min() / H; cq = (C[k] - HC) / H
    if e_ < .052 or groove(cq).min() < 1.3 or (np.abs(cq[:, 1] - my_(cq[:, 2]))[cq[:, 2] > .15] < .014).any(): continue
    lay_(C[k], NN[k], lerp(.0044, .0088, smooth(.26, -.16, HZ[i3[k]])) * J(.2), 'jaw' if q[i3[k], 1] < my_(HZ[i3[k]]) - .01 and HZ[i3[k]] > .16 else 'head', (lambda t: HD if t < .28 else HX if t < .60 else HM)(tone[k] + U(-.10, .10)), PS, 2)
print('coat', len(i1), 'arms', n2, 'streaks', len(WSP), 'head', len(i3))
for k in range(300):   # the white crescent: smooth and shining, a short fringe only at its edge. Not a hair of it moves
    s_ = .06 + .88 * (k + .5) / 300; j = int(s_ * 40); x, y, _ = CR[j]; T = unit(CR[min(40, j + 1)] - CR[max(0, j - 1)]); N2 = V(-T[1], T[0], 0); o = (1 if k % 2 else -1) * U(.70, .92); q_, n = K.hit(V(x, y, .10) + N2 * CWD(j) * o, V(x * .8, -.10, 1), .5)
    hair(q_, n, T + N2 * np.sign(o) * .45, .030 * J(.2) * (.4 + .6 * np.sin(np.pi * s_)), .0058, 'chest', to=HC_, sink=.002, lift=.001, m=4, prof=([0, .2, .5, 1], [.7, 1., .7, .05]))
for sg in (1, -1):   # a thin edge of fur on the ears, a tuft at their root
    M_ = V(sg, 1, 1); so_ = np.sign(ES[0])
    for j in range(1, 40):
        for sd in (1, -1):
            yy = (EC[j] - h(*EB)) @ ax_ / H; out_ = sd * so_ > 0
            if sg < 0 and out_ and abs(yy - ny_) < nr_ * .95: continue
            o = EC[j] + ES * sd * EW[j] * .97 + EF * .17 * EW[j]; hair(o * M_, EF * M_, (ES * sd * (.9 - .7 * j / 40) + ax_ * (.35 + (j / 40) ** 2) - EF * .15) * M_, .024 * J(.35), .0060, 'head', to=HE, sink=.0, lift=.001, m=4)
    for e_ in range(7):   # a few embers still glow deep in the ear
        j = int(R0.integers(8, 27)); x = U(-.55, .55); c_ = EC[j] + ES * EW[j] * x + EF * EW[j] * (.20 - .36 * (1 - x * x)) + EF * .0012; l = U(.003, .008); dd = unit(ax_ + ES * U(-.6, .6)); K.hard2([(c_ - dd * l) * M_, c_ * M_, (c_ + dd * l) * M_], [.0004, U(.0012, .0024), .0004], 'ember', 'head', False, n=6, seg=6)
    for x in np.linspace(-.8, .8, 7): hair((EC[2] + ES * EW[2] * x - EF * EW[2] * (.16 - .36 * x * x)) * M_, EF * M_, (ax_ - ES * x * .35 + EF * .25) * M_, .040 * J(.35), .0085, 'head', to=HE, lift=.002)
    for i, (y, z) in enumerate(((-.045, .335), (-.062, .310), (-.050, .285), (-.078, .345))):   # whiskers
        q_, n = K.hit(h(.02 * sg, y, z), V(sg, 0, .2), .3); l = (.13, .17, .19, .12)[i]; u1 = (.10, -.06, .16, -.16)[i]; K.hard2([q_ - n * .004, q_ + V(.5 * sg, u1 * .5, .10) * l, q_ + V(.95 * sg, u1 - .04, -.10) * l, q_ + V(1.25 * sg, u1 * 1.2 - .14, -.40) * l], [.0013, .0011, .0007, .0002], 'white', 'head', False, n=12, seg=6)
# ============================================================ the shadow turns slowly round his feet: torn curls, never a closed circle, a few climb the legs
FT = [V(.290, 0, .255), V(-.290, 0, .220), V(.225, 0, -.250), V(-.225, 0, -.330)]; STB, STV, THR = [], [], []
for i, f in enumerate(FT + [V(0, 0, -.02)]): B(f'ring{i}', 'root', f + V(0, .03, 0))
def ink(C, w, bone, to, cc, nc=4):   # lies almost flat, thick and thin in turn
    n0 = len(ST); m = len(C); a1, a2 = U(.35, .60), U(.6, 1.); stroke(C, w, lambda t: unit(unit((C[int(t * (m - 1))] - cc) * V(1, 0, 1)) * .55 + V(0, 1, 0)), bone, prof=([0, .16, .34, .52, .72, 1], [.04, .80, a1, 1., a2 * .5, .03]), cross=0., kind=int(R0.integers(4)), along=True, cup=.30, nc=nc); to += ST[n0:]; del ST[n0:]
def curl(f, r, th, ln, y0, rise, flare, n=22): t = np.linspace(0, 1, n); e_ = np.where(f @ f > .01, 1., 1.25); a = th + ln * t; k = r * (1 + flare * t ** 2); return np.c_[f[0] + np.cos(a) * k, y0 + rise * t ** 2 + .006 * np.sin(a * 3), f[2] - np.sin(a) * k * e_]
for i, f in enumerate(FT):
    for k in range(7): ink(curl(f, U(.115, .175), k * .898 + U(-.35, .35), U(1.5, 2.6), U(.016, .040), U(.0, .055), U(.10, .55)), U(.034, .060), f'ring{i}', STB if k % 5 != 2 else STV, f)
for k in range(8): f = V(0, 0, -.02); ink(curl(f, U(.35, .48), k * .785 + U(-.35, .35), U(.6, 1.2), U(.016, .040), U(.0, .07), U(.0, .25), 24), U(.036, .070), 'ring4', STB if k % 2 else STV, f)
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
extras([board(strokes(lst=CREST, edge=.18, root=.6, deep='#100c20', main='#231e3b', rim='#584b9c', hot='#8175c4', glow=.05, dry=.8, name='crest', strong=1., seed=12.)), strokes(lst=WSP, thread=True, main='#231d3e', rim='#40367c', hot='#8175c4', glow=.12, fade=.10, name='wisps', strong=.92, seed=5.), strokes(lst=STV, thread=True, main='#0b0a18', rim='#221b50', hot='#4a3ca0', glow=.08, fade=.45, name='air', strong=.55, seed=7.), strokes(lst=STB, thread=True, main='#0d0b1c', rim='#2a2258', hot='#6355b0', glow=.12, fade=.35, name='storm', strong=.88, seed=2.),
        solid(strokes(lst=HA, edge=.18, root=.7, deep='#100c20', main='#1f1a34', rim='#453c80', hot='#7468b0', glow=.03, dry=.80, name='fur', strong=1., seed=9.)), solid(strokes(lst=HR, edge=.38, root=.7, deep='#100c20', main='#2b2549', rim='#7565c8', hot='#b3a6f2', glow=.10, dry=.62, name='furrim', strong=1., seed=12.)), solid(strokes(lst=HE, edge=.30, root=.4, deep='#120d22', main='#2a2350', rim='#6a58c8', hot='#a394ee', glow=.05, dry=.70, name='earfur', strong=1., seed=3.)), solid(strokes(lst=HD, edge=.05, root=0., deep='#1d1932', main='#28223f', rim='#332c50', hot='#3e365c', glow=.0, dry=.95, name='facefur', strong=1., seed=21.)), solid(strokes(lst=HX, edge=.05, root=0., deep='#322a4b', main='#3e3559', rim='#4a4066', hot='#544a70', glow=.0, dry=.95, name='midfur', strong=1., seed=22.)), solid(strokes(lst=HM, edge=.05, root=0., deep='#443b62', main='#554a74', rim='#62577f', hot='#6d6289', glow=.0, dry=.95, name='palefur', strong=1., seed=23.))])
from wonder import wonder
wonder(K, trace='shadow', heart=tuple(C0), pulse=1.0, power='chest', reach=.35)
if __name__ == '__main__':
    K.save(res=.0060, tris=38000); import json; p_ = sys.argv[1] + '.json'; J_ = json.load(open(p_)); J_['whole'] = ['storm']; J_['lid'] = '#262040'; json.dump(J_, open(p_, 'w'))
