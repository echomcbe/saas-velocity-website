"""LEAF. THE VANISHING GROVE. Lynx-stag-dragon trickster: blossom-tree antlers, carved wood-and-gold mask,
layered leaf cloak, bark hide with gold inlay, glowing sap at the chest, long fern tail.
leaf.py out.glb [tex]"""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
name = 'leaf'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc; rng = np.random.default_rng(11)
GLOW = '#4f9a7c'  # backdrop light
GOLD, GOLD_HI, SAP = X('#c8952f'), X('#ffe39a'), X('#b9f01c')
EYE = dict(shape='slit', size=.13, tall=.92, iris=.98, glow=1.35, shine=.5, white='#08060a', ring='#3a1200', top='#ff8a00', low='#ffe63a')
# ================= body
S, Lb, G = 1.38, .50, .215
TC = [V(0, S + .02, -Lb * 1.40), V(0, S - .10, -Lb * 1.40 - .36), V(0, S - .08, -Lb * 1.40 - .76), V(0, S + .12, -Lb * 1.40 - 1.10), V(0, S + .42, -Lb * 1.40 - 1.34), V(0, S + .60, -Lb * 1.40 - 1.64)]
NC, T = beast(S, Lb, G, neck=[(0, S + .02, Lb * .86), (0, S + .27, Lb * 1.34), (0, S + .58, Lb * 1.46), (0, S + .66, Lb * 1.88)], leg=.82, paw=.086, toes=3, tail=TC, tr=(.062, .046, .032, .022, .010), neck_r=(.90, .60, .44, .42), tuck=.26, ribs=.013, cut_=1.15, deep=1.10, wide=.92)
K.b.cut('spine', [0, S - G * .86, -Lb * .22], [G * 1.1, G * .50, Lb * .56], .10)  # greyhound waist
K.parts[:] = [(q, 4 if m == 2 else m, b, mir) for q, m, b, mir in K.parts]  # claws: dark horn, gold tips
# ================= face
poly_ = poly
def narrow(b, h, m_):
    for z, x, r in ((.40, .150, .075), (m_ - .02, .120, .075), (m_ + .08, .100, .075)): b.cut('head', h(x, -.055, z), np.array([r, .17, .12]) * K.H, .05 * K.H); b.cut('jaw', h(x + .028, -.19, z), np.array([r, .11, .12]) * K.H, .05 * K.H)
def mask2(at, H, style='full', ml=.86, mw=.54, mh=.92, crests=(), th=.026, beak=0., slit_=(.120, .027), jaw=1.1, tilt=27, cheek=.74, smile=-1, fangs=((.36, .10, 0), (.22, .055, 0), (.44, .080, 1), (.30, .05, 1)), eye2=None, bones=True, fw=1., sculpt=None, res=.0058, tris=9000):
    K.H, K.hc = H, np.asarray(at, float); b, h = K.b, K.h; bones and (b.bone('head', 'neck', h(0, -.10, -.12)), b.bone('jaw', 'head', h(0, -.13, .03))); K.head(ml=ml, mw=mw, mh=mh, cheek=cheek, brow=.8, chin=jaw, smile=smile, cran=(.232, .220, .285), nose=.6); m_ = .20 + .30 * ml; narrow(b, h, m_); Ah = b.arrays(); op = []
    if eye2: K.eye(bulge=.80, **eye2['eye']); op.append((K.ec, K.eR, eye2['slit']))
    K.eye(at=(.135, .018, .205), look=(.55, .06, .84), size=max(.095, slit_[0] * .80), upper=52, lower=54, tilt=tilt, bulge=.80); op.append((K.ec, K.eR, slit_)); K.op = op
    def m(q):
        p = lambda a, c, ra, rb, k=.03: q.cap('head', h(*a), h(*c), ra * H, rb * H, k * H); p((0, .080, .27), (0, -.012, m_), .056, .028)
        if style in ('full', 'jag'): p((0, -.015, m_ + .01), (0, -.115 - .05 * beak, m_ + .06 + .12 * beak), .050, .008, .025)
        p((.035, .062, .360), (.210, .175, .150), .036, .046, .03)
        for a, c, ra in crests: p(a, c, ra, .003)
        if sculpt: sculpt(q, p)  # p(a, b, ra, rb, blend) adds a tapered ridge in head units; q.cut(...) carves
        for c_, R_, sl in op: q.cut('head', c_ + R_[:, 2] * .05 * H, np.array([sl[0], sl[1], .20]) * H, .004 * H, R_)
    K.shell(m, 'head', None, res=res * max(1, H / .8), tris=tris, under=Ah, skinned=(th * H, lambda P: poly(((P - K.hc) / H)[:, 2], ((P - K.hc) / H)[:, 1], OUTL[style](m_)) * H, .02))
    for z, L2, up_ in fangs: zz = .16 + z * ml; y = K.my(h(0, 0, zz)[None])[0]; g = -1 if not up_ else 1; p, nn = K.on(V(0, y - g * .025 * H, h(0, 0, zz)[2]), V(1, 0, 0)); K.hard([p - nn * .012 * H, p + nn * .010 * H + V(0, g * L2 * .45, 0) * H, p + nn * .003 * H + V(0, g * L2, -.02 * (L2 > .15)) * H], np.array([.015, .012, .001]) * H * fw * (1 + 2 * max(0, L2 - .1)), 2, 'jaw' if up_ else 'head', n=14, seg=10, up=(0, 0, 1))
