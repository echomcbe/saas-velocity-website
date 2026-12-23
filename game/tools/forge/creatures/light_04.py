"""LIGHT 4. NECTARAY, the mirror of the oasis.
Power: the throat, whose feathers open into a hollow mirror and gather all daylight into one small sun that hangs under the bill, "Noon in a Mirror"

ONE IDEA   Every feather is a mirror, and in each of them the sun stands at another hour: white noon in the middle, gold, magenta evening, green dusk at the rim.
STORY      Travellers flash a mirror three times from the last ridge, and if the answer comes back brighter than they sent it, there is water. This is the answer.
IMPOSSIBLE The light of all mirrors meets in the air in front of it and stands there as a sun of its own. Nothing holds it.
SHAPE      A small upright drop with a wide round shield, one long curved line for a bill, two fans of rays for wings and four pairs of long thin rays for a tail, each ending in one last mirror. Tiny: large eyes, few clear shapes.
EYES       Large and round. A gold sun with fine rays stands in an emerald rim, like in its feathers.
RING       A disc of small overlapping mirror feathers that turn from magenta to emerald to white: the shield is that disc.
MOTIF      The round mirror feather. Big: shield. Medium: wings, ends of the tail. Small: plumage.
COLOUR     White gold, magenta and emerald, night violet only behind. Matt like pearl and petals, never like metal."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from scipy.optimize import least_squares
GLOW = '#ffd45e'
PI = np.pi; rad = np.radians; X_ = V(1, 0, 0); X = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
PROF = {k: pch(*v) for k, v in dict(
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    sec=([0, .08, .35, .74, .92, .98, 1], [.40, .70, .96, 1., .72, .34, .03]),
    prim=([0, .08, .30, .60, .82, .95, 1], [.34, .66, 1., .96, .66, .28, .02]),
    cloud=([0, .14, .42, .72, .90, .97, 1], [.62, .90, 1., .94, .66, .34, .03]),
    ray=([0, .10, .35, .60, .82, .95, 1], [.36, .58, .92, 1., .60, .17, .004]),
    disc=([0, .10, .30, .55, .80, .93, 1], [.30, .52, .86, 1., .80, .46, .03]),
    sickle=([0, .06, .20, .45, .72, .90, 1], [.34, .60, .92, 1., .78, .40, .01])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]

class Cock(Beast):
    """Feathers as fine sheets (free quills, and hugging ones that lie on the body) and a real eyeball in a socket. Follows the tools of sky_01 and sky_02."""
    hugs = []
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 36)[:-1, :2]
        far = np.hypot(*L.T); j = int(far.argmax())   # a lid point outside the ball would become NaN here and kill the build much later
        if not far[j] <= .98 * k: raise ValueError(f'eyeball: the lid reaches {far[j]:.3f} at ({L[j, 0]:.3f}, {L[j, 1]:.3f}) after smoothing, but the ball has k = {k}: take k >= {far[j] / .98:.3f} or draw that point closer')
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
        if p.get('mir'):   # a small landscape of light: sky of one hour, a horizon, the sun and its path on the ground
            sk, gr, gl = p['mir']; th, ts = .34, .50; s_ = np.clip((t - th) / (1 - th), 0, 1); c = ramp(sk, s_); bel = smooth(th + .035, th - .035, t); c = mix(c, mix(hexc(gr), hexc(sk[-1]), .35 * smooth(.34, .0, t)), .72 * bel); d = np.hypot((t - ts) * 2.6, x); sun = smooth(.300, .255, d) * (1 - bel); halo = np.exp(-(d / .62) ** 2) * (1 - bel); gla = np.exp(-(x / (.11 + .5 * np.clip(th - t, 0, 1))) ** 2) * bel * (.62 + .38 * np.sin(t * 95)); c = mix(c, hexc('#fff0b8'), .60 * halo); c = mix(c, mix(hexc('#fff4c0'), hexc(sk[-1]), .10), sun); c = mix(c, hexc(gl), .80 * gla); ho = np.exp(-((t - th) / .014) ** 2) * smooth(1., .3, x); c = mix(c, hexc(gl), .6 * ho); e = e + hexc('#fff0b4') * (.46 * sun + .20 * halo)[:, None] + hexc(gl) * (.24 * gla + .14 * ho)[:, None]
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
        t = np.linspace(0, 1, m) ** .85; Xs = np.array([-1, -.86, -.62, -.42, -.333, -.22, 0, .22, .333, .42, .62, .86, 1]); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); lb = np.abs(np.cos(lobes * PI * Xs)); G = []; O = []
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
K = Cock('light_04'); b = K.b; B = b.bone
def pal(n, c, under=0., tip=None, vane=0, shaft=None, lit=None, lit_tip=1., mir=None, **k): K.pal(n, c, **k); K.pals[n].update(under=under, tip=tip, vane=vane, shaft=shaft, lit=lit, lit_tip=lit_tip, stars=None, mir=mir)
# mirrors: (sky from the horizon up, ground, colour of the light on it). In each of them stands the sun of another hour
pal('m0', ['#fff0b0', '#ffffff'], mir=(['#fffbe0', '#fff0a8', '#ffdc6a'], '#ffc23c', '#ffffff'), lit=('#ffffff', .08, 0.33)); pal('m1', ['#ffc23e', '#ffe08a'], mir=(['#fff0b4', '#ffcf52', '#ffa030', '#ff7a34'], '#e8622c', '#ffe9a0'), lit=('#fff0b8', .08, 0.30))
pal('m2', ['#ff6a9a', '#d92a8c'], mir=(['#ffd792', '#ff7f86', '#ec3a92', '#a81f8e'], '#6a1678', '#ffc88a'), lit=('#ffb0c4', .08, 0.24)); pal('m3', ['#1fa36b', '#0c5a5e'], mir=(['#fdf5a4', '#74dc96', '#1da872', '#0a6a68'], '#073f52', '#dcf7a0'), lit=('#b8ffd0', .08, 0.23)); pal('m4', ['#7a4ac8', '#2b2a5e'], mir=(['#ffb27a', '#b85cc8', '#4a37a6', '#201c66'], '#14113e', '#ffc47e'), lit=('#d0a8ff', .08, 0.22))
pal('bk0', ['#0a4a5a', '#12806c', '#38c088', '#a8f0a0'], under=.25, lit=('#d4ffb0', .18, .30)); pal('bk1', ['#1c1a5e', '#2c4a94', '#1f9a8a', '#7ce0a4'], under=.25, lit=('#b0ffd0', .18, .24)); pal('bk2', ['#2a1a66', '#5a2c9c', '#b43a9c', '#f27aa0'], under=.22, lit=('#ffb8c0', .18, .24)); pal('be0', ['#ff9a34', '#ffc24e', '#ffe190', '#fff4cc'], under=.10, glow=(.30, .10), lit=('#fffbe0', .16, .30)); pal('be1', ['#f0517e', '#ff7f7c', '#ffb07a', '#ffd9a0'], under=.15, glow=(.12, .06), lit=('#ffe6b8', .16, .28))
pal('fa', ['#ff9c40', '#ffc05a', '#ffe09a'], under=.10, glow=(.05, .12), lit=('#fff6d8', .20, .22)); pal('ck', ['#c42a8a', '#f0568e', '#ff9a86'], under=.12, glow=(.02, .10), lit=('#ffd0b0', .20, .22)); pal('cr', ['#0c5a60', '#1a9a74', '#66d890', '#d8f8a0'], under=.18, glow=(.02, .10), lit=('#f0ffc0', .20, .34)); pal('crest', ['#1a9a74', '#7ae090', '#ffe27a', '#ffffff'], glow=(.05, .75), lit=('#ffffff', .2, .4))
pal('prim', ['#0d6a68', '#22b07c', '#b8e070', '#ffd74e', '#fff6c8'], under=.12, rib='#fffbe0', glow=(.0, .42), lit=('#fffbe0', .20, .95)); pal('sec', ['#2b2a72', '#2a6f96', '#30bc8c', '#d8ee90'], under=.12, rib='#f4ffd0', glow=(.0, .20), lit=('#f0ffc8', .18, .70)); pal('tray', ['#ffb63c', '#ffd95e', '#ff8a6a', '#e0359a', '#7a38c0'], rib='#fff4c8', glow=(.45, .12), lit=('#fff0b0', .22, .70))
pal('beak', ['#2a1a60', '#5a2a8c', '#c83c8e', '#ff9a4a', '#fff0b0'], glow=(.0, .55)); pal('sun', ['#ffffff', '#fffbe0', '#fff0a8', '#ffd95c', '#ffb63c'], glow=(1., .70)); pal('sray', ['#ffffff', '#fff2b0', '#ffcf5c'], glow=(1., .8)); pal('claw', ['#c83c8e', '#ff9a6a', '#ffe08a'], glow=(.05, .25))

# ------------------------------------------------------------------ body: a small upright drop that hangs in the air
PIT = 52; c = V(0, 1.55, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.0; hc = V(0, 2.030, .285); K.H, K.hc, K.S, K.L = H, hc, 1.0, .35; h = K.h
N0, T0 = c + fw * .24 + up * .02, c - fw * .36 + up * .03; NP = [N0, lerp(N0, hc, .40) + V(0, 0, -.02), hc + V(0, -.07, -.05)]; K.nk, K.nb, K.tail = [NP[1], NP[2]], N0, [T0, T0 - fw * .20]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .18); B('spine', 'hips', c); B('chest', 'spine', c + fw * .12); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.04)); B('jaw', 'head', hc + V(0, -.03, .12)); B('tail0', 'hips', T0); B('tail1', 'tail0', T0 - fw * .10)
b.ell('chest', c + fw * .13 - up * .015, [.182, .180, .200], .06, R_); b.ell('spine', c - fw * .04, [.160, .155, .220], .08, R_); b.cap('hips', c - fw * .16, T0, .130, .062, .08); b.cap('tail0', T0, T0 - fw * .08, .062, .040, .04); b.cap('neck', N0, NP[1], .148, .122, .06); b.cap('neck', NP[1], NP[2], .122, .112, .06)
TRUNK = b.arrays()
# wings: beating so fast that they stand in the air like two fans of rays
AR = np.array([V(.140, 1.790, -.020), V(.300, 1.860, -.130), V(.440, 2.030, -.150), V(.540, 2.190, -.180)]); AU = [0, .28, .60, 1.]; NW_ = unit(V(.50, -.34, .52))
at = lambda u: np.array([np.interp(u, AU, AR[:, k]) for k in range(3)]); DU = [0, .30, .60, .75, .90, 1.]; DD = np.array([(.42, -.42, -.80), (.60, -.10, -.78), (.80, .18, -.58), (.82, .40, -.42), (.72, .64, -.28), (.56, .80, -.18)]); di = lambda u: unit(np.array([np.interp(u, DU, DD[:, k]) for k in range(3)])); bn = lambda u: 'waR' if u < .28 else 'wbR' if u < .60 else 'wcR'; FL = lambda u: np.interp(u, [0, .3, .5, .70, .88, 1], [.36, .42, .52, .74, .92, .98])
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', AR[0] * m_); B('wb' + s_, 'wa' + s_, AR[1] * m_); B('wc' + s_, 'wb' + s_, AR[2] * m_)
b.cap('waR', AR[0], AR[1], .060, .040, .05); b.cap('wbR', AR[1], AR[2], .038, .030, .03); b.cap('wcR', AR[2], AR[3], .028, .010, .02)
# feet: tiny, tucked against the belly
LEG = [c - fw * .20 - up * .105 + V(.062, 0, 0), c - fw * .245 - up * .185 + V(.070, 0, 0), c - fw * .33 - up * .175 + V(.070, 0, 0), c - fw * .36 - up * .215 + V(.070, 0, 0)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .036, .020, .03); b.cap('bbR', LEG[1], LEG[2], .017, .013, .012); b.cap('bcR', LEG[2], LEG[3], .012, .012, .008); CLAW = []
for a_, l_ in ((-28, .062), (0, .074), (28, .062), (180, .045)): d_ = unit(-up * np.cos(rad(a_)) * .55 - fw * .75 * (1 if a_ != 180 else .1) + X_ * np.sin(rad(a_)) * .8 + (up * .5 if a_ == 180 else 0)); b.cap('bdR', LEG[3], LEG[3] + d_ * l_, .0110, .0085, .008); CLAW.append((LEG[3] + d_ * l_, d_))
# ------------------------------------------------------------------ head: round, two very big eyes, one long line of a bill
e, cc = K._e, K._c
e('head', (0, .010, -.010), (.158, .150, .168), .05); e('head', (0, .046, .050), (.112, .090, .118), .05); e('head', (.070, -.050, .040), (.080, .078, .100), .05); cc('head', (0, -.004, .120), (0, -.006, .172), .052, .034, .035); K.nz = .60
def eyepaint(x, y):
    """A mirror looks back: emerald rim, gold sky, and in it a round sun with fine straight rays."""
    S = x.shape; dx, dy = x - .05, y + .01; R = .80; r = np.hypot(dx, dy) / R; an = np.arctan2(dy, dx); f = lambda a: a.reshape(*S, 3); C = f(ramp(['#ffe486', '#ffc940', '#ff9a34', '#d8408c', '#1c9a78', '#0b5560', '#0c1a40'], np.clip((r.ravel() - .42) / .60, 0, 1))); st = np.abs(((an / (2 * PI) * 20) % 1) - .5) * 2; C = mix(C, X('#fff2b0'), .66 * smooth(.030, -.025, r - (.50 + .20 * st ** 2.2))); C = C * (1 - .22 * smooth(.10, .65, y))[..., None]; pu = smooth(.455, .425, r); C = mix(C, X('#0a0a24'), pu); C = mix(C, X('#0c1a40'), smooth(.99, 1.03, r))
    c_, e_ = alive(C, C * (.04 + .26 * smooth(1., .5, r) * (1 - pu) * smooth(.55, -.3, y))[..., None], x, y, iris=(.05, -.01, .80), pupil=(.45, .45), top=.66, calm=1); return c_, e_
K.eyeball((.118, .012, .078), (.84, .02, .54), 5, .086, 1.20, [(-1.06, -.20), (-.80, .26), (-.28, .58), (.32, .66), (.86, .48), (1.08, .10), (.90, -.36), (.38, -.66), (-.26, -.70), (-.80, -.52)], sink=-.004, hollow=(1.34, 1.20, .90), lift=.34, rim=(.0045, .0095), paint=eyepaint)
K.freeze(); FULL = K.base
K.loft([(.034, .108), (.028, .200), (.014, .320), (-.018, .420), (-.076, .515), (-.156, .590)], [(-.018, .108), (-.012, .200), (-.016, .320), (-.042, .418), (-.094, .508), (-.162, .586)], [.042, .027, .019, .0135, .0095, .0015], 'beak', 'head', ridge=.30, n=30, seg=18); K.loft([(-.014, .108), (-.013, .200), (-.018, .310), (-.040, .395), (-.080, .470)], [(-.042, .108), (-.031, .200), (-.032, .310), (-.052, .392), (-.084, .466)], [.037, .022, .014, .010, .0012], 'beak', 'jaw', ridge=-.30, n=22, seg=14)
for J_, d in CLAW: K.hard2([J_ - d * .006, J_ + d * .012, J_ + d * .024 - V(0, .006, 0), J_ + d * .030 - V(0, .014, 0)], [.0080, .0072, .0045, .0006], 'claw', 'bdR', n=7, seg=6)
def flame(C, w, th, pl, bone, mirror=False, side=X_, m=14, seg=8):
    """A standing flame of light: a lens-shaped blade, broad low down, drawn to a fine point."""
    C = catmull([np.asarray(q, float) for q in C], m); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); S_ = unit3(np.asarray(side, float) - T * (T @ np.asarray(side, float))[:, None]); Q = np.cross(T, S_); W_ = np.interp(t, [0, .12, .30, .55, .80, 1], [.86, 1., .94, .60, .24, .004]); a = np.arange(seg) / seg * 2 * PI
    v = (C[:, None] + Q[:, None] * (w * W_[:, None] * np.cos(a))[..., None] + S_[:, None] * (th * W_[:, None] * np.sin(a))[..., None]).reshape(-1, 3); f = np.array([q for i in range(m - 1) for j in range(seg) for q in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); ax = np.repeat(C, seg, 0); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - ax[f[:, 0]])).sum() > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat(t, seg) * .9995 + 2 * K.T(pl), np.tile(np.abs(np.cos(a)), m)]), 8, bone, mirror))
# ------------------------------------------------------------------ the mirror: throat feathers open into a hollow dish, and every one of them shows a sun
DC, DN = V(0, 1.735, .262), unit(V(0, -.05, 1)); DU_ = unit(V(0, 1, 0) - DN * DN[1]); sc_ = lambda f: lerp(.36, 1.0, float(smooth(.35, 1.70, abs(f))))
def dish(f, rho, off): e_ = X_ * np.sin(f) + DU_ * np.cos(f); r = np.asarray(rho) * sc_(f); return DC + e_ * r[:, None] + DN * (.62 * r ** 2 + off)[:, None]
GA = PI * (3 - 5 ** .5); ND = 104
for i in range(ND):
    u = np.sqrt((i + .6) / ND); rho = .025 + .430 * u; f = (GA * i + PI) % (2 * PI) - PI; e_ = X_ * np.sin(f) + DU_ * np.cos(f); L_ = lerp(.092, .176, u ** 1.1); w = L_ * .36; q = rho + .030 * np.sin(i * 7.3); pl = 'm0' if q < .125 else 'm1' if q < .225 else 'm2' if q < .325 else 'm3' if q < .410 else 'm4'; off = .040 * (1 - u) + .0012 * (i % 5)
    K.quill(None, None, unit(DN - e_ * 1.24 * rho), 1., w, pl, 'chest', 'cov', camber=.14, m=9, nx=5, mirror=False, path=lambda t, f=f, rho=rho, L_=L_, off=off: dish(f, rho - L_ * .45 + L_ * t, off + .022 * t), th=.0030)
FO = DC + DN * .500 + V(0, .012, 0); B('orb0', 'chest', FO)   # where all the mirrors meet: a small sun that nothing holds
la, lo = np.linspace(0, PI, 15), np.linspace(0, 2 * PI, 25); D_ = np.stack([np.outer(np.sin(la), np.sin(lo)), np.outer(np.cos(la), np.ones(25)), np.outer(np.sin(la), np.cos(lo))], 2); v_ = (FO + D_ * .034).reshape(-1, 3); f_ = np.array([t for i in range(14) for j in range(24) for t in ([i * 25 + j, (i + 1) * 25 + j, i * 25 + j + 1], [(i + 1) * 25 + j, (i + 1) * 25 + j + 1, i * 25 + j + 1])]); q_ = np.cross(v_[f_[:, 1]] - v_[f_[:, 0]], v_[f_[:, 2]] - v_[f_[:, 0]]); f_ = f_ if (q_ * (v_[f_[:, 0]] - FO)).sum() > 0 else f_[:, ::-1]; K.parts.append(((v_, f_, np.c_[np.full(len(v_), .40) + 2 * K.T('sun'), np.full(len(v_), .5)]), 8, 'orb0', False))
for i in range(36): y_ = 1 - 2 * (i + .5) / 36; r = np.sqrt(1 - y_ * y_); d = V(np.cos(GA * i) * r, y_, np.sin(GA * i) * r); L_ = (.080, .030, .048)[i % 3]; t_ = np.linspace(0, 1, 6)[:, None]; flame(FO + d * (.027 + L_ * t_), .0036, .0036, 'sray', 'orb0', side=np.cross(d, V(.3, .8, .5)), m=6, seg=5)
# ------------------------------------------------------------------ plumage: small round feathers, evenly strewn, that follow the body
def strew(n, src, keep, flow, size, pick, seed=5, sep=.44):
    g = np.random.default_rng(seed); P, D = src(g, n)
    for _ in range(60): P = P + D * np.clip(-field(K.base, P), 0, .05)[:, None]
    P = P[np.abs(field(K.base, P)) < .003]; N = grads(K.base, P); k = keep(P, N) & (P[:, 0] > .004); P, N = P[k], N[k]; L_ = size(P); got = np.zeros(0, int)
    for i in range(len(P)):
        if not len(got) or (np.linalg.norm(P[got] - P[i], axis=1) > sep * .5 * (L_[got] + L_[i])).all(): got = np.r_[got, i]
    P, N, L_ = P[got], N[got], L_[got]; F_ = flow(P, N)
    for p, n_, l_, f_ in zip(P, N, L_, F_): pl, bo, pr, w = pick(p, n_); K.hug(p, f_, n_, l_ * g.uniform(.92, 1.08), l_ * w, pl, bo, pr, .0035 + .0025 * g.random(), .11 * l_, .24, side=g.uniform(-.06, .06), m=7, nx=5 if l_ > .07 else 3)
    return len(P)
ball_dir = lambda g, n: unit3(g.normal(size=(n, 3)))
def src_body(g, n): s_ = g.uniform(-.33, .26, n); D = ball_dir(g, n); D[:, 0] = np.abs(D[:, 0]); return c + fw * s_[:, None] + V(.004, 0, 0), D
def keep_body(P, N): s_ = (P - c) @ fw; leg = np.linalg.norm(P - LEG[0], axis=1) < .035; hd = np.linalg.norm(P - hc, axis=1) < .165; return ~leg & ~hd & (s_ > -.36) & ~((np.linalg.norm(P - DC, axis=1) < .14) & (N[:, 2] > .4)) & (np.linalg.norm(P - AR[0], axis=1) > .045)
def pick_body(p, n): s_ = (p - c) @ fw; a = n @ up; bo = 'neck' if s_ > .27 else 'chest' if s_ > .06 else 'spine' if s_ > -.12 else 'hips'; pl = 'bk0' if a > .25 and s_ > -.05 else 'bk1' if a > .10 and s_ > -.20 else 'bk2' if a > -.15 else 'be1' if a > -.45 or s_ < -.22 else 'be0'; return pl, bo, 'cov', .34
K.base = TRUNK; n1 = strew(4200, src_body, keep_body, lambda P, N: -fw + V(0, -.12, 0) + N * 0, lambda P: np.full(len(P), .128), pick_body); K.base = FULL
ey = K.ball_
def keep_head(P, N): q = K.hp(P); D = P - ey['c']; r2 = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; return ((poly(D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z'], ey['shape']) > .17) | (D @ ey['d'] < .35 * ey['R'])) & (np.linalg.norm(q - V(0, .002, .165), axis=1) > .034) & (np.linalg.norm(q, axis=1) < .26) & (q[:, 1] > -.17)
def flow_head(P, N): F_ = unit3(P - h(0, .0, .20)) + V(0, -.25, -.55); return F_
def pick_head(p, n): q = K.hp(p[None])[0]; top = q[1] - .35 * q[2]; st_ = q[1] - .010 + .22 * max(0., -q[2] - .02); pl = 'bk1' if abs(st_) < .017 and q[0] > .035 else 'cr' if top > .035 else 'ck' if q[1] < -.030 and q[2] < .075 and q[0] > .06 else 'fa' if q[2] > .02 or q[1] < -.02 else 'cr'; return pl, 'head', 'cov', .33
n2 = strew(12000, lambda g, n: (np.tile(h(0, 0, 0), (n, 1)), ball_dir(g, n) * V(1, 1, 1)), keep_head, flow_head, lambda P: np.interp(np.linalg.norm(P - h(0, 0, .16), axis=1), [.030, .14, .30], [.018, .044, .080]) * H, pick_head, 9, .36)
for i, (L_, x_, k) in enumerate(((.30, .0, .0), (.24, .030, .5), (.19, .052, 1.))): o = h(x_, .150 - .010 * i, -.030 - .015 * i); K.quill(None, None, V(1. if i else 0, .5, .6), 1., .0165, 'crest', 'head', 'lance', camber=.35, m=12, nx=5, mirror=i > 0, path=lambda t, o=o, L_=L_, k=k: o + V(.10 * k, .55, -.80) * (L_ * t)[:, None] + V(.04 * k, .34, .06) * (L_ * t ** 2)[:, None])   # three fine lines of light on the crown
# ------------------------------------------------------------------ wings: blades of light, and a row of small mirrors over their roots
for i, u in enumerate(np.linspace(.02, .56, 7)): K.quill(at(u) + NW_ * .0025 * i, di(u), NW_, FL(u), .050, 'sec', bn(u), 'sec', bend=-.05, side=.05, camber=.22, m=12, nx=5)
for i, u in enumerate(np.linspace(.62, 1., 8)): K.quill(at(u) + NW_ * (.018 + .0025 * i), di(u), NW_, FL(u), .044, 'prim', bn(u), 'ray', bend=-.10, side=.12, camber=.24, m=16, nx=5)
for sg in (1, -1):
    for rw, (n_, f_, w, nms, off, st) in enumerate(((10, .175, .047, ('m3', 'm4'), .020, .00), (9, .125, .040, ('m2', 'm1'), .034, .035))):
        for i in range(n_): u = lerp(.02, .97, (i + .5 * (rw % 2)) / n_); K.quill(at(u) - di(u) * st + NW_ * sg * off * lerp(1, .7, u), di(u) + NW_ * sg * .16, NW_ * sg, f_, w, nms[i % 2], bn(u), 'disc', bend=-.10, camber=.26, m=10, nx=7, back=False)
for i in range(9):   # the arm itself
    u = .08 + .88 * i / 8; o = at(u); T = unit(at(min(1, u + .04)) - at(max(0, u - .04))); f1 = unit(-di(u) + T * (di(u) @ T)); f2 = np.cross(T, f1)
    for j in range(5): a = (j - 2 + .5 * (i % 2)) * .70; p, n = K.hit(o, f1 * np.cos(a) + f2 * np.sin(a), .16); K.hug(p, di(u) * .8 + T * .55, n, .085, .030, 'bk0', bn(u), 'cov', .004 + .002 * (j % 2), .012, .26, m=6, nx=3)
# ------------------------------------------------------------------ tail: rays of light, and at the end of every ray hangs one last mirror
TD = unit(-fw + V(0, -.10, 0)); TNn = unit(np.cross(X_, TD)); TNn = TNn * np.sign(TNn @ up)
for i, (a_, L_, w, pl) in enumerate(((4.5, 1.22, .027, 'm1'), (15, .98, .025, 'm2'), (27, .74, .024, 'm3'), (41, .52, .022, 'm4'))):
    a = rad(a_); d = TD * np.cos(a) + X_ * np.sin(a); q = -TD * np.sin(a) + X_ * np.cos(a); P_ = lambda t, d=d, q=q, L_=L_, i=i: T0 + TD * -.02 + TNn * (.012 - .008 * i) + d * (L_ * t)[:, None] + q * (.10 * L_ * t ** 2)[:, None] - TNn * (.20 * L_ * t ** 2.2)[:, None]; K.quill(None, None, TNn, 1., w, 'tray', 'tail1', 'ray', camber=.24, m=18, nx=5, path=P_, th=.0035); E_ = P_(np.array([.90, .96])); dd = unit(E_[1] - E_[0]); K.quill(E_[0], dd, TNn, .185 - .012 * i, .062 - .004 * i, pl, 'tail1', 'disc', camber=.24, bend=-.12, m=13, nx=7, th=.0035)
for i in range(3):
    for j in range(4): a = (.22 + .50 * j) + .25 * (i % 2); d = X_ * np.sin(a) + TNn * np.cos(a); K.quill(T0 + fw * (.05 - .035 * i) + d * .050, TD + d * .30, d, .200 - .02 * i, .044, ('bk2', 'bk1', 'be1')[(i + (a > 1.4)) % 3], 'tail0', 'cov', bend=.06, camber=.28, m=8, nx=5)
K.lay(); print('feathers', n1, n2, flush=True)
# ------------------------------------------------------------------ light on its way from the mirrors to the point where they meet
def beampic(S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); q = np.abs(1 - 2 * y); f = lambda a: a.reshape(S, S, 3); C = f(ramp(['#ffe9b0', '#fff0c0', '#fffbe6', '#ffffff'], x.ravel())); al = .50 * np.exp(-(q / .48) ** 2) * smooth(1., .6, q) * smooth(0., .30, x) * (.35 + .65 * x) * smooth(1., .96, x); return C, al, C * (.55 + .3 * x)[..., None]
CLR = []
for i in range(17):
    f = i * 2 * PI / 17; f = (f + PI) % (2 * PI) - PI
    if abs(f) < .55: continue
    o = dish(f, np.array([.335 + .205 * .60]), .012)[0]; t = np.linspace(0, 1, 9); P = lerp(o[None], FO[None], t[:, None]); T = unit(FO - o); e_ = X_ * np.sin(f) + DU_ * np.cos(f); Q = unit(np.cross(T, np.cross(T, e_)) * 0 + np.cross(e_, DN)); Xs = np.linspace(-1, 1, 5); CLR.append((np.stack([P + Q * (lerp(.052, .010, t) * x_)[:, None] for x_ in Xs]), t, Xs, e_))
def clearpart(name, G, u, w_, out, bone, pic, mirror, rough, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.tile(w_, a), np.repeat(u, m)] * .998 + .001; W = one(len(v), bone + ('R' if mirror else ''))
    if mirror: k = len(v); v, nn, uv, f, W = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([nn, nn * V(-1, 1, 1)]), np.vstack([uv, uv]), np.vstack([f, f[:, ::-1] + k]), np.vstack([W, one(k, bone + 'L')])
    C, al, E = pic(); return dict(name=name, v=v, n=nn, uv=uv, f=f, w=W, color=Image.fromarray((np.dstack([srgb(C.clip(0, 1)), al]) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8)), rough=rough, double=True)
def clears(bi, one):
    out = [clearpart(f'beam{i}', G_, (1 - x_) / 2, t_, o_, 'chest', beampic if i == 0 else (lambda: (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3)))), False, .9, one) for i, (G_, t_, x_, o_) in enumerate(CLR)]
    return [dict(name='beam', v=np.vstack([q['v'] for q in out]), n=np.vstack([q['n'] for q in out]), uv=np.vstack([q['uv'] for q in out]), f=np.vstack([q['f'] + sum(len(r['v']) for r in out[:i]) for i, q in enumerate(out)]), w=np.vstack([q['w'] for q in out]), color=out[0]['color'], emit=out[0]['emit'], rough=.9, double=True)]
K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('beam', 'ground', 'corona'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ colour of the skin where it shows: round the eyes, at the root of the bill, on the feet
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; fine = noise3(P, 80., 3) - .5; big = noise3(P, 7., 3) - .5; s_ = (A - c) @ fw; a = N @ up; c_ = ramp(['#ffb24e', '#f0608a', '#5a2c9c', '#1a7a78', '#2ab084'], np.clip(.5 + .55 * a + .15 * big, 0, 1)); hm = .0008 * fine; ro = np.full(n, .75); em = np.zeros((n, 3))
    hd = smooth(.30, .26, np.linalg.norm(q, axis=1)) * smooth(-.20, -.13, y); st = noise3(np.c_[x * 60, y * 80 + z * 18, z * 16], 1., 3) - .5; top = y - .35 * z; fc = ramp(['#ffb45a', '#ffc870', '#ffd98c', '#7ad08a', '#1c9474'], np.clip((top + .06) / .16 + .15 * big, 0, 1)) * (1 + .40 * st)[:, None]; c_ = mix(c_, fc, hd); hm = hm + .0018 * st * hd; em = em + fc * (.08 * hd)[:, None]
    m = poly(z, y, [(.172, -.004), (.140, .020), (.112, .046), (.040, .092), (-.040, .076), (-.120, .040), (-.050, .010), (.020, -.055), (.090, -.040), (.140, -.018)]); mk = smooth(.010, -.008, m) * hd * (x > .012); c_ = mix(c_, ramp(['#e0408e', '#6a2a90', '#241a5c'], np.clip((z + .10) / .20, 0, 1)), .0 * mk)
    D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; r2 = np.hypot(D @ ey['u'], D @ ey['v']) / ey['z']; f_ = (D @ ey['d'] > .45 * ey['R']); vv = D @ ey['v'] / ey['z']; ins = poly(D @ ey['u'] / ey['z'], vv, ey['shape']); ld = smooth(.130, .045, ins) * f_ * lerp(.45, 1., smooth(-.5, .2, vv)); c_ = mix(c_, X('#241450'), ld)   # only the edge of the lid
    t_, d_ = kit.seg_d(A, LEG[1], LEG[3]); lg = smooth(.050, .030, d_); c_ = mix(c_, X('#c8408c'), lg); c_ = mix(c_, X('#ff9a6a'), smooth(.030, .0, np.abs(noise3(P, 60., 2) - .5)) * lg * .4)
    ld2 = FO - A; dl = np.linalg.norm(ld2, axis=1); lit = np.clip((ld2 * N).sum(1) / (dl + 1e-6) + .2, 0, 1) * np.exp(-(dl / .55) ** 2) * (1 - mk) * (1 - ld); em = em + X('#ffc860') * (.34 * lit)[:, None]; return c_, hm, ro, em
_sk0 = _skin
def _skin(P, N):   # behind the innermost mirrors it is only light
    c_, hm, ro, em = _sk0(P, N); w = np.exp(-(np.linalg.norm((P - DC) * V(1, 1, .8), axis=1) / .135) ** 4) * smooth(-.1, .4, N[:, 2]); g_ = ramp(['#ffffff', '#fff6cc', '#ffd766', '#ffae3c'], np.clip(np.linalg.norm(P - DC, axis=1) / .15, 0, 1)); return mix(c_, g_, w), hm * (1 - w), ro, em * (1 - w)[:, None] + g_ * (.50 * w)[:, None]
K._skin = _skin
# ------------------------------------------------------------------ it hangs in the air, breast to the light, head a little on one side
K.alive = .04; K.lift = .12; K.pose = dict(chest=[-.04, .05, 0], neck=[.02, .06, 0], head=[.03, .12, -.07], tail0=[.05, .04, 0], tail1=[-.04, .03, 0], waL=[.06, -.05, .05])
from wonder import wonder   # the mirrors ripple, single feathers of light drift off the blades, and the power stands where all mirrors meet
wonder(K, shed=[('prim', .55), ('tray', .7)], into='light', flow=[('tray', .3), 'crest'], trace='light', power=tuple(float(k) for k in FO), reach=.20)
from solid import solid; solid(K)   # the skin itself never dissolves
K.save(res=.0058, tris=24000, head_tex=2.0)
