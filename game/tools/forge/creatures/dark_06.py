"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.  STATE: new direction, first colour preview.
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
K.look('guest', at=AT, look=tuple(LK), size=.036, top='#1c1238', low='#5038a8', tilt=-10, lid=.0085, slit=.68, tall=.68, iris=(.0, .0, .90), glow=.30, white='#120d1e', lash='#0a0812', pupil='#040308')
b.cut('head', h(.021, .010, .404), V(.011, .009, .016) * H, .006 * H, rot(0, 30, -20))
e('head', (.184, .158, -.082), (.046, .048, .034), .045)   # thick root of the ear
K.my = lambda P: K.hc[1] + H * my_((P[:, 2] - K.hc[2]) / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .56, .15), V(0, .60, .30), HC], 60); BL = catmull([V(0, .58, .24), V(0, .50, .10), V(0, .44, -.16), V(0, .39, -.42), V(0, .39, -.52)], 80); K.nline, K.bline = NL, BL
# ============================================================ teeth, claws, ears
K.pal('tooth', ['#7a6f88', '#ddd5da', '#fbf6ee'], rough=.30); K.pal('claw', ['#241d38', '#8f86b8', '#f1edff'], glow=.06, rough=.30); K.pal('earin', ['#4a0f1c', '#d8352a', '#ff7a3c'], rim='#3a1428', rimw=.12, glow=.42, rough=.85); K.pal('earout', ['#15112a', '#241d44'], rough=.9); K.pal('white', ['#8a80c0', '#d9d4f2', '#f2f0ff'], glow=.05, rough=.5)
def fang(x, L_, r, out=.012, lean=0.):   # grows in the lower jaw behind the lip, comes out of the line of the mouth and lies over the upper lip. x: place along the lip, its sign = side; L_: how far it shows
    sd = np.sign(x); u = unit(V(x, 0, .19)); at = lambda y: K.hit(h(0, my_(.33) + y, .20), u, .4)[0]; lo, hi, top = at(-.034), at(.030), at(max(.034, L_ * .9)); dn = unit(V(*u)); Y = lambda y: K.hc[1] + (my_(.33) + y) * H; S_ = V(sd * lean, 0, 0) * H
    B_ = lambda p, k, y: V((p + dn * k * H)[0], Y(y), (p + dn * k * H)[2]) + S_ * max(y, 0)
    K.hard2([B_(lo, -.045, -.050), B_(lerp(lo, hi, .35), -.022, -.012), B_(hi, out * .5, L_ * .28), B_(lerp(hi, top, .6), out, L_ * .64), B_(top, out * .6, L_)], [r * .9 * H, r * H, r * .92 * H, r * .56 * H, .0018], 'tooth', 'jaw', False, n=26, seg=16)
