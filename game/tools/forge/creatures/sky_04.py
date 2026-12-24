"""SKY 4. FINIMBUS, the flying fish who took the sea with him when he jumped.
Power: his tail, it pulls a breaking wave of sky up behind him and silver fish leap out of its face, Whole Shoal.

One idea: he does not fly, he surfs. His tail has become a wave of deep blue sky, wider than he is, and it is always just about to break with a lip of cloud.
Real animal, still readable: the four-winged flying fish, by the two pairs of long glider fins, the big eye and the level back. Everything else is invented: a crest like a small wave, wind whiskers, ear fins, a tail of sky.
Habitat in the design: open sea and open air at once. Ultramarine from above and pearl from below, as every fish of the surface, and the line between both glows like the horizon in the minute before sunrise.
Its ring: the hoop of cloud with a silver fish halfway through its jump.
What cannot be: a wave made of sky that follows him over dry land, with fish in it.
Motif: the breaking wave. Big behind him, medium in the four sails, small in the crest.
Colour: ultramarine, pearl, dawn pink, and peach as the one warm accent, which is all light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from skywind import Air
from eyes import alive; from fairykit import gleam
GLOW = '#ffb3c4'
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians
PROF = {k: pch(*v) for k, v in dict(petal=([0, .15, .45, .72, .90, .97, 1], [.40, .74, 1., .98, .66, .34, .03]), gill=([0, .12, .35, .62, .85, .96, 1], [.10, .46, .84, 1., .82, .48, .10])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]

class Wave(Beast):
    """Fins as sails of billowing webs between rays, plates that hug the body, a real eyeball in a socket."""
    hugs = []
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        """at: point on the head, d: where the eye looks, z: half width of the opening, k: ball radius / z, lid: outline of the opening, all in head units."""
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 30)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L, rim=rim); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.15, shape=L, paint=None, bone='head'))
    def m_lid(s, col, w0=.0035, w1=.013, low=.25):
        """Dark lid line along the drawn outline of the opening and nowhere else: full on the upper lid, a breath on the lower one. w0, w1: its width beyond the roll of the lid, below and above."""
        e = s.ball; sh = e['shape']; sh = np.concatenate([sh + (np.roll(sh, -1, 0) - sh) * k for k in np.arange(8) / 8]); L = sh * e['z']; T = cKDTree(e['c'] + e['u'] * L[:, :1] + e['v'] * L[:, 1:] + e['d'] * np.sqrt(np.clip(e['R'] ** 2 - (L ** 2).sum(1, keepdims=True), 0, None))); r0, r1 = e.get('rim', (.0060, .0105))
        def fn(A, N, q, P): d, i = T.query(A, workers=-1); y = sh[i, 1]; up = smooth(-.75, .30, y); w = (lerp(w0, w1, up) + .6 * lerp(r0, r1, smooth(-.35, .45, y))) * s.H; return smooth(1.12, .82, d / w) * lerp(low, 1., up), col, 0.
        return fn
    def _eyes(s, iris, one, S=1024):
        e = s.ball; nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = e['u'] * X[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(X, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.30)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('sail'):   # deep water at the root, then shallow, then pearl, and the first light of the day along the hem; light runs in fine threads from the root outward
            n = noise3(P, 7., 2) - .5; y = t + .07 * n * smooth(0, .3, t); c = ramp(['#14207e', '#1f3fc4', '#3a7cf0', '#8cc8ff', '#eaf4ff', '#ffd3e2', '#ffb8b4', '#ffd2a0'], np.clip(y / p['sail'], 0, 1)); q = x * 2.1 + .5 * n; th_ = np.exp(-(((q - np.floor(q)) - .5) / .13) ** 2) * smooth(.04, .3, t) * smooth(.95, .6, t)
            c = mix(c, np.clip(c * 1.25 + .10, 0, 1), th_ * .6); c = c * (1 - .22 * smooth(.25, .0, t))[:, None]; e = c * (.10 + .22 * smooth(.62, .95, y) + .10 * th_)[:, None]; h = h * 0
        if p.get('skin'): c = mix(c, bodycol(P), 1 - .85 * smooth(.88, .99, np.maximum(x, t)) * smooth(.35, .60, t)) * (1 - .12 * smooth(.3, .0, t))[:, None]
        if p.get('lip'): d_ = MT_.query(np.c_[np.abs(P[:, 0]), P[:, 1:]], workers=-1)[0] / s.H; c = mix(bodycol(P), hexc('#ff9fb0'), .16 * smooth(.024, .008, d_)); cn_ = np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - MP[-1], axis=1) / s.H; c = mix(c, hexc('#5a3a80'), .55 * smooth(.0075, .0035, d_) * smooth(.012, .070, cn_)); e = c * .06; h = h * 0; r = np.full(len(P), .5)
        if p.get('wave'):   # sky by day, drawn out by the wind: deep below, light where the crest gets thin, long threads of flow and small far clouds that ride up the face
            fl_ = noise3(np.c_[P[:, 0] * 2.2, P[:, 1] * .8, P[:, 2] * .8], 1.4, 2) - .5; c = ramp(['#dff2ff', '#7cc0ff', '#2f6ef2', '#1a3fc8', '#1c46d2', '#3f86f6', '#9ad4ff', '#f2faff'], np.clip(t + .10 * fl_, 0, 1)); g_ = noise3(np.c_[P[:, 0] * 9., P[:, 1] * 1.6, P[:, 2] * 1.6] + 7, 2., 3); th_ = smooth(.54, .66, g_) * smooth(.06, .2, t) * smooth(1., .8, t)
            cl_ = smooth(.50, .78, noise3(np.c_[P[:, 0] * 1.2, P[:, 1] * 1.6, P[:, 2] * 1.4] + 3, 1.5, 2)) * smooth(.15, .35, t) * smooth(.95, .75, t); th_ = smooth(.42, .72, noise3(np.c_[P[:, 0] * 2.9, P[:, 1] * .55, P[:, 2] * .55] + 7, 1.5, 2)) * smooth(.12, .40, t) * smooth(1., .82, t); c = mix(c, hexc('#8fd0ff'), .55 * th_); c = mix(c, hexc('#e6f3ff'), .40 * cl_); e = c * (.10 + .16 * smooth(.55, 1., t) + .10 * th_)[:, None]; h = h * 0
        if p.get('silver'): v_ = np.clip(.5 + .5 * N[:, 1], 0, 1); c = ramp(['#ffffff', '#d6eaff', '#7fbcff', '#2f62e6'], np.clip(v_ + .10 * np.sin(t * 40.), 0, 1)); e = c * .25
        return c, h, r, e
    def _skin(s, P, N):
        A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d_ = MT_.query(A, workers=-1)[0] / s.H; w = .7 * smooth(.012, .005, d_); bl_ = smooth(.10, -.30, (P[:, 1] - horizon_(P[:, 2])) / HH(np.clip(P[:, 2], -.78, .84)))   # scales run over cheek and chin, finer and finer, and only the lips are bare
        s.coatf.update(tex='scales', size=.036, sizef=lambda p: np.where(p[:, 2] > .40, lerp(.036, .0125, smooth(.44, .86, p[:, 2]) ** .8) * lerp(.72, 1., smooth(.05, .26, MT_.query(np.c_[np.abs(p[:, 0]), p[:, 1:]], workers=-1)[0] / s.H)), .036) * lerp(1., lerp(.86, .60, smooth(-.20, .46, p[:, 2])), smooth(.10, -.30, (p[:, 1] - horizon_(p[:, 2])) / HH(np.clip(p[:, 2], -.78, .84))))); out = list(super()._skin(P, N)); fine = lerp(1., .62, smooth(.50, .84, A[:, 2]))
        out[1] = out[1] * fine * (1 - .96 * w) * lerp(1., lerp(.50, .30, smooth(.0, .5, P[:, 2])), bl_); _ = 0
        out[0] = mix(np.asarray(out[0], float), hexc('#5a4a86'), .60 * smooth(.0125, .0050, d_) * smooth(.0, .10, np.linalg.norm(A - MP[-1], axis=1) / s.H)); ph = np.arctan2(N[:, 1], np.abs(N[:, 0]) + .2) * 1.5 + P[:, 2] * 2.1 + 1.6 * (noise3(P, 3., 2) - .5) + (out[1] / .004).clip(-1, 1) * .16; pc = ramp(['#ffd9e6', '#ffeccf', '#fffdf6', '#d3f6f0', '#d6deff', '#ecd6fb', '#ffd9e6'], np.mod(ph * .55, 1.)); out[0] = mix(out[0], pc, .62 * bl_ * (1 - .5 * w)); out[2] = np.asarray(out[2], float) * (1 - .30 * bl_) if np.ndim(out[2]) else out[2]; return tuple(out)
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.003):
        a, m = G.shape[:2]; du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); nn = unit3(np.cross(dv, du)); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(X) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if q @ (nn.reshape(-1, 3).sum(0)) > 0 else f[:, ::-1]
        sv, xv = np.tile(S, a), np.repeat(np.abs(X), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., camber=.12, twist=0., lead=1., trail=1., mirror=True, back=True, m=12, nx=5, th=.003):
        """A free feather. bend: tip towards n, side: sideways sweep, twist: one edge up like a louvre, lead / trail: width of the two halves."""
        t = along(m); X = np.linspace(-1, 1, nx); d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); n = N_.mean(0); Q = np.cross(T, N_); W = PROF[prof](t) * w
        G = np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]); s.grid(G, t, X, n, pal, bone, mirror, back, th)
    def tri(s, vs, ts, xs, n, pal, bone, mirror=True, back=True, th=.0016):
        v = np.array(vs, float); q = np.cross(v[1] - v[0], v[2] - v[0]); k = 1. if q @ n > 0 else -1.; q = unit(q) * k; f = np.array([[0, 1, 2]]) if k > 0 else np.array([[0, 2, 1]]); t, x = np.array(ts, float), np.array(xs, float); P = v + q * th
        if back: P = np.vstack([P, v - q * th]); f = np.vstack([f, f[:, ::-1] + 3]); t, x = np.r_[t, t], np.r_[x, x]
        s.parts.append(((P, f, np.c_[t.clip(0, 1) * .9995 + 2 * s.T(pal), x]), 8, bone, mirror))
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=5):
        """A feather that lies on the body and only lifts at its tip. Laid down all together in lay()."""
        t = along(m); X = np.linspace(-1, 1, nx); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n)
        W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in X]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .014 * (1 - smooth(0, .30, t)) for x in X]); s.hugs.append((G, O, t, X, pal, bone, mirror, s.base))
    def lay(s):
        for A in {id(g[-1]): g[-1] for g in s.hugs}.values():
            H_ = [g for g in s.hugs if g[-1] is A]; P = np.concatenate([g[0].reshape(-1, 3) for g in H_]); O = np.concatenate([g[1].ravel() for g in H_]); i = 0
            for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
            P = P + grads(A, P, .006) * O[:, None]
            for G, _, t, X, pal, bone, mir, _ in H_: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; nn = grads(A, g[len(X) // 2, len(t) // 2][None])[0]; s.grid(g, t, X, nn, pal, bone, mir, False, 0.)
        s.hugs = []
K = Wave('sky_04'); b = K.b; B = b.bone
def pal(n, c, sail=0., skin=0., silver=0., wave=0., lip=0., **k): K.pal(n, c, **k); K.pals[n].update(lip=lip, sail=sail, skin=skin, silver=silver, wave=wave)
pal('sail', ['#14207e', '#ffffff'], sail=1.0, rough=.5); pal('sail2', ['#14207e', '#ffffff'], sail=.96, rough=.5); pal('ray', ['#111a6a', '#2447c8', '#6fb0fa', '#eaf4ff', '#ffe0d0'], glow=(.0, .30), rough=.45); pal('gill', ['#8fb8e8', '#cfe0f4', '#ffd3dc'], rough=.4, skin=1.)
pal('wave', ['#2f6ef2', '#ffffff'], wave=1., rough=.5); pal('lip', ['#ffffff', '#ffffff'], lip=1., rough=.5); pal('gape', ['#2a1038', '#3c1640'], rough=.8); pal('foam', ['#ffffff', '#ffffff', '#e6efff', '#b4d0ff', '#6f9df0'], glow=(.30, .20), rough=.9); pal('drop', ['#ffffff', '#9ad6ff', '#3a7cf0'], glow=.35, rough=.35); pal('fish', ['#c9dcff', '#ffffff'], silver=1., rough=.35); pal('fishfin', ['#8cc8ff', '#ffffff', '#ffd3c0'], glow=.3, rough=.5)
pal('down', ['#ffffff', '#ffffff', '#fff2ee', '#ffdfe0', '#cfdcff'], glow=(.18, .10), rough=.9); pal('thread', ['#8fd0ff', '#d8f0ff', '#ffffff', '#ffffff'], glow=(.12, .35), rough=.8); pal('claw', ['#a9d2ff', '#e2f0ff', '#ffffff', '#ffffff'], glow=(.20, .26), rough=.9); pal('whisk', ['#f2f4f8', '#eef4ff', '#ffffff', '#ffe3ea', '#ffffff'], glow=(.10, .40), rough=.5); pal('rimc', ['#ffffff', '#fff3f0', '#e3e6ff', '#a9bdf6', '#7f95e8'], glow=.10, rough=.8); pal('mistc', ['#ffffff', '#ffeef0', '#dfe6ff', '#b9cbff'], glow=.16, rough=.8)
AIR = Air(K, ('#ffffff', '#ffffff', '#eef4ff', '#dfe9ff'), glow=.22)

# ---- body: one swift line, built lying flat; it comes out of the door at the waist and nothing lies behind it
YC = 1.30; X_, UP, FW = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); H = .62; hc = V(0, YC + .020, .74); K.H, K.hc, K.S, K.L = H, hc, YC, 1.
cl = lambda z: V(0, YC + .045 * np.sin(1.9 * (z + .2)) - .02, z)
ZT = [-.80, -.66, -.42, -.05, .26, .50, .70, .84]; HH, HW = pch(ZT, [.080, .092, .124, .172, .202, .200, .170, .114]), pch(ZT, [.070, .080, .106, .142, .166, .170, .150, .104])
B('root', None, [0, 0, 0]); B('body1', 'root', cl(.10)); B('body0', 'body1', cl(.38)); B('body2', 'body1', cl(-.16)); B('body3', 'body2', cl(-.52)); B('head', 'body0', cl(.56)); B('jaw', 'head', hc + V(0, -.05, .06) * H)
Sx = np.linspace(-.80, .66, 21); bn_ = lambda z: 'head' if z > .58 else 'body0' if z > .27 else 'body1' if z > -.02 else 'body2' if z > -.30 else 'body3'
for a, e_ in zip(Sx, Sx[1:]): m_ = (a + e_) / 2; b.slab(bn_(m_), cl(a), cl(e_), float(HH(a)), float(HH(e_)), X_, float(HW(m_) / HH(m_)), .05)
K.nline = K.bline = catmull([cl(z) for z in np.linspace(.6, -.78, 12)], 40); K.nk = [cl(.5)]; K.nb = cl(.2); K.tail = [cl(-.78)] * 2; K.sb = ['body0', 'body1', 'body2', 'body3']
# ---- head: long clear brow line, large eye, a long mouth that stands open in the wind of the leap
e, cc = K._e, K._c; h = K.h; K.nz = .5
e('head', (0, .004, -.12), (.262, .300, .52), .05); e('head', (0, .060, .060), (.190, .196, .330), .12); e('head', (0, .004, .170), (.196, .190, .310), .10); e('head', (.108, -.052, .070), (.122, .140, .210), .07); e('head', (0, -.020, .345), (.112, .098, .180), .11); e('jaw', (0, -.088, .292), (.104, .056, .236), .055)
MP = []   # the mouth: from the tip straight back under the eye, along the edge where the pearl meets the blue
for t in np.linspace(-.04, 1, 16): a_ = 1.34 * t; MP.append(K.drop(b.arrays(), h(.150 * np.sin(a_), -.052 - .012 * np.sin(PI * max(t, 0)) - .006 * max(t, 0) ** 2, .345 + .175 * np.cos(a_) - .135 * max(t, 0) ** 1.6)[None], unit(V(np.sin(a_), -.10, np.cos(a_) + .02)))[0])
MP = np.array(MP); MT_ = cKDTree(catmull(list(MP), 120)); MN = unit3(MP - h(0, -.05, .25))
def gash(k):   # the mouth stands a finger open, as in the middle of a leap: a real slit along the line, wide at the tip, gone at its corner
    T_ = np.gradient(MP, axis=0)
    for i in range(len(MP)): t = i / (len(MP) - 1); tn = unit(T_[i]); n = unit(MN[i] - tn * (MN[i] @ tn)); b.cut('jaw', MP[i], np.array([.036, max(.0012, k * (1 - t) ** .7), .024 * (1 - .75 * t)]) * H, .006 * H, np.stack([tn, np.cross(n, tn), n], 1))
gash(.0135)
b.ell('head', MP[-1] - V(0, -.004, .034) * H - MN[-1] * .012 * H, np.array([.024, .040, .028]) * H, .035 * H)   # the small cushion of the cheek behind the corner
def eyepaint(x, y):
    """The minute before the sun comes up over the sea: gold on the horizon low in the eye, rose above it, then day, then the last of the night under the lid."""
    S = x.shape; dx, dy = x + .03, y + .01; r = np.hypot(dx, dy) / .93; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S) + .5 * (noise3(un + 5, 26., 2) - .5).reshape(S)
    C = ramp(['#ff8f4a', '#ffbf5a', '#ffe9a0', '#ffc24a', '#ff8a5a', '#e07ab0', '#6a78e8', '#2a3cb0', '#1a2480'], np.clip((dy.ravel() + .92) / 1.62 + .07 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .5 * st * smooth(.36, .50, r))[..., None]
    fr_ = np.maximum(0, np.cos(an - PI)) ** 5; rp_ = r / (1 + .62 * fr_); C = mix(C, hexc('#0a0c2c'), smooth(.318, .278, rp_));   # a fish's pupil, drawn to a point towards where it swims
    C = mix(C, hexc('#0b1040'), smooth(.80, .965, r)); E = C * ((.05 + .50 * smooth(.45, -.5, dy)) * smooth(.30, .46, r) * smooth(.90, .70, r))[..., None]
    return gleam(*alive(C, C * .04 + E, x, y, iris=(-.03, -.01, .93), pupil=(.300, .300), calm=.85, glow=.65, top=1.0, light=(-.28, .26), glint=0.), x, y, at=(-.25, .17), size=(.085, .115), k=.60)
K.eyeball((.226, .046, .128), (.88, .10, .46), 0, .104, 1.50, [(np.cos(a), np.sin(a) * (.97 if a < PI else 1.)) for a in np.arange(12) / 12 * 2 * PI], sink=-.019, hollow=(1.06, 1.06, .95), lift=.25, rim=(.0150, .0175), paint=eyepaint)
WP = K.drop(b.arrays(), h(.090, -.105, .330)[None], unit(V(.9, -.1, .2)))[0]; b.cap('head', WP - V(.012, 0, 0), WP + V(.006, -.005, -.008), .0060, .0036, .012)   # a small cone of skin for the whisker
# ---- the gills: three soft folds of his own skin, a deep groove behind each. He breathes clouds, and in the grooves one sees the light they come from
GILL = []
for i, (z0, y0, hh, bulge, wd_) in enumerate(((-.082, -.012, .152, .050, .046), (-.160, -.012, .132, .044, .042), (-.232, -.010, .108, .036, .036))):
    q_ = np.linspace(-1, 1, 15); A_ = b.arrays(); zz, yy = z0 - bulge * (1 - q_ ** 2) + .020 * q_, y0 + hh * q_; w_ = np.clip(1 - q_ ** 2, 0, 1) ** .55
    on_ = lambda dz: np.array([K.drop(A_, h(.215, y, z)[None], X_)[0] for y, z in zip(yy, zz + dz)]); GP = on_(0 * w_); PC = on_(wd_ * w_)   # the groove, and the middle of the fold in front of it
    N_ = grads(A_, GP); N_ = N_ / np.linalg.norm(N_, axis=1, keepdims=True); T_ = unit3(np.gradient(GP, axis=0)); S_ = unit3(np.cross(T_, N_)); S_ = S_ * np.sign(-S_[:, 2:3]); TI = N_ * np.cos(rad(21)) - S_ * np.sin(rad(21))
    for a in range(14): b.slab('head', PC[a] - N_[a] * .004 * H, PC[a + 1] - N_[a + 1] * .004 * H, (.006 + wd_ * w_[a]) * H, (.006 + wd_ * w_[a + 1]) * H, unit(TI[a] + TI[a + 1]), .40, .012 * H)   # one soft lap of skin, its back edge lifts
    for a in range(1, 14): b.cut('head', GP[a] + S_[a] * .012 * H - N_[a] * .004 * H, np.array([.030, .0190 * w_[a] + .001, .028 * w_[a] + .002]) * H, .008 * H, np.stack([T_[a], S_[a], N_[a]], 1))
    GILL.append((GP + S_ * .012 * H, N_, S_, w_))
GT_ = cKDTree(np.concatenate([catmull(list(g[0][1:-1]), 90) for g in GILL])); GW_ = np.concatenate([np.interp(np.linspace(1, 13, 90), np.arange(15), g[3]) for g in GILL]); GS_ = np.concatenate([np.stack([np.interp(np.linspace(1, 13, 90), np.arange(15), g[2][:, k]) for k in range(3)], 1) for g in GILL])
K.freeze()
tq = np.linspace(0, 1, 40); MC = catmull(list(MP), 40); mn = unit3(MC - h(0, -.05, .24)); lw = np.clip(1 - tq ** 5, 0, 1) ** .6 * (.80 + .20 * np.cos(tq * 3))   # lips
og = np.clip(1 - tq, 0, 1) ** .80 * (.86 + .34 * tq); K.hard2(list(MC - mn * (.0125 * (1 - tq) ** .7 + .0018 * tq ** 3)[:, None] * H), np.maximum(.0150 * H * (1 - tq) ** .7, .0036 * H * og), 'gape', 'jaw', n=70, seg=10)   # the dark between them
# ---- fins: long rays that stand out over the hem, a web between them that is hollowed by the wind
def fin(n, root, dirs, LEN, nrm, bone, pal_, sc=.03, bend=.0, m=18, mirror=True, rays=.0062, bil=.22, out=.045, sweep_=0., sw=None):
    t = along(m); X = np.linspace(-1, 1, 7); swd = V(0, 0, -1.) if sw is None else V(*sw)
    ray = lambda u, tt, L_: np.asarray(root(u)) + dirs(u) * (tt * L_)[:, None] + nrm(u) * (bend * L_ * tt ** 2)[:, None] + swd * (sweep_ * L_ * tt ** 2.2)[:, None]
    for i in range(n):
        ua, ub = i / n, (i + 1) / n; cw = np.linalg.norm(ray(ub, t, LEN(ub)) - ray(ua, t, LEN(ua)), axis=1); G = np.stack([ray((ua + ub) / 2 + x * .5 / n, t, LEN((ua + ub) / 2 + x * .5 / n) * (1 - sc * (1 - x * x) * 2.2)) + nrm((ua + ub) / 2) * (bil * cw * (1 - x * x) * (.25 + .75 * t))[:, None] for x in X]); K.grid(G, t, X, nrm((ua + ub) / 2), pal_, bone, mirror, True, .0020)
    for i in range(n + 1):
        u = i / n; L_ = float(LEN(u)); k = 1.9 if i == 0 else 1.; q = np.linspace(0, 1 + out * (1 if i else 1.4), 9); K.hard2(list(ray(u, q, L_)), np.interp(q, [0, .2, .6, .95, 1.05], [rays * 1.7, rays * 1.25, rays * .90, rays * .55, rays * .10]) * k, 'ray', bone, mirror=mirror, n=22, seg=6)
    return ray
def spread(a, c, w=None):
    a, c = unit(V(*a)), unit(V(*c)); W_ = np.arccos(np.clip(a @ c, -1, 1)); return lambda u: (a * np.sin((1 - u) * W_) + c * np.sin(u * W_)) / np.sin(W_)
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'body0', V(.150 * q, YC + .060, .36)); B('pf' + s_, 'body2', V(.110 * q, YC - .080, -.10))
PA, PC = (.82, .56, .16), (.42, -.30, -.90); pn = unit(np.cross(V(*PC), V(*PA))); pn = pn if pn[1] > 0 else -pn
PLEN = pch([0, .08, .24, .45, .70, .88, 1.], [1.62, 1.66, 1.30, .98, .76, .62, .50])
wing = fin(12, lambda u: V(.140 - .02 * u, YC + .085 - .075 * u, .42 - .20 * u), spread(PA, PC), PLEN, lambda u: pn, 'waR', 'sail', bend=.10, sweep_=.30, sw=(0, .10, -1.))
QA, QC = (.86, -.34, -.10), (.34, -.62, -.70); qn = unit(np.cross(V(*QC), V(*QA))); qn = qn if qn[1] > 0 else -qn
fin(8, lambda u: V(.095 - .02 * u, YC - .095 - .020 * u, .04 - .10 * u), spread(QA, QC), pch([0, .12, .4, .75, 1.], [.84, .82, .58, .38, .28]), lambda u: qn, 'pfR', 'sail2', bend=.08, m=14, rays=.0048, sweep_=.25)
top = lambda z: K.hit(cl(z), V(0, 1, 0), .5)[0]; Xn = lambda u: X_   # the crest: a wave that is just about to break
fin(12, lambda u: top(lerp(.735, -.30, u)) - V(0, .012, 0), spread((0, .70, -.70), (0, .42, -.90)), pch([0, .10, .30, .5, .75, 1.], [.07, .22, .56, .46, .28, .16]), Xn, 'body0', 'sail2', m=13, mirror=False, rays=.0044, bil=.10, sweep_=.55)
def horizon_(z): return YC + .020 + .045 * np.sin(1.9 * (z + .2)) - .02 - .035 * smooth(.35, .75, z)
def bodycol(P):
    z = P[:, 2]; v = (P[:, 1] - horizon_(z)) / HH(np.clip(z, -.78, .84)); c = ramp(['#fff4ea', '#ffffff', '#ffffff', '#ffffff', '#ffe2b8', '#7f8df6', '#2f55e0', '#1a2f9e', '#121f78'], np.clip((v + .85) / 1.70, 0, 1))
    return mix(c, ramp(['#6fb4ff', '#2f6ef2', '#1a3fc8'], np.clip((-.34 - z) / .30 + .06 * np.sin(np.arctan2(P[:, 1] - YC, P[:, 0]) * 5), 0, 1)), smooth(-.26, -.52, z + .03 * np.sin(np.arctan2(P[:, 1] - YC, P[:, 0]) * 6)))
K.lay()
# ---- wind whiskers
p0, n = K.hit(h(.090, -.105, .330), unit(V(.9, -.1, .2)), .3); [B('veilw1' + q, 'head', p0 * V(m, 1, 1)) for q, m in (('L', -1), ('R', 1))]
P_ = catmull([p0 - n * .012, p0 + n * .016 + V(0, -.010, -.012), p0 + V(.066, -.048, -.10), p0 + V(.130, -.050, -.28), p0 + V(.190, .010, -.52), p0 + V(.27, .030, -.80), p0 + V(.33, -.005, -1.02)], 60)[:54]   # one clean line on each side: it begins as a fold of skin and is air before it ends
K.hard2(list(P_[::3]), np.interp(np.linspace(0, 1, 18), [0, .05, .20, .6, 1], [.0050, .0032, .0024, .0018, .0006]), 'whisk', 'veilw1R', n=60, seg=7)
# ---- his breath: thin cloud runs out of every groove, back over the shoulder
for i, (GP, N_, S_, w_) in enumerate(GILL):
    BG = [AIR.bone(f'veilg{i + 1}{c_}', 'head', GP[7] * V(m, 1, 1)) for c_, m in (('R', 1), ('L', -1))][0]
    for a, k_, lf in ((9.4, 1., .16), (6.0, .80, .02)):
        p = np.array([np.interp(a, np.arange(15), c) for c in GP.T]); n_ = N_[int(a)]; L_ = (.44, .36, .28)[i] * k_; bk = unit(V(.12, lf, -1.)); P_ = catmull([p, p + n_ * .020 + bk * .030, p + n_ * .040 + bk * .30 * L_, p + n_ * .046 + bk * .66 * L_ + V(0, .030, 0), p + n_ * .030 + bk * L_ + V(0, .018, 0)], 60)
        AIR.bank([(P_[int(59 * t ** 1.25)] + V(0, .010, 0) * (-1) ** g * t, (.012 + .034 * np.sin(PI * min(1., .10 + t * .75))) * k_) for g, t in enumerate(np.linspace(.04, 1., 9))], (.80, .35, .30), BG, 'down', seed=31 + 7 * i + int(a), m=7, deep=.55, e0=.24 + .06 * i, own=.24, dark=-.10, light=(.4, .7, .2))
# ---- the throat: he has slept on clouds for so long that one has stayed
rt = np.random.default_rng(21); sp = []; fr_ = []
for i in range(56):
    row = i % 4; q = (i // 4 + .5 * (row % 2) + rt.uniform(-.2, .2)) / 14; a = max(q, 0) * 1.78; z = (.480, .430, .375, .320)[row]; p, n = K.hit(cl(z), V(np.sin(a), -np.cos(a), .10), .4); sp.append((p - n * .002 + V(0, 0, rt.uniform(-.012, .012)), lerp(.050, .030, q) * rt.uniform(.75, 1.25)))
for i in range(30): a = rt.uniform(0, 1.86); z, k = ((.525, 1.), (.270, -1.))[i % 2]; p, n = K.hit(cl(z + rt.uniform(-.016, .016)), V(np.sin(a), -np.cos(a), .10), .4); fr_.append((p + n * rt.uniform(.004, .022) + V(0, 0, -.018 * (k < 0)), rt.uniform(.014, .027)))
AIR.bank(sp, (.45, -.55, .70), 'body0', 'down', seed=6, m=8, deep=.75, e0=.16, own=.34, dark=-.10, light=(.2, .7, .6)); AIR.bank(fr_, (.45, -.55, .70), 'body0', 'down', seed=9, m=7, deep=.5, e0=.42, own=.20, dark=-.10, light=(.2, .7, .6))
# ---- the wave: his tail runs out into it. A sheet of sky climbs up behind him, bends over his back and is about to break; the shoulders are lower and still smooth
TH = .26; WU, WF = V(0, np.cos(TH), np.sin(TH)), V(0, -np.sin(TH), np.cos(TH)); TE = cl(-.72); QF = pch([0, .14, .28, .42, .55, .68, .80, .90, 1.], [1.36, .86, .38, .02, -.18, -.14, .20, .58, .80]); QU = pch([0, .14, .28, .42, .55, .68, .80, .90, 1.], [-.50, -.50, -.42, -.10, .42, 1.02, 1.42, 1.40, 1.06])
KX = pch([-1.45, -1.05, -.60, -.10, .35, .80, 1.20, 1.45], [.34, .62, .90, 1.10, 1.02, .78, .50, .30]); QX = pch([-1.45, -.95, -.45, .0, .45, .95, 1.45], [.66, .80, .97, 1., .94, .76, .62]); BK = lambda x: -.20 * np.abs(x) ** 1.7
def face(x, q): k = float(KX(x)); q = q * float(QX(x)); f_, u_ = float(QF(q)), float(QU(q)); k = lerp(1., k, float(smooth(.18, .42, q))) if u_ > -.12 else lerp(1., k, .25); return TE + X_ * x * (1 + .05 * u_) + WF * (f_ * lerp(1., k, .6) + float(BK(x))) + WU * (u_ * k + .015 * np.sin(x * 7 + q * 5))
nx_, nq = 61, 34; XS, QS = np.linspace(-1.45, 1.45, nx_), np.linspace(0, 1, nq) ** .92; G = np.stack([np.stack([face(x, q) for q in QS]) for x in XS]); gx, gq = np.gradient(G, axis=0), np.gradient(G, axis=1); GN = unit3(np.cross(gq.reshape(-1, 3), gx.reshape(-1, 3))).reshape(G.shape); GN = GN if (GN[nx_ // 2, nq // 2] @ WF) > 0 else -GN
EE_ = np.maximum(np.maximum(lerp(1.04, .03, smooth(.0, .24, QS)), smooth(.80, .985, QS) * 1.04)[None] * np.ones((nx_, 1)), lerp(.03, 1.04, smooth(.62, 1.0, np.abs(XS) / 1.45))[:, None]); w = nq; f = np.array([t for i in range(nx_ - 1) for j in range(nq - 1) for t in ([i * w + j, (i + 1) * w + j, i * w + j + 1], [(i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1])]); v = G.reshape(-1, 3); gn = GN.reshape(-1, 3); tq = np.tile(QS, nx_)
f = f if (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * gn[f[:, 0]]).sum() > 0 else f[:, ::-1]; thk = (.012 * np.sin(PI * np.clip(tq, .02, 1.) ** .8) + .006)[:, None]; BW = AIR.bone('veilwave', 'body3', TE); AIR._add(np.vstack([v + gn * thk, v - gn * thk]), np.vstack([f, f[:, ::-1] + len(v)]), np.r_[tq, tq], np.zeros(2 * len(v)), np.r_[EE_.ravel(), EE_.ravel()], BW, 'wave', False)
# foam all along the lip: many soft puffs, thick in the middle, small on the shoulders; tatters fly ahead of it
rf = np.random.default_rng(3); sp, sq = [], []; gnf = lambda x, q: unit(np.cross(face(x, q + .01) - face(x, q - .01), face(x + .01, q) - face(x - .01, q)))
for j in range(30):   # the lip breaks into small round puffs that hang under it
    x = lerp(-1.00, 1.00, (j + rf.uniform(.1, .9)) / 30); k = float(np.interp(abs(x), [0, .5, 1.0], [1., .80, .30])) * rf.uniform(.60, 1.10); p = face(x, rf.uniform(.93, .985)); d_ = unit(face(x, .99) - face(x, .92)); o_ = unit(np.cross(X_, d_)); o_ = o_ if o_[1] > 0 else -o_; sx = X_ * rf.uniform(-.05, .05)
    sq.append((p + d_ * rf.uniform(.02, .07) * k + sx * .6 - o_ * .012 * k, rf.uniform(.046, .076) * k))
AIR.bank(sq, unit(WF + WU * .10), BW, 'foam', seed=7, m=9, mirror=False, deep=.55, e0=.30, own=.28)
for j in range(72):
    x = lerp(-1.24, 1.24, (j + rf.uniform(-.3, .3)) / 71); k = float(np.interp(abs(x), [0, .5, 1.22], [1., .85, .40])); row = j % 4; p1 = face(x, (.96, .90, .99, .84)[row]); d_ = unit(face(x, .99) - face(x, .90)); sp.append((p1 + d_ * (-.03, -.06, .05, -.03)[row] * k + WU * (.06, .10, .03, .07)[row] * k + WF * rf.uniform(-.02, .05), (.165, .150, .120, .130)[row] * k * rf.uniform(.85, 1.2)))
AIR.bank(sp, unit(WF + WU * .25), BW, 'foam', seed=4, m=10, mirror=False, deep=.7)
rg = np.random.default_rng(5)
for i, xs in enumerate((-.45, .25)):
    BN = AIR.bone(f'veilf{i}', 'body3', face(xs, 1.)); AIR.bank([(face(xs + rg.uniform(-.35, .35), 1.) + WF * rg.uniform(.10, .30) + WU * rg.uniform(-.16, .04), rg.uniform(.035, .075)) for _ in range(9)], WF, BN, 'foam', seed=9 + i, m=9, mirror=False, e0=.34)
for i in range(16): x = rg.uniform(-.9, .9); p = face(x, 1.) + WF * rg.uniform(.05, .42) + WU * rg.uniform(-.22, .16); AIR.bead(p, rg.uniform(.007, .017), 'drop', f'veilf{i % 2}', stretch=1.3, d=WF - WU * .4, n=6)
# ---- the shoal: silver fish leap out of the face of the wave beside him and dive in again
def little(o, d, u, L_, bone):
    d, u = unit(V(*d)), unit(V(*u)); q = unit(np.cross(u, d)); K.hard2([o + d * L_ * (k - .5) + u * L_ * .10 * np.sin(PI * k) for k in (0, .2, .5, .8, 1.)], np.array([.010, .088, .122, .070, .016]) * L_, 'fish', bone, mirror=False, n=14, seg=10, up=tuple(q), flat=1.)
    tl = o - d * L_ * .5
    for w_, l_ in ((u, .30), (-u, .34)): K.tri([tl + d * L_ * .05, tl - d * l_ * L_ + w_ * .20 * L_, tl - d * l_ * .45 * L_], (0, 1, .5), (0, 1, 0), q, 'fishfin', bone, False, True)
    for w_ in (q, -q): K.tri([o + d * L_ * .18 + w_ * .05 * L_, o - d * L_ * .16 + w_ * .32 * L_ + u * .12 * L_, o - d * .02 * L_ + w_ * .06 * L_], (0, 1, .4), (0, 1, 0), u, 'fishfin', bone, False, True)
for nm, x, q_, RR_, cnt, st, sz in (('ringS1', .80, .40, .52, 2, .9, .36), ('ringS2', -1.0, .44, .42, 1, .6, .30)):
    o = face(x, q_) + WU * .04; B(nm, 'body3', o)
    for i in range(cnt): a = st + 2 * PI * i / cnt; rd = WF * np.cos(a) + WU * np.sin(a); little(o + rd * RR_ * (1 + .05 * (-1) ** i), WF * np.sin(a) - WU * np.cos(a), rd, sz * (1 - .12 * (i % 3)), nm)
# ---- wind: from the tips of the sails thin white mist runs off behind him
[AIR.bone('veilT' + q, 'wa' + q, wing(.05, np.array([.9]), float(PLEN(.05)))[0] * V(m, 1, 1)) for q, m in (('R', 1), ('L', -1))]
for i, (u, L_, w_) in enumerate(((.0, .95, .024), (.085, .80, .020), (.17, .62, .017), (.25, .50, .014), (.34, .42, .012))):
    a_, z_ = wing(u, np.array([.80, 1.0]), float(PLEN(u))); d_ = unit(z_ - a_); P_ = catmull([a_, z_, z_ + d_ * .16 * L_ + V(0, 0, -.12) * L_, z_ + d_ * .20 * L_ + V(-.02, -.03, -.50) * L_, z_ + d_ * .14 * L_ + V(-.06, .0, -.95) * L_], 60); AIR.band(P_, V(.5, .85, 0), np.array([.2, .7, 1., .7, .1]) * w_, 'veilTR', e0=.20, e1=.40, edge=.05, streaks=1., ends=(.25, .70), nx=5, m=26, fold=0., arc=.2, mirror=True, pal='puff_')
# ---- skin: sea above, pearl below, and between both the line where the sun will come up
def paint(A, N, q, P): z = A[:, 2]; v = (A[:, 1] - horizon_(z)) / HH(np.clip(z, -.78, .84)); return np.ones(len(A)), bodycol(A), .20 * smooth(-.05, -.55, v)   # the clouds below shine up on him
def dawn(A, N, q, P): z = A[:, 2]; v = (A[:, 1] - horizon_(z)) / HH(np.clip(z, -.78, .84)); w = smooth(-.16, .02, z) * smooth(.62, .40, z); return np.exp(-((v - .02) / .075) ** 2) * w, mix(hexc('#ffb36a'), hexc('#fff0cc'), np.exp(-((v - .02) / .035) ** 2)), .75 * w
CH = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]
def stroke(pts, w0, w1, col, glow=0., fade=.85, soft=.15):
    T_ = cKDTree(catmull([V(*p) for p in pts], 300))
    def fn(A, N, q, P): d, j = T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); t = j / 299.; w = w0 * np.sin(PI * np.clip(t, 0, 1) ** .8) ** .8 + w1; return smooth(1 + soft, 1 - soft, d / w) * smooth(1.0, fade, t) * smooth(.0, soft * .8, t + .02), col, glow
    return fn
MASK = stroke(CH((.062, .400), (.072, .320), (.080, .200), (.086, .020), (.070, -.150), (.040, -.300)), .070, .006, '#101c74', soft=.45)
FRECK = K.m_dots('#ffe9c8', CH((.010, .330), (-.008, .290), (.004, .250), (-.040, -.140), (-.075, -.175), (-.115, -.200)), np.array([.0060, .0090, .0070, .0075, .0100, .0080]), head=True, glow=.6)
def breathlight(A, N, q, P):   # the light that clouds have inside: it stands in the groove and spills backwards on to the next fold, never forwards, so the lap in front stays a clean edge
    d, i = GT_.query(A, workers=-1); d = d / H; sd = ((A - GT_.data[i]) * GS_[i]).sum(1) / H; m = np.exp(-(d / lerp(.013, .036, smooth(-.004, .010, sd))) ** 1.5) * smooth(-.016, -.004, sd) * GW_[i]; return np.clip(1.15 * m, 0, 1), ramp(['#ff9a78', '#ffc58e', '#ffecc0', '#fffaf0'], np.clip(m * 1.1, 0, 1)), 1.15 * m
K.coat('#1a2f9e', '#2f55e0', '#ffffff', 'scales', .036, marks=[paint, dawn, MASK, K.m_lid('#0a0f3c', .0036, .0044, .95), breathlight], tone=.10, gap=.20, under=lambda A, N: np.zeros(len(A)))
K.shade = (.76, .82, 1.)
# ---- pose: out of the door, up into the air, banked, four sails open
K.lift = .06; K.pose = dict(body1=[-.52, .0, -.08], body0=[-.06, .05, 0], head=[.26, .16, .05], waR=[0, -.05, .06], waL=[0, -.52, -.30], pfL=[0, -.25, -.15]); K.alive = .05
from wonder import wonder
wonder(K, ends=[('sail', .80), ('sail2', .82), ('whisk', .50), AIR.fade], into='mist', flow=['wave', 'whisk'], trace='mist', colors=['#0b1c74', '#2f7af0', '#ffffff'], power=tuple(face(0, .5) + WF * .25), reach=.46)
from solid import solid
solid(K)
K.save(tris=30000)
