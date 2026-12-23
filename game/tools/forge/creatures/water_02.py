"""WATER 2. ORCASABRE the orca, the Blade of the Pod: a heavy, fast war orca that swims in front of its pod and takes every blow meant for the old one behind it.

ONE IDEA: a sabre drawn from the sea. The fin is the blade, the white of its flank is a brush-painted breaking wave, and where that wave ends the paint
lifts off the skin and becomes real water: one current that runs once round the body.
REAL ANIMAL: barrel chest, blunt head with a small beak, tall straight dorsal fin of an old male (made half as tall again), round paddles, level flukes,
white chin, white eye patch, the white lobe on the flank and the grey saddle behind the fin, all where a real orca wears them.
WHY WATER: top hunter of every ocean. Dark from above, white from below, the colouring of an open-water ambusher.
RING: the tide. It starts at the tip of the painted wave, crosses the back behind the fin, dives under the belly and rises as a crest at the shoulder.
MOTIF: the breaking wave drawn with one brush stroke. Big: the current. Medium: the flank wave, the war mark over the eye, the saddle.
Small: the hamon, the wave-shaped temper line along the edge of the sabre.
POSE: a hard turn in open water, head and flukes up, the body one strong C, the near paddle braced against the current, eye on you.
"""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from scipy.spatial import cKDTree as KD
GLOW = '#3f8fb8'; X = hexc; TAU = 6.283185
INK, NAVY, SEA, STEEL, MIST, WHITE, CYAN = [X(q) for q in ('#070d1d', '#101f3f', '#1d3a68', '#7f9bb8', '#c3d6e6', '#f7fbff', '#35c3e6')]
YC = 1.30
# ------------------------------------------------ brush strokes: a path, a pressure curve and dry bristles where the brush leaves the skin
def fbm1(x, y, s=0.): return noise3(np.c_[x + s, y, np.full(len(x), s * .37)], 1., 2)
class Stroke:
    """pts: (z, v) on the flank, v from 0 (back) to 1 (belly). w: pressure along the path in metres. dry: where the bristles start to part (0..1)."""
    def __init__(s, pts, w, dry=.6, seed=1., split=9.): s.c = catmull(np.c_[np.array([(z, v * LV) for z, v in pts]), np.zeros(len(pts))], 500)[:, :2]; s.w = PchipInterpolator(np.linspace(0, 1, len(w)), w)(np.linspace(0, 1, 500)); s.T = KD(s.c); s.n = np.gradient(s.c, axis=0); s.n /= np.linalg.norm(s.n, axis=1, keepdims=True); s.dry, s.seed, s.split = dry, seed, split; s.len = np.linalg.norm(np.diff(s.c, axis=0), axis=1).sum()
    def __call__(s, z, v):
        q = np.c_[z, v * LV]; d, j = s.T.query(q, workers=-1); r = q - s.c[j]; sd = r[:, 0] * -s.n[j, 1] + r[:, 1] * s.n[j, 0]; t = j / 499.; w = s.w[j]; x = sd / (w + 1e-6); end = np.where((j == 0) | (j == 499), np.abs((r * s.n[j]).sum(1)), 0.)
        e = np.abs(sd) + end - w * (1 + .05 * (fbm1(t * s.len * 7, x * 0 + s.seed) - .5)); cov = smooth(.0040, -.0040, e)
        br = fbm1(x * s.split * .5, t * s.len * 1.1, s.seed); gate = smooth(s.dry, 1.05, t) * .74 if s.dry < 1 else t * 0; return cov * np.where(gate > 0, smooth(gate - .06, gate + .05, br + .12 * (1 - np.abs(x)) + .10), 1.), t, x
LV = 1.30   # metres of skin from back to belly at the thickest part
class Orca(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N):
        c, hm, ro, em = super()._skin(P, N); w = np.stack([noise3(P + o, 1.5, 2) for o in (0., 9.)], 1) - .5; Q = np.c_[P[:, 0] + .5 * w[:, 0], P[:, 1] * .4, P[:, 2] + .5 * w[:, 1]]; l = .65 * smooth(.20, .0, cracks(Q, .27, 5, .5)[2]) ** 1.6 + .35 * smooth(.22, .0, cracks(Q + 3., .17, 9, .5)[2]) ** 1.6
        l = l * smooth(.15, .85, N[:, 1]); c = mix(c, X('#6fb9e0'), l * .15 * (1 - .85 * smooth(.90, 1.10, P[:, 2])) * (1 - .75 * getattr(s, 'limb', np.zeros(len(c))))); return c, hm + s.rel, np.where(s.cut > .5, .36 - .11 * s.wetf, ro), em
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e      # the wet highlight is painted
K = Orca('water_02'); K.lift = .75; K.alive = .55; K.shade = (.56, .64, .86); b = K.b; B = b.bone
# ------------------------------------------------ the body: nose to tail, z, y, half width, half height
ST = np.array([(1.530, 1.138, .108, .088), (1.430, 1.172, .185, .165), (1.300, 1.232, .258, .262), (1.140, 1.282, .322, .336), (1.000, 1.294, .350, .362), (.880, 1.300, .392, .408), (.520, 1.300, .432, .455), (.080, 1.300, .430, .465), (-.380, 1.300, .360, .425), (-.800, 1.302, .245, .325), (-1.180, 1.310, .140, .215), (-1.480, 1.322, .078, .135), (-1.700, 1.330, .055, .080)])
M_ = 900; q_ = np.linspace(0, len(ST) - 1, M_); from scipy.interpolate import PchipInterpolator as PI
CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = 1.0; K.hc = V(0, YC, 1.16); K.S, K.L = 1.2, 1.; K.nk = [V(0, YC, 1.0)]; K.nb = V(0, YC, .9); K.tail = [V(0, YC, -1.6)] * 2; h = K.h
CENT = [.86, .34, -.18, -.62, -1.02, -1.40]                                              # where each body bone turns
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, CENT[1])); B('body0', 'body1', V(0, YC, CENT[1] + .10))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .20))
B('head', 'body0', V(0, YC, 1.06)); B('jaw', 'head', h(0, -.10, .02)); B('fin', 'body1', V(0, 1.70, -.05))
g_ = np.linspace(0, M_ - 1, 54).astype(int)
for a, c in zip(g_[:-1], g_[1:]):
    z = (CZ[a] + CZ[c]) / 2; bn = 'head' if z > 1.10 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, CY[a], CZ[a]), V(0, CY[c], CZ[c]), CW[a], CW[c], V(0, 1, 0), float((CH[a] + CH[c]) / (CW[a] + CW[c])), .05)
