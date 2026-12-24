"""POISON 4, stage 1. WHIFFLET, the child of Whiffriot. One idea: a ball of fluff that stamps its foot, very angry, and out comes one very small green puff.
Black violet and white like a dandelion that has fallen into the ink, short legs, paws too big, the tail a brush that stands straight up. In the middle of all the white stands one single lock of hair, and that lock is pink.
Eyes as round as buttons, a nose like a raspberry. No pipes yet, no smoke, no earring. The mark of the family is the lock that nobody can comb down, and the puff."""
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
            s.b.cap(bone, p - d * .020 * k, q, .0185 * k, .0175 * k, .006); s.claws.append((bone, q + V(0, .004, 0) * k, d, k * (.80 if front else .60)))
K = Skunk('poison_04_s1'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.60, .56, .84); SB = lambda *a: rot(*a)
# ============================================================ body: low, broad behind, high rump
K.S, K.L, K.H = .46, .34, 1.02; H = K.H; K.hc = V(0, .520, .270); K.nk = [V(0, .400, .110), V(0, .460, .170)]; K.nb = K.nk[0]; hc = K.hc
K.tail = [V(0, .395, -.255), V(0, .510, -.375), V(0, .680, -.420), V(0, .860, -.370)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .330, -.150]); B('spine', 'hips', [0, .345, -.040]); B('chest', 'spine', [0, .340, .070]); B('neck', 'chest', K.nk[0]); B('head', 'neck', hc + V(0, -.10, -.12) * H); B('jaw', 'head', hc + V(0, -.10, .02) * H); p_ = 'hips'
for i in range(3): p_ = B(f'tail{i}', p_, K.tail[i])
b.ell('spine', [0, .325, -.040], [.190, .185, .210], .10); b.ell('chest', [0, .310, .080], [.150, .150, .120], .08); b.ell('hips', [0, .325, -.140], [.165, .165, .130], .08); b.chain(['chest', 'neck', 'neck'], [V(0, .350, .060), V(0, .400, .110), V(0, .460, .170), hc + V(0, -.04, -.08) * H], (.140, .135, .130, .125), .10)
b.cap('tail0', K.tail[0], K.tail[1], .056, .048, .06); b.cap('tail1', K.tail[1], K.tail[2], .048, .042, .03); b.cap('tail2', K.tail[2], K.tail[3], .042, .018, .03)
K.fr = f_ = [V(.098, .275, .105), V(.132, .180, .080), V(.120, .088, .125), V(.124, .036, .148)]; K.bk = r_ = [V(.100, .290, -.120), V(.155, .190, -.062), V(.134, .082, -.160), V(.138, .036, -.120)]
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for n, J, par_ in (('f', f_, 'chest'), ('b', r_, 'hips')): B(n + 'a' + c, par_, J[0] * m); B(n + 'b' + c, n + 'a' + c, J[1] * m); B(n + 'c' + c, n + 'b' + c, J[2] * m)
E = lambda bn, c, r, k, R=None: b.ell(bn, c, list(r), k, R)
b.cap('faR', f_[0], f_[1], .056, .048, .04); b.cap('fbR', f_[1], f_[2], .046, .040, .02); b.cap('baR', r_[0], r_[1], .070, .056, .04); b.cap('bbR', r_[1], r_[2], .052, .040, .02)
K.foot('fcR', f_[2], f_[3], .88); K.foot('bcR', r_[2], r_[3], .84, front=False)
# ============================================================ head: a soft wedge with a round nose, two big round eyes, a jaw that likes to talk
Z = .318; K.nz = Z; c, e = K._c, K._e; h = K.h
e('head', (0, .045, -.030), (.215, .200, .215), .07); e('head', (0, .072, .090), (.130, .085, .130), .08); e('head', (.128, -.072, .040), (.100, .092, .120), .07)
b.slab('head', h(0, .006, .15), h(0, -.040, Z - .060), .088 * H, .040 * H, V(0, 1, .10), .92, .06 * H); e('head', (.029, -.064, Z - .072), (.037, .034, .066), .020); e('head', (.022, -.056, Z - .030), (.025, .027, .036), .014); e('head', (0, -.006, Z - .006), (.036, .021, .026), .008); e('head', (.021, -.013, Z - .012), (.021, .018, .025), .006); e('head', (0, -.034, Z + .002), (.015, .020, .015), .008)
e('jaw', (0, -.145, .12), (.092, .050, .140), .055); c('jaw', (0, -.145, .18), (0, -.120, Z - .105), .048, .034, .04)
EC, ER = V(.114, .012, .150), .109; e('head', tuple(EC), (ER, ER, ER), .028)
b.cut('head', h(.0165, -.012, Z + .018), V(.0072, .0062, .014) * H, .004 * H, rot(0, 26, 20)); b.cut('head', h(.0270, -.017, Z + .010), V(.0085, .0030, .012) * H, .003 * H, rot(0, 50, -24)); b.cut('head', h(0, -.066, Z + .006), V(.0030, .026, .020) * H, .005 * H)
K.mouth(-.108, .150, Z - .02, .0080, .125, 1., -.060); MY0 = K.my; K.my = lambda P: MY0(np.c_[np.clip(P[:, 0], -.125 * H, .125 * H), P[:, 1:]]) - 2.2 * np.maximum(np.abs(P[:, 0]) - .125 * H, 0)
EYES['ripple'] = [(-.98, -.16), (-.78, .16), (-.34, .44), (.18, .60), (.66, .56), (.96, .24), (.96, -.20), (.70, -.58), (.16, -.76), (-.40, -.72), (-.80, -.48)]
K.look('ripple', at=(.164, .019, .245), look=(.46, .06, .88), size=.106, top='#4f9a06', low='#dcff52', tilt=6, slit=.5, tall=.5, iris=(-.06, -.04, .90), glow=.30, lid=0, lash='#071416', pupil='#06120e')
_d = K.dec[-1]; _D = b.arrays(); _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1; ECW, ERW = h(*EC), ER * H
def lidrow(pts, up, r, out, n=17, k=.010):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.45 + .55 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
    return q_
