"""POISON. VENOMARA, the Beautiful Warning. A regal venom salamander: queen's collar of glowing gill-plumes, bold warning marks.
poison.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
name = 'poison'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); K.alive = .5; X = hexc; R_ = np.random.default_rng(7)
GLOW = '#2f6a5a'  # backdrop light
INK, BACK, BELLY, LIME, LIME2, PINK = X('#2a1438'), X('#160a22'), X('#6d3f74'), X('#a6e81c'), X('#e8ff7a'), X('#ff2f92')
EYE = dict(shape='bar', size=.56, tall=.17, iris=1.0, glow=.8, shine=1.0, white='#22061a', ring='#2a0418', top='#a00a5c', low='#ff6ab4', pupil='#0c0210')
b = K.b; B = b.bone
def cap(bn, a, c, ra, rb, k=.04): b.cap(bn, a, c, ra, rb, k)
def ell(bn, c, r, k=.04, R=None): b.ell(bn, c, r, k, R)
def ccap(bn, a, c, ra, rb, k=.006): b.p.append((0, bn, *a, *c, ra, rb, 0, *np.eye(3).ravel(), k, -1))  # carving capsule
# ================= skeleton: low, wide, front end raised
HIP, SPN, CHS, NCK = V(0, .40, -.46), V(0, .47, -.12), V(0, .60, .24), V(0, .78, .45); hc = V(0, 1.10, .68); HS = 1.16; K.hc, K.H, K.nb = hc, .72, NCK; H = K.H
TL = [V(0, .37, -.80), V(0, .29, -1.28), V(0, .22, -1.77), V(0, .18, -2.26), V(0, .18, -2.74), V(0, .21, -3.16)]; K.tail = TL; K.G, K.L, K.leg = .26, .45, .5
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPN); B('chest', 'spine', CHS); B('neck', 'chest', NCK); B('head', 'neck', hc + V(0, -.11, -.12)); B('jaw', 'head', hc + V(0, -.10, -.02))
p = 'hips'
for i in range(5): p = B(f'tail{i}', p, TL[i])
SH, EL, WR, HD = V(.20, .57, .28), V(.56, .40, .16), V(.54, .13, .42), V(.56, .065, .50)
HP, KN, AN, FT = V(.17, .40, -.46), V(.52, .37, -.25), V(.52, .11, -.54), V(.55, .055, -.47)
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1); B('fa' + c, 'chest', SH * m); B('fb' + c, 'fa' + c, EL * m); B('fc' + c, 'fb' + c, WR * m); B('ba' + c, 'hips', HP * m); B('bb' + c, 'ba' + c, KN * m); B('bc' + c, 'bb' + c, AN * m)
# ================= trunk, neck, tail: broad and soft
ell('chest', [0, .60, .24], [.27, .22, .30], .12); ell('spine', [0, .47, -.12], [.245, .185, .34], .14); ell('hips', [0, .42, -.46], [.215, .175, .27], .12)
ell('spine', [0, .40, -.06], [.21, .15, .30], .12)
cap('chest', [0, .66, .34], [0, .80, .47], .21, .165, .10); cap('neck', NCK, [0, .93, .56], .165, .135, .08); cap('neck', [0, .93, .56], hc + V(0, -.07, -.08), .135, .15, .07)
ell('neck', [0, .76, .55], [.125, .15, .11], .09)
b.chain(['hips', 'tail0', 'tail1', 'tail2', 'tail3', 'tail4'], [V(0, .41, -.52)] + TL, [.19, .158, .125, .096, .068, .042, .016], .09)
ell('chest', [.17, .66, .24], [.12, .12, .15], .07, rot(0, 0, -20)); ell('hips', [.15, .45, -.45], [.11, .11, .16], .06)
# ================= arms: elbows out, forearms down
ell('faR', lerp(SH, EL, .18), [.145, .100, .125], .08, rot(0, 0, -22)); cap('faR', SH, lerp(SH, EL, .55), .115, .098, .06); cap('faR', lerp(SH, EL, .45), EL, .098, .064, .035); ell('faR', lerp(SH, EL, .5) + V(0, .025, -.02), [.13, .06, .07], .04, rot(0, 12, -24))
ell('fbR', EL, [.070] * 3, .025); ell('fbR', lerp(EL, WR, .26) + V(.008, 0, .008), [.078, .105, .082], .04, rot(32, 0, -4)); cap('fbR', EL, WR, .064, .042, .025); ell('fcR', WR, [.048, .042, .048], .02); cap('fcR', WR, HD, .044, .050, .025)
ell('baR', lerp(HP, KN, .40), [.20, .115, .140], .09, rot(0, 30, -5)); cap('baR', lerp(HP, KN, .4), KN, .105, .070, .04); ell('bbR', KN, [.070] * 3, .025); ell('bbR', lerp(KN, AN, .28), [.070, .090, .095], .035, rot(-45, 0, 0)); cap('bbR', KN, AN, .062, .040, .025); ell('bcR', AN, [.045] * 3, .02); cap('bcR', AN, FT, .042, .048, .02)
# ================= hands and feet: long fingers, round pads
PADS = []
def hand(bn, c, angs, lens):
    ell(bn, c + V(0, -.012, 0), [.072, .040, .070], .03)
    for i, (a, l) in enumerate(zip(angs, lens)):
        a = np.radians(a); d = V(np.sin(a), 0, np.cos(a)); k1 = c + d * l * .48 + V(0, .068 - c[1], 0); e = c + d * l + V(0, -c[1] + .034, 0)
        cap(bn, c + d * .03, k1, .032, .022, .014); cap(bn, k1, e, .022, .019, .008); ell(bn, k1, [.024] * 3, .008); PADS.append((bn, e, d, .040 if i else .036))
hand('fcR', HD, [-38, 0, 38, 82], [.17, .23, .22, .17]); hand('bcR', FT, [-20, 18, 56, 100], [.15, .20, .21, .15])
for bn, e, d, r in PADS:
    t = np.linspace(-1, 1, 10); K.hard(e + d * (t * r * 1.15)[:, None], np.sqrt(np.clip(1 - t * t, .006, 1)) * r, 3, bn, n=10, seg=12)
    v, f, s = K.parts[-1][0]; v[:, 1] = e[1] + (v[:, 1] - e[1]) * .72
# ================= head: broad, smooth, amphibian dragon
def hp_(c): return hc + V(*c) * HS
def he(bn, c, r, k=.05, R=None): ell(bn, hp_(c), np.array(r) * HS, k, R)
def hcap(bn, a, c, ra, rb, k=.04): cap(bn, hp_(a), hp_(c), ra * HS, rb * HS, k)
he('head', (0, .0, -.02), [.205, .135, .19], .06)
he('head', (0, -.036, .14), [.222, .080, .225], .06)
he('head', (0, -.036, .34), [.118, .056, .135], .05)
hcap('head', (0, .070, .02), (0, -.002, .43), .052, .026, .045)
he('head', (.150, -.050, -.01), [.100, .095, .125], .05)
he('jaw', (0, -.112, .12), [.208, .052, .230], .035)
he('jaw', (0, -.106, .32), [.104, .036, .115], .03)
he('jaw', (.125, -.105, .0), [.090, .075, .115], .04)
hcap('jaw', (0, -.14, .02), (0, -.16, -.10), .10, .09, .07)
he('head', (.128, .082, .085), [.082, .080, .094], .032)
hcap('head', (.050, .128, .175), (.180, .148, .060), .018, .027, .020); hcap('head', (.180, .148, .060), (.210, .088, -.06), .025, .012, .03)
b.cut('head', hp_((.046, -.006, .452)), [.018, .011, .024], .008, rot(0, -30, -20))
PHI = np.radians([0, 20, 40, 60, 80, 96, 110, 122]); MY = np.array([-.095, -.098, -.097, -.088, -.070, -.045, -.014, .018]) * HS; ZC = hc[2] + .08 * HS
def lip(phi): return K.on(V(0, hc[1] + np.interp(phi, PHI, MY), ZC), V(np.sin(phi), 0, np.cos(phi)))
def my(P): phi = np.arctan2(np.abs(P[:, 0]), P[:, 2] - ZC); return hc[1] + np.interp(phi, PHI, MY)
K.my = my
LP = [lip(a) for a in np.linspace(0, PHI[-1], 22)]
p_, n_ = LP[-1]; ell('head', p_ + V(0, .018, -.012), [.020, .023, .025], .02)
d_ = unit(V(.60, .17, .78)); p_, _ = K.on(hp_((.140, .100, .122)) - d_ * .08, d_); ER = .080 * HS; EC = p_ - d_ * ER * .50
right = unit(np.cross(V(0, 1, 0), d_)); up0 = np.cross(d_, right); T_ = np.radians(15); el_ = right * np.cos(T_) + up0 * np.sin(T_); eu = up0 * np.cos(T_) - right * np.sin(T_)
b.cut('head', EC, [ER * .97] * 3, .012); K.eyes.append((EC, ER, unit(d_ + V(0, 0, .45)), 1.)); K.ec, K.er = EC, ER; K.eR = np.stack([el_, eu, d_], 1)
def lid(axis, half, rad, mat=5, nu=22, na=40):
    a = unit(axis); u = unit(np.cross(a, V(0, 0, 1))); w = np.cross(a, u); al = np.linspace(.02, 1, nu) * np.radians(half); ph = np.linspace(0, 2 * np.pi, na + 1)[:-1]
    d = np.cos(al)[:, None, None] * a + np.sin(al)[:, None, None] * (np.cos(ph)[None, :, None] * u + np.sin(ph)[None, :, None] * w); q_ = al / al[-1]; rr = ER * rad * (1 + .08 * smooth(.76, .90, q_) - .12 * smooth(.92, 1., q_)); v = (EC + d * rr[:, None, None]).reshape(-1, 3); f = []
    for i in range(nu - 1):
        for j in range(na): k = (j + 1) % na; p1, q1, m1, o1 = i * na + j, i * na + k, (i + 1) * na + j, (i + 1) * na + k; f += [[p1, m1, q1], [q1, m1, o1]]
    f = np.array(f); n_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    if ((v[f].mean(1) - EC) * n_).sum() < 0: f = f[:, ::-1]
    K.parts.append(((v, f, np.repeat(q_, na)), mat, 'head', True))
lid(eu - d_ * .04, 80, 1.13); lid(-eu - d_ * .10, 64, 1.09, 9)
p_, n_ = lip(np.radians(30)); K.hard([p_ + V(0, .012, 0) - n_ * .012, p_ + n_ * .010 + V(0, -.010, 0), p_ + n_ * .007 + V(0, -.034, 0)], [.011, .008, .001], 2, 'head', False, n=10, seg=8, up=(0, 0, 1))
def hf(pts, wid, mat=1, flat=.45): fin([hp_(q) for q in pts], np.array(wid) * HS * 1.22, 'head', mat, flat, (0, 1, 0), True, 20, 10)
def nose(z_, h_):
    p_ = K.top(hp_((0, 0, z_)), V(0, 1, 0), .3); fin([p_ - V(0, .03, -.01), p_ + V(0, h_ * .35, -.012), p_ + V(0, h_ * .65, -h_ * .8)], [h_ * .30, h_ * .26, .002], 'head', 1, .4, (1, 0, 0), False, 12, 8)
nose(.35, .075); nose(.26, .105); nose(.16, .13)
hf([(.135, .140, .090), (.185, .225, .035), (.250, .300, -.09), (.300, .420, -.25)], [.036, .032, .019, .002])
hf([(.182, .125, .035), (.250, .170, -.04), (.292, .175, -.13), (.328, .210, -.21)], [.025, .022, .012, .002])
# ================= toxin sacs
SACS = []
def sac(bn, o, d, r, sink=.45, mirror=True):
    p, n = K.on(o, d, 1.0); r = np.asarray(r, float); c = p - n * r[2] * sink; t = np.linspace(-1, 1, 18); u = unit(np.cross(V(1, 0, 0), n)) if abs(n[0]) < .9 else unit(np.cross(V(0, 1, 0), n)); w = np.cross(n, u)
    K.hard(c + u * (t * r[1])[:, None], np.sqrt(np.clip(1 - t * t, .003, 1)), 7, bn, mirror, n=18, seg=20, up=tuple(n))
    v, f, s = K.parts[-1][0]; d_ = v - c; a_ = d_ @ u; rest = d_ - a_[:, None] * u; v[:] = c + u * a_[:, None] + w * (rest @ w * r[0])[:, None] + n * (rest @ n * r[2])[:, None]
    SACS.append((c, r.max()))
    A_ = np.linspace(0, 2 * np.pi, 15); ring = [c + w * np.cos(a) * r[0] * 1.03 + u * np.sin(a) * r[1] * 1.03 + n * r[2] * .25 for a in A_]
    for i in range(14): cap(bn, ring[i], ring[i + 1], .009, .009, .030)
sac('neck', V(0, .82, .46), V(0, -.20, 1.), [.130, .135, .095], .52, mirror=False)
sac('chest', V(.02, .60, .28), V(1.0, .55, .30), [.090, .112, .078], .52)
# ================= gill plumes: the queen's collar, four a side
PL = []
def plume(i, th, l, back):
    th = np.radians(th); d = unit(V(np.sin(th), np.cos(th), -back)); o = V(0, hc[1] - .03, hc[2] - .15)
    p0 = o + V(np.sin(th) * .17, np.cos(th) * .11, -.02 - .012 * i)
    up = unit(V(0, 1, 0) - d * d[1]); fwd = unit(V(0, 0, 1) - d * d[2])
    P = [p0 - d * .08, p0 + d * l * .34 - fwd * l * .07, p0 + d * l * .70 - fwd * l * .04 + up * l * .03, p0 + d * l * .93 + fwd * l * .08 + up * l * .07, p0 + d * l * .99 + fwd * l * .19 + up * l * .06]
    C = catmull(P, 40); PL.append((p0, C, l, d))
    K.hard(P, [.046, .040, .028, .015, .005], 8, 'head', n=26, seg=10, up=(0, 0, 1))
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N_ = 12
    for j in range(N_):
        t = .30 + .70 * j / (N_ - 1); tg = T[int(t * 39)]; sd = unit(np.cross(tg, V(0, 0, 1)))
        for s_ in (-1, 1):
            t2 = min(1., t + (.022 if s_ > 0 else 0)); k = int(t2 * 39); env = (.35 + .65 * np.sin(np.pi * np.clip((t - .18) / .90, 0, 1)) ** .75); ln = l * .25 * env * R_.uniform(.86, 1.12)
            a = np.radians(lerp(62, 24, smooth(.55, 1., t))); e = unit(tg * np.cos(a) + sd * s_ * np.sin(a) + V(0, 0, R_.uniform(-.14, .14)))
            r0 = C[k]; p1 = r0 + e * ln * .5 + tg * ln * .03; p2 = r0 + e * ln * .92 + tg * ln * .24 + V(0, -.09, .05) * ln
            K.parts.append((flatten(sweep([r0, p1, p2], np.array([.016, .029, .004]) * (.55 + .5 * env), n=9, seg=6, up=(0, 0, 1)), .32), 4, 'head', True))
    e = C[-1]; fin([e - T[-1] * .03, e + T[-1] * .035, e + T[-1] * .09 + V(0, -.012, 0)], [.014, .028, .002], 'head', 4, .4, (0, 0, 1), True, 9, 6)
for i, (th, l, bk) in enumerate(((18, .60, .42), (49, .76, .34), (81, .70, .30), (113, .52, .34))): plume(i, th, l, bk)
def stalk_pts(i, upto): p0, C, l, d = PL[i]; return [C[int(t * 39)] + V(0, 0, -.014) for t in np.linspace(0.02, upto, 6)]
K.sheet([stalk_pts(0, .48), stalk_pts(1, .54), stalk_pts(2, .52), stalk_pts(3, .48)], ['head'] * 4, sag=.04, scallop=.36, region=1, U=24, K=12, bow=(0, 0, -1), end=1.)
# ================= tail fin: tall and soft
def tbone(z): return f'tail{max(0, min(4, sum(z < q[2] for q in TL[:5]) - 1))}' if z < TL[0][2] else 'hips'
def fin_strip(zs, hs, region, lean=.55, x=.004, down=False, ripple=.0):
    cur, bn = [], []
    for j, (z, hh) in enumerate(zip(zs, hs)):
        o = V(0, np.interp(z, [-3.16, -2.74, -2.26, -1.77, -1.28, -.80, -.46, -.12, .24, .45], [.20, .17, .17, .21, .28, .37, .42, .47, .60, .76]), z); U_ = V(0, -1 if down else 1, 0); s_ = K.top(o, U_, .5)
        base = s_ - U_ * .02; wav = ripple * np.sin(j * 1.9)
        cur.append([base + V(x, 0, 0), base + U_ * hh * .42 + V(x + wav * .4, 0, -hh * lean * .20), base + U_ * hh * .78 + V(x + wav, 0, -hh * lean * .55), base + U_ * hh + V(x + wav * .5, 0, -hh * lean)]); bn.append(tbone(z))
    K.sheet(cur, bn, sag=0., scallop=.07, region=region, U=18, K=7, end=1.)
zs = [-.70, -1.01, -1.32, -1.63, -1.94, -2.25, -2.56, -2.86, -3.16]
fin_strip(zs, [.01, .15, .29, .39, .43, .42, .38, .31, .23], 0, ripple=.022)
fin_strip([-1.05, -1.40, -1.75, -2.10, -2.45, -2.80, -3.12], [.0, .05, .075, .08, .085, .09, .08], 0, down=True)
def tip_fan():
    o = TL[-1] + V(0, 0, .12); cur = []
    for a, l in ((100, .34), (68, .45), (36, .52), (6, .48), (-24, .36), (-52, .22)):
        a = np.radians(a); d = V(0, np.sin(a), -np.cos(a)); cur.append([o + V(.004, 0, 0), o + d * l * .4 + V(.004, 0, 0), o + d * l * .75 + V(.012, 0, 0), o + d * l + V(.004, 0, 0)])
    K.sheet(cur, ['tail4'] * 6, scallop=.18, region=0, U=18, K=6, end=1.)
tip_fan()
# ================= paint
TOP = lambda x, z: K.top(V(x, .5, z), V(0, 1, 0), .6)
MARK = []  # (centre, radii, spot radius)
def mk(c, r, spot=0.): MARK.append((np.asarray(c, float), np.asarray(r, float), spot))
mk(hp_((0, .12, .10)), [.045, .10, .19])                                   # forehead drop
mk(TOP(.12, .08), [.17, .18, .19], .058); mk(TOP(.04, -.36), [.19, .17, .17], .062)
mk(lerp(SH, EL, .60) + V(0, .09, 0), [.14, .12, .12], .040)
mk(lerp(HP, KN, .55) + V(0, .11, 0), [.17, .14, .13], .052)
for z_, w_ in ((-1.08, .13), (-1.82, .13), (-2.56, .10)): mk((0, np.interp(z_, [-3.16, -2.26, -1.28, -.46], [.22, .21, .34, .5]) + .06, z_), [.30, .19, w_])
def marks(P):
    q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); w = np.stack([noise3(P + o, 7., 2) for o in (0., 5.3, 11.1)], 1) - .5; q = q + w * .06
    d = np.full(len(P), 9.); sp = np.full(len(P), 9.)
    for c, r, s_ in MARK:
        e = (np.linalg.norm((q - c) / r, axis=1) - 1) * r.min(); d = np.minimum(d, e)
        if s_: sp = np.minimum(sp, np.linalg.norm((q - c - V(.012, 0, -.01)) * V(1, .5, 1), axis=1) - s_)
    return np.maximum(d, -sp)
def skin_paint(P, N):
    n1, n2, n3 = noise3(P, 3.2, 3), noise3(P, 28., 3), noise3(P + 5, 90., 2); x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; Q = np.c_[x, y, z]
    c = mix(INK, BACK, np.clip(smooth(.0, .9, N[:, 1]) + (n1 - .5) * .5, 0, 1))
    c = mix(c, X('#3d1c52'), smooth(.45, .75, noise3(P + 2, 5., 3)) * .55)
    under = smooth(.15, -.65, N[:, 1] + (n1 - .5) * .25); front = smooth(.3, .85, N[:, 2]) * smooth(.22, .12, x) * smooth(.45, .60, y) * smooth(1.00, .92, y)
    bel = np.clip(under + front, 0, 1); c = mix(c, BELLY, bel * .85)
    ro = .34 + .2 * n2; h = (smooth(.55, .8, noise3(P, 55., 2)) - .3) * .0010 * (1 - bel * .5); g = np.zeros(len(P))
    cre = smooth(.85, 1.0, np.sin((y + z * .75) * 110 + n1 * 4)) * front
    neck = np.exp(-(((y - .88) / .09) ** 2 + ((z - .50) / .15) ** 2)); el = np.exp(-(np.linalg.norm(Q - EL, axis=1) / .09) ** 2); kn = np.exp(-(np.linalg.norm(Q - KN, axis=1) / .09) ** 2); wr = np.exp(-(np.linalg.norm(Q - WR, axis=1) / .065) ** 2)
    fold = smooth(.6, 1.0, np.sin((y + z * .35) * 170 + n1 * 5)) * np.clip(neck * 1.2, 0, 1) + smooth(.6, 1.0, np.sin((x * .8 + y) * 210 + n1 * 5)) * np.clip(el + kn + wr, 0, 1)
    h = h - .0038 * fold - .002 * cre; c = c * (1 - .24 * np.clip(fold + cre * .5, 0, 1))[:, None]
    c = mix(c, X('#5c1c58'), np.clip(el + kn + wr, 0, 1) * .4)
    mot = smooth(.56, .70, noise3(P + 4, 17., 3)) * (1 - bel); c = mix(c, X('#0d0414'), mot * .45); pale = smooth(.66, .78, noise3(P + 8, 34., 2)) * smooth(.45, .6, n1); c = mix(c, X('#6a3a86'), pale * .4); h = h + pale * .0009 + (n3 - .5) * .0012
    # warning marks: big, few, crisp
    d = marks(P); m = smooth(.004, -.004, d); halo = smooth(.040, .028, d) * (1 - m)
    lc = mix(LIME, LIME2, smooth(-.02, -.10, d) * .5 + (n2 - .5) * .2); lc = mix(lc, X('#3f9a10'), smooth(-.022, .0, d) * .55)
    c = mix(c, X('#06020a'), halo * .92); c = mix(c, lc, m); ro = np.where(m > .5, .2, ro); h = h * (1 - m * .75) + m * .0022
    g = m * .07
    for bn, e, dd, r in PADS: t = np.exp(-(np.linalg.norm(Q - e, axis=1) / .055) ** 2); c = mix(c, LIME * .5, t * .7)
    for sc_, r in SACS:
        dl = np.linalg.norm(Q - sc_, axis=1); sp = np.exp(-((dl - r * .85) / (r * .50)) ** 2); c = mix(c, X('#0c0414'), sp * .7)
    # lips: one clean smiling line
    head = smooth(hc[2] - .10, hc[2] - .03, z) * smooth(hc[1] - .24, hc[1] - .16, y); phi = np.arctan2(x, z - ZC); dy = y - my(Q) + (n2 - .5) * .002; tp = 1 - .6 * smooth(1.8, 2.15, phi); in_ = smooth(2.2, 2.05, phi) * head
    jawp = smooth(.0, -.02, dy) * smooth(hc[1] - .20, hc[1] - .13, y) * head * smooth(hc[2] - .06, hc[2] + .02, z); c = mix(c, X('#8a4c96'), jawp * .85)
    lipm = smooth(.016, .011, np.abs(dy - .006) / tp) * in_; ins = smooth(.008, .004, np.abs(dy + .004) / tp) * in_
    c = mix(c, PINK * .8, lipm); c = mix(c, X('#1a020a'), ins); h = h - ins * .004 + lipm * (1 - ins) * .002
    ro = np.where(lipm > .5, .2, ro); g = g + lipm * (1 - ins) * .05
    c = mix(c, X('#4c2468'), head * (1 - jawp) * (1 - lipm) * (1 - m) * .45)
    # eye shadow with a lime liner and a wing
    de = np.linalg.norm(Q - EC, axis=1) / K.er; c = mix(c, X('#06020a'), smooth(1.45, 1.1, de) * .6)
    wing = smooth(.022, .009, seg_d(Q, EC + V(.050, -.012, -.050), EC + V(.085, .010, -.190))[1]); lm = wing; c = mix(c, LIME, lm); g = np.maximum(g, lm * .22)
    return c * (.95 + .10 * n3)[:, None], h, np.clip(ro, .08, .9), mix(LIME, PINK, lipm * (1 - ins)) * g[:, None]
def near_plume(q):
    dr = np.full(len(q), 9.); tt = np.zeros(len(q))
    for p0, C, l, d in PL: a, i = cKDTree(C).query(q); m = a < dr; dr[m] = a[m]; tt[m] = i[m] / 39.
    return tt
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 9., 3), noise3(P, 70., 3); q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); O = np.zeros((len(P), 3)); one = np.ones(len(P))
    if k == 4:  # gill filaments: plum at the root, hot pink glowing tips
        tt = near_plume(q)
        c = mix(X('#1e0a30'), X('#4c1668'), smooth(.1, .55, s)); c = mix(c, X('#a81a74'), smooth(.45, .75, s + (tt - .6) * .3)); c = mix(c, PINK, smooth(.70, .90, s + (tt - .6) * .35 + (n2 - .5) * .1)); c = mix(c, X('#ffa0d0'), smooth(.92, 1.0, s) * smooth(.4, .8, tt))
        g = smooth(.70, .98, s + (tt - .6) * .4)
        return c * (.92 + .16 * n)[:, None], (n2 - .5) * .0015, .45 * one, c * (g * .48 + .03)[:, None]
    if k == 8:  # plume stalks
        tt = near_plume(q)
        c = mix(INK, X('#4a1660'), smooth(.1, .55, tt)); c = mix(c, PINK, smooth(.78, .98, tt))
        return c, (n2 - .5) * .001, .35 * one, PINK * (smooth(.66, 1., tt) * .38)[:, None]
    if k == 3:  # toe pads
        c = mix(X('#4f8a10'), LIME, smooth(-.2, .9, N[:, 1])); c = c * (.9 + .2 * n)[:, None]; return c, (n2 - .5) * .001, .22 * one, c * .10
    if k == 7:  # toxin sacs: thin skin with light inside, veined
        dd = np.full(len(P), 9.); cc = np.zeros((len(P), 3))
        for c_, r in SACS: a = np.linalg.norm(q - c_, axis=1); m = a < dd; dd[m] = a[m]; cc[m] = c_
        d_ = q - cc; d_ /= np.linalg.norm(d_, axis=1, keepdims=True) + 1e-9
        core = np.clip(1 - np.linalg.norm(d_ - unit(V(.35, -.25, .9)), axis=1) / 1.3, 0, 1)
        w = np.stack([noise3(P + o, 9., 2) for o in (0., 5., 9.)], 1) - .5
        vein = smooth(.065, .012, np.abs(noise3(P + w * .07, 13., 3) - .5)); bub = smooth(.73, .80, noise3(P + 3, 30., 2))
        c = mix(X('#326e06'), LIME, smooth(.0, .55, core + (n - .5) * .5)); c = mix(c, LIME2, smooth(.45, .95, core)); c = mix(c, X('#4f9410'), vein * .35); c = mix(c, X('#f6ffc8'), bub * .7)
        e = c * (.14 + .55 * core ** 1.4 + bub * .3)[:, None] * (1 - .3 * vein)[:, None]
        return c * .85, -vein * .0015 + bub * .001, .14 * one, e
    if k == 1:  # brow horns: ink to lime
        c = mix(INK, X('#5a3060'), smooth(.1, .5, s)); c = mix(c, LIME, smooth(.55, .92, s)); return c, (n2 - .5) * .001, .3 * one, LIME * (smooth(.75, 1., s) * .2)[:, None]
    if k == 5:  # heavy eyelids
        c = mix(BACK, INK * 1.25, smooth(.2, .8, s + (n - .5) * .3)); cre_ = smooth(.7, 1., np.sin(s * 22)) * smooth(.3, .5, s) * smooth(.8, .7, s); c = c * (1 - .3 * cre_)[:, None]; edge = smooth(.87, .91, s); c = mix(c, LIME, edge)
        return c, -cre_ * .002 + (n2 - .5) * .001, .42 * one, LIME * (edge * .22)[:, None]
    if k == 9:  # lower lids
        c = mix(BACK, INK * 1.4, smooth(.2, .9, s)); c = mix(c, X('#8a4c96'), smooth(.86, .93, s)); return c, (n2 - .5) * .001, .42 * one, O
    return X('#fff2d8') * one[:, None], n * 0, .2 * one, O
def sheet_paint(r, u, t, n, P):
    r, u, t, n = [np.broadcast_to(np.asarray(a), (len(P),)) for a in (r, u, t, n)]; w, w2 = noise3(P, 7., 3), noise3(P, 60., 2)
    f = (u * n) % 1.; collar = r == 1
    # collar: ink to magenta membrane, one lime drop between each pair of stalks
    c1 = mix(X('#220a32'), X('#6a1668'), smooth(.15, .85, t + (w - .5) * .3))
    dd_ = np.hypot((f - .5) / .19, (t - .66) / .18); drop = smooth(1.05, .92, dd_); edge1 = smooth(.89, .95, t)
    c1 = mix(c1, X('#07020c'), smooth(1.55, 1.3, dd_)); c1 = mix(c1, LIME, np.maximum(drop, edge1)); e1 = LIME * (drop * .22 + edge1 * .28)[:, None]
    # tail fin: ink membrane, a broad lime band that waves, dark eyes in it
    c2 = mix(X('#1c0a2a'), X('#43185c'), smooth(.2, .9, t + (w - .5) * .3))
    ray = smooth(.20, .06, np.abs(((u * n * 2) % 1.) - .5)); c2 = c2 * (1 - .18 * ray)[:, None]
    wave = .72 + .16 * np.sin(u * 17 + 1.0)
    band_ = smooth(.0, .035, t - wave)
    c2 = mix(c2, X('#06020a'), smooth(.0, .02, t - wave + .08) * (1 - band_))
    c2 = mix(c2, mix(X('#5aae0e'), LIME, smooth(.0, .25, t - wave)), band_)
    c2 = mix(c2, X('#06020a'), smooth(1.1, .9, np.hypot((((u * 5) % 1.) - .5) / .17, (t - .90) / .055)) * band_)
    e2 = LIME * (band_ * .07)[:, None]
    c = np.where(collar[:, None], c1, c2); e = np.where(collar[:, None], e1, e2)
    return c * (.93 + .14 * w2)[:, None], ray * .0008, .35 + 0 * w, e
L.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex, res=.009, tris=44000)
