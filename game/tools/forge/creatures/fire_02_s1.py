"""FIRE 2, the young ones of Onzaru. AGE 1: ONZI, a ball of steam-white fluff that sits in its own warmth. AGE 2: ONZARI, all arms, in a robe of fur that is too long for it (fire_02_s2.py runs this file with AGE = 2).
Power: the one coal it holds; when it breathes on it the glow runs through the whole ball of fluff from inside, and the little cup of basalt on its back boils over. Later: six coals that drift round it in a crooked circle and light up one after the other, and the first spring that will not stay in its cup.
MARK       The coals and the spring in the basalt: one coal and one cup; six coals on a crooked path and one leaning stack of cups; a whole circle and three pools in Onzaru.
SHAPE      A snowball with two ears. Then a bent stalk with long thin arms under a bell of fur, the flame on its head blown to one side.
COLOUR     White steam, lava rose, black stone, fire; one drop of turquoise.
A snow monkey's own face: naked, heart-shaped, flat nose, no lips. The warmth is in the round amber eyes and in the way it holds what it has."""
import sys, os, ast; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = globals().get('AGE', 1); A_ = lambda one, two: one if AGE == 1 else two
os.environ['STAGE'] = str(AGE)
import plans, hero as hero_; from firekit import *
from eyes import alive
from fairykit import pelt
plans.STAGE = 3; GLOW = '#ff9a5a'; PI = np.pi; PAINT = {}; ID = f'fire_02_s{AGE}'
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fire_02.py')).read(); _T = {q.name: ast.get_source_segment(_src, q) for q in ast.parse(_src).body if isinstance(q, (ast.FunctionDef, ast.ClassDef))}
def take(*names): exec('\n'.join(_T[q] for q in names), globals())      # the grown one lends its tools
take('Monk', 'ball', 'hand', 'foot', 'ripple_eye', 'hits', 'lock', 'front', 'dig', 'column', 'p_steam', 'p_coal', 'stone', 'p_column')
STONE = ['#1d1619', '#2b2126', '#3b2e33', '#54434a']; TON, LOCKS, NAILS = [], [], []; R_ = np.random.default_rng(17)
K = Monk(ID); b = K.b; B = b.bone; K.shade = (.66, .46, .48); K.alive = .10
for n in ('wisp', 'coal', 'column'): K.pal(n, ['#ffffff']); K.pals[n]['fn'] = n
K.pal('nail', ['#2a1214', '#4a2320', '#7a4030'], rough=.45)
# ================= the bones
H = K.H = A_(1.26, 1.40); HC = K.hc = A_(V(0, .640, .110), V(0, 1.020, .270)); h = K.h; K.S, K.L = 1., .6
hp, sp, ch, nk = A_(((0, .20, -.05), (0, .30, -.03), (0, .40, .00), (0, .50, .05)), ((0, .40, -.17), (0, .57, -.12), (0, .76, -.02), (0, .89, .09)))
B('root', None, [0, 0, 0]); B('hips', 'root', hp); B('spine', 'hips', sp); B('chest', 'spine', ch); B('neck', 'chest', nk); B('head', 'neck', HC + V(0, -.10, -.10) * H); B('jaw', 'head', HC + V(0, -.10, .02) * H); B('veilC', 'jaw', HC + V(0, -.16, .09) * H)
K.nk = [V(*nk), HC]; K.nb = K.nk[0]; K.tail = [V(*hp) + V(0, .02, -.20), V(*hp) + V(0, .05, -.28)]
if AGE == 1:
    b.ell('hips', [0, .215, -.045], [.236, .205, .226], .08); b.ell('chest', [0, .395, .000], [.205, .175, .185], .08); b.cap('neck', [0, .46, .03], HC + V(0, -.04, -.06) * H, .165, .150, .08)
    S_, E_, W_ = V(.165, .430, .070), V(.262, .310, .130), V(.128, .335, .262); L0, L1, L2 = V(.120, .150, .040), V(.232, .175, .215), V(.150, .070, .300); rA, rL = (.062, .052, .042), (.092, .072, .052)
