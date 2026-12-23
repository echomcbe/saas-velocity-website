"""WATER 2. ORCASABRE, the Blade of the Pod: a piece of the night sea that took the shape of an orca, to stand in for the grandmother who led thirty calves home and never lost one.

ONE IDEA: it carries the pod inside. The front is ink. Behind the ribs the ink runs out in long points, and from there on the orca is the sea itself: a swell that climbs, stands
up and breaks forward over his own back, and thirty small calves of light swim up through it in one stream.
IMPOSSIBLE BODY: ink skin, then blades of ink, then deep clear water that never stops breaking; the flukes are the crest of that wave, the back fin is ground out of the same water.
INVENTED OUTLINE: an arrow head with swept barbs, one straight sabre that towers over everything, and behind it a crescent of standing sea, wider than he is long.
FACE: short and strong. The white marks are tide lines, the lines the sea leaves on the sand, and they shine. A deep-set eye, kind and fierce, with one calf of light in it.
STORY: thirty calves, counted. Three old scars across the snout and three on the shoulder, healed as silver threads.
RING: a wreath of foam round the ribs, open in places, where the sea washes up on the ink, under the sabre.
MOTIF: the breaking edge. Big: the crest of the flukes. Medium: sabre and bow wave. Small: the tide lines and the fine swell on the skin.
Power: the sabre fin, it ploughs the air as if it were the sea: a bow wave rolls off it along the back into the great wave of the tail, which follows where he points it, Sabre Fin and Wave Wash.
COLOUR: 60 blue-black, 25 deep sea to teal where light goes through, 15 foam white; the only warm thing is the pale gold of the calves.
"""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from eyes import alive
from scipy.spatial import cKDTree as KD
from numba import njit, prange
from scipy.ndimage import map_coordinates, gaussian_filter
GLOW = '#3f8fb8'; X = hexc; TAU = 6.283185
INK, NAVY, SEA, STEEL, MIST, WHITE, CYAN, ULTRA, AQUA, WARM = [X(q) for q in ('#030812', '#081a33', '#0d3d60', '#9fc9d6', '#d3ebee', '#f5fcfa', '#86e0e4', '#14709a', '#b9f0ea', '#ffe7a8')]
YC = 1.30
# ------------------------------------------------ brush strokes: a path, a pressure curve and dry bristles where the brush leaves the skin
def fbm1(x, y, s=0.): return noise3(np.c_[x + s, y, np.full(len(x), s * .37)], 1., 2)
class Stroke:
    """pts: (z, v) on the flank, v from 0 (back) to 1 (belly). w: pressure along the path in metres. dry: where the bristles start to part (0..1)."""
    def __init__(s, pts, w, dry=.6, seed=1., split=9.): s.c = catmull(np.c_[np.array([(z, v * LV) for z, v in pts]), np.zeros(len(pts))], 500)[:, :2]; s.w = PchipInterpolator(np.linspace(0, 1, len(w)), w)(np.linspace(0, 1, 500)); s.T = KD(s.c); s.n = np.gradient(s.c, axis=0); s.n /= np.linalg.norm(s.n, axis=1, keepdims=True); s.dry, s.seed, s.split = dry, seed, split; s.len = np.linalg.norm(np.diff(s.c, axis=0), axis=1).sum()
    def inside(s, z, v): q = np.c_[z, v * LV]; d, j = s.T.query(q, workers=-1); r = q - s.c[j]; return s.w[j] - np.hypot((r * np.c_[-s.n[j, 1], s.n[j, 0]]).sum(1), np.where((j == 0) | (j == 499), (r * s.n[j]).sum(1), 0.))
    def __call__(s, z, v):
        q = np.c_[z, v * LV]; d, j = s.T.query(q, workers=-1); r = q - s.c[j]; sd = r[:, 0] * -s.n[j, 1] + r[:, 1] * s.n[j, 0]; t = j / 499.; w = s.w[j]; x = sd / (w + 1e-6); end = np.where((j == 0) | (j == 499), np.abs((r * s.n[j]).sum(1)), 0.)
        e = np.abs(sd) + end - w * (1 + .05 * (fbm1(t * s.len * 7, x * 0 + s.seed) - .5)); cov = smooth(.0040, -.0040, e)
        br = fbm1(x * s.split * .5, t * s.len * 1.1, s.seed); gate = smooth(s.dry, 1.05, t) * .74 if s.dry < 1 else t * 0; return cov * np.where(gate > 0, smooth(gate - .06, gate + .05, br + .12 * (1 - np.abs(x)) + .10), 1.), t, x
@njit(parallel=True, cache=False)
def bubbles(P, cell, seed):
    """Round bubbles packed in space: how far a point lies inside its bubble (0 on the wall, about .4 in the middle, in cells) and a number of its own for every bubble."""
    n = P.shape[0]; o = np.empty(n); d = np.empty(n)
    for q in prange(n):
        x, y, z = P[q, 0] / cell, P[q, 1] / cell, P[q, 2] / cell; bx, by, bz = np.floor(x), np.floor(y), np.floor(z); f1 = 9.; f2 = 9.; h1 = 0.
        for i in range(-1, 2):
            for j in range(-1, 2):
                for k in range(-1, 2):
                    a, b, c = bx + i, by + j, bz + k; h = np.sin(a * 127.1 + b * 311.7 + c * 74.7 + seed) * 43758.5453; h = h - np.floor(h); g = np.sin(a * 269.5 + b * 183.3 + c * 246.1 + seed) * 43758.5453; g = g - np.floor(g); e = np.sin(a * 113.5 + b * 271.9 + c * 124.6 + seed) * 43758.5453; e = e - np.floor(e)
                    r = np.sqrt((a + .15 + .7 * h - x) ** 2 + (b + .15 + .7 * g - y) ** 2 + (c + .15 + .7 * e - z) ** 2)
                    if r < f1: f2 = f1; f1 = r; h1 = h
                    elif r < f2: f2 = r
        o[q] = min((f2 - f1) * .5, .60 - f1); d[q] = h1
    return o, d
def foam(d, P, amp=1., reach=.040):
    """d: how far inside the white, in metres. Closed froth inside; towards the rim round bubbles open in it, first a few, then all, until only their thin walls are left."""
    o = np.zeros(len(P)); m = d > -.09; d, P = d[m], np.ascontiguousarray(P[m], float); a = noise3(P, 9., 3) - .5; b = noise3(P + 5., 30., 2) - .5; k = d + amp * (.060 * a + .016 * b); u = np.clip((k + reach) / (reach * 1.35), 0, 1)
    def net(cell, seed, off): i, r = bubbles(P, cell, seed); T = np.clip(1.22 * (u + off) - .62 * r - .10, 0, 1) ** 1.5 * .48 + .022; return smooth(T + .05, T, i)
    ce = float(np.clip(reach * .85, .017, .046)); big, sm = net(ce, 1.3, 0.), net(ce * .46, 7.7, .08); o[m] = np.max([big * smooth(.0, .22, u) * lerp(.70, 1., u), sm * smooth(.28, .62, u), .34 * smooth(.0, .9, u), smooth(.30 * reach, .62 * reach, k)], 0); return o
LV = 1.30   # metres of skin from back to belly at the thickest part
class Orca(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N):
        c, hm, ro, em = super()._skin(P, N); w = np.stack([noise3(P + o, 1.5, 2) for o in (0., 9.)], 1) - .5; Q = np.c_[P[:, 0] + .5 * w[:, 0], P[:, 1] * .4, P[:, 2] + .5 * w[:, 1]]; l = .65 * smooth(.20, .0, cracks(Q, .27, 5, .5)[2]) ** 1.6 + .35 * smooth(.22, .0, cracks(Q + 3., .17, 9, .5)[2]) ** 1.6
        l = l * smooth(.15, .85, N[:, 1]); c = mix(c, X('#4fc8d0'), l * .13 * (1 - .85 * smooth(.90, 1.10, P[:, 2])) * (1 - .75 * getattr(s, 'limb', np.zeros(len(c))))); 
        for e in s.dec: so = np.exp(-(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - e['o'], axis=1) / (e['z'] * 1.05)) ** 4); c = c * ((1 - .16 * so) / (1 - .55 * so))[:, None]
        return c, hm + s.rel, .32 + .16 * s.wetf, em + s.em_
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; X_, Y_ = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; v, n = eyeball(X_, Y_); e['v'] = np.vstack([v, v * V(-1, 1, 1)]); e['n'] = np.vstack([n, n * V(-1, 1, 1)]); return e      # the wet highlight is painted
K = Orca('water_02'); K.lift = .30; K.alive = .55; K.shade = (.52, .68, .80); b = K.b; B = b.bone
# ------------------------------------------------ the body: nose to tail, z, y, half width, half height
ST = np.array([(1.610, 1.140, .026, .022), (1.520, 1.150, .108, .076), (1.400, 1.172, .200, .146), (1.250, 1.214, .300, .246), (1.110, 1.262, .374, .338), (1.000, 1.284, .390, .390), (.840, 1.300, .374, .418), (.660, 1.306, .400, .452), (.420, 1.308, .446, .490), (.080, 1.300, .446, .488), (-.350, 1.270, .404, .455), (-.800, 1.212, .336, .400), (-1.250, 1.170, .262, .324), (-1.700, 1.190, .192, .246), (-2.150, 1.295, .134, .176), (-2.550, 1.470, .090, .118), (-2.920, 1.690, .044, .040)])
M_ = 900; q_ = np.linspace(0, len(ST) - 1, M_); from scipy.interpolate import PchipInterpolator as PI
CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = 1.0; K.hc = V(0, YC, 1.16); K.S, K.L = 1.2, 1.; K.nk = [V(0, YC, 1.0)]; K.nb = V(0, YC, .9); K.tail = [V(0, YC, -1.6)] * 2; h = K.h
CENT = [.86, .34, -.18, -.66, -1.16, -1.64, -2.10, -2.52]                              # where each body bone turns
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, CENT[1])); B('body0', 'body1', V(0, YC, CENT[1] + .10))
# the rear is a wave. MID: its middle line from the loins up to the notch of the flukes, LEAD: the front edge from the loins to the tip of the fluke, HALF: half its thickness
JQ = [0, .16, .33, .50, .68, .85, 1.]; Z0 = -1.35; W0_, H0_ = float(atz(Z0, CW)), float(atz(Z0, CH)); Y0_ = float(atz(Z0, CY))
MID = PI(JQ, np.array([(0, Y0_, Z0), (0, 1.190, -1.72), (0, 1.315, -2.09), (0, 1.590, -2.40), (0, 1.985, -2.55), (0, 2.370, -2.56), (0, 2.660, -2.47)])); LEAD = PI(JQ, np.array([(W0_, Y0_, Z0), (.250, 1.190, -1.72), (.330, 1.330, -2.09), (.560, 1.660, -2.42), (.960, 2.150, -2.62), (1.410, 2.790, -2.64), (1.800, 3.560, -2.42)])); HALF = PI(JQ, [H0_, .262, .222, .186, .150, .104, .050])
_j = np.linspace(0, 1, 300); _a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(MID(_j), axis=0), axis=1))]; pz_of = lambda j: Z0 - .66 * np.interp(j, _j, _a)      # how far down the tail a place on the wave is, for the bones
j_of = lambda pz: np.interp((Z0 - pz) / .66, _a, _j)
def sheet(j, q):
    """The middle surface of the wave: j from the loins to the crest, q across, -1..1."""
    M_c, L_c = MID(j), LEAD(j); g = np.abs(q) ** 1.7; return np.stack([L_c[:, 0] * q, lerp(M_c[:, 1], L_c[:, 1], g), lerp(M_c[:, 2], L_c[:, 2], g)], 1)
