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
LEYE = []; BOX = (V(-1.7, .2, -2.4), V(1.7, 3., 1.9))
class Cloud(Plume):
    def _skin(s, P, N):   # the mouth is closed: one soft line, no lips. Hooves are smooth and shine a little
        c, h, r, e = Beast._skin(s, P, N); dy = np.abs(P[:, 1] - s.my(P)) / s.H; z = s.hp(P)[:, 2]; lip = smooth(.012, .004, dy) * (z > s.mz[0]) * (z < s.mz[1]); ins = smooth(.018, .011, dy) * smooth(.40, .72, np.abs(N[:, 1])); c = c / (1 - .55 * lip * (1 - ins))[:, None]
        ln = smooth(.0075, .0020, dy) * smooth(s.mz[0], s.mz[0] + .08, z); c = mix(c, hexc('#2c1a44'), .62 * ln); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; hf = m_hoof(A, N, None, P)[0]; return c, h * (1 - hf), lerp(r, .36, hf), e
    def _pal(s, p, t, x, P, N, wob=0.):
        n = len(t)
        if (p.get('cloud') or p.get('lamb')) and n:   # painted by the round shape, not by the small facets
            if not hasattr(s, 'sT'): s.sT = cKDTree(np.vstack([q[0] for q in SMOOTH])); s.sN = np.vstack([q[1] for q in SMOOTH])
            d_, i_ = s.sT.query(P, k=5, workers=-1); w_ = 1 / (d_ + .004) ** 2; N = unit3((s.sN[i_] * w_[..., None]).sum(1))
        if p.get('cloud'):   # x: how deep in a fold, 0 crest .. 1 crease. Large and middle billows are shape, the small ones are painted here
            w = noise3(P, 1.3, 3) - .5; f = noise3(P, 6., 3) - .5; top = smooth(-.45, .30, N[:, 1] + .5 * w) * smooth(.80, .45, x); d1 = domes(P + .02 * f[:, None], .100, 5, box=BOX); d2 = domes(P, .052, 8, box=BOX); d3 = domes(P + .010 * f[:, None], .027, 12, box=BOX); hgt = np.clip((P[:, 1] - .62) / 1.9, 0, 1)
            sun = N @ unit(V(.93, .30, .22)) + .75 * P[:, 0] + .5 * w; k = smooth(-.60, .70, sun); lit = .40 + .26 * N[:, 1] + .20 * sun + .20 * (hgt - .5) + .22 * w + (.35 + .65 * top) * (.15 * (d1 - .55) + .17 * (d2 - .55) + .13 * (d3 - .55)); lit = np.clip(lit - .34 * smooth(.36, .78, x) - .36 * smooth(.74, 1.0, x) + .12 * smooth(.40, .05, x), 0, 1)
            c = mix(ramp(['#5a4fa8', '#7564bc', '#9279ca', '#ac8dd4', '#c6a4dc', '#e0bde2'], lit), ramp(['#6a4aa8', '#a85aa6', '#e0708e', '#f7917c', '#fdb394', '#ffd0b4'], lit), k); c = mix(c, hexc('#ffd898'), .80 * smooth(.80, 1.0, hgt + .10 * w) * smooth(.15, .75, N[:, 1]) * smooth(-.6, .2, sun))
            warm = np.exp(-(np.linalg.norm((P - V(.25, 1.25, -.2)) / V(.8, .8, 1.0), axis=1)) ** 2) * smooth(.40, .85, x) * smooth(-.75, .1, N[:, 1]) * k; rim = smooth(.55, .95, d2) * (.4 + .6 * smooth(.45, .10, x)); return c, (.35 + .65 * top) * (.0110 * d1 + .0100 * d2 + .0052 * d3) + .0020 * f, np.full(n, 1.), c * (.03 + .04 * lit + .07 * rim)[:, None] + hexc('#ff8a5c') * (.12 * warm)[:, None]
        if p.get('lamb'):    # x: 0 wool .. 1 face and feet
            d1 = domes(P, .050, 9); lit = np.clip(.62 + .30 * N[:, 1] + .30 * (d1 - .5), 0, 1); c = ramp(['#9cc9c4', '#c4dfd4', '#e8d8ca', '#f6e6d4'], lit); c = mix(c, ramp(['#7a5aa2', '#9b78b8', '#c09acb'], lit), smooth(.3, .8, x)); 
            for o_, R_, L_, ey in LEYE: q = (P - o_) @ R_ / L_; u_ = (q[:, 2] - .490) / .026; st_ = np.hypot(np.maximum(np.abs(u_) - 1, 0) * .026, q[:, 1] - ey + .014 * (1 - u_.clip(-1, 1) ** 2)); c = mix(c, hexc('#35204e'), smooth(.0135, .0080, st_) * (np.abs(q[:, 0]) > .035) * (np.linalg.norm(q, axis=1) < 1.))
            return c, .0030 * d1 * (1 - smooth(.2, .6, x)), np.full(n, 1.), c * .05
        if p.get('horn'):    # mother of pearl: cream, and a soft rainbow that turns with the surface; only a breath of growth rings
            A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; j = s.hT.query(A)[1]; u = j / 1999.; w = noise3(P, 3.2, 3) - .5; q = u * 52 + .8 * w + 1.2 * np.sin(u * 9); r = np.abs((q % 1) - .5) * 2; ir = (.55 * N[:, 1] + .45 * N[:, 0] + 1.9 * u + .8 * w) % 1; rb = ramp(['#ee86ac', '#c07ddc', '#7f86e4', '#68b2e0', '#78d0b0', '#eccd74', '#ee86ac'], ir); c = mix(np.tile(hexc('#f3dcd8'), (n, 1)), rb, np.clip(.62 + .4 * w, 0, 1)); c = c * (1 - .20 * smooth(.66, 1., r))[:, None]; c = mix(c, hexc('#54387c'), smooth(.24, .02, u + .05 * w) * .85); c = mix(c, hexc('#a878c0'), smooth(.88, 1., u) * .5); c = c * lerp(V(.78, .70, .92), V(1, 1, 1), smooth(-.8, .4, N[:, 1])[:, None]); return c, .0018 * (1 - r ** 4), np.full(n, .55), c * .10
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
def mouth_(y, z0, z1, *a, **k): n = len(b.p); Beast.mouth(K, y, z0 + .20, z1, .0058, .2, -13.); del b.p[n:]   # only where the jaw parts from the head; no slit is cut
cut_ = b.cut; b.cut = lambda b_, c, r_, k=.01, R=None: cut_(b_, c, np.asarray(r_) * V(.66, .72, .60), .022 * H, R); K.mouth = mouth_
K.long(ml=.52, mw=1.06, deep=.86, brow=.10, nose=.62, cheek=1.05); h = K.h; del b.cut; e_ = K._e; e_('head', (0, .058, .12), (.086, .080, .14), .06); e_('head', (0, .012, .27), (.066, .070, .13), .05)
def eyepaint(x, y):
    """Full of night: no white, no iris, only dark sky and stars. The pupil lies across, as in every sheep, and it is the last light on the horizon."""
    S_ = x.shape; dx, dy = x - .02, y + .24; r = np.hypot(dx, dy) / .86; n_ = nz(y, x, 2.2, 2.2, 3, 4) - .5; C = ramp(['#4a3490', '#33297c', '#221d62', '#151246', '#0b0a2c'], np.clip((dy.ravel() + .50) / .95 + .5 * n_.ravel(), 0, 1)).reshape(*S_, 3); C = C * (1 - .7 * smooth(.72, 1.02, r))[..., None]; E = C * .55
    C, E = alive(C, E, x, y, iris=(.02, -.24, .86), calm=1., glow=1., glint=0., top=.16, light=(-.22, .02)); q = np.abs(dx) / .21; bar = smooth(1.15, .80, np.sqrt(q ** 4 + ((dy - .13) / .036) ** 2)); halo = np.exp(-((dx / .26) ** 4 + ((dy - .13) / .085) ** 2)); g_ = np.zeros(S_)
    C = mix(C, hexc('#d86f9c'), halo * .55); E = E + hexc('#e0708c') * (halo * .35)[..., None]; C = mix(C, hexc('#ffdca0'), bar); E = mix(E, hexc('#ffd79a') * .95, bar)
    for a, b_, z in ((-.42, -.12, .034), (.34, -.02, .042), (.52, -.26, .026), (-.58, -.30, .022), (.26, -.40, .028), (-.24, -.42, .026), (.03, -.50, .020)): g_ = np.maximum(g_, star(x - a, y - b_, z * 3.4))
    g_ = np.clip(np.maximum(g_, .9 * smooth(1.2, .8, np.hypot((x + .20) / .050, (y + .02) / .042))), 0, 1); return mix(C, hexc('#fff6e6'), g_), mix(E, hexc('#fff0dc') * .8, g_)
