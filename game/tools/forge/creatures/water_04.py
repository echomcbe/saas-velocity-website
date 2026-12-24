"""WATER 4. CORALCAZAR, the Castle on the Tide: a crab that built its shell out of every home it ever outgrew, until the sea itself moved in.

ONE IDEA: a spiral street at high tide. The sea stands upright in the great gate, as if the arch were a pane of glass; it spills over the rim, runs UP the walls in one bright
canal between the towers, winds round the keep and is gone into the air. Small lamp-gold fish swim up the street.
IMPOSSIBLE BODY: a whelk whose shoulder knobs grew into crooked coral towers, with sea and lamplight behind every window; the crab's own legs run out into sea-glass.
INVENTED OUTLINE: a crooked castle on six long legs, towers bent like candles in a draught, one gate claw as big as the crab, and a curl of water over the keep.
STORY: a piece of coral for every home it outgrew; the lights are lit because it has lodgers; one window even in the gate claw.
RING: the lip of the shell, a round arch of apricot stone and pink coral, filled with standing water; a light burns in the keystone.
MOTIF: the round arch. Big: the gate and the gate claw. Medium: the tower crowns. Small: every lit window, and the awnings over its eyes.
Power: the open towers, water leaps from crown to crown up the castle in high arcs, Tower Volley (every tower fires at once).
COLOUR: 60 apricot and coral pink, 30 sea-glass green, 10 lamp gold.
"""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from eyes import alive
from forge import polygonise, grads, Body
import fast_simplification as fs
from scipy.spatial import cKDTree as KD
from scipy.interpolate import PchipInterpolator as PI
X = hexc; TAU = 2 * np.pi
SAND, STONE, SHADE, PINK, BLUSH, RED, WINE, GREEN, MOSS, LIGHT, CREAM, DARK = [X(q) for q in ('#f3b184', '#e08c62', '#94484e', '#ff7f86', '#ffbda6', '#e8556a', '#6e1f4a', '#5fd6b0', '#3c9c82', '#ffe7a8', '#fff3df', '#2a1234')]
OFF = V(0, .18, 0)      # the crab is drawn standing on a floor at this height and set down on y = 0 at the end
class Crab(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P + OFF, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): hc = s.hc; s.hc = hc + OFF; c, hm, ro, em = super()._skin(P + OFF, N); s.hc = hc; return c, hm + s.rel, np.full(len(c), .40) + s.ro, em + s.em_
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; x_, y_ = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; v, n = eyeball(x_, y_); v = v - OFF; e['v'] = np.vstack([v, v * V(-1, 1, 1)]); e['n'] = np.vstack([n, n * V(-1, 1, 1)]); e['w'] = e['w'] * 0; m = len(v); e['w'][:m, s.b.names['eyesR']] = 1; e['w'][m:, s.b.names['eyesL']] = 1; return e
K = Crab('water_04'); K.lift = 0.; K.alive = .5; K.shade = (.86, .46, .62); b = K.b; B = b.bone
K.H = H = .80; K.hc = V(0, 1.16, .86); K.S, K.L = 1.1, 1.; K.nk = [V(0, 1.1, .5)]; K.nb = V(0, 1.1, .4); K.tail = [V(0, 1., -.3)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('chest', 'root', V(0, 1.02, .30)); B('head', 'chest', V(0, 1.08, .66)); B('castle', 'root', V(0, .95, -.05))
UP = V(0, 1, 0); FR = lambda y, z: np.stack([unit(np.cross(y, unit(z - unit(y) * (unit(y) @ z)))), unit(y), unit(z - unit(y) * (unit(y) @ z))], 1)
# ------------------------------------------------ the crab: a hard shield over the head and chest, soft parts hidden in the shell
b.ell('chest', (0, 1.040, .300), (.430, .330, .420), .08); b.ell('head', (0, 1.080, .700), (.372, .300, .345), .10, rot(-6)); b.ell('head', (.170, 1.170, .660), (.160, .150, .280), .09, rot(-4, 8))
b.cap('head', (0, 1.330, .820), (0, 1.352, 1.010), .070, .040, .06); b.cap('head', (0, 1.352, 1.010), (0, 1.385, 1.130), .040, .007, .020)                                     # the rostrum, a short crest between the eyes
for p, d, r in (((.262, 1.205, .930), (.10, .055, .110), .036), ((.335, 1.130, .800), (.135, .030, .070), .034), ((.385, 1.060, .640), (.140, .010, .030), .030)): p, d = V(*p), V(*d); b.cap('head', p - d * .6, p + d * .35, r * 1.25, r * .8, .040); b.cap('head', p + d * .35, p + d, r * .8, .006, .012)      # thorns along the edge of the shield
b.ell('head', (0, .945, .895), (.205, .165, .160), .09)                                 # the muzzle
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
SB, EC, ER = V(.135, 1.290, .950), V(.268, 1.618, 1.115), .176
B('eyesR', 'head', SB); B('eyesL', 'head', SB * V(-1, 1, 1)); sd_ = unit(EC - SB)
for f0, f1, r0, r1, k in ((0, .30, .088, .072, .035), (.30, .60, .076, .078, .02), (.60, .92, .078, .140, .02)): b.cap('eyesR', lerp(SB, EC, f0), lerp(SB, EC, f1), r0, r1, k)
b.ell('eyesR', EC, V(1, 1, 1) * (ER - .006), .018); b.cap('head', SB + V(.012, .010, .055), SB + V(.030, .125, .098), .050, .008, .02)
K.nz = .35; K.nos = []; EYES['peep'] = [(-1.00, -.04), (-.76, .46), (-.26, .72), (.30, .74), (.80, .46), (1.02, .00), (.74, -.52), (.20, -.78), (-.36, -.76), (-.80, -.50)]; K.look('peep', at=tuple((EC - K.hc) / H), look=(.36, .02, .93), size=.152 / H, top='#1a78a8', low='#c8ffff', tilt=5, lid=0)
E_ = K.dec[-1]; Eu, Ev, Ed = E_['u'], E_['v'], E_['d']; E_['o'] = EC + Ed * ER
def eyeball(x, y): a = E_['z'] / ER; g = unit3(Ed[None] + Eu[None] * (x * a)[:, None] + Ev[None] * (y * a)[:, None]); return EC + g * ER, g
os_ = E_['shape']; ks = int(np.argmax(os_[:, 0]))
K.freeze()
# ------------------------------------------------ tools for everything that is not the same left and right
def part(v, f, t, u, pal, bone, mirror=False): K.parts.append(((v, f, np.c_[np.clip(t, 0, .9985) + 2 * K.T(pal), np.clip(u, 0, 1)]), 8, bone, mirror))
def outward(v, f, c): g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); return f if (g * (v[f].mean(1) - c)).sum() > 0 else f[:, ::-1]
def solid(build, hi, step, tris, M_, o, sc, pal, bone, tl):
    c = Body(); c.bone('o', None, [0, 0, 0]); build(c); A = c.arrays(); v, f = polygonise(A, V(0, -hi[1] * .25, -hi[2]), V(*hi), step); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 4), agg=3); v = v.astype(float); g = grads(A, v); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (fn * g[f].mean(1)).sum() > 0 else f[:, ::-1]; f = f if np.linalg.det(M_) > 0 else f[:, ::-1]
    part(v @ M_.T * sc + o, f, v[:, 1] / tl, .5 + .5 * np.clip(v[:, 2] / hi[2], -1, 1), pal, bone)
