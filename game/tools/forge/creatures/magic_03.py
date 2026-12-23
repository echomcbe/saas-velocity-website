"""MAGIC 3. Raven: CORVELLUM, the wizard's better half.

One idea: he read the wizard's books so often that he has become one. Open his wings and you open a book: the arm is the leather back with its gold
bands, the feathers are pages, and towards their ends the ink climbs up the paper until the page is a black feather again. The signs do not stay on
the paper. They lift off, turn round him in a circle, and settle somewhere else.
Raven: the cleverest bird, heavy bearded beak, shaggy throat, a sideways hop, a voice that copies yours.
The wizard: silver brows and a long silver beard, one brown human eye. The other eye is the raven's own and burns violet.
He lent the old man his voice, and the old man left him one of his eyes: that is why the two are not alike.
Ring: the circle of signs that turns round him; he is just picking one out of the air with his foot.
Writing: his own night script, invented for him: moons, stars, dots, drops, loops and small rings. No letters of any real alphabet, no runes.
Shape motif: the quill, long, bent, pointed. Big: wings. Medium: beak, beard, train. Small: brows, signs.
Colour: 45 ink black with violet, 35 warm paper, 12 silver, 8 gold (the signs: the only light besides the eye).
Power: the great book that hangs open over his head; its pages are a sky, and the signs stream out of it down into his wings and turn round him in a circle
(Falling Library: the sky opens like a cover and heavy glowing books drop out).
Pose: wings up like a book held open in front of a lamp; he looks round at you, amused."""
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
GLOW = '#8f7bff'; pi = np.pi
K = Beast('magic_03'); b = K.b; B = b.bone; H = K.H = .94
INK, NIGHT, VIO, PET, GOLD = '#14111f', '#1d1930', '#4b38a0', '#17566a', '#f0c75a'
def pal(n, c, rim, text=0, **k): K.pal(n, c, rough=k.pop('rough', .46)); K.pals[n].update(q=dict(rim=rim, text=text, **k))
for i in range(4): pal(f'sec{i}', [INK, '#1b1730', '#241e44'], VIO, 1); pal(f'gco{i}', [INK, '#1c1832', '#28214a'], VIO, 1); pal(f'prim{i}', [INK, '#161428', '#1b2440'], PET, 1); pal(f'tail{i}', [INK, '#17142a', '#1d2745'], PET, 1)
for i in range(4): pal(f'gown{i}', [INK, '#1a1430', '#4a2cb0'], VIO, 1)
pal('mco', [INK, '#1a1730', '#251f48'], VIO); pal('lco', [INK, '#17152a', '#1c2a44'], PET); pal('cape', [INK, '#1b1732', '#2b2354'], '#6a54c8'); pal('body', [INK, '#17142a', '#1c2b45'], PET); pal('head', ['#120f1c', '#191630', '#241f48'], VIO); pal('leg', [INK, '#17142a', '#221c40'], VIO)
pal('beard', ['#1c182c', '#3d3756', '#8d85a8', '#dcd7ea', '#f4f1fa'], '#e4dff2'); pal('brow', ['#1e1a30', '#5a5376', '#b4acca', '#efecf8'], '#f4f1fa'); pal('brist', ['#0f0d18', '#1c1930', '#2c274a'], '#3b3468')
for i in range(4): K.pal(f'page{i}', ['#f6e7c4', '#efdcb4'], rough=.78)
K.pal('leaf', ['#e9d3a6', '#d9bf8e'], rough=.85); K.pal('back', ['#2a1450', '#4a2288', '#2a1450'], rough=.42); K.pal('bpage', ['#f8ecd0', '#f0dcb0'], glow=.3, rough=.8); K.pal('bsky', ['#1a1048', '#5a34c8', '#ffd98a'], glow=.6, rough=.8); K.pal('pool', ['#0e0a1c', '#2a1860'], rough=.08); K.pal('ribbon', ['#7b2fd0', '#b06cf0', '#7b2fd0'], rough=.5); K.pal('ink', ['#171030', '#5a34c8', '#a884ff'], glow=.25, rough=.2)
K.pal('beak', ['#33303f', '#24212e', '#1a1822'], rough=.40); K.pal('toe', ['#3b3648', '#2f2a3a', '#231f2d'], rough=.52); K.pal('claw', ['#2b2836', '#121019'], rough=.38); K.pal('lin', ['#0f0d18', '#151222', '#191630'], rough=.7); K.pal('rune', ['#f0bf4e', '#ffe08c', '#f0bf4e'], glow=.42, rough=.45); K.pal('hoop', ['#d89a34', '#ffd878', '#d89a34'], glow=.20, rough=.45)
# ------------------------------------------------------------------ skeleton: hunched, tail low, head pushed forward between the shoulders
PIT = 36; c0 = V(0, 1.02, 0); RB = rot(-PIT); fw, up = RB @ V(0, 0, 1), RB @ V(0, 1, 0); K.hc = hc = V(0, 1.440, .440); h = K.h; K.S, K.L = 1.15, .45
N0, N1 = c0 + fw * .27 + up * .10, V(0, 1.350, .300); T0 = c0 - fw * .40 + up * .02; K.nk, K.nb, K.tail = [N0, N1], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c0 - fw * .20); B('spine', 'hips', c0); B('chest', 'spine', c0 + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.10) * H); B('jaw', 'head', hc + V(0, -.06, .06) * H); B('tail0', 'hips', T0)
LEG = [V(.115, .845, -.045), V(.170, .690, .120), V(.150, .430, -.050), V(.150, .075, .030)]
for i, n in enumerate(('ba', 'bb', 'bc', 'bd')): K.pair(n, 'hips' if i == 0 else ('ba', 'bb', 'bc')[i - 1], LEG[i])
WG = [V(.165, 1.215, .020), V(.400, 1.470, -.200), V(.700, 1.860, -.170), V(.860, 2.180, -.230)]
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
from eyes import alive
def two_eyes(iris, one, S=640):
    """Not a pair: the left eye of the picture row is old, brown and amused, the other burns violet and reads what is hidden."""
    nx, ny = 49, 41; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; p = on_eye(X, Y) + ed * .0022; N = np.cross(np.gradient(p.reshape(ny, nx, 3), axis=1), np.gradient(p.reshape(ny, nx, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[len(N) // 2] @ ed > 0 else -N
    g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); q = np.cross(p[g[0, 1]] - p[g[0, 0]], p[g[0, 2]] - p[g[0, 0]]); g = g if q @ ed > 0 else g[:, ::-1]; m = V(-1, 1, 1); uv = lambda k: np.c_[X / 3 + .5, ((.5 - Y / 2.2) + k) / 2]
    y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) * 3, (.5 - y) * 2.2; cs, es = [], []; ix, iy, ir = .0, -.12, .60; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix); un = np.stack([np.cos(an), np.sin(an), r * .10], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S, S) + .6 * (noise3(un + 5, 26., 2) - .5).reshape(S, S)
    for k in range(2):
        c, _ = eye_paint(x, y, np.array(ALM, float), spark=0.); ins = smooth(.0, -.05, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([ALM, ALM[:1]]), np.zeros(len(ALM) + 1)], 90)[:-1, :2]).reshape(S, S))
        I = ramp(['#d9b8ff', '#a368ff', '#6a2be0', '#2c1072'] if k == 0 else ['#d69a4a', '#9a5a26', '#5c3014', '#2a1409'], np.clip((r.ravel() - .42) / .58 + .22 * st.ravel(), 0, 1)).reshape(S, S, 3); I = I * (1 + .9 * st * smooth(.40, .56, r) * smooth(1., .84, r))[..., None]; pu = smooth(.46, .42, r); I = mix(I, hexc('#08060f'), pu); I = mix(I, hexc('#120c1c'), smooth(.96, 1.06, r)); E = I * (.62 * smooth(1.05, .80, r) * (1 - pu))[..., None] if k == 0 else I * 0
        a = c[..., 3:]; rgb = mix(np.broadcast_to(hexc('#0b0914'), I.shape), I, ins); c_, e_ = alive(np.dstack([rgb, a]), E * ins[..., None], x, y, iris=(ix, iy, ir), pupil=(.44, .44), light=(-.26, .12), glow=.75 if k == 0 else .4); cs.append(c_); es.append(e_)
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
PROF = dict(quill=pch([0, .06, .25, .60, .84, .95, 1], [.30, .62, .92, 1., .82, .42, .02]), cov=pch([0, .12, .45, .78, .93, 1], [.55, .84, 1., .86, .46, .02]), lance=pch([0, .15, .40, .75, 1], [.50, .92, 1., .50, .01]), hair=pch([0, .2, .5, 1], [.7, 1., .7, .01]), lock=pch([0, .12, .38, .70, .90, 1], [.55, .90, 1., .60, .22, .01]))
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
HUG, OUT = [], []
def hug(p, d, L_, w, pal_, bone, prof='cov', off=.004, lift=.014, m=7, nx=5, mirror=True, side=0., near=False):
    """A feather that lies on the body and lifts a little at its tip; all of them are laid down together in lay()."""
    n = grads(K.base, np.asarray(p, float)[None])[0]; d = V(*d)
    if bone == 'head' and not near and np.linalg.norm(np.asarray(p) + unit(d) * L_ * .55 - EO) < 1.62 * ez: return
    if bone == 'head' and not near and np.linalg.norm(np.asarray(p) + unit(d) * L_ - EO) < 1.30 * ez: L_ = L_ * .6
    d = unit(d - n * (d @ n)); q = np.cross(d, n); t = along(m); X = np.linspace(-1, 1, nx); C = p + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; W = PROF[prof](t) * w; HUG.append((np.stack([C + q * (W * x)[:, None] for x in X]), np.stack([off + lift * t ** 1.6 + .10 * W * (1 - x * x) - min(.014, .17 * L_) * (1 - smooth(0, .38, t)) for x in X]), t, X, pal_, bone, mirror))
