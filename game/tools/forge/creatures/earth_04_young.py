"""The two young stages of STELLURROW (earth_04), made with its own tools. AGE=1: Stellit. AGE=2: Stellurk.
The mark that grows up: stars on a gold thread. One gem follows Stellit about like a balloon on a string; three hang crooked over Stellurk and knock together; nine make the constellation of the
grown one. With it grow the star on its face (a small pink flower, a star that is far too big and has already lost two points on a wall, a throat of ruby) and the window into the sky below the
ground (none, a tear in the velvet, the whole flank)."""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'earth_04.py')).read(); _cut = lambda a, z: exec(compile(_s[_s.index(a):_s.index(z, _s.index(a))], 'earth_04.py', 'exec'), globals())
_cut('import sys, os', "K = Mole('earth_04')")      # eye, velvet, sky, stone painter
AGE = int(os.environ.get('AGE', 1)); one = AGE == 1; by = lambda a, c: a if one else c
class Pup(Mole):
    def _skin(s, P, N):
        c, h, r, e = super()._skin(P, N); q = hq(P); A = abx(P); f = 1 - np.clip(BARE(A, q) + s.keep(q), 0, 1); up = np.clip(.5 + .5 * N[:, 1], 0, 1); return mix(c, c * V(1.16, 1.02, 1.14) + X(by('#5a2a4a', '#2a1024')) * (.30 + .35 * up)[:, None], f * (1 - WIN(A, q))), h * by(.7, 1.), r, e
