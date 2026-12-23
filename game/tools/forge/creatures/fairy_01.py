"""FAIRY 1, leader. LAPELUNE, the Midsummer Dancer (lapin = rabbit, lune = moon).
ONE IDEA: every clear midsummer night a door opens in the meadow and she comes dancing out of it; the back half of her is still the night on the other side.
BODY: a hare made of dusk. Face and breast are pearl, the shoulders blush, the haunches are deep night with drifting stars, and from her rump the night streams on as long veils, back into the sky she came from.
Her legs thin out into moonlit mist; she never touches the ground, only rings of light open where her toes point.
CANNOT BE: the small moon followed her out and floats between her ears; the door shows a sky that is not ours.
HARE: the long ears (now moth wings with the night inside), the big round haunch, the tucked waist, the short split-lipped face, the habit of standing still and listening, one paw raised.
WHY FAIRY: hares really dance in dusk meadows where fairy rings of toadstools grow; the frame of her door is such a ring, thick with petals on one side and thin on the other, so it is also a waxing moon.
SHAPE MOTIF: the crescent (eyes, brow mark, ears, door, veils). FLOW: from the toes up the S of breast, neck and head, out over the ears, down the back and away through the veils.
COLOUR: pearl to rose to violet to night along the body, one gold accent (moon, toadstools, the crescent in the eye)."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
GLOW = '#c9a6ff'; TAU = 2 * np.pi; D = np.radians
class Moon(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        """Petals: thin silk. Fine veins run from root to tip, the edge is paler where the light comes through."""
        c, hm, ro, em = super()._pal(p, t, x, P, N, wob)
        if p.get('silk'):
            v = np.abs(((x * (4.6 - 1.6 * t) + .5) % 1) - .5) * 2; v = smooth(.80, 1., v) * smooth(.02, .20, t) * smooth(1., .72, t) * smooth(.05, .16, x); c = mix(c, c * .5 + .5 * hexc('#ffffff'), v * p['silk']); hm = hm + .0007 * v; em = em * (1 + .5 * x)[:, None]
        return c, hm, ro, em
    def _eyes(s, iris, one, S=512):
        """The painted light in the eye is the only one: a matt surface keeps the sun from greying the pupil."""
        q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0022; return q
K = Moon('fairy_01'); b = K.b; B = b.bone
hx = lambda c: '#%02x%02x%02x' % tuple(int(round(q)) for q in np.clip(c, 0, 255)); rgb_ = lambda c: V(*[int(c[i:i + 2], 16) for i in (1, 3, 5)])
def steps(name, n, stops, **k):
    """n palettes that fade from the first stop to the last. A stop is (root, middle, tip)."""
    for i in range(n): q = i / (n - 1) * (len(stops) - 1); j = min(len(stops) - 2, int(q)); K.pal(f'{name}{i}', [hx(lerp(rgb_(u), rgb_(v), q - j)) for u, v in zip(stops[j], stops[j + 1])], **k); K.pals[f'{name}{i}']['silk'] = .45
steps('m', 9, [('#f7eff7', '#fdf3f8', '#fbdfeb', '#f3b5d0'), ('#f8eef6', '#fdeaf2', '#f7c6dc', '#e38fbd'), ('#fbeff6', '#fbdcea', '#efabce', '#ab78cc')], rim='#ffffff', rimw=.06, glow=(.02, .10))
steps('v', 9, [('#fdf1f7', '#fce6f0', '#f0b4d6', '#a77bd8'), ('#fcecf4', '#fad8e8', '#e6a2d0', '#8d5cc6'), ('#fbe6f0', '#f8d0e3', '#e3a0cd', '#9a68cc')], rim='#fff4fb', rimw=.05, glow=(.05, .20))
K.pal('fur', ['#fbf6fb', '#fdfafd', '#ffffff']); K.pal('claw', ['#b98aa4', '#ecd3dd']); K.pal('whisk', ['#ffffff', '#efe2f0']); K.pal('twig', ['#fbe9f1', '#e9c4de', '#c79bd6', '#ecd6ea'], glow=.05)
K.pal('stem', ['#efdcec', '#fff8ee'], glow=(.0, .25)); K.pal('cap', ['#ffd27a', '#ffe2a0', '#fff6e8', '#f6b9d2', '#e58ab8', '#c56aae'], glow=(.80, .04)); K.pal('wart', ['#fffaf2'], glow=.12)
K.pal('bloom', ['#f7a8cb', '#ffdfea', '#ffffff'], rib='#f7a0c6', rimw=.08, glow=(.30, .14)); K.pal('heart', ['#ffc14e', '#ffe9a8'], glow=.75)

# ================================================================ the body: long neck, tucked waist, big round haunches, legs like a dancer's
K.S, K.L, K.H = .95, .45, 1.06; H = K.H; h = K.h; K.alive = .05; K.shade = (.80, .68, .88); HC = K.hc = V(0, 1.330, .475)
NK = [V(0, .985, .325), V(0, 1.095, .378), V(0, 1.185, .395)]; K.nk = NK; K.nb = NK[0]; PH = V(0, .770, -.330)
B('root', None, [0, 0, 0]); B('hips', 'root', PH); B('spine', 'hips', [0, .835, -.09]); B('chest', 'spine', [0, .845, .125]); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.07, -.09)); B('jaw', 'head', h(0, -.09, .03))
b.ell('hips', [0, .780, -.370], [.170, .212, .228], .10, rot(-10)); b.cap('spine', [0, .845, -.24], [0, .850, .05], .150, .134, .12); b.ell('chest', [0, .850, .165], [.142, .190, .205], .08, rot(-16)); b.ell('chest', [0, .905, .285], [.112, .152, .118], .08, rot(-24))
b.chain(['chest', 'neck', 'neck1', 'neck1'], [V(0, .935, .295), NK[0], NK[1], NK[2], h(0, -.03, -.075)], (.130, .110, .092, .084, .088), .09)
FR = [V(.094, .835, .240), V(.116, .590, .130), V(.090, .325, .235), V(.086, .034, .265)]; BK = [V(.112, .755, -.330), V(.190, .560, -.060), V(.156, .325, -.500), V(.152, .034, -.420)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al_ = lambda a, c: align(c - a)
b.ell('chest', [.090, .885, .222], [.046, .150, .098], .06, rot(-22, 0, 8)); b.cap('faR', FR[0], FR[1], .056, .036, .05); b.ell('faR', lerp(FR[0], FR[1], .36) + V(.004, 0, -.010), [.047, .140, .068], .045, al_(FR[0], FR[1])); b.cap('fbR', FR[1], FR[2], .035, .0235, .03); b.ell('fbR', lerp(FR[1], FR[2], .24) + V(.002, 0, .004), [.034, .110, .041], .03, al_(FR[1], FR[2]))
b.ell('fcR', FR[2] + V(0, 0, .002), [.026, .034, .028], .015); b.cap('fcR', FR[2], lerp(FR[2], FR[3], .55), .0225, .0165, .014); b.cap('fcR', lerp(FR[2], FR[3], .55), FR[3], .0165, .0050, .010)
b.ell('baR', lerp(BK[0], BK[1], .42) + V(-.004, .010, -.024), [.112, .250, .200], .08, al_(BK[0], BK[1])); b.ell('baR', lerp(BK[0], BK[1], .46) + V(-.002, -.060, -.080), [.080, .105, .110], .07, al_(BK[0], BK[1])); b.ell('bbR', BK[1] + V(-.004, -.006, -.004), [.052, .060, .056], .05); b.cap('bbR', BK[1], BK[2] + V(0, .010, .008), .052, .0245, .04); b.ell('bbR', lerp(BK[1], BK[2], .38) + V(-.006, .010, .004), [.048, .175, .066], .04, al_(BK[1], BK[2]))
b.ell('bcR', BK[2] + V(0, .002, -.006), [.027, .040, .034], .018); b.cap('bcR', BK[2], lerp(BK[2], BK[3], .55), .0250, .0180, .016); b.cap('bcR', lerp(BK[2], BK[3], .55), BK[3], .0180, .0050, .010); K.claws = []; K.nos = []
# ================================================================ the head: a short soft wedge, big eyes that look forward, a small split muzzle
c_, e_ = K._c, K._e; K.nz = .32
e_('head', (0, .040, -.030), (.142, .142, .168), .06); e_('head', (0, .062, .070), (.108, .088, .118), .07); c_('head', (0, .026, .115), (0, -.026, .238), .080, .050, .06); e_('head', (.076, -.048, .046), (.080, .084, .104), .06)
e_('head', (.022, -.058, .246), (.032, .032, .040), .024); e_('head', (0, -.024, .284), (.0205, .0145, .0145), .011); e_('jaw', (0, -.096, .125), (.046, .034, .100), .05); e_('jaw', (0, -.088, .208), (.025, .021, .040), .026)
EA, EL, ET_ = (.096, .030, .122), (.74, .07, .67), 7; ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); eu, ev = eu * np.cos(D(ET_)) + ev * np.sin(D(ET_)), ev * np.cos(D(ET_)) - eu * np.sin(D(ET_)); ER_ = np.stack([eu, ev, ed], 1)
ep = K.drop(b.arrays(), [h(*EA)], ed)[0]; b.ell('head', ep + (ed * .032 + ev * .006) * H, V(.104, .080, .034) * H, .050 * H, ER_, -1); b.ell('head', ep - ed * .0730 * H, V(.099, .086, .0665) * H, .008 * H, ER_)
b.cut('head', h(0, -.056, .292), np.array([.0020, .015, .014]) * H, .008 * H); b.cut('head', h(.0145, -.026, .294), np.array([.0056, .0024, .007]) * H, .0035 * H, rot(0, 24, -34)); K.my = lambda P: K.hc[1] + (-.086 + .006 * np.clip((K.hc[2] + .25 * K.H - P[:, 2]) / (.08 * K.H), 0, 2) ** 2) * K.H
EYES['lune'] = [(-1.04, -.30), (-.72, .20), (-.14, .50), (.46, .56), (1.14, .36), (.88, -.18), (.38, -.52), (-.24, -.60), (-.78, -.50)]
K.look('lune', at=EA, look=EL, size=.086, top='#1b0d4a', low='#e48ad0', tilt=ET_, lid=0, iris=(.02, -.01, .60), lash='#2a1450')
def moon_eye(x, y, shape, **k):
    """Dusk inside the eye, and a crescent moon for an iris around a wide dark pupil."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy = .03, -.01; dx, dy = x - ix, y - iy
    c = ramp(['#ffb3d6', '#c884e2', '#7a4fc6', '#2f1b7a', '#160b46'], np.clip((dy + .55) / 1.05, 0, 1).ravel()).reshape(*n, 3); e = c * .34
    r = np.hypot(dx, dy) / .50; halo = np.exp(-np.clip(r - 1, 0, 9) / .16) * .5; c = mix(c, hexc('#ffe9c4'), halo * .55); e = mix(e, hexc('#ffd9a0') * .5, halo * .6); m = smooth(1.03, .97, r); g = ramp(['#fffdf0', '#ffe9a8', '#ffc861'], np.clip((dy + .5) / .9, 0, 1).ravel()).reshape(*n, 3); c = mix(c, g, m); e = mix(e, g * .85, m)
    r2 = np.hypot(dx - .075, dy - .085) / .405; p = smooth(1.04, .97, r2); pc = mix(np.broadcast_to(hexc('#0b0530'), c.shape), hexc('#3a2494'), smooth(-.05, -.40, dy - .085) * .8); c = mix(c, pc, p); e = mix(e, pc * .35, p)
    for sx, sy, sr in ((-.70, -.16, .030), (.70, .16, .034), (.60, -.24, .020), (-.52, .12, .020)): s_ = np.exp(-(np.hypot(x - sx, y - sy) / sr) ** 2); c = mix(c, V(1, 1, 1), s_ * .9); e = mix(e, V(1, 1, 1), s_ * .8)
    sh = smooth(-.26, .0, d) * smooth(-.05, .28, y); c = c * (1 - .50 * sh)[..., None]; e = e * (1 - .60 * sh)[..., None]
    for hx_, hy_, a_, b_ in ((-.105, .195, .105, .090), (.20, -.105, .042, .036)): q = smooth(1.08, .80, np.hypot((dx - hx_) / a_, (dy - hy_) / b_)); c = mix(c, V(1, 1, 1), q); e = mix(e, V(1, 1, 1) * .9, q)
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#2a1450'), c.shape), c, inn); e = e * inn[..., None]; up = .035 + .115 * smooth(-.18, .30, y) + .030 * smooth(.3, 1.1, x) * smooth(-.1, .3, y); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero_.eye_paint = moon_eye
def lid(ks, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['lune'][i], 0) for i in ks], 12)[:, :2]; o = ep + (q['u'] * (p[:, :1] * 1.03) + q['v'] * (p[:, 1:] + off)) * q['z']; o = K.drop(b.arrays(), o, ed) + ed * d_ * H; w = np.sin(np.pi * np.linspace(.10, .93, 12)) ** .9
    for i in range(11): b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