def lay():
    P = np.concatenate([g[0].reshape(-1, 3) for g in HUG]); O = np.concatenate([g[1].ravel() for g in HUG]); i = 0
    for _ in range(4): P = P - grads(K.base, P) * np.clip(field(K.base, P), -.05, .05)[:, None]
    P = P + grads(K.base, P) * O[:, None]
    for G, _, t, X, pal_, bone, mir in HUG:
        k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k
        if bone == 'head':   # nothing may lie over the eye, and what was torn across the edge of its socket is left out
            y9 = (g.reshape(-1, 3) - EO) / ez; h9 = lambda q: np.linalg.norm(np.diff(q, axis=0), axis=1).max()
            if ((np.hypot(y9 @ eu / 1.20, y9 @ ev / .86) < 1.) & (np.abs(y9 @ ed) < 1.6)).any() or h9(g[len(X) // 2]) > 2.2 * h9(G[len(X) // 2]) + .001 or h9(g[:, len(t) // 2]) > 2.2 * h9(G[:, len(t) // 2]) + .001: OUT.append(1); continue
        sheet(g, t, X, grads(K.base, g[len(X) // 2, len(t) // 2][None])[0], pal_, bone, mir, False)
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
for j_, (rr_, n_, l_, w_) in enumerate(((1.86, 23, .040, .0082), (1.60, 21, .034, .0070), (1.36, 19, .028, .0058))):   # small feathers lie round the eye like the rays of a sleepy sun and run into the big ones
    for i in range(n_):
        a = 2 * pi * (i + .5 * (j_ % 2)) / n_; e = eu * np.cos(a) + ev * np.sin(a) * .92; p = EO + e * rr_ * ez + ed * .03
        for _ in range(8): p = p - grads(K.base, p[None])[0] * field(K.base, p[None])[0]
        if K.hp(p[None])[0, 2] > .200 or np.linalg.norm(p - EO) > 2.6 * ez or p[0] < .012: continue
        hug(p, e * .8 + V(0, -.12, -.62), l_ * H * 1.25, w_ * H * 1.25, 'head', 'head', 'lance', off=.0025, lift=.004, m=6, nx=3, near=True)
for j_, (dx, dy, l_) in enumerate(((1., .30, .046), (.80, .62, .052), (.52, .92, .058), (.24, 1.05, .062))):   # the bony brow wears small feathers too, four rows from the lid up to the crown
    C = sm(*BRW)
    for i in range(13):
        t = (i + .5 * (j_ % 2)) / 13; k_ = int(t * 59); c0 = C[k_]; T_ = unit(C[min(59, k_ + 3)] - C[max(0, k_ - 3)]); p, n = K.hit(V(c0[0] * .45, c0[1] - .016 * H, c0[2]), V(dx, dy, .05), .22)
        if p[0] < .010: continue
        hug(p, T_ + V(.06, .16 - .10 * j_, -.25), l_ * H, .0105 * H, 'head', 'head', 'lance', off=.0025, lift=.005, m=7, nx=3, near=True)
for i, (t, L_, r_, w_) in enumerate(((.15, .078, .04, .0104), (.26, .092, .07, .0114), (.37, .104, .10, .0120), (.48, .113, .13, .0122), (.59, .119, .15, .0122), (.70, .120, .17, .0118), (.81, .114, .17, .0112), (.92, .100, .15, .0104))):
    C = sm(*BRW); p = C[int(t * 59)]; d = unit(C[min(59, int(t * 59) + 4)] - C[max(0, int(t * 59) - 4)]); q, n = K.hit(p, V(.45, 1, .3), .2); quill([q - n * .004, q + (d * .40 + V(.05, .10, -.05)) * L_ * H, q + (d * .80 + V(.08, .08 - r_ * .2, -.14)) * L_ * H, q + (d * 1.1 + V(.10, -.14 - r_ * .4, -.30)) * L_ * H * 1.05], (.5, .8, .4), w_ * H, 'brow', 'head', 'lance', m=10, nx=3)
rg = np.random.default_rng(4)
for r_, (y, z, n_, L_, amx) in enumerate(((-.150, -.130, 9, .270, 1.5), (-.142, -.095, 9, .290, 1.42), (-.133, -.055, 9, .285, 1.30), (-.120, -.010, 8, .260, 1.12), (-.105, .040, 7, .215, .95), (-.092, .085, 6, .165, .80), (-.090, .125, 5, .118, .60))):
    for k in range(n_):
        a = amx * (k + (.5 if r_ % 2 else 0.)) / (n_ - .5); p, n = K.hit(h(0, y + .06, z), V(np.sin(a), -np.cos(a) * 1., .12), .5); mid = a < .02; p[0] *= not mid; L = L_ * H * rg.uniform(.90, 1.08) * lerp(1.26, .72, smooth(0, 1., a / 1.3)); dr = unit(V(.30 * np.sin(a), -1., .34 - .05 * r_)); sw = V(-.50 * np.sin(a) + .05 * np.sin(k * 5. + r_ * 2), 0, .05) * L * .5
        quill([p + dr * L * q + V(0, -.10, -.30) * L * q * q + sw * q * q + n * (.028 * np.sin(pi * q) - .006 * (q == 0)) for q in (0, .33, .67, 1.)], n + V(0, .1, .3), (.0142 - .0010 * r_) * H * rg.uniform(.75, 1.25), 'beard', 'neck' if r_ < 3 else 'jaw' if r_ > 4 else 'head', 'lock', camber=.40, m=9, nx=3, mirror=not mid)

# ------------------------------------------------------------------ body feathers, trousers
CL = [N0 - V(0, .02, 0), c0 + fw * .05, c0 - fw * .22, T0]
rows(CL, np.linspace(.02, .97, 11), pi, .27, lambda t, a: lerp(.150, .120, smooth(.8, 1., t)), .036, 'body', lambda p: 'chest' if p[2] > .02 else 'spine' if p[2] > -.14 else 'hips', amin=0., lift=.016)
for t, L_ in ((.12, .13), (.34, .13), (.56, .13), (.78, .13)):
    for i in range(9): a = 2 * pi * (i + .5 * (int(t * 9) % 2)) / 9; q = lerp(LEG[1] + V(0, .05, -.02), LEG[2] + V(0, .02, 0), t); p, n = K.hit(q, V(np.sin(a), 0, np.cos(a)), .3); hug(p, LEG[2] - LEG[1] + V(0, -.1, 0), L_ * (1.15 - .25 * t), .037 * (1.05 - .3 * t), 'leg', 'bbR', 'lance', .003, .018)
for j_, t in enumerate((-.02, .20, .42, .64, .86)):
    for i in range(11): a = 2 * pi * (i + .5 * (j_ % 2)) / 11; T = unit(LEG[1] - LEG[0]); u = unit(np.cross(T, V(1, 0, 0))); q = lerp(LEG[0], LEG[1], t); p, n = K.hit(q, u * np.cos(a) + V(np.sin(a), 0, 0), .4); hug(p, T + V(0, -.1, 0), .135, .046, 'leg', 'baR', 'lance', .003, .018)
lay()
# ------------------------------------------------------------------ the wings: an open book. The arm is its back, the feathers are its pages
ARM = catmull([WG[0] + V(-.03, -.03, .01), WG[0], WG[1], WG[2], WG[3]], 160); AT_ = unit3(np.gradient(ARM, axis=0)); arm = lambda t: ARM[int(np.clip(t, 0, 1) * 159)]; WN = unit(np.cross(WG[2] - WG[0], V(1, 0, 0))); WN = WN if WN[2] > 0 else -WN
wb_ = lambda t: 'waR' if t < .34 else 'wbR' if t < .70 else 'wcR'
def pdir(t): a = np.radians(np.interp(t, [0., .15, .35, .55, .75, 1.], [-84, -64, -38, -14, 14, 58])); return unit(V(np.cos(a), np.sin(a), 0) - WN * (V(np.cos(a), np.sin(a), 0) @ WN) + WN * -.10)
PROF['page'] = pch([0, .04, .56, .66, .78, .90, .965, 1], [.90, 1., 1.02, .96, .80, .50, .22, .01]); PROF['ribbon'] = pch([0, .5, .90, 1], [.8, .9, 1.15, .02]); PROF['leaf'] = pch([0, .04, .92, .97, 1], [.92, 1., 1.02, .98, .92])
rw = np.random.default_rng(12); NP = 9
for i in range(NP):
    t = lerp(.10, .985, i / (NP - 1)); p, d = arm(t), pdir(t); L_ = np.interp(t, [0, .3, .6, .85, 1], [.60, .72, .80, .84, .86]); w = np.interp(t, [0, .3, 1], [.070, .086, .082]); bend_ = lambda q, k=1.: WN * (.085 * np.sin(pi * q ** .8) * k) - WN * .13 * q ** 2.4 + V(0, -.05, 0) * q ** 2 * (1 - .5 * t); o = WN * (.012 - .0030 * i)
    quill([p + o + d * L_ * q + bend_(q) for q in (0, .25, .5, .75, 1.)], (WN, unit(WN + d * .25)), w, f'page{i % 4}', wb_(t), 'page', camber=.10, m=18, nx=7)
    for j, (l2, da, k) in enumerate(((.60, 5., .62), (.55, -6., .25))):  # the leaves that lie behind it
        d2 = unit(d * np.cos(np.radians(da)) + np.cross(WN, d) * np.sin(np.radians(da))); quill([p + o - WN * .011 * (j + 1) + d2 * L_ * l2 * q + bend_(q * l2, k) for q in (0, .33, .67, 1.)], (WN, WN), w * .96, 'leaf', wb_(t), 'leaf', camber=.08, m=8, nx=3)
# short dark feathers in four rows cover the whole arm from the shoulder to the tip; the pages grow out from under them
up_e = lambda t: unit(pdir(t) - AT_[int(np.clip(t, 0, 1) * 159)] * (pdir(t) @ AT_[int(np.clip(t, 0, 1) * 159)]))   # across the arm, towards the pages
for sd in (1, -1):
    for r_, (ac, off, L_, w_, tl) in enumerate(((.030, .012, .250, .036, .08), (.000, .026, .205, .033, .15), (-.030, .036, .160, .030, .26), (-.056, .030, .120, .027, .50))):
        n_ = 18 + r_ * 2
        for i in range(n_):
            t = lerp(-.02, 1., (i + .5 * (r_ % 2)) / (n_ - .5)); k = 1 - .34 * max(t, 0); p, e = arm(t), up_e(t); d = unit(e * (1. - .25 * max(t, 0)) + AT_[int(np.clip(t, 0, 1) * 159)] * (.42 + .35 * max(t, 0))); l = L_ * k * (1. if sd > 0 else 1.25); nn = unit(WN * sd - e * tl); base_ = p + e * ac * k + WN * (sd * off * k - .012)
            ride = lambda q: WN * ((.085 * np.sin(pi * np.clip((ac * k + l * q * (d @ e)) / .74, 0, 1) ** .8) + .012 * (1 - r_ / 4)) if sd > 0 else 0.)
            quill([base_ - d * .018 - nn * .010, base_ + d * l * .35 + nn * .010 + ride(.35), base_ + d * l * .72 + nn * .012 + ride(.72), base_ + d * l + nn * .004 + ride(1.)], (nn, unit(nn + WN * sd * .6)), w_ * k, 'mco' if r_ % 2 == 0 else 'lco', wb_(t), 'lance', camber=.34, m=8, nx=3, back=False)
# short cape of pointed feathers over neck and shoulders, where the cloak hangs from
for r_, (v0, L_, w_, off) in enumerate(((.66, .300, .040, .010), (.44, .270, .038, .018), (.22, .235, .034, .026))):
    n_ = 9 - r_
    for i in range(n_ + 1):
        a = lerp(.0, 2.05 - .1 * r_, (i + .5 * (r_ % 2)) / n_); q = lerp(N0 + V(0, .01, -.02), N1, 1 - v0); T = unit(N1 - N0); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; p, n = K.hit(q, u * np.cos(a) + V(np.sin(a), 0, 0), .5); mid = np.sin(a) < .03; p[0] *= not mid; dr = unit(-T * .80 + n * .20 + V(.20 * np.sin(a), -.45 * abs(np.sin(a)) ** .5, -.30 * (1 + np.cos(a)) / 2)); dr[0] *= not mid; quill([p - n * .010, p + dr * L_ * .35 + n * (.022 + off * .5), p + dr * L_ * .72 + n * (.030 + off * .4) + V(0, -.008, 0), p + dr * L_ + V(0, -.030, 0) + n * (.018 + off * .3)], (n, n + V(0, .4, 0)), w_, 'cape', 'chest', 'lance', m=7, mirror=not mid, back=True)
# tail and train: long quills that lose their edge and end as ink
def drop(c, r, bone, d=(0, -1, 0), st_=1.6, mirror=False):
    """A drop of ink, round in front, drawn out behind."""
    d = unit(V(*d)); u = unit(np.cross(d, V(.3, .1, 1))); w = np.cross(d, u); a = np.linspace(0, pi, 7); m = 7; q = np.arange(m) / m * 2 * pi; rad = np.sin(a) * np.where(a < pi / 2, 1., np.sin(a) ** .9); z = np.cos(a) * np.where(a < pi / 2, 1., st_); v = (V(*c) + d * (z[:, None, None] * r) + (u * np.cos(q)[None, :, None] + w * np.sin(q)[None, :, None]) * (rad[:, None, None] * r)).reshape(-1, 3); f = np.array([x for i in range(6) for j in range(m) for x in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); e = v[f[m * 5]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - V(*c)) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(1 - a / pi, m) * .8 + .1 + 2 * K.T('ink'), np.tile(q / (2 * pi), 7)]), 8, bone, mirror))
for i in range(4): a = np.radians(5. * i); d = unit(unit(-fw + V(0, -.42, 0)) * np.cos(a) + V(np.sin(a), 0, 0)); L = .78 - .055 * i; p = T0 + fw * .06 + V(.013 * i, .020 - .005 * i, 0); quill([p, p + d * L * .5 + V(0, .012, 0), p + d * L + V(.02 * i, .055, -.02)], (.1 * i, 1, -.3), .056, f'tail{i % 4}', 'tail0', 'quill', mirror=i > 0, m=13)
for i, (x0, z0, L, a, w) in enumerate(((.030, -.115, 1.02, 4, .046), (.080, -.090, .98, 12, .046), (.125, -.050, .92, 21, .044), (.165, .000, .84, 31, .042), (.195, .050, .74, 42, .038))):  # the train: hangs from the shoulders down his back like an old gown
    p, n = K.hit(V(x0, 1.12, z0), V(x0 * 2.2, 1., -.6), .5); a = np.radians(a); out = V(np.sin(a), 0, -np.cos(a)); C = [p - n * .012, p + out * .11 + V(0, -.05, 0), p + out * .235 + V(0, -.36 * L, 0), p + out * .275 + V(0, -.72 * L, 0), p + out * (.36 + .10 * (i % 2)) + V(0, -.98 * L, 0)]; quill(C, (unit(out + V(0, .5, 0)), unit(out + V(0, .15, 0))), w, f'gown{i % 4}', 'spine', 'quill', camber=.14, m=17, nx=5)

# ------------------------------------------------------------------ feet: tubes of their own, because the two feet do different things
def tube(P, R_, up, pal_, bone, seg=12, mirror=False, closed=False, flat=1., pad=0.):
    P = np.asarray(P, float); n = len(P); T = unit3(np.roll(P, -1, 0) - np.roll(P, 1, 0)) if closed else unit3(np.gradient(P, axis=0)); up = np.broadcast_to(up, P.shape); U = unit3(up - T * (T * up).sum(1, keepdims=True)); S_ = np.cross(T, U); a = np.arange(seg) / seg * 2 * pi; R_ = np.broadcast_to(R_, n); low = np.clip(-np.cos(a), 0, 1) ** 2; PD = np.broadcast_to(pad, n)
    v = (P[:, None] + (U[:, None] * (np.cos(a) * flat)[None, :, None] + S_[:, None] * np.sin(a)[None, :, None]) * (R_[:, None] * (1 + PD[:, None] * low[None]))[..., None]).reshape(-1, 3); m = n if closed else n - 1; f = np.array([q for i in range(m) for j in range(seg) for k, h_ in (((j + 1) % seg, ((i + 1) % n) * seg),) for q in ([i * seg + j, i * seg + k, h_ + j], [i * seg + k, h_ + k, h_ + j])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - np.repeat(P[:m], 2 * seg, 0))).sum() > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, .9995, n), seg) + 2 * K.T(pal_), np.tile(np.abs(np.where(a > pi, 2 * pi - a, a)) / pi, n)]), 8, bone, mirror))
