"""POISON 4. WHIFFRIOT, the One-Note Wonder. One idea: everybody ran from its concert, so its own echo, made of smoke, has become the listener that stays for the second song.
Real life behind it: a skunk lifts its tail like a flag and stamps its front feet before it sprays; the white stripe is the warning that everybody can read. That is why it is poison.
The magic, in the body itself: in front it is ink violet fur, from the ribs back it is rolling lime smoke. The white stripe does not stop where the fur stops. It splits into three glowing strings, and each stamp plucks them.
They run up through the tail to the listener. It is his own echo: a giant skunk of smoke, all ears, with the same blaze and the same hair, its eyes shut to slits of light. The strings end in a core of light that it holds in its two paws.
Face: a wedge with a white blaze that shoots up into the hair, heavy violet stage lids, lime eyes with ripples like a drum skin, three arcs of sound on each cheek (three strings again), a pink nose.
Ring: one smoke ring, threaded on the strings. Motif: three lines and a ring. Colour 50 ink violet, 35 lime smoke, 10 white, 5 hot pink.
Power: the three strings in the tail, each stamp turns the smoke into one big sound: waves of green fog run over the ground, smoke rings fly off, pink sparks jump out of the hair, The Second Song."""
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
K.tail = [V(0, .690, -.490), V(0, .740, -.640), V(0, .880, -.780), V(0, 1.060, -.840), V(0, 1.250, -.820), V(0, 1.400, -.740), V(0, 1.460, -.600), V(0, 1.640, -.480)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .58, -.30]); B('spine', 'hips', [0, .60, -.02]); B('chest', 'spine', [0, .55, .26]); B('neck', 'chest', K.nk[0]); B('head', 'neck', hc + V(0, -.10, -.16) * H); B('jaw', 'head', hc + V(0, -.10, .02) * H); p_ = 'hips'
for i in range(7): p_ = B(f'tail{i}', p_, K.tail[i])
b.ell('chest', [0, .510, .27], [.195, .215, .235], .10, rot(-8)); b.ell('spine', [0, .545, -.01], [.205, .205, .28], .14); b.ell('hips', [0, .585, -.275], [.170, .180, .215], .12); b.ell('chest', [0, .44, .40], [.125, .135, .110], .08)
b.chain(['chest', 'neck', 'neck'], [V(0, .54, .30), V(0, .61, .46), V(0, .70, .62), hc + V(0, -.04, -.10) * H], (.185, .165, .150, .140), .10)
b.chain([f'tail{i}' for i in range(2)], K.tail[:3], (.092, .092, .060), .06); b.cap('hips', [0, .635, -.36], K.tail[0], .12, .085, .10)
K.fr = f_ = [V(.130, .47, .305), V(.196, .315, .215), V(.176, .130, .300), V(.180, .040, .335)]; K.bk = r_ = [V(.115, .50, -.245), V(.222, .320, -.125), V(.196, .115, -.340), V(.200, .040, -.270)]
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for n, J, par_ in (('f', f_, 'chest'), ('b', r_, 'hips')): B(n + 'a' + c, par_, J[0] * m); B(n + 'b' + c, n + 'a' + c, J[1] * m); B(n + 'c' + c, n + 'b' + c, J[2] * m)
E = lambda bn, c, r, k, R=None: b.ell(bn, c, list(r), k, R)
b.cap('faR', f_[0], f_[1], .088, .070, .06); E('faR', lerp(f_[0], f_[1], .45) + V(.016, 0, .012), (.074, .120, .098), .05, rot(-24)); b.cap('fbR', f_[1], f_[2], .066, .046, .04); E('fbR', lerp(f_[1], f_[2], .28) + V(.004, 0, -.006), (.066, .098, .074), .04, rot(20))
b.cap('baR', r_[0], r_[1], .080, .055, .06); b.cap('bbR', r_[1], r_[2], .050, .036, .04); E('bcR', r_[2] + V(0, -.012, -.008), (.036, .044, .040), .03)
K.foot('fcR', f_[2], f_[3], 1.05); n_ = len(K.claws); K.foot('bcR', r_[2], r_[3], .92, front=False); K.claws = K.claws[:n_]  # the hind feet are smoke: no claws
# ============================================================ head: a soft wedge with a round nose, two big round eyes, a jaw that likes to talk
Z = .385; K.nz = Z; c, e = K._c, K._e; h = K.h
e('head', (0, .045, -.045), (.205, .190, .220), .07); e('head', (0, .062, .110), (.125, .082, .150), .08); e('head', (.128, -.064, .030), (.092, .100, .125), .07)
b.slab('head', h(0, .006, .15), h(0, -.040, Z - .060), .094 * H, .050 * H, V(0, 1, .10), .92, .07 * H); e('head', (.034, -.070, Z - .085), (.042, .037, .064), .03); e('head', (0, -.022, Z - .012), (.034, .026, .032), .018)
e('jaw', (0, -.145, .12), (.092, .050, .140), .055); c('jaw', (0, -.145, .18), (0, -.120, Z - .105), .048, .034, .04)
EC, ER = V(.108, .034, .186), .092; e('head', tuple(EC), (ER, ER, ER), .028)
b.cut('head', h(.019, -.024, Z + .018), V(.0070, .0060, .012) * H, .006 * H, rot(0, 26, 20)); b.cut('head', h(0, -.054, Z + .016), V(.0024, .020, .010) * H, .004 * H)
K.mouth(-.108, .150, Z - .02, .0080, .125, 1., -.060)
EYES['ripple'] = [(-1.08, -.30), (-.82, .12), (-.38, .40), (.14, .50), (.62, .42), (1.10, .10), (.98, -.26), (.66, -.56), (.12, -.70), (-.44, -.66), (-.86, -.52)]
K.look('ripple', at=(.150, .036, .266), look=(.46, .06, .88), size=.098, top='#4f9a06', low='#dcff52', tilt=6, slit=.5, tall=.5, iris=(-.06, -.10, .80), glow=.30, lid=0, lash='#071416', pupil='#06120e')
_d = K.dec[-1]; _D = b.arrays(); _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1; ECW, ERW = h(*EC), ER * H
def lidrow(pts, up, r, out, n=17, k=.010):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.45 + .55 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
    return q_
