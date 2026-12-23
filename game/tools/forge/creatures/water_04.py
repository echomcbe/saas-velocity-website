"""WATER 4. CORALCAZAR the hermit crab, the Castle on the Tide: it outgrew every shell in the sea, so it lets the reef build its home, and everyone may lodge there.

ONE IDEA: one sea shell that slowly grew into a castle. The core is a true whelk spiral; every knob along its shoulder has become a tower of coral, and the towers climb
round the spiral like a street, each one a little smaller than the last, up to the keep at the tip. Nothing in it was made by hands.
REAL ANIMAL: two long pairs of jointed legs and a short one at the shell, eyes on stalks, whip feelers, a small claw for the housework and one giant claw. Real hermit crabs
shut their shell with that big claw like a door: here it is half as large again, with the round outline of a gate.
WHY WATER: tide pools. Wet sandstone below the tide mark, sea moss in the joints, barnacles, corals that hold their cups up to the light.
RING: the lip of the shell, a round arch of sandstone and pink coral that the crab itself lives in; one tiny window burns in the keystone.
MOTIF: the round arch. Big: the arch and the gate claw. Medium: the tower crowns. Small: every lit window.
POSE: stopped in mid walk, castle leaning back, gate claw raised beside it like a shield, eyes up: you may come closer, and you may wipe your feet.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from forge import polygonise, grads, Body
import fast_simplification as fs
from scipy.spatial import cKDTree as KD
from scipy.interpolate import PchipInterpolator as PI
X = hexc; TAU = 2 * np.pi
SAND, STONE, SHADE, PINK, BLUSH, RED, WINE, GREEN, MOSS, LIGHT, CREAM, DARK = [X(q) for q in ('#d9b382', '#c0925f', '#7d5a45', '#ff7f77', '#ffb8a6', '#d9463f', '#7c2338', '#3fae8f', '#2f6e5a', '#ffe7a8', '#fff3df', '#2a1626')]
OFF = V(0, .18, 0)      # the crab is drawn standing on a floor at this height and set down on y = 0 at the end
class Crab(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P + OFF, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): hc = s.hc; s.hc = hc + OFF; c, hm, ro, em = super()._skin(P + OFF, N); s.hc = hc; return c, hm + s.rel, np.full(len(c), .40) + s.ro, em
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; x_, y_ = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; v, n = eyeball(x_, y_); v = v - OFF; e['v'] = np.vstack([v, v * V(-1, 1, 1)]); e['n'] = np.vstack([n, n * V(-1, 1, 1)]); e['w'] = e['w'] * 0; m = len(v); e['w'][:m, s.b.names['eyesR']] = 1; e['w'][m:, s.b.names['eyesL']] = 1; return e
K = Crab('water_04'); K.lift = 0.; K.alive = .5; K.shade = (.74, .52, .56); b = K.b; B = b.bone
K.H = H = .80; K.hc = V(0, 1.16, .86); K.S, K.L = 1.1, 1.; K.nk = [V(0, 1.1, .5)]; K.nb = V(0, 1.1, .4); K.tail = [V(0, 1., -.3)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('chest', 'root', V(0, 1.02, .30)); B('head', 'chest', V(0, 1.08, .66)); B('castle', 'root', V(0, .95, -.05))
UP = V(0, 1, 0); FR = lambda y, z: np.stack([unit(np.cross(y, unit(z - unit(y) * (unit(y) @ z)))), unit(y), unit(z - unit(y) * (unit(y) @ z))], 1)
# ------------------------------------------------ the crab: a hard shield over the head and chest, soft parts hidden in the shell
b.ell('chest', (0, 1.040, .300), (.430, .330, .420), .08); b.ell('head', (0, 1.080, .700), (.345, .285, .330), .10, rot(-6)); b.ell('head', (.170, 1.170, .660), (.160, .150, .280), .09, rot(-4, 8))
b.cap('head', (0, 1.330, .820), (0, 1.352, 1.010), .070, .040, .06); b.cap('head', (0, 1.352, 1.010), (0, 1.385, 1.130), .040, .007, .020)                                     # the rostrum, a short crest between the eyes
for p, d, r in (((.262, 1.205, .930), (.10, .055, .110), .036), ((.335, 1.130, .800), (.135, .030, .070), .034), ((.385, 1.060, .640), (.140, .010, .030), .030)): p, d = V(*p), V(*d); b.cap('head', p - d * .6, p + d * .35, r * 1.25, r * .8, .040); b.cap('head', p + d * .35, p + d, r * .8, .006, .012)      # thorns along the edge of the shield
b.ell('head', (0, .945, .880), (.185, .150, .150), .09)                                 # the muzzle
b.cap('head', (.195, 1.085, .880), (.232, 1.126, .965), .046, .036, .030); b.cap('head', (.044, 1.190, .980), (.053, 1.228, 1.040), .028, .021, .020)      # sockets of the feelers
# ------------------------------------------------ six stout legs. Every segment is thin where it hinges, swells, and ends in a cuff that guards the next joint
LEG = dict(l0=[(.270, .900, .660), (.420, .980, .760), (.950, 1.265, .985), (1.140, 1.130, 1.080), (1.430, .610, 1.230), (1.540, .180, 1.240)],
           l1=[(.300, .880, .400), (.460, .955, .400), (1.080, 1.280, .330), (1.295, 1.135, .315), (1.650, .600, .270), (1.800, .180, .205)],
           l2=[(.300, .840, .150), (.440, .900, .090), (.940, 1.095, -.240), (1.105, .960, -.350), (1.345, .540, -.510), (1.420, .180, -.600)])
LR = dict(l0=[.110, .096, .132, .098, .090, .066], l1=[.114, .102, .142, .104, .096, .070], l2=[.094, .080, .108, .080, .072, .052]); LC = []
def seg(bone, p, q, r0, rm, r1, flat, k0=.010, cuff=1.16, note=None):
    d = q - p; n = unit(np.cross(d, UP)); a, c = lerp(p, q, .34), lerp(p, q, .86); b.slab(bone, p, a, r0, rm, n, flat, k0); b.slab(bone, a, c, rm, r1 * .96, n, flat, .03); b.slab(bone, c, q - d * .015, r1 * .96, r1 * cuff, n, flat * 1.06, .02); m = unit(np.cross(n, d)); m = m if m[1] > 0 else -m; rm > .06 and k0 < .03 and b.cap(bone, lerp(p, q, .10) + m * r0 * .92, lerp(p, q, .45) + m * rm * .96, .014, .022, .024); rm > .06 and k0 < .03 and b.cap(bone, lerp(p, q, .45) + m * rm * .96, q - d * .05 + m * r1 * 1.02, .022, .016, .024)
    if note: [LC.append((*lerp(p, q, f), f, note, max(rm, r1))) for f in np.linspace(0, 1, 15)]
for n, q in LEG.items():
    P = [V(*p) for p in q]; r = LR[n]; K.pair(n + 'a', 'chest', P[0]); K.pair(n + 'b', n + 'a', P[2]); K.pair(n + 'c', n + 'b', P[3]); K.pair(n + 'd', n + 'c', P[4]); A_, B_, C_, D_ = [n + c + 'R' for c in 'abcd']
    seg(A_, P[0], P[1], r[0], r[0] * 1.02, r[1], .95, .05, note=0); seg(A_, P[1], P[2], r[1] * .74, r[2], r[1] * .84, .66, note=1); seg(B_, P[2] - unit(P[3] - P[2]) * .015, P[3], r[3] * .74, r[3] * .98, r[3] * .84, .78, note=2); seg(C_, P[3], P[4], r[4] * .70, r[4] * 1.04, r[4] * .70, .72, note=3)
    # the last joint: one curved, tapering toe with a dark hard tip
    d = P[5] - P[4]; m = lerp(P[4], P[5], .45) + unit(V(P[4][0], 0, P[4][2] - .3)) * .050; T = catmull([P[4], m, P[5] + V(0, .006, 0)], 9); R_ = np.array([.60, .82, .88, .82, .70, .56, .41, .25, .10]) * r[5]; nn = unit(np.cross(d, UP)); [b.slab(D_, T[i], T[i + 1], R_[i], R_[i + 1], nn, .80, .026) for i in range(8)]; [LC.append((*T[i], i / 8, 4, r[5])) for i in range(9)]
LC = np.array(LC); LK = KD(LC[:, :3])
# ------------------------------------------------ eyes on short strong stalks, hooded
SB, EC, ER = V(.125, 1.280, .940), V(.212, 1.555, 1.090), .120
B('eyesR', 'head', SB); B('eyesL', 'head', SB * V(-1, 1, 1)); sd_ = unit(EC - SB)
for f0, f1, r0, r1, k in ((0, .30, .088, .072, .035), (.30, .60, .072, .070, .02), (.60, .92, .070, .100, .02)): b.cap('eyesR', lerp(SB, EC, f0), lerp(SB, EC, f1), r0, r1, k)
b.ell('eyesR', EC, V(1, 1, 1) * (ER - .006), .018); b.cap('head', SB + V(.012, .010, .055), SB + V(.030, .125, .098), .050, .008, .02)
K.nz = .35; K.nos = []; K.look('noble', at=tuple((EC - K.hc) / H), look=(.40, .0, .92), size=.103 / H, top='#1a78a8', low='#c8ffff', tilt=9, lid=0)
E_ = K.dec[-1]; Eu, Ev, Ed = E_['u'], E_['v'], E_['d']; E_['o'] = EC + Ed * ER
def eyeball(x, y): a = E_['z'] / ER; g = unit3(Ed[None] + Eu[None] * (x * a)[:, None] + Ev[None] * (y * a)[:, None]); return EC + g * ER, g
os_ = E_['shape']; ks = int(np.argmax(os_[:, 0]))
for f in np.linspace(-.8, .9, 9): p, g = eyeball(np.array([f]), np.array([.80 - .20 * f * f])); b.cap('eyesR', EC + g[0] * .070, p[0] + g[0] * .010, .046, .027, .03)            # the heavy brow of the lid
K.freeze()
# ------------------------------------------------ tools for everything that is not the same left and right
def part(v, f, t, u, pal, bone, mirror=False): K.parts.append(((v, f, np.c_[np.clip(t, 0, .9985) + 2 * K.T(pal), np.clip(u, 0, 1)]), 8, bone, mirror))
def outward(v, f, c): g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); return f if (g * (v[f].mean(1) - c)).sum() > 0 else f[:, ::-1]
def solid(build, hi, step, tris, M_, o, sc, pal, bone, tl):
    c = Body(); c.bone('o', None, [0, 0, 0]); build(c); A = c.arrays(); v, f = polygonise(A, V(0, -hi[1] * .25, -hi[2]), V(*hi), step); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 4), agg=3); v = v.astype(float); g = grads(A, v); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (fn * g[f].mean(1)).sum() > 0 else f[:, ::-1]; f = f if np.linalg.det(M_) > 0 else f[:, ::-1]
    part(v @ M_.T * sc + o, f, v[:, 1] / tl, .5 + .5 * np.clip(v[:, 2] / hi[2], -1, 1), pal, bone)
def grid(n, m, wrap=True): i, j = np.meshgrid(np.arange(n - 1), np.arange(m if wrap else m - 1), indexing='ij'); a = (i * m + j).ravel(); c = (i * m + (j + 1) % m).ravel(); return np.concatenate([np.c_[a, a + m, c], np.c_[a + m, c + m, c]])
def doors():
    """The mouth of a crab closes with two flat plates. Here they are the leaves of a little arched gate, the ring's shape once more."""
    nu, nv = 13, 19; u, vv = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); u, vv = u.ravel(), vv.ravel(); w = .118 * np.sqrt(np.clip(1 - np.clip((vv - .52) / .48, 0, 1) ** 2, 0, 1)) * lerp(.62, 1., smooth(0, .5, vv)) + .004; x = .0035 + u * w; y = .835 + .205 * vv; q = np.c_[x, y, 0 * x + 1.02]; po = K.drop(K.base, q, V(0, 0, 1)); g = grads(K.base, po); ed = np.minimum(np.minimum(1 - u, (u + .02) * 2.2) * w / .030, np.minimum(vv, (1 - vv) * .8) * .205 / .024); lift = -.010 + .030 * np.clip(ed, 0, 1) ** .55 + .006 * np.sin(np.pi * np.clip(u, 0, 1)); v = po + g * lift[:, None]; f = grid(nu, nv, False); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if fn[:, 2].sum() > 0 else f[:, ::-1]; part(v, f, vv, u, 'door', 'head', True)