def toe(pts, claw, up, r, bone, to=lambda p: p, rt=lambda v: v):
    """One toe: bulging joints on top, soft pads below, and a claw that grows out of the last one."""
    C = catmull([V(*p) for p in pts], 25); t = np.linspace(0, 1, 25); bump = np.exp(-((t - .33) / .055) ** 2) + np.exp(-((t - .68) / .05) ** 2) + .7 * np.exp(-((t - .97) / .05) ** 2); R_ = r * (1.06 - .30 * t) * (1 + .15 * bump); R_[-1] *= .72; tube([to(p) for p in C], R_, rt(V(*up)), 'toe', bone, pad=.22 * (1 - np.clip(bump, 0, 1))); K.hard2([to(p) for p in (C[-3], *[V(*q) for q in claw])], [r * .60, r * .62, r * .40, r * .04], 'claw', bone, False, n=12, seg=9, up=tuple(rt(V(*up))))
# the back of each book: leather over the arm, hidden below the feathers
for i0, i1, bn_ in ((8, 58, 'waR'), (56, 114, 'wbR'), (112, 158, 'wcR')): q = np.arange(i0, i1 + 1, 3); tube(ARM[q] - WN * .020, np.interp(q, [0, 159], [.040, .020]), WN, 'mco', bn_, seg=12, mirror=True)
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
RR, BW = .690, .088; nR = unit(V(-.10, .90, .30)); uR = unit(V(0, 0, 1) - nR * nR[2]); sR = np.cross(uR, nR); CTR = V(.0, .930, .040); F_ = where('bdR'); W0 = world('chest'); inv = lambda p: AT['chest'] + W0.T @ (p - where('chest')); B('ring0', 'chest', inv(CTR)); PAR, AT = BN(); put('ring0', np.eye(3)); back_ = lambda p: AT['ring0'] + (p - CTR)
fr_ = unit(F_ - CTR); WF = world('bdR'); foot_ = lambda p: AT['bdR'] + WF.T @ (p - F_); oR = -unit(V(.30, .25, 1.)); nF = unit(V(.36, .85, -.30) - oR * (V(.36, .85, -.30) @ oR)); tR = np.cross(nF, oR); g3 = lambda o, n, t: F_ - oR * o + nF * n + tR * t
print('ankle', F_.round(3), 'ring centre', CTR.round(3))
for k, l in ((-1., .94), (.0, 1.06), (1., .96)): toe([g3(-.004, .006, k * .012), g3(.034 * l, .042, k * .044), g3(.088 * l, .046, k * .072), g3(.130 * l, .022, k * .080)], [g3(.144 * l, .010, k * .080), g3(.158 * l, -.010, k * .076), g3(.156 * l, -.032, k * .072)], nF, .0185, 'bdR', foot_, lambda v: WF.T @ v)
toe([g3(-.004, -.006, 0), g3(.026, -.044, .004), g3(.066, -.062, .008), g3(.098, -.056, .010)], [g3(.111, -.050, .011), g3(.126, -.038, .012), g3(.132, -.020, .012)], -nF, .0195, 'bdR', foot_, lambda v: WF.T @ v)
circ = lambda r, a: CTR + (sR * np.cos(a) + uR * np.sin(a)) * RR
arc_ = lambda a0, a1, r=.8, cx=0., cy=0., n=13: [(cx + r * np.cos(np.radians(q)), cy + r * np.sin(np.radians(q))) for q in np.linspace(a0, a1, n)]
spir = lambda n=17: [((.10 + .72 * q) * np.cos(9.6 * q + 1.), (.10 + .72 * q) * np.sin(9.6 * q + 1.)) for q in np.linspace(0, 1, n)]
drop_ = [(.58 * np.sin(q) * np.sin(q / 2) ** 1.3, .88 * np.cos(q)) for q in np.linspace(0, 2 * pi, 15)[:-1]];
SG = {}
def frame(a):
    c = CTR + (sR * np.cos(a) + uR * np.sin(a)) * RR; n = unit(c - CTR); p = np.degrees(np.arctan2(n[0], n[2])) - 20.; p = (p + 180) % 360 - 180; p = np.sign(p) * (abs(p) * .45 if abs(p) < 100 else 180 - (180 - abs(p)) * .45) + 20.; n = V(np.sin(np.radians(p)), 0, np.cos(np.radians(p))); n = unit(n - nR * (n @ nR)); return c, n, nR, np.cross(nR, n)
