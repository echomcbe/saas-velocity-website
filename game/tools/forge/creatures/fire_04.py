"""FIRE 4. CALDERUSK, the Iron Foot.
ONE IDEA: the snail that wears the vent it lives on: its shell has grown into a small volcano, and it carries it slowly, with all the time in the world.
Real animal: the scaly-foot snail of the black smokers (Chrysomallon squamiferum): the only animal that builds with iron; foot covered in hundreds of overlapping iron scales, shell plated black and brass by the vent.
Exaggerated feature: the armoured foot. It spreads into a skirt of iron scales that lies on the ground like the hem of a mail coat.
Habitat in the design: the crater and its erosion gullies, pyrite (brass) crust where the hot water comes out, rust, soft dark skin that glows a little in its folds.
HIS RING: the seam of the shell. A thread of lava starts under the lip, climbs the spiral between banks of brass and sinks into the crater.
MOTIF: the overlapping arc. Big: whorls. Medium: scales, eyelids. Small: growth lines on every scale.
FLOW: scale rows run from the cheeks down the neck, along the hem to the tail. COLOUR: 60 iron black, 30 rust and brass, 10 lava.
FACE: a calm old sailor: heavy half-closed lids on two molten stalks, a soft long upper lip, small feelers."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from PIL import Image
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter1d
import kit as kit_
GLOW = '#ff9a3c'; PI = np.pi; X_ = hexc
class Snail(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): f = PAINT.get(p.get('fn')); return f(p, t, x, P, N) if f else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(P, N)
    def _eyes(s, iris, one, S=512, na=22, nb=36):
        """Molten glass: a wet ball with a round pupil that floats in amber, sunk in the end of the stalk."""
        a, b_ = np.meshgrid(np.linspace(0, 2.0, na), np.linspace(0, 2 * PI, nb + 1), indexing='ij'); d = np.stack([np.sin(a) * np.cos(b_), np.sin(a) * np.sin(b_), np.cos(a)], -1).reshape(-1, 3); g = np.array([t for i in range(na - 1) for j in range(nb) for t in ([i * (nb + 1) + j, (i + 1) * (nb + 1) + j, i * (nb + 1) + j + 1], [i * (nb + 1) + j + 1, (i + 1) * (nb + 1) + j, (i + 1) * (nb + 1) + j + 1])]); x_ = unit(np.cross(V(0, 1, 0), GAZE)); r = d @ np.stack([x_, np.cross(GAZE, x_), GAZE], 1).T; k = np.where(d[:, 2] > 0, 1, 2 - np.hypot(d[:, 0], d[:, 1])); uv = np.c_[.5 + d[:, 0] * k * .245, .5 - d[:, 1] * k * .245]
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; x, y = x / .49, -y / .49; q = np.hypot(x, y); an = np.arctan2(y, x); fib = noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, q * 3], -1).reshape(-1, 3), 1.4, 3).reshape(S, S)
        I = ramp(['#7d1c05', '#d9480c', '#ff8a1e', '#ffbf4a', '#c2470c'], np.clip((q - .34) / .44, 0, 1).ravel()).reshape(S, S, 3) * (.70 + .60 * fib)[..., None]; I = I * (1 - .55 * smooth(.05, .8, y))[..., None] * (1 + .45 * smooth(-.1, -.65, y))[..., None]; I = mix(I, X_('#1a0705'), smooth(.76, .88, q)); pu = smooth(.375, .35, np.hypot(x, y * .92)); c = mix(I, X_('#060203'), pu); c = mix(c, X_('#140706'), smooth(.88, .94, q)); e_ = I * (.30 * (1 - pu) * smooth(.88, .72, q))[..., None]
        wn_ = np.maximum(smooth(.150, .125, np.hypot((x + .26) / 1.2, y - .20)), .5 * smooth(.070, .05, np.hypot(x - .26, y + .28))); c = mix(c, V(1, 1, 1), wn_); e_ = mix(e_, V(.95, .95, .92), wn_); f8 = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); n = len(r); M_ = V(-1, 1, 1); bn = [z[0] for z in s.b.bones]; w = np.zeros((2 * n, len(bn)), np.float32); w[:n, bn.index('stbR')] = 1; w[n:, bn.index('stbL')] = 1
        return dict(name='eye', v=np.vstack([r * ER_ + EC, (r * ER_ + EC) * M_]), n=np.vstack([r, r * M_]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + n]), w=w, color=Image.merge('RGBA', (*f8(c).split(), Image.new('L', (S, S), 255))), emit=f8(e_), rough=.05)
K = Snail('fire_04'); b = K.b; B = b.bone; PAINT = {}; K.shade = (.62, .44, .44)
for n in ('scale', 'shell', 'lava', 'pool'): K.pal(n, ['#2a2627']); K.pals[n]['fn'] = n
# ================= body: a long broad foot on the ground, a neck that rises out of it, a soft heavy head
H = K.H = .50; HC = K.hc = V(0, .735, 1.15); h = K.h; AXB, AXT = V(-.04, .265, -.27), unit(V(-.07, 1, -.20)); SK = 1.17      # the axis of the shell
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .28, -.35]); B('spine', 'hips', [0, .30, .10]); B('chest', 'spine', [0, .33, .48]); B('neck', 'chest', [0, .42, .82]); B('head', 'neck', HC + V(0, -.10, -.12)); B('jaw', 'head', HC + V(0, -.07, .02)); B('tail0', 'hips', [0, .20, -.66]); B('tail1', 'tail0', [0, .12, -1.0]); B('shell', 'hips', AXB)
K.nk = [V(0, .42, .8), HC]; K.nb = K.nk[0]; K.tail = [V(0, .2, -.7), V(0, .08, -1.35)]
FOOT = [(-1.42, .045, .045), (-1.22, .150, .095), (-.95, .285, .175), (-.60, .405, .270), (-.20, .455, .330), (.20, .440, .340), (.55, .375, .330), (.82, .285, .240), (1.00, .180, .130)]      # z, half width, height
for (z0, w0, y0), (z1, w1, y1) in zip(FOOT[:-1], FOOT[1:]):
    zm = (z0 + z1) / 2; q = 'tail1' if zm < -1.0 else 'tail0' if zm < -.62 else 'hips' if zm < -.1 else 'spine' if zm < .35 else 'chest'; b.ell(q, [0, 0, zm], [(w0 + w1) / 2, (y0 + y1) / 2, (z1 - z0) * .95], .09)
b.ell('hips', [0, .34, -.24], [.44, .27, .52], .10); b.ell('spine', [0, .34, .16], [.36, .25, .36], .10)      # the back that carries the shell
NL = catmull([V(0, .27, .50), V(0, .37, .74), V(0, .54, .93), V(0, .68, 1.05)], 9)
for i in range(8): b.cap('chest' if i < 3 else 'neck', NL[i], NL[i + 1], np.interp(i, [0, 4, 8], [.255, .190, .150]), np.interp(i + 1, [0, 4, 8], [.255, .190, .150]), .05)
c, e = K._c, K._e; K.nz = .46; K.nos = []
e('head', (0, .02, -.04), (.270, .215, .320), .09); c('head', (0, .015, .10), (0, -.075, .400), .205, .128, .10); e('head', (0, -.105, .445), (.150, .082, .105), .05)      # skull that runs into a long tapering snout, soft upper lip
e('head', (.150, -.055, .16), (.110, .125, .200), .07); c('head', (.085, .175, .235), (.195, .150, .020), .036, .046, .045)      # cheeks; a brow that shelters the root of the stalks
e('jaw', (0, -.205, .250), (.128, .058, .205), .06)
ST = [h(.120, .150, .120), h(.200, .330, .165), h(.300, .500, .150), h(.372, .680, .185)]; ER_ = .051; GAZE = unit(V(.16, -.16, .97)); ED = unit(V(.26, -.05, .96)); EC = ST[3] + V(.006, .034, .026); B('staR', 'head', ST[0]); B('staL', 'head', ST[0] * V(-1, 1, 1)); B('stbR', 'staR', ST[2]); B('stbL', 'staL', ST[2] * V(-1, 1, 1))
SL = catmull(ST, 11); SR_ = [.074, .056, .045, .038, .034, .032, .031, .030, .031, .034, .038]
for i in range(10): b.cap('staR' if i < 6 else 'stbR', SL[i], SL[i + 1], SR_[i], SR_[i + 1], .040 if i < 2 else .012)
b.ell('stbR', EC - ED * .012, [.063, .062, .062], .022)
eu = unit(np.cross(V(0, 1, 0), ED)); ev = np.cross(ED, eu); at_ = lambda x, y, z: EC + (eu * x + ev * y + ED * z) * ER_
b.cut('stbR', at_(0, -.10, .95), V(1.00, .72, 1.0) * ER_, .008, np.stack([eu, ev, ED], 1))
LIDU = catmull([at_(-1.20, -.34, .42), at_(-.80, .22, .90), at_(.0, .44, 1.08), at_(.82, .16, .86), at_(1.24, -.46, .34)], 11); LIDD = catmull([at_(-1.20, -.34, .42), at_(-.66, -.76, .74), at_(.05, -.90, .74), at_(.74, -.82, .66), at_(1.24, -.46, .34)], 11)
for i in range(10): b.cap('stbR', LIDU[i], LIDU[i + 1], .0140, .0140, .008); b.cap('stbR', LIDD[i], LIDD[i + 1], .0085, .0085, .007)      # a heavy lid on top, a soft pouch below
for i in range(10): b.cap('stbR', LIDU[i] + ev * .024 - ED * .010, LIDU[i + 1] + ev * .024 - ED * .010, .0145, .0145, .008)      # a second fold: old and in no hurry
K.pair('palp', 'head', h(.118, -.085, .455)); FE_ = catmull([h(.105, -.085, .440), h(.165, -.100, .520), h(.215, -.080, .600), h(.262, -.030, .655)], 8)
for i in range(7): r = lambda q: np.interp(q, [0, 7], [.0185, .0085]); b.cap('palpR', FE_[i], FE_[i + 1], r(i), r(i + 1), .02 if i < 2 else .006)
LX = [0, .04, .08, .12, .16, .20, .30]; LY = [-.166, -.170, -.174, -.170, -.156, -.132, -.080]; lipy = lambda x: PchipInterpolator(LX, LY)(np.clip(np.abs(x), 0, .34))      # lips that rest, corners turned up a little
for x_ in np.linspace(0, .19, 18): b.cut('jaw', h(x_, float(lipy(x_)), .38 - .5 * x_), V(.012, .0048 * (1 - .6 * (x_ / .19) ** 2), .26) * H, .009 * H, rot(0, 0, np.degrees(np.arctan2(float(lipy(x_ + .01) - lipy(max(0, x_ - .01))), .02 if x_ > .01 else .02))))
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.05, .55)
K.nline = NL; K.bline = catmull([V(0, .3, .5), V(0, .35, 0), V(0, .2, -.7)], 40); K.freeze(); K.dec = [dict(o=EC, d=ED, u=eu, v=ev, z=ER_, shape=np.array([(np.cos(a), np.sin(a)) for a in np.linspace(0, 2 * PI, 24, endpoint=False)]), paint=None, bone='stbR')]
# ================= the shell: whorls wound round a leaning axis, solved in the half plane through that axis, so every point knows its place on the spiral
ay = AXT; ax = unit(np.cross(ay, V(0, 0, 1))); az_ = np.cross(ax, ay); RS = np.stack([ax, ay, az_], 1); G_, R0, TH0 = .60, .355, np.radians(-28); NT = 3.35
rc = lambda t: R0 * G_ ** t; yc = lambda t: .245 + .315 * (1 - G_ ** t) / (1 - G_); aa = lambda t: .350 * G_ ** t * (1 + .10 * np.exp(-np.clip(t, 0, 9) / .022)); bb = lambda t: .325 * G_ ** t * (1 + .10 * np.exp(-np.clip(t, 0, 9) / .022))
def shellq(P): Q = (P - AXB) @ RS / SK; return np.hypot(Q[:, 0], Q[:, 2]), Q[:, 1], np.mod((np.arctan2(Q[:, 2], Q[:, 0]) - TH0) / (2 * PI), 1.), Q      # radius, height, share of a turn
def whorl(r, y, t): u, v = np.abs(r - rc(t)) / aa(t), np.abs(y - yc(t)) / bb(t); return ((u ** 2.3 + v ** 2.3) ** (1 / 2.3) - 1) * bb(t) * .95
def shell0(P):
    r, y, s_, Q = shellq(P); D = [whorl(r, y, s_ + k) for k in range(4)]; back = (1 - s_) * 2 * PI * rc(0.); D.append(np.where(back < .30, np.hypot(np.maximum(whorl(r, y, np.zeros_like(r)) + .0, 0), back) , 9.)); d = D[0]
    for q in D[1:4]: k = .014; m = np.clip(.5 + .5 * (d - q) / k, 0, 1); d = lerp(d, q, m) - k * m * (1 - m)
    fill = np.maximum(r - np.interp(y, [.0, .3, .6, .9, 1.05], [.30, .30, .20, .11, .06]), np.maximum(-y, y - 1.0)); return np.minimum(np.minimum(d, D[4]), fill) * 1., s_, r, y, Q
SUT = []                                                        # the seam between one turn and the next
for t in np.linspace(.02, 2.20, 300):
    f_ = np.linspace(-1.5, .9, 400); r, y = rc(t + 1) + aa(t + 1) * np.sign(np.cos(f_)) * np.abs(np.cos(f_)) ** .87, yc(t + 1) + bb(t + 1) * np.sign(np.sin(f_)) * np.abs(np.sin(f_)) ** .87; d = whorl(r, y, t); i = int(np.argmax(d > 0)); SUT.append((t, r[i], y[i]))
SUT = np.array(SUT); SUT[:, 1] = gaussian_filter1d(SUT[:, 1], 3); SUT[:, 2] = gaussian_filter1d(SUT[:, 2], 3); YR = .845                                        # height of the crater rim
tp = lambda t, r, y: AXB + SK * RS @ V(r * np.cos(TH0 + 2 * PI * t), y, r * np.sin(TH0 + 2 * PI * t)); SEAM = np.array([tp(*q) for q in SUT]); OUTW = unit3(np.array([tp(t, r + .1, y + .045) - tp(t, r, y) for t, r, y in SUT])); ST_ = cKDTree(SEAM); SW = np.interp(SUT[:, 0], [0, .1, 1.0, 2.20], [.010, .025, .019, .012])
def shellf(P):
    d, s_, r, y, Q = shell0(P); th = s_ * 2 * PI; wv = noise3(P, 3.2, 3) - .5; up = np.clip(y / 1.0, 0, 1)
    rib = np.abs(np.sin(th * 9 + 3.0 * wv + 1.1 * y)); d = d + (.022 * (1 - rib) ** 2.2 - .006 * rib ** 4) * np.clip(r / .45, .35, 1.1)      # gullies that rain and years cut into the flank, all the way from rim to foot
    d = d + .010 * (noise3(P, 9., 3) - .5) * 1.6 + .0045 * (noise3(P, 26., 2) - .5) * 1.6; dd, j = ST_.query(P, distance_upper_bound=.2); dd = np.where(np.isfinite(dd), dd, .2); w_ = SW[np.minimum(j, len(SW) - 1)]
    d = d - .012 * np.exp(-((dd - w_ * 1.55) / (w_ * .50)) ** 2); d = np.maximum(d, (w_ - dd))                                   # brass banks, and the bed of the lava between them
    rim = YR + .040 * (noise3(np.c_[np.cos(th) * 1.3, np.sin(th) * 1.3, 0 * th], 2.2, 3) - .5) * 2; q = y - rim; k = .016; m = np.clip(.5 - .5 * (d - q) / -k * -1, 0, 1); d = np.maximum(d, q)
    bowl = np.sqrt((Q[:, 0] - .0) ** 2 + (Q[:, 2] / 1.) ** 2 + ((y - YR - .035) * 1.10) ** 2) - (.150 + .014 * (noise3(P, 11., 2) - .5) * 2); d = np.maximum(d, -bowl); return d
def boxed(fn, lo, hi, res):
    n = np.ceil((hi - lo) / res).astype(int) + 1; g = [lo[i] + np.arange(n[i]) * res for i in range(3)]; o = np.concatenate([fn(np.stack(np.meshgrid(g[0][i:i + 12], g[1], g[2], indexing='ij'), -1).reshape(-1, 3)) for i in range(0, n[0], 12)]).reshape(n); v, f, _, _ = marching_cubes(np.pad(o, 1, constant_values=1.), 0.); return (v - 1) * res + lo, f
RESS = float(os.environ.get('SRES', .0125)); v, f = boxed(shellf, AXB + V(-1.05, -.14, -1.20), AXB + V(1.0, 1.25, 1.0), RESS); v, f = kit_.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(int(os.environ.get('STRI', 34000)), len(f) - 4), agg=4); v = v.astype(float); f = f.astype(np.int64); a, b_, c_ = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
if np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum() < 0: f = f[:, ::-1]
K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T('shell'), np.zeros(len(v))]), 8, 'shell', False)); print('shell', len(f), 'height', v[:, 1].max().round(2), 'x', v[:, 0].min().round(2), v[:, 0].max().round(2), 'z', v[:, 2].min().round(2), v[:, 2].max().round(2))
def tube(C, N, W, hgt, pal, bone, seg=8):
    n = len(C); T = unit3(np.gradient(C, axis=0)); S_ = unit3(np.cross(T, N)); an = np.linspace(0, PI, seg); v = (C[:, None] + S_[:, None] * (np.cos(an)[None] * W[:, None])[..., None] + N[:, None] * (np.sin(an)[None] * W[:, None] * hgt)[..., None]).reshape(-1, 3); f = np.array([x for i in range(n - 1) for j in range(seg - 1) for a in [i * seg + j] for x in ([a, a + 1, a + seg], [a + 1, a + seg + 1, a + seg])]); g = v[f]; m = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (m * N[f[:, 0] // seg]).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, .999, n), seg) + 2 * K.T(pal), np.tile(np.abs(np.cos(an)), n)]), 8, bone, False))
ii = np.linspace(0, 299, 150).astype(int); tube(SEAM[ii] - OUTW[ii] * (SW[ii] * .62)[:, None], OUTW[ii], SW[ii] * 1.02 * (1 + .10 * np.sin(np.arange(150) * .9)), .55, 'lava', 'shell')
rr, tt = np.meshgrid(np.linspace(0, 1, 8), np.arange(28) / 28 * 2 * PI, indexing='ij'); yp = YR - .048 + .008 * np.cos(rr * 9); pv = SK * np.stack([rr * .148 * np.cos(tt), yp, rr * .148 * np.sin(tt)], -1).reshape(-1, 3) @ RS.T + AXB; pf = np.array([x for i in range(7) for j in range(28) for k in [(j + 1) % 28] for x in ([i * 28 + j, i * 28 + k, (i + 1) * 28 + j], [i * 28 + k, (i + 1) * 28 + k, (i + 1) * 28 + j])]); K.parts.append(((pv, pf, np.c_[rr.ravel() * .999 + 2 * K.T('pool'), np.zeros(rr.size)]), 8, 'shell', False))
# ================= iron scales: tongues with a thick free edge, in rows like tiles
R_ = np.random.default_rng(4)
def scute(P, D, N, L_, W, bones, mirror=True, lift=.10, thick=.10, bow=.34, tip=.30):
    """Many scales at once. P root, D direction, N outward. Each one is a rounded tongue, vaulted across, thicker at the free edge."""
    n = len(P); L_, W, lift = [np.broadcast_to(np.asarray(q, float), (n,)) for q in (L_, W, lift)]; N = unit3(N); D = unit3(D - N * (D * N).sum(1)[:, None]); S_ = np.cross(D, N); u = np.array([0, .22, .46, .68, .86, .97]); x = np.array([-1, -.55, 0, .55, 1.]); wd = np.array([.74, .93, 1.0, .93, .70, .30]); U, X = np.meshgrid(u, x, indexing='ij'); Xs = X * wd[:, None]; Uv = U - (.055 * X ** 2) * (U > .5); vault = (1 - X ** 2) * bow * .5 * (1 - .35 * U)
    for i in range(n):
        top = P[i] - N[i] * W[i] * .20 + D[i] * (Uv * L_[i])[..., None] + S_[i] * (Xs * W[i])[..., None] + N[i] * (vault * W[i] + U * L_[i] * lift[i] - U ** 3 * L_[i] * lift[i] * .55)[..., None]; k = 5; m = 6; low = top - N[i] * (thick * W[i] * (.6 + 1.1 * U))[..., None] - D[i] * (.02 * L_[i] * U)[..., None]; v = np.vstack([top.reshape(-1, 3), low.reshape(-1, 3)]); o = m * k; f = [q for r in range(m - 1) for c0 in range(k - 1) for a in [r * k + c0] for q in ([a, a + 1, a + k], [a + 1, a + k + 1, a + k])]
        edge = [r * k for r in range(m)] + [(m - 1) * k + c0 for c0 in range(1, k)] + [r * k + k - 1 for r in range(m - 2, -1, -1)]
        f += [q for a, c0 in zip(edge[:-1], edge[1:]) for q in ([a, a + o, c0], [c0, a + o, c0 + o])]; f = np.array(f); g = v[f[:40]]; f = f if (np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]).sum(0) @ N[i]) > 0 else f[:, ::-1]; tt_ = np.r_[U.ravel(), U.ravel() * .98]; K.parts.append(((v, f, np.c_[np.clip(tt_, 0, .9995) + 2 * K.T('scale'), np.abs(np.r_[X.ravel(), X.ravel()])]), 8, bones if isinstance(bones, str) else bones[i], bool(mirror and abs(P[i, 0]) > .012)))
def hits(O, D, far=1.2, A=None, n=200):
    A = K.base if A is None else A; O, D = [np.array(q) for q in np.broadcast_arrays(np.atleast_2d(np.asarray(O, float)), unit3(np.atleast_2d(np.asarray(D, float))))]; t = np.linspace(0, far, n); F = field(A, (O[:, None] + D[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), n); i = np.maximum(np.where((F > 0).any(1), np.argmax(F > 0, 1), n - 1), 1); q = np.arange(len(O)); f0, f1 = F[q, i - 1], F[q, i]; P = O + D * (t[i - 1] + (t[1] - t[0]) * np.clip(-f0 / (f1 - f0 + 1e-9), 0, 1))[:, None]; return P, grads(A, P)
BO = lambda z: np.where(z < -1.0, 'tail1', np.where(z < -.64, 'tail0', np.where(z < -.12, 'hips', np.where(z < .32, 'spine', 'chest'))))
FT = K.base[np.isin(K.base[:, 1], [b.names[q] for q in ('hips', 'spine', 'chest', 'tail0', 'tail1')])]
SP = catmull([V(0, 0, .66), V(0, 0, .2), V(0, 0, -.4), V(0, 0, -1.02)], 400)
def footrow(psi, n=700):
    q = np.linspace(0, 1, n); e0, e1 = .14, .90; a = np.where(q < e0, q / e0 * PI / 2, np.where(q > e1, PI / 2 + (q - e1) / (1 - e1) * PI / 2, PI / 2)); o = SP[np.clip((q - e0) / (e1 - e0) * 399, 0, 399).astype(int)]; d = np.c_[np.sin(a), 0 * a, np.cos(a)] * np.cos(psi) + V(0, 1, 0) * np.sin(psi); return hits(o, d, 1.3, FT)
for j, (ps, L_, w_) in enumerate(((13, .165, .062), (21, .180, .064), (30, .180, .064), (39, .175, .062), (49, .165, .060), (60, .150, .057))):      # hem first, then upwards
    P, N = footrow(np.radians(ps)); Pd, _ = footrow(np.radians(ps - 6)); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; step = w_ * 1.60; m = int(s_[-1] / step); at = (np.arange(m + 1) + .5 * (j % 2)) / m * s_[-1]; at = at[at <= s_[-1]]; I_ = lambda A: np.array([np.interp(at, s_, A[:, k]) for k in range(3)]).T
    q, nn, dn = I_(P), unit3(I_(N)), unit3(I_(Pd - P)); mid = q[:, 0] < .02; q[mid, 0] = 0; nn[mid, 0] = 0; dn[mid, 0] = 0; tg = unit3(np.gradient(I_(P), axis=0)); tg[mid] = 0; k = np.interp(q[:, 2], [-1.40, -1.05, -.5, .5, .95], [.45, .70, 1., .95, .72]); sd = smooth(.85, .35, q[:, 2]); d = dn + tg * (.34 * sd)[:, None] + nn * (.10 if j else .26); ok = ~((q[:, 2] > .62) & (q[:, 1] > .23)); scute(*(z[ok] for z in (q, d, nn)), (L_ * k * R_.uniform(.93, 1.07, len(q)))[ok], (w_ * k ** .8 * R_.uniform(.96, 1.04, len(q)))[ok], BO(q[ok][:, 2]), lift=.13 + .10 * (j == 0))
# neck: rows that shrink towards the nape; the throat stays soft
NK = catmull([V(0, .30, .46), V(0, .40, .74), V(0, .55, .92), V(0, .71, 1.06)], 60)
for j, t in enumerate(np.linspace(.02, .98, 9)):
    i = int(t * 59); T = unit(NK[min(59, i + 1)] - NK[max(0, i - 1)]); u = unit(V(0, 1, -.4) - T * np.dot(V(0, 1, -.4), T)); w_ = lerp(.056, .030, t); L_ = lerp(.150, .084, t); a1 = lerp(118, 104, t); a = np.radians(np.linspace(0, a1, 200)); P, N = hits(np.tile(NK[i], (200, 1)), u * np.cos(a)[:, None] + V(1, 0, 0) * np.sin(a)[:, None], .7); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = (np.arange(40) + .5 * (j % 2)) * w_ * 1.62; at = at[at <= s_[-1]]; q = np.array([np.interp(at, s_, P[:, i]) for i in range(3)]).T; nn = unit3(np.array([np.interp(at, s_, N[:, i]) for i in range(3)]).T); q[at < 1e-6, 0] = 0; nn[at < 1e-6, 0] = 0; e_ = smooth(.62, 1., at / s_[-1]); scute(q, -T + V(0, -.35, 0) * smooth(.2, .8, at / s_[-1])[:, None], nn, L_ * (1 - .35 * e_), w_ * (1 - .30 * e_), 'chest' if t < .30 else 'neck' if t < .86 else 'head', lift=.12)
# crown and cheeks: small scales up to the root of the stalks, like a mail hood
for j, (z, a1) in enumerate(((-.16, 108), (-.08, 104), (.0, 98), (.08, 90), (.155, 74), (.225, 56), (.290, 46), (.350, 36), (.405, 26))):
    w_, L_ = lerp(.0270, .0150, j / 8), lerp(.080, .046, j / 8); a = np.radians(np.linspace(0, a1, 160)); P, N = hits(np.tile(h(0, -.02 - .10 * max(0, z), z), (160, 1)), np.c_[np.sin(a), np.cos(a), 0 * a], .4); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = (np.arange(40) + .5 * (j % 2)) * w_ * 1.62; at = at[at <= s_[-1]]; q = np.array([np.interp(at, s_, P[:, i]) for i in range(3)]).T; nn = unit3(np.array([np.interp(at, s_, N[:, i]) for i in range(3)]).T); q[at < 1e-6, 0] = 0; nn[at < 1e-6, 0] = 0; far_ = (cKDTree(SL).query(q)[0] > .078) & (q[:, 1] < h(0, .30, 0)[1]); scute(q[far_], np.tile(V(0, -.05, -1), (far_.sum(), 1)) + np.c_[q[far_][:, 0] * .8, -np.abs(q[far_][:, 0]) * 1.6, 0 * q[far_][:, 0]], nn[far_], L_, w_, 'head', lift=.10)
# ================= colours
def p_scale(p, t, x, P, N):
    """Vent iron: near black, rust that creeps from the root, brass worn bright along the free edge, growth lines that follow the edge."""
    d = np.maximum(t, np.abs(x) * .62 + t * .38); gl = .5 + .5 * np.cos(d * 46); n1, n2 = noise3(P, 4., 3), noise3(P, 30., 3); c = ramp(['#1a1214', '#241c1f', '#332b2e', '#453b3c'], np.clip(t + .5 * (n1 - .5), 0, 1)); ru = smooth(.46, .68, n1 + .35 * (n2 - .5)) * smooth(.95, .35, d); c = mix(c, X_('#7a3418'), ru * .75); c = c * (1 - .28 * gl * smooth(.15, .5, d))[:, None]; e_ = smooth(.80, .93, d + .10 * (n2 - .5)); c = mix(c, mix(X_('#8a6226'), X_('#dcae52'), smooth(.4, .7, n2)), e_ * .92); lo = smooth(.22, .02, t); return c, -.0012 * gl + .0010 * n2, .46 - .10 * e_ + .2 * ru, X_('#ff4a10') * (lo * .22)[:, None]
def p_shell(p, t, x, P, N):
    r, y, s_, Q = shellq(P); dd, j = ST_.query(P); w_ = SW[j]; k = dd / w_; n1, n2, n3 = noise3(P, 3.4, 3), noise3(P, 12., 3), noise3(P, 42., 3); th = s_ * 2 * PI; rib = np.abs(np.sin(th * 9 + 3.0 * (noise3(P, 3.2, 3) - .5) + 1.1 * y)); gr = .5 + .5 * np.cos(th * 74 + 9 * n1 + 5 * y)
    c = ramp(['#151012', '#221a1c', '#372d2d', '#55474a'], np.clip(.42 + .55 * (rib - .5) + .7 * (n2 - .5) + .22 * N[:, 1], 0, 1)); c = mix(c, X_('#6d2e17'), smooth(.44, .74, n1 + .3 * (n3 - .5)) * .60 * smooth(.95, .35, rib)); c = c * (1 - .22 * gr * smooth(.9, .4, y))[:, None]; c = mix(c, X_('#8c8079'), smooth(.25, .85, N[:, 1] + .8 * (n2 - .5)) * smooth(.45, .98, y) * .62)      # ash settles on the upper slopes
    br = smooth(2.5, 1.7, k + 1.3 * (n2 - .5)); lp_ = smooth(.075, .02, s_ * 2 * PI * r + .03 * (n2 - .5)) * (r > .15) * (y < .55); br = np.maximum(br, lp_); c = mix(c, ramp(['#4a2f12', '#9a6f2a', '#e2b85c'], np.clip(n3 * .7 + .45 * rib, 0, 1)), br * .95); bed = smooth(1.55, .95, k); c = mix(c, X_('#3a0f08'), bed); em = X_('#ff4a0e') * (np.exp(-np.maximum(k - 1, 0) / .55) * .50)[:, None]
    ins = smooth(YR - .045, YR + .02, y) * smooth(.20, .14, r); hot = smooth(.27, .10, np.sqrt(r ** 2 + ((y - YR) * 1.) ** 2)); c = mix(c, X_('#2a0c08'), ins * .7); em = em + X_('#ff5512') * (hot * .42 * (.35 + .65 * ins))[:, None]; _, _, e_ = cracks(P + .02 * (n2 - .5)[:, None], .13, 5, .7); ck = smooth(.035, .006, e_) * smooth(.62, .92, y) * smooth(1.05, .98, y); c = mix(c, X_('#ff7a24'), ck * .9); em = em + X_('#ff5a14') * (ck * .75)[:, None]
    return c, .0016 * (n3 - .5) - .0012 * gr - .002 * ck, np.clip(.62 - .22 * br + .1 * (n2 - .5), .2, .9), em
def molten(q, u, P):
    n = noise3(P, 16., 3); cr = smooth(.50, .66, n + .35 * (np.abs(u) - .5)); c = ramp(['#d8300a', '#ff6a14', '#ffae3a', '#ffe28e'], np.clip(1 - np.abs(u) * .9 + .5 * (.5 - n), 0, 1)); return mix(c, X_('#2a0d08'), cr * .85), cr
def p_lava(p, t, x, P, N): c, cr = molten(t, x, P); return c, -.002 * cr, .35 + .4 * cr, c * (.72 * (1 - .9 * cr))[:, None]
def p_pool(p, t, x, P, N): c, cr = molten(t, t * .8, P); return c, 0 * t, .4 + .4 * cr, c * (.90 * (1 - .9 * cr))[:, None]
PAINT.update(scale=p_scale, shell=p_shell, lava=p_lava, pool=p_pool)
def paint(P, N):
    """Soft dark skin: wine-brown above, ember-warm where it is thin; folds glow a little."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; n1, n2, n3 = noise3(P, 5., 3) - .5, noise3(P, 34., 3) - .5, noise3(P, 90., 2) - .5; c = mix(X_('#2b1a1c'), X_('#4a2a28'), smooth(-.25, .25, n1)); c = mix(c, X_('#8a4030'), smooth(.1, -.8, N[:, 1]) * .55); hm = .0026 * n2 + .0012 * n3; em = np.zeros((len(P), 3)); ro = np.full(len(P), .42)
    # throat and neck: soft rings of skin
    d, j = cKDTree(NK).query(P); s_ = j / 59 * .85; ne = smooth(.33, .27, d) * (P[:, 2] > .55) * smooth(.12, .02, z) * smooth(.3, -.2, N[:, 1]); fo = np.abs(np.sin((s_ + .012 * n1 + .10 * np.abs(P[:, 0])) * 44)); cr = smooth(.30, .02, fo) * ne; hm = hm - .0050 * cr; c = mix(c, X_('#c2401a'), cr * .55); em = em + X_('#ff4a10') * (cr * .10)[:, None]
    # face: lighter muzzle, warm lips, lines beside the mouth
    fa = smooth(.02, .20, z) * smooth(-.40, -.25, y) * (np.linalg.norm(P - HC, axis=1) < .42); c = mix(c, X_('#5c3430'), fa * .55); c = mix(c, X_('#a85a40'), fa * smooth(.30, .46, z) * smooth(.02, -.10, y) * .75); dy = np.abs(y - lipy(x)); li = smooth(.014, .004, dy) * (z > .1) * (x < .21) * fa; c = mix(c, X_('#2a0b0c'), li); hm = hm - .003 * li; lp = smooth(.045, .014, dy) * (1 - li) * (z > .1) * (x < .25) * fa; c = mix(c, X_('#d8704a'), lp * .45)
    for k in (1, 2, 3): w = np.abs(np.hypot(x - .02, (y + .16) * 1.1) - (.200 + .030 * k)); l_ = smooth(.0060, .0015, w) * smooth(.10, .17, x) * smooth(-.20, -.13, y) * smooth(.02, -.03, y) * fa; c = mix(c, X_('#1d0b0d'), l_ * .8); hm = hm - .0030 * l_
    # stalks: they warm up to molten glass under the eye
    ds, js = cKDTree(SL).query(A); on = smooth(.080, .062, ds) * smooth(.15, .22, y); u = js / 10; near = np.linalg.norm(A - EC, axis=1); ri = .5 + .5 * np.cos((y + .02 * n1) * 120); hot = on * smooth(.30, .85, u) * smooth(.060, .070, near); c = mix(c, ramp(['#4a2420', '#a82d0e', '#f0611a', '#ff9a34'], np.clip(u - .12 * ri, 0, 1)), hot); em = em + ramp(['#200404', '#c22c08', '#ff5a12', '#ff8a24'], np.clip(u - .15 * ri, 0, 1)) * (hot * .42 * smooth(.2, .9, u))[:, None]; hm = hm - .0022 * ri * on; lidz = smooth(.078, .068, near) * (y > .55); c = mix(c, mix(X_('#3a1c1c'), X_('#7d3a2a'), smooth(-.4, .8, N[:, 1])), lidz); X9, Y9 = (A - EC) @ eu / ER_, (A - EC) @ ev / ER_; rm = smooth(.0120, .007, np.minimum(cKDTree(catmull(LIDU, 60)).query(A)[0] - .008, cKDTree(catmull(LIDD, 60)).query(A)[0] - .004)) * lidz; c = mix(c, X_('#c9602c'), rm * .55); so = lidz * smooth(.055, .048, near); c = mix(c, X_('#140506'), so); ro = lerp(ro, .30, lidz)
    fl = smooth(.035, .010, cKDTree(catmull(FE_, 40)).query(A)[0]) * smooth(.46, .56, z); c = mix(c, X_('#e0702e'), fl * smooth(.50, .62, z) * .8)
    un = smooth(.045, .0, P[:, 1]); c = mix(c, X_('#b0361a'), un * .6); em = em + X_('#ff4410') * (un * .10)[:, None]; return c, hm, ro, em
K.coat('#3a2022', '#3a2022', '#3a2022')
K.pose = dict(chest=[0, .05, 0], neck=[-.03, .12, 0], head=[.05, .16, .03], staR=[.05, .02, -.10], stbR=[.0, .0, -.04], staL=[-.08, .0, .16], stbL=[.04, .05, .06], tail0=[0, -.12, 0], tail1=[0, -.22, 0], palpR=[.0, .1, 0], palpL=[.12, .0, 0])
K.alive = .10; K.save(tris=36000)