K.eyeball((.112, .040, .128), (.84, .02, .54), -13, .142, 1.22, [(-1.00, -.24), (-.68, .10), (-.10, .22), (.50, .04), (1.04, -.36), (.74, -.62), (.10, -.78), (-.50, -.70), (-.86, -.50)], sink=.015, hollow=(1.20, .98, .60), lift=.40, rim=(.0036, .0165), paint=eyepaint)
K.ear((.130, .060, -.045), (.390, -.060, .035), .098, flat=.34, face=(.10, -.35, 1), k=.04, mid=.10, inner=.66)
K.freeze(); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ================================================================ the cloud
def cloud(M, lo, hi, bone, res, tris, sizes, gaps, pal='cloud', seed=3, blur=2.6, sm0=.016, mirror=False, sway=None, on=None, tag=None, wob=.03, flat=1.):
    """One closed skin over the masses M (a forge.Body): billows of the given sizes stand on it, each size on the skin of the size before."""
    from skimage.measure import marching_cubes; from scipy.ndimage import map_coordinates, gaussian_filter; import fast_simplification as fs; from forge import field
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    g = np.random.default_rng(seed); A = M.arrays(); C_, R_ = [], []; lo, hi = V(*lo), V(*hi); mass = lambda P: field(A, P if sway is None else P - sway(P))
    def full(P):
        d = mass(P)
        for l_, (C, Q) in enumerate(zip(C_, R_)):
            sm = sm0 if tag is not None or len(sizes) < 3 else (.030, .012, .006)[l_]   # soft between the heaps, crisp between the small heads
            z, i = cKDTree(C).query(P, k=8, workers=-1); q_ = P[:, None] - C[i]; q_[..., 1] *= np.where(q_[..., 1] < 0, flat if l_ == 0 else 1., 1.); e = np.linalg.norm(q_, axis=2) - Q[i]; m = e.min(1); e = m - sm * np.log(np.exp(-(e - m[:, None]) / sm).sum(1)); m = np.minimum(d, e); d = m - sm * np.log(np.exp(-(d - m) / sm) + np.exp(-(e - m) / sm))
        return d
    grad = lambda P, o=.004: np.stack([full(P + q) - full(P - q) for q in np.eye(3) * o], 1) / (2 * o)
    for (r0, r1), gap in zip(sizes, gaps):
        P = g.uniform(lo, hi, (160000, 3)); P = P[np.abs(full(P)) < .06]
        for _ in range(5): P = P - grad(P) * np.clip(full(P), -.2, .2)[:, None] * .8
        P = P[np.abs(full(P)) < .01]; P = P if on is None else P[on(P, unit3(grad(P)), len(R_))]; f = lerp(.72, 1.35, np.clip((noise3(P + 7.7, 1.9, 2) - .3) / .4, 0, 1)) * g.uniform(.85, 1.2, len(P)); T = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
        for i in range(len(P)):
            if not dead[i]: kp.append(i); dead[T.query_ball_point(P[i], gap * f[i])] = True
        q, f = P[kp], f[kp]; rr_ = np.clip((r0 + r1) * .5 * f, r0, r1 * 1.15); C_.append(q - unit3(grad(q)) * (rr_ * (.30 if len(sizes) < 3 else (.34, .22, .16)[len(R_)]))[:, None]); R_.append(rr_)
    n = np.ceil((hi - lo) / res).astype(int) + 1; P = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = mass(P); near = np.abs(d) < .30; F = d.copy(); w = np.stack([noise3(P[near] + o, 5., 2) for o in (0, 5.3, 9.1)], 1) - .5; F[near] = full(P[near] + w * wob)
    G = np.clip(F, -.2, .2).reshape(n); G = gaussian_filter(G, .8); G[[0, -1]] = G[:, [0, -1]] = G[:, :, [0, -1]] = .2; v, f, _, _ = marching_cubes(G.astype(np.float32), 0.); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=4); v = v.astype(float); x = np.clip(.5 - map_coordinates(gaussian_filter(G, blur), v.T, order=1) / res * .75 + .12, 0, 1)
    if np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum() < 0: f = f[:, ::-1]
    m = coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v), len(v))); _, lb = connected_components(m, False); big = np.bincount(lb[f[:, 0]]).argmax(); f = f[lb[f[:, 0]] == big]; u, f = np.unique(f, return_inverse=True); f = f.reshape(-1, 3); v, x = v[u], x[u]; S1 = gaussian_filter(G, 1.6); nn = unit3(np.stack([map_coordinates(q, v.T, order=1) for q in np.gradient(S1)], 1)); v = v * res + lo
    x = x if tag is None else tag(v); print('cloud', pal, bone, np.percentile(x, [5, 25, 50, 75, 95]).round(2), len(f), 'billows', [len(q) for q in R_])
    if bone: K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T(pal), x]), 8, bone, mirror)); SMOOTH.append((v, nn)); SMOOTH.append((v * V(-1, 1, 1), nn * V(-1, 1, 1))) if mirror else None
    if pal == 'cloud' and bone: WOOL.append((v, nn, x)); WOOL.append((v * V(-1, 1, 1), nn * V(-1, 1, 1), x)) if mirror else None
    return v, f, x, nn
