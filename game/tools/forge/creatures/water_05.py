"""WATER 5. LUTRAVIER the otter, the River Duelist: it fights with good manners, and it loses on purpose, because the water is the best part.

ONE IDEA: a fencer made by the river. The river gave it what a duelist needs and every piece is part of its body: a round shield (the scallop that has grown on its back
since it was a pup), two blades (the fins along its forearms) and the stance (an otter really does stand up tall to look you in the eye).
REAL ANIMAL: river otter. Body as long as three heads and more, neck as thick as the head, short strong legs, webbed toes, a heavy tail that props it up like a third leg,
flat broad head, small low ears, big whisker pads. The LENGTH of the body is the exaggerated feature.
WHY WATER: rivers and kelp beds. Wet fur that parts into points, webbing, scallop and river-blue fins, one favourite pebble in the skin pocket under its arm (real otters have one).
RING: the shield, a full round scallop shell bedded in a chestnut band of fur, with one chip in the rim from its only serious fight.
MOTIF: the scallop fan. Big: the shield. Medium: the ribbed forearm blades and the webbed feet. Small: the row of arcs where chestnut meets cream along the flank.
FLOW: whiskers, cheeks, throat, flank line, tail, one long S. COLOUR: 60 chestnut, 30 cream, 10 river blue (only the blades and the rim of the shield shimmer).
POSE: up on its hind legs with the tail as a prop, side on, one blade forward, looking round at you: en garde, and rather hoping you will push it in.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from scipy.spatial import cKDTree as KD
from scipy.interpolate import PchipInterpolator as PI
X = hexc; TAU = 2 * np.pi
UMBER, CHEST, TAN, CREAM, WARM, RIVER, AQUA, DEEP, NIGHT = [X(q) for q in ('#3a1f12', '#6f3f22', '#9c6237', '#f6ead2', '#e6c79c', '#3f8fd6', '#a9dcf2', '#1c4f8c', '#120c0c')]
class Otter(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): c, hm, ro, em = super()._skin(P, N); return c, hm + s.rel, np.where(s.wet > .02, lerp(ro, .34, s.wet), ro), em
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; x_, y_ = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; v, n = eyeball(x_, y_); e['v'] = np.vstack([v, v * V(-1, 1, 1)]); e['n'] = np.vstack([n, n * V(-1, 1, 1)]); return e
K = Otter('water_05'); K.lift = 0.; K.alive = .6; K.shade = (.66, .52, .50); b = K.b; B = b.bone; UP = V(0, 1, 0)
K.H = H = .70; K.hc = V(0, .720, .960); K.S, K.L = .52, .6; h = K.h
# ------------------------------------------------ the long body: tail root to throat. z, y, half width, half height
ST = np.array([(-.900, .430, .098, .100), (-.700, .470, .172, .178), (-.480, .512, .178, .182), (-.180, .545, .160, .166), (.120, .545, .168, .176), (.350, .528, .172, .184), (.540, .548, .142, .152), (.700, .612, .126, .132), (.840, .672, .126, .124)])
q_ = np.linspace(0, len(ST) - 1, 61); CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(np.asarray(z), CZ, A_)
BN = [('hips', -.62), ('sp1', -.40), ('sp2', -.16), ('sp3', .06), ('chest', .27), ('neck', .50), ('neck2', .68)]
B('root', None, [0, 0, 0]); par = 'root'
for n, z in BN: B(n, par, V(0, .420 if n == 'hips' else float(atz(z, CY)), z)); par = n
B('head', 'neck2', h(0, -.08, -.17)); B('jaw', 'head', h(0, -.10, .0)); own = lambda z: [n for n, z0 in BN if z >= z0 - 1e-6 or n == 'hips'][-1]
for i in range(0, 60, 2): T = unit(V(0, CY[i + 2] - CY[i], CZ[i + 2] - CZ[i])); b.slab(own((CZ[i] + CZ[i + 2]) / 2), V(0, CY[i], CZ[i]), V(0, CY[i + 2], CZ[i + 2]), CW[i], CW[i + 2], unit(UP - T * T[1]), (CH[i] / CW[i] + CH[i + 2] / CW[i + 2]) / 2, .03)
TL = catmull([V(*p) for p in ((0, .455, -.800), (0, .400, -.960), (0, .300, -1.180), (0, .205, -1.420), (0, .135, -1.680), (0, .100, -1.940), (0, .105, -2.180))], 37); TR = PI(np.linspace(0, 1, 7), [.112, .100, .082, .063, .044, .026, .007])(np.linspace(0, 1, 37)); K.tail = [TL[int(i)] for i in np.linspace(3, 36, 7)]; par = 'hips'; TJ = np.linspace(3, 36, 7).astype(int)
for i in range(6): B(f'tail{i}', par, TL[TJ[i]]); par = f'tail{i}'
for i in range(36): b.slab(f'tail{int(np.clip(np.searchsorted(TJ, i, "right") - 1, 0, 5))}' if i >= 3 else 'hips', TL[i], TL[i + 1], TR[i] * 1.08, TR[i + 1] * 1.08, UP, .84, .03)
K.nk = [V(0, float(atz(.5, CY)), .5), V(0, float(atz(.7, CY)), .7)]; K.nb = K.nk[0]
b.ell('chest', (.095, .490, .360), (.095, .135, .135), .07); b.ell('hips', (.090, .455, -.600), (.105, .140, .165), .07); b.ell('chest', (0, .420, .400), (.105, .080, .150), .07)                  # shoulders, haunches, breastbone
# ------------------------------------------------ short strong legs
FA, FB, FC, FT = V(.128, .470, .385), V(.212, .290, .270), V(.212, .092, .395), V(.212, .036, .500); HA, HB, HC_, HT_ = V(.130, .430, -.600), V(.232, .290, -.405), V(.215, .105, -.640), V(.232, .036, -.430)
for n, p, j in (('fa', 'chest', FA), ('fb', 'fa', FB), ('fc', 'fb', FC), ('ba', 'hips', HA), ('bb', 'ba', HB), ('bc', 'bb', HC_)): K.pair(n, p, j)
b.cap('faR', FA, FB, .092, .062, .06); b.ell('faR', lerp(FA, FB, .45), (.078, .115, .088), .05, align(FB - FA)); b.cap('fbR', FB, FC, .062, .038, .03); b.ell('fbR', lerp(FB, FC, .34), (.064, .100, .062), .04, align(FC - FB))
b.cap('baR', HA, HB, .125, .078, .06); b.ell('baR', lerp(HA, HB, .45), (.100, .150, .118), .06, align(HB - HA)); b.cap('bbR', HB, HC_, .076, .040, .04); b.ell('bbR', lerp(HB, HC_, .34), (.066, .110, .066), .04, align(HC_ - HB))
TOES = []
def foot(bone, W, T, L_, r, fan, k0):
    """Palm, five toes that spread like the ribs of a scallop, and the web between them."""
    d = unit((T - W) * V(1, 0, 1)); s = V(d[2], 0, -d[0]); m = lerp(W, T, .55); b.cap(bone, W, V(m[0], r * 1.15, m[2]), r * 1.05, r * 1.12, .025); b.cap(bone, V(m[0], r * 1.0, m[2]), V(T[0], r * .85, T[2]), r * 1.12, r * 1.05, .02); tip = []
    for i in range(5):
        a = np.radians((i - 2) * fan + 3); e = d * np.cos(a) + s * np.sin(a); l = L_ * (1 - .10 * abs(i - 2) ** 1.4); p0 = T * V(1, 0, 1) + s * (i - 2) * r * .42 + V(0, r * .72, 0) - d * r * .3; p1 = p0 + e * l * .55 + V(0, r * .20, 0); p2 = p0 + e * l - V(0, r * .22, 0); b.cap(bone, p0, p1, r * .40, r * .36, .012); b.cap(bone, p1, p2, r * .36, r * .30, .008); tip.append((p1, p2)); TOES.append((bone, p2, e, r))
    for i in range(4): (a1, a2), (c1, c2) = tip[i], tip[i + 1]; [b.cap(bone, lerp(lerp(a1, T * V(1, 0, 1) + V(0, r * .6, 0), .4), a2, f) - V(0, r * .10, 0), lerp(lerp(c1, T * V(1, 0, 1) + V(0, r * .6, 0), .4), c2, f) - V(0, r * .10, 0), r * .13, r * .13, .010) for f in np.linspace(.05, .74, 5)]
foot('fcR', FC, FT, .078, .044, 19, 0); foot('bcR', HC_, HT_, .135, .050, 17, 0)
# ------------------------------------------------ the head: flat, broad, as wide as the neck, with full whisker pads
e_, c_ = K._e, K._c; e_('head', (0, -.005, -.060), (.196, .150, .230), .07); e_('head', (0, .040, .070), (.148, .108, .140), .07); e_('head', (.112, -.062, .040), (.100, .098, .140), .07); e_('head', (0, -.045, .195), (.094, .072, .115), .05); e_('head', (.054, -.074, .248), (.062, .052, .066), .028); e_('jaw', (0, -.150, .130), (.090, .046, .140), .04); e_('jaw', (0, -.146, .240), (.048, .032, .042), .03); e_('head', (0, .000, .255), (.040, .040, .070), .03)
e_('head', (0, -.010, .314), (.037, .023, .022), .010); b.cut('head', h(.021, -.014, .335), V(.009, .0055, .012) * H, .004 * H, rot(0, 30, -25))                                         # nose pad and nostrils
e_('head', (.168, .070, -.085), (.052, .054, .030), .020, rot(0, 38, -18)); b.cut('head', h(.188, .078, -.062), V(.032, .034, .022) * H, .010 * H, rot(0, 38, -18))                       # small round ears, set low
e_('head', (.090, .078, .150), (.055, .020, .040), .030, rot(0, 25, -14))                 # brow
ES = [(-1, -.06), (-.74, .26), (-.34, .44), (.14, .47), (.62, .33), (1.04, .02), (.72, -.28), (.24, -.42), (-.28, -.42), (-.74, -.28)]
K.nz = .32; K.nos = []; K.mouth(-.120, .080, .33, .0070, .20, 5., 0.); K.decal((.106, .026, .186), (.66, .07, .75), .062, ES, 6, 0, dict(top='#6b3a16', low='#d09040', pupil='#0d0608', lash='#0c0608', slit=.5, tall=.8, iris=(.0, .0, .62), glow=.4, white=None))
E_ = K.dec[-1]; Eu, Ev, Ed = E_['u'], E_['v'], E_['d']; EO = K.drop(b.arrays(), E_['o'][None], Ed)[0] + Ed * .003; E_['o'] = EO; os_ = E_['shape']; ks = int(np.argmax(os_[:, 0])); ER = .066
def eyeball(x, y): z = E_['z'] / ER; g = unit3(Ed[None] * 1. + Eu[None] * (x * z)[:, None] + Ev[None] * (y * z)[:, None]); return EO + Ed * (.0045 - ER) + g * ER, g
b.ell('head', EO + Ed * .010, V(E_['z'] * 1.22, E_['z'] * .72, .026), .008, np.stack([Eu, Ev, Ed], 1), -1)
# ------------------------------------------------ fur that stands in points: cheeks, crest, breast, elbows, tail end, and the band round the shield
K.pal('fur', ['#3a1f12', '#6f3f22', '#8d5630'], rough=.55); K.pal('cream', ['#f0dfc2', '#f6ead2', '#fff6e4'], rough=.6); K.freeze()
def tuft(o, d, n, L_, w, bone, pal='fur', **k): p, nn = K.hit(V(*o), V(*n), .5); K.tuft(p, V(*d), nn, L_, w, bone, pal, **k)
for y, a, l in ((-.045, 104, .110), (-.090, 98, .120), (-.130, 90, .095)): tuft(h(0, y, -.03), (.30, -.35, -1.), (np.sin(np.radians(a)), (y + .02) * 1.2, np.cos(np.radians(a))), l, .019, 'head', 'cream', lift=.05, tip=.03)
tuft(FB, (.35, .15, -1), (.4, .1, -1), .075, .017, 'fbR'); tuft(HC_ + V(0, .03, 0), (.2, .25, -1), (.2, .1, -1), .065, .015, 'bbR')
# the shield bed: a swelling between the shoulders, ringed with a band of thick fur
SC, SR = V(0, 0, .020), .335; yb = lambda z: atz(z, CY) + atz(z, CH)
b.ell('sp3', (0, float(yb(.0)) - .035, .010), (.190, .060, .235), .07); K.base = b.arrays()
BA = np.radians(np.linspace(0, 180, 25)); BQ = np.stack([np.sin(BA) * .212, 0 * BA + .75, np.cos(BA) * .262 + .010], 1); BQ = K.drop(K.base, BQ, UP); [b.cap('sp3', BQ[i] + V(0, .012, 0), BQ[i + 1] + V(0, .012, 0), .040, .040, .018) for i in range(24)]; BT = KD(BQ)
K.base = b.arrays()
# ------------------------------------------------ helpers for made-to-measure parts
def part(v, f, t, u, pal, bone, mirror=False): K.parts.append(((v, f, np.c_[np.clip(t, 0, .9985) + 2 * K.T(pal), np.clip(u, 0, 1)]), 8, bone, mirror))
def quads(n, m, wrap=False): i, j = np.meshgrid(np.arange(n - 1), np.arange(m if wrap else m - 1), indexing='ij'); a = (i * m + j).ravel(); c = (i * m + (j + 1) % m).ravel(); return np.concatenate([np.c_[a, a + m, c], np.c_[a + m, c + m, c]])
def face(v, f, d): g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); return f if (g * d).sum() > 0 else f[:, ::-1]
def lids(n=56, m=8):
    q = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], n + 1)[:-1, :2]; t = np.roll(q, -1, 0) - np.roll(q, 1, 0); o = np.c_[t[:, 1], -t[:, 0]]; o /= np.linalg.norm(o, axis=1, keepdims=True); o *= np.sign(((q - q.mean(0)) * o).sum(1, keepdims=True)); o = unit3(.6 * o + .4 * unit3((q - q.mean(0)) * V(1, 1.6)[:2])); hv = smooth(-.18, .16, q[:, 1] - np.interp(q[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]])); hv = np.convolve(np.r_[hv[-3:], hv, hv[:3]], np.ones(7) / 7, 'valid'); z = E_['z']; w = lerp(.0135, .0190, hv); rg_ = lerp(.0032, .0062, hv); out = q + o * (w / z)[:, None]; po = K.drop(K.base, EO + (Eu * out[:, :1] + Ev * out[:, 1:]) * z, Ed); do = np.clip((po - EO) @ Ed, -.02, .012) - .0045; s_ = np.linspace(0, 1, m); v = []
    for f in s_: e = q + o * (w * f / z)[:, None]; di = (eyeball(q[:, 0], q[:, 1])[0] - EO) @ Ed + .0006; v.append(EO + (Eu * e[:, :1] + Ev * e[:, 1:]) * z + Ed * (lerp(di, do, smooth(0, 1, f)) + rg_ * np.sin(np.pi * f ** .62) ** .9)[:, None])
    v = np.stack(v, 1).reshape(-1, 3); i, j = np.meshgrid(np.arange(n), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); d = (((i + 1) % n) * m + j).ravel(); f = face(v, np.concatenate([np.c_[a, d, a + 1], np.c_[d, d + 1, a + 1]]), Ed); part(v, f, np.tile(s_, n), np.repeat(np.arange(n) / n, m), 'lid', 'head', True)
K.pal('lid', ['#3a1f12']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#0e0705'), X('#2a150c'), X('#4c2b17')], np.clip(t * 1.3, 0, 1)), 0 * t, .30 + .3 * t, 0 * P); lids()
# ------------------------------------------------ the shield: a round scallop, hinge towards the tail, the ribs open towards the neck like a rising sun
NR = 13; HZ = SC[2] - SR * .985; HY = float(yb(HZ)) + .012; CHIP = (.34, .050)
def shellpt(th, r, under=0.):
    """th: -1..1 across the fan, r: 0 at the hinge .. 1 at the rim."""
    a = th * np.radians(84); w = np.cos(np.pi * NR * (th * .5 + .5)) ** 2; R_ = 2 * SR * np.cos(a * .985) ** .92 + .020 * (1 - np.abs(th) ** 3); chip = CHIP[1] * np.clip(1 - np.abs(th - CHIP[0]) / .055, 0, 1) ** .7 * (1 + .25 * np.sin(th * 160)); rr = r * (R_ * (1 - .030 * w * (np.abs(th) < .97)) - chip * r ** 6); x, z = rr * np.sin(a), HZ + rr * np.cos(a); rho = np.clip(np.hypot(x, z - SC[2]) / (SR * 1.04), 0, 1); dome = .150 * (1 - rho ** 2.4) ** .62; sad = -.85 * x * x; rib = .0135 * (np.sqrt(1 - .92 * w) - .5) * np.clip(r * 1.7, 0, 1) * (1 - .3 * r); gr = .0040 * np.interp(r, *RINGS)
    y = HY + .020 + .10 * np.clip(rr / (2 * SR), 0, 1) * 0 + dome + sad + (rib + gr) - under * (.010 + .030 * (1 - rho)); return np.stack([x, y, z], -1)
gy = np.array([.0, .28, .30, .46, .48, .62, .64, .76, .78, .88, .90, 1.]); RINGS = (gy, np.array([0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, .6]) * np.linspace(.4, 1.2, 12))
def shield():
    n, m = NR * 9 + 1, 30; th = np.linspace(-1, 1, n); r = np.r_[.0, np.linspace(.05, 1, m - 1) ** .92]; Th, Rr = np.meshgrid(th, r, indexing='ij'); v = shellpt(Th.ravel(), Rr.ravel()); f = quads(n, m); f = face(v, f, UP); part(v, f, Rr.ravel(), (Th.ravel() + 1) / 2, 'shell', 'shell')
    mu = 7; ru = np.linspace(1, .45, mu); Th, Rr = np.meshgrid(th, ru, indexing='ij'); v2 = shellpt(Th.ravel(), Rr.ravel(), 1.); v2[Rr.ravel() > .999] = shellpt(th, np.ones(n)); f = face(v2, quads(n, mu), -UP); part(v2, f, Rr.ravel(), (Th.ravel() + 1) / 2, 'under', 'shell')
    for s in (1, -1):      # the two ears of the hinge
        a, c = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 7), indexing='ij'); a, c = a.ravel(), c.ravel(); p = np.stack([s * (.012 + .120 * a), HY + .034 - .60 * (.12 * a) ** 2 - .010 * np.abs(c) ** 3 + .004 * np.sin(a * 22) + .010 * (1 - a), HZ + .030 + c * .034 * (1 - .35 * a) + .030 * a], 1); f = face(p, quads(9, 7), UP); part(p, f, .55 + .4 * a, .5 + .5 * c, 'shell', 'shell')
B('shell', 'sp3', V(0, float(yb(0.)) - .02, .02))
def shellp(t, u, P, N):
    r = np.clip(t / .9985, 0, 1); th = u * 2 - 1; w = np.cos(np.pi * NR * u) ** 2; n1, n2 = noise3(P, 9., 3) - .5, noise3(P * V(1, 1, 1) + 5, 40., 2) - .5; ear = (P[:, 2] < HZ + .10) & (np.abs(P[:, 0]) > .012) & (t > .54) & (t < .96) & (np.hypot(P[:, 0], P[:, 2] - HZ) < .16)
    c = ramp([X('#c98a5c'), X('#ecc9a0'), CREAM, X('#fffaf0')], np.clip(.15 + 1.1 * r + .3 * n1, 0, 1)); q = np.interp(r, gy, np.arange(12)); st_ = (q % 2); ln = smooth(.55, .98, st_) * (st_ < 1); c = mix(c, X('#b8794c'), ln * .55 * (1 - w * .4)); c = mix(c, X('#a5683f'), smooth(.35, .95, w) * .55 * smooth(.02, .2, r)); c = mix(c, X('#d99a78'), np.exp(-((r - .55 - .04 * n1) / .05) ** 2) * .45)
    sd_ = smooth(.985, .90, np.abs(th)); bl = (.55 * smooth(.885, .905, r) + .45 * smooth(.930, .945, r)) * sd_; c = mix(c, mix(X('#7fb6e2'), RIVER, smooth(.2, .8, w)), bl * .80 * ~ear); rim = smooth(.968, .985, r) * ~ear; c = mix(c, X('#e8f8ff'), rim * .8); ch = np.exp(-((th - CHIP[0]) / .055) ** 2) * smooth(.86, .92, r) * ~ear; c = mix(c, X('#fff4e2'), ch * .85); c = c * (1 + .16 * n2 + .14 * n1)[:, None]; e = (bl * (.10 + .30 * smooth(.6, 1., w)) * ~ear * (1 - ch))[:, None] * RIVER; return c, .0010 * n2, np.full(len(t), .36), e
K.pal('shell', ['#f6ead2']); K.pals['shell']['fn'] = shellp; K.pal('under', ['#caa07c']); K.pals['under']['fn'] = lambda t, u, P, N: (mix(X('#8a5a3e'), X('#f0d8c4'), smooth(.6, 1., t)), 0 * t, 0 * t + .35, RIVER * (.10 * smooth(.9, 1., t))[:, None]); shield()
# ------------------------------------------------ the blades: one ribbed fin along the back edge of each forearm
def blade():
    d = unit(FC - FB); back = unit(V(.55, -.10, -1.) - d * (V(.55, -.10, -1.) @ d)); n, m = 41, 13; s = np.linspace(0, 1, n); base = lerp(FB - d * .010, FC - d * .012, s[:, None]) + back * lerp(.034, .022, s)[:, None]; L_ = .245 * (1 - s) ** .50 * smooth(-.10, .10, s) * (1 - .12 * np.cos(s * TAU * 5.5) ** 2 * (1 - s)) + .012; dr = np.stack([unit(back - d * lerp(.80, .05, q ** .7)) for q in s]); r = np.linspace(0, 1, m); nn = unit(np.cross(d, back)); top, bot = [], []
    for q in r: p = base + dr * (L_ * q)[:, None] - d * .05 * (q ** 2 * (1 - s))[:, None] + nn * (.030 * np.sin(q * 2.2) * (1 - s * .5))[:, None]; th = (.0085 * (1 - q) ** .8 + .0010 + .0028 * np.cos(s * TAU * 5.5) ** 2 * smooth(0, .2, q) * (1 - q ** 3)) * smooth(0, .03, s) ** .5; top.append(p + nn * th[:, None]); bot.append(p - nn * th[:, None])
    top, bot = np.stack(top, 1).reshape(-1, 3), np.stack(bot, 1).reshape(-1, 3); S_, R_ = np.repeat(s, m), np.tile(r, n); f = quads(n, m); part(top, face(top, f, nn), R_, S_, 'blade', 'fbR', True); part(bot, face(bot, f, -nn), R_, S_, 'blade', 'fbR', True); e = np.stack([top.reshape(n, m, 3)[:, -1], bot.reshape(n, m, 3)[:, -1]], 1).reshape(-1, 3); part(e, face(e, quads(n, 2), dr.mean(0)), np.ones(2 * n), np.repeat(s, 2), 'blade', 'fbR', True)
def bladep(t, u, P, N): rb = np.cos(u * TAU * 5.5) ** 2; n1 = noise3(P, 16., 3) - .5; c = ramp([UMBER, X('#2c3f63'), DEEP, RIVER, AQUA], np.clip(.02 + 1.02 * t + .16 * n1, 0, 1)); c = mix(c, AQUA, rb ** 3 * smooth(.12, .5, t) * .45); c = mix(c, DEEP * .7, (1 - rb) ** 4 * smooth(.1, .4, t) * smooth(1, .8, t) * .5); ed = smooth(.92, .985, t); c = mix(c, X('#effbff'), ed * .85); e = RIVER * (smooth(.35, 1., t) * .16 + ed * .5)[:, None] + AQUA * (rb ** 3 * smooth(.3, .8, t) * .10)[:, None]; return c, .001 * rb, np.full(len(t), .26), e
K.pal('blade', ['#3f8fd6']); K.pals['blade']['fn'] = bladep; blade()
# ------------------------------------------------ whiskers combed straight, claws, the pebble in its pocket
K.pal('whisk', ['#d8bf9a', '#fff6e4', '#ffffff'], rough=.5); K.pal('nail', ['#2a1712', '#5a3a2a', '#8f6a4c'], rough=.35); K.pal('pebble', ['#8fa3b5'], rough=.3)
for i in range(3):
    for j in range(4): o = h(.060 + .008 * j, -.050 - .022 * i, .285 - .030 * j); p, n = K.hit(h(.03, -.06, .235), o - h(.03, -.06, .235), .3); l = (.17 + .035 * j - .02 * i); d = unit(V(.86, .10 - .19 * i, -.30 - .22 * j)); K.hard2([p - n * .004, p + d * l * .35 + n * .008, p + d * l * .72 + V(.0, -.010, -.035), p + d * l + V(0, -.020, -.085)], np.array([.0014, .0012, .0008, .0002]), 'whisk', 'head', n=8, seg=4)
for bone, p, e, r in TOES: K.hard2([p - e * r * .12 + V(0, r * .12, 0), p + e * r * .30 + V(0, r * .10, 0), p + e * r * .62 - V(0, r * .16, 0)], np.array([.20, .15, .01]) * r, 'nail', bone, n=6, seg=6)
pp, pn = K.hit(V(0, .47, .30), V(1, -.32, -.30), .5); K.ball(pp + pn * .010, .036, 'pebble', 'chest', False, (1.15, .85, 1.)); K.pals['pebble']['fn'] = lambda t, u, P, N: ((lambda n: (mix(ramp([X('#5f7488'), X('#8fa3b5'), X('#c3d2dc')], .5 + n), CREAM, smooth(.010, .005, np.abs((P - pp) @ unit(V(.2, 1, .5)) - .004 + .01 * n)) * .85), .001 * n, 0 * n + .28, 0 * P))(noise3(P, 30., 3) - .5))
# ------------------------------------------------ the coat
ACZ, AVB = np.array([-1.0, -.78, -.60, -.40, -.10, .20, .40, .55, .70, .84]), np.array([1.10, .93, .80, .735, .700, .672, .640, .585, .540, .500])
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w1, w2, w3 = noise3(P, 3.5, 3) - .5, noise3(P * V(1, 1, .28) * 22, 1., 3) - .5, noise3(P + 7, 60., 2) - .5; cy, cw, ch = atz(z, CY), atz(z, CW), atz(z, CH); v = np.arctan2(np.abs(x) / cw, (y - cy) / ch) / np.pi; r = np.hypot(x / cw, (y - cy) / ch); hd = smooth(.80, .88, z + .25 * (y - .70)); q = K.hp(P); qx, qy, qz = np.abs(q[:, 0]), q[:, 1], q[:, 2]
    leg = np.maximum(smooth(.135, .185, x) * smooth(.42, .36, y), 0) * (1 - hd); tail = smooth(-.84, -.94, z); td, tj = KD(TL).query(A); tt = tj / 36.
    # chestnut: nearly black where it is wet along the spine, glowing at the sides
    c = ramp([UMBER * .75, UMBER, CHEST, X('#8a5229'), TAN], np.clip(.18 + .72 * v + .50 * w1 + .22 * w2, 0, 1)); c = mix(c, ramp([UMBER * .7, UMBER, CHEST, X('#8a5229')], np.clip(.55 - .45 * N[:, 1] + .4 * w1 + .2 * w2 - .3 * smooth(.6, 1., tt), 0, 1)), tail); lc = ramp([UMBER * .6, UMBER, CHEST, X('#8a5229')], np.clip((y - .02) / .36 + .35 * w1 + .2 * w2, 0, 1)); c = mix(c, lc, leg)
    # cream: chin, throat, breast, belly. Along the flank the edge is a row of small arcs, like the rim of a scallop
    vb = np.interp(z, ACZ, AVB); arc = np.abs(np.sin(z * 24.)); el = (v - vb) * 1.0 - .026 * (1 - np.sqrt(np.clip(1 - (1 - arc) ** 2, 0, 1))) * smooth(-.85, -.6, z) * smooth(.62, .50, z) + .030 * w2; body = (1 - tail) * (1 - hd); cm = smooth(-.010, .012, el) * body * (1 - leg * smooth(1.10, 1.25, r)); cr = ramp([WARM, CREAM, X('#fff8ea')], np.clip(.35 + 1.4 * np.clip(v - vb, 0, .4) + .5 * w2 + .3 * w1, 0, 1)); c = mix(c, cr, cm); ln = np.exp(-((el + .030) / .010) ** 2) * body * smooth(-.85, -.6, z) * smooth(.66, .5, z) * (1 - leg); c = mix(c, WARM * .85, ln * .55)
    # head: a chestnut cap, dark round the eyes, cream from the whisker pads over the cheeks to the throat
    hb = np.interp(qz, [-.30, -.10, .06, .16, .26, .34], [-.075, -.060, -.046, -.030, -.028, -.030]) + .02 * w2; hc_ = ramp([UMBER * .85, CHEST, X('#8a5229'), TAN], np.clip(.62 - 2.2 * (qy + .02) + .5 * w1 + .25 * w2, 0, 1)); hc_ = mix(hc_, UMBER * .7, np.exp(-(((qx) / .045) ** 2 + ((qz - .12) / .20) ** 2)) * smooth(.02, .08, qy) * .55); cc = ramp([WARM, CREAM, X('#fffaf0')], np.clip(.55 + 3.0 * (hb - qy) + .4 * w2, 0, 1)); hm_ = smooth(.012, -.012, qy - hb); hc_ = mix(hc_, cc, hm_)
    d = np.linalg.norm(A - EO, axis=1); hc_ = mix(hc_, UMBER * .55, smooth(.058, .034, d) * .75); tr = np.exp(-(((qx - .085 + .55 * (qy + .01)) / .016) ** 2)) * smooth(.012, -.01, qy) * smooth(-.075, -.03, qy) * smooth(.10, .17, qz); hc_ = mix(hc_, CHEST, tr * .55)
    ear = smooth(.062, .050, np.linalg.norm((np.c_[qx, qy, qz] - V(.172, .072, -.080)) * V(1, 1, .9), axis=1)); inn = ear * smooth(.040, .026, np.linalg.norm(np.c_[qx, qy, qz] - V(.186, .078, -.064), axis=1)); hc_ = mix(hc_, UMBER, ear * .5 * (1 - inn)); hc_ = mix(hc_, X('#b98264'), inn * .75)
    ns = smooth(1.12, .94, np.linalg.norm((np.c_[qx, qy, qz] - V(0, -.010, .318)) / V(.039, .025, .030), axis=1)); hc_ = mix(hc_, X('#1d1212'), ns); hc_ = mix(hc_, X('#4a3431'), ns * smooth(.2, .9, N[:, 1]) * .5); nl = smooth(.010, .004, np.hypot(qx, 0)) * smooth(-.030, -.036, qy) * smooth(-.112, -.10, qy) * smooth(.28, .30, qz); hc_ = mix(hc_, X('#3a2320'), nl * .8)
    wd = np.min([np.hypot(np.hypot(qx - .060 - .008 * j, qy + .050 + .022 * i), (qz - .285 + .030 * j)) for i in range(3) for j in range(4)], 0); hc_ = mix(hc_, X('#6b4630'), smooth(.0085, .005, wd) * .7 * smooth(.14, .2, qz)); c = mix(c, hc_, hd)
    bd = smooth(.075, .050, BT.query(A)[0]) * (1 - hd); c = mix(c, ramp([UMBER, CHEST, TAN], np.clip(.55 + .9 * w2 + .3 * w1, 0, 1)), bd * .9)
    # feet: dark skin, the webs a little blue
    ft = np.maximum(smooth(.115, .085, y) * smooth(.44, .47, z), smooth(.10, .07, y) * smooth(-.56, -.53, z) * (z < 0)) * (x > .1); fc = mix(X('#2a1914'), X('#54362a'), np.clip(.5 + .8 * w1 + .4 * N[:, 1], 0, 1)); web = smooth(.45, .52, z) * smooth(.036, .026, y); wb = smooth(-.43, -.38, z) * (z < 0) * smooth(.036, .026, y); fc = mix(fc, DEEP * .8, np.maximum(web, wb) * .55); c = mix(c, fc, ft * .92)
    # wet strands: long pale glints that follow the body
    gl = smooth(.62, .78, noise3(P * V(70, 70, 9.), 1., 2)) * smooth(-.2, .6, N[:, 1]) * (1 - tail) * (1 - ft) * (1 - ns) * (1 - cm); c = mix(c, X('#b98d68'), gl * .16 * (1 - hd)); K.wet = np.clip(ns * .9 + gl * .5 + ft * .3, 0, 1); K.rel = -.0016 * tr * hd + .0008 * w3 - .003 * nl * hd; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """Dark river eyes: warm brown with an amber floor, a big round pupil, one bright window and the blue of the water in the lower rim."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = -.04, .00, .60; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); fb = .5 + .5 * np.sin(a * 38 + 3 * np.sin(a * 6) + r * 3)
    I = ramp([X('#ffd690'), X('#e8a24c'), X('#a85f28'), X('#5c2c14'), X('#1f0d08')], np.clip(r, 0, 1).ravel() ** 1.1).reshape(*n, 3); I = I * (.78 + .36 * fb * smooth(.4, .75, r))[..., None]; I = mix(I, X('#ffca7a'), smooth(.05, -.45, dy) * smooth(1., .6, r) * .55); I = mix(I, X('#6fb8ea'), np.exp(-((r - .90) / .06) ** 2) * smooth(.1, -.4, dy) * .6); W = mix(np.broadcast_to(X('#4a2c20'), I.shape), X('#170b08'), smooth(1., 1.7, r)); c = mix(W, I, smooth(1.03, .96, r))
    pm = smooth(1.05, .93, np.hypot(dx, dy) / .275); c = mix(c, X('#070303'), pm); sh = smooth(-.34, -.02, d) * smooth(-.10, .25, y); c = c * (1 - .55 * sh)[..., None]; e = c * (smooth(1.0, .5, r) * (1 - pm) * (1 - .75 * sh))[..., None] * .30
    h1 = smooth(1.15, .8, np.hypot(dx + .15, (dy - .17) * 1.1) / .105); h2 = smooth(1.2, .5, np.hypot(dx - .18, (dy + .22) * 1.4) / .08) * .35; c = mix(c, V(1, 1, 1), np.maximum(h1, h2)); e = mix(e, V(1, 1, 1), h1 * .8); inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#0e0605'), c.shape), c, inn); e = e * inn[..., None]; return np.dstack([c, smooth(.012, -.012, d - .05)]), e