else:
    b.ell('hips', [0, .395, -.175], [.170, .165, .165], .08); b.ell('spine', [0, .565, -.130], [.152, .180, .150], .10); b.ell('chest', [0, .755, -.030], [.188, .165, .165], .10); b.ell('chest', [.130, .815, .015], [.092, .080, .088], .06); b.cap('neck', [0, .87, .06], HC + V(0, -.045, -.09) * H, .110, .105, .08)
    S_, E_, W_ = V(.205, .800, .040), V(.352, .520, -.020), V(.335, .262, .180); L0, L1, L2 = V(.105, .370, -.150), V(.245, .300, .070), V(.190, .078, -.090); rA, rL = (.066, .048, .038), (.092, .066, .044)
for q, p, j in (('fa', 'chest', S_), ('fb', 'fa', E_), ('fc', 'fb', W_), ('ba', 'hips', L0), ('bb', 'ba', L1), ('bc', 'bb', L2)): K.pair(q, p, j)
b.cap('faR', S_, E_, rA[0], rA[1], .04); b.cap('fbR', E_, W_, rA[1], rA[2], .025); b.cap('baR', L0, L1, rL[0], rL[1], .05); b.cap('bbR', L1, L2, rL[1], rL[2], .03)
if AGE == 1: hand('fcR', W_, V(-.42, -.02, .90), V(.95, .10, .40), .62, curls=(.42, .40, .44, .52), add=(.50, .44)); foot(L2, 24., .74)
else: hand('fcR', W_, V(-.08, -.92, .38), V(.0, .38, .92), 1.06, curls=(.80, .74, .78, .86), add=(.80, .70)); foot(L2, 22., .98)
# ================= the head: the grown one's, with less ridge and muzzle
c, e = K._c, K._e; K.nz = .28; K.nos = []
e('head', (0, .055, -.040), A_((.172, .158, .182), (.170, .155, .186)), .06); e('head', (0, .004, .080), (.140, .124, .100), .05)
c('head', (0, A_(.066, .070), A_(.160, .164)), (A_(.100, .106), .050, .126), *A_((.017, .014, .055), (.029, .024, .026))); e('head', A_((.088, -.066, .104), (.090, -.044, .104)), A_((.070, .064, .070), (.060, .064, .066)), A_(.055, .04))
mz = A_(0., .026); e('head', (0, -.090, .138 + mz), (A_(.058, .080), A_(.046, .060), A_(.080, .098)), A_(.05, .035)); c('head', (0, .012, .166 + mz * .6), (0, -.040, .196 + mz), A_(.013, .019), A_(.017, .021), A_(.035, .020)); e('head', (.011, -.054, .210 + mz), (.0155, .012, .015), .010); e('jaw', (0, -.146, .118 + mz * A_(.7, .35)), (A_(.058, .062), .028, .074), .045)
b.cut('head', h(.0118, -.0615, .226 + mz), V(.0062, .0042, .012) * H, .003 * H, rot(20, 24, 24))
LX, LY = [0, .02, .04, .06, .08, .14], A_([-.1240, -.1243, -.1254, -.1264, -.1270, -.129], [-.1260, -.1262, -.1272, -.1290, -.1310, -.135]); lipy = lambda x_: PchipInterpolator(LX, LY)(np.clip(np.abs(x_), 0, .14))
for x_ in np.linspace(.0, A_(.034, .056), 14): b.cut('jaw', h(x_, float(lipy(x_)), .232 + mz - x_ * .42), V(.0100, .0011 * (1 - .7 * (x_ / .06) ** 2), .055) * H, .004 * H)
K.my = lambda P: HC[1] + H * lipy(P[:, 0] / H); K.mz = (.09, .33)
EK = A_(1.38, 1.06); ER = rot(0, 30, -10); EO = h(A_(.196, .176), A_(.052, .036), -.004); b.ell('head', EO, V(.042, .054, .020) * EK * H, .014 * H, ER); b.cut('head', EO + ER @ V(.002, .000, .022) * EK * H, V(.026, .036, .015) * EK * H, .008 * H, ER)
EYES['kid'] = A_([(np.cos(a), np.sin(a) * (.94 if np.sin(a) > 0 else .96)) for a in np.linspace(PI, -PI, 12, endpoint=False)], [(-1., .0), (-.80, .48), (-.32, .72), (.28, .73), (.80, .46), (1., -.04), (.82, -.54), (.32, -.82), (-.28, -.82), (-.80, -.52)])
RIP = V(*A_((-.03, -.04, .82), (-.04, -.10, .72))); hero_.eye_paint = ripple_eye
eyeball(K, 'kid', at=A_((.081, -.006, .172), (.071, .002, .184)), look=A_((.22, .04, .97), (.20, .0, .98)), size=A_(.0725, .063), tilt=A_(0, -3), hollow=A_((1.24, 1.08, .70), (1.42, 1.10, .70)), k=1.22, lift=A_(.34, .46), rim=(A_(.0045, .0055), A_(.0075, .0160)))
K.nline = catmull([V(*ch), K.nk[0], HC], 40); K.bline = catmull([V(*nk), V(*sp), V(*hp)], 40); K.freeze()
part = lambda *q: K.base[np.isin(K.base[:, 1], [b.names[z] for z in q])]; TORSO, SKULL = part('hips', 'spine', 'chest', 'neck'), part('head', 'jaw'); F = Fire(K)
K.pal('fluff', A_(['#e8906a', '#e8d6ce', '#f2ebe7', '#ffffff'], ['#6a5a56', '#a59a95', '#d2cac5', '#f2eeea']), rough=.95, glow=A_((.30, .04), (.04, .02))); K.pal('fluffd', A_(['#c87a62', '#cdbab6', '#dcd2cf', '#efeae8'], ['#54484a', '#847a78', '#aca39f', '#cfc7c2']), rough=.95, glow=A_((.20, .02), 0.)); K.pal('fluffe', ['#6a5a56', '#a59a95', '#d2b8a8', '#ff9a4a'], rough=.95, glow=(0., .40)); K.pal('arm', ['#6a4a42', '#8f817c', '#b9aca6', '#d8cec8'], rough=.95)
# ================= the ruff: short dense tufts of frozen breath all round the face
RFQ = catmull([V(.006, .116, 0), V(.100, .098, 0), V(.130, .050, 0), V(.132, -.010, 0), V(.118, -.076, 0), V(.086, -.132, 0), V(.044, -.166, 0), V(.006, -.178, 0)], 40); RG = np.random.default_rng(31)
for sg in (1, -1):
    for row, (k_, dz, l0, m_) in enumerate(((1.12, -.046, A_(.120, .160), A_(19, 18)), (1.04, -.022, A_(.092, .120), A_(19, 18)), (.97, -.005, A_(.062, .072), A_(17, 16)))):
        for i in range(m_):
            q0 = RFQ[int(np.clip((i + .5 + RG.uniform(-.25, .25)) / m_, 0, .999) * 40)]; q_ = unit(V(q0[0] * sg, q0[1] * 1.05 + .010, 0) + V(*RG.normal(0, .010, 3)))
            lock(front(q0[0] * k_ * sg, max(q0[1] * k_, -.182)) + V(0, 0, dz), q_ * .75 + V(0, 0, .60), lambda P, u, q_=q_: q_ + V(0, .15 - .50 * u, -.35 - .70 * u), l0 * RG.uniform(.82, 1.18), A_(.022, .030) * RG.uniform(.9, 1.2), (sg * .3, .2, 1), 0, bones=('jaw', 'veilC') if q0[1] < -.12 else ('head', 'head'), bend=1.2, n=7, seg=6, flat=.55, pal=A_('fluff', None))
