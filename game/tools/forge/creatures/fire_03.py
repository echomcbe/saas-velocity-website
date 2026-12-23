"""FIRE 3. BRANDAVAR, the Fire Carrier.
ONE IDEA: the black kite of the bushfires, which really carries burning sticks to unburnt grass and hunts what runs. He has just come down with his fire and pins it under one foot, wings still up, already looking for the next strip of grass.
Real animal: black kite and hobby: lean body held level, small flat head pushed forward, long narrow wings bent at the wrist, forked tail, long legs. Exaggerated: the scythe wings.
Habitat in the design: soot (matt feathers), grass that burns from the tip inwards (every long feather smoulders the same way: black, deep red, a glowing front, a pale hot edge), burnt feet.
Eye: a real raptor eye, a wet golden ball sunk under a hard feathered brow, with the narrow ring of bare ember skin that kites and falcons have; singed plumes stream back from it like the strap of goggles.
HIS RING: a green branch bent into a hoop, held in his talons; where its two ends cross, it burns.
MOTIF: the scythe / blade that burns at its tip. Big: wings and tail fork. Medium: crest, coverts, flames. Small: breast feathers, talons.
COLOUR: 60 soot black, 30 deep red, 10 ember orange and gold, the only thing that glows.
Feather tools (quill, hug, lay, loft) follow the ones written for sky_01."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import least_squares
from PIL import Image
GLOW = '#ff8a3a'; PI = np.pi; X_ = hexc; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
PROF = {k: pch(*v) for k, v in dict(
    prim=([0, .05, .20, .50, .74, .90, .97, 1], [.34, .60, .94, 1., .80, .42, .15, .01]),      # long pointed flight feather
    sec=([0, .08, .35, .70, .90, .97, 1], [.42, .76, 1., .96, .62, .26, .01]),
    cov=([0, .12, .42, .72, .92, 1], [.55, .84, 1., .80, .34, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .50, .01]),
    crest=([0, .12, .40, .75, .93, 1], [.40, .74, 1., .62, .22, .01]),
    tail=([0, .10, .45, .80, .93, .98, 1], [.34, .58, .92, 1., .66, .28, .01])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]
def smoulder(t, x, P, a, k=1.):
    """Burning from the tip inwards: soot, deep red, a ragged glowing front that runs along the barbs, a pale hot edge."""
    q = (t - a) / (1 - a) + .30 * (noise3(P, 15., 2) - .5) + .10 * (noise3(P, 60., 2) - .5) + .12 * x ** 2; c = ramp(['#17110f', '#1d1311', '#5a170e', '#a92c10', '#f0641a', '#ffa347', '#ffd796'], np.clip(.12 + q * .88, 0, 1)); g = smooth(.42, 1., q) * k; return c, c * g[:, None]
class Hawk(Beast):
    hugs = []
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('wood'): return woodpaint(P, t)
        if p.get('horn'): return hornpaint(P, N)
        if p.get('fire'): return firepaint(t, x, P)
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('smo'):
            a, k = p['smo']; c1, e = smoulder(t, x, P, a, k); m = smooth(a - .30, a + .05, t); c = mix(c, c1, m); b_ = .5 + .5 * np.sin((t - x * .28) * 6.283 * p['vane']); c = c * (1 - .20 * b_)[:, None]; e = e * (1 - .55 * b_)[:, None]; rb = np.exp(-(x / .07) ** 2) * smooth(1., .8, t); c = mix(c, c * .45, rb * .8); h = h + .0012 * rb - .0006 * b_
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        return c, h, r, e
    def _skin(s, P, N): return paint(P, N)
    def _eyes(s, iris, one, S=512, na=22, nb=32):
        """A real eye: a wet ball in its socket. Gold iris with fine spokes, dark rim, round pupil, one window of light."""
        a, b_ = np.meshgrid(np.linspace(0, 1.95, na), np.linspace(0, 2 * PI, nb + 1), indexing='ij'); d = np.stack([np.sin(a) * np.cos(b_), np.sin(a) * np.sin(b_), np.cos(a)], -1).reshape(-1, 3); g = np.array([t for i in range(na - 1) for j in range(nb) for t in ([i * (nb + 1) + j, (i + 1) * (nb + 1) + j, i * (nb + 1) + j + 1], [i * (nb + 1) + j + 1, (i + 1) * (nb + 1) + j, (i + 1) * (nb + 1) + j + 1])]); x_ = unit(np.cross(V(0, 1, 0), GAZE)); M_ = np.stack([x_, np.cross(GAZE, x_), GAZE], 1); r = d @ M_.T; k = np.where(d[:, 2] > 0, 1, 2 - np.hypot(d[:, 0], d[:, 1])); uv = np.c_[.5 + d[:, 0] * k * .245, .5 - d[:, 1] * k * .245]
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; x, y = x / .49, -y / .49; q = np.hypot(x, y); an = np.arctan2(y, x); fib = noise3(np.stack([np.cos(an) * 9, np.sin(an) * 9, q * 1.2], -1).reshape(-1, 3), 1.6, 3).reshape(S, S); spk = noise3(np.stack([np.cos(an) * 26, np.sin(an) * 26, q * 1.5], -1).reshape(-1, 3), 1.4, 2).reshape(S, S)
        z = np.clip((q - .40) / .42, 0, 1); I = ramp(['#8a2f04', '#e8780a', '#ffb31c', '#ffcf3e', '#d9780c'], z.ravel()).reshape(S, S, 3) * (.62 + .55 * fib + .28 * spk)[..., None]; I = I * (1 - .55 * smooth(.10, .85, y))[..., None] * (1 + .35 * smooth(-.15, -.7, y))[..., None]; I = mix(I, X_('#1c0703'), smooth(.77, .90, q)); pu = smooth(.405, .385, q); c = mix(I, X_('#050202'), pu); c = mix(c, X_('#120504'), smooth(.90, .94, q)); e_ = I * (.22 * (1 - pu) * smooth(.88, .74, q))[..., None]
        wn_ = np.maximum(smooth(.150, .125, np.hypot((x + .27) / 1.15, y - .27)), .55 * smooth(.070, .050, np.hypot(x - .26, y + .30))); c = mix(c, V(1, 1, 1), wn_); e_ = mix(e_, V(.95, .95, .92), wn_); f8 = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); n = len(r)
        return dict(name='eye', v=np.vstack([r * ER_ + EC, (r * ER_ + EC) * V(-1, 1, 1)]), n=np.vstack([r, r * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + n]), w=one(2 * n, 'head'), color=Image.merge('RGBA', (*f8(c).split(), Image.new('L', (S, S), 255))), emit=f8(e_), rough=.06)
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.004):
        a, m = G.shape[:2]; du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); nn = unit3(np.cross(dv, du)); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(X) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if q @ (nn.reshape(-1, 3).sum(0)) > 0 else f[:, ::-1]; sv, xv = np.tile(S, a), np.repeat(np.abs(X), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., camber=.12, twist=0., lead=1., trail=1., mirror=True, back=True, m=12, nx=5, th=.004, path=None):
        """A free feather. bend: tip towards n, side: sideways sweep, twist: one edge up like a louvre."""
        t = along(m); X = np.linspace(-1, 1, nx)
        if path is None: d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        else: C = bez(path, t); n = np.tile(V(*n), (len(t), 1))
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); n = N_.mean(0); Q = np.cross(T, N_); W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]); s.grid(G, t, X, n, pal, bone, mirror, back, th)
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=3):
        """A feather that lies on the body and only lifts at its tip. All are laid down together in lay()."""
        t = along(m); X = np.linspace(-1, 1, nx); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n); W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in X]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .016 * (1 - smooth(0, .30, t)) for x in X]); s.hugs.append((G, O, t, X, pal, bone, mirror, s.base))
    def lay(s):
        for A in {id(g[-1]): g[-1] for g in s.hugs}.values():
            H_ = [g for g in s.hugs if g[-1] is A]; P = np.concatenate([g[0].reshape(-1, 3) for g in H_]); O = np.concatenate([g[1].ravel() for g in H_]); i = 0
            for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
            GR = grads(A, P, .006); P = P + GR * O[:, None]
            for G, _, t, X, pal, bone, mir, _ in H_: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); nn = GR[i:i + k].mean(0); i += k; s.grid(g, t, X, nn, pal, bone, mir, False, 0.)
        s.hugs = []
    def loft(s, top, low, wid, pal, bone, n=26, seg=22, ridge=.30):
        """Beak half between an upper and a lower outline (y, z in head units), with a keel on top."""
        t = np.linspace(0, 1, n); A_, B_ = [catmull([(0, *q) for q in c], n) for c in (top, low)]; w = pch(np.linspace(0, 1, len(wid)), wid)(t); a = np.arange(seg) / seg * 2 * PI; c, sn = np.cos(a), np.sin(a); M_, U = (A_ + B_) / 2, (A_ - B_) / 2; vv = (c + 1) / 2 if ridge > 0 else (1 - c) / 2; wx = np.sign(sn) * np.clip(1 - vv ** (1.9 - ridge), 0, 1) ** .72 * np.clip(vv / .10, 0, 1) ** .5
        v = s.hc + s.H * (M_[:, None] + U[:, None] * c[None, :, None] + V(1, 0, 0) * (w[:, None] * wx[None])[..., None]); v = np.vstack([v.reshape(-1, 3), s.hc + s.H * M_[0], s.hc + s.H * M_[-1]]); f = [[i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j] for i in range(n - 1) for j in range(seg)] + [[i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j] for i in range(n - 1) for j in range(seg)] + [[n * seg, (k + 1) % seg, k] for k in range(seg)] + [[n * seg + 1, (n - 1) * seg + k, (n - 1) * seg + (k + 1) % seg] for k in range(seg)]
        f = np.array(f); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]; s.parts.append(((v, f, np.c_[np.r_[np.repeat(t, seg), 0, 1] * .9995 + 2 * s.T(pal), np.zeros(len(v))]), 8, bone, False))
K = Hawk('fire_03'); b = K.b; B = b.bone; K.shade = (.60, .46, .46)
def pal(n, c, smo=None, under=0., vane=30, **k): K.pal(n, c, **k); K.pals[n].update(smo=smo, under=under, vane=vane)
SOOT, INK, ASH = '#2f2624', '#1a1413', '#4c3c38'
pal('prim', [INK, '#1c1615', '#241a18'], (.56, .75), vane=46); pal('sec', [INK, '#1c1615', '#241a18'], (.62, .70), vane=34); pal('gcov', ['#120e0e', SOOT, '#2a201e'], (.74, .60), under=.35, vane=18); pal('mcov', ['#120e0e', SOOT, '#312522'], (.80, .45), under=.4, vane=14); pal('lcov', ['#161111', '#382c2a', '#4a3935'], under=.45, rim='#75594f', rimw=.12, barbs=.15)
pal('body', ['#161111', '#362b29', '#483834'], under=.5, rim='#70554c', rimw=.12, barbs=.15); pal('breast', ['#120e0e', '#2a1f1d', '#3a2420'], (.72, .55), under=.45, vane=12); pal('leg', ['#161111', '#352a28', '#4c3a35'], under=.35, rim='#6c5148', rimw=.12, barbs=.15); pal('head', ['#191312', '#3a2f2c', '#503f3a'], under=.35, rim='#7a5f55', rimw=.14)
pal('brow', ['#0f0b0b', '#2b2220', '#4a3a35'], under=.3, rim='#80655a', rimw=.16, barbs=.15); pal('tongue', ['#5a120a', '#d8451c', '#ff8a3a'], rough=.35); pal('crest', [INK, '#241a18', '#2c1c18'], (.52, .75), vane=20); pal('tail', [INK, '#1c1615', '#241a18'], (.60, .75), vane=40); pal('beak', ['#ffb13a', '#2a2020', '#120e0e'], rough=.42); K.pals['beak']['horn'] = 1; pal('claw', ['#4a3630', '#1c1514', '#0c0909'], rough=.38); pal('wood', ['#3a2a22']); K.pals['wood']['wood'] = 1; pal('flame', ['#ffd878', '#ffa92e', '#ff7418', '#e23c14', '#9c1e10'], glow=0.); K.pals['flame']['fire'] = 1; pal('tie', ['#8a3b22', '#ffd08a'])
# ================= body: long, lean, level. Chest small and deep, back flat, everything points forward
PIT = 15; c = V(0, .80, -.02); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = K.H = .90; hc = K.hc = V(0, 1.045, .615); K.S, K.L = .9, .5
N0, N1 = c + fw * .27 + up * .06, V(0, 1.005, .435); T0 = c - fw * .47 + up * .035; K.nk, K.nb, K.tail = [N0, N1], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .20); B('spine', 'hips', c); B('chest', 'spine', c + fw * .12); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.05, -.10) * H); B('jaw', 'head', hc + V(0, -.06, .06) * H); B('tail0', 'hips', T0)
b.ell('chest', c + fw * .13, [.180, .180, .235], .06, R_); b.ell('chest', c + fw * .12 - up * .085, [.120, .130, .205], .08, R_); b.ell('spine', c - fw * .12, [.148, .140, .260], .09, R_); b.cap('hips', c - fw * .26, T0, .112, .050, .09); b.chain(['neck', 'neck', 'head'], [N0 - fw * .05, N1, hc + V(0, -.02, -.06)], [.158, .118, .098], .10); TRUNK = b.arrays()
# ---- wings: u runs 0 shoulder, .26 elbow, .56 wrist, 1 tip of the hand. Raised, bent at the wrist, the hand swept back like a scythe
Ukey = [0, .26, .56, 1.]; ARM = [V(.130, .925, .150), V(.440, 1.045, .000), V(.640, 1.470, .090), V(.905, 1.560, -.085)]; ROOT = [pch(Ukey, [p[i] for p in ARM]) for i in range(3)]; root = lambda u: np.array([float(r(u)) for r in ROOT])
DK = [0, .26, .56, .68, .80, .90, 1.]; DIR = np.array([(-.10, -.93, -.36), (.02, -.93, -.37), (.22, -.86, -.45), (.40, -.66, -.62), (.58, -.34, -.72), (.68, -.02, -.72), (.72, .18, -.66)]); DF = [pch(DK, DIR[:, i]) for i in range(3)]; wdir = lambda u: unit(np.array([float(f(u)) for f in DF]))
LEN = pch([0, .20, .56, .68, .80, .90, .96, 1.], [.34, .42, .52, .66, .90, 1.14, 1.20, 1.10]); CLEN = pch([0, .56, .8, 1.], [.36, .42, .46, .38]); RAD = pch(Ukey, [.098, .068, .048, .020]); THK = pch(Ukey, [.076, .048, .032, .015]); NF = [pch(Ukey, q) for q in ((.40, .43, .52, .66), (-.20, -.25, -.22, -.12), (.88, .86, .82, .74))]; wb = lambda u: 'waR' if u < .26 else 'wbR' if u < .56 else 'wcR'
def wn(u): d = wdir(u); f = np.array([float(q(u)) for q in NF]); return unit(f - d * (f @ d))
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', ARM[0] * m_); B('wb' + s_, 'wa' + s_, ARM[1] * m_); B('wc' + s_, 'wb' + s_, ARM[2] * m_)
b.ell('chest', ARM[0] + V(-.02, -.03, .0), [.085, .110, .130], .08, rot(-15, 0, -30))
for i in range(14): a, e_ = i / 14, (i + 1) / 14; b.slab(wb((a + e_) / 2), root(a), root(e_), float(RAD(a)), float(RAD(e_)), wn((a + e_) / 2), float(THK((a + e_) / 2) / RAD((a + e_) / 2)), .06 if i < 2 else .02)
# ---- long legs, deeply bent: feathered thigh, long bare shank, a foot arched over whatever it holds
LEG = [c - fw * .03 - up * .05 + V(.105, 0, 0), V(.195, .590, .205), V(.200, .372, -.100), V(.205, .085, .060)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .108, .074, .06); b.ell('baR', lerp(LEG[0], LEG[1], .45), [.092, .160, .112], .05, align(LEG[1] - LEG[0])); b.cap('bbR', LEG[1], LEG[2], .074, .028, .04); b.ell('bbR', lerp(LEG[1], LEG[2], .28), [.066, .120, .080], .04, align(LEG[2] - LEG[1])); b.ell('bcR', LEG[2], [.034, .038, .038], .02); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .029, .0235, .02); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .0235, .031, .02)
CLAW, J3 = [], LEG[3]; b.ell('bdR', J3 + V(0, -.018, .006), V(.040, .032, .044), .018)
for a, l, r in ((-30, .150, .0205), (4, .182, .0225), (38, .145, .0205), (180, .105, .0215)):
    d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); g = lambda t, y: V(J3[0], y, J3[2]) + d * l * t; J = [g(.10, .064), g(.42, .082), g(.80, .060), g(1.02, .032)]
    for i in range(3): b.cap('bdR', J[i], J[i + 1], r * (1.10 - .10 * i), r * (1. - .10 * i), .010)
    for i in (1, 2): b.ell('bdR', J[i] + V(0, .004, 0), V(.0245, .018, .021) * (1.1 - .1 * i), .008, rot(0, a))
    b.ell('bdR', lerp(J[2], J[3], .6) - V(0, .010, 0), V(.018, .014, .020), .008, rot(0, a)); CLAW.append((J[3], d, l))
# ================= head: small, flat, all line. Shelf of a brow, deep eye
e, cc = K._e, K._c; e('head', (0, .008, -.030), (.128, .108, .185), .05); e('head', (0, .026, .075), (.092, .078, .115), .06); e('head', (.058, -.046, .015), (.072, .070, .110), .06); cc('head', (0, .008, .10), (0, .000, .165), .070, .054, .05); e('jaw', (0, -.064, .095), (.056, .032, .110), .04); cc('head', (.028, -.036, .175), (.085, -.045, .040), .030, .040, .05)
cc('head', (.030, .066, .172), (.098, .078, .070), .018, .024, .030); cc('head', (.098, .078, .070), (.122, .078, -.050), .024, .012, .035); b.cut('head', K.h(.150, .012, .155), np.array([.060, .042, .085]) * H, .016 * H)
ED, ER_ = unit(V(.80, .02, .60)), .0405 * H; EP = K.h(.020, .014, .070); _t = np.linspace(0, .3, 600); EP = EP + ED * _t[np.argmax(field(b.arrays(), EP + ED * _t[:, None]) > 0)]; EC = EP - ED * ER_ * .50; eu = unit(np.cross(V(0, 1, 0), ED)); ev = np.cross(ED, eu); GAZE = unit(ED + V(-.10, -.03, .30)); at_ = lambda x, y, z: EC + (eu * x + ev * y + ED * z) * ER_      # eye frame: x backwards, y up, z out
b.cut('head', at_(0, 0, .75), V(1.30, 1.28, 1.00) * ER_, .010 * H, np.stack([eu, ev, ED], 1))
for i in range(20): a0, a1 = i / 20 * 2 * PI, (i + 1) / 20 * 2 * PI; b.cap('head', at_(1.13 * np.cos(a0), 1.13 * np.sin(a0), .20), at_(1.13 * np.cos(a1), 1.13 * np.sin(a1), .20), .185 * ER_, .185 * ER_, .004 * H)      # the narrow ring of bare skin
BROW = catmull([at_(-2.7, -.16, .40), at_(-1.35, .42, .92), at_(-.10, .90, 1.12), at_(1.20, 1.16, .74), at_(2.5, 1.10, -.05)], 13)
for i in range(12): b.cap('head', BROW[i], BROW[i + 1], ER_ * np.interp(i, [0, 3, 7, 12], [.24, .38, .40, .22]), ER_ * np.interp(i + 1, [0, 3, 7, 12], [.24, .38, .40, .22]), .010 * H)      # hard shelf that throws its shadow over the eye
h = K.h; K.nz = .35; K.freeze(); FULL = K.base
K.loft([(.054, .115), (.060, .180), (.057, .230), (.044, .280), (.012, .322), (-.046, .342), (-.114, .328)], [(-.042, .115), (-.046, .180), (-.046, .232), (-.045, .264), (-.058, .290), (-.084, .309), (-.118, .325)], [.040, .046, .038, .029, .020, .011, .0012], 'beak', 'head', ridge=.30, seg=22)
K.loft([(-.038, .105), (-.042, .175), (-.043, .224), (-.047, .258), (-.058, .282)], [(-.070, .105), (-.074, .175), (-.073, .224), (-.068, .258), (-.063, .284)], [.026, .040, .032, .019, .002], 'beak', 'jaw', n=16, seg=14, ridge=-.30); K.hard2([h(0, -.054, .105), h(0, -.049, .175), h(0, -.047, .222), h(0, -.052, .247)], np.array([.018, .019, .013, .003]) * H, 'tongue', 'jaw', False, flat=.42, n=16, seg=10)
# ================= feathers of the head: flat black hackles, and the strap of the goggles: singed plumes that stream back from behind the eye
def side(y, z): return K.hit(h(0, y, z), V(1, 0, 0), .4)
def eyef(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]] - EC; return A @ eu / ER_, A @ ev / ER_, A @ ED / ER_
GAPE = lambda z: np.interp(z, [.06, .10, .16, .22], [-.058, -.050, -.044, -.043])                 # height of the corner of the mouth
for r_ in range(17):                                             # small hard feathers from the beak to the nape
    q = r_ / 16; z = lerp(.188, -.160, q)
    for j in range(17):
        a = lerp(.215, .20, q) * (j + .5 * (r_ % 2))
        if a > PI + .02: continue
        p, n = K.hit(h(0, -.006, z), V(np.sin(a), np.cos(a), 0), .3); u = K.hp(p[None])[0]; X, Y, Z_ = [t[0] for t in eyef(p[None])]; mid = np.sin(a) < .03
        if (np.hypot(X, Y) < 1.42 and Z_ > -1) or (z > .075 and abs(u[1] - GAPE(z)) < .0085) or (z > .13 and u[1] < GAPE(z)): continue
        d_ = unit(V(n[0] * .25, -.06 * np.sin(a), -1) - n * np.dot(V(n[0] * .25, -.06 * np.sin(a), -1), n)); L_ = lerp(.046, .140, q) * H; ok = [k for k in (1., .8, .6, .45) if min(np.hypot(*[t[0] for t in eyef((p + d_ * L_ * k * f)[None])][:2]) for f in (.5, .8, 1.)) > 1.40 or abs(eyef(p[None])[2][0]) > 2.2]
        if not ok or (-3.2 < X < -.6 and Y < -.7 and u[1] > GAPE(z)): continue
        p[0] *= not mid; lo = u[1] < GAPE(z) and z > .03; K.hug(p, d_, n, L_ * ok[0], lerp(.0120, .0265, q) * H, 'breast' if a > 2.5 and q > .55 else 'head', 'jaw' if lo else 'head', 'lance', lerp(.0100, .0030, min(1, q * 2.2)), .007 + .009 * q, .30, mirror=not mid, m=6)
for an_ in np.radians(np.arange(-118, 66, 14.)):                 # ear coverts: fan out from under the eye ring
    o = at_(1.36 * np.cos(an_), 1.36 * np.sin(an_), 2.2); p, n = K.hit(o - ED * .16 * H, ED, .3); K.hug(p, eu * (1.2 + np.cos(an_)) + ev * np.sin(an_) * .8, n, .072 * H, .0150 * H, 'head', 'head', 'lance', .004, .010, .30, m=6)
for r_, z in enumerate((.222, .208, .194, .180)):                # forehead: short bristles from the root of the beak up to the brow
    for a in np.radians((0, 17, 34, 51, 68)) + np.radians(8.5) * (r_ % 2): p, n = K.hit(h(0, .010, z), V(np.sin(a), np.cos(a), 0), .3); tip = p + unit(V(.10 * np.sin(a), .25, -1)) * .046 * H; X, Y, Z_ = [t[0] for t in eyef(tip[None])]; near = X > -2.4 and Y < 1.25; K.hug(p, V(.10 * np.sin(a), .25, -1), n, (.020 if near else .046) * H, .0105 * H, 'head', 'head', 'lance', .0090, .006, .32, mirror=a > .02, m=6)
for r_, z in enumerate((.196, .180, .164, .148)):                # lores: bristles between beak and eye
    for y in np.arange(-.024, .050, .0165) + .008 * (r_ % 2):
        p, n = K.hit(h(0, y, z), V(1, 0, 0), .4); X, Y, Z_ = [t[0] for t in eyef(p[None])]; l_ = min(.044 * H, (np.hypot(X, Y) - 1.52) * ER_)
        if l_ > .014 * H and Z_ > -2.5: K.hug(p, V(.35, .16 + 3 * y, -1), n, l_, .0090 * H, 'head', 'head', 'lance', .0100, .006, .34, m=6)
for i in range(13): t = i / 12; p = BROW[0] + 0; k = t * 11.5; p = lerp(BROW[int(k)], BROW[int(k) + 1], k % 1); T_ = unit(BROW[min(12, int(k) + 1)] - BROW[int(k)]); r0 = ER_ * float(np.interp(k, [0, 3, 7, 12], [.24, .38, .40, .22])); K.quill(p + (ED * .45 + ev * .55) * r0, T_ + ev * .10 + ED * .12, unit(ED * .5 + ev), lerp(.052, .105, t) * H, lerp(.0105, .0170, t) * H, 'brow', 'head', 'lance', bend=.05, camber=.5, m=8, nx=3); K.quill(p + (ED * .92 - ev * .12) * r0, T_ + ED * .06, ED, lerp(.045, .085, t) * H, lerp(.0095, .0150, t) * H, 'brow', 'head', 'lance', bend=.04, camber=.5, m=8, nx=3)
for (y, z, L_, dy, w, dx) in ((.078, -.075, .30, .20, .026, .22), (.050, -.090, .40, .06, .030, .30), (.018, -.095, .34, -.08, .028, .34), (-.012, -.085, .26, -.24, .024, .36)): p, n = side(y, z); K.quill(p - n * .012, (dx, dy, -1.), n + V(0, .5, 0), L_ * H, w * H, 'crest', 'head', 'crest', bend=.10, side=-.05, camber=.40, m=11, nx=3)
for i, (z, L_, dy) in enumerate(((-.090, .22, .10), (-.130, .28, .02), (-.165, .26, -.12))): p, n = K.hit(h(0, 0, z), V(0, 1, 0), .3); K.quill(p * V(0, 1, 1) - V(0, .010, 0), (0, dy, -1), (0, 1, 0), L_ * H, .026 * H, 'crest', 'head', 'crest', bend=.08, camber=.4, mirror=False, m=10, nx=3)
nl = K.nline = catmull([N0 - fw * .04, N1, hc + V(0, 0, -.03)], 60)
for i, t in enumerate(np.linspace(.90, .10, 9)):
    for j in range(12):
        a = PI * (j + .5 * (i % 2)) / 11
        if a > PI + .01 or (t > .80 and a < 1.5): continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; lo = a > 1.9; K.hug(p, -T + V(0, -.12, 0), n, lerp(.190, .130, t), lerp(.036, .025, t), 'breast' if lo and t < .75 else 'head', 'head' if t > .74 else 'neck', 'lance', .003, .014, .26, side=.08 * np.cos(a), mirror=not mid, m=7)
# ================= body feathers in even rows, throat to tail; the breast glows at every edge
K.base = TRUNK; bl = K.bline = np.array([lerp(c + fw * .36, T0, t) for t in np.linspace(0, 1, 60)]); ROWS = 13
for i in range(ROWS):
    t = .04 + .88 * i / (ROWS - 1); r = float(np.interp(t, [0, .3, .7, 1], [.18, .19, .15, .07])); k = max(4, int(PI * r / .058 + .5)); L_ = lerp(.150, .130, t)
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        o = bl[int(t * 59)]; mid = np.sin(a) < .03; p, n = K.hit(o, up * np.cos(a) + V(np.sin(a), 0, 0), .5); p[0] *= not mid; K.hug(p, -fw + V(0, -.08, 0), n, L_, .040, 'breast' if a > 1.7 and t < .62 else 'body', 'chest' if t < .36 else 'spine' if t < .64 else 'hips', 'cov', .004 + .002 * (j % 2), .014, .16, mirror=not mid)
K.base = FULL
# ================= wing feathers, all drawn in one wing map (u along the arm, s away from the front edge)
def air(s_, u): r, k = float(RAD(u)), float(THK(u)); return k * np.where(s_ < 0, np.sqrt(np.clip(1 - (s_ / r) ** 2, 0, 1)), 1 / (1 + (np.maximum(s_, 0) / .08) ** 2))
def cover(count, s0, l, w, layer, name, lift=.006, u0=.0, u1=.985, m=7, shift=0., prof='cov'):
    for i in range(count):
        u = lerp(u0, u1, (i + shift) / (count - 1 + shift)); d, n = wdir(u), wn(u); t = along(m); X = np.linspace(-1, 1, 3); q = np.cross(d, n); L_ = float(l(u)); a0 = float(s0(u)); W = PROF[prof](t) * w
        for sg in (1, -1):
            s_ = a0 + L_ * t; C = root(u) + d * s_[:, None]; o = air(s_, u) + .0075 * layer * smooth(-1.05, -.2, s_ / float(RAD(u))) + lift * t ** 1.5 - .012 * (1 - smooth(0, .3, t)) * (layer < 5); G = np.stack([C + q * (W * x)[:, None] + n * (sg * (o + .10 * W * (1 - x * x)))[:, None] for x in X])
            if u < .36:
                for _ in range(3): G = G + n * sg * np.clip((o - air(s_, u))[None] - field(FULL, G.reshape(-1, 3)).reshape(G.shape[:2]), 0, .10)[..., None]
            K.grid(G, t, X, n * sg, name, wb(u), True, False, 0.)
NP, NS = 10, 12
for i in range(NP): t = i / (NP - 1); u = .575 + .42 * t; K.quill(root(u) - wn(u) * .002 * i, wdir(u), wn(u), float(LEN(u)), .070 - .012 * t, 'prim', 'wcR', 'prim', bend=-.10, side=-.10, camber=.16, twist=.12, lead=.74, trail=1.10, m=13)
for i in range(NS): t = i / NS; u = .02 + .55 * t; K.quill(root(u), wdir(u), wn(u), float(LEN(u)), .072, 'sec', wb(u), 'sec', bend=-.08, side=-.04, camber=.16, twist=.12, m=10)
cover(22, lambda u: .01, lambda u: .62 * CLEN(u), .056, 1, 'gcov'); cover(24, lambda u: -.01, lambda u: .42 * CLEN(u), .050, 2, 'mcov', shift=.5); cover(26, lambda u: -.4 * RAD(u), lambda u: .25 * CLEN(u) + .3 * RAD(u), .043, 3, 'lcov'); cover(28, lambda u: -1. * RAD(u), lambda u: .10 * CLEN(u) + .75 * RAD(u), .037, 4, 'lcov', shift=.5, lift=.004)
# ================= forked tail: the outer feathers are the longest and turn out like the horns of a flame
td = unit(V(0, .02, -1)); tn = unit(V(0, 1, .02)); tx = V(1, 0, 0)
for i, (a, L_) in enumerate(((2, .50), (7, .54), (12, .61), (17, .71), (22, .84), (27, 1.0))): a_ = np.radians(a); K.quill(T0 + td * -.05 + tx * (.006 + .008 * i) - tn * .004 * i, td * np.cos(a_) + tx * np.sin(a_), tn, L_, .066, 'tail', 'tail0', 'tail' if i < 4 else 'prim', bend=.06 + .012 * i, side=-.04 - .022 * i, camber=.12, twist=-.08, m=12)
for r, (L_, w) in enumerate(((.30, .052), (.20, .046))):
    for sg in (1, -1):
        for i in range(5): a = (i + .5 * (r % 2)) * 7.5; a_ = np.radians(a); mid = a == 0; K.quill(T0 - td * .06 + tx * .010 * i + tn * sg * (.016 + .010 * r), td * np.cos(a_) + tx * np.sin(a_), tn * sg, L_, w, 'gcov' if r == 0 else 'body', 'tail0', 'cov', bend=-.03, mirror=not mid, m=7, back=False, nx=3)
# ---- shoulder: small feathers carry the body over into the wing
for sg in (1, -1):
    for i, s_ in enumerate((-.45, -.15, .15, .45, .75)):
        for v in (-.07, -.02, .03, .08, .13): o = root(0) + (root(.2) - root(0)) * s_ + wdir(.05) * (v + .025 * (i % 2)); p, n = K.hit(o, wn(.05) * sg, .45); K.hug(p, wdir(.06) + V(.15, 0, 0), n, .105, .036, 'lcov', 'chest' if s_ < .1 else 'waR', 'cov', .008, .010, .16)
# ---- trousers: long lances that end in a fringe over the shank
for A_, B_, bn, rows, k, L_, w, bk in ((LEG[0], LEG[1], 'baR', (.14, .28, .42, .56, .70, .84, .98), 14, .130, .024, -.25), (LEG[1], LEG[2], 'bbR', (.06, .18, .30, .42, .54, .66), 13, .125, .0195, -.55)):
    for i, t in enumerate(rows):
        for j in range(k): a = 2 * PI * (j + .5 * (i % 2)) / k; o = lerp(A_, B_, t); p, n = K.hit(o, V(np.cos(a), .05, np.sin(a)), .35); K.hug(p, (.02, -1, bk), n, L_ * (1 + .30 * max(0, -np.sin(a))), w, 'leg', bn, 'lance', .003 + .002 * (j % 2), .011, .24, m=6)
K.lay()
for p, d, l in CLAW: k = .085 if l > .12 else .080; K.hard2([p - d * .016 + V(0, .006, 0), p + d * k * .30 + V(0, .010, 0), p + d * k * .70 - V(0, .006, 0), p + d * k * .86 - V(0, .031, 0)], [.0185, .0175, .0105, .0009], 'claw', 'bdR', n=13, seg=10, up=(0, 1, 0))
# ================= HIS RING: a branch bent into a hoop, pinned under the right foot; its two ends cross and burn
YA, LEAN, RH = np.radians(24), np.radians(56), .335; th = V(np.cos(YA), 0, -np.sin(YA)); uh = V(np.sin(YA) * np.cos(LEAN), np.sin(LEAN), np.cos(YA) * np.cos(LEAN)); nh = np.cross(th, uh); PIN = V(J3[0], .036, J3[2]) + V(np.sin(YA * .3), 0, np.cos(YA * .3)) * .088; HM = PIN + uh * RH; hoop = lambda a, r=RH: HM + (th * np.sin(np.radians(a)) - uh * np.cos(np.radians(a))) * r        # 0 = under the foot, 90 = camera side
rw = np.random.default_rng(4); JOIN = 118.
def branch(a0, a1, r0, r1, off0, off1, n=60, seed=0.):
    """One end of the branch to the other: knots, small kinks, never a perfect circle except where the foot holds it."""
    q = np.linspace(0, 1, n); an = lerp(a0, a1, q); wob = .012 * np.sin(q * 19 + seed) + .008 * np.sin(q * 41 + seed * 2); hold = smooth(0, 40, np.abs((an + 180) % 360 - 180)); R1 = RH + wob * hold + lerp(off0, off1, smooth(.80, 1, q)) + off0 * smooth(.2, 0, q); C = np.array([hoop(a, r) for a, r in zip(an, R1)]) + nh * (.010 * np.sin(q * 27 + seed) * hold)[:, None]; kn = 1 + .16 * np.exp(-((q * 9 + .3) % 1 - .5) ** 2 / .010) + .05 * np.sin(q * 60); rad = np.interp(q, [0, .5, 1], [r0, (r0 + r1) / 2, r1]) * kn; return C, rad
C_, rad = branch(JOIN - 14, JOIN - 360 + 16, .0300, .0205, .024, -.032); C_ = C_ + nh * (.022 * smooth(.92, 1., np.linspace(0, 1, 60)) - .012 * smooth(.08, 0, np.linspace(0, 1, 60)))[:, None]; K.hard2(C_, rad, 'wood', 'bdR', False, n=120, seg=10, up=tuple(nh))
for q, L_, tw in ((.17, .10, 1), (.36, .13, -1), (.55, .085, 1), (.70, .12, -1), (.84, .07, 1)): i = int(q * 59); T = unit(C_[min(59, i + 1)] - C_[i - 1]); o = unit(C_[i] - HM); d = unit(T * .8 + o * .75 + nh * .3 * tw); K.hard2([C_[i], C_[i] + d * L_ * .5 + o * .006, C_[i] + d * L_ + T * L_ * .15], [.0110, .0080, .0022], 'wood', 'bdR', False, n=14, seg=7)      # broken side twigs
def tongue(p, d, L_, w, bend, bone='bdR', m=15):
    """One tongue of fire: a leaf-shaped body with a sharp edge that sways and ends in a hair-thin tip."""
    d, bend = unit(V(*d)), V(*bend); t = np.linspace(0, 1, m); C = np.asarray(p, float) + d * (t * L_)[:, None] + bend * (L_ * (t ** 2 * .8 + .16 * np.sin(t * 6.0)))[:, None]; T = unit3(np.gradient(C, axis=0)); n = unit3(nh - T * (T @ nh)[:, None]); q = np.cross(T, n); W = np.interp(t, [0, .08, .22, .42, .66, .86, 1], [.50, .84, 1., .80, .42, .15, .01]) * w; v = np.stack([C + q * W[:, None], C + n * (W * .50)[:, None], C - q * W[:, None], C - n * (W * .50)[:, None]], 1).reshape(-1, 3); f = [x for i in range(m - 1) for j in range(4) for x in ([i * 4 + j, (i + 1) * 4 + j, i * 4 + (j + 1) % 4], [i * 4 + (j + 1) % 4, (i + 1) * 4 + j, (i + 1) * 4 + (j + 1) % 4])]; f = np.array(f); g = v[f]; a = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); f = f if (a * (g.mean(1) - C[f[:, 0] // 4])).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(t, 4) * .9995 + 2 * K.T('flame'), np.tile([1., 0., 1., 0.], m)]), 8, bone, False))
UPW = unit(V(.22, 1., -.42)); J_ = hoop(JOIN)
for a, L_, w, s_, k in ((JOIN + 1, .56, .066, .30, .10), (JOIN - 7, .38, .056, -.34, .26), (JOIN + 9, .41, .054, .52, .02), (JOIN - 3, .27, .050, -.62, .30), (JOIN + 16, .25, .040, -.20, .34), (JOIN - 16, .22, .036, .42, .20), (JOIN + 26, .15, .028, .40, .30), (JOIN - 26, .12, .023, -.30, .30), (JOIN + 39, .10, .018, -.35, .40), (JOIN - 39, .07, .014, .30, .30)): p = hoop(a); tongue(p - UPW * .020, UPW + unit(p - HM) * k, L_, w, V(.02, .02, -.20) + th * s_, m=19)
# one soot-black feather, tied on below the fire
TA = -84.; tp = hoop(TA); tt = unit(hoop(TA + 3) - hoop(TA - 3)); to = unit(tp - HM)
for i in range(4): c_ = tp + tt * (i - 1.5) * .0125; a_ = np.linspace(0, 6.6, 12); K.hard2([c_ + (to * np.cos(q) + nh * np.sin(q)) * .0325 for q in a_], [.0062] * 12, 'tie', 'bdR', False, n=26, seg=6)
hang = unit(V(.06, -1, .10) + to * .16); K.hard2([tp + to * .030, tp + to * .036 + hang * .030, tp + to * .036 + hang * .060], [.005, .005, .006], 'tie', 'bdR', False, n=8, seg=6); K.quill(tp + to * .036 + hang * .045, hang, nh, .200, .031, 'crest', 'bdR', 'cov', bend=.10, side=.10, camber=.25, mirror=False, m=14)
# ================= colours of the added parts
def woodpaint(P, t):
    """Bark that has begun to burn: long fissures, and embers that eat outwards from the crossing."""
    u = (P - HM); an = np.degrees(np.arctan2(u @ th, -(u @ uh))) % 360; d = np.abs((an - JOIN + 180) % 360 - 180); Q = np.stack([an / 360 * 9., (np.linalg.norm(u, axis=1)) * 60, (u @ nh) * 60], 1); n1 = noise3(Q, 1., 4) - .5; fi = np.abs(noise3(Q * V(1, 2.2, 2.2), .8, 3) - .5); c = mix(X_('#2a1d17'), X_('#6a4a35'), smooth(-.12, .22, n1)); c = c * (1 - .65 * smooth(.05, .0, fi))[:, None]; q = smooth(112, 0, d) + .55 * n1; hot = smooth(.50, .95, q); c = mix(c, X_('#120d0c'), smooth(.12, .45, q) * .85); em = ramp(['#5a130a', '#c2330c', '#f2701c', '#ffae48'], np.clip(hot + smooth(.06, 0, fi) * .35, 0, 1)); a = np.clip(smooth(.10, .55, hot) + smooth(.045, .0, fi) * smooth(.22, .55, q), 0, 1); return mix(c, em, a), -.004 * smooth(.05, 0, fi) + .002 * n1, np.full(len(P), .8), em * (a * .55)[:, None]
def firepaint(t, x, P):
    """Fire: a hot yellow heart low in the tongue, orange body, deep red skin that thins out to the tip."""
    q = np.clip(t * 1.05 + .42 * x ** 1.5 * smooth(0, .35, t) + .18 * (noise3(P, 14., 3) - .5), 0, 1); c = ramp(['#ffc23c', '#ff9a1a', '#fb6a0c', '#d6340a', '#7c1508'], q); return c, np.zeros(len(t)), np.full(len(t), .9), c * (.62 - .22 * q)[:, None]
def hornpaint(P, N):
    q = K.hp(P); y, z = q[:, 1], q[:, 2]; up_ = y > -.044 - .10 * np.maximum(z - .22, 0); cz = z - .247 + .22 * (y - .01); ce = smooth(.004, -.004, cz) * up_; c = ramp(['#3a2a26', '#241a19', '#120d0d', '#1c1514'], np.clip((z - .24) / .09, 0, 1)); c = c * (1 + .14 * np.sin(z * 260 + y * 90))[:, None]; c = mix(c, ramp(['#ffc85a', '#ff9a2a', '#e06618'], np.clip((z - .185) / .065, 0, 1)), ce); c = c * (1 - .5 * np.exp(-(cz / .0045) ** 2) * up_)[:, None]; nst = smooth(1.15, .8, np.hypot((z - .224 + .35 * (y - .022)) / .0070, (y - .022) / .0145)) * (np.abs(q[:, 0]) > .006); c = mix(c, X_('#200c06'), nst); tm = np.exp(-((y + .046 + .30 * np.maximum(z - .262, 0)) / .0050) ** 2) * up_ * (z < .30); c = mix(c, X_('#ff9a34'), tm * smooth(.300, .255, z) * .55); ins = np.where(up_, smooth(-.45, -.8, N[:, 1]) * (y < -.030) * (z < .285), smooth(.45, .8, N[:, 1]) * (y > -.062)); c = mix(c, mix(X_('#5a120a'), X_('#d8451c'), smooth(.26, .14, z)), ins); return c, .0010 * ce, np.full(len(P), .36), c * (.04 * ce + .25 * ins)[:, None]
def paint(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .74); n1, n2 = noise3(P, 9., 3) - .5, noise3(P, 44., 3) - .5; c = mix(X_('#1a1413'), X_('#352927'), smooth(-.1, .3, N[:, 1] * .4 + n1)) * (1 + .3 * n2)[:, None]
    # the eye ring: narrow, bare, glowing like the rim of a coal; dark where it touches the ball. The corner of the mouth is the same skin
    hd = np.linalg.norm(P - hc, axis=1) < .27 * H; X, Y, Z = eyef(P); rr = np.hypot(X, Y); f_ = hd * (Z > -.75); rg = smooth(1.42, 1.30, rr + .10 * n1) * smooth(.93, 1.02, rr) * f_ * smooth(.02, -.16, Y - np.interp(X, [-2.7, -1.35, -.1, 1.2, 2.5], [-.16, .42, .90, 1.16, 1.10])); g = ramp(['#3a0d07', '#b3340d', '#ff8a22', '#d2480d'], np.clip((rr - .98) / .40 + .35 * n2, 0, 1)); c = mix(c, X_('#0d0706'), smooth(1.75, 1.35, rr) * f_ * .7); c = mix(c, g, rg); em = g * (rg * .34)[:, None]; c = mix(c, X_('#0b0504'), smooth(1.02, .92, rr) * f_)
    z_ = q[:, 2]; gp = smooth(.0078, .0052, np.abs(q[:, 1] - GAPE(z_)) / np.interp(z_, [.055, .10, .2], [.10, .70, 1.])) * smooth(.055, .075, z_) * hd * (np.abs(q[:, 0]) > .012); gc = mix(X_('#b8420c'), X_('#f08a24'), smooth(.07, .20, z_)); gl_ = np.exp(-((q[:, 1] - GAPE(z_)) / .0022) ** 2); c = mix(c, gc * (1 - .7 * gl_)[:, None], gp); em = em + gc * (.06 * gp)[:, None]; ro = lerp(ro, .5, np.clip(rg + gp, 0, 1))
    # feet: ember-orange shanks with horny plates, toes burnt black
    lg = smooth(.405, .385, A[:, 1]) * (np.abs(A[:, 2] - .02) < .35) * (A[:, 0] > .1); j = LEG[3]; low = A[:, 1] < .10; dt = np.hypot(A[:, 0] - j[0], A[:, 2] - j[2]); v = np.where(low, dt, A[:, 1]) / .0175; sc = smooth(.72, .97, np.abs((v % 1) - .5) * 2) * np.where(low, smooth(.10, .55, N[:, 1]) * (dt > .035), smooth(-.2, .4, N[:, 2])); s = mix(X_('#e8762a'), X_('#a63a18'), smooth(.2, -.6, N[:, 1] + n1)); burnt = smooth(.17, .04, A[:, 1] + .10 * n1); s = mix(s, X_('#2a1c1a'), burnt * .92); s = s * (1 - .55 * sc)[:, None] * (1 + .3 * n2)[:, None]; c = mix(c, s, lg); hm = hm - .0016 * sc * lg; ro = lerp(ro, .55, lg)
    return c, hm, ro, em
K.coat('#241d1c', '#241d1c', '#241d1c')
# ================= pose: he has just touched down. Right foot ahead on the burning branch, weight between the feet, wings still up, the far one more open for balance
def leg(sd, dz, dx=0.):
    """Moves a foot along the ground and keeps its sole flat."""
    J = [p * V(sd, 1, 1) for p in LEG]; rx = lambda a: rot(np.degrees(a)); rz = lambda a: rot(0, 0, np.degrees(a))
    def go(q): R1 = rz(q[3]) @ rx(q[0]); R2 = rx(q[1]) @ R1; R3 = rx(q[2]) @ R2; e1 = J[0] + R1 @ (J[1] - J[0]); e2 = e1 + R2 @ (J[2] - J[1]); return e2 + R3 @ (J[3] - J[2]), R3
    tg = J[3] + V(dx, 0, dz); q = least_squares(lambda q: np.r_[(go(q)[0] - tg) * 30, q * V(.5, .3, .6, .6)], np.zeros(4)).x; Q = go(q)[1].T; n_ = 'R' if sd > 0 else 'L'; K.pose.update({'ba' + n_: [q[0], 0, q[3]], 'bb' + n_: [q[1], 0, 0], 'bc' + n_: [q[2], 0, 0], 'bd' + n_: [float(np.arctan2(Q[2, 1], Q[2, 2])), float(-np.arcsin(Q[2, 0])), float(np.arctan2(Q[1, 0], Q[0, 0]))]})
K.dec = [dict(o=EC, d=ED, u=eu, v=ev, z=ER_ * 1.2, shape=np.array([(np.cos(a), np.sin(a)) for a in np.linspace(0, 2 * PI, 24, endpoint=False)]), paint=None, bone='head')]; K.pose = dict(neck=[.0, .06, 0], head=[.03, .02, .05], jaw=[.11, 0, 0]); leg(1, .13, -.02); leg(-1, -.11, .06); K.pose.update(waL=[0, .30, -.16], wbL=[0, .20, -.06], wcL=[0, .24, -.06], waR=[0, .08, .20], wcR=[0, .05, .06], tail0=[.26, -.44, -.62])
K.alive = .06; K.save(tris=40000)