H = .96
OUTL['grove'] = lambda m: [(m + .12, -.075), (m - .02, -.070), (.40, -.052), (.30, -.085), (.22, -.070), (.12, -.135), (-.06, -.215), (-.05, -.115), (-.22, -.085), (-.06, -.005), (-.05, .050), (-.27, .130), (-.09, .165), (-.25, .315), (-.01, .300), (.12, .345), (.24, .240), (m - .05, .155), (m + .13, .045)]
def sculpt(q, p):
    p((.000, .100, .215), (0, .030, .500), .020, .010, .012); p((.050, .085, .270), (.040, .002, .490), .017, .007, .012)
    p((.028, .075, .300), (.130, .112, .225), .020, .030, .016); p((.130, .112, .225), (.265, .185, .040), .032, .020, .018); p((.265, .185, .040), (.300, .300, -.175), .022, .003, .016)
    p((.085, -.060, .340), (.185, -.085, .120), .014, .024, .016); p((.185, -.085, .120), (.280, -.145, -.090), .024, .004, .016)
    p((.045, .150, .215), (.100, .300, .040), .020, .004, .014); p((0, .170, .190), (0, .365, .055), .026, .004, .014)
    for a in ((.075, -.02, .37), (.11, -.075, .26)): q.cut('head', K.h(*a), np.array([.006, .006, .06]) * K.H, .004 * K.H, rot(-35, 25, 0))
mask2(NC[3] + V(0, .060, .120), H, 'grove', ml=1.16, mw=.40, mh=.78, cheek=.62, jaw=.86, smile=11, slit_=(.158, .042), tilt=34, sculpt=sculpt, th=.024, res=.0046, tris=8000,
     fangs=())
AR_ = K.b.arrays()
for z, L2, up_ in ((.47, .075, 0), (.41, .032, 0), (.36, .026, 0), (.31, .026, 0), (.26, .048, 0), (.21, .024, 0), (.16, .022, 0), (.43, .052, 1), (.37, .026, 1), (.32, .022, 1), (.27, .022, 1), (.21, .030, 1)):
    zz = .16 + z * 1.16; y0 = K.my(K.h(0, 0, zz)[None])[0]; g_ = -1 if not up_ else 1; o = V(0, y0 - g_ * .020 * H, K.h(0, 0, zz)[2])
    if field(AR_, o[None])[0] > -.003: o = V(0, y0 - g_ * .012 * H, o[2])
    if field(AR_, o[None])[0] > -.002: continue
    p, nn = K.on(o, V(1, 0, 0), .3); K.hard([p - nn * .012 * H, p + nn * .010 * H + V(0, g_ * L2 * .45, 0) * H, p + nn * .004 * H + V(0, g_ * L2, -.016) * H], np.array([.014, .011, .0008]) * H, 2, 'jaw' if up_ else 'head', n=12, seg=8, up=(0, 0, 1))
h = K.h; HC = K.hc.copy(); EC, ER, ERR = K.ec.copy(), K.eR.copy(), K.er
# ================= foliage blades. Each leaf keeps its own frame so veins, rims and blemishes are painted per pixel
LEAVES = []
def blade(p, d, up, L_, w, bone, var=0, mirror=True, curl=.16, fold=.28, mat=3, nl=7, sway=0., both=True, cols=5):
    d = unit(d); up = unit(np.asarray(up, float) - d * np.dot(up, d)); sd = np.cross(d, up); p = np.asarray(p, float); t = np.linspace(0, 1, nl)[:, None]; leaf_ = mat == 3
    if nl <= 5: cols = 3
    u = np.array([-1., -.52, 0., .52, 1.] if cols == 5 else [-1., 0., 1.])[None, :]; tw = 0.
    if leaf_: w = w * .84; curl = curl * rng.uniform(.5, 2.1) + rng.uniform(-.06, .10); tw = rng.uniform(-.85, .85); sway = sway + rng.uniform(-.07, .07); fold = fold * rng.uniform(.7, 1.9)
    wd = w * np.sin(np.pi * np.clip(t * .90 + .04, 0, 1) ** .72) ** .95; wd[-1] = .0007
    ws = wd * np.ones((nl, cols))
    if leaf_ and nl >= 6 and rng.random() < .4: i_ = int(rng.integers(2, nl - 2)); side_ = 0 if rng.random() < .5 else cols - 1; ws[i_, side_] *= .38  # a torn bite
    C = p + d * (t * L_) + up * (L_ * curl * (t ** 2 - .35 * t)) + sd * (L_ * sway * np.sin(t * 3.1))
    ca, sa = np.cos(tw * t), np.sin(tw * t); SD = sd * ca + up * sa; UP = up * ca - sd * sa
    v = C[:, None, :] + SD[:, None, :] * (ws * u)[:, :, None] + UP[:, None, :] * (ws * fold * np.abs(u) ** 1.3)[:, :, None]
    n = nl * cols; f = []
    for i in range(nl - 1):
        for j in range(cols - 1): o = i * cols + j; f += [[o, o + 1, o + cols], [o + 1, o + cols + 1, o + cols]]
    v = v.reshape(-1, 3); f = np.array(f)
    if leaf_: s_ = np.full(n, len(LEAVES) + .5); LEAVES.append((p, d, sd, up, L_, w, var, sway, tw, mirror))
    else: s_ = (np.where(u == 0, .5, .75) * np.ones((nl, 1)) * .4 + .6 * t).ravel()
    if both: v = np.vstack([v, v - np.repeat(UP, cols, 0) * .0022]); f = np.vstack([f, f[:, ::-1] + n]); s_ = np.r_[s_, s_]
    K.parts.append(((v, f, s_), mat, bone, mirror))
def limb(pts, rad, bone='head', mirror=False, s0=0., s1=1., mat=1, n=22, seg=9):
    v, f, s = sweep(pts, np.array(rad, float), n=n, seg=seg, up=(0, 0, 1)); K.parts.append(((v, f, s0 + s * (s1 - s0)), mat, bone, mirror))
def blossom(c, face, r, bone='head', mirror=False):
    face = unit(face); a = unit(np.cross(face, V(.3, 1, .2))); b_ = np.cross(face, a); ph = rng.uniform(0, 6)
    for i in range(5):
        an = ph + i * 1.2566; d = a * np.cos(an) + b_ * np.sin(an) + face * .34
        blade(c, d, face, r, r * .56, bone, 0, mirror, .20, .30, 9, 4, cols=3)
    limb([c, c + face * r * .34], [r * .17, r * .11], bone, mirror, 2.5, 2.6, 7, 3, 4)