lid((0, 1, 2, 3, 4), .13, .0060, -.0015, .012)
# the roots of the ears: short rolled trumpets of fur, the wings grow out of them
EP = [(.058, .118, -.050), (.092, .290, -.070), (.172, .560, -.120), (.268, .840, -.205), (.350, 1.050, -.320), (.402, 1.165, -.440), (.424, 1.205, -.545)]; EC = catmull([h(*p) for p in EP], 41); et = np.linspace(0, 1, 41); EW = PchipInterpolator([0, .07, .20, .38, .54, .68, .80, .90, .97, 1], [.036, .044, .078, .142, .176, .168, .112, .052, .022, .004]); EN = V(.36, .10, 1.); ET = unit3(np.gradient(EC, axis=0)); EN = unit3(EN - ET * (ET @ EN)[:, None]); ES = np.cross(ET, EN); ES = ES * np.sign(ES[20, 0])
par = 'head'
for i in range(4): K.pair('ea' + 'abcd'[i], par, EC[i * 10]); par = 'ea' + 'abcd'[i]
for i in range(4): b.cap('eaaR', EC[i] - EN[i] * .014, EC[i + 1] - EN[i + 1] * .014, .042 - .0055 * i, .0365 - .0055 * i, .045 if i == 0 else .010)
K.freeze(); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ================================================================ petals, blossoms, toadstools
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False):
    """Closed two-sided sheet from a grid of points [along, across]."""
    m, n = t.shape; P = P * 1.; P[..., 1] = np.maximum(P[..., 1], .024); o = N * (th * (1.08 - np.abs(x)))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