# ================= basalt with the first spring in it
if AGE == 1: SPR = [(V(.0, .455, -.205), unit(V(0, .80, -.60)), .062, .075, True), (V(.085, .415, -.200), unit(V(.35, .70, -.62)), .044, .045, False), (V(-.075, .400, -.205), unit(V(-.35, .60, -.70)), .040, .035, False)]
else: SPR = [(V(-.150, .880, -.060), unit(V(-.20, 1, -.12)), .078, .150, True), (V(-.215, .845, -.020), unit(V(-.30, 1, .0)), .054, .105, True), (V(-.100, .850, -.135), unit(V(-.10, 1, -.35)), .056, .110, False), (V(-.175, .820, -.130), unit(V(-.32, 1, -.30)), .050, .080, False), (V(-.175, .830, .050), unit(V(-.25, 1, .25)), .044, .060, False)]
CUPS = []
for p, d, r, L_, wa in SPR:
    q = p + d * .30; g_ = dig(q, d, .80, TORSO); q = q - d * (.36 if g_ is None else g_); column(q - d * .03, d, r, L_ + .03, 'chest', wa, .04, False)
    if wa: CUPS.append((q + d * L_, d, r))
K.pal('water', ['#c8fff4', '#4ee6d8', '#14a9ae'], rough=.12, glow=(.45, .20)); K.pal('foam', ['#a8f4ea', '#ffffff'], rough=.4, glow=.12)
for p, d, r in CUPS:      # it stands higher than its cup and runs over on one side
    ball(p, r * .74, 'water', 'chest', False, (1, .62, 1), n=9, m=16); o = unit(np.cross(d, V(0, .3, 1.))) * (-1 if p[0] < -.02 else 1); Q = [p + o * r * .55 + d * r * .24]
    for i in range(7):
        s_ = Q[-1] + unit(o * (1.1 - i * .20) + V(0, -.35 - .32 * i, 0)) * r * .42; f_ = field(K.base, s_[None])[0]; Q.append(s_ - grads(K.base, s_[None])[0] * min(f_ - .012, 0))
    K.hard2(Q, np.interp(np.linspace(0, 1, 8), [0, .3, .8, 1], [.8, 1., .7, .15]) * r * .24, 'water', 'chest', False, n=14, seg=8); ball(Q[-1] - V(0, r * .32, 0), r * .13, 'water', 'chest', False, (1, 1.35, 1), n=6, m=8)
    for i in range(7): a = R_.uniform(0, 6.28); u = R_.uniform(0, .9) ** .5; ball(p + V(np.cos(a) * u, .52 * np.sqrt(1 - u * u), np.sin(a) * u) * r * .74, r * R_.uniform(.06, .13), 'foam', 'chest', False, n=5, m=6)
