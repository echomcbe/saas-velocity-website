"""WATER 2. ORCASABRE, the Blade of the Pod: a breaking wave that took the shape of an orca, to stand in for the grandmother who led thirty calves home and never lost one.

ONE IDEA: it is the wave itself, and it carries the pod inside. The head and chest have become skin; behind the ribs the skin runs out like ink in water, and from there on
the body is a clear, moving wave in which thirty small calves of light swim after it in one stream.
IMPOSSIBLE BODY: ink skin, then ink tongues, then water; the paddles, the flukes and the back fin are water too, breaking into foam where they end.
INVENTED OUTLINE: a deep chest on a long whip of a tail, paddles like wings, flukes like a crescent, and over it all one sabre of water, taller than the body is deep.
FACE: short and strong. The white marks are tide lines, the lines a wave leaves on the sand, and they shine. A deep-set eye, kind and fierce, with one calf of light in it.
STORY: thirty calves, counted. Three old scars across the snout and three on the shoulder, healed as silver threads.
RING: the tide that washes round the body where skin turns into water, and the sabre that stands on it.
MOTIF: the crest of a breaking wave. Big: sabre and flukes. Medium: the tide lines. Small: foam curls.
COLOUR: 60 indigo to ultramarine, 30 clear aqua, 10 foam white; the only warm thing is the light of the calves.
"""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from scipy.spatial import cKDTree as KD
GLOW = '#3f8fb8'; X = hexc; TAU = 6.283185
INK, NAVY, SEA, STEEL, MIST, WHITE, CYAN, ULTRA, AQUA, WARM = [X(q) for q in ('#0b0d3e', '#17227a', '#2648c4', '#8fb4e6', '#cfe6f8', '#f7fbff', '#35c3e6', '#1b4fd6', '#8ff0fa', '#ffe9b0')]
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
        l = l * smooth(.15, .85, N[:, 1]); c = mix(c, X('#6fb9e0'), l * .15 * (1 - .85 * smooth(.90, 1.10, P[:, 2])) * (1 - .75 * getattr(s, 'limb', np.zeros(len(c))))); return c, hm + s.rel, .36 - .11 * s.wetf, em + s.em_
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; X_, Y_ = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; v, n = eyeball(X_, Y_); e['v'] = np.vstack([v, v * V(-1, 1, 1)]); e['n'] = np.vstack([n, n * V(-1, 1, 1)]); return e      # the wet highlight is painted
K = Orca('water_02'); K.lift = .75; K.alive = .55; K.shade = (.56, .64, .86); b = K.b; B = b.bone
# ------------------------------------------------ the body: nose to tail, z, y, half width, half height
ST = np.array([(1.480, 1.152, .085, .072), (1.415, 1.164, .182, .148), (1.315, 1.198, .264, .238), (1.180, 1.250, .340, .332), (1.040, 1.288, .390, .402), (.860, 1.304, .424, .450), (.520, 1.306, .452, .492), (.080, 1.300, .446, .488), (-.350, 1.270, .404, .450), (-.800, 1.212, .338, .392), (-1.250, 1.170, .264, .314), (-1.700, 1.190, .194, .234), (-2.150, 1.295, .136, .166), (-2.550, 1.470, .092, .112), (-2.920, 1.690, .062, .068)])
M_ = 900; q_ = np.linspace(0, len(ST) - 1, M_); from scipy.interpolate import PchipInterpolator as PI
CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = 1.0; K.hc = V(0, YC, 1.16); K.S, K.L = 1.2, 1.; K.nk = [V(0, YC, 1.0)]; K.nb = V(0, YC, .9); K.tail = [V(0, YC, -1.6)] * 2; h = K.h
CENT = [.86, .34, -.18, -.66, -1.16, -1.64, -2.10, -2.52]                              # where each body bone turns
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, CENT[1])); B('body0', 'body1', V(0, YC, CENT[1] + .10))
for i in range(2, 8): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .20))
B('head', 'body0', V(0, YC, 1.06)); B('jaw', 'head', h(0, -.10, .02)); B('fin', 'body1', V(0, 1.70, -.05)); B('finb', 'fin', V(0, 2.72, -.30))
# the living skin fills the wave as far as the ribs, then it runs out: a core that shrinks and seven tongues of ink that follow the wall of the wave
SCZ = lambda z: np.interp(z, [-.66, -.46, -.22, .04, .30], [.06, .34, .70, .94, 1.]); ZS = np.r_[np.interp(np.linspace(0, 1, 30), np.linspace(0, 1, 30), CZ[np.linspace(0, int(np.argmin(np.abs(CZ - .30))), 30).astype(int)]), np.linspace(.26, -.64, 16)]
bone_at = lambda z: 'head' if z > 1.10 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'
for z0, z1 in zip(ZS[:-1], ZS[1:]): b.slab(bone_at((z0 + z1) / 2), V(0, float(atz(z0, CY)), z0), V(0, float(atz(z1, CY)), z1), float(atz(z0, CW) * SCZ(z0)), float(atz(z1, CW) * SCZ(z1)), V(0, 1, 0), float((atz(z0, CH) + atz(z1, CH)) / (atz(z0, CW) + atz(z1, CW))), .05)
TONG = []
for a0, z1, r0, tw in ((0, -1.42, .150, 0), (48, -1.02, .125, 16), (92, -1.50, .150, 14), (138, -1.08, .130, 12), (180, -1.36, .140, 0)):
    zz = np.linspace(.12, z1, 13); f = np.linspace(0, 1, 13); a = np.radians(a0 + tw * f ** 1.3); q = lerp(.70, .80, f ** .5); T_ = np.c_[np.sin(a) * atz(zz, CW) * q, atz(zz, CY) + np.cos(a) * atz(zz, CH) * q, zz]; rr = r0 * (1 - f) ** .85 * np.interp(zz, [-1.5, 0], [.62, 1.]) + .0035; TONG.append((T_, f))
    for i in range(12): b.cap(bone_at(zz[i]), T_[i], T_[i + 1], rr[i], rr[i + 1], .05 if i < 5 else .016)
