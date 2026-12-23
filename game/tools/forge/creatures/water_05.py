"""WATER 5. LUTRAVIER, the River Duelist: from the shoulders back it stopped being an animal and went on as a river.

ONE IDEA: a river with a face. Head, breast and forelegs are rose chestnut fur; behind the shield the fur breaks into wet points and a clear running stream comes out from under
it, leaps over a high arch, stands on two legs of water and flows on into a long tail. Pebbles roll along inside.
IMPOSSIBLE BODY: running water that keeps the shape of the leap, with nothing round it to hold it.
WHAT CANNOT BE: the river ends in a small paw, held open. In a flood its sister's paw was pulled out of its own; it has kept one free for somebody ever since.
INVENTED OUTLINE: one long stream: plume, bright face, low breast, high arch with a row of breaking wavelets, shepherd's crook, open hand.
RING: the shield, a full round scallop with one chip in the rim from its only serious duel. It is the spring: the river wells up under it.
MOTIF: the scallop fan. Big: the shield. Medium: the blades on the forearms and the webbed feet. Small: the arcs where rose turns to cream.
Power: the shield, water runs out over its rim along every rib and stands behind it as a second, great scallop, Round Guard and Shell Cracker.
COLOUR: 45 jade and sapphire water, 35 rose chestnut, 20 cream and foam; one amber pebble, the favourite, is alight.
"""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero, forge
from forge import polygonise, grads, Body, raster, bleed, height_normal
import fast_simplification as fs
from scipy.spatial import cKDTree as KD
from scipy.interpolate import PchipInterpolator as PI
X = hexc; TAU = 2 * np.pi; UP = V(0, 1, 0)
UMBER, CHEST, ROSE, TAN, CREAM, WARM, JADE, AQUA, SAPH, DEEP, FOAM, AMBER = [X(q) for q in ('#5c2036', '#a5463f', '#d47a68', '#f3ae90', '#fff1de', '#ffd6bb', '#35d0a4', '#9af5e2', '#2b66ea', '#17389c', '#f6fffd', '#ffc05a')]
class Otter(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): c, hm, ro, em = super()._skin(P, N); return c, hm + s.rel, np.where(s.wet > .02, lerp(ro, .34, s.wet), ro), em + s.em_
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; x_, y_ = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; v, n = eyeball(x_, y_); e['v'] = np.vstack([v, v * V(-1, 1, 1)]); e['n'] = np.vstack([n, n * V(-1, 1, 1)]); return e
K = Otter('water_05'); K.lift = 0.; K.alive = .5; K.shade = (.86, .52, .60); b = K.b; B = b.bone
K.H = H = .80; K.hc = V(0, 1.015, .860); K.S, K.L = .6, .6; h = K.h
# ------------------------------------------------ the course of the river, throat to wrist: y, z, half width, half height. One number u counts along it
ST = np.array([(.895, .730, .146, .146), (.775, .610, .156, .160), (.650, .450, .178, .188), (.610, .250, .176, .188), (.745, .000, .160, .168), (.930, -.215, .152, .158), (1.005, -.470, .156, .162), (.890, -.725, .176, .178), (.665, -.925, .180, .176), (.500, -1.145, .134, .130), (.410, -1.400, .108, .104), (.430, -1.680, .092, .090), (.590, -1.910, .080, .078), (.830, -2.010, .069, .068), (1.060, -1.950, .059, .059), (1.210, -1.770, .050, .050), (1.250, -1.560, .045, .045)])
NU = 641; UU = np.linspace(0, 16, NU); _p = PI(range(17), ST)(UU); CV = np.c_[np.zeros(NU), _p[:, :2]]; CW, CH = _p[:, 2], _p[:, 3]; CT = unit3(np.gradient(CV, axis=0)); CU = np.cross(V(1, 0, 0), CT); LEN = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CV, axis=0), axis=1))]; CK = KD(CV)
def at(u, A_): return np.stack([np.interp(u, UU, q) for q in A_.T], -1) if A_.ndim > 1 else np.interp(u, UU, A_)
def along(P):
    """Where a point lies on the river: u, angle from the top 0..1, distance in body radii."""
    A = np.c_[np.zeros(len(P)), P[:, 1:]]; d, j = CK.query(A, k=5); w = 1 / (d + 1e-4) ** 2; u = (UU[j] * w).sum(1) / w.sum(1); q = A - at(u, CV); y = (q * at(u, CU)).sum(1); return u, np.arctan2(np.abs(P[:, 0]) / at(u, CW), y / at(u, CH)) / np.pi, np.hypot(P[:, 0] / at(u, CW), y / at(u, CH))
def ring(u, a, k=1.):
    """A point on the skin of the river: a = 0 at the top, 1 at the belly, right side."""
    return at(u, CV) + V(1, 0, 0) * np.asarray(np.sin(a * np.pi) * at(u, CW) * k)[..., None] + at(u, CU) * np.asarray(np.cos(a * np.pi) * at(u, CH) * k)[..., None]
BN = [('hips', 8.0), ('sp1', 6.7), ('sp2', 5.2), ('sp3', 3.8), ('chest', 2.7), ('neck', 1.5), ('neck2', .7)]; TB = [(f'tail{i}', 9. + i) for i in range(7)]
B('root', None, [0, 0, 0]); par = 'root'
for n, u in BN: B(n, par, at(u, CV)); par = n
B('head', 'neck2', h(0, -.08, -.17)); B('jaw', 'head', h(0, -.10, .0)); par = 'hips'
for n, u in TB: B(n, par, at(u, CV)); par = n
K.tail = [at(u, CV) for _, u in TB]; K.nk = [at(1.5, CV), at(.7, CV)]; K.nb = K.nk[0]
def own(u): return [n for n, q in BN if u <= q][-1] if u <= 8 else ([n for n, q in TB if u >= q] or ['hips'])[-1]
def river(D, u0, u1, f, k=.03, step=.16):
    n = max(2, int(round((u1 - u0) / step)) + 1); us = np.linspace(u0, u1, n); p = at(us, CV)
    for i in range(n - 1): m = (us[i] + us[i + 1]) / 2; t = unit(p[i + 1] - p[i]); w0, w1 = at(us[i], CW) * f(us[i]), at(us[i + 1], CW) * f(us[i + 1]); D.slab(own(m), p[i], p[i + 1], w0, w1, unit(np.cross(V(1, 0, 0), t)), float(at(m, CH) / at(m, CW)), k)
