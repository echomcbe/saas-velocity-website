"""SKY 3. CRANIGAMI, the letter that folded itself into a crane and came alive.
Power: the folds under its wings, a broad stream of wind pours out of them, runs once round the body and carries the flock of paper cranes, The Other Nine Hundred.

One idea: a letter to the morning. The heart of it is white, folded paper with a lamp burning inside; towards its edges the paper turns into the sky it has to cross, dawn rose, then day, then night, and there the edges come loose and fly on as little cranes.
Real animal, still readable at once: a crane, by the long neck in an S, the long bill, the thin legs and the dance on one of them. Everything else is invented: life started at the head and is still on its way down, so the head and throat have feathers, the breast is already half fold, the back, the thighs and the wings are pure paper.
Habitat in the design: cranes cross the highest mountains, so its wings hold the whole sky from sunrise to stars; the wind it rides trails behind it as four long ribbons, letter on one side and sky on the other.
Its story in its body: the lines nobody could deliver still run through breast and wings. They are ink where the paper is white and light where it is night. It stops at every lit window, and it carries that light in its own seams.
Its ring: the wind itself. It comes out from under the wing, sweeps once round the crane, and in it fly the letters that folded themselves: tiny at the wing, larger the further they have come.
What cannot be: a small real sun hangs over its forehead where a crane has its red crown, held by a crest of folded petals.
Motif: the kite fold. Big in the wings, medium in crest, breast and thighs, small in the flock.
Colour: white with dawn rose at the heart, blue to night indigo at the edges, one red sun. Light sits in the sun, the seams and the ink, nowhere else."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from skywind import Air
GLOW = '#8cc6f2'
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians
PROF = {k: pch(*v) for k, v in dict(
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    petal=([0, .15, .45, .72, .90, .97, 1], [.40, .74, 1., .98, .66, .34, .03]),
    drop=([0, .15, .40, .66, .88, 1], [.30, .66, 1., .82, .34, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    ribbon=([0, .10, .35, .70, .90, 1], [.30, .62, 1., .80, .40, .01])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]
SKYB, INK, RED, WHITE = '#8cc6f2', '#17181c', '#d8263a', '#ffffff'

class Plume(Beast):
    """Feathers as fine sheets: free ones for wing and tail, hugging ones that lie on the body. And a real eyeball in a socket."""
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
        if p.get('vane'): k = np.floor((t - x * .26) * p['vane']); q = np.sin(k * 12.9898 + 4.1) * 43758.5453; q = q - np.floor(q); c = c * (1 + .16 * (q - .5))[:, None]
        if p.get('edgec'): c = mix(c, hexc(p['edgec']), np.clip(smooth(.35, .95, x) * .85 + smooth(.72, 1., t) * .8, 0, 1) * smooth(.15, .45, t))   # the colour that shifts when light turns
        if p.get('tip'): c = mix(c, hexc(p['tip'][0]), smooth(p['tip'][1], p['tip'][1] + .04, t + .06 * x * x))
        if p.get('bars'):
            col, at, wd = p['bars']
            for a in at: c = mix(c, hexc(col), smooth(wd, wd * .55, np.abs(t - a - .035 * (1 - x))) * .55)
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        if p.get('fold'):  # paper: hairline creases on both folds, a tip dipped in ink, one fine rule above it
            k0, rule = p['fold']; c = c * (1 - .16 * np.exp(-((1 - x) / .10) ** 2))[:, None]; c = mix(c, hexc('#ffffff'), .5 * np.exp(-(x / .05) ** 2)); z_ = t + .030 * x
            for a, w in ((.30, .0035), (.335, .0020)): c = mix(c, hexc(SKYB), .55 * smooth(w * 1.6, w * .5, np.abs(t + .050 * x - a)))
            if rule: c = mix(c, hexc(rule), smooth(.0075, .0035, np.abs(z_ - k0 + .038)))
            ink = smooth(k0 - .003, k0 + .003, z_); c = mix(c, mix(hexc('#23262e'), hexc('#0c0d11'), smooth(k0, 1., t)) * (1 + .5 * np.exp(-(x / .06) ** 2))[:, None], ink); h = h * (1 - ink)
        if p.get('nostril'): q = s.hp(P); a_ = np.hypot((q[:, 2] - .262) / .026, (q[:, 1] - .006) / .0045); c = mix(c, hexc('#1b1a17'), smooth(1.2, .7, a_) * (np.abs(q[:, 0]) > .008) * p['nostril'])
        if p['rim'] and p.get('lead'): r_ = np.maximum(smooth(.60, .74, x) * smooth(.20, .45, t), smooth(.80, .88, t + .08 * x * x)); c = mix(c, hexc(p['rim']), r_ * p['lead']); e = e * (1 - r_ * p['lead'])[:, None]
        return c, h, r, e
    def _skin(s, P, N):
        hd = (np.linalg.norm(P - s.hc, axis=1) < .30) | (P[:, 1] > 1.52) | (P[:, 1] < .95); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        fc = np.linalg.norm(P - s.hc, axis=1) < .27
        for m, tex in ((fc, 'plain'), (hd & ~fc, 'fur'), (~hd & ~fc, 'feather')):   # the face is bare folded paper
            if m.any(): s.coatf['tex'] = tex; [o.__setitem__(m, q) for o, q in zip(out, super()._skin(P[m], N[m]))]
        return tuple(out)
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
    def curl(s, p, a0, turn, L_, w, pal, bone, e1, e2, lean=0., pw=1.5, prof='drop', camber=.3, mirror=True, m=14, nx=3, th=.0025):
        """A tongue that starts at angle a0 (degrees, from e2 towards e1) and turns over as it gets thinner."""
        t = along(m); q = np.linspace(0, 1, 121); an = rad(a0 + turn * q ** pw); e3 = unit(np.cross(e1, e2)); dv = e1 * np.sin(an)[:, None] + e2 * np.cos(an)[:, None]; P = np.asarray(p, float) + (np.cumsum(dv, 0) - dv[0]) * L_ / 120 + e3 * (lean * L_ * q ** 1.4)[:, None]; C = np.stack([np.interp(t, q, P[:, k]) for k in range(3)], 1)
        T = unit3(np.gradient(C, axis=0)); Q = np.tile(e3, (len(T), 1)); N_ = np.cross(Q, T); W = PROF[prof](t) * w; X = np.linspace(-1, 1, nx); s.grid(np.stack([C + Q * (W * x)[:, None] + N_ * (camber * W * (.5 - x * x))[:, None] for x in X]), t, X, N_.mean(0), pal, bone, mirror, True, th)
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
X_ = V(1, 0, 0)
WHITE, ROSE, DAY, NIGHT, SUN = '#fbf9ff', '#ffd2cc', '#7fb0f6', '#232a86', '#ff4a32'
SKY = [WHITE, '#fff2ee', '#ffcfc8', '#e6b0e4', '#a08cf2', '#5566dc', '#2f36a6', '#1a1c62']
def pal(n, c, bars=None, under=0., tip=None, vane=0, edgec=None, lead=0., fold=None, nostril=0., art=None, **k): K.pal(n, c, **k); K.pals[n].update(bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead, fold=None, nostril=nostril, art=art)

# ---- the writing: strokes that look like a hand in a hurry, seen from too far away to read. Loops and long flying ends, no letters of any script
INKPX = 420.
def writing(rows=16, length=5., seed=3):
    from PIL import ImageDraw
    rg = np.random.default_rng(seed); Hh = int(.12 * INKPX); im = Image.new('L', (int(length * INKPX) * 2, Hh * rows * 2), 0); d = ImageDraw.Draw(im)
    for r in range(rows):
        x = rg.uniform(0, .15)
        while x < length:
            n = rg.integers(3, 8); w = n * rg.uniform(.034, .046); q = np.linspace(0, 1, 60 * n); ph = q * n * 2 * PI; amp = np.interp(q * n, np.arange(n + 1), rg.uniform(.35, 1., n + 1)); tall = np.interp(q * n, np.arange(n + 1), rg.choice([1., 1., 1., 1.9], n + 1))
            X = x + q * w + .0125 * amp * np.sin(ph); Y = .062 - .0135 * amp * tall * np.cos(ph) * np.where(np.cos(ph) > 0, 1.25, .85); e = np.linspace(0, 1, 40); X = np.r_[X, X[-1] + e * .06]; Y = np.r_[Y, Y[-1] - .020 * np.sin(e * 2.6)]
            wd = .0072 * (.70 + .45 * np.abs(np.sin(np.arange(len(X)) * .065))) * np.minimum(1, np.minimum(np.arange(len(X)), np.arange(len(X))[::-1]) / 18. + .25)
            for a, c, k in zip(X, Y, wd): R_ = k * INKPX; u, v = a * INKPX * 2, (c * INKPX + r * Hh) * 2; d.ellipse([u - R_, v - R_, u + R_, v + R_], fill=255)
            x += w + .06 + rg.uniform(.035, .075)
    return np.asarray(im.resize((im.width // 2, im.height // 2), Image.LANCZOS), np.float32) / 255., rows, length
WR, WROWS, WLEN = writing()
def ink(u, v, sp=.115):
    """How much ink lies at u metres along and v metres across the lines (sp: distance of the lines)."""
    r = np.floor(v / sp); fx = (v / sp - r) * .12 * INKPX; r = r.astype(int) % WROWS; yy = np.clip(r * int(.12 * INKPX) + fx, 0, WR.shape[0] - 1.01); xx = (np.mod(u + r * 1.37, WLEN) * INKPX).clip(0, WR.shape[1] - 1.01); a, c = yy.astype(int), xx.astype(int); fy, fx = yy - a, xx - c
    return WR[a, c] * (1 - fy) * (1 - fx) + WR[a + 1, c] * fy * (1 - fx) + WR[a, c + 1] * (1 - fy) * fx + WR[a + 1, c + 1] * fy * fx
def inked(c, e, a, night):
    """Ink on white paper, light on the night side."""
    c = mix(c, mix(hexc('#39409a'), hexc('#d9f1ff'), smooth(.35, .75, night)), a * lerp(.62, 1., smooth(.3, .7, night))); return c, e + hexc('#8fd4ff') * (a * smooth(.40, .85, night) * .85)[:, None]
class Letter(Plume):
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob); art = p.get('art')
        if art == 'sky':   # the wings: one sheet of sky, painted across all the folds
            Q = np.c_[np.abs(P[:, 0]), P[:, 1:]] - WC; R_ = np.linalg.norm(Q, axis=1); an = np.arctan2(Q[:, 1], Q[:, 0]); q = np.clip((R_ - p.get('r0', .10)) / 1.22 + .035 * np.sin(an * 5 + 1.) + .05 * (noise3(P, 3.2, 3) - .5), 0, 1); c = ramp(SKY, q)
            a = ink(an * np.maximum(R_, .3) + 3., R_ - .02) * smooth(.16, .22, R_) * smooth(1.30, 1.18, R_); c, e = inked(c, e, a, q); st = P * 34.; k = np.floor(st); g = np.abs(np.sin(k @ V(12.9898, 78.233, 37.719)) * 43758.5453) % 1; d = np.linalg.norm(st - k - .5, axis=1); m = (g > .93) * smooth(.24, .10, d) * smooth(.66, .82, q) * (1 - a); c = mix(c, hexc('#eaf6ff'), m); e = e + hexc('#cfe8ff') * (m * .7)[:, None]
            c = mix(c, hexc('#ffffff'), .55 * smooth(.90, .985, x) * (1 - .5 * q)); c = c * (1 - .22 * np.exp(-(x / .05) ** 2))[:, None]
        if art == 'body':
            d, j = DT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]] * V(0, 1, 1), workers=-1); u = DS[j]; q = np.interp(u, [0, .12, .30, .48, .62], [.86, .66, .38, .17, .04]) + .03 * (noise3(P, 5., 2) - .5); c = ramp(SKY, np.clip(q, 0, 1)); fr = np.cross(X_, DTn[j]); D = P - DL[j]; an = np.arctan2(np.abs(D[:, 0]), (D * fr).sum(1)); rr = np.linalg.norm(D, axis=1)
            a = ink(u * BLEN * 1. + 1., an * np.maximum(rr, .10) + .03, .092) * smooth(.70, .58, u) * smooth(.60, .85, rr / .16); c, e = inked(c, e, a, q)
            lm = smooth(.16, .40, u) * p.get('lamp', 1.); c = mix(c, hexc('#ffd6cc'), .40 * smooth(.62, 1., x) * lm); e = e + hexc('#ffb090') * ((.06 + .13 * smooth(.45, 1., x) ** 2) * lm)[:, None]
        if art == 'neck': d, j = NT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]] * V(0, 1, 1), workers=-1); D = P - nl[j]; an = np.arctan2(np.abs(D[:, 0]), (D * NF[j]).sum(1)); u = j / 79.; w = np.linalg.norm(D, axis=1); c = mix(c, hexc('#ffd2cc'), .45 * smooth(1.5, 2.7, an))
        if art == 'ribbon': a = ink(t * p['len'] + 2., x * .1149, .115) * smooth(.94, .80, t) * p['sg']; q = np.clip(t * 1.02 + (.12 if p['sg'] < 1 else 0), 0, 1); c = ramp(SKY, q); c, e = inked(c, e, a, q); c = mix(c, hexc('#ffffff'), .6 * smooth(.42, .47, np.abs(x - .5)))
        if art == 'sun':   # granules of light, hotter in the middle of the face it turns to you
            g = noise3(P, 40., 3) - .5; k = .5 + .5 * (np.abs(N[:, 0]) * .50 + N[:, 1] * .12 + N[:, 2] * .86); c = ramp(['#c81a2a', '#f03028', '#ff4a2c', '#ff6c3a', '#ffa066'], np.clip(k ** 1.7 + .10 * g, 0, 1)); e = c * (.55 + .45 * k)[:, None]
        return c, h, r, e
    def tri(s, vs, ts, xs, n, pal, bone, mirror=True, back=True, th=.0022, o=None):
        """One flat facet of paper with its own sharp edges."""
        v = np.array(vs, float); q = np.cross(v[1] - v[0], v[2] - v[0]); f = [[0, 1, 2]]; k = 1. if q @ n > 0 else -1.; q = unit(q) * k; f = np.array(f) if k > 0 else np.array(f)[:, ::-1]; t, x = np.array(ts, float), np.array(xs, float); q = unit(V(*n)) if o is None else o; P = v + q * th * (1. if back else 0.)
        if back: P = np.vstack([P, v - q * th]); f = np.vstack([f, f[:, ::-1] + 3]); t, x = np.r_[t, t], np.r_[x, x]
        s.parts.append(((P, f, np.c_[t.clip(0, 1) * .9995 + 2 * s.T(pal), x]), 8, bone, mirror))
    def facet(s, vs, n, pal, bone, mirror=True, gap=.0026, depth=.014):
        """A facet of the folded body: a flat plate with a bevel that runs down to the light under the seams. x is 0 in the middle and 1 on the edge."""
        v = np.array(vs, float); m = v.mean(0); L_ = np.linalg.norm(v - m, axis=1).mean(); w = m + (v - m) * (1 - gap * 2.2 / L_); q = np.cross(w[1] - w[0], w[2] - w[0])
        if q @ n < 0: w = w[::-1]; q = -q
        q = unit(q); lo = m + (w - m) * 1.02 - q * depth; P = [*w, m, *[p for i in range(3) for p in (w[i], w[(i + 1) % 3], lo[(i + 1) % 3], lo[i])]]; f = [[0, 1, 3], [1, 2, 3], [2, 0, 3]] + [t for i in range(3) for t in ([4 + 4 * i + 3, 4 + 4 * i + 2, 4 + 4 * i + 1], [4 + 4 * i + 3, 4 + 4 * i + 1, 4 + 4 * i])]
        s.parts.append(((np.array(P), np.array(f), np.c_[np.full(16, .5) + 2 * s.T(pal), np.r_[1, 1, 1, 0, np.ones(12)]]), 8, bone, mirror))
    def kite(s, o, d, n, L_, w, pal, bone, cam=.030, wide=.60, root=.22, gap=0., tipb=-.5, mirror=True, back=True, t0=0., t1=1.):
        """The fold everything is made of: a long kite with one crease, four flat facets, the point bent a little."""
        d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); o = np.asarray(o, float); A = o + n * cam * .3; M = o + d * L_ * wide + n * cam; T = o + d * L_ + n * cam * tipb; tw = lerp(t0, t1, wide)
        for sg in (-1, 1):
            Aw = o + q * sg * w * root; Mw = o + d * L_ * wide + q * sg * w; s.tri([A, Mw, M], [t0, tw, tw], [0, 1, 0], n, pal, bone, mirror, back); s.tri([A, Aw, Mw], [t0, t0, tw], [0, 1, 1], n, pal, bone, mirror, back); g = d * gap; s.tri([M + g, Mw + g * .8, T + g], [tw, tw, t1], [0, 1, .5], n, pal, bone, mirror, back)
K = Letter('sky_03'); b = K.b; B = b.bone
for n_, r0 in (('sky', .06), ('sky2', .30)): pal(n_, [WHITE, DAY, NIGHT], art='sky', rough=.62); K.pals[n_]['r0'] = r0
pal('paper', [WHITE], art='body', rough=.62); pal('soft', ['#c9cfee', '#f3f1fd', '#ffffff'], barbs=.28, under=.16); pal('softr', ['#e8b9c4', '#fbe6e6', '#ffffff'], barbs=.28, under=.18)
pal('crest', [WHITE, '#ffe6df', '#ffb0a0', '#ff6a4c', SUN], rough=.6); pal('sun', ['#ff6a3c', '#ff4a32'], glow=.8, art='sun', rough=.6); pal('wax', ['#ff6a50', '#f2432f', '#d92b26', '#b51c22'], glow=.05, rough=.72); pal('ray', ['#ff9a62', '#ff7a48', '#ff5a38'], glow=(.8, .8), rough=.6); pal('beak', ['#7d86d8', '#4a55b4', '#2b3288', '#1d2166'], rough=.5); pal('claw', ['#1d2166', '#12143f'], rough=.5); pal('mini', [WHITE, '#f3f1fd', '#cfe0ff'], glow=.16, rough=.6); pal('loose', ['#fff6ea', '#ffffff'], glow=.12, rough=.6)

# ---- body: slim, chest up, all weight over one leg; a long neck in one S
PIT = 30; c = V(0, 1.24, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.04
NL = [c + fw * .20 + up * .04, V(0, 1.47, .345), V(0, 1.66, .490), V(0, 1.89, .490), V(0, 2.11, .325), V(0, 2.31, .215), V(0, 2.46, .245)]; hc = V(0, 2.545, .360); N0 = NL[0]; T0 = c - fw * .40 - up * .01; K.H, K.hc, K.S, K.L = H, hc, 1.3, .4; K.nk, K.nb, K.tail = NL, N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .20); B('spine', 'hips', c); B('chest', 'spine', c + fw * .12); B('neck', 'chest', NL[1]); B('neck1', 'neck', NL[2]); B('neck2', 'neck1', NL[4]); B('head', 'neck2', hc + V(0, -.08, -.07) * H); B('jaw', 'head', hc + V(0, -.05, .06) * H); B('tail0', 'hips', T0); B('orb0', 'head', hc + V(0, .235, .02) * H)
b.ell('spine', c - fw * .03, [.178, .185, .330], .08, R_); b.ell('chest', c + fw * .13 - up * .02, [.168, .180, .215], .09, R_); b.cap('hips', c - fw * .20, T0, .125, .045, .10)
nl = catmull(NL + [hc + V(0, -.02, -.02)], 80); K.nline = nl; nr = pch([0, .16, .34, .60, .85, 1.], [.152, .104, .076, .062, .058, .074]); nb_ = lambda t: 'chest' if t < .18 else 'neck' if t < .38 else 'neck1' if t < .68 else 'neck2'
for i in range(20): t0, t1 = i / 20, (i + 1) / 20; b.cap(nb_((t0 + t1) / 2), nl[int(t0 * 79)], nl[int(t1 * 79)], float(nr(t0)), float(nr(t1)), .06 if i < 4 else .03)
# ---- head: a clear, simple shape with a big calm eye
e, cc = K._e, K._c; h = K.h; K.nz = .4
e('head', (0, .008, -.030), (.118, .108, .148), .045); e('head', (.038, -.030, .035), (.072, .070, .105), .045)
from eyes import alive
from fairykit import gleam
def eyepaint(x, y):
    """A morning in the eye: gold at the lower rim where the sun comes up, rose, then day, then night under the lid."""
    S = x.shape; dx, dy = x + .04, y + .06; r = np.hypot(dx, dy) / .92; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S) + .5 * (noise3(un + 5, 26., 2) - .5).reshape(S)
    C = ramp(['#fff0b0', '#ffc24a', '#ff7a4a', '#c86aa8', '#5a62d0', '#23267e'], np.clip((dy.ravel() + .80) / 1.35 + .10 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .5 * st * smooth(.46, .60, r))[..., None]
    C = mix(C, hexc('#0d0e33'), smooth(.56, .50, r + .010 * st)); C = mix(C, hexc('#141650'), smooth(.93, 1.0, r)); E = C * (.30 * smooth(.1, -.5, dy) * smooth(.54, .62, r) * smooth(.98, .90, r))[..., None]; return gleam(*alive(C, C * .05 + E, x, y, iris=(-.04, -.06, .92), pupil=(.53, .53), calm=.9, glow=.6, top=.66, light=(-.28, .33), glint=0.), x, y, at=(-.28, .28), size=(.095, .125), k=.62)
K.eyeball((.104, .006, .066), (.92, .03, .38), 0, .072, 1.45, [(-1.02, -.12), (-.78, .36), (-.30, .66), (.26, .68), (.76, .40), (1.04, -.06), (.78, -.52), (.18, -.76), (-.44, -.72), (-.86, -.46)], sink=-.012, hollow=(1.65, 1.45, .80), lift=.36, rim=(.0055, .0105), paint=eyepaint)
b.cap('head', h(.040, .072, .110), h(.106, .078, .020), .010 * H, .008 * H, .075 * H); cc('head', (0, .004, .070), (0, -.012, .195), .072, .034, .05); K.freeze()
# the bill: folded, three planes above and two below
bk = lambda y, z, x=0.: h(x, y, z)
for (r0, sd, tp, bn, yy) in ((bk(.034, .150), bk(-.010, .148, .036), bk(-.052, .640), 'head', 1), (bk(-.046, .150), bk(-.013, .150, .030), bk(-.052, .600), 'jaw', -1)):
    mid = r0 * .45 + tp * .55 + V(0, .014 * yy * H * .5, 0); sm = lerp(sd, tp, .55) + V(.002, 0, 0); m_ = V(-1, 1, 1)
    for vs, tt in (([r0, sd, sm], (0, 0, .55)), ([r0, sm, mid], (0, .55, .55)), ([mid, sm, tp], (.55, .55, 1.))): K.tri(vs, tt, (0, 1, 1), V(1, .6 * yy, 0), 'beak', bn, True, False)
    for vs, tt in (([sd, sd * m_, sm], (0, 0, .55)), ([sd * m_, sm * m_, sm], (0, .55, .55)), ([sm, sm * m_, tp], (.55, .55, 1.))): K.tri(vs, tt, (1, 1, 1), V(0, -yy, 0), 'beak', bn, False, False)
on = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]
NT = cKDTree(nl * V(0, 1, 1)); NF = np.cross(X_, unit3(np.gradient(nl, axis=0))); pal('nap', ['#d9d4f2', '#f6f2fd', '#ffffff'], art='neck', rough=.6)
SK = catmull([V(*q) for q in on((-.020, .128), (-.010, .100), (.004, .060), (.014, .010), (.040, -.060), (.084, -.130))], 200); SW = .031 * np.sin(PI * np.linspace(0, 1, 200) ** .80) ** 1.1 + .004; pal('inkf', ['#1d2166', '#2b3288', '#5a74d8'], barbs=.3, under=.1)
# ---- where it is alive: soft feathers on head and throat, finer towards the bill
for r_ in range(17):
    q = r_ / 16; z = lerp(.190, -.140, q); rr = lerp(.60, 1.15, smooth(0, .5, q))
    for j in range(15):
        a = PI * (j + .5 * (r_ % 2)) / 14
        if a > 2.75 and z < .06: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(h(0, -.004, z), V(np.sin(a), np.cos(a), 0), .4); p[0] *= not mid; d_ = np.linalg.norm(p - K.ball['c'] - K.ball['d'] * K.ball['R']) / H
        if d_ < .100 or z > np.interp(a, [0, .5, 1.1, 1.7, 3.1], [.060, .040, -.055, -.045, .020]): continue
        ks = np.min(np.linalg.norm(SK - (np.abs((p - hc) / H * V(1, 0, 0)) + (p - hc) / H * V(0, 1, 1)), axis=1) / SW)
        kk = rr * lerp(.62, 1., float(smooth(.08, .17, d_))); K.hug(p, (n[0] * .25, -.22 * q, -1), n, .062 * kk * H, .0170 * kk ** .7 * H, 'inkf' if ks < .9 else 'soft', 'head', 'cov', .0015, .003, .07, mirror=not mid, m=7, nx=3)
for i, t in enumerate(np.linspace(.975, .40, 21)):
    k = int(t * 79); T_ = unit(nl[min(79, k + 1)] - nl[max(0, k - 1)]); fr = np.cross(X_, T_); sz = lerp(1.7, .86, smooth(.40, .85, t)); m_ = 7
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(nl[k], fr * np.cos(a) + X_ * np.sin(a), .4); p[0] *= not mid
        if np.linalg.norm(p - hc) < .118: continue
        K.hug(p, -T_, n, .110 * sz, .0245 * sz, 'nap', nb_(t), 'lance', .004 if t > .5 else .012, .008, .24, mirror=not mid, m=7, nx=3)
# ---- where it is still a letter: the folded body, one net of triangles from the tail to the throat, light in every seam
BL = catmull([T0 - fw * .02, c - fw * .22, c + fw * .02, NL[1] * .55 + (c + fw * .16) * .45, NL[1] + V(0, .06, .07), NL[2], NL[3]], 200); dl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(BL, axis=0), axis=1))]; BLEN = dl[-1]; BS = dl / BLEN; BT = cKDTree(BL); BTn = unit3(np.gradient(BL, axis=0)); NA = 8; DQ = np.linspace(0, 199, 6000); DL = np.stack([np.interp(DQ, np.arange(200), BL[:, k]) for k in range(3)], 1); DT = cKDTree(DL); DS = np.interp(DQ, np.arange(200), BS); DTn = unit3(np.stack([np.interp(DQ, np.arange(200), BTn[:, k]) for k in range(3)], 1))
rows, s_ = [], .02
while s_ < .80: k = int(np.searchsorted(BS, s_).clip(0, 199)); fr = np.cross(X_, BTn[k]); fr = fr if fr @ V(0, 1, -.6) > 0 else -fr; rd = np.linalg.norm(K.hit(BL[k], X_, .4)[0] - BL[k]); rows.append((BL[k], fr, rd, s_)); s_ += 1.12 * max(rd, .05) / BLEN
BF = K.base
def vert(i, j):
    o, fr, rd, s_ = rows[i]; a = 2 * PI * (j + .5 * (i % 2)) / NA; dr = fr * np.cos(a) + X_ * np.sin(a); p = K.hit(o, dr, .45)[0] + dr * .016; p[0] *= abs(np.sin(a)) > 1e-6; return p
VT = [[vert(i, j) for j in range(NA)] for i in range(len(rows))]
for i in range(len(rows) - 1):
    o = (rows[i][0] + rows[i + 1][0]) / 2; sb = rows[i][3]; bn = 'hips' if sb < .16 else 'spine' if sb < .30 else 'chest' if sb < .50 else 'neck' if sb < .68 else 'neck1'
    for j in range(NA):
        sh = i % 2; A, C_ = VT[i][j], VT[i][(j + 1) % NA]; Dn = VT[i + 1][(j + (1 if sh else 0)) % NA]; E0, E1 = VT[i + 1][(j + (0 if sh else -1)) % NA], Dn
        for vs in ([A, C_, Dn], [E0, E1, A]):
            m = np.mean(vs, 0)
            if m[0] < -1e-4: continue
            K.facet(vs, m - o, 'paper', bn, mirror=m[0] > 1e-4)
pal('page', ['#9c93cf', '#e9e2f7', '#fff1ee', '#ffcfc8', '#e6b0e4', '#a08cf2', '#5566dc'], rough=.6); pal('flap', ['#8f86c6', '#cfc6ea', '#f7f2fb', '#fff0ea', '#ffd2c8'], rough=.6)
for i, t in enumerate(np.linspace(.965, .13, 24)):
    k = int(t * 79); T_ = unit(nl[min(79, k + 1)] - nl[max(0, k - 1)]); bk_ = -np.cross(X_, T_); q = i / 23; L_ = lerp(.19, .44, np.sin(PI * (.08 + .72 * q))) * (1.08, .90)[i % 2]
    for x in ((0., .70) if i % 2 == 0 else (.36, 1.05) if t > .60 else (.36,)): dr = unit(bk_ + X_ * x); p, n = K.hit(nl[k], dr, .4); p[0] *= x > 0; K.kite(p - n * .012, dr * lerp(.46, .36, q) * (1 - .25 * x) - T_, T_ * .3 + dr, L_ * (1 - .28 * x), lerp(.036, .066, q) * (1 - .12 * x), 'page', nb_(t), cam=.016, wide=.52, root=.45, tipb=2.0, mirror=x > 0, back=x < .5)
for r_, (t, cnt, L_, w) in enumerate(((.445, 5, .20, .046), (.375, 5, .24, .058), (.290, 6, .27, .066))):
    k = int(t * 79); T_ = unit(nl[k + 1] - nl[k - 1]); fr = np.cross(X_, T_)
    for j in range(cnt):
        a = PI * (j + .5 * (r_ % 2)) / (cnt - .5) * .86; mid = a < .02; p, n = K.hit(nl[k], fr * np.cos(a) + X_ * np.sin(a), .4); p[0] *= not mid; p2, n2 = K.hit(p - T_ * L_ * .8 + n * .10, -n, .4); d = p2 + n2 * .034 - p; K.kite(p - n * .004, d, n + n2, L_, w, 'flap', nb_(t), cam=.022, wide=.55, root=.5, tipb=.3, mirror=not mid)
HP, HN = K.hit(nl[int(.285 * 79)], np.cross(X_, unit(nl[17] - nl[14])), .4); HP = HP + HN * .058; HN = unit(HN + V(0, .12, 0))
e1, e2 = X_, np.cross(HN, X_); na_ = 36; qa = np.linspace(0, 2 * PI, na_ + 1)
SR_, NP_ = .064, 18; at = lambda a, k, h_: HP + (e1 * np.cos(a) + e2 * np.sin(a)) * SR_ * k + HN * h_   # a seal of red paper: a small fan folded round into a rosette, a stamped sun in its middle, two paper tails
for i in range(NP_):
    a0, a1, a2 = [2 * PI * (i + k) / NP_ for k in (0, .5, 1.)]
    for (p, q), tt in zip(((a0, a1), (a1, a2)), (.10, .72)):
        up_ = lambda a: .0125 if a == a1 else .0035
        A, B_, C_, D_ = at(p, .40, .010), at(q, .40, .010), at(q, 1.06 if q == a1 else .95, up_(q)), at(p, 1.06 if p == a1 else .95, up_(p))
        K.tri([A, B_, C_], (tt, tt, tt + .15), (0, 0, 0), HN, 'wax', nb_(.29), False, True); K.tri([A, C_, D_], (tt, tt + .15, tt + .15), (0, 0, 0), HN, 'wax', nb_(.29), False, True)
    A, B_ = at(a0, .50, .0135), at(a2, .50, .0135); K.tri([at(0, 0, .0165), A, B_], (.0, .30 + .16 * (i % 2), .30 + .16 * (i % 2)), (0, 0, 0), HN, 'wax', nb_(.29), False, True)
for sg, L_ in ((-1, .150), (1, .175)):
    d_ = unit(-e2 + e1 * .24 * sg); w_ = e1 * .0155; o_ = HP + HN * .001 + d_ * .030; m_ = o_ + d_ * L_ * .5 + HN * .022; z_ = o_ + d_ * L_ + HN * .030; v_ = o_ + d_ * L_ * .84 + HN * .029
    for vs, tt in (([o_ - w_, o_ + w_, m_ + w_], .55), ([o_ - w_, m_ + w_, m_ - w_], .55), ([m_ - w_, m_ + w_, v_], .25), ([m_ - w_, v_, z_ - w_], .25), ([m_ + w_, z_ + w_, v_], .25)): K.tri(vs, (tt, tt + .1, tt + .2), (0, 0, 0), HN, 'wax', nb_(.29), False, True)
air = Air(K); pal('puff_', ['#fffdf8', '#fff1e6', '#f4dde8'], glow=(.24, .24), rough=.8); pal('coro', ['#ff9a5c', '#ff8450', '#ff7048', '#ff6040'], glow=(.7, .5), rough=.8)
# ---- the wings: long kites of folded sky from an arm of folded white
O_ = V(0, 1.42, .02); U_ = unit(V(0, 1, -.18)); n_ = unit(np.cross(X_, U_)); WC = V(.20, 1.56, -.06); Uk = [0, .30, .62, 1.]; AX, AY, PHI, LEN = pch(Uk, [.090, .215, .315, .300]), pch(Uk, [-.100, .030, .205, .420]), pch(Uk, [-46, -8, 38, 82]), pch(Uk, [.74, .96, 1.14, 1.10])
swp = lambda x: -.20 * np.abs(x) ** 1.4; root = lambda u: O_ + X_ * float(AX(u)) + U_ * float(AY(u)) + n_ * float(swp(AX(u))); wb = lambda u: 'waR' if u < .30 else 'wbR' if u < .62 else 'wcR'; wdir = lambda u: X_ * np.cos(rad(float(PHI(u)))) + U_ * np.sin(rad(float(PHI(u)))) - n_ * .20 * np.cos(rad(float(PHI(u))))
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', (c + fw * .10 + up * .10 + X_ * .12) * m_); B('wb' + s_, 'wa' + s_, root(.30) * m_); B('wc' + s_, 'wb' + s_, root(.62) * m_)   # nothing more hangs on the hand: the game takes at most three bones as a wing
b.cap('chest', c + fw * .08 + up * .06 + X_ * .09, root(.10), .100, .062, .09)
for i in range(12): a, e_ = i / 12, (i + 1) / 12; b.slab(wb((a + e_) / 2), root(a), root(e_), lerp(.060, .024, a), lerp(.060, .024, e_), n_, .60, .05 if i < 3 else .02)
sc = np.random.default_rng(12); NW = 9
for i in range(NW):
    u = i / (NW - 1); d = wdir(u); L_ = float(LEN(u)); K.kite(root(u) + n_ * (.010 * (i % 2) - .012), d, n_, L_, lerp(.112, .128, np.sin(PI * u)), 'sky', wb(u), cam=.034, wide=.62, gap=.012 + .010 * (i % 3), tipb=-.9)
    p = root(u) + d * (L_ + .045) - n_ * .02 + np.cross(d, n_) * sc.uniform(-.03, .03); K.kite(p, d + np.cross(d, n_) * sc.uniform(-.5, .5), n_ + d * sc.uniform(-.3, .5), .115, .032, 'loose', 'wcR', cam=.010, wide=.45, root=.0)   # the edge comes loose
for i in range(NW - 1):
    u = (i + .5) / (NW - 1); d = wdir(u)
    for sg in (1, -1): K.kite(root(u) + n_ * sg * .030, d, n_ * sg, float(LEN(u)) * .60, .092, 'sky2', wb(u), cam=.024, wide=.62, tipb=.0, back=False)
for sg in (1, -1):   # and here it is a bird again
    for r, (cnt, L_, w, z_) in enumerate(((12, .25, .042, .058), (11, .17, .036, .066))):
        for i in range(cnt): u = (i + .5 * (r % 2)) / cnt; d = wdir(u); K.quill(root(u) - d * (.020 + .030 * r) + n_ * sg * (z_ - .024 * u), d, n_ * sg, L_ * lerp(1.05, .80, u), w, 'soft', wb(u), 'lance', bend=-.10, camber=.24, m=8, nx=3, back=False)
# ---- crest and sun: folded petals hold a small real sun where a crane has its red crown
SC = h(0, .270, .015); SR = .072 * H; g_ = np.arange(26) + .5; ph = np.arccos(1 - 2 * g_ / 26); u_, v_ = np.linspace(0, 1, 13), np.linspace(0, 1, 25)
G = np.stack([np.stack([SC + SR * V(np.sin(PI * q) * np.cos(2 * PI * w), np.cos(PI * q), np.sin(PI * q) * np.sin(2 * PI * w)) for w in v_]) for q in np.linspace(.001, .999, 15)]); f_ = np.array([t for i in range(14) for j in range(24) for t in ([i * 25 + j, i * 25 + j + 1, (i + 1) * 25 + j], [i * 25 + j + 1, (i + 1) * 25 + j + 1, (i + 1) * 25 + j])]); vv = G.reshape(-1, 3); q_ = np.cross(vv[f_[:, 1]] - vv[f_[:, 0]], vv[f_[:, 2]] - vv[f_[:, 0]]); f_ = f_ if (q_ * (vv[f_].mean(1) - SC)).sum() > 0 else f_[:, ::-1]; K.parts.append(((vv, f_, np.c_[np.tile(np.linspace(0, 1, 25), 15) * .9995 + 2 * K.T('sun'), np.zeros(len(vv))]), 8, 'orb0', False))
for i, (x, z, an, L_, w) in enumerate(((0, -.055, -52, .40, .034), (.034, -.045, -46, .36, .031), (.064, -.030, -40, .31, .028), (.086, -.010, -34, .25, .024), (.050, -.085, -74, .30, .028), (0, -.100, -82, .33, .030))): p, n = K.hit(h(0, 0, z), V(x * 10, 1, 0), .3); p[0] *= x > 0; K.kite(p - n * .016, V(x * 5.0, np.cos(rad(an)), np.sin(rad(an))), V(0, .45, 1) if an > -60 else V(0, 1, .2), L_ * H, w * H, 'crest', 'head', cam=.012, wide=.58, root=.35, tipb=2.2, mirror=x > 0)
# ---- tail: one tall fold, and four long ribbons of wind that are letter on one side and sky on the other
td = unit(-fw * .80 + V(0, .42, 0)); tn = unit(np.cross(td, X_)); tn = tn if tn[1] > 0 else -tn
pal('tailk', [DAY], art='sky', rough=.62); K.pals['tailk']['r0'] = .10
for a, L_, w in ((0, .62, .095), (26, .50, .080), (48, .38, .066)): K.kite(T0 + fw * .05, td * np.cos(rad(a)) + X_ * np.sin(rad(a)), tn, L_, w, 'tailk', 'tail0', cam=.030, wide=.45, root=.4, mirror=a > 0)
def ribbon(i, P, w, turn, m=64):
    bone = B(f'veil{i}', 'tail0', T0); t = np.linspace(0, 1, m); C = catmull([V(*p) for p in P], m); T = unit3(np.gradient(C, axis=0)); L_ = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); a = V(0, 1, .2) - T * (T @ V(0, 1, .2))[:, None]; a = unit3(a); bb = np.cross(T, a); an = rad(lerp(turn[0], turn[1], t)); N_ = a * np.cos(an)[:, None] + bb * np.sin(an)[:, None]; Q = np.cross(T, N_); W = w * pch([0, .06, .35, .78, .94, 1.], [.45, .75, 1., .82, .46, .02])(t); X = np.linspace(0, 1, 5)
    for sg, nm in ((1, f'ribA{i}'), (-1, f'ribB{i}')): pal(nm, [WHITE, DAY, NIGHT], art='ribbon', rough=.6); K.pals[nm].update(len=L_, sg=1. if sg > 0 else .0); K.grid(np.stack([C + Q * (W * (2 * x - 1))[:, None] + N_ * sg * .0016 for x in X]), t, X, (N_ * sg).mean(0), nm, bone, False, False, 0.)
ribbon(0, [T0, T0 - fw * .28 + V(.02, -.10, -.05), (.18, .52, -.80), (.60, .36, -.90), (1.02, .66, -.86), (1.34, 1.00, -.90), (1.72, .92, -1.00)], .088, (30, 150)); ribbon(1, [T0, T0 - fw * .24 + V(-.02, -.16, 0), (.08, .32, -.70), (.44, .10, -.72), (.86, .26, -.60), (1.20, .40, -.62), (1.52, .20, -.70)], .070, (10, 120))
ribbon(2, [T0, T0 - fw * .28 + V(-.05, -.08, -.05), (-.24, .56, -.84), (-.66, .46, -.96), (-1.02, .80, -.92), (-1.34, 1.02, -.96)], .080, (-30, -150)); ribbon(3, [T0, T0 - fw * .22 + V(-.02, -.18, 0), (-.12, .30, -.66), (-.46, .12, -.70), (-.82, .30, -.66), (-1.10, .26, -.70)], .064, (-10, -120))
# ---- the ring: the scraps have folded themselves into cranes and fly once round it
def crane(o, f, u, k, bone):
    f = unit(f); u = unit(u - f * (u @ f)); s = np.cross(u, f); p = lambda a, c_, d=0.: o + (f * a + u * c_ + s * d) * k
    T_ = lambda vs, tt, n: K.tri(vs, tt, (1, 1, 1), n, 'mini', bone, False, True, .0012)
    for q in (1, -1):
        for a in (.22, -.22): T_([p(a, .02), p(0, .03, .12 * q), p(0, -.18)], (.3, .1, .4), s * q - u); T_([p(a, .02), p(0, .03, .12 * q), p(0, .10)], (.3, .1, 0), s * q + u)
        T_([p(.17, .05, .02 * q), p(-.17, .05, .02 * q), p(-.10, .27, .52 * q)], (.1, .2, .6), u); T_([p(.17, .05, .02 * q), p(-.10, .27, .52 * q), p(.13, .27, .52 * q)], (.1, .6, .5), u); T_([p(.13, .27, .52 * q), p(-.10, .27, .52 * q), p(-.06, .20, 1.04 * q)], (.5, .6, 1.), u)
    T_([p(.20, -.05), p(.08, .06), p(.52, .46)], (.2, 0, .4), s); T_([p(.52, .46), p(.46, .39), p(.70, .34)], (.4, .4, 1.), s); T_([p(-.20, -.05), p(-.08, .06), p(-.62, .42)], (.2, 0, 1.), s)
RC = V(0, 1.62, -.10); E1, E2 = X_, unit(V(0, .8, -.6)); EN = np.cross(E1, E2); air.halo(SC, V(.40, .08, .90), SR * .98, SR * 2.35, 'orb0', 'coro', beams=11, beam=.12, e0=.20, power=.85); TU = 1.22
RAD = pch([0, .10, .22, .34, .60, .85, TU], [.42, 1.00, 1.62, 1.96, 1.97, 1.94, 1.94]); PH = lambda t: rad(34 - 360 * np.asarray(t))
def sp(t, dr=0., dn=0.): t = np.asarray(t, float); a = PH(t); return RC + (E1 * np.cos(a)[..., None] + E2 * np.sin(a)[..., None]) * (RAD(t) + dr)[..., None] + EN * np.asarray(dn + .10 * np.sin(2 * PI * t) - .50 * (1 - smooth(.02, .22, t)))[..., None]
def spw(t, k): a = PH(np.asarray(t, float)); return (E1 * np.cos(a)[:, None] + E2 * np.sin(a)[:, None]) * np.cos(k)[:, None] + EN * np.sin(k)[:, None]
t_ = np.linspace(0, TU, 220); mid_ = sp(np.linspace(0, 1, 60)).mean(0); RW = air.bone('ringW', 'chest', mid_)
air.band(sp(t_), spw(t_, rad(14 - 24 * np.sin(2 * PI * t_))), [.015, .095, .100, .105, .130, .140, .135, .115, .075, .010], RW, e0=.18, e1=.42, edge=.30, arc=.30, streaks=1.2, sway=.16, ends=(.05, .12), nx=13, m=170)
NC = 15
for i in range(NC):
    t = .085 + (TU - .13) * (i / (NC - 1)) ** .86; t += .055 * smooth(.30, .36, t) * smooth(.46, .40, t); e = .004; f = sp(t + e) - sp(t - e); k = lerp(.070, .190, smooth(0, .42, t)) * (1.05, .90, 1.)[i % 3]; o = sp(t, .07 * (-1) ** i, .03); a = PH(t); r = E1 * np.cos(a) + E2 * np.sin(a); crane(o, f + r * .1 * (-1) ** i, EN * .8 - r * .3 + V(0, .35, 0), k, RW)
# small clouds where the wing tips cut the air, and the ground stirs before a foot has touched it
for u, L_, w, sd in ((1., .86, .200, .0), (.72, .72, .165, .2), (.46, .60, .130, .7)): d = wdir(u); air.wisp(root(u) + d * (float(LEN(u)) - .16), d, V(.55, .10, -.9), L_, w, 'wcR', n=3, seed=sd)
FO = V(-.02, .055, .06); air.ring(FO, (0, 1, 0), .50, .085, 'ring1', 'root', flare=.70, turn=1.25, e0=.22, e1=.38, edge=.25, streaks=0., nx=9, m=64); air.ring(FO + V(0, .15, 0), (0, 1, 0), .32, .060, 'ring2', 'root', flare=.70, turn=1.2, start=2.4, e0=.24, e1=.40, edge=.25, streaks=0., nx=9, m=48, seed=.3)
for i in range(7): a = 2 * PI * i / 7 + .3; o = FO + V(np.cos(a), .0, np.sin(a)) * (.46 + .05 * (-1) ** i) + V(0, .05 + .05 * (i % 3), 0); K.kite(o, V(-np.sin(a), .25 * (-1) ** i, np.cos(a)), V(np.cos(a) * .4, 1, np.sin(a) * .4), .085, .024, 'loose', 'ring1', cam=.010, wide=.45, root=.0, mirror=False)
# ---- legs: folded white thighs, then thin shanks dipped in ink
LEG = [c - fw * .02 - up * .10 + X_ * .085, V(.108, .975, .130), V(.104, .560, -.020), V(.100, .046, .030)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for nm_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(nm_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .105, .070, .06); b.cap('bbR', LEG[1], lerp(LEG[1], LEG[2], .55), .072, .026, .04); b.cap('bbR', lerp(LEG[1], LEG[2], .5), LEG[2], .026, .0195, .03); b.ell('bcR', LEG[2], [.0275, .036, .0310], .018); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .0215, .0175, .014); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .0175, .0205, .014)
for a, l, r in ((-32, .165, .0125), (2, .205, .0135), (36, .160, .0125), (180, .085, .0110)):
    d = V(np.sin(rad(a)), 0, np.cos(rad(a))); g = lambda t, y: V(LEG[3][0], y, LEG[3][2]) + d * l * t; J = [g(.03, .032), g(.38, .024), g(.72, .017), g(1., .013)]
    for i in range(3): b.cap('bdR', J[i], J[i + 1], r * (1.12 - .13 * i), r * (.99 - .13 * i), .008)
    K.hard2([J[3] - d * .008, J[3] + d * .018 + V(0, .003, 0), J[3] + d * .040 - V(0, .008, 0)], [.0098, .0080, .0008], 'claw', 'bdR', n=9, seg=8)
TL = catmull([LEG[0], LEG[1], lerp(LEG[1], LEG[2], .52)], 40); BB = K.base; K.base = b.arrays(); pal('thigh', [WHITE, '#fff1ee', '#ffcfc8', '#d3a6ea', '#8f86ee'], rough=.6)
for r_, (t, cnt, L_, w) in enumerate(((.52, 5, .30, .046), (.30, 6, .30, .060), (.10, 6, .30, .070))):
    k = int(t * 39); T_ = unit(TL[min(39, k + 1)] - TL[max(0, k - 1)]); s0 = unit(np.cross(T_, V(0, 0, 1))); f0 = np.cross(s0, T_); k2 = min(39, k + 15); T2 = unit(TL[k2] - TL[k2 - 1])
    for j in range(cnt):
        a = 2 * PI * (j + .5 * (r_ % 2)) / cnt; dr = s0 * np.cos(a) + f0 * np.sin(a); p, n = K.hit(TL[k], dr, .3); s2 = unit(np.cross(T2, V(0, 0, 1))); dr2 = s2 * np.cos(a) + np.cross(s2, T2) * np.sin(a); p2 = K.hit(TL[k2], dr2, .3)[0] + dr2 * .020; K.kite(p - dr * .004, p2 - p, dr + dr2, L_, w, 'thigh', 'baR' if r_ else 'bbR', cam=.016, wide=.50, root=.7, tipb=.4)
K.base = BB; K.lay()
# ---- skin: under the folds a lamp burns; the shanks are dipped in ink; one brush stroke runs through the eye
def lamp(A, N, q, P):
    d, j = BT.query(A * V(0, 1, 1), workers=-1); u = BS[j]; m = smooth(.80, .72, u) * smooth(1.12, 1.04, np.linalg.norm(A - BL[j], axis=1) / np.interp(u, [q[3] for q in rows], [q[2] for q in rows])) * smooth(.98, 1.04, A[:, 1]) * smooth(.10, .22, u); Aa = np.c_[np.abs(A[:, 0]), A[:, 1:]]
    for W0, W1, r0 in ((c + fw * .08 + up * .06 + X_ * .09, root(.10), .105), (LEG[0], LEG[1], .112)): tt = np.clip(((Aa - W0) @ (W1 - W0)) / ((W1 - W0) @ (W1 - W0)), -.3, 1.6)[:, None]; m = m * smooth(r0, r0 + .045, np.linalg.norm(Aa - W0 - tt * (W1 - W0), axis=1))
    return m, mix(hexc('#ff8a58'), hexc('#ffb98a'), smooth(.2, .6, u)), .60 * m
def legs(A, N, q, P): y = A[:, 1]; return smooth(.80, .70, y), ramp(['#141650', '#232a86', '#4a78e0', '#a9c6fb', '#f3f1fd'], np.clip(y / .72, 0, 1)), 0.
def STROKE(A, N, q, P): d, j = cKDTree(SK).query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); return smooth(1.15, .80, d / SW[j]), '#2b3288', 0.
def dawn(A, N, q, P): return .60 * smooth(.17, .04, np.linalg.norm((q - V(0, .13, .02)) * V(1.1, 1, .8), axis=1)), '#ff9f8c', .04
FACE = np.array([q for q in (K.hit(h(0, y, z), V(np.sin(a), np.cos(a), 0), .4)[0] for z in np.linspace(-.12, .185, 6) for y in (0.,) for a in np.linspace(.12, 2.9, 7))]) * V(1, 1, 1); FACE = FACE + np.random.default_rng(6).normal(size=FACE.shape) * .008; FT_ = cKDTree(FACE); FN = np.random.default_rng(8).uniform(size=len(FACE))
def folds(A, N, q, P):
    """The face is folded too: narrow pleats open round the eye like a fan, further out large flat facets, each with its own shade and a crisp crease."""
    e = K.ball; Pa = np.c_[np.abs(A[:, 0]), A[:, 1:]]; D = Pa - e['c'] - e['d'] * e['R']; x, y = D @ e['u'] / e['z'], D @ e['v'] / e['z']; r_ = np.hypot(x, y * 1.06); an = np.arctan2(y, x) / (2 * PI) * 20; f_ = np.abs((an % 1) - .5) * 2; side = (an % 1) > .5
    pl = np.where(side, 1.02, .85) - .10 * np.exp(-((1 - f_) / .10) ** 2) + .14 * np.exp(-(f_ / .10) ** 2); rim = 2.05 + .20 * f_
    d, j = FT_.query(Pa, k=2, workers=-1); g = d[:, 1] - d[:, 0]; fc = .84 + .20 * FN[j[:, 0]] + .12 * np.exp(-((g - .0022) / .0012) ** 2) - .16 * np.exp(-(g / .0010) ** 2)
    k = smooth(rim + .03, rim - .03, r_); tone = fc * (1 - k) + pl * k; tone = tone * (1 - .22 * np.exp(-((r_ - rim) / .05) ** 2)); c_ = mix(hexc('#b9b0e2'), hexc('#fbf8ff'), np.clip((tone - .66) / .38, 0, 1)); return smooth(.30, .26, np.linalg.norm(A - hc, axis=1)) * smooth(-.14, -.11, q[:, 1]), c_, 0.
K.coat('#eeeaf8', '#d9d3ee', '#aaa2d6', 'feather', .045, marks=[lamp, legs, folds, dawn, STROKE, K.m_lid('#141650', .0022, .0060, .6)], sizef=lambda p: np.where(p[:, 1] < .62, .020, np.where(np.linalg.norm(p - hc, axis=1) < .2, .015, np.where(p[:, 1] > 1.52, .022, .040))), tone=.06, gap=.15)
K.shade = (.56, .57, .88)
# ---- pose: the dance. Standing on the left leg, the right one drawn up, head bowed and turned to you
K.pose = dict(hips=[0, 0, 0], neck=[.02, .0, 0], neck1=[.02, -.02, 0], neck2=[.06, -.04, .02], head=[.16, .02, .06], baL=[0, 0, -.115], bdL=[0, 0, .115], baR=[-.90, 0, .05], bbR=[-1.12, 0, 0], bcR=[2.10, 0, 0], bdR=[1.15, 0, 0], tail0=[0, 0, 0]); K.alive = .04; K.lift = .0
from wonder import wonder
wonder(K, ends=[(f'rib{q}{i}', .74) for q in 'AB' for i in range(4)] + [air.fade], into='mist', shed=['loose'], flow=[f'rib{q}{i}' for q in 'AB' for i in range(4)], trace='mist', colors=['#2c62b0', '#c2d8fb', '#ffffff'], power=(0, 1.62, .46), reach=.42)
from solid import solid
solid(K)
K.save(tris=52000)