def grid(n, m, wrap=True): i, j = np.meshgrid(np.arange(n - 1), np.arange(m if wrap else m - 1), indexing='ij'); a = (i * m + j).ravel(); c = (i * m + (j + 1) % m).ravel(); return np.concatenate([np.c_[a, a + m, c], np.c_[a + m, c + m, c]])
def combs(sc=1., at=(0, .935, 1.3), bones='comb', nb=19):
    """The mouth of a hermit crab: two pairs of fine jointed limbs, each with one row of feathery bristles, folded over one another like a curtain that is never quite still. sc: size, at: a point in front of the middle of the muzzle."""
    O_ = K.drop(K.base, np.array([at], float), V(0, 0, 1))[0]; X_, F_, Q_ = [], [], []
    for k, (pts, r0, L_) in enumerate((([(.128, .078, -.060), (.182, .052, .022), (.186, -.030, .072), (.138, -.110, .084), (.074, -.158, .066)], .0250, .118), ([(.052, .096, -.022), (.086, .088, .046), (.090, .020, .094), (.062, -.056, .104), (.026, -.112, .084)], .0195, .092))):
        C = O_ + catmull([V(*q) for q in pts], 61) * sc; m = 24; R = np.interp(np.linspace(0, 1, 61), [0, .18, .40, .46, .75, 1], [1., 1.12, .92, 1.02, .62, .16]) * r0 * sc; na, nc = f'{bones}{k + 1}a', f'{bones}{k + 1}b'; K.pair(na, 'head', C[2]); K.pair(nc, na, C[m]); T_ = unit3(np.gradient(C, axis=0)); up = unit3(C - (O_ - V(0, 0, .16) * sc)); up = unit3(up - T_ * (up * T_).sum(1, keepdims=True)); sd = np.cross(T_, up); sd = sd * np.sign((sd * V(-1., -.35, 0)).sum(1, keepdims=True) + 1e-9)
        K.hard2(list(C[0:m + 2:5]), R[0:m + 2:5], 'comb', na + 'R', n=14, seg=8); K.hard2(list(C[m - 1::6]), R[m - 1::6], 'comb', nc + 'R', n=20, seg=8)
        v, fc, t, u = [], [], [], []; w = np.array([0, .36, .72, 1.])
        for i, g in enumerate(np.linspace(.20, .985, nb)):
            j = g * 60; a = lambda A_: np.array([np.interp(j, np.arange(61), A_[:, q]) for q in range(3)]); p, tt, uu, ss = a(C), unit(a(T_)), unit(a(up)), unit(a(sd)); l = L_ * sc * np.interp(g, [.20, .45, .80, 1.], [.55, 1., .82, .45]) * (1. if i % 2 else .84); d = unit(ss + tt * lerp(.35, 1.1, g) + uu * (.10 + .14 * (i % 2))); b_ = len(v) * 0 + sum(len(q) for q in v)
            ax = p + d * (w * l)[:, None] + (uu * .16 - ss * .10 + V(0, -.22, 0)) * (w ** 2 * l)[:, None]; wd = np.array([.0052, .0066, .0046, .0008]) * sc; x_ = unit(np.cross(d, uu)); y_ = np.cross(x_, d); ring = np.stack([ax + x_ * wd[:, None], ax + y_ * (wd * .55)[:, None], ax - x_ * wd[:, None], ax - y_ * (wd * .55)[:, None]], 1); v.append(ring.reshape(-1, 3))
            for e in range(3):
                for q in range(4): z_ = (q + 1) % 4; fc += [[b_ + e * 4 + q, b_ + e * 4 + 4 + q, b_ + e * 4 + z_], [b_ + e * 4 + z_, b_ + e * 4 + 4 + q, b_ + e * 4 + 4 + z_]]
            t.append(np.repeat(w, 4)); u.append(np.full(16, g))
        v, fc, t, u = np.concatenate(v), np.array(fc), np.concatenate(t), np.concatenate(u); g_ = np.cross(v[fc[0, 1]] - v[fc[0, 0]], v[fc[0, 2]] - v[fc[0, 0]]); c0 = v[:4].mean(0); fc = fc if g_ @ (v[fc[0]].mean(0) - c0) > 0 else fc[:, ::-1]
        low = (u[fc[:, 0]] * 60 >= m - 1)
        for on, bn in ((~low, na), (low, nc)):
            if on.any(): ix = np.unique(fc[on]); mp = np.zeros(len(v), int); mp[ix] = np.arange(len(ix)); part(v[ix], mp[fc[on]], t[ix], u[ix], 'frill', bn + 'R', True)
def combp(t, u, P, N): w_ = noise3(P, 30., 3) - .5; c = ramp([X('#d9546a'), X('#f4788a'), PINK, BLUSH], np.clip(t + .4 * w_, 0, 1)); jn = smooth(.05, .0, t); return mix(c, CREAM, jn * .7), .0008 * w_, 0 * t + .46, 0 * P
def frillp(t, u, P, N): c = ramp([X('#f4788a'), BLUSH, CREAM, X('#d9ffe9'), X('#8ff0cd')], np.clip(t * 1.02, 0, 1)); return c, 0 * t, 0 * t + .5, X('#62e0b8') * (smooth(.55, 1., t) * .34)[:, None]
def roof(n=29, m=7):
    """A small shell grown over each eye like an awning: it sits on top, the round eye below it stays open."""
    x_, w_ = [q.ravel() for q in np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m), indexing='ij')]; xx = x_ * lerp(.98, .46, w_ ** 1.3); y0 = 1.10 - .30 * xx ** 2; y1 = 2.25 - .75 * x_ ** 2; y = lerp(y0, y1, w_ ** .85); fl = .5 + .5 * np.cos(x_ * np.pi * 7); ed_ = smooth(1., .80, np.abs(x_)); p, g = eyeball(xx, y); hi = ER * (lerp(.150, .055, w_) + .040 * fl * (1 - .6 * w_)) * lerp(.35, 1., ed_); fw = unit3(Ed + 0 * g - g * (g @ Ed)[:, None]); top = p + g * hi[:, None] + fw * (ER * (.10 + .05 * fl) * (1 - w_) ** 2)[:, None]; bot = p - g * (ER * .03); v = np.concatenate([top, bot]); f = grid(n, m, False); g_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g_ * g[f[:, 0]]).sum() > 0 else f[:, ::-1]; k = n * m; e = lambda q: np.concatenate([np.c_[q[:-1], q[1:], q[:-1] + k], np.c_[q[1:], q[1:] + k, q[:-1] + k]]); front, back, lf, rt = np.arange(n) * m, np.arange(n) * m + m - 1, np.arange(m), np.arange(m) + (n - 1) * m; W_ = np.concatenate([e(front), e(back), e(lf), e(rt)]); cc = v.mean(0); g2 = np.cross(v[W_[:, 1]] - v[W_[:, 0]], v[W_[:, 2]] - v[W_[:, 0]]); bad = (g2 * (v[W_].mean(1) - cc)).sum(1) < 0; W_[bad] = W_[bad][:, ::-1]
    part(v, np.concatenate([f, f[:, ::-1] + k, W_]), np.r_[w_, w_ * 0], np.r_[.5 + .5 * x_, .5 + .5 * x_], 'roof', 'eyesR', True)
def roofp(t, u, P, N): fl = .5 + .5 * np.cos((u * 2 - 1) * np.pi * 7); w_ = noise3(P, 26., 3) - .5; c = mix(X('#e2688a'), CREAM, smooth(.25, .75, fl + .3 * w_)); c = mix(c, X('#c9486f'), smooth(.55, 1., t) * .55); c = mix(c, CREAM, smooth(.14, .02, t) * .6); return c * (1 + .16 * w_)[:, None], .002 * fl, 0 * t + .5, 0 * P
def lathe(prof, seg_, o, d, pal, bone, wave=None, t=None):
    """prof: (radius, height) rows. wave(i, angle) -> (radius factor, extra height)."""
    n = len(prof); a = np.arange(seg_) / seg_ * TAU; F = FR(d, V(.31, .17, .94)); v = []
    for i, (r, y) in enumerate(prof): w = wave(i, a) if wave else (np.ones(seg_), np.zeros(seg_)); v.append((F[:, 0] * np.cos(a)[:, None] + F[:, 2] * np.sin(a)[:, None]) * (r * w[0])[:, None] + F[:, 1] * (y + w[1])[:, None])
    v = np.concatenate(v) + o; f = grid(n, seg_); q = v - o; ax = (q @ F[:, 1])[:, None] * F[:, 1]; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); k = slice(0, seg_ * 2); f = f if (g[k] * (q - ax)[f[k]].mean(1)).sum() > 0 else f[:, ::-1]; t = np.linspace(0, 1, n) if t is None else np.asarray(t); part(v, f, np.repeat(t, seg_), np.tile(a / TAU, n), pal, bone); return F
