"""LIGHT 3. CHANTICLAIR, the one who calls the sun.
Power: the sun rising behind his back, its long rays stand up as his tail and push the last of the night out at their ends; a small fan of the same light opens under his claw, "Daybreak"

ONE IDEA   He is the sunrise. His tail is the rising sun itself, half a disc of long rays over a horizon of clouds, and at the outer ends of the rays the last stars of the night go out.
STORY      The village sold him, and the sun came later and later, because it had been his. He stands with one foot held in the air, waiting for it to look.
IMPOSSIBLE The sun is really there, sunk in the clouds of his rump. The light comes out between the clouds of his breast from inside. The night he drives away
           still sits in the outer ends of the rays, with its stars. On each heel hangs the last thin moon.
SHAPE      A small phoenix knight: high slim neck, sharp narrow head, a crown of standing flames instead of a comb, long brow feathers like a plume, no wattles, no red skin.
EYES       Small and sharp: coral and gold with a white-hot line at the lower edge, the first sliver of a sun that is about to come up.
RING       Half a sun on a band with sickle rays: the tail is that sun, the rays are its rays.
MOTIF      The straight ray. Big: tail. Medium: crown, wings. Small: lances of the neck. Against it the soft round cloud.
COLOUR     Dawn: white light at the head, apricot, rose, violet down the neck; clouds with gold inside; night blue only where the night still is."""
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
    ray=([0, .10, .35, .60, .82, .95, 1], [.36, .58, .92, 1., .60, .17, .004]),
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
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.6)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('vane'): k = np.floor((t - x * .26) * p['vane']); q = np.sin(k * 12.9898 + 4.1) * 43758.5453; q = q - np.floor(q); c = c * (1 + .13 * (q - .5))[:, None]
        if p.get('tip'): c = mix(c, hexc(p['tip'][0]), smooth(p['tip'][1], p['tip'][1] + p['tip'][2], t + .06 * x * x))
        if p.get('shaft'): c = mix(c, hexc(p['shaft'][0]), smooth(p['shaft'][1], p['shaft'][1] * .35, x) * smooth(.12, .35, t) * smooth(.98, .80, t) * .85)
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        if p.get('lit'): col, w_, g_ = p['lit']; q = smooth(1 - w_, 1 - w_ * .35, np.maximum(x, smooth(.80, 1., t) * p.get('lit_tip', 0.))) * smooth(.04, .25, t); c = mix(c, hexc(col), .85 * q); e = e + hexc(col) * (g_ * q)[:, None]
        if p.get('stars'):
            t0, dens, cs = p['stars']; a_ = np.c_[P @ X_, P @ UD] / cs; i_ = np.floor(a_); h_ = lambda k: np.modf(np.abs(np.sin(i_ @ V(12.9898, 78.233) + k * 37.7) * 43758.5453))[0]; o_ = np.c_[.25 + .5 * h_(1), .25 + .5 * h_(2)]; dd = (a_ - i_ - o_) * cs; r_ = np.hypot(*dd.T); sz = cs * lerp(.055, .13, h_(3) ** 3); on = (h_(4) < dens) * smooth(t0, t0 + .22, t); st = np.maximum(smooth(1.25, .6, r_ / sz), np.exp(-r_ / sz / 1.7) * np.cos(4 * np.arctan2(dd[:, 1], dd[:, 0])) ** 20 * (h_(3) > .6)) * on; hl = .32 * np.exp(-(r_ / sz / 2.4) ** 2) * on; c = mix(c, hexc('#fff8e2'), np.clip(st + hl, 0, 1)); e = e + hexc('#fff4d6') * (.95 * st + .5 * hl)[:, None]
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
    def puff(s, p, d, n, L_, w, pal, bone, off=.004, lift=.02, camber=.30, mirror=True, m=6, lobes=1.5):
        """A little cloud that lies on the body: three round lobes at its end, swollen, so light can come out from under it."""
        t = np.linspace(0, 1, m) ** .85; Xs = np.array([-1, -.92, -.80, -.64, -.48, -.38, -.333, -.27, -.14, 0, .14, .27, .333, .38, .48, .64, .80, .92, 1]); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); lb = np.abs(np.cos(lobes * PI * Xs)); G = []; O = []
        for x, l_ in zip(Xs, lb): e_ = .52 + .30 * (1 - abs(x) ** 3.2) + .17 * l_ ** .50 * (1 - .25 * abs(x)); G.append(np.asarray(p, float) + d * (t * L_ * e_)[:, None] + q * (w * x * (.62 + .38 * smooth(0, .5, t)))[:, None]); O.append(off + lift * t ** 1.5 + camber * w * (1 - x * x) ** .8 * np.sin(PI * np.clip(t * .80 + .12, 0, 1)) + .22 * w * l_ * smooth(.30, .75, t) * smooth(1.05, .8, t) - .014 * (1 - smooth(0, .30, t)))
        s.hugs.append((np.stack(G), np.stack(O), t, Xs, pal, bone, mirror, s.base))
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
from PIL import ImageFilter
from eyes import alive
K = Cock('light_03'); b = K.b; B = b.bone
def pal(n, c, under=0., tip=None, vane=0, shaft=None, lit=None, lit_tip=1., stars=None, **k): K.pal(n, c, **k); K.pals[n].update(under=under, tip=tip, vane=vane, shaft=shaft, lit=lit, lit_tip=lit_tip, stars=stars)
# breast: gold inside, rose and lilac outside. back: the same clouds seen from the shadow side, with a lit edge
pal('br0', ['#ff7a1e', '#ff8f2c', '#ffae48', '#ffd08c', '#ffd8c0', '#f4b0c4'], glow=(.95, 0.)); pal('br1', ['#ff6a2c', '#ff8440', '#ffab74', '#fbb6b8', '#dc94cc'], glow=(.75, 0.)); pal('br2', ['#ec5476', '#f4809a', '#f0a4c8', '#c890e0', '#a47cdc'], glow=(.36, 0.))
pal('cl1', ['#c25aa4', '#ee94b8', '#ffc6c0', '#ffe4cc'], lit=('#ffd68a', .20, .30), under=.10); pal('cl2', ['#6a48b8', '#a070d0', '#dc9ed8', '#f8bccc'], lit=('#ffb48c', .20, .20), under=.10); pal('cl3', ['#2e2888', '#4c3eae', '#7c60cc', '#b48ae0'], lit=('#ff94b4', .18, .14), under=.10)
pal('clg', ['#ff8a2c', '#ffab4c', '#ffcf94', '#ffc0b4', '#ee94b4'], glow=(.60, .05)); pal('hz', ['#ffc476', '#ff9a78', '#ee6c9c', '#a452c0', '#5a44b8'], lit=('#ffe2a0', .26, .55), glow=(.25, 0.))
pal('cap0', ['#ffb26c', '#ffd392', '#fff0c8'], shaft=('#ffffff', .15), glow=(0., .14)); pal('cap1', ['#ff935c', '#ffbd84', '#ffe6bc'], under=.12, shaft=('#fff2d0', .15), glow=(0., .12)); pal('cap2', ['#ec5a78', '#ff8a72', '#ffbe8a'], under=.18, shaft=('#ffdca8', .15), glow=(0., .08)); pal('cap3', ['#9a48b4', '#dc5e9c', '#ff9688'], under=.20, shaft=('#ffc09a', .15), glow=(0., .06)); pal('cap4', ['#3c2c9c', '#6a42bc', '#b454b4', '#f87e92'], under=.20, shaft=('#ffa694', .15), lit=('#ffc08a', .22, .20))
pal('prim', ['#ffd6a0', '#ff9c76', '#ea5e98', '#9a4cc4', '#4a38b0'], under=.12, rib='#fff0d0', lit=('#fff0b0', .22, .95)); pal('sec', ['#ffe0b8', '#ffb688', '#f27a98', '#b85ac0'], under=.15, rib='#fff0d0', lit=('#ffe49a', .20, .75)); pal('gcov', ['#e8649c', '#ff968a', '#ffc894', '#ffe8c0'], glow=(.10, .16), lit=('#fff2c0', .22, .55)); pal('mcov', ['#c268cc', '#f090bc', '#ffc4b8', '#ffe6d0'], glow=(.10, .14), lit=('#ffe0a0', .22, .45))
pal('hour', ['#fff8da', '#ffe684', '#ffc052', '#ff8f5a', '#ee5e8c', '#a450c2', '#5038b4', '#201c70', '#141350'], rib='#fff2c0', glow=(.72, .0), stars=(.60, .72, .085)); pal('hour2', ['#fffbe2', '#ffe68a', '#ffc258', '#ff9460', '#f0689a', '#b85cc8'], rib='#fff6d0', glow=(.75, .10)); pal('cor', ['#fff8d8', '#ffeea0', '#ffd660', '#ffb046'], glow=(.62, .40)); pal('sun', ['#ffffff', '#fffce6', '#fff0a6', '#ffd652', '#ffae30', '#ff8a34', '#f8683c'], glow=(.95, .30))
pal('crown', ['#ff9a1e', '#ffb32c', '#ffcf4e', '#ffe88e', '#fffbe0'], glow=(.42, .85)); pal('brow', ['#ff8a5a', '#ffae62', '#ffd684', '#fff2c8'], shaft=('#ffffff', .2), glow=(.05, .40), lit=('#fff8dc', .22, .30)); pal('bt', ['#6a48c0', '#b468c8', '#f59ab0', '#ffd6b0'], under=.12, lit=('#ffd890', .22, .30))
pal('beak', ['#ffb45e', '#ffdf9c', '#fff6dc', '#ffcb7a'], rough=.42); pal('claw', ['#ffb83c', '#ffe08a', '#fffbe0'], rough=.40, glow=(.12, .40)); pal('moon', ['#dfe4ff', '#f6f8ff', '#dfe4ff'], rough=.6, glow=(.50, .50))

