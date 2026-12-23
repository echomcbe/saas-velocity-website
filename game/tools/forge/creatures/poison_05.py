"""POISON 5. FUGUSTO, the Artist of the Sand Circles. One idea: it could not bear that the tide took its wheels, so now it wears one, a collar of raked sand, and it has raked itself as well.
Real life behind it: the white-spotted puffer draws a great wheel in the sand with nothing but its fins; the map puffer carries a maze on its skin; one fish holds enough poison for thirty people. A hard beak of grown-together teeth, eyes in towers of wrinkled skin that turn on their own.
The magic, in the body itself: furrows of sulphur light run round both eyes and the mouth as gardeners rake sand round stones, and over the back they lose their way like a maze. In the needles, clear as glass towards the point, the poison stands and rises.
Behind the ring of needles hangs the wheel: one colour of sand, 24 spokes, violet light in the furrows, four shells, and one place where a line is still being drawn.
Ring: a circle of standing needles. Motif: the wheel (needles, collar, furrows). Colour 55 black green and violet, 20 sand, 15 pale belly, 10 sulphur light. The circle that he draws on the ground is made by the game (effects)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, hero, struct, json
from PIL import Image
X = hexc; TAU = 6.283185; PI = np.pi; rad = np.radians; GLOW = '#c8e83a'
STG = 3; G = lambda *q: q[STG - 1]  # 1 the child, 2 the half-grown, 3 the grown one: one garden, three gardeners
K = Beast('poison_05' + G('_s1', '_s2', '')); b = K.b; B = b.bone; K.alive = .10; K.shade = G((.84, .66, .52), (.60, .56, .70), (.52, .52, .72))
YC = G(.66, .98, 1.22); C0 = V(0, YC, 0); K.S, K.L, K.H = 1.0, .6, .80; H = K.H; K.hc = V(0, YC + .02, .18); K.nk = [V(0, YC, .1)]; K.nb = V(0, YC, 0); K.tail = [V(0, YC, -.7)] * 2; h = K.h
D3 = lambda th, ph: V(np.sin(np.radians(th)) * np.sin(np.radians(ph)), np.sin(np.radians(th)) * np.cos(np.radians(ph)), np.cos(np.radians(th)))  # th from the nose, ph from the top
ZT = G(-.40, -.52, -.58)
B('root', None, [0, 0, 0]); B('body1', 'root', C0 + V(0, 0, -.02)); B('body0', 'body1', C0 + V(0, 0, .12)); B('body2', 'body1', C0 + V(0, 0, .56 * ZT)); B('body3', 'body2', C0 + V(0, .015, ZT)); B('head', 'body0', C0 + V(0, .02, G(.18, .24, .26))); B('jaw', 'head', C0 + V(0, -.10, G(.30, .42, .44)))
for q, c in ((-1, 'L'), (1, 'R')): B('pf' + c, 'body1', V(q * G(.365, .455, .475), YC - .06, .0))
B('ring0', 'body1', C0 + V(0, 0, -.12)); B('ring1', 'body1', C0 + V(0, 0, -.14))
# ============================================================ the body: a leather flask, flat on the back, full below, drawn out into a real tail
for bn, c_, r_, k in G((('body1', (0, .01, -.01), (.385, .345, .375), .10), ('body1', (0, -.075, .0), (.375, .315, .360), .12), ('head', (0, .035, .215), (.270, .235, .205), .12), ('head', (0, -.030, .385), (.110, .088, .095), .10)),
    (('body1', (0, .02, -.02), (.440, .380, .490), .10), ('body1', (0, -.125, .0), (.465, .385, .455), .14), ('body2', (0, .02, -.30), (.320, .290, .310), .14), ('head', (0, .060, .305), (.315, .245, .260), .15), ('head', (0, -.005, .540), (.150, .118, .150), .12)),
    (('body1', (0, .02, -.02), (.465, .400, .545), .10), ('body1', (0, -.140, .0), (.495, .420, .490), .15), ('body2', (0, .02, -.34), (.345, .310, .350), .16), ('head', (0, .060, .325), (.325, .250, .275), .16), ('head', (0, -.005, .575), (.160, .125, .160), .13))): b.ell(bn, C0 + V(*c_), list(r_), k)
b.cap('body3', C0 + V(0, .012, ZT + .06), C0 + V(0, .034, ZT - G(.10, .22, .27)), G(.115, .130, .150), G(.040, .058, .066), .12)
# ============================================================ the eyes: two towers of wrinkled skin that turn on their own
EY = C0 + V(*G((.215, .115, .225), (.290, .200, .315), (.300, .205, .335))); ED = unit(V(*G((.62, .10, .78), (.74, .08, .66), (.78, .08, .62)))); ER = G(.142, .134, .130)
b.cap('head', EY - ED * ER * 1.45, EY - ED * ER * .22, ER * 1.36, ER * 1.06, .055); b.ell('head', EY, [ER, ER, ER], .010)
EYES['tower'] = G([(-1.0, .02), (-.80, .44), (-.34, .66), (.20, .68), (.70, .48), (.99, .08), (.92, -.40), (.52, -.76), (-.04, -.88), (-.58, -.74), (-.92, -.34)], *[[(-1.0, .0), (-.76, .34), (-.28, .52), (.26, .53), (.74, .36), (1.0, .02), (.92, -.42), (.50, -.78), (-.06, -.90), (-.60, -.74), (-.93, -.36)]] * 2)
K.look('tower', at=tuple((EY + ED * ER - K.hc) / H), look=tuple(ED), size=ER * .90 / H, top='#3f7a2a', low='#ffe27a', glow=.12, slit=.40, tall=.40, tilt=G(-12, -12, -10), lid=0, iris=(-.08, G(-.10, -.16, -.16), .94), pupil='#120a20', lash='#120c28')
_d = K.dec[-1]; _D = b.arrays(); _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1; LIDP = []
def lidrow(pts, up, r, out, n=19, k=.012):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.55 + .45 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6); LIDP.append(q_)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
k_ = ER / .130
if STG == 1: lidrow(_S[:_i], .05, .020, .006); lidrow(_S[:_i] * V(1.0, 1.04), .20, .026, -.006, k=.03)
else: lidrow(_S[:_i], .05, .023 * k_, .007); lidrow(_S[:_i], .24, .030 * k_, .000, k=.02); lidrow(_S[:_i], .46, .034 * k_, -.012, k=.04)  # a heavy lid in three folds: it has seen everybody run away before
lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.055, .016 * k_, .004, k=.018); lidrow(np.vstack([_S[_i - 1:], _S[:1]]) * V(1.02, 1.04), -.20, .016 * k_, -.006, k=.03)
# ============================================================ the mouth: a small round hole in the leather, and in it a beak of grown-together teeth
MC = C0 + V(*G((0, -.036, .462), (0, -.024, .676), (0, -.024, .722))); BK = G(.60, .86, 1.)
b.ell('jaw', MC + V(0, -.052, -.055) * BK, V(.088, .050, .085) * BK, .040); b.cut('jaw', MC + V(0, 0, .02), V(.054, .040, .080) * BK, .034 * BK); b.cut('head', MC + V(0, 0, .02), V(.054, .040, .080) * BK, .034 * BK)
for x, y, z in ((.040, .075, -.050),): b.cap('head', MC + V(x, y, z) * BK, MC + V(x * 1.2, y + .030, z + .016) * BK, .016 * BK, .011 * BK, .014)  # the little chimneys of the nose
K.my = lambda P: MC[1] + 0 * P[:, 0]; K.mz = ((MC[2] - .10 - K.hc[2]) / H, 1.); K.nos = []; K.nz = .60
# ============================================================ the needles: a ring of 24 round the face as in the ring of the wearer, long and short in turn; behind it others stand as they like
TH0 = G(72., 76., 77.); TH = lambda ph: TH0 + 5. * np.cos(np.radians(ph)); _f = b.arrays()
def surf(d): t = np.linspace(.15, 1.0, 400); f = field(_f, C0 + d * t[:, None]); i = np.nonzero(f > 0)[0]; return C0 + d * t[i[0] if len(i) else -1]
def onto(q):  # points fall on the skin
    for _ in range(14): q = q - grads(_f, q) * np.clip(field(_f, q), -.06, .06)[:, None]
    return q
bone_z = lambda z: 'head' if z > G(.24, .32, .34) else 'body0' if z > .05 else 'body1' if z > .35 * ZT else 'body2' if z > .9 * ZT else 'body3'
RG = np.random.default_rng(G(5, 17, 12)); NE = []; LS = G(.36, .82, 1.)
for i in range(12): ph = (i + .5) * 15.; bel = float(smooth(95, 165, ph)); p = surf(D3(TH(ph), ph)); NE.append((p, (.350 if i % 2 == 0 else .175) * RG.uniform(.88, 1.12) * (1 - .45 * bel) * LS, .0225 if i % 2 == 0 else .0170, 0))
q = unit3(RG.normal(size=(1600, 3))); q[:, 0] = np.abs(q[:, 0]); q = onto(C0 + q * .45); g = grads(_f, q); ok = (np.abs(field(_f, q)) < .003) & (q[:, 0] > .035) & (np.linalg.norm(q - EY, axis=1) > ER * 1.36 + .075) & (np.linalg.norm(q - MC, axis=1) > .20 * BK + .04) & (np.abs(q[:, 2] + .12) > .10) & (q[:, 2] > ZT + .02) & (np.linalg.norm(q - V(G(.365, .455, .475), YC - .06, 0), axis=1) > .13); q, g = q[ok], g[ok]; sel = [e[0] for e in NE]; n0 = len(sel)
for p in q:
    if np.linalg.norm(np.array(sel) - p, axis=1).min() < G(.115, .125, .118): continue
    sel.append(p); y = p[1] - YC; NE.append((p, RG.choice([.07, .11, .19], p=[.42, .36, .22]) * (1. if y > -.05 else .62) * (.75 if p[2] > .2 else 1.) * LS, .0135, 1))
    if len(sel) - n0 > G(16, 26, 34): break
gN = grads(_f, np.array([e[0] for e in NE])); ND = [unit(n + unit(e[0] - C0) * .35 + (V(0, 0, .14) if e[3] == 0 else V(0, 0, -.34))) for e, n in zip(NE, gN)]
RD = G(.55, .9, 1.)
for (p, L_, r, kd), d in zip(NE, ND): b.ell(bone_z(p[2]), p - d * .004, [r * RD * 1.75, r * RD * 1.75, r * RD * 1.55], .022)
K.freeze(); SOLID = K.base[K.base[:, -1] > 0]; _f = b.arrays()
for q in ('beak', 'pecf', 'tailf', 'smallf', 'thorn', 'thornb'): K.pal(q, ['#1a1036', '#8c4be0'], rough=.4)
# ============================================================ the beak: above two plates, below two, grown together with a seam in the middle; the edge comes down to one point
def beak(sg, bone, out=G(.030, .004, .0)):
    m, n = 25, 12; u = np.linspace(-1, 1, m); T = np.array([0, .12, .26, .42, .58, .74, .88, 1., .96, .80, .55, .30]); a = u * rad(92); W = np.interp(np.arange(n), range(n), [.054, .062, .068, .070, .069, .065, .059, .052, .045, .040, .038, .038]); Y = np.interp(np.arange(n), range(n), [.066, .060, .052, .043, .034, .024, .014, .006, .010, .022, .036, .050]) + (.004 if sg > 0 else .012); v = np.zeros((n, m, 3)); cusp = np.exp(-(np.abs(u) / .30) ** 1.5)
    for i in range(n): dn = smooth(.35, 1., T[i]); v[i] = np.c_[W[i] * np.sin(a) * (1.02 if sg > 0 else .92), sg * (Y[i] * (1 - .66 * np.abs(u) ** 2.2)) - dn * cusp * (.030 if sg > 0 else .004), W[i] * np.cos(a) * 1.18 * (1. if sg > 0 else .88) + dn * cusp * (.026 if sg > 0 else .004) - .030]
    v = MC + V(0, 0, out) + v.reshape(-1, 3) * BK; f = np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]); z = v[f[2 * m + m]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - MC + V(0, 0, .03)) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.minimum(np.linspace(0, 1.45, n), .999), m) + 2 * K.T('beak'), np.tile(u * .5 + .5, n)]), 8, bone, False)); return v[7 * m + m // 2]
BT = beak(1, 'head'); beak(-1, 'jaw')
# ============================================================ prickles: some hundred small thorns in the leather, dark above, pale and fine below
q = unit3(RG.normal(size=(5200, 3))); q[:, 0] = np.abs(q[:, 0]); q = onto(C0 + q * .45); g = grads(_f, q); y = q[:, 1] - YC; ok = (np.abs(field(_f, q)) < .003) & (q[:, 0] > .012) & (np.linalg.norm(q - EY, axis=1) > ER * 1.22 + .012) & (np.linalg.norm(q - MC, axis=1) > .105 * BK) & (np.abs(q[:, 2] + .12) > .045); q, g, y = q[ok], g[ok], y[ok]; TR = cKDTree(np.array([e[0] for e in NE])); far = TR.query(q)[0] > .046; q, g, y = q[far], g[far], y[far]; out = np.zeros((0, 3)); BY = {}
for p, n, y_ in zip(q, g, y):
    if len(out) and np.linalg.norm(out - p, axis=1).min() < G(.058, .050, .046) * (.86 if y_ < -.1 else 1.): continue
    out = np.vstack([out, p]); dn = y_ < -.10; l = RG.uniform(.020, .036) * G(.8, .9, 1.) * (.9 if dn else 1.1); r = G(.0050, .0062, .0066) * (.8 if dn else 1.); d = unit(n + V(0, 0, -.55)); u = unit(np.cross(d, V(.3, .2, .9))); w = np.cross(d, u); an = np.arange(5) / 5 * TAU; v = np.vstack([p - n * .004 + (u * np.cos(an)[:, None] + w * np.sin(an)[:, None]) * r, p + d * l]); BY.setdefault((bone_z(p[2]), 'thornb' if dn else 'thorn'), []).append(v)
    if len(out) > G(170, 250, 330): break
for (bn, pal), vs in BY.items(): f1 = np.array([[j, (j + 1) % 5, 5] for j in range(5)]); v = np.vstack(vs); f = np.vstack([f1 + 6 * i for i in range(len(vs))]); K.parts.append(((v, f, np.c_[np.tile([0.] * 5 + [.999], len(vs)) + 2 * K.T(pal), np.full(len(v), .5)]), 8, bn, True))
print('needles', len(NE), 'thorns', len(out))
# ============================================================ fins: smoke-dark skin between rays, a thin lit edge
def fan(base, dirs, Ls, pal, bone, sag=.02, scallop=.10):
    base = np.array(base, float); n = len(dirs); A = np.array([lerp(base[0], base[-1], i / (n - 1)) for i in range(n)]); T = A + np.array([unit(V(*d)) for d in dirs]) * np.array(Ls)[:, None]; K.finsheet(A, T, pal, bone, sag, scallop, 5, grow=False)
    for i in range(n): d = T[i] - A[i]; k = np.linalg.norm(d); K.hard2([A[i] - d * .06, lerp(A[i], T[i], .45), lerp(A[i], T[i], .86)], np.array([.050, .030, .006]) * k * (1.5 if n > 7 else 1.2) ** .5, 'thorn', bone, n=5, seg=5)  # rays with a body, thick at the root
FX, FL = G(.365, .455, .478), G(.150, .215, .250); an = np.radians(np.linspace(64, -60, 9)); fan([(FX, YC + .010, .030), (FX + .004, YC - .125 * G(.75, .9, 1.), .046)], [(np.cos(a) * .90, np.sin(a), -.46 * np.cos(a) - .10) for a in an], FL * (1 - .14 * np.abs(np.linspace(-1, 1, 9)) ** 2), 'pecf', 'pfR', .03, .07)
ZE = ZT - G(.10, .22, .27) + .02; hh_ = G(.030, .045, .052); fan([(0, YC + .034 + hh_, ZE), (0, YC + .034 - hh_, ZE)], [(.10 + .34 * abs(np.sin(a)) ** 1.5, np.sin(a), -np.cos(a)) for a in np.radians(np.linspace(46, -46, 11))], G(.150, .250, .320) * (1 - .16 * np.cos(np.linspace(-1, 1, 11) * PI / 2) ** 2), 'tailf', 'body3', .02, .06)
for s_ in (1, -1): p0, p1 = surf(unit(V(0, s_ * .52, -.80))), surf(unit(V(0, s_ * .25, -1.0))); fan([p0 - V(0, s_ * .012, 0), p1 - V(0, s_ * .010, 0)], [(.12 + .26 * np.sin(a) ** 2, s_ * np.sin(a), -np.cos(a)) for a in np.radians(np.linspace(100, 22, 7))], G(.075, .130, .160) * np.array([.70, 1.0, 1.05, .95, .80, .62, .44]), 'smallf', 'body2', .02, .06)
# ============================================================ paint: black green and violet leather with a garden of light raked into it
def polar(P): d = P - C0; r = np.linalg.norm(d, axis=1) + 1e-9; return np.degrees(np.arccos(np.clip(d[:, 2] / r, -1, 1))), np.degrees(np.arctan2(np.abs(d[:, 0]), d[:, 1]))
_r = np.random.default_rng(23); KW = unit3(_r.normal(size=(22, 3))) * (PI / G(.050, .056, .060)); KP = _r.uniform(0, TAU, 22); KN = cKDTree(np.array([e[0] for e in NE])); KL = [cKDTree(catmull(q, 60)) for q in LIDP]; TREE = {}
def cells(A, s, seed):  # distance to the next and the second pebble, in units of a pebble
    if s not in TREE: m = int(.80 / s) + 2; g_ = np.stack(np.meshgrid(np.arange(-1, m), np.arange(-m, m), np.arange(-m - 4, m + 4), indexing='ij'), -1).reshape(-1, 3).astype(float); TREE[s] = cKDTree(g_ + np.random.default_rng(seed).uniform(-.34, .34, g_.shape))
    d, _ = TREE[s].query((A - V(0, YC, 0)) / s, k=2, workers=-1); return d[:, 0], d[:, 1] - d[:, 0]
COL = G(['#fff6d6', '#ffe98e', '#ffd23a', '#c9a62a', '#4a3a6c', '#241a52'], ['#fbf3d8', '#e8dcb4', '#b0a078', '#43347a', '#1d1a48', '#0e2622'], ['#fbf4dc', '#e2dac4', '#8f82a8', '#33216c', '#181a40', '#0a221d'])
def _skin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; th, ph = polar(P); n = len(P); y = P[:, 1] - YC; w1, w2 = noise3(P, 2.8, 3) - .5, noise3(P + 5., 9., 3) - .5; fz = smooth(.10, .34, P[:, 2]); ey = np.linalg.norm(A - EY, axis=1); mo = np.linalg.norm((P - MC) * V(1, 1.1, .8), axis=1) / BK; hm = np.zeros(n); em = np.zeros((n, 3))
    d1, c1 = cells(A, G(.024, .026, .026), 5); d2, c2 = cells(A, G(.0115, .0125, .0125), 6); fine = np.clip(smooth(ER * 2.2, ER * 1.2, ey) + smooth(.24, .12, mo), 0, 1); cel = lerp(c1, c2, fine)  # pebbles, smaller round eyes and mouth
    t = np.interp(y + .10 * w1 + .05 * w2 + .012 * (cel - .3) + .05 * fz, G([-.36, -.20, -.04, .10, .24, .36], [-.48, -.27, -.12, .02, .22, .42], [-.52, -.30, -.15, -.02, .20, .42]), [0, .2, .4, .6, .8, 1.]); c = ramp(COL, t); up = smooth(.42, .64, t); c = mix(c, c * V(.55, 1.25, 1.05) + V(0, .012, .008), .7 * smooth(.45, .66, noise3(P + 31., 3.6, 3)) * (up if STG > 1 else up ** 3))  # green comes and goes in the violet
    crease = smooth(.26, .02, cel); c = c * (1 - .52 * crease * lerp(.45, 1., up))[:, None]; hm += .0030 * smooth(0, .42, cel) * lerp(.6, 1., up); gr = noise3(P, 140., 2) - .5; c = c * (1 + .30 * gr)[:, None]; hm += .0007 * gr
    # the garden: furrows of light run round the stones of the face, both eyes and the mouth, and over the back they lose their way like a maze
    sp, WL = G(.050, .054, .056), G(.0062, .0072, .0078); ltop = G(np.zeros(n), smooth(.03, -.05, P[:, 0]), np.ones(n))
    def lev(X_):  # the level line that is drawn: zero is the furrow
        m_ = np.linalg.norm((X_ - MC) * V(1, 1.1, .8), axis=1) / BK; dl = np.stack([np.linalg.norm(X_ - EY * V(q, 1, 1), axis=1) - ER for q in (1, -1)] + [m_ - .070], 1); lo_ = dl.min(1); kk = .040; fi = lo_ - kk * np.log(np.exp(-(dl - lo_[:, None]) / kk).sum(1)); far_ = smooth(.105, .19, fi); return (1 - far_) * np.sin((fi + .010 * (noise3(X_ + 4., 5., 2) - .5)) * PI / sp + .4) + far_ * .82 * np.cos(X_ @ KW.T + KP).sum(1) * (2 / len(KP)) ** .5
    f0 = lev(P); gr_ = np.stack([(lev(P + V(*e_)) - f0) / .0015 for e_ in np.eye(3) * .0015], 1); gr_ -= N * (gr_ * N).sum(1, keepdims=True); di = np.abs(f0) / np.maximum(np.linalg.norm(gr_, axis=1), 12.) + .0016 * (noise3(P + 2., 30., 2) - .5) * 2; nd = KN.query(A, workers=2)[0]; ne_ = smooth(.115, .035, nd)
    WL = WL * lerp(.42, 1.75, smooth(34., 13., np.linalg.norm(gr_, axis=1))) * lerp(.62, 1.25, smooth(.30, .70, noise3(P + 70., 6., 2))) * (1 + .45 * ne_) * lerp(.35, 1., smooth(.38, .66, t))  # width of the line: thin at its ends, thick where two meet
    ed_ = smooth(ER * 1.36 + .008, ER * 1.36 + .026, ey) * smooth(.118, .140, mo) * smooth(-.70, -.58, P[:, 2]); a_ = ed_ * smooth(.36, .54, t) * ltop; ln = smooth(WL + .0014, WL - .0014, di) * a_; ha = smooth(WL * 3.0, WL * .8, di) * a_; core = smooth(WL * .75, WL * .15, di) * ln; half = ltop
    if STG < 3: dt, _ = cells(A, .078, 9); dot = smooth(.235, .185, dt) * ed_ * smooth(.44, .60, t) * (1 - half); ln = np.maximum(ln, dot); core = np.maximum(core, smooth(.17, .05, dt) * dot); ha = np.maximum(ha, smooth(.42, .15, dt) * ed_ * smooth(.44, .60, t) * (1 - half))
    low = smooth(.52, .30, t) * smooth(WL + .0014, WL - .0014, di) * ed_ * (STG == 3) * smooth(.12, .26, t) * smooth(.52, .60, noise3(P + 22., 26., 2)); c = mix(c, X('#5a4a86'), .55 * low)  # below, the lines break up into dark crumbs
    liv = lerp(.45, 1.0, smooth(.34, .66, noise3(P + 50., 3.4, 2))) * (1 + .95 * ne_); c = mix(c, mix(X('#7f8f14'), X('#d8e83c'), core), .92 * ln); em += (mix(X('#8fb01c'), X('#e4f94e'), core) * (ln * lerp(.22, .62, core) * liv)[:, None]) + X('#4f7a14') * (.17 * ha * (1 - ln) * liv)[:, None]; hm = hm * (1 - .6 * ln) - .0026 * ha + .0008 * core  # it burns low in one place and bright in the next, as if something moved below the skin
    # towers of the eyes: ring on ring of folded skin, darker towards the lid
    tw = smooth(ER * 1.75, ER * 1.45, ey) * (P[:, 2] > 0); fo = np.cos((ey + .004 * w2 * 4) * TAU / G(.018, .020, .020)); c = mix(c, c * .72, tw); c = c * (1 + .24 * fo * tw)[:, None]; hm += .0024 * fo * tw; lf = np.minimum.reduce([T_.query(A, workers=-1)[0] for T_ in KL]); lm = smooth(.034, .018, lf) * smooth(ER * 1.30, ER * 1.10, ey); lg = noise3(P * V(70, 30, 70), 1., 3) - .5; c = mix(c, mix(X(G('#4a4568', '#33285e', '#2a1f56')), X(G('#7c7440', '#4d4470', '#3b3a5e')), smooth(.0, .9, N[:, 1] + .6 * lg)), .85 * lm); c = c * (1 + .5 * lg * lm)[:, None]; hm += .0022 * lg * lm; c = mix(c, X('#0c0818'), smooth(ER + .012, ER + .003, ey) * .8)
    # leather draws together round the beak in small folds, inside it is dark
    an = np.arctan2(P[:, 1] - MC[1], P[:, 0]); mr = smooth(.165, .095, mo); pl = np.cos(an * 22 + 5 * w2) * .75 + .45 * np.cos(mo * TAU / .021 + 5 * w2); c = mix(c, X(G('#8a7c4a', '#4a3f66', '#2a2050')), .60 * mr); c = c * (1 + .42 * pl * mr * smooth(.055, .08, mo))[:, None]; hm += .0044 * pl * mr; ins = smooth(-.003, -.012, field(SOLID, P)) * (mo < .13); c = mix(c, X('#0e0616'), ins); hm *= 1 - ins
    # roots of the needles
    rt = smooth(.044, .022, nd); c = mix(c, X('#2a0f66'), .75 * rt); em += X('#5a22d0') * (.22 * rt)[:, None]
    wet = smooth(.40, .62, noise3(P + 21., 11., 3)); ro = np.clip(lerp(.70, .40, wet * lerp(.35, 1., up)) + .22 * crease + .12 * gr, .32, .92); return c, hm, ro, em
def _hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .5); em = np.zeros((n, 3)); nm_ = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm_) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); u = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; q = nm_[j]; T = t[z]
        if q == 'beak': n0 = noise3(P[z], 46., 3) - .5; gl = np.sin(T * 38 + 4 * n0); g = ramp(['#0d0a14', '#1d1626', '#3b2c36', '#8a6a3a', '#e6cf86'], np.clip(T * 1.0 + .16 * n0, 0, 1) ** 1.5); g = g * (1 + .16 * gl + .5 * n0)[:, None] * (1 - .85 * smooth(.045, .012, np.abs(u[z])))[:, None]; c[z] = g; hm[z] = .0010 * gl - .002 * smooth(.05, .01, np.abs(u[z])); r[z] = .34 + .3 * np.abs(n0)
        elif q == 'thorn': g = ramp(['#1c1240', '#4a34a0', '#c9b8ff'], T); c[z] = g; em[z] = g * (.10 * T)[:, None]
        else: c[z] = ramp(['#b3b096', '#e4e1c8', '#fffdf0'], T)
    return c, hm, r, em
K._skin, K._hard = _skin, _hard
def finpaint(P, u, t, c, e):
    ray = np.abs((u * 9) % 1 - .5) * 2; n0 = noise3(P, 34., 3) - .5; g = ramp(['#241648', '#1b1a44', '#2e2a78', '#5a4ab8'], np.clip(t * 1.05 + .25 * n0, 0, 1)); g = g * (1 + .5 * smooth(.35, .05, ray) - .25 * smooth(.5, .95, ray))[:, None]; sp_ = smooth(.80, .92, .5 + .5 * np.cos(t * 30 + 5 * n0 + 2.2 * ray)) * smooth(.12, .3, t) * smooth(.95, .8, t) * smooth(.35, .6, noise3(P + 3, 22., 2)); g = mix(g, X('#dff04a'), .85 * sp_); v = smooth(.955, .985, t); g = mix(g, X('#c9a4ff'), v); return g, X('#d2f03a') * (.34 * sp_)[:, None] + g * (.10 + .30 * v)[:, None]
K.sheetfn = {'pecf': finpaint, 'tailf': finpaint, 'smallf': finpaint}
# ============================================================ the eye: gold and green like old brass, the pupil a dark bean that lies still
from eyes import alive; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k):
    c, e = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .07}); ix, iy, ir = k['iris']; X_, Y_ = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X_, Y_); a = np.arctan2(Y_, X_); al = c[..., 3]; ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); Q = lambda f, s: noise3(np.c_[(np.cos(a) * f).ravel(), (np.sin(a) * f).ravel(), (r * s).ravel()], 1., 3).reshape(x.shape)
    g = ramp(['#fff0a0', '#e6c84a', '#a8b83a', '#4f8a3e', '#17483a', '#0b1a22'], np.clip((r.ravel() - .22) / .80, 0, 1)).reshape(*x.shape, 3); f1, f2 = Q(9., 3.), Q(4., 11.); g = g * (.62 + .76 * f1)[..., None]; g = mix(g, X('#ffe08a'), .75 * smooth(.56, .72, f2) * smooth(.95, .7, r)); g = mix(g, X('#12302a'), .55 * smooth(.40, .28, f2) * smooth(.25, .5, r))
    pw, pt = G(.50, .56, .58), G(.40, .27, .24); q_ = np.hypot(X_ / pw, (Y_ - .06 + .42 * X_ ** 2) / pt); g = mix(g, X('#fff4b8'), .55 * smooth(1.34, 1.10, q_) * smooth(.98, 1.05, q_)); g = mix(g, X('#150a2a'), smooth(1.05, .95, q_)); g = mix(g, X('#3a1c6e'), .5 * smooth(.9, .2, q_) * smooth(.1, -.4, Y_ - .06)); g = mix(g, X('#161028'), smooth(1.0, 1.08, r))
    q = mix(c[..., :3], g, ins); return alive(np.dstack([q, al]), g * .16 * ins[..., None], x, y, iris=(ix, iy, ir), light=(-.42, .10), calm=1, glint=G(.40, .26, .26), edge=.07)
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):
    p = _ey(iris, one, S); v = p['v']; c = EY * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = v - c; p['n'] = unit3(d); p['v'] = c + unit3(d) * (ER + .0022); p['rough'] = .85; return p
K._eyes = _eyes
# ============================================================ the wheel: real sand, one colour, raked. It hangs round him like a collar; 24 spokes, violet light in the furrows, and one place where it is not finished
WB = rad(G(24, 9, 7)); E1, E2, E3 = V(1, 0, 0), V(0, np.cos(WB), -np.sin(WB)), V(0, np.sin(WB), np.cos(WB)); RO = rad(G(16, 0, 0)); E1, E2 = E1 * np.cos(RO) + E2 * np.sin(RO), E2 * np.cos(RO) - E1 * np.sin(RO); DC = C0 + V(0, G(-.06, 0, -.03), G(.0, -.10, -.12)); R0, R1 = G(.36, .38, .40), G(.505, .64, .735); UVK = 2.5; RNG = np.random.default_rng(12); OFF = .5; NS = 24
DRAWN = G({**{i: -.4 for i in range(24)}, **{i: 1.2 for i in range(7, 20)}, 6: .7, 20: .8, 5: .3, 21: .35}, {**{i: -.3 for i in range(24)}, 2: .20, 3: .44, 4: .78, **{i: 1.2 for i in range(5, 12)}, 12: .84, 13: .52, 14: .24}, {1: .92, 2: .52, 3: -.4, 4: -.4, 5: .30, 6: .86})
def drawn(a): x = (np.asarray(a) / TAU * 24 - OFF) % 24; xs = np.arange(25); L = np.array([DRAWN.get(i % 24, 1.2) for i in xs]); return np.interp(x, xs, L) - .16 * np.abs(x - np.round(x)) * 2 * (np.interp(x, xs, L) < 1.1)
def rim(a): return 1 + (.030 * np.cos(np.asarray(a) * 24 - OFF * TAU) + G(.05, .02, 0.) * np.sin(np.asarray(a) * 5 + 1)) * 1.
RH, RP = np.random.default_rng(3).uniform(.80, 1.10, 24), np.random.default_rng(4).random(24)
def sn(s, a, f, sd=0.): s, a = np.broadcast_arrays(np.asarray(s, float), np.asarray(a, float)); q = R0 + (R1 - R0) * s; return noise3(np.c_[(q * np.sin(a)).ravel(), (q * np.cos(a)).ravel(), np.full(s.size, sd)], f, 2).reshape(s.shape)
def parts_of(s, a):  # what his kind really builds on the sea floor: sharp ridges that run outwards, a second row that starts between them, a ring in the middle, ripples in the valleys
    ph = np.asarray(a) / TAU * 24 - OFF + .07 * np.sin(np.asarray(s) * 7 + 2) + .34 * (sn(s, a, 7.) - .5); i = np.round(ph).astype(int) % 24; tri = 1 - 2 * np.abs(ph - np.round(ph)); t2 = np.clip((.62 - tri) / .62, 0, 1) * smooth(.52, .72, s); mid = smooth(.25, .37, s) * smooth(1.04, .72, s)
    h = np.maximum(tri ** 1.35 * RH[i] * (.76 + .24 * np.cos(TAU * (np.asarray(s) * 2.6 + RP[i]))), .52 * t2 ** 1.2) * mid; h = np.maximum(h, .82 * np.exp(-np.abs(np.asarray(s) - .19) / .034) * smooth(.02, .10, s)); crest = np.maximum(tri, t2)
    deep = smooth(.34, .06, crest) * smooth(.27, .34, s) * smooth(.92, .74, s); deep = np.maximum(deep, np.exp(-((np.asarray(s) - .268) / .014) ** 2)); x = TAU * (np.asarray(s) * G(8, 12, 15) + .55 * tri + 1.1 * (sn(s, a, 9., 5.) - .5)); rip = (.5 + .5 * np.sin(x + .65 * np.sin(x))) * smooth(.97, .60, crest) * smooth(.27, .36, s); return h, deep, rip, crest * mid
HR = G(.042, .058, .072)
def relief(s, a): return HR * parts_of(s, a)[0] + .006
def place(s, a, z): r = (R0 + (R1 - R0) * s * rim(a)); dish = -.075 * np.clip(s, 0, 2) ** 1.7; return DC + (E1 * (r * np.sin(a))[..., None] + E2 * (r * np.cos(a))[..., None] + E3 * (dish + z)[..., None])
MV, MF, MU, MW, nb_ = [], [], [], [], 0
def add(v, f, u, w):
    global nb_
    MV.append(np.asarray(v, float)); MF.append(np.asarray(f, int) + nb_); MU.append(u); MW.append(w); nb_ += len(v)
def grid_f(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
PUV = .88
def disc(sd, ns, na):
    s = np.linspace(0, 1.08, ns); a = np.arange(na + 1) / na * TAU; S_, A_ = np.meshgrid(s, a, indexing='ij'); h_ = relief(S_, A_); f = grid_f(ns, na + 1); sc, ac = S_.ravel()[f].mean(1), A_.ravel()[f].mean(1); f = f[sc < drawn(ac) + .14]; v = place(S_, A_, h_ * sd * (1. if sd > 0 else .5)).reshape(-1, 3); z = f[0]; f = f if np.cross(v[z[1]] - v[z[0]], v[z[2]] - v[z[0]]) @ E3 * sd > 0 else f[:, ::-1]; us = np.unique(f); rm = np.full(len(v), -1); rm[us] = np.arange(len(us)); r_ = (R0 + (R1 - R0) * S_ * rim(A_)).ravel() / (UVK * R1); add(v[us], rm[f], np.c_[.5 + r_ * np.sin(A_.ravel()), (.5 - r_ * np.cos(A_.ravel())) * PUV][us], 'ring0')
disc(1, G(22, 34, 44), 24 * G(8, 11, 14)); disc(-1, 9, 24 * 5)
OCT = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.]]); OF = np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]])
def grain(p, r, w): q = RNG.normal(size=(3, 3)); q, _ = np.linalg.qr(q); q = q * np.sign(np.linalg.det(q)); add(p + (OCT * r * RNG.uniform(.75, 1.2, 3)) @ q.T, OF, np.tile([(int(RNG.choice(3, p=[.5, .36, .14])) + .5) / 5, PUV + (1 - PUV) * .55], (6, 1)), w)
aE = (G(21, 14, 1.6) + .6 + OFF) / 24 * TAU  # a thin trail of sand runs on from the end of the line, as if a finger were still drawing
for q in np.linspace(0, 1, G(34, 60, 110)): grain(place(np.array(.62 + .55 * q ** 1.4), np.array(aE + (1.1 if STG != 3 else .95) * q), np.array(.03 + .10 * q)) + RNG.normal(size=3) * (.005 + .022 * q), RNG.uniform(.0035, .0075) * (1.15 - .55 * q), 'ring0')
for _ in range(G(110, 240, 420)):  # the edge does not end: grains run on over the floor of the sea
    a_ = RNG.uniform(0, TAU); q = abs(RNG.normal()) * .16
    if drawn(a_) > 1: grain(place(np.array(.95 + q), np.array(a_), np.array(.006 + .05 * RNG.random() ** 3)) + RNG.normal(size=3) * .004, RNG.uniform(.0022, .0052) * (1.1 - 1.4 * min(q, .5)), 'ring0')
def shell(a, k, big=1.):  # a scallop on the crest of a spoke
    o = place(np.array(.60), np.array(a), relief(np.array(.60), np.array(a)) + .026); up = unit(E1 * np.sin(a) + E2 * np.cos(a) + E3 * .30); sd = unit(np.cross(up, E3)); nn = unit(np.cross(sd, up)); nn = nn * np.sign(nn @ E3); s_ = .042 * big; m = 15; t = np.linspace(-1.75, 1.75, m); wv = np.cos(np.arange(m) * PI); ed = o + (sd * np.sin(t)[:, None] + up * np.cos(t)[:, None]) * (s_ * (1 + .06 * wv))[:, None]; hb = o - up * s_ * .80; md = (ed + hb) / 2 + nn * (s_ * (.42 + .08 * wv))[:, None]; bk = o - nn * s_ * .10
    v = np.vstack([hb[None], md, ed, bk[None]]); g = [[0, 1 + j, 2 + j] for j in range(m - 1)] + [z for j in range(m - 1) for z in ([1 + j, m + 1 + j, 2 + j], [2 + j, m + 1 + j, m + 2 + j])] + [[m + 1 + j, 2 * m + 1, m + 2 + j] for j in range(m - 1)] + [[0, 2 * m + 1, m + 1], [0, 2 * m, 2 * m + 1]]; g = np.array(g); g = g if np.cross(v[g[3][1]] - v[g[3][0]], v[g[3][2]] - v[g[3][0]]) @ nn > 0 else g[:, ::-1]; add(v, g, np.c_[np.r_[3.5 / 5, 3.5 / 5 + .07 * np.sin(t / 1.35), 3.5 / 5 + .09 * np.sin(t / 1.35), 3.5 / 5], np.r_[PUV + .01, np.full(m, PUV + .055), np.full(m, PUV + .11), PUV + .06]], 'ring0')
for i, k_ in G(((14, .8),), ((8, 1.1), (11, .9)), ((1, 1.35), (8, 1.0), (14, 1.2), (19, .9))): shell((i + OFF) / 24 * TAU, i, k_)
def sand(bn, bi, one, S):
    S = 1536; y, x = np.mgrid[0:S, 0:S] / (S - 1.); px, py = (x - .5) * UVK * R1, (.5 - y / PUV) * UVK * R1; r = np.hypot(px, py); a = np.arctan2(px, py) % TAU; s = np.clip((r - R0) / ((R1 - R0) * rim(a)), 0, 1.3); hh, deep, rip, cr_ = parts_of(s, a); fz3 = lambda f, sd, o=2: noise3(np.c_[px.ravel(), py.ravel(), px.ravel() * 0 + sd], f, o).reshape(S, S) - .5; n1, n2 = fz3(130., 0.), fz3(5., 3., 3); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
    d1, d0 = np.gradient(hh); sl = (d0 * np.cos(a) + d1 * np.sin(a)) * S / (UVK * R1); sl = np.clip(sl * .010, -.22, .22)  # one flank of every ridge lies in the light, the other in the shade
    g = R(['#7c5a44', '#ae8a62', '#d2b181', '#ecd6a6', '#fdf0cc'], sl + .12 + .74 * hh + .08 * n2 + .15 * (rip - .5) * smooth(.9, .3, hh)); g = g * (1 + .42 * n1)[..., None]; g = mix(g, X('#fff8e2'), .70 * smooth(.90, .985, cr_)); sk_ = np.random.default_rng(8).random((S // 2, S // 2)).repeat(2, 0).repeat(2, 1); g = mix(g, X('#fff6dc'), .5 * (sk_ > .975)); g = mix(g, X('#4a3628'), .4 * (sk_ < .02))
    g = mix(g, X('#3c2438'), .70 * deep); co = deep ** 2.5 * smooth(-.10, .16, fz3(9., 7.)) * (1 - .35 * rip) * np.maximum(smooth(.26, .50, s) * smooth(.90, .52, s) * smooth(.16, .0, cr_) * G(.40, .85, 1.), G(.25, .60, .75) * np.exp(-((np.asarray(s) - .268) / .012) ** 2)); g = mix(g, X('#8a4cff'), .80 * co); e = X('#7a34ff') * (.62 * co + .05 * deep)[..., None]; m_ = UVK * R1 / S; Hn = .0034 * rip + .0016 * n1 + .010 * hh; dy, dx = np.gradient(Hn, m_ / PUV, m_); nn_ = np.dstack([-dx, dy, np.ones((S, S))]); nn_ /= np.linalg.norm(nn_, axis=2, keepdims=True)
    q_ = np.minimum((1.04 - s) / .30, (drawn(a) - s) / .20) + .55 * fz3(8., 11.) + .16 * smooth(.4, 1., cr_); sp_ = .55 * np.random.default_rng(6).random((S // 4, S // 4)).repeat(4, 0).repeat(4, 1) + .45 * np.random.default_rng(7).random((S // 2, S // 2)).repeat(2, 0).repeat(2, 1); al = np.where(q_ > .12 + .80 * sp_, 1., 0.); al[y > PUV] = 1.  # towards the edge the sheet breaks up into single grains
    lo = y > PUV; k = np.clip((x * 5).astype(int), 0, 4); yy = (y - PUV) / (1 - PUV); g2 = np.array([X(q) for q in ('#d6b988', '#b08e60', '#8a4cff', '#efe6da', '#efe6da')])[k]; gl = .5 + .5 * np.cos(yy * 34); g2 = np.where((k >= 3)[..., None], mix(mix(X('#6a4a8a'), X('#f4ecdf'), smooth(.05, .55, yy)), X('#8a6ab0'), .45 * smooth(.6, 1., gl)), g2 * (.8 + .4 * yy)[..., None]); g[lo] = g2[lo]; e[lo] = (np.where((k == 2)[..., None], g2 * .6, 0 * g2))[lo]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)).clip(0, 1) * 255 + .5).astype(np.uint8)); v, f = np.vstack(MV), np.vstack(MF); print('sand', len(f)); nn_[lo] = [0, 0, 1.]; return dict(normal=Image.fromarray(((nn_ * .5 + .5) * 255 + .5).astype(np.uint8)), name='sand', v=v, n=kit.normals(v, f), uv=np.vstack(MU), f=f, w=np.vstack([one(len(v_), w) for w, v_ in zip(MW, MV)]), color=Image.fromarray(np.dstack([np.asarray(im(g)), (al * 255).astype(np.uint8)]), 'RGBA'), emit=im(e), rough=.95)
# ============================================================ venom: it stands in every needle like colour in a glass pen, a few of the lowest let go of a drop, and one hangs from the point of the beak
QV, QF, QU, QW, nq_ = [], [], [], [], 0; RV = np.random.default_rng(31); GV, GF, GU, GW, ng_ = [], [], [], [], 0
def putv(v, f, u, w):
    global nq_
    QV.append(np.asarray(v, float)); QF.append(np.asarray(f, int) + nq_); QU.append(u); QW.append((w, len(v))); nq_ += len(v)
def vdrop(p, r, w, st=1.5, t0=0., t1=.9, n=9, m=10):  # round below, drawn out to a point above
    a, q = np.linspace(-PI / 2, PI / 2, n), np.arange(m + 1) / m * TAU; k = np.sin(a); wd = np.cos(a) * np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1); v = np.stack([np.outer(wd, np.cos(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3) * r + p; putv(v, grid_f(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .28 + .02, np.repeat(np.linspace(t0, t1, n), m + 1)], w)
def quill(p, d, L_, r, w, var):  # glass outside, poison inside
    global ng_
    m, sg = (10, 8) if L_ > .13 * LS else (7, 6); t = np.linspace(0, 1, m); bk = unit(np.cross(np.cross(d, V(0, -.2, -1)), d)); C = p + d * (t * L_ - .006)[:, None] + bk * (G(.30, .12, .10) * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(.3, .2, .9))); q = np.cross(T, u); a = np.arange(sg + 1) / sg * TAU; W = r * np.interp(t, [0, .08, .35, .7, .92, 1], [1.35, 1.02, .78, .45, .17, .015]); ring = lambda C_, W_, i: (C_[:, None] + (u[i][:, None] * np.cos(a)[None, :, None] + q[i][:, None] * np.sin(a)[None, :, None]) * W_[:, None, None]).reshape(-1, 3); v = ring(C, W, np.arange(m)); f = grid_f(m, sg + 1); z = v[f[2 * sg + 1]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - C[1]) > 0 else f[:, ::-1]; GV.append(v); GF.append(f + ng_); ng_ += len(v); GU.append(np.c_[(np.tile(a / TAU, m) * .94 + .03 + var % 4) / 4, np.repeat(t, sg + 1) * .98 + .01]); GW.append((w, len(v)))
    lv = RV.uniform(.50, .86); mm = m - 2; tt = np.linspace(.05, lv, mm); j = np.clip(np.round(tt * (m - 1)).astype(int), 0, m - 1); C2 = np.array([np.interp(tt, t, C[:, k]) for k in range(3)]).T; W2 = np.interp(tt, t, W) * .60 * np.r_[np.ones(mm - 1), .15]; v = ring(C2, W2, j); f = grid_f(mm, sg + 1); z = v[f[2 * sg + 1]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - C2[1]) > 0 else f[:, ::-1]; putv(v, f, np.c_[np.tile(a / TAU, mm) * .14 + .33, np.repeat(np.linspace(0, 1, mm), sg + 1) * .96 + .02], w); return C[-1]
TIPS = []
for i, ((p, L_, r, kd), d) in enumerate(zip(NE, ND)):
    for sx in (1, -1):
        s_ = V(sx, 1, 1); k_ = 1. if STG != 2 or kd else RV.choice([.45, .7, 1., 1.15]); TIPS.append((quill(p * s_ + d * s_ * r * .7, d * s_, L_ * k_, r * RD, bone_z(p[2]), i + (sx > 0) * 2), bone_z(p[2]), kd))
lowest = sorted([q for q in TIPS if q[2] == 0], key=lambda q: q[0][1]); lowest = [lowest[i] for i in G((0,), (0, 3, 5), (0, 3, 4, 7))]
for i, (q, w, _) in enumerate(lowest): R_ = G(.013, .017, .020) * (1. - .08 * i); vdrop(q - V(0, R_ * 1.0, 0), R_, w, 1.6); (i % 2 == 0) and STG > 1 and vdrop(q - V(0, .115 + .03 * i, 0), R_ * .72, w, 1.7, n=7, m=8)
vdrop(BT - V(0, .018 * BK, -.001), .0135 * G(.7, .9, 1.), 'head', 1.55)
def venom(bn, bi, one, S):
    v, f, u = np.vstack(QV), np.vstack(QF), np.vstack(QU); S = 512; y, x = np.mgrid[0:S, 0:S] / (S - 1.); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3); hl = np.exp(-((x - .10) / .016) ** 2 - ((y - .62) / .07) ** 2); g = R(['#ff9af4', '#d83cff', '#8a24f4', '#4a18c0', '#2c0c78', '#1c0850'], y); g = mix(g, V(1, 1, 1), .7 * hl); c, e = g * .85, g * (.42 - .26 * y)[..., None]; n0 = noise3(np.c_[(np.cos((x - .33) / .14 * TAU) * 1.5).ravel(), (np.sin((x - .33) / .14 * TAU) * 1.5).ravel(), (y * 6).ravel()], 1., 3).reshape(S, S) - .5
    L = x >= .31; g = R(['#2c0c78', '#5a18d0', '#9a2cff', '#d84aff', '#ff9af4'], y * .92 + .30 * n0); g = mix(g, X('#ffe0ff'), .7 * smooth(.95, .985, y)); c[L] = g[L]; e[L] = (g * (.24 + .50 * smooth(.2, 1., y))[..., None])[L]; im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).clip(0, 255).astype(np.uint8)); print('venom', len(f)); return dict(name='venom', v=v, n=kit.normals(v, f), uv=u, f=f, w=np.vstack([one(n, w) for w, n in QW]), color=im(c), emit=im(e), rough=.35)
def glass(bn, bi, one, S):
    v, f, u = np.vstack(GV), np.vstack(GF), np.vstack(GU); S = 512; y, x = np.mgrid[0:S, 0:S] / (S - 1.); al_ = (x * 4 % 1 - .03) / .94 * TAU; k = np.floor(x * 4).clip(0, 3); n0 = noise3(np.c_[(np.cos(al_) * 2 + 7 * k).ravel(), (np.sin(al_) * 2).ravel(), (y * 9).ravel()], 1., 3).reshape(S, S) - .5; ri = .5 + .5 * np.cos(al_ * 5); gr_ = np.sin(y * 70 + 5 * n0) * smooth(.75, .3, y); c = ramp(['#150b30', '#2a1766', '#6a4ad0', '#b9a2ff', '#eee6ff'], np.clip(y * 1.05 + .2 * n0, 0, 1).ravel()).reshape(S, S, 3) * (1 + .18 * gr_ + .25 * (ri - .5))[..., None]; al = np.clip(np.interp(y, [0, .14, .38, .70, .94, 1], [1., .95, .52, .34, .50, .75]) + .16 * n0 + .16 * (ri - .5), .16, 1); im = lambda q: (srgb(q.clip(0, 1)).clip(0, 1) * 255 + .5).astype(np.uint8); print('glass', len(f)); return dict(name='glassneedle', v=v, n=kit.normals(v, f), uv=u, f=f, w=np.vstack([one(n, w) for w, n in GW]), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.06 + .16 * y)[..., None])), rough=.22, blend=True)
K.extra = [sand, venom, glass]; _wg = kit.write_glb
if STG == 2:  # one side is already a balloon, the other has not heard about it yet
    def warp(p): p = np.asarray(p, float); o = p - C0; bal = smooth(-.02, .40, -o[:, 0]) * smooth(.52, .12, o[:, 2]) * smooth(-.62, -.35, o[:, 2]); s_ = 1 + .30 * bal - .12 * smooth(.02, .42, o[:, 0]) * smooth(.52, .12, o[:, 2]) * smooth(-.62, -.35, o[:, 2]); return C0 + o * np.c_[s_, 1 + (s_ - 1) * .72, 1 + (s_ - 1) * .40] + V(0, 1, 0) * (.04 * bal)[:, None]
    def warpn(p, n): h_ = 1e-4; J = np.stack([(warp(p + V(*e)) - warp(p - V(*e))) / (2 * h_) for e in np.eye(3) * h_], 2); return unit3(np.einsum('ijk,ik->ij', np.linalg.inv(J).transpose(0, 2, 1), n))
    K.warp = (warp, warpn)
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); parts = parts + [g_(bn, bi, one, 512) for g_ in K.extra[:3]]; parts = parts if STG != 2 else [{**q, 'n': K.warp[1](np.asarray(q['v'], float), np.asarray(q['n'], float)), 'v': K.warp[0](q['v'])} for q in parts]; _wg(path, bones, parts, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l]); r = d[20 + l:]
    for m in j['materials']:
        if m['name'].startswith('glass'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: it hangs in the water, does not hurry, and has already decided what it thinks of you
K.pose = G(dict(body1=[.05, .10, .08], body0=[0, .04, 0], head=[.04, .05, 0], pfR=[0, -.10, .40], pfL=[0, .20, -.20]), dict(body1=[-.02, .06, .13], body0=[0, .04, 0], head=[.02, .10, -.06], body2=[0, .08, 0], body3=[0, .14, 0], pfR=[0, -.15, .16], pfL=[0, .35, -.10]), dict(body1=[-.03, .10, -.05], body0=[0, .05, 0], head=[.03, .08, 0], body2=[0, -.12, 0], body3=[0, -.20, 0], jaw=[.05, 0, 0], pfR=[0, -.10, .16], pfL=[0, .30, -.10]))
from wonder import wonder
wonder(K, power=tuple(float(q) for q in C0 + V(0, 0, .15)), reach=G(.34, .52, .60), trace='dust', colors=['#5a22d0', '#c04aff', '#dff04a'])
K.save(res=G(.0062, .0070, .0072), tris=G(28000, 38000, 46000), head_tex=1.7)
