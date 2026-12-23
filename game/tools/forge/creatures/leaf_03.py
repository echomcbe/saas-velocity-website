"""LEAF 3. FOLIVEER, the leaf that looks back.

One idea: a chameleon that hides by being the most beautiful autumn leaf in the rainforest, and then rolls one eye at you.

Why each part is there (real chameleon -> what it became)
  flat body    a chameleon is as thin as a leaf, high and narrow. Seen from the side its outline is a leaf: pointed in front, wide in the middle, pointed at the stalk.
  the midrib   the line along its flank is the midrib of the leaf, with side veins that run out to the back and the belly.
  the colours  real leaves turn from the edge inwards and the veins stay green longest. He turns from the head (fresh green) to the tail (deep red) by the same rule.
  the crest    the saw-edge of a leaf, as the comb of little leaves chameleons carry on back and throat.
  the casque   the helmet of a veiled chameleon, folded like the tip of a young leaf.
  turret eyes  two cones of layered rings. They move one by one: one looks at us, the other one checks the way out.
  mitten feet  two bundles of toes that hold the branch like tongs; one forefoot hangs in the air, the famous slow, rocking step.
  the ring     the tail is the leaf stalk. It rolls down into a perfect fern spiral with small leaves on its outer edge.
Motif: the saw-toothed leaf edge, big (outline), medium (crest, casque), small (fern leaflets, lips).
Colour: 60 green to gold, 30 orange to red, 10 bright amber in the eyes, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
K = Beast('leaf_03'); GLOW = '#e8b04a'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(33)
# ------------------------------------------------------------------ colours
K.pal('turn', ['#5fae35', '#d9c33a'], rough=.6); K.pal('fern', ['#c8442a', '#e8792f'], rough=.6)
K.pal('turret', ['#5fae35'], rough=.55); K.pal('ball', ['#140a06'], rough=.18); K.pal('spark', ['#fff6e0', '#ffffff'], glow=.9)
K.pal('claw', ['#4a3018', '#a98350', '#f0dcae'], rough=.45); K.pal('trunk', ['#4a3625', '#6b5036', '#8a6b48', '#6b5036'], rough=.85); K.pal('young', ['#3f8a30', '#78b83c', '#c4e060'], rib='#e4f3a4', rough=.62); K.pal('vine', ['#4c6a2a', '#7fa03c'], rough=.7)
# ------------------------------------------------------------------ body: thin and high, on four bent stilts over a branch
K.S, K.L, K.H = .8, .4, .62; H = K.H; K.hc = V(0, .665, .66); NK = V(0, .60, .42); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('perch', 'root', [0, .07, 0]); B('hips', 'root', [0, .53, -.32]); B('spine', 'hips', [0, .56, -.04]); B('chest', 'spine', [0, .55, .22]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.03, -.14)); B('jaw', 'head', K.hc + V(0, -.10, .0) * H)
b.ell('spine', [0, .565, -.03], [.108, .300, .33], .09, rot(5)); b.ell('chest', [0, .545, .22], [.096, .212, .23], .09); b.ell('hips', [0, .535, -.32], [.090, .185, .21], .08, rot(-8)); b.ell('spine', [0, .43, .02], [.090, .125, .26], .08)
b.slab('neck', V(0, .58, .28), V(0, .635, .54), .165, .120, V(1, 0, 0), .56, .07)
# the tail is the leaf stalk: over a small bridge and down into a spiral
TC, TR0 = V(0, .455, -.905), .290
th = np.linspace(0, 2.35 * 2 * pi, 150); sr = lerp(TR0, .040, (th / th[-1]) ** .92); SP = np.c_[th * 0, TC[1] + sr * np.cos(th), TC[2] - sr * np.sin(th)]
TP = np.vstack([catmull([V(0, .555, -.44), V(0, .625, -.58), V(0, .705, -.73), V(0, .744, -.86), SP[2]], 26)[:-1], SP[2:]]); tl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TP, axis=0), axis=1))]; tl /= tl[-1]; tq = np.linspace(0, 1, 74); TP = np.stack([np.interp(tq, tl, TP[:, i]) for i in range(3)], 1); TRD = np.interp(tq, [0, .10, .25, .6, .9, 1], [.100, .066, .048, .034, .024, .022]); NB = 8; p_ = 'hips'
for i in range(NB): p_ = B(f'tail{i}', p_, TP[int(i / NB * 73)])
K.tail = [TP[int(q)] for q in np.linspace(0, 73, 6)]
tb = lambda q: f'tail{min(NB - 1, int(q * NB))}'
for i in range(73): b.slab(tb((i + .5) / 73), TP[i], TP[i + 1], TRD[i], TRD[i + 1], V(1, 0, 0), .80, .05 if i < 6 else .006)
b.ell(f'tail{NB - 1}', TP[-1], V(.8, 1, 1) * .031, .01)
# legs: slim, elbows and knees out
S_, E_, W_ = V(.070, .49, .29), V(.225, .375, .19), V(.078, .190, .33); A_, N_, F_ = V(.065, .50, -.31), V(.235, .415, -.19), V(.078, .190, -.32)
for n, par, (p0, p1, p2), r in (('f', 'chest', (S_, E_, W_), (.050, .031, .022)), ('b', 'hips', (A_, N_, F_), (.056, .033, .023))):
    K.pair(n + 'a', par, p0); K.pair(n + 'b', n + 'a', p1); K.pair(n + 'c', n + 'b', p2); b.cap(n + 'aR', p0, p1, r[0], r[1], .035); b.ell(n + 'aR', lerp(p0, p1, .42), [r[0] * .92, np.linalg.norm(p1 - p0) * .42, r[0] * 1.10], .03, align(p1 - p0)); b.cap(n + 'bR', p1, p2, r[1], r[2], .02); b.ell(n + 'bR', lerp(p1, p2, .30), [r[1] * 1.06, np.linalg.norm(p2 - p1) * .30, r[1] * 1.12], .02, align(p2 - p1)); b.ell(n + 'bR', p1, V(1, 1, 1) * r[1] * 1.02, .012)
# mitten: two bundles of toes, one outside and one inside the branch, like tongs
for bn, w, outer in (('fcR', W_, 2), ('bcR', F_, 3)):
    b.ell(bn, w + V(-.004, -.022, .012), [.034, .030, .042], .02)
    for sd, m in ((1, outer), (-1, 5 - outer)):
        for i in range(m):
            z = (i - (m - 1) / 2) * .025; k = 1.05 if m == 2 else .92; a, c, e = w + V(sd * .012, -.030, .012 + z * .7), w + V(sd * .050, -.064, .020 + z), w + V(sd * .046, -.110, .024 + z * 1.12); b.cap(bn, a, c, .022 * k, .0200 * k, .012); b.cap(bn, c, e, .0200 * k, .0135 * k, .009); K.claws.append((bn, e + V(0, -.004, 0), V(-sd * .55, -1, .15), .62))
# ------------------------------------------------------------------ head: wedge of a leaf tip, tall casque, wide closed mouth
h, c, e = K.h, K._c, K._e; K.nz = .42; K.nos = []
e('head', (0, .0, -.03), (.150, .150, .215), .06); b.slab('head', h(0, .000, .08), h(0, -.040, .345), .138 * H, .064 * H, V(0, 1, .1), .74, .06 * H); e('head', (0, -.038, .368), (.056, .044, .044), .03)
b.slab('head', h(0, .060, -.030), h(0, .430, -.330), .215 * H, .040 * H, V(1, 0, 0), .40, .06 * H); b.cap('head', h(0, .190, .100), h(0, .500, -.375), .020 * H, .010 * H, .025 * H)   # casque and its middle fold
c('head', (.080, .105, .220), (.118, .150, .060), .024, .026, .03); c('head', (.118, .150, .060), (.075, .310, -.190), .026, .020, .035); c('head', (.075, .310, -.190), (.008, .490, -.370), .020, .010, .03); c('head', (.080, .105, .220), (.034, .004, .365), .022, .015, .03)  # rim from the nose over the eye up to the tip
e('head', (.056, .026, .225), (.050, .056, .120), .05); e('head', (0, .050, .200), (.070, .050, .130), .06); e('head', (.108, -.075, -.085), (.052, .115, .120), .05); b.slab('jaw', h(0, -.112, -.06), h(0, -.096, .325), .122 * H, .050 * H, V(0, 1, 0), .44, .05 * H); e('jaw', (0, -.168, .030), (.046, .070, .185), .06)
b.cut('head', h(.040, .006, .376), V(.008, .007, .010) * H, .008 * H); K.mouth(-.084, -.05, .43, .0015, .25, 1.); b.p.pop(); my0 = K.my; K.my = lambda P: my0(P) + H * .044 * smooth(.09, -.06, (P[:, 2] - K.hc[2]) / H) ** 1.5  # the corner of the mouth lifts a little
EC, ER, EA = h(.112, .042, .142), .112 * H, unit(V(.86, .06, .42)); K.pair('eye', 'head', EC)
b.ell('head', h(.080, .040, .135), V(.075, .112, .115) * H, .03 * H)
K.freeze(); K.claw(1.)
# the midrib stands out along the flank, from the cheek to the stalk
MR = []
for z, y in ((.40, .560), (.26, .575), (.10, .590), (-.06, .592), (-.22, .580), (-.36, .570), (-.47, .575)): p, n = K.hit(V(0, y, z), V(1, 0, 0), .4); MR.append(p)
MR = catmull(MR, 40)
rw = lambda i: np.interp(i, [0, 9, 30, 39], [.002, .009, .012, .006])
for i in range(39): z = MR[i][2]; b.cap('neck' if z > .36 else 'chest' if z > .10 else 'spine' if z > -.20 else 'hips', MR[i] - V(.004, 0, 0), MR[i + 1] - V(.004, 0, 0), rw(i), rw(i + 1), .012)
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.asarray(t) * .98 + 2 * K.T(pal), x]), 8, bone, mir))
def tube(pts, rad, pal, bone, n=36, seg=10, gnarl=0., tw=3., up=(0, 1, 0)):
    C = catmull(pts, n); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(*up)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); Q = np.cross(A, T); a = np.linspace(0, 2 * pi, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1; F = []
    for i in range(n - 1):
        for j in range(seg): F += [[i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1]]
    F = np.array(F); q = v[F[seg]]; F = F if np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) - C[0]) > 0 else F[:, ::-1]; mesh(v, F, np.repeat(t, m), np.tile(a / (2 * pi), n), pal, bone, False); return C
def hood(v):
    u = unit(V(0, 1, 0) - EA * EA[1]); r = v - EC; z = (r @ EA) / ER; y = (r @ u) / ER; k = smooth(.60, .765, z); return v + np.outer(np.where(y > 0, -.36 * y, .10 * -y) * k * ER, u) + np.outer(k * smooth(.0, .25, y) * .030 * ER, EA)
def turn(prof, pal, bone, c_, ax, seg=30):
    """A shape turned on a lathe round the eye axis: prof = (radius, height, t)."""
    R = align(ax); a = np.arange(seg) / seg * 2 * pi; v = np.vstack([c_ + ax * q[1] + (R[:, :1] * np.cos(a) + R[:, 2:] * np.sin(a)).T * q[0] for q in prof]); m = len(prof); v = hood(v) if pal == 'turret' else v; f = np.array([q for i in range(m - 1) for j in range(seg) for q in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); z = v[f[0]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - c_ + ax * .02) > 0 else f[:, ::-1]; mesh(v, f, np.repeat([q[2] for q in prof], seg), np.tile(a / (2 * pi), m), pal, bone, True)
# ------------------------------------------------------------------ turret eyes: five layered rings, a small round window, an amber eye
rings = [(1.06, -.45), (1.05, -.10)]
for r0, r1, z0, z1 in ((1.02, .90, .06, .26), (.87, .75, .25, .43), (.72, .60, .42, .57), (.575, .47, .56, .68), (.445, .345, .67, .765)): rings += [(r0, z0), (lerp(r0, r1, .35), lerp(z0, z1, .55)), (r1, z1)]
rings += [(.310, .772), (.290, .73)]; n_ = len(rings); turn([(r * ER, z * ER, i / (n_ - 1)) for i, (r, z) in enumerate(rings)], 'turret', 'eyeR', EC, EA)
br, bz = .345, .505; pr = [(br * np.sin(q), bz + br * np.cos(q), q / 1.35) for q in np.linspace(1.35, .02, 10)]; turn([(r * ER, z * ER, t) for r, z, t in pr], 'ball', 'eyeR', EC, EA, 24)
sp_ = EC + EA * (bz + br * .93) * ER + (V(0, 1, 0) * .115 - unit(np.cross(V(0, 1, 0), EA)) * .085) * ER; turn([(r * ER, z * ER, .5) for r, z in ((.036, -.02), (.028, .016), (.002, .025))], 'spark', 'eyeR', sp_, EA, 8)
# ------------------------------------------------------------------ crest, throat comb, casque lobes: the toothed edge of the leaf
def tooth(p, d, L_, w, bone, lean=0., pal='turn', side=.12, m=7): K.leaf(np.asarray(p, float), d, V(1, 0, 0) + V(0, 0, 0), L_, w, pal, bone, 'leaf', lean, side, .12, False, thick=.004, m=m)
n_ = 21
for i in range(n_):
    t = i / (n_ - 1); z = lerp(.40, -.50, t); p, n = K.hit(V(0, .56, z), V(0, 1, 0), .5); L_ = np.interp(t, [0, .3, .62, 1], [.085, .150, .165, .095]); bn = 'neck' if z > .36 else 'chest' if z > .10 else 'spine' if z > -.20 else 'hips'; tooth(p - n * .018, V(0, 1., -.95 - .35 * t), L_, L_ * .25, bn, .10 * (-1) ** i, 'turn', .14, 9)
for i, (z, y0, L_, bn) in enumerate([(.30, -.12, .040, 'jaw'), (.235, -.13, .050, 'jaw'), (.165, -.14, .060, 'jaw'), (.09, -.15, .068, 'jaw'), (.01, -.15, .072, 'jaw'), (-.07, -.15, .066, 'jaw')]): p, n = K.hit(h(0, y0 + .04, z), V(0, -1, 0), .4); tooth(p - n * .012, V(0, -1., -.75), L_ * 1.15, L_ * .25, bn, .08 * (-1) ** i, 'turn', .16)
for i, z in enumerate(np.linspace(.30, -.30, 13)): p, n = K.hit(V(0, .48, z), V(0, -1, 0), .5); tooth(p - n * .012, V(0, -.62, -1.), np.interp(i, [0, 5, 12], [.052, .072, .045]), .020, 'chest' if z > .10 else 'spine' if z > -.2 else 'hips', .08 * (-1) ** i)
for (x, y, z), d, L_, w in (((.070, .235, -.235), (.34, .14, -1.), .225, .040), ((.095, .110, -.210), (.80, .02, -1.), .200, .036), ((.105, -.030, -.180), (1.0, -.36, -.9), .155, .030)): p = h(x, y, z); K.leaf(p, V(*d), V(1, .15, .35), L_, w, 'turn', 'head', 'leaf', -.16, .10, .24, True, thick=.004, m=11)
for i, t in enumerate(np.linspace(.12, .92, 7)): q0, q1 = V(0, .215, .080), V(0, .490, -.365); p = h(*lerp(q0, q1, t)); tooth(p, V(0, 1., -.42), .040 + .030 * np.sin(pi * t), .017, 'head', .06 * (-1) ** i, 'turn', .05, 6)
# ------------------------------------------------------------------ fern leaflets on the outer edge of the spiral, in pairs
T_ = unit3(np.gradient(TP, axis=0)); n_ = 44
for i in range(n_):
    t = .13 + .83 * (i / (n_ - 1)) ** .96; j = t * 73; at_ = lambda A: V(*[np.interp(j, np.arange(74), A[:, q]) for q in range(3)]); tp, tt_, tr = at_(TP), unit(at_(T_)), np.interp(j, np.arange(74), TRD); O = np.cross(tt_, V(1, 0, 0)); O = O if O @ (tp - (TC if t > .22 else V(0, .40, -.75))) > 0 else -O; L_ = np.interp(t, [.13, .24, .46, .60, 1], [.085, .125, .105, .046, .020])
    for sg in (-1, 1): K.leaf(tp + O * tr * .80 + V(sg * tr * .28, 0, 0), O + tt_ * .55 + V(sg * .34, 0, 0), V(sg, 0, 0) - O * .3 * sg * sg, L_, L_ * .27, 'fern', tb(t), 'leaf', -.12, .10, .14, False, thick=.0025, m=5)
# ------------------------------------------------------------------ the branch he stands on (its own bone `perch`, so that the game can hide it when he walks)
tube([(.03, .115, .86), (-.01, .082, .66), (.01, .070, .38), (.0, .070, .0), (-.01, .068, -.40), (.012, .064, -.72), (-.02, .058, -.98), (.01, .070, -1.10)], [.036, .050, .058, .066, .064, .062, .052, .034], 'trunk', 'perch', 60, 13, .07, 1.1)
tube([(.0, .080, .60), (.09, .12, .74), (.17, .19, .84), (.21, .27, .90)], [.034, .024, .016, .008], 'trunk', 'perch', 14, 8, .05); tube([(.0, .066, -.80), (.11, .066, -.92), (.22, .052, -.99)], [.034, .024, .014], 'trunk', 'perch', 10, 8, .05)
for p, d, L_ in (((.21, .27, .90), (.35, .8, .5), .16), ((.18, .21, .855), (.9, .35, .2), .15), ((.135, .16, .80), (-.35, .8, .6), .13)): K.leaf(V(*p), V(*d), V(.2, .6, 1.), L_, L_ * .32, 'young', 'perch', 'leaf', -.15, .05, .2, False, thick=.0035, m=8)
# ------------------------------------------------------------------ paint: he turns like a leaf, from the edge inwards and from the tail forwards
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
AUT = ['#3f9a32', '#62b236', '#93c23a', '#d6c536', '#eda22f', '#e8742c', '#cf4428', '#a82a28', '#7f1d28']
TT = cKDTree(TP)
def along(P):  # 0 at the nose, 1 at the tip of the tail
    d, j = TT.query(P * V(0, 1, 1), workers=-1); z = P[:, 2]; body = np.interp(z, [-.46, -.20, .10, .40, .66, 1.1], [.62, .50, .34, .17, .07, 0.]); on = smooth(-.40, -.52, z) * smooth(.22, .16, d); return body * (1 - on) + on * (.62 + .38 * j / 73.)
MZ = MR[::-1]
def rib(P):  # height above the midrib in half heights of the leaf, signed; way along it
    y = np.interp(P[:, 2], MZ[:, 2], MZ[:, 1]); up = np.interp(P[:, 2], [-.52, -.35, -.05, .25, .42], [.09, .16, .280, .195, .12]); dn = np.interp(P[:, 2], [-.52, -.35, -.05, .25, .42], [.09, .19, .310, .225, .12]); d = P[:, 1] - y; return d / np.where(d > 0, up, dn), d
def veins(P):
    u, d = rib(P); a = np.abs(u); on = smooth(-.55, -.46, P[:, 2]) * smooth(.36, .29, P[:, 2]) * smooth(.128, .112, np.abs(P[:, 0])); s_ = (-P[:, 2] - .16 * a + .07 * a * a * a) / .088 + (d > 0) * .5; f = np.abs((s_ % 1) - .5); side = smooth(.5 - .095 * (1.15 - .75 * a), .5 - .035 * (1.15 - .75 * a), f) * smooth(1.08, .90, a); return np.clip(side, 0, 1) * on, a, on, 1 - (2 * f) ** 2
def grad_(P, shift=0.): return ramp(AUT, np.clip(along(P) + shift, 0, 1))
def leafskin(A, N, q, P):
    v, a, on, pf = veins(P); w = noise3(P, 5., 3) - .5; sh = .10 * w + on * (.17 * smooth(.35, 1., a) - .05) - .16 * v; c_ = grad_(P, sh); _, i, ed = cracks(P * V(.4, 1, 1), .021, 5, .4); net = on * smooth(.14, .02, ed) * (1 - v); c_ = c_ * (1 + on * (.24 * pf - .15))[:, None]; c_ = mix(c_, c_ * V(1.12, 1.10, .9) + V(.05, .06, .01), net * .55); sp = smooth(.66, .74, noise3(P, 26., 2)) * smooth(.35, .9, a) * on * (1 - v); c_ = mix(c_, c_ * V(.72, .42, .30), sp * .8); c_ = mix(c_, c_ * 1.25 + V(.10, .09, .02), v * .55); return np.ones(len(P)), mix(c_, c_ * V(1.10, 1.06, .80) + V(.10, .08, .01), smooth(-.15, -.85, N[:, 1]) * .6), 0.
MRF = np.stack([np.interp(np.linspace(0, 39, 500), np.arange(len(MR)), MR[:, j]) for j in range(3)], 1)
def ribm(A, N, q, P): d, i = cKDTree(MRF).query(A, workers=-1); k = np.interp(i / 500 * 39, [0, 9, 30, 39], [.003, .016, .019, .010]); return smooth(k, k * .6, d) * .85, mix(X('#b8d858'), X('#f2c25a'), smooth(.1, -.3, P[:, 2])), 0.
def legs(A, N, q, P): lw = smooth(.115, .15, A[:, 0]) * smooth(.52, .44, P[:, 1]) + smooth(.30, .24, P[:, 1]) * (np.abs(P[:, 2]) < .60); r = .5 + .5 * np.sin(P[:, 1] * 95 + A[:, 0] * 30); return np.clip(lw, 0, 1) * smooth(.62, .82, r) * .35, X('#7a3a1c'), 0.
def rim(A, N, q, P): return K._rim(A, N, q, P)
RL = catmull([V(.108, .140, .120), V(.118, .150, .060), V(.098, .235, -.070), V(.075, .310, -.190), V(.040, .405, -.285), V(.012, .480, -.360)], 26); RL = np.array([K.hit(h(*q), V(.9, .62, .12), .2)[0] for q in RL]); RL = [(q - K.hc) / H for q in RL]
K._rim = K.m_line('#c9d65c', RL, .0080, head=True)
def lips(A, N, q, P): d = (P[:, 1] - K.my(P)) / H; z = q[:, 2]; ok = smooth(-.060, -.020, z) * (np.abs(q[:, 0]) < .2) * (z < .5); ln = smooth(.0055, .0015, np.abs(d)); pale = smooth(-.034, -.012, d) * smooth(-.004, -.010, d) * .60; return np.maximum(ln, pale) * ok, mix(X('#b5cf58'), X('#2c4014'), ln), 0.
def nostril(A, N, q, P): return smooth(1.2, .8, np.linalg.norm((hq(q) - V(.043, .006, .380)) / V(.010, .008, .012), axis=1)), '#24350f', 0.
K.coat('#5fae35', '#5fae35', '#d6c536', 'scales', .020, .30, tone=.13, gap=.16, nose=None, mouthc='#26180c', marks=[leafskin, legs, ribm, rim, lips, nostril], flow=lambda p, n_: unit3(np.tile(V(0, -.15, -1.), (len(p), 1))), sizef=lambda p: np.where(np.linalg.norm(p - K.hc, axis=1) < .36 * H, .013, .019))
skin0, pal0 = K._skin, K._pal
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); v, a, on, pf = veins(P); return c_, hm + .0045 * v + .0050 * on * np.sqrt(np.clip(pf, 0, 1)) + .0008 * on * (noise3(P, 60., 2) - .5), ro, em
RC_ = ['#4f9f33', '#d9c93c', '#5fae35', '#e8a02e', '#4f9f33', '#d9c93c', '#3a7a2a']
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p)
    if nm in ('turn', 'fern'):
        c_ = grad_(P, (.14 if nm == 'turn' else .0) + .20 * (t - .35) + .10 * x * t); r = smooth(.16, .05, x) * smooth(1., .8, t); v = (t * 6 - x * 1.5) % 1; ln = smooth(.2, .05, np.abs(v - .5)) * smooth(1., .7, x) * smooth(.05, .15, t); c_ = mix(c_, c_ * 1.2 + V(.16, .13, .03), np.maximum(r * .8, ln * .22)); c_ = c_ * (1 - .30 * smooth(.80, 1., x))[:, None]; hm = hm + .0012 * r
    elif nm == 'turret':
        k = t * (len(rings) - 1); band = np.clip(np.floor((k - 1.5) / 3) + 1, 0, 5).astype(int); C5 = np.array([X(q) for q in ('#418f33', '#5aa838', '#7db53a', '#a9bf40', '#d2b13c', '#c98a2e')]); c_ = C5[band]; fr = ((k - 1.5) / 3) % 1; c_ = c_ * (1.10 - .62 * smooth(.30, .0, fr))[:, None]; c_ = c_ * (.90 + .20 * smooth(.3, .7, .5 + .5 * np.sin(x * 2 * pi * 26)))[:, None]; c_ = mix(c_, X('#1c1408'), smooth(len(rings) - 3.2, len(rings) - 2., k))
    elif nm == 'ball':
        ir = mix(X('#f0a92e'), X('#a8420c'), smooth(.34, .80, t)); ir = ir * (1 - .45 * smooth(.02, .30, (P @ V(0, 1, 0) - (EC + EA * bz * ER)[1]) / ER))[:, None]; ir = ir * (.85 + .3 * (.5 + .5 * np.sin(x * 2 * pi * 22)))[:, None]; pu = smooth(.48, .42, t); c_ = mix(ir, X('#0d0604'), pu); c_ = mix(c_, X('#2a1206'), smooth(.80, .95, t)); em = ir * ((1 - pu) * smooth(.95, .8, t) * .16)[:, None]
    elif nm == 'trunk':
        a = x * 2 * pi; Q = np.c_[np.cos(a) * 1.1, np.sin(a) * 1.1, P[:, 2] * 5.]; g = noise3(Q, 2.6, 3); q = np.abs(noise3(Q * V(1, 1, .4) + 9, 3.6, 2) - .5); cr = smooth(.06, .010, q); c_ = c_ * (.74 + .5 * smooth(.3, .7, g))[:, None] * (1 - .55 * cr)[:, None]; hm = hm - .004 * cr + .002 * (g - .5); ms = smooth(.30, .75, N[:, 1]) * smooth(.48, .60, noise3(P, 9., 3) + .02); c_ = mix(c_, mix(X('#4a7a28'), X('#a6c44a'), noise3(P, 70., 2)), ms * .9)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.60, .50, .46); K.alive = .10
# ------------------------------------------------------------------ pose: the slow rocking step. Three feet hold the branch one behind the other, the near forefoot reaches out, one eye on us
PO = {}
def step(side, J, names, d, tilt=(0, 0, 0)):
    """Moves a foot by d; elbow follows by itself, the mitten keeps its grip (tilt turns it)."""
    from scipy.optimize import minimize
    m = V(1 if side == 'R' else -1, 1, 1); A, E, W = [q * m for q in J]; T = W + V(*d); ro = lambda a: Rotation.from_euler('xyz', a)
    def f(a): R1, R2 = ro(a[:3]), ro(a[3:]); e_ = A + R1.apply(E - A); w = e_ + (R2 * R1).apply(W - E); return 400 * ((w - T) ** 2).sum() + .02 * (a ** 2).sum() + 6 * max(0, (E - e_)[0] * m[0] - .02) ** 2
    a = minimize(f, np.zeros(6), method='BFGS').x; R3 = ro(tilt) * (ro(a[3:]) * ro(a[:3])).inv(); PO[names[0] + side] = list(a[:3]); PO[names[1] + side] = list(a[3:]); PO[names[2] + side] = list(R3.as_euler('xyz')); print('step', side, names[0], np.round(np.sqrt(((f(a))) / 400), 3))
JF, JB = (S_, E_, W_), (A_, N_, F_); FN, BN = ('fa', 'fb', 'fc'), ('ba', 'bb', 'bc')
step('R', JF, FN, (.050, .115, .170), (-.35, .1, -.15)); step('L', JF, FN, (.050, .0, -.030)); step('R', JB, BN, (-.040, .0, .100)); step('L', JB, BN, (.040, .0, -.075))
K.pose = dict(neck=[.02, .20, 0], head=[.06, .34, .05], eyeR=[.05, -.10, 0], eyeL=[-.35, .75, 0], **PO, root=[0, -.72, 0])
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
K.save(res=.0052, tris=88000, head_tex=2.0)
