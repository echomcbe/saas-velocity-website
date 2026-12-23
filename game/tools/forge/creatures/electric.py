"""ELECTRIC. THE LIVE WIRE. A storm salamander-dragon on six strong legs: slate-violet hide, cream belly, a bright four-eyed
grin framed by glowing webbed frills, a mane of static quills and a thick tail curled into one open spiral.
electric.py out.glb [tex]   (also writes out.glb.pose, the hero pose)"""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
from scipy.optimize import least_squares
name = 'electric'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc
GLOW = '#2f66b0'  # backdrop light: storm blue, so violet, cream and yellow all stand off it
JAW = .12         # how far the grin opens in the hero pose
K.alive = 1.; K.eye_rough = .10; K.fil.append(np.zeros((1, 3)))
# materials: 2 claw and tooth, 3 bare spark, 4 quill, 5 horn and frill spine, 6 wet gum and tongue, 9 lip hide
EYE = dict(shape='slit', top='#ff9400', low='#fff36a', ring='#3a1a04', white='#1a0a10', size=.22, tall=.86, iris=.97, glow=1.15, shine=1.)
# ================= small builders
def zigline(pts, r0, r1, mat, bone, mirror=False, seg=4):
    p = np.asarray(pts, float); tot = len(p) - 1
    for i in range(tot):
        a, b = lerp(r0, r1, i / tot), lerp(r0, r1, (i + 1) / tot); d = unit(p[i + 1] - p[i]); u = (.3, .5, .8) if abs(np.dot(d, unit((.3, .5, .8)))) < .9 else (1, 0, 0)
        K.hard([p[i] - d * a * .6, p[i + 1] + d * b * .6], [a, b], mat, bone, mirror, n=3, seg=seg, up=u)
def arcbolt(a, b, amp, n, r, bone, mirror=False, fork=2):
    """A living lightning arc from a to b, with little forks."""
    a, b = np.asarray(a, float), np.asarray(b, float); p = np.linspace(a, b, n); j = K.r.normal(size=(n, 3)); j /= np.linalg.norm(j, axis=1, keepdims=True); env = np.sin(np.linspace(0, np.pi, n)) ** .5
    p = p + j * (amp * env * (.55 + .45 * (np.arange(n) % 2)))[:, None]; zigline(p, r, r * .7, 3, bone, mirror)
    for q in K.r.choice(np.arange(1, n - 1), min(fork, n - 2), replace=False):
        d = unit(K.r.normal(size=3)) * amp * 2.0; zigline([p[q], p[q] + d * .5 + K.r.normal(size=3) * amp * .5, p[q] + d], r * .65, r * .10, 3, bone, mirror)
def horn(pts, rad, mat, bone, mirror=True, n=16, seg=8, flat=.85, ridge=.04, rn=8, up=(0, 0, 1)):
    v, f, s = sweep(pts, np.interp(np.linspace(0, 1, 12), np.linspace(0, 1, len(rad)), rad), n=n, seg=seg, up=up, ridge=ridge, rn=rn); K.parts.append((flatten((v, f, s), flat), mat, bone, mirror))
# ================= skeleton
B = K.b.bone; Y = .66
B('root', None, [0, 0, 0]); B('hips', 'root', [0, Y, -.40]); B('spine', 'hips', [0, Y - .01, -.04]); B('chest', 'spine', [0, Y, .30]); B('neck', 'chest', [0, Y + .08, .52])
H = 1.18; hc = V(0, Y + .50, .86); K.H, K.hc = H, hc
h = lambda x, y, z: hc + H * V(x, y, z)
B('head', 'neck', h(0, -.08, -.14)); B('jaw', 'head', h(0, -.075, -.02))
def tail_path():
    stalk = [V(0, Y, -.60), V(0, Y + .02, -.96), V(0, Y + .22, -1.28), V(0, 1.14, -1.40)]
    c = V(0, 1.50, -.80); th = np.linspace(0, 2 * np.pi * 1.25, 80); r = np.interp(th / th[-1], [0, .5, 1], [.60, .43, .22])
    sp = c + np.c_[th * 0, r * np.sin(th), -r * np.cos(th)]; st = catmull(stalk + [sp[4], sp[9]], 46)[:-8]; return np.vstack([st, sp[4:]]), c, len(st)