fang(.130, .094, .0205, out=.010, lean=.22); fang(.074, .036, .0100, out=.004); fang(.196, .040, .0110, out=.004); fang(-.135, .036, .0105, out=.004)
for bn, p, d, s in TOE: K.hard2([p - d * .014, p + d * .014 * s + V(0, .003, 0), p + d * .042 * s + V(0, -.002, 0), p + d * .064 * s + V(0, -.012, 0)], [.0130 * s, .0135 * s, .0085 * s, .0010], 'claw', bn, n=12, seg=10)
EB, ET = (.172, .160, -.048), (.252, .296, -.085)
EC, EW, EF, ES = dish(EB, ET, .082, (.42, .05, 1.), cup=.36, m=40, n=25, prof=([0, .15, .4, .68, .88, 1], [.80, .95, 1., .90, .62, .0]))
(v_, f_, uv_), i8, bone_, _ = K.parts.pop(); K.parts.append(((v_, f_, uv_), i8, bone_, False))
ax_ = unit(h(*ET) - h(*EB)); fc_ = unit(V(.42, .05, 1.) - ax_ * (V(.42, .05, 1.) @ ax_)); sx_ = np.cross(ax_, fc_); sx_ = sx_ * np.sign(sx_[0]); u_ = (v_ - h(*EB)) / H; X2, Y2 = u_ @ sx_, u_ @ ax_   # the torn ear: one clean old notch, the edge drawn in towards the middle
ny_, nr_, nd_ = .100, .034, .050; k_ = np.clip(1 - np.abs(Y2 - ny_) / nr_, 0, 1); lim = .082 - nd_ * smooth(0, .75, k_); X3 = np.where(k_ > 0, np.minimum(X2, lim), X2); w_ = (v_ + sx_ * ((X3 - X2) * H)[:, None]) * V(-1, 1, 1); K.parts.append(((w_, f_[:, ::-1], uv_), i8, bone_, False))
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
CR = catmull([V(-.185, .455, 0), V(-.135, .372, 0), V(-.050, .325, 0), V(.050, .325, 0), V(.135, .372, 0), V(.185, .455, 0)], 41)   # the crescent on the breast, a young moon lying on its back
CP = np.array([K.hit(V(x, y, .10), V(x * .8, -.10, 1), .5)[0] for x, y, _ in CR]); CT = cKDTree(CP); CWD = lambda j: .046 * np.sin(np.pi * (j + 1) / 42) ** .6; moonw = lambda P: (lambda d, j: d - CWD(j))(*CT.query(P))
AXL = np.vstack([BL[::-1], NL[30:], HC + V(0, 0, .3)]); AXT = cKDTree(AXL); AXD = unit3(np.gradient(np.vstack([catmull([V(*q) for q in TAIL[::-1]], 40), AXL]), axis=0)); AXL = np.vstack([catmull([V(*q) for q in TAIL[::-1]], 40), AXL]); AXT = cKDTree(AXL)
def whirl(P, N):   # one turn for the whole coat: round the body and back, always the same way round
    j = AXT.query(P)[1]; r = P - AXL[j]; T = AXD[j]; o = np.cross(T, r); o /= np.linalg.norm(o, axis=1, keepdims=True) + 1e-6; return o, T
def comb(P, N): o, T = whirl(P, N); w = (smooth(.30, .10, (P[:, 2] - HC[2]) / H) * smooth(.16, .30, P[:, 1]))[:, None]; f = o * .75 * w - T * .8 + V(0, -.9, .2) * (1 - smooth(.16, .30, P[:, 1]))[:, None]; f = f - N * (f * N).sum(1, keepdims=True); return f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-6)
muz = lambda A, N, q, P: (smooth(.16, .36, q[:, 2] - .3 * np.maximum(0, q[:, 1] - .10)) * .80, '#5b5080', .0)
chk = lambda A, N, q, P: (smooth(1.1, .5, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.20, -.06, .10)) / V(.12, .12, .14), axis=1)) * .45, '#443a68', .0)
brow = lambda A, N, q, P: (smooth(1.1, .4, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.095, .165, .17)) / V(.050, .032, .06), axis=1)) * .45, '#6e62a0', .02)   # a pale spot over the inner corner of the eye: warmth
VW = unit(V(.50, .15, .85)); rimv = lambda A, N, q, P: (np.clip(smooth(.55, .08, np.abs(N @ VW)) * .40, 0, 1) * (q[:, 2] < .10), '#4f4596', .02)
paw = lambda A, N, q, P: (smooth(.20, .06, P[:, 1]) * .65, '#3a3264', .0)
crescent = lambda A, N, q, P: (smooth(.008, -.010, moonw(P)) * (P[:, 2] > .15), '#f1edff', .30)
lipe = lambda A, N, q, P: (smooth(.040, .018, np.abs(q[:, 1] - my_(q[:, 2]) + .004)) * smooth(.150, .200, q[:, 2]) * .60, '#7d6f9e', .0)   # a paler lip, so that the grin can be read in the dark
K.coat('#1f1b34', '#1a162c', '#141022', 'fur', .018, .5, tone=.40, bellyw=.35, nose=None, mouthc='#2a0f1c', rough=.86, flow=comb, marks=[rimv, muz, chk, brow, paw, crescent, lipe, slit, nose, scarl, scar])
_sk = K._skin
def skin_(P, N): c_, hm, ro, em = _sk(P, N); q = K.hp(P); o = smooth(1.12, .96, ns_(q)); hm = hm * (1 - o) * (1 - smooth(2.2, 1.2, groove(q))) - .004 * smooth(1.5, .2, groove(q)) - .005 * o * smooth(.0055, .001, np.abs(q[:, 0])) * (q[:, 1] < .012); return c_, hm, lerp(ro, .22, o), em
K._skin = skin_
# the crooked grin: after painting, one corner of the mouth is drawn up and the lip swells over the fang. Works on every part, so nothing comes apart
def grin(v):
    u = (v - K.hc) / H; g = lambda c0, r: np.exp(-(((u - V(*c0)) / V(*r)) ** 2).sum(1)); a = g((.150, -.082, .205), (.075, .050, .080)); f = g((.112, -.095, .330), (.055, .040, .050)); l = g((-.150, -.085, .200), (.075, .050, .080))
    return v + H * (V(.014, .050, -.014) * a[:, None] + V(.012, .012, .010) * f[:, None] + V(0, -.010, 0) * l[:, None])
