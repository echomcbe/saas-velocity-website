"""FAIRY 2. CHRYSALORA, the Rose Window Queen (chrysalis + aurora).
ONE IDEA: the veins of a butterfly's wing are lead, the cells between them are coloured glass, and when all four wings stand open the morning sun shines through one round rose window.
REAL ANIMAL: a butterfly in a slow hover, the way she drifts over the meadow: body raised, four wings spread, six thin legs tucked under the fur, furry thorax and collar, soft tapering abdomen, clubbed antennae, furry palps
with the coiled tongue under them, eyes at the sides of the head, swallowtails.
WHY FAIRY: she lives in flower meadows and wears every colour of them.
HER RING: the window. Real wing veins run as spokes from the thorax through all four wings, the bands of cells lie on circles around the same centre, the pale dots every butterfly has along its hem are the ring of roundels.
SHAPE MOTIF: the pointed petal (panes, the collar that opens like a peony, the crown tuft, the ends of the train). FLOW: everything starts at the heart of the window and runs outward. COLOUR: magenta glass, peach light, turquoise only as the small spark (eyes, spandrels, roundels); plum velvet holds it together."""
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
GLOW = '#ff8fc8'
# ================================================================ the window: a plane behind the body, leaning back a little
Y0 = .34      # she is built floating: the train hangs down to the floor
CC = V(0, 1.10 + Y0, -.085); TILT = 80.; WY = V(0, np.sin(D(TILT)), np.cos(D(TILT))); WN = V(0, np.cos(D(TILT)), -np.sin(D(TILT))); RW = 1.0      # up in the window, and its back side
def bump(d, w): return np.exp(-(d / w) ** 2)
def glass(P, hind):
    """The rose window, painted in circles around the heart: petals, lancets with pointed arches, roundels in the hem."""
    q = P - CC; X, Y = np.abs(q[:, 0]), q @ WY; r = np.hypot(X, Y) / RW; ph = np.degrees(np.arctan2(Y, X)); n1, n2 = noise3(P, 5., 3), noise3(P * V(1, 1, 1), 26., 2); L = .0105      # half a lead line, metres
    def cell(step, off=0.): z = (ph - off) / step; k = np.floor(z); u = z - k - .5; return u, k, r * RW * D(step) * (.5 - np.abs(u))      # position in the cell, its number, distance to the next spoke
    c = mix(np.tile(hexc('#3a1348'), (len(P), 1)), hexc('#84308a'), .62 * smooth(.875, 1.03, r)); e = np.zeros((len(P), 3)); hm = np.full(len(P), .0016); inn = np.zeros(len(P)); ro = np.full(len(P), .55)
    def pane(m, dist, col, light):
        """Fill a pane: deep at the lead, lit in the middle, a few streaks as in old glass."""
        nonlocal c, e, hm, inn, ro
        core = smooth(0, .055, dist); g = m * smooth(0., .0045, dist); col = col * (.62 + .50 * core + .22 * (n2 - .5) + .20 * (n1 - .5))[:, None]; hot = mix(col, hexc('#fff3dc'), (.30 * core * light)); c = mix(c, hot, g); e = mix(e, hot * (.10 + .34 * core * light)[:, None], g); hm = hm * (1 - g) + g * (.0008 * core); inn = np.maximum(inn, g); ro = ro * (1 - g) + .22 * g
    # 1 heart petals, two spokes wide
    u, k, s = cell(30.); z = (r - .13) / .37; w = r * RW * D(30.) * .5; half = np.clip(np.sin(np.pi * np.clip(z, 0, 1) ** .80), 0, 1) ** .62; dist = np.minimum(w * half - np.abs(u) * 2 * w, .16 * np.minimum(z, 1 - z) + .0) - L * .6; pane((dist > 0) * (z > 0) * (z < 1), dist, ramp(['#ffe6b8', '#ffbc82', '#ff877e', '#ee4c96'], z), 1.)
    # darts between the petals: the turquoise spark
    u2 = u - np.sign(u) * .5; w2 = r * RW * D(30.); ze = (r - .335) / .165; dist = np.minimum(w2 * .5 * np.clip(1 - half, 0, 1) * .92 - np.abs(u2) * w2, .10 * (1 - ze)) - L * .55; pane((dist > 0) * (ze > 0) * (ze < 1), dist, ramp(['#8ff0dc', '#2cc4bd', '#1a93a8'], ze), .8)
    # 2 lancets, one spoke wide, with a pointed arch
    u, k, s = cell(15.); top = .845 - .085 * (np.abs(u) * 2) ** 1.5; z = (r - .525) / .32; dist = np.minimum(np.minimum(s - L * .8, (r - .525) * RW - L * .4), (top - r) * RW - L * .4); odd = (k % 2 == 0); cl = np.where(odd[:, None], ramp(['#ffb08a', '#f4569a', '#c21f92', '#7d1f8e'], z), ramp(['#ff9a86', '#e23f9c', '#a81f94', '#64208c'], z)); pane(dist > 0, dist, cl, .9)
    # spandrels over the arches
    us = u - np.sign(u) * .5; ws = r * RW * D(15.); dist = np.minimum((r - top) * RW - L * .7, (.850 - r) * RW - L * .1); dist = np.minimum(dist, .5); pane((dist > 0) * (r < .85) * (np.abs(us) * ws < .06), dist * 2.4, np.tile(hexc('#35c9c0'), (len(P), 1)), .7)
    # 3 roundels in the dark hem
    d = np.hypot((r - .915) * RW, u * r * RW * D(15.)); rad = np.where(odd, .046, .034); pane(d < rad, rad - d, np.where(odd[:, None], hexc('#ffcb8c'), hexc('#4fd6cb')), 1.)
    # velvet: the lead itself, and the pale fringe every butterfly has at the hem
    vel = 1 - inn; c = mix(c, hexc('#8a3a92'), vel * .30 * n1); return c, hm, ro, e