def frame(j, q): e = 1e-3; j = np.clip(j, e, 1 - e); T = unit3(sheet(j + e, q) - sheet(j - e, q)); q_ = np.clip(q, -.995, .995); S = unit3(sheet(j, q_ + e) - sheet(j, q_ - e)); return T, unit3(np.cross(S, T))
for i in range(2, 8): pz = CENT[i] + .20; B(f'body{i}', f'body{i-1}', V(0, float(atz(pz, CY)), pz) if pz > Z0 else MID(float(j_of(pz))))
B('head', 'body0', V(0, YC, 1.06)); B('jaw', 'head', h(0, -.10, .02)); B('fin', 'body1', V(0, 1.70, -.05)); B('finb', 'fin', V(0, 2.72, -.30)); B('veilR', 'body1', V(.10, 1.72, .50)); B('veilL', 'body1', V(-.10, 1.72, .50)); B('perch', 'root', V(0, 0, 0))
# the living skin fills the wave as far as the ribs, then it runs out: a core that shrinks and seven tongues of ink that follow the wall of the wave
SCZ = lambda z: np.interp(z, [-.66, -.46, -.22, .04, .30], [.06, .34, .70, .94, 1.]); ZS = np.r_[np.interp(np.linspace(0, 1, 30), np.linspace(0, 1, 30), CZ[np.linspace(0, int(np.argmin(np.abs(CZ - .30))), 30).astype(int)]), np.linspace(.26, -.64, 16)]
bone_at = lambda z: 'head' if z > 1.10 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'
for z0, z1 in zip(ZS[:-1], ZS[1:]): b.slab(bone_at((z0 + z1) / 2), V(0, float(atz(z0, CY)), z0), V(0, float(atz(z1, CY)), z1), float(atz(z0, CW) * SCZ(z0)), float(atz(z1, CW) * SCZ(z1)), V(0, 1, 0), float((atz(z0, CH) + atz(z1, CH)) / (atz(z0, CW) + atz(z1, CW))), .05)
TONG = []
for a0, z1, r0, tw in ((0, -1.60, .150, 0), (48, -1.10, .125, 10), (92, -1.72, .150, 8), (138, -1.16, .130, 8), (180, -1.52, .140, 0)):
    zz = np.linspace(.12, z1, 13); f = np.linspace(0, 1, 13); a = np.radians(a0 + tw * f ** 1.3); q = lerp(.70, .80, f ** .5); T_ = np.c_[np.sin(a) * atz(zz, CW) * q, atz(zz, CY) + np.cos(a) * atz(zz, CH) * q, zz]; rr = r0 * (1 - f) ** 1.0 * np.interp(zz, [-1.5, 0], [.62, 1.]) + .0035; TONG.append((T_, f))
    for i in range(12): b.cap(bone_at(zz[i]), T_[i], T_[i + 1], rr[i], rr[i + 1], .05 if i < 5 else .016)