# ------------------------------------------------ the fur: throat, breast, shoulders; behind them it runs out like a wet brush inside the water
river(b, 0, 5.1, lambda u: float(np.interp(u, [0, 2.9, 3.3, 3.8, 5.1], [1., 1., .84, .46, .04])))
b.ell('chest', (.095, .580, .400), (.100, .140, .140), .07); b.ell('chest', (0, .500, .430), (.110, .085, .155), .07)      # shoulders, breastbone
FA, FB, FC, FT = V(.132, .560, .390), V(.218, .350, .270), V(.218, .108, .400), V(.218, .040, .510); HA, HB, HC_, HT_ = V(.130, .640, -.860), V(.240, .410, -.640), V(.220, .130, -.900), V(.236, .042, -.680)
for n, p, j in (('fa', 'chest', FA), ('fb', 'fa', FB), ('fc', 'fb', FC), ('ba', 'hips', HA), ('bb', 'ba', HB), ('bc', 'bb', HC_)): K.pair(n, p, j)
b.cap('faR', FA, FB, .096, .064, .06); b.ell('faR', lerp(FA, FB, .45), (.080, .125, .092), .05, align(FB - FA)); b.cap('fbR', FB, FC, .064, .040, .03); b.ell('fbR', lerp(FB, FC, .34), (.066, .110, .064), .04, align(FC - FB))
TOES = []
def foot(b, bone, W, T, L_, r, fan, claws=True):
    """Palm, five toes that spread like the ribs of a scallop, and the web between them."""
    d = unit((T - W) * V(1, 0, 1)); s = V(d[2], 0, -d[0]); m = lerp(W, T, .55); b.cap(bone, W, V(m[0], r * 1.15, m[2]), r * 1.05, r * 1.12, .025); b.cap(bone, V(m[0], r * 1.0, m[2]), V(T[0], r * .85, T[2]), r * 1.12, r * 1.05, .02); tip = []
    for i in range(5):
        a = np.radians((i - 2) * fan + 3); e = d * np.cos(a) + s * np.sin(a); l = L_ * (1 - .10 * abs(i - 2) ** 1.4); p0 = T * V(1, 0, 1) + s * (i - 2) * r * .42 + V(0, r * .72, 0) - d * r * .3; p1 = p0 + e * l * .55 + V(0, r * .20, 0); p2 = p0 + e * l - V(0, r * .22, 0); b.cap(bone, p0, p1, r * .40, r * .36, .012); b.cap(bone, p1, p2, r * .36, r * .30, .008); tip.append((p1, p2)); claws and TOES.append((bone, p2, e, r))
    for i in range(4): (a1, a2), (c1, c2) = tip[i], tip[i + 1]; [b.cap(bone, lerp(lerp(a1, T * V(1, 0, 1) + V(0, r * .6, 0), .4), a2, f) - V(0, r * .10, 0), lerp(lerp(c1, T * V(1, 0, 1) + V(0, r * .6, 0), .4), c2, f) - V(0, r * .10, 0), r * .13, r * .13, .010) for f in np.linspace(.05, .74, 5)]
foot(b, 'fcR', FC, FT, .084, .047, 19)
# ------------------------------------------------ the head: broad and low, big cheeks, large eyes
e_, c_ = K._e, K._c; e_('head', (0, -.005, -.060), (.200, .160, .225), .07); e_('head', (0, .050, .070), (.158, .118, .140), .07); e_('head', (.122, -.066, .030), (.108, .104, .140), .07); e_('head', (0, -.050, .175), (.094, .074, .108), .05); e_('head', (.054, -.078, .222), (.064, .055, .066), .028); e_('jaw', (0, -.154, .120), (.090, .046, .136), .04); e_('jaw', (0, -.150, .218), (.048, .032, .042), .03); e_('head', (0, .000, .230), (.040, .038, .070), .03)
e_('head', (0, -.012, .288), (.040, .025, .023), .010); b.cut('head', h(.022, -.016, .309), V(.009, .0055, .012) * H, .004 * H, rot(0, 30, -25))                      # nose and nostrils
e_('head', (.172, .098, -.085), (.062, .066, .032), .022, rot(0, 38, -24)); b.cut('head', h(.196, .110, -.058), V(.038, .042, .024) * H, .010 * H, rot(0, 38, -24))    # round ears, set low
e_('head', (.100, .092, .138), (.072, .026, .040), .026, rot(0, 25, 10))                 # brow
ES = [(-1, -.16), (-.78, .12), (-.38, .32), (.12, .43), (.64, .40), (1.08, .20), (.82, -.22), (.30, -.46), (-.26, -.50), (-.76, -.38)]
K.nz = .32; K.nos = []; K.mouth(-.118, .085, .30, .0045, .165, 13., 0.); K.decal((.112, .030, .170), (.60, .05, .80), .080, ES, 9, 0, dict(top='#6b3a16', low='#d09040', pupil='#0d0608', lash='#0c0608', slit=.5, tall=.8, iris=(.0, .0, .62), glow=.4, white=None))
E_ = K.dec[-1]; Eu, Ev, Ed = E_['u'], E_['v'], E_['d']; EO = K.drop(b.arrays(), E_['o'][None], Ed)[0] + Ed * .004; E_['o'] = EO; os_ = E_['shape']; ks = int(np.argmax(os_[:, 0])); ER = .094
def eyeball(x, y): z = E_['z'] / ER; g = unit3(Ed[None] * 1. + Eu[None] * (x * z)[:, None] + Ev[None] * (y * z)[:, None]); return EO + Ed * (.0050 - ER) + g * ER, g
b.ell('head', EO + Ed * .012, V(E_['z'] * 1.20, E_['z'] * .82, .032), .008, np.stack([Eu, Ev, Ed], 1), -1)
# ------------------------------------------------ fur in points: a plume like a fencer's hat, cheeks like a small wave, elbows
K.pal('fur', ['#5c2036', '#a5463f', '#d47a68'], rough=.55); K.pal('cream', ['#ffd6bb', '#fff1de', '#fffaf0'], rough=.6); K.pal('plume', ['#a5463f', '#d47a68', '#ffc9b0', '#fffaf2'], rough=.5); K.freeze()
def tuft(o, d, n, L_, w, bone, pal='fur', **k): p, nn = K.hit(V(*o), V(*n), .5); K.tuft(p, V(*d), nn, L_, w, bone, pal, **k)
def lk(o, n, d, L_, w, pal, li, tp, mirror=True): p, nn = K.hit(V(*o), V(*n), .5); d = unit(V(*d)); nn = unit(nn - d * (nn @ d) * .6); K.hard2([p - nn * w * .7 - d * w * .4, p + d * L_ * .30 + nn * L_ * li, p + d * L_ * .66 + nn * L_ * li * 1.15, p + d * L_ + nn * L_ * tp], np.array([.75, 1.05, .74, .03]) * w, pal, 'head', mirror, flat=.52, n=18, seg=10)
for y, a, l, w in ((-.030, 106, .150, .032), (-.082, 102, .180, .036), (-.130, 95, .135, .028)): lk(h(0, y, -.02), (np.sin(np.radians(a)), (y + .02) * 1.2, np.cos(np.radians(a))), (.50, -.02 - .5 * (y < -.1), -1.), l, w, 'cream', .10, .20)
lk(h(0, .06, .075), (0, 1, .1), (0, .05, -1), .300, .042, 'plume', .17, .46, False)
for x, z, l, w, tp in ((.036, .045, .250, .036, .38), (.076, .00, .195, .030, .28)): lk(h(x * .5, .06, z), (x * 2.2, 1, .1), (x * 2.4, .05, -1), l, w, 'plume', .13, tp)
tuft(FB, (.35, .15, -1), (.4, .1, -1), .085, .019, 'fbR')
# wet points: the last fur lies on the water and runs with it
rg = np.random.default_rng(4); TONG = []
for i, a in enumerate((0, .13, .27, .40, .53, .66, .79, .91)):
    u0, u1 = 2.9, 4.25 + (.75, .10, .62, .22, .80, .15, .55, .30)[i]; us = np.linspace(u0, u1, 11); f = np.linspace(0, 1, 11); aa = a + .030 * np.sin(f * 3. + i * 2.); p = ring(us, aa, np.interp(f, [0, .25, .8, 1], [.95, 1.035, 1.035, .99])); r = np.interp(f, [0, .3, .65, 1], [.066, .058, .034, .003]) * (1.1 if i % 2 == 0 else .85); cn = at(us, CV); TONG.append((us, aa))
    for j in range(10): b.slab(own(us[j]), p[j], p[j + 1], r[j], r[j + 1], unit((p[j] + p[j + 1]) / 2 - (cn[j] + cn[j + 1]) / 2), .30, .018 if j < 2 else .006)