# ------------------------------------------------------------------ body: breast carried high, a tall slim neck, the head of a small knight
PIT = 30; c = V(0, 1.06, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.2; hc = V(0, 2.020, .315); K.H, K.hc, K.S, K.L = H, hc, 1.2, .4; h = K.h
N0, T0 = c + fw * .24 + up * .13, c - fw * .42 + up * .12; ROOT = T0 + V(0, .10, -.03); NP = [N0, V(0, 1.520, .230), V(0, 1.735, .180), hc + V(0, -.055, -.055)]; K.nk, K.nb, K.tail = NP[1:3], N0, [T0, ROOT]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .22); B('spine', 'hips', c); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('neck1', 'neck', NP[1]); B('head', 'neck1', hc + V(0, -.12, -.06) * H); B('jaw', 'head', hc + V(0, -.05, .06) * H); B('tail0', 'hips', T0); B('tail1', 'tail0', ROOT)
b.ell('chest', c + fw * .165 + up * .02, [.268, .282, .285], .08, R_); b.ell('chest', c + fw * .10 - up * .10, [.218, .205, .275], .10, R_); b.ell('spine', c - fw * .10, [.215, .210, .285], .10, R_); b.cap('hips', c - fw * .24, T0, .155, .110, .12); b.cap('tail0', T0, ROOT, .110, .080, .06)
b.chain(['neck', 'neck', 'neck1', 'head'], [N0 - V(0, .05, .02), NP[1], NP[2], hc + V(0, -.06, -.042)], [.215, .146, .104, .092], .10)
TRUNK = b.arrays()
# the open wing: shoulder, elbow, wrist, tip; every feather knows its own direction
AR = np.array([V(.195, 1.255, .050), V(.400, 1.150, -.150), V(.590, 1.235, -.110), V(.750, 1.235, -.230)]); AU = [0, .28, .60, 1.]; NW_ = unit(V(.44, -.50, .70))
at = lambda u: np.array([np.interp(u, AU, AR[:, k]) for k in range(3)]); DU = [0, .30, .60, .75, .90, 1.]; DD = np.array([(.12, -.50, -.86), (.28, -.60, -.74), (.46, -.66, -.60), (.60, -.52, -.62), (.74, -.32, -.60), (.82, -.10, -.56)]); di = lambda u: unit(np.array([np.interp(u, DU, DD[:, k]) for k in range(3)])); bn = lambda u: 'waR' if u < .28 else 'wbR' if u < .60 else 'wcR'; FL = lambda u: np.interp(u, [0, .5, .70, .88, 1], [.38, .47, .60, .72, .66])
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', AR[0] * m_); B('wb' + s_, 'wa' + s_, AR[1] * m_); B('wc' + s_, 'wb' + s_, AR[2] * m_)
b.cap('waR', AR[0], AR[1], .078, .050, .06); b.cap('wbR', AR[1], AR[2], .046, .036, .03); b.cap('wcR', AR[2], AR[3], .034, .014, .02)
# ------------------------------------------------------------------ legs: feathered all the way, golden toes
LEG = [V(.120, .975, -.030), V(.158, .700, .115), V(.150, .430, -.055), V(.158, .080, .035)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .132, .090, .07); b.ell('bbR', lerp(LEG[1], LEG[2], .22), [.080, .126, .098], .05, align(LEG[2] - LEG[1])); b.cap('bbR', LEG[1], LEG[2], .084, .040, .05); b.ell('bcR', LEG[2], [.042, .046, .048], .025); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .038, .034, .025); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3] + V(0, .02, 0), .034, .036, .02)
CLAW = []; TOES = []
def foot(j, k=1.):
    b.ell('bdR', j + V(0, -.026, .006), V(.046, .036, .050) * k, .022)
    for a, l, r in ((-34, .205, .023), (3, .260, .026), (38, .195, .023), (176, .115, .021)):
        d = V(np.sin(rad(a)), 0, np.cos(rad(a))); g = lambda t, y: V(j[0], y, j[2]) + d * l * t * k; J = [g(.12, .054), g(.42, .058), g(.74, .038), g(1., .032)]; TOES.append((J[0], J[3]))
        for i in range(3): b.cap('bdR', J[i], J[i + 1], (r * (1.08 - .12 * i)) * k, (r * (.96 - .12 * i)) * k, .014)
        for t in (.42, .74): b.ell('bdR', g(t, .060 - .024 * (t > .5)), V(.024, .017, .022) * k * (1.05 - .2 * (t > .5)), .010, rot(0, a)); b.ell('bdR', g(t - .10, .020), V(.021, .016, .032) * k, .012, rot(0, a))
        CLAW.append((J[3], d, l * k))