e_, c_ = K._e, K._c
# forms under the skin: melon, beak, cheeks, shoulder and back muscle, the keels of the tail
e_('head', (0, .060, .050), (.240, .195, .220), .12); e_('head', (0, -.150, .280), (.112, .046, .078), .06); e_('head', (.165, -.105, .040), (.130, .135, .180), .10)   # melon, snout, cheek
b.ell('body0', (.270, 1.190, .780), (.165, .205, .270), .12, rot(-14)); b.ell('body1', (.120, 1.620, .200), (.135, .110, .560), .14)
# the seat of the sabre: the back swells and grips the blade
for z0, z1, y0, y1, r in ((.62, .34, 1.74, 1.815, .072), (.34, .04, 1.815, 1.835, .080), (.04, -.26, 1.835, 1.79, .072), (-.26, -.52, 1.79, 1.68, .050)): b.slab('body1' if z0 > -.2 else 'body2', V(0, y0 - .05, z0), V(0, y1 - .05, z1), r, r * .92, V(0, 1, 0), 1.5, .13)
# the head: a quiet dark brow over a small eye, the mouth line that runs back and lifts under it
c_('head', (.232, .108, .215), (.356, .168, -.060), .034, .050, .055)      # the brow, one wave that rises backwards
EY = V(.330, .030, .040); FS = 2.05      # FS: a larger eye than any whale has
# the mouth: one closed line, level at the snout, turning up at the corner under the eye
MZ, MYY = np.array([1.100, 1.145, 1.220, 1.315, 1.410, 1.550]), np.array([1.214, 1.170, 1.130, 1.112, 1.112, 1.122]); my_ = PI(MZ, MYY)
K.nz = .35; K.nos = []; K.my = lambda P: my_(np.clip(P[:, 2], MZ[0], MZ[-1])); K.mz = (MZ[0] - K.hc[2], MZ[-1] - K.hc[2])
for z in np.arange(MZ[0] + .012, 1.55, .017): sl = float(my_(min(z + .01, 1.55)) - my_(z - .01)) / .02; b.slab('jaw', V(0, float(my_(z)), z), V(.36, float(my_(z)), z), .024, .024, unit(V(0, 1, -sl)), .16, .007, -1)
c_('jaw', (0, -.232, -.03), (0, -.208, .225), .128, .086, .08)
# a true eye: a round ball in a real socket, closed in by two soft lids that follow the almond outline, the upper one heavy and stern
K.look('noble', at=tuple(EY), look=(.84, .02, .54), size=.060 * FS, top='#1a78a8', low='#c8ffff', tilt=9, lid=0)
E_ = K.dec[-1]; Eu, Ev, Ed = E_['u'], E_['v'], E_['d']; EO = K.drop(b.arrays(), E_['o'][None], Ed)[0] + Ed * .010; E_['o'] = EO; b.ell('head', EO - Ed * .026, (.180, .112, .032), .075, np.stack([Eu, Ev, Ed], 1))
def eyeball(x, y): z = E_['z']; dp = (-.0040 - .0085 * x ** 2 - .020 * y ** 2) * FS; g = (Ev[None] * (.040 * FS * y / z)[:, None] + Eu[None] * (.017 * FS * x / z)[:, None]) + Ed; return EO + (Eu * x[:, None] + Ev * y[:, None]) * z + Ed * dp[:, None], unit3(g)
b.ell('head', EO + Ed * .012, (.148, .077, .056), .014, np.stack([Eu, Ev, Ed], 1), -1); os_ = E_['shape']; ks = int(np.argmax(os_[:, 0]))
rim = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], 41)[:-1, :2]; ctr = rim.mean(0); up_ = rim[:, 1] > np.interp(rim[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]]); rr = np.where(up_, .0110, .0070) * (1 - .30 * np.clip(np.abs(rim[:, 0]), 0, 1) ** 4); tn = np.roll(rim, -1, 0) - np.roll(rim, 1, 0); no = np.c_[tn[:, 1], -tn[:, 0]]; no /= np.linalg.norm(no, axis=1, keepdims=True); no *= np.sign(((rim - ctr) * no).sum(1, keepdims=True)); rq = rim + no * (rr * .85 / E_['z'])[:, None]; lp = eyeball(rq[:, 0], rq[:, 1])[0] + Ed * np.where(up_, .0045, .0010)[:, None]
# ------------------------------------------------ paddles and flukes: thick front edge, thin back edge, one solid with the body
def paddle(n, parent, C_, W_, nrm, flat, bones, k0=.09):
    P = catmull([V(*q) for q in C_], 19); w = PI(np.linspace(0, 1, len(W_)), W_)(np.linspace(0, 1, 19))
    for i in range(18): T = unit(P[i + 1] - P[i]); m = V(*nrm); m = unit(m - T * (m @ T)); b.slab(bones[min(len(bones) - 1, i * len(bones) // 18)] + 'R', P[i], P[i + 1], w[i], w[i + 1], m, flat, k0 if i < 4 else .014)
K.pair('pfa', 'body0', V(.300, 1.080, .640)); K.pair('pfb', 'pfa', V(.820, .800, .470)); K.pair('fla', 'body7', V(.050, 1.690, -2.930)); K.pair('flb', 'fla', V(.700, 1.930, -3.180))
paddle('pf', 'body0', [(.250, 1.085, .660), (.460, .950, .640), (.640, .845, .590), (.860, .735, .455)], [.135, .150, .100, .004], (.42, .80, .10), .26, ['pfa', 'pfb'])      # the skin of the paddle, three fingers of ink
paddle('pf', 'body0', [(.330, 1.030, .730), (.560, .905, .735), (.760, .800, .660), (1.02, .680, .470)], [.060, .062, .040, .003], (.42, .80, .10), .32, ['pfa', 'pfb'], .03)
paddle('pf', 'body0', [(.330, 1.030, .520), (.520, .920, .470), (.680, .835, .370), (.850, .745, .200)], [.060, .058, .036, .003], (.42, .80, .10), .32, ['pfa', 'pfb'], .03)
K.freeze()
def lids(n=56, m=8):
    """Two lids as one soft rim: the inner edge lies on the eye, the outer edge dives under the skin round the socket."""
    q = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], n + 1)[:-1, :2]; t = np.roll(q, -1, 0) - np.roll(q, 1, 0); o = np.c_[t[:, 1], -t[:, 0]]; o /= np.linalg.norm(o, axis=1, keepdims=True); o *= np.sign(((q - q.mean(0)) * o).sum(1, keepdims=True)); c = q.mean(0); o = unit3(.6 * o + .4 * unit3((q - c) * V(1, 1.9)[:2])); hv = smooth(-.18, .16, q[:, 1] - np.interp(q[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]])); hv = np.convolve(np.r_[hv[-3:], hv, hv[:3]], np.ones(7) / 7, 'valid'); z = E_['z']; w = lerp(.032, .054, hv); rg_ = lerp(.0080, .0230, hv); out = q + o * (w / z)[:, None]; po = K.drop(K.base, EO + (Eu * out[:, :1] + Ev * out[:, 1:]) * z, Ed); do = (po - EO) @ Ed - .0105; s_ = np.linspace(0, 1, m); v = []
    for f in s_: e = q + o * (w * f / z)[:, None]; di = (eyeball(q[:, 0], q[:, 1])[0] - EO) @ Ed + .0010; v.append(EO + (Eu * e[:, :1] + Ev * e[:, 1:]) * z + Ed * (lerp(di, do, smooth(0, 1, f)) + rg_ * np.sin(np.pi * f ** .62) ** .9)[:, None])
    v = np.stack(v, 1).reshape(-1, 3); i, j = np.meshgrid(np.arange(n), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); d = (((i + 1) % n) * m + j).ravel(); f = np.concatenate([np.c_[a, d, a + 1], np.c_[d, d + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ Ed).sum() > 0 else f[:, ::-1]; K.pal('lid', ['#0d1830']); K.pals['lid']['fn'] = lambda t, u, P, N: (mix(ramp([X('#04051a'), X('#1b2a86'), X('#2b46b8')], np.clip(t * 1.6, 0, 1)), navy(P, N), smooth(.45, .92, t)), 0 * t, 0 * t + .30, 0 * P); K.parts.append(((v, f, np.c_[np.tile(s_, n) * .998 + 2 * K.T('lid'), np.repeat(np.arange(n) / n, m)]), 8, 'head', True))
lids()
def on(z, v): a = v * np.pi; zc = V(0, float(atz(z, CY)), z); return K.hit(zc, V(np.sin(a), np.cos(a) * float(atz(z, CH) / atz(z, CW)), 0), .9)
# ------------------------------------------------ smooth plates, grown and few: the war mark over the eye and three at the shoulder
eyed = lambda P: np.hypot((P[:, 2] - (K.hc[2] + EY[2]) + .000) / .106, (P[:, 1] - (K.hc[1] + EY[1]) - .000) / .074)   # distance to the eye, 1 on the dark ring round it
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
MARK = Stroke([(1.135, .372), (1.060, .338), (.930, .306), (.770, .292), (.570, .298), (.320, .330)], [.0015, .028, .066, .072, .042, .002], 2., 3., 5.); K.pal('mark', ['#ffffff']); shell(MARK, 'mark', .015, 14, 493, bone='head')
# ------------------------------------------------ the sabre
def navy(P, N):
    """The dark of the back: indigo ink on top, ultramarine where light slides down the side and more of it the nearer the water comes."""
    up = N[:, 1] * .55 + .45 * np.clip((P[:, 1] - 1.1) / .7, -1, 1); st_ = noise3(P * V(5.5, 5.5, .8), 1.5, 3) - .5; c = mix(NAVY, INK, smooth(.05, .75, up + st_ * .5)); c = mix(c, SEA, smooth(.30, -.40, up + st_ * .4) * .60); g = smooth(.75, -.25, P[:, 2]); c = mix(c, mix(SEA, ULTRA, smooth(.2, -.4, P[:, 2])), g * .75); return c * (1 + .30 * st_)[:, None]
def crest(x):
    """One running wave after the other, steep in front, long behind: the hamon."""
    x = x % 1; return np.where(x < .68, smooth(0, .68, x), 1 - smooth(.68, 1., x) ** 1.0) + .18 * np.exp(-((x - .74) / .06) ** 2)
# ------------------------------------------------ teeth: a few, small, rooted behind the lip
K.pal('tooth', ['#d9d2bd', '#fffdf4'])
def outer(y, z):
    "The outermost skin at height y, seen from the side (the mouth is hollow, so look from outside)."
    x = np.linspace(.50, .02, 400); f = field(K.base, np.c_[x, x * 0 + y, x * 0 + z]); return V(x[np.argmax(f < 0)], y, z)
def fang(z, L_, r, up):
    y = float(my_(h(0, 0, z)[2])); g = -1 if up else 1; a = outer(y + g * .030, h(0, 0, z)[2]); n = unit(grads(K.base, a[None])[0] * V(1, 0, 1)); o = a * V(1, 0, 1) - n * .130 + V(0, y, 0); K.hard2([o + V(0, g * .026, 0), o + V(0, g * .008, 0), o - V(0, g * .012, 0), o - V(0, g * L_, .004)], np.array([r, r * 1.05, r * .78, r * .10]), 'tooth', 'jaw' if up else 'head', n=7, seg=8, up=(0, 0, 1))
for i, z in enumerate(np.linspace(.060, .240, 8)): fang(z, .044, .0140, False); fang(z + .0130, .042, .0132, True)
# ------------------------------------------------ the water: clear skins with their own paint. Every piece has a band of one picture: t runs from the root to the end, q across
WAT = []; BAND = dict(tail=(0, 640), sabre=(640, 1152), fluke=(1152, 1536), wing=(1536, 1920)); WS = (1920, 2048)      # rows of the picture; height, width
def addwater(v, f, t, q, band): y0, y1 = BAND[band]; WAT.append((v, f, np.c_[.004 + .992 * np.clip(t, 0, 1), (y0 + 6 + np.clip(q, 0, 1) * (y1 - y0 - 12)) / WS[0]], band))
def quad(n, m): i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); return np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]])
def wall():
    """The clear body: starts as a film that washes over the skin, follows the ribs, then stands alone round the calves."""
    n, m = 74, 41; s = np.linspace(0, 1, n); a = np.linspace(0, TAU, m); S_, A_ = [q.ravel() for q in np.meshgrid(s, a, indexing='ij')]; zf = lerp(-.10, .62, (.5 - .5 * np.cos(A_)) ** .8); z = lerp(zf, -2.95, S_ ** 1.12); o = np.c_[z * 0, atz(z, CY), z]; w, hh = atz(z, CW), atz(z, CH); d0 = np.c_[np.sin(A_) * w, np.cos(A_) * hh, z * 0]; R0 = np.linalg.norm(d0, axis=1); d = d0 / R0[:, None]
    t = np.linspace(.03, .80, 60); g = np.stack([field(K.base, o + d * q) for q in t], 1); ins = g < 0; last = np.where(ins.any(1), ins.shape[1] - 1 - np.argmax(ins[:, ::-1], 1), 0); rs = np.where(ins.any(1), t[last] + .013 * (1 - np.clip(-g[np.arange(len(z)), last] / .013, 0, 1)) , 0); rs = np.where(z > -.72, np.minimum(rs, R0 * 1.16), 0)
    R1 = np.maximum(rs + .010 + .010 * smooth(0, .1, S_), R0 * 1.015); R1 = gaussian_filter(R1.reshape(n, m)[:, :-1], (1.0, .8), mode=('nearest', 'wrap')); R1 = np.c_[R1, R1[:, :1]].ravel(); lip = .012 * np.exp(-((S_ - .045) / .020) ** 2); wv = .014 * np.sin(A_ * 2 + S_ * 21) * smooth(.12, .4, S_) * smooth(1., .7, S_) * (w / .4) ** .5; v = o + d * (R1 + lip + wv)[:, None]; f = quad(n, m); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * d[f[:, 0]]).sum() > 0 else f[:, ::-1]; addwater(v, f, S_, A_ / TAU, 'tail')