def cluster(c, out_, size, bone='head', flowers=3, leaves=5, var=(0, 1)):
    out_ = unit(out_)
    for i in range(leaves):
        d = unit(out_ * .55 + rng.normal(size=3) * .75 + V(0, .05, 0)); blade(c - d * .01, d, V(0, .6, .7) + rng.normal(size=3) * .4, size * rng.uniform(.9, 1.55), size * .28, bone, int(rng.choice(var)), False, .14, .3, nl=6)
    for i in range(flowers):
        o = unit(rng.normal(size=3) + V(0, .1, .5)); blossom(c + o * size * (.45 + .25 * (i % 3)), o + V(0, .1, .7), size * (.54 - .11 * (i % 3)))
# ================= antlers: two different living trees. metres from the head centre, x outward
def antler(side, beam, rad, boughs):
    M = V(side * 1.34, 1.04, 1); P0 = [h(.088 * side, .215, -.035)] + [HC + V(*p) * M for p in beam]; limb(P0, rad, s0=0, s1=1, n=40, seg=11)
    C = catmull(P0, 100)
    for t, pts, r0, size, nf in boughs:
        base = C[int(t * 99)]; Q = [base] + [base + V(*p) * M for p in pts]; limb(Q, [r0, r0 * .68, r0 * .42, .004], s0=t, s1=t + .6, n=20, seg=8)
        D = catmull(Q, 30); tip_dir = unit(D[-1] - D[-5]); cluster(D[-1], tip_dir, size, flowers=nf, leaves=8)
        mid = D[17]; off = unit(np.cross(tip_dir, V(0, 0, 1)) * (1 if rng.random() > .5 else -1) + V(0, .8, rng.uniform(-.4, .6))); e = mid + off * size * 1.35
        limb([mid, lerp(mid, e, .55) + V(0, .02, 0), e], [r0 * .42, r0 * .26, .003], s0=t + .3, s1=t + .8, n=10, seg=6); cluster(e, off, size * .74, flowers=max(1, nf - 1), leaves=6)
    cluster(C[-1], unit(C[-1] - C[-6]), .12, flowers=3, leaves=6)
    for t in (.30, .58):
        base = C[int(t * 99)]; d = V(.25 * side, .5, .85); limb([base, base + d * .09, base + d * .12 + V(0, .08, -.02)], [.022 * (1.2 - t), .011, .002], s0=t, s1=t + .3, n=12, seg=7)
antler(1, [(.19, .27, -.10), (.42, .38, -.19), (.68, .43, -.19), (.90, .58, -.15), (1.00, .80, -.12)], [.062, .058, .046, .034, .022, .008],
       [(.24, [(.02, .19, .10), (.10, .30, .16)], .030, .115, 3), (.42, [(.02, .22, -.03), (-.05, .40, -.02), (.01, .53, .03)], .034, .140, 4),
        (.60, [(.10, -.05, .09), (.19, -.16, .12), (.22, -.29, .12)], .024, .105, 3), (.70, [(.04, .20, .06), (.14, .33, .08)], .026, .125, 4),
        (.86, [(.14, .02, .03), (.27, .09, .05)], .020, .100, 3)])
antler(-1, [(.17, .33, -.09), (.29, .57, -.17), (.53, .71, -.20), (.60, .97, -.14), (.50, 1.14, -.08)], [.062, .058, .046, .033, .021, .008],
       [(.22, [(.17, .04, .09), (.30, .11, .15)], .032, .120, 3), (.44, [(.23, .02, .0), (.40, .10, .02), (.50, .23, .04)], .032, .135, 4),
        (.62, [(-.13, .15, .06), (-.19, .30, .08)], .026, .110, 3), (.76, [(.19, .06, .06), (.31, .19, .07)], .024, .120, 4),
        (.90, [(.05, .13, .06), (.18, .20, .08)], .016, .090, 2)])
# ================= head foliage
ear_b, ear_t = h(.150, .175, -.080), h(.470, .640, -.330)
K.ear(ear_b, ear_t, .098 * H, depth=.55, face=(.25, -.1, 1), curve=.22)
d_ = unit(ear_t - ear_b); blade(ear_t - d_ * .04, d_ + V(.05, .15, -.1), V(0, 0, 1), .16, .017, 'head', 2, True, .35, .3)
blade(ear_t - d_ * .05, d_ + V(-.22, .05, -.12), V(0, 0, 1), .10, .012, 'head', 1, True, .2, .3)
for i, (at_, d, l_, w_) in enumerate((((.165, .040, -.14), (.66, .42, -.62), .52, .100), ((.185, -.100, -.13), (.82, -.10, -.56), .48, .096), ((.150, -.230, -.11), (.60, -.60, -.52), .40, .082))):
    blade(h(*at_), d, V(.25, .10, .96), l_, w_, 'head', (0, 1, 2)[i], True, .18, .24, nl=8)
blade(h(0, .290, -.02), V(0, .80, -.60), V(0, .60, .80), .34, .070, 'head', 1, False, .4, .30)
# ================= the leaf cloak: shingled rows from the nape over shoulders and spine
NAPE = catmull([V(0, S + .06, -Lb * .50), V(0, S + .08, Lb * .05), V(0, S + .08, Lb * .55), NC[1] + V(0, -.02, -.05), lerp(NC[1], NC[2], .7), NC[2] + V(0, .06, .06)], 101)
def bone_at(p): return 'neck' if p[2] > Lb * 1.22 and p[1] > S + .12 else 'chest' if p[2] > Lb * .30 else 'spine'
ROWS = [(.30, .42, .110, (.45, 1.15)), (.48, .54, .140, (.15, .90, 1.70)), (.66, .50, .128, (.55, 1.35, 2.15)), (.82, .38, .098, (.20, 1.00, 1.80)), (.95, .28, .072, (.60, 1.50))]
for r_i, (t, l_, w_, angs) in enumerate(ROWS):
    j = int(t * 100); c = NAPE[j]; fw = unit(NAPE[min(j + 3, 100)] - NAPE[max(j - 3, 0)]); upv = unit(np.cross(fw, V(1, 0, 0))); upv = upv if upv[1] > 0 else -upv
    for k, a in enumerate(angs):
        o = upv * np.cos(a) + V(1, 0, 0) * np.sin(a); p, n = K.on(c, o, .7)
        back = -fw + V(0, -.15 - .55 * min(a, 1.8) / 1.8, 0); back = unit(back - n * np.dot(back, n)); d = back + n * (.20 + .10 * (r_i % 2)) + rng.normal(size=3) * .07
        var = 2 if (r_i * 2 + k) % 6 == 4 else 1 if (r_i + k) % 2 else 0
        blade(p - n * .012 - back * .02, d, n + V(0, .1, 0), l_ * rng.uniform(.86, 1.16), w_ * rng.uniform(.9, 1.1), bone_at(p), var, a > .09, .10 + .12 * rng.random(), .24, nl=8, sway=rng.uniform(-.05, .05))