# ------------------------------------------------ the paw at the end of the river, palm up, open
T6, PO = unit(at(16., CT)), at(16., CV); PN = -unit(np.cross(V(1, 0, 0), T6)); XR = V(1, 0, 0)      # along the hand, wrist, palm side
RP = np.stack([XR, np.cross(T6, XR), T6], 1); b.cap('tail6', PO - T6 * .060, PO + T6 * .030, .052, .060, .02); PC = PO + T6 * .092; b.ell('tail6', PC, (.082, .046, .078), .03, RP); b.ell('tail6', PC + PN * .024 - T6 * .006, (.050, .022, .042), .014, RP); FING = []
for x, a, l, r in ((0, 0, .064, .0310), (.044, 16, .057, .0295), (.076, 46, .044, .0270)):
    d = unit(T6 * np.cos(np.radians(a)) + XR * np.sin(np.radians(a))); p0 = PC + XR * x + T6 * (.050 - .034 * (a > 40)); p1 = p0 + d * l * .5; p2 = p0 + d * l + PN * .016; b.cap('tail6', p0, p1, r, r, .014); b.cap('tail6', p1, p2, r, r * .92, .010); b.ell('tail6', p2 + PN * r * .50, (r * .62, r * .62, r * .58), .008); FING.append((p1, p2, d, r)); TOES.append(('tail6', p2 + d * r * .25 - PN * .010, unit(d + PN * .3), r * .95))
for (a1, a2, *_a), (c1, c2, *_c) in zip(FING[:-1], FING[1:]): [b.cap('tail6', lerp(a1, a2, f), lerp(c1, c2, f), .011, .011, .010) for f in (-.2, .15, .5)]      # webs
K.base = b.arrays(); TG = KD(np.vstack([ring(np.linspace(u[0], u[-1], 60), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, 11), a), 1.) * V(q, 1, 1) for u, a in TONG for q in (1, -1)]))
# ------------------------------------------------ helpers for made-to-measure parts
def part(v, f, t, u, pal, bone, mirror=False): K.parts.append(((v, f, np.c_[np.clip(t, 0, .9985) + 2 * K.T(pal), np.clip(u, 0, 1)]), 8, bone, mirror))
def quads(n, m, wrap=False): i, j = np.meshgrid(np.arange(n - 1), np.arange(m if wrap else m - 1), indexing='ij'); a = (i * m + j).ravel(); c = (i * m + (j + 1) % m).ravel(); return np.concatenate([np.c_[a, a + m, c], np.c_[a + m, c + m, c]])
def face(v, f, d): g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); return f if (g * d).sum() > 0 else f[:, ::-1]
def lids(n=56, m=8):
    q = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], n + 1)[:-1, :2]; t = np.roll(q, -1, 0) - np.roll(q, 1, 0); o = np.c_[t[:, 1], -t[:, 0]]; o /= np.linalg.norm(o, axis=1, keepdims=True); o *= np.sign(((q - q.mean(0)) * o).sum(1, keepdims=True)); o = unit3(.6 * o + .4 * unit3((q - q.mean(0)) * V(1, 1.6)[:2])); hv = smooth(-.18, .16, q[:, 1] - np.interp(q[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]])); hv = np.convolve(np.r_[hv[-3:], hv, hv[:3]], np.ones(7) / 7, 'valid'); z = E_['z']; w = lerp(.0135, .0190, hv); rg_ = lerp(.0032, .0062, hv); out = q + o * (w / z)[:, None]; po = K.drop(K.base, EO + (Eu * out[:, :1] + Ev * out[:, 1:]) * z, Ed); do = np.clip((po - EO) @ Ed, -.02, .012) - .0045; s_ = np.linspace(0, 1, m); v = []
    for f in s_: e = q + o * (w * f / z)[:, None]; di = (eyeball(q[:, 0], q[:, 1])[0] - EO) @ Ed + .0006; v.append(EO + (Eu * e[:, :1] + Ev * e[:, 1:]) * z + Ed * (lerp(di, do, smooth(0, 1, f)) + rg_ * np.sin(np.pi * f ** .62) ** .9)[:, None])
    v = np.stack(v, 1).reshape(-1, 3); i, j = np.meshgrid(np.arange(n), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); d = (((i + 1) % n) * m + j).ravel(); f = face(v, np.concatenate([np.c_[a, d, a + 1], np.c_[d, d + 1, a + 1]]), Ed); part(v, f, np.tile(s_, n), np.repeat(np.arange(n) / n, m), 'lid', 'head', True)
K.pal('lid', ['#5c2036']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#2a0a1c'), X('#5c2036'), X('#8c3a44')], np.clip(t * 1.3, 0, 1)), 0 * t, .30 + .3 * t, 0 * P); lids()
# ------------------------------------------------ the shield: a round scallop on the slope behind the neck, hinge to the head; the river wells up under its open rim
SHU, SHS = 3.72, .76; SHM = np.stack([V(-1, 0, 0), at(SHU, CU), at(SHU, CT)], 1); SHC = at(SHU, CV) + at(SHU, CU) * (at(SHU, CH) - .004)
def spart(v, f, t, u, pal, bone): part(v @ SHM.T * SHS + SHC, f, t, u, pal, bone)
B('shell', 'sp3', at(SHU, CV) + at(SHU, CU) * .10)
SC, SR = V(0, 0, 0), .335; NR = 13; HZ = -SR * .985; HY = 0.; CHIP = (-.34, .050)
def shellpt(th, r, under=0.):
    """th: -1..1 across the fan, r: 0 at the hinge .. 1 at the rim."""
    a = th * np.radians(84); w = np.cos(np.pi * NR * (th * .5 + .5)) ** 2; R_ = 2 * SR * np.cos(a * .985) ** .92 + .020 * (1 - np.abs(th) ** 3); chip = CHIP[1] * np.clip(1 - np.abs(th - CHIP[0]) / .055, 0, 1) ** .7 * (1 + .25 * np.sin(th * 160)); rr = r * (R_ * (1 - .030 * w * (np.abs(th) < .97)) - chip * r ** 6); x, z = rr * np.sin(a), HZ + rr * np.cos(a); rho = np.clip(np.hypot(x, z - SC[2]) / (SR * 1.04), 0, 1); dome = .150 * (1 - rho ** 2.4) ** .62; sad = -.85 * x * x; rib = .0135 * (np.sqrt(1 - .92 * w) - .5) * np.clip(r * 1.7, 0, 1) * (1 - .3 * r); gr = .0040 * np.interp(r, *RINGS)
    y = HY + .020 + .10 * np.clip(rr / (2 * SR), 0, 1) * 0 + dome + sad + (rib + gr) - under * (.010 + .030 * (1 - rho)); return np.stack([x, y, z], -1)
gy = np.array([.0, .28, .30, .46, .48, .62, .64, .76, .78, .88, .90, 1.]); RINGS = (gy, np.array([0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, .6]) * np.linspace(.4, 1.2, 12))
def shield():
    n, m = NR * 9 + 1, 30; th = np.linspace(-1, 1, n); r = np.r_[.0, np.linspace(.05, 1, m - 1) ** .92]; Th, Rr = np.meshgrid(th, r, indexing='ij'); v = shellpt(Th.ravel(), Rr.ravel()); f = quads(n, m); f = face(v, f, UP); spart(v, f, Rr.ravel(), (Th.ravel() + 1) / 2, 'shell', 'shell')
    mu = 7; ru = np.linspace(1, .45, mu); Th, Rr = np.meshgrid(th, ru, indexing='ij'); v2 = shellpt(Th.ravel(), Rr.ravel(), 1.); v2[Rr.ravel() > .999] = shellpt(th, np.ones(n)); f = face(v2, quads(n, mu), -UP); spart(v2, f, Rr.ravel(), (Th.ravel() + 1) / 2, 'under', 'shell')
    for s in (1, -1):      # the two ears of the hinge
        a, c = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 7), indexing='ij'); a, c = a.ravel(), c.ravel(); p = np.stack([s * (.012 + .120 * a), HY + .034 - .60 * (.12 * a) ** 2 - .010 * np.abs(c) ** 3 + .004 * np.sin(a * 22) + .010 * (1 - a), HZ + .030 + c * .034 * (1 - .35 * a) + .030 * a], 1); f = face(p, quads(9, 7), UP); spart(p, f, .55 + .4 * a, .5 + .5 * c, 'shell', 'shell')