LID = np.vstack([lidrow(_S[:_i], .05, .0075, .002, k=.008), lidrow(_S[:_i] * V(1.0, 1.05), .18, .0070, -.007, k=.03)]); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.02, .0110, .0025, k=.026)
K.freeze()
for q in ('ink', 'edge', 'wht2', 'hair', 'earin', 'earout', 'stud', 'claw', 'fang', 'stud2', 'tongue', 'pelt', 'peltl', 'whisk', 'snow'): K.pal(q, ['#2a2634', '#4a445c'])
BLN = [V(0, .460, .170), V(0, .400, .110), V(0, .345, .040), V(0, .335, -.040), V(0, .335, -.120), V(0, .355, -.190), V(0, .395, -.255)]; BL = catmull(BLN, 100)  # from the neck to the tail
def BA(P):  # position on the coat: z along the back, angle from the spine
    A = np.abs(P[:, 0]); y0 = np.interp(P[:, 2], [-.30, -.15, 0, .08, .13, .19, .30], [.39, .33, .325, .32, .38, .44, .49]); return P[:, 2], np.arctan2(A, P[:, 1] - y0)
def bone_at(z): return 'neck' if z > .13 else 'chest' if z > .04 else 'spine' if z > -.10 else 'hips'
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
for i, t in enumerate(np.linspace(.04, .97, 11)):  # fluff, all of the same length, standing off like the down of a dandelion; along the spine it is white
    m = 15; an = np.linspace(.0, np.pi, m) if i % 2 == 0 else np.linspace(0, np.pi, m)[:-1] + np.pi / (m - 1) / 2
    for a in an:
        p, T, n = K.aim(BL, t, a, .5); s_ = np.sin(a); hz = lerp(-.95, .10, smooth(.35, .0, t)); lk(p, n, V(np.sign(p[0] + 1e-9) * .35 * s_, .20 * np.cos(a) - .25 * s_, hz), .135 * RG.uniform(.78, 1.22), .0300 * RG.uniform(.85, 1.15), 'snow' if a < .50 and t < .84 else 'ink', bone_at(p[2]), .46, V(.30 * s_, -.10 - .3 * s_, hz * .7), .10, thick=.42)
for i, u in enumerate(np.linspace(.18, .97, 9)):  # the tail: a brush that stands straight up, black outside, white at the tip
    j = min(int(u * 3), 2); o = lerp(K.tail[j], K.tail[j + 1], u * 3 - j); T = unit(K.tail[j + 1] - K.tail[j]); u0 = V(1, 0, 0); w0 = np.cross(T, u0)
    for k in range(9):
        a = PI * (k + .5 * (i % 2)) / 8.5 - PI / 2; d0 = unit(u0 * np.cos(a) + w0 * np.sin(a)); p, n = K.hit(o, d0, .3); k_ = np.sin(PI * np.clip(u * .80 + .16, 0, 1)); lk(p, n, T * .95 + d0 * .70, (.11 + .13 * k_) * RG.uniform(.82, 1.18), .034 * RG.uniform(.85, 1.15), 'snow' if u > .62 or k >= 7 else 'ink', f'tail{j}', .34, T + d0 * .25, .10, thick=.42)
for o, bn, L_ in ((f_[1] + V(0, .04, 0), 'faR', .060), (f_[1] + V(0, -.02, 0), 'fbR', .050)):
    for x in (0., .6, -.5): p, n = K.hit(o, V(x, 0, -1), .3); p[0] > .05 and lk(p, n, V(.03 + .1 * x, -.10, -.9), L_ * (1 - .2 * abs(x)), .018, 'ink', bn, .16, V(.03, .10, -.8), .2, thick=.34)