# ================= the coals
if AGE == 1: BC, BR, LEV = np.array([V(0, .345, .318)]), np.array([.066]), np.array([1.])
else:
    RC, RN = V(.02, .640, .02), unit(V(.30, 1, .34)); ru = V(1., 0, 0); rw = np.cross(ru, RN); rw = rw if rw[2] > 0 else -rw; AN = np.radians([-128, -72, -30, 26, 84, 139]) + PI / 2; BC = np.array([RC + ru * np.cos(a) * .640 + rw * np.sin(a) * .620 + V(0, q9, 0) for a, q9 in zip(AN, (.05, -.03, .06, -.04, .05, -.02))]); BR = np.array([.040, .049, .060, .052, .045, .036]); LEV = np.array([.25, .50, 1., .75, .45, .25])
B('ring', 'chest', BC.mean(0)); CR_ = np.random.default_rng(21)
for i, (c_, r_) in enumerate(zip(BC, BR)):
    B(f'orb{i}', 'ring', c_); ball(c_, r_, 'coal', f'orb{i}', False, n=12, m=18); (v, f, t), *q = K.parts.pop(); u = unit3(v - c_); pl = unit3(CR_.normal(size=(16, 3))); pd = CR_.uniform(.80, 1.0, 16); rr_ = np.min(np.where(u @ pl.T > .05, pd / np.maximum(u @ pl.T, .05), 9), 1); K.parts.append(((c_ + u * (np.minimum(rr_, 1.06) * r_)[:, None], f, t), *q))