def shellp(t, u, P, N):
    P = (P - SHC) @ SHM / SHS
    r = np.clip(t / .9985, 0, 1); th = u * 2 - 1; w = np.cos(np.pi * NR * u) ** 2; n1, n2 = noise3(P, 9., 3) - .5, noise3(P * V(1, 1, 1) + 5, 40., 2) - .5; ear = (P[:, 2] < HZ + .10) & (np.abs(P[:, 0]) > .012) & (t > .54) & (t < .96) & (np.hypot(P[:, 0], P[:, 2] - HZ) < .16)
    c = ramp([X('#c98a5c'), X('#ecc9a0'), CREAM, X('#fffaf0')], np.clip(.15 + 1.1 * r + .3 * n1, 0, 1)); q = np.interp(r, gy, np.arange(12)); st_ = (q % 2); ln = smooth(.55, .98, st_) * (st_ < 1); c = mix(c, X('#b8794c'), ln * .55 * (1 - w * .4)); c = mix(c, X('#a5683f'), smooth(.35, .95, w) * .55 * smooth(.02, .2, r)); c = mix(c, X('#d99a78'), np.exp(-((r - .55 - .04 * n1) / .05) ** 2) * .45)
    sd_ = smooth(.985, .90, np.abs(th)); bl = (.55 * smooth(.885, .905, r) + .45 * smooth(.930, .945, r)) * sd_; c = mix(c, mix(JADE, SAPH, smooth(.2, .8, w)), bl * .80 * ~ear); rim = smooth(.968, .985, r) * ~ear; c = mix(c, X('#e8f8ff'), rim * .8); ch = np.exp(-((th - CHIP[0]) / .055) ** 2) * smooth(.86, .92, r) * ~ear; c = mix(c, X('#fff4e2'), ch * .85); c = c * (1 + .16 * n2 + .14 * n1)[:, None]; e = (bl * (.10 + .30 * smooth(.6, 1., w)) * ~ear * (1 - ch))[:, None] * SAPH; return c, .0010 * n2, np.full(len(t), .36), e
SHP0 = shellp
def shellp(t, u, P, N): c, hm, ro, e = SHP0(t, u, P, N); r = np.clip(t / .9985, 0, 1); w = np.cos(np.pi * NR * u) ** 2; k = smooth(.45, 1., r) * (.25 + .75 * (1 - w)) * smooth(1., .93, np.abs(u * 2 - 1)); return mix(c, AQUA, k * .45), hm, ro, e + mix(JADE, FOAM, .45) * (k * .75)[:, None]
K.pal('shell', ['#f6ead2']); K.pals['shell']['fn'] = shellp; K.pal('under', ['#caa07c']); K.pals['under']['fn'] = lambda t, u, P, N: (mix(X('#8a4a4e'), X('#ffdccb'), smooth(.6, 1., t)), 0 * t, 0 * t + .35, JADE * (.12 * smooth(.9, 1., t))[:, None]); shield(); SHV = KD(np.vstack([q[0] for q, *_z in K.parts[-4:]]))
# ------------------------------------------------ the blades: one ribbed fin along the back edge of each forearm
def blade():
    d = unit(FC - FB); back = unit(V(.55, -.10, -1.) - d * (V(.55, -.10, -1.) @ d)); n, m = 41, 13; s = np.linspace(0, 1, n); base = lerp(FB - d * .010, FC - d * .012, s[:, None]) + back * lerp(.034, .022, s)[:, None]; L_ = .245 * (1 - s) ** .50 * smooth(-.10, .10, s) * (1 - .12 * np.cos(s * TAU * 5.5) ** 2 * (1 - s)) + .012; dr = np.stack([unit(back - d * lerp(.80, .05, q ** .7)) for q in s]); r = np.linspace(0, 1, m); nn = unit(np.cross(d, back)); top, bot = [], []
    for q in r: p = base + dr * (L_ * q)[:, None] - d * .05 * (q ** 2 * (1 - s))[:, None] + nn * (.030 * np.sin(q * 2.2) * (1 - s * .5))[:, None]; th = (.0085 * (1 - q) ** .8 + .0010 + .0028 * np.cos(s * TAU * 5.5) ** 2 * smooth(0, .2, q) * (1 - q ** 3)) * smooth(0, .03, s) ** .5; top.append(p + nn * th[:, None]); bot.append(p - nn * th[:, None])
    top, bot = np.stack(top, 1).reshape(-1, 3), np.stack(bot, 1).reshape(-1, 3); S_, R_ = np.repeat(s, m), np.tile(r, n); f = quads(n, m); part(top, face(top, f, nn), R_, S_, 'blade', 'fbR', True); part(bot, face(bot, f, -nn), R_, S_, 'blade', 'fbR', True); e = np.stack([top.reshape(n, m, 3)[:, -1], bot.reshape(n, m, 3)[:, -1]], 1).reshape(-1, 3); part(e, face(e, quads(n, 2), dr.mean(0)), np.ones(2 * n), np.repeat(s, 2), 'blade', 'fbR', True)
def bladep(t, u, P, N): rb = np.cos(u * TAU * 5.5) ** 2; n1 = noise3(P, 16., 3) - .5; c = ramp([UMBER, X('#6b3a78'), DEEP, SAPH, AQUA], np.clip(.02 + 1.02 * t + .16 * n1, 0, 1)); c = mix(c, AQUA, rb ** 3 * smooth(.12, .5, t) * .45); c = mix(c, DEEP * .7, (1 - rb) ** 4 * smooth(.1, .4, t) * smooth(1, .8, t) * .5); ed = smooth(.92, .985, t); c = mix(c, X('#effbff'), ed * .85); e = SAPH * (smooth(.35, 1., t) * .16 + ed * .5)[:, None] + AQUA * (rb ** 3 * smooth(.3, .8, t) * .10)[:, None]; return c, .001 * rb, np.full(len(t), .26), e
K.pal('blade', ['#3f8fd6']); K.pals['blade']['fn'] = bladep; blade()
# ------------------------------------------------ a moustache of water, claws
K.pal('stache', ['#9af5e2']); K.pals['stache']['fn'] = lambda t, u, P, N: (ramp([FOAM, AQUA, X('#5fdcf0'), FOAM], t), 0 * t, 0 * t + .3, ramp([FOAM, AQUA, X('#5fdcf0'), FOAM], t) * .30); K.pal('nail', ['#4a1a2c', '#7a3a44', '#c08078'], rough=.35)
def stache():
    p, n = K.hit(h(.03, -.06, .20), h(.120, -.085, .245) - h(.03, -.06, .20), .3); q = [p - n * .010] + [p + V(*g) * .66 for g in ((.045, -.026, .010), (.110, -.056, -.022), (.178, -.040, -.075), (.222, .014, -.108), (.216, .062, -.104), (.184, .070, -.086), (.170, .046, -.076), (.184, .032, -.080))]; K.hard2(q, np.array([.0050, .0100, .0106, .0086, .0066, .0052, .0040, .0028, .0008]), 'stache', 'head', n=46, seg=9)
    for i, (y, l, up) in enumerate(((-.045, .12, .20), (-.112, .10, -.42))): p, n = K.hit(h(.03, -.06, .20), h(.118, y, .235) - h(.03, -.06, .20), .3); d = unit(V(.88, up, -.36)); K.hard2([p - n * .006, p + d * l * .35 + n * .006, p + d * l * .72 + V(0, -.004, -.03), p + d * l + V(0, .012, -.075)], np.array([.0026, .0032, .0022, .0003]), 'stache', 'head', n=12, seg=6)
