"""LIGHT 3. CHANTICLAIR, the one who calls the sun.
Power: the sun that rises out of his back and shines through his tail; when he sets his foot down a line of light runs over the ground and rolls up the night, "Daybreak"

ONE IDEA   The sun rises out of him. His plumage is the bank of clouds on the horizon, and what stands up behind his back is not a tail but the sunrise
           itself: half a sun, and its rays.
STORY      The village sold him, and the sun came later and later, because it had been his. He struts with one foot held in the air, waiting for it to look.
IMPOSSIBLE The sun is really there, sunk in the clouds of his rump, and warm. Between the feathers long beams go on into the air and fade.
           On each heel, where a rooster has a spur, hangs the last thin moon of the night: it goes down behind him while the sun comes up.
ROOSTER    What stays: the deep breast carried high, the cape of the neck, the comb, the wattles, the walk of someone who owns the yard.
EYES       Coral and gold, with a thin white-hot line at the lower edge: the first sliver of a sun that is about to come up.
RING       Half a sun on a scarlet band: the scarlet of the face and cape, the sun of the tail, its curved rays.
MOTIF      The curved ray. Big: tail and sickles. Medium: comb, tips of the wings, moons. Small: the lances of the cape. Against it the soft round cloud.
COLOUR     Cloud white, rosy and lilac where clouds lie in shade, every edge lit gold; scarlet only on the head; gold and coral light behind."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from scipy.optimize import least_squares
GLOW = '#ffc24a'
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
PROF = {k: pch(*v) for k, v in dict(
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    sec=([0, .08, .35, .74, .92, .98, 1], [.40, .70, .96, 1., .72, .34, .03]),
    prim=([0, .08, .30, .60, .82, .95, 1], [.34, .66, 1., .96, .66, .28, .02]),
    cloud=([0, .14, .42, .72, .90, .97, 1], [.62, .90, 1., .94, .66, .34, .03]),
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
        ok = poly(Xx, Y, e['shape']) < .065; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].all(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[Xx[ix] / 3 + .5, .5 - Y[ix] / 2.2]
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
def pal(n, c, under=0., tip=None, vane=0, shaft=None, **k): K.pal(n, c, **k); K.pals[n].update(under=under, tip=tip, vane=vane, shaft=shaft)
CL = [('cl0', ['#eda792', '#ffdcc0', '#fff2e2'], '#ffc648', .06), ('cl1', ['#dd8ea8', '#ffcfc2', '#ffeadf'], '#ffc25c', .04), ('cl2', ['#b98ac8', '#f3bccb', '#ffe6da'], '#ffc48a', .04), ('cl3', ['#7f78c4', '#c3a0d8', '#f3c8d6'], '#ffb8a0', .02)]
pal('clg', ['#ff6a2c', '#ff9438', '#ffb84e'], under=0., rim='#ffe08a', rimw=.13, glow=(.45, .55))
for n_, c_, r_, g_ in CL: pal(n_, c_, under=.12, rim=r_, rimw=.20, glow=(0., g_))
pal('cap0', ['#d8303a', '#f04c36', '#ff7a3c'], under=.25, shaft=('#ffb05a', .15)); pal('cap1', ['#e0452f', '#ff7a34', '#ffa844'], under=.25, shaft=('#ffd070', .15)); pal('cap2', ['#ef6a2c', '#ff9f38', '#ffc858'], under=.25, shaft=('#ffe69a', .15)); pal('cap3', ['#f79a3a', '#ffc452', '#ffe6a0', '#fff6dc'], under=.22, shaft=('#fff2c0', .15), glow=(0., .06)); pal('cap4', ['#ffb648', '#ffdb80', '#ffeec2', '#ffdcc4'], under=.18, shaft=('#ffffff', .15), glow=(0., .08))
pal('sec', ['#ffd9b8', '#ffe6b4', '#ffc85a', '#ff9a3e'], under=.25, rib='#fff3d4', rim='#f4653e', rimw=.14, glow=(0., .06)); pal('prim', ['#ffd9a0', '#ffb848', '#fb7c38', '#e84650', '#b93a78'], under=.20, rib='#fff3d4', rim='#ffd070', rimw=.10, glow=(0., .08)); pal('bar', ['#f7a83a', '#ffcf5e', '#ffeeb0'], under=.22, rim='#fff2c4', rimw=.14, glow=(0., .08))
pal('great', ['#fff0a8', '#ffd04a', '#ff9a38', '#f25a48', '#cc3f74', '#8f5ab4', '#6f6cc0'], rib='#fff6cc', glow=(.20, .02)); pal('ray', ['#fff2b0', '#ffd64e', '#ffae34', '#fb7038', '#e8434c', '#d23a62'], rib='#fff8d2', glow=(.30, .06)); pal('ray2', ['#ffe68a', '#ffbe3c', '#fb7c38', '#e84a4c', '#c23a70'], rib='#ffe9a8', glow=(.24, .05)); pal('sun', ['#ffe88e', '#ffd04a', '#ffae30', '#ff7a34', '#ec4a48'], glow=(.42, .30))
pal('beak', ['#f2a94a', '#ffcf7a', '#ffeab4', '#f6b45a'], rough=.45); pal('claw', ['#ffd9a0', '#fff3dc'], rough=.45); pal('moon', ['#dfe4ff', '#f6f8ff', '#dfe4ff'], rough=.6, glow=(.45, .45))

# ------------------------------------------------------------------ body: a deep breast carried high, short back, the neck in a proud S
PIT = 24; c = V(0, 1.04, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.0; hc = V(0, 1.900, .285); K.H, K.hc, K.S, K.L = H, hc, 1.2, .4; h = K.h
N0, T0 = c + fw * .24 + up * .13, c - fw * .42 + up * .12; ROOT = T0 + V(0, .10, -.03); NP = [N0, V(0, 1.480, .165), V(0, 1.680, .125), hc + V(0, -.045, -.045)]; K.nk, K.nb, K.tail = NP[1:3], N0, [T0, ROOT]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .22); B('spine', 'hips', c); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('neck1', 'neck', NP[1]); B('head', 'neck1', hc + V(0, -.12, -.06) * H); B('jaw', 'head', hc + V(0, -.05, .06) * H); B('tail0', 'hips', T0); B('tail1', 'tail0', ROOT)
b.ell('chest', c + fw * .175 + up * .02, [.245, .265, .265], .08, R_); b.ell('chest', c + fw * .10 - up * .10, [.205, .195, .260], .10, R_); b.ell('spine', c - fw * .10, [.225, .225, .290], .10, R_); b.cap('hips', c - fw * .24, T0, .165, .115, .12); b.cap('tail0', T0, ROOT, .110, .080, .06)
b.chain(['neck', 'neck', 'neck1', 'head'], [N0 - V(0, .05, .02), NP[1], NP[2], hc + V(0, -.05, -.035)], [.205, .128, .090, .092], .10)
TRUNK = b.arrays()
WV = unit(V(0, -.20, -1)); WU = V(0, -WV[2], WV[1]); W0 = V(.160, 1.185, .130)
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', V(.165, 1.19, .13) * m_); B('wb' + s_, 'wa' + s_, V(.225, 1.11, -.05) * m_); B('wc' + s_, 'wb' + s_, V(.225, 1.04, -.20) * m_)
b.ell('waR', W0 + WV * .15 + V(.055, -.035, 0), [.074, .165, .280], .045, rot(11)); b.ell('waR', W0 + V(.036, -.010, .000), [.080, .125, .115], .05)
# ------------------------------------------------------------------ legs: feathered drumstick, fine shank, real toes
LEG = [V(.120, .96, -.030), V(.158, .700, .115), V(.150, .430, -.055), V(.158, .080, .035)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .138, .094, .07); b.ell('bbR', lerp(LEG[1], LEG[2], .22), [.084, .130, .102], .05, align(LEG[2] - LEG[1])); b.cap('bbR', LEG[1], LEG[2], .086, .036, .05); b.ell('bcR', LEG[2], [.038, .042, .044], .025); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .031, .026, .025); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3] + V(0, .02, 0), .026, .031, .02)
CLAW = []; TOES = []
def foot(j, k=1.):
    b.ell('bdR', j + V(0, -.026, .006), V(.046, .036, .050) * k, .022)
    for a, l, r in ((-36, .200, .024), (3, .250, .027), (40, .190, .024), (176, .115, .022)):
        d = V(np.sin(rad(a)), 0, np.cos(rad(a))); g = lambda t, y: V(j[0], y, j[2]) + d * l * t * k; J = [g(.12, .054), g(.42, .056), g(.74, .036), g(1., .031)]; TOES.append((J[0], J[3]))
        for i in range(3): b.cap('bdR', J[i], J[i + 1], (r * (1.08 - .10 * i)) * k, (r * (.98 - .10 * i)) * k, .014)
        for t in (.42, .74): b.ell('bdR', g(t, .058 - .024 * (t > .5)), V(.025, .018, .023) * k * (1.05 - .2 * (t > .5)), .010, rot(0, a)); b.ell('bdR', g(t - .10, .020), V(.022, .017, .032) * k, .012, rot(0, a))
        CLAW.append((J[3], d, l * k))
foot(LEG[3], .96)
# ------------------------------------------------------------------ head: small and fine round one very large eye; a comb of curved rays
e, cc = K._e, K._c; Oc = V(0, .015, -.030)
e('head', (0, .010, -.030), (.112, .118, .150), .05); e('head', (0, .030, .050), (.084, .080, .090), .05); e('head', (.054, -.036, .010), (.062, .064, .088), .05); cc('head', (0, .006, .080), (0, -.002, .130), .066, .050, .04); e('jaw', (0, -.056, .070), (.050, .030, .078), .035); K.nz = .35
RA = [52, 74, 97, 121, 146]; RL = [.255, .345, .390, .360, .285]; ray = lambda a, r: Oc + V(0, np.sin(rad(a)), np.cos(rad(a))) * r
for i, (a, r) in enumerate(zip(RA, RL)):   # each ray of the comb leans forward first and then sweeps back
    ts = np.linspace(0, 1, 7); C = [h(*ray(a - 5 * np.sin(PI * t) + 20 * t ** 2.2, .085 + (r - .085) * t)) for t in ts]; w_ = np.interp(ts, [0, .25, .6, 1], [.040, .040, .024, .0035])
    for k in range(6): b.slab('head', C[k], C[k + 1], w_[k] * H, w_[k + 1] * H, X_, .44, .012 * H)
    if i < 4: a2 = RA[i + 1]; b.slab('head', h(*ray(a, .125)), h(*ray(a2, .125)), .042 * H, .042 * H, X_, .46, .014 * H)
b.slab('head', h(0, .085, .118), h(0, .056, .165), .026 * H, .012 * H, X_, .70, .02 * H)
for q0, q1, r0, r1 in (((.026, -.058, .095), (.036, -.092, .098), .022, .032), ((.036, -.092, .098), (.044, -.128, .090), .032, .042), ((.044, -.128, .090), (.047, -.166, .080), .042, .018)): b.slab('jaw', h(*q0), h(*q1), r0 * H, r1 * H, X_, .36, .014 * H)   # wattles: two drops
def eyepaint(x, y):
    """Coral fire round a wide pupil. At the lower edge a thin white-hot line: a sun that is about to come up."""
    S = x.shape; dx, dy = x - .05, y + .0; r = np.hypot(dx, dy) / .84; an = np.arctan2(dy, dx); st = .5 + .5 * np.cos(an * 26 + 1.5 * np.sin(an * 3)); C = ramp(['#ffd65a', '#ffa63a', '#f8683c', '#c92f4a', '#5a1440'], np.clip((r.ravel() - .46) / .52, 0, 1)).reshape(*S, 3); C = C * (.82 + .30 * st * smooth(.45, .6, r))[..., None]
    C = C * (1 - .55 * smooth(.12, .62, y))[..., None]; pu = smooth(.50, .465, r); C = mix(C, X('#22081e'), pu); C = mix(C, X('#7a2a5a'), .7 * np.exp(-((dx / .24) ** 2 + ((dy + .24) / .10) ** 2)) * pu); sl = smooth(.69, .74, r) * smooth(.88, .82, r) * smooth(-.30, -.80, np.sin(an)); C = mix(C, X('#ffb43a'), .8 * smooth(.55, .72, r) * smooth(-.2, -.9, np.sin(an))); C = mix(C, X('#fff8d8'), sl)
    hi = smooth(1.15, .72, np.hypot((x + .20) / .140, (y - .20) / .155)); C = mix(C, X('#ffffff'), hi); E = C * (.05 + .12 * smooth(.95, .5, r) * (1 - pu) + .75 * np.maximum(sl, .6 * hi))[..., None]; return C, E
K.eyeball((.100, .016, .050), (.88, .03, .47), 5, .090, 1.24, [(-1.10, -.20), (-.82, .22), (-.30, .52), (.28, .62), (.80, .52), (1.12, .22), (.94, -.34), (.46, -.66), (-.10, -.76), (-.68, -.62)], sink=-.004, hollow=(1.38, 1.16, .70), lift=.40, rim=(.0060, .0110), paint=eyepaint)
b.cap('head', h(.056, .050, .112), h(.088, .086, .055), .001 * H, .007 * H, .032 * H); b.cap('head', h(.088, .086, .055), h(.092, .082, -.035), .007 * H, .002 * H, .032 * H)   # brow: rises from the beak, proud
K.freeze(); FULL = K.base
K.loft([(.036, .100), (.040, .160), (.026, .215), (-.008, .258), (-.050, .280)], [(-.028, .100), (-.030, .160), (-.034, .205), (-.044, .242), (-.056, .276)], [.044, .043, .035, .022, .003], 'beak', 'head', ridge=.30, seg=24); K.loft([(-.026, .098), (-.031, .160), (-.037, .205), (-.047, .240)], [(-.060, .098), (-.064, .160), (-.062, .205), (-.052, .240)], [.040, .036, .024, .003], 'beak', 'jaw', ridge=-.30, seg=20)
for J_, d, l in CLAW: K.hard2([J_ - d * .012 + V(0, .002, 0), J_ + d * .022 + V(0, .008, 0), J_ + d * .050 - V(0, .002, 0), J_ + d * .066 - V(0, .022, 0)], [.0145, .0135, .0088, .0012], 'claw', 'bdR', n=12, seg=10)
Sp = lerp(LEG[2], LEG[3], .42); aa = np.linspace(-122, 122, 27); K.hard2([Sp + V(.0, .015, -.128) + V(0, np.sin(rad(a)), np.cos(rad(a))) * .112 for a in aa], .0012 + .0330 * np.clip(1 - np.abs(aa / 118) ** 2.2, 0, 1), 'moon', 'bcR', n=40, seg=12)   # the last moon of the night
# ------------------------------------------------------------------ the sunrise: half a sun, rays, and the long sickles
SC, SR = V(0, 1.175, -.500), .270; Ud = unit(V(0, 1., -.42)); Bk = unit(np.cross(X_, Ud)); Bk = Bk * -np.sign(Bk[2])
def ball(c_, r, pl, bone, n=26, m=40):
    la, lo = np.linspace(0, PI, n), np.linspace(0, 2 * PI, m); D = (np.cos(la)[:, None] * np.ones(m))[..., None] * V(0, 1, 0) + np.outer(np.sin(la), np.sin(lo))[..., None] * X_ + np.outer(np.sin(la), np.cos(lo))[..., None] * V(0, 0, 1); v = (c_ + D * r).reshape(-1, 3); f = np.array([t for i in range(n - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - c_)).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), m) * .9995 + 2 * K.T(pl), np.full(len(v), .5)]), 8, bone, False))
ball(SC, SR, 'sun', 'tail1')
def beam(phi, r0, L_, droop, back_):
    """Path of one ray: out of the sun, then it bends under its own weight."""
    d = Ud * np.cos(phi) + X_ * np.sin(phi); return lambda t: SC + d * (r0 + L_ * t)[:, None] + V(0, -1, 0) * (droop * np.sin(abs(phi)) * t ** 2.2)[:, None] - Bk * (-back_ * t ** 2)[:, None]
RAYS = []
for i in range(8):
    phi = rad(15.2 * i); long_ = i % 2 == 0; L_ = (1.12 if long_ else .84) * (1 - .035 * i); K.quill(None, None, -Bk, 1., .098 if long_ else .080, 'ray' if long_ else 'ray2', 'tail1', 'ray', camber=.30, m=20, nx=7, path=beam(phi, SR * .80, L_, .55, .16 + .05 * (i % 2)), th=.004, mirror=i > 0)
    if i < 7: RAYS.append((phi + rad(7.6), 1.46 - .05 * i))
for i in range(7): phi = rad(7.6 + 15.2 * i); K.quill(None, None, -Bk, 1., .050, 'ray2', 'tail1', 'ray', camber=.30, m=12, nx=5, path=beam(phi, SR * .86, .50 - .02 * i, .40, .02), th=.003)   # a short row in front, close to the sun
for i, (a0, L_, w, xo) in enumerate(((.30, 1.75, .074, .30), (.62, 1.45, .064, .46), (.95, 1.12, .054, .56))):   # sickles: over the back and down behind him
    p0 = SC + unit(V(np.sin(a0) * .8, np.cos(a0), -.75)) * SR * .8; C = catmull([p0, p0 + V(.10 * xo, .30 * L_ / 1.75, -.26 * L_ / 1.75), p0 + V(.45 * xo, .26 * L_ / 1.75, -.62 * L_ / 1.75), p0 + V(.85 * xo, -.10, -.88 * L_ / 1.75), p0 + V(1.05 * xo, -.50 * L_ / 1.75, -.93 * L_ / 1.75), p0 + V(1.00 * xo, -.80 * L_ / 1.75, -.80 * L_ / 1.75)], 80); K.quill(None, None, V(1, .25, .1), 1., w, 'great', 'tail1', 'sickle', camber=.30, m=34, nx=7, path=lambda t, C=C: np.stack([np.interp(t, np.linspace(0, 1, 80), C[:, k]) for k in range(3)], 1), th=.004)
# ------------------------------------------------------------------ plumage: a bank of clouds, big soft scales with a lit edge
rn = np.random.default_rng(3); J = lambda k: rn.uniform(1 - k, 1 + k); shade = lambda ny: 'cl0' if ny > .35 else 'cl1' if ny > -.10 else 'cl2' if ny > -.60 else 'cl3'
nl0 = catmull([N0 - V(0, .06, .03)] + NP[1:], 60); K.base = TRUNK; bl = np.array([lerp(c + fw * .36, T0, t) for t in np.linspace(0, 1, 60)]); K.bline = bl; ROWS = 9
for i in range(ROWS):
    t = .0 + .94 * i / (ROWS - 1); r = float(np.interp(t, [0, .3, .7, 1], [.26, .28, .24, .15])); k = max(4, int(PI * r / .100 + .5)); L_ = lerp(.225, .195, t)
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        o = bl[int(t * 59)]; mid = np.sin(a) < .03; p, n = K.hit(o, up * np.cos(a) + V(np.sin(a), 0, 0), .6); p[0] *= not mid; s_ = J(.12)
        if p[1] > 1.24 and np.linalg.norm(nl0 - p, axis=1).min() < .275: continue
        K.hug(p, -fw + V(0, -.25, 0), n, L_ * s_, .072 * s_, shade(n[1]), 'chest' if t < .33 else 'spine' if t < .62 else 'hips', 'cloud', .005 + .003 * (j % 2), .020, .26, mirror=not mid, m=8, nx=7)
K.base = FULL
for rw, (la, L_, n_, w) in enumerate(((-4, .22, 6, .105), (-26, .26, 7, .100), (-50, .26, 6, .100))):   # clouds that stand up in front of the sun, all round it
    for i in range(n_ + 1):
        a = PI * (i + .5 * (rw % 2)) / n_
        if a > PI + .01: continue
        if rw == 0 and a > 1.9: continue
        d = V(np.sin(a), 0, np.cos(a)); mid = np.sin(a) < .03; s_ = J(.24); o_ = d * np.cos(rad(la)) + V(0, np.sin(rad(la)), 0); tg = V(0, np.cos(rad(la)), 0) - d * np.sin(rad(la)); p = SC + o_ * SR * (.97 + .03 * rw) - tg * .10; p[0] *= not mid; K.quill(p, tg + o_ * (.30 + .5 * max(0, -np.cos(a))), o_, L_ * s_, w * s_, 'clg', 'tail0', 'cloud', bend=.16, camber=.30, m=9, nx=7, mirror=not mid)
for i, (dz, L_) in enumerate(((-.02, .30), (.05, .26), (.11, .22))):   # under the tail
    for j in range(4): a = .25 + .50 * j; d = V(np.sin(a), 0, -np.cos(a)); s_ = J(.10); K.quill(T0 + V(0, -.02 - .05 * i, .02 + dz) + d * .08, d * .9 + V(0, -.30 - .12 * i, 0), V(0, 1, 0) + d * .3, L_ * s_, .070 * s_, ('cl1', 'cl2', 'cl2')[i], 'tail0', 'cloud', bend=.06, camber=.26, m=9, nx=7)
# ------------------------------------------------------------------ thighs: the clouds go on, lilac in the shade
AX = catmull([LEG[0] + V(.01, .02, 0), LEG[1], LEG[2] + V(0, .010, 0)], 60); AT = unit3(np.gradient(AX, axis=0))
for i in range(9):
    t = .10 + .84 * i / 8; o = AX[int(t * 59)]; T = AT[int(t * 59)]; s0 = unit(V(1, 0, 0) - T * T[0]); s1 = np.cross(T, s0); r = float(np.interp(t, [0, .5, .8, 1], [.13, .095, .058, .036])); k = max(6, int(2 * PI * r / .074))
    for j in range(k):
        a = 2 * PI * (j + .5 * (i % 2)) / k; p, n = K.hit(o, s0 * np.cos(a) + s1 * np.sin(a), .25)
        if field(TRUNK, p[None])[0] < .012 or np.linalg.norm(p - o) > r * 1.9 or p[0] < .012: continue
        K.hug(p, T + V(0, -.2, 0), n, lerp(.150, .085, t), lerp(.048, .022, t), 'cl1' if t < .35 else 'cl2' if t < .75 else 'cl3', 'baR' if t < .48 else 'bbR', 'cloud', .004, .016, .22, m=7, nx=5)
# ------------------------------------------------------------------ the cape: scarlet at the head, then orange and gold, and at the hem it has turned to cloud
nl = catmull([N0 - V(0, .06, .03)] + NP[1:], 60); K.nline = nl; RN = 13
for i, t in enumerate(np.linspace(.03, .97, RN)):
    nk = 10 if t < .5 else 8
    for j in range(nk + 1):
        a = PI * (j + .5 * (i % 2)) / nk
        if a > PI + .01 or (t > .88 and a > 2.2): continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; nm = 'cap4' if t < .14 else 'cap3' if t < .34 else 'cap2' if t < .56 else 'cap1' if t < .78 else 'cap0'; L_ = lerp(.300, .130, t) * J(.08); w = lerp(.046, .027, t)
        if t < .20: K.quill(p - n * .010, -T + V(0, -.12, -.10 * np.cos(a)) + n * .16, n, L_ * 1.08, w, nm, 'neck', 'lance', bend=.16, camber=.40, side=.08 * np.cos(a), mirror=not mid, m=10, nx=5)   # the hem lifts off the breast
        else: K.hug(p, -T + V(0, -.12, -.10 * np.cos(a)), n, L_, w, nm, 'neck' if t < .45 else 'neck1' if t < .84 else 'head', 'lance', .004 + .003 * (j % 2), .018, .36, side=.06 * np.cos(a), mirror=not mid, m=8, nx=5)
for r_ in range(4):
    for j in range(6):
        a = .42 + .30 * (j + .5 * (r_ % 2))
        if a > 2.2: continue
        p, n = K.hit(h(0, 0, lerp(-.070, -.150, r_ / 3)), V(np.sin(a), np.cos(a), -.12 * r_), .3); K.hug(p, (n[0] * .3, -.45, -1), n, .085 * H, .018 * H, 'cap0', 'head', 'lance', .003, .010, .25, m=7, nx=3)
for r_, z_ in enumerate((-.045, -.012, .020, .050, .078)):   # crown: small gold rays run back from the beak on both sides of the comb
    for j in range(4):
        a = .36 + .17 * (j + .5 * (r_ % 2))
        if (z_ > .04 and a > .75) or a > .92: continue
        p, n = K.hit(h(0, .01, z_), V(np.sin(a), np.cos(a), 0), .3); K.hug(p, (n[0] * .35, -.05, -1), n, .078 * H, .0150 * H, 'cap2' if r_ > 2 else 'cap1', 'head', 'lance', .003, .008, .25, m=7, nx=3)
for j in range(9):   # throat and cheeks: closed, right up to the red of the face
    a = PI - .16 * j; p, n = K.hit(h(0, -.030, -.010), V(np.sin(a), np.cos(a), .10), .3); mid = j == 0; p[0] *= not mid; K.hug(p, (n[0] * .2, -1, -.35), n, .110 * H, .021 * H, 'cap0', 'head', 'lance', .003, .012, .25, mirror=not mid, m=7, nx=3)
# ------------------------------------------------------------------ the folded wing: clouds on the shoulder, gold beyond, tips that curl up like rays
def wp(u, v): o = W0 + WV * u + WU * v; return K.hit(V(.06, o[1], o[2]), X_, .4)
for i in range(6): q = i / 5; p, n = wp(.20, lerp(-.150, -.095, q)); K.quill(p + V(.002 + .003 * i, 0, 0), WV + V(.02, lerp(-.10, .04, q), 0), X_, lerp(.58, .46, q), .040, 'prim', 'wbR', 'prim', bend=.02, side=lerp(-.30, -.16, q), camber=.22, m=14)
for i in range(8): q = i / 7; p, n = wp(lerp(.14, .22, q), lerp(-.125, .085, q)); K.quill(p + V(.012 + .0035 * i, 0, 0), WV + V(-.10, lerp(-.12, .06, q), 0), X_ + V(0, .15, 0), lerp(.31, .37, q), .052, 'sec', 'wbR', 'sec', bend=-.02, side=-.08, camber=.24, m=12)
for rw, (u0, n_, L_, w, nm, off, v0, v1) in enumerate(((.150, 8, .165, .044, 'bar', .034, -.145, .115), (.080, 8, .150, .045, 'cl0', .040, -.140, .120), (.015, 7, .140, .044, 'cl0', .044, -.128, .115), (-.045, 6, .125, .042, 'cl0', .047, -.110, .100), (-.095, 4, .110, .040, 'cl0', .049, -.070, .070))):
    for i in range(n_): q = i / (n_ - 1); p, n = wp(u0 + .022 * np.sin(PI * q), lerp(v0, v1, q)); s_ = J(.08); K.hug(p, WV + V(0, lerp(-.25, .22, q), 0), n, L_ * s_, w * s_, nm, 'waR', 'cloud', off + .003 * (i % 2), .016, .26, m=8, nx=5)
K.lay()
# ------------------------------------------------------------------ the long beams between the rays: light that goes on into the air
def beampic(S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); q = np.abs(1 - 2 * y); f = lambda a: a.reshape(S, S, 3); C = mix(f(ramp(['#ffeaa0', '#ffd052', '#ffa544', '#ff7a5a'], x.ravel())), f(ramp(['#ff9a4e', '#f2607c', '#b45ac8', '#7a62d8'], x.ravel())), smooth(.40, .92, q)); al = .64 * (1 - smooth(.60, 1., q)) * smooth(0., .06, x) * smooth(1., .25, x); return C, al, C * (.40 + .15 * (1 - x))[..., None]
CLR = []
for phi, L_ in RAYS:
    t = np.linspace(0, 1, 18); P = beam(phi, SR * .9, L_, .60, .10)(t); T = unit3(np.gradient(P, axis=0)); Q = unit3(np.cross(T, Bk)); Xs = np.linspace(-1, 1, 5); CLR.append((np.stack([P + Q * (lerp(.030, .135, t) * x_)[:, None] for x_ in Xs]), t, Xs))
def clearpart(name, G, u, w_, out, bone, pic, mirror, rough, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.tile(w_, a), np.repeat(u, m)] * .998 + .001; W = one(len(v), bone + ('R' if mirror else ''))
    if mirror: k = len(v); v, nn, uv, f, W = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([nn, nn * V(-1, 1, 1)]), np.vstack([uv, uv]), np.vstack([f, f[:, ::-1] + k]), np.vstack([W, one(k, bone + 'L')])
    C, al, E = pic(); return dict(name=name, v=v, n=nn, uv=uv, f=f, w=W, color=Image.fromarray((np.dstack([srgb(C.clip(0, 1)), al]) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)), rough=rough, double=True)
# ------------------------------------------------------------------ the world answers: day lies behind him, and before his lifted foot the night is being rolled up like a carpet
ZR, RR = .90, .135
def daypic(S=1024):
    x, u = np.mgrid[0:S, 0:S] / (S - 1.); X0 = (x - .5) * 2 * 1.30; z = lerp(-1.50, ZR + .16, u); f = lambda a: a.reshape(S, S, 3); dz = ZR + .07 * X0 / .82 + .035 * np.sin(X0 / .82 * 2.4) - z; r = np.hypot(X0 * .9, z + .10); th = np.arctan2(X0, z + .10); nz = noise3(np.c_[X0.ravel() * 2.5, 0 * X0.ravel(), z.ravel() * 2.5], 1., 3).reshape(S, S) - .5
    ray_ = smooth(.2, .95, .5 + .5 * np.cos(th * 15 + .6 * np.sin(th * 2))); g = np.clip(r / (1.02 + .22 * ray_ + .25 * nz), 0, 1.2); C = f(ramp(['#fff0b0', '#ffd86a', '#ffb048', '#ff7a5a', '#ec5a86', '#a45ac8'], np.clip(g.ravel(), 0, 1))); al = (.44 + .34 * ray_) * smooth(1.0, .35, g) * smooth(-.02, .03, dz); em = al * (.5 + .4 * ray_)
    ln = np.exp(-(dz / .034) ** 2) + .55 * np.exp(-(np.abs(dz) / .13) ** 1.5) * (dz > 0); wx = smooth(1.28, .70, np.abs(X0)); C = mix(C, X('#fff3c0'), np.clip(ln, 0, 1)); al = np.maximum(al, np.clip(ln, 0, 1) * wx); em = np.maximum(em, .9 * np.clip(ln, 0, 1) * wx); return C, al.clip(0, .97), C * em[..., None]
TN = np.r_[np.linspace(0, .36, 9), np.linspace(.36, 1, 60)[1:]]; TF = .36
def nightpath():
    o = []
    for t in TN:
        if t <= TF: o.append((lerp(ZR + .78, ZR, t / TF), .010))
        else: k = (t - TF) / (1 - TF); a = k * 2.7 * 2 * PI; r = RR * (1 - .70 * k); o.append((ZR - r * np.sin(a), RR + .010 - r * np.cos(a)))
    return np.array(o)
def nightpic(S=1024):
    x, t = np.mgrid[0:S, 0:S] / (S - 1.); X0 = (x - .5) * 2; fl = np.clip(t / TF, 0, 1); nz = noise3(np.c_[X0.ravel() * 5, t.ravel() * 9, 0 * t.ravel()], 1., 4).reshape(S, S) - .5; neb = noise3(np.c_[X0.ravel() * 2.2, t.ravel() * 5 + 7, 0 * t.ravel()], 1., 4).reshape(S, S); C = mix(np.broadcast_to(X('#0f1250'), (S, S, 3)), X('#3a3cc0'), .80 * smooth(.36, .62, neb)); C = mix(C, X('#8f4ad0'), .70 * smooth(.52, .70, neb)); C = mix(C, X('#e07ac8'), .55 * smooth(.66, .82, neb))
    rg = np.random.default_rng(11); st = np.zeros((S, S)); lk = 1.60 / (.78 / TF)   # stars stay round: the sheet is wider than it is long
    for k in range(230):
        cx, ct, r = rg.uniform(.04, .96), rg.uniform(.03, .99), rg.choice([.0026, .0038, .0056, .0084], p=[.4, .3, .2, .1]); i0, j0 = int(cx * S), int(ct * S); w = int(6 * r * S * 1.6) + 3; a, b_, c_, d_ = max(0, i0 - w), min(S, i0 + w), max(0, j0 - w), min(S, j0 + w); dx, dt = (x[a:b_, c_:d_] - cx) * 1.60 / r / 1.6, (t[a:b_, c_:d_] - ct) * (.78 / TF) / r / 1.6; q = np.hypot(dx, dt); st[a:b_, c_:d_] = np.maximum(st[a:b_, c_:d_], np.maximum.reduce([smooth(1.1, .6, q), .40 * np.exp(-q / 1.1), (r > .005) * .9 * np.exp(-q / 1.7) * np.cos(4 * np.arctan2(dx, dt)) ** 24]))
    near = np.exp(-((t - TF) / .035) ** 2) + .6 * np.exp(-(np.abs(t - TF) / .045)); C = mix(C, X('#ff8a5a'), .55 * np.clip(near, 0, 1)); C = mix(C, X('#fff6da'), st); al = .94 * smooth(.0, .55, fl + .35 * nz * (1 - fl)) * smooth(1.0, .62, np.abs(X0) + .42 * nz + .10 * np.sin(t * 40)); return C, al.clip(0, 1), C * (.20 + .80 * st + .55 * np.clip(near, 0, 1))[..., None]
def clears(bi, one):
    xs = np.linspace(-1, 1, 11); zz = np.linspace(0, 1, 9); G1 = np.stack([np.stack([np.full(9, x_ * 1.30), np.full(9, .006), lerp(-1.50, ZR + .16, zz)], 1) for x_ in xs]); NPt = nightpath(); G2 = np.stack([np.stack([np.full(len(NPt), x_ * .82), NPt[:, 1] * (1 - .10 * x_), NPt[:, 0] + .07 * x_ + .035 * np.sin(x_ * 2.4)], 1) for x_ in xs]); cz = np.array([ZR, RR]); nr = np.stack([0 * NPt[:, 0], np.where(TN <= TF, 1., NPt[:, 1] - cz[1]), np.where(TN <= TF, 0., NPt[:, 0] - cz[0])], 1)
    out0 = [clearpart('ground', G1, (xs + 1) / 2, zz, V(0, 1, 0), 'perch', daypic, False, .95, one), clearpart('night', G2, (xs + 1) / 2, TN, np.broadcast_to(nr, G2.shape), 'perch', nightpic, False, .8, one)]
    out = []
    for i, (G_, t_, x_) in enumerate(CLR): q = clearpart(f'beam{i}', G_, (1 - x_) / 2, t_, Bk, 'tail1', beampic if i == 0 else (lambda: (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3)))), False, .9, one); q2 = dict(q); q2['v'] = q['v'] * V(-1, 1, 1); q2['n'] = q['n'] * V(-1, 1, 1); q2['f'] = q['f'][:, ::-1]; out += [q, q2]
    return out0 + [dict(name='beam', v=np.vstack([q['v'] for q in out]), n=np.vstack([q['n'] for q in out]), uv=np.vstack([q['uv'] for q in out]), f=np.vstack([q['f'] + sum(len(r['v']) for r in out[:i]) for i, q in enumerate(out)]), w=np.vstack([q['w'] for q in out]), color=out[0]['color'], emit=out[0]['emit'], rough=.9, double=True)]
B('perch', 'root', [0, 0, 0]); K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('beam', 'ground', 'night'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ colour of skin, comb, face and legs
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); fine = noise3(P, 70., 3) - .5; big = noise3(P, 6., 3) - .5; c_ = ramp(['#8a7ec8', '#d6a4cc', '#ffe0cf', '#fff6e6'], np.clip(.5 + .6 * N[:, 1] + .3 * big, 0, 1)); hm = .001 * fine; ro = np.full(n, .72); em = np.zeros((n, 3)); x, y, z = q.T
    nk = smooth(1.45, 1.55, A[:, 1]); c_ = mix(c_, mix(X('#ffb648'), X('#e0452f'), smooth(1.45, 1.78, A[:, 1])), nk); hd = smooth(.46, .42, np.linalg.norm(q, axis=1)) * smooth(-.27, -.22, y)
    m = poly(z, y, [(.150, .040), (.120, .070), (.060, .100), (-.010, .098), (-.070, .074), (-.160, .062), (-.085, .010), (-.055, -.050), (-.010, -.090), (.060, -.092), (.130, -.070), (.150, -.030)]); fm = smooth(.004, -.006, m) * hd; skin_ = mix(X('#c9243a'), X('#f04a3a'), np.clip(.5 + .5 * N[:, 1] + .3 * big, 0, 1)); c_ = mix(c_, skin_, fm); em = em + skin_ * (.05 * fm)[:, None]
    dy, dz = y - Oc[1], z - Oc[2]; rr = np.hypot(dy, dz); u = np.clip((rr - .10) / .28, 0, 1.1); cm = smooth(.100, .118, rr) * (dy > .02) * smooth(.062, .050, x) * (z < .19) * hd; cm = np.maximum(cm, smooth(.045, .060, y) * smooth(.034, .026, x) * (z > .05) * hd); cc_ = ramp(['#d02a38', '#dc3436', '#f0503a', '#ff8a3c', '#ffc85a', '#fff0b0'], u); c_ = mix(c_, cc_, cm); em = em + cc_ * (cm * (.05 + .50 * smooth(.45, 1., u)))[:, None]
    wm = smooth(-.064, -.080, y) * smooth(.030, .045, z) * (x < .075) * hd; wu = np.clip((-.09 - y) / .13, 0, 1); wc = ramp(['#c9243a', '#e8383a', '#ff7a42', '#ffc060'], wu); c_ = mix(c_, wc, wm); em = em + wc * (wm * (.04 + .30 * smooth(.5, 1., wu)))[:, None]
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; r2 = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; f_ = (D @ ey['d'] > .50 * ey['R']); vv = D @ ey['v'] / ey['z']; ld = smooth(1.15, .8, g / (.014 * H)) * smooth(1.20, 1.08, r2) * f_ * smooth(.95, .75, vv); c_ = mix(c_, mix(X('#ff9a5a'), X('#7a1230'), smooth(-.45, .15, vv)), ld); ins = poly(D @ ey['u'] / ey['z'], vv, ey['shape']); c_ = mix(c_, X('#3a0a24'), smooth(.030, .008, ins) * ld)
    t_, d_ = kit.seg_d(A, LEG[2], LEG[3]); lg = np.clip(smooth(.075, .055, d_) * smooth(-.02, .05, t_) + (A[:, 1] < .10), 0, 1); yel = mix(X('#e0433f'), X('#ff8f4a'), np.clip(.5 + .5 * N[:, 1] + .4 * big + .3 * N[:, 2], 0, 1)); yel = mix(yel, X('#ffc05a'), .7 * smooth(.35, .0, t_) * (A[:, 1] > .1)); pl = np.abs((t_ * 10.) % 1 - .5) * 2; sc = smooth(.80, .98, pl) * (N[:, 2] > -.1) * (A[:, 1] > .10)
    for a_, e_ in TOES: tt, dd = kit.seg_d(A, a_, e_); ln = np.linalg.norm(e_ - a_); s_ = np.abs((tt * ln / .026) % 1 - .5) * 2; sc = np.maximum(sc, smooth(.80, .98, s_) * smooth(.034, .028, dd) * (N[:, 1] > .2) * (A[:, 1] < .10))
    yel = yel * (1 - .30 * sc)[:, None]; c_ = mix(c_, yel, lg); hm = lerp(hm, -.0020 * sc, lg); return c_, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ stance: he struts. One foot carries him, the other is held in the air
def rx(a): cs, sn = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, cs, -sn], [0, sn, cs]])
def step(dz, dy=0., toe=0.):
    def f(q): p1 = LEG[0] + rx(q[0]) @ (LEG[1] - LEG[0]); p2 = p1 + rx(q[0] + q[1]) @ (LEG[2] - LEG[1]); p3 = p2 + rx(q[0] + q[1] + q[2]) @ (LEG[3] - LEG[2]); return np.r_[(p3 - LEG[3] - V(0, dy, dz))[1:] * 40, np.array(q) * .5]
    q = least_squares(f, [-.1, .1, -.1]).x; return [float(q[0]), float(q[1]), float(q[2]), float(-q.sum() + toe)]
P_ = dict(chest=[-.02, .04, 0], neck=[-.02, .10, 0], neck1=[.0, .10, 0], head=[.04, .16, -.06], tail0=[.0, .06, 0])
for s_, a_ in (('R', (-.030,)), ('L', (.200, .245, .75))):
    for n_, v_ in zip(('ba', 'bb', 'bc', 'bd'), step(*a_)): P_[n_ + s_] = [v_, 0, 0]
K.alive = .04; K.pose = P_
from wonder import wonder   # belly and thighs are the cloud bank itself: morning clouds drift through the feathers. The long sickles come apart into light, his steps leave dawn mist
wonder(K, sky='clouds', window=['cl2', 'cl3'], colors=['#7a6cc4', '#f2a0b4', '#fff0dc'], ends=[('great', .62)], into='light', flow=[('great', .15)], trace='mist')
K.save(res=.0062, tris=44000, head_tex=2.0)