TP, TC, NST = tail_path(); TS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TP, axis=0), axis=1))]; TL = TS[-1]
tat = lambda s: np.array([np.interp(s, TS, TP[:, i]) for i in range(3)])
tdir = lambda s: unit(tat(min(TL, s + .03)) - tat(max(0, s - .03)))
trad = lambda s: np.interp(s / TL, [0, .12, .30, .55, .80, 1.], [.165, .136, .108, .086, .062, .034])
def outward(s):
    d = tdir(s); o = unit(np.cross(V(1, 0, 0), d)); o = o if np.dot(o, tat(s) - TC) > 0 else -o
    return o if s > TS[NST] * .7 else unit(lerp(V(0, 1, -.35), o, smooth(.2, .7, s / TS[NST])))
cut0, cut1, cut2 = TS[NST] * .30, TS[NST] * .65, TS[NST]
p_ = 'hips'
for i, s0 in enumerate((0, cut0, cut1, cut2 * .995, cut2 + (TL - cut2) * .55)): p_ = B(f'tail{i}', p_, tat(s0))
tbone = lambda s: 'hips' if s < .10 else 'tail0' if s < cut0 else 'tail1' if s < cut1 else 'tail2' if s < cut2 else 'tail3'
# legs: shoulder, elbow, wrist, foot
LEGS = dict(f=('chest', [V(.17, Y - .04, .38), V(.39, Y - .25, .34), V(.41, .17, .55), V(.43, .045, .66)]),
            m=('spine', [V(.16, Y - .06, -.02), V(.45, Y - .14, .04), V(.50, .16, -.04), V(.53, .045, .07)]),
            b=('hips', [V(.17, Y - .03, -.46), V(.43, Y - .17, -.36), V(.44, .21, -.70), V(.47, .045, -.58)]))
for k, (par, J) in LEGS.items():
    for q, c in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B(k + 'a' + c, par, J[0] * m_); B(k + 'b' + c, k + 'a' + c, J[1] * m_); B(k + 'c' + c, k + 'b' + c, J[2] * m_)
# ================= the living body
def cap(bone, a, b, ra, rb, k=.03): K.b.cap(bone, a, b, ra, rb, k)
def ell(bone, c, r, k=.04, R=None): K.b.ell(bone, c, r, k, R)
def fold(bone, p, along, R, r, a0=0., a1=2 * np.pi, k=.01):
    d = unit(along); u = unit(np.cross(d, V(1, 0, 0) if abs(d[0]) < .9 else V(0, 1, 0))); w = np.cross(d, u); a = np.linspace(a0, a1, 9)
    q = p + (u * np.cos(a)[:, None] + w * np.sin(a)[:, None]) * R + d * (K.r.normal(size=9) * r * .4)[:, None]
    for i in range(8): cap(bone, q[i], q[i + 1], r * np.sin(np.pi * (i + .5) / 9) ** .5, r * np.sin(np.pi * (i + 1.5) / 9.5) ** .5, k)
ell('chest', [0, Y, .28], [.215, .220, .25], .09); ell('chest', [0, Y - .02, .42], [.155, .165, .15], .08); ell('spine', [0, Y - .025, -.08], [.168, .170, .30], .12); ell('hips', [0, Y, -.45], [.185, .185, .23], .10)
ell('chest', [0, Y + .12, .24], [.12, .10, .20], .08)
NK = [V(0, Y + .02, .40), V(0, Y + .17, .57), V(0, Y + .34, .66), V(0, Y + .45, .78)]
for i, (ra, rb) in enumerate(((.160, .132), (.132, .115), (.115, .112))): cap('neck', NK[i], NK[i + 1], ra, rb, .06)
cap('neck', [.085, Y + .06, .42], [.075, Y + .43, .77], .060, .040, .03); cap('chest', [.05, Y - .10, .48], [.04, Y + .28, .77], .060, .038, .03)
def claw(bone, p, d, r, ln):
    d = unit(d); horn([p - d * r * .7, p + d * ln * .45 + V(0, ln * .20, 0), p + d * ln * .86, p + d * ln - V(0, ln * .40, 0)], [r, r * .75, r * .4, .001], 2, bone, True, n=9, seg=6, ridge=0, up=(1, 0, 0))