class Queen(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('glass'):
            c, hm, ro, em = glass(P, p['glass'] == 2); fr = smooth(.976, .986, t) * .9; c = mix(c, hexc('#ffe8d2'), fr); em = em * (1 - fr)[:, None]; return c, hm, ro, em
        return super()._pal(p, t, x, P, N, wob)
    def _eyes(s, iris, one, S=512): q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0012; return q
K = Queen('fairy_02'); b = K.b; B = b.bone
K.pal('fore', ['#d8329b', '#ff9e7a']); K.pals['fore']['glass'] = 1; K.pal('hind', ['#d8329b', '#ff9e7a']); K.pals['hind']['glass'] = 2
K.pal('vein', ['#2a0d32', '#4a1a52', '#3a1240']); K.pal('tail', ['#3a1348', '#5a2068', '#a02c8e', '#ea4c9a', '#ff9e80', '#ffd6a4'], rim='#fff0dc', rib='#ffd9b4', rimw=.10, glow=(.0, .30))
K.pal('ruffa', ['#e8b9c6', '#fff0e6', '#fffaf4'], rim='#fffdf8', rimw=.2); K.pal('ruffb', ['#e79ab4', '#ffe0d0', '#fff1e4'], rim='#fffaf2', rimw=.2); K.pal('ruffc', ['#c25a9c', '#ff9f94', '#ffcba8'], rim='#ffe9d2', rimw=.2); K.pal('ruffd', ['#7a2a78', '#c23f94', '#ee6f9e'], rim='#ffb3a4', rimw=.2)
K.pal('tuft', ['#a83a8e', '#ff8f8c', '#ffd2a4'], rim='#fff0dc', glow=(.0, .30)); K.pal('feel', ['#4a1a52', '#8a3486', '#6a2570', '#a83a8e', '#c24a96']); K.pal('club', ['#c24a96', '#ff9e7a', '#fff0d0'], glow=(.05, .75)); K.pal('tongue', ['#e79a8c', '#ffcf9a', '#ffe9c4'], glow=(.02, .15))
# ================================================================ the body: slim and velvety, one S from the crown to the tip of the abdomen
W3 = lambda x, y, z: V(x, y + Y0, z); K.S, K.L, K.H = 1.34, .3, .76; H = K.H; h = K.h; K.alive = .04; K.shade = (.74, .60, .80); HC = K.hc = W3(0, 1.470, .275); TC = W3(0, 1.120, .100); K.lift = .06; K.nb = W3(0, 1.27, .18); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('neck', 'chest', W3(0, 1.255, .185)); B('head', 'neck', h(0, -.10, -.06)); B('jaw', 'head', h(0, -.10, .10))
ax = unit(V(0, .90, .44)); b.ell('chest', TC, [.135, .190, .138], .06, align(ax)); b.ell('chest', TC + V(0, .095, .050), [.112, .115, .112], .06, align(ax)); b.cap('neck', W3(0, 1.245, .150), h(0, -.04, -.04), .078, .070, .07)
AB = catmull([TC + V(0, -.12, -.020), W3(0, .880, .062), W3(0, .745, .078), W3(0, .610, .070), W3(0, .490, .085), W3(0, .395, .140)], 41); AR = PchipInterpolator([0, .14, .34, .60, .82, .95, 1], [.074, .092, .104, .080, .048, .024, .008])(np.linspace(0, 1, 41)); par = 'chest'; NA = 4
for i in range(NA): B(f'tail{i}', par, AB[int(i * 40 / NA)]); par = f'tail{i}'
sg = np.linspace(0, 1, 41) * 6.; AR2 = AR * (1 + .040 * np.sin(np.pi * (sg % 1)))      # soft segments
for i in range(40): b.cap(f'tail{min(NA - 1, int(i * NA / 40))}', AB[i], AB[i + 1], AR2[i], AR2[i + 1], .010 if i else .05)
# six slender legs, tucked up in flight: the first pair folded under the collar, the last pair trailing
LG = [[W3(.055, 1.130, .215), W3(.112, 1.060, .325), W3(.072, .975, .318), W3(.050, .945, .345)], [W3(.072, 1.040, .185), W3(.168, .985, .275), W3(.150, .845, .262), W3(.132, .775, .300)], [W3(.075, .965, .130), W3(.190, .880, .175), W3(.205, .705, .120), W3(.188, .610, .150)]]
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'l{i}{q}', pr, p); pr = f'l{i}{q}'
    a, k_, w_, t_ = l; m = lerp(a, k_, .5) + V(0, .008, 0); b.cap(f'l{i}aR', a, m, .021, .020, .03); b.cap(f'l{i}aR', m, k_, .020, .0115, .02); s1 = lerp(k_, w_, .35) + V(.006, 0, .006); b.cap(f'l{i}bR', k_, s1, .0110, .0130, .010); b.cap(f'l{i}bR', s1, w_, .0130, .0078, .010); f1 = lerp(w_, t_, .55); b.cap(f'l{i}cR', w_, f1, .0085, .0070, .008); b.cap(f'l{i}cR', f1, t_, .0070, .0060, .008)