for i, (z, l_) in enumerate(((-.10, .30), (-.36, .26), (-.62, .21))):
    p = K.top(V(0, S, Lb * z), V(0, 1, 0)); blade(p - V(0, .015, 0), V(0, .46, -.9), V(1, .05, 0), l_, l_ * .17, 'spine', (1, 0, 2)[i], False, -.2, .2)
for r_i, (t, l_) in enumerate(((.40, .46), (.66, .40), (.92, .24))):
    p = K.top(NAPE[int(t * 100)], V(0, 1, 0)); blade(p - V(0, .02, 0), V(0, .50 + .06 * r_i, -.9), V(1, .05, 0), l_, l_ * .18, bone_at(p), (0, 2, 1)[r_i], False, -.25, .16, nl=8)
for i, (dy, dz, l_) in enumerate(((.00, .06, .34), (-.07, .00, .28), (-.12, -.09, .20))):
    p, n = K.on(V(0, S - .02 + dy, Lb * .62 + dz), V(1, .15, 0), .6); blade(p - n * .02, V(.34, .02 - .2 * i, -.95), n, l_ * 1.25, l_ * .17, 'chest', (2, 0, 1)[i], True, .22, .25, nl=9, sway=.05)
# ================= fern tail
TT = catmull(TC, 90)
for j, i in enumerate((14, 25, 36, 47, 58, 69, 80)):
    u = j / 6; tg = unit(TT[i + 2] - TT[i - 2]); nr = unit(np.cross(tg, V(1, 0, 0))); l_ = .17 + .30 * np.sin(np.pi * (.16 + .72 * u)) ** 1.2; bn = f'tail{min(4, int(i / 90 * 5))}'
    for sgn in (1, -1):
        c = TT[i] + tg * .03 * sgn; d = nr * sgn * (.74 if sgn > 0 else .62) + tg * .66 + V(sgn * .14, 0, 0)
        blade(c, d, V(1, 0, 0), l_ * (1. if sgn > 0 else .8), l_ * .17, bn, 3 if (j + sgn) % 4 else 2, False, -.16 * sgn, .30, nl=8)
e_ = TT[-1]; tg = unit(TT[-1] - TT[-5]); nr = unit(np.cross(tg, V(1, 0, 0))); nr = nr if nr[1] > 0 else -nr
fid = [e_ - tg * .02] + [e_ + tg * (.10 + .10 * np.sin(a) * q) + nr * (.10 - .10 * np.cos(a) * q) for a, q in zip(np.linspace(.2, 5.6, 10), np.linspace(1, .35, 10))]
limb(fid, [.018, .012, .008, .003], 'tail4', False, .5, 1.2, 8, 36, 7)
for i in range(2, 7, 2): blade(fid[i], fid[i] - (e_ + tg * .10 + nr * .10), V(1, 0, 0), .15 - .014 * i, .020, 'tail4', 2 if i % 2 else 3, False, .3, .2, nl=5)
# ---- the teleport: a short arc of big leaves torn off the hindquarters
for i, (c, l_) in enumerate(((V(.20, S + .30, -Lb * 2.15), .25), (V(-.16, S + .02, -Lb * 2.55), .22), (V(.14, S - .34, -Lb * 2.30), .19), (V(-.22, S + .40, -Lb * 2.95), .16), (V(.10, S - .10, -Lb * 3.30), .14), (V(-.06, S + .22, -Lb * 3.80), .11))):
    blade(c, V(.25 * (-1) ** i, .28 - .1 * (i % 3), -1), V(.5 * (-1) ** i, .7, .2), l_, l_ * .30, 'hips' if i < 3 else 'tail2', (0, 1, 2)[i % 3], False, .35, .35)
# the haunch itself coming apart: a few leaves peeling up off the skin
for i, (a, z, l_) in enumerate(((.35, 1.20, .24), (1.05, 1.34, .22), (-.15, 1.42, .20), (1.65, 1.22, .17))):
    for sgn in (1, -1):
        p, n = K.on(V(0, S - .08, -Lb * z), V(np.sin(a) * sgn, np.cos(a), -.35), .6)
        blade(p - n * .006, V(sgn * .14, .36 + .08 * i, -1), n, l_, l_ * .27, 'hips', (0, 1, 0, 2)[i], False, .30, .3)
# ================= elbow and hock blades, leaf anklets
for base, bn, d, l_, w_ in ((K.fr[1], 'fbR', V(.25, .10, -.96), .40, .050), (K.bk[2], 'bcR', V(.18, .42, -.89), .36, .046)):
    p = base + V(.015, .01, -.02); blade(p, d, V(1, .1, .15), l_, w_, bn, 1, True, -.22, .25, nl=9)
for q_, bn in ((K.fr, 'fcR'), (K.bk, 'bcR')):
    w = lerp(q_[3], q_[2], .22)
    for i, a in enumerate((1.7, 2.8)):
        o = V(np.sin(a), 0, -np.cos(a)); p, n = K.on(w, o, .25); blade(p - n * .012, V(0, .75, -.45) + o * .42, o, .14 if i % 2 else .11, .026, bn, (0, 1)[i % 2], True, .25, .3, nl=5)