from forge import Body
SMOOTH, WOOL = [], []; hq0 = lambda P: (P - HC) / H; M = Body(); E = lambda c, r, k=.12: M.ell('root', c, r, k)
# an animal first: breast, neck, belly, back, rump
E((0, 1.00, .02), (.38, .36, .56)); E((0, 1.02, .46), (.31, .36, .30)); E((0, .98, .66), (.20, .24, .18)); E((0, 1.05, -.52), (.36, .36, .34)); M.cap('root', (0, 1.14, .56), (0, 1.42, .82), .24, .155, .10); E((0, 1.47, .87), (.150, .165, .09), .06); E((0, 1.06, -.92), (.13, .15, .13), .08)
# and behind her the evening cloud, towering and leaning into the wind
M.cap('root', (0, 1.26, -.40), (0, 1.74, -.58), .40, .36, .12); E((0, 1.30, -.80), (.34, .34, .26), .10); E((0, 2.00, -.62), (.44, .26, .40), .09); E((.05, 2.27, -.70), (.33, .23, .32), .08); E((0, 2.48, -.84), (.18, .14, .20), .08); E((0, 1.66, -.96), (.32, .24, .28), .10); E((0, 1.45, -.02), (.28, .20, .28), .10); E((.05, 1.76, -.22), (.28, .22, .24), .08); E((.33, 1.68, -.54), (.22, .22, .28), .08); E((.20, 2.08, -.90), (.24, .18, .20), .07)
SW = lambda P: np.stack([.10 * np.sin((P[:, 1] - 1.3) * 3.0) * smooth(1.3, 1.8, P[:, 1]), 0 * P[:, 0], 0 * P[:, 0]], 1)
CV, CF, CX, CN = cloud(M, (-.95, .45, -1.75), (.95, 2.90, 1.35), 'spine', .0200, 38000, ((.190, .310), (.095, .155), (.052, .074)), (.320, .150, .088), sway=SW, wob=.010, flat=1.45, on=lambda P, N, k: ((P[:, 2] < (.50, 1.02, 1.10)[k]) | (P[:, 1] < 1.18)) & (N[:, 1] > (-.55, -.55, -.30)[k]) & (noise3(P + 3.3, 2.1, 2) > (0, .20, .40)[k]))
for n, J, par, sc in (('f', FR, 'chest', 1.), ('b', BK, 'hips', 1.12)):
    M = Body(); M.ell('root', J[0] + V(.012, -.03, 0), V(.135, .20, .165) * sc, .06); M.cap('root', J[0] + V(.008, -.10, 0), lerp(J[0], J[1], .74), .115 * sc, .070, .06); [M.ell('root', lerp(J[0], J[1], q) + V(x_, 0, z_), V(.040, .046, .040), .03) for q, x_, z_ in ((.80, .045, .010), (.88, .012, .048), (.76, -.045, .020), (.86, .010, -.048))]; cloud(M, J[0] + V(-.225, -.56, -.30), J[0] + V(.28, .26, .30), n + 'aR', .0105, 3000, ((.045, .072), (.024, .036)), (.080, .046), seed=20 + ord(n), mirror=True, sm0=.012, blur=2.)
