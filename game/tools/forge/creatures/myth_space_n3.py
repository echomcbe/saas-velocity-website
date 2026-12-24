"""VASTARYN study 3, THE FAR WOLF. A towering wolf-lion whose mane rises and becomes the evening sky with far mountains in it; a crown of clear crystal;
quiet shards of crystal float round him, each with another place."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_new_kit import *
from myth_new_land import dawn, night
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; S = Scene()
class Head(Clay):
    """the muzzle of a wolf: longer ahead of the eyes"""
    warp = False
    def w(s, P):
        P = np.atleast_2d(np.asarray(P, float))
        if s.warp: P = P.copy(); m = P[:, 2] > .42; P[m, 2] = .42 + (P[m, 2] - .42) * 1.10
        return Clay.w(s, P)
C = Head(); rg = np.random.default_rng(8)
S.ramp('fur', ['#b9b6b2', '#2e2a2a'], .45, .82); S.ramp('claw', ['#4a4644'], .6, .35); S.ramp('crystal', ['#e4f4ff'], .85, .06, emit=.06)
hc = V(0, 6.45, 3.10); HM = rot(6, 19, -4); HS = 1.78
hw = lambda p: hc + (np.atleast_2d(np.asarray(p, float)) * HS) @ HM.T
def hair(pts, w, face, mat='fur', shade=1., **k):
    v, f, sh = lock(pts, w, face, **k); S.add(mat, v, f, sh * shade)
# ------------------------------------------------------------ body: deep breast, tucked loin, strong quarters
C.ell((0, 3.45, .78), (.96, 1.52, 1.36), .3, rot(-14)).ell((0, 2.95, 1.35), (.70, .92, .86), .3)
C.chain([(0, 4.22, .50), (0, 3.95, -.75), (0, 3.98, -1.85)], [.74, .56, .66], .45).chain([(0, 2.92, .45), (0, 3.42, -.85), (0, 3.45, -1.85)], [.62, .36, .48], .35)
C.ell((0, 3.70, -2.02), (.78, .80, .92), .35, rot(12))
NECK = [(0, 3.90, 1.30), (0, 4.95, 2.00), (0, 5.75, 2.40), (0, 6.25, 2.72)]
C.chain(NECK, [1.10, 1.00, .80, .62], .38, .90, n=40); C.chain([(0, 3.5, 1.9), (0, 4.8, 2.55), (0, 6.0, 2.95)], [.52, .46, .28], .35)
def paw(p, yaw, s):
    R = rot(0, yaw, 0); at = lambda q: V(*p) + R @ V(*q) * .77
    C.ell(at((0, .30, -.02)), (.29, .21, .30), .14, R)
    for x in (-.27, -.092, .092, .27):
        z = .09 - .8 * x * x; C.chain([at((x * .62, .40, .02)), at((x * 1.10, .36, .37 + z)), at((x * 1.18, .17, .58 + z))], [.104, .110, .092], .040)
        v, f = tube([at((x * 1.18, .17, .64 + z)), at((x * 1.22, .17, .78 + z)), at((x * 1.23, .09, .87 + z)), at((x * 1.23, .012, .89 + z))], [.047, .038, .023, .003]); S.add('claw', v, f, .9)
def foreleg(s, P, W, E, yaw):
    Sh = V(.72 * s, 4.05, 1.08); wr = V(*W); el = V(*E)
    C.ell(Sh + V(0, .02, -.12), (.42, .92, .58), .32, rot(-24, 0, -7 * s))
    C.chain([Sh + V(0, -.2, .1), lerp(Sh, el, .55), el], [.54, .46, .34], .26); C.ell(lerp(Sh, el, .72) + V(.02 * s, .05, -.22), (.26, .50, .34), .18, rot(-40)); C.ell(el + V(0, .02, -.16), (.17, .19, .20), .12)
    C.chain([el, lerp(el, wr, .45), wr], [.36, .31, .25], .16); C.ell(lerp(el, wr, .25) + V(.04 * s, 0, .05), (.25, .48, .28), .16, rot(14))
    C.chain([el + V(0, -.1, -.2), wr + V(0, .02, -.17)], [.09, .06], .12); C.ell(wr, (.23, .22, .23), .12)
    C.chain([wr, lerp(wr, V(*P) + V(0, .46, -.04), .6), V(*P) + V(0, .36, .02)], [.245, .235, .245], .16); paw(P, yaw, s)
foreleg(1, (1.02, 0, 1.95), (.98, .98, 1.78), (1.02, 2.28, 1.34), 9)
foreleg(-1, (-.98, 0, 1.22), (-.95, .98, 1.08), (-1.00, 2.30, .82), -11)
def hindleg(s, P, hock, knee, yaw):
    hip = V(.56 * s, 3.70, -2.02); k = V(*knee); h = V(*hock)
    C.ell(lerp(hip, k, .42) + V(.10 * s, 0, -.08), (.43, .98, .74), .30, rot(-38, 0, 5 * s))
    C.chain([hip, lerp(hip, k, .6), k], [.58, .46, .29], .27); C.chain([k, lerp(k, h, .5), h], [.30, .22, .17], .15); C.ell(lerp(k, h, .25) + V(.02 * s, .02, -.15), (.22, .46, .28), .14, rot(52))
    C.chain([h + V(0, .12, -.12), lerp(k, h, .45) + V(0, .06, -.30)], [.085, .11], .13); C.ell(h + V(0, .03, -.06), (.17, .21, .20), .09)
    C.chain([h, lerp(h, V(*P) + V(0, .44, -.06), .55), V(*P) + V(0, .34, 0)], [.18, .18, .24], .15); paw(P, yaw, s)
hindleg(1, (1.02, 0, -1.90), (.98, 1.20, -2.32), (.98, 2.35, -1.62), 10)
hindleg(-1, (-.98, 0, -1.40), (-.96, 1.22, -1.90), (-.96, 2.42, -1.36), -8)
# ------------------------------------------------------------ the tail: full, low, curling up at the end
TAIL = [(0, 3.95, -2.60), (0, 3.45, -3.55), (.20, 2.45, -4.25), (.65, 1.75, -4.90), (1.25, 1.70, -5.55), (1.75, 2.35, -5.95)]
C.chain(TAIL, [.36, .46, .56, .52, .34, .08], .22, n=60)
# ------------------------------------------------------------ the head: a wolf's skull as broad as a lion's
C.warp = True; h = C.at(hc, HM, HS)
h.ell((0, .08, -.08), (.47, .38, .44), .14).ell((0, -.10, -.22), (.40, .35, .34), .18).ell((0, .17, .22), (.30, .17, .22), .14)
h.chain([(0, .02, .18), (0, -.050, .52), (0, -.058, .82)], [.300, .232, .192], .15, .94)
h.chain([(0, .225, .30), (0, .125, .56), (0, .070, .86)], [.110, .092, .074], .09)
for s in (1, -1):
    q = lambda *p: [(s * a, b, c) for a, b, c in p]
    h.ell((s * .300, -.095, .02), (.22, .25, .32), .14)
    h.chain(q((.18, -.06, .50), (.38, -.05, .22), (.46, .01, -.10)), [.080, .125, .110], .12)
    h.chain(q((.075, .252, .50), (.225, .268, .39), (.350, .222, .18), (.400, .180, -.08)), [.040, .070, .066, .040], .08)
    h.ell((s * .115, -.130, .76), (.150, .128, .175), .060)      # whisker pad
    h.chain(q((.040, -.155, .90), (.140, -.170, .68), (.190, -.180, .45), (.255, -.180, .22)), [.052, .060, .055, .050], .06)
    h.chain(q((.030, -.258, .76), (.090, -.280, .56), (.165, -.278, .28), (.235, -.235, .0)), [.050, .068, .090, .125], .07)
h.ell((0, -.285, .70), (.140, .105, .150), .09)
for s in (1, -1):
    h.chain([(0, -.195, .965), (s * .075, -.200, .905), (s * .135, -.208, .72), (s * .175, -.215, .52), (s * .222, -.214, .36), (s * .255, -.188, .24)], [.006, .009, .010, .010, .008, .002], .012, cut=True, tone=0., n=40)
# nose leather with real nostrils and the groove below
h.ell((0, .014, 1.000), (.112, .080, .072), .025, tone=.82)
for s in (1, -1):
    h.ell((s * .060, -.002, 1.008), (.060, .056, .058), .028, tone=.82)
    h.ell((s * .080, .008, 1.075), (.022, .032, .040), .012, rot(0, 30 * s, -35 * s), cut=True, tone=1.)
    h.chain([(s * .092, -.004, 1.060), (s * .132, -.024, 1.000)], [.016, .005], .012, cut=True, tone=1.)
h.chain([(0, -.060, 1.050), (0, -.115, 1.010), (0, -.190, .985)], [.004, .005, .004], .012, cut=True, tone=0.)
EYES = []; ER = .118
for s in (1, -1):
    c = V(s * .222, .088, .400); g = unit(V(s * .44, .0, .90)); r = unit(np.cross(V(0, 1, 0), g)); u = np.cross(g, r); F = np.stack([r, u, g], 1); EYES.append((c, g, u))
    d = np.radians; P = lambda az, el, k=1.08: c + ER * k * (np.cos(el) * np.sin(az) * r * s + np.sin(el) * u + np.cos(el) * np.cos(az) * g)
    h.ell(c - g * .012, (ER * 1.30, ER * 1.24, ER * 1.20), .075, F)
    h.ell(c, (ER,) * 3, .010, cut=True, tone=0.)
    h.ell(c + g * ER, (ER * 1.14, ER * .86, ER), .014, F @ rot(0, 0, 7 * s), cut=True, tone=0.)
    up = [P(d(a), d(e)) for a, e in ((-66, -8), (-40, 29), (-10, 45), (24, 45), (52, 35), (76, 17))]
    lo = [P(d(a), d(e), 1.05) for a, e in ((-66, -8), (-34, -31), (2, -38), (42, -24), (76, 17))]
    h.chain(up, [.012, .018, .022, .022, .018, .010], .024, n=40); h.chain(lo, [.010, .012, .012, .011, .008], .022, n=32)
    h.chain([P(d(a), d(e), 1.34) for a, e in ((-50, 20), (-12, 56), (30, 62), (68, 40))], [.008, .016, .016, .006], .035, n=32)
# ears: rounded like a lion's, pointed only a little, set wide
for s in (1, -1):
    base = V(s * .335, .28, -.14); tip = V(s * (.55 if s > 0 else .57), .76 if s > 0 else .74, -.22); nr = unit(V(s * .35, 0, .93))
    h.chain([base, lerp(base, tip, .55) + V(s * .02, 0, -.01), tip], [.185, .160, .075], .08, .46, nr, n=30)
    h.chain([lerp(base, tip, .18) + nr * .100, lerp(base, tip, .55) + nr * .095, lerp(base, tip, .84) + nr * .070], [.100, .100, .040], .025, .55, nr, cut=True, tone=0., n=30)
C.at(); C.warp = False
for s in (1, -1):
    # the ruff of the cheeks: many long soft locks sweeping back into the mane
    for i in range(120):
        u = rg.random(); v_ = rg.random(); y = .16 - .56 * u; z = -.08 - .26 * v_; L = .80 + .75 * rg.random() + .35 * u; dn = -.22 + .95 * u
        x = .50 + .06 * v_ - .14 * u * u
        a = hw((s * x, y, z))[0]; b = hw((s * (x + .24 + .10 * v_), y - dn * L * .22, z - L * .36))[0]; e = hw((s * (x + .26 + .20 * v_), y - dn * L * .80 - .08, z - L * .80))[0]
        hair([a, b, e], (.040 + .024 * rg.random()) * HS, HM @ V(s, .15, .35), thick=.026, depth=.005, strands=3, seed=i + s * 9, n=22, m=9)
# ------------------------------------------------------------ the mane that rises and becomes the evening
AZ = np.radians(52); RT = V(np.cos(AZ), 0, -np.sin(AZ))
def sky_picture(N=1600):
    u0, u1, v0, v1 = -5.2, 5.2, 3.6, 10.8
    y, x = np.mgrid[0:N, 0:N] / (N - 1); Y = v1 - y * (v1 - v0); U = u0 + x * (u1 - u0); hx = lambda c: V(*[int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    ys = [3.6, 5.1, 5.75, 6.35, 7.0, 7.7, 8.6, 9.6, 10.8]; cs = ['#dcdaea', '#d2c6e6', '#d9a4a0', '#ffc690', '#ee9a9c', '#a873a6', '#584c94', '#262c6a', '#111640']
    img = np.stack([np.interp(Y, ys, [hx(c)[j] for c in cs]) for j in range(3)], -1)
    pts = lambda a, b: np.stack([a, b, 0 * a], -1).reshape(-1, 3)
    cl = smooth(.55, .72, noise(pts(U * .55, Y * 2.6), 1., 5, 2.)).reshape(N, N) * smooth(6.6, 7.2, Y) * smooth(8.9, 8.0, Y); img = lerp(img, hx('#ffb9a2'), (cl * .6)[..., None])
    st = np.zeros((N, N)); g = np.random.default_rng(2)
    for n_, br, sg in ((3200, .7, .8), (260, 2.6, 1.3), (26, 6., 2.4)): a = np.zeros((N, N)); a[g.integers(0, N, n_), g.integers(0, N, n_)] = br * (.4 + g.random(n_)); st += gaussian_filter(a, sg) * sg * sg * 2.
    img = img + (np.clip(st, 0, 1) * smooth(7.9, 9.0, Y))[..., None]
    for k, (col, base, amp, fr) in enumerate((('#a98ab8', 7.05, 1.05, .62), ('#7a6aa2', 6.55, .85, .85), ('#514c80', 6.05, .66, 1.1), ('#6d6482', 5.45, .46, 1.4))):
        ridge = base + amp * ((1 - 2 * np.abs(noise(pts(U * fr + k * 3.3, 0 * U + k), 1., 5) - .5)) ** 1.8 - .45).reshape(N, N)
        m = smooth(.012, -.012, Y - ridge)[..., None]; dep = ridge - Y; c = np.tile(hx(col), (N, N, 1))
        if k < 2: c = lerp(c, hx('#ffd9cc'), (smooth(.30, .0, dep) * smooth(.45, .65, noise(pts(U * 9 + dep * 5, Y * 2), 1., 3, k).reshape(N, N)) * (.8 - .3 * k))[..., None])
        c = lerp(c, hx('#e8ae9e') if k < 3 else hx('#aeaaa8'), smooth(.10, .65, dep)[..., None] * (.85 if k == 3 else .65)); img = img * (1 - m) + c * m
    img = lerp(img, hx('#dcdaea'), smooth(5.3, 4.5, Y)[..., None])
    S.picture('sky', img.clip(0, 1), emit=.22, rough=.82)
    return lambda P: np.clip(np.c_[(P @ RT - u0) / (u1 - u0), (v1 - P[:, 1]) / (v1 - v0)], .002, .998)
SKY = sky_picture()
def mane(pts, w, face, **k):
    v, f, sh = lock(pts, w, face, n=54, **k); S.add('sky', v, f, uv=SKY(v))
def flow(a, rise, back, side, wave, ph):
    w = lambda t: V(wave * .35 * np.sin(t * 7 + ph), wave * np.sin(t * 6.5 + ph * .7) * t, 0)
    return [a + V(side * f, rise * r, -back * b) + w(t) for t, f, r, b in ((0, 0, 0, 0), (.2, .45, .42, .12), (.4, .80, .74, .30), (.6, .95, .88, .52), (.8, .95, .94, .76), (1, .90, 1.08, 1.0))]
core = Clay()
core.chain([(0, 6.25, 2.30), (0, 7.20, 1.30), (0, 7.85, -.05), (0, 8.20, -1.50), (0, 8.75, -2.50)], [.62, .95, .72, .34, .02], .5, .40, n=60)
core.chain([(0, 5.40, 1.65), (0, 6.15, .50), (0, 6.45, -1.00), (0, 6.60, -2.40), (0, 7.0, -3.2)], [.72, .80, .58, .26, .02], .5, .48, n=60)
core.chain([(0, 5.0, 1.2), (0, 5.10, -.20), (0, 5.00, -1.60), (0, 5.15, -2.8)], [.60, .50, .26, .02], .4, .55, n=40)
v, f, n_, tone, sh = core.mesh(.045, disp=lambda P, n: fur(P, n, np.tile(unit(V(0, .25, -1)), (len(P), 1)), .06, .05, 8.))
S.add('sky', v, f, n=n_, uv=SKY(v))
ROOT = catmull([(0, 6.95, 2.55), (0, 6.55, 2.05), (0, 5.95, 1.60), (0, 5.25, 1.10), (0, 4.75, .30), (0, 4.55, -.60)], 100)
for i in range(230):
    u = rg.random() ** 1.15; j = int(u * 99); side = rg.uniform(-1, 1); side = np.sign(side) * abs(side) ** .8
    a = ROOT[j] + V(side * (.35 + .45 * np.sin(np.pi * min(1, u * 1.2))), -abs(side) * .55 + rg.uniform(-.15, .1), rg.uniform(-.2, .2))
    rise = np.interp(u, [0, .2, .45, .7, 1], [2.3, 2.45, 1.75, 1.0, .35]) * (1 - .30 * abs(side)) * rg.uniform(.75, 1.18); back = np.interp(u, [0, .2, .45, .7, 1], [2.7, 4.2, 4.9, 4.3, 3.4]) * rg.uniform(.75, 1.12)
    mane(flow(a, rise, back, side * .42, .10 + .10 * rg.random(), a[1] * 1.6 + a[2] * .8), rg.uniform(.11, .23), V(np.sign(side) if abs(side) > .15 else .5, .3, .2), thick=.055, depth=.012, strands=3, seed=i, curl=.3 * np.sign(side), m=15)
for i in range(60):      # fine loose ends that run out of the top
    u = rg.random() * .7; a = ROOT[int(u * 99)] + V(rg.uniform(-.25, .25), .3, 0); rise = np.interp(u, [0, .2, .45, .7], [2.6, 2.75, 2.0, 1.2]) * rg.uniform(.9, 1.15)
    mane(flow(a, rise, rg.uniform(3.0, 5.2), rg.uniform(-.2, .2), .16, i), rg.uniform(.04, .08), V(1, .3, .2), thick=.025, depth=.005, strands=2, seed=i, m=9)
# ------------------------------------------------------------ crown of clear crystal, growing from the brow
for x, z, hgt, r in ((0, .26, .46, .072), (.125, .22, .33, .056), (-.125, .22, .34, .058), (.235, .13, .22, .044), (-.235, .13, .23, .046)):
    a = hw((x, .28 - .25 * x * x, z - .03))[0]; prism(S, 'crystal', a, hw((x * 1.45, .36 + hgt, z + .04))[0], r * HS, twist=x * 9)
# ------------------------------------------------------------ shards that float, each with another place
DAWN, NIGHT = dawn(900, 1.), night(900, 1.)
def place_picture(kind):
    a = NIGHT if kind in (1, 3) else DAWN; y = np.mgrid[0:900, 0:900][0] / 899
    if kind == 2: a = np.clip(a[:, ::-1] * V(.78, 1.04, .98) + V(0, .02, .03), 0, 1)      # a clear green morning
    if kind == 3: au = np.exp(-((y - .26 - .08 * np.sin(np.linspace(0, 9, 900))[None]) / .08) ** 2); a = np.clip(a + V(.15, .75, .5) * (au * .6)[..., None], 0, 1)      # northern light over the sea
    if kind == 4: a = np.clip(a ** V(.80, 1.05, 1.35), 0, 1)      # a golden evening
    S.picture(f'place{kind}', a, emit=.55, rough=.25)
def shard(kind, at, hh, ww, yaw, roll, seed):
    g = np.random.default_rng(seed); R = rot(g.uniform(-6, 6), yaw, roll); at = V(*at)
    out = np.array([(0, 1.0), (.55, .55), (.62, -.15), (.30, -.78), (-.08, -1.0), (-.58, -.45), (-.64, .30), (-.34, .74)]) + g.uniform(-.07, .07, (8, 2))
    w3 = lambda q, z: at + np.c_[q[:, 0] * ww, q[:, 1] * hh, np.full(len(q), z)] @ R.T
    v = np.vstack([w3(out * .80, .14), w3(out, 0), w3(out * .55, -.16)]); f = []
    for i in range(8):
        j = (i + 1) % 8; f += [[i, j, 8 + j], [i, 8 + j, 8 + i], [8 + i, 8 + j, 16 + j], [8 + i, 16 + j, 16 + i]]
    f += [[16, 16 + i, 16 + i + 1] for i in range(1, 7)]
    facet(S, 'crystal', v, f)
    face = w3(np.vstack([out * .80, [[0, 0]]]), .142); ff = np.array([[8, i, (i + 1) % 8] for i in range(8)])
    n_ = R @ V(0, 0, 1)
    if np.cross(face[ff[0, 1]] - face[8], face[ff[0, 2]] - face[8]) @ n_ < 0: ff = ff[:, ::-1]
    uv = np.clip(np.r_[out * .80, [[0, 0]]] * [.62, -.50] + [.50, .52], .002, .998); place_picture(kind); S.add(f'place{kind}', face, ff, uv=uv, n=np.tile(n_, (9, 1)))
shard(0, (-3.70, 7.90, 2.20), 1.00, .90, 30, -9, 1); shard(1, (-.30, 5.20, -7.60), .82, .78, 40, 8, 2); shard(2, (-3.40, 5.20, 3.00), .72, .66, 22, 7, 3); shard(3, (-3.00, 2.40, 3.60), .52, .50, 24, -11, 4); shard(4, (-.20, 9.80, -6.20), .60, .56, 30, 12, 5)
# ------------------------------------------------------------ the coat
EW = [hw(c)[0] for c, g, u in EYES]; NOSE = hw((0, -.0, .42 + .60 * 1.10))[0]
def skin(P, n):
    d = P - hc; q = d @ HM / HS; hd = smooth(1.9, 1.3, np.linalg.norm(d, axis=1))
    face = np.min([np.linalg.norm(P - e, axis=1) for e in EW], axis=0); nose = np.linalg.norm(P - NOSE, axis=1)
    hf = unit((HM @ V(0, 0, -1))[None] + unit(P - NOSE) * 1.0)
    on = smooth(.13, .24, face) * smooth(.17, .28, nose)
    paws = smooth(.35, .8, P[:, 1])
    out = fur(P, n, hf, .016, 1.) * (.0050 + .006 * smooth(.45, -.1, q[:, 2])) * on * hd
    body = fur(P, n, np.tile(unit(V(0, -.75, -1)), (len(P), 1)), .042, .016, 6.) * paws + .012 * (noise(P, 2., 3, 3) - .5)
    return out + body * (1 - hd)
mid = hc + HM @ V(0, -.02, .22) * HS; RH = 1.45
BODY = S.solid('fur', C.mesh(.033, blur=.4, disp=lambda P, n: skin(P, n) - .003 * smooth(RH + .12, RH, np.linalg.norm(P - mid, axis=1)), ao=.7, keep=lambda P: np.linalg.norm(P - mid, axis=1) > RH - .02))
HEAD = S.solid('fur', C.mesh(.0095, lo=mid - RH - .05, hi=mid + RH + .05, blur=.6, disp=skin, keep=lambda P: np.linalg.norm(P - mid, axis=1) < RH + .03, ao=.6))
def coat(mesh, spacing, seed):
    """one pointed lock for every bit of skin, lying along the way the hair grows there"""
    v, f, n, tone, sh = mesh; g = np.random.default_rng(seed); order = g.permutation(len(v)); key = np.floor(v[order] / spacing).astype(np.int64); _, first = np.unique(key, axis=0, return_index=True)
    for i in order[first]:
        p, nn = v[i], n[i]; q = (p - hc) @ HM / HS; y = p[1]
        if tone[i] > .15 or y < .30: continue
        if np.linalg.norm(q) < 1.40 and q[1] > -.62:      # the face: very short, running back from the nose
            if min(np.linalg.norm(p - e) for e in EW) < ER * HS * 1.45 or np.linalg.norm(p - NOSE) < .34: continue
            L = float(np.interp(q[2], [-.5, 0, .4, .8], [.16, .15, .10, .07])); fl = unit(HM @ V(0, -.15, -1) + unit(p - NOSE)); w = L * .26; lift = .08
        else:
            front = smooth(.2, .7, nn[2]) * smooth(-.3, 1.0, p[2])
            neck = smooth(4.2, 5.2, y) * smooth(.5, 1.5, p[2]); leg = smooth(2.6, 1.8, y); tail = smooth(-2.7, -3.3, p[2])
            L = .46 + .10 * front * (1 - leg) + .05 * neck + .42 * tail - .20 * leg; L *= g.uniform(.8, 1.2)
            fl = V(0, -.45, -1.0); fl = lerp(fl, V(0, -1., -.25), max(front, leg)); w = L * .10; lift = .12
            if tail > .5: fl = V(.45, -.5, -.8) if p[2] > -5.0 else V(.7, .35, -.4)
        d = unit(fl - nn * (fl @ nn))
        if not np.isfinite(d).all() or np.linalg.norm(d) < .5: continue
        a = p - nn * .02; vv, ff, ss = lock([a - d * L * .25, a + d * L * .40 + nn * (lift * (.035 * L + .02)), a + d * L + nn * (lift * .07 * L)], w, nn, thick=.024 * min(1., L * 2.5) * (.4 + lift), depth=.006 * min(1., L * 2), strands=2, seed=i % 7, n=9, m=5)
        S.add('fur', vv, ff, np.clip(.45 + .55 * ss, 0, 1) * np.clip(sh[i] * 1.1, 0, 1))
coat(BODY, .090, 1); coat(HEAD, .052, 2)
# the mouth: one soft closed line lying on the skin
HV = HEAD[0]; KH = cKDTree(HV); S.ramp('ink', ['#4a3458'], .75, .4)
for s_ in (1, -1):
    pts = np.array([(0, -.195, 1.0), (s_ * .082, -.202, .935), (s_ * .148, -.208, .76), (s_ * .190, -.212, .56), (s_ * .244, -.196, .38), (s_ * .296, -.130, .22)], float); m_ = pts[:, 2] > .42; pts[m_, 2] = .42 + (pts[m_, 2] - .42) * 1.10
    j_ = KH.query(hw(catmull(pts, 90)))[1]; W = HV[j_] + HEAD[2][j_] * .016; W = gaussian_filter(W, (2.0, 0), mode='nearest'); v, f = tube(W, [.012, .018, .018, .015, .002], 10, 120); S.add('ink', v, f, .9)
eye_picture(S, 'eye', '#ffc24a', '#b4561a', '#4a3040', pupil=(.30, .32), ir=1.0)
for c, g, u in EYES:
    v, f, uv = eyeball(hw(c)[0], ER * HS * .985, HM @ g, HM @ u); S.add('eye', v, f, uv=uv)
silk(S, 'fur', ['#e6e4f2', '#d8d2f2', '#b9a6e8', '#8a74cc', '#4e50ae', '#252c70', '#4a3450', '#241c30'], '#7a74b0', .62)
silk(S, 'claw', ['#3a3c78'], '#8a86bc', .3)
S.ramp('crystal', ['#eaf8ff'], .9, .05, emit=.28)
def moon(v, n, old):
    d = v - hc; near = np.linalg.norm(d, axis=1) < 2.4
    leg = smooth(3.1, .5, v[:, 1]) * smooth(5.0, 3.5, v[:, 1]); tail = smooth(-2.7, -5.0, v[:, 2]); back = smooth(.3, 1., n[:, 1]) * smooth(.6, -2.4, v[:, 2])
    t = np.clip(np.maximum.reduce([leg * .95, tail * 1.05, back * .45]) + .16 * (noise(v, 2.2, 3, 6) - .5), 0, 1); u = t * 5 / 7
    eye = np.min([np.linalg.norm(v - e, axis=1) for e in EW], axis=0); rim = smooth(ER * HS * 1.20, ER * HS * 1.08, eye)
    u = lerp(u, 6 / 7, rim); leather = near & (old > .45) & (np.linalg.norm(v - NOSE, axis=1) < .62)
    return np.where(leather, 1.0, u)
paint(S, 'fur', moon)
person(S, (2.6, 3.0), .60)
S.save(OUT, hc + HM @ V(0, 0, -.3), H=3.3, hc=mid + HM @ V(0, .06, .0))
patch_glb(OUT, dict(crystal=dict(KHR_materials_transmission=dict(transmissionFactor=.82), KHR_materials_ior=dict(ior=1.45))))
