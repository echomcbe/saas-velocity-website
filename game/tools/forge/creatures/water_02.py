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
    def __init__(s, pts, w, dry=.6, seed=1., split=9.): s.c = catmull(np.c_[np.array([(z, v * LV) for z, v in pts]), np.zeros(len(pts))], 500)[:, :2]; s.w = np.interp(np.linspace(0, 1, 500), np.linspace(0, 1, len(w)), w); s.T = KD(s.c); s.n = np.gradient(s.c, axis=0); s.n /= np.linalg.norm(s.n, axis=1, keepdims=True); s.dry, s.seed, s.split = dry, seed, split; s.len = np.linalg.norm(np.diff(s.c, axis=0), axis=1).sum()
    def __call__(s, z, v):
        q = np.c_[z, v * LV]; d, j = s.T.query(q, workers=-1); r = q - s.c[j]; sd = r[:, 0] * -s.n[j, 1] + r[:, 1] * s.n[j, 0]; t = j / 499.; w = s.w[j]; x = sd / (w + 1e-6); end = np.where((j == 0) | (j == 499), np.abs((r * s.n[j]).sum(1)), 0.)
        e = np.abs(sd) + end - w * (1 + .05 * (fbm1(t * s.len * 7, x * 0 + s.seed) - .5)); cov = smooth(.0040, -.0040, e)
        br = fbm1(x * s.split * .5, t * s.len * 1.1, s.seed); gate = smooth(s.dry, 1.05, t) * .74; return cov * np.where(gate > 0, smooth(gate - .06, gate + .05, br + .12 * (1 - np.abs(x)) + .10), 1.), t, x
LV = 1.30   # metres of skin from back to belly at the thickest part
class Orca(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): c, hm, ro, em = super()._skin(P, N); f = getattr(s, 'fr', 0.); return c, hm + s.rel, np.where(s.cut > .5, .36, ro), em
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e      # the wet highlight is painted
K = Orca('water_02'); K.lift = .75; K.alive = .55; b = K.b; B = b.bone
# ------------------------------------------------ the body: nose to tail, z, y, half width, half height
ST = np.array([(1.700, 1.235, .100, .098), (1.600, 1.250, .182, .175), (1.440, 1.275, .262, .262), (1.220, 1.295, .325, .335), (.920, 1.300, .385, .400), (.520, 1.300, .432, .455), (.080, 1.300, .430, .465), (-.380, 1.300, .360, .425), (-.800, 1.302, .245, .325), (-1.180, 1.310, .140, .215), (-1.480, 1.322, .078, .135), (-1.700, 1.330, .055, .080)])
M_ = 900; q_ = np.linspace(0, len(ST) - 1, M_); from scipy.interpolate import PchipInterpolator as PI
CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = 1.0; K.hc = V(0, YC, 1.26); K.S, K.L = 1.2, 1.; K.nk = [V(0, YC, 1.0)]; K.nb = V(0, YC, .9); K.tail = [V(0, YC, -1.6)] * 2; h = K.h
CENT = [.86, .34, -.18, -.62, -1.02, -1.40]                                              # where each body bone turns
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, CENT[1])); B('body0', 'body1', V(0, YC, CENT[1] + .10))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .20))
B('head', 'body0', V(0, YC, 1.06)); B('jaw', 'head', h(0, -.10, .02)); B('fin', 'body1', V(0, 1.70, -.05))
g_ = np.linspace(0, M_ - 1, 54).astype(int)
for a, c in zip(g_[:-1], g_[1:]):
    z = (CZ[a] + CZ[c]) / 2; bn = 'head' if z > 1.10 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, CY[a], CZ[a]), V(0, CY[c], CZ[c]), CW[a], CW[c], V(0, 1, 0), float((CH[a] + CH[c]) / (CW[a] + CW[c])), .05)
