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
    def _skin(s, P, N): return Beast._skin(s, P, N)
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('cloud'):   # x: how deep in a fold, 0 crest .. 1 crease. The sun stands low in front of it, the colours change along the whole cloud
            w = noise3(P, 1.3, 3) - .5; f = noise3(P, 6., 3) - .5; hgt = np.clip((P[:, 1] - .50) / 1.95, 0, 1); lit = .46 + .36 * N[:, 1] + .22 * N[:, 2] + .12 * N[:, 0] + .26 * (hgt - .5) + .30 * w + .06 * f; lit = np.clip(lit - .46 * smooth(.45, 1., x) + .16 * smooth(.45, .05, x), 0, 1)
            c = ramp(['#6f56b4', '#9a6cc8', '#cb80c8', '#f18fbb', '#ffa9b9', '#ffc4b6', '#ffdcc4', '#fff3e4'], lit); back = smooth(-.3, -1.3, P[:, 2]); c = mix(c, c * V(.88, .86, 1.10), back * .6); e = c * (.03 + .05 * lit)[:, None]
            warm = np.exp(-(np.linalg.norm((P - V(.1, 1.15, -.1)) / V(1.1, .62, .95), axis=1)) ** 2) * smooth(.42, .85, x) * smooth(-.75, .1, N[:, 1]); return c, .004 * f, np.full(len(t), .96), e + hexc('#ff9c6c') * (.34 * warm)[:, None]
        if p.get('horn'):    # mother of pearl: cream, and a soft rainbow that turns with the surface; fine rings of growth
            A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; j = s.hT.query(A)[1]; u = j / 1999.; w = noise3(P, 3.2, 3) - .5; q = u * 34 + .9 * w + 3. * np.sin(u * 9) * .2; r = np.abs((q % 1) - .5) * 2; fine = .5 + .5 * np.sin(q * TAU * 4.); ir = (.55 * N[:, 1] + .35 * N[:, 0] + 1.7 * u + .55 * w) % 1; rb = ramp(['#ffd0dc', '#f3c8f0', '#cfcdfb', '#bfe6f6', '#c9f3df', '#fff2cf', '#ffd0dc'], ir); c = mix(np.tile(hexc('#f8ebe6'), (len(P), 1)), rb, np.clip(.62 + .3 * w, 0, 1)); c = c * (1 - .11 * smooth(.62, 1., r) - .04 * fine)[:, None]; c = mix(c, hexc('#b08ac0'), smooth(.93, 1., u) * .45 + smooth(.06, .0, u) * .5); c = c * lerp(V(.80, .70, .90), V(1, 1, 1), smooth(-.8, .4, N[:, 1])[:, None]); return c, .006 * (1 - r ** 4) + .0012 * fine, np.full(len(t), .72), c * .07
        return Beast._pal(s, p, t, x, P, N, wob)