hero.eye_paint = iris
K.coat('#6f3f22', '#6f3f22', '#f6ead2', 'fur', .026, relief=.80, tone=.12, gap=.30, bellyw=.5, mouthc='#4a1c1c', rough=.56, marks=[coat], flow=lambda p, n_: unit3(np.c_[p[:, 0] * .0, np.full(len(p), -.22) - .9 * (np.abs(p[:, 0]) > .17) * (p[:, 1] < .36), np.full(len(p), -1.)]))
# ------------------------------------------------ the stance: every bone gets a direction in the world, the turns are worked out from there
PAR = {n: p for n, p, _ in b.bones}; RESTP = {n: a for n, _, a in b.bones}
def solve(G):
    """G: bone -> 3x3 turn in the world. Bones that are not named follow their parent."""
    out = {}; full = {}; J = {}
    for n, p, a in b.bones: full[n] = G[n](full, J) if callable(G.get(n)) else G.get(n, full[p] if p else np.eye(3)); J[n] = RESTP[n] if p is None else J[p] + full[p] @ (RESTP[n] - RESTP[p])
    for n, p, a in b.bones:
        Q = full[n] @ (full[p].T if p else np.eye(3)); e = [np.arctan2(Q[2, 1], Q[2, 2]), np.arcsin(np.clip(-Q[2, 0], -1, 1)), np.arctan2(Q[1, 0], Q[0, 0])]
        if max(map(abs, e)) > 1e-4: out[n] = [round(float(q), 4) for q in e]
    return out, J, full