def blob(c, r, bone, pal_='rune', mirror=False):
    n, m = 6, 7; a, q = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3) * r + V(*c); f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; K.parts.append(((v, np.array(f), np.c_[np.full(len(v), .6 + 2 * K.T(pal_)), np.zeros(len(v))]), 8, bone, mirror))
def at_sign(x, y, a):
    if a in SG: c, n, up_, lt, s_, to_ = SG[a]; return to_(c + (lt * x + up_ * y) * s_)
    c, n, up_, lt = frame(a); return back_(c + (lt * x + up_ * y) * BW * .78)
def nrm_(a): return SG[a][1] if a in SG else frame(a)[1]
def scl(a): return (SG[a][4] if a in SG else BW * .78) / .050
def star(x, y, r, a):
    """A small star with eight straight rays, pillow-shaped."""
    n_ = nrm_(a); P = [(x + r * (1.06 if k % 2 == 0 else .52) * np.sin(k * pi / 8), y + r * (1.06 if k % 2 == 0 else .52) * np.cos(k * pi / 8)) for k in range(16)]; v = [at_sign(*p, a) for p in P] + [at_sign(x, y, a) + n_ * .012 * scl(a), at_sign(x, y, a) - n_ * .012 * scl(a)]; f = [q for k in range(16) for q in ([k, (k + 1) % 16, 16], [(k + 1) % 16, k, 17])]; v = np.array(v); f = np.array(f); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ n_ > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(18, .5) + 2 * K.T('rune'), np.zeros(18)]), 8, BONE(a), False))