K = Cloud('fairy_06'); b = K.b; B = b.bone; H = .67; K.alive = .05; K.shade = (.78, .58, .86)
K.pal('cloud', ['#ffd0c0']); K.pals['cloud']['cloud'] = 1; K.pal('horn', ['#f8ebe6']); K.pals['horn']['horn'] = 1; K.pal('wool', ['#3a2256', '#64428a', '#9a78b8'], rough=.95); K.pal('woolp', ['#6a4290', '#b07ac0', '#f0b0cc'], rough=.95); K.pal('hoof', ['#3a2352', '#241536'], rough=.6)
HC = V(0, 1.10, 1.27); K.H, K.hc, K.S, K.L = H, HC, 1., .6; K.nk = [V(0, 1.10, .95)]; K.nb = K.nk[0]; K.tail = [V(0, 1.2, -1.), V(0, 1.3, -1.4)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .90, -.50]); B('spine', 'hips', [0, .98, -.05]); B('chest', 'spine', [0, 1.0, .40]); B('neck', 'chest', [0, 1.06, .75]); B('head', 'neck', HC + V(0, -.02, -.12)); B('jaw', 'head', HC + V(0, -.06, .02)); B('tail0', 'hips', [0, 1.35, -1.1])
b.cap('neck', [0, 1.05, .60], [0, 1.09, 1.18], .12, .085, .05)
# feet: short, with weight in them
FR = [V(.30, .78, .46), V(.31, .44, .42), V(.305, .20, .46), V(.31, .10, .47)]; BK = [V(.31, .78, -.74), V(.34, .48, -.68), V(.33, .23, -.82), V(.33, .10, -.79)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
    fr = n == 'f'; kn = J[1] + V(0, 0, .018 if fr else -.022); b.cap(n + 'aR', J[0], J[1], .135, .072, .05); b.ell(n + 'bR', kn, [.066, .074, .068], .025); b.cap(n + 'bR', J[1], J[2], .058, .046, .03); b.ell(n + 'cR', J[2] + V(0, -.005, -.004), [.056, .056, .060], .022); b.cap(n + 'cR', J[2], J[3], .046, .054, .02); b.ell(n + 'cR', J[2] + V(0, -.050, -.055), [.018, .024, .016], .012)
    for sx in (-1, 1): c = J[3] * V(1, 0, 1) + V(sx * .043, 0, .035); b.ell(n + 'cR', c + V(0, .062, -.012), [.040, .064, .072], .006, rot(-16, sx * 7)); b.ell(n + 'cR', c + V(sx * .003, .026, .018), [.041, .032, .086], .005, rot(0, sx * 7))
b.cut('root', [0, -.10, 0], [3., .10, 3.], .004)
# the face: small and wide awake only on the inside
K.mouth = lambda y, z0, z1, *a, **k: Beast.mouth(K, y, z0 + .17, z1, .0034, .2, -15.); K.long(ml=.52, mw=1.02, deep=.72, brow=.35, nose=.50, cheek=1.05); h = K.h; e_ = K._e; e_('head', (0, .052, .12), (.082, .078, .14), .06)
def eyepaint(x, y):
    """The evening star behind half-closed lids."""
    S_ = x.shape; dx, dy = x - .02, y + .27; r = np.hypot(dx, dy) / .78; C = ramp(['#ffc9b4', '#d88fc4', '#7e5cb4', '#3d2c74', '#1f1748'], np.clip((dy.ravel() + .62) / .95, 0, 1)).reshape(*S_, 3); C = mix(C, hexc('#130b2a'), smooth(.56, .44, r)); C = mix(C, hexc('#1a1034'), smooth(.88, 1.0, r)); E = C * (.22 * smooth(-.1, -.55, dy) * smooth(.54, .66, r) * smooth(1., .86, r))[..., None]; g_ = np.zeros(S_)
    for a, b_, z in ((-.20, -.52, .15), (.30, -.36, .11), (.10, -.70, .10), (-.42, -.30, .09), (.44, -.58, .08), (.02, -.24, .07)): g_ = np.maximum(g_, np.exp(-(np.hypot(x - a, y - b_) / (z * .42)) ** 2) + .8 * 0.)
    g_ = np.clip(g_, 0, 1)[..., None]; C = mix(C, hexc('#fff4d8'), g_[..., 0]); return alive(C, C * .05 + E + g_ * hexc('#fff0cc') * .7, x, y, iris=(.02, -.27, .78), pupil=(.50, .50), calm=.9, glow=.5, glint=.35, top=-.10, light=(-.26, -.18))
K.eyeball((.112, .036, .130), (.84, .0, .54), -14, .102, 1.36, [(-1.02, -.26), (-.62, -.10), (.0, -.06), (.60, -.14), (1.12, -.28), (.76, -.56), (.10, -.72), (-.50, -.64), (-.86, -.46)], sink=-.004, hollow=(1.28, .95, .60), lift=.42, rim=(.0018, .0085), paint=eyepaint)
K.ear((.130, .060, -.045), (.390, -.060, .035), .098, flat=.34, face=(.10, -.35, 1), k=.04, mid=.10, inner=.66)
K.freeze(); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ================================================================ the cloud
def cloud(balls, bone, res, tris, sizes=((.175, .290), (.075, .140)), gaps=(.250, .125), k=.10, seed=3, floor=None, blur=2.6, sm=.018):
    """A real cumulus: round masses, round billows on them, small round billows on those. Every billow stands on the skin of the size before it."""
    from skimage.measure import marching_cubes; from scipy.ndimage import map_coordinates, gaussian_filter; import fast_simplification as fs
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    g = np.random.default_rng(seed); c = np.array([q[0] for q in balls], float); r = np.array([q[1] for q in balls], float); C_, R_ = [], []
    def mass(P):
        d = np.full(len(P), 9.)
        for a, q in zip(c, r): e = (np.linalg.norm((P - a) / q, axis=1) - 1) * q.min() * 1.07; hh = np.maximum(k - np.abs(d - e), 0) / k; d = np.minimum(d, e) - hh * hh * k * .25
        return d
    def full(P, sm=sm):
        d = mass(P)
        for C, Q in zip(C_, R_):
            z, i = cKDTree(C).query(P, k=6, workers=-1); e = z - Q[i]; m = e.min(1); e = m - sm * np.log(np.exp(-(e - m[:, None]) / sm).sum(1)); m = np.minimum(d, e); d = m - sm * np.log(np.exp(-(d - m) / sm) + np.exp(-(e - m) / sm))
        return d
    for (r0, r1), gap in zip(sizes, gaps):
        a = g.integers(len(c), size=26000); u = unit3(g.normal(size=(26000, 3))); P = c[a] + u * r[a] * 1.06
        for _ in range(6): G = np.stack([full(P + o) - full(P - o) for o in np.eye(3) * .004], 1) / .008; P = P - G * np.clip(full(P), -.2, .2)[:, None] * .8
        P = P[np.abs(full(P)) < .01]; kp, T, dead = [], cKDTree(P), np.zeros(len(P), bool); sz = lambda q: noise3(q[None] + 7.7, 1.9, 2)[0]
        for i in range(len(P)):
            if dead[i]: continue
            f = lerp(.72, 1.35, np.clip((sz(P[i]) - .3) / .4, 0, 1)) * g.uniform(.85, 1.2); kp.append((P[i], f)); dead[T.query_ball_point(P[i], gap * f)] = True
        q = np.array([z[0] for z in kp]); f = np.array([z[1] for z in kp]); rr_ = np.clip(lerp(r0, r1, .5) * f, r0, r1 * 1.15); G = unit3(np.stack([full(q + o) - full(q - o) for o in np.eye(3) * .004], 1)); C_.append(q - G * (rr_ * .42)[:, None]); R_.append(rr_)
    lo, hi = (c - r).min(0) - .42, (c + r).max(0) + .42; n = np.ceil((hi - lo) / res).astype(int) + 1; P = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = mass(P); near = np.abs(d) < .40; F = d.copy(); w = np.stack([noise3(P[near] + o, 5., 2) for o in (0, 5.3, 9.1)], 1) - .5; F[near] = full(P[near] + w * .035)
    if floor is not None: q = floor - P[:, 1] + .06 * (noise3(P * V(1, .2, 1), 3., 3) - .5) * 2; hh = np.maximum(.10 - np.abs(F - q), 0) / .10; F = np.maximum(F, q) + hh * hh * .10 * .25
    G = np.clip(F, -.2, .2).reshape(n); v, f, _, _ = marching_cubes(G.astype(np.float32), 0.); B_ = gaussian_filter(G, blur); tris = tris if not os.environ.get('DRAFT') else int(tris * .8); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=5); v = v.astype(float); x = np.clip(.5 - map_coordinates(B_, v.T, order=1) / res * .75 + .12, 0, 1); v = v * res + lo
    if np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum() < 0: f = f[:, ::-1]
    m = coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v), len(v))); _, lb = connected_components(m, False); big = np.bincount(lb).argmax(); f = f[lb[f[:, 0]] == big]; print('cloud', bone, len(f), 'billows', [len(q) for q in R_], 'fold', np.percentile(x, [5, 50, 95]).round(2)); K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T('cloud'), x]), 8, bone, False)); return v, f
