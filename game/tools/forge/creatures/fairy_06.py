"""FAIRY 6. NUVELAINE, the Forty-First Sheep. Size 7.5 m.
IDEA: a sunset cloud that came down to stand on four small dark feet: only the calm little face, the feet and two huge curled candy horns are solid.
Power: the two perfect rings of the horns; out of the fleece sheep of mist leap over them one by one and vanish, Until There Are None (summon). Candy Butt swings the same two rings.
STORY: the sheep we count when we cannot sleep. This one counts us, and lies down when nobody is awake any more.
SIZE: tiny sleepy eyes in a small face, heavy hooves, a whole evening sky of wool, blossoms no bigger than dust, and the lambs of its dream are as big as real lambs.
MOTIF: the round curl (horns, billows, the arc of the leap). COLOUR: cream and peach where the sun lies on it, candy pink, lilac in the folds, violet below; plum face and feet; mint only for the lambs and the horn stripe."""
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
            w = noise3(P, 1.3, 3) - .5; f = noise3(P, 7., 4) - .5; hgt = np.clip((P[:, 1] - .50) / 1.75, 0, 1); lit = np.clip(.52 + .34 * N[:, 1] + .30 * N[:, 2] + .16 * N[:, 0] + .30 * (hgt - .5) + .35 * w, 0, 1); lit = lit * (1 - .62 * x)
            c = ramp(['#6a4aa8', '#9560bd', '#cf78bd', '#f58fb8', '#ffadc4', '#ffc9c8', '#ffe2cf', '#fff6ea'], np.clip(lit * 1.12 - .06 + .10 * f, 0, 1)); c = mix(c, hexc('#a55fc0'), smooth(.40, .95, x) * .70); c = mix(c, hexc('#8d6ad0'), smooth(-.25, -.85, N[:, 1]) * .55)
            d1 = domes(P + .05 * w[:, None], .105, 41, box=BOX); d2 = domes(P, .050, 42, box=BOX); pf = np.clip(.62 * d1 + .38 * d2, 0, 1); c = c * lerp(V(.84, .66, .92), V(1.05, 1.05, 1.03), smooth(.15, .75, pf)[:, None]); back = smooth(-.3, -1.3, P[:, 2]); c = mix(c, c * V(.86, .84, 1.12), back * .7); c = c * .95; g = .03 + .05 * lit; e = c * g[:, None]; warm = np.exp(-(np.linalg.norm((P - V(.1, .95, .15)) / V(1., .55, .9), axis=1)) ** 2) * smooth(.35, .9, x); e = e + hexc('#ff9a5a') * (.40 * warm)[:, None]
            return c, .016 * d1 + .007 * d2, np.full(len(t), .95), e
        if p.get('candy'):   # x: angle round the horn 0..1, a barley twist: cream, pink, one thin mint line
            q = (t * p['candy'] + x) % 1; a = lambda c0, w: smooth(w + .012, w - .012, np.abs((q - c0 + .5) % 1 - .5)); c = np.tile(hexc('#fff4e6'), (len(t), 1)); c = mix(c, ramp(['#ff7fae', '#fb5f9c', '#ee5fae', '#d76ad2'], t), a(.30, .21)); c = mix(c, hexc('#7fe0bd'), a(.72, .050)); r = np.abs(((q * 2 + .1) % 1) - .5) * 2; h = .010 * (1 - r ** 3); c = c * (1 - .26 * smooth(.80, 1., r))[:, None]; c = c * lerp(V(.78, .62, .86), V(1, 1, 1), smooth(-.8, .5, N[:, 1])[:, None]); return c, h, np.full(len(t), .62), c * .10
        return Beast._pal(s, p, t, x, P, N, wob)
