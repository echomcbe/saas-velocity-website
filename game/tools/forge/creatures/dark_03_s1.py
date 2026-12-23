"""DARK 3, the young ones of Snagwraith. AGE 1: SNAGLET, a white powder puff on a twig, with moon eyes that take up most of it and a mouth that surprises even itself. AGE 2: SNAGGLOOM, bark-coloured feathers have come in at random, it stands stiff as a post in plain sight, and one eye always stays open to check whether it is working (dark_03_s2.py runs this file with AGE = 2).
Power: the two moons in the eyes, and one more, no bigger than a cherry, that shimmers through the down of the breast; later it hangs in a first narrow crack of bark.
MARK       The moon in the breast: a shimmer in the down, a sliver in a crack, the full moon in the open hollow. The eyes are the same moons in all three ages.
SHAPE      A ball with two eyes. Then a post with two eyes, one of them pretending.
COLOUR     Moon white with a breath of lavender; indigo bark that takes over feather by feather; pale gold only for the moon in the breast."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = 1
os.environ['STAGE'] = str(AGE)
from plans import *
import plans, hero, kit
from darkkit import *
import darkkit as dk
from fairykit import borrow
GLOW = '#8f7cff'; ID = f'dark_03_s{AGE}'; A_ = lambda one, two: one if AGE == 1 else two; T1 = AGE == 1; PALE = X('#fff2cc')
borrow(globals(), 'dark_03', 'Potoo', 'lid', 'moon')
K = use(Potoo(ID)); b = K.b; K.alive = .10; K.shade = (.50, .48, .74); K.orn = 1.; plans.STAGE = 3
H, hc = A_((.80, V(0, .405, .045)), (.72, V(0, .905, .035))); K.H, K.hc = H, hc; OC, MR = A_((V(0, .185, .158), .030), (V(0, .560, .120), .040)); B = b.bone; c, e, h = K._c, K._e, K.h
YH, YS, YC, YN = A_((.14, .19, .25, .33), (.34, .45, .60, .76)); K.S, K.L = YC, .2
B('root', None, [0, 0, 0]); B('hips', 'root', [0, YH, -.01]); B('spine', 'hips', [0, YS, -.01]); B('chest', 'spine', [0, YC, 0]); B('neck', 'chest', [0, YN, .01]); B('head', 'neck', hc + V(0, -.16, -.05) * H); B('jaw', 'head', hc + V(0, -.09, .0) * H); B('orb', 'spine', OC); K.nk = [V(0, YN, .01), hc - V(0, .1, 0)]; K.nb = K.nk[0]
if T1: b.ell('spine', [0, .200, .0], [.175, .150, .165], .10); b.ell('chest', [0, .280, .005], [.180, .120, .165], .10)
else: b.ell('hips', [0, .355, -.02], [.118, .140, .115], .08); b.ell('spine', [0, .500, -.010], [.142, .170, .130], .08); b.ell('chest', [0, .660, -.005], [.140, .130, .122], .08); b.ell('neck', [0, .780, .010], [.128, .110, .118], .08); b.chain('hips', [V(0, .31, -.09), V(0, .20, -.13), V(0, .08, -.17)], [.075, .050, .018], .05)
K.freeze(); BODY = K.base
if not T1:   # a first crack in the breast
    for (x, y, rx, ry) in ((.0, .565, .042, .070), (.006, .645, .020, .045), (-.004, .485, .018, .042)): b.cut('spine', V(x, y, .135), V(rx, ry, .070), .012)
P_ = A_([V(.060, .110, .01), V(.070, .075, .035), V(.066, .052, .020), V(.066, .034, .030)], [V(.060, .290, .0), V(.075, .190, .050), V(.070, .090, .010), V(.072, .034, .025)])
for n_, q, j in (('ba', 'hips', 0), ('bb', 'ba', 1), ('bc', 'bb', 2)): K.pair(n_, q, P_[j])
b.cap('baR', P_[0], P_[1], .046, .032, .03); b.cap('bbR', P_[1], P_[2], .028, .020, .02); b.cap('bcR', P_[2], P_[3], .018, .019, .012)
for a, L_ in ((-.42, .058), (.08, .068), (.56, .058), (2.9, .044)): d = V(np.sin(a), 0, np.cos(a)); L_ *= A_(1., 1.25); q = P_[3] + d * L_ * .55 + V(0, .004, 0); z = P_[3] + d * L_ + V(0, -.014, 0); b.cap('bcR', P_[3], q, .0150, .0135, .010); b.cap('bcR', q, z, .0135, .0105, .006); K.claws.append(('bcR', z, unit(d + V(0, -.6, 0)), .60))
A, E, W = A_((V(.145, .300, -.010), V(.200, .250, -.020), V(.215, .200, .005)), (V(.125, .700, -.010), V(.180, .590, -.030), V(.175, .450, -.020))); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W); b.cap('waR', A, E, A_(.040, .034), .026, .04); b.cap('wbR', E, W, .025, .020, .03); b.ell('wcR', W, [.022, .024, .022], .02)
# ============================================================ head: two moons and a mouth
LOOK = V(.40, .02, .92); GAZE = V(.20, .02, .98); lk_, uk = unit(LOOK), unit(np.cross(V(0, 1, 0), LOOK)); vk = np.cross(lk_, uk)
e('head', (0, .045, -.040), A_((.262, .215, .225), (.240, .190, .215)), .07); e('head', (A_(.140, .132), -.045, .050), A_((.118, .112, .150), (.112, .108, .146)), .06); e('head', (0, -.010, .165), (.090, .078, .080), .06); e('jaw', (0, -.155, .030), A_((.225, .085, .200), (.220, .080, .200)), .06)
EC = h(*A_((.142, .034, .132), (.142, .044, .128))); ER = A_(.156, .143) * H; b.cut('head', EC + unit(LOOK) * .022, V(1, 1, 1) * ER * 1.03, .012); b.ell('head', EC - unit(LOOK) * ER * .55, V(1, 1, 1) * ER * 1.10, .05)
OPEN = A_(.030, .0036); YZ = lambda x: np.interp(np.abs(x), [0, .045, .10, .155, .205, .26, .32], A_([-.128, -.126, -.118, -.106, -.094, -.086, -.084], [-.108, -.112, -.108, -.113, -.107, -.109, -.108]))
for i in range(A_(5, 7)): x0, x1 = i * .035, (i + 1) * .035; k = 1 - .75 * (x0 / .19) ** 2 if T1 else 1.; b.cut('jaw', h((x0 + x1) / 2, (YZ(x0) + YZ(x1)) / 2, .175), V(.0215, max(.0034, OPEN * max(k, .1)), .150) * H, .005 * H, rot(0, 0, np.degrees(np.arctan2(YZ(x1) - YZ(x0), .035))))
K.my = lambda P: hc[1] + YZ(P[:, 0] / H) * H; K.dec = [dict(o=EC, z=ER * .9)]; K.freeze()
# ============================================================ colours
soft = dict(rough=.9); bark = dict(rough=.8)
K.pal('claw', ['#4a4a86', '#a9b2ea', '#eef1ff'], rough=.5); K.pal('beak', ['#3a356e', '#1a1740'], rough=.45); K.pal('down', ['#8d8fc6', '#cfd2f4', '#ffffff'], **soft); K.pal('down2', ['#7f80ba', '#b9bdea', '#eef0ff'], **soft); K.pal('lash', ['#3a3878', '#7f86c8', '#dfe4ff'], **soft)
K.pal('lid', A_(['#d9ddf8', '#b4b9e6', '#8486c4'], ['#8f96d6', '#6a6db4', '#3a397a']), **bark); K.pal('ash', ['#1d1b42', '#34346c', '#6469ab'], **bark); K.pal('pale', ['#23214c', '#4a4c8e', '#8f97d8'], **bark); K.pal('dusk', ['#141230', '#2a2958', '#55569a'], **bark)
K.pal('twig', ['#2a2856', '#3a3a74', '#6a6eb4'], **bark); K.pal('nleaf', ['#1c2a66', '#3f55b4', '#8fa6f0'], rim='#c3d0ff', rib='#aab8f6', rimw=.07); K.pal('spark', ['#fff2c8', '#fffbe8', '#e6dcff'], glow=1., rough=.9)
# ============================================================ lids: the chick has only a fine rim; the half-grown one has one eye open and one that sleeps for show
def one_lid(h0, tilt, up, side):
    lid(h0, tilt, up); (v, f, q), k_, bn, _ = K.parts.pop(); m_ = V(side, 1, 1); K.parts.append(((v * m_, f if side > 0 else f[:, ::-1], q), k_, bn, False))
if T1: lid(.86, -.06); lid(-.90, .0, -1)
else: one_lid(.74, -.08, 1, 1); one_lid(-.84, .0, -1, 1); one_lid(.06, -.12, 1, -1); one_lid(-.62, .0, -1, -1)
K.hard2([h(0, A_(-.070, -.060), .232), h(0, -.092, .262), h(0, -.116, .262), h(0, -.130, .248)], np.array([.022, .020, .013, .002]) * H, 'beak', 'head', mirror=False, n=12, seg=9)
# ============================================================ down and feathers
RG = np.random.default_rng(9); J = lambda k=.2: 1 + RG.uniform(-k, k)
def tuft(p, n, L_, w, bn, pal='down', sag=.25, lift=.30): d = unit(n * .85 + V(RG.uniform(-.35, .35), RG.uniform(-.2, .3), RG.uniform(-.35, .35))); lk(p, n, d, L_ * J(), w * J(.15), pal, bn, lift, d + V(0, -sag, 0), .0, .010, thick=.55, solo=False, mid=False if abs(p[0]) > .012 else None)
YB = A_(np.linspace(.085, .33, 7), np.linspace(.27, .80, 12))
for i, y in enumerate(YB):
    n_ = A_(9, 9)
    for j in range(n_ + 1):
        a = np.pi * (j + .5 * (i % 2)) / n_
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), .5); dm = np.hypot(p[0], (p[1] - OC[1]) * A_(1., .62)) if p[2] > 0 else 9.
        if dm < A_(.052, .060): continue
        bn = 'chest' if y > YC else 'spine' if y > YS else 'hips'
        if AGE == 2 and RG.random() < lerp(.62, .40, i / 11.): lk(p, n, V(np.sin(a) * .2, -1, np.cos(a) * .1), .155 * J(.12), .030, ('ash', 'pale', 'dusk')[(i + j) % 3], bn, .05, V(np.sin(a) * .1, -1, 0), .8, thick=.24)
        else: tuft(p, n, A_(.095, .070), A_(.026, .020), bn, 'down' if RG.random() < .7 else 'down2', A_(.30, .9), A_(.30, .16))
for i, y in enumerate(A_(np.linspace(-.10, .20, 7), np.linspace(-.12, .19, 7))):   # head: round, never over the eyes
    for j in range(9):
        a = np.pi * (j + .5 * (i % 2)) / 8.5; p, n = K.hit(h(0, y, -.02), V(np.sin(a), .10 + .5 * (y > .15), np.cos(a)), .5)
        if np.linalg.norm(p * V(np.sign(p[0] + 1e-9), 1, 1) - EC) < ER * 1.22 or (p[2] > hc[2] + .12 * H and y < .06): continue
        if AGE == 2 and RG.random() < .38: lk(p, n, V(np.sin(a) * .3, .45, -1), .095 * J(.15), .021, ('ash', 'pale')[j % 2], 'head', .08, V(0, .5, -1), .5, thick=.24)
        else: tuft(p, n, A_(.085, .062), A_(.023, .018), 'head', 'down' if RG.random() < .75 else 'down2', .05, .28)
for i in range(A_(6, 5)):   # a tuft on the crown: down first, then the first splinters of a broken tree
    x = (i - A_(2.5, 2.)) * .038; p, n = K.hit(h(x, .10, -.02 - .012 * (i % 2)), V(x * 1.4, 1, 0), .5)
    if T1: lk(p, n, V(x * 2.2, 1, -.15), .115 * J(.25), .022, 'down', 'head', .02, V(x * 5, .8, -.7), .0, solo=True, thick=.5)
    else: K.hard2([p - n * .012, p + V(x * .25, .040 * J(), -.008), p + V(x * .6, (.110, .070, .150, .085, .060)[i], -.020)], [.022, .017, .003], 'twig', 'head', mirror=False, n=12, seg=7, ridge=.12, rn=5)
n_w = 22   # lashes of soft down stand round each eye like a little corona
for r, (pal, R0, L_, w, tl) in enumerate((('lash', 1.05, A_(.046, .040), .0135, .10), ('down', 1.14, A_(.070, .050), .0175, -.05))):
    for i in range(n_w):
        a = 6.283 * (i + .5 * r) / n_w; d = uk * np.cos(a) + vk * np.sin(a); p = EC + d * ER * R0 + unit(LOOK) * ER * (.34 - .16 * r)
        if p[0] < .010: continue
        lk(p, unit(LOOK * 1. + d * .5), d + unit(LOOK) * tl, L_ * J(.12), w, pal, 'head', .06, d - unit(LOOK) * .45, -1., 0., thick=.45, mid=False)
for i in range(A_(5, 0)): u = i / 4; tuft(lerp(A, W, u) + V(.012, -.004, .010), V(.8, -.25, .35), .080, .024, 'waR' if u < .5 else 'wbR', 'down', .5)
if T1: [lk(W + V(0, .006 - .010 * i, .004 - .012 * i), V(1, 0, .2), V(.35 + .1 * i, -1, -.25 * i), .080 - .008 * i, .017, 'down2', 'wcR', .05, V(.7, -.8, -.3 * i), -1., 0.) for i in range(4)]
else:   # the wing: folded, half of its feathers still missing; two of the new ones have already grown on as twigs
    FN = V(1, .05, .25)
    for i in range(7): u = i / 6.; p = lerp(E, W, u); lk(p + V(.012, 0, -.030 + .012 * i), FN, V(.05, -1, -.30 + .05 * i), (.20, .24, .13, .27, .15, .25, .20)[i], .030, ('dusk', 'ash', 'down2', 'pale', 'down', 'dusk', 'ash')[i], 'wbR' if u < .6 else 'wcR', .03, V(0, -1, -.25), -1., 0., thick=.22)
    for i in range(6): u = i / 5.; p = lerp(A, E, u); lk(p + V(.030, 0, .012 * (i % 2)), FN, V(.2, -1, 0), .115 * J(.15), .026, ('pale', 'down', 'ash')[i % 3], 'waR', .06, V(.05, -1, -.1), -1., 0., thick=.26)
    for i, (o, d, L_) in enumerate(((W + V(.010, -.09, -.020), V(.30, -1, -.25), .20), (E + V(.010, -.12, -.050), V(.35, -1, -.55), .17))):
        d = unit(d); q = p0 = o; mid_ = p0 + d * L_ * .5 + V(.010, 0, .008); e_ = p0 + d * L_ + V(.030, .020, 0); K.hard2([p0, mid_, e_], [.0085, .0065, .0012], 'twig', 'wcR', n=12, seg=6, ridge=.10, rn=5); s2 = unit(V(1, -.2, .5 * (-1) ** i)); K.hard2([mid_, mid_ + s2 * .035, mid_ + s2 * .065 + V(0, .016, 0)], [.0048, .0034, .0009], 'twig', 'wcR', n=8, seg=5); K.leaf(mid_ + s2 * .065 + V(0, .016, 0), s2 + V(0, -.4, 0), FN, .060, .016, 'nleaf', 'wcR', 'leaf', -.10, .12, .2, m=8)
        if i == 0: K.hard2([e_ - V(0, .012, 0), e_ - V(0, .005, 0), e_ + V(0, .002, 0), e_ + V(0, .011, 0)], [.0012, .0090, .0080, .0005], 'spark', 'wcR', n=8, seg=8)
    for i in range(5): lk(V((i - 2) * .022, .235, -.115), V(0, .2, -1), V((i - 2) * .06, -1, -.35), (.17, .21, .24, .20, .18)[i], .026, ('ash', 'dusk', 'pale', 'dusk', 'down2')[i], 'hips', .02, None, -1., 0., thick=.22, solo=True)
grow(8); K.claw(.8)
# ============================================================ what it sits on, for the picture: a twig, or the top of an old post
B('perch', 'root', V(0, 0, 0)); tw = lambda pts, r, n=20: K.hard2([V(*p) for p in pts], r, 'twig', 'perch', mirror=False, n=n, seg=9, ridge=.08, rn=6)
if T1:
    TY = .012; K.lift = .085; g = lambda y: y - K.lift
    tw([(-.44, g(.012), .10), (-.22, g(.055), .05), (0, TY - .006, .030), (.24, g(.085), .045), (.50, g(.060), -.03), (.62, g(.016), -.06)], [.016, .021, .024, .021, .015, .005], 34); tw([(.20, g(.085), .045), (.29, g(.15), .02), (.36, g(.22), .05)], [.012, .008, .002], 14); tw([(-.16, g(.06), .04), (-.25, g(.035), .15), (-.30, g(.008), .24)], [.013, .009, .003], 14); tw([(.40, g(.07), .0), (.46, g(.03), .11), (.52, g(.006), .18)], [.011, .008, .002], 14)
    for p, d in (((.36, g(.22), .05), (.5, .8, .2)), ((.29, g(.15), .02), (-.4, .9, .3)), ((.62, g(.016), -.06), (1, .35, 0))): K.leaf(V(*p), V(*d), V(.2, .3, 1), .085, .024, 'nleaf', 'perch', 'leaf', -.15, .12, .2, mirror=False, m=9)
else:
    K.lift = .30; g = lambda y: y - K.lift; r_ = np.random.default_rng(3); n_ = 11
    tw([(0, g(.0), -.02), (0, g(.10), -.02), (0, g(.22), -.01), (0, g(.292), .0)], [.165, .140, .128, .122], 16)
    for i in range(n_): a = 6.283 * i / n_ + r_.uniform(-.15, .15); d = V(np.sin(a), 0, np.cos(a)); hi = r_.uniform(-.02, .035) - .02 * (d[2] > .3); K.hard2([V(0, g(.0), -.02) + d * .175, V(0, g(.12), -.02) + d * .142, V(0, g(.24), 0) + d * .122, V(0, g(.31 + hi), 0) + d * .112], [.050, .042, .034, .006], 'twig', 'perch', mirror=False, n=14, seg=8, ridge=.12, rn=5)
    for a, L_ in ((.5, .22), (1.7, .17), (2.9, .20), (4.1, .16), (5.4, .20)): d = V(np.sin(a), 0, np.cos(a)); s_ = V(d[2], 0, -d[0]); tw([V(0, g(.05), 0) + d * .15, V(0, g(.022), 0) + d * .22 + s_ * .02, V(0, g(.010), 0) + d * (.20 + L_) + s_ * .06], [.034, .022, .004], 14)
# ============================================================ paint
def lit(P, N): d = OC + V(0, 0, .03) - P; r = np.linalg.norm(d, axis=1); return np.clip((N * d).sum(1) / (r + 1e-9) * .7 + .4, 0, 1) * np.clip(A_(.0030, .0040) / (r * r), 0, 1.) * (r < .30)
_hd = K._hard
def hard(k, P, sv, N, ed): q, hm, r, em = _hd(k, P, sv, N, ed); l = lit(P, N); q = mix(q, X('#ffe6b0'), np.clip(l, 0, .7) * .7); return q, hm, r, em + X('#ffd890') * (np.clip(l, 0, .8) * .30)[:, None]
K._hard = hard
def m_mouth(A9, N, q, P): dy = np.abs(P[:, 1] - K.my(P)) / H; fr = (q[:, 2] > .0) * (field(BODY, P) < 9); w = OPEN * np.clip(1 - .75 * (np.abs(q[:, 0]) / .19) ** 2, .1, 1) if T1 else .004; ins = np.linalg.norm(N * V(0, 1, 0), axis=1); return smooth(w + .010, w + .002, dy) * smooth(.205, .185, np.abs(q[:, 0])) * smooth(.02, .06, q[:, 2]), A_('#5a3a78', '#141030'), 0.
def m_bark(A9, N, q, P): n1 = noise3(P * V(3, .8, 3), 6., 3); g_ = np.abs(np.sin(np.arctan2(P[:, 0], P[:, 2]) * 11 + 5 * n1 + 3 * P[:, 1])); return smooth(.50, .62, n1 + .10 * g_) * .85, '#2a2958', 0.
m_glow = lambda A9, N, q, P: (np.clip(lit(P, N), 0, .8), '#ffe2a6', .40); feet = lambda A9, N, q, P: (smooth(P_[1][1] + .01, P_[2][1], P[:, 1]) * smooth(.16, .13, np.abs(P[:, 0])), '#6a6cae', 0.)
K.coat(*A_(('#c9cdf0', '#d6daf6', '#c4c8ee'), ('#8f93cc', '#a5a9dc', '#9a9ed4')), 'fur', .034, .7, tone=.14, gap=.25, nose=None, mouthc='#4a2f6a', rough=.88, marks=([] if T1 else [m_bark]) + [feet, m_mouth, m_glow])
def shimmer(x, y): r = np.hypot(x, y); a = (.55 * np.exp(-(r / .26) ** 2) + .16 * np.exp(-(r / .55) ** 2)) * smooth(1., .5, r); q = np.ones(x.shape + (1,)) * X('#ffe9b8'); return q, q * .75, a
dk.ready(); extras([moon, disc('shimmer', OC + V(0, 0, MR * 1.02 + .004), A_(.115, .13), 'orb', shimmer, V(.10, .0, 1))])
if T1: K.pose = dict(hips=[0, .06, .05], chest=[0, .05, .03], neck=[0, .10, 0], head=[-.04, .24, -.16], waR=[0, 0, .75], waL=[0, 0, -.25])
else: K.pose = dict(hips=[-.02, .02, 0], spine=[-.03, .04, -.03], chest=[-.03, .05, 0], neck=[-.06, .10, 0], head=[-.08, .16, .06])
from wonder import wonder
wonder(K, shed=[m_glow], into='smoke', flow=[m_glow], trace='shadow', colors=['#2a2958', '#8f7cff', '#ffe9b8'], power='orb', pulse=A_(.9, 1.0), reach=A_(.14, .20))
if __name__ == '__main__': K.save(res=A_(.0050, .0056), tris=A_(24000, 32000))
