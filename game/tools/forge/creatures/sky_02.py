"""SKY 2. COLIBRISK, the hummingbird that arrives before its own sound.

One idea: a living jewel that has just stopped dead in the air. It is already hanging still, curious, while the sound of its flight is only now catching up behind it.
Real animal: a drop of a body without a neck, a needle of a beak longer than the bird, a scaled throat shield (gorget), wings that are nearly all hand, a fanned tail held under the body as a brake, tiny feet in white puffs. Exaggerated: the beak, and four wings where a real one beats so fast that you would see four.
Habitat in the design: throat feathers overlap like flower petals and shine like the blossoms it drinks from; back feathers shift from leaf green to sky blue at every edge, as real hummingbird feathers do when the light turns; the outer tail feathers carry the white tips that sing in a dive.
Its ring: the sound it left behind. Broken crescents of pressed air follow the tail, each wider than the last, until the last one closes to a thin whole ring.
Motif: the drop. Big: the body. Medium: wing, tail and throat point. Small: every scale of the throat, the spot behind the eye.
Colour: 60 % emerald (blue on the edges), 30 % silver white (wings, belly, sound), 10 % magenta (throat, the only thing that glows)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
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
K = Plume('sky_02'); b = K.b; B = b.bone
EM, DEEP, BLUE, MAG, SIL = '#18a86b', '#0c5a44', '#2f8fe0', '#e0268c', '#dfe7ee'
def pal(n, c, bars=None, under=0., tip=None, vane=20, edgec=None, lead=0., **k): K.pal(n, c, **k); K.pals[n].update(bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead)
pal('back', ['#07372b', '#0f7a55', '#1cb574'], barbs=.45, under=.28, edgec='#2487b8', rib='#25bd84', vane=46); pal('head', ['#07372b', '#0d6d50', '#17a56c'], barbs=.2, under=.35, edgec='#2a86d6'); pal('flank', ['#0c5a44', '#189066', '#43bd90'], barbs=.45, under=.25, edgec='#3fb39c', vane=46); pal('belly', ['#9fb4c0', '#e6eef2', '#ffffff'], barbs=.2, under=.30)
pal('prim', ['#8fa6bb', '#cfdbe6', '#f1f6fa', '#ffffff'], barbs=.35, under=.25, rib='#ffffff', edgec='#b4d6f6', vane=44, rim='#ffffff', rimw=.08); pal('sec', ['#8fa6bb', '#d6e1ea', '#f6fafc'], barbs=.3, under=.35, rib='#ffffff', edgec='#b4d6f6', vane=30); pal('wcov', ['#0c5a44', '#17a06a', '#6fd0c0', '#d3e9f2'], barbs=.3, under=.40, edgec='#8cc8f0'); pal('wcov2', ['#07372b', '#0f7a55', '#1cb574'], barbs=.25, under=.40, edgec=BLUE)
pal('tail', ['#0c5a44', '#12805c', '#14506e', '#1a1c4a', '#120f2c'], barbs=.35, under=.25, rib='#39c88f', edgec='#2a62b8', vane=40); pal('tailw', ['#0c5a44', '#12805c', '#14506e', '#1a1c4a', '#120f2c'], barbs=.35, under=.25, rib='#39c88f', edgec='#2a62b8', vane=40, tip=('#f4f9fc', .80))
for i, (a, m_, z) in enumerate((('#8a0c3a', '#ff2a72', '#ff8a8e'), ('#7c0c46', '#f0207e', '#ff6aae'), ('#6a0a4e', MAG, '#ff50b0'), ('#560a58', '#c41c98', '#f060d0'), ('#3a0f66', '#8a2cd0', '#c884ff'))): pal(f'gem{i}', [a, m_, z], under=.25, vane=0, rim='#26041f', rimw=.02, lead=.92, glow=(.05, .30), rough=.34)
pal('beak', ['#3a3f4c', '#22252f', '#14151c', '#0c0c11'], vane=0, rough=.38); pal('foot', ['#3b2f3a', '#221b24'], vane=0, rough=.5); pal('puff', ['#d9e4ea', '#ffffff', '#ffffff'], barbs=.2, under=.2); pal('air', ['#8ccdf6', '#eefaff', '#8ccdf6'], vane=0, glow=.30, edgec='#6db9f0', rough=.4)

# ---- body: one drop, hanging upright in the air
PIT = 54; c = V(0, 1.62, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); X_ = V(1, 0, 0); H = .98; hc = c + fw * .46 + V(0, .045, .075); T0 = c - fw * .50 + up * .02; N0 = c + fw * .28; K.H, K.hc, K.S, K.L = H, hc, 1.6, .4; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .22); B('spine', 'hips', c); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.08) * H); B('jaw', 'head', hc + V(0, -.06, .08) * H); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .02, [.190, .185, .330], .08, R_); b.ell('chest', c + fw * .13 - up * .045, [.200, .195, .215], .09, R_); b.cap('hips', c - fw * .22 + up * .01, T0, .135, .050, .10); b.cap('neck', N0, hc + V(0, -.02, -.02), .165, .125, .09)
# ---- head: round behind, drawn out forward into the needle
e, cc = K._e, K._c; h = K.h
e('head', (0, .008, -.030), (.140, .122, .165), .05); e('head', (.050, -.040, .030), (.082, .080, .110), .05); K.nz = .4
def eyepaint(x, y):
    """Dark and wet: a warm brown iris around a very wide pupil, one soft window of sky."""
    S = x.shape; dx, dy = x + .06, y; r = np.hypot(dx, dy) / .96; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 10., 3) - .5).reshape(S)
    C = ramp(['#5a2c14', '#3a1a0e', '#140a0a'], np.clip((r.ravel() - .60) / .34, 0, 1)).reshape(*S, 3) * (1 + 1.0 * st)[..., None]; C = C * (1 - .5 * smooth(-.2, .7, y))[..., None] + hexc('#c8702a') * (.62 * np.exp(-((dx - .05) ** 2 + (dy + .62) ** 2) / .06))[..., None]
    C = mix(C, hexc('#07060b'), smooth(.74, .64, r + .015 * st)); C = mix(C, hexc('#0b0910'), smooth(.93, 1.0, r)); C = C + hexc('#3f7fae') * (.30 * np.exp(-((x - .22) ** 2 / .16 + (y - .46) ** 2 / .03)))[..., None]; g = np.hypot((x + .27) / .165, (y - .30) / .185); C = mix(C, hexc('#ffffff'), .95 * smooth(1.25, .55, g)); return C, C * .06
K.eyeball((.120, .012, .072), (.90, .04, .43), 4, .058, 1.42, [(-1., -.02), (-.80, .46), (-.32, .74), (.24, .76), (.74, .52), (1., .06), (.84, -.46), (.40, -.78), (-.18, -.82), (-.74, -.52)], sink=-.004, hollow=(1.55, 1.45, .75), lift=.42, rim=(.0060, .0095), paint=eyepaint)
b.cap('head', h(.076, .052, .135), h(.136, .066, .045), .005 * H, .008 * H, .055 * H); cc('head', (0, .006, .080), (0, -.010, .220), .078, .026, .05); cc('head', (0, -.010, .220), (0, -.013, .330), .026, .0135, .02); K.freeze()   # a slim brow line keeps the eye keen
# ---- the needle
bz = lambda z, o: h(0, -.008 - .050 * (max(z - .16, 0) / .95) ** 2 + o * lerp(1., .22, (z - .12) / .98), z); zz = np.linspace(.12, 1.10, 9)
K.hard2([bz(z, .0042) for z in zz], np.array([.0200, .0180, .0135, .0112, .0100, .0088, .0074, .0056, .0018]) * H, 'beak', 'head', mirror=False, n=44, seg=12, up=(1, 0, 0)); K.hard2([bz(z, -.0085) for z in zz * .985], np.array([.0165, .0135, .0108, .0092, .0082, .0072, .0060, .0045, .0014]) * H, 'beak', 'jaw', mirror=False, n=44, seg=12, up=(1, 0, 0))
# ---- throat shield: petals of coloured glass, in ordered rows from the chin to a point on the chest
A0, A1 = hc + V(0, -.01, .055) * H, c + fw * .100; ax = unit(A1 - A0); F_ = unit(np.cross(X_, ax)); F_ = F_ if F_[2] > 0 else -F_; wide = pch([0, .12, .34, .55, .78, 1.], [.62, 1.02, 1.44, 1.12, .52, .02]); NR = 12
for r_ in range(NR):
    q = r_ / (NR - 1); o = lerp(A0, A1, q * .93); am = float(wide(q)); sz = lerp(.62, 1.12, smooth(0, .55, q)); n_ = max(1, int(round(am / (.175 * sz ** .5)))); da = am / n_
    for j in range(n_ + 1):
        a = (j + .5 * (r_ % 2)) * da
        if a > am + .02: continue
        p, n = K.hit(o, F_ * np.cos(a) + X_ * np.sin(a), .5); mid = a < .02; p[0] *= not mid; g = min(4, int(4.6 * a / 1.42 + .35 * (1 - q))); K.hug(p, ax + X_ * .45 * np.sin(a) * (not mid), n, .080 * sz, .0375 * sz, f'gem{g}', 'neck' if q < .55 else 'chest', 'petal', .005, .008, .30, mirror=not mid, m=8)
for i, (q, L_) in enumerate(((.17, .20), (.25, .27), (.33, .315), (.41, .27), (.49, .20))):   # its two flying points, like the moustache of a real Costa's hummingbird
    a = float(wide(q)) + .03; p, n = K.hit(lerp(A0, A1, q * .93), F_ * np.cos(a) + X_ * np.sin(a), .5); K.quill(p - n * .010, ax * .62 + X_ * .62 - F_ * .50, n, L_, .031, 'gem4' if i % 2 else 'gem3', 'neck', 'drop', bend=.10, camber=.30, m=11)
# ---- crown and nape: small scales that stream back, three fins of speed at the back of the head
for r_ in range(11):
    q = r_ / 10; z = lerp(.185, -.150, q); rr = lerp(.46, 1.15, smooth(0, .5, q))
    for j in range(10):
        a = .27 * (j + .5 * (r_ % 2)) / rr ** .4
        if a > np.interp(z, [-.02, .03, .19], [2.05, 1.08, .98]): continue
        p, n = K.hit(h(0, -.005, z), V(np.sin(a), np.cos(a), 0), .4); mid = a < .02; p[0] *= not mid
        e_ = np.linalg.norm(p - K.ball['c'] - K.ball['d'] * K.ball['R']) / H; kk = rr * lerp(.60, 1., float(smooth(.07, .17, e_)))
        if e_ < (.078 if p[2] > K.ball['c'][2] + .02 else .064): continue
        K.hug(p, (n[0] * .30, -.25 * q, -1), n, .072 * kk ** .85 * H, .0225 * kk ** .5 * H, 'head', 'head', 'petal', .002, .0045, .13, mirror=not mid, m=7)
for i, z in enumerate(np.linspace(.300, .170, 7)):   # the finest scales of all run out onto the needle
    for j in range(5):
        a = PI * (j + .5 * (i % 2)) / 4
        if a > lerp(PI, 1.2, i / 6) + .01: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(h(0, -.011, z), V(np.sin(a), np.cos(a), 0), .2); p[0] *= not mid; K.hug(p, (n[0] * .2, 0, -1), n, lerp(.040, .056, i / 6) * H, lerp(.0088, .0150, i / 6) * H, 'head', 'head', 'petal', .0015, .002, .12, mirror=not mid, m=7, nx=3)
for i, (z, a, L_) in enumerate(((-.095, 0, .26), (-.110, .30, .235), (-.120, .60, .20), (-.135, .14, .20), (-.150, .44, .17))): p, n = K.hit(h(0, .0, z), V(np.sin(a), np.cos(a), -.35), .4); mid = a < .02; p[0] *= not mid; K.quill(p - n * .014, (n[0] * .30, -.10 - .25 * a, -1), n + V(0, .3, 0), L_ * .82 * H, .026 * H, 'back', 'head', 'drop', bend=-.12, camber=.40, mirror=not mid, m=11)
# ---- body: even rows from nape to tail. Emerald over the back, paling round the flank to a white belly
P0, P1 = c + fw * .36, T0 + fw * .02; jit = np.random.default_rng(4)
for i in range(19):
    q = i / 18; o = lerp(P0, P1, q); sz = lerp(1., .74, smooth(.55, 1., q)); m_ = 16 if q < .75 else 12
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        dr = up * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid; th = (a / PI); gq = (p - A0) @ ax / np.linalg.norm(A1 - A0)
        if np.linalg.norm(p - hc) < .185 or (-.1 < gq < .98 and PI - a < float(wide(np.clip(gq / .93, 0, 1))) * .84): continue
        K.hug(p, -fw + X_ * jit.uniform(-.13, .13), n, .118 * sz * jit.uniform(.86, 1.16), .0335 * sz * jit.uniform(.9, 1.1), 'back' if th < .52 else 'flank' if th < .72 else 'belly', 'chest' if q < .35 else 'spine' if q < .65 else 'hips', 'cov', .004, .009 + jit.uniform(0, .006), .20, mirror=not mid, m=8, nx=3)
# ---- tail: spread wide under the body as a brake, white tips outside
td = unit(V(0, -.955, -.30)); tn = unit(np.cross(X_, td)); tn = tn if tn[2] > 0 else -tn
for i, a in enumerate((7, 21, 35, 49, 63)): a_ = rad(a); K.quill(T0 + fw * .03 + X_ * .010 * i - tn * .006 * i, td * np.cos(a_) + X_ * np.sin(a_), tn, (.50, .515, .52, .505, .47)[i], .064, 'tail' if i < 2 else 'tailw', 'tail0', 'tail', bend=.10, side=.02 * i, camber=.20, twist=-.10, m=14)
for r, (L_, w) in enumerate(((.20, .046), (.13, .040))):
    for sg in (1, -1):
        for i in range(5): a = (i + .5 * (r % 2)) * 15; a_ = rad(a); mid = a == 0; K.quill(T0 + fw * .05 + X_ * .010 * i + tn * sg * (.014 + .010 * r), td * np.cos(a_) + X_ * np.sin(a_), tn * sg, L_, w, 'belly' if sg > 0 else 'back', 'tail0', 'petal', bend=-.05, mirror=not mid, m=8, back=False)
# ---- four wings, all hand, caught in the middle of eighty beats: an X of long silver feathers
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); [B(n_ + s_, 'chest', S * m_) for n_, S in (('wa', c + fw * .17 + up * .06 + X_ * .14), ('wb', c + fw * .02 + up * .07 + X_ * .14))]
def wing(bone, S, an, dz, k):
    D = unit(V(np.cos(rad(an)), np.sin(rad(an)), dz)); n = V(-.22, .06, 1); n = unit(n - D * (n @ D)); q = np.cross(D, n); q = q if q[1] < 0 else -q; W_ = S + D * .20 * k; sd = 1. if np.cross(D, n) @ q > 0 else -1.
    b.slab(bone, S - D * .05, W_, .070 * k, .030 * k, n, .55, .05); at = lambda a: D * np.cos(rad(a)) + q * np.sin(rad(a))
    for i in range(10): t = i / 9; K.quill(W_ - D * .014 * i * k - n * .0045 * i, at(-2 + 50 * t ** 1.22), n, (1.16, 1.12, 1.04, .93, .81, .70, .60, .52, .45, .39)[i] * k, (.044, .052, .057, .058, .057, .054, .051, .048, .045, .042)[i] * k, 'prim', bone, 'prim', bend=-.05, side=sd * .13, camber=.18, twist=-sd * .20, lead=.8 if sd > 0 else 1.1, trail=1.1 if sd > 0 else .8, m=15)
    for i in range(5): t = i / 4; K.quill(lerp(W_ - D * .13 * k, S + D * .01, t) - n * (.044 + .004 * i), at(54 + 34 * t), n, (.36, .33, .30, .27, .25)[i] * k, .044 * k, 'sec', bone, 'cov', side=sd * .05, camber=.16, twist=-sd * .16, m=9)
    for sg in (1, -1):
        for r, (cnt, L0, L1, w, a0, a1, pn) in enumerate(((10, .42, .19, .034, 0, 66, 'wcov'), (9, .24, .13, .031, 3, 74, 'wcov2'), (7, .14, .10, .028, 8, 82, 'wcov2'))):
            for i in range(cnt): t = i / (cnt - 1); K.quill(lerp(W_ + D * .010 * k, S + D * .02, t ** .9) + n * sg * (.012 + .009 * r + .016 * t) * k, at(lerp(a0, a1, t)), n * sg, lerp(L0, L1, t) * k, w * k, pn, bone, 'petal', bend=-.03, side=sd * sg * .06, camber=.22, m=8, back=False)
    for r in range(3):   # leading edge and shoulder: scales run from the chest onto the arm
        for i in range(5): t = i / 4; K.quill(S + D * (-.045 + .055 * i) * k - q * (.030 - .020 * r) * k + n * (.030 - .010 * abs(r - .5)) * k, D + q * (.10 + .30 * r), n - q * (.8 - .7 * r), .120 * k, .030 * k, 'wcov2', bone, 'petal', camber=.26, m=8, back=False)
wing('waR', c + fw * .17 + up * .06 + X_ * .14, 50, -.12, 1.); wing('wbR', c + fw * .02 + up * .07 + X_ * .14, -20, -.26, .84)
# ---- feet: tucked into two white puffs
FP = c - fw * .27 - up * .120 + X_ * .080; b.ell('hips', FP, [.046, .046, .056], .05, R_)
for i in range(34): a = i * 2.399; z = 1 - (i + .5) / 34 * 1.35; r = np.sqrt(max(0, 1 - z * z)); ax_ = unit(-up - fw * .55); u1 = unit(np.cross(ax_, X_)); d = ax_ * z + u1 * np.cos(a) * r + X_ * np.sin(a) * r; K.quill(FP + d * .030, d * .75 - fw * .75 + V(0, -.20, 0), d, .105 * (1 - .012 * (i % 3)), .0125, 'puff', 'hips', 'lance', bend=-.16, camber=.5, m=8, nx=3, back=False)
f0 = FP - up * .062 - fw * .062
for a in (-34, 0, 34): d = unit(-fw * .9 - up * .25 + X_ * np.sin(rad(a)) * .7); K.hard2([f0, f0 + d * .036 - up * .012, f0 + d * .058 + up * .004, f0 + d * .060 + up * .028], [.0095, .0085, .0070, .0010], 'foot', 'hips', n=12, seg=8)
# ---- the sound that is late: crescents of pressed air, each wider than the last, and then one whole thin ring
def crescent(o, ax_, R, a0, a1, w, pal_='air', m=26):
    u1 = unit(np.cross(V(0, 1, 0), ax_)); v1 = np.cross(ax_, u1); t = np.linspace(0, 1, m); a = rad(lerp(a0, a1, t)); full = abs(a1 - a0) >= 359; W = w * (np.ones(m) if full else np.sin(PI * t) ** .8 + .02); X = np.array([-1., 0., 1.]); e_ = u1 * np.cos(a)[:, None] + v1 * np.sin(a)[:, None]; G = np.stack([o + e_ * (R + W * x)[:, None] + ax_ * (W * .5 * (1 - abs(x)))[:, None] for x in X]); K.grid(G, t, X, ax_, pal_, 'tail0', False, True, .0025)
path = catmull([V(0, .86, -.62), V(0, .70, -.90), V(0, .61, -1.18), V(0, .59, -1.48)], 60)
for i, (t, R, big, small) in enumerate(((.04, .115, 66, 20), (.30, .180, 72, 24), (.58, .250, 80, 30), (1., .340, 180, 0))):
    j = int(t * 59); T_ = unit(path[min(59, j + 1)] - path[max(0, j - 1)]); w = (.018, .023, .028, .0095)[i]
    crescent(path[j], T_, R, 205 - big, 205 + big, w, m=34)
    if small: crescent(path[j], T_, R, 25 - small, 25 + small, w * .62, m=16)
K.lay()
# ---- skin
def gust(pts, w0, w1, col, fade=.5):
    C = catmull([V(*p) for p in pts], 300); T_ = cKDTree(C)
    def fn(A, N, q, P): d, j = T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); t = j / 299.; n = noise3(P * V(1, 1, .22), 95., 2) - .5; w = lerp(w0, w1, t ** .8) * (1 + (.25 + 1.2 * t) * n); s_ = .10 + .45 * t; return smooth(1 + s_, 1 - s_, d / np.maximum(w, 1e-5)) * smooth(1.02, fade, t + .3 * n * t), col, 0.
    return fn
on = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]
mask = gust(on((-.008, .190), (.000, .140), (.006, .080), (.004, .010), (-.012, -.050)), .026, .008, '#08221e', .6); spot = gust(on((.030, .004), (.024, -.030), (.012, -.075)), .0165, .004, '#ffffff', .6)
under = lambda A, N: smooth(.20, .60, -(N @ up)) * smooth(-.14, -.22, (A - hc) @ fw)
K.coat(EM, '#128a5a', '#e9f1f4', 'feather', .040, under=under, marks=[mask, spot, K.m_lid('#050d10', .004, .011, .55)], sizef=lambda p: np.where(np.linalg.norm(p - hc, axis=1) < .24, .020, .038), tone=.12, gap=.35)
K.lift = .42; K.pose = dict(spine=[.02, 0, 0], neck=[0, .10, .03], head=[.04, .14, .10], tail0=[-.05, 0, 0]); K.alive = .05; K.save(tris=46000)