K = Cloud('fairy_06'); b = K.b; B = b.bone; H = .76; K.alive = .05; K.shade = (.78, .58, .86)
K.pal('cloud', ['#ffd0c0']); K.pals['cloud']['cloud'] = 1; K.pal('candy', ['#ff9ac0']); K.pals['candy']['candy'] = 9.; K.pal('hoof', ['#3a2352', '#241536'], rough=.6); K.pal('lash', ['#1d1030'])
HC = V(0, 1.10, 1.27); K.H, K.hc, K.S, K.L = H, HC, 1., .6; K.nk = [V(0, 1.10, .95)]; K.nb = K.nk[0]; K.tail = [V(0, 1.2, -1.), V(0, 1.3, -1.4)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .90, -.50]); B('spine', 'hips', [0, .98, -.05]); B('chest', 'spine', [0, 1.0, .40]); B('neck', 'chest', [0, 1.06, .75]); B('head', 'neck', HC + V(0, -.02, -.12)); B('jaw', 'head', HC + V(0, -.06, .02)); B('tail0', 'hips', [0, 1.35, -1.1])
b.cap('neck', [0, 1.05, .60], [0, 1.09, 1.16], .12, .095, .05)
# feet: short, with weight in them
FR = [V(.30, .78, .46), V(.31, .44, .42), V(.305, .20, .46), V(.31, .10, .47)]; BK = [V(.31, .78, -.74), V(.34, .48, -.68), V(.33, .23, -.82), V(.33, .10, -.79)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
    b.cap(n + 'aR', J[0], J[1], .15, .105, .05); b.ell(n + 'bR', J[1] + V(0, .01, .015 if n == 'f' else -.01), [.086, .088, .088], .06); b.cap(n + 'bR', J[1], J[2], .088, .068, .05); b.ell(n + 'cR', J[2] + V(0, .0, .0), [.070, .066, .074], .05); b.cap(n + 'cR', J[2], J[3], .066, .074, .03)
    for sx in (-1, 1): c = J[3] * V(1, 0, 1) + V(sx * .046, 0, .04); b.ell(n + 'cR', c + V(0, .070, -.01), [.058, .072, .090], .012, rot(-14)); b.ell(n + 'cR', c + V(0, .030, .012), [.056, .034, .098], .008)
b.cut('root', [0, -.10, 0], [3., .10, 3.], .004)
# the face: small and wide awake only on the inside
K.long(ml=.40, mw=1.36, deep=.80, brow=.25, nose=.62, cheek=1.20); h = K.h; e_ = K._e; e_('head', (0, .060, .10), (.105, .085, .12), .06); e_('head', (.070, -.060, .20), (.055, .060, .080), .05)
def eyepaint(x, y):
    """The evening star behind half-closed lids."""
    S_ = x.shape; dx, dy = x - .02, y + .27; r = np.hypot(dx, dy) / .74; an = np.arctan2(dy, dx); C = ramp(['#fff2dc', '#ffd2c0', '#f7a6c8', '#c98ae0', '#7a58b8'], np.clip((dy.ravel() + .62) / 1.15, 0, 1)).reshape(*S_, 3); st_ = star(dx, dy, .95); C = mix(C, hexc('#fffbe0'), st_ * .35); C = mix(C, hexc('#25123e'), smooth(.50, .43, r)); C = mix(C, hexc('#4a2266'), smooth(.88, 1.0, r)); E = C * (.55 * smooth(.48, .62, r) * smooth(1., .86, r))[..., None]; return alive(C, C * .06 + E, x, y, iris=(.02, -.27, .74), pupil=(.48, .48), calm=.9, glow=.8, top=.06, light=(-.26, .06))
K.eyeball((.118, .036, .150), (.76, .0, .65), -10, .104, 1.34, [(-1.02, -.26), (-.62, .00), (.0, .10), (.60, .00), (1.12, -.28), (.76, -.56), (.10, -.72), (-.50, -.64), (-.86, -.46)], sink=-.004, hollow=(1.45, 1.10, .72), lift=.34, rim=(.0050, .0100), paint=eyepaint)
K.ear((.130, .060, -.045), (.410, -.050, .040), .112, flat=.34, face=(.10, -.35, 1), k=.04, mid=.10, inner=.66)
K.freeze(); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ================================================================ the cloud
def cloud(balls, bone, res, tris, amps=((.47, .270), (.215, .120), (.105, .045)), k=.17, seed=3, floor=None, wind=V(0, .25, -.55)):
    """A real volume: big masses melt together, and billows on billows grow out of them. The lee side stays smoother and is drawn out by the wind."""
    from skimage.measure import marching_cubes
    c = np.array([q[0] for q in balls], float); r = np.array([q[1] for q in balls], float); lo, hi = (c - r).min(0) - .50, (c + r).max(0) + .50; n = np.ceil((hi - lo) / res).astype(int) + 1; P = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = np.full(len(P), 9.)
    for a, q in zip(c, r): k0 = np.linalg.norm((P - a) / q, axis=1); e = (k0 - 1) * q.min() * lerp(1., k0 * 0 + 1.15, .5); hh = np.maximum(k - np.abs(d - e), 0) / k; d = np.minimum(d, e) - hh * hh * k * .25
    near = np.abs(d) < .52; X = P[near]; w = np.stack([noise3(X + o, 1.7, 2) for o in (0, 5.3, 9.1)], 1) - .5; low = smooth(.34, .62, noise3(X + 3.3, 1.5, 2)); up = lerp(.45, 1., smooth(lo[1] + .30, lo[1] + .75, X[:, 1])) if floor is not None else 1.; Y = (X + w * .22) * V(1, .92, .86); D_ = 0.; dp = np.zeros(len(X))
    for j, (cell, am) in enumerate(amps): v = domes(Y + w * .1 * j, cell, seed + j, .09); kk = am * (1. if j == 0 else lerp(.75, 1.10, low)); D_ = D_ + kk * v * up; dp += (1 - np.clip(v, 0, 1)) * (.62, .42, .22)[j]
    F = d.copy(); F[near] = d[near] - D_ + .62 * amps[0][1]; dep = np.zeros(len(P)); dep[near] = dp
    if floor is not None: q = floor - P[:, 1] + .05 * (noise3(P * V(1, .2, 1), 3., 3) - .5) * 2; hh = np.maximum(.16 - np.abs(F - q), 0) / .16; F = np.maximum(F, q) + hh * hh * .16 * .25
    G = F.reshape(n); v, f, _, _ = marching_cubes(G.astype(np.float32), 0.); from scipy.ndimage import map_coordinates; f = f[:, ::-1] if True else f
    import fast_simplification as fs; tris = tris if not os.environ.get('DRAFT') else int(tris * .8); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=6); v = v.astype(float); x = map_coordinates(dep.reshape(n), v.T, order=1); v = v * res + lo
    if np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum() < 0: f = f[:, ::-1]
    # keep the biggest piece only: no crumbs in the air
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; m = coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v), len(v))); _, lb = connected_components(m, False); big = np.bincount(lb).argmax(); f = f[lb[f[:, 0]] == big]; print('cloud', bone, len(f)); K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T('cloud'), np.clip(x, 0, 1)]), 8, bone, False)); return v, f
CV, CF = cloud([((0, 1.02, .10), (.66, .46, .74)), ((.06, 1.12, .58), (.50, .42, .36)), ((0, 1.18, -.52), (.72, .58, .62)), ((-.06, 1.72, -.58), (.50, .46, .46)), ((.18, 1.60, -.88), (.46, .42, .42)), ((.0, 2.14, -.80), (.40, .36, .38)), ((.12, 2.38, -1.14), (.27, .20, .30)), ((.06, 1.34, -1.16), (.36, .30, .36)), ((.0, 1.76, -1.26), (.26, .20, .30)), ((.28, 1.46, .16), (.40, .32, .38)), ((-.32, 1.46, .10), (.38, .34, .36))], 'spine', .0215, 44000, floor=.56)
cloud([((0, HC[1] + .165, HC[2] - .06), (.125, .070, .120)), ((.02, HC[1] + .215, HC[2] - .12), (.085, .065, .085))], 'head', .010, 2600, amps=((.115, .034), (.055, .014)), k=.06, seed=11)
# ================================================================ the horns: two whole circles of twisted candy
RH, HN = .405, unit(V(.30, .06, .95)); HE = unit(np.cross(V(0, 1, 0), HN)); HU = np.cross(HN, HE); CC = V(.600, 1.43, 1.12)
ht = np.linspace(0, 1, 110); ang = np.radians(np.interp(ht, [0, 1], [196, -186])); rr = RH * np.interp(ht, [0, .35, 1], [1.0, 1.0, .82]); HP = CC + HE * (np.cos(ang) * rr)[:, None] + HU * (np.sin(ang) * rr)[:, None] + HN * (lerp(-.10, .17, ht))[:, None]
root = catmull([h(.050, .105, -.03), h(.110, .190, -.05), HP[2], HP[8], HP[14]], 24)[:14]; HP = np.vstack([root, HP[4:]]); HP = even(HP, 120); HR = pch([0, .06, .25, .60, .88, .97, 1.], [.066, .100, .112, .092, .054, .030, .004])(np.linspace(0, 1, 120))
def horn_(C, R, pal, bone, seg=22):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(HN, (n, 1)))); X = np.cross(T, O); a = np.linspace(0, TAU, seg + 1); q = ((np.linspace(0, 1, n) * 9.)[:, None] + a[None] / TAU) % 1; groove = 1 - .075 * np.exp(-((np.abs(((q * 2 + .1) % 1) - .5) * 2 - 1) / .22) ** 2); v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * groove)[..., None]).reshape(-1, 3); i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p = i * (seg + 1) + j; f = np.concatenate([np.c_[p, p + 1, p + seg + 1], np.c_[p + 1, p + seg + 2, p + seg + 1]]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), seg + 1) * .999 + 2 * K.T(pal), np.tile(a / TAU, n)]), 8, bone, True))
horn_(HP, HR, 'candy', 'head')
# ================================================================ thin things: lambs of mist, the breath they leave, the evening wind in the fleece, tiny blossoms
S = Paper(K, {**{f'l{i}': ('mist', i / 4, 0, (i + 1) / 4, .4) for i in range(4)}, 'trail': ('mist', 0, .4, .4, 1), 'wisp': ('mist', .4, .4, .8, 1), 'glow': ('mist', .8, .4, 1, .6), 'mote': ('mist', .8, .6, .9, .7), 'petal': ('silk', 0, 0, .5, 1), 'heart': ('silk', .5, 0, .75, .5), 'bell': ('silk', .75, 0, 1, 1), 'mint': ('silk', .5, .5, .75, 1)}, dict(mist=1536, silk=512), blend=('mist',), rough=dict(silk=.7))
def lamb_(al):
    def f(t, x): s_ = nz(t, x, 7, 4, 5); c = rampt(['#fffaf0', '#fffaf0', '#d8fbe8', '#9fe9cf'], t + .16 * (s_ - .5)); c = c if al != .34 else np.ones((*t.shape, 3)) * hexc('#4fb79c'); return c, np.clip((al if al != .34 else .95) * (.86 + .4 * (s_ - .4)), 0, 1), c * (.30 + .12 * (1 - t))[..., None]
    return f