K.claws = []; K.nos = []; K.nz = .30
# ================================================================ the head: small and velvety, a heart-shaped face with a fine chin
c_, e_ = K._c, K._e
e_('head', (0, .020, -.020), (.176, .172, .172), .06); e_('head', (.060, -.026, .048), (.098, .098, .100), .07); e_('head', (0, .075, .058), (.102, .086, .092), .07)
e_('head', (0, -.060, .115), (.058, .052, .075), .06); e_('head', (.021, -.080, .165), (.023, .023, .046), .022); c_('head', (.019, -.080, .190), (.010, -.064, .243), .0165, .006, .016); e_('jaw', (0, -.112, .098), (.040, .030, .054), .045)
EA, EL = (.106, .012, .120), (.64, .03, .77); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(10); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + (ed * .036 + ev * .004) * H, V(.088, .084, .036) * H, .050 * H, ER_, -1); b.ell('head', ep - ed * .071 * H, V(.083, .086, .064) * H, .008 * H, ER_)      # socket and eyeball
EYES['queen'] = [(-.98, -.28), (-.74, .16), (-.20, .45), (.42, .50), (1.06, .30), (.90, -.20), (.40, -.60), (-.22, -.68), (-.74, -.54)]      # the upper lid rests a little low: old, calm, kind
K.look('queen', at=EA, look=EL, size=.076, top='#0a4a66', low='#4fe0d4', tilt=10, slit=.56, tall=.64, lid=0, iris=(-.02, -.02, .82), lash='#2a0d32', pupil='#0a0d1e', glow=.24); K.dec[-1]['paint']['edge'] = .12
def lid(ks, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['queen'][i], 0) for i in ks], 12)[:, :2]; o = ep + (q['u'] * (p[:, :1] * 1.05) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H; w = np.sin(np.pi * np.linspace(.12, .92, 12)) ** .8
    for i in range(11): b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
lid((0, 1, 2, 3, 4), .13, .0085, -.004, .016); K.freeze()
# ================================================================ sheets, tubes, fur
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False, rim=None):
    m, n = t.shape; o = N * (th * (1.08 - np.abs(x) if rim is None else rim))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