# ================= eyelids, lips, nose: the face is alive
MV = max((q for q, m, b, mir in K.parts if m == 7), key=lambda q: len(q[0]))[0]; eu, ew, ed_ = ER[:, 0], ER[:, 1], ER[:, 2]; rel = MV - EC; MU, MW, MD = rel @ eu, rel @ ew, rel @ ed_
def lid_pt(a, b, lift):
    sel = (np.hypot(MU - a, MW - b) < .028 * H) & (MD > 0); dep = np.sqrt(max(ERR ** 2 - a * a - b * b, 0)) + .004
    if sel.any(): dep = max(dep, np.percentile(MD[sel], 90))
    return EC + eu * a + ew * b + ed_ * (dep + lift)
def lid(bs, rad, lift):
    a_ = np.linspace(-.172, .185, 9) * H; pts = [lid_pt(a, bs(a / (.18 * H)) * H, lift * H) for a in a_]; sweep_ = sweep(pts, np.array(rad) * H, n=26, seg=8, up=(0, 0, 1)); K.parts.append((sweep_, 5, 'head', True))
lid(lambda x: .050 * (1 - x * x) + .016 * x - .006, [.004, .011, .015, .012, .004], .002)   # heavy upper lid: half closed, knowing
lid(lambda x: -.050 * (1 - x * x) + .016 * x - .004, [.003, .007, .009, .007, .003], -.002)
def side_x(y, z, extra):
    o = V(0, y, z); xx = 0.
    if field(AR_, o[None])[0] < 0: xx = K.on(o, V(1, 0, 0), .3)[0][0]
    sel = (np.abs(MV[:, 1] - y) < .012) & (np.abs(MV[:, 2] - z) < .012) & (MV[:, 0] > 0)
    if extra and sel.any(): xx = max(xx, MV[sel, 0].max())
    return xx
for up_, bn, sh in ((0, 'head', .014), (1, 'jaw', -.016)):
    pts = []
    for zz_ in np.linspace(.16 + 1.16 * .47, .16 + 1.16 * .03, 10):
        zw = K.h(0, 0, zz_)[2]; y = K.my(V(0, 0, zw)[None])[0] + sh * H + (.030 * H * smooth(.24, .10, zz_) if not up_ else .030 * H * smooth(.24, .10, zz_)); x = side_x(y, zw, not up_)
        if x > .004: pts.append(V(x + .001, y, zw))
    if len(pts) > 3: K.parts.append((sweep(pts, np.array([.005, .010, .009, .008, .005, .002]) * H * (.9 if up_ else 1), n=30, seg=7, up=(0, 1, 0)), 5, bn, True))
tipz = MV[(np.abs(MV[:, 0]) < .03 * H) & (np.abs(MV[:, 1] - K.h(0, -.03, 0)[1]) < .025 * H), 2].max()
ny = K.h(0, -.030, 0)[1]; limb([V(-.045 * H, ny - .012 * H, tipz - .040 * H), V(-.026 * H, ny, tipz - .006 * H), V(0, ny + .004 * H, tipz - .002 * H), V(.026 * H, ny, tipz - .006 * H), V(.045 * H, ny - .012 * H, tipz - .040 * H)], np.array([.008, .018, .016, .018, .008]) * H, 'head', False, 0, 0, 5, 24, 10)
NOSTRILS = [V(.030 * H, ny + .004 * H, tipz + .012 * H)]
# ================= short mossy fur breaking the outline of haunch, shoulder, throat and belly
def tufts(a, b, bone, count, len_, a_range=(0, 6.283), flow=V(0, -.6, -.8), mirror=True, far=.3):
    ax = unit(b - a); e1 = unit(np.cross(ax, V(1, 0, 0)) if abs(ax[0]) < .9 else np.cross(ax, V(0, 1, 0))); e2 = np.cross(ax, e1)
    for i in range(count):
        c = lerp(a, b, rng.random()); an = rng.uniform(*a_range); o = e1 * np.cos(an) + e2 * np.sin(an)
        if field(AR_, c[None])[0] > 0: continue
        p_, n_ = K.on(c, o, far); d_ = unit(flow - n_ * np.dot(flow, n_) + n_ * rng.uniform(.18, .55)); l_ = len_ * rng.uniform(.6, 1.5)
        q_ = sweep([p_ - n_ * .008 - d_ * .008, p_ + d_ * l_ * .5 + n_ * l_ * .05, p_ + d_ * l_ - V(0, l_ * .2, 0)], np.array([.011, .010, .0006]), n=5, seg=3, up=tuple(n_)); K.parts.append(((q_[0], q_[1], 10 + q_[2]), 5, bone, mirror))
tufts(lerp(K.fr[0], K.fr[1], .8), K.fr[1], 'faR', 16, .085); tufts(lerp(K.bk[1], K.bk[2], .7), K.bk[2], 'bbR', 14, .075)
# ================= gold inlay and sap veins (projected onto the hide)
GOLDS, VEINS = [], []
def gold(pts, w): GOLDS.append((K.proj(catmull(pts, 110)), w))
def vein(pts, w): VEINS.append((K.proj(catmull(pts, 90)), w))
def spiral(c, r, turns, a0): return curl(c, r, turns, a0, (0, 0, 1), (0, 1, 0), 26)
c_ = V(.23, S - .12, Lb * .80); sp_ = spiral(c_, .10, 1.45, 1.6); gold(sp_, .0095); gold([sp_[-1], V(.22, S - .08, Lb * .60), V(.21, S - .24, Lb * .52), V(.20, K.fr[1][1] + .03, Lb * .62), V(.20, K.fr[1][1] - .16, Lb * .74), V(.20, K.fr[2][1] + .03, Lb * .84)], .0075)
gold([V(.2, S - .26, Lb * .96), V(.2, K.fr[1][1], Lb * .80), V(.2, K.fr[1][1] - .20, Lb * .84)], .0055)
for i in range(3):
    z = Lb * (.30 - .34 * i); gold([V(.24, S + .12, z + .09), V(.25, S + .0, z + .02), V(.23, S - .12, z - .05), V(.19, S - .17 + .02 * i, z + .02), V(.20, S - .12 + .02 * i, z + .07), V(.21, S - .09 + .02 * i, z + .03)], .0080 - .0012 * i)