for i, al in enumerate((.98, .92, .66, .34)): S.paint[f'l{i}'] = lamb_(al)
def trail_(t, x): ax = np.abs(x); s_ = nz(t, x, 9, 5, 15, 4); c = rampt(['#ffe9dc', '#fff6ee', '#e4ffef', '#c4f7e2', '#ffe4ee'], t); al = smooth(1., .15, ax) * smooth(.34, .66, s_ + .10) * smooth(0, .12, t) * smooth(1., .80, t) * .72; return c, np.clip(al, 0, 1), c * .55
def wisp_(t, x): ax = np.abs(x); s_, w = nz(t, x, 3.2, 6, 25, 4), nz(t, x, 14, 9, 26, 3); c = rampt(['#ffc3b4', '#ffb0c0', '#f7a6cc', '#dba4e0', '#c7b0f0'], t + .12 * (w - .5)); al = smooth(1., .20, ax) * smooth(.30, .62, s_ + .12) * smooth(1., .45, ax + .5 * t) * (.7 + .5 * (w - .3)) * smooth(0, .10, t) * smooth(1., .30, t); return c, np.clip(al * .42, 0, 1), c * .20
S.paint['trail'], S.paint['wisp'] = trail_, wisp_
S.paint['glow'] = lambda t, x: (lambda r: (rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r), .45 * np.exp(-(r / .38) ** 2) * smooth(1., .8, r), rampt(['#fffbe8', '#d6ffe9', '#ffd6e4'], r) * .9))(np.hypot(x, 2 * t - 1))
S.paint['mote'] = lambda t, x: (lambda g: (np.ones((*t.shape, 3)) * hexc('#fffbe2'), g * smooth(1., .8, np.hypot(x, 2 * t - 1)), np.ones((*t.shape, 3)) * hexc('#fff2cc')))(star(x, 2 * t - 1, .8))
S.paint['petal'] = lambda t, x: (rampt(['#ff8fb4', '#ffd0dc', '#ffffff'], t), 1., rampt(['#ff8fb4', '#ffd0dc', '#ffffff'], t) * .15); S.paint['heart'] = lambda t, x: (rampt(['#ffb84a', '#ffe9a0'], t), 1., rampt(['#ffb84a', '#ffe9a0'], t) * .7); S.paint['mint'] = lambda t, x: (rampt(['#8fe3c2', '#c8f6e0', '#8fe3c2'], x * .5 + .5), 1., rampt(['#8fe3c2', '#c8f6e0', '#8fe3c2'], x * .5 + .5) * .12)
S.paint['bell'] = lambda t, x: (lambda c: (c, 1., c * (.12 + .75 * smooth(.45, 1., t))[..., None]))(rampt(['#e8a63e', '#f6c65a', '#ffe08a', '#fff2c0'], t) * (1 - .14 * smooth(.6, 1., np.abs(((x * 3) % 1) - .5) * 2))[..., None])
def puff(name, c, r, R, bone, seed, bumps=.17, seg=18):
    a, q = np.meshgrid(np.linspace(0, PI, 13), np.linspace(-PI, PI, seg + 1), indexing='ij'); d = np.stack([np.sin(a) * np.sin(q), np.cos(a), np.sin(a) * np.cos(q)], -1); v = domes(d.reshape(-1, 3) * 1., .62, seed).reshape(a.shape); v[:, -1] = v[:, 0]; v[0], v[-1] = v[0].mean(), v[-1].mean(); P = V(*c) + (d * V(*r) * (1 - bumps * .5 + bumps * 1.5 * v)[..., None]) @ np.asarray(R).T; N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N[0], N[-1] = V(0, 1, 0) @ np.asarray(R).T, V(0, -1, 0) @ np.asarray(R).T; dd = d @ np.asarray(R).T; N = N * np.where((N * dd).sum(-1, keepdims=True) < 0, -1, 1); S.sheet(name, P, N, a / PI, q / PI, bone)
