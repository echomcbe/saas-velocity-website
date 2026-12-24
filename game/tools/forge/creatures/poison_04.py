"""POISON 4. WHIFFRIOT, the One-Note Wonder. One idea: a skunk who plays his own tail. The plume is an organ of smoke, and the note that he plays on it is his stink.
Real life behind it: a skunk lifts its tail like a flag and stamps its front feet before it sprays; the white stripe is the warning that everybody can read. That is why it is poison.
The magic, in the body itself: ink violet fur lets go behind the ribs and becomes one great plume of smoke, and out of the plume grow slim pipes, row by row like in an organ, that open at the end like flowers
of the thorn apple: ink at the root, burning lime at the thin rim, dark in the mouth. The plume sweeps up in an open bow and curls in on itself at the end, like the scroll at the head of a harp.
Each stamp blows the pipes: waves of sound with a shimmer of poison run from the scroll to his ears, and green mist leaves the mouths.
Face: a wedge of short fur with a white blaze that shoots up into the hair, heavy violet stage lids at half mast, a cool side glance, lime eyes with ripples like a drum skin, three arcs of sound on each cheek, a broad pink nose with whiskers. He knows that he smells.
Ring: waves of sound that widen on their way. Motif: three lines and a ring. Colour 55 ink violet, 30 lime, 10 white, 5 hot pink.
Power: the pipes of the tail, each stamp blows them: rings of sound and thin rings of green fog run out, pink sparks jump out of the hair, The Second Song."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, struct, hero
X = hexc; rad = np.radians; PI = np.pi; TAU = 2 * PI; GLOW = '#5a8a3a'
class Skunk(Beast):
    def foot(s, bone, a, j, k, toes=5, front=True):
        """A sole on the ground: palm, short toes in a fan, long digging claws in front."""
        c = V(j[0], .040 * k, j[2]); s.b.cap(bone, a, c + V(0, .020, -.010) * k, .046 * k, .050 * k, .03); s.b.ell(bone, c, V(.058, .036, .066 if front else .085) * k, .025)
        for i in range(toes):
            u = (i - (toes - 1) / 2) / ((toes - 1) / 2); d = V(np.sin(u * .50), 0, np.cos(u * .50)); p = c + V(u * .046, -.010, (.058 if front else .078) - .014 * u * u) * k; q = p + d * .030 * k + V(0, -.004, 0) * k
            s.b.cap(bone, p - d * .020 * k, q, .0185 * k, .0175 * k, .006); s.claws.append((bone, q + V(0, .004, 0) * k, d, k * (1.45 if front else .95)))
K = Skunk('poison_04'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.60, .56, .84); SB = lambda *a: rot(*a)
# ============================================================ body: low, broad behind, high rump
K.S, K.L, K.H = .62, .46, .92; H = K.H; K.hc = V(0, .790, .790); K.nk = [V(0, .60, .44), V(0, .70, .62)]; K.nb = K.nk[0]; hc = K.hc
E1 = unit(V(-.51, 0, .86)); E2 = V(0, 1, 0); E3 = V(.86, 0, .51); CS = V(.155, 1.590, -.520); RS0 = .205  # the scroll: middle, plane of the bow, first radius
scroll = lambda a: CS + (E1 * np.sin(a)[..., None] + E2 * np.cos(a)[..., None]) * (RS0 * np.exp(-.176 * a))[..., None] + E3 * (.095 * smooth(3.0, 8., a))[..., None]
SP = [V(0, .690, -.470), V(.085, .730, -.760), V(.275, .890, -1.030), V(.450, 1.190, -1.170), V(.485, 1.510, -1.085), V(.385, 1.735, -.900), CS + E2 * RS0 - E1 * .10, CS + E2 * RS0]; SC = catmull(SP, 241); S_at = lambda t: SC[np.clip((np.asarray(t) * 240).round().astype(int), 0, 240)]; TKN = [0, .15, .31, .47, .63, .80, .97]
K.tail = [S_at(t) for t in TKN] + [CS]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .58, -.30]); B('spine', 'hips', [0, .60, -.02]); B('chest', 'spine', [0, .55, .26]); B('neck', 'chest', K.nk[0]); B('head', 'neck', hc + V(0, -.10, -.16) * H); B('jaw', 'head', hc + V(0, -.10, .02) * H); p_ = 'hips'
for i in range(7): p_ = B(f'tail{i}', p_, K.tail[i])
b.ell('chest', [0, .510, .27], [.195, .215, .235], .10, rot(-8)); b.ell('spine', [0, .545, -.01], [.205, .205, .28], .14); b.ell('hips', [0, .585, -.275], [.170, .180, .215], .12); b.ell('chest', [0, .44, .40], [.125, .135, .110], .08)
b.chain(['chest', 'neck', 'neck'], [V(0, .54, .30), V(0, .61, .46), V(0, .70, .62), hc + V(0, -.04, -.10) * H], (.185, .165, .150, .140), .10)
b.cap('tail0', [0, .685, -.46], [0, .712, -.60], .085, .060, .06); b.cap('hips', [0, .635, -.36], K.tail[0], .12, .085, .10)
K.fr = f_ = [V(.130, .47, .305), V(.196, .315, .215), V(.176, .130, .300), V(.180, .040, .335)]; K.bk = r_ = [V(.115, .50, -.245), V(.222, .320, -.125), V(.196, .115, -.340), V(.200, .040, -.270)]
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for n, J, par_ in (('f', f_, 'chest'), ('b', r_, 'hips')): B(n + 'a' + c, par_, J[0] * m); B(n + 'b' + c, n + 'a' + c, J[1] * m); B(n + 'c' + c, n + 'b' + c, J[2] * m)
E = lambda bn, c, r, k, R=None: b.ell(bn, c, list(r), k, R)
b.cap('faR', f_[0], f_[1], .088, .070, .06); E('faR', lerp(f_[0], f_[1], .45) + V(.016, 0, .012), (.074, .120, .098), .05, rot(-24)); b.cap('fbR', f_[1], f_[2], .066, .046, .04); E('fbR', lerp(f_[1], f_[2], .28) + V(.004, 0, -.006), (.066, .098, .074), .04, rot(20))
b.cap('baR', r_[0], r_[1], .110, .074, .06); E('baR', lerp(r_[0], r_[1], .42) + V(.014, .0, -.030), (.084, .150, .135), .05, rot(26)); b.cap('bbR', r_[1], r_[2], .070, .046, .04); E('bbR', lerp(r_[1], r_[2], .30) + V(.004, 0, -.010), (.056, .092, .070), .04, rot(-34)); E('bcR', r_[2] + V(0, -.012, -.008), (.036, .044, .040), .03)
K.foot('fcR', f_[2], f_[3], 1.05); K.foot('bcR', r_[2], r_[3], .95, front=False)
# ============================================================ head: a soft wedge with a round nose, two big round eyes, a jaw that likes to talk
Z = .425; K.nz = Z; c, e = K._c, K._e; h = K.h
e('head', (0, .045, -.045), (.205, .190, .220), .07); e('head', (0, .062, .110), (.125, .082, .150), .08); e('head', (.128, -.064, .030), (.092, .100, .125), .07)
b.slab('head', h(0, .006, .15), h(0, -.040, Z - .060), .088 * H, .040 * H, V(0, 1, .10), .92, .06 * H); e('head', (.029, -.064, Z - .072), (.037, .034, .066), .020); e('head', (.022, -.056, Z - .030), (.025, .027, .036), .014); e('head', (0, -.006, Z - .006), (.036, .021, .026), .008); e('head', (.021, -.013, Z - .012), (.021, .018, .025), .006); e('head', (0, -.034, Z + .002), (.015, .020, .015), .008)
e('jaw', (0, -.145, .12), (.092, .050, .140), .055); c('jaw', (0, -.145, .18), (0, -.120, Z - .105), .048, .034, .04)
EC, ER = V(.108, .034, .186), .092; e('head', tuple(EC), (ER, ER, ER), .028)
b.cut('head', h(.0165, -.012, Z + .018), V(.0072, .0062, .014) * H, .004 * H, rot(0, 26, 20)); b.cut('head', h(.0270, -.017, Z + .010), V(.0085, .0030, .012) * H, .003 * H, rot(0, 50, -24)); b.cut('head', h(0, -.066, Z + .006), V(.0030, .026, .020) * H, .005 * H)
K.mouth(-.108, .150, Z - .02, .0080, .125, 1., -.060); MY0 = K.my; K.my = lambda P: MY0(np.c_[np.clip(P[:, 0], -.125 * H, .125 * H), P[:, 1:]]) - 2.2 * np.maximum(np.abs(P[:, 0]) - .125 * H, 0)
EYES['ripple'] = [(-1.08, -.32), (-.80, -.03), (-.36, .15), (.14, .215), (.62, .19), (1.10, .04), (.98, -.26), (.66, -.56), (.12, -.70), (-.44, -.66), (-.86, -.52)]
K.look('ripple', at=(.150, .036, .266), look=(.46, .06, .88), size=.098, top='#4f9a06', low='#dcff52', tilt=6, slit=.5, tall=.5, iris=(-.06, -.10, .80), glow=.30, lid=0, lash='#071416', pupil='#06120e')
_d = K.dec[-1]; _D = b.arrays(); _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1; ECW, ERW = h(*EC), ER * H
def lidrow(pts, up, r, out, n=17, k=.010):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.45 + .55 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
    return q_
LID = np.vstack([lidrow(_S[:_i], .01, .0160, .004, k=.006), lidrow(_S[:_i] * V(1.0, 1.05), .20, .0120, -.006, k=.03)]); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.02, .0110, .0025, k=.026)
K.freeze()
for q in ('ink', 'edge', 'wht2', 'hair', 'earin', 'earout', 'claw', 'fang', 'tongue', 'pelt', 'peltl', 'whisk'): K.pal(q, ['#2a2634', '#4a445c'])
BLN = [V(0, .70, .62), V(0, .64, .46), V(0, .56, .26), V(0, .570, .02), V(0, .600, -.21), V(0, .645, -.39), V(0, .690, -.490)]; BL = catmull(BLN, 100)  # from the neck to the tail
def BA(P):  # position on the coat: z along the back, angle from the spine
    A = np.abs(P[:, 0]); y0 = np.interp(P[:, 2], [-.54, -.29, 0, .27, .45, .62, .80], [.64, .585, .545, .510, .60, .70, .76]); return P[:, 2], np.arctan2(A, P[:, 1] - y0)
def bone_at(z): return 'neck' if z > .44 else 'chest' if z > .14 else 'spine' if z > -.16 else 'hips'
# ============================================================ fur: every lock is a curved blade that follows the skin, then lets go (method from the wolf)
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); XF = np.array([-1, -.62, -.30, 0, .30, .62, 1.]); CF = np.array([0, .60, .54, 1., .54, .60, 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.012, thick=.42, mid=None, bare=False):
    p = np.asarray(p, float); mid = (abs(p[0]) < .004) if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid, bare))
def grow(m=8):
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy()
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** 1.15 + .004)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; c_ = np.array([gaussian_filter(np.r_[2 * c_[0, a] - c_[2:0:-1, a], c_[:, a], 2 * c_[-1, a] - c_[-2:-4:-1, a]], .8)[2:-2] for a in range(3)]).T; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B_ = np.cross(T, n); t = np.linspace(0, 1, m); w = prof(t) * W[i]
        F = (c_[:, None] + B_[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2))[..., None]).reshape(-1, 3); X3 = np.array([-1, 1.]); G = (c_[:, None] + B_[:, None] * (w[:, None] * X3)[..., None] + n[:, None] * (w[:, None] * -.22)[..., None]).reshape(-1, 3); fc = []
        for k, o, r in ((7, 0, 1), (2, len(F), 0)):
            for a in range(m - 1):
                for x in range(k - 1): j = o + a * k + x; z = [[j, j + 1, j + k], [j + 1, j + k + 1, j + k]]; fc += [y[::-1] for y in z] if r else z
        v = np.vstack([F, G]); fc = np.array(fc); a0 = v[fc[0]]; nn = np.cross(a0[1] - a0[0], a0[2] - a0[0]); fc = fc if np.dot(nn, n[0]) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.r_[np.repeat(t, 7), np.repeat(t, 2)] + 2 * K.T(q[6]), np.r_[np.tile(XF, m), np.tile(X3, m)] * .5 + .5]), 8, q[7] if not q[12] else q[7].replace('R', ''), not q[12]))
RG = np.random.default_rng(9)
# a mane of long locks round neck and breast, pointed like a stage costume; behind it the fur lets go in long flames that are smoke at their tips
for i, (t, L_, a0, pal, w_) in enumerate(((.47, .28, .20, 'ink', .052), (.39, .27, .26, 'ink', .050), (.29, .27, .50, 'ink', .050), (.18, .26, .50, 'ink', .050), (.08, .23, .62, 'ink', .048), (.58, .30, .30, 'ink', .056), (.72, .30, .34, 'ink', .056))):
    m = 12 - (i // 2 if i < 5 else i - 3); an = np.linspace(a0, np.pi, m) if i % 2 == 0 else np.linspace(a0, np.pi, m)[:-1] + (np.pi - a0) / (m - 1) / 2
    for a in an:
        if a > 2.45 and t > .30: continue  # nobody sees the fur under the belly
        p, T, n = K.aim(BL, t, a, .5); s_ = np.sin(a); lo = smooth(1.5, 3., a); eg = pal == 'edge'; lk(p, n, V(np.sign(p[0] + 1e-9) * .10 * s_, (.05 if eg else -.55) - .4 * lo, -.95 if eg else -.75 + .45 * lo), L_ * RG.uniform(.85, 1.15) * (1 + (-.25 if eg else .12) * lo), w_, pal, 'spine' if t > .44 else bone_at(p[2]), .12 if eg else .10, V(.05 * s_, .42, -.9) if eg else V(.02 * s_, -.9, -.55), .15 if eg else .35, thick=.34)
for o, bn, L_ in ((f_[1] + V(0, .04, 0), 'faR', .19), (f_[1] + V(0, -.05, 0), 'fbR', .16)):
    for x in (0., .6, -.5): p, n = K.hit(o, V(x, 0, -1), .3); lk(p, n, V(.03 + .1 * x, -.10, -.9), L_ * (1 - .2 * abs(x)), .034, 'ink', bn, .12, V(.03, .30, -.8), .2, thick=.34)
FN = np.random.default_rng(31)
for t, L_, a0, m in ((.43, .19, 1.15, 9), (.33, .20, 1.05, 10), (.235, .20, 1.10, 10), (.13, .18, 1.25, 9)):  # breast: a second coat of thin locks with fine points
    for a in np.linspace(a0, np.pi, m) + FN.uniform(-.04, .04, m):
        if a > 2.5 and t > .22: continue
        a = min(a, np.pi); p, T, n = K.aim(BL, t, a, .5); s_ = np.sin(a); lk(p, n, V(.10 * s_, -.95, -.30 + .30 * smooth(1.5, 3., a)), L_ * FN.uniform(.8, 1.2), .0215 * FN.uniform(.85, 1.15), 'ink', bone_at(p[2]), .17, V(.10 * s_, -.95, .05), .40, thick=.40)
for y_, L_, w_, m in ((.36, .150, .0230, 7), (.285, .135, .0210, 7), (.215, .115, .0190, 6), (.150, .090, .0165, 6)):  # front legs: sleeves of fur down to the wrist, longest behind the elbow
    u = np.interp(y_, [.040, .130, .315, .47], [3, 2, 1, 0]); j = int(min(u, 2)); o = lerp(f_[j], f_[j + 1], u - j); bn = 'faR' if y_ > .315 else 'fbR'
    for k in range(m): a = TAU * (k + .5 * (y_ in (.285, .150))) / m + FN.uniform(-.15, .15); d0 = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(o, d0, .3); bk_ = smooth(.2, -1., np.cos(a)); lk(p, n, V(.10 * d0[0], -1., .10 * d0[2] - .35 * bk_), L_ * (1 + .45 * bk_) * FN.uniform(.85, 1.15), w_, 'ink', bn, .10 + .10 * bk_, V(.20 * d0[0], -.9, .15 * d0[2] - .55 * bk_), .30, thick=.38)
# cheeks: a fan of locks that frames the face
for r, (z0, k) in enumerate(((-.150, 1.20), (-.085, .98), (-.020, .70))):
    for i in range(7 - r):
        u = (i + .5 * r) / 6.2 + .06 * (r == 2); y = lerp(.080, -.165, u); dx, dy, L_ = [np.interp(u, [0, .35, .7, 1], q) for q in ((.80, 1.0, .84, .34), (.50, .10, -.45, -1.0), (.17, .27, .26, .18))]; p, n = K.hit(h(.02, y, z0 - .04 * u), V(1, 0, -.05), .4); lk(p, unit(n + V(0, 0, .8)), V(dx, dy, -.66), L_ * k, .037 * k, 'ink', 'head', .08, V(dx * .42, dy * .8, -1.), -1., thick=.34)
# ============================================================ the hair: a fan of spikes that grows out of the white blaze. No two alike, combed up with a paw and a lot of confidence
def hair(root, d, side, L_, w, flat=.52, m=13, sg=12, bone='head'):
    d = unit(V(*d)); s_ = unit(np.cross(V(0, 1, .2), d)) if abs(d[0]) < .2 else unit(np.cross(d, V(0, 0, 1))); t = np.linspace(0, 1, m); r0 = np.asarray(root, float); fw = unit(d * V(0, 1, 1)); bk = unit(V(0, d[2], -d[1])); C = r0 + d * (t * L_ - .035)[:, None] + V(1, 0, 0) * (side * L_ * t ** 2)[:, None] - unit(np.cross(V(1, 0, 0), d)) * (-.10 * L_ * t ** 2.2)[:, None]
    T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(1, 0, 0))); q = np.cross(u, T); W = PchipInterpolator([0, .10, .30, .60, .85, 1], [.80, .98, 1., .62, .22, .004])(t) * w; a = np.arange(sg) / sg * 6.283; g = 1 + .10 * np.cos(a * 5 + .6)
    v = (C[:, None] + u[:, None] * ((W[:, None] * g * np.cos(a)))[..., None] + q[:, None] * ((W[:, None] * g * np.sin(a) * flat))[..., None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, (i + 1) * sg + j, i * sg + (j + 1) % sg], [i * sg + (j + 1) % sg, (i + 1) * sg + j, (i + 1) * sg + (j + 1) % sg])]); z = v[f[sg * 6]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T('hair'), np.tile(a / 6.283, m)]), 8, bone, False))
# one great wave of hair from the brow to the shoulders: it stands up like a chord, highest over the head, and leans back in the wind of its own noise
RC = np.random.default_rng(41); CZ, CA, CL = [.150, .105, .060, .010, -.045, -.100, -.165], [42, 26, 8, -9, -25, -39, -56], [.15, .29, .42, .53, .60, .59, .50]
def quill(p, n, d0, L_, w, bone, bend, sd, m=8, sg=5):  # one lock: rises out of the skin, swings back, and nods at the soft point
    d = unit(d0); t = np.linspace(0, 1, m); sx = V(1, 0, 0); bk = unit(np.cross(sx, d)); bk = bk if bk[2] < 0 else -bk; C = np.asarray(p) + d * (t * L_ - .012)[:, None] + bk * (L_ * bend * (t ** 1.8 - 1.25 * t ** 4 * .55))[:, None] + sx * (L_ * (sd * t ** 2 + .035 * np.sin(5.2 * t + 40 * sd)))[:, None]
    T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, sx)); q = np.cross(u, T); W = PchipInterpolator([0, .12, .38, .68, .90, 1], [.70, .92, 1., .70, .34, .05])(t) * w; a = np.arange(sg) / sg * TAU
    v = (C[:, None] + u[:, None] * (W[:, None] * np.cos(a))[..., None] + q[:, None] * (W[:, None] * np.sin(a) * .50)[..., None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, (i + 1) * sg + j, i * sg + (j + 1) % sg], [i * sg + (j + 1) % sg, (i + 1) * sg + j, (i + 1) * sg + (j + 1) % sg])]); z = v[f[sg * 6]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T('hair'), np.tile(a / TAU, m)]), 8, bone, False))
for i, z in enumerate(np.linspace(.150, -.172, 17)):  # over the head: four abreast, the middle ones the longest
    for x in ((-.058, -.029, .0, .029, .058) if i % 2 == 0 else (-.044, -.0145, .0145, .044)):
        k = 1 - 7.2 * abs(x); L_ = np.interp(-z, [-q for q in CZ], CL) * (.46 + .54 * k) * RC.uniform(.80, 1.12); a = rad(np.interp(-z, [-q for q in CZ], CA) + RC.uniform(-7, 7)); x_ = x + RC.uniform(-.006, .006); p, n = K.hit(h(x_, .05, z + RC.uniform(-.007, .007)), V(x_ * .6, 1, 0), .4); quill(p, n, V(x_ * 5.2 + RC.uniform(-.05, .05), np.cos(a), np.sin(a)), L_ * H, (.0135 + .0165 * L_) * H, 'head', RC.uniform(.16, .34), .10 * np.sign(x_) * RC.uniform(-.4, 1.2))
for i, t in enumerate(np.linspace(.0, .34, 10)):  # and down the neck, shorter and shorter
    for x in ((-.40, -.13, .13, .40) if i % 2 else (-.27, .0, .27)): L_ = lerp(.38, .15, t / .34) * (1 - .9 * abs(x)) * RC.uniform(.82, 1.12); a = rad(lerp(-56, -70, t / .34) + RC.uniform(-6, 6)); p, T, n = K.aim(BL, t, x, .6); quill(p, n, V(1.1 * x, np.cos(a), np.sin(a)), L_, .0085 + .022 * L_, 'neck' if t < .17 else 'chest', RC.uniform(.10, .24), .08 * np.sign(x) * RC.uniform(0, 1.2))
for x, z, L_ in ((.012, .172, .10), (.030, .155, .13), (.050, .120, .17), (.064, .070, .20), (.070, .010, .22), (.070, -.050, .24), (.066, -.110, .24), (.052, -.165, .22), (.0, .190, .08)): p, n = K.hit(h(x, .05, z), V(x * 1.2, 1, 0), .4); lk(p, n, V(-x * 1.2, .90, .30 - (.17 - z) * 3.4), L_ * H, .017, 'wht2', 'head', .10, V(x * 1.4, .95, .25 - (.17 - z) * 3.6), -.6, .010, thick=.40)
# ============================================================ ears: wide leaves that listen. One of them is torn, an old fight
def ear(base, tip, w, face, cup=.42, m=18, th=.26, torn=(), mirror=True):
    a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = np.linspace(0, 1, m); W = np.interp(t, [0, .2], [.84, 1.]) * np.sqrt(np.clip(1 - np.clip((t - .30) / .70, 0, 1) ** 1.35, 0, 1)) * w * H; C = a + d * (t * Le)[:, None] - f * (.12 * Le * t * (1 - t) * 2)[:, None]; X_ = np.linspace(-1, 1, 9); v, tt, xx, fc = [], [], [], []; TN = np.ones(m)
    for t0, dp, wd in torn: TN = np.minimum(TN, 1 - dp * np.clip(1 - np.where(t < t0, (t0 - t) / wd, (t - t0) / (wd * .55)), 0, 1))  # a rag of the edge is missing
    for sd in (1, 0):
        for x in X_: dep = -cup * W * (1 - np.abs(x) ** 2.2) if sd else -(cup + th) * W * (1 - np.abs(x) ** 2.6); v.append(C + s_[None] * (W * x * (TN if x * s_[0] > 0 else 1))[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(8):
            for j in range(m - 1): q, r = (sd * 9 + i) * m + j, (sd * 9 + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[8 * 4]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, 'head', mirror)); return C, W, f, s_
ear((.150, .112, -.050), (.285, .262, -.110), .084, (.36, .05, 1.), m=34, torn=((.70, .46, .085), (.49, .20, .050)), mirror=False); ear((-.150, .112, -.050), (-.285, .262, -.110), .084, (-.36, .05, 1.), mirror=False)
nose = lambda q: smooth(1.10, 1.02, np.minimum(np.linalg.norm((np.c_[np.abs(q[:, 0]) - .010, q[:, 1], q[:, 2]] - V(0, -.008, Z + .000)) / V(.036, .0255, .034), axis=1), np.linalg.norm((q - V(0, -.028, Z + .008)) / V(.0125, .0135, .018), axis=1)))
def arcs(Q, wide=1.):  # three arcs of sound on the cheek: 1 in the middle of a line, falling softly to its edges
    d_ = Q - V(.128, -.112, .200); rr = np.linalg.norm(d_ * V(1, 1, .85), axis=1); an = np.degrees(np.arctan2(d_[:, 1], -d_[:, 2])); o = np.zeros(len(Q))
    for R_, ww in ((.056, .0115), (.100, .0130), (.146, .0145)): o = np.maximum(o, np.clip(1 - np.abs(rr - R_) / (2 * wide * ww * np.sqrt(np.clip(1 - ((an - 34) / 46) ** 2, 1e-3, 1))), 0, 1) * smooth(45, 32, np.abs(an - 34)))
    return o * smooth(.085, .115, Q[:, 0])
def short(P, N, d, L_, w, sets, lift=.20, m=4):  # short fur on any skin: sets = [(chosen blades, bone, colour)]
    d = unit3(d - N * (d * N).sum(1, keepdims=True)); B_ = np.cross(d, N); t = np.linspace(0, 1, m); W = np.interp(t, [0, .25, .6, 1], [.75, 1., .72, 0]); X3 = np.array([-1, 0, 1.]); V_ = np.zeros((len(P), m, 3, 3)); C = P - N * .004
    for k in range(m):
        c_ = C + d * (L_ * t[k])[:, None] + N * (.004 + L_ * lift * (.35 * t[k] + .65 * t[k] ** 2.2))[:, None] + V(0, -1, 0) * (L_ * .10 * t[k] ** 2)[:, None]; fl = field(K.base, c_); gd = grads(K.base, c_); c_ = c_ - gd * np.minimum(fl - (.0022 + L_ * .05 * t[k]), 0)[:, None]
        for x in range(3): V_[:, k, x] = c_ + B_ * (w * W[k] * X3[x])[:, None] + N * (w * W[k] * (.55 if x == 1 else 0.))[:, None]
    F = np.array([z for k in range(m - 1) for x in range(2) for z in ([k * 3 + x, k * 3 + x + 1, k * 3 + x + 3], [k * 3 + x + 1, k * 3 + x + 4, k * 3 + x + 3])]); v = V_.reshape(-1, 3); f = (F[None] + np.arange(len(P))[:, None, None] * m * 3).reshape(-1, 3); a0 = v[f[0]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ N[0] > 0 else f[:, ::-1]
    for sel, bn, pal in sets:
        if sel.any(): z = np.repeat(sel, m * 3); mp = np.cumsum(z) - 1; ff = f[np.repeat(sel, len(F))]; K.parts.append(((v[z], mp[ff], np.c_[np.tile(np.repeat(t, 3), len(P))[z] * .999 + 2 * K.T(pal), np.tile(X3 * .5 + .5, len(P) * m)[z]]), 8, bn, True))
    print('short fur', len(P), 'blades', len(f) * 2, 'tris')
def thin(P, need, seed=77):  # keeps seeds that have room round them
    keep, got = [], np.zeros((0, 3))
    for k in np.argsort(np.random.default_rng(seed).random(len(P))):
        if len(got) == 0 or np.min(((got - P[k]) ** 2).sum(1)) > need[k] ** 2: keep.append(k); got = np.vstack([got, P[k]])
    return np.array(keep)
def legfur():  # the forelegs: short fur that runs down to the toes
    g = np.random.default_rng(5); S = []
    for o, e_ in ((f_[1], f_[2]), (f_[2], f_[3] + V(0, .012, .045))): u = g.random((1500, 1)); a = g.random(1500) * TAU; ax_ = unit(e_ - o); x_ = unit(np.cross(ax_, V(1, .1, .2))); S.append(lerp(o, e_, u) + (x_ * np.cos(a)[:, None] + np.cross(ax_, x_) * np.sin(a)[:, None]) * .06)
    P = np.vstack(S)
    for _ in range(14): f_0 = field(K.base, P); P = P - grads(K.base, P) * f_0[:, None] * .9
    N = grads(K.base, P); ok = (np.abs(field(K.base, P)) < .002) & (P[:, 0] > .09) & (P[:, 1] > .048) & (P[:, 1] < .33) & (N[:, 1] > -.8) & (P[:, 2] < f_[3][2] + .052) & (P[:, 2] > .10); P, N = P[ok], N[ok]; k = thin(P, np.full(len(P), .0245)); P, N = P[k], N[k]; L_ = .046 * g.uniform(.75, 1.25, len(P)) * lerp(.62, 1., smooth(.06, .16, P[:, 1]))
    fw = smooth(.10, .05, P[:, 1])[:, None]; d = V(0, -1., -.10) * (1 - fw) + V(0, -.25, 1.) * fw + V(1, 0, 0) * (np.sign(P[:, 0] - .186) * .12)[:, None]; short(P, N, d, L_, L_ * .19, [((P[:, 1] >= .13), 'fbR', 'pelt'), ((P[:, 1] < .13), 'fcR', 'pelt')], .24)
def pelt():
    """Short fur as real blades: seeds spread evenly over the head, each lies along the skin and lets go at its point."""
    n = 5200 if not os.environ.get('LOOK') else 5200; i = np.arange(n) + .5; y = 1 - 2 * i / n; a = i * 2.399963; D = np.c_[np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)]; S = []
    for o, r in ((h(0, .03, -.02), .30), (h(0, -.05, .20), .24)): S.append(o + D * r)
    S.append(h(0, -.045, .325) + D[::3] * .10); P = np.vstack(S)
    for _ in range(14): f_ = field(K.base, P); P = P - grads(K.base, P) * f_[:, None] * .9
    P = P[np.abs(field(K.base, P)) < .002]; N = grads(K.base, P); q = K.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; tip = np.linalg.norm(q - V(0, -.02, Z), axis=1)
    ok = (P[:, 0] > .003) & (q[:, 2] > -.155) & (q[:, 1] < .22) & (q[:, 1] > -.21) & (tip > .036) & (nose(q) < .01) & (np.linalg.norm(Q - V(.024, -.026, Z + .01), axis=1) > .030) & ((np.linalg.norm(A - ECW, axis=1) > ERW * 1.10) | (unit3(A - ECW)[:, 2] < .25)) & (LTT.query(A, workers=-1)[0] > .020) & (np.abs(P[:, 1] - MY0(P)) > .013 * (q[:, 2] > .10) * (q[:, 2] < Z)) & (N[:, 1] > -.93) & ~((q[:, 1] > .115) & (Q[:, 0] < .085))
    P, N, q, tip = P[ok], N[ok], q[ok], tip[ok]; g = np.random.default_rng(77); k = thin(P, lerp(.0068, .0215, smooth(.05, .24, tip))); P, N, q, tip = P[k], N[k], q[k], tip[k]
    R = unit3(P - h(0, -.02, Z)); d = R + V(0, -.42, -.10) * smooth(.05, -.12, q[:, 1])[:, None] + V(0, .30, 0) * smooth(.05, .14, q[:, 1])[:, None]; L_ = lerp(.017, .062, smooth(.04, .34, tip)) * g.uniform(.8, 1.25, len(P)); chin = smooth(-.12, -.17, q[:, 1]) * smooth(.12, .2, q[:, 2]); L_ = L_ * (1 + 1.1 * chin)
    jaw = (P[:, 1] < K.my(P)) & (q[:, 2] > .10); short(P, N, d, L_, L_ * g.uniform(.15, .20, len(P)), [(~jaw, 'head', 'pelt'), (jaw, 'jaw', 'pelt')])
    p = h(.13, -.10, .16) + g.uniform(-1, 1, (9000, 3)) * V(.10, .20, .20)
    for _ in range(14): f_0 = field(K.base, p); p = p - grads(K.base, p) * f_0[:, None] * .9
    p = p[(np.abs(field(K.base, p)) < .002) & (p[:, 0] > .03)]; q = K.hp(p); a = arcs(q); ok = (a > g.uniform(.12, .85, len(p))) & (LTT.query(p, workers=-1)[0] > .022) & (np.abs(p[:, 1] - MY0(p)) > .012); p, q, a = p[ok], q[ok], a[ok]; k = thin(p, np.full(len(p), .0078)); p, q, a = p[k], q[k], a[k]; n_ = grads(K.base, p); R = unit3(p - h(0, -.02, Z)); d = R + V(0, -.30, -.10) + g.uniform(-.10, .10, (len(p), 3)); L_ = .044 * g.uniform(.7, 1.25, len(p)) * lerp(.65, 1., a); short(p + n_ * .006, n_, d, L_, L_ * .095, [(np.ones(len(p), bool), 'head', 'peltl')], .30, 3)
LTT = cKDTree(np.vstack([catmull(LID[:17], 80), catmull(LID[17:], 80)])); pelt(); legfur()
for k, (y_, z_) in enumerate(((-.052, -.050), (-.062, -.066), (-.074, -.052), (-.082, -.074), (-.066, -.092))):  # whiskers
    pp, n = K.hit(h(.02, y_, Z + z_), V(1, 0, .25), .3); dd = unit(V(1., .30 - .17 * k, .10 - .10 * k)); L_ = (.075, .092, .086, .064, .070)[k]; K.hard2([pp - n * .003, pp + dd * L_ * .35 + V(0, .004, 0), pp + dd * L_ * .72 - V(0, .002, .010), pp + dd * L_ - V(0, .016, .026)], [.0018, .0015, .0010, .0002], 'whisk', 'head', n=8, seg=4)
grow(); K.claw(.72)
for x, y, zz, L_ in ((.052, -.100, .262, .036),): p, n = K.hit(h(0, y + .004, zz - .02), V(1, 0, .55), .4); b0 = p - n * .008 + V(0, .006, 0); K.hard2([b0, b0 - V(0, L_ * H * .6, 0) + n * .003, b0 - V(0, L_ * H * 1.1, 0) - n * .001], [.0085, .0066, .0006], 'fang', 'head', n=9, seg=9)
K.ball(h(0, -.127, .168), .040 * H, 'tongue', 'jaw', mirror=False, sq=(.86, .36, 1.9), R=rot(-4))
# ============================================================ paint
BASE = ['#9a7cf4', '#6a4cc8', '#46329a', '#2e2266', '#221a48', '#18122f']  # ink violet, a little stage light on the front paws
RAMP = dict(ink=['#17112c', '#2a1f58', '#4a3896', '#9a86f0'], edge=['#1d1740', '#2c4a72', '#3aa84c', '#d2fb5a'], wht2=['#ffffff', '#ffe6f3', '#ff8cc8', '#ff3aa0'])
def hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .60); em = np.zeros((n, 3)); nm_ = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm_) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; q = nm_[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if q in RAMP:
            st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); g = ramp(RAMP[q], np.clip(T + .06 * (st_ - .5) + .05 * (ax_ - .4), 0, 1)); g = g * (.62 + .38 * smooth(.02, .34, T)[:, None]) * (1 - .14 * (1 - st_) * smooth(1., .6, T))[:, None]; c[z] = g; hm[z] = .0014 * st_; em[z] = g * ((.32 if q == 'edge' else .08) * smooth(.3, 1., T))[:, None]
        elif q == 'pelt': g, _, _, e0 = skin1(P[z] - N[z] * .003, N[z], False); sh = smooth(.0, .55, T) * (1 - .22 * ax_); lt = mix(X('#8f7ae8'), X('#b7a6ff'), T); tn = smooth(.19, .09, np.linalg.norm(K.hp(P[z]) - V(0, -.02, Z), axis=1)); g = g * lerp(.52 + .62 * sh, .84 + .34 * T - .12 * ax_, tn)[:, None]; dk = 1 - smooth(.10, .45, g.mean(1)); c[z] = mix(g, lt, .34 * smooth(.45, 1., T) * dk); em[z] = e0 * .9; hm[z] = .0006 * np.cos(x1 * 9); r[z] = .92
        elif q == 'peltl': sh = 1 - .30 * ax_ - .12 * np.cos(x1 * 9); g = ramp(['#33256a', '#4c7a3e', '#a6dc34', '#dcff6a'], np.clip(T * 1.10 + .10 * (1 - ax_), 0, 1)); c[z] = g * sh[:, None]; em[z] = X('#a4ea2b') * (.34 * smooth(.20, .90, T) * sh)[:, None]; hm[z] = .0006 * np.cos(x1 * 9); r[z] = .92
        elif q == 'whisk': c[z] = mix(X('#d8ccff'), X('#ffffff'), T); r[z] = .7
        elif q == 'hair': s_ = .5 + .32 * np.cos(x1 * TAU * 3 + 2 * T) + .18 * np.cos(x1 * TAU * 7 + 4 * T); g = ramp(['#fbf4fa', '#ffeef6', '#ffb6da', '#ff62b0', '#f52c94', '#ff58ae'], np.clip(T * 1.02 + .10 * (s_ - .5), 0, 1)); g = g * (1 - .26 * s_ * smooth(1., .7, T))[:, None] * lerp(.62, 1., smooth(.0, .22, T))[:, None]; c[z] = g; em[z] = g * (.05 + .46 * smooth(.40, 1., T) * (1 - .4 * s_))[:, None]; hm[z] = -.0016 * s_; r[z] = .88
        elif q == 'earin': g = mix(X('#ff7dbb'), X('#5a1a4a'), smooth(.62, .05, 1 - ax_) * .5 + smooth(.55, .0, T) * .6); c[z] = mix(g, X('#2a1f58'), smooth(.86, .95, ax_)); em[z] = g * (.10 * smooth(.9, .6, ax_))[:, None]; vs = noise3(np.c_[x1 * 7, T * 2.2, 0 * T], 1., 3) - .5; c[z] = c[z] * (1 + .9 * vs)[:, None]; hm[z] = .0012 * vs; r[z] = .92
        elif q == 'earout': c[z] = mix(X('#17112c'), X('#4a3896'), smooth(.2, 1., T))
        elif q == 'tongue': c[z] = mix(X('#7a1f4a'), X('#e0588e'), smooth(.4, .9, T)); r[z] = .5
        elif q == 'fang': c[z] = X('#fbf6ea'); r[z] = .3
        else: g = ramp(['#1c1438', '#2e2160', '#453386', '#4f7a3a', '#b4ec3a'], np.clip(T * 1.04 + .05 * (noise3(P[z], 60., 2) - .5), 0, 1)); c[z] = g; em[z] = X('#a4ea2b') * (.30 * smooth(.70, 1., T))[:, None]; hm[z] = .0006 * np.sin(T * 34); r[z] = .55
    return c, hm, r, em
K._hard = hard
def staff(P):  # the white stripe: one on the neck, three on the shoulders
    z, a = BA(P); y0 = np.interp(z, [-.54, -.29, 0, .27, .45, .62, .80], [.64, .585, .545, .510, .60, .70, .76]); R_ = np.hypot(P[:, 0], np.clip(P[:, 1] - y0, .02, 1)); u = smooth(.40, .20, z); w = lerp(.030, .0095, u); d = np.minimum(a * R_, np.abs(a * R_ - .058 * u)); return w - d
SOLID = K.base[K.base[:, -1] > 0]
def skin1(P, N, sound=True):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; hm = np.zeros(n); ro = np.full(n, .78); w1 = noise3(P, 4.2, 3) - .5; w2 = noise3(P * V(1, .6, 1) + 5, 11., 3) - .5; hd = smooth(-.34, -.24, q[:, 2]) * (P[:, 1] > .5)
    y = P[:, 1] + .08 * w1 + .04 * w2; t = np.interp(y, [.0, .06, .15, .28, .44, .70], [0, .12, .36, .58, .80, 1.]); c = ramp(BASE, t); em = c * (.02 + .12 * smooth(.35, .0, t))[:, None]
    fc = ramp(['#4a3896', '#33256a', '#221a48', '#18122f'], np.clip((q[:, 1] + .20 + .10 * w1) / .30, 0, 1)); c = mix(c, fc, hd); em = em * (1 - hd)[:, None]
    k = kit.fur(None, P, N, .03, None) if False else 0.; gr = noise3(P * V(1, 1, .35), 70., 2) - .5; c = c * (1 + .22 * gr * smooth(.1, .5, t))[:, None]; hm += .0010 * gr; ls = noise3(P * V(62, 9, 62), 1., 3) - .5; lk_ = (1 - hd) * smooth(.46, .36, P[:, 1]) * smooth(.035, .08, P[:, 1]); c = c * (1 + .75 * ls * lk_)[:, None]; hm += .0034 * ls * lk_  # short fur on the legs
    o = staff(P); ln = smooth(-.0012, .0012, o) * (P[:, 1] > .40) * (1 - hd); c = mix(c, X('#fbfff6'), ln); em = mix(em, X('#e8ffd8') * .30, ln); hm += .0030 * smooth(-.002, .004, o) * ln
    sm = .45 * smooth(.02, -.14, P[:, 2] + .10 * w1); c = mix(c, ramp(['#2c3f8a', '#231f62', '#1c1a44'], np.clip((P[:, 1] - .1) / .6, 0, 1)), sm); 
    # face: pearl blaze that opens into the hair, lids of the same dark fur, a light muzzle, three arcs of sound on each cheek
    w = np.interp(q[:, 2], [-.30, -.12, .06, .20, .30, .37], [.118, .110, .070, .034, .018, .0]); bz = smooth(.006, -.006, Q[:, 0] - w) * (q[:, 1] > .0) * hd; c = mix(c, X('#f6fff8'), bz); em += X('#fff4ff') * (.06 * bz)[:, None]
    ld, _ = LT.query(A, workers=-1); lm = smooth(.030, .016, ld) * hd * (1 - bz); c = mix(c, mix(X('#3a2c74'), X('#574796'), smooth(.11, .21, Q[:, 0])), lm); mz = smooth(.02, -.05, q[:, 1]) * smooth(.20, .34, q[:, 2]) * hd; c = mix(c, X('#8a78d8'), .60 * mz)
    arc = smooth(.0, .8, arcs(Q, 1.15)) * hd * (1 - lm) * sound; c = mix(c, X('#4f7a3a'), .42 * arc); em += X('#a4ea2b') * (.07 * arc)[:, None]  # below the bright hairs the skin only glimmers
    # short fur on the face: fine strokes that run back from the nose, in two lengths
    fu = q - V(0, -.030, Z - .02); fr_ = np.linalg.norm(fu, axis=1) + 1e-6; fu = fu / fr_[:, None]; s1 = noise3(np.c_[fu[:, 0] * 44, fu[:, 1] * 44, fu[:, 2] * 12 + fr_ * 17], 1., 3) - .5; s2 = noise3(np.c_[fu[:, 0] * 90, fu[:, 1] * 90, fu[:, 2] * 20 + fr_ * 26 + 7], 1., 2) - .5; fk = hd * smooth(.05, .12, fr_); c = c * (1 + (1.05 * s1 + .75 * s2) * fk)[:, None]; hm += (.0052 * s1 + .0028 * s2) * fk; ro = lerp(ro, .86, fk)
    a = nose(q); c = mix(c, X('#ff5fae'), a); hm = hm * (1 - a); np_ = noise3(P, 150., 2) - .5; hm = hm + .0016 * np_ * a; c = c * (1 + .35 * np_ * a)[:, None]; ro = lerp(ro, .50, a); er = smooth(ERW * 1.30, ERW * 1.02, np.linalg.norm(A - ECW, axis=1)) * hd * (1 - lm); c = mix(c, X('#2a1f58'), .85 * er * (1 - bz))
    m = (q[:, 2] > .02) & (q[:, 2] < Z + .02) & (np.abs(P[:, 1] - MY0(P)) < .034 * H) & (np.linalg.norm((Q - V(.024, -.026, Z + .01)), axis=1) > .052)
    if m.any(): d = -field(SOLID, P[m]); w = smooth(.0035, .0075, d); g = ramp(['#241236', '#1a0a22', '#0c0410'], np.clip(d / .05, 0, 1)); c[m] = mix(c[m], g, w); hm[m] *= 1 - w; ro[m] = lerp(ro[m], .4, w); em[m] *= (1 - w)[:, None]
    return c, hm, ro, em
K._skin = skin1; LT = cKDTree(np.vstack([catmull(LID[:17], 80), catmull(LID[17:], 80)]))
from numba import njit, prange
@njit(parallel=True, fastmath=True, cache=True)
def _puffs(P, C):
    o = np.empty((len(P), 2))
    for i in prange(len(P)):
        d = 9.; bd = 9.; bi_ = 0; x, y, z = P[i]
        for j in range(len(C)):
            k = C[j, 4]; q = (x - C[j, 0]) ** 2 + (y - C[j, 1]) ** 2 + (z - C[j, 2]) ** 2; m = d + C[j, 3] + k
            if m > 0 and q < m * m:
                e = np.sqrt(q) - C[j, 3]; h_ = max(k - abs(d - e), 0.) / k
                if e < bd: bd = e; bi_ = j
                d = min(d, e) - h_ * h_ * k * .25
        o[i, 0] = d; o[i, 1] = bi_
    return o
@njit(parallel=True, fastmath=True, cache=True)
def _puffa(P, C, A, s):
    """Soft average of what the nearest balls of smoke know: middle, direction, way along the lock, place in the tail, head, hair; and the number of the nearest lock."""
    o = np.zeros((len(P), 12)); m = A.shape[1]
    for i in prange(len(P)):
        x, y, z = P[i]; bd = 9.; bj = 0
        for j in range(len(C)):
            e = np.sqrt((x - C[j, 0]) ** 2 + (y - C[j, 1]) ** 2 + (z - C[j, 2]) ** 2) - C[j, 3]
            if e < bd: bd = e; bj = j
        ws = 0.
        for j in range(len(C)):
            e = np.sqrt((x - C[j, 0]) ** 2 + (y - C[j, 1]) ** 2 + (z - C[j, 2]) ** 2) - C[j, 3] - bd
            if e < 5 * s:
                w = np.exp(-e / s); ws += w
                for k in range(3): o[i, k] += w * C[j, k]
                for k in range(m - 1): o[i, 3 + k] += w * A[j, k]
        for k in range(12): o[i, k] /= ws
        o[i, 10] = A[bj, m - 1]; o[i, 11] = bd
    return o
# ============================================================ the smoke: one great plume that bows over him like a harp. It is made of locks, as his fur is; every lock knows its bone, its direction and how far it has burnt
SQ = np.random.default_rng(4); PF, PW, PA = [], [], []; BN = [q[0] for q in b.bones]; LN = [0]
def puff(c, r, bone, k=.40, T=(0, 1, 0), t=0., sp=0., hd=0., cr=0., id_=0): PF.append((*c, r, r * k)); PW.append({bone: 1.} if isinstance(bone, str) else bone); PA.append((*unit(np.asarray(T, float)), t, sp, hd, cr, id_))
def TW(s): x = float(np.interp(s, TKN, range(7))); i = min(int(x), 5); return {f'tail{i}': 1 - x + i, f'tail{i + 1}': x - i}
def flow(pts, rr, bones, k=.30, step=.45, t0=0., t1=1., sp=0., hd=0., cr=0.):
    """Smoke that flows along points and keeps its direction. bones: a name, a dict or a function of the way."""
    n = 90; C = catmull(pts, n); u = np.linspace(0, 1, n); R = np.maximum(PchipInterpolator(np.linspace(0, 1, len(rr)), rr)(u), .003); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; T = unit3(np.gradient(C, axis=0)); q = 0.; LN[0] += 1
    while q < s_[-1]: j = min(int(np.searchsorted(s_, q)), n - 1); puff(C[j], R[j], bones(u[j]) if callable(bones) else bones, k, T[j], lerp(t0, t1, u[j]), sp, hd, cr, LN[0]); q += max(R[j] * step, .0035)
LC = CS; TIP = []; PIPE = []
LOCK = (.55, .95, 1., .88, .62, .30, .03); ST = unit3(np.gradient(SC, axis=0)); CC = V(.17, 1.25, -.58); CR = PchipInterpolator([0, .15, .4, .7, 1.], [.082, .106, .124, .104, .080])
flow([S_at(t) for t in np.linspace(0, 1, 12)], CR(np.linspace(0, 1, 12)), TW, .3, .3, 0., .0); 
def side(s): j = int(np.clip(s, 0, 1) * 240); o = SC[j] - CC; o = unit(o - ST[j] * (o @ ST[j])); return SC[j], ST[j], o, np.cross(ST[j], o)
sl_ = np.linalg.norm(np.diff(SC, axis=0), axis=1).sum()
for i, s0 in enumerate(np.linspace(.02, .90, 15)):  # rows of slim pipes, short, long, short, like the front of an organ; they lie in the stream first, then bend out and open
    for k in range(7):
        a0 = (k - 3) * 40 + (20 if i % 2 else 0) + SQ.uniform(-6, 6)
        if abs(a0) > 112: continue
        ou = np.cos(rad(a0 * .60)); big = np.sin(PI * np.clip(s0 * .84 + .16, 0, 1)); L_ = (.30 + .30 * big) * (.62 + .46 * ou) * (1., .74, .88)[(i + 2 * k) % 3] * SQ.uniform(.94, 1.06); sw = SQ.uniform(-.20, .30) * (1 if a0 >= 0 else -1); th0, th1 = .42 + .12 * ou, SQ.uniform(1.00, 1.45); r_ = (.0215 + .0125 * ou) * (.74 + .36 * big)
        c_, T_, o_, d_ = side(s0); n = 40; p_ = c_ + (o_ * np.cos(rad(a0)) + d_ * np.sin(rad(a0))) * float(CR(s0)) * .60; pts = []
        for m_ in range(n):
            u = m_ / (n - 1); c_, T_, o_, d_ = side(min(s0 + u * L_ * .62 / sl_, 1.)); a = rad(a0) + sw * u; di = o_ * np.cos(a) + d_ * np.sin(a); th = th0 + th1 * u ** 2.4; pts.append(p_); p_ = p_ + (T_ * np.cos(th) + di * np.sin(th)) * L_ / n
        w_ = np.array(pts) - CS; w_ = np.linalg.norm(w_ - E3 * np.clip(w_ @ E3, -.05, .05)[:, None], axis=1)
        if (w_[8:] < .275).any() or (w_[-14:] < .315).any(): continue  # never through the scroll
        PIPE.append((np.array(pts), r_, TW(min(s0 + .06, 1.)), s0, i * 7 + k))
        if ou > .62: TIP.append((pts[-1], unit(pts[-1] - pts[-6]), s0))
for q in (1, -1):  # the haunches let go as well
    for p, d, L_, r in (((.150, .640, -.360), (.28, .10, -1.), .32, .030), ((.190, .540, -.380), (.42, .02, -1.), .34, .031), ((.200, .430, -.370), (.50, .06, -1.), .27, .028), ((.130, .720, -.420), (.20, .30, -1.), .30, .029), ((.172, .590, -.345), (.40, .16, -1.), .27, .026), ((.196, .485, -.360), (.55, -.05, -1.), .28, .027), ((.110, .580, -.420), (.16, .02, -1.), .30, .030), ((.150, .470, -.410), (.26, -.06, -1.), .28, .028), ((.085, .665, -.440), (.10, .16, -1.), .28, .028)): p, d = V(*p) * V(q, 1, 1), unit(V(*d) * V(q, 1, 1)); flow([p - d * .05, p + d * L_ * .22 + V(.02 * q, 0, 0), p + d * L_ * .52 + V(.03 * q, .01, 0), p + d * L_ * .80 + V(.02 * q, .05, 0), p + d * L_ + V(0, .115, 0)], np.array(LOCK) * r, 'hips', .3, .45, .10, .92, .0)
# ---- the scroll: the plume rolls in on itself one and a half times, thinner and brighter all the way to the eye
AS = np.linspace(-.35, 9.3, 26); flow(list(scroll(AS)), np.interp(AS, [-.35, 1.6, 3.2, 6.3, 8.4, 9.3], [.078, .080, .068, .034, .020, .010]), 'tail6', .16, .30, .02, 1., .5, 1.)
for a_, L_, r_, ou in ((-.30, .30, .046, .62), (.25, .34, .048, .50), (.80, .32, .046, .62), (1.32, .25, .038, .70)):  # locks that fly off the back of the roll like spray off a wave, and bend after it
    for q_ in (-1, 1):
        a0 = V(a_ + .10 * q_)[0]; o = scroll(a0); T_ = unit(scroll(a0 + .02) - o); O_ = unit(o - CS); R_ = float(np.interp(a0, [0, 1.6, 3.2, 6.3], [.080, .080, .068, .034])); L2 = L_ * (1 if q_ > 0 else .78); n = 26; pp = o + O_ * R_ * .50 - E3 * (.012 if q_ > 0 else .050); pts = []
        for m_ in range(n):
            u = m_ / (n - 1); th = ou * (1.25 - 1.9 * u ** 1.4); pts.append(pp); pp = pp + unit(T_ * np.cos(th) + O_ * np.sin(th) - E3 * (.05 if q_ > 0 else .35)) * L2 / n
        PIPE.append((np.array(pts), r_ * .62, 'tail6', .9, 200 + int(a_ * 10) + q_))
PF, PA = np.array(PF), np.array(PA, float); PWM = np.zeros((len(PF), len(BN) + 1), np.float32); print('smoke', len(PF), 'balls', LN[0], 'locks')
for i, q in enumerate(PW):
    for k, x in q.items(): PWM[i, BN.index(k)] += x
def calm(P): return lerp(.22, 1., smooth(.16, .32, np.linalg.norm(P - CS, axis=1)))  # the roll stays clear
def warp(P, a=.020): return P + (a * (.10 + .90 * calm(P)))[:, None] * (np.stack([noise3(P + k, 5.2, 2) for k in (3., 17., 31.)], 1) - .5) * 2
def gasf(P):  # locks of smoke with fine folds
    r = np.abs(noise3(P + 7., 9., 1) - .5) * 2; f = _puffs(warp(P), PF)[:, 0] + (.002 - .007 * r) * calm(P)
    return np.maximum(f, .002 - P[:, 1])
def mesh_of(fn, C, res, tris, pad):
    from skimage.measure import marching_cubes
    lo, hi = (C[:, :3] - C[:, 3:4]).min(0) - pad, (C[:, :3] + C[:, 3:4]).max(0) + pad; n = np.ceil((hi - lo) / res).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); o = fn(g).reshape(n); o[[0, -1]] = 1; o[:, [0, -1]] = 1; o[:, :, [0, -1]] = 1; v, f, _, _ = marching_cubes(o, 0.); v = v * res + lo; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=4); v = v.astype(float); a, b_, c_ = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    if np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum() < 0: f = f[:, ::-1]
    return v, f.astype(np.int64)
def wt(P, bi):
    W = np.zeros((len(P), len(bi)), np.float32); d = np.sqrt(np.maximum(((P ** 2).sum(1)[:, None] + (PF[:, :3] ** 2).sum(1)[None] - 2 * P @ PF[:, :3].T), 0)) - PF[:, 3]; a = np.exp(-(d - d.min(1, keepdims=True)) / .030); a /= a.sum(1, keepdims=True); w = a @ PWM
    for i, q in enumerate(BN): W[:, bi[q]] = w[:, i]
    return W
GR = ['#150d38', '#2c1c78', '#3a34a4', '#1d8a86', '#58cc3c', '#bdf244', '#f4ffb0']
def know(P): return np.vstack([_puffa(warp(P[i:i + 60000]), PF, PA, .009) for i in range(0, len(P), 60000)])
def gaspaint(P, N):  # each lock is ink at the root and burns to lime at the point, with fine threads along it; light sits in the folds, so that it is smoke and not clay
    o = np.zeros(len(P))
    for dd in (.02, .05): o += (1 - np.clip(gasf(P + N * dd) / dd, 0, 1)) / 2
    a = know(P); T = unit3(a[:, 3:6]); of = P - a[:, :3]; of = of - T * (of * T).sum(1, keepdims=True); t, sp, wh, wc, id_ = a[:, 6], a[:, 7], a[:, 8], a[:, 9], a[:, 10]; st_ = noise3(of * 74 + (id_ * 7.31 + t * 3.4)[:, None], 1., 3); w = noise3(P, 3., 2) - .5
    x = np.clip(.04 + .78 * t ** 1.25 + .16 * sp * smooth(0, .5, t) + (.40 * (st_ - .5) + .10 * w) * (.35 + .65 * smooth(0, .4, t)) + .07 * N[:, 1] - .14 * o * smooth(.9, .4, t), .0, 1); xs = np.clip(.10 + 1.0 * t ** .85 + (.42 * (st_ - .5)) * (1 - .4 * t) + .08 * N[:, 1] - .12 * o, 0, 1); x = lerp(x, xs, wh); c = ramp(GR, x); e_ = .10 + .46 * smooth(.42, .95, x)  # the roll burns brighter towards its eye
    return c * .82, c * e_[:, None]
def baked(v, f, S, fn, name, bi, **k):
    n = kit.normals(v, f); mi, f2, uv = kit.unwrap(v, f, n, S); v, n = v[mi], n[mi]; O, MK = kit.raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), unit3(O[m][:, 3:6].astype(float)); r = fn(P, N)
    def im(a): z = np.zeros((S, S, a.shape[1])); z[m] = a; return kit.bleed(z, MK) if a.shape[1] == 3 else np.dstack([kit.bleed(np.repeat(z, 3, 2), MK)[..., :1]])
    pic = lambda a: Image.fromarray((srgb(im(a)).clip(0, 1) * 255 + .5).astype(np.uint8)); col = pic(r[0])
    if len(r) > 2: col = Image.fromarray(np.dstack([np.asarray(col), (im(r[2][:, None])[..., 0].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
    print(name, len(f), 'tris'); return dict(name=name, v=v, n=n, uv=uv, f=f2, w=wt(v, bi), color=col, emit=pic(r[1]), rough=.95, **k)
def gas(bn, bi, one, S): return baked(*mesh_of(gasf, PF, .013 if os.environ.get('LOOK') else .0095, 8000, .06), 1024 if os.environ.get('LOOK') else 1536, gaspaint, 'gas', bi)
def grid_f(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def pipes(bn, bi, one, S):
    """Slim trumpet flowers: a thin throat, five soft lobes at the mouth, a thin rim that rolls back, and it is dark inside."""
    sg = 15; a = np.arange(sg + 1) / sg * TAU; TO = np.r_[0, .20, .42, .62, .80, .91, .975, 1.0]; RO = np.r_[.80, .98, .86, .92, 1.10, 1.62, 2.50, 2.98]; TI, RI = np.array([.965, .88, .74, .50]), np.array([2.15, 1.10, .74, .08]); T_, R_ = np.r_[TO, TI], np.r_[RO, RI]; vv = np.r_[0, .13, .27, .40, .51, .59, .645, .675, .715, .79, .89, .99]; v, f, uv, w, o = [], [], [], [], 0; F = grid_f(len(T_), sg + 1)
    for pts, r, bone, s0, id_ in PIPE:
        C = catmull(pts[::3], 60); t = np.linspace(0, 1, 60); G = unit3(np.gradient(C, axis=0)); u = np.zeros_like(C); u[0] = unit(np.cross(G[0], V(.3, .2, .9)))
        for i in range(1, 60): u[i] = unit(u[i - 1] - G[i] * (u[i - 1] @ G[i]))
        j = np.clip(T_ * 59, 0, 59).astype(int); q = np.cross(G[j], u[j]); lob = np.r_[np.interp(TO, [.80, 1.], [0, 1]), np.interp(TI, [.72, 1.], [0, 1])]; L_ = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); PT5 = np.where(np.arange(sg + 1) % 3 == 0, 1.25, -.62); wob = 1 + (.15 * lob)[:, None] * PT5[None]; ax = C[j] + G[j] * (T_ * 59 - j)[:, None] * L_ / 59; ax = ax - G[j] * (r * np.r_[np.zeros(7), .55, np.zeros(4)])[:, None]
        x = (ax[:, None] + (u[j][:, None] * np.cos(a)[None, :, None] + q[:, None] * np.sin(a)[None, :, None]) * (r * R_[:, None] * wob)[..., None] - G[j][:, None] * (r * .55 * lob[:, None] * (.5 - .5 * PT5)[None])[..., None]).reshape(-1, 3); g = F; z = x[g[3 * sg * 2 + 1]]; g = g if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - ax[3]) > 0 else g[:, ::-1]
        v.append(x); f.append(g + o); o += len(x); uv.append(np.c_[(np.tile(np.arange(sg + 1) / sg, len(T_)) * .94 + .03 + (id_ % 4)) / 4, np.repeat(vv, sg + 1) * .98 + .01]); ww = one(len(x), 'root') * 0
        for k, y in ({bone: 1.} if isinstance(bone, str) else bone).items(): ww[:, bi[k]] += y
        w.append(ww)
    v, f, uv = np.vstack(v), np.vstack(f), np.vstack(uv); Y, X_ = np.mgrid[0:1024, 0:1024] / 1023.; b4 = (X_ * 4) % 1; id4 = np.floor(X_ * 4).clip(0, 3); al_ = (b4 - .03) / .94 * TAU; n1_ = noise3(np.c_[(np.cos(al_) * 1.2 + 9 * id4).ravel(), (np.sin(al_) * 1.2).ravel(), Y.ravel() * 1.6], 2.2, 3).reshape(Y.shape) - .5; n2_ = noise3(np.c_[(np.cos(al_) * 7 + 9 * id4).ravel(), (np.sin(al_) * 7).ravel(), Y.ravel() * 4], 2.2, 3).reshape(Y.shape) - .5; ve = .5 + .5 * np.cos(5 * al_); fi = .5 + .5 * np.cos(20 * al_ + 5 * n1_)
    tt = Y / .66; k = np.clip(tt * 1.02 + .30 * n1_ + .16 * n2_ + .10 * (ve - .5) * tt, 0, 1); RR = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3); c = RR(['#1a1046', '#2a1a78', '#34329c', '#2a5fa0', '#1f9a86', '#5fcf3c', '#c4f64a'], k ** 1.25); c = c * (.74 + .20 * fi + .5 * n2_)[..., None]; e_ = c * (.05 + .34 * smooth(.62, 1., tt))[..., None]
    rim = np.exp(-((Y - .668) / .013) ** 2); c = mix(c, X('#f4ffc0'), .85 * rim); e_ = mix(e_, X('#d8ff70') * .42, rim); ins = smooth(.685, .705, Y); dp = (Y - .69) / .30; ci = RR(['#b8ef46', '#3f8a3a', '#1a3050', '#120a2a', '#0a0618'], dp * 2.1 + .20 * n1_ - .10 * (ve - .5)); ci = ci * (.8 + .3 * ve + .5 * n2_)[..., None]; c = mix(c, ci, ins); e_ = mix(e_, ci * (.30 * smooth(.45, .0, dp))[..., None], ins); im = lambda q: Image.fromarray((srgb(q.clip(0, 1)).clip(0, 1) * 255 + .5).astype(np.uint8)); print('pipes', len(PIPE), len(f), 'tris'); return dict(name='pipes', v=v, n=kit.normals(v, f), uv=uv, f=f, w=np.vstack(w), color=im(c), emit=im(e_), rough=.88, double=False)
HV, HF, HU, HW = [], [], [], []
def veil(C, wd, bone, sd, n=34, m=6):  # a breath of green mist that leaves the points of the plume: two thin ribbons that turn round each other
    C = catmull(C, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); U = unit3(np.cross(T, V(.2, .1, .97))); Q = np.cross(T, U); W_ = np.interp(t, np.linspace(0, 1, len(wd)), wd); x = np.linspace(-1, 1, m)
    for k in range(2):
        a = 2.4 * t + k * PI / 2 + sd; S_ = U * np.cos(a)[:, None] + Q * np.sin(a)[:, None]; N_ = np.cross(T, S_); v = (C[:, None] + S_[:, None] * (x[None] * W_[:, None])[..., None] + N_[:, None] * (.30 * W_[:, None] * np.cos(x * 2.4 + 6 * t[:, None] + sd))[..., None]).reshape(-1, 3); HF.append(np.array([z for i in range(n - 1) for j in range(m - 1) for z in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]) + sum(len(q) for q in HV)); HV.append(v); HU.append(np.c_[np.repeat(t, m) * .98 + .01, (np.tile(x * .48 + .5, n) + (int(sd * 7 + k) % 2)) / 2]); HW.append((bone, len(v)))
def haze(bn, bi, one, S):
    v, f, u = np.vstack(HV), np.vstack(HF), np.vstack(HU); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 15 + 3 * k) + .06 * np.sin(x * 37 + 1); n1 = noise3(np.c_[x.ravel() * 9 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(T_, T_); n2 = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(T_, T_)
    al = np.clip(np.sin(PI * np.clip(b_, 0, 1)) ** 1.3 * (.20 + 1.1 * smooth(.40, .72, .6 * n1 + .4 * n2)) * smooth(0, .14, x) * smooth(1., .45, x), 0, 1) * .62; c = ramp(['#8fe03a', '#c4f64a', '#e9ffa0', '#b8a0ff'], np.clip(x + .3 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='haze', v=v, n=kit.normals(v, f), uv=u, f=f, w=np.vstack([one(n_, w) for w, n_ in HW]), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * .22)), rough=.9, blend=True, double=True)
veil([scroll(V(.9)[0]) + E1 * .09, scroll(V(.9)[0]) + E1 * .24 + E2 * .05, scroll(V(.9)[0]) + E1 * .36 + E2 * .17, scroll(V(.9)[0]) + E1 * .40 + E2 * .34, scroll(V(.9)[0]) + E1 * .34 + E2 * .52], (.03, .07, .10, .09, .05), 'tail6', 2.6)
veil([scroll(V(9.)[0]), scroll(V(9.)[0]) + E3 * .10 + E2 * .05, scroll(V(9.)[0]) + E3 * .15 + E2 * .17 + E1 * .06, scroll(V(9.)[0]) + E3 * .16 + E2 * .33 + E1 * .16, scroll(V(9.)[0]) + E3 * .10 + E2 * .54 + E1 * .18], (.02, .05, .07, .07, .04), 'tail6', .9)
for s0, a0, L_, sd in ((.16, 20, .62, .3), (.34, -30, .70, 1.7), (.48, 28, .74, 3.1), (.62, -12, .70, 4.4), (.78, 26, .56, 5.2)):
    c_, T_, o_, d_ = side(s0); di = o_ * np.cos(rad(a0)) + d_ * np.sin(rad(a0)); veil([c_ + di * .16, c_ + di * (.16 + L_ * .35) + T_ * .16, c_ + di * (.16 + L_ * .62) + T_ * .20 + V(0, .06, 0), c_ + di * (.16 + L_ * .85) + T_ * .12 + V(0, .16, 0), c_ + di * (.16 + L_) + V(0, .30, 0)], (.05, .10, .12, .10, .05), max(TW(s0), key=TW(s0).get), sd)
for i, (p_, d_, s_) in enumerate(TIP):
    if i % 5 == 0: L_ = .20 + .05 * (i % 4); u_ = V(0, 1, 0); veil([p_ + d_ * .012, p_ + d_ * L_ * .35, p_ + d_ * L_ * .60 + u_ * L_ * .22, p_ + d_ * L_ * .68 + u_ * L_ * .62, p_ + d_ * L_ * .58 + u_ * L_ * 1.1], (.012, .034, .046, .040, .020), max(TW(min(s_ + .1, 1.)), key=TW(min(s_ + .1, 1.)).get), 1.3 * i, n=12, m=4)
print('points', len(TIP))
# ============================================================ three strings from the scroll to the white stripe on his back, and the waves of sound that run off them
SV, SF, SU, SW, nb_ = [], [], [], [], 0; COL = dict(string=(0, .30), ring=(.30, .76), ink=(.76, .90), spark=(.90, 1.))
def addm(v, f, col, a, t, w):
    global nb_
    x0, x1 = COL[col]; SV.append(v); SF.append(np.asarray(f) + nb_); SU.append(np.c_[x0 + (x1 - x0) * (.06 + .88 * a), .01 + .98 * t]); SW.append(w); nb_ += len(v)
def tube(P, r, col, w, seg=7, flat=1., up=None):
    n = len(P); t = np.linspace(0, 1, n); T = unit3(np.gradient(P, axis=0)); U = unit3(np.cross(T, np.broadcast_to(V(.3, .2, 1) if up is None else up, T.shape))); Q = np.cross(U, T); a = np.arange(seg + 1) / seg * TAU; r = np.broadcast_to(r, n); v = (P[:, None] + (U[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None] * flat) * r[:, None, None]).reshape(-1, 3); addm(v, grid_f(n, seg + 1), col, np.tile(np.arange(seg + 1) / seg, n), np.repeat(t, seg + 1), w if isinstance(w, str) else [(k, np.repeat(q, seg + 1)) for k, q in w(t)])
STR = []
for i, (x_, z_, a_) in enumerate(((-.040, .185, 2.10), (.0, .085, 2.85), (.040, -.015, 3.60))):
    lo = K.hit(V(x_, .52, z_), V(0, 1, 0), .5)[0]; o = scroll(V(a_)[0]); hi = o + unit(o - CS) * .030; STR.append((lo, hi)); t = np.linspace(0, 1, 90); SD = unit(hi - lo); SY = unit(np.cross(E3, SD)); P = lo + (hi - lo) * t[:, None] + SY * (.0026 * np.sin(PI * t) ** .7 * np.sin(PI * (5 + i) * t + i))[:, None]
    P = np.vstack([catmull([K.hit(V(x_ * .9, .52, z_ + .13), V(0, 1, 0), .5)[0] - V(0, .010, 0), K.hit(V(x_, .52, z_ + .06), V(0, 1, 0), .5)[0] + V(0, .002, 0), P[0] + SD * .02], 12)[:-1], P[3:]])
s0, s1 = STR[1]; SD = unit(s1 - s0); slen = np.linalg.norm(s1 - s0); RC_ = s0 + SD * slen * .50
B('perch', 'root', [0, 0, 0]); RS = np.random.default_rng(21)
for i in range(15):  # pink sparks jump out of the hair
    a = rad(RS.uniform(-62, 40)); L_ = RS.uniform(.36, .60); o = h(RS.uniform(-.14, .14), .30, -.06) + V(RS.uniform(-.14, .14), np.cos(a), np.sin(a)) * L_; l = RS.uniform(.030, .062); d = unit(V(RS.uniform(-.5, .5), np.cos(a), np.sin(a))); u_ = unit(np.cross(d, V(1, .2, .3))); w_ = np.cross(d, u_); m = 5; an = np.arange(m + 1) / m * TAU; P = np.array([o - d * l] * (m + 1) + [o + (u_ * np.cos(k) + w_ * np.sin(k)) * l * .17 - d * l * .25 for k in an] + [o + d * l] * (m + 1)); addm(P, grid_f(3, m + 1), 'spark', np.tile(an / TAU, 3), np.repeat([.0, .5, 1.], m + 1), 'head')
def wave(bn, bi, one, S):  # each stamp runs out over the ground as a wave of fog: three are on their way, the fourth is just beginning
    c0 = STAMP; n, m = 28, 60; r = np.linspace(.05, .86, n); a = np.arange(m + 1) / m * TAU; R0, A0 = np.meshgrid(r, a, indexing='ij'); wob = 1 + .012 * np.cos(3 * A0 + 1) + .008 * np.cos(5 * A0 + R0 * 6); cr = lambda x: np.maximum.reduce([np.exp(-((x - q) / w_) ** 2) * k for q, w_, k in ((.17, .0130, 1.), (.34, .0125, .62), (.54, .0120, .34), (.75, .0115, .15))]); br = lambda x: np.maximum.reduce([np.exp(-((x - q) / .045) ** 2) * k for q, k in ((.17, 1.), (.34, .62), (.54, .34), (.75, .15))]); hh = .008 + .020 * br(R0) * (1 + .22 * np.cos(A0 * 5 + R0 * 9)); v = np.stack([c0[0] + R0 * wob * np.sin(A0), hh, c0[2] + R0 * wob * np.cos(A0) * .92], -1).reshape(-1, 3); f = grid_f(n, m + 1); z = v[f[200]]; f = f if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else f[:, ::-1]
    T_ = 768; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); rr = .05 + .81 * y; th = x * TAU; q = np.c_[(rr * np.sin(th)).ravel(), (rr * np.cos(th)).ravel(), np.zeros(T_ * T_)]; n1 = noise3(q, 8., 4).reshape(T_, T_); k = cr(rr + .035 * (n1 - .5)); al = np.clip(k * (.45 + .8 * smooth(.32, .62, n1)) + .30 * br(rr + .07 * (n1 - .5)) * smooth(.36, .68, n1), 0, .86) * smooth(.86, .74, rr) * smooth(.05, .10, rr); c = ramp(['#2c8a4a', '#6fcc2e', '#c4f64a', '#f6ffb4'], np.clip(.25 + .75 * k * (.6 + .7 * n1), 0, 1).ravel()).reshape(T_, T_, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='haze2', v=v, n=kit.normals(v, f), uv=np.c_[np.tile(np.arange(m + 1) / m, n), np.repeat(np.linspace(0, 1, n), m + 1)], f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.30 * k)[..., None])), rough=.9, blend=True, double=True)
WV = []
for i, (u, R0, w_) in enumerate(((.86, .110, .046), (.56, .185, .062), (.20, .275, .078))): B(f'ring{i}', 'tail4' if i < 2 else 'spine', s0 + SD * slen * u); WV.append((s0 + SD * slen * u, R0, w_, f'ring{i}', 1. - .20 * i))
def sound(bn, bi, one, S):  # each wave: one bright thin crest, a breath of colour on both sides, and it swings along the string as a sound does
    u_ = unit(np.cross(V(0, 1, .01), SD)); q_ = np.cross(SD, u_); n, m = 90, 7; v, f, uv, w = [], [], [], []; A, X_ = np.meshgrid(np.linspace(0, TAU, n), np.linspace(-1, 1, m), indexing='ij')
    for i, (c0, R0, w_, bone, k) in enumerate(WV): R_ = R0 * (1 + .03 * np.sin(2 * A + i)) + w_ * X_; h_ = R0 * .05 * np.cos(2 * A + 1.3 * i) - .45 * w_ * X_ ** 2; f.append(grid_f(n, m) + n * m * i); v.append((c0 + u_ * (R_ * np.cos(A))[..., None] + q_ * (R_ * np.sin(A))[..., None] + SD * h_[..., None]).reshape(-1, 3)); uv.append(np.c_[A.ravel() / TAU, (X_.ravel() * .47 + .5 + i) / 3]); w.append(one(n * m, bone))
    y, x = np.mgrid[0:768, 0:1024]; y = y / 767 * 3; x = x / 1023.; i_ = np.clip(np.floor(y), 0, 2); d = (y - i_ - .5) * 2; a = x * TAU; q = np.c_[(np.cos(a) * 1.7 + 9 * i_).ravel(), (np.sin(a) * 1.7).ravel(), d.ravel() * .5]; n1 = noise3(q, 2.4, 3).reshape(x.shape); d2 = d + .16 * (n1 - .5); k = 1. - .20 * i_
    al = np.exp(-(d2 / .11) ** 2) * (.55 + .5 * smooth(.30, .60, n1)) + .50 * np.exp(-((d2 - .16) / .42) ** 2) * smooth(.24, .62, n1); al = np.clip(al * smooth(1., .72, np.abs(d)) * k, 0, .95); hue = np.clip(.5 + .5 * np.sin(2 * a + 1.4 * i_ + 2.2 * (n1 - .5)), 0, 1); c = ramp(['#8dff3c', '#d6ff66', '#f4ffc8', '#e79cff', '#a45cff'], (hue * .85 + .10 * np.abs(d)).clip(0, 1).ravel()).reshape(*x.shape, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8); v, f = np.vstack(v), np.vstack(f)
    return dict(name='hazesound', v=v, n=kit.normals(v, f), uv=np.vstack(uv), f=f, w=np.vstack(w), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * .42)), rough=.9, blend=True, double=True)
def strings(bn, bi, one, S):
    v, f, u = np.vstack(SV), np.vstack(SF), np.vstack(SU); w = []
    for a, q in zip(SV, SW):
        if isinstance(q, str): w.append(one(len(a), q)); continue
        z = np.zeros((len(a), len(bn)), np.float32)
        for k, x in q: z[:, bi[k]] += x
        w.append(z / z.sum(1, keepdims=True))
    y, x = np.mgrid[0:512, 0:512] / 511.; c = np.zeros((512, 512, 3)); e_ = c.copy(); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(512, 512, 3); L = x < .30; g = R(['#ffffff', '#f8fff0', '#ecffc0', '#c8ff5a'], y); c[L] = g[L]; e_[L] = (g * .34)[L]
    a = (x - .30) / .46 * TAU; L = (x >= .30) & (x < .76); g = R(['#2f9a3c', '#78ca2a', '#c4f64a', '#f2ffb4'], .46 + .22 * np.cos(y * TAU * 5 + a * 2.) + .26 * np.cos(a - 1.0)); c[L] = g[L]; e_[L] = (g * .22)[L]; L = x >= .76; c[L] = X('#ecffa8') * .85; e_[L] = X('#dcff6a') * .40; L = x >= .90; g = R(['#ff3a9a', '#ff9ad0', '#ff3a9a'], y); c[L] = g[L]; e_[L] = (g * .32)[L]
    im = lambda q: Image.fromarray((srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)); print('strings', len(f)); return dict(name='strings', v=v, n=kit.normals(v, f), uv=u, f=f, w=np.vstack(w), color=im(c), emit=im(e_), rough=.55, double=True)
from eyes import alive; _ep = hero.eye_paint
GAZE = V(.20, .02, 2.40)  # the point that he looks at, seen from the middle of his face: a little to our side
def aim_eye(q):  # where the pupil sits on the drawing of this eye, so that both eyes look at the same point
    c_ = ECW * V(q, 1, 1); d = unit(K.hc + GAZE - c_) * V(q, 1, 1); e0 = _d; r_ = ECW + d * ERW - e0['o']; return float(r_ @ e0['u'] / e0['z']), float(r_ @ e0['v'] / e0['z']), float(np.clip(d @ -e0['d'] if d @ e0['d'] < 0 else d @ e0['d'], .55, 1.))
SIDE = [1]; IR = .60
def eye_paint(x, y, shape, **k):  # ripples run out from the pupil like rings on a drum skin
    ix, iy, asp = aim_eye(SIDE[0]); ir = IR; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .10}); a_ = c[..., 3]; ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); X_, Y_ = (x - ix) / ir / asp, (y - iy) / ir; r = np.hypot(X_, Y_); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
    g = R(['#fbffc0', '#dcff52', '#9fe62a', '#2f9a4a', '#143a4a'], (r - .36) / .66); rp = .5 + .5 * np.cos((r - .42) * TAU / .19); g = g * (1 - .26 * rp ** 2 * smooth(.40, .48, r) * smooth(1., .85, r))[..., None]; g = mix(g, X('#120d26'), smooth(.42, .37, r)); g = mix(g, X('#4a2aa0'), .42 * smooth(.40, .08, np.hypot(X_ - .05, Y_ + .20)) * smooth(.40, .30, r)); wt_ = mix(X('#241a4c'), X('#0c0818'), smooth(1.0, 1.7, r)); wt_ = mix(wt_, X('#5a8a2a'), .30 * smooth(.60, .72, noise3(np.c_[(X_ * 5).ravel(), (Y_ * 16).ravel(), 0 * X_.ravel()], 1., 3).reshape(X_.shape)) * smooth(1.9, 1.1, r)); g = mix(g, wt_, smooth(1.0, 1.07, r)); 
    em = g * .20; return alive(np.dstack([mix(c[..., :3], g, ins), a_]), em * ins[..., None], x, y, iris=(ix, iy, ir), pupil=(.37, .37), aspect=asp, light=(-.30 * SIDE[0], .24), calm=.35, fibre=.8, edge=.10)
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):  # one drawing for each eye, because the eyes of a face that looks at something are not mirror pictures
    SIDE[0] = 1; p = _ey(iris, one, S); SIDE[0] = -1; o = _ey(iris, one, S); v = p['v']; L = v[:, 0] < 0; c_ = ECW * np.where(L[:, None], [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW * lerp(.86, 1., smooth(.12, .34, d[:, 2])) + .0022)[:, None]; p['rough'] = .85  # the far corner sinks in, so that it never comes out at the temple
    for k in ('color', 'emit'): a, b_ = np.asarray(p[k]), np.asarray(o[k]); p[k] = Image.fromarray(np.vstack([a, b_]))
    u = np.array(p['uv'], float); u[:, 1] = u[:, 1] / 2 + .5 * L; p['uv'] = u; return p
K._eyes = _eyes
K.extra = [strings, pipes, gas, haze, sound]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:4] == 'haze': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: the third stamp is down, the fourth is in the air
par = {q[0]: q[1] for q in b.bones}; at = {q[0]: q[2] for q in b.bones}
def Rm(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_ = np.linalg.norm(v); w = a @ c; k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + k + k @ k * ((1 - w) / max(s_ * s_, 1e-12))
def world(n):
    ch = []
    while n: ch.append(n); n = par[n]
    R, p = np.eye(3), None
    for m in ch[::-1]: p = at[m] if p is None else p + R @ (at[m] - at[pm]); R = Rm(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return R, p
def plant(leg, sd, dz=0., dx=0., up=0., tip=0.):
    m = V(1 if sd == 'R' else -1, 1, 1); J = (K.fr if leg == 'f' else K.bk); A0, B0, C0 = [q * m for q in J[:3]]; toe = V(J[3][0], .0, J[3][2] + .08) * m; F = Rm(tip, 0, 0); W = toe + F @ (C0 - toe) + V(dx, up, dz); Rp, _ = world('chest' if leg == 'f' else 'hips'); S0 = world(leg + 'a' + sd)[1]; la, lb = np.linalg.norm(B0 - A0), np.linalg.norm(C0 - B0); v = W - S0; d = min(np.linalg.norm(v), (la + lb) * .995); v = unit(v); ca = (la * la + d * d - lb * lb) / (2 * la * d); pole = Rp @ (B0 - A0); pole = unit(pole - v * (pole @ v)); E_ = S0 + v * la * ca + pole * la * np.sqrt(max(0, 1 - ca * ca)); Ra = turn(Rp @ (B0 - A0), E_ - S0); K.pose[leg + 'a' + sd] = eul(Ra); R1 = Ra @ Rp; Rb = turn(R1 @ (C0 - B0), S0 + v * d - E_); K.pose[leg + 'b' + sd] = eul(Rb); K.pose[leg + 'c' + sd] = eul(F @ (Rb @ R1).T)
K.pose = dict(spine=[-.03, 0, 0], chest=[-.05, .06, 0], neck=[-.04, .14, 0], head=[.04, .22, .10], jaw=[.045, 0, 0])
plant('f', 'R', .12, .0, .19, .62); plant('f', 'L', -.03, .0); plant('b', 'R', -.05, .01); plant('b', 'L', .10, -.01)
STAMP = world('fcL')[1] * V(1, 0, 1) + V(0, 0, .06)
from wonder import wonder
wonder(K, trace='mist', power=tuple(float(x) for x in RC_), reach=.34, colors=['#2b1f78', '#78d23a', '#eaffa4'])  # the locks of the plume burn out into smoke; green mist stays where it walked
K.save(res=.0068, tris=21000, head_tex=2.3)
