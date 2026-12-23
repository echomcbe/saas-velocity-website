"""SKY 4. FINIMBUS, the flying fish that jumped out of the sea, landed on a cloud and never came back down.

One idea: the leap itself, frozen. He has just burst through a bank of cloud as if it were the surface of the sea, and only his tail is still inside the hole he tore.
Real animal: the four-winged flying fish. Blunt young face with big eyes and a jaw pushed forward, level back, huge breast fins as wide sails, a second smaller pair behind, a deep fork of a tail whose lower half is the long one: that is his outboard motor, it beats the water until he is airborne. Exaggerated: the four sails.
Habitat in the design: dark blue from above and silver from below, as every fish of the open surface, and the line between both is drawn as a horizon with cloud on it; the webs of the fins carry the same picture, deep sea at the root and dawn cloud at the edge.
Its ring: the hoop of cloud he jumps through, fat below and thin above.
Motif: the round top of a cloud. Big in the hoop, medium in the scalloped hem of every fin, small along his flank and in his scales. The body in between stays calm and wet.
Colour: 60 % sea blue, 30 % silver white, 10 % the pink of first light, with one warm gold eye."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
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
        if p.get('sail'):   # every web of a fin is a small painting: deep sea at the root, sky above it, then three banks of cloud, the last one in the first light
            n = noise3(P, 9., 2) - .5; y = t + .05 * n; dome = np.sqrt(np.clip(1 - x * x, 0, 1)); k = p['sail']; c = ramp(['#0c2a62', '#123a7a', '#1f57b0', '#3f86dc', '#86bdf0', '#cfe6fa'], np.clip(y / (k + .06), 0, 1))
            c = c * (1 - .28 * smooth(.35, .0, t))[:, None]
            for q, (lo, hi, dm) in enumerate((('#a9cbee', '#e6f2fc', .070), ('#d5e3f4', '#ffffff', .060), ('#ffb3c4', '#fff0ea', .045))):
                e_ = y - (k + .135 * q - dm * dome); m = smooth(-.004, .004, e_); c = mix(c, mix(hexc(hi), hexc(lo), smooth(.0, .15, e_)), m); h = h + .0006 * m
        if p.get('skin'): c = mix(c, bodycol(P), 1 - .80 * smooth(.90, .99, np.maximum(x, t)) * smooth(.35, .60, t)) * (1 - .10 * smooth(.3, .0, t) - .10 * smooth(.45, 1., np.cos(x * 21.)) * smooth(.12, .4, t) * smooth(.92, .70, t))[:, None]
        return c, h, r, e
    def _skin(s, P, N):
        A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; cl_ = iscloud(P); w = smooth(-.045, .030, A[:, 2] - .640 - .30 * np.abs(A[:, 1] - 1.27)) * ~cl_; out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        for k, tex, sz, hh in ((cl_ * 1., 'slick', .16, 1.), (w, 'slick', .05, .12), ((1 - w) * ~cl_, 'scales', .034, 1.)):   # the scales melt into the bare head
            m = k > 0
            if m.any(): s.coatf.update(tex=tex, size=sz); q = super()._skin(P[m], N[m]); out[0][m] += q[0] * k[m, None]; out[1][m] += q[1] * k[m] * hh; out[3][m] += q[3] * k[m, None]
        out[2] = np.where(cl_, .85, .35); return tuple(out)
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
K = Wave('sky_04'); b = K.b; B = b.bone
def pal(n, c, sail=0., skin=0., **k): K.pal(n, c, **k); K.pals[n].update(sail=sail, skin=skin)
pal('sail', ['#123a7a', '#ffffff'], sail=.50, rough=.42); pal('sail2', ['#123a7a', '#ffffff'], sail=.46, rough=.42); pal('ray', ['#0b2450', '#1d4f9e', '#7fb2ea', '#eaf5ff', '#ffffff'], rough=.4)
pal('gill', ['#8fb8e8', '#cfe0f4', '#ffd3dc'], rough=.34, skin=1.)

# ---- body: a level torpedo, built lying flat; the pose throws it into the air
YC = 1.30; X_, UP, FW = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); H = .62; hc = V(0, YC + .012, .80); K.H, K.hc, K.S, K.L = H, hc, YC, 1.
cl = lambda s: V(0, YC + .030 - .070 * s * s + .020 * s, 1.08 * s)
ST = [-1, -.86, -.62, -.32, 0, .3, .56, .76, .90, 1.]; HH, HW = pch(ST, [.074, .066, .104, .166, .208, .222, .210, .172, .112, .056]), pch(ST, [.030, .034, .066, .122, .164, .182, .176, .150, .104, .050])
B('root', None, [0, 0, 0]); B('body1', 'root', cl(.12)); B('body0', 'body1', cl(.45)); B('body2', 'body1', cl(-.22)); B('body3', 'body2', cl(-.52)); B('body4', 'body3', cl(-.80)); B('body5', 'body4', cl(-1.)); B('head', 'body0', cl(.62)); B('jaw', 'head', hc + V(0, -.05, .06) * H); B('halo', 'body3', cl(-.90))
bn_ = lambda s: 'head' if s > .66 else 'body0' if s > .34 else 'body1' if s > -.05 else 'body2' if s > -.38 else 'body3' if s > -.66 else 'body4'
Sx = np.linspace(-1, .72, 21)
for a, e_ in zip(Sx, Sx[1:]): m_ = (a + e_) / 2; b.slab(bn_(m_), cl(a), cl(e_), float(HH(a)), float(HH(e_)), X_, float(HW(m_) / HH(m_)), .05)
K.nline = K.bline = catmull([cl(s) for s in np.linspace(1, -1, 12)], 40); K.nk = [cl(.6)]; K.nb = cl(.2); K.tail = [cl(-1.)] * 2; K.sb = ['body0', 'body1', 'body2', 'body3', 'body4']
# ---- head: blunt and young, flat between the eyes, lower jaw pushed forward, mouth just open
e, cc = K._e, K._c; h = K.h; K.nz = .5
e('head', (0, -.012, -.20), (.250, .312, .66), .05); e('head', (0, .095, .10), (.205, .155, .290), .06); e('head', (.095, -.040, .060), (.140, .150, .210), .06); e('head', (0, .062, .235), (.140, .082, .250), .07); e('jaw', (0, -.055, .215), (.122, .084, .300), .10)
MC, MR, MT = h(0, .014, .480), np.array([.116, .026, .150]) * H, rot(14); b.cut('head', MC, MR, .008 * H, MT)
LP = lambda t, sg: V(.101 * np.sin(PI / 2 * t), .014 + sg * (.030 * np.cos(PI / 2 * t) + .002) + .030 * t * t, .468 - .088 * (1 - np.cos(PI / 2 * t)) + (.008 if sg < 0 else 0))
for bn, sg in (('head', 1), ('jaw', -1)):   # soft lips, the corners a little up
    for i in range(7): b.cap(bn, h(*LP(i / 7, sg)), h(*LP((i + 1) / 7, sg)), lerp(.0170, .0085, i / 7) * H, lerp(.0170, .0085, (i + 1) / 7) * H, .014 * H)
def eyepaint(x, y):
    """A wide pupil in a thin ring of warm gold, dark where the brow shades it."""
    S = x.shape; dx, dy = x + .05, y + .03; r = np.hypot(dx * (1 - .10 * (dx < 0)), dy) / .97; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S) + .5 * (noise3(un + 5, 24., 2) - .5).reshape(S)
    C = ramp(['#fff0c4', '#ffcf7a', '#f29a4a', '#9c4d2a', '#2a1220'], np.clip((r.ravel() - .50) / .50 + .10 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .7 * st * smooth(.5, .62, r))[..., None]; C = C * (1.02 - .55 * smooth(-.05, .75, y))[..., None]
    C = mix(C, hexc('#070a16'), smooth(.60, .54, r + .012 * st)); C = mix(C, hexc('#0b1224'), smooth(.94, 1.01, r)); C = C + hexc('#4f8fd0') * (.22 * np.exp(-((x - .20) ** 2 / .10 + (y + .34) ** 2 / .05)))[..., None]; g = np.hypot((x + .28) / .150, (y - .30) / .165); C = mix(C, hexc('#ffffff'), .95 * smooth(1.25, .55, g)); return C, C * .05
K.eyeball((.225, .050, .190), (.90, .08, .42), 3, .122, 1.30, [(-1., -.04), (-.84, .42), (-.46, .72), (.06, .80), (.58, .68), (.92, .32), (.98, -.14), (.78, -.60), (.36, -.88), (-.16, -.92), (-.62, -.74), (-.92, -.40)], sink=-.010, hollow=(1.42, 1.38, .62), lift=.40, rim=(.0075, .0125), paint=eyepaint)
b.cap('head', h(.110, .168, .330), h(.195, .188, .190), .010 * H, .018 * H, .07 * H); b.cap('head', h(.195, .188, .190), h(.205, .155, .030), .018 * H, .010 * H, .07 * H)

# ---- the ring: a hoop of cloud, broken open like water, round the root of the tail
RC = cl(-.90) + V(.06, .02, 0); RA = unit(V(.30, .12, 1.)); RU = unit(np.cross(RA, X_)); RU = RU if RU[1] > 0 else -RU; RR = .66; rg = np.random.default_rng(11)
ea = lambda a: X_ * np.sin(a) + RU * np.cos(a); fat = lambda a: .092 + .078 * (.5 - .5 * np.cos(a - .5)) ** .8
def iscloud(P): D = P - RC; ax_ = D @ RA; q = np.linalg.norm(D - ax_[:, None] * RA, axis=1); return (np.abs(ax_) < .75) & (q > .36 + .10 * np.maximum(ax_ - .12, 0)) & (np.abs(q - RR) < .56) & ~((np.abs(P[:, 0]) < .06) & (q < .30))
for i in range(18): a = 2 * PI * i / 18; r = fat(a); b.ell('halo', RC + ea(a) * RR, np.array([1., 1., 1.]) * r, .06)
gold = PI * (3 - np.sqrt(5))
for i in range(150):   # cauliflower: big domes first, small ones between them, never the same twice
    a = 2 * PI * ((i * .6180339) % 1); q_ = i * gold * 1.7; r = fat(a); k = r * (.62 if i < 42 else .42 if i < 96 else .29) * rg.uniform(.85, 1.18); d = ea(a) * np.cos(q_) + RA * np.sin(q_); b.ell('halo', RC + ea(a) * RR + d * (r * (.74 if i < 42 else .92 if i < 96 else 1.02)), [k] * 3, .034 if i < 42 else .020 if i < 96 else .014)
K.freeze()

# ---- the sails
def fin(n, root, dirs, LEN, nrm, bone, pal_, sc=.07, bend=.0, m=18, mirror=True, rays=.0062, bil=.30, r0=0.):
    t = along(m); X = np.linspace(-1, 1, 7); ray = lambda u, tt, L_, k=1.: np.asarray(root(u)) + dirs(u) * (tt * L_)[:, None] + nrm(u) * (bend * L_ * tt ** 2)[:, None]
    for i in range(n):
        ua, ub = i / n, (i + 1) / n; cw = np.linalg.norm(ray(ub, t, LEN(ub)) - ray(ua, t, LEN(ua)), axis=1); G = np.stack([ray((ua + ub) / 2 + x * .5 / n, t, LEN((ua + ub) / 2 + x * .5 / n) * (1 + sc * (np.sqrt(1 - .98 * x * x) - .2))) + nrm((ua + ub) / 2) * (bil * cw * (1 - x * x) * (.25 + .75 * t))[:, None] for x in X]); K.grid(G, t, X, nrm((ua + ub) / 2), pal_, bone, mirror, True, .0020)
    for i in range(n + 1):
        u = i / n; L_ = float(LEN(u)) * (1 - .14 * sc); k = 1.9 if i == 0 else 1.; q = np.linspace(0, .90, 7); K.hard2(list(ray(u, q, L_)), np.interp(q, [0, .2, .6, .9], [rays * 1.7, rays * 1.2, rays * .75, rays * .16]) * k, 'ray', bone, mirror=mirror, n=22, seg=7)
def spread(a, c, w=None):
    a, c = unit(V(*a)), unit(V(*c)); W_ = np.arccos(np.clip(a @ c, -1, 1)); return lambda u: (a * np.sin((1 - u) * W_) + c * np.sin(u * W_)) / np.sin(W_)
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'body0', V(.160 * q, YC + .060, .46)); B('pf' + s_, 'body2', V(.110 * q, YC - .110, -.14))
PA, PC = (.80, .50, -.20), (.20, -.52, -.80); pn = unit(np.cross(V(*PC), V(*PA))); pn = pn if pn[1] > 0 else -pn
fin(13, lambda u: V(.150 - .02 * u, YC + .085 - .085 * u, .50 - .150 * u), spread(PA, PC), pch([0, .10, .30, .60, .85, 1.], [1.50, 1.58, 1.46, 1.06, .74, .54]), lambda u: pn, 'waR', 'sail', bend=.07)
QA, QC = (.78, -.20, -.52), (.16, -.50, -.86); qn = unit(np.cross(V(*QC), V(*QA))); qn = qn if qn[1] > 0 else -qn
fin(8, lambda u: V(.100 - .02 * u, YC - .100 - .020 * u, -.10 - .090 * u), spread(QA, QC), pch([0, .15, .5, 1.], [.66, .70, .56, .34]), lambda u: qn, 'pfR', 'sail2', bend=.05, m=14, rays=.0050)
top = lambda z: K.hit(V(0, YC, z), V(0, 1, 0), .5)[0]; low = lambda z: K.hit(V(0, YC, z), V(0, -1, 0), .5)[0]; Xn = lambda u: X_
fin(7, lambda u: top(lerp(-.34, -.68, u)) - V(0, .012, 0), spread((0, .86, -.36), (0, .30, -.95)), pch([0, .15, .5, 1.], [.30, .32, .20, .15]), Xn, 'body3', 'sail2', m=11, mirror=False, rays=.0044, bil=.18)
fin(6, lambda u: low(lerp(-.44, -.70, u)) + V(0, .012, 0), spread((0, -.80, -.44), (0, -.24, -.97)), pch([0, .15, .5, 1.], [.20, .22, .15, .12]), Xn, 'body3', 'sail2', m=10, mirror=False, rays=.0040, bil=.18)
fin(14, lambda u: cl(-.985) + V(0, .050 - .100 * u, .02), spread((0, .84, -.60), (0, -.80, -.64)), pch([0, .07, .25, .46, .60, .78, .93, 1.], [.66, .70, .42, .27, .33, .66, 1.12, 1.06]), Xn, 'body5', 'sail2', m=16, mirror=False, rays=.0056, bil=.16)
def horizon(shift, amp, w, col, lo, soft=.03):
    def fn(A, N, q, P):
        s_ = np.clip(A[:, 2] / 1.08, -1, 1); cy = YC + .030 - .070 * s_ * s_ + .020 * s_; v = (A[:, 1] - cy) / HH(s_); f1 = np.abs(((A[:, 2] / w) % 1) - .5) * 2; f2 = np.abs(((A[:, 2] / (w * .62) + .3) % 1) - .5) * 2; d = np.maximum(np.sqrt(np.clip(1 - f1 * f1, 0, 1)), .72 * np.sqrt(np.clip(1 - f2 * f2, 0, 1)))
        top_ = shift + amp * d - .42 * smooth(.50, .80, s_); m = smooth(soft, -soft, v - top_) * ~iscloud(P); return m, mix(hexc(col), hexc(lo), smooth(.02, .55, top_ - v)), 0.
    return fn
HZ = [horizon(.10, .20, .150, '#8fc0f2', '#b9d7f5'), horizon(-.10, .22, .190, '#ffffff', '#e3edf8')]
def bodycol(P):
    c = mix(hexc('#2462c0'), hexc('#0d2d66'), smooth(.02, .16, P[:, 1] - YC - .03))
    for f_ in HZ: a, q, _ = f_(P, None, None, P); c = mix(c, q, np.clip(a, 0, 1))
    return c
# ---- gill covers: two plates, the edge of the big one stands a little open
p, n = K.hit(h(0, -.030, .080), X_, .5); K.hug(p, (0, -.10, -1), n, .42 * H, .215 * H, 'gill', 'head', 'gill', .001, .013, .012, m=16, nx=13)
K.lay()
# ---- skin: sea above, cloud below, a horizon in between
def blush(A, N, q, P): s_ = A[:, 2] / 1.08; return .62 * smooth(-.30, -.92, N[:, 1]) * smooth(YC - .05, YC - .15, A[:, 1]) * ~iscloud(P), '#ffc9d4', 0.
def cloud(A, N, q, P): m = iscloud(P); u = N[:, 1]; c = mix(mix(hexc('#ffb9c8'), hexc('#d3e2f4'), smooth(-.85, -.15, u)), hexc('#ffffff'), smooth(-.25, .45, u + .25 * (noise3(P, 7., 2) - .5))); return m * 1., c, 0.
def inside(A, N, q, P): d = np.linalg.norm(((A - MC) @ MT) / MR, axis=1); return smooth(1.16, 1.06, d), mix(hexc('#3a1230'), hexc('#d8708a'), smooth(-.3, .7, N[:, 1]) * .9), 0.
CH = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]
def sweep_(pts, w0, w1, col, fade=.75):
    T_ = cKDTree(catmull([V(*p) for p in pts], 300))
    def fn(A, N, q, P): d, j = T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); t = j / 299.; w = w0 * np.sin(PI * np.clip(t, 0, 1) ** .8) ** .8 + w1; return smooth(1.45, .55, d / w) * smooth(1.0, fade, t) * smooth(0, .22, t), col, 0.
    return fn
MASK = sweep_(CH((.062, .400), (.060, .300), (.058, .185), (.062, .060), (.060, -.100), (.045, -.240)), .070, .010, '#0a2250'); PINK = K.m_head('#ff9fb4', (.25, -.055, -.020), (.10, .070, .120), .9)
FOAM = K.m_dots('#f4faff', CH((-.036, .320), (-.060, .280), (-.080, .235), (-.092, .185), (-.096, .135), (-.092, .090)), np.array([.0055, .0080, .0105, .0110, .0085, .0060]), head=True)
K.coat('#0d2d66', '#2462c0', '#eef4fb', 'scales', .040, marks=[*HZ, blush, MASK, PINK, FOAM, cloud, inside, K.m_lid('#0a1a3c', .003, .009, .40)], tone=.10, gap=.22, under=lambda A, N: np.zeros(len(A)))
K.shade = (.60, .74, .95)
# ---- pose: out of the cloud, up, banked, tail still beating
K.lift = .40; K.pose = dict(body1=[-.50, .0, -.16], body0=[-.02, .06, 0], head=[.14, .16, .04], waR=[0, -.10, .62], waL=[0, -.45, -.62], pfL=[0, -.35, -.35], body2=[.10, -.10, 0], body3=[.14, -.14, 0], body4=[.12, -.16, 0], body5=[.06, -.10, 0]); K.alive = .05; K.save(tris=62000)