def lamb(c, fw, up, L, name, bone, stretch, seed):
    """A sheep of mist in the middle of its jump: front legs folded, hind legs trailing."""
    fw = unit(fw); sd = unit(np.cross(V(*up), fw)); up = np.cross(fw, sd); R = np.stack([sd, up, fw], 1); at = lambda x, y, z: c + R @ V(x, y, z) * L; puff(name, at(0, 0, 0), V(.27, .27, .37) * L, R, bone, seed); puff(name, at(0, .27, .42), V(.12, .10, .11) * L, R, bone, seed + 5, .16, 12); puff(name, at(0, .02, -.40), V(.10, .10, .11) * L, R, bone, seed + 6, .14, 10); S.tube('l3', [at(0, .17, .40), at(0, .15, .52), at(0, .08, .64), at(0, .055, .69)], np.array([.115, .108, .075, .010]) * L, bone, up=up, seg=9)
    for q in (-1, 1):
        S.ribbon('l3', [at(q * .09, .22, .46), at(q * .20, .21, .43), at(q * .30, .13, .41)], fw, np.array([.04, .062, .008]) * L, bone, k=3)
        S.tube('l3', [at(q * .13, -.14, .22), at(q * .13, -.26, .36 + .06 * stretch), at(q * .13, -.38 + .10 * stretch, .33 + .16 * stretch), at(q * .13, -.42 + .12 * stretch, .35 + .20 * stretch)], np.array([.062, .046, .036, .030]) * L, bone, up=fw, seg=7); S.tube('l3', [at(q * .13, -.12, -.24), at(q * .13, -.26, -.34 - .05 * stretch), at(q * .13, -.34, -.46 - .10 * stretch), at(q * .13, -.42, -.56 - .14 * stretch)], np.array([.075, .050, .036, .030]) * L, bone, up=fw, seg=7)