stache()
for bone, p, e, r in TOES: K.hard2([p - e * r * .12 + V(0, r * .12, 0), p + e * r * .30 + V(0, r * .10, 0), p + e * r * .62 - V(0, r * .16, 0)], np.array([.20, .15, .01]) * r, 'nail', bone, n=6, seg=6)
# ------------------------------------------------ pebbles that roll along inside; the favourite is alight
PEB = []; K.pal('pebble', ['#8fa3b5']); PC_ = [X(q) for q in ('#ffb347', '#e9f4ef', '#d98a8f', '#5a77c9', '#bfe6d2', '#8a5f9e', '#f1cfae', '#3f9fb0', '#e6a0a6', '#dfe9f6', '#6f8fd8', '#f7d9b0', '#c8f0e0')]
def pebbles():
    n, m = 9, 14; a, c = np.meshgrid(np.linspace(0, np.pi, n), np.arange(m) / m * TAU, indexing='ij'); s = np.stack([np.sin(a) * np.cos(c), np.cos(a), np.sin(a) * np.sin(c)], -1).reshape(-1, 3); f = face(s, quads(n, m, True), s[quads(n, m, True)[:, 0]])
    for i, (u, an, r, k) in enumerate(((5.75, .96, .066, .42), (4.95, .80, .042, .50), (5.25, -.72, .034, .55), (6.45, .86, .048, .50), (6.80, -.80, .040, .52), (7.35, .84, .058, .48), (7.75, -.62, .036, .60), (8.20, .92, .052, .48), (8.85, -.86, .040, .46), (9.55, .80, .040, .40), (10.45, -.85, .033, .36), (11.4, .9, .027, .35), (12.3, -.9, .021, .3))):
        p = ring(np.array(u), np.array(abs(an)), k) * V(1 if an > 0 else -1, 1, 1); Q, _ = np.linalg.qr(rg.normal(size=(3, 3))); v = (s * (1 + .05 * np.sin(s @ V(3, 1, 2) * 2. + i))[:, None] * V(1.12, .72, .94)) @ Q.T * r + p; part(v, f if np.linalg.det(Q) > 0 else f[:, ::-1], np.full(len(v), (i + .5) / 13), s[:, 1] * .5 + .5, 'pebble', own(u)); PEB.append((p, r * 1.25, u))
def pebp(t, u, P, N): i = np.clip((t * 13).astype(int), 0, 12); c = np.array(PC_)[i]; n1 = noise3(P, 26., 3) - .5; c = c * (1 + .5 * n1)[:, None]; bn_ = smooth(.055, .030, np.abs(u - .60 + .10 * n1)); c = mix(c, FOAM, bn_ * .85); fv = i == 0; c = mix(c, mix(AMBER, CREAM, bn_), fv * .8); return c, .001 * n1, 0 * t + .30, c * np.where(fv, .95, .13)[:, None]
K.pals['pebble']['fn'] = pebp; pebbles()
# ------------------------------------------------ the river itself: a second sculpture, meshed and painted on its own
D = Body(); D.bones, D.names = b.bones, b.names; river(D, 2.5, 15.9, lambda u: float(np.interp(u, [2.5, 3.1, 3.6, 16], [.86, .93, 1., 1.])), k=.04)
D.cap('baR', HA, HB, .135, .088, .07); D.ell('baR', lerp(HA, HB, .45), (.108, .175, .132), .07, align(HB - HA)); D.cap('bbR', HB, HC_, .082, .046, .04); D.ell('bbR', lerp(HB, HC_, .34), (.072, .118, .072), .04, align(HC_ - HB)); foot(D, 'bcR', HC_, HT_, .150, .055, 17, False)
CR = [(5.05, .070), (5.62, .100), (6.20, .125), (6.82, .118), (7.48, .095), (8.16, .070), (10.2, .040), (10.9, .046), (11.6, .046), (12.3, .040), (13.0, .032)]      # wavelets that break along the back, towards the tail
for u, a in CR:
    p, U_, T_ = at(u, CV) + at(u, CU) * at(u, CH) * .86, at(u, CU), at(u, CT); q = catmull([p, p + U_ * a * .62 + T_ * a * .14, p + U_ * a * 1.12 + T_ * a * .62, p + U_ * a * 1.16 + T_ * a * 1.25], 8); r = np.interp(np.linspace(0, 1, 8), [0, .35, .75, 1], [.68, .46, .22, .05]) * a
    for j in range(7): D.slab(own(u), q[j], q[j + 1], r[j], r[j + 1], V(1, 0, 0), .50, .05 if j == 0 else .012)
WA = D.arrays(); CRT = np.array([at(u, CV) + at(u, CU) * (at(u, CH) * .86 + a * 1.05) + at(u, CT) * a * .85 for u, a in CR]); CRA = np.array([a for _, a in CR])
B('veil0', 'shell', at(SHU, CV) + at(SHU, CU) * .24 + at(SHU, CT) * .22); B('perch', 'root', V(0, 0, 0))
def fan(M=119, N_=20):
    th = np.linspace(-.86, .86, M); a = th * np.radians(84); S0 = shellpt(th, np.full(M, .955)) @ SHM.T * SHS + SHC; Xw, U_, T_ = SHM.T; rb_ = np.cos(np.pi * NR * (th * .5 + .5)) ** 2; L_ = .70 * (1 - .26 * np.abs(th / .86) ** 2.2) * (1 - .075 * rb_); ss = np.linspace(0, 1, N_); P = [S0]
    for k in range(1, N_): ph = np.radians(np.interp((ss[k] + ss[k - 1]) / 2, [0, .35, .75, 1], [4, 34, 62, 112])); d = np.outer(np.sin(a), Xw) + np.outer(np.cos(a), T_ * np.cos(ph) + U_ * np.sin(ph)) + np.outer(np.abs(np.sin(a)) * np.sin(ph) * .62, U_); P.append(P[-1] + unit3(d) * (L_ / (N_ - 1))[:, None])
    P = np.stack(P, 1); g = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); g /= np.linalg.norm(g, axis=2, keepdims=True) + 1e-9; g = g * np.sign((g @ U_).mean()); P = P + g * (.017 * (.5 - rb_)[:, None] * smooth(0, .3, ss)[None])[..., None]; hw = (.0085 * (1 - ss) ** .6 + .0022)[None, :, None]; v = np.concatenate([(P + g * hw).reshape(-1, 3), (P - g * hw).reshape(-1, 3)]); f = face(P.reshape(-1, 3), quads(M, N_), g.reshape(-1, 3)[quads(M, N_)[:, 0]]); f = np.concatenate([f, f[:, ::-1] + M * N_]); return v, f, np.tile(np.tile(ss, M), 2), np.tile(np.repeat(th, N_), 2), P
FAN = fan()
def rings():
    V_, F_, Q_, n = [], [], [], 0
    for x, z in ((.236, -.635), (-.236, -.635), (-.225, .500)):
        for r_ in (.155, .285): m = 40; a = np.linspace(0, TAU, m); rr = np.array([r_ - .034, r_, r_ + .034]); v = np.stack([x + np.outer(np.sin(a), rr), np.full((m, 3), .008), z + np.outer(np.cos(a), rr)], -1).reshape(-1, 3); f = quads(m, 3); V_.append(v); F_.append(face(v, f, UP) + n); Q_.append(np.tile([0, .5, 1.], m)); n += len(v)
    return np.vstack(V_), np.concatenate(F_), np.concatenate(Q_)
