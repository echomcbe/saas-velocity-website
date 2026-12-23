"""MAGIC 3. Raven: CORVELLUM, the wizard's better half.

One idea: an old raven who stole words for so long that they grew into him. Every shaft of his feathers is a line of writing, and he has just picked up
the next word to see whether it is worth keeping.
Real raven: the cleverest bird, found at ruins and omens; heavy bearded beak with bristles over its root, shaggy throat hackles, wedge tail, a sideways hop
and a sideways look; it really does stand on one foot and turn a shiny thing in the other. Exaggerated: the wings, let down round him like a long cloak.
They stay wings: shoulder, covert rows, arm feathers, hand feathers crossing behind.
Writing: his own night script, invented for him: moons, stars, dots, drops, loops and small rings, strung on the feather shaft like beads on a thread.
No letters of any real alphabet, no notches, no straight strokes that could be read as runes.
Ring: a circle of the same gold letters, held at one side by his black claw.
Why the rest: grey beard and brows (age) - one eye of glowing violet that reads what is hidden, one brown one that knows better - legs like two old staffs.
Shape motif: the quill, long, bent, pointed. Big: cloak. Medium: beak, beard, tail. Small: brows, bristles, letters.
Colour: 60 ink black, 30 violet and petrol sheen on the feather edges, 10 gold writing; one violet light in one eye."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
import forge, math

# Which muscles matter near a point, judged against the surface as it is at that step (after carving). forge._near compares with the uncarved
# solid, so folds that sit inside a carved bowl vanish in some blocks and leave little square pits (dark specks in the ears).
@njit(fastmath=True)
def _keep(A, x, y, z, rho, out):
    d = 1e9; x = abs(x); m = 0
    for i in range(A.shape[0]):
        e = kit_prim(A, i, x, y, z); k = A[i, 20]
        if A[i, 21] > 0:
            if e < d + k + 2.6 * rho: out[m] = i; m += 1
            if e < d + k: h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
        else:
            e = -e
            if e > d - k - 2.6 * rho: out[m] = i; m += 1
            if e > d - k: h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
    return m
@njit(parallel=True, fastmath=True)
def _cells(A, P, od, st):
    o = np.empty(P.shape[0], np.float32)
    for c in prange(len(st) - 1):
        a0 = a1 = a2 = 1e9; b0 = b1 = b2 = -1e9; L = np.empty(A.shape[0], np.int64)
        for q in range(st[c], st[c + 1]): p = P[od[q]]; x = abs(p[0]); a0 = min(a0, x); b0 = max(b0, x); a1 = min(a1, p[1]); b1 = max(b1, p[1]); a2 = min(a2, p[2]); b2 = max(b2, p[2])
        m = _keep(A, (a0 + b0) / 2, (a1 + b1) / 2, (a2 + b2) / 2, .5 * math.sqrt((b0 - a0) ** 2 + (b1 - a1) ** 2 + (b2 - a2) ** 2) + 1e-4, L)
        for q in range(st[c], st[c + 1]): i = od[q]; o[i] = forge_fieldn(A, L, m, P[i, 0], P[i, 1], P[i, 2])
    return o
@njit(parallel=True, fastmath=True)
def _blocks(A, lo, n, s):
    G = np.full((n[0], n[1], n[2]), 1., np.float32); B = 8; rho = B * s * .5 * 1.7321
    for bi in prange((n[0] + B - 1) // B):
        L = np.empty(A.shape[0], np.int64)
        for bj in range((n[1] + B - 1) // B):
            for bk in range((n[2] + B - 1) // B):
                x, y, z = lo[0] + (bi * B + 3.5) * s, lo[1] + (bj * B + 3.5) * s, lo[2] + (bk * B + 3.5) * s; m = _keep(A, x, y, z, rho, L); d = forge_fieldn(A, L, m, x, y, z); far = abs(d) > B * s * 1.35
                for i in range(bi * B, min(n[0], bi * B + B)):
                    for j in range(bj * B, min(n[1], bj * B + B)):
                        for k in range(bk * B, min(n[2], bk * B + B)): G[i, j, k] = d if far else forge_fieldn(A, L, m, lo[0] + i * s, lo[1] + j * s, lo[2] + k * s)
    return G
forge._field_cells, forge.grid = _cells, _blocks
GLOW = '#7b4be0'; pi = np.pi
K = Beast('magic_03'); b = K.b; B = b.bone; H = K.H = .94
INK, NIGHT, VIO, PET, GOLD = '#14111f', '#1d1930', '#4b38a0', '#17566a', '#f0c75a'
def pal(n, c, rim, text=0, **k): K.pal(n, c, rough=k.pop('rough', .46)); K.pals[n].update(q=dict(rim=rim, text=text, **k))
for i in range(4): pal(f'sec{i}', [INK, '#1b1730', '#241e44'], VIO, 1); pal(f'gco{i}', [INK, '#1c1832', '#28214a'], VIO, 1); pal(f'prim{i}', [INK, '#161428', '#1b2440'], PET, 1); pal(f'tail{i}', [INK, '#17142a', '#1d2745'], PET, 1)
pal('mco', [INK, '#1a1730', '#251f48'], VIO); pal('lco', [INK, '#17152a', '#1c2a44'], PET); pal('cape', [INK, '#1b1732', '#2b2354'], '#6a54c8'); pal('body', [INK, '#17142a', '#1c2b45'], PET); pal('head', ['#120f1c', '#191630', '#241f48'], VIO); pal('leg', [INK, '#17142a', '#221c40'], VIO)
pal('beard', ['#1c182c', '#3d3756', '#8d85a8', '#dcd7ea', '#f4f1fa'], '#e4dff2'); pal('brow', ['#1e1a30', '#5a5376', '#b4acca', '#efecf8'], '#f4f1fa'); pal('brist', ['#0f0d18', '#1c1930', '#2c274a'], '#3b3468')
K.pal('beak', ['#33303f', '#24212e', '#1a1822'], rough=.40); K.pal('toe', ['#3b3648', '#2f2a3a', '#231f2d'], rough=.52); K.pal('claw', ['#2b2836', '#121019'], rough=.38); K.pal('lin', ['#0f0d18', '#151222', '#191630'], rough=.7); K.pal('rune', ['#f0bf4e', '#ffe08c', '#f0bf4e'], glow=.42, rough=.45); K.pal('hoop', ['#d89a34', '#ffd878', '#d89a34'], glow=.20, rough=.45)
# ------------------------------------------------------------------ skeleton: hunched, tail low, head pushed forward between the shoulders
PIT = 36; c0 = V(0, 1.02, 0); RB = rot(-PIT); fw, up = RB @ V(0, 0, 1), RB @ V(0, 1, 0); K.hc = hc = V(0, 1.440, .440); h = K.h; K.S, K.L = 1.15, .45
N0, N1 = c0 + fw * .27 + up * .10, V(0, 1.350, .300); T0 = c0 - fw * .40 + up * .02; K.nk, K.nb, K.tail = [N0, N1], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c0 - fw * .20); B('spine', 'hips', c0); B('chest', 'spine', c0 + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.10) * H); B('jaw', 'head', hc + V(0, -.06, .06) * H); B('tail0', 'hips', T0)
LEG = [V(.115, .845, -.045), V(.170, .690, .120), V(.150, .430, -.050), V(.150, .075, .030)]
for i, n in enumerate(('ba', 'bb', 'bc', 'bd')): K.pair(n, 'hips' if i == 0 else ('ba', 'bb', 'bc')[i - 1], LEG[i])
WG = [V(.200, 1.190, .140), V(.300, 1.040, -.260), V(.345, 1.020, .180), V(.300, .560, -.340)]
for i, n in enumerate(('wa', 'wb', 'wc')): K.pair(n, 'chest' if i == 0 else ('wa', 'wb')[i - 1], WG[i])
b.ell('chest', c0 + fw * .15, [.235, .235, .290], .08, RB); b.ell('chest', c0 + fw * .14 - up * .09, [.180, .175, .250], .10, RB); b.ell('spine', c0 - fw * .10, [.200, .200, .280], .10, RB); b.cap('hips', c0 - fw * .22, T0, .145, .060, .10)
b.chain(['neck', 'neck', 'head'], [N0 - fw * .06 + V(0, .02, 0), N1, hc + V(0, -.02, -.05)], [.200, .160, .120], .12); b.ell('chest', [.130, 1.190, .120], [.100, .085, .150], .08, rot(-24, 0, -20))  # the hump of the shoulders
# legs: feathered drumsticks, then two old staffs
b.cap('baR', LEG[0], LEG[1], .115, .082, .07); b.ell('bbR', lerp(LEG[1], LEG[2], .24), [.074, .125, .092], .05, align(LEG[2] - LEG[1])); b.cap('bbR', LEG[1], LEG[2], .076, .029, .05)
b.ell('bcR', LEG[2], [.034, .038, .038], .02); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .0265, .0210, .02); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .0210, .0270, .02); b.ell('bcR', LEG[3], [.034, .030, .036], .02)
b.ell('bdR', LEG[3] + V(0, -.012, .004), [.034, .030, .037], .02)
# ------------------------------------------------------------------ head: long flat crown that runs into a heavy beak
e, cc = K._e, K._c; K.nz = .40
e('head', (0, .010, -.040), (.142, .124, .195), .05); e('head', (0, .036, .080), (.098, .080, .125), .06); e('head', (.068, -.052, .010), (.076, .080, .125), .06); cc('head', (0, .010, .10), (0, .006, .185), .080, .062, .05); e('jaw', (0, -.066, .095), (.062, .040, .125), .04); e('jaw', (0, -.100, -.010), (.080, .070, .110), .06); cc('head', (.034, -.036, .180), (.098, -.040, .040), .030, .042, .05)
EA, EL, EZ, ET_ = V(.104, .022, .118), (.70, .05, .71), .058, 6.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H
pf = K.drop(b.arrays(), h(*EA)[None], ed)[0] - ed * .002 * H; pf = pf - ed * .016 * H; EO = pf + ed * 0.; b.slab('head', pf - ed * .014 * H, pf + ed * .16 * H, 1.36 * ez, 1.36 * ez, ev, .76, .026 * H, -1); b.ell('head', pf - ed * .066 * H, [1.36 * ez, 1.18 * ez, .072 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.06, -.24), (-.70, .18), (-.10, .37), (.50, .37), (1.06, .16), (.90, -.26), (.44, -.56), (-.16, -.63), (-.74, -.50)]  # round below, a sceptical straight lid above
BALL = lambda x, y: (-.064 + .072 * np.sqrt(np.clip(1 - (x / 1.36) ** 2 - (y / 1.18) ** 2, .02, 1))) * H
on_eye = lambda x, y: EO + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .08, [.0045, .0090, .0130, .0140, .0125, .0090, .0045]), ([ALM[4], *ALM[5:], ALM[0]], .10, [.0045, .0062, .0074, .0078, .0072, .0058, .0045])):
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 17)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 17), np.linspace(0, 1, 7), rad) * H
    for i in range(16): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .007 * H)
BRW = [h(.034, .066, .200), h(.084, .076, .162), h(.132, .078, .085), h(.150, .076, -.020)]
for (p, q), (r0, r1) in zip(zip(BRW, BRW[1:]), ((.012, .024), (.024, .025), (.025, .010))): b.cap('head', p, q, r0 * H, r1 * H, .022 * H)
K.dec.append(dict(o=EO + ed * .01, d=ed, u=eu, v=ev, z=ez, shape=np.array(ALM, float), paint=None, bone='head'))
from hero import eye_paint
def two_eyes(iris, one, S=640):
    """Not a pair: the left eye of the picture row is old, brown and amused, the other burns violet and reads what is hidden."""
    nx, ny = 49, 41; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; p = on_eye(X, Y) + ed * .0022; N = np.cross(np.gradient(p.reshape(ny, nx, 3), axis=1), np.gradient(p.reshape(ny, nx, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[len(N) // 2] @ ed > 0 else -N
    g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); q = np.cross(p[g[0, 1]] - p[g[0, 0]], p[g[0, 2]] - p[g[0, 0]]); g = g if q @ ed > 0 else g[:, ::-1]; m = V(-1, 1, 1); uv = lambda k: np.c_[X / 3 + .5, ((.5 - Y / 2.2) + k) / 2]
    y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) * 3, (.5 - y) * 2.2; cs, es = [], []; ix, iy, ir = .0, -.12, .60; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix); un = np.stack([np.cos(an), np.sin(an), r * .10], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S, S) + .6 * (noise3(un + 5, 26., 2) - .5).reshape(S, S)
    for k in range(2):
        c, _ = eye_paint(x, y, np.array(ALM, float), spark=0.); ins = smooth(.0, -.05, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([ALM, ALM[:1]]), np.zeros(len(ALM) + 1)], 90)[:-1, :2]).reshape(S, S))
        I = ramp(['#d9b8ff', '#a368ff', '#6a2be0', '#2c1072'] if k == 0 else ['#d69a4a', '#9a5a26', '#5c3014', '#2a1409'], np.clip((r.ravel() - .42) / .58 + .22 * st.ravel(), 0, 1)).reshape(S, S, 3); I = I * (1 + .9 * st * smooth(.40, .56, r) * smooth(1., .84, r))[..., None]; pu = smooth(.46, .42, r); I = mix(I, hexc('#08060f'), pu); I = mix(I, hexc('#120c1c'), smooth(.96, 1.06, r)); E = I * (.62 * smooth(1.05, .80, r) * (1 - pu))[..., None] if k == 0 else I * 0
        I = I * (1 - .55 * smooth(-.02, .36, y))[..., None]; sp = smooth(1.3, .6, np.hypot((x + .17) / .115, (y - .06) / .105)) * .9; I = mix(I, V(1, .98, 1), sp); E = mix(E, V(.8, .78, .85), sp); a = c[..., 3:]; rgb = mix(np.broadcast_to(hexc('#0b0914'), I.shape), I, ins); cs.append(np.dstack([rgb, a])); es.append(E * ins[..., None])
    C, E = np.concatenate(cs), np.concatenate(es); col = Image.fromarray((np.dstack([srgb(C[..., :3].clip(0, 1)), C[..., 3:]]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([N, N * m]), uv=np.vstack([uv(0), uv(1)]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.38)
K._eyes = two_eyes; K.freeze()

# ------------------------------------------------------------------ soft skin, tools
@njit(parallel=True, fastmath=True)
def _soft(A, P, nb, side):
    W = np.zeros((P.shape[0], nb), np.float32)
    for q in prange(P.shape[0]):
        m = np.full(nb, 1e3)
        for i in range(A.shape[0]):
            if A[i, 21] < 0 or (A[i, 0] > 1.5 and A[i, 14] > .5): continue  # petals borrow the weights of the skin they grow from
            r = side[int(A[i, 1]), 0 if P[q, 0] < 0 else 1]; e = kit_prim(A, i, abs(P[q, 0]), P[q, 1], P[q, 2]); m[r] = min(m[r], e)
        mm = m.min(); t = 0.; wd = .040
        for k in range(nb): w = np.exp(-(m[k] - mm) / wd) if m[k] < 1e2 else 0.; W[q, k] = w; t += w
        for k in range(nb): W[q, k] /= t
    return W
kit.skin = _soft
nm_ = [q[0] for q in b.bones]; ix_ = {q: i for i, q in enumerate(nm_)}; pr_ = lambda q, c: ix_[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in ix_ else ix_[q]
def softw(v): sd = np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in nm_]); return np.c_[_soft(K.base, np.asarray(v, float), len(nm_), sd), np.zeros((len(v), len(b.bones) - len(nm_)), np.float32)]
SOFTP = ('cape', 'body', 'head', 'leg', 'beard'); HB = np.array([q in ('head', 'jaw', 'neck', 'chest') for q in nm_])
def part_w(v, sl):
    n = list(K.pi)[int(np.floor(np.asarray(sl).ravel()[0] / 2 + 1e-4))]
    if n not in SOFTP: return None
    W = softw(v)
    if n == 'beard': W[:, :len(HB)] *= HB; W[:, ix_['chest']] += 1e-4; W = (W / W.sum(1, keepdims=True)).astype(np.float32)  # the beard hangs from head and neck; a lifted leg must not pull at it
    return W
K.softw = part_w
class SoftMesh(kit.Mesh):
    def add(s, v, f, mat, sl=None, w=None): q = K.softw(v, sl) if mat == 8 else None; super().add(v, f, mat, sl, w if q is None else q)
kit.Mesh = SoftMesh
pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
PROF = dict(quill=pch([0, .06, .25, .60, .84, .95, 1], [.30, .62, .92, 1., .82, .42, .02]), cov=pch([0, .12, .45, .78, .93, 1], [.55, .84, 1., .86, .46, .02]), lance=pch([0, .15, .40, .75, 1], [.50, .92, 1., .50, .01]), hair=pch([0, .2, .5, 1], [.7, 1., .7, .01]))
along = lambda m: np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]
def sheet(G, t, X, out, pal_, bone, mirror=True, back=True, th=.0032):
    """A feather from its grid (across, along, 3). out: the way its good side looks."""
    a, m = G.shape[:2]; nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); nn = nn * (np.sign((nn * out).sum()) or 1.); o = th * (1.02 - np.abs(X) ** 2)[:, None, None] * lerp(1., .12, smooth(.45, 1., t))[None, :, None]; f = np.array([q for i in range(a - 1) for j in range(m - 1) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3)
    q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if q @ nn.reshape(-1, 3).sum(0) > 0 else f[:, ::-1]; sv, xv = np.tile(t, a), np.repeat((X + 1) / 2, m)
    if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
    K.parts.append(((v, f, np.c_[sv * .9995 + 2 * K.T(pal_), xv]), 8, bone, mirror))
def quill(path, nrm, w, pal_, bone, prof='quill', camber=.16, twist=0., mirror=True, back=True, m=14, nx=5):
    """A free feather along a path. nrm: where its good side looks (one vector, or root and tip)."""
    t = along(m); X = np.linspace(-1, 1, nx); C = catmull([V(*p) for p in path], 80); C = np.stack([np.interp(t, np.linspace(0, 1, 80), C[:, i]) for i in range(3)], 1); T = unit3(np.gradient(C, axis=0)); n = np.array([lerp(V(*nrm[0]), V(*nrm[1]), q) for q in t]) if np.ndim(nrm[0]) else np.tile(V(*nrm), (m, 1)); N = unit3(n - T * (T * n).sum(1, keepdims=True)); Q = np.cross(T, N); W = PROF[prof](t) * w
    sheet(np.stack([C + Q * (W * x)[:, None] + N * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]), t, X, N.mean(0), pal_, bone, mirror, back)
HUG = []
def hug(p, d, L_, w, pal_, bone, prof='cov', off=.004, lift=.014, m=7, nx=5, mirror=True, side=0.):
    """A feather that lies on the body and lifts a little at its tip; all of them are laid down together in lay()."""
    n = grads(K.base, np.asarray(p, float)[None])[0]; d = V(*d)
    if bone == 'head' and np.linalg.norm(np.asarray(p) + unit(d) * L_ * .55 - EO) < 1.75 * ez: return
    if bone == 'head' and np.linalg.norm(np.asarray(p) + unit(d) * L_ - EO) < 1.45 * ez: L_ = L_ * .6
    d = unit(d - n * (d @ n)); q = np.cross(d, n); t = along(m); X = np.linspace(-1, 1, nx); C = p + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; W = PROF[prof](t) * w; HUG.append((np.stack([C + q * (W * x)[:, None] for x in X]), np.stack([off + lift * t ** 1.6 + .10 * W * (1 - x * x) - min(.014, .17 * L_) * (1 - smooth(0, .38, t)) for x in X]), t, X, pal_, bone, mirror))
def lay():
    P = np.concatenate([g[0].reshape(-1, 3) for g in HUG]); O = np.concatenate([g[1].ravel() for g in HUG]); i = 0
    for _ in range(4): P = P - grads(K.base, P) * np.clip(field(K.base, P), -.05, .05)[:, None]
    P = P + grads(K.base, P) * O[:, None]
    for G, _, t, X, pal_, bone, mir in HUG: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; sheet(g, t, X, grads(K.base, g[len(X) // 2, len(t) // 2][None])[0], pal_, bone, mir, False)
def rows(C, ts, amax, dang, L_, w, pal_, bone, d=None, prof='cov', off=.004, lift=.014, amin=0., m=7, nx=5, far=.6):
    """Brick rows of lying feathers round a line, from the top (0) to below (pi)."""
    C = catmull([V(*p) for p in C], 100)
    for r_, t in enumerate(ts):
        j = int(t * 99); T = unit(C[min(99, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; k = 0
        while True:
            a = amin + dang * (k + .5 * (r_ % 2)); k += 1
            if a > amax + .01: break
            if a > pi - .12: a = pi
            p, n = K.hit(C[j], u * np.cos(a) + V(np.sin(a), 0, 0), far); mid = abs(np.sin(a)) < .03; p[0] *= not mid; f = lambda z: z(t, a) if callable(z) else z; dd = (d(p, n, t, a) if d else T).copy(); dd[0] *= not mid; hug(p, dd, f(L_), f(w), pal_, bone(p) if callable(bone) else bone, prof, off, lift, m, nx, not mid)
            if a >= pi: break
# ------------------------------------------------------------------ beak: a heavy bent wedge, bristles over its root
def loft(top, low, wid, pal_, bone, n=28, seg=22, keel=.30):
    t = np.linspace(0, 1, n); A_, B_ = [catmull([(0, *q) for q in c], n) for c in (top, low)]; w = pch(np.linspace(0, 1, len(wid)), wid)(t); a = np.arange(seg) / seg * 2 * pi; c, sn = np.cos(a), np.sin(a); M_, U = (A_ + B_) / 2, (A_ - B_) / 2; vv = (c + 1) / 2 if keel > 0 else (1 - c) / 2; wx = np.sign(sn) * np.clip(1 - vv ** (1.9 - keel), 0, 1) ** .72 * np.clip(vv / .10, 0, 1) ** .5
    v = hc + H * (M_[:, None] + U[:, None] * c[None, :, None] + V(1, 0, 0) * (w[:, None] * wx[None])[..., None]); v = np.vstack([v.reshape(-1, 3), hc + H * M_[0], hc + H * M_[-1]]); f = []
    for i in range(n - 1):
        for j in range(seg): k = (j + 1) % seg; f += [[i * seg + j, i * seg + k, (i + 1) * seg + j], [i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]
    f += [[n * seg, (k + 1) % seg, k] for k in range(seg)] + [[n * seg + 1, (n - 1) * seg + k, (n - 1) * seg + (k + 1) % seg] for k in range(seg)]; f = np.array(f); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.r_[np.repeat(t, seg), 0, 1] * .9995 + 2 * K.T(pal_), np.zeros(len(v))]), 8, bone, False))
loft([(.064, .110), (.074, .200), (.074, .300), (.058, .400), (.020, .490), (-.048, .550), (-.080, .556)], [(-.030, .110), (-.036, .200), (-.044, .300), (-.053, .400), (-.063, .480), (-.076, .535), (-.084, .552)], [.050, .062, .054, .043, .030, .015, .002], 'beak', 'head')
loft([(-.038, .100), (-.046, .200), (-.054, .300), (-.063, .400), (-.072, .480), (-.078, .518)], [(-.074, .100), (-.090, .200), (-.100, .300), (-.100, .400), (-.090, .480), (-.079, .520)], [.036, .052, .046, .036, .022, .002], 'beak', 'jaw', n=20, seg=16, keel=-.30)
for y, L_, w_, dy in ((.052, .150, .0062, .010), (.040, .175, .0066, .004), (.028, .190, .0068, -.002), (.015, .190, .0068, -.009), (.002, .175, .0066, -.015), (-.012, .155, .0064, -.022), (-.026, .130, .0060, -.028)): p = h(.049, y, .172); quill([p, p + V(.016, dy * .4, L_ * .45) * H, p + V(.004, dy, L_) * H], (1, .35, 0), w_ * H, 'brist', 'head', 'lance', m=9, nx=3)
for x_, L_ in ((0., .175), (.022, .165)): p, n = K.hit(h(x_, 0, .150), V(0, 1, 0), .3); quill([p - n * .003, p + V(x_ * .2, .012, L_ * .5) * H, p + V(x_ * .1, -.004, L_) * H], (x_ * 8, 1, 0), .0135 * H, 'brist', 'head', 'lance', m=9, nx=3, mirror=x_ > 0)
# ------------------------------------------------------------------ head and neck feathers, old man's brows, beard
sm = lambda *q: catmull([V(*p) for p in q], 60)
NL = [h(0, .02, .16), h(0, .03, .02), h(0, .02, -.12), N1 + V(0, .02, -.04), N0 + V(0, .03, -.05)]
nbone = lambda p: 'head' if p[2] > .36 and p[1] > 1.30 else 'neck'
rows(NL[:3], np.linspace(.04, .95, 10), 2.75, .27, lambda t, a: lerp(.050, .088, smooth(.0, .4, t)) * H, lambda t, a: lerp(.012, .0175, smooth(.0, .4, t)) * H, 'head', 'head', prof='lance', off=.002, lift=.004)
rows(NL[2:], np.linspace(.0, .92, 8), 1.75, .26, lambda t, a: lerp(.115, .185, t), lambda t, a: lerp(.022, .032, t), 'head', 'neck', prof='lance', off=.003, lift=.016)
for i, (t, L_, r_, w_) in enumerate(((.04, .062, .02, .0092), (.15, .078, .04, .0104), (.26, .092, .07, .0114), (.37, .104, .10, .0120), (.48, .113, .13, .0122), (.59, .119, .15, .0122), (.70, .120, .17, .0118), (.81, .114, .17, .0112), (.92, .100, .15, .0104))):
    C = sm(*BRW); p = C[int(t * 59)]; d = unit(C[min(59, int(t * 59) + 4)] - C[max(0, int(t * 59) - 4)]); q, n = K.hit(p, V(.45, 1, .3), .2); quill([q - n * .004, q + (d * .40 + V(.05, .10, -.05)) * L_ * H, q + (d * .80 + V(.08, .08 - r_ * .2, -.14)) * L_ * H, q + (d * 1.1 + V(.10, -.14 - r_ * .4, -.30)) * L_ * H * 1.05], (.5, .8, .4), w_ * H, 'brow', 'head', 'lance', m=10, nx=3)
rg = np.random.default_rng(4)
for r_, (y, z, n_, L_, amx) in enumerate(((-.150, -.130, 9, .270, 1.5), (-.142, -.095, 9, .275, 1.42), (-.133, -.055, 9, .265, 1.34), (-.120, -.010, 8, .245, 1.2), (-.105, .040, 7, .205, 1.0), (-.092, .085, 6, .160, .85), (-.090, .125, 4, .115, .65))):
    for k in range(n_):
        a = amx * (k + (.5 if r_ % 2 else 0.)) / (n_ - .5); p, n = K.hit(h(0, y + .06, z), V(np.sin(a), -np.cos(a) * 1., .12), .5); mid = a < .02; p[0] *= not mid; L = L_ * H * rg.uniform(.90, 1.08) * lerp(1.26, .72, smooth(0, 1., a / 1.3)); dr = unit(V(.30 * np.sin(a), -1., .34 - .05 * r_)); sw = V(-.50 * np.sin(a) + .05 * np.sin(k * 5. + r_ * 2), 0, .05) * L * .5
        quill([p + dr * L * q + V(0, -.10, -.30) * L * q * q + sw * q * q + n * (.028 * np.sin(pi * q) - .006 * (q == 0)) for q in (0, .33, .67, 1.)], n + V(0, .1, .3), (.0122 - .0006 * r_) * H, 'beard', 'neck' if r_ < 3 else 'jaw' if r_ > 4 else 'head', 'hair', m=11, nx=3, mirror=not mid)

# ------------------------------------------------------------------ body feathers, trousers
CL = [N0 - V(0, .02, 0), c0 + fw * .05, c0 - fw * .22, T0]
rows(CL, np.linspace(.02, .97, 11), pi, .27, lambda t, a: lerp(.150, .120, smooth(.8, 1., t)), .036, 'body', lambda p: 'chest' if p[2] > .02 else 'spine' if p[2] > -.14 else 'hips', amin=0., lift=.016)
for t, L_ in ((.12, .13), (.34, .13), (.56, .13), (.78, .13)):
    for i in range(9): a = 2 * pi * (i + .5 * (int(t * 9) % 2)) / 9; q = lerp(LEG[1] + V(0, .05, -.02), LEG[2] + V(0, .02, 0), t); p, n = K.hit(q, V(np.sin(a), 0, np.cos(a)), .3); hug(p, LEG[2] - LEG[1] + V(0, -.1, 0), L_ * (1.15 - .25 * t), .037 * (1.05 - .3 * t), 'leg', 'bbR', 'lance', .003, .018)
for j_, t in enumerate((-.02, .20, .42, .64, .86)):
    for i in range(11): a = 2 * pi * (i + .5 * (j_ % 2)) / 11; T = unit(LEG[1] - LEG[0]); u = unit(np.cross(T, V(1, 0, 0))); q = lerp(LEG[0], LEG[1], t); p, n = K.hit(q, u * np.cos(a) + V(np.sin(a), 0, 0), .4); hug(p, T + V(0, -.1, 0), .135, .046, 'leg', 'baR', 'lance', .003, .018)
lay()
# ------------------------------------------------------------------ the cloak: a folded wing let down. u runs from the breast to the back, v from the shoulder to the hem
P0 = sm((.205, 1.190, .290), (.258, 1.225, .130), (.218, 1.205, -.080), (.112, 1.125, -.270), (.040, 1.035, -.400)); P1 = sm((.345, .640, .200), (.412, .420, .020), (.385, .240, -.300), (.250, .125, -.680), (.045, .070, -1.020))
at = lambda C, u: np.array([np.interp(np.clip(u, 0, 1) * 59, np.arange(60), C[:, k]) for k in range(3)])
def wsurf(u, v): return lerp(at(P0, u), at(P1, u), v) + V(1, .10, .05) * (.085 * np.sin(pi * np.clip(v, 0, 1) ** .75) * (1 - .45 * u)) + V(0, 0, .05) * np.sin(pi * np.clip(v, 0, 1)) * (1 - u) + V(-.060, 0, .022) * np.clip(1 - u / .16, 0, 1) ** 2
def wn(u, v): d = 2e-2; q = unit(np.cross(wsurf(u, v + d) - wsurf(u, v - d), wsurf(min(u + d, 1), v) - wsurf(max(u - d, 0), v))); return q if q[0] > 0 else -q
def wfeather(u, v0, v1, w, pal_, bone, off, prof='cov', du=.0, m=9, nx=5, lift=.0, back=False, camber=.16): vs = np.linspace(v0, v1, 5); us = np.clip(u + du * np.linspace(0, 1, 5) ** 1.3, 0, 1.); quill([wsurf(a, q) + wn(a, q) * ((off if off < 0 else off * (1 - .80 * smooth(.68, .97, a) - .3 * smooth(.12, .0, a))) + lift * s_ * (1 - smooth(.7, .97, a))) for a, q, s_ in zip(us, vs, np.linspace(0, 1, 5))], (wn(us[0], v0), wn(us[-1], min(v1, 1.))), w, pal_, bone, prof, camber=camber, m=m, nx=nx, back=back or u > .84)
LN = 9; G_ = np.array([[wsurf(u, v) - wn(u, v) * .020 * (1 - .9 * smooth(.70, .97, u)) for v in np.linspace(.0, .74, 9)] for u in np.linspace(.0, .985, LN)]); sheet(G_, np.linspace(0, 1, 9) * .6, np.linspace(-1, 1, LN), V(1, 0, 0), 'lin', 'wbR', True, True, .008)  # the lining
for i in range(8): t = i / 7; wfeather(lerp(.52, 1., t ** .9), .42, lerp(1.02, 1.17, t), .048, f'prim{i % 4}', 'wcR', -.010 - .0035 * i, 'quill', du=.06, m=14, back=True, camber=.10)
for i in range(11): t = i / 10; wfeather(lerp(.02, .93, t), .44, lerp(.93, 1.03, np.sin(pi * t * .6)) + .035 * (i % 2), .058, f'sec{i % 4}', 'wbR', .010 - .0015 * i * .5, 'quill', du=.045, m=14, back=True, camber=.14)
for i in range(11): t = i / 10; wfeather(lerp(.0, .95, t), .27, .62 + .02 * (i % 2), .050, f'gco{(i * 3) % 4}', 'wbR' if t < .75 else 'waR', .015, 'quill', du=.03, m=10, lift=.006)
for r_, (v0, L_, w_, off) in enumerate(((.175, .245, .044, .022), (.105, .21, .038, .029), (.045, .185, .034, .035), (-.01, .16, .031, .040))):
    n_ = 11 + r_
    for i in range(n_): t = (i + .5 * (r_ % 2)) / (n_ - .5); wfeather(t * .96, v0, v0 + L_, w_, 'mco' if r_ < 2 else 'lco', 'wbR' if t < .5 and r_ < 2 else 'waR', off, 'cov', du=.02, m=7, lift=.008)
# short cape of pointed feathers over neck and shoulders, where the cloak hangs from
for r_, (v0, L_, w_, off) in enumerate(((.66, .300, .040, .010), (.44, .270, .038, .018), (.22, .235, .034, .026))):
    n_ = 9 - r_
    for i in range(n_ + 1):
        a = lerp(.0, 2.05 - .1 * r_, (i + .5 * (r_ % 2)) / n_); q = lerp(N0 + V(0, .01, -.02), N1, 1 - v0); T = unit(N1 - N0); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; p, n = K.hit(q, u * np.cos(a) + V(np.sin(a), 0, 0), .5); mid = np.sin(a) < .03; p[0] *= not mid; dr = unit(-T * .80 + n * .20 + V(.20 * np.sin(a), -.45 * abs(np.sin(a)) ** .5, -.30 * (1 + np.cos(a)) / 2)); dr[0] *= not mid; quill([p - n * .010, p + dr * L_ * .35 + n * (.022 + off * .5), p + dr * L_ * .72 + n * (.030 + off * .4) + V(0, -.008, 0), p + dr * L_ + V(0, -.030, 0) + n * (.018 + off * .3)], (n, n + V(0, .4, 0)), w_, 'cape', 'chest', 'lance', m=10, mirror=not mid, back=True)
# tail: a wedge that lies between the wing tips
for i in range(4): a = np.radians(2.6 * i); d = unit(unit(-fw + V(0, -.52, 0)) * np.cos(a) + V(np.sin(a), 0, 0)); L = .68 - .055 * i; p = T0 + fw * .06 + V(.011 * i, .020 - .005 * i, 0); quill([p, p + d * L * .5 + V(0, .012, 0), p + d * L + V(0, .030, 0)], (.1 * i, 1, -.3), .056, f'tail{i % 4}', 'tail0', 'quill', mirror=i > 0, m=13)

# ------------------------------------------------------------------ feet: tubes of their own, because the two feet do different things
def tube(P, R_, up, pal_, bone, seg=12, mirror=False, closed=False, flat=1., pad=0.):
    P = np.asarray(P, float); n = len(P); T = unit3(np.roll(P, -1, 0) - np.roll(P, 1, 0)) if closed else unit3(np.gradient(P, axis=0)); up = np.broadcast_to(up, P.shape); U = unit3(up - T * (T * up).sum(1, keepdims=True)); S_ = np.cross(T, U); a = np.arange(seg) / seg * 2 * pi; R_ = np.broadcast_to(R_, n); low = np.clip(-np.cos(a), 0, 1) ** 2; PD = np.broadcast_to(pad, n)
    v = (P[:, None] + (U[:, None] * (np.cos(a) * flat)[None, :, None] + S_[:, None] * np.sin(a)[None, :, None]) * (R_[:, None] * (1 + PD[:, None] * low[None]))[..., None]).reshape(-1, 3); m = n if closed else n - 1; f = np.array([q for i in range(m) for j in range(seg) for k, h_ in (((j + 1) % seg, ((i + 1) % n) * seg),) for q in ([i * seg + j, i * seg + k, h_ + j], [i * seg + k, h_ + k, h_ + j])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - np.repeat(P[:m], 2 * seg, 0))).sum() > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, .9995, n), seg) + 2 * K.T(pal_), np.tile(np.abs(np.where(a > pi, 2 * pi - a, a)) / pi, n)]), 8, bone, mirror))
def toe(pts, claw, up, r, bone, to=lambda p: p, rt=lambda v: v):
    """One toe: bulging joints on top, soft pads below, and a claw that grows out of the last one."""
    C = catmull([V(*p) for p in pts], 25); t = np.linspace(0, 1, 25); bump = np.exp(-((t - .33) / .055) ** 2) + np.exp(-((t - .68) / .05) ** 2) + .7 * np.exp(-((t - .97) / .05) ** 2); R_ = r * (1.06 - .30 * t) * (1 + .15 * bump); R_[-1] *= .72; tube([to(p) for p in C], R_, rt(V(*up)), 'toe', bone, pad=.22 * (1 - np.clip(bump, 0, 1))); K.hard2([to(p) for p in (C[-3], *[V(*q) for q in claw])], [r * .60, r * .62, r * .40, r * .04], 'claw', bone, False, n=12, seg=9, up=tuple(rt(V(*up))))
JL = LEG[3] * V(-1, 1, 1)
for a, l, r in ((-34, .175, .0185), (2, .215, .0200), (33, .180, .0185), (178, .125, .0200)):
    d = V(-np.sin(np.radians(a)), 0, np.cos(np.radians(a))); g = lambda t, y: V(JL[0], y, JL[2]) + d * l * t; toe([g(.02, .064), g(.30, .054), g(.64, .032), g(1., .0215)], [g(1., .023) + d * .016 + V(0, .003, 0), g(1., .021) + d * .038, g(1., .002) + d * .050], (0, 1, 0), r, 'bdL')

# ------------------------------------------------------------------ pose: one foot down, the other turns the find in the light
BN = lambda: ({n: p for n, p, _ in b.bones}, {n: q for n, _, q in b.bones}); PAR, AT = BN(); Wd = {}
def world(n): return np.eye(3) if n is None else Wd[n] if n in Wd else world(PAR[n])
def where(n): p = PAR[n]; return AT[n] if p is None else where(p) + world(p) @ (AT[n] - AT[p])
def put(n, M): R = M @ world(PAR[n]).T; K.pose[n] = [float(np.arctan2(R[2, 1], R[2, 2])), float(np.arcsin(np.clip(-R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]; Wd[n] = M
def between(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s = np.linalg.norm(v); d = np.dot(a, c); X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - d) / (s * s)) if s > 1e-6 else np.eye(3)
def turn(n, up=0., yaw=0., roll=0.): put(n, rot(-up, yaw, roll))
turn('hips', 0, 0, 3); turn('spine', 0, 3, 3); turn('chest', 2, 6, 2)
for c in 'abcd': turn('b' + c + 'L', 0)
A0 = where('baR'); FT = [A0, A0 + unit(V(.30, -.22, 1.)) * np.linalg.norm(LEG[1] - LEG[0]), None, V(.235, .575, .640)]; l1, l2 = np.linalg.norm(LEG[2] - LEG[1]), np.linalg.norm(LEG[3] - LEG[2]); D_ = FT[3] - FT[1]; dl = min(np.linalg.norm(D_), (l1 + l2) * .985); ca = (l1 ** 2 + dl ** 2 - l2 ** 2) / (2 * l1 * dl); ax_ = unit(D_); bend = unit(V(.12, -1., -.55) - ax_ * (V(.12, -1., -.55) @ ax_)); FT[2] = FT[1] + (ax_ * ca + bend * np.sqrt(max(0, 1 - ca * ca))) * l1
for i, n in enumerate(('baR', 'bbR', 'bcR')): put(n, between(LEG[i + 1] - LEG[i], FT[i + 1] - FT[i]))
HY = float(os.environ.get('HY', -6)); turn('neck', -6, HY * .4, 4); turn('head', -13, HY, 9); turn('jaw', -18, HY, 9); turn('tail0', 0, 2)
# the ring: letters between two thin gold circles. It floats with him; in this pose his claw has it by the edge
RR, BW = .240, .036; nR = unit(V(.36, .10, .93)); uR = unit(V(0, 1, 0) - nR * nR[1]); sR = np.cross(uR, nR); GA = np.radians(-38); oR = sR * np.cos(GA) + uR * np.sin(GA); tR = np.cross(nR, oR); F_ = where('bdR'); CTR = F_ - oR * (.058 + RR + BW) + nR * .004; W0 = world('chest'); inv = lambda p: AT['chest'] + W0.T @ (p - where('chest')); B('spell', 'chest', inv(CTR)); PAR, AT = BN(); put('spell', np.eye(3)); back_ = lambda p: AT['spell'] + (p - CTR)
print('ankle', F_.round(3), 'ring centre', CTR.round(3), 'low edge', round(CTR[1] - RR - BW, 3)); WF = world('bdR'); foot_ = lambda p: AT['bdR'] + WF.T @ (p - F_); g3 = lambda o, n, t: F_ - oR * o + nR * n + tR * t
for k, l in ((-1., .94), (.0, 1.06), (1., .96)): toe([g3(-.004, .006, k * .012), g3(.034 * l, .042, k * .040), g3(.090 * l, .046, k * .064), g3(.134 * l, .026, k * .074)], [g3(.148 * l, .015, k * .075), g3(.163 * l, -.004, k * .074), g3(.163 * l, -.026, k * .072)], nR, .0185, 'bdR', foot_, lambda v: WF.T @ v)
toe([g3(-.004, -.006, 0), g3(.030, -.040, .004), g3(.076, -.046, .008), g3(.108, -.032, .010)], [g3(.121, -.024, .011), g3(.136, -.010, .012), g3(.140, .008, .012)], -nR, .0195, 'bdR', foot_, lambda v: WF.T @ v)
circ = lambda r, a: CTR + (sR * np.cos(a) + uR * np.sin(a)) * r
for r, th in ((RR - BW, .0038), (RR + BW, .0054)): tube([back_(circ(r, a)) for a in np.linspace(0, 2 * pi, 85)[:-1]], th, nR, 'hoop', 'spell', seg=8, closed=True)
arc_ = lambda a0, a1, r=.8, cx=0., cy=0., n=13: [(cx + r * np.cos(np.radians(q)), cy + r * np.sin(np.radians(q))) for q in np.linspace(a0, a1, n)]
spir = lambda n=17: [((.10 + .72 * q) * np.cos(9.6 * q + 1.), (.10 + .72 * q) * np.sin(9.6 * q + 1.)) for q in np.linspace(0, 1, n)]
drop_ = [(.58 * np.sin(q) * np.sin(q / 2) ** 1.3, .88 * np.cos(q)) for q in np.linspace(0, 2 * pi, 15)[:-1]];
def star(x, y, r, a):
    """A small five-pointed star, pillow-shaped."""
    P = [(x + r * (1. if k % 2 == 0 else .46) * np.sin(k * pi / 5), y + r * (1. if k % 2 == 0 else .46) * np.cos(k * pi / 5)) for k in range(10)]; v = [at_sign(*p, a) for p in P] + [at_sign(x, y, a) + nR * .0052, at_sign(x, y, a) - nR * .0052]; f = [q for k in range(10) for q in ([k, (k + 1) % 10, 10], [(k + 1) % 10, k, 11])]; v = np.array([back_(p) for p in v]); f = np.array(f); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ nR > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(12, .5) + 2 * K.T('rune'), np.zeros(12)]), 8, 'spell', False))
at_sign = lambda x, y, a: circ(RR + y * BW * .66, a - x * BW * .66 / RR); NL_ = 20
def moon(x0, y0, r, turn_, a): n = 13; q = np.linspace(-1, 1, n); th = np.radians(turn_ + 118 * q); tube([back_(at_sign(x0 + r * np.cos(t), y0 + r * np.sin(t), a)) for t in th], .0008 + .0062 * r / .8 * (1 - q ** 2) ** .8, nR, 'rune', 'spell', seg=6)
def line(P, a, r=.0036, closed=False): m = len(P); tube([back_(at_sign(x, y, a)) for x, y in P], r if closed else r * (1 - .72 * np.abs(np.linspace(-1, 1, m)) ** 3), nR, 'rune', 'spell', seg=6, closed=closed)
def bead(x, y, a, r=.0056): K.ball(back_(at_sign(x, y, a)), r, 'rune', 'spell', False)
SIGNS = [lambda a: moon(.10, 0, .80, 180, a), lambda a: star(0, 0, .98, a), lambda a: (line(arc_(0, 360, .62, n=15)[:-1], a, .0034, True), bead(0, 0, a, .0048)), lambda a: [bead(.66 * np.sin(q), .66 * np.cos(q), a, .0044) for q in np.arange(6) * pi / 3], lambda a: (moon(0, .12, .74, 270, a), bead(0, .42, a, .0050)), lambda a: (bead(.42, .46, a, .0066), [line([(.42 - .30 * k, .46 - .30 * k) , (-.10 - .22 * k, .20 - .42 * k), (-.62 - .05 * k, -.42 - .20 * k)], a, .0028) for k in (0, 1)]), lambda a: [bead(x, y, a) for x, y in ((-.62, -.40), (0, .52), (.62, -.40))], lambda a: line(spir(), a, .0032), lambda a: line(drop_, a, .0034, True), lambda a: (moon(-.10, 0, .74, 0, a), [bead(-.30, y, a, .0044) for y in (-.32, .32)])]
for i in range(NL_): SIGNS[(i * 3 + i // 10) % 10](2 * pi * i / NL_)

# ------------------------------------------------------------------ colour
def scutes(A):
    """The plates of the leg: rings down the shank and over the toes."""
    y = A[:, 1]; s_ = np.where(y > .10, y / .030, np.hypot(A[:, 0] - LEG[3][0], A[:, 2] - LEG[3][2]) / .020); return np.abs(s_ % 1 - .5) * 2
def m_shank(A, N, q, P): on = smooth(.475, .435, A[:, 1]) * (A[:, 0] < .40); e_ = scutes(A); return on, mix(hexc('#3a3548'), hexc('#1a1724'), smooth(.70, .95, e_) * .9 + .25 * smooth(.2, .02, A[:, 1])), 0.
def m_socket(A, N, q, P): d = np.linalg.norm(A - EO, axis=1) / ez; return smooth(2.0, 1.2, d) * .9, '#1a1629', 0.
K.coat('#171426', '#15121f', '#1b2036', 'soft', .05, .6, marks=[m_shank, m_socket], nose=None, tone=.18, rough=.58)
base_hard, base_skin = K._hard, K._skin
def skin(P, N): c, hm, r, e_ = base_skin(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; on = smooth(.475, .435, A[:, 1]) * (A[:, 0] < .40); return c, hm - .0022 * on * smooth(.80, 1., scutes(A)), r, e_
def hard(k, P, sv, N, ed_):
    """Feathers: ink, a sheen that wanders from violet to petrol, fine barbs, and on the long ones the gold writing: notches across the shaft."""
    x01 = np.clip(K.sidev, 0, 1); names = list(K.pi); i = np.floor(sv / 2 + 1e-4).astype(int) if k == 8 else 0; fea = np.isin(i, [K.pi[n] for n in names if K.pals[n].get('q')]) if k == 8 else np.zeros(len(P), bool); keep = K.sidev; K.sidev = np.where(fea, np.abs(2 * x01 - 1), x01); c, hm, r, e_ = base_hard(k, P, sv, N, ed_); K.sidev = keep
    if k != 8: return c, hm, r, e_
    t = np.clip(sv - 2 * i, 0, 1)
    for n in names:
        q = K.pals[n].get('q'); z = i == K.pi[n]
        if n == 'beak' and z.any(): l = np.sin(P[z, 2] * 210 + P[z, 1] * 90); y = K.hp(P[z]); c[z] = c[z] * (1 + .10 * l)[:, None]; c[z] = mix(c[z], hexc('#6a6480'), smooth(.5, 1., N[z, 1]) * .30); sl = np.hypot((y[:, 2] - .245) / .030, (y[:, 1] - .022) / .0075); c[z] = c[z] * (1 - .8 * smooth(1.2, .7, sl))[:, None]
        if n == 'toe' and z.any(): e2 = np.abs((t[z] * 11) % 1 - .5) * 2; dk = smooth(.62, .96, e2) * smooth(.62, .40, x01[z]); c[z] = mix(c[z], hexc('#14111d'), dk * .85); hm[z] -= .0016 * dk
        if not q or not z.any(): continue
        s_, X = t[z], 2 * x01[z] - 1; ax_ = np.abs(X); Pz = P[z]; fid = np.floor(noise3(np.round(Pz * 0) + n.__hash__() % 7, 1., 1) * 0); sh = .5 + .5 * np.sin(Pz[:, 1] * 5.2 + Pz[:, 2] * 3.7 + 1.2); C_ = mix(hexc(VIO), hexc(PET), sh); C_ = mix(C_, hexc(q['rim']), .5); lum = smooth(.52, 1., ax_) * smooth(.10, .45, s_) * (.50 if q['text'] else .60 if n in ('mco', 'lco', 'cape') else .34); barb = .5 + .5 * np.sin((s_ - ax_ * .16) * 6.283 * (70 if q['text'] else 26)); c[z] = mix(c[z], C_, lum * (.62 + .30 * barb)); c[z] = c[z] * (1 - .16 * barb)[:, None] * (1 - .55 * smooth(.16, .0, s_))[:, None]; hm[z] -= .0007 * barb
        if n in ('beard', 'brow'): continue
        if not q['text']: g = smooth(.10, .03, ax_) * smooth(.95, .75, s_); c[z] = mix(c[z], hexc('#3f3770'), g * .7); continue
        # his night script: one sign to a cell, strung on the shaft; u across, v along the feather, in sign sizes
        fam, no = n[:-1], int(n[-1]); L_, W_ = (.50, .052) if fam != 'gco' else (.26, .048); CE, RS = .064, .0135; y = s_ * L_; cell = np.floor(y / CE); kind = ((cell * 3 + no * 5 + K.pi[n] // 4) * 7 % 11 % 7).astype(int); u, v = X * W_ / RS, (y - (cell + .5) * CE) / RS; rr = np.hypot(u, v); an = np.arctan2(u, v); st = np.abs(((an / (2 * pi / 5)) % 1) - .5) * 2; Rs = 1 / lerp(1 / .52, 1 / 1.12, st)
        Dr = .66 * (1 + .62 * np.clip(np.cos(an), 0, 1) ** 7); sd_ = np.choose(kind, [np.maximum(rr - 1., .82 - np.hypot(u - .46, v)), (rr - Rs) * .7, np.minimum(np.abs(rr - .78) - .15, rr - .24), np.minimum(np.minimum(np.hypot(u, v), np.hypot(u, v - .82)), np.hypot(u, v + .82)) - .27, np.abs(rr - Dr) - .14, np.hypot(rr * np.cos(((an / (pi / 3)) % 1 - .5) * pi / 3) - .80, rr * np.sin(((an / (pi / 3)) % 1 - .5) * pi / 3)) - .24, np.minimum(np.maximum(np.hypot(u, v + .1) - 1., .84 - np.hypot(u, v - .38)), np.hypot(u, v - .52) - .25)])
        sign = smooth(.07, -.05, sd_); stem = smooth(.0022, .0011, ax_ * W_) * smooth(1.42, 1.58, np.abs(v)); on = np.maximum(sign, stem) * smooth(.12, .20, s_) * smooth(.95, .88, s_); c[z] = mix(c[z], hexc(GOLD), on); e_[z] = hexc(GOLD) * (on * .32)[:, None]; hm[z] = hm[z] * (1 - on) - .0012 * on
    return c, hm, r, e_
K._hard, K._skin = hard, skin; K.shade = (.42, .40, .66)
if __name__ == '__main__': K.save(tris=38000)