FN = np.random.default_rng(31)
for t, L_, a0, m in ((.34, .085, 1.3, 7), (.24, .090, 1.2, 7), (.13, .085, 1.25, 7)):  # breast: a second coat of thin locks with fine points
    for a in np.linspace(a0, np.pi, m) + FN.uniform(-.04, .04, m):
        if a > 2.5 and t > .22: continue
        a = min(a, np.pi); p, T, n = K.aim(BL, t, a, .5); s_ = np.sin(a); lk(p, n, V(.10 * s_, -.95, -.30 + .30 * smooth(1.5, 3., a)), L_ * FN.uniform(.8, 1.2), .0165 * FN.uniform(.85, 1.15), 'ink', bone_at(p[2]), .17, V(.10 * s_, -.95, .05), .40, thick=.40)
for y_, L_, w_, m in ((.200, .062, .0135, 7), (.135, .052, .0120, 7)):  # front legs: sleeves of fur down to the wrist, longest behind the elbow
    u = np.interp(y_, [.036, .088, .180, .275], [3, 2, 1, 0]); j = int(min(u, 2)); o = lerp(f_[j], f_[j + 1], u - j); bn = 'faR' if y_ > .180 else 'fbR'
    for k in range(m): a = TAU * (k + .5 * (y_ in (.135,))) / m + FN.uniform(-.15, .15); d0 = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(o, d0, .3); bk_ = smooth(.2, -1., np.cos(a)); p[0] > .05 and lk(p, n, V(.10 * d0[0], -1., .10 * d0[2] - .35 * bk_), L_ * (1 + .45 * bk_) * FN.uniform(.85, 1.15), w_, 'ink', bn, .10 + .10 * bk_, V(.20 * d0[0], -.9, .15 * d0[2] - .55 * bk_), .30, thick=.38)
# cheeks: a fan of locks that frames the face
for r, (z0, k) in enumerate(((-.150, 1.20), (-.085, .98), (-.020, .70))):
    for i in range(7 - r):
        u = (i + .5 * r) / 6.2 + .06 * (r == 2); y = lerp(.080, -.165, u); dx, dy, L_ = [np.interp(u, [0, .35, .7, 1], q) for q in ((.80, 1.0, .84, .34), (.50, .10, -.45, -1.0), (.12, .17, .17, .12))]; p, n = K.hit(h(.02, y, z0 - .04 * u), V(1, 0, -.05), .4); lk(p, unit(n + V(0, 0, .8)), V(dx, dy, -.66), L_ * k, .030 * k, 'ink', 'head', .16, V(dx * .42, dy * .8, -1.), -1., thick=.34)
# ============================================================ the hair: a fan of spikes that grows out of the white blaze. No two alike, combed up with a paw and a lot of confidence
def hair(root, d, side, L_, w, flat=.52, m=13, sg=12, bone='head'):
    d = unit(V(*d)); s_ = unit(np.cross(V(0, 1, .2), d)) if abs(d[0]) < .2 else unit(np.cross(d, V(0, 0, 1))); t = np.linspace(0, 1, m); r0 = np.asarray(root, float); fw = unit(d * V(0, 1, 1)); bk = unit(V(0, d[2], -d[1])); C = r0 + d * (t * L_ - .035)[:, None] + V(1, 0, 0) * (side * L_ * t ** 2)[:, None] - unit(np.cross(V(1, 0, 0), d)) * (-.10 * L_ * t ** 2.2)[:, None]
    T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(1, 0, 0))); q = np.cross(u, T); W = PchipInterpolator([0, .10, .30, .60, .85, 1], [.80, .98, 1., .62, .22, .004])(t) * w; a = np.arange(sg) / sg * 6.283; g = 1 + .10 * np.cos(a * 5 + .6)
    v = (C[:, None] + u[:, None] * ((W[:, None] * g * np.cos(a)))[..., None] + q[:, None] * ((W[:, None] * g * np.sin(a) * flat))[..., None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, (i + 1) * sg + j, i * sg + (j + 1) % sg], [i * sg + (j + 1) % sg, (i + 1) * sg + j, (i + 1) * sg + (j + 1) % sg])]); z = v[f[sg * 6]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T('hair'), np.tile(a / 6.283, m)]), 8, bone, False))
# one great wave of hair from the brow to the shoulders: it stands up like a chord, highest over the head, and leans back in the wind of its own noise
def crest(p, n, ang, L_, w, sd, bone, x=0.): a = rad(ang); hair(p, V(x * 2.4, np.cos(a), np.sin(a)), sd, L_, w, bone=bone, flat=.44)
def quill(p, n, d0, L_, w, bone, bend, sd, m=8, sg=5):  # one lock: rises out of the skin, swings back, and nods at the soft point
    d = unit(d0); t = np.linspace(0, 1, m); sx = V(1, 0, 0); bk = unit(np.cross(sx, d)); bk = bk if bk[2] < 0 else -bk; C = np.asarray(p) + d * (t * L_ - .012)[:, None] + bk * (L_ * bend * (t ** 1.8 - 1.25 * t ** 4 * .55))[:, None] + sx * (L_ * (sd * t ** 2 + .035 * np.sin(5.2 * t + 40 * sd)))[:, None]
    T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, sx)); q = np.cross(u, T); W = PchipInterpolator([0, .12, .38, .68, .90, 1], [.70, .92, 1., .70, .34, .05])(t) * w; a = np.arange(sg) / sg * TAU
    v = (C[:, None] + u[:, None] * (W[:, None] * np.cos(a))[..., None] + q[:, None] * (W[:, None] * np.sin(a) * .50)[..., None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, (i + 1) * sg + j, i * sg + (j + 1) % sg], [i * sg + (j + 1) % sg, (i + 1) * sg + j, (i + 1) * sg + (j + 1) % sg])]); z = v[f[sg * 6]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T('hair'), np.tile(a / TAU, m)]), 8, bone, False))
