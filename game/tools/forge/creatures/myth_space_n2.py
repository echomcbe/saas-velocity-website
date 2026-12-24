"""VASTARYN study 2, THE HORIZON DRAGON. A proud four-legged dragon, slender and strong, pearl and deep blue, a long crest of soft feathers; the skin of each great wing opens into
another land: dawn over mountains, night over a sea."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_new_kit import *
from myth_new_land import dawn, night
from PIL import ImageDraw
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; S = Scene()
S.ramp('skin', ['#b9b6b2', '#46413f'], .42, .66); S.ramp('plume', ['#aaa7a4', '#55504e'], .45, .7); S.ramp('claw', ['#dedad4'], .55, .35)
class Head(Clay):
    """points ahead of the eye are drawn closer: a shorter muzzle"""
    warp = False
    def w(s, P):
        P = np.atleast_2d(np.asarray(P, float))
        if s.warp: P = P.copy(); m = P[:, 2] > .42; P[m, 2] = .42 + (P[m, 2] - .42) * .72
        return Clay.w(s, P)
C = Head()
hc = V(0, 7.10, 3.35); HM = rot(11, 15, -5); HS = 1.20
def hw(p):
    p = np.atleast_2d(np.asarray(p, float)).copy(); return hc + (p * HS) @ HM.T
# ------------------------------------------------------------ trunk: deep breast, a waist, round haunches, muscle over it
C.ell((0, 3.3, .75), (.96, 1.28, 1.42), .3, rot(-16)).ell((0, 2.85, 1.35), (.62, .78, .80), .3)
C.chain([(0, 3.88, .45), (0, 3.62, -.9), (0, 3.80, -2.15)], [.78, .58, .72], .4).chain([(0, 2.62, .35), (0, 2.98, -1.0), (0, 3.02, -2.1)], [.70, .44, .55], .3)
C.ell((0, 3.45, -2.40), (.82, .86, 1.00), .3, rot(10))
for s in (1, -1):
    C.ell((.48 * s, 2.95, 1.62), (.48, .70, .50), .14, rot(-22, 24 * s, 14 * s))      # breast muscle
    C.ell((.70 * s, 4.10, .55), (.34, .72, .62), .16, rot(-30, 0, -14 * s))          # the great wing muscle over the shoulder
    C.ell((.66 * s, 3.72, -2.20), (.40, .62, .66), .14, rot(-35, 0, 8 * s))          # haunch
    C.chain([(.45 * s, 4.45, -.2), (.42 * s, 4.20, -1.2), (.46 * s, 4.15, -2.0)], [.20, .17, .24], .22)      # muscle beside the back
    C.chain([(.10 * s, 2.15, 1.85), (.50 * s, 2.55, 1.95), (.70 * s, 3.20, 1.80)], [.05, .07, .03], .07, cut=True)      # groove under the breast muscle
NECK = [(0, 3.45, 1.30), (0, 4.60, 2.22), (0, 5.72, 2.36), (0, 6.55, 2.54), (0, 7.02, 3.02)]
NR0 = [1.14, .78, .56, .44, .42]
C.chain(NECK, NR0, .36, .84, (1, 0, 0), n=60)
C.chain([(0, 3.35, 2.00), (0, 4.50, 2.66), (0, 5.62, 2.70), (0, 6.45, 2.84), (0, 6.72, 3.30)], [.40, .38, .27, .21, .15], .26)
for s in (1, -1):
    C.chain([(.52 * s, 4.75, 2.05), (.34 * s, 5.65, 2.22), (.24 * s, 6.50, 2.65)], [.25, .19, .14], .18)
    C.chain([(.50 * s, 6.05, 2.60), (.40 * s, 5.0, 2.62), (.24 * s, 3.9, 2.55)], [.07, .11, .15], .12)
# ------------------------------------------------------------ four legs that carry
def paw(p, yaw=0., s=1):
    R = rot(0, yaw, 0); at = lambda q: V(*p) + R @ V(*q)
    C.ell(at((0, .27, -.02)), (.33, .24, .35), .13, R)
    for x in (-.255, -.087, .087, .255):
        z = .08 - .9 * x * x; C.chain([at((x * .6, .36, .0)), at((x * 1.12, .33, .34 + z)), at((x * 1.24, .14, .56 + z))], [.12, .127, .096], .035)
        v, f = tube([at((x * 1.23, .19, .57 + z)), at((x * 1.29, .185, .72 + z)), at((x * 1.31, .11, .82 + z)), at((x * 1.31, .012, .86 + z))], [.070, .058, .034, .004]); S.add('claw', v, f, .95)
def foreleg(s, P, W, E, yaw):
    Sh = V(.80 * s, 3.72, 1.10); wr = V(*W); el = V(*E)
    C.ell(Sh + V(-.02 * s, .10, -.12), (.44, .90, .56), .24, rot(-28, 0, -8 * s))
    C.ell(Sh + V(.12 * s, -.22, .10), (.34, .55, .40), .10, rot(-20, 0, -10 * s))      # point of the shoulder
    C.chain([Sh + V(0, -.15, .12), lerp(Sh, el, .55) + V(.05 * s, 0, .02), el], [.52, .42, .29], .2)
    C.ell(lerp(Sh, el, .70) + V(.05 * s, .04, -.24), (.24, .50, .31), .09, rot(-42))
    C.ell(el + V(0, .02, -.16), (.15, .18, .19), .08)
    C.chain([el, lerp(el, wr, .45), wr], [.33, .29, .21], .12); C.ell(lerp(el, wr, .27) + V(.05 * s, 0, .08), (.22, .44, .25), .09, rot(24))
    C.chain([el + V(0, -.05, -.20), wr + V(0, .02, -.15)], [.095, .058], .08); C.ell(wr, (.21, .21, .21), .08)
    C.chain([wr, lerp(wr, V(*P) + V(0, .42, -.06), .55) + V(0, 0, .04), V(*P) + V(0, .34, .02)], [.22, .22, .255], .12)
    paw(P, yaw, s)
foreleg(1, (1.24, .22, 2.15), (1.15, .98, 1.78), (1.15, 2.10, .82), 8)
foreleg(-1, (-1.06, 0, 1.05), (-1.04, .86, .92), (-1.13, 2.14, .48), -10)
def hindleg(s, P, hock, knee, yaw):
    hip = V(.64 * s, 3.45, -2.35); k = V(*knee); h = V(*hock)
    C.ell(lerp(hip, k, .42) + V(.12 * s, 0, -.06), (.46, 1.02, .76), .22, rot(-40, 0, 5 * s))      # thigh
    C.ell(lerp(hip, k, .5) + V(.20 * s, .05, .28), (.30, .70, .34), .10, rot(-44, 0, 5 * s))      # front of the thigh
    C.chain([hip, lerp(hip, k, .6), k], [.60, .47, .28], .2); C.ell(k + V(0, 0, .03), (.21, .23, .22), .08)
    C.chain([k, lerp(k, h, .5), h], [.31, .22, .16], .12); C.ell(lerp(k, h, .25) + V(.03 * s, .02, -.15), (.23, .48, .29), .09, rot(52))
    C.chain([h + V(0, .12, -.11), lerp(k, h, .45) + V(0, .06, -.32)], [.085, .10], .09); C.ell(h + V(0, .04, -.07), (.17, .22, .20), .07)
    C.chain([h, lerp(h, V(*P) + V(0, .40, -.08), .55), V(*P) + V(0, .32, .0)], [.18, .175, .22], .11)
    paw(P, yaw, s)
hindleg(1, (1.16, 0, -2.05), (1.11, 1.12, -2.78), (1.13, 2.10, -1.42), 10)
hindleg(-1, (-1.12, 0, -1.55), (-1.09, 1.14, -2.38), (-1.09, 2.20, -1.20), -8)
TAIL = [(0, 3.52, -2.75), (0, 3.12, -4.15), (.30, 1.95, -5.45), (1.10, .90, -6.35), (2.45, .50, -6.60), (3.60, .85, -5.95), (4.10, 1.85, -5.35)]
C.chain(TAIL, [.74, .55, .40, .29, .21, .13, .055], .26, n=90)
# ------------------------------------------------------------ the head
C.warp = True; h = C.at(hc, HM, HS)
h.ell((0, .07, -.08), (.33, .31, .42), .10).ell((0, -.09, -.22), (.26, .28, .30), .14)
h.chain([(0, .07, .22), (0, .005, .62), (0, -.030, 1.06)], [.220, .140, .096], .12, .88)
h.chain([(0, .235, .30), (0, .150, .62), (0, .095, .98), (0, .060, 1.12)], [.075, .060, .050, .040], .06)
for s in (1, -1):
    q = lambda *p: [(s * a, b, c) for a, b, c in p]
    # the brow: a soft swelling of the skull that shades the eye and runs back into the horn
    h.chain(q((.070, .140, .82), (.150, .205, .62), (.238, .232, .42), (.262, .246, .22), (.240, .262, .0), (.170, .300, -.18)), [.040, .066, .082, .086, .090, .096], .140, n=60)
    h.ell((s * .165, .190, .34), (.110, .095, .230), .120)
    h.ell((s * .245, -.175, -.06), (.175, .240, .275), .06, rot(20))      # jaw muscle
    h.chain(q((.150, -.030, .72), (.275, -.050, .42), (.345, -.040, .12), (.330, .050, -.12)), [.018, .034, .038, .028], .100, n=40)      # cheekbone
    h.ell((s * .235, -.190, .34), (.085, .075, .200), .09)      # hollow below it
    h.ell((s * .058, -.038, 1.105), (.062, .062, .100), .050)
    h.chain(q((.028, -.130, 1.135), (.090, -.142, .94), (.160, -.165, .66), (.225, -.180, .32)), [.042, .050, .054, .052], .045)      # upper lip
    h.chain(q((.028, -.256, 1.00), (.088, -.282, .70), (.170, -.285, .38), (.236, -.250, .06)), [.046, .060, .082, .122], .06)      # lower jaw
h.ell((0, -.262, .93), (.062, .060, .120), .07).ell((0, -.066, 1.14), (.068, .074, .078), .06)
for s in (1, -1):
    h.chain([(0, -.212, 1.24), (s * .058, -.219, 1.13), (s * .115, -.236, .92), (s * .178, -.228, .70), (s * .238, -.188, .53), (s * .268, -.142, .45)], [.007, .008, .008, .007, .005, .002], .008, cut=True, tone=.35, n=64)
    h.chain([(s * .052, .004, 1.150), (s * .092, -.012, 1.085)], [.030, .024], .050)
    h.chain([(s * .074, .012, 1.205), (s * .112, -.028, 1.120)], [.010, .008], .008, cut=True, tone=.3, n=24)
EYES = []; ER = .132
for s in (1, -1):
    c = V(s * .232, .082, .40); g = unit(V(s * .56, .0, .83)); r = unit(np.cross(V(0, 1, 0), g)); u = np.cross(g, r); F = np.stack([r, u, g], 1); EYES.append((c, g, u))
    d = np.radians; P = lambda az, el, k=1.07: c + ER * k * (np.cos(el) * np.sin(az) * r * s + np.sin(el) * u + np.cos(el) * np.cos(az) * g)
    h.ell(c - g * .024, (ER * 1.18, ER * 1.10, ER * 1.12), .090, F)
    h.ell(c, (ER,) * 3, .012, cut=True, tone=.6)
    h.ell(c + g * ER * 1.0, (ER * 1.12, ER * .70, ER * 1.0), .016, F @ rot(0, 0, 16 * s), cut=True, tone=.55)
    up = [P(d(a), d(e)) for a, e in ((-66, -9), (-40, 17), (-10, 32), (22, 36), (52, 32), (76, 18))]
    lo = [P(d(a), d(e), 1.05) for a, e in ((-66, -9), (-34, -27), (2, -33), (42, -19), (76, 18))]
    h.chain(up, [.013, .021, .025, .026, .022, .012], .014, n=44); h.chain(lo, [.008, .009, .009, .008, .007], .022, n=36)
    h.chain([P(d(72), d(17), 1.12), P(d(94), d(20), 1.18) + V(0, .0, -.05)], [.012, .003], .012, cut=True, tone=.55)
C.warp = False
# smooth horns out of the brow, narrow soft ears under them
for s in (1, -1):
    a = hw([(s * .15, .24, -.08), (s * .24, .48, -.36), (s * .34, .68, -.86), (s * .42, .80, -1.44), (s * .46, 1.02, -1.92)])
    C2 = catmull(a, 80); rr = np.interp(np.linspace(0, 1, 80), [0, .3, .65, 1], [.105, .076, .046, .006]) * HS * (1 + .06 * np.sin(np.linspace(0, 95, 80)) * np.linspace(1, 0, 80))
    v, f = tube(C2, rr, 24, 80); S.add('claw', v, f, np.repeat(np.linspace(.55, 1., 80), 25))
    pts = hw([(s * .30, .08, -.18), (s * .47, .09, -.44), (s * .58, .08, -.74), (s * .66, .16, -1.02)])
    v, f, sh = feather(pts, .085 * HS, HM @ V(s * .7, .35, .60), .05, 1.2, .0, 50, 17); S.add('skin', v, f, sh)
C.at()
# ------------------------------------------------------------ wings: muscled arm, three long bent fingers, the skin stretched over them like a filled sail
def resample(P, n):
    a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return np.stack([np.interp(np.linspace(0, a[-1], n), a, P[:, i]) for i in range(3)], 1)
def wing(s):
    k = 1. if s == 1 else .97; q = lambda x, y, z: V(s * x * k, y * (1 if s == 1 else .99), z)
    root, el, wr = q(.66, 4.35, .30), q(2.35, 5.95, -.80), q(3.85, 8.55, -.45)
    F1 = [wr, q(6.4, 10.05, -.95), q(8.3, 10.35, -1.65), q(9.6, 9.75, -2.20)]
    F2 = [wr, q(6.1, 8.55, -1.15), q(8.0, 7.55, -1.85), q(9.0, 5.95, -2.35)]
    F3 = [wr, q(4.95, 6.95, -1.25), q(5.95, 5.55, -1.90), q(6.15, 3.85, -2.30)]
    B0 = q(.55, 3.45, -1.75)
    # arm: shoulder muscle, upper arm, forearm, wrist
    C.ell(lerp(root, el, .18), (.48, .72, .46), .3, rot(0, 0, -44 * s)); C.chain([root, lerp(root, el, .45) + V(0, .10, .04), el], [.58, .40, .24], .28); C.ell(el, (.24, .26, .24), .10)
    C.chain([el, lerp(el, wr, .3) + V(-.08 * s, .07, .06), lerp(el, wr, .7), wr], [.25, .30, .17, .17], .12); C.ell(wr, (.23, .27, .23), .09)
    C.chain([F1[0], F1[1], F1[2], F1[3]], [.17, .115, .065, .014], .06, n=48); C.ell(F1[1], (.125, .135, .125), .05)
    for F_ in (F2, F3):
        C.chain(F_, [.15, .085, .048, .012], .05, n=48)
        for j in (1, 2): C.ell(F_[j], (.095 - .022 * j,) * 3, .04)
    v, f = tube([wr + V(0, .12, .12), wr + V(s * .16, .48, .30), wr + V(s * .42, .60, .32), wr + V(s * .62, .42, .30)], [.11, .08, .045, .005]); S.add('claw', v, f, .9)      # thumb claw
    lead = np.vstack([catmull([root, lerp(root, el, .55) + V(0, .38, .05), el + V(-.12 * s, .55, .04), lerp(el, wr, .55) + V(-.22 * s, .15, .0), wr], 120), catmull(F1, 120)])
    def arc(a, b, bow):
        t = np.linspace(0, 1, 70)[:, None]; inward = unit(lerp(wr, root, .15) - (a + b) / 2); return lerp(a, b, t) + inward * (bow * np.linalg.norm(b - a) * np.sin(np.pi * t) ** .85)
    trail = np.vstack([arc(B0, F3[3], .12), arc(F3[3], F2[3], .20), arc(F2[3], F1[3], .20)])
    nu, nv = 260, 170; A, B = resample(lead, nu), resample(trail, nu); t = np.linspace(0, 1, nv)[None, :, None]; G = A[:, None] * (1 - t) + B[:, None] * t
    nrm = unit(np.cross(wr - root, F2[3] - root)); nrm *= np.sign(nrm[2]); right = unit(np.cross(V(0, 1, 0), nrm)); up = np.cross(nrm, right)
    P = G.reshape(-1, 3); Q = np.c_[P @ right, P @ up]
    bones = [catmull([root, el, wr], 100), catmull(F1, 100), catmull(F2, 100), catmull(F3, 100)]
    bq = np.vstack([np.c_[b @ right, b @ up] for b in bones]); bd = np.concatenate([b @ nrm for b in bones]); T2 = cKDTree(bq); dist, idx = T2.query(Q, 6); wgt = 1 / (dist + .05) ** 3; base = (bd[idx] * wgt).sum(1) / wgt.sum(1); dist = dist[:, 0]
    edge_pts = np.vstack([A, B]); eq = np.c_[edge_pts @ right, edge_pts @ up]; dB = cKDTree(np.c_[B @ right, B @ up]).query(Q)[0]
    # depth: held by the bones, filled with wind between them
    belly = .75 * (1 - np.exp(-dist / .55)) * (.35 + .65 * smooth(0, 1.2, dB))
    depth = base - belly + .075 * np.exp(-(dist / .09) ** 2)
    depth = gaussian_filter(depth.reshape(nu, nv), (1.0, 1.0)).ravel(); now = P @ nrm; blend = smooth(.0, .06, np.tile(t[0, :, 0], (nu, 1)).ravel()) * smooth(0, .03, np.repeat(np.linspace(0, 1, nu), nv))
    P = P + nrm * ((depth - now) * blend)[:, None]
    px, py = P @ right, P @ up; x0, x1, y0, y1 = px.min(), px.max(), py.min(), py.max()
    uvf = lambda R_: np.clip(np.c_[(R_ @ right - x0) / (x1 - x0), (y1 - R_ @ up) / (y1 - y0)], .002, .998)
    N = 1400; view = dawn(N, (x1 - x0) / (y1 - y0)) if s == 1 else night(N, (x1 - x0) / (y1 - y0))
    px_ = lambda R_: [tuple(p) for p in uvf(R_) * (N - 1)]
    m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).polygon(px_(np.vstack([G[:, 0], P.reshape(nu, nv, 3)[-1], P.reshape(nu, nv, 3)[::-1, -1]])), fill=255)
    per = N / max(x1 - x0, y1 - y0); d = distance_transform_edt(np.asarray(m) > 0) / per
    yy, xx = np.mgrid[0:N, 0:N] / N; wob = noise(np.stack([xx * 9, yy * 9, 0 * xx], -1).reshape(-1, 3), 1., 4).reshape(N, N) - .5
    alpha = smooth(.03, .50, d + .30 * wob) ** 1.1
    shadow = np.zeros((N, N))
    for b, w_ in zip(bones[1:], (.20, .17, .17)):
        for i in range(0, 99, 3):
            lm = Image.new('L', (N, N), 0) if i == 0 else lm; ImageDraw.Draw(lm).line(px_(b[i:i + 4]), fill=255, width=max(2, int(w_ * per * (1 - .75 * i / 99))))
        shadow = np.maximum(shadow, gaussian_filter(np.asarray(lm, float) / 255, .035 * per))
    am = Image.new('L', (N, N), 0); ImageDraw.Draw(am).line(px_(bones[0]), fill=255, width=int(.8 * per)); alpha = alpha * (1 - .95 * gaussian_filter(np.asarray(am, float) / 255, .25 * per))
    nz_ = lambda f_, o_, sd: noise(np.stack([xx * f_, yy * f_, 0 * xx], -1).reshape(-1, 3), 1., o_, sd).reshape(N, N)
    skin_col = lerp(V(.16, .24, .60), V(.80, .78, .95), smooth(.05, .85, yy + .25 * (nz_(5, 3, 1.) - .5))[..., None]); skin_col = lerp(skin_col, V(.62, .92, .90), (smooth(.5, .75, nz_(9, 3, 4.)) * .35)[..., None]) * (1 + .12 * (nz_(60, 2, 0.) - .5))[..., None]
    col = lerp(skin_col, view, alpha[..., None]); col = lerp(col, skin_col * .62, (shadow * .36)[..., None])
    im = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
    S.mats[f'view{s}'] = dict(color=im(col), rough=.42, emit=im(col * (.45 * alpha * (1 - .7 * shadow))[..., None]))
    f = grid_faces(nu, nv); nn = normals(P, f)
    if (nn @ nrm).sum() < 0: f = f[:, ::-1]; nn = -nn
    S.add(f'view{s}', P + nn * .006, f, uv=uvf(P), n=nn)
    S.add('skin', P - nn * .012, f[:, ::-1], .80, n=-nn)
    hem = resample(trail, 300); v, f = tube(hem, [.05, .045, .045, .04, .03], 10, 300); S.add('skin', v, f, .92)
    # a few long soft feathers at the wrist
    for i, (dx, dy, l) in enumerate(((.55, -.75, 1.2), (.80, -.45, 1.55), (.95, -.12, 1.3))):
        st = wr + nrm * .16 + V(0, -.05 * i, 0); d_ = unit(V(s * dx, dy, -.15)); plume([st, st + d_ * l * .45 + nrm * .10, st + d_ * l * .8 + V(0, -.06, .06), st + d_ * l + V(0, -.22, 0)], .15, nrm, seed=i + 3 * s)
    for i, (dx, dy, l) in enumerate(((1.0, .02, 1.7), (.92, -.30, 1.5), (.72, -.62, 1.2))):      # and at the wing tip
        st = F1[3] - unit(F1[3] - F1[2]) * (.35 + .12 * i); d_ = unit(V(s * dx, dy, -.12)); plume([st, st + d_ * l * .5 + V(0, .10, .03), st + d_ * l * .8, st + d_ * l + V(0, -.18, -.08)], .15, nrm, seed=i)
def plume(pts, w, face, **k):
    """a long soft feather: raised shaft, fine barbs that part near the tip"""
    kw = dict(thick=.042, cup=.14, grooves=.005, n=90, m=29, split=.0); kw.update(k); v, f, sh = feather(pts, w, face, **kw); n_, m_ = kw['n'], kw['m']
    q = np.tile(np.linspace(-1, 1, m_), n_); t = np.repeat(np.linspace(0, 1, n_), m_); bar = .94 + .06 * np.sin((t * 34 - np.abs(q) * 4.5) * 2 * np.pi / 2.2); vane = np.where(np.abs(q) < .09, 1.12, bar)
    sh = np.clip(sh * np.r_[vane, vane], 0, 1); S.add('plume', v, f, sh)
from scipy.ndimage import distance_transform_edt
for s in (1, -1): wing(s)
# ------------------------------------------------------------ the crest: long soft feathers in one wind
rg = np.random.default_rng(12)
WIND = unit(V(0, .10, -1.))
def blown(a, out, L_, w, lift, droop, seed, side=0.):
    j = rg.uniform(.92, 1.08); L_ *= j; wave = V(side * .06, .13 * np.sin(seed * 1.7) + .10, 0)
    plume([a, a + out * lift + WIND * L_ * .30, a + out * lift * 1.15 + WIND * L_ * .66 + wave - V(0, droop * .35, 0), a + out * lift * .9 + WIND * L_ + V(side * .08, -droop, 0)], w, out + V(side * 1.2, .1, 0), seed=seed)
for row, (z, y, n_, L_, w, lift, droop) in enumerate(((.14, .31, 10, 2.9, .040, .20, .35), (-.02, .31, 14, 3.6, .046, .18, .55), (-.18, .26, 14, 3.9, .052, .15, .75), (-.32, .13, 12, 3.3, .058, .10, .85))):
    for k in range(n_):
        u = k / (n_ - 1) * 2 - 1; a = hw((u * (.11 + .055 * row), y - .13 * u * u, z - .04 * abs(u)))[0]; out = unit(HM @ V(u * .7, 1. - .5 * abs(u), 0))
        blown(a, out, L_ * (1 - .22 * abs(u)), w * HS, lift, droop * (.7 + .6 * abs(u)), row * 7 + k, side=u)
for s in (1, -1):      # below the ears, the feathers of the cheek
    for i, (y, z, L_) in enumerate(((-.06, -.26, 1.3), (-.18, -.28, 1.5), (-.28, -.24, 1.1))):
        a = hw((s * .27, y, z))[0]; blown(a, unit(V(s, -.1, 0)), L_ * 1.25, .052 * HS, .12, .35 + .1 * i, i + 2 * s, side=s * .8)
NK = catmull(NECK, 200); NT = unit(np.gradient(NK, axis=0)); back = unit(np.stack([0 * NT[:, 0], NT[:, 2], -NT[:, 1]], 1)); NR = np.interp(np.linspace(0, 1, 200), np.linspace(0, 1, 5), NR0)
for i, u in enumerate(np.linspace(.90, .04, 34)):      # down the nape to the withers, each over the next
    j = int(u * 199); p = NK[j] + back[j] * NR[j] * .70; L_ = 2.5 - 1.2 * (1 - u)
    for s in (0, 1, -1):
        if s == 0 and i % 2: continue
        a = p + V(s * NR[j] * .40, -.05 * abs(s), 0); blown(a, unit(back[j] + V(s * .5, 0, 0)), L_ * (.85 if s else 1.), .080, .20, .30 + .4 * abs(s), i + s, side=s * .6)
tg = unit(V(*TAIL[-1]) - V(*TAIL[-2])); side = unit(np.cross(tg, V(0, 0, 1)))
for i in range(11):      # tail: the same feathers, a soft fan
    a_ = (i - 5) / 5; j_ = i % 2; st = V(*TAIL[-1]) - tg * (.55 - .25 * abs(a_)); e = st + tg * (2.9 - 1.1 * abs(a_) - .4 * j_) + side * a_ * 1.0
    plume([st, lerp(st, e, .4) + tg * .18, lerp(st, e, .75) + V(0, .05, .10 + .1 * abs(a_)), e + V(-.12, -.18, .42)], .30 - .05 * abs(a_), V(0, .25, 1), seed=i)
# ------------------------------------------------------------ skin: lying scales, soft bands of the breast, ribs
NB = catmull([(0, 2.55, 1.6), (0, 3.45, 2.34), (0, 4.6, 2.90), (0, 5.62, 2.90), (0, 6.45, 3.02), (0, 6.75, 3.40)], 500); NBs = np.r_[0, np.cumsum(np.linalg.norm(np.diff(NB, axis=0), axis=1))]; KB = cKDTree(NB)
NKs = np.r_[0, np.cumsum(np.linalg.norm(np.diff(NK, axis=0), axis=1))]; KN = cKDTree(NK)
EW = [hw(c * V(1, 1, 1))[0] for c, g, u in EYES]
tip_local = V(0, -.04, .42 + (1.13 - .42) * .72); NOSE = hw(tip_local)[0]
def lying(a, b):
    """overlapping scales on a sheet: a runs from head to tail, b across, both counted in scales. -> height 0..1 (rises to the free hind edge), shadow at the edges"""
    h = np.zeros(len(a)); sh = np.zeros(len(a)); done = np.zeros(len(a), bool); i0 = np.floor(a).astype(int)
    for di in (-1, 0):
        i = i0 + di; off = .5 * (i & 1); j = np.floor(b - off) + .5 + off; da = a - i; db = (b - j) / .56; d = np.sqrt((np.clip(da - .25, 0, None) / 1.45) ** 2 + db ** 2)
        m = (d < 1) & ~done; h = np.where(m, np.clip(da / 1.5, 0, 1) ** .8 * np.clip(1 - d ** 4, 0, 1) ** .5, h); sh = np.where(m, smooth(.72, 1., d), sh); done |= m
    return h, np.where(done, sh, 1.)
def scales(P, n):
    d = P - hc; q = d @ HM / HS; dh = np.linalg.norm(d, axis=1); face = np.min([np.linalg.norm(P - e, axis=1) for e in EW], axis=0); nose = np.linalg.norm(P - NOSE, axis=1)
    # head: rows run back from the nose, growing
    s_ = np.clip(1.0 - q[:, 2], -.3, 2.2); c = lambda z: .052 + .040 * np.clip(z, 0, 1.6); a = np.log(c(s_) / .052) / .040; th = np.arctan2(q[:, 0], q[:, 1] + .08); b = th * .34 / c(s_)
    h1, e1 = lying(a, b); a1 = .0085 * c(s_) / .075 * smooth(.20, .30, face) * smooth(.10, .24, nose)
    # neck: rows round the neck
    i = KN.query(P)[1]; t = NKs[i]; ang = np.arctan2(P[:, 0], (P - NK[i]) @ V(0, .15, -1.)); cn = .105 + .035 * np.clip((4.5 - t) / 4, 0, 1)
    h2, e2 = lying(-t / .11, ang * np.interp(t, NKs, NR) / .10)
    # body and legs: rows along the back, round the trunk
    h3, e3 = lying(-(P[:, 2] - .5 * P[:, 1]) / .17, (np.arctan2(P[:, 0], P[:, 1] - 3.3) * 1.0) / .15)
    hd = smooth(1.33, 1.08, dh); nk = smooth(1.1, .75, np.linalg.norm(P - NK[i], axis=1)) * (1 - hd) * smooth(3.9, 4.8, P[:, 1]); bd = (1 - hd) * (1 - nk) * smooth(.5, 1.0, P[:, 1])
    on = smooth(-.3, .7, n[:, 1] - .35 * n[:, 2] + .3 * np.abs(n[:, 0]))
    H = hd * a1 * (h1 - .45) + nk * .008 * (h2 - .45) + bd * .016 * (h3 - .45) * (.35 + .65 * on)
    E = hd * smooth(.20, .30, face) * smooth(.10, .24, nose) * e1 * .22 + nk * e2 * .12 + bd * e3 * .16 * (.35 + .65 * on)
    d_, ib = KB.query(P); sb = NBs[ib]; front = smooth(.30, .72, n[:, 2] - .35 * np.abs(n[:, 0])) * smooth(1.0, .6, d_) * smooth(.50, .22, np.abs(P[:, 0])) * (1 - hd)
    fr = ((sb - .5 * P[:, 0] ** 2) / .30) % 1.; bands = -.014 * np.exp(-((fr - .5) / .09) ** 2) + .007 * np.clip((fr - .5) % 1., 0, 1) - .004
    ribs = -.022 * np.clip(np.sin((P[:, 2] + .45 * P[:, 1]) * 2 * np.pi / .38), 0, 1) ** 2 * smooth(-1.3, -.9, P[:, 2]) * smooth(.7, .25, P[:, 2]) * smooth(2.8, 3.1, P[:, 1]) * smooth(4.0, 3.6, P[:, 1]) * smooth(.45, .8, np.abs(n[:, 0]))
    out = H * (1 - front) + bands * front + ribs + .0018 * (noise(P, 7., 3) - .5) + .010 * (noise(P, 1.6, 3, 3) - .5) * (1 - hd)
    return out, 1 - E * (1 - front) - front * .14 * np.exp(-((fr - .5) / .09) ** 2)
def clay(res, **k):
    m = C.mesh(res, disp=lambda P, n: scales(P, n)[0], **k); v, f, n, tone, sh = m; S.solid('skin', (v, f, n, tone, np.clip(sh * scales(v, n)[1], 0, 1)))
mid = hc + HM @ V(0, -.02, .24) * HS; RH = 1.42
clay(.033, blur=.45, ao=.7, keep=lambda P: np.linalg.norm(P - mid, axis=1) > RH - .02)
clay(.0092, lo=mid - RH - .05, hi=mid + RH + .05, blur=.6, ao=.7, keep=lambda P: np.linalg.norm(P - mid, axis=1) < RH + .03)
eye_picture(S, 'eye', '#ffe27a', '#c2761a', '#4a3426', pupil=(.26, .44), ir=.98)
for c, g, u in EYES:
    v, f, uv = eyeball(hw(c)[0], ER * HS * .985, HM @ g, HM @ u); S.add('eye', v, f, uv=uv)
person(S, (3.0, 3.0), .58)
for lst in S.parts.values():
    for v_, f_, n_, uv in lst: v_[:, 1] += .32 * smooth(.45, 2.6, v_[:, 1]) * smooth(-2.0, .6, v_[:, 2])
silk(S, 'skin', ['#fbf7f2', '#f8e2ea', '#dbf2ec', '#dcd8f6', '#a8c0f2', '#5c7ad6', '#2c43a4', '#1a2766', '#6c4670'], '#8a82b8', .30, .05)
silk(S, 'plume', ['#eef0fc', '#b9d4f6', '#6f92e4', '#3a54bc', '#222f80'], '#7a78b4', .38, .14)
silk(S, 'claw', ['#f2d9a8', '#fff3d8', '#fffaf0'], '#a890a8', .22, .08)
def pearl(v, n, old):
    W_ = 1 / 8.; shim = (np.clip((noise(v, 1.3, 3, 5) - .5) * 2.6 + .5, 0, 1) * 3 + .35 * np.clip((noise(v, 5., 2, 8) - .5) * 2, -1, 1)) * W_
    back = smooth(.05, 1.0, n[:, 1] - .25 * n[:, 2] * (v[:, 1] > 5) + .12 * (noise(v, 1.2, 2, 2) - .5)) * smooth(2.0, 3.4, v[:, 1])
    back = np.maximum(back, smooth(1.3, 2.4, np.abs(v[:, 0])) * smooth(3.6, 4.8, v[:, 1]))      # the wing arms
    back = np.maximum(back, smooth(-3.6, -6.0, v[:, 2]) * .9)
    back = np.maximum(back, smooth(2.2, .0, v[:, 1]) * .42)      # the feet
    back *= 1 - .6 * smooth(1.3, .7, np.linalg.norm(v - (hc + V(0, .3, .6)), axis=1))
    u = lerp(shim, (5.2 + 1.6 * smooth(.6, 1., back)) * W_, back)
    return u
paint(S, 'skin', pearl)
paint(S, 'plume', lambda v, n, old: .08 + .85 * smooth(.3, 4.2, hc[2] - v[:, 2] + .9 * (v[:, 1] - hc[1])) + .2 * (noise(v, 2.2, 3, 3) - .5))
# the one mouth line and the nostril slits, drawn lying on the skin
HV = np.vstack([q[0] for k_, L_ in S.parts.items() if k_[0] == 'skin' for q in L_]); HV = HV[np.linalg.norm(HV - (hc + V(0, .25, .5)), axis=1) < 1.9]; KH = cKDTree(HV)
S.ramp('ink', ['#5c3a66'], .75, .4)
def drawn(pts, rad):
    P = np.array(pts, float); m = P[:, 2] > .42; P[m, 2] = .42 + (P[m, 2] - .42) * .72; W = hw(catmull(P, 90)); W[:, 1] += .32 * smooth(.45, 2.6, W[:, 1])
    W = HV[KH.query(W)[1]]; W = gaussian_filter(W, (2.0, 0), mode='nearest'); v, f = tube(W, rad, 10, 120); S.add('ink', v, f, .9)
for s_ in (1, -1):
    drawn([(0, -.212, 1.27), (s_ * .062, -.219, 1.15), (s_ * .122, -.236, .93), (s_ * .186, -.228, .71), (s_ * .250, -.188, .54), (s_ * .285, -.142, .46)], [.012, .019, .019, .016, .003])
    drawn([(s_ * .078, .014, 1.215), (s_ * .098, -.008, 1.170), (s_ * .118, -.032, 1.122)], [.008, .022, .006])
S.save(OUT, hc + HM @ V(0, 0, -.3), H=3.2, hc=mid + HM @ V(0, .02, .0))
