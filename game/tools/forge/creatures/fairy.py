"""FAIRY. QUEENMOTH. An enchanting moth queen: you would bow without being asked.
Upright and hovering, a silk petal gown trailing to a wisp, a white fur collar, jewel eyes, four opal wings.
fairy.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
import kit
_wg = kit.write_glb; kit.write_glb = lambda path, bones, parts: _wg(path, bones, parts, quality=76)
name = 'fairy'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc; b = K.b; R = K.r; K.alive = 1
GLOW = '#5a5aa8'  # backdrop light: dusk blue-violet
PEARL, CREAM, ROSE, DEEP, LILAC, MINT, SKY, GOLD, INK = [X(c) for c in ('#eee4ec', '#f6e6dc', '#ee7fae', '#b0447e', '#b79ae8', '#8fe6c8', '#8ec4f4', '#e8c87a', '#2c1746')]
def fin(pts, wid, bone, mat=4, flat=.22, up=(0, 0, 1), mirror=True, n=9, seg=4): L.fin(pts, wid, bone, mat, flat, up, mirror, n, seg)

# ================= body: chest forward, waist back, the gown forward again and away in a long S
TRUNK = [V(0, 1.76, .020), V(0, 1.34, -.035), V(0, 1.04, .030), V(0, .76, .040), V(0, .52, -.100), V(0, .34, -.340), V(0, .27, -.600)]
NECK = [V(0, 1.86, .000), V(0, 1.93, -.012), V(0, 1.99, .006), V(0, 2.04, .048)]
floaty(TRUNK, NECK, [.055, .070, .075, .062, .040, .020, .006], [.068, .050, .046, .050], G=.14)
b.ell('chest', [0, 1.765, .012], [.098, .140, .082], .05, rot(-6, 0, 0)); b.ell('chest', [.040, 1.775, .050], [.048, .055, .046], .035); b.ell('chest', [0, 1.855, -.010], [.115, .052, .062], .05)
b.cap('spine', [0, 1.66, .010], [0, 1.50, -.020], .048, .040, .05); b.ell('spine', [0, 1.535, -.016], [.050, .08, .042], .04); b.ell('hips', [0, 1.36, -.030], [.092, .095, .074], .08)

# ---- slim arms, hands like a dancer's
SH, EL, WR, HD = V(.130, 1.845, -.012), V(.335, 1.615, -.040), V(.530, 1.455, .100), V(.578, 1.430, .160)
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1); b.bone('fa' + c, 'chest', SH * m); b.bone('fb' + c, 'fa' + c, EL * m); b.bone('fc' + c, 'fb' + c, WR * m)
    b.bone('ba' + c, 'hips', V(.08, 1.3, 0) * m); b.bone('bb' + c, 'ba' + c, V(.09, 1.0, .03) * m); b.bone('bc' + c, 'bb' + c, V(.09, .7, 0) * m)
b.cap('chest', [0, 1.86, -.015], SH, .040, .033, .05); b.ell('faR', SH, [.040, .042, .040], .03); b.cap('faR', SH, EL, .042, .028, .02); b.cap('fbR', EL, lerp(EL, WR, .35), .028, .035, .02); b.cap('fbR', lerp(EL, WR, .35), WR, .035, .021, .02); b.cap('fcR', WR, HD, .022, .027, .015)
fdir = unit(HD - WR)
for i, (sp, ln, lift) in enumerate(((-.9, .10, .5), (-.3, .15, .2), (.3, .155, -.05), (.9, .125, -.2))):
    side = unit(np.cross(fdir, V(0, 1, 0))); up_ = np.cross(side, fdir); p0 = HD + side * sp * .014
    p1 = p0 + unit(fdir + side * sp * .28 + up_ * lift * .5) * ln * .55; p2 = p1 + unit(fdir + side * sp * .2 + up_ * lift * 1.3) * ln * .45
    K.hard([p0 - fdir * .012, p1, p2], [.0145, .0105, .002], 5, 'fcR', n=10, seg=6)

# ================= head: soft-furred, heart shaped, a small refined muzzle and great almond eyes
HH = .98; K.H, K.hc = HH, V(0, 2.225, .090); h = K.h
b.bone('head', 'neck', h(0, -.12, -.10)); b.bone('jaw', 'head', h(0, -.13, .03))
EC, ER = h(.112, -.004, .150), .098 * HH
ed_ = unit(V(.40, .00, .92)); ex_ = unit(np.cross(V(0, 1, 0), ed_)); ey_ = np.cross(ed_, ex_); T_ = np.radians(19)
EF = np.stack([ex_ * np.cos(T_) + ey_ * np.sin(T_), ey_ * np.cos(T_) - ex_ * np.sin(T_), ed_], 1)  # eye frame: along, up, out
AW, HI, LO = .98, .43, .36
def lid_pt(u, y, lift): x = u * AW * ER; y = y * ER; z = np.sqrt(max(ER ** 2 - x * x - y * y, (.35 * ER) ** 2)) + lift * ER; return EC + EF @ V(x, y, z)
def arch(u, up=True): return (HI if up else -LO) * np.clip(1 - u * u, 0, 1) ** (.62 if up else .85) + (.0 if up else .0)
def head_prims(q):
    e = lambda c, r, k=.05, R_=None: q.ell('head', h(*c), np.array(r) * HH, k * HH, R_)
    c_ = lambda a, c, ra, rb, k=.04: q.cap('head', h(*a), h(*c), ra * HH, rb * HH, k * HH)
    e((0, .035, -.020), (.205, .190, .200), .09); e((.082, .085, -.010), (.140, .135, .155), .09)      # two soft lobes: the top of the heart
    e((.118, -.062, .075), (.105, .085, .105), .09); c_((.150, -.070, .060), (.030, -.150, .175), .052, .030, .08)
    e((0, -.030, .140), (.110, .100, .105), .07); e((0, -.092, .185), (.070, .052, .090), .07)          # muzzle
    e((0, -.078, .268), (.030, .024, .028), .045); c_((0, .045, .215), (0, -.066, .268), .034, .018, .05)
    e((0, -.150, .180), (.036, .030, .046), .05)                                                       # chin
    q.cut('head', EC + ed_ * ER * .80, np.array([AW * ER * .98, (HI + LO) * ER * .50, ER * 1.0]), .006 * HH, EF)
    q.ell('head', EC - ed_ * ER * .15, [ER * .96] * 3, .002, None, -1)
    for rows, up_ in (((HI, .0, .115, 1.), (HI + .25, -.01, .16, .9), (HI + .46, -.05, .17, .75)), True), (((LO, -.02, .070, 1.), (LO + .22, -.05, .13, .80)), False):
        for off, lift, rad, span in rows:
            pts = []
            for u in np.linspace(-1.06, 1.06, 13):
                y = arch(u, up_) + (off - (HI if up_ else LO)) * (1 if up_ else -1) * np.clip(1 - (u * .8) ** 2, 0, 1) ** .5
                pts.append(lid_pt(u * span, y, lift))
            for i in range(12): q.cap('head', pts[i], pts[i + 1], rad * ER, rad * ER, .008 * HH)
K.shell(head_prims, 'head', None, mat=7, res=.0046, tris=11500, gap=.003)
K.eyes.append((EC, ER, unit(ed_ + V(0, 0, .25)), 1.)); K.ec, K.er = EC, ER
def on_head(o, d):  # where a ray leaves the head shell
    q = Body(); head_prims(q); A = q.arrays(); d = unit(d); t = np.linspace(0, .5, 300); f = field(A, o + d * t[:, None]); i = np.nonzero(f < 0)[0]; return o + d * t[i[-1] if len(i) else 0]
# long lashes sweeping from the outer corner
for k, (u, ln, up_) in enumerate(((.55, .050, .95), (.80, .075, .62), (.96, .095, .30))):
    p = lid_pt(u, arch(min(u, .93)) + .06, .14); d = EF @ unit(V(.75, up_, .15))
    fin([p - d * .012, p + d * ln * .5 + V(0, .004, 0), p + d * ln + V(0, ln * .28, -ln * .2)], [.0060, .0048, .0003], 'head', 2, .3, tuple(ed_), True, 9, 4)

def lock(p, n, d, ln, w, bone, mat=4, droop=.2, mirror=True, lift=.2, segs=6):
    """One soft tuft of moth fur, bent, never straight."""
    n = unit(n); d = unit(unit(d) + V(*R.normal(size=3)) * .09); ln = ln * R.uniform(.8, 1.2); w = w * R.uniform(.82, 1.18)
    fin([p - d * w * .4 - n * w * .3, p + d * ln * .38 + n * ln * lift, p + d * ln * .72 + n * ln * lift * .85 - V(0, ln * droop * .35, 0), p + d * ln + n * ln * lift * .45 - V(0, ln * droop, 0)], [w * .7, w, w * .66, .0008], bone, mat, .42, tuple(n), mirror, min(segs, 6) - 1, 4)
# soft fur framing the face: cheek floss that makes the heart shape, and fine down on the crown
for i in range(17):
    a = lerp(1.30, 2.75, i / 16); d = V(np.sin(a), np.cos(a), -.35); p = on_head(h(0, -.02, .0), d) - unit(d) * .02
    lock(p, V(0, 0, 1), d + V(0, -.1, -.5), .095 + .085 * np.sin(np.pi * i / 16) ** 2, .026, 'head', 4, .10, True, .02)
for i in range(46):
    a = R.uniform(.05, 1.35); el = R.uniform(-.55, .45); d = V(np.sin(a) * np.cos(el), np.cos(a) * np.cos(el) + .15, np.sin(el)); p = on_head(h(0, .02, -.03), d) - unit(d) * .012
    lock(p, unit(d), V(d[0] * .5, .25, -1), R.uniform(.05, .10), .012, 'head', 4, .06, True, .12, 5)

# crown of glowing petals, tallest at the centre
for i, (a, ln, w) in enumerate(((.085, .34, .040), (.36, .27, .038), (.66, .20, .032), (.98, .14, .025))):
    d = unit(V(np.sin(a), np.cos(a), -.22 - .1 * i)); p = on_head(h(0, .0, .050), V(np.sin(a * .8), np.cos(a * .8), .10)) - d * .015; s_ = unit(np.cross(d, V(0, 0, 1)))
    fin([p, p + d * ln * .34 + s_ * w * .10, p + d * ln * .70 + V(0, 0, -.012), p + d * ln + V(0, .006, .022)], [w * .28, w, w * .66, .0006], 'head', 3, .16, (0, 0, 1), True, 14, 8)
    fin([p + V(0, 0, .007), p + d * ln * .45 + V(0, 0, .006), p + d * ln * .80 + V(0, 0, .002)], [.0030, .0046, .0005], 'head', 1, .6, (0, 0, 1), True, 10, 4)
gem_p = on_head(h(0, .085, .0), V(0, .12, 1))
K.gem(gem_p + V(0, 0, .002), [.017, .034, .012], 'head', None, 14, False, glow=1., sq=1.)

# antennae: two long feathers flowing back past the shoulders
ant = catmull([h(.070, .190, .100), V(.190, 2.80, .060), V(.430, 2.88, -.150), V(.700, 2.64, -.280), V(.820, 2.22, -.260), V(.960, 1.96, -.170), V(1.120, 2.00, -.120)], 70)
K.hard(ant[::7].tolist() + [ant[-1]], [.0085, .0065, .0045, .0012], 8, 'head', n=34, seg=5)
for i in range(3, 68, 2):
    t = i / 69; d = unit(ant[i + 1] - ant[i - 1]); side = unit(np.cross(d, V(.15, .2, 1))); ln = .155 * np.sin(np.pi * (.10 + .84 * t)) ** .7
    for s_ in (1, -1):
        e = unit(side * s_ * .85 + d * 1.0); p0 = ant[i]
        fin([p0, p0 + e * ln * .42, p0 + e * ln * .78 + d * ln * .12, p0 + e * ln * .98 + d * ln * .34], [.0030, .0125, .0090, .0006], 'head', 9, .16, tuple(unit(np.cross(d, side))), True, 7, 4)

# ================= the royal collar: a cloud of white moth fur
def on(o, d): return K.on(np.asarray(o, float), d, .55)
ring = catmull([V(0, 1.925, -.075), V(.085, 1.915, -.055), V(.150, 1.875, -.008), V(.105, 1.835, .060), V(0, 1.820, .080)], 60)
for i in range(480):  # thick, soft, layered: short and dense on top, longer underneath
    t = R.uniform(.0, 1.); p = ring[int(t * 59)]; o_ = unit(p - V(0, 1.93, -.015)); v = R.random()
    d = unit(o_ * V(1, .2, 1) + V(0, lerp(.85, -.75, v), 0) + V(*R.normal(size=3)) * .18)
    back = smooth(.55, .05, t); frontness = smooth(.60, .95, t); side = np.exp(-((t - .45) / .2) ** 2)
    ln = lerp(.075, .135, v) * (1 + .50 * side + .20 * back - .15 * frontness)
    p0 = p + d * R.uniform(.0, .045) + V(*R.normal(size=3)) * .012
    lock(p0, unit(d + V(0, .5, 0)), d, ln, .0235, 'chest', 4, .05 + .30 * v, abs(p0[0]) > .012, .14, 6)
for i in range(11):  # a few long plumes of the collar lifting at the back and shoulders
    a = lerp(.55, 2.55, i / 10); d = V(np.sin(a), np.cos(a) * .55 + .20, -.55); p = V(np.sin(a) * .09, 1.90 + np.cos(a) * .03, -.07)
    lock(p, V(0, 0, 1), d, .30 - .04 * np.cos(a * 2), .042, 'chest', 4, .16, True, .03, 10)

for i in range(19):  # the collar rises behind her cheeks, lilac at the tips, so the white face reads against it
    a = lerp(.62, 2.30, i / 18); d = V(np.sin(a), np.cos(a) + .12, -.42); p = V(np.sin(a) * .085, 1.92 + np.cos(a) * .03, -.065 - .004 * (i % 2))
    lock(p, V(0, 0, 1), d, .35 - .10 * smooth(1.4, 2.3, a) - .04 * (i % 2), .052, 'chest', 8 if i % 2 == 0 else 4, -.03, True, .05, 6)
# the jewel at her breast, set in little petals
core_p, core_n = on((0, 1.730, .0), (0, -.05, 1))
K.gem(core_p + core_n * .010, [.036, .050, .024], 'chest', None, 22, False, glow=1., sq=1.)
for a in (0., .95, 2.2, 3.1416):
    o_ = V(np.sin(a), np.cos(a), 0); p0 = core_p + o_ * V(.030, .045, 0) + core_n * .006; ln = .075 if a in (0., 3.1416) else .060
    fin([p0 - o_ * .008, p0 + o_ * ln * .45 + core_n * .006, p0 + o_ * ln - core_n * .006], [.008, .013, .0006], 'chest', 8, .3, tuple(core_n), a not in (0., 3.1416), 10, 6)

# ================= membranes: wings, tails, gown and sleeves
MEM = []  # (curves, group, bone weights(points) -> [(bone, weight)])
def one_bone(n): return lambda P: [(n, np.ones(len(P)))]
TB = ['hips', 'tail0', 'tail1', 'tail2', 'tail3', 'tail4']; TY = np.array([1.34, 1.19, .97, .72, .48, .30])
def gown_w(P):
    f = np.interp(-P[:, 1], -TY, np.arange(6)); return [(n, np.clip(1 - np.abs(f - i), 0, 1)) for i, n in enumerate(TB)]
GC = catmull([V(0, 1.405, -.030), V(0, 1.17, -.006), V(0, .95, .040), V(0, .70, .040), V(0, .46, -.060), V(0, .24, -.270), V(0, .13, -.560), V(0, .17, -.880), V(0, .36, -1.120)], 300)
ARC = np.r_[0, np.cumsum(np.linalg.norm(np.diff(GC, axis=0), axis=1))]
def gown_at(s):
    s = np.clip(s, 0, ARC[-1] - .01); c = np.array([np.interp(s, ARC, GC[:, i]) for i in range(3)]).T; c2 = np.array([np.interp(s + .01, ARC, GC[:, i]) for i in range(3)]).T; t = c2 - c; return c, t / np.linalg.norm(t, axis=-1, keepdims=True)
def petal(a, s0, ln, width, r0, r1, flare, curl=0., U=22):
    f = np.linspace(0, 1, U); c, t = gown_at(s0 + f * ln); X_ = V(1, 0, 0); N_ = np.cross(np.broadcast_to(X_, t.shape), t); N_ = np.where((N_[:, 2] < 0)[:, None] & (t[:, 1:2] < -.3), -N_, N_); N_ /= np.linalg.norm(N_, axis=1, keepdims=True) + 1e-9
    for i in range(1, U):
        if N_[i] @ N_[i - 1] < 0: N_[i] *= -1
    rad = r0 + (r1 - r0) * f + flare * np.sin(np.pi * np.clip(f * .82, 0, 1)) ** 1.5 + .06 * flare * f
    aa = a + curl * f ** 2; o = X_ * np.sin(aa)[:, None] + N_ * np.cos(aa)[:, None]; sd = X_ * np.cos(aa)[:, None] - N_ * np.sin(aa)[:, None]
    wd = width * np.sin(np.pi * np.clip(.10 + .90 * f ** .80, 0, 1)) ** .75 + .0015; wd[-1] = .001
    mid = c + o * (rad + .25 * flare * f ** 4)[:, None]
    return [mid + sd * (wd * k)[:, None] - o * (wd * .35 * k * k)[:, None] for k in (-1, -.5, 0, .5, 1)]
for n_, s0, ln, wd, r0, r1, fl, off in ((6, .00, .40, .125, .085, .290, .050, .5), (6, .05, .70, .170, .085, .430, .060, .0), (6, .09, 1.08, .190, .080, .420, .100, .5), (4, .12, 1.45, .140, .070, .090, .140, .2)):
    for i in range(n_):
        a = np.pi * (i + .25 + .5 * off) / n_
        front = np.cos(a)
        MEM.append((petal(a, s0 + R.uniform(-.02, .03), ln * (1 - .16 * max(front, 0) + .10 * max(-front, 0)) * R.uniform(.92, 1.08), wd, r0, r1, fl * R.uniform(.85, 1.15), R.uniform(-.2, .35)), 2, gown_w))
for i, (a, ln, wd, fl) in enumerate(((.55, 2.35, .070, .17), (1.45, 2.00, .085, .30), (2.55, 2.45, .075, .12))):  # the trailing wisp
    MEM.append((petal(a, .12, ln, wd, .06, .012, fl, .7, 36), 2, gown_w))
def strip(path, width, group, weights, side=None, U=30, tip=.12):
    c = catmull(path, U); t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); f = np.linspace(0, 1, U)
    sd = np.cross(t, V(0, 0, 1) if side is None else side); sd /= np.linalg.norm(sd, axis=1, keepdims=True) + 1e-9
    wd = width * (.45 + .55 * np.sin(np.pi * np.clip(f * .9, 0, 1))) * (1 - np.clip((f - .55) / .45, 0, 1) ** 2 * (1 - tip)) + width * .55 * np.exp(-((f - .84) / .09) ** 2) * (tip > .1); wd[-1] = .001
    MEM.append(([c + sd * (wd * k)[:, None] for k in (-1, -.5, 0, .5, 1)], group, weights))
# one long petal sleeve falling from each elbow
for f, dx, ln, wd in ((.00, .02, .56, .075), (.22, .07, .34, .048)):
    p = lerp(EL, WR, f) + V(0, -.018, -.008)
    strip([p, p + V(dx * .4, -ln * .34, -.04), p + V(dx * .9, -ln * .68, -.08), p + V(dx * 2.6, -ln * .94, -.05), p + V(dx * 4.2, -ln * .90, .02)], wd, 2, one_bone('fbR'), V(.1, 0, 1), 26, .03)

# ---- four opal wings: smooth, rounded, with long trailing tails
pv = V(.055, 1.82, -.105); wingb(pv, pv + V(.03, .03, 0), pv + V(.45, .5, 0))
def fold(ang): return np.sin(ang * 12.0 + 1.2 * np.sin(ang * 4.0))
def wz(x, y): r = np.clip(np.hypot(x, y) / 1.8, 0, 1); return pv + V(x, y, .20 * r ** 2 - .17 * np.sin(np.pi * r) + .050 * fold(np.arctan2(y, x)) * np.clip(r * 1.7, 0, 1))
def wing(ctrl, group, bone, zoff, n=64, U=18):
    O = catmull([V(x, y, 0) for x, y in ctrl], n); rays = []
    f = np.linspace(.0, 1, U)
    for x, y, _ in O:
        bow = .05 * np.hypot(x, y); nn = unit(V(-y, x, 0))
        rays.append(np.array([wz(x * q + nn[0] * bow * np.sin(np.pi * q), y * q + nn[1] * bow * np.sin(np.pi * q)) + zoff for q in f]))
    MEM.append((rays, group, one_bone(bone))); return O
FO = wing([(.12, .36), (.42, .78), (.86, 1.12), (1.34, 1.30), (1.70, 1.31), (1.78, 1.13), (1.64, .84), (1.38, .56), (1.04, .36), (.66, .22), (.30, .06)], 0, 'wbR', V(0, 0, 0))
HO = wing([(.30, .16), (.72, .20), (1.08, .06), (1.24, -.22), (1.18, -.52), (.98, -.73), (.89, -.99), (.95, -1.28), (1.14, -1.47), (1.37, -1.49), (1.29, -1.64), (1.03, -1.66), (.81, -1.47), (.70, -1.15), (.62, -.87), (.42, -.68), (.19, -.34), (.07, -.16)], 1, 'waR', V(0, -.01, -.030), 90)
for O_, bn, zo, js in ((FO, 'wbR', V(0, 0, .006), (7, 19, 32, 45, 56)), (HO, 'waR', V(0, -.01, -.022), (8, 18, 27, 38, 57))):  # fine pale veins standing just proud
    for j in js:
        x, y, _ = O_[j]; bow = .05 * np.hypot(x, y); nn = unit(V(-y, x, 0))
        K.hard([wz(x * q + nn[0] * bow * np.sin(np.pi * q), y * q + nn[1] * bow * np.sin(np.pi * q)) + zo for q in (.02, .2, .4, .6, .74)], [.0060, .0040, .0024, .0006], 8, bn, n=20, seg=4)
for O_, bn, zo in ((FO, 'wbR', V(0, 0, 0)), (HO, 'waR', V(0, -.01, -.030))):  # a soft rim of pale gold thread
    K.hard([wz(x, y) + zo for x, y, _ in O_], [.0045, .0055, .0040], 1, bn, n=104, seg=4)
for i in range(70):  # white down where the wings join
    a = R.uniform(-1.0, 1.4); d = V(np.cos(a), np.sin(a), -.1); p = pv + V(*R.normal(size=3)) * .022
    lock(p, V(0, 0, 1), d, R.uniform(.09, .24), .022, 'chest', 4, .06, True, .02, 6)

# ================= eyes: cut like jewels
def jewel(S=512, **_):
    y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; x, y = x / .49, -y / .49 * -1; r = np.hypot(x, y)
    T = y  # image rows run downward, so negative y is the top of the eye
    a = np.arctan2(y, x); c = mix(X('#140a34'), X('#4a1c7c'), smooth(-.45, -.05, T)); c = mix(c, X('#d0408c'), smooth(-.05, .22, T)); c = mix(c, X('#ffb0c8'), smooth(.22, .42, T)); c = mix(c, X('#8af0d0'), smooth(.40, .62, T))
    facet = np.sin(np.floor((a + np.pi) / (np.pi / 7) + (r > .42) * .5) * 37.7 + np.floor(r * 3.4) * 91.3) * 43758.5; facet = facet - np.floor(facet); c = c * (.72 + .60 * facet)[..., None]
    pup = np.hypot(x / .17, y / .36); c = mix(c, X('#0c0420'), smooth(1.15, .8, pup)); halo = smooth(1.9, 1.15, pup) * smooth(1.0, 1.2, pup); c = c + X('#7a3ac0') * halo[..., None] * .35
    c = mix(c, X('#160726'), smooth(.72, .86, r))
    e = c * (.30 + .55 * smooth(.05, .5, T))[..., None] * (smooth(.80, .66, r) * smooth(.9, 1.3, pup))[..., None]
    for X0, Y0, Rr, q in ((-.20, -.20, .105, 1.), (.24, .16, .050, .9), (-.05, -.30, .030, .8)):
        hl = smooth(Rr + .012, Rr - .012, np.hypot(x - X0, y - Y0)) * q; c = mix(c, V(1, 1, 1), hl); e = mix(e, V(.9, .9, .95), hl)
    im = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); return im(c), im(e)
kit.paint_eye2 = jewel; EYE = dict(shape='jewel')

# ================= paint
def down(P, N): return np.c_[P[:, 0] * 0, -np.ones(len(P)), -np.ones(len(P)) * .15]
def skin_paint(P, N):
    q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); x, y, z = q[:, 0], q[:, 1], q[:, 2]; n1, n2 = noise3(P, 9., 3), noise3(P, 80., 3)
    c = mix(PEARL * .80, X('#e9c8e0'), smooth(.45, .70, n1))
    bod = smooth(.135, .10, x) * smooth(1.80, 1.66, y + .10 * np.abs(x) / .1) * smooth(1.18, 1.34, y)  # a silk bodice
    c = mix(c, X('#d86aa0'), bod * .9); c = mix(c, X('#8a5ac8'), bod * smooth(1.60, 1.36, y) * .8)
    c = mix(c, X('#9a5cc0'), smooth(.30, .37, x + .012 * np.sin(y * 90))); c = mix(c, X('#5c3290'), smooth(.42, .56, x)); c = mix(c, GOLD, smooth(.007, .003, np.abs(x + .012 * np.sin(y * 90) - .322)))  # long violet silk gloves
    c = mix(c, X('#b58ae0'), smooth(1.20, .75, y)); c = mix(c, X('#7fd8cc'), smooth(.62, .34, y))
    v = np.abs(x - .048 * np.sin((y - 1.3) * 7.5) ** 2); gl = smooth(.0050, .0022, v) * bod * (z > 0); gl = np.maximum(gl, smooth(.006, .003, np.abs(y - (1.80 - .9 * np.abs(x) - .02))) * (x < .11) * (z > 0))
    c = mix(c, GOLD, gl)
    fh, fid, fe = fur(K, P, N, lambda p: np.full(len(p), .018), down, None, .05); c = c * (1 + (fid - .5) * .18)[:, None]; c = mix(c, c * V(.82, .70, .84), fe * .3)
    glow = np.exp(-(np.linalg.norm((P - core_p) * V(1, .8, 1), axis=1) / .075) ** 2); c = mix(c, X('#ff9cc8'), glow * .6)
    return c * (.93 + .14 * n2)[:, None], fh + gl * .0014 + (n2 - .5) * .0004, np.clip(.62 + .2 * (n2 - .5) - .25 * gl, .1, .9), X('#ff8fc0') * (glow * .5)[:, None] + c * .03

def head_paint(P, s, N):
    q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); hd = (q - K.hc) / HH; x, y, z = hd[:, 0], hd[:, 1], hd[:, 2]; n1, n2 = noise3(P, 14., 3), noise3(P, 120., 2)
    c = mix(PEARL * .84, X('#f4d4e2'), smooth(.42, .70, n1))
    l = (q - EC) @ EF / ER; u, v, w = l[:, 0] / AW, l[:, 1], l[:, 2]; front = w > .05
    arch_u = np.clip(1 - np.clip(u, -1, 1) ** 2, 0, 1); top = HI * arch_u ** .62; bot = -LO * arch_u ** .85
    out_ = np.maximum(v - top, bot - v); out_ = np.maximum(out_, (np.abs(u) - 1) * AW)  # >0 outside the almond
    # tinted lids: lilac above, rose sweeping to the temple
    shade = np.exp(-(np.hypot((u - .25) / 1.55, (v - .50) / .80)) ** 4) * front; c = mix(c, X('#b08ae0'), shade * .85); c = mix(c, X('#e884b4'), np.exp(-(np.hypot((u - 1.15) / .75, (v - .35 - .2 * u) / .42)) ** 2) * front * .9)
    bl = np.exp(-(np.hypot((x - .150) / .060, (y + .085) / .032)) ** 2) * (z > .02); c = mix(c, X('#f29ac0'), bl * .65)
    # kohl lines and the long flick
    upper = smooth(.19, .09, out_ - .08 * smooth(-.2, 1., u)) * (v > top - .25) * front; lower = smooth(.060, .025, out_) * (v <= top - .25) * front * smooth(-.3, .5, u)
    du, dv = u - .93, v - .02; cs, sn = np.cos(.52), np.sin(.52); au, av = du * cs + dv * sn, -du * sn + dv * cs
    flick = smooth(1.15, .85, np.abs(av - .16 * au * au) / (.17 * np.clip(1 - au / .95, 0, 1) + 1e-4)) * (au > -.05) * (au < .95) * front
    tear = smooth(1.15, .85, np.abs(v + .03 + (u + 1.05) * .9) / (.10 * np.clip((u + 1.45) / .5, 0, 1) + 1e-4)) * (u < -.9) * (u > -1.45) * front
    ink = np.clip(np.maximum.reduce([upper, lower * .9, flick, tear]), 0, 1); c = mix(c, X('#2a1248'), ink)
    fine = smooth(.05, .015, np.abs(out_ - .30 - .10 * smooth(-.5, 1, u))) * (v > 0) * (u > -.6) * (u < 1.25) * front * (1 - ink); c = mix(c, GOLD * .9, fine * .8)
    # little petal marks: forehead and cheek
    pet = lambda cx, cy, a, b_, ang: smooth(1.15, .85, np.hypot(((x - cx) * np.cos(ang) + (y - cy) * np.sin(ang)) / a, (-(x - cx) * np.sin(ang) + (y - cy) * np.cos(ang)) / b_))
    mk = np.maximum(pet(.030, .130, .011, .038, -.55), pet(.0, .158, .010, .030, 0)) * (z > .08); c = mix(c, X('#d85a9c'), mk)
    mint = pet(.180, -.090, .026, .0075, .50) * (z > .03); c = mix(c, X('#5cc8a8'), mint)
    nose = smooth(1.15, .85, np.hypot(x / .022, (y + .068 + .25 * x) / .013)) * (z > .24); c = mix(c, X('#c4648c'), nose)
    my = -.118 + .9 * np.clip(x - .012, 0, 1) ** 1.6 * 3.0; mouth = smooth(.0052, .0022, np.abs(y - my)) * (x < .060) * (z > .17); philt = smooth(.0035, .0015, x) * (y < -.078) * (y > -.116) * (z > .2)
    lips = smooth(1.2, .8, np.hypot(x / .024, (y + .128) / .008)) * (z > .19); c = mix(c, X('#e890b4'), lips); c = mix(c, X('#6a1e50'), np.maximum(mouth, philt * .7))
    fz = noise3(P * V(1, .55, 1), 150., 2); calm = 1 - np.clip(ink + mouth + lips + nose, 0, 1); c = c * (1 + (fz - .5) * .30 * calm)[:, None]
    e = c * .05 + X('#d060b0') * (mk * .25)[:, None] + X('#60e0c0') * (mint * .25)[:, None]
    return c, (fz - .5) * .0022 * calm - mouth * .0015, np.clip(.66 - .3 * ink - .25 * nose - .2 * lips, .15, .9), e

def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 9., 3), noise3(P, 90., 3); z0 = n * 0
    if k == 7: return head_paint(P, s, N)
    if k == 1:  # very thin pale gold
        c = mix(X('#d8ac60'), X('#fff0c8'), smooth(.45, .60, noise3(P, 18., 2))); return c, z0, .34 + z0, c * .14
    if k == 2: return np.tile(X('#2a1248'), (len(P), 1)), z0, .35 + z0, np.zeros((len(P), 3))
    if k == 3:  # glowing crown petals
        c = mix(X('#ffd8ec'), X('#f26ab0'), smooth(.12, .50, s)); c = mix(c, X('#a87ae8'), smooth(.50, .76, s)); c = mix(c, X('#70e8c8'), smooth(.76, .98, s)); return c * .9, (n2 - .5) * .001, .45 + z0, c * .42
    if k == 4:  # white moth fur, a breath of rose and lilac at the tips
        fz = noise3(P * V(1, .5, 1), 160., 2); c = mix(X('#a88cc4'), PEARL * .90, smooth(.0, .55, s + (n - .5) * .3)); c = mix(c, X('#f8cce0'), smooth(.55, 1.0, s + (n - .5) * .4)); c = c * (.86 + .28 * fz)[:, None]
        return c, (fz - .5) * .004, .80 + z0, c * .075
    if k == 5:  # soft hands
        c = mix(X('#5c3290'), X('#e87cc0'), smooth(.35, 1.0, s)); return c * (.92 + .16 * n2)[:, None], (n2 - .5) * .001, .6 + z0, c * .03
    if k == 6:  # jewels
        ff = noise3(P, 70., 2); c = mix(X('#ff5aa8'), X('#70f0d0'), smooth(.42, .60, ff)); edge = smooth(.006, .001, ed); c = mix(c, X('#ffffff'), edge * .8); return c, z0, .08 + z0, c * (.65 + .3 * edge)[:, None]
    if k == 8:  # lilac to rose silk fur, stems and little petals
        c = mix(X('#7a50b4'), X('#c878c8'), smooth(.0, .55, s)); c = mix(c, X('#fbd8ec'), smooth(.62, 1., s)); c = c * (.86 + .28 * noise3(P * V(1, .5, 1), 140., 2))[:, None]; return c, (n2 - .5) * .002, .6 + z0, c * .10
    if k == 9:  # feather barbs
        c = mix(X('#f6a8cc'), PEARL * .90, smooth(.0, .35, s)); c = mix(c, X('#b9a0ee'), smooth(.55, .82, s)); c = mix(c, X('#90e8d0'), smooth(.80, 1., s)); return c * (.9 + .2 * n2)[:, None], (n2 - .5) * .001, .6 + z0, c * .13
    return np.tile(PEARL, (len(P), 1)), z0, .5 + z0, np.zeros((len(P), 3))

# ---- the wings and silks
def teardrop(x, y, cx, cy, ang, ln, wd):
    """<1 inside a petal shape: round at the far end, pointed toward the root."""
    c_, s_ = np.cos(ang), np.sin(ang); a = ((x - cx) * c_ + (y - cy) * s_) / ln + .5; v = -(x - cx) * s_ + (y - cy) * c_
    prof = wd * np.clip(a, 1e-4, 1) ** .9 * np.sqrt(np.clip(1 - np.clip(a, 0, 1) ** 2.6, 1e-4, 1)) * 1.55
    return np.abs(v) / prof + np.clip(-a, 0, None) * 40 + np.clip(a - 1, 0, None) * 40
def wing_paint(rg, u, t, P):
    m = len(P); x = np.abs(P[:, 0]) - pv[0]; y = P[:, 1] - pv[1]; q, fine, fine2 = noise3(P, 4., 4), noise3(P, 110., 2), noise3(P, 240., 1)
    a = t + (q - .5) * .20 + .03 * np.sin(u * 23)
    c = mix(X('#f0e2e4'), X('#f6d6de'), smooth(.10, .30, a)); c = mix(c, X('#dc5c9c'), smooth(.34, .56, a)); c = mix(c, X('#7648c0'), smooth(.57, .72, a)); c = mix(c, X('#46c4ac'), smooth(.72, .85, a)); c = mix(c, X('#3c80dc'), smooth(.86, .99, a))
    # soft downy scales in rows
    rad = np.hypot(x, y); ang = np.arctan2(y, x); row = rad / .040; k0 = np.floor(row); col = ang * np.maximum(rad, .2) / .030 + .5 * k0; fx = (col % 1.) - .5; lip = (row % 1.) - .5 * (1 - (2 * fx) ** 2); ridge = smooth(.35, .0, np.abs(lip))
    c = mix(c, c * V(.86, .80, .92), ridge * .45)
    # fine glowing veins that fork once, then again
    ns = 11 if rg == 0 else 10; bend = (q - .5) * .25
    f1 = np.abs(((u * ns + bend) % 1.) - .5); v1 = smooth(.045, .012, f1 + smooth(.62, .10, t) * 0 ) * smooth(.93, .60, t) * smooth(.04, .18, t)
    sp = .5 * smooth(.50, .85, t); f2 = np.minimum(np.abs(((u * ns + bend) % 1.) - .5 - sp), np.abs(((u * ns + bend) % 1.) - .5 + sp)); v2 = smooth(.032, .008, f2) * smooth(.50, .64, t) * smooth(.95, .80, t)
    vein = np.maximum(v1, v2 * .8)
    c = mix(c, X('#fff2fa'), vein * .80)
    bloom = smooth(.50, .0, t); pleat = fold(ang + .07); c = c * (.90 + .17 * pleat)[:, None]  # light and shade down each fold
    c = mix(c, X('#b8f0e8'), smooth(.5, 1., fold(ang - .14)) * smooth(.45, .9, t) * .22)
    e = c * (.025 + .09 * bloom + .04 * smooth(.7, 1., t))[:, None] + X('#fff0f8') * (vein * .08)[:, None]
    def put(mk, colr, glow):
        nonlocal c, e; colr = np.broadcast_to(colr, (m, 3)); c = mix(c, colr, mk); e = e * (1 - mk)[:, None] + colr * (mk * glow)[:, None]
    # one bold petal mark on each wing
    cx, cy, ang_, ln, wd = (1.24, .90, np.arctan2(.86, 1.14), .66, .165) if rg == 0 else (.80, -.42, np.arctan2(-.50, .82), .46, .125)
    d = teardrop(x, y, cx, cy, ang_, ln, wd)
    put(smooth(2.0, 1.25, d) * .75, X('#fdf0f8'), .24)
    put(smooth(1.30, 1.22, d), GOLD, .22); put(smooth(1.17, 1.10, d), X('#fff6fa'), .28)
    cc, ss = np.cos(ang_), np.sin(ang_); al = ((x - cx) * cc + (y - cy) * ss) / ln + .5
    fill = mix(X('#3c1c78'), X('#a8307c'), smooth(.1, .55, al)); fill = mix(fill, X('#ff6aa8'), smooth(.55, .95, al)); inside = smooth(1.02, .94, d); put(inside, fill, .26)
    d2 = teardrop(x, y, cx + cc * ln * .14, cy + ss * ln * .14, ang_, ln * .52, wd * .56); put(smooth(1.04, .94, d2), X('#62e8c8'), .46)
    d3 = teardrop(x, y, cx + cc * ln * .19, cy + ss * ln * .19, ang_, ln * .27, wd * .28); put(smooth(1.06, .92, d3), X('#f4fff8'), .55)
    for k, (f_, side, r_) in enumerate(((-.62, .0, .030), (-.76, .0, .020), (-.87, .0, .012))):  # a falling trail of dew beside it
        put(smooth(1.1, .9, np.hypot(x - (cx + cc * ln * f_), y - (cy + ss * ln * f_)) / r_), X('#fdf4ff'), .5)
    # pearl drops round the margin and a pale edge
    bx = ((u * ns) % 1.) - .5; dot = smooth(1.15, .85, np.hypot(bx / .13, (t - .915) / .020)) * smooth(.06, .14, u); put(dot, X('#fdfaff'), .45)
    edge = smooth(.968, .988, t); put(edge, X('#f6dcf4'), .35)
    glit = smooth(.80, .86, fine) * smooth(.60, .72, fine2) * smooth(.3, .8, t + q - .5); put(glit, X('#ffffff'), .75)
    c = c * (1 + (fine2 - .5) * .18)[:, None]
    return c * .93, ridge * .0012 + vein * .0016, np.clip(.56 - .2 * vein + .1 * (fine - .5), .2, .9), e
def silk_paint(g, u, t, P):
    q, fine, fine2 = noise3(P, 5., 3), noise3(P, 110., 2), noise3(P, 240., 1); a = t + (q - .5) * .14
    if g == 2:  # gown petals: pearl at the waist, rose, lilac, mint at the lip
        c = mix(X('#8a3a80'), X('#e66aa6'), smooth(.02, .24, a)); c = mix(c, X('#fbe4ee'), smooth(.26, .56, a)); c = mix(c, X('#f27cb4'), smooth(.60, .78, a)); c = mix(c, X('#9a72e0'), smooth(.76, .90, a)); c = mix(c, X('#66d8bc'), smooth(.90, 1.0, a))
    else:  # ribbons
        c = mix(X('#f8d4e6'), X('#f27cb4'), smooth(.05, .40, a)); c = mix(c, X('#a27ae6'), smooth(.42, .68, a)); c = mix(c, X('#6fdcc4'), smooth(.68, .86, a)); c = mix(c, X('#64aef2'), smooth(.86, 1.0, a))
    w = u - .5; vein = smooth(.020, .006, np.abs(w)) * smooth(.95, .5, t)
    for s_ in (.16, .31): vein = np.maximum(vein, smooth(.014, .004, np.abs(np.abs(w) - s_ * np.sin(np.pi * np.clip(t * .62 + .08, 0, 1)))) * smooth(.85, .35, t) * .7)
    edge = smooth(.075, .035, np.minimum(u, 1 - u)); c = c * (.93 + .10 * smooth(.45, .10, np.abs(((u * 18) % 1.) - .5)))[:, None]; c = mix(c, X('#fff4fa'), np.maximum(vein * .8, edge * .85))
    glit = smooth(.80, .86, fine) * smooth(.60, .72, fine2) * smooth(.45, .9, t); c = mix(c, X('#ffffff'), glit)
    e = c * (.04 + .06 * smooth(.6, 1., t) + .06 * edge + .5 * glit)[:, None]
    return c, vein * .001 + edge * .0006, .56 + .1 * fine, e

def membranes(paint, bn, bi, pair, _S):
    S_ = tex; rows = {0: (.0, .41), 1: (.41, .39), 2: (.80, .20)}
    VV, FF, UU, WW, AT, base = [], [], [], [], [], 0
    for C, g, wf in MEM:
        n = len(C); U = len(C[0]); v = np.vstack(C); uu = np.repeat(np.linspace(0, 1, n), U); tt = np.tile(np.linspace(0, 1, U), n); W = np.zeros((len(v), len(bn)), np.float32)
        for nm_, w_ in wf(v): W[:, bi[nm_]] += w_
        f = []
        for j in range(n - 1):
            for i in range(U - 1): o = base + j * U + i; f += [[o, o + U, o + 1], [o + U, o + U + 1, o + 1]]
        y0, hgt = rows[g]; uv = np.stack([.006 + uu * .988, y0 + hgt * (.02 + tt * .96)], 1)
        VV.append(v); FF.append(np.array(f)); UU.append(uv); WW.append(W); AT.append(np.c_[v, uu, tt, np.full(len(v), g)]); base += len(v)
    v, f, uv, w, a = np.vstack(VV), np.vstack(FF), np.vstack(UU), np.vstack(WW), np.vstack(AT); w /= w.sum(1, keepdims=True) + 1e-9; n = normals(v, f); O, MK = raster(uv, f.astype(np.int64), a.astype(np.float32), S_); m = MK.astype(bool); q = O[m].astype(float)
    P, u_, t_, g_ = q[:, :3], q[:, 3], q[:, 4], np.round(q[:, 5]).astype(int); col, h_, ro, em = np.zeros((len(q), 3)), np.zeros(len(q)), np.zeros(len(q)), np.zeros((len(q), 3))
    for g in range(3):
        s_ = g_ == g
        if s_.any(): col[s_], h_[s_], ro[s_], em[s_] = wing_paint(g, u_[s_], t_[s_], P[s_]) if g < 2 else silk_paint(g, u_[s_], t_[s_], P[s_])
    H_ = np.zeros((S_, S_)); H_[m] = h_
    def img(a_, lin=False): z = np.zeros((S_, S_, 3)); z[m] = a_; z = bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
    Lv = v * V(-1, 1, 1); wl = np.zeros_like(w)
    for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
    nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8))
    return dict(name='membrane', v=np.vstack([v, Lv]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
K.sheets = [None]; K._sheets = membranes
L.finish(out, skin_paint, hard_paint, None, EYE, tex, res=.0068, tris=13000)
