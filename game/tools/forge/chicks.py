"""chicks.py: young birds. Everything a chick or a half-grown bird needs, so that the file of a young one stays short (artist: sky, free for all classes).

In the young file:
    import os; os.environ['STAGE'] = '1'                      # 1 or 2, before the import
    import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    from chicks import *
    K = Bird('sky_01_s1'); b, B, pal, AIR = start(K, glow)
    ... body with b.ell / b.cap / b.chain, head with K._e / K._c ...
    K.eyeball(at, d, tilt, z, k, lid, paint=iris([...]))       # a living eye in a real socket
    legs(K, joints, radii, toes)                               # joints to feet, claws
    K.freeze(); bill(K, top, low, widths, ...)                 # horn, upper and lower half close
    down(K, keep, length, gap, pal, bone)                      # broad soft tufts, lies along the body
    scarf(K, AIR, centre, normal, radius, r, bone, pal)        # a ring of cloud
Free feathers: K.quill, K.curl; feathers on the body: K.hug ... K.lay(). See skywind.py for wind and cloud."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plans import *
from skywind import Air
from eyes import alive
from fairykit import borrow, pelt, gleam
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians
PROF = {k: pch(*v) for k, v in dict(
    prim=([0, .08, .30, .55, .80, .94, .985, 1], [.30, .62, .98, 1., .74, .42, .22, .02]),
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    petal=([0, .15, .45, .72, .90, .97, 1], [.40, .74, 1., .98, .66, .34, .03]),
    drop=([0, .15, .40, .66, .88, 1], [.30, .66, 1., .82, .34, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    tail=([0, .12, .50, .80, .93, .98, 1], [.32, .52, .86, 1., .74, .40, .04]),
    plume=([0, .06, .30, .60, .82, .94, 1], [.24, .40, .72, 1., .84, .42, .02])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]

class Bird(Beast):
    """Feathers as fine sheets: free ones for wing and tail, hugging ones that lie on the body. And a real eyeball in a socket."""
    hugs = []
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None, deep=None):
        """at: point on the head, d: where the eye looks, z: half width of the opening, k: ball radius / z, lid: outline of the opening, all in head units."""
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 30)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1))
        if deep: y0, y1 = L[:, 1].min(), L[:, 1].max(); b.cut('head', o + v * (y0 + y1) / 2 * z + d * .20 * z, np.array([1.10, 1.10 * (y1 - y0) / 2, 1.45]) * z * deep, .006 * H, np.stack([u, v, d], 1))   # deep=1.: the socket is as wide as the drawn opening all the way down to the ball. Without it skin can cover the rim of the eye: python eyeopen.py ID measures that
        b.ell('head', c0, [R - .003] * 3, .012 * H)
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
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.6)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('vane'): k = np.floor((t - x * .26) * p['vane']); q = np.sin(k * 12.9898 + 4.1) * 43758.5453; q = q - np.floor(q); c = c * (1 + .16 * (q - .5))[:, None]
        if p.get('edgec'): c = mix(c, hexc(p['edgec']), np.clip(smooth(.35, .95, x) * .85 + smooth(.72, 1., t) * .8, 0, 1) * smooth(.15, .45, t))   # the colour that shifts when light turns
        if p.get('sheen'): q_ = noise3(P, 5., 2) - .5; k_ = np.clip(smooth(.30, .98, x) * .80 + smooth(.62, .98, t) * .9, 0, 1) * smooth(.12, .45, t); c = mix(c, ramp(['#7a4be0', '#4a55d8', '#159a8c', '#2fc48a'], np.clip(.5 + .55 * N[:, 1] + .9 * q_ + .25 * N[:, 2], 0, 1)), k_ * p['sheen'])   # night feathers: violet from one side, green from the other
        if p.get('tip'): c = mix(c, hexc(p['tip'][0]), smooth(p['tip'][1], p['tip'][1] + .04, t + .06 * x * x))
        if p.get('bars'):
            col, at, wd = p['bars']
            for a in at: c = mix(c, hexc(col), smooth(wd, wd * .55, np.abs(t - a - .035 * (1 - x))) * .55)
        if p.get('beamrib'): c = mix(c, hexc(p['beamrib']), np.exp(-(x / .34) ** 2) * smooth(1., .55, t) * .72)   # a soft heart of light, no drawn rib
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        if p['rim'] and p.get('lead'): r_ = np.maximum(smooth(.60, .74, x) * smooth(.20, .45, t), smooth(.80, .88, t + .08 * x * x)); c = mix(c, hexc(p['rim']), r_ * p['lead']); e = e * (1 - r_ * p['lead'])[:, None]
        if p.get('horn'):   # horn: fine fibres along the bill and thin layers from the root, matt, the palette gives the colours
            f1 = noise3(P * V(150., 150., 16.), 1., 3) - .5; f2 = noise3(P * V(420., 420., 30.), 1., 2) - .5; c = c * (1 + p['horn'] * (.26 * f1 + .16 * f2))[:, None]; h = h + .0008 * f1; r = np.full(len(P), .66)
        if p.get('fluff'): n_ = noise3(P, 9., 2) - .5; c = c * (1 + .16 * n_)[:, None]; e = e + c * (p['fluff'] * smooth(.45, 1., t))[:, None]   # light caught in the tips of the down
        return c, h, r, e
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.003):
        a, m = G.shape[:2]; du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); nn = unit3(np.cross(dv, du)); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(X) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * nn.reshape(-1, 3)[f].mean(1)).sum() > 0 else f[:, ::-1]   # face by face: on a closed shape both plain sums are about zero and the side out was chance
        sv, xv = np.tile(S, a), np.repeat(np.abs(X), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., camber=.12, twist=0., lead=1., trail=1., mirror=True, back=True, m=12, nx=5, th=.003):
        """A free feather. bend: tip towards n, side: sideways sweep, twist: one edge up like a louvre, lead / trail: width of the two halves."""
        t = along(m); X = np.linspace(-1, 1, nx); d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); n = N_.mean(0); Q = np.cross(T, N_); W = PROF[prof](t) * w
        G = np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]); s.grid(G, t, X, n, pal, bone, mirror, back, th)
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=5):
        """A feather that lies on the body and only lifts at its tip. Laid down all together in lay()."""
        t = along(m); X = np.linspace(-1, 1, nx); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n)
        W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in X]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .014 * (1 - smooth(0, .30, t)) for x in X]); s.hugs.append((G, O, t, X, pal, bone, mirror, s.base))
    def curl(s, p, a0, turn, L_, w, pal, bone, e1, e2, lean=0., pw=1.5, prof='plume', camber=.3, mirror=True, m=14, nx=3, th=.0025):
        """A plume that starts at angle a0 (degrees, from e2 towards e1) and turns further and further over as it gets thinner."""
        t = along(m); q = np.linspace(0, 1, 121); an = rad(a0 + turn * q ** pw); e3 = unit(np.cross(e1, e2)); dv = e1 * np.sin(an)[:, None] + e2 * np.cos(an)[:, None]; P = np.asarray(p, float) + (np.cumsum(dv, 0) - dv[0]) * L_ / 120 + e3 * (lean * L_ * q ** 1.4)[:, None]; C = np.stack([np.interp(t, q, P[:, k]) for k in range(3)], 1)
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(e3 - T * (T @ e3)[:, None]); Q = np.cross(T, N_); W = PROF[prof](t) * w; X = np.linspace(-1, 1, nx); s.grid(np.stack([C + Q * (W * x)[:, None] + N_ * (camber * W * (.5 - x * x))[:, None] for x in X]), t, X, N_.mean(0), pal, bone, mirror, True, th)
    def loft(s, top, low, wid, pal, bone, n=26, seg=22, ridge=.30):
        """Beak half between an upper and a lower outline (y, z in head units). The section is an egg with a keel on top."""
        t = np.linspace(0, 1, n); A_, B_ = [catmull([(0, *q) for q in c], n) for c in (top, low)]; w = pch(np.linspace(0, 1, len(wid)), wid)(t); a = np.arange(seg) / seg * 2 * PI; c, sn = np.cos(a), np.sin(a); M_, U = (A_ + B_) / 2, (A_ - B_) / 2; vv = (c + 1) / 2 if ridge > 0 else (1 - c) / 2; wx = np.sign(sn) * np.clip(1 - vv ** (1.9 - ridge), 0, 1) ** .72 * np.clip(vv / .10, 0, 1) ** .5
        v = s.hc + s.H * (M_[:, None] + U[:, None] * c[None, :, None] + V(1, 0, 0) * (w[:, None] * wx[None])[..., None]); v = np.vstack([v.reshape(-1, 3), s.hc + s.H * M_[0], s.hc + s.H * M_[-1]]); f = []
        for i in range(n - 1):
            for j in range(seg): k = (j + 1) % seg; f += [[i * seg + j, i * seg + k, (i + 1) * seg + j], [i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]
        f += [[n * seg, (k + 1) % seg, k] for k in range(seg)] + [[n * seg + 1, (n - 1) * seg + k, (n - 1) * seg + (k + 1) % seg] for k in range(seg)]; f = np.array(f); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]
        s.parts.append(((v, f, np.c_[np.r_[np.repeat(t, seg), 0, 1] * .9995 + 2 * s.T(pal), np.zeros(len(v))]), 8, bone, False))
    def lay(s):
        for A in {id(g[-1]): g[-1] for g in s.hugs}.values():
            H_ = [g for g in s.hugs if g[-1] is A]; P = np.concatenate([g[0].reshape(-1, 3) for g in H_]); O = np.concatenate([g[1].ravel() for g in H_]); i = 0
            for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
            P = P + grads(A, P, .006) * O[:, None]
            for G, _, t, X, pal, bone, mir, _ in H_: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; nn = grads(A, g[len(X) // 2, len(t) // 2][None])[0]; s.grid(g, t, X, nn, pal, bone, mir, False, 0.)
        s.hugs = []

def start(K, wind=('#ffffff', '#ffffff', '#eef4ff', '#dfe9ff'), glow=.22):
    def pal(n, c, bars=None, under=0., tip=None, vane=0, edgec=None, lead=0., horn=0, sheen=0., beamrib=None, fluff=0., **k): K.pal(n, c, **k); K.pals[n].update(fluff=fluff, horn=horn, sheen=sheen, beamrib=beamrib, bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead)
    return K.b, K.b.bone, pal, Air(K, wind, glow=glow)

def iris(cols, rim='#120a14', dark='#08060e', pupil=.44, ring=None, radial=False, calm=.75, top=.50, light=(-.28, .28), glow=.65, size=.97, window=None):
    """A young eye: big pupil, soft light. cols from low in the eye to high (radial: from the pupil outward). ring: colour of a thin bright ring round the pupil. window=.6: a small soft window of light in place of the hard white one."""
    def paint(x, y):
        S = x.shape; dx, dy = x + .05, y + .03; r = np.hypot(dx, dy) / size; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S) + .5 * (noise3(un + 5, 26., 2) - .5).reshape(S)
        q = np.clip((r - pupil) / (1 - pupil), 0, 1) if radial else np.clip((dy + .92) / 1.62, 0, 1); C = ramp(cols, np.clip(q.ravel() + .08 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .6 * st * smooth(pupil, pupil + .14, r))[..., None]
        if ring: C = mix(C, hexc(ring), np.exp(-((r - pupil - .07) / .05) ** 2) * .7)
        C = mix(C, hexc(dark), smooth(pupil + .02, pupil - .02, r)); C = mix(C, hexc(rim), smooth(.88, .99, r)); E = C * (.30 * smooth(.4, -.5, dy) * smooth(pupil, pupil + .08, r) * smooth(.95, .82, r))[..., None]
        c, e = alive(C, C * .04 + E, x, y, iris=(-.05, -.03, size), pupil=(pupil, pupil), calm=calm, glow=glow, top=top, light=light, **({} if window is None else dict(glint=0.)))
        return (c, e) if window is None else gleam(c, e, x, y, at=(light[0], light[1] - .02), size=(.105, .135), k=window)
    return paint

def legs(K, J, R, toes, par='hips', claw='claw', foot=.030, thigh=None, base=0., hang=0.):
    """base: height of the sole (a hovering one: just under the ankle), hang: how far the toes droop, 0 flat to 1 straight down. J: hip, knee, heel, ankle on the right side (x > 0); R: radii at these four. toes: (angle, length, radius). Bones ba, bb, bc, bd as every bird has them. Claws come after K.freeze() by calling the function that is returned."""
    b, B = K.b, K.b.bone; J = [np.asarray(p, float) for p in J]
    for q, s_ in ((-1, 'L'), (1, 'R')):
        p_ = par
        for nm_, p in zip(('ba', 'bb', 'bc', 'bd'), J): p_ = B(nm_ + s_, p_, p * V(q, 1, 1))
    if thigh: b.ell('baR', *thigh)
    for bn, i in (('baR', 0), ('bbR', 1), ('bcR', 2)): b.cap(bn, J[i], J[i + 1], R[i], R[i + 1], R[i + 1] * .7)
    b.ell('bcR', J[2], [R[2] * 1.22] * 3, R[2] * .6); b.ell('bdR', J[3] + V(0, -.004, .004), [foot, foot * .86, foot * 1.1], foot * .5); CL = []
    for a, l, r in toes:
        d = unit(V(np.sin(rad(a)) * (1 - hang), -hang, np.cos(rad(a)) * (1 - hang))); g = lambda t, y: V(J[3][0], y + base, J[3][2]) + d * l * t; G = [g(.06, r * 2.0), g(.42, r * 1.75), g(.76, r * 1.2), g(1., r * 1.0)]
        for i in range(3): b.cap('bdR', G[i], G[i + 1], r * (1.10 - .10 * i), r * (1.02 - .12 * i), r * .6)
        CL.append((G[3], d, r))
    def claws(k=1.): [K.hard2([p - d * r * .7, p + d * r * 1.1 * k + V(0, r * .30, 0), p + d * r * 2.1 * k - V(0, r * .10, 0), p + d * r * 2.7 * k - V(0, r * .85, 0)], [r * .74, r * .64, r * .40, r * .05], claw, 'bdR', n=12, seg=8, up=(0, 1, 0)) for p, d, r in CL]
    return claws

def down(K, keep, length, gap, pal, bone, lo, hi, width=.52, lift=.30, sway=.20, flow=None, m=4, seed=5, name='down', n0=60000):
    """Down as broad soft tufts. keep, length, gap, pal, bone: values or functions of (P, N), see fairykit.pelt. flow: where the tufts point (default: back and down)."""
    fl = flow or (lambda P, N: np.tile(V(0, -.75, -.65), (len(P), 1))); f = lambda v: v if callable(v) else (lambda P, N: np.full(len(P), v))
    return pelt(K, lo, hi, keep, fl, length, gap, f(bone), f(pal), lift=lift, width=width, sag=.06, m=m, seed=seed, sway=sway, name=name, n0=n0)

def scarf(K, AIR, o, nrm, R, r, bone, pal, n=26, seed=3, mirror=False, flat=1., thick=(1., 1.), tilt_y=0., **k):
    """A ring of cloud round the neck: soft puffs, each turned outwards. o: middle, nrm: axis of the ring, R: its radius, r: size of a puff, thick: size at the front and at the back."""
    g = np.random.default_rng(seed); o = V(*o); ax = unit(V(*nrm)); e2 = unit(V(0, 0, 1) - ax * ax[2]); e1 = np.cross(ax, e2); sec = {}
    for i in range(n):
        a = 2 * PI * (i + g.uniform(-.25, .25)) / n; d = e1 * np.sin(a) + e2 * np.cos(a); z = lerp(thick[1], thick[0], .5 + .5 * np.cos(a)); sec.setdefault(int(round(a / (PI / 3))) % 6, []).append((o + d * R * g.uniform(.94, 1.10) + ax * r * z * ((-.34, .30)[i % 2] + g.uniform(-.12, .12)), r * z * g.uniform(.82, 1.18)))
    for q, sp in sec.items(): a = q * PI / 3; AIR.bank(sp, e1 * np.sin(a) + e2 * np.cos(a) + ax * .25, bone, pal, seed=seed + q, mirror=mirror, **{**dict(m=11, deep=.62, e0=.10, own=.26, dark=-.10), **k})
