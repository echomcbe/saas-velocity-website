"""ICE. "The Long Winter": a mountain of a beast, cave bear crossed with mammoth, under a broken halo of ice.
ice.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
name = 'ice'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc
import kit, functools, forge; kit.write_glb = functools.partial(forge.write_glb, quality=72)
GLOW = '#6f9ab8'  # backdrop light
GL = X('#4ec4ff'); DEEP = X('#0f3cff')
EYE = dict(shape='slit', size=.075, tall=.92, iris=.99, glow=3.0, shine=.7, white='#02040a', ring='#04122c', top='#3aa6ff', low='#f2ffff', pupil='#020814')
M_ANT, M_FANG, M_GEM, M_FUR, M_DFUR, M_FACET, M_MASK, M_BLADE, M_ICICLE = 1, 2, 3, 4, 5, 6, 7, 8, 9
# ================= body: own anatomy. Everything is front heavy; the hump is the highest point.
b = K.b; B = b.bone
K.G, K.L, K.leg = .50, .60, 1.30
NB = V(0, 1.58, .70); K.nb = NB
TAIL = [V(0, 1.22, -1.12), V(0, 1.20, -1.40), V(0, 1.12, -1.66), V(0, 1.10, -1.92), V(0, 1.20, -2.14), V(0, 1.38, -2.28)]; K.tail = TAIL
HC = V(0, 1.45, 1.46)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.18, -.70]); B('spine', 'hips', [0, 1.34, -.15]); B('chest', 'spine', [0, 1.55, .35]); B('neck', 'chest', NB); p_ = 'hips'
for i in range(5): p_ = B(f'tail{i}', p_, TAIL[i])
FR = [V(.46, 1.55, .52), V(.64, .98, .28), V(.66, .34, .56), V(.68, .12, .66)]; BK = [V(.30, 1.16, -.72), V(.46, .76, -.46), V(.46, .36, -.92), V(.47, .09, -.80)]; K.fr, K.bk = FR, BK
for q, c_ in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('fa' + c_, 'chest', FR[0] * m); B('fb' + c_, 'fa' + c_, FR[1] * m); B('fc' + c_, 'fb' + c_, FR[2] * m); B('ba' + c_, 'hips', BK[0] * m); B('bb' + c_, 'ba' + c_, BK[1] * m); B('bc' + c_, 'bb' + c_, BK[2] * m)
# trunk: enormous ribcage and withers, falling away to small hips
b.ell('chest', [0, 1.38, .34], [.50, .60, .54], .10); b.ell('chest', [0, 1.10, .62], [.36, .40, .34], .10)
b.ell('chest', [0, 1.90, .20], [.34, .42, .52], .13); b.ell('chest', [0, 2.10, .14], [.20, .25, .34], .12)
b.cap('spine', [0, 1.52, -.05], [0, 1.28, -.62], .40, .29, .16); b.ell('spine', [0, 1.20, -.15], [.37, .37, .46], .12); b.ell('hips', [0, 1.19, -.78], [.34, .36, .42], .10)
for i in range(5):  # ribs
    z = .16 - .15 * i; w_ = .49 - .036 * i; yc = 1.36 - .035 * i; Hh = .56 - .046 * i
    P_ = [V(np.sin(a) * w_, yc + np.cos(a) * Hh, z - .14 * (1 - np.cos(a))) for a in np.linspace(.85, 2.25, 6)]; [b.cap('chest' if i < 2 else 'spine', P_[j], P_[j + 1], .022, .018, .03) for j in range(5)]
for i in range(8): t = i / 7; b.ell('spine' if t > .4 else 'chest', [0, lerp(1.96, 1.50, t), lerp(-.20, -1.0, t)], [.034, .050, .066], .04)
# neck: short, thick, slung low
b.chain(['chest', 'neck', 'neck'], [V(0, 1.55, .48), V(0, 1.48, .84), V(0, 1.38, 1.08), HC + V(0, -.02, -.16)], [.40, .32, .25, .21], .10)
b.ell('chest', [.22, 1.76, .52], [.20, .24, .30], .06, rot(-25, 0, -18))
# forelegs: pillars with a great deltoid, triceps and forearm
b.ell('chest', [.40, 1.76, .34], [.15, .35, .27], .045, rot(-22, 0, 20))
b.ell('faR', [.55, 1.40, .52], [.205, .31, .25], .05, rot(-18, 0, 12)); b.ell('faR', [.59, 1.20, .26], [.15, .31, .17], .035, rot(-30, 0, 6)); b.ell('faR', [.62, 1.18, .53], [.115, .25, .12], .03, rot(-24, 0, 10))
b.cap('faR', FR[0], FR[1], .19, .14, .045); b.ell('faR', FR[1] + V(0, .05, -.09), [.085, .10, .09], .025)
b.ell('fbR', lerp(FR[1], FR[2], .30) + V(.03, 0, .03), [.155, .30, .165], .035, rot(-24, 0, 0)); b.ell('fbR', lerp(FR[1], FR[2], .35) + V(-.05, 0, -.05), [.11, .27, .115], .03, rot(-24, 0, 0))
b.cap('fbR', FR[1], FR[2], .125, .115, .035); b.ell('fcR', FR[2], [.135, .11, .135], .03); b.cap('fcR', FR[2], FR[3], .115, .15, .035)
# hind legs: smaller, crouched
b.ell('baR', [.33, 1.06, -.72], [.17, .30, .28], .06, rot(-20, 0, 8)); b.ell('baR', lerp(BK[0], BK[1], .65) + V(.02, 0, .05), [.135, .26, .14], .035, rot(-34, 0, 4)); b.ell('baR', lerp(BK[0], BK[1], .5) + V(.02, -.02, -.15), [.11, .27, .12], .035, rot(-8, 0, 0))
b.cap('baR', BK[0], BK[1], .15, .11, .05); b.ell('bbR', lerp(BK[1], BK[2], .3), [.095, .11, .22], .03, rot(-40, 0, 0)); b.cap('bbR', BK[1], BK[2], .10, .065, .03); b.ell('bcR', BK[2], [.068, .085, .09], .02); b.cap('bcR', BK[2], BK[3], .065, .085, .025)
# tail
b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, 1.24, -.95)] + TAIL[1:], [.20, .14, .11, .085, .06, .035], .08)
K.claws = []; K._paw('fcR', V(.68, 0, .70), .235, 4); K._paw('bcR', V(.47, 0, -.76), .165, 4); K.add_claws(.9)
# ================= head: a broad bear-mammoth skull in thick hide, slung low
K.hc = HC; H = 1.10; K.H = H; h = K.h; hc = K.hc
b.bone('head', 'neck', h(0, -.10, -.12)); b.bone('jaw', 'head', h(0, -.13, .03))
K.head(ml=.68, mw=.98, mh=1.06, cheek=1.06, brow=.9, chin=1.12, smile=-14, mouth=1.35, cran=(.245, .215, .285), nose=1.05)
def P3(bone, a, c_, ra, rb, k=.02): b.cap(bone, h(*a), h(*c_), ra * H, rb * H, k * H)
def E3(bone, c_, r, k=.02, R=None): b.ell(bone, h(*c_), np.array(r) * H, k * H, R)
def C3(c_, r, k=.008, R=None): b.cut('head', h(*c_), np.array(r) * H, k * H, R)
# heavy brow rolls with folds of skin above them
P3('head', (.022, .068, .345), (.135, .106, .310), .042, .060); P3('head', (.135, .106, .310), (.285, .118, .110), .060, .028)
P3('head', (.020, .158, .285), (.175, .192, .185), .030, .028, .010); P3('head', (.175, .192, .185), (.270, .160, .030), .028, .010, .010)
P3('head', (.012, .216, .215), (.130, .248, .100), .026, .016, .008)
E3('head', (0, .14, .12), (.15, .13, .17), .06)
# deep bridge of the muzzle, wrinkled
P3('head', (0, .070, .300), (0, .010, .445), .074, .066, .03); E3('head', (0, -.055, .365), (.150, .098, .105), .03)
for z_, y_, w_ in ((.335, .108, .085), (.378, .093, .080), (.420, .074, .070)): P3('head', (.004, y_, z_), (w_, y_ - .048, z_ - .022), .017, .009, .005)
# broad wet nose with deep nostrils
E3('head', (0, -.006, .470), (.118, .046, .044), .016); P3('head', (0, .030, .455), (0, .010, .490), .030, .022, .008)
for s_ in (1,): C3((.055, -.018, .522), (.028, .018, .040), .006, rot(0, 24, 25))
C3((0, -.045, .520), (.006, .050, .022), .004)
# fleshy lips and hanging jowls
P3('head', (.010, -.132, .470), (.125, -.142, .345), .030, .036, .010); P3('head', (.125, -.142, .345), (.190, -.160, .110), .036, .022, .010)
P3('head', (.050, -.070, .445), (.125, -.095, .385), .040, .040, .012)
E3('head', (.205, -.085, .110), (.085, .110, .125), .03)
P3('head', (.075, -.008, .375), (.262, -.052, .160), .026, .042, .012); P3('head', (.262, -.052, .160), (.300, -.025, -.030), .042, .018, .012)
P3('jaw', (.010, -.226, .400), (.120, -.222, .300), .030, .030, .010); P3('jaw', (.120, -.222, .300), (.180, -.205, .070), .030, .016, .010)
E3('jaw', (0, -.260, .300), (.090, .045, .080), .03)
# round bear ears
E3('head', (.235, .225, -.070), (.082, .100, .045), .02, rot(-12, 25, -28)); C3((.245, .232, -.022), (.048, .064, .032), .008, rot(-12, 25, -28))
# eyes: seated deep, heavy lids, crow's feet
K.eye(at=(.138, .018, .215), look=(.56, .02, .83), size=.102, upper=28, lower=38, tilt=30, bulge=.80)
e_ = (K.ec - hc) / H
P3('head', tuple(e_ + (-.072, .030, .068)), tuple(e_ + (.020, .062, .078)), .020, .028, .008); P3('head', tuple(e_ + (.020, .062, .078)), tuple(e_ + (.092, .050, .020)), .028, .012, .008)
for dy, ln in ((.010, .085), (-.030, .072), (-.068, .052)): P3('head', (.215, dy + .000, .190), (.215 + ln * .75, dy - ln * .20, .190 - ln * .95), .014, .006, .004)
for dy in (-.070, -.105): P3('head', (.085, dy + .012, .335), (.215, dy - .012, .215), .013, .009, .004)
Ah = K.b.arrays()
mouth_y = lambda z: -.166 - np.tan(np.radians(14)) * (.416 - z)
def hu(P): return (np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1) - hc) / H
def reg_head(P):
    q = hu(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]; my_ = np.where(z > -.02, mouth_y(z), -.27)
    return np.max([-(z + .13), my_ - y, y - .42, x - .46], 0) * H
def reg_jaw(P):
    q = hu(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]
    return np.max([-(z + .02), y - mouth_y(z), -.36 - y, x - .34], 0) * H
def head_prims(q):
    q.cap('head', h(0, .05, .10), h(0, .05, .20), .05 * H, .05 * H, .02)
    q.cut('head', K.ec + K.eR[:, 2] * .06 * H, np.array([.108, .050, .20]) * H, .004 * H, K.eR)
K.shell(head_prims, 'head', None, res=.0062, tris=11000, under=Ah, skinned=(.016 * H, reg_head), box=(h(-.52, -.42, -.18), h(.52, .50, .62)))
K.shell(lambda q: q.cap('jaw', h(0, -.25, .28), h(0, -.25, .34), .02 * H, .02 * H, .02), 'jaw', None, res=.0065, tris=2600, under=Ah, skinned=(.016 * H, reg_jaw), box=(h(-.42, -.42, -.05), h(.42, -.12, .58)))
# teeth in the gums
for z_, ln, w_, low_ in ((.385, .165, .030, 0), (.415, .045, .012, 0), (.300, .040, .012, 0), (.245, .034, .011, 0), (.405, .140, .028, 1), (.445, .042, .012, 1), (.330, .045, .012, 1), (.270, .036, .011, 1)):
    y_ = K.my(h(0, 0, z_)[None])[0]; g_ = 1 if low_ else -1; p, nn = K.on(V(0, y_ - g_ * .030 * H, h(0, 0, z_)[2]), V(1, 0, 0))
    K.hard([p - nn * .030 * H, p - nn * .010 * H + V(0, g_ * ln * .45, .004) * H, p - nn * .012 * H + V(0, g_ * ln, -.022 * (ln > .08)) * H], np.array([w_, w_ * .72, .001]) * H, M_FANG, 'jaw' if low_ else 'head', n=10, seg=8, up=(0, 0, 1))
def unweld(v, f, sl): return v[f].reshape(-1, 3), np.arange(len(f) * 3).reshape(-1, 3), sl[f].ravel()
def cut_ice(pts, wid, bone, up, mirror=True, n=7, flat=.34, mat=M_FACET, edge=True):
    """A knapped blade of ice: four flat faces, s = 1 on its edges and point."""
    v, f, t = flatten(sweep(pts, np.array(wid, float), n=n, seg=4, up=up), flat); ed_ = np.r_[np.tile([1., 0., 1., 0.], n), 1.]
    s_ = np.maximum(ed_ * .85, smooth(.55, 1., t)) if edge else t; K.parts.append((unweld(v, f, s_), mat, bone, mirror))
rn_ = np.random.default_rng(23)
def frost_cluster(o, d, size, bone, mirror=True, n=4):
    """Crystals growing out of hide: uneven, leaning, never two alike."""
    p, nn = K.on(V(*o), unit(V(*d)), 1.2)
    for i in range(n):
        j = unit(nn + V(0, .25, -.55) + rn_.normal(0, .33, 3)); ln = size * rn_.uniform(.45, 1.25) * (1.5 if i == 0 else 1.); w_ = ln * rn_.uniform(.13, .20); p_ = p + rn_.normal(0, size * .22, 3)
        cut_ice([p_ - j * w_, p_ + j * ln * .45, p_ + j * ln], [w_, w_ * .75, .001], bone, tuple(unit(np.cross(j, rn_.normal(0, 1, 3)))), mirror, 4, .6)
# ================= two great tusks: ivory at the gum, turning to clear ice
def tusk(pts, w, n=30, seg=10, bone='head'):
    v, f, t = sweep(pts, np.array(w, float), n=n, seg=seg, up=(0, 0, 1), ridge=.012, rn=17); K.parts.append(((v, f, t + 2.), M_FANG, bone, True))
tusk([h(.14, -.13, .22), h(.32, -.25, .30), V(.62, .80, 1.84), V(.86, .56, 1.96), V(1.02, .54, 2.16), V(1.05, .74, 2.34), V(.92, 1.02, 2.40), V(.76, 1.14, 2.34)], [.052, .064, .074, .068, .054, .038, .021, .001])
# ================= the broken halo: a thick ring of clear ice with one bite out of it
c = V(0, 2.78, .06); R = .82
K.b.bone('halo', 'chest', c)
def D(a): return V(np.cos(np.radians(a)), np.sin(np.radians(a)), 0)
def hexbar(pts, w, n, seg=6, flag=True, mat=M_ANT, ridge=0., rn=9):
    v, f, t = sweep(pts, np.array(w, float), n=n, seg=seg, up=(0, 0, 1), ridge=ridge, rn=rn)
    if flag: t = 2. + np.r_[np.tile(1. - np.arange(seg) % 2, n), 1.]
    K.parts.append((unweld(v, f, t), mat, 'halo', False))
A0, A1 = 74, 394   # the bite sits between 34 and 74 degrees
arc_ = [c + D(a) * R for a in np.linspace(A0, A1, 17)]
hexbar(arc_, [.012, .075, .105, .120, .128, .135, .140, .145, .145, .145, .140, .135, .128, .120, .105, .075, .012], 64, ridge=.07, rn=23)
for a, da, ln, w in ((A0, -1, .17, .046), (A1, 1, .14, .042)):   # jagged broken faces
    for k_, (off, l2) in enumerate(((.05, 1.), (-.045, .65), (.0, .8))): p = c + D(a - da * 5) * (R + off) + V(0, 0, (k_ - 1) * .03); e = c + D(a + da * (4 + 3 * l2)) * (R + off * 1.6); hexbar([p, lerp(p, e, .55), e], [w, w * .6, .001], 6, 4, False)
def spike(a, ln, w, lean=0., z=0.):
    p = c + D(a) * (R + .07); d = D(a + lean) + V(0, 0, z); hexbar([p - d * .08, p + d * ln * .34, p + d * ln * .68, p + d * ln], [w, w * .72, w * .38, .001], 9, 5, False)
for a, ln, w in ((92, .62, .074), (107, .24, .040), (122, .40, .055), (141, .17, .032), (156, .52, .068), (173, .22, .036), (188, .36, .050), (206, .16, .030),
                 (380, .36, .050), (364, .50, .066), (347, .20, .034), (16, .44, .060), (29, .18, .032), (-28, .28, .040)):
    spike(a, ln, w)
def crystal(p, d, ln, w, bone='halo', mirror=False, mat=M_GEM): d = unit(d); K.hard([p - d * ln * .5, p - d * ln * .18, p + d * ln * .14, p + d * ln * .5], [.001, w, w * .78, .001], mat, bone, mirror, n=4, seg=5, up=(0, 0, 1))
for a, rr, ln, turn in ((44, 1.0, .25, 70), (56, 1.12, .15, 120), (63, .92, .19, 40), (50, .84, .09, 150), (68, 1.10, .08, 95), (39, 1.16, .07, 30), (57, 1.30, .09, 60)):
    hexbar([c + D(a) * R * rr - D(a + turn) * ln * .5, c + D(a) * R * rr + D(a + turn) * ln * .05 + V(0, 0, .02), c + D(a) * R * rr + D(a + turn) * ln * .5], [.001, ln * .26, .001], 4, 5, False)
# ================= glacier slabs breaking out of the hump and back
def slab(o, U, ln, w, th, lean, bone, mirror=False):
    p, nn = K.on(V(*o), unit(V(*U)), 1.2); d = unit(unit(V(*U)) + V(*lean)); side_v = unit(np.cross(d, V(0, 0, 1)) if abs(d[2]) < .8 else np.cross(d, V(0, 1, 0)))
    cut_ice([p - d * w * .9, p + d * ln * .35, p + d * ln * .72, p + d * ln * 1.08], [w * .9, w, w * .62, .004], bone, tuple(side_v), mirror, 5, min(.6, th / w * 1.1))
for z, x, ln, w in ((.30, .60, .54, .125), (.02, .72, .68, .145), (-.26, .58, .60, .125), (.52, .78, .40, .090)):
    slab((0, 1.60, z), (x, 1, -.10), ln, w, w * .55, (.05, 0, -.45), 'chest', True)
slab((0, 1.55, -.30), (0, 1, -.55), .50, .13, .07, (0, 0, -.6), 'chest')
for z, sz in ((-.45, .80), (-.68, .66), (-.90, .50), (-1.04, .36)):
    bn = 'spine' if z > -.6 else 'hips'
    slab((0, 1.2, z), (0, 1, -.1), .42 * sz, .12 * sz, .07 * sz, (0, 0, -.8), bn); slab((0, 1.2, z - .08), (.7, .8, 0), .30 * sz, .09 * sz, .045 * sz, (0, 0, -.9), bn, True)
# ================= frost growing from elbows, shoulders and hocks
for o_, d_, sz, bn in (((.64, .98, .30), (.7, .1, -.7), .15, 'fbR'), ((.62, 1.50, .45), (1, .3, .2), .11, 'faR'), ((.46, .72, -.55), (.7, .1, -.7), .09, 'bbR'), ((.66, .50, .55), (1, .2, -.2), .08, 'fbR')):
    frost_cluster(o_, d_, sz, bn, True, 5)
# folds of thick skin at elbow, wrist and knee
for j_, bn, r_ in ((FR[1] + V(0, -.04, .01), 'fbR', .128), (FR[2] + V(0, .09, -.01), 'fcR', .118), (FR[2] + V(0, .03, 0), 'fcR', .122), (BK[1] + V(0, -.02, 0), 'bbR', .088)):
    ring_ = [j_ + V(np.cos(a_) * r_, .025 * np.sin(a_ * 2), np.sin(a_) * r_) for a_ in np.linspace(.0, 4.2, 9)]
    for k_ in range(8): b.cap(bn, ring_[k_], ring_[k_ + 1], .016, .016, .025)
# ================= tail: swept ice blades
C_ = catmull(TAIL, 40)
def tblade(i, d, ln, w, mirror=True):
    p = C_[i]; d = unit(d); zs = [t_[2] for t_ in TAIL]; bone = f'tail{max(0, min(4, sum(p[2] < z for z in zs) - 1))}'
    fin([p - d * .03, p + d * ln * .32 + V(0, -.05, -.03) * ln, p + d * ln * .70 + V(0, -.02, -.03) * ln, p + d * ln + V(0, .18, -.02) * ln], [w * .45, w, w * .62, .001], bone, M_BLADE, .15, (1, .25, 0), mirror, 18, 6)
for i, d, ln, w in ((17, (.55, .45, -1), .44, .070), (25, (.70, .25, -1), .58, .085), (31, (.30, .90, -.65), .70, .095), (36, (.85, .40, -.65), .62, .085), (38, (.20, .40, -1), .82, .105)):
    tblade(i, d, ln, w)
tblade(39, (0, 1, -.45), .90, .12, False)
# ================= the frozen star in the chest
STAR, nc = K.on(V(0, 1.02, .55), V(0, -.22, 1), 1.2); STAR = STAR + nc * .02
for a, ln in ((90, .26), (32, .15), (-22, .11), (-90, .22), (148, .11), (-160, .16)):
    d = unit(V(np.cos(np.radians(a)), np.sin(np.radians(a)), .10)); crystal(STAR + d * ln * .48 + V(0, 0, .02), d, ln * 1.1, ln * .17, 'chest', False)
crystal(STAR + V(0, 0, .04), (0, 0, 1), .20, .075, 'chest', False)
# ================= fur
A_ = K.b.arrays(); vv, ff = polygonise(A_, V(-1.2, 0, -2.5), V(1.2, 2.6, 1.8), .026)
names_ = [q[0] for q in K.b.bones]; bi_ = {q: i for i, q in enumerate(names_)}; pair_ = lambda q, c_: bi_[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]; side_ = np.array([[pair_(q, 'L'), pair_(q, 'R')] for q in names_])
def head_clear(P): hd = (np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1) - hc) / H; return (np.linalg.norm(hd * V(.92, 1.0, .9), axis=1) > .46) & ~((hd[:, 2] > -.12) & (hd[:, 1] > -.30) & (np.linalg.norm(hd, axis=1) < .70))
def roots(seed, sz): sd, _ = scatter(vv, ff, sz, seed); sd = sd[sd[:, 0] > -.02]; return sd, grads(A_, sd)
def lay(pts, wd, mat, root_, seg, npt, flat, up):
    """Soft locks: a low tent of three rows, smooth shaded, curving along the lock."""
    W = skin(A_, root_, len(K.b.bones), side_); bone = np.argmax(W, 1)
    for i in range(len(pts)):
        C_ = catmull(pts[i], 5); T_ = np.gradient(C_, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True) + 1e-9
        A2 = np.cross(T_, up[i]); A2 /= np.linalg.norm(A2, axis=1, keepdims=True) + 1e-9; B2 = np.cross(A2, T_); r_ = np.array([.66, 1., .80, .46, .02]) * wd[i]
        v = np.stack([C_ + A2 * r_[:, None], C_ + B2 * r_[:, None] * flat * .9, C_ - A2 * r_[:, None], C_ - B2 * r_[:, None] * flat * .25], 1)[:, :3]
        v = np.vstack([v.reshape(-1, 3), C_[-1] + T_[-1] * .004]); t = np.r_[np.repeat(np.linspace(0, 1, 5), 3), 1.]; f = []
        for k in range(4):
            for j in range(3): m_ = (j + 1) % 3; p, q_, m, o = k * 3 + j, k * 3 + m_, (k + 1) * 3 + j, (k + 1) * 3 + m_; f += [[p, m, q_], [q_, m, o]]
        K.parts.append(((v, np.array(f), t), int(mat[i]), names_[bone[i]], bool(root_[i, 0] > .04)))
        if wd[i] > .036:   # a second finer tip splitting off the clump
            sg = 1 if i % 2 else -1; off = A2 * (np.linspace(.3, 1.9, 5) * wd[i] * sg)[:, None]; v2 = v.copy(); c2 = np.repeat(C_, 3, 0); k_ = np.repeat(np.array([.42, .40, .46, .50, .0]), 3)[:, None]
            v2[:15] = c2 + (v[:15] - c2) * k_ + np.repeat(off, 3, 0); v2[15] = v[15] + off[-1] * 1.1 - T_[-1] * wd[i] * 1.2; K.parts.append(((v2, np.array(f), t * .96), int(mat[i]), names_[bone[i]], bool(root_[i, 0] > .04)))
def coat(P, N):
    """Where the long coat lies on the body: flow, length, lift, material."""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; n = len(P); Ln = np.zeros(n); flow = np.tile(V(.0, -.35, -1), (n, 1)); lift = np.full(n, .16); mat = np.full(n, M_FUR)
    mane = smooth(-.10, .28, z) * smooth(1.48, 1.80, y); Ln = np.where(mane > .25, .26 + .22 * mane, Ln)
    nape = (z > .45) & (z < 1.22) & (y > 1.38); Ln = np.where(nape, .36, Ln); lift = np.where(nape, .30, lift)
    should = (z > .0) & (y > 1.20) & (y <= 1.62) & (x > .28) & (z < .95); Ln = np.where(should, np.maximum(Ln, .34), Ln); flow[should] = V(.15, -.75, -.75)
    ridge = (N[:, 1] > .55) & (x < .24) & (z <= .0) & (z > -1.15); Ln = np.where(ridge, .27, Ln); lift = np.where(ridge, .34, lift); flow[ridge] = V(0, .02, -1)
    rump = (z < -.62) & (y > .85) & (N[:, 1] > -.3) & ~ridge; Ln = np.where(rump, .22, Ln); flow[rump] = V(.05, -.75, -.8); mat[rump] = M_DFUR
    flank = (z <= .05) & (z > -.60) & (y > .9) & (y < 1.18); Ln = np.where(flank, .26, Ln); flow[flank] = V(.0, -.85, -.6); mat[flank] = M_DFUR
    tail_ = z < -1.16; Ln = np.where(tail_, .36, Ln); lift = np.where(tail_, .30, lift); flow[tail_] = V(0, -.1, -1); mat[tail_] = M_FUR
    fore = (z > .2) & (y < .95) & (y > .52) & (x > .4) & (N[:, 2] < .15); Ln = np.where(fore, .26, Ln); flow[fore] = V(.12, -.95, -.35); mat[fore] = M_DFUR
    cuff_ = (y < .36) & (y > .22) & (x > .4); Ln = np.where(cuff_, .17, Ln); flow[cuff_] = V(.08, -1, -.1); mat[cuff_] = M_DFUR; lift = np.where(cuff_, .34, lift)
    Ln[~head_clear(P)] = 0; heart = np.linalg.norm((P - STAR) * V(1.1, .8, .7), axis=1); Ln[heart < .19] = 0
    return Ln, flow, lift, mat
def coat_layer(seed, spacing, lk, wk, lfk, var, seg, npt, flat, droop, ice=0., spread=.12):
    sz = lambda P: spacing * np.where((P[:, 1] > 1.45) & (P[:, 2] > -.1), 1.0, 1.08)
    sd, n = roots(seed, sz); Ln, flow, lift, mat = coat(sd, n); i = np.nonzero(Ln > .05)[0]; sd, n, Ln, flow, lift, mat = sd[i], n[i], Ln[i], flow[i], lift[i] * lfk, mat[i]; m = len(sd); r = np.random.default_rng(seed)
    Ln = Ln * lk * r.uniform(1 - var, 1 + var, m); flow = flow / np.linalg.norm(flow, axis=1, keepdims=True); d = flow - n * (flow * n).sum(1, keepdims=True) * .9; d += np.cross(n, d) * r.normal(0, spread, (m, 1)); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    wd = wk * np.minimum(Ln, .40); p0 = sd - n * (wd * .5)[:, None] - d * (wd * .4)[:, None]; up = V(0, 1, 0)
    p1 = sd + d * (Ln * .30)[:, None] + n * (Ln * lift * .55 + wd * .35)[:, None]
    p2 = sd + d * (Ln * .66)[:, None] + n * (Ln * lift * .72 + wd * .25)[:, None] - up * (droop * Ln * .30)[:, None]
    p3 = sd + d * (Ln * .98)[:, None] + n * (Ln * lift * .95)[:, None] - up * (droop * Ln * .60)[:, None] + np.cross(n, d) * r.normal(0, .08, (m, 1)) * Ln[:, None]
    wav = np.cross(n, d) * (Ln * r.normal(0, .11, m))[:, None]; p1 = p1 + wav; p2 = p2 - wav * .3; p3 = p3 - wav * .8
    for p_, cl in ((p1, .5), (p2, .7), (p3, .5)):
        for _ in range(2): f_ = field(A_, p_); p_ += grads(A_, p_) * np.clip(wd * cl - f_, 0, None)[:, None]
    if ice: mat = np.where((r.random(m) < ice) & (mat == M_FUR), M_ICICLE, mat)
    lay(np.stack([p0, p1, p2, p3], 1), wd, mat, sd, seg, npt, flat, n); return m
n1 = coat_layer(3, .135, 1.08, .185, .9, .25, 4, 5, .42, .22)
n2 = coat_layer(17, .140, .80, .115, 1.4, .25, 4, 5, .46, .28, spread=.25)
n3 = coat_layer(29, .230, 1.15, .050, 1.7, .25, 4, 4, .55, .36, ice=.45, spread=.3)
def curtain(seed, spacing, pick, lenf, wk, ice, floor, seg=4, npt=5):
    """Shaggy hair and icicles that hang straight down under chin, neck, belly and elbows."""
    sd, n = roots(seed, lambda P: np.full(len(P), spacing)); i = np.nonzero(pick(sd, n))[0]; sd, n = sd[i], n[i]; m = len(sd); r = np.random.default_rng(seed)
    Ln = np.minimum(lenf(sd) * r.uniform(.55, 1.2, m), np.clip(sd[:, 1] - floor, .08, 9)); isice = r.random(m) < ice; Ln = np.where(isice, Ln * 1.1, Ln); wd = np.where(isice, .45, 1.) * wk * np.clip(Ln, .15, .5)
    out = n * V(1, 0, 1); out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-9; sway = r.normal(0, .045, (m, 3)) * V(1, 0, 1)
    p0 = sd - n * (wd * .6)[:, None] + V(0, .04, 0); p1 = sd + out * (wd * .7)[:, None] - V(0, 1, 0) * (Ln * .28)[:, None]
    p2 = sd + out * (wd * .8 + Ln * .06)[:, None] - V(0, 1, 0) * (Ln * .64)[:, None] + sway * .5 - V(0, 0, 1) * (Ln * .05)[:, None]; p3 = sd + out * (Ln * .05)[:, None] - V(0, 1, 0) * Ln[:, None] + sway - V(0, 0, 1) * (Ln * .12)[:, None]
    for p_ in (p1, p2):
        for _ in range(2): f_ = field(A_, p_); p_ += grads(A_, p_) * np.clip(wd * .5 - f_, 0, None)[:, None]
    mat = np.where(isice, M_ICICLE, np.where(sd[:, 2] > .55, M_FUR, M_DFUR)); lay(np.stack([p0, p1, p2, p3], 1), wd, mat, sd, seg, npt, .5, out); return m
heartless = lambda P: np.linalg.norm((P - STAR) * V(.9, .7, .6), axis=1) > .19
chin = lambda P, N: (np.linalg.norm((P - STAR) * V(1.0, .7, .25), axis=1) > .25) & (P[:, 2] > .72) & (P[:, 2] < 1.42) & (P[:, 1] < 1.20) & (P[:, 1] > .80) & (N[:, 1] < .15) & head_clear(P) & heartless(P)
belly = lambda P, N: (N[:, 1] < -.25) & (P[:, 2] > -.55) & (P[:, 2] <= .75) & (P[:, 1] > .65) & (P[:, 1] < 1.15) & heartless(P)
elbow = lambda P, N: (np.abs(P[:, 0]) > .40) & (P[:, 2] > .0) & (P[:, 2] < .55) & (P[:, 1] > .55) & (P[:, 1] < 1.25) & (N[:, 2] < -.35)
beard = lambda P, N: (np.abs(P[:, 0]) > .06) & (np.abs(P[:, 0]) < .46) & (P[:, 2] > .55) & (P[:, 1] > .90) & (P[:, 1] < 1.42) & (N[:, 2] > .15) & head_clear(P) & heartless(P)
n4 = curtain(41, .105, chin, lambda P: np.full(len(P), .62), .085, .25, .14)
n5 = curtain(43, .135, belly, lambda P: np.full(len(P), .55), .10, .2, .14)
n6 = curtain(47, .105, elbow, lambda P: np.full(len(P), .56), .085, .22, .12)
n7 = curtain(53, .130, beard, lambda P: np.full(len(P), .40), .095, .15, .2)
def face_ruff(seed, count, lk, wk, ice):
    r = np.random.default_rng(seed); pts, wd, mat, rt, ups = [], [], [], [], []; axis_ = h(0, -.03, 0)
    for i in range(count):
        a = r.uniform(.12, 2.85); z = r.uniform(-.17, .02); dr = V(np.sin(a), np.cos(a), 0)
        p, nn = K.on(h(0, -.03, z), dr, 1.2); p = p + nn * .012; ln = lk * r.uniform(.7, 1.3) * (1 + .35 * (a > 1.8)); d = unit(V(dr[0] * .55, dr[1] * .55 - .25 - .5 * (a > 1.8), -.75) + r.normal(0, .12, 3))
        pts.append([p - nn * .03, p + d * ln * .32 + nn * ln * .16, p + d * ln * .68 + nn * ln * .17 - V(0, ln * .07, 0), p + d * ln + nn * ln * .14 - V(0, ln * .2, 0)]); wd.append(ln * wk); mat.append(M_ICICLE if r.random() < ice else M_FUR); rt.append(p); ups.append(nn)
    lay(np.array(pts), np.array(wd), np.array(mat), np.array(rt), 4, 5, .55, np.array(ups))
face_ruff(61, 55, .36, .16, .0); face_ruff(62, 30, .44, .07, .2)
def brow_tufts(seed):
    """Heavy frosted eyebrows and cheek whiskers: the brightest fur, so the face reads first."""
    r = np.random.default_rng(seed); P_, W_, R_, U_ = [], [], [], []
    for (x0, y0, z0), d_, ln, w_ in (((.030, .130, .34), (.25, .55, -.80), .16, .022), ((.070, .150, .33), (.45, .55, -.75), .22, .028), ((.110, .160, .31), (.55, .48, -.75), .29, .032), ((.150, .165, .29), (.65, .38, -.75), .36, .036), ((.190, .160, .25), (.75, .28, -.75), .32, .032), ((.230, .140, .19), (.85, .15, -.8), .26, .028),
                                    ((.215, -.095, .22), (.7, -.45, -.6), .24, .030), ((.250, -.075, .14), (.8, -.30, -.65), .28, .034), ((.270, -.050, .06), (.85, -.15, -.7), .24, .030)):
        p, nn = K.on(h(0, y0 * .5, z0 * .7), unit(V(x0, y0 * .5, z0 * .3)), 1.2); p = p + nn * .016 * H; d = unit(V(*d_)); ln_ = ln * H
        P_.append([p - d * .03, p + d * ln_ * .33 + nn * ln_ * .16, p + d * ln_ * .68 + nn * ln_ * .16, p + d * ln_ + nn * ln_ * .08 - V(0, ln_ * .12, 0)]); W_.append(w_ * H); R_.append(p); U_.append(nn)
    n0 = len(K.parts); lay(np.array(P_), np.array(W_), np.full(len(P_), M_FUR), np.array(R_), 4, 5, .6, np.array(U_))
    for i in range(n0, len(K.parts)): (v, f_, t), m_, b_, mr = K.parts[i]; K.parts[i] = ((v, f_, t + 2.), m_, 'head', True)
brow_tufts(5)
K.say('fur', n1, n2, n3, n4, n5, n6, n7)
# ================= paint
LT = [(cKDTree(c_), w * (np.sin(np.pi * np.linspace(.04, .96, len(c_))) ** .5), g) for c_, w, g in LINES]
mir_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
def core(P): d = np.linalg.norm((P - STAR) * V(1.0, .75, .85), axis=1); return np.exp(-(d / .25) ** 2)
def skin_paint(P, N):
    q = mir_(P); n1, n2 = noise3(P, 2.8, 3), noise3(P, 40., 3); y = P[:, 1]; hd = (q - hc) / H; ih = smooth(.54, .42, np.linalg.norm(hd * V(1, 1.05, .85), axis=1)); de = np.linalg.norm(q - K.ec, axis=1) / K.er
    c = mix(X('#0a0e1c'), X('#3a486c'), np.clip(smooth(-.1, .9, N[:, 1] * .7 + N[:, 2] * .3) + (n1 - .5) * .8, 0, 1)); c = mix(c, X('#05080f'), smooth(.75, .22, y)); frost = smooth(.30, .75, N[:, 1] + (noise3(P, 14., 4) - .5) * 1.6) * (1 - ih); c = mix(c, X('#b4c4e0'), frost * .75); ro = np.full(len(P), .72)
    flow = lambda p, n: np.c_[np.sign(p[:, 0]) * .10, -.3 - 1.6 * smooth(1.0, .5, p[:, 1]), -np.ones(len(p)) * (1 - .7 * smooth(1.0, .5, p[:, 1]))]
    fh, fid, fe = fur(K, P, N, lambda p: np.full(len(p), .085), flow, 1 - .9 * ih, .08); c = c * (1 + (fid - .5) * .7 * (1 - ih))[:, None]; c = mix(c, c * .35, fe * .65 * (1 - ih))
    c = mix(c, X('#16233f'), ih * .8); c = mix(c, X('#010206'), smooth(1.9, 1.15, de) * ih)
    g = np.zeros(len(P)); dk = np.zeros(len(P))
    for t_, w, gl in LT: d, i = t_.query(q); g = np.maximum(g, smooth(1.1, .6, d / w[i]) * gl); dk = np.maximum(dk, smooth(2.6, 1.1, d / w[i]))
    c = mix(c, X('#03050c'), dk * .7)
    ck, _, _ = cracks(q, .17, 3, .4, .065); top_ = smooth(.35, .85, N[:, 1]) * smooth(.62, .25, np.abs(P[:, 0])) * smooth(1.45, 1.85, y) * (P[:, 2] < .7)
    co = core(P) * (P[:, 2] > .3); g = np.maximum(g, co * (.08 + 1.0 * ck))
    ins = smooth(.034, .010, np.abs(P[:, 1] - K.my(P)) / H) * (np.abs(N[:, 1]) > .65) * (hd[:, 2] > .0) * (hd[:, 0] < .30) * ih; c = mix(c, X('#02040c'), ins); g = np.maximum(g, ins * smooth(.10, -.04, hd[:, 2]) * .3)
    em = mix(DEEP, GL, smooth(.2, .8, g)) * (g * .9)[:, None]; c = mix(c, X('#2f7fe0'), np.clip(g, 0, 1) * .8)
    return c * (.93 + .14 * n2)[:, None], fh + (n2 - .5) * .0012, np.clip(ro + .2 * (n2 - .5), .1, .9), em
ROOTS = V(.22, 1.95, .10)
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 7., 3), noise3(P, 70., 3); q = mir_(P); up = smooth(-.4, .9, N[:, 1])
    if k in (M_FUR, M_DFUR):
        st = noise3(P * V(1, .4, .4), 75., 2); clump = noise3(P, 7., 2); high = smooth(1.35, 2.25, P[:, 1])
        if k == M_FUR:
            if True: white_ = s > 1.5
            s = np.where(s > 1.5, s - 2, s); fr_ = (clump - .5) * .40 + (high - .5) * .22; near_ = smooth(.60, 1.15, np.linalg.norm((q - hc) / H, axis=1))
            c = mix(X('#060912'), X('#1a2238'), smooth(.05, .40, s)); c = mix(c, X('#66728f'), smooth(.28, .60, s + fr_)); c = mix(c, X('#f4f8ff'), smooth(.48, .80, s + (st - .5) * .35 + fr_) * (.12 + .88 * near_)); br_ = mix(X('#66728f'), X('#f2f7ff'), smooth(.02, .45, s + (st - .5) * .3)); c = np.where(white_[:, None], br_, c)
        else:
            c = mix(X('#03040c'), X('#0e1428'), smooth(.1, .6, s)); c = mix(c, X('#a9b8d6'), smooth(.55, .92, s + (st - .5) * .35))
        c = c * (.78 + .44 * st)[:, None]
        co = core(P) * smooth(1.0, .3, s); c = mix(c, X('#2f7fe0'), np.clip(co * .75, 0, 1)); c = mix(c, X('#c8f2ff'), smooth(.55, .95, co)); em = mix(DEEP, GL, co) * (co ** 1.6 * .95)[:, None]
        return c, (st - .5) * .005, .50 + n * .18, em
    if k == M_ICICLE:
        st = noise3(P, 28., 3); c = mix(X('#0a1020'), X('#33456a'), smooth(.15, .60, s)); c = mix(c, X('#eef8ff'), smooth(.66, .94, s + (st - .5) * .45)); co = core(P) * smooth(.9, .2, s)
        return c * (.85 + .3 * st)[:, None], (st - .5) * .002, .07 + .12 * n2, GL * (smooth(.6, 1., s) * .08 + co * .6)[:, None]
    if k == M_ANT:
        st = noise3(P * V(1, 1, .5), 9., 3); fr = noise3(P, 32., 3); ring = s > 1.5; t = np.where(ring, s - 2., s)
        ck = cracks(P, .12, 5, .5, .035)[0] * smooth(.45, .68, noise3(P + 1, 6., 2))
        cr = mix(X('#1b3358'), X('#6f98c4'), smooth(.32, .70, st)); cr = mix(cr, X('#f2faff'), np.maximum(smooth(.55, .95, t + (fr - .5) * .5), smooth(.62, .72, fr) * .8))
        cs = mix(X('#223a62'), X('#86aed6'), smooth(.05, .5, s + (st - .5) * .5)); cs = mix(cs, X('#f6fcff'), smooth(.42, .92, s + (fr - .5) * .35))
        c = np.where(ring[:, None], cr, cs); c = mix(c, X('#e8f6ff'), ck * .8)
        return c, ck * -.0025 + (fr - .5) * .002, .05 + .2 * smooth(.55, .7, fr), GL * (smooth(.45, .75, st) * .11 * ring + ck * .12)[:, None]
    if k == M_GEM:
        st = noise3(P, 24., 2); c = mix(X('#2a6fd8'), X('#e6fbff'), smooth(.3, .75, st)); return c, n * 0, .06 + n * 0, mix(DEEP, GL, smooth(.3, .7, st)) * (.45 + .65 * smooth(.35, .7, st))[:, None]
    if k == M_FACET:
        deep = noise3(P, 6., 3); g = (s > 1.5) * 1.; e_ = smooth(.45, .92, s + (n2 - .5) * .2) * (1 - g)
        c = mix(X('#080d1c'), X('#2b3d60'), smooth(.0, 1., up * .6 + (deep - .5) * 2.0)); ck = cracks(P, .10, 9, .45, .045)[0] * smooth(.5, .68, noise3(P + 2, 9., 2))
        c = mix(c, X('#7f9fc4'), ck * .7); c = mix(c, X('#e2f2ff'), e_); c = mix(c, X('#bdeeff'), g)
        return c, (n2 - .5) * .002 + ck * -.002, np.clip(.10 + .14 * n, .05, .9), GL * (g * .9 + smooth(.8, 1., s) * .16 * (1 - g) + ck * .10)[:, None]
    if k == M_MASK:  # the living face: thick creased hide, leather nose and lips, frost growing on the ridges
        hd = (q - hc) / H; x, y, z = hd[:, 0], hd[:, 1], hd[:, 2]
        flow = lambda p, n_: np.c_[np.sign(p[:, 0]) * .45, -.35 * np.ones(len(p)), -np.ones(len(p))]
        fh, fid, fe = fur(K, P, N, lambda p: np.full(len(p), .030), flow, 1., .10, seed=9)
        cr = cracks(P, .045, 31, .55, .09)[0]; blot = noise3(P, 11., 4)
        hair = noise3(hd * V(1, 1, .16), 62., 3); tuft_ = noise3(hd * V(1, 1, .28), 24., 2)
        lit = smooth(-.25, .85, N[:, 1] * .8 + N[:, 2] * .25 + (n - .5) * .7)
        c = mix(X('#20242f'), X('#6c7690'), lit); c = mix(c, X('#3c2c38'), smooth(.52, .72, blot) * .55); c = c * (1 + (fid - .5) * .55)[:, None]; c = mix(c, c * .5, fe * .5); c = mix(c, c * .6, cr * .5)
        de = np.linalg.norm(q - K.ec, axis=1) / K.er; c = c * (1 + (hair - .5) * 1.0 + (tuft_ - .5) * .5)[:, None]; c = mix(c, X('#06060c'), smooth(1.75, 1.15, de))
        lid = smooth(1.62, 1.50, de) * smooth(1.30, 1.42, de) * smooth(-.1, .5, (P[:, 1] - K.ec[1]) / K.er); c = mix(c, X('#8b93ac'), lid * .6)
        nose = smooth(.125, .100, np.linalg.norm((hd - V(0, -.005, .495)) * V(1, 1.45, 1.3), axis=1) + (noise3(P, 40., 2) - .5) * .02)
        lip = smooth(.040, .010, np.abs(y - (mouth_y(z) + np.where(y > mouth_y(z), .012, -.012)))) * (z > .02)
        pores = cracks(P, .017, 41, .2, .14)[0]
        leather = mix(X('#0b080d'), X('#2b2029'), smooth(.3, .8, noise3(P, 60., 2))); c = mix(c, leather, np.maximum(nose, lip)); c = mix(c, X('#20121a'), lip * .7)
        c = mix(c, X('#04030a'), np.clip(smooth(.040, .018, np.linalg.norm((hd - V(.058, -.02, .515)) * V(1, 1.4, 1), axis=1)), 0, 1))
        gap = smooth(.020, .004, np.abs(y - mouth_y(z))) * (z > .0); c = mix(c, X('#160a14'), gap)
        fn_ = noise3(P, 22., 4); frost = smooth(.66, .98, N[:, 1] + (fn_ - .5) * 1.6) * (1 - nose) * (1 - lip) * smooth(1.3, 1.8, de)
        chin_ = smooth(-.25, -.33, y) * smooth(.45, .60, fn_); frost = np.maximum(frost, chin_)
        brow = smooth(.060, .030, np.abs(y - np.interp(np.abs(x), [.02, .14, .28], [.128, .175, .120]) + (noise3(P, 30., 3) - .5) * .06)) * (z > .02) * (np.abs(x) < .29)
        frost = np.maximum(frost, brow)
        rime = smooth(.58, .78, hair) * smooth(.3, .8, N[:, 1] + .2)
        c = mix(c, X('#c9d6ee'), np.clip(frost * .80 + rime * .35 * (1 - nose), 0, 1))
        h_ = (fh + (hair - .5) * .006) * (1 - nose) * (1 - lip) - cr * .0012 - nose * pores * .0016 + frost * (noise3(P, 90., 2) - .3) * .003
        ro_ = np.where((nose > .5) | (lip > .5), .12, .7 - .2 * frost)
        return c, h_, ro_, DEEP * (gap * .06)[:, None]
    if k == M_BLADE:
        st = noise3(P, 13., 3); c = mix(X('#070b18'), X('#1c2a48'), smooth(.05, .42, s + (st - .5) * .45)); c = mix(c, X('#66809f'), smooth(.45, .80, s + (st - .5) * .55)); c = mix(c, X('#f2f9ff'), smooth(.76, .98, s))
        ck = cracks(P, .11, 13, .5, .040)[0] * smooth(.45, .66, n); c = mix(c, X('#cdebff'), ck * .6)
        return c, (st - .5) * .004, .06 + .14 * n2, GL * (smooth(.65, 1., s) * .16 + ck * .14)[:, None] + DEEP * (smooth(.40, .0, s) * .10)[:, None]
    if k == M_FANG:
        big_ = s > 1.5; t = np.where(big_, s - 2, s); st = noise3(P, 16., 3); grain_ = noise3(P * V(3, 3, .6), 30., 3); ring = np.sin(t * 150 + st * 9) * .5 + .5; ck = cracks(P, .09, 21, .5, .045)[0] * smooth(.45, .65, n)
        u = t + (st - .5) * .22
        c = mix(X('#24222e'), X('#7d7a84'), smooth(.02, .20, u)); c = mix(c, X('#d6d6d6'), smooth(.14, .34, u)); c = mix(c, X('#86b2de'), smooth(.36, .62, u)); c = mix(c, X('#f4fbff'), smooth(.78, .97, u))
        c = c * (.80 + .40 * grain_)[:, None] * (1 - .16 * smooth(.75, 1., ring) * smooth(.45, .1, t))[:, None]; c = mix(c, X('#f8fdff'), ck * smooth(.45, .7, t))
        small = mix(X('#6c6a78'), X('#e8e8ee'), smooth(.05, .5, t)) * (.85 + .3 * grain_)[:, None]
        return np.where(big_[:, None], c, small), (grain_ - .5) * .002 - ck * .002, .22 + .25 * n, GL * np.where(big_, smooth(.45, .75, u) * ck * .12 + smooth(.85, 1., t) * .08, .0)[:, None]
    return np.tile(X('#20304c'), (len(P), 1)), n * 0, .5 + n * 0, np.zeros((len(P), 3))
K.fil.append(np.full((1, 3), 99.))  # no gem facets left: keep the edge lookup fed
L.finish(out, skin_paint, hard_paint, None, EYE, tex, res=.0125, tris=20000)