BONE = lambda a: SGB.get(a, 'ring0'); SGB = {}
def moon(x0, y0, r, turn_, a): n = 13; q = np.linspace(-1, 1, n); th = np.radians(turn_ + 118 * q); tube([at_sign(x0 + r * np.cos(t), y0 + r * np.sin(t), a) for t in th], (.0012 + .0120 * r / .8 * (1 - q ** 2) ** .8) * scl(a), nrm_(a), 'rune', BONE(a), seg=6)
def line(P, a, r=.0062, closed=False): m = len(P); tube([at_sign(x, y, a) for x, y in P], (r if closed else r * (1 - .72 * np.abs(np.linspace(-1, 1, m)) ** 3)) * scl(a), nrm_(a), 'rune', BONE(a), seg=5, closed=closed)
def bead(x, y, a, r=.0098): blob(at_sign(x, y, a), r * scl(a), BONE(a))
NL_ = 5
SIGNS = [lambda a: moon(.10, 0, .80, 180, a), lambda a: star(0, 0, .98, a), lambda a: (line(arc_(0, 360, .62, n=15)[:-1], a, .0060, True), bead(0, 0, a, .0090)), lambda a: [bead(.66 * np.sin(q), .66 * np.cos(q), a, .0078) for q in np.arange(6) * pi / 3], lambda a: (moon(0, .12, .74, 270, a), bead(0, .42, a, .0090)), lambda a: (bead(.42, .46, a, .0115), [line([(.42 - .30 * k, .46 - .30 * k) , (-.10 - .22 * k, .20 - .42 * k), (-.62 - .05 * k, -.42 - .20 * k)], a, .0050) for k in (0, 1)]), lambda a: [bead(x, y, a) for x, y in ((-.62, -.40), (0, .52), (.62, -.40))], lambda a: line(spir(), a, .0056), lambda a: line(drop_, a, .0060, True), lambda a: (moon(-.10, 0, .74, 0, a), [bead(-.30, y, a, .0078) for y in (-.32, .32)])]
for i in range(NL_): SIGNS[(0, 2, 1, 8, 4)[i]](2 * pi * i / NL_ + .1)
tube([back_(circ(RR, q)) for q in np.linspace(0, 2 * pi, 120, endpoint=False)], .0042, (0, 1, 0), 'rune', 'ring0', seg=6, closed=True)   # one clean gold ring, five signs on it, no crumbs
# the star he has just picked out of the air, held out to you between his claws
a = 200.; c = F_ - oR * .204 + nF * .010; SG[a] = (c, -oR, nF, np.cross(nF, -oR), .074, foot_); SGB[a] = 'bdR'; star(0, 0, 1.05, a)
# books that follow him and open by themselves; the big one over his head opens on another sky
def solid(P, tri, pal_, bone, t=.5):
    """Flat sides: every triangle gets its own corners and looks outwards."""
    P = np.asarray(P, float); m = P.mean(0); v = []
    for q in tri: p = P[list(q)]; v += list(p if np.cross(p[1] - p[0], p[2] - p[0]) @ (p.mean(0) - m) > 0 else p[::-1])
    K.parts.append(((np.array(v), np.arange(len(v)).reshape(-1, 3), np.c_[np.full(len(v), t) + 2 * K.T(pal_), np.full(len(v), .5)]), 8, bone, False))