foot(LEG[3], .98)
# ------------------------------------------------------------------ head: narrow and sharp, small eyes under a proud brow, a crown of standing flames
e, cc = K._e, K._c; Oc = V(0, .010, -.025)
e('head', (0, .012, -.030), (.086, .100, .148), .05); e('head', (0, .020, .055), (.058, .062, .092), .05); e('head', (.038, -.034, .005), (.046, .050, .088), .045); cc('head', (0, .006, .085), (0, -.002, .138), .046, .034, .04); e('jaw', (0, -.046, .072), (.034, .022, .078), .03); K.nz = .35
def eyepaint(x, y):
    """Coral and gold round a small pupil. At the lower edge a thin white-hot line: a sun that is about to come up."""
    S = x.shape; dx, dy = x - .06, y + .02; r = np.hypot(dx, dy) / .80; an = np.arctan2(dy, dx); f = lambda a: a.reshape(*S, 3); C = f(ramp(['#fff0a0', '#ffcf4a', '#ff9a34', '#f0553e', '#8a1f58', '#340c40'], np.clip((r.ravel() - .36) / .62, 0, 1))); st = np.abs(((an / (2 * PI) * 18) % 1) - .5) * 2; C = mix(C, X('#fff6c8'), .70 * smooth(.030, -.025, r - (.42 + .24 * st ** 2.4)))
    C = C * (1 - .25 * smooth(.10, .60, y))[..., None]; pu = smooth(.375, .345, r); C = mix(C, X('#0d0216'), pu); sl = smooth(.70, .75, r) * smooth(.90, .84, r) * smooth(-.30, -.80, np.sin(an)); C = mix(C, X('#fffbe4'), sl)
    c_, e_ = alive(C, C * (.05 + .22 * smooth(.95, .5, r) * (1 - pu) + .45 * sl)[..., None], x, y, iris=(.06, -.02, .78), pupil=(.37, .37), top=.54, calm=1); dk = smooth(.40, .30, r) * smooth(.30, .16, c_.min(2)); return c_ * (1 - .75 * dk)[..., None], e_ * (1 - dk)[..., None]
K.eyeball((.075, .020, .050), (.88, .03, .47), 9, .053, 1.24, [(-1.18, -.30), (-.82, .08), (-.30, .36), (.28, .54), (.80, .52), (1.18, .28), (.96, -.20), (.46, -.50), (-.10, -.62), (-.70, -.54)], sink=-.003, hollow=(1.36, 1.10, .66), lift=.38, rim=(.0038, .0072), paint=eyepaint)
for p_, q_, r0, r1 in (((.036, .038, .118), (.066, .066, .062), .003, .0085), ((.066, .066, .062), (.080, .082, -.020), .0085, .006), ((.080, .082, -.020), (.080, .092, -.085), .006, .001)): b.cap('head', h(*p_), h(*q_), r0 * H, r1 * H, .020 * H)   # brow: one long line, rising backwards
K.freeze(); FULL = K.base
K.loft([(.027, .092), (.029, .150), (.018, .212), (-.010, .262), (-.054, .290)], [(-.018, .092), (-.020, .150), (-.024, .204), (-.036, .246), (-.060, .286)], [.033, .030, .022, .013, .002], 'beak', 'head', ridge=.30, seg=22); K.loft([(-.016, .090), (-.021, .150), (-.027, .200), (-.038, .234)], [(-.040, .090), (-.043, .150), (-.043, .200), (-.043, .234)], [.029, .025, .015, .002], 'beak', 'jaw', ridge=-.30, seg=18)
for J_, d, l in CLAW: K.hard2([J_ - d * .014 + V(0, .003, 0), J_ + d * .026 + V(0, .012, 0), J_ + d * .062 - V(0, .000, 0), J_ + d * .084 - V(0, .026, 0)], [.0165, .0155, .0100, .0012], 'claw', 'bdR', n=9, seg=8)
Sp = lerp(LEG[2], LEG[3], .40); aa = np.linspace(-122, 122, 27); K.hard2([Sp + V(.0, .015, -.150) + V(0, np.sin(rad(a)), np.cos(rad(a))) * .112 for a in aa], .0012 + .0310 * np.clip(1 - np.abs(aa / 118) ** 2.2, 0, 1), 'moon', 'bcR', n=24, seg=8)   # the last moon of the night
def flame(C, w, th, pl, bone, mirror=False, side=X_, m=14, seg=8):
    """A standing flame of light: a lens-shaped blade, broad low down, drawn to a fine point."""
    C = catmull([np.asarray(q, float) for q in C], m); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); S_ = unit3(np.asarray(side, float) - T * (T @ np.asarray(side, float))[:, None]); Q = np.cross(T, S_); W_ = np.interp(t, [0, .12, .30, .55, .80, 1], [.86, 1., .94, .60, .24, .004]); a = np.arange(seg) / seg * 2 * PI
    v = (C[:, None] + Q[:, None] * (w * W_[:, None] * np.cos(a))[..., None] + S_[:, None] * (th * W_[:, None] * np.sin(a))[..., None]).reshape(-1, 3); f = np.array([q for i in range(m - 1) for j in range(seg) for q in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); ax = np.repeat(C, seg, 0); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - ax[f[:, 0]])).sum() > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, seg) * .9995 + 2 * K.T(pl), np.tile(np.abs(np.cos(a)), m)]), 8, bone, mirror))