for k, (par, J) in LEGS.items():
    a, b, c, d = J; n_ = k + 'aR', k + 'bR', k + 'cR'; big = {'f': .94, 'm': .98, 'b': 1.16}[k]
    ell(par, a + V(-.01, .01, 0), np.array([.110, .125, .135]) * big, .07)
    cap(n_[0], a, b, .122 * big, .070 * big, .05); ell(n_[0], lerp(a, b, .35) + V(.012, .012, 0), np.array([.112, .108, .128]) * big, .045)
    ell(n_[0], b, [.074 * big] * 3, .028)
    cap(n_[1], b, c, .082 * big, .052 * big, .032); ell(n_[1], lerp(b, c, .28) + V(.006, 0, -.012), np.array([.074, .108, .084]) * big, .03)
    ell(n_[1], c, [.050, .048, .052], .02); cap(n_[2], c, lerp(c, d, .8), .046, .044, .02)
    fold(n_[1], lerp(b, c, .14), c - b, .066 * big, .010)
    base = V(d[0], .052, d[2]); ell(n_[2], base, [.074, .046, .076], .025)
    for i, ang in enumerate((-.52, .08, .72)):
        dv = V(np.sin(ang), 0, np.cos(ang)); ln = (.112, .132, .112)[i]; k1 = base + dv * ln * .62 + V(0, .010, 0); k2 = V(base[0], .032, base[2]) + dv * ln * 1.15
        cap(n_[2], base, k1, .040, .028, .014); ell(n_[2], k1, [.032, .032, .034], .01); cap(n_[2], k1, k2, .027, .023, .01)
        claw(n_[2], k2 + V(0, .006, 0), dv, .022, .082)
SS = np.linspace(0, TL, 74)
for a_, b_ in zip(SS[:-1], SS[1:]): cap(tbone((a_ + b_) / 2), tat(a_), tat(b_), trad(a_), trad(b_), .02)
# ================= the face: short snout, wide skull, heavy expressive brow, a grin that curls up at the corners
def hcap(bone, a, c, ra, rb, k=.02): K.b.cap(bone, h(*a), h(*c), ra * H, rb * H, k * H)
def hell(bone, c, r, k=.02, R=None): K.b.ell(bone, h(*c), np.array(r) * H, k * H, R)
hell('head', (0, .040, -.01), (.185, .145, .175), .06)
hcap('head', (0, .040, .08), (0, .020, .33), .110, .066, .05)
hell('head', (.052, .002, .29), (.082, .056, .098), .04)
hell('head', (0, .030, .365), (.070, .048, .054), .03)
hell('head', (.043, .052, .378), (.030, .024, .030), .014)
hcap('head', (.028, .108, .262), (.110, .170, .150), .028, .042, .022); hcap('head', (.110, .170, .150), (.215, .185, -.010), .042, .024, .026)   # brow, flicking up outward
hcap('head', (.195, .005, .03), (.110, -.004, .20), .052, .032, .025)
hell('head', (.158, -.012, -.02), (.078, .082, .100), .035)
K.b.cut('head', h(.050, .064, .410), np.array([.017, .012, .022]) * H, .008 * H, rot(0, -38, 0))
hcap('jaw', (.140, -.070, .00), (.080, -.125, .18), .048, .040, .03); hcap('jaw', (.080, -.125, .18), (.026, -.130, .32), .040, .030, .025); hell('jaw', (0, -.128, .315), (.052, .038, .048), .03); hell('jaw', (0, -.130, .15), (.105, .052, .16), .04); hell('jaw', (0, -.112, .02), (.135, .068, .10), .04)
K.eye(at=(.108, .070, .170), look=(.56, .06, .83), size=.106, upper=42, lower=40, tilt=20, fwd=.30, bulge=.66); E1 = (K.ec, K.er, K.eR)
K.eye(at=(.135, .092, .040), look=(.94, .22, .26), size=.058, upper=36, lower=32, tilt=22, fwd=.30, bulge=.66); E2 = (K.ec, K.er, K.eR)
ARR = K.b.arrays()
def on(o, d, far=.6):
    d = unit(d); t = np.linspace(0, far, 130); f = field(ARR, np.asarray(o, float) + d * t[:, None]); i = max(1, np.argmax(f > 0)); u = f[i - 1] / (f[i - 1] - f[i]); p = np.asarray(o, float) + d * lerp(t[i - 1], t[i], u); return p, grads(ARR, p[None])[0]