def doorp(t, u, P, N):
    n1 = noise3(P, 18., 3) - .5; ed = np.minimum(np.minimum(1 - u, u * 1.4) * 4.5, np.minimum(t, 1 - t) * 6.); c = ramp([X('#8f2833'), X('#c94a42'), PINK, BLUSH], np.clip(.25 + .55 * t + .5 * n1, 0, 1)); c = mix(c, WINE, smooth(.42, .12, ed) * .8); fr = smooth(.40, .60, ed) * smooth(1.05, .85, ed); c = mix(c, BLUSH, fr * .65); r = np.hypot((u - .5) / .055, (np.mod(t * 7.5, 1) - .5) / .30); kn = smooth(1.1, .8, r) * (t > .10) * (t < .82); c = mix(c, CREAM, kn * .9); return c, .003 * kn + .002 * fr, np.full(len(t), .42), 0 * P
def lathe(prof, seg_, o, d, pal, bone, wave=None, t=None):
    """prof: (radius, height) rows. wave(i, angle) -> (radius factor, extra height)."""
    n = len(prof); a = np.arange(seg_) / seg_ * TAU; F = FR(d, V(.31, .17, .94)); v = []
    for i, (r, y) in enumerate(prof): w = wave(i, a) if wave else (np.ones(seg_), np.zeros(seg_)); v.append((F[:, 0] * np.cos(a)[:, None] + F[:, 2] * np.sin(a)[:, None]) * (r * w[0])[:, None] + F[:, 1] * (y + w[1])[:, None])
    v = np.concatenate(v) + o; f = grid(n, seg_); q = v - o; ax = (q @ F[:, 1])[:, None] * F[:, 1]; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); k = slice(0, seg_ * 2); f = f if (g[k] * (q - ax)[f[k]].mean(1)).sum() > 0 else f[:, ::-1]; t = np.linspace(0, 1, n) if t is None else np.asarray(t); part(v, f, np.repeat(t, seg_), np.tile(a / TAU, n), pal, bone); return F