RB_ = np.random.default_rng(8)
def hair(root, d, side, L_, w, flat=.52, m=13, sg=12, bone='head'):  # one spike: a dozen hairs that stick together at the point
    d = unit(V(*d)); a_ = unit(np.cross(d, V(.2, .1, 1.))); b_ = np.cross(d, a_); tip = np.asarray(root) + d * L_
    for j in range(12): g_ = j * 2.4; o = (a_ * np.cos(g_) + b_ * np.sin(g_)) * w * .78 * (j / 11.) ** .5; r0 = np.asarray(root) + o; t_ = tip + o * .16 + d * L_ * RB_.uniform(-.24, .05); quill(r0, None, t_ - r0, np.linalg.norm(t_ - r0), w * .30, bone, .10, side * .6, m=8, sg=5)
CR_ = np.random.default_rng(12)
for z, x, ang, L_, w, sd in ((.045, .0, -2, .40, .066, .20), (.010, .030, -26, .17, .040, .30)): p, n = K.hit(h(x, .05, z), V(x * .6, 1, 0), .4); crest(p, n, ang, L_ * H, w * H, sd, 'head', x)  # one lock that stands up, and a small one that would like to
for x, z, L_ in [(x, z + .012 * (j % 2), (.075 + .30 * (.16 - z) * (.16 - z > 0) * .9) * (1 - 2.2 * x) if z > -.02 else .135 * (1 - 1.5 * x)) for j, z in enumerate(np.linspace(.152, -.165, 13)) for x in ((.012, .038, .064) if j % 2 else (.0, .025, .052, .074))]: p, n = K.hit(h(x, .05, z), V(x * 1.2, 1, 0), .4); lk(p, n, V(x * 4.5, .90, .34 - (.17 - z) * 3.4), L_ * H * CR_.uniform(.70, 1.25), .0165 * CR_.uniform(.85, 1.2), 'snow', 'head', .22, V(x * 11 + CR_.uniform(-.14, .14), .95, .30 - (.17 - z) * 3.6 + CR_.uniform(-.14, .14)), -.6, .010, thick=.60)
# ============================================================ ears: wide  leaves that listen. One of them is torn, an old fight
def ear(base, tip, w, face, cup=.42, m=18, th=.26, torn=(), mirror=True):
    a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = np.linspace(0, 1, m); W = np.interp(t, [0, .2], [.84, 1.]) * np.sqrt(np.clip(1 - np.clip((t - .30) / .70, 0, 1) ** 1.35, 0, 1)) * w * H; C = a + d * (t * Le)[:, None] - f * (.12 * Le * t * (1 - t) * 2)[:, None]; X_ = np.linspace(-1, 1, 9); v, tt, xx, fc = [], [], [], []; TN = np.ones(m)
    for t0, dp, wd in torn: TN = np.minimum(TN, 1 - dp * np.clip(1 - np.where(t < t0, (t0 - t) / wd, (t - t0) / (wd * .55)), 0, 1))  # a rag of the edge is missing
    for sd in (1, 0):
        for x in X_: dep = -cup * W * (1 - np.abs(x) ** 2.2) if sd else -(cup + th) * W * (1 - np.abs(x) ** 2.6); v.append(C + s_[None] * (W * x * (TN if x * s_[0] > 0 else 1))[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(8):
            for j in range(m - 1): q, r = (sd * 9 + i) * m + j, (sd * 9 + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[8 * 4]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, 'head', mirror)); return C, W, f, s_
C_, W_, f_e, s2 = ear((.150, .122, -.040), (.262, .236, -.090), .092, (.36, .05, 1.))
nose = lambda q: smooth(1.10, 1.02, np.minimum(np.linalg.norm((np.c_[np.abs(q[:, 0]) - .010, q[:, 1], q[:, 2]] - V(0, -.008, Z + .000)) / V(.036, .0255, .034), axis=1), np.linalg.norm((q - V(0, -.028, Z + .008)) / V(.0125, .0135, .018), axis=1)))
def arcs(Q, wide=1.):  # three arcs of sound on the cheek: 1 in the middle of a line, falling softly to its edges
    d_ = Q - V(.128, -.112, .200); rr = np.linalg.norm(d_ * V(1, 1, .85), axis=1); an = np.degrees(np.arctan2(d_[:, 1], -d_[:, 2])); o = np.zeros(len(Q))
    for R_, ww in (): o = np.maximum(o, np.clip(1 - np.abs(rr - R_) / (2 * wide * ww * np.sqrt(np.clip(1 - ((an - 34) / 46) ** 2, 1e-3, 1))), 0, 1) * smooth(45, 32, np.abs(an - 34)))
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
    ok = (P[:, 0] > .003) & (q[:, 2] > -.110) & (q[:, 1] < .23) & (q[:, 1] > -.21) & (tip > .036) & (nose(q) < .01) & (np.linalg.norm(Q - V(.024, -.026, Z + .01), axis=1) > .030) & ((np.linalg.norm(A - ECW, axis=1) > ERW * 1.10) | (unit3(A - ECW)[:, 2] < .25)) & (LTT.query(A, workers=-1)[0] > .020) & (np.abs(P[:, 1] - MY0(P)) > .013 * (q[:, 2] > .10) * (q[:, 2] < Z)) & (N[:, 1] > -.93) & ~((q[:, 1] > .115) & (Q[:, 0] < .085))
    P, N, q, tip = P[ok], N[ok], q[ok], tip[ok]; g = np.random.default_rng(77); k = thin(P, lerp(.0068, .0215, smooth(.05, .24, tip))); P, N, q, tip = P[k], N[k], q[k], tip[k]
    R = unit3(P - h(0, -.02, Z)); d = R + V(0, -.42, -.10) * smooth(.05, -.12, q[:, 1])[:, None] + V(0, .30, 0) * smooth(.05, .14, q[:, 1])[:, None]; L_ = lerp(.017, .062, smooth(.04, .34, tip)) * g.uniform(.8, 1.25, len(P)); chin = smooth(-.12, -.17, q[:, 1]) * smooth(.12, .2, q[:, 2]); L_ = L_ * (1 + 1.1 * chin)
    jaw = (P[:, 1] < K.my(P)) & (q[:, 2] > .10); short(P, N, d, L_, L_ * g.uniform(.15, .20, len(P)), [(~jaw, 'head', 'pelt'), (jaw, 'jaw', 'pelt')])
LTT = cKDTree(np.vstack([catmull(LID[:17], 80), catmull(LID[17:], 80)])); pelt()
for k, (y_, z_) in enumerate(((-.052, -.050), (-.062, -.066), (-.074, -.052), (-.082, -.074), (-.066, -.092))):  # whiskers
    pp, n = K.hit(h(.02, y_, Z + z_), V(1, 0, .25), .3); dd = unit(V(1., .30 - .17 * k, .10 - .10 * k)); L_ = (.075, .092, .086, .064, .070)[k]; K.hard2([pp - n * .003, pp + dd * L_ * .35 + V(0, .004, 0), pp + dd * L_ * .72 - V(0, .002, .010), pp + dd * L_ - V(0, .016, .026)], [.0018, .0015, .0010, .0002], 'whisk', 'head', n=8, seg=4)
grow(); K.claw(.72)
for x, y, zz, L_ in ((.052, -.100, .262, .036),): p, n = K.hit(h(0, y + .004, zz - .02), V(1, 0, .55), .4); b0 = p - n * .008 + V(0, .006, 0); K.hard2([b0, b0 - V(0, L_ * H * .6, 0) + n * .003, b0 - V(0, L_ * H * 1.1, 0) - n * .001], [.0085, .0066, .0006], 'fang', 'head', n=9, seg=9)
K.ball(h(0, -.127, .168), .040 * H, 'tongue', 'jaw', mirror=False, sq=(.86, .36, 1.9), R=rot(-4))
# ============================================================ paint
BASE = ['#9a7cf4', '#6a4cc8', '#46329a', '#2e2266', '#221a48', '#18122f']  # ink violet, a little stage light on the front paws
RAMP = dict(snow=['#8d7fd8', '#d9d2f8', '#ffffff', '#ffffff'], ink=['#17112c', '#2a1f58', '#4a3896', '#9a86f0'], edge=['#1d1740', '#2c4a72', '#3aa84c', '#d2fb5a'], wht2=['#ffffff', '#ffe6f3', '#ff8cc8', '#ff3aa0'])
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
    z, a = BA(P); y0 = np.interp(z, [-.30, -.15, 0, .08, .13, .19, .30], [.39, .33, .325, .32, .38, .44, .49]); R_ = np.hypot(P[:, 0], np.clip(P[:, 1] - y0, .02, 1)); return .085 - a * R_ - .30 * smooth(-.205, -.250, P[:, 2]) * smooth(.45, .20, grads(K.base, P)[:, 1])
SOLID = K.base[K.base[:, -1] > 0]
def skin1(P, N, sound=True):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; hm = np.zeros(n); ro = np.full(n, .78); w1 = noise3(P, 4.2, 3) - .5; w2 = noise3(P * V(1, .6, 1) + 5, 11., 3) - .5; hd = smooth(-.22, -.14, q[:, 2]) * (P[:, 1] > .33)
    y = P[:, 1] + .08 * w1 + .04 * w2; t = np.interp(y, [.0, .04, .09, .16, .26, .42], [0, .12, .36, .58, .80, 1.]); c = ramp(BASE, t); em = c * (.02 + .12 * smooth(.35, .0, t))[:, None]
    fc = ramp(['#4a3896', '#33256a', '#221a48', '#18122f'], np.clip((q[:, 1] + .20 + .10 * w1) / .30, 0, 1)); c = mix(c, fc, hd); em = em * (1 - hd)[:, None]
    k = kit.fur(None, P, N, .03, None) if False else 0.; gr = noise3(P * V(1, 1, .35), 70., 2) - .5; c = c * (1 + .22 * gr * smooth(.1, .5, t))[:, None]; hm += .0010 * gr; ls = noise3(P * V(62, 9, 62), 1., 3) - .5; lk_ = (1 - hd) * smooth(.30, .22, P[:, 1]) * smooth(.030, .06, P[:, 1]); c = c * (1 + .75 * ls * lk_)[:, None]; hm += .0034 * ls * lk_  # short fur on the legs
    o = staff(P); ln = smooth(-.0012, .0012, o) * (P[:, 1] > .36) * (1 - hd); c = mix(c, X('#fbfff6'), ln); em = mix(em, X('#e8ffd8') * .30, ln); hm += .0030 * smooth(-.002, .004, o) * ln
    sm = .45 * smooth(.02, -.14, P[:, 2] + .10 * w1); c = mix(c, ramp(['#2c3f8a', '#231f62', '#1c1a44'], np.clip((P[:, 1] - .1) / .6, 0, 1)), sm); 
    # face: pearl blaze that opens into the hair, lids of the same dark fur, a light muzzle, three arcs of sound on each cheek
    w = np.interp(q[:, 2], [-.30, -.12, .06, .15, .22, .28], [.118, .110, .072, .036, .018, .0]); bz = smooth(.006, -.006, Q[:, 0] - w) * (q[:, 1] > .0) * hd; c = mix(c, X('#f6fff8'), bz); em += X('#fff4ff') * (.06 * bz)[:, None]
    ld, _ = LT.query(A, workers=-1); lm = smooth(.030, .016, ld) * hd * (1 - bz); c = mix(c, mix(X('#3a2c74'), X('#574796'), smooth(.11, .21, Q[:, 0])), lm); mz = smooth(.02, -.05, q[:, 1]) * smooth(.16, .27, q[:, 2]) * hd; c = mix(c, X('#b3a2f0'), .65 * mz)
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
def grid_f(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
HV, HF, HU, HW = [], [], [], []
def veil(C, wd, bone, sd, n=34, m=6):  # a breath of green mist that leaves the points of the plume: two thin ribbons that turn round each other
    C = catmull(C, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); U = unit3(np.cross(T, V(.2, .1, .97))); Q = np.cross(T, U); W_ = np.interp(t, np.linspace(0, 1, len(wd)), wd); x = np.linspace(-1, 1, m)
    for k in range(2):
        a = 2.4 * t + k * PI / 2 + sd; S_ = U * np.cos(a)[:, None] + Q * np.sin(a)[:, None]; N_ = np.cross(T, S_); v = (C[:, None] + S_[:, None] * (x[None] * W_[:, None])[..., None] + N_[:, None] * (.30 * W_[:, None] * np.cos(x * 2.4 + 6 * t[:, None] + sd))[..., None]).reshape(-1, 3); HF.append(np.array([z for i in range(n - 1) for j in range(m - 1) for z in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]) + sum(len(q) for q in HV)); HV.append(v); HU.append(np.c_[np.repeat(t, m) * .98 + .01, (np.tile(x * .48 + .5, n) + (int(sd * 7 + k) % 2)) / 2]); HW.append((bone, len(v)))
def haze(bn, bi, one, S):
    v, f, u = np.vstack(HV), np.vstack(HF), np.vstack(HU); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 15 + 3 * k) + .06 * np.sin(x * 37 + 1); n1 = noise3(np.c_[x.ravel() * 9 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(T_, T_); n2 = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(T_, T_)
    al = np.clip(np.sin(PI * np.clip(b_, 0, 1)) ** 1.3 * (.20 + 1.1 * smooth(.40, .72, .6 * n1 + .4 * n2)) * smooth(0, .14, x) * smooth(1., .45, x), 0, 1) * .62; c = ramp(['#8fe03a', '#c4f64a', '#e9ffa0', '#b8a0ff'], np.clip(x + .3 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='haze', v=v, n=kit.normals(v, f), uv=u, f=f, w=np.vstack([one(n_, w) for w, n_ in HW]), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * .22)), rough=.9, blend=True, double=True)
PU = V(.150, .265, -.330)  # and out comes one very small puff
veil([PU, PU + V(.045, .000, -.070), PU + V(.110, .040, -.095), PU + V(.120, .120, -.080), PU + V(.060, .150, -.085)], (.012, .030, .044, .040, .014), 'hips', .4, n=22)
veil([PU + V(.02, .02, -.05), PU + V(.055, .075, -.110), PU + V(.110, .150, -.120), PU + V(.150, .230, -.100)], (.012, .028, .030, .010), 'hips', 2.2, n=18)
# ============================================================ three strings from the scroll to the white stripe on his back, and the waves of sound that run off them
SV, SF, SU, SW, nb_ = [], [], [], [], 0; COL = dict(string=(0, .30), ring=(.30, .76), ink=(.76, .90), spark=(.90, 1.))
def addm(v, f, col, a, t, w):
    global nb_
    x0, x1 = COL[col]; SV.append(v); SF.append(np.asarray(f) + nb_); SU.append(np.c_[x0 + (x1 - x0) * (.06 + .88 * a), .01 + .98 * t]); SW.append(w); nb_ += len(v)
def tube(P, r, col, w, seg=7, flat=1., up=None):
    n = len(P); t = np.linspace(0, 1, n); T = unit3(np.gradient(P, axis=0)); U = unit3(np.cross(T, np.broadcast_to(V(.3, .2, 1) if up is None else up, T.shape))); Q = np.cross(U, T); a = np.arange(seg + 1) / seg * TAU; r = np.broadcast_to(r, n); v = (P[:, None] + (U[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None] * flat) * r[:, None, None]).reshape(-1, 3); addm(v, grid_f(n, seg + 1), col, np.tile(np.arange(seg + 1) / seg, n), np.repeat(t, seg + 1), w if isinstance(w, str) else [(k, np.repeat(q, seg + 1)) for k, q in w(t)])
RC_ = PU + V(.07, .05, -.08)
B('perch', 'root', [0, 0, 0]); RS = np.random.default_rng(21)
for i in range(4):  # pink sparks jump out of the hair
    a = rad(RS.uniform(-62, 40)); L_ = RS.uniform(.12, .20); o = h(RS.uniform(-.05, .05), .44, .03) + V(RS.uniform(-.7, .7), np.cos(a), np.sin(a)) * L_; l = RS.uniform(.016, .028); d = unit(V(RS.uniform(-.5, .5), np.cos(a), np.sin(a))); u_ = unit(np.cross(d, V(1, .2, .3))); w_ = np.cross(d, u_); m = 5; an = np.arange(m + 1) / m * TAU; P = np.array([o - d * l] * (m + 1) + [o + (u_ * np.cos(k) + w_ * np.sin(k)) * l * .17 - d * l * .25 for k in an] + [o + d * l] * (m + 1)); addm(P, grid_f(3, m + 1), 'spark', np.tile(an / TAU, 3), np.repeat([.0, .5, 1.], m + 1), 'head')
def wave(bn, bi, one, S):  # each stamp runs out over the ground as a wave of fog: three are on their way, the fourth is just beginning
    c0 = STAMP; n, m = 28, 60; r = np.linspace(.05, .86, n); a = np.arange(m + 1) / m * TAU; R0, A0 = np.meshgrid(r, a, indexing='ij'); wob = 1 + .012 * np.cos(3 * A0 + 1) + .008 * np.cos(5 * A0 + R0 * 6); cr = lambda x: np.maximum.reduce([np.exp(-((x - q) / w_) ** 2) * k for q, w_, k in ((.17, .0130, 1.), (.34, .0125, .62), (.54, .0120, .34), (.75, .0115, .15))]); br = lambda x: np.maximum.reduce([np.exp(-((x - q) / .045) ** 2) * k for q, k in ((.17, 1.), (.34, .62), (.54, .34), (.75, .15))]); hh = .008 + .020 * br(R0) * (1 + .22 * np.cos(A0 * 5 + R0 * 9)); v = np.stack([c0[0] + R0 * wob * np.sin(A0), hh, c0[2] + R0 * wob * np.cos(A0) * .92], -1).reshape(-1, 3); f = grid_f(n, m + 1); z = v[f[200]]; f = f if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else f[:, ::-1]
    T_ = 768; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); rr = .05 + .81 * y; th = x * TAU; q = np.c_[(rr * np.sin(th)).ravel(), (rr * np.cos(th)).ravel(), np.zeros(T_ * T_)]; n1 = noise3(q, 8., 4).reshape(T_, T_); k = cr(rr + .035 * (n1 - .5)); al = np.clip(k * (.45 + .8 * smooth(.32, .62, n1)) + .30 * br(rr + .07 * (n1 - .5)) * smooth(.36, .68, n1), 0, .86) * smooth(.86, .74, rr) * smooth(.05, .10, rr); c = ramp(['#2c8a4a', '#6fcc2e', '#c4f64a', '#f6ffb4'], np.clip(.25 + .75 * k * (.6 + .7 * n1), 0, 1).ravel()).reshape(T_, T_, 3); im = lambda q: (srgb(q).clip(0, 1) * 255 + .5).astype(np.uint8)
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
from eyes import alive; _ep = hero.eye_paint
GAZE = V(.16, .14, 1.60)  # the point that he looks at, seen from the middle of his face: a little to our side
def aim_eye(q):  # where the pupil sits on the drawing of this eye, so that both eyes look at the same point
    c_ = ECW * V(q, 1, 1); d = unit(K.hc + GAZE - c_) * V(q, 1, 1); e0 = _d; r_ = ECW + d * ERW - e0['o']; return float(r_ @ e0['u'] / e0['z']), float(r_ @ e0['v'] / e0['z']), float(np.clip(d @ -e0['d'] if d @ e0['d'] < 0 else d @ e0['d'], .55, 1.))
SIDE = [1]; IR = .80
def eye_paint(x, y, shape, **k):  # ripples run out from the pupil like rings on a drum skin
    ix, iy, asp = aim_eye(SIDE[0]); ir = IR; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .10}); a_ = c[..., 3]; ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); X_, Y_ = (x - ix) / ir / asp, (y - iy) / ir; r = np.hypot(X_, Y_); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
    g = R(['#d2f03c', '#b4ea30', '#7cc828', '#2f9a4a', '#143a4a'], (r - .43) / .59); rp = .5 + .5 * np.cos((r - .42) * TAU / .19); g = g * (1 - .26 * rp ** 2 * smooth(.40, .48, r) * smooth(1., .85, r))[..., None]; g = mix(g, X('#120d26'), smooth(.49, .44, r)); g = mix(g, X('#4a2aa0'), .42 * smooth(.40, .08, np.hypot(X_ - .05, Y_ + .20)) * smooth(.40, .30, r)); wt_ = mix(X('#241a4c'), X('#0c0818'), smooth(1.0, 1.7, r)); wt_ = mix(wt_, X('#5a8a2a'), .30 * smooth(.60, .72, noise3(np.c_[(X_ * 5).ravel(), (Y_ * 16).ravel(), 0 * X_.ravel()], 1., 3).reshape(X_.shape)) * smooth(1.9, 1.1, r)); g = mix(g, wt_, smooth(1.0, 1.07, r)); 
    em = g * .20; return alive(np.dstack([mix(c[..., :3], g, ins), a_]), em * ins[..., None], x, y, iris=(ix, iy, ir), pupil=(.44, .44), aspect=asp, light=(-.30 * SIDE[0], .24), calm=.35, fibre=1.1, glint=.50, glow=.45, edge=.10)
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):  # one drawing for each eye, because the eyes of a face that looks at something are not mirror pictures
    SIDE[0] = 1; p = _ey(iris, one, S); SIDE[0] = -1; o = _ey(iris, one, S); v = p['v']; L = v[:, 0] < 0; c_ = ECW * np.where(L[:, None], [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW * lerp(.86, 1., smooth(.12, .34, d[:, 2])) + .0022)[:, None]; p['rough'] = .85  # the far corner sinks in, so that it never comes out at the temple
    for k in ('color', 'emit'): a, b_ = np.asarray(p[k]), np.asarray(o[k]); p[k] = Image.fromarray(np.vstack([a, b_]))
    u = np.array(p['uv'], float); u[:, 1] = u[:, 1] / 2 + .5 * L; p['uv'] = u; return p
K._eyes = _eyes
K.extra = [strings, haze]; _wg = kit.write_glb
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
    m = V(1 if sd == 'R' else -1, 1, 1); J = (K.fr if leg == 'f' else K.bk); A0, B0, C0 = [q * m for q in J[:3]]; toe = V(J[3][0], .0, J[3][2] + .08) * m; F = Rm(tip, 0, 0); W = toe + F @ (C0 - toe) + V(dx, up, dz); Rp, _ = world('chest' if leg == 'f' else 'hips'); S0 = world(leg + 'a' + sd)[1]; la, lb = np.linalg.norm(B0 - A0), np.linalg.norm(C0 - B0); v = W - S0; d = min(np.linalg.norm(v), (la + lb) * .985); v = unit(v); ca = (la * la + d * d - lb * lb) / (2 * la * d); pole = Rp @ (B0 - A0); pole = unit(pole - v * (pole @ v)); E_ = S0 + v * la * ca + pole * la * np.sqrt(max(0, 1 - ca * ca)); Ra = turn(Rp @ (B0 - A0), E_ - S0); K.pose[leg + 'a' + sd] = eul(Ra); R1 = Ra @ Rp; Rb = turn(R1 @ (C0 - B0), S0 + v * d - E_); K.pose[leg + 'b' + sd] = eul(Rb); K.pose[leg + 'c' + sd] = eul(F @ (Rb @ R1).T)
K.pose = dict(spine=[-.03, 0, 0], chest=[-.04, .05, 0], neck=[-.05, .10, 0], head=[-.04, .14, .10], jaw=[.10, 0, 0], tail0=[.06, 0, .06], tail1=[.05, 0, .08])
plant('f', 'R', .055, .01, .075, .45); plant('f', 'L', -.01, .0); plant('b', 'R', -.02, .01); plant('b', 'L', .035, -.005)
STAMP = world('fcL')[1] * V(1, 0, 1) + V(0, 0, .06)
from wonder import wonder
wonder(K, trace='mist', power=tuple(float(x) for x in RC_), reach=.34, colors=['#2b1f78', '#78d23a', '#eaffa4'])  # the locks of the plume burn out into smoke; green mist stays where it walked
K.save(res=.0056, tris=24000, head_tex=2.0)