_wg0 = kit.write_glb
def write_grin(path, bones, body, quality=90):
    for q in body: q['v'] = grin(np.asarray(q['v'], float)).astype(np.float32)
    _wg0(path, bones, body, quality)
kit.write_glb = write_grin
# ============================================================ the coat: spikes that all rise in one turning direction
import forge as forge_
R0 = np.random.default_rng(6); J = lambda k=.15: 1 + R0.uniform(-k, k); U = R0.uniform; HA, HR, HC_, HE = [], [], [], []
def hair(q, n, d, L_, w, bone, d2=None, to=None, sink=.008, m=5, prof=([0, .15, .45, .8, 1], [.70, 1., .92, .50, .06]), lift=.010, nc=2):
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * lift * .6, q + lerp(d, d2, .6) * L_ * .68 + n * lift, q + lerp(d, d2, .9) * L_], w, n, bone, False, prof=prof, cross=0., kind=int(R0.integers(4)), m=m, cup=.12, nc=nc); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
A0 = K.base; pos_ = np.nonzero(A0[:, 21] > 0)[0]; P = R0.uniform((-.48, .10, -1.0), (.48, 1.0, .85), (60000, 3)); f0 = field_(A0, P); P = P[np.abs(f0) < .06]
for _ in range(5): P = P - forge_.grads(A0, P) * field_(A0, P)[:, None] * .9
P = P[np.abs(field_(A0, P)) < .003]; N = forge_.grads(A0, P); q = (P - HC) / H; hd = q[:, 2] > -.10
ok = (P[:, 1] > .17) & (q[:, 2] < .23 - .06 * smooth(.02, .16, q[:, 1])) & (moonw(P) > .012); EY = np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - K.dec[0]['o'], axis=1); ok &= (EY > .085 * H) & (np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.15, -.09, .22)) / V(.10, .075, .09), axis=1) > 1) & (groove(q) > 5); P, N, q = P[ok], N[ok], q[ok]
OWN = pos_[np.argmin(np.stack([field_(A0[i:i + 1], P) for i in pos_], 1), 1)]; bnm = [t[0] for t in b.bones]; F_, T_ = whirl(P, N); up_ = N[:, 1]
HF_ = lerp(1., .16, smooth(-.20, .16, q[:, 2]) ** .8); S_n = lambda y: smooth(-.25, .55, y); LEN = lerp(.055, .150, S_n(up_)) * HF_ * lerp(1., .62, smooth(-.55, -.95, P[:, 2])) * lerp(.55, 1., smooth(.18, .40, P[:, 1])); GAP = (.027 + .008 * S_n(up_)) * lerp(.62, 1., np.clip(HF_ * 1.6, 0, 1))
KP = []; G_ = {}; hd_ = HF_ < .97
for i in range(len(P)):   # places that keep their distance
    c0 = tuple((P[i] / .045).astype(int)); near = [j for a in (-1, 0, 1) for b_ in (-1, 0, 1) for c_ in (-1, 0, 1) for j in G_.get((c0[0] + a, c0[1] + b_, c0[2] + c_), ())]
    if near and np.min(np.linalg.norm(P[near] - P[i], axis=1)) < GAP[i]: continue
    G_.setdefault(c0, []).append(i); KP.append(i)