M = Body(); hw_ = lambda c, r_, k=.035: M.ell('root', HC + V(*c) * H, V(*r_) * H, k)
hw_((0, .200, -.045), (.110, .064, .115)); hw_((0, .168, .055), (.066, .044, .062)); hw_((.035, .150, .105), (.030, .024, .032), .02); hw_((-.045, .146, .090), (.030, .022, .030), .02)
for sx in (1, -1): hw_((sx * .135, .120, -.150), (.060, .080, .065)); hw_((sx * .150, .010, -.150), (.058, .090, .062)); hw_((sx * .125, -.095, -.120), (.062, .070, .070)); hw_((sx * .118, -.075, -.050), (.030, .040, .034), .02)
[hw_((sx * .105, .158, -.105), (.082, .078, .080), .02) for sx in (1, -1)]; hw_((0, -.150, -.110), (.110, .066, .080)); hw_((0, -.165, -.045), (.050, .034, .040), .02)
cloud(M, HC + V(-.27, -.27, -.27), HC + V(.27, .32, .20), 'head', .0085, 5200, ((.034, .056), (.018, .029)), (.058, .036), seed=11, blur=1.6, sm0=.008, wob=.012, on=lambda P, N, k: hq0(P)[:, 2] < .16)
# ================================================================ the horns: one slim round curl of pearl on each side, behind the face
RH, HN = .300, unit(V(.82, .04, .57)); HE = unit(np.cross(V(0, 1, 0), HN)); HU = np.cross(HN, HE); HB = h(.090, .150, -.110); A0 = np.radians(142); CC = HB - HE * np.cos(A0) * RH - HU * np.sin(A0) * RH + HN * .09
ht = np.linspace(0, 1, 110); ang = np.radians(lerp(142, -178, ht)); rr = RH * np.interp(ht, [0, .4, 1], [1., 1., .80]); HP = CC + HE * (np.cos(ang) * rr)[:, None] + HU * (np.sin(ang) * rr)[:, None] + HN * (.20 * ht ** 1.2)[:, None]
HP = np.vstack([catmull([h(.040, .060, -.10), HB, HP[8], HP[14]], 24)[:14], HP[10:]]); HP = even(HP, 72); HR = pch([0, .08, .25, .60, .88, .97, 1.], [.052, .070, .074, .058, .034, .018, .003])(np.linspace(0, 1, 72)); K.hT = cKDTree(even(HP, 2000))
def horn_(C, R, pal, bone, seg=16):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(HN, (n, 1)))); X = np.cross(T, O); a = np.linspace(0, TAU, seg + 1); v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * R[:, None, None]).reshape(-1, 3); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p = i * (seg + 1) + j; f = np.concatenate([np.c_[p, p + 1, p + seg + 1], np.c_[p + 1, p + seg + 2, p + seg + 1]]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), seg + 1) * .999 + 2 * K.T(pal), np.tile(a / TAU, n)]), 8, bone, True))
horn_(HP, HR, 'horn', 'head')
# ================================================================ thin things: lambs of mist, the breath they leave, the evening wind in the fleece, tiny blossoms
S = Paper(K, {'trail': ('mist', 0, .4, .4, 1), 'wisp': ('mist', .4, .4, .8, 1), 'glow': ('mist', .8, .4, 1, .6), 'veila': ('mist', 0, 0, .2, .4), 'veilb': ('mist', .2, 0, .4, .4), **{f'f{i}': ('fray', i / 4, 0, (i + 1) / 4, 1) for i in range(4)}}, dict(mist=2048, fray=1024), blend=('mist', 'fray'), rough=dict(mist=1., fray=1.))
def trail_(t, x): ax = np.abs(x); s_ = nz(t, x, 9, 5, 15, 4); c = rampt(['#ffe9dc', '#fff6ee', '#e4ffef', '#c4f7e2', '#ffe4ee'], t); al = smooth(1., .15, ax) * smooth(.34, .66, s_ + .10) * smooth(0, .12, t) * smooth(1., .80, t) * .55; return c, np.clip(al, 0, 1), c * .30
def wisp_(t, x): ax = np.abs(x); s_, w = nz(t, x, 3.0, 6, 25, 4), nz(t, x, 5, 22, 26, 4); c = rampt(['#ffb488', '#ff9f94', '#ee8fb4', '#c98ad0', '#9c8ae0'], t + .5 * (w - .5)); al = smooth(1., .20, ax) * smooth(.34, .58, .55 * s_ + .55 * w) * smooth(1., .45, ax + .6 * t) * smooth(0, .10, t) * smooth(1., .30, t); return c, np.clip(al * .62, 0, 1), c * .28
def veil_(cs, sd):
    def f(t, x): w, v = nz(t, x, 3.2, 3.2, sd, 4), nz(t, x, 9, 7, sd + 1, 3); al = smooth(1., .25, np.hypot(x, 2 * t - 1)) * smooth(.30, .68, .7 * w + .3 * v + .08); c = rampt(cs, .5 + 1.2 * (w - .5)); return c, np.clip(al * .38, 0, 1), c * .20
    return f