RIP = rings(); K.pal('drop', ['#9af5e2']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(AQUA, FOAM, smooth(-.3, .5, N[:, 1])), 0 * t, 0 * t + .2, mix(JADE, FOAM, smooth(-.4, .8, N[:, 1])) * .55)
for i, k, o, r in ((14, 19, .10, .017), (30, 19, .07, .012), (44, 18, .13, .020), (59, 19, .09, .014), (74, 19, .14, .018), (90, 18, .07, .011), (105, 19, .11, .016)): p = FAN[4][i, k]; K.ball(p + unit(p - SHC) * o, r, 'drop', 'veil0', False, (1, 1.2, 1))
def sheet_(t, q, P):
    """The great scallop: threads run out along the ribs, three lines of foam turn round it, the edge breaks."""
    rb_ = np.cos(np.pi * NR * (q * .5 + .5)) ** 2; n1 = noise3(np.c_[q * 5, t * 2.5, t * 0], 1., 3) - .5; st_ = noise3(np.c_[q * 34 + 1.5 * n1, t * 2.0, t * 0 + 4], 1., 3) - .5; lc = noise3(np.c_[q * 26, t * 9, t * 0 + 8], 1., 3) - .5; c = ramp([X('#e4fff6'), X('#7df2d2'), X('#2fcfb0'), X('#1f9fd0'), X('#2f6ff0'), X('#8fc8ff')], np.clip(t * 1.02 + .30 * n1 + .16 * st_, 0, 1)); th_ = smooth(.20, .32, st_) * smooth(.04, .2, t); ln = np.max([smooth(w, w * .35, np.abs(t - t0 - .030 * (.5 - rb_) - .05 * n1)) * k_ for t0, w, k_ in ((.30, .016, .75), (.55, .014, .7), (.76, .012, .6))], 0); ed = np.maximum(smooth(.84, .93, t + .16 * lc) * smooth(-.30, -.12, lc + .9 * (t - .86)), smooth(.965, .985, t)); fo = np.max([ln, ed, th_ * .55, smooth(.05, .0, t)], 0)
    al = np.clip(.34 + .34 * st_ + .16 * (1 - rb_) + .10 * t, .12, .75) * smooth(1., .93, np.abs(q) / .86); al = np.maximum(al, fo * .95 * smooth(1., .97, np.abs(q) / .86)); cc = mix(c, FOAM, fo); return cc, .0025 * st_ + .0035 * fo, al, cc * (.20 + .36 * smooth(.45, 0, t) + .16 * th_)[:, None] * (1 - fo)[:, None] + FOAM * (fo * .34)[:, None]
def paint(P, N, kd, t, q):
    c, hh, al, e = flow(P, N); z = kd > .5
    if z.any(): c[z], hh[z], al[z], e[z] = sheet_(t[z], q[z], P[z])
    z = kd > 1.5
    if z.any(): d = np.abs(q[z] - .5) * 2; a = smooth(1., 0., d) ** 1.5 * np.clip(.62 + 1.2 * (noise3(P[z], 6., 3) - .5), .1, .9); c[z], hh[z], al[z], e[z] = AQUA, 0, a, mix(JADE, FOAM, .4) * (a * .5)[:, None]
    return c, hh, al, e
def flow(P, N):
    """The water: colour, height, see-through, light."""
    u, a, r = along(P); n = len(P); l = np.interp(u, UU, LEN); hl = (smooth(1.10, 1.35, r) * (u > 6.5) * (u < 9.6)); lx = np.where(hl > .5, P[:, 1] * 1.4, l); ax = np.where(hl > .5, np.arctan2(P[:, 0] - .23, P[:, 2] + .78 + .3 * (P[:, 1] - .4)) / np.pi, a * np.sign(P[:, 0])); R_ = at(u, CW) / .16
    sw = ax * np.pi + lx * 1.5; Q = np.c_[np.sin(sw) * R_ * .9, np.cos(sw) * R_ * .9, lx * 1.05]; w1 = noise3(Q + 3, 2.1, 3) - .5; st_ = noise3(np.c_[Q[:, :2] * 5.2 + w1[:, None] * .7, lx * 1.15], 1., 3) - .5; bandw = np.abs((st_ * 5.5 + w1 * 1.5) % 1 - .5) * 2; fl = smooth(.80, .97, bandw)
    f = np.clip((u - 3.2) / 12.6, 0, 1); lit = np.clip(.5 + .5 * N[:, 1], 0, 1); c = ramp([X('#4fe0b4'), X('#27c2a8'), X('#1c9fc4'), X('#2b6cec'), X('#3f7dff'), X('#7fc4ff')], np.clip(f + .16 * w1 - .05 * st_, 0, 1)); c = mix(c, ramp([DEEP, X('#1a4fc4'), JADE, AQUA], np.clip(lit + .5 * st_, 0, 1)), .34); c = mix(c, mix(AQUA, FOAM, .4), fl * .55)
    al = .50 + .16 * st_ + .20 * fl; e = c * (.16 + .16 * fl + .08 * f)[:, None]; hh = .0042 * st_ + .0016 * fl
    lace = noise3(P, 30., 3) - .5; k1 = np.abs(field(K.base, P)); ktg = TG.query(P)[0]; fj = smooth(.030, .006, np.minimum(k1, ktg) + .045 * lace) * smooth(5.4, 4.6, u) * (r > .8); fw = smooth(.050, .004, k1 + .03 * lace) * (u > 14); dc, ic = KD(CRT).query(P); fc = smooth(.82, .42, dc / CRA[ic] + .55 * lace) * (r > 1.02); sh = smooth(.050, .012, SHV.query(P)[0] + .03 * lace) * (a < .62)
    ft = smooth(.135, .075, P[:, 1] + .05 * lace) * (hl > .5); an = np.exp(-((P[:, 1] - .150 + .02 * w1) / .016) ** 2) * (hl > .5) * .9; hp_ = .6 * np.exp(-((r - 1.17 + .12 * lace) / .045) ** 2) * (u > 7) * (u < 9.) * (P[:, 1] > .42) * smooth(-.05, .10, lace + .1 * w1) * .8; tp = np.exp(-(a * at(u, CW) / .018 * 3) ** 2) * (u > 4.6) * .45 * smooth(-.1, .2, lace + st_)
    fo = np.max([fj, fw, fc, sh, an, hp_, tp], 0); fo = np.clip(fo * (1 + .5 * lace), 0, 1); c = mix(c, FOAM, fo * .96); hh = hh + .0035 * fo * (1 + lace); al = np.maximum(al, fo * .96); e = mix(e, FOAM * .34, fo)
    fcol = ramp([FOAM, AQUA, X('#54dcc6')], np.clip((P[:, 2] + .80) / .28 + .3 * lace, 0, 1)); c = mix(c, fcol, ft); al = np.maximum(al, ft * .97); e = mix(e, fcol * .30, ft); return c, hh, np.clip(al, 0, 1), e