# ================= mouth
P_ = lambda *a: [h(*q) for q in a]
def gum(pts, rad, bone, mirror=True, mat=6, n=22): K.hard(np.array(P_(*pts)), np.array(rad) * H, mat, bone, mirror, n=n, seg=7)
UP = [(.176, -.008, .045), (.142, -.040, .14), (.098, -.050, .24), (.060, -.040, .33), (.0, -.030, .378)]
LO = [(.160, -.055, .040), (.124, -.092, .14), (.084, -.096, .23), (.046, -.096, .30), (.0, -.096, .330)]
gum(UP, [.010, .018, .018, .014, .012], 'head'); gum(LO, [.010, .018, .018, .015, .013], 'jaw')
gum([(x * 1.08 + .004, y + .012, z + .004) for x, y, z in UP], [.006, .012, .013, .010, .008], 'head', mat=9)
gum([(x * 1.08 + .004, y - .012, z + .004) for x, y, z in LO], [.006, .012, .013, .010, .008], 'jaw', mat=9)
def along(C, z): C = np.array(C); o = np.argsort(C[:, 2]); return np.interp(z, C[o, 2], C[o, 0]), np.interp(z, C[o, 2], C[o, 1])
def fang(C, z, ln, r, down, bone):
    x, y = along(C, z); g = -1 if down else 1
    K.hard(np.array(P_((x * .95, y - g * .008, z), (x * 1.08 + .004, y + g * ln * .55, z), (x * .98, y + g * ln, z - .014))), np.array([r, r * .66, .001]) * H, 2, bone, True, n=8, seg=6, up=(0, 0, 1))
for z, ln, r in ((.335, .068, .016), (.258, .030, .010), (.215, .046, .012), (.14, .024, .008)): fang(UP, z, ln, r, True, 'head')
for z, ln, r in ((.298, .032, .010), (.262, .050, .013), (.180, .028, .009)): fang(LO, z, ln, r, False, 'jaw')
gum([(0, -.100, .05), (0, -.078, .18), (0, -.094, .27), (0, -.085, .33)], [.040, .044, .028, .016], 'jaw', False, n=16)
# ================= webbed cheek frills that light up, and two swept horns
FR = []
root = h(.165, .000, -.050)
for d_, ln, bend in (((.50, .74, -.46), .36, .10), ((.88, .28, -.40), .40, .04), ((.90, -.22, -.36), .34, -.02), ((.62, -.66, -.42), .23, -.06)):
    d = unit(d_); mid = root + d * ln * .55 + V(0, bend * ln, .02); e = root + d * ln + V(0, bend * ln * 1.6, -ln * .26); FR.append([root + d * .02, mid, e])
K.sheet(FR, ['head'] * 4, sag=.05, scallop=.22, region=1, U=20, K=8, end=1.)
for c in FR: horn(catmull(c, 14), [.022, .015, .008, .001], 5, 'head', True, n=14, seg=6, ridge=0)
horn([h(.085, .135, .03), h(.125, .245, -.07), h(.170, .315, -.23), h(.205, .320, -.40)], [.044, .033, .020, .001], 5, 'head', n=22, ridge=.07, rn=9)
def stud(a, tip_, r, mat=5, mirror=True):
    a, t = h(*a), h(*tip_); horn([a - (t - a) * .25, lerp(a, t, .5) + V(0, .006, 0), t], [r * H, r * .62 * H, .001], mat, 'head', mirror, n=9, seg=6, ridge=0, up=(1, 0, 0))
for a_, t_, r in (((.070, .150, .225), (.082, .215, .170), .022), ((.125, .182, .155), (.150, .255, .065), .027), ((.180, .185, .075), (.235, .250, -.050), .024), ((.215, .180, .000), (.300, .220, -.135), .020),
                  ((.225, -.020, .020), (.305, -.045, -.080), .024), ((.215, -.065, .000), (.280, -.120, -.090), .019)): stud(a_, t_, r)
stud((0, .075, .350), (0, .150, .320), .024, 5, False); stud((0, .100, .280), (0, .150, .235), .017, 5, False)
horn([h(.040, .150, .11), h(.060, .300, .12), h(.125, .420, .02), h(.215, .440, -.13)], [.014, .010, .006, .0008], 5, 'head', n=18, seg=5, ridge=0)
# ================= static mane: few, big, clear locks
def quill(p, n_, back, ln, r, bone, mirror, lift=.80):
    j = K.r.normal(size=3) * .09; a = unit(n_ * lift + back * .60 + j); b = unit(n_ * (lift - .35) + back * .95 + j * 1.3)
    K.parts.append((flatten(sweep([p - n_ * r * 1.5, p + a * ln * .55, p + a * ln * .55 + b * ln * .45], [r, r * .66, .0004], n=6, seg=5, up=(1, 0, 0)), .6), 4, bone, mirror))