ray = lambda a, r, x=0.: Oc + V(x, np.sin(rad(a)), np.cos(rad(a))) * V(1, r, r); BK = V(0, .30, -1.)
for a, L_, w, b_ in ((38, .100, .024, .30), (58, .165, .032, -.10), (80, .250, .038, .22), (104, .285, .040, -.04), (128, .230, .036, .26), (150, .160, .030, .10)):   # the comb: tongues of light, broad and gold at the root, each licking its own way
    d = unit(lerp(V(0, np.sin(rad(a)), np.cos(rad(a))), V(0, 1, -.15), .35)); o = h(*ray(a, .056)); s_ = V(.010 * (-1) ** int(a / 10), 0, 0); flame([o, o + d * .26 * L_ + BK * (-.08 - .10 * b_) * L_, o + d * .54 * L_ + BK * (.10 + .30 * b_) * L_ + s_, o + d * .82 * L_ + BK * (.12 - .10 * b_) * L_, o + d * 1.04 * L_ + BK * (.36 + .30 * b_) * L_ - s_], w * H, .015 * H, 'crown', 'head')
for a, L_, w, b_ in ((70, .115, .024, .20), (96, .165, .028, -.10), (124, .130, .025, .20)):   # shorter ones on both sides, so it is a crown from the front as well
    d = unit(lerp(V(.40, np.sin(rad(a)), np.cos(rad(a))), V(.30, 1, -.15), .35)); o = h(*ray(a, .050, .034)); flame([o, o + d * .30 * L_ + BK * -.08 * L_, o + d * .64 * L_ + BK * (.10 + .30 * b_) * L_, o + d * 1.04 * L_ + BK * (.34 + .20 * b_) * L_], w * H, .012 * H, 'crown', 'head', True)
for i, (L_, dy, dx, w) in enumerate(((1., 0., 0., .0230), (.80, .058, -.016, .0205), (.72, -.056, .012, .0200))):   # three long brow feathers on each side, a knight's plume that streams backwards
    z0 = .062 - .026 * i; C = np.array([h(.058, .066 + dy * .15, z0), h(.092 + dx * .5, .084 + dy * .5, z0 - .13 * L_), h(.128 + dx, .090 + dy, z0 - .30 * L_), h(.158 + dx, .104 + dy * 1.4, z0 - .46 * L_), h(.172 + dx, .150 + dy * 1.8, z0 - .60 * L_)]); C = catmull(C, 60); K.quill(None, None, V(1., .35, .1), 1., w * H, 'brow', 'head', 'lance', camber=.40, m=16, nx=5, path=lambda t, C=C: np.stack([np.interp(t, np.linspace(0, 1, 60), C[:, k]) for k in range(3)], 1))
# ------------------------------------------------------------------ the tail is the sunrise: half a sun, three rings of rays, the last stars at the outer ends
SC, SR = V(0, 1.180, -.500), .300; Ud = unit(V(0, 1., -.30)); UD = Ud; Bk = unit(np.cross(X_, Ud)); Bk = Bk * -np.sign(Bk[2])
def ball(c_, r, pl, bone, n=26, m=40):
    la, lo = np.linspace(0, PI, n), np.linspace(0, 2 * PI, m); D = (np.cos(la)[:, None] * np.ones(m))[..., None] * V(0, 1, 0) + np.outer(np.sin(la), np.sin(lo))[..., None] * X_ + np.outer(np.sin(la), np.cos(lo))[..., None] * V(0, 0, 1); v = (c_ + D * r).reshape(-1, 3); f = np.array([t for i in range(n - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - c_)).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.clip(np.hypot(np.clip(np.abs(np.arctan2(D[..., 0], D[..., 2])) - rad(28), 0, 9) / rad(72), (np.arcsin(np.clip(D[..., 1], -1, 1)) - rad(18)) / rad(62)).ravel(), 0, 1) * .9995 + 2 * K.T(pl), np.full(len(v), .5)]), 8, bone, False))
ball(SC, SR, 'sun', 'tail1', 22, 40)
def beam(phi, r0, L_, droop, back_, off=0.):
    """Path of one ray: straight out of the sun, only at the end it gives a little under its own weight."""
    d = Ud * np.cos(phi) + X_ * np.sin(phi); return lambda t: SC - Bk * off + d * (r0 + L_ * t)[:, None] + V(0, -1, 0) * (droop * np.sin(abs(phi)) * t ** 2.2)[:, None] + Bk * (back_ * t ** 2)[:, None]
RAYS = [(rad(7.5 + 15 * i), 1.78 - .05 * i) for i in range(6)]
for i in range(7): K.quill(None, None, -Bk, 1., (.090, .076)[i % 2], 'hour', 'tail1', 'ray', camber=.24, m=20, nx=5, path=beam(rad(15 * i), SR * .80, (1.70, 1.42)[i % 2] * (1 - .022 * i), .20, .14), th=.004, mirror=i > 0)
for i in range(6): K.quill(None, None, -Bk, 1., .062, 'hour2', 'tail1', 'ray', camber=.24, m=14, nx=5, path=beam(rad(7.5 + 15 * i), SR * .84, .92 - .02 * i, .10, .05, .018), th=.0035)
for i in range(13): K.quill(None, None, -Bk, 1., .030, 'cor', 'tail1', 'ray', camber=.24, m=9, nx=3, path=beam(rad(7.5 * i), SR * .88, (.40, .27)[i % 2], .03, .02, .034), th=.003, mirror=i > 0)
for y_, z_, dy, L_, w in ((1.180, -.40, .10, .92, .050), (1.115, -.36, .03, 1.16, .060), (1.045, -.36, -.04, .98, .062), (.975, -.38, -.12, .72, .056)):   # the horizon: long low clouds in front of the lowest rays
    K.quill(V(.10, y_, z_), V(1, dy, -.22), V(0, .35, .94), L_, w, 'hz', 'tail0', 'cloud', bend=-.03, side=.05, camber=.38, m=14, nx=5)