S.paint['veila'], S.paint['veilb'] = veil_(['#e58aa8', '#f3a8b0', '#ffc8b8'], 61), veil_(['#8f7ccc', '#aa94da', '#c8b2e6'], 63); S.paint['trail'], S.paint['wisp'] = trail_, wisp_
S.paint['glow'] = lambda t, x: (lambda r: (rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r), .22 * np.exp(-(r / .38) ** 2) * smooth(1., .8, r), rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r) * .4))(np.hypot(x, 2 * t - 1))
def fray_(cs, sd):
    def f(t, x):   # a torn little cloud: soft lumps, lost edges
        y = 1 - 2 * t; g = np.zeros(t.shape); r_ = np.random.default_rng(sd)
        for _ in range(9): a, q = r_.uniform(0, TAU), r_.uniform(0, .42); z = r_.uniform(.20, .40); g = np.maximum(g, np.exp(-((x - q * np.cos(a)) ** 2 + (y * 1.25 - q * np.sin(a)) ** 2) / (z * z)))
        w, v = nz(t, x, 7, 3.5, sd, 4), nz(t, x, 20, 10, sd + 1, 3); al = smooth(.22, .95, g + .9 * (w - .5) + .35 * (v - .5)) * smooth(1., .70, np.hypot(x, y)); c = rampt(cs, t + .25 * (w - .5)); return c, np.clip(al * .34, 0, 1), c * .12
    return f
for i, cs in enumerate((['#fff3e4', '#ffdcc4', '#ffb9b8'], ['#ffe2d2', '#ffc6c8', '#f7b0cc'], ['#f8b8d0', '#dba2d8', '#b898dc'], ['#ffffff', '#dffbee', '#b4eeda'])): S.paint[f'f{i}'] = fray_(cs, 50 + i)
# the counted lambs: small round clouds, all of one piece with their arc, which hangs on one bone over the back
def lamb(ph):
    """ph 0 just being born: head, breast and forelegs, the rest is still cloud. 1 push off, 2 highest point, 3 reaching, 4 landing."""
    M = Body(); el = lambda c, r, k=.07: M.ell('root', c, r, k); el((0, 0, 0), (.25, .24, .35)); nod = (.02, .05, .0, -.05, -.09)[ph]; el((0, .19 + nod, .40), (.125, .12, .13), .06); M.cap('root', (0, .17 + nod, .46), (0, .10 + nod * 1.5, .60), .088, .062, .04); M.cap('root', (.09, .23 + nod, .40), (.205, .13 + nod, .37), .036, .028, .015)
    F, B_ = (((-.24, .34), (-.16, .46)), ((-.24, .36), (-.34, .24)), ((-.22, .38), (-.25, .56)), ((-.20, .42), (-.30, .62)), ((-.32, .30), (-.50, .36)))[ph], (None, ((-.28, -.42), (-.44, -.62)), ((-.20, -.46), (-.20, -.68)), ((-.24, -.40), (-.18, -.58)), ((-.30, -.20), (-.26, -.42)))[ph]
    M.chain('root', [V(.12, -.14, .20)] + [V(.12, *q) for q in F], [.085, .060, .050], .04)
    if B_: el((0, .06, -.36), (.09, .09, .09), .05); M.chain('root', [V(.12, -.12, -.24)] + [V(.12, *q) for q in B_], [.095, .064, .050], .04)
    else: el((0, .02, -.34), (.30, .27, .30), .10); el((.06, -.10, -.66), (.30, .24, .30), .10); el((-.05, -.02, -.95), (.20, .15, .22), .10)
    return M