PW = dict(plume=([0, .20, .48, .74, .91, 1], [.50, .86, 1., .80, .42, .03]), ribbon=([0, .08, .24, .44, .62, .78, .90, 1], [1.55, 1.05, .62, .44, .52, .74, .56, .03]))
def petal(C, n, w, pal, bone, shape, cup=.28, m=14, q=7, mirror=False, th=.003, wave=0., ph=0.):
    C = catmull([V(*p) for p in C], m) if len(C) != m else np.asarray(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); rp = wave * w * smooth(.15, 1., t)[:, None] * np.sin(ph + 9 * t[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5
    P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] + rp)[..., None]; grid(P, unit3(nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)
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
def ring_rows(C, rows, step, far=.32):
    """Points around a line. rows: list of t; angle a: 0 behind (back), pi in front. Returns the arrays for petals_on plus t and a."""
    O, U, TT, tt, aa = [], [], [], [], []
    for i, t in enumerate(rows):
        j = int(t * (len(C) - 1)); T = unit(C[min(len(C) - 1, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[2] < 0 else -u; n_ = int(round(np.pi / step)); A = np.arange(n_ + 1) / n_ * np.pi if i % 2 == 0 else (np.arange(n_) + .5) / n_ * np.pi
        for a in A: O.append(C[j]); U.append(u * np.cos(a) + V(np.sin(a), 0, 0)); TT.append(T); tt.append(t); aa.append(a)
    O, U, TT, tt, aa = map(np.array, (O, U, TT, tt, aa)); P, N = skin_rays(O, U, far); return P, TT, N, tt, aa
# ================================================================ the four wings
def wpoint(ph, r, hind):
    """A point of the wing: angle in the window (degrees, 0 = to the side, 90 = up), distance from the heart. The wings cup softly forward and ripple a little at the hem."""
    ph, r = np.asarray(ph, float), np.asarray(r, float); X, Y = r * np.cos(D(ph)), r * np.sin(D(ph)); dep = .10 * np.abs(X) - .17 * r ** 2 * .55 + .012 * np.sin(D(ph) * 9 + (1.2 if hind else 0)) * smooth(.55, 1.05, r); dep = dep - (.022 if hind else 0.); return CC + V(1, 0, 0) * X[..., None] + WY * Y[..., None] + WN * dep[..., None]
FO = PchipInterpolator([-1.5, 0, 12, 25, 38, 50, 62, 74, 83], [.840, .845, .960, 1.01, 1.065, 1.105, 1.06, .94, .74]); HO = PchipInterpolator([-86, -78, -68, -58, -48, -34, -20, -9, 0, 1.5], [.86, .95, .985, 1.02, 1.01, .99, .965, .905, .845, .840])
K.pair('wa', 'chest', wpoint(38, .055, 0)); K.pair('wb', 'chest', wpoint(-38, .055, 1))
def scal(ph): return 1 - .020 * np.abs(np.cos(np.pi * ph / 15.)) ** 3      # a shallow scallop at every vein
def wing(O, a0, a1, r0, pal, bone, hind, nph, nr=17):
    ph = np.linspace(a0, a1, nph)[None]; t = np.linspace(0, 1, nr)[:, None] ** .92; Rr = r0 + (O(ph) * scal(ph) - r0) * t; ph2 = np.tile(ph, (nr, 1)); P = wpoint(ph2, Rr, hind); e1 = np.gradient(P, axis=0); e2 = np.gradient(P, axis=1); N = unit3(np.cross(e2, e1)); N = N * np.sign((N @ WN).mean()); grid(P, N, np.tile(t, (1, nph)), np.zeros((nr, nph)), pal, bone, .0042, True, rim=np.tile(1 - .75 * t ** 6, (1, nph)) * (1 - .7 * (np.abs(ph2 - (a0 + a1) / 2) / ((a1 - a0) / 2)) ** 12))
wing(FO, -1.5, 83, .05, 'fore', 'waR', 0, 73); wing(HO, -86, 1.5, .05, 'hind', 'wbR', 1, 73)
def tube(C, r, t, pal, bone, fw, seg=6, mirror=True):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, s, u = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, u, s]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.asarray(t), seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, mirror))
for hind, O, angs in ((0, FO, (0, 15, 30, 45, 60, 75)), (1, HO, (-75, -60, -45, -30, -15))):  # the veins stand out on both sides, thick at the root, hair-thin at the hem
    for a in angs: u = np.linspace(0, 1, 15); r0_ = .06 if a % 30 == 0 else .50; r = r0_ + (O(a) * scal(np.array(a * 1.)) - .015 - r0_) * u; tube(wpoint(a + 0 * u, r, hind), lerp(.0125, .0042, u ** .7) * (1 if a % 30 == 0 else .82), u, 'vein', 'wbR' if hind else 'waR', WN)
u = np.linspace(0, 1, 24); tube(wpoint(lerp(66, 83, smooth(0, .75, u)), .05 + (FO(83) * .985 - .05) * u, 0), lerp(.022, .006, u), u, 'vein', 'waR', WN, 8)      # the strong front edge
u = np.linspace(0, 1, 60); tube(wpoint(lerp(83, -.6, u), FO(lerp(83, -.6, u)) * scal(lerp(83, -.6, u)) * .996, 0), .0058 + 0 * u, u * .3, 'vein', 'waR', WN, 5); tube(wpoint(lerp(.6, -86, u), HO(lerp(.6, -86, u)) * scal(lerp(.6, -86, u)) * .996, 1), .0058 + 0 * u, u * .3, 'vein', 'wbR', WN, 5)
# the train: a long and a short ribbon grow out of the hem of each hind wing, curl once and end in a petal
for nm, a0, w, pts, lean in (('wt', -61., .070, [(.028, -.115, .012), (.040, -.265, -.010), (.105, -.420, -.070), (.215, -.505, -.165), (.330, -.495, -.270)], .9), ('ws', -39., .050, [(.060, -.080, .010), (.110, -.185, -.010), (.185, -.285, -.060), (.285, -.330, -.130)], .7)):
    R0 = HO(a0) * .90; E0 = wpoint(a0, R0, 1); E1 = wpoint(a0, HO(a0) * .985, 1); TL = catmull([E0, E1] + [E1 + V(*q) for q in pts], 30); K.pair(nm + '0', 'wb', TL[4]); K.pair(nm + '1', nm + '0', TL[16]); u = np.linspace(0, 1, 30)
    petal(TL, np.stack([V(-.55 * lean * q, .75 * q, 1. - .35 * q) for q in smooth(.25, 1., u)]), w, 'tail', nm + '0R', 'ribbon', cup=.20, m=30, q=7, mirror=True, wave=.06, ph=a0)
# ================================================================ antennae: her crown, two long curves with a bud of light
AN = catmull([h(.058, .165, .070), h(.100, .400, .150), h(.215, .720, .170), h(.420, .980, .090), h(.660, 1.120, -.060)], 34); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[14]); u = np.linspace(0, 1, 34)
tube(AN[:15], np.interp(u[:15], [0, .1, 1], [.0135, .0095, .0062]), u[:15], 'feel', 'anaR', V(1, 0, 0), 7); tube(AN[14:], np.interp(u[14:], [0, .1, 1], [.0135, .0095, .0062]), u[14:], 'feel', 'anbR', V(1, 0, 0), 7)
Ta = unit(AN[-1] - AN[-2]); K.hard2([AN[-1] - Ta * .02, AN[-1] + Ta * .030, AN[-1] + Ta * .075 + V(0, .006, 0), AN[-1] + Ta * .125 + V(0, .018, 0)], [.0065, .0165, .0200, .0030], 'club', 'anbR', n=14, seg=10)
# the tongue, rolled up between the palps and the chin
u = np.linspace(0, 1, 34); th = u * TAU * 1.7; rs = lerp(.026, .008, u ** .85) * H; SC = h(0, -.112, .178); tube(np.stack([0 * u, SC[1] + rs * np.sin(th + 1.6), SC[2] + rs * np.cos(th + 1.6)], 1), lerp(.0048, .0030, u), u, 'tongue', 'jaw', V(1, 0, 0), 6, mirror=False)
# ================================================================ the collar: soft down that opens like a peony, cream at the throat, peach and rose at its hem
NL = catmull([h(0, -.03, -.045), W3(0, 1.290, .172), W3(0, 1.200, .132), TC, TC + V(0, -.12, -.02)], 80)
P, T, N, tt, aa = ring_rows(NL, [.62, .54, .46, .385, .31, .24, .17], .285); fr = .5 - .5 * np.cos(aa); g = (tt - .17) / .45      # fr: 1 at the breast, 0 behind
petals_on(P, T + V(0, -.10, 0), N, .120 + .075 * np.sin(np.pi * np.clip(g, 0, 1) ** .8) + .030 * fr, .021 + .010 * np.sin(np.pi * np.clip(g + .1, 0, 1)), .018 + .040 * np.sin(np.pi * np.clip(g + .12, 0, 1)), [('ruffd', 'ruffc', 'ruffb', 'ruffb', 'ruffa', 'ruffa', 'ruffa')[int(np.argmin(np.abs(np.array([.62, .54, .46, .385, .31, .24, .17]) - t)))] for t in tt], ['neck' if t < .40 else 'chest' for t in tt], (aa > .05) & (aa < 3.09))
# her crown: five small petals between the feelers
for x, z, L, tilt, sp in ((0, .060, .150, .22, 0.), (.028, .046, .128, .34, .24), (.052, .028, .098, .50, .46)):
    P, N = skin_rays(h(x * .8, .05, z)[None], V(x, 1, .05)[None]); p = P[0]; d = unit(V(sp, 1, -tilt)); f_ = unit(V(sp * .3, tilt, 1)); petal([p - d * .012, p + d * L * H * .35 + f_ * .006, p + d * L * H * .72 + f_ * .004, p + d * L * H - f_ * .010], f_, .0165 * L / .12, 'tuft', 'head', 'plume', cup=.35, m=12, q=5, mirror=x > 0, th=.0016)
