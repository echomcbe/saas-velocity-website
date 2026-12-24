"""ELECTRIC 7. WILDEVOLT, the first to smell rain.
Power: the thunderhead on his shoulders. Rain falls out of it behind him, and where it lands small bulls of light jump up and run with him: The Great Crossing is his own rain, forty thousand strong.
One idea: he walked first because it was too late to be wrong, and the herd that follows him is made of the rain he was looking for.
Impossible body: from the brow to the middle of the back he is weather, a cloud that he pushes through the country like a ship its wave.
Face: broad, low, stubborn and kind; short lashes, eyes that count who is there.
Differs from the class: the only one in full run, a wedge: all weight in front and high, light behind; the only one who is not alone.
Motif: the horn curve, big (hump and cloud), medium (horns), small (the light bulls' horns). 55 storm indigo, 25 silver lilac, 15 rain blue, 5 lemon."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_07'); GLOW = '#ffdf3a'; F = Volt(K, ('#ffcf2e', '#fff6c0')); g = np.random.default_rng(7)
S, L, H = 1.40, .60, .84
def hoof(bone, j, k=1., g_=1.):   # a round bell of horn, closed below, heel lower than the toe
    c = V(j[0], 0, j[2] + .030); K.b.cap(bone, j, c + V(0, .075, 0), .036 * g_, .044 * k, .025); K.hard([c + V(0, .098, -.006), c + V(0, .080, -.003), c + V(0, .056, .003), c + V(0, .030, .009), c + V(0, .012, .013), c + V(0, .001, .013)], np.array([.040, .049, .055, .061, .064, .058]) * k, 2, bone, n=22, seg=30, up=(0, 0, 1))
K.hoof = hoof
K.quad(S=S, L=L, H=H, neck=[(0, 1.28, .62), (0, 1.29, .84), (0, 1.22, 1.02)], head=(0, 1.16, 1.18), tail=[(0, 1.24, -.80), (0, 1.26, -.98), (0, 1.22, -1.18), (0, 1.16, -1.38), (0, 1.12, -1.56), (0, 1.12, -1.72)], tr=(.05, .035, .028, .024, .020, .010), nr=(.30, .25, .20), limb=1.42, wide=1.18, deep=1.14, paw=1.45, hoof=True, waist=.80)
b, B = K.b, K.b.bone; h = K.h
K.long(ml=.54, mw=1.42, deep=1.12, brow=1.2, nose=1.12, cheek=1.05); b.ell('head', h(0, .10, .03), V(.205, .115, .17) * H, .06 * H); b.cap('head', h(.060, .095, .235), h(.215, .115, .10), .036 * H, .040 * H, .03 * H)
b.ell('chest', V(0, 1.42, .30), V(.23, .30, .36), .12); b.ell('chest', V(0, .98, .56), V(.21, .26, .20), .10); b.ell('neck', V(0, 1.05, .84), V(.10, .16, .20), .08)
K.ear((.205, .035, -.05), (.46, -.055, -.08), .070, face=(.2, .4, 1.)); K.freeze()
EG = unit(V(.66, -.02, .75)); ER = .050 * H; EC = seat(K, h(.06, .020, .10), EG, ER); b.cap('head', h(.090, .085, .240), h(.225, .105, .080), .034 * H, .042 * H, .03 * H); socket(K, 'head', EC, EG, ER, (1.0, .60), lid=1.24, k=.02); K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#3c1c06', '#c87a14', '#ffe08a'), pupil=(.62, .36), size=1.02, glow=.4)
MB = [((0, 1.58, .30), (.26, .28, .42)), ((0, 1.44, .74), (.22, .20, .28)), ((.20, 1.24, .46), (.15, .30, .32)), ((0, .92, .66), (.17, .22, .19))]; i0 = len(b.p); bnm = lambda p: 'neck' if p[2] > .66 else 'chest'
for c, r in MB: b.ell(bnm(c), V(*c), V(*r), .10)
K.freeze(); cl_ = lambda P: np.min([np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - V(*c)) / V(*r), axis=1) for c, r in MB], 0); CLOUD = np.array([[*q[2:5], *q[5:8]] for q in b.p[i0:]]); face_free = lambda P: np.linalg.norm((P - K.h(0, -.02, .20)) / V(1, 1, 1.35), axis=1) > .30
Fl = Fleece(F, {'top': ('#34336e', '#625fa8', '#a19cd8', '#d6d0f6', '#fbf8ff'), 'mid': ('#1f2052', '#3e3d82', '#6f6cb4', '#a9a4dc', '#e2dcfa'), 'low': ('#141438', '#26265c', '#43417e', '#6c68aa', '#a09cd0'), 'lit': ('#24245e', '#46449a', '#7470d0', '#b0a8f0', '#fff0c0')})
P, N = scatter_skin(K, 16000, (0, .55, -.30), (.6, 2.1, 1.3), .125, lambda P, N: (cl_(P) < 1.14) & face_free(P), 4)
for p, n in zip(P, N): y = p[1] + .12 * n[1] + g.uniform(-.08, .08); q = g.random(); pal = 'lit' if q < .12 and 1. < y < 1.6 else 'top' if y > 1.56 else 'mid' if y > 1.20 else 'low'; m_ = p[0] < .04; p = p * V(not m_, 1, 1); Fl.tuft(p, n * V(not m_, 1, 1), (0, .6, -.8), g.uniform(.46, .62), pal, bnm(p), mirror=not m_, dome=.24, stand=.85)
print('fleece', len(P))
# ------------------------------------------------------------ horns: two bolts that struck out of his skull and stayed. Thick at the root, a hard corner at every turn, two forks
K.pal('horn', ['#17172f', '#3a3260', '#b8742a', '#ffd04a', '#fffbe4'], glow=(0., 1.1), rough=.5)
def rounded(P_, k=.20):   # a bolt: straight runs, corners just round enough to be one grown piece
    P_ = np.array([V(*q) for q in P_]); C = [P_[0]]
    for a, m_, b_ in zip(P_[:-2], P_[1:-1], P_[2:]): u_ = np.linspace(0, 1, 7)[:, None]; p0, p1 = lerp(m_, a, k), lerp(m_, b_, k); C += list((1 - u_) ** 2 * p0 + 2 * u_ * (1 - u_) * m_ + u_ ** 2 * p1)
    return np.array(C + [P_[-1]])
b.cap('head', h(.10, .125, .04), h(.215, .140, .045), .120 * H, .104 * H, .05 * H)      # boss of the horn, bone out of the skull
HB = catmull([h(.150, .135, .045), h(.300, .125, .06), h(.430, .150, .10), h(.525, .260, .16), h(.560, .390, .23)], 40)      # the horn itself: one smooth buffalo curve
ZG = rounded([HB[-1], h(.690, .470, .27), h(.655, .690, .38), h(.785, .745, .43), h(.735, 1.06, .60)]); HC = even(np.vstack([HB, ZG[1:]]), 92)      # and out of its tip, without a seam, the bolt
tt = np.linspace(0, 1, 92); F.tube(HC, np.interp(tt, [0, .30, .48, .75, 1], [.080, .066, .046, .027, .002]), 'horn', 'head', seg=14, mirror=True, up=(0, 0, 1), raw=True, t=(0, 1))
def fork(k_, pts, r): q = even(rounded([HC[k_ - 2], *pts]), 30); F.tube(q, np.interp(np.linspace(0, 1, 30), [0, .15, 1], [r * .8, r, .0015]), 'horn', 'head', seg=9, mirror=True, up=(0, 0, 1), raw=True, t=(k_ / 92, 1))
fork(47, [h(.500, .520, .34), h(.560, .610, .42), h(.500, .800, .56)], .026); fork(60, [h(.800, .560, .30), h(.830, .690, .34), h(.960, .760, .38)], .022); F.ribbon('halo', HC[46:], .085, 'head', cross=2, mirror=True)
# ------------------------------------------------------------ the thunderhead: three sails of cloud that the run lays back
PC = even(catmull([V(0, 1.42, 1.02), V(0, 1.68, .72), V(0, 1.82, .34), V(0, 1.70, -.06), V(0, 1.50, -.44), V(0, 1.42, -.80)], 100), 34); W0 = np.linalg.norm(np.diff(PC, axis=0), axis=1).sum(); HH = 1.05; tw = lambda x, y0, y1, r0, r1, l=.25: ((x, y0), (x + l * (y1 - y0), y1), r0, r1)
SG = [((.06, .05), (W0 - .35, .06), .10, .11)] + [tw(x, .05, y, r, r * .85) for x, y, r in ((.20, .26, .11), (.45, .50, .14), (.72, .72, .17), (1.00, .58, .15), (1.28, .42, .12), (1.55, .24, .09))]
CP = ('#1a1a44', '#34336e', '#625fa8', '#a9a4dc', '#f0ebff'); F.glass('cloudA', cumulus(SG, W0, HH, CP, 3, 9, .11, bolts=[flash((.40, .42), (1.00, .10), .16, 5), flash((.95, .55), (1.30, .12), .16, 9)], hot='#7f8cff', sun=(-.35, .85)), 1024); F.glass('cloudB', cumulus([(a, b_, r0 * .9, r1 * .85) for a, b_, r0, r1 in SG], W0, HH, CP, 11, 9, .11, bolts=[flash((.62, .60), (.90, .08), .18, 15)], hot='#7f8cff', sun=(-.35, .85)), 1024)
B('veil1', 'chest', V(0, 1.70, .30)); tt = np.linspace(0, 1, 34); hh = np.full(34, HH)
for nm, a, dx, mir in (('cloudA', 0, 0, False), ('cloudB', 34, .12, True)): d = unit(V(np.sin(np.radians(a)), np.cos(np.radians(a)), -.30)); U_ = np.tile(d, (34, 1)); C = PC + V(dx, -.10 - dx * .5, 0); Gd = sail(C, U_, hh, .10 if a else 0., 10, V(1, 0, 0)); F.pane(nm, Gd, np.stack(np.meshgrid(tt, np.linspace(0, 1, 10), indexing='ij'), -1), 'veil1', mir)
# rain, blown back from the foot of the cloud
def rainp(u, v): s_ = noise3(np.stack([u * 34, v * 1.3, 0 * u], 1), 1., 2); a = smooth(.56, .76, s_) * smooth(0, .12, v) * smooth(1, .60, v) * smooth(0, .15, u) * smooth(1, .75, u); c = mix(np.tile(hexc('#c9cfff'), (len(u), 1)), hexc('#ffe68a'), smooth(.55, 1, v)); return c, c * .5, a * .62
F.glass('rain', rainp, 768); B('veil2', 'hips', V(0, 1.3, -.5)); q = np.linspace(0, 1, 12)
for x0, x1, zz in ((.30, .62, .0), (.12, .20, -.25)): A0 = np.stack([x0 + 0 * q, 1.62 - .30 * q, .10 - 1.0 * q + zz], 1); A1 = np.stack([x1 + .25 * q, .20 + .0 * q, -.75 - 1.05 * q + zz], 1); v_ = np.linspace(0, 1, 9); F.pane('rain', A0[:, None] * (1 - v_[None, :, None]) + A1[:, None] * v_[None, :, None] + V(0, .16, 0) * np.sin(np.pi * v_)[None, :, None], np.stack(np.meshgrid(q, v_, indexing='ij'), -1), 'veil2', True)
# ------------------------------------------------------------ the herd: three bulls of light that jump out of the rain
def p_spirit(p, t, x, P, N): c = ramp(['#3f49d0', '#6f8cff', '#a9a4f0', '#ffc84e', '#ffe9a0'], np.clip(t * 1.02 + .16 * N[:, 1], 0, 1)); lo = smooth(.15, -.75, N[:, 1]); c = mix(c, mix(np.tile(hexc('#5a4fc8'), (len(t), 1)), hexc('#d98a3a'), t), lo * .70); ey_, ho_ = smooth(.6, .9, x), smooth(.1, .35, x) * smooth(.75, .55, x); c = mix(c, hexc('#b4541c'), ho_ * .9); c = mix(c, hexc('#2a1c4a'), ey_); return c, 0 * t, 0 * t + .8, c * ((.34 + .30 * t) * (1 - .6 * lo) * (1 - ey_) * (1 - .6 * ho_))[:, None]      # darker belly, x: the eye
F.fn('spirit', p_spirit)
def gait(sw):   # one bull at full gallop: z forward, height about .8. sw: which side leads
    B_ = [((0, .60, .12), (0, .57, -.30), .160, .128, .05), ((0, .725, .15), (0, .66, -.04), .128, .108, .06), ((0, .63, .22), (0, .55, .40), .142, .104, .05), ((0, .50, .17), (0, .50, .02), .125, .105, .06), ((0, .56, .42), (0, .39, .585), .078, .046, .025), ((0, .40, .575), (0, .375, .60), .050, .046, .015), ((0, .46, .28), (0, .44, .12), .060, .070, .05)]
    for q in (1, -1): B_ += [((.045 * q, .600, .455), (.165 * q, .615, .490), .037, .031, .012), ((.165 * q, .615, .490), (.240 * q, .700, .545), .031, .021, .008), ((.240 * q, .700, .545), (.225 * q, .835, .610), .021, .004, .004), ((.075 * q, .565, .420), (.140 * q, .535, .385), .022, .008, .010)]      # horns out, forward and up; ears
    B_ += [((.075 * sw, .50, .20), (.085 * sw, .37, .42), .066, .038, .03), ((.085 * sw, .37, .42), (.085 * sw, .30, .63), .036, .022, .015), ((.085 * sw, .30, .63), (.085 * sw, .265, .675), .030, .026, .008)]      # reaching out
    B_ += [((-.075 * sw, .50, .18), (-.085 * sw, .29, .31), .066, .038, .03), ((-.085 * sw, .29, .31), (-.085 * sw, .20, .15), .035, .021, .015), ((-.085 * sw, .20, .15), (-.085 * sw, .205, .095), .029, .025, .008)]      # folded under
    B_ += [((.080 * sw, .53, -.30), (.090 * sw, .36, -.46), .088, .044, .03), ((.090 * sw, .36, -.46), (.090 * sw, .28, -.70), .038, .021, .015), ((.090 * sw, .28, -.70), (.090 * sw, .30, -.755), .028, .024, .008)]      # pushing off
    B_ += [((-.080 * sw, .53, -.28), (-.090 * sw, .32, -.26), .088, .044, .03), ((-.090 * sw, .32, -.26), (-.090 * sw, .17, -.42), .038, .021, .015), ((-.090 * sw, .17, -.42), (-.090 * sw, .14, -.385), .028, .024, .008)]
    return B_ + [((0, .66, -.40), (0, .76, -.56), .018, .013, .02), ((0, .76, -.56), (0, .74, -.74), .013, .010, .005), ((0, .74, -.74), (0, .67, -.86), .022, .006, .010)]
def bull(o, k, yaw, pitch, bone, sw):
    R_ = rot(pitch, yaw, 0); CP_ = gait(sw)
    def pr(Q):
        for a, b_, r0, r1, m in CP_: Q.cap('x', V(*a), V(*b_), r0, r1, m)
    K.shell(pr, bone, mat=8, res=.0125, gap=-9., tris=int(3600 * min(1, k) ** 1.5)); loc, f = K.parts.pop()[0][:2]; loc, f = kit_.fs.simplify(np.asarray(loc, np.float32), np.asarray(f, np.int32), target_count=int(3600 * min(1, k) ** 1.0), agg=4); loc = loc.astype(float); v = V(*o) + (loc * k) @ R_.T      # built in the middle, then put in its place: shell() cuts off what lies left of the middle
    F.mesh(v, f, 'spirit', np.clip((loc[:, 2] + .66) / 1.10, 0, 1), np.max([smooth(.027, .018, np.linalg.norm(loc - V(s_ * .072, .520, .490), axis=1)) for s_ in (1, -1)] + [.45 * smooth(.055, .080, np.abs(loc[:, 0])) * smooth(.425, .450, loc[:, 2]) * smooth(.560, .580, loc[:, 1])], 0), bone)
HB_ = (((.64, .06, -1.10), 1.12, -16, -5, 'hips', 1, 'veil3'), ((-.20, .92, -1.98), 1.00, -14, 1, 'hips', -1, 'veil4'), ((.36, .60, -2.22), .60, -14, -6, None, -1, 'veil3'), ((-.02, 1.12, -2.72), .54, -14, 2, None, 1, 'veil4'), ((.82, .04, -2.24), .50, -16, -4, None, 1, 'veil3'))      # two large ones in front, three small ones far behind
for o, k, yw, pt, par, sw, bn_ in HB_:
    if par: B(bn_, par, V(*o) + V(0, .5 * k, 0))
    bull(o, k, yw, pt, bn_, sw)
# streaming light that still ties each of them to his flank and tail
def flow_(u, v): n_ = noise3(np.stack([u * 5, v * 2.2, 0 * u], 1), 1., 3) - .5; x = np.abs(u * 2 - 1); a = smooth(1., .25, x + .9 * n_) * smooth(0, .18, v) * smooth(1, .72, v); c = ramp(['#5a62d8', '#8fa8ff', '#ffe27a'], np.clip(v + .4 * n_, 0, 1)); return c, c * .7, a * .75
F.glass('flow', flow_, 512)
for P_, w_, bn in (([V(.24, 1.20, -.35), V(.44, 1.00, -.70), V(.60, .72, -1.15), V(.50, .76, -1.70), V(.38, .86, -2.20), V(.60, .56, -2.26), V(.82, .30, -2.45)], .20, 'veil3'), ([V(.02, 1.32, -.45), V(-.12, 1.46, -1.05), V(-.20, 1.52, -1.95), V(-.12, 1.50, -2.35), V(-.02, 1.44, -2.72), V(.04, 1.40, -3.00)], .20, 'veil4')): F.ribbon('flow', catmull(P_, 30), w_, bn, cross=2)
# ------------------------------------------------------------ hide
def cloudskin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = np.min([np.linalg.norm((A - q[:3]) / q[3:], axis=1) for q in CLOUD], 0); on = smooth(1.20, 1.0, d) * face_free(P); li, re = boil(P, N, .28); return on, ramp(list(CP), np.clip(.26 + .14 * N[:, 1] + .50 * (P[:, 1] - 1.35) + .55 * li, 0, 1)), .02 * re, 0 * P
_b0 = K._skin; sk0 = headhair(K, _b0, lambda A, N, q, P: blaze(A, N, q, P), ['#8e94b8', '#b4bcd8', '#d2daee', '#f2f6ff'])
def skin(P, N): c, hm, ro, em = sk0(P, N); on, c2, h2, e2 = cloudskin(P, N); w = on[:, None]; return c * (1 - w) + c2 * w, hm * (1 - on) + h2 * on, np.maximum(ro, on * .95), em * (1 - w) + e2 * w
K._skin = skin
def streak(A, N, q, P): s_ = noise3(np.stack([(A[:, 2] + .55 * A[:, 1]) * 17, A[:, 1] * 2.2, 0 * A[:, 0]], 1), 1., 2); return smooth(.58, .72, s_) * smooth(.2, -.1, A[:, 2]) * smooth(.55, .85, A[:, 1]) * (np.abs(N[:, 0]) > .3) * .85, hexc('#aeb6e8'), .06
blaze = lambda A, N, q, P: (smooth(.022, -.018, np.abs(q[:, 0] + .012 * np.sin(q[:, 2] * 17)) + .030 * (noise3(q, 13., 2) - .5) - PchipInterpolator([.0, .10, .17, .27, .42, .62], [-.05, -.020, .012, .040, .029, .044])(np.clip(q[:, 2], 0, .62))) * (q[:, 1] > -.03) * (q[:, 2] > .05), hexc('#d9dee8'), 0.)
K.coat('#565c98', '#3b3f7c', '#2e3068', 'fur', .042, 1.1, marks=[blaze, K.m_head('#7a7fb4', (.13, -.06, .20), (.06, .05, .16), .5), K.m_head('#8f92bc', (0, -.12, .48), (.12, .05, .08), .6)], legs='#2c2d64', nose='#241f42', mouthc='#1a1020', tone=.30, gap=.35, sizef=lambda p: np.where(np.linalg.norm(p - K.hc, axis=1) < .62 * H, .016, .042))
K.pal('tuft', ['#2b2d5c', '#7a7fb4', '#ffe27a'], glow=(0, .5), rough=.8)
for i in range(7): a = 2 * np.pi * i / 7; K.leaf(K.tail[0] * 0 + V(np.cos(a) * .012, 1.12 + np.sin(a) * .012, -1.68), (np.cos(a) * .35, np.sin(a) * .3 - .05, -1), (np.cos(a), np.sin(a), 0), .30, .040, 'tuft', 'tail4', 'blade', bend=.12, mirror=False)
_h0 = K._hard
def hard(k, P, sv, N, ed):
    if k == 2: e = smooth(.09, .0, P[:, 1]); c = mix(np.tile(hexc('#141232'), (len(P), 1)), hexc('#ffd84a'), e * .85); return c, 0 * e, np.full(len(P), .55), hexc('#ffcf2e')[None] * (e * .8)[:, None]
    return _h0(k, P, sv, N, ed)
K._hard = hard
# ------------------------------------------------------------ the charge
K.pose = {'hips': [.05, 0, 0], 'spine': [.03, 0, 0], 'chest': [.03, .04, 0], 'neck': [.16, .16, 0], 'head': [.24, .26, .04], 'tail0': [-.25, 0, 0]}
R = Rig(K); fj, bj = K.fr[3], K.bk[3]
R.leg(['faR', 'fbR', 'fcR'], V(fj[0], 0, fj[2] + .03), (.20, .38, 1.12), [.55, 0, 0], guess=(-1.0, 0, 0, .9)); R.leg(['faL', 'fbL', 'fcL'], V(-fj[0], 0, fj[2] + .03), (-.17, .02, .62), [.0, 0, 0])
R.leg(['baR', 'bbR', 'bcR'], V(bj[0], 0, bj[2] + .03), (.20, .10, -1.02), [.75, 0, 0], guess=(.5, 0, 0, .3)); R.leg(['baL', 'bbL', 'bcL'], V(-bj[0], 0, bj[2] + .03), (-.20, .03, -.62), [.25, 0, 0], guess=(.2, 0, 0, .3))
wonder(K, trace='sparks', power=(0, 1.75, .3), reach=.75)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0100, tris=67000)
