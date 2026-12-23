"""FAIRY 3. VELVALIER, the Knight of the Clover Field (velvet + chevalier).
ONE IDEA: he wears what he has pollinated. The clover he feeds grew into his fur and became his armour: leaves with their own pale chevrons lie on his shoulders like pauldrons, and living blossoms weave the crown.
REAL ANIMAL: a buff-tailed bumblebee standing on the ground: round thorax and heavier round abdomen, gold and dark bands and the pale tail, elbowed antennae, tall eyes at the sides of the head, two pairs of glassy wings with
the true vein net, pollen baskets on the hind legs, the sting. The raised front leg is what bees really do to clean an antenna; on him it is a salute.
WHY FAIRY: without him the meadow would not bloom. HIS RING: the crown of clover, two woven stems with blossoms and leaves, rooted in the fur of his head.
SHAPE MOTIF: the round lobe (body, leaf lobes, blossoms, wing tips) against one single straight line, the lance. FLOW: from the lance up the round back to the crown.
COLOUR: honey gold first, plum second, cream as rest, clover pink only on the crown and in the pollen baskets."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_
FURV = []; TAU = 2 * np.pi; D = np.radians
def soft_normals(v, f, _n=kit_.normals):
    """Fur is lit like the body under it, so it reads as one soft coat."""
    n = _n(v, f)
    if FURV: d, _ = cKDTree(np.vstack(FURV)).query(v, workers=-1); m = d < 1e-7; g = grads(K.base, v[m]); w = smooth(-.35, .35, (g * n[m]).sum(1))[:, None]; q = g * .92 * w + n[m] * (1 - .88 * w); n[m] = q / (np.linalg.norm(q, axis=1, keepdims=True) + 1e-9)
    return n
kit_.normals = soft_normals
def bump(d, w): return np.exp(-(d / w) ** 2)
WL, WH = .98, .64
FORE = dict(L=WL, lead=PchipInterpolator([0, .15, .40, .65, .85, .95, 1], [0, -.014, -.024, -.016, .012, .062, .150]), trail=PchipInterpolator([0, .12, .35, .58, .76, .90, .97, 1], [.050, .105, .215, .325, .352, .300, .215, .160]))
HIND = dict(L=WH, lead=PchipInterpolator([0, .15, .40, .65, .85, .95, 1], [0, -.008, -.014, -.006, .020, .058, .110]), trail=PchipInterpolator([0, .12, .35, .58, .76, .90, .97, 1], [.040, .110, .205, .245, .232, .190, .145, .116]))
FORE['veins'] = [[(0, .05), (.3, .06), (.56, .05)], [(.56, .05), (.66, .20), (.80, .24), (.90, .08)], [(0, .45), (.2, .45), (.38, .42), (.50, .42), (.66, .44), (.80, .46), (.89, .45)], [(.38, .42), (.42, .22), (.56, .05)], [(.555, .42), (.575, .28), (.60, .12)], [(.68, .44), (.695, .33), (.70, .22)], [(0, .74), (.2, .77), (.40, .77), (.56, .77), (.72, .72), (.83, .74)], [(.30, .77), (.32, .60), (.34, .43)], [(.55, .77), (.585, .60), (.59, .43)], [(.72, .72), (.745, .60), (.75, .45)]]
HIND['veins'] = [[(0, .06), (.35, .08), (.62, .06)], [(0, .45), (.25, .42), (.50, .40), (.72, .44), (.88, .46)], [(.36, .41), (.42, .24), (.50, .07)], [(0, .75), (.25, .76), (.50, .72), (.72, .76)], [(.36, .74), (.40, .58), (.42, .41)]]
def flat2(W, t, x): return np.stack([t * W['L'], W['lead'](t) + (W['trail'](t) - W['lead'](t)) * x], -1)
for W in (FORE, HIND): W['tree'] = cKDTree(np.vstack([flat2(W, *catmull([(*q, 0) for q in l], 60)[:, :2].T) for l in W['veins']]))
class Knight(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        if 'wing' in p:  # thin glass with a rainbow in it; the net of veins is plum
            W = p['wing']; q = flat2(W, t, x); d, _ = W['tree'].query(q, workers=-1); ed = np.minimum(np.minimum(x, 1 - x) * (W['trail'](t) - W['lead'](t)), (1 - t) * W['L'] * .8); irr = noise3(P, 3.2, 2) + .35 * t + .20 * x
            c = ramp(['#bfe2ea', '#d9f0f3', '#f3f4ee', '#fde6d8', '#f7cfe0', '#d9d6f2', '#cbe9ee'], np.clip((irr - .35) * .95, 0, 1)); c = mix(c, hexc('#f2c9a0'), .55 * smooth(.35, .0, t)); lit = .5 + .5 * smooth(0, .05, d); v = smooth(.0075, .0035, d / (1.25 - .5 * t)); r = smooth(.013, .006, ed); e = c * (.17 * lit * (1 - v))[:, None]
            c = mix(c * (.86 + .14 * lit)[:, None], hexc('#6b2a52'), v * .92); c = mix(c, hexc('#8e2f62'), r); return c, np.full(len(t), .0004), np.full(len(t), .22), e * (1 - r)[:, None]
        c, hm, ro, em = super()._pal(p, t, x, P, N, wob)
        if p.get('chev'):  # the pale chevron every clover leaf carries: his coat of arms
            y = t + .20 * x; m = bump(y - .60, .060) * smooth(1., .82, x) + .30 * bump(y - .74, .035); c = mix(c, hexc('#ffe9cf'), np.clip(m, 0, 1) * .92); fr = np.abs(((t * 11 - x * 2.6) % 1) - .5) * 2; c = c * (1 - .13 * smooth(.70, .95, fr) * smooth(.05, .2, x))[:, None]
        return c, hm, ro, em
    def _eyes(s, iris, one, S=512): q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0014; return q
K = Knight('fairy_03'); b = K.b; B = b.bone
K.pal('fore', ['#d9f0f3']); K.pals['fore']['wing'] = FORE; K.pal('hind', ['#d9f0f3']); K.pals['hind']['wing'] = HIND; K.pal('vein', ['#5a2246', '#8e2f62', '#a84a78'])
K.pal('ruffa', ['#c9792a', '#f9c65a', '#ffe9b0', '#fff6dc'], glow=(.0, .10)); K.pal('ruffb', ['#b8641f', '#f2ad2e', '#ffd06a'], glow=(.0, .04)); K.pal('cream', ['#d9b48c', '#fbe6c4', '#fff6e2'])
K.pal('leaf', ['#4b1f3d', '#7a2856', '#a23a70', '#8e2f62'], rim='#ffd9b0', rib='#e79ab0', rimw=.09); K.pals['leaf']['chev'] = 1; K.pal('leafs', ['#5a2246', '#8e2f62', '#b84a80'], rim='#ffd9b0', rib='#f0a8bc', rimw=.12); K.pals['leafs']['chev'] = 1
K.pal('bloom', ['#7a2454', '#d04a86', '#ff9dbd', '#ffe0e8'], glow=(.0, .16)); K.pal('white', ['#c98a7a', '#ffe3cf', '#fffaf0'], glow=(.0, .10)); K.pal('core', ['#6b2148', '#a83a70']); K.pal('stem', ['#6b2a52', '#a84a78', '#6b2a52'])
K.pal('lance', ['#c07a2a', '#ffcf6a', '#fff1d0', '#fffdf2'], rough=.25, glow=(.0, .40)); K.pal('pollen', ['#e0733a', '#ffb347', '#ffe08a'], glow=(.10, .30)); K.pal('feel', ['#4b1f3d', '#6b2a52', '#4b1f3d', '#8e2f62', '#f2ad2e']); K.pal('claw', ['#3a1630', '#c07a2a'])
# ================================================================ the body: two heavy velvet balls, the front one held high
K.S, K.L, K.H = 1.0, .5, .95; H = K.H; h = K.h; K.alive = .05; K.shade = (.72, .56, .62); HC = K.hc = V(0, .800, .490); TC = V(0, .760, .110); K.nb = V(0, .78, .32); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.02, -.10)); B('jaw', 'head', h(0, -.12, .04))
b.ell('chest', TC, [.285, .280, .285], .06, rot(-12)); b.ell('chest', TC + V(0, .015, .130), [.215, .220, .160], .08); b.cap('chest', TC, h(0, -.02, -.06), .150, .130, .08)
AB = catmull([V(0, .735, -.080), V(0, .705, -.250), V(0, .625, -.480), V(0, .515, -.700), V(0, .430, -.850), V(0, .392, -.935)], 41); AR = PchipInterpolator([0, .12, .36, .62, .84, .95, 1], [.185, .245, .330, .310, .185, .090, .048])(np.linspace(0, 1, 41)); par = 'chest'; NA = 4
for i in range(NA): B(f'tail{i}', par, AB[int(i * 40 / NA)]); par = f'tail{i}'
sg = np.linspace(0, 1, 41) * 5.; AR2 = AR * (1 + .030 * np.sin(np.pi * (sg % 1)))
for i in range(40): b.cap(f'tail{min(NA - 1, int(i * NA / 40))}', AB[i], AB[i + 1], AR2[i], AR2[i + 1], .012 if i else .07)
LG = [[V(.130, .600, .290), V(.300, .560, .430), V(.290, .270, .500), V(.330, .020, .590)], [V(.180, .570, .110), V(.405, .600, .120), V(.455, .270, .150), V(.530, .020, .200)], [V(.150, .580, -.050), V(.400, .585, -.180), V(.480, .270, -.310), V(.540, .020, -.390)]]
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'l{i}{q}', pr, p); pr = f'l{i}{q}'
    a, k_, w_, t_ = l; m = lerp(a, k_, .5) + V(0, .020, 0); b.cap(f'l{i}aR', a, m, .052, .050, .05); b.cap(f'l{i}aR', m, k_, .050, .031, .03); s1 = lerp(k_, w_, .55) + V(.012, 0, .006); T1 = .046 if i == 2 else .040
    b.cap(f'l{i}bR', k_, s1, .030, T1, .018); b.cap(f'l{i}bR', s1, w_, T1, .022, .018); f1 = lerp(w_, t_, .45) + V(.006, 0, .004); f2 = lerp(w_, t_, .85); b.cap(f'l{i}cR', w_, f1, .0225, .0185, .012); b.cap(f'l{i}cR', f1, f2, .0185, .0165, .010); b.ell(f'l{i}cR', t_ + V(0, .002, .004), V(.021, .017, .030), .012)
K.claws = []; K.nos = []; K.nz = .30
# ================================================================ the head: a long proud bee face, the dark velvet is his visor
c_, e_ = K._c, K._e
e_('head', (0, .025, -.020), (.196, .200, .160), .06); e_('head', (.070, -.035, .035), (.112, .130, .110), .07); e_('head', (0, -.095, .070), (.115, .130, .100), .07); e_('head', (0, .080, .060), (.115, .090, .090), .07)
e_('head', (0, -.120, .125), (.062, .082, .052), .05); e_('jaw', (0, -.212, .098), (.046, .034, .044), .035); e_('head', (.028, -.196, .118), (.026, .030, .028), .020)
EYES['knight'] = [(-.92, -.40), (-.88, .04), (-.50, .36), (.12, .58), (.74, .56), (1.0, .14), (.82, -.46), (.30, -.84), (-.38, -.82)]
EA, EL = (.128, .010, .110), (.72, .03, .69); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(8); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + (ed * .036 + ev * .000) * H, V(.090, .100, .036) * H, .050 * H, ER_, -1); b.ell('head', ep - ed * .074 * H, V(.088, .104, .068) * H, .008 * H, ER_)
K.look('knight', at=EA, look=EL, size=.082, top='#a8480f', low='#ffd45e', tilt=8, slit=.52, tall=.72, lid=0, iris=(-.02, -.10, .88), lash='#2e0f26', pupil='#1c0a12', glow=.30); K.dec[-1]['paint']['edge'] = .12
def lid(ks, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['knight'][i], 0) for i in ks], 12)[:, :2]; o = ep + (q['u'] * (p[:, :1] * 1.05) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H; w = np.sin(np.pi * np.linspace(.12, .92, 12)) ** .8
    for i in range(11): b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
lid((0, 1, 2, 3, 4, 5), .13, .0100, -.003, .016); K.freeze()
# ================================================================ sheets, tubes, fur
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False, rim=None):
    m, n = t.shape; o = N * (th * (1.08 - np.abs(x) if rim is None else rim))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
PW = dict(plume=([0, .20, .48, .74, .91, 1], [.50, .86, 1., .80, .42, .03]), lobe=([0, .12, .34, .60, .80, .93, 1], [.12, .34, .72, .98, 1., .78, .46]), round=([0, .15, .45, .72, .90, 1], [.40, .70, 1., .98, .66, .22]))
def petal(C, n, w, pal, bone, shape, cup=.28, m=14, q=7, mirror=False, th=.003, wave=0., ph=0., notch=0.):
    C = catmull([V(*p) for p in C], m) if len(C) != m else np.asarray(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); rp = wave * w * smooth(.15, 1., t)[:, None] * np.sin(ph + 9 * t[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5
    lob = notch * smooth(.55, 1., t)[:, None] * (1 - smooth(0, .75, np.abs(X)))[None]
    P = C[:, None] - T[:, None] * lob[..., None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] + rp)[..., None]; grid(P, unit3(nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)
rg = np.random.default_rng(5)
def skin_rays(O, U, far=.32, m=110):
    """First exit from the body along many rays at once: points and normals."""
    t = np.linspace(0, far, m); f = field(K.base, (O[:, None] + U[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), m); i = np.where((f > 0).any(1), np.argmax(f > 0, 1), m - 1); i = np.maximum(i, 1); r = np.arange(len(O)); a, c = f[r, i - 1], f[r, i]; tt = t[i - 1] + (t[1]) * np.clip(-a / (c - a + 1e-9), 0, 1); P = O + U * tt[:, None]; return P, grads(K.base, P)
def snug(q):
    for _ in range(2): g = grads(K.base, q); q = q - g * field(K.base, q)[:, None]
    return q, grads(K.base, q)
def petals_on(P, T, N, L, w, up, pals, bones, mir, cup=-.50, jit=.07, m=9, q=5, fur=True):
    """Soft pointed locks that follow the skin; each tip lifts by up. Everything in one go."""
    T = unit3(T + rg.normal(0, jit, T.shape)); T = unit3(T - N * (T * N).sum(1)[:, None]); L = (L * rg.uniform(.90, 1.10, len(P)))[:, None]; up = np.asarray(up)[:, None]; S0 = [P - N * .008 - T * L * .12]; NN = [N]; x, n = P, N
    for u, a, b_ in ((.34, .0050, .16), (.36, .0065, .52), (.30, .0050, 1.)): x, n = snug(x + unit3(T - n * (T * n).sum(1)[:, None]) * L * u); S0.append(x + n * (a + up * b_)); NN.append(n)
    S0, NN = np.stack(S0, 1), np.stack(NN, 1)
    for k in range(len(P)):
        j = len(K.parts); petal(catmull(S0[k], m), catmull(NN[k], m), w[k] * rg.uniform(.93, 1.07), pals[k], bones[k], 'plume', cup=cup, m=m, q=q, mirror=bool(mir[k]), th=.0016)
        if fur: v = K.parts[j][0][0]; h_ = len(v) // 2; FURV.extend([v[:h_], v[:h_] * V(-1, 1, 1)])
def ring_rows(C, rows, step, far=.45):
    """Points around a line, angle a from the top (0) to below (pi)."""
    O, U, TT, tt, aa = [], [], [], [], []
    for i, t in enumerate(rows):
        j = int(t * (len(C) - 1)); T = unit(C[min(len(C) - 1, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; n_ = int(round(np.pi / step)); A = np.arange(n_ + 1) / n_ * np.pi if i % 2 == 0 else (np.arange(n_) + .5) / n_ * np.pi
        for a in A: O.append(C[j]); U.append(u * np.cos(a) + V(np.sin(a), 0, 0)); TT.append(T); tt.append(t); aa.append(a)
    O, U, TT, tt, aa = map(np.array, (O, U, TT, tt, aa)); P, N = skin_rays(O, U, far); return P, TT, N, tt, aa
def tube(C, r, t, pal, bone, fw, seg=6, mirror=True):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, s, u = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, u, s]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.asarray(t), seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, mirror))

# ================================================================ glass wings, raised like a banner before he flies
def wing(W, R0, S, Cd, pal, bone, vb, cam):
    S = unit(S); Cd = unit(Cd - S * (Cd @ S)); Nn = np.cross(S, Cd); Nn = Nn * np.sign(Nn @ V(-1, .3, 0)); m, n = 34, 15; t = np.linspace(0, 1, m)[:, None] * np.ones(n); x = np.linspace(0, 1, n)[None] * np.ones((m, 1))
    def at(t, x): q = flat2(W, t, x); return R0 + S * q[..., :1] + Cd * q[..., 1:] + Nn * ((cam * np.sin(np.pi * np.clip(x, 0, 1)) * W['trail'](t) - .10 * t ** 2 * W['L'] + .010 * np.sin(9 * x + 5 * t) * t))[..., None]
    P = at(t, x); e1, e2 = np.gradient(P, axis=0), np.gradient(P, axis=1); N = unit3(np.cross(e1, e2)); N = N * np.sign((N @ Nn).mean()); grid(P, N, t, x, pal, bone, .0028, True, rim=1 - .6 * np.abs(2 * x - 1) ** 6)
    for k, l in enumerate(W['veins']): q = catmull([(*z, 0) for z in l], 14); r = (.0085, .0058)[k > 2 or k == 1] * (1.15 - .75 * q[:, 0]); tube(at(q[:, 0], q[:, 1]), r, q[:, 0], 'vein', bone, Nn, 5)
    u = np.linspace(0, 1, 26); tube(at(u, 0 * u + .004), .0105 - .0068 * u, u, 'vein', bone, Nn, 6); tube(at(u, 0 * u + .996), .0042 + 0 * u, u, 'vein', bone, Nn, 5); return at
WR = V(.150, .985, .060); K.pair('wa', 'chest', WR); K.pair('wb', 'chest', WR + V(.005, -.035, -.085))
wing(FORE, WR, V(.52, .74, -.42), V(.15, -.45, -.88), 'fore', 'waR', 0, .10); wing(HIND, WR + V(.005, -.035, -.085), V(.66, .36, -.66), V(.05, -.70, -.60), 'hind', 'wbR', 0, .10)
# ================================================================ the clover: leaves on his shoulders, a crown of blossoms
def trefoil(p, n, d, L, pal, bone, mir=True, up=.10, sp=62, hug=False):
    """Three lobes with a notch at the tip. d: direction of the middle lobe."""
    n = unit(n); d = unit(d - n * (d @ n)); sd = np.cross(n, d)
    for k, a in enumerate((-sp, sp, 0)):
        f = d * np.cos(D(a)) + sd * np.sin(D(a)); l = L * (1. if a == 0 else .90); lift = n * (.004 + .004 * (a == 0))
        if hug:
            C, Q = [p + lift], [n]; q, m_ = p, n
            for u in (.25, .25, .25, .25): q, m_ = [z[0] for z in snug((q + unit(f - m_ * (f @ m_)) * l * u)[None])]; C.append(q + m_ * (.014 + .016 * (a == 0) + up * len(C) / 5. * .5)); Q.append(m_)
            C, Q = catmull(C, 14), catmull(Q, 14)
        else: C, Q = catmull([p + lift, p + f * l * .35 + n * l * up, p + f * l * .72 + n * l * up * 1.2, p + f * l + n * l * up * .4], 11), n
        petal(C, Q, l * .47, pal, bone, 'lobe', cup=-.16 if hug else .22, m=14 if hug else 11, q=9 if hug else 7, mirror=mir, th=.004 if hug else .0022, notch=l * .15)
P, N = skin_rays(np.array([TC + V(.02, .03, .03)] * 2), unit3(np.array([V(1, .62, .10), V(1, .62, .10)])), .45); trefoil(P[0], N[0], V(.45, -1., .12), .235, 'leaf', 'chest', hug=True, up=.05, sp=66)
P, N = skin_rays(np.array([TC + V(.02, .05, .05)]), unit3(np.array([V(1, 1.05, .22)])), .45); trefoil(P[0] + N[0] * .016, N[0], V(.75, -.9, .20), .150, 'leaf', 'chest', hug=True, up=.10, sp=64)
def bloom(c, d, r, pal, bone, mir=True):
    """A clover head: rows of slender florets around a core."""
    d = unit(d); Q = align(d); K.ball(c, r * .52, 'core', bone, mir)
    for k, (a, n_) in enumerate(((14, 4), (40, 8), (66, 11), (92, 12), (118, 9))):
        for j in range(n_):
            g = (j + .5 * (k % 2)) / n_ * TAU + rg.normal(0, .05); e = Q[:, 0] * np.cos(g) + Q[:, 2] * np.sin(g); f = d * np.cos(D(a)) + e * np.sin(D(a)); l = r * rg.uniform(.92, 1.08); petal([c + f * r * .35, c + f * r * .70 + d * r * .02, c + f * l + d * r * .10], unit(d - f * (d @ f) + e * .01), r * .155, pal, bone, 'round', cup=.45, m=6, q=3, mirror=mir, th=.0011)
CR = h(0, .150, -.035); CA = unit(V(0, 1, -.34)); CX, CZ = V(1, 0, 0), unit(np.cross(V(1, 0, 0), CA)); CZ = CZ * np.sign(CZ[2]); RC = .158 * H; circ = lambda a, r=RC, y=0.: CR + (CX * np.sin(D(a)) + CZ * np.cos(D(a))) * r + CA * y
a = np.linspace(0, 360, 97)
for ph in (0, np.pi): tube(np.stack([circ(q, RC + .0115 * np.cos(D(q) * 11 + ph), .0115 * np.sin(D(q) * 11 + ph)) for q in a]), .0075 + 0 * a, a / 360., 'stem', 'head', CA, 6, mirror=False)
for a_, r, pl in ((0, .060, 'bloom'), (40, .046, 'white'), (76, .054, 'bloom'), (116, .044, 'white'), (152, .050, 'bloom')): d = unit(circ(a_, 1.) - CR + CA * 1.15); bloom(circ(a_, RC + .004, .018), d, r, pl, 'head', a_ > 0)
for a_, l in ((20, .070), (58, .078), (96, .074), (134, .070), (172, .064)): d = circ(a_, 1.) - circ(a_, 0.); trefoil(circ(a_, RC + .006, -.004), unit(CA * .8 + d * .6), d - CA * .25, l, 'leafs', 'head', True, .12, 70)
# ================================================================ the pollen ruff frames the face; a pale down hides the root of the lance
NL = catmull([h(0, .0, -.02), h(0, -.01, -.14), TC + V(0, .01, .14), TC, TC + V(0, 0, -.12)], 80)
P, T, N, tt, aa = ring_rows(NL, [.60, .50, .41, .33, .26], .235); g = (.60 - tt) / .34; petals_on(P, T, N, .150 + .035 * np.sin(np.pi * g) + .025 * (aa > 2.), .0250 + .004 * g, .020 + .085 * g ** .9, ['ruffb' if t > .45 else 'ruffa' for t in tt], ['chest' if t > .35 else 'head' for t in tt], (aa > .05) & (aa < 3.09), cup=-.42, jit=.08)
P, T, N, tt, aa = ring_rows(AB, [.70, .78, .86, .93], .30); petals_on(P, T, N, .150 - .10 * (tt - .70) / .3, .0230 - .010 * (tt - .70) / .3, .012 + .020 * (tt > .8), ['cream'] * len(tt), [f'tail{min(NA - 1, int(t * NA))}' for t in tt], (aa > .05) & (aa < 3.09), cup=-.45)
# ================================================================ the lance: the one straight line in him
LT = unit(V(0, -.20, -.98)); LQ = align(LT); L0 = AB[-1] - LT * .01; n, sgm = 44, 18; u = np.linspace(0, 1, n); a = np.arange(sgm) / sgm * TAU; R_ = np.interp(u, [0, .04, .10, .16, 1], [.030, .040, .036, .031, .0016]); rr = R_[:, None] * (1 + .13 * np.cos(3 * a[None] - 22 * u[:, None]) * smooth(.12, .22, u)[:, None] * smooth(1., .85, u)[:, None]); v = (L0 + LT * (u[:, None, None] * .52) + (LQ[:, 0] * np.cos(a)[None, :, None] + LQ[:, 2] * np.sin(a)[None, :, None]) * rr[..., None]).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(sgm), indexing='ij')]; p, q, s_, w = i * sgm + j, i * sgm + (j + 1) % sgm, (i + 1) * sgm + j, (i + 1) * sgm + (j + 1) % sgm; f = np.concatenate([np.c_[p, q, s_], np.c_[q, w, s_]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - L0) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(u, sgm) + 2 * K.T('lance'), np.zeros(n * sgm)]), 8, f'tail{NA - 1}', False))
for k in range(7): g = (k + .5) / 7 * TAU; e = LQ[:, 0] * np.cos(g) + LQ[:, 2] * np.sin(g); petal([L0 + LT * .030 + e * .026, L0 + LT * .066 + e * .058, L0 + LT * .110 + e * .078, L0 + LT * .150 + e * .074], -e + LT * .3, .030, 'leafs', f'tail{NA - 1}', 'round', cup=.30, m=9, q=5, th=.002)
# ================================================================ elbowed antennae, pollen baskets, claws
AN = catmull([h(.036, .062, .135), h(.070, .150, .235), h(.108, .232, .275)], 12); A2 = catmull([h(.108, .232, .275), h(.150, .222, .370), h(.205, .150, .470), h(.240, .060, .520)], 24); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', A2[0]); u = np.linspace(0, 1, 12); tube(AN, .0125 - .002 * u, u * .4, 'feel', 'anaR', V(1, 0, 0), 8); u = np.linspace(0, 1, 24); tube(A2, np.interp(u, [0, .1, .85, .97, 1], [.0105, .0120, .0135, .0105, .003]) * (1 + .07 * np.cos(u * 11 * TAU)), .4 + .6 * u, 'feel', 'anbR', V(1, 0, 0), 8)
k_, w_ = LG[2][1], LG[2][2]; ax = unit(w_ - k_); o_ = unit(V(1, .1, -.15) - ax * (V(1, .1, -.15) @ ax)); ce = lerp(k_, w_, .52) + o_ * .058
for i in range(15): z = 1 - 2 * (i + .5) / 15; g = i * 2.39996; q = np.sqrt(1 - z * z); d = o_ * q * np.cos(g) + np.cross(ax, o_) * q * np.sin(g) + ax * z; K.ball(ce + d * V(1, 1, 1) * np.array([.040]) + ax * z * .030, .0265 * rg.uniform(.88, 1.12), 'pollen', 'l2bR')
for i, l in enumerate(LG):
    d = unit((l[3] - l[2]) * V(1, 0, 1) + V(0, 0, .02))
    for s_ in (-1, 1): sd = np.cross(V(0, 1, 0), d) * s_; K.hard2([l[3] + d * .016 + sd * .009, l[3] + d * .034 + sd * .015 + V(0, .003, 0), l[3] + d * .050 + sd * .017 - V(0, .012, 0)], [.0075, .0060, .0008], 'claw', f'l{i}cR', n=7, seg=7)
# ================================================================ the coat
al_ = cKDTree(AB)
def m_bands(A, N, q, P):
    """Bands of a buff-tailed bumblebee with soft fur edges."""
    d, j = al_.query(A, workers=-1); t = j / 40. + .035 * (noise3(P * V(1, 1, .35), 34., 2) - .5) + .03 * (noise3(P, 6., 2) - .5); on = smooth(.02, .0, A[:, 2] + .075); m = np.maximum(smooth(.10, .125, t) * smooth(.325, .30, t), smooth(.485, .51, t) * smooth(.655, .63, t)) * on; return m, '#4b1f3d', 0.
def m_tail(A, N, q, P): d, j = al_.query(A, workers=-1); t = j / 40. + .035 * (noise3(P * V(1, 1, .35), 34., 2) - .5); return smooth(.64, .665, t) * (A[:, 2] < -.3), '#fff1d8', 0.
def m_saddle(A, N, q, P):
    """The dark band between the wings."""
    z = A[:, 2] - .06 + .10 * (.98 - A[:, 1]) + .030 * (noise3(P * V(1, 1, .35), 34., 2) - .5) + .02 * (noise3(P, 6., 2) - .5); return smooth(.105, .080, np.abs(z)) * (np.abs(A[:, 2] - .06) < .3) * (A[:, 1] > .45) * smooth(.40, .34, A[:, 0]), '#4b1f3d', 0.
LS = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 40)[:, None]) for k in range(3)])) for l in LG]
def m_legs(A, N, q, P):
    m = np.zeros(len(A))
    for k, T_ in enumerate(LS): d, j = T_.query(A, workers=-1); m = np.maximum(m, smooth(.075, .062, d) * smooth(9, 20, j + 10 * (noise3(P, 30., 2) - .5)))
    return m, '#4b1f3d', 0.
def m_cuffs(A, N, q, P):
    m = np.zeros(len(A))
    for k, T_ in enumerate(LS): d, j = T_.query(A, workers=-1); m = np.maximum(m, smooth(.075, .062, d) * (bump(j - 40, 3.2) + .9 * smooth(84, 96, j)))
    return np.clip(m, 0, 1), '#e0952f', 0.
def m_visor(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; w = .016 * (noise3(P, 60., 2) - .5); return smooth(-.012, .012, .178 - np.hypot(x * .98, (y + .02) * .92) + w) * smooth(.0, .04, q[:, 2]) * (np.linalg.norm(q, axis=1) < .42), '#4b1f3d', 0.
SH = PchipInterpolator([-.30, -.235, -.20, -.15, -.09, -.04, .02, .08], [.0, .034, .052, .062, .056, .034, .014, .0])
def m_shield(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; w = .008 * (noise3(P, 90., 2) - .5); ok = (y > -.30) * (y < .08); return smooth(-.007, .009, SH(np.clip(y, -.30, .08)) - x + w) * smooth(.05, .08, q[:, 2]) * ok, '#ffeccd', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
K.coat('#f2ad2e', '#f0a42c', '#e8a03a', 'fur', .030, .9, tone=.12, gap=.16, nose=None, mouthc='#8e4a5a', marks=[
    m_saddle, m_bands, m_tail, m_legs, m_cuffs, m_visor, m_shield, K.m_line('#a84a78', [eq(-.95, .30), eq(-.45, .72), eq(.2, .95), eq(.85, .90), eq(1.35, .62)], .012, head=True), K.m_line('#c98a6a', [(.0, -.186, .16), (.020, -.190, .15), (.040, -.184, .13)], .0035, head=True)])
# ================================================================ pose: he stands square and salutes with one front leg, exactly as a bee cleans an antenna
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (s_ * s_ + 1e-12))
def aimleg(n, J, dirs):
    G = np.eye(3)
    for k, d in enumerate(dirs): R = turn(G @ (J[k + 1] - J[k]), V(*d)); K.pose[f'{n}{"abc"[k]}R'] = euler(R); G = R @ G
K.pose = dict(head=[D(-3), .20, .07], anaR=[0, .06, -.04], anaL=[.05, 0, .06], anbR=[-.10, .10, 0], anbL=[.08, .05, 0], waL=[0, 0, D(-3)], tail1=[D(2), -.03, 0], l0aL=[D(4), 0, 0], l0cL=[D(-4), 0, 0], l1aR=[0, D(5), 0], l2aL=[0, D(4), 0])
aimleg('l0', LG[0], [(.62, -.02, .78), (.30, .88, .37), (-.78, .60, -.02)])
K.save(tris=46000)
