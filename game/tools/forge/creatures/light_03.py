"""LIGHT 3. CHANTICLAIR, the One Who Calls the Sun.

One idea: he carries the sunrise with him. The sun he calls every morning stands up behind his back, drawn by his own tail.
Real animal: a farmyard cockerel on alert: chest out, back sloping, one foot ahead, looking at you with one eye because that is how a rooster looks. Single comb, wattles, white ear lobe, bare red face, hackle cape, saddle hackles, wing bar, sickle feathers, spurs. Exaggerated: the sickles and the spurs.
Why light: his whole day begins before the light does, and he is the one who brings it.
Habitat in the design (villages and corn fields of Bloomvale and Goldgrass): the gold of the cape is ripe corn, white is limewashed barn wall, legs are strong and dusty from scratching the yard.
His ring: the two great sickles rise from the tail, arch over and curl back under until they close the ring of the sun. At its root stands a half sun of short tail feathers.
Motif: the curved ray. Big: the sickles. Medium: comb, spurs, saddle hackles. Small: the lances of the cape.
Flow: from the foot up the breast to the eye, along the comb, down the cape and round the ring.
Colour: 60 % warm white, 30 % corn gold, 10 % scarlet (comb, face, shoulder, tips of the rays). Dawn runs through him: pale, gold, orange, scarlet."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from scipy.optimize import least_squares
GLOW = '#ffd45c'
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
PROF = {k: pch(*v) for k, v in dict(
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    sec=([0, .08, .35, .74, .92, .98, 1], [.40, .70, .96, 1., .72, .34, .03]),
    prim=([0, .08, .30, .60, .82, .95, 1], [.34, .66, 1., .96, .66, .28, .02]),
    ray=([0, .10, .40, .70, .88, .97, 1], [.30, .52, .84, 1., .72, .28, .02]),
    sickle=([0, .06, .20, .45, .72, .90, 1], [.34, .60, .92, 1., .78, .40, .01])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]

class Cock(Beast):
    """Feathers as fine sheets (free quills, and hugging ones that lie on the body) and a real eyeball in a socket. Follows the tools of sky_01 and sky_02."""
    hugs = []
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 36)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=None, bone='head'))
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; Xx, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - Xx * Xx - Y * Y, .02, None)); D = e['u'] * Xx[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(Xx, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[Xx[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.28)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('vane'): k = np.floor((t - x * .26) * p['vane']); q = np.sin(k * 12.9898 + 4.1) * 43758.5453; q = q - np.floor(q); c = c * (1 + .13 * (q - .5))[:, None]
        if p.get('tip'): c = mix(c, hexc(p['tip'][0]), smooth(p['tip'][1], p['tip'][1] + p['tip'][2], t + .06 * x * x))
        if p.get('shaft'): c = mix(c, hexc(p['shaft'][0]), smooth(p['shaft'][1], p['shaft'][1] * .35, x) * smooth(.12, .35, t) * smooth(.98, .80, t) * .85)
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        return c, h, r, e
    def grid(s, G, S, Xs, n, pal, bone, mirror=True, back=True, th=.003):
        a, m = G.shape[:2]; du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); nn = unit3(np.cross(dv, du)); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(Xs) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * nn.reshape(-1, 3)[f[:, 0]]).sum() > 0 else f[:, ::-1]
        sv, xv = np.tile(S, a), np.repeat(np.abs(Xs), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., camber=.12, twist=0., lead=1., trail=1., mirror=True, back=True, m=12, nx=5, th=.003, path=None):
        """A free feather. bend: tip towards n, side: sideways sweep. path: points it follows, n then may be one direction for all of it."""
        t = along(m); Xs = np.linspace(-1, 1, nx)
        if path is None: d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        else: C = path(t); n = unit(V(*n))
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T @ n)[:, None]); Q = np.cross(T, N_); W = PROF[prof](t) * w
        G = np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in Xs]); s.grid(G, t, Xs, N_.mean(0) if path is None else n, pal, bone, mirror, back, th)
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=5):
        """A feather that lies on the body and only lifts at its tip. Laid down all together in lay()."""
        t = along(m); Xs = np.linspace(-1, 1, nx); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n)
        W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in Xs]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .014 * (1 - smooth(0, .30, t)) for x in Xs]); s.hugs.append((G, O, t, Xs, pal, bone, mirror, s.base))
    def lay(s):
        for A in {id(g[-1]): g[-1] for g in s.hugs}.values():
            H_ = [g for g in s.hugs if g[-1] is A]; P = np.concatenate([g[0].reshape(-1, 3) for g in H_]); O = np.concatenate([g[1].ravel() for g in H_]); i = 0
            for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
            P = P + grads(A, P, .006) * O[:, None]
            for G, _, t, Xs, pal, bone, mir, _ in H_: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; nn = grads(A, g[len(Xs) // 2, len(t) // 2][None])[0]; s.grid(g, t, Xs, nn, pal, bone, mir, False, 0.)
        s.hugs = []
    def loft(s, top, low, wid, pal, bone, n=26, seg=22, ridge=.30):
        """Beak half between an upper and a lower outline (y, z in head units). The section is an egg with a keel on top."""
        t = np.linspace(0, 1, n); A_, B_ = [catmull([(0, *q) for q in c], n) for c in (top, low)]; w = pch(np.linspace(0, 1, len(wid)), wid)(t); a = np.arange(seg) / seg * 2 * PI; c, sn = np.cos(a), np.sin(a); M_, U = (A_ + B_) / 2, (A_ - B_) / 2; vv = (c + 1) / 2 if ridge > 0 else (1 - c) / 2; wx = np.sign(sn) * np.clip(1 - vv ** (1.9 - ridge), 0, 1) ** .72 * np.clip(vv / .10, 0, 1) ** .5
        v = s.hc + s.H * (M_[:, None] + U[:, None] * c[None, :, None] + V(1, 0, 0) * (w[:, None] * wx[None])[..., None]); v = np.vstack([v.reshape(-1, 3), s.hc + s.H * M_[0], s.hc + s.H * M_[-1]]); f = []
        for i in range(n - 1):
            for j in range(seg): k = (j + 1) % seg; f += [[i * seg + j, i * seg + k, (i + 1) * seg + j], [i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]
        f += [[n * seg, (k + 1) % seg, k] for k in range(seg)] + [[n * seg + 1, (n - 1) * seg + k, (n - 1) * seg + (k + 1) % seg] for k in range(seg)]; f = np.array(f); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]
        s.parts.append(((v, f, np.c_[np.r_[np.repeat(t, seg), 0, 1] * .9995 + 2 * s.T(pal), np.zeros(len(v))]), 8, bone, False))
K = Cock('light_03'); b = K.b; B = b.bone
WHITE, CREAM, STRAW, CORN, AMBER, ORANGE, RED, DEEP = '#fffaf0', '#fbe9c4', '#ffe08a', '#f6b52c', '#c9781f', '#ee6a26', '#d92f2a', '#8c1418'
def pal(n, c, under=0., tip=None, vane=20, shaft=None, **k): K.pal(n, c, **k); K.pals[n].update(under=under, tip=tip, vane=vane, shaft=shaft)
pal('breast', ['#c9a673', '#f1dfbf', WHITE], barbs=.2, under=.30, rim='#f3d596', rimw=.09); pal('body', ['#c9a673', '#f1dfbf', WHITE], barbs=.2, under=.30, rim='#f3d596', rimw=.09); pal('thigh', ['#cbaa7a', '#f4e4c8', WHITE], barbs=.2, under=.25, rim='#f6dfae', rimw=.09); pal('cuff', [AMBER, CORN, STRAW], barbs=.2, under=.25)
pal('hack0', ['#e8b75a', '#ffe7a4', '#fff6d8'], barbs=.2, under=.30, shaft=('#e9a93a', .30)); pal('hack1', ['#b86a1f', CORN, '#ffdc7c', '#fff0c0'], barbs=.2, under=.30, shaft=('#cf7a1e', .32)); pal('hack2', ['#8f4a16', '#e2941f', CORN, '#ffd766'], barbs=.2, under=.32, shaft=('#b4451c', .34)); pal('hack3', ['#8a3a16', '#d97a1c', '#f6a92a', '#f7762a'], barbs=.2, under=.32, shaft=('#a82a1c', .36), tip=(RED, .86, .12))
pal('sad', ['#b86a1f', '#eda529', '#ffd566', '#fff0c0'], barbs=.2, under=.32, shaft=('#c9641c', .32)); pal('sad2', ['#8f4a16', '#e2941f', '#ffc848', '#ffe9a6'], barbs=.2, under=.30, shaft=('#b4451c', .32))
pal('prim', ['#d8c29a', '#f7ead0', WHITE, WHITE], barbs=.35, under=.25, rib='#fff3d4', vane=36, rim=CORN, rimw=.10); pal('sec', ['#d8c29a', '#f9eed8', WHITE, WHITE], barbs=.35, under=.30, rib='#ffe9b6', vane=30, rim=CORN, rimw=.12); pal('bar', ['#b86a1f', '#eda529', '#ffc940', '#ffdf86'], barbs=.25, under=.35, rib='#ffe9a8', rim=RED, rimw=.14); pal('mcov', ['#d3b27c', '#f8e8c8', WHITE], barbs=.2, under=.35, rim='#f3cd7c', rimw=.12); pal('lcov', [DEEP, '#c22723', '#e5402a'], barbs=.2, under=.40, rim='#ff9a3c', rimw=.14)
pal('great', ['#fff6e0', '#fff0c4', '#ffdf86', '#ffc23a', '#f7892a', '#e2452a', RED], barbs=.35, rib='#fff8e4', vane=70, glow=(.04, .16)); pal('less', ['#fff6e0', '#ffeab0', '#ffcf5a', '#f99a2c', RED], barbs=.35, rib='#fff8e4', vane=54, glow=(.04, .16)); pal('sun', ['#fff2bc', '#ffd554', '#fba52c', '#ee6226', RED], barbs=.3, rib='#ffefb4', vane=30, glow=(.22, .10), rim='#ffd98a', rimw=.08)
pal('beak', ['#e2b04e', '#f2cd7c', '#f7e2ac', '#c8924a'], vane=0, rough=.45); pal('claw', ['#8a6a3c', '#5a4022', '#2e2012'], vane=0, rough=.45); pal('spur', ['#b86a1f', '#efa424', '#ffd45c', '#fff2c0'], vane=0, rough=.42)

# ------------------------------------------------------------------ body: deep breast carried high, short back sloping to the tail
PIT = 22; c = V(0, 1.04, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = .88; hc = V(0, 1.745, .335); K.H, K.hc, K.S, K.L = H, hc, 1.2, .4; h = K.h
N0, N1 = c + fw * .24 + up * .13, V(0, 1.49, .235); T0 = c - fw * .43 + up * .13; ROOT = T0 + V(0, .085, -.045); K.nk, K.nb, K.tail = [N0, N1], N0, [T0, ROOT]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .22); B('spine', 'hips', c); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.12, -.06) * H); B('jaw', 'head', hc + V(0, -.05, .06) * H); B('tail0', 'hips', T0); B('tail1', 'tail0', ROOT)
b.ell('chest', c + fw * .165 + up * .01, [.222, .245, .255], .08, R_); b.ell('chest', c + fw * .09 - up * .11, [.180, .175, .245], .10, R_); b.ell('spine', c - fw * .11, [.210, .215, .290], .10, R_); b.cap('hips', c - fw * .24, T0, .150, .095, .12); b.cap('tail0', T0, ROOT, .092, .058, .06)
b.chain(['neck', 'neck', 'head'], [N0 - V(0, .05, .02), N1, hc + V(0, -.05, -.035)], [.185, .128, .092], .11)
TRUNK = b.arrays()
# folded wing: a plate of its own on the flank
WV = unit(V(0, -.30, -1)); WU = V(0, -WV[2], WV[1]); W0 = V(.150, 1.165, .135)
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', V(.165, 1.17, .13) * m_); B('wb' + s_, 'wa' + s_, V(.225, 1.09, -.05) * m_); B('wc' + s_, 'wb' + s_, V(.225, 1.0, -.20) * m_)
b.ell('waR', W0 + WV * .15 + V(.050, -.045, 0), [.070, .150, .270], .045, rot(17)); b.ell('waR', W0 + V(.030, -.020, .000), [.075, .115, .110], .05)
# ------------------------------------------------------------------ legs: feathered drumstick, strong scaled shank, a foot that scratches
LEG = [V(.120, .98, -.040), V(.160, .690, .105), V(.155, .405, -.065), V(.165, .080, .030)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .128, .088, .07); b.ell('bbR', lerp(LEG[1], LEG[2], .22), [.082, .130, .100], .05, align(LEG[2] - LEG[1])); b.cap('bbR', LEG[1], LEG[2], .084, .038, .05); b.ell('bcR', LEG[2], [.042, .046, .048], .025); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .035, .030, .025); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .030, .039, .025)
CLAW = []; TOES = []
def foot(j, k=1.):
    b.ell('bdR', j + V(0, -.026, .006), V(.050, .038, .054) * k, .022)
    for a, l, r in ((-36, .215, .027), (3, .265, .030), (40, .205, .027), (176, .120, .025)):
        d = V(np.sin(rad(a)), 0, np.cos(rad(a))); g = lambda t, y: V(j[0], y, j[2]) + d * l * t * k; J = [g(.12, .054), g(.42, .056), g(.74, .036), g(1., .031)]; TOES.append((J[0], J[3]))
        for i in range(3): b.cap('bdR', J[i], J[i + 1], (r * (1.08 - .10 * i)) * k, (r * (.98 - .10 * i)) * k, .014)
        for t in (.42, .74): b.ell('bdR', g(t, .058 - .024 * (t > .5)), V(.027, .019, .024) * k * (1.05 - .2 * (t > .5)), .010, rot(0, a)); b.ell('bdR', g(t - .10, .020), V(.024, .018, .034) * k, .012, rot(0, a))
        CLAW.append((J[3], d, l * k))
foot(LEG[3], .96)
# ------------------------------------------------------------------ head: small, fine and proud. A comb like a rising sun, bare red face, wattles, one very awake eye
e, cc = K._e, K._c; Oc = V(0, .010, -.030)
e('head', (0, .008, -.030), (.108, .112, .150), .05); e('head', (0, .030, .050), (.080, .078, .090), .05); e('head', (.052, -.040, .010), (.062, .062, .085), .05); cc('head', (0, .006, .080), (0, -.002, .130), .066, .050, .04); e('jaw', (0, -.056, .070), (.050, .030, .078), .035); K.nz = .35
RA = [38, 57, 76, 95, 114, 133, 151]; RL = [.205, .262, .312, .338, .332, .298, .240]; ray = lambda a, r: Oc + V(0, np.sin(rad(a)), np.cos(rad(a))) * r
for i, (a, r) in enumerate(zip(RA, RL)):
    p0, p1, p2 = h(*ray(a, .085)), h(*ray(a + 1, .60 * r)), h(*ray(a + 7, r)); b.slab('head', p0, p1, .040 * H, .031 * H, X_, .46, .016 * H); b.slab('head', p1, p2, .031 * H, .0042 * H, X_, .42, .010 * H)
    if i < 6: a2 = RA[i + 1]; b.slab('head', h(*ray(a, .130)), h(*ray(a2, .130)), .040 * H, .040 * H, X_, .48, .014 * H)
b.slab('head', h(0, .090, .120), h(0, .060, .165), .028 * H, .012 * H, X_, .70, .02 * H)   # it runs out over the root of the beak
b.cap('jaw', h(.026, -.062, .108), h(.031, -.115, .118), .017 * H, .020 * H, .018 * H); b.ell('jaw', h(.033, -.165, .118), V(.0185, .066, .045) * H, .022 * H, rot(6)); b.ell('jaw', h(.034, -.190, .122), V(.0195, .040, .038) * H, .016 * H)   # wattles
b.ell('head', h(.098, -.062, -.040), V(.015, .040, .027) * H, .012 * H, rot(-14, 0, 8))   # ear lobe
def eyepaint(x, y):
    """Amber with a burning rim round a round black pupil: he has already judged you."""
    S = x.shape; dx, dy = x - .02, y + .02; r = np.hypot(dx, dy) / .80; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 12., 3) - .5).reshape(S)
    C = ramp(['#ffe27a', '#ffb52c', '#f0761c', '#b8320f', '#3a0c06'], np.clip((r.ravel() - .42) / .60, 0, 1)).reshape(*S, 3) * (1 + .7 * st * smooth(.40, .6, r))[..., None]; C = C * (1 - .55 * smooth(.10, .62, y))[..., None]; C = mix(C, X('#120604'), smooth(.47, .43, r)); C = mix(C, X('#1a0705'), smooth(.96, 1.04, r))
    C = mix(C, X('#ffffff'), .97 * smooth(1.2, .6, np.hypot((x + .25) / .155, (y - .22) / .175))); C = mix(C, X('#ffd9a0'), .5 * smooth(1.2, .6, np.hypot((x - .28) / .12, (y + .34) / .07))); return C, C * .06
K.eyeball((.096, .022, .058), (.88, .03, .47), 6, .054, 1.40, [(-1.08, -.16), (-.80, .22), (-.32, .46), (.22, .54), (.72, .44), (1.04, .08), (.90, -.40), (.46, -.72), (-.08, -.80), (-.62, -.62)], sink=-.004, hollow=(1.50, 1.30, .72), lift=.42, rim=(.0060, .0110), paint=eyepaint)
b.cap('head', h(.066, .060, .130), h(.108, .080, .055), .008 * H, .014 * H, .022 * H); b.cap('head', h(.108, .080, .055), h(.104, .070, -.020), .014 * H, .007 * H, .022 * H)   # brow
K.freeze(); FULL = K.base
# ------------------------------------------------------------------ beak: short, strong, hooked just enough
K.loft([(.036, .100), (.040, .160), (.026, .215), (-.008, .258), (-.050, .280)], [(-.028, .100), (-.030, .160), (-.034, .205), (-.044, .242), (-.056, .276)], [.044, .043, .035, .022, .003], 'beak', 'head', ridge=.30, seg=24); K.loft([(-.026, .098), (-.031, .160), (-.037, .205), (-.047, .240)], [(-.060, .098), (-.064, .160), (-.061, .205), (-.052, .243)], [.034, .035, .026, .003], 'beak', 'jaw', n=18, seg=16, ridge=-.30)
for J_, d, l in CLAW: K.hard2([J_ - d * .012 + V(0, .002, 0), J_ + d * .022 + V(0, .008, 0), J_ + d * .052 - V(0, .002, 0), J_ + d * .070 - V(0, .024, 0)], [.0165, .0155, .0100, .0012], 'claw', 'bdR', n=14, seg=10)
Sp = lerp(LEG[2], LEG[3], .56); K.hard2([Sp + V(-.004, .004, .004), Sp + V(-.014, -.004, -.055), Sp + V(-.018, .020, -.115), Sp + V(-.016, .075, -.160), Sp + V(-.010, .140, -.178)], [.0270, .0240, .0185, .0110, .0012], 'spur', 'bcR', n=26, seg=14)
# ------------------------------------------------------------------ tail: the ring of the sun
def sickle(R0, sweep_, cy, xo, xs, w, name, bone, m, shrink=.10, prof='sickle'):
    dr = unit(V(0, cy, -1)); tn = V(0, -dr[2], dr[1])
    def path(t):
        ph = rad(sweep_) * t; R1 = R0 * (1 - shrink * t); C_ = ROOT + dr * R0; q = C_ + (-dr * np.cos(ph)[:, None] + tn * np.sin(ph)[:, None]) * R1[:, None]; q[:, 0] = xo + xs * np.sin(PI * np.clip(t, 0, 1) ** .8); return q
    K.quill(None, None, X_, 1., w, name, bone, prof, camber=.30, m=m, nx=7, path=path, th=.004)
sickle(.545, 306, .12, .016, .050, .066, 'great', 'tail1', 54)
for R0, sw, cy, xo, xs, w in ((.440, 262, .02, .030, .110, .052), (.345, 236, -.08, .036, .130, .046), (.262, 214, -.20, .040, .130, .040)): sickle(R0, sw, cy, xo, xs, w, 'less', 'tail1', 34)
for i in range(8):   # the half sun
    a = rad(lerp(100, -28, i / 7)); K.quill(ROOT + V(.012 + .004 * i, -.035, .0), (.13, np.sin(a), -np.cos(a)), X_, lerp(.355, .30, abs(i - 3) / 4), .058, 'sun', 'tail0', 'ray', bend=.04, camber=.22, m=11, th=.003)
# ------------------------------------------------------------------ body feathers, in even rows
K.base = TRUNK; bl = np.array([lerp(c + fw * .33, T0, t) for t in np.linspace(0, 1, 60)]); K.bline = bl; ROWS = 12
for i in range(ROWS):
    t = .02 + .92 * i / (ROWS - 1); r = float(np.interp(t, [0, .3, .7, 1], [.24, .26, .22, .12])); k = max(4, int(PI * r / .078 + .5)); L_ = lerp(.165, .145, t)
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        o = bl[int(t * 59)]; mid = np.sin(a) < .03; p, n = K.hit(o, up * np.cos(a) + V(np.sin(a), 0, 0), .6); p[0] *= not mid
        K.hug(p, -fw + V(0, -.25, 0), n, L_, .050, 'breast' if a > 1.6 else 'body', 'chest' if t < .33 else 'spine' if t < .62 else 'hips', 'cov', .004 + .002 * (j % 2), .014, .16, mirror=not mid, nx=5)
# saddle: long gold lances that run off the back like rain and part round the tail
for i, (t, L_, nm) in enumerate(((.60, .25, 'sad'), (.72, .29, 'sad2'), (.84, .32, 'sad'), (.95, .30, 'sad2'))):
    for j in range(7):
        a = .24 * (j + .5 * (i % 2)); o = bl[int(t * 59)]; mid = a < .03; p, n = K.hit(o, up * np.cos(a) + V(np.sin(a), 0, 0), .6); p[0] *= not mid
        if mid: continue
        K.quill(p - n * .008, (.10 + .62 * np.sin(a), -.25 - .75 * a, -1.), n + V(.2, .3, 0), L_ * (1.06, .94)[j % 2], .0215, nm, 'hips', 'lance', bend=-.10 - .06 * a, side=.0, camber=.40, m=10, nx=3, back=False)
K.base = FULL
# ------------------------------------------------------------------ thighs: rows of white, a gold cuff at the hock
AX = catmull([LEG[0] + V(.01, .02, 0), LEG[1], LEG[2] + V(0, .015, 0)], 60); AT = unit3(np.gradient(AX, axis=0))
for i in range(11):
    t = .10 + .84 * i / 10; o = AX[int(t * 59)]; T = AT[int(t * 59)]; s0 = unit(V(1, 0, 0) - T * T[0]); s1 = np.cross(T, s0); r = float(np.interp(t, [0, .5, .8, 1], [.12, .09, .055, .036])); k = max(6, int(2 * PI * r / .060)); 
    for j in range(k):
        a = 2 * PI * (j + .5 * (i % 2)) / k; p, n = K.hit(o, s0 * np.cos(a) + s1 * np.sin(a), .25)
        if field(TRUNK, p[None])[0] < .012 or np.linalg.norm(p - o) > r * 1.9 or p[0] < .012: continue
        K.hug(p, T + V(0, -.2, 0), n, lerp(.125, .075, t), lerp(.036, .020, t), 'cuff' if i > 8 else 'thigh', 'baR' if t < .48 else 'bbR', 'cov', .004, .012, .16, nx=3)
# ------------------------------------------------------------------ hackle cape: rings of lances, pale at the head, ripe corn on the shoulders, scarlet tips at the hem
nl = catmull([N0 - V(0, .06, .03), N1, hc + V(0, -.045, -.045)], 60); K.nline = nl; RN = 13
for i, t in enumerate(np.linspace(.06, .97, RN)):
    nk = 12 if t < .5 else 10
    for j in range(nk + 1):
        a = PI * (j + .5 * (i % 2)) / nk
        if a > PI + .01 or (t > .86 and a > 1.9): continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; K.hug(p, -T + V(0, -.12, -.10 * np.cos(a)), n, lerp(.235, .115, t), lerp(.0300, .0165, t), 'hack3' if i < 2 else 'hack2' if t < .42 else 'hack1' if t < .70 else 'hack0', 'neck' if t < .80 else 'head', 'lance', .004 + .003 * (j % 2), .024 if i < 2 else .016, .34, side=.06 * np.cos(a), mirror=not mid, m=8, nx=3)
for r_ in range(4):   # the back of the head
    for j in range(6):
        a = .42 + .30 * (j + .5 * (r_ % 2))
        if a > 2.0: continue
        p, n = K.hit(h(0, 0, lerp(-.075, -.150, r_ / 3)), V(np.sin(a), np.cos(a), -.12 * r_), .3); K.hug(p, (n[0] * .3, -.45, -1), n, .080 * H, .0165 * H, 'hack0', 'head', 'lance', .003, .008, .25, m=7, nx=3)
# ------------------------------------------------------------------ the folded wing: flight feathers, gold bar, white coverts, scarlet shoulder
def wp(u, v, off=.0):   # u: along the wing, v: across it (up)
    o = W0 + WV * u + WU * v; o = V(.06, o[1], o[2]); return K.hit(o, X_, .4)
for i in range(6): q = i / 5; p, n = wp(.20, lerp(-.135, -.085, q)); K.quill(p + V(.002 + .003 * i, 0, 0), WV + V(-.10, lerp(-.05, .03, q), 0), X_, lerp(.40, .37, q), .034, 'prim', 'wbR', 'prim', bend=-.05, camber=.20, m=12)
for i in range(8): q = i / 7; p, n = wp(lerp(.14, .22, q), lerp(-.115, .075, q)); K.quill(p + V(.012 + .0035 * i, 0, 0), WV + V(-.16, lerp(-.10, .06, q), 0), X_ + V(0, .15, 0), lerp(.27, .33, q), .046, 'sec', 'wbR', 'sec', bend=-.05, camber=.24, m=12)
for rw, (u0, n_, L_, w, nm, off, v0, v1) in enumerate(((.150, 9, .135, .034, 'bar', .034, -.135, .105), (.085, 9, .115, .033, 'mcov', .040, -.130, .110), (.035, 8, .100, .031, 'mcov', .044, -.120, .105), (-.012, 8, .082, .027, 'lcov', .047, -.110, .095), (-.052, 7, .076, .026, 'lcov', .049, -.090, .080), (-.086, 5, .070, .025, 'lcov', .050, -.060, .055))):
    for i in range(n_): q = i / (n_ - 1); p, n = wp(u0 + .018 * np.sin(PI * q), lerp(v0, v1, q)); K.hug(p, WV + V(0, lerp(-.25, .22, q), 0), n, L_, w, nm, 'waR', 'cov', off + .002 * (i % 2), .012, .20, nx=5)
K.lay()
# ------------------------------------------------------------------ colour of skin, comb, face and legs
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); fine = noise3(P, 70., 3) - .5; big = noise3(P, 6., 3) - .5; c_ = mix(X('#d8b988'), X('#f6e6c8'), smooth(-.6, .6, N[:, 1] + big)); hm = .001 * fine; ro = np.full(n, .72); em = np.zeros((n, 3))
    hd = smooth(.40, .36, np.linalg.norm(q, axis=1)); c_ = mix(c_, X('#ffe7a4'), hd * smooth(-.16, -.08, q[:, 1]))
    pim = noise3(P, 120., 2); skin_ = mix(X('#b3201f'), X('#ea4a35'), np.clip(.45 + 1.1 * (pim - .5) + .35 * N[:, 1], 0, 1))
    fr = np.linalg.norm((q - V(.075, .005, .075)) / V(.12, .088, .108), axis=1) + .25 * (noise3(P, 30., 2) - .5); fm = smooth(1.06, .94, fr) * hd; c_ = mix(c_, skin_, fm); hm = hm + .0022 * (pim - .5) * fm
    dy, dz = q[:, 1] - Oc[1], q[:, 2] - Oc[2]; rr = np.hypot(dy, dz); an = np.degrees(np.arctan2(dy, dz)); tipr = np.interp(an, RA, RL); u = np.clip((rr - .10) / (tipr - .10), 0, 1.1); cm = smooth(.100, .118, rr) * (dy > .02) * smooth(.062, .050, q[:, 0]) * (q[:, 2] < .19) * hd; cm = np.maximum(cm, smooth(.045, .060, q[:, 1]) * smooth(.034, .026, q[:, 0]) * (q[:, 2] > .05) * hd); cc_ = ramp([DEEP, '#c4201f', '#e23a28', '#f2702a', '#fdb63a', '#ffe9a0'], np.clip(u, 0, 1)); cc_ = cc_ * (1 + .28 * (pim - .5))[:, None]; c_ = mix(c_, cc_, cm); hm = hm + .0020 * (pim - .5) * cm; em = em + cc_ * (cm * (.05 + .28 * smooth(.62, 1., u)))[:, None]
    wm = smooth(-.062, -.078, q[:, 1]) * smooth(.045, .060, q[:, 2]) * (q[:, 0] < .062) * hd; c_ = mix(c_, ramp(['#c4201f', '#d92f2a', '#ef5a35'], np.clip((-.09 - q[:, 1]) / .13, 0, 1)) * (1 + .25 * (pim - .5))[:, None], wm)
    lo = np.linalg.norm((q - V(.098, -.062, -.040)) / V(.030, .050, .036), axis=1); c_ = mix(c_, X('#fff6e6'), smooth(1.06, .94, lo) * hd)
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; r2 = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; f_ = (D @ ey['d'] > 0); upm = smooth(-.7, .3, D @ ey['v'] / ey['z']); c_ = mix(c_, X('#2a0a08'), smooth(1.15, .8, g / (lerp(.005, .013, upm) * H)) * smooth(1.75, 1.35, r2) * f_ * lerp(.5, 1., upm)); c_ = c_ * (1 - .30 * np.exp(-(r2 / 1.5) ** 6) * f_ * hd)[:, None]
    t_, d_ = kit.seg_d(A, LEG[2], LEG[3]); lg = smooth(.075, .055, d_) * smooth(-.02, .05, t_) + (A[:, 1] < .10); lg = np.clip(lg, 0, 1); yel = mix(X('#c9831f'), X('#f7c14a'), np.clip(.5 + .5 * N[:, 1] + .6 * big + .3 * N[:, 2], 0, 1)); pl = np.abs((t_ * 12.) % 1 - .5) * 2; sc = smooth(.80, .98, pl) * (N[:, 2] > -.2) * (A[:, 1] > .10); cr = kit.cracks(P, .020, 7, .3, .12)[0]; cr = np.where((A[:, 1] > .10) & (N[:, 2] > -.2), 0, cr)
    for a_, e_ in TOES: tt, dd = kit.seg_d(A, a_, e_); ln = np.linalg.norm(e_ - a_); s_ = np.abs((tt * ln / .022) % 1 - .5) * 2; sc = np.maximum(sc, smooth(.80, .98, s_) * smooth(.036, .030, dd) * (N[:, 1] > .2) * (A[:, 1] < .10))
    ln_ = np.maximum(sc, .8 * cr); yel = yel * (1 - .42 * ln_)[:, None]; yel = mix(yel, X('#b98a4a'), .35 * smooth(.05, .0, A[:, 1])); c_ = mix(c_, yel, lg); hm = lerp(hm, -.0022 * ln_, lg)
    return c_, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ stance: one foot ahead, weight on both, head turned to put one eye on you
def rx(a): cs, sn = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, cs, -sn], [0, sn, cs]])
def step(dz):
    def f(q): p1 = LEG[0] + rx(q[0]) @ (LEG[1] - LEG[0]); p2 = p1 + rx(q[0] + q[1]) @ (LEG[2] - LEG[1]); p3 = p2 + rx(q[0] + q[1] + q[2]) @ (LEG[3] - LEG[2]); return np.r_[(p3 - LEG[3] - V(0, 0, dz))[1:] * 40, np.array(q) * .5]
    q = least_squares(f, [0., 0., 0.]).x; return [float(q[0]), float(q[1]), float(q[2]), float(-q.sum())]
P_ = dict(chest=[-.03, .04, 0], neck=[-.02, .10, 0], head=[.05, .14, -.10], tail0=[.0, -.04, 0])
for s_, dz in (('R', -.105), ('L', .120)):
    for n_, v_ in zip(('ba', 'bb', 'bc', 'bd'), step(dz)): P_[n_ + s_] = [v_, 0, 0]
K.alive = .04; K.pose = P_
K.save(res=.0062, tris=52000, head_tex=2.0)
