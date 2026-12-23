"""FAIRY 6. NUVELAINE, the Forty-First Sheep. Size 7.5 m.
IDEA: a sunset cloud that came down to stand on four small dark feet: only the calm little face, the feet and two huge curled horns of pearl are solid.
Power: the two perfect rings of the horns; out of the fleece sheep of mist leap over them one by one and vanish, Until There Are None (summon).
STORY: the sheep we count when we cannot sleep. This one counts us, and lies down when nobody is awake any more.
SIZE: small sleepy eyes in a small face, heavy cloven feet, a whole evening sky of wool, and the lambs of its dream are as big as real lambs.
MOTIF: the round curl (horns, billows, the arc of the leap). COLOUR: peach and cream where the sun lies on it, candy pink, lilac in the folds, violet below; plum face and feet; mint only for the lambs."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
from fairykit2 import *
from eyes import alive
GLOW = '#ffc6dc'; PI = np.pi; rad = np.radians
borrow(globals(), 'sky_03', 'along', 'Plume')
FACE = ['#7a4f94', '#57336f', '#3d2356', '#2c1a44']
def domes(P, cell, seed, soft=.22, box=None):
    """Rising billows: rounded tops, narrow folds between them; no two of one size. 1 on a crest, 0 in a fold."""
    lo, hi = (P.min(0) - cell * 2, P.max(0) + cell * 2) if box is None else box; n = np.ceil((hi - lo) / cell).astype(int); g = np.random.default_rng(seed); Q = np.stack(np.meshgrid(*[np.arange(k) for k in n], indexing='ij'), -1).reshape(-1, 3) + g.uniform(.05, .95, (n.prod(), 3)); Q = lo + Q * cell; R = cell * g.uniform(.72, 1.22, len(Q)); d, i = cKDTree(Q).query(P, k=6, workers=-1); v = 1 - (d / R[i]) ** 2; m = v.max(1, keepdims=True); return np.clip(m[:, 0] + soft * np.log(np.exp((v - m) / soft).sum(1)) * .55, -.4, 1.2)
BOX = (V(-1.7, .2, -2.4), V(1.7, 3., 1.9))
class Cloud(Plume):
    def _skin(s, P, N):   # no dark line around the mouth: a sheep has no lips
        c, h, r, e = Beast._skin(s, P, N); dy = (P[:, 1] - s.my(P)) / s.H; z = s.hp(P)[:, 2]; ins = smooth(.018, .011, np.abs(dy)) * smooth(.40, .72, np.abs(N[:, 1])); lip = smooth(.012, .004, np.abs(dy)) * (z > s.mz[0]) * (z < s.mz[1]) * (1 - ins); return c * ((1 - .16 * lip) / (1 - .55 * lip))[:, None], h, r, e
    def _pal(s, p, t, x, P, N, wob=0.):
        n = len(t)
        if p.get('cloud'):   # x: how deep in a fold, 0 crest .. 1 crease. Large and middle billows are shape, the small ones are painted here
            w = noise3(P, 1.3, 3) - .5; f = noise3(P, 6., 3) - .5; d1 = domes(P + .02 * f[:, None], .105, 5, box=BOX); d2 = domes(P, .052, 8, box=BOX); hgt = np.clip((P[:, 1] - .62) / 1.9, 0, 1)
            lit = .56 + .30 * N[:, 1] + .12 * N[:, 2] + .06 * N[:, 0] + .24 * (hgt - .5) + .24 * w + .11 * (d1 - .55) + .05 * (d2 - .55); lit = np.clip(lit - .52 * smooth(.62, 1., x) + .10 * smooth(.45, .05, x), 0, 1)
            c = ramp(['#7d62c0', '#b07bd0', '#e08fcb', '#ffa3bd', '#ffb7b4', '#ffcdb8', '#ffe2ca', '#fff5e8'], lit); lee = smooth(-.5, -1.4, P[:, 2]) * .5; c = mix(c, c * V(.92, .90, 1.08), lee)
            warm = np.exp(-(np.linalg.norm((P - V(.0, 1.25, -.2)) / V(1.0, .8, 1.0), axis=1)) ** 2) * smooth(.40, .85, x) * smooth(-.75, .1, N[:, 1]); return c, .0085 * d1 + .0040 * d2, np.full(n, 1.), c * (.10 + .10 * lit)[:, None] + hexc('#ff9c74') * (.16 * warm)[:, None]
        if p.get('lamb'):    # x: 0 wool .. 1 face and feet
            d1 = domes(P, .050, 9); lit = np.clip(.62 + .30 * N[:, 1] + .30 * (d1 - .5), 0, 1); c = ramp(['#cfe9e2', '#e6f6ee', '#fff3ea', '#fffaf2'], lit); c = mix(c, ramp(['#c9a6d6', '#e3c2de', '#f3d6e2'], lit), smooth(.3, .8, x)); return c, .0030 * d1 * (1 - smooth(.2, .6, x)), np.full(n, 1.), c * .22
        if p.get('horn'):    # mother of pearl: cream, and a soft rainbow that turns with the surface; only a breath of growth rings
            A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; j = s.hT.query(A)[1]; u = j / 1999.; w = noise3(P, 3.2, 3) - .5; q = u * 20 + .9 * w + .6 * np.sin(u * 9); r = np.abs((q % 1) - .5) * 2; ir = (.60 * N[:, 1] + .40 * N[:, 0] + 1.3 * u + .60 * w) % 1; rb = ramp(['#ffd0dc', '#f3c8f0', '#cfcdfb', '#bfe6f6', '#c9f3df', '#fff2cf', '#ffd0dc'], ir); c = mix(np.tile(hexc('#fbefe8'), (n, 1)), rb, np.clip(.52 + .3 * w, 0, 1)); c = c * (1 - .045 * smooth(.60, 1., r))[:, None]; c = mix(c, hexc('#c39ccb'), smooth(.90, 1., u) * .40 + smooth(.08, .0, u) * .45); c = c * lerp(V(.82, .74, .92), V(1, 1, 1), smooth(-.8, .4, N[:, 1])[:, None]); return c, .0016 * (1 - r ** 4), np.full(n, .58), c * .07
        return Beast._pal(s, p, t, x, P, N, wob)
K = Cloud('fairy_06'); b = K.b; B = b.bone; H = .88; K.alive = .05; K.shade = (.82, .66, .90)
for q, c in (('cloud', '#ffd0c0'), ('horn', '#f8ebe6'), ('lamb', '#fff6ec')): K.pal(q, [c]); K.pals[q][q] = 1
HC = V(0, 1.53, 1.13); K.H, K.hc, K.S, K.L = H, HC, 1., .6; K.nk = [V(0, 1.45, .92)]; K.nb = K.nk[0]; K.tail = [V(0, 1.1, -1.), V(0, 1.1, -1.4)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .98, -.52]); B('spine', 'hips', [0, 1.04, -.05]); B('chest', 'spine', [0, 1.06, .36]); B('neck', 'chest', [0, 1.14, .62]); B('head', 'neck', HC + V(0, -.03, -.13)); B('jaw', 'head', HC + V(0, -.07, .02)); B('tail0', 'hips', [0, 1.10, -.90])
b.cap('neck', [0, 1.18, .62], [0, 1.50, 1.04], .15, .115, .05)
# legs: slim, dark, with knees; the thighs wear breeches of cloud
FR = [V(.235, .86, .46), V(.245, .48, .43), V(.240, .20, .47), V(.245, .10, .48)]; BK = [V(.245, .86, -.56), V(.265, .52, -.49), V(.255, .24, -.65), V(.255, .10, -.62)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
    fr = n == 'f'; kn = J[1] + V(0, 0, .018 if fr else -.022); b.cap(n + 'aR', J[0], J[1], .135, .072, .05); b.ell(n + 'bR', kn, [.066, .074, .068], .025); b.cap(n + 'bR', J[1], J[2], .058, .046, .03); b.ell(n + 'cR', J[2] + V(0, -.005, -.004), [.056, .056, .060], .022); b.cap(n + 'cR', J[2], J[3], .046, .054, .02); b.ell(n + 'cR', J[2] + V(0, -.050, -.055), [.018, .024, .016], .012)
    for sx in (-1, 1): c = J[3] * V(1, 0, 1) + V(sx * .043, 0, .035); b.ell(n + 'cR', c + V(0, .062, -.012), [.040, .064, .072], .006, rot(-16, sx * 7)); b.ell(n + 'cR', c + V(sx * .003, .026, .018), [.041, .032, .086], .005, rot(0, sx * 7))
b.cut('root', [0, -.10, 0], [3., .10, 3.], .004)
# the face: small and wide awake only on the inside
K.mouth = lambda y, z0, z1, *a, **k: Beast.mouth(K, y, z0 + .17, z1, .0022, .2, -4.); K.long(ml=.52, mw=1.06, deep=.62, brow=.35, nose=.56, cheek=1.05); h = K.h; e_ = K._e; e_('head', (0, .058, .12), (.086, .080, .14), .06)
def eyepaint(x, y):
    """The evening star behind half-closed lids."""
    S_ = x.shape; dx, dy = x - .02, y + .27; r = np.hypot(dx, dy) / .78; C = ramp(['#ffc9b4', '#d88fc4', '#7e5cb4', '#3d2c74', '#1f1748'], np.clip((dy.ravel() + .62) / .95, 0, 1)).reshape(*S_, 3); C = mix(C, hexc('#130b2a'), smooth(.56, .44, r)); C = mix(C, hexc('#1a1034'), smooth(.88, 1.0, r)); E = C * (.22 * smooth(-.1, -.55, dy) * smooth(.54, .66, r) * smooth(1., .86, r))[..., None]; g_ = np.zeros(S_)
    for a, b_, z in ((-.20, -.52, .15), (.30, -.36, .11), (.10, -.70, .10), (-.42, -.30, .09), (.44, -.58, .08), (.02, -.24, .07)): g_ = np.maximum(g_, np.exp(-(np.hypot(x - a, y - b_) / (z * .42)) ** 2) + .8 * 0.)
    g_ = np.clip(g_, 0, 1)[..., None]; C = mix(C, hexc('#fff4d8'), g_[..., 0]); return alive(C, C * .05 + E + g_ * hexc('#fff0cc') * .7, x, y, iris=(.02, -.27, .78), pupil=(.50, .50), calm=.9, glow=.5, glint=.35, top=-.10, light=(-.26, -.18))
K.eyeball((.112, .030, .128), (.84, .02, .54), -10, .128, 1.36, [(-1.02, -.20), (-.62, .06), (.0, .14), (.60, .04), (1.10, -.22), (.76, -.56), (.10, -.76), (-.50, -.66), (-.86, -.44)], sink=-.004, hollow=(1.24, .95, .60), lift=.42, rim=(.0018, .0085), paint=eyepaint)
K.ear((.130, .060, -.045), (.390, -.060, .035), .098, flat=.34, face=(.10, -.35, 1), k=.04, mid=.10, inner=.66)
K.freeze(); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ================================================================ the cloud
def cloud(M, lo, hi, bone, res, tris, sizes, gaps, pal='cloud', seed=3, blur=2.6, sm=.03, mirror=False, sway=None, on=None, tag=None, wob=.03):
    """One closed skin over the masses M (a forge.Body): billows of the given sizes stand on it, each size on the skin of the size before."""
    from skimage.measure import marching_cubes; from scipy.ndimage import map_coordinates, gaussian_filter; import fast_simplification as fs; from forge import field
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    g = np.random.default_rng(seed); A = M.arrays(); C_, R_ = [], []; lo, hi = V(*lo), V(*hi); mass = lambda P: field(A, P if sway is None else P - sway(P))
    def full(P):
        d = mass(P)
        for C, Q in zip(C_, R_):
            z, i = cKDTree(C).query(P, k=6, workers=-1); e = z - Q[i]; m = e.min(1); e = m - sm * np.log(np.exp(-(e - m[:, None]) / sm).sum(1)); m = np.minimum(d, e); d = m - sm * np.log(np.exp(-(d - m) / sm) + np.exp(-(e - m) / sm))
        return d
    grad = lambda P, o=.004: np.stack([full(P + q) - full(P - q) for q in np.eye(3) * o], 1) / (2 * o)
    for (r0, r1), gap in zip(sizes, gaps):
        P = g.uniform(lo, hi, (160000, 3)); P = P[np.abs(full(P)) < .06]
        for _ in range(5): P = P - grad(P) * np.clip(full(P), -.2, .2)[:, None] * .8
        P = P[np.abs(full(P)) < .01]; P = P if on is None else P[on(P)]; f = lerp(.72, 1.35, np.clip((noise3(P + 7.7, 1.9, 2) - .3) / .4, 0, 1)) * g.uniform(.85, 1.2, len(P)); T = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
        for i in range(len(P)):
            if not dead[i]: kp.append(i); dead[T.query_ball_point(P[i], gap * f[i])] = True
        q, f = P[kp], f[kp]; rr_ = np.clip((r0 + r1) * .5 * f, r0, r1 * 1.15); C_.append(q - unit3(grad(q)) * (rr_ * .50)[:, None]); R_.append(rr_)
    n = np.ceil((hi - lo) / res).astype(int) + 1; P = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = mass(P); near = np.abs(d) < .30; F = d.copy(); w = np.stack([noise3(P[near] + o, 5., 2) for o in (0, 5.3, 9.1)], 1) - .5; F[near] = full(P[near] + w * wob)
    G = np.clip(F, -.2, .2).reshape(n); G = gaussian_filter(G, .8); G[[0, -1]] = G[:, [0, -1]] = G[:, :, [0, -1]] = .2; v, f, _, _ = marching_cubes(G.astype(np.float32), 0.); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=4); v = v.astype(float); x = np.clip(.5 - map_coordinates(gaussian_filter(G, blur), v.T, order=1) / res * .75 + .12, 0, 1)
    if np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum() < 0: f = f[:, ::-1]
    m = coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v), len(v))); _, lb = connected_components(m, False); big = np.bincount(lb[f[:, 0]]).argmax(); f = f[lb[f[:, 0]] == big]; u, f = np.unique(f, return_inverse=True); f = f.reshape(-1, 3); v, x = v[u], x[u]; S1 = gaussian_filter(G, 1.6); nn = unit3(np.stack([map_coordinates(q, v.T, order=1) for q in np.gradient(S1)], 1)); v = v * res + lo
    x = x if tag is None else tag(v); print('cloud', pal, bone, len(f), 'billows', [len(q) for q in R_])
    if bone: K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T(pal), x]), 8, bone, mirror)); SMOOTH.append((v, nn)); SMOOTH.append((v * V(-1, 1, 1), nn * V(-1, 1, 1))) if mirror else None
    return v, f, x, nn
from forge import Body
SMOOTH = []; M = Body(); E = lambda c, r, k=.12: M.ell('root', c, r, k)
# an animal first: breast, neck, belly, back, rump
E((0, 1.03, .02), (.37, .33, .56)); E((0, 1.02, .46), (.31, .36, .30)); E((0, .98, .66), (.20, .24, .18)); E((0, 1.05, -.52), (.36, .36, .34)); M.cap('root', (0, 1.14, .56), (0, 1.47, .88), .25, .175, .10); E((0, 1.50, .955), (.185, .20, .11), .06); E((0, 1.06, -.92), (.13, .15, .13), .08)
# and behind her the evening cloud, towering and leaning into the wind
M.cap('root', (0, 1.28, -.46), (0, 1.74, -.70), .33, .33, .12); E((0, 1.98, -.72), (.38, .27, .34)); E((0, 2.26, -.86), (.28, .24, .28)); E((0, 2.47, -1.04), (.16, .13, .19), .09); E((0, 1.62, -1.08), (.24, .19, .28)); E((0, 1.42, -.14), (.24, .17, .24)); E((.24, 1.80, -.50), (.20, .17, .20))
SW = lambda P: np.stack([.10 * np.sin((P[:, 1] - 1.3) * 3.0) * smooth(1.3, 1.8, P[:, 1]), 0 * P[:, 0], 0 * P[:, 0]], 1)
CV, CF, CX, CN = cloud(M, (-.95, .45, -1.75), (.95, 2.90, 1.35), 'spine', .0200, 30000, ((.150, .260), (.075, .125)), (.235, .120), sway=SW)
for n, J, par, sc in (('f', FR, 'chest', 1.), ('b', BK, 'hips', 1.12)):
    M = Body(); M.ell('root', J[0] + V(.012, -.03, 0), V(.135, .20, .165) * sc, .06); M.cap('root', J[0] + V(.008, -.10, 0), lerp(J[0], J[1], .74), .115 * sc, .070, .06); cloud(M, J[0] + V(-.225, -.50, -.30), J[0] + V(.28, .26, .30), n + 'aR', .0125, 2600, ((.045, .075),), (.080,), seed=20 + ord(n), mirror=True, sm=.012, blur=2.)
M = Body(); M.ell('root', HC + V(0, .200, -.045) * H, V(.105, .062, .110) * H, .03); M.ell('root', HC + V(0, .165, .055) * H, V(.060, .042, .060) * H, .03); cloud(M, HC + V(-.25, .0, -.25), HC + V(.25, .42, .22), 'head', .0090, 2400, ((.032, .055),), (.055,), seed=11, blur=1.6, sm=.008, wob=.012)
# ================================================================ the horns: one slim round curl of pearl on each side, behind the face
RH, HN = .300, unit(V(.82, .04, .57)); HE = unit(np.cross(V(0, 1, 0), HN)); HU = np.cross(HN, HE); HB = h(.090, .150, -.110); A0 = np.radians(142); CC = HB - HE * np.cos(A0) * RH - HU * np.sin(A0) * RH + HN * .05
ht = np.linspace(0, 1, 110); ang = np.radians(lerp(142, -178, ht)); rr = RH * np.interp(ht, [0, .4, 1], [1., 1., .80]); HP = CC + HE * (np.cos(ang) * rr)[:, None] + HU * (np.sin(ang) * rr)[:, None] + HN * (.20 * ht ** 1.2)[:, None]
HP = np.vstack([catmull([h(.040, .060, -.10), HB, HP[8], HP[14]], 24)[:14], HP[10:]]); HP = even(HP, 72); HR = pch([0, .08, .25, .60, .88, .97, 1.], [.052, .070, .074, .058, .034, .018, .003])(np.linspace(0, 1, 72)); K.hT = cKDTree(even(HP, 2000))
def horn_(C, R, pal, bone, seg=16):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(HN, (n, 1)))); X = np.cross(T, O); a = np.linspace(0, TAU, seg + 1); v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * R[:, None, None]).reshape(-1, 3); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p = i * (seg + 1) + j; f = np.concatenate([np.c_[p, p + 1, p + seg + 1], np.c_[p + 1, p + seg + 2, p + seg + 1]]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), seg + 1) * .999 + 2 * K.T(pal), np.tile(a / TAU, n)]), 8, bone, True))
horn_(HP, HR, 'horn', 'head')
# ================================================================ thin things: lambs of mist, the breath they leave, the evening wind in the fleece, tiny blossoms
S = Paper(K, {'trail': ('mist', 0, .4, .4, 1), 'wisp': ('mist', .4, .4, .8, 1), 'glow': ('mist', .8, .4, 1, .6), **{f'f{i}': ('fray', i / 4, 0, (i + 1) / 4, 1) for i in range(4)}}, dict(mist=1024, fray=1024), blend=('mist', 'fray'), rough=dict(mist=1., fray=1.))
def trail_(t, x): ax = np.abs(x); s_ = nz(t, x, 9, 5, 15, 4); c = rampt(['#ffe9dc', '#fff6ee', '#e4ffef', '#c4f7e2', '#ffe4ee'], t); al = smooth(1., .15, ax) * smooth(.34, .66, s_ + .10) * smooth(0, .12, t) * smooth(1., .80, t) * .72; return c, np.clip(al, 0, 1), c * .55
def wisp_(t, x): ax = np.abs(x); s_, w = nz(t, x, 3.2, 6, 25, 4), nz(t, x, 14, 9, 26, 3); c = rampt(['#ffc3b4', '#ffb0c0', '#f7a6cc', '#dba4e0', '#c7b0f0'], t + .12 * (w - .5)); al = smooth(1., .20, ax) * smooth(.30, .62, s_ + .12) * smooth(1., .45, ax + .5 * t) * (.7 + .5 * (w - .3)) * smooth(0, .10, t) * smooth(1., .30, t); return c, np.clip(al * .34, 0, 1), c * .24
S.paint['trail'], S.paint['wisp'] = trail_, wisp_
S.paint['glow'] = lambda t, x: (lambda r: (rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r), .45 * np.exp(-(r / .38) ** 2) * smooth(1., .8, r), rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r) * .9))(np.hypot(x, 2 * t - 1))
def fray_(cs, sd):
    def f(t, x):   # a torn little cloud: soft lumps, lost edges
        y = 1 - 2 * t; g = np.zeros(t.shape); r_ = np.random.default_rng(sd)
        for _ in range(9): a, q = r_.uniform(0, TAU), r_.uniform(0, .42); z = r_.uniform(.20, .40); g = np.maximum(g, np.exp(-((x - q * np.cos(a)) ** 2 + (y * 1.25 - q * np.sin(a)) ** 2) / (z * z)))
        w, v = nz(t, x, 7, 3.5, sd, 4), nz(t, x, 20, 10, sd + 1, 3); al = smooth(.22, .95, g + .9 * (w - .5) + .35 * (v - .5)) * smooth(1., .70, np.hypot(x, y)); c = rampt(cs, t + .25 * (w - .5)); return c, np.clip(al * .50, 0, 1), c * .22
    return f
for i, cs in enumerate((['#fff3e4', '#ffdcc4', '#ffb9b8'], ['#ffe2d2', '#ffc6c8', '#f7b0cc'], ['#f8b8d0', '#dba2d8', '#b898dc'], ['#ffffff', '#dffbee', '#b4eeda'])): S.paint[f'f{i}'] = fray_(cs, 50 + i)
# the counted lambs: small round clouds, all of one piece with their arc, which hangs on one bone over the back
Ml = Body(); el = lambda c, r, k=.07: Ml.ell('root', c, r, k)
el((0, 0, 0), (.25, .24, .35)); el((0, .05, -.36), (.09, .09, .09), .05); el((0, .19, .40), (.125, .12, .13), .06); Ml.cap('root', (0, .17, .46), (0, .10, .60), .088, .062, .04); Ml.cap('root', (.09, .23, .40), (.23, .18, .37), .045, .038, .02)
Ml.chain('root', [V(.12, -.14, .20), V(.12, -.25, .36), V(.12, -.22, .52)], [.085, .062, .050], .04); Ml.chain('root', [V(.12, -.12, -.24), V(.12, -.22, -.42), V(.12, -.25, -.60)], [.095, .066, .050], .04)
ltag = lambda v: np.maximum(smooth(.42, .50, v[:, 2] - .25 * (v[:, 1] - .15)) * (v[:, 1] > -.05), np.maximum(smooth(.13, .17, np.abs(v[:, 0])) * (v[:, 1] > .12) * (v[:, 2] > .30), smooth(-.21, -.26, v[:, 1] + .25 * np.abs(v[:, 2]) - .10) * .75))
LV, LF, LX, LN = cloud(Ml, (-.45, -.45, -.85), (.45, .55, .85), None, .0165, 1500, ((.075, .125),), (.130,), pal='lamb', seed=5, sm=.016, blur=2., wob=.0, on=lambda P: (np.abs(P[:, 2]) < .36) & (P[:, 1] > -.12) & (np.abs(P[:, 2] - .55) > .30), tag=ltag)
AP = even(catmull([V(-.20, 2.15, -.95), V(-.16, 2.62, -.72), V(-.08, 2.92, -.28), V(.02, 3.00, .22), V(.12, 2.84, .72), V(.22, 2.48, 1.14), V(.30, 2.02, 1.44)], 300), 90); AT = unit3(np.gradient(AP, axis=0)); B('dream0', 'spine', [0, 1.45, -.10])
for i, (u, L_) in enumerate(((.10, .30), (.30, .40), (.52, .47), (.74, .40), (.93, .28))):
    c = AP[int(u * 89)]; fw = unit(AT[int(u * 89)] * V(1, .62, 1)); sd = unit(np.cross(V(0, 1, 0), fw)); R_ = np.stack([sd, np.cross(fw, sd), fw], 1); v = c + (LV @ R_.T) * L_; K.parts.append(((v, LF, np.c_[np.full(len(v), .5) + 2 * K.T('lamb'), LX]), 8, 'dream0', False)); SMOOTH.append((v, LN @ R_.T))
    S.card('glow', c - unit(V(.6, .1, .8)) * .05, L_ * 1.05, 'dream0', dirs=((.7, .1, .7),)); [S.card('f3', c + V(0, z_, 0) * L_ - fw * L_ * q_, L_ * r_, 'dream0', dirs=((.7, .1, .7),)) for q_, z_, r_ in ((.62, -.06, .46), (.98, -.10, .38))]
S.ribbon('trail', AP - V(0, .10, .02), unit3(np.tile(V(.85, .30, .4), (90, 1))), pch([0, .2, .5, .8, 1], [.05, .10, .12, .10, .05])(np.linspace(0, 1, 90)), 'dream0', cup=.2, wave=.5, freq=22, k=5)
# wind in the wool: long soft strands leave the crests on the lee side and the flat base
ctr = V(0, 1.25, -.45); tree = cKDTree(CV); rg = np.random.default_rng(6)
def off_cloud(d, start=ctr): d = unit(V(*d)); q = CV - start; z = q @ d; far = z - 3.5 * np.linalg.norm(q - z[:, None] * d, axis=1); return CV[far.argmax()]
for i, (d, L, w, f, vb) in enumerate((((.55, .55, -1.), .85, .17, (.15, .28, -1), 1), ((-.45, .75, -.9), .80, .16, (-.1, .30, -1), 1), ((.1, 1., -.55), .75, .17, (0, .35, -1), 1), ((.9, .05, -.8), .80, .16, (.35, .02, -1), 2), ((-.9, .10, -.7), .75, .15, (-.35, .05, -1), 2), ((.25, .05, -1.), .95, .20, (.1, .15, -1), 2), ((1., -.42, .1), .75, .13, (.25, -.10, -1), 3), ((1., -.40, -.6), .75, .14, (.2, -.06, -1), 3), ((-1., -.42, .0), .75, .13, (-.25, -.10, -1), 3), ((.95, .45, .1), .70, .13, (.25, .12, -1), 3), ((.55, .95, -.1), .65, .13, (.1, .22, -1), 1))):
    p = off_cloud(d); f = unit(V(*f)); n_ = unit(p - ctr); C = catmull([p - f * .16 - n_ * .07, p + f * .06 * L + n_ * .02, p + f * .40 * L + n_ * .06 + V(0, .03, 0), p + f * .72 * L + n_ * .04 - V(0, .02, 0), p + f * L + n_ * .09 + V(0, .07, 0)], 26); w = w * 1.5
    if f'mist{vb}' not in b.names: B(f'mist{vb}', 'spine' if vb == 3 else 'hips', p)
    for q in range(2): S.ribbon('wisp', C + V(0, .05 * q, 0) + n_ * .03 * q, n_ if q == 0 else unit(np.cross(f, n_) + n_ * .4), pch([0, .2, .55, .85, 1], [.55, 1., 1.1, 1.05, .9])(np.linspace(0, 1, 26)) * w, f'mist{vb}', cup=.35, wave=.4, freq=8, ph=i + q * 2, k=7)
# the skin of the cloud frays: small torn clouds stand on the billows, so that no edge is hard
FN = CN; dead = np.zeros(len(CV), bool); kp = []
for i in rg.permutation(len(CV)):
    if dead[i] or not (CV[i][2] < -.75 + .25 * rg.random() or CV[i][1] < .84 or (CV[i][1] > 2.0 and rg.random() < .5)) or CV[i][2] > .45: continue
    kp.append(i); dead[tree.query_ball_point(CV[i], .15 * rg.uniform(.8, 1.5))] = True
print('fray', len(kp))
for i in kp:
    p, n_ = CV[i], FN[i]; lit = .5 + .4 * n_[1] + .3 * (p[1] - 1.4) + rg.normal(0, .10); pic = 'f0' if lit > .72 else 'f1' if lit > .42 else 'f2'; r = rg.uniform(.10, .20); a = unit(np.cross(n_, V(*rg.normal(size=3)))); o = p + n_ * r * .12; y, x = np.mgrid[0:2, 0:2] / 1.
    b_ = np.cross(n_, a); S.sheet(pic, p + n_ * .035 + (a * (x[..., None] * 2 - 1) * 1.3 + b_ * (1 - 2 * y[..., None])) * r, np.tile(n_, (2, 2, 1)), y, x * 2 - 1, 'spine'); S.sheet(pic, p + n_ * r * .10 + (a * (x[..., None] * 2 - 1) * 1.2 + unit(n_ + b_ * .5) * (1 - 2 * y[..., None])) * r * .62, np.tile(n_, (2, 2, 1)), y, x * 2 - 1, 'spine')
# ================================================================ coat of the solid parts
def m_leg(A, N, q, P): return smooth(.88, .80, A[:, 1]) * (np.abs(A[:, 2]) < .9), ramp(['#2c1a46', '#46296a', '#6d4a94', '#a878c0', '#e6a4cc'], (A[:, 1] - .05) / .62), .02
def m_hoof(A, N, q, P): return smooth(.098, .086, A[:, 1] - .12 * np.clip(-(A[:, 2] - np.where(A[:, 2] > 0, .51, -.59)), -.1, .1)) * (A[:, 1] < .2), '#22143a', 0.
def m_warm(A, N, q, P): return np.clip(N[:, 1], 0, 1) * .45 * (A[:, 1] > 1.), '#b795d8', .02
K.coat('#8d6cbb', '#9a78c6', '#7c5caa', 'fur', .020, .30, tone=.05, gap=.12, nose='#6a4480', mouthc='#5a3560', marks=[m_warm, m_leg, m_hoof, K.m_head('#b190d2', (0, .02, .22), (.060, .12, .24), .8), K.m_head('#e2c6e2', (0, -.095, .44), (.105, .085, .15), .75), K.m_head('#e8b0cc', (.30, .0, .03), (.14, .06, .06), .4, .02), lid_line(K, '#3a2158', .0026, .0060)])
K.pose = dict(neck=[0, .14, 0], head=[.16, .18, .06], faR=[-.10, 0, 0], fbR=[.12, 0, 0], faL=[.08, 0, 0], baL=[-.10, 0, 0], bbL=[.08, 0, 0])
from wonder import wonder, load, store, arr
S.install(); wonder(K, power=tuple(HC + V(0, .30, -.10)), reach=.40)
def soft(path):
    """The cloud bends with the animal (hips, spine, chest, neck) and takes its light from the round shape below the facets."""
    g, V_ = load(path); names = [g['nodes'][j]['name'] for j in g['skins'][0]['joints']]; bi = names.index; T = cKDTree(np.vstack([q[0] for q in SMOOTH])); NN = np.vstack([q[1] for q in SMOOTH]); C = cKDTree(CV)
    for p in g['meshes'][0]['primitives']:
        if g['materials'][p['material']]['name'] != 'skin': continue
        a = p['attributes']; acc = lambda k: g['accessors'][a[k]]; P = arr(g, V_, a['POSITION']).astype(float); d, i = T.query(P); on = d < 2e-4; N = arr(g, V_, a['NORMAL']).astype(np.float32).copy(); N[on] = unit3(N[on] * .30 + NN[i[on]] * .70); V_[acc('NORMAL')['bufferView']] = N.tobytes()
        J, W = arr(g, V_, a['JOINTS_0']).copy(), arr(g, V_, a['WEIGHTS_0']).copy(); c = C.query(P)[0] < 2e-4; q = P[c]; ax = V(0, .33, .32); t = (q - V(0, 1.14, .56)) @ ax / (ax @ ax); wn = smooth(.10, .85, t) * smooth(.45, .62, q[:, 2]); wc = smooth(.0, .45, q[:, 2]) * (1 - wn); wh = smooth(-.10, -.55, q[:, 2]); w = np.stack([wh, 1 - wn - wc - wh, wc, wn], 1).clip(0, 1); w /= w.sum(1, keepdims=True)
        J[c] = [bi('hips'), bi('spine'), bi('chest'), bi('neck')]; W[c] = w if W.dtype == np.float32 else np.round(w * np.iinfo(W.dtype).max); V_[acc('JOINTS_0')['bufferView']] = J.tobytes(); V_[acc('WEIGHTS_0')['bufferView']] = W.tobytes(); print('soft', int(on.sum()), int(c.sum()), 'corners', W.dtype)
    store(path, g, V_)
done_ = K.done
def finished(out, *a, **k): r = done_(out, *a, **k); soft(out); return r
K.done = finished
K.save(tris=13000)