c_ = V(.26, S - .12, -Lb * .86); sp_ = spiral(c_, .125, 1.6, -1.4); gold(sp_, .010); gold([sp_[-1], V(.22, S - .10, -Lb * 1.20), V(.20, S - .30, -Lb * 1.12), V(.19, K.bk[1][1] - .02, -Lb * .80), V(.19, K.bk[2][1] + .10, -Lb * 1.22), V(.19, K.bk[2][1] - .02, -Lb * 1.40), V(.19, .15, -Lb * 1.22)], .0080)
gold([V(.24, S + .14, -Lb * .70), V(.27, S + .06, -Lb * 1.12), V(.24, S - .16, -Lb * 1.30), V(.18, S - .34, -Lb * 1.16)], .0060)
gold([V(.14, S + .50, Lb * 1.62), V(.16, S + .30, Lb * 1.46), V(.17, S + .12, Lb * 1.30), V(.18, S - .10, Lb * 1.30), V(.12, S - .22, Lb * 1.36)], .0070)
CORE = V(0, S - .12, Lb * 1.30)
for pts, w in ((((0, S - .10, Lb * 1.45), (.025, S + .0, Lb * 1.52), (.005, S + .08, Lb * 1.50), (.03, S + .22, Lb * 1.62), (.02, S + .34, Lb * 1.72)), .014),
               (((.01, S - .13, Lb * 1.45), (.07, S - .08, Lb * 1.40), (.09, S + .02, Lb * 1.32), (.16, S + .05, Lb * 1.20)), .012),
               (((.01, S - .15, Lb * 1.45), (.08, S - .24, Lb * 1.30), (.09, S - .33, Lb * 1.12), (.15, S - .40, Lb * .95), (.16, S - .56, Lb * .74)), .012),
               (((0, S - .16, Lb * 1.45), (.02, S - .28, Lb * 1.20), (.06, S - .27, Lb * .75)), .010)):
    vein([V(*p) for p in pts], w)
# ================= paint
q_m = lambda P: np.c_[np.abs(P[:, 0]), P[:, 1], P[:, 2]]
TG = [(cKDTree(c), w * np.sin(np.pi * np.linspace(.05, .95, len(c))) ** .45) for c, w in GOLDS]
TV = [(cKDTree(c), w * (1 - .7 * np.linspace(0, 1, len(c))), 1 - .75 * np.linspace(0, 1, len(c))) for c, w in VEINS]
def flow_(p, n):
    leg_ = smooth(S * .75, S * .55, p[:, 1]); neck_ = smooth(Lb * 1.1, Lb * 1.4, p[:, 2]) * (1 - leg_)
    return np.c_[np.sign(p[:, 0]) * .12, -.30 - 1.5 * leg_ - .7 * neck_, -1. + .8 * leg_ + .4 * neck_]
def skin_paint(P, N):
    q = q_m(P); n1, n2, n3 = noise3(P, 3.5, 3), noise3(P, 34., 3), noise3(P, 11., 3); y = P[:, 1]; hd = (q - K.hc) / K.H; r2 = np.linalg.norm(hd * V(1, 1.05, .85), axis=1); ih = smooth(.52, .42, r2); de = np.linalg.norm(q - EC, axis=1) / ERR
    shin = smooth(S * .50, S * .36, y + (n3 - .5) * .14) * (1 - ih)
    fh, fid, fe = fur(K, P, N, lambda p: .030 + .030 * smooth(S * .45, S * .9, p[:, 1]), flow_, 1 - .9 * ih, .085, long=3.0)
    bk = cracks(P * V(1.4, .40, 1.4) + n3[:, None] * .025, .052, 4, .5, .18); fis = bk[0] * shin; ridge = smooth(0, .55, bk[2])
    tip = smooth(.35, .95, fid)
    c = mix(X('#0b2014'), X('#050d08'), smooth(.0, .85, N[:, 1] + (n1 - .5) * .8))
    c = mix(c, X('#1b4a24'), smooth(.42, .72, n1) * .8); c = mix(c, X('#2c2b12'), smooth(.55, .75, noise3(P + 5, 4.5, 3)) * .8)  # moss and warmer russet drifts
    c = c * (.80 + .50 * tip + .22 * (n2 - .5))[:, None]; c = mix(c, c * .5, fe * .5 * (1 - shin))
    bark = mix(X('#1d130b'), X('#4a3420'), ridge) * (.75 + .6 * n2)[:, None]; bark = mix(bark, X('#2f5216'), smooth(.55, .72, n3) * .7); c = mix(c, bark, shin); c = mix(c, X('#060403'), fis * .85)
    under = smooth(.15, -.8, N[:, 1] + (n1 - .5) * .4) * (1 - ih) * (1 - shin); c = mix(c, X('#324a20'), under * .45 * (.5 + tip))
    c = mix(c, X('#0a0806'), smooth(S * .14, .03, y))
    ro = .76 + .10 * (n2 - .5); g = np.zeros(len(P)); h_ = fh * (1 - shin) + shin * (ridge * .006 - fis * .006) + (n2 - .5) * .0016
    dc = np.linalg.norm((q - CORE) * V(1.25, .80, 1.0), axis=1) + (n3 - .5) * .09; zone = smooth(.29, .06, dc) * smooth(-.15, .35, N[:, 2] + .35 * np.abs(N[:, 0])) * (1 - ih)
    g = np.maximum(g, smooth(.11, .01, dc) * (1 - ih) * smooth(.45, .75, noise3(P, 26., 3) + smooth(.06, .0, dc)) * 1.1)
    for t_, w, gl in TV: d, i = t_.query(q); g = np.maximum(g, smooth(1.25, .55, d / w[i] + (n2 - .5) * .8) * gl[i]); h_ = h_ - smooth(1.9, .6, d / w[i]) * .004
    c = mix(c, X('#0a1204'), np.clip(zone * 1.2, 0, 1) * .5)
    au = np.zeros(len(P)); edge = np.zeros(len(P)); wob = (noise3(P + 2, 45., 3) - .5) * 1.1
    for t_, w in TG: d, i = t_.query(q); au = np.maximum(au, smooth(1.15, .70, d / w[i] + wob)); edge = np.maximum(edge, smooth(2.6, 1.0, d / w[i] + wob))
    au = au * (.55 + .45 * smooth(.30, .55, noise3(P + 9, 18., 3)))  # worn, with bark grown over it
    c = mix(c, X('#140c04'), edge * (1 - au) * .75); c = mix(c, mix(X('#6e4c10'), X('#d0a63c'), smooth(.35, .75, n2)), au); ro = ro * (1 - au) + .52 * au; h_ = h_ + au * .0022 - edge * (1 - au) * .0025; g = g * (1 - au)
    c = mix(c, X('#07120d') * (.8 + .5 * n2)[:, None], ih); c = mix(c, X('#010101'), smooth(2.1, 1.3, de) * ih)
    ins = smooth(.030, .010, np.abs(P[:, 1] - K.my(P)) / K.H) * (np.abs(N[:, 1]) > .70) * (hd[:, 2] > 0) * (hd[:, 0] < .22) * ih; c = mix(c, X('#4a1018'), ins); g = np.maximum(g, ins * .08)
    g = np.clip(g, 0, 1); c = mix(c, X('#4d7a06'), np.clip(g * 1.5, 0, 1)); c = mix(c, X('#e9ff8a'), smooth(.82, 1., g))
    em = SAP * (g ** 1.3 * .72)[:, None] + X('#a47d2a') * (au * .07)[:, None]
    return c, h_, np.clip(ro, .3, .92), em