BOX = [(0, 1, 2), (1, 3, 2), (4, 5, 6), (5, 7, 6), (0, 1, 4), (1, 5, 4), (2, 3, 6), (3, 7, 6), (0, 2, 4), (2, 6, 4), (1, 3, 5), (3, 7, 5)]
def book(c, h_, al, look, up_, bone, sky=False, dal=0.):
    """An open book. al: how far each cover is folded up towards the reader; look: where its pages face."""
    z_ = unit(V(*look)); y_ = unit(V(*up_) - z_ * (V(*up_) @ z_)); x_ = np.cross(y_, z_); c = V(*c); w = .74 * h_; th = .035 * h_; pt = .085 * h_; B(bone, 'chest', c); L = lambda u, y, n, sg, ca, sa: c + (x_ * sg * (u * ca - n * sa) + z_ * (u * sa + n * ca)) + y_ * y
    for sg in (1, -1):
        a = np.radians(al + sg * dal); g = lambda u, y, n: L(u, y, n, sg, np.cos(a), np.sin(a)); E = [g(u, y, n) for u in (.02 * h_, w) for y in (-h_ / 2, h_ / 2) for n in (-th, 0.)]; solid(E, BOX, 'back', bone, .3)
        tube([g(w, y, -th / 2) if k == 0 else p for k, (y, p) in enumerate(((-h_ / 2, 0), (0, g(w, h_ / 2, -th / 2)), (0, g(.03 * h_, h_ / 2, -th / 2)), (0, g(.03 * h_, -h_ / 2, -th / 2))))], .019 * h_, x_, 'hoop', bone, seg=5, closed=True)
        U = np.linspace(0, 1, 9); top = pt * (.30 + 1.25 * np.sin(pi * np.clip(U, 0, 1) ** .55) ** .8 * (1 - .45 * U)) ; top[-1] = pt * .55; e = .455 * h_; uu = lerp(.0, w * .955, U)
        for y in (-e, e): P = [g(u, y, n) for u, n in zip(uu, top)] + [g(u, y, 0.) for u in uu]; solid([*P, g(w / 2, 0, pt * .4)], [q for i in range(8) for q in ((i, i + 1, 9 + i), (i + 1, 10 + i, 9 + i))], 'leaf', bone, .9)
        solid([g(uu[-1], -e, top[-1]), g(uu[-1], e, top[-1]), g(uu[-1], -e, 0), g(uu[-1], e, 0), g(0, 0, 0)], [(0, 1, 2), (1, 3, 2)], 'leaf', bone, .9)
        Y = np.linspace(-e, e, 5); v = np.array([g(u, y, n) for u, n in zip(uu, top) for y in Y]); f = np.array([q for i in range(8) for j in range(4) for q in ([i * 5 + j, (i + 1) * 5 + j, i * 5 + j + 1], [i * 5 + j + 1, (i + 1) * 5 + j, (i + 1) * 5 + j + 1])]); E = v[f[20]]; nn = z_ * np.cos(a) - x_ * sg * np.sin(a); f = f if np.cross(E[1] - E[0], E[2] - E[0]) @ nn > 0 else f[:, ::-1]
        K.parts.append(((v, f, np.c_[np.tile(np.linspace(.02, .98, 5), 9) + 2 * K.T('bsky' if sky else 'bpage'), np.repeat(U * .98 + .01, 5)]), 8, bone, False))
        if sky:  # one leaf is just turning by itself
            if sg > 0: b2 = np.radians(al + 38); g2 = lambda u, y, n: L(u, y, n, 1, np.cos(b2), np.sin(b2)); quill([g2(.02 * h_, 0, pt * .4), g2(w * .33, 0, pt * 1.5), g2(w * .66, 0, pt * 1.7), g2(w * .96, 0, pt * .7)], (nn, nn), e, 'leaf', bone, 'leaf', camber=0., mirror=False, m=9, nx=3)
    tube([c + y_ * y - z_ * th * .4 for y in (-h_ / 2, 0, h_ / 2)], .050 * h_, x_, 'back', bone, seg=8)
    for y in (-.30, 0, .30): tube([c + y_ * h_ * (y + d) - z_ * th * .4 for d in (-.02, .02)], .062 * h_, x_, 'hoop', bone, seg=8)
view = V(np.sin(np.radians(30)), 0, np.cos(np.radians(30)))
book((.02, 2.10, -.02), .50, 14, view + V(0, -.42, 0), (.05, 1, 0), 'orb7', sky=True)
# the signs stream out of the sky book in two long bows and sink into the pages of his wings
B('veil0', 'chest', V(.02, 2.0, .1)); rs = np.random.default_rng(5); a = 300.
for sg in (1, -1):
    C = catmull([V(sg * .06, 2.06, .10), V(sg * .22, 2.22, .24), V(sg * .46, 2.30, .26), V(sg * .74, 2.16, .16), (arm(.78) + pdir(.78) * .30 + WN * .05) * V(sg, 1, 1)], 100)
    for i, (t, k, sz) in enumerate(((.10, 6, .024), (.26, 1, .032), (.42, 0, .040), (.58, 2, .046), (.74, 7 if sg > 0 else 8, .052), (.92, 1 if sg < 0 else 4, .058))): n_ = unit(view + V(0, .1, 0)); SG[a] = (C[int(t * 99)], n_, V(0, 1, 0), np.cross(V(0, 1, 0), n_), sz, lambda q: q); SGB[a] = 'veil0'; SIGNS[k](a); a += 1
    tube(C, .0030 * smooth(0, .1, np.linspace(0, 1, 100)) * (1 - .6 * np.linspace(0, 1, 100)) + .0008, (0, 1, 0), 'rune', 'veil0', seg=5)   # one fine thread of ink light carries them
# ------------------------------------------------------------------ colour
def scutes(A):
    """The plates of the leg: rings down the shank and over the toes."""
    y = A[:, 1]; s_ = np.where(y > .10, y / .030, np.hypot(A[:, 0] - LEG[3][0], A[:, 2] - LEG[3][2]) / .020); return np.abs(s_ % 1 - .5) * 2