# ================================================================ the coat
al_ = cKDTree(AB); FW = np.cross(np.gradient(AB, axis=0), V(1, 0, 0)); FW = unit3(FW * np.sign(FW[:, 2:3]))
def m_band(A, N, q, P):
    """Fine peach seams between the segments."""
    d, j = al_.query(A, workers=-1); z = (j / 40. * 6.); return smooth(.15, .12, d) * (A[:, 1] < .93 + Y0) * bump((z + .5) % 1 - .5, .085) * .75, '#ff9e86', .06
def m_beads(A, N, q, P):
    """The roundels of the window run on down both sides of the abdomen."""
    d, j = al_.query(A, workers=-1); X = A - AB[j]; al = np.arctan2(A[:, 0], (X * FW[j]).sum(1)); z = j / 40. * 6. + .0; s_ = ((z % 1) - .5) * .125; r = np.hypot(s_, (al - .72) * AR[j]); return smooth(.15, .12, d) * (A[:, 1] < .93 + Y0) * smooth(1.12, .88, r / (.0135 * (AR[j] / .09) ** .6)), '#ffd2a0', .30
def m_toes(A, N, q, P):
    """Knees and feet dipped in nectar."""
    m = np.zeros(len(A))
    for l in LG: a_, w_, t_ = l[1], l[2], l[3]; X = t_ - w_; u = np.clip(((A - w_) @ X) / (X @ X), -.6, 1); d = np.linalg.norm(A - (w_ + X * u[:, None]), axis=1); m = np.maximum(m, smooth(.024, .018, d) * smooth(-.5, .55, u))
    return m, '#ffb58c', .06