def lids(n=60, m=8):
    """Two lids as one soft rim: the inner edge lies on the eye, the outer edge dives into the hood round it."""
    q = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], n + 1)[:-1, :2]; t = np.roll(q, -1, 0) - np.roll(q, 1, 0); o = np.c_[t[:, 1], -t[:, 0]]; o /= np.linalg.norm(o, axis=1, keepdims=True); o *= np.sign(((q - q.mean(0)) * o).sum(1, keepdims=True)); hv = smooth(-.18, .16, q[:, 1] - np.interp(q[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]])); hv = np.convolve(np.r_[hv[-3:], hv, hv[:3]], np.ones(7) / 7, 'valid'); w = lerp(.030, .042, hv) / E_['z']; rg_ = lerp(.0075, .0170, hv); s_ = np.linspace(0, 1, m); v = []
    for f in s_: p, g = eyeball(*(q + o * (w * f)[:, None]).T); v.append(p + g * (.0010 - .016 * f ** 2.5 + rg_ * np.sin(np.pi * f ** .62) ** .9)[:, None])
    v = np.stack(v, 1).reshape(-1, 3); f = np.concatenate([np.c_[a, d, a + 1] if k else np.c_[d, d + 1, a + 1] for k in (1, 0) for a, d in [(lambda i, j: ((i * m + j).ravel(), (((i + 1) % n) * m + j).ravel()))(*np.meshgrid(np.arange(n), np.arange(m - 1), indexing='ij'))]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ Ed).sum() > 0 else f[:, ::-1]; part(v, f, np.tile(s_, n), np.repeat(np.arange(n) / n, m), 'lid', 'eyesR', True)
K.pal('lid', ['#8c2a3a']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#3a0f1c'), X('#8c2a3a'), X('#b8434a')], np.clip(t * 1.6, 0, 1)), 0 * t, 0 * t + .34, 0 * P); lids()
# ------------------------------------------------ the shell: a true logarithmic spiral, mouth to the front, tip leaning back
AX = unit(V(.06, .80, -.60)); AC = V(.02, 1.080, .110); GR = np.log(2.30) / TAU; RT, RC, HT = .690, .470, 1.80; TH = TAU * 2.95
AN = unit(V(.02, .10, 1.)); AF = FR(UP, AN); AF = np.stack([AF[:, 0], unit(np.cross(AN, AF[:, 0])), AN], 1)
E0 = unit(np.cross(AX, V(0, 0, 1))); E0 = E0 if E0[0] > 0 else -E0; E90 = np.cross(AX, E0); E90 = E90 if E90[2] > 0 else -E90      # radial and forward direction at the mouth
def core(th): s = np.exp(-GR * th); c, d = np.cos(th), np.sin(th); rad = E0 * c[:, None] - E90 * d[:, None]; return AC - E0 * RC + rad * (RC * s)[:, None] + AX * (HT * (1 - s))[:, None], rad, s      # th: angle back from the mouth
def swell(ph): return 1 + .13 * np.exp(-(((ph - .85 + np.pi) % TAU - np.pi) / .42) ** 2) - .05 * np.exp(-(((ph - .30 + np.pi) % TAU - np.pi) / .40) ** 2) + .03 * np.exp(-(((ph + .9 + np.pi) % TAU - np.pi) / .5) ** 2)       # ph 0 outwards, 90 towards the tip; the shoulder sits at 49 degrees
def skinpt(th, ph, k=1.): th, ph = np.atleast_1d(th) * 1., np.atleast_1d(ph) * 1.; C, rad, s = core(th); r = RT * s * swell(ph) * k * (1 + .035 * np.sin(th * 9.) * np.exp(-((ph - .85) / .5) ** 2)); Q = C + (rad * np.cos(ph)[:, None] + AX * np.sin(ph)[:, None]) * r[:, None]; w = smooth(.95, .0, th)[:, None]; return lerp(Q, AC + (AF[:, 0] * np.cos(ph)[:, None] + AF[:, 1] * np.sin(ph)[:, None]) * (RT * (1.02 + .04 * k)) + AN * (.03 - .52 * th)[:, None], w)
NT, NP = 172, 34; th = np.r_[np.linspace(0, TAU * 1.3, 112), np.linspace(TAU * 1.3, TH, 61)[1:]]; ph = np.arange(NP) / NP * TAU; Tg, Pg = np.meshgrid(th, ph, indexing='ij'); v = skinpt(Tg.ravel(), Pg.ravel()); f = grid(NT, NP); f = outward(v[:NP * 8], f[(f < NP * 8).all(1)], AC) if 0 else f; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - core(Tg.ravel()[f[:, 0]])[0])).sum() > 0 else f[:, ::-1]
STREET = [(.36, .172, .62, 0), (1.12, .150, .40, 1), (1.84, .138, .56, 0), (2.60, .122, .34, 1), (3.36, .112, .46, 0), (4.12, .100, .28, 1), (4.90, .092, .38, 0), (5.72, .080, .24, 1), (6.60, .076, .32, 0), (7.60, .064, .20, 1), (8.80, .060, .26, 0)]      # angle back from the gate, radius, height, crown (1) or roof (0)
WIN = [(.78, .02, 1.), (1.50, .10, 1.), (2.24, .02, 1.), (3.00, .10, 1.), (5.20, .04, 1.), (6.05, .10, 1.), (.72, -.62, .9), (5.86, -.50, .9), (7.00, .0, 1.1), (7.70, .10, 1.)]      # windows in the wall: angle, height round the whorl, size
def arch(x, y, w, hh): return np.where(y > 0, np.hypot(x, y * w / hh * 1.) - w, np.maximum(np.abs(x) - w, -y - hh * 1.15)) if 0 else np.where(y > 0, np.hypot(x, y) - w, np.maximum(np.abs(x) - w, -y - hh))     # signed distance to a round arched window, origin at the spring line
def glass(c, h_, e, d, y, w, hh):
    """A lit window with a raised stone frame, a dark reveal, crossed bars, and its light spilling onto the wall."""
    fr_ = smooth(w * .62, w * .46, np.abs(d - w * .34)); c = mix(c, mix(CREAM, SAND, .35), fr_ * .85); h_ = h_ + .009 * fr_; c = mix(c, X('#5b2a1e'), smooth(w * .16, w * .02, d)); inn = smooth(-w * .10, -w * .22, d); gl = mix(LIGHT, X('#ffb45e'), smooth(.2 * w, -hh, y) * .8); c = mix(c, gl, inn); return c, h_ - .010 * smooth(w * .05, -w * .1, d), np.maximum(e, (gl * inn[:, None] * 1.0) + X('#ffb45e') * (np.exp(-np.clip(d - w * .4, 0, 9) / (w * .9)) * (1 - inn) * .10)[:, None])
def weather(P, N, c, low=.0):
    """Tide mark, moss in the joints and the wear of salt water, the same on every stone."""
    w1, w2 = noise3(P, 2.2, 4) - .5, noise3(P + 4, 9., 3) - .5; c = c * (1 + .22 * w1 + .20 * w2)[:, None]; td = smooth(.72, .50, P[:, 1] + .16 * w1); c = mix(c, c * V(.62, .58, .60), td); c = mix(c, MOSS, smooth(.03, .16, w2 + .30 * w1 + .13 * td - .05) * (.20 + .45 * td)); return c