def neckpt(t): C = catmull(NK + [h(0, .02, -.02)], 40); i = int(t * 38); return C[i], unit(C[i + 1] - C[i])
for t, ln, r, cnt in ((.93, .40, .034, 9), (.74, .36, .031, 8)):   # ruff behind the frills
    c, d = neckpt(t); u = unit(np.cross(d, V(1, 0, 0))); u = u if u[1] > 0 else -u
    for i in range(cnt):
        ang = (i + K.r.uniform(-.15, .15)) / (cnt - 1) * 1.9; dv = unit(u * np.cos(ang) + V(1, 0, 0) * np.sin(ang)); p, n_ = on(c, dv)
        quill(p, n_, -d, ln * K.r.uniform(.8, 1.25) * (1 - .2 * ang / 1.9), r, 'neck', dv[0] > .08)
for i in range(17):    # one bold row down the spine, with a thinner row beside it
    t = i / 16; z = lerp(.40, -.64, t); c = V(0, Y - .02, z); bone = 'chest' if z > .12 else 'spine' if z > -.24 else 'hips'
    ln = np.interp(t, [0, .25, .6, 1], [.40, .34, .21, .17]) * K.r.uniform(.8, 1.2)
    p, n_ = on(c, (0, 1, 0)); quill(p, n_, V(0, 0, -1), ln, .033, bone, False)
    if i % 2 == 0: p, n_ = on(c + V(0, 0, -.03), (.32, 1, 0)); quill(p, n_, V(0, 0, -1), ln * .65, .024, bone, True)
for i in range(11):   # shoulder fan
    z = lerp(.42, -.02, i / 10); p, n_ = on(V(0, Y - .02, z), (.80 + K.r.uniform(-.1, .1), .75, 0)); quill(p, n_, V(0, .25, -1), (.27 - .012 * i) * K.r.uniform(.75, 1.25), .022, 'chest' if z > .12 else 'spine', True)
s = .14
while s < TL - .10:     # tail ridge
    r = trad(s); o = outward(s); d = tdir(s); p, n_ = on(tat(s), o, .35); quill(p, n_, d * .15, (.11 + r * 1.25) * K.r.uniform(.85, 1.35), .014 + r * .16, tbone(s), False)
    for sg, f_ in ((1, .62), (-1, .45)): p, n_ = on(tat(s + .025), o + V(sg * .55, 0, 0), .35); quill(p, n_, d * .15, (.11 + r * 1.25) * f_ * K.r.uniform(.6, 1.2), .010 + r * .09, tbone(s), False)
    s += .045 + r * .55
tip, td = tat(TL), tdir(TL)
for i in range(18):     # brush at the end
    dv = unit(td * 1.5 + K.r.normal(size=3) * .55); quill(tip - td * K.r.uniform(.0, .06), dv, td, K.r.uniform(.22, .38), .030, 'tail3', False)
# ================= two arcs across the heart of the coil
def inner(s): return tat(s) - outward(s) * trad(s) * .85
arcbolt(inner(.50 * TL), tip + td * .12, .070, 13, .0095, 'tail3', fork=2)
arcbolt(inner(.66 * TL), inner(.84 * TL), .050, 10, .0065, 'tail3', fork=1)
# ================= marking: one lightning stripe from cheek to tail
def stripe(pts, w, amp=.03, step=.09):
    p = [np.asarray(pts[0], float)]
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = np.asarray(a, float), np.asarray(b, float); n = max(1, int(np.linalg.norm(b - a) / step))
        for i in range(1, n + 1): d = unit(b - a); sd = unit(np.cross(d, V(1, 0, 0))); p.append(lerp(a, b, i / n) + sd * amp * (1 if len(p) % 2 else -1) * (i < n))
    dense = np.vstack([lerp(a, b, np.linspace(0, 1, 12)[:, None]) for a, b in zip(p[:-1], p[1:])]); dense = K.proj(dense); return dense, np.linspace(w[0], w[1], len(dense)) * np.sin(np.pi * np.linspace(.04, .96, len(dense))) ** .35