PW = dict(fur=([0, .18, .42, .70, .88, 1], [.55, .95, 1., .60, .26, .02]), leaf=([0, .15, .45, .70, .88, .96, 1], [.30, .56, .95, .94, .56, .26, 0]), veil=([0, .14, .42, .70, .87, .955, 1], [.26, .50, .86, 1., .80, .46, .0]), long=([0, .12, .40, .68, .88, .96, 1], [.34, .56, .92, 1., .58, .24, .0]), round=([0, .20, .55, .80, .92, .98, 1], [.30, .62, 1., .95, .70, .36, .06]))
def petal(C, n, w, pal, bone, shape='long', cup=.28, twist=0., wave=0., ph=0., m=14, q=7, mirror=False, th=.003):
    """Curved petal along the points C (or a ready line with m points), facing n (one normal or one per point). wave: silk ripples toward the tip."""
    C = catmull([V(*p) for p in C], m) if len(C) != m else np.asarray(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); a = (twist * t)[:, None]; nn, sd = nn * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - nn * np.sin(a)
    W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); rp = wave * w * (smooth(.15, 1., t) * smooth(1.02, .85, t))[:, None] * np.sin(ph + 9 * t[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5
    P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] - .07 * W[:, None] * np.exp(-(X / .16) ** 2)[None] + rp)[..., None]; N = nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]; grid(P, unit3(N), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)
def blossom(c, n, r, bone, k=0., tilt=.26):
    """Midsummer blossom: five round petals, a heart of gold light."""
    R = align(unit(V(*n))); c = V(*c); up = R[:, 1]
    for j in range(5): a = j / 5 * TAU + k; d = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); petal([c - up * r * .05, c + d * r * .45 + up * r * tilt * .7, c + d * r + up * r * tilt], up - d * .2, r * .40, 'bloom', bone, 'round', cup=.35, m=10, q=5, th=.0018)
    lathe(c, R, [(r * .20, 0), (r * .20, r * .10), (r * .11, r * .19), (.0004, r * .21)], [0, .4, .8, 1], 'heart', bone, 8)
def tube(C, r, t, pal, bones, fw, seg=8):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)
    for bn in dict.fromkeys(bones):  # one piece per bone, the pieces share their end rings
        z = [i for i in range(n) if bones[i] == bn]; z = list(range(z[0], min(n, z[-1] + 2))); m = len(z)
        if m < 2: continue
        i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(seg), indexing='ij')]; p, q, s, u = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, u, s]]); vv = v[z].reshape(-1, 3); c = np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]]); f = f if c @ (vv[f[0]].mean(0) - C[z[0]]) > 0 else f[:, ::-1]; K.parts.append(((vv, f, np.c_[np.repeat(np.asarray(t)[z], seg) + 2 * K.T(pal), np.zeros(m * seg)]), 8, bn, False))
def lathe(p, R, prof, ts, pal, bone, seg=16):
    n = len(prof); a = np.arange(seg) / seg * TAU; v = np.concatenate([p + (R[:, :1] * np.cos(a) * r + R[:, 1:2] * y + R[:, 2:] * np.sin(a) * r).T for r, y in prof]); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; k = (j + 1) % seg; A, Bq, C_, D_ = i * seg + j, i * seg + k, (i + 1) * seg + j, (i + 1) * seg + k; f = np.concatenate([np.c_[A, Bq, C_], np.c_[Bq, D_, C_]]); m = (n - 2) * seg; c = np.cross(v[f[m, 1]] - v[f[m, 0]], v[f[m, 2]] - v[f[m, 0]]); f = f if c @ R[:, 1] > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(ts, seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, False))
def mushroom(p, d, s, bone, seed=0):
    R = align(unit(d)); up = R[:, 1]; lathe(p - up * .15 * s, R, [(.26 * s, 0), (.16 * s, .35 * s), (.12 * s, .90 * s), (.14 * s, 1.40 * s)], [0, .3, .7, 1.], 'stem', bone, 9); c = p + up * 1.12 * s
    prof = [(.12, .05), (.60, -.02), (.92, -.16), (1.00, -.12), (.95, .10), (.76, .38), (.50, .60), (.24, .73), (.001, .78)]; lathe(c, R, [(r * .72 * s, y * .95 * s) for r, y in prof], [0, .14, .33, .42, .56, .68, .8, .92, 1.], 'cap', bone, 16)
    for r, y, n, o in ((.84, .28, 5, seed), (.44, .64, 3, seed + .5)):
        for i in range(n): a = i / n * TAU + o; q = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); nn = unit(q * r * 1.1 + up * (.35 + y)); w = .085 * s * (1 + .2 * np.sin(i * 2.4 + seed)); lathe(c + (q * r * .70 + up * y * .93) * s, align(nn), [(w, -.02 * s), (w * .8, .035 * s), (.0005, .055 * s)], [0, .5, 1], 'wart', bone, 7)

# ================================================================ thin things: three painted sheets of paper. night = solid, door = only seen from the front, veil = see-through light
NS, NV = 1024, 1024; SHEETS = []
RECT = dict(earin=('night', 0, 0, 512, 1024), earout=('night', 512, 0, 1024, 768), moon=('night', 512, 768, 1024, 1024), door=('door', 0, 0, 1024, 1024), veil=('veil', 0, 0, 384, 1024), pearl=('veil', 384, 0, 640, 1024), mist=('veil', 640, 0, 768, 1024), ripple=('veil', 768, 0, 1024, 256), halo=('veil', 768, 256, 1024, 512))
def sheet(name, P, N, t, x, wt, mirror=False):
    """P, N: (m, n, 3); t, x: texture place 0..1 down and across; wt: [(bone, weight array)]."""
    mat, x0, y0, x1, y1 = RECT[name]; m, n = t.shape; i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); v = P.reshape(-1, 3); nn = unit3(N.reshape(-1, 3)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; pad = 1.5 / 1024
    uv = np.c_[lerp(x0 / 1024 + pad, x1 / 1024 - pad, x.ravel()), lerp(y0 / 1024 + pad, y1 / 1024 - pad, t.ravel())]; W = [(q, np.broadcast_to(w, t.shape).ravel()) for q, w in wt]; SHEETS.append((mat, v, nn, uv, f, W))
    if mirror: SHEETS.append((mat, v * V(-1, 1, 1), nn * V(-1, 1, 1), uv, f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, w) for q, w in W]))
def hats(names, t, knots):
    """Soft hand-over from bone to bone along t."""
    k = np.asarray(knots, float); o = []
    for i, q in enumerate(names): a = np.ones_like(t) if i == 0 else smooth(k[i] - .10, k[i] + .10, t); c = np.zeros_like(t) if i == len(names) - 1 else smooth(k[i + 1] - .10, k[i + 1] + .10, t); o.append((q, a * (1 - c)))
    return o