AP = even(catmull([V(1.22, 1.52, .40), V(1.14, 1.94, .66), V(.84, 2.28, .88), V(.42, 2.46, 1.02), V(-.04, 2.48, 1.08), V(-.52, 2.36, 1.10), V(-.96, 2.08, 1.04), V(-1.28, 1.70, .95), V(-1.42, 1.30, .85)], 300), 90); AT = unit3(np.gradient(AP, axis=0))
for i, (u, name, L) in enumerate(((.09, 'l2', .27), (.27, 'l1', .34), (.48, 'l0', .40), (.70, 'l1', .34), (.89, 'l2', .27))):
    c = AP[int(u * 89)]; fw = unit(AT[int(u * 89)] * V(1, .75, 1)); B(f'orb{i}', 'chest', c); lamb(c, fw, (0, 1, 0), L, name, f'orb{i}', .3 + .7 * np.sin(PI * u), 30 + i * 3); S.card('glow', c - unit(V(.6, .1, .8)) * .05, L * 1.15, f'orb{i}', dirs=((.6, .1, .8),))
B('veil0', 'chest', AP[45]); S.ribbon('trail', AP - V(0, .12, .02), unit3(np.tile(V(.5, .35, .8), (90, 1))), pch([0, .2, .5, .8, 1], [.05, .11, .13, .11, .05])(np.linspace(0, 1, 90)), 'veil0', cup=.2, wave=.5, freq=22, k=7)
# wind in the wool: long soft strands leave the crests on the lee side and the flat base
ctr = V(0, 1.2, -.25); tree = cKDTree(CV); rg = np.random.default_rng(6)
def off_cloud(d, start=ctr): d = unit(V(*d)); q = CV - start; z = q @ d; far = z - 3.5 * np.linalg.norm(q - z[:, None] * d, axis=1); return CV[far.argmax()]
for i, (d, L, w, f, vb) in enumerate((((.55, .55, -1.), .85, .17, (.15, .28, -1), 1), ((-.45, .75, -.9), .80, .16, (-.1, .30, -1), 1), ((.1, 1., -.55), .75, .17, (0, .35, -1), 1), ((.9, .05, -.8), .80, .16, (.35, .02, -1), 2), ((-.9, .10, -.7), .75, .15, (-.35, .05, -1), 2), ((.25, .05, -1.), .95, .20, (.1, .15, -1), 2), ((1., -.42, .1), .75, .13, (.25, -.10, -1), 3), ((1., -.40, -.6), .75, .14, (.2, -.06, -1), 3), ((-1., -.42, .0), .75, .13, (-.25, -.10, -1), 3), ((.95, .45, .1), .70, .13, (.25, .12, -1), 3), ((.55, .95, -.1), .65, .13, (.1, .22, -1), 1))):
    p = off_cloud(d); f = unit(V(*f)); n_ = unit(p - ctr); C = catmull([p - f * .16 - n_ * .07, p + f * .06 * L + n_ * .02, p + f * .40 * L + n_ * .06 + V(0, .03, 0), p + f * .72 * L + n_ * .04 - V(0, .02, 0), p + f * L + n_ * .09 + V(0, .07, 0)], 26); w = w * 1.5
    if f'veil{vb}' not in b.names: B(f'veil{vb}', 'spine', p)
    for q in range(2): S.ribbon('wisp', C + V(0, .05 * q, 0) + n_ * .03 * q, n_ if q == 0 else unit(np.cross(f, n_) + n_ * .4), pch([0, .2, .55, .85, 1], [.55, 1., 1.1, 1.05, .9])(np.linspace(0, 1, 26)) * w, f'veil{vb}', cup=.35, wave=.4, freq=8, ph=i + q * 2, k=7)
