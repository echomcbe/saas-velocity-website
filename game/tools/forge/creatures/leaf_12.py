"""LEAF 12. EUCALULL, the keeper of naps.

One idea: the tree she hugs is her own: it grows out of her belly, winds once round her back and ends over her head in two enormous leaves, and these are her ears; nobody can say who holds whom.
Power: the light in the hollow of the tree over her belly, the bark peels, long strips fly out and wrap whoever is afraid, Everyone Else Sleeps
Real animal, still readable: a koala, by the broad nose, the round ball of a body and the hug. Back, hips and tree wear the same rainbow bark of the gum tree; face, arms and belly are quiet fur.
What cannot be: one bark, one growth, two beings.
For the effects builder: a strip of bark comes loose now and then, sinks slowly and is a leaf when it lands.
Motif: the hanging gum leaf. Big: ears, the curve of the tree. Medium: body. Small: strips of bark.
Colour: eucalyptus blue and mint fur; bark in tangerine, rose, violet, blue, green, lime; guava pink inside the ears.
Differs from the others of the class: the only one that holds something; one clear curve round a ball, ears wider than the animal."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#a9f0cf'
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
class Sl(Leafy, Plume): hugs = []; _eyes = Beast._eyes
K = Sl('leaf_12'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(12)
# ---- colours
def earart(P, N, t, x, c, e): c, h, e = veined('#ffe0d0', 11, .07, rim='#ff9aa0', rimw=.05, amt=.5)(P, N, t, x, c, e); return c, h, e + c * (.10 * smooth(.5, 0, x))[:, None]
K.paint('ear', ['#e88a98', '#f4a8a4', '#f0b8a8', '#a8dcc0', '#5fb8a8'], earart, rough=.62); K.paint('earb', ['#3f7f9a', '#5fa8b0', '#8ad0be', '#5fb8a8'], veined('#d8fff0', 11, .07, rim='#ff9aa0', rimw=.05, amt=.45), rough=.62)
for n_, c_ in (('m0', ['#4a86a8', '#7ac4bc', '#c4f2d8']), ('m1', ['#3c5f9a', '#5a9cb8', '#a4e4d0']), ('m2', ['#2c4a80', '#4a7ab0', '#8cc4d4']), ('m3', ['#25406e', '#3f6aa0', '#8ab8d0'])): K.paint(n_, c_, veined('#f0fff4', 7, .10, rim='#f0a8b0', rimw=.05, amt=.35), rough=.64)
K.paint('claw', ['#4a3a6e', '#2a2148'], rough=.5); K.paint('stem', ['#c85a6a', '#e88a7a'], rough=.6)
K.paint('breath', ['#8a86a8', '#8ad0c0', '#a8f8d4', '#eafff2'], veined('#ffffff', 5, .14, amt=.4), glow=(.25, .45), rough=.6); K.paint('air', ['#8a86b8', '#9ae8cc', '#d8fff0', '#a8f8d8'], glow=(.35, .55), rough=.6)
RB = ['#e8733a', '#d8485e', '#8a3f8e', '#3f63b8', '#2aa0a0', '#4cb45c', '#b8d04a', '#f0b04a']
def rainbow(a, l, P):          # long upright strips, each one colour, the next colour shows under its edge
    q = noise3(np.c_[a * 1.5, l * .55, 0 * a], 1.5, 3); k = np.clip((q - .22) / .56, 0, .999) * len(RB); i = np.floor(k).astype(int); f = k - i; C = np.array([hexc(z) for z in RB]); c = C[i]; edge_ = smooth(.10, .0, np.minimum(f, 1 - f)); return mix(c, c * .45, edge_ * .8) * (.84 + .32 * noise3(np.c_[a * 9, l * 1.2, 0 * a], 1.4, 2))[:, None], edge_
def barkart(P, N, t, x, c, e): c, ed = rainbow(x * 1.6 + t * 1.5, t * 7, P); return c, -.004 * ed, c * .06
K.paint('bark', ['#ffffff'], barkart, rough=.45); K.paint('strip', ['#ffffff'], lambda P, N, t, x, c, e: ((lambda k: (np.array([hexc(z) for z in RB])[k] * (.75 + .5 * t)[:, None], 0 * t, c * .04))(np.clip((noise3(P, 7., 1) - .25) * 2 * len(RB), 0, len(RB) - 1).astype(int))), rough=.5)
# ---- body: a ball that leans on what it holds
H = .92; hc = V(0, .735, .135); K.H, K.hc, K.S, K.L = H, hc, .5, .3; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, .58, .05), hc], V(0, .58, .05)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .22, -.10]); B('spine', 'hips', [0, .36, -.10]); B('chest', 'spine', [0, .48, -.02]); B('neck', 'chest', [0, .60, .05]); B('head', 'neck', M(0, -.09, -.06)); B('jaw', 'head', M(0, -.09, .04))
b.ell('hips', [0, .235, -.09], [.305, .235, .290], .10); b.ell('spine', [0, .38, -.07], [.285, .250, .265], .12); b.ell('chest', [0, .52, .0], [.225, .150, .190], .12); b.cap('neck', [0, .56, .02], M(0, -.03, -.03), .175, .170, .10)
K.bleg = [V(.175, .20, -.02), V(.300, .165, .200), V(.235, .070, .310)]
for q, p in zip(('ba', 'bb', 'bc'), K.bleg): K.pair(q, {'ba': 'hips', 'bb': 'ba', 'bc': 'bb'}[q], p)
b.ell('baR', [.245, .185, .090], [.120, .145, .185], .06, rot(10, 24, 0)); b.cap('bbR', [.300, .150, .19], [.235, .085, .29], .078, .058, .05); b.ell('bcR', [.232, .088, .335], [.066, .078, .058], .03, rot(-14, 10, 0))
for i, a in enumerate((-.9, -.3, .3, .9)): p = V(.232 + .055 * np.sin(a), .128 + .030 * np.cos(a), .372); b.ell('bcR', p, [.021, .028, .021], .010); K.claws.append(('bcR', p + V(0, .022, .010), V(a * .2, .8, .6), .55))
BC, BR0 = V(0, .400, .400), .088; HD = unit(V(.90, .02, .42)); AR = [V(.205, .515, .03), V(.325, .385, .20), BC + HD * (BR0 + .036)]          # the dream it holds, and the hand that lies on it
K.limb('f', 'chest', AR, [.092, .074, .052], None, bulge=(1.25, 1.2), k=.06); HF = unit(V(-.55, 0, .84)); b.cap('fbR', AR[2], BC + unit(HD + HF * .22) * (BR0 + .022), .050, .040, .03)
for i, (up_, ln) in enumerate(((.62, .62), (.26, .82), (-.10, .86), (-.44, .72), (.95, .20))):          # four fingers and a thumb, soft pads, one claw each
    t_ = unit(HF + V(0, up_, 0)); Q_ = [BC + unit(HD + V(0, up_ * .16, 0) + t_ * q) * (BR0 + h) for q, h in ((.16, .022), (.16 + ln * .36, .024), (.16 + ln * .72, .017))]
    b.cap('fbR', Q_[0], Q_[1], .0215, .0195, .010); b.cap('fbR', Q_[1], Q_[2], .0195, .0170, .006); K.claws.append(('fbR', Q_[2] + unit(Q_[2] - Q_[1]) * .010, unit(Q_[2] - Q_[1]) - unit(Q_[2] - BC) * .15, .62))
# ---- head: broad, soft cheeks, one big nose, two sleeping lids
c, e = K._c, K._e; m_ = lambda *a: tuple(q / H for q in a)
b.ell('head', hc, [.215, .180, .185], .06); b.ell('head', M(.115, -.055, .045), [.115, .105, .125], .07); b.cap('head', M(0, .035, .13), M(0, -.045, .185), .072, .070, .06); b.ell('head', M(0, -.085, .165), [.092, .058, .070], .04); b.ell('head', M(0, -.004, .232), [.046, .066, .036], .012); b.ell('jaw', M(0, -.122, .120), [.085, .045, .085], .04)
b.cut('head', M(.112, .010, .178), [.070, .052, .030], .045, rot(4, 30, -8)); LO, LD = M(.110, .008, .136), unit(V(.50, .02, .87)); b.cap('head', M(.055, .074, .176), M(.165, .074, .120), .020, .016, .045)
K.nz = .26; K.mouth(-.102 / H, .185 / H, .25 / H, .0018, .044, 0., .0); K.nos = []; K.freeze()
LU = unit(np.cross(V(0, 1, 0), LD)); LV = np.cross(LD, LU)
def eyeb(P, N, t, x, c, e):          # amber, round pupil, one fixed light; the upper lid hangs half over it
    N = N * np.c_[np.where(P[:, :1] < 0, -1., 1.), np.ones((len(P), 2))]          # the other eye is a mirror picture
    f = np.clip((t - .5) * 2, 0, 1) ** 1.2; an = noise3(N * 9., 1., 3); c = ramp(['#141430', '#141430', '#2a2030', '#a85a1e', '#f0a43a', '#ffd878', '#f0b040', '#0c0a10', '#060508', '#060508'], f); ir = smooth(.24, .32, f) * smooth(.76, .70, f); c = c * (1 - .35 * ir * smooth(.45, .62, an))[:, None]; sp = smooth(.978, .989, N @ unit(LD + V(-.02, .20, .10))); return mix(c, hexc('#fffcf0'), sp), 0 * t, c * (.30 * ir)[:, None] + sp[:, None] * .9
K.paint('eyeb', ['#ffffff'], eyeb, rough=.12); K.orb(LO, (.052, .050, .046), 'eyeb', 'head', LD, 21, 28, mirror=True); K.paint('lidp', ['#6fb8c0', '#86ccc6', '#5a9ab0'], rough=.7)
K.tube([LO + LU * a_ + LV * b_ + LD * c_ for a_, b_, c_ in ((-.058, .004, .004), (-.034, .024, .030), (0, .031, .039), (.034, .025, .030), (.058, .000, .004))], [.004, .020, .026, .020, .004], 'lidp', 'head', 14, 9, True)
# ---- the ears: two enormous gum leaves with fold, wave and thickness
EO, _ = K.hit(M(.10, .06, -.01), V(.85, .75, -.10), .3); K.pair('ear0', 'head', EO); EN = unit(V(.10, .52, .85)); ED = unit(V(.93, .36, -.12))
def ear():
    m, nx = 30, 13; t = np.linspace(0, 1, m); X = np.linspace(-1, 1, nx); C = catmull([EO - ED * .03, EO + V(.16, .105, -.005), EO + V(.38, .085, .015), EO + V(.57, -.055, .045), EO + V(.66, -.265, .075)], m); T = unit3(np.gradient(C, axis=0)); N0 = unit3(EN - T * (T @ EN)[:, None]); Q = np.cross(T, N0); W = pch([0, .05, .16, .38, .62, .84, .95, 1], [.030, .070, .150, .205, .178, .095, .034, .001])(t)
    G = np.stack([C + Q * (W * x)[:, None] + N0 * (W * (.36 * abs(x) ** 1.4) + .020 * np.sin(t * 15 + (1.3 if x > 0 else 0)) * abs(x) ** 2.2 * smooth(0, .2, t) * (1 - t ** 5) - .010 * np.abs(np.sin((t - .20 * abs(x)) * PI * 11)) * abs(x) * (1 - t))[:, None] for x in X]); th = (.0065 * (1.05 - np.abs(X) ** 3))[:, None, None] * N0[None]
    i, j = [q.ravel() for q in np.meshgrid(np.arange(nx - 1), np.arange(m - 1), indexing='ij')]; F = np.concatenate([np.c_[i * m + j, i * m + j + 1, (i + 1) * m + j], np.c_[(i + 1) * m + j, i * m + j + 1, (i + 1) * m + j + 1]])
    for sg, pal in ((1, 'ear'), (-1, 'earb')):
        v = (G + sg * th); nn = np.tile(N0, (nx, 1)) * sg; f = F; vv = v.reshape(-1, 3); q = np.cross(vv[f[:, 1]] - vv[f[:, 0]], vv[f[:, 2]] - vv[f[:, 0]]); f = f if (q * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]
        for bn, a_, z_ in (('ear0R', 0, m - 1),): jj = np.tile(np.r_[j, j], 1); keep = (jj >= a_) & (jj < z_); K.mesh(vv, f[keep], np.tile(t, nx), np.repeat(np.abs(X), m), pal, bn, True)
    K.tube(C[:27] - N0[:27] * .004, [.020, .013, .009, .003], 'stem', 'ear0R', seg=7, raw=True, mirror=True) if False else None
ear()
# ---- the tree: out of the belly, up between the arms, once round her, over the head, and there it forks into the ears
TP_ = [V(0, .20, .10), V(0, .275, .330), V(.0, .400, .400), V(.13, .545, .455), V(.42, .640, .260), V(.44, .700, -.080), V(.20, .800, -.300), V(-.04, .935, -.235), V(-.02, 1.030, -.060)]; TC_ = catmull(TP_, 60); TR_ = [.120, .098, .086, .080, .074, .068, .060, .050, .040]
def trunk(a, b_, bone): t0, t1 = a / 59, (b_ - 1) / 59; q = np.linspace(t0, t1, b_ - a); K.tube(TC_[a:b_], np.interp(q, np.linspace(0, 1, 9), TR_), 'bark', bone, seg=12, raw=True, gnarl=.10, tw=1.2, t0=t0, t1=t1)
trunk(0, 26, 'chest'); trunk(25, 42, 'chest'); trunk(41, 60, 'head')
for sg in (1, -1): E_ = EO * V(sg, 1, 1); K.tube([TC_[57], lerp(TC_[59], E_, .45) + V(0, .055, 0), E_ + V(.02 * sg, .015, 0), E_ + V(.13 * sg, .085, -.005)], [.040, .034, .027, .010], 'bark', 'head', 14, 8)
g8 = np.random.default_rng(8); it = {}
for i in range(20):          # strips that have come loose, curling away; none on face or arms
    j = int(g8.uniform(20, 56)); T_ = unit(TC_[j + 1] - TC_[j]); a = g8.uniform(0, 6.28); u_ = unit(np.cross(T_, V(.2, .9, .3))); w_ = np.cross(T_, u_); n = u_ * np.cos(a) + w_ * np.sin(a)
    if np.linalg.norm(TC_[j] - hc) < .24: continue
    it.setdefault('chest' if j < 41 else 'head', []).append((TC_[j] + n * np.interp(j / 59, np.linspace(0, 1, 9), TR_) * .92, unit(V(0, -1, 0) + n * .35 + T_ * g8.normal(0, .3)), n, g8.uniform(.09, .18), g8.uniform(.010, .017), .55))
for i in range(24):
    a, y = lerp(1.7, 4.58, (i % 8 + .5 * (i // 8 % 2)) / 7.5), (.24, .36, .47)[i // 8]; p, n = K.hit(V(0, y, -.07), V(np.sin(a), .06, np.cos(a)), .6); it.setdefault('hips' if y < .30 else 'spine' if y < .42 else 'chest', []).append((p - n * .004, V(0, -1, 0) + n * .22, n, g8.uniform(.11, .20), g8.uniform(.013, .022), .42))
for bn, q in it.items(): K.blades(q, 'strip', bn, 'lance', 7, 3, fold=.1, thick=.05)
K.claw(1.)
K.lay()
# ---- skin
def mask(A, N, q, P): D = A - M(.112, .008, .15); r = np.linalg.norm(D / V(.092, .062, .12), axis=1); return smooth(1.25, .80, r) * .45, ramp(['#4a8aa4', '#5a9ab0', '#6fb0b4'], np.clip(r, 0, 1)), 0.
def nose(A, N, q, P): D = (A - M(0, -.004, .232)) / V(.050, .070, .042); r = np.linalg.norm(D, axis=1); return smooth(1.12, 1.02, r), ramp(['#17142e', '#2a2650', '#5a5a94'], np.clip(.5 + .5 * N[:, 1] + .2 * N[:, 2], 0, 1)), 0.
def muzzle(A, N, q, P): D = (A - M(0, -.085, .175)) / V(.110, .070, .085); return smooth(1.25, .75, np.linalg.norm(D, axis=1)) * .85, '#eefff2', 0.
def barkm(A, N, q, P):
    """Back, hips and thighs wear the bark of the tree; it ends in ragged strips against the fur."""
    u = np.arctan2(P[:, 0], P[:, 2] + .07); c, ed = rainbow(u * 3.2, P[:, 1] * 6, P); rag = .16 * (noise3(np.c_[u * 9, P[:, 1] * 1.5, 0 * u], 1.4, 2) - .5); bk = np.abs(u) - 1.45 + rag * 2.4 + 1.2 * np.maximum(A[:, 1] - .50, 0); fa = np.linalg.norm(A - lerp(AR[0], AR[1], .5), axis=1); m = smooth(-.02, .05, bk) * smooth(.62, .56, A[:, 1] + rag) * smooth(.12, .16, fa); return m, c, .05
def paws(A, N, q, P): return np.maximum(smooth(.10, .05, np.linalg.norm(A - AR[2] + V(.045, 0, 0), axis=1)), smooth(.375, .395, A[:, 2]) * smooth(.24, .16, A[:, 1])) * .7, '#3a6a8a', 0.
K.coat('#5fa8b4', '#7ac8bc', '#dff8e8', 'fur', .040, marks=[barkm, muzzle, mask, nose, paws], mouthc='#6a5aa8', tone=.12, gap=.32); K.shade = (.60, .56, .82)
K.pose = dict(neck=[.06, .0, .06], head=[.10, .06, .13], ear0R=[0, 0, -.05], ear0L=[0, -.06, .16], root=[0, -.26, 0])
from wonder import wonder
wonder(K, flow=[('ear', .5), ('earb', .5), ('strip', .4)], trace='leaves', power=tuple(V(0, .40, .40)), reach=.24, colors=['#3f63b8', '#4cb45c', '#f0b04a'])
from solid import solid; solid(K)
K.save(res=.0056, tris=44000)