# ---- ears: moth wings. The front is the night, the back is pearl silk
m, n = 41, 15; T_ = np.tile(et[:, None], (1, n)); X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); cu = np.interp(et, [0, .10, .22, .45, .75, 1], [1.25, 1.10, .62, .26, .16, .10])[:, None]; hem = 1 + .035 * np.sin(T_ * 34) * smooth(.30, .5, T_) * smooth(.95, .85, T_); side = np.where(X_ > 0, 1.14, .84); wv = EW(et)[:, None] * H
PE = EC[:, None] + ES[:, None] * (wv * X_ * side * hem)[..., None] + EN[:, None] * (wv * cu * np.abs(X_) ** 1.8 - .010 + .016 * np.sin(T_ * 16 + X_ * 1.4) * smooth(.3, .6, T_) * np.abs(X_))[..., None]; NE_ = unit3(np.cross(np.gradient(PE, axis=0), np.gradient(PE, axis=1))); NE_ = NE_ * np.sign((NE_[20] @ EN[20]).mean()); th = (.0050 * (1 - np.abs(X_) ** 4))[..., None]; we = hats(['eaaR', 'eabR', 'eacR', 'eadR'], T_, [0, .25, .50, .75])
sheet('earin', PE + NE_ * th, NE_, T_, X_ * .5 + .5, we, True); sheet('earout', PE - NE_ * th, -NE_, T_, X_ * .5 + .5, we, True)
# ---- the moon that followed her
MC = h(0, .640, -.060); MR = .082; B('orb0', 'head', MC); a, c = np.meshgrid(np.linspace(0, np.pi, 17), np.linspace(0, TAU, 33), indexing='ij'); d = np.stack([np.sin(a) * np.sin(c), np.cos(a), np.sin(a) * np.cos(c)], -1); sheet('moon', MC + d * MR, d, a / np.pi, c / TAU, [('orb0', np.ones_like(a))])
def disc(name, c, nrm, r, wt, k=3, seg=28):
    R = align(unit(V(*nrm))); a = np.linspace(0, TAU, seg + 1); q = np.linspace(0, 1, k)[:, None]; P = c + (R[:, 0] * np.cos(a)[None, :, None] + R[:, 2] * np.sin(a)[None, :, None]) * (q * r)[..., None]; sheet(name, P, np.tile(R[:, 1], (k, seg + 1, 1)), .5 + .5 * q * np.sin(a)[None], .5 + .5 * q * np.cos(a)[None], wt)
disc('halo', MC - V(.45, 0, .89) * .03, V(.45, 0, .89), .215, [('orb0', np.ones(1))])
# ---- the door: an opening in the meadow air, set a little behind her
PHI, RR = D(27), .755; E3 = V(np.sin(PHI), .02, np.cos(PHI)); E3 = unit(E3); E1 = unit(np.cross(V(0, 1, 0), E3)); E2 = np.cross(E3, E1); DC = V(-.10, .840, -.800); ring = lambda a, r=RR, d=0.: DC + E1 * (r * np.cos(D(a)))[..., None] + E2 * (r * np.sin(D(a)))[..., None] + E3 * np.asarray(d * np.ones_like(np.asarray(a, float)))[..., None]
B('ring0', 'hips', DC); q, a = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 360, 61), indexing='ij'); P = ring(a, q * RR, 0.) - E3 * (.26 * (1 - q ** 2.2))[..., None]; sheet('door', P, np.tile(E3, (*a.shape, 1)), .5 - .5 * q * np.sin(D(a)), .5 + .5 * q * np.cos(D(a)), [('ring0', np.ones_like(a))])
# ---- the veils: the night runs out of her and streams back into its sky
RP = V(0, .850, -.520); PO = lambda r, a, d: DC + E1 * r * np.cos(D(a)) + E2 * r * np.sin(D(a)) + E3 * d
VE = [([(.36, 108, .22), (.60, 92, .17), (.84, 72, .14), (1.02, 48, .12), (1.18, 26, .16), (1.36, 14, .22)], .135, .3), ([(.34, 50, .26), (.62, 38, .24), (.88, 20, .22), (1.12, 6, .20), (1.34, 2, .22), (1.52, 12, .20)], .120, 1.9), ([(.32, -14, .28), (.60, -30, .30), (.88, -38, .28), (1.12, -34, .28), (1.34, -22, .30), (1.50, -8, .28)], .130, 3.4), ([(.40, -62, .30), (.66, -74, .32), (.86, -64, .36), (1.08, -46, .38), (1.32, -36, .40), (1.54, -30, .42)], .110, 4.6), ([(.38, -108, .24), (.68, -114, .28), (.92, -131, .40), (1.14, -144, .56), (1.38, -151, .74)], .095, 5.5)]
MOTE = np.random.default_rng(8)
for k, (pts, w, ph) in enumerate(VE):
    C = catmull([RP + V(.045 * np.cos(k * 1.3), .02 - .022 * k, .10), RP + V(.055 * np.cos(k * 1.3), .025 - .035 * k, -.03)] + [PO(*q) for q in pts], 48); C[:, 1] = np.maximum(C[:, 1], .10); u = np.linspace(0, 1, 48); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(E3, (48, 1)))); f_ = .95 * np.sin(u * 7.2 + ph) * smooth(.08, .3, u); Nn = unit3(E3 * np.cos(f_)[:, None] + O * np.sin(f_)[:, None]); Sd = np.cross(T, Nn); n = 11; X_ = np.tile(np.linspace(-1, 1, n)[None], (48, 1)); U_ = np.tile(u[:, None], (1, n)); wd = PchipInterpolator([0, .08, .28, .55, .80, .94, 1], [.30, .36, .80, 1., .86, .50, .16])(u) * w; ruf = (.30 * wd * smooth(.12, .4, u))[:, None] * np.sin(u[:, None] * 26 + ph * 2 + X_ * 1.2) * np.abs(X_) ** 2.2
    P = C[:, None] + Sd[:, None] * (wd[:, None] * X_)[..., None] + Nn[:, None] * (.30 * wd[:, None] * X_ ** 2 + ruf)[..., None]; P[..., 1] = np.maximum(P[..., 1], .045); N = unit3(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))); N = N * np.sign((N * Nn[:, None]).sum(-1, keepdims=True)); nm = [f'veil{k}{q}' for q in 'abcd']; pr = 'hips'
    for i, q in enumerate(nm): B(q, pr, C[int(i * 12) + 1]); pr = q
    sheet('veil', P, N, U_, X_ * .5 + .5, [('hips', smooth(.10, .02, U_))] + [(q, w_ * (1 - smooth(.10, .02, U_))) for q, w_ in hats(nm, U_, [0, .27, .52, .77])])
    for j in range(5):  # petals let go of the hem and drift on
        s = [.70, .82, .90, .97, 1.][j]; i = int(s * 47); d = unit(Sd[i] * (1 if j % 2 else -1) + T[i] * .7 + E3 * MOTE.uniform(-.3, .5)); c = C[i] + d * (wd[i] + MOTE.uniform(.03, .11)); c[1] = max(c[1], .10); l = MOTE.uniform(.040, .066); r_ = unit(MOTE.normal(0, 1, 3) + E3 * .6); t_ = unit(np.cross(r_, d) + T[i] * .5); petal([c, c + t_ * l * .5 + r_ * l * .16, c + t_ * l], r_, l * .30, f'v{2 + j}', nm[2 if j < 2 else 3], 'round', cup=.35, m=8, q=5, th=.0016)