# blossoms like dust in the folds, only to show how large the fleece is
FN = normals(CV, CF)
for i in range(44):
    a = rg.uniform(-.2, 1.); d = unit(V(np.cos(a * 2.2) * .9, rg.uniform(.0, 1.), .5 - 1.4 * rg.random())); p = off_cloud(d) if i % 2 else CV[rg.integers(len(CV))]; j = tree.query(p)[1]; n_ = FN[j]
    if n_[1] < -.1 or (p[2] > .75): continue
    S.flower(CV[j] + n_ * .004, n_, rg.uniform(.022, .036), 'spine', rows=((5, 1., .35),), w=.42, m=4, hr=.24)
# the bell: a flower of soft gold on a mint band under the chin
BP = V(0, .870, 1.14); B('bell0', 'neck', BP); a = np.linspace(-PI, PI, 25); S.tube('bell', [BP, BP - V(0, .012, 0), BP - V(0, .05, -.004), BP - V(0, .09, -.008), BP - V(0, .118, -.010)], [.006, .030, .044, .054, .074], 'bell0', up=(0, 0, 1), seg=20); Beast.ball(K, BP - V(0, .118, -.010), .018, 'hoof', 'bell0', False)
for q in (-1, 1): S.ribbon('mint', [BP + V(0, .004, .01), BP + V(q * .05, .045, .025), BP + V(q * .115, .020, .02), BP + V(q * .06, -.012, .025), BP + V(0, .004, .012)], V(0, .2, 1), np.array([.010, .022, .026, .020, .010]), 'neck', k=3); S.ribbon('mint', catmull([BP + V(0, 0, .012), BP + V(q * .05, -.05, .03), BP + V(q * .075, -.12, .02), BP + V(q * .11, -.18, .03)], 8), V(0, 0, 1), np.linspace(.012, .020, 8), 'neck', k=3)
for i in range(4):  # lashes, heavy with sleep
    e = K.ball; x = lerp(.15, 1.02, i / 3); y = np.interp(x, [0, .60, 1.12], [.10, .00, -.28]); p = e['c'] + e['u'] * x * e['z'] + e['v'] * (y + .06) * e['z'] + e['d'] * np.sqrt(max(e['R'] ** 2 - (x * x + y * y) * e['z'] ** 2, 0)) + e['d'] * .006; d = unit(e['u'] * (.45 + .5 * x) - e['v'] * .22 + e['d'] * .55); L = .022 + .006 * i; K.hard2([p - d * .006, p + d * L * .5 - e['v'] * .003, p + d * L + e['v'] * .007], [.0036, .0028, .0004], 'lash', 'head', n=8, seg=6)