def wall(t, u, P, N):
    th_ = t / .9985 * TH; p_ = (u * TAU + np.pi) % TAU - np.pi; s = np.exp(-GR * th_); R_ = RT * s; n = len(t)
    row = p_ / (TAU / 20) + .04 * np.sin(th_ * 3.1); ri = np.floor(row); col = th_ * 26 / TAU + .5 * (ri % 2) + .10 * np.sin(ri * 7.1); ci = np.floor(col); dr = np.minimum(row - ri, 1 - row + ri) * (TAU / 20) * R_; dc = np.minimum(col - ci, 1 - col + ci) * TAU / 26 * (RC + RT * np.cos(p_) * .9) * s; dj = np.minimum(dr, np.abs(dc)); jo = smooth(.012, .003, dj); idn = np.abs(np.sin(ri * 12.9898 + ci * 78.233) * 43758.5453) % 1
    c = ramp([SHADE, STONE, SAND, X('#ecd0a2'), CREAM], np.clip(.42 + .30 * (idn - .5) + .22 * np.sin(p_ - .3), 0, 1)); c = mix(c, PINK * V(.95, .85, .85), smooth(.80, 1., idn) * .38); band = np.exp(-((p_ - .42) / .055) ** 2) + np.exp(-((p_ + .52) / .045) ** 2); c = mix(c, mix(PINK, RED, .25), band * .80); c = weather(P, N, c); c = mix(c, SHADE * .55, jo * .72); h_ = .0065 * smooth(.0, .016, dj) + .004 * (idn - .5) + .010 * band; e = np.zeros((n, 3))
    ao = smooth(1.02, .55, p_) * 0; c = c * (1 - .45 * smooth(1.0, 1.5, p_) - .35 * smooth(-1.6, -2.4, p_))[:, None]
    for a0, p0, k in WIN: s0 = np.exp(-GR * a0); w = .058 * k * s0 ** .55; x_ = (th_ - a0) * (RC + RT * .95) * s0; y_ = (p_ - p0) * RT * s0; m = (np.abs(x_) < w * 5) & (np.abs(y_) < w * 6); d = arch(x_[m], y_[m], w, w * 1.35); c[m], h_[m], e[m] = glass(c[m], h_[m], e[m], d, y_[m], w, w * 1.35)
    return c, h_, np.full(n, .74), e
K.pal('wall', ['#d9b382']); K.pals['wall']['fn'] = wall; part(v, f, Tg.ravel() / TH, Pg.ravel() / TAU, 'wall', 'castle')
# ------------------------------------------------ the ring: the lip of the shell is a round arch of cut sandstone with a seam of pink coral
RA = RT * 1.02; NS = 23
def ringpt(a, r, z): return AC + (AF[:, 0] * np.cos(a)[:, None] + AF[:, 1] * np.sin(a)[:, None]) * r[:, None] + AF[:, 2] * z[:, None]
def archring():
    na, nb = NS * 8, 14; a = np.arange(na) / na * TAU + np.pi / 2; k = (np.arange(na) / na * NS + .5) % 1; e = np.minimum(k, 1 - k); bl = smooth(.0, .10, e); key = (np.arange(na) / na * NS + .5) // 1 % NS == 0; q = np.arange(nb) / nb * TAU; sq = lambda x: np.sign(x) * np.abs(x) ** .55; A_, Q_ = np.meshgrid(np.arange(na), np.arange(nb), indexing='ij'); A_, Q_ = A_.ravel(), Q_.ravel(); sc = (.86 + .14 * bl + .30 * key)[A_] * (1 + .05 * np.sin(np.floor(np.arange(na) / na * NS + .5) * 5.3))[A_]; r = RA + .035 + sq(np.cos(q[Q_])) * .100 * sc + .045 * key[A_]; z = .070 + sq(np.sin(q[Q_])) * .105 * sc; v = ringpt(a[A_], r, z); f = grid(na + 1, nb) % (na * nb); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - ringpt(a[A_], RA * np.ones(len(A_)), .07 * np.ones(len(A_)))[f[:, 0]])).sum() > 0 else f[:, ::-1]; part(v, f, A_ / na, Q_ / nb, 'arch', 'castle')
def archp(t, u, P, N):
    t = t / .9985 if 0 else t; k = (t * NS + .5) % 1; i = np.floor(t * NS + .5) % NS; e = np.minimum(k, 1 - k); idn = np.abs(np.sin(i * 12.9898) * 43758.5453) % 1; c = ramp([STONE, SAND, X('#f0d8ac')], .25 + .6 * idn); c = weather(P, N, c); q = P - AC; r = np.hypot(q @ AF[:, 0], q @ AF[:, 1]); z = q @ AF[:, 2]; c = mix(c, SHADE * .6, smooth(.09, .02, e) * .8); h_ = .010 * smooth(.02, .14, e); pits = noise3(P, 26., 2); c = c * (1 - .25 * smooth(.62, .75, pits))[:, None]; h_ = h_ - .004 * smooth(.60, .75, pits); em = np.zeros((len(t), 3)); x_, y_ = q @ AF[:, 0] - .0, q @ AF[:, 1] - (RA + .085); d = arch(x_, y_, .026, .040); m = (np.abs(x_) < .11) & (y_ > -.14) & (z > .08); c[m], h_[m], em[m] = glass(c[m], h_[m], em[m], d[m], y_[m], .026, .040); return c, h_, np.full(len(t), .72), em
K.pal('arch', ['#d9b382']); K.pals['arch']['fn'] = archp; archring()
def coralseam():
    na, nb = 150, 8; a = np.arange(na) / na * TAU; q = np.arange(nb) / nb * TAU; A_, Q_ = np.meshgrid(np.arange(na), np.arange(nb), indexing='ij'); A_, Q_ = A_.ravel(), Q_.ravel(); rr_ = .036 * (1 + .30 * np.sin(a * 37) + .12 * np.sin(a * 11 + 1))[A_]; v = ringpt(a[A_], RA - .085 + np.cos(q[Q_]) * rr_, .115 + np.sin(q[Q_]) * rr_); f = grid(na + 1, nb) % (na * nb); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - ringpt(a[A_], (RA - .085) * np.ones(len(A_)), .115 * np.ones(len(A_)))[f[:, 0]])).sum() > 0 else f[:, ::-1]; part(v, f, np.clip((np.sin(q[Q_]) + 1) / 2, 0, 1), A_ / na, 'seam', 'castle')
def seam(t, u, P, N): n = noise3(P, 30., 2) - .5; po = cracks(P, .030, 5, .5); c = ramp([WINE, RED, PINK, BLUSH], np.clip(.15 + .75 * t + .4 * n, 0, 1)); c = c * (1 - .3 * smooth(.4, .1, po[0]))[:, None]; return c, .003 * n, np.full(len(t), .55), c * (.10 * t)[:, None]
K.pal('seam', ['#ff7f77']); K.pals['seam']['fn'] = seam; coralseam()
# the hall behind the gate: warm mother of pearl that falls into the dark
n_, m_ = 9, 40; fr0 = np.linspace(0, 1, n_); a = np.arange(m_) / m_ * TAU; v = np.concatenate([ringpt(a, np.full(m_, (RA - .05) * (1 - .55 * q ** 1.5)), np.full(m_, .10 - .62 * q)) for q in fr0]); f = grid(n_, m_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (AC - v[f].mean(1))).sum() > 0 else f[:, ::-1]; v = np.vstack([v, ringpt(np.zeros(1), np.zeros(1), np.array([-.52]))]); k0 = (n_ - 1) * m_; f = np.vstack([f] + [np.array([[k0 + j, k0 + (j + 1) % m_, len(v) - 1], [k0 + (j + 1) % m_, k0 + j, len(v) - 1]]) for j in range(m_)]); K.pal('hall', ['#e8a090'])
K.pals['hall']['fn'] = lambda t, u, P, N: (ramp([X('#e79a86'), X('#8e3f4c'), X('#4a1f2e'), X('#1c0c12')], np.clip(t * 1.5, 0, 1)), 0 * t, 0 * t + .35, X('#ff9a5a') * (.12 * np.exp(-((t - .12) / .14) ** 2) + .16 * np.exp(-((t - .80) / .16) ** 2))[:, None]); part(v, f, np.r_[np.repeat(fr0, m_), 1.], np.r_[np.tile(a / TAU, n_), 0], 'hall', 'castle')
# ------------------------------------------------ the towers: tube corals on every shoulder knob. Ribbed like real cup corals, their own rims make the battlements
TOW = {}
def tower(name, o, d, r, hh, crown, yaw=0., wins=((.52, .0), (.30, .33), (.70, -.30))):
    m = 32; hr = r / hh; prof = [(.30, -2.3 * hr), (.82, -1.25 * hr), (1.10, -.35 * hr), (1.0, .18), (.94, .36), (.92, .56), (.95, .74), (1.03, .84), (1.24, .905), (1.30, .935), (1.30, .985), (1.22, 1.0), (1.02, .985), (.96, .93), (.80, .87), (.42, .84), (.04, .855)]; nb = 8; y0 = [p[1] for p in prof]
    def wave(i, a): rib = 1 + .035 * np.cos(a * 16) * (3 <= i <= 8); me = smooth(-.10, .22, np.cos(a * nb)); return rib * (1 if i < 9 or i > 12 else 1.0 + 0 * a), (me * r * (.42 if i in (11, 12) else .40 if i == 10 else 0) if not crown == 0 and 10 <= i <= 12 else 0 * a)
    F = lathe([(q * r, y * hh) for q, y in prof], m, o, d, 'tower', 'castle', wave, np.r_[np.clip(y0[:12], 0, 1) * .80, .84, .88, .92, .96, .998]); TOW[name] = (o, F, r, hh, yaw, wins, crown)
    if crown == 0:      # the roof is a turret shell, wound up to a sharp tip
        n = 28; q = np.linspace(0, 1, n); R_ = r * 1.36 * (1 - q ** 1.12) + .004; L_ = r * 3.5; seg_ = 22
        def wind(i, a): z = (q[i] * 0 + 1); f_ = (np.log(np.clip(1 - q[i], .02, 1)) * -2.1 - a / TAU) % 1; return 1 + (.115 * np.sin(np.pi * f_) ** .7 - .06) * smooth(1, .93, q[i]), 0 * a
        lathe([(R_[i], hh * .95 + q[i] * L_) for i in range(n)], seg_, o, d, 'roof', 'castle', wind)