# ---- mist: ribbons of it wind up her legs, and a ring of light opens under each toe
def swirl(J, bones, y0, y1, r0, r1, w0, w1, turns, ph, m=30, n=5):
    u = np.linspace(0, 1, m); y = lerp(y1, y0, u); jj = np.array(J[1:]); c = np.stack([np.interp(-y, -jj[:, 1], jj[:, k]) for k in range(3)], 1); a = ph + TAU * turns * u; r = lerp(r0, r1, u ** 1.5); d = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); C = c + d * r[:, None]; w = lerp(w0, w1, u); X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); U_ = np.tile(u[:, None], (1, n)); T = unit3(np.gradient(C, axis=0)); S_ = unit3(np.cross(T, d)); S_ = S_ * np.sign(S_[:, 1:2]); P = C[:, None] + S_[:, None] * (w[:, None] * X_)[..., None] + d[:, None] * (.35 * w[:, None] * (X_ < 0) * X_ ** 2)[..., None]; P[..., 1] = np.maximum(P[..., 1], .022); hi = smooth(J[2][1] - .06, J[2][1] + .06, P[..., 1]); sheet('mist', P, np.tile(d[:, None], (1, n, 1)), U_, X_ * .5 + .5, [(bones[0], hi), (bones[1], 1 - hi)], True)
swirl(FR, ('fbR', 'fcR'), .050, .450, .034, .070, .022, .050, 1.35, .4); swirl(FR, ('fbR', 'fcR'), .050, .350, .030, .088, .018, .044, 1.1, 3.6); swirl(BK, ('bbR', 'bcR'), .050, .420, .038, .076, .024, .054, 1.35, 1.2); swirl(BK, ('bbR', 'bcR'), .050, .330, .032, .096, .018, .046, 1.1, 4.4)
for J, bn_ in ((FR, 'fc'), (BK, 'bc')):
    for s in (1, -1): disc('ripple', J[3] * V(s, 0, 1) + V(0, .012, 0), V(0, 1, 0), .215, [(bn_ + ('R' if s > 0 else 'L'), np.ones(1))])
def wisp(p0, d, L, w, bone, n_, curl=.3, name='pearl', mirror=True, m=16, n=5, ph=0.):
    """A small tongue of pearl mist: hocks, wrists, cheeks and the crest of the neck."""
    d, n_ = unit(d), unit(n_); u = np.linspace(0, 1, m); C = p0 + d * (L * u)[:, None] + n_ * (curl * L * u ** 2)[:, None] + np.cross(d, n_) * (.06 * L * np.sin(u * 5 + ph) * u)[:, None]; T = unit3(np.gradient(C, axis=0)); sd = unit3(np.cross(T, np.cross(d, n_) + n_ * .25)); wd = PchipInterpolator([0, .15, .45, .75, .93, 1], [.55, .85, 1., .66, .24, .03])(u) * w; X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); U_ = np.tile(u[:, None], (1, n)); Nn = unit3(np.cross(sd, T)); P = C[:, None] + sd[:, None] * (wd[:, None] * X_)[..., None] + Nn[:, None] * (.35 * wd[:, None] * X_ ** 2)[..., None]; sheet(name, P, np.tile(Nn[:, None], (1, n, 1)), U_, X_ * .5 + .5, [(bone, np.ones_like(U_))], mirror)
for J, bn_, L in ((FR, 'fcR', .20), (BK, 'bcR', .27)):
    for j in range(3): wisp(J[2] + V(0, -.012 - .035 * j, -.012), V(.10 * (j - 1), .10 - .28 * j, -1), L * (1 - .20 * j), .034 - .006 * j, bn_, V(0, 1, .1), .22, ph=j)
# the crest: a mane like a waning flame, from between the ears down to the shoulders
CR = catmull([h(0, .150, -.120), h(0, .060, -.185), lerp(NK[1], NK[2], .8) + V(0, .030, -.066), NK[1] + V(0, .035, -.092), NK[0] + V(0, .055, -.120), V(0, 1.005, .130), V(0, .995, .00)], 40)
for j in range(13):
    u = j / 12; i = int(3 + 34 * u); T = unit(CR[i + 1] - CR[i - 1]); o = V(0, -T[2], T[1]); o = o * np.sign(o[2] * -1 + o[1] * .4); s = (0, .50, -.50)[j % 3]; wisp(CR[i] - o * .022, T * .80 + o * .52 + V(s * .45, 0, 0), lerp(.22, .50, np.sin(np.pi * (.15 + .75 * u))), .058, 'head' if u < .16 else 'neck1' if u < .42 else 'neck' if u < .75 else 'chest', o + V(s * .8, .15, 0), .46 - .30 * u, mirror=False, ph=j * 1.3, m=22)
for j, (y, z, L) in enumerate(((-.060, .010, .20), (-.092, .030, .17), (-.022, -.020, .17))): p, n_ = K.hit(h(0, y * .6, z), V(1, y * 2, -.05), .4); wisp(p - n_ * .010, V(.42, -.30 + .35 * j * (j == 2), -.85), L * H * .85, .024, 'head', n_, .20, ph=j)
# ================================================================ painting
def put(img, em, name, c, a, e):
    _, x0, y0, x1, y1 = RECT[name]; img[y0:y1, x0:x1, :3] = c; img[y0:y1, x0:x1, 3] = a; em[y0:y1, x0:x1] = e
def axes(name): _, x0, y0, x1, y1 = RECT[name]; t, x = np.mgrid[0:y1 - y0, 0:x1 - x0]; return (t + .5) / (y1 - y0), (x + .5) / (x1 - x0) * 2 - 1
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
def stars(shape, sx, sy, n, seed, r0, r1, prob, cross=.25):
    """Round soft stars; sx, sy: pixels per metre (arrays or numbers)."""
    rg = np.random.default_rng(seed); hh, ww = shape; o = np.zeros(shape); SX, SY = np.broadcast_to(sx, shape), np.broadcast_to(sy, shape); PR = np.broadcast_to(prob, shape)
    for _ in range(n):
        j, i = rg.uniform(0, hh), rg.uniform(0, ww); a, c = int(j), int(i)
        if rg.random() > PR[a, c]: continue
        r = r0 * (r1 / r0) ** (rg.random() ** 3.2); ax, ay = max(.6, r * SX[a, c]), max(.6, r * SY[a, c]); big = r > r0 * (r1 / r0) ** .55; k = 5 if big else 2.4; A0, A1, B0, B1 = max(0, int(j - k * ay)), min(hh, int(j + k * ay) + 2), max(0, int(i - k * ax)), min(ww, int(i + k * ax) + 2); y, x = np.mgrid[A0:A1, B0:B1]; dy, dx = np.abs(y + .5 - j) / ay, np.abs(x + .5 - i) / ax; s = np.exp(-(dx ** 2 + dy ** 2)) + .16 * np.exp(-(dx + dy) * .9) * big
        if big: s = s + .75 * np.exp(-dx * .9 - (dy * 3.2) ** 1.) + .75 * np.exp(-dy * .9 - (dx * 3.2) ** 1.)
        o[A0:A1, B0:B1] = np.maximum(o[A0:A1, B0:B1], s * rg.uniform(.65, 1.))
    return np.clip(o, 0, 1)