CV, CF = cloud([((0, 1.02, .10), (.66, .46, .74)), ((.06, 1.12, .58), (.50, .42, .36)), ((0, 1.18, -.52), (.72, .58, .62)), ((-.06, 1.72, -.58), (.50, .46, .46)), ((.18, 1.60, -.88), (.46, .42, .42)), ((.0, 2.14, -.80), (.40, .36, .38)), ((.12, 2.38, -1.14), (.27, .20, .30)), ((.06, 1.34, -1.16), (.36, .30, .36)), ((.0, 1.76, -1.26), (.26, .20, .30)), ((.28, 1.46, .16), (.40, .32, .38)), ((-.32, 1.46, .10), (.38, .34, .36))], 'spine', .0215, 44000, floor=.56)
cloud([((0, HC[1] + .140, HC[2] - .07), (.105, .060, .105)), ((.02, HC[1] + .185, HC[2] - .12), (.075, .055, .075))], 'head', .0062, 5000, sizes=((.030, .046), (.014, .021)), gaps=(.050, .024), k=.03, seed=11, blur=1.2, sm=.003)
# ================================================================ the horns: two whole circles of pearl
RH, HN = .405, unit(V(.30, .06, .95)); HE = unit(np.cross(V(0, 1, 0), HN)); HU = np.cross(HN, HE); CC = V(.600, 1.43, 1.12)
ht = np.linspace(0, 1, 110); ang = np.radians(np.interp(ht, [0, 1], [196, -186])); rr = RH * np.interp(ht, [0, .35, 1], [1.0, 1.0, .82]); HP = CC + HE * (np.cos(ang) * rr)[:, None] + HU * (np.sin(ang) * rr)[:, None] + HN * (lerp(-.10, .17, ht))[:, None]
root = catmull([h(.050, .105, -.03), h(.110, .190, -.05), HP[2], HP[8], HP[14]], 24)[:14]; HP = np.vstack([root, HP[4:]]); HP = even(HP, 120); HR = pch([0, .06, .25, .60, .88, .97, 1.], [.066, .100, .112, .092, .054, .030, .004])(np.linspace(0, 1, 120))
K.hT = cKDTree(even(HP, 2000)); HR = HR * (1 + .028 * np.cos(np.linspace(0, 1, 120) * 34 * TAU * .5) ** 2)
def horn_(C, R, pal, bone, seg=20):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(HN, (n, 1)))); X = np.cross(T, O); a = np.linspace(0, TAU, seg + 1); v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * R[:, None, None]).reshape(-1, 3); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p = i * (seg + 1) + j; f = np.concatenate([np.c_[p, p + 1, p + seg + 1], np.c_[p + 1, p + seg + 2, p + seg + 1]]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), seg + 1) * .999 + 2 * K.T(pal), np.tile(a / TAU, n)]), 8, bone, True))
horn_(HP, HR, 'horn', 'head')
# ================================================================ wool where the cloud ends: short on the upper legs and on the cheeks
from fairykit import pelt
eO = K.ball['c'] + K.ball['d'] * K.ball['R']; _hd = lambda P: P[:, 2] > .90
def _keep(P, N): q = (P - HC) / H; return np.where(_hd(P), (q[:, 2] < .10) & (q[:, 2] > -.20) & (np.abs(q[:, 0]) > .05) & (np.abs(q[:, 0]) < .185) & (q[:, 1] < .06) & (np.linalg.norm(P - eO, axis=1) > .070), (P[:, 1] > .30 + .10 * noise3(P, 9., 2)) & (P[:, 1] < .74))
def _bone(P, N): return [('head' if z > .90 else ('f' if z > 0 else 'b') + ('aR' if y > .47 else 'bR')) for y, z in P[:, 1:]]
pelt(K, (0, .28, -1.05), (.60, 1.28, 1.45), _keep, lambda P, N: np.where(_hd(P)[:, None], V(.2, -.45, -1.), V(0, -1., -.15)), lambda P, N: np.where(_hd(P), .028, lerp(.050, .095, smooth(.36, .70, P[:, 1]))), lambda P, N: np.where(_hd(P), .0105, lerp(.0200, .0330, smooth(.36, .70, P[:, 1]))), _bone, lambda P, N: np.where(~_hd(P) & (P[:, 1] + .10 * noise3(P, 12., 2) > .62), 'woolp', 'wool'), lift=.13, width=.24, sag=.04, m=3, sway=.35, n0=90000)
# ================================================================ thin things: lambs of mist, the breath they leave, the evening wind in the fleece, tiny blossoms
S = Paper(K, {**{f'l{i}': ('mist', i / 4, 0, (i + 1) / 4, .4) for i in range(4)}, 'trail': ('mist', 0, .4, .4, 1), 'wisp': ('mist', .4, .4, .8, 1), 'glow': ('mist', .8, .4, 1, .6), 'mote': ('mist', .8, .6, .9, .7), **{f'f{i}': ('fray', i / 4, 0, (i + 1) / 4, 1) for i in range(4)}}, dict(mist=1536, fray=1024), blend=('mist', 'fray'))
def lamb_(al):
    def f(t, x): s_ = nz(t, x, 7, 4, 5); c = rampt(['#fffaf0', '#fffaf0', '#e4fbee', '#bdf0dd'], t + .16 * (s_ - .5)); c = c if al != .34 else np.ones((*t.shape, 3)) * hexc('#5fb39e'); return c, np.clip((al * lerp(1., .72, t) if al != .34 else .98 * smooth(1.08, .80, t)) * (.86 + .4 * (s_ - .4)), 0, 1), c * (.30 + .12 * (1 - t))[..., None]
    return f
