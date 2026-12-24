"""VASTARYN study 1, THE SKY LEVIATHAN. Whale and manta in one, a calm kind face, wings like slow oceans; little islands with waterfalls wander above its back; its underside is a
deep sky. It never lands."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_new_kit import *
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; S = Scene()
S.ramp('skin', ['#b9b6b2', '#46413f'], .42, .62); S.ramp('rock', ['#8d7f86', '#4a404c'], .45, .9); S.ramp('grass', ['#8fbf74', '#2f6a4c'], .5, .85); S.ramp('tree', ['#3f8a5e', '#1e4a40'], .55, .85)
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
def nz(x, y, f, o=4, seed=0.): return noise(np.stack([x, y, 0 * x], -1).reshape(-1, 3), f, o, seed).reshape(x.shape)
# ------------------------------------------------------------ the deep sky of the underside
def deep_sky(N=1400):
    y, x = np.mgrid[0:N, 0:N] / (N - 1); g = np.random.default_rng(5)
    r = np.hypot((x - .42) * 1.0, (y - .46) * 1.0)
    img = np.stack([np.interp(r, [0, .14, .30, .48, .75], [hx(c)[j] for c in ('#070a2a', '#111a52', '#27408c', '#5a78c0', '#e8b4c4')]) for j in range(3)], -1)
    for k, (f, lo, col, a) in enumerate(((4., .50, '#3c5aa8', .8), (7., .52, '#8d86c8', .8), (13., .56, '#f4cdd4', .85))):
        ang = np.arctan2(y - .46, x - .42); c = smooth(lo, lo + .2, nz(x * f + r * 3, y * f - ang * .35, 1., 5, k)) * smooth(.10 + .08 * k, .28 + .12 * k, r)
        img = lerp(img, hx(col), (c * a)[..., None])
    st = np.zeros((N, N))
    for n_, br, sg in ((2200, .7, .7), (160, 2.4, 1.2), (24, 7., 2.2)):
        a = np.zeros((N, N)); a[g.integers(0, N, n_), g.integers(0, N, n_)] = br * (.4 + g.random(n_)); st += gaussian_filter(a, sg) * sg * sg * 2.
    img = img + (np.clip(st, 0, 1) * smooth(.45, .12, r))[..., None]
    md = np.hypot(x - .50, y - .40); img = img + hx('#a8c8ff') * (np.exp(-(md / .07) ** 2) * .4)[..., None]; img = lerp(img, lerp(hx('#f8f8ff'), hx('#b8c4ea'), smooth(.45, .6, nz(x * 40, y * 40, 1., 4))[..., None]), smooth(.032, .029, md)[..., None])
    dawn_ = smooth(.30, .62, r + .10 * (nz(x * 5, y * 9, 1., 4, 7.) - .5))
    warm = np.stack([np.interp(r, [.3, .45, .55, .65, .8], [hx(c)[j] for c in ('#6a6ac0', '#c888c0', '#ff9c80', '#ffc870', '#fff0b8')]) for j in range(3)], -1)
    img = lerp(img, warm, (dawn_ * .85)[..., None])
    return img.clip(0, 1)
SKY = deep_sky()
def sky_mat(name, col):
    im = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); S.mats[name] = dict(color=im(col), rough=.7, emit=im(col * .45))
grey = hx('#dbe6fa')
def framed(edge):
    """the sky with grey skin where edge -> 0"""
    y, x = np.mgrid[0:1400, 0:1400] / 1399; a = smooth(.0, 1., edge(x, y) + .5 * (nz(x * 11, y * 11, 1., 4) - .5)); return lerp(grey * (1 + .08 * (nz(x * 70, y * 70, 1., 2) - .5))[..., None], SKY, a[..., None])
sky_mat('skyW', framed(lambda u, v: np.clip((v - .10) / .22, 0, 1) * np.clip((u - .02) / .22, 0, 1) * np.clip((1.0 - v) / .05, 0, 1) * np.clip((.97 - u) / .12, 0, 1)))
sky_mat('skyB', framed(lambda u, v: np.clip((.5 - np.abs(u - .5)) / .28 - .05, 0, 1) * np.clip((.5 - np.abs(v - .5)) / .2, 0, 1)))
# ------------------------------------------------------------ the body
C = Clay()
C.chain([(0, 5.95, 4.4), (0, 5.85, 2.6), (0, 5.55, .2), (0, 5.15, -2.4), (0, 4.90, -4.8), (0, 4.90, -6.8), (0, 5.15, -8.3)], [1.75, 2.10, 1.95, 1.25, .70, .36, .20], .6, .76, (0, 1, 0), n=90)
# head: a broad domed brow over a deep lower jaw
C.ell((0, 6.05, 4.55), (2.05, 1.30, 2.00), .45).ell((0, 5.20, 4.30), (1.92, 1.00, 2.20), .35).ell((0, 6.70, 3.9), (1.20, .80, 1.60), .5)
for s in (1, -1):
    C.ell((1.25 * s, 6.45, 5.05), (.80, .50, .85), .35, rot(0, 25 * s, -15 * s))      # brow over the eye
    C.ell((1.30 * s, 5.30, 4.70), (.75, .60, 1.05), .30)      # soft cheek
# mouth: one long calm line, turning up at the corners
for s in (1, -1):
    C.chain([(0, 5.22, 6.66), (s * .70, 5.20, 6.45), (s * 1.38, 5.16, 5.92), (s * 1.90, 5.18, 5.05), (s * 2.06, 5.34, 4.20), (s * 2.02, 5.52, 3.70)], [.040, .050, .055, .055, .040, .010], .06, cut=True, tone=.55, n=90)
    C.chain([(0, 5.34, 6.62), (s * .75, 5.33, 6.40), (s * 1.45, 5.30, 5.86), (s * 1.95, 5.34, 5.00), (s * 2.07, 5.50, 4.20)], [.07, .09, .10, .09, .04], .12)      # upper lip
    C.chain([(s * .20, 7.02, 5.55), (s * .42, 7.10, 5.20)], [.06, .05], .05, cut=True, tone=.6)      # blowholes
# wing roots melt into the flanks
def lead(u): return np.stack([1.3 + 8.6 * u, 5.45 + 5.2 * u ** 1.5, 3.0 - 4.9 * u ** 1.7], -1)
def chord(u): return 5.6 * np.clip(1 - u, 0, 1) ** .72 + .04
for s in (1, -1):
    for dz, rr, umax in ((.62, (.80, .46, .12), .42), (1.9, (.75, .34, .06), .28)):
        P = lead(np.linspace(0, umax, 8)) - np.array([0, .03, dz]); P[0, 0] = .7; C.chain(P * [s, 1, 1], rr, .55, .45, (0, 1, 0), n=40)
EYES = []; ER = .47
for s in (1, -1):
    g = unit(V(s * .78, -.02, .62)); c = V(s * 1.81, 5.86, 4.96); r = unit(np.cross(V(0, 1, 0), g)); u = np.cross(g, r); F = np.stack([r, u, g], 1); EYES.append((c, g, u))
    d = np.radians; P = lambda az, el, k=1.07: c + ER * k * (np.cos(el) * np.sin(az) * r * s + np.sin(el) * u + np.cos(el) * np.cos(az) * g)
    C.ell(c - g * .08, (ER * 1.30, ER * 1.22, ER * 1.14), .22, F)
    C.ell(c, (ER,) * 3, .02, cut=True, tone=.6); C.ell(c + g * ER, (ER * 1.14, ER * .84, ER), .03, F @ rot(0, 0, 5 * s), cut=True, tone=.55)
    up = [P(d(a), d(e)) for a, e in ((-64, -8), (-38, 22), (-8, 38), (24, 42), (52, 34), (74, 14))]; lo = [P(d(a), d(e), 1.05) for a, e in ((-64, -8), (-32, -33), (2, -38), (42, -23), (74, 14))]
    C.chain(up, [.035, .065, .080, .080, .065, .035], .045, n=48); C.chain(lo, [.030, .040, .045, .040, .030], .06, n=40)
    C.chain([P(d(-55), d(38), 1.45), P(d(0), d(58), 1.50), P(d(55), d(44), 1.45)], [.02, .05, .02], .10, cut=True, tone=.3)      # the fold above the lid
    C.chain([P(d(-40), d(-52), 1.45), P(d(5), d(-58), 1.48), P(d(50), d(-44), 1.45)], [.01, .025, .01], .10, cut=True, tone=.2)
def throat(P, n):
    ang = np.arctan2(P[:, 0], -(P[:, 1] - 6.6)); front = smooth(-.20, -.55, n[:, 1]) * smooth(-.6, 1.2, P[:, 2]) * smooth(5.25, 5.0, P[:, 1])
    fr = (ang / .085) % 1.; groove = (-.055 * np.exp(-((fr - .5) / .13) ** 2) + .02) * front
    lumps = np.zeros(len(P))
    for p, rr in (((0.0, 7.15, 5.9), .09), ((.45, 7.22, 5.5), .075), ((-.5, 7.2, 5.45), .08), ((.9, 7.02, 5.9), .06), ((-.95, 7.0, 5.85), .065), ((0, 7.35, 4.9), .08)):
        lumps += rr * np.exp(-((np.linalg.norm(P - np.array(p), axis=1) / (rr * 1.6)) ** 2))
    return groove + lumps + .012 * (noise(P, 1.4, 4) - .5) + .0025 * (noise(P, 9., 3) - .5)
def put(mesh, uvf=None, under=None):
    v, f, n, tone, sh = mesh
    if under is None: S.solid('skin', mesh); return
    fc = v[f].mean(1); fn = n[f].mean(1); m = under(fc, fn)
    S.add('skin', v, f[~m], sh, tone, n); S.add('skyB', v, f[m], uv=uvf(v), n=n)
belly_uv = lambda v: np.clip(np.c_[(v[:, 0] + 2.6) / 5.2, (6.4 - v[:, 2]) / 12.], .002, .998)
belly = lambda c, n: (n[:, 1] < -.30) & (c[:, 1] < 4.75) & (c[:, 2] < 4.6) & (c[:, 2] > -5.6)
mid, RH = V(0, 5.9, 5.0), 2.75
m_ = C.mesh(.062, disp=throat, blur=.5, ao=.7, keep=lambda P: np.linalg.norm(P - mid, axis=1) > RH - .03); put(m_, belly_uv, belly)
m_ = C.mesh(.022, lo=mid - RH - .08, hi=mid + RH + .08, disp=throat, blur=.6, ao=.7, keep=lambda P: np.linalg.norm(P - mid, axis=1) < RH + .05); put(m_, belly_uv, belly)
eye_picture(S, 'eye', '#9ad8ff', '#1f4a9c', '#2a3050', pupil=(.40, .44), ir=1.0)
for c, g, u in EYES:
    v, f, uv = eyeball(c, ER * .985, g, u); S.add('eye', v, f, uv=uv)
# ------------------------------------------------------------ wings and flukes: thick in front, thinning to a soft wavy hem
def sheet(top_mat, under_mat, leadf, chordf, thick, s, nu=200, nv=90, wave=1.):
    u = np.linspace(0, 1, nu)[:, None]; v = np.linspace(0, 1, nv)[None]; L = leadf(u[:, 0])[:, None, :]; c = chordf(u[:, 0])[:, None]
    P = np.repeat(L, nv, 1).copy(); P[..., 2] -= c * v + wave * .22 * np.sin(u * 17) * u * (1 - u) * 3 * v ** 3
    P[..., 1] += wave * (.42 * np.sin(u * 7.0 - v * 2.6) * (u * (.3 + v)) - .30 * np.sin(np.pi * v) * (1 - u))
    P[..., 1] -= wave * c * v * np.tan(np.radians(16 + 40 * u))
    t = thick * (np.clip(1 - u, 0, 1) ** 1.6 + .06) * np.sqrt(v + .002) * (1 - v) * 2.4
    rib = .030 * wave * np.clip(np.sin((u * 22 - v * 2) * np.pi), 0, 1) ** 2 * smooth(.25, .8, v) * (1 - u)
    top = P.copy(); top[..., 1] += t + rib; bot = P.copy(); bot[..., 1] -= t; P1, P2 = top.reshape(-1, 3) * [s, 1, 1], bot.reshape(-1, 3) * [s, 1, 1]
    f = grid_faces(nu, nv)
    for Q, mat, sign in ((P1, top_mat, 1), (P2, under_mat, -1)):
        ff = f if normals(Q, f)[:, 1].sum() * sign > 0 else f[:, ::-1]; nn = normals(Q, ff)
        uv = np.c_[np.repeat(u[:, 0], nv), np.tile(v[0], nu)]
        if mat == 'skin':
            sh = np.clip(.95 - .10 * smooth(.6, 1., uv[:, 1]), 0, 1); S.add(mat, Q, ff, sh, .05 + .10 * smooth(.45, .9, uv[:, 1]) * (nz(uv[:, 0] * 26, uv[:, 1] * 9, 1., 3) > .55), n=nn)
        else: S.add(mat, Q, ff, uv=np.clip(uv, .002, .998), n=nn)
    e = bot[:, -1] * [s, 1, 1]; v_, f_ = tube(e, [.045, .04, .03, .012], 8, 200); S.add('skin', v_, f_, .95)
    e = top[:, 0] * .5 + bot[:, 0] * .5; v_, f_ = tube(e * [s, 1, 1], [.10 * thick / .5, .07 * thick / .5, .015], 10, 200); S.add('skin', v_, f_, 1.)
for s in (1, -1):
    sheet('skin', 'skyW', lead, chord, .50, s)
    sheet('skin', 'skyW', lambda u: np.stack([.05 + 3.3 * u, 5.15 + .75 * u ** 2, -7.9 - 1.9 * u ** 1.5], -1), lambda u: 1.9 * np.clip(1 - u, 0, 1) ** .6 * (.55 + .45 * smooth(0, .3, u)) + .03, .20, s, 90, 40, .3)
# ------------------------------------------------------------ islands that wander above the back
y_, x_ = np.mgrid[0:512, 0:256] / np.array([511, 255])[:, None, None]
streak = nz(x_ * 26, y_ * 2.2, 1., 4, 3.); wcol = lerp(hx('#8fc4ee'), hx('#f4fbff'), smooth(.42, .68, streak)[..., None]); wcol = lerp(wcol, hx('#d6e6fa'), smooth(.55, 1., y_)[..., None]); S.picture('water', wcol, emit=.45, rough=.3)
def island(at, R, seed, fall):
    at = V(*at); g = np.random.default_rng(seed); K = Clay()
    K.ell(at, (R, .24 * R, R * .85), .2 * R)
    K.chain([at + V(0, -.12 * R, 0), at + V(.12 * R, -.70 * R, .05 * R), at + V(.02 * R, -1.45 * R, 0)], [.82 * R, .42 * R, .03], .25 * R)
    for i in range(6):
        a = g.uniform(0, 6.28); q = at + V(np.cos(a) * R * .55, -g.uniform(.2, .5) * R, np.sin(a) * R * .48); K.chain([q, q + V(0, -g.uniform(.4, .8) * R, 0)], [.26 * R, .02], .12 * R)
    K.ell(at + V(-.25 * R, .16 * R, -.15 * R), (.42 * R, .22 * R, .38 * R), .2 * R)
    def rough(P, n):
        c = noise(P, 2.6 / R, 4, seed); strata = np.abs(((P[:, 1] / (.17 * R) + c * 2) % 1.) - .5); return (.18 * R * (noise(P, 3.4 / R, 5, seed + 1) - .5) + .05 * R * (strata - .25)) * smooth(.8, .3, n[:, 1])
    v, f, n, tone, sh = K.mesh(R * .028, disp=rough, blur=.4, ao=.9)
    m = (n[f].mean(1)[:, 1] > .55) & (v[f].mean(1)[:, 1] > at[1] - .05 * R)
    S.add('rock', v, f[~m], sh, smooth(at[1] - .3 * R, at[1] - 1.2 * R, v[:, 1]), n); S.add('grass', v, f[m], sh, noise(v, 3. / R, 3, seed), n)
    top = lambda x, z: at[1] + .22 * R * np.sqrt(max(0, 1 - (x / R) ** 2 - (z / (R * .85)) ** 2))
    for i in range(int(9 + 5 * R)):
        x, z = g.uniform(-.75, .75) * R, g.uniform(-.65, .5) * R
        if abs(x - fall * R) < .2 * R: continue
        hh = g.uniform(.20, .42) * R ** .8; b = V(at[0] + x, top(x, z) - .03, at[2] + z)
        for k in range(3):
            v_, f_ = tube([b + V(0, hh * (.18 + .27 * k), 0), b + V(0, hh * (.62 + .24 * k), 0)], [hh * (.28 - .06 * k), .005], 9, 2); S.add('tree', v_, f_, .7 + .12 * k, g.random() * .6)
    # a waterfall over the near edge
    x = fall * R; z = .85 * R * np.sqrt(1 - fall ** 2) * .96; t = np.linspace(0, 1, 60)[:, None]; q = np.linspace(-1, 1, 15)[None]
    drop = 2.6 * R; yy = at[1] + .10 * R - drop * np.clip(t - .14, 0, 1) ** 1.5 - .05 * R * smooth(.0, .16, t); zz = at[2] + z - .5 * R * (1 - smooth(0, .15, t)) + .16 * R * smooth(.1, .4, t)
    wid = R * (.11 + .10 * t) * (1 - .75 * smooth(.7, 1., t))
    W = np.stack([at[0] + x + wid * q + .03 * R * np.sin(t * 17 + q * 3) * t, yy + 0 * q, zz + .05 * R * (1 - q ** 2) + 0 * t], -1).reshape(-1, 3); f = grid_faces(60, 15)
    if normals(W, f)[:, 2].sum() < 0: f = f[:, ::-1]
    S.add('water', W, f, uv=np.c_[np.tile((q[0] + 1) / 2, 60), np.repeat(t[:, 0], 15)].clip(.002, .998))
for i, (at, R, fall) in enumerate((((-4.3, 11.0, -1.6), 1.35, .25), ((-.4, 11.8, -4.8), 1.85, -.2), ((3.8, 10.8, -3.8), 1.0, .3), ((1.2, 9.8, .2), .62, -.3), ((-2.3, 9.0, -6.6), .75, .1))):
    island(at, R, 21 + i, fall)
def ocean(v, n, old):
    cloud = smooth(.54, .66, noise(v * V(1, 1, .45), .75, 5, 3) ) * smooth(.3, .8, n[:, 1])
    top = smooth(-.75, .15, n[:, 1] + .25 * (noise(v, .9, 3, 9) - .5) + .12 * (v[:, 1] - 5.4))
    deep = lerp(3.4, 4.9, smooth(-.1, .7, n[:, 1])); u = lerp(.15 + .5 * (noise(v, 1.6, 3, 4) - .3), deep, top)
    u = lerp(u, 1.0, cloud * .9) / 6
    return lerp(u, 5 / 6, smooth(.12, .5, old))
silk(S, 'skin', ['#f4f2ff', '#cfdcf8', '#6f9ce0', '#2a5cb4', '#163a86', '#0c2460', '#141848'], '#6a64a8', .62, .03)
paint(S, 'skin', ocean)
R_ = rot(-15); O_ = V(0, 5.4, 0)
for key, L in S.parts.items():
    if key[0] in ('skin', 'skyW', 'skyB', 'eye'):
        for i, (v, f, n, uv) in enumerate(L): L[i] = ((v - O_) @ R_.T + O_, f, n @ R_.T, uv)
person(S, (3.6, 5.6), .60)
turn = lambda q: (V(*q) - O_) @ R_.T + O_
S.save(OUT, turn((0, 5.8, 4.6)), H=5.2, hc=turn((0, 5.8, 5.0)))