e_, c_ = K._e, K._c
# forms under the skin: melon, beak, cheeks, shoulder and back muscle, the keels of the tail
e_('head', (0, .028, -.050), (.230, .170, .240), .12); e_('head', (0, -.150, .335), (.092, .042, .085), .055); e_('head', (.165, -.105, .030), (.130, .135, .175), .10); c_('head', (.262, .040, -.060), (.440, .070, -.330), .092, .006, .07)
b.ell('body0', (.270, 1.190, .780), (.165, .205, .270), .12, rot(-14)); b.ell('body1', (.120, 1.620, .200), (.135, .110, .560), .14)
# the seat of the sabre: the back swells and grips the blade
sz = np.linspace(1.00, -.60, 30); sy = atz(sz, CY) + atz(sz, CH) + np.interp(sz, [-.60, -.30, .20, .62, 1.00], [.0, .040, .055, .035, .0]) - .078
for i in range(29): b.cap(bone_at(max(sz[i], -.19)) if sz[i] > -.19 else 'body2', V(0, sy[i], sz[i]), V(0, sy[i + 1], sz[i + 1]), .080, .080, .12)
# the head: a quiet dark brow over a small eye, the mouth line that runs back and lifts under it
c_('head', (.222, .082, .165), (.352, .158, -.075), .026, .052, .050)      # the brow, one wave that rises backwards
EY = V(.330, .030, .040); FS = 1.54; FQ = FS / 2.05      # FS: larger than any whale's, small enough for a giant of 8 m
# the mouth: one closed line, level at the snout, turning up at the corner under the eye
MZ, MYY = np.array([1.110, 1.160, 1.250, 1.360, 1.480, 1.660]), np.array([1.214, 1.170, 1.130, 1.114, 1.122, 1.142]); my_ = PI(MZ, MYY)
K.nz = .35; K.nos = []; K.my = lambda P: my_(np.clip(P[:, 2], MZ[0], MZ[-1])); K.mz = (MZ[0] - K.hc[2], MZ[-1] - K.hc[2])
for z in np.arange(MZ[0] + .012, 1.66, .017): sl = float(my_(min(z + .01, 1.66)) - my_(z - .01)) / .02; b.slab('jaw', V(0, float(my_(z)), z), V(.36, float(my_(z)), z), .024, .024, unit(V(0, 1, -sl)), .16, .007, -1)
c_('jaw', (0, -.208, -.03), (0, -.180, .290), .118, .064, .08)
# a true eye: a round ball in a real socket, closed in by two soft lids that follow the almond outline, the upper one heavy and stern
K.look('noble', at=tuple(EY), look=(.84, .02, .54), size=.060 * FS, top='#1a78a8', low='#c8ffff', tilt=9, lid=0)
E_ = K.dec[-1]; Eu, Ev, Ed = E_['u'], E_['v'], E_['d']; EO = K.drop(b.arrays(), E_['o'][None], Ed)[0] + Ed * .010; E_['o'] = EO; b.ell('head', EO - Ed * .026, V(.180, .112, .032) * lerp(FQ, 1, .4), .070, np.stack([Eu, Ev, Ed], 1))
def eyeball(x, y): z = E_['z']; dp = (-.0040 - .0085 * x ** 2 - .020 * y ** 2) * FS; g = (Ev[None] * (.040 * FS * y / z)[:, None] + Eu[None] * (.017 * FS * x / z)[:, None]) + Ed; return EO + (Eu * x[:, None] + Ev * y[:, None]) * z + Ed * dp[:, None], unit3(g)
b.ell('head', EO + Ed * .012, V(.148, .077, .056) * FQ, .012, np.stack([Eu, Ev, Ed], 1), -1); os_ = E_['shape']; ks = int(np.argmax(os_[:, 0]))
rim = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], 41)[:-1, :2]; ctr = rim.mean(0); up_ = rim[:, 1] > np.interp(rim[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]]); rr = np.where(up_, .0110, .0070) * (1 - .30 * np.clip(np.abs(rim[:, 0]), 0, 1) ** 4); tn = np.roll(rim, -1, 0) - np.roll(rim, 1, 0); no = np.c_[tn[:, 1], -tn[:, 0]]; no /= np.linalg.norm(no, axis=1, keepdims=True); no *= np.sign(((rim - ctr) * no).sum(1, keepdims=True)); rq = rim + no * (rr * .85 / E_['z'])[:, None]; lp = eyeball(rq[:, 0], rq[:, 1])[0] + Ed * np.where(up_, .0045, .0010)[:, None]
# ------------------------------------------------ paddles and flukes: thick front edge, thin back edge, one solid with the body
def paddle(n, parent, C_, W_, nrm, flat, bones, k0=.09):
    P = catmull([V(*q) for q in C_], 19); w = PI(np.linspace(0, 1, len(W_)), W_)(np.linspace(0, 1, 19))
    for i in range(18): T = unit(P[i + 1] - P[i]); m = V(*nrm); m = unit(m - T * (m @ T)); b.slab(bones[min(len(bones) - 1, i * len(bones) // 18)] + 'R', P[i], P[i + 1], w[i], w[i + 1], m, flat, k0 if i < 4 else .014)
K.pair('pfa', 'body0', V(.300, 1.080, .640)); K.pair('pfb', 'pfa', V(.820, .800, .470)); K.pair('fla', 'body7', V(.420, 2.120, -2.560)); K.pair('flb', 'fla', V(1.050, 2.620, -2.620)); B('veilT', 'body7', MID(.97))
paddle('pf', 'body0', [(.250, 1.085, .660), (.460, .950, .640), (.640, .845, .590), (.860, .735, .455)], [.135, .150, .100, .004], (.42, .80, .10), .26, ['pfa', 'pfb'])      # the skin of the paddle, three fingers of ink
paddle('pf', 'body0', [(.330, 1.030, .730), (.560, .905, .735), (.760, .800, .660), (1.02, .680, .470)], [.060, .062, .040, .003], (.42, .80, .10), .32, ['pfa', 'pfb'], .03)
paddle('pf', 'body0', [(.330, 1.030, .520), (.520, .920, .470), (.680, .835, .370), (.850, .745, .200)], [.060, .058, .036, .003], (.42, .80, .10), .32, ['pfa', 'pfb'], .03)
K.freeze()
def lids(n=64):
    """The skin of the head drawn over the eye: a soft edge on the eyeball, one thin fold, then it is simply the skin again. No ring."""
    s_ = np.array([0, .045, .11, .20, .29, .345, .385, .425, .49, .58, .635, .675, .715, .80, .90, 1.]); m = len(s_); z = E_['z']
    q = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], n + 1)[:-1, :2]; t = np.roll(q, -1, 0) - np.roll(q, 1, 0); o = np.c_[t[:, 1], -t[:, 0]]; o /= np.linalg.norm(o, axis=1, keepdims=True); o *= np.sign(((q - q.mean(0)) * o).sum(1, keepdims=True)); c = q.mean(0); o = unit3(.6 * o + .4 * unit3((q - c) * V(1, 1.9)[:2]))
    hv = smooth(-.18, .16, q[:, 1] - np.interp(q[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]])); hv = np.convolve(np.r_[hv[-3:], hv, hv[:3]], np.ones(7) / 7, 'valid')[:, None]; w = lerp(.050, .062, hv); e = q[:, None] + o[:, None] * (w * s_ / z)[..., None]; flat = EO + (Eu * e[..., :1] + Ev * e[..., 1:]) * z
    ds = ((K.drop(K.base, flat.reshape(-1, 3), Ed) - EO) @ Ed).reshape(n, m); di = ((eyeball(q[:, 0], q[:, 1])[0] - EO) @ Ed + .0010)[:, None]; f = s_[None]; line = lerp(di, ds[:, -1:], smooth(0, 1, f)) + lerp(.0060, .0115, hv) * smooth(0, .15, f) * smooth(1., .42, f); d = ds + .0022 - line; hh = line + .5 * (d + np.sqrt(d * d + .006 ** 2))
    hh = np.r_[hh[-4:], hh, hh[:4]]; hh = np.c_[hh[:, :1], gaussian_filter(hh, (1.1, .7))[:, 1:]][4:-4]; hh[:, 0] = di[:, 0]; g1, g2 = np.exp(-((f - .385) / .036) ** 2), np.exp(-((f - .675) / .034) ** 2); hh = hh - lerp(.0010, .0044, hv) * g1 - .0070 * smooth(.78, 1., f)
    v = (flat + Ed * hh[..., None]).reshape(-1, 3); i, j = np.meshgrid(np.arange(n), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); d = (((i + 1) % n) * m + j).ravel(); f = np.concatenate([np.c_[a, d, a + 1], np.c_[d, d + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ Ed).sum() > 0 else f[:, ::-1]; K.pal('lid', ['#0d1830'])
    def lidpaint(t, u, P, N): c, hm, ro, em = K._skin(P, N); wr = .30 * np.exp(-((t - .385) / .034) ** 2); c = c * (1 - wr)[:, None]; return mix(X('#02060e'), c, smooth(.02, .16, t)), hm * 0, ro, em * smooth(.1, .3, t)[:, None]
    K.pals['lid']['fn'] = lidpaint; K.parts.append(((v, f, np.c_[np.tile(s_, n) * .998 + 2 * K.T('lid'), np.repeat(np.arange(n) / n, m)]), 8, 'head', True))
lids()
def on(z, v): a = v * np.pi; zc = V(0, float(atz(z, CY)), z); return K.hit(zc, V(np.sin(a), np.cos(a) * float(atz(z, CH) / atz(z, CW)), 0), .9)
# ------------------------------------------------ smooth plates, grown and few: the war mark over the eye and three at the shoulder
eyed = lambda P: np.hypot((P[:, 2] - (K.hc[2] + EY[2]) + .000) / .082, (P[:, 1] - (K.hc[1] + EY[1]) - .000) / .058)   # distance to the eye, 1 on the dark ring round it
def skin(z, v):
    """Many points of the skin at once: where (z, v) of the flank map lies on the finished body, and its normal."""
    a = v * np.pi; o = np.c_[z * 0, atz(z, CY), z]; d = unit3(np.c_[np.sin(a), np.cos(a) * atz(z, CH) / atz(z, CW), z * 0]); lo, hi = np.full(len(z), .04), np.full(len(z), .75); t = np.linspace(.04, .75, 36); f = np.stack([field(K.base, o + d * q) for q in t], 1); i = np.argmax(f > 0, 1); lo, hi = t[np.maximum(i - 1, 0)], t[i]
    for _ in range(12): m = (lo + hi) / 2; g = field(K.base, o + d * m[:, None]) > 0; hi = np.where(g, m, hi); lo = np.where(g, lo, m)
    p = o + d * hi[:, None]; return p, grads(K.base, p)
def shell(st, pal, lift, i0=6, i1=493, n=44, m=13, bone='body0', e=2.6):
    """A plate that follows the skin exactly under a painted stroke, swells in the middle and sinks into the skin all round. Paint gets t (along) and u (across)."""
    js = np.linspace(i0, i1, n).astype(int); xs = np.sin(np.linspace(-1, 1, m) * np.pi / 2); f = np.repeat(np.arange(n) / (n - 1), m); x = np.tile(xs, n); jj = np.repeat(js, m); q = st.c[jj] + np.c_[-st.n[jj, 1], st.n[jj, 0]] * (x * st.w[jj] * 1.02)[:, None]
    p, nn = skin(q[:, 0], q[:, 1] / LV); v = p + nn * (lift * smooth(0, .16, f) * smooth(1., .78, f) * (1 - np.abs(x) ** e) - .0035 * np.abs(x) ** 8 - .003 * ((f <= 0) | (f >= 1)) - .020 * smooth(1.25, .95, eyed(p)))[:, None]
    v = np.array(v); i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); f = np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if g[:, 0].sum() > 0 else f[:, ::-1]; t = js / 499.
    K.parts.append(((v, f, np.c_[np.repeat(t, m) * .999 + 2 * K.T(pal), np.tile(xs * .5 + .5, n)]), 8, bone, True))
MARK = Stroke([(1.045, .314), (.985, .304), (.880, .296), (.750, .291), (.570, .298), (.320, .330)], [.0015, .030, .062, .070, .042, .002], 2., 3., 5.); 
# ------------------------------------------------ the sabre
def navy(P, N):
    """The dark of the back: indigo ink on top, ultramarine where light slides down the side and more of it the nearer the water comes."""
    up = N[:, 1] * .55 + .45 * np.clip((P[:, 1] - 1.1) / .7, -1, 1); st_ = noise3(P * V(5.5, 5.5, .8), 1.5, 3) - .5; c = mix(NAVY, INK, smooth(.05, .75, up + st_ * .5)); c = mix(c, SEA, smooth(.30, -.40, up + st_ * .4) * .60); g = smooth(.70, -.05, P[:, 2]); c = mix(c, mix(SEA, ULTRA, smooth(.25, -.35, P[:, 2])), g * .60); return c * (1 + .30 * st_)[:, None]
def crest(x):
    """One running wave after the other, steep in front, long behind: the hamon."""
    x = x % 1; return np.where(x < .68, smooth(0, .68, x), 1 - smooth(.68, 1., x) ** 1.0) + .18 * np.exp(-((x - .74) / .06) ** 2)
# ------------------------------------------------ teeth: a few, small, rooted behind the lip
K.pal('tooth', ['#d9d2bd', '#fffdf4'])
def outer(y, z):
    "The outermost skin at height y, seen from the side (the mouth is hollow, so look from outside)."
    x = np.linspace(.50, .02, 400); f = field(K.base, np.c_[x, x * 0 + y, x * 0 + z]); return V(x[np.argmax(f < 0)], y, z)
K.pals['tooth']['c'] = ['#6b4646', '#cdbf9f', '#efe8d6', '#fffdf4']
def lipat(z, dy): zz = h(0, 0, z)[2]; y = float(my_(zz)); a = outer(y + dy, zz); n = unit(grads(K.base, a[None])[0] * V(1, .25, 1)); return a, n
TL = np.array([8, 12, 11, 15, 13, 19, 16, 22, 18, 33, 21, 17, 24, 15, 18, 13, 15, 11, 9]) * .00115; NT, NC, ZT = len(TL), 9, (.062, .452)
def toothrow():
    """One gum, one row: a sheet that comes out from under the upper lip, bulges over every tooth and lies on the lower lip; its lower edge is the row of points."""
    c = np.tile(np.linspace(-1, 1, NC, endpoint=False), NT); k = np.repeat(np.arange(NT), NC); wd = .85 + .5 * TL / TL.max(); e = np.r_[0, np.cumsum(wd)] / wd.sum(); f = e[k] + (e[k + 1] - e[k]) * (c + 1) / 2; f, c, k = np.r_[f, 1.], np.r_[c, -1.], np.r_[k, NT - 1]; z = lerp(*ZT, f); L_ = .0015 + TL[k] * (1 - np.abs(c) ** 1.5) ** .85; dome = .0060 * np.sqrt(np.clip(1 - c * c, 0, 1)) * (.6 + .4 * TL[k] / TL.max()) + .0012; rows = np.array([0, .16, .32, .50, .68, .85, 1.]); v = np.empty((len(z), len(rows), 3))
    for i in range(len(z)):
        for j, r in enumerate(rows): y = lerp(.0125, -.0075 - L_[i], r); a, m = lipat(z[i] - .006 * r * r * TL[k[i]] / TL.max(), min(y, -.0118)); v[i, j] = a + V(0, y - min(y, -.0118), 0) + m * (.0022 + dome[i] * (1 - .30 * r) * smooth(0, .3, r) - .006 * (j == 0) - .0030 * (j == len(rows) - 1))
    n, m = len(z), len(rows); v = v.reshape(-1, 3); f_ = quad(n, m); g = np.cross(v[f_[:, 1]] - v[f_[:, 0]], v[f_[:, 2]] - v[f_[:, 0]]); f_ = f_ if g[:, 0].sum() > 0 else f_[:, ::-1]; K.parts.append(((v, f_, np.c_[np.tile(rows, n) * .998 + 2 * K.T('tooth'), np.repeat(np.abs(c), m)]), 8, 'head', True))
def quad(n, m): i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); return np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]])
K.pals['tooth']['fn'] = lambda t, u, P, N: (mix(ramp(['#e3d8bd', '#f3ecda', '#fffdf5'], t) * (1 - .62 * smooth(.62, 1., u))[:, None], X('#4a2230'), smooth(.50 - .14 * (1 - u), .34 - .14 * (1 - u), t)), 0 * t, 0 * t + .42, 0 * P); toothrow()
# ------------------------------------------------ the water: clear skins with their own paint. Every piece has a band of one picture: t runs from the root to the end, q across
WAT = []; BAND = dict(tail=(0, 1216), sabre=(1216, 1728), wing=(1728, 2112), wave=(2112, 2624), rip=(2624, 2688)); WS = (2688, 2048)      # rows of the picture; height, width
def addwater(v, f, t, q, band): y0, y1 = BAND[band]; WAT.append((v, f, np.c_[.004 + .992 * np.clip(t, 0, 1), (y0 + 6 + np.clip(q, 0, 1) * (y1 - y0 - 12)) / WS[0]], band))
def quad(n, m): i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); return np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]])
N0, NR_, NL, MW = 34, 48, 23, 73      # rows: loins, climb, curl; columns round it
def lipshape(q): return (.60 * np.clip(1 - np.abs(q) ** 2.6, 0, 1) ** .8 + .045) * (1 + .20 * np.sin(q * 17. + 1.2) + .13 * np.sin(q * 39. + .5) + .06 * np.sin(q * 71.))
def wall():
    """Begins as a film on the ink at the ribs, stands alone round the calves, swells into a wave that rises and throws its crest forward."""
    a = np.linspace(0, TAU, MW); sn, cs = np.sin(a), np.cos(a); n, m = N0, MW; s = np.linspace(0, 1, n); S_, A_ = [q.ravel() for q in np.meshgrid(s, a, indexing='ij')]; z = lerp(lerp(-.06, .60, .5 - .5 * np.cos(A_)), Z0, S_ ** 1.05); o = np.c_[z * 0, atz(z, CY), z]; w, hh = atz(z, CW), atz(z, CH); d0 = np.c_[np.sin(A_) * w, np.cos(A_) * hh, z * 0]; R0 = np.linalg.norm(d0, axis=1); d = d0 / R0[:, None]
    t = np.linspace(.03, .80, 60); g = np.stack([field(K.base, o + d * q) for q in t], 1); ins = g < 0; last = np.where(ins.any(1), ins.shape[1] - 1 - np.argmax(ins[:, ::-1], 1), 0); rs = np.where(ins.any(1), t[last] + .013 * (1 - np.clip(-g[np.arange(len(z)), last] / .013, 0, 1)), 0); rs = np.where(z > -.72, np.minimum(rs, R0 * 1.16), 0)
    R1 = np.maximum(rs + .010 + .010 * smooth(0, .1, S_), R0 * 1.015).reshape(n, m); G1 = gaussian_filter(R1[:, :-1], (1.0, .8), mode=('nearest', 'wrap')); G1 = np.c_[G1, G1[:, :1]]; R1 = lerp(G1, (R0 * 1.0).reshape(n, m), smooth(-.75, -1.15, z).reshape(n, m)); rows = [(o + d * R1.ravel()[:, None]).reshape(n, m, 3)]; js = [np.full(m, z_) for z_ in s * 0]; pz = [z.reshape(n, m)]
    for j in np.linspace(0, 1, NR_ + 1)[1:]: jj = np.full(m, j); T, N = frame(jj, sn); th = float(HALF(j)) * np.sign(cs) * np.abs(cs) ** lerp(1., .72, smooth(.2, .7, j)); rows.append((sheet(jj, sn) + N * th[:, None])[None]); pz.append(np.full((1, m), pz_of(j)))
    one = np.ones(m); T, N = frame(one, sn); C_ = sheet(one, sn); L_ = lipshape(sn) / NL; hs = float(HALF(1.)) * np.sign(cs) * np.abs(cs) ** .72
    for k in range(1, NL + 1):
        f = k / NL; ph = np.radians(np.interp(f - .5 / NL, [0, .25, .6, 1], [6, 48, 108, 168])); dr = T * np.cos(ph) + N * np.sin(ph); C_ = C_ + dr * L_[:, None]; nn = N * np.cos(ph) - T * np.sin(ph); rows.append((C_ + nn * (hs * (1 - f) ** .8 + .0022 * np.sign(cs))[:, None])[None]); pz.append(np.full((1, m), pz_of(1.) - .02 * k))
    G = np.concatenate(rows); G[:, -1] = G[:, 0]; n = len(G); v = G.reshape(-1, 3); f = quad(n, m); t = np.r_[np.linspace(0, .30, N0), np.linspace(.30, .78, NR_ + 1)[1:], np.linspace(.78, 1., NL + 1)[1:]]; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); k = f[:, 0] // m < 20; ctr = np.c_[v[f[:, 0], 0] * 0, atz(v[f[:, 0], 2], CY), v[f[:, 0], 2]]; f = f if (g * (v[f[:, 0]] - ctr))[k].sum() > 0 else f[:, ::-1]
    addwater(v, f, np.repeat(t, m), np.tile(a / TAU, n), 'tail'); return G, t, np.vstack(pz)