# ------------------------------------------------------------------ plumage: banks of small round clouds
rn = np.random.default_rng(3); J = lambda k: rn.uniform(1 - k, 1 + k)
nl0 = catmull([N0 - V(0, .06, .03)] + NP[1:], 60); K.base = TRUNK
for i, y in enumerate(np.linspace(1.370, .800, 7)):   # the breast: rows fall from the throat to the belly, light comes out from under every cloud
    r = float(np.interp(i, [0, 2, 4, 6], [.22, .285, .29, .22])); st_ = .160 / r
    for j in range(9):
        a = st_ * (j + .5 * (i % 2))
        if a > 1.62: break
        p, n = K.hit(V(0, y, .06), V(np.sin(a), 0, np.cos(a)), .6); mid = j == 0 and i % 2 == 0; p[0] *= not mid; s_ = J(.10); K.puff(p, V(.10 * np.sin(a), -1, -.20 - .5 * smooth(.9, .75, y)), n, .230 * s_, .118 * s_, 'br0' if a < .62 else 'br1' if a < 1.15 else 'br2', 'chest' if y > .95 else 'spine', .005 + .003 * (j % 2), .024, .30, mirror=not mid)
bl = np.array([lerp(c + fw * .30, T0, t) for t in np.linspace(0, 1, 60)]); K.bline = bl
for i in range(8):   # back and flanks
    t = .10 + .86 * i / 7; r = float(np.interp(t, [0, .3, .7, 1], [.27, .28, .23, .14])); k = max(4, int(PI * r / .150 + .5))
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        p, n = K.hit(bl[int(t * 59)], up * np.cos(a) + V(np.sin(a), 0, 0), .6); mid = np.sin(a) < .03; p[0] *= not mid; s_ = J(.10)
        if (n[2] > .12 and p[1] < 1.38) or (p[1] > 1.24 and np.linalg.norm(nl0 - p, axis=1).min() < .27): continue
        K.puff(p, -fw + V(0, -.25, 0), n, .215 * s_, .108 * s_, 'cl1' if n[1] > .35 else 'cl2' if n[1] > -.35 else 'cl3', 'chest' if t < .33 else 'spine' if t < .62 else 'hips', .005 + .003 * (j % 2), .022, .30, mirror=not mid)
K.base = FULL
for rw, (la, L_, n_, w) in enumerate(((-6, .22, 6, .115), (-28, .26, 7, .110), (-52, .26, 6, .105))):   # clouds that stand up in front of the sun, all round it
    for i in range(n_ + 1):
        a = PI * (i + .5 * (rw % 2)) / n_
        if a > PI + .01 or (rw == 0 and a > 1.9): continue
        d = V(np.sin(a), 0, np.cos(a)); mid = np.sin(a) < .03; s_ = J(.22); o_ = d * np.cos(rad(la)) + V(0, np.sin(rad(la)), 0); tg = V(0, np.cos(rad(la)), 0) - d * np.sin(rad(la)); p = SC + o_ * SR * (.97 + .03 * rw) - tg * .10; p[0] *= not mid; K.quill(p, tg + o_ * (.30 + .5 * max(0, -np.cos(a))), o_, L_ * s_, w * s_, 'clg', 'tail0', 'cloud', bend=.16, camber=.34, m=8, nx=5, mirror=not mid)
for i, (dz, L_) in enumerate(((-.02, .32), (.05, .28), (.11, .24))):   # under the tail
    for j in range(4): a = .25 + .50 * j; d = V(np.sin(a), 0, -np.cos(a)); s_ = J(.10); K.quill(T0 + V(0, -.02 - .05 * i, .02 + dz) + d * .08, d * .9 + V(0, -.30 - .12 * i, 0), V(0, 1, 0) + d * .3, L_ * s_, .078 * s_, ('cl2', 'cl2', 'cl3')[i], 'tail0', 'cloud', bend=.06, camber=.30, m=7, nx=5)
# ------------------------------------------------------------------ legs: clouds on the thigh, then lances down to the toes, and a flared boot
AX = catmull([LEG[0] + V(.01, .02, 0), LEG[1], LEG[2] + V(0, .010, 0), lerp(LEG[2], LEG[3], .80)], 60); AT = unit3(np.gradient(AX, axis=0))
for i in range(14):
    t = .07 + .91 * i / 13; o = AX[int(t * 59)]; T = AT[int(t * 59)]; s0 = unit(V(1, 0, 0) - T * T[0]); s1 = np.cross(T, s0); r = float(np.interp(t, [0, .33, .55, .68, 1], [.13, .098, .060, .046, .038])); k = max(7, int(2 * PI * r / lerp(.092, .044, smooth(.3, .6, t))))
    for j in range(k):
        a = 2 * PI * (j + .5 * (i % 2)) / k; p, n = K.hit(o, s0 * np.cos(a) + s1 * np.sin(a), .25); bo = 'baR' if t < .33 else 'bbR' if t < .67 else 'bcR'
        if field(TRUNK, p[None])[0] < .012 or np.linalg.norm(p - o) > r * 1.9 or p[0] < .012: continue
        if t < .42: K.hug(p, T + V(0, -.3, 0), n, .155, .060, 'cl2' if n[2] > -.2 else 'cl3', bo, 'cloud', .004, .020, .34, m=7, nx=5)
        else: K.hug(p, T + V(0, -.2, -.15), n, lerp(.130, .110, t), lerp(.030, .022, t), 'cl3' if t < .55 else 'bt', bo, 'lance', .004, .026, .30, m=7, nx=5)