for i, al in enumerate((.97, .93, .74, .34)): S.paint[f'l{i}'] = lamb_(al)
def trail_(t, x): ax = np.abs(x); s_ = nz(t, x, 9, 5, 15, 4); c = rampt(['#ffe9dc', '#fff6ee', '#e4ffef', '#c4f7e2', '#ffe4ee'], t); al = smooth(1., .15, ax) * smooth(.34, .66, s_ + .10) * smooth(0, .12, t) * smooth(1., .80, t) * .72; return c, np.clip(al, 0, 1), c * .55
def wisp_(t, x): ax = np.abs(x); s_, w = nz(t, x, 3.2, 6, 25, 4), nz(t, x, 14, 9, 26, 3); c = rampt(['#ffc3b4', '#ffb0c0', '#f7a6cc', '#dba4e0', '#c7b0f0'], t + .12 * (w - .5)); al = smooth(1., .20, ax) * smooth(.30, .62, s_ + .12) * smooth(1., .45, ax + .5 * t) * (.7 + .5 * (w - .3)) * smooth(0, .10, t) * smooth(1., .30, t); return c, np.clip(al * .34, 0, 1), c * .24
S.paint['trail'], S.paint['wisp'] = trail_, wisp_
S.paint['glow'] = lambda t, x: (lambda r: (rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r), .45 * np.exp(-(r / .38) ** 2) * smooth(1., .8, r), rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r) * .9))(np.hypot(x, 2 * t - 1))
S.paint['mote'] = lambda t, x: (lambda g: (np.ones((*t.shape, 3)) * hexc('#fffbe2'), g * smooth(1., .8, np.hypot(x, 2 * t - 1)), np.ones((*t.shape, 3)) * hexc('#fff2cc')))(star(x, 2 * t - 1, .8))
def fray_(cs, sd):
    def f(t, x):   # a torn little cloud: soft lumps, lost edges
        y = 1 - 2 * t; g = np.zeros(t.shape); r_ = np.random.default_rng(sd)
        for _ in range(9): a, q = r_.uniform(0, TAU), r_.uniform(0, .42); z = r_.uniform(.20, .40); g = np.maximum(g, np.exp(-((x - q * np.cos(a)) ** 2 + (y * 1.25 - q * np.sin(a)) ** 2) / (z * z)))
        w, v = nz(t, x, 7, 3.5, sd, 4), nz(t, x, 20, 10, sd + 1, 3); al = smooth(.22, .95, g + .9 * (w - .5) + .35 * (v - .5)) * smooth(1., .70, np.hypot(x, y)); c = rampt(cs, t + .25 * (w - .5)); return c, np.clip(al * .50, 0, 1), c * .22
    return f