for i in KP:
    bn = bnm[int(A0[OWN[i], 1])]; bn = 'head' if bn == 'jaw' else bn; bn = bn[:-1] + ('R' if P[i, 0] > 0 else 'L') if bn[0] in 'fb' and len(bn) == 3 else bn; leg = smooth(.40, .24, P[i, 1]); s_ = S_n(up_[i]); d = F_[i] * .90 * HF_[i] - T_[i] * .60 + V(0, -1., 0) * leg + N[i] * .10; d2 = F_[i] * 1.15 - T_[i] * .22 + V(0, -.7, 0) * leg + N[i] * (.15 + .75 * s_) * (1 - leg)
    hair(P[i], N[i], d, LEN[i] * J(.25), (.0145 + .0085 * s_) * lerp(.42, 1., np.clip(HF_[i] * 1.5, 0, 1)) * J(.15), bn, d2 * HF_[i] + d * (1 - HF_[i]) if hd_[i] else d2, to=HR if s_ > .45 and HF_[i] > .5 and R0.random() < .70 else HA, lift=(.008 + .010 * s_) * HF_[i])
print('spikes', len(KP), 'light', len(HR))
for k in range(420):   # the white crescent: short clean fur, combed along the moon. It does not turn
    s_ = (k + .5) / 420; j = int(s_ * 40); x, y, _ = CR[j]; T = unit(CR[min(40, j + 1)] - CR[max(0, j - 1)]); N2 = V(-T[1], T[0], 0); o = (k * .618) % 1 * 2 - 1; q_, n = K.hit(V(x, y, .10) + N2 * CWD(j) * o * .9, V(x * .8, -.10, 1), .5)
    hair(q_, n, T + N2 * o * .16, .046 * J(.2) * (.45 + .55 * np.sin(np.pi * s_)), .0075, 'chest', to=HC_, sink=.002, lift=.004, m=4, prof=([0, .2, .5, 1], [.7, 1., .8, .2]))
for sg in (1, -1):   # a thin edge of fur on the ears, a tuft at their root
    M_ = V(sg, 1, 1); so_ = np.sign(ES[0])
    for j in range(1, 40):
        for sd in (1, -1):
            yy = (EC[j] - h(*EB)) @ ax_ / H; out_ = sd * so_ > 0
            if sg < 0 and out_ and abs(yy - ny_) < nr_ * 1.05: continue
            o = EC[j] + ES * sd * EW[j] * .97 + EF * .17 * EW[j]; hair(o * M_, EF * M_, (ES * sd * (.9 - .7 * j / 40) + ax_ * (.35 + (j / 40) ** 2) - EF * .15) * M_, .024 * J(.35), .0060, 'head', to=HE, sink=.0, lift=.001, m=4)
    for x in np.linspace(-.8, .8, 7): hair((EC[2] + ES * EW[2] * x - EF * EW[2] * (.16 - .36 * x * x)) * M_, EF * M_, (ax_ - ES * x * .35 + EF * .25) * M_, .040 * J(.35), .0085, 'head', to=HE, lift=.002)
    for i, (y, z) in enumerate(((-.045, .335), (-.062, .310), (-.050, .285), (-.078, .345))):   # whiskers
        q_, n = K.hit(h(.02 * sg, y, z), V(sg, 0, .2), .3); l = (.13, .17, .19, .12)[i]; u1 = (.10, -.06, .16, -.16)[i]; K.hard2([q_ - n * .004, q_ + V(.5 * sg, u1 * .5, .10) * l, q_ + V(.95 * sg, u1 - .04, -.10) * l, q_ + V(1.25 * sg, u1 * 1.2 - .14, -.40) * l], [.0013, .0011, .0007, .0002], 'white', 'head', False, n=12, seg=6)
# ============================================================ the shadow turns slowly round his feet: torn curls, never a closed circle, a few climb the legs
FT = [V(.290, 0, .255), V(-.290, 0, .220), V(.225, 0, -.250), V(-.225, 0, -.330)]; STB, STV, THR = [], [], []
for i, f in enumerate(FT + [V(0, 0, -.02)]): B(f'ring{i}', 'root', f + V(0, .03, 0))
def ink(C, w, bone, to, cc, nc=3): n0 = len(ST); m = len(C); stroke(C, w, lambda t: unit((C[int(t * (m - 1))] - cc) * V(1, 0, 1) + V(0, .06, 0)), bone, prof=([0, .16, .45, .75, 1], [.08, .70, 1., .60, .05]), cross=0., kind=int(R0.integers(4)), along=True, cup=.25, nc=nc); to += ST[n0:]; del ST[n0:]
def curl(f, r, th, ln, y0, rise, flare, n=20): t = np.linspace(0, 1, n); e_ = np.where(f @ f > .01, 1., 1.25); a = th + ln * t; k = r * (1 + flare * t ** 2); return np.c_[f[0] + np.cos(a) * k, y0 + rise * t ** 1.6 + .008 * np.sin(a * 3), f[2] - np.sin(a) * k * e_]
for i, f in enumerate(FT):
    for k in range(6): ink(curl(f, U(.105, .165), k * 1.047 + U(-.3, .3), U(1.3, 2.4), U(.020, .050), U(.02, .12), U(.05, .45)), U(.016, .034), f'ring{i}', STB if k % 3 else STV, f)
    for k in range(9): ink(curl(f, U(.10, .21), U(0, 6.28), U(1.2, 2.8), U(.012, .10), U(.0, .16), U(-.1, .4)), U(.0025, .0065), f'ring{i}', THR, f, 2)
