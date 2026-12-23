"""MAGIC. The Eclipse: a legless cosmic dragon-seraph, the showman at the end of the world.
Black sun behind the head, ivory mask with a third eye, a star burning behind open ribs, torn curtain-veils, floating conductor's hands.
magic.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init('magic'); X = hexc; b = K.b; B = b.bone; rng = np.random.default_rng(7)
GLOW = '#8a3cff'  # backdrop light
EYE = dict(shape='slit', size=.10, tall=.86, iris=.98, glow=1.35, shine=0, white='#08060a', ring='#3a0428', top='#ff1fa8', low='#ffc4f4')
HEART = V(0, 1.85, .16); SUN = V(0, 2.74, -.26); SR = .72

# ================= bones: an S-curved, legless body
SP = [V(0, 1.92, .03), V(0, 1.62, -.03), V(0, 1.30, .02), V(0, 1.00, .07), V(0, .76, -.14), V(0, .63, -.48), V(0, .63, -.88), V(0, .78, -1.20), V(0, 1.02, -1.36)]
B('root', None, [0, 0, 0]); B('hips', 'root', SP[2]); B('spine', 'hips', SP[1]); B('chest', 'spine', SP[0]); NC = [V(0, 2.08, .02), V(0, 2.27, .04), V(0, 2.40, .13), V(0, 2.47, .24)]; B('neck', 'chest', NC[0])
p_ = 'hips'
for i, j in enumerate((3, 4, 5, 6, 7)): p_ = B(f'tail{i}', p_, SP[j - 1])
K.nb, K.G, K.leg, K.tail = NC[0], .24, 1.5, SP[3:]
for s_, c_ in ((-1, 'L'), (1, 'R')):
    m_ = V(s_, 1, 1); B('fa' + c_, 'chest', V(.24, 2.03, .0) * m_); B('fb' + c_, 'fa' + c_, V(.60, 1.74, .22) * m_); B('fc' + c_, 'fb' + c_, V(.93, 1.47, .47) * m_)
    B('wa' + c_, 'chest', V(.13, 2.05, -.14) * m_); B('wb' + c_, 'wa' + c_, V(.60, 2.62, -.36) * m_); B('wc' + c_, 'chest', V(.13, 1.84, -.16) * m_)
B('sunbase', 'root', V(0, 1.0, SUN[2])); B('halo', 'sunbase', SUN); B('ring', 'halo', SUN)

# ================= torso anatomy
e = lambda bone, c, r, k=.025, R=None: b.ell(bone, c, r, k, R); cp = lambda bone, a, c, ra, rc, k=.025: b.cap(bone, a, c, ra, rc, k)
e('chest', [0, 1.92, .01], [.170, .200, .125], .06); e('chest', [0, 1.80, .0], [.125, .14, .10], .06)
e('chest', [.095, 2.015, .095], [.100, .062, .055], .022, rot(0, 18, 16))                       # pectoral
cp('chest', [.018, 2.075, .135], [.215, 2.115, .035], .021, .017, .014)                        # collarbone
cp('chest', [.035, 2.22, .02], [.21, 2.09, -.04], .030, .045, .04)                             # trapezius
e('chest', [.245, 2.045, -.005], [.082, .088, .075], .022, rot(0, 0, 30))                       # deltoid
cp('chest', [.26, 2.03, -.01], [.35, 1.93, -.03], .055, .014, .02)
cp('chest', [.155, 1.95, -.05], [.050, 1.60, -.07], .056, .026, .03)                            # latissimus
e('chest', [.095, 1.99, -.10], [.070, .115, .040], .022, rot(0, -20, -14))                      # shoulder blade
for i, (y, z, r_) in enumerate(((2.10, -.10, .030), (1.99, -.125, .034), (1.87, -.12, .030), (1.74, -.12, .026), (1.60, -.11, .026), (1.46, -.095, .026), (1.33, -.11, .024))): e('chest' if i < 3 else 'spine' if i < 6 else 'hips', [0, y, z], [r_ * .7, r_, r_], .018)
b.chain(['spine', 'spine'], [SP[0] - V(0, .16, .02), SP[1] - V(0, 0, .015), SP[1] - V(0, .18, 0)], [.092, .072, .076], .05)
for i, y in enumerate((1.685, 1.605, 1.525, 1.445)): e('spine', [.031, y, .052 + .009 * i], [.035, .031, .024], .010)      # belly muscles
cp('spine', [.135, 1.76, .005], [.060, 1.44, .075], .034, .020, .02)                            # oblique
e('hips', [0, 1.30, .0], [.112, .115, .095], .05); cp('hips', [.015, 1.245, .10], [.135, 1.415, .0], .017, .026, .013); e('hips', [.085, 1.27, -.035], [.060, .085, .065], .03)
b.chain(['hips', 'tail0', 'tail1', 'tail2', 'tail3', 'tail4', 'tail4'], [SP[2] - V(0, .02, 0)] + SP[3:], [.108, .112, .098, .078, .056, .034, .008], .06)
cp('hips', [.045, 1.26, .04], [.035, 1.00, .10], .046, .030, .02); cp('tail0', [.030, .99, .10], [.028, .76, -.08], .032, .022, .02)
b.chain(['neck', 'neck', 'neck'], NC, [.100, .074, .068, .074], .05); cp('neck', [.048, 2.40, .15], [.030, 2.09, .125], .017, .022, .016); cp('neck', [.035, 2.40, .08], [.075, 2.15, -.02], .018, .030, .02)
# ribs pressing out under the skin, and soft folds at the throat
RIBS = [(1.985, .150, .0), (1.912, .162, .004), (1.838, .150, .008), (1.766, .128, .006)]
for y, w_, z_ in RIBS:
    pts = [V(.022, y - .040, .128 + z_), V(w_ * .55, y - .022, .122 + z_), V(w_ * .92, y + .004, .072), V(w_ * 1.02, y + .028, -.005)]
    for a_, c_ in zip(pts[:-1], pts[1:]): b.cap('chest', a_, c_, .012, .012, .016)
for y in (2.20, 2.30): b.chain(['neck', 'neck'], [V(0, y - .02, .11), V(.052, y, .075), V(.066, y + .03, .0)], [.012, .010, .006], .012)

# ================= head: ivory mask, three eyes, needle grin
L.OUTL['eclipse'] = lambda m: [(m + .20, -.120), (m + .02, -.082), (.40, -.070), (.31, -.098), (.24, -.075), (.14, -.140), (-.02, -.250), (.00, -.110), (-.10, -.095), (-.24, -.110), (-.13, -.010), (-.30, .060), (-.14, .100), (-.22, .230), (-.20, .330), (.10, .380), (m + .15, .20)]
HC = NC[3] + V(0, .12, .10); HH = 1.02; HS_ = 1.22
def ivory_mask(at, H):
    """One solid ivory shield with three narrow sockets cut into it."""
    K.H, K.hc = H, np.asarray(at, float); h = K.h; ml = .80; b.bone('head', 'neck', h(0, -.10, -.12)); b.bone('jaw', 'head', h(0, -.13, .03))
    K.head(ml=ml, mw=.56, mh=.90, cheek=.72, brow=.8, chin=1.0, smile=9, cran=(.232, .220, .285), nose=.6); under = b.arrays(); m_ = .20 + .30 * ml; op = []
    K.eye(at=(0, .122, .232), look=(0, .22, .975), size=.056, upper=30, lower=34, tilt=0, bulge=.90); op.append((K.ec, K.eR, (.017, .070)))
    K.eye(at=(.135, .018, .205), look=(.56, .03, .83), size=.084, upper=28, lower=34, tilt=33, bulge=.92); op.append((K.ec, K.eR, (.125, .024))); K.op = op
    def prims(q):
        p = lambda a, c, ra, rc, k=.012: q.cap('head', h(*a), h(*c), ra * H, rc * H, k * H); p((0, .085, .27), (0, -.010, m_), .082, .060, .03)
        p((.035, .062, .360), (.210, .175, .150), .036, .048, .03); face(q, p)
        for c_, R_, sl in op: q.cut('head', c_ + R_[:, 2] * .05 * H, np.array([sl[0], sl[1], .20]) * H, .004 * H, R_)
    K.shell(prims, 'head', None, res=.0062, tris=13000, under=under, skinned=(.030 * H, lambda P: poly(((P - K.hc) / H)[:, 2], ((P - K.hc) / H)[:, 1], L.OUTL['eclipse'](m_)) * H, .02))
def face(q, p):
    for a, c, ra, rc in (((0, .175, .25), (0, .030, .46), .018, .010), ((.035, .085, .345), (.19, .150, .20), .020, .030), ((.19, .150, .20), (.29, .215, -.02), .030, .006),
                         ((.075, -.035, .36), (.235, -.055, .14), .012, .030), ((.235, -.055, .14), (.33, -.035, -.08), .030, .004), ((0, .005, .47), (0, -.045, .53), .020, .006), ((.05, .02, .40), (.10, -.075, .28), .012, .014)): p(a, c, ra, rc, .012)
ivory_mask(HC, HH)
# needle teeth, every one rooted inside the lip
for z, up_, l_ in ((.410, 0, .120), (.365, 0, .050), (.320, 0, .062), (.275, 0, .040), (.230, 0, .046), (.390, 1, .080), (.342, 1, .040), (.296, 1, .046), (.250, 1, .032)):
    y = K.my(K.h(0, 0, z)[None])[0]; g = 1 if up_ else -1; l_ *= .72
    p, nn = K.on(V(0, y - g * .020 * HH, K.h(0, 0, z)[2]), V(1, 0, 0)); p = p - nn * .006
    K.hard([p - V(0, g * .012, 0), p + nn * .008 + V(0, g * l_ * .45 * HH, 0), p + nn * .003 + V(0, g * (l_ + .018) * HH, -.010 * HH)], np.array([.009, .006, .0005]) * HH, 2, 'jaw' if up_ else 'head', n=8, seg=6, up=(0, 0, 1))
# crown of blade horns: great, middle, small, all swept up and back
def horn3(a, pts, w, flat=.38, up=(1, 0, .2), mirror=True, n=22, seg=8, mat=7): fin([K.h(*a)] + [HC + V(*p) for p in pts], w, 'head', mat, flat, up, mirror, n, seg)
horn3((.12, .14, .06), [tuple(np.array(p) * HS_) for p in ((.26, .19, -.07), (.48, .27, -.14), (.64, .42, -.18), (.72, .58, -.18), (.86, .68, -.17))], [.080, .100, .078, .050, .024, .001], .22, (0, 0, 1), n=32, seg=10, mat=9)
horn3((.075, .18, .10), [tuple(np.array(p) * HS_) for p in ((.13, .30, -.04), (.17, .44, -.09), (.15, .58, -.10))], [.036, .040, .022, .001], .24, (0, 0, 1), n=20, mat=9)
horn3((0, .19, .20), [(0, .34, .14), (0, .50, .12), (0, .72, .14)], [.030, .048, .022, .001], .22, (1, 0, 0), False, n=18)
horn3((0, -.215, .40), [(0, -.29, .30), (0, -.38, .30), (0, -.46, .34)], [.018, .014, .007, .001], .40, (1, 0, 0), False, n=14)
# layered brow and cheek blades over the mask, giving it hard planes
def plate3(pts, w, up, n=16): fin([K.h(*a) for a in pts], w, 'head', 7, .28, up, True, n, 8)
plate3([(.11, -.070, .36), (.22, -.065, .21), (.33, -.055, .05), (.47, -.085, -.12)], [.006, .040, .034, .001], (.55, .2, .85))
# ================= heart star and open ribs
def needle(a, d, l_, w, bone, mat=3, flat=.4, mirror=False, up=(0, 0, 1), n=8, seg=6, s0=.0): d = unit(d); K.hard([a + d * s0, a + d * (s0 + l_ * .25), a + d * (s0 + l_)], [w * .55, w, .0006], mat, bone, mirror, n=n, seg=seg, up=up); K.parts[-1] = (flatten(K.parts[-1][0], flat), *K.parts[-1][1:])
sk_ = K.on(V(0, HEART[1], 0), (0, 0, 1))[0]
orb(sk_ + V(0, 0, -.004), .020, 'chest', 4, False)
for i in range(4): a = i * np.pi / 2; needle(sk_ + V(0, 0, .022), (np.cos(a), np.sin(a), .0), (.075, .13, .075, .17)[i], .011, 'chest', 4, .3)
# ================= the black sun
K.lathe(SUN, V(0, 0, 1), np.array([(SR, -.012), (SR * .99, .0), (SR * .5, .006), (.001, .008)]), 'halo', 5, 64, 0., False)
def circ(r, a0, a1, n, dz=0., tilt=0.):
    a = np.radians(np.linspace(a0, a1, n)); q = np.c_[np.cos(a) * r, np.sin(a) * r, np.zeros(n) + dz]
    c_, s_ = np.cos(np.radians(tilt)), np.sin(np.radians(tilt)); q = np.c_[q[:, 0], q[:, 1] * c_ - q[:, 2] * s_, q[:, 1] * s_ + q[:, 2] * c_]; return SUN + q
K.hard(circ(SR, -90, 90, 40, .012), [.011, .011], 4, 'halo', True, n=64, seg=6, up=(0, 0, 1))
K.hard(circ(SR + .040, -88, 40, 24, -.01), [.001, .007, .001], 3, 'halo', True, n=40, seg=5, up=(0, 0, 1))
def ray(ang, l_, w, r0=SR + .012, big=False, m=True):
    a = np.radians(ang); d = V(np.cos(a), np.sin(a), 0); s_ = V(-np.sin(a), np.cos(a), 0); p = SUN + d * r0 + V(0, 0, -.012)
    fin([p, p + d * l_ * .14, p + d * l_ * .45, p + d * l_], [w * .7, w, w * .38, .0006], 'halo', 3, .22, (0, 0, 1), m, 14 if big else 7, 8 if big else 5)
    if big:
        for q in (-1, 1): fin([p + s_ * q * w * 1.2, p + d * l_ * .16 + s_ * q * w * 1.9, p + d * l_ * .46 + s_ * q * w * 1.7], [w * .34, w * .24, .0006], 'halo', 3, .25, (0, 0, 1), m, 10, 5)
ray(90, .78, .048, big=True, m=False); ray(43, .66, .042, big=True); ray(-4, .74, .044, big=True); ray(-50, .46, .034, big=True)
for a_, l_ in ((66, .36), (20, .30), (-27, .34), (-72, .24)): ray(a_, l_, .026)
for a_ in (54, 9, -38.5, 78): ray(a_, .16, .014)
# two arcs of the broken ivory ring turning around it
RR = .97; TL = -10
for a0, a1, w in ((6, 34, .022), (-64, -38, .020)):
    K.hard(circ(RR, a0, a1, 14, 0, TL), [.001, w * .8, w, w, w * .8, .001], 7, 'ring', True, n=30, seg=8, up=(0, 0, 1)); K.parts[-1] = (flatten(K.parts[-1][0], .30), *K.parts[-1][1:])

def wisp(pts, r, bone, mirror=True, n=20, seg=5): K.hard(pts, [r * .7, r, r * .55, r * .25, .0006], 8, bone, mirror, n=n, seg=seg, up=(0, 0, 1))
# ================= floating hands (conductor's gesture)
HW = V(.98, 1.50, .50); HF = unit(V(.52, .55, .42)); HS = unit(np.cross(HF, V(-.10, -.15, 1))); HN = unit(np.cross(HS, HF)); HN = HN if HN[2] > 0 else -HN; HS = HS if HS[1] < 0 else -HS   # HF fingers, HS thumb side, HN back toward the viewer
def hp(f, s, n=0.): return HW + (HF * f + HS * s + HN * n) * 1.22
FING = [  # joints in (along, across, lift): thumb, index, middle, ring, little
    [(.03, .07, 0), (.11, .150, .045), (.18, .140, .09), (.235, .085, .12)],
    [(.14, .058, 0), (.235, .095, .035), (.30, .095, .085), (.315, .070, .135)],
    [(.15, .010, 0), (.27, .010, .020), (.365, -.002, .012), (.445, -.022, -.020)],
    [(.14, -.040, 0), (.245, -.065, .0), (.32, -.100, -.040), (.355, -.140, -.095)],
    [(.11, -.080, 0), (.185, -.135, -.005), (.230, -.190, -.01), (.250, -.250, .005)]]
def handprims(q):
    q.cap('fcR', hp(-.09, 0), hp(.01, 0), .033, .046, .02)
    for i, F in enumerate(FING):
        if i: q.cap('fcR', hp(.0, .025 - .017 * i), hp(*F[0]), .036, .029, .030)
        else: q.cap('fcR', hp(-.01, .02), hp(*F[0]), .040, .036, .03)
        pts = [hp(*F[0]), hp(*F[1]), hp(*F[2])]
        r0, r1, r2 = (.034, .024, .016) if i == 0 else (.027, .020, .014)
        q.cap('fcR', pts[0], pts[1], r0, r1, .012); q.cap('fcR', pts[1], pts[2], r1 * .95, r2, .006)
        for j in (0, 1): q.ell('fcR', hp(*F[j]) + HN * .006, [.028 - .006 * j] * 3, .010)
K.shell(handprims, 'fcR', None, mat=1, res=.0075, tris=5200, mirror=True, box=(hp(-.12, 0) - .25, hp(.3, 0) + .25))
for i, F in enumerate(FING):   # ivory finger blades and knuckle guards
    a_, c_, t_ = hp(*F[2]), hp(*F[3]), hp(*F[3]) + (hp(*F[3]) - hp(*F[2])) * .75
    fin([a_ - (c_ - a_) * .12, lerp(a_, c_, .45) + HN * .008, c_, t_], [.015, .022 if i else .025, .013, .0006], 'fcR', 7, .5, tuple(HN), True, 16, 8)
fin([hp(-.05, .0, .045), hp(.045, .01, .062), hp(.125, .0, .050), hp(.21, .0, .048)], [.012, .070, .034, .001], 'fcR', 7, .25, tuple(HN), True, 16, 10)
for i in range(6):   # cuff: a showman's flaring gauntlet
    a = i / 6 * 6.283 + .2; o_ = HS * np.cos(a) + HN * np.sin(a); l_ = (.24, .13, .17)[i % 3]
    fin([hp(-.01, 0) + o_ * .040, hp(-.09, 0) + o_ * (.075 + l_ * .1), hp(-.09 - l_ * .8, 0) + o_ * (.09 + l_ * .35)], [.034, .034, .001], 'fcR', 9, .3, tuple(o_), True, 8, 6)
def wisp(pts, r, bone, mirror=True, n=20, seg=5): K.hard(pts, [r * .7, r, r * .55, r * .25, .0006], 8, bone, mirror, n=n, seg=seg, up=(0, 0, 1))
for k_ in range(1):   # the arm dissolves
    o_ = -HN; l_ = .34
    wisp([hp(-.07, 0) + o_ * .015, hp(-.07 - l_ * .35, 0) + o_ * .07 + V(0, -.03, 0), hp(-.07 - l_ * .7, 0) + V(-.06, -.09, -.05), hp(-.07 - l_, 0) + V(-.13, -.11, -.10)], .026, 'fcR', n=20)

# ================= the tail ends in one soft plume
TE = SP[-1]
for k_, (dx, dy, dz, r) in enumerate(((0, .42, .12, .034), (.13, .26, -.28, .020))):
    a = SP[-2] + (TE - SP[-2]) * (.4 + .2 * k_); d = V(dx, dy, dz); side_ = V(.06, .05, -.07) * (1 if k_ % 2 else -1)
    wisp([a, a + d * .35 + side_ * .5, a + d * .72 - side_ * .5, a + d * 1.25], r, 'tail4', dx > 0, n=26)

# ================= veils: three tiers of torn starry curtain
VEILS = [
    dict(sp=[(.12, 2.02, -.26), (.44, 2.28, -.42), (.80, 2.64, -.54), (1.22, 2.80, -.60), (1.70, 2.78, -.56), (2.22, 3.00, -.42)],
         hem=[(.34, 1.50, -.32), (.76, 2.02, -.46), (1.20, 1.66, -.56), (1.72, 1.78, -.58), (2.20, 1.10, -.46), (2.62, 2.40, -.26)], bn=['waR', 'waR', 'wbR', 'wbR', 'wbR', 'wbR'], fold=.14, bow=.05),
    dict(sp=[(.07, 1.50, -.13), (.13, 1.46, -.17), (.20, 1.42, -.20), (.27, 1.38, -.22)],
         hem=[(.08, .74, -.24), (.25, .50, -.36), (.44, .80, -.40), (.62, .88, -.32)], bn=['hips'] * 4, fold=.090, bow=.07)]
for r_, vl in enumerate(VEILS):
    cur = []
    for i, (a, e_) in enumerate(zip(vl['sp'], vl['hem'])):
        a, e_ = V(*a), V(*e_); d = e_ - a; side_ = unit(V(-d[1], d[0], 0)); side_ = side_ if side_[1] > 0 else -side_
        z = V(0, 0, vl['fold'] * (1 if i % 2 else -1))
        cur.append([a, a + d * .33 + side_ * vl['bow'] + z * .8, a + d * .68 + side_ * vl['bow'] * .7 + z, e_ + z * .5])
    K.sheet(cur, vl['bn'], 0., .05, r_, 36, 5, end=1.)
    sp = [V(*p) for p in vl['sp']]
    if r_ < 1:
        bn = 'wbR' if r_ == 0 else 'wcR'
        fin(sp + [sp[-1] + (sp[-1] - sp[-2]) * .55 + V(0, .06, 0)], [.028, .026, .022, .018, .012, .001], bn, 9, .7, (0, 0, 1), True, 34, 8)

# ================= paint
def hsh(c, k): return np.modf(np.abs(np.sin(c @ np.array([12.9898 + k, 78.233, 37.719 + 3 * k])) * 43758.5453))[0]
def stars(P, cell, prob, seed=0, size=.20):
    """Point stars of very different sizes; prob (per point) clusters them."""
    c = np.floor(P / cell + seed * 7.31); pos = (c + np.stack([.25 + .5 * hsh(c, k) for k in (1, 2, 3)], 1) - seed * 7.31) * cell
    big = hsh(c, 4) ** 4; r = cell * size * (.45 + 1.5 * big); d = np.linalg.norm(P - pos, axis=1)
    on = hsh(c, 5) < prob; return smooth(1., .45, d / r) * on * (.35 + .65 * np.sqrt(big)), smooth(3.2, .8, d / r) * on * big
def nebula(P, scale=3.2, seed=0.):
    w = np.stack([noise3(P + o + seed, scale, 3) for o in (0., 7.3, 13.1)], 1) - .5
    q = P + w * .55; n = noise3(q + seed, scale * 1.25, 4); n2 = noise3(q * V(1, .6, 1) + 9 + seed, scale * 2.4, 3)
    return smooth(.44, .72, n), smooth(.52, .76, n2), 1 - np.abs(n - .52) * 9
L_A = []
def inlay(pts, w, g=1.): c = K.proj(catmull([V(*p) for p in pts], 120)); L_A.append((cKDTree(c), w * np.sin(np.pi * np.linspace(.04, .96, len(c))) ** .6, g))
inlay([(.02, 2.085, .2), (.11, 2.075, .2), (.22, 2.135, .1)], .008, 1.)
inlay([(.02, 1.96, .25), (.10, 1.95, .2), (.17, 2.02, .12), (.245, 2.12, .06)], .007, .5)
MIR = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)

def void_paint(P, N, body=True):
    q = MIR(P); n1 = noise3(P, 5., 3); n2 = noise3(P, 45., 3)
    dh = np.linalg.norm((P - HEART) * V(1.15, .75, 1.), axis=1); core = np.exp(-(dh / .27) ** 2) if body else np.exp(-(np.linalg.norm(q - hp(.04, 0), axis=1) / .16) ** 2) * .55
    a, m, ridge = nebula(P); c = mix(X('#07040f'), X('#150b33'), smooth(.3, .75, n1))
    c = mix(c, X('#3a1290'), a * (.30 + .70 * core)); c = mix(c, X('#9a1c9c'), m * a * (.20 + .80 * core)); c = mix(c, X('#2a58c8'), smooth(.55, .8, noise3(P + 21, 4., 3)) * a * .45)
    em = c * (a * (.05 + .70 * core ** 1.3))[:, None] + X('#ff3fd0') * (np.clip(ridge, 0, 1) * a * core * .30)[:, None]
    dens = np.clip(a * .9 + core * .8, 0, 1)
    s0 = 0 * n1; s1, h1 = stars(P, .050, .04 + .28 * dens, 2, .13); s2, h2 = stars(P, .125, .10 + .35 * dens, 3, .11)
    st = np.clip(s0 * .6 + s1 + s2, 0, 1)
    c = mix(c, X('#e8dcff'), st); em = em + X('#cdb4ff') * (st * 1.1)[:, None] + X('#7a4cff') * ((h1 * .25 + h2 * .45))[:, None]
    if body:
        # starlight coming through the skin: bright between the ribs, shadowed on each rib
        rib = np.zeros(len(P)); xx = q[:, 0]
        for y, w_, z_ in RIBS: ly = np.interp(xx, [.022, w_ * .55, w_ * .92, w_ * 1.02], [y - .040, y - .022, y + .004, y + .028]); rib = np.maximum(rib, smooth(.028, .007, np.abs(P[:, 1] - ly)) * (xx < w_ * 1.08))
        rib = np.maximum(rib, smooth(.022, .007, xx) * .8)
        lamp = np.exp(-(np.linalg.norm((P - HEART) * V(1.0, .80, .55), axis=1) / .15) ** 2.4) * (P[:, 2] > -.02)
        lit = lamp * (1 - rib * .9) * (.72 + .5 * noise3(P, 28., 3))
        hot = smooth(.10, .02, dh - .02); c = mix(c, X('#a01c80'), np.clip(lit * 1.4, 0, 1)); c = mix(c, X('#ff7ad8'), smooth(.45, .9, lit)); c = mix(c, X('#ffe8fa'), hot * (1 - rib * .5))
        em = em * (1 - rib * lamp * .9)[:, None] + c * (np.clip(lit * 1.1, 0, 1) + hot * .6)[:, None]
        g = np.zeros(len(P)); dk = np.zeros(len(P))
        for t_, w, gl in L_A: d, i = t_.query(q); g = np.maximum(g, smooth(1.1, .7, d / w[i]) * gl); dk = np.maximum(dk, smooth(3.0, 1.3, d / w[i]))
        c = mix(c, X('#04020a'), dk * (1 - g) * .8); em = em * (1 - dk * .7)[:, None]
        c = mix(c, X('#d9b8ff'), g); em = em + X('#a35cff') * (g * .65)[:, None]
    return c, (n2 - .5) * .0009, np.clip(.86 + .2 * (n2 - .5), .78, .95), em

def skin_paint(P, N):
    c, h, ro, em = void_paint(P, N)
    hd = (P - HC) / HH; r2 = np.linalg.norm(hd * V(1, 1.05, .85), axis=1); ih = smooth(.52, .40, r2)
    c = mix(c, mix(X('#0a0616'), X('#1c1040'), smooth(.45, .75, noise3(P, 14., 3))), ih); em = em * (1 - ih)[:, None]
    for c_, R_, sl in K.op: c = mix(c, X('#030106'), smooth(1.9, 1.3, np.linalg.norm(MIR(P) - c_, axis=1) / (np.hypot(*sl) * HH) * 1.3) * ih)
    ins = smooth(.030, .010, np.abs(P[:, 1] - K.my(P)) / HH) * (np.abs(N[:, 1]) > .70) * (hd[:, 2] > .0) * (np.abs(hd[:, 0]) < .22) * ih
    c = mix(c, X('#a1127a'), ins); em = em + X('#ff2fb4') * (ins * .75)[:, None]
    return c, h, ro, em

def seg2(u, v, a, b_): t = np.clip(((u - a[0]) * (b_[0] - a[0]) + (v - a[1]) * (b_[1] - a[1])) / ((b_[0] - a[0]) ** 2 + (b_[1] - a[1]) ** 2), 0, 1); return np.hypot(u - a[0] - t * (b_[0] - a[0]), v - a[1] - t * (b_[1] - a[1])), t
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 7., 3), noise3(P, 55., 3); q = MIR(P); O = np.zeros((len(P), 3)); Z = np.zeros(len(P))
    if k == 1: return void_paint(P, N, False)
    if k == 5:  # a true black disc, light bleeding in only at the very edge
        r = np.linalg.norm((P - SUN)[:, :2], axis=1) / SR
        return O, Z, Z + 1., X('#7a2cff') * (smooth(.84, 1.0, r) ** 2 * .75 * (.55 + .9 * noise3(P, 17., 3)))[:, None] + X('#f4e4ff') * (smooth(.962, .995, r))[:, None]
    if k == 4:  # starlight
        dh = np.linalg.norm(P - HEART, axis=1)
        c = mix(X('#fff6ff'), X('#ff9ae8'), np.where(dh < .3, smooth(.02, .14, dh), .25)); return c, Z, Z + .5, c * 1.15
    if k == 3:  # corona blades
        c = mix(X('#ffffff'), X('#e9b8ff'), smooth(.02, .22, s)); c = mix(c, X('#9a48f5'), smooth(.22, .62, s)); c = mix(c, X('#44128f'), smooth(.62, 1., s))
        return c, Z, Z + .5, c * (1.05 - .55 * smooth(.0, .8, s))[:, None]
    if k == 8:  # tendrils: void to nebula to light
        c = mix(X('#0b0620'), X('#3d1694'), smooth(.05, .5, s + (n - .5) * .3)); c = mix(c, X('#b050e8'), smooth(.5, .8, s)); c = mix(c, X('#f3d8ff'), smooth(.82, 1., s))
        st, _ = stars(P, .028, .35, 4, .18); c = mix(c, X('#f0e6ff'), st)
        return c, Z, Z + .35, c * (.08 + .85 * smooth(.45, 1., s) + st)[:, None]
    if k == 9:  # wing spar and the crown horns: polished void horn with a violet bloom
        a, m, _ = nebula(P); c = mix(X('#0a0718'), X('#35157c'), a * .7); c = mix(c, X('#d8c4f4'), smooth(.86, 1., s)); st, _ = stars(P, .03, .2, 5, .16); c = mix(c, X('#f0e6ff'), st)
        em = c * (st + smooth(.9, 1., s) * .5)[:, None]
        cr = (np.linalg.norm(q - HC - V(.50, .48, -.14), axis=1) < .96) & (P[:, 2] > HC[2] - .48) & (P[:, 1] > HC[1] - .02)
        hc_ = mix(X('#b7a488'), X('#6a4c88'), smooth(.15, .50, s)); hc_ = mix(hc_, X('#1a0a34'), smooth(.45, .75, s)); hc_ = mix(hc_, X('#d650ff'), smooth(.80, 1., s))
        ridge_ = smooth(.7, 1., np.abs(np.sin(s * 55 + n * 2))) * (s < .3); hc_ = mix(hc_, hc_ * .55, ridge_ * .5)
        c = np.where(cr[:, None], hc_, c); em = np.where(cr[:, None], X('#a63cff') * (smooth(.72, 1., s) * .9)[:, None], em)
        return c, (n2 - .5) * .001 - ridge_ * .001 * cr, Z + .34, em
    if k == 2: c = mix(X('#b7a6c9'), X('#fdf8ff'), smooth(.05, .6, s)); return c, Z, Z + .2, c * .06
    # ivory: warm, cool lilac shadow, violet-stained tips
    c = mix(X('#9c8566'), X('#cdbd9f'), smooth(.3, .7, n)); c = mix(c, X('#8d74b4'), smooth(.55, .8, noise3(P, 16., 3)) * .35)
    c = mix(c, X('#6a34bc'), smooth(.62, 1.0, s) * .85); c = mix(c, X('#21084a'), smooth(.93, 1., s) * .7)
    c = mix(c, X('#4a3560'), smooth(.14, .0, s) * .6)
    h = (n2 - .5) * .0005; g = Z.copy(); ro = .60 + .2 * n2; ck = cracks(P, .09, 3, .5, .030)[0] * smooth(.62, .75, noise3(P + 3, 5., 2)) * .6; c = mix(c, X('#4c3660'), ck * .55); h = h - ck * .0012
    d = P - SUN; rr = np.hypot(d[:, 0], d[:, 1] / np.cos(np.radians(TL))); onr = (np.abs(rr - RR) < .06) & (np.linalg.norm(d, axis=1) < RR + .1)
    if onr.any():   # engraved ring
        ang = np.degrees(np.arctan2(d[:, 1], np.abs(d[:, 0]))); u = (rr - RR)
        groove = smooth(.0042, .0022, np.abs(np.abs(u) - .022)); cell = np.floor(ang / 4.2); fx = (ang / 4.2) % 1. - .5; kind = np.floor(hsh(np.stack([cell, cell * 0, cell * 0], 1), 6) * 4)
        xx = fx * .055; gl_ = np.where(kind == 0, smooth(.0052, .003, np.hypot(xx, u)), np.where(kind == 1, smooth(.0034, .0018, np.abs(xx)) * (np.abs(u) < .014), np.where(kind == 2, smooth(.0034, .0018, np.abs(np.hypot(xx, u) - .010)), smooth(.0034, .0018, np.abs(np.abs(xx) + np.abs(u) - .012)))))
        c = np.where(onr[:, None], c * V(.55, .48, .72), c)
        mk = np.maximum(groove, gl_) * onr; c = mix(c, X('#3a1470'), mk); g = np.maximum(g, gl_ * onr * .55); h = h - mk * .0016
    hd = (q - HC) / HH; ih = (np.linalg.norm(hd * V(1, 1, .8), axis=1) < .44) & (P[:, 2] > HC[2] - .14)
    if ih.any():   # the mask: theatre paint on ivory
        x, y, z = hd[:, 0], hd[:, 1], hd[:, 2]; rim = Z.copy()
        for c_, R_, sl in K.op: l_ = (q - c_) @ R_ / HH; rim = np.maximum(rim, smooth(1.72, 1.28, np.hypot(l_[:, 0] / sl[0], l_[:, 1] / (sl[1] + .006))) * (l_[:, 2] > -.02) * ih)
        c = np.where(ih[:, None], mix(X('#dccdb0'), X('#f6efe0'), smooth(.3, .7, n)), c); c = mix(c, X('#8a70b0'), smooth(-.06, -.22, y) * .5 * ih); fine = cracks(P, .042, 9, .55, .024)[0] * smooth(.40, .60, noise3(P + 5, 9., 2)); c = mix(c, X('#4a3428'), np.maximum(ck * .6, fine * .45) * ih); h = h - fine * .0007 * ih
        grow = .5 + .5 * np.sin(np.hypot(z - .10, y - .10) * 150 + noise3(P, 20., 3) * 9); c = mix(c, c * V(.80, .70, .60), smooth(.6, 1., grow) * .35 * ih); h = h + grow * .00035 * ih
        pore = smooth(.70, .80, noise3(P, 90., 2)); c = mix(c, X('#8a6f50'), pore * .25 * ih); c = mix(c, X('#8a5a48'), smooth(.55, .8, noise3(P + 11, 6., 3)) * .25 * ih)
        mk = Z.copy()
        for a_, b_, w0, w1 in (((.285, -.050), (.262, -.190), .017, .001), ((.235, -.045), (.190, -.125), .009, .001)):
            dd, t = seg2(z, y, a_, b_); mk = np.maximum(mk, smooth(1.15, .85, dd / (w0 + (w1 - w0) * t)) * (x > .06))
        for a_, b_, w0, w1 in (((.15, .085), (-.05, .200), .016, .001), ((.17, .115), (.06, .215), .008, .001)):
            dd, t = seg2(z, y, a_, b_); mk = np.maximum(mk, smooth(1.15, .85, dd / (w0 + (w1 - w0) * t)) * (x > .09))
        mk = np.maximum(mk, smooth(1.15, .9, np.abs(x) / .026 + np.abs(y - .052) / .030) * (z > .30))
        dd, t = seg2(x, y, (.012, .185), (.055, .265)); mk = np.maximum(mk, smooth(1.15, .85, dd / (.008 * (1 - t) + .001)) * (z > .08))
        mk = np.maximum(mk, smooth(.0075, .004, np.abs(x)) * (z > .34) * (y > -.02) * (y < .028)) * ih
        sm = Z.copy()
        for path in (((.47, .045), (.36, .040), (.30, .075), (.15, .140), (.02, .160), (-.10, .215)), ((.47, -.040), (.36, -.020), (.27, -.065), (.14, -.060), (.04, -.105), (-.08, -.070)), ((.04, -.105), (.01, -.19)), ((.02, .030), (-.11, .020), (-.22, .065)), ((.36, .040), (.36, -.020))):
            for a_, b_ in zip(path[:-1], path[1:]): dd, _ = seg2(z, y, a_, b_); sm = np.maximum(sm, smooth(.0065, .003, dd))
        sm = sm * ih * (x > .03); c = mix(c, X('#3b2358'), sm * .9); h = h - sm * .002
        c = mix(c, X('#06030c'), rim); c = mix(c, X('#2a0a52'), smooth(.0, .5, mk) * (1 - rim)); c = mix(c, X('#d42ad8'), smooth(.55, 1., mk) * (1 - rim))
        g = np.where(ih, np.clip(smooth(.55, 1., mk) * (1 - rim) * .7, 0, 1), g); h = h - rim * .001 - mk * .0008
    em = X('#b34cff') * g[:, None] + X('#8a3cff') * (smooth(.80, 1., s) * .22 * (~ih))[:, None] + c * (.26 * ih)[:, None]
    return c, h, np.clip(ro, .1, .8), em

# ---- torn, starry veils with real holes (alpha cut)
def veil_paint(r, u, t, P):
    n1 = noise3(P, 9., 3); n2 = noise3(P, 38., 2); a, m, ridge = nebula(P, 2.3, 4.)
    nf = np.where(r == 0, 4., 3.); uu = u * nf + (noise3(P, 2.5, 2) - .5) * .5
    point = 1 - np.abs((uu % 1.) - .5) * 2    # 1 in the middle of each streamer
    edge = .70 + .30 * point ** 2.4 - .14 * (hsh(np.stack([np.floor(uu), r, r * 0 + 1], 1), 2) * point ** .5) + (n2 - .5) * .04
    edge = np.clip(edge, .5, 1.)
    stretch = noise3(np.stack([u * 46 + r * 9, t * 6, r * 3.], 1), 1., 3)
    hole = (stretch > .76 - .06 * smooth(.55, .95, t)) & (t > .50) & (noise3(P + 8, 7., 2) > .47)
    al = ((t < edge) & ~hole).astype(float)
    base = mix(X('#040209'), X('#160a38'), smooth(.0, .6, t))
    c = mix(base, X('#3a18a0'), np.clip(a + .25, 0, 1) * smooth(.15, .85, t) * .9); c = mix(c, X('#5a1268'), m * a * smooth(.3, .8, t) * .7)
    to_edge = edge - t; hem = smooth(.022, .006, to_edge); soft = smooth(.22, .0, to_edge)
    c = mix(c, X('#3c1c86'), soft * .55); c = mix(c, X('#8456d8'), hem)
    fold = .5 + .5 * np.sin(u * np.where(r == 0, 4, 3) * 6.283 + (noise3(P, 2.0, 2) - .5) * 5 + t * 2.5)
    c = c * (.55 + 1.0 * fold ** 2)[:, None] + X('#1c0c40') * (smooth(.75, 1., fold) * smooth(.1, .6, t) * .5)[:, None]
    dens = np.clip(a * .9 + m * .4 - .1, 0, 1)
    s1, h1 = stars(P, .060, .02 + .12 * dens, 12, .12); s2, h2 = stars(P, .170, .05 + .30 * dens, 13, .085)
    st = np.clip(s2, 0, 1); c = mix(c, X('#cfc0f4'), st)
    em = c * (a * .10 * smooth(.2, .7, t) + hem * .30 + soft * .03)[:, None] + X('#9a80e0') * (st * .55)[:, None] + X('#5a30c0') * (h2 * .3)[:, None]
    return c, 1.0 + 0 * n1, em, al

def veils(paint_unused, bn, bi, pair, S):
    VV, FF, UU, WW, at, base, R = [], [], [], [], [], 0, len(K.sheets)
    for r, q in enumerate(K.sheets):
        U, Kn, C = q['U'], q['K'], [catmull(c, q['U']) for c in q['c']]; t = np.linspace(0, q['end'], U); n = len(C) - 1; v, u, w, f = [], [], [], []
        for i in range(n):
            a0, a3 = C[max(i - 1, 0)], C[min(i + 2, n)]
            for j in range(Kn + 1):
                k = j / Kn; p1, p2 = C[i], C[i + 1]
                p = .5 * (2 * p1 + (p2 - a0) * k + (2 * a0 - 5 * p1 + 4 * p2 - a3) * k * k + (3 * p1 - a0 - 3 * p2 + a3) * k ** 3)   # smooth folds
                v.append(p); u.append(np.stack([np.full(U, (i + k) / n), t], 1)); m = np.zeros((U, len(bn)), np.float32); m[:, bi[q['b'][i]]] += 1 - k; m[:, bi[q['b'][i + 1]]] += k; w.append(m)
            for j in range(Kn):
                for g in range(U - 1): o = base + i * (Kn + 1) * U + j * U + g; f += [[o, o + U, o + 1], [o + U, o + U + 1, o + 1]]
        v, u, w, f = np.vstack(v), np.vstack(u), np.vstack(w), np.array(f); uv = np.stack([.005 + u[:, 0] * .99, (r + .01 + u[:, 1] * .98) / R], 1); at.append(np.c_[v, u, np.full(len(v), q['r'])]); VV.append(v); FF.append(f); UU.append(uv); WW.append(w); base += len(v)
    v, f, uv, w, a = np.vstack(VV), np.vstack(FF), np.vstack(UU), np.vstack(WW), np.vstack(at); nr = normals(v, f); O, MK = raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); q = O[m].astype(float)
    col, ro, em, al = veil_paint(np.round(q[:, 5]), q[:, 3], q[:, 4], q[:, :3])
    def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
    A_ = np.zeros((S, S, 3)); A_[m] = al[:, None]; A_ = bleed(A_, MK); colimg = img(col).convert('RGBA'); colimg.putalpha(Image.fromarray((A_[..., 0] * 255).astype(np.uint8)))
    Lv = v * V(-1, 1, 1); wl = np.zeros_like(w)
    for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
    print('veil tris', len(f) * 2)
    return dict(name='membrane', v=np.vstack([v, Lv]), n=np.vstack([nr, nr * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=colimg, orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), emit=img(em * al[:, None]), double=True)
K._sheets = veils
L.finish(out, skin_paint, hard_paint, None, EYE, tex, res=.0075, tris=34000)