LN = stripe([V(.16, Y + .24, .63), V(.22, Y + .06, .42), V(.24, Y + .03, .16), V(.19, Y + .0, -.08), V(.22, Y + .02, -.30), V(.22, Y + .03, -.52)] + [tat(f_ * TL) + V(trad(f_ * TL) * 1.05, 0, 0) for f_ in (.10, .22, .34, .46, .58, .70, .84)], (.020, .009), .034)
def face_line(pts, w):
    p = [h(*q) for q in pts]; dense = np.vstack([lerp(a, b, np.linspace(0, 1, 14)[:, None]) for a, b in zip(p[:-1], p[1:])]); dense = K.proj(dense); return dense, np.linspace(w[0], w[1], len(dense))
FL = [face_line([(.000, .085, .345), (.026, .130, .270), (.010, .150, .235), (.052, .185, .150), (.040, .190, .110), (.090, .195, .030)], (.0035, .0095)),
      face_line([(.075, .010, .285), (.135, .000, .210), (.140, -.022, .150), (.215, .012, .040), (.245, .040, -.050)], (.0095, .0030))]
VT = cKDTree(np.vstack([LN[0]] + [a for a, b in FL])); VW = np.concatenate([LN[1]] + [b for a, b in FL])
JOINTS = [p for k, (par, J) in LEGS.items() for p in (J[0] + V(0, -.07, 0), J[1] + V(-.05, -.02, 0), J[2])]
TKD = cKDTree(TP); TOUT = np.array([outward(s_) for s_ in TS])
# ================= paint
def skin_paint(P, N):
    q_ = np.c_[np.abs(P[:, 0]), P[:, 1], P[:, 2]]; n1, n2, n3 = noise3(P, 4., 4), noise3(P, 60., 3), noise3(P + 5, 11., 3)
    hd = (q_ - hc) / H; ih = smooth(.34, .26, np.linalg.norm(hd * V(1, 1.2, .9) - V(0, -.04, .10), axis=1))
    ln_, idv, e_ = cracks(P, .015, 4, .22, .08); pebble = smooth(.0, .34, e_)
    c = mix(X('#57507e'), X('#43527e'), smooth(.40, .66, n1)); c = mix(c, X('#231c42'), np.clip(smooth(.25, .95, N[:, 1]) * .85 + (n3 - .5) * .35, 0, 1) * (1 - ih * .6))
    c = mix(c, X('#6a6096'), ih * smooth(.25, .0, np.abs(hd[:, 1] - .03)) * .4)   # the face sits a step lighter than the body
    # pale soft belly
    cy = np.interp(P[:, 2], [-.62, -.44, -.08, .28, .45], [Y - .07, Y - .07, Y - .08, Y - .05, Y + .01])
    trunk_b = smooth(.025, -.03, P[:, 1] - cy + (n3 - .5) * .02) * (q_[:, 0] < .17) * (P[:, 2] > -.62) * (P[:, 2] < .46) * smooth(.45, .0, N[:, 1])
    nz = np.interp(P[:, 1], [Y - .1, Y, Y + .17, Y + .34, Y + .46], [.50, .47, .58, .67, .80]); neck_b = smooth(-.04, .03, P[:, 2] - nz + (n3 - .5) * .02) * (P[:, 1] > Y - .12) * (P[:, 1] < Y + .52) * smooth(.14, .085, q_[:, 0])
    chin = ih * smooth(-.090, -.112, hd[:, 1])
    dt, it = TKD.query(P); tail_b = (P[:, 2] < -.64) * (dt < .20) * smooth(-.62, -.86, ((P - TP[it]) * TOUT[it]).sum(1) / (dt + 1e-6))
    belly = np.clip(np.maximum.reduce([trunk_b, neck_b, chin, tail_b]), 0, 1)
    bandp = np.where(tail_b > .5, TS[it] / .085, (P[:, 2] * .8 + P[:, 1] * .8) / .080) % 1.; plate = smooth(.0, .14, bandp) * smooth(1., .80, bandp)
    cream = mix(X('#d2c0a6'), X('#ecdfc6'), smooth(.3, .8, n1)); cream = mix(cream, X('#9a7884'), (1 - plate) * .55)
    c = mix(c, cream, belly)
    jt = np.zeros(len(P))
    for p_ in JOINTS: jt = np.maximum(jt, np.exp(-(np.linalg.norm(q_ - p_, axis=1) / .085) ** 2))
    c = mix(c, X('#86507a'), jt * .35 * (1 - belly * .5))
    wr = smooth(.08, .0, np.abs(noise3(P * V(1, 1, 2.6), 16., 3) - .5)) * np.clip(jt * 1.3, 0, 1)
    c = mix(c, c * .5, np.clip(ln_ * .18 * (1 - belly) + wr * .5, 0, 1))
    c = mix(c, X('#1c1634'), smooth(.20, .04, P[:, 1]) * .75)
    mouth = ih * (hd[:, 2] > .02) * (hd[:, 1] < -.015) * (hd[:, 1] > -.115) * (hd[:, 0] < .14) * smooth(.1, .5, np.where(hd[:, 1] > -.065, -N[:, 1], N[:, 1]))
    c = mix(c, X('#54142c'), mouth)
    lid = np.zeros(len(P)); ring = np.zeros(len(P))
    for ec, er, eR in (E1, E2): d = np.linalg.norm(q_ - ec, axis=1) / er; lid = np.maximum(lid, smooth(1.50, 1.12, d)); ring = np.maximum(ring, smooth(2.1, 1.6, d))
    c = mix(c, X('#181030'), ring * .6); c = mix(c, X('#0c0614'), lid * .92)
    d_, i = VT.query(q_); w = VW[i]; core = smooth(1.1, .55, d_ / (w + 1e-6)) * (1 - lid); halo = np.exp(-(d_ / (w * 2.6 + 1e-6)) ** 2) * (1 - core)
    c = mix(c, X('#140e2a'), smooth(2.8, 1.6, d_ / (w + 1e-6)) * (1 - core) * .7 * (1 - belly))
    c = mix(c, X('#ffd200'), core); c = mix(c, X('#fff9a8'), smooth(.55, .1, d_ / (w + 1e-6)) * (1 - lid))
    em = X('#ffd000') * (core * .8)[:, None] + X('#806000') * (halo * .08)[:, None]
    bs = smooth(.0, .40, cracks(P, .042, 9, .15, .08)[2]) * smooth(-.1, .5, N[:, 1]) * (1 - ih) * (1 - belly); c = c * (1 - .28 * (1 - bs) * smooth(-.1, .5, N[:, 1]) * (1 - ih) * (1 - belly) * (1 - core))[:, None]
    relief = pebble * .0014 * (1 - belly * .7) + bs * .0035 - wr * .003 + (n2 - .5) * .0007 + plate * belly * .0050
    ro = np.clip(.50 + .15 * ln_ + .2 * (n2 - .5) - .25 * mouth + .1 * belly, .2, .85)
    return c, relief, ro, em
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 9., 4), noise3(P, 80., 3); z = np.zeros(len(P)); O = np.zeros((len(P), 3))
    if k == 2: c = mix(X('#7a5a60'), X('#e0d0b0'), smooth(.05, .5, s)); c = mix(c, X('#fff6e0'), smooth(.55, 1., s)); return c, (n2 - .5) * .0005, .22 + .15 * n, c * .04
    if k == 3: t = smooth(.40, .72, noise3(P, 28., 3)); c = mix(X('#ffdc00'), X('#fffdd8'), t); return c, z, .4 + z, mix(X('#ffc800'), X('#fffc98'), t) * .95
    if k == 4:  # static quills: slate root, lavender shaft, only the very tip charged yellow
        t = np.clip(s + (noise3(P, 14., 3) - .5) * .2, 0, 1); c = mix(X('#322660'), X('#7464b4'), smooth(.0, .35, t)); c = mix(c, X('#c4b8ee'), smooth(.35, .65, t)); c = mix(c, X('#f4ecea'), smooth(.65, .82, t)); hot = smooth(.82, .90, t); c = mix(c, X('#ffdc10'), hot)
        hair = smooth(.2, .0, np.abs(noise3(P, 90., 2) - .5)); return c * (1 - .15 * hair)[:, None], hair * .0006, .65 + z, X('#ffc800') * (hot * .7)[:, None]
    if k == 5:  # horns and frill spines
        ring = .5 + .5 * np.sin(s * 70 + n * 6); c = mix(X('#1a1028'), X('#4a3458'), smooth(.0, .4, s)); c = mix(c, X('#d0bca0'), smooth(.45, .80, s)); hot = smooth(.84, .95, s); c = c * (1 - .22 * ring * (s < .75))[:, None]; c = mix(c, X('#ffe030'), hot)
        return c, ring * .001 * (s < .8) + (n2 - .5) * .0008, .34 + .2 * n2, X('#ffc800') * (hot * .7)[:, None]
    if k == 6: c = mix(X('#5a1838'), X('#b0486a'), smooth(.3, .75, noise3(P, 30., 3))); return c, (n2 - .5) * .002, .12 + .1 * n2, c * .07
    if k == 9: c = mix(X('#221840'), X('#4a3860'), smooth(.3, .7, n)); return c, (n2 - .5) * .0025, .45 + z, O
    return np.tile(X('#1a1028'), (len(P), 1)), z, .5 + z, O