FACE = PchipInterpolator([-.20, -.158, -.128, -.095, -.055, -.015, .025, .060, .100, .130, .16], [0., .030, .070, .108, .124, .104, .078, .070, .064, .036, .0])
def m_face(A, N, q, P):
    """The pale heart of the face: it runs to the inner corner of the eyes, the eyes themselves lie in the dark hood."""
    x, y = np.abs(q[:, 0]), q[:, 1]; w = .012 * (noise3(P * V(1, .5, 1), 90., 2) - .5); top = .092 + .045 * np.sin(np.pi * np.clip(x / .072, 0, 1)); ok = (y > -.2) * (y < .16) * (np.linalg.norm(q, axis=1) < .40); return smooth(-.010, .012, FACE(np.clip(y, -.2, .16)) - x + w) * smooth(-.012, .012, top - y + w) * smooth(.015, .055, q[:, 2]) * ok, '#fff3e6', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
K.coat('#4d1b56', '#6e2a76', '#8e3f8a', 'fur', .024, .45, tone=.10, gap=.10, nose=None, mouthc='#e8a8a8', marks=[
    m_band, m_beads, m_toes, m_face, K.m_head('#ffc9b6', (.098, -.066, .110), (.050, .036, .070), .9), K.m_head('#ffd8c4', (0, -.082, .215), (.034, .026, .050), .8),
    K.m_line('#c24a96', [eq(-.5, .86), eq(.15, 1.02), eq(.8, .92), eq(1.35, .74), eq(1.9, .82)], .012, head=True), K.m_line('#3a1348', [eq(.95, .28), eq(1.30, .38), eq(1.70, .56)], .010, head=True), K.m_line('#3a1348', [eq(-.94, -.28), eq(-1.14, -.46), eq(-1.22, -.72)], .006, head=True)])
K.pose = dict(chest=[0, .06, 0], neck=[D(1), .10, 0], head=[D(4), .16, .06], waR=[0, D(-4), D(-1.5)], waL=[0, D(1), D(0)], wbR=[0, D(-2), 0], wbL=[0, D(1), 0], anaR=[.02, 0, -.03], anaL=[-.02, .05, .02], tail1=[D(-2), .04, 0], tail3=[D(-5), .06, 0], l1aR=[D(4), 0, 0], l2aL=[D(-5), 0, 0], l2bL=[D(6), 0, 0], wt0L=[D(3), 0, D(3)], ws0R=[D(-3), 0, D(2)])
K.save(tris=42000)