ltag = lambda v: np.where(v[:, 2] < -.30, 0., 1.) * smooth(.40, .47, v[:, 2] - .25 * (v[:, 1] - .15)) * smooth(.0, .06, v[:, 1]) * smooth(.17, .12, np.abs(v[:, 0])) + np.maximum(.45 * smooth(.13, .17, np.abs(v[:, 0])) * (v[:, 1] > .02) * (v[:, 2] > .30), smooth(-.21, -.27, v[:, 1]))
AP = even(catmull([V(-.20, 2.20, -.80), V(-.16, 2.64, -.60), V(-.08, 2.93, -.22), V(.02, 3.00, .22), V(.12, 2.84, .72), V(.22, 2.48, 1.14), V(.30, 2.02, 1.44)], 300), 90); AT = unit3(np.gradient(AP, axis=0)); B('dream0', 'spine', [0, 1.45, -.10])
for i, (u, L_) in enumerate(((.12, .40), (.32, .40), (.52, .47), (.74, .40), (.93, .28))):
    LV, LF, LX, LN = cloud(lamb(i), (-.50, -.62, -1.30 if i == 0 else -.85), (.50, .58, .85), None, .024, 1300, ((.075, .125),), (.130,), pal='lamb', seed=5 + i, sm0=.016, blur=2., wob=.0, on=lambda P, N, k: ((np.abs(P[:, 2]) < .36) | (P[:, 2] < -.36) & (i == 0)) & (P[:, 1] > -.12), tag=(lambda v: ltag(v) * (v[:, 2] > -.2)) if i == 0 else ltag)
    c = AP[int(u * 89)]; fw = unit(AT[int(u * 89)] * V(1, .62, 1)); sd = unit(np.cross(V(0, 1, 0), fw)); R_ = np.stack([sd, np.cross(fw, sd), fw], 1); v = c + (LV @ R_.T) * L_; LEYE.append((c, R_, L_, .195 + (.02, .05, .0, -.05, -.09)[i])); K.parts.append(((v, LF, np.c_[np.full(len(v), .5) + 2 * K.T('lamb'), LX]), 8, 'dream0', False)); SMOOTH.append((v, LN @ R_.T))
    S.card('glow', c - unit(V(.6, .1, .8)) * .05, L_ * 1.05, 'dream0', dirs=((.7, .1, .7),)); [S.card('f3', c + V(0, z_, 0) * L_ - fw * L_ * q_, L_ * r_, 'dream0', dirs=((.7, .1, .7),)) for q_, z_, r_ in ((.62, -.06, .46), (.98, -.10, .38))]
S.ribbon('trail', AP - V(0, .10, .02), unit3(np.tile(V(.85, .30, .4), (90, 1))), pch([0, .2, .5, .8, 1], [.05, .10, .12, .10, .05])(np.linspace(0, 1, 90)), 'dream0', cup=.2, wave=.5, freq=22, k=5)
# wind in the wool: long soft strands leave the crests on the lee side and the flat base
ctr = V(0, 1.25, -.45); tree = cKDTree(CV); rg = np.random.default_rng(6)
def off_cloud(d, start=ctr): d = unit(V(*d)); q = CV - start; z = q @ d; far = z - 3.5 * np.linalg.norm(q - z[:, None] * d, axis=1); return CV[far.argmax()]
for i, (d, L, w, f, vb) in enumerate((((.55, .55, -1.), .85, .17, (.15, .28, -1), 1), ((-.45, .75, -.9), .80, .16, (-.1, .30, -1), 1), ((.1, 1., -.55), .75, .17, (0, .35, -1), 1), ((.9, .05, -.8), .80, .16, (.35, .02, -1), 2), ((-.9, .10, -.7), .75, .15, (-.35, .05, -1), 2), ((.25, .05, -1.), .95, .20, (.1, .15, -1), 2), ((1., -.42, .1), .75, .13, (.25, -.10, -1), 3), ((1., -.40, -.6), .75, .14, (.2, -.06, -1), 3), ((-1., -.42, .0), .75, .13, (-.25, -.10, -1), 3), ((.95, .45, .1), .70, .13, (.25, .12, -1), 3), ((.55, .95, -.1), .65, .13, (.1, .22, -1), 1))):
    p = off_cloud(d); f = unit(V(*f)); n_ = unit(p - ctr); C = catmull([p - f * .16 - n_ * .07, p + f * .06 * L + n_ * .02, p + f * .40 * L + n_ * .06 + V(0, .03, 0), p + f * .72 * L + n_ * .04 - V(0, .02, 0), p + f * L + n_ * .09 + V(0, .07, 0)], 15); w = w * 1.5
    if f'mist{vb}' not in b.names: B(f'mist{vb}', 'spine' if vb == 3 else 'hips', p)
    for q in range(2): S.ribbon('wisp', C + V(0, .05 * q, 0) + n_ * .03 * q, n_ if q == 0 else unit(np.cross(f, n_) + n_ * .4), pch([0, .2, .55, .85, 1], [.55, 1., 1.1, 1.05, .9])(np.linspace(0, 1, 15)) * w, f'mist{vb}', cup=.35, wave=.4, freq=8, ph=i + q * 2, k=5)