def sheet_paint(r, u, t, n, P):
    r, u, t, n = [np.broadcast_to(np.asarray(z_), (len(P),)) for z_ in (r, u, t, n)]; w = noise3(P, 45., 3); q = noise3(P, 9., 3)
    f_ = (u * n) % 1.; rib = np.minimum(f_, 1 - f_)
    c = mix(X('#281a52'), X('#6a48b0'), smooth(.1, .7, t + (q - .5) * .2)); c = mix(c, X('#a488e8'), smooth(.55, .9, t) * smooth(.15, .45, rib))
    br = smooth(.07, .015, np.abs(((rib * 2.0 - t * 2.2 + q * .6) % 1.) - .5)) * smooth(.2, .45, t) * smooth(.92, .72, t) * smooth(.04, .12, rib)
    edge = smooth(.88, .955, t); lit = np.clip(br * .75 + edge, 0, 1); c = mix(c, X('#ffd814'), lit); c = mix(c, X('#fff8b0'), smooth(.965, 1., t))
    return c, (w - .5) * .002, .5 + .1 * w, X('#ffc400') * (lit * .75)[:, None] + X('#5a28b0') * (smooth(.2, .9, t) * .22 * (1 - lit))[:, None]
L.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex, res=.0078, tris=50000)
# ================= hero pose: rearing, front pair lifted, four feet planted, head cocked
REST = {n: p for n, q, p in K.b.bones}; PAR = {n: q for n, q, p in K.b.bones}
def Rm(r):
    x, y, z = r; cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def fk(pose, n):
    if PAR[n] is None: return REST[n], Rm(pose.get(n, (0, 0, 0)))
    p, W = fk(pose, PAR[n]); return p + W @ (REST[n] - REST[PAR[n]]), Rm(pose.get(n, (0, 0, 0))) @ W