R3 = lambda cs, t: ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
def paint():
    N_, Ne = np.zeros((1024, 1024, 4)), np.zeros((1024, 1024, 3)); Do, De = np.zeros((1024, 1024, 4)), np.zeros((1024, 1024, 3)); Ve, Vm = np.zeros((1024, 1024, 4)), np.zeros((1024, 1024, 3)); W_ = V(1, 1, 1)
    # ear, front: rose at the root, then the night; pearl hem, a thin gold line inside it, moth veins
    t, x = axes('earin'); ax = np.abs(x); w = EW(t); cl = nz(t, x, 6, 1.6, 1); c = R3(['#fff0f4', '#ffc4da', '#d884cc', '#8450c0', '#46289a', '#24136a', '#1a0f58', '#35208a', '#8b5fc7'], t * 1.0 + .10 * (cl - .5)); c = c * (.80 + .45 * cl)[..., None]; c = mix(c, hexc('#a06be0'), smooth(.52, .80, nz(t, x, 5, 2.2, 2)) * smooth(.25, .5, t) * .55); e = c * (.55 * smooth(.08, .35, t))[..., None]
    ve = np.abs(((t * 8.5 - ax ** 1.3 * (1.5 + .8 * t)) % 1) - .5) * 2; ve = smooth(.93, 1., ve) * smooth(.06, .25, ax) * smooth(.96, .80, ax) * smooth(.14, .26, t); mid = np.exp(-(x / .035) ** 2) * smooth(.95, .7, t); l = np.clip(ve * .42 + mid * .55, 0, 1); c = mix(c, hexc('#f3b6e0'), l); e = mix(e, hexc('#f3b6e0') * .5, l)
    s = stars(t.shape, 256 / np.maximum(w, .02), 1024 / 1.38, 1500, 3, .0016, .0085, smooth(.16, .50, t) * (.35 + .65 * smooth(.45, .7, cl)) * smooth(.93, .85, ax)); c = mix(c, W_, s); e = mix(e, W_ * .95, s); hem_ = smooth(.905, .935, ax + .012 * np.sin(t * 90)); g = np.exp(-((ax - .885) / .012) ** 2) * smooth(.12, .3, t); c = mix(c, hexc('#ffd98a'), g * .9); e = mix(e, hexc('#ffc861') * .7, g * .9); c = mix(c, R3(['#fff6fa', '#fde6f0', '#e9bfe2', '#a77bd8'], t), hem_); e = e * (1 - hem_)[..., None]; put(N_, Ne, 'earin', c, 1, e)
    # ear, back: pearl silk that turns to dusk toward the tip
    t, x = axes('earout'); ax = np.abs(x); c = R3(['#fdf6fa', '#fbeaf2', '#f2cfe4', '#d3a4dc', '#9a6bcb', '#6a42b0', '#8b5fc7'], t + .08 * (nz(t, x, 5, 2, 4) - .5)); ve = np.abs(((t * 8.5 - ax ** 1.3 * (1.5 + .8 * t)) % 1) - .5) * 2; ve = smooth(.88, 1., ve) * smooth(.05, .2, ax) * smooth(.16, .28, t); c = mix(c, hexc('#ffffff'), np.clip(ve * .45 + .5 * np.exp(-(x / .05) ** 2), 0, 1)); c = mix(c, hexc('#fff6fa'), smooth(.93, .97, ax)); put(N_, Ne, 'earout', c, 1, c * .06)
    # the moon
    t, x = axes('moon'); q = np.stack([np.sin(np.pi * t) * np.sin(np.pi * (x + 1)), np.cos(np.pi * t), np.sin(np.pi * t) * np.cos(np.pi * (x + 1))], -1).reshape(-1, 3); k = noise3(q, 2.2, 4).reshape(t.shape); c = mix(hexc('#fff3d2') * np.ones((*t.shape, 1)), hexc('#f3c98c'), smooth(.50, .66, k) * .75)
    for d_, r_ in ((unit(V(.5, .5, .7)), .22), (unit(V(-.3, -.4, .85)), .16), (unit(V(.75, -.35, .5)), .13), (unit(V(.1, .1, 1)), .10), (unit(V(-.7, .3, -.6)), .24)): r = np.arccos(np.clip(q @ d_, -1, 1)).reshape(t.shape) / r_; c = mix(c, hexc('#e9b878'), smooth(1., .85, r) * .45); c = mix(c, hexc('#fffbea'), np.exp(-((r - 1.02) / .10) ** 2) * .5)
    put(N_, Ne, 'moon', c * .55, 1, c * .62)
    # behind the door: a deeper sky, a river of stars, dawn low over a dark meadow
    t, x = axes('door'); y = 1 - 2 * t; r = np.hypot(x, y); w1, w2 = nz(t, x, 5, 2.5, 5, 5), nz(t, x, 11, 5.5, 6, 4); c = R3(['#ffe0b0', '#ffb0bc', '#e07cc4', '#9a55c6', '#5a35a8', '#2c1a7c', '#170e54', '#0f0a40'], (y + .62) / 1.45 + .10 * (w1 - .5)); band = np.exp(-(((y - .10) - .55 * x + .22 * (w1 - .5)) / .24) ** 2); c = mix(c, hexc('#a878ec'), band * smooth(.38, .72, w2) * .60 * smooth(-.35, -.05, y)); c = mix(c, hexc('#ffc2e4'), band * smooth(.55, .80, w2) * .50 * smooth(-.35, -.05, y))
    s = stars(t.shape, 1024 / 1.51, 1024 / 1.51, 1700, 9, .0016, .0125, smooth(-.42, .0, y) * (.30 + .70 * band)); c = mix(c, W_, s); hl = -.60 + .075 * np.sin(x * 3.1 + .6) + .03 * np.sin(x * 8.); h2 = -.72 + .06 * np.sin(x * 4.2 + 2.6); c = mix(c, hexc('#7a3f9c'), smooth(-.006, .006, hl - y)); c = mix(c, hexc('#3d1d74'), smooth(-.006, .006, h2 - y))
    for i in range(26): a_ = np.random.default_rng(40 + i); px, k_ = a_.uniform(-.62, .62), a_.uniform(.010, .022); py = -.72 + .06 * np.sin(px * 4.2 + 2.6) - a_.uniform(.01, .16); g = np.exp(-(np.hypot(x - px, y - py) / k_) ** 2); c = mix(c, hexc('#ffd98a'), g * .95)
    c = c * (1 - .45 * smooth(.80, 1., r))[..., None]; put(Do, De, 'door', c * .22, 1, c * .86)
    # veils: night at the root, rose, pearl light at the end; silk streaks along them, a bright hem, stars that have not gone out yet
    for name, cs, nst in (('veil', ['#2a1a72', '#4a2c9e', '#8a58cc', '#d884cc', '#f8a8c8', '#ffd2dc', '#fff0e8'], 420), ('pearl', ['#fffafc', '#fdeaf3', '#fbc9df', '#eca0cf', '#b684dc', '#8f6ee0'], 60)):
        t, x = axes(name); ax = np.abs(x); sl = nz(t, x, 1.6, 9, 11, 3); cl = nz(t, x, 7, 2, 12); c = R3(cs, t * 1.02 + .14 * (cl - .5)); c = c * (.84 + .36 * sl)[..., None]; st_ = smooth(.60, .74, sl); hem_ = np.exp(-((ax - .955) / .030) ** 2); al = .50 + .26 * st_ + .20 * smooth(.55, 1., ax) + .10 * (cl - .5); al = al * (.74 if name == 'pearl' else 1.); al = np.maximum(al, (.85 if name == 'veil' else .55) * hem_); al = lerp(al, 1., smooth(.22, .02, t)); al = al * smooth(1., .955, ax) ** .5 * (smooth(1., .70, t) if name == 'veil' else smooth(1., .55, t)); c = mix(c, hexc('#fff2f6'), np.clip(hem_ * .8 * smooth(.08, .25, t) + st_ * .22, 0, 1)); e = c * (.16 + .34 * smooth(.1, .6, t))[..., None]
        s = stars(t.shape, 1000, 1024 / 1.6, nst, 21, .0020, .0085, smooth(1., .3, t) * smooth(.98, .85, ax)); c = mix(c, W_, s); e = mix(e, W_, s); al = np.maximum(al, s * .95); put(Ve, Vm, name, c, np.clip(al, 0, 1), e)
    t, x = axes('mist'); ax = np.abs(x); sl = nz(t, x, 2.2, 3.2, 15, 4); al = smooth(1., .25, ax) * smooth(0, .22, t) * smooth(1., .78, t) * (.22 + .75 * smooth(.32, .70, sl)); c = R3(['#c9b4f4', '#e4d8ff', '#fdf6ff'], t); put(Ve, Vm, 'mist', c, al * .85, c * .55)
    t, x = axes('ripple'); r = np.hypot(x, 2 * t - 1); al = .95 * np.exp(-((r - .46) / .028) ** 2) + .55 * np.exp(-((r - .74) / .022) ** 2) + .28 * np.exp(-((r - .93) / .016) ** 2) + .55 * np.exp(-(r / .26) ** 2); c = R3(['#fffdf4', '#ffe6f2', '#cdb0ff'], r); put(Ve, Vm, 'ripple', c, np.clip(al, 0, 1) * smooth(1., .97, r), c * .95)
    t, x = axes('halo'); r = np.hypot(x, 2 * t - 1); al = .60 * np.exp(-(r / .42) ** 2) + .20 * np.exp(-((r - .74) / .030) ** 2); c = R3(['#fff3d2', '#ffd9b4', '#d8b4ff'], r); put(Ve, Vm, 'halo', c, al * smooth(1., .92, r), c * .7)
    U8 = lambda a: (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); return dict(night=(Image.fromarray(U8(N_[..., :3])), Image.fromarray(U8(Ne))), door=(Image.fromarray(U8(Do[..., :3])), Image.fromarray(U8(De))), veil=(Image.fromarray(np.dstack([U8(Ve[..., :3]), (np.clip(Ve[..., 3], 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(U8(Vm))))
def extra(bn, bi, one, S=512):
    im = paint(); out = []
    for mat in ('night', 'door', 'veil'):
        z = [q for q in SHEETS if q[0] == mat]; z = z if mat != 'veil' else z; o, f = 0, []; W = []
        for _, v, nn, uv, g, wt in z:
            f.append(g + o); o += len(v); w = np.zeros((len(v), len(bn)), np.float32)
            for q, k in wt: w[:, bi[q]] += k
            W.append(w / np.maximum(w.sum(1, keepdims=True), 1e-6))
        out.append(dict(name=mat, v=np.vstack([q[1] for q in z]), n=np.vstack([q[2] for q in z]), uv=np.vstack([q[3] for q in z]), f=np.vstack(f), w=np.vstack(W), color=im[mat][0], emit=im[mat][1], rough=.55, double=mat != 'door', blend=mat == 'veil'))
    return out
K.extra = [extra]; _wg = kit_.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; ex = extra(bn, bi, None); print('sheets', sum(len(q['f']) for q in ex), 'tris'); _wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] == 'veil': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb

# ================================================================ the frame of the door: a fairy ring. Petals crowd one side like the lit part of a moon, blossoms and glowing toadstools take turns on the rest
def stream(a0, L, o0, o1, w, pal, dep=0., rise=0., wave=.12, ph=0., m=14, q=7, way=1):
    u = np.linspace(0, 1, m); a = a0 + way * np.degrees(u * L / RR); C = ring(a, RR + o0 + (o1 - o0) * u ** 1.5, dep + rise * u ** 1.4); C[:, 1] = np.maximum(C[:, 1], .03); petal(C, E3 + (ring(np.array(a0 + 20. * way)) - DC) * .25, w, pal, 'ring0', 'veil', cup=.20, wave=wave, ph=ph, m=m, q=q)
for lay, (n, dep, k) in enumerate(((13, -.045, 1.), (12, .004, .74), (10, .045, .50))):
    for i in range(n): u = i / (n - 1); a = lerp(-128, 58, u); big = np.sin(np.pi * np.clip(.10 + .84 * u, 0, 1)) ** .9; stream(a, lerp(.18, .52, big) * (.72 + .28 * k), .004 + .010 * (i % 2), (.30 * k * big + .035) * (1 if i % 2 else .82), lerp(.034, .088, big) * (.76 + .24 * k), f'v{int(np.clip(round(8 * (.62 * (1 - lay / 2) + .38 * (1 - big))), 0, 8))}', dep, .05 * (1 - lay), .18, i * 1.7 + lay)
aa = np.linspace(0, 360, 145)
for ph in (0, np.pi): tube(ring(aa, RR + .013 * np.cos(D(aa) * 17 + ph), .013 * np.sin(D(aa) * 17 + ph)), np.interp(np.cos(D(aa + 33)), [-1, 1], [.0085, .0125]), aa / 360, 'twig', ['ring0'] * 145, E3, 6)
rad = lambda a: E1 * np.cos(D(a)) + E2 * np.sin(D(a))
for i, (a, s) in enumerate(((78, .74), (98, .90), (118, 1.0), (139, .92), (160, .84), (181, .76), (203, .84), (224, .78))):
    p = ring(np.array(float(a)), RR)
    if i % 2 == 0: blossom(p + E3 * .022, E3 + rad(a) * .35, .088 * s, 'ring0', i)
    else: mushroom(p + rad(a) * .006, rad(a) * .85 + V(0, .45, 0) + E3 * .15, .088 * s, 'ring0', i)
    for da, sg in ((7, 1), (13, -1)): L = .13 * s; stream(a + da, L, .004, sg * .055, L * .20, f'm{6 + i % 3}', .008, .02, .05, i, m=8, q=5)
for a, s in ((-20, .70), (22, .62), (-66, .66)): p = ring(np.array(float(a)), RR - .015); blossom(p + E3 * .055, E3 + rad(a) * .2, .080 * s, 'ring0', a)
p, n = K.hit(h(.02, .06, -.02), V(.66, .72, .36), .4); blossom(p + n * .004, n * .7 + V(.45, .1, .55), .052, 'head', .3)
for y, z, L, dy in ((-.052, .245, .25, .10), (-.066, .238, .22, -.16)): p, n = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .10)); L *= H; K.hard2([p - d * .006, p + d * L * .4 + V(0, .016, 0), p + d * L * .8 + V(0, .006, -.03), p + d * L + V(0, .022, -.07)], [.0017, .0014, .0010, .0004], 'whisk', 'head', n=14, seg=5)

# ================================================================ the coat: one long dusk from the nose to the rump
SPX = cKDTree(np.vstack([lerp(FR[2], FR[3], np.linspace(0, 1, 30)[:, None])])); BPX = cKDTree(np.vstack([lerp(BK[2], BK[3], np.linspace(0, 1, 30)[:, None])]))
def dusk(A, P):
    """0 pearl, 1 night: along the body, a little earlier on the back than on the belly."""
    s = (.36 - A[:, 2]) / .80 + .10 * (A[:, 1] - .85) * smooth(.4, .1, A[:, 2]) + .13 * (noise3(P, 3.2, 4) - .5); s = lerp(s, np.minimum(s, .06 + .16 * smooth(.40, .22, A[:, 2])), smooth(.93, 1.10, A[:, 1])); return np.clip(s, 0, 1)
def m_dusk(A, N, q, P):
    s = dusk(A, P); c = ramp(['#fffbfb', '#fdf0f5', '#f8d6e6', '#e6aede', '#b27fdb', '#6d43ba', '#3a2190', '#23146c', '#1c1058'], s); w = noise3(P, 5.5, 4); c = mix(c, hexc('#8a56d2'), smooth(.54, .74, w) * smooth(.55, .85, s) * .45); return np.ones(len(A)), c, .16 * smooth(.45, 1., s)
def m_night(A, N, q, P):
    """Stars wake up along her flank, more and more toward the rump."""
    s = dusk(A, P); o = np.zeros(len(P))
    for cell, r, lo, sd in ((.060, .0072, .46, 7), (.034, .0036, .40, 11), (.105, .0120, .62, 19)): m_, _, _ = K.m_stars('#ffffff', cell, r, 1., None, sd)(A, N, q, P); o = np.maximum(o, m_ * smooth(lo, lo + .28, s))
    return o * smooth(.33, .44, A[:, 1]), '#fff6ff', .95
LEP = [(.010, -.300), (.095, -.235), (.120, -.345), (.030, -.415), (-.060, -.330), (-.120, -.235), (-.030, -.170)]      # her own constellation on the haunch: a small dancing hare
def skinpt(y, z): return tuple(K.hit(V(.02, .665 + y, z), V(1, 0, 0), .5)[0])
LP = [skinpt(*p) for p in LEP]
def m_lines(A, N, q, P):
    o = np.zeros(len(A))
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5), (0, 6)): a, c = V(*LP[i]), V(*LP[j]); x = c - a; u = np.clip(((A - a) @ x) / (x @ x), 0, 1); d = np.linalg.norm(A - a - x * u[:, None], axis=1); o = np.maximum(o, smooth(.0030, .0014, d) * smooth(.0, .16, u) * smooth(1., .84, u))
    return o * .7, '#d9c2ff', .75
