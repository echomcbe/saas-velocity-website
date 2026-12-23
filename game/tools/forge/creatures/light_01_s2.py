"""LIGHT 1, second stage. SOLMANE, who practises being a king.
Power: light that breaks out in the wrong places: a glowing stripe on the shoulder, a tuft on the breast, and a roar that comes out as a yellow hiccup

MARK       The candle on the tail, the sun in the eye and the light in the breast go through all three ages: a spark, a restless tuft, a risen sun.
SHAPE      All legs and paws. On one side the mane is nearly a king's, on the other it is still the fringe of a cub, and the lock on the crown falls over. He sits very straight.
COLOUR     The sky just before the sun: violet rump with stars, rose flanks, apricot breast, gold on the feet and in the mane."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from PIL import ImageFilter
import kit
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d
PI = np.pi; rad = np.radians; X = hexc; X_ = V(1, 0, 0); pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
GLOW = '#ffb347'
SKY = ['#0a0c30', '#15164f', '#2b2278', '#55299a', '#9a3398', '#d9467e', '#f96f5a', '#ffa044', '#ffc957', '#ffe594']   # night to day
sky = lambda u: ramp(SKY, np.clip(u, 0, 1))

class Morning(Beast):
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        """A real ball in a socket with lids. at: point on the head, d: where it looks, z: half width of the opening, k: ball radius / z, lid: outline of the opening."""
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 40)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=None, bone='head'))
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; Xx, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - Xx * Xx - Y * Y, .02, None)); D = e['u'] * Xx[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(Xx, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[Xx[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.6)
ID, AGE = 'light_01_s2', 2
K = Morning(ID); b = K.b; B = b.bone; A_ = lambda one, two: one if AGE == 1 else two
# ------------------------------------------------------------------ body. The cub: a loaf on short thick legs. The half-grown one: all legs, narrow, paws he has yet to grow into
S, L, H = A_((.64, .255, 1.0), (1.10, .40, 1.0))
if AGE == 1: K.quad(S=S, L=L, H=H, wide=1.12, deep=.80, waist=1.12, limb=1.42, stance=1.06, paw=1.62, neck=[(0, .62, .30), (0, .74, .34), (0, .82, .36)], head=(0, .905, .425), nr=(.170, .165, .160), tail=[(0, .60, -.44), (0, .62, -.56), (0, .72, -.665), (0, .86, -.700), (0, .985, -.680), (0, 1.070, -.640)], tr=(.052, .044, .036, .031, .027, .024))
else: K.quad(S=S, L=L, H=H, wide=1.04, deep=.86, waist=.92, limb=1.10, stance=1.02, paw=1.66, neck=[(0, 1.03, .42), (0, 1.22, .50), (0, 1.37, .555)], head=(0, 1.520, .690), nr=(.185, .150, .132), tail=[(0, .98, -.60), (0, .86, -.76), (0, .70, -.96), (0, .66, -1.20), (0, .82, -1.38), (0, 1.02, -1.40)], tr=(.050, .040, .033, .028, .025, .022))
h = K.h; cc, e = K._c, K._e; f_, bk_ = K.fr, K.bk; Z = A_(.352, .425); K.nz = Z
if AGE == 1: b.ell('spine', [0, S * .80, -.03], [.178, .165, .25], .10); b.ell('hips', [0, S * .84, -L - .05], [.165, .165, .165], .08); b.ell('chest', [0, S * .86, L + .06], [.150, .165, .140], .08)
else: b.ell('chest', [0, .86 * S, L * .75], [.165, .235, .24], .08); b.ell('baR', lerp(bk_[0], bk_[1], .5) + V(.010, .02, -.02), [.084, .200, .135], .06, rot(-24, 0, 4)); b.ell('faR', lerp(f_[0], f_[1], .5), [.074, .150, .096], .05, rot(-28))
TC = catmull([V(*q) for q in K.tail], 40)
# ------------------------------------------------------------------ the face of a child: round skull, short muzzle, eyes low and wide
e('head', (0, .045, -.035), A_((.236, .212, .222), (.212, .186, .222)), .06); e('head', (0, .105, .070), A_((.176, .108, .134), (.158, .094, .134)), .07); e('head', (.128, -.062, .055), A_((.108, .102, .118), (.094, .098, .118)), .07)
b.slab('head', h(0, .046, .165), h(0, -.024, Z - .048), A_(.058, .064) * H, .042 * H, V(0, 1, .30), .74, .040 * H); e('head', (0, -.086, Z - .150), (.088, .060, .108), .05); e('head', (.042, -.093, Z - .068), (.052, .046, .062), .022); e('head', (0, -.086, Z - .054), (.030, .036, .044), .018); e('head', (.070, -.095, Z - .140), (.042, .046, .080), .035)
e('head', (0, -.037, Z - .010), A_((.036, .023, .025), (.042, .025, .028)), .012); e('jaw', (0, -.142, Z - .190), (.082, .046, .110), .05); e('jaw', (0, -.160, Z - .112), (.042, .034, .048), .03); cc('jaw', (0, -.140, .02), (0, -.150, Z - .18), .080, .060, .06)
from eyes import alive
def eyepaint(x, y):
    """The same small sun as in the grown one, only wider open: more dark in the middle, a paler morning round it."""
    S_ = x.shape; dx, dy = x - .02, y - .00; r = np.hypot(dx, dy); an = np.arctan2(dy, dx); f = lambda a: a.reshape(*S_, 3); R = .78; C = f(ramp(['#6a3a80', '#3c1c62', '#241046'], np.clip((r.ravel() - R) / .26, 0, 1)))
    I = f(ramp(['#ffdc62', '#ffc238', '#ff9c28', '#ee6a24', '#a03034'], np.clip((r.ravel() - .30) / (R - .32), 0, 1))); wv = np.abs(((an / (2 * PI) * 16) % 1) - .5) * 2; I = mix(I, X('#ffe07a'), .62 * smooth(.028, -.022, r - (.45 + .22 * wv ** 2.2))); I = I * (1 - .14 * (.5 + .5 * np.cos(an * 64)) * smooth(.44, .66, r))[..., None]; I = mix(I, X('#ffe28a'), .45 * np.exp(-((dx / .42) ** 2 + ((dy + .50) / .20) ** 2)))
    ir = smooth(R + .015, R - .015, r); C = mix(C, I, ir); C = mix(C, X('#3a0f3e'), .85 * np.exp(-((r - R) / .035) ** 2)); pu = smooth(.415, .385, r); C = mix(C, X('#1a0830'), pu); C = C * (1 - .24 * smooth(.15, .70, y))[..., None]
    return alive(C, C * (.02 + ir * (1 - pu) * (.26 + .50 * np.exp(-((dx / .60) ** 2 + ((dy + .34) / .36) ** 2))))[..., None], x, y, iris=(.02, .0, .78), pupil=(.42, .42), top=A_(.66, .60), calm=1)
K.eyeball(A_((.140, .008, .180), (.134, .014, .190)), A_((.50, .02, .865), (.50, .02, .865)), A_(4, 7), A_(.110, .098), 1.26, A_([(-1.06, -.28), (-.82, .30), (-.30, .64), (.32, .70), (.88, .48), (1.10, .08), (.92, -.38), (.42, -.68), (-.22, -.74), (-.80, -.60)], [(-1.10, -.38), (-.80, .18), (-.28, .52), (.32, .66), (.88, .52), (1.14, .16), (.94, -.30), (.46, -.60), (-.16, -.70), (-.78, -.60)]), sink=-.004, hollow=(1.36, 1.14, .64), lift=.40, rim=(.0050, .0105), paint=eyepaint)
if AGE == 2: b.cap('head', h(.040, .072, .240), h(.110, .108, .200), .008 * H, .015 * H, .05 * H); b.cap('head', h(.110, .108, .200), h(.180, .116, .100), .015 * H, .007 * H, .05 * H)
LIP = pch([0, .022, .045, .080, .130, .200, .260], [-.104, -.122, -.132, -.134, -.123, -.113, -.106]); lipu = lambda x_, z_: np.clip(np.abs(x_) + Z - .020 - z_, 0, .26)
def lippt(u, find):
    y = float(LIP(u))
    for _ in range(3): f = np.pi / 2 * min(u / .130, 1.); d = V(np.sin(f), 0, np.cos(f)); o = h(0, y, min(Z - .078, Z + .052 - u)); q = find(o + d * .05 * H, d); k = (q - K.hc) / H; y = float(LIP(lipu(k[0], k[2])))
    return q, d
_AR = b.arrays(); GR = [lippt(u, lambda o, d: K.drop(_AR, o[None], d)[0]) for u in np.linspace(.004, .225, 24)]
for (q, d), u in zip(GR, np.linspace(.004, .225, 24)): b.cut('jaw', q - V(0, .003, 0), V(.0085, .0052, .0085) * H, .0040 * H)
b.cut('head', h(.022, -.046, Z + .010), V(.008, .006, .010) * H, .005 * H, rot(0, 30, -24)); WING = None
K.freeze()
def paint_(s, p, t, x, P, N, wob=0., base=Beast._pal, plain=False):
    if p.get('star') and not plain:
        c0, h0, r0, e0 = paint_(s, p, t, x, P, N, wob, base, True); cell = .062; g_ = np.floor(P / cell); hs = lambda k: (np.sin(g_ @ V(12.9898, 78.233, 37.719) + k * 17.17) * 43758.5453) % 1; ce = (g_ + .5 + .5 * np.stack([hs(1), hs(2), hs(3)], 1) - .25) * cell; d_ = np.linalg.norm(P - ce, axis=1); st = smooth(1.2, .4, d_ / (.0040 + .0060 * hs(4) ** 3)) * (hs(5) > .30) * smooth(.10, .40, t); return mix(c0, X('#fff6e0'), st), h0, r0, e0 + X('#ffeec0') * (st * 1.0)[:, None]
    if False: t = np.clip(t + .55 * (noise3(P, 30., 3) - .5) * smooth(.0, .30, t + .10), 0, 1)
    if 'fl' not in p: return base(s, p, t, x, P, N, wob)
    xs = x * 2 - 1; a = np.abs(xs); w1 = np.sin(xs * 5.5 + t * 7 + P[:, 0] * 9) ; c_ = ramp(p['c'], np.clip(t ** p.get('pw', 1.) + .05 * w1 * smooth(.05, .4, t) + .06 * (a - .4) * smooth(.1, .5, t), 0, 1)); core = np.exp(-(xs / .34) ** 2) * smooth(1., .15, t); c_ = mix(c_, X(p['core']), .55 * core)
    c_ = c_ * (1 - .16 * smooth(.35, .75, np.sin(xs * 9 + t * 5)) * (1 - core))[:, None]; c_ = mix(c_, X(p['fl']), smooth(.74, .98, a) * smooth(.05, .35, t) * p['edge'] * smooth(1., .75, t)); gl = lerp(p['glow'][0], p['glow'][1], t) + p.get('in_', .0) * core
    if s.pi[NAME(s, p)] in FIB: xh = 2 * x - 1; f1_ = np.cos(xh * 15 + 1.1 * np.sin(t * 5 + xh * 2)) * smooth(.02, .2, t); f2_ = np.cos(xh * 34 + 1.7 * np.sin(t * 8)); st_ = (.60 * f1_ + .40 * f2_); c_ = c_ * (1 + .20 * st_ - .10)[:, None]; w1 = w1 + .55 * st_ * smooth(1., .6, t)
    return c_ * (1 - p.get('dim', .3) * smooth(.22, .0, t)[:, None] * V(.45, 1.05, 1.5)).clip(0, 1), .003 * w1 * smooth(.05, .3, t), np.full(len(t), .62), c_ * gl[:, None]
NAME = lambda s, p: next(k for k, v in s.pals.items() if v is p); FIB = set()
K._pal = paint_.__get__(K)
def pal(name, cs, rim='#fff0b4', core='#fff2bc', glow=(.10, .10), edge=.45, in_=.25, dim=.3, pw=1.): K.pal(name, cs, glow=glow, edge=edge); K.pals[name].update(fl=rim, core=core, in_=in_, dim=dim, pw=pw)
def star_pal(n, *a, **k): pal(n, *a, **k); K.pals[n]['star'] = 1
if AGE == 1:
    pal('back', ['#a888cc', '#c8a4d4', '#e8c4cc', '#fbe2d0'], rim='#fff0e0', core='#e8c4d8', glow=(.0, .05), dim=.22, in_=.0, edge=.3); star_pal('night', ['#7a66b8', '#9a84d0', '#c0a8e0', '#e6d0ea'], rim='#ecdcf4', core='#b09ad8', glow=(.0, .05), dim=.2, in_=.0, edge=.3)
    pal('side', ['#dcae9c', '#f4ceb0', '#ffe6c8', '#fff6e6'], rim='#fffaf0', core='#ffe8d0', glow=(.0, .06), dim=.22, in_=.0, edge=.3); pal('cream', ['#f0c898', '#ffe4bc', '#fff4dc', '#fffdf4'], rim='#ffffff', core='#fff4dc', glow=(.03, .10), dim=.18, in_=.0, edge=.3)
else:
    pal('back', ['#7a3a9c', '#a850a8', '#d870a8', '#f29cae'], rim='#f8b0b4', core='#d070b0', glow=(.0, .06), dim=.28, in_=.0, edge=.3); star_pal('night', ['#3c2c90', '#5a44b0', '#8460c4', '#b484d4'], rim='#c49ae0', core='#6a50b8', glow=(.0, .05), dim=.25, in_=.0, edge=.3)
    pal('side', ['#c0507c', '#e8788c', '#fca28c', '#ffcca4'], rim='#ffd4b0', core='#f88c8c', glow=(.0, .08), dim=.28, in_=.0, edge=.3); pal('cream', ['#f0a468', '#ffc48a', '#ffe0b4', '#fff4dc'], rim='#fffaf0', core='#ffe0b0', glow=(.03, .12), dim=.22, in_=.0, edge=.3)
pal('gold', ['#f59a28', '#ffb93c', '#ffd668', '#fff0b0'], rim='#fff6cc', core='#ffd464', glow=A_((.10, .34), (.14, .42)), dim=.15, in_=.05, edge=.3); pal('face', A_(['#f0b878', '#ffd8a4', '#ffeccc', '#fffaee'], ['#f59a4a', '#ffba62', '#ffd58c', '#ffecc0']), rim='#fff8e4', core='#ffe4b4', glow=(.03, .10), dim=.20, in_=.0, edge=.3); pal('eyel', A_(['#6a3a78', '#93568e', '#c08aa8'], ['#3c1658', '#662a80', '#a04c94']), rim='#c08ab0', core='#6a3a80', dim=0., in_=0., edge=.2, glow=(0., .04))
pal('lite', ['#ffc04a', '#ffd970', '#fff0b4', '#ffffff'], rim='#fffbe6', core='#fff4c0', glow=(.30, .85), dim=.05, in_=.12, edge=.3); pal('mane', ['#ff9c34', '#ffb840', '#ffd05e', '#ffe796', '#fffbe4'], rim='#fff6d4', core='#ffdc78', glow=(.16, .60), dim=.12, in_=.10, edge=.3); pal('mane2', ['#f0663c', '#ff8a40', '#ffae58', '#ffd894'], rim='#ffe2a8', core='#ffb060', glow=(.12, .40), dim=.18, in_=.06, edge=.3); pal('mane3', ['#a83a8c', '#dc5488', '#f97c78', '#ffb494'], rim='#ffb8a0', core='#f07080', glow=(.06, .28), dim=.25, in_=.04, edge=.3)
pal('ein', ['#f07a5c', '#ffa678', '#ffd0a0', '#fff0d0'], rim='#fff6e0', core='#ffc890', glow=(.14, .40), dim=.25, in_=.08, edge=.4); pal('eback', A_(['#c09ad0', '#e0b8d0', '#f6d8d0'], ['#7a3a9c', '#c0509c', '#f08a88']), glow=(.0, .08), dim=.2); pal('wh', ['#ffe6a8', '#fff8e0', '#ffffff'], glow=(.45, .80), in_=.1, dim=0.); K.pal('claw', ['#ffd88a', '#fff8e0'], glow=(.05, .22))
K.pal('candle', ['#8ea8ff', '#ffe9b0', '#ffffff', '#fffbe0', '#ffe184', '#ffb53c'], glow=(.85, .95)); pal('halo', ['#ffb23e', '#ffcf5a', '#ffe894', '#fffce8'], rim='#fffbe0', core='#ffe48a', glow=(.40, .90), dim=0., in_=.1, edge=.3); K.pal('hic', ['#ffe25a', '#fff2a0', '#ffe25a'], glow=(1., 1.))
W_ = dict(flame=((0, .08, .24, .50, .78, .93, 1), (.42, .74, 1., .86, .42, .14, .008)), broad=((0, .10, .34, .62, .85, 1), (.50, .82, 1., .74, .30, .008)), band=((0, .20, .5, .80, 1), (1.6, 1.15, .62, 1.15, 1.6)), lick=((0, .10, .30, .55, .80, 1), (.10, .55, 1., .80, .36, .008)), slim=((0, .10, .26, .48, .74, 1), (.46, .86, 1., .56, .15, .002)), great=((0, .10, .28, .48, .68, .86, 1), (.86, 1., 1., .84, .52, .20, .005)))
def ray(C, w, n, pl, bone, mirror=True, W='flame', th=.36, m=12, nx=5, back=True, ts=(0., 1.)):
    C = catmull([V(*p) for p in C], m) if len(C) < m else np.asarray(C, float); m = len(C); t = np.linspace(0, 1, m); R = PchipInterpolator(*W_[W])(t) * w; T = unit3(np.gradient(C, axis=0)); n = np.asarray(n, float); n = n if n.ndim > 1 else np.tile(n, (m, 1)); n = unit3(n - T * (n * T).sum(1, keepdims=True)); q = np.cross(T, n); v, sv, xv, f = [], [], [], []; o = 0
    for Xs, sg in ((np.linspace(-1, 1, nx), 1), (np.array([1., 0, -1.]), -1))[:1 + bool(back)]:
        for x in Xs: z = (1 - abs(x) ** 2.0) * (1 if sg > 0 else -.55); v.append(C + q * (R * x)[:, None] + n * (R * th * z)[:, None]); sv.append(lerp(ts[0], ts[1], t)); xv.append(np.full(m, (x + 1) / 2))
        for i in range(len(Xs) - 1):
            for j in range(m - 1): a, d = (o + i) * m + j, (o + i + 1) * m + j; f += [[a, a + 1, d], [d, a + 1, d + 1]]
        o += len(Xs)
    v, f = np.concatenate(v), np.array(f); k = (m - 1) * 2 * (nx // 2) + m // 3 * 2; nn = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if nn @ n[m // 3] > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.concatenate(sv) * .9995 + 2 * K.T(pl), np.concatenate(xv)]), 8, bone, mirror)); return C
def stream(p, d, wind, L_, turn=.17, curl=.30, wob=.0, ph=0., m=16):
    """A flame leaves the skin along d and is caught by the wind; its tip licks up."""
    P = [V(*p)]; d = unit(V(*d)); wd = unit(V(*wind)); sd = unit(np.cross(wd, V(0, 1, .01)))
    for i in range(m - 1): s_ = i / (m - 1); g = unit(wd + V(0, 1, 0) * curl * smooth(.45, 1., s_) + sd * wob * np.sin(ph + s_ * 5.5)); d = unit(d + (g - d) * turn * (1.6 - s_)); P.append(P[-1] + d * L_ / (m - 1))
    return np.array(P)
W_['petal'] = ((0, .12, .40, .68, .87, .96, 1), (.42, .78, 1., .92, .60, .30, .03))
rn = np.random.default_rng(7); J = lambda k: rn.uniform(1 - k, 1 + k)
def root(a, z):
    r = V(np.sin(a), np.cos(a), 0); p, n = K.hit(h(0, -.030, z), r, .6); d_ = np.linalg.norm(p - h(0, -.030, z)); return (p if d_ < .36 else h(0, -.030, z) + r * .27), r
def tube(P, r, pl, bone, mirror=False, seg=8):
    P = np.asarray(P, float); m = len(P); T = unit3(np.gradient(P, axis=0)); R = np.broadcast_to(r, m); u = np.cross(T[0], V(.3, .5, .81)); F_ = []
    for t in T: u = unit(u - t * (u @ t)); F_.append((u, np.cross(t, u)))
    a = np.arange(seg) / seg * 2 * PI; v = np.concatenate([P[i] + R[i] * (np.outer(np.cos(a), F_[i][0]) + np.outer(np.sin(a), F_[i][1])) for i in range(m)]); f = np.array([t for i in range(m - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])])
    q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - P[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, m), seg) * .9995 + 2 * K.T(pl), np.full(len(v), .5)]), 8, bone, mirror))
# ------------------------------------------------------------------ fur: small locks strewn evenly over the skin, each on the bone that carries the skin under it
FB = K.base; NO = h(0, -.015, Z); BN = [q[0] for q in b.bones]; BI = {q: i for i, q in enumerate(BN)}; _pr = lambda q, c_: BI[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in BI else BI[q]; SIDE = np.array([[_pr(q, 'L'), _pr(q, 'R')] for q in BN]); ey = K.ball_
def onto(Q, lift):
    for _ in range(2): g_ = grads(FB, Q); Q = Q - g_ * (field(FB, Q) - lift)[:, None]
    return Q, g_
def skinpoints(n, lo, hi, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n, 3)); P = P[np.abs(field(FB, P)) < .045]
    for _ in range(4): P = P - grads(FB, P) * np.clip(field(FB, P), -.05, .05)[:, None]
    P = P[(np.abs(field(FB, P)) < .002) & (P[:, 0] > .003)]; return P, grads(FB, P), g
def fur(n, lo, hi, keep, flow, size, pick, seed=11, sep=.40, w=.20, lift=(.10, .15, .13), m=5):
    P, N, g = skinpoints(n, lo, hi, seed); k = keep(P, N); P, N = P[k], N[k]; L_ = size(P); got = np.zeros(0, int)
    for i in range(len(P)):
        if not len(got) or (np.linalg.norm(P[got] - P[i], axis=1) > .5 * sep * (L_[got] + L_[i])).all(): got = np.r_[got, i]
    P, N, L_ = P[got], N[got], L_[got] * g.uniform(.85, 1.15, len(got)); F_ = flow(P, N); F_ = unit3(F_ - N * (F_ * N).sum(1, keepdims=True)); F_ = unit3(F_ + np.cross(N, F_) * g.uniform(-.24, .24, len(P))[:, None]); bo = skin(FB, P, len(BN), SIDE).argmax(1); pl = pick(P, N, g)
    Q = [onto(P + F_ * (L_ * s_)[:, None], L_ * k_)[0] for s_, k_ in ((-.10, -.10), (.34, lift[0]), (.70, lift[1]), (1.02, lift[2]))]
    for i in range(len(P)): ray([q[i] for q in Q], L_[i] * w, N[i], pl[i], BN[bo[i]], True, 'slim', th=.32, m=m, nx=3, back=False)
    return len(P)
TT_ = cKDTree(TC); TD_ = unit3(np.gradient(TC, axis=0)); BEL = S * A_(.55, .62)
def on_tail(P): d, j = TT_.query(P); return (P[:, 2] < K.tail[0][2] - .02) & (d < .10), j
def f_body(P, N): t, j = on_tail(P); leg = smooth(BEL, BEL * .72, P[:, 1])[:, None]; F_ = lerp(V(0, -.40, -1.)[None], V(0, -1., -.18)[None], leg); paw = smooth(.13, .05, P[:, 1])[:, None]; F_ = lerp(F_, V(0, -.25, 1.)[None], paw); return np.where(t[:, None], TD_[j], F_)
def k_body(P, N): q = K.hp(P); return (np.linalg.norm(q * V(1, 1, .9), axis=1) > A_(.235, .225)) & (P[:, 1] > .035) & ~((N[:, 1] < -.75) & (P[:, 1] < .10))
def s_body(P): t, _ = on_tail(P); y = P[:, 1]; return np.where(t, A_(.075, .085), np.interp(y, [.04, .14, BEL, S], A_([.050, .062, .088, .100], [.055, .080, .105, .125])))
def p_body(P, N, g):
    y, z = P[:, 1], P[:, 2]; t, j = on_tail(P); n = len(P); r = g.uniform(-1, 1, n); up = N[:, 1]; back = (y - S * .80) / (S * .20) * .8 + up * .5 - (z - .05) / L * .45 + .26 * r; out = []
    for i in range(n):
        lg = y[i] < BEL * .98; c_ = 'gold' if y[i] < A_(.150, .230) + .035 * r[i] else 'cream' if (N[i, 2] > .35 and z[i] > L * .7) or up[i] < -.35 or (lg and AGE == 1) else 'side' if lg and z[i] > 0 else 'back' if lg else 'night' if back[i] > A_(1.05, .62) else 'back' if back[i] > A_(.42, .10) else 'side'
        if t[i]: c_ = ('back', 'side', 'cream', 'gold')[min(3, int(j[i] / 40 * 4.4))] if AGE == 1 else ('night', 'back', 'side', 'gold')[min(3, int(j[i] / 40 * 4.4))]
        if AGE == 2 and not t[i] and glint(P[i]) and c_ != 'gold': c_ = 'lite'
        out.append(c_)
    return out
def glint(p): return any(np.linalg.norm((p - V(*q)) / V(*r)) < 1 for q, r in (((.16, .86, .36), (.12, .030, .16)), ((.17, .70, .33), (.12, .022, .10)), ((.12, .52, .33), (.10, .10, .022)), ((.15, .82, -.42), (.10, .024, .13))))   # the light breaks out in a few places, not in good order yet
lo_, hi_ = V(0, .02, A_(-.80, -1.50)), V(A_(.34, .36), A_(1.12, 1.45), A_(.55, .75)); n1 = fur(A_(46000, 90000), lo_, hi_, k_body, f_body, s_body, p_body, sep=A_(.40, .42))
def q_eye(P): E = P - ey['c']; eu, ev = E @ ey['u'] / ey['z'], E @ ey['v'] / ey['z']; return eu, ev, E @ ey['d'] > 0
def k_face(P, N): q = K.hp(P); x, y, z = q.T; eu, ev, fr = q_eye(P); rr = np.hypot(eu / 1.08, ev / .92); u = lipu(x, z); wr = np.linalg.norm(q - V(0, -.035, Z), axis=1); return (np.linalg.norm(q, axis=1) < A_(.42, .47)) & (z > A_(-.12, -.10)) & ((rr > 1.30) | ~fr) & (wr > .062) & ~((np.abs(y - LIP(u)) < .013) & (z > .05)) & ~((z > Z - .11) & (y > LIP(u)) & (y < -.05) & (x < .03)) & (y > -.24)
def f_face(P, N): y = K.hp(P)[:, 1]; return unit3(P - NO) + V(0, 1, 0) * (.45 * smooth(.03, .14, y))[:, None] + V(0, -.15, -.25)
def s_face(P): wr = np.linalg.norm(K.hp(P) - V(0, -.03, Z), axis=1); return np.interp(wr, [.06, .14, .26, .42], [.026, .040, .062, .080]) * H
def p_face(P, N, g):
    q = K.hp(P); x, y, z = q.T; eu, ev, fr = q_eye(P); r = g.uniform(-1, 1, len(P)); out = []
    for i in range(len(P)):
        eye_ = fr[i] and np.hypot(eu[i], ev[i]) < 1.62 and ev[i] > .15 + .25 * abs(eu[i]); sp = np.hypot(x[i] / .052, (y[i] - .165) / .075) < 1; ck = x[i] > .145 and y[i] < -.01 and z[i] < .20; out.append('eyel' if eye_ else 'lite' if sp else 'cream' if y[i] < -.105 + .02 * r[i] or (z[i] > Z - .16 and y[i] < -.055) or (fr[i] and ev[i] < -.8 and np.hypot(eu[i], ev[i]) < 2.0) else A_('side', 'mane2') if ck and r[i] > -.3 else A_('back', 'side') if y[i] > .13 and z[i] < .08 + .04 * r[i] else 'face')
    return out
n2 = fur(26000, h(0, -.27, -.14), h(.30, .30, Z + .04), k_face, f_face, s_face, p_face, seed=5, sep=.40, w=.19); print('locks', n1, n2, flush=True)
# ------------------------------------------------------------------ ears: round, too big, light shines through
def ear(a, L_, Wm, bend, lean):
    p, r = root(a, .060); up = unit(V(np.sin(a) * .95, np.cos(a) + .12, -.10)); nn = V(.36, -.02, .93); nn = unit(nn - up * (nn @ up)); q = np.cross(up, nn); q = q * np.sign(q[0]); o = p - r * .030; t = np.linspace(0, 1, 10); Wd = Wm * pch([0, .2, .45, .7, .88, 1], [.78, .96, 1., .88, .60, .10])(t); xs = np.linspace(-1, 1, 9); C = o + up * (L_ * t)[:, None] + nn * (.020 * np.sin(PI * t) + bend * t ** 2)[:, None] + q * (lean * t ** 2)[:, None]
    F_ = np.stack([C + q * (Wd * x_)[:, None] - nn * (.056 * (1 - x_ * x_) * np.sin(PI * np.clip(.12 + .80 * t, 0, 1)))[:, None] for x_ in xs]); Bk_ = F_ - nn * (.016 * (1 - xs ** 4)[:, None] * np.sin(PI * np.clip(.1 + .85 * t, 0, 1)))[..., None]
    for G, pl, sg in ((F_, 'ein', 1), (Bk_, 'eback', -1)): f = np.array([w_ for i in range(8) for j in range(9) for w_ in ([i * 10 + j, i * 10 + j + 1, (i + 1) * 10 + j], [(i + 1) * 10 + j, i * 10 + j + 1, (i + 1) * 10 + j + 1])]); v = G.reshape(-1, 3); k = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if (k @ nn) * sg > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.tile(t, 9) * .9995 + 2 * K.T(pl), np.repeat((xs + 1) / 2, 10)]), 8, 'head', True))
    rim = np.concatenate([F_[0], F_[-1][::-1]]); tube(catmull(rim, 22), np.interp(np.linspace(0, 1, 22), [0, .1, .5, .9, 1], [.0100, .0085, .0075, .0085, .0100]), 'eback', 'head', True, 5)
    for i, x_ in enumerate((-.70, -.40, -.10, .20, .48, .76)): b0 = o + up * .024 + q * (Wm * .74 * x_) - nn * .014; k = (.085, .110, .095, .120, .100, .080)[i] * A_(1., 1.05); ray([b0, b0 + up * k * .36 + nn * .012 + q * x_ * .010, b0 + up * k * .72 + nn * .018 + q * x_ * .022, b0 + up * k + nn * .008 + q * x_ * .040], .0125, nn, 'cream' if i % 2 else 'lite', 'head', True, 'slim', m=7, nx=3, back=False)
    for i, x_ in enumerate((-.8, -.45, -.1, .25, .6)): b0 = o + up * L_ * .30 + q * (Wm * .9 * x_) - nn * .040; ray([b0, b0 + up * .05 - nn * .014, b0 + up * .10 - nn * .016 + q * x_ * .02], .016, -nn, 'eback', 'head', True, 'slim', m=6, nx=3, back=False)
ear(*A_((.74, .185, .102, .010, .012), (.66, .205, .088, -.020, .0)))
line0 = lambda a: np.interp(a, [0, .28, .62, 1.1, 1.7, 2.4, 3.15], A_([.060, .062, .030, -.010, -.030, -.010, .030], [.085, .095, .050, .000, -.030, .000, .050]))
def tongue(a, z, L_, out=1., back=.55, lick=.50, wob=.05, ph=0., m=16, fwd=.0, lp=2.3, dig=.03, flick=.0):
    """One flame of the corona: opens outwards from the face, is bent back by the sun wind, and licks up at the tip."""
    p, r = root(a, z); t = np.linspace(0, 1, m); tn = V(np.cos(a), -np.sin(a), 0); up = np.interp(abs(a), [0, .5, 1.2, 1.9, 2.5, PI], [.30, .45, .72, .62, .10, -.15])
    return p - r * dig + L_ * (r * (out * t * (1 - .30 * t))[:, None] + V(0, 0, 1) * (fwd * np.sin(PI * np.clip(t * 1.6, 0, 1)) - back * t ** 1.7)[:, None] + V(0, 1, 0) * (lick * up * t ** lp - .45 * flick * t ** 6)[:, None] + r * (flick * t ** 6)[:, None] + tn * (wob * np.sin(ph + t * 6.0) * smooth(0, .4, t))[:, None]), r
if AGE == 1:   # a fringe of short soft rays, a child's drawing of the sun; a few are longer, one stands up
    for rw, (n_, dz, Ls, w, pl, bk) in enumerate(((21, -.030, (.120, .100, .135, .108), .0250, 'mane', .10), (19, -.066, (.165, .200, .150), .0330, 'mane', .22), (15, -.105, (.205, .180, .230), .0420, 'mane2', .34))):
        for i in range(n_):
            a = (i + .5 * (rw % 2)) * 2 * PI / n_; a = (a + PI) % (2 * PI) - PI; k = Ls[i % len(Ls)] * J(.10) * np.interp(abs(a), [0, .5, 1.6, 2.5, PI], [1.08, .95, 1., .85, .78]); C, r = tongue(a, line0(abs(a)) + dz, k, out=.98, back=bk, lick=.10, wob=.05, ph=i * 1.7, m=10, lp=1.6, dig=.028); ray(C, w * J(.08), unit(r * .5 + V(0, 0, 1)), pl, 'head', False, 'petal', th=.40, m=10, nx=5)
    C, r = tongue(.10, .055, .20, out=1.05, back=-.10, lick=.50, wob=.10, ph=.6, m=12, lp=1.4, dig=.03); ray(C, .020, unit(V(0, .1, 1)), 'lite', 'head', False, 'petal', th=.4, m=12, nx=5)
else:   # on his right side the mane is nearly a king's, on the left it is still the fringe of a cub, and the lock on the crown falls over to the long side
    G_ = lambda a: float(smooth(-.55, .85, a)) * (1 if a > -2.4 else 0) + .0
    for rw, (n_, dz, S0, L0, w, pl, bk) in enumerate(((44, .000, .105, .30, .0150, 'mane', .12), (34, -.030, .150, .50, .0230, 'mane', .26), (26, -.075, .185, .70, .0330, 'mane2', .42), (18, -.130, .200, .84, .0460, 'mane3', .60))):
        for i in range(n_):
            a = (i + .5 * (rw % 2)) * 2 * PI / n_; a = (a + PI) % (2 * PI) - PI; g_ = G_(a); k = lerp(S0, L0 * np.interp(abs(a), [0, .8, 2.0, 2.6, PI], [.80, 1., .92, .72, .55]), g_) * (1., .82, .92, .74)[i % 4] * J(.10); C, r = tongue(a, line0(abs(a)) + dz, k, out=.98, back=lerp(.12, bk, g_), lick=lerp(.08, .50, g_), wob=.07, ph=abs(a) * 5 + rw, m=13, lp=1.6, dig=.03, flick=.10 * g_); ray(C, w * lerp(1.05, 1.25, g_), unit(r * .6 + V(0, 0, .8)), pl, 'head', False, 'slim' if g_ > .35 else 'petal', th=.36, m=13, nx=3 if rw < 2 else 5)
    for i in range(9):   # the heavy lock on his crown that will not stay up
        o = h(-.020 + .022 * i, .215, .075 - .012 * i); d = V(.55 + .05 * i, .50 - .045 * i, .22); k = (.24, .32, .28, .36, .30, .38, .32, .30, .24)[i]; ray([o - V(0, .03, 0), o + d * k * .34 + V(0, .030, .010), o + d * k * .70 + V(.030, -.010, .020), o + d * k + V(.060, -.110, .010)], .0230, V(.2, .6, .8), 'mane' if i % 3 else 'lite', 'head', False, 'slim', th=.4, m=12, nx=5)
    for i in range(16):   # and down that side of the neck
        t = .06 + .84 * (i % 8) / 7.5; a = .75 + .52 * (i // 8) + .1 * (i % 2); p, T, n = K.aim(K.nline, t, a, .8); d = -T * .8 + V(.10, -.45, -.30); d = unit(d - n * (d @ n) * .85); k = .30 * J(.12); ray([p - n * .02 - d * .03, p + d * k * .33 + n * .035, p + d * k * .68 + n * .040, p + d * k + n * .030], .038, n, ('mane3', 'mane2', 'mane2')[i % 3], 'neck' if t > .25 else 'chest', False, 'flame', th=.34, m=9, nx=5)
# whiskers, claws hidden in the fur, and in the breast the place where the sun will be: a spark in the cub, a restless tuft of light in the half-grown one
WHP = []
for rw_, yy in enumerate((-.082, -.102)):
    for i in range(3 - rw_): p, n = K.hit(h(0, yy, Z - .075 - .024 * i - .010 * rw_), V(1, 0, .25), .4); WHP.append((p, n)); d = unit(n + V(.4, .14 - .22 * rw_, -.10 - .20 * i)); k = A_((.17, .21, .18), (.22, .27, .23))[i]; ray([p - n * .004, p + d * k * .36 + V(0, .010, 0), p + d * k * .72 + V(0, .002, -.020), p + d * k + V(0, -.024, -.055)], .0026, V(0, .8, .6), 'wh', 'head', True, 'slim', th=.9, m=9, nx=3)
SUN, ns_ = K.hit(V(0, A_(.60, .955), L * .8), V(0, .05, 1), .6)
for rw_, (n_, k0, w) in enumerate(((7, .050, .0085), (5, .030, .0075)) if AGE == 1 else ((15, .140, .0130), (12, .090, .0110), (8, .050, .0095))):
    for i in range(n_): a = 2 * PI * (i + .5 * rw_) / n_; e_ = V(np.sin(a), np.cos(a), 0); p, n = K.hit(SUN * V(1, 1, 0) + e_ * .010 + V(0, 0, L * .8), V(0, 0, 1), .6); k = k0 * J(.15) * (1.25 if e_[1] < 0 else 1.); ray([p - n * .010, p + e_ * k * .4 + n * k * .42, p + e_ * k * .8 + n * k * .50, p + e_ * k * 1.1 + n * k * .30 - V(0, .15 * k, 0)], w, n, 'lite', 'chest', False, 'slim', th=.4, m=7, nx=3)
K.claw(A_(.42, .50))
# ------------------------------------------------------------------ the tail: a candle that will be a torch
TE, TDr = TC[-1], unit(TC[-1] - TC[-4])
def candle(o, d, L_, r_, bone, sway=.02):
    t = np.linspace(0, 1, 15); q = unit(np.cross(d, X_)); C = o + d * (L_ * t)[:, None] + q * (sway * np.sin(t * PI * 1.6))[:, None] + X_ * (sway * .5 * np.sin(t * PI * 2))[:, None]; tube(C, r_ * pch([0, .08, .22, .38, .58, .78, .92, 1], [.10, .62, .96, 1., .72, .36, .12, .004])(t), 'candle', bone, False, 12); return C
if AGE == 1:
    candle(TE - TDr * .012, unit(TDr * .3 + V(0, 1, .05)), .235, .044, 'tail4')
    for i in range(9): a = 2 * PI * i / 9; e_ = X_ * np.cos(a) + unit(np.cross(TDr, X_)) * np.sin(a); k = (.120, .085, .100)[i % 3]; ray([TE - TDr * .030 + e_ * .012, TE + TDr * k * .25 + e_ * .040, TE + TDr * k * .65 + V(0, .02, 0) + e_ * .046, TE + TDr * k + V(0, .035, 0) + e_ * .030], .0170, e_, 'halo', 'tail4', False, 'petal', th=.4, m=8, nx=3)
else:
    candle(TE - TDr * .012, unit(TDr * .4 + V(0, 1, 0)), .250, .040, 'tail4', .03)
    for i in range(19):
        a = 2.4 * i; e_ = X_ * np.cos(a) + unit(np.cross(TDr, X_)) * np.sin(a); k = (.34, .20, .27, .15, .24)[i % 5] * (1.35 if e_[0] > .2 else .85) * J(.1); g = .10 * (i // 5) / 3; p = TE - TDr * (.02 + g); ray(stream(p + e_ * .010, TDr + e_ * .75, V(0, .85, -.35) + e_ * .20, k, .16, .8, .30, i * 1.3, 11), .0240, e_, ('mane', 'mane2', 'halo', 'mane2', 'mane3')[i % 5], 'tail4', False, 'slim', th=.4, m=11, nx=3)
    for i, (d, r_) in enumerate((((.085, .235, .03), .0125), ((-.050, .315, -.05), .0085), ((.030, .395, .02), .0060))): o = TE + V(*d); B(f'orb{i}', 'tail4', o); la, lo = np.linspace(0, PI, 7), np.linspace(0, 2 * PI, 9); D_ = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(9)), np.outer(np.sin(la), np.cos(lo))], 2).reshape(-1, 3); f = np.array([t for a in range(6) for c_ in range(8) for t in ([a * 9 + c_, (a + 1) * 9 + c_, a * 9 + c_ + 1], [(a + 1) * 9 + c_, (a + 1) * 9 + c_ + 1, a * 9 + c_ + 1])]); v = o + D_ * r_ * V(1, 1.35, 1); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * D_[f[:, 0]]).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(len(v), .5) * .9995 + 2 * K.T('candle'), np.full(len(v), .5)]), 8, f'orb{i}', False))
# ------------------------------------------------------------------ the skin under the fur
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; Yy, Zz = A[:, 1], A[:, 2]; big = noise3(P, 4., 3) - .5; fine = noise3(P, 70., 3) - .5; u = np.clip((Yy - BEL) / (S - BEL) * .6 + .35 * N[:, 1] - Zz * .35 + .3 * big, 0, 1); c_ = ramp(A_(['#ffe8c8', '#fbdcc0', '#e6bcc4', '#b898cc', '#8a78c0'], ['#ffc88c', '#f28a80', '#cc5c98', '#7c3ea0', '#46349a']), u); st = noise3(np.c_[P[:, 0] * 60, P[:, 1] * 16 + Zz * 6, P[:, 2] * 60], 1., 3) - .5; c_ = c_ * (1 + .35 * st)[:, None]; hm = .003 * st + .0006 * fine; ro = np.full(n, .82); em = np.zeros((n, 3))
    pg = smooth(A_(.20, .30), A_(.08, .10), Yy); c_ = mix(c_, ramp(['#ffc04a', '#ffd97c'], np.clip(.5 + .5 * N[:, 1], 0, 1)), pg); em = em + X('#ffb648') * (A_(.20, .30) * pg)[:, None]
    hd = smooth(.50, .44, np.linalg.norm(q, axis=1)) * smooth(-.26, -.20, y) * smooth(-.24, -.10, z); fc = mix(X(A_('#ffe0b4', '#ffc070')), X('#fff4e0'), smooth(-.05, -.10, y)); fc = mix(fc, X(A_('#e8b8c0', '#e8787c')), .55 * smooth(.12, .22, y) * smooth(.15, .0, z)); fc = fc * (1 + .25 * st)[:, None]
    eu, ev, fr = q_eye(A); rr = np.hypot(eu, ev); gp = (np.linalg.norm(A - ey['c'], axis=1) - ey['R']) / H; fc = mix(fc, X('#e88a78'), .38 * np.exp(-(rr / 1.55) ** 4) * fr)
    ns = poly(x, y, [(-.01, -.012), (.022, -.011), (.041, -.021), (.037, -.036), (.020, -.050), (.007, -.060), (-.01, -.063)]) ; nz_ = z > Z - .050; fc = mix(fc, mix(X('#7a3458'), X('#e0889a'), smooth(-.050, -.014, y)), smooth(.003, -.003, ns) * nz_); fc = mix(fc, X('#3a1230'), smooth(1.15, .75, np.linalg.norm((np.c_[x, y, z] - V(.022, -.045, Z + .010)) / V(.010, .008, .018), axis=1)))
    u_ = lipu(x, z); ly = LIP(u_); fw_ = z > .06; fc = mix(fc, X('#6a2c50'), smooth(.0042, .0018, x) * smooth(-.058, -.064, y) * (y > ly) * (z > Z - .10) * .85); fc = mix(fc, X('#4a1a3c'), smooth(1.35, .75, np.abs(y - ly) / .0052) * smooth(.245, .215, u_) * fw_)
    dw = np.min(np.stack([np.linalg.norm(A - w_[0], axis=1) for w_ in WHP]), 0); fc = mix(fc, X('#c07a58'), .8 * smooth(.0055, .0030, dw)); c_ = mix(c_, fc, hd); em = em * (1 - hd)[:, None] + fc * (.05 * hd)[:, None]; up = smooth(-.7, .3, ev); lid = smooth(1.15, .8, gp / lerp(.006, .013, up)) * smooth(1.60, 1.25, rr) * fr; c_ = mix(c_, X(A_('#4a2058', '#30104a')), lid * lerp(.62, 1., up))
    dl = np.linalg.norm(A - SUN - V(0, 0, .04), axis=1); lit = np.exp(-(dl / A_(.13, .26)) ** 2); c_ = mix(c_, X('#ffe29a'), .6 * lit); em = em + X('#ffbe58') * (A_(.35, .55) * lit)[:, None]; dt = np.linalg.norm(A - TE, axis=1); lt = np.exp(-(dt / .14) ** 2); em = em + X('#ffb648') * (.6 * lt)[:, None]; return c_, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ how he stands
heads = {q[0]: q[2] for q in b.bones}; par = {q[0]: q[1] for q in b.bones}
def fk(pose):
    M = {}
    for q in heads:
        R = rot(0, 0, np.degrees(pose.get(q, (0, 0, 0))[2])) @ rot(0, np.degrees(pose.get(q, (0, 0, 0))[1])) @ rot(np.degrees(pose.get(q, (0, 0, 0))[0])); G, o = M[par[q]] if par[q] else (np.eye(3), V(0, 0, 0)); at = G @ heads[q] + o; M[q] = (R @ G, at - R @ G @ heads[q])
    return M
def step(leg, c_, z, y=0., heel=0., x=0.):
    """Put one paw down: z forward or back from where it stands, heel: how far it has rolled onto its toes (radians)."""
    B_ = [leg[0] + q + leg[1] for q in 'abc']; sg = 1 if leg[1] == 'R' else -1; j = (K.fr if leg[0] == 'f' else K.bk)[3]; sole = V(j[0] * sg, 0, j[2] + (.20 if heel > 0 else -.02)); goal = sole + V(x * sg, y, z)
    def err(a):
        p = dict(K.pose); p[B_[0]] = [a[0], 0, a[3]]; p[B_[1]] = [a[1], 0, 0]; p[B_[2]] = [a[2], 0, -a[3]]; G, o = fk(p)[B_[2]]; fw = G @ V(0, 0, 1); return np.r_[(G @ sole + o - goal) * 10, (np.arcsin(-fw[1]) - heel) * 3, a * .02]
    a = least_squares(err, [c_[0], c_[1], 0, 0]).x; K.pose[B_[0]] = [a[0], 0, a[3]]; K.pose[B_[1]] = [a[1], 0, 0]; K.pose[B_[2]] = [a[2], 0, -a[3]]
if AGE == 1:   # one fat paw in the air, not sure where to put it; head on one side, tail straight up
    K.pose = dict(spine=[0, .05, .04], chest=[.05, .06, .03], neck=[-.06, .10, 0], head=[-.08, .16, .17], tail0=[-.05, .10, 0], tail1=[0, .10, .04], tail2=[0, .05, .06]); step('fR', (-.7, .9), .10, .120, .30); step('fL', (.1, -.1), .010, 0., 0., .02); step('bR', (.2, .1), -.050); step('bL', (-.2, .1), .055)
else:   # he sits very straight, as he has seen it done
    TH = -.74; K.pose = dict(hips=[TH, 0, 0], spine=[-.05, 0, 0], chest=[.16, .02, 0], neck=[.30, .10, 0], head=[.26, .22, .05], tail0=[.95, .30, 0], tail1=[-.10, .35, 0], tail2=[-.20, .35, 0], tail3=[-.35, .25, 0], tail4=[-.30, .10, 0]); M_ = fk(K.pose); at_ = lambda q: M_[q][0] @ heads[q] + M_[q][1]; sh_, hp_ = at_('faR'), at_('baR'); y0 = sh_[1] - (heads['faR'][1] - .0) * .965
    print('sit: shoulder', sh_.round(2), 'hip', hp_.round(2), 'ground', round(float(y0), 2)); step('fR', (.7, .0), sh_[2] - heads['faR'][2] + .02, y0); step('fL', (.7, .0), sh_[2] - heads['faR'][2] - .03, y0); step('bR', (-.9, 1.6), hp_[2] - K.bk[3][2] + .16, y0, 0., .05); step('bL', (-.9, 1.6), hp_[2] - K.bk[3][2] + .13, y0, 0., .05)
if AGE == 2:   # the roar came out as a hiccup: two small rings of yellow light and a crumb of sun
    B('perch', 'root', [0, 0, 0]); R_, o_ = fk(K.pose)['head']; w_ = lambda p: R_ @ h(*p) + o_
    for (dx, dy, dz), r_, th_, tl in (((.0, -.112, .115), .040, .0052, .2), ((.0, -.080, .235), .068, .0066, .35)): a = np.linspace(0, 2 * PI, 33); tube(np.array([w_((dx + r_ * np.cos(k), dy + r_ * np.sin(k), Z + dz + tl * r_ * np.sin(k))) for k in a]), np.full(33, th_), 'hic', 'perch', False, 7)
    for i in range(9): a = 2 * PI * i / 9; p0, p1 = [w_((r_ * np.cos(a), -.050 + r_ * np.sin(a), Z + .345)) for r_ in (.016, (.046, .030, .038)[i % 3])]; ray([p0, lerp(p0, p1, .5), p1], .0055, R_ @ V(0, 0, 1), 'lite', 'perch', False, 'slim', th=.8, m=5, nx=3)
K.alive = .05
from wonder import wonder   # the little light he already has: in the tail, and where the sun will be
wonder(K, shed=['halo'] if AGE == 1 else [('mane', .4), 'halo'], into='light', flow=['mane', 'lite'], trace='light', power=tuple(float(k) for k in (TE + V(0, .10, 0) if AGE == 1 else SUN)), reach=A_(.10, .16))
K.save(res=A_(.0050, .0062), tris=A_(26000, 30000), head_tex=2.0)