e_, c_ = K._e, K._c
# forms under the skin: melon, beak, cheeks, shoulder and back muscle, the keels of the tail
e_('head', (0, .105, .165), (.200, .172, .205), .08); e_('head', (0, -.165, .385), (.098, .055, .085), .045); e_('head', (.150, -.100, .050), (.115, .120, .170), .09)   # melon, snout, cheek
b.ell('body0', (.250, 1.200, .800), (.150, .190, .260), .12, rot(-14)); b.ell('body1', (.130, 1.640, .260), (.120, .090, .560), .12); b.ell('body3', (.090, 1.500, -.700), (.080, .090, .480), .10); b.ell('body4', (.085, 1.300, -1.150), (.060, .070, .420), .07)
# the seat of the sabre: the back swells and grips the blade
b.slab('body1', V(0, 1.66, .22), V(0, 1.70, -.26), .16, .15, V(0, 1, 0), .62, .12)
# the head: a quiet dark brow over a small eye, the mouth line that runs back and lifts under it
EY = V(.300, -.064, .042); b.ell('head', h(.262, -.058, .036), (.062, .046, .066), .035); b.cut('head', h(.352, -.064, .056), np.array([.036, .026, .046]), .026, rot(0, 24, 0))
K.nz = .46; K.nos = []; K.mouth(-.156, .070, .47, .0062, .34, 10., 0.)
c_('jaw', (0, -.235, -.02), (0, -.232, .345), .125, .088, .07)
K.look('calm', at=tuple(EY), look=(.89, .03, .45), size=.061, top='#1a78a8', low='#c8ffff', tilt=7, lid=0)
E_ = K.dec[-1]; tp = E_['shape'][:int(np.argmax(E_['shape'][:, 0])) + 1]; tc = catmull(np.c_[tp, tp[:, 0] * 0], 13)[:, :2] + V(0, .16); tq = K.drop(b.arrays(), E_['o'] + (E_['u'] * tc[:, :1] + E_['v'] * tc[:, 1:]) * E_['z'], E_['d']); tr = np.interp(np.linspace(0, 1, 13), [0, .3, .65, 1], [.003, .0085, .0095, .004])
for i in range(12): b.cap('head', tq[i] - E_['d'] * tr[i] * .30, tq[i + 1] - E_['d'] * tr[i + 1] * .30, tr[i], tr[i + 1], .013)
# ------------------------------------------------ paddles and flukes: thick front edge, thin back edge, one solid with the body
def paddle(n, parent, C_, W_, nrm, flat, bones, k0=.09):
    P = catmull([V(*q) for q in C_], 25); w = PI(np.linspace(0, 1, len(W_)), W_)(np.linspace(0, 1, 25)); names = [n + 'abc'[i] for i in range(bones)]; par = parent
    for i, q in enumerate(names): K.pair(q, par, P[int(24 * i / bones)]); par = q
    for i in range(24): T = unit(P[i + 1] - P[i]); m = V(*nrm); m = unit(m - T * (m @ T)); b.slab(names[min(bones - 1, i * bones // 24)] + 'R', P[i], P[i + 1], w[i], w[i + 1], m, flat * (1.5 - .9 * i / 24), k0 if i < 3 else .02)
    return P, w
PF, PW = paddle('pf', 'body0', [(.270, 1.060, .640), (.480, .895, .610), (.735, .705, .485), (.950, .555, .265), (1.065, .480, .015)], [.130, .180, .255, .232, .035], (.42, .80, .22), .20, 2)
FP, FW = paddle('fl', 'body5', [(.010, 1.330, -1.640), (.230, 1.340, -1.740), (.520, 1.362, -1.930), (.800, 1.395, -2.200)], [.120, .170, .130, .012], (0, 1, .04), .17, 1, .05)
K.freeze()
def fine(P_, W_): t = np.linspace(0, 24, 721); return np.stack([PI(range(25), P_[:, i])(t) for i in range(3)], 1), PI(range(25), W_)(t)
PFf, PWf = fine(PF, PW); FPf, FWf = fine(FP, FW)
def on(z, v): a = v * np.pi; zc = V(0, float(atz(z, CY)), z); return K.hit(zc, V(np.sin(a), np.cos(a) * float(atz(z, CH) / atz(z, CW)), 0), .9)
# ------------------------------------------------ smooth plates, grown and few: the war mark over the eye and three at the shoulder
eyed = lambda P: np.hypot((P[:, 2] - (K.hc[2] + EY[2]) + .000) / .052, (P[:, 1] - (K.hc[1] + EY[1]) - .000) / .036)   # distance to the eye, 1 on the dark ring round it
def skin(z, v):
    """Many points of the skin at once: where (z, v) of the flank map lies on the finished body, and its normal."""
    a = v * np.pi; o = np.c_[z * 0, atz(z, CY), z]; d = unit3(np.c_[np.sin(a), np.cos(a) * atz(z, CH) / atz(z, CW), z * 0]); lo, hi = np.full(len(z), .04), np.full(len(z), .75); t = np.linspace(.04, .75, 36); f = np.stack([field(K.base, o + d * q) for q in t], 1); i = np.argmax(f > 0, 1); lo, hi = t[np.maximum(i - 1, 0)], t[i]
    for _ in range(12): m = (lo + hi) / 2; g = field(K.base, o + d * m[:, None]) > 0; hi = np.where(g, m, hi); lo = np.where(g, lo, m)
    p = o + d * hi[:, None]; return p, grads(K.base, p)
def shell(st, pal, lift, i0=6, i1=493, n=44, m=13, bone='body0', e=2.6):
    """A plate that follows the skin exactly under a painted stroke, swells in the middle and sinks into the skin all round. Paint gets t (along) and u (across)."""
    js = np.linspace(i0, i1, n).astype(int); xs = np.sin(np.linspace(-1, 1, m) * np.pi / 2); f = np.repeat(np.arange(n) / (n - 1), m); x = np.tile(xs, n); jj = np.repeat(js, m); q = st.c[jj] + np.c_[-st.n[jj, 1], st.n[jj, 0]] * (x * st.w[jj] * 1.02)[:, None]
    p, nn = skin(q[:, 0], q[:, 1] / LV); v = p + nn * (lift * smooth(0, .16, f) * smooth(1., .78, f) * (1 - np.abs(x) ** e) - .0035 * np.abs(x) ** 8 - .003 * ((f <= 0) | (f >= 1)) - .032 * smooth(1.42, 1.14, eyed(p)))[:, None]
    v = np.array(v); i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); f = np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if g[:, 0].sum() > 0 else f[:, ::-1]; t = js / 499.
    K.parts.append(((v, f, np.c_[np.repeat(t, m) * .999 + 2 * K.T(pal), np.tile(xs * .5 + .5, n)]), 8, bone, True))
MARK = Stroke([(1.318, .506), (1.232, .476), (1.110, .424), (.945, .362), (.750, .312), (.545, .284)], [.0012, .015, .048, .062, .038, .003], .72, 3., 5.); K.pal('mark', ['#ffffff']); shell(MARK, 'mark', .015, 14, 493, bone='head')
PLATE = [Stroke(q, [.004, .046 * k_, .068 * k_, .060 * k_, .036 * k_, .003], 2., 4.) for q, k_ in (([(.850, .432), (.710, .404), (.490, .364), (.270, .328), (.040, .306)], .96), ([(.880, .526), (.735, .497), (.530, .456), (.305, .414), (.100, .390)], .90), ([(.880, .610), (.765, .586), (.600, .549), (.425, .510), (.270, .488)], .64))]
K.pal('plate', ['#14294f']); [shell(q, 'plate', .021) for q in PLATE]
# ------------------------------------------------ the sabre
def loft(L, T, th, pal, bone, M=54, N_=22, groove=None):
    """A blade between a front and a back edge: lens section with keen edges. Paint gets t (root to tip) and u (front to back)."""
    s = np.linspace(0, 1, M) ** .92; A_, B_ = [catmull(np.array(q, float), 400)[(s * 399).astype(int)] for q in (L, T)]; c = .5 - .5 * np.cos(np.linspace(0, np.pi, N_)); B_ = B_ + (A_ - B_) * sum(d_ * np.exp(-((s - s0) / w_) ** 2) for s0, w_, d_ in ((.300, .020, .16), (.445, .013, .10)))[:, None]
    P = A_[:, None] + (B_ - A_)[:, None] * c[None, :, None]; hh = th * np.interp(s, [0, .25, .7, 1], [1., .80, .42, .10])[:, None] * (4 * c * (1 - c))[None] ** .62; hh = hh * (1 - .34 * np.exp(-((c - .34) / .075) ** 2)[None] * smooth(.03, .12, s)[:, None] * smooth(.88, .70, s)[:, None]); hh[-1] = .0008; hh = np.maximum(hh, .0008); n = V(1, 0, 0)
    v = np.concatenate([(P + n * hh[..., None]).reshape(-1, 3), (P - n * hh[..., None]).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(M - 1), np.arange(N_ - 1), indexing='ij'); a = (i * N_ + j).ravel(); f = np.concatenate([np.c_[a, a + N_, a + 1], np.c_[a + N_, a + N_ + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if g[:, 0].sum() > 0 else f[:, ::-1]
    K.parts.append(((v, np.concatenate([f, f[:, ::-1] + M * N_]), np.c_[np.tile(np.repeat(s, N_), 2) * .999 + 2 * K.T(pal), np.tile(np.tile(c, M), 2)]), 8, bone, False)); return A_, B_
def navy(P, N):
    """The dark of the back: ink on top, sea blue where light slides down the side, long soft brush hairs that follow the body."""
    up = N[:, 1] * .55 + .45 * np.clip((P[:, 1] - 1.1) / .7, -1, 1); st_ = noise3(P * V(5.5, 5.5, .8), 1.5, 3) - .5; c = mix(NAVY, INK, smooth(.05, .75, up + st_ * .5)); c = mix(c, SEA, smooth(.25, -.35, up + st_ * .4) * .55); return c * (1 + .34 * st_)[:, None]
K.pal('sabre', ['#101f3f'])
def crest(x):
    """One running wave after the other, steep in front, long behind: the hamon."""
    x = x % 1; return np.where(x < .68, smooth(0, .68, x), 1 - smooth(.68, 1., x) ** 1.0) + .18 * np.exp(-((x - .74) / .06) ** 2)
def sabre(t, u, P, N):
    st_ = noise3(np.c_[u * 26, t * 3.2, u * 0], 1., 3) - .5; c = mix(INK, NAVY, smooth(.05, .5, t)); c = mix(c, SEA, smooth(.25, 1., t) * .55); c = c * (1 + .5 * st_)[:, None]; gv = np.exp(-((u - .34) / .05) ** 2) * smooth(.05, .14, t) * smooth(.88, .72, t); c = mix(c, INK, gv * .55)
    hb = (.085 + .070 * crest(t * 9.5 + .1)) * smooth(-.02, .14, t) * np.interp(t, [0, .75, 1], [1, 1.15, 1.9]); d = u - hb; ed = smooth(.010, -.010, d); eg = mix(mix(STEEL, MIST, smooth(.10, -.0, u)), WHITE, smooth(.034, .012, u)); eg = eg * (1 + .22 * st_)[:, None]; c = mix(c, eg, ed); ln = np.exp(-(d / .008) ** 2) * smooth(.06, .14, t); c = mix(c, WHITE, ln * .75); mi = np.exp(-np.clip(d, 0, 9) / .045) * smooth(.06, .2, t); c = mix(c, STEEL, mi * .20 * (d > 0))
    bk = smooth(.965, .985, u) * smooth(.05, .2, t); c = mix(c, STEEL, bk * .8); return c, -.0015 * gv, np.full(len(t), .40), c * (.05 * ed)[:, None]
SL, SB = loft([(0, 1.585, .400), (0, 1.900, .285), (0, 2.260, .110), (0, 2.640, -.150), (0, 3.000, -.560)], [(0, 1.585, -.420), (0, 1.880, -.330), (0, 2.200, -.300), (0, 2.600, -.380), (0, 3.000, -.560)], .078, 'sabre', 'fin'); K.pals['sabre']['fn'] = sabre
# ------------------------------------------------ teeth: a few, small, rooted behind the lip
K.pal('tooth', ['#d9d2bd', '#fffdf4'])
def outer(y, z):
    "The outermost skin at height y, seen from the side (the mouth is hollow, so look from outside)."
    x = np.linspace(.50, .02, 400); f = field(K.base, np.c_[x, x * 0 + y, x * 0 + z]); return V(x[np.argmax(f < 0)], y, z)
def fang(z, L_, r):
    y = K.my(h(0, 0, z)[None])[0]; q = lambda dy, o: (lambda a: a + unit(grads(K.base, a[None])[0] * V(1, 0, 1)) * o)(outer(y + dy, h(0, 0, z)[2])); at = lambda dy, o: q(max(abs(dy), .013) * np.sign(dy), o) * V(1, 0, 1) + V(0, y + dy, 0); K.hard2([at(.020, -.026), at(.007, -.0165), at(-.007, -.0030), at(-.020, .0030), at(-L_, .0022) + V(0, 0, -.004)], np.array([r, r, r * .94, r * .62, r * .10]), 'tooth', 'head', n=9, seg=10, up=(0, 0, 1))
for z in np.linspace(.360, .165, 5): fang(z, .034, .0122)
# ------------------------------------------------ the tide: one current that leaves the painted wave, crosses the back, dives under and rises at the shoulder
TN, TK = 150, 15
def tide():
    t = np.linspace(0, 1, TN); kn = lambda *q: PI([a for a, _ in q], [c for _, c in q])(t); ph = np.radians(kn((0, -84), (.16, 0), (.38, 92), (.62, 180), (.82, 256), (1, 296))); z = kn((0, -.98), (.16, -1.12), (.38, -.94), (.62, -.50), (.82, -.10), (1, .28)); gap = kn((0, .004), (.12, .050), (.30, .120), (.62, .170), (.82, .210), (1, .310)); W_ = kn((0, .010), (.14, .075), (.38, .140), (.64, .205), (.84, .225), (.95, .185), (1, .110)); tw = np.radians(kn((0, 0), (.3, -12), (.62, 6), (.84, 16), (.94, 40), (1, 78)))
    rw, rh = atz(z, CW), atz(z, CH); sn, cs = -np.sin(ph), np.cos(ph); n = unit3(np.c_[sn / rw, cs / rh, z * 0]); C = np.c_[sn * rw, atz(z, CY) + cs * rh, z] + n * gap[:, None]; T = unit3(np.gradient(C, axis=0)); n = unit3(n - T * (n * T).sum(1, keepdims=True)); s = np.cross(T, n); s = s * np.where(s[:, 2:] < 0, -1, 1); a = np.cos(tw)[:, None]; c_ = np.sin(tw)[:, None]; S_ = s * a + n * c_; N_ = n * a - s * c_
    x = np.linspace(-1, 1, TK); rip = .012 * np.sin(t[:, None] * 34 + x[None] * 2.2) * smooth(0, .2, t)[:, None]; sc = (crest(t * 19) * .42 * smooth(.05, .5, t))[:, None] * smooth(.35, 1., x)[None]; P = C[:, None] + (S_[:, None] + T[:, None] * (.35 * sc)[..., None]) * ((x[None] + sc) * W_[:, None])[..., None] + N_[:, None] * ((.32 * x[None] ** 2 * W_[:, None]) + rip)[..., None]; hh = (.004 + .20 * W_[:, None] * (1 - x[None] ** 2) ** .8 * .7); return t, x, P, N_, S_, C, W_, hh, T
Tt, Tx, TP, Tn, Ts, TC, TW, Th, TT = tide(); K.pal('foam', ['#e6f8fc', '#ffffff', '#ffffff'], glow=(.16, .22))
def tidemesh():
    m = TN * TK; v = np.concatenate([(TP + Tn[:, None] * Th[..., None]).reshape(-1, 3), (TP - Tn[:, None] * Th[..., None]).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(TN - 1), np.arange(TK - 1), indexing='ij'); a = (i * TK + j).ravel(); f = np.concatenate([np.c_[a, a + TK, a + 1], np.c_[a + TK, a + TK + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * np.repeat(Tn, TK, 0)[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.repeat(Tt, TK), np.tile(Tx * .5 + .5, TN)]; return v, np.concatenate([f, f[:, ::-1] + m]), np.r_[np.c_[uv[:, 0] * .996 + .002, uv[:, 1] * .47 + .015], np.c_[uv[:, 0] * .996 + .002, uv[:, 1] * .47 + .515]]
def tideimage(S1=1536, S2=512):
    y, x = np.mgrid[0:S2, 0:S1]; t = (x / (S1 - 1)).ravel(); q = (((y / (S2 - 1)) * 2) % 1).ravel(); q = np.clip((q - .03) / .94, 0, 1); L_ = 5.2; e = 1 - 2 * np.abs(q - .5); wv = noise3(np.c_[t * L_ * 3.2, q * 2.2, t * 0], 1., 3) - .5
    c = ramp(['#0f5f96', '#1d8fc0', '#46c8e4', '#a6f0f8'], .30 + .55 * q + wv * .5); fl = np.abs(((q + .10 * np.sin(t * 17) + wv * .22) * 6) % 1 - .5) * 2; ln = smooth(.80, .97, fl) * smooth(.02, .15, t); al = .50 + .10 * smooth(.2, .8, q) + .30 * ln * .8; c = mix(c, X('#d5fbff'), ln * .62)
    # foam: a torn lace along the leading edge and a thin hem on the other, more of it as the current rises
    n1 = noise3(np.c_[t * L_ * 9, q * 9, t * 0 + 3], 1., 4); wd = .10 + .16 * smooth(.62, 1., t) + .07 * crest(t * 21); fo = smooth(.02, -.02, (1 - q) - wd * (.55 + .9 * n1)); fo = np.maximum(fo, smooth(.02, -.02, q - .16 * np.clip(n1 - .46, 0, 1) - .008)); lace = smooth(.030, .012, np.abs(n1 - .5)) * smooth(.34, 0, (1 - q) - wd) * .8; fo = np.maximum(fo, lace); fo = np.maximum(fo, smooth(.955, .985, t)); c = mix(c, WHITE, fo); al = np.maximum(al, fo * .97); al = al * smooth(.0, .06, t) * lerp(.45, 1., smooth(.0, .30, q))
    em = c * (.14 + .08 * fo)[:, None]; r = lambda a: a.reshape(S2, S1, -1); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8); return Image.fromarray(np.dstack([im(srgb(r(c))), im(r(al))[..., 0]]), 'RGBA'), Image.fromarray(im(srgb(r(em))))
# foam fingers on the rising crest, each one hooks over in the direction of the current, and the drops it throws
for i in range(10):
    f = i / 9; j = int(lerp(.80, .990, f) * (TN - 1)); p = TP[j, -1]; d = unit(TT[j] * 1.1 + Ts[j] * .50); o = Tn[j]; L_ = (.10 + .09 * np.sin(f * 2.8)) * (1. if i % 2 else .55); K.hard2([p - Ts[j] * .085 - d * .03, p + d * L_ * .22 + o * L_ * .02, p + d * L_ * .72 + o * L_ * .20, p + d * L_ * .92 + o * L_ * .52], np.array([.010, .021, .012, .0010]) * (.7 + .4 * f), 'foam', 'body1', False, up=tuple(o), n=11, seg=7)
rg = np.random.default_rng(4)
for i in range(11): j = int(rg.uniform(.86, 1.) * (TN - 1)); K.ball(TP[j, -1] + TT[j] * rg.uniform(.10, .30) + Ts[j] * rg.uniform(.02, .22) + Tn[j] * rg.uniform(.04, .20), rg.uniform(.006, .015), 'foam', 'body1', False)
# ------------------------------------------------ the painted body
WAVE = catmull(np.c_[np.array([(.30, 1.10), (.16, .800), (-.10, .660), (-.38, .530), (-.66, .425), (-.92, .368), (-1.12, .385), (-1.235, .480), (-1.225, .575), (-1.175, .600), (-1.165, .530), (-1.105, .475), (-1.010, .478), (-.945, .545), (-.955, .645), (-1.05, .730), (-1.24, .790), (-1.50, .815), (-1.72, .80), (-1.80, 1.10)]), np.zeros(20)], 420)[:, :2]
SADDLE = Stroke([(-.300, .105), (-.440, .200), (-.680, .235), (-.940, .215), (-1.220, .150)], [.030, .078, .074, .046, .010], .52, 7., 11.)
FLOW1 = Stroke([(.560, .640), (.260, .600), (-.050, .500), (-.360, .395), (-.700, .315), (-1.080, .290), (-1.400, .330)], [.004, .017, .024, .024, .020, .013, .003], .55, 2., 6.)
FLOW2 = Stroke([(.480, .715), (.200, .690), (-.080, .590), (-.360, .475), (-.640, .372), (-.900, .318)], [.002, .009, .012, .012, .009, .002], .55, 5., 4.)
RIB = [Stroke([(.02 - d * .4, .99 - d * .3), (-.16 - d, .800 + d * .25), (-.42 - d * .9, .660 + d * .35), (-.70 - d * .6, .545 + d * .42), (-.90 - d * .1, .470 + d * .30)], [.002, .012, .013, .010, .002], .62, 11. + i, 4.) for i, d in enumerate((.0, .115, .225))]
SCAR = [Stroke([(.62 - .03 * i, .115 + .035 * i), (.50 - .03 * i, .165 + .035 * i), (.36 - .02 * i, .190 + .038 * i)], [.0015, .0062 - .0012 * i, .0012], 2.) for i in range(3)]
def plate(t, u, P, N):
    ax = np.abs(2 * u - 1); st_ = noise3(np.c_[u * 9, t * 2.2, P[:, 2] * 3], 1., 3) - .5; c = mix(INK, SEA, smooth(.0, .95, t)) * (1 + .5 * st_)[:, None]; c = mix(c, X('#3f6fa6'), np.exp(-(ax / .10) ** 2) * smooth(.1, .4, t) * smooth(1, .7, t) * .35); rim = smooth(.70, .80, ax) * smooth(.02, .16, t); c = mix(c, mix(STEEL, MIST, smooth(.8, 1., ax)), rim * .92); return c, .0010 * rim, np.full(len(t), .36), c * 0
def markp(t, u, P, N): ax = np.abs(2 * u - 1); c = mix(WHITE, MIST, smooth(.80, 1., ax) * .55 + .10 * smooth(.5, 1., t)); return c, -.0008 * np.exp(-((ax - .72) / .05) ** 2) * smooth(.40, .5, t) * smooth(1., .9, t), np.full(len(t), .34), c * .02
K.pals['plate']['fn'] = plate; K.pals['mark']['fn'] = markp
HSCAR = [Stroke([(1.465 - .035 * i, .300 + .034 * i), (1.375 - .035 * i, .338 + .036 * i), (1.265 - .030 * i, .352 + .040 * i)], [.0010, .0044 - .0009 * i, .0008], 2.) for i in range(3)]
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w, hh, yc = atz(z, CW), atz(z, CH), atz(z, CY); v = np.arctan2(x / w, (y - yc) / hh) / np.pi; r = np.hypot(x / w, (y - yc) / hh); limb = smooth(1.22, 1.42, r) * smooth(1.12, 1.02, z); fluke = smooth(-1.62, -1.70, z) * smooth(.06, .14, x); limb = np.maximum(limb, fluke); body = 1 - limb; c = navy(P, N); rel = np.zeros(n)
    # white: chin and throat up to the mouth line, a narrow band between the paddles, then the breaking wave on the flank
    lip = (K.my(P) - yc); vm = np.arctan2(x / w, lip / hh) / np.pi; vb = np.interp(z, [.10, .30, .50, .72, .92, 1.08, 1.18, 1.30], [.770, .822, .838, .800, .720, .655, .612, .590]); up = smooth(1.20, 1.29, z); s1 = np.where(up > .5, (lip + .000) - (y - yc), (v - lerp(vb, vm, up)) * LV * hh / .46); s1 = np.where(z < .10, -1., s1); s2 = -poly(z, v * LV, WAVE * V(1, LV)); sd = np.maximum(s1, s2); wm = smooth(-.0045, .0045, sd) * body
    fo = noise3(P, 7., 3); wc = mix(WHITE, MIST, smooth(.75, 1.05, v + (fo - .5) * .2) * .75); wc = mix(wc, X('#e9e4dc'), smooth(.60, .85, v) * smooth(.9, .75, v) * .22); c = mix(c, wc, wm)
    for R in RIB: a, t, _ = R(z, v); c = mix(c, mix(STEEL, X('#4f86b4'), t), a * wm * .85)
    sh = np.exp(-(np.clip(sd, 0, 9) / .030)) * wm; c = mix(c, X('#a9c4da'), sh * .55); out = np.exp(-(np.clip(-sd, 0, 9) / .020)) * (1 - wm) * body * smooth(-1.65, -1.5, z); c = c * (1 - .55 * out)[:, None]
    a, t, xs = SADDLE(z, v); c = mix(c, mix(STEEL, X('#5b7ea3'), smooth(.2, 1., t)) * (1 + .25 * (fo - .5))[:, None], a * (1 - wm) * body * .92)
    pd, pj = KD(PFf).query(A); clear = smooth(1.05, 1.45, pd / np.maximum(PWf[pj], .10)); a, t, _ = FLOW1(z, v); a = a * clear; c = mix(c, STEEL, a * (1 - wm) * body * .90); a, t, _ = FLOW2(z, v); a = a * clear; c = mix(c, CYAN * .75, a * (1 - wm) * body * .85)
    a, t, xs = MARK(z, v); ed = eyed(A); mk = a * body * smooth(1.06, 1.18, ed); c = c * (1 - .18 * smooth(1.6, .8, ed) * body)[:, None]; c = mix(c, WHITE * (1 - .10 * np.clip(np.abs(xs), 0, 1))[:, None], mk); rel += -.0010 * smooth(.75, 1.05, np.abs(xs)) * smooth(1.5, 1.05, np.abs(xs)) * (t > .02) * (t < .9)
    for R in []:
        a, t, xs = R(z, v); a = a * body; ax = np.abs(xs); pc = mix(NAVY, SEA, smooth(.0, 1., t) * .8) * (1 + .22 * (fo - .5))[:, None]; pc = mix(pc, STEEL, smooth(.74, .86, ax) * smooth(.0, .14, t) * .90); c = mix(c, pc, a); c = c * (1 - .5 * np.exp(-((ax - 1.06) / .07) ** 2) * (t > .01) * (t < .97) * body)[:, None]
    for R in SCAR + HSCAR: a, t, _ = R(z, v); c = mix(c, X('#9fb0c4'), a * body * .72); rel -= .0020 * a * body
    # head: a fold where the neck begins, the blowhole, the long wet shine over the forehead
    nk = z - (1.010 - .16 * (v - .45)); fold = np.exp(-(nk / .020) ** 2) * smooth(.40, .54, v) * smooth(.84, .68, v) * body; rel -= .0050 * fold; c = c * (1 - .20 * fold)[:, None]; bh = np.exp(-(((z - 1.120 - 6. * x * x) / .007) ** 2)) * smooth(.045, .030, x) * (y > 1.4); rel -= .006 * bh; c = mix(c, INK * .6, bh * .9)
    hd = smooth(.98, 1.12, z) * body; K.wetf = hd * smooth(.62, .30, v); br_ = fbm1(z * 5, v * 34, 4.); wet = np.exp(-((v - .235 - .05 * (z - 1.2)) / .045) ** 2) * smooth(1.10, 1.24, z) * smooth(1.56, 1.42, z) * smooth(.15, .85, br_) + .6 * np.exp(-((v - .335) / .018) ** 2) * smooth(1.20, 1.28, z) * smooth(1.48, 1.38, z) * smooth(.2, .8, br_); c = mix(c, X('#7fa6cf'), wet * hd * (1 - wm) * (1 - a) * .20)
    # paddles and flukes: dark, a steel brush edge along the front, faint finger bones; the flukes are white below
    if (limb > .01).any():
        m = limb > .01; pf = m & (z > -.6); d, j = KD(PFf).query(A[pf]); i2 = np.clip(j, 5, 715); T = unit3(PFf[i2 + 5] - PFf[i2 - 5]); ch = unit3(np.cross(T, np.cross(V(0, 0, 1), T))); s_ = ((A[pf] - PFf[j]) * ch).sum(1) / np.maximum(PWf[j], .05); tt = j / 720; cc = navy(P[pf], N[pf]); fr = smooth(.70, .93, s_ + .10 * (fbm1(tt * 9, s_ * 2, 3.) - .5)); cc = mix(cc, STEEL, fr * smooth(.36, .62, tt) * .85); bo = np.max([np.exp(-((s_ - o - .10 * tt) / .045) ** 2) for o in (-.62, -.22, .18, .52)], 0) * smooth(.25, .45, tt) * smooth(1.02, .8, tt); cc = mix(cc, SEA, bo * .55); c[pf] = mix(c[pf], cc, limb[pf]); rel[pf] += .0030 * bo * limb[pf]
        fl = m & (z <= -.6); d, j = KD(FPf).query(A[fl]); s_ = (A[fl][:, 2] - FPf[j][:, 2]) / np.maximum(FWf[j], .02); tt = j / 720; cc = mix(navy(P[fl], N[fl]), SEA, .55) * 1.10; un = smooth(.05, -.30, N[fl][:, 1]) * smooth(.95, .72, np.abs(s_)); cc = mix(cc, wc[fl], un); fr = smooth(.62, .9, s_ + .1 * (fbm1(tt * 9, s_, 8.) - .5)); cc = mix(cc, STEEL, fr * smooth(.12, .4, tt) * .85); c[fl] = mix(c[fl], cc, limb[fl])
    mc = np.hypot((z - K.hc[2] - .084) * .7, y - K.my(P)); c = mix(c, INK, smooth(.030, .010, mc) * .85)
    K.rel = rel; K.limb = limb; K.cut = np.maximum(wm, 0) * 0 + 1; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """A real orca eye: small, dark and wet; a deep blue iris almost filled by its pupil, one soft point of light."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = .04, -.06, .64; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); fb = .5 + .5 * np.sin(a * 40 + 4 * np.sin(a * 5) + r * 3)
    I = ramp([X('#2f7fc0'), X('#2a74b8'), X('#1c5596'), X('#103564'), X('#071630')], np.clip(r, 0, 1).ravel() ** 1.1).reshape(*n, 3); I = I * (.78 + .36 * fb * smooth(.45, .75, r))[..., None]; I = mix(I, X('#5fb6e8'), smooth(.05, -.50, dy) * smooth(1., .6, r) * .55); W = mix(np.broadcast_to(X('#0f1f38'), I.shape), X('#060c1a'), smooth(1., 1.6, r)); c = mix(W, I, smooth(1.03, .96, r))
    pm = smooth(1.05, .93, np.hypot(dx / .365, (dy + .01) / .315)); c = mix(c, X('#01040a'), pm); sh = smooth(-.34, -.02, d) * smooth(-.10, .25, y); c = c * (1 - .55 * sh)[..., None]; e = c * (smooth(1.0, .55, r) * (1 - pm) * (1 - .75 * sh))[..., None] * .35
    h1 = smooth(1.25, .55, np.hypot(dx + .15, (dy - .15) * 1.1) / .095); c = mix(c, V(.92, .97, 1), h1 * .95); e = mix(e, V(.92, .97, 1), h1 * .6); inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#050b18'), c.shape), c, inn); e = e * inn[..., None]; return np.dstack([c, smooth(.012, -.012, d - .035)]), e
hero.eye_paint = iris
K.coat('#0a1226', '#14274a', '#f7fbff', 'slick', .05, relief=.06, tone=.0, bellyw=.5, mouthc='#3a1420', rough=.42, marks=[coat])
# ------------------------------------------------ every part of the body bends on one smooth line, and the water is its own see-through skin
WG0 = kit.write_glb
def chainw(z): e = [(.98, .20), (.10 + .50, .22), (.06, .24), (-.40, .20), (-.82, .18), (-1.22, .16)]; g = [smooth(q - w, q + w, z) for q, w in e]; names = ['head', 'body0', 'body1', 'body2', 'body3', 'body4', 'body5']; o = []; left = np.ones(len(z)); [(o.append(left * gi), left := left * (1 - gi)) for gi in g]; o.append(left); return names, np.stack(o, 1)
def write(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy(); names, _ = chainw(v[:2, 2]); ii = [bi[q] for q in names]; fi = bi['fin']; fin = w[:, fi] > .5; w[fin, bi['body1']] += w[fin, fi]; w[fin, fi] = 0; s = np.clip((v[:, 1] - 1.70) / 1.3, 0, 1); z = np.where(fin, np.clip(v[:, 2], lerp(-.42, -.12, s), lerp(.40, -.02, s)), v[:, 2]); t = w[:, ii].sum(1, keepdims=True); w[:, ii] = t * chainw(z)[1]
    m = fin & (s > .02); up = (smooth(.0, .5, s) * .999)[m]; w[m, :] *= (1 - up)[:, None]; w[m, fi] += up
    for n in ('pfa', 'fla'):   # shoulders and tail root spread like muscle
        jt = np.array(bones[bi[n + 'R']][2], float) + V(.05, 0, 0); far = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - jt, axis=1); near = np.nonzero(far < .46)[0]; g = np.unique(np.floor(v[near] / .022).astype(int), axis=0, return_index=True)[1]; Q_ = v[near][g]; wu = w[near][g]; dd, kk = KD(Q_).query(Q_, k=24); gk = np.exp(-(dd / .045) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(.44, .24, far[near][g])[:, None]
        for _ in range(12): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
        dd, kk = KD(Q_).query(v[near], k=8); gk = np.exp(-(dd / .018) ** 2) + 1e-9; gk /= gk.sum(1, keepdims=True); w[near] = lerp(w[near], (wu[kk] * gk[..., None]).sum(1), smooth(.46, .40, far[near])[:, None])
    parts[0]['w'] = w; tv, tf, tuv = tidemesh(); tw = np.zeros((len(tv), len(bones)), np.float32); tw[:, ii] = chainw(tv[:, 2])[1]; col, em = tideimage(); water = dict(name='water', v=tv, n=normals(tv, tf), uv=tuv, f=tf, w=tw, color=col, emit=em, rough=.22, double=False); parts = [parts[0], water] + parts[1:]; WG0(path, bones, parts, **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit.write_glb = write
K.pose = dict(root=[.02, 0, .16], body0=[-.16, .16, 0], head=[-.08, .24, .04], body2=[.20, -.10, 0], body3=[.32, -.16, 0], body4=[.40, .10, .04], body5=[.42, .45, .04], flaR=[-.10, 0, .14], flaL=[-.10, 0, -.14], pfaR=[0.3, -0.19, -0.13], pfbR=[.08, 0, -.10], pfaL=[.05, .15, -.38], pfbL=[0, 0, -.10], jaw=[-.018, 0, 0])
K.save(res=.0072, tris=88000)
