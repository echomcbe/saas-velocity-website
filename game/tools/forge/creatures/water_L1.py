"""WATER L1. BALENORA the World Whale: an island that breathes.

ONE IDEA: a whole island lives on its back, reef and hill, lit houses, wrecks that became gardens, a waterfall off the edge; and its own small ring of rain cloud keeps the gardens green.
IMPOSSIBLE BODY: a whale that is a coast. In the white grooves of its throat the stars shine that its people see at night.
INVENTED OUTLINE: one long calm bow with a hill and a cloud ring on it, two long fins like slow oars, the tail lifted.
FACE: a tiny wise eye behind the end of an endless mouth line; the throat white and starlit.
RING: the rain cloud above the hill.
MOTIF: the long line. Big: the bow of the back. Medium: hill, fall, cloud. Small: windows, corals, kites.
DIFFERENT from the class: the largest, all calm surface with fine life on top; magic is a living island.
Power: the breath under the hill, it feeds the fall, the cloud, Tall Spout, Cathedral Gulp and One Deep Breath.
COLOUR: 60 deep azure, 15 pearl, 15 jade and coral, 10 lamplight.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#ffd890'
K = Sea('water_L1'); W = K.W; b = K.b; B = b.bone; K.lift = .6; K.shade = (.46, .58, .78); K.alive = .08
AZUR, DEEP, PEARL, CORAL, JADE, LAMP, SAND = [X(q) for q in ('#1f4f86', '#0c2446', '#eef5f7', '#ff8f7a', '#3f8a6a', '#ffc25a', '#e8d3a0')]
Y = 4.6; K.H = H = 5.; K.hc = V(0, Y - .2, 8.6); K.S, K.L = Y, 8.; K.nk = [V(0, Y, 6.)]; K.nb = V(0, Y, 5.5); K.tail = [V(0, Y, -8.)] * 2; h = K.h
B('root', None, [0, Y, 0]); B('body1', 'root', [0, Y, 1.5]); B('body0', 'body1', [0, Y, 4.8]); B('head', 'body0', [0, Y, 6.8]); B('jaw', 'head', [0, Y - .8, 6.6]); p_ = 'body1'
for i, z in enumerate((-2., -4.8, -7.2, -9.3, -11.2)): p_ = B(f'body{i+2}', p_, [0, Y + (.0, .1, .2, .3, .4)[i], z])
# ------------------------------------------------ the bow of the body: stations from the lip to the root of the flukes
SZ = [12.0, 11.3, 9.8, 7.8, 5.2, 2.2, -1., -4.2, -7.0, -9.4, -11.4]; UP = [.10, .42, .86, 1.36, 1.86, 2.10, 2.05, 1.66, 1.18, .74, .40]; DN = [.20, .72, 1.50, 2.25, 2.62, 2.46, 2.05, 1.52, 1.02, .62, .36]; WD = [.42, 1.12, 1.86, 2.36, 2.60, 2.56, 2.26, 1.72, 1.10, .60, .30]; YC = [.10, .06, .0, .0, .0, .0, .0, .06, .16, .28, .40]
gu, gd, gw, gy = [PI(SZ[::-1], a[::-1]) for a in (UP, DN, WD, YC)]
for z in np.linspace(11.9, -11.3, 66):
    bn = 'head' if z > 6.6 else 'body0' if z > 3.4 else 'body1' if z > -.4 else f'body{2 + int(np.clip(np.searchsorted([3.4, 6., 8.3, 10.3], -z), 0, 4))}'; u_, d_ = float(gu(z)), float(gd(z)); yc = Y + float(gy(z)); b.ell(bn, V(0, yc + (u_ - d_) / 2, z), V(float(gw(z)), (u_ + d_) / 2, .62), .30)
# flat rostrum with one ridge, a heavy lower lip that stands out round it, the brow over the eye
b.cap('head', (0, Y + .62, 10.9), (0, Y + 1.45, 7.6), .22, .30, .5); b.cap('head', (0, Y + 1.55, 7.2), (0, Y + 1.98, 6.0), .34, .30, .4); b.ell('head', (2.02, Y - .30, 7.35), (.42, .42, .72), .4)
MZ = np.linspace(11.85, 7.7, 18); MY = Y + np.interp(MZ, [7.7, 8.4, 10., 11.4, 11.9], [-1.00, -.44, -.02, .12, .12])
A_ = b.arrays(); MP = []
for z, y in zip(MZ, MY): r = rays(A_, V(4.5, y, z)[None], V(-1, 0, 0), 4.5, 260)[0]; MP.append(V(4.5 - r if not np.isnan(r) else .03, y, z))
MP = np.array(MP)
for i in range(17): b.cap('jaw', MP[i] + V(.02, -.20, 0), MP[i + 1] + V(.02, -.20, 0), .17, .17, .16)
for i in range(17): b.slab('head', MP[i], MP[i + 1], .10, .10, unit(np.cross(MP[i + 1] - MP[i], V(1, 0, .2))), .36, .05, -1)
# fins: long slow oars; flukes: a broad crescent; a small far back fin
def blade(bn, pts, rad, nrm, flat, k0=.3, n=16):
    C = catmull(np.array(pts, float), n); R = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad)
    for i in range(n - 1): T = unit(C[i + 1] - C[i]); u = V(*nrm); b.slab(bn if isinstance(bn, str) else bn[min(len(bn) - 1, int(i / (n - 1) * len(bn)))], C[i], C[i + 1], R[i], R[i + 1], unit(u - T * (u @ T)), flat, k0 if i == 0 else .04)
K.pair('pa', 'body0', (2.1, Y - 1.35, 4.6)); K.pair('pb', 'pa', (3.6, Y - 1.9, 3.5)); K.pair('pc', 'pb', (4.9, Y - 2.15, 2.2)); blade(['paR', 'pbR', 'pcR'], [(1.9, Y - 1.25, 4.8), (3.2, Y - 1.8, 3.9), (4.6, Y - 2.1, 2.7), (5.9, Y - 2.1, 1.0)], [.70, .78, .62, .05], (.25, 1, 0), .20)
K.pair('fl', 'body6', (.3, Y + .42, -11.5)); blade(['flR'], [(.05, Y + .42, -11.3), (1.3, Y + .46, -11.9), (2.7, Y + .56, -12.7), (3.9, Y + .78, -13.9)], [.62, .86, .62, .04], (0, 1, 0), .16); blade('body4', [(0, Y + 1.25, -6.9), (0, Y + 1.75, -7.5), (0, Y + 2.0, -8.2)], [.55, .34, .03], (1, 0, 0), .22, .2)
K.nos = []; K.nz = .6
import plans; plans.EYES['round'] = [(float(-np.cos(a) * .92), float(np.sin(a) * .80)) for a in np.arange(12) / 12 * TAU]      # a whale's eye: small, dark, round, no lids drawn
K.look('round', at=(.460, -.028, -.215), look=(.97, .05, .22), size=.054, top='#14101c', low='#4a3a40', tilt=0, lid=0, slit=0, lash='#22355c')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#5a3418', low='#d89a4a', pupil='#050a14', lash='#22355c', slit=0, iris=(.0, .0, .84), glow=.30, spark=0, edge=.03); return pupil(alive(c, e, x, y, iris=(.0, .0, .84), pupil=None, edge=.03), x, y, (.0, .0), (.40, .38))
hero._ep = hero.eye_paint; hero.eye_paint = eye
def softfold(f, a0, a1, r0, r1, k=.16): # one soft fold of skin round the eye, modelled: an arc on the skin, thick in the middle, running out at both ends. a: degrees, 90 = over the eye
    D = K.dec[-1]; a = np.radians(np.linspace(a0, a1, 26)); lc = np.stack([-np.cos(a) * f * 1.12, np.sin(a) * f * .92], 1); q = D['o'] + (D['u'] * lc[:, :1] + D['v'] * lc[:, 1:]) * D['z']; d = (K.drop(K.b.arrays(), q, D['d']) - q) @ D['d']; t = np.linspace(-1, 1, 26); L = q + D['d'] * np.polyval(np.polyfit(t, d, 3), t)[:, None]; rr = r0 + r1 * np.sin(np.pi * np.linspace(0, 1, 26)) ** .8
    for i in range(25): K.b.cap('head', L[i] - D['d'] * rr[i] * .55, L[i + 1] - D['d'] * rr[i + 1] * .55, rr[i], rr[i + 1], k)
K.fold(.060, .060, .22, k=.12); softfold(1.75, 18, 172, .02, .085); softfold(2.45, 30, 158, .02, .080, .20); softfold(1.55, 205, 330, .02, .075); K.freeze(); A0 = K.base; K.eyeout = .02
# ------------------------------------------------ the island: one ground of rock, wood and beach that lies on the back
rg = np.random.default_rng(26); IZ, IL, IW = .3, 7.6, 2.30; iw = lambda z: np.minimum(IW, .93 * gw(np.clip(z, -11, 11.9)))
def back(x, z): return Y + gy(np.clip(z, -11, 11.9)) + gu(np.clip(z, -11, 11.9)) * np.sqrt(np.clip(1 - (x / np.maximum(gw(np.clip(z, -11, 11.9)), .1)) ** 2, .02, 1))
def ground(x, z):
    e = np.hypot(x / iw(z), (z - IZ) / IL); P = np.c_[np.ravel(x) * .9, np.ravel(z) * .9, 0 * np.ravel(x)]; n = (noise3(P, 1., 4) - .5).reshape(np.shape(x)); n2 = (noise3(P + 7, 3.2, 3) - .5).reshape(np.shape(x)); m = smooth(1.02 + .22 * n, .72 + .22 * n, e); pk = 2.35 * np.exp(-((x + .10) / .95) ** 2 - ((z - 2.2) / 1.25) ** 2) + 1.05 * np.exp(-((x - .3) / .9) ** 2 - ((z + 1.5) / 1.3) ** 2) + .75 * np.exp(-(x / .7) ** 2 - ((z + 4.7) / 1.0) ** 2) + .45 * np.exp(-((x - .2) / .8) ** 2 - ((z - 5.4) / .9) ** 2); return back(x, z) - .10 + m * (.34 + .55 * n + .22 * n2 + pk * (1 + .5 * n2)), m, e
gx, gz = np.meshgrid(np.linspace(-1, 1, 36), np.linspace(-1, 1, 92)); gz_ = IZ + gz * IL * 1.05; gx, gz = gx * np.sqrt(1 - gz ** 2 * .72) * iw(gz_) * 1.06, gz_; gyy, gm, ge = ground(gx, gz); IG = np.stack([gx, gyy, gz], 2); gnx, gnz = np.gradient(gyy, axis=1) / (np.gradient(gx, axis=1) + 1e-6), np.gradient(gyy, axis=0) / np.gradient(gz, axis=0)
def groundpaint(t, q, P):
    x, y, z = P.T; hh = y - back(x, z); n1, n2, n3 = noise3(P, 1.6, 3) - .5, noise3(P + 4, 7., 3) - .5, noise3(P + 8, 26., 2) - .5; sl = (ground(x + .06, z)[0] - ground(x - .06, z)[0]) / .12; sz = (ground(x, z + .06)[0] - ground(x, z - .06)[0]) / .12; steep = smooth(1.0, 1.9, np.hypot(sl, sz) + .5 * n2); wood = ramp(['#1f5a44', '#3f8a6a', '#7ab86a', '#c8cf7a'], np.clip(.42 + .9 * n1 + .8 * n2 + .7 * n3, 0, 1)); rock = ramp(['#4a4f66', '#8a8a96', '#c9bfae'], np.clip(.5 + 1.2 * n2 + .6 * n3, 0, 1)); c = mix(wood, rock, steep * .8); beach = smooth(.34, .20, hh + .12 * n1) ; c = mix(c, mix(SAND, WHITE_, .3 * smooth(.0, .3, n2)), beach * (1 - steep * .5)); reef = smooth(.12, .02, hh + .06 * n2); c = mix(c, ramp(['#c85a78', '#ff8f7a', '#ffc8a8', '#6fd0d8'], np.clip(.5 + 1.6 * n2 + n3, 0, 1)), reef * .9); path = gauss(np.abs(x - .55 - .35 * np.sin(z * 1.1)), .045) * (1 - reef) * smooth(3.6, 3., z) * smooth(-3., -2.4, z); return mix(c, SAND, path * .8), 1, c * .04
WHITE_ = X('#ffffff'); W.sheet(IG, groundpaint, 'skin', 'island', 700, solid=True)
G_ = lambda x, z: float(ground(np.array([x]), np.array([z]))[0][0])
# corals on the rim, woods on the slopes
it = []
for k in range(84):
    a = k / 84 * TAU + rg.uniform(-.04, .04); e = rg.uniform(.90, 1.04); z = IZ + np.cos(a) * IL * e; x = np.sin(a) * float(iw(z)) * e * .98; p = V(x, max(G_(x, z), float(back(np.array(x), np.array(z)))) - .03, z); n_ = unit(V(x * .7, 1, 0))
    for j in range(3): d = unit(n_ + rg.normal(size=3) * .55); L_ = rg.uniform(.16, .40); q = np.array([p, p + d * L_ * .5, p + d * L_ + V(0, .05, 0)]); it.append(thread([q[0], q[1], q[2] - d * .03, q[2] + d * .05], [.044, .030, .042, .006], 4)); it.append(it[-1])
for part, col in enumerate((['#c23a5a', '#ff8f7a', '#ffe0c8'], ['#7a4ab0', '#d88ad8', '#ffe0f4'], ['#c8741c', '#ffc25a', '#fff0b8'])): W.blobs(*shoal([q for i, q in enumerate(it) if (i // 6) % 3 == part and i % 2 == 0]), lambda t, q, P, col=col: (ramp(col, t), 1, ramp(col, t) * .10), 'skin', 'island', 24)
tr_ = []
while len(tr_) < 150:
    x, z = rg.uniform(-1.7, 1.7), IZ + rg.uniform(-6.6, 6.4); y, m, e = [float(v[0]) for v in ground(np.array([x]), np.array([z]))]
    if m < .85 or abs(x - .55 - .35 * np.sin(z * 1.1)) < .16: continue
    r = rg.uniform(.10, .21); v, f, u = orb((0, 0, 0), 1., 5, 7); tr_.append(((v * V(1, 1.25, 1) * (1 + .16 * rg.normal(size=(len(v), 1)) * 0)) * r + V(x, y + r * .8, z), f, u))
W.blobs(*shoal(tr_), lambda t, q, P: (ramp(['#174a3c', '#3a8a5c', '#a4cc70'], np.clip(.5 + .5 * q + .5 * (noise3(np.c_[t * 9, q * 3, 0 * t], 1., 2) - .5), 0, 1)), 1, 0 * P), 'skin', 'island', 40)
# ------------------------------------------------ houses with lit windows, on the slope towards the evening; a lighthouse on the point
def box(c, s, yaw, roof=.6):
    R = rot(0, yaw, 0); w, hh, d = s; pr = [(-w, -d), (w, -d), (w, d), (-w, d), (-w, -d)]; v, u, f = [], [], []
    for i in range(4):
        o = len(v)
        for (x, z), t in ((pr[i], i / 4), (pr[i + 1], (i + 1) / 4)): v += [(x, -.15, z), (x, hh, z)]; u += [(t, 0.), (t, .5)]
        f += [[o, o + 1, o + 2], [o + 2, o + 1, o + 3]]
    o = len(v); e = 1.22; v += [(-w * e, hh, -d * e), (w * e, hh, -d * e), (w * e, hh, d * e), (-w * e, hh, d * e), (0, hh + roof * w * 1.5, -d * .6), (0, hh + roof * w * 1.5, d * .6)]; u += [(.0, .56), (.3, .56), (.6, .56), (.9, .56), (.2, 1.), (.7, 1.)]; f += [[o, o + 4, o + 1], [o + 3, o + 2, o + 5], [o, o + 3, o + 4], [o + 3, o + 5, o + 4], [o + 1, o + 4, o + 2], [o + 2, o + 4, o + 5], [o, o + 1, o + 2], [o, o + 2, o + 3]]; v = np.array(v) @ R.T + V(*c); f = np.array(f); m = v.mean(0); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = np.einsum('ij,ij->i', g, v[f].mean(1) - m) < 0; f[fl] = f[fl][:, ::-1]; v2 = v[f].reshape(-1, 3); return v2, np.arange(len(v2)).reshape(-1, 3), np.array(u)[f].reshape(-1, 2)
hs = []
for k in range(26):
    for _ in range(60):
        x, z = rg.uniform(.35, 1.75), IZ + rg.uniform(-4.2, 4.4); y, m, e = [float(v[0]) for v in ground(np.array([x]), np.array([z]))]
        if m > .8 and all(np.hypot(x - a, z - c) > .42 for a, c in hs): break
    hs.append((x, z)); s = rg.uniform(.11, .17); v, f, u = box((x, y, z), (s, s * rg.uniform(1.3, 2.1), s * rg.uniform(1., 1.5)), rg.uniform(-30, 30)); wall, roof = [('#f4ead6', '#d8604a'), ('#e8d8c0', '#3f7a94'), ('#fbf4e8', '#c8843c')][k % 3]
    def hp(t, q, P, wall=wall, roof=roof): v_ = q * .5 + .5; win = (np.abs((t * 8) % 1 - .5) < .26) * (np.abs(v_ - .31) < .085); c = np.where((v_ > .53)[:, None], X(roof) * (.75 + .5 * noise3(np.c_[t * 30, v_ * 30, 0 * t], 1., 2))[:, None], X(wall) * (.8 + .5 * v_)[:, None]); return mix(c, LAMP, win * 1.), 1, LAMP * (win * 1.5)[:, None]
    W.blobs(v, f, u, hp, 'skin', 'island', 24)
lx, lz_ = .45, 6.3; ly = G_(lx, lz_); W.tube([(lx, ly - .1, lz_), (lx, ly + .5, lz_), (lx, ly + 1.05, lz_)], [.17, .13, .10], lambda t, q, P: (np.where((np.floor(t * 5) % 2 == 0)[:, None], X('#f8f2e8'), X('#d8604a')), 1, 0 * P), 'skin', 'island', 10, 12, 20); W.blobs(*orb((lx, ly + 1.16, lz_), .12, 8, 10), lambda t, q, P: (np.tile(X('#fff0b0'), (len(t), 1)), 1, np.tile(X('#ffd070'), (len(t), 1)) * 1.6), 'skin', 'island', 12)
# two wrecks that became gardens
for x, z, yaw, tilt, s in ((1.30, -3.0, 28, 16, .85), (-1.2, 4.1, -30, -14, .7)):
    g = np.zeros((16, 9, 3)); s_ = np.linspace(-1, 1, 16); wv = (1 - np.abs(s_) ** 2.8) * .30 + .01; a = np.linspace(-1, 1, 9); g[..., 0] = wv[:, None] * a[None]; g[..., 1] = .34 * np.abs(a[None]) ** 2 + .16 * np.abs(s_[:, None]) ** 3; g[..., 2] = s_[:, None]; R = rot(0, yaw, 0) @ rot(-9, 0, tilt); o = V(x, G_(x, z) - .02, z); g2 = (g * s) @ R.T + o; wd = lambda t, q, P: (ramp(['#3a2418', '#8a5c38', '#4a3020'], np.clip(.5 + .5 * np.sin(q * 16) * .6 + .6 * (noise3(P, 9., 2) - .5), 0, 1)), 1, 0 * P); W.sheet(g2, wd, 'skin', 'island', 40, solid=True); W.sheet((g2 - V(0, .02, 0))[:, ::-1], wd, 'skin', 'island', 40, solid=True)
    W.tube([o + R @ (V(0, .02, .1) * s), o + R @ (V(0, 1.15, .02) * s)], [.035, .012], lambda t, q, P: (np.tile(X('#6a4a30'), (len(t), 1)), 1, 0 * P), 'skin', 'island', 6, 6, 10); W.blobs(*shoal([orb(o + R @ (V(rg.uniform(-.16, .16), .24 + rg.uniform(0, .10), rg.uniform(-.75, .75)) * s), rg.uniform(.07, .13), 5, 7) for _ in range(12)]), lambda t, q, P: (ramp(['#2f7a50', '#8ac46a', '#ffb0b8'], np.clip(.5 + .5 * q + .3 * np.sin(t * 40), 0, 1)), 1, 0 * P), 'skin', 'island', 20)
# ------------------------------------------------ the fall: from a pool under the peak, down the slope, over the edge, along the flank
FL = [(.42, 2.35), (.95, 2.30), (1.42, 2.30), (1.86, 2.28)]; pts = [V(x, G_(x, z) + .05, z) for x, z in FL]; pts += [V(2.46, Y + 1.50, 2.24), V(3.00, Y + .72, 2.16), V(3.34, Y - .45, 2.02), V(3.50, Y - 1.95, 1.84)]; C = catmull(np.array(pts), 44); s = np.linspace(0, 1, 44); wd_ = np.interp(s, [0, .3, .5, .75, 1], [.16, .30, .55, 1.0, 1.55]); x_ = np.linspace(-1, 1, 15); FG = C[:, None] + V(0, 0, 1) * (x_[None] * wd_[:, None])[..., None] + V(1, .2, 0) * (.05 * np.sin(x_ * 7)[None] * smooth(.4, .7, s)[:, None])[..., None]
def fallp(t, q, P): n = noise3(np.c_[P[:, 2] * 5, t * 3., 0 * t], 1., 3); th = smooth(.50, .70, noise3(np.c_[P[:, 2] * 15, t * 4., 0 * t + 3], 1., 2)); c = mix(ramp(['#2f98ac', '#62c4d0', '#c8f4f6'], np.clip(.75 * t + .9 * (n - .5), 0, 1)), WHITE_, np.clip(th * .85 + smooth(.72, .95, t), 0, 1)); d = (1 - np.abs(q)) * .5 - .34 * (n - .2) * smooth(.1, .5, t); return c, smooth(0, .10, d) * smooth(1., .62 - .4 * (n - .5), t) * lerp(.95, th * .95 + .10, smooth(.30, .75, t)), c * .16
W.sheet(FG[:, ::-1], fallp, 'skin', 'water', 260)
sp = np.random.default_rng(5); W.blobs(*shoal([orb(lerp(C[24], C[-1], u) + V(sp.normal() * .10 + .12 * u, sp.normal() * .12 - .25 * u, sp.normal() * (.30 + .55 * u)), sp.uniform(.022, .060), 4, 6) for u in sp.uniform(.15, 1.1, 90)]), lambda t, q, P: (ramp(['#a8e4ec', '#ffffff'], .5 + .5 * q), 1, 0 * P + .12), 'skin', 'spray', 20)      # it lets go of the island and ends in spray
# ------------------------------------------------ kites over the hill, each on its own thread
for k, (x, z, dx, dy, dz, col) in enumerate(((1.0, .2, .9, 2.7, -.6, ['#ff5a4a', '#ffb07a']), (.8, -1.2, 1.1, 2.0, -1.3, ['#ffc23a', '#fff0a0']), (.7, 4.0, .9, 2.0, .3, ['#f4fbff', '#6fd0d8']))):
    a = V(x, G_(x, z) + .1, z); c = a + V(dx, dy, dz); B(f'veilkite{k}', 'body1', c); R = rot(-35, 20 + 25 * k, 25 - 20 * k); D = lambda x, y: c + R @ V(x, y, 0); G = np.array([[D(q * w, y) for q in (-1, 0, 1)] for y, w in ((-.46, .01), (-.12, .20), (.12, .31), (.34, .01))]); W.sheet(G, lambda t, q, P, col=col: (ramp(col, np.clip(.5 + .8 * np.sign(q) * .5, 0, 1)), 1, X(col[0]) * np.full((len(t), 1), .25)), f'veilkite{k}', 'kite', 16); T_ = [c + R @ V(0, -.46, 0), c + V(.10, -.80, -.12), c + V(-.04, -1.05, -.30), c + V(.12, -1.30, -.46)]; W.sheet(ribbon(T_, [.05, .06, .05, .004], (1, 0, 0), 24, 3, .8), lambda t, q, P, col=col: (np.tile(X(col[1]), (len(t), 1)), 1, X(col[0]) * np.full((len(t), 1), .2)), f'veilkite{k}', 'kite', 10); W.blobs(*filament(catmull(np.array([a, (a + c) / 2 + V(-.10, -.12, 0), c]), 14), (.007, .007), 4), lambda t, q, P: (np.tile(X('#f0f4f4'), (len(t), 1)), 1, 0 * P), 'skin', 'island', 8)
# ------------------------------------------------ one heap of rain cloud above the hill, and its soft rain
RC = V(0, Y + 5.7, 1.4); B('ringcloud', 'body1', RC); cl = []; RR = rot(6, 0, -10)
for k in range(46):
    a = k * 2.39996; ro = np.sqrt((k + .5) / 46); big = lerp(1.25, .66, ro) * rg.uniform(.85, 1.15); o = RC + RR @ V(np.sin(a) * 2.6 * ro, .75 * (1 - ro ** 2), np.cos(a) * 3.2 * ro)
    for j in range(1): v, f, u = orb((0, 0, 0), 1., 8, 11); r = big * rg.uniform(.62, 1.) * (.8 if j else 1.); nn = noise3(v * 1.6 + k * 3 + j, 1.5, 3) - .5; v = v * (1 + .55 * nn)[:, None] * V(1.15, .74, 1.15) * r; v[:, 1] = np.where(v[:, 1] < 0, v[:, 1] * .55, v[:, 1]); cl.append((v + o + rg.normal(size=3) * V(.22, .16, .22), f, u))
W.blobs(*shoal(cl), lambda t, q, P: (ramp(['#5a6a94', '#93a4c4', '#dfe8f2', '#ffffff'], np.clip(.42 + .5 * q + .3 * (noise3(np.c_[np.sin(t * TAU) * 2, q * 3, np.cos(t * TAU) * 2], 1., 3) - .5), 0, 1)), 1, ramp(['#2a3458', '#5a6a8a'], .5 + .5 * q) * .25), 'ringcloud', 'cloud', 90)
a = np.linspace(-.6, 2.5, 34); s = np.linspace(0, 1, 12); RG = np.stack([np.array([RC + RR @ V(np.sin(q) * 2.45, -.25, np.cos(q) * 3.4) + V(-.25 * w, -2.1 * w, -.55 * w) for q in a]) for w in s])
def rainp(t, q, P): f1 = noise3(np.c_[q * 60 + t * 1.5, t * 2.4, 0 * t], 1., 2); f2 = noise3(np.c_[q * 24, t * 1.2, 0 * t + 6], 1., 2); return ramp(['#8aa0c4', '#d8eef8'], t), smooth(.54, .70, f1) * smooth(1., .35, t + .5 * (f2 - .5)) * smooth(0, .15, t) * smooth(1., .8, np.abs(q)) * .75, ramp(['#304060', '#90b0c8'], t) * .3
W.sheet(RG, rainp, 'ringcloud', 'water', 200)
# ------------------------------------------------ the skin: one calm azure, pale mottling, white grooves with stars
def coat(A, N, q, P, Na):
    x, y, z = A.T; w0, w1, w2, w3 = noise3(P, .35, 3) - .5, noise3(P + 3, 1.3, 3) - .5, noise3(P + 5, 5., 3) - .5, noise3(P + 9, 22., 2) - .5; zc = np.clip(z, -11.3, 11.9); yc = Y + gy(zc); up = Na[:, 1]; an = np.arctan2(x / gw(zc), (yc - y) / gd(zc))      # 0 under the throat
    lip = np.interp(z, MZ[::-1], MY[::-1]); c = mix(AZUR, DEEP, smooth(.15, .95, up + .5 * w0) * .75); mot = smooth(.54, .66, noise3(P + 2, 3.4, 4)); c = mix(c, X('#5f9ac4'), mot * .30); c = mix(c, X('#3a78b0'), smooth(.0, -.6, up) * .6)
    thr = smooth(1.36, 1.18, an + .10 * w1 + .30 * smooth(6., -1.5, z)) * smooth(-2.6, -.6, z) * (y < yc) * np.where(z > 7.7, smooth(lip - .28, lip - .50, y), 1.); g = np.abs((an * 19 / np.pi) % 1 - .5) * 2; groove = smooth(.62, .92, g) * thr; c = mix(c, mix(PEARL, X('#bcd4e6'), smooth(.3, .8, w1 + .5)), thr * .95); c = mix(c, X('#1a2f5c'), groove * .90)
    cs = cracks(np.c_[an * 2.2, z * 1.0, 0 * z], .42, 7, .1); st_ = smooth(.50, .74, cs[2]) * smooth(.45, .8, g) * thr * (cs[1] > .35); st2 = smooth(.60, .72, noise3(P + 1, 15., 2)) * groove * .5; c = mix(c, X('#fff6d8'), np.clip(st_ + st2, 0, 1)); moss = smooth(1.75, 1.05, np.hypot(x / iw(z), (z - IZ) / IL) + .5 * w1 + .5 * w2) * smooth(-.2, .45, up); c = mix(c, ramp(['#b8506e', '#ffb08a', '#6fd0d8'], np.clip(.5 + 2 * w2, 0, 1)), moss * .62)
    er = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.445, -.028, -.215)) / V(.09, .060, .095), axis=1); ew = er + .55 * w2 + .50 * w1; wr = smooth(.35, .95, np.sin(ew * 13.)) * smooth(.62, .85, er) * smooth(2.7, 1.2, er); c = mix(c, X('#5a86b4'), np.exp(-(er / 1.7) ** 4) * .45); c = c; bar = smooth(.66, .76, noise3(P + 6, 6.5, 2)) * smooth(9.4, 11.6, z) * (y < lip + .5); c = mix(c, X('#dfe6dc'), bar * .5); line = smooth(.055, .025, LT.query(A)[0]); c = mix(c, X('#071426'), line * .9); c = c * (1 + .16 * w2 + .14 * w3 + .10 * w1)[:, None]; tide = smooth(.72, .95, np.sin(z * 2.4 + 1.3 * np.cos(an * 2.) + 1.6 * w1)) * thr * smooth(.35, .75, g); c = mix(c, X('#6fd8f0'), tide * .55); return c, - .030 * groove + .006 * w3 + .008 * w2, c * .02 + X('#ffe9a8') * (np.clip(st_ + .6 * st2, 0, 1) * 2.4)[:, None] + X('#2a4aa8') * (groove * .30)[:, None] + X('#4fc8f0') * (tide * .75)[:, None]
LT = KD(catmull(MP, 300)); K.paint(coat, mouthc='#16305a', rough=.8)
K.facecam = V(.9, Y - .1, 7.7); K.pose = dict(root=[-.10, 0, -.10], body0=[.19, -.10, 0], head=[.12, -.14, .02], body2=[-.20, .06, 0], body3=[-.19, .06, 0], body4=[.08, .06, 0], body5=[.42, .05, 0], body6=[.54, .04, 0], paR=[0, -.10, -.05], paL=[0, .1, .15], pbR=[0, -.1, .10], flR=[0, 0, .16], flL=[0, 0, -.16])
W.rough = dict(island=.92, cloud=1., kite=.9); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, Y + 2.2, 2.2), reach=2.2)
from solid import solid; solid(K)
K.save(res=.052, tris=30000)