def lids(n=60, m=8):
    """Two lids as one soft rim: the inner edge lies on the eye, the outer edge dives into the hood round it."""
    q = catmull(np.c_[np.vstack([os_, os_[:1]]), np.zeros(len(os_) + 1)], n + 1)[:-1, :2]; t = np.roll(q, -1, 0) - np.roll(q, 1, 0); o = np.c_[t[:, 1], -t[:, 0]]; o /= np.linalg.norm(o, axis=1, keepdims=True); o *= np.sign(((q - q.mean(0)) * o).sum(1, keepdims=True)); hv = smooth(-.18, .16, q[:, 1] - np.interp(q[:, 0], [os_[0, 0], os_[ks, 0]], [os_[0, 1], os_[ks, 1]])); hv = np.convolve(np.r_[hv[-3:], hv, hv[:3]], np.ones(7) / 7, 'valid'); w = lerp(.022, .030, hv) / E_['z']; rg_ = lerp(.0060, .0092, hv); s_ = np.linspace(0, 1, m); v = []
    for f in s_: p, g = eyeball(*(q + o * (w * f)[:, None]).T); v.append(p + g * (.0010 - .016 * f ** 2.5 + rg_ * np.sin(np.pi * f ** .62) ** .9)[:, None])
    v = np.stack(v, 1).reshape(-1, 3); f = np.concatenate([np.c_[a, d, a + 1] if k else np.c_[d, d + 1, a + 1] for k in (1, 0) for a, d in [(lambda i, j: ((i * m + j).ravel(), (((i + 1) % n) * m + j).ravel()))(*np.meshgrid(np.arange(n), np.arange(m - 1), indexing='ij'))]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ Ed).sum() > 0 else f[:, ::-1]; part(v, f, np.tile(s_, n), np.repeat(np.arange(n) / n, m), 'lid', 'eyesR', True)
K.pal('lid', ['#8c2a3a']); K.pals['lid']['fn'] = lambda t, u, P, N: (ramp([X('#7a2348'), X('#e2607e'), X('#f47f8a')], np.clip(t * 1.6, 0, 1)), 0 * t, 0 * t + .40, 0 * P); lids(); K.pal('roof', ['#fff3df']); K.pals['roof']['fn'] = roofp; roof()
# ------------------------------------------------ the shell: a true logarithmic spiral, mouth to the front, tip leaning back
AX = unit(V(.06, .80, -.60)); AC = V(.02, 1.080, .110); GR = np.log(2.30) / TAU; RT, RC, HT = .690, .470, 1.80; TH = TAU * 2.95
AN = unit(V(.02, .10, 1.)); AF = FR(UP, AN); AF = np.stack([AF[:, 0], unit(np.cross(AN, AF[:, 0])), AN], 1)
E0 = unit(np.cross(AX, V(0, 0, 1))); E0 = E0 if E0[0] > 0 else -E0; E90 = np.cross(AX, E0); E90 = E90 if E90[2] > 0 else -E90      # radial and forward direction at the mouth
def core(th): s = np.exp(-GR * th); c, d = np.cos(th), np.sin(th); rad = E0 * c[:, None] - E90 * d[:, None]; return AC - E0 * RC + rad * (RC * s)[:, None] + AX * (HT * (1 - s))[:, None], rad, s      # th: angle back from the mouth
def swell(ph): return 1 + .13 * np.exp(-(((ph - .85 + np.pi) % TAU - np.pi) / .42) ** 2) - .05 * np.exp(-(((ph - .30 + np.pi) % TAU - np.pi) / .40) ** 2) + .03 * np.exp(-(((ph + .9 + np.pi) % TAU - np.pi) / .5) ** 2)       # ph 0 outwards, 90 towards the tip; the shoulder sits at 49 degrees
def skinpt(th, ph, k=1.): th, ph = np.atleast_1d(th) * 1., np.atleast_1d(ph) * 1.; C, rad, s = core(th); r = RT * s * swell(ph) * k * (1 + .035 * np.sin(th * 9.) * np.exp(-((ph - .85) / .5) ** 2)); Q = C + (rad * np.cos(ph)[:, None] + AX * np.sin(ph)[:, None]) * r[:, None]; w = smooth(.95, .0, th)[:, None]; return lerp(Q, AC + (AF[:, 0] * np.cos(ph)[:, None] + AF[:, 1] * np.sin(ph)[:, None]) * (RT * (1.02 + .04 * k)) + AN * (.03 - .52 * th)[:, None], w)
NT, NP = 172, 34; th = np.r_[np.linspace(0, TAU * 1.3, 112), np.linspace(TAU * 1.3, TH, 61)[1:]]; ph = np.arange(NP) / NP * TAU; Tg, Pg = np.meshgrid(th, ph, indexing='ij'); v = skinpt(Tg.ravel(), Pg.ravel()); f = grid(NT, NP); f = outward(v[:NP * 8], f[(f < NP * 8).all(1)], AC) if 0 else f; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - core(Tg.ravel()[f[:, 0]])[0])).sum() > 0 else f[:, ::-1]
STREET = [(.36, .172, .80, 0), (1.12, .150, .50, 1), (1.84, .138, .74, 0), (2.60, .122, .42, 1), (3.36, .112, .60, 0), (4.12, .100, .36, 1), (4.90, .092, .50, 0), (5.72, .080, .32, 1), (6.60, .076, .42, 0), (7.60, .064, .26, 1), (8.80, .060, .34, 0)]      # angle back from the gate, radius, height, crown (1) or roof (0)
WIN = [(.78, .02, 1.), (1.50, .10, 1.), (2.24, .02, 1.), (3.00, .10, 1.), (5.20, .04, 1.), (6.05, .10, 1.), (.72, -.62, .9), (5.86, -.50, .9), (7.00, .0, 1.1), (7.70, .10, 1.)]      # windows in the wall: angle, height round the whorl, size
def arch(x, y, w, hh): return np.where(y > 0, np.hypot(x, y * w / hh * 1.) - w, np.maximum(np.abs(x) - w, -y - hh * 1.15)) if 0 else np.where(y > 0, np.hypot(x, y) - w, np.maximum(np.abs(x) - w, -y - hh))     # signed distance to a round arched window, origin at the spring line
def glass(c, h_, e, d, y, w, hh, x):
    """A window: a raised stone frame, and behind it the sea with one lamp in it and a small fish that passes the lamp."""
    fr_ = smooth(w * .62, w * .46, np.abs(d - w * .34)); c = mix(c, mix(CREAM, SAND, .30), fr_ * .9); h_ = h_ + .009 * fr_; c = mix(c, X('#7a2f4a'), smooth(w * .16, w * .02, d)); inn = smooth(-w * .06, -w * .16, d); gl = ramp([X('#1f8f86'), X('#4fcaa8'), X('#b4f5d6')], np.clip(.5 + .5 * y / hh, 0, 1)); lamp = np.exp(-((x / (w * .62)) ** 2 + ((y - .05 * hh) / (hh * .62)) ** 2)); gl = mix(gl, LIGHT, np.clip(lamp * 1.25, 0, 1)); q = (x + .18 * w) / (w * .46), (y + .30 * hh) / (w * .22); fi = np.minimum(np.hypot(*q) - 1, np.maximum(np.abs(q[1]) - np.clip(q[0] - .72, 0, .75) * 1.5, np.maximum(q[0] - 1.5, .7 - q[0]))); gl = mix(gl, X('#16645f'), smooth(.12, -.12, fi) * .9)
    c = mix(c, gl, inn); return c, h_ - .010 * smooth(w * .05, -w * .1, d), np.maximum(e, (gl * inn[:, None] * .95) + mix(LIGHT, GREEN, .35) * (np.exp(-np.clip(d - w * .4, 0, 9) / (w * .9)) * (1 - inn) * .10)[:, None])
def weather(P, N, c, low=.0):
    """Tide mark, moss in the joints and the wear of salt water, the same on every stone."""
    w1, w2 = noise3(P, 2.2, 4) - .5, noise3(P + 4, 9., 3) - .5; c = c * (1 + .22 * w1 + .20 * w2)[:, None]; td = smooth(.72, .50, P[:, 1] + .16 * w1); c = mix(c, c * V(.62, .58, .60), td); c = mix(c, MOSS, smooth(.03, .16, w2 + .30 * w1 + .13 * td - .05) * (.20 + .45 * td)); return c
def wall(t, u, P, N):
    th_ = t / .9985 * TH; p_ = (u * TAU + np.pi) % TAU - np.pi; s = np.exp(-GR * th_); R_ = RT * s; n = len(t)
    row = p_ / (TAU / 20) + .04 * np.sin(th_ * 3.1); ri = np.floor(row); col = th_ * 26 / TAU + .5 * (ri % 2) + .10 * np.sin(ri * 7.1); ci = np.floor(col); dr = np.minimum(row - ri, 1 - row + ri) * (TAU / 20) * R_; dc = np.minimum(col - ci, 1 - col + ci) * TAU / 26 * (RC + RT * np.cos(p_) * .9) * s; dj = np.minimum(dr, np.abs(dc)); jo = smooth(.012, .003, dj); idn = np.abs(np.sin(ri * 12.9898 + ci * 78.233) * 43758.5453) % 1
    c = ramp([SHADE, STONE, SAND, X('#fccba0'), CREAM], np.clip(.56 + .30 * (idn - .5) + .22 * np.sin(p_ - .3), 0, 1)); c = mix(c, PINK * V(.95, .85, .85), smooth(.80, 1., idn) * .38); band = np.exp(-((p_ - .56) / .045) ** 2) + np.exp(-((p_ - .17) / .040) ** 2) * (th_ > .5) + np.exp(-((p_ + .52) / .045) ** 2); c = mix(c, mix(PINK, RED, .25), band * .80); c = weather(P, N, c); lk = smooth(.44, .62, noise3(P + 2, 1.7, 3)); c = mix(c, mix(SHADE * .55, X('#2fb89c'), lk), jo * .80); h_ = .0065 * smooth(.0, .016, dj) + .004 * (idn - .5) + .010 * band; e = mix(GREEN, LIGHT, .25) * (smooth(.0085, .002, dj) * lk * .75 + smooth(.045, .0, dj) * lk * .07)[:, None]
    ao = smooth(1.02, .55, p_) * 0; c = c * (1 - .45 * smooth(1.0, 1.5, p_) - .35 * smooth(-1.6, -2.4, p_))[:, None]
    for a0, p0, k in WIN: s0 = np.exp(-GR * a0); w = .068 * k * s0 ** .55; x_ = (th_ - a0) * (RC + RT * .95) * s0; y_ = (p_ - p0) * RT * s0; m = (np.abs(x_) < w * 5) & (np.abs(y_) < w * 6); d = arch(x_[m], y_[m], w, w * 1.35); c[m], h_[m], e[m] = glass(c[m], h_[m], e[m], d, y_[m], w, w * 1.35, x_[m])
    return c, h_, np.full(n, .74), e
K.pal('wall', ['#d9b382']); K.pals['wall']['fn'] = wall; part(v, f, Tg.ravel() / TH, Pg.ravel() / TAU, 'wall', 'castle')
# ------------------------------------------------ the ring: the lip of the shell is a round arch of cut sandstone with a seam of pink coral
RA = RT * 1.02; NS = 23
def ringpt(a, r, z): return AC + (AF[:, 0] * np.cos(a)[:, None] + AF[:, 1] * np.sin(a)[:, None]) * r[:, None] + AF[:, 2] * z[:, None]
def archring():
    na, nb = NS * 8, 14; a = np.arange(na) / na * TAU + np.pi / 2; k = (np.arange(na) / na * NS + .5) % 1; e = np.minimum(k, 1 - k); bl = smooth(.0, .10, e); key = (np.arange(na) / na * NS + .5) // 1 % NS == 0; q = np.arange(nb) / nb * TAU; sq = lambda x: np.sign(x) * np.abs(x) ** .55; A_, Q_ = np.meshgrid(np.arange(na), np.arange(nb), indexing='ij'); A_, Q_ = A_.ravel(), Q_.ravel(); sc = (.86 + .14 * bl + .30 * key)[A_] * (1 + .05 * np.sin(np.floor(np.arange(na) / na * NS + .5) * 5.3))[A_]; r = RA + .035 + sq(np.cos(q[Q_])) * .100 * sc + .045 * key[A_]; z = .070 + sq(np.sin(q[Q_])) * .105 * sc; v = ringpt(a[A_], r, z); f = grid(na + 1, nb) % (na * nb); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - ringpt(a[A_], RA * np.ones(len(A_)), .07 * np.ones(len(A_)))[f[:, 0]])).sum() > 0 else f[:, ::-1]; part(v, f, A_ / na, Q_ / nb, 'arch', 'castle')