e_, c_ = K._e, K._c
# forms under the skin: melon, beak, cheeks, shoulder and back muscle, the keels of the tail
e_('head', (0, .115, .150), (.195, .165, .200), .10); e_('head', (0, -.055, .415), (.115, .070, .090), .06); e_('head', (.165, -.100, .060), (.110, .125, .190), .09)
b.ell('body0', (.250, 1.200, .800), (.150, .190, .260), .12, rot(-14)); b.ell('body1', (.130, 1.640, .260), (.120, .090, .560), .12); b.ell('body3', (.090, 1.500, -.700), (.080, .090, .480), .10); b.ell('body4', (.085, 1.300, -1.150), (.060, .070, .420), .07)
# the seat of the sabre: the back swells and grips the blade
b.slab('body1', V(0, 1.66, .22), V(0, 1.70, -.26), .16, .15, V(0, 1, 0), .62, .12)
# the head: a quiet dark brow over a small eye, the mouth line that runs back and lifts under it
EY = V(.288, .012, .055); b.cut('head', h(.345, .008, .070), np.array([.050, .046, .078]), .050, rot(0, 14, 0))
K.nz = .47; K.nos = []; K.mouth(-.128, .085, .50, .0050, .34, 7., .030)
c_('jaw', (0, -.205, .06), (0, -.170, .40), .105, .060, .08)
K.look('calm', at=tuple(EY), look=(.90, .06, .42), size=.066, top='#1a78a8', low='#c8ffff', tilt=9, lid=0)
E_ = K.dec[-1]; tp = E_['shape'][:int(np.argmax(E_['shape'][:, 0])) + 1]; tc = catmull(np.c_[tp, tp[:, 0] * 0], 13)[:, :2] + V(0, .16); tq = K.drop(b.arrays(), E_['o'] + (E_['u'] * tc[:, :1] + E_['v'] * tc[:, 1:]) * E_['z'], E_['d']); tr = np.interp(np.linspace(0, 1, 13), [0, .3, .65, 1], [.004, .013, .015, .005])
for i in range(12): b.cap('head', tq[i] - E_['d'] * tr[i] * .30, tq[i + 1] - E_['d'] * tr[i + 1] * .30, tr[i], tr[i + 1], .022)
# ------------------------------------------------ paddles and flukes: thick front edge, thin back edge, one solid with the body
def paddle(n, parent, C_, W_, nrm, flat, bones, k0=.09):
    P = catmull([V(*q) for q in C_], 25); w = PI(np.linspace(0, 1, len(W_)), W_)(np.linspace(0, 1, 25)); names = [n + 'abc'[i] for i in range(bones)]; par = parent
    for i, q in enumerate(names): K.pair(q, par, P[int(24 * i / bones)]); par = q
    for i in range(24): T = unit(P[i + 1] - P[i]); m = V(*nrm); m = unit(m - T * (m @ T)); b.slab(names[min(bones - 1, i * bones // 24)] + 'R', P[i], P[i + 1], w[i], w[i + 1], m, flat * (1.5 - .9 * i / 24), k0 if i < 3 else .02)
    return P, w
PF, PW = paddle('pf', 'body0', [(.270, 1.060, .640), (.520, .930, .610), (.840, .800, .470), (1.120, .710, .220), (1.270, .670, -.060)], [.125, .165, .225, .205, .030], (-.42, 1, .10), .20, 2)
FP, FW = paddle('fl', 'body5', [(.010, 1.330, -1.640), (.230, 1.340, -1.740), (.520, 1.362, -1.930), (.800, 1.395, -2.200)], [.120, .170, .130, .012], (0, 1, .04), .17, 1, .05)
K.freeze()
def on(z, v): a = v * np.pi; zc = V(0, float(atz(z, CY)), z); return K.hit(zc, V(np.sin(a), np.cos(a) * float(atz(z, CH) / atz(z, CW)), 0), .9)
# ------------------------------------------------ smooth plates, grown and few: the war mark over the eye and three at the shoulder
MARK = Stroke([(1.420, .400), (1.330, .352), (1.170, .305), (.960, .270), (.740, .262)], [.012, .062, .086, .070, .010], .74, 3., 7.)
for i in range(0, 14): z0, z1 = [MARK.c[int(18 + 420 * q / 14)] for q in (i, i + 1)]; (p, n), (p1, n1) = on(z0[0], z0[1] / LV), on(z1[0], z1[1] / LV); w0, w1 = [MARK.w[int(18 + 420 * q / 14)] for q in (i, i + 1)]; b.slab('head' if z0[0] > 1.10 else 'body0', p - n * .010, p1 - n1 * .010, w0 * 1.04, w1 * 1.04, unit(n + n1), .26, .014)
K.pal('armor', ['#0a1429', '#14294f', '#294f80'], rim='#b9d3e8', rimw=.17, rough=.42)
for z, v, L_, w in ((.930, .420, .50, .135), (.900, .560, .44, .118), (.640, .335, .40, .105)): p, n = on(z, v); K.lock(p, V(.02, .10 if v < .5 else -.12, -1), n, L_, w, 'body0', .055, .035, flat=.20, tint=K.T('armor'))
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
    hb = (.085 + .070 * crest(t * 9.5 + .1)) * smooth(-.02, .14, t) * np.interp(t, [0, .75, 1], [1, 1.15, 1.9]); d = u - hb; ed = smooth(.010, -.010, d); eg = mix(mix(STEEL, MIST, smooth(.10, -.0, u)), WHITE, smooth(.034, .012, u)); eg = eg * (1 + .22 * st_)[:, None]; c = mix(c, eg, ed); ln = np.exp(-(d / .008) ** 2) * smooth(.06, .14, t); c = mix(c, WHITE, ln * .75); mi = np.exp(-np.clip(d, 0, 9) / .045) * smooth(.06, .2, t); c = mix(c, STEEL, mi * .42 * (d > 0))
    bk = smooth(.965, .985, u) * smooth(.05, .2, t); c = mix(c, STEEL, bk * .8); return c, -.0015 * gv, np.full(len(t), .40), c * (.05 * ed)[:, None]
SL, SB = loft([(0, 1.585, .400), (0, 1.900, .285), (0, 2.260, .110), (0, 2.640, -.150), (0, 3.000, -.560)], [(0, 1.585, -.420), (0, 1.880, -.330), (0, 2.200, -.300), (0, 2.600, -.380), (0, 3.000, -.560)], .078, 'sabre', 'fin'); K.pals['sabre']['fn'] = sabre
# ------------------------------------------------ teeth: a few, small, rooted behind the lip
K.pal('tooth', ['#d9d2bd', '#fffdf4'])
def fang(z, L_, r, up=False):
    sg = 1 if up else -1; o = h(0, 0, z); y = K.my(o[None])[0]; p, n = K.hit(V(0, y - sg * .016, o[2]), V(1, 0, 0) if z < .40 else V(.55, 0, 1), .5); n = unit(n * V(1, 0, 1)); t = V(0, sg, 0) + V(0, 0, .10); K.hard2([p - n * .011 - V(0, sg * .008, 0), p - n * .0050 + t * L_ * .35, p - n * .0045 + t * L_ * .72, p - n * .0080 + t * L_], np.array([r, r * .92, r * .55, r * .08]), 'tooth', 'jaw' if up else 'head', n=6, seg=7, up=(0, 0, 1))
for z in np.linspace(.435, .185, 7): fang(z, .026 - .006 * abs(z - .33) / .15, .0066)
for z in np.linspace(.415, .205, 6): fang(z, .021, .0060, True)
# ------------------------------------------------ the tide: one current that leaves the painted wave, crosses the back, dives under and rises at the shoulder
TN, TK = 150, 15
def tide():
    t = np.linspace(0, 1, TN); kn = lambda *q: PI([a for a, _ in q], [c for _, c in q])(t); ph = np.radians(kn((0, -74), (.22, 0), (.46, 92), (.68, 180), (.86, 262), (1, 322))); z = kn((0, -1.10), (.22, -.80), (.46, -.62), (.68, -.34), (.86, -.02), (1, .30)); gap = kn((0, .004), (.12, .070), (.30, .115), (.68, .120), (.88, .190), (1, .400)); W_ = kn((0, .010), (.16, .070), (.42, .130), (.72, .175), (.90, .150), (1, .030)); tw = np.radians(kn((0, 0), (.3, -12), (.7, 10), (.9, 34), (1, 70)))
    rw, rh = atz(z, CW), atz(z, CH); sn, cs = -np.sin(ph), np.cos(ph); n = unit3(np.c_[sn / rw, cs / rh, z * 0]); C = np.c_[sn * rw, atz(z, CY) + cs * rh, z] + n * gap[:, None]; T = unit3(np.gradient(C, axis=0)); n = unit3(n - T * (n * T).sum(1, keepdims=True)); s = np.cross(T, n); s = s * np.where(s[:, 2:] < 0, -1, 1); a = np.cos(tw)[:, None]; c_ = np.sin(tw)[:, None]; S_ = s * a + n * c_; N_ = n * a - s * c_
    x = np.linspace(-1, 1, TK); rip = .012 * np.sin(t[:, None] * 34 + x[None] * 2.2) * smooth(0, .2, t)[:, None]; P = C[:, None] + S_[:, None] * (x[None, :, None] * W_[:, None, None]) + N_[:, None] * ((.32 * x[None] ** 2 * W_[:, None]) + rip)[..., None]; hh = (.004 + .20 * W_[:, None] * (1 - x[None] ** 2) ** .8 * .7); return t, x, P, N_, S_, C, W_, hh, T
Tt, Tx, TP, Tn, Ts, TC, TW, Th, TT = tide(); K.pal('foam', ['#dff6fb', '#ffffff', '#ffffff'], glow=(.04, .10))
def tidemesh():
    m = TN * TK; v = np.concatenate([(TP + Tn[:, None] * Th[..., None]).reshape(-1, 3), (TP - Tn[:, None] * Th[..., None]).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(TN - 1), np.arange(TK - 1), indexing='ij'); a = (i * TK + j).ravel(); f = np.concatenate([np.c_[a, a + TK, a + 1], np.c_[a + TK, a + TK + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * np.repeat(Tn, TK, 0)[f[:, 0]]).sum() > 0 else f[:, ::-1]; uv = np.c_[np.repeat(Tt, TK), np.tile(Tx * .5 + .5, TN)]; return v, np.concatenate([f, f[:, ::-1] + m]), np.r_[np.c_[uv[:, 0] * .996 + .002, uv[:, 1] * .47 + .015], np.c_[uv[:, 0] * .996 + .002, uv[:, 1] * .47 + .515]]
def tideimage(S1=1536, S2=512):
    y, x = np.mgrid[0:S2, 0:S1]; t = (x / (S1 - 1)).ravel(); q = (((y / (S2 - 1)) * 2) % 1).ravel(); q = np.clip((q - .03) / .94, 0, 1); L_ = 5.2; e = 1 - 2 * np.abs(q - .5); wv = noise3(np.c_[t * L_ * 3.2, q * 2.2, t * 0], 1., 3) - .5
    c = ramp(['#0f5f96', '#1d8fc0', '#46c8e4', '#a6f0f8'], .30 + .55 * q + wv * .5); fl = np.abs(((q + .10 * np.sin(t * 17) + wv * .22) * 6) % 1 - .5) * 2; ln = smooth(.80, .97, fl) * smooth(.02, .15, t); al = .50 + .10 * smooth(.2, .8, q) + .30 * ln * .8; c = mix(c, X('#d5fbff'), ln * .62)
    # foam: a torn lace along the leading edge and a thin hem on the other, more of it as the current rises
    n1 = noise3(np.c_[t * L_ * 9, q * 9, t * 0 + 3], 1., 4); wd = .10 + .16 * smooth(.62, 1., t) + .07 * crest(t * 21); fo = smooth(.02, -.02, (1 - q) - wd * (.55 + .9 * n1)); fo = np.maximum(fo, smooth(.02, -.02, q - .055 * (.4 + 1.2 * n1))); lace = smooth(.60, .66, n1) * smooth(.45, 0, (1 - q) - wd) * .9; fo = np.maximum(fo, lace); fo = np.maximum(fo, smooth(.955, .985, t)); c = mix(c, WHITE, fo); al = np.maximum(al, fo * .97); al = al * smooth(.0, .06, t)
    em = c * (.16 * (1 - fo) + .06)[:, None]; r = lambda a: a.reshape(S2, S1, -1); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8); return Image.fromarray(np.dstack([im(srgb(r(c))), im(r(al))[..., 0]]), 'RGBA'), Image.fromarray(im(srgb(r(em))))
# foam fingers on the rising crest, each one hooks over in the direction of the current, and the drops it throws
for i in range(9):
    f = i / 8; j = int(lerp(.80, .985, f) * (TN - 1)); p = TP[j, -1]; d = unit(TT[j] * .9 + Ts[j] * .75); o = Tn[j]; L_ = (.105 + .085 * np.sin(f * 2.6)) * (1. if i % 2 else .70); K.hard2([p - Ts[j] * .035 - d * .02, p + d * L_ * .30 + o * L_ * .05, p + d * L_ * .72 + o * L_ * .30, p + d * L_ * .86 + o * L_ * .62], np.array([.004, .018, .013, .0012]) * (.8 + .5 * f), 'foam', 'body1', False, up=tuple(o), n=11, seg=7)
rg = np.random.default_rng(4)
for i in range(11): j = int(rg.uniform(.86, 1.) * (TN - 1)); K.ball(TP[j, -1] + TT[j] * rg.uniform(.10, .30) + Ts[j] * rg.uniform(.02, .22) + Tn[j] * rg.uniform(.04, .20), rg.uniform(.008, .021), 'foam', 'body1', False)
# ------------------------------------------------ the painted body
WAVE = catmull(np.c_[np.array([(.30, 1.10), (.16, .800), (-.10, .660), (-.38, .530), (-.66, .425), (-.92, .368), (-1.12, .385), (-1.235, .480), (-1.225, .575), (-1.175, .600), (-1.165, .530), (-1.105, .475), (-1.010, .478), (-.945, .545), (-.955, .645), (-1.05, .730), (-1.24, .790), (-1.50, .815), (-1.72, .80), (-1.80, 1.10)]), np.zeros(20)], 420)[:, :2]
SADDLE = Stroke([(-.300, .105), (-.440, .200), (-.680, .235), (-.940, .215), (-1.220, .150)], [.030, .078, .074, .046, .010], .52, 7., 11.)
FLOW1 = Stroke([(.560, .640), (.260, .600), (-.050, .500), (-.360, .395), (-.700, .315), (-1.080, .290), (-1.400, .330)], [.004, .017, .024, .024, .020, .013, .003], .55, 2., 6.)
FLOW2 = Stroke([(.480, .715), (.200, .690), (-.080, .590), (-.360, .475), (-.640, .372), (-.900, .318)], [.002, .009, .012, .012, .009, .002], .55, 5., 4.)
RIB = [Stroke([(.02 - d * .4, .99 - d * .3), (-.16 - d, .800 + d * .25), (-.42 - d * .9, .660 + d * .35), (-.70 - d * .6, .545 + d * .42), (-.90 - d * .1, .470 + d * .30)], [.002, .012, .013, .010, .002], .62, 11. + i, 4.) for i, d in enumerate((.0, .115, .225))]
SCAR = [Stroke([(.62 - .03 * i, .115 + .035 * i), (.50 - .03 * i, .165 + .035 * i), (.36 - .02 * i, .190 + .038 * i)], [.0015, .0062 - .0012 * i, .0012], 2.) for i in range(3)]
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w, hh, yc = atz(z, CW), atz(z, CH), atz(z, CY); v = np.arctan2(x / w, (y - yc) / hh) / np.pi; r = np.hypot(x / w, (y - yc) / hh); limb = smooth(1.22, 1.42, r); fluke = smooth(-1.62, -1.70, z) * smooth(.06, .14, x); limb = np.maximum(limb, fluke); body = 1 - limb; c = navy(P, N); rel = np.zeros(n)
    # white: chin and throat up to the mouth line, a narrow band between the paddles, then the breaking wave on the flank
    lip = (K.my(P) - yc); vm = np.arctan2(x / w, lip / hh) / np.pi; vb = np.interp(z, [.30, .50, .72, .92, 1.10, 1.24, 1.36], [.815, .845, .810, .730, .655, .610, .585]); up = smooth(1.30, 1.40, z); s1 = np.where(up > .5, (lip + .000) - (y - yc), (v - lerp(vb, vm, up)) * LV * hh / .46); s1 = np.where(z < .30, -1., s1); s2 = -poly(z, v * LV, WAVE * V(1, LV)); sd = np.maximum(s1, s2); wm = smooth(-.0045, .0045, sd) * body
    fo = noise3(P, 7., 3); wc = mix(WHITE, MIST, smooth(.75, 1.05, v + (fo - .5) * .2) * .75); wc = mix(wc, X('#e9e4dc'), smooth(.60, .85, v) * smooth(.9, .75, v) * .22); c = mix(c, wc, wm)
    for R in RIB: a, t, _ = R(z, v); c = mix(c, mix(STEEL, X('#4f86b4'), t), a * wm * .85)
    sh = np.exp(-(np.clip(sd, 0, 9) / .030)) * wm; c = mix(c, X('#a9c4da'), sh * .55); out = np.exp(-(np.clip(-sd, 0, 9) / .020)) * (1 - wm) * body * smooth(-1.65, -1.5, z); c = c * (1 - .55 * out)[:, None]
    a, t, xs = SADDLE(z, v); c = mix(c, mix(STEEL, X('#5b7ea3'), smooth(.2, 1., t)) * (1 + .25 * (fo - .5))[:, None], a * (1 - wm) * body * .92)
    a, t, _ = FLOW1(z, v); c = mix(c, STEEL, a * (1 - wm) * body * .90); a, t, _ = FLOW2(z, v); c = mix(c, CYAN * .75, a * (1 - wm) * body * .85)
    a, t, xs = MARK(z, v); mk = a * body; c = mix(c, WHITE * (1 - .10 * np.clip(np.abs(xs), 0, 1))[:, None], mk); rel += -.0010 * smooth(.75, 1.05, np.abs(xs)) * smooth(1.5, 1.05, np.abs(xs)) * (t > .02) * (t < .9)
    for R in SCAR: a, t, _ = R(z, v); c = mix(c, X('#9fb0c4'), a * body * .80); rel -= .0022 * a * body
    # paddles and flukes: dark, a steel brush edge along the front, faint finger bones; the flukes are white below
    if (limb > .01).any():
        m = limb > .01; pf = m & (z > -.6); d, j = KD(PF).query(A[pf]); i2 = np.clip(j, 1, 23); T = unit3(PF[i2 + 1] - PF[i2 - 1]); ch = unit3(np.cross(T, np.cross(V(0, 0, 1), T))); s_ = ((A[pf] - PF[j]) * ch).sum(1) / PW[j]; tt = j / 24; cc = navy(P[pf], N[pf]); fr = smooth(.70, .93, s_ + .10 * (fbm1(tt * 9, s_ * 2, 3.) - .5)); cc = mix(cc, STEEL, fr * smooth(.10, .35, tt) * .85); bo = np.max([np.exp(-((s_ - o - .10 * tt) / .045) ** 2) for o in (-.62, -.22, .18, .52)], 0) * smooth(.25, .45, tt) * smooth(1.02, .8, tt); cc = mix(cc, SEA, bo * .55); c[pf] = mix(c[pf], cc, limb[pf]); rel[pf] += .0030 * bo * limb[pf]
        fl = m & (z <= -.6); d, j = KD(FP).query(A[fl]); s_ = (A[fl][:, 2] - FP[j][:, 2]) / np.maximum(FW[j], .02); tt = j / 24; cc = navy(P[fl], N[fl]); un = smooth(.05, -.30, N[fl][:, 1]) * smooth(.95, .72, np.abs(s_)); cc = mix(cc, wc[fl], un); fr = smooth(.62, .9, s_ + .1 * (fbm1(tt * 9, s_, 8.) - .5)); cc = mix(cc, STEEL, fr * smooth(.12, .4, tt) * .85); c[fl] = mix(c[fl], cc, limb[fl])
    K.rel = rel; K.cut = np.maximum(wm, 0) * 0 + 1; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """A real orca eye: dark, wet, with a cold ring of light and a soft level pupil, half hidden under a heavy lid."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = .10, -.06, .50; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); fb = .5 + .5 * np.sin(a * 40 + 4 * np.sin(a * 5) + r * 3)
    I = ramp([X('#e2fdff'), X('#6fe0f2'), X('#1f93c0'), X('#0d4a78'), X('#05182e')], np.clip(r, 0, 1).ravel() ** 1.2).reshape(*n, 3); I = I * (.80 + .32 * fb * smooth(.25, .7, r))[..., None]; I = mix(I, X('#c4fbff'), smooth(.15, -.45, dy) * smooth(1., .55, r) * .55); I = mix(I, X('#020812'), smooth(.84, 1., r)); W = mix(np.broadcast_to(X('#16324e'), I.shape), X('#050b18'), smooth(1., 1.8, r)); c = mix(W, I, smooth(1.03, .97, r))
    pr = np.hypot(dx / .235, (dy + .02 - .10 * (dx / .235) ** 2 * .0) / .165); pm = smooth(1.06, .94, pr); c = mix(c, X('#01050c'), pm); sh = smooth(-.34, -.02, d) * smooth(-.10, .25, y); c = c * (1 - .66 * sh)[..., None]; g = (smooth(1.0, .55, r) * (1 - pm) * (1 - .75 * sh))[..., None]; e = c * g * .55
    h1 = smooth(1.08, .90, np.hypot(dx + .13, (dy - .12) * 1.15) / .080); h2 = smooth(1.2, .5, np.hypot(dx - .17, (dy + .20) * 1.4) / .080) * .45; c = mix(c, V(1, 1, 1), np.maximum(h1, h2)); e = mix(e, V(1, 1, 1), h1 * .9); inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#030814'), c.shape), c, inn); e = e * inn[..., None]; up = .12 * (.6 + .8 * smooth(-.25, .25, y)); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero.eye_paint = iris
K.coat('#0a1226', '#14274a', '#f7fbff', 'slick', .05, relief=.35, tone=.0, bellyw=.5, mouthc='#3a1420', rough=.42, marks=[coat])
# ------------------------------------------------ every part of the body bends on one smooth line, and the water is its own see-through skin
WG0 = kit.write_glb
def chainw(z): e = [(.98, .20), (.10 + .50, .22), (.06, .24), (-.40, .20), (-.82, .18), (-1.22, .16)]; g = [smooth(q - w, q + w, z) for q, w in e]; names = ['head', 'body0', 'body1', 'body2', 'body3', 'body4', 'body5']; o = []; left = np.ones(len(z)); [(o.append(left * gi), left := left * (1 - gi)) for gi in g]; o.append(left); return names, np.stack(o, 1)
def write(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy(); names, _ = chainw(v[:2, 2]); ii = [bi[q] for q in names]; fi = bi['fin']; fin = w[:, fi] > .5; w[fin, bi['body1']] += w[fin, fi]; w[fin, fi] = 0; s = np.clip((v[:, 1] - 1.70) / 1.3, 0, 1); z = np.where(fin, np.clip(v[:, 2], lerp(-.42, -.12, s), lerp(.40, -.02, s)), v[:, 2]); t = w[:, ii].sum(1, keepdims=True); w[:, ii] = t * chainw(z)[1]
    m = fin & (s > .02); up = (smooth(.0, .5, s) * .999)[m]; w[m, :] *= (1 - up)[:, None]; w[m, fi] += up
    for n in ('pfa', 'fla'):   # shoulders and tail root spread like muscle
        jt = np.array(bones[bi[n + 'R']][2], float) + V(.05, 0, 0); far = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - jt, axis=1); near = np.nonzero(far < .40)[0]; U_, i0, iv = np.unique(np.round(v[near], 5), axis=0, return_index=True, return_inverse=True); wu = w[near][i0]; dd, kk = KD(U_).query(U_, k=40); gk = np.exp(-(dd / .045) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(.36, .20, far[near][i0])[:, None]
        for _ in range(8): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
        w[near] = wu[iv.ravel()]
    parts[0]['w'] = w; tv, tf, tuv = tidemesh(); tw = np.zeros((len(tv), len(bones)), np.float32); tw[:, ii] = chainw(tv[:, 2])[1]; col, em = tideimage(); water = dict(name='water', v=tv, n=normals(tv, tf), uv=tuv, f=tf, w=tw, color=col, emit=em, rough=.22, double=False); parts = [parts[0], water] + parts[1:]; WG0(path, bones, parts, **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit.write_glb = write
K.pose = dict(root=[-.10, 0, .10], body0=[-.12, .16, 0], head=[-.02, .20, .06], body2=[.12, -.14, 0], body3=[.16, -.20, 0], body4=[.22, -.24, 0], body5=[.26, -.20, .06], flaR=[-.10, 0, .16], flaL=[-.10, 0, -.10], pfaR=[.10, .10, .28], pfbR=[0, .06, .14], pfaL=[.05, -.10, -.30], pfbL=[0, 0, -.14], jaw=[-.02, 0, 0])
K.save(res=.0072, tris=74000)