def towerp(t, u, P, N):
    n = len(t); c, h_, e = np.zeros((n, 3)), np.zeros(n), np.zeros((n, 3)); O = np.array([q[0] + q[1][:, 1] * q[3] * .5 for q in TOW.values()]); Fs = list(TOW.values()); D = np.stack([np.linalg.norm((P - q[0]) - ((P - q[0]) @ q[1][:, 1])[:, None] * q[1][:, 1], axis=1) / q[2] + 9 * np.clip(np.abs((P - q[0]) @ q[1][:, 1] / q[3] - .5) - .85, 0, 9) for q in Fs], 1); w_ = np.argmin(D, 1)
    for k in np.unique(w_):
        z = w_ == k; o, F, r, hh, yaw, wins, crown = Fs[k]; q = P[z] - o; y = q @ F[:, 1] / hh; a = np.arctan2(q @ F[:, 2], q @ F[:, 0]); ba = np.arctan2(*(V(np.sin(yaw), 0, np.cos(yaw)) @ F[:, [2, 0]])); n1 = noise3(P[z], 12., 3) - .5; rib = np.cos(a * 16); rd = np.hypot(q @ F[:, 0], q @ F[:, 2]) / r; ins = smooth(.90, 1.02, y) * smooth(1.12, .98, rd) + smooth(.80, .84, y) * smooth(.88, .80, rd)
        cc = ramp([STONE, SAND, X('#efcfa4'), BLUSH, PINK, X('#f2665f')], np.clip(.06 + .92 * np.clip(y, 0, 2) ** 1.15 + .22 * n1, 0, 1)); cc = cc * (1 - .20 * smooth(.2, -.8, rib) * smooth(.9, .8, y) + .10 * np.sin(y * hh / .034) * smooth(.88, .8, y))[:, None]; cc = weather(P[z], N[z], cc); top = smooth(.985, 1.03, y) * smooth(.95, 1.02, rd); cc = mix(cc, CREAM, top * .75); cc = mix(cc, WINE, np.exp(-((y - .885) / .020) ** 2) * smooth(.95, 1., rd) * .55); cc = mix(cc, mix(WINE, DARK, smooth(.7, .2, rd)), np.clip(ins, 0, 1) * (smooth(1.0, .86, rd))); hz = .004 * rib * smooth(.9, .8, y) * smooth(.05, .15, y) + .0015 * np.sin(y * hh / .034); em = np.zeros((z.sum(), 3))
        for y0, a0 in wins: w = r * .26; x_ = ((a - ba - a0 * TAU * .5 + np.pi) % TAU - np.pi) * r * .95; yy = (y - y0) * hh; m = (np.abs(x_) < r * 1.2) & (np.abs(yy) < r * 1.5) & (rd > .8); d = arch(x_[m], yy[m], w, w * 1.45); cc[m], hz[m], em[m] = glass(cc[m], hz[m], em[m], d, yy[m], w, w * 1.45)
        c[z], h_[z], e[z] = cc, hz, em
    return c, h_, np.full(n, .66), e
def roofp(t, u, P, N): f_ = (np.log(np.clip(1 - t, .02, 1)) * -2.1 - u) % 1; n1 = noise3(P, 14., 3) - .5; c = ramp([X('#7e2f3a'), X('#b04a48'), X('#d8705f'), X('#e99a80')], np.clip(.10 + .75 * f_ + .6 * n1, 0, 1)); fl = noise3(np.c_[P[:, 0] * 30, P[:, 1] * 5, P[:, 2] * 30], 1., 2); c = c * (1 - .28 * smooth(.52, .66, fl))[:, None]; c = mix(c, SAND, smooth(.085, .03, np.abs(f_ - .74)) * .62); c = mix(c, X('#4d1c2a'), smooth(.11, .0, np.minimum(f_, 1 - f_)) * .85); c = mix(c, LIGHT, smooth(.90, .99, t) * .7); return c, .003 * np.sin(np.pi * f_), np.full(len(t), .42), c * .02
K.pal('tower', ['#d9b382']); K.pals['tower']['fn'] = towerp; K.pal('roof', ['#ff7f77']); K.pals['roof']['fn'] = roofp
for i, (a0, r, hh, cr) in enumerate(STREET): p = skinpt(a0, .80, .97)[0]; rad = core(np.array([a0]))[1][0]; d = unit(UP + V(rad[0], 0, rad[2]) * .13 + V(0, 0, -.10)); tower(f't{i}', p, d, r, hh, cr, np.arctan2(rad[0], rad[2]) * .6 + .4, ((.55, .0), (.36, .42), (.66, -.40)) if r > .10 else ((.55, .0), (.50, .5)))
p = skinpt(.10, 2.35, .92)[0]; tower('g', p, unit(V(-.06, 1, -.06)), .150, .50, 1, .1)                         # the lower gate tower on the other side of the arch
kp = core(np.array([TH]))[0][0]; tower('keep', kp - AX * .20, unit(lerp(AX, UP, .62)), .150, .66, 0, .5, ((.62, .0), (.40, .30), (.40, -.35), (.62, .75)))
# ------------------------------------------------ the claws. Local frame: y from the wrist to the tips, z across the opening, x the thickness
PEG, PEG2 = ((.69, -.105), (.775, -.140), (.86, -.143), (.94, -.120)), ((.16, -.065), (.245, -.060), (.33, -.075), (.405, -.105))
def palm(c):
    c.cap('o', (0, .00, 0), (0, .14, .01), .085, .150, .02); c.slab('o', V(0, .12, .0), V(0, .40, .0), .200, .345, V(1, 0, 0), .52, .10); c.slab('o', V(0, .40, .0), V(0, .60, -.03), .345, .330, V(1, 0, 0), .50, .10)
    F_ = catmull([V(0, .58, -.200), V(0, .82, -.262), V(0, 1.02, -.205), V(0, 1.150, -.060)], 11); R_ = np.linspace(1, 0, 11) ** .75 * .150 + .014; [c.slab('o', F_[i], F_[i + 1], R_[i], R_[i + 1], V(1, 0, 0), .74, .05) for i in range(10)]
    for y, z in PEG: c.cap('o', (0, y, z - .05), (0, y - .006, z + .045), .040, .012, .016)       # blunt pegs along the biting edge, like the teeth of a portcullis
    c.cut('o', (0, .735, .165), (.30, .125, .175), .05)      # the hinge of the moving finger