K = Pup(f'earth_04_s{AGE}'); b = K.b; B = b.bone; K.shade = (.52, .38, .50); K.alive = .5
# ================================================================ body: a plum with hands / a mole in a coat that is too long
if one: H = K.H = .56; HC_ = V(0, .315, .150); N = [V(0, .300, .060), V(0, .305, .110)]; T = [V(0, .215, -.315), V(0, .235, -.395), V(0, .285, -.455), V(0, .350, -.480)]; F_ = [V(.190, .250, .100), V(.265, .175, .120), V(.300, .095, .185), V(.310, .062, .235)]; R_ = [V(.130, .160, -.160), V(.175, .110, -.120), V(.170, .062, -.165), V(.172, .032, -.130)]
else: H = K.H = .66; HC_ = V(0, .560, .420); N = [V(0, .500, .230), V(0, .530, .320)]; T = [V(0, .360, -.520), V(0, .330, -.660), V(0, .335, -.800), V(0, .385, -.930), V(0, .470, -1.030)]; F_ = [V(.200, .430, .180), V(.340, .330, .160), V(.425, .180, .280), V(.445, .105, .365)]; R_ = [V(.170, .330, -.340), V(.270, .240, -.240), V(.255, .100, -.360), V(.265, .045, -.310)]
NT = len(T) - 1; K.S, K.L, K.G, K.leg = by((.55, .4, .12, .22), (.65, .5, .2, .4)); K.nk = N; K.nb = N[0]; K.hc = HC_; h = K.h; hq = lambda P: (abx(P) - HC_) / H; K.tail = T; K.fr, K.bk = F_, R_
B('root', None, [0, 0, 0]); B('hips', 'root', by([0, .260, -.180], [0, .390, -.330])); B('spine', 'hips', by([0, .290, -.050], [0, .430, -.090])); B('chest', 'spine', by([0, .290, .040], [0, .450, .120])); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.04, -.12)); B('jaw', 'head', h(0, -.15, .02)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
c_, e_ = K._c, K._e
if one:
    b.ell('hips', [0, .262, -.165], [.232, .225, .200], .10); b.ell('spine', [0, .312, -.060], [.268, .270, .240], .11); b.ell('chest', [0, .285, .050], [.236, .225, .190], .10); b.chain([f'tail{i}' for i in range(NT)], T, [.036, .025, .021, .019], .04)
    e_('head', (0, .020, -.040), (.355, .330, .300), .08); e_('head', (.150, -.085, .110), (.180, .160, .180), .08); c_('head', (0, -.020, .16), (0, -.045, .350), .190, .125, .09); c_('head', (0, -.045, .33), (0, -.048, .420), .118, .105, .04); SZ = .455
else:
    b.ell('hips', [0, .395, -.310], [.236, .232, .245], .11); b.ell('spine', [0, .435, -.110], [.262, .262, .270], .12); b.ell('chest', [0, .440, .120], [.262, .262, .225], .11); b.slab('neck', V(0, .470, .180), h(0, .01, -.05), .222, .205, V(0, 1, 0), .98, .10); b.chain([f'tail{i}' for i in range(NT)], T, [.070, .054, .042, .033, .027], .05); b.cap('hips', V(0, .37, -.44), T[0], .11, .070, .07)
    e_('head', (0, .030, -.05), (.310, .270, .285), .08); e_('head', (.140, -.075, .090), (.135, .122, .160), .08); c_('head', (0, .000, .10), (0, -.030, .33), .200, .142, .10); c_('head', (0, -.030, .32), (0, -.032, .500), .134, .142, .05); SZ = .575
b.chain('jaw', [h(0, by(-.160, -.145), .02), h(0, by(-.160, -.165), by(.16, .20))], [by(.130, .120) * H, .078 * H], .06 * H); c_('jaw', (0, by(-.160, -.165), by(.16, .20)), (0, by(-.158, -.172), by(.300, .370)), .076, .046, .008); K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.0, .18, .30, .45], by([-.140, -.150, -.150, -.140], [-.110, -.128, -.150, -.156])); K.nz = by(.42, .52); K.freeze()
EZ = by(.108, .086); ED = unit(by(V(.66, .16, .73), V(.70, .20, .68))); p, n = K.hit(h(0, by(.075, .080), by(.140, .150)), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3)); b.cut('head', h(*(EO + ED * .012)), V(1.13, .29, 1.13) * EZ * H, .030 * H, align(ED)); b.ell('head', h(*(EO - ED * EZ * .62)), V(1.07, .64, 1.07) * EZ * H, .012 * H, align(ED)); K.freeze()
EYES['well'] = [(np.sin(t), np.cos(t) * (.97 if np.cos(t) < 0 else by(.90, .52))) for t in np.linspace(0, 6.283, 13)[:-1]]
K.look('well', at=tuple(EO - ED * .002), look=tuple(ED), size=EZ, tilt=by(0, 6), lid=.012, lash='#12040f'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#12040f', edge=.07)
# ================================================================ hands like paddles
fw = unit(V(.42, 0, .90)); sd = unit(np.cross(V(0, 1, 0), fw)); sd = sd if sd[0] > 0 else -sd; HR = np.stack([sd, np.cross(fw, sd), fw], 1); HC = F_[3]; HS = by(.62, .80); FG = []; a_, f_, w_ = by((.082, .074, .060), (.096, .080, .062))
b.ell('chest', F_[0] + V(-.01, .01, -.01), by([.100, .110, .110], [.120, .130, .135]), .07); b.cap('faR', F_[0], F_[1], a_, f_, .05); b.cap('fbR', F_[1], F_[2], f_, w_, .04); b.cap('fcR', F_[2], HC - fw * .02, w_, w_ * .92, .03); b.ell('fcR', HC + fw * .045 * HS / 1.42, V(.140, .046, .120) * HS, .03, HR)
for a, L_, r in ((-1.02, .062, .032), (-.52, .080, .038), (.02, .088, .044), (.56, .080, .038), (1.08, .062, .032)): d = fw * np.cos(a) + sd * np.sin(a); r *= HS; L_ *= HS; p0 = HC + fw * .025 + d * .080 * HS; p1 = p0 + d * L_ + V(0, .006, 0); b.cap('fcR', p0, p1, r * 1.12, r * 1.02, .014); FG.append((p1, d, r))
t_ = by((.070, .056, .042, .036), (.094, .070, .046, .042)); b.cap('baR', R_[0], R_[1], t_[0], t_[1], .05); b.cap('bbR', R_[1], R_[2], t_[1], t_[2], .035); b.cap('bcR', R_[2], R_[3], t_[2], t_[3], .025); fz = by(.62, .84); b.ell('bcR', R_[3] + V(.01, 0, .050 * fz), V(.076, .036, .105) * fz, .025, rot(0, 14)); FT = []
for a in (-.55, .05, .62): d = V(np.sin(a + .22), 0, np.cos(a + .22)); q = R_[3] + V(.01, -.008, .060) * fz + d * V(.058, 0, .080) * fz; b.cap('bcR', q, q + d * .038 * fz, .026 * fz, .021 * fz, .007); FT.append((q + d * .038 * fz, d))
K.freeze(); BX, BZ = by((.225, .06), (.315, .10))
BARE = lambda A, q: np.clip(smooth(.012, -.012, (A - F_[2]) @ unit(F_[1] - F_[2]) - by(.018, .026) + .02 * (noise3(A, 16., 2) - .5)) * (A[:, 0] > BX) * (A[:, 2] > BZ) + smooth(.010, -.010, (A - R_[2]) @ unit(R_[1] - R_[2]) - .012 + .012 * (noise3(A, 20., 2) - .5)) * (A[:, 0] > .10) * (A[:, 2] < -.06) * (A[:, 1] < by(.10, .16)), 0, 1)
# ---- the window: none yet / a tear in the velvet over the hip
def hem(A, q):
    if one: return np.full(len(A), -1.)
    u, v = (A[:, 2] + .16) * .93 + (A[:, 1] - .50) * .36, (A[:, 1] - .50) * .93 - (A[:, 2] + .16) * .36; return .105 * np.clip(1 - (u / .30) ** 2, -1, 1) - np.abs(v + .020 * np.sin(u * 21)) - .012 * np.sin(u * 47 + 1)
# ================================================================ the star
SC = h(0, by(-.048, -.032), SZ); AX = unit(V(0, by(.08, -.02), 1)); UP = unit(V(0, 1, 0) - AX * AX[1])
if one: b.cut('head', SC + AX * .004, V(.030, .018, .030) * H, .02 * H, align(AX))
else: b.cut('head', SC + AX * .02, V(.110, .110, .165) * H, .02 * H)
K.freeze(); FULL = K.base; _cut('def splinter(', 'for i in range(22):'); _cut('def hash3(', 'RUBY, AMB, PEA'); _cut('RUBY, AMB, PEA', "K.pal('gold'"); K.pal('gold', ['#c8842e', '#ffcf7a', '#c8842e'], glow=(.55, .55), rough=.35)
if one:      # a small flower of soft feelers, eleven of them, and it opens when it is glad
    K.pal('petal', ['#c23a62', '#ff7a90', '#ffa9a8', '#ffe0cf'], glow=(.05, .22), rough=.45); K.pal('nub', ['#ffcf9a', '#ff9a86', '#e8506e'], glow=(.75, .10), rough=.3)
    for i in range(11):
        a = np.radians(i * 360 / 11); rd = V(np.sin(a), 0, 0) + UP * np.cos(a); lg = i % 2 == 0; L_ = (.128 if lg else .098) * H * (1 + .10 * np.sin(i * 2.3)); q0 = .040 * H; K.hard2([SC + rd * q0 - AX * .006 * H, SC + rd * (q0 + L_ * .35) + AX * .024 * H, SC + rd * (q0 + L_ * .75) + AX * .050 * H, SC + rd * (q0 + L_) + AX * (.052 + .03 * (i % 3 == 0)) * H], [.017 * H, .030 * H, .031 * H, .011 * H], 'petal', 'head', mirror=False, flat=.62, n=12, seg=10, up=tuple(AX))
    K.ball(SC + AX * .010 * H, .040 * H, 'nub', 'head', mirror=False, sq=(1, 1, .62)); PW = SC + AX * .03
else:
    _cut("K.pal('lip', [", "# ================================================================ the stars: big gems")
    for i in range(22):      # too big: it has bumped into every wall down there, two points are broken off
        a = np.radians((i + .5) * 360 / 22); rd = V(np.sin(a), 0, 0) + UP * np.cos(a); lg = i % 2 == 0; ey_ = max(np.exp(-((np.degrees(a) - q) / 24) ** 2) for q in (50, 310)); br = i in (3, 13); L_ = (.385 + .055 * np.sin(i * 2.4) if lg else .250 + .045 * np.sin(i * 1.7)) * H * (1 - .45 * ey_) * (.42 if br else 1); q0 = .162 * H; z = .000 if lg else .034 * H; sw = smooth(.72, .97, abs(np.sin(a))) * (1 - ey_); dr = -.05 * H * np.sin(i * 1.3) * V(0, 1, 0)
        splinter([SC + rd * q0 + AX * z, SC + rd * (q0 + L_ * .33) + AX * (z + lerp(.030, -.012, sw) * H), SC + rd * (q0 + L_ * lerp(.68, .60, sw)) + AX * (z + lerp(.085, -.085, sw) * H) + dr * .4, SC + rd * (q0 + L_ * lerp(1., .84, sw)) + AX * (z + lerp(.165, -.215, sw) * H + .05 * H * ey_) + dr], (.0400 if lg else .0310) * H, 'head', lg)
    PW = SC + AX * .14
# ================================================================ the stars on their thread
_cut('def gem(', 'def hash3('); FULLB = K.base; SP = []; B('veil0', 'spine', by(V(.02, .62, -.12), V(0, .78, -.10)))
if one:      # one gem on a string, like a balloon
    p, n = K.hit(V(0, .30, -.10), V(.10, 1, -.15), .6); c = V(.115, .790, -.150); gem(c, unit(V(.35, .3, .9)), .064, AMB, 'veil0', mirror=False, seed=.3); GC = c; W_ = lambda t: lerp(p - n * .006, c - V(0, .036, 0), t) + V(.035 * np.sin(t * 5.2) * (1 - t), 0, .022 * np.sin(t * 7.) * (1 - t)); K.hard2([W_(t) for t in np.linspace(0, 1, 7)], [.0042, .0036, .0034, .0034, .0034, .0036, .0060], 'gold', 'veil0', mirror=False, n=22, seg=6); K.ball(c - V(0, .040, 0), .0105, 'gold', 'veil0', mirror=False)
else:
    for i, (x, y, z, r, cols) in enumerate(((-.09, .880, .060, .058, RUBY), (.13, .960, -.110, .080, AMB), (-.05, .830, -.300, .046, PEA))): p = V(x, y, z); SP.append((p, r)); gem(p, unit(V(.35 * (1 if i % 2 else -1), .5, .8)), r, cols, 'veil0', mirror=False, seed=i * .7)
    for a_, c_i in ((0, 1), (1, 2)): (p, r), (q, r2) = SP[a_], SP[c_i]; d = unit(q - p); K.hard2([p + d * r * .3, p + d * r * 1.05, (p + q) / 2 - V(0, .030, 0), q - d * r2 * 1.05, q - d * r2 * .3], [.0075, .0060, .0040, .0060, .0075], 'gold', 'veil0', mirror=False, n=9, seg=5)
    p, n = K.hit(V(0, .44, -.20), V(.10, 1, 0), .6); q, r2 = SP[1]; K.hard2([p - n * .01, lerp(p, q, .4) + V(.045, 0, .02), lerp(p, q, .75) + V(.02, 0, 0), q - V(0, r2 * .5, 0)], [.0050, .0042, .0042, .0060], 'gold', 'veil0', mirror=False, n=14, seg=5)      # and one thread still holds them to its back
# ---- the lamp at the end of the tail
tn = f'tail{NT - 1}'; td = unit(T[-1] - T[-2]); lr = by(.036, .066); LP = T[-1] + td * lr * .8; gem(LP, td, lr, AMB, tn, k=6, mirror=False, tall=1.0, up=(1, 0, 0)); gem(LP, -td, lr, AMB, tn, k=6, mirror=False, tall=.55, up=(1, 0, 0))
# ================================================================ claws
K.pal('claw', by(['#e8788a', '#ffb0a4', '#ffe6d4'], ['#6b1230', '#c8323e', '#ff8a4a', '#ffd590']), glow=(.02, .14), rough=.4); K.pal('drill', ['#7a1a30', '#d8442e', '#ffa03e', '#ffe9b0'], glow=(.05, .40), rough=.28); K.pals['drill']['drill'] = 1
for i, (p, d, r) in enumerate(FG): L_ = by((.030, .040, .044, .040, .030), (.060, .078, .086, .078, .060))[i]; K.hard2([p - d * r * .6, p + d * L_ * .3 + V(0, .006, 0), p + d * L_ * .7 + V(0, .003, 0), p + d * L_ - V(0, .008, 0)], [r * .80, r * .86, r * .58, r * .08], 'claw', 'fcR', flat=.62, n=10, seg=9, up=(0, 1, 0))
for q, d in FT: K.hard2([q - d * .008, q + d * .016 * fz + V(0, .003, 0), q + d * .046 * fz - V(0, .010, 0)], [.0170 * fz, .0165 * fz, .001], 'claw', 'bcR', n=7, seg=7)
if not one:      # one hand has turned into a drill overnight. The other has not
    _cut('def drill(', 'for i, (p, d, r) in enumerate(FG)'); drill(HC - fw * .060 + V(0, .012, 0), unit(fw + V(.06, .02, 0)), .420, .118, 'fcR', bend=(0, -.4, 0), turns=5.2); (g_, k_, bn_, _) = K.parts.pop(); K.parts.append((g_, k_, bn_, False))
    K.pal('cuff', ['#5c2a2c', '#96503a', '#cf8a5a', '#96503a'], rough=.9); K.ringof(HC - fw * .046 + V(0, .012, 0), .108, .024, 'cuff', 'fcR', axis=tuple(fw), n=26, wave=.05, waves=5)
# ================================================================ fur
from fairykit import pelt
for i, c_ in enumerate(by((['#43142f', '#7a2a50', '#a04066'], ['#5a1c3c', '#9a3a60', '#cc6480'], ['#6e2648', '#b85074', '#f08c98'], ['#8a3458', '#dc7488', '#ffc0b4']), (['#22091f', '#4c1633', '#742042'], ['#340f2a', '#741e40', '#a03050'], ['#48132f', '#962c4c', '#cc5464'], ['#5c1a36', '#ba4456', '#f29488']))): K.pal(f'v{i}', c_, glow=(.0, .10), rough=.95)
_far = lambda P: np.linalg.norm(abx(P) - SC, axis=1) / H; U3 = lambda v: v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9); eo = h(*EO); ZF = by(.075, .13); ZB = by(-.075, -.17)
_arm = lambda P: (np.abs(P[:, 0]) > by(.21, .30)) & (P[:, 2] > ZF); _leg = lambda P: (P[:, 1] < by(.13, .26)) & (P[:, 2] < ZB) & (np.abs(P[:, 0]) > .11)
def _coat(P, N):
    A, q = abx(P), hq(P); ok = (hem(A, q) < -.003) & (BARE(A, q) < .30) & (_far(P) > by(.095, .185)) & (P[:, 1] > .035) & (np.linalg.norm((A - eo) * V(1, 1.1, 1), axis=1) > EZ * 1.42 * H) & (np.linalg.norm(A - HC, axis=1) > by(.095, .135)); w_ = P[:, 2] < T[0][2] - .06
    for e in K.dec: dd = A - e['o']; ok &= ~((poly(dd @ e['u'] / e['z'], dd @ e['v'] / e['z'], e['shape']) < .10) & (np.abs(dd @ e['d']) < .09))
    return ok & ~w_