def fr(d, u): d = unit(d); u = unit(u - d * (u @ d)); return np.stack([d, u, np.cross(d, u)], 1)
def to(n, child, D, U0, U1): d0 = RESTP[child] - RESTP[n] if isinstance(child, str) else V(*child); return fr(V(*D), V(*U1)) @ fr(d0, V(*U0)).T
SIDE = V(1, 0, 0); G = {}
for n, pit, yaw, rol in (('hips', -34, 0, 0), ('sp1', -52, 2, 0), ('sp2', -68, 4, 0), ('sp3', -78, 6, 0), ('chest', -80, 8, 0), ('neck', -62, 18, 0), ('neck2', -34, 38, 2), ('head', 2, 58, 5)): G[n] = rot(0, yaw, 0) @ rot(pit, 0, 0) @ rot(0, 0, rol)
FW = (0, 0, 1); BK = (0, 0, -1)
G['baR'] = rot(0, 8, 0) @ rot(4, 0, 0); G['baL'] = rot(0, -12, 0) @ rot(4, 0, 0); G['bbR'] = G['baR']; G['bbL'] = G['baL']; G['bcR'] = rot(0, 10, 0); G['bcL'] = rot(0, -14, 0)
G['faR'] = to('faR', 'fbR', (.42, -.42, .80), BK, (0, -1, -.4)); G['fbR'] = to('fbR', 'fcR', (.22, .42, .88), BK, (.35, -1, 0)); G['fcR'] = to('fcR', (FT - FC) * V(1, .6, 1), (.20, .05, 1), UP, (.10, 1, .1))
G['faL'] = to('faL', 'fbL', (-.30, -.86, .42), BK, (0, -.3, -1)); G['fbL'] = to('fbL', 'fcL', (.22, .30, .92), BK, (-.2, -1, 0)); G['fcL'] = to('fcL', (FT - FC) * V(-1, .6, 1), (.40, -.35, .85), UP, (.1, .9, .4))
def tailgoal():
    _, J, _ = solve(G); p = J['tail0']; pts = [p, V(.02, .150, p[2] - .20), V(.12, .080, p[2] - .42), V(.34, .058, p[2] - .60), V(.62, .046, p[2] - .60), V(.86, .036, p[2] - .42), V(.96, .060, p[2] - .18), V(.93, .120, p[2] + .02)]; C = catmull(pts, 600); q, k_ = p, 0
    for i in range(6):
        n, c = f'tail{i}', f'tail{i + 1}'; e = RESTP[c] if c in RESTP else TL[36]; l = np.linalg.norm(e - RESTP[n]); k_ += int(np.argmax(np.linalg.norm(C[k_:] - q, axis=1) >= l)) or 599 - k_; D = unit(C[min(k_, 599)] - q); G[n] = fr(D, UP) @ fr(e - RESTP[n], UP).T; q = q + D * l