def archp(t, u, P, N):
    t = t / .9985 if 0 else t; k = (t * NS + .5) % 1; i = np.floor(t * NS + .5) % NS; e = np.minimum(k, 1 - k); idn = np.abs(np.sin(i * 12.9898) * 43758.5453) % 1; c = ramp([STONE, SAND, X('#fdd2aa')], .45 + .5 * idn); c = weather(P, N, c); q = P - AC; r = np.hypot(q @ AF[:, 0], q @ AF[:, 1]); z = q @ AF[:, 2]; c = mix(c, SHADE * .6, smooth(.09, .02, e) * .8); h_ = .010 * smooth(.02, .14, e); pits = noise3(P, 26., 2); c = c * (1 - .25 * smooth(.62, .75, pits))[:, None]; h_ = h_ - .004 * smooth(.60, .75, pits); em = np.zeros((len(t), 3)); x_, y_ = q @ AF[:, 0] - .0, q @ AF[:, 1] - (RA + .085); d = arch(x_, y_, .026, .040); m = (np.abs(x_) < .11) & (y_ > -.14) & (z > .08); c[m], h_[m], em[m] = glass(c[m], h_[m], em[m], d[m], y_[m], .026, .040, x_[m]); return c, h_, np.full(len(t), .72), em
K.pal('arch', ['#d9b382']); K.pals['arch']['fn'] = archp; archring()
def coralseam():
    na, nb = 150, 8; a = np.arange(na) / na * TAU; q = np.arange(nb) / nb * TAU; A_, Q_ = np.meshgrid(np.arange(na), np.arange(nb), indexing='ij'); A_, Q_ = A_.ravel(), Q_.ravel(); rr_ = .036 * (1 + .30 * np.sin(a * 37) + .12 * np.sin(a * 11 + 1))[A_]; v = ringpt(a[A_], RA - .085 + np.cos(q[Q_]) * rr_, .115 + np.sin(q[Q_]) * rr_); f = grid(na + 1, nb) % (na * nb); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - ringpt(a[A_], (RA - .085) * np.ones(len(A_)), .115 * np.ones(len(A_)))[f[:, 0]])).sum() > 0 else f[:, ::-1]; part(v, f, np.clip((np.sin(q[Q_]) + 1) / 2, 0, 1), A_ / na, 'seam', 'castle')
def seam(t, u, P, N): n = noise3(P, 30., 2) - .5; po = cracks(P, .030, 5, .5); c = ramp([WINE, RED, PINK, BLUSH], np.clip(.15 + .75 * t + .4 * n, 0, 1)); c = c * (1 - .3 * smooth(.4, .1, po[0]))[:, None]; return c, .003 * n, np.full(len(t), .55), c * (.10 * t)[:, None]
K.pal('seam', ['#ff7f77']); K.pals['seam']['fn'] = seam; coralseam()
# the hall behind the gate: warm mother of pearl that falls into the dark
n_, m_ = 9, 40; fr0 = np.linspace(0, 1, n_); a = np.arange(m_) / m_ * TAU; v = np.concatenate([ringpt(a, np.full(m_, (RA - .05) * (1 - .55 * q ** 1.5)), np.full(m_, .10 - .62 * q)) for q in fr0]); f = grid(n_, m_); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (AC - v[f].mean(1))).sum() > 0 else f[:, ::-1]; v = np.vstack([v, ringpt(np.zeros(1), np.zeros(1), np.array([-.52]))]); k0 = (n_ - 1) * m_; f = np.vstack([f] + [np.array([[k0 + j, k0 + (j + 1) % m_, len(v) - 1], [k0 + (j + 1) % m_, k0 + j, len(v) - 1]]) for j in range(m_)]); K.pal('hall', ['#e8a090'])
K.pals['hall']['fn'] = lambda t, u, P, N: (ramp([X('#6fdcb8'), X('#2c9c8c'), X('#125a60'), X('#0a2c40')], np.clip(t * 1.5, 0, 1)), 0 * t, 0 * t + .35, X('#7fe8c4') * (.16 * np.exp(-((t - .12) / .14) ** 2) + .16 * np.exp(-((t - .80) / .16) ** 2))[:, None]); part(v, f, np.r_[np.repeat(fr0, m_), 1.], np.r_[np.tile(a / TAU, n_), 0], 'hall', 'castle')
# ------------------------------------------------ the towers: tube corals on every shoulder knob. Ribbed like real cup corals, their own rims make the battlements
TOW = {}
def sway(y, LT): return (np.clip(y, 0, 9) / LT) ** 1.7
def tower(name, o, d, r, hh, crown, yaw=0., wins=((.52, .0), (.30, .33), (.70, -.30)), lean=.18, turn=0.):
    LT = hh * .95 + r * 4.0; F0 = FR(d, V(.31, .17, .94)); bv = (F0[:, 0] * np.cos(turn) + F0[:, 2] * np.sin(turn)) * lean * LT      # towers grow crooked: the bend starts at the foot and is strongest at the tip
    def bent(): (g, *r_), *z_ = K.parts[-1]; K.parts[-1] = ((g + bv * sway((g - o) @ F0[:, 1], LT)[:, None], *r_), *z_)
    m = 28; hr = r / hh; prof = [(.30, -2.3 * hr), (.82, -1.25 * hr), (1.10, -.35 * hr), (1.0, .18), (.94, .36), (.92, .56), (.95, .74), (1.03, .84), (1.24, .905), (1.30, .935), (1.30, .985), (1.22, 1.0), (1.02, .985), (.96, .93), (.80, .87), (.42, .84), (.04, .855)]; nb = 8; y0 = [p[1] for p in prof]
    def wave(i, a): rib = 1 + .035 * np.cos(a * 16) * (3 <= i <= 8); me = smooth(-.10, .22, np.cos(a * nb)); return rib * (1 if i < 9 or i > 12 else 1.0 + 0 * a), (me * r * (.42 if i in (11, 12) else .40 if i == 10 else 0) if not crown == 0 and 10 <= i <= 12 else 0 * a)
    F = lathe([(q * r, y * hh) for q, y in prof], m, o, d, 'tower', 'castle', wave, np.r_[np.clip(y0[:12], 0, 1) * .80, .84, .88, .92, .96, .998]); TOW[name] = (o, F, r, hh, yaw, wins, crown, bv, LT); bent()
    if crown == 0:      # the roof is a turret shell, wound up to a sharp tip
        n = 28; q = np.linspace(0, 1, n); R_ = r * 1.36 * (1 - q ** 1.12) + .004; L_ = r * 4.0; seg_ = 20
        def wind(i, a): z = (q[i] * 0 + 1); f_ = (np.log(np.clip(1 - q[i], .02, 1)) * -2.1 - a / TAU) % 1; return 1 + (.115 * np.sin(np.pi * f_) ** .7 - .06) * smooth(1, .93, q[i]), 0 * a
        lathe([(R_[i], hh * .95 + q[i] * L_) for i in range(n)], seg_, o, d, 'roof', 'castle', wind); bent()
def towerp(t, u, P, N):
    n = len(t); c, h_, e = np.zeros((n, 3)), np.zeros(n), np.zeros((n, 3)); Fs = list(TOW.values()); D = np.stack([np.linalg.norm((P - q[0]) - ((P - q[0]) @ q[1][:, 1])[:, None] * q[1][:, 1] - q[7] * sway((P - q[0]) @ q[1][:, 1], q[8])[:, None], axis=1) / q[2] + 9 * np.clip(np.abs((P - q[0]) @ q[1][:, 1] / q[3] - .5) - .85, 0, 9) for q in Fs], 1); w_ = np.argmin(D, 1)
    for k in np.unique(w_):
        z = w_ == k; o, F, r, hh, yaw, wins, crown, bv, LT = Fs[k]; q = P[z] - o; q = q - bv * sway(q @ F[:, 1], LT)[:, None]; y = q @ F[:, 1] / hh; a = np.arctan2(q @ F[:, 2], q @ F[:, 0]); ba = np.arctan2(*(V(np.sin(yaw), 0, np.cos(yaw)) @ F[:, [2, 0]])); n1 = noise3(P[z], 12., 3) - .5; rib = np.cos(a * 16); rd = np.hypot(q @ F[:, 0], q @ F[:, 2]) / r; ins = smooth(.90, 1.02, y) * smooth(1.12, .98, rd) + smooth(.80, .84, y) * smooth(.88, .80, rd)
        cc = ramp([STONE, SAND, X('#fcc49c'), BLUSH, PINK, X('#f2665f')], np.clip(.06 + .92 * np.clip(y, 0, 2) ** 1.15 + .22 * n1, 0, 1)); cc = cc * (1 - .20 * smooth(.2, -.8, rib) * smooth(.9, .8, y) + .10 * np.sin(y * hh / .034) * smooth(.88, .8, y))[:, None]; cc = weather(P[z], N[z], cc); top = smooth(.985, 1.03, y) * smooth(.95, 1.02, rd); cc = mix(cc, CREAM, top * .75); cc = mix(cc, WINE, np.exp(-((y - .885) / .020) ** 2) * smooth(.95, 1., rd) * .55); cc = mix(cc, mix(WINE, DARK, smooth(.7, .2, rd)), np.clip(ins, 0, 1) * (smooth(1.0, .86, rd))); hz = .004 * rib * smooth(.9, .8, y) * smooth(.05, .15, y) + .0015 * np.sin(y * hh / .034); em = np.zeros((z.sum(), 3))
        for y0, a0 in wins: w = r * .31; x_ = ((a - ba - a0 * TAU * .5 + np.pi) % TAU - np.pi) * r * .95; yy = (y - y0) * hh; m = (np.abs(x_) < r * 1.2) & (np.abs(yy) < r * 1.5) & (rd > .8); d = arch(x_[m], yy[m], w, w * 1.45); cc[m], hz[m], em[m] = glass(cc[m], hz[m], em[m], d, yy[m], w, w * 1.45, x_[m])
        c[z], h_[z], e[z] = cc, hz, em
    return c, h_, np.full(n, .66), e
