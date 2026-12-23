"""FIRE 3. BRANDAVAR, the Fire Carrier.
ONE IDEA: the bushfire itself, that took the shape of a black kite the night it decided to save the villages. Half of him is ash, half of him still burns.
Its story in its body: he flew low before the great fire with a burning stick and burned a strip, so that the big flames had nothing to eat. The strip runs down his breast as an open line of fire; the stick has grown together with his leg, burns at the end he carries and is green again at the other: grass comes back first where it burned.
Impossible body: the wing is living flame. Black ash feathers lie before it and behind it; they are eaten away at the edges, glow there, and go up as sparks. The tail is a long fork of fire.
Animal family: bird of prey: hooked beak, brow, talons, scythe wings.
EYE: round and sunk deep, a coal: black heart, a crown of small flames round it, a dark crust.
HIS RING: the twig bent into a hoop under his foot; where its two ends cross, it burns; one soot-black feather is tied below.
MOTIF: the scythe / the blade that burns at its tip. COLOUR: blue-black ash; fire from pale gold through orange and crimson to a violet smoke edge; the one bright accent is the fresh green of the shoots.
Power: the burning wing tips, a dozen feather ends tear loose and fly out in a wide fan with fire streaming behind them, the grass under him catches in a line, Tipfeather Fan.
Feather tools (quill, hug, lay, loft) follow the ones written for sky_01."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from eyes import alive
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
        if p.get('scorch'): return scorchpaint(t, P)
        if p.get('fire'): return firepaint(t, x, P)
        if p.get('leaf'):
            vn = np.maximum(smooth(.16, .04, x), smooth(.80, .97, np.abs((((t - x * .30) * 6) % 1) - .5) * 2) * .8) * smooth(1., .8, t); c = ramp(['#0f4a26', '#1f8a35', '#55c83c', '#b4f060'], np.clip(.15 + .75 * t + .30 * x, 0, 1)); c = mix(c, X_('#d8ff8a'), vn * .75); return c, .001 * vn, np.full(len(t), .5), c * (.05 + .22 * vn)[:, None]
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
        lick = lambda f, o: np.abs(((an / (2 * PI) * f + o) % 1) - .5) * 2; cr = .40 + .30 * lick(9, .1) ** 1.5 + .09 * lick(17, .4) ** 2; z = np.clip((q - .36) / np.maximum(cr - .36, .05), 0, 1.6); I = ramp(['#fff3c0', '#ffd257', '#ff9a1e', '#f2500f', '#a81f14', '#4a1016'], np.clip(z / 1.6, 0, 1).ravel()).reshape(S, S, 3) * (.80 + .40 * fib)[..., None]; crust = np.abs(spk - .5); I = mix(I, X_('#ff7a1c'), smooth(.05, .01, crust) * smooth(.62, .72, q) * .8); I = I * (1 - .45 * smooth(.20, .85, y))[..., None]; I = mix(I, X_('#170609'), smooth(.84, .93, q)); pu = smooth(.375, .350, q); c = mix(I, X_('#050204'), pu); e_ = I * (.60 * (1 - pu) * smooth(.90, .55, q))[..., None]
        c, e_ = alive(c, e_, x, y, iris=(0, 0, .90), pupil=(.41, .41), top=.60, calm=.5, glow=.62); f8 = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); n = len(r)
        return dict(name='eye', v=np.vstack([r * ER_ + EC, (r * ER_ + EC) * V(-1, 1, 1)]), n=np.vstack([r, r * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + n]), w=one(2 * n, 'head'), color=Image.merge('RGBA', (*f8(c).split(), Image.new('L', (S, S), 255))), emit=f8(e_), rough=.55)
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
SOOT, INK, ASH = '#2a2830', '#16151b', '#4a4752'
pal('prim', [INK, '#1a1920', '#22202a'], (.56, .75), vane=46); pal('sec', [INK, '#1a1920', '#22202a'], (.62, .70), vane=34); pal('gcov', ['#0f0e13', SOOT, '#2b2933'], (.74, .60), under=.35, vane=18); pal('mcov', ['#0f0e13', SOOT, '#33303c'], (.80, .45), under=.4, vane=14); pal('lcov', ['#141319', '#353240', '#4a4657'], under=.45, rim='#777088', rimw=.12, barbs=.15)
pal('body', ['#141319', '#34313d', '#484454'], under=.5, rim='#716b82', rimw=.12, barbs=.15); pal('breast', ['#0f0e13', '#28252e', '#3a2630'], (.36, .80), under=.30, vane=12); pal('ember', ['#0f0e13', '#28252e', '#33303c'], (.82, .40), under=.45, vane=12); pal('leg', ['#141319', '#33303b', '#494555'], under=.35, rim='#6d677c', rimw=.12, barbs=.15); pal('head', ['#17161c', '#383543', '#4e4a5b'], under=.35, rim='#7f7890', rimw=.14)
pal('brow', ['#0d0c11', '#2a2832', '#494555'], under=.3, rim='#857e97', rimw=.16, barbs=.15); pal('tongue', ['#5a120a', '#d8451c', '#ff8a3a'], rough=.35); pal('crest', [INK, '#22202a', '#2c1c18'], (.52, .75), vane=20); pal('tail', [INK, '#1a1920', '#22202a'], (.60, .75), vane=40); pal('beak', ['#ffb13a', '#2a2020', '#0f0e13'], rough=.42); K.pals['beak']['horn'] = 1; pal('claw', ['#4a3630', '#1c1514', '#0c0909'], rough=.38); pal('wood', ['#3a2a22']); K.pals['wood']['wood'] = 1; pal('flame', ['#ffd878', '#ffa92e', '#ff7418', '#e23c14', '#9c1e10'], glow=0.); K.pals['flame']['fire'] = 1; pal('tie', ['#8a3b22', '#ffd08a']); pal('leaf', ['#1f6a2c']); K.pals['leaf']['leaf'] = 1; pal('vine', ['#3a2a22', '#4f7a34', '#8fdc4e'], glow=.08); K.pal('spark', ['#ffd070', '#ff9a2a', '#ff5a14'], glow=.8)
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
ED, ER_ = unit(V(.80, .02, .60)), .0455 * H; EP = K.h(.020, .014, .070); _t = np.linspace(0, .3, 600); EP = EP + ED * _t[np.argmax(field(b.arrays(), EP + ED * _t[:, None]) > 0)]; EC = EP - ED * ER_ * .50; eu = unit(np.cross(V(0, 1, 0), ED)); ev = np.cross(ED, eu); GAZE = unit(ED + V(-.10, -.03, .30)); at_ = lambda x, y, z: EC + (eu * x + ev * y + ED * z) * ER_      # eye frame: x backwards, y up, z out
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
        p[0] *= not mid; lo = u[1] < GAPE(z) and z > .03; K.hug(p, d_, n, L_ * ok[0], lerp(.0120, .0265, q) * H, 'ember' if a > 2.5 and q > .55 else 'head', 'jaw' if lo else 'head', 'lance', lerp(.0100, .0030, min(1, q * 2.2)), .007 + .009 * q, .30, mirror=not mid, m=6)
for an_ in np.radians(np.arange(-118, 66, 14.)):                 # ear coverts: fan out from under the eye ring
    o = at_(1.36 * np.cos(an_), 1.36 * np.sin(an_), 2.2); p, n = K.hit(o - ED * .16 * H, ED, .3); K.hug(p, eu * (1.2 + np.cos(an_)) + ev * np.sin(an_) * .8, n, .072 * H, .0150 * H, 'head', 'head', 'lance', .004, .010, .30, m=6)
for r_, z in enumerate((.222, .208, .194, .180)):                # forehead: short bristles from the root of the beak up to the brow
    for a in np.radians((0, 17, 34, 51, 68)) + np.radians(8.5) * (r_ % 2): p, n = K.hit(h(0, .010, z), V(np.sin(a), np.cos(a), 0), .3); tip = p + unit(V(.10 * np.sin(a), .25, -1)) * .046 * H; X, Y, Z_ = [t[0] for t in eyef(tip[None])]; near = X > -2.4 and Y < 1.25; K.hug(p, V(.10 * np.sin(a), .25, -1), n, (.020 if near else .046) * H, .0105 * H, 'head', 'head', 'lance', .0090, .006, .32, mirror=a > .02, m=6)
for r_, z in enumerate((.196, .180, .164, .148)):                # lores: bristles between beak and eye
    for y in np.arange(-.024, .050, .0165) + .008 * (r_ % 2):
        p, n = K.hit(h(0, y, z), V(1, 0, 0), .4); X, Y, Z_ = [t[0] for t in eyef(p[None])]; l_ = min(.044 * H, (np.hypot(X, Y) - 1.52) * ER_)
        if l_ > .014 * H and Z_ > -2.5: K.hug(p, V(.35, .16 + 3 * y, -1), n, l_, .0090 * H, 'head', 'head', 'lance', .0100, .006, .34, m=6)
for i in range(13): t = i / 12; p = BROW[0] + 0; k = t * 11.5; p = lerp(BROW[int(k)], BROW[int(k) + 1], k % 1); T_ = unit(BROW[min(12, int(k) + 1)] - BROW[int(k)]); r0 = ER_ * float(np.interp(k, [0, 3, 7, 12], [.24, .38, .40, .22])); K.quill(p + (ED * .45 + ev * .55) * r0, T_ + ev * .10 + ED * .12, unit(ED * .5 + ev), lerp(.052, .105, t) * H, lerp(.0105, .0170, t) * H, 'brow', 'head', 'lance', bend=.05, camber=.5, m=8, nx=3); K.quill(p + (ED * .92 - ev * .12) * r0, T_ + ED * .06, ED, lerp(.045, .085, t) * H, lerp(.0095, .0150, t) * H, 'brow', 'head', 'lance', bend=.04, camber=.5, m=8, nx=3)
# ================= cards: ash feathers that burn away, and the fire itself. One atlas, 9 feathers and 7 flames, cut out along their burning edge
CARDS = []; CR = np.random.default_rng(3)
def card(C, W, n, cell, bones, mirror=True, camber=.12, twist=0., nx=4, cut_=(0., 1.)):
    """C: centre line, W: half width along it, n: which way it looks, bones: function(t) -> [(bone, weight)]."""
    C = np.asarray(C, float); m = len(C); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; t /= t[-1]; n = np.broadcast_to(V(*n), C.shape); T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); Q = np.cross(T, N_); tw = np.broadcast_to(twist, (m,)); Q, N_ = Q * np.cos(tw)[:, None] + N_ * np.sin(tw)[:, None], N_ * np.cos(tw)[:, None] - Q * np.sin(tw)[:, None]; X = np.linspace(-1, 1, nx); W = np.broadcast_to(W, (m,)); v = (C[None] + Q[None] * (W[None] * X[:, None])[..., None] + N_[None] * (camber * W[None] * (.5 - X[:, None] ** 2))[..., None]).reshape(-1, 3); fl = CR.integers(2); uv = np.stack([(cell + .5 + (X if fl else -X)[:, None] * .47 + 0 * t[None]) / 16, 1 - (cut_[0] + (cut_[1] - cut_[0]) * t[None] + 0 * X[:, None]) * .992 - .004], -1).reshape(-1, 2); f = np.array([x for i in range(nx - 1) for j in range(m - 1) for x in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if g @ N_.sum(0) > 0 else f[:, ::-1]; CARDS.append((v, f, uv, np.tile(t, nx), bones, mirror))
def flow(p, d, L_, sway, up_=V(0, 0, 0), m=16, waves=1.2, ph=0.):
    """A streaming centre line: d first direction, up_ where the draught pulls it, sway sideways."""
    d = unit(V(*d)); t = np.linspace(0, 1, m); return np.asarray(p, float) + d * (t * L_)[:, None] + V(*up_) * (L_ * t ** 2)[:, None] + V(*sway) * (L_ * np.sin(t * 6.283 * waves + ph) * t ** .8)[:, None]
HB = lambda t: [('head', 1.)]
for (y, z, L_, dy, w, dx, ce) in ((.082, -.060, .62, .42, .062, .20, 9), (.052, -.085, .74, .20, .070, .30, 11), (.016, -.095, .60, .00, .064, .38, 13), (-.016, -.090, .42, -.20, .050, .42, 15)): p, n = side(y, z); card(flow(p - n * .016, (dx, dy, -1.), L_ * H, (.02, .09, 0), (.05, .16, 0), 13, 1.0, y * 30), w * H * np.interp(np.linspace(0, 1, 13), [0, .15, .5, 1], [.55, 1, 1, .8]), n + V(0, .4, 0), ce, HB)
for z, L_, dy, ce in ((-.070, .56, .36, 10), (-.120, .66, .14, 12), (-.160, .50, -.06, 14)): p, n = K.hit(h(0, 0, z), V(0, 1, 0), .3); card(flow(p * V(0, 1, 1) - V(0, .014, 0), (0, dy, -1), L_ * H, (.05, .05, 0), (0, .14, 0), 13, 1.0, z * 40), .058 * H, (1, .25, 0), ce, HB, mirror=False)
nl = K.nline = catmull([N0 - fw * .04, N1, hc + V(0, 0, -.03)], 60)
for i, t in enumerate(np.linspace(.90, .10, 9)):
    for j in range(12):
        a = PI * (j + .5 * (i % 2)) / 11
        if a > PI + .01 or (t > .80 and a < 1.5): continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; lo = a > 1.9; K.hug(p, -T + V(0, -.12, 0), n, lerp(.190, .130, t), lerp(.036, .025, t), 'breast' if a > 2.55 and t < .70 else 'ember' if lo and t < .75 else 'head', 'head' if t > .74 else 'neck', 'lance', .003, .014, .26, side=.08 * np.cos(a), mirror=not mid, m=7)
# ================= body feathers in even rows, throat to tail; the breast glows at every edge
K.base = TRUNK; bl = K.bline = np.array([lerp(c + fw * .36, T0, t) for t in np.linspace(0, 1, 60)]); ROWS = 13
for i in range(ROWS):
    t = .04 + .88 * i / (ROWS - 1); r = float(np.interp(t, [0, .3, .7, 1], [.18, .19, .15, .07])); k = max(4, int(PI * r / .058 + .5)); L_ = lerp(.150, .130, t)
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        o = bl[int(t * 59)]; mid = np.sin(a) < .03; p, n = K.hit(o, up * np.cos(a) + V(np.sin(a), 0, 0), .5); p[0] *= not mid; edge = (.074 + .020 * np.sin(t * 19) + .010 * np.sin(t * 47)) * smooth(.66, .40, t) * smooth(-.02, .12, t); inn = False
        if inn: continue
        K.hug(p, -fw + V(0, -.08, 0), n, L_, .040, 'breast' if a > 1.7 and t < .62 and p[0] < edge + .012 else 'ember' if a > 1.7 and t < .62 else 'body', 'chest' if t < .36 else 'spine' if t < .64 else 'hips', 'cov', .004 + .002 * (j % 2), .014, .16, mirror=not mid)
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
cover(24, lambda u: -.01, lambda u: .34 * CLEN(u), .050, 2, 'mcov', shift=.5); cover(26, lambda u: -.4 * RAD(u), lambda u: .24 * CLEN(u) + .3 * RAD(u), .043, 3, 'lcov'); cover(28, lambda u: -1. * RAD(u), lambda u: .10 * CLEN(u) + .75 * RAD(u), .037, 4, 'lcov', shift=.5, lift=.004)
def plume(u, L_, w, cell, off, bend=0., sway=0., side_=-.10, m=12, lead=.0, ph=0., curl=0.):
    """A card of the wing: root on the arm, off: metres to the front (+) or the back (-) of the wing."""
    d, n = wdir(u), wn(u); q = np.cross(d, n); t = np.linspace(0, 1, m); C = root(u) + n * off + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * ((side_ * t ** 2 + sway * np.sin(t * 7. + ph) * t + lead) * L_)[:, None] + V(0, 1, -.3) * (curl * L_ * t ** 2.4)[:, None]; bn = wb(u); return C, d, n, (lambda t_, bn=bn: [(bn, 1.)])
NB_ = 15
for i in range(NB_): t = i / (NB_ - 1); u = .03 + .955 * t; C, d, n, bw = plume(u, float(LEN(u)) * .98, .1, 0, -.016 - .0015 * i, -.10); card(C, .076 - .010 * t, n, (i * 4) % 9, bw, camber=.16, twist=.12)                              # behind: whole black feathers, only their ends are eaten
NF_ = 14
for i in range(NF_): t = i / (NF_ - 1); u = .05 + .945 * t; C, d, n, bw = plume(u, float(LEN(u)) * (1.26 + .12 * ((i * 5) % 3 - 1)), .1, 0, .004 + .003 * (i % 2), -.04, .035, -.14, 15, 0., i * 1.7, .05); card(C, (.122 - .012 * t) * np.interp(np.linspace(0, 1, 15), [0, .2, .6, 1], [.8, 1, 1.05, .9]), n, 9 + (i * 3) % 7, bw, camber=.10)      # the fire, longer than the feathers
NA_ = 8
for i in range(NA_): t = (i + .5) / NA_; u = .05 + .93 * t; C, d, n, bw = plume(u, float(LEN(u)) * (.84 + .08 * ((i * 7) % 3 - 1)), .1, 0, .024 + .002 * (i % 2), -.07, 0., -.10); card(C, .048 - .006 * t, n, (i * 5 + 2) % 9, bw, camber=.20, twist=.16)      # before it: narrow black blades, the light comes through between them
# ================= forked tail: the outer feathers are the longest and turn out like the horns of a flame
td = unit(V(0, .02, -1)); tn = unit(V(0, 1, .02)); tx = V(1, 0, 0)
TL = lambda t: [('tail0', float(1 - smooth(.10, .40, t))), ('tail1', float(smooth(.10, .40, t) * (1 - smooth(.45, .80, t)))), ('tail2', float(smooth(.45, .80, t)))]; B('tail1', 'tail0', T0 + V(0, .05, -.50)); B('tail2', 'tail1', T0 + V(0, .14, -1.00))
def fork(rl, L_, w, cell, dx=0., dy=0., m=24, ph=0.):
    """One card of a stream of the fork: it swings out from its twin, dips, and comes up at the end like the blade of a scythe. rl: roll of the card, so that the stream has a body from every side."""
    t = np.linspace(0, 1, m); C = T0 + V(.012, 0, .05) + np.stack([(.05 + dx) * smooth(0, .15, t) + .46 * t ** 1.2 - .16 * t ** 3 + .05 * np.sin(t * 6. + ph) * t, dy * smooth(0, .3, t) - .10 * np.sin(t * PI) + .34 * t ** 2.2 + .035 * np.sin(t * 7.5 + ph) * t, -t * L_], 1); W = w * np.interp(t, [0, .10, .35, .7, 1], [.50, .85, 1.1, 1.05, .85]); a = np.radians(rl); card(C, W, tn * np.cos(a) + tx * np.sin(a), cell, TL, camber=.10, twist=.35 * np.sin(t * 3.0) * t)
for rl, L_, w, ce, dx, dy, ph in ((80, 1.62, .150, 9, .0, .0, 0.), (20, 1.56, .140, 12, .01, .01, .2), (-40, 1.40, .130, 14, -.02, .0, .5), (110, 1.18, .110, 10, .05, .03, .9), (50, 1.02, .105, 15, -.03, -.03, -.4)): fork(rl, L_, w, ce, dx, dy, ph=ph)
for i, (a, L_) in enumerate(((3, .40), (10, .44), (17, .50), (24, .58))): a_ = np.radians(a); t = np.linspace(0, 1, 11); card(T0 + td * -.05 + tx * (.010 + .012 * i) + tn * (.020 - .004 * i) + (td * np.cos(a_) + tx * np.sin(a_)) * (t * L_)[:, None] + tn * (.05 * L_ * t ** 2)[:, None] + tx * (.05 * i * t ** 2)[:, None], .058, tn, (i * 2 + 1) % 9, TL, camber=.18, twist=-.10)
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
UPW = unit(V(.22, 1., -.42)); BD = lambda t: [('bdR', 1.)]
for a, L_, w, s_, k, ce, fz in ((JOIN + 1, .62, .100, .10, .10, 9, 0), (JOIN - 6, .48, .092, -.12, .22, 11, .8), (JOIN + 9, .50, .090, .16, .02, 13, -.8), (JOIN + 2, .54, .096, .08, .05, 14, 1.57), (JOIN - 14, .32, .066, -.14, .24, 15, .3), (JOIN + 18, .36, .070, .10, .28, 10, -.4), (JOIN + 32, .22, .050, .12, .34, 12, .2), (JOIN - 30, .20, .046, -.10, .32, 16 - 5, -.2)): p = hoop(a); d = unit(UPW + unit(p - HM) * k); card(flow(p - UPW * .035, d, L_, th * .05, UPW * .05 + th * s_ * .6, 13, 1.0, a), w, nh * np.cos(fz) + th * np.sin(fz), ce, BD, mirror=False)
# ---- it has grown into him: two living shoots climb his leg, and its cold end is green again
def shoot(P_, r0, r1, bone, leaves, seed=0): 
    C = catmull([V(*q) for q in P_], 40); K.hard2(C, np.linspace(r0, r1, 40), 'vine', bone, False, n=40, seg=7)
    for t, sg, l in leaves: i = int(t * 39); T = unit(C[min(39, i + 1)] - C[max(0, i - 1)]); o = unit(np.cross(T, V(.3, .2, 1)) * sg + T * .7 + V(0, .5, 0)); K.quill(C[i], o, np.cross(o, T) + V(0, .3, .3), l * 1.45, l * .48, 'leaf', bone, 'crest', bend=.25, camber=.5, mirror=False, m=8, nx=3)
wrap = lambda t, a0, k, r: (lambda o, a: o + V(np.cos(a), 0, np.sin(a)) * (r + .010))(lerp(LEG[3] + V(0, -.02, .02), LEG[2] + V(0, .01, 0), t), a0 + k * t)
shoot([V(J3[0], .050, J3[2]) + V(.07, .01, .07)] + [wrap(t, .7, 7.5, .030) for t in np.linspace(.05, .92, 9)], .0100, .0040, 'bcR', ((.35, 1, .045), (.55, -1, .055), (.75, 1, .060), (.90, -1, .055), (.99, 1, .065)))
shoot([V(J3[0], .050, J3[2]) + V(-.05, .01, .06)] + [wrap(t, 3.4, 6.0, .030) for t in np.linspace(.05, .62, 7)], .0085, .0035, 'bcR', ((.45, 1, .040), (.70, -1, .050), (.98, 1, .058)))
for a, l, sg in ((-128, .075, 1), (-140, .090, -1), (-152, .080, 1), (-164, .070, -1), (-112, .060, -1), (-176, .060, 1)): p = hoop(a); o = unit(unit(p - HM) * .9 + nh * .5 * sg + V(0, .5, 0)); K.quill(p, o, np.cross(o, unit(hoop(a + 3) - p)), l * 1.4, l * .46, 'leaf', 'bdR', 'crest', bend=.25, camber=.5, mirror=False, m=8, nx=3)
# one soot-black feather, tied on below the fire
TA = -84.; tp = hoop(TA); tt = unit(hoop(TA + 3) - hoop(TA - 3)); to = unit(tp - HM)
for i in range(4): c_ = tp + tt * (i - 1.5) * .0125; a_ = np.linspace(0, 6.6, 12); K.hard2([c_ + (to * np.cos(q) + nh * np.sin(q)) * .0325 for q in a_], [.0062] * 12, 'tie', 'bdR', False, n=26, seg=6)
hang = unit(V(.06, -1, .10) + to * .16); K.hard2([tp + to * .030, tp + to * .036 + hang * .030, tp + to * .036 + hang * .060], [.005, .005, .006], 'tie', 'bdR', False, n=8, seg=6); K.quill(tp + to * .036 + hang * .045, hang, nh, .200, .031, 'crest', 'bdR', 'cov', bend=.10, side=.10, camber=.25, mirror=False, m=14)
# ================= sparks that have let go
def spark(p, r, bone, mirror): v = np.array([(1, 0, 0), (-1, 0, 0), (0, 2.6, 0), (0, -1.6, 0), (0, 0, 1), (0, 0, -1)], float) * r + p; f = np.array([(2, 4, 0), (2, 1, 4), (2, 5, 1), (2, 0, 5), (3, 0, 4), (3, 4, 1), (3, 1, 5), (3, 5, 0)]); K.parts.append(((v, f, np.c_[np.full(6, CR.uniform(.05, .95)) + 2 * K.T('spark'), np.zeros(6)]), 8, bone, mirror))
for q, s_ in ((-1, 'L'), (1, 'R')): B('orbw' + s_, 'wc' + s_, (ARM[3] + V(.20, -.25, -.5)) * V(q, 1, 1)); B('orbs' + s_, 'wb' + s_, (ARM[2] + V(.05, -.8, -.4)) * V(q, 1, 1))
B('orbt', 'tail2', T0 + V(0, .2, -1.5)); B('orbf', 'bdR', HM + V(0, .5, 0))
for i in range(20): u = CR.uniform(.30, 1.); far = u > .56; spark(root(u) + wdir(u) * float(LEN(u)) * CR.uniform(1.12, 1.38) + V(*CR.uniform(-.06, .06, 3)), CR.uniform(.005, .011), 'orbwR' if far else 'orbsR', True)
for i in range(12): spark(T0 + V(CR.uniform(.24, .50), CR.uniform(.10, .55), -CR.uniform(1.1, 1.75)), CR.uniform(.005, .012), 'orbt', True)
for i in range(12): spark(hoop(JOIN) + UPW * CR.uniform(.35, .95) + V(*CR.uniform(-.14, .14, 3)), CR.uniform(.006, .013), 'orbf', False)
# ================= his power: the ends of the wings let go and fly out like a fan, every one dragging its own fire
for i in range(8):
    t = i / 7; u = .12 + .88 * t; d, n = wdir(u), wn(u); q = np.cross(d, n); R0 = float(LEN(u)) * (1.17 + .13 * (i % 2)) + .17; L_ = .23 + .14 * t; pt = root(u) + d * R0 + q * (-.10 * R0) + V(0, 0, -.05 * (i % 3)); dd = unit(d + q * (-.16 + .05 * (i % 3))); bn = 'orbwR' if u > .56 else 'orbsR'; w_ = lambda t_, bn=bn: [(bn, 1.)]
    tt = np.linspace(0, 1, 9); card(pt + dd * (L_ * .55 - tt * (L_ * 1.9))[:, None] + n * (.06 * np.sin(tt * 4 + i) * tt)[:, None] + q * (.05 * np.sin(tt * 5 + i * 2) * tt)[:, None], (.050 + .022 * t) * np.interp(tt, [0, .12, .4, 1], [.35, .95, 1., .7]), n, 9 + (i * 2) % 7, w_, camber=.25)
    card(pt + dd * (np.linspace(-.35, 1., 6) * L_)[:, None] + n * .012, .036 + .016 * t, n, (i * 2 + 1) % 9, w_, camber=.25, cut_=(.30, 1.))
for i in range(26): u = CR.uniform(.1, 1.); far = u > .56; spark(root(u) + wdir(u) * (float(LEN(u)) * CR.uniform(1.2, 1.55) + .12) + V(*CR.uniform(-.09, .09, 3)), CR.uniform(.006, .015), 'orbwR' if far else 'orbsR', True)
# the air behind him burns: broad flames from the back of the wings and the shoulders
for i, (u, L_, w, dy) in enumerate(((.02, .95, .150, .55), (.12, .88, .140, .40), (.24, .80, .130, .22), (.36, .74, .125, .08), (.47, .78, .120, -.02))): p0 = root(u) + wn(u) * -.07; n = wn(u); card(flow(p0, V(*(wdir(u) * .55)) + V(.10, dy, -.75), L_, (.05, .05, 0), (0, .20, 0), 13, 1.0, i * 1.9), w * np.interp(np.linspace(0, 1, 13), [0, .2, .6, 1], [.6, 1., 1.05, .85]), n, 9 + (i * 3 + 1) % 7, (lambda t_, bn=wb(u): [(bn, 1.)]))
# ================= the ground answers: a burned strip, the grass stands in flames along its edge and is already green again in the middle
B('perch', 'root', V(HM[0], .0, HM[2])); pal('scorch', ['#1c1315']); K.pals['scorch']['scorch'] = 1
GC = V(HM[0] * .6, 0, HM[2] - .05); GR = (.86, .82); PB = lambda t_: [('perch', 1.)]
for i in range(15): a = np.radians(-150 + 300 * i / 14 + 6 * np.sin(i * 2.3)) + .2; r = .54 + .06 * np.sin(i * 1.7); p0 = GC + V(np.sin(a) * r, 0, np.cos(a) * r * .95); L_ = CR.uniform(.13, .30) * (.75 + .45 * (i % 3 == 0)); card(flow(p0, (.10 * np.sin(i * 3), 1, -.12), L_, (.05, 0, .04), (0, 0, -.12), 8, .9, i), L_ * .24, V(np.sin(a), .1, np.cos(a) + .5), 9 + i % 7, PB, mirror=False, camber=.3)
# ================= colours of the added parts
def woodpaint(P, t):
    """Bark that has begun to burn: long fissures, and embers that eat outwards from the crossing."""
    u = (P - HM); an = np.degrees(np.arctan2(u @ th, -(u @ uh))) % 360; d = np.abs((an - JOIN + 180) % 360 - 180); Q = np.stack([an / 360 * 9., (np.linalg.norm(u, axis=1)) * 60, (u @ nh) * 60], 1); n1 = noise3(Q, 1., 4) - .5; fi = np.abs(noise3(Q * V(1, 2.2, 2.2), .8, 3) - .5); c = mix(X_('#2a1d17'), X_('#6a4a35'), smooth(-.12, .22, n1)); c = c * (1 - .65 * smooth(.05, .0, fi))[:, None]; q = smooth(112, 0, d) + .55 * n1; hot = smooth(.50, .95, q); c = mix(c, X_('#120d0c'), smooth(.12, .45, q) * .85); em = ramp(['#5a130a', '#c2330c', '#f2701c', '#ffae48'], np.clip(hot + smooth(.06, 0, fi) * .35, 0, 1)); a = np.clip(smooth(.10, .55, hot) + smooth(.045, .0, fi) * smooth(.22, .55, q), 0, 1); return mix(c, em, a), -.004 * smooth(.05, 0, fi) + .002 * n1, np.full(len(P), .8), em * (a * .55)[:, None]
def firepaint(t, x, P):
    """Fire: a hot yellow heart low in the tongue, orange body, deep red skin that thins out to the tip."""
    q = np.clip(t * 1.05 + .42 * x ** 1.5 * smooth(0, .35, t) + .18 * (noise3(P, 14., 3) - .5), 0, 1); c = ramp(['#ffc23c', '#ff9a1a', '#fb6a0c', '#d6340a', '#7c1508'], q); return c, np.zeros(len(t)), np.full(len(t), .9), c * (.62 - .22 * q)[:, None]
def scorchpaint(t, P):
    l, i, e = cracks(P * V(1, 0, 1), .22, 4, .6, .05); n1, n2 = noise3(P, 7., 3) - .5, noise3(P, 40., 3) - .5; c = ramp(['#0e0b0d', '#1b1517', '#2c2326', '#43373a'], np.clip(.40 + .55 * (i - .5) + .5 * n1 + .5 * n2, 0, 1)); h_ = smooth(1.02, .45, t + .35 * n1); w_ = lerp(.007, .036, h_); hot = smooth(w_, w_ * .3, e) * smooth(.02, .2, h_); ha = smooth(w_ * 4.5, w_, e) * h_; hc_ = ramp(['#8a1a06', '#ff5410', '#ffb040'], h_); c = mix(mix(c, X_('#7a1c08'), ha * .8), hc_, hot); return c, -.009 * smooth(.09, .0, e) + .004 * n2, np.full(len(t), .8), X_('#ff4a10') * (ha * .35)[:, None] + hc_ * (hot * .95)[:, None]
def hornpaint(P, N):
    q = K.hp(P); y, z = q[:, 1], q[:, 2]; up_ = y > -.044 - .10 * np.maximum(z - .22, 0); cz = z - .247 + .22 * (y - .01); ce = smooth(.004, -.004, cz) * up_; c = ramp(['#3a2a26', '#241a19', '#120d0d', '#1c1514'], np.clip((z - .24) / .09, 0, 1)); c = c * (1 + .14 * np.sin(z * 260 + y * 90))[:, None]; c = mix(c, ramp(['#ffc85a', '#ff9a2a', '#e06618'], np.clip((z - .185) / .065, 0, 1)), ce); c = c * (1 - .5 * np.exp(-(cz / .0045) ** 2) * up_)[:, None]; nst = smooth(1.15, .8, np.hypot((z - .224 + .35 * (y - .022)) / .0070, (y - .022) / .0145)) * (np.abs(q[:, 0]) > .006); c = mix(c, X_('#200c06'), nst); tm = np.exp(-((y + .046 + .30 * np.maximum(z - .262, 0)) / .0050) ** 2) * up_ * (z < .30); c = mix(c, X_('#ff9a34'), tm * smooth(.300, .255, z) * .55); ins = np.where(up_, smooth(-.45, -.8, N[:, 1]) * (y < -.030) * (z < .285), smooth(.45, .8, N[:, 1]) * (y > -.062)); c = mix(c, mix(X_('#5a120a'), X_('#d8451c'), smooth(.26, .14, z)), ins); return c, .0010 * ce, np.full(len(P), .36), c * (.04 * ce + .25 * ins)[:, None]
def paint(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .74); n1, n2 = noise3(P, 9., 3) - .5, noise3(P, 44., 3) - .5; c = mix(X_('#131218'), X_('#2d2a36'), smooth(-.1, .3, N[:, 1] * .4 + n1)) * (1 + .3 * n2)[:, None]
    # the eye ring: narrow, bare, glowing like the rim of a coal; dark where it touches the ball. The corner of the mouth is the same skin
    hd = np.linalg.norm(P - hc, axis=1) < .27 * H; X, Y, Z = eyef(P); rr = np.hypot(X, Y); f_ = hd * (Z > -.75); rg = smooth(1.42, 1.30, rr + .10 * n1) * smooth(.93, 1.02, rr) * f_ * smooth(.02, -.16, Y - np.interp(X, [-2.7, -1.35, -.1, 1.2, 2.5], [-.16, .42, .90, 1.16, 1.10])); g = ramp(['#3a0d07', '#b3340d', '#ff8a22', '#d2480d'], np.clip((rr - .98) / .40 + .35 * n2, 0, 1)); c = mix(c, X_('#0d0706'), smooth(1.75, 1.35, rr) * f_ * .7); c = mix(c, g, rg); em = g * (rg * .34)[:, None]; c = mix(c, X_('#0b0504'), smooth(1.02, .92, rr) * f_)
    z_ = q[:, 2]; gp = smooth(.0078, .0052, np.abs(q[:, 1] - GAPE(z_)) / np.interp(z_, [.055, .10, .2], [.10, .70, 1.])) * smooth(.055, .075, z_) * hd * (np.abs(q[:, 0]) > .012); gc = mix(X_('#b8420c'), X_('#f08a24'), smooth(.07, .20, z_)); gl_ = np.exp(-((q[:, 1] - GAPE(z_)) / .0022) ** 2); c = mix(c, gc * (1 - .7 * gl_)[:, None], gp); em = em + gc * (.06 * gp)[:, None]; ro = lerp(ro, .5, np.clip(rg + gp, 0, 1))
    sl = (A[:, 0] < .12) * (hd < .5) * (N[:, 1] < .35) * (A[:, 2] > -.12) * (A[:, 1] > .5) * smooth(.105, .075, A[:, 0]); fl_ = np.abs(noise3(P * V(1.4, 1, 1), 11., 4) - .5) * 2; st = ramp(['#fff0b0', '#ffc23c', '#ff8418', '#e23a14', '#7a1420'], np.clip(A[:, 0] / .105 + .8 * fl_ - .10, 0, 1)); c = mix(c, st, sl); em = em + st * (sl * .85)[:, None]
    # feet: ember-orange shanks with horny plates, toes burnt black
    lg = smooth(.405, .385, A[:, 1]) * (np.abs(A[:, 2] - .02) < .35) * (A[:, 0] > .1); j = LEG[3]; low = A[:, 1] < .10; dt = np.hypot(A[:, 0] - j[0], A[:, 2] - j[2]); v = np.where(low, dt, A[:, 1]) / .0175; sc = smooth(.72, .97, np.abs((v % 1) - .5) * 2) * np.where(low, smooth(.10, .55, N[:, 1]) * (dt > .035), smooth(-.2, .4, N[:, 2])); s = mix(X_('#2a2833'), X_('#121117'), smooth(.4, -.5, N[:, 1] + 2 * n1)) * (1 + .5 * n2)[:, None]; hl = smooth(.05, .30, A[:, 1] + .10 * n1); fg = ramp(['#a3220e', '#ff6a14', '#ffb640'], np.clip(sc * (.35 + .65 * hl), 0, 1)); s = mix(s, fg, smooth(.25, .8, sc)); c = mix(c, s, lg); em = em + fg * (smooth(.25, .8, sc) * lg * lerp(.15, .55, hl))[:, None]; hm = hm - .0016 * sc * lg; ro = lerp(ro, .55, lg)
    return c, hm, ro, em
K.coat('#22212a', '#22212a', '#22212a')
# ================= the atlas
AS, AC = 1024, 128
def atlas():
    """Feathers: ash with barbs, eaten from the tip and the edges along a glowing front. Flames: tongues that split, and drops that have let go."""
    C = np.zeros((AS, AC * 16, 4)); E = np.zeros((AS, AC * 16, 3)); y, x = np.mgrid[0:AS, 0:AC]; t = (1 - (y + .5) / AS); t = (t - .004) / .992; u = ((x + .5) / AC - .5) / .47; ar = np.random.default_rng(12)
    for k in range(9):
        o = k * 13.7; ns = lambda a, b_, c_, oc=3: noise3(np.stack([u * a + o, t * b_ - o, 0 * u + c_], -1).reshape(-1, 3), 1., oc).reshape(u.shape); W = PROF['prim' if k % 3 else 'cov'](np.clip(t, 0, 1)) * .97; sp = np.abs(((t * 9 + .9 * np.abs(u) * (1 + .1 * k) + k * .37) % 1) - .5) * 2; W = W * (1 - .16 * smooth(.90, 1., sp) * smooth(.2, .5, t)); ins = (W - np.abs(u)) * .5; lo = .60 + .16 * ar.uniform(-1, 1); burn = np.minimum(1.05 - ((t - lo) / (1.02 - lo)) * 1.0 + 1.25 * (ns(1.7, 5.5, 1.) - .5) + .35 * (ns(6., 20., 3.) - .5) - .30 * smooth(.3, 1., np.abs(u) / np.maximum(W, .05)) * smooth(.15, .6, t), 1.6); hole = (ns(2.4, 7.5, 9., 2) - .20) * 3.2 + .9 * smooth(.70, .40, t); d = np.minimum(np.minimum(burn, hole) * .22, ins + .004); a = d > 0; g = smooth(.115, .0, np.minimum(burn, hole) * .22) * smooth(.10, .45, t)
        bb = .5 + .5 * np.sin((t * 1.0 - np.abs(u) * .055) * 6.283 * 62); rb = np.exp(-(u / .055) ** 2) * smooth(1.02, .85, t); c = ramp(['#121118', '#262430', '#3d3a49', '#5d586d'], np.clip(.30 + .30 * (ns(5., 40., 5.) - .3) + .18 * bb + .25 * smooth(.10, .0, ins) - .30 * smooth(.25, 0, t), 0, 1).ravel()).reshape(*u.shape, 3); c = mix(c, X_('#0c0b10'), rb * .7); H_ = ramp(['#2a0d14', '#7d1420', '#e23a14', '#ff8a20', '#ffcf58', '#fff0b8'], np.clip(g, 0, 1).ravel()).reshape(*u.shape, 3); c = mix(c, H_, smooth(.06, .45, g)); e = H_ * (smooth(.25, .95, g) * .95)[..., None]; s_ = slice(k * AC, (k + 1) * AC); C[:, s_] = np.dstack([c, a]); E[:, s_] = e
    for k in range(9, 16):
        o = k * 9.1; F = np.full(u.shape, -9.); wv = .10 * np.sin(t * 9 + k) * t + .10 * (noise3(np.stack([u * .8 + o, t * 4 - o, 0 * u], -1).reshape(-1, 3), 1., 2).reshape(u.shape) - .5) * 2 * smooth(0, .3, t)
        for j in range(4):      # tongues: they share the foot and part on the way up
            c0 = (j - 1.5) * .36 * ar.uniform(.6, 1.1); te = (.985, .84, .70, .54)[(j * 3 + k) % 4]; q = np.clip(t / te, 0, 1); cx = c0 * smooth(0, .75, q) + wv + .16 * np.sin(q * 5. + j * 2.1 + k) * q ** 1.5 * (1 if j % 2 else -1); w = (.56 - .06 * abs(j - 1.5)) * (.62 + .55 * np.sin(np.clip(q * 1.25 + .10, 0, 1) * PI) ** .8) * (1 - q ** 2.6) * (1. if te > .9 else .74); f_ = np.where(t < te, w - np.abs(u - cx), -9.); F = np.maximum(F, f_)
        for j in range(3): tx_, ux = ar.uniform(.74, .97), ar.uniform(-.6, .6); r = ar.uniform(.05, .085); F = np.maximum(F, (r - np.hypot(u - ux, (t - tx_) * 7. * (1 + .8 * (t > tx_)))) * 5)
        F = np.minimum(F, (.97 - np.abs(u)) * .6); a = F > 0; dp = np.clip(F / .40, 0, 1); q = np.clip(dp * .98 - .42 * t + .16 + .30 * (noise3(np.stack([u * 3 + o, t * 11, 0 * u + 4], -1).reshape(-1, 3), 1., 3).reshape(u.shape) - .5), 0, 1); c = ramp(['#6a1238', '#c01f2a', '#ee4214', '#ff7414', '#ff9d22', '#ffc548', '#ffe28e'], q.ravel()).reshape(*u.shape, 3); ln = np.exp(-(((F / .062) % 1 - .5) / .16) ** 2) * smooth(.02, .10, F); c = c * (1 - .16 * ln)[..., None]; s_ = slice(k * AC, (k + 1) * AC); C[:, s_] = np.dstack([c, a]); E[:, s_] = c * lerp(.38, .52, q)[..., None]
    A_ = C[..., 3] > .5; ij = __import__('scipy.ndimage', fromlist=['x']).distance_transform_edt(~A_, return_distances=False, return_indices=True); col, em = C[..., :3][ij[0], ij[1]], E[ij[0], ij[1]]; f8 = lambda z: (srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8); al = gaussian_filter(C[..., 3], .7); return Image.fromarray(np.dstack([f8(col), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(f8(em))
def cards(bn, bi, one):
    V_, F_, U_, W_ = [], [], [], []; m = 0
    for v, f, uv, t, bones, mir in CARDS:
        for sg in ((1, -1) if mir else (1,)):
            w = np.zeros((len(v), len(bn)), np.float32)
            for tt in np.unique(t):
                for q, k in bones(tt): q = q[:-1] + 'L' if sg < 0 and q[-1] == 'R' and q[:-1] + 'L' in bi else q; w[t == tt, bi[q]] += k
            V_.append(v * V(sg, 1, 1)); F_.append((f if sg > 0 else f[:, ::-1]) + m); U_.append(uv); W_.append(w); m += len(v)
    v, f = np.vstack(V_), np.vstack(F_); c, e = atlas(); return dict(name='cards', v=v, n=kit_.normals(v, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=c, emit=e, rough=.72, double=True)
def ground_card(bn, bi, one, S=640, m=9):
    """The ground answers: a flat card with a soft edge, so it lies in the floor instead of on it. Picture only: the game hides the bone perch."""
    x, z = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); P = np.stack([GC[0] + x * GR[0], 0 * x, GC[2] + z * GR[1]], -1).reshape(-1, 3); r = np.hypot(x, z).ravel(); n = noise3(P, 3.0, 4) - .5; c, _, _, e = scorchpaint(np.clip(r * 1.05, 0, 1), P); a = smooth(.96, .42, r + .55 * n) * .94; g = np.linspace(-1, 1, m); gx, gz = np.meshgrid(g, g); v = np.stack([GC[0] + gx * GR[0], 0 * gx + .004, GC[2] + gz * GR[1]], -1).reshape(-1, 3)
    f = np.array([t for i in range(m - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + m, o + 1], [o + 1, o + m, o + m + 1])]); uv = np.stack([(gx + 1) / 2, (gz + 1) / 2], -1).reshape(-1, 2); q = lambda z_: (np.clip(z_, 0, 1).reshape(S, S, -1) * 255 + .5).astype(np.uint8); return dict(name='steam_ground', v=v, n=np.tile(V(0, 1, 0), (len(v), 1)), uv=uv, f=f, w=one(len(v), 'perch'), color=Image.fromarray(q(np.c_[srgb(c), a]), 'RGBA'), emit=Image.fromarray(q(srgb(e * a[:, None]))), rough=.9, double=False)
import kit as kit_, struct, json; K.extra = [ground_card, cards]; _wg = kit_.write_glb
def write_glb(path, bones, parts, *a, **k):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one) for g in K.extra], *a, **k); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'steam': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
# ================= pose: he has just touched down. Right foot ahead on the burning branch, weight between the feet, wings still up, the far one more open for balance
def leg(sd, dz, dx=0.):
    """Moves a foot along the ground and keeps its sole flat."""
    J = [p * V(sd, 1, 1) for p in LEG]; rx = lambda a: rot(np.degrees(a)); rz = lambda a: rot(0, 0, np.degrees(a))
    def go(q): R1 = rz(q[3]) @ rx(q[0]); R2 = rx(q[1]) @ R1; R3 = rx(q[2]) @ R2; e1 = J[0] + R1 @ (J[1] - J[0]); e2 = e1 + R2 @ (J[2] - J[1]); return e2 + R3 @ (J[3] - J[2]), R3
    tg = J[3] + V(dx, 0, dz); q = least_squares(lambda q: np.r_[(go(q)[0] - tg) * 30, q * V(.5, .3, .6, .6)], np.zeros(4)).x; Q = go(q)[1].T; n_ = 'R' if sd > 0 else 'L'; K.pose.update({'ba' + n_: [q[0], 0, q[3]], 'bb' + n_: [q[1], 0, 0], 'bc' + n_: [q[2], 0, 0], 'bd' + n_: [float(np.arctan2(Q[2, 1], Q[2, 2])), float(-np.arcsin(Q[2, 0])), float(np.arctan2(Q[1, 0], Q[0, 0]))]})
K.dec = [dict(o=EC, d=ED, u=eu, v=ev, z=ER_ * 1.2, shape=np.array([(np.cos(a), np.sin(a)) for a in np.linspace(0, 2 * PI, 24, endpoint=False)]), paint=None, bone='head')]; K.pose = dict(neck=[.0, .06, 0], head=[.03, .02, .05], jaw=[.11, 0, 0]); leg(1, .13, -.02); leg(-1, -.11, .06); K.pose.update(waL=[0, .30, -.16], wbL=[0, .20, -.06], wcL=[0, .24, -.06], waR=[0, .08, .20], wcR=[0, .05, .06], tail0=[.10, -.34, -.62], tail1=[.14, -.22, -.08], tail2=[.12, -.14, 0])
from wonder import wonder
_cv = np.vstack([q[0] for q in CARDS]); _ct = np.concatenate([q[3] * (q[2][:, 0].mean() * 16 > 9) for q in CARDS]); _tr = cKDTree(np.c_[np.abs(_cv[:, 0]), _cv[:, 1:]])
def burning(A, N, q, P): d, j = _tr.query(A, distance_upper_bound=.004); ok = np.isfinite(d); return smooth(.55, .95, np.where(ok, _ct[np.minimum(j, len(_ct) - 1)], 0.)), 0, 0
wonder(K, shed=[burning], into='embers', flow=[burning], trace='embers', power=(0, .88, .33), reach=.36)      # sparks leave the tips of wings, tail and crest; his steps glow for a moment
K.alive = .06; K.save(tris=40000)