tailgoal(); K.pose = solve(G)[0]
# ------------------------------------------------ skin that slides: the spine bends as one curve, shoulders and hips spread like muscle
WG0 = kit.write_glb
def write(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy(); names = ['tail5', 'tail4', 'tail3', 'tail2', 'tail1', 'tail0'] + [n for n, _ in BN]; ii = [bi[q] for q in names]; ed = [(RESTP['tail5'][2], .05), (RESTP['tail4'][2], .06), (RESTP['tail3'][2], .07), (RESTP['tail2'][2], .08), (RESTP['tail1'][2], .09), (RESTP['tail0'][2], .10)] + [(z, .15) for _, z in BN[1:]] + [(.842, .060)]; names = names + ['head']; ii = ii + [bi['head']]; jw = w[:, bi['jaw']] / np.maximum(w[:, bi['jaw']] + w[:, bi['head']], 1e-9); w[:, bi['head']] += w[:, bi['jaw']]; w[:, bi['jaw']] = 0
    z = v[:, 2]; zh = z + .45 * (v[:, 1] - .72); g = [smooth(q - r, q + r, z if i < len(ed) - 1 else zh) for i, (q, r) in enumerate(ed)]; o = [1 - g[0]] + [g[i - 1] * (1 - g[i]) if i < len(g) else g[-1] for i in range(1, len(g) + 1)]; o = np.stack(o, 1); o /= o.sum(1, keepdims=True); sh = w[:, bi['shell']]; ok = sh < .5; t = w[:, ii].sum(1, keepdims=True); w[ok[:, None] & np.isin(np.arange(w.shape[1]), ii)[None]] = (t * o)[ok].ravel() if False else 0; tmp = np.zeros_like(w); tmp[:, ii] = t * o; w[ok] += tmp[ok]
    w[:, bi['jaw']] = w[:, bi['head']] * jw; w[:, bi['head']] *= 1 - jw
    for n, R0 in (('faR', .20), ('baR', .25)):
        jt = np.array(bones[bi[n]][2], float); far = np.linalg.norm(np.c_[np.abs(v[:, 0]) * 1., v[:, 1:]] - jt, axis=1); near = np.nonzero((far < R0) & ok)[0]; g = np.unique(np.floor(v[near] / .014).astype(int), axis=0, return_index=True)[1]; Q_ = v[near][g]; wu = w[near][g]; dd, kk = KD(Q_).query(Q_, k=20); gk = np.exp(-(dd / .026) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(R0 * .96, R0 * .5, far[near][g])[:, None]
        for _ in range(14): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
        dd, kk = KD(Q_).query(v[near], k=8); gk = np.exp(-(dd / .012) ** 2) + 1e-9; gk /= gk.sum(1, keepdims=True); w[near] = lerp(w[near], (wu[kk] * gk[..., None]).sum(1), smooth(R0, R0 * .88, far[near])[:, None])
    parts[0]['w'] = w / np.maximum(w.sum(1, keepdims=True), 1e-6); WG0(path, bones, parts, **k)
kit.write_glb = write
K.save(res=.0058, tris=84000)