def roofp(t, u, P, N): f_ = (np.log(np.clip(1 - t, .02, 1)) * -2.1 - u) % 1; n1 = noise3(P, 14., 3) - .5; c = ramp([X('#b03c6e'), X('#ea6280'), X('#ff8e8c'), X('#ffc0a0')], np.clip(.14 + .75 * f_ + .6 * n1, 0, 1)); fl = noise3(np.c_[P[:, 0] * 30, P[:, 1] * 5, P[:, 2] * 30], 1., 2); c = c * (1 - .28 * smooth(.52, .66, fl))[:, None]; c = mix(c, SAND, smooth(.085, .03, np.abs(f_ - .74)) * .62); c = mix(c, X('#4d1c2a'), smooth(.11, .0, np.minimum(f_, 1 - f_)) * .85); c = mix(c, LIGHT, smooth(.90, .99, t) * .7); return c, .003 * np.sin(np.pi * f_), np.full(len(t), .42), c * .02
K.pal('tower', ['#d9b382']); K.pals['tower']['fn'] = towerp; K.pal('roof', ['#ff7f77']); K.pals['roof']['fn'] = roofp
for i, (a0, r, hh, cr) in enumerate(STREET): p = skinpt(a0, .80, .97)[0]; rad = core(np.array([a0]))[1][0]; d = unit(UP + V(rad[0], 0, rad[2]) * .13 + V(0, 0, -.10)); tower(f't{i}', p, d, r, hh, cr, np.arctan2(rad[0], rad[2]) * .6 + .4, ((.62, .0), (.36, .42), (.70, -.40)) if r > .10 else ((.55, .0), (.50, .5)), (.24, .17, .20, .15, .26, .16, .22, .16, .20, .15, .2)[i], i * 2.3 + .6)
p = skinpt(.10, 2.35, .92)[0]; tower('g', p, unit(V(-.06, 1, -.06)), .150, .62, 1, .1, lean=.16, turn=2.6)                         # the lower gate tower on the other side of the arch
kp = core(np.array([TH]))[0][0]; tower('keep', kp - AX * .20, unit(lerp(AX, UP, .62)), .150, .84, 0, .5, ((.66, .0), (.40, .30), (.40, -.35), (.66, .75)), lean=.17, turn=.4)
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
        q = (P - o) @ M_ / sc; x, y, z = q.T; n = len(t); w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 18., 3) - .5; c = ramp([X('#8a2a62'), X('#cc4570'), X('#ef6480'), X('#ff8a84'), X('#ffb092'), BLUSH], np.clip(.10 + .80 * y / 1.15 + .30 * w1, 0, 1)); c = c * (1 + .18 * w2)[:, None]
        # rows of pearl knobs that follow the round of the gate
        r = np.hypot(z * 1.12, np.maximum(y - .42, 0) + np.minimum(y - .42, 0) * .62); fc = smooth(.35, .62, np.abs(N @ M_[:, 0])); a = np.arctan2(z * 1.12, y - .42); ri = np.round((r - .10) / .075); dr = (r - .10 - ri * .075); na_ = np.maximum(np.round(TAU * (.10 + ri * .075) / .066), 5); da = ((a / TAU * na_ + .5 * (ri % 2)) % 1 - .5) / na_ * TAU * np.maximum(r, .05); kn = smooth(.0215, .0125, np.hypot(dr, da)) * fc * (ri >= 1) * smooth(-.0, .10, y) * smooth(1.02, .85, y); gr = np.exp(-((np.abs(dr) - .0375) / .008) ** 2) * fc * smooth(.05, .15, y) * smooth(.95, .75, y) * (ri >= 0)
        c = mix(c, WINE, gr * .40); c = mix(c, mix(SAND, CREAM, .55), kn * .92); h_ = .010 * kn - .003 * gr + .002 * w2; tip = smooth(.96, 1.10, y); c = mix(c, X('#3b1a24'), tip * .85); em = np.zeros((n, 3)); wm = (fc > .6) & (np.hypot(z * 1.12, y - .42) < .20)
        if k is GATE and wm.any(): dw = arch(z[wm] * 1.12, y[wm] - .425, .074, .082); c[wm], h_[wm], em[wm] = glass(c[wm], h_[wm], em[wm], dw, y[wm] - .425, .074, .082, z[wm] * 1.12)
        pg = smooth(.050, .034, np.min([np.sqrt((y - a_) ** 2 + (z - b_ - .02) ** 2 + x * x) for a_, b_ in PEG], 0)) * (k is GATE or k is NIP); c = mix(c, CREAM, pg); c = mix(c, GREEN * V(.8, .9, .9), np.exp(-((y - .035) / .045) ** 2) * .55); return c, h_ * sc, np.full(n, .42) - .06 * tip, em
    return fn
def fingp(k):
    M_, o, sc = k
    def fn(t, u, P, N): q = (P - o) @ M_ / sc; x, y, z = q.T; w1, w2 = noise3(P, 5., 3) - .5, noise3(P + 3, 18., 3) - .5; c = ramp([X('#d9546a'), X('#f47a78'), X('#ffa088'), BLUSH], np.clip(.10 + .85 * y / .55 + .3 * w1, 0, 1)) * (1 + .18 * w2)[:, None]; l_ = np.linspace(.10, .40, 5); kn = np.max([smooth(.0215, .0125, np.hypot(y - a_, z - (.110 - 1.1 * (a_ - .2) ** 2 * 4 * .25))) for a_ in l_], 0) * smooth(.35, .62, np.abs(N @ M_[:, 0])); c = mix(c, mix(SAND, CREAM, .6), kn * .9); tip = smooth(.42, .54, y - z * .3); c = mix(c, X('#3b1a24'), tip * .85); pg = smooth(.048, .032, np.min([np.sqrt((y - a_) ** 2 + (z - b_ + .02) ** 2 + x * x) for a_, b_ in PEG2], 0)); c = mix(c, CREAM, pg); return c, (.010 * kn + .002 * w2) * sc, np.full(len(t), .42), c * 0
    return fn
def shell_arm(P, R, bones, tag):
    """The arm that carries a claw: three short, strong segments, each built in its own plane."""
    for i in range(len(P) - 1):
        d = P[i + 1] - P[i]; l = np.linalg.norm(d); r0, r1 = R[i], R[i + 1]
        def bd(c): c.slab('o', V(0, .0, 0), V(0, l * .35, 0), r0 * .76, r0 * 1.10, V(1, 0, 0), .86, .02); c.slab('o', V(0, l * .35, 0), V(0, l * .84, 0), r0 * 1.10, r1 * 1.02, V(1, 0, 0), .86, .03); c.slab('o', V(0, l * .84, 0), V(0, l * .97, 0), r1 * 1.02, r1 * 1.20, V(1, 0, 0), .90, .02); [c.cap('o', V(0, l * f, r0 * .75), V(0, l * f + .03, r0 * 1.55), r0 * .24, .005, .012) for f in (.45, .72)]
        solid(bd, (r0 * 1.7, l * 1.25, r0 * 1.9), .010 if r0 > .08 else .007, 1150, FR(d, V(-.2, .9, .4) if abs(unit(d) @ UP) < .9 else V(0, 0, 1)), P[i], 1., 'arm', bones[i], l * 1.4)