LID = np.vstack([lidrow(_S[:_i], .01, .0160, .004, k=.006), lidrow(_S[:_i] * V(1.0, 1.05), .20, .0120, -.006, k=.03)]); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.02, .0110, .0025, k=.026)
K.freeze()
for q in ('ink', 'edge', 'wht2', 'hair', 'earin', 'earout', 'stud', 'claw', 'fang', 'stud2', 'tongue'): K.pal(q, ['#2a2634', '#4a445c'])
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
for i, (t, L_, a0, pal, w_) in enumerate(((.47, .23, .20, 'edge', .046), (.39, .25, .26, 'edge', .048), (.29, .27, .50, 'ink', .050), (.18, .26, .50, 'ink', .050), (.08, .23, .62, 'ink', .048))):
    m = 12 - i // 2; an = np.linspace(a0, np.pi, m) if i % 2 == 0 else np.linspace(a0, np.pi, m)[:-1] + (np.pi - a0) / (m - 1) / 2
    for a in an: p, T, n = K.aim(BL, t, a, .5); s_ = np.sin(a); lo = smooth(1.5, 3., a); eg = pal == 'edge'; lk(p, n, V(np.sign(p[0] + 1e-9) * .10 * s_, (.05 if eg else -.55) - .4 * lo, -.95 if eg else -.75 + .45 * lo), L_ * RG.uniform(.85, 1.15) * (1 + (-.25 if eg else .12) * lo), w_, pal, 'spine' if t > .44 else bone_at(p[2]), .12 if eg else .10, V(.05 * s_, .42, -.9) if eg else V(.02 * s_, -.9, -.55), .15 if eg else .35, thick=.34)
for o, bn, L_ in ((f_[1] + V(0, .04, 0), 'faR', .19), (f_[1] + V(0, -.05, 0), 'fbR', .16)):
    for x in (0., .6, -.5): p, n = K.hit(o, V(x, 0, -1), .3); lk(p, n, V(.03 + .1 * x, -.10, -.9), L_ * (1 - .2 * abs(x)), .034, 'ink', bn, .12, V(.03, .30, -.8), .2, thick=.34)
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
def crest(p, n, ang, L_, w, sd, bone, x=0.): a = rad(ang); hair(p, V(x * 2.4, np.cos(a), np.sin(a)), sd, L_, w, bone=bone, flat=.44)
for i, (z, ang, L_, w, sd) in enumerate(((.105, 26, .30, .060, -.05), (.060, 8, .43, .074, .05), (.010, -9, .54, .084, -.04), (-.045, -25, .60, .088, .05), (-.100, -39, .60, .088, -.05), (-.150, -52, .54, .082, .04))): p, n = K.hit(h(0, .05, z), V(0, 1, 0), .4); crest(p, n, ang, L_ * H, w * H, sd, 'head')
for i, (z, x, ang, L_, w, sd) in enumerate(((.085, .040, 18, .20, .042, .22), (.035, -.044, 0, .28, .050, -.22), (-.020, .048, -17, .34, .054, .22), (-.075, -.048, -32, .36, .056, -.22), (-.130, .044, -47, .34, .052, .20))): p, n = K.hit(h(x, .05, z), V(x * .6, 1, 0), .4); crest(p, n, ang, L_ * H, w * H, sd, 'head', x)
for t, ang, L_, w, bn in ((.02, -58, .40, .078, 'neck'), (.12, -62, .33, .070, 'neck'), (.22, -66, .26, .060, 'chest'), (.31, -70, .20, .050, 'chest')): p, T, n = K.aim(BL, t, .0, .6); crest(p, n, ang, L_, w, .03, bn)
for x, z, L_ in ((.022, .165, .14), (.046, .125, .19), (.060, .070, .23), (.066, .010, .27), (.066, -.050, .30), (.062, -.110, .30), (.048, -.165, .28), (.0, .185, .11)): p, n = K.hit(h(x, .05, z), V(x * 1.2, 1, 0), .4); lk(p, n, V(-x * 1.2, .90, .30 - (.17 - z) * 3.4), L_ * H, .036, 'wht2', 'head', .10, V(x * 1.4, .95, .25 - (.17 - z) * 3.6), -.6, .010, thick=.40)
# ============================================================ ears: wide leaves that listen. One of them has a stud
def ear(base, tip, w, face, cup=.42, m=18, th=.26):
    a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = np.linspace(0, 1, m); W = np.interp(t, [0, .2], [.84, 1.]) * np.sqrt(np.clip(1 - np.clip((t - .30) / .70, 0, 1) ** 1.35, 0, 1)) * w * H; C = a + d * (t * Le)[:, None] - f * (.12 * Le * t * (1 - t) * 2)[:, None]; X_ = np.linspace(-1, 1, 9); v, tt, xx, fc = [], [], [], []
    for sd in (1, 0):
        for x in X_: dep = -cup * W * (1 - np.abs(x) ** 2.2) if sd else -(cup + th) * W * (1 - np.abs(x) ** 2.6); v.append(C + s_[None] * (W * x)[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(8):
            for j in range(m - 1): q, r = (sd * 9 + i) * m + j, (sd * 9 + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[8 * 4]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, 'head', True)); return C, W, f, s_
C_, W_, f_e, s2 = ear((.150, .112, -.050), (.285, .262, -.110), .084, (.36, .05, 1.))
for i, x, r in ((11, .66, .0175), (7, .86, .0100), (4, .92, .0085)): K.ball(C_[i] + s2 * W_[i] * x + f_e * W_[i] * (.20 - .42 * (1 - x ** 2.2)) + f_e * r * .35, r, 'stud' if i == 11 else 'stud2', 'head', mirror=False)
grow(); K.claw(.72)
for x, y, zz, L_ in ((.052, -.100, .262, .036),): p, n = K.hit(h(0, y + .004, zz - .02), V(1, 0, .55), .4); b0 = p - n * .008 + V(0, .006, 0); K.hard2([b0, b0 - V(0, L_ * H * .6, 0) + n * .003, b0 - V(0, L_ * H * 1.1, 0) - n * .001], [.0085, .0066, .0006], 'fang', 'head', n=9, seg=9)
K.ball(h(0, -.123, .205), .044 * H, 'tongue', 'jaw', mirror=False, sq=(.92, .42, 1.9), R=rot(-4))
# ============================================================ paint
BASE = ['#9a7cf4', '#6a4cc8', '#46329a', '#2e2266', '#221a48', '#18122f']  # ink violet, a little stage light on the front paws
RAMP = dict(ink=['#17112c', '#2a1f58', '#4a3896', '#9a86f0'], edge=['#1d1740', '#2c4a72', '#3aa84c', '#d2fb5a'], wht2=['#ffffff', '#ffe6f3', '#ff8cc8', '#ff3aa0'])
def hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .60); em = np.zeros((n, 3)); nm_ = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm_) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; q = nm_[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if q in RAMP:
            st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); g = ramp(RAMP[q], np.clip(T + .06 * (st_ - .5) + .05 * (ax_ - .4), 0, 1)); g = g * (.62 + .38 * smooth(.02, .34, T)[:, None]) * (1 - .14 * (1 - st_) * smooth(1., .6, T))[:, None]; c[z] = g; hm[z] = .0014 * st_; em[z] = g * ((.32 if q == 'edge' else .08) * smooth(.3, 1., T))[:, None]
        elif q == 'hair': s_ = .5 + .32 * np.cos(x1 * TAU * 3 + 2 * T) + .18 * np.cos(x1 * TAU * 7 + 4 * T); g = ramp(['#ffffff', '#fff4fa', '#ffc4e2', '#ff74bc', '#ff3aa0', '#ff2a8e'], np.clip(T * 1.02 + .07 * (s_ - .5), 0, 1)); g = g * (1 - .13 * s_ * smooth(1., .7, T))[:, None]; c[z] = g; em[z] = g * (.10 + .30 * smooth(.45, 1., T))[:, None]; hm[z] = -.0018 * s_; r[z] = .45
        elif q == 'earin': g = mix(X('#ff7dbb'), X('#5a1a4a'), smooth(.62, .05, 1 - ax_) * .5 + smooth(.55, .0, T) * .6); c[z] = mix(g, X('#2a1f58'), smooth(.86, .95, ax_)); em[z] = g * (.10 * smooth(.9, .6, ax_))[:, None]
        elif q == 'earout': c[z] = mix(X('#17112c'), X('#4a3896'), smooth(.2, 1., T))
        elif q == 'stud': c[z] = X('#ff4aa4'); em[z] = X('#ff4aa4') * .75; r[z] = .15
        elif q == 'stud2': c[z] = X('#f2fbff'); r[z] = .2
        elif q == 'tongue': c[z] = mix(X('#c8406e'), X('#ff7fae'), smooth(.4, .9, T)); r[z] = .4
        elif q == 'fang': c[z] = X('#fbf6ea'); r[z] = .3
        else: g = mix(X('#ff4aa4'), X('#ffd0ea'), smooth(.05, .9, T)); c[z] = g; em[z] = g * .18; r[z] = .30
    return c, hm, r, em