def m_mist(A, N, q, P):
    """Below wrist and hock she turns into light."""
    d1, _ = SPX.query(A); d2, _ = BPX.query(A); on = smooth(.060, .045, np.minimum(d1, d2)) * smooth(.36, .18, A[:, 1]); return on, ramp(['#fffdff', '#efe4ff', '#c9b0f6', '#a98ae8'], (A[:, 1] - .03) / .32), .30 + .55 * smooth(.27, .04, A[:, 1])
def moonmark(A, N, q, P):
    d1, d2 = np.hypot(q[:, 0], (q[:, 1] - .118) * 1.), np.hypot(q[:, 0], q[:, 1] - .134); return smooth(.0330, .0308, d1) * smooth(.0290, .0310, d2) * (q[:, 2] > .05), '#ffc861', .6
LIP = [tuple((K.hit(h(0, np.interp(a, [0, 25, 55, 80, 100, 125], [-.076, -.083, -.086, -.082, -.070, -.050]), .19), V(np.sin(D(a)), 0, np.cos(D(a))), .4)[0] - K.hc) / H) for a in range(1, 122, 8)]; LT = cKDTree(catmull(LIP, 300))
def m_lip(A, N, q, P): d, j = LT.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); return .60 * np.exp(-(d / .0052) ** 2) * (1 - .55 * j / 299.) * smooth(299, 250, j), '#c98ab0', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
def onskin(x, y): p = V(*eq(x, y)); q, _ = K.hit(h(*p) - ed * .09 * H, ed, .3); return tuple((q - K.hc) / H)
K.coat('#fdf4f8', '#fffafc', '#fffdfd', 'fur', .030, .34, tone=.04, gap=.08, nose=None, mouthc='#f3e2ec', marks=[
    m_dusk, K.m_head('#f9d3e6', (.100, .078, .115), (.080, .040, .070), .9), K.m_head('#ffc6da', (.088, -.052, .155), (.050, .030, .070), .9), m_night, m_lines, m_mist, moonmark,
    K.m_line('#7a4fc0', [onskin(1.05, .40), onskin(1.42, .60), onskin(1.80, .92)], .0075, head=True), K.m_dots('#ffcf6e', [onskin(-.30, -.98), onskin(.12, -1.04), onskin(.52, -.96)], [.0042, .0056, .0042], .8, head=True),
    K.m_head('#f08fb4', (0, -.022, .296), (.0205, .0130, .020), .12), K.m_line('#c98ab0', [(0, -.040, .300), (0, -.056, .299), (0, -.069, .296)], .0030, head=True, taper=False), m_lip])
