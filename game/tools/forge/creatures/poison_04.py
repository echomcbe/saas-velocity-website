"""POISON 4. WHIFFRIOT, the skunk. One idea: a one-note rock star who carries its amplifier on its back, a tail so full of the next note that the fur has turned into rolling green smoke.
Real animal first: small wedge head on a low, broad body, the rump higher than the shoulder, short legs with long digging claws, flat hind feet, small round ears low on the skull,
a coat so shaggy that it swings, and the tail as long as the body, thrown up like a flag. That is the real warning of a skunk: it looks at you, lifts the tail and stamps its front feet.
Famous feature, exaggerated: the tail. Fur for the first third, then the hair lets go and rolls forward over the back as one big curl of gas.
Why poison: the spray. The gas is made at the root of the tail, so everything green on it starts there; the nose and the eyes only borrow the colour.
Ring: a smoke ring, blown round the tail at the exact place where hair becomes gas, above four black and white bands. It counts in four: four stripes on the back, four bands on the tail.
Motif: one brush stroke that starts thick and ends in a point (stripes, spikes, locks, claws), against one that curls (gas, ring).
Colour: 60 warm black, 30 white, 10 acid lime light; pink only on stage: the tips of the hair and the stud in one ear."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, struct
X = hexc
class Skunk(Beast):
    def foot(s, bone, a, j, k, toes=5, front=True):
        """A sole on the ground: palm, short toes in a fan, long digging claws in front."""
        c = V(j[0], .040 * k, j[2]); s.b.cap(bone, a, c + V(0, .020, -.010) * k, .046 * k, .050 * k, .03); s.b.ell(bone, c, V(.058, .036, .066 if front else .085) * k, .025)
        for i in range(toes):
            u = (i - (toes - 1) / 2) / ((toes - 1) / 2); d = V(np.sin(u * .50), 0, np.cos(u * .50)); p = c + V(u * .046, -.010, (.058 if front else .078) - .014 * u * u) * k; q = p + d * .030 * k + V(0, -.004, 0) * k
            s.b.cap(bone, p - d * .020 * k, q, .0185 * k, .0175 * k, .006); s.claws.append((bone, q + V(0, .004, 0) * k, d, k * (1.45 if front else .95)))
K = Skunk('poison_04'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.64, .58, .82); SB = lambda *a: rot(*a)
# ============================================================ body: low, broad behind, high rump
K.S, K.L, K.H = .62, .46, .92; H = K.H; K.hc = V(0, .790, .790); K.nk = [V(0, .60, .44), V(0, .70, .62)]; K.nb = K.nk[0]; hc = K.hc
K.tail = [V(0, .690, -.490), V(0, .745, -.690), V(0, .885, -.855), V(0, 1.08, -.935), V(0, 1.31, -.930), V(0, 1.54, -.80), V(0, 1.68, -.48), V(0, 1.54, -.18)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .58, -.30]); B('spine', 'hips', [0, .60, -.02]); B('chest', 'spine', [0, .55, .26]); B('neck', 'chest', K.nk[0]); B('head', 'neck', hc + V(0, -.10, -.16) * H); B('jaw', 'head', hc + V(0, -.10, .02) * H); p_ = 'hips'
for i in range(7): p_ = B(f'tail{i}', p_, K.tail[i])
RP = V(0, 1.12, -.945); B('ringsmoke', 'tail3', RP)
b.ell('chest', [0, .510, .27], [.195, .215, .235], .10, rot(-8)); b.ell('spine', [0, .545, -.01], [.205, .205, .28], .14); b.ell('hips', [0, .585, -.275], [.230, .240, .255], .12); b.ell('chest', [0, .44, .40], [.125, .135, .110], .08)
b.chain(['chest', 'neck', 'neck'], [V(0, .54, .30), V(0, .61, .46), V(0, .70, .62), hc + V(0, -.04, -.10) * H], (.185, .165, .150, .140), .10)
b.chain([f'tail{i}' for i in range(4)], K.tail[:5], (.085, .075, .075, .080, .060), .06); b.cap('hips', [0, .635, -.36], K.tail[0], .12, .085, .10)
K.fr = f_ = [V(.130, .47, .305), V(.196, .315, .215), V(.176, .130, .300), V(.180, .040, .335)]; K.bk = r_ = [V(.115, .50, -.245), V(.222, .320, -.125), V(.196, .115, -.340), V(.200, .040, -.270)]
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for n, J, par_ in (('f', f_, 'chest'), ('b', r_, 'hips')): B(n + 'a' + c, par_, J[0] * m); B(n + 'b' + c, n + 'a' + c, J[1] * m); B(n + 'c' + c, n + 'b' + c, J[2] * m)
E = lambda bn, c, r, k, R=None: b.ell(bn, c, list(r), k, R)
b.cap('faR', f_[0], f_[1], .088, .070, .06); E('faR', lerp(f_[0], f_[1], .45) + V(.016, 0, .012), (.074, .120, .098), .05, rot(-24)); b.cap('fbR', f_[1], f_[2], .066, .046, .04); E('fbR', lerp(f_[1], f_[2], .28) + V(.004, 0, -.006), (.066, .098, .074), .04, rot(20))
b.cap('baR', r_[0], r_[1], .110, .080, .08); E('baR', lerp(r_[0], r_[1], .40) + V(.026, .010, -.045), (.106, .176, .165), .07, rot(-18, 0, 8)); b.cap('bbR', r_[1], r_[2], .076, .044, .05); E('bbR', lerp(r_[1], r_[2], .30) + V(.0, 0, -.012), (.068, .100, .078), .045, rot(42)); E('bcR', r_[2] + V(0, -.012, -.008), (.036, .044, .040), .03)
K.foot('fcR', f_[2], f_[3], 1.05); K.foot('bcR', r_[2], r_[3], 1.05, front=False)
# ============================================================ head: a wedge with a round nose, a real brow and a jaw that likes to talk
Z = .425; K.nz = Z; c, e = K._c, K._e
e('head', (0, .030, -.04), (.205, .180, .225), .06); e('head', (0, .080, .100), (.122, .078, .140), .07); e('head', (.128, -.060, .035), (.090, .108, .135), .07)
b.slab('head', K.h(0, .020, .15), K.h(0, -.040, Z - .065), .094 * H, .050 * H, V(0, 1, .10), .92, .07 * H); e('head', (.032, -.068, Z - .090), (.040, .036, .070), .03); e('head', (0, -.018, Z - .010), (.036, .028, .034), .020); e('head', (.018, -.024, Z + .002), (.020, .018, .022), .010)
c('head', (.050, .096, .215), (.160, .118, .120), .020, .024, .055); e('jaw', (0, -.142, .13), (.088, .050, .145), .055); c('jaw', (0, -.142, .20), (0, -.116, Z - .115), .046, .030, .04)
b.cut('head', K.h(.122, .030, .275), V(.054, .036, .048) * H, .026 * H); b.cut('head', K.h(.023, -.022, Z + .022), V(.0090, .0075, .016) * H, .006 * H, rot(0, 26, 20)); b.cut('head', K.h(0, -.048, Z + .016), V(.0024, .020, .010) * H, .004 * H)
K.mouth(-.108, .135, Z - .02, .0080, .15, 1., -.050)
EYES['riff'] = [(-1.12, -.16), (-.64, .15), (-.02, .27), (.60, .29), (1.20, .22), (1.02, -.12), (.52, -.36), (-.08, -.43), (-.70, -.36)]
K.look('riff', at=(.110, .034, .236), look=(.50, .05, .86), size=.112, top='#4f9a06', low='#dcff52', tilt=2, slit=.34, tall=.62, iris=(.08, -.05, .66), glow=.42, white='#16121c', lid=.015, lash='#0a0810', pupil='#08060c')
h = K.h; K.freeze()
for q in ('blk', 'blk2', 'wht', 'wht2', 'tailb', 'tailw', 'gasb', 'hair', 'earin', 'earout', 'stud', 'claw', 'fluff', 'fang', 'stud2', 'tongue'): K.pal(q, ['#2a2634', '#4a445c'])
# ============================================================ the four stripes: two each side, one brush stroke each, thick at the shoulder and pointed at the end
def BA(P):  # position on the coat: z along the back, angle from the spine
    A = np.abs(P[:, 0]); y0 = np.interp(P[:, 2], [-.54, -.29, 0, .27, .45, .62, .80], [.64, .585, .545, .510, .60, .70, .76]); return P[:, 2], np.arctan2(A, P[:, 1] - y0)
def stripe(P):
    z, a = BA(P); w = .05 * np.sin(z * 9.)
    c1, w1 = np.interp(z, [-.56, -.35, -.08, .20, .42, .60, .75], [.42, .66, .78, .70, .50, .22, .0]), np.interp(z, [-.60, -.40, -.13, .15, .42, .62, .80], [.26, .23, .24, .27, .26, .30, .34])
    c2, w2 = np.interp(z, [-.45, -.27, -.05, .15, .30], [1.62, 1.50, 1.36, 1.20, 1.02]), np.interp(z, [-.47, -.33, -.10, .16, .31], [.0, .10, .15, .13, .0]); return np.maximum(w1 - np.abs(a - c1 - w), (w2 - np.abs(a - c2 - w)) * (z < .31) - (z >= .31) * .5) * .24
iswht = lambda p: stripe(np.asarray(p, float)[None])[0] > .0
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
BL = catmull([V(0, .70, .62), V(0, .64, .46), V(0, .56, .26), V(0, .570, .02), V(0, .600, -.21), V(0, .645, -.39), V(0, .690, -.490)], 100)  # from the neck to the tail
def bone_at(z): return 'neck' if z > .44 else 'chest' if z > .14 else 'spine' if z > -.16 else 'hips'
# rows of long hair from the tail to the neck, each row covers the roots of the one behind it
SQ0 = np.random.default_rng(9); NR = 10
for i in range(NR):
    t = .960 - i * .096; j = int(t * 99); z = BL[j][2]; back = smooth(.1, -.4, z); L0 = np.interp(z, [-.55, -.2, .2, .5], [.30, .27, .25, .22])
    an = np.linspace(0, 2.62, 13); an = an if i % 2 == 0 else (an[:-1] + an[1:]) / 2
    for a in an:
        p, T, n = K.aim(BL, t, a, .6)
        if a > 1.7 and -.06 < p[2] < .02: pass
        s_ = np.sin(a); low = smooth(1.2, 2.3, a); L_ = L0 * (1 + .30 * low - .14 * smooth(.5, 0, a)); d = T + V(.10 * s_, -.18 - .75 * s_ * (1 - .3 * back) - .35 * low, 0); d2 = T * (1 - .55 * low) + V(.06 * s_, -.10 - .55 * s_ - .55 * low, 0)
        lk(p, n, d, L_ * 1.06 * SQ0.uniform(.90, 1.12), .0385 * (1 - .10 * low), 'wht' if iswht(p) else 'blk', bone_at(p[2]) if a < 1.45 or abs(p[2]) < .1 else ('chest' if p[2] > 0 else 'hips'), .075 + .05 * low, d2, .60, thick=.34)
# throat and breast: a short bib in front
for i, (t, L_) in enumerate(((.20, .20), (.10, .18), (.0, .16))):
    for a in (np.linspace(1.9, np.pi, 5) if i % 2 == 0 else np.linspace(2.05, 2.95, 4)): p, T, n = K.aim(BL, t, a, .5); lk(p, n, V(.08, -1, -.28), L_, .040, 'blk', bone_at(p[2]), .08, V(0, -1, -.35), .5, thick=.34)
# trousers and elbow feathers
for i, y in enumerate((.50, .44, .38, .32)):
    for x, k in ((.02, .9), (.10, 1.), (.17, .9)): p, n = K.hit(V(.06 + x, y + .01, -.285), V((x - .07) * 6, 0, -1), .5); lk(p, n, V(x * 1.0, -1, -.55), (.20 - .018 * i) * k, .042, 'blk', 'baR', .10, V(0, -1, -.40), .5)
for o, bn, L_ in ((f_[1] + V(0, .05, 0), 'faR', .15), (f_[1] + V(0, -.01, 0), 'fbR', .13), (lerp(f_[1], f_[2], .4), 'fbR', .11), (lerp(r_[1], r_[2], .55), 'bbR', .12)):
    for x in (0., .6, -.5): p, n = K.hit(o, V(x, 0, -1), .3); lk(p, n, V(.03 + .1 * x, -1, -.45), L_ * (1 - .2 * abs(x)), .032, 'blk', bn, .12, V(.03, -1, -.5), .35, thick=.34)
for i, (y, z) in enumerate(((.47, .30), (.45, .22), (.41, .32), (.39, .24), (.35, .28))): p, n = K.hit(V(.10, y, z), V(1, 0, .15), .3); lk(p, n, V(.03, -1, -.35), .15, .038, 'blk', 'faR', .06, V(0, -1, -.45), .8, thick=.34)
# cheeks: two fans of pointed hair that frame the face
for r, (z0, k, pal) in enumerate(((-.150, 1.15, 'blk'), (-.070, .92, 'fluff'))):
    for i in range(7 - r):
        u = (i + .5 * r) / 6.2; y = lerp(.070, -.165, u); dx, dy, L_ = [np.interp(u, [0, .35, .7, 1], q) for q in ((.80, 1.0, .84, .34), (.42, .02, -.55, -1.0), (.17, .25, .25, .18))]; p, n = K.hit(h(.02, y, z0 - .04 * u), V(1, 0, -.05), .4); lk(p, unit(n + V(0, 0, .8)), V(dx, dy, -.66), L_ * k, .034 * k, pal, 'head', .08, V(dx * .42, dy * .8, -1.), -1., thick=.34)
# ============================================================ tail: four bands of long hair, black and white in turn, the last one already lets go as gas
TL = catmull(K.tail[:5], 100)
for i in range(12):
    t = .01 + i * .062; band_ = (i + 1) // 3; pal = ('tailb', 'tailw')[band_ % 2] if i < 11 else 'gasb'; g = np.interp(i, [0, 4, 10, 11], [.24, .26, .24, .22]); m = 7; an = np.linspace(0, np.pi, m) if i % 2 == 0 else np.linspace(0, np.pi, m)[:-1] + np.pi / (m - 1) / 2; j = min(94, int(t * 99) + 26)
    for a in an: p, T, n = K.aim(TL, t, a, .3); T2 = unit(TL[j + 4] - TL[j - 4]); lk(p, n, T + n * .25, g, .052, pal, f'tail{min(3, int(t * 4))}' if t > .04 else 'hips', np.interp(i, [0, 5, 11], [.18, .30, .34]), T2 * 1.3 + n * .14, -.1, .010, thick=.36)
# ============================================================ the hair: a fan of spikes that grows out of the white blaze. No two alike, combed up with a paw and a lot of confidence
def hair(root, d, side, L_, w, flat=.52, m=15, sg=14):
    d = unit(V(*d)); s_ = unit(np.cross(V(0, 1, .2), d)) if abs(d[0]) < .2 else unit(np.cross(d, V(0, 0, 1))); t = np.linspace(0, 1, m); r0 = np.asarray(root, float); fw = unit(d * V(0, 1, 1)); bk = unit(V(0, d[2], -d[1])); C = r0 + d * (t * L_ - .035)[:, None] + V(1, 0, 0) * (side * L_ * t ** 2)[:, None] - unit(np.cross(V(1, 0, 0), d)) * (-.10 * L_ * t ** 2.2)[:, None]
    T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(1, 0, 0))); q = np.cross(u, T); W = PchipInterpolator([0, .10, .30, .60, .85, 1], [.80, .98, 1., .62, .22, .004])(t) * w; a = np.arange(sg) / sg * 6.283; g = 1 + .10 * np.cos(a * 5 + .6)
    v = (C[:, None] + u[:, None] * ((W[:, None] * g * np.cos(a)))[..., None] + q[:, None] * ((W[:, None] * g * np.sin(a) * flat))[..., None]).reshape(-1, 3); f = np.array([k for i in range(m - 1) for j in range(sg) for k in ([i * sg + j, (i + 1) * sg + j, i * sg + (j + 1) % sg], [i * sg + (j + 1) % sg, (i + 1) * sg + j, (i + 1) * sg + (j + 1) % sg])]); z = v[f[sg * 6]]; f = f if np.dot(np.cross(z[1] - z[0], z[2] - z[0]), z.mean(0) - C[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, sg) * .999 + 2 * K.T('hair'), np.tile(a / 6.283, m)]), 8, 'head', False))
for i, (z, x, ang, L_, w, sd) in enumerate(((.125, .000, 44, .25, .056, .16), (.070, .010, 24, .41, .076, .08), (.010, -.008, 5, .54, .088, -.05), (-.055, .010, -15, .57, .090, .07), (-.115, -.008, -36, .48, .082, -.04), (-.165, .006, -57, .37, .068, .06), (-.200, .000, -78, .26, .052, .0),
        (.085, -.040, 34, .24, .044, -.30), (.030, .046, 14, .32, .052, .26), (-.030, -.048, -6, .36, .054, -.28), (-.085, .048, -26, .34, .052, .28), (-.140, -.044, -48, .28, .046, -.26))):
    p, n = K.hit(h(x, .05, z), V(x * .6, 1, 0), .4); a = np.radians(ang); hair(p, V(x * 2.2, np.cos(a), np.sin(a)), sd, L_ * H, w * H)
# a collar of short white hair hides the roots
for x, z, L_ in ((.030, .150, .13), (.055, .100, .15), (.066, .045, .16), (.070, -.010, .17), (.070, -.065, .17), (.066, -.120, .18), (.050, -.170, .18), (.0, .175, .11)): p, n = K.hit(h(x, .05, z), V(x * 1.2, 1, 0), .4); lk(p, n, V(-x * 2.4, .55, -.55), L_ * H * .9, .030, 'wht2', 'head', .16, V(-x * 1., .95, -.40), -.2, .008, thick=.36)
# ============================================================ ears: small, round, low on the skull. One of them has a stud
def ear(base, tip, w, face, cup=.42, m=18, th=.26):
    a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = np.linspace(0, 1, m); W = np.interp(t, [0, .2], [.84, 1.]) * np.sqrt(np.clip(1 - np.clip((t - .42) / .58, 0, 1) ** 2.2, 0, 1)) * w * H; C = a + d * (t * Le)[:, None] - f * (.12 * Le * t * (1 - t) * 2)[:, None]; X_ = np.linspace(-1, 1, 9); v, tt, xx, fc = [], [], [], []
    for sd in (1, 0):
        for x in X_: dep = -cup * W * (1 - np.abs(x) ** 2.2) if sd else -(cup + th) * W * (1 - np.abs(x) ** 2.6); v.append(C + s_[None] * (W * x)[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(8):
            for j in range(m - 1): q, r = (sd * 9 + i) * m + j, (sd * 9 + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[8 * 4]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, 'head', True)); return C, W, f, s_
C_, W_, f_e, s2 = ear((.150, .098, -.045), (.262, .212, -.080), .078, (.36, .05, 1.))
for x, L_, k in ((-.5, .55, .20), (0., .62, .0), (.5, .5, -.20)): lk(C_[1] + s2 * W_[1] * x - f_e * W_[1] * .22, f_e, C_[-1] - C_[1] + s2 * k * .10, L_ * .12, .018, 'fluff', 'head', .05, C_[-1] - C_[1] - s2 * k * .22, -1., 0., thick=.3)
for i, x, r in ((11, .66, .0175), (7, .86, .0100), (4, .92, .0085)): K.ball(C_[i] + s2 * W_[i] * x + f_e * W_[i] * (.20 - .42 * (1 - x ** 2.2)) + f_e * r * .35, r, 'stud' if i == 11 else 'stud2', 'head', mirror=False)
grow(); K.claw(.72)
for x, y, zz, L_ in ((.050, -.098, .290, .034),): o = h(x, y, zz); p, n = K.hit(h(0, y + .004, zz - .02), V(1, 0, .55), .4); b0 = p - n * .008 + V(0, .006, 0); K.hard2([b0, b0 - V(0, L_ * H * .6, 0) + n * .003, b0 - V(0, L_ * H * 1.1, 0) - n * .001], [.0085, .0066, .0006], 'fang', 'head', n=9, seg=9)
K.ball(h(0, -.120, .222), .044 * H, 'tongue', 'jaw', mirror=False, sq=(.92, .42, 2.0), R=rot(-4))
# ============================================================ paint
RAMP = dict(blk=['#1c1826', '#2b2537', '#3f374f', '#7a6f98'], blk2=['#17141d', '#231f2e', '#332d42', '#4b4460'], fluff=['#262033', '#40384f', '#6c6284', '#a59bbe'], wht=['#aaa5ba', '#d9d6e2', '#f4f2f7', '#ffffff'], wht2=['#b9b3c8', '#ece9f1', '#faf9fc', '#ffffff'], tailb=['#1c1826', '#2b2537', '#3f374f', '#746a92'], tailw=['#8f8aa2', '#dcd9e5', '#f5f3f8', '#ffffff'], gasb=['#8f8aa2', '#e4e4e6', '#eef6d8', '#cdf57a'])
def hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .66); em = np.zeros((n, 3)); nm_ = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm_) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; q = nm_[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if q in RAMP:
            st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); g = ramp(RAMP[q], np.clip(T + .06 * (st_ - .5) + .05 * (ax_ - .4), 0, 1)); g = g * (.55 + .45 * smooth(.02, .34, T)[:, None]) * (1 - .16 * (1 - st_) * smooth(1., .6, T))[:, None]; c[z] = g; hm[z] = .0018 * st_
            if q == 'gasb': em[z] = g * (.25 * smooth(.6, 1., T))[:, None]
        elif q == 'hair':
            s_ = .5 + .32 * np.cos(x1 * 6.283 * 3 + 2 * T) + .18 * np.cos(x1 * 6.283 * 7 + 4 * T); g = ramp(['#cfc9da', '#f7f5fa', '#ffd3e6', '#ff7dbb', '#ff3f9c', '#ff2a8e'], np.clip(T * 1.02 + .07 * (s_ - .5), 0, 1)); g = g * (1 - .16 * s_ * smooth(1., .7, T))[:, None]; c[z] = g; em[z] = g * (.16 * smooth(.45, 1., T))[:, None]; hm[z] = -.0022 * s_; r[z] = .5
        elif q == 'earin': g = mix(X('#d98aa6'), X('#4a2536'), smooth(.62, .05, 1 - ax_) * .5 + smooth(.55, .0, T) * .6); c[z] = mix(g, X('#2a2434'), smooth(.78, .92, ax_))
        elif q == 'earout': c[z] = mix(X('#1b1822'), X('#2c2737'), smooth(.1, .8, T))
        elif q == 'stud': c[z] = X('#ff4aa4'); em[z] = X('#ff4aa4') * .75; r[z] = .15
        elif q == 'stud2': c[z] = X('#e9e6f0'); r[z] = .2
        elif q == 'tongue': c[z] = mix(X('#b8476a'), X('#ee7f9c'), smooth(.4, .9, T)); r[z] = .4
        elif q == 'fang': c[z] = X('#fbf6ea'); r[z] = .3
        else: c[z] = mix(X('#3c3648'), X('#b5adc4'), smooth(.05, .8, T)); r[z] = .38
    return c, hm, r, em
K._hard = hard
def headmask(q):  # white blaze from the nose into the hair, and one flash under each eye like stage paint
    ax = np.abs(q[:, 0]); w = np.interp(q[:, 2], [-.30, -.12, .06, .20, .33, .44], [.085, .080, .062, .036, .017, .0]); a = smooth(.006, -.006, ax - w) * (q[:, 1] > .0); pts = catmull(np.array([(.120, -.034, 0), (.160, -.020, 0), (.205, .030, 0), (.186, -.030, 0), (.158, -.044, 0), (.120, -.034, 0)]), 90)[:-1, :2]
    return a
nose = lambda A, N, q, P: (smooth(.054, .049, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1], q[:, 2]] - V(0, -.012, Z + .008)) * V(1, 1.25, 1.0), axis=1)), '#3a2430', 0.)
strp = lambda A, N, q, P: (smooth(-.010, .012, stripe(A)) * (A[:, 1] > .30) * smooth(.70, .60, A[:, 2]), '#f1eff5', 0.)
lids = lambda A, N, q, P: (smooth(1.12, .92, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.116, .058, .258)) / V(.100, .042, .08), axis=1)) * .92 * smooth(.046, .062, np.abs(q[:, 0])), '#7a5fae', 0.)
muz = lambda A, N, q, P: (smooth(.02, -.05, q[:, 1]) * smooth(.24, .40, q[:, 2]) * .75, '#75698a', 0.)
sole = lambda A, N, q, P: (smooth(.05, .0, P[:, 1]) * smooth(-.3, -.8, N[:, 1]), '#6b4a5a', 0.)
plane = lambda A, N, q, P: (np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.150, -.062, .19)) / V(.075, .050, .13), axis=1)) ** 2.2) * .60, '#6a5f80', 0.)
maskd = lambda A, N, q, P: (np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.112, .034, .25)) / V(.115, .060, .12), axis=1)) ** 4) * .75, '#15121d', 0.)
K.coat('#29243a', '#332d42', '#3d364c', 'fur', .040, 1.1, tone=.26, gap=.40, nose=None, mouthc='#29243a', rough=.70, marks=[strp, muz, plane, maskd, lids, lambda A, N, q, P: (headmask(q), '#f3f1f6', 0.), nose, sole], sizef=lambda q: np.where(np.linalg.norm((q - hc) / H - V(0, 0, .14), axis=1) < .46, .015, np.interp(q[:, 1], [.10, .40, .80], [.018, .030, .040])))
skin0 = K._skin
SOLID = K.base[K.base[:, -1] > 0]
def skin1(P, N):
    c, hm, ro, em = skin0(P, N); q = K.hp(P); a = nose(None, None, q, P)[0]; hm = hm * (1 - a); ro = lerp(ro, .28, a); bz = headmask(q); hm = hm * (1 - .75 * bz); m = (q[:, 2] > .02) & (q[:, 2] < Z + .02) & (np.abs(P[:, 1] - K.my(P)) < .030 * H) & (np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.023, -.022, Z + .01)), axis=1) > .035)
    if m.any(): d = -field(SOLID, P[m]); w = smooth(.0035, .0075, d); g = ramp(['#6a2240', '#40122a', '#1e0915'], np.clip(d / .05, 0, 1)); c[m] = mix(c[m], g, w); hm[m] *= 1 - w; ro[m] = lerp(ro[m], .4, w); lip = smooth(.012, .002, np.abs(d)) * (1 - w) * smooth(.010, .004, np.abs(P[m][:, 1] - K.my(P[m])) / H); c[m] = c[m] * (1 - .5 * lip)[:, None]
    return c, hm, ro, em
K._skin = skin1
# ============================================================ the gas: its own soft solid, a rope of billows that twists up from the tail, rolls over and curls in on itself
SQ = np.random.default_rng(4); CL = catmull([V(0, .94, -.895), V(0, 1.10, -.940), V(.03, 1.30, -.955), V(.07, 1.52, -.87), V(.08, 1.70, -.63), V(.04, 1.77, -.35), V(-.02, 1.70, -.09), V(-.05, 1.54, .03), V(-.05, 1.40, .00), V(-.04, 1.34, -.09)], 400); CT = np.linspace(0, 1, 400); CR = PchipInterpolator([0, .10, .22, .38, .54, .68, .80, .91, 1.], [.075, .120, .170, .212, .238, .228, .190, .145, .105])
CTn = unit3(np.gradient(CL, axis=0)); CU = unit3(np.cross(CTn, V(1, 0, 0))); CQ = np.cross(CU, CTn); RR_ = .300; RA = unit(CTn[int(.10 * 399)] + V(.20, 0, .26)); RC = CL[int(.115 * 399)]
# billows in three sizes, each one sits on the shoulder of a bigger one. The big ones stay smooth, the small ones crowd on the outer edge where the gas meets the air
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
def fib(n, ph): i = np.arange(n) + .5; y = 1 - 2 * i / n; r = np.sqrt(1 - y * y); a = i * 2.39996 + ph; return np.c_[r * np.cos(a), y, r * np.sin(a)]
PF, LV, OUT_ = [], [], []
def puff(c, r, k, lv, o): PF.append((*c, r, k)); LV.append(lv); OUT_.append(o)
ts = [.03]; 
while ts[-1] < .985: ts.append(ts[-1] + CR(ts[-1]) * .98 / 2.62)
L1 = [(CL[int(min(t, 1) * 399)] + CU[int(min(t, 1) * 399)] * CR(min(t, 1)) * .10 + V((-1) ** i * .24, 0, 0) * CR(min(t, 1)), CR(min(t, 1)), min(t, 1)) for i, t in enumerate(ts)]
for c, r, t in L1: puff(c, r, r * .30, 1, c)
IN_ = lambda c: _puffs(np.asarray(c, float)[None], np.array(PF))[0, 0]
L2 = []
for i, (c, r, t) in enumerate(L1):
    j = int(t * 399)
    for d in fib(11, i * 1.1):
        ou = d @ CU[j]; r2 = r * SQ.choice([.36, .50, .66]) * SQ.uniform(.92, 1.08) * (1 + .10 * ou); q = c + d * (r * 1.02 - r2 * .50)
        if IN_(q) > -r2 * .62 and (ou > -.5 or SQ.uniform() < .4) and t < .90: L2.append((q, r2, d, ou, t))
for q, r2, d, ou, t in L2: puff(q, r2, r2 * .26, 2, q)
for i, (c, r, d0, ou, t) in enumerate(L2):
    if ou < -.05 or r < .055 or t > .84: continue
    for d in fib(8, i * 1.7):
        if d @ d0 < .10: continue
        r3 = r * SQ.uniform(.32, .56); q = c + d * (r * 1.02 - r3 * .45)
        if IN_(q) > -r3 * .50 and SQ.uniform() < .15 + .75 * ou: puff(q, r3, r3 * .24, 3, q)
for q, r in ((V(.10, 1.97, -.93), .046), (V(.13, 1.99, -1.10), .026)): puff(q, r, r * .3, 3, q); puff(q + V(.5, -.45, .4) * r, r * .72, r * .3, 3, q)
PF, LV, OUT_ = np.array(PF), np.array(LV), np.array(OUT_); PBIG = PF[LV < 3]; print('billows', len(L1), len(L2), len(PF))
def warp(P, a=.030): return P + a * (np.stack([noise3(P + k, 4.6, 2) for k in (3., 17., 31.)], 1) - .5) * 2 + a * .42 * (np.stack([noise3(P + k, 13., 2) for k in (5., 19., 37.)], 1) - .5) * 2
def gasf(P): return _puffs(warp(P), PF)[:, 0]
KT = cKDTree(CL)
def tube(P): d, j = KT.query(P, workers=2); return CT[j], d
def mesh_of(fn, C, res, tris, pad):
    from skimage.measure import marching_cubes
    lo, hi = (C[:, :3] - C[:, 3:4]).min(0) - pad, (C[:, :3] + C[:, 3:4]).max(0) + pad; n = np.ceil((hi - lo) / res).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); o = fn(g).reshape(n); o[[0, -1]] = 1; o[:, [0, -1]] = 1; o[:, :, [0, -1]] = 1; v, f, _, _ = marching_cubes(o, 0.); v = v * res + lo; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=4); v = v.astype(float); a, b_, c_ = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    if np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum() < 0: f = f[:, ::-1]
    return v, f.astype(np.int64)
def wt(P, bi):
    t, _ = tube(P); W = np.zeros((len(P), len(bi)), np.float32); s_ = np.interp(t, [0, .16, .36, .56, .78], [2, 3, 4, 5, 6]); i = np.minimum(s_.astype(int), 5); u = s_ - i
    for k in range(2, 7): W[:, bi[f'tail{k}']] = np.where(i == k, 1 - u, 0) + np.where(i + 1 == k, u, 0)
    return W
GR = ['#3f6a58', '#4f8a3c', '#8bcf24', '#b4ee3a', '#dcfb7c', '#fbffd8']
def gaspaint(P, N):
    F = gasf; o = np.zeros(len(P)); q = _puffs(warp(P), PF); i = q[:, 1].astype(int); t = tube(P)[0]
    for dd in (.012, .035, .08): o += (1 - np.clip(F(P + N * dd) / dd, 0, 1)) / 3
    rel = ((P - PF[i, :3]) / PF[i, 3:4]) @ unit(V(.25, 1, .25)); w = noise3(P, 5., 3) - .5; x = np.clip(.46 + .20 * N[:, 1] + .13 * rel + .06 * (LV[i] - 2) - .62 * o + .22 * w + .10 * (t - .5), .24, 1); c = ramp(GR, x); return c, c * (.16 + .22 * smooth(.3, .9, x))[:, None]
def baked(v, f, S, fn, name, bi, **k):
    n = kit.normals(v, f); mi, f2, uv = kit.unwrap(v, f, n, S); v, n = v[mi], n[mi]; O, MK = kit.raster(uv, f2.astype(np.int64), np.concatenate([v, n], 1).astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), unit3(O[m][:, 3:6].astype(float)); r = fn(P, N)
    def im(a): z = np.zeros((S, S, a.shape[1])); z[m] = a; return kit.bleed(z, MK) if a.shape[1] == 3 else np.dstack([kit.bleed(np.repeat(z, 3, 2), MK)[..., :1]])
    pic = lambda a: Image.fromarray((srgb(im(a)).clip(0, 1) * 255 + .5).astype(np.uint8)); col = pic(r[0])
    if len(r) > 2: col = Image.fromarray(np.dstack([np.asarray(col), (im(r[2][:, None])[..., 0].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
    print(name, len(f), 'tris'); return dict(name=name, v=v, n=n, uv=uv, f=f2, w=wt(v, bi), color=col, emit=pic(r[1]), rough=.95, **k)
def gas(bn, bi, one, S): return baked(*mesh_of(gasf, PF, .017 if os.environ.get('LOOK') else .0100, 17000, .06), 1024, gaspaint, 'gas', bi)
def hazepaint(P, N, lo=.06, hi=.46): w = noise3(P + 9, 3.4, 3); a = smooth(.40, .66, w) * hi + lo; c = np.tile(X('#d9ff86'), (len(P), 1)); return c, c * .22, a
def haze(bn, bi, one, S): return baked(*mesh_of(lambda g: _puffs(g, PBIG)[:, 0] - .032 - .07 * (noise3(g, 4., 2) - .5), PBIG, .024, 4000, .12), 512, hazepaint, 'haze', bi, blend=True)
RU = unit(np.cross(RA, V(1, 0, 0))); RW = np.cross(RA, RU); a_ = np.arange(40) / 40 * 6.283; RP_ = np.c_[RC + (RU * np.cos(a_)[:, None] + RW * np.sin(a_)[:, None]) * (RR_ * (1 + .03 * np.cos(2 * a_ + .4)))[:, None] + RA * (.008 * np.cos(3 * a_))[:, None]  , .060 * (1 + .22 * np.cos(a_ - 2.2) + .10 * np.cos(3 * a_ + 1.)), np.full(40, .02)]
def ringf(P): d = P - RC; y = d @ RA; q = d - y[:, None] * RA; r = np.linalg.norm(q, axis=1); A = np.arctan2(q @ RW, q @ RU); B_ = np.arctan2(y, r - RR_); return _puffs(warp(P, .022), RP_)[:, 0] - .007 * np.cos(A * 7 + B_ + 1.1 * np.sin(2 * A)) * smooth(.0, .02, np.hypot(y, r - RR_))
def ringpaint(P, N):  # it rolls into itself: soft lines wind round the tube
    d = P - RC; y = d @ RA; q = d - y[:, None] * RA; r = np.linalg.norm(q, axis=1); A = np.arctan2(q @ RW, q @ RU); B_ = np.arctan2(y, r - RR_); k = .5 + .5 * np.cos(A * 7 + B_ + 1.1 * np.sin(2 * A)); x = np.clip(.46 + .22 * N[:, 1] + .20 * (k - .5) + .16 * (noise3(P, 9., 3) - .5) * 2, 0, 1); c = ramp(GR, x); return c, c * (.18 + .22 * smooth(.3, .9, x))[:, None]
def onring(d, bi): W = np.zeros((len(d['v']), len(bi)), np.float32); W[:, bi['ringsmoke']] = 1; d['w'] = W; return d
def smokering(bn, bi, one, S): return onring(baked(*mesh_of(ringf, RP_, .010, 3600, .05), 256, ringpaint, 'smokering', bi), bi)
def ringhaze(bn, bi, one, S): return onring(baked(*mesh_of(lambda g: _puffs(g, RP_)[:, 0] - .030 - .06 * (noise3(g, 6., 2) - .5), RP_, .016, 1600, .10), 256, lambda P, N: hazepaint(P, N, .26, .34), 'haze2', bi, blend=True), bi)
import hero; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k): c, e = _ep(x, y, shape, **{**k, 'spark': 0.}); ix, iy, ir = k['iris']; q = np.maximum(smooth(1.05, .88, np.hypot((x - ix + .24) / .105, (y - iy - .06) / .095)), .7 * smooth(1.1, .85, np.hypot((x - ix - .20) / .05, (y - iy + .16) / .045))) * (c[..., 3] > .5); return np.dstack([mix(c[..., :3], V(1, 1, 1), q), c[..., 3]]), mix(e, V(1, 1, 1), q)
hero.eye_paint = eye_paint
K.extra = [gas, smokering, haze, ringhaze]; _wg = kit.write_glb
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
K.pose = dict(spine=[-.03, 0, 0], chest=[-.05, .06, 0], neck=[-.04, .14, 0], head=[.10, .24, .08], jaw=[.10, 0, 0])
plant('f', 'R', .12, .0, .19, .62); plant('f', 'L', -.03, .0); plant('b', 'R', -.05, .01); plant('b', 'L', .10, -.01)
K.save(res=.0068, tris=38000, head_tex=1.8)