def armp(t, u, P, N): w1, w2 = noise3(P, 6., 3) - .5, noise3(P + 3, 18., 3) - .5; c = ramp([X('#d64f78'), X('#f7707f'), X('#ff8f86'), X('#ffb596')], np.clip(.1 + 1.0 * t + .7 * w1 - .2 * N[:, 1], 0, 1)) * (1 + .2 * w2)[:, None]; c = mix(c, GREEN * V(.8, .9, .9), smooth(.09, .015, t) * .5); c = mix(c, BLUSH, smooth(.655, .675, t) * smooth(.735, .715, t) * .85); c = mix(c, BLUSH, smooth(.1, -.7, N[:, 1]) * .55); gn = cracks(P, .036, 6, .6); kn = smooth(.55, .85, gn[2]) * smooth(.0, .6, N[:, 1]) * smooth(.45, .7, gn[1]); c = mix(c, SAND, kn * .55); return c, .004 * kn + .002 * w2, np.full(len(t), .42), c * 0
K.pal('arm', ['#d9463f']); K.pals['arm']['fn'] = armp
# the gate: on the far side, raised upright like a shield
# claws hang from the front of the chest
GP = [V(-.270, .950, .760), V(-.640, .830, 1.020), V(-.900, .560, 1.230), V(-.985, .600, 1.390)]; Gd = unit(V(-.10, .97, .20)); Gn = V(.52, -.05, .85); GM = FR(Gd, np.cross(Gn, Gd)); GM = GM if GM[:, 0] @ Gn > 0 else GM * V(-1, 1, 1); GM[:, 2] = -unit(np.cross(Gn - Gd * (Gn @ Gd), Gd)) if 0 else GM[:, 2]; GS = 1.02
HG = V(0, .640, .170); OP = rot(12, 0, 0)
B('gateA', 'chest', GP[0]); B('gateB', 'gateA', GP[1]); B('gateC', 'gateB', GP[2]); B('gateD', 'gateC', GP[3]); GATE = (GM, GP[3], GS, HG); FO = GP[3] + GM @ HG * GS; FM = GM @ OP; B('gateE', 'gateD', FO)
K.pal('gate', ['#ff7f77']); K.pal('gatef', ['#ff7f77'])
shell_arm(GP, [.105, .125, .128, .100], ['gateA', 'gateB', 'gateC'], 'g'); solid(palm, (.30, 1.30, .62), .0105, 6200, GM, GP[3], GS, 'gate', 'gateD', 1.18); solid(finger, (.20, .66, .34), .0095, 3400, FM, FO, GS, 'gatef', 'gateE', .56)
# the small claw, for polishing
NP_ = [V(.250, .930, .800), V(.500, .800, 1.060), V(.470, .690, 1.290), V(.380, .690, 1.400)]; Nd = unit(V(-.50, .42, .62)); Nn = V(.62, .55, .30); NM = FR(Nd, np.cross(Nn, Nd)); NM = NM if NM[:, 0] @ Nn > 0 else NM * V(-1, 1, 1); NS_ = .44; NIP = (NM, NP_[3], NS_, HG); NO = NP_[3] + NM @ HG * NS_; NF = NM @ rot(10, 0, 0)
B('nipA', 'chest', NP_[0]); B('nipB', 'nipA', NP_[1]); B('nipC', 'nipB', NP_[2]); B('nipD', 'nipC', NP_[3]); B('nipE', 'nipD', NO); K.pal('nip', ['#ff7f77']); K.pal('nipf', ['#ff7f77'])
shell_arm(NP_, [.078, .078, .070, .056], ['nipA', 'nipB', 'nipC'], 'n'); solid(palm, (.30, 1.30, .62), .015, 2400, NM, NP_[3], NS_, 'nip', 'nipD', 1.18); solid(finger, (.20, .66, .34), .014, 1200, NF, NO, NS_, 'nipf', 'nipE', .56)
K.pals['gate']['fn'] = clawp(GATE); K.pals['gatef']['fn'] = fingp((FM, FO, GS)); K.pals['nip']['fn'] = clawp(NIP); K.pals['nipf']['fn'] = fingp((NF, NO, NS_))
# ------------------------------------------------ high tide: the sea stands in the gate, spills over the rim, runs up the street round the shell and vanishes over the keep
WAT = []; WS = (512, 2048); GB = 104      # one picture: a band of ripples on top, the canal below
K.pal('gatew', ['#0d4f5c']); K.pals['gatew']['fn'] = lambda t, u, P, N: (mix(X('#0b3f4c'), X('#17807e'), np.clip(.5 + .6 * (P[:, 1] - AC[1]), 0, 1)), 0 * t, 0 * t + .3, 0 * P)
def gatewater():
    nr, na = 15, 56; r = np.linspace(0, 1, nr) ** .8 * (RA - .085); a = np.arange(na) / na * TAU; Rr, Aa = [q.ravel() for q in np.meshgrid(r, a, indexing='ij')]; x, y = Rr * np.cos(Aa), Rr * np.sin(Aa); d = np.hypot(x * 1.0, y + .05) - .43; z = .030 + .013 * np.sin(d * 46) * np.exp(-np.clip(d, 0, 9) * 5) * (d > 0) + .035 * (1 - (Rr / RA) ** 2); v = ringpt(Aa, Rr, z); f = grid(nr, na); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ AN).sum() > 0 else f[:, ::-1]; part(v, f, Rr / RA, Aa / TAU, 'gatew', 'castle')
gatewater(); T0, T1, PHC, PW = .34, TH - .55, .355, .185
def street(q_t, q_x, lift):
    """A point of the canal: q_t along the shell 0..1, q_x across -1..1."""
    th_ = lerp(T0, T1, q_t); e = 1e-3; P = skinpt(th_, PHC + q_x * PW); A_, B_ = skinpt(th_ + e, PHC + q_x * PW), skinpt(th_, PHC + q_x * PW + e); n = unit3(np.cross(A_ - P, B_ - P)); n = n * np.sign(((P - core(th_)[0]) * n).sum(1, keepdims=True)); return P + n * lift[:, None], n