# ================================================================ the pose: she has just stepped out. One paw stays in the air, held one beat too long, chin high
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (s_ * s_ + 1e-12))
def aim(n, J, dirs, side):
    G = np.eye(3); F = V(side, 1, 1)
    for k, d in enumerate(dirs): R = turn(G @ ((J[k + 1] - J[k]) * F), V(*d)); K.pose[f'{n}{"abc"[k]}{"R" if side > 0 else "L"}'] = euler(R); G = R @ G
def plant(n, J, dz, side, lean=0.):
    """The toe stands dz further along, still exactly on the ground; knee and hock follow."""
    F = V(side, 1, 1); a, k_, w_, t_ = [q * F for q in J]; t2 = t_ + V(0, 0, dz); w2 = t2 + rot(lean) @ (w_ - t_); la, lc = np.linalg.norm(k_ - a), np.linalg.norm(w_ - k_); g = w2 - a; lg = min(np.linalg.norm(g), (la + lc) * .999); e = unit(g); x = (la ** 2 + lg ** 2 - lc ** 2) / (2 * lg); y = np.sqrt(max(la ** 2 - x * x, 0)); o = (k_ - a) - e * ((k_ - a) @ e); k2 = a + e * x + unit(o) * y; print(n, side, 'reach', round(np.linalg.norm(g) / (la + lc), 3)); aim(n, J, [k2 - a, w2 - k2, t2 - w2], side)
K.pose = dict(neck=[D(-4), .10, 0], neck1=[D(0), .14, 0], head=[D(2), .26, .05], eaaR=[D(-3), .10, D(-3)], eabR=[D(-3), 0, D(-4)], eacR=[D(-5), 0, 0], eaaL=[D(4), -.05, D(6)], eabL=[D(-5), 0, D(5)], eacL=[D(-8), 0, D(4)], orb0=[0, 0, D(8)])
aim('f', FR, [(.05, -.50, .86), (-.02, -.74, .67), (-.03, -.80, .60)], 1); plant('f', FR, -.030, -1); plant('b', BK, -.055, 1); plant('b', BK, .150, -1)
K.save(tris=44000)