if AGE == 1:
    for d, L_, w in ((V(.05, 1, .60), .125, .034), (V(-.50, 1, .45), .095, .025), (V(.55, 1, .30), .085, .023)): F.lick(BC[0] + V(0, .035, .02), d, L_, w, 'orb0', sway=.12, more=0)
else:
    for i in range(6): tg = unit(np.cross(RN, BC[i] - RC)); [F.lick(BC[i] + d9 * BR[i] * .3, d9, (.10 + .12 * LEV[i]) * k9, BR[i] * .62, f'orb{i}', sway=.12, more=0) for d9, k9 in ((unit(-tg + V(0, .9, 0)), 1.), (unit(-tg * .8 + V(0, .3, 0)), .75))]      # each burns on its way
# ================= the flame on its head
def crownp(x, y, z): P, N = hits(HC + V(0, .02, -.03) * H, V(x, y, z), .8, SKULL); return P[0] - N[0] * .012, N[0]
if AGE == 1: LK = (((.02, 1, .16), (.10, 1, .10), .235, .044), ((-.16, 1, .04), (-.50, .9, .05), .155, .034), ((.18, 1, .02), (.62, .8, -.05), .140, .032), ((.02, 1, -.22), (.05, .9, -.60), .165, .038))
else: LK = (((.0, 1, .50), (.62, .9, .20), .28, .050), ((-.20, 1, .12), (.40, 1.1, .05), .44, .064), ((.24, 1, .10), (1.0, .75, .05), .36, .056), ((.02, 1, -.10), (.70, 1.0, -.15), .56, .074), ((-.30, 1, -.22), (.25, 1.1, -.30), .40, .062), ((.34, 1, -.22), (1.1, .55, -.25), .36, .056), ((.0, 1, -.50), (.60, .8, -.70), .46, .068), ((.10, .8, -.80), (.5, .35, -1.), .30, .056))
for q, d, L_, w in LK: p, n = crownp(*q); F.lick(p, V(*d), L_, w, 'head', sway=.14, more=1)
# ================= colours
PAINT.update(wisp=p_steam, coal=p_coal, column=p_column)
FACE = [(-.10, .084), (.0, .084), (.034, .108), (.080, .110), (.120, .080), (.130, .026), (.124, -.034), (.106, -.088), (.076, -.134), (.040, -.164), (.0, -.176), (-.10, -.176)]; FDK, FMD, FLT, FHI = A_(('#4e131c', '#a02c30', '#d44e3e', '#f5835a'), ('#430f10', '#8e2416', '#cc4420', '#ee7836'))
def region(A): return (np.linalg.norm(A - W_ - A_(V(-.02, -.01, .06), V(-.02, -.12, .06)), axis=1) < A_(.120, .185)) & (((A - W_) @ A_(V(-.42, -.02, .90), V(-.08, -.92, .38))) > .015), (A[:, 1] < A_(.135, .100)) & (A[:, 2] > A_(.375, -.16)) & (A[:, 0] > .05)
def paint(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = Q.T; n1, n2 = noise3(P, 6., 3) - .5, noise3(P, 42., 3) - .5; hd = np.linalg.norm(P - HC, axis=1) < .30 * H; ha_, fo_ = region(A)
    c, hm, ro, em = stone(P, N, .10, np.full(len(P), .35)); un = np.full(len(P), 1.); c = mix(c, X_(A_('#d9bfb4', '#5a4a48')), un * A_(.95, .70)); em = em * A_(.1, .3) + X_('#ff7a38') * A_(.05, .03); hm = hm * .3
    ho = np.clip(ha_ * 1. + fo_ * 1., 0, 1); u9 = np.where(ha_, np.linalg.norm(A - W_, axis=1) / A_(.16, .28), np.where(fo_, (A[:, 2] - L2[2]) / A_(.15, .26), 0)); ec = ramp([FDK, FMD, FLT, FHI], np.clip(.10 + .48 * u9 + .3 * n1, 0, 1)); c = mix(c, ec, ho); em = em * (1 - ho)[:, None] + ec * (ho * .10)[:, None]; ro = lerp(ro, .60, ho)
    fd = poly(x, y, FACE); face = smooth(.006, -.004, fd + .006 * n2) * (z > .0) * hd; ear = smooth(1.15, .98, np.linalg.norm(((A - EO) @ ER) / (V(.046, .058, .028) * EK * H), axis=1)) * hd; s = ramp([FDK, FMD, FLT, FHI], np.clip(.56 - 1.1 * (y + .02) + .36 * n1 + 1.1 * np.clip(z - .15, -.04, .1), 0, 1)); dk = lambda c0, r: smooth(1.25, .35, np.linalg.norm((Q - V(*c0)) / V(*r), axis=1))
    s = mix(s, X_(FDK), dk((.070, .002, .175), (.060, .046, .08)) * A_(.12, .40) + dk((0, -.054, .215 + mz), (.028, .018, .05)) * .35); s = mix(s, X_(FHI), dk((0, -.095, .22 + mz), (.052, .024, .05)) * .40)
    inn = smooth(1., .55, np.linalg.norm(((A - EO) @ ER) / (V(.032, .044, .05) * EK * H), axis=1)) * ear; s = mix(s, X_(FDK), inn * .55)
    if AGE == 2:      # the rim of the naked face cools and cracks, like in the grown one
        _, ic, ce = cracks(P, .048, 5, .6, .05); rim = smooth(-.036, -.004, fd) * (z > 0); cr = smooth(.10, .02, ce) * rim * hd; s = mix(s, X_('#3a0c0c'), rim * .60 * smooth(.25, .75, ic)); s = mix(s, X_('#ff8a30'), cr * .6); em = em + X_('#ff7a20') * (cr * .40)[:, None]; hm = hm - .0026 * cr
    else: cr = np.zeros(len(P))
    dy = q[:, 1] - lipy(q[:, 0]); lip = smooth(1., .30, np.abs(dy) / .0032) * smooth(A_(.042, .066), A_(.030, .054), x) * (z > .1); nost = smooth(1.2, .8, np.linalg.norm((Q - V(.0118, -.0615, .220 + mz)) / V(.0080, .0052, .03), axis=1)); s = mix(s, X_('#38100e'), np.clip(lip * A_(.38, .50) + nost, 0, 1) * .92); s = s * (1 + .30 * n2)[:, None]
    fr = np.maximum(face, ear * .999); em = em * (1 - fr)[:, None] + (s * .10 + X_('#ff7a20') * (cr * .40)[:, None]) * fr[:, None]; c = mix(c, s, fr); hm = lerp(hm, .0009 * n2 - .0014 * lip, fr); ro = lerp(ro, .60, fr)
    for c_, r_, l_ in zip(BC, BR, LEV): d = np.linalg.norm(P - c_, axis=1); g = np.exp(-(d / (r_ * 2.0)) ** 2) * (.4 + .6 * l_); c = mix(c, X_('#ff9a4a'), g * .35); em = em + X_('#ff6a1c') * (g * .32)[:, None]      # the coal lights what holds it
    return c, hm, ro, em
for bn, p, d, u, k in NAILS: Q = np.stack([unit(np.cross(d, u)), d, u], 1); ball(p, k, 'nail', bn, True, (.80, 1.15, .42), Q)
K.coat(*(A_('#d9bfb4', '#5a4a48'),) * 3)
# ================= fur
LIMB = [('faR', S_, E_, rA[0] * 1.2), ('fbR', E_, W_, rA[1] * 1.2), ('baR', L0, L1, rL[0] * 1.25), ('bbR', L1, L2, rL[1] * 1.2)]
def seg(A):
    D, T = [], []
    for _, p, q, r in LIMB: d = q - p; t = np.clip((A - p) @ d / (d @ d), 0, 1); D.append(np.linalg.norm(A - p - t[:, None] * d, axis=1) / r); T.append(unit(d))
    D.append(np.min(np.linalg.norm(A[:, None] - np.array([hp, sp, ch, nk])[None], axis=2), 1) / A_(.215, .165)); return np.argmin(np.array(D), 0), np.array(T + [V(0, -1., A_(.10, -.20))])
def _keep(P, N):
    ha_, fo_ = region(P); hd = P - HC; z = hd[:, 2] / H; near = np.linalg.norm(hd, axis=1) < .30 * H; x9, y9 = np.abs(hd[:, 0]) / H, hd[:, 1] / H; naked = near & ((z > .03) & (poly(x9, y9, FACE) < .012) | (np.linalg.norm(((P - EO) @ ER) / (V(.046, .060, .032) * EK * H), axis=1) < 1.15)); cup = np.zeros(len(P), bool)
    for p, d, r in CUPS: cup |= np.linalg.norm(P - p + d * r, axis=1) < r * 1.25
    return ~ha_ & ~fo_ & ~naked & ~cup & (P[:, 0] > .006)
def _flow(P, N): i, T = seg(P); near = np.linalg.norm(P - HC, axis=1) < .30 * H; f = np.where((i == 4)[:, None], V(0, -1, 0) + N * A_(.8, .35), T[i]); return np.where(near[:, None], V(0, -.45, -1.) + N * .5, f)
def _head(P): return np.linalg.norm(P - HC, axis=1) < .30 * H
def _bone(P, N): i, _ = seg(P); return np.where(_head(P), 'head', np.where(i < 4, np.array(['faR', 'fbR', 'baR', 'bbR', ''])[i], np.where(P[:, 1] > nk[1], 'neck', np.where(P[:, 1] > (sp[1] + ch[1]) / 2, 'chest', np.where(P[:, 1] > (hp[1] + sp[1]) / 2, 'spine', 'hips')))))
if AGE == 1:
    _pal = lambda P, N: np.where(N[:, 1] < -.30, 'fluffd', np.where(noise3(P, 7., 2) > .60, 'fluffd', 'fluff'))
    pelt(K, (0, .0, -.42), (.55, .95, .48), _keep, _flow, lambda P, N: np.where(_head(P), .070, np.where(seg(P)[0] < 4, .062, .092)), .0130, _bone, _pal, lift=.60, width=.125, sag=.10, m=3, sway=.30, name='fluff', n0=90000)
else:
    robe = lambda P: (seg(P)[0] == 4) & ~_head(P); _pal = lambda P, N: np.where(seg(P)[0] < 2, 'arm', np.where(noise3(P, 6., 2) > .60, 'fluffe', np.where((N[:, 1] < -.25) | (seg(P)[0] < 4), 'fluffd', 'fluff')))
    pelt(K, (0, .06, -.62), (.52, 1.35, .52), _keep, _flow, lambda P, N: np.where(robe(P), lerp(.12, .25, smooth(.80, .40, P[:, 1])) * (1 - .45 * smooth(.12, .02, np.abs(P[:, 0])) * (P[:, 2] > 0)), np.where(_head(P), .085, .052)), lambda P, N: np.where(robe(P), .0185, .0165), _bone, _pal, lift=.42, width=.105, sag=.30, m=4, sway=.16, name='robe', n0=110000)
if AGE == 1: K.pose = dict(neck=[.04, .06, 0], head=[.10, .16, .13], chest=[-.02, .04, 0], faL=[0, .06, 0], baL=[0, .10, 0])
else: K.pose = dict(spine=[.02, 0, .03], chest=[.0, .06, .02], neck=[.0, .10, 0], head=[.02, .20, -.06], faR=[-.10, .0, .04], faL=[.10, 0, -.02], baL=[-.10, 0, 0])
from wonder import wonder
wonder(K, ends=[('wisp', .5)], into='mist', flow=[('coal', .30)], trace='ripples', power=tuple(BC[A_(0, 2)]), reach=A_(.24, .22))
F.save(tris=A_(26000, 32000))