for i in range(11): a = 2 * PI * i / 11; d = V(np.sin(a), 0, np.cos(a)); K.quill(LEG[3] + V(0, .125, -.004) + d * .026, d * (.55 + .25 * max(0, -np.cos(a))) + V(0, -.80, 0), d + V(0, .4, 0), .135 + .05 * max(0, -np.cos(a)), .027, 'bt', 'bcR', 'lance', bend=.10, camber=.35, m=9, nx=5)
for i in range(3): K.quill(LEG[2] + V(.010 * (i - 1), .02 - .02 * i, -.030), V(.16 * (i - 1), -.55 - .2 * i, -.75), V(0, .7, -.7), .230 - .03 * i, .028, 'bt', 'bcR', 'lance', bend=-.06, camber=.35, m=10, nx=5)   # hock
# ------------------------------------------------------------------ the neck: from white light at the head through apricot and rose to the violet of the last dark
nl = catmull([N0 - V(0, .06, .03)] + NP[1:], 60); K.nline = nl; RN = 14
for i, t in enumerate(np.linspace(.17, .97, RN)):
    nk = 10 if t < .35 else 8 if t < .65 else 7
    for j in range(nk + 1):
        a = PI * (j + .5 * (i % 2)) / nk
        if a > PI + .01 or (t > .90 and a > 2.2): continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; nm = 'cap4' if t < .30 else 'cap3' if t < .45 else 'cap2' if t < .62 else 'cap1' if t < .82 else 'cap0'; L_ = lerp(.300, .140, t) * J(.08); w = lerp(.048, .028, t)
        if t < .26: K.quill(p - n * .010, -T + V(0, -.12, -.10 * np.cos(a)) + n * .16, n, L_ * 1.10, w, nm, 'neck', 'lance', bend=.16, camber=.40, side=.08 * np.cos(a), mirror=not mid, m=10, nx=5)   # the hem lifts off the breast
        else: K.hug(p, -T + V(0, -.12, -.10 * np.cos(a)), n, L_, w, nm, 'neck' if t < .45 else 'neck1' if t < .84 else 'head', 'lance', .005 + .0025 * (j % 2) + .0006 * i, .026, .16, side=.06 * np.cos(a), mirror=not mid, m=8, nx=5)
for r_, z_ in enumerate((.128, .108, .088, .064, .040, .014, -.014)):   # forehead: tiny feathers from the beak to the comb
    for j in range(4):
        a = .13 + .24 * (j + .5 * (r_ % 2))
        if a > (.62 if z_ > .10 else .78 if z_ > .06 else .95): continue
        p, n = K.hit(h(0, .01, z_), V(np.sin(a), np.cos(a), 0), .3); K.hug(p, (n[0] * .35, -.02, -1), n, .066 * H, .0155 * H, 'cap0' if r_ > 2 else 'cap1', 'head', 'lance', .0055, .014, .30, m=6, nx=3)
for r_, y_ in enumerate((-.012, -.030)):   # cheek, under the eye line
    for j in range(5): p, n = K.hit(h(0, y_, .108 - .030 * j - .012 * r_), V(1, -.10 - .15 * r_, .12), .3); K.hug(p, (n[0] * .2, -.30, -1), n, .058 * H, .0140 * H, 'cap1' if j < 2 else 'cap0', 'head', 'lance', .0050, .012, .30, m=6, nx=3)
for r_, z_ in enumerate((.072, .036, .000, -.036)):   # throat, up to the beak
    for j in range(6):
        a = PI - .27 * (j + .5 * (r_ % 2))
        if a < 1.80: break
        p, n = K.hit(h(0, -.020, z_), V(np.sin(a), np.cos(a), .15), .3); mid = j == 0 and r_ % 2 == 0; p[0] *= not mid; K.hug(p, (n[0] * .3, -.55, -1), n, .088 * H, .0195 * H, 'cap0', 'head' if z_ < .05 else 'jaw', 'lance', .0055, .014, .30, mirror=not mid, m=7, nx=3)
for r_ in range(4):
    for j in range(6):
        a = .42 + .30 * (j + .5 * (r_ % 2))
        if a > 2.2: continue
        p, n = K.hit(h(0, 0, lerp(-.060, -.140, r_ / 3)), V(np.sin(a), np.cos(a), -.12 * r_), .3); K.hug(p, (n[0] * .3, -.45, -1), n, .090 * H, .017 * H, 'cap0', 'head', 'lance', .003, .010, .25, m=7, nx=3)
for y_, z_, L_, w in ((-.006, .030, .150, .021), (-.034, .048, .165, .023), (-.060, .056, .150, .021)):   # three plates along the cheek, like the side of a helmet
    p, n = K.hit(h(0, y_, z_), V(1, -.10, .10), .3); K.hug(p, (n[0] * .1, -.36, -1), n, L_ * H, w * H, 'brow', 'head', 'lance', .004, .022, .45, m=9, nx=5)
for j in range(7): a = PI - .16 * j; p, n = K.hit(h(0, -.030, -.020), V(np.sin(a), np.cos(a), .10), .3); mid = j == 0; p[0] *= not mid; K.hug(p, (n[0] * .2, -1, -.35), n, .105 * H, .020 * H, 'cap0', 'head', 'lance', .003, .012, .25, mirror=not mid, m=7, nx=3)
# ------------------------------------------------------------------ the open wing: every feather edged with the first light
for i, u in enumerate(np.linspace(.02, .56, 8)): K.quill(at(u) + NW_ * .0025 * i, di(u), NW_, FL(u), .056, 'sec', bn(u), 'sec', bend=-.05, side=.05, camber=.22, m=12, nx=5)
for i, u in enumerate(np.linspace(.62, 1., 8)): K.quill(at(u) + NW_ * (.020 + .0025 * i), di(u), NW_, FL(u), .050, 'prim', bn(u), 'prim', bend=-.07, side=.10, camber=.22, m=15, nx=5)
for sg in (1, -1):
    for rw, (n_, f_, w, nm, off, st) in enumerate(((11, .47, .054, 'gcov', .022, .00), (11, .29, .050, 'mcov', .036, .02), (10, .19, .044, 'cl1', .050, .05))):
        for i in range(n_): u = lerp(.0, .97, (i + .5 * (rw % 2)) / n_); K.quill(at(u) - di(u) * st + NW_ * sg * off * lerp(1, .6, u), di(u) + NW_ * sg * .10, NW_ * sg, FL(u) * f_ * J(.05), w, nm, bn(u), 'cloud', bend=-.10, camber=.30, m=8, nx=5, back=False)
for i in range(12):   # small clouds round the arm itself, so no skin shows at the front edge
    u = .06 + .92 * i / 11; o = at(u); T = unit(at(min(1, u + .04)) - at(max(0, u - .04))); f1 = unit(-di(u) + T * (di(u) @ T)); f2 = np.cross(T, f1)
    for j in range(6): a = (j - 2.5 + .5 * (i % 2)) * .62; p, n = K.hit(o, f1 * np.cos(a) + f2 * np.sin(a), .18); K.hug(p, di(u) * .8 + T * .55, n, .115, .043, 'cl1' if i % 3 else 'mcov', bn(u), 'cloud', .004 + .002 * (j % 2), .014, .30, m=6, nx=5)