K._hard = hard
def staff(P):  # the white stripe: one on the neck, three on the shoulders
    z, a = BA(P); y0 = np.interp(z, [-.54, -.29, 0, .27, .45, .62, .80], [.64, .585, .545, .510, .60, .70, .76]); R_ = np.hypot(P[:, 0], np.clip(P[:, 1] - y0, .02, 1)); u = smooth(.40, .20, z); w = lerp(.030, .0095, u); d = np.minimum(a * R_, np.abs(a * R_ - .058 * u)); return w - d
nose = lambda q: smooth(.050, .045, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1], q[:, 2]] - V(0, -.018, Z + .008)) * V(1, 1.2, 1.0), axis=1))
SOLID = K.base[K.base[:, -1] > 0]
def skin1(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; hm = np.zeros(n); ro = np.full(n, .78); w1 = noise3(P, 4.2, 3) - .5; w2 = noise3(P * V(1, .6, 1) + 5, 11., 3) - .5; hd = smooth(-.34, -.24, q[:, 2]) * (P[:, 1] > .5)
    y = P[:, 1] + .08 * w1 + .04 * w2; t = np.interp(y, [.0, .06, .15, .28, .44, .70], [0, .12, .36, .58, .80, 1.]); c = ramp(BASE, t); em = c * (.02 + .12 * smooth(.35, .0, t))[:, None]
    fc = ramp(['#4a3896', '#33256a', '#221a48', '#18122f'], np.clip((q[:, 1] + .20 + .10 * w1) / .30, 0, 1)); c = mix(c, fc, hd); em = em * (1 - hd)[:, None]
    k = kit.fur(None, P, N, .03, None) if False else 0.; gr = noise3(P * V(1, 1, .35), 70., 2) - .5; c = c * (1 + .22 * gr * smooth(.1, .5, t))[:, None]; hm += .0010 * gr
    o = staff(P); ln = smooth(-.0012, .0012, o) * (P[:, 1] > .40) * (1 - hd); c = mix(c, X('#fbfff6'), ln); em = mix(em, X('#e8ffd8') * .30, ln); hm += .0030 * smooth(-.002, .004, o) * ln
    sm = smooth(.02, -.14, P[:, 2] + .10 * w1); c = mix(c, ramp(['#1a6b4c', '#123f4a', '#1c1a44'], np.clip((P[:, 1] - .1) / .6, 0, 1)), sm); em = em * (1 - sm)[:, None]
    # face: pearl blaze that opens into the hair, violet lids, a light muzzle, three arcs of sound on each cheek
    w = np.interp(q[:, 2], [-.30, -.12, .06, .20, .30, .37], [.118, .110, .070, .034, .018, .0]); bz = smooth(.006, -.006, Q[:, 0] - w) * (q[:, 1] > .0) * hd; c = mix(c, X('#f6fff8'), bz); em += X('#fff4ff') * (.06 * bz)[:, None]
    ld, _ = LT.query(A, workers=-1); lm = smooth(.030, .016, ld) * hd * (1 - bz); c = mix(c, mix(X('#7a3ce0'), X('#ff5fae'), smooth(.11, .21, Q[:, 0])), lm); mz = smooth(.02, -.05, q[:, 1]) * smooth(.20, .34, q[:, 2]) * hd; c = mix(c, X('#8a78d8'), .60 * mz)
    d_ = Q - V(.128, -.112, .200); rr = np.linalg.norm(d_ * V(1, 1, .85), axis=1); an = np.degrees(np.arctan2(d_[:, 1], -d_[:, 2])); arc = np.zeros(n)
    for R_, ww in ((.066, .0060), (.092, .0072), (.120, .0084)): arc = np.maximum(arc, smooth(1.15, .85, np.abs(rr - R_) / (ww * np.sqrt(np.clip(1 - ((an - 34) / 40) ** 2, 1e-4, 1)))) * (np.abs(an - 34) < 40))
    arc = arc * hd * (Q[:, 0] > .1); c = mix(c, X('#c8ff4a'), arc); em += X('#a4ea2b') * (.55 * arc)[:, None]; hm += .001 * arc
    a = nose(q); c = mix(c, X('#ff5fae'), a); hm = hm * (1 - a); ro = lerp(ro, .22, a); er = smooth(ERW * 1.30, ERW * 1.02, np.linalg.norm(A - ECW, axis=1)) * hd * (1 - lm); c = mix(c, X('#2a1f58'), .85 * er * (1 - bz))
    m = (q[:, 2] > .02) & (q[:, 2] < Z + .02) & (np.abs(P[:, 1] - K.my(P)) < .034 * H) & (np.linalg.norm((Q - V(.024, -.026, Z + .01)), axis=1) > .035)
    if m.any(): d = -field(SOLID, P[m]); w = smooth(.0035, .0075, d); g = ramp(['#7a2450', '#4a1434', '#1e0918'], np.clip(d / .05, 0, 1)); c[m] = mix(c[m], g, w); hm[m] *= 1 - w; ro[m] = lerp(ro[m], .4, w); em[m] *= (1 - w)[:, None]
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
# ============================================================ the smoke: hindquarters, tail and the listener are one cloud. Every billow knows the bone that it hangs on
SQ = np.random.default_rng(4); PF, PW = [], []; BN = [q[0] for q in b.bones]
def fib(n, ph): i = np.arange(n) + .5; y = 1 - 2 * i / n; r = np.sqrt(1 - y * y); a = i * 2.39996 + ph; return np.c_[r * np.cos(a), y, r * np.sin(a)]
def puff(c, r, bone, k=.40): PF.append((*c, r, r * k)); PW.append({bone: 1.} if isinstance(bone, str) else bone)
def billow(c, r, bone, n=9, ph=0., keep=None, sz=(.42, .54, .66), out=1.05):
    """A big round cloud with smaller ones that roll out of it."""
    c = np.asarray(c, float); puff(c, r * .94, bone)
    for d in fib(n, ph):
        if keep is None or keep(d): r2 = r * SQ.choice(sz); puff(c + d * (r * out - r2 * .62), r2, bone, .34)
def stream(pts, rr, bones, k=.55, step=.42):
    """A smooth flow of smoke along points. bones: one name, or one per point."""
    n = 120; C = catmull(pts, n); t = np.linspace(0, len(pts) - 1, n); R = np.maximum(PchipInterpolator(np.arange(len(pts)), rr)(t), .006); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q = 0.
    while q < s_[-1]: j = min(int(np.searchsorted(s_, q)), n - 1); i = min(int(t[j]), len(pts) - 2); u = t[j] - i; puff(C[j], R[j], bones if isinstance(bones, str) else ({bones[i]: 1.} if bones[i] == bones[i + 1] else {bones[i]: 1 - u, bones[i + 1]: u}), k); q += R[j] * step
def scroll(p, d, side, L_, r, bone, turns=1.25):
    """A tongue of smoke that leaves the cloud, thins out and rolls up at its end."""
    d = unit(V(*d)); m = unit(np.cross(d, V(*side))); e2 = np.cross(m, d); n = 46; t = np.linspace(0, 1, n); fi = TAU * turns * t ** 1.9; P = np.cumsum((d * np.cos(fi)[:, None] + e2 * np.sin(fi)[:, None]) * (L_ * 2.1 / n * (1 - .72 * t))[:, None], axis=0) + V(*p); R = r * (1 - .74 * t ** .8); q = 0
    for j in range(0, n, 2): puff(P[j], R[j], bone, .30 if j > 18 else .55)
CLD = []
for c, r, bn, n in (((0, .580, -.10), .185, 'spine', 11), ((0, .605, -.27), .215, 'hips', 12), ((0, .670, -.43), .170, 'hips', 9)): CLD.append((c, r, bn, n, r * 40, lambda d: d[2] < .45))
for q, S_ in ((1, 'R'), (-1, 'L')):
    Q3 = lambda *p: V(q, 1, 1) * V(*p); stream([Q3(.150, .470, -.24), Q3(.205, .330, -.165), Q3(.200, .200, -.250), Q3(.198, .105, -.325), Q3(.202, .055, -.270), Q3(.202, .046, -.190)], (.165, .120, .084, .066, .064, .050), ['ba' + S_, 'bb' + S_, 'bb' + S_, 'bc' + S_, 'bc' + S_, 'bc' + S_])
    for p, r, bn in ((Q3(.235, .470, -.180), .105, 'ba'), (Q3(.215, .420, -.340), .110, 'ba'), (Q3(.262, .330, -.225), .078, 'bb'), (Q3(.165, .048, -.205), .038, 'bc'), (Q3(.242, .046, -.210), .038, 'bc')): puff(p, r, bn + S_, .45)
    CLD.append((Q3(.205, .400, -.240), .130, 'ba' + S_, 9, q * 1.3, lambda d: True)); CLD.append((Q3(.205, .235, -.225), .082, 'bb' + S_, 8, q * 2.1, lambda d: True)); scroll(Q3(.205, .105, -.360), Q3(.15, .12, -1), (0, 1, 0), .15, .040, 'bc' + S_)
def cloud(c, r, bone, n, ph, keep=None, sz=(.46, .58, .70)):
    """A cumulus head: round billows of three sizes on a ball, and smaller ones on their shoulders."""
    c = np.asarray(c, float); puff(c, r * .90, bone, .26)
    for i, d in enumerate(fib(n, ph)):
        if keep is not None and not keep(d): continue
        r2 = r * sz[(i * 2) % 3]; q = c + d * (r * 1.10 - r2 * .55); puff(q, r2, bone, .24)
        if i % 2 == 0: d2 = unit(d + .9 * V(np.sin(i * 2.4), np.cos(i * 1.7) * .6 + .3, np.sin(i * 3.1 + 1))); puff(q + d2 * r2 * .72, r2 * .52, bone, .24)
for q in CLD: cloud(*q)
TW = lambda t: (lambda k: {f'tail{k}': 1 - t + k, f'tail{k + 1}': t - k})(min(int(t), 5)); TP = catmull(K.tail[:7], 121); at_ = lambda t: TP[int(t * 20)]
stream(K.tail[:5], (.135, .115, .130, .170, .190), [f'tail{i}' for i in range(5)], .3)
front = lambda d: d[2] < .42 or d[1] > .60
for t, r, n, ph in ((.55, .120, 6, .3), (1.6, .130, 6, 1.7), (2.7, .185, 7, 4.4), (3.7, .215, 8, 5.2)): cloud(at_(t), r, TW(t), n, ph, lambda d: d[2] < .55)
LC, LR = V(0, 1.500, -.480), .215; Fd = unit(V(.24, -.16, .96)); Ux = unit(np.cross(V(-.06, 1, 0), Fd)); Uy = np.cross(Fd, Ux); fdir = lambda az, el: (Fd * (np.cos(rad(el)) * np.cos(rad(az)))[..., None] + Ux * (np.cos(rad(el)) * np.sin(rad(az)))[..., None] + Uy * np.sin(rad(el))[..., None]); FD = lambda az, el: fdir(np.array(float(az)), np.array(float(el)))
cloud(V(0, 1.430, -.700), .235, 'tail5', 11, .8, lambda d: d[2] < .35 and d[1] > -.75); puff(LC, LR, 'tail6', .3)
U3 = lambda x, y, z: LC + Ux * x + Uy * y + Fd * z; BOWL = []
stream([U3(0, -.02, .10), U3(0, -.055, .20), U3(0, -.085, .285), U3(0, -.095, .335)], (.150, .108, .070, .046), 'tail6', .45, .25)  # a long soft muzzle
for q in (1, -1):
    puff(U3(.120 * q, .075, .115), .078, 'tail6', .5); puff(U3(.115 * q, -.085, .110), .085, 'tail6', .5)
    for a_, L_, r_ in ((-.04, .30, .070), (-.13, .26, .060)): stream([U3(.150 * q, a_, .04), U3(.235 * q, a_ - .03, -.04), U3(.300 * q, a_ - .03, -.15), U3(.335 * q, a_ + .02, -.26)], (r_ * 1.2, r_, r_ * .62, .010), 'tail6', .3, .3)  # the cheeks blow back in two tongues
    ear_ = [U3(.095 * q, .110, -.020), U3(.200 * q, .215, -.030), U3(.315 * q, .315, -.080), U3(.420 * q, .375, -.180), U3(.505 * q, .385, -.310), U3(.570 * q, .440, -.430), U3(.585 * q, .520, -.500)]; stream(ear_, (.085, .128, .142, .104, .056, .030, .008), 'tail6', .35, .25)  # ears as wide as the whole song: bowls in front, behind they run out into smoke
    C = catmull(ear_, 220)[14:128]; BOWL += [(*(c_ + unit(Fd * 1. + Ux * .10 * q) * .098), r_) for c_, r_ in zip(C, np.interp(np.linspace(0, 1, len(C)), [0, .15, .5, .85, 1], [.020, .066, .104, .064, .018]))]
for (z0, y1, z1, r) in ((.110, .340, .080, .046), (.040, .440, -.060, .056), (-.040, .470, -.220, .060), (-.120, .410, -.370, .056)): stream([U3(0, .165, z0), U3(0, .165 + (y1 - .165) * .45, lerp(z0, z1, .28)), U3(0, .165 + (y1 - .165) * .82, lerp(z0, z1, .68)), U3(0, y1, z1)], (r * 1.15, r, r * .55, .010), 'tail6', .28, .30)  # its hair stands up like that of the musician
BOWL = np.array(BOWL)
for p, d, L_, r, side, bn in (((.06, 1.735, -.74), (.35, .80, -.75), .34, .072, (0, -.3, -1), 'tail5'), ((-.10, 1.62, -.90), (-.30, .55, -1), .32, .066, (0, -1, -.2), 'tail5')): scroll(V(*p), d, side, L_, r, bn, 1.35)
CORE = LC + Uy * -.285 + Fd * .200
for q in (1, -1):  # two soft paws round the light
    Q4 = lambda x, y, z: CORE + Ux * x * q + Uy * y + Fd * z; stream([Q4(.250, -.020, -.300), Q4(.250, -.085, -.140), Q4(.165, -.085, -.020), Q4(.110, -.040, .015)], (.105, .080, .062, .054), ['tail5', 'tail6', 'tail6', 'tail6'], .35)
    for y0, z0, r in ((.032, .020, .030), (-.012, .050, .032), (-.062, .045, .030)): puff(Q4(.085, y0, z0), r, 'tail6', .16)
for t, side, L_, r in ((.9, 1, .30, .070), (1.5, -1, .34, .075), (2.2, 1, .38, .080), (2.9, -1, .40, .085), (3.6, 1, .42, .085), (4.3, -1, .40, .080)): p_ = at_(t); scroll(p_ + V(.12 * side, .02, -.06), V(.75 * side, .75, -.55), (0, .3, 1 * side), L_, r, max(TW(t), key=TW(t).get), 1.05)  # tongues that leave the column on both sides, one after the other, like a slow beat
PF = np.array(PF); PWM = np.zeros((len(PF), len(BN) + 1), np.float32)
for i, q in enumerate(PW):
    for k, x in q.items(): PWM[i, BN.index(k)] += x
PBIG = PF[PF[:, 3] > .070]
def warp(P, a=.034): return P + (a * (.15 + .85 * smooth(.16, .36, np.linalg.norm(P - LC - Fd * .06, axis=1))) * smooth(.0, .12, P[:, 1]))[:, None] * (np.stack([noise3(P + k, 4.6, 2) for k in (3., 17., 31.)], 1) - .5) * 2
EAR_ = cKDTree(BOWL[:, :3])
def calm(P): return np.minimum(smooth(.24, .36, np.linalg.norm(P - LC - Fd * .16 + Uy * .08, axis=1)), lerp(.25, 1., smooth(.10, .20, EAR_.query(P, workers=-1)[0])))  # no billows on the face and on the hands
def gasf(P):  # rolling smoke: folds of two sizes on top of the big billows
    r = np.abs(noise3(P + 7., 5.5, 1) - .5) * 2; k = calm(P) * smooth(.0, .10, P[:, 1]); f = _puffs(warp(P), PF)[:, 0] + (.007 - .022 * r) * k; z = np.where(np.linalg.norm(P - LC, axis=1) < .75)[0]
    if len(z): d, j = EAR_.query(P[z], k=12, workers=-1); bw = (d - BOWL[j, 3]).min(1); a = f[z]; e_ = np.clip(.5 + .5 * (a + bw) / .018, 0, 1); f[z] = lerp(-bw, a, e_) + .018 * e_ * (1 - e_)  # the bowls of the ears
    return np.maximum(f, .002 - P[:, 1])
def onface(az, el, lift=.0):  # a point on the skin of the listener, seen from the middle of its head
    d = fdir(np.asarray(az, float), np.asarray(el, float)); r = np.linspace(.42, .12, 141); f = gasf((LC + d[:, None] * r[None, :, None]).reshape(-1, 3)).reshape(len(d), -1); j = np.argmax(f < 0, 1); return LC + d * (gaussian_filter(r[j], 1.0, mode='nearest') + lift)[:, None], d
def mesh_of(fn, C, res, tris, pad):
    from skimage.measure import marching_cubes
    lo, hi = (C[:, :3] - C[:, 3:4]).min(0) - pad, (C[:, :3] + C[:, 3:4]).max(0) + pad; n = np.ceil((hi - lo) / res).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); o = fn(g).reshape(n); o[[0, -1]] = 1; o[:, [0, -1]] = 1; o[:, :, [0, -1]] = 1; v, f, _, _ = marching_cubes(o, 0.); v = v * res + lo; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=4); v = v.astype(float); a, b_, c_ = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    if np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum() < 0: f = f[:, ::-1]
    return v, f.astype(np.int64)
