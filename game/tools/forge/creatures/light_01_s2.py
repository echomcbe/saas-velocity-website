"""LIGHT 1, second stage. SOLMANE, who practises being a king.
Power: light that breaks out in the wrong places: a glowing stripe on the shoulder, and a tuft on the breast that will not lie down

MARK       The candle on the tail, the sun in the eye and the light in the breast go through all three ages: a spark, a restless tuft, a risen sun.
SHAPE      All legs and paws. On one side the mane is nearly a king's, on the other it is still the fringe of a cub, and the lock on the crown falls over. He walks as he has seen a king walk.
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
        far = np.hypot(*L.T); j = int(far.argmax())   # a lid point outside the ball would become NaN here and kill the build much later
        if not far[j] <= .98 * k: raise ValueError(f'eyeball: the lid reaches {far[j]:.3f} at ({L[j, 0]:.3f}, {L[j, 1]:.3f}) after smoothing, but the ball has k = {k}: take k >= {far[j] / .98:.3f} or draw that point closer')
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
S, L, H = A_((.62, .215, 1.08), (1.10, .40, 1.0))
if AGE == 1: K.quad(S=S, L=L, H=H, wide=1.12, deep=.80, waist=1.12, limb=1.42, stance=1.06, paw=1.62, neck=[(0, .60, .26), (0, .72, .30), (0, .80, .32)], head=(0, .895, .385), nr=(.170, .165, .160), tail=[(0, .58, -.38), (0, .60, -.49), (0, .69, -.585), (0, .82, -.620), (0, .940, -.605), (0, 1.030, -.570)], tr=(.052, .044, .036, .031, .027, .024))
else: K.quad(S=S, L=L, H=H, wide=1.04, deep=.86, waist=.92, limb=1.10, stance=1.02, paw=1.66, neck=[(0, 1.02, .42), (0, 1.15, .51), (0, 1.25, .575)], head=(0, 1.375, .720), nr=(.190, .165, .150), tail=[(0, .98, -.60), (0, .86, -.76), (0, .70, -.96), (0, .66, -1.20), (0, .82, -1.38), (0, 1.02, -1.40)], tr=(.050, .040, .033, .028, .025, .022))
h = K.h; cc, e = K._c, K._e; f_, bk_ = K.fr, K.bk; Z = A_(.352, .425); K.nz = Z
if AGE == 1: b.ell('spine', [0, S * .80, -.03], [.178, .165, .25], .10); b.ell('hips', [0, S * .84, -L - .05], [.165, .165, .165], .08); b.ell('chest', [0, S * .86, L + .06], [.150, .165, .140], .08)
else: b.ell('chest', [0, .84 * S, L * .72], [.165, .215, .22], .10); b.ell('baR', lerp(bk_[0], bk_[1], .5) + V(.010, .02, -.02), [.084, .200, .135], .06, rot(-24, 0, 4)); b.ell('faR', lerp(f_[0], f_[1], .5), [.074, .150, .096], .05, rot(-28))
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
    return alive(C, C * (.02 + ir * (1 - pu) * (.26 + .50 * np.exp(-((dx / .60) ** 2 + ((dy + .34) / .36) ** 2))))[..., None], x, y, iris=(.02, .0, .78), pupil=(.42, .42), top=A_(.66, .60), calm=1, glint=.55)
K.eyeball(A_((.140, .008, .180), (.134, .014, .190)), A_((.50, .02, .865), (.50, .02, .865)), A_(4, 7), A_(.110, .098), 1.26, A_([(-1.06, -.28), (-.82, .30), (-.30, .64), (.32, .70), (.88, .48), (1.10, .08), (.92, -.38), (.42, -.68), (-.22, -.74), (-.80, -.60)], [(-1.10, -.38), (-.80, .18), (-.28, .52), (.32, .66), (.88, .52), (1.14, .16), (.94, -.30), (.46, -.60), (-.16, -.70), (-.78, -.60)]), sink=-.004, hollow=A_((1.36, 1.14, .64), (1.30, 1.04, .54)), lift=.40, rim=(.0050, .0105), paint=eyepaint)
if AGE == 2: b.cap('head', h(.040, .070, .235), h(.110, .102, .190), .003 * H, .007 * H, .07 * H); b.cap('head', h(.110, .102, .190), h(.180, .110, .090), .007 * H, .002 * H, .07 * H)
LIP = pch([0, .022, .045, .080, .130, .200, .260], [-.108, -.124, -.132, -.133, -.130, -.126, -.124]); lipu = lambda x_, z_: np.clip(np.abs(x_) + Z - .020 - z_, 0, .26)
def lippt(u, find):
    y = float(LIP(u))
    for _ in range(3): f = np.pi / 2 * min(u / .130, 1.); d = V(np.sin(f), 0, np.cos(f)); o = h(0, y, min(Z - .078, Z + .052 - u)); q = find(o + d * .05 * H, d); k = (q - K.hc) / H; y = float(LIP(lipu(k[0], k[2])))
    return q, d
_AR = b.arrays(); GR = [lippt(u, lambda o, d: K.drop(_AR, o[None], d)[0]) for u in np.linspace(.004, A_(.150, .205), 22)]
for (q, d), u in [] if 1 else zip(GR, np.linspace(.004, .2, 22)): b.cut('jaw', q - V(0, .002, 0), V(.0080, .0036, .0060) * H, .0045 * H)
b.cut('head', h(.022, -.046, Z + .010), V(.008, .006, .010) * H, .005 * H, rot(0, 30, -24)); WING = None
K.freeze()
def paint_(s, p, t, x, P, N, wob=0., base=Beast._pal, plain=False):
    if p.get('star') and not plain:
        c0, h0, r0, e0 = paint_(s, p, t, x, P, N, wob, base, True); cell = .062; g_ = np.floor(P / cell); hs = lambda k: (np.sin(g_ @ V(12.9898, 78.233, 37.719) + k * 17.17) * 43758.5453) % 1; ce = (g_ + .5 + .5 * np.stack([hs(1), hs(2), hs(3)], 1) - .25) * cell; d_ = np.linalg.norm(P - ce, axis=1); st = smooth(1.2, .4, d_ / (.0040 + .0060 * hs(4) ** 3)) * (hs(5) > .30) * smooth(.10, .40, t); return mix(c0, X('#fff6e0'), st), h0, r0, e0 + X('#ffeec0') * (st * 1.0)[:, None]
    if False: t = np.clip(t + .55 * (noise3(P, 30., 3) - .5) * smooth(.0, .30, t + .10), 0, 1)
    if p.get('skin'): c_, _, _, e_ = K._skin(P, N); xs = np.abs(x * 2 - 1); return (c_ * lerp(.94, 1.07, t)[:, None] * (1 - .04 * xs)[:, None] + .02 * smooth(.6, 1., t)[:, None]).clip(0, 1), .0012 * np.sin(xs * 14 + t * 5), np.full(len(t), .80), e_
    if 'fl' not in p: return base(s, p, t, x, P, N, wob)
    xs = x * 2 - 1; a = np.abs(xs); w1 = np.sin(xs * 5.5 + t * 7 + P[:, 0] * 9) ; c_ = ramp(p['c'], np.clip(t ** p.get('pw', 1.) + .05 * w1 * smooth(.05, .4, t) + .06 * (a - .4) * smooth(.1, .5, t), 0, 1)); core = np.exp(-(xs / .34) ** 2) * smooth(1., .15, t); c_ = mix(c_, X(p['core']), .55 * core)
    c_ = c_ * (1 - .16 * smooth(.35, .75, np.sin(xs * 9 + t * 5)) * (1 - core))[:, None]; c_ = mix(c_, X(p['fl']), smooth(.74, .98, a) * smooth(.05, .35, t) * p['edge'] * smooth(1., .75, t)); gl = lerp(p['glow'][0], p['glow'][1], t) + p.get('in_', .0) * core
    if s.pi[NAME(s, p)] in FIB: xh = 2 * x - 1; f1_ = np.cos(xh * 15 + 1.1 * np.sin(t * 5 + xh * 2)) * smooth(.02, .2, t); f2_ = np.cos(xh * 34 + 1.7 * np.sin(t * 8)); st_ = (.60 * f1_ + .40 * f2_); c_ = c_ * (1 + .20 * st_ - .10)[:, None]; w1 = w1 + .55 * st_ * smooth(1., .6, t)
    return c_ * (1 - p.get('dim', .3) * smooth(.22, .0, t)[:, None] * V(.45, 1.05, 1.5)).clip(0, 1), .003 * w1 * smooth(.05, .3, t), np.full(len(t), .62), c_ * gl[:, None]
NAME = lambda s, p: next(k for k, v in s.pals.items() if v is p); FIB = set()
K._pal = paint_.__get__(K)
def pal(name, cs, rim='#fff0b4', core='#fff2bc', glow=(.10, .10), edge=.45, in_=.25, dim=.3, pw=1.): K.pal(name, cs, glow=glow, edge=edge); K.pals[name].update(fl=rim, core=core, in_=in_, dim=dim, pw=pw)
def skin_pal(n): pal(n, ['#ffffff'], glow=(0., 0.)); K.pals[n]['skin'] = 1
skin_pal('coat')
pal('gold', ['#f59a28', '#ffb93c', '#ffd668', '#fff0b0'], rim='#fff6cc', core='#ffd464', glow=A_((.10, .34), (.14, .42)), dim=.15, in_=.05, edge=.3); pal('lite', ['#ffc04a', '#ffd970', '#fff0b4', '#ffffff'], rim='#fffbe6', core='#fff4c0', glow=(.30, .85), dim=.05, in_=.12, edge=.3); pal('mane', ['#ff9c34', '#ffb840', '#ffd05e', '#ffe796', '#fffbe4'], rim='#fff6d4', core='#fff0b4', glow=A_((.55, .62), (.16, .60)), dim=.06, in_=A_(.30, .10), edge=.3); pal('mane2', A_(['#ff8a34', '#ffa844', '#ffc868', '#ffe8b0'], ['#f0663c', '#ff8a40', '#ffae58', '#ffd894']), rim='#ffe8b8', core=A_('#ffdc8c', '#ffb060'), glow=A_((.46, .46), (.12, .40)), dim=.10, in_=A_(.24, .06), edge=.3); pal('mane3', ['#a83a8c', '#dc5488', '#f97c78', '#ffb494'], rim='#ffb8a0', core='#f07080', glow=(.06, .28), dim=.25, in_=.04, edge=.3)
pal('ein', ['#f58a5c', '#ffb078', '#ffd49a', '#fff0d0'], rim='#fff6e0', core='#ffc880', glow=(.30, .52), dim=.25, in_=.08, edge=.4); pal('wisp', ['#ffc08a', '#ffdca8', '#fff4d6'], rim='#fff6e0', core='#ffe4b4', glow=(.22, .42), dim=.06, in_=.0, edge=.2); pal('eback', A_(['#c09ad0', '#e0b8d0', '#f6d8d0'], ['#7a3a9c', '#c0509c', '#f08a88']), glow=(.0, .08), dim=.2); pal('wh', ['#ffe6a8', '#fff8e0', '#ffffff'], glow=(.45, .80), in_=.1, dim=0.); K.pal('claw', ['#ffd88a', '#fff8e0'], glow=(.05, .22))
K.pal('candle', ['#ff9a3c', '#ffc85a', '#fff4c4', '#ffffff', '#fff6cc', '#ffdc78', '#ffb444'], glow=(.75, 1.)); pal('cream', ['#ffe0b8', '#fff0d8', '#fffaf0'], rim='#ffffff', core='#ffe9bc', glow=(.10, .24), dim=.08, in_=.0, edge=.2); pal('halo', ['#ffb23e', '#ffcf5a', '#ffe894', '#fffce8'], rim='#fffbe0', core='#ffe48a', glow=(.40, .90), dim=0., in_=.1, edge=.3); K.pal('hic', ['#ffe25a', '#fff2a0', '#ffe25a'], glow=(1., 1.))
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
def down(n, lo, hi, keep, flow, size, pick, seed=11, gap=.30, w=.24):
    """Baby down: very many short flat blades with round tips that lie close along the form, each in the colour of the skin under it."""
    P, N, g = skinpoints(n, lo, hi, seed); k = keep(P, N); P, N = P[k], N[k]; L_ = size(P); got = []; Q = np.zeros((len(P), 3)); G = np.zeros(len(P)); c = 0
    for i in range(len(P)):
        if c == 0 or (((Q[:c] - P[i]) ** 2).sum(1) > (gap * .5 * (G[:c] + L_[i])) ** 2).all(): Q[c] = P[i]; G[c] = L_[i]; c += 1; got.append(i)
    P, N, L_ = P[got], N[got], L_[got] * g.uniform(.82, 1.2, c); d = flow(P, N); d = unit3(d - N * (d * N).sum(1, keepdims=True)); d = unit3(d + np.cross(N, d) * g.uniform(-.30, .30, c)[:, None]); bo = skin(FB, P, len(BN), SIDE).argmax(1); pl = np.array(pick(P, N, g)); B_ = np.cross(d, N); wd = L_ * w * g.uniform(.85, 1.15, c); m = 4; t = np.array([0, .36, .74, 1.]); W4 = np.array([.70, 1., .86, .30]); V_ = np.zeros((c, m, 3, 3)); C = P - N * .003
    for k in range(m):
        q = C + d * (L_ * t[k])[:, None]; q, gd = onto(q, L_ * A_((-.05, .030, .055, .060), (-.05, .038, .082, .110))[k])
        for x in range(3): V_[:, k, x] = q + B_ * (wd * W4[k] * (x - 1))[:, None] + gd * (wd * W4[k] * (.20 if x == 1 else -.04))[:, None]
    K.fur_ = getattr(K, 'fur_', []) + [(V_.reshape(c, -1, 3).copy(), P.copy())]
    F0 = np.array([z for k in range(m - 1) for x in range(2) for z in ([k * 3 + x, k * 3 + x + 1, k * 3 + x + 3], [k * 3 + x + 1, k * 3 + x + 4, k * 3 + x + 3])]); v = V_[0].reshape(-1, 3); F0 = F0 if np.cross(v[F0[4, 1]] - v[F0[4, 0]], v[F0[4, 2]] - v[F0[4, 0]]) @ N[0] > 0 else F0[:, ::-1]; X3 = np.array([0, .5, 1.])
    for j in np.unique(bo):
        for p_ in np.unique(pl[bo == j]):
            z = (bo == j) & (pl == p_); k = int(z.sum()); K.parts.append(((V_[z].reshape(-1, 3), (F0[None] + np.arange(k)[:, None, None] * m * 3).reshape(-1, 3), np.c_[np.tile(np.repeat(t, 3), k) * .9995 + 2 * K.T(str(p_)), np.tile(X3, k * m)]), 8, BN[j], True))
    return c
TT_ = cKDTree(TC); TD_ = unit3(np.gradient(TC, axis=0)); BEL = S * A_(.55, .62)
def on_tail(P): d, j = TT_.query(P); return (P[:, 2] < K.tail[0][2] - .02) & (d < .10), j
def f_body(P, N): t, j = on_tail(P); leg = smooth(BEL, BEL * .72, P[:, 1])[:, None]; F_ = lerp(V(0, -.40, -1.)[None], V(0, -1., -.18)[None], leg); paw = smooth(.13, .05, P[:, 1])[:, None]; F_ = lerp(F_, V(0, -.25, 1.)[None], paw); return np.where(t[:, None], TD_[j], F_)
def k_body(P, N): q = K.hp(P); return (np.linalg.norm(q * V(1, 1, .9), axis=1) > A_(.235, .225)) & (P[:, 1] > .040)
def s_body(P): t, _ = on_tail(P); y = P[:, 1]; return np.where(t, A_(.048, .060), np.interp(y, [.04, .14, BEL, S], A_([.032, .040, .054, .060], [.036, .046, .062, .090])))
def p_body(P, N, g): return ['coat'] * len(P)
GLN = [((.16, .86, .36), (.12, .030, .16)), ((.17, .70, .33), (.12, .022, .10)), ((.12, .52, .33), (.10, .10, .022)), ((.15, .82, -.42), (.10, .024, .13)), ((.13, .42, -.50), (.08, .09, .020))]   # the light breaks out in a few places, not in good order yet
def glint(p): return any(np.linalg.norm((p - V(*q)) / V(*r)) < 1 for q, r in GLN)
lo_, hi_ = V(0, .02, A_(-.80, -1.50)), V(A_(.46, .48), A_(1.12, 1.45), A_(.55, .75)); web = lambda P: (P[:, 2] > A_(-.13, -.30)) & (P[:, 2] < A_(.17, .30)) & (P[:, 1] > A_(.10, .42)) & (P[:, 1] < A_(.50, .86)) & (P[:, 0] > .06)   # between elbow and knee the skin stretches at every step: here the down stands closer
n1 = down(A_(90000, 170000), lo_, hi_, lambda P, N: k_body(P, N) & ~web(P), f_body, s_body, p_body, gap=.335) + down(A_(60000, 60000), V(.05, A_(.09, .40), A_(-.14, -.32)), V(A_(.46, .48), A_(.52, .88), A_(.18, .32)), lambda P, N: k_body(P, N) & web(P), f_body, lambda P: s_body(P) * 1.12, p_body, seed=21, gap=A_(.19, .25), w=.27)
def q_eye(P): E = P - ey['c']; eu, ev = E @ ey['u'] / ey['z'], E @ ey['v'] / ey['z']; return eu, ev, E @ ey['d'] > 0
def k_face(P, N): q = K.hp(P); x, y, z = q.T; eu, ev, fr = q_eye(P); rr = np.hypot(eu / 1.08, ev / .92); u = lipu(x, z); wr = np.linalg.norm(q - V(0, -.035, Z), axis=1); return (np.linalg.norm(q, axis=1) < A_(.42, .47)) & (z > A_(-.34, -.10)) & ((rr > 1.30) | ~fr) & (wr > .062) & ~((np.abs(y - LIP(u)) < .013) & (z > .05)) & ~((z > Z - .11) & (y > LIP(u)) & (y < -.05) & (x < .03)) & (y > -.24) & ~((y < LIP(u) + .006) & (z > .02)) 
def f_face(P, N): y = K.hp(P)[:, 1]; return unit3(P - NO) + V(0, 1, 0) * (.45 * smooth(.03, .14, y))[:, None] + V(0, -.15, -.25)
def s_face(P): wr = np.linalg.norm(K.hp(P) - V(0, -.03, Z), axis=1); return np.interp(wr, [.06, .14, .26, .42], [.018, .028, .044, .056]) * H
def p_face(P, N, g): return ['coat'] * len(P)
n2 = down(A_(110000, 60000), h(0, -.27, A_(-.34, -.14)), h(.30, .30, Z + .04), k_face, f_face, s_face, p_face, seed=5, gap=.30); print('down', n1, n2, flush=True)
def tufts(L_, pts, flow, bone, w=.20, k=(.05, .16, .24), sg=.06):   # larger locks, only on chest, cheeks and elbows
    for i, (o_, d_) in enumerate(pts): p, n = K.hit(o_, d_, .6); f = flow(p, n); f = unit(f - n * (f @ n)); f = unit(f + np.cross(n, f) * sg * (-1) ** i * (1 + i % 3)); l_ = L_ * (1., .82, 1.12, .9)[i % 4]; bn_ = BN[int(skin(FB, p[None], len(BN), SIDE)[0].argmax())]; ray([p - n * .010 - f * l_ * .1, p + f * l_ * .34 + n * l_ * k[0] * 2, p + f * l_ * .70 + n * l_ * k[1], p + f * l_ + n * l_ * k[2]], l_ * w, n, 'coat', bn_, p[0] > .004, 'petal', th=.24, m=7, nx=5, back=False)
cy = SUNY = A_(.60, .955); dn = lambda p, n: V(p[0] * .8, -1, .12)
tufts(A_(.105, .150), [(V(x_, cy + y_, L * .6), V(x_ * 2.2, 0, 1)) for y_, xs_ in ((A_(.085, .16), (.0, .05, .10)), (A_(.050, .10), (.026, .075, .115)), (A_(.010, .03), (.0, .05, .095)), (A_(-.035, -.05), (.026, .070))) for x_ in xs_], dn, 'chest')
tufts(A_(.100, .110), [(h(.06, y_, z_), V(1, .0, .10)) for y_, z_ in ((-.075, .055), (-.105, .085), (-.045, .025), (-.125, .045), (-.090, .010), (-.140, .085))], lambda p, n: V(.5, -.55, -.75), 'head', k=(.05, .20, .34))
tufts(A_(.070, .130), [(bk_[2] + V(0, y_, 0), V(x_, .1, -1)) for y_, x_ in ((.03, 0.), (.015, .5), (.0, -.4))], lambda p, n: V(0, -.7, -.6), 'bcR')
# ------------------------------------------------------------------ ears: round, too big, light shines through
def ear(a, ra, rc, dz):
    """A thick soft shell, furred behind, warm inside, with its root in the fur of the head."""
    global EC_, EM_, ER_, EI_, FB
    p, r = root(a, dz); up = unit(V(np.sin(a) * .95, np.cos(a) + .12, -.10)); nn = V(.38, -.03, .92); nn = unit(nn - up * (nn @ up)); q = np.cross(up, nn); q = q * np.sign(q[0]); EM_ = np.stack([q, up, nn], 1); ER_, EI_ = V(*ra), V(*rc); EC_ = p + up * ra[1] * .62
    b.ell('head', EC_, ra, .026, EM_); b.ell('head', p - up * .012 - nn * .006, ER_ * V(.80, .55, 1.15), .045, EM_); b.cut('head', EC_ + nn * .031 + up * .004, rc, .012, EM_)
    base_, FB_ = K.base, FB; K.freeze(); FB = K.base; e_ = lambda P: (P - EC_) @ EM_; g_ = float(ra[1]) + .03
    n = down(30000, EC_ - g_, EC_ + g_, lambda P, N: (lambda Q: (np.linalg.norm(Q / ER_, axis=1) < 1.25) & ((N @ EM_[:, 2] < .30) | (np.linalg.norm(Q[:, :2] / ER_[:2], axis=1) > .87)) & (Q[:, 1] > -.66 * ER_[1]))(e_(P)), lambda P, N: unit3(P - (EC_ - EM_[:, 1] * ER_[1] * 1.1)) - EM_[:, 2] * .15, lambda P: np.full(len(P), .034), p_body, seed=8, gap=.34, w=.26)
    K.base, FB = base_, FB_
    for i, (x_, k_, w) in enumerate(((-.90, .80, .0105), (-.62, 1.12, .0115), (-.34, .92, .0100), (-.05, 1.08, .0105), (.26, .84, .0095), (.56, .66, .0090))): k = ra[1] * k_; b0 = EC_ - up * (ra[1] * .62 + .010 * (1 - abs(x_))) + q * (ra[0] * .64 * x_) + nn * .004; ray([b0, b0 + up * k * .36 + nn * .014 + q * .010, b0 + up * k * .72 + nn * .016 + q * .026, b0 + up * k + nn * .004 + q * .046], w, nn, 'wisp', 'head', True, 'flame', th=.30, m=9, nx=3, back=False)
    for i, (x_, y_, k, wd_, tx, pl_) in enumerate(A_(((-1.05, -.50, .080, .0170, .10, 'coat'), (-.52, -.72, .070, .0160, .20, 'coat'), (.10, -.78, .074, .0170, .10, 'mane'), (.66, -.64, .084, .0180, .22, 'mane'), (1.10, -.30, .090, .0180, .10, 'mane')), ((-1.15, -.25, .170, .0130, .04, 'mane'), (-.70, -.60, .130, .0125, .14, 'mane'), (-.20, -.72, .165, .0130, .05, 'halo'), (.30, -.70, .125, .0120, .18, 'mane'), (.80, -.52, .175, .0135, .10, 'mane'), (1.20, -.15, .190, .0140, .12, 'mane2')))):   # fur and mane in front of its root
        b0 = EC_ + q * (ra[0] * .92 * x_) + up * (ra[1] * y_) + nn * .010; g0, _n = K.hit(b0 - nn * .06, nn, .2); g0 = g0 - nn * .010; ray([g0, g0 + up * k * .30 + nn * .026 + q * (.08 * tx), g0 + up * k * .66 + nn * .024 + q * (.9 * tx * k), g0 + up * k * .97 - nn * .004 + q * (2.2 * tx * k)], wd_, nn, pl_, 'head', True, A_('petal', 'slim'), th=.34, m=9, nx=3, back=False)
    return n
print('ear', ear(*A_((.84, (.098, .094, .036), (.074, .072, .042), .050), (.74, (.084, .100, .036), (.060, .074, .042), .045))), flush=True)
line0 = lambda a: np.interp(a, [0, .28, .62, 1.1, 1.7, 2.4, 3.15], A_([.060, .062, .030, -.010, -.030, -.010, .030], [.085, .095, .050, .000, -.030, .000, .050]))
def tongue(a, z, L_, out=1., back=.55, lick=.50, wob=.05, ph=0., m=16, fwd=.0, lp=2.3, dig=.03, flick=.0):
    """One flame of the corona: opens outwards from the face, is bent back by the sun wind, and licks up at the tip."""
    p, r = root(a, z); t = np.linspace(0, 1, m); tn = V(np.cos(a), -np.sin(a), 0); up = np.interp(abs(a), [0, .5, 1.2, 1.9, 2.5, PI], [.30, .45, .72, .62, .10, -.15])
    return p - r * dig + L_ * (r * (out * t * (1 - .30 * t))[:, None] + V(0, 0, 1) * (fwd * np.sin(PI * np.clip(t * 1.6, 0, 1)) - back * t ** 1.7)[:, None] + V(0, 1, 0) * (lick * up * t ** lp - .45 * flick * t ** 6)[:, None] + r * (flick * t ** 6)[:, None] + tn * (wob * np.sin(ph + t * 6.0) * smooth(0, .4, t))[:, None]), r
if AGE == 1:   # a fringe of short soft rays, a child's drawing of the sun; a few are longer, one stands up
    for rw, (n_, dz, Ls, w, pl, bk) in enumerate(((25, .022, (.125, .100, .140, .112), .0200, 'mane', -.02), (23, -.006, (.180, .215, .160), .0250, 'mane', .08), (19, -.046, (.240, .205, .270), .0330, 'mane2', .22))):
        for i in range(n_):
            a = (i + .5 * (rw % 2)) * 2 * PI / n_; a = (a + PI) % (2 * PI) - PI; k = Ls[i % len(Ls)] * J(.10) * np.interp(abs(a), [0, .5, 1.6, 2.5, PI], [1.08, .95, 1., .85, .78]); C, r = tongue(a, line0(abs(a)) + dz, k, out=.98, back=bk, lick=.10, wob=.05, ph=i * 1.7, m=10, lp=1.6, dig=.028); ray(C, w * J(.08), unit(r * .5 + V(0, 0, 1)), pl, 'head', False, 'petal', th=.36, m=10, nx=5)
    C, r = tongue(.12, .070, .22, out=1.05, back=-.12, lick=.45, wob=.12, ph=.6, m=12, lp=1.4, dig=.03); ray(C, .0165, unit(V(0, .1, 1)), 'mane', 'head', False, 'flame', th=.42, m=12, nx=5)
else:   # on his right side the mane is nearly a king's, on the left it is still the fringe of a cub, and the lock on the crown falls over to the long side
    G_ = lambda a: float(smooth(-.55, .85, a)) * (1 if a > -2.4 else 0) + .0
    for rw, (n_, dz, S0, L0, w, pl, bk) in enumerate(((44, .000, .105, .30, .0150, 'mane', .12), (34, -.030, .150, .50, .0230, 'mane', .26), (26, -.075, .185, .70, .0330, 'mane2', .42), (18, -.130, .200, .84, .0460, 'mane3', .60))):
        for i in range(n_):
            a = (i + .5 * (rw % 2)) * 2 * PI / n_; a = (a + PI) % (2 * PI) - PI; g_ = G_(a); k = lerp(S0, L0 * np.interp(abs(a), [0, .8, 2.0, 2.6, PI], [.80, 1., .92, .72, .55]), g_) * (1., .82, .92, .74)[i % 4] * J(.10); C, r = tongue(a, line0(abs(a)) + dz, k, out=.98, back=lerp(.12, bk, g_), lick=lerp(.08, .50, g_), wob=.07, ph=abs(a) * 5 + rw, m=13, lp=1.6, dig=.03, flick=.10 * g_); ray(C, w * lerp(1.05, 1.25, g_), unit(r * .6 + V(0, 0, .8)), pl, 'head', False, 'slim' if g_ > .35 else 'petal', th=.36, m=13, nx=3 if rw < 2 else 5)
    for i in range(9):   # the heavy lock on his crown that will not stay up
        o = h(-.020 + .022 * i, .215, .075 - .012 * i); d = V(.55 + .05 * i, .50 - .045 * i, .22); k = (.24, .32, .28, .36, .30, .38, .32, .30, .24)[i] * .86; ray([o - V(0, .03, 0), o + d * k * .34 + V(0, .030, .010), o + d * k * .70 + V(.030, -.010, .020), o + d * k + V(.060, -.110, .010)], .0330, V(.2, .6, .8), 'mane' if i % 3 else 'lite', 'head', False, 'flame', th=.4, m=12, nx=5)
    for i in range(33):   # and down that side of the neck
        t = .04 + .90 * (i % 11) / 10.5; a = .55 + .50 * (i // 11) + .1 * (i % 2); p, T, n = K.aim(K.nline, t, a, .8); d = -T * .8 + V(.10, -.45, -.30); d = unit(d - n * (d @ n) * .85); k = .27 * J(.14); ray([p - n * .02 - d * .03, p + d * k * .33 + n * .030, p + d * k * .68 + n * .048, p + d * k + n * .062], .0260, n, ('mane3', 'mane2', 'mane2')[i % 3], 'neck' if t > .25 else 'chest', False, 'flame', th=.34, m=9, nx=5)
# whiskers, claws hidden in the fur, and in the breast the place where the sun will be: a spark in the cub, a restless tuft of light in the half-grown one
WHP = []
for rw_, yy in enumerate((-.082, -.102)):
    for i in range(3 - rw_): p, n = K.hit(h(0, yy, Z - .075 - .024 * i - .010 * rw_), V(1, 0, .25), .4); WHP.append((p, n)); d = unit(n * V(1, .4, .6) + V(.5, -.26 - .22 * rw_, .10 - .16 * i)); k = A_((.17, .21, .18), (.22, .27, .23))[i]; ray([p - n * .004, p + d * k * .36 + V(0, .010, 0), p + d * k * .72 + V(0, .002, -.020), p + d * k + V(0, -.024, -.055)], .0015, V(0, .8, .6), 'wh', 'head', True, 'slim', th=.9, m=9, nx=3)
SUN, ns_ = K.hit(V(0, A_(.60, .955), L * .8), V(0, .05, 1), .6)
for rw_, (n_, k0, w) in enumerate(((7, .050, .0085), (5, .030, .0075)) if AGE == 1 else ((15, .140, .0130), (12, .090, .0110), (8, .050, .0095))):
    for i in range(n_): a = 2 * PI * (i + .5 * rw_) / n_; e_ = V(np.sin(a), np.cos(a), 0); p, n = K.hit(SUN * V(1, 1, 0) + e_ * .010 + V(0, 0, L * .8), V(0, 0, 1), .6); k = k0 * J(.15) * (1.25 if e_[1] < 0 else 1.); ray([p - n * .010, p + e_ * k * .4 + n * k * .42, p + e_ * k * .8 + n * k * .50, p + e_ * k * 1.1 + n * k * .30 - V(0, .15 * k, 0)], w, n, 'lite', 'chest', False, 'slim', th=.4, m=7, nx=3)
if AGE == 2: K.claw(.30)
else: q_, d_ = GR[8]; d_ = unit(d_); tube(np.array([q_ + d_ * .0005 + V(0, .008, 0), q_ + d_ * .0035 + V(0, .001, 0), q_ + d_ * .0035 - V(0, .008, 0), q_ + d_ * .0015 - V(0, .0165, 0)]), np.array([.0052, .0058, .0044, .0006]), 'claw', 'head', False, 8)
# ------------------------------------------------------------------ the tail: a candle that will be a torch
TE, TDr = TC[-1], unit(TC[-1] - TC[-4])
def candle(o, d, L_, r_, bone, sway=.02):
    t = np.linspace(0, 1, 15); q = unit(np.cross(d, X_)); C = o + d * (L_ * t)[:, None] + q * (sway * np.sin(t * PI * 1.6))[:, None] + X_ * (sway * .5 * np.sin(t * PI * 2))[:, None]; tube(C, r_ * pch([0, .08, .22, .38, .58, .78, .92, 1], [.34, .78, 1., .96, .66, .32, .11, .004])(t), 'candle', bone, False, 12); return C
if AGE == 1:
    candle(TE - TDr * .012, unit(TDr * .3 + V(0, 1, .05)), .270, .046, 'tail4', .034)
    for i in range(15): a = 2 * PI * i / 15; e_ = X_ * np.cos(a) + V(0, 0, 1) * np.sin(a); k = (.055, .036, .045)[i % 3]; o = TE + V(0, .100, 0); d = unit(e_ + V(0, (-.55, .15, .75)[i % 3], 0)); ray([o + d * V(.070, .120, .070), o + d * (V(.070, .120, .070) + k * .5), o + d * (V(.070, .120, .070) + k)], .0042, unit(np.cross(d, V(.3, .8, .5))), 'halo', 'tail4', False, 'slim', th=.9, m=5, nx=3)
else:
    candle(TE - TDr * .012, unit(TDr * .4 + V(0, 1, 0)), .250, .040, 'tail4', .03)
    for i in range(19):
        a = 2.4 * i; e_ = X_ * np.cos(a) + unit(np.cross(TDr, X_)) * np.sin(a); k = (.34, .20, .27, .15, .24)[i % 5] * (1.35 if e_[0] > .2 else .85) * J(.1); g = .10 * (i // 5) / 3; p = TE - TDr * (.02 + g); ray(stream(p + e_ * .010, TDr + e_ * .75, V(0, .85, -.35) + e_ * .20, k, .16, .8, .30, i * 1.3, 11), .0240, e_, ('mane', 'mane2', 'halo', 'mane2', 'mane3')[i % 5], 'tail4', False, 'slim', th=.4, m=11, nx=3)
    for i, (d, r_) in enumerate((((.085, .235, .03), .0125), ((-.050, .315, -.05), .0085), ((.030, .395, .02), .0060))): o = TE + V(*d); B(f'orb{i}', 'tail4', o); la, lo = np.linspace(0, PI, 7), np.linspace(0, 2 * PI, 9); D_ = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(9)), np.outer(np.sin(la), np.cos(lo))], 2).reshape(-1, 3); f = np.array([t for a in range(6) for c_ in range(8) for t in ([a * 9 + c_, (a + 1) * 9 + c_, a * 9 + c_ + 1], [(a + 1) * 9 + c_, (a + 1) * 9 + c_ + 1, a * 9 + c_ + 1])]); v = o + D_ * r_ * V(1, 1.35, 1); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * D_[f[:, 0]]).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.full(len(v), .5) * .9995 + 2 * K.T('candle'), np.full(len(v), .5)]), 8, f'orb{i}', False))
# ------------------------------------------------------------------ the skin under the fur
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; Yy, Zz = A[:, 1], A[:, 2]; big = noise3(P, 4., 3) - .5; fine = noise3(P, 70., 3) - .5
    u = np.clip((Yy - BEL) / (S - BEL) * .62 + .16 * N[:, 1] - (Zz - .05) / L * A_(.13, .24) + .34 * big, 0, 1); c_ = ramp(A_(['#ffe9bc', '#ffe2b4', '#fcd2b4', '#eec2c8', '#cbb0de', '#a492da'], ['#ffd8a4', '#fcaa8c', '#ec7a92', '#b8569c', '#7a44aa', '#4a3aa0']), u); lg = smooth(BEL * .95, BEL * .6, Yy); c_ = mix(c_, ramp(A_(['#ffd68a', '#ffe8c0', '#fff2dc'], ['#ffb858', '#f08a84', '#d0689c']), np.clip(Yy / BEL, 0, 1)), lg)
    s1 = noise3(np.c_[P[:, 0] * 60, P[:, 1] * 13 + 2.6 * Zz, P[:, 2] * lerp(14., 60., smooth(BEL * 1.1, BEL * .8, Yy))], 1., 3) - .5; s2 = noise3(np.c_[P[:, 0] * 130, P[:, 1] * 26 + 5 * Zz, P[:, 2] * lerp(28., 130., smooth(BEL * 1.1, BEL * .8, Yy))], 1., 2) - .5; body_st = s1 + .7 * s2
    wn = np.c_[x, y, z] - V(0, -.030, Z + .01); wr = np.linalg.norm(wn, axis=1) + 1e-6; fa = np.arctan2(wn[:, 1], wn[:, 0] + .004); fb = np.arccos(np.clip(-wn[:, 2] / wr, -1, 1)); face_st = noise3(np.c_[fa * 26, fb * 22, wr * 8 + 3], 1., 3) - .5 + .7 * (noise3(np.c_[fa * 56, fb * 46, wr * 15], 1., 2) - .5)
    hd = smooth(.50, .44, np.linalg.norm(q, axis=1)) * smooth(-.27, -.21, y) * smooth(-.24, -.10, z); st = lerp(body_st, face_st * smooth(.035, .08, wr), hd); hm = .0060 * st + .0005 * fine; ro = np.full(n, .85); em = np.zeros((n, 3))
    pg = smooth(A_(.21, .32), A_(.10, .12), Yy + .05 * big); c_ = mix(c_, ramp(['#ffb23a', '#ffcf62', '#ffe69a'], np.clip(.45 + .5 * N[:, 1] + .3 * big, 0, 1)), pg); em = em + X('#ffb040') * (A_(.16, .26) * pg)[:, None]; to = np.abs(noise3(np.c_[P[:, 0] * 18, P[:, 1] * 3, 0 * Yy], 1., 1) - .5)
    fc = mix(X(A_('#ffe6c4', '#ffc47e')), X(A_('#fff6e2', '#ffeac2')), smooth(-.035, -.10, y)); fc = mix(fc, X(A_('#f4cfa8', '#f0a070')), .55 * smooth(.10, .24, y) * smooth(.20, .02, z)); fc = mix(fc, X('#fff2cc'), .75 * np.exp(-((x / .040) ** 2 + ((y - .155) / .075) ** 2)) * (z > 0))
    eu, ev, fr = q_eye(A); rr = np.hypot(eu, ev); gp = (np.linalg.norm(A - ey['c'], axis=1) - ey['R']) / H; fc = mix(fc, X('#fffaf0'), .70 * np.exp(-(((eu + .1) / 1.2) ** 2 + ((ev + 1.05) / .45) ** 2)) * fr); fc = mix(fc, X(A_('#e2a878', '#c87a58')), A_(.42, .34) * np.exp(-(rr / 1.30) ** 6) * fr); tl = poly(eu, ev, [(-.95, -.30), (-1.25, -.62), (-1.36, -1.15), (-1.20, -1.10), (-1.02, -.72)]); fc = mix(fc, X(A_('#a878a0', '#6a2a78')), .0 * smooth(.08, -.04, tl) * fr); tx = np.clip((eu - .95) / .95, 0, 1); el = np.exp(-(np.abs(ev + .16 + .62 * tx ** 1.5) / (.17 * (1 - tx) + .010)) ** 2) * smooth(.80, .98, eu) * smooth(2.0, 1.7, eu) * fr; fc = mix(fc, X(A_('#a878b4', '#6a2a78')), .85 * el); bl_ = np.exp(-(((x - .105) / .042) ** 2 + ((y - .128) / .018) ** 2)) * (z > .05); fc = mix(fc, X('#fffaf0'), A_(.8, .15) * bl_)
    for x0, k0, y0, y1, w0 in ((.036, .30, .100, .205, .0110), (.078, .42, .118, .200, .0085)): m_ = np.exp(-((x - x0 - k0 * (y - y0)) / (w0 * (1 + 1.2 * face_st))) ** 2) * smooth(y0 - .012, y0 + .025, y) * smooth(y1 + .02, y1 - .04, y) * (z > .02); fc = mix(fc, X(A_('#c8a0cc', '#b0508c')), .52 * m_)
    c_ = mix(c_, fc, hd); em = em + X('#ffc46a') * (A_(.13, .07) * smooth(.35, -.75, N[:, 1]) + A_(.05, .02))[:, None]; c_ = c_ * (1 + (A_(.62, .42) * st * (1 - .8 * hd * np.exp(-(rr / 1.35) ** 6) * fr))[:, None] * V(.62, 1., 1.40))
    ns = poly(x, y, [(-.01, -.012), (.022, -.011), (.041, -.021), (.037, -.036), (.020, -.050), (.007, -.060), (-.01, -.063)]); nz_ = z > Z - .050; c_ = mix(c_, mix(X('#8a4468'), X('#eca0a8'), smooth(-.050, -.014, y)), smooth(.003, -.003, ns) * nz_); c_ = mix(c_, X('#4a1a3c'), smooth(1.15, .75, np.linalg.norm((np.c_[x, y, z] - V(.022, -.045, Z + .010)) / V(.010, .008, .018), axis=1)))
    u_ = lipu(x, z); ly = LIP(u_); fw_ = (z > .06) * hd; c_ = mix(c_, X('#5a3048'), smooth(.0038, .0016, x) * smooth(-.058, -.064, y) * (y > ly) * (z > Z - .10) * .8); c_ = mix(c_, X('#40203a'), (1 - smooth(.034, .016, x) * smooth(.012, .026, Z - .020 - z)) * smooth(1.25, .75, np.abs(y - ly) / np.clip(np.sqrt(np.clip(1 - N[:, 1] ** 2, 0, 1)), .16, 1) / A_(.0050 * np.interp(u_, [0, .05, .12, .165], [.75, 1., .85, .30]), .0050 * np.interp(u_, [0, .06, .16, .22], [.75, 1., .85, .30]))) * smooth(A_(.165, .225), A_(.145, .195), u_) * fw_)
    dw = np.min(np.stack([np.linalg.norm(A - w_[0], axis=1) for w_ in WHP]), 0); c_ = mix(c_, X('#d09a78'), .8 * smooth(.0055, .0030, dw)); em = em + fc * (.05 * hd)[:, None]; up = smooth(-.7, .3, ev); lid = smooth(1.15, .8, gp / lerp(.006, .013, up)) * smooth(1.60, 1.25, rr) * fr; c_ = mix(c_, X(A_('#3a1c3c', '#30104a')), lid * lerp(.55, 1., up))
    ng = smooth(A_(.56, .48), A_(.74, .68), u) * (1 - hd) * (1 - lg) * (Zz < .05); cell = A_(.070, .080); g_ = np.floor(P / cell); hs = lambda k: (np.sin(g_ @ V(12.9898, 78.233, 37.719) + k * 17.17) * 43758.5453) % 1; ce = (g_ + .5 + .5 * np.stack([hs(1), hs(2), hs(3)], 1) - .25) * cell; dd = np.linalg.norm(P - ce, axis=1); r_ = .0030 + .0050 * hs(4) ** 2; s8 = smooth(1.2, .5, dd / r_) * (hs(5) > .35) * ng; hl = np.exp(-(dd / r_ / 2.4) ** 2) * (hs(5) > .35) * ng; c_ = mix(c_, X('#ffffff'), np.clip(s8 + .30 * hl, 0, 1)); em = em + X('#f4f0ff') * (.75 * s8 + .22 * hl)[:, None]
    dl = np.linalg.norm(A - SUN - V(0, 0, .02), axis=1); lit = np.exp(-(dl / A_(.105, .22)) ** 2); c_ = mix(c_, X('#ffe08a'), .75 * lit); em = em + X('#ffbe50') * (A_(.55, .65) * lit)[:, None]; dt = np.linalg.norm(A - TE, axis=1); lt = np.exp(-(dt / .13) ** 2); c_ = mix(c_, X('#ffd478'), .7 * lt); em = em + X('#ffb648') * (.6 * lt)[:, None]
    cd = TE + V(0, .11, 0) - A; cl = np.linalg.norm(cd, axis=1); cl_ = np.clip((cd * N).sum(1) / (cl + 1e-6) + .25, 0, 1.1) * np.exp(-(cl / A_(.66, .80)) ** 2) * (1 - hd); c_ = mix(c_, X('#ffd488'), np.clip(.70 * cl_, 0, .8)); em = em + X('#ffb44c') * (.52 * cl_)[:, None]
    rg = np.hypot(np.hypot(x, y) - .27, z + .02); rl = np.exp(-(rg / .105) ** 2) * smooth(.17, .23, np.hypot(x, y)); c_ = mix(c_, X('#ffdc96'), .50 * rl); em = em + X('#ffb648') * (A_(.30, .16) * rl)[:, None]
    if AGE == 2: k_ = np.zeros(n); [np.maximum(k_, smooth(1.25, .55, np.linalg.norm((A - V(*q0)) / V(*r0), axis=1)), out=k_) for q0, r0 in GLN]; k_ = k_ * (1 - hd) * smooth(-.30, .10, body_st); c_ = mix(c_, X('#fff0b0'), .85 * k_); em = em + X('#ffc858') * (.85 * k_)[:, None]
    eq = (A - EC_) @ EM_; ei = smooth(1.12, .98, np.linalg.norm((eq - V(0, .004, .031)) / EI_, axis=1)) * (np.c_[N[:, 0] * np.where(P[:, 0] < 0, -1., 1.), N[:, 1:]] @ EM_[:, 2] > .05) * (np.linalg.norm(eq / ER_, axis=1) < 1.3); eu_ = np.clip((eq[:, 1] / ER_[1] + .7) / 1.5, 0, 1)   # inside the ear the light shines through the skin
    ci = ramp(A_(['#d88a78', '#f4b096', '#ffd2b0', '#ffe6cc'], ['#b04a58', '#e47a64', '#ffa878', '#ffcf9c']), np.clip(eu_ * .8 + .32 * (np.abs(eq[:, 0]) / EI_[0]) ** 2, 0, 1)); c_ = mix(c_, ci, ei); em = em * (1 - ei)[:, None] + ci * (ei * (.10 + .26 * eu_))[:, None]; hm = hm * (1 - .8 * ei)
    return c_, hm, ro, em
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
    K.pose = dict(spine=[0, .05, .04], chest=[.05, .06, .03], neck=[-.06, .10, 0], head=[-.08, .16, .17], tail0=[-.05, .10, 0], tail1=[0, .10, .04], tail2=[0, .05, .06]); step('fR', (-.62, .85), .075, .135, .45); step('fL', (.1, -.1), .010, 0., 0., .02); step('bR', (.2, .1), -.050); step('bL', (-.2, .1), .055)
else:   # a king's stride, on legs that are a hand too long for it
    K.pose = dict(spine=[.02, -.05, 0], chest=[-.05, .05, .02], neck=[-.10, .10, 0], head=[.02, .20, .09], tail0=[.42, -.20, 0], tail1=[.20, -.14, 0], tail2=[.08, -.10, 0]); step('fL', (-.45, .40), .250, .165, .50); step('fR', (.15, -.1), -.040, 0., 0., .015); step('bL', (.2, .1), -.150); step('bR', (-.2, .1), .110)
B('perch', 'root', [0, 0, 0])
K.alive = .05
from fairykit import follow; follow(K)   # the down bends with the skin
from wonder import wonder   # the little light he already has: in the tail, and where the sun will be
wonder(K, shed=['halo'] if AGE == 1 else [('mane', .4), 'halo'], into='light', flow=['mane', 'lite'], trace='light', power=tuple(float(k) for k in (TE + V(0, .10, 0) if AGE == 1 else SUN)), reach=A_(.10, .16))
from solid import solid; solid(K)   # the skin itself never dissolves
K.save(res=A_(.0050, .0062), tris=A_(22000, 21000), head_tex=2.0)