def _lie(P, N): A = abx(P); f = U3(A - SC); t = smooth(.25, .80, _far(P))[:, None]; d = f * (1 - t) + U3(np.c_[np.full(len(P), .12), -.55 * smooth(by(.42, .60), by(.22, .32), A[:, 1]), np.full(len(P), -1.)]) * t; d = np.where(_arm(P)[:, None], unit(F_[2] - F_[1]), d); return np.where(_leg(P)[:, None], unit(R_[2] - R_[1]) + V(0, -.2, 0), d)
def _len(P, N): cu = np.where(_arm(P), np.abs((abx(P) - F_[2]) @ unit(F_[1] - F_[2])), 9.); return lerp(by(.013, .014), by(.036, .042), smooth(by(.10, .18), .55, _far(P))) + by(0., .030) * smooth(-.045, -.008, hem(abx(P), hq(P))) + by(.010, .018) * smooth(.08, .02, cu)
def _gap(P, N): return lerp(by(.0066, .0074), by(.0118, .0148), smooth(.14, .60, _far(P)))
def _tone(P, N): v = by(.46, .40) + 1.4 * (noise3(P, 7., 3) - .5) + .9 * (noise3(P, 80., 1) - .5) + .34 * N[:, 1] + .22 * smooth(.50, .15, _far(P)); return np.array(['v0', 'v1', 'v2', 'v3'])[np.clip(np.searchsorted([.26, .56, .90], v), 0, 3)]
def _bone(P, N): z, q = P[:, 2], hq(P); ar = _arm(P); lo = (abx(P) - F_[1]) @ unit(F_[2] - F_[1]) > 0; return np.select([ar & lo, ar, _leg(P), q[:, 2] > -.12, q[:, 2] > -.26, z > by(.0, .02), z > by(-.12, -.22)], ['fbR', 'faR', 'baR', 'head', 'neck', 'chest', 'spine'], 'hips')
pelt(K, (0, .0, T[0][2] - .08), (by(.42, .60), by(.75, .95), SC[2] + .02), _coat, _lie, _len, _gap, _bone, _tone, lift=lambda P, N: by(.15, .07) + by(0., .20) * smooth(-.045, -.008, hem(abx(P), hq(P))), width=.14, sag=.04, m=3, sway=by(.20, .14), n0=200000)
rf = np.random.default_rng(6); ex = unit(np.cross(V(0, 1, 0), ED)); ey = np.cross(ED, ex)
if one:      # a cowlick that never lies down
    for i in range(17): a = i * 2.4; rr = .0055 * np.sqrt(i); p, n = K.hit(h(0, .05, -.02), V(np.sin(a) * rr * 8, 1, np.cos(a) * rr * 8 - .05), .6); l = rf.uniform(.055, .098) * (1 - .25 * rr / .023); d = unit(V(np.sin(a) * rr * 24, 1.25, np.cos(a) * rr * 18 - .30)); c = unit(V(d[0] * 2.2 + .15, .30, -.9)); K.hard2([p - n * .006, p + d * l * .45, p + d * l * .78 + c * l * .13, p + d * l * .92 + c * l * .42], [.0052, .0050, .0034, .0003], ('v1', 'v2', 'v3')[i % 3], 'head', mirror=False, n=8, seg=5, flat=.5)