for i in range(4):   # clouds run over the shoulder
    for j in range(3): p, n = K.hit(V(.04, 1.335 - .065 * j, .140 - .085 * i), X_ + V(0, .25, 0), .4); K.puff(p, di(0) + V(.3, -.3, 0), n, .150, .070, 'cl1', 'chest', .012 + .003 * (j % 2), .024, .32)
K.lay()
# ------------------------------------------------------------------ soft beams between the rays: light that goes on into the air and is gone before it ends
def beampic(S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); q = np.abs(1 - 2 * y); f = lambda a: a.reshape(S, S, 3); C = mix(f(ramp(['#fff4c4', '#ffe07a', '#ffb85a', '#ff8f7a', '#e878b8'], x.ravel())), f(ramp(['#ffb45e', '#f77a86', '#c065cc', '#8464dc'], x.ravel())), smooth(.35, .95, q)); al = .62 * (1 - smooth(.25, 1., q)) * smooth(0., .06, x) * smooth(.92, .10, x) ** 1.2; return C, al, C * (.55 - .10 * x)[..., None]
CLR = []
for phi, L_ in RAYS:
    t = np.linspace(0, 1, 18); P = beam(phi, SR * .9, L_, .16, .10, -.02)(t); T = unit3(np.gradient(P, axis=0)); Q = unit3(np.cross(T, Bk)); Xs = np.linspace(-1, 1, 5); CLR.append((np.stack([P + Q * (lerp(.040, .235, t) * x_)[:, None] for x_ in Xs]), t, Xs))
def clearpart(name, G, u, w_, out, bone, pic, mirror, rough, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.tile(w_, a), np.repeat(u, m)] * .998 + .001; W = one(len(v), bone + ('R' if mirror else ''))
    if mirror: k = len(v); v, nn, uv, f, W = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([nn, nn * V(-1, 1, 1)]), np.vstack([uv, uv]), np.vstack([f, f[:, ::-1] + k]), np.vstack([W, one(k, bone + 'L')])
    C, al, E = pic(); return dict(name=name, v=v, n=nn, uv=uv, f=f, w=W, color=Image.fromarray((np.dstack([srgb(C.clip(0, 1)), al]) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)), rough=rough, double=True)
# ------------------------------------------------------------------ the world answers: where his claw touches the ground a small fan of light opens
FX, FZ, FR = LEG[3][0], LEG[3][2] - .06, .80
def fanpic(S=768):
    x, u = np.mgrid[0:S, 0:S] / (S - 1.); X0 = (x - .5) * 2 * FR; z = lerp(-.30 * FR, FR, u); r = np.hypot(X0, z) / FR; th = np.arctan2(X0, z); f = lambda a: a.reshape(S, S, 3); n_ = th / rad(15.); q = np.abs(n_ - np.round(n_)) * 2; odd = np.round(n_).astype(int) % 2; ln = np.where(odd == 0, .92, .66) * (1 - .12 * np.abs(th)); w_ = .62 * smooth(1.02, .10, r / ln); ry = smooth(w_ + .22, w_ - .10, q) * smooth(1., .45, r / ln) * smooth(1.75, 1.35, np.abs(th)); co = np.exp(-(r / .16) ** 2)
    C = f(ramp(['#fffbe0', '#ffe68a', '#ffc04e', '#ff9468', '#ee6c9c', '#b060cc'], np.clip(r.ravel(), 0, 1))); al = np.clip(.80 * ry + .75 * co + .16 * smooth(.8, .1, r), 0, .95) * smooth(1., .8, r); return C, al, C * (.75 * al)[..., None]
def trim(q, lim=.03):
    """Leave out the faces where the picture is empty, so an invisible sheet cannot lie on the floor."""
    al = np.asarray(q['color'])[..., 3] / 255.; S = al.shape[0]; al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * int(S / 90) + 1))) / 255.; u = np.clip((q['uv'][q['f']].mean(1) * S).astype(int), 0, S - 1); f = q['f'][al[u[:, 1], u[:, 0]] > lim]; k, f = np.unique(f, return_inverse=True); q = dict(q); q.update({n: q[n][k] for n in ('v', 'n', 'uv', 'w')}); q['f'] = f.reshape(-1, 3); return q
def coronapic(S=512):
    x = np.mgrid[0:S, 0:S][1] / (S - 1.); y = np.mgrid[0:S, 0:S][0] / (S - 1.); C = ramp(['#fffbe0', '#ffeb9c', '#ffcc5a', '#ffa04e', '#ff7a6a'], x.ravel()).reshape(S, S, 3); al = .78 * smooth(1., .0, x) ** 1.7 * (.90 + .10 * np.cos(y * 2 * PI * 24)); return C, al, C * (.55 * (1 - .5 * x))[..., None]
def clears(bi, one):
    xs = np.linspace(-1, 1, 31); zz = np.linspace(0, 1, 31); G1 = np.stack([np.stack([np.full(31, FX + x_ * FR), np.full(31, .005), FZ + lerp(-.30 * FR, FR, zz)], 1) for x_ in xs]); out0 = [trim(clearpart('ground', G1, (xs + 1) / 2, zz, V(0, 1, 0), 'perch', fanpic, False, .95, one))]
    ca = np.linspace(-1.95, 1.95, 41); cr = np.linspace(0, 1, 7); CG = np.stack([(SC - Bk * .055 + (Ud * np.cos(a) + X_ * np.sin(a))[None] * (SR * lerp(.86, 2.25, cr))[:, None] + Bk * (.05 * cr ** 2)[:, None]) for a in ca]); out0.append(clearpart('corona', CG, (ca + 1.95) / 3.9, cr, -Bk, 'tail1', coronapic, False, .9, one))
    out = []
    for i, (G_, t_, x_) in enumerate(CLR): q = clearpart(f'beam{i}', G_, (1 - x_) / 2, t_, Bk, 'tail1', beampic if i == 0 else (lambda: (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3)))), False, .9, one); q2 = dict(q); q2['v'] = q['v'] * V(-1, 1, 1); q2['n'] = q['n'] * V(-1, 1, 1); q2['f'] = q['f'][:, ::-1]; out += [q, q2]
    return out0 + [dict(name='beam', v=np.vstack([q['v'] for q in out]), n=np.vstack([q['n'] for q in out]), uv=np.vstack([q['uv'] for q in out]), f=np.vstack([q['f'] + sum(len(r['v']) for r in out[:i]) for i, q in enumerate(out)]), w=np.vstack([q['w'] for q in out]), color=out[0]['color'], emit=out[0]['emit'], rough=.9, double=True)]
