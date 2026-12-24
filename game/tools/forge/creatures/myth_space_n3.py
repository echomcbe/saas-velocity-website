"""VASTARYN study 3, THE FAR WOLF. A towering wolf-lion whose mane rises and becomes the evening sky with far mountains in it; a crown of clear crystal;
quiet shards of crystal float round him, each with another place."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_new_kit import *
OUT = sys.argv[1]; S = Scene()
class Head(Clay):
    """the muzzle of a wolf: longer ahead of the eyes"""
    warp = False
    def w(s, P):
        P = np.atleast_2d(np.asarray(P, float))
        if s.warp: P = P.copy(); m = P[:, 2] > .42; P[m, 2] = .42 + (P[m, 2] - .42) * 1.22
        return Clay.w(s, P)
C = Head(); rg = np.random.default_rng(8)
S.ramp('fur', ['#b9b6b2', '#2e2a2a'], .45, .82); S.ramp('claw', ['#4a4644'], .6, .35); S.ramp('crystal', ['#e4f4ff'], .85, .06, emit=.06)
hc = V(0, 6.45, 3.10); HM = rot(6, 19, -4); HS = 1.78
hw = lambda p: hc + (np.atleast_2d(np.asarray(p, float)) * HS) @ HM.T
def hair(pts, w, face, mat='fur', shade=1., **k):
    v, f, sh = lock(pts, w, face, **k); S.add(mat, v, f, sh * shade)
# ------------------------------------------------------------ body: deep breast, tucked loin, strong quarters
C.ell((0, 3.60, .78), (.92, 1.34, 1.30), .3, rot(-14)).ell((0, 3.15, 1.35), (.66, .82, .82), .3)
C.chain([(0, 4.22, .50), (0, 3.95, -.75), (0, 3.98, -1.85)], [.74, .56, .66], .45).chain([(0, 2.92, .45), (0, 3.42, -.85), (0, 3.45, -1.85)], [.62, .36, .48], .35)
C.ell((0, 3.70, -2.02), (.78, .80, .92), .35, rot(12))
NECK = [(0, 3.90, 1.30), (0, 4.95, 2.00), (0, 5.75, 2.40), (0, 6.25, 2.72)]
C.chain(NECK, [1.10, 1.00, .80, .62], .38, .90, n=40); C.chain([(0, 3.5, 1.9), (0, 4.8, 2.55), (0, 6.0, 2.95)], [.52, .46, .28], .35)
def paw(p, yaw, s):
    R = rot(0, yaw, 0); at = lambda q: V(*p) + R @ V(*q)
    C.ell(at((0, .30, -.02)), (.37, .27, .39), .14, R)
    for x in (-.27, -.092, .092, .27):
        z = .09 - .8 * x * x; C.chain([at((x * .62, .40, .02)), at((x * 1.10, .36, .37 + z)), at((x * 1.18, .17, .58 + z))], [.135, .142, .118], .045)
        v, f = tube([at((x * 1.18, .17, .64 + z)), at((x * 1.22, .17, .78 + z)), at((x * 1.23, .09, .87 + z)), at((x * 1.23, .012, .89 + z))], [.062, .050, .030, .004]); S.add('claw', v, f, .9)
def foreleg(s, P, W, E, yaw):
    Sh = V(.72 * s, 4.05, 1.08); wr = V(*W); el = V(*E)
    C.ell(Sh + V(0, .02, -.12), (.42, .92, .58), .32, rot(-24, 0, -7 * s))
    C.chain([Sh + V(0, -.2, .1), lerp(Sh, el, .55), el], [.50, .40, .28], .26); C.ell(lerp(Sh, el, .72) + V(.02 * s, .05, -.22), (.26, .50, .34), .18, rot(-40)); C.ell(el + V(0, .02, -.16), (.17, .19, .20), .12)
    C.chain([el, lerp(el, wr, .45), wr], [.31, .27, .20], .16); C.ell(lerp(el, wr, .25) + V(.04 * s, 0, .05), (.25, .48, .28), .16, rot(14))
    C.chain([el + V(0, -.1, -.2), wr + V(0, .02, -.17)], [.09, .06], .12); C.ell(wr, (.23, .22, .23), .12)
    C.chain([wr, lerp(wr, V(*P) + V(0, .46, -.04), .6), V(*P) + V(0, .36, .02)], [.20, .21, .26], .16); paw(P, yaw, s)
foreleg(1, (1.02, 0, 2.05), (.98, .98, 1.75), (1.02, 2.28, .95), 9)
foreleg(-1, (-.98, 0, 1.15), (-.95, .98, .98), (-1.00, 2.30, .55), -11)
def hindleg(s, P, hock, knee, yaw):
    hip = V(.56 * s, 3.70, -2.02); k = V(*knee); h = V(*hock)
    C.ell(lerp(hip, k, .42) + V(.10 * s, 0, -.08), (.43, .98, .74), .30, rot(-38, 0, 5 * s))
    C.chain([hip, lerp(hip, k, .6), k], [.58, .46, .29], .27); C.chain([k, lerp(k, h, .5), h], [.30, .22, .17], .15); C.ell(lerp(k, h, .25) + V(.02 * s, .02, -.15), (.22, .46, .28), .14, rot(52))
    C.chain([h + V(0, .12, -.12), lerp(k, h, .45) + V(0, .06, -.30)], [.085, .11], .13); C.ell(h + V(0, .03, -.06), (.17, .21, .20), .09)
    C.chain([h, lerp(h, V(*P) + V(0, .44, -.06), .55), V(*P) + V(0, .34, 0)], [.18, .18, .24], .15); paw(P, yaw, s)
hindleg(1, (1.02, 0, -1.90), (.98, 1.20, -2.62), (.98, 2.35, -1.28), 10)
hindleg(-1, (-.98, 0, -1.40), (-.96, 1.22, -2.18), (-.96, 2.42, -1.02), -8)
# ------------------------------------------------------------ the tail: full, low, curling up at the end
TAIL = [(0, 3.95, -2.60), (0, 3.45, -3.55), (.20, 2.45, -4.25), (.65, 1.75, -4.90), (1.25, 1.70, -5.55), (1.75, 2.35, -5.95)]
C.chain(TAIL, [.34, .42, .48, .46, .32, .08], .22, n=60)
# ------------------------------------------------------------ the head: a wolf's skull as broad as a lion's
C.warp = True; h = C.at(hc, HM, HS)
h.ell((0, .07, -.10), (.385, .345, .40), .14).ell((0, -.10, -.22), (.33, .32, .32), .18)
h.chain([(0, .02, .18), (0, -.050, .52), (0, -.058, .82)], [.255, .195, .160], .15, .92)
h.chain([(0, .225, .30), (0, .125, .56), (0, .070, .86)], [.110, .092, .074], .09)
for s in (1, -1):
    q = lambda *p: [(s * a, b, c) for a, b, c in p]
    h.ell((s * .235, -.095, .02), (.19, .23, .31), .13)
    h.chain(q((.16, -.05, .50), (.31, -.04, .22), (.37, .02, -.10)), [.060, .092, .085], .10)
    h.chain(q((.055, .195, .50), (.185, .232, .39), (.310, .200, .18), (.345, .170, -.08)), [.040, .070, .066, .040], .08)
    h.ell((s * .095, -.128, .78), (.128, .112, .165), .055)      # whisker pad
    h.chain(q((.040, -.155, .90), (.140, -.170, .68), (.190, -.180, .45), (.255, -.180, .22)), [.052, .060, .055, .050], .06)
    h.chain(q((.030, -.258, .76), (.090, -.280, .56), (.165, -.278, .28), (.235, -.235, .0)), [.050, .068, .090, .125], .07)
h.ell((0, -.285, .70), (.105, .085, .130), .08)
for s in (1, -1):
    h.chain([(0, -.195, .965), (s * .075, -.200, .905), (s * .135, -.208, .72), (s * .175, -.215, .52), (s * .222, -.214, .36), (s * .255, -.188, .24)], [.008, .012, .014, .014, .011, .003], .016, cut=True, tone=.75, n=40)
# nose leather with real nostrils and the groove below
h.ell((0, .016, .940), (.092, .068, .060), .025, tone=.82)
for s in (1, -1):
    h.ell((s * .048, .004, .955), (.050, .048, .048), .028, tone=.82)
    h.ell((s * .070, .012, 1.020), (.024, .034, .040), .012, rot(0, 30 * s, -35 * s), cut=True, tone=1.)
    h.chain([(s * .082, .000, 1.000), (s * .120, -.022, .945)], [.016, .005], .012, cut=True, tone=1.)
h.chain([(0, -.045, 1.022), (0, -.110, 1.000), (0, -.190, .985)], [.005, .007, .005], .012, cut=True, tone=.25)
for s in (1, -1):
    for row in range(3):
        for k in range(4): h.ell((s * (.070 + .022 * k), -.095 - .030 * row, .945 - .030 * k - .004 * row), (.008, .008, .012), .006, cut=True, tone=.45)
EYES = []; ER = .110
for s in (1, -1):
    c = V(s * .182, .082, .405); g = unit(V(s * .44, .0, .90)); r = unit(np.cross(V(0, 1, 0), g)); u = np.cross(g, r); F = np.stack([r, u, g], 1); EYES.append((c, g, u))
    d = np.radians; P = lambda az, el, k=1.08: c + ER * k * (np.cos(el) * np.sin(az) * r * s + np.sin(el) * u + np.cos(el) * np.cos(az) * g)
    h.ell(c - g * .012, (ER * 1.30, ER * 1.24, ER * 1.20), .075, F)
    h.ell(c, (ER,) * 3, .010, cut=True, tone=.8)
    h.ell(c + g * ER, (ER * 1.12, ER * .80, ER), .014, F @ rot(0, 0, 17 * s), cut=True, tone=.7)
    up = [P(d(a), d(e)) for a, e in ((-62, -13), (-38, 21), (-8, 38), (24, 42), (50, 36), (72, 18))]
    lo = [P(d(a), d(e), 1.05) for a, e in ((-62, -13), (-32, -33), (2, -37), (40, -23), (72, 18))]
    h.chain(up, [.015, .022, .026, .026, .022, .012], .016, n=40); h.chain(lo, [.015, .020, .020, .018, .012], .015, n=32)
    h.chain([P(d(a), d(e), 1.34) for a, e in ((-50, 20), (-12, 56), (30, 62), (68, 40))], [.008, .016, .016, .006], .035, n=32)
    h.chain([P(d(-62), d(-15), 1.10), c + V(s * -.035, -.075, .075), c + V(s * -.01, -.165, .14)], [.014, .012, .004], .016, cut=True, tone=.65)      # the tear line of a wolf
    h.chain([P(d(72), d(20), 1.12), P(d(98), d(28), 1.20)], [.013, .003], .012, cut=True, tone=.75)
# ears: upright, cupped
for s in (1, -1):
    base = V(s * .270, .27, -.14); tip = V(s * (.54 if s > 0 else .57), 1.02 if s > 0 else .98, -.26); nr = unit(V(s * .45, 0, .9))
    h.chain([base, lerp(base, tip, .5) + V(s * .02, 0, -.02), tip], [.205, .140, .012], .09, .42, nr, n=30)
    h.chain([lerp(base, tip, .10) + nr * .095, lerp(base, tip, .5) + nr * .085, lerp(base, tip, .84) + nr * .045], [.122, .096, .008], .025, .55, nr, cut=True, tone=.4, n=30)
C.at(); C.warp = False
for s in (1, -1):
    for i in range(3):      # hair in the ear
        a = hw((s * (.24 + .03 * i), .30 + .02 * i, -.07))[0]; b = hw((s * (.34 + .03 * i), .50 + .07 * i, -.10))[0]; c = hw((s * (.37 + .04 * i), .62 + .08 * i, -.16))[0]; hair([a, b, c], .050 * HS, HM @ V(s * .4, 0, 1), thick=.020, depth=.006, seed=i, n=24, m=13)
    # the ruff of the cheeks: fine long points in three layers, sweeping back and down
    for i in range(46):
        u = rg.random(); v_ = rg.random(); y = .14 - .48 * u; z = -.06 - .26 * v_; L = .75 + .65 * rg.random() + .3 * u; dn = -.18 + 1.0 * u
        a = hw((s * (.29 + .03 * v_), y, z))[0]; b = hw((s * (.44 + .10 * v_), y - dn * L * .22, z - L * .36))[0]; e = hw((s * (.46 + .14 * v_), y - dn * L * .80, z - L * .78))[0]
        hair([a, b, e], (.060 + .030 * rg.random()) * HS, HM @ V(s, .15, .35), thick=.045, depth=.008, strands=3, seed=i + s * 9, n=30, m=13)
    for i in range(3):      # soft points on the brow that lead back into the mane
        a = hw((s * (.07 + .09 * i), .33 - .02 * i, .10 - .06 * i))[0]; b = hw((s * (.09 + .11 * i), .52 - .03 * i, -.28))[0]; e = hw((s * (.11 + .15 * i), .62 - .07 * i, -.75))[0]; hair([a, b, e], .10 * HS, HM @ V(s * .4, 1, .2), thick=.05, seed=i, depth=.010)
# ------------------------------------------------------------ the mane that rises and becomes the evening
AZ = np.radians(52); RT = V(np.cos(AZ), 0, -np.sin(AZ))
def sky_picture(N=1600):
    u0, u1, v0, v1 = -5.2, 5.2, 3.6, 10.8
    y, x = np.mgrid[0:N, 0:N] / (N - 1); Y = v1 - y * (v1 - v0); U = u0 + x * (u1 - u0); hx = lambda c: V(*[int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    ys = [3.6, 5.1, 5.75, 6.35, 7.0, 7.7, 8.6, 9.6, 10.8]; cs = ['#aeaba8', '#b4aaae', '#d9a4a0', '#ffc690', '#ee9a9c', '#a873a6', '#584c94', '#262c6a', '#111640']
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
    img = lerp(img, hx('#aeaba8'), smooth(5.3, 4.5, Y)[..., None])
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
for x, y, z, tx, ty, tz, r in ((0, .34, .08, 0, 1.05, .02, .080), (.10, .33, .05, .19, .88, -.06, .060), (-.10, .33, .05, -.21, .92, -.07, .064), (.17, .30, .0, .33, .68, -.12, .044), (-.17, .30, .0, -.31, .65, -.13, .040), (.05, .34, .13, .07, .60, .15, .032), (-.055, .34, .13, -.09, .54, .16, .028)):
    a = hw((x, y - .06, z - .08))[0]; prism(S, 'crystal', a, hw((tx * .95, ty * .90, tz - .14))[0], r * HS * .80, twist=x * 9)
# ------------------------------------------------------------ shards that float, each with another place
def place_picture(kind, N=512):
    y, x = np.mgrid[0:N, 0:N] / (N - 1); hx = lambda c: V(*[int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]); pts = lambda a, b: np.stack([a, b, 0 * a], -1).reshape(-1, 3)
    grad = lambda ys, cs: np.stack([np.interp(y, ys, [hx(c)[j] for c in cs]) for j in range(3)], -1)
    def ridge(img, h0, amp, fr, col, k, sharp=1.5):
        r = h0 - amp * ((1 - 2 * np.abs(noise(pts(x * fr + k * 2.7, 0 * x + k), 1., 4) - .5)) ** sharp - .4).reshape(N, N); return lerp(img, hx(col), smooth(-.004, .004, y - r)[..., None])
    if kind == 0:
        img = grad([0, .5, .6], ['#5fa8dc', '#cfe6e8', '#ffe2b0']); img = lerp(img, hx('#fff6d8'), smooth(.075, .065, np.hypot(x - .68, y - .25))[..., None])
        for k, (h0, col) in enumerate(((.60, '#eeb678'), (.70, '#d88e50'), (.84, '#a85a34'))): img = ridge(img, h0, .14, 1.8, col, k + 1, 1.)
    elif kind == 1:
        img = grad([0, .45, .55, .56, 1], ['#3f7fd0', '#a9d4f0', '#e4f4f8', '#2f8fb8', '#0f3f6a']); r = .56 - .22 * np.clip(1 - ((x - .52) / .3) ** 2, 0, 1) * (.6 + noise(pts(x * 8, 0 * x), 1., 4).reshape(N, N)); img = lerp(img, hx('#2f6a44'), (smooth(-.004, .004, y - r) * smooth(.57, .56, y))[..., None])
        img = img + (smooth(.62, .75, noise(pts(x * 8, y * 40), 1., 3)).reshape(N, N) * smooth(.58, .62, y) * .35)[..., None]
    elif kind == 2:
        img = grad([0, .4], ['#bfe0ee', '#eef6e8']); img = ridge(img, .42, .25, 2.2, '#7fa88a', 3); img = ridge(img, .55, .3, 2.0, '#4a7a58', 4)
        img = lerp(img, hx('#25462f'), (smooth(.0, .02, np.abs(x - .5) - .16 - .2 * (.9 - y) - .05 * noise(pts(y * 9, x), 1., 3).reshape(N, N)) * smooth(.30, .36, y))[..., None])
        fall = smooth(.07, .03, np.abs(x - .5 - .02 * np.sin(y * 9))) * smooth(.40, .43, y); img = lerp(img, hx('#f0fbff'), (fall * (.75 + .25 * noise(pts(x * 60, y * 6), 1., 2).reshape(N, N)))[..., None]); img = lerp(img, hx('#dff4f8'), (np.exp(-(np.hypot((x - .5) / .25, (y - .92) / .1)) ** 2) * .9)[..., None])
    elif kind == 3:
        img = grad([0, .6], ['#08102e', '#22406a']); au = np.exp(-((y - .28 - .10 * np.sin(x * 7)) / .10) ** 2) * (.4 + noise(pts(x * 26, y * 2), 1., 3).reshape(N, N)); img = img + hx('#4fe8b0') * (au * .55)[..., None]
        img = ridge(img, .62, .34, 2.4, '#b9d0ee', 5, 2.); img = ridge(img, .76, .24, 2.0, '#6f8fc0', 6); img = ridge(img, .90, .10, 3.0, '#e6f0ff', 7, 1.)
    else:
        img = grad([0, .62], ['#6f9fe0', '#ffe4d0']); img = lerp(img, hx('#ffffff'), (smooth(.55, .7, noise(pts(x * 3, y * 8), 1., 5)).reshape(N, N) * smooth(.55, .3, y))[..., None])
        img = ridge(img, .66, .10, 1.6, '#8fbf6a', 8, 1.); img = ridge(img, .80, .10, 1.3, '#4f8f48', 9, 1.); d = np.hypot((x - .66) / .16, (y - .48) / .12) + 1.4 * (noise(pts(x * 18, y * 18), 1., 3).reshape(N, N) - .5); img = lerp(img, hx('#2f5a3a'), smooth(1.05, .9, d)[..., None]); img = lerp(img, hx('#4a3226'), (smooth(.018, .012, np.abs(x - .66)) * smooth(.52, .56, y) * smooth(.74, .72, y))[..., None])
    S.picture(f'place{kind}', img.clip(0, 1), emit=.55, rough=.3)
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
    uv = np.clip(np.r_[out * .80, [[0, 0]]] * [.68, -.55] + .5, .002, .998); place_picture(kind); S.add(f'place{kind}', face, ff, uv=uv, n=np.tile(n_, (9, 1)))
shard(0, (-3.60, 7.75, 2.40), .76, .70, 30, -9, 1); shard(1, (-.30, 5.30, -7.40), .72, .70, 40, 8, 2); shard(2, (-3.20, 5.30, 3.10), .90, .80, 22, 7, 3); shard(3, (-2.90, 2.55, 3.60), .66, .64, 24, -11, 4); shard(4, (-.20, 9.70, -6.10), .66, .62, 30, 12, 5)
for at, r in (((-2.6, 6.55, 3.3), .12), ((-.2, 7.6, -6.9), .11), ((-3.0, 3.9, 3.4), .10), ((-.6, 3.6, -7.2), .09)):
    a = V(*at); prism(S, 'crystal', a - V(.02, r * 1.6, 0), a + V(.04, r * 2.0, .02), r, twist=r * 30)
# ------------------------------------------------------------ the coat
EW = [hw(c)[0] for c, g, u in EYES]; NOSE = hw((0, -.0, .42 + .55 * 1.22))[0]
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
            if min(np.linalg.norm(p - e) for e in EW) < .34 or np.linalg.norm(p - NOSE) < .72: continue
            L = float(np.interp(q[2], [-.5, 0, .4, .8], [.34, .20, .10, .07])); fl = unit(HM @ V(0, -.15, -1) + unit(p - NOSE)); w = L * .30; lift = .15
        else:
            front = smooth(.2, .7, nn[2]) * smooth(-.3, 1.0, p[2])
            neck = smooth(4.2, 5.2, y) * smooth(.5, 1.5, p[2]); leg = smooth(2.6, 1.8, y); tail = smooth(-2.7, -3.3, p[2])
            L = .34 + .28 * front * (1 - leg) + .20 * neck + .30 * tail - .18 * leg; L *= g.uniform(.75, 1.25)
            fl = V(0, -.45, -1.0); fl = lerp(fl, V(0, -1., -.25), max(front, leg)); w = L * .15; lift = .45
            if tail > .5: fl = V(.45, -.5, -.8) if p[2] > -5.0 else V(.7, .35, -.4)
        d = unit(fl - nn * (fl @ nn))
        if not np.isfinite(d).all() or np.linalg.norm(d) < .5: continue
        a = p - nn * .02; vv, ff, ss = lock([a - d * L * .25, a + d * L * .40 + nn * (lift * (.035 * L + .02)), a + d * L + nn * (lift * .07 * L)], w, nn, thick=.024 * min(1., L * 2.5) * (.4 + lift), depth=.006 * min(1., L * 2), strands=2, seed=i % 7, n=9, m=7)
        S.add('fur', vv, ff, np.clip(.45 + .55 * ss, 0, 1) * np.clip(sh[i] * 1.1, 0, 1))
coat(BODY, .118, 1); coat(HEAD, .064, 2)
# the dark rims of a wolf's eyes
for k_, (v_, f_, n_, uv) in enumerate(S.parts[('fur', 'root')]):
    if len(v_) > 200000:
        d = np.min([np.linalg.norm(v_ - e, axis=1) for e in EW], axis=0); rim = smooth(ER * HS * 1.55, ER * HS * 1.18, d); uv = uv.copy(); uv[:, 0] = np.maximum(uv[:, 0], rim * .80 + .004); S.parts[('fur', 'root')][k_] = (v_, f_, n_, uv)
eye_picture(S, 'eye', '#f0e8d6', '#8a8276', '#3a3634', pupil=(.30, .30), ir=1.0)
for c, g, u in EYES:
    v, f, uv = eyeball(hw(c)[0], ER * HS * .985, HM @ g, HM @ u); S.add('eye', v, f, uv=uv)
person(S, (2.6, 3.0), .60)
S.save(OUT, hc + HM @ V(0, 0, -.3), H=3.3, hc=mid + HM @ V(0, .06, .0))
patch_glb(OUT, dict(crystal=dict(KHR_materials_transmission=dict(transmissionFactor=.82), KHR_materials_ior=dict(ior=1.45))))