def wt(P, bi):
    W = np.zeros((len(P), len(bi)), np.float32); d = np.sqrt(np.maximum(((P ** 2).sum(1)[:, None] + (PF[:, :3] ** 2).sum(1)[None] - 2 * P @ PF[:, :3].T), 0)) - PF[:, 3]; a = np.exp(-(d - d.min(1, keepdims=True)) / .030); a /= a.sum(1, keepdims=True); w = a @ PWM
    for i, q in enumerate(BN): W[:, bi[q]] = w[:, i]
    return W
NOSE_ = U3(0, -.075, .378); GR = ['#2b2474', '#2a5a96', '#2a9a78', '#78d23a', '#b8ee4e', '#eaffa4']
def gaspaint(P, N):  # lit from inside: violet where it leaves the fur and on the undersides, acid lime on the billows. Thin veils drift through it, so that it is smoke and not clay
    o = np.zeros(len(P))
    for dd in (.03, .07): o += (1 - np.clip(gasf(P + N * dd) / dd, 0, 1)) / 2
    w = noise3(P, 2.6, 2) - .5; wp = P * V(1, .42, 1) + .16 * np.stack([noise3(P + k, 5., 2) for k in (1., 9., 23.)], 1); st_ = noise3(wp, 11., 4); vl = np.abs(noise3(wp + 5, 7., 3) - .5) * 2; q = P - LC; ql = np.linalg.norm(q, axis=1); lc = np.stack([q @ Ux, q @ Uy, q @ Fd], 1); X1 = np.abs(lc[:, 0]); hd = smooth(.02, .10, lc[:, 2]) * (np.linalg.norm(q - Fd * .16, axis=1) < .33) * smooth(-.20, -.15, lc[:, 1])
    up = np.interp(P[:, 1], [0, .10, .35, .70, 1.0, 1.35, 1.7], [.56, .46, .34, .33, .42, .52, .60]) - .24 * smooth(-.22, .04, P[:, 2]) * (P[:, 1] < 1.)
    x = np.clip(up + .10 * N[:, 1] + .22 * smooth(.35, 1., o) + .20 * w + (.42 * (st_ - .5) + .10 * smooth(.16, .0, vl)) * (1 - .6 * hd), .02, 1); x = lerp(x, .56 + .10 * N[:, 1] + .12 * (st_ - .5), .75 * hd); c = ramp(GR, x)
    ms = np.exp(-(((X1 - .100 - .25 * np.clip(lc[:, 1] - .02, 0, 1)) / .072) ** 2 + ((lc[:, 1] - .030) / .062) ** 2)) * hd; c = mix(c, X('#1b4f5c'), np.clip(1.15 * ms, 0, .88)); e_ = .20 + .34 * smooth(.45, 1., x); e_ = e_ * (1 - .75 * np.clip(ms * 1.1, 0, 1))
    bw = np.interp(lc[:, 1], [-.12, -.05, .06, .20], [.010, .016, .034, .058]); bz = smooth(bw + .010, bw - .004, X1) * smooth(.0, .05, lc[:, 2]) * smooth(.34, .20, lc[:, 1]) * smooth(-.10, -.04, lc[:, 1]) * (ql < .5); c = mix(c, X('#f0ffc8'), .90 * bz); e_ = lerp(e_, .30, bz)
    d, j = EAR_.query(P, k=24, workers=-1); k = smooth(1.10, .97, (d / BOWL[j, 3]).min(1)); bc, br = BOWL[j, :3].mean(1), BOWL[j, 3].mean(1); dp = smooth(.0, .9, -((P - bc) @ Fd) / br); c = mix(c, ramp(['#dcff72', '#5fd070', '#2c7f8c', '#5a4cc4'], dp + .2 * (st_ - .5)), k); e_ = lerp(e_, .24 - .08 * dp, k)
    k = smooth(.22, .42, lc[:, 1]) * smooth(.080, .055, X1) * (ql < .66); c = mix(c, X('#ff62b0'), .85 * k); k = smooth(1.12, .88, np.linalg.norm((P - NOSE_) / V(.036, .030, .036), axis=1)); c = mix(c, X('#ff5fa8'), k)
    k = np.exp(-(np.linalg.norm(P - CORE, axis=1) / .15) ** 2); c = mix(c, X('#f4ffb8'), .75 * k); e_ = e_ + .35 * k; return c * .74, c * e_[:, None]