for k in range(9): f = V(0, 0, -.02); ink(curl(f, U(.36, .50), k * .698 + U(-.3, .3), U(.7, 1.3), U(.02, .05), U(.02, .16), U(.0, .22), 24), U(.018, .040), 'ring4', STB if k % 2 else STV, f)
for k in range(14): f = V(0, 0, -.02); ink(curl(f, U(.32, .56), U(0, 6.28), U(.5, 1.5), U(.015, .14), U(-.01, .14), U(.0, .25), 20), U(.0025, .0065), 'ring4', THR, f, 2)
dk.ready()
# ============================================================ stance: four feet planted wide, front paws a little inwards, the head pushed forward and tilted
K.pose = dict(spine=[.02, .0, .0], chest=[.03, .0, .0], neck=[.02, .0, .0], head=[.0, .06, -.17], jaw=[.0, .0, .0], tail0=[.05, .10, 0], tail1=[-.10, .16, 0], tail2=[-.16, .20, 0], tail3=[-.2, .20, 0])
for n_, T_, p_, a_ in (('faR', (.290, .070, .235), (.9, .1, -.6), -.24), ('faL', (-.290, .070, .200), (-.9, .1, -.6), .24), ('baR', (.225, .070, -.270), (.5, 0, 1.), .10), ('baL', (-.225, .070, -.350), (-.5, 0, 1.), -.10)):
    t3 = [n_[0] + k + n_[2] for k in 'abc']; limb_to(tuple(t3), V(*T_), p_); K.pose[t3[2]] = dk.eul(rot(0, np.degrees(a_), 0) @ dk.world(t3[1])[0].T)
def solid(fn):   # fur is cut out, not see-through: it writes depth and stays dense in the running game
    def g(*a): o = fn(*a); o['blend'] = False; return o
    return g
extras([strokes(lst=THR, thread=True, main='#1a1638', rim='#5a48bc', hot='#b0a2f8', glow=.25, name='threads', seed=5., strong=.92), strokes(lst=STV, deep='#05050d', main='#100e26', rim='#2c2468', hot='#5a46c8', glow=.12, dry=.55, edge=.35, fade=.25, name='air', strong=.45, seed=7.), strokes(lst=STB, deep='#05050d', main='#110f2a', rim='#4a3cae', hot='#a596f6', glow=.20, dry=.30, edge=.55, fade=.20, name='storm', strong=.88, seed=2.),
        solid(strokes(lst=HC_, thread=True, main='#e6e0fa', rim='#f6f2ff', hot='#ffffff', glow=.25, fade=.35, name='crescent', strong=1.)), solid(strokes(lst=HA, edge=.18, root=.7, deep='#100c20', main='#1f1a34', rim='#453c80', hot='#7468b0', glow=.03, dry=.70, name='fur', strong=1., seed=9.)), solid(strokes(lst=HR, edge=.38, root=.7, deep='#100c20', main='#241f3c', rim='#6557b4', hot='#a89bea', glow=.07, dry=.70, name='furrim', strong=1., seed=12.)), solid(strokes(lst=HE, edge=.30, root=.4, deep='#120d22', main='#2a2350', rim='#6a58c8', hot='#a394ee', glow=.05, dry=.70, name='earfur', strong=1., seed=3.))])
from wonder import wonder
wonder(K, trace='shadow', heart=(0, .36, .32), pulse=1.0, power='chest', reach=.35)
if __name__ == '__main__':
    K.save(res=.0060, tris=60000); import json; p_ = sys.argv[1] + '.json'; J_ = json.load(open(p_)); J_['whole'] = ['storm']; json.dump(J_, open(p_, 'w'))