# ------------------------------------------------ the coat
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; u, v, r = along(P); w1, w2, w3 = noise3(P, 3.5, 3) - .5, noise3(np.c_[P[:, 0] * 22, v * 14, u * 1.6], 1., 3) - .5, noise3(P + 7, 60., 2) - .5; hd = smooth(.735, .805, z + .25 * (y - .86)) * (z > .4); q = K.hp(P); qx, qy, qz = np.abs(q[:, 0]), q[:, 1], q[:, 2]; em = np.zeros((n, 3))
    leg = np.maximum(smooth(.140, .190, x) * smooth(.52, .45, y), 0) * (1 - hd) * (z > 0); hand = (z < -1.5) * 1.
    c = ramp([UMBER, CHEST * .9, CHEST, ROSE, TAN], np.clip(.14 + .78 * v + .45 * w1 + .22 * w2, 0, 1)); lc = ramp([CHEST, X('#bd5c50'), ROSE, TAN], np.clip(1.05 - (y - .05) / .50 + .35 * w1 + .2 * w2, 0, 1)); c = mix(c, lc, leg)
    # cream: throat, breast, belly; the edge is a row of small arcs, like the rim of a scallop
    vb = np.interp(u, [0, 1, 2, 3, 4, 5], [.46, .52, .60, .66, .70, .80]); arc = np.abs(np.sin(np.interp(u, UU, LEN) * 24.)); el = (v - vb) - .034 * (1 - np.sqrt(np.clip(1 - (1 - arc) ** 2, 0, 1))) * smooth(.6, 1., u) + .024 * w2; body = (1 - hd) * (1 - hand); cm = smooth(-.010, .012, el) * body * (1 - leg * smooth(1.10, 1.25, r)); cr = ramp([WARM, CREAM, X('#fffaf0')], np.clip(.35 + 1.4 * np.clip(v - vb, 0, .4) + .5 * w2 + .3 * w1, 0, 1)); c = mix(c, cr, cm); ln = np.exp(-((el + .034) / .010) ** 2) * body * smooth(.6, 1.1, u) * (1 - leg); c = mix(c, WARM, ln * .6)
    # wet points: the fur lights up where it turns into water
    wt = smooth(3.3, 4.9, u) * body * (u < 7) * (1 - leg); c = mix(c, ramp([CHEST, ROSE, X('#ffb7a0'), X('#ffe6d8')], np.clip(wt + .3 * w2, 0, 1)), smooth(.0, .35, wt) * .85); em += X('#ff9a86') * (.22 * wt)[:, None]
    # head: a rose cap, cream from the whisker pads over the cheeks to the throat
    hb = np.interp(qz, [-.30, -.10, .04, .13, .22, .32], [-.070, -.052, -.036, -.030, -.026, -.030]) + .02 * w2; hc_ = ramp([UMBER, CHEST, X('#c46355'), ROSE, TAN], np.clip(.70 - 2.0 * (qy + .02) + .5 * w1 + .25 * w2, 0, 1)); hc_ = mix(hc_, UMBER, np.exp(-((qx / .036) ** 2 + ((qz - .10) / .16) ** 2)) * smooth(.03, .09, qy) * .40); cc = ramp([WARM, CREAM, X('#fffaf0')], np.clip(.60 + 3.0 * (hb - qy) + .4 * w2, 0, 1)); hm_ = smooth(.012, -.012, qy - hb); hc_ = mix(hc_, cc, hm_)
    bw = np.exp(-(((qx - .098) / .040) ** 2 + ((qy - .122 - .25 * (qx - .098)) / .014) ** 2)) * smooth(.02, .08, qz); hc_ = mix(hc_, CREAM, np.clip(bw * 1.3, 0, 1) * .85)      # two pale brows
    d = np.linalg.norm(A - EO, axis=1); hc_ = mix(hc_, UMBER, smooth(.082, .058, d) * .45)
    ear = smooth(.074, .060, np.linalg.norm((np.c_[qx, qy, qz] - V(.176, .102, -.080)) * V(1, 1, .9), axis=1)); inn = ear * smooth(.050, .034, np.linalg.norm(np.c_[qx, qy, qz] - V(.196, .110, -.060), axis=1)); hc_ = mix(hc_, CHEST, ear * .5 * (1 - inn)); hc_ = mix(hc_, X('#ffb7a0'), inn * .8)
    ns = smooth(1.12, .94, np.linalg.norm((np.c_[qx, qy, qz] - V(0, -.012, .292)) / V(.042, .027, .031), axis=1)); hc_ = mix(hc_, X('#4a1530'), ns); hc_ = mix(hc_, X('#a04a62'), ns * smooth(.2, .9, N[:, 1]) * .6); nl = smooth(.010, .004, qx) * smooth(-.032, -.038, qy) * smooth(-.116, -.104, qy) * smooth(.24, .26, qz); hc_ = mix(hc_, X('#7a3444'), nl * .8); c = mix(c, hc_, hd)
    # gloves: cream to the wrist with a scalloped cuff
    ga = np.abs(np.sin(np.arctan2(x - FC[0], z - .39) * 3.5)); gl_ = smooth(.008, -.008, y - .170 - .022 * np.sqrt(np.clip(1 - (1 - ga) ** 2, 0, 1))) * (z > .2) * (x > .1); gc = ramp([WARM, CREAM, X('#fffaf0')], np.clip(.5 + .8 * w1 + .4 * N[:, 1], 0, 1)); web = smooth(.52, .60, z) * smooth(.040, .028, y); gc = mix(gc, AQUA, web * .5); c = mix(c, gc, gl_)
    # the paw at the end: rose fur outside, a warm open palm
    s = (P - PC) @ PN; t = (P - PO) @ T6; hc2 = ramp([CHEST, ROSE, TAN, X('#ffd6c4')], np.clip(.25 + 3.2 * t + .5 * w1 + .2 * w2, 0, 1)); pl = smooth(.012, .024, s) * smooth(.03, .06, t); hc2 = mix(hc2, X('#ffe2d2'), pl * .9); pd = smooth(1.1, .9, np.linalg.norm(np.c_[(P - PC) @ XR / .046, (t - .086) / .042], axis=1)) * pl
    for p1, p2, d_, r_ in FING: pd = np.maximum(pd, smooth(1.15, .85, np.linalg.norm(A - (p2 + PN * r_ * .60), axis=1) / (r_ * .80)))
    hc2 = mix(hc2, X('#ff8f8c'), pd * .85); c = mix(c, hc2, hand); em += X('#ff9a86') * (hand * (.10 + .10 * pd))[:, None]
    gl = smooth(.62, .78, noise3(np.c_[P[:, 0] * 70, v * 34, u * 2.6], 1., 2)) * smooth(-.2, .6, N[:, 1]) * (1 - hand) * (1 - ns) * (1 - cm) * (1 - hd); c = mix(c, X('#ffc9b0'), gl * .22); K.wet = np.clip(ns * .9 + gl * .4 + wt * .6, 0, 1); K.em_ = em; K.rel = .0008 * w3 - .003 * nl * hd; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """A spring seen from above: water turns round the pupil from amber through jade to sapphire, and leaves lines of foam."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = -.03, .02, .70; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); s = (a / TAU * 3 + 1.35 * np.log(np.clip(r, .05, 2)) + .05 * np.sin(a * 5)) % 1; fm = np.exp(-((s - .5) / .085) ** 2) * smooth(.46, .56, r) * smooth(1., .84, r)
    I = ramp([X('#fff2b8'), X('#ffd27a'), X('#7ff0c4'), X('#22c0a4'), X('#1f78d8'), X('#173a9c'), X('#0c1c54')], np.clip((r - .36) / .66, 0, 1).ravel() ** .95).reshape(*n, 3); I = mix(I, FOAM, fm * .75); I = mix(I, X('#bafbe6'), smooth(.05, -.50, dy) * smooth(1., .6, r) * .35); W_ = mix(np.broadcast_to(X('#4a1a30'), I.shape), X('#1c0814'), smooth(1., 1.6, r)); c = mix(W_, I, smooth(1.03, .96, r))
    pm = smooth(1.05, .93, r / .42); c = mix(c, X('#080616'), pm); sh = smooth(-.38, -.02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = c * (smooth(1.0, .5, r) * (1 - pm) * (1 - .7 * sh))[..., None] * .40
    h1 = smooth(1.15, .8, np.hypot(dx + .17, (dy - .19) * 1.1) / .130); h2 = smooth(1.2, .5, np.hypot(dx - .17, (dy + .20) * 1.4) / .09) * .45; c = mix(c, V(1, 1, 1), np.maximum(h1, h2)); e = mix(e, V(1, 1, 1), h1 * .8); inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#1c0814'), c.shape), c, inn); e = e * inn[..., None]; return np.dstack([c, smooth(.012, -.012, d - .05)]), e
hero.eye_paint = iris
K.coat('#a5463f', '#a5463f', '#fff1de', 'fur', .021, relief=.45, tone=.10, gap=.30, bellyw=.5, mouthc='#5a1c30', rough=.56, marks=[coat], flow=lambda p, n_: unit3(at(along(p)[0], CT) + np.c_[p[:, 0] * 0, -.9 * (np.abs(p[:, 0]) > .18) * (p[:, 1] < .45) * (p[:, 2] > 0), p[:, 0] * 0]))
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
G = {n: rot(p, y_, r_) for n, p, y_, r_ in (('chest', 0, 4, 0), ('neck', 0, 12, 0), ('neck2', 0, 24, 2), ('head', 2, 42, 7), ('tail0', 0, -10, 0), ('tail1', 0, -26, 0), ('tail2', 0, -34, 0), ('tail3', 0, -24, 0), ('tail4', 0, 2, 0), ('tail5', 0, 26, 0), ('tail6', 30, 42, -6))}
FW = (0, 0, 1); BK = (0, 0, -1)
G['faR'] = to('faR', 'fbR', (.42, -.42, .80), BK, (0, -1, -.4)); G['fbR'] = to('fbR', 'fcR', (.22, .42, .88), BK, (.35, -1, 0)); G['fcR'] = to('fcR', (FT - FC) * V(1, .6, 1), (.20, .05, 1), UP, (.10, 1, .1))
K.pose = solve(G)[0]
# ------------------------------------------------ everything bends on one line; the river is its own see-through skin
WG0 = kit.write_glb; CHN = [(n, u) for n, u in BN[::-1]] + TB      # throat to wrist
def chain(u):
    """Weights along the river. Between throat and hips a bone reaches forward from its joint, in the tail it reaches back."""
    names = [n for n, _ in CHN]; ed = [(q, .38) for _, q in BN[::-1][:-1]] + [(q, .34) for _, q in TB]; g = [smooth(q - w, q + w, u) for q, w in ed]; o, left = [], np.ones(len(u)); [(o.append(left * (1 - gi)), left := left * gi) for gi in g]; o.append(left); return names, np.stack(o, 1)
def relax(v, w, jt, R0, step, it=14):
    far = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - jt, axis=1); near = np.nonzero(far < R0)[0]; g = np.unique(np.floor(v[near] / step).astype(int), axis=0, return_index=True)[1]; Q_ = v[near][g]; wu = w[near][g]; dd, kk = KD(Q_).query(Q_, k=20); gk = np.exp(-(dd / (step * 1.9)) ** 2); gk /= gk.sum(1, keepdims=True); fall = smooth(R0 * .96, R0 * .5, far[near][g])
    for _ in range(it): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall[:, None])
    dd, kk = KD(Q_).query(v[near], k=8); gk = np.exp(-(dd / (step * .9)) ** 2) + 1e-9; gk /= gk.sum(1, keepdims=True); w[near] = lerp(w[near], (wu[kk] * gk[..., None]).sum(1), smooth(R0, R0 * .88, far[near])[:, None])
def water(bones):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; pr = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; side = np.array([[pr(q, 'L'), pr(q, 'R')] for q in bn]); v, f = polygonise(WA, (-.45, -.05, -2.25), (.45, 1.75, .60), .0105); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=15000, agg=3); v = v.astype(float); v[:, 1] = np.maximum(v[:, 1], 0); n = grads(WA, v); f = face(v, f, n[f[:, 0]])
    w = forge.skin(WA, v, len(bn), side); names, cw = chain(along(v)[0]); ii = [bi[q] for q in names]; t = w[:, ii].sum(1, keepdims=True); w[:, ii] = t * cw; relax(v, w, np.array(bones[bi['baR']][2], float), .27, .016)
    fv, ff, ft, fq, _ = FAN; rv, rf, rq = RIP; fw = np.zeros((len(fv), len(bn))); k = smooth(.0, .35, ft); fw[:, bi['shell']] = 1 - k; fw[:, bi['veil0']] = k; rw = np.zeros((len(rv), len(bn))); rw[:, bi['perch']] = 1; n0 = len(v); at_ = np.c_[np.r_[np.zeros(n0), np.ones(len(fv)), np.full(len(rv), 2.)], np.r_[np.zeros(n0), ft, np.zeros(len(rv))], np.r_[np.zeros(n0), fq, rq]]; f = np.concatenate([f, ff + n0, rf + n0 + len(fv)]); n = np.vstack([n, normals(fv, ff), np.tile(UP, (len(rv), 1))]); v = np.vstack([v, fv, rv]); w = np.vstack([w, fw, rw])
    S = 1024; mi, f2, uv = forge.unwrap(v, f, n, S); v, n, w, at_ = v[mi], n[mi], w[mi], at_[mi]; O, MK = raster(uv, np.asarray(f2).astype(np.int64), np.concatenate([v, n, at_], 1).astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), unit3(O[m][:, 3:6].astype(float) + 1e-9); c, hh, al, e = paint(P, N, *O[m][:, 6:9].astype(float).T)
    def img(a, lin=False): q = np.zeros((S, S, a.shape[1])); q[m] = a; q = bleed(q, MK); return ((q if lin else srgb(q)).clip(0, 1) * 255 + .5).astype(np.uint8)
    H_ = np.zeros((S, S)); H_[m] = hh; nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='water', v=v, n=n, uv=np.asarray(uv), f=np.asarray(f2).reshape(-1, 3), w=w.astype(np.float32), color=Image.fromarray(np.dstack([img(c), img(al[:, None], True)]), 'RGBA'), emit=Image.fromarray(img(e)), normal=nm, rough=.18, double=False)
def write(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy(); u = along(v)[0]; names, cw = chain(u); names = names + ['head']; ii = [bi[q] for q in names]; hd = smooth(.710, .820, v[:, 2] + .45 * (v[:, 1] - .86)) * (v[:, 2] > .4); cw = np.c_[cw * (1 - hd)[:, None], hd]
    jw = w[:, bi['jaw']] / np.maximum(w[:, bi['jaw']] + w[:, bi['head']], 1e-9); w[:, bi['head']] += w[:, bi['jaw']]; w[:, bi['jaw']] = 0; hard = w[:, bi['head']] > .98; ok = (w[:, bi['shell']] < .5) & ~(hard & (v[:, 2] > .78)); t = w[:, ii].sum(1, keepdims=True); q = w.copy(); q[:, ii] = t * cw; w[ok] = q[ok]
    for p, r, u_ in PEB: m = np.linalg.norm(v - p, axis=1) < r; w[m] = 0; w[np.ix_(np.nonzero(m)[0], ii[:-1])] = chain(np.full(m.sum(), u_))[1]      # a pebble stays whole
    w[:, bi['jaw']] = w[:, bi['head']] * jw; w[:, bi['head']] *= 1 - jw; relax(v, w, np.array(bones[bi['faR']][2], float), .21, .014); parts[0]['w'] = w / np.maximum(w.sum(1, keepdims=True), 1e-6); WG0(path, bones, parts + [water(bones)], **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit.write_glb = write
from wonder import wonder
wonder(K, flow=[lambda A, N, q, P: (np.clip(smooth(4.6, 6.5, along(P)[0]) * smooth(15.6, 14.5, along(P)[0]) * smooth(.10, .35, P[:, 1]) * .8, 0, 1), 0)], trace='ripples')
K.save(res=.0060, tris=72000)