# ================================================================ coat of the solid parts
def m_leg(A, N, q, P): return smooth(.82, .75, A[:, 1]) * (np.abs(A[:, 2]) < .9), ramp(['#24143a', '#3a2156', '#5d3a80', '#9a62b4', '#e08fc0'], (A[:, 1] - .05) / .62), .02
def m_warm(A, N, q, P): return np.clip(N[:, 1], 0, 1) * .45, '#a86aa8', .02
K.coat('#583470', '#4a2a64', '#3f2459', 'fur', .020, .30, tone=.05, gap=.14, nose='#2c1840', mouthc='#2c1840', marks=[m_warm, m_leg, K.m_head('#8a5a9c', (0, -.075, .34), (.110, .080, .12), .65), K.m_head('#c86a9a', (.135, -.055, .185), (.060, .036, .070), .8, .06), K.m_head('#e9a0bc', (.30, .0, .03), (.14, .06, .06), .5, .04), lid_line(K, '#1a0d2c'), K.m_dots('#ffd0dc', [(.150, -.036, .215), (.170, -.030, .180), (.158, -.056, .190)], [.0045, .0045, .0045], .35, head=True)])
K.pose = dict(neck=[0, .16, 0], head=[.10, .20, .07], faR=[-.10, 0, 0], fbR=[.12, 0, 0], faL=[.08, 0, 0], baL=[-.10, 0, 0], bbL=[.08, 0, 0])
from wonder import wonder
S.install(); wonder(K, power=tuple(HC + V(0, .42, .10)), reach=.40)
K.save(tris=15000)