def finger(c):
    F_ = catmull([V(0, .00, .0), V(0, .20, .075), V(0, .40, .035), V(0, .545, -.115)], 12); R_ = np.r_[.110, .148, np.linspace(1, 0, 10) ** .72 * .142 + .012]; [c.slab('o', F_[i], F_[i + 1], R_[i], R_[i + 1], V(1, 0, 0), .78, .04) for i in range(11)]
    for y, z in PEG2: c.cap('o', (0, y, z + .05), (0, y - .006, z - .045), .036, .011, .014)
def chain(names, P, R, sc=1.): return None
def clawp(k):
    M_, o, sc, hinge = k
    def fn(t, u, P, N):
        q = (P - o) @ M_ / sc; x, y, z = q.T; n = len(t); w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 18., 3) - .5; c = ramp([X('#6b1f2e'), X('#97303a'), X('#bd4643'), X('#dc6353'), X('#ec8570'), BLUSH], np.clip(.10 + .80 * y / 1.15 + .30 * w1, 0, 1)); c = c * (1 + .18 * w2)[:, None]
        # rows of pearl knobs that follow the round of the gate
        r = np.hypot(z * 1.12, np.maximum(y - .42, 0) + np.minimum(y - .42, 0) * .62); fc = smooth(.35, .62, np.abs(N @ M_[:, 0])); a = np.arctan2(z * 1.12, y - .42); ri = np.round((r - .10) / .075); dr = (r - .10 - ri * .075); na_ = np.maximum(np.round(TAU * (.10 + ri * .075) / .066), 5); da = ((a / TAU * na_ + .5 * (ri % 2)) % 1 - .5) / na_ * TAU * np.maximum(r, .05); kn = smooth(.0215, .0125, np.hypot(dr, da)) * fc * (ri >= 1) * smooth(-.0, .10, y) * smooth(1.02, .85, y); gr = np.exp(-((np.abs(dr) - .0375) / .008) ** 2) * fc * smooth(.05, .15, y) * smooth(.95, .75, y) * (ri >= 0)
        c = mix(c, WINE, gr * .40); c = mix(c, mix(SAND, CREAM, .55), kn * .92); h_ = .010 * kn - .003 * gr + .002 * w2; tip = smooth(.96, 1.10, y); c = mix(c, X('#3b1a24'), tip * .85); pg = smooth(.050, .034, np.min([np.sqrt((y - a_) ** 2 + (z - b_ - .02) ** 2 + x * x) for a_, b_ in PEG], 0)) * (k is GATE or k is NIP); c = mix(c, CREAM, pg); c = mix(c, GREEN * V(.8, .9, .9), np.exp(-((y - .035) / .045) ** 2) * .55); return c, h_ * sc, np.full(n, .42) - .06 * tip, c * 0
    return fn
def fingp(k):
    M_, o, sc = k
    def fn(t, u, P, N): q = (P - o) @ M_ / sc; x, y, z = q.T; w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 18., 3) - .5; c = ramp([X('#bd4643'), X('#dc6353'), X('#ec8570'), BLUSH], np.clip(.10 + .85 * y / .55 + .3 * w1, 0, 1)) * (1 + .18 * w2)[:, None]; l_ = np.linspace(.10, .40, 5); kn = np.max([smooth(.0215, .0125, np.hypot(y - a_, z - (.110 - 1.1 * (a_ - .2) ** 2 * 4 * .25))) for a_ in l_], 0) * smooth(.35, .62, np.abs(N @ M_[:, 0])); c = mix(c, mix(SAND, CREAM, .6), kn * .9); tip = smooth(.42, .54, y - z * .3); c = mix(c, X('#3b1a24'), tip * .85); pg = smooth(.048, .032, np.min([np.sqrt((y - a_) ** 2 + (z - b_ + .02) ** 2 + x * x) for a_, b_ in PEG2], 0)); c = mix(c, CREAM, pg); return c, (.010 * kn + .002 * w2) * sc, np.full(len(t), .42), c * 0
    return fn
def shell_arm(P, R, bones, tag):
    """The arm that carries a claw: three short, strong segments, each built in its own plane."""
    for i in range(len(P) - 1):
        d = P[i + 1] - P[i]; l = np.linalg.norm(d); r0, r1 = R[i], R[i + 1]
        def bd(c): c.slab('o', V(0, .0, 0), V(0, l * .35, 0), r0 * .76, r0 * 1.10, V(1, 0, 0), .86, .02); c.slab('o', V(0, l * .35, 0), V(0, l * .84, 0), r0 * 1.10, r1 * 1.02, V(1, 0, 0), .86, .03); c.slab('o', V(0, l * .84, 0), V(0, l * .97, 0), r1 * 1.02, r1 * 1.20, V(1, 0, 0), .90, .02); [c.cap('o', V(0, l * f, r0 * .75), V(0, l * f + .03, r0 * 1.55), r0 * .24, .005, .012) for f in (.45, .72)]
        solid(bd, (r0 * 1.7, l * 1.25, r0 * 1.9), .010 if r0 > .08 else .007, 1500, FR(d, V(-.2, .9, .4) if abs(unit(d) @ UP) < .9 else V(0, 0, 1)), P[i], 1., 'arm', bones[i], l * 1.4)