def baked(v, f, S, fn, name, bi, **k):
    n = kit.normals(v, f); mi, f2, uv = kit.unwrap(v, f, n, S); v, n = v[mi], n[mi]; O, MK = kit.raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), unit3(O[m][:, 3:6].astype(float)); r = fn(P, N)
    def im(a): z = np.zeros((S, S, a.shape[1])); z[m] = a; return kit.bleed(z, MK) if a.shape[1] == 3 else np.dstack([kit.bleed(np.repeat(z, 3, 2), MK)[..., :1]])
    pic = lambda a: Image.fromarray((srgb(im(a)).clip(0, 1) * 255 + .5).astype(np.uint8)); col = pic(r[0])
    if len(r) > 2: col = Image.fromarray(np.dstack([np.asarray(col), (im(r[2][:, None])[..., 0].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
    print(name, len(f), 'tris'); return dict(name=name, v=v, n=n, uv=uv, f=f2, w=wt(v, bi), color=col, emit=pic(r[1]), rough=.95, **k)
def gas(bn, bi, one, S): return baked(*mesh_of(gasf, PF, .013 if os.environ.get('LOOK') else .0095, 34000, .06), 1024 if os.environ.get('LOOK') else 1536, gaspaint, 'gas', bi)
def hazepaint(P, N): w = noise3(P * V(1, .55, 1) + 9, 5.0, 3); a = smooth(.42, .68, w) * .44; c = mix(np.tile(X('#b8f04a'), (len(P), 1)), X('#f2ffc0'), smooth(.55, .7, w)); return c, c * .10, a * smooth(.30, .44, np.linalg.norm(P - LC - Fd * .20, axis=1)) * smooth(-.10, -.30, P[:, 2]) * smooth(.06, .20, P[:, 1])
def haze(bn, bi, one, S): return baked(*mesh_of(lambda g: np.maximum(gasf(g) - .016 - .075 * noise3(g + 3, 5., 2), .006 - g[:, 1]), PF, .020, 6000, .12), 768, hazepaint, 'haze', bi, blend=True, double=True)
# ============================================================ three strings from the white stripe to the heart, the ring that is threaded on them, and the face of the listener in three soft strokes
SV, SF, SU, SW, nb_ = [], [], [], [], 0; COL = dict(string=(0, .30), ring=(.30, .76), ink=(.76, .90), spark=(.90, 1.))
def addm(v, f, col, a, t, w):
    global nb_
    x0, x1 = COL[col]; SV.append(v); SF.append(np.asarray(f) + nb_); SU.append(np.c_[x0 + (x1 - x0) * (.06 + .88 * a), .01 + .98 * t]); SW.append(w); nb_ += len(v)
def grid_f(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def tube(P, r, col, w, seg=7, flat=1., up=None):
    n = len(P); t = np.linspace(0, 1, n); T = unit3(np.gradient(P, axis=0)); U = unit3(np.cross(T, np.broadcast_to(V(.3, .2, 1) if up is None else up, T.shape))); Q = np.cross(U, T); a = np.arange(seg + 1) / seg * TAU; r = np.broadcast_to(r, n); v = (P[:, None] + (U[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None] * flat) * r[:, None, None]).reshape(-1, 3); addm(v, grid_f(n, seg + 1), col, np.tile(np.arange(seg + 1) / seg, n), np.repeat(t, seg + 1), w if isinstance(w, str) else [(k, np.repeat(q, seg + 1)) for k, q in w(t)])
HEART = CORE; s0 = V(0, .757, .110); SD = unit(HEART - s0); SX = V(1, 0, 0); SX = unit(SX - SD * SX[0] * SD[0]) if False else SX; SY = unit(np.cross(SX, SD)); slen = np.linalg.norm(HEART - s0)
for i in (-1, 0, 1):
    a0 = s0 + V(i * .058, -.010 * abs(i), 0); a1 = HEART + V(i * .022, 0, 0); t = np.linspace(0, 1, 90); P = a0 + (a1 - a0) * t[:, None]; vib = .0135 * np.sin(PI * t) ** .7 * np.sin(PI * (4 + i) * t + i); P = P + SY * vib[:, None]
    P = np.vstack([catmull([K.hit(V(i * .040, .52, .30), V(0, 1, 0), .4)[0] - V(0, .010, 0), K.hit(V(i * .055, .52, .20), V(0, 1, 0), .4)[0] + V(0, .002, 0), P[0] + SD * .03], 12)[:-1], P[4:]]); tube(P, .0082, 'string', lambda t: [('chest', np.clip(1 - t / .16, 0, 1)), ('spine', np.clip(t / .16, 0, 1) * (1 - t)), ('tail5', np.clip(t / .16, 0, 1) * t)])
RC_, RR_ = s0 + SD * slen * .60, .135; B('ring0', 'tail3', RC_); m, g = 60, 14; A, G = np.meshgrid(np.arange(m + 1) / m * TAU, np.arange(g + 1) / g * TAU, indexing='ij'); pf = 1 + .13 * np.cos(A * 9 + G) + .08 * np.cos(A * 4 - G + 2); mr = RR_ * .27 * pf * (1 + .22 * np.cos(A - 2.2)); R_ = RR_ + mr * np.cos(G); sl = SD
addm((RC_ + SX * (R_ * np.cos(A))[..., None] + SY * (R_ * np.sin(A))[..., None] + sl * (mr * np.sin(G))[..., None]).reshape(-1, 3), grid_f(m + 1, g + 1), 'ring', G.ravel() / TAU, A.ravel() / TAU, 'ring0')
def stroke(az, el, r, n=26): az, el = [gaussian_filter(np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(q)), q), 1.5, mode='nearest') for q in (az, el)]; P, d = onface(az, el, .0015); t = np.linspace(0, 1, n); tube(P, r * (.25 + .75 * np.sin(PI * t) ** .6), 'ink', 'tail6', 8, .75, d.mean(0))
def lidline(q, n=30):  # shut eyes: light comes through the slit
    t = np.linspace(0, 1, n); x = (.052 + .115 * t) * q; y = .028 - .030 * np.sin(PI * t ** .85) + .052 * t ** 1.6; o = LC + Ux * x[:, None] + Uy * y[:, None]; r = np.linspace(.40, .05, 176); f = gasf((o[:, None] + Fd * r[None, :, None]).reshape(-1, 3)).reshape(n, -1); z = gaussian_filter(r[np.argmax(f < 0, 1)], 1.4, mode='nearest'); tube(o + Fd * (z + .002)[:, None], .0105 * (.12 + .88 * np.sin(PI * t ** .8) ** .7), 'ink', 'tail6', 8, .7, Fd)
for q in (1, -1): lidline(q)
for k_ in range(1): n_a, n_b = 15, 20; A, G = np.meshgrid(np.linspace(-PI / 2, PI / 2, n_a), np.arange(n_b + 1) / n_b * TAU, indexing='ij'); addm((CORE + V(0, 0, 0) + .058 * np.stack([np.cos(A) * np.cos(G), np.sin(A), np.cos(A) * np.sin(G)], -1)).reshape(-1, 3), grid_f(n_a, n_b + 1)[:, ::-1], 'ink', (G / TAU).ravel(), (A / PI + .5).ravel(), 'tail6')
def torus(c, ax, R0, r0, bn, sd):  # a smoke ring on its way out
    B(bn, 'tail3', c); ax = unit(V(*ax)); u_ = unit(np.cross(V(0, 1, .01), ax)); w_ = np.cross(ax, u_); A, G = np.meshgrid(np.arange(43) / 42 * TAU, np.arange(11) / 10 * TAU, indexing='ij'); mr = r0 * (1 + .16 * np.cos(A * 7 + G + sd) + .20 * np.cos(A * 2 + sd)); R_ = R0 * (1 + .03 * np.cos(3 * A + sd)) + mr * np.cos(G); addm((V(*c) + u_ * (R_ * np.cos(A))[..., None] + w_ * (R_ * np.sin(A))[..., None] + ax * (mr * np.sin(G))[..., None]).reshape(-1, 3), grid_f(43, 11), 'ring', G.ravel() / TAU, A.ravel() / TAU, bn)
torus((-.46, 1.52, -.10), (.10, .30, .95), .105, .025, 'ring1', 1.); torus((-.80, 1.56, .20), (.05, .36, .92), .160, .024, 'ring2', 4.)
B('perch', 'root', [0, 0, 0]); RS = np.random.default_rng(21)
for i in range(15):  # pink sparks jump out of the hair
    a = rad(RS.uniform(-62, 40)); L_ = RS.uniform(.36, .60); o = h(RS.uniform(-.14, .14), .30, -.06) + V(RS.uniform(-.14, .14), np.cos(a), np.sin(a)) * L_; l = RS.uniform(.030, .062); d = unit(V(RS.uniform(-.5, .5), np.cos(a), np.sin(a))); u_ = unit(np.cross(d, V(1, .2, .3))); w_ = np.cross(d, u_); m = 5; an = np.arange(m + 1) / m * TAU; P = np.array([o - d * l] * (m + 1) + [o + (u_ * np.cos(k) + w_ * np.sin(k)) * l * .17 - d * l * .25 for k in an] + [o + d * l] * (m + 1)); addm(P, grid_f(3, m + 1), 'spark', np.tile(an / TAU, 3), np.repeat([.0, .5, 1.], m + 1), 'head')
def wave(bn, bi, one, S):  # each stamp runs out over the ground as a wave of fog: three are on their way, the fourth is just beginning
    c0 = STAMP; n, m = 40, 72; r = np.linspace(.05, .86, n); a = np.arange(m + 1) / m * TAU; R0, A0 = np.meshgrid(r, a, indexing='ij'); wob = 1 + .024 * np.cos(3 * A0 + 1) + .012 * np.cos(5 * A0 + R0 * 6); cr = lambda x: np.maximum.reduce([np.exp(-((x - q) / w_) ** 2) * k for q, w_, k in ((.17, .030, 1.), (.36, .040, .9), (.57, .050, .7), (.77, .055, .42))]); hh = .010 + .046 * cr(R0) * (1 + .22 * np.cos(A0 * 5 + R0 * 9)); v = np.stack([c0[0] + R0 * wob * np.sin(A0), hh, c0[2] + R0 * wob * np.cos(A0) * .92], -1).reshape(-1, 3); f = grid_f(n, m + 1); z = v[f[200]]; f = f if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else f[:, ::-1]
    T_ = 768; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); rr = .05 + .81 * y; th = x * TAU; q = np.c_[(rr * np.sin(th)).ravel(), (rr * np.cos(th)).ravel(), np.zeros(T_ * T_)]; n1 = noise3(q, 8., 4).reshape(T_, T_); k = cr(rr + .05 * (n1 - .5)); al = np.clip(k * (.35 + .9 * smooth(.32, .62, n1)) + .16 * smooth(.45, .7, n1), 0, .86) * smooth(.86, .70, rr) * smooth(.05, .10, rr); c = ramp(['#2c8a4a', '#6fcc2e', '#c4f64a', '#f6ffb4'], np.clip(.25 + .75 * k * (.6 + .7 * n1), 0, 1).ravel()).reshape(T_, T_, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='haze2', v=v, n=kit.normals(v, f), uv=np.c_[np.tile(np.arange(m + 1) / m, n), np.repeat(np.linspace(0, 1, n), m + 1)], f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.30 * k)[..., None])), rough=.9, blend=True, double=True)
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
_ep = hero.eye_paint
def eye_paint(x, y, shape, **k):  # ripples run out from the pupil like rings on a drum skin
    ix, iy, ir = k['iris']; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .10}); a_ = c[..., 3]; ins = smooth(.0, .12, e_.max(-1)); X_, Y_ = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X_, Y_); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
    g = R(['#fbffc0', '#dcff52', '#9fe62a', '#2f9a4a', '#143a4a'], (r - .46) / .56); rp = .5 + .5 * np.cos((r - .52) * TAU / .20); g = g * (1 - .26 * rp ** 2 * smooth(.50, .58, r) * smooth(1., .85, r))[..., None]; g = mix(g, X('#120d26'), smooth(.52, .47, r)); g = mix(g, X('#6a3cd0'), .55 * smooth(.46, .30, np.hypot(X_ - .06, Y_ + .20)) * (r < .46)); g = mix(g, X('#1a1238'), smooth(1.02, 1.10, r)); g = g * (1 - .50 * smooth(.10, .75, Y_))[..., None]
    hi = np.maximum(smooth(1.06, .90, np.hypot((X_ + .32) / .18, (Y_ - .26) / .16)), .65 * smooth(1.06, .90, np.hypot((X_ - .34) / .085, (Y_ + .34) / .075))); em = g * .20; g = mix(g, V(1, 1, 1), hi); em = mix(em, V(1, 1, 1) * .8, hi); return np.dstack([mix(c[..., :3], g, ins), a_]), em * ins[..., None]
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512): p = _ey(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0022); p['rough'] = .10; return p
K._eyes = _eyes
K.extra = [strings, gas, haze, wave]; _wg = kit.write_glb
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
wonder(K, ends=[lambda A, N, q, P: (np.maximum(smooth(-.86, -1.02, P[:, 2]) * (P[:, 1] > .7), smooth(.30, .56, np.abs((P - LC) @ Ux)) * smooth(-.12, -.42, (P - LC) @ Fd)),)], into='smoke', trace='mist', power=tuple(float(x) for x in CORE), reach=.30, colors=['#2a5a96', '#78d23a', '#eaffa4'])  # ears and back of the echo run out into smoke; green mist stays where it walked
K.save(res=.0068, tris=38000, head_tex=1.8)