from scipy.ndimage import gaussian_filter
TG, TT_, TPZ = wall()
BEV = .30      # where the ground face of every blade ends
def blade(L, T, th, band, M, N_, n0, mirror=False, camber=0.):
    """A blade of water between a front and a back edge: a short ground face in front, a long one behind, a ridge where they meet."""
    s = np.linspace(0, 1, M) ** .95; A_, B_ = [catmull(np.array(q, float), 400)[(s * 399).astype(int)] for q in (L, T)]
    k_ = (N_ - 3) // 2; c = np.r_[np.linspace(0, BEV - .018, k_ + 1), BEV, np.linspace(BEV + .018, 1, N_ - k_ - 2)]; mid = (A_ + B_) / 2; sp = unit3(np.gradient(mid, axis=0)); ch = unit3(B_ - A_ + 1e-9 * V(0, 0, -1)); ch[-1] = ch[-2]; n = unit3(np.cross(ch, sp)); n = n * np.sign(n @ V(*n0))[:, None]; P = A_[:, None] + (B_ - A_)[:, None] * c[None, :, None] + n[:, None] * (camber * np.sin(np.pi * c)[None] * np.linalg.norm(B_ - A_, axis=1)[:, None])[..., None]
    hh = th * np.interp(s, [0, .25, .7, 1], [1., .78, .42, .05])[:, None] * np.minimum(c / BEV, (1 - c) / (1 - BEV))[None] ** .85; hh = np.maximum(hh, .0010); m = M * N_
    v = np.concatenate([(P + n[:, None] * hh[..., None]).reshape(-1, 3), (P - n[:, None] * hh[..., None]).reshape(-1, 3)]); f = quad(M, N_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * n[f[:, 0] // N_]).sum() > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m]); t, q = np.tile(np.repeat(s, N_), 2), np.tile(np.tile(c, M), 2); addwater(v, f, t, q, band)
    if mirror: addwater(v * V(-1, 1, 1), f[:, ::-1], t, q, band)
    return A_, B_, n, sp
SA = blade([(0, 1.600, .690), (0, 2.000, .545), (0, 2.500, .345), (0, 3.000, .100), (0, 3.480, -.220), (0, 3.920, -.640)], [(0, 1.580, -.640), (0, 1.880, -.455), (0, 2.300, -.385), (0, 2.800, -.375), (0, 3.360, -.440), (0, 3.920, -.640)], .098, 'sabre', 44, 13, (1, 0, 0))
WA = blade([(.110, 1.215, .850), (.600, .980, .880), (.980, .770, .690), (1.330, .580, .260), (1.560, .470, -.460)], [(.110, 1.120, .440), (.550, .900, .350), (.860, .740, .190), (1.200, .600, -.050), (1.560, .470, -.460)], .068, 'wing', 36, 11, (.4, .8, .1), mirror=True)
PRO = np.array([(0, 0), (.010, .26), (.035, .52), (.095, .74), (.200, .905), (.330, .985), (.450, .965), (.530, .885), (.545, .790)])
def bow(M=76, N_=19):
    """The wave the sabre throws up: it leaves the front edge, stands beside the fin and lies down behind it, its crest curling outwards."""
    s_ = np.linspace(0, 1, M); z = lerp(.700, -.98, s_ ** .94); a = np.interp(s_, [0, .06, .20, .50, .80, 1], [.05, .17, .33, .56, .80, .92]); W_ = np.c_[np.sin(a) * atz(z, CW) * 1.02, atz(z, CY) + np.cos(a) * atz(z, CH) * 1.02 + np.interp(z, [-.60, -.30, .20, .62, 1.], [0, .02, .03, .02, 0]) - np.interp(s_, [0, .4, 1], [.035, .055, .080]), z]; T = unit3(np.gradient(W_, axis=0) * V(1, 0, 1)); n = np.c_[-T[:, 2], T[:, 0] * 0, T[:, 0]]; n = n * np.sign(n[:, :1]); hh = np.interp(s_, [0, .08, .20, .36, .55, .75, .90, 1], [.88, 1.16, 1.20, .88, .52, .27, .13, .03]) * (1 + .05 * np.sin(s_ * 27.) * smooth(.1, .4, s_)); q = catmull(np.c_[PRO, PRO[:, 0] * 0], N_)[:, :2]; k = 1 + .20 * np.sin(s_ * 37. + 1.) + .10 * np.sin(s_ * 61.)
    cu = np.maximum(q[:, 0] - .12, 0)[None] * (k[:, None] - 1) + q[:, 0][None] * lerp(.66, 1.25, s_)[:, None]; P = W_[:, None] + n[:, None] * (cu * hh[:, None])[..., None] + UP_ * (q[:, 1][None] * hh[:, None])[..., None]; th = .012 * np.interp(np.linspace(0, 1, N_), [0, .7, 1], [1., .8, .15])[None] * np.clip(hh / .8, .25, 1)[:, None] + .0012; g = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); g = g / (np.linalg.norm(g, axis=2, keepdims=True) + 1e-9)
    v = np.concatenate([(P + g * th[..., None]).reshape(-1, 3), (P - g * th[..., None]).reshape(-1, 3)]); f = quad(M, N_); a = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (a * g.reshape(-1, 3)[f[:, 0]]).sum() > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + M * N_]); t, r = np.tile(np.repeat(s_, N_), 2), np.tile(np.tile(np.linspace(0, 1, N_), M), 2); addwater(v, f, t, r, 'wave'); addwater(v * V(-1, 1, 1), f[:, ::-1], t, r, 'wave'); return P, g