def armp(t, u, P, N): w1, w2 = noise3(P, 6., 3) - .5, noise3(P + 3, 18., 3) - .5; c = ramp([X('#8f2833'), X('#b8403f'), X('#d9584c'), X('#ec7a66')], np.clip(.1 + 1.0 * t + .7 * w1 - .2 * N[:, 1], 0, 1)) * (1 + .2 * w2)[:, None]; c = mix(c, GREEN * V(.8, .9, .9), smooth(.09, .015, t) * .5); c = mix(c, BLUSH, smooth(.655, .675, t) * smooth(.735, .715, t) * .85); c = mix(c, BLUSH, smooth(.1, -.7, N[:, 1]) * .55); gn = cracks(P, .036, 6, .6); kn = smooth(.55, .85, gn[2]) * smooth(.0, .6, N[:, 1]) * smooth(.45, .7, gn[1]); c = mix(c, SAND, kn * .55); return c, .004 * kn + .002 * w2, np.full(len(t), .42), c * 0
K.pal('arm', ['#d9463f']); K.pals['arm']['fn'] = armp
# the gate: on the far side, raised upright like a shield
# claws hang from the front of the chest
GP = [V(-.270, .950, .760), V(-.640, .830, 1.020), V(-.900, .560, 1.230), V(-.985, .600, 1.390)]; Gd = unit(V(-.10, .97, .20)); Gn = V(.52, -.05, .85); GM = FR(Gd, np.cross(Gn, Gd)); GM = GM if GM[:, 0] @ Gn > 0 else GM * V(-1, 1, 1); GM[:, 2] = -unit(np.cross(Gn - Gd * (Gn @ Gd), Gd)) if 0 else GM[:, 2]; GS = 1.02
HG = V(0, .640, .170); OP = rot(12, 0, 0)
B('gateA', 'chest', GP[0]); B('gateB', 'gateA', GP[1]); B('gateC', 'gateB', GP[2]); B('gateD', 'gateC', GP[3]); GATE = (GM, GP[3], GS, HG); FO = GP[3] + GM @ HG * GS; FM = GM @ OP; B('gateE', 'gateD', FO)
K.pal('gate', ['#ff7f77']); K.pal('gatef', ['#ff7f77'])
shell_arm(GP, [.105, .125, .128, .100], ['gateA', 'gateB', 'gateC'], 'g'); solid(palm, (.30, 1.30, .62), .0105, 7600, GM, GP[3], GS, 'gate', 'gateD', 1.18); solid(finger, (.20, .66, .34), .0095, 4200, FM, FO, GS, 'gatef', 'gateE', .56)
# the small claw, for polishing
NP_ = [V(.250, .930, .800), V(.500, .800, 1.060), V(.470, .690, 1.290), V(.380, .690, 1.400)]; Nd = unit(V(-.50, .42, .62)); Nn = V(.62, .55, .30); NM = FR(Nd, np.cross(Nn, Nd)); NM = NM if NM[:, 0] @ Nn > 0 else NM * V(-1, 1, 1); NS_ = .44; NIP = (NM, NP_[3], NS_, HG); NO = NP_[3] + NM @ HG * NS_; NF = NM @ rot(10, 0, 0)
B('nipA', 'chest', NP_[0]); B('nipB', 'nipA', NP_[1]); B('nipC', 'nipB', NP_[2]); B('nipD', 'nipC', NP_[3]); B('nipE', 'nipD', NO); K.pal('nip', ['#ff7f77']); K.pal('nipf', ['#ff7f77'])
shell_arm(NP_, [.078, .078, .070, .056], ['nipA', 'nipB', 'nipC'], 'n'); solid(palm, (.30, 1.30, .62), .015, 3000, NM, NP_[3], NS_, 'nip', 'nipD', 1.18); solid(finger, (.20, .66, .34), .014, 1500, NF, NO, NS_, 'nipf', 'nipE', .56)
K.pals['gate']['fn'] = clawp(GATE); K.pals['gatef']['fn'] = fingp((FM, FO, GS)); K.pals['nip']['fn'] = clawp(NIP); K.pals['nipf']['fn'] = fingp((NF, NO, NS_))
# ------------------------------------------------ feelers, leg thorns, barnacles, a garden of staghorn coral
K.pal('feel', ['#7c2338', '#d9463f', '#ffb8a6'], rings=0); K.pal('thorn', ['#d9463f', '#ffb8a6', '#fff3df']); K.pal('barn', ['#8d8078', '#cbbfae', '#fff3df'])
B('feelR', 'head', V(.215, 1.150, .985)); B('feelL', 'head', V(-.215, 1.150, .985))
K.pals['feel']['fn'] = lambda t, u, P, N: ((lambda b_: (mix(ramp([WINE, RED, PINK, BLUSH], t), CREAM, b_ * .75), .002 * b_, 0 * t + .5, 0 * P))(smooth(.55, .8, np.sin(t ** 1.2 * 120))))
K.hard2([(.225, 1.120, .940), (.300, 1.165, 1.060), (.520, 1.330, 1.260), (.860, 1.640, 1.380), (1.270, 1.830, 1.300), (1.640, 1.790, 1.050), (1.850, 1.640, .780)], np.array([.030, .024, .016, .012, .009, .006, .002]), 'feel', 'feelR', n=64, seg=7)
K.hard2([(.052, 1.225, 1.030), (.066, 1.262, 1.130), (.088, 1.335, 1.235), (.112, 1.330, 1.340), (.128, 1.250, 1.400)], np.array([.018, .014, .010, .008, .002]), 'feel', 'head', n=26, seg=7)
for n, q in LEG.items():
    P = [V(*p) for p in q]; r = LR[n]
    for a_, b_, rr_, fs_, bn, L_ in ((P[1], P[2], r[2], (.42, .64, .86), 'a', .075), (P[3], P[4], r[4], (.22, .44, .66), 'c', .055)):
        for f in fs_: o = lerp(a_, b_, f); d = unit(b_ - a_); n_o = unit(np.cross(d, np.cross(UP, d))); p, nn = K.hit(o, n_o, .3); K.spike(p, unit(nn + d * .75), L_ * (1.15 - .3 * f) * (rr_ / .12) ** .5, .0165, 'thorn', n + bn + 'R', n=8, seg=7)
rg = np.random.default_rng(5)
def barnp(t, u, P, N): a = np.abs(np.sin(u * TAU * 3.5)); c = ramp([X('#6f5f58'), X('#a8927c'), X('#cfb99a')], np.clip(.2 + .7 * t + .3 * (a - .5), 0, 1)); c = mix(c, DARK, smooth(.80, .90, t)); return c, .003 * a * (t < .75), np.full(len(t), .7), c * 0
K.pals['barn']['fn'] = barnp
for a0, p0, n in ((.35, -.95, 5), (4.95, -.75, 5), (1.7, -.85, 4), (3.6, -.70, 4), (5.9, -.95, 4)):
    for i in range(n): a1, p1 = a0 + rg.normal(0, .10), p0 + rg.normal(0, .13); p = skinpt(a1, p1)[0]; c0, rad, s = core(np.array([a1])); d = unit(p - c0[0]); r = rg.uniform(.020, .042); lathe([(r * 1.1, -.012), (r * .92, r * .35), (r * .58, r * 1.0), (r * .46, r * 1.05), (r * .30, r * .70), (.001, r * .62)], 9, p, d, 'barn', 'castle', None, [0, .3, .72, .78, .92, .998])
COR = []
def grow(c, p, d, L_, r, dep, side, t0):
    d = unit(d); q = [p]; e = d
    for i in range(3): e = unit(e + V(0, .10, 0) + side * rg.uniform(-.12, .12)); q.append(q[-1] + e * L_ / 3)
    t1 = t0 + (1 - t0) * (.45 if dep < 3 else 1.); r1 = r * (.80 if dep < 3 else .62); [c.cap('o', q[i], q[i + 1], lerp(r, r1, i / 3), lerp(r, r1, (i + 1) / 3), .012) for i in range(3)]
    if dep == 3: return
    for a_ in (-.52, .50) if dep else (-.80, -.10, .75): sd = unit(side + d * 0 + V(*rg.normal(0, .35, 3)) * 1.); sd = unit(sd - e * (sd @ e)); grow(c, q[-1] - e * r1 * .4, e * np.cos(a_) + sd * np.sin(a_), L_ * rg.uniform(.66, .86), r1 * .90, dep + 1, side, t1)
def bush(a0, p0, L_, r, seed):
    global rg; rg = np.random.default_rng(seed); p = skinpt(a0, p0, .97)[0]; c0, rad, s = core(np.array([a0])); d = unit(unit(p - c0[0]) + UP * .8); F = FR(d, rad[0]); c = Body(); c.bone('o', None, [0, 0, 0]); OF = V(1.2, 0, 0); grow(c, OF, V(0, 1, 0), L_, r, 0, V(.7, 0, .7), 0.); A = c.arrays(); v, f = polygonise(A, V(0, -.1, -.6), V(1.9, L_ * 3.6, .6), .0085); k = v[:, 0] > 0; ix = np.cumsum(k) - 1; f = ix[f[k[f].all(1)]]; v = v[k]; v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(3600, len(f) - 4), agg=3); v = v.astype(float); g = grads(A, v); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (fn * g[f].mean(1)).sum() > 0 else f[:, ::-1]; f = f if np.linalg.det(F) > 0 else f[:, ::-1]; part((v - OF) @ F.T + p, f, v[:, 1] / v[:, 1].max(), 0 * v[:, 0], 'stag', 'castle')