PALS = [('#030f0c', '#082b1a', '#22602a', '#86ac34'), ('#051208', '#173c1a', '#52761c', '#b4bc44'), ('#140a03', '#45280a', '#99600f', '#d9a43c'), ('#030e0b', '#0c3222', '#2e6a2c', '#98ba3c')]
PALS = np.array([[X(a) for a in p] for p in PALS])
OUT2 = OUTL['grove'](.20 + .30 * 1.16)
def seg2(a, b, pts, closed=False):
    d = np.full(len(a), 9.)
    for i in range(len(pts) - (0 if closed else 1)):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]; ex, ey = x1 - x0, y1 - y0; t = np.clip(((a - x0) * ex + (b - y0) * ey) / (ex * ex + ey * ey + 1e-12), 0, 1); d = np.minimum(d, np.hypot(a - x0 - t * ex, b - y0 - t * ey))
    return d
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 8., 3), noise3(P, 55., 3); q = q_m(P); hd = (q - K.hc) / K.H
    if k == 7:  # the mask: dark carved wood, gold leaf veins and rim
        x, y, z = hd[:, 0], hd[:, 1], hd[:, 2]; grain = noise3(np.c_[q[:, 0] * 2.6 + n * .05, (q[:, 1] - .25 * q[:, 2]) * 3.2 + n * .06, q[:, 2] * .22], 46., 2)
        c = mix(X('#5a3418'), X('#b0773c'), smooth(.34, .68, grain)) * (.88 + .24 * n)[:, None]; c = mix(c, X('#26140a'), smooth(.02, -.09, y) * .7)
        c = mix(c, X('#d29c5a'), smooth(.02, .20, y) * smooth(.30, .10, x) * .45)
        au = smooth(.022, .014, seg2(z, y, OUT2, True)) * (x > .012)
        au = np.maximum(au, smooth(.016, .010, x) * (y > -.02) * smooth(.50, .40, z) * (z > .02))
        for pts, w in ((((.50, .008), (.36, -.020), (.27, -.055), (.13, -.075), (.04, -.14), (-.07, -.19)), .015), (((.15, .100), (.04, .175), (-.20, .285)), .016), (((.17, .15), (.14, .23), (.10, .28)), .010)):
            au = np.maximum(au, smooth(w, w * .62, seg2(z, y, list(pts))) * (x > (.09 if pts[0][0] < .4 else .02)))
        l_ = (q - EC) @ ER / K.H; el = np.hypot(l_[:, 0] / .205, l_[:, 1] / .100); front = l_[:, 2] > -.05
        sock = smooth(1.30, 1.05, el) * front; ring = smooth(.20, .10, np.abs(el - 1.40)) * front
        au = np.maximum(au, ring * .7); au = au * (1 - sock) * (.45 + .55 * smooth(.32, .55, noise3(P + 9, 22., 3))); wr = smooth(.55, .95, np.sin(el * 13. + n * 5.)) * smooth(1.55, 1.75, el) * smooth(2.9, 2.2, el) * front; wr = np.maximum(wr, smooth(.6, .95, np.sin(z * 150. + n * 6.)) * smooth(.34, .38, z) * smooth(.48, .43, z) * smooth(.12, .07, x) * (y > -.02)); c = mix(c, c * .35, wr * .8); nose = smooth(.085, .04, np.hypot(x, z - (.20 + .30 * 1.16 + .02)))
        c = mix(c, X('#050302'), smooth(.012, .0, np.abs(seg2(z, y, OUT2, True) - .030)) * .6)
        c = mix(c, mix(X('#8a6418'), X('#e6c264'), smooth(.35, .75, n2 * .5 + n * .5)), au); c = mix(c, X('#010100'), sock); c = mix(c, X('#0a0604'), nose * (1 - au))
        return c, au * .0016 + (smooth(.36, .66, grain) - .5) * .0050 * (1 - au) - wr * .003, np.clip(.66 + .2 * n - .14 * au, .3, .9), X('#a47d2a') * (au * .07)[:, None]
    if k == 1:  # antler wood, sap rising in the roots
        g_ = noise3(P * V(1.6, .5, 1.6), 30., 3); ck = cracks(P * V(1.3, .6, 1.3), .055, 21, .5, .14)[0]
        c = mix(X('#1c100a'), X('#6a4424'), smooth(.35, .72, g_)); c = mix(c, X('#a5773a'), smooth(.55, 1.15, s) * .8)
        c = mix(c, X('#43671f'), smooth(.55, .75, n) * smooth(.2, .8, N[:, 1]) * .6)
        sp = ck * 0; c = mix(c, X('#5c8a08'), sp); c = mix(c, X('#eaff8a'), smooth(.75, 1., sp) * .7)
        return c, (g_ - .5) * .006 - ck * .003, .55 + .2 * n, SAP * (sp * .70)[:, None]
    if k == 3:
        ids = np.clip(np.floor(s).astype(int), 0, len(LEAVES) - 1); o, d, sd, up = (np.array([l[i] for l in LEAVES])[ids] for i in range(4)); L_, w_, var, sway, tw, mir = (np.array([l[i] for l in LEAVES])[ids] for i in range(4, 10))
        A_ = P - o; B_ = P * V(-1, 1, 1) - o; far = lambda A: np.linalg.norm(A - d * np.clip((A * d).sum(1), 0, L_)[:, None], axis=1); flip = (mir > .5) & (far(B_) < far(A_)); A = np.where(flip[:, None], B_, A_); Nq = np.where(flip[:, None], N * V(-1, 1, 1), N)
        t = np.clip((A * d).sum(1) / L_, 0, 1); wd = w_ * np.sin(np.pi * np.clip(t * .90 + .04, 0, 1) ** .72) ** .95 + .002; lat = ((A * sd).sum(1) - L_ * sway * np.sin(t * 3.1)) / np.maximum(np.cos(tw * t), .5); u = np.clip(lat / wd, -1.2, 1.2); au_ = np.abs(u)
        pl = PALS[var.astype(int)]; back = (Nq * up).sum(1) < 0
        c = mix(pl[:, 0], pl[:, 1], smooth(.02, .45, t)); c = mix(c, pl[:, 2], smooth(.30, 1., au_ * .55 + t * .55 + (n - .5) * .5))
        blot = noise3(P, 26., 3); c = mix(c, pl[:, 0] * 1.4, smooth(.60, .74, blot) * .6); dry = smooth(.55, .72, noise3(P + 4, 14., 3) + .22 * smooth(.6, 1., au_) + .2 * smooth(.75, 1., t) - .2); c = mix(c, X('#3a2408'), dry * .85)
        mid = smooth(.11, .03, au_) * smooth(.95, .6, t); side = smooth(.14, .03, np.abs(((t * 4.5 - au_ * 1.4) % 1.) - .5)) * smooth(1.0, .55, au_) * (au_ > .06) * smooth(.95, .8, t); vein = np.maximum(mid, side * .75)
        c = mix(c, pl[:, 3] * .75, vein * .65); c = mix(c, pl[:, 3], smooth(.86, 1.0, au_) * smooth(.45, .8, noise3(P + 8, 30., 2)) * .55)
        c = c * (.82 + .40 * n2)[:, None]; c = np.where(back[:, None], c * .75 + X('#2a3818') * .12, c)
        h = mid * .0030 + side * .0014 + (n2 - .5) * .0008
        return c, h, np.clip(.66 + .2 * (n - .5) + .12 * dry, .4, .9), pl[:, 3] * (vein * .035 + smooth(.9, 1., au_) * .03)[:, None]
    if k == 5:
        fur_ = s >= 9; f_ = np.clip(s - 10, 0, 1)
        nose = np.min([np.linalg.norm((q - a) * V(1, 1.4, 1), axis=1) for a in NOSTRILS], 0); leather = mix(X('#0e0705'), X('#331a10'), smooth(.35, .7, n2)); leather = mix(leather, X('#020101'), smooth(.018, .010, nose))
        fc = mix(X('#06130a'), X('#2c5a22'), smooth(.1, .8, f_)); fc = mix(fc, X('#6b7a2a'), smooth(.65, 1., f_) * .7) * (.8 + .4 * n)[:, None]
        return np.where(fur_[:, None], fc, leather), (n2 - .5) * .0025, np.where(fur_, .85, .5 + .2 * n), np.zeros((len(P), 3))
    if k == 9:  # blossom petals
        f = np.clip(s % 2, 0, 1); c = mix(X('#b01254'), X('#ff7aac'), smooth(.12, .55, f)); c = mix(c, X('#ffd9ea'), smooth(.62, .98, f))
        return c, (n2 - .5) * .0008, .55 + 0 * n, c * .14
    if k == 4:  # claws
        c = mix(X('#100b07'), X('#6b5230'), smooth(.45, .95, s)) * (.8 + .4 * n2)[:, None]; return c, (n2 - .5) * .001, .30 + .15 * n, np.zeros((len(P), 3))
    c = mix(X('#b99a64'), X('#fff4da'), smooth(.05, .55, s)); return c, n * 0, .26 + n * 0, c * .05