for i, cs in enumerate((['#fff3e4', '#ffdcc4', '#ffb9b8'], ['#ffe2d2', '#ffc6c8', '#f7b0cc'], ['#f8b8d0', '#dba2d8', '#b898dc'], ['#ffffff', '#dffbee', '#b4eeda'])): S.paint[f'f{i}'] = fray_(cs, 50 + i)
def puff(name, c, r, R, bone, seed, bumps=.17, seg=18):
    a, q = np.meshgrid(np.linspace(0, PI, 13), np.linspace(-PI, PI, seg + 1), indexing='ij'); d = np.stack([np.sin(a) * np.sin(q), np.cos(a), np.sin(a) * np.cos(q)], -1); v = domes(d.reshape(-1, 3) * 1., .62, seed).reshape(a.shape); v[:, -1] = v[:, 0]; v[0], v[-1] = v[0].mean(), v[-1].mean(); P = V(*c) + (d * V(*r) * (1 - bumps * .5 + bumps * 1.5 * v)[..., None]) @ np.asarray(R).T; N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N[0], N[-1] = V(0, 1, 0) @ np.asarray(R).T, V(0, -1, 0) @ np.asarray(R).T; dd = d @ np.asarray(R).T; N = N * np.where((N * dd).sum(-1, keepdims=True) < 0, -1, 1); S.sheet(name, P, N, a / PI, q / PI, bone)
