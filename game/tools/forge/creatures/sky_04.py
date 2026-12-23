"""SKY 4. FINIMBUS, the flying fish who took the sea with him when he jumped.
Power: the hole of sea round his waist, silver fish made of water leap out of it, over its rim of cloud and back in again from behind, Whole Shoal.

One idea: his tail is always still in the sea. Wherever he flies, a round door of deep blue water hangs round his waist with a rim of cloud, and he is for ever just bursting out of it.
Real animal, still readable: the four-winged flying fish, by the two pairs of long glider fins, the big eye and the level back. Everything else is invented: a crest like a breaking wave, wind whiskers, ear fins, no tail at all.
Habitat in the design: open sea and open air at once. Ultramarine from above and pearl from below, as every fish of the surface, and the line between both glows like the horizon in the minute before sunrise.
Its ring: the hoop of cloud with a silver fish halfway through its jump.
What cannot be: a door of water that stands upright in the air; its drops fall upward and turn into small clouds.
Motif: the breaking wave. Big in the four sails, medium in the crest, small in the splash round his waist.
Colour: ultramarine, pearl, dawn pink, and peach as the one warm accent, which is all light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from skywind import Air
from eyes import alive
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
        s.ball = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.15, shape=L, paint=None, bone='head'))
    def m_lid(s, col, w0=.0035, w1=.013, low=.25):
        """Dark lid line, exactly where the skin meets the ball: full on the upper lid, a breath on the lower one."""
        def fn(A, N, q, P): e = s.ball; D = A - e['c']; g = np.linalg.norm(D, axis=1) - e['R']; up = smooth(-.75, .30, D @ e['v'] / e['z']); w = lerp(w0, w1, up) * s.H; near = smooth(1.75, 1.35, np.hypot(D @ e['u'], D @ e['v']) / e['z']) * (D @ e['d'] > 0); return smooth(1.12, .82, g / w) * near * lerp(low, 1., up), col, 0.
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
        if p.get('silver'): v_ = np.clip(.5 + .5 * N[:, 1], 0, 1); c = ramp(['#6f8ff0', '#c9dcff', '#ffffff', '#bfe4ff'], np.clip(v_ + .12 * np.sin(t * 40.), 0, 1)); e = c * .22
        return c, h, r, e
    def _skin(s, P, N):
        A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; w = smooth(-.045, .030, A[:, 2] - .560 - .30 * np.abs(A[:, 1] - 1.27)); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        for k, tex, sz, hh in ((w, 'slick', .05, .12), (1 - w, 'scales', .036, 1.)):   # the scales melt into the bare head
            m = k > 0
            if m.any(): s.coatf.update(tex=tex, size=sz); q = super()._skin(P[m], N[m]); out[0][m] += q[0] * k[m, None]; out[1][m] += q[1] * k[m] * hh; out[3][m] += q[3] * k[m, None]
        out[2] = np.full(len(P), .42); return tuple(out)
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
def pal(n, c, sail=0., skin=0., silver=0., **k): K.pal(n, c, **k); K.pals[n].update(sail=sail, skin=skin, silver=silver)
pal('sail', ['#14207e', '#ffffff'], sail=1.0, rough=.5); pal('sail2', ['#14207e', '#ffffff'], sail=.96, rough=.5); pal('ray', ['#111a6a', '#2447c8', '#6fb0fa', '#eaf4ff', '#ffe0d0'], glow=(.0, .30), rough=.45); pal('gill', ['#8fb8e8', '#cfe0f4', '#ffd3dc'], rough=.4, skin=1.)
pal('sea', ['#1b3fc0', '#122a9a', '#0c1c74', '#0a1660'], glow=.10, rough=.4); pal('foam', ['#2f6cf0', '#8cc8ff', '#eaf6ff', '#ffffff'], glow=(.05, .30), rough=.5); pal('drop', ['#ffffff', '#9ad6ff', '#3a7cf0'], glow=.35, rough=.35); pal('fish', ['#c9dcff', '#ffffff'], silver=1., rough=.35); pal('fishfin', ['#8cc8ff', '#ffffff', '#ffd3c0'], glow=.3, rough=.5)
pal('whisk', ['#1f3fc4', '#6fb0fa', '#eaf4ff', '#ffd3e2', '#ffd2a0'], glow=(.0, .45), rough=.5); pal('rimc', ['#ffffff', '#fff3f0', '#e3e6ff', '#a9bdf6', '#7f95e8'], glow=.10, rough=.8); pal('mistc', ['#ffffff', '#ffeef0', '#dfe6ff', '#b9cbff'], glow=.16, rough=.8)
AIR = Air(K, ('#f4f8ff', '#d6e5ff', '#b3cdfb', '#ffcfd8'), glow=.10)

# ---- body: one swift line, built lying flat; it comes out of the door at the waist and nothing lies behind it
YC = 1.30; X_, UP, FW = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); H = .62; hc = V(0, YC + .020, .74); K.H, K.hc, K.S, K.L = H, hc, YC, 1.
cl = lambda z: V(0, YC + .045 * np.sin(1.9 * (z + .2)) - .02, z)
ZT = [-.62, -.50, -.30, 0, .28, .50, .70, .84]; HH, HW = pch(ZT, [.105, .112, .140, .182, .208, .206, .176, .120]), pch(ZT, [.088, .094, .118, .150, .172, .174, .152, .104])
B('root', None, [0, 0, 0]); B('body1', 'root', cl(.10)); B('body0', 'body1', cl(.38)); B('body2', 'body1', cl(-.16)); B('body3', 'body2', cl(-.40)); B('head', 'body0', cl(.56)); B('jaw', 'head', hc + V(0, -.05, .06) * H)
Sx = np.linspace(-.62, .66, 19); bn_ = lambda z: 'head' if z > .58 else 'body0' if z > .27 else 'body1' if z > -.02 else 'body2' if z > -.30 else 'body3'
for a, e_ in zip(Sx, Sx[1:]): m_ = (a + e_) / 2; b.slab(bn_(m_), cl(a), cl(e_), float(HH(a)), float(HH(e_)), X_, float(HW(m_) / HH(m_)), .05)
K.nline = K.bline = catmull([cl(z) for z in np.linspace(.6, -.6, 12)], 40); K.nk = [cl(.5)]; K.nb = cl(.2); K.tail = [cl(-.6)] * 2; K.sb = ['body0', 'body1', 'body2', 'body3']
# ---- head: long clear brow line, large eye, a small mouth that nearly smiles
e, cc = K._e, K._c; h = K.h; K.nz = .5
e('head', (0, .000, -.14), (.262, .300, .56), .05); e('head', (0, -.020, .200), (.178, .182, .330), .08); e('head', (0, .060, .120), (.190, .165, .330), .07); e('head', (.105, -.060, .080), (.120, .135, .220), .07); e('head', (0, -.040, .410), (.098, .094, .180), .08); e('jaw', (0, -.105, .300), (.105, .062, .240), .07)
def eyepaint(x, y):
    """A drop has just fallen into still water: rings of dawn light run out from the dark middle."""
    S = x.shape; dx, dy = x + .05, y + .02; r = np.hypot(dx, dy) / .95; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 8., 3) - .5).reshape(S)
    q = np.clip((r - .44) / .54, 0, 1); C = ramp(['#fff0c8', '#ffc98a', '#ff9f9a', '#e07ad0', '#6a6cf0', '#2436b8', '#121a66'], q.ravel()).reshape(*S, 3); w_ = (r - .44) / .54 * 3.4 + .10 * st; f_ = w_ - np.floor(w_); C = C * (.80 + .42 * np.sin(PI * f_) ** 1.5)[..., None]; C = mix(C, hexc('#fff6e0'), (.55 * np.exp(-((f_ - .5) / .10) ** 2) * smooth(1., .3, q) * (r > .44))[...])
    C = mix(C, hexc('#0a0c2c'), smooth(.465, .425, r)); C = mix(C, hexc('#0d1240'), smooth(.94, 1.0, r)); E = C * (.32 * smooth(.42, .50, r) * smooth(.96, .7, r) * smooth(.6, -.5, y))[..., None]
    return alive(C, C * .04 + E, x, y, iris=(-.05, -.02, .95), pupil=(.445, .445), calm=.7, glow=.7, top=.68, light=(-.28, .33))
K.eyeball((.225, .034, .170), (.90, .06, .43), 6, .128, 1.34, [(-1.06, -.16), (-.80, .34), (-.36, .64), (.18, .72), (.68, .54), (1.04, .12), (.90, -.38), (.46, -.74), (-.12, -.82), (-.62, -.64), (-.94, -.40)], sink=-.008, hollow=(1.50, 1.40, .66), lift=.38, rim=(.0070, .0125), paint=eyepaint)
b.cap('head', h(.085, .150, .360), h(.195, .172, .190), .012 * H, .022 * H, .08 * H); b.cap('head', h(.195, .172, .190), h(.232, .150, -.010), .022 * H, .012 * H, .08 * H)
K.freeze()

# ---- fins: long rays that stand out over the hem, a web between them that is hollowed by the wind
def fin(n, root, dirs, LEN, nrm, bone, pal_, sc=.03, bend=.0, m=18, mirror=True, rays=.0062, bil=.22, out=.10, sweep_=0., sw=None):
    t = along(m); X = np.linspace(-1, 1, 7); swd = V(0, 0, -1.) if sw is None else V(*sw)
    ray = lambda u, tt, L_: np.asarray(root(u)) + dirs(u) * (tt * L_)[:, None] + nrm(u) * (bend * L_ * tt ** 2)[:, None] + swd * (sweep_ * L_ * tt ** 2.2)[:, None]
    for i in range(n):
        ua, ub = i / n, (i + 1) / n; cw = np.linalg.norm(ray(ub, t, LEN(ub)) - ray(ua, t, LEN(ua)), axis=1); G = np.stack([ray((ua + ub) / 2 + x * .5 / n, t, LEN((ua + ub) / 2 + x * .5 / n) * (1 - sc * (1 - x * x) * 2.2)) + nrm((ua + ub) / 2) * (bil * cw * (1 - x * x) * (.25 + .75 * t))[:, None] for x in X]); K.grid(G, t, X, nrm((ua + ub) / 2), pal_, bone, mirror, True, .0020)
    for i in range(n + 1):
        u = i / n; L_ = float(LEN(u)); k = 1.9 if i == 0 else 1.; q = np.linspace(0, 1 + out * (1 if i else 1.4), 9); K.hard2(list(ray(u, q, L_)), np.interp(q, [0, .2, .6, .95, 1.05], [rays * 1.7, rays * 1.25, rays * .85, rays * .40, rays * .06]) * k, 'ray', bone, mirror=mirror, n=22, seg=6)
    return ray
def spread(a, c, w=None):
    a, c = unit(V(*a)), unit(V(*c)); W_ = np.arccos(np.clip(a @ c, -1, 1)); return lambda u: (a * np.sin((1 - u) * W_) + c * np.sin(u * W_)) / np.sin(W_)
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'body0', V(.150 * q, YC + .060, .36)); B('pf' + s_, 'body2', V(.110 * q, YC - .080, -.10)); B('ear' + s_, 'head', V(.150 * q, YC + .02, .54))
PA, PC = (.82, .56, .16), (.42, -.30, -.90); pn = unit(np.cross(V(*PC), V(*PA))); pn = pn if pn[1] > 0 else -pn
PLEN = pch([0, .08, .24, .45, .70, .88, 1.], [1.62, 1.66, 1.30, .98, .76, .62, .50])
wing = fin(12, lambda u: V(.140 - .02 * u, YC + .085 - .075 * u, .42 - .20 * u), spread(PA, PC), PLEN, lambda u: pn, 'waR', 'sail', bend=.10, sweep_=.30, sw=(0, .10, -1.))
QA, QC = (.86, -.34, -.10), (.34, -.62, -.70); qn = unit(np.cross(V(*QC), V(*QA))); qn = qn if qn[1] > 0 else -qn
fin(8, lambda u: V(.095 - .02 * u, YC - .085 - .020 * u, -.04 - .10 * u), spread(QA, QC), pch([0, .12, .4, .75, 1.], [.86, .84, .60, .40, .30]), lambda u: qn, 'pfR', 'sail2', bend=.08, m=14, rays=.0048, sweep_=.25)
fin(4, lambda u: K.hit(h(0, .085 - .16 * u, -.115 - .03 * u), X_, .4)[0] - X_ * .012, spread((.62, .62, -.72), (.66, -.40, -.78)), pch([0, .3, 1.], [.40, .33, .17]), lambda u: unit(V(-.5, .2, -.8)), 'earR', 'sail2', bend=.10, m=11, rays=.0040, out=.16, sweep_=.25)
top = lambda z: K.hit(cl(z), V(0, 1, 0), .5)[0]; Xn = lambda u: X_   # the crest: a wave that is just about to break
fin(12, lambda u: top(lerp(.70, -.30, u)) - V(0, .012, 0), spread((0, .93, -.10), (0, .42, -.90)), pch([0, .10, .28, .5, .75, 1.], [.16, .40, .60, .44, .27, .16]), Xn, 'body0', 'sail2', m=13, mirror=False, rays=.0044, bil=.10, sweep_=.55)
def horizon_(z): return YC + .020 + .045 * np.sin(1.9 * (z + .2)) - .02 - .035 * smooth(.35, .75, z)
def bodycol(P):
    z = P[:, 2]; v = (P[:, 1] - horizon_(z)) / HH(np.clip(z, -.6, .84)); c = ramp(['#ffc2cf', '#ffe3e2', '#f4f6ff', '#ffffff', '#ffe2b8', '#7f8df6', '#2f55e0', '#1a2f9e', '#121f78'], np.clip((v + .85) / 1.70, 0, 1))
    return mix(c, ramp(['#8cc8ff', '#2a5cf0', '#122a9a'], np.clip((-.18 - z) / .30 + .06 * np.sin(np.arctan2(P[:, 1] - YC, P[:, 0]) * 5), 0, 1)), smooth(-.14, -.32, z + .03 * np.sin(np.arctan2(P[:, 1] - YC, P[:, 0]) * 6)))
# ---- gill covers: three petals, one over the other
for i, (y, z, L_, w) in enumerate(((-.05, -.010, .40, .165), (-.01, .035, .34, .150), (.0, .075, .27, .125))): p, n = K.hit(h(0, y, z), X_, .5); K.hug(p, (0, -.12, -1), n, L_ * H, w * H, 'gill', 'head', 'gill', .001 + .004 * i, .016, .012, m=13, nx=9)
K.lay()
# ---- wind whiskers
for y, sd, L_ in ((-.035, 1, 1.), (-.085, -1, .62)):
    p0, n = K.hit(h(.02, y, .46), unit(V(.9, .1, .3)), .3); bw = f'veilw{1 if sd > 0 else 2}'; [B(bw + q, 'head', p0 * V(m, 1, 1)) for q, m in (('L', -1), ('R', 1))]
    K.hard2([p0 - n * .01, p0 + V(.10, .02 * sd, .06) * L_, p0 + V(.26, .10 * sd, -.06) * L_, p0 + V(.38, .10 * sd, -.32) * L_, p0 + V(.40, -.02, -.62) * L_, p0 + V(.52, .06 * sd, -.92) * L_], [.0085, .0080, .0070, .0055, .0038, .0006], 'whisk', bw + 'R', n=40, seg=7)
# ---- the door: a round of standing water, waves run out from his waist, a splash stands round it, cloud lies on its rim
DC = cl(-.50); RA = unit(V(0, .02, 1.)); RU = unit(UP - RA * (UP @ RA)); RD = .60; B('ringD', 'body3', DC); ea = lambda a: X_ * np.cos(a) + RU * np.sin(a)
def disc(rs, hs, pal_, back, tp=None):
    n_ = 72; a = np.linspace(0, 2 * PI, n_ + 1); G = np.stack([DC + (X_ * np.cos(a)[:, None] + RU * np.sin(a)[:, None]) * (np.asarray(R(a) if callable(R) else R) * np.ones(n_ + 1))[:, None] + RA * (np.asarray(z(a) if callable(z) else z) * np.ones(n_ + 1))[:, None] for R, z in zip(rs, hs)]); v = G.reshape(-1, 3); w = n_ + 1
    f = np.array([t for i in range(len(rs) - 1) for j in range(n_) for t in ([i * w + j, (i + 1) * w + j, i * w + j + 1], [i * w + j + 1, (i + 1) * w + j, (i + 1) * w + j + 1])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q @ RA).sum() * (-1 if back else 1) > 0 else f[:, ::-1]; tt = np.repeat(np.linspace(0, 1, len(rs)) if tp is None else tp, w); K.parts.append(((v, f, np.c_[tt * .9995 + 2 * K.T(pal_), np.zeros(len(v))]), 8, 'ringD', False))
rs = np.linspace(.09, RD, 15); wv = lambda R: .020 * np.cos((R - .20) * 2 * PI / .125) * smooth(.12, .24, R) * smooth(RD, RD * .72, R); disc(rs, [wv(R) + .006 for R in rs], 'sea', False); disc(rs, [wv(R) - .006 for R in rs], 'sea', True)
lob = lambda a, k=1.: (.5 + .5 * np.cos(9 * a + .8 * np.sin(2 * a))) ** 1.6 * (.75 + .25 * np.cos(4 * a + 1)) * k   # the splash: a crown of water with nine tongues
sp = [(.128, .0), (.140, .030), (.158, .062), (.182, .092), (.212, .118)]
for sg, bk in ((.0025, True), (-.0025, False)): disc([(lambda a, R=R, q=q: R + sg + .030 * lob(a) * q) for (R, _), q in zip(sp, np.linspace(0, 1, 5) ** 1.4)], [(lambda a, z=z, q=q: z * (.55 + .75 * lob(a) * q)) for (_, z), q in zip(sp, np.linspace(0, 1, 5))], 'foam', bk)
for i in range(12):   # the rim: cushions of cloud, fat below, thin above
    a = 2 * PI * (i + .3) / 12; k = lerp(1., .60, .5 + .5 * np.sin(a)); tg = -X_ * np.sin(a) + RU * np.cos(a); AIR.cloud(DC + ea(a) * (RD - .05 * k), tg if np.cross(RA, tg) @ ea(a) > 0 else -tg, RA, .52 * k, .22 * k, 'ringD', 'rimc', seed=20 + i, nu=24, nv=15, mirror=False, thick=.75, e0=.03, rim=.20, foot=.12, light=(.2, .8, .5))
# ---- the shoal: silver water fish leap out of the door, over its rim, and dive in again from behind
def little(o, d, u, L_, bone):
    d, u = unit(V(*d)), unit(V(*u)); q = unit(np.cross(u, d)); K.hard2([o + d * L_ * (k - .5) + u * L_ * .10 * np.sin(PI * k) for k in (0, .2, .5, .8, 1.)], np.array([.006, .075, .105, .062, .012]) * L_, 'fish', bone, mirror=False, n=14, seg=10, up=tuple(q), flat=1.)
    tl = o - d * L_ * .5
    for w_, l_, k in ((u, .30, 1.), (-u, .34, 1.)): K.tri([tl + d * L_ * .05, tl - d * l_ * L_ + w_ * .20 * L_, tl - d * l_ * .45 * L_], (0, 1, .5), (0, 1, 0), q, 'fishfin', bone, False, True)
    for w_ in (q, -q): K.tri([o + d * L_ * .18 + w_ * .05 * L_, o - d * L_ * .22 + w_ * .46 * L_ + u * .20 * L_, o - d * .02 * L_ + w_ * .06 * L_], (0, 1, .4), (0, 1, 0), u, 'fishfin', bone, False, True)
for ang, RR_, cnt, nm, st in ((-.72, .46, 7, 'ringS1', .2), (2.05, .34, 5, 'ringS2', .6)):
    er = ea(ang); o = DC + er * RD * .98; B(nm, 'body3', o)
    for i in range(cnt): a = st + 2 * PI * i / cnt; rd = RA * np.sin(a) - er * np.cos(a); tg = RA * np.cos(a) + er * np.sin(a); little(o + rd * RR_ * (1 + .06 * (-1) ** i), tg, rd, (.215 if RR_ > .4 else .165) * (1 - .14 * (i % 3)), nm)
# ---- drops that fall upward, and what becomes of them
WU = unit(UP * .72 + RA * .69); rg = np.random.default_rng(5)
for j, (a, L_) in enumerate(((1.15, .78), (2.35, .62), (.35, .50))):
    o = DC + ea(a) * RD * .55 + RA * .03; bn = AIR.bone(f'veilD{j}', 'body3', o); sd = unit(np.cross(WU, RA + V(.1, 0, 0)))
    for i in range(6): q = (i + .5) / 6; AIR.bead(o + WU * L_ * q ** 1.15 + sd * .035 * np.sin(q * 9 + j) + rg.normal(size=3) * .010, .019 * (1 - .55 * q) * rg.uniform(.8, 1.2), 'drop', bn, stretch=1.35, d=WU, n=7)
    AIR.cloud(o + WU * (L_ + .05) - sd * .02, sd, RA + UP * .2, .24 * L_ / .7, .11 * L_ / .7, bn, 'mistc', seed=40 + j, nu=22, nv=14, mirror=False, rim=.24)
# ---- wind: every long sail leaves a broad trail that lies down behind him in one slow turn
tip = wing(.05, np.array([.92]), float(PLEN(.05)))[0]; P_ = catmull([tip, tip + V(.05, -.02, -.34), tip + V(-.04, -.12, -.72), tip + V(-.22, -.10, -1.08), tip + V(-.34, .06, -1.36), tip + V(-.24, .20, -1.52)], 90)
[AIR.bone('veilT' + q, 'wa' + q, tip * V(m, 1, 1)) for q, m in (('R', 1), ('L', -1))]; tw = np.linspace(0, 1.9, 90); AIR.band(P_, X_ * np.cos(tw)[:, None] + UP * np.sin(tw)[:, None], np.array([.04, .12, .18, .20, .17, .10, .03]), 'veilTR', e0=.04, e1=.24, edge=.45, streaks=3., ends=(.10, .34), nx=11, m=56, mirror=True)
# ---- skin: sea above, pearl below, and between both the line where the sun will come up
def paint(A, N, q, P): return np.ones(len(A)), bodycol(A), 0.
def dawn(A, N, q, P): z = A[:, 2]; v = (A[:, 1] - horizon_(z)) / HH(np.clip(z, -.6, .84)); w = smooth(-.16, .02, z) * smooth(.62, .40, z); return np.exp(-((v - .02) / .075) ** 2) * w, mix(hexc('#ffb36a'), hexc('#fff0cc'), np.exp(-((v - .02) / .035) ** 2)), .75 * w
CH = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]
def stroke(pts, w0, w1, col, glow=0., fade=.85):
    T_ = cKDTree(catmull([V(*p) for p in pts], 300))
    def fn(A, N, q, P): d, j = T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); t = j / 299.; w = w0 * np.sin(PI * np.clip(t, 0, 1) ** .8) ** .8 + w1; return smooth(1.15, .85, d / w) * smooth(1.0, fade, t), col, glow
    return fn
MOUTH = stroke(CH((-.078, .560), (-.086, .470), (-.092, .380), (-.084, .290), (-.066, .235)), .0055, .0030, '#0f1758'); MASK = stroke(CH((.066, .470), (.072, .360), (.080, .200), (.086, .020), (.070, -.150), (.040, -.300)), .078, .006, '#101c74'); CHEEK = K.m_head('#ff9fb8', (.235, -.085, .060), (.10, .055, .090), .9)
FRECK = K.m_dots('#ffe9c8', CH((-.030, .330), (-.052, .290), (-.078, .245), (-.040, -.140), (-.075, -.175), (-.115, -.200)), np.array([.0060, .0090, .0070, .0075, .0100, .0080]), head=True, glow=.6)
K.coat('#1a2f9e', '#2f55e0', '#ffffff', 'scales', .036, marks=[paint, dawn, MASK, CHEEK, MOUTH, FRECK, K.m_lid('#0a1040', .003, .010, .45)], tone=.10, gap=.20, under=lambda A, N: np.zeros(len(A)))
K.shade = (.62, .68, .98)
# ---- pose: out of the door, up into the air, banked, four sails open
K.lift = .22; K.pose = dict(body1=[-.62, .0, -.10], body0=[-.04, .05, 0], head=[.26, .14, .05], waR=[0, -.05, .10], waL=[0, .05, -.10]); K.alive = .05
from wonder import wonder
wonder(K, sky='sea', window=['sea'], ends=[('sail', .80), ('sail2', .82), ('whisk', .55), AIR.fade], into='mist', flow=['whisk'], trace='ripples', colors=['#0b1c74', '#2f7af0', '#c8f2ff'], power=tuple(DC + RA * .20), reach=.40)
K.save(tris=40000)