def canal():
    n, m = 190, 9; s = np.linspace(0, 1, n); x = np.sin(np.linspace(-1, 1, m) * np.pi / 2); S_, X_ = [q.ravel() for q in np.meshgrid(s, x, indexing='ij')]; sc = np.exp(-GR * lerp(T0, T1, S_)); lf = (.055 * (1 - np.abs(X_) ** 3.5) + .006 * np.sin(S_ * 150 + X_ * 1.5) * (1 - X_ * X_)) * sc ** .55 * smooth(0, .015, S_) - .006 * (np.abs(X_) > .99); v, nn = street(S_, X_, lf); f = grid(n, m, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; WAT.append((v, f, np.c_[.004 + .80 * S_, (GB + 8 + (X_ * .5 + .5) * (WS[0] - GB - 16)) / WS[0]]))
    # the free end: round the keep, one and a half turns, higher than its roof, thinner and thinner
    o, F, r, hh, *_z, bv, LT = TOW['keep']; p0 = street(np.array([1.]), np.zeros(1), np.array([.02]))[0][0]; q0 = p0 - o; a0 = np.arctan2(q0 @ F[:, 2], q0 @ F[:, 0]); r0 = np.hypot(q0 @ F[:, 0], q0 @ F[:, 2]); y0 = q0 @ F[:, 1]; p1 = street(np.array([.985]), np.zeros(1), np.array([.02]))[0][0] - o; sg = np.sign(np.sin(a0 - np.arctan2(p1 @ F[:, 2], p1 @ F[:, 0]))); k = 84; f_ = np.linspace(0, 1, k); a = a0 + sg * TAU * 1.70 * f_ ** .92; y = lerp(y0, LT + .20, f_ ** 1.15); R_ = np.interp(f_, [0, .25, .70, .88, 1], [r0, .285, .245, .17, .03]); C = o + (F[:, 0] * np.cos(a)[:, None] + F[:, 2] * np.sin(a)[:, None]) * R_[:, None] + F[:, 1] * y[:, None] + bv * sway(y, LT)[:, None]
    T = unit3(np.gradient(C, axis=0)); ax = o + F[:, 1] * y[:, None] + bv * sway(y, LT)[:, None]; n_ = unit3(C - ax); n_ = unit3(n_ - T * (n_ * T).sum(1, keepdims=True)); s_ = np.cross(T, n_); W_ = np.interp(f_, [0, .3, .75, 1], [PW * RT * np.exp(-GR * T1) * 1.05, .078, .055, .003]); j = 10; q = np.arange(j) / j * TAU; v = np.concatenate([C[i] + s_[i] * (np.cos(q) * W_[i])[:, None] + n_[i] * (np.sin(q) * W_[i] * .30)[:, None] for i in range(k)]); f = grid(k, j); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - C[f[:, 0] // j])).sum() > 0 else f[:, ::-1]; WAT.append((v, f, np.c_[.804 + .19 * np.repeat(f_, j), (GB + 8 + np.tile(np.cos(q) * .5 + .5, k) * (WS[0] - GB - 16)) / WS[0]])); return C, T, W_
CC, CT, CW_ = canal()
def waterimage():
    H_, W_ = WS; C, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    q, t = np.meshgrid(np.arange(96) / 95, np.arange(W_) / (W_ - 1), indexing='ij'); q, t = q.ravel(), t.ravel(); d = np.abs(q - .5) * 2; al = smooth(1., .0, d) ** 1.5 * np.clip(.62 + 1.1 * (noise3(np.c_[np.sin(t * TAU) * 2.2, np.cos(t * TAU) * 2.2, t * 0], 1., 3) - .5), .1, .9); C[:96], AL[:96], EM[:96] = X('#c8fbe4'), al.reshape(96, W_), np.repeat(al[:, None], 3, 1).reshape(96, W_, 3) * GREEN * .5
    k = H_ - GB; q, t = np.meshgrid(np.clip((np.arange(k) - 8) / (k - 16), 0, 1), np.arange(W_) / (W_ - 1), indexing='ij'); q, t = q.ravel(), t.ravel(); L_ = 7.; free = t > .802; tf = np.clip((t - .804) / .19, 0, 1) * free; v = 1 - 2 * np.abs(q - .5); st_ = noise3(np.c_[t * L_ * 2.2, q * 5 + .6 * np.sin(t * 40), t * 0], 1., 3) - .5; c = ramp([X('#d6ffec'), X('#7cecc8'), X('#35c3a6'), X('#1d9c98')], np.clip(.10 + 1.0 * v + .5 * st_, 0, 1)); fl = smooth(.78, .97, np.abs(((q * 4 + st_ * .9 + .12 * np.sin(t * 90)) % 1) - .5) * 2); c = mix(c, X('#e2fff2'), fl * .55); fo = np.maximum(smooth(.17, .11, v + .10 * st_), smooth(.62, .70, noise3(np.c_[t * L_ * 9, q * 5, t * 0 + 2], 1., 3)) * .7); c = mix(c, WHITE_, fo); al = np.maximum(.80 + .14 * fl, fo) * lerp(1., 0., smooth(.70, 1., tf)); e = c * (.26 + .18 * fl + .10 * tf)[:, None]; C[GB:], AL[GB:], EM[GB:] = c.reshape(k, W_, 3), al.reshape(k, W_), e.reshape(k, W_, 3)
    return Image.fromarray(np.dstack([im(srgb(C)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
WHITE_ = X('#f6fffa')
# the lodgers: lamp-gold fish on their way up the street, and the last drops over the keep
def fishmesh():
    s = np.array([0, .10, .30, .52, .76, 1.]); r = np.array([.03, .52, 1., .88, .42, .12]) * .20; m = 7; a = np.arange(m) / m * TAU; v = np.vstack([np.c_[np.sin(a) * q * .62, np.cos(a) * q * 1.18, np.full(m, .5 - u)] for u, q in zip(s, r)]); f = grid(6, m); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * v[f[:, 0]] * V(1, 1, 0)).sum() > 0 else f[:, ::-1]; n = len(v); w = np.array([(0, .05, -.44), (0, -.05, -.44), (.016, 0, -.58), (-.016, 0, -.58), (0, .23, -.86), (0, -.23, -.86), (0, .22, .16), (0, .20, -.20), (.015, .20, 0), (0, .40, -.24)]); g = np.array([(0, 2, 4), (3, 0, 4), (2, 1, 5), (1, 3, 5), (2, 3, 4), (2, 3, 5), (6, 8, 9), (8, 7, 9), (6, 7, 9)]); return np.vstack([v, w]), np.concatenate([f, g + n, g[:, ::-1] + n]), np.r_[np.repeat(s, m), np.ones(10)], np.r_[np.zeros(n), np.ones(10)]
K.pal('fish', ['#ffe7a8']); K.pals['fish']['fn'] = lambda t, u, P, N: (mix(X('#ffb45e'), LIGHT, .5 + .4 * N[:, 1]), 0 * t, 0 * t + .5, mix(X('#ff9d4e'), LIGHT, .55 - .4 * u) * .75); fv, ff, ft, fu = fishmesh(); fr = np.random.default_rng(3)
for i in range(3): B(f'fish{i}', 'castle', core(np.array([.8 + 2.1 * i]))[0][0])
B('veil0', 'castle', CC[-1]); B('perch', 'root', OFF)
for i, (qt, qx, L_) in enumerate(((.020, .35, .150), (.052, -.30, .125), (.105, .15, .135), (.150, -.25, .110), (.215, .30, .120), (.262, -.10, .105), (.335, .20, .105), (.385, -.25, .090), (.450, .15, .095), (.500, -.2, .080), (.560, .15, .080))): sc = np.exp(-GR * lerp(T0, T1, qt)) ** .3; p, n = [q[0] for q in street(np.array([qt]), np.array([qx]), np.array([  .100 * sc]))]; p2 = street(np.array([qt + .008]), np.array([qx * .8]), np.array([(.100 + .02 * np.sin(i * 2.)) * sc]))[0][0]; d = unit(p2 - p); x_ = unit(np.cross(n, d)); M3 = np.stack([x_, np.cross(d, x_), d], 1); part(fv @ M3.T * L_ * 1.60 + p, ff, ft, fu, 'fish', f'fish{min(i // 4, 2)}')
K.pal('drop', ['#c8fbe4']); K.pals['drop']['fn'] = lambda t, u, P, N: (0 * P + X('#d4fbe6'), 0 * t, 0 * t + .3, 0 * P + X('#8eebc8') * .5)
for i, (dy, sd, r) in enumerate(((.035, .03, .022), (.085, -.045, .017), (.13, .05, .013), (.18, -.01, .010))): K.ball(CC[-1] + V(sd, dy, sd * .5), r, 'drop', 'veil0', False)
K.pal('foam', ['#f6fffa']); K.pals['foam']['fn'] = lambda t, u, P, N: ((lambda n: (mix(X('#8eebc8'), WHITE_, smooth(-.12, .10, n + .25 * N[:, 1])), .006 * n, 0 * t + .5, mix(GREEN, WHITE_, .6) * .42 + 0 * P))(noise3(P, 34., 3) - .5))
def crown(name): o, F, r, hh, *_z, bv, LT = TOW[name]; y = hh * .955; return o + F[:, 1] * y + bv * sway(y, LT), r
JET = []
for a_, b_, up_ in (('g', 't1', .92), ('t1', 't3', .78), ('t3', 't5', .66), ('t5', 't7', .54), ('t7', 't9', .42)):
    (p0, r0), (p1, r1) = crown(a_), crown(b_); n, m = 40, 10; t = np.linspace(0, 1, n); dy = abs(p1[1] - p0[1]); A_ = up_ + dy * .35; C = lerp(p0, p1, t[:, None]) + np.outer(4 * A_ * t * (1 - t), UP); T = unit3(np.gradient(C, axis=0)); x = unit(np.cross(UP, p1 - p0)); u_ = unit3(np.cross(T, x)); q = np.arange(m + 1) / m * TAU; w = np.interp(t, [0, .10, .55, .88, 1], [.62, .46, .52, .58, .74]) * lerp(r0, r1, t) * (1 + .10 * np.sin(t * 26. + r0 * 90)); v = (C[:, None] + x * (np.cos(q)[None] * w[:, None])[..., None] + u_[:, None] * (np.sin(q)[None] * w[:, None] * .62)[..., None]).reshape(-1, 3); f = grid(n, m + 1, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - C[f[:, 0] // (m + 1)])).sum() > 0 else f[:, ::-1]
    WAT.append((v, f, np.c_[.06 + .30 * np.repeat(t, m + 1) + .06 * len(JET), (GB + 8 + (np.tile(np.cos(q) * .5 + .5, n) * .86 + .07) * (WS[0] - GB - 16)) / WS[0]])); JET.append(C)
    for k, d in ((11, .13), (18, .16), (24, .12), (31, .14)): K.ball(C[k] + unit(u_[k] * (1 if k % 2 else .4) + x * (.8 if k % 3 else -.8)) * d, .011 + .006 * (k % 4 == 1), 'drop', 'castle', False)
for name in ('g', 't1', 't3', 't5', 't7', 't9'): p0, r0 = crown(name); K.ball(p0, r0 * .92, 'foam', 'castle', False, (1, .42, 1), TOW[name][1])
for q in LEG.values():
    if q[-1][1] < .25:
        for sx in ():      # rings on the floor are drawn by the game (effects)
            for r_ in (.15, .29): m = 40; a = np.linspace(0, TAU, m); rr = np.array([r_ - .045, r_, r_ + .045]); v = np.stack([sx * q[-1][0] + np.outer(np.sin(a), rr), np.full((m, 3), .010 + OFF[1]), q[-1][2] + np.outer(np.cos(a), rr)], -1).reshape(-1, 3); f = grid(m, 3, False); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); WAT.append((v, f if g[:, 1].sum() > 0 else f[:, ::-1], np.c_[np.repeat(np.linspace(0, 1, m), 3), (np.tile([0, .5, 1.], m) * 90 + 3) / WS[0]], 'perch'))
WG0 = kit.write_glb
def write(path, bones, parts, **k):
    names = [q[0] for q in bones]; WV, WF, WU, WB, n = [], [], [], [], 0
    for v, f, uv, *bo in WAT: WV.append(v - OFF); WF.append(f + n); WU.append(uv); WB.append(np.full(len(v), names.index(bo[0] if bo else 'castle'))); n += len(v)
    WV, WF = np.vstack(WV), np.concatenate(WF); w = np.zeros((n, len(bones)), np.float32); w[np.arange(n), np.concatenate(WB)] = 1; col, em = waterimage(); WG0(path, bones, parts + [dict(name='water', v=WV, n=normals(WV, WF), uv=np.vstack(WU), f=WF, w=w, color=col, emit=em, rough=.20, double=False)], **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit.write_glb = write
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
    global rg; rg = np.random.default_rng(seed); p = skinpt(a0, p0, .97)[0]; c0, rad, s = core(np.array([a0])); d = unit(unit(p - c0[0]) + UP * .8); F = FR(d, rad[0]); c = Body(); c.bone('o', None, [0, 0, 0]); OF = V(1.2, 0, 0); grow(c, OF, V(0, 1, 0), L_, r, 0, V(.7, 0, .7), 0.); A = c.arrays(); v, f = polygonise(A, V(0, -.1, -.6), V(1.9, L_ * 3.6, .6), .0085); k = v[:, 0] > 0; ix = np.cumsum(k) - 1; f = ix[f[k[f].all(1)]]; v = v[k]; v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(1900, len(f) - 4), agg=3); v = v.astype(float); g = grads(A, v); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (fn * g[f].mean(1)).sum() > 0 else f[:, ::-1]; f = f if np.linalg.det(F) > 0 else f[:, ::-1]; part((v - OF) @ F.T + p, f, v[:, 1] / v[:, 1].max(), 0 * v[:, 0], 'stag', 'castle')
K.pal('stag', ['#ff7f77']); K.pals['stag']['fn'] = lambda t, u, P, N: ((lambda n, po: (ramp([X('#8f2d44'), RED, PINK, BLUSH, CREAM], np.clip(t * 1.05 + .25 * n, 0, 1)) * (1 - .22 * smooth(.45, .15, po))[:, None], .002 * n, 0 * t + .6, 0 * P))(noise3(P, 22., 3) - .5, cracks(P, .020, 4, .6)[0]))
bush(2.25, -.05, .170, .036, 3); bush(3.95, -.10, .150, .032, 8)
K.pal('comb', ['#f4788a']); K.pals['comb']['fn'] = combp; K.pal('frill', ['#fff3df']); K.pals['frill']['fn'] = frillp; combs()
# ------------------------------------------------ the crab's own colours: coral red above, pale below, cream knobs, sea green at every joint
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; w1, w2, w3 = noise3(P, 4., 3) - .5, noise3(P + 5, 14., 3) - .5, noise3(P + 9, 40., 2) - .5; d, j = LK.query(A); on = smooth(1.55, 1.25, d / LC[j, 5]) * smooth(.36, .44, x + .15 * smooth(.9, .6, y)); f, sg = LC[j, 3], LC[j, 4]
    c = ramp([X('#b23a6c'), X('#e2587a'), X('#ff7f86'), X('#ff9f8c'), X('#ffc49a')], np.clip(.62 - .36 * N[:, 1] + .8 * w1, 0, 1)); c = mix(c, BLUSH, smooth(-.15, -.75, N[:, 1]) * .8); eyr = smooth(1.36, 1.42, y) * smooth(.51, .47, x) * smooth(.84, .90, z)
    # the shield: a groove across the back, a pale rim, pearl knobs in two arcs
    sh = (1 - on) * (1 - eyr); gv = np.exp(-((z - (.640 + .9 * x * x)) / .016) ** 2) * smooth(1.05, 1.15, y) * sh; c = mix(c, WINE * .8, gv * .85); rel = -.010 * gv; gn = cracks(P, .040, 6, .55); kn = smooth(.52, .86, gn[2]) * smooth(.42, .60, gn[1]) * smooth(-.05, .5, N[:, 1]) * (1 - smooth(1.17, 1.23, y) * smooth(.32, .27, x) * smooth(.78, .84, z)) * smooth(.93, .85, z); c = mix(c, mix(SAND, CREAM, .5), kn * .80 * sh * (1 - gv)); rel += .0060 * kn * sh; gb = smooth(.66, .40, z) * sh * smooth(.60, .80, y); c = mix(c, ramp([X('#ff9f8c'), X('#bfeec4'), X('#62e0b8'), X('#1fae9c')], np.clip(smooth(.66, .20, z) + .30 * w1, 0, 1)), gb * (1 - .6 * kn))
    # legs: dark hinge, body, pale cuff; the toe ends dark and hard
    L4 = np.where(sg > 0, (sg - 1 + f) / 4., 0.); lc = ramp([X('#d64f78'), X('#f7707f'), PINK, X('#ffb088'), X('#c9f0c0'), X('#62e0b8'), X('#1fae9c')], np.clip(.04 + .96 * L4 + .16 * w1 - .06 * N[:, 1], 0, 1)); cuff = smooth(.90, .96, f) * (sg < 3.5); lc = mix(lc, CREAM, cuff * .75); jn = smooth(.10, .02, f) * (sg > .5); lc = mix(lc, mix(GREEN, LIGHT, .25), jn * .70); st_ = smooth(.55, .8, np.sin(f * 9.5 + 1.2 * w1)) * (sg == 1) + smooth(.5, .8, np.sin(f * 8 + .5)) * (sg == 3); lc = mix(lc, X('#8f2a35'), st_ * .0); k2 = smooth(.55, .86, gn[2]) * smooth(.5, .68, gn[1]) * (sg < 3.5) * smooth(-.4, .2, N[:, 1]); lc = mix(lc, CREAM, k2 * .55); lc = mix(lc, BLUSH, smooth(-.1, -.8, N[:, 1]) * .55 * (sg < 3.5)); c = mix(c, lc, on); rel += (.0035 * k2 + .004 * cuff) * on
    # stalks: ringed, the lids dark so that the eye is the brightest thing in the face
    e = np.linalg.norm(A - EC, axis=1); sc = ramp([X('#ef6a58'), PINK, BLUSH], np.clip((y - 1.30) / .22, 0, 1)); sc = mix(sc, RED, smooth(.4, .7, np.sin(y * 150)) * .45); sc = mix(sc, X('#ea6484'), smooth(.220, .176, e)); sc = mix(sc, X('#c9486f'), smooth(.02, -.10, (A - EC) @ Ed) * smooth(.23, .176, e) * .45); c = mix(c, sc, eyr)
    c = c * (1 + .14 * w2 + .10 * w3)[:, None]; mo = np.exp(-((x / .15) ** 2 + ((y - .93) / .15) ** 2)) * smooth(.90, 1.0, z); c = mix(c, X('#d64f78'), mo * .35); K.em_ = mix(GREEN, LIGHT, .2) * (on * smooth(.66, .98, L4) * .42 + .26 * gb * (1 - on))[:, None] + LIGHT * (.16 * jn * on)[:, None]; K.rel = rel + .0012 * w3; K.ro = .10 * w2 - .10 * eyr; return np.ones(n), c, 0.
def iris(x, y, shape, **k):
    """A sea green eye made of many small windows, a wide dark pupil, a rim of candle light."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = -.02, -.03, .66; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx)
    I = ramp([X('#d8ffe8'), X('#86e6c4'), X('#3fae8f'), X('#1c6a5e'), X('#0b2f33')], np.clip(r, 0, 1).ravel() ** 1.2).reshape(*n, 3); s_ = .058; row = np.round(dy / (s_ * .866)); ox = (row % 2) * .5; col = np.round(dx / s_ - ox); hx = np.hypot(dx - (col + ox) * s_, dy - row * s_ * .866) / s_; I = I * (1.10 - .45 * smooth(.38, .56, hx) * smooth(.3, .6, r))[..., None]; I = mix(I, X('#f4ffd8'), smooth(.05, -.50, dy) * smooth(1., .5, r) * .45); I = mix(I, X('#ffd98a'), np.exp(-((r - .90) / .05) ** 2) * .75); W = mix(np.broadcast_to(X('#4b1a26'), I.shape), X('#1c0a12'), smooth(1., 1.6, r)); c = mix(W, I, smooth(1.03, .96, r))
    pd = np.where(dy > .04, np.hypot(dx, dy - .04) - .275, np.maximum(np.abs(dx) - .275, -(dy - .04) - .34)); pm = smooth(.016, -.016, pd); c = mix(c, X('#06161c'), pm); lg = np.exp(-((dx / .11) ** 2 + ((dy + .13) / .15) ** 2)) * pm; sh = smooth(-.34, -.02, d) * smooth(-.10, .25, y); c = c * (1 - .55 * sh)[..., None]; e = c * (smooth(1.0, .5, r) * (1 - pm) * (1 - .75 * sh))[..., None] * .45; c = mix(c, LIGHT, np.clip(lg * 1.3, 0, 1)); e = mix(e, LIGHT, np.clip(lg * 1.1, 0, 1))
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X('#1a0810'), c.shape), c, inn); e = e * inn[..., None]; return alive(np.dstack([c, smooth(.012, -.012, d - .06)]), e, x, y, iris=(ix, iy, ir), calm=1, top=float(shape[np.abs(shape[:, 0]) < .45, 1].max()), edge=.05)
hero.eye_paint = iris
K.coat('#d9463f', '#d9463f', '#ffb8a6', 'slick', .05, relief=.15, tone=.0, bellyw=.5, rough=.42, marks=[coat])
K.pose = dict(root=[0, 0, 0], chest=[-.02, .05, 0], head=[-.04, .16, 0], castle=[-.03, 0, -.03], l0aR=[0, -.12, 0], l1aR=[0, .16, 0], l2aR=[0, -.10, 0], l0aL=[0, -.10, 0], l1aL=[0, .14, 0], l2aL=[0, -.12, 0], eyesR=[.02, .05, .03], eyesL=[-.04, .05, .04])
b.p = [(q[0], q[1], q[2], q[3] - OFF[1], q[4], q[5], q[6] - (OFF[1] if q[0] != 1 else 0), *q[7:]) for q in b.p]; b.bones = [(n, p, a - OFF if n != 'root' else a) for n, p, a in b.bones]; K.parts = [((g[0] - OFF, *g[1:]), *r) for g, *r in K.parts]; K.hc = K.hc - OFF
from wonder import wonder
JT = KD(np.vstack(JET + [CC]) - OFF)
wonder(K, sky='sea', window=['gatew'], colors=['#0b3f4c', '#2fb39c', '#d6ffec'], flow=[lambda A, N, q, P: (smooth(.10, .05, JT.query(P)[0]) * smooth(1.9, 2.3, P[:, 1]) * .5, 0)], trace='bubbles', power=tuple(JET[1][20] - OFF), reach=.62)
K.save(res=.0085, tris=27000)