def lamb(c, fw, up, L, name, bone, stretch, seed):
    """A sheep of mist in the middle of its jump: front legs folded, hind legs trailing."""
    fw = unit(fw); sd = unit(np.cross(V(*up), fw)); up = np.cross(fw, sd); R = np.stack([sd, up, fw], 1); at = lambda x, y, z: c + R @ V(x, y, z) * L; puff(name, at(0, 0, 0), V(.27, .27, .37) * L, R, bone, seed); puff(name, at(0, .27, .42), V(.15, .12, .13) * L, R, bone, seed + 5, .16, 12); puff(name, at(0, .02, -.40), V(.10, .10, .11) * L, R, bone, seed + 6, .14, 10); S.tube('l3', [at(0, .18, .40), at(0, .15, .54), at(0, .06, .69), at(0, .03, .755)], np.array([.158, .152, .108, .030]) * L, bone, up=up, seg=9)
    for q in (-1, 1):
        S.ribbon('l3', [at(q * .09, .22, .46), at(q * .20, .21, .43), at(q * .36, .12, .41)], fw, np.array([.06, .098, .014]) * L, bone, k=3)
        S.tube('l3', [at(q * .13, -.14, .22), at(q * .13, -.26, .36 + .06 * stretch), at(q * .13, -.38 + .10 * stretch, .33 + .16 * stretch), at(q * .13, -.42 + .12 * stretch, .35 + .20 * stretch)], np.array([.075, .060, .050, .044]) * L, bone, up=fw, seg=7); S.tube('l3', [at(q * .13, -.12, -.24), at(q * .13, -.26, -.34 - .05 * stretch), at(q * .13, -.34, -.46 - .10 * stretch), at(q * .13, -.42, -.56 - .14 * stretch)], np.array([.090, .064, .050, .044]) * L, bone, up=fw, seg=7)
AP = even(catmull([V(1.34, 1.66, .86), V(1.20, 2.10, 1.06), V(.86, 2.44, 1.20), V(.42, 2.62, 1.28), V(-.06, 2.64, 1.30), V(-.54, 2.50, 1.28), V(-.98, 2.20, 1.20), V(-1.30, 1.80, 1.10), V(-1.44, 1.40, 1.0)], 300), 90); AT = unit3(np.gradient(AP, axis=0))
for i, (u, name, L) in enumerate(((.08, 'l2', .27), (.27, 'l1', .37), (.49, 'l0', .45), (.72, 'l1', .37), (.91, 'l2', .27))):
    c = AP[int(u * 89)]; fw = unit(AT[int(u * 89)] * V(1, .75, 1)); B(f'orb{i}', 'chest', c); lamb(c, fw, (0, 1, 0), L, name, f'orb{i}', .3 + .7 * np.sin(PI * u), 30 + i * 3); S.card('glow', c - unit(V(.6, .1, .8)) * .05, L * 1.15, f'orb{i}', dirs=((.6, .1, .8),)); [S.card('f3', c + V(0, -.16, 0) * L - fw * L * q_ + V(0, z_, 0) * L, L * r_, f'orb{i}', dirs=((.6, .1, .8),)) for q_, z_, r_ in ((.60, .0, .46), (.10, -.14, .36), (.95, -.06, .40))]
B('veil0', 'chest', AP[45]); S.ribbon('trail', AP - V(0, .12, .02), unit3(np.tile(V(.5, .35, .8), (90, 1))), pch([0, .2, .5, .8, 1], [.05, .11, .13, .11, .05])(np.linspace(0, 1, 90)), 'veil0', cup=.2, wave=.5, freq=22, k=7)
# wind in the wool: long soft strands leave the crests on the lee side and the flat base
ctr = V(0, 1.2, -.25); tree = cKDTree(CV); rg = np.random.default_rng(6)
def off_cloud(d, start=ctr): d = unit(V(*d)); q = CV - start; z = q @ d; far = z - 3.5 * np.linalg.norm(q - z[:, None] * d, axis=1); return CV[far.argmax()]
for i, (d, L, w, f, vb) in enumerate((((.55, .55, -1.), .85, .17, (.15, .28, -1), 1), ((-.45, .75, -.9), .80, .16, (-.1, .30, -1), 1), ((.1, 1., -.55), .75, .17, (0, .35, -1), 1), ((.9, .05, -.8), .80, .16, (.35, .02, -1), 2), ((-.9, .10, -.7), .75, .15, (-.35, .05, -1), 2), ((.25, .05, -1.), .95, .20, (.1, .15, -1), 2), ((1., -.42, .1), .75, .13, (.25, -.10, -1), 3), ((1., -.40, -.6), .75, .14, (.2, -.06, -1), 3), ((-1., -.42, .0), .75, .13, (-.25, -.10, -1), 3), ((.95, .45, .1), .70, .13, (.25, .12, -1), 3), ((.55, .95, -.1), .65, .13, (.1, .22, -1), 1))):
    p = off_cloud(d); f = unit(V(*f)); n_ = unit(p - ctr); C = catmull([p - f * .16 - n_ * .07, p + f * .06 * L + n_ * .02, p + f * .40 * L + n_ * .06 + V(0, .03, 0), p + f * .72 * L + n_ * .04 - V(0, .02, 0), p + f * L + n_ * .09 + V(0, .07, 0)], 26); w = w * 1.5
    if f'veil{vb}' not in b.names: B(f'veil{vb}', 'spine', p)
    for q in range(2): S.ribbon('wisp', C + V(0, .05 * q, 0) + n_ * .03 * q, n_ if q == 0 else unit(np.cross(f, n_) + n_ * .4), pch([0, .2, .55, .85, 1], [.55, 1., 1.1, 1.05, .9])(np.linspace(0, 1, 26)) * w, f'veil{vb}', cup=.35, wave=.4, freq=8, ph=i + q * 2, k=7)