else:
    for a in np.linspace(-1.05, 1.10, 9): o_ = eo + (ex * np.sin(a) + ey * np.cos(a)) * .100 * H; p, n = K.hit(h(0, .02, .02), o_ - h(0, .02, .02), .6); d = unit(unit(eo - o_) * .45 + ex * np.sin(a) * .9 + V(0, .10, -.35)); d = unit(d - n * np.dot(d, n)); l = .044 * rf.uniform(.8, 1.25); K.hard2([p - n * .004, p + d * l * .5 + n * .010, p + d * l + n * .006], [.0046, .0038, .0004], ('v1', 'v2', 'v3')[rf.integers(3)], 'head', n=6, seg=4, flat=.45, up=tuple(n))
# ================================================================ colour that is skin, pose
K.keep = lambda q: np.clip(smooth(1.05, .80, np.linalg.norm((q - V(*EO)) / (V(1.50, 1.38, 1.50) * EZ), axis=1)) * .95 + smooth(SZ - .125, SZ - .060, q[:, 2]) + smooth(1.2, .8, np.linalg.norm((q - V(0, -.17, by(.20, .24))) / V(.12, .06, by(.14, .20)), axis=1)) * .5, 0, 1)
K.coat('#8a2450', '#a03458', '#d2747a', 'plain', .040, 1., tone=.10, rough=.6, marks=[K.m_head('#4a1034', tuple(EO), tuple(V(1.55, 1.4, 1.55) * EZ), .95), K.m_head(by('#ff9aa0', '#e8566a'), (0, SC[1] * 0 - .03, SZ - .05), by((.13, .13, .12), (.20, .20, .17)), .9), K.m_head(by('#f07a90', '#c23a58'), (.10, .0, SZ - .18), (.13, .14, .13), .45), (lambda A, N, q, P: (BARE(A, q), by('#ff96a0', '#b8385a'), 0.)), (lambda A, N, q, P: (BARE(A, q) * smooth(-.03, .10, (A - F_[3]) @ fw) * (A[:, 0] > BX), by('#ffb4a8', '#ff7a66'), 0.))])
K.pose = by(dict(spine=[-.04, .03, 0], chest=[-.06, .04, 0], head=[-.06, .06, .10], tail0=[.10, .2, 0], faL=[-.55, -.10, -.30], fbL=[-.45, 0, 0], fcL=[.10, 0, 0], faR=[.05, .05, 0]), dict(spine=[-.03, .04, .02], chest=[-.10, .05, .02], neck=[.03, .02, 0], head=[.10, .02, -.12], tail0=[.10, .15, 0], tail1=[.05, .2, 0], tail2=[0, .2, 0], faL=[-.35, -.30, -.05], fbL=[-.35, 0, 0], fcL=[.45, 0, .1], faR=[.04, .06, 0]))
print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
if one: wonder(K, trace='stars', power=tuple(GC), reach=.12)
else: _cut('def velvet(', "wonder(K, sky='night'"); wonder(K, sky='night', window=[velvet], colors=['#2b0620', '#a5203f', '#ffb98a'], zoom=.7, trace='stars', power=tuple(PW), reach=.26)