up_ = CN[:, 1] > .35; edge = [CV[np.where(up_, -np.abs(CV[:, 2] - z) * 4 - np.abs(CV[:, 0] - x0) * 4 + CV[:, 1], -9).argmax()] for z, x0 in ((.62, 0), (.40, .14), (.18, -.10), (-.02, .16), (-.22, -.18), (-.36, .20), (-.52, -.24), (-.66, .06), (-.78, .22), (-.92, -.10), (-.60, .34), (-.30, -.30))]
for i, p in enumerate(edge):
    L = rg.uniform(.38, .68); f = unit(V(rg.uniform(-.35, .35), rg.uniform(.20, .55), -1)); n_ = V(0, 1, 0); bn = 'spine' if p[2] < .1 else 'chest'; C = catmull([p - f * .12 - n_ * .05, p + f * .10 * L + n_ * .015, p + f * .45 * L + n_ * .05, p + f * L + n_ * .02], 12)
    for q in range(2): S.ribbon('wisp', C + n_ * .02 * q, unit(V(rg.uniform(.6, 1.), .5, 0)) if q else unit(V(-.3, 1., .3)), pch([0, .2, .55, .85, 1], [.5, .9, 1., .9, .7])(np.linspace(0, 1, 12)) * rg.uniform(.10, .15), bn, cup=.3, wave=.4, freq=9, ph=i * 1.7 + q, k=4)
# the skin of the cloud frays: small torn clouds stand on the billows, so that no edge is hard
FN = CN; dead = np.zeros(len(CV), bool); kp = []
for i in rg.permutation(len(CV)):
    if dead[i] or not CV[i][1] < .88 or CV[i][2] > .45: continue
    kp.append(i); dead[tree.query_ball_point(CV[i], .21 * rg.uniform(.8, 1.5))] = True
print('fray', len(kp))
for i in kp:
    p, n_ = CV[i], FN[i]; pic = 'f2'; r = rg.uniform(.13, .24); a = unit(np.cross(n_, V(*rg.normal(size=3)))); b_ = np.cross(n_, a); y, x = np.mgrid[0:2, 0:2] / 1.; S.sheet(pic, p + n_ * r * .25 + (a * (x[..., None] * 2 - 1) * 1.2 + unit(n_ + b_ * .4) * (1 - 2 * y[..., None])) * r * .7, np.tile(n_, (2, 2, 1)), y, x * 2 - 1, 'hips' if p[2] < -.4 else 'spine')
# down where the face and the legs come out of the wool
from forge import field, grads
WV = np.vstack([q[0] for q in WOOL]); wT = cKDTree(WV); fd = field(K.base, WV); N0 = grads(K.base, WV); rim = np.nonzero((np.abs(fd) < .016) & ((WV[:, 2] > .80) & (WV[:, 1] > 1.15) & (N0[:, 1] > -.75) | (WV[:, 1] < .72)))[0]; dead = np.zeros(len(WV), bool); kp = []
for i in rg.permutation(rim):
    if not dead[i]: kp.append(i); dead[wT.query_ball_point(WV[i], .060)] = True
print('rim', len(kp))
sunny = lambda p, n_: n_ @ unit(V(.93, .30, .22)) + .75 * p[0] > .05
def drape(p, n_, a, r, q, bone, lift=.010, cap=.09, m=4):
    """A thin veil of mist that lies over the billows like a cloth: every corner rests on the highest wool below it."""
    a = unit(a - n_ * (a @ n_)); b_ = np.cross(n_, a); y, x = np.mgrid[0:m, 0:m] / (m - 1.); P_ = p + (a * (x[..., None] * 2 - 1) * q + b_ * (1 - 2 * y[..., None])) * r; i_ = wT.query(P_.reshape(-1, 3), k=10)[1]; h_ = ((WV[i_] - P_.reshape(-1, 1, 3)) @ n_).max(1).clip(-cap, cap).reshape(m, m); h_ = .5 * h_ + .5 * h_.max(); S.sheet('veila' if sunny(p, n_) else 'veilb', P_ + n_ * (h_ + lift)[..., None], np.tile(n_, (m, m, 1)), y, x * 2 - 1, bone)
def cbone(p): return 'hips' if p[2] < -.35 else 'spine' if p[2] < .20 else 'chest'
for i in kp:   # breath of mist where face and legs come out of the wool
    p = WV[i]; n_ = unit(N0[i]); face = p[1] > 1.; drape(p, n_, unit(V(*rg.normal(size=3))), rg.uniform(.05, .075) if face else rg.uniform(.045, .065), 1.3, 'head' if face else ('f' if p[2] > 0 else 'b') + ('a' if p[1] > .50 else 'b') + ('R' if p[0] > 0 else 'L'), .006, .03, 3)