# the skin of the cloud frays: small torn clouds stand on the billows, so that no edge is hard
FN = normals(CV, CF); dead = np.zeros(len(CV), bool); kp = []
for i in rg.permutation(len(CV)):
    if dead[i] or CV[i][2] > .95 or FN[i][1] < -.75: continue
    kp.append(i); dead[tree.query_ball_point(CV[i], .165 * rg.uniform(.8, 1.5))] = True
print('fray', len(kp))
for i in kp:
    p, n_ = CV[i], FN[i]; lit = .5 + .4 * n_[1] + .3 * (p[1] - 1.4) + rg.normal(0, .10); pic = 'f0' if lit > .72 else 'f1' if lit > .42 else 'f2'; r = rg.uniform(.10, .20); a = unit(np.cross(n_, V(*rg.normal(size=3)))); o = p + n_ * r * .12; y, x = np.mgrid[0:2, 0:2] / 1.
    b_ = np.cross(n_, a); S.sheet(pic, p + n_ * .035 + (a * (x[..., None] * 2 - 1) * 1.3 + b_ * (1 - 2 * y[..., None])) * r, np.tile(n_, (2, 2, 1)), y, x * 2 - 1, 'spine'); S.sheet(pic, p + n_ * r * .10 + (a * (x[..., None] * 2 - 1) * 1.2 + unit(n_ + b_ * .5) * (1 - 2 * y[..., None])) * r * .62, np.tile(n_, (2, 2, 1)), y, x * 2 - 1, 'spine')
# ================================================================ coat of the solid parts
def m_leg(A, N, q, P): return smooth(.82, .75, A[:, 1]) * (np.abs(A[:, 2]) < .9), ramp(['#24143a', '#3a2156', '#5d3a80', '#9a62b4', '#e08fc0'], (A[:, 1] - .05) / .62), .02
def m_hoof(A, N, q, P): return smooth(.098, .086, A[:, 1] - .12 * np.clip(-(A[:, 2] - np.where(A[:, 2] > 0, .50, -.76)), -.1, .1)) * (A[:, 1] < .2), '#1b1030', 0.
def m_warm(A, N, q, P): return np.clip(N[:, 1], 0, 1) * .45, '#a86aa8', .02
K.coat('#583470', '#4a2a64', '#3f2459', 'fur', .020, .30, tone=.05, gap=.14, nose='#2c1840', mouthc='#2c1840', marks=[m_warm, m_leg, m_hoof, K.m_head('#6c4a8c', (0, -.085, .42), (.080, .070, .11), .6), K.m_head('#b07aa8', (.30, .0, .03), (.14, .06, .06), .4, .02), lid_line(K, '#1a0d2c', .0030, .0060)])
K.pose = dict(neck=[0, .16, 0], head=[.10, .20, .07], faR=[-.10, 0, 0], fbR=[.12, 0, 0], faL=[.08, 0, 0], baL=[-.10, 0, 0], bbL=[.08, 0, 0])
from wonder import wonder
S.install(); wonder(K, power=tuple(HC + V(0, .42, .10)), reach=.40)
K.save(tris=15000)