from scipy.ndimage import gaussian_filter
wall()
def blade(L, T, th, band, M, N_, n0, flute=.16, scal=None, mirror=False, camber=0.):
    """A sheet of water between a front and a back edge: lens section, keen edges, long shallow flutes along the current. Returns the two edges and the normal."""
    s = np.linspace(0, 1, M) ** .95; A_, B_ = [catmull(np.array(q, float), 400)[(s * 399).astype(int)] for q in (L, T)]
    if scal: am, cn = scal; B_ = B_ + unit3(B_ - A_) * (am * crest(s * cn) * smooth(.10, .3, s) * smooth(1., .9, s))[:, None]
    c = .5 - .5 * np.cos(np.linspace(0, np.pi, N_)); mid = (A_ + B_) / 2; sp = unit3(np.gradient(mid, axis=0)); ch = unit3(B_ - A_ + 1e-9 * V(0, 0, -1)); ch[-1] = ch[-2]; n = unit3(np.cross(ch, sp)); n = n * np.sign(n @ V(*n0))[:, None]; P = A_[:, None] + (B_ - A_)[:, None] * c[None, :, None] + n[:, None] * (camber * np.sin(np.pi * c)[None] * np.linalg.norm(B_ - A_, axis=1)[:, None])[..., None]
    hh = th * np.interp(s, [0, .25, .7, 1], [1., .74, .36, .06])[:, None] * (4 * c * (1 - c))[None] ** .62; hh = hh * (1 + flute * np.cos(TAU * (c[None] * 4.2 - s[:, None] * .7))); hh = np.maximum(hh, .0010); m = M * N_
    v = np.concatenate([(P + n[:, None] * hh[..., None]).reshape(-1, 3), (P - n[:, None] * hh[..., None]).reshape(-1, 3)]); f = quad(M, N_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * n[f[:, 0] // N_]).sum() > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m]); t, q = np.tile(np.repeat(s, N_), 2), np.tile(np.tile(c, M), 2); addwater(v, f, t, q, band)
    if mirror: addwater(v * V(-1, 1, 1), f[:, ::-1], t, q, band)
    return A_, B_, n, sp
SA = blade([(0, 1.620, .760), (0, 1.930, .590), (0, 2.360, .330), (0, 2.850, -.080), (0, 3.290, -.660), (0, 3.540, -1.330), (0, 3.520, -1.980)], [(0, 1.600, -.720), (0, 1.850, -.560), (0, 2.170, -.500), (0, 2.560, -.650), (0, 2.950, -.990), (0, 3.280, -1.440), (0, 3.520, -1.980)], .092, 'sabre', 60, 19, (1, 0, 0))
FA_ = blade([(0, 1.640, -2.720), (.360, 1.790, -2.840), (.820, 1.980, -3.060), (1.240, 2.110, -3.420), (1.500, 2.080, -3.940)], [(0, 1.770, -3.180), (.290, 1.840, -3.240), (.640, 1.965, -3.400), (1.050, 2.070, -3.640), (1.500, 2.080, -3.940)], .058, 'fluke', 34, 13, (0, 1, 0), scal=(.050, 5.), mirror=True)
WA = blade([(.240, 1.180, .880), (.600, .980, .870), (.980, .770, .660), (1.310, .590, .240), (1.480, .500, -.340)], [(.240, 1.040, .400), (.550, .900, .330), (.860, .740, .140), (1.180, .600, -.080), (1.480, .500, -.340)], .064, 'wing', 36, 13, (.4, .8, .1), scal=(.045, 5.), mirror=True)
def waterimage():
    H_, W_ = WS; C, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3))
    def put(band, c, a, e): y0, y1 = BAND[band]; k = y1 - y0; C[y0:y1], AL[y0:y1], EM[y0:y1] = c.reshape(k, W_, 3), a.reshape(k, W_), e.reshape(k, W_, 3)
    def co(band): y0, y1 = BAND[band]; k = y1 - y0; q, t = np.meshgrid(np.clip((np.arange(k) - 6) / (k - 12), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij'); return t.ravel(), q.ravel()
    # the clear body
    t, q = co('tail'); a = q * TAU; L_ = 3.3; P = np.c_[np.sin(a) * .5, np.cos(a) * .5, t * L_]; n1 = noise3(P * V(1, 1, .7), 3.2, 3) - .5; n2 = noise3(P * V(1, 1, .5) + 4, 9., 3) - .5; w = np.stack([noise3(P + o, 2.4, 2) for o in (0., 7.)], 1) - .5; Q = P * V(1.2, 1.2, .55) + np.c_[w, w[:, :1]] * .30; ca = smooth(.17, .0, cracks(Q, .21, 5, .5)[2]) ** 1.7
    top = smooth(.50, 1., np.cos(a)); bel = smooth(.60, 1., -np.cos(a)); c = ramp([X('#1a3fd0'), X('#1c62dc'), X('#2196e4'), X('#4accee'), X('#a8f3fb')], np.clip(.02 + .95 * t + .30 * n1, 0, 1)); al = .30 + .10 * n1 + .34 * top + .28 * bel + .34 * smooth(.78, 1., t) + .22 * smooth(.34, .10, t); c = mix(c, X('#c9faff'), ca * .34); al = al + ca * .11
    e = c * (.08 + .08 * ca)[:, None]
    for k_, (p0, sp_, wd) in enumerate(((.105, .10, .0085), (.375, .05, .0075))):      # two tide lines go on in the water, on both sides
        for g in (1, -1): d = np.abs(((q * g) % 1) - (p0 + sp_ * t + .010 * np.sin(t * 13 + k_)) % 1); d = np.minimum(d, 1 - d); wl = wd * smooth(.10, .30, t) * smooth(1.0, .55, t); ln = smooth(wl + .0022, wl - .0022, d) * smooth(.0008, .0022, wl); c = mix(c, WHITE, ln * .85); al = np.maximum(al, ln * .85); e = e + mix(WHITE, CYAN, .35) * (ln * .30)[:, None]
    # the edge: a row of small breaking waves that reach forward over the skin, lace behind them
    n3 = noise3(P * V(1, 1, 1.), 16., 3); lob = np.abs(np.sin(a * 3.5 + .5 * np.sin(a * 2))) ** .75; lo2 = np.abs(np.sin(a * 4.5 + 1.1 + .4 * np.sin(a * 3))) ** .75; e1 = t - (.105 - .066 * lob + .012 * n1); e2 = t - (.165 - .070 * lo2 + .014 * n1); rim = smooth(-.0012, .0012, e1) * smooth(.0125, .0075, e1); rim2 = smooth(-.0012, .0012, e2) * smooth(.0085, .0045, e2) * .85; lace = smooth(.0, .004, e1) * smooth(.050, .012, e1) * smooth(.085, .030, np.abs(n3 - .5) + e1 * 1.1); fo = np.maximum(np.maximum(rim, rim2), lace); c = mix(c, WHITE, fo); al = np.maximum(al * smooth(.0, .012, e1), fo * .97); e = mix(e, WHITE * .24, fo); put('tail', c, np.clip(al, 0, 1), e)
    # blades: sabre, flukes, paddles
    for band, L_, solid, foam, back in (('sabre', 2.9, 1., .075, .35), ('fluke', 1.8, .0, .055, 1.), ('wing', 1.7, .35, .050, 1.)):
        t, q = co(band); st_ = noise3(np.c_[q * 17 + .8 * np.sin(t * 5), t * L_ * 1.1, t * 0], 1., 3) - .5; n2 = noise3(np.c_[t * L_ * 7, q * 6, t * 0 + 3], 1., 3) - .5; Q = np.c_[t * L_ * .55 + .05 * st_, q * .62, t * 0]; ca = smooth(.17, 0, cracks(Q, .20, 9, .5)[2]) ** 1.7
        c = ramp([X('#17208a'), X('#1c49d4'), X('#2090e2'), X('#4fd2ee'), X('#b6f7fb')], np.clip((.02 if solid else .30) + (.98 if solid else .70) * t ** .9 + .16 * (q - .4) + .42 * st_, 0, 1)); al = lerp(.98, .62, smooth(.02, .45, t)) if solid == 1. else lerp(.55 if not solid else .80, .60, smooth(0, .4, t)); al = al + .30 * st_ + .10 * ca; c = mix(c, X('#c9faff'), ca * .34 * smooth(.12, .4, t)); fl = smooth(.80, .98, np.abs(((q * 5.2 - t * .8 + .35 * st_) % 1) - .5) * 2); c = mix(c, X('#9fefff'), fl * .45 * smooth(.05, .3, t)); al = al + fl * .18; e = c * (.10 + .16 * smooth(.2, .9, t))[:, None]
        hb = (foam + foam * .85 * crest(t * L_ * 3.1 + .1)) * smooth(.0, .16, t) * np.interp(t, [0, .25, .7, 1], [.45, .75, 1.6, 4.] if band == 'sabre' else [.8, 1., 1.5, 4.]); d = q - hb; fr = smooth(.010, -.010, d + .012 * n2); ln = np.exp(-((d - .030 * np.interp(t, [0, .7], [.7, 1.4])) / .009) ** 2) * smooth(.06, .16, t) * .8; c = mix(c, WHITE, np.maximum(fr, ln * .8)); al = np.maximum(al, np.maximum(fr, ln * .9)); e = mix(e, mix(WHITE, CYAN, .25) * .30, np.maximum(fr, ln))
        bw = back * (.030 + .070 * crest(t * 5. if band != 'sabre' else t * 8.)) * smooth(.06, .25, t) * np.interp(t, [0, .7, 1], [1, 1.4, 3.]); bf = smooth(.010, -.010, (1 - q) - bw + .02 * n2); c = mix(c, WHITE, bf); al = np.maximum(al, bf * .98); e = mix(e, mix(WHITE, CYAN, .25) * .26, bf); put(band, c, np.clip(al, 0, 1), e)
    im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8); return Image.fromarray(np.dstack([im(srgb(C)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
# ------------------------------------------------ foam: curls that hook over where the water breaks, and the drops they throw
K.pal('foam', ['#bfeefc', '#f3fcff', '#ffffff'], rough=.5); K.pals['foam']['fn'] = lambda t, u, P, N: (mix(X('#a9e6fa'), WHITE, smooth(.0, .35, t)), 0 * t, 0 * t + .5, mix(CYAN, WHITE, .7) * (.12 + .10 * t)[:, None])
def curl(p, along, out, side, L_, r, bone, mirror): along, out = unit(along), unit(out); K.hard2([p - out * r * 2.2 - along * r * 1.0, p + along * L_ * .24 + out * L_ * .05, p + along * L_ * .62 + out * L_ * .155, p + along * L_ * .94 + out * L_ * .10, p + along * L_ * 1.08 - out * L_ * .05], np.array([r * 1.2, r * 1.15, r * .80, r * .42, r * .06]), 'foam', bone, mirror, up=tuple(unit(np.cross(along, out))), n=11, seg=7)
rg = np.random.default_rng(4)
def fringe(E, C, fr, Ls, bone, mirror, r=.024, drops=0):
    """Curls along an edge E; C is the other edge, so E - C points out of the blade."""
    T = unit3(np.gradient(E, axis=0)); n = len(E) - 1
    for i, f in enumerate(fr):
        j = int(f * n); o = unit(E[j] - C[j]) if np.linalg.norm(E[j] - C[j]) > .05 else unit(E[j - 3] - C[j - 3]); curl(E[j], T[j] + o * .15, o, None, Ls * (1. if i % 2 == 0 else .62) * (.75 + .5 * f), r * (1. if i % 2 == 0 else .74), bone, mirror)
        if i < drops: g = E[j] + T[j] * Ls * rg.uniform(1.0, 2.0) + o * Ls * rg.uniform(.3, 1.0) + V(*rg.normal(0, .025, 3)); K.ball(g, rg.uniform(.010, .026), 'foam', bone, mirror)
fringe(SA[0], SA[1], (.44, .53, .62, .70, .78, .85, .92, .975), .25, 'fin', False, .040, 8); fringe(SA[1], SA[0], (.82, .92), .13, 'fin', False, .022)
fringe(FA_[1], FA_[0], (.46, .66, .82, .95), .17, 'flaR', True, .026, 3); fringe(WA[1], WA[0], (.56, .74, .89), .15, 'pfbR', True, .022, 2)
# ------------------------------------------------ thirty calves of light, one stream
def calfmesh():
    s = np.array([0, .05, .16, .32, .50, .68, .84, 1.]); r = np.array([.02, .42, .82, 1., .90, .56, .27, .13]) * .165; m = 7; a = np.arange(m) / m * TAU; v = [np.c_[np.sin(a) * q * .88, np.cos(a) * q + .05 * np.sin(np.pi * u) * 1., np.full(m, .5 - u)] for u, q in zip(s, r)]; v = np.vstack(v); i, j = np.meshgrid(np.arange(7), np.arange(m), indexing='ij'); k = (i * m + j).ravel(); d = (i * m + (j + 1) % m).ravel(); f = np.concatenate([np.c_[k, k + m, d], np.c_[k + m, d + m, d]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f[:, 0]] - V(0, .02, 0) * 1)[:, :] * V(1, 1, 0)).sum() > 0 else f[:, ::-1]; t = [np.repeat(s, m)]; V_, F_, U_ = [v], [f], [np.zeros(len(v))]; n = len(v)
    def fin(p, q, r_, tip, th):      # a small keeled leaf: three points at the root line, one tip
        nonlocal n; p, q, r_, tip, th = map(np.array, (p, q, r_, tip, th)); w = np.array([p, q, r_ + th, r_ - th, tip]); V_.append(w); g = np.array([(0, 2, 4), (2, 1, 4), (3, 0, 4), (1, 3, 4)]); F_.append(np.concatenate([g, g[:, ::-1]]) + n); U_.append(np.ones(5)); t.append(np.array([.3, .3, .3, .3, 1.])); n += 5
    fin((0, .17, .14), (0, .15, -.12), (0, .15, .0), (0, .40, -.16), (.022, 0, 0))
    for g in (1, -1): fin((g * .10, -.06, .22), (g * .10, -.07, .06), (g * .10, -.07, .14), (g * .34, -.17, .0), (0, .018, 0)); fin((g * .0, .0, -.44), (g * .0, .0, -.58), (g * .03, .0, -.50), (g * .27, .01, -.68), (0, .018, 0))
    return np.vstack(V_), np.concatenate(F_), np.concatenate(t), np.concatenate(U_)
K.pal('calf', ['#ffffff']); K.pals['calf']['fn'] = lambda t, u, P, N: (mix(WARM, WHITE, .35 + .3 * N[:, 1]), 0 * t, 0 * t + .6, mix(X('#ffcf73'), X('#fff6dc'), smooth(.9, .1, u) * .75) * .92); K.pal('stream', ['#ffffff']); K.pals['stream']['fn'] = lambda t, u, P, N: (0 * P + AQUA, 0 * t, 0 * t + .5, mix(AQUA, WARM, .35) * .55); CALF = []
cv, cf, ct, cu = calfmesh(); gr = np.random.default_rng(11)
def stream(f, k):
    """Where the current runs inside the body: a slow turn round the middle line. k: distance from the middle, 0..1, and the phase."""
    z = lerp(-.30, -2.70, f); a = 5.2 * f + k[1]; R_ = k[0] * np.interp(f, [0, .7, 1], [.62, .60, .46]); return np.stack([np.sin(a) * atz(z, CW) * R_, atz(z, CY) + np.cos(a) * atz(z, CH) * R_, z], -1)
for i in range(30):
    f = (i + .3) / 30.; k = (gr.uniform(.80, 1.05), i * 2.399 - 4.2 * f); p = stream(np.array(f), k); q = stream(np.array(max(f - .03, 0.)), (k[0] * .8, k[1])); d = unit(q - p + V(*gr.normal(0, .012, 3))); L_ = lerp(.330, .185, f ** .9) * gr.uniform(.90, 1.08); u_ = unit(V(gr.normal(0, .25), 1, 0) - d * d[1]); x_ = np.cross(u_, d); M3 = np.stack([x_, unit(np.cross(d, x_)), d], 1); K.parts.append(((cv @ M3.T * L_ + p, cf, np.c_[ct * .998 + 2 * K.T('calf'), cu]), 8, 'body3', False)); CALF.append((p, len(cv)))
for ph in (.4, 2.5, 4.6): ff = np.linspace(.0, 1., 12); K.hard2([stream(np.array(q), (1.35, ph)) for q in ff], np.r_[.0010, np.full(5, .0045), np.linspace(.0040, .0010, 6)], 'stream', 'body4', False, n=64, seg=5)
# ------------------------------------------------ the painted body
SCAR = [Stroke([(.44 - .05 * i, .425 + .046 * i), (.30 - .05 * i, .478 + .046 * i), (.12 - .04 * i, .500 + .048 * i)], [.0010, .0066 - .0011 * i, .0010], 2.) for i in range(3)]
ECHO = [Stroke([(1.090, .276), (.960, .238), (.780, .212), (.580, .210), (.360, .230), (.100, .272)], [.0010, .0115, .0150, .0120, .0080, .001], 2.), Stroke([(.990, .196), (.850, .164), (.670, .146), (.470, .150), (.260, .176)], [.0010, .0075, .0095, .0070, .001], 2.)]
def markp(t, u, P, N): ax = np.abs(2 * u - 1); c = mix(WHITE, MIST, smooth(.80, 1., ax) * .55 + .10 * smooth(.5, 1., t)); return c, 0 * t, np.full(len(t), .34), mix(CYAN, WHITE, .55) * (.16 + .22 * smooth(.55, 1., ax))[:, None]
K.pals['mark']['fn'] = markp
HSCAR = [Stroke([(1.405 - .030 * i, .170 + .048 * i), (1.345 - .030 * i, .232 + .046 * i), (1.265 - .022 * i, .262 + .038 * i)], [.0010, .0056 - .0010 * i, .0010], 2.) for i in range(3)]
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w, hh, yc = atz(z, CW), atz(z, CH), atz(z, CY); v = np.arctan2(x / w, (y - yc) / hh) / np.pi; r = np.hypot(x / w, (y - yc) / hh); limb = smooth(1.16, 1.34, r) * smooth(1.10, 1.00, z) * smooth(.10, .20, z) * (y < 1.25); body = 1 - limb; c = navy(P, N); rel = np.zeros(n); em = np.zeros((n, 3))
    # foam white: chin, throat and breast up to the mouth line; it narrows and runs out between the paddles
    lip = (K.my(P) - yc); vm = np.arctan2(x / w, lip / hh) / np.pi; vb = np.interp(z, [-.10, .15, .40, .62, .82, 1.00, 1.12, 1.22], [1.02, .930, .858, .800, .735, .660, .606, .572]); up = smooth(1.165, 1.235, z); sd = np.where(up > .5, lip - (y - yc), (v - lerp(vb, vm, up)) * LV * hh / .46); wm = smooth(-.0045, .0045, sd) * body
    fo = noise3(P, 7., 3); wc = mix(WHITE, MIST, smooth(.72, 1.05, v + (fo - .5) * .2) * .8); wc = mix(wc, AQUA, smooth(.80, 1.02, v) * .60); c = mix(c, wc, wm); em += mix(wc, AQUA, .4) * (.20 * wm)[:, None]
    # tide lines: the echoes that a wave leaves on the sand, each one thinner and further out, brightest at the cheek
    bk = smooth(1.20, 1.06, z); wob = .010 * np.sin(z * 9. + 1.) + .018 * (fo - .5)
    for i, (d, wd) in enumerate(((.036, .0135), (.092, .0105), (.156, .0080), (.228, .0056))): dd = d * (1 + .8 * smooth(.9, .0, z)); ln = smooth(wd + .003, wd - .003, np.abs(-sd - dd - wob * (1 + i * .5))) * (1 - wm) * body * bk * smooth(-.05 - .1 * i, .25, z); lc = mix(WHITE, CYAN, .12 + .24 * i); c = mix(c, lc, ln * .95); em += lc * (ln * (.62 - .07 * i))[:, None]
    ed = eyed(A)
    for i, R in enumerate(ECHO): a, t, _ = R(z, v); a = a * body * smooth(1.0, 1.25, ed); lc = mix(WHITE, CYAN, .25 + .25 * i); c = mix(c, lc, a * .92); em += lc * (a * (.48 - .10 * i))[:, None]
    a, t, xs = MARK(z, v); mk = a * body * smooth(.98, 1.10, ed); c = c * (1 - .35 * smooth(1.8, .8, ed) * body)[:, None]; c = mix(c, WHITE, mk); em += mix(CYAN, WHITE, .5) * (mk * .18)[:, None]
    for R in SCAR + HSCAR: a, t, _ = R(z, v); a = a * body; c = mix(c, X('#e6eefc'), a * .95); em += X('#dfe9ff') * (a * .45)[:, None]; rel += .0022 * a      # silver threads
    # the ink runs out: every tongue goes from ultramarine to light
    tz = np.max([smooth(.10, .0, np.abs(A - T_[np.clip(np.searchsorted(-T_[:, 2], -z), 0, 12)]).max(1)) * f_[np.clip(np.searchsorted(-T_[:, 2], -z), 0, 12)] for T_, f_ in TONG], 0) * smooth(.0, -.25, z); c = mix(c, mix(ULTRA, CYAN, smooth(.35, .95, tz)), smooth(.10, .75, tz)); em += mix(ULTRA, AQUA, smooth(.4, 1., tz)) * (.55 * smooth(.30, 1., tz))[:, None]
    # head: a fold where the neck begins, the blowhole, a wet shine over the forehead
    nk = z - (1.010 - .16 * (v - .45)); fold = np.exp(-(nk / .020) ** 2) * smooth(.44, .56, v) * smooth(.80, .66, v) * body * (1 - wm); rel -= .0040 * fold; bh = np.exp(-(((z - 1.120 - 6. * x * x) / .007) ** 2)) * smooth(.045, .030, x) * (y > 1.4); rel -= .006 * bh; c = mix(c, INK * .6, bh * .9)
    hd = smooth(.98, 1.12, z) * body; K.wetf = hd * smooth(.62, .30, v)
    if (limb > .01).any(): tt = smooth(.40, 1.00, x); lc = mix(mix(NAVY, ULTRA, smooth(.0, .7, tt)), CYAN, smooth(.55, 1., tt)); lc = lc * (1 + .5 * (fbm1(x * 5, z * 22, 3.) - .5))[:, None]; c = mix(c, lc, limb); em = em * (1 - limb)[:, None] + CYAN * (.5 * smooth(.5, 1., tt) * limb)[:, None]
    mc = np.hypot((z - MZ[0] - .010) * .6, y - MYY[0] + .006); c = mix(c, INK, smooth(.026, .009, mc) * .85)
    K.rel = rel; K.limb = limb; K.cut = np.ones(n); K.em_ = em; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """The sea at night with one calf of light in it: ripples run out from the pupil, the innermost is warm."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = .02, .05, .74; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); wv = r + .018 * np.sin(a * 5 + 1.) + .010 * np.sin(a * 11)
    I = ramp([X('#d8fbff'), X('#7be6f6'), X('#2fb0e6'), X('#1d5fd0'), X('#122a86')], np.clip(r, 0, 1).ravel() ** 1.15).reshape(*n, 3)
    for r0, k_ in ((.56, .75), (.70, .60), (.83, .45)): I = mix(I, X('#e8fdff'), np.exp(-((wv - r0) / .020) ** 2) * k_); I = mix(I, X('#12328c'), np.exp(-((wv - r0 - .055) / .035) ** 2) * k_ * .55)
    I = mix(I, WARM, np.exp(-((wv - .425) / .040) ** 2) * .9); W = mix(np.broadcast_to(X('#22307c'), I.shape), X('#080a26'), smooth(1., 1.6, r)); c = mix(W, I, smooth(1.03, .96, r))
    pm = smooth(1.05, .93, r / .385); c = mix(c, X('#04051a'), pm); sh = smooth(-.40, -.02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = c * (smooth(1.0, .55, r) * (1 - pm) * (1 - .70 * sh))[..., None] * .42
    cp = np.array([(-1., .10), (-.80, .42), (-.35, .58), (.02, .55), (.12, .98), (.30, .50), (.62, .22), (.86, .16), (1.12, .42), (1.05, .02), (1.18, -.34), (.80, -.10), (.40, -.12), (.02, -.02), (-.10, -.38), (-.28, -.06), (-.75, -.12)]) * .165 + V(ix + .02, iy - .150); cd = poly(x.ravel(), y.ravel(), cp).reshape(n); ca = smooth(.012, -.012, cd); c = mix(c, WARM, ca * .95); e = mix(e, WARM, ca * .85)
    h1 = smooth(1.25, .55, np.hypot(dx + .17, (dy - .17) * 1.1) / .115); c = mix(c, V(1, 1, 1), h1); e = mix(e, V(1, 1, 1), h1 * .7); inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#070928'), c.shape), c, inn); e = e * inn[..., None]; return np.dstack([c, smooth(.012, -.012, d - .035)]), e
hero.eye_paint = iris
K.coat('#0a0c33', '#141c63', '#f7fbff', 'slick', .05, relief=.06, tone=.0, bellyw=.5, mouthc='#3a1420', rough=.42, marks=[coat])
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
    bi = {q[0]: i for i, q in enumerate(bones)}; lips(parts[0]); v, w = parts[0]['v'], parts[0]['w'].copy(); names, _ = chainw(v[:2, 2]); ii = [bi[q] for q in names]
    def body(P): o = np.zeros((len(P), len(bones)), np.float32); o[:, ii] = chainw(P[:, 2])[1]; return o
    def two(P, s, a, c, n1, n2):      # body, first bone, second bone along a fin
        o = body(P); f1, f2 = smooth(*a, s), smooth(*c, s); o *= (1 - f1)[:, None]; o[:, n1] += f1 * (1 - f2); o[:, n2] += f1 * f2; return o
    finw = lambda P: two(P * V(1, 1, 0) + np.c_[P[:, 0] * 0, P[:, 0] * 0, np.clip(P[:, 2], -.45, .5)], (P[:, 1] - 1.72) / 1.85, (0., .30), (.30, .80), bi['fin'], bi['finb'])
    def limbw(P, n, a, c):
        o = np.zeros((len(P), len(bones)), np.float32)
        for g, sd in ((P[:, 0] >= 0, 'R'), (P[:, 0] < 0, 'L')): o[g] = two(P[g], np.abs(P[g][:, 0]), a, c, bi[n + 'a' + sd], bi[n + 'b' + sd])
        return o
    fin, flk, wng = w[:, bi['fin']] > .5, (w[:, bi['flaR']] + w[:, bi['flaL']]) > .5, (w[:, bi['pfbR']] + w[:, bi['pfbL']] > .5) & (np.abs(v[:, 0]) > .85)
    t = w[:, ii].sum(1, keepdims=True); w[:, ii] = t * chainw(v[:, 2])[1]; w[fin] = finw(v[fin]); w[flk] = limbw(v[flk], 'fl', (.02, .28), (.50, 1.05)); w[wng] = limbw(v[wng], 'pf', (.26, .46), (.62, 1.06))
    vi = 0      # each calf stays whole: all its corners follow the place where its middle swims
    C_ = np.array([c for c, _ in CALF]); inn = np.nonzero((v[:, 2] < -.12) & (np.abs(v[:, 0]) < .45) & ~fin & ~flk)[0]; dd, kk = KD(C_).query(v[inn]); cw = body(C_); m = (dd < .24) & (w[inn][:, ii].sum(1) > .5) & CALFV(v[inn], kk); w[inn[m]] = cw[kk[m]]
    jt = np.array(bones[bi['pfaR']][2], float) + V(.05, 0, 0); far = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - jt, axis=1); near = np.nonzero(far < .46)[0]; g = np.unique(np.floor(v[near] / .022).astype(int), axis=0, return_index=True)[1]; Q_ = v[near][g]; wu = w[near][g]; dd, kk = KD(Q_).query(Q_, k=24); gk = np.exp(-(dd / .045) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(.44, .24, far[near][g])[:, None]
    for _ in range(12): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
    dd, kk = KD(Q_).query(v[near], k=8); gk = np.exp(-(dd / .018) ** 2) + 1e-9; gk /= gk.sum(1, keepdims=True); w[near] = lerp(w[near], (wu[kk] * gk[..., None]).sum(1), smooth(.46, .40, far[near])[:, None]); parts[0]['w'] = w
    WV, WF, WU, WW, n = [], [], [], [], 0; T_ = KD(v[near]) 
    for p, f, uv, band in WAT:
        if band == 'tail': q = body(p)
        elif band == 'sabre': q = finw(p)
        elif band == 'fluke': q = limbw(p, 'fl', (.02, .28), (.50, 1.05))
        else: q = limbw(p, 'pf', (.26, .46), (.62, 1.06)); q = lerp(w[near][T_.query(p)[1]], q, smooth(.42, .66, np.abs(p[:, 0]))[:, None])
        WV.append(p); WF.append(f + n); WU.append(uv); WW.append(q); n += len(p)
    WV, WF = np.vstack(WV), np.concatenate(WF); un, iv = np.unique(np.round(WV, 5), axis=0, return_inverse=True); nn = normals(un, iv.ravel()[WF])[iv.ravel()]; nb = np.vstack([normals(p, f) for p, f, _, _ in WAT]); tl = np.concatenate([np.full(len(p), q == 'tail') for p, _, _, q in WAT]); col, em = waterimage(); water = dict(name='water', v=WV, n=np.where(tl[:, None], nn, nb), uv=np.vstack(WU), f=WF, w=np.vstack(WW).astype(np.float32), color=col, emit=em, rough=.22, double=False); WG0(path, bones, parts + [water], **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
def CALFV(P, k):
    """True for the corners of the calves: they lie well inside the wall and away from the ink."""
    return field(K.base, P) > .004
kit.write_glb = write
K.pose = dict(root=[.02, 0, .14], body0=[-.08, .22, 0], head=[-.02, .30, .06], body2=[.10, -.10, 0], body3=[.12, -.12, 0], body4=[.14, -.10, 0], body5=[.16, .02, 0], body6=[.18, .12, 0], body7=[.20, .24, -.10], fin=[-.04, 0, 0], finb=[.05, .06, 0], flaR=[-.10, 0, .12], flaL=[-.10, 0, -.12], flbR=[-.14, 0, .10], flbL=[-.14, 0, -.10], pfaR=[.26, -.19, -.10], pfbR=[.10, 0, -.12], pfaL=[.05, .15, -.30], pfbL=[.08, 0, -.12], jaw=[-.010, 0, 0])
K.save(res=.0074, tris=72000)