B('perch', 'root', [0, 0, 0]); K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('beam', 'ground', 'corona'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ colour of skin, face and toes
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); fine = noise3(P, 70., 3) - .5; big = noise3(P, 6., 3) - .5; c_ = ramp(['#3a2f96', '#8a54bc', '#ee84a0', '#ffbe8a'], np.clip(.5 + .5 * N[:, 1] + .3 * big, 0, 1)); hm = .001 * fine; ro = np.full(n, .72); em = np.zeros((n, 3)); x, y, z = q.T
    br = smooth(-.10, .12, A[:, 2]) * smooth(1.50, 1.36, A[:, 1]) * smooth(.72, .84, A[:, 1]) * smooth(.34, .26, A[:, 0]); c_ = mix(c_, X('#ff9a3a'), br); em = em + X('#ff8a2c') * (.75 * br)[:, None]   # the light inside the breast
    nk = smooth(1.42, 1.50, A[:, 1]) * smooth(.32, .24, A[:, 0]); c_ = mix(c_, ramp(['#5a3cb0', '#c0549c', '#ff8a78', '#ffb878', '#ffd89c'], np.clip((A[:, 1] - 1.40) / .54, 0, 1)), nk)
    hd = smooth(.46, .42, np.linalg.norm(q, axis=1)) * smooth(-.20, -.12, y); st = noise3(np.c_[x * 40, y * 60 + z * 14, z * 12], 1., 3) - .5; fc = ramp(['#ffb27c', '#ffc88c', '#ffdfa8', '#fff2d0'], np.clip(.55 + .32 * N[:, 1] + .22 * big + 1.2 * (y - .01), 0, 1)) * (1 + .22 * st)[:, None]; c_ = mix(c_, fc, hd); hm = hm + .0016 * st * hd; em = em + fc * (.10 * hd)[:, None]
    m = poly(z, y, [(.150, .008), (.112, .022), (.080, .050), (.020, .060), (-.050, .074), (-.150, .098), (-.075, .040), (-.020, .000), (.030, -.014), (.090, -.010)]); mk = smooth(.006, -.004, m) * hd * (x > .012); mc = ramp(['#e0607e', '#7a3a9c', '#3c2478'], np.clip((z + .14) / .20, 0, 1)); c_ = mix(c_, mc, .92 * mk)   # one dark line through the eye
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; r2 = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; f_ = (D @ ey['d'] > .50 * ey['R']); vv = D @ ey['v'] / ey['z']; ld = smooth(1.15, .8, g / (.0085 * H)) * smooth(1.24, 1.10, r2) * f_ * smooth(.95, .75, vv); c_ = mix(c_, mix(X('#ffb884'), X('#2c1458'), smooth(-.45, .10, vv)), ld); ins = poly(D @ ey['u'] / ey['z'], vv, ey['shape']); c_ = mix(c_, X('#1c0834'), smooth(.030, .008, ins) * ld)
    t_, d_ = kit.seg_d(A, LEG[2], LEG[3]); sh = smooth(.085, .060, d_) * smooth(-.02, .05, t_); c_ = mix(c_, X('#8a56c4'), sh * (A[:, 1] > .10)); lg = (smooth(.125, .100, A[:, 1])); yel = mix(X('#f08a34'), X('#ffd468'), np.clip(.5 + .5 * N[:, 1] + .4 * big + .2 * N[:, 2], 0, 1)); sc = np.zeros(n)
    for a_, e_ in TOES: tt, dd = kit.seg_d(A, a_, e_); ln = np.linalg.norm(e_ - a_); s_ = np.abs((tt * ln / .026) % 1 - .5) * 2; sc = np.maximum(sc, smooth(.80, .98, s_) * smooth(.034, .028, dd) * (N[:, 1] > .2) * (A[:, 1] < .10)); yel = mix(yel, X('#fff0a8'), .75 * smooth(.45, 1., tt) * smooth(.040, .028, dd))
    yel = yel * (1 - .30 * sc)[:, None]; c_ = mix(c_, yel, lg); em = em * (1 - lg)[:, None] + yel * (.10 * lg)[:, None]; hm = lerp(hm, -.0020 * sc, lg); return c_, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ stance: one foot carries him, the other is held in the air, the wings are half open, the head is high
def rx(a): cs, sn = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, cs, -sn], [0, sn, cs]])
def step(dz, dy=0., toe=0.):
    def f(q): p1 = LEG[0] + rx(q[0]) @ (LEG[1] - LEG[0]); p2 = p1 + rx(q[0] + q[1]) @ (LEG[2] - LEG[1]); p3 = p2 + rx(q[0] + q[1] + q[2]) @ (LEG[3] - LEG[2]); return np.r_[(p3 - LEG[3] - V(0, dy, dz))[1:] * 40, np.array(q) * .5]
    q = least_squares(f, [-.1, .1, -.1]).x; return [float(q[0]), float(q[1]), float(q[2]), float(-q.sum() + toe)]
P_ = dict(chest=[-.02, .04, 0], neck=[-.02, .10, 0], neck1=[.0, .10, 0], head=[.05, .16, -.04], tail0=[.0, .04, 0])
for s_, a_ in (('R', (-.030,)), ('L', (.225, .285, .70))):
    for n_, v_ in zip(('ba', 'bb', 'bc', 'bd'), step(*a_)): P_[n_ + s_] = [v_, 0, 0]
K.alive = .04; K.pose = P_
from wonder import wonder   # morning clouds drift through his flanks and thighs, the outer ends of the rays go out as stars, his steps leave light, and his power lives in the sun
wonder(K, sky='clouds', window=['cl2', 'cl3'], colors=['#3a2f96', '#e07ab8', '#ffd9b0'], shed=[('hour', .6)], into='stars', flow=[('brow', .2), ('crown', .3)], trace='light', power='sun', reach=.45)
K.save(res=.0062, tris=33000, head_tex=2.0)
