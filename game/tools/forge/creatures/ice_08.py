"""ICE 8. NIVALUNE, the Soft Blizzard.
ONE IDEA: a blizzard that holds the shape of an owl. Only the face is still; behind it wings, body and tail ARE driven snow, torn long by one wind.
CANNOT BE: round its face the storm stands still, and frost grows there.
Power: the veil of its face, every plume points away from the eyes and fills with white light, Frost Disc.
ANIMAL: owl. Round face disc, short hook beak, head turned far round while the body flies on, feathered feet.
HIS RING: the disc itself with its crown of frost.
MOTIF: the crescent (lids, near wing, far wing). FLOW: one wind, from the forehead back into the storm.
COLOUR: white snow over ultramarine and violet shadow, one half-moon gold in the face, the brightest spot.
DIFFERS: the only flier of open air in the class; no hard edge anywhere; one wing sweeps forward round the body, the other trails back into the storm."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_08'); S = K.film; b = K.b; B = b.bone; rg = np.random.default_rng(8); tn = K.tint
tn('cov', ['#7f8cf0', '#cfe0ff', '#ffffff'], barbs=.25, under=.30, edgec='#ffffff'); tn('cov2', ['#b9c6fa', '#ffffff', '#ffffff'], barbs=.2, under=.28); tn('dn0', ['#8fa4f2', '#d6e2ff', '#fbfdff', '#ffffff'], barbs=.35, under=.34); tn('dn1', ['#7f93ee', '#c3d5fe', '#f0f6ff', '#ffffff'], barbs=.35, under=.36); tn('dn2', ['#7d80ea', '#b4c4fb', '#dfe9ff', '#f6faff'], barbs=.35, under=.36); tn('arm', ['#9fb4f6', '#d3e0ff'])
tn('ice', ['#6f8cf2', '#a9d4ff', '#eafaff', '#ffffff'], glow=(.06, .40), rough=.4); tn('ice2', ['#4a3fc4', '#8a86f4', '#cfe6ff'], glow=(.03, .25), rough=.4); tn('beak', ['#e6f8ff', '#a6dcf6', '#5d9fe4', '#3f6fd0'], rough=.35); tn('g0', ['#e9cd7e', '#f6e2a4', '#fdf3d2'], barbs=.2, under=.10, glow=(.12, .10)); tn('g1', ['#f3e4b8', '#fdf6de', '#ffffff'], barbs=.2, under=.08, glow=(.10, .08)); tn('v0', ['#e9dff0', '#fdf2cf', '#fffdf6'], barbs=.2, under=.08, glow=(.12, .06)); tn('v1', ['#dfe5ff', '#fbfcff', '#ffffff'], barbs=.2, under=.14, glow=(.18, .18)); tn('v2', ['#8f9cf0', '#dbe5ff', '#ffffff'], barbs=.25, under=.16, glow=(.16, .18)); tn('v3', ['#5a55d8', '#9fb0fa', '#eef4ff'], barbs=.25, under=.25); tn('claw', ['#4a3a90', '#1c1440'], rough=.45); tn('lid', ['#f3e8c8', '#fbf4e0', '#fdfaf0', '#ffffff'])
YAW = -.60; AZ = rad(30); r_, f_ = V(np.cos(AZ), 0, -np.sin(AZ)), V(np.sin(AZ), 0, np.cos(AZ)); cy, sy = np.cos(-YAW), np.sin(-YAW)
def I(x, y, z): w = r_ * x + Y_ * y + f_ * z; return V(cy * w[0] + sy * w[2], w[1], -sy * w[0] + cy * w[2])      # picture frame (right, up, near) -> model before the body is turned
WD = unit(I(1, .10, -.10) - I(0, 0, 0))
# ================================================================ body: a warm core that lies on the wind
H = 1.50; hc = V(0, 1.67, .35); c = V(0, 1.26, .02); K.H, K.hc, K.S, K.L = H, hc, 1.2, .5; h = K.h; K.nb = V(0, 1.44, .22); K.nk = [K.nb, hc]; T0 = V(0, 1.06, -.52); K.tail = [T0, T0 + V(0, -.05, -.3)]
B('root', None, [0, 0, 0]); B('hips', 'root', c - V(0, .08, .22)); B('spine', 'hips', c); B('chest', 'spine', c + V(0, .08, .12)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.10, -.08)); B('jaw', 'head', h(0, -.09, .10)); B('tail0', 'hips', T0)
b.ell('chest', c + V(0, .07, .12), [.25, .25, .26], .10, rot(-28)); b.ell('spine', c - V(0, .02, .10), [.22, .21, .32], .10, rot(-20)); b.cap('hips', c - V(0, .08, .26), T0, .15, .04, .10); b.cap('neck', K.nb, hc - V(0, .06, .08), .20, .24, .10)
K.limb('t', 'hips', [(.10, 1.16, -.06), (.125, .98, .02), (.13, .90, -.10)], [.085, .060, .034], None, bulge=(1.2, 1.1)); K.pair('tc', 'tb', V(.13, .90, -.10))
for i, a in enumerate((-.5, .0, .5)):
    d = unit(V(np.sin(a), -.75, -.35 + .5 * np.cos(a))); p = V(.13, .895, -.10); m_ = p + d * .07; q = p + d * .12; b.cap('tcR', p, m_, .028, .024, .02); b.cap('tcR', m_, q, .024, .018, .012); e_ = unit(d + V(0, -.3, -1.)); K.hard2([q - d * .012, q + d * .022, q + d * .034 + e_ * .035, q + d * .020 + e_ * .075], [.0160, .0145, .0090, .0010], 'claw', 'tcR', n=14, seg=9)
# ================================================================ head: a snow moon
e, cc = K._e, K._c; K.nz = .28
e('head', (0, .006, -.030), (.236, .226, .232), .05); e('head', (.105, .000, .085), (.140, .160, .120), .06); b.ell('head', h(.122, .010, .300), V(.105, .112, .120) * H, .050 * H, rot(0, 18, 0), -1); cc('head', (0, .190, .120), (0, .010, .222), .046, .040, .05); cc('head', (.020, .066, .205), (.180, .132, .130), .026, .018, .045); e('head', (0, -.110, .160), (.085, .075, .070), .07); cc('neck', (0, -.06, -.10), (0, -.22, -.14), .200, .190, .10)
def moon(x, y):
    """A half moon of old gold: pale at its foot, amber where the lid throws its shadow."""
    dx, dy = x, y + .04; r = np.hypot(dx, dy) / 1.10; q = nz(y * .5 + .5, x, 3., 3., 4) - .5; C = R3(['#ffe48a', '#ffc244', '#f59a1e', '#c8640f', '#6a2c14'], .08 + .44 * smooth(-.65, .45, y + .20 * q) + .45 * smooth(.80, 1., r)); C = C * (1 + .28 * q)[..., None]; C = mix(C, hexc('#fff3c0'), .7 * bump(r - .52, .035) * smooth(.3, -.3, y)); C = mix(C, hexc('#160d2c'), smooth(.365, .320, r)); E = C * (.42 * smooth(.37, .50, r) * smooth(.70, -.60, y))[..., None]
    return alive(C, E, x, y, iris=(.0, -.02, 1.22), pupil=(.27, .27), calm=.45, glow=.5, shadow=.5, top=.66, light=(-.24, .30), glint=.45)
K.lean = 4; K.flat = True
LID = [(-1.02, -.06), (-.72, .38), (-.20, .62), (.36, .68), (.84, .46), (1.05, .02), (.90, -.48), (.46, -.82), (-.10, -.90), (-.62, -.72), (-.95, -.42)]
K.eyeball((.122, .012, .150), (.34, -.02, .94), 4, .1040, 1.24, LID, sink=.022, hollow=(1.45, 1.45, .78), lift=.08, rim=(.0040, .0060), paint=moon); K.freeze(); K.dec[-1]['z'] *= .72
E_ = K.ball
K.hard2([h(0, .040, .190), h(0, -.004, .244), h(0, -.066, .276), h(0, -.130, .256), h(0, -.176, .214)], np.array([.017, .026, .022, .012, .001]) * H, 'beak', 'head', mirror=False, n=26, seg=14, up=(1, 0, 0))
def sprig(p, d, L, r, side, sd):
    """One needle of hoar frost with small ones leaning on it, like a fir twig."""
    K.crystal(p, d, L, r, 'ice', 'head', sides=5, twist=sd, mirror=False)
    for j in range(int(2 + L / .10)):
        t = .16 + .17 * j; s_ = 1 if j % 2 else -1
        if t < .85: K.crystal(p + d * L * t, unit(d + side * s_ * .85 + V(0, 0, .10 * s_)), L * .42 * (1 - t * .75), r * .50, 'ice', 'head', sides=4, twist=j, mirror=False)
GH = eulerm(0, .12, 0) @ eulerm(.05, .82, -.13); WH = GH.T @ WD      # the same wind, as the turned head feels it
# the veil: every plume points away from the eyes; short and warm at the beak, long and blue where it lets go of the head
EY = E_['c'] + E_['d'] * E_['R']; EY = [EY, EY * V(-1, 1, 1)]
for k in range(17):
    th = rad(10 + 8.6 * k); n_ = max(6, int(56 * np.sin(th))); far = min(1., k / 12.)
    for j in range(n_):
        ph = TAU * (j + .5 * (k % 2)) / n_ + rg.normal(0, .03); U = V(np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)); p, n = K.rays(h(0, 0, -.02), U, .9); p, n = p[0], n[0]; de = [np.linalg.norm(p - q) for q in EY]; i = int(np.argmin(de))
        if np.degrees(th) < 66 or de[i] < E_['z'] * 1.13 or (abs(p[0]) < .040 * H and h(0, -.21, 0)[1] < p[1] < h(0, .045, 0)[1] and p[2] > h(0, 0, .12)[2]): continue
        d = unit(V(U[0], U[1], 0) + 1e-6) * (.25 + far) + unit(p - EY[i]) * 1.2 * np.exp(-((de[i] / E_['z'] - 1) / .9) ** 2) + WH * .7 * smooth(.6, 1, far); disc = np.degrees(th) < 56; half = V(U[0], U[1]) @ V(-.35, -.9) + rg.normal(0, .10)
        gold = V(U[0], U[1]) @ V(.55, -.70) - .62 * far - .10 + rg.normal(0, .16)
        K.hug(p, d, n, lerp(.075, .30, far ** 1.2) * rg.uniform(.85, 1.2), lerp(.014, .030, far) * rg.uniform(.85, 1.15), ('g0' if half > .0 else 'g1') if disc else 'v0' if gold > .50 else 'v1' if far + rg.normal(0, .07) < .50 else 'v2' if far + rg.normal(0, .10) < .85 else 'v2' if k < 13 else 'v1', 'head', 'shard', .004 + .010 * (1 - far), .012 + .05 * far, .16, side=.10 * rg.normal(), mirror=False, m=6, nx=3)
# ================================================================ one wind for everything
ULT = ['#ffffff', '#e2ecff', '#c4d5ff', '#b0c5fd', '#a0b6fc', '#96aaf9', '#8f9ff7', '#8a96f5', '#848ef3', '#6f58d6']; WHT = ['#ffffff', '#ffffff', '#eaf3ff', '#bcd2ff', '#9a93f4']; DEEP = ['#c6d4ff', '#b4c6fd', '#a6bafc', '#9cadfa', '#95a3f8', '#8f9bf6', '#8a94f4', '#868ef2', '#8288f0', '#6f58d6']
def lit_(p, k=V(.13, .17, .30)):
    def q(t, x): c, a, e = p(t, x); return c, a, np.maximum(e, c * k)
    return q
_tex = S.tex; S.tex = lambda name, h, w, paint, **k: _tex(name, h, w, paint if name == 'mist' else lit_(paint, V(.20, .25, .40) if name[:2] == 'fe' else V(.15, .19, .32)), **k)      # the side turned from the sun glows blue-white like snow, or the game shows it grey
S.tex('white', 1024, 384, comb(WHT, 3.1, .62, .10), blend=False); S.tex('white2', 1024, 384, comb(WHT, 5.3, .46, .10), blend=False); S.tex('ultra', 1024, 384, comb(ULT, 8.2, .56, .07), blend=False); S.tex('deep', 1024, 384, comb(DEEP, 11.4, .74, .06, lit='#d5dcff'), blend=False); S.tex('mist', 512, 256, snowstream(['#ffffff', '#eef4ff', '#c9d2ff', '#b0a4f8'], 7.7, 1., .22, .50))
from chicks import field
A8 = K.b.arrays()
def wind(p, d0, L, bend=(.05, .75), m=9, wob=.10, up=0., wd=None):
    """A path that starts in direction d0 and is taken along by the wind; neighbours ripple together."""
    P = [np.asarray(p, float)]; d0 = unit(d0); W_ = WD if wd is None else wd
    for i in range(m - 1): t = i / (m - 2.); q = P[-1]; d = unit(lerp(d0, W_ + Y_ * up, smooth(*bend, t))); s = 5.2 * (q @ WD) + 2.6 * q[1] + 1.7 * q[2]; P.append(q + unit(d + (Y_ * np.sin(s) + np.cross(WD, Y_) * np.cos(s * .8)) * wob * 4 * t) * L / (m - 1))
    return np.array(P)
def sail(name, p, d0, L, w, side, bone, cup=.22, wave=.10, m=7, **k):
    C = wind(p, d0, L, m=m, **k); m = len(C)
    if bone in ('skaL', 'skaR'): g_ = np.tile(smooth(.10, .0, np.maximum(field(A8, C), 0))[:, None], (1, 3)); bone = [('chest', g_), (bone, 1 - g_)]      # what lies in the snow of the body stays with the body when the wing opens
    soft = bone in ('chest', 'neck', 'head', 'spine')      # on the body each strand is a soft curved feather that runs out to a point
    S.ribbon(name, C, side, w * np.interp(np.linspace(0, 1, 8), [0, .15, .5, .8, 1], [.35, .85, 1.0, .75, .05] if soft else [.30, .95, 1.15, .85, .06]), bone, n=3, cup=.42 if soft else cup, wave=wave, ph=rg.uniform(0, 6))
def plumep(cs, sd):
    """One soft feather: down at the root, fine barbs that run out unevenly along a round edge, a thin quill, blue in the depth and snow at the tip."""
    def p(t, x):
        ax = np.abs(x); q = t + .16 * ax ** 1.5; bar = np.sin(TAU * 26 * (t - .30 * ax + .02 * np.sin(9 * x + sd))); n1 = nz(t, x + sd, 14., 5., 3, 3) - .5; n2 = nz(t, x + sd, 40., 3., 5, 2) - .5
        w = np.clip(np.interp(t, [0, .06, .20, .45, .70, .85, .94, 1.], [.20, .55, .84, .95, .88, .66, .38, .0]) + (.10 * n1 + .16 * n2) * smooth(.0, .25, t), 0, 1); slit = smooth(.16, .0, np.abs(t - .52 - .22 * ax + .05 * np.sin(sd))) * smooth(.62, .80, ax) * 0; c = R3(cs, np.clip(q * 1.02 + .10 * n1, 0, 1)); c = c * (1 + .035 * bar * smooth(.05, .3, ax) + .10 * n2)[..., None]; c = mix(c, hexc('#a9bdf8'), .34 * smooth(.55, 1., ax / np.maximum(w, .05)) * smooth(.95, .5, t)); c = mix(c, V(1, 1, 1), .5 * smooth(.035, .012, ax) * smooth(.9, .3, t)); return np.clip(c, 0, 1), smooth(-.02, .02, w - ax - slit), c * .05
    return p
for k, cs in enumerate((['#7f93ea', '#c3d3fd', '#f2f7ff', '#ffffff'], ['#6f7fe4', '#a9bffb', '#dfeaff', '#fbfdff'], ['#6a6ae0', '#93a5f6', '#c9d8ff', '#f1f5ff'])): S.tex(f'fe{k}', 512, 256, plumep(cs, 1.7 * k + .4), blend=False, rough=.9)
def fea(p, d, n, L, w, k, bone, bend=-.16, arch=.42, side=0., m=4):
    """A curved feather that lies over the next: vaulted across, bent down to its tip."""
    m = 4; t = np.array([0, .36, .72, 1.]); X = np.linspace(-1, 1, 3); d = unit(d); n = unit(n - d * (n @ d)); q = np.cross(d, n); C = p + d * (t * L)[:, None] + n * (L * (.10 * np.sin(PI * t) + bend * t ** 2.2))[:, None] + q * (side * L * t ** 2)[:, None]; T_ = unit3(np.gradient(C, axis=0)); Q = unit3(np.cross(T_, n)); N = unit3(np.cross(Q, T_)); N = N * np.sign((N @ n).sum() or 1)
    P = C[:, None] + Q[:, None] * (w * X)[None, :, None] + N[:, None] * (arch * w * (1 - X ** 2) * (1 - .4 * t[:, None]))[..., None]; Nn = unit3((N[:, None] + Q[:, None] * (.75 * X)[None, :, None]).reshape(-1, 3)).reshape(P.shape); S.grid(f'fe{k}', P, Nn, np.tile(t[:, None], (1, len(X))), np.tile(X[None] * .5 + .5, (m, 1)), bone)
def wing(sd, pts, dirs, lens, near):
    """Arm of down, two rows of true feathers at the shoulder, everything else torn snow, in three layers: deep shadow, blue, white on top."""
    AC = catmull([I(*p) for p in pts], 101); AT = unit3(np.gradient(AC, axis=0)); kn = np.linspace(0, 1, len(dirs)); DV = pch(kn, [unit(I(*q)) for q in dirs]); LV = pch(kn, lens); nm = [f'sk{q}{sd}' for q in 'abc']; U0, U1, U2 = (.05, .30, .62) if near else (.05, .36, .66); B(nm[0], 'chest', AC[int(U0 * 100)]); B(nm[1], nm[0], AC[int(U1 * 100)]); B(nm[2], nm[1], AC[int(U2 * 100)]); wb = lambda u: 'chest' if u < U0 else nm[0] if u < U1 else nm[1] if u < U2 else nm[2]; at = lambda u: AC[int(np.clip(u, 0, 1) * 100)]; tg = lambda u: AT[int(np.clip(u, 0, 1) * 100)]
    def nrm(u): d = DV(u); n = unit(np.cross(tg(u), d)); return n if n @ I(0, .1, 1) > 0 else -n
    for i in range(4): s_ = slice([0, int(U0 * 100) - 2, int(U1 * 100) - 2, int(U2 * 100) - 2][i], [int(U0 * 100) + 2, int(U1 * 100) + 2, int(U2 * 100) + 2, 101][i]); z_ = np.unique(np.r_[np.arange(101)[s_][::6], np.arange(101)[s_][-1]]); K.rope(AC[z_], np.interp(z_ / 100., [0, .3, .7, 1], [.070, .046, .030, .006]), 'arm', ['chest', *nm][i], seg=6, mirror=False, t=z_ / 100.)
    for nme, n_, kl, w, off, back, da0 in (('deep', 19, 1.0, .115, -.055, .0, .06), ('ultra', 17, 1.0, .135, -.022, .0, .0), ('ultra', 9, .84, .10, .004, -.01, .02), ('white2', 17, .92, .125, .014, -.01, -.03), ('white', 16, .60, .115, .040, -.02, -.02), ('white', 15, .34, .100, .062, -.03, .02)):
        if near and nme in ('white', 'white2'): n_, w = int(n_ * 1.9), w * .52
        for i in range(n_):
            u = lerp(.03, .99, (i + rg.uniform(.2, .8)) / n_)
            if near and nme == 'deep' and u > .62: continue
            d = unit(DV(u) + tg(u) * (da0 + rg.normal(0, .05))); sail(nme, at(u) + nrm(u) * off + d * back, d, LV(u) * kl * ((1.12, .84, 1.0, .74, .94)[i % 5] if nme == 'deep' else rg.uniform(.95, 1.05) if near else rg.uniform(.86, 1.14)), w * rg.uniform(.85, 1.15), tg(u), wb(u), bend=(.12, .95), up=rg.uniform(-.10, .10))
    # the arm is dressed all round in short feathers that lie flat on it, row over row like a bird's: they start at the front edge and wrap round towards the wing
    rad_ = lambda u: float(np.interp(u, [0, .3, .7, 1], [.070, .046, .030, .006]))
    for k, bt in enumerate((165, -165, 128, -128, 92, -92, 56, -56, 22, -22, 0)):
        n2 = 22 if near else 17
        for i in range(n2):
            u = float(np.clip((i + .5 * (k % 2) + rg.uniform(-.12, .12)) / (n2 - .5), 0, .97)); n = nrm(u); lead = -unit(DV(u) - tg(u) * (DV(u) @ tg(u))); q = np.cross(tg(u), lead); q = q if q @ n > 0 else -q; o = lead * np.cos(rad(bt)) + q * np.sin(rad(bt)); tw = (q * np.cos(rad(bt)) - lead * np.sin(rad(bt))) * np.sign(bt or rg.normal())
            p = at(u) + o * (rad_(u) * .96)
            if float(field(A8, p[None])[0]) < -.03: continue      # inside the body nobody sees it
            bn = 'chest' if float(field(A8, p[None])[0]) < .0 else wb(u); fea(p - o * .012, unit(tg(u) + tw * .40 + o * .16), o, lerp(.22, .11, u) * rg.uniform(.9, 1.15), lerp(.062, .032, u), (0, 1, 0, 2)[(i + k) % 4], bn, side=rg.normal(0, .08), m=5)
    if not near:
        for k, (n_, L, w, pl, off) in enumerate(((9, .30, .052, 'cov', .058), (9, .20, .044, 'cov2', .066))):
            for sg in (1, -1):
                for i in range(n_): u = lerp(.0, .34, (i + .5 * (k % 2)) / (n_ - .5)); n = nrm(u) * sg; fea(at(u) + n * off * lerp(1., .5, u), unit(DV(u) + tg(u) * .12), n, 1.2 * L * rg.uniform(.9, 1.1) * lerp(1, .8, u), w * 1.5, (k + i) % 2, wb(u), bend=-.10)
    for i in range(30):
        if near and i % 3 == 1: continue
        u = (i + .5) / 30.; n = nrm(u); lead = -unit(DV(u)); sail(('white', 'white2', 'ultra')[i % 3], at(u) + lead * (-.02 if near else lerp(.10, .03, u)) + n * (.02 if i % 2 else -.03), unit(tg(u) * -.15 + n * (.16 if i % 2 else -.16) + DV(u)), LV(u) * rg.uniform(.30, .62), lerp(.085, .042, u) * (.55 if near else 1), tg(u), wb(u), bend=(.2, .9))
wing('R', [(.05, 1.36, .10), (.46, 1.32, .52), (.62, 1.10, .84), (.20, .95, 1.08), (-.44, .96, 1.00), (-.86, 1.14, .74)], [(.55, -1, -.1), (.8, -1, -.05), (.75, -1, .10), (.75, -.9, .15), (.9, -.75, .1), (1., -.5, .05)], [.70, .90, 1.02, 1.10, 1.05, .80], True)
wing('L', [(-.05, 1.40, -.08), (.10, 2.02, -.42), (.60, 2.38, -.66), (1.22, 2.50, -.86), (1.86, 2.34, -.98)], [(.55, -1, -.1), (.75, -.9, 0), (.9, -.55, 0), (1., -.25, 0), (1., .02, 0)], [.85, 1.15, 1.35, 1.35, .95], False)
# ================================================================ body and tail: snow lies on it like down at the breast and leaves it behind
BL = line([(0, 1.50, .30), (0, 1.36, .16), (0, 1.24, -.06), (0, 1.14, -.30), T0], 60); BT = unit3(np.gradient(BL, axis=0))
for r0 in range(0, 9):
    q = r0 / 8.; j = int(q * 59); T = BT[j]; u_ = unit(np.cross(T, X_)); u_ = u_ if u_[1] > 0 else -u_; n_ = 17
    for k in range(n_):
        a = TAU * (k + .5 * (r0 % 2)) / n_; o = u_ * np.cos(a) + X_ * np.sin(a); p, n = K.rays(BL[j], o, .5); p, n = p[0], n[0]; top = np.cos(a); bn = 'chest' if q < .4 else 'spine' if q < .7 else 'hips'
        if q < .75:
            for z_ in range(2): p2, n2 = K.rays(BL[min(59, j + 4 * z_)], u_ * np.cos(a + z_ * PI / n_) + X_ * np.sin(a + z_ * PI / n_), .5); p2, n2 = p2[0], n2[0]; fea(p2 - n2 * .014, T + n2 * .24, n2, .27 * rg.uniform(.85, 1.15), .066 * rg.uniform(.9, 1.1), (0, 1, 0, 0, 2)[(k * 3 + r0 + z_) % 5] if top > -.5 else (1, 2)[k % 2], bn, side=rg.normal(0, .08))
        if r0 >= 2 and (k % 2 == 0 if q > .5 else k % 5 == 0): sail(('white', 'white2', 'ultra')[(k + r0) % 3] if top > -.35 or q < .5 else ('ultra', 'deep')[k % 2], p + n * .012, T + n * .22, lerp(.55, 1.15, q) * rg.uniform(.8, 1.2), .045 if q < .6 else .085, np.cross(n, T), bn if q < .9 else 'tail0', bend=(.15, .9), up=rg.uniform(-.15, .10))
for r0 in range(4):      # the throat and the nape: the same soft feathers, from under the face down to the breast
    c2 = lerp(hc + V(0, -.16, -.06), K.nb + V(0, -.04, -.04), r0 / 3.)
    for k in range(19): a = TAU * (k + .5 * (r0 % 2)) / 19.; p, n = K.rays(c2, V(np.sin(a), 0, np.cos(a)), .6); fea(p[0] - n[0] * .012, V(0, -1, -.45) + n[0] * .06, n[0], .20 * rg.uniform(.85, 1.15), .056 * rg.uniform(.9, 1.1), (0, 1, 0, 2)[(k + r0) % 4], 'neck' if r0 < 2 else 'chest', side=rg.normal(0, .08))
for i in range(9): B(f'veil{i}', 'tail0' if i < 5 else 'skcL', T0) if i < 2 else None
for i in range(18): a = i * 2.39996; f_ = np.sqrt((i + .5) / 18.); o = X_ * np.sin(a) + Y_ * np.cos(a); sail(('white2', 'ultra', 'white', 'deep')[i % 4], T0 + o * .06 * f_ + V(0, 0, .08), V(0, -.15, -1.) + o * .34 * f_, lerp(1.65, .75, f_) * rg.uniform(.88, 1.12), .088, np.cross(o, WD), f'veil{i % 2}', bend=(.05, .7), up=.05 * np.cos(a), m=8)
for i in range(6): p = I(lerp(.5, 1.5, i / 5.), lerp(.85, 2.1, (i * .618) % 1), lerp(.5, -.8, (i * .38) % 1)); S.ribbon('mist', wind(p, WD, 1.15, wob=.14), Y_, .16, f'veil{i % 2}', n=5, cup=.2, wave=.15, ph=i)
K.lay()
# the face is a snowfield in the wind: fine drifts run out of both eyes in two spirals that turn against each other, meet on the ridge and pour down to the beak
tn('d0', ['#f0cf88', '#ffffff', '#ffffff', '#a9cffb', '#6f9cf0'], under=.06, glow=(.05, .05)); tn('d1', ['#f8dfa8', '#fffdf6', '#ffffff', '#cfe4fe', '#7f8cf0'], under=.06, glow=(.05, .05)); tn('d2', ['#e2b468', '#c9e2ff', '#8fc4f6', '#6f9cee', '#6a6ae0'], under=.06, glow=(.05, .05))
EC = E_['c'] + E_['d'] * E_['R'] * .8
for lay, (n_, r0, r1, sw, w_, off) in enumerate(((40, .70, 2.45, 1.45, .0215, .013), (34, .74, 2.30, 1.35, .0165, .021), (34, 1.02, 2.95, 1.60, .0200, .018))):
    for i in range(n_):
        a0 = TAU * (i + .5 * (lay % 2)) / n_ + rg.normal(0, .03); t_ = np.linspace(0, 1, 17); K.lean = 8; rr = E_['z'] * lerp(r0, r1 * rg.uniform(.86, 1.12), t_ ** 1.05); an = a0 - sw * t_ ** .85; q = EC + (E_['u'] * np.cos(an)[:, None] + E_['v'] * np.sin(an)[:, None]) * rr[:, None]
        q[:, 0] = np.where(q[:, 0] < .035, .010 + .025 * np.exp((q[:, 0] - .035) / .06), q[:, 0]); C, N_ = K.snug(q, 6)
        if np.linalg.norm(C - q, axis=1).max() > .20: continue
        for _ in range(2): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4; N_ = unit3(N_ + np.r_[N_[:1], N_[:-1]] + np.r_[N_[1:], N_[-1:]])
        T_ = unit3(np.gradient(C, axis=0)); Q_ = unit3(np.cross(T_, N_)); W_ = w_ * np.interp(t_, [0, .12, .45, .8, 1], [.35, .8, 1., .55, .0]) * rg.uniform(.8, 1.2); X = np.array([-1., 0, 1]); lift = off + .016 * smooth(.6, 1, t_) * rg.random()
        K.grid(np.stack([C + Q_ * (W_ * x)[:, None] + N_ * (lift + .34 * W_ * (1 - x * x))[:, None] for x in X]), t_, X, N_.mean(0), ('d0', 'd1', 'd2')[(i * 5 + lay) % 3 if lay else i % 2], 'head', True, False, 0.)
tn('rim', ['#ffffff', '#f4f9ff', '#ffffff', '#dbe8ff', '#a9b6fb'], under=.10); tn('rim2', ['#dcebff', '#ffffff', '#e3efff', '#b4cbfb', '#8f8cf2'], under=.10)
for i in range(170):      # the rim of the face dissolves: short strands start inside it and run out over the edge into the snow of the head
    ph = TAU * (i + rg.random() * .6) / 170 * 2; th = rad((44, 56)[i // 85] + rg.uniform(-6, 6)); U = V(np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)); p, n = K.rays(h(0, 0, -.02), U, .9); p, n = p[0], n[0]; de = min(np.linalg.norm(p - q) for q in EY)
    if de < E_['z'] * 1.75 or (abs(p[0]) < .075 * H and p[1] < h(0, .06, 0)[1]): continue
    K.quill(p + n * .003, unit(V(U[0], U[1], -.42) + WH * .28 + V(-U[1], U[0], 0) * .25), n, rg.uniform(.15, .27), rg.uniform(.018, .028), ('rim', 'rim2', 'rim')[i % 3], 'head', 'shard', bend=-.10, side=rg.normal(0, .10), camber=.30, m=8, nx=3, mirror=False)
K.lean = 4
for i in range(96):      # a last bed of plumes closes the crease between head and storm
    a = TAU * (i + rg.random()) / 48.; d = V(np.cos(a), np.sin(a), 0); z = (.075, .010)[i // 48]; p, n = K.rays(h(0, 0, z), d, .9); K.quill(p[0] + n[0] * .010, unit(d * .55 + V(0, 0, -.85) + WH * .45), unit(d + V(0, 0, .6)), rg.uniform(.22, .34), rg.uniform(.026, .038), ('v1', 'v2', 'v1')[i % 3], 'head', 'shard', bend=-.05, camber=.25, m=7, nx=3, mirror=False)
for i in range(46):      # and then the veil is snow: it streams off the rim of the head, over neck and shoulder, into the storm
    a = TAU * i / 46.; d = V(np.cos(a), np.sin(a), 0); z = -.04 - .05 * (i % 3); low = smooth(.3, -.8, d[1]); p = h(*(d * V(.222, .212, 0) + V(0, 0, z + .03))); sail(('white', 'white2', 'ultra')[i % 3], p, d * .9 + V(0, 0, -.45) + V(0, -.5, -.3) * low, lerp(.42, .75, smooth(-.4, .9, d @ WH)) * rg.uniform(.85, 1.2) * lerp(1, 1.25, low), .085, np.cross(d, V(0, 0, 1.)), 'head' if low < .5 else 'neck', bend=(.10, .8), wob=.06, wd=WH if low < .5 else WD)
# ================================================================ coat and pose
def m_veil(A, N, q, P): g = smooth(-.30, .55, (q[:, :2] @ V(-.35, -.9)) / .2 + .5 * (noise3(q * 9, 1., 3) - .5)); r_m = np.hypot(q[:, 0], q[:, 1]) / .215; return smooth(-.10, .05, q[:, 2]) * .95, mix(np.broadcast_to(hexc('#fbfaff'), (len(P), 3)), mix(np.broadcast_to(hexc('#bcd4fa'), (len(P), 3)), hexc('#a9c4f6'), g), smooth(1.08, .96, r_m)), .08 + .12 * smooth(1.08, .96, r_m)
def m_lit(A, N, q, P): return np.full(len(P), .5), '#dbe4ff', .20      # the ground under the feathers glows like snow in the shade
K.coat('#eef3ff', '#c9d4ff', '#8f9af4', 'fur', .03, .5, tone=.08, gap=.12, marks=[m_lit, m_veil])
K.lift = .25; K.pose = dict(root=[0, YAW, 0], head=[.05, .82, -.13], neck=[0, .12, 0])
K.extra = dict(lid='#8f94e2')
from wonder import wonder
wonder(K, shed=['cov'], into='snow', trace='frost', power=tuple(h(0, .0, .26)), reach=.40)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
# the normals of all soft pieces lean outwards from the bird, as in real down: one light runs over the whole breast instead of a grey and a white card side by side
for q_ in range(len(S.q)):
    nme, v, nn, uv, f, W = S.q[q_]
    if nme == 'mist': continue
    big = max(W, key=lambda z: z[1].mean())[0]; ax = np.stack([0 * v[:, 0], np.clip(v[:, 1], 1.05, 1.62), np.interp(v[:, 1], [1.05, 1.4, 1.65], [-.35, .05, .2])], 1); o = unit3(v - ax); s_ = np.sign((nn * o).sum() or 1)
    if big[:2] == 'sk': up_ = Y_ * .8 + o * .4; s_ = np.sign((nn * up_).sum() or 1); o = unit3(up_)
    g = nn * s_ * (.45 if big[:2] == 'sk' else .40) + o * .75; S.q[q_] = (nme, v, unit3(g), uv, f if s_ > 0 else f[:, ::-1], W)
K.save(tris=5200)
