"""VASTARYN study 2, THE HORIZON DRAGON. A proud four-legged dragon, slender and strong, pearl and deep blue, a long crest of feathers; the inside of each great wing is a view into
another land: dawn over mountains, night over a sea."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_new_kit import *
from PIL import ImageDraw
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree
OUT = sys.argv[1]; S = Scene(); C = Clay()
S.ramp('skin', ['#b9b6b2', '#46413f'], .42, .72); S.ramp('plume', ['#a7a4a1', '#55504e'], .5, .7); S.ramp('claw', ['#dedad4'], .55, .35)
hc = V(0, 7.45, 3.5); HM = rot(13, 15, -5); HS = 1.16
hw = lambda p: hc + (np.atleast_2d(np.asarray(p, float)) * HS) @ HM.T
# ------------------------------------------------------------ trunk: deep breast, a waist, round haunches
C.ell((0, 3.3, .75), (.98, 1.28, 1.42), .3, rot(-16)).ell((0, 2.85, 1.35), (.62, .78, .80), .3)
C.chain([(0, 3.85, .45), (0, 3.62, -.9), (0, 3.78, -2.15)], [.76, .60, .72], .45).chain([(0, 2.62, .35), (0, 2.98, -1.0), (0, 3.02, -2.1)], [.70, .46, .55], .35)
C.ell((0, 3.40, -2.40), (.84, .86, 1.02), .35, rot(10))
NECK = [(0, 3.45, 1.30), (0, 4.65, 2.30), (0, 5.95, 2.42), (0, 6.90, 2.62), (0, 7.36, 3.14)]
C.chain(NECK, [1.04, .72, .53, .43, .41], .38, .84, (1, 0, 0), n=60)
C.chain([(0, 3.35, 1.95), (0, 4.55, 2.62), (0, 5.85, 2.72), (0, 6.80, 2.92), (0, 7.05, 3.40)], [.34, .34, .25, .20, .15], .28)      # windpipe and throat
for s in (1, -1):
    C.chain([(.45 * s, 4.9, 2.05), (.30 * s, 5.9, 2.25), (.22 * s, 6.85, 2.75)], [.22, .17, .13], .22)      # the long neck muscle
    C.chain([(.42 * s, 6.4, 2.55), (.34 * s, 5.2, 2.55), (.20 * s, 3.9, 2.35)], [.07, .10, .14], .16)
# ------------------------------------------------------------ four legs that carry
def paw(p, yaw=0., s=1):
    R = rot(0, yaw, 0); at = lambda q: V(*p) + R @ V(*q)
    C.ell(at((0, .26, -.02)), (.31, .23, .34), .14, R)
    for i, x in enumerate((-.245, -.083, .083, .245)):
        z = .08 - .9 * x * x; C.chain([at((x * .6, .34, .0)), at((x * 1.12, .31, .34 + z)), at((x * 1.24, .14, .56 + z))], [.115, .120, .092], .045)
        v, f = tube([at((x * 1.23, .19, .57 + z)), at((x * 1.29, .185, .72 + z)), at((x * 1.31, .11, .82 + z)), at((x * 1.31, .012, .86 + z))], [.068, .056, .034, .004]); S.add('claw', v, f, .95)
def foreleg(s, P, W, E, yaw):
    Sh = V(.78 * s, 3.72, 1.10); wr = V(*W); el = V(*E)
    C.ell(Sh + V(-.02 * s, .10, -.12), (.42, .86, .54), .30, rot(-28, 0, -8 * s))      # shoulder blade and its muscle
    C.chain([Sh + V(0, -.15, .12), lerp(Sh, el, .55) + V(.05 * s, 0, .02), el], [.45, .36, .24], .24)
    C.ell(lerp(Sh, el, .72) + V(.02 * s, .04, -.22), (.23, .46, .30), .16, rot(-42))      # triceps
    C.ell(el + V(0, .02, -.14), (.15, .17, .18), .10)
    C.chain([el, lerp(el, wr, .45), wr], [.27, .235, .165], .14); C.ell(lerp(el, wr, .27) + V(.04 * s, 0, .07), (.21, .42, .24), .14, rot(24))
    C.chain([el + V(0, -.05, -.18), wr + V(0, .02, -.14)], [.09, .055], .10); C.ell(wr, (.20, .20, .20), .10)
    C.chain([wr, lerp(wr, V(*P) + V(0, .42, -.06), .55) + V(0, 0, .04), V(*P) + V(0, .34, .02)], [.175, .175, .215], .14)
    paw(P, yaw, s)
foreleg(1, (1.22, .22, 2.15), (1.13, .98, 1.78), (1.12, 2.10, .82), 8)      # this one has stepped forward
foreleg(-1, (-1.04, 0, 1.05), (-1.02, .86, .92), (-1.10, 2.14, .48), -10)
def hindleg(s, P, hock, knee, yaw):
    hip = V(.62 * s, 3.45, -2.35); k = V(*knee); h = V(*hock)
    C.ell(lerp(hip, k, .42) + V(.10 * s, 0, -.08), (.40, .92, .68), .28, rot(-40, 0, 5 * s))      # thigh
    C.chain([hip, lerp(hip, k, .6), k], [.55, .42, .25], .25); C.ell(k + V(0, 0, .02), (.19, .21, .20), .09)
    C.chain([k, lerp(k, h, .5), h], [.27, .19, .14], .14); C.ell(lerp(k, h, .25) + V(.02 * s, .02, -.13), (.19, .42, .25), .13, rot(52))      # calf
    C.chain([h + V(0, .12, -.10), lerp(k, h, .45) + V(0, .06, -.28)], [.075, .09], .12); C.ell(h + V(0, .04, -.06), (.15, .19, .18), .08)
    C.chain([h, lerp(h, V(*P) + V(0, .40, -.08), .55), V(*P) + V(0, .32, .0)], [.155, .155, .205], .13)
    paw(P, yaw, s)
hindleg(1, (1.14, 0, -2.05), (1.08, 1.12, -2.78), (1.10, 2.10, -1.42), 10)
hindleg(-1, (-1.10, 0, -1.55), (-1.06, 1.14, -2.38), (-1.06, 2.20, -1.20), -8)
TAIL = [(0, 3.52, -2.75), (0, 3.12, -4.15), (.30, 1.95, -5.45), (1.10, .90, -6.35), (2.45, .50, -6.60), (3.60, .85, -5.95), (4.10, 1.85, -5.35)]
C.chain(TAIL, [.70, .52, .38, .28, .20, .13, .055], .28, n=90)
# ------------------------------------------------------------ the head: long noble skull, soft muzzle
h = C.at(hc, HM, HS)
h.ell((0, .08, -.06), (.335, .325, .43), .14).ell((0, -.08, -.20), (.27, .29, .30), .16)
h.chain([(0, .09, .22), (0, .022, .64), (0, -.025, 1.06)], [.230, .150, .108], .16, .90)
h.chain([(0, .265, .30), (0, .165, .62), (0, .098, .98), (0, .062, 1.12)], [.092, .070, .056, .046], .09)      # bridge of the nose
for s in (1, -1):
    q = lambda *p: [(s * a, b, c) for a, b, c in p]
    h.ell((s * .215, -.135, -.03), (.17, .235, .29), .12)      # jaw muscle
    h.chain(q((.175, -.035, .52), (.285, -.035, .24), (.315, .015, -.08)), [.060, .085, .075], .09)      # cheekbone
    h.chain(q((.070, .220, .66), (.222, .248, .42), (.312, .240, .12), (.305, .262, -.18)), [.036, .056, .062, .045], .16)      # brow ridge
    h.ell((s * .066, -.040, 1.11), (.066, .066, .105), .060)      # soft wing of the nose
    h.chain(q((.030, -.135, 1.14), (.095, -.145, .93), (.170, -.165, .62), (.232, -.178, .30)), [.050, .058, .058, .052], .06)      # upper lip
    h.chain(q((.030, -.262, .99), (.095, -.285, .68), (.175, -.282, .36), (.238, -.250, .06)), [.048, .064, .085, .118], .075)      # lower jaw
h.ell((0, -.268, .90), (.068, .068, .135), .08).ell((0, -.072, 1.14), (.078, .084, .085), .07)
# the closed mouth, ending level under the eye
for s in (1, -1):
    h.chain([(0, -.215, 1.22), (s * .065, -.217, 1.13), (s * .120, -.222, .92), (s * .180, -.228, .66), (s * .232, -.242, .48), (s * .252, -.268, .39)], [.012, .014, .014, .013, .010, .003], .018, cut=True, tone=.45, n=40)
    h.ell((s * .246, -.270, .38), (.016, .016, .024), .05)
    h.chain(q((.075, -.085, .86), (.150, -.100, .60), (.215, -.100, .28)), [.050, .078, .090], .10)      # flesh of the cheek over the teeth
    # nostril: a slim comma under a soft wing
    h.chain([(s * .045, .012, 1.150), (s * .102, -.004, 1.150), (s * .118, -.050, 1.105)], [.018, .022, .014], .035)
    h.ell((s * .100, -.040, 1.178), (.016, .024, .050), .022, rot(24, 48 * s, -46 * s), cut=True, tone=.38)
EYES = []; ER = .143
for s in (1, -1):
    c = V(s * .250, .085, .41); g = unit(V(s * .60, .0, .80)); r = unit(np.cross(V(0, 1, 0), g)); u = np.cross(g, r); F = np.stack([r, u, g], 1); EYES.append((c, g, u))
    P = lambda az, el, k=1.08: c + ER * k * (np.cos(el) * np.sin(az) * r * s + np.sin(el) * u + np.cos(el) * np.cos(az) * g)      # az positive: outer corner
    h.ell(c - g * .015, (ER * 1.28, ER * 1.22, ER * 1.20), .085, F)
    h.ell(c, (ER * 1.0,) * 3, .012, cut=True, tone=.5)
    h.ell(c + g * ER * 1.02, (ER * 1.08, ER * .76, ER * 1.0), .018, F @ rot(0, 0, 17 * s), cut=True, tone=.45)
    d = np.radians; drop = 0 if s == 1 else -2
    up = [P(d(a), d(e)) for a, e in ((-62, -10), (-38, 17 + drop), (-8, 33 + drop), (24, 37 + drop), (50, 33), (72, 19))]
    lo = [P(d(a), d(e), 1.05) for a, e in ((-62, -10), (-32, -28), (2, -33), (40, -18), (72, 19))]
    h.chain(up, [.017, .025, .029, .029, .025, .014], .020, n=40); h.chain(lo, [.018, .024, .025, .023, .018], .018, n=32)
    h.chain([P(d(a), d(e), 1.32) for a, e in ((-52, 18), (-14, 56), (28, 60), (66, 36), (86, 12))], [.005, .013, .016, .013, .004], .045, n=32)      # fold of the lid
    h.chain([P(d(68), d(17), 1.12), P(d(90), d(22), 1.18) + V(0, .0, -.05)], [.016, .004], .014, cut=True, tone=.55)      # the outer corner runs out
# two long smooth horns that flow back with the crest, and soft narrow ears under them
for s in (1, -1):
    pts = hw([(s * .29, .12, -.14), (s * .46, .12, -.42), (s * .57, .10, -.72), (s * .66, .17, -1.04)])
    v, f, sh = feather(pts, .095 * HS, HM @ V(s * .7, .35, .60), .06, 1.2, .0, 50, 17); S.add('skin', v, f, sh)
    a = hw([(s * .12, .14, .06), (s * .25, .44, -.42), (s * .32, .52, -.96), (s * .37, .60, -1.50), (s * .39, .80, -1.94)])
    C2 = catmull(a, 80); rr = np.interp(np.linspace(0, 1, 80), [0, .3, .65, 1], [.105, .072, .045, .006]) * HS * (1 + .05 * np.sin(np.linspace(0, 95, 80)) * np.linspace(1, 0, 80))
    v, f = tube(C2, rr, 24, 80); S.add('claw', v, f, np.repeat(np.linspace(.55, 1., 80), 25))
C.at()
# ------------------------------------------------------------ wings: the arm in the clay, the sail as a picture
def wing(s):
    k = 1. if s == 1 else .97; q = lambda x, y, z: V(s * x * k, y * (1 if s == 1 else .99), z)
    root, el, wr, tip = q(.62, 4.30, .15), q(2.35, 5.95, -.95), q(3.85, 8.55, -.55), q(9.4, 10.15, -2.15)
    lead = [root, el, wr, q(6.5, 9.95, -1.15), tip]
    C.chain([root, lerp(root, el, .5) + V(0, .12, 0), el], [.55, .34, .24], .35); C.chain([el, lerp(el, wr, .5) + V(-.10 * s, .08, .05), wr], [.27, .24, .19], .16); C.ell(wr, (.23, .26, .23), .12)
    C.chain([wr, q(6.5, 9.95, -1.20), q(8.2, 10.3, -1.72), tip], [.19, .12, .07, .02], .10, n=40)
    att = [q(.55, 3.55, -1.75), q(3.4, 3.95, -2.35), q(6.9, 4.55, -2.35), q(9.25, 6.75, -2.45), tip]; arcs = [(att[0], att[2], att[1], 0), (att[2], att[3], None, .14), (att[3], att[4], None, .13)]
    trail = [catmull([att[0], att[1], att[2]], 90)]
    for a, b, _, bow in arcs[1:]:
        t = np.linspace(0, 1, 60)[:, None]; m = lerp(a, b, t); inward = unit(lerp(wr, root, .2) - (a + b) / 2); trail.append(m + inward * (bow * np.linalg.norm(b - a) * np.sin(np.pi * t) ** .8))
    trail = np.vstack(trail); L = catmull(lead, 400); arc = lambda P: np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    res_ = lambda P, n: (lambda a: np.stack([np.interp(np.linspace(0, a[-1], n), a, P[:, i]) for i in range(3)], 1))(arc(P))
    nu, nv = 170, 90; A, B = res_(L, nu), res_(trail, nu); t = np.linspace(0, 1, nv)[None, :, None]; G = A[:, None] * (1 - t) + B[:, None] * t
    nrm = unit(np.cross(wr - root, att[2] - root)); nrm *= np.sign(nrm[2]); u_ = np.linspace(0, 1, nu)[:, None, None]
    G = G - nrm * (.42 * np.sin(np.pi * t) * np.sin(np.pi * u_ ** .8) ** .6)
    for a, b in ((wr, att[2]), (wr, att[3])):
        mid = lerp(a, b, .5) - nrm * .80; C.chain([a, mid + V(0, .1, 0), b], [.10, .06, .02], .05, n=30)
    right = unit(np.cross(V(0, 1, 0), nrm)); up = np.cross(nrm, right); px = G.reshape(-1, 3) @ right; py = G.reshape(-1, 3) @ up; x0, x1, y0, y1 = px.min(), px.max(), py.min(), py.max()
    uvf = lambda P: np.c_[(P @ right - x0) / (x1 - x0), (y1 - P @ up) / (y1 - y0)]
    N = 1400; edge = uvf(np.vstack([G[:, 0], G[::-1, -1]])) * (N - 1); ribs = [uvf(G[:, 0]) * (N - 1)] + [uvf(catmull([wr, lerp(wr, b, .5), b], 60)) * (N - 1) for b in (att[2], att[3])]
    img = view_dawn(N, (x1 - x0) / (y1 - y0)) if s == 1 else view_night(N, (x1 - x0) / (y1 - y0))
    m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in edge], fill=255); d = distance_transform_edt(np.asarray(m) > 0) / N * max(x1 - x0, y1 - y0)
    for r in ribs[1:]:
        lm = Image.new('L', (N, N), 0); ImageDraw.Draw(lm).line([tuple(p) for p in r], fill=255, width=5); dd = gaussian_filter(np.asarray(lm, float) / 255, 6); img = img * (1 - dd * .9)[..., None] + V(.82, .86, .95) * (dd * .55)[..., None]
    mg = smooth(.36, .24, d)[..., None]; img = img * (1 - mg) + V(.17, .19, .34) * mg; li = (smooth(.24, .29, d) * smooth(.40, .35, d))[..., None]; img = img * (1 - li) + V(.93, .90, .86) * li
    S.picture(f'view{s}', img, emit=.55)
    f = grid_faces(nu, nv); P = G.reshape(-1, 3); nn = normals(P, f)
    if (nn @ nrm).sum() < 0: f = f[:, ::-1]; nn = -nn
    S.add(f'view{s}', P + nn * .006, f, uv=np.clip(uvf(P), .002, .998), n=nn)
    S.add('plume', P - nn * .012, f[:, ::-1], .82, n=-nn)
    # covert feathers: two rows that frame the leading edge
    rg = np.random.default_rng(5 + s); La = res_(L, 200)
    for i, (dx, dy, l, k_) in enumerate(((.75, -.50, 1.25, 62), (.90, -.28, 1.45, 66), (1.0, -.04, 1.25, 70))):      # three plumes at the wrist
        st = La[int(k_ * 199 / 100 * 1.0)]; d_ = unit(V(s * dx * .9, dy, -.1)); v, fc, sh = feather([st, st + d_ * l * .5 + V(0, .08, .12), st + d_ * l + V(0, -.04, -.02)], .20, nrm, .045, .18, .005, 50, 15, seed=i); S.add('plume', v, fc, sh)
    for i, (dx, dy, l) in enumerate(((1.0, .10, 2.5), (.92, -.22, 2.35), (.74, -.50, 2.0), (.52, -.72, 1.55))):      # long plumes at the wingtip
        st = La[186 - i * 9]; d_ = unit(V(s * dx, dy, -.12)); v, fc, sh = feather([st, st + d_ * l * .5 + V(0, .12, .04), st + d_ * l + V(0, -.02, -.1)], .26, nrm, .05, .15, .006, 60, 17, seed=i); S.add('plume', v, fc, sh)

def mount(x, horizon, seed, amp, freq, rough):
    p = np.c_[x * freq + seed * 3.7, x * 0 + seed, x * 0]; r = 1 - 2 * np.abs(noise(p, 1., 5) - .5); return horizon - amp * (r ** rough - .35)
def view_dawn(N, asp):
    y, x = np.mgrid[0:N, 0:N] / (N - 1); X_ = x * asp; hx = lambda c: V(*[int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]); hz = .56
    stops = [0, .18, .34, .45, .52, .60]; cols = ['#2c3f86', '#5069b4', '#b48cc0', '#f3a890', '#ffd08a', '#ffe9b0']; sky = np.stack([np.interp(y, stops, [hx(c)[j] for c in cols]) for j in range(3)], -1)
    sx, sy = .55 * asp, hz - .035; r = np.hypot(X_ - sx, y - sy); sky = lerp(sky, hx('#fff0c0'), (np.exp(-(r / .17) ** 2) * .8)[..., None]); sky = lerp(sky, hx('#fffdf0'), smooth(.052, .046, r)[..., None])
    d = np.clip(hz - y, .012, None); p = np.stack([(X_ - sx) / d * .22, 1 / d * .17, 0 * x], -1).reshape(-1, 3); cl = smooth(.52, .70, noise(p, 1.6, 5, 2.)).reshape(N, N) * smooth(.0, .10, hz - y)
    under = smooth(.50, .66, noise(p + V(0, .22, 0), 1.6, 4, 2.)).reshape(N, N); ccol = lerp(hx('#ffd2a8'), hx('#8b6fae'), (smooth(0, .5, hz - y) * 1.1 - .2 * under)[..., None].clip(0, 1)); sky = lerp(sky, ccol, (cl * .85)[..., None]); img = sky
    for k, (col, h0, amp, fr, rg_) in enumerate((('#b9a0c4', .50, .24, 1.7, 2.2), ('#8d83b4', .565, .19, 2.2, 2.0), ('#60709c', .63, .14, 2.8, 1.6), ('#3f5f7a', .71, .12, 2.3, 1.4), ('#2b4a55', .82, .13, 2.0, 1.2))):
        ridge = mount(X_.ravel(), h0, k + 1, amp, fr, rg_).reshape(N, N)
        if k >= 2: ridge = ridge + (.10 - .012 * k) * np.exp(-((X_ - sx - .1 * np.sin(k)) / (.18 + .08 * k)) ** 2)      # the valley
        m = smooth(-.0015, .0015, y - ridge)[..., None]; dep = y - ridge
        c = np.tile(hx(col), (N, N, 1))
        slope = np.gradient(ridge, axis=1) * N / asp; lit = smooth(-.3, .8, slope * np.sign(X_ - sx))
        gul = noise(np.stack([X_ * 30 + dep * 40 * np.sign(X_ - sx), y * 9, 0 * x], -1).reshape(-1, 3), 1., 3, k).reshape(N, N)
        if k < 3: c = lerp(c, hx('#ffd6c4'), (lit * smooth(.085 - .02 * k, .0, dep) * smooth(.45, .62, gul) * (1 - .28 * k))[..., None])
        c = c * (1 + .28 * (gul - .5))[..., None] * (1 + .12 * (lit - .5))[..., None]
        c = lerp(c, hx('#f2bfae') if k < 2 else hx('#c9b4cc'), (smooth(.015, .12, dep) * (.75 - .10 * k))[..., None]); img = img * (1 - m) + c * m
    z = np.clip(y - .66, .001, None) / .34; xr = sx + .02 + .22 * np.sin(z * 7.5) * z + .10 * z; w = .008 + .085 * z ** 1.7; riv = smooth(1.15, .85, np.abs(X_ - xr) / w) * smooth(.66, .70, y)
    water = lerp(hx('#ffe2ae'), hx('#6f8fd0'), smooth(.0, .9, z)[..., None]) * (1 + .25 * (noise(np.stack([X_ * 14, y * 160, 0 * x], -1).reshape(-1, 3), 1., 2).reshape(N, N) - .5))[..., None]; img = lerp(img, water, riv[..., None])
    rg = np.random.default_rng(9); pil = Image.fromarray((img.clip(0, 1) * 255).astype(np.uint8)); D = ImageDraw.Draw(pil)
    for yy_, xx_ in sorted(zip(.80 + .2 * rg.random(420), rg.random(420))):
        xx = xx_ * asp
        zz = max(.001, yy_ - .66) / .34
        if abs(xx - (sx + .02 + .22 * np.sin(zz * 7.5) * zz + .10 * zz)) < .008 + .085 * zz ** 1.7 + .02 or abs(xx - sx) < .05 + .1 * rg.random(): continue
        hh = (.02 + .055 * zz) * N; cx, cy = xx_ * N, yy_ * N
        for t in range(3): D.polygon([(cx - hh * (.30 - .06 * t), cy - hh * .28 * t), (cx + hh * (.30 - .06 * t), cy - hh * .28 * t), (cx, cy - hh * (.28 * t + .52))], fill=(22, 44, 52))
    for i in range(9):      # birds far away
        bx, by, b = (.25 + .2 * rg.random()) * N, (.30 + .1 * rg.random()) * N, N * (.006 + .006 * rg.random()); D.line([(bx - b, by - b * .3), (bx, by + b * .15), (bx + b, by - b * .3)], fill=(70, 55, 90), width=3)
    return np.asarray(pil, float) / 255
def view_night(N, asp):
    y, x = np.mgrid[0:N, 0:N] / (N - 1); X_ = x * asp; hx = lambda c: V(*[int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]); hz = .58
    img = np.stack([np.interp(y, [0, .25, .45, .58], [hx(c)[j] for c in ('#070b2a', '#122058', '#24468a', '#5b8fc0')]) for j in range(3)], -1)
    rg = np.random.default_rng(3); st = np.zeros((N, N))
    for n_, br, sg in ((2600, .55, .6), (220, 2.2, 1.0), (30, 6., 1.8)): a = np.zeros((N, N)); a[(rg.random(n_) ** 1.4 * hz * N).astype(int), rg.integers(0, N, n_)] = br * (.4 + rg.random(n_)); st += gaussian_filter(a, sg) * sg * sg * 2.2
    band = np.exp(-(((y - .16) - (X_ / asp - .5) * .5) / .11) ** 2) * noise(np.stack([X_ * 7, y * 9, 0 * x], -1).reshape(-1, 3), 1., 5).reshape(N, N)
    img = img + hx('#7a8fe0') * (band * .42)[..., None] + np.clip(st, 0, 1)[..., None] * smooth(hz, hz - .2, y)[..., None]
    mx, my = .42 * asp, .30; r = np.hypot(X_ - mx, y - my); R = .085; img = img + hx('#a8c8ff') * (np.exp(-(r / .17) ** 2) * .35)[..., None]
    mo = lerp(hx('#f6f8ff'), hx('#b9c4e8'), smooth(.46, .62, noise(np.stack([X_ * 22, y * 22, 0 * x], -1).reshape(-1, 3), 1., 4)).reshape(N, N)[..., None]); img = lerp(img, mo, smooth(R, R - .003, r)[..., None])
    d = np.clip(hz - y, .014, None); p = np.stack([(X_ - mx) / d * .2, 1 / d * .2, 0 * x], -1).reshape(-1, 3); cl = smooth(.55, .72, noise(p, 1.5, 5, 7.)).reshape(N, N) * smooth(.01, .12, hz - y) * smooth(R * .8, R * 2.4, r) ** .5
    img = lerp(img, lerp(hx('#101a46'), hx('#9fc0f0'), np.exp(-(r / .26) ** 2)[..., None]), (cl * .85)[..., None])
    dp = np.clip(y - hz, .003, None); q = np.stack([(X_ - mx) / (dp + .03) * 1.6, 1 / (dp + .03) * .9, 0 * x], -1).reshape(-1, 3); wv = noise(q * V(1, 3.2, 1), 1., 4, 1.).reshape(N, N)
    sea = lerp(hx('#4d7fb8'), hx('#061230'), smooth(0, .36, dp)[..., None]) * (1 + .8 * (wv - .5))[..., None]
    path = np.exp(-((X_ - mx) / (.035 + .45 * dp)) ** 2); glit = smooth(.52, .66, noise(q * V(5, 9, 1), 1., 2, 4.).reshape(N, N)); sea = lerp(sea, hx('#e8f2ff'), (path * (glit * .95 + .12))[..., None].clip(0, 1))
    sea = lerp(sea, hx('#8fe8ff'), (smooth(.66, .76, wv) * smooth(.05, .25, dp) * .25)[..., None])
    img = np.where((y > hz)[..., None], sea, img)
    for k, (ix, iw, ih, col, base) in enumerate(((.82, .16, .065, '#2c4a7c', hz + .004), (.14, .20, .12, '#15264c', hz + .035), (.93, .30, .20, '#0a1430', hz + .17))):
        u = (X_ - ix * asp) / iw; top = base - ih * np.clip(1 - np.abs(u) ** 1.4, 0, 1) * (.55 + 1.0 * noise(np.stack([X_ * 14, 0 * x + k, 0 * x], -1).reshape(-1, 3), 1., 4).reshape(N, N)); m = smooth(-.002, .002, y - top) * smooth(-.002, .002, base - y) * (np.abs(u) < 1); img = lerp(img, np.tile(hx(col), (N, N, 1)), m[..., None])
        refl = smooth(.0, .004, y - base) * smooth(base + ih * .8, base, y + .02 * (wv - .5)) * smooth(1, .5, np.abs(u)); img = lerp(img, np.tile(hx(col), (N, N, 1)), (refl * .6)[..., None])
        for i in range(5 + k * 3):
            wx, wy = ix * asp + rg.uniform(-.5, .5) * iw, base - rg.uniform(.004, ih * .3); g = np.exp(-(np.hypot(X_ - wx, y - wy) / .0045) ** 2); img = lerp(img, hx('#ffd088'), np.clip(g * 1.4, 0, 1)[..., None])
    return img.clip(0, 1)
for s in (1, -1): wing(s)
# ------------------------------------------------------------ mane of long feathers: from the brow back and down the neck
rg = np.random.default_rng(12)
def plume(pts, w, face, **k):
    v, f, sh = feather(pts, w, face, **k); S.add('plume', v, f, sh)
for x0, y0, z0, L_, rise, w, drop in ((0, .33, .02, 3.0, .34, .12, 1.0), (.09, .32, .0, 2.6, .24, .12, 1.15), (.19, .30, -.02, 2.9, .10, .135, 1.45), (.27, .26, -.08, 2.35, -.06, .13, 1.35), (.31, .16, -.18, 2.6, -.16, .13, 1.45), (.33, .03, -.24, 1.9, -.20, .11, 1.15), (.06, .32, -.14, 3.45, .22, .14, 1.55), (.15, .29, -.18, 3.2, .0, .13, 1.7), (.29, -.11, -.24, 1.35, -.24, .08, .9)):
    for s in ((1, -1) if x0 else (1,)):
        j = rg.uniform(.93, 1.07); a = hw((s * x0, y0, z0))[0]; b = hw((s * (x0 * 1.3 + .03), y0 + rise * .55, z0 - L_ * .32 * j))[0]; c = hw((s * (x0 * 1.55 + .08), y0 + rise - drop * .30, z0 - L_ * .68 * j))[0]; e = hw((s * (x0 * 1.7 + .14), y0 + rise - drop * .66, z0 - L_ * j))[0]
        plume([a, b, c, e], w * HS * 1.12, HM @ V(s * (.8 + x0), .75 - x0 * 1.4, .1), thick=.040, cup=.16, grooves=.006, seed=x0 * 9 + s)
NK = catmull(NECK, 200); NT = unit(np.gradient(NK, axis=0)); back = unit(np.stack([0 * NT[:, 0], NT[:, 2], -NT[:, 1]], 1)); NR = np.interp(np.linspace(0, 1, 200), np.linspace(0, 1, 5), [1.04, .72, .53, .43, .41])
for i, u in enumerate(np.linspace(.90, .06, 15)):      # down the nape to the withers, each over the next
    j = int(u * 199); p = NK[j] + back[j] * NR[j] * .80; down = -NT[j]; l = (1.55 - .7 * (1 - u)) * rg.uniform(.9, 1.1)
    for s in (0, 1, -1):
        if s and i % 2: continue
        l_s = l * (.7 if s else 1.); o = V(s * NR[j] * .42, 0, 0); d_ = unit(down * .9 + back[j] * (.42 if not s else .22) + V(s * .22, 0, 0)); a = p + o; plume([a, a + d_ * l_s * .4 + back[j] * .16, a + d_ * l_s * .75 + back[j] * .14 + V(s * .06, -.05, 0), a + d_ * l_s + back[j] * .02 + V(s * .08, -.18, 0)], .16 - .02 * abs(s), back[j] + V(s * .9, 0, 0), thick=.04, cup=.2, seed=i)
for i in range(5):      # tail: a soft fan of long feathers
    t0 = V(*TAIL[-2]) * .25 + V(*TAIL[-1]) * .75; d_ = unit(V(*TAIL[-1]) - V(*TAIL[-2])); side = unit(np.cross(d_, V(0, 0, 1))); a = (i - 2) / 2
    e = t0 + (d_ * (2.8 - .7 * abs(a)) + side * a * 1.15); plume([t0 - d_ * .15, lerp(t0, e, .45) + d_ * .2, lerp(t0, e, .8) + V(0, .02, .12 * abs(a)), e + V(-.1, -.12, .28)], .30 - .05 * abs(a), V(0, .2, 1), thick=.05, cup=.2, seed=i)
# ------------------------------------------------------------ skin: fine scales, bands of the breast, folds
def worley(P, cell, seed=1):
    q = P / cell; i = np.floor(q).astype(np.int64); d1 = np.full(len(P), 9.); d2 = np.full(len(P), 9.)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for c in (-1, 0, 1):
                j = i + np.array([a, b, c]); h_ = (j[:, 0] * 73856093) ^ (j[:, 1] * 19349663) ^ (j[:, 2] * 83492791) ^ (seed * 1234567); r = np.stack([(h_ >> k) & 1023 for k in (0, 7, 14)], 1) / 1023.
                d = np.linalg.norm(q - j - .1 - .8 * r, axis=1); new2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d); d2 = new2
    return d1, d2
NB = catmull([(0, 2.55, 1.6), (0, 3.45, 2.3), (0, 4.6, 2.85), (0, 5.85, 2.9), (0, 6.75, 3.05), (0, 7.0, 3.45)], 500); NBs = np.r_[0, np.cumsum(np.linalg.norm(np.diff(NB, axis=0), axis=1))]; KB = cKDTree(NB)
EW = [hw(c)[0] for c, g, u in EYES]; NOSE = hw((0, -.05, 1.15))[0]
def skin_disp(P, n):
    d, i = KB.query(P); s = NBs[i]; front = smooth(.30, .72, n[:, 2] - .35 * np.abs(n[:, 0])) * smooth(1.0, .6, d) * smooth(.45, .20, np.abs(P[:, 0]))
    fr = ((s - .5 * P[:, 0] ** 2) / .27) % 1.; bands = -.030 * np.exp(-((fr - .5) / .07) ** 2) + .012 * np.clip((fr - .5) % 1., 0, 1) - .006
    face = np.min([np.linalg.norm(P - e, axis=1) for e in EW], axis=0)
    hd = smooth(1.9, 1.3, np.linalg.norm(P - hc, axis=1))
    a1, a2 = worley(P, .060, 2); small = (smooth(.0, .22, a2 - a1) - .7) * .0045
    b1, b2 = worley(P, .150, 5); big = (smooth(.0, .16, b2 - b1) - .7) * .010
    sc = small * hd * smooth(.17, .34, face) * smooth(.22, .5, np.linalg.norm(P - NOSE, axis=1)) * smooth(.35, -.1, (P - hc) @ HM[:, 2] - .25) + big * (1 - hd) * smooth(.45, .9, P[:, 1]) * (.35 + .65 * smooth(-.2, .7, n[:, 1] - .3 * n[:, 2]))
    return sc * (1 - front) + bands * front * (1 - hd) + .0025 * (noise(P, 7., 3) - .5) + .012 * (noise(P, 1.6, 3, 3) - .5) * (1 - hd)
mid = hc + HM @ V(0, -.02, .30) * HS; RH = 1.42
S.solid('skin', C.mesh(.034, disp=lambda P, n: skin_disp(P, n) - .002 * smooth(RH + .12, RH, np.linalg.norm(P - mid, axis=1)), ao=.7, keep=lambda P: np.linalg.norm(P - mid, axis=1) > RH - .02))
S.solid('skin', C.mesh(.0095, lo=mid - RH - .05, hi=mid + RH + .05, blur=.7, disp=skin_disp, keep=lambda P: np.linalg.norm(P - mid, axis=1) < RH + .03, ao=.7))
# eyes
eye_picture(S, 'eye', '#a9a49e', '#45413f', '#8d8884', pupil=(.24, .44), ir=.99)
for c, g, u in EYES:
    v, f, uv = eyeball(hw(c)[0], ER * HS * .985, HM @ g, HM @ u); S.add('eye', v, f, uv=uv)
person(S, (3.0, 3.0), .58)
S.save(OUT, hc + HM @ V(0, 0, -.3), H=3.3, hc=mid + HM @ V(0, .02, .05))
