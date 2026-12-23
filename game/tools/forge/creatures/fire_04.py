"""FIRE 4. CALDERUSK, the Iron Foot.
ONE IDEA: a small volcano that wants to see the surface. For forty years it has eaten iron, and now it is building its own stairs: the spiral of its shell does not end at the crater, it goes on into the air, step by floating step.
Its story in its body: iron scales from the anchor it ate, brass and green patina from the black water of the vent; on the highest step stands the thing it is walking towards, a very small anchor.
Impossible body: the shell is a living volcano. Lava climbs the seam of the spiral, fills the crater, runs over its broken edge, and rises drop by drop from stair to stair.
Animal family: snail: spiral shell, broad foot, eye stalks, slow soft face.
FACE: a calm old sailor under an iron hood. Two molten stalks, heavy lids, and in each eye the spiral he carries.
HIS RING: the band of iron scales with the brass spiral, and the thread of lava that climbs it. MOTIF: the spiral. Big: shell and stairs. Medium: scales. Small: iris.
COLOUR: petrol-dark iron with green patina, brass edges, lava.
Power: the crater, it throws glowing stones with tails of fire over a wide circle while lava leaps up from stair to stair and the ground under his foot cracks open, Crater Cough."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from eyes import alive
from PIL import Image
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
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
        sp = .5 + .5 * np.cos(an - 6.283 * 2.1 * q ** .8 + 1.2); I = ramp(['#7d1405', '#d9400c', '#ff8a1e', '#ffc64a', '#fff0b0'], np.clip(sp * .95 + .25 * (fib - .5), 0, 1).ravel()).reshape(S, S, 3); I = mix(I, X_('#0d3a40'), smooth(.42, .12, sp) * .85); I = I * (1 - .50 * smooth(.05, .8, y))[..., None]; I = mix(I, X_('#071a1e'), smooth(.80, .90, q)); pu = smooth(.270, .245, np.hypot(x, y * .92)); c = mix(I, X_('#040808'), pu); c = mix(c, X_('#08080a'), smooth(.89, .94, q)); e_ = I * (.55 * (1 - pu) * smooth(.90, .74, q) * (.25 + .75 * sp))[..., None]
        c, e_ = alive(c, e_, x, y, iris=(0, 0, .88), pupil=(.29, .31), top=.42, calm=1, glow=.55); f8 = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); n = len(r); M_ = V(-1, 1, 1); bn = [z[0] for z in s.b.bones]; w = np.zeros((2 * n, len(bn)), np.float32); w[:n, bn.index('stbR')] = 1; w[n:, bn.index('stbL')] = 1
        return dict(name='eye', v=np.vstack([r * ER_ + EC, (r * ER_ + EC) * M_]), n=np.vstack([r, r * M_]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + n]), w=w, color=Image.merge('RGBA', (*f8(c).split(), Image.new('L', (S, S), 255))), emit=f8(e_), rough=.55)
K = Snail('fire_04'); b = K.b; B = b.bone; PAINT = {}; K.pal('gold', ['#c98a2a', '#ffd873', '#fff0b8'], rough=.3, glow=.35); K.shade = (.62, .44, .44)
for n in ('stream', 'bomb', 'scorch', 'shield', 'scale', 'plate', 'shell', 'lava', 'pool', 'step', 'drop'): K.pal(n, ['#2a2627']); K.pals[n]['fn'] = n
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
e('head', (0, .02, -.05), (.265, .215, .310), .09); c('head', (0, .010, .06), (0, -.060, .270), .205, .150, .10); e('head', (0, -.085, .300), (.150, .088, .105), .06); e('head', (.120, -.080, .200), (.080, .070, .095), .05); c('head', (0, .040, .200), (0, -.045, .385), .050, .062, .06); e('head', (.052, -.062, .375), (.040, .032, .030), .03)      # skull that runs into a long tapering snout, soft upper lip
e('head', (.150, -.055, .16), (.110, .125, .200), .07); c('head', (.085, .175, .235), (.195, .150, .020), .036, .046, .045)      # cheeks; a brow that shelters the root of the stalks
e('jaw', (0, -.200, .200), (.140, .058, .180), .06)
ST = [h(.130, .120, .080), h(.185, .245, .130), h(.232, .360, .140), h(.262, .455, .160)]; ER_ = .088; GAZE = unit(V(.16, -.16, .97)); ED = unit(V(.26, -.05, .96)); EC = ST[3] + V(.010, .050, .034); B('staR', 'head', ST[0]); B('staL', 'head', ST[0] * V(-1, 1, 1)); B('stbR', 'staR', ST[2]); B('stbL', 'staL', ST[2] * V(-1, 1, 1))
SL = catmull(ST, 11); SR_ = [.088, .078, .069, .062, .057, .053, .051, .050, .052, .056, .060]
for i in range(10): b.cap('staR' if i < 6 else 'stbR', SL[i], SL[i + 1], SR_[i], SR_[i + 1], .040 if i < 2 else .012)
b.ell('stbR', EC - ED * .015, [.107, .106, .106], .030)
eu = unit(np.cross(V(0, 1, 0), ED)); ev = np.cross(ED, eu); at_ = lambda x, y, z: EC + (eu * x + ev * y + ED * z) * ER_
b.cut('stbR', at_(0, -.10, .95), V(1.00, .72, 1.0) * ER_, .008, np.stack([eu, ev, ED], 1))
LIDU = catmull([at_(-1.17, -.36, .34), at_(-.80, .16, .84), at_(.0, .40, 1.05), at_(.82, .12, .82), at_(1.20, -.46, .30)], 27); LIDD = catmull([at_(-1.17, -.36, .34), at_(-.66, -.76, .74), at_(.05, -.90, .74), at_(.74, -.82, .66), at_(1.20, -.46, .30)], 27)
b.ell('stbR', EC + ev * .030 - ED * .012, [.112, .092, .100], .016, np.stack([eu, ev, ED], 1))
b.cut('stbR', at_(0, -.36, .95), V(1.06, .66, 1.0) * ER_, .010, np.stack([eu, ev, ED], 1))
for i in range(26): r9 = lambda k: .0170 * (.55 + .45 * np.sin(PI * k / 26)); b.cap('stbR', LIDU[i], LIDU[i + 1], r9(i), r9(i + 1), .012); b.cap('stbR', LIDD[i], LIDD[i + 1], .62 * r9(i), .62 * r9(i + 1), .010)      # a heavy lid on top, a soft pouch below
K.pair('palp', 'head', h(.070, -.060, .385)); FE_ = catmull([h(.060, -.060, .370), h(.130, -.085, .450), h(.250, -.150, .480), h(.355, -.120, .455), h(.385, -.030, .430), h(.330, .010, .435), h(.300, -.040, .445)], 14)
b.cap('palpR', FE_[0], FE_[2], .020, .010, .03)
LX = [0, .04, .08, .12, .15, .18, .30]; LY = [-.150, -.156, -.160, -.152, -.134, -.108, -.050]; lipy = lambda x: PchipInterpolator(LX, LY)(np.clip(np.abs(x), 0, .34))      # lips that rest, corners turned up a little
for x_ in np.linspace(0, .160, 18): b.cut('jaw', h(x_, float(lipy(x_)), .38 - .5 * x_), V(.012, .0048 * (1 - .6 * (x_ / .165) ** 2), .26 * (1 - .45 * (x_ / .16) ** 2)) * H, .009 * H, rot(0, 0, np.degrees(np.arctan2(float(lipy(x_ + .01) - lipy(max(0, x_ - .01))), .02 if x_ > .01 else .02))))
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.05, .55)
K.nline = NL; K.bline = catmull([V(0, .3, .5), V(0, .35, 0), V(0, .2, -.7)], 40); K.freeze(); K.dec = [dict(o=EC, d=ED, u=eu, v=ev, z=ER_, shape=np.array([(np.cos(a), np.sin(a)) for a in np.linspace(0, 2 * PI, 24, endpoint=False)]), paint=None, bone='stbR')]
# ================= the shell: whorls wound round a leaning axis, solved in the half plane through that axis, so every point knows its place on the spiral
ay = AXT; ax = unit(np.cross(ay, V(0, 0, 1))); az_ = np.cross(ax, ay); RS = np.stack([ax, ay, az_], 1); G_, R0, TH0 = .60, .355, np.radians(80); NT = 3.35
YR = .92; RAMP = lambda t: smooth(-.02, .34, t); YB = lambda t: .215 + (YR - .215 + .06) * (1 - .74 ** np.maximum(t, 0)) / (1 - .74 ** NT); YT_ = lambda t: lerp(-.10, YB(t), RAMP(t))      # height of the road at turn t: it rises out of the back of the neck
def rw(t): y = (YB(t) - .215) / (YR - .155); return (.165 + .435 * np.clip(1 - y, 0, 1) ** 1.2) * lerp(.80, 1, RAMP(t))      # radius of the wall under it
def shellq(P): Q = (P - AXB) @ RS / SK; return np.hypot(Q[:, 0], Q[:, 2]), Q[:, 1], np.mod((TH0 - np.arctan2(Q[:, 2], Q[:, 0])) / (2 * PI), 1.), Q      # radius, height, share of a turn
def smax(a, b_, k): m = np.clip(.5 + .5 * (a - b_) / k, 0, 1); return lerp(b_, a, m) + k * m * (1 - m)
def shell0(P):
    r, y, s_, Q = shellq(P); d = np.full(len(P), 9.)
    for k in range(4): t = s_ + k; R = rw(t); T = YT_(t); dn = np.clip(T - y, 0, .6); q = smax((r - R + .012 - .44 * dn * (1 - .50 * np.clip(dn / .34, 0, 1))) * .90, (y - T + .16 * (r - R + .05)) * .95, .045); d = np.minimum(d, q)
    return smax(d, -(y + .060 - .10 * r), .07), s_, r, y, Q
SUT = []                                                        # the seam between one turn and the next
for t in np.linspace(.16, NT - 1.02, 300): SUT.append((t, rw(t + 1) + .44 * (YT_(t + 1) - YT_(t)) * .64 + .022, YT_(t) - .010))
SUT = np.array(SUT)
tp = lambda t, r, y: AXB + SK * RS @ V(r * np.cos(TH0 - 2 * PI * t), y, r * np.sin(TH0 - 2 * PI * t)); SEAM = np.array([tp(*q) for q in SUT]); OUTW = unit3(np.array([tp(t, r + .1, y + .045) - tp(t, r, y) for t, r, y in SUT])); ST_ = cKDTree(SEAM); SW = np.interp(SUT[:, 0], [.16, .34, 1.0, NT - 1.], [.010, .032, .027, .018])
FA_ = np.radians(62)                                              # where the crater is broken open: towards the one who looks
def ribs(P, th, y):
    """Gullies that rain and years cut: ridges of uneven width that part on the way down. 0 valley, 1 crest."""
    q = np.stack([np.cos(th) * 2.1, np.sin(th) * 2.1, y * .55], 1); a = 1 - np.abs(noise3(q + 3.1, 1.5, 2) * 2 - 1); b_ = 1 - np.abs(noise3(q * 1. + 9.7, 3.4, 2) * 2 - 1); return np.clip(a * .68 + b_ * .42 * smooth(.95, .2, y) + .05, 0, 1)
def breach(Q): f = np.arctan2(Q[:, 2], Q[:, 0]) - FA_; return np.exp(-(np.angle(np.exp(1j * f)) / .52) ** 2)
def shellf(P):
    d, s_, r, y, Q = shell0(P); th = s_ * 2 * PI; rib = ribs(P, th, y); wall = smooth(.030, .075, ST_.query(P, distance_upper_bound=.2)[0].clip(0, .2)); d = d - (.105 * (rib - .55)) * np.clip(r / .42, .35, 1.1) * wall; _, ci, ce = cracks(P * V(1, .55, 1), .105, 7, .35); d = d + (.020 * smooth(.10, .0, ce) - .026 * (ci - .5)) * wall
    d = d + .007 * (noise3(P * V(1, .45, 1), 7., 3) - .5) * 1.4 + .0020 * (noise3(P, 26., 2) - .5); dd, j = ST_.query(P, distance_upper_bound=.2); dd = np.where(np.isfinite(dd), dd, .2); w_ = SW[np.minimum(j, len(SW) - 1)]
    d = d - .012 * np.exp(-((dd - w_ * 1.50) / (w_ * .42)) ** 2); d = np.maximum(d, (w_ - dd)); br = breach(Q)
    rim = YR + .055 * (noise3(np.c_[np.cos(th) * 1.3, np.sin(th) * 1.3, 0 * th], 2.6, 3) - .5) * 2 - .115 * br; d = np.maximum(d, y - rim)
    bowl = np.sqrt(Q[:, 0] ** 2 + Q[:, 2] ** 2 + ((y - YR - .035) * 1.05) ** 2) - (.172 + .016 * (noise3(P, 11., 2) - .5) * 2); return np.maximum(d, -bowl)
def boxed(fn, lo, hi, res):
    n = np.ceil((hi - lo) / res).astype(int) + 1; g = [lo[i] + np.arange(n[i]) * res for i in range(3)]; o = np.concatenate([fn(np.stack(np.meshgrid(g[0][i:i + 12], g[1], g[2], indexing='ij'), -1).reshape(-1, 3)) for i in range(0, n[0], 12)]).reshape(n); v, f, _, _ = marching_cubes(np.pad(o, 1, constant_values=1.), 0.); v = (v - 1) * res + lo; w_ = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v),) * 2), directed=False)[1]; f = f[w_[f[:, 0]] == np.bincount(w_).argmax()]; k = np.zeros(len(v), int); u = np.unique(f); k[u] = np.arange(len(u)); return v[u], k[f]      # only the biggest piece, no crumbs
RESS = float(os.environ.get('SRES', .0125)); v, f = boxed(shellf, AXB + V(-1.05, -.22, -1.10), AXB + V(1.05, 1.30, 1.0), RESS); v, f = kit_.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(int(os.environ.get('STRI', 34000)), len(f) - 4), agg=4); v = v.astype(float); f = f.astype(np.int64); a, b_, c_ = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
if np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum() < 0: f = f[:, ::-1]
K.parts.append(((v, f, np.c_[np.full(len(v), .5) + 2 * K.T('shell'), np.zeros(len(v))]), 8, 'shell', False)); print('shell', len(f), 'height', v[:, 1].max().round(2), 'x', v[:, 0].min().round(2), v[:, 0].max().round(2), 'z', v[:, 2].min().round(2), v[:, 2].max().round(2))
def tube(C, N, W, hgt, pal, bone, seg=8):
    n = len(C); T = unit3(np.gradient(C, axis=0)); S_ = unit3(np.cross(T, N)); an = np.linspace(0, PI, seg); v = (C[:, None] + S_[:, None] * (np.cos(an)[None] * W[:, None])[..., None] + N[:, None] * (np.sin(an)[None] * W[:, None] * hgt)[..., None]).reshape(-1, 3); f = np.array([x for i in range(n - 1) for j in range(seg - 1) for a in [i * seg + j] for x in ([a, a + 1, a + seg], [a + 1, a + seg + 1, a + seg])]); g = v[f]; m = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (m * N[f[:, 0] // seg]).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, .999, n), seg) + 2 * K.T(pal), np.tile(np.abs(np.cos(an)), n)]), 8, bone, False))
ii = np.linspace(0, 299, 150).astype(int); tube(SEAM[ii] - OUTW[ii] * (SW[ii] * .62)[:, None], OUTW[ii], SW[ii] * 1.02 * (1 + .10 * np.sin(np.arange(150) * .9)), .55, 'lava', 'shell')
rr, tt = np.meshgrid(np.linspace(0, 1, 8), np.arange(28) / 28 * 2 * PI, indexing='ij'); yp = YR - .092 + .007 * np.cos(rr * 9); pv = SK * np.stack([rr * .168 * np.cos(tt), yp, rr * .168 * np.sin(tt)], -1).reshape(-1, 3) @ RS.T + AXB; pf = np.array([x for i in range(7) for j in range(28) for k in [(j + 1) % 28] for x in ([i * 28 + j, i * 28 + k, (i + 1) * 28 + j], [i * 28 + k, (i + 1) * 28 + k, (i + 1) * 28 + j])]); K.parts.append(((pv, pf, np.c_[rr.ravel() * .999 + 2 * K.T('pool'), np.zeros(rr.size)]), 8, 'shell', False))
K.pal('feel', ['#4a1a16', '#b83a18', '#ff7a22', '#ffc85a'], glow=.30); K.hard2([h(.056, -.060, .360), h(.130, -.085, .450), h(.250, -.150, .485), h(.365, -.120, .460), h(.410, -.020, .440), h(.360, .035, .445), h(.318, -.005, .450)], np.array([.0125, .0110, .0095, .0082, .0066, .0050, .0030]), 'feel', 'palpR', n=34, seg=9)
# ================= iron scales: tongues with a thick free edge, in rows like tiles
R_ = np.random.default_rng(4)
def scute(P, D, N, L_, W, bones, mirror=True, lift=.10, thick=.10, bow=.30, tip=.30, pal='scale'):
    """Many scales at once. P root, D direction, N outward. Each one is a rounded tongue, vaulted across, thicker at the free edge."""
    n = len(P); L_, W, lift = [np.broadcast_to(np.asarray(q, float), (n,)) for q in (L_, W, lift)]; N = unit3(N); D = unit3(D - N * (D * N).sum(1)[:, None]); S_ = np.cross(D, N); u = np.array([0, .22, .46, .68, .86, .97]); x = np.array([-1, -.55, 0, .55, 1.]); wd = np.array([.74, .93, 1.0, .93, .70, .30]); U, X = np.meshgrid(u, x, indexing='ij'); Xs = X * wd[:, None]; Uv = U - (.055 * X ** 2) * (U > .5); vault = (1 - X ** 2) * bow * .5 * (1 - .35 * U)
    flat = P[:, None, None] + D[:, None, None] * (Uv[None] * L_[:, None, None])[..., None] + S_[:, None, None] * (Xs[None] * W[:, None, None])[..., None]; sk = flat.reshape(-1, 3)
    for _ in range(4): sk = sk - grads(K.base, sk, .004) * np.clip(field(K.base, sk), -.04, .04)[:, None]
    gn = grads(K.base, sk, .006).reshape(flat.shape); sk = sk.reshape(flat.shape); m_ = gn.mean((1, 2)); gn = unit3((gn * .5 + unit3(m_)[:, None, None] * .5).reshape(-1, 3)).reshape(flat.shape)
    for i in range(n):
        top = sk[i] + gn[i] * (vault * W[i] + U * L_[i] * lift[i] + .004 - W[i] * .14 * (U < .1))[..., None]; k = 5; m = 6; low = top - gn[i] * (thick * W[i] * (.6 + 1.1 * U))[..., None] - D[i] * (.02 * L_[i] * U)[..., None]; v = np.vstack([top.reshape(-1, 3), low.reshape(-1, 3)]); o = m * k; f = [q for r in range(m - 1) for c0 in range(k - 1) for a in [r * k + c0] for q in ([a, a + 1, a + k], [a + 1, a + k + 1, a + k])]
        edge = [r * k for r in range(m)] + [(m - 1) * k + c0 for c0 in range(1, k)] + [r * k + k - 1 for r in range(m - 2, -1, -1)]
        f += [q for a, c0 in zip(edge[:-1], edge[1:]) for q in ([a, a + o, c0], [c0, a + o, c0 + o])]; f = np.array(f); g = v[f[:40]]; f = f if (np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]).sum(0) @ N[i]) > 0 else f[:, ::-1]; tt_ = np.r_[U.ravel(), U.ravel() * .98]; K.parts.append(((v, f, np.c_[np.clip(tt_, 0, .9995) + 2 * K.T(pal), np.abs(np.r_[X.ravel(), X.ravel()])]), 8, bones if isinstance(bones, str) else bones[i], bool(mirror and abs(P[i, 0]) > .012)))
def hits(O, D, far=1.2, A=None, n=200):
    A = K.base if A is None else A; O, D = [np.array(q) for q in np.broadcast_arrays(np.atleast_2d(np.asarray(O, float)), unit3(np.atleast_2d(np.asarray(D, float))))]; t = np.linspace(0, far, n); F = field(A, (O[:, None] + D[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), n); i = np.maximum(np.where((F > 0).any(1), np.argmax(F > 0, 1), n - 1), 1); q = np.arange(len(O)); f0, f1 = F[q, i - 1], F[q, i]; P = O + D * (t[i - 1] + (t[1] - t[0]) * np.clip(-f0 / (f1 - f0 + 1e-9), 0, 1))[:, None]; return P, grads(A, P)
BO = lambda z: np.where(z < -1.0, 'tail1', np.where(z < -.64, 'tail0', np.where(z < -.12, 'hips', np.where(z < .32, 'spine', 'chest'))))
FT = K.base[np.isin(K.base[:, 1], [b.names[q] for q in ('hips', 'spine', 'chest', 'tail0', 'tail1')])]
SP = catmull([V(0, 0, .66), V(0, 0, .2), V(0, 0, -.4), V(0, 0, -1.02)], 400)
def footrow(psi, n=700):
    q = np.linspace(0, 1, n); e0, e1 = .14, .90; a = np.where(q < e0, q / e0 * PI / 2, np.where(q > e1, PI / 2 + (q - e1) / (1 - e1) * PI / 2, PI / 2)); o = SP[np.clip((q - e0) / (e1 - e0) * 399, 0, 399).astype(int)]; d = np.c_[np.sin(a), 0 * a, np.cos(a)] * np.cos(psi) + V(0, 1, 0) * np.sin(psi); return hits(o, d, 1.3, FT)
for j, (ps, L_, w_) in enumerate(((13, .165, .062), (21, .180, .064), (30, .180, .064), (39, .175, .062), (49, .165, .060), (60, .150, .057))):      # hem first, then upwards
    P, N = footrow(np.radians(ps)); Pd, _ = footrow(np.radians(ps - 6)); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; step = w_ * 1.60; m = int(s_[-1] / step); at = (np.arange(m + 1) + .5 * (j % 2)) / m * s_[-1]; at = at[at <= s_[-1]]; I_ = lambda A: np.array([np.interp(at, s_, A[:, k]) for k in range(3)]).T
    q, nn, dn = I_(P), unit3(I_(N)), unit3(I_(Pd - P)); mid = q[:, 0] < .02; q[mid, 0] = 0; nn[mid, 0] = 0; dn[mid, 0] = 0; tg = unit3(np.gradient(I_(P), axis=0)); tg[mid] = 0; k = np.interp(q[:, 2], [-1.40, -1.05, -.5, .5, .95], [.45, .70, 1., .95, .72]); sd = smooth(.85, .35, q[:, 2]); d = dn + tg * (.34 * sd)[:, None] + nn * (.10 if j else .26); ok = ~((q[:, 2] > .62) & (q[:, 1] > .23)); scute(*(z[ok] for z in (q, d, nn)), (1.16 * L_ * k * R_.uniform(.93, 1.07, len(q)))[ok], (w_ * k ** .8 * R_.uniform(.96, 1.04, len(q)))[ok], BO(q[ok][:, 2]), lift=.13 + .10 * (j == 0))
# neck: rows that shrink towards the nape; the throat stays soft
NK = catmull([V(0, .30, .46), V(0, .40, .74), V(0, .55, .92), V(0, .71, 1.06)], 60)
for j, t in enumerate(np.linspace(.02, .86, 8)):
    i = int(t * 59); T = unit(NK[min(59, i + 1)] - NK[max(0, i - 1)]); u = unit(V(0, 1, -.4) - T * np.dot(V(0, 1, -.4), T)); w_ = lerp(.056, .030, t); L_ = lerp(.150, .084, t); a1 = lerp(118, 104, t); a = np.radians(np.linspace(0, a1, 200)); P, N = hits(np.tile(NK[i], (200, 1)), u * np.cos(a)[:, None] + V(1, 0, 0) * np.sin(a)[:, None], .7); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = (np.arange(40) + .5 * (j % 2)) * w_ * 1.62; at = at[at <= s_[-1]]; q = np.array([np.interp(at, s_, P[:, i]) for i in range(3)]).T; nn = unit3(np.array([np.interp(at, s_, N[:, i]) for i in range(3)]).T); q[at < 1e-6, 0] = 0; nn[at < 1e-6, 0] = 0; e_ = smooth(.62, 1., at / s_[-1]); scute(q, -T + V(0, -.35, 0) * smooth(.2, .8, at / s_[-1])[:, None], nn, 1.15 * L_ * (1 - .35 * e_), w_ * (1 - .30 * e_), 'chest' if t < .30 else 'neck' if t < .86 else 'head', lift=.12)
# crown and cheeks: small scales up to the root of the stalks, like a mail hood
for j, (z, y0, an, L_, w_) in enumerate(((-.27, .02, (17, 52, 86), .27, .118), (-.17, .02, (0, 34, 70, 100), .25, .112), (-.06, .0, (72, 100), .22, .092), (.05, -.03, (62, 88, 114), .19, .080))):
    a = np.radians(an); P, N = hits(np.tile(h(0, y0, z), (len(a), 1)), np.c_[np.sin(a), np.cos(a), 0 * a], .4); P[a < 1e-6, 0] = 0; N[a < 1e-6, 0] = 0; far_ = cKDTree(SL).query(P)[0] > .062; scute(P[far_], np.tile(V(0, .02, -1), (far_.sum(), 1)) + np.c_[P[far_][:, 0] * 1.4, -np.abs(P[far_][:, 0]) * 1.2, 0 * P[far_][:, 0]], N[far_], L_ * H * 1.05, w_ * H * 1.15, 'head', lift=.13, thick=.12, pal='plate')
def mask(rows):                                          # the iron face: plates that part from the middle like a wise old brow
    for ro_, rd, ti, L_, w_, pal, lf in rows:
        P, N = hits(h(*ro_)[None], V(*rd)[None], .5); P[abs(P[:, 0]) < .006, 0] = 0; scute(P, V(*ti)[None], N, L_ * H, w_ * H, 'head', lift=lf, thick=.13, bow=.36, pal=pal)
mask([((0, -.06, .14), (.95, .02, .30), (.12, -.75, .30), .150, .060, 'plate', .10), ((0, -.04, .14), (.80, .28, .50), (.26, -.80, .40), .165, .064, 'plate', .12),
      ((0, -.02, .12), (.95, .34, .12), (.30, -.85, .16), .185, .068, 'plate', .14), ((0, .0, .12), (.62, .60, .44), (.36, -.80, .50), .185, .072, 'plate', .16),
      ((0, .0, .10), (.30, .85, .30), (.30, -.62, .75), .215, .074, 'plate', .17), ((0, .0, .09), (0, .95, .22), (0, -.55, .85), .300, .100, 'shield', .13)])
mask([((0, z0, .20), (0, y1, 1.), (0, -.55, .85), L_, w_, 'plate', .10) for z0, y1, L_, w_ in ((-.02, .06, .110, .044), (.0, .30, .125, .056), (.0, .56, .140, .070))])
for j, u in enumerate((.40, .58)):                      # iron cuffs climb the stalks
    i = u * 10; q = lerp(SL[int(i)], SL[int(i) + 1], i % 1); T = unit(SL[int(i) + 1] - SL[int(i)]); e1 = unit(np.cross(T, V(0, 0, 1))); e2 = np.cross(T, e1); a = np.arange(6) / 6 * 2 * PI + .5 * (j % 2); O = np.tile(q, (6, 1)); P, N = hits(O, e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None], .15); kp = P[:, 0] > .055; P, N = P[kp], N[kp]; r_ = float(np.interp(i, np.arange(11), SR_)); scute(P, np.tile(-T, (len(P), 1)), N, r_ * 1.15, r_ * .60, 'staR', lift=.16, thick=.14)
# ================= the stairs: the spiral goes on without the snail
RS_ = np.random.default_rng(8); STEP = []
def isle(P, c_, r, seed):
    """A step: flat broken top, bank of brass, underside drawn down to a point like cooled lava."""
    Q = (P - c_) @ RS; rd = np.hypot(Q[:, 0], Q[:, 2]) / r; an = np.arctan2(Q[:, 2], Q[:, 0]); y = Q[:, 1] / r; w = 1 + .16 * (noise3(np.c_[np.cos(an) * 1.2, np.sin(an) * 1.2, 0 * an + seed], 1.6, 2) - .5) * 2 + .05 * np.cos(an * 6 + seed); cone = rd - w * np.clip(1 + (y + .10) * (2.0 + .7 * np.cos(an * 2 + seed)), 0, 1.0) ** .55; top = y - .10 - .05 * noise3(P + seed, 9., 2); d = np.maximum(cone, top) * r * .72; return d + .20 * r * (np.abs(noise3(P + seed, 1.5 / r, 3) - .5) * 2 - .35) * smooth(.05, -.3, y)
TOPC = AXB + SK * RS @ V(0, YR, 0); NST = 9; A0_ = FA_ + np.radians(40)
for i in range(NST):
    u = i / (NST - 1); a = A0_ - 2 * PI * 1.30 * u; rad = lerp(.34, .25, u); hgt = .07 + .98 * u ** .92; c_ = TOPC + RS @ V(np.cos(a) * rad, hgt, np.sin(a) * rad); r = lerp(.175, .078, u ** .85); STEP.append((c_, r)); B(f'orb{i}', 'shell', c_); v, f = boxed(lambda P: isle(P, c_, r, i * 3.7), c_ - V(1.5, 1.6, 1.5) * r, c_ + V(1.5, .5, 1.5) * r, r / 11); v, f = kit_.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(820, len(f) - 4), agg=4); v = v.astype(float); f = f.astype(np.int64); a_, b_, c1 = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; f = f[:, ::-1] if np.einsum('ij,ij->i', a_, np.cross(b_, c1)).sum() < 0 else f; Q = (v - c_) @ RS / r; K.parts.append(((v, f, np.c_[np.clip((Q[:, 1] + 1.3) / 1.5, 0, .999) + 2 * K.T('step'), np.clip(np.hypot(Q[:, 0], Q[:, 2]) / 1.3, 0, 1)]), 8, f'orb{i}', False))
def ball(c_, r, pal, bone, sq=(1, 1, 1), n=9, m=12):
    a, b_ = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 2 * PI; v = np.stack([np.outer(np.cos(a), np.cos(b_)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b_))], 2)[1:-1].reshape(-1, 3); v = np.vstack([v, [0, -1, 0], [0, 1, 0]]) * V(*sq) * r; q = n - 2; f = [x for i in range(q - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, (i + 1) * m + j, i * m + k], [i * m + k, (i + 1) * m + j, (i + 1) * m + k])] + [[q * m, j, (j + 1) % m] for j in range(m)] + [[q * m + 1, (q - 1) * m + (j + 1) % m, (q - 1) * m + j] for j in range(m)]; f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = np.where(((g * v[f].mean(1)).sum(1) > 0)[:, None], f, f[:, ::-1]); K.parts.append(((v + c_, f, np.c_[np.clip((v[:, 1] / r / sq[1] + 1) / 2, 0, 1) * .9995 + 2 * K.T(pal), np.zeros(len(v))]), 8, bone, False))
for i in range(NST - 1):                                          # the lava does not fall, it climbs: drops from stair to stair
    for k, q in enumerate((.36, .64)): u = (i + q) / (NST - 1); a = A0_ - 2 * PI * 1.30 * u; rad = lerp(.34, .25, u); r = lerp(.030, .011, u) * (1 if k else .72); ball(TOPC + RS @ V(np.cos(a) * rad, .07 + .98 * u ** .92 + .13 - .05 * u, np.sin(a) * rad), r * .8, 'drop', f'orb{i}', (1, 1.18, 1))
for q, r in ((V(.02, .02, .0), .046), (V(-.05, .14, .03), .034), (V(.03, .25, -.03), .024), (V(-.01, .38, .02), .017)): ball(TOPC + RS @ q, r, 'drop', 'orb0', (1, 1.18, 1))
# his power: the crater coughs. A fountain, glowing stones on wide arcs with fire behind them, and streams that leap from stair to stair
B('veilC', 'shell', TOPC); BR9 = np.random.default_rng(4); BOMB = []
for a, L_, w in ((.3, .30, .034), (1.7, .24, .030), (2.9, .32, .032), (4.2, .22, .028), (5.3, .28, .030), (.0, .38, .036)): o_ = V(np.cos(a), 0, np.sin(a)) * (.0 if w == .036 else 1.); K.hard2([TOPC + RS @ q for q in (o_ * .03 + V(0, -.06, 0), o_ * .06 + V(0, L_ * .45, 0), o_ * .12 + V(0, L_ * .85, 0), o_ * .20 + V(0, L_, 0), o_ * .27 + V(0, L_ * .86, 0))], np.array([1., .95, .70, .42, .06]) * w, 'stream', 'veilC', False, n=14, seg=8)
for j, (a, R_o, hi, q_, r) in enumerate(((20, .86, .62, .86, .070), (80, .80, .74, .74, .056), (136, .92, .66, .98, .064), (196, .84, .74, .80, .058), (250, .96, .60, .92, .062), (310, .90, .74, .78, .054), (346, 1.02, .66, 1.06, .046))):      # q_: how far along its arc the stone is now
    o_ = V(np.cos(np.radians(a)), 0, np.sin(np.radians(a))); arc = lambda t, o_=o_, R_o=R_o, hi=hi: TOPC + o_ * R_o * t + V(0, 1, 0) * (.06 + hi * 4 * t * (1 - t * .92) * .62); bn = f'orb{NST + j}'; c_ = arc(q_); B(bn, 'shell', c_); BOMB.append((c_, r)); t = np.linspace(q_, max(.08, q_ - .52), 7)
    ball(c_, r, 'bomb', bn, n=9, m=12); (v, f, t9), *q = K.parts.pop(); u = unit3(v - c_); pl = unit3(BR9.normal(size=(14, 3))); pd = BR9.uniform(.76, 1.0, 14); rr_ = np.min(np.where(u @ pl.T > .05, pd / np.maximum(u @ pl.T, .05), 9), 1); K.parts.append(((c_ + u * (np.minimum(rr_, 1.06) * r)[:, None], f, t9), *q))
    for m9, (dx, w) in enumerate(((0, .86), (.5, .46), (-.5, .42))): sd_ = np.cross(o_, V(0, 1, 0)) * dx * r; K.hard2([arc(t9_) + sd_ * (1 - i9 * .1) + V(0, .012 * i9 * abs(dx), 0) for i9, t9_ in enumerate(t if dx == 0 else np.linspace(q_, max(.08, q_ - .32), 7))], np.array([.80, .95, .80, .58, .38, .20, .02]) * r * w, 'stream', bn, False, n=13, seg=7)
for i in range(NST - 1):
    (c0, r0), (c1, r1) = STEP[i], STEP[i + 1]; m_ = (c0 + c1) / 2 + ay * (.10 + .5 * np.linalg.norm(c1 - c0)); w = lerp(.019, .008, i / (NST - 2)); K.hard2([c0 + ay * r0 * .02, c0 * .72 + m_ * .28 + ay * .035, m_, c1 * .72 + m_ * .28 + ay * .035, c1 + ay * r1 * .05], np.array([1.3, .9, .7, .9, 1.5]) * w, 'stream', f'orb{i}', False, n=16, seg=7)
B('perch', 'root', [0, 0, 0])
GC, GR = V(0, 0, -.04), (.98, 1.72)
# the small anchor on the last stair
AC_, ar = STEP[-1][0] + ay * .008, .105; fx = unit(V(1, 0, -.55)); PT = lambda x, y: AC_ + (fx * x + ay * y) * ar
K.hard2([PT(-.02, .10), PT(.0, .7), PT(.02, 1.30)], [.0088, .0078, .0070], 'gold', f'orb{NST - 1}', False, n=10, seg=8); K.hard2([PT(-.62, .62), PT(-.46, .30), PT(-.02, .06), PT(.44, .30), PT(.60, .62)], [.0020, .0080, .0105, .0080, .0020], 'gold', f'orb{NST - 1}', False, n=22, seg=8)
for sg in (-1, 1): K.hard2([PT(.60 * sg, .66), PT(.40 * sg, .44)], [.0008, .0125], 'gold', f'orb{NST - 1}', False, n=6, seg=6)
a = np.linspace(0, 2 * PI, 17); K.hard2([PT(.02 + .17 * np.cos(q), 1.46 + .17 * np.sin(q)) for q in a], [.0050] * 17, 'gold', f'orb{NST - 1}', False, n=32, seg=6)
# ================= colours
def p_scale(p, t, x, P, N, k=1.):
    """Iron of the deep: petrol-dark, green patina that creeps from the root, brass worn bright along the free edge, and the fire of the foot under it."""
    d = np.maximum(t, np.abs(x) * .62 + t * .38); gl = .5 + .5 * np.cos(d * 40); n1, n2 = noise3(P, 4., 3), noise3(P, 30., 3); c = ramp(['#0b161b', '#12303a', '#1c4a55', '#2b6a70'], np.clip(t * .9 + .7 * (n1 - .5), 0, 1)); pa = smooth(.50, .70, n1 + .45 * (n2 - .5)) * smooth(.98, .4, d); c = mix(c, X_('#3f9c88'), pa * .60); c = c * (1 - .22 * gl * smooth(.15, .5, d))[:, None]; e_ = smooth(.82, .93, d + .08 * (n2 - .5)); c = mix(c, mix(X_('#a87426'), X_('#ffd070'), smooth(.35, .7, n2)), e_ * .95); lo = smooth(.20, .02, t) * k; c = mix(c, X_('#8a1f08'), lo * .7); return c, -.0012 * gl + .0010 * n2, .42 - .10 * e_ + .25 * pa, X_('#ff4a10') * (lo * .55)[:, None]
def rock(P, N, up, rib, n1, n2, n3):
    """Iron rock: dark in the gullies, petrol on the shoulders, patina that has run down in streaks, ash where it lies flat."""
    st = noise3(P * V(1, .16, 1), 13., 3); c = ramp(['#080d11', '#102029', '#1b3a45', '#2f5d68', '#4a7f86'], np.clip(.40 + 1.05 * (rib - .5) + .35 * (n2 - .5) + .20 * N[:, 1], 0, 1)); c = mix(c, X_('#45a894'), smooth(.56, .74, st + .25 * (n1 - .5) + .10 * (n3 - .5)) * .60); return mix(c, X_('#b9cbc4'), smooth(.45, .95, N[:, 1] + .5 * (n2 - .5)) * up * .45)
def p_shell(p, t, x, P, N):
    r, y, s_, Q = shellq(P); dd, j = ST_.query(P); w_ = SW[j]; k = dd / w_; n1, n2, n3 = noise3(P, 3.4, 3), noise3(P, 12., 3), noise3(P, 42., 3); th = s_ * 2 * PI; rib = ribs(P, th, y); gr = .5 + .5 * np.cos(th * 60 + 9 * n1 + 5 * y); c = rock(P, N, smooth(.45, .98, y), rib, n1, n2, n3) * (1 - .16 * gr * smooth(.9, .4, y))[:, None]
    br = smooth(2.3, 1.6, k + 1.2 * (n2 - .5)); c = mix(c, ramp(['#5a3a14', '#b8842e', '#ffd070'], np.clip(n3 * .7 + .45 * rib, 0, 1)), br * .95); bed = smooth(1.5, .95, k); c = mix(c, X_('#3a0f08'), bed); em = X_('#ff4a0e') * (np.exp(-np.maximum(k - 1, 0) / .60) * .65)[:, None]
    ins = smooth(YR - .20, YR - .10, y) * smooth(.205, .165, np.sqrt(r ** 2 + ((y - YR - .035) * 1.05) ** 2)); hot = smooth(.32, .12, np.sqrt(r ** 2 + (y - YR + .04) ** 2)); br9 = breach(Q); c = mix(c, X_('#5a1408'), ins * .85); em = em + X_('#ff5512') * (hot * .50 * (.30 + .70 * ins))[:, None]
    un = smooth(-.35, -.85, N[:, 1]) * smooth(.12, .0, y); c = mix(c, X_('#a82c0a'), un); em = em + X_('#ff5512') * (un * .45)[:, None]
    f9 = np.angle(np.exp(1j * (np.arctan2(Q[:, 2], Q[:, 0]) - FA_ + .10 * np.sin(y * 24)))) * np.maximum(r, .05); run = smooth(.055, .034, np.abs(f9) + .03 * (n2 - .5) + .03 * smooth(.75, .45, y)) * smooth(YT_(NT - 2.0) - .02, YT_(NT - 2.0) + .02, y) * (r > .10); lv, cr = molten(0 * r, f9 / .05, P); c = mix(c, lv, run); em = em * (1 - run)[:, None] + lv * (run * .95 * (1 - .8 * cr))[:, None]
    return c, .0016 * (n3 - .5) - .0010 * gr, np.clip(.60 - .25 * br + .1 * (n2 - .5), .2, .9), em
def p_step(p, t, x, P, N):
    n1, n2, n3 = noise3(P, 5., 3), noise3(P, 18., 3), noise3(P, 55., 3); c = rock(P, N, np.ones(len(P)), .5 + 1.2 * (n2 - .5), n1, n2, n3); br = smooth(.10, .05, np.abs(t - .90) + .05 * (n2 - .5)) * smooth(.70, .85, x); c = mix(c, mix(X_('#a87426'), X_('#ffd070'), n3), br * .9); dn_ = smooth(-.05, -.75, N[:, 1]); lo = dn_ * smooth(.90, .55, t); lo = lo * smooth(.80, .30, t + .30 * (n2 - .5)); _, _, e_ = cracks(P + .02 * (n2 - .5)[:, None], .090, 5, .6); ck = smooth(.060, .015, e_) * smooth(.86, .60, t) * smooth(.2, -.3, N[:, 1]); c = mix(c, X_('#d8400c'), lo * .85); c = mix(c, X_('#ff9a30'), np.maximum(ck * .75, smooth(.42, .12, t))); return c, -.003 * ck + .002 * (n3 - .5), .6 - .25 * br, X_('#ff4a10') * (lo * .45)[:, None] + X_('#ff8a2a') * (ck * .95)[:, None]
def p_drop(p, t, x, P, N): n = noise3(P, 26., 2); c = ramp(['#e2380a', '#ff7a18', '#ffb43c', '#ffe9a0'], np.clip(t + .5 * (n - .5), 0, 1)); return c, 0 * t, np.full(len(t), .3), c * .95
def molten(q, u, P):
    n = noise3(P, 16., 3); cr = smooth(.50, .66, n + .35 * (np.abs(u) - .5)); c = ramp(['#d8300a', '#ff6a14', '#ffae3a', '#ffe28e'], np.clip(1 - np.abs(u) * .9 + .5 * (.5 - n), 0, 1)); return mix(c, X_('#2a0d08'), cr * .85), cr
def p_lava(p, t, x, P, N): c, cr = molten(t, x, P); return c, -.002 * cr, .35 + .4 * cr, c * (.72 * (1 - .9 * cr))[:, None]
def p_pool(p, t, x, P, N): c, cr = molten(t, t * .8, P); return c, 0 * t, .4 + .4 * cr, c * (.90 * (1 - .9 * cr))[:, None]
def p_shield(p, t, x, P, N):
    c, hm, ro, em = p_scale(p, t, x, P, N, 0.); sx, sy = (P[:, 0] - HC[0]) / H, (t - .54) * -.300; sr = np.hypot(sx, sy); ph = sr / .0215 - np.arctan2(sy, sx) / (2 * PI); m = np.where(sr < .012, 1., smooth(.27, .17, np.abs((ph % 1) - .5))) * smooth(.072, .066, sr); ed_ = smooth(.40, .30, np.abs((ph % 1) - .5)) * smooth(.080, .072, sr); c = mix(c, X_('#2a0d08'), ed_ * .8); c = mix(c, X_('#ffb84a'), m); return c, hm - .004 * m, ro, em + X_('#ff8a24') * (m * .85)[:, None]
def p_stream(p, t, x, P, N): n = noise3(P, 20., 3); c = ramp(['#ffc64a', '#ff9420', '#ff640f', '#dc360a', '#86180a'], np.clip(t + .5 * (n - .5), 0, 1)); cr = smooth(.62, .72, n) * smooth(.2, .7, t); c = mix(c, X_('#3a100a'), cr * .8); return c, -.003 * cr, np.full(len(t), .45), c * lerp(.62, .50, t)[:, None]
BC_ = np.array([q[0] for q in BOMB]); BR_ = np.array([q[1] for q in BOMB])
def p_bomb(p, t, x, P, N): _, j = cKDTree(BC_).query(P); u = (P - BC_[j]) / BR_[j][:, None]; Q = u + BC_[j] * 31; _, i, e = cracks(Q, 1.25, 3, .7); v = smooth(.16, .03, e); ha = smooth(.45, .06, e); c = mix(X_('#14100f'), X_('#3a2c2b'), smooth(.2, .9, i)); H_ = ramp(['#b02c08', '#ff6a14', '#ffb040', '#ffeeb0'], v); c = mix(mix(c, X_('#a02c0c'), ha * .85), H_, smooth(.05, .5, v)); return c, -.004 * v, np.full(len(P), .7), X_('#ff4a0e') * (ha * .50)[:, None] + H_ * (smooth(.1, .6, v) * 1.1)[:, None]
def p_scorch(p, t, x, P, N):
    l, i, e = cracks(P * V(1, 0, 1), .27, 6, .6, .05); n1, n2 = noise3(P, 7., 3) - .5, noise3(P, 40., 3) - .5; c = ramp(['#0c0d10', '#161a1e', '#26292e', '#3d4146'], np.clip(.40 + .55 * (i - .5) + .5 * n1 + .5 * n2, 0, 1)); h_ = smooth(1.02, .55, t + .35 * n1); w_ = lerp(.008, .046, h_); hot = smooth(w_, w_ * .3, e) * smooth(.02, .2, h_); ha = smooth(w_ * 4.5, w_, e) * h_; hc_ = ramp(['#8a1a06', '#ff5410', '#ffb040'], h_); c = mix(mix(c, X_('#7a1c08'), ha * .8), hc_, hot); return c, -.009 * smooth(.09, .0, e) + .004 * n2, np.full(len(t), .8), X_('#ff4a10') * (ha * .35)[:, None] + hc_ * (hot * .95)[:, None]
PAINT.update(stream=p_stream, bomb=p_bomb, scorch=p_scorch, shield=p_shield, plate=lambda *a: p_scale(*a, k=.0), step=p_step, drop=p_drop, scale=p_scale, shell=p_shell, lava=p_lava, pool=p_pool)
def paint(P, N):
    """Soft dark skin: wine-brown above, ember-warm where it is thin; folds glow a little."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; n1, n2, n3 = noise3(P, 5., 3) - .5, noise3(P, 34., 3) - .5, noise3(P, 90., 2) - .5; c = mix(X_('#3a1420'), X_('#6a2226'), smooth(-.25, .25, n1)); c = mix(c, X_('#d8501e'), smooth(.1, -.8, N[:, 1]) * .28); hm = .0026 * n2 + .0012 * n3; em = np.zeros((len(P), 3)); ro = np.full(len(P), .42)
    # throat and neck: soft rings of skin
    d, j = cKDTree(NK).query(P); s_ = j / 59 * .85; ne = smooth(.33, .27, d) * (P[:, 2] > .55) * smooth(.12, .02, z) * smooth(.3, -.2, N[:, 1]); fo = np.abs(np.sin((s_ + .012 * n1 + .10 * np.abs(P[:, 0])) * 44)); cr = smooth(.30, .02, fo) * ne; hm = hm - .0050 * cr; c = mix(c, X_('#ff7a2a'), cr * .80); em = em + X_('#ff5a14') * (cr * .42)[:, None]
    # face: lighter muzzle, warm lips, lines beside the mouth
    fa = smooth(.02, .20, z) * smooth(-.40, -.25, y) * (np.linalg.norm(P - HC, axis=1) < .42); c = mix(c, X_('#5c3430'), fa * .55); c = mix(c, X_('#a85a40'), fa * smooth(.30, .46, z) * smooth(.02, -.10, y) * .75); dy = np.abs(y - lipy(x)); li = smooth(.014, .004, dy) * (z > .1) * (x < .175) * fa; c = mix(c, X_('#ff7a22'), li); em = em + X_('#ff6a18') * (li * smooth(.175, .10, x) * .60)[:, None]; hm = hm - .003 * li; lp = smooth(.045, .014, dy) * (1 - li) * (z > .1) * (x < .20) * fa; c = mix(c, X_('#ff9a5a'), lp * .40)
    # stalks: they warm up to molten glass under the eye
    ds, js = cKDTree(SL).query(A); on = smooth(.080, .062, ds) * smooth(.15, .22, y); u = js / 10; near = np.linalg.norm(A - EC, axis=1); ri = .5 + .5 * np.cos((y + .02 * n1) * 120); hot = on * smooth(.30, .85, u) * smooth(.060, .070, near); c = mix(c, ramp(['#4a2420', '#a82d0e', '#f0611a', '#ff9a34'], np.clip(u - .12 * ri, 0, 1)), hot); em = em + ramp(['#200404', '#c22c08', '#ff5a12', '#ff8a24'], np.clip(u - .15 * ri, 0, 1)) * (hot * .42 * smooth(.2, .9, u))[:, None]; hm = hm - .0022 * ri * on; hv = (A - EC) @ ev; lidz = smooth(.150, .130, near) * smooth(-.090, -.058, hv) * (y > .50); n5 = noise3(P, 24., 3); c = mix(c, mix(X_('#3a1a1c'), X_('#6e2f28'), smooth(-.4, .8, N[:, 1])), lidz); c = mix(c, mix(X_('#1d4350'), X_('#3f9a8a'), smooth(.45, .72, n5)), lidz * smooth(.030, .095, hv + .030 * (n5 - .5)) * .92); em = em * (1 - lidz)[:, None]; X9, Y9 = (A - EC) @ eu / ER_, (A - EC) @ ev / ER_; rm = smooth(.0120, .007, np.minimum(cKDTree(catmull(LIDU, 60)).query(A)[0] - .0125, cKDTree(catmull(LIDD, 60)).query(A)[0] - .0060)) * lidz; c = mix(c, mix(X_('#9a5a1e'), X_('#ffc860'), n5), rm * .85); so = lidz * smooth(.055, .048, near); c = mix(c, X_('#140506'), so); ro = lerp(ro, .30, lidz)
    fd, fj = cKDTree(catmull(FE_, 60)).query(A); fl = smooth(.024, .015, fd) * smooth(8, 45, fj); fc = ramp(['#8a2a18', '#ff6a1e', '#ffc85a'], fj / 59); c = mix(c, fc, fl); em = em + fc * (fl * .45 * smooth(15, 55, fj))[:, None]
    un = smooth(.075, .0, P[:, 1]); c = mix(c, X_('#ff7a2a'), un * .8); em = em + X_('#ff5a14') * (un * .55)[:, None]; return c, hm, ro, em