deep = np.nonzero((CX > .62) & (CV[:, 1] > .72) & (CN[:, 1] > -.6))[0]; dead = np.zeros(len(CV), bool); kq = []
for i in rg.permutation(deep):
    if not dead[i]: kq.append(i); dead[tree.query_ball_point(CV[i], .21)] = True
for i in kq: drape(CV[i], CN[i], unit(np.cross(V(0, 1, 0), CN[i]) + V(*rg.normal(0, .3, 3))), rg.uniform(.09, .15), 1.7, cbone(CV[i]))
# short breaths leave the crests everywhere, on breast and flank too
crest = np.nonzero((CX < .12) & (CV[:, 1] > .80) & (np.abs(CV[:, 0]) > .12) & (CN[:, 1] > -.3))[0]; dead = np.zeros(len(CV), bool); kc = []
for i in rg.permutation(crest):
    if not dead[i]: kc.append(i); dead[tree.query_ball_point(CV[i], .30)] = True
for i in kc:
    p, n_ = CV[i], CN[i]; f = V(.2 * n_[0], .25, -1.); f = unit(f - n_ * (f @ n_) * .8); L = rg.uniform(.22, .40); C = catmull([p - f * .08 - n_ * .02, p + f * .10 * L + n_ * .018, p + f * .5 * L + n_ * .035, p + f * L + n_ * .045], 8); S.ribbon('wisp', C, n_, pch([0, .25, .6, 1], [.4, 1., .9, .5])(np.linspace(0, 1, 8)) * rg.uniform(.05, .085), cbone(p), cup=-.2, wave=.3, freq=8, ph=i, k=3)
print('veils', len(kq), 'breaths', len(kc))
# the first stars: round points of many sizes, on brow and cheeks, a few in the ears and down the legs
def stars_(lo, hi, n, gap, r0, r1, ok, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (20000, 3)); P = P[np.abs(field(K.base, P)) < .03]
    for _ in range(6): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[ok(P, grads(K.base, P)) & (wT.query(P)[0] > .02)]; o = []
    for q in P:
        if len(o) < n and all(np.linalg.norm(q - z) > gap * g.uniform(.5, 1.6) for z in o): o.append(q)
    return np.array(o), r0 + (r1 - r0) * g.uniform(0, 1, len(o)) ** 2.5
eo = [K.ball['c'] * V(q, 1, 1) + K.ball['d'] * V(q, 1, 1) * K.ball['R'] for q in (1, -1)]; hq = lambda P: (P - HC) / H
ST = [stars_(HC + V(-.16, -.09, .05), HC + V(.16, .20, .30), 46, .020, .0016, .0058, lambda P, N: (hq(P)[:, 2] < .33) & (N[:, 1] > -.5) & (np.min([np.linalg.norm(P - q, axis=1) for q in eo], 0) > .075), 3), stars_(HC + V(-.40, -.12, -.08), HC + V(.40, .12, .10), 12, .035, .0018, .0042, lambda P, N: (np.abs(P[:, 0]) > .17) & (N[:, 2] > .2), 4), stars_((-.36, .16, -.80), (.36, .60, .60), 40, .050, .0028, .0062, lambda P, N: P[:, 1] > .16, 5)]
sP, sR = np.vstack([q[0] for q in ST]), np.concatenate([q[1] for q in ST]); sT_ = cKDTree(sP); print('stars', len(sP))
# ================================================================ coat of the solid parts
def m_leg(A, N, q, P): return smooth(.88, .80, A[:, 1]) * (np.abs(A[:, 2]) < .9), ramp(['#2c1a46', '#46296a', '#6d4a94', '#a878c0', '#e6a4cc'], (A[:, 1] - .05) / .62), .02
def m_hoof(A, N, q, P): return smooth(.098, .086, A[:, 1] - .12 * np.clip(-(A[:, 2] - np.where(A[:, 2] > 0, .51, -.59)), -.1, .1)) * (A[:, 1] < .2), '#170d28', 0.
def m_warm(A, N, q, P): return np.clip(N[:, 1], 0, 1) * .45 * (A[:, 1] > 1.), '#9a78c0', .02
def m_star(A, N, q, P): d, i = sT_.query(P, k=2); return .9 * smooth(1.25, .75, d / sR[i]).max(1), '#f3e2ff', .45
def m_down(A, N, q, P): d = wT.query(P)[0]; return .55 * smooth(.060, .0, d) ** 1.5, np.where((P[:, 0] > 0)[:, None], hexc('#d9849c'), hexc('#8d78c4')), .02
K.coat('#70549c', '#8064ac', '#5e4488', 'fur', .020, .30, tone=.05, gap=.12, nose='#8f74ae', mouthc='#5e4480', marks=[m_warm, m_leg, m_hoof, K.m_head('#9679bc', (0, .02, .22), (.060, .12, .24), .8), K.m_head('#c4aad0', (0, -.095, .44), (.105, .085, .15), .75), K.m_head('#e8b0cc', (.30, .0, .03), (.14, .06, .06), .4, .02), K.m_head('#3a2456', (.036, -.066, .466), (.013, .016, .030), .7), m_down, m_star, lid_line(K, '#22123c', .0026, .0060)])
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