pose = {'hips': [-.03, 0, 0], 'spine': [-.07, .05, 0], 'chest': [-.20, .08, -.04], 'neck': [.12, .18, 0], 'head': [.56, .26, .16], 'jaw': [JAW, 0, 0], 'tail0': [.04, -.10, 0], 'tail1': [0, -.08, 0], 'tail2': [0, -.08, 0]}
def solve(k, S_, tip, reg=.10):
    a, b, c = k + 'a' + S_, k + 'b' + S_, k + 'c' + S_; J = LEGS[k][1]; off = (J[3] - J[2]) * V(1 if S_ == 'R' else -1, 1, 1)
    def res(v):
        p = dict(pose); p[a] = list(v[:3]); p[b] = [v[3], 0, v[4]]; p[c] = [v[5], 0, v[6]]; q, W = fk(p, c); up = W @ V(0, 1, 0)
        return np.concatenate([q + W @ off - tip, v * np.r_[1., 1.6, 1.6, 1.2, 1.6, 1.0, 1.6] * reg, (up - V(0, 1, 0)) * (.25 if k != 'f' else 0)])
    v = least_squares(res, np.zeros(7)).x; pose[a] = list(v[:3]); pose[b] = [v[3], 0, v[4]]; pose[c] = [v[5], 0, v[6]]
    q, W = fk(pose, c); return q + W @ off
solve('f', 'R', V(.82, .50, .78), .04); solve('f', 'L', V(-.52, .34, 1.08), .04)
tips = [solve('m', 'R', V(.62, .045, .18), .06), solve('m', 'L', V(-.56, .045, -.08), .06), solve('b', 'R', V(.53, .045, -.50), .06), solve('b', 'L', V(-.46, .045, -.74), .06)]
open(out + '.pose', 'w').write(json.dumps({k: [round(float(a), 3) for a in v] for k, v in pose.items()}))
print('planted tips', np.round(np.array(tips)[:, 1], 3))