K.pal('stag', ['#ff7f77']); K.pals['stag']['fn'] = lambda t, u, P, N: ((lambda n, po: (ramp([X('#8f2d44'), RED, PINK, BLUSH, CREAM], np.clip(t * 1.05 + .25 * n, 0, 1)) * (1 - .22 * smooth(.45, .15, po))[:, None], .002 * n, 0 * t + .6, 0 * P))(noise3(P, 22., 3) - .5, cracks(P, .020, 4, .6)[0]))
bush(2.25, -.05, .170, .036, 3); bush(3.95, -.10, .150, .032, 8)
K.pal('door', ['#d9463f']); K.pals['door']['fn'] = doorp; doors()
# ------------------------------------------------ the crab's own colours: coral red above, pale below, cream knobs, sea green at every joint
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w1, w2, w3 = noise3(P, 4., 3) - .5, noise3(P + 5, 14., 3) - .5, noise3(P + 9, 40., 2) - .5; d, j = LK.query(A); on = smooth(1.55, 1.25, d / LC[j, 5]) * smooth(.36, .44, x + .15 * smooth(.9, .6, y)); f, sg = LC[j, 3], LC[j, 4]
    c = ramp([X('#5e1c2a'), X('#8f2833'), X('#b8403f'), X('#d9584c'), X('#ec7a66')], np.clip(.62 - .36 * N[:, 1] + .8 * w1, 0, 1)); c = mix(c, BLUSH, smooth(-.15, -.75, N[:, 1]) * .8); eyr = smooth(1.36, 1.42, y) * smooth(.40, .36, x) * smooth(.84, .90, z)
    # the shield: a groove across the back, a pale rim, pearl knobs in two arcs
    sh = (1 - on) * (1 - eyr); gv = np.exp(-((z - (.640 + .9 * x * x)) / .016) ** 2) * smooth(1.05, 1.15, y) * sh; c = mix(c, WINE * .8, gv * .85); rel = -.010 * gv; gn = cracks(P, .040, 6, .55); kn = smooth(.52, .86, gn[2]) * smooth(.42, .60, gn[1]) * smooth(-.05, .5, N[:, 1]) * (1 - smooth(1.17, 1.23, y) * smooth(.32, .27, x) * smooth(.78, .84, z)) * smooth(.93, .85, z); c = mix(c, mix(SAND, CREAM, .5), kn * .80 * sh * (1 - gv)); rel += .0060 * kn * sh
    # legs: dark hinge, body, pale cuff; the toe ends dark and hard
    lc = np.where(sg[:, None] > 3.5, ramp([PINK, BLUSH, CREAM, X('#a8606a'), X('#33161f')], np.clip(f * 1.08 + .1 * w2, 0, 1)), ramp([X('#8f2833'), X('#b8403f'), X('#d9584c'), X('#ec7a66')], np.clip(.10 + .8 * f + .7 * w1 - .22 * N[:, 1], 0, 1))); cuff = smooth(.90, .96, f) * (sg < 3.5); lc = mix(lc, BLUSH, cuff * .85); jn = smooth(.10, .02, f) * (sg > .5); lc = mix(lc, GREEN * V(.72, .85, .85), jn * .80); st_ = smooth(.55, .8, np.sin(f * 9.5 + 1.2 * w1)) * (sg == 1) + smooth(.5, .8, np.sin(f * 8 + .5)) * (sg == 3); lc = mix(lc, X('#8f2a35'), st_ * .50 * smooth(-.5, .3, N[:, 1])); k2 = smooth(.55, .86, gn[2]) * smooth(.5, .68, gn[1]) * (sg < 3.5) * smooth(-.4, .2, N[:, 1]); lc = mix(lc, CREAM, k2 * .55); lc = mix(lc, BLUSH, smooth(-.1, -.8, N[:, 1]) * .55 * (sg < 3.5)); c = mix(c, lc, on); rel += (.0035 * k2 + .004 * cuff) * on
    # stalks: ringed, the lids dark so that the eye is the brightest thing in the face
    e = np.linalg.norm(A - EC, axis=1); sc = ramp([X('#ef6a58'), PINK, BLUSH], np.clip((y - 1.30) / .22, 0, 1)); sc = mix(sc, RED, smooth(.4, .7, np.sin(y * 150)) * .45); sc = mix(sc, X('#8c2a3a'), smooth(.150, .108, e)); sc = mix(sc, X('#571a2c'), smooth(.0, .012, (A - EC) @ Ed - .02) * smooth(.14, .11, e) * .5); c = mix(c, sc, eyr)
    c = c * (1 + .14 * w2 + .10 * w3)[:, None]; mo = np.exp(-((x / .15) ** 2 + ((y - .93) / .15) ** 2)) * smooth(.90, 1.0, z); c = mix(c, X('#8f2833'), mo * .45); K.rel = rel + .0012 * w3; K.ro = .10 * w2 - .10 * eyr; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """A sea green eye made of many small windows, a wide dark pupil, a rim of candle light."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = -.02, -.03, .66; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx)
    I = ramp([X('#d8ffe8'), X('#86e6c4'), X('#3fae8f'), X('#1c6a5e'), X('#0b2f33')], np.clip(r, 0, 1).ravel() ** 1.2).reshape(*n, 3); s_ = .058; row = np.round(dy / (s_ * .866)); ox = (row % 2) * .5; col = np.round(dx / s_ - ox); hx = np.hypot(dx - (col + ox) * s_, dy - row * s_ * .866) / s_; I = I * (1.10 - .45 * smooth(.38, .56, hx) * smooth(.3, .6, r))[..., None]; I = mix(I, X('#f4ffd8'), smooth(.05, -.50, dy) * smooth(1., .5, r) * .45); I = mix(I, X('#ffd98a'), np.exp(-((r - .90) / .05) ** 2) * .75); W = mix(np.broadcast_to(X('#4b1a26'), I.shape), X('#1c0a12'), smooth(1., 1.6, r)); c = mix(W, I, smooth(1.03, .96, r))
    pm = smooth(1.06, .94, np.hypot(dx / .285, dy / .325)); c = mix(c, X('#050a0c'), pm); sh = smooth(-.34, -.02, d) * smooth(-.10, .25, y); c = c * (1 - .55 * sh)[..., None]; e = c * (smooth(1.0, .5, r) * (1 - pm) * (1 - .75 * sh))[..., None] * .35
    h1 = smooth(1.15, .75, np.hypot(dx + .15, (dy - .15) * 1.1) / .095); c = mix(c, V(1, 1, 1), h1); e = mix(e, V(1, 1, 1), h1 * .8); inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#1a0810'), c.shape), c, inn); e = e * inn[..., None]; return np.dstack([c, smooth(.012, -.012, d - .06)]), e
hero.eye_paint = iris
K.coat('#d9463f', '#d9463f', '#ffb8a6', 'slick', .05, relief=.15, tone=.0, bellyw=.5, rough=.42, marks=[coat])
K.pose = dict(root=[0, 0, 0], chest=[-.02, .05, 0], head=[-.04, .16, 0], castle=[-.03, 0, -.03], l0aR=[0, -.12, 0], l1aR=[0, .16, 0], l2aR=[0, -.10, 0], l0aL=[0, -.10, 0], l1aL=[0, .14, 0], l2aL=[0, -.12, 0], eyesR=[.02, .05, .03], eyesL=[-.04, .05, .04])
b.p = [(q[0], q[1], q[2], q[3] - OFF[1], q[4], q[5], q[6] - (OFF[1] if q[0] != 1 else 0), *q[7:]) for q in b.p]; b.bones = [(n, p, a - OFF if n != 'root' else a) for n, p, a in b.bones]; K.parts = [((g[0] - OFF, *g[1:]), *r) for g, *r in K.parts]; K.hc = K.hc - OFF
K.save(res=.0085, tris=40000)
