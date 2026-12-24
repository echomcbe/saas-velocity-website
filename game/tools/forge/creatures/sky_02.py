"""SKY 2. COLIBRISK, the bird that lives between two seconds.
Power: the beat of its wings, it whips the air into a whirlwind of eight rings that carries it, Eight Times Round.

One idea: it is so fast that a whole day fits between two beats of its wings, and all the light of that day is still hanging in the air behind it.
Real animal, still readable at once: a hummingbird, by the drop of a body that hangs upright on the spot, the needle, the shining throat and wings that are all hand. Everything else is invented.
Habitat in the design: it hovers over the flowers of the Bloomvale from the first light to the last. So its throat is the sunrise itself, with the sun coming up over the horizon of its breast, and its wings carry the hours.
Its story in its body: only one pair of wings is here, at noon. Where it beat a moment ago it is still morning gold, before that sunrise coral, then rose, then violet, then night: after-images of light that hang free in the air, each one simpler and smaller, until only a stroke is left. In front of the needle a splash of nectar has burst and stands still, because the next second has not come yet.
Its ring: the hours themselves, and the air it has set turning. They stand round it in one circle, from noon at the top down to night on both sides, and light drifts off them like the last shine of a sparkler.
What cannot be: hours that hang in the air, drops that do not fall, a body that runs out into two endless ribbons of evening light.
Motif: the drop. Big: the body and every blade of the wings. Medium: crown, throat, hind feathers. Small: the frozen nectar.
Colour: emerald and turquoise body, one single bright sunrise (gold, coral, rose) in the throat, and the same sunrise again, softer, in the after-images. Light sits in the throat and in the ends of things."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from skywind import Air
GLOW = '#8fd8ff'
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians
PROF = {k: pch(*v) for k, v in dict(
    prim=([0, .08, .30, .55, .80, .94, .985, 1], [.30, .62, .98, 1., .74, .42, .22, .02]),
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    petal=([0, .15, .45, .72, .90, .97, 1], [.40, .74, 1., .98, .66, .34, .03]),
    drop=([0, .15, .40, .66, .88, 1], [.30, .66, 1., .82, .34, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    tail=([0, .12, .50, .80, .93, .98, 1], [.32, .52, .86, 1., .74, .40, .04])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]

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
        if p['rim'] and p.get('lead'): r_ = np.maximum(smooth(.60, .74, x) * smooth(.20, .45, t), smooth(.80, .88, t + .08 * x * x)); c = mix(c, hexc(p['rim']), r_ * p['lead']); e = e * (1 - r_ * p['lead'])[:, None]
        return c, h, r, e
    def _skin(s, P, N):
        hd = (np.linalg.norm(P - s.hc, axis=1) < .30); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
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
class Blur(Plume):
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob); art = p.get('art')
        if art == 'dawn':   # one sunrise across all feathers of the throat: the sun, its rays, and its path of light below the horizon
            D = np.c_[np.abs(P[:, 0]), P[:, 1:]] - SUN; al = D @ ax; la = np.abs(D[:, 0]); d = np.hypot(la, np.where(al > 0, al * 1.5, al)); d0 = np.hypot(la, al); an = np.arctan2(la, -al); ry = np.cos(an * 9.) * smooth(.06, .14, d) * smooth(.34, .2, d) ; q = np.clip(d / .40 - .045 * ry, 0, 1); c = ramp(SUNRISE, q); sun = .85 * smooth(.105, .0, d0) ** 1.3; c = mix(c, hexc('#fff0b0'), sun)
            c = c * (1 - .34 * smooth(.42, .04, t))[:, None]; c = mix(c, c * .72, .8 * smooth(.88, .98, np.maximum(x, smooth(.6, 1., t) * x + .0)) * (1 - sun)); e = c * (.10 + .55 * smooth(.22, .03, d) + .30 * smooth(.6, 1., t) * smooth(.30, .12, d))[:, None]
        if art == 'hour':   # light that stayed behind: pale where it comes out of nothing, full colour at the blade, a bright edge
            a, z, l = [mix(hexc(q), hexc('#f6ecff'), k * p['age']) for q, k in zip(p['hour'], (.45, .30, .20))]; st = noise3(np.c_[x * 7., t * 1.6, np.full(len(t), p['seed'])], 1., 2) - .5; c = mix(mix(np.tile(l, (len(t), 1)), a, smooth(.0, .30, t)), z, smooth(.38, .92, t)); c = c * (1 + .22 * st)[:, None]; rm = np.maximum(smooth(.80, .95, x), smooth(.955, .985, t)); c = mix(c, l, .85 * rm); e = c * ((.16 + .30 * rm + .16 * smooth(.7, 1., t)) * (1 + .25 * p['age']))[:, None]
        if art == 'hind': k = np.clip(((c0 - P) @ fw - .16) / .62 + .16 * (t - .5), 0, 1); u_ = smooth(.2, -.5, (P - c0) @ up / .15) * smooth(.45, .1, k); c = mix(ramp(['#0f8f92', '#1ea0b4', '#3b76e2', '#7a55e6', '#b455dc'], k), hexc('#dffff2'), .8 * u_) * (1 - .30 * smooth(.45, .02, t))[:, None]; c = mix(c, hexc('#e6c8ff'), .55 * smooth(.80, .98, np.maximum(x, smooth(.7, 1., t))) * smooth(.1, .5, k)); e = c * (.22 * smooth(.35, 1., k) * smooth(.3, 1., t))[:, None]
        if art == 'even': c = ramp(EVEN, np.clip(t, 0, 1)); st = np.abs(x - .5) * 2; c = mix(c, hexc('#fff0d8'), .75 * smooth(.80, .95, st)); c = c * (1 - .20 * smooth(.0, .12, np.abs(st - .30) - .02) * 0)[:, None]; e = c * (.08 + .34 * smooth(.30, 1., t) + .25 * smooth(.80, .95, st))[:, None]
        return c, h, r, e
K = Blur('sky_02'); b = K.b; B = b.bone; X_ = V(1, 0, 0)
SUNRISE = ['#fff3bd', '#ffdc72', '#ffab4a', '#ff6f56', '#f43f86', '#b63cc4', '#5a3fd0', '#24409e']; EVEN = ['#7a55e6', '#b455dc', '#e84fb4', '#ff5f92', '#ff8060', '#ffb45c', '#ffe08a', '#fff6cf']
def pal(n, c, bars=None, under=0., tip=None, vane=20, edgec=None, lead=0., art=None, **k): K.pal(n, c, **k); K.pals[n].update(bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead, art=art)
pal('back', ['#06304a', '#0b6c7c', '#18b79a'], barbs=.35, under=.30, edgec='#5a63e8', vane=0); pal('head', ['#06304a', '#0c7480', '#1cc0a0'], barbs=.2, under=.35, edgec='#5a63e8', vane=0); pal('flank', ['#0b6c7c', '#1fbfa2', '#8cf0cf'], barbs=.35, under=.22, edgec='#4ec3e8', vane=0); pal('belly', ['#2fb8a4', '#7eeccd', '#c4ffe6'], barbs=.15, under=.12, vane=0, glow=(.02, .10))
pal('hind', ['#0b6c7c', '#1a93a8', '#3f6fe0', '#8a50e0', '#e050b8', '#ff8a74'], barbs=.2, art='hind', vane=0)
pal('prim', ['#7fb4ea', '#cfe9ff', '#f6fcff', '#ffffff'], barbs=.3, under=.20, rib='#ffffff', edgec='#9fdcff', vane=0, rim='#ffffff', rimw=.06, glow=(.02, .12)); pal('sec', ['#7fb4ea', '#d6eeff', '#ffffff'], barbs=.3, under=.30, rib='#ffffff', edgec='#9fdcff', vane=0); pal('wcov', ['#0b6c7c', '#1fbfa2', '#7fe8e0', '#d9f6ff'], barbs=.25, under=.36, edgec='#8cc8ff', vane=0); pal('wcov2', ['#06304a', '#0b6c7c', '#1cc0a0'], barbs=.25, under=.36, edgec='#5a63e8', vane=0)
pal('dawn', ['#ffab4a'], art='dawn', vane=0, rough=.40); pal('even', ['#17a9a0'], art='even', vane=0, rough=.5)
HOURS = [('#ffe08a', '#ffb52e', '#fff7d6'), ('#ffb27a', '#ff6a3a', '#ffe9cf'), ('#ff9ab4', '#f23a86', '#ffe0ea'), ('#c79af4', '#8a35e0', '#f0dfff'), ('#8f9cf2', '#3536b8', '#dfe6ff')]
for i, q in enumerate(HOURS): pal(f'hour{i}', [q[0]], art='hour', vane=0, rough=.5); K.pals[f'hour{i}'].update(hour=q, seed=i * 3.7, age=i / 4)
pal('silver', ['#ffffff', '#e8f3ff', '#c9b8ff'], vane=0, glow=(.45, .35), rough=.4); pal('beak', ['#241a66', '#3a2a9c', '#8a3fc4', '#ff8a5e', '#ffe08a'], vane=0, rough=.36, glow=(.0, .35)); pal('crown', ['#1cc0a0', '#ff6a56', '#ff9a4a', '#ffd468', '#fff3bd'], vane=0, rim='#fff6cf', rimw=.06, glow=(.0, .50), rough=.45); pal('nectar', ['#ffb52e', '#ffcf5a', '#ffe9a0'], vane=0, glow=(.55, .55), rough=.25); pal('ear', ['#0c7480', '#3f6fe0', '#8a50e0', '#e050b8', '#ff9a74'], barbs=.2, vane=0, rim='#ffd9b0', rimw=.06, glow=(.0, .30))

# ---- body: one drop, hanging upright in the air, that runs out into light
PIT = 50; c = V(0, 1.66, 0); c0 = c; R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.16; hc = c + fw * .47 + V(0, .055, .085); T0 = c - fw * .66 + up * .10; T1 = c - fw * .36 + up * .015; N0 = c + fw * .28; K.H, K.hc, K.S, K.L = H, hc, 1.6, .4; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .20); B('spine', 'hips', c); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.08) * H); B('jaw', 'head', hc + V(0, -.06, .08) * H); B('tail0', 'hips', T1)
b.ell('spine', c - fw * .02, [.178, .178, .310], .08, R_); b.ell('chest', c + fw * .13 - up * .045, [.196, .196, .215], .09, R_); b.cap('hips', c - fw * .16, T1, .148, .088, .10); b.cap('tail0', T1, T0, .088, .026, .06); b.cap('neck', N0, hc + V(0, -.02, -.02), .165, .135, .09)
# ---- head: a clear round shape, drawn out forward into the needle
e, cc = K._e, K._c; h = K.h
e('head', (0, .010, -.025), (.140, .126, .160), .05); e('head', (.046, -.038, .032), (.084, .080, .108), .05); K.nz = .4
from eyes import alive
from fairykit import gleam
def eyepaint(x, y):
    """A flower that opens while you look: petals of gold round the dark, coral, then violet, and a ring of light."""
    S = x.shape; dx, dy = x + .05, y + .02; r = np.hypot(dx, dy) / .95; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 12., 3) - .5).reshape(S)
    pet = .70 + .200 * np.abs(np.cos(an * 4.)) ** .6; q = np.clip((r - .45) / (pet - .45), 0, 1.6); C = ramp(['#ffe9a0', '#ffc244', '#ff7a48', '#ea3a8a', '#8a35cc', '#3f2aa4', '#241a70'], np.clip(q.ravel() / 1.5 + .06 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .5 * st)[..., None]; C = mix(C, hexc('#ffe9b0'), .55 * smooth(.05, .0, np.abs(r - pet)) * smooth(.9, .3, y))
    C = mix(C, hexc('#0b0a26'), smooth(.475, .435, r + .008 * st)); C = mix(C, hexc('#120d34'), smooth(.94, 1.0, r)); E = C * (.34 * smooth(.40, .48, r) * smooth(.98, .8, r) * smooth(.5, -.5, y))[..., None]; C = C * (1 - .15 * smooth(-.05, .75, y))[..., None]
    return gleam(*alive(C, C * .04 + E, x, y, iris=(-.05, -.02, .95), pupil=(.455, .455), calm=.6, glow=.6, top=.62, light=(-.28, .33), glint=0.), x, y, at=(-.28, .29), size=(.095, .125), k=.62)
K.eyeball((.118, .006, .066), (.90, .04, .43), 6, .076, 1.42, [(-1.02, -.10), (-.80, .34), (-.32, .60), (.24, .63), (.76, .42), (1.05, .02), (.84, -.48), (.36, -.78), (-.22, -.80), (-.76, -.54)], sink=-.004, hollow=(1.6, 1.45, .75), lift=.40, rim=(.0060, .0105), paint=eyepaint)
b.cap('head', h(.048, .074, .125), h(.128, .084, .030), .010 * H, .009 * H, .065 * H); cc('head', (0, .006, .080), (0, -.010, .200), .078, .030, .05); cc('head', (0, -.010, .200), (0, -.013, .300), .030, .0165, .03); K.freeze()
# ---- the needle: a long soft curve, night at the face and first light at the tip
bz = lambda z, o: h(0, -.008 - .110 * (max(z - .14, 0) / .80) ** 2 + o * lerp(1., .2, (z - .12) / .80), z); zz = np.linspace(.12, .92, 9)
K.hard2([bz(z, .0050) for z in zz], np.array([.0250, .0225, .0178, .0148, .0126, .0106, .0086, .0062, .0018]) * H, 'beak', 'head', mirror=False, n=44, seg=12, up=(1, 0, 0)); K.hard2([bz(z, -.0100) for z in zz * .985], np.array([.0200, .0170, .0140, .0118, .0102, .0088, .0072, .0052, .0014]) * H, 'beak', 'jaw', mirror=False, n=44, seg=12, up=(1, 0, 0))
# ---- the nectar: it has burst at the tip, and there it stands
def drop(o, r, bone, d=None, st=1., pal_='nectar', m=12, k=14):
    d = unit(V(0, 1, 0) if d is None else d); a = unit(np.cross(d, V(1, .1, .3))); q = np.cross(d, a); t = np.linspace(0, 1, m); ph = np.linspace(0, 2 * PI, k + 1); z = -np.cos(PI * t); w = np.sin(PI * t) * (1 - (.30 * (st - 1)) * np.clip(z, 0, 1)); zz_ = np.where(z > 0, z * st, z); G = np.stack([o + r * (d * zz_[:, None] + (a * np.cos(f) + q * np.sin(f)) * w[:, None]) for f in ph]); K.grid(G, t, np.linspace(0, .9, k + 1), G - o, pal_, bone, False, False, 0.)
TIP = bz(.92, 0.); DB = unit(TIP - bz(.84, 0.)); s1 = unit(np.cross(DB, V(0, 1, 0))); u1 = np.cross(s1, DB); drop(TIP + DB * .020, .030, B('orb0', 'head', TIP))
for i, (a, R, r, z) in enumerate(((84, .115, .017, .045), (38, .098, .012, .075), (-14, .120, .015, .050), (-70, .100, .012, .070), (-128, .118, .016, .040), (176, .098, .011, .080), (128, .122, .013, .055), (60, .175, .008, .10), (-40, .180, .007, .105), (-150, .172, .008, .095))): d = s1 * np.cos(rad(a)) + u1 * np.sin(rad(a)); o = TIP + DB * z + d * R; drop(o, r, B(f'orb{i + 1}', 'head', o), -d - DB * .3, 1.7, m=9, k=10)
# ---- the throat: a sunrise. Ordered rows of petals, all painted with one sky
A0, A1 = hc + V(0, -.01, .055) * H, c + fw * .045; ax = unit(A1 - A0); F_ = unit(np.cross(X_, ax)); F_ = F_ if F_[2] > 0 else -F_; wide = pch([0, .12, .34, .55, .78, 1.], [.70, 1.10, 1.50, 1.28, .78, .06]); NR = 14; SUN = K.hit(lerp(A0, A1, .70), F_, .5)[0]
for r_ in range(NR):
    q = r_ / (NR - 1); o = lerp(A0, A1, q * .95); am = float(wide(q)); sz = lerp(.62, 1.10, smooth(0, .55, q)); n_ = max(1, int(round(am / (.165 * sz ** .5)))); da = am / n_
    for j in range(n_ + 1):
        a = (j + .5 * (r_ % 2)) * da
        if a > am + .02: continue
        p, n = K.hit(o, F_ * np.cos(a) + X_ * np.sin(a), .5); mid = a < .02; p[0] *= not mid; K.hug(p, ax + X_ * .45 * np.sin(a) * (not mid), n, .084 * sz, .0390 * sz, 'dawn', 'neck' if q < .55 else 'chest', 'petal', .005, .009, .30, mirror=not mid, m=8)
for i, (q, L_) in enumerate(((.17, .20), (.25, .28), (.33, .34), (.41, .29), (.49, .21))): a = float(wide(q)) + .03; p, n = K.hit(lerp(A0, A1, q * .95), F_ * np.cos(a) + X_ * np.sin(a), .5); K.quill(p - n * .010, ax * .60 + X_ * .62 - F_ * .55, n, L_, .034, 'ear', 'neck', 'drop', bend=.10, camber=.30, m=11)
# ---- crown and nape: smooth in front of the eye, small scales behind it that stream back
for r_ in range(12):
    q = r_ / 11; z = lerp(.120, -.150, q); rr = lerp(.72, 1.15, smooth(0, .5, q))
    for j in range(10):
        a = .27 * (j + .5 * (r_ % 2)) / rr ** .4
        if a > np.interp(z, [-.10, -.03, .02, .12], [2.05, 1.60, .74, .42]): continue
        p, n = K.hit(h(0, -.005, z), V(np.sin(a), np.cos(a), 0), .4); mid = a < .02; p[0] *= not mid; e_ = np.linalg.norm(p - K.ball['c'] - K.ball['d'] * K.ball['R']) / H
        if e_ < .108: continue
        K.hug(p, (n[0] * .30, -.25 * q, -1), n, .074 * rr ** .85 * H, .0230 * rr ** .5 * H, 'head', 'head', 'petal', .002, .0045, .13, mirror=not mid, m=7)
# a small crown, rooted between the scales: seven rays that lean back
for i, (a, L_, w) in enumerate(((0, .215, .0235), (.30, .185, .0215), (.60, .150, .0190), (.90, .115, .0165))):
    p, n = K.hit(h(0, 0, -.062 - .016 * i), V(np.sin(a), np.cos(a), -.12), .4); mid = a < .02; p[0] *= not mid; d = unit(V(n[0] * .72, .86, -.62 - .10 * i)); K.quill(p - n * .020, d, V(0, .45, 1.), L_ * H, w * H, 'crown', 'head', 'drop', bend=-.12, camber=.42, mirror=not mid, m=12)
    for k in (-1, 1):   # scales close over the roots
        if mid and k < 0: continue
        p2, n2 = K.hit(p + V(.016 * k, 0, .026) * H, n, .3); K.hug(p2, (n2[0] * .30, .10, -1), n2, .070 * H, .0200 * H, 'head', 'head', 'petal', .004, .014, .16, m=7)
# ---- body: even rows from nape to tail; behind the hips the feathers let go and turn into streaks of evening light
BL = catmull([c + fw * .36, c + fw * .10, T1, T0 - fw * .02], 100); jit = np.random.default_rng(4)
for i in range(22):
    q = i / 21; k = int(q * 99); o = BL[k]; T_ = -unit(BL[min(99, k + 1)] - BL[max(0, k - 1)]); u_ = unit(np.cross(T_, X_)); u_ = u_ if u_ @ up > 0 else -u_; ho = smooth(.46, .95, q); sz = lerp(1., .86, ho); m_ = 16 if q < .62 else 11 if q < .84 else 8
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        dr = u_ * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid; th = a / PI; gq = (p - A0) @ ax / np.linalg.norm(A1 - A0)
        if np.linalg.norm(p - hc) < .20 or (-.1 < gq < .98 and PI - a < float(wide(np.clip(gq / .95, 0, 1))) * .84): continue
        L_ = .118 * lerp(1., 2.4, ho); pn = 'hind' if ho > .05 else 'back' if th < .52 else 'flank' if th < .72 else 'belly'
        if ho > .62: K.quill(p - n * .012, -T_ + n * .05, n, L_ * jit.uniform(.85, 1.15), .030, pn, 'tail0', 'drop', bend=.10, side=jit.uniform(-.08, .08), camber=.30, mirror=not mid, m=9, nx=3)
        else: K.hug(p, -T_ + X_ * jit.uniform(-.10, .10), n, L_ * jit.uniform(.88, 1.14), .0345 * sz, pn, 'chest' if q < .30 else 'spine' if q < .50 else 'hips', 'cov', .004, .009 + jit.uniform(0, .006), .20, mirror=not mid, m=8, nx=3)
# ---- the wings that are here: all hand, high over the back, white with noon
SH = c + fw * .15 + up * .07 + X_ * .13
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'chest', SH * V(q, 1, 1))
def wing(bone, S, an, dz, k):
    D = unit(V(np.cos(rad(an)), np.sin(rad(an)), dz)); n = V(-.22, .06, 1); n = unit(n - D * (n @ D)); q = np.cross(D, n); q = q if q[1] < 0 else -q; W_ = S + D * .20 * k; sd = 1. if np.cross(D, n) @ q > 0 else -1.
    b.slab(bone, S - D * .05, W_, .070 * k, .030 * k, n, .55, .05); at = lambda a: D * np.cos(rad(a)) + q * np.sin(rad(a))
    for i in range(9): t = i / 8; K.quill(W_ - D * .014 * i * k - n * .0045 * i, at(-2 + 40 * t ** 1.2), n, (1.18, 1.12, 1.02, .90, .77, .65, .55, .47, .40)[i] * k, (.048, .057, .062, .063, .062, .058, .054, .050, .046)[i] * k, 'prim', bone, 'prim', bend=-.05, side=sd * .16, camber=.18, twist=-sd * .20, lead=.8 if sd > 0 else 1.1, trail=1.1 if sd > 0 else .8, m=15)
    for i in range(4): t = i / 3; K.quill(lerp(W_ - D * .13 * k, S + D * .01, t) - n * (.044 + .004 * i), at(44 + 30 * t), n, (.33, .30, .27, .24)[i] * k, .046 * k, 'sec', bone, 'cov', side=sd * .05, camber=.16, twist=-sd * .16, m=9)
    for sg in (1, -1):
        for r, (cnt, L0, L1, w, a0, a1, pn) in enumerate(((9, .42, .19, .036, 0, 58, 'wcov'), (8, .24, .13, .033, 3, 66, 'wcov2'), (6, .14, .10, .030, 8, 74, 'wcov2'))):
            for i in range(cnt): t = i / (cnt - 1); K.quill(lerp(W_ + D * .010 * k, S + D * .02, t ** .9) + n * sg * (.012 + .009 * r + .016 * t) * k, at(lerp(a0, a1, t)), n * sg, lerp(L0, L1, t) * k, w * k, pn, bone, 'petal', bend=-.03, side=sd * sg * .06, camber=.22, m=8, back=False)
    for r in range(3):
        for i in range(5): t = i / 4; K.quill(S + D * (-.045 + .055 * i) * k - q * (.030 - .020 * r) * k + n * (.030 - .010 * abs(r - .5)) * k, D + q * (.10 + .30 * r), n - q * (.8 - .7 * r), .120 * k, .030 * k, 'wcov2', bone, 'petal', camber=.26, m=8, back=False)
wing('waR', SH, 62, -.20, 1.12)
# ---- the wings that were here: three hours of light. They come out of the shoulder like breath, are clearest in the middle of the feather and gone before the tip
air = Air(K, ('#ffffff', '#e8f3ff', '#c6defc', '#b4c8f8'), glow=.18)
for i, (an, L_, cnt, sp, gap) in enumerate(((21, 1.30, 5, 15, .12), (-5, 1.18, 5, 15, .12), (-31, 1.02, 4, 15, .12))):
    dz = -.24 - .05 * i; o = SH + V(0, 0, -.05 - .035 * i); bn = [B(f'veil{i + 1}{s_}', 'chest', (o + X_ * .25) * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))][1]; D = unit(V(np.cos(rad(an)), np.sin(rad(an)), dz)); n = V(-.22, .06, 1); n = unit(n - D * (n @ D)); q = np.cross(D, n); q = q if (q @ V(np.sin(rad(an)), -np.cos(rad(an)), 0)) > 0 else -q; sd = 1. if np.cross(D, n) @ q > 0 else -1.
    for j in range(cnt): t = j / max(1, cnt - 1); a = rad(-2 + sp * t); d = D * np.cos(a) + q * np.sin(a); L1 = L_ * lerp(1., .50, t ** .9); K.quill(o + d * (gap - .02 * t) - n * .006 * j, d, n, L1, .056 * lerp(1.05, .82, t) * lerp(1., .80, i / 4), f'hour{i}', bn, 'prim', bend=-.05, side=sd * .16, camber=.22, twist=-sd * .16, m=15); air.part(lambda t, x, v, f_=.20 + .06 * i: np.clip(f_ + .85 * smooth(.42, .02, t) + .85 * smooth(.58 - .05 * (f_ > .3), .98, t) + .14 * x ** 2, 0, 1))
# ---- the air it has beaten into a whirlwind of eight rings, and it stands on top of it. The first ring still holds the gold of the morning, the last one is almost night
rw = np.random.default_rng(6); WT, WB = V(0, 1.20, -.30), V(-.02, .07, .02)
for i, q in enumerate((('#ffeec2', '#ffdc92'), ('#ffe0bd', '#ffc798'), ('#ffd3c8', '#ffb2a6'), ('#ffcbdc', '#f9a5c6'), ('#f0c9f0', '#d9a2ea'), ('#dccbf8', '#b9a2f0'), ('#ccd3fb', '#9fadf3'), ('#c4dcfc', '#93bbf4'))): pal(f'air{i}', ['#ffffff', *q], vane=0, glow=.20, rough=.8)
for i in range(7):
    q = i / 7; R = lerp(.80, .17, q ** .80); o = lerp(WT, WB, q ** .92) + V(.07 * np.sin(q * 5.), 0, .05 * np.cos(q * 4.) - .05); n_ = unit(V(.16 * np.sin(i * 2.4) * (1 - .5 * q), 1, lerp(.42, .04, q) + .10 * np.cos(i * 2.1))); air.ring(o, n_, R, lerp(.090, .052, q), f'ring{i + 1}', 'hips' if i < 4 else 'root', flare=.30 - .15 * q, e0=lerp(.47, .28, q), e1=lerp(.67, .55, q), edge=.12, streaks=1.4, nx=9, m=int(lerp(110, 44, q)), seed=.23 * i, pal=f'air{i}')
    a0 = unit(np.cross(n_, V(0, 0, 1))); a1 = np.cross(n_, a0)
    for j in range((4, 0, 5, 0, 4, 0, 3)[i]):   # gold drops and small feathers that the current carries
        a = 2 * PI * (j + rw.uniform(-.2, .2)) / (4, 1, 5, 1, 4, 1, 3)[i] + i; rd = a0 * np.cos(a) + a1 * np.sin(a); T_ = a1 * np.cos(a) - a0 * np.sin(a); p = o + rd * (R + rw.uniform(.03, .09)) + n_ * rw.uniform(-.06, .08)
        if j % 2: K.quill(p, T_ + n_ * rw.uniform(-.3, .3), n_ + rd * rw.uniform(-.5, .5), .150, .030, ('hour0', 'wcov', 'hour2', 'wcov')[(i + j) % 4], f'ring{i + 1}', 'petal', bend=.25, side=.12, camber=.24, mirror=False, m=9)
        else: drop(p, rw.uniform(.013, .022), f'ring{i + 1}', T_, 1.6, m=8, k=9)
# the eighth ring is the tip: it winds down to nothing before it reaches the ground
t_ = np.linspace(0, 1, 90); a_ = 2 * PI * 2.6 * t_; Rr = .205 * (1 - t_) ** .9 + .006; AIR0 = lerp(WT, WB, .84) + V(-.05, .02, -.02)
air.bone('ring8', 'root', AIR0 - V(0, .09, 0)); air.band(AIR0 + np.stack([np.cos(a_) * Rr, -.40 * t_ ** 1.05, np.sin(a_) * Rr], 1), (0, 1., 0), [.012, .050, .052, .042, .030, .004], 'ring8', e0=.24, e1=.50, edge=.20, streaks=2., nx=9, m=80, ends=(.10, .20), pal='air7')
# ---- the tail: two very long ribbons of evening light, each ends in a slow curl
def ribbon(i, P, cc, u, r0, turns, w, turn, m=110):
    """P: the way down; then one clean spiral round cc, in the plane of u and up."""
    u = unit(V(*u)); y_ = V(0, 1, 0); fi = np.linspace(-PI / 2 - .6, -PI / 2 + 2 * PI * turns, 15); rr = np.linspace(r0, r0 * .30, 15); S_ = V(*cc) + rr[:, None] * (np.cos(fi)[:, None] * u + np.sin(fi)[:, None] * y_)
    C = catmull([V(*p) for p in P] + list(S_), 900); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; t = np.linspace(0, 1, m); C = np.stack([np.interp(t * l[-1], l, C[:, k]) for k in range(3)], 1)
    from scipy.ndimage import gaussian_filter1d; C = gaussian_filter1d(C, 5., axis=0, mode='nearest')
    bone = B(f'veil{i}T', 'tail0', T0); T = unit3(np.gradient(C, axis=0)); nn = np.cross(u, y_); nn = nn * np.sign(nn @ V(.55, .15, .8)); k = smooth(.12, .50, t)[:, None]; a = V(0, .3, 1.) * (1 - k) + nn * k; a = unit3(a - T * (a * T).sum(1)[:, None]); bb = np.cross(T, a); an = rad(np.interp(t, np.linspace(0, 1, len(turn)), turn)); N_ = a * np.cos(an)[:, None] + bb * np.sin(an)[:, None]
    Q = np.cross(T, N_); W = w * pch([0, .05, .30, .62, .88, 1.], [.40, .62, .92, 1., .60, .04])(t); X = np.linspace(0, 1, 7)
    K.grid(np.stack([C + Q * (W * (2 * x - 1))[:, None] + N_ * (.22 * W * (.5 - (2 * x - 1) ** 2))[:, None] for x in X]), t, np.linspace(-1, 1, 7), N_.mean(0), 'even', bone, False, True, .0022)
ribbon(1, [T0 + fw * .06, T0 - fw * .22 + V(.02, 0, -.02), (.12, .84, -.84), (.44, .67, -.78)], (.98, .74, -.66), (1, 0, .12), .32, 1.18, .050, (0, 26, 34, 24, 30)); ribbon(2, [T0 + fw * .06, T0 - fw * .20 + V(-.02, 0, 0), (-.10, .70, -.62), (-.42, .50, -.42)], (-.92, .66, .02), (-.95, 0, .30), .30, 1.18, .046, (0, -26, -34, -24, -30))
K.lay()
# ---- skin
on = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]
def sweep(pts, w0, w1, col, a0=.0, a1=1., em=0.):
    C_ = catmull([V(*p) for p in pts], 300); tr = cKDTree(C_)
    def fn(A, N, q, P): d, j = tr.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); t = j / 299.; w = w0 * np.sin(PI * np.clip(t, 0, 1) ** .7) ** .8 + w1; m = smooth(1.2, .8, d / w); return m, col, em * m
    return fn
mask = sweep(on((-.010, .240), (-.004, .180), (.004, .110), (.006, .040), (.004, -.030), (.016, -.090)), .026, .005, '#10205e')
def cheek(A, N, q, P): d = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.085, -.085, .085)) * V(.5, 1.2, .8), axis=1); return .85 * smooth(.10, .03, d), ramp(['#ff8a5e', '#ec3f8c', '#7a45d8'], np.clip(d / .09, 0, 1)), .04
under = lambda A, N: smooth(.20, .60, -(N @ up)) * smooth(-.14, -.22, (A - hc) @ fw)
K.coat('#17ad96', '#0b6c7c', '#d6fbec', 'feather', .040, under=under, marks=[cheek, mask, K.m_lid('#0b0f3c', .004, .012, .6)], sizef=lambda p: np.where(np.linalg.norm(p - hc, axis=1) < .26, .018, .038), tone=.08, gap=.25)
K.shade = (.70, .78, 1.)
K.lift = .10; K.pose = dict(spine=[.02, 0, 0], neck=[0, .08, .03], head=[.06, .12, .08], tail0=[0, 0, 0]); K.alive = .05; 
from wonder import wonder
wonder(K, ends=[('even', .84), air.fade], into='light', flow=['even'], trace='light', colors=['#5a3fd0', '#dcebff', '#fffaf0'], power='ring3', reach=.36)
from solid import solid
solid(K)
K.save(tris=38000)
