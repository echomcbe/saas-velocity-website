"""SKY 3. CRANIGAMI, the crane that is a letter.

One idea: a sheet of white paper that folded itself into a crane, carries its message over the highest mountains, and dances while it waits for you to bow back.
Real animal: the red-crowned crane. Tall on thin dark legs, a neck in one long S, black throat, white nape, bare red crown, and the dance: one leg lifted, wings thrown open. Exaggerated: the wings, which open all the way round.
Habitat in the design: cranes cross the Himalaya on rising air, so two long plumes stream from his back like the wind made visible, in the colour of thin high sky; the ink-dark tips are the real crane's black flight feathers.
Its ring: both wings are one pleated fan. He opens them so far that the ends meet above and below him, and he stands in his own white circle.
Motif: the fold. Big in the wings, medium in the tail and in the bent leg, small in the chevrons of ink. Face, neck and body stay soft: that is where he is alive.
Colour: 60 % paper white, 30 % ink, 10 % one red seal on the crown, with a breath of sky blue along the creases and in the eye."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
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
        hd = (np.linalg.norm(P - s.hc, axis=1) < .30) | (P[:, 1] > 1.52); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        for m, tex in ((hd, 'fur'), (~hd, 'feather')):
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
K = Plume('sky_03'); b = K.b; B = b.bone
def pal(n, c, bars=None, under=0., tip=None, vane=20, edgec=None, lead=0., fold=None, nostril=0., **k): K.pal(n, c, **k); K.pals[n].update(bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead, fold=fold, nostril=nostril)
pal('paper', ['#dbe8f4', '#f6fafd', WHITE], vane=0, fold=(.755, SKYB), rough=.62); pal('paper2', ['#d3e3f1', '#f4f9fd', WHITE], vane=0, fold=(.93, SKYB), rough=.62); pal('tailp', ['#dbe8f4', '#f8fbfe', WHITE], vane=0, fold=(.90, SKYB), rough=.62)
pal('soft', ['#b9cde0', '#eef4f9', WHITE], barbs=.30, under=.22, vane=40); pal('white', ['#c4d5e5', '#f2f7fb', WHITE], barbs=.25, under=.20); pal('ink', ['#0c0d11', '#1a1c23', '#30343f'], barbs=.35, under=.2, rib='#3d424e'); pal('velvet', ['#111318', '#181a21', '#23262f'], barbs=.5, under=.1); pal('inkw', ['#1a1c23', '#4a515e', '#e4ebf2'], barbs=.25); pal('seal', ['#5c0713', '#a8142a', '#d8263a'], barbs=.45, under=.35, rib='#e0424f', glow=0.)
pal('ribbon', [WHITE, '#eaf4fc', '#bfe0f7', SKYB, '#5fa9e6'], barbs=.35, rib=WHITE, vane=40, glow=0.); pal('beak', ['#5d6158', '#7f8372', '#a9a88c', '#c9c6a8'], vane=0, nostril=1., rough=.5); pal('claw', ['#2a2a2d', '#141416'], vane=0, rough=.5)

# ---- body: a slim boat, chest up, all weight over one leg
PIT = 30; c = V(0, 1.24, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); X_ = V(1, 0, 0); H = .80
NL = [c + fw * .20 + up * .04, V(0, 1.46, .345), V(0, 1.62, .500), V(0, 1.83, .500), V(0, 2.02, .330), V(0, 2.20, .225), V(0, 2.345, .250)]; hc = V(0, 2.420, .345); N0 = NL[0]; T0 = c - fw * .40 - up * .01; K.H, K.hc, K.S, K.L = H, hc, 1.3, .4; K.nk, K.nb, K.tail = NL, N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .20); B('spine', 'hips', c); B('chest', 'spine', c + fw * .12); B('neck', 'chest', NL[1]); B('neck1', 'neck', NL[2]); B('neck2', 'neck1', NL[4]); B('head', 'neck2', hc + V(0, -.08, -.07) * H); B('jaw', 'head', hc + V(0, -.05, .06) * H); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .03, [.178, .185, .330], .08, R_); b.ell('chest', c + fw * .13 - up * .02, [.168, .180, .215], .09, R_); b.cap('hips', c - fw * .20, T0, .125, .045, .10)
nl = catmull(NL + [hc + V(0, -.02, -.02)], 80); K.nline = nl; nr = pch([0, .16, .34, .60, .85, 1.], [.150, .098, .068, .054, .049, .062]); nb_ = lambda t: 'chest' if t < .18 else 'neck' if t < .38 else 'neck1' if t < .68 else 'neck2'
for i in range(20): t0, t1 = i / 20, (i + 1) / 20; b.cap(nb_((t0 + t1) / 2), nl[int(t0 * 79)], nl[int(t1 * 79)], float(nr(t0)), float(nr(t1)), .06 if i < 4 else .03)
# ---- head: small, long, gentle
e, cc = K._e, K._c; h = K.h; K.nz = .4
e('head', (0, .010, -.030), (.112, .100, .140), .045); e('head', (.036, -.028, .030), (.070, .066, .100), .045)
def eyepaint(x, y):
    """Thin high sky around a wide quiet pupil, darker under the lid."""
    S = x.shape; dx, dy = x + .04, y + .15; r = np.hypot(dx, dy) / .86; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S) + .5 * (noise3(un + 5, 26., 2) - .5).reshape(S)
    C = ramp(['#9ccdf0', '#5ea3d8', '#37719f', '#1b3f60', '#0a1522'], np.clip((r.ravel() - .46) / .50 + .12 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .8 * st * smooth(.46, .60, r))[..., None]; C = C * (1.02 - .50 * smooth(-.35, .45, y))[..., None]
    C = mix(C, hexc('#06080d'), smooth(.52, .46, r + .015 * st)); C = mix(C, hexc('#0b1018'), smooth(.95, 1.02, r)); g = np.hypot((x + .28) / .125, (y - .14) / .135); C = mix(C, hexc('#ffffff'), .90 * smooth(1.25, .55, g)); return C, C * .08
K.eyeball((.098, .010, .066), (.93, .03, .36), -5, .056, 1.50, [(-1.0, .02), (-.74, .33), (-.26, .43), (.28, .32), (.76, .02), (1.04, -.32), (.72, -.62), (.15, -.76), (-.45, -.66), (-.86, -.34)], sink=-.014, hollow=(1.75, 1.45, .80), lift=.34, rim=(.0055, .0105), paint=eyepaint)
b.cap('head', h(.070, .054, .100), h(.112, .050, .026), .007 * H, .010 * H, .050 * H); cc('head', (0, .004, .070), (0, -.010, .200), .070, .030, .05); K.freeze()
bz = lambda z, o: h(0, -.010 - .012 * (max(z - .16, 0) / .6) ** 2 + o * lerp(1., .15, (z - .12) / .66), z); zz = np.linspace(.13, .78, 8)
K.hard2([bz(z, .011) for z in zz], np.array([.0260, .0245, .0208, .0172, .0145, .0117, .0082, .0020]) * H, 'beak', 'head', mirror=False, n=36, seg=14, up=(1, 0, 0)); K.hard2([bz(z, -.014) for z in zz * .98], np.array([.0220, .0200, .0165, .0138, .0114, .0090, .0062, .0016]) * H, 'beak', 'jaw', mirror=False, n=36, seg=14, up=(1, 0, 0))
# ---- soft head: the red seal on the crown, ink on lore and throat, white from the eye back over the nape
redz = lambda a, z: a < np.interp(z, [-.10, -.05, .02, .075, .115, .19], [.0, .55, .82, .92, 1.45, 1.45])
inkh = lambda y, z: y < np.interp(z, [-.12, -.05, .03, .09, .20], [-.092, -.054, -.016, .024, .050])
for r_ in range(21):
    q = r_ / 20; z = lerp(.190, -.140, q); rr = lerp(.55, 1.1, smooth(0, .5, q))
    for j in range(19):
        a = PI * (j + .5 * (r_ % 2)) / 18
        if a > 2.75 and z < .06: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(h(0, -.004, z), V(np.sin(a), np.cos(a), 0), .4); p[0] *= not mid
        if np.linalg.norm(p - K.ball['c'] - K.ball['d'] * K.ball['R']) < .062 * H: continue
        kk = rr * lerp(.62, 1., float(smooth(.06, .15, np.linalg.norm(p - K.ball['c'] - K.ball['d'] * K.ball['R']) / H)))
        y_ = (p[1] - hc[1]) / H; nm = 'ink' if inkh(y_, z) else 'seal' if redz(a, z) else 'white'
        if nm != 'ink': K.hug(p, (n[0] * .25, -.22 * q, -1), n, .054 * kk * H, .0135 * kk ** .7 * H, nm, 'head', 'cov', .0015, .003 + .001 * (nm == 'seal'), .07, mirror=not mid, m=7, nx=3)
for i, (z, a, L_) in enumerate(((-.050, 0, .100), (-.058, .30, .085), (-.080, 0, .110), (-.085, .32, .090))): p, n = K.hit(h(0, 0, z), V(np.sin(a), np.cos(a), -.15), .4); mid = a < .02; p[0] *= not mid; K.quill(p - n * .010, (n[0] * .30, -.18 - .1 * a, -1), n, L_ * H, .0135 * H, 'seal', 'head', 'drop', bend=-.10, camber=.45, mirror=not mid, m=9)
# ---- neck: brushed ink in front that runs out in single strokes, white behind
inka = pch([0, .22, .34, .50, .75, 1.], [0., .0, .55, 1.25, 1.85, 2.15]); jit = np.random.default_rng(7)
for i, t in enumerate(np.linspace(.975, .10, 37)):
    k = int(t * 79); T_ = unit(nl[min(79, k + 1)] - nl[max(0, k - 1)]); fr = np.cross(X_, T_); m_ = 9; sz = lerp(1.35, .82, smooth(.10, .60, t))
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(nl[k], fr * np.cos(a) + X_ * np.sin(a), .4); p[0] *= not mid
        if np.linalg.norm(p - hc) < .098: continue
        if t > .86 and a < float(inka(t)) + .15: continue
        ia = float(inka(t)) + jit.uniform(-.22, .22)
        if t > .24 and a < ia - .42:   # velvet: short black strokes that lie flat
            K.hug(p, -T_, n, .072 * sz, .0190 * sz, 'velvet', nb_(t), 'cov', .0015, .003, .06, mirror=not mid, m=6, nx=3); continue
        nm = 'ink' if a < ia - .12 and t > .24 else 'inkw' if a < ia + .12 and .24 < t < .80 else 'white'; K.hug(p, -T_, n, .094 * sz, .0175 * sz, nm, nb_(t), 'lance' if t > .3 else 'cov', .003, .008, .22, mirror=not mid, m=7, nx=3)
# ---- body: long soft feathers in even rows
P0, P1 = c + fw * .30, T0 + fw * .02
for i in range(14):
    q = i / 13; o = lerp(P0, P1, q); sz = lerp(1.05, .72, smooth(.55, 1., q)); m_ = 13 if q < .75 else 10
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        dr = up * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid
        if q < .25 and np.linalg.norm(np.cross(p - NL[0], unit(NL[1] - NL[0]))) < .125 and (p - NL[0]) @ (NL[1] - NL[0]) > .02: continue
        K.hug(p, -fw + X_ * jit.uniform(-.10, .10), n, .165 * sz * jit.uniform(.88, 1.14), .042 * sz, 'soft', 'chest' if q < .35 else 'spine' if q < .65 else 'hips', 'cov', .004, .014, .20, mirror=not mid, m=8, nx=3)
# ---- the wings: one fan in two halves. u runs along the arm, 0 at the back, 1 at the fingertips; every pleat is two flat facets, so the folds stay sharp
O_ = V(0, 1.40, .02); U_ = unit(V(0, 1, -.16)); n_ = unit(np.cross(X_, U_)); Uk = [0, .30, .62, 1.]; AX, AY, PHI, LEN = pch(Uk, [.080, .175, .175, .026]), pch(Uk, [-.130, -.060, .070, .135]), pch(Uk, [-95, -44, 20, 91.2]), pch(Uk, [.80, 1.02, 1.14, 1.20])
swp = lambda x, y=0.: -.17 * np.abs(x) ** 1.5 - .62 * np.maximum(-y - .02, 0) ** 1.10; root = lambda u: O_ + X_ * float(AX(u)) + U_ * float(AY(u)) + n_ * float(swp(AX(u), AY(u))); wd = lambda u: (np.cos(rad(float(PHI(u)))), np.sin(rad(float(PHI(u))))); wb = lambda u: 'waR' if u < .30 else 'wbR' if u < .62 else 'wcR'
def fan(u, r, off):
    dx, dy = wd(u); x = float(AX(u)) + dx * r; y = float(AY(u)) + dy * r; return O_ + X_ * x + U_ * y + n_ * (swp(x, y) + off)
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', (c + fw * .10 + up * .10 + X_ * .12) * m_); B('wb' + s_, 'wa' + s_, root(.30) * m_); B('wc' + s_, 'wb' + s_, root(.62) * m_)
b.cap('chest', c + fw * .08 + up * .06 + X_ * .09, root(.12), .105, .070, .09)
for i in range(12): a, e_ = i / 12, (i + 1) / 12; b.slab(wb((a + e_) / 2), root(a), root(e_), lerp(.075, .034, a), lerp(.075, .034, e_), n_, .60, .05 if i < 3 else .02)
def pleats(N, k, amp, off, pal_, m=12, r0=.0, u0=0., u1=1., tipd=.055, sg=1):
    for i in range(2 * N):
        ua, ub = lerp(u0, u1, i / (2 * N)), lerp(u0, u1, (i + 1) / (2 * N)); up_a = i % 2; t = np.linspace(0, 1, m); G = []
        for u_, hi in ((ua, up_a), (ub, 1 - up_a)): L_ = float(LEN(u_)) * k * (1. if hi else 1 - tipd); G.append(np.stack([fan(u_, r0 + (L_ - r0) * q, off + (amp if hi else -amp) * (.25 + .75 * q)) for q in t]))
        X = np.array([1., 0.]) if not up_a else np.array([0., 1.]); K.grid(np.stack(G), t, X, n_ * sg, pal_, wb((ua + ub) / 2), True, True, .0022)
pleats(15, 1., .038, 0., 'paper'); pleats(12, .56, .030, .052, 'paper2', m=9); pleats(12, .56, .030, -.052, 'paper2', m=9, sg=-1)
for sg in (1, -1):   # where paper turns back into bird: soft coverts over the arm
    for r, (cnt, L_, w, z_) in enumerate(((17, .30, .040, .082), (15, .21, .036, .088), (13, .14, .032, .086))):
        for i in range(2, cnt): u = (i + .5 * (r % 2)) / cnt; dx, dy = wd(min(1., u)); d = X_ * dx + U_ * dy; K.quill(root(u) - d * (.030 + .030 * r) + n_ * sg * (z_ - .040 * u - .010 * r + .010), d, n_ * sg, L_ * lerp(1.05, .80, u), w, 'soft', wb(u), 'cov', bend=-.10, camber=.24, m=8, nx=3, back=False)
# ---- tail: a small folded fan, and the two long wind plumes that fall from the back
td = unit(-fw * .92 - V(0, .30, 0)); tn = unit(np.cross(td, X_)); tn = tn if tn[1] > 0 else -tn
for i in range(5):
    for hi in (0, 1):
        a0, a1 = rad(9.5 * (i + .5 * hi)), rad(9.5 * (i + .5 * hi + .5)); t = np.linspace(0, 1, 9); G = np.stack([np.stack([T0 + fw * .05 + (td * np.cos(a) + X_ * np.sin(a)) * (.46 - .02 * i) * (1 if hh else .95) * q + tn * (.018 if hh else -.018) * (.3 + .7 * q) for q in t]) for a, hh in ((a0, 1 - hi), (a1, hi))]); K.grid(G, t, np.array([0., 1.]) if not hi else np.array([1., 0.]), tn, 'tailp', 'tail0', True, True, .0022)
for sg in (1, -1):
    for r, (L_, w) in enumerate(((.24, .042), (.16, .036))):
        for i in range(4): a_ = rad((i + .5 * r) * 13); mid = i + r == 0; K.quill(T0 + fw * .07 + X_ * .012 * i + tn * sg * (.026 + .010 * r), td * np.cos(a_) + X_ * np.sin(a_), tn * sg, L_, w, 'soft', 'tail0', 'cov', bend=-.06, mirror=not mid, m=8, nx=3, back=False)
def ribbon(P, w, tw, pal_, bone, m=40):
    t = np.linspace(0, 1, m); C = bez([V(*p) for p in P], t); T = unit3(np.gradient(C, axis=0)); n0, n1 = [unit(V(*q)) for q in tw]; N_ = np.array([lerp(n0, n1, smooth(.1, .9, q)) for q in t]); N_ = unit3(N_ - T * (T * N_).sum(1)[:, None]); Q = np.cross(T, N_); W = PROF['ribbon'](t) * w; X = np.linspace(-1, 1, 5); K.grid(np.stack([C + Q * (W * x)[:, None] + N_ * (.25 * W * (.5 - x * x))[:, None] for x in X]), t, X, N_.mean(0), pal_, bone, False, True, .0022)
RN = ((.45, .35, .82), (.30, .60, .74))
ribbon([T0 + V(.03, -.02, .02), V(.06, .82, -.62), V(.20, .28, -.74), V(.62, .22, -.70), V(.92, .60, -.62), V(1.20, .74, -.62), V(1.52, .46, -.70)], .066, RN, 'ribbon', 'tail0', m=56)
ribbon([T0 + V(-.02, -.03, .02), V(.0, .72, -.54), V(.06, .10, -.62), V(.44, .02, -.56), V(.72, .34, -.48), V(.92, .42, -.48), V(1.14, .20, -.54)], .046, RN, 'ribbon', 'tail0', m=48)
# ---- legs: thin, dark, jointed like bamboo
LEG = [c - fw * .02 - up * .10 + X_ * .085, V(.108, .975, .130), V(.104, .560, -.020), V(.100, .046, .030)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for nm_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(nm_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .105, .070, .06); b.cap('bbR', LEG[1], lerp(LEG[1], LEG[2], .55), .072, .026, .04); b.cap('bbR', lerp(LEG[1], LEG[2], .5), LEG[2], .026, .0185, .03); b.ell('bcR', LEG[2], [.0265, .034, .0300], .018); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .0205, .0165, .014); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .0165, .0195, .014)
for a, l, r in ((-32, .165, .0125), (2, .205, .0135), (36, .160, .0125), (180, .085, .0110)):
    d = V(np.sin(rad(a)), 0, np.cos(rad(a))); g = lambda t, y: V(LEG[3][0], y, LEG[3][2]) + d * l * t; J = [g(.03, .032), g(.38, .024), g(.72, .017), g(1., .013)]
    for i in range(3): b.cap('bdR', J[i], J[i + 1], r * (1.12 - .13 * i), r * (.99 - .13 * i), .008)
    for t in (.38, .72): b.ell('bdR', g(t, .022 - .006 * (t > .5)), V(1.15, 1.0, 1.05) * r * (1.12 - .16 * (t > .5)), .005)
    K.hard2([J[3] - d * .008, J[3] + d * .018 + V(0, .003, 0), J[3] + d * .040 - V(0, .008, 0)], [.0098, .0080, .0008], 'claw', 'bdR', n=9, seg=8)
tl = [LEG[0], LEG[1], lerp(LEG[1], LEG[2], .50)]; TL = catmull(tl, 40); BB = K.base; K.base = b.arrays()
for i in range(13):
    t = i / 12; k = int(t * 39); T_ = unit(TL[min(39, k + 1)] - TL[max(0, k - 1)]); s0 = unit(np.cross(T_, V(0, 0, 1))); f0 = np.cross(s0, T_)
    for j in range(9):
        a = 2 * PI * (j + .5 * (i % 2)) / 9; dr = s0 * np.cos(a) + f0 * np.sin(a)
        if t < .2 and dr[0] < -.5: continue
        p, n = K.hit(TL[k], dr, .3); K.hug(p, T_, n, lerp(.115, .070, t), lerp(.032, .016, t), 'soft', 'baR' if t < .45 else 'bbR', 'cov', .002, .006, .16, m=7, nx=3)
K.base = BB; K.lay()
# ---- skin under it all: white, ink where the ink is, dark legs with fine rings
def inkn(A, N, q, P):
    d, k = cKDTree(nl).query(A); t = k / 79.; T_ = unit3(np.gradient(nl, axis=0))[k]; fr = np.cross(X_, T_); D = A - nl[k]; a = np.arctan2(np.abs(D[:, 0]), (D * fr).sum(1)); w = smooth(.10, -.10, a - inka(t)) * (t > .22) * (A[:, 1] > 1.52); hd = np.linalg.norm(A - hc, axis=1) < .125; return np.where(hd, smooth(.006, -.006, q[:, 1] - np.interp(q[:, 2], [-.12, -.05, .03, .09, .20], [-.092, -.054, -.016, .024, .050])), w), INK, 0.
def redn(A, N, q, P): a = np.arctan2(np.abs(q[:, 0]), q[:, 1] + .004); return smooth(.04, -.04, a - np.interp(q[:, 2], [-.10, -.05, .02, .075, .115, .19], [.0, .55, .82, .92, 1.45, 1.45])) * (np.linalg.norm(A - hc, axis=1) < .16) * (q[:, 1] > 0), '#b81c30', 0.
def legs(A, N, q, P): return smooth(.70, .64, A[:, 1]) * (A[:, 1] < .9), mix(hexc('#23262b'), hexc('#4a5058'), smooth(-.2, .8, N[:, 2]))[:], 0.
def rings(A, N, q, P): y = A[:, 1]; return .55 * smooth(.35, .0, np.abs((y / .026) % 1 - .5)) * smooth(-.1, .5, N[:, 2]) * (y < .60) * (y > .05), '#0f1114', 0.
K.coat(WHITE, '#f2f7fb', '#d5e4f0', 'feather', .045, marks=[redn, inkn, K.m_lid('#0a0c12', .004, .012, .6), legs, rings], sizef=lambda p: np.where(p[:, 1] < .62, .020, np.where(np.linalg.norm(p - hc, axis=1) < .2, .015, np.where(p[:, 1] > 1.52, .022, .040))), tone=.08, gap=.25)
K.shade = (.66, .76, .92)
# ---- pose: the dance. Standing on the left leg, the right one drawn up, head bowed and turned to you
K.pose = dict(hips=[0, 0, 0], neck=[.02, .0, 0], neck1=[.02, -.02, 0], neck2=[.06, -.06, .02], head=[.22, -.06, .06], baL=[0, 0, -.115], bdL=[0, 0, .115], baR=[-.90, 0, .05], bbR=[-1.12, 0, 0], bcR=[2.10, 0, 0], bdR=[1.15, 0, 0], tail0=[0, 0, 0]); K.alive = .04; K.save(tris=50000)