UP_ = V(0, 1, 0); BOW, BOWN = bow()
def ripples():
    for r0, w in (): m = 72;      # ripples: drawn by the game
       # a = np.linspace(0, TAU, m); r = np.array([r0 - w, r0, r0 + w]); v = np.stack([np.outer(np.sin(a), r) * .82, np.full((m, 3), .012), np.outer(np.cos(a), r) - .25], -1).reshape(-1, 3); f = quad(m, 3); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); addwater(v, f if g[:, 1].sum() > 0 else f[:, ::-1], np.repeat(np.linspace(0, 1, m), 3), np.tile([0, .5, 1.], m), 'rip')
ripples()
def waterimage():
    H_, W_ = WS; C, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3))
    def put(band, c, a, e): y0, y1 = BAND[band]; k = y1 - y0; C[y0:y1], AL[y0:y1], EM[y0:y1] = c.reshape(k, W_, 3), a.reshape(k, W_), e.reshape(k, W_, 3)
    def co(band): y0, y1 = BAND[band]; k = y1 - y0; q, t = np.meshgrid(np.clip((np.arange(k) - 6) / (k - 12), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij'); return t.ravel(), q.ravel()
    # the great wave: blue-black where it is deep, teal where light goes through, long threads drawn up its face, foam only where it breaks
    t, q = co('tail'); a = q * TAU; lat = np.sin(a); fr_ = smooth(-.15, .15, np.cos(a)); r_ = np.interp(t, TT_, np.arange(len(TT_))); PP = np.stack([map_coordinates(TG[..., i], [r_, q * (MW - 1)], order=1) for i in range(3)], 1); climb = smooth(.24, .50, t); wd_ = np.interp(t, [0, .30, .46, .78], [.45, .45, .80, 2.4])
    n1 = noise3(PP, 3.0, 3) - .5; st_ = noise3(np.c_[lat * wd_ * 9 + 1.3 * n1, t * 4.5, np.cos(a) * .6], 1., 3) - .5; st2 = noise3(np.c_[lat * wd_ * 24 + 1.6 * n1, t * 7., np.cos(a) * .6 + 5], 1., 3) - .5; ca = smooth(.15, .0, cracks(PP * V(1.1, .8, .8) + n1[:, None] * .15, .24, 5, .5)[2]) ** 1.7
    thin = np.clip(.75 * smooth(.42, .84, t) + .45 * smooth(.62, 1., np.abs(lat)) * climb, 0, 1); c = ramp([X('#030a16'), X('#061c34'), X('#0a4362'), X('#148298'), X('#5fd2d0'), X('#c4f8ee')], np.clip(.06 + .16 * smooth(.05, .30, t) + .66 * thin + (.26 + .30 * climb) * st_ + .10 * ca * (1 - climb), 0, 1)); c = mix(c, X('#6fdcdc'), ca * .26 * (1 - .8 * climb))
    th_ = smooth(.17, .29, st2) * smooth(.30, .52, t) * .75; c = mix(c, X('#d6fbf4'), th_ * .62); al = np.clip(.40 + .30 * st_ + .10 * (1 - thin) + .10 * thin, .18, .78); al = np.maximum(al, th_ * .62); e = c * (.05 + .16 * thin + .22 * th_)[:, None]
    lc = noise3(PP, 11., 3) - .5; l2 = noise3(PP + 3., 30., 2) - .5; web = smooth(.15, .02, cracks(PP + n1[:, None] * .10, .085, 9, .5)[2]); k = t + .050 * lc + .018 * l2 + .035 * st2      # foam: solid along the falling edge, then lace, then single threads
    fo = np.max([smooth(.905, .945, k), smooth(.80, .90, k) * np.maximum(web, smooth(.02, .14, lc)), smooth(.66, .82, k) * smooth(.10, .24, st2 + .5 * lc) * .75, smooth(.955, .985, np.abs(lat) + .02 * lc) * climb * smooth(-.18, .05, lc + .1)], 0); fc_ = ramp([X('#8fd9dc'), X('#d6f4f1'), WHITE], np.clip(.45 + 1.2 * lc + .7 * l2 + .35 * smooth(.86, 1., t), 0, 1)); c = mix(c, fc_, fo); al = np.maximum(al, fo * .97); e = mix(e, fc_ * .26, fo)
    gl = np.exp(-(KD(np.array([p_ for p_, _ in SWIM])).query(PP)[0] / .145) ** 2) * (1 - fo); c = mix(c, X('#ffe2a0'), gl * .20); e += X('#ffd488') * (gl * .20)[:, None]      # the calves light the water round them
    k = t - .021 + .034 * lc + .010 * l2; gt = smooth(.36, .58, noise3(PP + 7., 2.6, 2)); w2 = smooth(.16, .04, cracks(PP + n1[:, None] * .06, .040, 6, .5)[2]); ed = np.max([smooth(-.0012, .0006, k) * smooth(.0010 + .0060 * gt, .0004, k) * gt, smooth(0, .003, k) * smooth(.034, .004, k) * w2 * (.12 + .88 * gt) * .85], 0) * smooth(.0, .004, t); c = mix(c, WHITE, ed); al = np.maximum(al * smooth(-.004, .012, k) * lerp(.60, 1., smooth(.02, .14, t)), ed * .95); e = mix(e, mix(WHITE, CYAN, .2) * .26, ed); al = al * np.where(t > .985, smooth(1.002, .978, t + .05 * lc + .02 * l2), 1.); put('tail', c, np.clip(al, 0, 1), e)      # the tide: one line round the ribs and its echo
    # blades: the front face is ground bright, the back face is dark and clear, the edge is a white line
    for band, L_, solid in (('sabre', 2.4, True), ('wing', 1.8, False)):
        t, q = co(band); st_ = noise3(np.c_[q * 13 - t * 3., t * L_ * .7, t * 0], 1., 3) - .5; Q = np.c_[t * L_ * .50, q * .55 + .05 * st_, t * 0]; ca = smooth(.15, 0, cracks(Q, .22, 9, .5)[2]) ** 1.7; b0 = smooth(BEV + .006, BEV - .006, q)
        dark = ramp([X('#02060f'), X('#051628'), X('#0a3450'), X('#126a88'), X('#46bcc6')], np.clip((.0 if solid else .22) + (.92 if solid else .66) * t + .30 * st_ + .10 * (q - .5), 0, 1)); lit_ = ramp([X('#0a2640'), X('#125a80'), X('#2ba0b6'), X('#8ce4e2'), X('#e0fffa')], np.clip(.10 + .74 * t + .30 * st_ - .35 * (q / BEV - .5), 0, 1)); c = mix(dark, lit_, b0); c = mix(c, X('#7fe0e0'), ca * .34 * smooth(.10, .4, t) * (1 - b0))
        al = (lerp(1., .66, smooth(.02, .55, t)) if solid else lerp(.86 if band == 'wing' else .66, .62, smooth(0, .4, t))) + .24 * st_ * (1 - b0) + .16 * b0 + .08 * ca; e = c * (.10 + (.22 if band != 'sabre' else .22 + 0 * t + .20 * smooth(.6, 1., t)) * b0)[:, None]; ab = np.interp(t, [0, .5, .85, 1], [1., 1.5, 3.2, 12.]); ab = ab if band != 'sabre' else np.interp(t, [0, .5, .85, 1], [.75, 1.5, 3.6, 14.])
        edge = smooth(.0165 * ab, .0120 * ab, q) * smooth(.0, .05, t); rid = smooth(.0052 * ab, .0026 * ab, np.abs(q - BEV)) * smooth(.04, .20, t) * smooth(1., .9, t) * .70; bk_ = smooth(.0100 * ab, .0062 * ab, 1 - q) * smooth(.05, .2, t); ln = np.maximum(np.maximum(edge, rid), bk_) * (smooth(.40, .60, t) if solid else 1.); c = mix(c, WHITE, ln); al = np.maximum(al, ln); e = mix(e, mix(WHITE, CYAN, .25) * (.80 if band == 'sabre' else .42), ln); put(band, c, np.clip(al, 0, 1), e)
    # the standing waves: dark clear water that runs upwards in long threads, a lace of foam on the crest and nowhere else
    t, q = co('wave'); n1 = noise3(np.c_[t * 7, q * 3, t * 0], 1., 3) - .5; st_ = noise3(np.c_[t * 34 + 2.2 * q + 1.2 * n1, q * 1.7, t * 0 + 2], 1., 3) - .5; lc = noise3(np.c_[t * 26, q * 13, t * 0 + 5], 1., 3) - .5; ca = smooth(.13, 0, cracks(np.c_[t * 3.0, q * 1.1 + .08 * n1, t * 0], .16, 5, .5)[2]) ** 1.6
    c = ramp([X('#04101f'), X('#08304a'), X('#10708a'), X('#4fc4c8'), X('#c9f8f0')], np.clip(.02 + .86 * q + .60 * st_, 0, 1)); al = np.clip(.30 + .52 * q + .42 * st_ + .10 * ca, .20, .88) ; th_ = smooth(.22, .34, st_) * smooth(.1, .3, q); c = mix(c, WHITE, np.maximum(th_ * .7, ca * .25)); al = np.maximum(al, th_ * .75); e = c * (.08 + .16 * q + .24 * th_)[:, None]
    l2 = noise3(np.c_[t * 60, q * 26, t * 0 + 9], 1., 2) - .5; fo = np.maximum(smooth(.70, .82, q + .22 * lc + .10 * l2 + .06 * n1) * smooth(-.20, -.06, lc + .5 * l2 + .75 * (q - .80)), smooth(.940, .975, q + .05 * l2) * smooth(-.30, -.10, lc + .4 * l2)); fc_ = ramp([X('#8fdfe0'), X('#d8f6f2'), WHITE], np.clip(.35 + .75 * (q - .7) / .3 + 1.1 * lc + .5 * l2, 0, 1)); c = mix(c, fc_, fo); al = np.maximum(al, fo * .96); e = mix(e, fc_ * .34, fo); bs = smooth(.13, .05, q + .16 * lc + .07 * l2) * .9; c = mix(c, WHITE, bs); al = np.maximum(al, bs * .9); e = mix(e, WHITE * .22, bs); al = al * smooth(1., .90, t + .05 * lc) * smooth(.030, .075, q + .07 * lc); put('wave', c, np.clip(al, 0, 1), e)
    t, q = co('rip'); d = np.abs(q - .5) * 2; al = smooth(1., .0, d) ** 1.6 * np.clip(.46 + 1.1 * (noise3(np.c_[np.sin(t * TAU) * 2.2, np.cos(t * TAU) * 2.2, t * 0], 1., 3) - .5), .05, .8); put('rip', 0 * np.repeat(t[:, None], 3, 1) + mix(WHITE, CYAN, .35), np.clip(al, 0, 1), np.repeat(al[:, None], 3, 1) * mix(ULTRA, CYAN, .7) * .38)
    im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8); return Image.fromarray(np.dstack([im(srgb(C)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
# ------------------------------------------------ thirty calves of light, one stream
def calfmesh():
    s = np.array([0, .05, .16, .32, .50, .68, .84, 1.]); r = np.array([.02, .42, .82, 1., .90, .56, .27, .13]) * .182; m = 7; a = np.arange(m) / m * TAU; v = [np.c_[np.sin(a) * q * .88, np.cos(a) * q + .05 * np.sin(np.pi * u) * 1., np.full(m, .5 - u)] for u, q in zip(s, r)]; v = np.vstack(v); i, j = np.meshgrid(np.arange(7), np.arange(m), indexing='ij'); k = (i * m + j).ravel(); d = (i * m + (j + 1) % m).ravel(); f = np.concatenate([np.c_[k, k + m, d], np.c_[k + m, d + m, d]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f[:, 0]] - V(0, .02, 0) * 1)[:, :] * V(1, 1, 0)).sum() > 0 else f[:, ::-1]; t = [np.repeat(s, m)]; V_, F_, U_ = [v], [f], [np.zeros(len(v))]; n = len(v)
    def fin(p, q, r_, tip, th):      # a small keeled leaf: three points at the root line, one tip
        nonlocal n; p, q, r_, tip, th = map(np.array, (p, q, r_, tip, th)); w = np.array([p, q, r_ + th, r_ - th, tip]); V_.append(w); g = np.array([(0, 2, 4), (2, 1, 4), (3, 0, 4), (1, 3, 4)]); F_.append(np.concatenate([g, g[:, ::-1]]) + n); U_.append(np.ones(5)); t.append(np.array([.3, .3, .3, .3, 1.])); n += 5
    fin((0, .17, .14), (0, .15, -.12), (0, .15, .0), (0, .290, -.10), (.026, 0, 0))
    for g in (1, -1): fin((g * .10, -.06, .22), (g * .10, -.07, .06), (g * .10, -.07, .14), (g * .235, -.13, .03), (0, .022, 0)); fin((g * .0, .0, -.44), (g * .0, .0, -.58), (g * .03, .0, -.50), (g * .22, .01, -.65), (0, .020, 0))
    return np.vstack(V_), np.concatenate(F_), np.concatenate(t), np.concatenate(U_)
K.pal('calf', ['#ffffff']); K.pals['calf']['fn'] = lambda t, u, P, N: (mix(WARM, WHITE, .55 + .3 * N[:, 1]), 0 * t, 0 * t + .6, mix(X('#ffd98a'), X('#fff6dc'), np.clip(.45 + .55 * N[:, 1] - .3 * u, 0, 1)) * 1.25); K.pal('stream', ['#ffffff']); K.pals['stream']['fn'] = lambda t, u, P, N: (0 * P + WARM, 0 * t, 0 * t + .5, WARM * .50); CALF = []
cv, cf, ct, cu = calfmesh(); gr = np.random.default_rng(11)
SWIM = []
def stream(f):
    """One stream of thirty: it turns once round the middle of the body, climbs into the wave and swings across its face towards the crest."""
    if f < .10: g = f / .10; z = lerp(-1.02, Z0, g); a = 1.2 + 3.6 * g; r = lerp(.34, .40, g); return V(np.sin(a) * atz(z, CW) * r, float(atz(z, CY)) + np.cos(a) * float(atz(z, CH)) * r, z), z, V(0, 1, 0), .30
    j = ((f - .10) / .90) ** .92 * .93; q = (.62 * np.sin(1.25 + 5.6 * j)) * smooth(0, .42, j) + np.sin(4.8) * .28 * smooth(.45, 0, j); T, N = frame(np.array([j]), np.array([q])); d = np.cos(4.8) * .3 * smooth(.3, 0, j); return sheet(np.array([j]), np.array([q]))[0] + N[0] * float(HALF(j)) * d, float(pz_of(j)), N[0], lerp(.29, .195, smooth(0, .9, j))
for i in range(30):
    f = (i + .4) / 30; p, pz, n_, L_ = stream(f); a, b_ = stream(max(f - .012, 0))[0], stream(min(f + .012, .999))[0]; d = unit(b_ - a); sd = np.cross(n_, d); off = (-.085, .012, .095)[i % 3] * smooth(.02, .34, f) * (1 + .35 * np.sin(i * 1.7)); d = unit(d + V(*gr.normal(0, .09, 3))); u_ = unit(V(0, 1, 0) * .3 + n_ - d * (n_ @ d)); x_ = unit(np.cross(u_, d)); M3 = np.stack([x_, np.cross(d, x_), d], 1); p = p + sd * off
    K.parts.append(((cv @ M3.T * L_ * gr.uniform(.92, 1.08) + p, cf, np.c_[ct * .998 + 2 * K.T('calf'), cu]), 8, 'body4', False)); SWIM.append((p, pz))
# drops that the crest has thrown and that forgot to fall
K.pal('drop', ['#d6d0ff']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(CYAN, WHITE, smooth(-.3, .5, N[:, 1])), 0 * t, 0 * t + .2, mix(CYAN, WHITE, smooth(-.4, .8, N[:, 1])) * .62)
for i, (a, q, o, r) in enumerate(((.08, 15, .15, .030), (.19, 14, .22, .040), (.33, 16, .12, .026), (.50, 14, .15, .030), (.68, 15, .11, .022), (.86, 15, .09, .017))): k = int(a * 75); K.ball(BOW[k, q] + V(.55, .75, .10) * o, r * .62, 'drop', 'veilR', True, (1, 1.25, 1))
TD = np.random.default_rng(4)
for q_, up_, o, r in ((-.52, .10, .10, .030), (-.20, .17, .16, .022), (.10, .08, .24, .034), (.34, .20, .12, .024), (.58, .12, .18, .030), (.80, .16, .06, .018)): T, N = frame(np.array([1.]), np.array([q_])); K.ball(sheet(np.array([1.]), np.array([q_]))[0] + T[0] * (up_ + .10) + N[0] * o, r, 'drop', 'veilT', False, (1, 1.25, 1))
# ------------------------------------------------ the painted body
SCAR = [Stroke([(.44 - .05 * i, .425 + .046 * i), (.30 - .05 * i, .478 + .046 * i), (.12 - .04 * i, .500 + .048 * i)], [.0010, .0066 - .0011 * i, .0010], 2.) for i in range(3)]
ECHO = [Stroke([(1.090, .276), (.960, .238), (.780, .212), (.580, .210), (.360, .230), (.100, .272)], [.0010, .0115, .0150, .0120, .0080, .001], 2.), Stroke([(.990, .196), (.850, .164), (.670, .146), (.470, .150), (.260, .176)], [.0010, .0075, .0095, .0070, .001], 2.)]
HSCAR = [Stroke([(1.510 - .046 * i, .330 + .004 * i), (1.485 - .046 * i, .385 + .000 * i), (1.462 - .046 * i, .455 - .010 * i), (1.452 - .046 * i, .505 - .032 * i)], [.0002, 0.0030 - .0004 * i, .0034 - .0005 * i, .0002], 2.) for i in range(3)]
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w, hh, yc = atz(z, CW), atz(z, CH), atz(z, CY); v = np.arctan2(x / w, (y - yc) / hh) / np.pi; r = np.hypot(x / w, (y - yc) / hh); limb = smooth(1.16, 1.34, r) * smooth(1.10, 1.00, z) * smooth(.10, .20, z) * (y < 1.25); body = 1 - limb; c = navy(P, N); rel = np.zeros(n); em = np.zeros((n, 3))
    # foam white: chin, throat and breast up to the mouth line; it narrows and runs out between the paddles
    lip = (K.my(P) - yc); vm = np.arctan2(x / w, lip / hh) / np.pi; vb = np.interp(z, [-.10, .15, .40, .62, .82, 1.00, 1.12, 1.22], [1.02, .930, .858, .800, .735, .660, .606, .572]); up = smooth(1.165, 1.235, z); sd = np.where(up > .5, lip - (y - yc), (v - lerp(vb, vm, up)) * LV * hh / .46); ed = eyed(A); ey = smooth(1.35, 1.95, ed); wm = lerp(foam(sd - .004, A, .20, .010), smooth(-.0045, .0045, sd), up) * body
    fo = noise3(P, 7., 3); wc = mix(WHITE, MIST, smooth(.72, 1.05, v + (fo - .5) * .2) * .8); wc = mix(wc, AQUA, smooth(1.06, .84, y) * .55); c = mix(c, wc, wm); em += mix(wc, AQUA, .4) * (.10 * wm)[:, None]
    s1 = noise3(P * V(1, 1, .55), 2.4, 3) - .5; sw = v * LV * (.35 + .65 * hh / .46) / .058 + .42 * np.sin(z * 13. + 5. * s1) + 2.0 * s1; fr = np.abs((sw % 1) - .5) * 2; gate = smooth(.40, .62, noise3(P * V(1, 1, .35) + 4., 4.2, 2)); sl = smooth(.70, .96, fr) * lerp(.35, 1., gate) * (1 - wm) * body * smooth(.03, .10, v) * smooth(1.54, 1.36, z) * ey; c = mix(c, mix(ULTRA, CYAN, .42), sl * lerp(.34, .16, smooth(1.00, 1.25, z))); rel += .0016 * sl      # the fine swell
    wt = smooth(.25, .75, N[:, 1]) * smooth(.98, .60, N[:, 1]) + .8 * smooth(-.02, -.40, N[:, 1]); c = mix(c, X('#1c8c9c'), wt * .26 * (1 - wm) * body)      # wet teal along the edges of the form
    for i in range(4): gd = .058 + .046 * i + .006 * np.sin(z * 17. + i); yl = np.interp(z, [.55, .70, .85, 1.00, 1.11, 1.25, 1.36, 1.55], [1.085, 1.125, 1.150, 1.158, 1.152, 1.130, 1.114, 1.128]); gr_ = smooth(.0060, .0022, np.abs(yl - y - gd * lerp(1.25, 1., smooth(.6, 1.2, z)))) * smooth(.60 + .07 * i, .74 + .07 * i, z) * smooth(1.52 - .035 * i, 1.40 - .035 * i, z) * smooth(.90, .70, np.abs(N[:, 1])) * wm; c = mix(c, X('#5f9fb2'), gr_ * .75); rel -= .0042 * gr_      # ripples in the throat
    # tide lines: the echoes that a wave leaves on the sand, each one thinner and further out, brightest at the cheek
    bk = smooth(1.20, 1.06, z); wob = .010 * np.sin(z * 9. + 1.) + .018 * (fo - .5)
    for i, (d, wd) in enumerate(((.036, .0135), (.092, .0105), (.156, .0080), (.228, .0056))): dd = d * (1 + .8 * smooth(.9, .0, z)); ln = foam(wd * lerp(.55, 1.25, noise3(A + i, 5., 2)) - np.abs(-sd - dd - wob * (1 + i * .5)), A + i, .09, .007) * ey * (1 - wm) * body * bk * smooth(-.05 - .1 * i, .25, z); lc = mix(WHITE, CYAN, .06 + .22 * i); c = mix(c, lc, ln * .95); em += lc * (ln * (.62 - .07 * i))[:, None]
    for i, R in enumerate(ECHO): a = foam(R.inside(z, v), A + 3 + i, .12, .010) * body * ey; lc = mix(WHITE, CYAN, .10 + .25 * i); c = mix(c, lc, a * .92); em += lc * (a * (.48 - .10 * i))[:, None]
    mk = foam(MARK.inside(z, v) + .004, A, .8, .055) * body * ey; rel += .0026 * mk; c = c * (1 - .12 * smooth(1.8, .8, ed) * body)[:, None]; c = mix(c, WHITE, mk); em += mix(CYAN, WHITE, .5) * (mk * .18)[:, None]
    for R in SCAR + HSCAR: a, t, _ = R(z, v); a = a * body * smooth(1.05, 1.3, ed); c = mix(c, X('#c9dbe4'), a * .78); em += X('#cfe6ee') * (a * .12)[:, None]; rel += .0022 * a      # silver threads
    # the ink runs out: every tongue goes from ultramarine to light
    tz = np.max([smooth(.12, .02, np.hypot(x - np.interp(-z, -T_[:, 2], T_[:, 0]), y - np.interp(-z, -T_[:, 2], T_[:, 1]))) * np.interp(-z, -T_[:, 2], f_) for T_, f_ in TONG], 0) * smooth(.0, -.25, z); c = mix(c, mix(SEA, ULTRA, smooth(.35, .95, tz)), smooth(.10, .85, tz)); em += ULTRA * (.20 * smooth(.35, 1., tz))[:, None]
    # head: a fold where the neck begins, the blowhole, a wet shine over the forehead
    nk = z - (1.010 - .16 * (v - .45)); fold = np.exp(-(nk / .020) ** 2) * smooth(.44, .56, v) * smooth(.80, .66, v) * body * (1 - wm); rel -= .0040 * fold; bh = np.exp(-(((z - 1.030 - 5. * x * x) / .010) ** 2)) * smooth(.045, .022, x) * (y > 1.4); rel -= .0016 * bh; c = mix(c, INK, bh * .45)
    lf = np.exp(-(np.hypot(x / .22, np.maximum(np.maximum(z - .70, -.55 - z), 0) / .22)) ** 2) * smooth(1.35, 1.62, y) * body; c = mix(c, mix(ULTRA, CYAN, .35), lf * .55); em += mix(ULTRA, CYAN, .5) * (.42 * lf)[:, None]
    hd = smooth(.98, 1.12, z) * body; K.wetf = hd * smooth(.62, .30, v)
    if (limb > .01).any(): tt = smooth(.40, 1.00, x); lc = mix(NAVY, ULTRA, smooth(.1, .95, tt)); lc = lc * (1 + .5 * (fbm1(x * 5, z * 22, 3.) - .5))[:, None]; c = mix(c, lc, limb); em = em * (1 - limb)[:, None] + ULTRA * (.4 * smooth(.5, 1., tt) * limb)[:, None]
    mc = np.hypot((z - MZ[0] - .010) * .6, y - MYY[0] + .006); c = mix(c, INK, smooth(.026, .009, mc) * .85); lb = smooth(.0210, .0165, np.abs(y - K.my(P) + .004)) * smooth(MZ[0] - .015, MZ[0] + .02, z); c = mix(c, INK, lb); em = em * (1 - lb)[:, None]
    K.rel = rel; K.limb = limb; K.cut = np.ones(n); K.em_ = em; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """The sea at night with one calf of light in it: ripples run out from the pupil, the innermost is warm."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = .02, .05, .74; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); wv = r + .006 * np.sin(a + 1.); sw_ = .72 + .28 * np.sin(a * 2 + 9 * r)
    I = ramp([X('#f0fffb'), X('#aee6ee'), X('#4b9fd6'), X('#1d5fa4'), X('#08244a')], np.clip(r, 0, 1).ravel() ** 1.15).reshape(*n, 3)
    for r0, k_ in ((.56, .75), (.70, .60), (.83, .45)): I = mix(I, X('#ffffff'), np.exp(-((wv - r0) / .020) ** 2) * k_ * sw_); I = mix(I, X('#103a80'), np.exp(-((wv - r0 - .055) / .035) ** 2) * k_ * .55)
    I = mix(I, WARM, np.exp(-((wv - .425) / .040) ** 2) * .9); W = mix(np.broadcast_to(X('#0c2a4c'), I.shape), X('#030a16'), smooth(1., 1.6, r)); c = mix(W, I, smooth(1.03, .96, r))
    pm = smooth(1.05, .93, r / .385); c = mix(c, X('#02050e'), pm); sh = smooth(-.40, -.02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = c * (smooth(1.0, .55, r) * (1 - pm) * (1 - .70 * sh))[..., None] * .42
    cp = np.array([(-1., .10), (-.80, .42), (-.35, .58), (.02, .55), (.12, .98), (.30, .50), (.62, .22), (.86, .16), (1.12, .42), (1.05, .02), (1.18, -.34), (.80, -.10), (.40, -.12), (.02, -.02), (-.10, -.38), (-.28, -.06), (-.75, -.12)]) * .165 + V(ix + .02, iy - .150); cd = poly(x.ravel(), y.ravel(), cp).reshape(n); ca = smooth(.030, -.045, cd) * lerp(1., .45, smooth(-.02, .16, dx)); c = mix(c, mix(X('#ffc870'), X('#fff0c8'), smooth(.10, -.12, dx)), ca * .80); hl = np.exp(-(np.hypot(dx - .01, (dy + .15) * 1.3) / .13) ** 2) * pm; c = mix(c, X('#3a6a8c'), hl * .30 * (1 - ca)); e = mix(e, WARM, ca * .45)
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#02060e'), c.shape), c, inn); e = e * inn[..., None]; return alive(np.dstack([c, smooth(.012, -.012, d - .035)]), e, x, y, iris=(ix, iy, ir), calm=1, top=float(shape[np.abs(shape[:, 0]) < .45, 1].max()), edge=.05)
hero.eye_paint = iris
K.coat('#040a16', '#081a33', '#f7fbff', 'slick', .05, relief=.03, tone=.0, bellyw=.5, mouthc='#3a1420', rough=.42, marks=[coat])
# ------------------------------------------------ every part of the body bends on one smooth line, and the water is its own see-through skin
WG0 = kit.write_glb
def chainw(z): e = [(.95, .20), (.60, .26), (.08, .30), (-.42, .28), (-.91, .28), (-1.40, .26), (-1.87, .24), (-2.31, .22)]; g = [smooth(q - w, q + w, z) for q, w in e]; names = ['head'] + [f'body{i}' for i in range(8)]; o = []; left = np.ones(len(z)); [(o.append(left * gi), left := left * (1 - gi)) for gi in g]; o.append(left); return names, np.stack(o, 1)
def lips(p):
    """The mesher leaves tiny steps along a thin slit: relax the rim of the lips so that the mouth is one drawn line."""
    v = p['v']; ax = np.abs(v[:, 0]); m = (v[:, 2] > MZ[0] - .03) & (np.abs(v[:, 1] - K.my(v)) < .030) & (np.abs(v[:, 1]) > 0); un, iv = np.unique(np.round(v, 6), axis=0, return_inverse=True); iv = iv.ravel(); mu = np.zeros(len(un), bool); mu[iv[m]] = True; f = iv[p['f']]; f = f[mu[f].any(1)]; e = np.unique(np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1), axis=0); e = e[e[:, 0] != e[:, 1]]; nu = np.zeros((len(un), 3)); np.add.at(nu, iv, p['n']); nu = unit3(nu + 1e-9); q = un.astype(float).copy(); fall = (smooth(.030, .016, np.abs(un[:, 1] - K.my(un))) * smooth(MZ[0] - .03, MZ[0] - .01, un[:, 2]))[:, None]
    for it in range(8):
        for X_ in (q, nu): a = np.zeros_like(X_); n_ = np.zeros(len(X_)); np.add.at(a, e[:, 0], X_[e[:, 1]]); np.add.at(a, e[:, 1], X_[e[:, 0]]); np.add.at(n_, e[:, 0], 1); np.add.at(n_, e[:, 1], 1); ok = n_ > 0; X_[ok] += ((a[ok] / n_[ok, None]) - X_[ok]) * fall[ok] * .55
    dy = q[:, 1] - K.my(q); q[:, 1] -= dy * .85 * np.exp(-(dy / .016) ** 2) * fall[:, 0]      # and let the lips meet
    p['v'] = np.where(m[:, None], q[iv], v).astype(v.dtype); p['n'] = np.where(m[:, None], unit3(nu[iv]), p['n'])
def write(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; bones = [({'veilR': 'veil1', 'veilL': 'veil2'}.get(q[0], q[0]), *q[1:]) for q in bones];      # the wave is no pair of wings
    lips(parts[0]); v, w = parts[0]['v'], parts[0]['w'].copy(); names, _ = chainw(v[:2, 2]); ii = [bi[q] for q in names]
    def body(P): o = np.zeros((len(P), len(bones)), np.float32); o[:, ii] = chainw(P[:, 2])[1]; return o
    def two(P, s, a, c, n1, n2):      # body, first bone, second bone along a fin
        o = body(P); f1, f2 = smooth(*a, s), smooth(*c, s); o *= (1 - f1)[:, None]; o[:, n1] += f1 * (1 - f2); o[:, n2] += f1 * f2; return o
    finw = lambda P: two(P * V(1, 1, 0) + np.c_[P[:, 0] * 0, P[:, 0] * 0, np.clip(P[:, 2], -.45, .5)], (P[:, 1] - 1.72) / 1.85, (0., .30), (.30, .80), bi['fin'], bi['finb'])
    def limbw(P, n, a, c):
        o = np.zeros((len(P), len(bones)), np.float32)
        for g, sd in ((P[:, 0] >= 0, 'R'), (P[:, 0] < 0, 'L')): o[g] = two(P[g], np.abs(P[g][:, 0]), a, c, bi[n + 'a' + sd], bi[n + 'b' + sd])
        return o
    fin, flk, wng = w[:, bi['fin']] > .5, (w[:, bi['flaR']] + w[:, bi['flaL']]) > .5, (w[:, bi['pfbR']] + w[:, bi['pfbL']] > .5) & (np.abs(v[:, 0]) > .85)
    t = w[:, ii].sum(1, keepdims=True); w[:, ii] = t * chainw(v[:, 2])[1]; w[fin] = finw(v[fin]); w[wng] = limbw(v[wng], 'pf', (.26, .46), (.62, 1.06))
    # each calf stays whole: all its corners follow the place where its middle swims
    C_ = np.array([c for c, _ in SWIM]); inn = np.nonzero((v[:, 2] < -.12) & ~fin)[0]; dd, kk = KD(C_).query(v[inn]); cw = np.zeros((len(C_), len(bones)), np.float32); cw[:, ii] = chainw(np.array([q for _, q in SWIM]))[1]; m = (dd < .24) & CALFV(v[inn], kk); w[inn[m]] = cw[kk[m]]
    jt = np.array(bones[bi['pfaR']][2], float) + V(.05, 0, 0); far = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - jt, axis=1); near = np.nonzero(far < .46)[0]; g = np.unique(np.floor(v[near] / .022).astype(int), axis=0, return_index=True)[1]; Q_ = v[near][g]; wu = w[near][g]; dd, kk = KD(Q_).query(Q_, k=24); gk = np.exp(-(dd / .045) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(.44, .24, far[near][g])[:, None]
    for _ in range(12): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
    dd, kk = KD(Q_).query(v[near], k=8); gk = np.exp(-(dd / .018) ** 2) + 1e-9; gk /= gk.sum(1, keepdims=True); w[near] = lerp(w[near], (wu[kk] * gk[..., None]).sum(1), smooth(.46, .40, far[near])[:, None]); parts[0]['w'] = w
    WV, WF, WU, WW, n = [], [], [], [], 0; T_ = KD(v[near]) 
    for p, f, uv, band in WAT:
        if band == 'tail':
            o = np.zeros((len(p), len(bones)), np.float32); o[:, ii] = chainw(TPZ.ravel())[1]; r_ = np.repeat(np.arange(len(TT_)), MW); ax = np.abs(p[:, 0]); g = smooth(N0 + 14, N0 + 34, r_); f1 = smooth(.15, .75, ax) * g; f2 = smooth(.80, 1.45, ax) * g; lp_ = smooth(0, 1, np.clip((r_ - N0 - NR_ + 3) / NL, 0, 1)) * smooth(1.5, .7, ax) * .8; q = o * (1 - f1)[:, None]
            for sd, z_ in (('R', p[:, 0] >= 0), ('L', p[:, 0] < 0)): q[z_, bi['fla' + sd]] += (f1 * (1 - f2))[z_]; q[z_, bi['flb' + sd]] += (f1 * f2)[z_]
            q = q * (1 - lp_)[:, None]; q[:, bi['veilT']] += lp_
        elif band == 'sabre': q = finw(p)
        elif band == 'wave': ts = smooth(.05, .40, (uv[:, 0] - .004) / .992); q = body(p) * (1 - ts)[:, None]; q[np.arange(len(p)), np.where(p[:, 0] >= 0, bi['veilR'], bi['veilL'])] += ts
        elif band == 'rip': q = np.zeros((len(p), len(bones)), np.float32); q[:, bi['perch']] = 1
        else: q = limbw(p, 'pf', (.26, .46), (.62, 1.06)); q = lerp(w[near][T_.query(p)[1]], q, smooth(.42, .66, np.abs(p[:, 0]))[:, None])
        WV.append(p); WF.append(f + n); WU.append(uv); WW.append(q); n += len(p)
    WV, WF = np.vstack(WV), np.concatenate(WF); un, iv = np.unique(np.round(WV, 5), axis=0, return_inverse=True); nn = normals(un, iv.ravel()[WF])[iv.ravel()]; nb = np.vstack([normals(p, f) for p, f, _, _ in WAT]); tl = np.concatenate([np.full(len(p), q == 'tail') for p, _, _, q in WAT]); col, em = waterimage(); water = dict(name='water', v=WV, n=np.where(tl[:, None], nn, nb), uv=np.vstack(WU), f=WF, w=np.vstack(WW).astype(np.float32), color=col, emit=em, rough=.22, double=False); WG0(path, bones, parts + [water], **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
def CALFV(P, k):
    """True for the corners of the calves: they lie well inside the wall and away from the ink."""
    return field(K.base, P) > .004
kit.write_glb = write
K.pose = dict(root=[.02, 0, .10], perch=[-.02, 0, -.10], body0=[-.07, .16, 0], head=[-.02, .15, .05], body2=[.05, .06, 0], body3=[.05, .10, 0], body4=[.03, .13, 0], body5=[.02, .14, -.03], body6=[0, .12, -.04], body7=[0, .08, -.03], fin=[-.04, 0, 0], finb=[.05, .06, 0], flaR=[0, .05, .03], flaL=[0, -.10, .03], pfaR=[.26, -.19, -.10], pfbR=[.10, 0, -.12], pfaL=[.05, .15, -.30], pfbL=[.08, 0, -.12])
from wonder import wonder
BK_ = KD(np.vstack([BOW.reshape(-1, 3), BOW.reshape(-1, 3) * V(-1, 1, 1)]))
wonder(K, flow=[lambda A, N, q, P: (smooth(.05, .02, BK_.query(P)[0]) * smooth(1.8, 2.5, P[:, 1]) * .7, 0)], trace='ripples', power=(0, 2.55, .46), reach=.45)
K.save(res=.0074, tris=65000)