def m_shank(A, N, q, P): on = smooth(.475, .435, A[:, 1]) * (A[:, 0] < .40); e_ = scutes(A); return on, mix(hexc('#3a3548'), hexc('#1a1724'), smooth(.70, .95, e_) * .9 + .25 * smooth(.2, .02, A[:, 1])), 0.
def m_socket(A, N, q, P): d = np.linalg.norm(A - EO, axis=1) / ez; return smooth(2.0, 1.2, d) * .9, '#1a1629', 0.
def m_brow(A, N, q, P): f = noise3(A * V(1, 1, .25), 150., 2); d = np.linalg.norm(A - EO, axis=1) / ez; return smooth(3.4, 2.4, d) * smooth(.45, .62, f) * .8, '#37306a', 0.   # fine down on the bare skin, so that it never looks like rubber
K.coat('#171426', '#15121f', '#1b2036', 'soft', .05, .6, marks=[m_shank, m_socket, m_brow], nose=None, tone=.18, rough=.80)
base_hard, base_skin = K._hard, K._skin
def skin(P, N): c, hm, r, e_ = base_skin(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; on = smooth(.475, .435, A[:, 1]) * (A[:, 0] < .40); return c, hm - .0022 * on * smooth(.80, 1., scutes(A)), r, e_
def signsdf(u, v, kind):
    """His own signs: moon, star, ring with a dot, three dots, drop, ring of six dots, cup moon with a dot. Below zero is ink; the size is one."""
    rr = np.hypot(u, v); an = np.arctan2(u, v); st = np.abs(((an / (pi / 4)) % 1) - .5) * 2; Rs = 1 / lerp(1 / .56, 1 / 1.16, st); Dr = .66 * (1 + .62 * np.clip(np.cos(an), 0, 1) ** 7); q = ((an / (pi / 3)) % 1 - .5) * pi / 3
    return np.choose(kind, [np.maximum(rr - 1., .82 - np.hypot(u - .46, v)), (rr - Rs) * .7, np.minimum(np.abs(rr - .78) - .15, rr - .24), np.minimum(np.minimum(rr, np.hypot(u, v - .82)), np.hypot(u, v + .82)) - .27, np.abs(rr - Dr) - .14, np.hypot(rr * np.cos(q) - .80, rr * np.sin(q)) - .24, np.minimum(np.maximum(np.hypot(u, v + .1) - 1., .84 - np.hypot(u, v - .38)), np.hypot(u, v - .52) - .25)])
def script(X, s_, L_, W_, no):
    """A written page: soft lines of handwriting; every second page has one large sign that shines through them."""
    x, y = X * W_, s_ * L_; ln = .0270; row = np.floor(y / ln); rn = np.modf(np.abs(np.sin(row * 12.9898 + no * 37.7) * 43758.5453))[0]; word = noise3(np.c_[x, row * .37, 0 * x + no], 26., 1)
    sd = np.maximum(np.maximum((np.abs(y - (row + .5) * ln) / .0030 - 1.) * .30, (.40 - word) * 5.), (np.abs(x) - W_ * (.60 + .22 * rn)) / .004)
    big = np.full(len(x), 9.); near = np.zeros(len(x))
    if no % 2 == 0: U, V_ = x / .062, (y - .290) / .062; k = (0, 0, 1, 1)[no]; z = np.hypot(U, V_) < 1.6; big = np.where(z, signsdf(U, V_, np.full(len(x), k)), big); near = np.maximum(near, z * 1.)
    return np.where(near > 0, big, sd), near
def hard(k, P, sv, N, ed_):
    """Feathers: ink, a sheen that wanders from violet to petrol, fine barbs, and on the long ones the gold writing: notches across the shaft."""
    x01 = np.clip(K.sidev, 0, 1); names = list(K.pi); i = np.floor(sv / 2 + 1e-4).astype(int) if k == 8 else 0; fea = np.isin(i, [K.pi[n] for n in names if K.pals[n].get('q')]) if k == 8 else np.zeros(len(P), bool); keep = K.sidev; K.sidev = np.where(fea, np.abs(2 * x01 - 1), x01); c, hm, r, e_ = base_hard(k, P, sv, N, ed_); K.sidev = keep
    if k != 8: return c, hm, r, e_
    t = np.clip(sv - 2 * i, 0, 1)
    for n in names:
        q = K.pals[n].get('q'); z = i == K.pi[n]
        if n == 'beak' and z.any(): l = np.sin(P[z, 2] * 210 + P[z, 1] * 90); y = K.hp(P[z]); c[z] = c[z] * (1 + .10 * l)[:, None]; c[z] = mix(c[z], hexc('#6a6480'), smooth(.5, 1., N[z, 1]) * .30); sl = np.hypot((y[:, 2] - .245) / .030, (y[:, 1] - .022) / .0075); c[z] = c[z] * (1 - .8 * smooth(1.2, .7, sl))[:, None]
        if n == 'toe' and z.any(): e2 = np.abs((t[z] * 11) % 1 - .5) * 2; dk = smooth(.62, .96, e2) * smooth(.62, .40, x01[z]); c[z] = mix(c[z], hexc('#14111d'), dk * .85); hm[z] -= .0016 * dk
        if n[:4] == 'page' and z.any():
            s_, X, Pz = t[z], 2 * x01[z] - 1, P[z]; no = int(n[4]); L_, W_ = .80, .084; edge_ = .60 + .06 * np.sin(X * 3.1 + no * 2.) + .035 * np.sin(X * 11. + no * 5.) + .05 * (noise3(np.c_[X * 5., s_ * 3., 0 * X + no], 1.6, 2) - .5) * 2 - .10 * np.exp(-(X / .10) ** 2); w_ = smooth(-.030, .030, s_ - edge_); barb = .5 + .5 * np.sin((s_ * L_ - np.abs(X) * .030) * 6.283 / .0085)
            pap = mix(hexc('#f8ecd0'), hexc('#ecd6a8'), smooth(.55, 1., np.abs(X)) * .7 + .30 * (noise3(Pz, 26., 3) - .5)); pap = pap * (1 - .30 * smooth(.10, .0, s_))[:, None]; col = pap; sd_, big = script(X, s_, L_, W_, no); inkc = smooth(.10, -.06, sd_) * smooth(edge_ - .035, edge_ - .055, s_) * smooth(.10, .13, s_); col = mix(col, hexc('#7a5aa8'), inkc * (1 - big) * .50); halo = big * smooth(.95, .0, sd_) * smooth(edge_ - .03, edge_ - .08, s_); col = mix(col, hexc('#c7a2ff'), halo ** 1.5 * .50); col = mix(col, hexc('#4a17b8'), inkc * big)
            fe = mix(hexc('#120f1e'), mix(hexc(VIO), hexc('#4c2fd0'), .4), smooth(.45, 1., np.abs(X)) * (.40 + .35 * barb) + .10); shaft = smooth(.050, .022, np.abs(X)) * smooth(.98, .90, s_); fe = mix(fe, hexc('#f0c75a'), shaft * .75); rim = np.exp(-((s_ - edge_) / .020) ** 2); col = mix(col, fe, w_); col = mix(col, hexc('#5a34c8'), rim * .55); c[z] = col; hm[z] = -.0008 * barb * w_ - .0006 * inkc; r[z] = lerp(.80, .42, w_)
            lamp = np.exp(-s_ / .16) * (1 - w_); thru = np.exp(-np.clip(np.abs(Pz[:, 0]) - .18, 0, None) / .34) * np.exp(-s_ / .42) * (1 - w_); e_[z] = mix(hexc('#ffd694'), hexc('#ff9ec0'), smooth(.1, .6, s_)) * ((thru * .50 + lamp * .16) * (1 - inkc * lerp(.55, 1., big)) * (1 - halo * .5))[:, None] + hexc('#7a35ff') * (inkc * big * .50 + halo ** 2 * .10)[:, None] + hexc('#7b4be0') * (rim * .22)[:, None] + pap * (.07 * (1 - w_) * (1 - inkc * big))[:, None] + hexc('#f0c75a') * (w_ * shaft * .25)[:, None]; continue
        if n == 'leaf' and z.any(): s_, X = t[z], 2 * x01[z] - 1; c[z] = mix(hexc('#ead4a8'), hexc('#b99762'), smooth(.80, 1., np.maximum(np.abs(X), s_)) * .8); sd_, bg = script(X, s_, .46, .080, 1); c[z] = mix(c[z], hexc('#6a4a8c'), smooth(.10, -.06, sd_) * (1 - bg) * smooth(.14, .20, s_) * smooth(.94, .88, s_) * .40); e_[z] = hexc('#ffcf7a') * (.26 * np.exp(-s_ / .24))[:, None]; continue
        if n == 'bpage' and z.any(): s_, u_ = t[z], x01[z]; sd_, big = script(u_ * 2 - 1, s_, .30, .110, 2); on = smooth(.10, -.06, sd_) * smooth(.06, .10, s_) * smooth(.94, .90, s_) * smooth(.06, .12, u_) * smooth(.96, .92, u_); c[z] = mix(mix(hexc('#fff6e0'), hexc('#ecd2a0'), smooth(.7, 1., u_) * .7), hexc('#5a2fb0'), on * (1 - big)); c[z] = mix(c[z], hexc('#4a17b8'), on * big); e_[z] = mix(hexc('#ffd892') * .55, hexc('#ffc27a') * .85, np.exp(-u_ / .16)) * (1 - on * lerp(.6, 1., big))[:, None] + hexc('#7a35ff') * (on * big * .45)[:, None]; continue
        if n == 'bsky' and z.any(): c[z] = mix(hexc('#2a1870'), hexc('#120a34'), t[z]); e_[z] = c[z] * .5 + hexc('#ffcf7a') * (.55 * np.exp(-x01[z] / .10))[:, None]; continue
        if n == 'pool' and z.any(): c[z] = mix(hexc('#120c26'), hexc('#3a1f8c'), smooth(.6, .95, t[z]) * .8); e_[z] = hexc('#6a3ae0') * (.30 * smooth(.62, .95, t[z]))[:, None]; continue
        if n == 'back' and z.any(): c[z] = c[z] * (1 + .16 * (noise3(P[z], 60., 3) - .5) * 2)[:, None]; continue
        if not q or not z.any(): continue
        s_, X = t[z], 2 * x01[z] - 1; ax_ = np.abs(X); Pz = P[z]; fid = np.floor(noise3(np.round(Pz * 0) + n.__hash__() % 7, 1., 1) * 0); sh = .5 + .5 * np.sin(Pz[:, 1] * 5.2 + Pz[:, 2] * 3.7 + 1.2); C_ = mix(hexc(VIO), hexc(PET), sh); C_ = mix(C_, hexc(q['rim']), .5); lum = smooth(.46, 1., ax_) * smooth(.10, .45, s_) * (.50 if q['text'] else .82); C_ = C_ if q['text'] else mix(mix(hexc('#6a4fe6'), hexc('#2f8fc0'), sh), hexc(q['rim']), .25); barb = .5 + .5 * np.sin((s_ - ax_ * .16) * 6.283 * (70 if q['text'] else 26)) if n not in ('beard', 'brow') else .5 + .5 * np.sin(X * 11. + 2.2 * noise3(np.c_[X, s_ * 2.5, 0 * X], 2., 2) * 3.) * .6; c[z] = mix(c[z], C_, lum * (.62 + .30 * barb)); c[z] = c[z] * (1 - .16 * barb)[:, None] * (1 - .55 * smooth(.16, .0, s_))[:, None]; hm[z] -= .0007 * barb
        if n in ('beard', 'brow'):   # hair, not horn: fine strands along the lock, dark between them, dull
            st_ = .5 + .5 * np.sin(X * 15. + 2.2 * np.sin(s_ * 5. + Pz[:, 0] * 90.) + Pz[:, 0] * 300.); c[z] = c[z] * lerp(.58, 1.10, st_ ** .8)[:, None] * lerp(.80, 1., smooth(.0, .5, s_))[:, None]; hm[z] = hm[z] + .0010 * st_; r[z] = .86; e_[z] = e_[z] * .6; continue
        if not q['text']: e_[z] = C_ * (lum * .13 + .05 * smooth(.55, 1., s_) * smooth(.3, .9, ax_))[:, None]
        if not q['text']: g = smooth(.10, .03, ax_) * smooth(.95, .75, s_); c[z] = mix(c[z], hexc('#3f3770'), g * .7); continue
        # his night script: one sign to a cell, strung on the shaft; u across, v along the feather, in sign sizes
        fam, no = n[:-1], int(n[-1]);  L_, W_ = (.50, .052) if fam != 'gco' else (.26, .048); CE, RS = .064, .0135; y = s_ * L_; cell = np.floor(y / CE); kind = ((cell * 3 + no * 5 + K.pi[n] // 4) * 7 % 11 % 7).astype(int); u, v = X * W_ / RS, (y - (cell + .5) * CE) / RS; rr = np.hypot(u, v); an = np.arctan2(u, v); st = np.abs(((an / (pi / 4)) % 1) - .5) * 2; Rs = 1 / lerp(1 / .56, 1 / 1.16, st)
        Dr = .66 * (1 + .62 * np.clip(np.cos(an), 0, 1) ** 7); sd_ = np.choose(kind, [np.maximum(rr - 1., .82 - np.hypot(u - .46, v)), (rr - Rs) * .7, np.minimum(np.abs(rr - .78) - .15, rr - .24), np.minimum(np.minimum(np.hypot(u, v), np.hypot(u, v - .82)), np.hypot(u, v + .82)) - .27, np.abs(rr - Dr) - .14, np.hypot(rr * np.cos(((an / (pi / 3)) % 1 - .5) * pi / 3) - .80, rr * np.sin(((an / (pi / 3)) % 1 - .5) * pi / 3)) - .24, np.minimum(np.maximum(np.hypot(u, v + .1) - 1., .84 - np.hypot(u, v - .38)), np.hypot(u, v - .52) - .25)])
        sign = smooth(.07, -.05, sd_); stem = smooth(.0022, .0011, ax_ * W_) * smooth(1.42, 1.58, np.abs(v)); on = np.maximum(sign, stem) * smooth(.12, .20, s_) * smooth(.95, .88, s_); c[z] = mix(c[z], hexc(GOLD), on); e_[z] = hexc(GOLD) * (on * .32)[:, None]; hm[z] = hm[z] * (1 - on) - .0012 * on
    return c, hm, r, e_
K._hard, K._skin = hard, skin; K.shade = (.42, .40, .66)
from wonder import wonder
wonder(K, sky='chart', window=['bsky'], colors=['#140b3a', '#6a3fd8', '#ffdf9a'], ends=[(f'gown{i}', .72) for i in range(4)], shed=[f'page{i}' for i in range(4)], into='paper', power=(.02, 2.10, .10), reach=.27, flow=[(f'gown{i}', .5) for i in range(4)], trace='light')
if __name__ == '__main__': K.save(tris=25000)