def sheet_paint(r, u, t, n, P):
    r, u, t = [np.broadcast_to(np.asarray(z), (len(P),)) for z in (r, u, t)]; w = noise3(P, 55., 3); inn = r == 2
    mid = np.abs(u - .5) * 2; vein_ = np.maximum(smooth(.09, .02, mid), smooth(.16, .05, np.abs(((t * 6 - mid * 2.6) % 1.) - .5)) * smooth(.9, .5, mid)) * smooth(.95, .6, t)
    ci = mix(X('#06130c'), X('#b06f0c'), smooth(.05, .6, t) * smooth(1., .35, mid)); ci = mix(ci, GOLD_HI, vein_ * .8 * inn)
    co = mix(X('#06140e'), X('#1b4a2a'), smooth(.1, .7, t)); co = mix(co, X('#04080a'), smooth(.7, .95, t)); edge = smooth(.78, .93, mid)
    c = np.where(inn[:, None], ci, mix(co, GOLD, edge)); e = np.where(inn[:, None], SAP * (vein_ * .10)[:, None], GOLD * (edge * .12)[:, None])
    return c * (.9 + .2 * w)[:, None], (w - .5) * .002 + vein_ * .002, .5 + 0 * w, e
K.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex, res=.0085, tris=30000, head_tex=1.5)
json.dump(dict(H=float(K.H), hc=[float(q) for q in K.hc]), open(out + '.json', 'w'))