K.coat('#3a2022', '#3a2022', '#3a2022')
K.pose = dict(chest=[0, .05, 0], neck=[-.03, .12, 0], head=[.05, .16, .03], staR=[.05, .02, -.05], stbR=[.0, .0, -.02], staL=[-.05, .0, .09], stbL=[.02, .04, .04], tail0=[0, -.12, 0], tail1=[0, -.22, 0], palpR=[.0, .1, 0], palpL=[.12, .0, 0])
K.h, K.hp = (lambda x, y, z: HC + V(x, y, z) * H), (lambda P: (P - HC) / H); K.hc, K.H = HC + V(0, .17, .03), .74      # the portrait takes in the eyes on their stalks
def ground_card(bn, bi, one, S=640, m=9):
    """The ground answers: a flat card with a soft edge, so it lies in the floor instead of on it. Picture only: the game hides the bone perch."""
    x, z = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); P = np.stack([GC[0] + x * GR[0], 0 * x, GC[2] + z * GR[1]], -1).reshape(-1, 3); r = np.hypot(x, z).ravel(); n = noise3(P, 3.0, 4) - .5; c, _, _, e = p_scorch(None, np.clip(r * 1.05, 0, 1), 0 * r, P, P); a = smooth(.96, .42, r + .55 * n) * .94; g = np.linspace(-1, 1, m); gx, gz = np.meshgrid(g, g); v = np.stack([GC[0] + gx * GR[0], 0 * gx + .004, GC[2] + gz * GR[1]], -1).reshape(-1, 3)
    f = np.array([t for i in range(m - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + m, o + 1], [o + 1, o + m, o + m + 1])]); uv = np.stack([(gx + 1) / 2, (gz + 1) / 2], -1).reshape(-1, 2); q = lambda z_: (np.clip(z_, 0, 1).reshape(S, S, -1) * 255 + .5).astype(np.uint8); return dict(name='steam_ground', v=v, n=np.tile(V(0, 1, 0), (len(v), 1)), uv=uv, f=f, w=one(len(v), 'perch'), color=Image.fromarray(q(np.c_[srgb(c), a]), 'RGBA'), emit=Image.fromarray(q(srgb(e * a[:, None]))), rough=.9, double=False)
import kit as kit_, struct, json; K.extra = [ground_card] if os.environ.get('FLOOR') else []; _wg = kit_.write_glb
def write_glb(path, bones, parts, *a, **k):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one) for g in K.extra], *a, **k); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'steam': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
from wonder import wonder
wonder(K, shed=[lambda A, N, q, P: (smooth(.16, .08, np.linalg.norm(P - TOPC, axis=1)), 0, 0)], into='smoke', trace='light', power=tuple(TOPC + V(0, .08, 0)), reach=.32)      # smoke stands above the crater, he leaves a shining trail like every snail
K.alive = .10; K.save(tris=33000)
